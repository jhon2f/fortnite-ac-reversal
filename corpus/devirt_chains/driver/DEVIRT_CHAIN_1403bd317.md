# Devirtualized pseudocode — chain driver_1403bd317

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bd317` |
| seed | `0xf5261875c50779ae` |
| insns_emulated | `3473` |
| expected_insns | `1064` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1256` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1001 |
| raw mem_writes | 5916 |
| stmts after lifting | 2307 |
| constant-only writes before fold | 949 |
| constant-only writes after fold  | 949 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 464 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1258
```

## CSE common sub-expressions

```
    t1 = (0x1c + v2805)
    t2 = (v2805 >> 0x23)
    t3 = (v2842 & v2833)
    t4 = zext<?>(v2859)
    t5 = (v2860 << 0x23)
    t6 = (v2868 | v2844)
    t7 = (v2971 - v2875)
    t8 = (v3000 * v2818)
    t9 = (v3013 ^ v3011)
   t10 = (v3017 * v3011)
   t11 = (v3028 >> 0x3c)
   t12 = (v3037 >> 0x20)
   t13 = (v3039 >> (zext<64>(extract<7:0>(v3030)) & 0x3f))
   t14 = (v3055 ^ v3053)
   t15 = (v3059 * v3053)
   t16 = (v3070 >> 0x3c)
   t17 = (v3079 >> 0x20)
   t18 = (v3081 >> (zext<64>(extract<7:0>(v3072)) & 0x3f))
   t19 = (v3046 ^ v3024)
   t20 = (v3095 * v3011)
   t21 = (v3088 ^ v3066)
   t22 = (v3106 * v3053)
   t23 = (v3113 ^ v3102)
   t24 = (v3124 ^ v3117)
   t25 = (v3146 ^ v3133)
   t26 = (v3148 * v3133)
   t27 = (v3159 >> 0x3c)
   t28 = (v3168 >> 0x20)
   t29 = (v3170 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
   t30 = (v3177 ^ v3155)
   t31 = (v3184 * v3133)
   t32 = (v3191 ^ v3102)
   t33 = (v3213 ^ v3206)
   t34 = (v3215 | v3126)
   t35 = concat(extract<63:8>(v3126), ((v3247 == 1) ? 0x1 : 0x0))
   t36 = (v3253 ^ v3251)
   t37 = (v3255 * v3251)
   t38 = (v3266 >> 0x3c)
   t39 = (v3275 >> 0x20)
   t40 = (v3277 >> (zext<64>(extract<7:0>(v3268)) & 0x3f))
   t41 = (v3284 ^ v3262)
   t42 = (v3291 * v3251)
   t43 = concat(0x0, (0x1 & ((v3247 == 1) ? 0x1 : 0x0)))
   t44 = (v3298 ^ v3102)
   t45 = concat(0x0, ((v3324 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3331)
   t47 = zext<?>(v3334)
   t48 = zext<?>(v3554)
   t49 = zext<?>(v3599)
   t50 = zext<?>(v3607)
   t51 = (v3643 * v3522)
   t52 = (v3649 * v3628)
   t53 = (v3645 + v3651)
   t54 = (v3655 * v3335)
   t55 = (v3651 - v3663)
   t56 = (v3548 + v3678)
   t57 = zext<?>(v3723)
   t58 = concat(extract<63:16>(v3724), (extract<15:0>(v3723) + zext<?>(v3756)))
   t59 = zext<?>(v3770)
   t60 = zext<?>(v3779)
   t61 = zext<?>(v3787)
   t62 = zext<?>(v4011)
   t63 = (v4026 >> 0x19)
   t64 = zext<?>(v4062)
   t65 = zext<?>(v4070)
   t66 = (v4078 >> 0x1a)
   t67 = zext<?>(v4105)
   t68 = concat(0x0, (((~(v4123) & ~(v4127)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4148)
   t70 = zext<?>(v4159)
   t71 = zext<?>(v4183)
   t72 = (v4175 << 0x1a)
   t73 = (v4071 | v4191)
   t74 = (v4014 >> 0x33)
   t75 = (v4251 >> 0x34)
   t76 = concat(0x0, (((~(v4269) & ~(v4273)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4277)
   t78 = concat(0x0, ((v4298 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4302)
   t80 = zext<?>(v4310)
   t81 = zext<?>(v4389)
   t82 = zext<?>(v4398)
   t83 = (v4415 & v4198)
   t84 = (v4407 << 0x34)
   t85 = (v4417 | v4424)
   t86 = (v4460 - v4431)
   t87 = (v4476 + v4468)
   t88 = (v4515 ^ v4511)
   t89 = (v4517 * v4511)
   t90 = (v4528 >> 0x3c)
   t91 = (v4537 >> 0x20)
   t92 = (v4539 >> (zext<64>(extract<7:0>(v4530)) & 0x3f))
   t93 = (v4555 ^ v4553)
   t94 = (v4557 * v4553)
   t95 = (v4568 >> 0x3c)
   t96 = (v4577 >> 0x20)
   t97 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
   t98 = (v4546 ^ v4524)
   t99 = (v4593 * v4511)
  t100 = (v4586 ^ v4564)
  t101 = (v4604 * v4553)
  t102 = (v4611 ^ v4600)
  t103 = (v4622 + v4615)
  t104 = (v4634 ^ v4632)
  t105 = (v4636 * v4632)
  t106 = (v4647 >> 0x3c)
  t107 = (v4656 >> 0x20)
  t108 = (v4658 >> (zext<64>(extract<7:0>(v4649)) & 0x3f))
  t109 = (v4665 ^ v4643)
  t110 = (v4672 * v4632)
  t111 = (v4679 ^ v4600)
  t112 = (v4690 ^ v4683)
  t113 = (v4701 ^ v4699)
  t114 = (v4703 * v4699)
  t115 = (v4714 >> 0x3c)
  t116 = (v4723 >> 0x20)
  t117 = (v4725 >> (zext<64>(extract<7:0>(v4716)) & 0x3f))
  t118 = (v4732 ^ v4710)
  t119 = (v4739 * v4699)
  t120 = (v4746 ^ v4600)
  t121 = (v4757 ^ v4750)
  t122 = (v4759 | v4692)
  t123 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
  t124 = (v4784 ^ v4782)
  t125 = (v4786 * v4782)
  t126 = (v4797 >> 0x3c)
  t127 = (v4806 >> 0x20)
  t128 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
  t129 = (v4815 ^ v4793)
  t130 = (v4822 * v4782)
  t131 = (v4829 ^ v4600)
  t132 = concat(0x0, ((v4855 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v4859)
  t134 = (v4860 * v4624)
  t135 = (v4873 ^ v4871)
  t136 = (v4875 * v4871)
  t137 = (v4886 >> 0x3c)
  t138 = (v4895 >> 0x20)
  t139 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
  t140 = (v4904 ^ v4882)
  t141 = (v4911 * v4871)
  t142 = (v4918 ^ v3102)
  t143 = (v4940 - v4867)
  t144 = (v4950 + v4867)
  t145 = (v4962 - v4954)
  t146 = (v4972 + v4964)
  t147 = (v4986 ^ v4982)
  t148 = (v4988 * v4982)
  t149 = (v4999 >> 0x3c)
  t150 = (v5008 >> 0x20)
  t151 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
  t152 = (v4974 * v3335)
  t153 = (v5024 + v4954)
  t154 = (v5017 ^ v4995)
  t155 = (v5036 * v4982)
  t156 = (v5049 ^ v5047)
  t157 = (v5051 * v5047)
  t158 = (v5062 >> 0x3c)
  t159 = (v5071 >> 0x20)
  t160 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
  t161 = (v5080 ^ v5058)
  t162 = (v5087 * v5047)
  t163 = (v5043 ^ v5094)
  t164 = (v5107 ^ v5105)
  t165 = (v5109 * v5105)
  t166 = (v5120 >> 0x3c)
  t167 = (v5129 >> 0x20)
  t168 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
  t169 = (v5145 ^ v5098)
  t170 = (v5138 ^ v5116)
  t171 = (v5154 * v5105)
  t172 = (v5161 ^ v5094)
  t173 = (v5172 ^ v5165)
  t174 = (v5192 - v5028)
  t175 = (v5174 | v5147)
  t176 = concat(extract<63:8>(v5219), ((v5224 == 1) ? 0x1 : 0x0))
  t177 = concat(extract<63:8>(v5219), (((v5224 == 1) ? 0x1 : 0x0) & 0x1))
  t178 = (v5237 ^ v5235)
  t179 = (v5239 * v5235)
  t180 = (v5250 >> 0x3c)
  t181 = (v5259 >> 0x20)
  t182 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
  t183 = (v5268 ^ v5246)
  t184 = (v5275 * v5235)
  t185 = (v5282 ^ v5094)
  t186 = concat(0x0, ((v5301 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v5308)
  t188 = zext<?>(v5311)
  t189 = (v5321 ^ v5319)
  t190 = (v5323 * v5319)
  t191 = (v5334 >> 0x3c)
  t192 = (v5343 >> 0x20)
  t193 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
  t194 = (v5352 ^ v5330)
  t195 = (v5359 * v5319)
  t196 = (v5366 ^ v5094)
  t197 = (v5388 - v5028)
  t198 = (v5390 - v5215)
  t199 = (v5406 + v5398)
  t200 = (v5418 ^ v5416)
  t201 = (v5420 * v5416)
  t202 = (v5431 >> 0x3c)
  t203 = (v5440 >> 0x20)
  t204 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
  t205 = (v5449 ^ v5427)
  t206 = (v5465 ^ v5463)
  t207 = (v5467 * v5463)
  t208 = (v5478 >> 0x3c)
  t209 = (v5487 >> 0x20)
  t210 = (v5489 >> (zext<64>(extract<7:0>(v5480)) & 0x3f))
  t211 = (v5456 * v5416)
  t212 = (v5496 ^ v5474)
  t213 = (v5507 * v5463)
  t214 = (v5514 ^ v5503)
  t215 = (v5527 ^ v5525)
  t216 = (v5529 * v5525)
  t217 = (v5540 >> 0x3c)
  t218 = (v5549 >> 0x20)
  t219 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
  t220 = (v5565 ^ v5518)
  t221 = (v5558 ^ v5536)
  t222 = (v5574 * v5525)
  t223 = (v5581 ^ v5503)
  t224 = (v5592 ^ v5585)
  t225 = (v5408 * v5312)
  t226 = (v5215 + v5601)
  t227 = (v5616 + v5028)
  t228 = (v5626 - v5618)
  t229 = (v5594 | v5567)
  t230 = concat(extract<63:8>(v5653), ((v5658 == 1) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v5653), 0x0)
  t232 = (v5671 ^ v5669)
  t233 = (v5673 * v5669)
  t234 = (v5684 >> 0x3c)
  t235 = (v5693 >> 0x20)
  t236 = (v5695 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
  t237 = (v5702 ^ v5680)
  t238 = (v5709 * v5669)
  t239 = (v5716 ^ v5503)
  t240 = concat(0x0, ((v5735 == 1) ? 0x1 : 0x0))
  t241 = (v5754 ^ v5752)
  t242 = (v5756 * v5752)
  t243 = (v5767 >> 0x3c)
  t244 = (v5776 >> 0x20)
  t245 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
  t246 = (v5785 ^ v5763)
  t247 = (v5792 * v5752)
  t248 = (v5799 ^ v5503)
  t249 = (v5821 - v5028)
  t250 = (v5823 - v5215)
  t251 = (v5831 - v5601)
  t252 = (v5855 + v5847)
  t253 = (v5618 + v3353)
  t254 = (v5873 + v5896)
  t255 = (v5898 + v5906)
  t256 = (v5935 - v5937)
  t257 = (v5960 | v5962)
  t258 = (v5939 * v5964)
  t259 = (v5982 + v5937)
  t260 = -(v5986)
  t261 = (v6052 | v3224)
  t262 = (v6054 * v6072)
  t263 = (v6078 * v6074)
  t264 = (v6084 * v6074)
  t265 = (v6086 - v6072)
  t266 = (v6135 + v6117)
  t267 = (v6117 - v6151)
  t268 = (v6100 + v6166)
  t269 = (v6174 * v5947)
  t270 = zext<?>(v6190)
  t271 = zext<?>(v6193)
  t272 = zext<?>(v6201)
  t273 = zext<?>(v6210)
  t274 = zext<?>(v6215)
  t275 = zext<?>(v6223)
  t276 = zext<?>(v6232)
  t277 = zext<?>(v6241)
  t278 = zext<?>(v6250)
  t279 = (v6258 >> 0x1e)
  t280 = (v6267 >> 0x1d)
  t281 = zext<?>(v6276)
  t282 = concat(0x0, ((v6293 == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, (((~(v6310) & ~(v6314)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v6318)
  t285 = zext<?>(v6329)
  t286 = zext<?>(v6340)
  t287 = zext<?>(v6348)
  t288 = zext<?>(v6357)
  t289 = zext<?>(v6366)
  t290 = (v6358 << 0x1e)
  t291 = (v6251 | v6374)
  t292 = (v6388 >> 0x3c)
  t293 = concat(extract<63:8>(v6319), ((v6402 == 1) ? 0x1 : 0x0))
  t294 = concat(0x0, (((v6293 == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0)))
  t295 = concat(0x24bc7b, ((v6417 == 1) ? 0x1 : 0x0))
  t296 = concat(0x24bc7b, (((v6417 == 1) ? 0x1 : 0x0) | (((v6293 == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0))))
  t297 = zext<?>(v6432)
  t298 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
  t299 = concat(0x0, ((((~(v6310) & ~(v6314)) == 1) ? 0x1 : 0x0) & ((v6438 == 1) ? 0x1 : 0x0)))
  t300 = concat(extract<63:8>(v6367), (((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0))
  t301 = concat(extract<63:8>(v6367), ((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | ((((~(v6310) & ~(v6314)) == 1) ? 0x1 : 0x0) & ((v6438 == 1) ? 0x1 : 0x0))))
  t302 = concat(0x24bc7b, ((((v6417 == 1) ? 0x1 : 0x0) | (((v6293 == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6390)))
  t303 = concat(0x24bc7b, (((((v6417 == 1) ? 0x1 : 0x0) | (((v6293 == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6390)) - (((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | ((((~(v6310) & ~(v6314)) == 1) ? 0x1 : 0x0) & ((v6438 == 1) ? 0x1 : 0x0))) + zext<?>(v6500))))
  t304 = (v6510 & v6381)
  t305 = concat(0x24bc7b, ((((((v6417 == 1) ? 0x1 : 0x0) | (((v6293 == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6390)) - (((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | ((((~(v6310) & ~(v6314)) == 1) ? 0x1 : 0x0) & ((v6438 == 1) ? 0x1 : 0x0))) + zext<?>(v6500))) + 0x8))
  t306 = zext<?>(v6528)
  t307 = (v6529 << 0x3c)
  t308 = (v6512 | v6531)
  t309 = (v6166 - v6182)
  t310 = (v6553 * v6538)
  t311 = (v6538 + v6545)
  t312 = (v6555 + v6545)
  t313 = (v6080 + v3379)
  t314 = (v6575 + v6151)
  t315 = (v6583 + v6182)
  t316 = (v6670 * v6672)
  t317 = (v6689 * v6672)
  t318 = (v6702 * v6696)
  t319 = (v6704 + v6674)
  t320 = (v6696 * v6668)
  t321 = (v6700 * v6672)
  t322 = (v6125 + v6720)
  t323 = (v6724 + v6732)
  t324 = (v6734 + v6716)
  t325 = (v6708 + v6758)
  t326 = (v6716 - v6758)
  t327 = (v6744 + v6720)
  t328 = (v6786 + v6778)
  t329 = (v6796 * v6672)
  t330 = (v6802 * v6672)
  t331 = (v6788 + v6770)
  t332 = (v6798 + v6770)
  t333 = (v6804 + v6770)
  t334 = (v6808 * v6832)
  t335 = (v6762 + v6834)
  t336 = (v6816 - v6834)
  t337 = (v6824 - v6834)
  t338 = (v6652 - v6907)
  t339 = (v6917 + v6909)
  t340 = (v6931 + v4922)
  t341 = (v6947 + v5370)
  t342 = (v6939 * v6687)
  t343 = (v6929 - v6959)
  t344 = (v6949 + v6995)
  t345 = (v6995 + v5803)
  t346 = (v7003 * v6832)
  t347 = (v7011 - v7019)
  t348 = (v7031 + v7023)
  t349 = (v7061 * v6687)
  t350 = (v7055 - v7069)
  t351 = (v7092 + v7084)
  t352 = (v7084 - v7104)
  t353 = (v7127 + v7119)
  t354 = (v7129 * v6832)
  t355 = (v7119 - v7137)
  t356 = (v7160 + v7152)
  t357 = (v7195 + v7187)
  t358 = (v7221 * v3496)
  t359 = (v7379 * v7381)
  t360 = (v7395 - v7403)
  t361 = -(v7403)
  t362 = (v7415 * v7431)
  t363 = (v7407 + v7433)
  t364 = (v7423 - v7433)
  t365 = (v7214 | v7431)
  t366 = (v7476 | v6054)
  t367 = (v7490 - v7492)
  t368 = (v7483 * v7494)
  t369 = (v7502 + v7492)
  t370 = (v7698 * v7694)
  t371 = (v7704 * v7694)
  t372 = (v7700 + v7692)
  t373 = (v7718 * v7692)
  t374 = (v7720 + v7706)
  t375 = (v7724 * v6957)
  t376 = (v7710 + v7732)
  t377 = (v7706 - v7732)
  t378 = (v7752 * v7692)
  t379 = (v7758 * v7692)
  t380 = (v7754 + v7744)
  t381 = (v7760 + v7744)
  t382 = (v7736 + v7780)
  t383 = (v7764 - v7780)
  t384 = (v7772 - v7780)
  t385 = (v7792 * v7431)
  t386 = (v7784 + v7808)
  t387 = (v7800 - v7808)
  t388 = (v8037 * v3628)
  t389 = (v8039 + v8043)
  t390 = (v8045 + v3663)
  t391 = (v8061 - v8043)
  t392 = (v8063 * v5964)
  t393 = (v8075 * v8043)
  t394 = (v8077 + v3678)
  t395 = (v8053 + v8071)
  t396 = (v8081 - v8071)
  t397 = (v7019 + v6959)
  t398 = (v8136 + v8128)
  t399 = (v8180 + v7069)
  t400 = (v8188 + v7104)
  t401 = (v8196 + v7137)
  t402 = (v8230 + v8228)
  t403 = (v8232 + v5916)
  t404 = extract<63:56>(v2048)
  t405 = extract<55:48>(v2048)
  t406 = extract<47:40>(v2048)
  t407 = extract<39:32>(v2048)
  t408 = extract<31:24>(v2048)
  t409 = extract<23:16>(v2048)
  t410 = extract<15:8>(v2048)
  t411 = extract<63:56>(v2050)
  t412 = extract<55:48>(v2050)
  t413 = extract<47:40>(v2050)
  t414 = extract<39:32>(v2050)
  t415 = extract<31:24>(v2050)
  t416 = extract<23:16>(v2050)
  t417 = extract<15:8>(v2050)
  t418 = extract<63:56>(v2054)
  t419 = extract<55:48>(v2054)
  t420 = extract<47:40>(v2054)
  t421 = extract<39:32>(v2054)
  t422 = extract<31:24>(v2054)
  t423 = extract<23:16>(v2054)
  t424 = extract<15:8>(v2054)
  t425 = extract<63:56>(v2058)
  t426 = extract<55:48>(v2058)
  t427 = extract<47:40>(v2058)
  t428 = extract<39:32>(v2058)
  t429 = extract<31:24>(v2058)
  t430 = extract<23:16>(v2058)
  t431 = extract<15:8>(v2058)
  t432 = extract<63:56>(v2056)
  t433 = extract<55:48>(v2056)
  t434 = extract<47:40>(v2056)
  t435 = extract<39:32>(v2056)
  t436 = extract<31:24>(v2056)
  t437 = extract<23:16>(v2056)
  t438 = extract<15:8>(v2056)
  t439 = extract<63:56>(v2051)
  t440 = extract<55:48>(v2051)
  t441 = extract<47:40>(v2051)
  t442 = extract<39:32>(v2051)
  t443 = extract<31:24>(v2051)
  t444 = extract<23:16>(v2051)
  t445 = extract<15:8>(v2051)
  t446 = extract<63:56>(v2053)
  t447 = extract<55:48>(v2053)
  t448 = extract<47:40>(v2053)
  t449 = extract<39:32>(v2053)
  t450 = extract<31:24>(v2053)
  t451 = extract<23:16>(v2053)
  t452 = extract<15:8>(v2053)
  t453 = extract<63:56>(v2055)
  t454 = extract<55:48>(v2055)
  t455 = extract<47:40>(v2055)
  t456 = extract<39:32>(v2055)
  t457 = extract<31:24>(v2055)
  t458 = extract<23:16>(v2055)
  t459 = extract<15:8>(v2055)
  t460 = extract<63:56>(v2057)
  t461 = extract<55:48>(v2057)
  t462 = extract<47:40>(v2057)
  t463 = extract<39:32>(v2057)
  t464 = extract<31:24>(v2057)
  t465 = extract<23:16>(v2057)
  t466 = extract<15:8>(v2057)
  t467 = extract<63:56>(v2403)
  t468 = extract<55:48>(v2403)
  t469 = extract<47:40>(v2403)
  t470 = extract<39:32>(v2403)
  t471 = extract<31:24>(v2403)
  t472 = extract<23:16>(v2403)
  t473 = extract<15:8>(v2403)
  t474 = extract<63:56>(v2059)
  t475 = extract<55:48>(v2059)
  t476 = extract<47:40>(v2059)
  t477 = extract<39:32>(v2059)
  t478 = extract<31:24>(v2059)
  t479 = extract<23:16>(v2059)
  t480 = extract<15:8>(v2059)
  t481 = extract<63:56>(v2049)
  t482 = extract<55:48>(v2049)
  t483 = extract<47:40>(v2049)
  t484 = extract<39:32>(v2049)
  t485 = extract<31:24>(v2049)
  t486 = extract<23:16>(v2049)
  t487 = extract<15:8>(v2049)
  t488 = extract<63:56>(v2805)
  t489 = extract<55:48>(v2805)
  t490 = extract<47:40>(v2805)
  t491 = extract<39:32>(v2805)
  t492 = extract<31:24>(v2805)
  t493 = extract<23:16>(v2805)
  t494 = extract<15:8>(v2805)
  t495 = extract<63:56>(v2818)
  t496 = extract<55:48>(v2818)
  t497 = extract<47:40>(v2818)
  t498 = extract<39:32>(v2818)
  t499 = extract<31:24>(v2818)
  t500 = extract<23:16>(v2818)
  t501 = extract<15:8>(v2818)
  t502 = (v2844 - 0x1c)
  t503 = (extract<31:0>(v2835) + zext<?>(v2853))
  t504 = extract<63:56>(v2981)
  t505 = extract<55:48>(v2981)
  t506 = extract<47:40>(v2981)
  t507 = extract<39:32>(v2981)
  t508 = extract<31:24>(v2981)
  t509 = extract<23:16>(v2981)
  t510 = extract<15:8>(v2981)
  t511 = extract<63:56>(v3057)
  t512 = extract<55:48>(v3057)
  t513 = extract<47:40>(v3057)
  t514 = extract<39:32>(v3057)
  t515 = extract<31:24>(v3057)
  t516 = extract<23:16>(v3057)
  t517 = extract<15:8>(v3057)
  t518 = extract<63:56>(v3102)
  t519 = extract<55:48>(v3102)
  t520 = extract<47:40>(v3102)
  t521 = extract<39:32>(v3102)
  t522 = extract<31:24>(v3102)
  t523 = extract<23:16>(v3102)
  t524 = extract<15:8>(v3102)
  t525 = (v3309 - v3316)
  t526 = (0x1 & ((v3247 == 1) ? 0x1 : 0x0))
  t527 = zext<?>(v3330)
  t528 = (extract<31:0>(v3328) & v3331)
  t529 = extract<63:56>(v3335)
  t530 = extract<55:48>(v3335)
  t531 = extract<47:40>(v3335)
  t532 = extract<39:32>(v3335)
  t533 = extract<31:24>(v3334)
  t534 = extract<23:16>(v3334)
  t535 = extract<15:8>(v3334)
  t536 = extract<63:56>(v3366)
  t537 = extract<55:48>(v3366)
  t538 = extract<47:40>(v3366)
  t539 = extract<39:32>(v3366)
  t540 = extract<31:24>(v3366)
  t541 = extract<23:16>(v3366)
  t542 = extract<15:8>(v3366)
  t543 = extract<63:56>(v3379)
  t544 = extract<55:48>(v3379)
  t545 = extract<47:40>(v3379)
  t546 = extract<39:32>(v3379)
  t547 = extract<31:24>(v3379)
  t548 = extract<23:16>(v3379)
  t549 = extract<15:8>(v3379)
  t550 = extract<63:56>(v3392)
  t551 = extract<55:48>(v3392)
  t552 = extract<47:40>(v3392)
  t553 = extract<39:32>(v3392)
  t554 = extract<31:24>(v3392)
  t555 = extract<23:16>(v3392)
  t556 = extract<15:8>(v3392)
  t557 = extract<63:56>(v3444)
  t558 = extract<55:48>(v3444)
  t559 = extract<47:40>(v3444)
  t560 = extract<39:32>(v3444)
  t561 = extract<31:24>(v3444)
  t562 = extract<23:16>(v3444)
  t563 = extract<15:8>(v3444)
  t564 = extract<63:56>(v3457)
  t565 = extract<55:48>(v3457)
  t566 = extract<47:40>(v3457)
  t567 = extract<39:32>(v3457)
  t568 = extract<31:24>(v3457)
  t569 = extract<23:16>(v3457)
  t570 = extract<15:8>(v3457)
  t571 = extract<63:56>(v3496)
  t572 = extract<55:48>(v3496)
  t573 = extract<47:40>(v3496)
  t574 = extract<39:32>(v3496)
  t575 = extract<31:24>(v3496)
  t576 = extract<23:16>(v3496)
  t577 = extract<15:8>(v3496)
  t578 = extract<63:56>(v3509)
  t579 = extract<55:48>(v3509)
  t580 = extract<47:40>(v3509)
  t581 = extract<39:32>(v3509)
  t582 = extract<31:24>(v3509)
  t583 = extract<23:16>(v3509)
  t584 = extract<15:8>(v3509)
  t585 = (extract<31:0>(v3379) * 0xe7a32175)
  t586 = (v3554 & 0x7ffff)
  t587 = extract<63:56>(v3522)
  t588 = extract<55:48>(v3522)
  t589 = extract<47:40>(v3522)
  t590 = extract<39:32>(v3522)
  t591 = extract<31:24>(v3522)
  t592 = extract<23:16>(v3522)
  t593 = extract<15:8>(v3522)
  t594 = extract<63:56>(v3628)
  t595 = extract<55:48>(v3628)
  t596 = extract<47:40>(v3628)
  t597 = extract<39:32>(v3628)
  t598 = extract<31:24>(v3628)
  t599 = extract<23:16>(v3628)
  t600 = extract<15:8>(v3628)
  t601 = extract<63:56>(v3663)
  t602 = extract<55:48>(v3663)
  t603 = extract<47:40>(v3663)
  t604 = extract<39:32>(v3663)
  t605 = extract<31:24>(v3663)
  t606 = extract<23:16>(v3663)
  t607 = extract<15:8>(v3663)
  t608 = extract<63:56>(v3678)
  t609 = extract<55:48>(v3678)
  t610 = extract<47:40>(v3678)
  t611 = extract<39:32>(v3678)
  t612 = extract<31:24>(v3678)
  t613 = extract<23:16>(v3678)
  t614 = extract<15:8>(v3678)
  t615 = extract<63:56>(v3697)
  t616 = extract<55:48>(v3697)
  t617 = extract<47:40>(v3697)
  t618 = extract<39:32>(v3697)
  t619 = extract<31:24>(v3697)
  t620 = extract<23:16>(v3697)
  t621 = extract<15:8>(v3697)
  t622 = (v3554 >> 0x13)
  t623 = extract<31:0>(v3762)
  t624 = (v3770 << 0x13)
  t625 = (v3779 | v3607)
  t626 = extract<31:24>(v3787)
  t627 = extract<23:16>(v3787)
  t628 = extract<15:8>(v3787)
  t629 = extract<7:0>(v3787)
  t630 = extract<31:0>(v3994)
  t631 = (v4011 & 0x3ffffff)
  t632 = extract<31:0>(v4080)
  t633 = -(v4062)
  t634 = (v4105 + extract<31:0>(v4129))
  t635 = (v4148 & 0x3ffffff)
  t636 = (0x3ffffff & v4148)
  t637 = -(v4159)
  t638 = (extract<31:0>(v4080) + extract<31:0>(v4129))
  t639 = (v4277 & 0x3ffffff)
  t640 = (extract<31:0>(v4300) & extract<31:0>(v4129))
  t641 = (v4302 | extract<31:0>(v4275))
  t642 = extract<31:0>(v4253)
  t643 = (v4389 + v4310)
  t644 = extract<63:56>(v4431)
  t645 = extract<55:48>(v4431)
  t646 = extract<47:40>(v4431)
  t647 = extract<39:32>(v4431)
  t648 = extract<31:24>(v4431)
  t649 = extract<23:16>(v4431)
  t650 = extract<15:8>(v4431)
  t651 = extract<63:56>(v4490)
  t652 = extract<55:48>(v4490)
  t653 = extract<47:40>(v4490)
  t654 = extract<39:32>(v4490)
  t655 = extract<31:24>(v4490)
  t656 = extract<23:16>(v4490)
  t657 = extract<15:8>(v4490)
  t658 = (v4833 - v4840)
  t659 = (extract<31:0>(v4857) & extract<31:0>(v4780))
  t660 = extract<63:56>(v4922)
  t661 = extract<55:48>(v4922)
  t662 = extract<47:40>(v4922)
  t663 = extract<39:32>(v4922)
  t664 = extract<31:24>(v4922)
  t665 = extract<23:16>(v4922)
  t666 = extract<15:8>(v4922)
  t667 = (v5286 - v5293)
  t668 = (((v5224 == 1) ? 0x1 : 0x0) & 0x1)
  t669 = zext<?>(v5307)
  t670 = (extract<31:0>(v5305) & v5308)
  t671 = extract<63:56>(v5370)
  t672 = extract<55:48>(v5370)
  t673 = extract<47:40>(v5370)
  t674 = extract<39:32>(v5370)
  t675 = extract<31:24>(v5370)
  t676 = extract<23:16>(v5370)
  t677 = extract<15:8>(v5370)
  t678 = (v5720 - v5727)
  t679 = extract<63:56>(v5803)
  t680 = extract<55:48>(v5803)
  t681 = extract<47:40>(v5803)
  t682 = extract<39:32>(v5803)
  t683 = extract<31:24>(v5803)
  t684 = extract<23:16>(v5803)
  t685 = extract<15:8>(v5803)
  t686 = extract<63:56>(v5916)
  t687 = extract<55:48>(v5916)
  t688 = extract<47:40>(v5916)
  t689 = extract<39:32>(v5916)
  t690 = extract<31:24>(v5916)
  t691 = extract<23:16>(v5916)
  t692 = extract<15:8>(v5916)
  t693 = extract<63:56>(v5312)
  t694 = extract<55:48>(v5312)
  t695 = extract<47:40>(v5312)
  t696 = extract<39:32>(v5312)
  t697 = extract<31:24>(v5311)
  t698 = extract<23:16>(v5311)
  t699 = extract<15:8>(v5311)
  t700 = extract<63:56>(v5964)
  t701 = extract<55:48>(v5964)
  t702 = extract<47:40>(v5964)
  t703 = extract<39:32>(v5964)
  t704 = extract<31:24>(v5964)
  t705 = extract<23:16>(v5964)
  t706 = extract<15:8>(v5964)
  t707 = extract<63:56>(v6054)
  t708 = extract<55:48>(v6054)
  t709 = extract<47:40>(v6054)
  t710 = extract<39:32>(v6054)
  t711 = extract<31:24>(v6054)
  t712 = extract<23:16>(v6054)
  t713 = extract<15:8>(v6054)
  t714 = extract<63:56>(v6151)
  t715 = extract<55:48>(v6151)
  t716 = extract<47:40>(v6151)
  t717 = extract<39:32>(v6151)
  t718 = extract<31:24>(v6151)
  t719 = extract<23:16>(v6151)
  t720 = extract<15:8>(v6151)
  t721 = extract<31:0>(v6188)
  t722 = (v6190 & 0x1a394caa)
  t723 = (v6193 + v6193)
  t724 = extract<31:0>((v4513 + v6186))
  t725 = (v6210 & 0x3fffffff)
  t726 = -(v6201)
  t727 = (extract<31:0>(v4513) + v6223)
  t728 = (v6232 + 0x1a394caa)
  t729 = (v6241 & 0x3fffffff)
  t730 = (extract<31:0>(v6269) & 0x978f65e)
  t731 = (v6215 - 0x1a394caa)
  t732 = (v6250 - v6215)
  t733 = (extract<31:0>(v6260) + extract<31:0>(v6299))
  t734 = (0x24bc7b2f + v6318)
  t735 = (v6329 & 0x3fffffff)
  t736 = (v6329 - v6276)
  t737 = (v6348 - extract<31:0>(v6316))
  t738 = (0x3fffffff & v6357)
  t739 = (v6318 & 0x3fffffff)
  t740 = (v6340 - 0x24bc7b2f)
  t741 = (v6276 | extract<31:0>(v6316))
  t742 = (v6366 - v6340)
  t743 = extract<63:56>(v6459)
  t744 = extract<55:48>(v6459)
  t745 = extract<47:40>(v6459)
  t746 = extract<39:32>(v6459)
  t747 = extract<31:24>(v6459)
  t748 = extract<23:16>(v6459)
  t749 = extract<15:8>(v6459)
  t750 = extract<63:56>(v6044)
  t751 = extract<55:48>(v6044)
  t752 = extract<47:40>(v6044)
  t753 = extract<39:32>(v6044)
  t754 = extract<31:24>(v6044)
  t755 = extract<23:16>(v6044)
  t756 = extract<15:8>(v6044)
  t757 = ((((((v6417 == 1) ? 0x1 : 0x0) | (((v6293 == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6390)) - (((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | ((((~(v6310) & ~(v6314)) == 1) ? 0x1 : 0x0) & ((v6438 == 1) ? 0x1 : 0x0))) + zext<?>(v6500))) + 0x8)
  t758 = zext<?>(v6527)
  t759 = extract<63:56>(v6627)
  t760 = extract<55:48>(v6627)
  t761 = extract<47:40>(v6627)
  t762 = extract<39:32>(v6627)
  t763 = extract<31:24>(v6627)
  t764 = extract<23:16>(v6627)
  t765 = extract<15:8>(v6627)
  t766 = extract<63:56>(v6888)
  t767 = extract<55:48>(v6888)
  t768 = extract<47:40>(v6888)
  t769 = extract<39:32>(v6888)
  t770 = extract<31:24>(v6888)
  t771 = extract<23:16>(v6888)
  t772 = extract<15:8>(v6888)
  t773 = extract<63:56>(v6959)
  t774 = extract<55:48>(v6959)
  t775 = extract<47:40>(v6959)
  t776 = extract<39:32>(v6959)
  t777 = extract<31:24>(v6959)
  t778 = extract<23:16>(v6959)
  t779 = extract<15:8>(v6959)
  t780 = extract<63:56>(v7069)
  t781 = extract<55:48>(v7069)
  t782 = extract<47:40>(v7069)
  t783 = extract<39:32>(v7069)
  t784 = extract<31:24>(v7069)
  t785 = extract<23:16>(v7069)
  t786 = extract<15:8>(v7069)
  t787 = extract<63:56>(v7104)
  t788 = extract<55:48>(v7104)
  t789 = extract<47:40>(v7104)
  t790 = extract<39:32>(v7104)
  t791 = extract<31:24>(v7104)
  t792 = extract<23:16>(v7104)
  t793 = extract<15:8>(v7104)
  t794 = extract<63:56>(v7137)
  t795 = extract<55:48>(v7137)
  t796 = extract<47:40>(v7137)
  t797 = extract<39:32>(v7137)
  t798 = extract<31:24>(v7137)
  t799 = extract<23:16>(v7137)
  t800 = extract<15:8>(v7137)
  t801 = extract<63:56>(v7272)
  t802 = extract<55:48>(v7272)
  t803 = extract<47:40>(v7272)
  t804 = extract<39:32>(v7272)
  t805 = extract<31:24>(v7272)
  t806 = extract<23:16>(v7272)
  t807 = extract<15:8>(v7272)
  t808 = extract<63:56>(v7457)
  t809 = extract<55:48>(v7457)
  t810 = extract<47:40>(v7457)
  t811 = extract<39:32>(v7457)
  t812 = extract<31:24>(v7457)
  t813 = extract<23:16>(v7457)
  t814 = extract<15:8>(v7457)
  t815 = extract<63:56>(v7506)
  t816 = extract<55:48>(v7506)
  t817 = extract<47:40>(v7506)
  t818 = extract<39:32>(v7506)
  t819 = extract<31:24>(v7506)
  t820 = extract<23:16>(v7506)
  t821 = extract<15:8>(v7506)
  t822 = extract<63:56>(v7832)
  t823 = extract<55:48>(v7832)
  t824 = extract<47:40>(v7832)
  t825 = extract<39:32>(v7832)
  t826 = extract<31:24>(v7832)
  t827 = extract<23:16>(v7832)
  t828 = extract<15:8>(v7832)
  t829 = extract<63:56>(v8018)
  t830 = extract<55:48>(v8018)
  t831 = extract<47:40>(v8018)
  t832 = extract<39:32>(v8018)
  t833 = extract<31:24>(v8018)
  t834 = extract<23:16>(v8018)
  t835 = extract<15:8>(v8018)
  t836 = extract<63:56>(v8109)
  t837 = extract<55:48>(v8109)
  t838 = extract<47:40>(v8109)
  t839 = extract<39:32>(v8109)
  t840 = extract<31:24>(v8109)
  t841 = extract<23:16>(v8109)
  t842 = extract<15:8>(v8109)
  t843 = extract<63:56>(v8146)
  t844 = extract<55:48>(v8146)
  t845 = extract<47:40>(v8146)
  t846 = extract<39:32>(v8146)
  t847 = extract<31:24>(v8146)
  t848 = extract<23:16>(v8146)
  t849 = extract<15:8>(v8146)
  t850 = extract<7:0>(v8308)
  t851 = (0x2 * extract<7:0>(v8308))
  t852 = (0x3 * extract<7:0>(v8308))
  t853 = (0x4 * extract<7:0>(v8308))
  t854 = (0x5 * extract<7:0>(v8308))
  t855 = (0x6 * extract<7:0>(v8308))
  t856 = (0x7 * extract<7:0>(v8308))
  t857 = (0x8 * extract<7:0>(v8308))
  t858 = (0x9 * extract<7:0>(v8308))
  t859 = (0xa * extract<7:0>(v8308))
  t860 = (0xb * extract<7:0>(v8308))
  t861 = (0xc * extract<7:0>(v8308))
  t862 = (0xd * extract<7:0>(v8308))
  t863 = (0xe * extract<7:0>(v8308))
  t864 = (0xf * extract<7:0>(v8308))
  t865 = (0x10 * extract<7:0>(v8308))
  t866 = (0x11 * extract<7:0>(v8308))
  t867 = (0x12 * extract<7:0>(v8308))
  t868 = (0x13 * extract<7:0>(v8308))
  t869 = (0x14 * extract<7:0>(v8308))
  t870 = (0x15 * extract<7:0>(v8308))
  t871 = (0x16 * extract<7:0>(v8308))
  t872 = (0x17 * extract<7:0>(v8308))
  t873 = (0x18 * extract<7:0>(v8308))
  t874 = (0x19 * extract<7:0>(v8308))
  t875 = (0x1a * extract<7:0>(v8308))
  t876 = (0x1b * extract<7:0>(v8308))
  t877 = (0x1c * extract<7:0>(v8308))
  t878 = (0x1d * extract<7:0>(v8308))
  t879 = (0x1e * extract<7:0>(v8308))
  t880 = (0x1f * extract<7:0>(v8308))
  t881 = (0x20 * extract<7:0>(v8308))
  t882 = (0x21 * extract<7:0>(v8308))
  t883 = (0x22 * extract<7:0>(v8308))
  t884 = (0x23 * extract<7:0>(v8308))
  t885 = (0x24 * extract<7:0>(v8308))
  t886 = (0x25 * extract<7:0>(v8308))
  t887 = (0x26 * extract<7:0>(v8308))
  t888 = (0x27 * extract<7:0>(v8308))
  t889 = (0x28 * extract<7:0>(v8308))
  t890 = (0x29 * extract<7:0>(v8308))
  t891 = (0x2a * extract<7:0>(v8308))
  t892 = (0x2b * extract<7:0>(v8308))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a95b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417de25b: mov rbp, rsp
    rbp = v2783;

    // 0x1417de265: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x1417de274: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1417de283: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x1417de28b: lea rax, [r11 + 0x1c]
    rax = t1;

    // 0x1417de28f: shr r11, 0x23
    r11 = t2;

    // 0x1417de29d: and rcx, rax
    rcx = t3;

    // 0x1417de2a4: adc r11d, 0
    r11 = t4;

    // 0x1417de2a8: shl r11, 0x23
    r11 = t5;

    // 0x1417de2ac: or r11, rcx
    r11 = t6;

    // 0x1417de2c1: mov rdx, rcx
    rdx = v2899;

    // 0x1417de2e7: mov r13, rdi
    r13 = v2831;

    // 0x1417de300: sub rdi, r11
    rdi = t7;

    // 0x1417de303: imul rdi, rcx
    rdi = v2973;

    // 0x1417de315: mov rbx, r12
    rbx = v2673;

    // 0x1417de31b: imul rcx, rsi
    rcx = t8;

    // 0x1417de329: mov rsi, rcx
    rsi = v3007;

    // 0x1417de32c: mov r10, rcx
    r10 = v3007;

    // 0x1417de32f: xor rsi, rdx
    rsi = t9;

    // 0x1417de332: imul rsi, rdx
    rsi = t10;

    // 0x1417de336: mov rcx, rsi
    rcx = v3024;

    // 0x1417de339: shr rcx, 0x3c
    rcx = t11;

    // 0x1417de33d: mov rdi, rsi
    rdi = v3024;

    // 0x1417de340: shr rdi, 0x20
    rdi = t12;

    // 0x1417de344: shr rdi, cl
    rdi = t13;

    // 0x1417de351: mov r9, r10
    r9 = v3015;

    // 0x1417de354: mov r14, r10
    r14 = v3015;

    // 0x1417de357: xor r9, r8
    r9 = t14;

    // 0x1417de35a: imul r9, r8
    r9 = t15;

    // 0x1417de35e: mov rcx, r9
    rcx = v3066;

    // 0x1417de361: shr rcx, 0x3c
    rcx = t16;

    // 0x1417de365: mov r10, r9
    r10 = v3066;

    // 0x1417de368: shr r10, 0x20
    r10 = t17;

    // 0x1417de36c: shr r10, cl
    r10 = t18;

    // 0x1417de36f: xor rdi, rsi
    rdi = t19;

    // 0x1417de372: imul rdi, rdx
    rdi = t20;

    // 0x1417de376: xor r10, r9
    r10 = t21;

    // 0x1417de379: imul r10, r8
    r10 = t22;

    // 0x1417de37d: xor r10, rdi
    r10 = t23;

    // 0x1417de38a: xor rdx, r10
    rdx = t24;

    // 0x1417de39b: mov r8, r14
    r8 = v3057;

    // 0x1417de39e: xor r8, rsi
    r8 = t25;

    // 0x1417de3a1: imul r8, rsi
    r8 = t26;

    // 0x1417de3a5: mov rcx, r8
    rcx = v3155;

    // 0x1417de3a8: shr rcx, 0x3c
    rcx = t27;

    // 0x1417de3ac: mov r9, r8
    r9 = v3155;

    // 0x1417de3af: shr r9, 0x20
    r9 = t28;

    // 0x1417de3b3: shr r9, cl
    r9 = t29;

    // 0x1417de3b6: xor r9, r8
    r9 = t30;

    // 0x1417de3b9: imul r9, rsi
    r9 = t31;

    // 0x1417de3c1: xor r9, rdi
    r9 = t32;

    // 0x1417de3ce: xor rcx, r9
    rcx = t33;

    // 0x1417de3da: or rcx, rdx
    rcx = t34;

    // 0x1417de3dd: sete dl
    rdx = t35;

    // 0x1417de3ea: mov r8, r14
    r8 = v3057;

    // 0x1417de3ed: xor r8, rsi
    r8 = t36;

    // 0x1417de3f0: imul r8, rsi
    r8 = t37;

    // 0x1417de3f4: mov rcx, r8
    rcx = v3262;

    // 0x1417de3f7: shr rcx, 0x3c
    rcx = t38;

    // 0x1417de3fb: mov r9, r8
    r9 = v3262;

    // 0x1417de3fe: shr r9, 0x20
    r9 = t39;

    // 0x1417de402: shr r9, cl
    r9 = t40;

    // 0x1417de405: xor r9, r8
    r9 = t41;

    // 0x1417de408: imul r9, rsi
    r9 = t42;

    // 0x1417de40c: and al, dl
    rax = t43;

    // 0x1417de40e: xor r9, rdi
    r9 = t44;

    // 0x1417de424: sete r12b
    r12 = t45;

    // 0x1417de428: movzx eax, al
    rax = t46;

    // 0x1417de42b: and r12d, eax
    r12 = t47;

    // 0x1417de432: mov rax, qword ptr [rbx]
    rax = v2710;

    // 0x1417de439: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x1417de441: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x1417de449: mov rax, qword ptr [rbx + 0x50]
    rax = v2054;

    // 0x1417de451: mov r13, qword ptr [rbx + 0xa8]
    r13 = v2315;

    // 0x1417de45c: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x1417de46a: mov rax, qword ptr [rbx + 0xf0]
    rax = v2406;

    // 0x1417de478: mov rax, qword ptr [rbx + 0xf8]
    rax = v2053;

    // 0x1417de483: mov rax, qword ptr [rbx + 0x100]
    rax = v2055;

    // 0x1417de4ad: mov rax, qword ptr [rbx + 0x150]
    rax = v2403;

    // 0x1417de4bb: mov rax, qword ptr [rbx + 0x158]
    rax = v2059;

    // 0x1417de4c6: mov r9, qword ptr [rbx + 0x170]
    r9 = v2049;

    // 0x1417de4cd: mov rax, qword ptr [rbx + 0x198]
    rax = v2729;

    // 0x1417de4e6: mov rax, qword ptr [rbp - 0x20]
    rax = v2981;

    // 0x1417de4ee: imul r15d, ecx, 0xe7a32175
    r15 = t48;

    // 0x1417de4fa: lea ecx, [rsi + r15]
    rcx = t48;

    // 0x1417de4fe: mov edi, ecx
    rdi = t48;

    // 0x1417de500: sub ecx, edx
    rcx = t48;

    // 0x1417de502: sub ecx, edx
    rcx = t48;

    // 0x1417de50f: and edi, r8d
    rdi = t49;

    // 0x1417de512: and ecx, r8d
    rcx = t50;

    // 0x1417de515: mov r14, qword ptr [rbp - 0x50]
    r14 = v3224;

    // 0x1417de520: imul r14, r9
    r14 = v3522;

    // 0x1417de535: imul rax, r9
    rax = t51;

    // 0x1417de543: imul r8, r14
    r8 = t52;

    // 0x1417de547: add rax, r8
    rax = t53;

    // 0x1417de54a: imul rax, r12
    rax = t54;

    // 0x1417de555: sub r8, rax
    r8 = t55;

    // 0x1417de55f: add r10, r8
    r10 = t56;

    // 0x1417de56c: shr r15d, 0x13
    r15 = t57;

    // 0x1417de57b: adc r15w, si
    r15 = t58;

    // 0x1417de57f: sub r15d, edx
    r15 = t59;

    // 0x1417de582: shl r15d, 0x13
    r15 = t60;

    // 0x1417de586: or r15d, ecx
    r15 = t61;

    // 0x1417de59d: mov rsi, qword ptr [rbp - 8]
    rsi = v2831;

    // 0x1417de5b4: imul rdx, qword ptr [rbp - 0x28]
    rdx = v3826;

    // 0x1417de5f4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3431;

    // 0x1417de5fb: mov rcx, rdi
    rcx = v3911;

    // 0x1417de60c: mov rax, rcx
    rax = v3915;

    // 0x1417de612: mov rsi, rax
    rsi = v3926;

    // 0x1417de61c: add r8, rdx
    r8 = v3927;

    // 0x1417de63d: mov rcx, rax
    rcx = v3960;

    // 0x1417de640: add rcx, rsi
    rcx = v3931;

    // 0x1417de646: mov rax, qword ptr [rbp - 0x20]
    rax = v2981;

    // 0x1417de650: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2818;

    // 0x1417de65c: lea r10d, [rcx + r13]
    r10 = t62;

    // 0x1417de660: mov r8, r13
    r8 = v3994;

    // 0x1417de663: mov ebx, r10d
    rbx = t62;

    // 0x1417de666: sub r10d, eax
    r10 = t62;

    // 0x1417de669: mov rax, r13
    rax = v3994;

    // 0x1417de66c: shr rax, 0x19
    rax = t63;

    // 0x1417de670: mov rsi, rcx
    rsi = v3967;

    // 0x1417de684: and ebx, edi
    rbx = t64;

    // 0x1417de686: and r10d, edi
    r10 = t65;

    // 0x1417de689: mov r15, r13
    r15 = v3994;

    // 0x1417de68c: shr r15, 0x1a
    r15 = t66;

    // 0x1417de690: mov rax, rcx
    rax = v3967;

    // 0x1417de69d: add eax, r15d
    rax = t67;

    // 0x1417de6a6: seta r13b
    r13 = t68;

    // 0x1417de6b4: add eax, r13d
    rax = t69;

    // 0x1417de6b7: mov ebx, eax
    rbx = t69;

    // 0x1417de6b9: and ebx, edi
    rbx = t70;

    // 0x1417de6bb: sub eax, esi
    rax = t69;

    // 0x1417de6bd: sub eax, r11d
    rax = t69;

    // 0x1417de6c0: and edi, eax
    rdi = t71;

    // 0x1417de6c2: shl rax, 0x1a
    rax = t72;

    // 0x1417de6c6: or r10, rax
    r10 = t73;

    // 0x1417de6c9: mov rax, rcx
    rax = v3967;

    // 0x1417de6d5: mov rax, r8
    rax = v4014;

    // 0x1417de6d8: shr r8, 0x33
    r8 = t74;

    // 0x1417de6e3: mov rcx, rax
    rcx = v4228;

    // 0x1417de6e6: shr rcx, 0x34
    rcx = t75;

    // 0x1417de6ef: seta al
    rax = t76;

    // 0x1417de6f2: add r15d, r13d
    r15 = t77;

    // 0x1417de6ff: sete r9b
    r9 = t78;

    // 0x1417de703: and r9d, r13d
    r9 = t79;

    // 0x1417de706: or r9d, eax
    r9 = t80;

    // 0x1417de729: add edx, ecx
    rdx = t81;

    // 0x1417de72b: add edx, r9d
    rdx = t82;

    // 0x1417de72e: sub edx, edi
    rdx = t82;

    // 0x1417de73a: and rsi, r10
    rsi = t83;

    // 0x1417de73d: shl rdx, 0x34
    rdx = t84;

    // 0x1417de741: or rsi, rdx
    rsi = t85;

    // 0x1417de755: mov r11, qword ptr [rbp - 8]
    r11 = v2831;

    // 0x1417de763: sub rax, rsi
    rax = t86;

    // 0x1417de770: add rcx, rax
    rcx = t87;

    // 0x1417de777: add rcx, rsi
    rcx = v4431;

    // 0x1417de77a: mov rax, qword ptr [rbp - 0x58]
    rax = v3838;

    // 0x1417de78c: mov r14, qword ptr [rbp - 0x88]
    r14 = v3496;

    // 0x1417de793: mov rsi, r14
    rsi = v4513;

    // 0x1417de796: xor rsi, rdx
    rsi = t88;

    // 0x1417de799: imul rsi, rdx
    rsi = t89;

    // 0x1417de79d: mov rcx, rsi
    rcx = v4524;

    // 0x1417de7a0: shr rcx, 0x3c
    rcx = t90;

    // 0x1417de7a4: mov rax, rsi
    rax = v4524;

    // 0x1417de7a7: shr rax, 0x20
    rax = t91;

    // 0x1417de7ab: shr rax, cl
    rax = t92;

    // 0x1417de7b8: mov r8, r14
    r8 = v4513;

    // 0x1417de7bb: xor r8, rdi
    r8 = t93;

    // 0x1417de7be: imul r8, rdi
    r8 = t94;

    // 0x1417de7c2: mov rcx, r8
    rcx = v4564;

    // 0x1417de7c5: shr rcx, 0x3c
    rcx = t95;

    // 0x1417de7c9: mov r9, r8
    r9 = v4564;

    // 0x1417de7cc: shr r9, 0x20
    r9 = t96;

    // 0x1417de7d0: shr r9, cl
    r9 = t97;

    // 0x1417de7d3: xor rax, rsi
    rax = t98;

    // 0x1417de7d6: imul rax, rdx
    rax = t99;

    // 0x1417de7da: xor r9, r8
    r9 = t100;

    // 0x1417de7dd: imul r9, rdi
    r9 = t101;

    // 0x1417de7e1: xor r9, rax
    r9 = t102;

    // 0x1417de7ee: add rdx, r9
    rdx = t103;

    // 0x1417de7fb: mov rdi, r14
    rdi = v4513;

    // 0x1417de7fe: xor rdi, rsi
    rdi = t104;

    // 0x1417de801: imul rdi, rsi
    rdi = t105;

    // 0x1417de805: mov rcx, rdi
    rcx = v4643;

    // 0x1417de808: shr rcx, 0x3c
    rcx = t106;

    // 0x1417de80c: mov r8, rdi
    r8 = v4643;

    // 0x1417de80f: shr r8, 0x20
    r8 = t107;

    // 0x1417de813: shr r8, cl
    r8 = t108;

    // 0x1417de816: xor r8, rdi
    r8 = t109;

    // 0x1417de819: imul r8, rsi
    r8 = t110;

    // 0x1417de81d: xor r8, rax
    r8 = t111;

    // 0x1417de82a: xor rdi, r8
    rdi = t112;

    // 0x1417de837: mov r8, r14
    r8 = v4513;

    // 0x1417de83a: xor r8, rsi
    r8 = t113;

    // 0x1417de83d: imul r8, rsi
    r8 = t114;

    // 0x1417de841: mov rcx, r8
    rcx = v4710;

    // 0x1417de844: shr rcx, 0x3c
    rcx = t115;

    // 0x1417de848: mov r9, r8
    r9 = v4710;

    // 0x1417de84b: shr r9, 0x20
    r9 = t116;

    // 0x1417de84f: shr r9, cl
    r9 = t117;

    // 0x1417de852: xor r9, r8
    r9 = t118;

    // 0x1417de855: imul r9, rsi
    r9 = t119;

    // 0x1417de859: xor r9, rax
    r9 = t120;

    // 0x1417de866: xor rcx, r9
    rcx = t121;

    // 0x1417de86b: or rcx, rdi
    rcx = t122;

    // 0x1417de86e: sete sil
    rsi = t123;

    // 0x1417de87c: mov r8, r14
    r8 = v4513;

    // 0x1417de87f: xor r8, rdi
    r8 = t124;

    // 0x1417de882: imul r8, rdi
    r8 = t125;

    // 0x1417de886: mov rcx, r8
    rcx = v4793;

    // 0x1417de889: shr rcx, 0x3c
    rcx = t126;

    // 0x1417de88d: mov r9, r8
    r9 = v4793;

    // 0x1417de890: shr r9, 0x20
    r9 = t127;

    // 0x1417de894: shr r9, cl
    r9 = t128;

    // 0x1417de897: xor r9, r8
    r9 = t129;

    // 0x1417de89a: imul r9, rdi
    r9 = t130;

    // 0x1417de89e: xor r9, rax
    r9 = t131;

    // 0x1417de8b0: sete al
    rax = t132;

    // 0x1417de8b3: and eax, esi
    rax = t133;

    // 0x1417de8b5: imul rax, rdx
    rax = t134;

    // 0x1417de8c3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3057;

    // 0x1417de8c7: xor rdi, rdx
    rdi = t135;

    // 0x1417de8ca: imul rdi, rdx
    rdi = t136;

    // 0x1417de8ce: mov rcx, rdi
    rcx = v4882;

    // 0x1417de8d1: shr rcx, 0x3c
    rcx = t137;

    // 0x1417de8d5: mov rsi, rdi
    rsi = v4882;

    // 0x1417de8d8: shr rsi, 0x20
    rsi = t138;

    // 0x1417de8dc: shr rsi, cl
    rsi = t139;

    // 0x1417de8df: xor rsi, rdi
    rsi = t140;

    // 0x1417de8e2: imul rsi, rdx
    rsi = t141;

    // 0x1417de8e6: xor rsi, qword ptr [rbp - 0x18]
    rsi = t142;

    // 0x1417de8f8: sub rdi, rax
    rdi = t143;

    // 0x1417de8fb: imul rdi, qword ptr [rbp - 0x50]
    rdi = v4942;

    // 0x1417de900: add rdi, rax
    rdi = t144;

    // 0x1417de903: mov rax, rsi
    rax = v4922;

    // 0x1417de906: sub rax, rdi
    rax = t145;

    // 0x1417de913: add rsi, rax
    rsi = t146;

    // 0x1417de920: mov r10, qword ptr [rbp - 0x10]
    r10 = v3509;

    // 0x1417de924: mov r8, r10
    r8 = v4984;

    // 0x1417de927: xor r8, rax
    r8 = t147;

    // 0x1417de92a: imul r8, rax
    r8 = t148;

    // 0x1417de92e: mov rcx, r8
    rcx = v4995;

    // 0x1417de931: shr rcx, 0x3c
    rcx = t149;

    // 0x1417de935: mov rdx, r8
    rdx = v4995;

    // 0x1417de938: shr rdx, 0x20
    rdx = t150;

    // 0x1417de93c: shr rdx, cl
    rdx = t151;

    // 0x1417de93f: imul rsi, qword ptr [rbp - 0x80]
    rsi = t152;

    // 0x1417de944: add rsi, rdi
    rsi = t153;

    // 0x1417de947: xor rdx, r8
    rdx = t154;

    // 0x1417de94a: imul rdx, rax
    rdx = t155;

    // 0x1417de958: mov r8, r10
    r8 = v4984;

    // 0x1417de95b: xor r8, rdi
    r8 = t156;

    // 0x1417de95e: imul r8, rdi
    r8 = t157;

    // 0x1417de962: mov rcx, r8
    rcx = v5058;

    // 0x1417de965: shr rcx, 0x3c
    rcx = t158;

    // 0x1417de969: mov rax, r8
    rax = v5058;

    // 0x1417de96c: shr rax, 0x20
    rax = t159;

    // 0x1417de970: shr rax, cl
    rax = t160;

    // 0x1417de973: xor rax, r8
    rax = t161;

    // 0x1417de976: imul rax, rdi
    rax = t162;

    // 0x1417de97a: xor rdx, rax
    rdx = t163;

    // 0x1417de987: mov r8, r10
    r8 = v4984;

    // 0x1417de98a: xor r8, rdi
    r8 = t164;

    // 0x1417de98d: imul r8, rdi
    r8 = t165;

    // 0x1417de991: mov rcx, r8
    rcx = v5116;

    // 0x1417de994: shr rcx, 0x3c
    rcx = t166;

    // 0x1417de998: mov r9, r8
    r9 = v5116;

    // 0x1417de99b: shr r9, 0x20
    r9 = t167;

    // 0x1417de99f: shr r9, cl
    r9 = t168;

    // 0x1417de9ac: xor rcx, rdx
    rcx = t169;

    // 0x1417de9af: xor r9, r8
    r9 = t170;

    // 0x1417de9b2: imul r9, rdi
    r9 = t171;

    // 0x1417de9b6: xor r9, rax
    r9 = t172;

    // 0x1417de9c3: xor rdx, r9
    rdx = t173;

    // 0x1417de9c9: mov r8, qword ptr [rbp - 0x28]
    r8 = v2899;

    // 0x1417de9da: sub rbx, rsi
    rbx = t174;

    // 0x1417de9e5: imul rbx, rdi
    rbx = v5194;

    // 0x1417de9e9: or rdx, rcx
    rdx = t175;

    // 0x1417de9ec: sete dl
    rdx = t176;

    // 0x1417de9ef: and dl, r8b
    rdx = t177;

    // 0x1417de9fc: mov r8, r10
    r8 = v4984;

    // 0x1417de9ff: xor r8, rdi
    r8 = t178;

    // 0x1417dea02: imul r8, rdi
    r8 = t179;

    // 0x1417dea06: mov rcx, r8
    rcx = v5246;

    // 0x1417dea09: shr rcx, 0x3c
    rcx = t180;

    // 0x1417dea0d: mov r9, r8
    r9 = v5246;

    // 0x1417dea10: shr r9, 0x20
    r9 = t181;

    // 0x1417dea14: shr r9, cl
    r9 = t182;

    // 0x1417dea17: xor r9, r8
    r9 = t183;

    // 0x1417dea1a: imul r9, rdi
    r9 = t184;

    // 0x1417dea1e: xor r9, rax
    r9 = t185;

    // 0x1417dea34: sete r13b
    r13 = t186;

    // 0x1417dea38: movzx ecx, dl
    rcx = t187;

    // 0x1417dea3b: and r13d, ecx
    r13 = t188;

    // 0x1417dea48: mov r8, r10
    r8 = v4984;

    // 0x1417dea4b: xor r8, rdx
    r8 = t189;

    // 0x1417dea4e: imul r8, rdx
    r8 = t190;

    // 0x1417dea52: mov rcx, r8
    rcx = v5330;

    // 0x1417dea55: shr rcx, 0x3c
    rcx = t191;

    // 0x1417dea59: mov rdi, r8
    rdi = v5330;

    // 0x1417dea5c: shr rdi, 0x20
    rdi = t192;

    // 0x1417dea60: shr rdi, cl
    rdi = t193;

    // 0x1417dea63: xor rdi, r8
    rdi = t194;

    // 0x1417dea66: imul rdi, rdx
    rdi = t195;

    // 0x1417dea6a: xor rdi, rax
    rdi = t196;

    // 0x1417dea71: mov rax, rdi
    rax = v5370;

    // 0x1417dea74: sub rax, rsi
    rax = t197;

    // 0x1417dea77: sub rax, rbx
    rax = t198;

    // 0x1417dea84: add rdi, rax
    rdi = t199;

    // 0x1417dea91: mov rdx, r14
    rdx = v4513;

    // 0x1417dea94: xor rdx, rax
    rdx = t200;

    // 0x1417dea97: imul rdx, rax
    rdx = t201;

    // 0x1417dea9b: mov rcx, rdx
    rcx = v5427;

    // 0x1417dea9e: shr rcx, 0x3c
    rcx = t202;

    // 0x1417deaa2: mov r8, rdx
    r8 = v5427;

    // 0x1417deaa5: shr r8, 0x20
    r8 = t203;

    // 0x1417deaa9: shr r8, cl
    r8 = t204;

    // 0x1417deaac: xor r8, rdx
    r8 = t205;

    // 0x1417deab9: mov r10, r14
    r10 = v4513;

    // 0x1417deabc: xor r10, r9
    r10 = t206;

    // 0x1417deabf: imul r10, r9
    r10 = t207;

    // 0x1417deac3: mov rcx, r10
    rcx = v5474;

    // 0x1417deac6: shr rcx, 0x3c
    rcx = t208;

    // 0x1417deaca: mov rdx, r10
    rdx = v5474;

    // 0x1417deacd: shr rdx, 0x20
    rdx = t209;

    // 0x1417dead1: shr rdx, cl
    rdx = t210;

    // 0x1417dead4: imul r8, rax
    r8 = t211;

    // 0x1417dead8: xor rdx, r10
    rdx = t212;

    // 0x1417deadb: imul rdx, r9
    rdx = t213;

    // 0x1417deadf: xor rdx, r8
    rdx = t214;

    // 0x1417deaec: mov r9, r14
    r9 = v4513;

    // 0x1417deaef: xor r9, rax
    r9 = t215;

    // 0x1417deaf2: imul r9, rax
    r9 = t216;

    // 0x1417deaf6: mov rcx, r9
    rcx = v5536;

    // 0x1417deaf9: shr rcx, 0x3c
    rcx = t217;

    // 0x1417deafd: mov r10, r9
    r10 = v5536;

    // 0x1417deb00: shr r10, 0x20
    r10 = t218;

    // 0x1417deb04: shr r10, cl
    r10 = t219;

    // 0x1417deb11: xor rcx, rdx
    rcx = t220;

    // 0x1417deb14: xor r10, r9
    r10 = t221;

    // 0x1417deb17: imul r10, rax
    r10 = t222;

    // 0x1417deb1b: xor r10, r8
    r10 = t223;

    // 0x1417deb28: xor rdx, r10
    rdx = t224;

    // 0x1417deb2b: imul rdi, r13
    rdi = t225;

    // 0x1417deb32: mov r10, r12
    r10 = v3874;

    // 0x1417deb38: lea r12, [rbx + rdi]
    r12 = t226;

    // 0x1417deb3c: add r12, rsi
    r12 = t227;

    // 0x1417deb49: sub rax, r12
    rax = t228;

    // 0x1417deb5b: or rdx, rcx
    rdx = t229;

    // 0x1417deb5e: sete dl
    rdx = t230;

    // 0x1417deb61: and dl, r10b
    rdx = t231;

    // 0x1417deb6e: mov r10, r14
    r10 = v4513;

    // 0x1417deb71: xor r10, r9
    r10 = t232;

    // 0x1417deb74: imul r10, r9
    r10 = t233;

    // 0x1417deb78: mov rcx, r10
    rcx = v5680;

    // 0x1417deb7b: shr rcx, 0x3c
    rcx = t234;

    // 0x1417deb7f: mov r11, r10
    r11 = v5680;

    // 0x1417deb82: shr r11, 0x20
    r11 = t235;

    // 0x1417deb86: shr r11, cl
    r11 = t236;

    // 0x1417deb89: xor r11, r10
    r11 = t237;

    // 0x1417deb8c: imul r11, r9
    r11 = t238;

    // 0x1417deb90: xor r11, r8
    r11 = t239;

    // 0x1417deba6: sete r9b
    r9 = t240;

    // 0x1417debb0: mov r10, r9
    r10 = v5743;

    // 0x1417debbd: mov r9, r14
    r9 = v4513;

    // 0x1417debc0: xor r9, rdx
    r9 = t241;

    // 0x1417debc3: imul r9, rdx
    r9 = t242;

    // 0x1417debc7: mov rcx, r9
    rcx = v5763;

    // 0x1417debca: shr rcx, 0x3c
    rcx = t243;

    // 0x1417debce: mov r11, r9
    r11 = v5763;

    // 0x1417debd1: shr r11, 0x20
    r11 = t244;

    // 0x1417debd5: shr r11, cl
    r11 = t245;

    // 0x1417debd8: xor r11, r9
    r11 = t246;

    // 0x1417debdb: imul r11, rdx
    r11 = t247;

    // 0x1417debdf: xor r11, r8
    r11 = t248;

    // 0x1417debe6: mov rcx, r11
    rcx = v5803;

    // 0x1417debe9: sub rcx, rsi
    rcx = t249;

    // 0x1417debec: sub rcx, rbx
    rcx = t250;

    // 0x1417debef: sub rcx, rdi
    rcx = t251;

    // 0x1417debf2: sub rcx, rax
    rcx = v5839;

    // 0x1417debff: add rdx, rcx
    rdx = t252;

    // 0x1417dec02: add r12, qword ptr [rbp - 0x48]
    r12 = t253;

    // 0x1417dec06: add r12, rax
    r12 = v5865;

    // 0x1417dec1e: add r12, rax
    r12 = t254;

    // 0x1417dec26: add r12, rax
    r12 = t255;

    // 0x1417dec29: add r12, rdx
    r12 = v5908;

    // 0x1417dec30: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3444;

    // 0x1417dec34: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3366;

    // 0x1417dec38: sub rcx, rdx
    rcx = t256;

    // 0x1417dec3b: mov rdi, r13
    rdi = v5312;

    // 0x1417dec42: mov rax, r13
    rax = v5312;

    // 0x1417dec45: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5202;

    // 0x1417dec49: or rax, rsi
    rax = t257;

    // 0x1417dec50: imul rcx, rax
    rcx = t258;

    // 0x1417dec54: add rcx, rdx
    rcx = t259;

    // 0x1417dec70: sub r11, rcx
    r11 = t260;

    // 0x1417dec77: sub rax, rcx
    rax = t260;

    // 0x1417dec7a: sub rax, r11
    rax = v6016;

    // 0x1417dec7d: add r11, rcx
    r11 = v5986;

    // 0x1417dec84: add r11, rax
    r11 = v6032;

    // 0x1417dec87: mov rax, qword ptr [rbp - 0x80]
    rax = v3335;

    // 0x1417dec8b: or rax, qword ptr [rbp - 0x50]
    rax = t261;

    // 0x1417dec93: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3379;

    // 0x1417dec97: imul rax, rdx
    rax = t262;

    // 0x1417deca5: imul r10, rax
    r10 = t263;

    // 0x1417decb3: imul r9, rax
    r9 = t264;

    // 0x1417decc1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3405;

    // 0x1417dece4: sub r9, rdx
    r9 = t265;

    // 0x1417decf7: add rax, r9
    rax = t266;

    // 0x1417decfa: imul rax, rsi
    rax = v6143;

    // 0x1417ded05: sub r9, rax
    r9 = t267;

    // 0x1417ded08: add r13, r9
    r13 = t268;

    // 0x1417ded0b: imul r13, rdi
    r13 = t269;

    // 0x1417ded14: mov r8, r14
    r8 = v4513;

    // 0x1417ded17: mov ecx, r8d
    rcx = t270;

    // 0x1417ded1a: and ecx, eax
    rcx = t271;

    // 0x1417ded1c: add ecx, ecx
    rcx = t272;

    // 0x1417ded1e: lea edi, [r14 + rax]
    rdi = t273;

    // 0x1417ded27: and edi, ebx
    rdi = t274;

    // 0x1417ded29: neg ecx
    rcx = t275;

    // 0x1417ded2b: add r14d, ecx
    r14 = t276;

    // 0x1417ded2e: add r14d, 0x1a394caa
    r14 = t277;

    // 0x1417ded35: and r14d, ebx
    r14 = t278;

    // 0x1417ded38: mov rcx, r8
    rcx = v6188;

    // 0x1417ded3b: shr rcx, 0x1e
    rcx = t279;

    // 0x1417ded3f: mov r12, r8
    r12 = v6188;

    // 0x1417ded42: shr r12, 0x1d
    r12 = t280;

    // 0x1417ded46: and r12d, 0x978f65e
    r12 = t281;

    // 0x1417ded51: setb sil
    rsi = t282;

    // 0x1417ded5a: seta dl
    rdx = t283;

    // 0x1417ded5d: add ecx, esi
    rcx = t284;

    // 0x1417ded64: add eax, ecx
    rax = t285;

    // 0x1417ded66: mov edi, eax
    rdi = t285;

    // 0x1417ded68: and edi, ebx
    rdi = t286;

    // 0x1417ded6a: sub eax, r12d
    rax = t287;

    // 0x1417ded6d: sub eax, edx
    rax = t288;

    // 0x1417ded6f: and ebx, eax
    rbx = t289;

    // 0x1417ded71: shl rax, 0x1e
    rax = t290;

    // 0x1417ded75: or r14, rax
    r14 = t291;

    // 0x1417ded78: mov rax, r8
    rax = v6188;

    // 0x1417ded7b: shr rax, 0x3c
    rax = t292;

    // 0x1417ded85: sete cl
    rcx = t293;

    // 0x1417ded88: and sil, cl
    rsi = t294;

    // 0x1417ded92: setb cl
    rcx = t295;

    // 0x1417ded95: or cl, sil
    rcx = t296;

    // 0x1417ded98: or r12d, edx
    r12 = t297;

    // 0x1417ded9b: sete sil
    rsi = t298;

    // 0x1417ded9f: and dl, sil
    rdx = t299;

    // 0x1417deda4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2998;

    // 0x1417dedab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5916;

    // 0x1417dedb2: seta bl
    rbx = t300;

    // 0x1417dedb9: or bl, dl
    rbx = t301;

    // 0x1417dedbb: add cl, al
    rcx = t302;

    // 0x1417dedc2: sbb cl, bl
    rcx = t303;

    // 0x1417dedce: and rax, r14
    rax = t304;

    // 0x1417dedd1: add cl, 8
    rcx = t305;

    // 0x1417dedd4: movzx ecx, cl
    rcx = t306;

    // 0x1417dedd7: shl rcx, 0x3c
    rcx = t307;

    // 0x1417deddb: or rax, rcx
    rax = t308;

    // 0x1417dedde: sub r9, r13
    r9 = t309;

    // 0x1417dedeb: imul rcx, rax
    rcx = t310;

    // 0x1417dedef: add rax, r9
    rax = t311;

    // 0x1417dedf2: add rcx, r9
    rcx = t312;

    // 0x1417dedf5: add r10, qword ptr [rbp - 0x40]
    r10 = t313;

    // 0x1417dedf9: add r10, qword ptr [rbp - 0xb0]
    r10 = t314;

    // 0x1417dee00: add r10, r13
    r10 = t315;

    // 0x1417dee03: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5636;

    // 0x1417dee0e: sub rcx, rax
    rcx = v6567;

    // 0x1417dee11: add r10, rax
    r10 = v6591;

    // 0x1417dee14: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5750;

    // 0x1417dee1f: add r10, rcx
    r10 = v6613;

    // 0x1417dee26: mov rbx, rsi
    rbx = v6457;

    // 0x1417dee33: mov rcx, qword ptr [rbp - 8]
    rcx = v2831;

    // 0x1417dee4d: mov r9, qword ptr [rbp - 0x70]
    r9 = v3392;

    // 0x1417dee51: imul rsi, r9
    rsi = t316;

    // 0x1417dee5b: mov r12, qword ptr [rbp - 0x80]
    r12 = v3335;

    // 0x1417dee5f: or rdi, r12
    rdi = v6687;

    // 0x1417dee62: imul rdi, r9
    rdi = t317;

    // 0x1417dee74: imul rcx, rdi
    rcx = t318;

    // 0x1417dee78: add rcx, rsi
    rcx = t319;

    // 0x1417dee7b: imul rdi, rdx
    rdi = t320;

    // 0x1417dee7f: imul r8, r9
    r8 = t321;

    // 0x1417dee83: add r15, r8
    r15 = t322;

    // 0x1417dee90: add r15, rdx
    r15 = t323;

    // 0x1417deea2: add r15, rdi
    r15 = t324;

    // 0x1417deea5: mov r14, qword ptr [rbp - 0x30]
    r14 = v5202;

    // 0x1417deea9: imul r15, r14
    r15 = v6748;

    // 0x1417deead: add rcx, r15
    rcx = t325;

    // 0x1417deeb0: sub rdi, r15
    rdi = t326;

    // 0x1417deeb3: add rdx, r8
    rdx = t327;

    // 0x1417deec0: add rsi, rdx
    rsi = t328;

    // 0x1417deecd: imul rdx, r9
    rdx = t329;

    // 0x1417deedb: imul r8, r9
    r8 = t330;

    // 0x1417deedf: add rsi, rdi
    rsi = t331;

    // 0x1417deee2: add rdx, rdi
    rdx = t332;

    // 0x1417deee5: add r8, rdi
    r8 = t333;

    // 0x1417deee8: mov r9, qword ptr [rbp - 0x20]
    r9 = v5312;

    // 0x1417deeec: imul rsi, r9
    rsi = t334;

    // 0x1417deef0: add rcx, rsi
    rcx = t335;

    // 0x1417deef3: sub rdx, rsi
    rdx = t336;

    // 0x1417deef6: sub r8, rsi
    r8 = t337;

    // 0x1417deefd: mov r10, r11
    r10 = v6599;

    // 0x1417def00: add rcx, rdx
    rcx = v6838;

    // 0x1417def03: sub r8, rdx
    r8 = v6854;

    // 0x1417def0a: add r8, rcx
    r8 = v6868;

    // 0x1417def11: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2805;

    // 0x1417def18: sub rax, rdi
    rax = t338;

    // 0x1417def25: add r8, rax
    r8 = t339;

    // 0x1417def32: mov rax, qword ptr [rbp - 0x48]
    rax = v3353;

    // 0x1417def39: add rcx, qword ptr [rbp - 0x18]
    rcx = t340;

    // 0x1417def47: add rbx, qword ptr [rbp - 0x10]
    rbx = t341;

    // 0x1417def4b: mov r11, r12
    r11 = v6687;

    // 0x1417def4e: imul rcx, r12
    rcx = t342;

    // 0x1417def67: sub rax, rcx
    rax = t343;

    // 0x1417def6a: add rbx, rax
    rbx = t344;

    // 0x1417def6d: add rax, qword ptr [rbp - 0x58]
    rax = t345;

    // 0x1417def71: imul rbx, r9
    rbx = t346;

    // 0x1417def75: sub rax, rbx
    rax = t347;

    // 0x1417def82: add rcx, rax
    rcx = t348;

    // 0x1417def97: mov rax, qword ptr [rbp - 0x50]
    rax = v3224;

    // 0x1417def9b: imul rsi, rax
    rsi = v7045;

    // 0x1417defac: imul r15, r12
    r15 = t349;

    // 0x1417defb4: sub rsi, r15
    rsi = t350;

    // 0x1417defc1: add rdx, rsi
    rdx = t351;

    // 0x1417defc4: mov r15, r14
    r15 = v6756;

    // 0x1417defc7: imul rdx, r14
    rdx = v7094;

    // 0x1417defcf: sub rsi, rdx
    rsi = t352;

    // 0x1417defdc: add rdx, rsi
    rdx = t353;

    // 0x1417defdf: imul rdx, r9
    rdx = t354;

    // 0x1417defe7: sub rsi, rdx
    rsi = t355;

    // 0x1417deff4: add r9, rsi
    r9 = t356;

    // 0x1417deff7: mov rdx, r10
    rdx = v6866;

    // 0x1417df002: sub rsi, r9
    rsi = v7152;

    // 0x1417df00f: add r9, rsi
    r9 = t357;

    // 0x1417df012: mov r12, r10
    r12 = v6866;

    // 0x1417df015: or r12, r14
    r12 = v6756;

    // 0x1417df018: or r12, r13
    r12 = v7207;

    // 0x1417df025: imul r10, qword ptr [rbp - 0x88]
    r10 = t358;

    // 0x1417df041: or r13, rdx
    r13 = v7170;

    // 0x1417df048: add r8, rdi
    r8 = v6907;

    // 0x1417df04b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2998;

    // 0x1417df059: mov r8, rax
    r8 = v7053;

    // 0x1417df05c: mov r14, rax
    r14 = v7053;

    // 0x1417df05f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3431;

    // 0x1417df086: add r9, rcx
    r9 = v7297;

    // 0x1417df097: add r8, rdx
    r8 = v7311;

    // 0x1417df09e: add r9, r8
    r9 = v7337;

    // 0x1417df0a1: sub rdx, r8
    rdx = v7311;

    // 0x1417df0b2: add r8, rdx
    r8 = v7349;

    // 0x1417df0b5: sub rdx, rcx
    rdx = v7349;

    // 0x1417df0c2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4431;

    // 0x1417df0c9: imul rax, rcx
    rax = t359;

    // 0x1417df0cd: add rcx, rdx
    rcx = v7381;

    // 0x1417df0d0: add rax, rdx
    rax = v7383;

    // 0x1417df0d3: imul rcx, r15
    rcx = v7387;

    // 0x1417df0d7: add r9, rcx
    r9 = v7403;

    // 0x1417df0da: sub rax, rcx
    rax = t360;

    // 0x1417df0dd: sub r8, rcx
    r8 = t361;

    // 0x1417df0e0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5312;

    // 0x1417df0e4: imul rax, rsi
    rax = t362;

    // 0x1417df0e8: add r9, rax
    r9 = t363;

    // 0x1417df0eb: sub r8, rax
    r8 = t364;

    // 0x1417df0f2: add r8, r9
    r8 = v7437;

    // 0x1417df0fc: or r12, rsi
    r12 = t365;

    // 0x1417df0ff: or r12, qword ptr [rbp - 0x60]
    r12 = t366;

    // 0x1417df103: mov rax, qword ptr [rbp - 0xe0]
    rax = v3457;

    // 0x1417df10a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3524;

    // 0x1417df111: sub rax, rcx
    rax = t367;

    // 0x1417df114: imul r12, rax
    r12 = t368;

    // 0x1417df118: add r12, rcx
    r12 = t369;

    // 0x1417df122: mov r9, r14
    r9 = v7295;

    // 0x1417df125: mov rax, r14
    rax = v7295;

    // 0x1417df128: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3470;

    // 0x1417df14f: add rcx, r14
    rcx = v7529;

    // 0x1417df160: add rax, rdx
    rax = v7543;

    // 0x1417df167: add rcx, rax
    rcx = v7569;

    // 0x1417df16a: sub rdx, rax
    rdx = v7543;

    // 0x1417df189: add rax, rdx
    rax = v7581;

    // 0x1417df18c: add r8, rdx
    r8 = v7581;

    // 0x1417df193: add rcx, rdx
    rcx = v7617;

    // 0x1417df196: sub rax, rdx
    rax = v7601;

    // 0x1417df199: sub r8, rdx
    r8 = v7609;

    // 0x1417df1a0: add rcx, rax
    rcx = v7645;

    // 0x1417df1a3: sub r8, rax
    r8 = v7637;

    // 0x1417df1aa: add r8, rcx
    r8 = v7649;

    // 0x1417df1b4: mov rax, r9
    rax = v7525;

    // 0x1417df1b7: mov r14, r9
    r14 = v7525;

    // 0x1417df1ba: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2818;

    // 0x1417df1c1: imul rax, r9
    rax = v7692;

    // 0x1417df1cf: imul rcx, rax
    rcx = t370;

    // 0x1417df1dd: imul rdx, rax
    rdx = t371;

    // 0x1417df1e1: add rcx, r9
    rcx = t372;

    // 0x1417df1ee: imul rax, r9
    rax = t373;

    // 0x1417df1f2: add rax, rdx
    rax = t374;

    // 0x1417df1f5: imul rax, r11
    rax = t375;

    // 0x1417df1f9: add rcx, rax
    rcx = t376;

    // 0x1417df1fc: sub rdx, rax
    rdx = t377;

    // 0x1417df209: imul rax, r9
    rax = t378;

    // 0x1417df217: imul r8, r9
    r8 = t379;

    // 0x1417df21b: add rax, rdx
    rax = t380;

    // 0x1417df21e: add r8, rdx
    r8 = t381;

    // 0x1417df221: imul rdx, r15
    rdx = v7744;

    // 0x1417df225: add rcx, rdx
    rcx = t382;

    // 0x1417df228: sub rax, rdx
    rax = t383;

    // 0x1417df22b: sub r8, rdx
    r8 = t384;

    // 0x1417df22e: imul rax, rsi
    rax = t385;

    // 0x1417df232: add rcx, rax
    rcx = t386;

    // 0x1417df235: sub r8, rax
    r8 = t387;

    // 0x1417df23c: add r8, rcx
    r8 = v7812;

    // 0x1417df246: mov rax, r14
    rax = v7690;

    // 0x1417df253: imul r14, rax
    r14 = v7853;

    // 0x1417df257: mov r9, qword ptr [rbp - 0x118]
    r9 = v3483;

    // 0x1417df28c: add rax, rdx
    rax = v7873;

    // 0x1417df293: add rcx, r9
    rcx = v7859;

    // 0x1417df296: add rcx, rax
    rcx = v7891;

    // 0x1417df299: sub rdx, rax
    rdx = v7873;

    // 0x1417df2b8: add rax, rdx
    rax = v7911;

    // 0x1417df2bb: add r8, rdx
    r8 = v7911;

    // 0x1417df2c2: sub rax, rdx
    rax = v7931;

    // 0x1417df2c9: add rcx, rdx
    rcx = v7947;

    // 0x1417df2cc: sub r8, rdx
    r8 = v7939;

    // 0x1417df2cf: add rcx, rax
    rcx = v7959;

    // 0x1417df2d2: sub r8, rax
    r8 = v7971;

    // 0x1417df2d9: add r8, rcx
    r8 = v7979;

    // 0x1417df2e3: add r10, qword ptr [rbp - 0x88]
    r10 = v3496;

    // 0x1417df2fb: imul rax, qword ptr [rbp - 0x100]
    rax = t388;

    // 0x1417df303: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3522;

    // 0x1417df30a: add rax, rdx
    rax = t389;

    // 0x1417df30d: add rax, qword ptr [rbp - 0xf8]
    rax = t390;

    // 0x1417df314: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3697;

    // 0x1417df31b: sub r8, rdx
    r8 = t391;

    // 0x1417df31e: imul r8, qword ptr [rbp - 0x68]
    r8 = t392;

    // 0x1417df32d: imul rcx, rdx
    rcx = t393;

    // 0x1417df331: add rcx, qword ptr [rbp - 0x110]
    rcx = t394;

    // 0x1417df338: add rax, r8
    rax = t395;

    // 0x1417df33b: sub rcx, r8
    rcx = t396;

    // 0x1417df342: add rcx, rax
    rcx = v8089;

    // 0x1417df34c: add rbx, qword ptr [rbp - 0x10]
    rbx = t397;

    // 0x1417df35a: add rax, rbx
    rax = t398;

    // 0x1417df35d: add rax, qword ptr [rbp - 0x18]
    rax = v8138;

    // 0x1417df368: mov rax, qword ptr [rbp - 8]
    rax = v6976;

    // 0x1417df373: mov rax, r14
    rax = v7855;

    // 0x1417df37d: add rax, qword ptr [rbp - 0x48]
    rax = t399;

    // 0x1417df381: add rax, qword ptr [rbp - 0x40]
    rax = t400;

    // 0x1417df385: add rax, qword ptr [rbp - 0x38]
    rax = t401;

    // 0x1417df389: add rax, qword ptr [rbp - 0x78]
    rax = v8204;

    // 0x1417df38d: add rax, qword ptr [rbp - 0x70]
    rax = v8212;

    // 0x1417df391: mov rcx, rax
    rcx = v8220;

    // 0x1417df39e: add rax, rcx
    rax = t402;

    // 0x1417df3a1: add rax, qword ptr [rbp - 0x28]
    rax = t403;

    // 0x1417df3a5: mov r12, rdi
    r12 = v7280;

    // 0x1417df3af: pop rbp
    rbp = v2057;

    // 0x140439566: mov rsp, r12
    rsp = v8248;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6044;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6627;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6888;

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
    r9 = v7272;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7457;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7506;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7669;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7832;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7999;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8018;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8109;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140439576: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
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
    *(uint8_t*)0x7fff001fee77 = t411;
    *(uint8_t*)0x7fff001fee76 = t412;
    *(uint8_t*)0x7fff001fee75 = t413;
    *(uint8_t*)0x7fff001fee74 = t414;
    *(uint8_t*)0x7fff001fee73 = t415;
    *(uint8_t*)0x7fff001fee72 = t416;
    *(uint8_t*)0x7fff001fee71 = t417;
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
    *(uint8_t*)0x7fff001fee97 = t418;
    *(uint8_t*)0x7fff001fee96 = t419;
    *(uint8_t*)0x7fff001fee95 = t420;
    *(uint8_t*)0x7fff001fee94 = t421;
    *(uint8_t*)0x7fff001fee93 = t422;
    *(uint8_t*)0x7fff001fee92 = t423;
    *(uint8_t*)0x7fff001fee91 = t424;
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
    *(uint8_t*)0x7fff001feecf = t425;
    *(uint8_t*)0x7fff001feece = t426;
    *(uint8_t*)0x7fff001feecd = t427;
    *(uint8_t*)0x7fff001feecc = t428;
    *(uint8_t*)0x7fff001feecb = t429;
    *(uint8_t*)0x7fff001feeca = t430;
    *(uint8_t*)0x7fff001feec9 = t431;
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
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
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
    *(uint8_t*)0x7fff001fef2f = t439;
    *(uint8_t*)0x7fff001fef2e = t440;
    *(uint8_t*)0x7fff001fef2d = t441;
    *(uint8_t*)0x7fff001fef2c = t442;
    *(uint8_t*)0x7fff001fef2b = t443;
    *(uint8_t*)0x7fff001fef2a = t444;
    *(uint8_t*)0x7fff001fef29 = t445;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t446;
    *(uint8_t*)0x7fff001fef3e = t447;
    *(uint8_t*)0x7fff001fef3d = t448;
    *(uint8_t*)0x7fff001fef3c = t449;
    *(uint8_t*)0x7fff001fef3b = t450;
    *(uint8_t*)0x7fff001fef3a = t451;
    *(uint8_t*)0x7fff001fef39 = t452;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t453;
    *(uint8_t*)0x7fff001fef46 = t454;
    *(uint8_t*)0x7fff001fef45 = t455;
    *(uint8_t*)0x7fff001fef44 = t456;
    *(uint8_t*)0x7fff001fef43 = t457;
    *(uint8_t*)0x7fff001fef42 = t458;
    *(uint8_t*)0x7fff001fef41 = t459;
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
    *(uint8_t*)0x7fff001fef67 = t460;
    *(uint8_t*)0x7fff001fef66 = t461;
    *(uint8_t*)0x7fff001fef65 = t462;
    *(uint8_t*)0x7fff001fef64 = t463;
    *(uint8_t*)0x7fff001fef63 = t464;
    *(uint8_t*)0x7fff001fef62 = t465;
    *(uint8_t*)0x7fff001fef61 = t466;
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
    *(uint8_t*)0x7fff001fef97 = t467;
    *(uint8_t*)0x7fff001fef96 = t468;
    *(uint8_t*)0x7fff001fef95 = t469;
    *(uint8_t*)0x7fff001fef94 = t470;
    *(uint8_t*)0x7fff001fef93 = t471;
    *(uint8_t*)0x7fff001fef92 = t472;
    *(uint8_t*)0x7fff001fef91 = t473;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t474;
    *(uint8_t*)0x7fff001fef9e = t475;
    *(uint8_t*)0x7fff001fef9d = t476;
    *(uint8_t*)0x7fff001fef9c = t477;
    *(uint8_t*)0x7fff001fef9b = t478;
    *(uint8_t*)0x7fff001fef9a = t479;
    *(uint8_t*)0x7fff001fef99 = t480;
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
    *(uint8_t*)0x7fff001fefb7 = t481;
    *(uint8_t*)0x7fff001fefb6 = t482;
    *(uint8_t*)0x7fff001fefb5 = t483;
    *(uint8_t*)0x7fff001fefb4 = t484;
    *(uint8_t*)0x7fff001fefb3 = t485;
    *(uint8_t*)0x7fff001fefb2 = t486;
    *(uint8_t*)0x7fff001fefb1 = t487;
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

    // 0x1403bd32e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a95c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a95d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400a95ea: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1417de25a: push rbp
    *(uint8_t*)0x7fff001fee37 = t460;
    *(uint8_t*)0x7fff001fee36 = t461;
    *(uint8_t*)0x7fff001fee35 = t462;
    *(uint8_t*)0x7fff001fee34 = t463;
    *(uint8_t*)0x7fff001fee33 = t464;
    *(uint8_t*)0x7fff001fee32 = t465;
    *(uint8_t*)0x7fff001fee31 = t466;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417de26d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t488;
    *(uint8_t*)0x7fff001fed66 = t489;
    *(uint8_t*)0x7fff001fed65 = t490;
    *(uint8_t*)0x7fff001fed64 = t491;
    *(uint8_t*)0x7fff001fed63 = t492;
    *(uint8_t*)0x7fff001fed62 = t493;
    *(uint8_t*)0x7fff001fed61 = t494;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1417de27c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t495;
    *(uint8_t*)0x7fff001fed96 = t496;
    *(uint8_t*)0x7fff001fed95 = t497;
    *(uint8_t*)0x7fff001fed94 = t498;
    *(uint8_t*)0x7fff001fed93 = t499;
    *(uint8_t*)0x7fff001fed92 = t500;
    *(uint8_t*)0x7fff001fed91 = t501;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x1417de2a0: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = t502;

    // 0x1417de2a4: adc r11d, 0
    *(bytes<0>*)<sym> = t503;

    // 0x1417de2bb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x25b4f0c6afb5b224;

    // 0x1417de2c4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2899;

    // 0x1417de2d4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x271dce6472339d64;

    // 0x1417de2e4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x271dce6472339d63;

    // 0x1417de2ea: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2831;

    // 0x1417de307: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t504;
    *(uint8_t*)0x7fff001fee16 = t505;
    *(uint8_t*)0x7fff001fee15 = t506;
    *(uint8_t*)0x7fff001fee14 = t507;
    *(uint8_t*)0x7fff001fee13 = t508;
    *(uint8_t*)0x7fff001fee12 = t509;
    *(uint8_t*)0x7fff001fee11 = t510;
    *(uint64_t*)0x7fff001fee10 = v2981;

    // 0x1417de397: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t511;
    *(uint8_t*)0x7fff001fee06 = t512;
    *(uint8_t*)0x7fff001fee05 = t513;
    *(uint8_t*)0x7fff001fee04 = t514;
    *(uint8_t*)0x7fff001fee03 = t515;
    *(uint8_t*)0x7fff001fee02 = t516;
    *(uint8_t*)0x7fff001fee01 = t517;
    *(uint64_t*)0x7fff001fee00 = v3057;

    // 0x1417de3bd: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t518;
    *(uint8_t*)0x7fff001fee1e = t519;
    *(uint8_t*)0x7fff001fee1d = t520;
    *(uint8_t*)0x7fff001fee1c = t521;
    *(uint8_t*)0x7fff001fee1b = t522;
    *(uint8_t*)0x7fff001fee1a = t523;
    *(uint8_t*)0x7fff001fee19 = t524;
    *(uint64_t*)0x7fff001fee18 = v3102;

    // 0x1417de3d6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3224;

    // 0x1417de41b: cmp r9, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x1417de428: movzx eax, al
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x1417de42b: and r12d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x1417de42e: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t529;
    *(uint8_t*)0x7fff001fedb6 = t530;
    *(uint8_t*)0x7fff001fedb5 = t531;
    *(uint8_t*)0x7fff001fedb4 = t532;
    *(uint8_t*)0x7fff001fedb3 = t533;
    *(uint8_t*)0x7fff001fedb2 = t534;
    *(uint8_t*)0x7fff001fedb1 = t535;
    *(uint64_t*)0x7fff001fedb0 = v3335;

    // 0x1417de435: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3353;

    // 0x1417de43d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t536;
    *(uint8_t*)0x7fff001fedd6 = t537;
    *(uint8_t*)0x7fff001fedd5 = t538;
    *(uint8_t*)0x7fff001fedd4 = t539;
    *(uint8_t*)0x7fff001fedd3 = t540;
    *(uint8_t*)0x7fff001fedd2 = t541;
    *(uint8_t*)0x7fff001fedd1 = t542;
    *(uint64_t*)0x7fff001fedd0 = v3366;

    // 0x1417de445: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t543;
    *(uint8_t*)0x7fff001fedf6 = t544;
    *(uint8_t*)0x7fff001fedf5 = t545;
    *(uint8_t*)0x7fff001fedf4 = t546;
    *(uint8_t*)0x7fff001fedf3 = t547;
    *(uint8_t*)0x7fff001fedf2 = t548;
    *(uint8_t*)0x7fff001fedf1 = t549;
    *(uint64_t*)0x7fff001fedf0 = v3379;

    // 0x1417de44d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t550;
    *(uint8_t*)0x7fff001fedc6 = t551;
    *(uint8_t*)0x7fff001fedc5 = t552;
    *(uint8_t*)0x7fff001fedc4 = t553;
    *(uint8_t*)0x7fff001fedc3 = t554;
    *(uint8_t*)0x7fff001fedc2 = t555;
    *(uint8_t*)0x7fff001fedc1 = t556;
    *(uint64_t*)0x7fff001fedc0 = v3392;

    // 0x1417de458: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3405;

    // 0x1417de463: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3418;

    // 0x1417de471: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3431;

    // 0x1417de47f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t557;
    *(uint8_t*)0x7fff001fedce = t558;
    *(uint8_t*)0x7fff001fedcd = t559;
    *(uint8_t*)0x7fff001fedcc = t560;
    *(uint8_t*)0x7fff001fedcb = t561;
    *(uint8_t*)0x7fff001fedca = t562;
    *(uint8_t*)0x7fff001fedc9 = t563;
    *(uint64_t*)0x7fff001fedc8 = v3444;

    // 0x1417de48a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t564;
    *(uint8_t*)0x7fff001fed56 = t565;
    *(uint8_t*)0x7fff001fed55 = t566;
    *(uint8_t*)0x7fff001fed54 = t567;
    *(uint8_t*)0x7fff001fed53 = t568;
    *(uint8_t*)0x7fff001fed52 = t569;
    *(uint8_t*)0x7fff001fed51 = t570;
    *(uint64_t*)0x7fff001fed50 = v3457;

    // 0x1417de498: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3470;

    // 0x1417de4a6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3483;

    // 0x1417de4b4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t571;
    *(uint8_t*)0x7fff001fedae = t572;
    *(uint8_t*)0x7fff001fedad = t573;
    *(uint8_t*)0x7fff001fedac = t574;
    *(uint8_t*)0x7fff001fedab = t575;
    *(uint8_t*)0x7fff001fedaa = t576;
    *(uint8_t*)0x7fff001feda9 = t577;
    *(uint64_t*)0x7fff001feda8 = v3496;

    // 0x1417de4c2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t578;
    *(uint8_t*)0x7fff001fee26 = t579;
    *(uint8_t*)0x7fff001fee25 = t580;
    *(uint8_t*)0x7fff001fee24 = t581;
    *(uint8_t*)0x7fff001fee23 = t582;
    *(uint8_t*)0x7fff001fee22 = t583;
    *(uint8_t*)0x7fff001fee21 = t584;
    *(uint64_t*)0x7fff001fee20 = v3509;

    // 0x1417de4d4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x40;
    *(uint8_t*)0x7fff001fed5e = 0x93;
    *(uint8_t*)0x7fff001fed5d = 0xe3;
    *(uint8_t*)0x7fff001fed5c = 0xd6;
    *(uint8_t*)0x7fff001fed5b = 0xc2;
    *(uint8_t*)0x7fff001fed5a = 0x61;
    *(uint8_t*)0x7fff001fed59 = 0x11;
    *(uint64_t*)0x7fff001fed58 = v3524;

    // 0x1417de4db: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2998;

    // 0x1417de4ee: imul r15d, ecx, 0xe7a32175
    *(bytes<0>*)<sym> = t585;

    // 0x1417de50f: and edi, r8d
    *(bytes<0>*)<sym> = t586;

    // 0x1417de512: and ecx, r8d
    *(bytes<0>*)<sym> = t586;

    // 0x1417de519: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t587;
    *(uint8_t*)0x7fff001fed2e = t588;
    *(uint8_t*)0x7fff001fed2d = t589;
    *(uint8_t*)0x7fff001fed2c = t590;
    *(uint8_t*)0x7fff001fed2b = t591;
    *(uint8_t*)0x7fff001fed2a = t592;
    *(uint8_t*)0x7fff001fed29 = t593;
    *(uint64_t*)0x7fff001fed28 = v3522;

    // 0x1417de524: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t594;
    *(uint8_t*)0x7fff001fed36 = t595;
    *(uint8_t*)0x7fff001fed35 = t596;
    *(uint8_t*)0x7fff001fed34 = t597;
    *(uint8_t*)0x7fff001fed33 = t598;
    *(uint8_t*)0x7fff001fed32 = t599;
    *(uint8_t*)0x7fff001fed31 = t600;
    *(uint64_t*)0x7fff001fed30 = v3628;

    // 0x1417de54e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t601;
    *(uint8_t*)0x7fff001fed3e = t602;
    *(uint8_t*)0x7fff001fed3d = t603;
    *(uint8_t*)0x7fff001fed3c = t604;
    *(uint8_t*)0x7fff001fed3b = t605;
    *(uint8_t*)0x7fff001fed3a = t606;
    *(uint8_t*)0x7fff001fed39 = t607;
    *(uint64_t*)0x7fff001fed38 = v3663;

    // 0x1417de558: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t608;
    *(uint8_t*)0x7fff001fed26 = t609;
    *(uint8_t*)0x7fff001fed25 = t610;
    *(uint8_t*)0x7fff001fed24 = t611;
    *(uint8_t*)0x7fff001fed23 = t612;
    *(uint8_t*)0x7fff001fed22 = t613;
    *(uint8_t*)0x7fff001fed21 = t614;
    *(uint64_t*)0x7fff001fed20 = v3678;

    // 0x1417de562: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t615;
    *(uint8_t*)0x7fff001fed46 = t616;
    *(uint8_t*)0x7fff001fed45 = t617;
    *(uint8_t*)0x7fff001fed44 = t618;
    *(uint8_t*)0x7fff001fed43 = t619;
    *(uint8_t*)0x7fff001fed42 = t620;
    *(uint8_t*)0x7fff001fed41 = t621;
    *(uint64_t*)0x7fff001fed40 = v3697;

    // 0x1417de56c: shr r15d, 0x13
    *(bytes<0>*)<sym> = t622;

    // 0x1417de573: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417de579: cmp edi, ebx
    *(bytes<0>*)<sym> = v3599;

    // 0x1417de57f: sub r15d, edx
    *(bytes<0>*)<sym> = t623;

    // 0x1417de582: shl r15d, 0x13
    *(bytes<0>*)<sym> = t624;

    // 0x1417de586: or r15d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x1417de5bc: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3838;

    // 0x1417de5cd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc25112223924fa9c;

    // 0x1417de64a: mov dword ptr [rax + r11], r15d
    *(uint8_t*)0x7fff001fed13 = t626;
    *(uint8_t*)0x7fff001fed12 = t627;
    *(uint8_t*)0x7fff001fed11 = t628;
    *(uint8_t*)0x7fff001fed10 = t629;
    *(uint32_t*)0x7fff001fed10 = v3787;

    // 0x1417de65c: lea r10d, [rcx + r13]
    *(bytes<0>*)<sym> = t630;

    // 0x1417de684: and ebx, edi
    *(bytes<0>*)<sym> = t631;

    // 0x1417de686: and r10d, edi
    *(bytes<0>*)<sym> = t631;

    // 0x1417de69d: add eax, r15d
    *(bytes<0>*)<sym> = t632;

    // 0x1417de6a3: cmp r11d, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x1417de6ad: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417de6b4: add eax, r13d
    *(bytes<0>*)<sym> = t634;

    // 0x1417de6b9: and ebx, edi
    *(bytes<0>*)<sym> = t635;

    // 0x1417de6c0: and edi, eax
    *(bytes<0>*)<sym> = t636;

    // 0x1417de6ec: cmp r9d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x1417de6f2: add r15d, r13d
    *(bytes<0>*)<sym> = t638;

    // 0x1417de6f8: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t639;

    // 0x1417de703: and r9d, r13d
    *(bytes<0>*)<sym> = t640;

    // 0x1417de706: or r9d, eax
    *(bytes<0>*)<sym> = t641;

    // 0x1417de70b: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417de717: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417de729: add edx, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x1417de72b: add edx, r9d
    *(bytes<0>*)<sym> = t643;

    // 0x1417de744: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t644;
    *(uint8_t*)0x7fff001fed6e = t645;
    *(uint8_t*)0x7fff001fed6d = t646;
    *(uint8_t*)0x7fff001fed6c = t647;
    *(uint8_t*)0x7fff001fed6b = t648;
    *(uint8_t*)0x7fff001fed6a = t649;
    *(uint8_t*)0x7fff001fed69 = t650;
    *(uint64_t*)0x7fff001fed68 = v4431;

    // 0x1417de77e: mov qword ptr [r14 + rax], rcx
    *(uint8_t*)0x7fff001ff00f = t651;
    *(uint8_t*)0x7fff001ff00e = t652;
    *(uint8_t*)0x7fff001ff00d = t653;
    *(uint8_t*)0x7fff001ff00c = t654;
    *(uint8_t*)0x7fff001ff00b = t655;
    *(uint8_t*)0x7fff001ff00a = t656;
    *(uint8_t*)0x7fff001ff009 = t657;
    *(uint64_t*)0x7fff001ff008 = v4490;

    // 0x1417de8ad: cmp r9, rcx
    *(bytes<0>*)<sym> = t658;

    // 0x1417de8b3: and eax, esi
    *(bytes<0>*)<sym> = t659;

    // 0x1417de8ea: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t660;
    *(uint8_t*)0x7fff001fee1e = t661;
    *(uint8_t*)0x7fff001fee1d = t662;
    *(uint8_t*)0x7fff001fee1c = t663;
    *(uint8_t*)0x7fff001fee1b = t664;
    *(uint8_t*)0x7fff001fee1a = t665;
    *(uint8_t*)0x7fff001fee19 = t666;
    *(uint64_t*)0x7fff001fee18 = v4922;

    // 0x1417de9e1: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5202;

    // 0x1417dea2b: cmp r9, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x1417dea38: movzx ecx, dl
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x1417dea3b: and r13d, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x1417dea6d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t671;
    *(uint8_t*)0x7fff001fee26 = t672;
    *(uint8_t*)0x7fff001fee25 = t673;
    *(uint8_t*)0x7fff001fee24 = t674;
    *(uint8_t*)0x7fff001fee23 = t675;
    *(uint8_t*)0x7fff001fee22 = t676;
    *(uint8_t*)0x7fff001fee21 = t677;
    *(uint64_t*)0x7fff001fee20 = v5370;

    // 0x1417deb54: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5636;

    // 0x1417deb9d: cmp r11, rcx
    *(bytes<0>*)<sym> = t678;

    // 0x1417debe2: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t679;
    *(uint8_t*)0x7fff001fedde = t680;
    *(uint8_t*)0x7fff001feddd = t681;
    *(uint8_t*)0x7fff001feddc = t682;
    *(uint8_t*)0x7fff001feddb = t683;
    *(uint8_t*)0x7fff001fedda = t684;
    *(uint8_t*)0x7fff001fedd9 = t685;
    *(uint64_t*)0x7fff001fedd8 = v5803;

    // 0x1417dec09: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5750;

    // 0x1417dec2c: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t686;
    *(uint8_t*)0x7fff001fee0e = t687;
    *(uint8_t*)0x7fff001fee0d = t688;
    *(uint8_t*)0x7fff001fee0c = t689;
    *(uint8_t*)0x7fff001fee0b = t690;
    *(uint8_t*)0x7fff001fee0a = t691;
    *(uint8_t*)0x7fff001fee09 = t692;
    *(uint64_t*)0x7fff001fee08 = v5916;

    // 0x1417dec3e: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t693;
    *(uint8_t*)0x7fff001fee16 = t694;
    *(uint8_t*)0x7fff001fee15 = t695;
    *(uint8_t*)0x7fff001fee14 = t696;
    *(uint8_t*)0x7fff001fee13 = t697;
    *(uint8_t*)0x7fff001fee12 = t698;
    *(uint8_t*)0x7fff001fee11 = t699;
    *(uint64_t*)0x7fff001fee10 = v5312;

    // 0x1417dec4c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t700;
    *(uint8_t*)0x7fff001fedce = t701;
    *(uint8_t*)0x7fff001fedcd = t702;
    *(uint8_t*)0x7fff001fedcc = t703;
    *(uint8_t*)0x7fff001fedcb = t704;
    *(uint8_t*)0x7fff001fedca = t705;
    *(uint8_t*)0x7fff001fedc9 = t706;
    *(uint64_t*)0x7fff001fedc8 = v5964;

    // 0x1417dec8f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t707;
    *(uint8_t*)0x7fff001fedd6 = t708;
    *(uint8_t*)0x7fff001fedd5 = t709;
    *(uint8_t*)0x7fff001fedd4 = t710;
    *(uint8_t*)0x7fff001fedd3 = t711;
    *(uint8_t*)0x7fff001fedd2 = t712;
    *(uint8_t*)0x7fff001fedd1 = t713;
    *(uint64_t*)0x7fff001fedd0 = v6054;

    // 0x1417decfe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t714;
    *(uint8_t*)0x7fff001fed86 = t715;
    *(uint8_t*)0x7fff001fed85 = t716;
    *(uint8_t*)0x7fff001fed84 = t717;
    *(uint8_t*)0x7fff001fed83 = t718;
    *(uint8_t*)0x7fff001fed82 = t719;
    *(uint8_t*)0x7fff001fed81 = t720;
    *(uint64_t*)0x7fff001fed80 = v6151;

    // 0x1417ded17: mov ecx, r8d
    *(bytes<0>*)<sym> = t721;

    // 0x1417ded1a: and ecx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x1417ded1c: add ecx, ecx
    *(bytes<0>*)<sym> = t723;

    // 0x1417ded1e: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t724;

    // 0x1417ded27: and edi, ebx
    *(bytes<0>*)<sym> = t725;

    // 0x1417ded29: neg ecx
    *(bytes<0>*)<sym> = t726;

    // 0x1417ded2b: add r14d, ecx
    *(bytes<0>*)<sym> = t727;

    // 0x1417ded2e: add r14d, 0x1a394caa
    *(bytes<0>*)<sym> = t728;

    // 0x1417ded35: and r14d, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x1417ded46: and r12d, 0x978f65e
    *(bytes<0>*)<sym> = t730;

    // 0x1417ded4f: cmp edi, eax
    *(bytes<0>*)<sym> = t731;

    // 0x1417ded57: cmp r14d, edi
    *(bytes<0>*)<sym> = t732;

    // 0x1417ded5d: add ecx, esi
    *(bytes<0>*)<sym> = t733;

    // 0x1417ded64: add eax, ecx
    *(bytes<0>*)<sym> = t734;

    // 0x1417ded68: and edi, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x1417ded6a: sub eax, r12d
    *(bytes<0>*)<sym> = t736;

    // 0x1417ded6d: sub eax, edx
    *(bytes<0>*)<sym> = t737;

    // 0x1417ded6f: and ebx, eax
    *(bytes<0>*)<sym> = t738;

    // 0x1417ded7f: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t739;

    // 0x1417ded90: cmp edi, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x1417ded98: or r12d, edx
    *(bytes<0>*)<sym> = t741;

    // 0x1417deda2: cmp ebx, edi
    *(bytes<0>*)<sym> = t742;

    // 0x1417dedaf: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t743;
    *(uint8_t*)0x7fff001fee46 = t744;
    *(uint8_t*)0x7fff001fee45 = t745;
    *(uint8_t*)0x7fff001fee44 = t746;
    *(uint8_t*)0x7fff001fee43 = t747;
    *(uint8_t*)0x7fff001fee42 = t748;
    *(uint8_t*)0x7fff001fee41 = t749;
    *(uint64_t*)0x7fff001fee40 = v6459;

    // 0x1417dedb5: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t750;
    *(uint8_t*)0x7fff001fee4e = t751;
    *(uint8_t*)0x7fff001fee4d = t752;
    *(uint8_t*)0x7fff001fee4c = t753;
    *(uint8_t*)0x7fff001fee4b = t754;
    *(uint8_t*)0x7fff001fee4a = t755;
    *(uint8_t*)0x7fff001fee49 = t756;
    *(uint64_t*)0x7fff001fee48 = v6044;

    // 0x1417dedd4: movzx ecx, cl
    *(bytes<0>*)<sym> = t757;
    *(bytes<0>*)<sym> = t758;

    // 0x1417dee22: mov qword ptr [rsi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t759;
    *(uint8_t*)0x7fff001fee76 = t760;
    *(uint8_t*)0x7fff001fee75 = t761;
    *(uint8_t*)0x7fff001fee74 = t762;
    *(uint8_t*)0x7fff001fee73 = t763;
    *(uint8_t*)0x7fff001fee72 = t764;
    *(uint8_t*)0x7fff001fee71 = t765;
    *(uint64_t*)0x7fff001fee70 = v6627;

    // 0x1417def0d: mov qword ptr [rbx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t766;
    *(uint8_t*)0x7fff001fee96 = t767;
    *(uint8_t*)0x7fff001fee95 = t768;
    *(uint8_t*)0x7fff001fee94 = t769;
    *(uint8_t*)0x7fff001fee93 = t770;
    *(uint8_t*)0x7fff001fee92 = t771;
    *(uint8_t*)0x7fff001fee91 = t772;
    *(uint64_t*)0x7fff001fee90 = v6888;

    // 0x1417def52: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t773;
    *(uint8_t*)0x7fff001fee26 = t774;
    *(uint8_t*)0x7fff001fee25 = t775;
    *(uint8_t*)0x7fff001fee24 = t776;
    *(uint8_t*)0x7fff001fee23 = t777;
    *(uint8_t*)0x7fff001fee22 = t778;
    *(uint8_t*)0x7fff001fee21 = t779;
    *(uint64_t*)0x7fff001fee20 = v6959;

    // 0x1417def63: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0xbb;
    *(uint8_t*)0x7fff001fee2e = 0x2d;
    *(uint8_t*)0x7fff001fee2d = 0x5a;
    *(uint8_t*)0x7fff001fee2c = 0xb7;
    *(uint8_t*)0x7fff001fee2b = 0xe9;
    *(uint8_t*)0x7fff001fee2a = 0xf1;
    *(uint8_t*)0x7fff001fee29 = 0xf;
    *(uint64_t*)0x7fff001fee28 = v6976;

    // 0x1417defb0: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t780;
    *(uint8_t*)0x7fff001fedee = t781;
    *(uint8_t*)0x7fff001feded = t782;
    *(uint8_t*)0x7fff001fedec = t783;
    *(uint8_t*)0x7fff001fedeb = t784;
    *(uint8_t*)0x7fff001fedea = t785;
    *(uint8_t*)0x7fff001fede9 = t786;
    *(uint64_t*)0x7fff001fede8 = v7069;

    // 0x1417defcb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t787;
    *(uint8_t*)0x7fff001fedf6 = t788;
    *(uint8_t*)0x7fff001fedf5 = t789;
    *(uint8_t*)0x7fff001fedf4 = t790;
    *(uint8_t*)0x7fff001fedf3 = t791;
    *(uint8_t*)0x7fff001fedf2 = t792;
    *(uint8_t*)0x7fff001fedf1 = t793;
    *(uint64_t*)0x7fff001fedf0 = v7104;

    // 0x1417defe3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t794;
    *(uint8_t*)0x7fff001fedfe = t795;
    *(uint8_t*)0x7fff001fedfd = t796;
    *(uint8_t*)0x7fff001fedfc = t797;
    *(uint8_t*)0x7fff001fedfb = t798;
    *(uint8_t*)0x7fff001fedfa = t799;
    *(uint8_t*)0x7fff001fedf9 = t800;
    *(uint64_t*)0x7fff001fedf8 = v7137;

    // 0x1417deffe: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7172;

    // 0x1417df035: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7231;

    // 0x1417df03d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7246;

    // 0x1417df052: mov qword ptr [rdi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t801;
    *(uint8_t*)0x7fff001fef2e = t802;
    *(uint8_t*)0x7fff001fef2d = t803;
    *(uint8_t*)0x7fff001fef2c = t804;
    *(uint8_t*)0x7fff001fef2b = t805;
    *(uint8_t*)0x7fff001fef2a = t806;
    *(uint8_t*)0x7fff001fef29 = t807;
    *(uint64_t*)0x7fff001fef28 = v7272;

    // 0x1417df0f5: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t808;
    *(uint8_t*)0x7fff001fef36 = t809;
    *(uint8_t*)0x7fff001fef35 = t810;
    *(uint8_t*)0x7fff001fef34 = t811;
    *(uint8_t*)0x7fff001fef33 = t812;
    *(uint8_t*)0x7fff001fef32 = t813;
    *(uint8_t*)0x7fff001fef31 = t814;
    *(uint64_t*)0x7fff001fef30 = v7457;

    // 0x1417df11b: mov qword ptr [rdi + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t815;
    *(uint8_t*)0x7fff001fef46 = t816;
    *(uint8_t*)0x7fff001fef45 = t817;
    *(uint8_t*)0x7fff001fef44 = t818;
    *(uint8_t*)0x7fff001fef43 = t819;
    *(uint8_t*)0x7fff001fef42 = t820;
    *(uint8_t*)0x7fff001fef41 = t821;
    *(uint64_t*)0x7fff001fef40 = v7506;

    // 0x1417df1ad: mov qword ptr [rdi + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7669;

    // 0x1417df23f: mov qword ptr [rdi + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t822;
    *(uint8_t*)0x7fff001fef66 = t823;
    *(uint8_t*)0x7fff001fef65 = t824;
    *(uint8_t*)0x7fff001fef64 = t825;
    *(uint8_t*)0x7fff001fef63 = t826;
    *(uint8_t*)0x7fff001fef62 = t827;
    *(uint8_t*)0x7fff001fef61 = t828;
    *(uint64_t*)0x7fff001fef60 = v7832;

    // 0x1417df2dc: mov qword ptr [rdi + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7999;

    // 0x1417df2ea: mov qword ptr [rdi + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t829;
    *(uint8_t*)0x7fff001fef96 = t830;
    *(uint8_t*)0x7fff001fef95 = t831;
    *(uint8_t*)0x7fff001fef94 = t832;
    *(uint8_t*)0x7fff001fef93 = t833;
    *(uint8_t*)0x7fff001fef92 = t834;
    *(uint8_t*)0x7fff001fef91 = t835;
    *(uint64_t*)0x7fff001fef90 = v8018;

    // 0x1417df345: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t836;
    *(uint8_t*)0x7fff001fefb6 = t837;
    *(uint8_t*)0x7fff001fefb5 = t838;
    *(uint8_t*)0x7fff001fefb4 = t839;
    *(uint8_t*)0x7fff001fefb3 = t840;
    *(uint8_t*)0x7fff001fefb2 = t841;
    *(uint8_t*)0x7fff001fefb1 = t842;
    *(uint64_t*)0x7fff001fefb0 = v8109;

    // 0x1417df361: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t843;
    *(uint8_t*)0x7fff001fefde = t844;
    *(uint8_t*)0x7fff001fefdd = t845;
    *(uint8_t*)0x7fff001fefdc = t846;
    *(uint8_t*)0x7fff001fefdb = t847;
    *(uint8_t*)0x7fff001fefda = t848;
    *(uint8_t*)0x7fff001fefd9 = t849;
    *(uint64_t*)0x7fff001fefd8 = v8146;

    // 0x1417df36c: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xbb;
    *(uint8_t*)0x7fff001fefe6 = 0x2d;
    *(uint8_t*)0x7fff001fefe5 = 0x5a;
    *(uint8_t*)0x7fff001fefe4 = 0xb7;
    *(uint8_t*)0x7fff001fefe3 = 0xe9;
    *(uint8_t*)0x7fff001fefe2 = 0xf1;
    *(uint8_t*)0x7fff001fefe1 = 0xf;
    *(uint64_t*)0x7fff001fefe0 = v8165;

    // 0x140439569: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x95;
    *(uint64_t*)0x7fff001fee38 = 0x14043956e;

    // 0x140439576: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x14043957a;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;
```
