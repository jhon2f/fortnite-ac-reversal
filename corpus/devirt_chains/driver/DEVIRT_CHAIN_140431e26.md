# Devirtualized pseudocode — chain driver_140431e26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140431e26` |
| seed | `0xe2963aa1abd3bfab` |
| insns_emulated | `2110` |
| expected_insns | `1979` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1903 |
| raw mem_writes | 1972 |
| stmts after lifting | 3875 |
| constant-only writes before fold | 1897 |
| constant-only writes after fold  | 1897 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1312 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3165)
    t2 = (v3779 - v2917)
    t3 = (v3971 - v3842)
    t4 = (v3989 ^ v3987)
    t5 = (v3991 * v3987)
    t6 = (v4002 >> 0x3c)
    t7 = (v4028 >> 0x20)
    t8 = zext<?>(v4039)
    t9 = (v4032 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t10 = (v4049 + v3979)
   t11 = (v4061 ^ v4059)
   t12 = (v4063 * v4059)
   t13 = (v4074 >> 0x3c)
   t14 = (v4083 >> 0x20)
   t15 = zext<?>(v4094)
   t16 = (v4087 >> (zext<64>(extract<7:0>(v4076)) & 0x3f))
   t17 = (v4042 ^ v3998)
   t18 = (v4104 * v3987)
   t19 = (v4097 ^ v4070)
   t20 = (v4115 * v4059)
   t21 = (v4122 ^ v4111)
   t22 = (v4135 ^ v4133)
   t23 = (v4137 * v4133)
   t24 = (v4148 >> 0x3c)
   t25 = (v4157 >> 0x20)
   t26 = zext<?>(v4168)
   t27 = (v4161 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
   t28 = (v4178 + v4126)
   t29 = (v4171 ^ v4144)
   t30 = (v4188 * v4133)
   t31 = (v4195 ^ v4111)
   t32 = (v4208 ^ v4206)
   t33 = (v4210 * v4206)
   t34 = (v4221 >> 0x3c)
   t35 = (v4230 >> 0x20)
   t36 = zext<?>(v4241)
   t37 = (v4234 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t38 = (v4251 ^ v4199)
   t39 = (v4244 ^ v4217)
   t40 = (v4260 * v4206)
   t41 = (v4267 ^ v4111)
   t42 = (v4278 ^ v4271)
   t43 = (v4280 | v4253)
   t44 = concat(0x0, ((v4350 == 1) ? 0x1 : 0x0))
   t45 = (v4356 ^ v4354)
   t46 = (v4358 * v4354)
   t47 = (v4369 >> 0x3c)
   t48 = (v4378 >> 0x20)
   t49 = zext<?>(v4389)
   t50 = (v4382 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t51 = (v4392 ^ v4365)
   t52 = (v4399 * v4354)
   t53 = (v4406 ^ v4111)
   t54 = concat(0x0, ((v4425 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4431)
   t56 = (v4454 ^ v4452)
   t57 = (v4456 * v4452)
   t58 = (v4467 >> 0x3c)
   t59 = (v4493 >> 0x2e)
   t60 = zext<?>(v4504)
   t61 = (v4497 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t62 = (v4507 ^ v4463)
   t63 = (v4514 * v4452)
   t64 = (v4527 ^ v4525)
   t65 = (v4529 * v4525)
   t66 = (v4540 >> 0x3c)
   t67 = (v4549 >> 0x2e)
   t68 = zext<?>(v4560)
   t69 = (v4553 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
   t70 = (v4563 ^ v4536)
   t71 = (v4570 * v4525)
   t72 = (v4180 * v4439)
   t73 = (v4609 - v4581)
   t74 = (v4577 ^ v4521)
   t75 = (v4630 ^ v4623)
   t76 = (v4645 ^ v4643)
   t77 = (v4647 * v4643)
   t78 = (v4658 >> 0x3c)
   t79 = (v4667 >> 0x2e)
   t80 = zext<?>(v4678)
   t81 = (v4671 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t82 = (v4681 ^ v4654)
   t83 = (v4688 * v4643)
   t84 = (v4695 ^ v4521)
   t85 = (v4706 ^ v4699)
   t86 = (v4708 | v4632)
   t87 = concat(0xae6ee6dc93bbb6, ((v4724 == 1) ? 0x1 : 0x0))
   t88 = (v4730 ^ v4728)
   t89 = (v4732 * v4728)
   t90 = (v4743 >> 0x3c)
   t91 = (v4752 >> 0x2e)
   t92 = zext<?>(v4763)
   t93 = (v4756 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
   t94 = (v4766 ^ v4739)
   t95 = (v4788 * v4728)
   t96 = (v4795 ^ v4521)
   t97 = concat(0x0, ((v4823 == 1) ? 0x1 : 0x0))
   t98 = (v3220 ^ v4855)
   t99 = (v4857 * v4855)
  t100 = (v4868 >> 0x3c)
  t101 = (v4877 >> 0x2e)
  t102 = zext<?>(v4888)
  t103 = (v4881 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
  t104 = (v4891 ^ v4864)
  t105 = (v4898 * v4855)
  t106 = (v4905 ^ v4521)
  t107 = (v4935 - v4927)
  t108 = (v4945 + v4937)
  t109 = (v4973 ^ v4969)
  t110 = (v4975 * v4969)
  t111 = (v4986 >> 0x3c)
  t112 = (v5012 >> 0x3a)
  t113 = zext<?>(v5023)
  t114 = (v5016 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
  t115 = (v5026 ^ v4982)
  t116 = (v5033 * v4969)
  t117 = (v5046 ^ v5044)
  t118 = (v5048 * v5044)
  t119 = (v5059 >> 0x3c)
  t120 = (v5068 >> 0x3a)
  t121 = zext<?>(v5079)
  t122 = (v5072 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
  t123 = (v5082 ^ v5055)
  t124 = (v5089 * v5044)
  t125 = (v5040 ^ v5096)
  t126 = (v5107 ^ v5100)
  t127 = (v5118 ^ v5116)
  t128 = (v5120 * v5116)
  t129 = (v5131 >> 0x3c)
  t130 = (v5140 >> 0x3a)
  t131 = zext<?>(v5151)
  t132 = (v5144 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
  t133 = (v5154 ^ v5127)
  t134 = (v5161 * v5116)
  t135 = (v5168 ^ v5096)
  t136 = (v5179 ^ v5172)
  t137 = (v5199 - v4967)
  t138 = (v5181 | v5109)
  t139 = concat(extract<63:8>(v5109), ((v5233 == 1) ? 0x1 : 0x0))
  t140 = (v5239 ^ v5237)
  t141 = (v5241 * v5237)
  t142 = (v5252 >> 0x3c)
  t143 = (v5261 >> 0x3a)
  t144 = zext<?>(v5272)
  t145 = (v5265 >> (zext<64>(extract<7:0>(v5254)) & 0x3f))
  t146 = concat(extract<63:8>(v5109), 0x0)
  t147 = (v5275 ^ v5248)
  t148 = (v5289 * v5237)
  t149 = (v5296 ^ v5096)
  t150 = concat(0x0, ((v5322 == 1) ? 0x1 : 0x0))
  t151 = (v5330 ^ v5328)
  t152 = (v5332 * v5328)
  t153 = (v5343 >> 0x3c)
  t154 = (v5352 >> 0x3a)
  t155 = zext<?>(v5363)
  t156 = (v5356 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
  t157 = (v5366 ^ v5339)
  t158 = (v5395 * v5328)
  t159 = (v5402 ^ v5096)
  t160 = (v5406 - v4967)
  t161 = (v5457 ^ v5453)
  t162 = (v5459 * v5453)
  t163 = (v5470 >> 0x3c)
  t164 = (v5496 >> 0x16)
  t165 = zext<?>(v5507)
  t166 = (v5500 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
  t167 = (v5517 + v5434)
  t168 = (v5510 ^ v5466)
  t169 = (v5527 * v5453)
  t170 = (v5540 ^ v5538)
  t171 = (v5542 * v5538)
  t172 = (v5553 >> 0x3c)
  t173 = (v5562 >> 0x16)
  t174 = zext<?>(v5573)
  t175 = (v5566 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
  t176 = (v5576 ^ v5549)
  t177 = (v5583 * v5538)
  t178 = (v5632 - v5624)
  t179 = (v5534 ^ v5590)
  t180 = concat(0x0, ((v5681 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v5685)
  t182 = (v5697 ^ v5695)
  t183 = (v5699 * v5695)
  t184 = (v5710 >> 0x3c)
  t185 = (v5719 >> 0x16)
  t186 = zext<?>(v5730)
  t187 = (v5723 >> (zext<64>(extract<7:0>(v5712)) & 0x3f))
  t188 = (v5733 ^ v5706)
  t189 = (v5740 * v5695)
  t190 = (v5747 ^ v5590)
  t191 = concat(0x0, ((v5782 == 1) ? 0x1 : 0x0))
  t192 = (v5788 ^ v5786)
  t193 = (v5790 * v5786)
  t194 = (v5801 >> 0x3c)
  t195 = (v5810 >> 0x16)
  t196 = zext<?>(v5821)
  t197 = (v5814 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
  t198 = (v5824 ^ v5797)
  t199 = (v5831 * v5786)
  t200 = (v5838 ^ v5590)
  t201 = concat(0x0, ((v5857 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v5870)
  t203 = zext<?>(v5873)
  t204 = (v5455 ^ v5890)
  t205 = (v5892 * v5890)
  t206 = (v5903 >> 0x3c)
  t207 = (v5912 >> 0x16)
  t208 = zext<?>(v5923)
  t209 = (v5916 >> (zext<64>(extract<7:0>(v5905)) & 0x3f))
  t210 = (v5926 ^ v5899)
  t211 = (v5933 * v5890)
  t212 = (v5940 ^ v5590)
  t213 = (v5944 - v4967)
  t214 = (v5983 + v5975)
  t215 = (v5624 + v3033)
  t216 = (v6009 + v6001)
  t217 = (v6057 - v6055)
  t218 = (v6093 >> 0x16)
  t219 = (v6095 - v6055)
  t220 = -(v6192)
  t221 = (v6046 + v6220)
  t222 = (v6220 + v6236)
  t223 = (v6269 + v6261)
  t224 = concat(0x0, (((v5782 == 1) ? 0x1 : 0x0) & v5692))
  t225 = (v6574 | v6576)
  t226 = (v6576 + v6091)
  t227 = (v6585 - v6578)
  t228 = (v6599 - v6597)
  t229 = (v6615 & v6613)
  t230 = (v6587 & v6613)
  t231 = (v6576 >> 0x21)
  t232 = (v6091 >> 0x21)
  t233 = zext<?>(v6645)
  t234 = zext<?>(v6648)
  t235 = zext<?>(v6664)
  t236 = (v6589 & v6613)
  t237 = zext<?>(v6688)
  t238 = (v6689 << 0x21)
  t239 = (v6673 - v6597)
  t240 = (v6704 + v6697)
  t241 = (v6781 * v4432)
  t242 = (v6787 + v6783)
  t243 = (v6809 + v6801)
  t244 = (v6833 + v6825)
  t245 = concat(0x0, (0x1 | ((v4637 == 0) ? 0x1 : 0x0)))
  t246 = concat(0x0, ((v4823 == 0) ? 0x1 : 0x0))
  t247 = concat(0x0, (((v4823 == 0) ? 0x1 : 0x0) | ((v4713 == 0) ? 0x1 : 0x0)))
  t248 = concat(0x0, ((((v4823 == 0) ? 0x1 : 0x0) | ((v4713 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4637 == 0) ? 0x1 : 0x0))))
  t249 = zext<?>(v6899)
  t250 = zext<?>(v6913)
  t251 = (v7109 * v7102)
  t252 = (v7115 + v7111)
  t253 = (v7142 - v2792)
  t254 = (v7144 - v3498)
  t255 = (v7160 + v7152)
  t256 = (v7170 + v3537)
  t257 = (v7221 + v7213)
  t258 = -(v7237)
  t259 = (v7140 + v7265)
  t260 = (v7265 + v3842)
  t261 = (v7422 * v4432)
  t262 = (v7436 + v7428)
  t263 = (v7458 + v7450)
  t264 = (v7480 + v7472)
  t265 = (v7424 + v3111)
  t266 = (v7550 + v7542)
  t267 = (v7552 + v6023)
  t268 = (v7649 + v7603)
  t269 = (v7651 + v7642)
  t270 = (v7659 >> 0x3f)
  t271 = (v7674 >> 0x3f)
  t272 = zext<?>(v7683)
  t273 = concat(extract<63:8>(v7684), (extract<7:0>(v7676) ^ 0x49))
  t274 = zext<?>(v7693)
  t275 = concat(extract<63:8>(v7694), (extract<7:0>(v7676) ^ extract<7:0>(v7667)))
  t276 = concat(extract<63:8>(v7694), ((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)))
  t277 = concat(extract<63:8>(v7694), (((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)) ^ extract<7:0>(v7667)))
  t278 = (v7719 ^ v7717)
  t279 = (v7721 * v7717)
  t280 = (v7732 >> 0x3c)
  t281 = (v7758 >> 0x20)
  t282 = zext<?>(v7769)
  t283 = (v7762 >> (zext<64>(extract<7:0>(v7734)) & 0x3f))
  t284 = (v7772 ^ v7728)
  t285 = (v7779 * v7717)
  t286 = (v7792 ^ v7790)
  t287 = (v7794 * v7790)
  t288 = (v7805 >> 0x3c)
  t289 = (v7814 >> 0x20)
  t290 = zext<?>(v7825)
  t291 = (v7818 >> (zext<64>(extract<7:0>(v7807)) & 0x3f))
  t292 = (v7828 ^ v7801)
  t293 = (v7835 * v7790)
  t294 = (v7842 ^ v7786)
  t295 = (v7853 ^ v7846)
  t296 = (v7864 ^ v7862)
  t297 = (v7866 * v7862)
  t298 = (v7877 >> 0x3c)
  t299 = (v7886 >> 0x20)
  t300 = zext<?>(v7901)
  t301 = (v7894 >> (zext<64>(extract<7:0>(v7879)) & 0x3f))
  t302 = (v7904 ^ v7873)
  t303 = (v7911 * v7862)
  t304 = (v7918 ^ v7786)
  t305 = (v7929 ^ v7922)
  t306 = (v7603 ^ v7938)
  t307 = (v7940 * v7938)
  t308 = (v7951 >> 0x3c)
  t309 = (v7960 >> 0x20)
  t310 = zext<?>(v7973)
  t311 = (v7964 >> (zext<64>(extract<7:0>(v7953)) & 0x3f))
  t312 = (v7931 | v7855)
  t313 = (v7976 ^ v7947)
  t314 = (v7992 * v7938)
  t315 = (v8009 ^ v7786)
  t316 = (v8032 ^ v8025)
  t317 = concat(extract<63:8>(v7694), ~((((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)) ^ extract<7:0>(v7667))))
  t318 = (v8034 | v7983)
  t319 = concat(extract<63:8>(v8045), ((v8050 == 0) ? 0x1 : 0x0))
  t320 = concat(extract<63:8>(v8045), (((v8050 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)) ^ extract<7:0>(v7667)))))
  t321 = concat(extract<63:8>(v7676), (extract<7:0>(v7676) ^ (((v8050 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)) ^ extract<7:0>(v7667))))))
  t322 = concat(extract<63:8>(v7676), ((extract<7:0>(v7676) ^ (((v8050 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)) ^ extract<7:0>(v7667))))) & (extract<7:0>(v7676) ^ 0x49)))
  t323 = concat(extract<63:8>(v7676), (((extract<7:0>(v7676) ^ (((v8050 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)) ^ extract<7:0>(v7667))))) & (extract<7:0>(v7676) ^ 0x49)) ^ (((v8050 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)) ^ extract<7:0>(v7667))))))
  t324 = zext<?>(v8083)
  t325 = (v8041 * v8084)
  t326 = (v8185 - v8086)
  t327 = (v8201 + v8086)
  t328 = (v8277 * v8090)
  t329 = (v8285 - v8306)
  t330 = (v8322 + v8306)
  t331 = (v8482 * v8293)
  t332 = (v8512 + v8520)
  t333 = (v8551 + v8569)
  t334 = (v8559 - v8569)
  t335 = (v8589 + v8581)
  t336 = (v9317 ^ v9313)
  t337 = (v9319 * v9313)
  t338 = (v9330 >> 0x3c)
  t339 = (v9358 >> 0x3c)
  t340 = zext<?>(v9369)
  t341 = (v9362 >> (zext<64>(extract<7:0>(v9332)) & 0x3f))
  t342 = (v9372 ^ v9326)
  t343 = (v9379 * v9313)
  t344 = (v9392 ^ v9390)
  t345 = (v9396 * v9390)
  t346 = (v9407 >> 0x3c)
  t347 = (v9416 >> 0x3c)
  t348 = zext<?>(v9427)
  t349 = (v9420 >> (zext<64>(extract<7:0>(v9409)) & 0x3f))
  t350 = (v9430 ^ v9403)
  t351 = (v9437 * v9390)
  t352 = (v9444 ^ v9386)
  t353 = (v9455 ^ v9448)
  t354 = (v9466 ^ v9464)
  t355 = (v9470 * v9464)
  t356 = (v9481 >> 0x3c)
  t357 = (v9490 >> 0x3c)
  t358 = zext<?>(v9501)
  t359 = (v9494 >> (zext<64>(extract<7:0>(v9483)) & 0x3f))
  t360 = (v9504 ^ v9477)
  t361 = (v9511 * v9464)
  t362 = (v9518 ^ v9386)
  t363 = (v9529 ^ v9522)
  t364 = (v9531 | v9457)
  t365 = concat(extract<63:8>(v9457), ((v9583 == 1) ? 0x1 : 0x0))
  t366 = (v9600 ^ v9598)
  t367 = (v9602 * v9598)
  t368 = (v9613 >> 0x3c)
  t369 = (v9622 >> 0x3c)
  t370 = zext<?>(v9633)
  t371 = (v9626 >> (zext<64>(extract<7:0>(v9615)) & 0x3f))
  t372 = (v9636 ^ v9609)
  t373 = (v9643 * v9598)
  t374 = concat(0x0, (0x1 & ((v9583 == 1) ? 0x1 : 0x0)))
  t375 = (v9650 ^ v9386)
  t376 = (v9670 ^ v9663)
  t377 = concat(0x0, ((v9684 == 1) ? 0x1 : 0x0))
  t378 = zext<?>(v9702)
  t379 = (v9707 ^ v9705)
  t380 = (v9709 * v9705)
  t381 = (v9720 >> 0x3c)
  t382 = (v9729 >> 0x3c)
  t383 = zext<?>(v9740)
  t384 = (v9733 >> (zext<64>(extract<7:0>(v9722)) & 0x3f))
  t385 = zext<?>(v9750)
  t386 = (v9743 ^ v9716)
  t387 = (v9771 * v9705)
  t388 = (v9778 ^ v9386)
  t389 = (v9782 - v9789)
  t390 = (v9805 + v9797)
  t391 = concat(extract<63:8>(v9716), 0x20)
  t392 = zext<?>(v9843)
  t393 = zext<?>(v9899)
  t394 = zext<?>(v9995)
  t395 = (v9807 * v9758)
  t396 = zext<?>(v10091)
  t397 = (v10025 + v9789)
  t398 = (v10194 - v10166)
  t399 = concat(0x0, (0x1 & v8303))
  t400 = zext<?>(v10216)
  t401 = (v10166 + v10204)
  t402 = -(v10230)
  t403 = (v10240 * v10217)
  t404 = (v10232 - v10242)
  t405 = (v10254 + v10246)
  t406 = (v10268 ^ v10264)
  t407 = (v10270 * v10264)
  t408 = (v10281 >> 0x3c)
  t409 = (v10309 >> 0x4)
  t410 = zext<?>(v10320)
  t411 = (v10313 >> (zext<64>(extract<7:0>(v10283)) & 0x3f))
  t412 = (v10323 ^ v10277)
  t413 = (v10339 ^ v10337)
  t414 = (v10343 * v10337)
  t415 = (v10354 >> 0x3c)
  t416 = (v10363 >> 0x4)
  t417 = zext<?>(v10374)
  t418 = (v10367 >> (zext<64>(extract<7:0>(v10356)) & 0x3f))
  t419 = (v10330 * v10264)
  t420 = (v10377 ^ v10350)
  t421 = (v10388 * v10337)
  t422 = (v10395 ^ v10384)
  t423 = (v10408 ^ v10406)
  t424 = (v10410 * v10406)
  t425 = (v10421 >> 0x3c)
  t426 = (v10430 >> 0x4)
  t427 = zext<?>(v10441)
  t428 = (v10434 >> (zext<64>(extract<7:0>(v10423)) & 0x3f))
  t429 = (v10451 ^ v10399)
  t430 = (v10444 ^ v10417)
  t431 = (v10460 * v10406)
  t432 = (v10467 ^ v10384)
  t433 = (v10478 ^ v10471)
  t434 = (v10480 | v10453)
  t435 = concat(0x0, ((v10520 == 1) ? 0x1 : 0x0))
  t436 = (v10533 ^ v10531)
  t437 = (v10535 * v10531)
  t438 = (v10546 >> 0x3c)
  t439 = (v10555 >> 0x4)
  t440 = zext<?>(v10566)
  t441 = (v10559 >> (zext<64>(extract<7:0>(v10548)) & 0x3f))
  t442 = (v10569 ^ v10542)
  t443 = (v10576 * v10531)
  t444 = (v10583 ^ v10384)
  t445 = concat(0x0, ((v10602 == 1) ? 0x1 : 0x0))
  t446 = (v10621 ^ v10619)
  t447 = (v10623 * v10619)
  t448 = (v10634 >> 0x3c)
  t449 = (v10643 >> 0x4)
  t450 = zext<?>(v10654)
  t451 = (v10647 >> (zext<64>(extract<7:0>(v10636)) & 0x3f))
  t452 = (v10657 ^ v10630)
  t453 = (v10664 * v10619)
  t454 = (v10671 ^ v10384)
  t455 = (v10693 - v10166)
  t456 = (v10695 - v10204)
  t457 = (v10703 - v10242)
  t458 = (v10727 + v10719)
  t459 = (v10166 + v9042)
  t460 = (v10737 + v10204)
  t461 = (v10745 + v10242)
  t462 = (v10769 + v10761)
  t463 = (v10844 - v10846)
  t464 = (v10856 | v9546)
  t465 = (v10848 * v10858)
  t466 = (v10910 + v10865)
  t467 = -(v10912)
  t468 = (v10865 + v10932)
  t469 = -(v10936)
  t470 = (v10946 * v10954)
  t471 = (v10962 - v10928)
  t472 = (v10969 - v10944)
  t473 = (v10977 - v10956)
  t474 = (v10993 + v10985)
  t475 = (v11003 + v10928)
  t476 = (v11005 + v10956)
  t477 = (v11055 - v11062)
  t478 = (v11072 + v11064)
  t479 = (v11074 * v10869)
  t480 = (v11088 - v11062)
  t481 = (v11095 - v11082)
  t482 = (v11111 + v11103)
  t483 = (v11121 + v11082)
  t484 = (v11062 + v11125)
  t485 = -(v11125)
  t486 = (v11150 * v11143)
  t487 = (v11158 + v11133)
  t488 = (v11194 & v11204)
  t489 = (v11222 >> 0x23)
  t490 = zext<?>(v11240)
  t491 = zext<?>(v11256)
  t492 = zext<?>(v11280)
  t493 = (v11281 << 0x23)
  t494 = (v11183 - v11296)
  t495 = (v11340 - v8403)
  t496 = (v11342 - v10819)
  t497 = (v11358 + v11350)
  t498 = (v11303 * v11385)
  t499 = (v11392 + v11311)
  t500 = (v11424 | v9578)
  t501 = concat(extract<63:8>(v11241), ((v11431 == 0) ? 0x1 : 0x0))
  t502 = concat(extract<63:8>(v11241), (((v11431 == 0) ? 0x1 : 0x0) & 0xb6))
  t503 = zext<?>(v11450)
  t504 = (v11451 | v11143)
  t505 = (v11453 | v11460)
  t506 = (v11462 * v11360)
  t507 = (v11469 + v10836)
  t508 = (v11492 - v11311)
  t509 = (v11494 * v11385)
  t510 = (v11502 + v11311)
  t511 = (v11567 - v11560)
  t512 = (v11577 + v11569)
  t513 = concat(extract<63:8>(v11587), ~(v8082))
  t514 = concat(0x0, ~(v8082))
  t515 = zext<?>(v11601)
  t516 = zext<?>(v11604)
  t517 = zext<?>(v11694)
  t518 = zext<?>(v11702)
  t519 = zext<?>(v11710)
  t520 = (v11725 * v11718)
  t521 = (v11731 + v11727)
  t522 = (v11733 * v9159)
  t523 = (v12426 - v12457)
  t524 = (v12459 + v12450)
  t525 = (v12467 * v10858)
  t526 = (v12457 + v12475)
  t527 = -(v12479)
  t528 = (v12475 + v12501)
  t529 = (v12513 - v12497)
  t530 = (v12515 - v12501)
  t531 = (v12501 + v12497)
  t532 = -(v12505)
  t533 = (v12547 * v12549)
  t534 = (v12523 - v12551)
  t535 = (v12539 - v12551)
  t536 = (v12531 + v12551)
  t537 = (v12626 + v10675)
  t538 = (v12636 + v9042)
  t539 = (v12707 * v9751)
  t540 = (v12697 - v12715)
  t541 = (v12727 + v12719)
  t542 = (v12719 - v12737)
  t543 = (v12549 * v12741)
  t544 = (v12741 - v12749)
  t545 = (v12763 + v12753)
  t546 = (v12797 + v12715)
  t547 = (v12805 + v12737)
  t548 = (v12813 + v12761)
  t549 = (v12845 + v12837)
  t550 = (v12847 + v12286)
  t551 = (v13029 * v13027)
  t552 = (v13035 >> 0x20)
  t553 = (v13044 >> 0x3c)
  t554 = (v13037 >> (zext<64>(extract<7:0>(v13046)) & 0x3f))
  t555 = (v13053 ^ v13031)
  t556 = (v13062 * v13027)
  t557 = (v13069 ^ v13023)
  t558 = (v13025 << 0x30)
  t559 = (v13080 | v12919)
  t560 = (v13094 * v13073)
  t561 = -(v13096)
  t562 = (v13112 * v13073)
  t563 = (v13118 ^ v13023)
  t564 = (v13120 ^ v13114)
  t565 = (v13134 * v13073)
  t566 = (v13140 - v13136)
  t567 = (v13206 * v13204)
  t568 = (v13212 >> 0x20)
  t569 = (v13221 >> 0x3c)
  t570 = (v13214 >> (zext<64>(extract<7:0>(v13223)) & 0x3f))
  t571 = (v13230 ^ v13208)
  t572 = (v13237 * v13204)
  t573 = (v13244 ^ v13202)
  t574 = (v13255 * v13248)
  t575 = (v13261 ^ v13257)
  t576 = (v13270 * v13248)
  t577 = (v13276 ^ v13272)
  t578 = (v13285 * v13248)
  t579 = (v13291 ^ v13287)
  t580 = (v13310 * v13200)
  t581 = extract<127:64>((zext<?>(v13310) * zext<?>(v13200)))
  t582 = extract<63:0>(bvudiv(concat(v13313, v13312), 0x0))
  t583 = extract<63:0>(bvurem(concat(v13313, v13312), 0x0))
  t584 = extract<63:56>(v2048)
  t585 = extract<55:48>(v2048)
  t586 = extract<47:40>(v2048)
  t587 = extract<39:32>(v2048)
  t588 = extract<31:24>(v2048)
  t589 = extract<23:16>(v2048)
  t590 = extract<15:8>(v2048)
  t591 = extract<63:56>(v2050)
  t592 = extract<55:48>(v2050)
  t593 = extract<47:40>(v2050)
  t594 = extract<39:32>(v2050)
  t595 = extract<31:24>(v2050)
  t596 = extract<23:16>(v2050)
  t597 = extract<15:8>(v2050)
  t598 = extract<63:56>(v2054)
  t599 = extract<55:48>(v2054)
  t600 = extract<47:40>(v2054)
  t601 = extract<39:32>(v2054)
  t602 = extract<31:24>(v2054)
  t603 = extract<23:16>(v2054)
  t604 = extract<15:8>(v2054)
  t605 = extract<63:56>(v2058)
  t606 = extract<55:48>(v2058)
  t607 = extract<47:40>(v2058)
  t608 = extract<39:32>(v2058)
  t609 = extract<31:24>(v2058)
  t610 = extract<23:16>(v2058)
  t611 = extract<15:8>(v2058)
  t612 = extract<63:56>(v2056)
  t613 = extract<55:48>(v2056)
  t614 = extract<47:40>(v2056)
  t615 = extract<39:32>(v2056)
  t616 = extract<31:24>(v2056)
  t617 = extract<23:16>(v2056)
  t618 = extract<15:8>(v2056)
  t619 = extract<63:56>(v2051)
  t620 = extract<55:48>(v2051)
  t621 = extract<47:40>(v2051)
  t622 = extract<39:32>(v2051)
  t623 = extract<31:24>(v2051)
  t624 = extract<23:16>(v2051)
  t625 = extract<15:8>(v2051)
  t626 = extract<63:56>(v2053)
  t627 = extract<55:48>(v2053)
  t628 = extract<47:40>(v2053)
  t629 = extract<39:32>(v2053)
  t630 = extract<31:24>(v2053)
  t631 = extract<23:16>(v2053)
  t632 = extract<15:8>(v2053)
  t633 = extract<63:56>(v2055)
  t634 = extract<55:48>(v2055)
  t635 = extract<47:40>(v2055)
  t636 = extract<39:32>(v2055)
  t637 = extract<31:24>(v2055)
  t638 = extract<23:16>(v2055)
  t639 = extract<15:8>(v2055)
  t640 = extract<63:56>(v2057)
  t641 = extract<55:48>(v2057)
  t642 = extract<47:40>(v2057)
  t643 = extract<39:32>(v2057)
  t644 = extract<31:24>(v2057)
  t645 = extract<23:16>(v2057)
  t646 = extract<15:8>(v2057)
  t647 = extract<63:56>(v2403)
  t648 = extract<55:48>(v2403)
  t649 = extract<47:40>(v2403)
  t650 = extract<39:32>(v2403)
  t651 = extract<31:24>(v2403)
  t652 = extract<23:16>(v2403)
  t653 = extract<15:8>(v2403)
  t654 = extract<63:56>(v2059)
  t655 = extract<55:48>(v2059)
  t656 = extract<47:40>(v2059)
  t657 = extract<39:32>(v2059)
  t658 = extract<31:24>(v2059)
  t659 = extract<23:16>(v2059)
  t660 = extract<15:8>(v2059)
  t661 = extract<63:56>(v2049)
  t662 = extract<55:48>(v2049)
  t663 = extract<47:40>(v2049)
  t664 = extract<39:32>(v2049)
  t665 = extract<31:24>(v2049)
  t666 = extract<23:16>(v2049)
  t667 = extract<15:8>(v2049)
  t668 = extract<63:56>(v3046)
  t669 = extract<55:48>(v3046)
  t670 = extract<47:40>(v3046)
  t671 = extract<39:32>(v3046)
  t672 = extract<31:24>(v3046)
  t673 = extract<23:16>(v3046)
  t674 = extract<15:8>(v3046)
  t675 = extract<63:56>(v3059)
  t676 = extract<55:48>(v3059)
  t677 = extract<47:40>(v3059)
  t678 = extract<39:32>(v3059)
  t679 = extract<31:24>(v3059)
  t680 = extract<23:16>(v3059)
  t681 = extract<15:8>(v3059)
  t682 = extract<63:56>(v3085)
  t683 = extract<55:48>(v3085)
  t684 = extract<47:40>(v3085)
  t685 = extract<39:32>(v3085)
  t686 = extract<31:24>(v3085)
  t687 = extract<23:16>(v3085)
  t688 = extract<15:8>(v3085)
  t689 = extract<63:56>(v3098)
  t690 = extract<55:48>(v3098)
  t691 = extract<47:40>(v3098)
  t692 = extract<39:32>(v3098)
  t693 = extract<31:24>(v3098)
  t694 = extract<23:16>(v3098)
  t695 = extract<15:8>(v3098)
  t696 = extract<63:56>(v3139)
  t697 = extract<55:48>(v3139)
  t698 = extract<47:40>(v3139)
  t699 = extract<39:32>(v3139)
  t700 = extract<31:24>(v3139)
  t701 = extract<23:16>(v3139)
  t702 = extract<15:8>(v3139)
  t703 = extract<31:0>(v2053)
  t704 = extract<63:56>(v3168)
  t705 = extract<55:48>(v3168)
  t706 = extract<47:40>(v3168)
  t707 = extract<39:32>(v3168)
  t708 = extract<31:24>(v3168)
  t709 = extract<23:16>(v3168)
  t710 = extract<15:8>(v3168)
  t711 = extract<63:56>(v3181)
  t712 = extract<55:48>(v3181)
  t713 = extract<47:40>(v3181)
  t714 = extract<39:32>(v3181)
  t715 = extract<31:24>(v3181)
  t716 = extract<23:16>(v3181)
  t717 = extract<15:8>(v3181)
  t718 = extract<63:56>(v3207)
  t719 = extract<55:48>(v3207)
  t720 = extract<47:40>(v3207)
  t721 = extract<39:32>(v3207)
  t722 = extract<31:24>(v3207)
  t723 = extract<23:16>(v3207)
  t724 = extract<15:8>(v3207)
  t725 = extract<63:56>(v3222)
  t726 = extract<55:48>(v3222)
  t727 = extract<47:40>(v3222)
  t728 = extract<39:32>(v3222)
  t729 = extract<31:24>(v3222)
  t730 = extract<23:16>(v3222)
  t731 = extract<15:8>(v3222)
  t732 = extract<63:56>(v3166)
  t733 = extract<55:48>(v3166)
  t734 = extract<47:40>(v3166)
  t735 = extract<39:32>(v3166)
  t736 = extract<63:56>(v3817)
  t737 = extract<55:48>(v3817)
  t738 = extract<47:40>(v3817)
  t739 = extract<39:32>(v3817)
  t740 = extract<63:56>(v3842)
  t741 = extract<55:48>(v3842)
  t742 = extract<47:40>(v3842)
  t743 = extract<39:32>(v3842)
  t744 = extract<31:0>(v4004)
  t745 = extract<31:0>(v4076)
  t746 = extract<31:0>(v4150)
  t747 = extract<31:0>(v4223)
  t748 = extract<63:56>(v4319)
  t749 = extract<55:48>(v4319)
  t750 = extract<47:40>(v4319)
  t751 = extract<39:32>(v4319)
  t752 = extract<31:0>(v4371)
  t753 = (v4410 - v4417)
  t754 = (extract<31:0>(v4429) & extract<31:0>(v4352))
  t755 = extract<63:56>(v4432)
  t756 = extract<55:48>(v4432)
  t757 = extract<47:40>(v4432)
  t758 = extract<39:32>(v4432)
  t759 = extract<31:24>(v4431)
  t760 = extract<23:16>(v4431)
  t761 = extract<15:8>(v4431)
  t762 = extract<31:0>(v4469)
  t763 = extract<31:0>(v4542)
  t764 = ((v4637 == 0) ? 0x1 : 0x0)
  t765 = extract<31:0>(v4660)
  t766 = ((v4713 == 0) ? 0x1 : 0x0)
  t767 = extract<31:0>(v4745)
  t768 = extract<63:56>(v4775)
  t769 = extract<55:48>(v4775)
  t770 = extract<47:40>(v4775)
  t771 = extract<39:32>(v4775)
  t772 = (v4808 - v4815)
  t773 = ((v4823 == 0) ? 0x1 : 0x0)
  t774 = extract<31:0>(v4870)
  t775 = extract<63:56>(v4909)
  t776 = extract<55:48>(v4909)
  t777 = extract<47:40>(v4909)
  t778 = extract<39:32>(v4909)
  t779 = extract<31:24>(v4909)
  t780 = extract<23:16>(v4909)
  t781 = extract<15:8>(v4909)
  t782 = extract<31:0>(v4988)
  t783 = extract<31:0>(v5061)
  t784 = extract<31:0>(v5133)
  t785 = extract<31:0>(v5254)
  t786 = (v5300 - v5307)
  t787 = extract<31:0>(v5345)
  t788 = extract<63:56>(v4967)
  t789 = extract<55:48>(v4967)
  t790 = extract<47:40>(v4967)
  t791 = extract<39:32>(v4967)
  t792 = extract<31:24>(v4967)
  t793 = extract<23:16>(v4967)
  t794 = extract<15:8>(v4967)
  t795 = extract<31:0>(v5472)
  t796 = extract<31:0>(v5555)
  t797 = (v5659 - v5666)
  t798 = extract<31:0>(v5683)
  t799 = extract<31:0>(v5712)
  t800 = (v5760 - v5767)
  t801 = extract<31:0>(v5803)
  t802 = (v5842 - v5849)
  t803 = ((v5857 == 1) ? 0x1 : 0x0)
  t804 = extract<31:0>(v5861)
  t805 = extract<31:0>(v5784)
  t806 = (v5870 & extract<31:0>(v5861))
  t807 = extract<31:0>(v5905)
  t808 = extract<63:56>(v6023)
  t809 = extract<55:48>(v6023)
  t810 = extract<47:40>(v6023)
  t811 = extract<39:32>(v6023)
  t812 = extract<31:24>(v6023)
  t813 = extract<23:16>(v6023)
  t814 = extract<15:8>(v6023)
  t815 = extract<63:56>(v6031)
  t816 = extract<55:48>(v6031)
  t817 = extract<47:40>(v6031)
  t818 = extract<39:32>(v6031)
  t819 = extract<31:24>(v6031)
  t820 = extract<23:16>(v6031)
  t821 = extract<15:8>(v6031)
  t822 = extract<63:56>(v6158)
  t823 = extract<55:48>(v6158)
  t824 = extract<47:40>(v6158)
  t825 = extract<39:32>(v6158)
  t826 = extract<31:24>(v6158)
  t827 = extract<23:16>(v6158)
  t828 = extract<15:8>(v6158)
  t829 = extract<63:56>(v6321)
  t830 = extract<55:48>(v6321)
  t831 = extract<47:40>(v6321)
  t832 = extract<39:32>(v6321)
  t833 = extract<31:24>(v6321)
  t834 = extract<23:16>(v6321)
  t835 = extract<15:8>(v6321)
  t836 = extract<31:0>(v6638)
  t837 = (v6645 | extract<31:0>(v6631))
  t838 = (v6624 - v6617)
  t839 = ((extract<31:0>(v6638) + extract<31:0>(v6631)) + zext<?>(v6658))
  t840 = (v6624 - v6673)
  t841 = (v6664 - (v6648 + zext<?>(v6682)))
  t842 = extract<63:56>(v6762)
  t843 = extract<55:48>(v6762)
  t844 = extract<47:40>(v6762)
  t845 = extract<39:32>(v6762)
  t846 = extract<31:24>(v6762)
  t847 = extract<23:16>(v6762)
  t848 = extract<15:8>(v6762)
  t849 = extract<31:0>(v6892)
  t850 = ((((v4823 == 0) ? 0x1 : 0x0) | ((v4713 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4637 == 0) ? 0x1 : 0x0)))
  t851 = zext<?>(v6912)
  t852 = extract<63:56>(v7073)
  t853 = extract<55:48>(v7073)
  t854 = extract<47:40>(v7073)
  t855 = extract<39:32>(v7073)
  t856 = extract<31:24>(v7073)
  t857 = extract<23:16>(v7073)
  t858 = extract<15:8>(v7073)
  t859 = extract<63:56>(v7174)
  t860 = extract<55:48>(v7174)
  t861 = extract<47:40>(v7174)
  t862 = extract<39:32>(v7174)
  t863 = extract<31:24>(v7174)
  t864 = extract<23:16>(v7174)
  t865 = extract<15:8>(v7174)
  t866 = extract<63:56>(v7345)
  t867 = extract<55:48>(v7345)
  t868 = extract<47:40>(v7345)
  t869 = extract<39:32>(v7345)
  t870 = extract<31:24>(v7345)
  t871 = extract<23:16>(v7345)
  t872 = extract<15:8>(v7345)
  t873 = extract<63:56>(v7576)
  t874 = extract<55:48>(v7576)
  t875 = extract<47:40>(v7576)
  t876 = extract<39:32>(v7576)
  t877 = extract<31:24>(v7576)
  t878 = extract<23:16>(v7576)
  t879 = extract<15:8>(v7576)
  t880 = extract<31:0>(v7676)
  t881 = extract<31:0>(v7734)
  t882 = extract<31:0>(v7807)
  t883 = extract<31:0>(v7879)
  t884 = extract<31:0>(v7953)
  t885 = (((extract<7:0>(v7676) ^ (((v8050 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)) ^ extract<7:0>(v7667))))) & (extract<7:0>(v7676) ^ 0x49)) ^ (((v8050 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7676) ^ extract<7:0>(v7667)) & (extract<7:0>(v7676) ^ 0x49)) ^ extract<7:0>(v7667)))))
  t886 = zext<?>(v8082)
  t887 = extract<63:56>(v8239)
  t888 = extract<55:48>(v8239)
  t889 = extract<47:40>(v8239)
  t890 = extract<39:32>(v8239)
  t891 = extract<31:24>(v8239)
  t892 = extract<23:16>(v8239)
  t893 = extract<15:8>(v8239)
  t894 = extract<63:56>(v8090)
  t895 = extract<55:48>(v8090)
  t896 = extract<47:40>(v8090)
  t897 = extract<39:32>(v8090)
  t898 = extract<31:24>(v8083)
  t899 = extract<23:16>(v8083)
  t900 = extract<15:8>(v8083)
  t901 = extract<63:56>(v9042)
  t902 = extract<55:48>(v9042)
  t903 = extract<47:40>(v9042)
  t904 = extract<39:32>(v9042)
  t905 = extract<31:24>(v9042)
  t906 = extract<23:16>(v9042)
  t907 = extract<15:8>(v9042)
  t908 = extract<63:56>(v9055)
  t909 = extract<55:48>(v9055)
  t910 = extract<47:40>(v9055)
  t911 = extract<39:32>(v9055)
  t912 = extract<31:24>(v9055)
  t913 = extract<23:16>(v9055)
  t914 = extract<15:8>(v9055)
  t915 = extract<63:56>(v9068)
  t916 = extract<55:48>(v9068)
  t917 = extract<47:40>(v9068)
  t918 = extract<39:32>(v9068)
  t919 = extract<31:24>(v9068)
  t920 = extract<23:16>(v9068)
  t921 = extract<15:8>(v9068)
  t922 = extract<63:56>(v9081)
  t923 = extract<55:48>(v9081)
  t924 = extract<47:40>(v9081)
  t925 = extract<39:32>(v9081)
  t926 = extract<31:24>(v9081)
  t927 = extract<23:16>(v9081)
  t928 = extract<15:8>(v9081)
  t929 = extract<63:56>(v9094)
  t930 = extract<55:48>(v9094)
  t931 = extract<47:40>(v9094)
  t932 = extract<39:32>(v9094)
  t933 = extract<31:24>(v9094)
  t934 = extract<23:16>(v9094)
  t935 = extract<15:8>(v9094)
  t936 = extract<63:56>(v9107)
  t937 = extract<55:48>(v9107)
  t938 = extract<47:40>(v9107)
  t939 = extract<39:32>(v9107)
  t940 = extract<31:24>(v9107)
  t941 = extract<23:16>(v9107)
  t942 = extract<15:8>(v9107)
  t943 = extract<63:56>(v9133)
  t944 = extract<55:48>(v9133)
  t945 = extract<47:40>(v9133)
  t946 = extract<39:32>(v9133)
  t947 = extract<31:24>(v9133)
  t948 = extract<23:16>(v9133)
  t949 = extract<15:8>(v9133)
  t950 = extract<63:56>(v9159)
  t951 = extract<55:48>(v9159)
  t952 = extract<47:40>(v9159)
  t953 = extract<39:32>(v9159)
  t954 = extract<31:24>(v9159)
  t955 = extract<23:16>(v9159)
  t956 = extract<15:8>(v9159)
  t957 = extract<63:56>(v9172)
  t958 = extract<55:48>(v9172)
  t959 = extract<47:40>(v9172)
  t960 = extract<39:32>(v9172)
  t961 = extract<31:24>(v9172)
  t962 = extract<23:16>(v9172)
  t963 = extract<15:8>(v9172)
  t964 = extract<31:0>(v9332)
  t965 = extract<31:0>(v9409)
  t966 = extract<31:0>(v9483)
  t967 = extract<63:56>(v9578)
  t968 = extract<55:48>(v9578)
  t969 = extract<47:40>(v9578)
  t970 = extract<39:32>(v9578)
  t971 = extract<31:24>(v9578)
  t972 = extract<23:16>(v9578)
  t973 = extract<15:8>(v9578)
  t974 = extract<31:0>(v9615)
  t975 = extract<63:56>(v9679)
  t976 = extract<55:48>(v9679)
  t977 = extract<47:40>(v9679)
  t978 = extract<39:32>(v9679)
  t979 = extract<31:24>(v9679)
  t980 = extract<23:16>(v9679)
  t981 = extract<15:8>(v9679)
  t982 = (0x1 & ((v9583 == 1) ? 0x1 : 0x0))
  t983 = zext<?>(v9701)
  t984 = extract<31:0>(v9722)
  t985 = (extract<31:0>(v9699) & v9702)
  t986 = extract<63:56>(v9751)
  t987 = extract<55:48>(v9751)
  t988 = extract<47:40>(v9751)
  t989 = extract<39:32>(v9751)
  t990 = extract<31:24>(v9750)
  t991 = extract<23:16>(v9750)
  t992 = extract<15:8>(v9750)
  t993 = extract<31:0>(v9841)
  t994 = (0x1 & v8303)
  t995 = zext<?>(v10215)
  t996 = extract<63:56>(v10217)
  t997 = extract<55:48>(v10217)
  t998 = extract<47:40>(v10217)
  t999 = extract<39:32>(v10217)
  t1000 = extract<31:24>(v10216)
  t1001 = extract<23:16>(v10216)
  t1002 = extract<15:8>(v10216)
  t1003 = extract<31:0>(v10283)
  t1004 = extract<31:0>(v10356)
  t1005 = extract<31:0>(v10423)
  t1006 = extract<31:0>(v10548)
  t1007 = (v10587 - v10594)
  t1008 = extract<31:0>(v10636)
  t1009 = extract<63:56>(v10675)
  t1010 = extract<55:48>(v10675)
  t1011 = extract<47:40>(v10675)
  t1012 = extract<39:32>(v10675)
  t1013 = extract<31:24>(v10675)
  t1014 = extract<23:16>(v10675)
  t1015 = extract<15:8>(v10675)
  t1016 = extract<63:56>(v10796)
  t1017 = extract<55:48>(v10796)
  t1018 = extract<47:40>(v10796)
  t1019 = extract<39:32>(v10796)
  t1020 = extract<31:24>(v10796)
  t1021 = extract<23:16>(v10796)
  t1022 = extract<15:8>(v10796)
  t1023 = extract<63:56>(v10858)
  t1024 = extract<55:48>(v10858)
  t1025 = extract<47:40>(v10858)
  t1026 = extract<39:32>(v10858)
  t1027 = extract<31:24>(v10858)
  t1028 = extract<23:16>(v10858)
  t1029 = extract<15:8>(v10858)
  t1030 = extract<63:56>(v11034)
  t1031 = extract<55:48>(v11034)
  t1032 = extract<47:40>(v11034)
  t1033 = extract<39:32>(v11034)
  t1034 = extract<31:24>(v11034)
  t1035 = extract<23:16>(v11034)
  t1036 = extract<15:8>(v11034)
  t1037 = extract<63:56>(v11162)
  t1038 = extract<55:48>(v11162)
  t1039 = extract<47:40>(v11162)
  t1040 = extract<39:32>(v11162)
  t1041 = extract<31:24>(v11162)
  t1042 = extract<23:16>(v11162)
  t1043 = extract<15:8>(v11162)
  t1044 = extract<31:0>(v11224)
  t1045 = (extract<31:0>(v11224) + zext<?>(v11250))
  t1046 = (v11256 - (v11240 + zext<?>(v11274)))
  t1047 = extract<63:56>(v11396)
  t1048 = extract<55:48>(v11396)
  t1049 = extract<47:40>(v11396)
  t1050 = extract<39:32>(v11396)
  t1051 = extract<31:24>(v11396)
  t1052 = extract<23:16>(v11396)
  t1053 = extract<15:8>(v11396)
  t1054 = (((v11431 == 0) ? 0x1 : 0x0) & 0xb6)
  t1055 = zext<?>(v11449)
  t1056 = extract<63:56>(v11473)
  t1057 = extract<55:48>(v11473)
  t1058 = extract<47:40>(v11473)
  t1059 = extract<39:32>(v11473)
  t1060 = extract<31:24>(v11473)
  t1061 = extract<23:16>(v11473)
  t1062 = extract<15:8>(v11473)
  t1063 = extract<63:56>(v11506)
  t1064 = extract<55:48>(v11506)
  t1065 = extract<47:40>(v11506)
  t1066 = extract<39:32>(v11506)
  t1067 = extract<31:24>(v11506)
  t1068 = extract<23:16>(v11506)
  t1069 = extract<15:8>(v11506)
  t1070 = ~(v8082)
  t1071 = zext<?>(v11600)
  t1072 = (v11601 & 0x1)
  t1073 = extract<31:0>(v10858)
  t1074 = (v11694 | 0x1)
  t1075 = (v11702 & v11604)
  t1076 = extract<63:56>(v11741)
  t1077 = extract<55:48>(v11741)
  t1078 = extract<47:40>(v11741)
  t1079 = extract<39:32>(v11741)
  t1080 = extract<31:24>(v11741)
  t1081 = extract<23:16>(v11741)
  t1082 = extract<15:8>(v11741)
  t1083 = extract<63:56>(v12286)
  t1084 = extract<55:48>(v12286)
  t1085 = extract<47:40>(v12286)
  t1086 = extract<39:32>(v12286)
  t1087 = extract<31:24>(v12286)
  t1088 = extract<23:16>(v12286)
  t1089 = extract<15:8>(v12286)
  t1090 = extract<63:56>(v12299)
  t1091 = extract<55:48>(v12299)
  t1092 = extract<47:40>(v12299)
  t1093 = extract<39:32>(v12299)
  t1094 = extract<31:24>(v12299)
  t1095 = extract<23:16>(v12299)
  t1096 = extract<15:8>(v12299)
  t1097 = extract<63:56>(v12312)
  t1098 = extract<55:48>(v12312)
  t1099 = extract<47:40>(v12312)
  t1100 = extract<39:32>(v12312)
  t1101 = extract<31:24>(v12312)
  t1102 = extract<23:16>(v12312)
  t1103 = extract<15:8>(v12312)
  t1104 = extract<63:56>(v12325)
  t1105 = extract<55:48>(v12325)
  t1106 = extract<47:40>(v12325)
  t1107 = extract<39:32>(v12325)
  t1108 = extract<31:24>(v12325)
  t1109 = extract<23:16>(v12325)
  t1110 = extract<15:8>(v12325)
  t1111 = extract<63:56>(v12338)
  t1112 = extract<55:48>(v12338)
  t1113 = extract<47:40>(v12338)
  t1114 = extract<39:32>(v12338)
  t1115 = extract<31:24>(v12338)
  t1116 = extract<23:16>(v12338)
  t1117 = extract<15:8>(v12338)
  t1118 = extract<63:56>(v12351)
  t1119 = extract<55:48>(v12351)
  t1120 = extract<47:40>(v12351)
  t1121 = extract<39:32>(v12351)
  t1122 = extract<31:24>(v12351)
  t1123 = extract<23:16>(v12351)
  t1124 = extract<15:8>(v12351)
  t1125 = extract<63:56>(v12403)
  t1126 = extract<55:48>(v12403)
  t1127 = extract<47:40>(v12403)
  t1128 = extract<39:32>(v12403)
  t1129 = extract<31:24>(v12403)
  t1130 = extract<23:16>(v12403)
  t1131 = extract<15:8>(v12403)
  t1132 = extract<63:56>(v12607)
  t1133 = extract<55:48>(v12607)
  t1134 = extract<47:40>(v12607)
  t1135 = extract<39:32>(v12607)
  t1136 = extract<31:24>(v12607)
  t1137 = extract<23:16>(v12607)
  t1138 = extract<15:8>(v12607)
  t1139 = extract<63:56>(v12650)
  t1140 = extract<55:48>(v12650)
  t1141 = extract<47:40>(v12650)
  t1142 = extract<39:32>(v12650)
  t1143 = extract<31:24>(v12650)
  t1144 = extract<23:16>(v12650)
  t1145 = extract<15:8>(v12650)
  t1146 = extract<63:56>(v12901)
  t1147 = extract<55:48>(v12901)
  t1148 = extract<47:40>(v12901)
  t1149 = extract<39:32>(v12901)
  t1150 = extract<31:24>(v12901)
  t1151 = extract<23:16>(v12901)
  t1152 = extract<15:8>(v12901)
  t1153 = extract<63:56>(v12909)
  t1154 = extract<55:48>(v12909)
  t1155 = extract<47:40>(v12909)
  t1156 = extract<39:32>(v12909)
  t1157 = extract<31:24>(v12909)
  t1158 = extract<23:16>(v12909)
  t1159 = extract<15:8>(v12909)
  t1160 = extract<63:56>(v12941)
  t1161 = extract<55:48>(v12941)
  t1162 = extract<47:40>(v12941)
  t1163 = extract<39:32>(v12941)
  t1164 = extract<31:24>(v12941)
  t1165 = extract<23:16>(v12941)
  t1166 = extract<15:8>(v12941)
  t1167 = extract<63:56>(v12939)
  t1168 = extract<55:48>(v12939)
  t1169 = extract<47:40>(v12939)
  t1170 = extract<39:32>(v12939)
  t1171 = extract<31:24>(v12939)
  t1172 = extract<23:16>(v12939)
  t1173 = extract<15:8>(v12939)
  t1174 = extract<63:56>(v13023)
  t1175 = extract<55:48>(v13023)
  t1176 = extract<47:40>(v13023)
  t1177 = extract<39:32>(v13023)
  t1178 = extract<31:24>(v13023)
  t1179 = extract<23:16>(v13023)
  t1180 = extract<15:8>(v13023)
  t1181 = extract<63:56>(v13060)
  t1182 = extract<55:48>(v13060)
  t1183 = extract<47:40>(v13060)
  t1184 = extract<39:32>(v13060)
  t1185 = extract<31:24>(v13060)
  t1186 = extract<23:16>(v13060)
  t1187 = extract<15:8>(v13060)
  t1188 = extract<63:56>(v13073)
  t1189 = extract<55:48>(v13073)
  t1190 = extract<47:40>(v13073)
  t1191 = extract<39:32>(v13073)
  t1192 = extract<31:24>(v13073)
  t1193 = extract<23:16>(v13073)
  t1194 = extract<15:8>(v13073)
  t1195 = (v13278 & v13263)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412c7bd1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140668bb5: mov rbp, rsp
    rbp = v2770;

    // 0x140668bbf: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140668bc7: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140668c20: mov r10, rcx
    r10 = v2883;

    // 0x140668c42: mov rax, rsi
    rax = v2792;

    // 0x140668cac: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140668cb7: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140668cc3: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140668cd8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140668ce4: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x140668cf0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140668d16: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140668d25: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140668d34: mov r9d, dword ptr [r12 + 0xf8]
    r9 = t1;

    // 0x140668d3c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140668d48: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140668d66: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140668d75: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x140668d7d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140668de8: sub rdx, rcx
    rdx = v3344;

    // 0x140668e22: add rcx, rbx
    rcx = v2917;

    // 0x140668e90: mov rcx, rdx
    rcx = v3537;

    // 0x140668f08: mov rcx, rdi
    rcx = v3111;

    // 0x140668f3b: mov rcx, r15
    rcx = v3098;

    // 0x140668f3e: sub rcx, rbx
    rcx = t2;

    // 0x140668f41: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2883;

    // 0x140668f49: sub rdx, rcx
    rdx = v3771;

    // 0x140668f5d: mov rdx, qword ptr [r8 + rbx]
    rdx = v3166;

    // 0x140668f68: add rcx, rbx
    rcx = v2917;

    // 0x140668f6f: mov r8, qword ptr [r10 + rcx]
    r8 = v3166;

    // 0x140668faf: add rbx, rax
    rbx = v2917;

    // 0x140668fb2: sub rcx, rax
    rcx = v3894;

    // 0x140668fda: sub r12, r8
    r12 = t3;

    // 0x140668fe7: mov r15, r13
    r15 = v3220;

    // 0x140668fea: xor r15, r9
    r15 = t4;

    // 0x140668fed: imul r15, r9
    r15 = t5;

    // 0x140668ff1: mov rdx, r15
    rdx = v3998;

    // 0x140668ff4: shr rdx, 0x3c
    rdx = t6;

    // 0x140668fff: mov r8, r15
    r8 = v3998;

    // 0x140669004: shr r8, cl
    r8 = t7;

    // 0x140669007: mov ecx, edx
    rcx = t8;

    // 0x140669009: shr r8, cl
    r8 = t9;

    // 0x140669016: add rsi, r12
    rsi = t10;

    // 0x140669023: mov rdx, r13
    rdx = v3220;

    // 0x140669026: xor rdx, r10
    rdx = t11;

    // 0x140669029: imul rdx, r10
    rdx = t12;

    // 0x14066902d: mov rdi, rdx
    rdi = v4070;

    // 0x140669030: shr rdi, 0x3c
    rdi = t13;

    // 0x140669034: mov r12, rdx
    r12 = v4070;

    // 0x140669039: shr r12, cl
    r12 = t14;

    // 0x14066903c: mov ecx, edi
    rcx = t15;

    // 0x14066903e: shr r12, cl
    r12 = t16;

    // 0x140669041: xor r8, r15
    r8 = t17;

    // 0x140669044: imul r8, r9
    r8 = t18;

    // 0x140669048: xor r12, rdx
    r12 = t19;

    // 0x14066904b: imul r12, r10
    r12 = t20;

    // 0x14066904f: xor r12, r8
    r12 = t21;

    // 0x14066905c: mov r9, r13
    r9 = v3220;

    // 0x14066905f: xor r9, rdi
    r9 = t22;

    // 0x140669062: imul r9, rdi
    r9 = t23;

    // 0x140669066: mov rdx, r9
    rdx = v4144;

    // 0x140669069: shr rdx, 0x3c
    rdx = t24;

    // 0x14066906d: mov r10, r9
    r10 = v4144;

    // 0x140669072: shr r10, cl
    r10 = t25;

    // 0x140669075: mov ecx, edx
    rcx = t26;

    // 0x140669077: shr r10, cl
    r10 = t27;

    // 0x140669084: add r15, r12
    r15 = t28;

    // 0x140669087: xor r10, r9
    r10 = t29;

    // 0x14066908a: imul r10, rdi
    r10 = t30;

    // 0x14066908e: xor r10, r8
    r10 = t31;

    // 0x14066909b: mov r9, r13
    r9 = v3220;

    // 0x14066909e: xor r9, rdi
    r9 = t32;

    // 0x1406690a1: imul r9, rdi
    r9 = t33;

    // 0x1406690a5: mov rdx, r9
    rdx = v4217;

    // 0x1406690a8: shr rdx, 0x3c
    rdx = t34;

    // 0x1406690ac: mov r12, r9
    r12 = v4217;

    // 0x1406690b1: shr r12, cl
    r12 = t35;

    // 0x1406690b4: mov ecx, edx
    rcx = t36;

    // 0x1406690b6: shr r12, cl
    r12 = t37;

    // 0x1406690c3: xor rcx, r10
    rcx = t38;

    // 0x1406690c6: xor r12, r9
    r12 = t39;

    // 0x1406690c9: imul r12, rdi
    r12 = t40;

    // 0x1406690cd: xor r12, r8
    r12 = t41;

    // 0x1406690da: xor rdx, r12
    rdx = t42;

    // 0x1406690e1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3932;

    // 0x1406690f1: add rsi, qword ptr [rbp - 0x48]
    rsi = v3842;

    // 0x1406690fc: or rdx, rcx
    rdx = t43;

    // 0x1406690ff: sete r10b
    r10 = t44;

    // 0x14066910d: mov r9, r13
    r9 = v3220;

    // 0x140669110: xor r9, rdi
    r9 = t45;

    // 0x140669113: imul r9, rdi
    r9 = t46;

    // 0x140669117: mov rdx, r9
    rdx = v4365;

    // 0x14066911a: shr rdx, 0x3c
    rdx = t47;

    // 0x14066911e: mov r12, r9
    r12 = v4365;

    // 0x140669123: shr r12, cl
    r12 = t48;

    // 0x140669126: mov ecx, edx
    rcx = t49;

    // 0x140669128: shr r12, cl
    r12 = t50;

    // 0x14066912b: xor r12, r9
    r12 = t51;

    // 0x14066912e: imul r12, rdi
    r12 = t52;

    // 0x140669132: xor r12, r8
    r12 = t53;

    // 0x140669147: sete al
    rax = t54;

    // 0x14066914a: and eax, r10d
    rax = t55;

    // 0x14066914d: mov rsi, rax
    rsi = v4432;

    // 0x14066915e: mov r9, r13
    r9 = v3220;

    // 0x140669161: xor r9, rdi
    r9 = t56;

    // 0x140669164: imul r9, rdi
    r9 = t57;

    // 0x140669168: mov rdx, r9
    rdx = v4463;

    // 0x14066916b: shr rdx, 0x3c
    rdx = t58;

    // 0x140669176: mov r8, r9
    r8 = v4463;

    // 0x14066917b: shr r8, cl
    r8 = t59;

    // 0x14066917e: mov ecx, edx
    rcx = t60;

    // 0x140669180: shr r8, cl
    r8 = t61;

    // 0x140669183: xor r8, r9
    r8 = t62;

    // 0x140669186: imul r8, rdi
    r8 = t63;

    // 0x140669194: mov r10, r13
    r10 = v3220;

    // 0x140669197: xor r10, rdi
    r10 = t64;

    // 0x14066919a: imul r10, rdi
    r10 = t65;

    // 0x14066919e: mov rdx, r10
    rdx = v4536;

    // 0x1406691a1: shr rdx, 0x3c
    rdx = t66;

    // 0x1406691a5: mov r9, r10
    r9 = v4536;

    // 0x1406691aa: shr r9, cl
    r9 = t67;

    // 0x1406691ad: mov ecx, edx
    rcx = t68;

    // 0x1406691af: shr r9, cl
    r9 = t69;

    // 0x1406691b2: xor r9, r10
    r9 = t70;

    // 0x1406691b5: imul r9, rdi
    r9 = t71;

    // 0x1406691b9: imul r15, rsi
    r15 = t72;

    // 0x1406691d8: sub r10, r15
    r10 = t73;

    // 0x1406691df: xor r9, r8
    r9 = t74;

    // 0x1406691ec: xor r12, r9
    r12 = t75;

    // 0x1406691fd: mov rdx, r13
    rdx = v3220;

    // 0x140669200: xor rdx, rsi
    rdx = t76;

    // 0x140669203: imul rdx, rsi
    rdx = t77;

    // 0x140669207: mov rdi, rdx
    rdi = v4654;

    // 0x14066920a: shr rdi, 0x3c
    rdi = t78;

    // 0x14066920e: mov r9, rdx
    r9 = v4654;

    // 0x140669213: shr r9, cl
    r9 = t79;

    // 0x140669216: mov ecx, edi
    rcx = t80;

    // 0x140669218: shr r9, cl
    r9 = t81;

    // 0x14066921b: xor r9, rdx
    r9 = t82;

    // 0x14066921e: imul r9, rsi
    r9 = t83;

    // 0x140669222: xor r9, r8
    r9 = t84;

    // 0x14066922f: xor rcx, r9
    rcx = t85;

    // 0x140669236: or rcx, r12
    rcx = t86;

    // 0x140669239: sete sil
    rsi = t87;

    // 0x140669247: mov r9, r13
    r9 = v3220;

    // 0x14066924a: xor r9, rdi
    r9 = t88;

    // 0x14066924d: imul r9, rdi
    r9 = t89;

    // 0x140669251: mov rdx, r9
    rdx = v4739;

    // 0x140669254: shr rdx, 0x3c
    rdx = t90;

    // 0x140669258: mov r12, r9
    r12 = v4739;

    // 0x14066925d: shr r12, cl
    r12 = t91;

    // 0x140669260: mov ecx, edx
    rcx = t92;

    // 0x140669262: shr r12, cl
    r12 = t93;

    // 0x140669265: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4300;

    // 0x140669269: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4319;

    // 0x140669271: xor r12, r9
    r12 = t94;

    // 0x140669274: imul r12, rdi
    r12 = t95;

    // 0x14066927e: xor r12, r8
    r12 = t96;

    // 0x140669293: sete dl
    rdx = t97;

    // 0x1406692a0: mov r9, rdx
    r9 = v4835;

    // 0x1406692b1: xor r13, rsi
    r13 = t98;

    // 0x1406692b4: imul r13, rsi
    r13 = t99;

    // 0x1406692b8: mov rdx, r13
    rdx = v4864;

    // 0x1406692bb: shr rdx, 0x3c
    rdx = t100;

    // 0x1406692bf: mov rdi, r13
    rdi = v4864;

    // 0x1406692c4: shr rdi, cl
    rdi = t101;

    // 0x1406692c7: mov ecx, edx
    rcx = t102;

    // 0x1406692c9: shr rdi, cl
    rdi = t103;

    // 0x1406692cc: xor rdi, r13
    rdi = t104;

    // 0x1406692cf: imul rdi, rsi
    rdi = t105;

    // 0x1406692d3: xor rdi, r8
    rdi = t106;

    // 0x1406692dd: add r10, r15
    r10 = v4581;

    // 0x1406692e0: mov rax, rdi
    rax = v4909;

    // 0x1406692e3: sub rax, r10
    rax = t107;

    // 0x1406692f0: add rcx, rax
    rcx = t108;

    // 0x1406692f7: add rcx, r10
    rcx = v4927;

    // 0x1406692fa: mov r15, rcx
    r15 = v4959;

    // 0x140669307: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3842;

    // 0x14066930b: mov r9, rsi
    r9 = v4971;

    // 0x14066930e: xor r9, rdi
    r9 = t109;

    // 0x140669311: imul r9, rdi
    r9 = t110;

    // 0x140669315: mov rdx, r9
    rdx = v4982;

    // 0x140669318: shr rdx, 0x3c
    rdx = t111;

    // 0x140669323: mov r8, r9
    r8 = v4982;

    // 0x140669328: shr r8, cl
    r8 = t112;

    // 0x14066932b: mov ecx, edx
    rcx = t113;

    // 0x14066932d: shr r8, cl
    r8 = t114;

    // 0x140669330: xor r8, r9
    r8 = t115;

    // 0x140669333: imul r8, rdi
    r8 = t116;

    // 0x140669341: mov r10, rsi
    r10 = v4971;

    // 0x140669344: xor r10, r9
    r10 = t117;

    // 0x140669347: imul r10, r9
    r10 = t118;

    // 0x14066934b: mov rdx, r10
    rdx = v5055;

    // 0x14066934e: shr rdx, 0x3c
    rdx = t119;

    // 0x140669352: mov rdi, r10
    rdi = v5055;

    // 0x140669357: shr rdi, cl
    rdi = t120;

    // 0x14066935a: mov ecx, edx
    rcx = t121;

    // 0x14066935c: shr rdi, cl
    rdi = t122;

    // 0x14066935f: xor rdi, r10
    rdi = t123;

    // 0x140669362: imul rdi, r9
    rdi = t124;

    // 0x140669366: xor r8, rdi
    r8 = t125;

    // 0x140669373: xor r10, r8
    r10 = t126;

    // 0x140669380: mov r9, rsi
    r9 = v4971;

    // 0x140669383: xor r9, r8
    r9 = t127;

    // 0x140669386: imul r9, r8
    r9 = t128;

    // 0x14066938a: mov rdx, r9
    rdx = v5127;

    // 0x14066938d: shr rdx, 0x3c
    rdx = t129;

    // 0x140669391: mov rbx, r9
    rbx = v5127;

    // 0x140669396: shr rbx, cl
    rbx = t130;

    // 0x140669399: mov ecx, edx
    rcx = t131;

    // 0x14066939b: shr rbx, cl
    rbx = t132;

    // 0x14066939e: xor rbx, r9
    rbx = t133;

    // 0x1406693a1: imul rbx, r8
    rbx = t134;

    // 0x1406693a5: xor rbx, rdi
    rbx = t135;

    // 0x1406693b2: xor rcx, rbx
    rcx = t136;

    // 0x1406693b8: mov r11, qword ptr [rbp - 0x18]
    r11 = v2883;

    // 0x1406693c9: sub r8, r15
    r8 = t137;

    // 0x1406693d7: mov r12, r8
    r12 = v5222;

    // 0x1406693da: or rcx, r10
    rcx = t138;

    // 0x1406693dd: sete r10b
    r10 = t139;

    // 0x1406693eb: mov r9, rsi
    r9 = v4971;

    // 0x1406693ee: xor r9, r8
    r9 = t140;

    // 0x1406693f1: imul r9, r8
    r9 = t141;

    // 0x1406693f5: mov rdx, r9
    rdx = v5248;

    // 0x1406693f8: shr rdx, 0x3c
    rdx = t142;

    // 0x1406693fc: mov rbx, r9
    rbx = v5248;

    // 0x140669401: shr rbx, cl
    rbx = t143;

    // 0x140669404: mov ecx, edx
    rcx = t144;

    // 0x140669406: shr rbx, cl
    rbx = t145;

    // 0x140669409: and r10b, r11b
    r10 = t146;

    // 0x14066940c: xor rbx, r9
    rbx = t147;

    // 0x14066940f: imul rbx, r8
    rbx = t148;

    // 0x140669413: xor rbx, rdi
    rbx = t149;

    // 0x140669425: sete dl
    rdx = t150;

    // 0x140669428: mov r11, rdx
    r11 = v5324;

    // 0x140669435: mov rbx, rsi
    rbx = v4971;

    // 0x140669438: xor rbx, r9
    rbx = t151;

    // 0x14066943b: imul rbx, r9
    rbx = t152;

    // 0x14066943f: mov rdx, rbx
    rdx = v5339;

    // 0x140669442: shr rdx, 0x3c
    rdx = t153;

    // 0x140669446: mov r8, rbx
    r8 = v5339;

    // 0x14066944b: shr r8, cl
    r8 = t154;

    // 0x14066944e: mov ecx, edx
    rcx = t155;

    // 0x140669450: shr r8, cl
    r8 = t156;

    // 0x14066945a: mov rsi, r11
    rsi = v5375;

    // 0x140669461: xor r8, rbx
    r8 = t157;

    // 0x140669464: imul r8, r9
    r8 = t158;

    // 0x140669468: xor r8, rdi
    r8 = t159;

    // 0x14066946b: mov rbx, r15
    rbx = v4967;

    // 0x140669475: sub r8, r15
    r8 = t160;

    // 0x140669478: sub r8, r12
    r8 = v5426;

    // 0x14066948c: mov r11, qword ptr [rbp - 0x30]
    r11 = v3098;

    // 0x140669490: mov r10, r11
    r10 = v5455;

    // 0x140669493: xor r10, r9
    r10 = t161;

    // 0x140669496: imul r10, r9
    r10 = t162;

    // 0x14066949a: mov rdx, r10
    rdx = v5466;

    // 0x14066949d: shr rdx, 0x3c
    rdx = t163;

    // 0x1406694a8: mov rdi, r10
    rdi = v5466;

    // 0x1406694ad: shr rdi, cl
    rdi = t164;

    // 0x1406694b0: mov ecx, edx
    rcx = t165;

    // 0x1406694b2: shr rdi, cl
    rdi = t166;

    // 0x1406694bf: add r15, r8
    r15 = t167;

    // 0x1406694c2: xor rdi, r10
    rdi = t168;

    // 0x1406694c5: imul rdi, r9
    rdi = t169;

    // 0x1406694d3: mov r10, r11
    r10 = v5455;

    // 0x1406694d6: xor r10, r8
    r10 = t170;

    // 0x1406694d9: imul r10, r8
    r10 = t171;

    // 0x1406694dd: mov rdx, r10
    rdx = v5549;

    // 0x1406694e0: shr rdx, 0x3c
    rdx = t172;

    // 0x1406694e4: mov r9, r10
    r9 = v5549;

    // 0x1406694e9: shr r9, cl
    r9 = t173;

    // 0x1406694ec: mov ecx, edx
    rcx = t174;

    // 0x1406694ee: shr r9, cl
    r9 = t175;

    // 0x1406694f1: xor r9, r10
    r9 = t176;

    // 0x1406694f4: imul r9, r8
    r9 = t177;

    // 0x140669508: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2915;

    // 0x140669513: add r8, rbx
    r8 = v5413;

    // 0x140669520: sub r10, r8
    r10 = t178;

    // 0x14066952e: xor rdi, r9
    rdi = t179;

    // 0x140669540: sete dl
    rdx = t180;

    // 0x140669543: mov r13d, edx
    r13 = t181;

    // 0x140669553: mov rbx, r11
    rbx = v5455;

    // 0x140669556: xor rbx, rdi
    rbx = t182;

    // 0x140669559: imul rbx, rdi
    rbx = t183;

    // 0x14066955d: mov rdx, rbx
    rdx = v5706;

    // 0x140669560: shr rdx, 0x3c
    rdx = t184;

    // 0x140669564: mov r12, rbx
    r12 = v5706;

    // 0x140669569: shr r12, cl
    r12 = t185;

    // 0x14066956c: mov ecx, edx
    rcx = t186;

    // 0x14066956e: shr r12, cl
    r12 = t187;

    // 0x140669571: xor r12, rbx
    r12 = t188;

    // 0x140669574: imul r12, rdi
    r12 = t189;

    // 0x14066957d: xor r12, r9
    r12 = t190;

    // 0x14066958f: sete dil
    rdi = t191;

    // 0x14066959d: mov rdx, r11
    rdx = v5455;

    // 0x1406695a0: xor rdx, rsi
    rdx = t192;

    // 0x1406695a3: imul rdx, rsi
    rdx = t193;

    // 0x1406695a7: mov r12, rdx
    r12 = v5797;

    // 0x1406695aa: shr r12, 0x3c
    r12 = t194;

    // 0x1406695ae: mov r13, rdx
    r13 = v5797;

    // 0x1406695b3: shr r13, cl
    r13 = t195;

    // 0x1406695b6: mov ecx, r12d
    rcx = t196;

    // 0x1406695b9: shr r13, cl
    r13 = t197;

    // 0x1406695bc: xor r13, rdx
    r13 = t198;

    // 0x1406695bf: imul r13, rsi
    r13 = t199;

    // 0x1406695c3: xor r13, r9
    r13 = t200;

    // 0x1406695d8: sete dl
    rdx = t201;

    // 0x1406695de: mov ecx, edi
    rcx = t202;

    // 0x1406695e0: and ecx, edx
    rcx = t203;

    // 0x1406695e4: mov r12, rcx
    r12 = v5881;

    // 0x1406695f1: xor r11, rsi
    r11 = t204;

    // 0x1406695f4: imul r11, rsi
    r11 = t205;

    // 0x1406695f8: mov rdx, r11
    rdx = v5899;

    // 0x1406695fb: shr rdx, 0x3c
    rdx = t206;

    // 0x1406695ff: mov rbx, r11
    rbx = v5899;

    // 0x140669604: shr rbx, cl
    rbx = t207;

    // 0x140669607: mov ecx, edx
    rcx = t208;

    // 0x140669609: shr rbx, cl
    rbx = t209;

    // 0x14066960c: xor rbx, r11
    rbx = t210;

    // 0x14066960f: imul rbx, rsi
    rbx = t211;

    // 0x140669613: xor rbx, r9
    rbx = t212;

    // 0x140669616: sub rbx, qword ptr [rbp - 0x90]
    rbx = t213;

    // 0x14066961d: sub rbx, qword ptr [rbp - 0x98]
    rbx = v5951;

    // 0x140669624: sub rbx, r15
    rbx = v5959;

    // 0x140669627: sub rbx, r10
    rbx = v5967;

    // 0x140669634: add rcx, rbx
    rcx = t214;

    // 0x140669637: add r8, qword ptr [rbp - 0x88]
    r8 = t215;

    // 0x14066963e: add r8, r10
    r8 = v5993;

    // 0x14066964b: add rax, r8
    rax = t216;

    // 0x140669652: add rax, rcx
    rax = v6011;

    // 0x140669655: mov r9, rax
    r9 = v6023;

    // 0x14066966c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3046;

    // 0x140669673: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3168;

    // 0x140669677: sub rdx, rax
    rdx = t217;

    // 0x14066967a: mov r15, qword ptr [rbp - 0x18]
    r15 = v5375;

    // 0x14066967e: or r15, qword ptr [rbp - 0x20]
    r15 = v5209;

    // 0x140669688: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3817;

    // 0x14066968f: mov rsi, r13
    rsi = v6091;

    // 0x140669692: shr rsi, cl
    rsi = t218;

    // 0x140669695: mov rcx, rdx
    rcx = v6059;

    // 0x14066969c: sub rsi, rax
    rsi = t219;

    // 0x14066969f: sub rsi, rcx
    rsi = v6108;

    // 0x1406696a2: mov r11, qword ptr [rbp - 0x10]
    r11 = v5642;

    // 0x1406696aa: add rsi, rcx
    rsi = v6104;

    // 0x1406696ad: add rax, rsi
    rax = v6055;

    // 0x1406696b7: add rsi, rax
    rsi = v6138;

    // 0x1406696ba: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2673;

    // 0x1406696c5: mov r9, qword ptr [rbp - 0x28]
    r9 = v4835;

    // 0x1406696c9: mov rax, qword ptr [rbp - 0xd0]
    rax = v3059;

    // 0x1406696f0: add rcx, rax
    rcx = v6192;

    // 0x1406696f3: mov r9, rsi
    r9 = v6206;

    // 0x1406696f6: sub r9, rax
    r9 = t220;

    // 0x1406696f9: add r8, r9
    r8 = t221;

    // 0x1406696fc: mov rax, qword ptr [rbp - 0x40]
    rax = v3072;

    // 0x140669700: add r9, rax
    r9 = t222;

    // 0x14066970b: sub r8, r9
    r8 = v6228;

    // 0x140669718: add r10, r8
    r10 = t223;

    // 0x14066971b: add rcx, r9
    rcx = v6210;

    // 0x14066971e: sub rsi, r9
    rsi = v6206;

    // 0x140669725: add rcx, r10
    rcx = v6279;

    // 0x140669728: sub rsi, r10
    rsi = v6287;

    // 0x14066972b: mov r14, r12
    r14 = v5888;

    // 0x140669732: add rsi, rcx
    rsi = v6299;

    // 0x14066975d: mov rcx, r12
    rcx = v6370;

    // 0x140669760: mov rax, qword ptr [rbp - 0xf0]
    rax = v2827;

    // 0x140669767: or rcx, rax
    rcx = v6379;

    // 0x14066976a: or rcx, r14
    rcx = v6381;

    // 0x140669775: imul r9, rcx
    r9 = v6358;

    // 0x140669784: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3126;

    // 0x14066979c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3113;

    // 0x1406697b9: and dil, byte ptr [rbp - 0x50]
    rdi = t224;

    // 0x1406697d0: or rdi, r8
    rdi = v6512;

    // 0x1406697d7: imul rdi, r9
    rdi = v6464;

    // 0x1406697e9: mov rsi, rbx
    rsi = v6166;

    // 0x1406697fa: mov r8, r13
    r8 = v6091;

    // 0x1406697fd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3085;

    // 0x140669804: or r8, rcx
    r8 = t225;

    // 0x140669807: lea rdi, [rcx + r13]
    rdi = t226;

    // 0x14066980b: mov r9, rdi
    r9 = v6585;

    // 0x14066980e: sub rdi, r8
    rdi = t227;

    // 0x140669811: mov rax, qword ptr [rbp - 0x110]
    rax = v3139;

    // 0x140669818: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3866;

    // 0x14066981f: sub r11, rax
    r11 = t228;

    // 0x140669830: mov r10, r13
    r10 = v6091;

    // 0x140669833: and r10, r8
    r10 = t229;

    // 0x140669836: and r9, r8
    r9 = t230;

    // 0x140669839: shr rcx, 0x21
    rcx = t231;

    // 0x14066983d: shr r13, 0x21
    r13 = t232;

    // 0x140669841: mov ebx, r13d
    rbx = t233;

    // 0x140669844: or ebx, ecx
    rbx = t234;

    // 0x140669849: adc r13d, ecx
    r13 = t235;

    // 0x14066984c: and rdi, r8
    rdi = t236;

    // 0x140669852: sbb r13d, ebx
    r13 = t237;

    // 0x140669855: shl r13, 0x21
    r13 = t238;

    // 0x140669859: sub rdi, rax
    rdi = t239;

    // 0x14066985c: add rdi, r13
    rdi = t240;

    // 0x14066985f: sub rdi, r11
    rdi = v6712;

    // 0x140669862: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5642;

    // 0x14066986a: add rdi, r11
    rdi = v6609;

    // 0x14066986d: add rax, rdi
    rax = v6597;

    // 0x140669877: add rdi, rax
    rdi = v6742;

    // 0x14066988b: imul r9, qword ptr [rbp - 0x78]
    r9 = t241;

    // 0x14066989a: add rdi, r9
    rdi = t242;

    // 0x1406698a2: sub r9, rdi
    r9 = v6783;

    // 0x1406698af: add r11, r9
    r11 = t243;

    // 0x1406698b2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4835;

    // 0x1406698ba: sub r9, r11
    r9 = v6801;

    // 0x1406698c7: add r8, r9
    r8 = t244;

    // 0x1406698ca: mov rax, qword ptr [rbp - 0x20]
    rax = v5209;

    // 0x1406698d7: or r12, rcx
    r12 = v6728;

    // 0x1406698de: or r12, r10
    r12 = v6865;

    // 0x1406698e4: or bl, byte ptr [rbp - 4]
    rbx = t245;

    // 0x1406698e7: mov al, byte ptr [rbp - 2]
    rax = t246;

    // 0x1406698ea: or al, byte ptr [rbp - 3]
    rax = t247;

    // 0x1406698ed: or al, bl
    rax = t248;

    // 0x1406698ef: mov ecx, eax
    rcx = t249;

    // 0x1406698ff: mov rax, qword ptr [rbp - 0x138]
    rax = v3152;

    // 0x14066990a: movzx r10d, cl
    r10 = t250;

    // 0x14066990e: mov r15, r10
    r15 = v6914;

    // 0x140669911: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5375;

    // 0x140669915: or r15, rdx
    r15 = v6916;

    // 0x140669926: mov rcx, r15
    rcx = v6927;

    // 0x14066992d: add rcx, r14
    rcx = v6908;

    // 0x140669938: add r14, qword ptr [rbp - 0x118]
    r14 = v3166;

    // 0x140669947: add r14, r15
    r14 = v6953;

    // 0x14066994a: add rax, r15
    rax = v6961;

    // 0x14066994d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5642;

    // 0x140669955: add rcx, r14
    rcx = v6987;

    // 0x140669958: sub rax, r14
    rax = v6977;

    // 0x14066995b: mov r13, qword ptr [rbp - 0x58]
    r13 = v6315;

    // 0x140669963: add rax, rcx
    rax = v6991;

    // 0x140669966: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x140669971: or r12, r13
    r12 = v6867;

    // 0x140669974: mov rbx, rsi
    rbx = v6819;

    // 0x140669977: or r12, rsi
    r12 = v7034;

    // 0x14066997a: or r12, rdx
    r12 = v7043;

    // 0x140669987: imul rax, r12
    rax = v7057;

    // 0x140669998: imul rsi, qword ptr [rbp - 0x140]
    rsi = v3181;

    // 0x1406699a7: or r10, r15
    r10 = v6914;

    // 0x1406699aa: or r10, r13
    r10 = v7088;

    // 0x1406699ad: or r10, rdx
    r10 = v7095;

    // 0x1406699ba: imul rax, r10
    rax = t251;

    // 0x1406699c8: add rsi, rax
    rsi = t252;

    // 0x1406699da: mov r15, qword ptr [rbp - 0x150]
    r15 = v3207;

    // 0x1406699e1: mov rax, r15
    rax = v7140;

    // 0x1406699e4: sub rax, qword ptr [rbp - 0x80]
    rax = t253;

    // 0x1406699e8: sub rax, qword ptr [rbp - 0x128]
    rax = t254;

    // 0x1406699f9: add rsi, rax
    rsi = t255;

    // 0x1406699fc: imul rsi, qword ptr [rbp - 0x40]
    rsi = v7162;

    // 0x140669a01: add rsi, qword ptr [rbp - 0x130]
    rsi = t256;

    // 0x140669a0f: mov r12, r14
    r12 = v7021;

    // 0x140669a1c: mov r14, qword ptr [rbp - 0x88]
    r14 = v3033;

    // 0x140669a2b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4909;

    // 0x140669a32: sub rdx, rcx
    rdx = v7211;

    // 0x140669a3f: add rax, rdx
    rax = t257;

    // 0x140669a42: mov rsi, rbx
    rsi = v7041;

    // 0x140669a49: mov r13, qword ptr [rbp - 0x158]
    r13 = v3222;

    // 0x140669a70: add r10, r13
    r10 = v7237;

    // 0x140669a73: mov rsi, rbx
    rsi = v7251;

    // 0x140669a76: sub rsi, r13
    rsi = t258;

    // 0x140669a79: add r15, rsi
    r15 = t259;

    // 0x140669a81: add rsi, qword ptr [rbp - 0x48]
    rsi = t260;

    // 0x140669a85: add r10, r15
    r10 = v7255;

    // 0x140669a88: sub rsi, r15
    rsi = v7285;

    // 0x140669a8b: sub rbx, r15
    rbx = v7251;

    // 0x140669a8e: mov r13, qword ptr [rbp - 0x10]
    r13 = v5642;

    // 0x140669a96: add r10, rsi
    r10 = v7293;

    // 0x140669a99: sub rbx, rsi
    rbx = v7309;

    // 0x140669a9c: mov r15, qword ptr [rbp - 0x58]
    r15 = v6315;

    // 0x140669aa4: add rbx, r10
    rbx = v7323;

    // 0x140669aaf: add rcx, r14
    rcx = v7197;

    // 0x140669abf: add rdx, rax
    rdx = v7374;

    // 0x140669ae9: imul rcx, qword ptr [rbp - 0x78]
    rcx = t261;

    // 0x140669aee: sub r9, r8
    r9 = v6825;

    // 0x140669afb: add rax, r9
    rax = t262;

    // 0x140669b03: sub r9, rax
    r9 = v7428;

    // 0x140669b10: add rdx, r9
    rdx = t263;

    // 0x140669b17: sub r9, rdx
    r9 = v7450;

    // 0x140669b24: add rsi, r9
    rsi = t264;

    // 0x140669b2b: add rcx, qword ptr [rbp - 0x120]
    rcx = t265;

    // 0x140669b32: add rcx, rdi
    rcx = v7494;

    // 0x140669b35: add rcx, r11
    rcx = v7502;

    // 0x140669b38: add rcx, r8
    rcx = v7510;

    // 0x140669b3b: add rcx, rax
    rcx = v7518;

    // 0x140669b3e: add rcx, rdx
    rcx = v7526;

    // 0x140669b41: add rcx, rsi
    rcx = v7534;

    // 0x140669b4e: add rax, rcx
    rax = t266;

    // 0x140669b51: add rax, qword ptr [rbp - 0x30]
    rax = t267;

    // 0x140669b5c: pop rbp
    rbp = v2057;

    // 0x142c0457e: mov rbp, rsp
    rbp = v7581;

    // 0x142c04588: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142c04590: mov r13, qword ptr [r12 + 0x198]
    r13 = v7382;

    // 0x142c04598: mov rbx, r12
    rbx = v7193;

    // 0x142c045c7: add rcx, rsi
    rcx = t268;

    // 0x142c045ca: add rcx, rax
    rcx = t269;

    // 0x142c045cd: shr rcx, 0x3f
    rcx = t270;

    // 0x142c045d1: mov r8, rsi
    r8 = v7603;

    // 0x142c045d4: shr r8, 0x3f
    r8 = t271;

    // 0x142c045d8: mov r12d, r8d
    r12 = t272;

    // 0x142c045db: xor r12b, r13b
    r12 = t273;

    // 0x142c045de: mov r9d, r8d
    r9 = t274;

    // 0x142c045e1: xor r9b, cl
    r9 = t275;

    // 0x142c045e4: and r9b, r12b
    r9 = t276;

    // 0x142c045e7: xor r9b, cl
    r9 = t277;

    // 0x142c045f4: mov r11, rsi
    r11 = v7603;

    // 0x142c045f7: xor r11, rax
    r11 = t278;

    // 0x142c045fa: imul r11, rax
    r11 = t279;

    // 0x142c045fe: mov rdx, r11
    rdx = v7728;

    // 0x142c04601: shr rdx, 0x3c
    rdx = t280;

    // 0x142c04610: mov r10, r11
    r10 = v7728;

    // 0x142c04615: shr r10, cl
    r10 = t281;

    // 0x142c04618: mov ecx, edx
    rcx = t282;

    // 0x142c0461a: shr r10, cl
    r10 = t283;

    // 0x142c0461d: xor r10, r11
    r10 = t284;

    // 0x142c04620: imul r10, rax
    r10 = t285;

    // 0x142c0462e: mov r11, rsi
    r11 = v7603;

    // 0x142c04631: xor r11, rax
    r11 = t286;

    // 0x142c04634: imul r11, rax
    r11 = t287;

    // 0x142c04638: mov rdx, r11
    rdx = v7801;

    // 0x142c0463b: shr rdx, 0x3c
    rdx = t288;

    // 0x142c0463f: mov r14, r11
    r14 = v7801;

    // 0x142c04644: shr r14, cl
    r14 = t289;

    // 0x142c04647: mov ecx, edx
    rcx = t290;

    // 0x142c04649: shr r14, cl
    r14 = t291;

    // 0x142c0464c: xor r14, r11
    r14 = t292;

    // 0x142c0464f: imul r14, rax
    r14 = t293;

    // 0x142c04653: xor r14, r10
    r14 = t294;

    // 0x142c04660: xor r11, r14
    r11 = t295;

    // 0x142c0466d: mov r14, rsi
    r14 = v7603;

    // 0x142c04670: xor r14, rax
    r14 = t296;

    // 0x142c04673: imul r14, rax
    r14 = t297;

    // 0x142c04677: mov rdx, r14
    rdx = v7873;

    // 0x142c0467a: shr rdx, 0x3c
    rdx = t298;

    // 0x142c0467e: mov r15, r14
    r15 = v7873;

    // 0x142c04687: shr r15, cl
    r15 = t299;

    // 0x142c0468a: mov ecx, edx
    rcx = t300;

    // 0x142c0468c: shr r15, cl
    r15 = t301;

    // 0x142c0468f: xor r15, r14
    r15 = t302;

    // 0x142c04692: imul r15, rax
    r15 = t303;

    // 0x142c04696: xor r15, r10
    r15 = t304;

    // 0x142c046a3: xor r14, r15
    r14 = t305;

    // 0x142c046b0: xor rsi, rax
    rsi = t306;

    // 0x142c046b3: imul rsi, rax
    rsi = t307;

    // 0x142c046b7: mov rdx, rsi
    rdx = v7947;

    // 0x142c046ba: shr rdx, 0x3c
    rdx = t308;

    // 0x142c046be: mov r15, rsi
    r15 = v7947;

    // 0x142c046c3: shr r15, cl
    r15 = t309;

    // 0x142c046c6: mov rdi, qword ptr [rbx + 0xc0]
    rdi = v2390;

    // 0x142c046cd: mov ecx, edx
    rcx = t310;

    // 0x142c046cf: shr r15, cl
    r15 = t311;

    // 0x142c046d2: or r14, r11
    r14 = t312;

    // 0x142c046dc: xor r15, rsi
    r15 = t313;

    // 0x142c046df: mov rdx, rbx
    rdx = v7990;

    // 0x142c046e5: imul r15, rax
    r15 = t314;

    // 0x142c046f3: mov rcx, qword ptr [rbp - 8]
    rcx = v7622;

    // 0x142c046fa: xor r15, r10
    r15 = t315;

    // 0x142c04707: xor rax, r15
    rax = t316;

    // 0x142c0470e: not r9b
    r9 = t317;

    // 0x142c04711: or rax, r14
    rax = t318;

    // 0x142c04714: setne al
    rax = t319;

    // 0x142c04717: and al, r9b
    rax = t320;

    // 0x142c0471a: xor r8b, al
    r8 = t321;

    // 0x142c0471d: and r8b, r12b
    r8 = t322;

    // 0x142c04720: xor r8b, al
    r8 = t323;

    // 0x142c04723: movzx eax, r8b
    rax = t324;

    // 0x142c04727: imul r10, rax
    r10 = t325;

    // 0x142c0472b: mov r9, rax
    r9 = v8084;

    // 0x142c04742: mov r11, r8
    r11 = v8109;

    // 0x142c0477c: mov rax, r15
    rax = v8173;

    // 0x142c04785: sub rsi, r10
    rsi = t326;

    // 0x142c0478b: add rcx, r10
    rcx = t327;

    // 0x142c0478e: or r8, r11
    r8 = v8111;

    // 0x142c04799: add rcx, rsi
    rcx = v8209;

    // 0x142c047c0: mov r10, r9
    r10 = v8090;

    // 0x142c047c7: imul rdx, r9
    rdx = t328;

    // 0x142c047cb: sub rsi, rdx
    rsi = t329;

    // 0x142c047dc: add r14, rdx
    r14 = t330;

    // 0x142c047df: add r14, rsi
    r14 = v8341;

    // 0x142c04809: mov r12, qword ptr [rbp - 0x78]
    r12 = v7193;

    // 0x142c0480d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142c04815: mov rdx, rax
    rdx = v8403;

    // 0x142c04818: mov r8, rax
    r8 = v8403;

    // 0x142c0485f: imul rsi, rcx
    rsi = v8447;

    // 0x142c04876: imul r9, r10
    r9 = t331;

    // 0x142c0487a: add rcx, r9
    rcx = t332;

    // 0x142c0488d: mov rbx, r15
    rbx = v8173;

    // 0x142c04896: mov r15, qword ptr [rbp - 0x18]
    r15 = v8130;

    // 0x142c0489a: imul rcx, r15
    rcx = v8524;

    // 0x142c0489e: add rbx, rcx
    rbx = t333;

    // 0x142c048a1: sub rax, rcx
    rax = t334;

    // 0x142c048ae: add r10, rax
    r10 = t335;

    // 0x142c048db: imul rdx, r15
    rdx = v8627;

    // 0x142c0491a: add r9, rsi
    r9 = v8703;

    // 0x142c0491d: mov r12, qword ptr [r12 + 0xf0]
    r12 = v7013;

    // 0x142c0492f: mov rax, r12
    rax = v8723;

    // 0x142c04932: xor rax, rdi
    rax = v8725;

    // 0x142c04939: mov rsi, rax
    rsi = v8736;

    // 0x142c04949: mov r13, rax
    r13 = v8736;

    // 0x142c04963: mov rsi, r12
    rsi = v8723;

    // 0x142c04966: xor rsi, rax
    rsi = v8793;

    // 0x142c0496d: mov r15, rsi
    r15 = v8804;

    // 0x142c04974: mov r11, rsi
    r11 = v8804;

    // 0x142c0499a: mov rsi, r12
    rsi = v8723;

    // 0x142c0499d: xor rsi, rdi
    rsi = v8859;

    // 0x142c049a4: mov r15, rsi
    r15 = v8870;

    // 0x142c049ab: mov rax, rsi
    rax = v8870;

    // 0x142c049da: mov rsi, r12
    rsi = v8723;

    // 0x142c049e4: xor rsi, rdi
    rsi = v8931;

    // 0x142c049eb: mov r15, rsi
    r15 = v8953;

    // 0x142c049f2: mov r13, rsi
    r13 = v8953;

    // 0x142c04a2f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7193;

    // 0x142c04a33: mov rax, qword ptr [rcx]
    rax = v6031;

    // 0x142c04a3d: mov rax, qword ptr [rcx + 8]
    rax = v6158;

    // 0x142c04a45: mov rax, qword ptr [rcx + 0x30]
    rax = v6321;

    // 0x142c04a4d: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x142c04a55: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x142c04a63: mov rax, qword ptr [rcx + 0xe8]
    rax = v6762;

    // 0x142c04a7c: mov rax, qword ptr [rcx + 0x120]
    rax = v7073;

    // 0x142c04a8a: mov rax, qword ptr [rcx + 0x128]
    rax = v7125;

    // 0x142c04a98: mov rax, qword ptr [rcx + 0x150]
    rax = v7174;

    // 0x142c04aa3: mov rax, qword ptr [rcx + 0x170]
    rax = v7345;

    // 0x142c04abb: mov rcx, qword ptr [rbp - 8]
    rcx = v8239;

    // 0x142c04ae6: xor r12, rax
    r12 = v9208;

    // 0x142c04aed: mov rsi, r12
    rsi = v9217;

    // 0x142c04af4: mov r15, r12
    r15 = v9217;

    // 0x142c04b27: mov r14, rax
    r14 = v9293;

    // 0x142c04b3b: mov r11, qword ptr [rbp - 0x88]
    r11 = v9094;

    // 0x142c04b42: mov r10, r11
    r10 = v9315;

    // 0x142c04b45: xor r10, rax
    r10 = t336;

    // 0x142c04b48: imul r10, rax
    r10 = t337;

    // 0x142c04b4c: mov rsi, r10
    rsi = v9326;

    // 0x142c04b4f: shr rsi, 0x3c
    rsi = t338;

    // 0x142c04b53: mov r12, qword ptr [rbp - 0x20]
    r12 = v7605;

    // 0x142c04b60: mov r9, r10
    r9 = v9326;

    // 0x142c04b65: shr r9, cl
    r9 = t339;

    // 0x142c04b68: mov ecx, esi
    rcx = t340;

    // 0x142c04b6a: shr r9, cl
    r9 = t341;

    // 0x142c04b6d: xor r9, r10
    r9 = t342;

    // 0x142c04b70: imul r9, rax
    r9 = t343;

    // 0x142c04b7e: mov r10, r11
    r10 = v9315;

    // 0x142c04b81: mov rbx, r11
    rbx = v9315;

    // 0x142c04b84: xor r10, rax
    r10 = t344;

    // 0x142c04b87: imul r10, rax
    r10 = t345;

    // 0x142c04b8b: mov rsi, r10
    rsi = v9403;

    // 0x142c04b8e: shr rsi, 0x3c
    rsi = t346;

    // 0x142c04b92: mov r11, r10
    r11 = v9403;

    // 0x142c04b97: shr r11, cl
    r11 = t347;

    // 0x142c04b9a: mov ecx, esi
    rcx = t348;

    // 0x142c04b9c: shr r11, cl
    r11 = t349;

    // 0x142c04b9f: xor r11, r10
    r11 = t350;

    // 0x142c04ba2: imul r11, rax
    r11 = t351;

    // 0x142c04ba6: xor r11, r9
    r11 = t352;

    // 0x142c04bb3: xor rax, r11
    rax = t353;

    // 0x142c04bc0: mov r11, rbx
    r11 = v9394;

    // 0x142c04bc3: mov r15, rbx
    r15 = v9394;

    // 0x142c04bc6: xor r11, r10
    r11 = t354;

    // 0x142c04bc9: imul r11, r10
    r11 = t355;

    // 0x142c04bcd: mov rsi, r11
    rsi = v9477;

    // 0x142c04bd0: shr rsi, 0x3c
    rsi = t356;

    // 0x142c04bd4: mov rbx, r11
    rbx = v9477;

    // 0x142c04bd9: shr rbx, cl
    rbx = t357;

    // 0x142c04bdc: mov ecx, esi
    rcx = t358;

    // 0x142c04bde: shr rbx, cl
    rbx = t359;

    // 0x142c04be1: xor rbx, r11
    rbx = t360;

    // 0x142c04be4: imul rbx, r10
    rbx = t361;

    // 0x142c04be8: xor rbx, r9
    rbx = t362;

    // 0x142c04bf5: xor rsi, rbx
    rsi = t363;

    // 0x142c04bff: mov r12, qword ptr [rbp - 0x38]
    r12 = v8388;

    // 0x142c04c17: sub r10, r8
    r10 = v9564;

    // 0x142c04c1a: imul r10, rcx
    r10 = v9566;

    // 0x142c04c1e: or rsi, rax
    rsi = t364;

    // 0x142c04c28: sete al
    rax = t365;

    // 0x142c04c35: mov rbx, r15
    rbx = v9468;

    // 0x142c04c38: xor rbx, r11
    rbx = t366;

    // 0x142c04c3b: imul rbx, r11
    rbx = t367;

    // 0x142c04c3f: mov rsi, rbx
    rsi = v9609;

    // 0x142c04c42: shr rsi, 0x3c
    rsi = t368;

    // 0x142c04c46: mov r14, rbx
    r14 = v9609;

    // 0x142c04c4b: shr r14, cl
    r14 = t369;

    // 0x142c04c4e: mov ecx, esi
    rcx = t370;

    // 0x142c04c50: shr r14, cl
    r14 = t371;

    // 0x142c04c53: xor r14, rbx
    r14 = t372;

    // 0x142c04c56: imul r14, r11
    r14 = t373;

    // 0x142c04c5a: mov rsi, r12
    rsi = v9544;

    // 0x142c04c5d: and sil, al
    rsi = t374;

    // 0x142c04c60: xor r14, r9
    r14 = t375;

    // 0x142c04c6f: xor rcx, r14
    rcx = t376;

    // 0x142c04c79: sete al
    rax = t377;

    // 0x142c04c7c: mov r14, rax
    r14 = v9697;

    // 0x142c04c7f: movzx eax, sil
    rax = t378;

    // 0x142c04c8d: mov rbx, r15
    rbx = v9468;

    // 0x142c04c90: xor rbx, r11
    rbx = t379;

    // 0x142c04c93: imul rbx, r11
    rbx = t380;

    // 0x142c04c97: mov rsi, rbx
    rsi = v9716;

    // 0x142c04c9a: shr rsi, 0x3c
    rsi = t381;

    // 0x142c04c9e: mov r15, rbx
    r15 = v9716;

    // 0x142c04ca3: shr r15, cl
    r15 = t382;

    // 0x142c04ca6: mov ecx, esi
    rcx = t383;

    // 0x142c04ca8: shr r15, cl
    r15 = t384;

    // 0x142c04cab: and r14d, eax
    r14 = t385;

    // 0x142c04cae: mov r12, r14
    r12 = v9751;

    // 0x142c04cb5: xor r15, rbx
    r15 = t386;

    // 0x142c04cb8: imul r15, r11
    r15 = t387;

    // 0x142c04cbc: xor r15, r9
    r15 = t388;

    // 0x142c04cbf: add r10, r8
    r10 = v9574;

    // 0x142c04cc2: sub r15, r10
    r15 = t389;

    // 0x142c04ccf: add r14, r15
    r14 = t390;

    // 0x142c04cdc: mov r8, rdi
    r8 = v9189;

    // 0x142c04cdf: xor r8, rax
    r8 = v9815;

    // 0x142c04ce6: mov rdx, r8
    rdx = v9826;

    // 0x142c04ced: mov rsi, r8
    rsi = v9826;

    // 0x142c04cf0: mov bl, byte ptr [rbp - 0x28]
    rbx = t391;

    // 0x142c04cf3: mov ecx, ebx
    rcx = t392;

    // 0x142c04d0e: mov r8, rdi
    r8 = v9189;

    // 0x142c04d11: xor r8, rax
    r8 = v9873;

    // 0x142c04d18: mov rdx, r8
    rdx = v9884;

    // 0x142c04d1f: mov r9, r8
    r9 = v9884;

    // 0x142c04d22: mov ecx, ebx
    rcx = t393;

    // 0x142c04d43: mov r11, rax
    r11 = v9938;

    // 0x142c04d57: mov r8, rdi
    r8 = v9189;

    // 0x142c04d61: xor r8, rax
    r8 = v9958;

    // 0x142c04d68: mov rdx, r8
    rdx = v9980;

    // 0x142c04d6f: mov r9, r8
    r9 = v9980;

    // 0x142c04d72: mov ecx, ebx
    rcx = t394;

    // 0x142c04d83: imul r14, r12
    r14 = t395;

    // 0x142c04dad: mov r9, rdi
    r9 = v9189;

    // 0x142c04db0: xor r9, rax
    r9 = v10065;

    // 0x142c04db7: mov rdx, r9
    rdx = v10076;

    // 0x142c04dbe: mov r15, r9
    r15 = v10076;

    // 0x142c04dc1: mov ecx, ebx
    rcx = t396;

    // 0x142c04df7: add r14, r10
    r14 = t397;

    // 0x142c04dfa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8130;

    // 0x142c04e0e: sub r15, r14
    r15 = t398;

    // 0x142c04e11: imul r15, rax
    r15 = v10196;

    // 0x142c04e15: and cl, byte ptr [rbp - 0x40]
    rcx = t399;

    // 0x142c04e18: movzx ecx, cl
    rcx = t400;

    // 0x142c04e1f: lea rax, [r14 + r15]
    rax = t401;

    // 0x142c04e23: neg rax
    rax = t402;

    // 0x142c04e26: mov rbx, rax
    rbx = v10232;

    // 0x142c04e29: imul rbx, rcx
    rbx = t403;

    // 0x142c04e2d: sub rax, rbx
    rax = t404;

    // 0x142c04e3a: add rdi, rax
    rdi = t405;

    // 0x142c04e47: mov r11, qword ptr [rbp - 0x48]
    r11 = v9081;

    // 0x142c04e4b: mov r13, r11
    r13 = v10266;

    // 0x142c04e4e: xor r13, r10
    r13 = t406;

    // 0x142c04e51: imul r13, r10
    r13 = t407;

    // 0x142c04e55: mov rdx, r13
    rdx = v10277;

    // 0x142c04e58: shr rdx, 0x3c
    rdx = t408;

    // 0x142c04e5c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7605;

    // 0x142c04e66: mov r8, r13
    r8 = v10277;

    // 0x142c04e6b: shr r8, cl
    r8 = t409;

    // 0x142c04e6e: mov ecx, edx
    rcx = t410;

    // 0x142c04e70: shr r8, cl
    r8 = t411;

    // 0x142c04e73: xor r8, r13
    r8 = t412;

    // 0x142c04e80: mov rdx, r11
    rdx = v10266;

    // 0x142c04e83: mov r12, r11
    r12 = v10266;

    // 0x142c04e86: xor rdx, r9
    rdx = t413;

    // 0x142c04e89: imul rdx, r9
    rdx = t414;

    // 0x142c04e8d: mov r11, rdx
    r11 = v10350;

    // 0x142c04e90: shr r11, 0x3c
    r11 = t415;

    // 0x142c04e94: mov r13, rdx
    r13 = v10350;

    // 0x142c04e99: shr r13, cl
    r13 = t416;

    // 0x142c04e9c: mov ecx, r11d
    rcx = t417;

    // 0x142c04e9f: shr r13, cl
    r13 = t418;

    // 0x142c04ea2: imul r8, r10
    r8 = t419;

    // 0x142c04ea6: xor r13, rdx
    r13 = t420;

    // 0x142c04ea9: imul r13, r9
    r13 = t421;

    // 0x142c04ead: xor r13, r8
    r13 = t422;

    // 0x142c04eba: mov r10, r12
    r10 = v10341;

    // 0x142c04ebd: xor r10, r9
    r10 = t423;

    // 0x142c04ec0: imul r10, r9
    r10 = t424;

    // 0x142c04ec4: mov rdx, r10
    rdx = v10417;

    // 0x142c04ec7: shr rdx, 0x3c
    rdx = t425;

    // 0x142c04ecb: mov r11, r10
    r11 = v10417;

    // 0x142c04ed0: shr r11, cl
    r11 = t426;

    // 0x142c04ed3: mov ecx, edx
    rcx = t427;

    // 0x142c04ed5: shr r11, cl
    r11 = t428;

    // 0x142c04ee2: xor rcx, r13
    rcx = t429;

    // 0x142c04ee5: xor r11, r10
    r11 = t430;

    // 0x142c04ee8: imul r11, r9
    r11 = t431;

    // 0x142c04eec: xor r11, r8
    r11 = t432;

    // 0x142c04ef9: xor rdx, r11
    rdx = t433;

    // 0x142c04eff: mov r10, qword ptr [rbp - 0x10]
    r10 = v8111;

    // 0x142c04f12: or rdx, rcx
    rdx = t434;

    // 0x142c04f15: sete r9b
    r9 = t435;

    // 0x142c04f26: mov r11, r12
    r11 = v10341;

    // 0x142c04f29: xor r11, r10
    r11 = t436;

    // 0x142c04f2c: imul r11, r10
    r11 = t437;

    // 0x142c04f30: mov rdx, r11
    rdx = v10542;

    // 0x142c04f33: shr rdx, 0x3c
    rdx = t438;

    // 0x142c04f37: mov r13, r11
    r13 = v10542;

    // 0x142c04f3c: shr r13, cl
    r13 = t439;

    // 0x142c04f3f: mov ecx, edx
    rcx = t440;

    // 0x142c04f41: shr r13, cl
    r13 = t441;

    // 0x142c04f44: xor r13, r11
    r13 = t442;

    // 0x142c04f47: imul r13, r10
    r13 = t443;

    // 0x142c04f4b: xor r13, r8
    r13 = t444;

    // 0x142c04f60: sete dl
    rdx = t445;

    // 0x142c04f69: mov rsi, rdx
    rsi = v10610;

    // 0x142c04f76: mov r10, r12
    r10 = v10341;

    // 0x142c04f79: xor r10, r9
    r10 = t446;

    // 0x142c04f7c: imul r10, r9
    r10 = t447;

    // 0x142c04f80: mov rdx, r10
    rdx = v10630;

    // 0x142c04f83: shr rdx, 0x3c
    rdx = t448;

    // 0x142c04f87: mov r11, r10
    r11 = v10630;

    // 0x142c04f8c: shr r11, cl
    r11 = t449;

    // 0x142c04f8f: mov ecx, edx
    rcx = t450;

    // 0x142c04f91: shr r11, cl
    r11 = t451;

    // 0x142c04f94: xor r11, r10
    r11 = t452;

    // 0x142c04f97: imul r11, r9
    r11 = t453;

    // 0x142c04f9b: xor r11, r8
    r11 = t454;

    // 0x142c04fa5: mov rax, r11
    rax = v10675;

    // 0x142c04fa8: sub rax, r14
    rax = t455;

    // 0x142c04fab: sub rax, r15
    rax = t456;

    // 0x142c04fae: sub rax, rbx
    rax = t457;

    // 0x142c04fb1: sub rax, rdi
    rax = v10711;

    // 0x142c04fbe: add rcx, rax
    rcx = t458;

    // 0x142c04fc1: add r14, qword ptr [rbp - 0xa8]
    r14 = t459;

    // 0x142c04fc8: add r14, r15
    r14 = t460;

    // 0x142c04fcb: add r14, rbx
    r14 = t461;

    // 0x142c04fce: add r14, rdi
    r14 = v10753;

    // 0x142c04fdb: add rax, r14
    rax = t462;

    // 0x142c04fde: mov rdi, rsi
    rdi = v10617;

    // 0x142c04fec: add rax, rcx
    rax = v10771;

    // 0x142c05000: mov r14, qword ptr [rbp - 0x20]
    r14 = v7605;

    // 0x142c05018: mov rsi, r12
    rsi = v10836;

    // 0x142c0501b: mov r8, qword ptr [rbp - 0x50]
    r8 = v9055;

    // 0x142c0501f: sub rsi, r8
    rsi = t463;

    // 0x142c05022: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9751;

    // 0x142c05026: or rcx, qword ptr [rbp - 0xa0]
    rcx = t464;

    // 0x142c0502d: imul rsi, rcx
    rsi = t465;

    // 0x142c05031: mov rbx, rcx
    rbx = v10858;

    // 0x142c05041: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9189;

    // 0x142c05048: mov r10, rdx
    r10 = v10899;

    // 0x142c0504e: mov rcx, r8
    rcx = v10846;

    // 0x142c05051: add rcx, rsi
    rcx = t466;

    // 0x142c05054: sub r10, rcx
    r10 = t467;

    // 0x142c05057: mov r11, rcx
    r11 = v10912;

    // 0x142c0505a: mov rax, qword ptr [rbp - 8]
    rax = v10176;

    // 0x142c0505e: imul r10, rax
    r10 = v10920;

    // 0x142c05062: add rsi, r10
    rsi = t468;

    // 0x142c05065: mov r15, r10
    r15 = v10932;

    // 0x142c05068: neg rsi
    rsi = t469;

    // 0x142c0506b: mov r10, qword ptr [rbp - 0x28]
    r10 = v10217;

    // 0x142c0506f: imul rsi, r10
    rsi = t470;

    // 0x142c05080: sub rcx, r11
    rcx = t471;

    // 0x142c05083: sub rcx, r15
    rcx = t472;

    // 0x142c05086: sub rcx, rsi
    rcx = t473;

    // 0x142c05093: add r8, rcx
    r8 = t474;

    // 0x142c05096: mov rcx, r15
    rcx = v10944;

    // 0x142c05099: add rcx, r11
    rcx = t475;

    // 0x142c0509c: add rcx, rsi
    rcx = t476;

    // 0x142c0509f: mov r15, rdi
    r15 = v10779;

    // 0x142c050a2: or r15, qword ptr [rbp - 0x18]
    r15 = v10498;

    // 0x142c050aa: add rcx, r8
    rcx = v11013;

    // 0x142c050be: mov r11, qword ptr [rbp - 0x58]
    r11 = v9068;

    // 0x142c050c2: sub rcx, r11
    rcx = t477;

    // 0x142c050cf: add rsi, rcx
    rsi = t478;

    // 0x142c050d2: imul rsi, rbx
    rsi = t479;

    // 0x142c050e3: sub rcx, r11
    rcx = t480;

    // 0x142c050e6: sub rcx, rsi
    rcx = t481;

    // 0x142c050f3: add rdi, rcx
    rdi = t482;

    // 0x142c050f6: imul rdi, rax
    rdi = v11113;

    // 0x142c050fa: add rdi, rsi
    rdi = t483;

    // 0x142c050fd: add r11, rdi
    r11 = t484;

    // 0x142c05100: mov r8, r10
    r8 = v10954;

    // 0x142c05103: or r8, r15
    r8 = v11141;

    // 0x142c05106: neg rdi
    rdi = t485;

    // 0x142c05109: imul rdi, r8
    rdi = t486;

    // 0x142c0510d: add rdi, r11
    rdi = t487;

    // 0x142c05114: mov rcx, rdx
    rcx = v10899;

    // 0x142c05117: mov rax, qword ptr [rbp - 0x48]
    rax = v9081;

    // 0x142c0511b: or rcx, rax
    rcx = v11183;

    // 0x142c0511e: lea rsi, [rdx + rax]
    rsi = v11183;

    // 0x142c05122: mov r9, rsi
    r9 = v11192;

    // 0x142c05132: mov r10, rdx
    r10 = v10899;

    // 0x142c05138: and r9, rcx
    r9 = t488;

    // 0x142c0513b: mov r11, rax
    r11 = v11183;

    // 0x142c0513e: shr r11, 0x23
    r11 = t489;

    // 0x142c05148: or ebx, r11d
    rbx = t490;

    // 0x142c0514e: adc edx, r11d
    rdx = t491;

    // 0x142c05157: sbb edx, ebx
    rdx = t492;

    // 0x142c05159: shl rdx, 0x23
    rdx = t493;

    // 0x142c0515d: or rdx, rsi
    rdx = v11289;

    // 0x142c05160: sub rax, rdx
    rax = t494;

    // 0x142c05163: mov rdi, rdx
    rdi = v11296;

    // 0x142c05168: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10130;

    // 0x142c05179: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10052;

    // 0x142c05183: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9094;

    // 0x142c0518a: sub rcx, qword ptr [rbp - 0x30]
    rcx = t495;

    // 0x142c0518e: sub rcx, r13
    rcx = t496;

    // 0x142c0519b: add rdx, rcx
    rdx = t497;

    // 0x142c051a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v8160;

    // 0x142c051a7: or r10, r9
    r10 = v11372;

    // 0x142c051aa: mov rsi, r10
    rsi = v11374;

    // 0x142c051ad: mov r13, r10
    r13 = v11374;

    // 0x142c051b0: or rsi, r8
    rsi = v11143;

    // 0x142c051b3: imul rax, rsi
    rax = t498;

    // 0x142c051b7: add rax, rdi
    rax = t499;

    // 0x142c051c5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v9679;

    // 0x142c051cc: or r11, qword ptr [rbp - 0xe8]
    r11 = t500;

    // 0x142c051d3: setne bl
    rbx = t501;

    // 0x142c051d6: or bl, r10b
    rbx = t501;

    // 0x142c051d9: and bl, cl
    rbx = t502;

    // 0x142c051db: movzx eax, bl
    rax = t503;

    // 0x142c051de: or rax, r8
    rax = t504;

    // 0x142c051e1: mov r8, qword ptr [rbp - 8]
    r8 = v10176;

    // 0x142c051e5: or rax, r8
    rax = t505;

    // 0x142c051e8: imul rax, rdx
    rax = t506;

    // 0x142c051ec: add rax, r12
    rax = t507;

    // 0x142c051f3: mov rax, qword ptr [rbp - 0x80]
    rax = v9107;

    // 0x142c051f7: sub rax, rdi
    rax = t508;

    // 0x142c051fa: imul rax, rsi
    rax = t509;

    // 0x142c051fe: add rax, rdi
    rax = t510;

    // 0x142c0520f: mov rax, qword ptr [rbp - 0xf0]
    rax = v9120;

    // 0x142c0521a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10617;

    // 0x142c05225: add rcx, rax
    rcx = v11527;

    // 0x142c05239: mov rax, qword ptr [rbp - 0xf8]
    rax = v9133;

    // 0x142c05240: sub rax, rcx
    rax = t511;

    // 0x142c0524d: add rdx, rax
    rdx = t512;

    // 0x142c05250: mov rax, qword ptr [rbp - 0x40]
    rax = v8090;

    // 0x142c05254: not al
    rax = t513;

    // 0x142c05256: mov rsi, r9
    rsi = v11372;

    // 0x142c05259: or sil, al
    rsi = t514;

    // 0x142c0525c: movzx eax, sil
    rax = t515;

    // 0x142c05260: and eax, 1
    rax = t516;

    // 0x142c05263: mov rsi, r13
    rsi = v11383;

    // 0x142c05268: or rsi, r15
    rsi = v11023;

    // 0x142c0527c: add rdx, rsi
    rdx = v11634;

    // 0x142c0528d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9146;

    // 0x142c0529c: add rdx, rcx
    rdx = v11663;

    // 0x142c052a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9293;

    // 0x142c052aa: or ecx, dword ptr [rbp - 0x10]
    rcx = t517;

    // 0x142c052ad: or ecx, r8d
    rcx = t518;

    // 0x142c052b0: and ecx, eax
    rcx = t519;

    // 0x142c052b2: or rcx, r15
    rcx = v11711;

    // 0x142c052bf: imul rax, rcx
    rax = t520;

    // 0x142c052cd: add rcx, rax
    rcx = t521;

    // 0x142c052d0: imul rcx, qword ptr [rbp - 0x60]
    rcx = t522;

    // 0x142c052de: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8723;

    // 0x142c052e5: mov r10, rdx
    r10 = v11758;

    // 0x142c052eb: mov rsi, rdx
    rsi = v11758;

    // 0x142c052fc: mov r8, rdi
    r8 = v11785;

    // 0x142c0530e: add r8, rax
    r8 = v11798;

    // 0x142c05318: mov rax, rcx
    rax = v11821;

    // 0x142c0531f: add rax, r8
    rax = v11813;

    // 0x142c0536d: mov r15, r11
    r15 = v11851;

    // 0x142c0537c: mov rax, rdx
    rax = v11758;

    // 0x142c05438: mov r12, qword ptr [rbp - 0x78]
    r12 = v7193;

    // 0x142c0543c: mov r14, qword ptr [rbp - 0xd0]
    r14 = v10796;

    // 0x142c05447: mov rax, qword ptr [rbp - 0x50]
    rax = v11034;

    // 0x142c05450: mov rax, qword ptr [rbp - 0x58]
    rax = v11162;

    // 0x142c05459: mov rax, qword ptr [rbp - 0x48]
    rax = v11396;

    // 0x142c05462: mov rax, qword ptr [rbp - 0x30]
    rax = v11473;

    // 0x142c0546e: mov rax, qword ptr [rbp - 0x80]
    rax = v11506;

    // 0x142c0547a: mov rax, qword ptr [rbp - 0x68]
    rax = v11539;

    // 0x142c05486: mov rax, qword ptr [rbp - 0x20]
    rax = v11642;

    // 0x142c05492: mov rax, qword ptr [rbp - 0x40]
    rax = v11673;

    // 0x142c0549e: mov rax, qword ptr [rbp - 0x70]
    rax = v11741;

    // 0x142c054c5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9172;

    // 0x142c054cc: sub rax, rdx
    rax = t523;

    // 0x142c054cf: add rax, rcx
    rax = t524;

    // 0x142c054d2: imul rax, qword ptr [rbp - 0x10]
    rax = t525;

    // 0x142c054d7: add rdx, rax
    rdx = t526;

    // 0x142c054da: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9193;

    // 0x142c054e1: sub rsi, rdx
    rsi = t527;

    // 0x142c054e4: mov rcx, rdx
    rcx = v12479;

    // 0x142c054e7: mov r9, qword ptr [rbp - 8]
    r9 = v10176;

    // 0x142c054eb: imul rsi, r9
    rsi = v12489;

    // 0x142c054ef: add rax, rsi
    rax = t528;

    // 0x142c054f2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9094;

    // 0x142c054f9: sub rdx, rcx
    rdx = t529;

    // 0x142c054fc: sub rdx, rsi
    rdx = t530;

    // 0x142c054ff: add rsi, rcx
    rsi = t531;

    // 0x142c05502: neg rax
    rax = t532;

    // 0x142c05505: mov rcx, rax
    rcx = v12539;

    // 0x142c05508: mov r8, qword ptr [rbp - 0x28]
    r8 = v10217;

    // 0x142c0550c: imul rcx, r8
    rcx = t533;

    // 0x142c05510: sub rdx, rcx
    rdx = t534;

    // 0x142c05513: sub rax, rcx
    rax = t535;

    // 0x142c05516: add rsi, rcx
    rsi = t536;

    // 0x142c05519: mov r10, qword ptr [rbp - 0x18]
    r10 = v10498;

    // 0x142c05521: sub rax, rdx
    rax = v12563;

    // 0x142c05524: add rsi, rdx
    rsi = v12571;

    // 0x142c05527: mov r11, qword ptr [rbp - 0x90]
    r11 = v10617;

    // 0x142c05532: add rsi, rax
    rsi = v12593;

    // 0x142c05547: add rax, qword ptr [rbp - 0xe0]
    rax = t537;

    // 0x142c05558: add rcx, qword ptr [rbp - 0xa8]
    rcx = t538;

    // 0x142c05563: add rcx, rax
    rcx = v12638;

    // 0x142c05578: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9293;

    // 0x142c0559b: add rdx, rcx
    rdx = v12683;

    // 0x142c0559e: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v12685;

    // 0x142c055b6: imul rsi, qword ptr [rbp - 0x38]
    rsi = t539;

    // 0x142c055bb: sub rcx, rsi
    rcx = t540;

    // 0x142c055c8: add rdi, rcx
    rdi = t541;

    // 0x142c055cb: imul rdi, r9
    rdi = v12729;

    // 0x142c055cf: sub rcx, rdi
    rcx = t542;

    // 0x142c055d2: imul r8, rcx
    r8 = t543;

    // 0x142c055d6: sub rcx, r8
    rcx = t544;

    // 0x142c055d9: mov r9, r8
    r9 = v12749;

    // 0x142c055e6: add r8, rcx
    r8 = t545;

    // 0x142c055ed: sub rcx, r8
    rcx = v12753;

    // 0x142c055f4: add rax, qword ptr [rbp - 0x120]
    rax = v7971;

    // 0x142c055fe: add rax, rsi
    rax = t546;

    // 0x142c05601: add rax, rdi
    rax = t547;

    // 0x142c05604: add rax, r9
    rax = t548;

    // 0x142c05607: add rax, r8
    rax = v12821;

    // 0x142c0560a: add rax, rcx
    rax = v12829;

    // 0x142c05617: add rcx, rax
    rcx = t549;

    // 0x142c0561a: add rcx, r14
    rcx = t550;

    // 0x142c05624: pop rbp
    rbp = v7576;

    // 0x14045702b: mov rsp, r12
    rsp = v12284;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12299;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12312;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6421;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12325;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12338;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12351;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7013;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12364;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12377;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12390;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12607;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12895;

    // 0x14014ff7b: mov rax, rcx
    rax = v12889;

    // 0x14014ff88: mov r10, rsi
    r10 = v13023;

    // 0x14014ff8b: imul r10, r8
    r10 = t551;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13031;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t552;

    // 0x14014ff96: mov rcx, r10
    rcx = v13031;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t553;

    // 0x14014ff9d: shr rbx, cl
    rbx = t554;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12945;

    // 0x14014ffa3: xor rbx, r10
    rbx = t555;

    // 0x14014ffa6: imul rbx, r8
    rbx = t556;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t557;

    // 0x14014ffad: shl rax, 0x30
    rax = t558;

    // 0x14014ffb1: or rax, r9
    rax = t559;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t560;

    // 0x14014ffc9: neg rcx
    rcx = t561;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t562;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t563;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t564;

    // 0x14014fff8: imul rdx, rbx
    rdx = t565;

    // 0x140150003: sub r9, rdx
    r9 = t566;

    // 0x140150006: mov rdx, rax
    rdx = v13087;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v13150;

    // 0x140097d94: mov rax, rcx
    rax = v13127;

    // 0x140097da1: mov r10, rcx
    r10 = v13127;

    // 0x140097da4: imul r10, rdx
    r10 = t567;

    // 0x140097da8: mov rsi, r10
    rsi = v13208;

    // 0x140097dab: shr rsi, 0x20
    rsi = t568;

    // 0x140097daf: mov rcx, r10
    rcx = v13208;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t569;

    // 0x140097db6: shr rsi, cl
    rsi = t570;

    // 0x140097db9: xor rsi, r10
    rsi = t571;

    // 0x140097dbc: imul rsi, rdx
    rsi = t572;

    // 0x140097dc0: xor rsi, rax
    rsi = t573;

    // 0x140097dcd: imul rax, rsi
    rax = t574;

    // 0x140097ddb: xor rcx, rax
    rcx = t575;

    // 0x140097de8: imul rax, rsi
    rax = t576;

    // 0x140097df6: xor r11, rax
    r11 = t577;

    // 0x140097e03: imul rax, rsi
    rax = t578;

    // 0x140097e11: xor rsi, rax
    rsi = t579;

    // 0x140097e14: mov r10, rcx
    r10 = v13263;

    // 0x140097e1c: mov rax, r10
    rax = v13300;

    // 0x140097e1f: mul r9
    rax = t580;
    rdx = t581;

    // 0x140097e22: div r8
    rax = t582;
    rdx = t583;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t584;
    *(uint8_t*)0x7fff001fee4e = t585;
    *(uint8_t*)0x7fff001fee4d = t586;
    *(uint8_t*)0x7fff001fee4c = t587;
    *(uint8_t*)0x7fff001fee4b = t588;
    *(uint8_t*)0x7fff001fee4a = t589;
    *(uint8_t*)0x7fff001fee49 = t590;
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
    *(uint8_t*)0x7fff001fee77 = t591;
    *(uint8_t*)0x7fff001fee76 = t592;
    *(uint8_t*)0x7fff001fee75 = t593;
    *(uint8_t*)0x7fff001fee74 = t594;
    *(uint8_t*)0x7fff001fee73 = t595;
    *(uint8_t*)0x7fff001fee72 = t596;
    *(uint8_t*)0x7fff001fee71 = t597;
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
    *(uint8_t*)0x7fff001fee97 = t598;
    *(uint8_t*)0x7fff001fee96 = t599;
    *(uint8_t*)0x7fff001fee95 = t600;
    *(uint8_t*)0x7fff001fee94 = t601;
    *(uint8_t*)0x7fff001fee93 = t602;
    *(uint8_t*)0x7fff001fee92 = t603;
    *(uint8_t*)0x7fff001fee91 = t604;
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
    *(uint8_t*)0x7fff001feecf = t605;
    *(uint8_t*)0x7fff001feece = t606;
    *(uint8_t*)0x7fff001feecd = t607;
    *(uint8_t*)0x7fff001feecc = t608;
    *(uint8_t*)0x7fff001feecb = t609;
    *(uint8_t*)0x7fff001feeca = t610;
    *(uint8_t*)0x7fff001feec9 = t611;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t612;
    *(uint8_t*)0x7fff001fee26 = t613;
    *(uint8_t*)0x7fff001fee25 = t614;
    *(uint8_t*)0x7fff001fee24 = t615;
    *(uint8_t*)0x7fff001fee23 = t616;
    *(uint8_t*)0x7fff001fee22 = t617;
    *(uint8_t*)0x7fff001fee21 = t618;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t619;
    *(uint8_t*)0x7fff001fef2e = t620;
    *(uint8_t*)0x7fff001fef2d = t621;
    *(uint8_t*)0x7fff001fef2c = t622;
    *(uint8_t*)0x7fff001fef2b = t623;
    *(uint8_t*)0x7fff001fef2a = t624;
    *(uint8_t*)0x7fff001fef29 = t625;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t626;
    *(uint8_t*)0x7fff001fef3e = t627;
    *(uint8_t*)0x7fff001fef3d = t628;
    *(uint8_t*)0x7fff001fef3c = t629;
    *(uint8_t*)0x7fff001fef3b = t630;
    *(uint8_t*)0x7fff001fef3a = t631;
    *(uint8_t*)0x7fff001fef39 = t632;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t633;
    *(uint8_t*)0x7fff001fef46 = t634;
    *(uint8_t*)0x7fff001fef45 = t635;
    *(uint8_t*)0x7fff001fef44 = t636;
    *(uint8_t*)0x7fff001fef43 = t637;
    *(uint8_t*)0x7fff001fef42 = t638;
    *(uint8_t*)0x7fff001fef41 = t639;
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
    *(uint8_t*)0x7fff001fef67 = t640;
    *(uint8_t*)0x7fff001fef66 = t641;
    *(uint8_t*)0x7fff001fef65 = t642;
    *(uint8_t*)0x7fff001fef64 = t643;
    *(uint8_t*)0x7fff001fef63 = t644;
    *(uint8_t*)0x7fff001fef62 = t645;
    *(uint8_t*)0x7fff001fef61 = t646;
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
    *(uint8_t*)0x7fff001fef97 = t647;
    *(uint8_t*)0x7fff001fef96 = t648;
    *(uint8_t*)0x7fff001fef95 = t649;
    *(uint8_t*)0x7fff001fef94 = t650;
    *(uint8_t*)0x7fff001fef93 = t651;
    *(uint8_t*)0x7fff001fef92 = t652;
    *(uint8_t*)0x7fff001fef91 = t653;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t654;
    *(uint8_t*)0x7fff001fef9e = t655;
    *(uint8_t*)0x7fff001fef9d = t656;
    *(uint8_t*)0x7fff001fef9c = t657;
    *(uint8_t*)0x7fff001fef9b = t658;
    *(uint8_t*)0x7fff001fef9a = t659;
    *(uint8_t*)0x7fff001fef99 = t660;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t661;
    *(uint8_t*)0x7fff001fefb6 = t662;
    *(uint8_t*)0x7fff001fefb5 = t663;
    *(uint8_t*)0x7fff001fefb4 = t664;
    *(uint8_t*)0x7fff001fefb3 = t665;
    *(uint8_t*)0x7fff001fefb2 = t666;
    *(uint8_t*)0x7fff001fefb1 = t667;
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

    // 0x140431e3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412c7be2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412c7bf3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140668bb4: push rbp
    *(uint8_t*)0x7fff001fee37 = t640;
    *(uint8_t*)0x7fff001fee36 = t641;
    *(uint8_t*)0x7fff001fee35 = t642;
    *(uint8_t*)0x7fff001fee34 = t643;
    *(uint8_t*)0x7fff001fee33 = t644;
    *(uint8_t*)0x7fff001fee32 = t645;
    *(uint8_t*)0x7fff001fee31 = t646;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140668bd9: cmp r14, rax
    *(bytes<0>*)<sym> = 0xda4fc56ba955dd75;

    // 0x140668bec: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9cde3fa3d8c39555;

    // 0x140668bf2: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v2827;

    // 0x140668c05: cmp r14, rax
    *(bytes<0>*)<sym> = 0xda4fc56ba955dd76;

    // 0x140668c0b: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140668c1a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc1fc4586eaed48fe;

    // 0x140668c23: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2883;

    // 0x140668c34: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9cde3fa3d8c39556;

    // 0x140668c76: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v2962;

    // 0x140668c8c: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v2989;

    // 0x140668c97: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3008;

    // 0x140668cb0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3033;

    // 0x140668cbc: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t668;
    *(uint8_t*)0x7fff001fed6e = t669;
    *(uint8_t*)0x7fff001fed6d = t670;
    *(uint8_t*)0x7fff001fed6c = t671;
    *(uint8_t*)0x7fff001fed6b = t672;
    *(uint8_t*)0x7fff001fed6a = t673;
    *(uint8_t*)0x7fff001fed69 = t674;
    *(uint64_t*)0x7fff001fed68 = v3046;

    // 0x140668cc8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t675;
    *(uint8_t*)0x7fff001fed66 = t676;
    *(uint8_t*)0x7fff001fed65 = t677;
    *(uint8_t*)0x7fff001fed64 = t678;
    *(uint8_t*)0x7fff001fed63 = t679;
    *(uint8_t*)0x7fff001fed62 = t680;
    *(uint8_t*)0x7fff001fed61 = t681;
    *(uint64_t*)0x7fff001fed60 = v3059;

    // 0x140668cd4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3072;

    // 0x140668cdd: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t682;
    *(uint8_t*)0x7fff001fed2e = t683;
    *(uint8_t*)0x7fff001fed2d = t684;
    *(uint8_t*)0x7fff001fed2c = t685;
    *(uint8_t*)0x7fff001fed2b = t686;
    *(uint8_t*)0x7fff001fed2a = t687;
    *(uint8_t*)0x7fff001fed29 = t688;
    *(uint64_t*)0x7fff001fed28 = v3085;

    // 0x140668cec: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t689;
    *(uint8_t*)0x7fff001fee06 = t690;
    *(uint8_t*)0x7fff001fee05 = t691;
    *(uint8_t*)0x7fff001fee04 = t692;
    *(uint8_t*)0x7fff001fee03 = t693;
    *(uint8_t*)0x7fff001fee02 = t694;
    *(uint8_t*)0x7fff001fee01 = t695;
    *(uint64_t*)0x7fff001fee00 = v3098;

    // 0x140668d00: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3113;

    // 0x140668d0f: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3126;

    // 0x140668d1e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t696;
    *(uint8_t*)0x7fff001fed26 = t697;
    *(uint8_t*)0x7fff001fed25 = t698;
    *(uint8_t*)0x7fff001fed24 = t699;
    *(uint8_t*)0x7fff001fed23 = t700;
    *(uint8_t*)0x7fff001fed22 = t701;
    *(uint8_t*)0x7fff001fed21 = t702;
    *(uint64_t*)0x7fff001fed20 = v3139;

    // 0x140668d2d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3152;

    // 0x140668d34: mov r9d, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t703;

    // 0x140668d44: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t704;
    *(uint8_t*)0x7fff001fedfe = t705;
    *(uint8_t*)0x7fff001fedfd = t706;
    *(uint8_t*)0x7fff001fedfc = t707;
    *(uint8_t*)0x7fff001fedfb = t708;
    *(uint8_t*)0x7fff001fedfa = t709;
    *(uint8_t*)0x7fff001fedf9 = t710;
    *(uint64_t*)0x7fff001fedf8 = v3168;

    // 0x140668d50: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t711;
    *(uint8_t*)0x7fff001fecf6 = t712;
    *(uint8_t*)0x7fff001fecf5 = t713;
    *(uint8_t*)0x7fff001fecf4 = t714;
    *(uint8_t*)0x7fff001fecf3 = t715;
    *(uint8_t*)0x7fff001fecf2 = t716;
    *(uint8_t*)0x7fff001fecf1 = t717;
    *(uint64_t*)0x7fff001fecf0 = v3181;

    // 0x140668d5f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3194;

    // 0x140668d6e: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t718;
    *(uint8_t*)0x7fff001fece6 = t719;
    *(uint8_t*)0x7fff001fece5 = t720;
    *(uint8_t*)0x7fff001fece4 = t721;
    *(uint8_t*)0x7fff001fece3 = t722;
    *(uint8_t*)0x7fff001fece2 = t723;
    *(uint8_t*)0x7fff001fece1 = t724;
    *(uint64_t*)0x7fff001fece0 = v3207;

    // 0x140668d85: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t725;
    *(uint8_t*)0x7fff001fecde = t726;
    *(uint8_t*)0x7fff001fecdd = t727;
    *(uint8_t*)0x7fff001fecdc = t728;
    *(uint8_t*)0x7fff001fecdb = t729;
    *(uint8_t*)0x7fff001fecda = t730;
    *(uint8_t*)0x7fff001fecd9 = t731;
    *(uint64_t*)0x7fff001fecd8 = v3222;

    // 0x140668e29: mov dword ptr [r8 + rcx], edx
    *(uint32_t*)0x7fff001fecc0 = 0x88ae00d9;

    // 0x140668e5d: mov word ptr [rdx + rbx], cx
    *(uint16_t*)0x7fff001fecc0 = 0x3f26;

    // 0x140668e6e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x92;
    *(uint8_t*)0x7fff001fed0e = 0x3d;
    *(uint8_t*)0x7fff001fed0d = 0xbf;
    *(uint8_t*)0x7fff001fed0c = 0x80;
    *(uint8_t*)0x7fff001fed0b = 0x21;
    *(uint8_t*)0x7fff001fed0a = 0xfd;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v3498;

    // 0x140668e7f: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x140668e89: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x8d;
    *(uint8_t*)0x7fff001fed06 = 0x8c;
    *(uint8_t*)0x7fff001fed05 = 0x1f;
    *(uint8_t*)0x7fff001fed04 = 0x19;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0xe9;
    *(uint8_t*)0x7fff001fed01 = 0x30;
    *(uint64_t*)0x7fff001fed00 = v3537;

    // 0x140668e9a: movdqu xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffff727885dac0b8c046;

    // 0x140668ec0: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t732;
    *(uint8_t*)0x7fff001fed1e = t733;
    *(uint8_t*)0x7fff001fed1d = t734;
    *(uint8_t*)0x7fff001fed1c = t735;
    *(uint8_t*)0x7fff001fed1b = t630;
    *(uint8_t*)0x7fff001fed1a = t631;
    *(uint8_t*)0x7fff001fed19 = t632;
    *(uint64_t*)0x7fff001fed18 = v3166;

    // 0x140668ec7: mov qword ptr [rdx + rbx], r9
    *(uint8_t*)0x7fff001fecc7 = t732;
    *(uint8_t*)0x7fff001fecc6 = t733;
    *(uint8_t*)0x7fff001fecc5 = t734;
    *(uint8_t*)0x7fff001fecc4 = t735;
    *(uint8_t*)0x7fff001fecc3 = t630;
    *(uint8_t*)0x7fff001fecc2 = t631;
    *(uint8_t*)0x7fff001fecc1 = t632;
    *(uint64_t*)0x7fff001fecc0 = v3166;

    // 0x140668ed8: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3644;

    // 0x140668eef: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3672;

    // 0x140668efd: mov qword ptr [rcx + rbx], r9
    *(uint8_t*)0x7fff001fecc7 = t732;
    *(uint8_t*)0x7fff001fecc6 = t733;
    *(uint8_t*)0x7fff001fecc5 = t734;
    *(uint8_t*)0x7fff001fecc4 = t735;
    *(uint8_t*)0x7fff001fecc3 = t630;
    *(uint8_t*)0x7fff001fecc2 = t631;
    *(uint8_t*)0x7fff001fecc1 = t632;
    *(uint64_t*)0x7fff001fecc0 = v3166;

    // 0x140668f01: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v3111;

    // 0x140668f61: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t736;
    *(uint8_t*)0x7fff001fed96 = t737;
    *(uint8_t*)0x7fff001fed95 = t738;
    *(uint8_t*)0x7fff001fed94 = t739;
    *(uint8_t*)0x7fff001fed93 = t630;
    *(uint8_t*)0x7fff001fed92 = t631;
    *(uint8_t*)0x7fff001fed91 = t632;
    *(uint64_t*)0x7fff001fed90 = v3817;

    // 0x140668f73: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t740;
    *(uint8_t*)0x7fff001fedee = t741;
    *(uint8_t*)0x7fff001feded = t742;
    *(uint8_t*)0x7fff001fedec = t743;
    *(uint8_t*)0x7fff001fedeb = t630;
    *(uint8_t*)0x7fff001fedea = t631;
    *(uint8_t*)0x7fff001fede9 = t632;
    *(uint64_t*)0x7fff001fede8 = v3842;

    // 0x140668f91: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3866;

    // 0x140668fc2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3932;

    // 0x140668fc6: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140669007: mov ecx, edx
    *(bytes<0>*)<sym> = t744;

    // 0x14066903c: mov ecx, edi
    *(bytes<0>*)<sym> = t745;

    // 0x140669075: mov ecx, edx
    *(bytes<0>*)<sym> = t746;

    // 0x1406690b4: mov ecx, edx
    *(bytes<0>*)<sym> = t747;

    // 0x1406690dd: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2915;

    // 0x1406690e9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4300;

    // 0x1406690f5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t748;
    *(uint8_t*)0x7fff001fee16 = t749;
    *(uint8_t*)0x7fff001fee15 = t750;
    *(uint8_t*)0x7fff001fee14 = t751;
    *(uint8_t*)0x7fff001fee13 = t630;
    *(uint8_t*)0x7fff001fee12 = t631;
    *(uint8_t*)0x7fff001fee11 = t632;
    *(uint64_t*)0x7fff001fee10 = v4319;

    // 0x140669126: mov ecx, edx
    *(bytes<0>*)<sym> = t752;

    // 0x14066913f: cmp r12, rax
    *(bytes<0>*)<sym> = t753;

    // 0x14066914a: and eax, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x140669150: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t755;
    *(uint8_t*)0x7fff001fedbe = t756;
    *(uint8_t*)0x7fff001fedbd = t757;
    *(uint8_t*)0x7fff001fedbc = t758;
    *(uint8_t*)0x7fff001fedbb = t759;
    *(uint8_t*)0x7fff001fedba = t760;
    *(uint8_t*)0x7fff001fedb9 = t761;
    *(uint64_t*)0x7fff001fedb8 = v4432;

    // 0x14066917e: mov ecx, edx
    *(bytes<0>*)<sym> = t762;

    // 0x1406691ad: mov ecx, edx
    *(bytes<0>*)<sym> = t763;

    // 0x1406691ca: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4596;

    // 0x1406691ef: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t764;
    *(uint8_t*)0x7fff001fee2c = t764;

    // 0x140669216: mov ecx, edi
    *(bytes<0>*)<sym> = t765;

    // 0x140669232: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t766;
    *(uint8_t*)0x7fff001fee2d = t766;

    // 0x140669260: mov ecx, edx
    *(bytes<0>*)<sym> = t767;

    // 0x14066926d: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001fecc7 = t768;
    *(uint8_t*)0x7fff001fecc6 = t769;
    *(uint8_t*)0x7fff001fecc5 = t770;
    *(uint8_t*)0x7fff001fecc4 = t771;
    *(uint8_t*)0x7fff001fecc3 = t630;
    *(uint8_t*)0x7fff001fecc2 = t631;
    *(uint8_t*)0x7fff001fecc1 = t632;
    *(uint64_t*)0x7fff001fecc0 = v4775;

    // 0x14066928b: cmp r12, rcx
    *(bytes<0>*)<sym> = t772;

    // 0x14066929a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t773;
    *(uint8_t*)0x7fff001fee2e = t773;

    // 0x1406692a3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4835;

    // 0x1406692c7: mov ecx, edx
    *(bytes<0>*)<sym> = t774;

    // 0x1406692d6: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t775;
    *(uint8_t*)0x7fff001fed8e = t776;
    *(uint8_t*)0x7fff001fed8d = t777;
    *(uint8_t*)0x7fff001fed8c = t778;
    *(uint8_t*)0x7fff001fed8b = t779;
    *(uint8_t*)0x7fff001fed8a = t780;
    *(uint8_t*)0x7fff001fed89 = t781;
    *(uint64_t*)0x7fff001fed88 = v4909;

    // 0x14066932b: mov ecx, edx
    *(bytes<0>*)<sym> = t782;

    // 0x14066935a: mov ecx, edx
    *(bytes<0>*)<sym> = t783;

    // 0x140669399: mov ecx, edx
    *(bytes<0>*)<sym> = t784;

    // 0x1406693cf: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5209;

    // 0x140669404: mov ecx, edx
    *(bytes<0>*)<sym> = t785;

    // 0x140669422: cmp rbx, rcx
    *(bytes<0>*)<sym> = t786;

    // 0x14066944e: mov ecx, edx
    *(bytes<0>*)<sym> = t787;

    // 0x14066945d: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5375;

    // 0x14066946e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t788;
    *(uint8_t*)0x7fff001feda6 = t789;
    *(uint8_t*)0x7fff001feda5 = t790;
    *(uint8_t*)0x7fff001feda4 = t791;
    *(uint8_t*)0x7fff001feda3 = t792;
    *(uint8_t*)0x7fff001feda2 = t793;
    *(uint8_t*)0x7fff001feda1 = t794;
    *(uint64_t*)0x7fff001feda0 = v4967;

    // 0x14066947b: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v5226;

    // 0x1406694b0: mov ecx, edx
    *(bytes<0>*)<sym> = t795;

    // 0x1406694ec: mov ecx, edx
    *(bytes<0>*)<sym> = t796;

    // 0x140669526: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5642;

    // 0x14066953d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t797;

    // 0x140669543: mov r13d, edx
    *(bytes<0>*)<sym> = t798;

    // 0x140669546: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = t798;

    // 0x14066956c: mov ecx, edx
    *(bytes<0>*)<sym> = t799;

    // 0x14066958c: cmp r12, rcx
    *(bytes<0>*)<sym> = t800;

    // 0x1406695b6: mov ecx, r12d
    *(bytes<0>*)<sym> = t801;

    // 0x1406695d0: cmp r13, rcx
    *(bytes<0>*)<sym> = t802;

    // 0x1406695db: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede4 = t803;
    *(uint32_t*)0x7fff001fede4 = t804;

    // 0x1406695de: mov ecx, edi
    *(bytes<0>*)<sym> = t805;

    // 0x1406695e0: and ecx, edx
    *(bytes<0>*)<sym> = t806;

    // 0x140669607: mov ecx, edx
    *(bytes<0>*)<sym> = t807;

    // 0x140669658: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t808;
    *(uint8_t*)0x7fff001fee06 = t809;
    *(uint8_t*)0x7fff001fee05 = t810;
    *(uint8_t*)0x7fff001fee04 = t811;
    *(uint8_t*)0x7fff001fee03 = t812;
    *(uint8_t*)0x7fff001fee02 = t813;
    *(uint8_t*)0x7fff001fee01 = t814;
    *(uint64_t*)0x7fff001fee00 = v6023;

    // 0x1406696be: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = t815;
    *(uint8_t*)0x7fff001fee46 = t816;
    *(uint8_t*)0x7fff001fee45 = t817;
    *(uint8_t*)0x7fff001fee44 = t818;
    *(uint8_t*)0x7fff001fee43 = t819;
    *(uint8_t*)0x7fff001fee42 = t820;
    *(uint8_t*)0x7fff001fee41 = t821;
    *(uint64_t*)0x7fff001fee40 = v6031;

    // 0x1406696c1: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t822;
    *(uint8_t*)0x7fff001fee4e = t823;
    *(uint8_t*)0x7fff001fee4d = t824;
    *(uint8_t*)0x7fff001fee4c = t825;
    *(uint8_t*)0x7fff001fee4b = t826;
    *(uint8_t*)0x7fff001fee4a = t827;
    *(uint8_t*)0x7fff001fee49 = t828;
    *(uint64_t*)0x7fff001fee48 = v6158;

    // 0x140669707: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6069;

    // 0x140669735: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t829;
    *(uint8_t*)0x7fff001fee76 = t830;
    *(uint8_t*)0x7fff001fee75 = t831;
    *(uint8_t*)0x7fff001fee74 = t832;
    *(uint8_t*)0x7fff001fee73 = t833;
    *(uint8_t*)0x7fff001fee72 = t834;
    *(uint8_t*)0x7fff001fee71 = t835;
    *(uint64_t*)0x7fff001fee70 = v6321;

    // 0x14066976d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6388;

    // 0x140669771: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v6315;

    // 0x140669780: mov qword ptr [rbx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6421;

    // 0x1406697ec: mov qword ptr [rbx + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6542;

    // 0x1406697f3: mov qword ptr [rbx + 0xd8], rdi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6534;

    // 0x140669841: mov ebx, r13d
    *(bytes<0>*)<sym> = t836;

    // 0x140669844: or ebx, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x140669846: cmp r9, r10
    *(bytes<0>*)<sym> = t838;

    // 0x140669849: adc r13d, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x14066984f: cmp r9, rdi
    *(bytes<0>*)<sym> = t840;

    // 0x140669852: sbb r13d, ebx
    *(bytes<0>*)<sym> = t841;

    // 0x14066987a: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t842;
    *(uint8_t*)0x7fff001fef2e = t843;
    *(uint8_t*)0x7fff001fef2d = t844;
    *(uint8_t*)0x7fff001fef2c = t845;
    *(uint8_t*)0x7fff001fef2b = t846;
    *(uint8_t*)0x7fff001fef2a = t847;
    *(uint8_t*)0x7fff001fef29 = t848;
    *(uint64_t*)0x7fff001fef28 = v6762;

    // 0x1406698ef: mov ecx, eax
    *(bytes<0>*)<sym> = t849;

    // 0x14066990a: movzx r10d, cl
    *(bytes<0>*)<sym> = t850;
    *(bytes<0>*)<sym> = t851;

    // 0x14066996a: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7013;

    // 0x1406699a0: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t852;
    *(uint8_t*)0x7fff001fef66 = t853;
    *(uint8_t*)0x7fff001fef65 = t854;
    *(uint8_t*)0x7fff001fef64 = t855;
    *(uint8_t*)0x7fff001fef63 = t856;
    *(uint8_t*)0x7fff001fef62 = t857;
    *(uint8_t*)0x7fff001fef61 = t858;
    *(uint64_t*)0x7fff001fef60 = v7073;

    // 0x1406699d3: mov qword ptr [r14 + 0x128], rsi
    *(uint64_t*)0x7fff001fef68 = v7125;

    // 0x140669a08: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t859;
    *(uint8_t*)0x7fff001fef96 = t860;
    *(uint8_t*)0x7fff001fef95 = t861;
    *(uint8_t*)0x7fff001fef94 = t862;
    *(uint8_t*)0x7fff001fef93 = t863;
    *(uint8_t*)0x7fff001fef92 = t864;
    *(uint8_t*)0x7fff001fef91 = t865;
    *(uint64_t*)0x7fff001fef90 = v7174;

    // 0x140669aa7: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t866;
    *(uint8_t*)0x7fff001fefb6 = t867;
    *(uint8_t*)0x7fff001fefb5 = t868;
    *(uint8_t*)0x7fff001fefb4 = t869;
    *(uint8_t*)0x7fff001fefb3 = t870;
    *(uint8_t*)0x7fff001fefb2 = t871;
    *(uint8_t*)0x7fff001fefb1 = t872;
    *(uint64_t*)0x7fff001fefb0 = v7345;

    // 0x140669ac2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7382;

    // 0x140669ad7: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7403;

    // 0x142c0457d: push rbp
    *(uint8_t*)0x7fff001fee37 = t873;
    *(uint8_t*)0x7fff001fee36 = t874;
    *(uint8_t*)0x7fff001fee35 = t875;
    *(uint8_t*)0x7fff001fee34 = t876;
    *(uint8_t*)0x7fff001fee33 = t877;
    *(uint8_t*)0x7fff001fee32 = t878;
    *(uint8_t*)0x7fff001fee31 = t879;
    *(uint64_t*)0x7fff001fee30 = v7576;

    // 0x142c0459b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v7193;

    // 0x142c045ac: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7622;

    // 0x142c045d8: mov r12d, r8d
    *(bytes<0>*)<sym> = t880;

    // 0x142c045de: mov r9d, r8d
    *(bytes<0>*)<sym> = t880;

    // 0x142c04618: mov ecx, edx
    *(bytes<0>*)<sym> = t881;

    // 0x142c04647: mov ecx, edx
    *(bytes<0>*)<sym> = t882;

    // 0x142c0468a: mov ecx, edx
    *(bytes<0>*)<sym> = t883;

    // 0x142c046cd: mov ecx, edx
    *(bytes<0>*)<sym> = t884;

    // 0x142c04723: movzx eax, r8b
    *(bytes<0>*)<sym> = t885;
    *(bytes<0>*)<sym> = t886;

    // 0x142c0473b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfadcf1d19ec67a66;

    // 0x142c04752: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd79a5541c2f044;

    // 0x142c04759: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8130;

    // 0x142c0476a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd79a5541c2f043;

    // 0x142c04771: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v8160;

    // 0x142c04791: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v8111;

    // 0x142c0479c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t887;
    *(uint8_t*)0x7fff001fee2e = t888;
    *(uint8_t*)0x7fff001fee2d = t889;
    *(uint8_t*)0x7fff001fee2c = t890;
    *(uint8_t*)0x7fff001fee2b = t891;
    *(uint8_t*)0x7fff001fee2a = t892;
    *(uint8_t*)0x7fff001fee29 = t893;
    *(uint64_t*)0x7fff001fee28 = v8239;

    // 0x142c047c3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t894;
    *(uint8_t*)0x7fff001fedf6 = t895;
    *(uint8_t*)0x7fff001fedf5 = t896;
    *(uint8_t*)0x7fff001fedf4 = t897;
    *(uint8_t*)0x7fff001fedf3 = t898;
    *(uint8_t*)0x7fff001fedf2 = t899;
    *(uint8_t*)0x7fff001fedf1 = t900;
    *(uint64_t*)0x7fff001fedf0 = v8090;

    // 0x142c047d5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v7971;

    // 0x142c047ec: cmp r13, rax
    *(bytes<0>*)<sym> = 0x358216f18099e18f;

    // 0x142c047ff: cmp r13, rax
    *(bytes<0>*)<sym> = 0x358216f18099e190;

    // 0x142c04805: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8388;

    // 0x142c0481b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8403;

    // 0x142c048ec: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v7605;

    // 0x142c049dd: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8723;

    // 0x142c04a36: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t901;
    *(uint8_t*)0x7fff001fed8e = t902;
    *(uint8_t*)0x7fff001fed8d = t903;
    *(uint8_t*)0x7fff001fed8c = t904;
    *(uint8_t*)0x7fff001fed8b = t905;
    *(uint8_t*)0x7fff001fed8a = t906;
    *(uint8_t*)0x7fff001fed89 = t907;
    *(uint64_t*)0x7fff001fed88 = v9042;

    // 0x142c04a41: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t908;
    *(uint8_t*)0x7fff001fede6 = t909;
    *(uint8_t*)0x7fff001fede5 = t910;
    *(uint8_t*)0x7fff001fede4 = t911;
    *(uint8_t*)0x7fff001fede3 = t912;
    *(uint8_t*)0x7fff001fede2 = t913;
    *(uint8_t*)0x7fff001fede1 = t914;
    *(uint64_t*)0x7fff001fede0 = v9055;

    // 0x142c04a49: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t915;
    *(uint8_t*)0x7fff001fedde = t916;
    *(uint8_t*)0x7fff001feddd = t917;
    *(uint8_t*)0x7fff001feddc = t918;
    *(uint8_t*)0x7fff001feddb = t919;
    *(uint8_t*)0x7fff001fedda = t920;
    *(uint8_t*)0x7fff001fedd9 = t921;
    *(uint64_t*)0x7fff001fedd8 = v9068;

    // 0x142c04a51: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t922;
    *(uint8_t*)0x7fff001fedee = t923;
    *(uint8_t*)0x7fff001feded = t924;
    *(uint8_t*)0x7fff001fedec = t925;
    *(uint8_t*)0x7fff001fedeb = t926;
    *(uint8_t*)0x7fff001fedea = t927;
    *(uint8_t*)0x7fff001fede9 = t928;
    *(uint64_t*)0x7fff001fede8 = v9081;

    // 0x142c04a5c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t929;
    *(uint8_t*)0x7fff001fedae = t930;
    *(uint8_t*)0x7fff001fedad = t931;
    *(uint8_t*)0x7fff001fedac = t932;
    *(uint8_t*)0x7fff001fedab = t933;
    *(uint8_t*)0x7fff001fedaa = t934;
    *(uint8_t*)0x7fff001feda9 = t935;
    *(uint64_t*)0x7fff001feda8 = v9094;

    // 0x142c04a6a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t936;
    *(uint8_t*)0x7fff001fedb6 = t937;
    *(uint8_t*)0x7fff001fedb5 = t938;
    *(uint8_t*)0x7fff001fedb4 = t939;
    *(uint8_t*)0x7fff001fedb3 = t940;
    *(uint8_t*)0x7fff001fedb2 = t941;
    *(uint8_t*)0x7fff001fedb1 = t942;
    *(uint64_t*)0x7fff001fedb0 = v9107;

    // 0x142c04a75: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9120;

    // 0x142c04a83: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t943;
    *(uint8_t*)0x7fff001fed3e = t944;
    *(uint8_t*)0x7fff001fed3d = t945;
    *(uint8_t*)0x7fff001fed3c = t946;
    *(uint8_t*)0x7fff001fed3b = t947;
    *(uint8_t*)0x7fff001fed3a = t948;
    *(uint8_t*)0x7fff001fed39 = t949;
    *(uint64_t*)0x7fff001fed38 = v9133;

    // 0x142c04a91: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9146;

    // 0x142c04a9f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t950;
    *(uint8_t*)0x7fff001fedd6 = t951;
    *(uint8_t*)0x7fff001fedd5 = t952;
    *(uint8_t*)0x7fff001fedd4 = t953;
    *(uint8_t*)0x7fff001fedd3 = t954;
    *(uint8_t*)0x7fff001fedd2 = t955;
    *(uint8_t*)0x7fff001fedd1 = t956;
    *(uint64_t*)0x7fff001fedd0 = v9159;

    // 0x142c04aaa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t957;
    *(uint8_t*)0x7fff001fed26 = t958;
    *(uint8_t*)0x7fff001fed25 = t959;
    *(uint8_t*)0x7fff001fed24 = t960;
    *(uint8_t*)0x7fff001fed23 = t961;
    *(uint8_t*)0x7fff001fed22 = t962;
    *(uint8_t*)0x7fff001fed21 = t963;
    *(uint64_t*)0x7fff001fed20 = v9172;

    // 0x142c04ad1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9193;

    // 0x142c04b01: mov qword ptr [r10 + rbx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8715;

    // 0x142c04b19: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe1d80a95bd1eb5a8;

    // 0x142c04b2a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9293;

    // 0x142c04b68: mov ecx, esi
    *(bytes<0>*)<sym> = t964;

    // 0x142c04b9a: mov ecx, esi
    *(bytes<0>*)<sym> = t965;

    // 0x142c04bdc: mov ecx, esi
    *(bytes<0>*)<sym> = t966;

    // 0x142c04c06: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9546;

    // 0x142c04c21: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t967;
    *(uint8_t*)0x7fff001fed4e = t968;
    *(uint8_t*)0x7fff001fed4d = t969;
    *(uint8_t*)0x7fff001fed4c = t970;
    *(uint8_t*)0x7fff001fed4b = t971;
    *(uint8_t*)0x7fff001fed4a = t972;
    *(uint8_t*)0x7fff001fed49 = t973;
    *(uint64_t*)0x7fff001fed48 = v9578;

    // 0x142c04c4e: mov ecx, esi
    *(bytes<0>*)<sym> = t974;

    // 0x142c04c72: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t975;
    *(uint8_t*)0x7fff001fed5e = t976;
    *(uint8_t*)0x7fff001fed5d = t977;
    *(uint8_t*)0x7fff001fed5c = t978;
    *(uint8_t*)0x7fff001fed5b = t979;
    *(uint8_t*)0x7fff001fed5a = t980;
    *(uint8_t*)0x7fff001fed59 = t981;
    *(uint64_t*)0x7fff001fed58 = v9679;

    // 0x142c04c7f: movzx eax, sil
    *(bytes<0>*)<sym> = t982;
    *(bytes<0>*)<sym> = t983;

    // 0x142c04ca6: mov ecx, esi
    *(bytes<0>*)<sym> = t984;

    // 0x142c04cab: and r14d, eax
    *(bytes<0>*)<sym> = t985;

    // 0x142c04cb1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t986;
    *(uint8_t*)0x7fff001fedfe = t987;
    *(uint8_t*)0x7fff001fedfd = t988;
    *(uint8_t*)0x7fff001fedfc = t989;
    *(uint8_t*)0x7fff001fedfb = t990;
    *(uint8_t*)0x7fff001fedfa = t991;
    *(uint8_t*)0x7fff001fedf9 = t992;
    *(uint64_t*)0x7fff001fedf8 = v9751;

    // 0x142c04cf3: mov ecx, ebx
    *(bytes<0>*)<sym> = t993;

    // 0x142c04d22: mov ecx, ebx
    *(bytes<0>*)<sym> = t993;

    // 0x142c04d46: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x7;
    *(uint8_t*)0x7fff001fed6e = 0x3c;
    *(uint8_t*)0x7fff001fed6d = 0xda;
    *(uint8_t*)0x7fff001fed6c = 0x44;
    *(uint8_t*)0x7fff001fed6b = 0x39;
    *(uint8_t*)0x7fff001fed6a = 0xe4;
    *(uint8_t*)0x7fff001fed69 = 0x21;
    *(uint64_t*)0x7fff001fed68 = v9938;

    // 0x142c04d5a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9189;

    // 0x142c04d72: mov ecx, ebx
    *(bytes<0>*)<sym> = t993;

    // 0x142c04d9c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10052;

    // 0x142c04dc1: mov ecx, ebx
    *(bytes<0>*)<sym> = t993;

    // 0x142c04de2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xe2;
    *(uint8_t*)0x7fff001fed76 = 0x71;
    *(uint8_t*)0x7fff001fed75 = 0x64;
    *(uint8_t*)0x7fff001fed74 = 0x6b;
    *(uint8_t*)0x7fff001fed73 = 0x4d;
    *(uint8_t*)0x7fff001fed72 = 0x44;
    *(uint8_t*)0x7fff001fed71 = 0xe8;
    *(uint64_t*)0x7fff001fed70 = v10130;

    // 0x142c04e00: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10176;

    // 0x142c04e18: movzx ecx, cl
    *(bytes<0>*)<sym> = t994;
    *(bytes<0>*)<sym> = t995;

    // 0x142c04e1b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t996;
    *(uint8_t*)0x7fff001fee0e = t997;
    *(uint8_t*)0x7fff001fee0d = t998;
    *(uint8_t*)0x7fff001fee0c = t999;
    *(uint8_t*)0x7fff001fee0b = t1000;
    *(uint8_t*)0x7fff001fee0a = t1001;
    *(uint8_t*)0x7fff001fee09 = t1002;
    *(uint64_t*)0x7fff001fee08 = v10217;

    // 0x142c04e6e: mov ecx, edx
    *(bytes<0>*)<sym> = t1003;

    // 0x142c04e9c: mov ecx, r11d
    *(bytes<0>*)<sym> = t1004;

    // 0x142c04ed3: mov ecx, edx
    *(bytes<0>*)<sym> = t1005;

    // 0x142c04f0a: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10498;

    // 0x142c04f3f: mov ecx, edx
    *(bytes<0>*)<sym> = t1006;

    // 0x142c04f58: cmp r13, rcx
    *(bytes<0>*)<sym> = t1007;

    // 0x142c04f8f: mov ecx, edx
    *(bytes<0>*)<sym> = t1008;

    // 0x142c04f9e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t1009;
    *(uint8_t*)0x7fff001fed56 = t1010;
    *(uint8_t*)0x7fff001fed55 = t1011;
    *(uint8_t*)0x7fff001fed54 = t1012;
    *(uint8_t*)0x7fff001fed53 = t1013;
    *(uint8_t*)0x7fff001fed52 = t1014;
    *(uint8_t*)0x7fff001fed51 = t1015;
    *(uint64_t*)0x7fff001fed50 = v10675;

    // 0x142c04fe1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10617;

    // 0x142c04fef: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t1016;
    *(uint8_t*)0x7fff001fed66 = t1017;
    *(uint8_t*)0x7fff001fed65 = t1018;
    *(uint8_t*)0x7fff001fed64 = t1019;
    *(uint8_t*)0x7fff001fed63 = t1020;
    *(uint8_t*)0x7fff001fed62 = t1021;
    *(uint8_t*)0x7fff001fed61 = t1022;
    *(uint64_t*)0x7fff001fed60 = v10796;

    // 0x142c05034: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1023;
    *(uint8_t*)0x7fff001fee26 = t1024;
    *(uint8_t*)0x7fff001fee25 = t1025;
    *(uint8_t*)0x7fff001fee24 = t1026;
    *(uint8_t*)0x7fff001fee23 = t1027;
    *(uint8_t*)0x7fff001fee22 = t1028;
    *(uint8_t*)0x7fff001fee21 = t1029;
    *(uint64_t*)0x7fff001fee20 = v10858;

    // 0x142c050ad: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1030;
    *(uint8_t*)0x7fff001fede6 = t1031;
    *(uint8_t*)0x7fff001fede5 = t1032;
    *(uint8_t*)0x7fff001fede4 = t1033;
    *(uint8_t*)0x7fff001fede3 = t1034;
    *(uint8_t*)0x7fff001fede2 = t1035;
    *(uint8_t*)0x7fff001fede1 = t1036;
    *(uint64_t*)0x7fff001fede0 = v11034;

    // 0x142c05110: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t1037;
    *(uint8_t*)0x7fff001fedde = t1038;
    *(uint8_t*)0x7fff001feddd = t1039;
    *(uint8_t*)0x7fff001feddc = t1040;
    *(uint8_t*)0x7fff001feddb = t1041;
    *(uint8_t*)0x7fff001fedda = t1042;
    *(uint8_t*)0x7fff001fedd9 = t1043;
    *(uint64_t*)0x7fff001fedd8 = v11162;

    // 0x142c05148: or ebx, r11d
    *(bytes<0>*)<sym> = t1044;

    // 0x142c0514b: cmp r9, r10
    *(bytes<0>*)<sym> = v11215;

    // 0x142c0514e: adc edx, r11d
    *(bytes<0>*)<sym> = t1045;

    // 0x142c05154: cmp r9, rsi
    *(bytes<0>*)<sym> = v11215;

    // 0x142c05157: sbb edx, ebx
    *(bytes<0>*)<sym> = t1046;

    // 0x142c051ba: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1047;
    *(uint8_t*)0x7fff001fedee = t1048;
    *(uint8_t*)0x7fff001feded = t1049;
    *(uint8_t*)0x7fff001fedec = t1050;
    *(uint8_t*)0x7fff001fedeb = t1051;
    *(uint8_t*)0x7fff001fedea = t1052;
    *(uint8_t*)0x7fff001fede9 = t1053;
    *(uint64_t*)0x7fff001fede8 = v11396;

    // 0x142c051db: movzx eax, bl
    *(bytes<0>*)<sym> = t1054;
    *(bytes<0>*)<sym> = t1055;

    // 0x142c051ef: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1056;
    *(uint8_t*)0x7fff001fee06 = t1057;
    *(uint8_t*)0x7fff001fee05 = t1058;
    *(uint8_t*)0x7fff001fee04 = t1059;
    *(uint8_t*)0x7fff001fee03 = t1060;
    *(uint8_t*)0x7fff001fee02 = t1061;
    *(uint8_t*)0x7fff001fee01 = t1062;
    *(uint64_t*)0x7fff001fee00 = v11473;

    // 0x142c05201: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1063;
    *(uint8_t*)0x7fff001fedb6 = t1064;
    *(uint8_t*)0x7fff001fedb5 = t1065;
    *(uint8_t*)0x7fff001fedb4 = t1066;
    *(uint8_t*)0x7fff001fedb3 = t1067;
    *(uint8_t*)0x7fff001fedb2 = t1068;
    *(uint8_t*)0x7fff001fedb1 = t1069;
    *(uint64_t*)0x7fff001fedb0 = v11506;

    // 0x142c05228: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11539;

    // 0x142c0525c: movzx eax, sil
    *(bytes<0>*)<sym> = t1070;
    *(bytes<0>*)<sym> = t1071;

    // 0x142c05260: and eax, 1
    *(bytes<0>*)<sym> = t1072;

    // 0x142c0527f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x6a;
    *(uint8_t*)0x7fff001fee16 = 0x64;
    *(uint8_t*)0x7fff001fee15 = 0x12;
    *(uint8_t*)0x7fff001fee14 = 0x73;
    *(uint8_t*)0x7fff001fee13 = 0xef;
    *(uint8_t*)0x7fff001fee12 = 0xee;
    *(uint8_t*)0x7fff001fee11 = 0xf4;
    *(uint64_t*)0x7fff001fee10 = v11642;

    // 0x142c0529f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11673;

    // 0x142c052aa: or ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1073;

    // 0x142c052ad: or ecx, r8d
    *(bytes<0>*)<sym> = t1074;

    // 0x142c052b0: and ecx, eax
    *(bytes<0>*)<sym> = t1075;

    // 0x142c052d5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1076;
    *(uint8_t*)0x7fff001fedc6 = t1077;
    *(uint8_t*)0x7fff001fedc5 = t1078;
    *(uint8_t*)0x7fff001fedc4 = t1079;
    *(uint8_t*)0x7fff001fedc3 = t1080;
    *(uint8_t*)0x7fff001fedc2 = t1081;
    *(uint8_t*)0x7fff001fedc1 = t1082;
    *(uint64_t*)0x7fff001fedc0 = v11741;

    // 0x142c0530a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11798;

    // 0x142c05366: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c05397: cmp qword ptr [rbp - 0x60], r8
    *(bytes<0>*)<sym> = v11798;

    // 0x142c053bd: cmp r11, r8
    *(bytes<0>*)<sym> = v11851;

    // 0x142c053e7: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x73cb2758;

    // 0x142c0541d: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0542a: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c05435: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x339f1502;

    // 0x142c05443: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t1083;
    *(uint8_t*)0x7fff001fee46 = t1084;
    *(uint8_t*)0x7fff001fee45 = t1085;
    *(uint8_t*)0x7fff001fee44 = t1086;
    *(uint8_t*)0x7fff001fee43 = t1087;
    *(uint8_t*)0x7fff001fee42 = t1088;
    *(uint8_t*)0x7fff001fee41 = t1089;
    *(uint64_t*)0x7fff001fee40 = v12286;

    // 0x142c0544b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1090;
    *(uint8_t*)0x7fff001fee4e = t1091;
    *(uint8_t*)0x7fff001fee4d = t1092;
    *(uint8_t*)0x7fff001fee4c = t1093;
    *(uint8_t*)0x7fff001fee4b = t1094;
    *(uint8_t*)0x7fff001fee4a = t1095;
    *(uint8_t*)0x7fff001fee49 = t1096;
    *(uint64_t*)0x7fff001fee48 = v12299;

    // 0x142c05454: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1097;
    *(uint8_t*)0x7fff001fee76 = t1098;
    *(uint8_t*)0x7fff001fee75 = t1099;
    *(uint8_t*)0x7fff001fee74 = t1100;
    *(uint8_t*)0x7fff001fee73 = t1101;
    *(uint8_t*)0x7fff001fee72 = t1102;
    *(uint8_t*)0x7fff001fee71 = t1103;
    *(uint64_t*)0x7fff001fee70 = v12312;

    // 0x142c0545d: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t1104;
    *(uint8_t*)0x7fff001fee96 = t1105;
    *(uint8_t*)0x7fff001fee95 = t1106;
    *(uint8_t*)0x7fff001fee94 = t1107;
    *(uint8_t*)0x7fff001fee93 = t1108;
    *(uint8_t*)0x7fff001fee92 = t1109;
    *(uint8_t*)0x7fff001fee91 = t1110;
    *(uint64_t*)0x7fff001fee90 = v12325;

    // 0x142c05466: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t1111;
    *(uint8_t*)0x7fff001feece = t1112;
    *(uint8_t*)0x7fff001feecd = t1113;
    *(uint8_t*)0x7fff001feecc = t1114;
    *(uint8_t*)0x7fff001feecb = t1115;
    *(uint8_t*)0x7fff001feeca = t1116;
    *(uint8_t*)0x7fff001feec9 = t1117;
    *(uint64_t*)0x7fff001feec8 = v12338;

    // 0x142c05472: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1118;
    *(uint8_t*)0x7fff001fef2e = t1119;
    *(uint8_t*)0x7fff001fef2d = t1120;
    *(uint8_t*)0x7fff001fef2c = t1121;
    *(uint8_t*)0x7fff001fef2b = t1122;
    *(uint8_t*)0x7fff001fef2a = t1123;
    *(uint8_t*)0x7fff001fef29 = t1124;
    *(uint64_t*)0x7fff001fef28 = v12351;

    // 0x142c0547e: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12364;

    // 0x142c0548a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x6a;
    *(uint8_t*)0x7fff001fef66 = 0x64;
    *(uint8_t*)0x7fff001fef65 = 0x12;
    *(uint8_t*)0x7fff001fef64 = 0x73;
    *(uint8_t*)0x7fff001fef63 = 0xef;
    *(uint8_t*)0x7fff001fef62 = 0xee;
    *(uint8_t*)0x7fff001fef61 = 0xf4;
    *(uint64_t*)0x7fff001fef60 = v12377;

    // 0x142c05496: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12390;

    // 0x142c054a2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1125;
    *(uint8_t*)0x7fff001fef96 = t1126;
    *(uint8_t*)0x7fff001fef95 = t1127;
    *(uint8_t*)0x7fff001fef94 = t1128;
    *(uint8_t*)0x7fff001fef93 = t1129;
    *(uint8_t*)0x7fff001fef92 = t1130;
    *(uint8_t*)0x7fff001fef91 = t1131;
    *(uint64_t*)0x7fff001fef90 = v12403;

    // 0x142c05535: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1132;
    *(uint8_t*)0x7fff001fefb6 = t1133;
    *(uint8_t*)0x7fff001fefb5 = t1134;
    *(uint8_t*)0x7fff001fefb4 = t1135;
    *(uint8_t*)0x7fff001fefb3 = t1136;
    *(uint8_t*)0x7fff001fefb2 = t1137;
    *(uint8_t*)0x7fff001fefb1 = t1138;
    *(uint64_t*)0x7fff001fefb0 = v12607;

    // 0x142c05566: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1139;
    *(uint8_t*)0x7fff001fefde = t1140;
    *(uint8_t*)0x7fff001fefdd = t1141;
    *(uint8_t*)0x7fff001fefdc = t1142;
    *(uint8_t*)0x7fff001fefdb = t1143;
    *(uint8_t*)0x7fff001fefda = t1144;
    *(uint8_t*)0x7fff001fefd9 = t1145;
    *(uint64_t*)0x7fff001fefd8 = v12650;

    // 0x14045702e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x140457033;

    // 0x14045703b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x14045703f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1146;
    *(uint8_t*)0x7fff001feff6 = t1147;
    *(uint8_t*)0x7fff001feff5 = t1148;
    *(uint8_t*)0x7fff001feff4 = t1149;
    *(uint8_t*)0x7fff001feff3 = t1150;
    *(uint8_t*)0x7fff001feff2 = t1151;
    *(uint8_t*)0x7fff001feff1 = t1152;
    *(uint64_t*)0x7fff001feff0 = v12901;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1153;
    *(uint8_t*)0x7fff001fefee = t1154;
    *(uint8_t*)0x7fff001fefed = t1155;
    *(uint8_t*)0x7fff001fefec = t1156;
    *(uint8_t*)0x7fff001fefeb = t1157;
    *(uint8_t*)0x7fff001fefea = t1158;
    *(uint8_t*)0x7fff001fefe9 = t1159;
    *(uint64_t*)0x7fff001fefe8 = v12909;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1160;
    *(uint8_t*)0x7fff001fefe6 = t1161;
    *(uint8_t*)0x7fff001fefe5 = t1162;
    *(uint8_t*)0x7fff001fefe4 = t1163;
    *(uint8_t*)0x7fff001fefe3 = t1164;
    *(uint8_t*)0x7fff001fefe2 = t1165;
    *(uint8_t*)0x7fff001fefe1 = t1166;
    *(uint64_t*)0x7fff001fefe0 = v12941;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1167;
    *(uint8_t*)0x7fff001fefde = t1168;
    *(uint8_t*)0x7fff001fefdd = t1169;
    *(uint8_t*)0x7fff001fefdc = t1170;
    *(uint8_t*)0x7fff001fefdb = t1171;
    *(uint8_t*)0x7fff001fefda = t1172;
    *(uint8_t*)0x7fff001fefd9 = t1173;
    *(uint64_t*)0x7fff001fefd8 = v12939;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t1174;
    *(uint8_t*)0x7fff001fefa6 = t1175;
    *(uint8_t*)0x7fff001fefa5 = t1176;
    *(uint8_t*)0x7fff001fefa4 = t1177;
    *(uint8_t*)0x7fff001fefa3 = t1178;
    *(uint8_t*)0x7fff001fefa2 = t1179;
    *(uint8_t*)0x7fff001fefa1 = t1180;
    *(uint64_t*)0x7fff001fefa0 = v13023;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t1181;
    *(uint8_t*)0x7fff001fef9e = t1182;
    *(uint8_t*)0x7fff001fef9d = t1183;
    *(uint8_t*)0x7fff001fef9c = t1184;
    *(uint8_t*)0x7fff001fef9b = t1185;
    *(uint8_t*)0x7fff001fef9a = t1186;
    *(uint8_t*)0x7fff001fef99 = t1187;
    *(uint64_t*)0x7fff001fef98 = v13060;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1188;
    *(uint8_t*)0x7fff001fef96 = t1189;
    *(uint8_t*)0x7fff001fef95 = t1190;
    *(uint8_t*)0x7fff001fef94 = t1191;
    *(uint8_t*)0x7fff001fef93 = t1192;
    *(uint8_t*)0x7fff001fef92 = t1193;
    *(uint8_t*)0x7fff001fef91 = t1194;
    *(uint64_t*)0x7fff001fef90 = v13073;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1195;
```
