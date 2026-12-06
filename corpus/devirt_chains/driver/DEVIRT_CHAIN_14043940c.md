# Devirtualized pseudocode — chain driver_14043940c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043940c` |
| seed | `0xb0cbe0a362145365` |
| insns_emulated | `4000` |
| expected_insns | `1393` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1317 |
| raw mem_writes | 6362 |
| stmts after lifting | 2673 |
| constant-only writes before fold | 1185 |
| constant-only writes after fold  | 1185 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 635 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff120
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13e4
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2805)
    t2 = zext<?>(v2812)
    t3 = zext<?>(v2817)
    t4 = zext<?>(v2832)
    t5 = (v2808 >> 0x1e)
    t6 = zext<?>(v2849)
    t7 = zext<?>(v2863)
    t8 = zext<?>(v2888)
    t9 = zext<?>(v2891)
   t10 = zext<?>(v2904)
   t11 = (v2892 << 0x1e)
   t12 = (v2833 | v2912)
   t13 = (v2810 >> 0x3c)
   t14 = zext<?>(v2952)
   t15 = concat(extract<63:8>(v2953), (extract<7:0>(v2926) + zext<?>(v2946)))
   t16 = zext<?>(v2964)
   t17 = (v2965 << 0x3c)
   t18 = (v2919 & v2974)
   t19 = (v2976 | v2967)
   t20 = (v3036 - v2983)
   t21 = (v3107 - v2983)
   t22 = (v3115 - v3048)
   t23 = (v3131 + v3123)
   t24 = (v2983 + v3048)
   t25 = (v3141 + v3149)
   t26 = (v3038 - v3048)
   t27 = (v3202 - v3149)
   t28 = (v3222 ^ v3220)
   t29 = (v3224 * v3220)
   t30 = (v3235 >> 0x3c)
   t31 = (v3244 >> 0x20)
   t32 = (v3246 >> (zext<64>(extract<7:0>(v3237)) & 0x3f))
   t33 = (v3253 ^ v3231)
   t34 = (v3271 ^ v3269)
   t35 = (v3273 * v3269)
   t36 = (v3284 >> 0x3c)
   t37 = (v3293 >> 0x20)
   t38 = (v3295 >> (zext<64>(extract<7:0>(v3286)) & 0x3f))
   t39 = (v3267 * v3220)
   t40 = (v3302 ^ v3280)
   t41 = (v3313 * v3269)
   t42 = (v3320 ^ v3309)
   t43 = (v3333 ^ v3331)
   t44 = (v3335 * v3331)
   t45 = (v3346 >> 0x3c)
   t46 = (v3355 >> 0x20)
   t47 = (v3357 >> (zext<64>(extract<7:0>(v3348)) & 0x3f))
   t48 = (v3371 ^ v3324)
   t49 = (v3364 ^ v3342)
   t50 = (v3380 * v3331)
   t51 = (v3387 ^ v3309)
   t52 = (v3409 ^ v3391)
   t53 = (v3433 - v3218)
   t54 = (v3454 + v3218)
   t55 = (v3411 | v3373)
   t56 = concat(0x0, ((v3491 == 1) ? 0x1 : 0x0))
   t57 = (v3497 ^ v3495)
   t58 = (v3499 * v3495)
   t59 = (v3510 >> 0x3c)
   t60 = (v3521 >> 0x20)
   t61 = (v3523 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t62 = (v3530 ^ v3506)
   t63 = (v3537 * v3495)
   t64 = (v3544 ^ v3309)
   t65 = concat(0x0, ((v3563 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v3569)
   t67 = (v3588 * v3570)
   t68 = (v3590 + v2390)
   t69 = zext<?>(v3617)
   t70 = zext<?>(v3626)
   t71 = zext<?>(v3644)
   t72 = (v3645 << 0x1e)
   t73 = (v3627 | v3655)
   t74 = zext<?>(v3669)
   t75 = concat(extract<63:8>(v3685), (extract<7:0>(v3685) + zext<?>(v3679)))
   t76 = zext<?>(v3696)
   t77 = (v3697 << 0x3c)
   t78 = (v3662 & v3706)
   t79 = (v3708 | v3699)
   t80 = (v3722 - v3715)
   t81 = (v3747 - v3715)
   t82 = (v3755 - v3734)
   t83 = (v3771 + v3763)
   t84 = (v3734 + v3715)
   t85 = (v3724 - v3734)
   t86 = (v3781 + v3791)
   t87 = (v3783 - v3791)
   t88 = zext<?>(v3817)
   t89 = zext<?>(v3820)
   t90 = zext<?>(v3849)
   t91 = zext<?>(v3860)
   t92 = (v3868 >> 0x1e)
   t93 = zext<?>(v3888)
   t94 = zext<?>(v3891)
   t95 = concat(0x0, (((~(v3928) & ~(v3932)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v3936)
   t97 = zext<?>(v3945)
   t98 = (v3946 << 0x1e)
   t99 = (v3861 | v3956)
  t100 = (v3815 >> 0x3c)
  t101 = concat(0x0, (0xc + extract<7:0>(v3970)))
  t102 = zext<?>(v3994)
  t103 = concat(extract<63:8>(v3892), (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0))
  t104 = concat(extract<63:8>(v3937), ((v4145 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, ((((~(v3928) & ~(v3932)) == 1) ? 0x1 : 0x0) & ((v4145 == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, (((((~(v3928) & ~(v3932)) == 1) ? 0x1 : 0x0) & ((v4145 == 1) ? 0x1 : 0x0)) | (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, ((((((~(v3928) & ~(v3932)) == 1) ? 0x1 : 0x0) & ((v4145 == 1) ? 0x1 : 0x0)) | (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0)) + (0xc + extract<7:0>(v3970))))
  t108 = zext<?>(v4172)
  t109 = (v4173 << 0x3c)
  t110 = (v3963 & v4182)
  t111 = (v4184 | v4175)
  t112 = (v4209 - v4191)
  t113 = (v4219 + v4191)
  t114 = zext<?>(v4597)
  t115 = zext<?>(v4602)
  t116 = concat(0x0, ((v4619 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v4629)
  t118 = (v4632 << 0x1e)
  t119 = (v4603 | v4634)
  t120 = concat(extract<63:8>(v3892), ((v4653 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (((v4619 == 1) ? 0x1 : 0x0) & ((v4653 == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, ((((v4619 == 1) ? 0x1 : 0x0) & ((v4653 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4664)))
  t123 = zext<?>(v4675)
  t124 = (v4676 << 0x3c)
  t125 = (v4641 & v4182)
  t126 = (v4685 | v4678)
  t127 = (v4701 - v4692)
  t128 = (v4728 - v4692)
  t129 = (v4736 - v4715)
  t130 = (v4752 + v4744)
  t131 = (v4692 + v4715)
  t132 = (v4703 - v4715)
  t133 = (v4762 + v4780)
  t134 = (v4770 - v4780)
  t135 = zext<?>(v4815)
  t136 = zext<?>(v4824)
  t137 = zext<?>(v4837)
  t138 = zext<?>(v4853)
  t139 = zext<?>(v4858)
  t140 = zext<?>(v4874)
  t141 = zext<?>(v4883)
  t142 = (v4875 << 0x1e)
  t143 = (v4859 | v4891)
  t144 = concat(extract<63:8>(v4913), (extract<7:0>(v4913) + zext<?>(v4907)))
  t145 = (v4898 & v4182)
  t146 = zext<?>(v4931)
  t147 = (v4932 << 0x3c)
  t148 = (v4923 | v4934)
  t149 = (v4948 - v4941)
  t150 = concat(extract<63:8>(v4960), 0x0)
  t151 = (v5103 & v5099)
  t152 = (0x10 + v5101)
  t153 = (v5112 & v5099)
  t154 = (v5101 >> 0x27)
  t155 = zext<?>(v5136)
  t156 = (v5137 << 0x27)
  t157 = (v5114 - v4950)
  t158 = (v5152 + v5145)
  t159 = (v5174 - v5168)
  t160 = (v5190 + v5168)
  t161 = (v5194 + v2782)
  t162 = (v5202 + 0xffffffffffffffa8)
  t163 = -(v5194)
  t164 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t165 = (v5275 >> 0x27)
  t166 = (v5321 & v5099)
  t167 = (v5351 & v5099)
  t168 = zext<?>(v5368)
  t169 = zext<?>(v5371)
  t170 = zext<?>(v5388)
  t171 = (v5343 + v5405)
  t172 = (v5407 & v5099)
  t173 = zext<?>(v5432)
  t174 = -(v5441)
  t175 = (v5443 & v5099)
  t176 = -(v5224)
  t177 = (v5458 & v5099)
  t178 = zext<?>(v5484)
  t179 = zext<?>(v5492)
  t180 = zext<?>(v5508)
  t181 = zext<?>(v5525)
  t182 = zext<?>(v5534)
  t183 = zext<?>(v5556)
  t184 = zext<?>(v5564)
  t185 = concat(extract<63:8>(v5572), (extract<7:0>(v5492) & extract<7:0>(v5564)))
  t186 = concat(extract<63:8>(v5572), ((extract<7:0>(v5492) & extract<7:0>(v5564)) ^ extract<7:0>(v5492)))
  t187 = (v5397 << 0x27)
  t188 = (v5588 | v5353)
  t189 = (v5604 ^ v5602)
  t190 = (v5606 * v5602)
  t191 = (v5617 >> 0x3c)
  t192 = (v5626 >> 0x20)
  t193 = (v5628 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
  t194 = (v5644 ^ v5642)
  t195 = (v5646 * v5642)
  t196 = (v5657 >> 0x3c)
  t197 = (v5666 >> 0x20)
  t198 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
  t199 = (v5635 ^ v5613)
  t200 = (v5682 * v5602)
  t201 = (v5675 ^ v5653)
  t202 = (v5693 * v5642)
  t203 = (v5689 ^ v5700)
  t204 = (v5711 ^ v5704)
  t205 = (v5722 ^ v5720)
  t206 = (v5724 * v5720)
  t207 = (v5735 >> 0x3c)
  t208 = (v5744 >> 0x20)
  t209 = (v5746 >> (zext<64>(extract<7:0>(v5737)) & 0x3f))
  t210 = (v5753 ^ v5731)
  t211 = (v5760 * v5720)
  t212 = (v5767 ^ v5700)
  t213 = (v5778 ^ v5771)
  t214 = (v5780 | v5713)
  t215 = (v5595 ^ v5794)
  t216 = (v5796 * v5794)
  t217 = (v5807 >> 0x3c)
  t218 = (v5816 >> 0x20)
  t219 = (v5818 >> (zext<64>(extract<7:0>(v5809)) & 0x3f))
  t220 = (v5825 ^ v5803)
  t221 = (v5832 * v5794)
  t222 = (v5839 ^ v5700)
  t223 = (v5850 ^ v5843)
  t224 = (v5852 | v5787)
  t225 = concat(extract<63:8>(v5572), ~(((extract<7:0>(v5492) & extract<7:0>(v5564)) ^ extract<7:0>(v5492))))
  t226 = concat(extract<63:8>(v5859), ((v5864 == 0) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v5859), (((v5864 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5492) & extract<7:0>(v5564)) ^ extract<7:0>(v5492)))))
  t228 = concat(extract<63:8>(v5565), (extract<7:0>(v5564) & (((v5864 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5492) & extract<7:0>(v5564)) ^ extract<7:0>(v5492))))))
  t229 = concat(extract<63:8>(v5565), ((extract<7:0>(v5564) & (((v5864 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5492) & extract<7:0>(v5564)) ^ extract<7:0>(v5492))))) ^ (((v5864 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5492) & extract<7:0>(v5564)) ^ extract<7:0>(v5492))))))
  t230 = (v5985 ^ v5983)
  t231 = (v5987 * v5983)
  t232 = (v5998 >> 0x3c)
  t233 = (v6007 >> 0x20)
  t234 = (v6009 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
  t235 = (v6016 ^ v5994)
  t236 = (v6023 * v5983)
  t237 = (v6030 ^ v3309)
  t238 = (v6041 + v6034)
  t239 = (v6043 * v3570)
  t240 = (v6077 - v6051)
  t241 = (v6087 + v6051)
  t242 = (v6375 - v6091)
  t243 = zext<?>(v6396)
  t244 = zext<?>(v6399)
  t245 = zext<?>(v6410)
  t246 = zext<?>(v6420)
  t247 = zext<?>(v6429)
  t248 = zext<?>(v6444)
  t249 = zext<?>(v6447)
  t250 = concat(extract<63:8>(v6448), (extract<7:0>(v6447) - (0xff + zext<?>(v6457))))
  t251 = concat(extract<63:8>(v6448), ((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473)))
  t252 = concat(extract<63:8>(v6448), -(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))))
  t253 = concat(extract<63:8>(v6448), (-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40))
  t254 = concat(extract<63:8>(v6448), ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6))
  t255 = zext<?>(v6509)
  t256 = zext<?>(v6512)
  t257 = concat(extract<63:8>(v6520), (extract<7:0>(v6512) & ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)))
  t258 = concat(extract<63:8>(v6520), ((extract<7:0>(v6512) & ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)) ^ ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)))
  t259 = zext<?>(v6537)
  t260 = (v6542 ^ v6540)
  t261 = (v6544 * v6540)
  t262 = (v6555 >> 0x3c)
  t263 = (v6564 >> 0x20)
  t264 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t265 = (v6573 ^ v6551)
  t266 = (v6589 ^ v6587)
  t267 = (v6591 * v6587)
  t268 = (v6602 >> 0x3c)
  t269 = (v6611 >> 0x20)
  t270 = (v6613 >> (zext<64>(extract<7:0>(v6604)) & 0x3f))
  t271 = (v6580 * v6540)
  t272 = (v6620 ^ v6598)
  t273 = (v6631 * v6587)
  t274 = (v6638 ^ v6627)
  t275 = (v6651 ^ v6649)
  t276 = (v6653 * v6649)
  t277 = (v6664 >> 0x3c)
  t278 = (v6673 >> 0x20)
  t279 = (v6675 >> (zext<64>(extract<7:0>(v6666)) & 0x3f))
  t280 = (v6689 ^ v6642)
  t281 = (v6682 ^ v6660)
  t282 = (v6698 * v6649)
  t283 = (v6705 ^ v6627)
  t284 = (v6716 ^ v6709)
  t285 = (v6718 | v6691)
  t286 = (v6538 ^ v6732)
  t287 = (v6734 * v6732)
  t288 = (v6745 >> 0x3c)
  t289 = (v6754 >> 0x20)
  t290 = (v6756 >> (zext<64>(extract<7:0>(v6747)) & 0x3f))
  t291 = (v6763 ^ v6741)
  t292 = (v6770 * v6732)
  t293 = (v6777 ^ v6627)
  t294 = (v6788 ^ v6781)
  t295 = (v6790 | v6725)
  t296 = concat(extract<63:8>(v6520), ~(((extract<7:0>(v6512) & ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)) ^ ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6))))
  t297 = concat(extract<63:8>(v6797), ((v6802 == 0) ? 0x1 : 0x0))
  t298 = concat(extract<63:8>(v6797), (((v6802 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6512) & ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)) ^ ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)))))
  t299 = concat(extract<63:8>(v6513), (extract<7:0>(v6512) & (((v6802 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6512) & ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)) ^ ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6))))))
  t300 = concat(extract<63:8>(v6513), ((extract<7:0>(v6512) & (((v6802 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6512) & ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)) ^ ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6))))) ^ (((v6802 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6512) & ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)) ^ ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6))))))
  t301 = zext<?>(v6830)
  t302 = zext<?>(v6877)
  t303 = (v6377 * v6878)
  t304 = (v6091 + v6960)
  t305 = (v6988 - v6975)
  t306 = -(v6975)
  t307 = (v7349 - v6091)
  t308 = (v7351 - v6960)
  t309 = (v7359 - v7019)
  t310 = (v7375 + v7367)
  t311 = (v6998 - v7389)
  t312 = (v7399 + v7391)
  t313 = (v7787 - v6091)
  t314 = (v7789 - v7797)
  t315 = (v7799 - v7019)
  t316 = (v7831 + v7823)
  t317 = (v6091 + v4023)
  t318 = (v7841 + v7797)
  t319 = (v7849 + v7389)
  t320 = (v7873 + v7865)
  t321 = (v7918 * v7914)
  t322 = (v7924 * v7914)
  t323 = (v7920 + v7912)
  t324 = (v7938 * v7912)
  t325 = (v7940 + v7926)
  t326 = (v7944 * v7952)
  t327 = (v7930 + v7954)
  t328 = (v7926 - v7954)
  t329 = (v8001 - v7912)
  t330 = (v7993 + v8003)
  t331 = (v8019 * v7912)
  t332 = (v7958 + v8036)
  t333 = (v7966 - v8036)
  t334 = (v8021 + v8059)
  t335 = (v8113 * v8115)
  t336 = (v8123 * v8115)
  t337 = (v8131 * v8129)
  t338 = (v8133 + v8117)
  t339 = (v8125 * v8111)
  t340 = (v8149 * v8115)
  t341 = (v8151 + v8145)
  t342 = (v8137 + v8163)
  t343 = (v8145 - v8163)
  t344 = (v8183 * v8129)
  t345 = (v8189 * v8115)
  t346 = (v8185 + v8175)
  t347 = (v8196 + v4088)
  t348 = (v8208 + v8175)
  t349 = (v8224 * v7952)
  t350 = (v8167 + v8226)
  t351 = (v8216 - v8226)
  t352 = (v8200 - v8226)
  t353 = (v8230 + v8254)
  t354 = (v8246 - v8254)
  t355 = (v8321 * v8323)
  t356 = (v8329 * v8323)
  t357 = (v8335 + v8331)
  t358 = (v8337 * v8121)
  t359 = (v8325 + v8345)
  t360 = (v8331 - v8345)
  t361 = (v8397 + v8357)
  t362 = (v8349 + v8417)
  t363 = (v8403 + v8357)
  t364 = (v8429 - v8417)
  t365 = (v8447 + v8357)
  t366 = (v8357 + v8384)
  t367 = (v8459 - v8417)
  t368 = (v8451 - v8417)
  t369 = (v8437 * v8477)
  t370 = (v8421 + v8479)
  t371 = (v8461 - v8479)
  t372 = (v8469 - v8479)
  t373 = (v8483 + v8525)
  t374 = (v8499 - v8525)
  t375 = (v8572 - v8576)
  t376 = (v8586 + v8578)
  t377 = (v8602 - v8576)
  t378 = (v8606 - v8596)
  t379 = (v8622 + v8614)
  t380 = (v8624 * v8477)
  t381 = (v8632 + v8596)
  t382 = (v8576 + v8636)
  t383 = -(v8636)
  t384 = (v8667 + v8644)
  t385 = (v8690 - v8570)
  t386 = (v8692 - v8683)
  t387 = (v8710 + v8708)
  t388 = concat(extract<63:8>(v8708), 0x0)
  t389 = zext<?>(v8753)
  t390 = concat(extract<63:8>(v8103), 0x1)
  t391 = concat(extract<63:8>(v8103), 0x0)
  t392 = concat(extract<63:8>(v8894), 0x0)
  t393 = (v8925 | v8932)
  t394 = (v8941 * v8900)
  t395 = (v8943 + v8892)
  t396 = (v8960 * v8932)
  t397 = (v8966 * v8932)
  t398 = (v9017 << 0x27)
  t399 = (v9019 + v5466)
  t400 = (v9034 * v9026)
  t401 = (v9066 + v9036)
  t402 = (v9074 * v9104)
  t403 = (v9096 - v9106)
  t404 = (v9122 + v9106)
  t405 = (v9130 + v9118)
  t406 = (v9170 | v9104)
  t407 = (v9184 * v9177)
  t408 = (v9190 + v9186)
  t409 = (v9192 * v4088)
  t410 = zext<?>(v9248)
  t411 = (v9238 * v9249)
  t412 = (v9256 + v9226)
  t413 = (v9268 * v9260)
  t414 = (v9274 * v9260)
  t415 = (v9270 - v9280)
  t416 = (v9276 - v9280)
  t417 = (v9343 * v8898)
  t418 = (v9349 * v4114)
  t419 = (v9355 - v8962)
  t420 = (v9351 + v9357)
  t421 = (v8962 + v9377)
  t422 = (v9345 + v9381)
  t423 = (v8958 - v9381)
  t424 = (v9407 + v9373)
  t425 = (v9414 - v9377)
  t426 = (v9430 * v9104)
  t427 = (v9422 - v9432)
  t428 = (v9444 + v9436)
  t429 = (v9389 + v9432)
  t430 = (v9397 - v9432)
  t431 = (v9458 + v9454)
  t432 = (v9466 - v9454)
  t433 = (v9531 * v9104)
  t434 = (v9525 - v9539)
  t435 = (v9515 + v9543)
  t436 = (v9573 + v9565)
  t437 = (v9543 + v7769)
  t438 = (v9611 + v9603)
  t439 = (v9627 + v9539)
  t440 = (v9659 + v9651)
  t441 = (v9692 + v8968)
  t442 = (v8968 - v9702)
  t443 = (v9714 + v9706)
  t444 = (v9716 * v9104)
  t445 = (v9706 - v9724)
  t446 = (v9736 + v9728)
  t447 = (v9728 - v9746)
  t448 = (v9750 + v9758)
  t449 = (v9774 + v9766)
  t450 = (v9788 + v9758)
  t451 = (v9702 + v3594)
  t452 = (v9808 + v9724)
  t453 = (v9816 + v9746)
  t454 = (v9856 + v9848)
  t455 = (v9858 + v7889)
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
  t540 = extract<63:56>(v2792)
  t541 = extract<55:48>(v2792)
  t542 = extract<47:40>(v2792)
  t543 = extract<39:32>(v2792)
  t544 = extract<31:24>(v2792)
  t545 = extract<23:16>(v2792)
  t546 = extract<15:8>(v2792)
  t547 = extract<31:0>((0x60 + v2792))
  t548 = extract<31:0>(v2792)
  t549 = (v2812 & 0x3fffffff)
  t550 = extract<31:24>(v2817)
  t551 = extract<23:16>(v2817)
  t552 = extract<15:8>(v2817)
  t553 = (v2805 & 0x3fffffff)
  t554 = extract<31:0>(v2842)
  t555 = extract<63:56>(v2842)
  t556 = extract<55:48>(v2842)
  t557 = extract<47:40>(v2842)
  t558 = extract<39:32>(v2842)
  t559 = extract<31:24>(v2842)
  t560 = extract<23:16>(v2842)
  t561 = extract<15:8>(v2842)
  t562 = (v2849 & 0x3fffffff)
  t563 = extract<31:24>(v2863)
  t564 = extract<23:16>(v2863)
  t565 = extract<15:8>(v2863)
  t566 = (v2832 - v2817)
  t567 = (v2888 + zext<?>(v2882))
  t568 = (v2891 & 0x3fffffff)
  t569 = extract<63:56>(v2926)
  t570 = extract<55:48>(v2926)
  t571 = extract<47:40>(v2926)
  t572 = extract<39:32>(v2926)
  t573 = extract<31:24>(v2926)
  t574 = extract<23:16>(v2926)
  t575 = extract<15:8>(v2926)
  t576 = (v2904 - v2863)
  t577 = extract<31:0>(v2926)
  t578 = (extract<7:0>(v2926) + zext<?>(v2946))
  t579 = zext<?>(v2963)
  t580 = extract<63:56>(v3153)
  t581 = extract<55:48>(v3153)
  t582 = extract<47:40>(v3153)
  t583 = extract<39:32>(v3153)
  t584 = extract<31:24>(v3153)
  t585 = extract<23:16>(v3153)
  t586 = extract<15:8>(v3153)
  t587 = extract<63:56>(v3309)
  t588 = extract<55:48>(v3309)
  t589 = extract<47:40>(v3309)
  t590 = extract<39:32>(v3309)
  t591 = extract<31:24>(v3309)
  t592 = extract<23:16>(v3309)
  t593 = extract<15:8>(v3309)
  t594 = extract<63:56>(v3433)
  t595 = extract<55:48>(v3433)
  t596 = extract<47:40>(v3433)
  t597 = extract<39:32>(v3433)
  t598 = extract<31:24>(v3433)
  t599 = extract<23:16>(v3433)
  t600 = extract<15:8>(v3433)
  t601 = (v3548 - v3555)
  t602 = (extract<31:0>(v3567) & extract<31:0>(v3493))
  t603 = extract<63:56>(v3570)
  t604 = extract<55:48>(v3570)
  t605 = extract<47:40>(v3570)
  t606 = extract<39:32>(v3570)
  t607 = extract<31:24>(v3569)
  t608 = extract<23:16>(v3569)
  t609 = extract<15:8>(v3569)
  t610 = extract<63:56>(v3594)
  t611 = extract<55:48>(v3594)
  t612 = extract<47:40>(v3594)
  t613 = extract<39:32>(v3594)
  t614 = extract<31:24>(v3594)
  t615 = extract<23:16>(v3594)
  t616 = extract<15:8>(v3594)
  t617 = (extract<31:0>(v3615) + 0x70)
  t618 = (v3617 & 0x3fffffff)
  t619 = (v3626 - v2817)
  t620 = (extract<31:0>(v3642) + zext<?>(v3636))
  t621 = (v3644 & 0x3fffffff)
  t622 = (v3669 - v2863)
  t623 = (extract<7:0>(v3685) + zext<?>(v3679))
  t624 = zext<?>(v3695)
  t625 = extract<31:0>(v3815)
  t626 = (v3817 & 0x3fffffff)
  t627 = (extract<31:0>(v3477) + 0xd7f62c00)
  t628 = (v3849 & 0x3fffffff)
  t629 = extract<63:56>(v3815)
  t630 = extract<55:48>(v3815)
  t631 = extract<47:40>(v3815)
  t632 = extract<39:32>(v3815)
  t633 = extract<31:24>(v3815)
  t634 = extract<23:16>(v3815)
  t635 = extract<15:8>(v3815)
  t636 = extract<31:0>(v3881)
  t637 = (v3888 & 0x3fffffff)
  t638 = (v3820 - v3860)
  t639 = (0x23324c1f + extract<31:0>(v3934))
  t640 = (extract<31:0>(v3881) + v3936)
  t641 = (v3945 & 0x3fffffff)
  t642 = (v3891 - v3994)
  t643 = extract<63:56>(v4036)
  t644 = extract<55:48>(v4036)
  t645 = extract<47:40>(v4036)
  t646 = extract<39:32>(v4036)
  t647 = extract<31:24>(v4036)
  t648 = extract<23:16>(v4036)
  t649 = extract<15:8>(v4036)
  t650 = extract<63:56>(v4049)
  t651 = extract<55:48>(v4049)
  t652 = extract<47:40>(v4049)
  t653 = extract<39:32>(v4049)
  t654 = extract<31:24>(v4049)
  t655 = extract<23:16>(v4049)
  t656 = extract<15:8>(v4049)
  t657 = extract<63:56>(v4062)
  t658 = extract<55:48>(v4062)
  t659 = extract<47:40>(v4062)
  t660 = extract<39:32>(v4062)
  t661 = extract<31:24>(v4062)
  t662 = extract<23:16>(v4062)
  t663 = extract<15:8>(v4062)
  t664 = extract<63:56>(v4088)
  t665 = extract<55:48>(v4088)
  t666 = extract<47:40>(v4088)
  t667 = extract<39:32>(v4088)
  t668 = extract<31:24>(v4088)
  t669 = extract<23:16>(v4088)
  t670 = extract<15:8>(v4088)
  t671 = extract<63:56>(v4101)
  t672 = extract<55:48>(v4101)
  t673 = extract<47:40>(v4101)
  t674 = extract<39:32>(v4101)
  t675 = extract<31:24>(v4101)
  t676 = extract<23:16>(v4101)
  t677 = extract<15:8>(v4101)
  t678 = extract<63:56>(v4114)
  t679 = extract<55:48>(v4114)
  t680 = extract<47:40>(v4114)
  t681 = extract<39:32>(v4114)
  t682 = extract<31:24>(v4114)
  t683 = extract<23:16>(v4114)
  t684 = extract<15:8>(v4114)
  t685 = extract<63:56>(v3469)
  t686 = extract<55:48>(v3469)
  t687 = extract<47:40>(v3469)
  t688 = extract<39:32>(v3469)
  t689 = extract<31:24>(v3469)
  t690 = extract<23:16>(v3469)
  t691 = extract<15:8>(v3469)
  t692 = (v3936 & 0x3fffffff)
  t693 = ((((((~(v3928) & ~(v3932)) == 1) ? 0x1 : 0x0) & ((v4145 == 1) ? 0x1 : 0x0)) | (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0)) + (0xc + extract<7:0>(v3970)))
  t694 = zext<?>(v4171)
  t695 = extract<63:56>(v4191)
  t696 = extract<55:48>(v4191)
  t697 = extract<47:40>(v4191)
  t698 = extract<39:32>(v4191)
  t699 = extract<31:24>(v4191)
  t700 = extract<23:16>(v4191)
  t701 = extract<15:8>(v4191)
  t702 = extract<63:56>(v4223)
  t703 = extract<55:48>(v4223)
  t704 = extract<47:40>(v4223)
  t705 = extract<39:32>(v4223)
  t706 = extract<31:24>(v4223)
  t707 = extract<23:16>(v4223)
  t708 = extract<15:8>(v4223)
  t709 = extract<31:0>((0x68 + v4595))
  t710 = (v4597 & 0x3fffffff)
  t711 = (v4602 - 0x68)
  t712 = extract<31:0>((v4625 + v4627))
  t713 = (v4629 & 0x3fffffff)
  t714 = ((((v4619 == 1) ? 0x1 : 0x0) & ((v4653 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4664))
  t715 = zext<?>(v4674)
  t716 = (0x31e4a3b5 - extract<31:0>(v4813))
  t717 = (v4815 + 0xce1b5ccb)
  t718 = (v4824 + extract<31:0>(v4813))
  t719 = extract<31:24>(v4837)
  t720 = extract<23:16>(v4837)
  t721 = extract<15:8>(v4837)
  t722 = extract<7:0>(v4837)
  t723 = extract<31:0>((0x80 + v4595))
  t724 = (v4853 & 0x3fffffff)
  t725 = (v4858 - v2817)
  t726 = (extract<31:0>(v4627) + zext<?>(v4868))
  t727 = (0x3fffffff & v4874)
  t728 = (v4883 - v2863)
  t729 = (extract<7:0>(v4913) + zext<?>(v4907))
  t730 = zext<?>(v4930)
  t731 = (v5114 - v5105)
  t732 = (extract<31:0>(v5121) + zext<?>(v5130))
  t733 = (v5353 - v5323)
  t734 = extract<31:0>(v5277)
  t735 = (v5368 + zext<?>(v5362))
  t736 = ((v5371 + 0xffffffff) + 0x1)
  t737 = (v5415 - v5405)
  t738 = (v5388 + zext<?>(v5424))
  t739 = extract<63:56>(v5466)
  t740 = extract<55:48>(v5466)
  t741 = extract<47:40>(v5466)
  t742 = extract<39:32>(v5466)
  t743 = extract<31:24>(v5466)
  t744 = extract<23:16>(v5466)
  t745 = extract<15:8>(v5466)
  t746 = (v5432 >> 0x18)
  t747 = (v5484 & 0x1)
  t748 = zext<?>(v5502)
  t749 = (v5451 - 0x1)
  t750 = ((v5508 + 0xffffffff) + zext<?>(v5519))
  t751 = (v5525 - extract<31:0>(v5277))
  t752 = extract<63:56>(v5535)
  t753 = extract<55:48>(v5535)
  t754 = extract<47:40>(v5535)
  t755 = extract<39:32>(v5535)
  t756 = extract<31:24>(v5534)
  t757 = extract<23:16>(v5534)
  t758 = extract<15:8>(v5534)
  t759 = (v5534 >> 0x18)
  t760 = (v5556 & 0x1)
  t761 = ((extract<7:0>(v5564) & (((v5864 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5492) & extract<7:0>(v5564)) ^ extract<7:0>(v5492))))) ^ (((v5864 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5492) & extract<7:0>(v5564)) ^ extract<7:0>(v5492)))))
  t762 = extract<31:0>(v6394)
  t763 = -(v6396)
  t764 = (v6399 & 0x1ff)
  t765 = (0x2 - extract<31:0>(v6394))
  t766 = (v6420 & 0x1ff)
  t767 = (v6444 >> 0x9)
  t768 = (extract<15:0>(v6410) - 0x1)
  t769 = (extract<15:0>(v6429) - extract<15:0>(v6410))
  t770 = (v6509 >> 0xf)
  t771 = extract<15:0>(v6394)
  t772 = zext<?>(v6536)
  t773 = ((extract<7:0>(v6512) & (((v6802 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6512) & ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)) ^ ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6))))) ^ (((v6802 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6512) & ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)) ^ ((-(((extract<7:0>(v6447) - (0xff + zext<?>(v6457))) - zext<?>(v6473))) & 0x40) >> 0x6)))))
  t774 = zext<?>(v6829)
  t775 = (0x1 & v6830)
  t776 = extract<63:56>(v6878)
  t777 = extract<55:48>(v6878)
  t778 = extract<47:40>(v6878)
  t779 = extract<39:32>(v6878)
  t780 = extract<31:24>(v6877)
  t781 = extract<23:16>(v6877)
  t782 = extract<15:8>(v6877)
  t783 = extract<63:56>(v6960)
  t784 = extract<55:48>(v6960)
  t785 = extract<47:40>(v6960)
  t786 = extract<39:32>(v6960)
  t787 = extract<31:24>(v6960)
  t788 = extract<23:16>(v6960)
  t789 = extract<15:8>(v6960)
  t790 = extract<63:56>(v7889)
  t791 = extract<55:48>(v7889)
  t792 = extract<47:40>(v7889)
  t793 = extract<39:32>(v7889)
  t794 = extract<31:24>(v7889)
  t795 = extract<23:16>(v7889)
  t796 = extract<15:8>(v7889)
  t797 = concat(0x0, 0x0, 0x0, v5894)
  t798 = extract<63:56>(v8754)
  t799 = extract<55:48>(v8754)
  t800 = extract<47:40>(v8754)
  t801 = extract<39:32>(v8754)
  t802 = extract<63:56>(v8769)
  t803 = extract<55:48>(v8769)
  t804 = extract<47:40>(v8769)
  t805 = extract<39:32>(v8769)
  t806 = extract<31:24>(v8769)
  t807 = extract<23:16>(v8769)
  t808 = extract<15:8>(v8769)
  t809 = extract<63:56>(v8103)
  t810 = extract<55:48>(v8103)
  t811 = extract<47:40>(v8103)
  t812 = extract<39:32>(v8103)
  t813 = extract<31:24>(v8103)
  t814 = extract<23:16>(v8103)
  t815 = extract<15:8>(v8103)
  t816 = extract<63:56>(v8313)
  t817 = extract<55:48>(v8313)
  t818 = extract<47:40>(v8313)
  t819 = extract<39:32>(v8313)
  t820 = extract<31:24>(v8313)
  t821 = extract<23:16>(v8313)
  t822 = extract<15:8>(v8313)
  t823 = extract<63:56>(v8560)
  t824 = extract<55:48>(v8560)
  t825 = extract<47:40>(v8560)
  t826 = extract<39:32>(v8560)
  t827 = extract<31:24>(v8560)
  t828 = extract<23:16>(v8560)
  t829 = extract<15:8>(v8560)
  t830 = extract<63:56>(v8671)
  t831 = extract<55:48>(v8671)
  t832 = extract<47:40>(v8671)
  t833 = extract<39:32>(v8671)
  t834 = extract<31:24>(v8671)
  t835 = extract<23:16>(v8671)
  t836 = extract<15:8>(v8671)
  t837 = extract<63:56>(v8894)
  t838 = extract<55:48>(v8894)
  t839 = extract<47:40>(v8894)
  t840 = extract<39:32>(v8894)
  t841 = extract<31:24>(v8894)
  t842 = extract<23:16>(v8894)
  t843 = extract<15:8>(v8894)
  t844 = extract<63:56>(v8943)
  t845 = extract<55:48>(v8943)
  t846 = extract<47:40>(v8943)
  t847 = extract<39:32>(v8943)
  t848 = extract<31:24>(v8943)
  t849 = extract<23:16>(v8943)
  t850 = extract<15:8>(v8943)
  t851 = extract<63:56>(v9138)
  t852 = extract<55:48>(v9138)
  t853 = extract<47:40>(v9138)
  t854 = extract<39:32>(v9138)
  t855 = extract<31:24>(v9138)
  t856 = extract<23:16>(v9138)
  t857 = extract<15:8>(v9138)
  t858 = extract<63:56>(v9200)
  t859 = extract<55:48>(v9200)
  t860 = extract<47:40>(v9200)
  t861 = extract<39:32>(v9200)
  t862 = extract<31:24>(v9200)
  t863 = extract<23:16>(v9200)
  t864 = extract<15:8>(v9200)
  t865 = (v8753 >> 0x1f)
  t866 = extract<63:56>(v9324)
  t867 = extract<55:48>(v9324)
  t868 = extract<47:40>(v9324)
  t869 = extract<39:32>(v9324)
  t870 = extract<31:24>(v9324)
  t871 = extract<23:16>(v9324)
  t872 = extract<15:8>(v9324)
  t873 = extract<63:56>(v9494)
  t874 = extract<55:48>(v9494)
  t875 = extract<47:40>(v9494)
  t876 = extract<39:32>(v9494)
  t877 = extract<31:24>(v9494)
  t878 = extract<23:16>(v9494)
  t879 = extract<15:8>(v9494)
  t880 = extract<63:56>(v9673)
  t881 = extract<55:48>(v9673)
  t882 = extract<47:40>(v9673)
  t883 = extract<39:32>(v9673)
  t884 = extract<31:24>(v9673)
  t885 = extract<23:16>(v9673)
  t886 = extract<15:8>(v9673)
  t887 = extract<7:0>(v9934)
  t888 = (0x2 * extract<7:0>(v9934))
  t889 = (0x3 * extract<7:0>(v9934))
  t890 = (0x4 * extract<7:0>(v9934))
  t891 = (0x5 * extract<7:0>(v9934))
  t892 = (0x6 * extract<7:0>(v9934))
  t893 = (0x7 * extract<7:0>(v9934))
  t894 = (0x8 * extract<7:0>(v9934))
  t895 = (0x9 * extract<7:0>(v9934))
  t896 = (0xa * extract<7:0>(v9934))
  t897 = (0xb * extract<7:0>(v9934))
  t898 = (0xc * extract<7:0>(v9934))
  t899 = (0xd * extract<7:0>(v9934))
  t900 = (0xe * extract<7:0>(v9934))
  t901 = (0xf * extract<7:0>(v9934))
  t902 = (0x10 * extract<7:0>(v9934))
  t903 = (0x11 * extract<7:0>(v9934))
  t904 = (0x12 * extract<7:0>(v9934))
  t905 = (0x13 * extract<7:0>(v9934))
  t906 = (0x14 * extract<7:0>(v9934))
  t907 = (0x15 * extract<7:0>(v9934))
  t908 = (0x16 * extract<7:0>(v9934))
  t909 = (0x17 * extract<7:0>(v9934))
  t910 = (0x18 * extract<7:0>(v9934))
  t911 = (0x19 * extract<7:0>(v9934))
  t912 = (0x1a * extract<7:0>(v9934))
  t913 = (0x1b * extract<7:0>(v9934))
  t914 = (0x1c * extract<7:0>(v9934))
  t915 = (0x1d * extract<7:0>(v9934))
  t916 = (0x1e * extract<7:0>(v9934))
  t917 = (0x1f * extract<7:0>(v9934))
  t918 = (0x20 * extract<7:0>(v9934))
  t919 = (0x21 * extract<7:0>(v9934))
  t920 = (0x22 * extract<7:0>(v9934))
  t921 = (0x23 * extract<7:0>(v9934))
  t922 = (0x24 * extract<7:0>(v9934))
  t923 = (0x25 * extract<7:0>(v9934))
  t924 = (0x26 * extract<7:0>(v9934))
  t925 = (0x27 * extract<7:0>(v9934))
  t926 = (0x28 * extract<7:0>(v9934))
  t927 = (0x29 * extract<7:0>(v9934))
  t928 = (0x2a * extract<7:0>(v9934))
  t929 = (0x2b * extract<7:0>(v9934))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401660b5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417447fc: mov rbp, rsp
    rbp = v2770;

    // 0x141744806: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14174480f: lea ecx, [rax + 0x60]
    rcx = t1;

    // 0x141744812: mov rdx, rax
    rdx = v2792;

    // 0x141744815: mov rdi, rax
    rdi = v2792;

    // 0x141744818: mov esi, eax
    rsi = t2;

    // 0x14174481f: and esi, eax
    rsi = t3;

    // 0x141744824: and ecx, eax
    rcx = t4;

    // 0x14174482c: shr rdx, 0x1e
    rdx = t5;

    // 0x141744830: mov eax, edx
    rax = t6;

    // 0x141744836: and eax, r13d
    rax = t7;

    // 0x141744839: mov ebx, eax
    rbx = t7;

    // 0x141744840: mov eax, edx
    rax = t8;

    // 0x141744842: adc eax, 0
    rax = t9;

    // 0x141744845: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14174484d: mov edx, eax
    rdx = t9;

    // 0x14174484f: and edx, r13d
    rdx = t10;

    // 0x141744852: shl rax, 0x1e
    rax = t11;

    // 0x141744856: or rcx, rax
    rcx = t12;

    // 0x141744859: shr rdi, 0x3c
    rdi = t13;

    // 0x141744863: mov eax, edi
    rax = t14;

    // 0x141744865: adc al, 0
    rax = t15;

    // 0x141744867: movzx eax, al
    rax = t16;

    // 0x14174486a: shl rax, 0x3c
    rax = t17;

    // 0x141744878: and rcx, rdx
    rcx = t18;

    // 0x14174487b: or rcx, rax
    rcx = t19;

    // 0x141744888: mov rbx, rsi
    rbx = v2900;

    // 0x1417448af: sub r14, rcx
    r14 = t20;

    // 0x1417448b2: mov rax, r14
    rax = v3038;

    // 0x1417448b5: imul rax, rdx
    rax = v3046;

    // 0x1417448eb: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1417448fa: sub rdx, rcx
    rdx = t21;

    // 0x1417448fd: sub rdx, rax
    rdx = t22;

    // 0x14174490a: add rsi, rdx
    rsi = t23;

    // 0x14174490d: add rcx, rax
    rcx = t24;

    // 0x141744910: imul rsi, r10
    rsi = v3133;

    // 0x141744914: add rcx, rsi
    rcx = t25;

    // 0x141744936: sub r14, rax
    r14 = t26;

    // 0x141744939: sub r14, rsi
    r14 = t27;

    // 0x14174493c: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x14174494e: mov rdx, r8
    rdx = v3218;

    // 0x141744951: xor rdx, rax
    rdx = t28;

    // 0x141744954: imul rdx, rax
    rdx = t29;

    // 0x141744958: mov rcx, rdx
    rcx = v3231;

    // 0x14174495b: shr rcx, 0x3c
    rcx = t30;

    // 0x14174495f: mov rsi, rdx
    rsi = v3231;

    // 0x141744962: shr rsi, 0x20
    rsi = t31;

    // 0x141744966: shr rsi, cl
    rsi = t32;

    // 0x141744969: xor rsi, rdx
    rsi = t33;

    // 0x14174496c: mov r9, rsi
    r9 = v3260;

    // 0x141744979: mov r15, r8
    r15 = v3218;

    // 0x14174497c: xor r15, rsi
    r15 = t34;

    // 0x14174497f: imul r15, rsi
    r15 = t35;

    // 0x141744983: mov rcx, r15
    rcx = v3280;

    // 0x141744986: shr rcx, 0x3c
    rcx = t36;

    // 0x14174498a: mov rdx, r15
    rdx = v3280;

    // 0x14174498d: shr rdx, 0x20
    rdx = t37;

    // 0x141744991: shr rdx, cl
    rdx = t38;

    // 0x141744994: imul r9, rax
    r9 = t39;

    // 0x141744998: xor rdx, r15
    rdx = t40;

    // 0x14174499b: imul rdx, rsi
    rdx = t41;

    // 0x14174499f: xor rdx, r9
    rdx = t42;

    // 0x1417449ac: mov rsi, r8
    rsi = v3218;

    // 0x1417449af: xor rsi, rax
    rsi = t43;

    // 0x1417449b2: imul rsi, rax
    rsi = t44;

    // 0x1417449b6: mov rcx, rsi
    rcx = v3342;

    // 0x1417449b9: shr rcx, 0x3c
    rcx = t45;

    // 0x1417449bd: mov r15, rsi
    r15 = v3342;

    // 0x1417449c0: shr r15, 0x20
    r15 = t46;

    // 0x1417449c4: shr r15, cl
    r15 = t47;

    // 0x1417449d1: xor rcx, rdx
    rcx = t48;

    // 0x1417449d4: xor r15, rsi
    r15 = t49;

    // 0x1417449d7: imul r15, rax
    r15 = t50;

    // 0x1417449db: xor r15, r9
    r15 = t51;

    // 0x1417449ef: xor rdx, r15
    rdx = t52;

    // 0x1417449fa: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x141744a06: sub r15, r8
    r15 = t53;

    // 0x141744a09: imul r15, r10
    r15 = v3446;

    // 0x141744a11: add r15, r8
    r15 = t54;

    // 0x141744a14: mov rdi, r8
    rdi = v3218;

    // 0x141744a19: or rdx, rcx
    rdx = t55;

    // 0x141744a1c: sete al
    rax = t56;

    // 0x141744a29: mov rsi, r8
    rsi = v3218;

    // 0x141744a2c: xor rsi, rdx
    rsi = t57;

    // 0x141744a2f: imul rsi, rdx
    rsi = t58;

    // 0x141744a33: mov rcx, rsi
    rcx = v3506;

    // 0x141744a36: shr rcx, 0x3c
    rcx = t59;

    // 0x141744a3a: mov r8, r12
    r8 = v2673;

    // 0x141744a3d: mov r12, rsi
    r12 = v3506;

    // 0x141744a40: shr r12, 0x20
    r12 = t60;

    // 0x141744a44: shr r12, cl
    r12 = t61;

    // 0x141744a47: xor r12, rsi
    r12 = t62;

    // 0x141744a4a: imul r12, rdx
    r12 = t63;

    // 0x141744a4e: xor r12, r9
    r12 = t64;

    // 0x141744a63: sete cl
    rcx = t65;

    // 0x141744a66: and ecx, eax
    rcx = t66;

    // 0x141744a79: imul rax, rcx
    rax = t67;

    // 0x141744a7d: add rax, qword ptr [r8 + 0xc0]
    rax = t68;

    // 0x141744a84: mov r9, r8
    r9 = v3519;

    // 0x141744a8e: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x141744a92: add eax, 0x70
    rax = t69;

    // 0x141744a95: and eax, r13d
    rax = t70;

    // 0x141744a9b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2842;

    // 0x141744a9f: adc ecx, 0
    rcx = t71;

    // 0x141744aa2: mov edx, ecx
    rdx = t71;

    // 0x141744aa4: shl rcx, 0x1e
    rcx = t72;

    // 0x141744aa8: or rax, rcx
    rax = t73;

    // 0x141744aab: and edx, r13d
    rdx = t74;

    // 0x141744ab1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2926;

    // 0x141744ab5: adc cl, 0
    rcx = t75;

    // 0x141744ab8: movzx ecx, cl
    rcx = t76;

    // 0x141744abb: shl rcx, 0x3c
    rcx = t77;

    // 0x141744ac9: and rax, rdx
    rax = t78;

    // 0x141744acc: or rax, rcx
    rax = t79;

    // 0x141744ad3: sub r8, rax
    r8 = t80;

    // 0x141744ad6: mov rdx, r8
    rdx = v3724;

    // 0x141744ad9: imul rdx, qword ptr [rbp - 0x18]
    rdx = v3732;

    // 0x141744aef: sub rsi, rax
    rsi = t81;

    // 0x141744af2: sub rsi, rdx
    rsi = t82;

    // 0x141744aff: add rcx, rsi
    rcx = t83;

    // 0x141744b02: lea r12, [rdx + rax]
    r12 = t84;

    // 0x141744b06: sub r8, rdx
    r8 = t85;

    // 0x141744b09: imul rcx, r10
    rcx = v3773;

    // 0x141744b0d: add r12, rcx
    r12 = t86;

    // 0x141744b10: sub r8, rcx
    r8 = t87;

    // 0x141744b17: mov r11, rdi
    r11 = v3477;

    // 0x141744b1a: mov ecx, r11d
    rcx = t88;

    // 0x141744b1d: and ecx, r13d
    rcx = t89;

    // 0x141744b24: mov r13, r9
    r13 = v3602;

    // 0x141744b39: add edi, r10d
    rdi = t90;

    // 0x141744b41: and edi, edx
    rdi = t91;

    // 0x141744b43: mov r9, r11
    r9 = v3815;

    // 0x141744b4d: shr r9, 0x1e
    r9 = t92;

    // 0x141744b51: mov ebx, r9d
    rbx = t93;

    // 0x141744b54: and ebx, edx
    rbx = t94;

    // 0x141744b56: mov rdx, r10
    rdx = v3845;

    // 0x141744b68: seta al
    rax = t95;

    // 0x141744b6b: add edx, eax
    rdx = t96;

    // 0x141744b6d: add r9d, edx
    r9 = t97;

    // 0x141744b70: mov esi, r9d
    rsi = t97;

    // 0x141744b73: shl r9, 0x1e
    r9 = t98;

    // 0x141744b77: or rdi, r9
    rdi = t99;

    // 0x141744b7a: shr r11, 0x3c
    r11 = t100;

    // 0x141744b82: add r10b, r11b
    r10 = t101;

    // 0x141744b8b: and esi, r9d
    rsi = t102;

    // 0x141744b90: seta bl
    rbx = t103;

    // 0x141744b9a: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x141744ba5: mov rsi, qword ptr [r13 + 8]
    rsi = v2048;

    // 0x141744bb0: mov rsi, qword ptr [r13 + 0x30]
    rsi = v2050;

    // 0x141744bbb: mov rsi, qword ptr [r13 + 0xe8]
    rsi = v2051;

    // 0x141744bc9: mov rsi, qword ptr [r13 + 0xf0]
    rsi = v2406;

    // 0x141744bd7: mov rsi, qword ptr [r13 + 0x150]
    rsi = v2403;

    // 0x141744be5: mov rsi, qword ptr [r13 + 0x158]
    rsi = v2059;

    // 0x141744bf3: mov rsi, qword ptr [r13 + 0x170]
    rsi = v2049;

    // 0x141744c01: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3153;

    // 0x141744c12: sete dl
    rdx = t104;

    // 0x141744c15: and al, dl
    rax = t105;

    // 0x141744c17: or al, bl
    rax = t106;

    // 0x141744c19: add al, r10b
    rax = t107;

    // 0x141744c1c: movzx eax, al
    rax = t108;

    // 0x141744c1f: shl rax, 0x3c
    rax = t109;

    // 0x141744c2d: and rdi, r13
    rdi = t110;

    // 0x141744c30: or rdi, rax
    rdi = t111;

    // 0x141744c3a: mov rax, qword ptr [rbp - 0x48]
    rax = v3433;

    // 0x141744c3e: sub rax, rdi
    rax = t112;

    // 0x141744c41: imul rax, qword ptr [rbp - 0x20]
    rax = v4211;

    // 0x141744c46: add rax, rdi
    rax = t113;

    // 0x141744c57: mov r12, qword ptr [rbp - 0x50]
    r12 = v2992;

    // 0x141744c62: mov rdx, r8
    rdx = v4253;

    // 0x141744c65: mov r10, qword ptr [rbp - 0x38]
    r10 = v3094;

    // 0x141744c6c: mov rcx, rdx
    rcx = v4259;

    // 0x141744c82: mov r9, qword ptr [rbp - 0x30]
    r9 = v3200;

    // 0x141744c90: mov rdi, rcx
    rdi = v4298;

    // 0x141744c96: add rax, rsi
    rax = v4306;

    // 0x141744cc2: mov rcx, rdx
    rcx = v4259;

    // 0x141744cdc: add rax, rsi
    rax = v4381;

    // 0x141744d08: mov rcx, rdx
    rcx = v4259;

    // 0x141744d2d: add rax, rsi
    rax = v4478;

    // 0x141744d59: mov rcx, rdx
    rcx = v4259;

    // 0x141744d73: add rax, rsi
    rax = v4553;

    // 0x141744d92: mov r14, qword ptr [rbp - 0x40]
    r14 = v2792;

    // 0x141744d96: lea ecx, [r14 + 0x68]
    rcx = t114;

    // 0x141744d9f: and ecx, eax
    rcx = t115;

    // 0x141744da6: setb al
    rax = t116;

    // 0x141744da9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2842;

    // 0x141744dad: lea esi, [rax + rdx]
    rsi = t117;

    // 0x141744db0: mov rdi, rsi
    rdi = v4630;

    // 0x141744db3: shl rdi, 0x1e
    rdi = t118;

    // 0x141744db7: or rcx, rdi
    rcx = t119;

    // 0x141744dc0: sete bl
    rbx = t120;

    // 0x141744dc3: and al, bl
    rax = t121;

    // 0x141744dc5: mov r15, qword ptr [rbp - 0x28]
    r15 = v2926;

    // 0x141744dc9: add al, r15b
    rax = t122;

    // 0x141744dcc: movzx eax, al
    rax = t123;

    // 0x141744dcf: shl rax, 0x3c
    rax = t124;

    // 0x141744dd3: and rcx, r13
    rcx = t125;

    // 0x141744dd6: or rcx, rax
    rcx = t126;

    // 0x141744dd9: mov rbx, r8
    rbx = v4253;

    // 0x141744ddc: mov rax, r8
    rax = v4253;

    // 0x141744ddf: sub rax, rcx
    rax = t127;

    // 0x141744de2: mov rsi, rax
    rsi = v4703;

    // 0x141744de5: mov r11, qword ptr [rbp - 0x18]
    r11 = v3023;

    // 0x141744de9: imul rsi, r11
    rsi = v4711;

    // 0x141744dfd: sub rdi, rcx
    rdi = t128;

    // 0x141744e00: sub rdi, rsi
    rdi = t129;

    // 0x141744e0d: add r8, rdi
    r8 = t130;

    // 0x141744e10: add rcx, rsi
    rcx = t131;

    // 0x141744e13: sub rax, rsi
    rax = t132;

    // 0x141744e16: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3083;

    // 0x141744e1a: imul r8, rdi
    r8 = v4754;

    // 0x141744e1e: add rcx, r8
    rcx = t133;

    // 0x141744e21: sub rax, r8
    rax = t134;

    // 0x141744e31: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4088;

    // 0x141744e38: sub esi, r9d
    rsi = t135;

    // 0x141744e3b: add esi, 0xce1b5ccb
    rsi = t136;

    // 0x141744e41: imul esi, edi
    rsi = t136;

    // 0x141744e44: add esi, r9d
    rsi = t137;

    // 0x141744e4a: lea ecx, [r14 + 0x80]
    rcx = t138;

    // 0x141744e56: and ecx, esi
    rcx = t139;

    // 0x141744e5b: adc edx, 0
    rdx = t140;

    // 0x141744e5e: and esi, edx
    rsi = t141;

    // 0x141744e60: shl rdx, 0x1e
    rdx = t142;

    // 0x141744e64: or rcx, rdx
    rcx = t143;

    // 0x141744e6a: mov rax, r15
    rax = v4664;

    // 0x141744e6d: adc al, 0
    rax = t144;

    // 0x141744e6f: and rcx, r13
    rcx = t145;

    // 0x141744e72: movzx eax, al
    rax = t146;

    // 0x141744e75: shl rax, 0x3c
    rax = t147;

    // 0x141744e79: or rcx, rax
    rcx = t148;

    // 0x141744e7c: mov rax, rbx
    rax = v4699;

    // 0x141744e7f: mov r9, rbx
    r9 = v4699;

    // 0x141744e82: sub rax, rcx
    rax = t149;

    // 0x141744e85: imul rax, r11
    rax = v4952;

    // 0x141744e89: mov r14, r11
    r14 = v4713;

    // 0x141744e8c: mov al, byte ptr [rax + rcx]
    rax = t150;

    // 0x141744e9f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4259;

    // 0x141744ea3: mov rcx, rdx
    rcx = v4981;

    // 0x141744ebf: mov rbx, rdi
    rbx = v4778;

    // 0x141744ec6: imul rsi, r8
    rsi = v4995;

    // 0x141744eda: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4075;

    // 0x141744ef2: mov rcx, rdx
    rcx = v4981;

    // 0x141744f05: imul rsi, r8
    rsi = v5065;

    // 0x141744f0c: mov r13, r10
    r13 = v4257;

    // 0x141744f2a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4101;

    // 0x141744f31: mov rax, rdi
    rax = v5101;

    // 0x141744f34: and rax, rcx
    rax = t151;

    // 0x141744f37: lea rsi, [rdi + 0x10]
    rsi = t152;

    // 0x141744f3b: and rsi, rcx
    rsi = t153;

    // 0x141744f3e: shr rdi, 0x27
    rdi = t154;

    // 0x141744f45: adc edi, 0
    rdi = t155;

    // 0x141744f48: shl rdi, 0x27
    rdi = t156;

    // 0x141744f4c: sub rsi, r9
    rsi = t157;

    // 0x141744f4f: add rsi, rdi
    rsi = t158;

    // 0x141744f52: imul rsi, r14
    rsi = v5160;

    // 0x141744f56: mov rax, qword ptr [rbp - 0x78]
    rax = v3828;

    // 0x141744f5d: sub rax, rsi
    rax = t159;

    // 0x141744f60: imul rax, rbx
    rax = v5182;

    // 0x141744f64: add rax, rsi
    rax = t160;

    // 0x141744f67: lea rsi, [rax + rbp]
    rsi = t161;

    // 0x141744f6b: add rsi, -0x58
    rsi = t162;

    // 0x141744f6f: neg rax
    rax = t163;

    // 0x141744f77: mov r14, qword ptr [rax + rsi]
    r14 = t164;

    // 0x141744f88: mov rsi, rdx
    rsi = v4981;

    // 0x141744f9b: imul rdi, r8
    rdi = v5247;

    // 0x141744fa5: mov r10, r14
    r10 = v5224;

    // 0x141744fa8: shr r10, 0x27
    r10 = t165;

    // 0x141744fac: mov r8, r11
    r8 = v5097;

    // 0x141744fb3: mov rsi, r8
    rsi = v5284;

    // 0x141744fb9: mov rdi, r8
    rdi = v5284;

    // 0x141744fbc: mov rbx, r8
    rbx = v5284;

    // 0x141744fc5: mov r8, r14
    r8 = v5224;

    // 0x141744fc8: and r8, rcx
    r8 = t166;

    // 0x141744fcb: mov r9, r14
    r9 = v5224;

    // 0x141744fd2: sub r9, rbx
    r9 = v5330;

    // 0x141744fd5: mov r15, r9
    r15 = v5343;

    // 0x141744fd8: and r15, rcx
    r15 = t167;

    // 0x141744fde: mov r8d, r10d
    r8 = t168;

    // 0x141744fe1: adc r8d, 0
    r8 = t169;

    // 0x141744fe9: adc r8d, -1
    r8 = t170;

    // 0x141744fed: sub r8d, r11d
    r8 = t170;

    // 0x141744ffa: add r9, rdi
    r9 = t171;

    // 0x141744ffd: and r9, rcx
    r9 = t172;

    // 0x141745003: mov edi, r8d
    rdi = t170;

    // 0x141745006: adc edi, 0
    rdi = t173;

    // 0x141745009: mov r9, r14
    r9 = v5224;

    // 0x14174500c: neg r9
    r9 = t174;

    // 0x14174500f: and r9, rcx
    r9 = t175;

    // 0x141745012: sub rbx, r14
    rbx = t176;

    // 0x141745015: and rbx, rcx
    rbx = t177;

    // 0x14174501c: shr edi, 0x18
    rdi = t178;

    // 0x14174501f: and edi, 1
    rdi = t179;

    // 0x141745025: adc r11d, 0
    r11 = t180;

    // 0x14174502d: adc r11d, -1
    r11 = t181;

    // 0x141745031: sub r11d, r10d
    r11 = t182;

    // 0x141745038: mov r10d, r11d
    r10 = t182;

    // 0x14174503b: shr r10d, 0x18
    r10 = t183;

    // 0x14174503f: and r10d, 1
    r10 = t184;

    // 0x141745043: mov r14d, edi
    r14 = t179;

    // 0x141745046: and r14b, r10b
    r14 = t185;

    // 0x141745049: xor r14b, dil
    r14 = t186;

    // 0x14174504c: shl r8, 0x27
    r8 = t187;

    // 0x141745050: or r8, r15
    r8 = t188;

    // 0x14174505d: mov rbx, r8
    rbx = v5595;

    // 0x141745060: xor rbx, rdi
    rbx = t189;

    // 0x141745063: imul rbx, rdi
    rbx = t190;

    // 0x141745067: mov rcx, rbx
    rcx = v5613;

    // 0x14174506a: shr rcx, 0x3c
    rcx = t191;

    // 0x14174506e: mov rsi, rbx
    rsi = v5613;

    // 0x141745071: shr rsi, 0x20
    rsi = t192;

    // 0x141745075: shr rsi, cl
    rsi = t193;

    // 0x141745082: mov r11, r8
    r11 = v5595;

    // 0x141745085: xor r11, r9
    r11 = t194;

    // 0x141745088: imul r11, r9
    r11 = t195;

    // 0x14174508c: mov rcx, r11
    rcx = v5653;

    // 0x14174508f: shr rcx, 0x3c
    rcx = t196;

    // 0x141745093: mov r15, r11
    r15 = v5653;

    // 0x141745096: shr r15, 0x20
    r15 = t197;

    // 0x14174509a: shr r15, cl
    r15 = t198;

    // 0x14174509d: xor rsi, rbx
    rsi = t199;

    // 0x1417450a0: imul rsi, rdi
    rsi = t200;

    // 0x1417450a4: xor r15, r11
    r15 = t201;

    // 0x1417450a7: imul r15, r9
    r15 = t202;

    // 0x1417450ab: xor rsi, r15
    rsi = t203;

    // 0x1417450b8: xor rdi, rsi
    rdi = t204;

    // 0x1417450c5: mov r9, r8
    r9 = v5595;

    // 0x1417450c8: xor r9, rsi
    r9 = t205;

    // 0x1417450cb: imul r9, rsi
    r9 = t206;

    // 0x1417450cf: mov rcx, r9
    rcx = v5731;

    // 0x1417450d2: shr rcx, 0x3c
    rcx = t207;

    // 0x1417450d6: mov r11, r9
    r11 = v5731;

    // 0x1417450d9: shr r11, 0x20
    r11 = t208;

    // 0x1417450dd: shr r11, cl
    r11 = t209;

    // 0x1417450e0: xor r11, r9
    r11 = t210;

    // 0x1417450e3: imul r11, rsi
    r11 = t211;

    // 0x1417450e7: xor r11, r15
    r11 = t212;

    // 0x1417450f4: xor rsi, r11
    rsi = t213;

    // 0x1417450f7: or rsi, rdi
    rsi = t214;

    // 0x141745104: xor r8, rdi
    r8 = t215;

    // 0x141745107: imul r8, rdi
    r8 = t216;

    // 0x14174510b: mov rcx, r8
    rcx = v5803;

    // 0x14174510e: shr rcx, 0x3c
    rcx = t217;

    // 0x141745112: mov r9, r8
    r9 = v5803;

    // 0x141745115: shr r9, 0x20
    r9 = t218;

    // 0x141745119: shr r9, cl
    r9 = t219;

    // 0x14174511c: xor r9, r8
    r9 = t220;

    // 0x14174511f: imul r9, rdi
    r9 = t221;

    // 0x141745123: xor r9, r15
    r9 = t222;

    // 0x141745130: xor rcx, r9
    rcx = t223;

    // 0x141745133: or rcx, rsi
    rcx = t224;

    // 0x141745136: not r14b
    r14 = t225;

    // 0x141745139: setne cl
    rcx = t226;

    // 0x14174513c: and cl, r14b
    rcx = t227;

    // 0x14174513f: and r10b, cl
    r10 = t228;

    // 0x141745142: xor r10b, cl
    r10 = t229;

    // 0x14174517b: add r8, rax
    r8 = v5928;

    // 0x1417451a2: mov r11, rax
    r11 = v5973;

    // 0x1417451af: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3815;

    // 0x1417451b6: xor rdi, rax
    rdi = t230;

    // 0x1417451b9: imul rdi, rax
    rdi = t231;

    // 0x1417451bd: mov rcx, rdi
    rcx = v5994;

    // 0x1417451c0: shr rcx, 0x3c
    rcx = t232;

    // 0x1417451c4: mov rdx, rdi
    rdx = v5994;

    // 0x1417451c7: shr rdx, 0x20
    rdx = t233;

    // 0x1417451cb: shr rdx, cl
    rdx = t234;

    // 0x1417451ce: xor rdx, rdi
    rdx = t235;

    // 0x1417451d1: imul rdx, rax
    rdx = t236;

    // 0x1417451d5: xor rdx, qword ptr [rbp - 0xa0]
    rdx = t237;

    // 0x1417451e6: add rcx, rdx
    rcx = t238;

    // 0x1417451e9: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t239;

    // 0x1417451f4: mov r12, qword ptr [rbp - 0x18]
    r12 = v3023;

    // 0x141745209: sub rbx, rcx
    rbx = t240;

    // 0x14174520c: imul rbx, rax
    rbx = v6079;

    // 0x141745210: add rbx, rcx
    rbx = t241;

    // 0x14174521d: mov rax, qword ptr [rbp - 0x78]
    rax = v3828;

    // 0x141745221: mov rdx, rax
    rdx = v6101;

    // 0x14174522b: mov rcx, rdx
    rcx = v6112;

    // 0x141745232: mov rsi, rdx
    rsi = v6112;

    // 0x141745249: mov r10, rax
    r10 = v6101;

    // 0x141745253: mov rcx, r10
    rcx = v6159;

    // 0x14174525a: mov rdx, r10
    rdx = v6159;

    // 0x14174527c: mov r9, rax
    r9 = v6101;

    // 0x141745286: mov rcx, r9
    rcx = v6221;

    // 0x14174528d: mov r10, r9
    r10 = v6221;

    // 0x1417452c8: mov r9, rax
    r9 = v6101;

    // 0x1417452d2: mov rcx, r9
    rcx = v6304;

    // 0x1417452d9: mov r10, r9
    r10 = v6304;

    // 0x141745310: sub r13, rbx
    r13 = t242;

    // 0x141745319: mov rax, qword ptr [rbp - 0x48]
    rax = v3433;

    // 0x14174531d: mov edx, eax
    rdx = t243;

    // 0x14174531f: neg edx
    rdx = t244;

    // 0x141745326: and edx, esi
    rdx = t245;

    // 0x14174532d: sub edi, eax
    rdi = t246;

    // 0x14174532f: and edi, esi
    rdi = t247;

    // 0x141745334: mov ecx, eax
    rcx = t248;

    // 0x141745336: shr ecx, 9
    rcx = t249;

    // 0x14174533d: sbb cl, 0xff
    rcx = t250;

    // 0x141745343: sbb cl, 0
    rcx = t251;

    // 0x141745346: neg cl
    rcx = t252;

    // 0x141745348: and cl, 0x40
    rcx = t253;

    // 0x14174534b: shr cl, 6
    rcx = t254;

    // 0x14174534e: mov edx, eax
    rdx = t255;

    // 0x141745350: shr edx, 0xf
    rdx = t256;

    // 0x141745353: mov esi, edx
    rsi = t256;

    // 0x141745355: and sil, cl
    rsi = t257;

    // 0x141745358: xor sil, cl
    rsi = t258;

    // 0x14174535b: movzx r9d, ax
    r9 = t259;

    // 0x141745369: mov r11, r9
    r11 = v6538;

    // 0x14174536c: xor r11, rdi
    r11 = t260;

    // 0x14174536f: imul r11, rdi
    r11 = t261;

    // 0x141745373: mov rcx, r11
    rcx = v6551;

    // 0x141745376: shr rcx, 0x3c
    rcx = t262;

    // 0x14174537a: mov r10, r11
    r10 = v6551;

    // 0x14174537d: shr r10, 0x20
    r10 = t263;

    // 0x141745381: shr r10, cl
    r10 = t264;

    // 0x141745384: xor r10, r11
    r10 = t265;

    // 0x141745391: mov r15, r9
    r15 = v6538;

    // 0x141745394: xor r15, r14
    r15 = t266;

    // 0x141745397: imul r15, r14
    r15 = t267;

    // 0x14174539b: mov rcx, r15
    rcx = v6598;

    // 0x14174539e: shr rcx, 0x3c
    rcx = t268;

    // 0x1417453a2: mov r11, r15
    r11 = v6598;

    // 0x1417453a5: shr r11, 0x20
    r11 = t269;

    // 0x1417453a9: shr r11, cl
    r11 = t270;

    // 0x1417453ac: imul r10, rdi
    r10 = t271;

    // 0x1417453b0: xor r11, r15
    r11 = t272;

    // 0x1417453b3: imul r11, r14
    r11 = t273;

    // 0x1417453b7: xor r11, r10
    r11 = t274;

    // 0x1417453c4: mov r14, r9
    r14 = v6538;

    // 0x1417453c7: xor r14, rdi
    r14 = t275;

    // 0x1417453ca: imul r14, rdi
    r14 = t276;

    // 0x1417453ce: mov rcx, r14
    rcx = v6660;

    // 0x1417453d1: shr rcx, 0x3c
    rcx = t277;

    // 0x1417453d5: mov r15, r14
    r15 = v6660;

    // 0x1417453d8: shr r15, 0x20
    r15 = t278;

    // 0x1417453dc: shr r15, cl
    r15 = t279;

    // 0x1417453e9: xor rcx, r11
    rcx = t280;

    // 0x1417453ec: xor r15, r14
    r15 = t281;

    // 0x1417453ef: imul r15, rdi
    r15 = t282;

    // 0x1417453f3: xor r15, r10
    r15 = t283;

    // 0x141745400: xor rdi, r15
    rdi = t284;

    // 0x141745403: or rdi, rcx
    rdi = t285;

    // 0x141745410: xor r9, r11
    r9 = t286;

    // 0x141745413: imul r9, r11
    r9 = t287;

    // 0x141745417: mov rcx, r9
    rcx = v6741;

    // 0x14174541a: shr rcx, 0x3c
    rcx = t288;

    // 0x14174541e: mov r14, r9
    r14 = v6741;

    // 0x141745421: shr r14, 0x20
    r14 = t289;

    // 0x141745425: shr r14, cl
    r14 = t290;

    // 0x141745428: xor r14, r9
    r14 = t291;

    // 0x14174542b: imul r14, r11
    r14 = t292;

    // 0x14174542f: xor r14, r10
    r14 = t293;

    // 0x14174543c: xor rcx, r14
    rcx = t294;

    // 0x14174543f: or rcx, rdi
    rcx = t295;

    // 0x141745442: not sil
    rsi = t296;

    // 0x141745445: setne cl
    rcx = t297;

    // 0x141745448: and cl, sil
    rcx = t298;

    // 0x14174544b: and dl, cl
    rdx = t299;

    // 0x14174544d: xor dl, cl
    rdx = t300;

    // 0x14174544f: movzx edx, dl
    rdx = t301;

    // 0x141745460: mov rax, qword ptr [rbp - 0xb8]
    rax = v4075;

    // 0x141745467: mov r9, rax
    r9 = v6837;

    // 0x14174546a: xor r9, rsi
    r9 = v6835;

    // 0x141745471: mov rcx, r9
    rcx = v6848;

    // 0x141745478: mov rdi, r9
    rdi = v6848;

    // 0x141745482: and r10d, edx
    r10 = t302;

    // 0x14174549a: mov r9, rax
    r9 = v6837;

    // 0x14174549d: mov r12, rax
    r12 = v6837;

    // 0x1417454a0: xor r9, rsi
    r9 = v6907;

    // 0x1417454a7: mov rcx, r9
    rcx = v6920;

    // 0x1417454ae: mov rdx, r9
    rdx = v6920;

    // 0x1417454bf: imul r13, r10
    r13 = t303;

    // 0x1417454c3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3083;

    // 0x1417454cd: lea r9, [rbx + r13]
    r9 = t304;

    // 0x1417454e2: sub r10, r9
    r10 = t305;

    // 0x1417454e5: neg r9
    r9 = t306;

    // 0x1417454ef: imul r10, rax
    r10 = v6990;

    // 0x14174551d: mov r11, r12
    r11 = v6911;

    // 0x141745520: xor r11, rdi
    r11 = v7066;

    // 0x141745527: mov rcx, r11
    rcx = v7077;

    // 0x14174552e: mov r15, r11
    r15 = v7077;

    // 0x141745564: mov r11, r12
    r11 = v6911;

    // 0x141745567: xor r11, rdi
    r11 = v7153;

    // 0x14174556e: mov rcx, r11
    rcx = v7164;

    // 0x141745575: mov r15, r11
    r15 = v7164;

    // 0x141745589: mov rax, qword ptr [rbp - 0x10]
    rax = v5224;

    // 0x1417455be: mov r8, r12
    r8 = v6911;

    // 0x1417455c1: xor r8, rdi
    r8 = v7255;

    // 0x1417455c8: mov rcx, r8
    rcx = v7266;

    // 0x1417455cf: mov r11, r8
    r11 = v7266;

    // 0x1417455f3: mov rcx, r11
    rcx = v7331;

    // 0x1417455f6: sub rcx, rbx
    rcx = t307;

    // 0x1417455f9: sub rcx, r13
    rcx = t308;

    // 0x1417455fc: sub rcx, r10
    rcx = t309;

    // 0x141745609: add rdi, rcx
    rdi = t310;

    // 0x141745610: lea rdx, [r10 + rdi]
    rdx = v7019;

    // 0x141745614: sub r9, rdx
    r9 = t311;

    // 0x141745621: add rsi, r9
    rsi = t312;

    // 0x14174562e: mov rax, r12
    rax = v6911;

    // 0x141745631: xor r12, r14
    r12 = v7409;

    // 0x141745638: mov rcx, r12
    rcx = v7420;

    // 0x14174563f: mov r9, r12
    r9 = v7420;

    // 0x141745653: mov r8, rax
    r8 = v7411;

    // 0x141745656: mov r11, rax
    r11 = v7411;

    // 0x141745659: xor r8, r13
    r8 = v7449;

    // 0x141745660: mov rcx, r8
    rcx = v7462;

    // 0x141745667: mov rax, r8
    rax = v7462;

    // 0x141745699: mov r9, r11
    r9 = v7453;

    // 0x14174569c: mov r15, r11
    r15 = v7453;

    // 0x14174569f: xor r9, r8
    r9 = v7529;

    // 0x1417456a6: mov rcx, r9
    rcx = v7542;

    // 0x1417456ad: mov r12, r9
    r12 = v7542;

    // 0x1417456ce: mov r11, qword ptr [rbp - 0x50]
    r11 = v2992;

    // 0x1417456d5: mov r9, qword ptr [rbp - 0x30]
    r9 = v3200;

    // 0x1417456e4: mov r13, r8
    r13 = v7611;

    // 0x1417456fb: mov r14, r15
    r14 = v7533;

    // 0x1417456fe: xor r14, r9
    r14 = v7635;

    // 0x141745705: mov rcx, r14
    rcx = v7646;

    // 0x14174570c: mov r12, r14
    r12 = v7646;

    // 0x14174573e: mov r14, r9
    r14 = v7709;

    // 0x14174574b: mov r12, r15
    r12 = v7533;

    // 0x14174574e: xor r12, r8
    r12 = v7718;

    // 0x141745755: mov rcx, r12
    rcx = v7729;

    // 0x14174575c: mov r9, r12
    r9 = v7729;

    // 0x141745777: mov rax, r9
    rax = v7769;

    // 0x14174577a: sub rax, rbx
    rax = t313;

    // 0x14174577d: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6960;

    // 0x141745784: sub rax, r8
    rax = t314;

    // 0x141745787: sub rax, r10
    rax = t315;

    // 0x14174578a: sub rax, rdi
    rax = v7807;

    // 0x14174578d: sub rax, rsi
    rax = v7815;

    // 0x14174579a: add rcx, rax
    rcx = t316;

    // 0x14174579d: add rbx, qword ptr [rbp - 0xe8]
    rbx = t317;

    // 0x1417457a4: add rbx, r8
    rbx = t318;

    // 0x1417457a7: add rbx, rdx
    rbx = t319;

    // 0x1417457aa: add rbx, rsi
    rbx = v7857;

    // 0x1417457b7: add rax, rbx
    rax = t320;

    // 0x1417457be: mov r8, r14
    r8 = v7716;

    // 0x1417457c1: add rax, rcx
    rax = v7875;

    // 0x1417457c8: mov r14, qword ptr [rbp - 0x28]
    r14 = v6059;

    // 0x1417457cc: mov rdx, r14
    rdx = v7908;

    // 0x1417457cf: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4036;

    // 0x1417457d6: imul rdx, rdi
    rdx = v7912;

    // 0x1417457e4: imul rcx, rdx
    rcx = t321;

    // 0x1417457f2: imul rax, rdx
    rax = t322;

    // 0x1417457f6: add rcx, rdi
    rcx = t323;

    // 0x141745803: imul rdx, rdi
    rdx = t324;

    // 0x141745807: add rdx, rax
    rdx = t325;

    // 0x14174580a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6878;

    // 0x14174580e: imul rdx, rbx
    rdx = t326;

    // 0x141745812: add rcx, rdx
    rcx = t327;

    // 0x141745815: sub rax, rdx
    rax = t328;

    // 0x141745836: mov rdx, rax
    rdx = v7966;

    // 0x141745839: sub rdx, rdi
    rdx = t329;

    // 0x14174583c: add rsi, rdx
    rsi = t330;

    // 0x141745849: imul rdx, rdi
    rdx = t331;

    // 0x14174584d: mov r15, qword ptr [rbp - 0x20]
    r15 = v7302;

    // 0x141745851: mov r12, qword ptr [rbp - 0x40]
    r12 = v7006;

    // 0x141745855: or r15, r12
    r15 = v8027;

    // 0x141745858: imul rsi, r15
    rsi = v8011;

    // 0x141745863: add rcx, rsi
    rcx = t332;

    // 0x141745866: sub rax, rsi
    rax = t333;

    // 0x141745869: add rdx, rax
    rdx = t334;

    // 0x14174586c: mov r10, r13
    r10 = v7617;

    // 0x141745873: add rcx, rdx
    rcx = v8051;

    // 0x141745876: sub rax, rdx
    rax = v8059;

    // 0x14174587d: mov r11, r8
    r11 = v7887;

    // 0x141745880: add rax, rcx
    rax = v8081;

    // 0x141745891: mov r9, qword ptr [rbp - 0x110]
    r9 = v4049;

    // 0x141745898: imul r8, r9
    r8 = t335;

    // 0x14174589c: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3570;

    // 0x1417458a3: mov rdi, r13
    rdi = v8121;

    // 0x1417458a6: imul rdi, r9
    rdi = t336;

    // 0x1417458b4: mov rcx, rdi
    rcx = v8125;

    // 0x1417458b7: imul rcx, rdx
    rcx = t337;

    // 0x1417458bb: add rcx, r8
    rcx = t338;

    // 0x1417458be: imul rdi, rsi
    rdi = t339;

    // 0x1417458cc: imul rsi, r9
    rsi = t340;

    // 0x1417458d0: add rsi, rdi
    rsi = t341;

    // 0x1417458d3: imul rsi, r14
    rsi = v8155;

    // 0x1417458d7: add rcx, rsi
    rcx = t342;

    // 0x1417458da: sub rdi, rsi
    rdi = t343;

    // 0x1417458dd: mov rsi, r9
    rsi = v8115;

    // 0x1417458e0: imul rsi, rdx
    rsi = t344;

    // 0x1417458e7: imul rdx, r9
    rdx = t345;

    // 0x1417458eb: add rsi, rdi
    rsi = t346;

    // 0x1417458ee: add rdx, qword ptr [rbp - 0xc8]
    rdx = t347;

    // 0x1417458f5: add rdx, rdi
    rdx = t348;

    // 0x1417458f8: mov rdi, rsi
    rdi = v8200;

    // 0x1417458fb: imul rdi, rbx
    rdi = t349;

    // 0x1417458ff: add rcx, rdi
    rcx = t350;

    // 0x141745902: sub rdx, rdi
    rdx = t351;

    // 0x141745905: sub rsi, rdi
    rsi = t352;

    // 0x141745908: imul rdx, r15
    rdx = v8238;

    // 0x14174590c: add rcx, rdx
    rcx = t353;

    // 0x14174590f: sub rsi, rdx
    rsi = t354;

    // 0x141745912: mov rdx, r11
    rdx = v8101;

    // 0x141745915: mov r15, r11
    r15 = v8101;

    // 0x141745918: or rdx, r10
    rdx = v8075;

    // 0x14174591f: mov r14, r10
    r14 = v8075;

    // 0x14174592d: add rsi, rcx
    rsi = v8258;

    // 0x14174593a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4191;

    // 0x141745941: imul rdx, rcx
    rdx = t355;

    // 0x14174594f: imul rdi, rcx
    rdi = t356;

    // 0x141745953: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3845;

    // 0x14174595a: add rcx, rdi
    rcx = t357;

    // 0x14174595d: imul rcx, r13
    rcx = t358;

    // 0x141745961: add rdx, rcx
    rdx = t359;

    // 0x141745964: sub rdi, rcx
    rdi = t360;

    // 0x141745967: mov r13, qword ptr [rbp - 0x50]
    r13 = v2992;

    // 0x141745974: mov r11, qword ptr [rbp - 0x78]
    r11 = v3828;

    // 0x141745999: add r8, rdi
    r8 = t361;

    // 0x14174599c: mov r9, qword ptr [rbp - 0x28]
    r9 = v6059;

    // 0x1417459a0: imul r8, r9
    r8 = v8407;

    // 0x1417459a4: add rdx, r8
    rdx = t362;

    // 0x1417459a7: add r10, rdi
    r10 = t363;

    // 0x1417459aa: sub r10, r8
    r10 = t364;

    // 0x1417459bb: add rcx, rdi
    rcx = t365;

    // 0x1417459be: lea rbx, [rdi + r11]
    rbx = t366;

    // 0x1417459c2: sub rbx, r8
    rbx = t367;

    // 0x1417459c5: sub rcx, r8
    rcx = t368;

    // 0x1417459c8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6878;

    // 0x1417459cc: imul r10, rdi
    r10 = t369;

    // 0x1417459d0: add rdx, r10
    rdx = t370;

    // 0x1417459d3: sub rbx, r10
    rbx = t371;

    // 0x1417459d6: sub rcx, r10
    rcx = t372;

    // 0x1417459d9: mov r11, r14
    r11 = v8296;

    // 0x1417459dc: or r11, r12
    r11 = v8027;

    // 0x1417459df: mov r12, qword ptr [rbp - 0x20]
    r12 = v7302;

    // 0x1417459e3: or r12, r11
    r12 = v8509;

    // 0x1417459e6: imul rbx, r12
    rbx = v8491;

    // 0x1417459ea: add rdx, rbx
    rdx = t373;

    // 0x1417459ed: sub rcx, rbx
    rcx = t374;

    // 0x1417459fb: add rcx, rdx
    rcx = v8529;

    // 0x141745a08: mov r14, qword ptr [rbp - 0x38]
    r14 = v3094;

    // 0x141745a10: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3433;

    // 0x141745a14: sub rdx, rbx
    rdx = t375;

    // 0x141745a21: add r8, rdx
    r8 = t376;

    // 0x141745a24: imul r8, r9
    r8 = v8588;

    // 0x141745a36: sub r10, rbx
    r10 = t377;

    // 0x141745a39: sub r10, r8
    r10 = t378;

    // 0x141745a46: add rdx, r10
    rdx = t379;

    // 0x141745a49: imul rdx, rdi
    rdx = t380;

    // 0x141745a4d: add rdx, r8
    rdx = t381;

    // 0x141745a50: add rbx, rdx
    rbx = t382;

    // 0x141745a53: or r12, r15
    r12 = v8518;

    // 0x141745a56: neg rdx
    rdx = t383;

    // 0x141745a59: imul rdx, r12
    rdx = v8659;

    // 0x141745a5d: add rdx, rbx
    rdx = t384;

    // 0x141745a6a: mov rdi, r13
    rdi = v8365;

    // 0x141745a70: mov r8, qword ptr [rbp - 0x120]
    r8 = v4062;

    // 0x141745a77: sub r8, r14
    r8 = t385;

    // 0x141745a7a: sub r8, r10
    r8 = t386;

    // 0x141745a7d: mov r9, r8
    r9 = v8700;

    // 0x141745a8a: add r8, r9
    r8 = t387;

    // 0x141745a8d: mov r15, qword ptr [rbp - 0x108]
    r15 = v7235;

    // 0x141745a9f: mov r9b, byte ptr [rbp - 0x70]
    r9 = t388;

    // 0x141745aae: mov r13, qword ptr [rbp - 0x98]
    r13 = v6360;

    // 0x141745ab5: mov edi, dword ptr [r13 + rdi]
    rdi = t389;

    // 0x141745abe: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3830;

    // 0x141745ac5: mov r15, qword ptr [rbp - 0x30]
    r15 = v7889;

    // 0x141745adf: setne al
    rax = t390;

    // 0x141745ae2: or al, r9b
    rax = t390;

    // 0x141745ae5: and al, bl
    rax = t391;

    // 0x141745aea: or rax, qword ptr [rbp - 0x10]
    rax = v8278;

    // 0x141745b02: add rcx, rax
    rcx = v8865;

    // 0x141745b0c: mov rax, qword ptr [rbp - 0xe0]
    rax = v4114;

    // 0x141745b13: mov rdx, rax
    rdx = v8892;

    // 0x141745b19: mov dl, cl
    rdx = t392;

    // 0x141745b1b: mov rcx, rdx
    rcx = v8898;

    // 0x141745b30: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4075;

    // 0x141745b3b: mov r15, qword ptr [rbp - 0x28]
    r15 = v6059;

    // 0x141745b42: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3570;

    // 0x141745b49: or r11, rdx
    r11 = t393;

    // 0x141745b56: imul rsi, rcx
    rsi = t394;

    // 0x141745b5e: lea r8, [rsi + rax]
    r8 = t395;

    // 0x141745b62: mov r10, r8
    r10 = v8958;

    // 0x141745b65: imul r10, rdx
    r10 = t396;

    // 0x141745b73: imul rdi, rdx
    rdi = t397;

    // 0x141745b85: mov rsi, rdx
    rsi = v8972;

    // 0x141745b8c: add rsi, rbx
    rsi = v8919;

    // 0x141745b9d: mov r9, qword ptr [rbp - 0x50]
    r9 = v2992;

    // 0x141745bb1: mov rax, qword ptr [rbp - 0x60]
    rax = v5535;

    // 0x141745bb5: shl rax, 0x27
    rax = t398;

    // 0x141745bb9: add rax, qword ptr [rbp - 0x68]
    rax = t399;

    // 0x141745bc7: imul rbx, rax
    rbx = t400;

    // 0x141745bd3: add rax, rdx
    rax = v8992;

    // 0x141745bd6: add rcx, rax
    rcx = v9009;

    // 0x141745bd9: imul rcx, r15
    rcx = v9054;

    // 0x141745be0: add rax, rbx
    rax = t401;

    // 0x141745be3: mov rbx, r14
    rbx = v8917;

    // 0x141745bed: add rdx, rbx
    rdx = v9088;

    // 0x141745bf0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6878;

    // 0x141745bf4: imul rax, rbx
    rax = t402;

    // 0x141745bf8: sub rdx, rax
    rdx = t403;

    // 0x141745bfb: imul rdx, r12
    rdx = v9110;

    // 0x141745bff: add rcx, rsi
    rcx = v9062;

    // 0x141745c02: add rcx, rax
    rcx = t404;

    // 0x141745c05: add rcx, rdx
    rcx = t405;

    // 0x141745c08: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3830;

    // 0x141745c16: mov r13, qword ptr [rbp - 0xf8]
    r13 = v8276;

    // 0x141745c1d: or r11, r13
    r11 = v8934;

    // 0x141745c20: mov r14, qword ptr [rbp - 0x20]
    r14 = v7302;

    // 0x141745c24: or r11, r14
    r11 = v9161;

    // 0x141745c27: or r11, rbx
    r11 = t406;

    // 0x141745c34: imul rax, r11
    rax = t407;

    // 0x141745c42: add rcx, rax
    rcx = t408;

    // 0x141745c45: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t409;

    // 0x141745c5e: mov rsi, r9
    rsi = v8998;

    // 0x141745c64: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3828;

    // 0x141745c78: mov rax, qword ptr [rbp - 0x48]
    rax = v8754;

    // 0x141745c7c: shr eax, 0x1f
    rax = t410;

    // 0x141745c7f: imul rcx, rax
    rcx = t411;

    // 0x141745c83: add rcx, rdx
    rcx = t412;

    // 0x141745c90: imul rax, rcx
    rax = t413;

    // 0x141745c9e: imul rdx, rcx
    rdx = t414;

    // 0x141745ca2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4101;

    // 0x141745ca9: sub rax, rcx
    rax = t415;

    // 0x141745cac: mov r12, qword ptr [rbp - 0x100]
    r12 = v8075;

    // 0x141745cb7: sub rdx, rcx
    rdx = t416;

    // 0x141745cba: add rcx, rax
    rcx = v9280;

    // 0x141745cbd: sub rdx, rax
    rdx = v9296;

    // 0x141745cc4: add rdx, rcx
    rdx = v9304;

    // 0x141745cd8: imul rax, qword ptr [rbp - 0x70]
    rax = t417;

    // 0x141745ce7: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t418;

    // 0x141745cef: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8943;

    // 0x141745cf3: sub rdx, r10
    rdx = t419;

    // 0x141745cf6: add rcx, rdx
    rcx = t420;

    // 0x141745cf9: mov r9, rdx
    r9 = v9357;

    // 0x141745cfc: mov r11, qword ptr [rbp - 0x28]
    r11 = v6059;

    // 0x141745d00: imul rcx, r11
    rcx = v9365;

    // 0x141745d04: add r10, rcx
    r10 = t421;

    // 0x141745d07: add rax, r10
    rax = t422;

    // 0x141745d0a: sub r8, r10
    r8 = t423;

    // 0x141745d1a: add rdx, r9
    rdx = t424;

    // 0x141745d1d: sub rdx, rcx
    rdx = t425;

    // 0x141745d20: mov rcx, r8
    rcx = v9397;

    // 0x141745d23: imul rcx, rbx
    rcx = t426;

    // 0x141745d27: sub rdx, rcx
    rdx = t427;

    // 0x141745d34: add rsi, rdx
    rsi = t428;

    // 0x141745d37: imul rsi, qword ptr [rbp - 0xa8]
    rsi = v9446;

    // 0x141745d3f: add rax, rcx
    rax = t429;

    // 0x141745d42: sub r8, rcx
    r8 = t430;

    // 0x141745d45: add rax, rsi
    rax = t431;

    // 0x141745d48: sub r8, rsi
    r8 = t432;

    // 0x141745d50: add r8, rax
    r8 = v9474;

    // 0x141745d75: imul rcx, r11
    rcx = v9523;

    // 0x141745d86: imul rdx, rbx
    rdx = t433;

    // 0x141745d8a: sub rcx, rdx
    rcx = t434;

    // 0x141745d8d: add rax, rcx
    rax = t435;

    // 0x141745d94: mov rsi, rcx
    rsi = v9543;

    // 0x141745d97: sub rsi, rax
    rsi = v9563;

    // 0x141745da4: add r8, rsi
    r8 = t436;

    // 0x141745da7: add rcx, qword ptr [rbp - 0x90]
    rcx = t437;

    // 0x141745db2: sub rcx, rax
    rcx = v9583;

    // 0x141745db5: sub rcx, r8
    rcx = v9595;

    // 0x141745dc2: add rsi, rcx
    rsi = t438;

    // 0x141745dcf: imul rcx, r11
    rcx = v9621;

    // 0x141745dda: add rcx, rdx
    rcx = t439;

    // 0x141745ddd: add rcx, rax
    rcx = v9635;

    // 0x141745de0: add rcx, r8
    rcx = v9643;

    // 0x141745ded: add rax, rcx
    rax = t440;

    // 0x141745df4: add rax, rsi
    rax = v9661;

    // 0x141745e08: add rcx, rdi
    rcx = t441;

    // 0x141745e0b: imul rcx, r11
    rcx = v9694;

    // 0x141745e0f: sub rdi, rcx
    rdi = t442;

    // 0x141745e1c: add rdx, rdi
    rdx = t443;

    // 0x141745e1f: imul rdx, rbx
    rdx = t444;

    // 0x141745e23: sub rdi, rdx
    rdi = t445;

    // 0x141745e30: add rax, rdi
    rax = t446;

    // 0x141745e33: imul rax, qword ptr [rbp - 0x40]
    rax = v9738;

    // 0x141745e38: sub rdi, rax
    rdi = t447;

    // 0x141745e45: lea r8, [rdi + rsi]
    r8 = t448;

    // 0x141745e4d: sub rdi, r8
    rdi = v9750;

    // 0x141745e5a: add r9, rdi
    r9 = t449;

    // 0x141745e61: sub rdi, r9
    rdi = v9766;

    // 0x141745e64: add rdi, rsi
    rdi = t450;

    // 0x141745e6b: add rcx, qword ptr [rbp - 0x128]
    rcx = t451;

    // 0x141745e72: add rcx, rdx
    rcx = t452;

    // 0x141745e75: add rcx, rax
    rcx = t453;

    // 0x141745e78: add rcx, r8
    rcx = v9824;

    // 0x141745e7b: add rcx, r9
    rcx = v9832;

    // 0x141745e7e: add rcx, rdi
    rcx = v9840;

    // 0x141745e8b: add rax, rcx
    rax = t454;

    // 0x141745e8e: add rax, qword ptr [rbp - 0x30]
    rax = t455;

    // 0x141745e92: mov r12, r15
    r12 = v9146;

    // 0x141745e9c: pop rbp
    rbp = v2057;

    // 0x14045ef88: mov rsp, r12
    rsp = v9874;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8103;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8313;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8560;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8671;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8873;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9138;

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
    rbx = v9200;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9324;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9494;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045ef98: call qword ptr [rsp + 8]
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

    // 0x140439423: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401660c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401660d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417447fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t512;
    *(uint8_t*)0x7fff001fee36 = t513;
    *(uint8_t*)0x7fff001fee35 = t514;
    *(uint8_t*)0x7fff001fee34 = t515;
    *(uint8_t*)0x7fff001fee33 = t516;
    *(uint8_t*)0x7fff001fee32 = t517;
    *(uint8_t*)0x7fff001fee31 = t518;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14174480b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t540;
    *(uint8_t*)0x7fff001fedf6 = t541;
    *(uint8_t*)0x7fff001fedf5 = t542;
    *(uint8_t*)0x7fff001fedf4 = t543;
    *(uint8_t*)0x7fff001fedf3 = t544;
    *(uint8_t*)0x7fff001fedf2 = t545;
    *(uint8_t*)0x7fff001fedf1 = t546;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x14174480f: lea ecx, [rax + 0x60]
    *(bytes<0>*)<sym> = t547;

    // 0x141744818: mov esi, eax
    *(bytes<0>*)<sym> = t548;

    // 0x14174481f: and esi, eax
    *(bytes<0>*)<sym> = t549;

    // 0x141744821: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = t550;
    *(uint8_t*)0x7fff001fee22 = t551;
    *(uint8_t*)0x7fff001fee21 = t552;
    *(uint32_t*)0x7fff001fee20 = v2817;

    // 0x141744824: and ecx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x141744830: mov eax, edx
    *(bytes<0>*)<sym> = t554;

    // 0x141744832: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t555;
    *(uint8_t*)0x7fff001fedd6 = t556;
    *(uint8_t*)0x7fff001fedd5 = t557;
    *(uint8_t*)0x7fff001fedd4 = t558;
    *(uint8_t*)0x7fff001fedd3 = t559;
    *(uint8_t*)0x7fff001fedd2 = t560;
    *(uint8_t*)0x7fff001fedd1 = t561;
    *(uint64_t*)0x7fff001fedd0 = v2842;

    // 0x141744836: and eax, r13d
    *(bytes<0>*)<sym> = t562;

    // 0x14174483b: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t563;
    *(uint8_t*)0x7fff001fedca = t564;
    *(uint8_t*)0x7fff001fedc9 = t565;
    *(uint32_t*)0x7fff001fedc8 = v2863;

    // 0x14174483e: cmp ecx, esi
    *(bytes<0>*)<sym> = t566;

    // 0x141744840: mov eax, edx
    *(bytes<0>*)<sym> = t554;

    // 0x141744842: adc eax, 0
    *(bytes<0>*)<sym> = t567;

    // 0x14174484f: and edx, r13d
    *(bytes<0>*)<sym> = t568;

    // 0x14174485d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t569;
    *(uint8_t*)0x7fff001fee0e = t570;
    *(uint8_t*)0x7fff001fee0d = t571;
    *(uint8_t*)0x7fff001fee0c = t572;
    *(uint8_t*)0x7fff001fee0b = t573;
    *(uint8_t*)0x7fff001fee0a = t574;
    *(uint8_t*)0x7fff001fee09 = t575;
    *(uint64_t*)0x7fff001fee08 = v2926;

    // 0x141744861: cmp edx, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x141744863: mov eax, edi
    *(bytes<0>*)<sym> = t577;

    // 0x141744867: movzx eax, al
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x14174488b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2863ef8a728e8d1b;

    // 0x1417448a1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2863ef8a728e8d1c;

    // 0x1417448a7: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3023;

    // 0x1417448c3: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x353d67c843d23d;

    // 0x1417448d7: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x353d67c843d23e;

    // 0x1417448f3: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3094;

    // 0x141744917: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t580;
    *(uint8_t*)0x7fff001fed86 = t581;
    *(uint8_t*)0x7fff001fed85 = t582;
    *(uint8_t*)0x7fff001fed84 = t583;
    *(uint8_t*)0x7fff001fed83 = t584;
    *(uint8_t*)0x7fff001fed82 = t585;
    *(uint8_t*)0x7fff001fed81 = t586;
    *(uint64_t*)0x7fff001fed80 = v3153;

    // 0x14174492b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe9ed029332cf4f04;

    // 0x14174492e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xe2;
    *(uint8_t*)0x7fff001fede6 = 0x87;
    *(uint8_t*)0x7fff001fede5 = 0x43;
    *(uint8_t*)0x7fff001fede4 = 0xc1;
    *(uint8_t*)0x7fff001fede3 = 0xc7;
    *(uint8_t*)0x7fff001fede2 = 0x41;
    *(uint8_t*)0x7fff001fede1 = 0x74;
    *(uint64_t*)0x7fff001fede0 = v2992;

    // 0x1417449de: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t587;
    *(uint8_t*)0x7fff001fed96 = t588;
    *(uint8_t*)0x7fff001fed95 = t589;
    *(uint8_t*)0x7fff001fed94 = t590;
    *(uint8_t*)0x7fff001fed93 = t591;
    *(uint8_t*)0x7fff001fed92 = t592;
    *(uint8_t*)0x7fff001fed91 = t593;
    *(uint64_t*)0x7fff001fed90 = v3309;

    // 0x1417449f6: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3200;

    // 0x141744a02: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t594;
    *(uint8_t*)0x7fff001fedee = t595;
    *(uint8_t*)0x7fff001feded = t596;
    *(uint8_t*)0x7fff001fedec = t597;
    *(uint8_t*)0x7fff001fedeb = t598;
    *(uint8_t*)0x7fff001fedea = t599;
    *(uint8_t*)0x7fff001fede9 = t600;
    *(uint64_t*)0x7fff001fede8 = v3433;

    // 0x141744a0d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3083;

    // 0x141744a5b: cmp r12, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x141744a66: and ecx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x141744a68: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t603;
    *(uint8_t*)0x7fff001fed76 = t604;
    *(uint8_t*)0x7fff001fed75 = t605;
    *(uint8_t*)0x7fff001fed74 = t606;
    *(uint8_t*)0x7fff001fed73 = t607;
    *(uint8_t*)0x7fff001fed72 = t608;
    *(uint8_t*)0x7fff001fed71 = t609;
    *(uint64_t*)0x7fff001fed70 = v3570;

    // 0x141744a87: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t610;
    *(uint8_t*)0x7fff001fed0e = t611;
    *(uint8_t*)0x7fff001fed0d = t612;
    *(uint8_t*)0x7fff001fed0c = t613;
    *(uint8_t*)0x7fff001fed0b = t614;
    *(uint8_t*)0x7fff001fed0a = t615;
    *(uint8_t*)0x7fff001fed09 = t616;
    *(uint64_t*)0x7fff001fed08 = v3594;

    // 0x141744a92: add eax, 0x70
    *(bytes<0>*)<sym> = t617;

    // 0x141744a95: and eax, r13d
    *(bytes<0>*)<sym> = t618;

    // 0x141744a98: cmp eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t619;

    // 0x141744a9f: adc ecx, 0
    *(bytes<0>*)<sym> = t620;

    // 0x141744aab: and edx, r13d
    *(bytes<0>*)<sym> = t621;

    // 0x141744aae: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t622;

    // 0x141744ab8: movzx ecx, cl
    *(bytes<0>*)<sym> = t623;
    *(bytes<0>*)<sym> = t624;

    // 0x141744b1a: mov ecx, r11d
    *(bytes<0>*)<sym> = t625;

    // 0x141744b1d: and ecx, r13d
    *(bytes<0>*)<sym> = t626;

    // 0x141744b27: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3828;

    // 0x141744b39: add edi, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x141744b41: and edi, edx
    *(bytes<0>*)<sym> = t628;

    // 0x141744b46: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t629;
    *(uint8_t*)0x7fff001fed9e = t630;
    *(uint8_t*)0x7fff001fed9d = t631;
    *(uint8_t*)0x7fff001fed9c = t632;
    *(uint8_t*)0x7fff001fed9b = t633;
    *(uint8_t*)0x7fff001fed9a = t634;
    *(uint8_t*)0x7fff001fed99 = t635;
    *(uint64_t*)0x7fff001fed98 = v3815;

    // 0x141744b51: mov ebx, r9d
    *(bytes<0>*)<sym> = t636;

    // 0x141744b54: and ebx, edx
    *(bytes<0>*)<sym> = t637;

    // 0x141744b59: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0xc8;
    *(uint8_t*)0x7fff001fed1e = 0xcc;
    *(uint8_t*)0x7fff001fed1d = 0x93;
    *(uint8_t*)0x7fff001fed1c = 0x7;
    *(uint8_t*)0x7fff001fed1b = 0xd7;
    *(uint8_t*)0x7fff001fed1a = 0xf6;
    *(uint8_t*)0x7fff001fed19 = 0x2c;
    *(uint64_t*)0x7fff001fed18 = v3845;

    // 0x141744b66: cmp ecx, edi
    *(bytes<0>*)<sym> = t638;

    // 0x141744b6b: add edx, eax
    *(bytes<0>*)<sym> = t639;

    // 0x141744b6d: add r9d, edx
    *(bytes<0>*)<sym> = t640;

    // 0x141744b8b: and esi, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x141744b8e: cmp ebx, esi
    *(bytes<0>*)<sym> = t642;

    // 0x141744b93: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3830;

    // 0x141744b9e: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x17;
    *(uint8_t*)0x7fff001fed4e = 0x57;
    *(uint8_t*)0x7fff001fed4d = 0x1a;
    *(uint8_t*)0x7fff001fed4c = 0x23;
    *(uint8_t*)0x7fff001fed4b = 0xc2;
    *(uint8_t*)0x7fff001fed4a = 0x6d;
    *(uint8_t*)0x7fff001fed49 = 0xa2;
    *(uint64_t*)0x7fff001fed48 = v4023;

    // 0x141744ba9: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t643;
    *(uint8_t*)0x7fff001fed8e = t644;
    *(uint8_t*)0x7fff001fed8d = t645;
    *(uint8_t*)0x7fff001fed8c = t646;
    *(uint8_t*)0x7fff001fed8b = t647;
    *(uint8_t*)0x7fff001fed8a = t648;
    *(uint8_t*)0x7fff001fed89 = t649;
    *(uint64_t*)0x7fff001fed88 = v4036;

    // 0x141744bb4: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t650;
    *(uint8_t*)0x7fff001fed26 = t651;
    *(uint8_t*)0x7fff001fed25 = t652;
    *(uint8_t*)0x7fff001fed24 = t653;
    *(uint8_t*)0x7fff001fed23 = t654;
    *(uint8_t*)0x7fff001fed22 = t655;
    *(uint8_t*)0x7fff001fed21 = t656;
    *(uint64_t*)0x7fff001fed20 = v4049;

    // 0x141744bc2: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t657;
    *(uint8_t*)0x7fff001fed16 = t658;
    *(uint8_t*)0x7fff001fed15 = t659;
    *(uint8_t*)0x7fff001fed14 = t660;
    *(uint8_t*)0x7fff001fed13 = t661;
    *(uint8_t*)0x7fff001fed12 = t662;
    *(uint8_t*)0x7fff001fed11 = t663;
    *(uint64_t*)0x7fff001fed10 = v4062;

    // 0x141744bd0: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4075;

    // 0x141744bde: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t664;
    *(uint8_t*)0x7fff001fed6e = t665;
    *(uint8_t*)0x7fff001fed6d = t666;
    *(uint8_t*)0x7fff001fed6c = t667;
    *(uint8_t*)0x7fff001fed6b = t668;
    *(uint8_t*)0x7fff001fed6a = t669;
    *(uint8_t*)0x7fff001fed69 = t670;
    *(uint64_t*)0x7fff001fed68 = v4088;

    // 0x141744bec: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t671;
    *(uint8_t*)0x7fff001fed5e = t672;
    *(uint8_t*)0x7fff001fed5d = t673;
    *(uint8_t*)0x7fff001fed5c = t674;
    *(uint8_t*)0x7fff001fed5b = t675;
    *(uint8_t*)0x7fff001fed5a = t676;
    *(uint8_t*)0x7fff001fed59 = t677;
    *(uint64_t*)0x7fff001fed58 = v4101;

    // 0x141744bfa: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t678;
    *(uint8_t*)0x7fff001fed56 = t679;
    *(uint8_t*)0x7fff001fed55 = t680;
    *(uint8_t*)0x7fff001fed54 = t681;
    *(uint8_t*)0x7fff001fed53 = t682;
    *(uint8_t*)0x7fff001fed52 = t683;
    *(uint8_t*)0x7fff001fed51 = t684;
    *(uint64_t*)0x7fff001fed50 = v4114;

    // 0x141744c08: mov qword ptr [r14 + rsi], r15
    *(uint8_t*)0x7fff001ff04f = t685;
    *(uint8_t*)0x7fff001ff04e = t686;
    *(uint8_t*)0x7fff001ff04d = t687;
    *(uint8_t*)0x7fff001ff04c = t688;
    *(uint8_t*)0x7fff001ff04b = t689;
    *(uint8_t*)0x7fff001ff04a = t690;
    *(uint8_t*)0x7fff001ff049 = t691;
    *(uint64_t*)0x7fff001ff048 = v3469;

    // 0x141744c0c: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t692;

    // 0x141744c1c: movzx eax, al
    *(bytes<0>*)<sym> = t693;
    *(bytes<0>*)<sym> = t694;

    // 0x141744c33: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t695;
    *(uint8_t*)0x7fff001fed86 = t696;
    *(uint8_t*)0x7fff001fed85 = t697;
    *(uint8_t*)0x7fff001fed84 = t698;
    *(uint8_t*)0x7fff001fed83 = t699;
    *(uint8_t*)0x7fff001fed82 = t700;
    *(uint8_t*)0x7fff001fed81 = t701;
    *(uint64_t*)0x7fff001fed80 = v4191;

    // 0x141744c49: mov qword ptr [r8 + r12], rax
    *(uint8_t*)0x7fff001ff027 = t702;
    *(uint8_t*)0x7fff001ff026 = t703;
    *(uint8_t*)0x7fff001ff025 = t704;
    *(uint8_t*)0x7fff001ff024 = t705;
    *(uint8_t*)0x7fff001ff023 = t706;
    *(uint8_t*)0x7fff001ff022 = t707;
    *(uint8_t*)0x7fff001ff021 = t708;
    *(uint64_t*)0x7fff001ff020 = v4223;

    // 0x141744cb2: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint32_t*)0x7fff001ff050 = 0x0;

    // 0x141744cf8: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x21;
    *(uint32_t*)0x7fff001ff040 = 0x21;

    // 0x141744d0b: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4259;

    // 0x141744d23: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4304;

    // 0x141744d49: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x141744d8f: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x7;
    *(uint32_t*)0x7fff001ff030 = 0x7;

    // 0x141744d96: lea ecx, [r14 + 0x68]
    *(bytes<0>*)<sym> = t709;

    // 0x141744d9f: and ecx, eax
    *(bytes<0>*)<sym> = t710;

    // 0x141744da3: cmp ecx, 0x68
    *(bytes<0>*)<sym> = t711;

    // 0x141744dad: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t712;

    // 0x141744dba: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t713;

    // 0x141744dcc: movzx eax, al
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x141744e38: sub esi, r9d
    *(bytes<0>*)<sym> = t716;

    // 0x141744e3b: add esi, 0xce1b5ccb
    *(bytes<0>*)<sym> = t717;

    // 0x141744e44: add esi, r9d
    *(bytes<0>*)<sym> = t718;

    // 0x141744e47: mov dword ptr [rax + rcx], esi
    *(uint8_t*)0x7fff001ff02b = t719;
    *(uint8_t*)0x7fff001ff02a = t720;
    *(uint8_t*)0x7fff001ff029 = t721;
    *(uint8_t*)0x7fff001ff028 = t722;
    *(uint32_t*)0x7fff001ff028 = v4837;

    // 0x141744e4a: lea ecx, [r14 + 0x80]
    *(bytes<0>*)<sym> = t723;

    // 0x141744e56: and ecx, esi
    *(bytes<0>*)<sym> = t724;

    // 0x141744e58: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t725;

    // 0x141744e5b: adc edx, 0
    *(bytes<0>*)<sym> = t726;

    // 0x141744e5e: and esi, edx
    *(bytes<0>*)<sym> = t727;

    // 0x141744e67: cmp esi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t728;

    // 0x141744e72: movzx eax, al
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x141744e8f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141744f42: cmp rsi, rax
    *(bytes<0>*)<sym> = t731;

    // 0x141744f45: adc edi, 0
    *(bytes<0>*)<sym> = t732;

    // 0x141744fce: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = v1039;
    *(uint8_t*)0x7fff001fee26 = v1037;
    *(uint8_t*)0x7fff001fee25 = v1035;
    *(uint8_t*)0x7fff001fee24 = v1033;
    *(uint8_t*)0x7fff001fee23 = v1031;
    *(uint8_t*)0x7fff001fee22 = v1029;
    *(uint8_t*)0x7fff001fee21 = v1027;
    *(uint64_t*)0x7fff001fee20 = v5224;

    // 0x141744fdb: cmp r15, r8
    *(bytes<0>*)<sym> = t733;

    // 0x141744fde: mov r8d, r10d
    *(bytes<0>*)<sym> = t734;

    // 0x141744fe1: adc r8d, 0
    *(bytes<0>*)<sym> = t735;

    // 0x141744fe5: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141744fe9: adc r8d, -1
    *(bytes<0>*)<sym> = t736;

    // 0x141745000: cmp r9, rdi
    *(bytes<0>*)<sym> = t737;

    // 0x141745006: adc edi, 0
    *(bytes<0>*)<sym> = t738;

    // 0x141745018: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t739;
    *(uint8_t*)0x7fff001fedce = t740;
    *(uint8_t*)0x7fff001fedcd = t741;
    *(uint8_t*)0x7fff001fedcc = t742;
    *(uint8_t*)0x7fff001fedcb = t743;
    *(uint8_t*)0x7fff001fedca = t744;
    *(uint8_t*)0x7fff001fedc9 = t745;
    *(uint64_t*)0x7fff001fedc8 = v5466;

    // 0x14174501c: shr edi, 0x18
    *(bytes<0>*)<sym> = t746;

    // 0x14174501f: and edi, 1
    *(bytes<0>*)<sym> = t747;

    // 0x141745022: cmp rbx, rsi
    *(bytes<0>*)<sym> = v5466;

    // 0x141745025: adc r11d, 0
    *(bytes<0>*)<sym> = t748;

    // 0x141745029: cmp r9, 1
    *(bytes<0>*)<sym> = t749;

    // 0x14174502d: adc r11d, -1
    *(bytes<0>*)<sym> = t750;

    // 0x141745031: sub r11d, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x141745034: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t752;
    *(uint8_t*)0x7fff001fedd6 = t753;
    *(uint8_t*)0x7fff001fedd5 = t754;
    *(uint8_t*)0x7fff001fedd4 = t755;
    *(uint8_t*)0x7fff001fedd3 = t756;
    *(uint8_t*)0x7fff001fedd2 = t757;
    *(uint8_t*)0x7fff001fedd1 = t758;
    *(uint64_t*)0x7fff001fedd0 = v5535;

    // 0x14174503b: shr r10d, 0x18
    *(bytes<0>*)<sym> = t759;

    // 0x14174503f: and r10d, 1
    *(bytes<0>*)<sym> = t760;

    // 0x14174514f: mov byte ptr [rcx + rax], r10b
    *(uint8_t*)0x7fff001fedd8 = t761;
    *(uint8_t*)0x7fff001fedd8 = t761;

    // 0x1417451fb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6059;

    // 0x1417452ff: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6360;

    // 0x14174531d: mov edx, eax
    *(bytes<0>*)<sym> = t762;

    // 0x14174531f: neg edx
    *(bytes<0>*)<sym> = t763;

    // 0x141745326: and edx, esi
    *(bytes<0>*)<sym> = t764;

    // 0x14174532d: sub edi, eax
    *(bytes<0>*)<sym> = t765;

    // 0x14174532f: and edi, esi
    *(bytes<0>*)<sym> = t766;

    // 0x141745334: mov ecx, eax
    *(bytes<0>*)<sym> = t762;

    // 0x141745336: shr ecx, 9
    *(bytes<0>*)<sym> = t767;

    // 0x141745339: cmp dx, 1
    *(bytes<0>*)<sym> = t768;

    // 0x141745340: cmp di, dx
    *(bytes<0>*)<sym> = t769;

    // 0x14174534e: mov edx, eax
    *(bytes<0>*)<sym> = t762;

    // 0x141745350: shr edx, 0xf
    *(bytes<0>*)<sym> = t770;

    // 0x14174535b: movzx r9d, ax
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x14174544f: movzx edx, dl
    *(bytes<0>*)<sym> = t773;
    *(bytes<0>*)<sym> = t774;

    // 0x141745482: and r10d, edx
    *(bytes<0>*)<sym> = t775;

    // 0x141745485: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t776;
    *(uint8_t*)0x7fff001fee1e = t777;
    *(uint8_t*)0x7fff001fee1d = t778;
    *(uint8_t*)0x7fff001fee1c = t779;
    *(uint8_t*)0x7fff001fee1b = t780;
    *(uint8_t*)0x7fff001fee1a = t781;
    *(uint8_t*)0x7fff001fee19 = t782;
    *(uint64_t*)0x7fff001fee18 = v6878;

    // 0x1417454d1: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t783;
    *(uint8_t*)0x7fff001fed46 = t784;
    *(uint8_t*)0x7fff001fed45 = t785;
    *(uint8_t*)0x7fff001fed44 = t786;
    *(uint8_t*)0x7fff001fed43 = t787;
    *(uint8_t*)0x7fff001fed42 = t788;
    *(uint8_t*)0x7fff001fed41 = t789;
    *(uint64_t*)0x7fff001fed40 = v6960;

    // 0x1417454eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7006;

    // 0x141745505: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x4a;
    *(uint8_t*)0x7fff001fedae = 0x9f;
    *(uint8_t*)0x7fff001fedad = 0xd5;
    *(uint8_t*)0x7fff001fedac = 0x62;
    *(uint8_t*)0x7fff001fedab = 0x98;
    *(uint8_t*)0x7fff001fedaa = 0x5b;
    *(uint8_t*)0x7fff001feda9 = 0xce;
    *(uint64_t*)0x7fff001feda8 = v7039;

    // 0x141745552: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x68;
    *(uint8_t*)0x7fff001fedb6 = 0xe3;
    *(uint8_t*)0x7fff001fedb5 = 0x1d;
    *(uint8_t*)0x7fff001fedb4 = 0xd;
    *(uint8_t*)0x7fff001fedb3 = 0xab;
    *(uint8_t*)0x7fff001fedb2 = 0x93;
    *(uint8_t*)0x7fff001fedb1 = 0x1c;
    *(uint64_t*)0x7fff001fedb0 = v7133;

    // 0x14174558d: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v7195;

    // 0x1417455aa: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xf4;
    *(uint8_t*)0x7fff001fed2e = 0x9a;
    *(uint8_t*)0x7fff001fed2d = 0xf0;
    *(uint8_t*)0x7fff001fed2c = 0x83;
    *(uint8_t*)0x7fff001fed2b = 0x13;
    *(uint8_t*)0x7fff001fed2a = 0x57;
    *(uint8_t*)0x7fff001fed29 = 0xb1;
    *(uint64_t*)0x7fff001fed28 = v7235;

    // 0x1417455de: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7302;

    // 0x1417455ec: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xbe;
    *(uint8_t*)0x7fff001fed96 = 0x1b;
    *(uint8_t*)0x7fff001fed95 = 0xc4;
    *(uint8_t*)0x7fff001fed94 = 0x18;
    *(uint8_t*)0x7fff001fed93 = 0xee;
    *(uint8_t*)0x7fff001fed92 = 0xa4;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v7331;

    // 0x14174572a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x923a64ac2428ed8d;

    // 0x141745770: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xc0;
    *(uint8_t*)0x7fff001feda6 = 0xa2;
    *(uint8_t*)0x7fff001feda5 = 0x4e;
    *(uint8_t*)0x7fff001feda4 = 0xa5;
    *(uint8_t*)0x7fff001feda3 = 0x65;
    *(uint8_t*)0x7fff001feda2 = 0x7f;
    *(uint8_t*)0x7fff001feda1 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v7769;

    // 0x1417457c4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t790;
    *(uint8_t*)0x7fff001fee06 = t791;
    *(uint8_t*)0x7fff001fee05 = t792;
    *(uint8_t*)0x7fff001fee04 = t793;
    *(uint8_t*)0x7fff001fee03 = t794;
    *(uint8_t*)0x7fff001fee02 = t795;
    *(uint8_t*)0x7fff001fee01 = t796;
    *(uint64_t*)0x7fff001fee00 = v7889;

    // 0x14174585c: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8029;

    // 0x14174591b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8278;

    // 0x141745922: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8075;

    // 0x1417459f0: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8276;

    // 0x141745ab5: mov edi, dword ptr [r13 + rdi]
    *(bytes<0>*)<sym> = t797;

    // 0x141745aba: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t798;
    *(uint8_t*)0x7fff001fedee = t799;
    *(uint8_t*)0x7fff001feded = t800;
    *(uint8_t*)0x7fff001fedec = t801;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8754;

    // 0x141745ac9: mov qword ptr [rdi], r15
    *(uint8_t*)0x7fff001fee47 = t802;
    *(uint8_t*)0x7fff001fee46 = t803;
    *(uint8_t*)0x7fff001fee45 = t804;
    *(uint8_t*)0x7fff001fee44 = t805;
    *(uint8_t*)0x7fff001fee43 = t806;
    *(uint8_t*)0x7fff001fee42 = t807;
    *(uint8_t*)0x7fff001fee41 = t808;
    *(uint64_t*)0x7fff001fee40 = v8769;

    // 0x141745acc: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t809;
    *(uint8_t*)0x7fff001fee4e = t810;
    *(uint8_t*)0x7fff001fee4d = t811;
    *(uint8_t*)0x7fff001fee4c = t812;
    *(uint8_t*)0x7fff001fee4b = t813;
    *(uint8_t*)0x7fff001fee4a = t814;
    *(uint8_t*)0x7fff001fee49 = t815;
    *(uint64_t*)0x7fff001fee48 = v8103;

    // 0x141745ad0: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t816;
    *(uint8_t*)0x7fff001fee76 = t817;
    *(uint8_t*)0x7fff001fee75 = t818;
    *(uint8_t*)0x7fff001fee74 = t819;
    *(uint8_t*)0x7fff001fee73 = t820;
    *(uint8_t*)0x7fff001fee72 = t821;
    *(uint8_t*)0x7fff001fee71 = t822;
    *(uint64_t*)0x7fff001fee70 = v8313;

    // 0x141745ad4: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t823;
    *(uint8_t*)0x7fff001fee8e = t824;
    *(uint8_t*)0x7fff001fee8d = t825;
    *(uint8_t*)0x7fff001fee8c = t826;
    *(uint8_t*)0x7fff001fee8b = t827;
    *(uint8_t*)0x7fff001fee8a = t828;
    *(uint8_t*)0x7fff001fee89 = t829;
    *(uint64_t*)0x7fff001fee88 = v8560;

    // 0x141745ad8: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t830;
    *(uint8_t*)0x7fff001feece = t831;
    *(uint8_t*)0x7fff001feecd = t832;
    *(uint8_t*)0x7fff001feecc = t833;
    *(uint8_t*)0x7fff001feecb = t834;
    *(uint8_t*)0x7fff001feeca = t835;
    *(uint8_t*)0x7fff001feec9 = t836;
    *(uint64_t*)0x7fff001feec8 = v8671;

    // 0x141745b05: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v8873;

    // 0x141745b1e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t837;
    *(uint8_t*)0x7fff001fedc6 = t838;
    *(uint8_t*)0x7fff001fedc5 = t839;
    *(uint8_t*)0x7fff001fedc4 = t840;
    *(uint8_t*)0x7fff001fedc3 = t841;
    *(uint8_t*)0x7fff001fedc2 = t842;
    *(uint8_t*)0x7fff001fedc1 = t843;
    *(uint64_t*)0x7fff001fedc0 = v8898;

    // 0x141745b5a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t844;
    *(uint8_t*)0x7fff001fedfe = t845;
    *(uint8_t*)0x7fff001fedfd = t846;
    *(uint8_t*)0x7fff001fedfc = t847;
    *(uint8_t*)0x7fff001fedfb = t848;
    *(uint8_t*)0x7fff001fedfa = t849;
    *(uint8_t*)0x7fff001fedf9 = t850;
    *(uint64_t*)0x7fff001fedf8 = v8943;

    // 0x141745c0f: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t851;
    *(uint8_t*)0x7fff001fef36 = t852;
    *(uint8_t*)0x7fff001fef35 = t853;
    *(uint8_t*)0x7fff001fef34 = t854;
    *(uint8_t*)0x7fff001fef33 = t855;
    *(uint8_t*)0x7fff001fef32 = t856;
    *(uint8_t*)0x7fff001fef31 = t857;
    *(uint64_t*)0x7fff001fef30 = v9138;

    // 0x141745c4d: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t858;
    *(uint8_t*)0x7fff001fef96 = t859;
    *(uint8_t*)0x7fff001fef95 = t860;
    *(uint8_t*)0x7fff001fef94 = t861;
    *(uint8_t*)0x7fff001fef93 = t862;
    *(uint8_t*)0x7fff001fef92 = t863;
    *(uint8_t*)0x7fff001fef91 = t864;
    *(uint64_t*)0x7fff001fef90 = v9200;

    // 0x141745c7c: shr eax, 0x1f
    *(bytes<0>*)<sym> = t865;

    // 0x141745cc7: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t866;
    *(uint8_t*)0x7fff001fef9e = t867;
    *(uint8_t*)0x7fff001fef9d = t868;
    *(uint8_t*)0x7fff001fef9c = t869;
    *(uint8_t*)0x7fff001fef9b = t870;
    *(uint8_t*)0x7fff001fef9a = t871;
    *(uint8_t*)0x7fff001fef99 = t872;
    *(uint64_t*)0x7fff001fef98 = v9324;

    // 0x141745d53: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t873;
    *(uint8_t*)0x7fff001fefb6 = t874;
    *(uint8_t*)0x7fff001fefb5 = t875;
    *(uint8_t*)0x7fff001fefb4 = t876;
    *(uint8_t*)0x7fff001fefb3 = t877;
    *(uint8_t*)0x7fff001fefb2 = t878;
    *(uint8_t*)0x7fff001fefb1 = t879;
    *(uint64_t*)0x7fff001fefb0 = v9494;

    // 0x141745df7: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t880;
    *(uint8_t*)0x7fff001fefde = t881;
    *(uint8_t*)0x7fff001fefdd = t882;
    *(uint8_t*)0x7fff001fefdc = t883;
    *(uint8_t*)0x7fff001fefdb = t884;
    *(uint8_t*)0x7fff001fefda = t885;
    *(uint8_t*)0x7fff001fefd9 = t886;
    *(uint64_t*)0x7fff001fefd8 = v9673;

    // 0x14045ef8b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x14045ef90;

    // 0x14045ef98: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x14045ef9c;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;
```
