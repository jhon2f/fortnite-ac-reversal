# Devirtualized pseudocode — chain driver_140473c4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140473c4d` |
| seed | `0x9434fcd406652229` |
| insns_emulated | `3927` |
| expected_insns | `1259` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df85db` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1180 |
| raw mem_writes | 6484 |
| stmts after lifting | 2536 |
| constant-only writes before fold | 1106 |
| constant-only writes after fold  | 1106 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 597 |
| CSE duplicate RHS avoided | 85 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x1403352d0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df85dd
```

## CSE common sub-expressions

```
    t1 = (v2991 * v2792)
    t2 = (v3028 * v2864)
    t3 = zext<?>(v3036)
    t4 = zext<?>(v3039)
    t5 = zext<?>(v3047)
    t6 = zext<?>(v3056)
    t7 = zext<?>(v3061)
    t8 = zext<?>(v3069)
    t9 = zext<?>(v3078)
   t10 = zext<?>(v3081)
   t11 = zext<?>(v3090)
   t12 = zext<?>(v3098)
   t13 = zext<?>(v3101)
   t14 = zext<?>(v3109)
   t15 = zext<?>(v3112)
   t16 = zext<?>(v3120)
   t17 = concat(0x0, ((v3137 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3154) & ~(v3158)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3162)
   t20 = zext<?>(v3173)
   t21 = zext<?>(v3178)
   t22 = zext<?>(v3187)
   t23 = zext<?>(v3200)
   t24 = zext<?>(v3208)
   t25 = zext<?>(v3216)
   t26 = zext<?>(v3224)
   t27 = zext<?>(v3232)
   t28 = zext<?>(v3246)
   t29 = concat(extract<63:8>(v3163), ((v3259 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, (((v3137 == 1) ? 0x1 : 0x0) & ((v3259 == 1) ? 0x1 : 0x0)))
   t31 = concat(extract<63:8>(v3163), ((v3272 == 1) ? 0x1 : 0x0))
   t32 = concat(extract<63:8>(v3163), (((v3272 == 1) ? 0x1 : 0x0) | (((v3137 == 1) ? 0x1 : 0x0) & ((v3259 == 1) ? 0x1 : 0x0))))
   t33 = concat(extract<63:8>(v3225), (((~(v3289) & ~(v3293)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3438)
   t35 = zext<?>(v3446)
   t36 = concat(0x78576ec76d0dba, ((v3460 == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v3163), ((((v3272 == 1) ? 0x1 : 0x0) | (((v3137 == 1) ? 0x1 : 0x0) & ((v3259 == 1) ? 0x1 : 0x0))) + extract<7:0>(v3246)))
   t38 = concat(0x0, ((((~(v3154) & ~(v3158)) == 1) ? 0x1 : 0x0) & ((v3460 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, (((((~(v3154) & ~(v3158)) == 1) ? 0x1 : 0x0) & ((v3460 == 1) ? 0x1 : 0x0)) | (((~(v3289) & ~(v3293)) == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v3163), (((((v3272 == 1) ? 0x1 : 0x0) | (((v3137 == 1) ? 0x1 : 0x0) & ((v3259 == 1) ? 0x1 : 0x0))) + extract<7:0>(v3246)) - ((((((~(v3154) & ~(v3158)) == 1) ? 0x1 : 0x0) & ((v3460 == 1) ? 0x1 : 0x0)) | (((~(v3289) & ~(v3293)) == 1) ? 0x1 : 0x0)) + zext<?>(v3486))))
   t41 = zext<?>(v3497)
   t42 = zext<?>(v3500)
   t43 = zext<?>(v3510)
   t44 = zext<?>(v3518)
   t45 = (v3656 * v3360)
   t46 = zext<?>(v3664)
   t47 = zext<?>(v3672)
   t48 = zext<?>(v3679)
   t49 = zext<?>(v3688)
   t50 = zext<?>(v3699)
   t51 = zext<?>(v3707)
   t52 = zext<?>(v3715)
   t53 = zext<?>(v3725)
   t54 = zext<?>(v3735)
   t55 = zext<?>(v3743)
   t56 = zext<?>(v3759)
   t57 = zext<?>(v3767)
   t58 = zext<?>(v3778)
   t59 = concat(0x0, (((~(v3795) & ~(v3799)) == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, (((~(v3812) & ~(v3816)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v3820)
   t62 = zext<?>(v3831)
   t63 = zext<?>(v3839)
   t64 = zext<?>(v3848)
   t65 = zext<?>(v3857)
   t66 = zext<?>(v3865)
   t67 = zext<?>(v3873)
   t68 = zext<?>(v3881)
   t69 = zext<?>(v3889)
   t70 = zext<?>(v3892)
   t71 = zext<?>(v3900)
   t72 = concat(extract<63:8>(v3736), (((~(v3910) & ~(v3914)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v3918)
   t74 = concat(extract<63:8>(v3919), ((v3932 == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, ((((~(v3795) & ~(v3799)) == 1) ? 0x1 : 0x0) & ((v3932 == 1) ? 0x1 : 0x0)))
   t76 = concat(0x0, (((((~(v3795) & ~(v3799)) == 1) ? 0x1 : 0x0) & ((v3932 == 1) ? 0x1 : 0x0)) | (((~(v3910) & ~(v3914)) == 1) ? 0x1 : 0x0)))
   t77 = concat(extract<63:8>(v3832), (((~(v3952) & ~(v3956)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v3960)
   t79 = zext<?>(v3969)
   t80 = concat(extract<63:8>(v3858), ((v3983 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, ((((~(v3812) & ~(v3816)) == 1) ? 0x1 : 0x0) & ((v3983 == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, (((((~(v3812) & ~(v3816)) == 1) ? 0x1 : 0x0) & ((v3983 == 1) ? 0x1 : 0x0)) | (((~(v3952) & ~(v3956)) == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, ((((((~(v3812) & ~(v3816)) == 1) ? 0x1 : 0x0) & ((v3983 == 1) ? 0x1 : 0x0)) | (((~(v3952) & ~(v3956)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3900)))
   t84 = concat(extract<63:8>(v3893), (extract<7:0>(v3892) + extract<7:0>(v3881)))
   t85 = concat(extract<63:8>(v3893), ((extract<7:0>(v3892) + extract<7:0>(v3881)) + (((((~(v3795) & ~(v3799)) == 1) ? 0x1 : 0x0) & ((v3932 == 1) ? 0x1 : 0x0)) | (((~(v3910) & ~(v3914)) == 1) ? 0x1 : 0x0))))
   t86 = concat(extract<63:8>(v3893), (((extract<7:0>(v3892) + extract<7:0>(v3881)) + (((((~(v3795) & ~(v3799)) == 1) ? 0x1 : 0x0) & ((v3932 == 1) ? 0x1 : 0x0)) | (((~(v3910) & ~(v3914)) == 1) ? 0x1 : 0x0))) - ((((((~(v3812) & ~(v3816)) == 1) ? 0x1 : 0x0) & ((v3983 == 1) ? 0x1 : 0x0)) | (((~(v3952) & ~(v3956)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3900))))
   t87 = zext<?>(v4033)
   t88 = zext<?>(v4042)
   t89 = zext<?>(v4045)
   t90 = zext<?>(v4053)
   t91 = (v4070 & v4068)
   t92 = (v4079 >> 0x24)
   t93 = (v3412 + v4088)
   t94 = (v4090 & v4068)
   t95 = zext<?>(v4107)
   t96 = zext<?>(v4110)
   t97 = (v4111 << 0x24)
   t98 = (v4119 | v4092)
   t99 = (v4189 - v4133)
  t100 = (v3412 + 0x130)
  t101 = (v4481 & v4068)
  t102 = zext<?>(v4504)
  t103 = (v4527 + v4489)
  t104 = (v4505 << 0x24)
  t105 = (v4535 + v4543)
  t106 = (v4558 - v4568)
  t107 = (v4580 + v4474)
  t108 = (v4626 - v4616)
  t109 = (v4633 - v4582)
  t110 = (v4649 + v4641)
  t111 = (v4616 + v4525)
  t112 = (v4659 + v4582)
  t113 = (v4667 + v4675)
  t114 = (v4700 * v3386)
  t115 = (v4706 & v4702)
  t116 = (v4708 + v4708)
  t117 = (v4702 + v4723)
  t118 = (v4725 + 0x2095c329)
  t119 = (v4727 - v4715)
  t120 = (v4754 & v4068)
  t121 = (v4735 & v4068)
  t122 = (v4770 & v4068)
  t123 = zext<?>(v4779)
  t124 = zext<?>(v4782)
  t125 = zext<?>(v4790)
  t126 = zext<?>(v4798)
  t127 = (v4799 << 0xb)
  t128 = (v4806 | v4791)
  t129 = (v4820 >> 0x24)
  t130 = (v4702 >> 0x23)
  t131 = zext<?>(v4836)
  t132 = zext<?>(v4852)
  t133 = zext<?>(v4869)
  t134 = zext<?>(v4878)
  t135 = zext<?>(v4889)
  t136 = zext<?>(v4897)
  t137 = (v4898 | v4813)
  t138 = concat(0x0, (((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0))
  t139 = (v4772 >> 0x19)
  t140 = zext<?>(v4936)
  t141 = zext<?>(v4952)
  t142 = (v4905 + v4723)
  t143 = (v4961 & v4068)
  t144 = zext<?>(v4978)
  t145 = zext<?>(v4987)
  t146 = (v4988 << 0x24)
  t147 = (v4996 | v4963)
  t148 = (v5057 + v5003)
  t149 = (v5458 - v5087)
  t150 = (v5087 + v4747)
  t151 = (v5482 + v5474)
  t152 = (v5484 + v5492)
  t153 = (v5508 ^ v5504)
  t154 = (v5510 * v5504)
  t155 = (v5521 >> 0x3c)
  t156 = (v5530 >> 0x20)
  t157 = (v5532 >> (zext<64>(extract<7:0>(v5523)) & 0x3f))
  t158 = (v5539 ^ v5517)
  t159 = (v5555 ^ v5553)
  t160 = (v5557 * v5553)
  t161 = (v5568 >> 0x3c)
  t162 = (v5577 >> 0x20)
  t163 = (v5579 >> (zext<64>(extract<7:0>(v5570)) & 0x3f))
  t164 = (v5546 * v5504)
  t165 = (v5586 ^ v5564)
  t166 = (v5597 * v5553)
  t167 = (v5612 ^ v5610)
  t168 = (v5614 * v5610)
  t169 = (v5625 >> 0x3c)
  t170 = (v5634 >> 0x20)
  t171 = (v5636 >> (zext<64>(extract<7:0>(v5627)) & 0x3f))
  t172 = (v5643 ^ v5621)
  t173 = (v5650 * v5610)
  t174 = (v5657 ^ v5593)
  t175 = (v5668 ^ v5661)
  t176 = (v5679 ^ v5677)
  t177 = (v5681 * v5677)
  t178 = (v5692 >> 0x3c)
  t179 = (v5701 >> 0x20)
  t180 = (v5703 >> (zext<64>(extract<7:0>(v5694)) & 0x3f))
  t181 = (v5710 ^ v5688)
  t182 = (v5717 * v5677)
  t183 = (v5724 ^ v5593)
  t184 = (v5735 ^ v5728)
  t185 = (v5608 ^ v5593)
  t186 = (v5762 + v5744)
  t187 = (v5737 | v5670)
  t188 = concat(0x0, ((v5784 == 1) ? 0x1 : 0x0))
  t189 = (v5790 ^ v5788)
  t190 = (v5792 * v5788)
  t191 = (v5803 >> 0x3c)
  t192 = (v5812 >> 0x20)
  t193 = (v5814 >> (zext<64>(extract<7:0>(v5805)) & 0x3f))
  t194 = (v5821 ^ v5799)
  t195 = (v5856 * v5788)
  t196 = (v5863 ^ v5593)
  t197 = concat(0x0, ((v5882 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v5888)
  t199 = (v5764 * v5896)
  t200 = (v6132 - v6104)
  t201 = concat(extract<63:8>(v5896), 0x0)
  t202 = (v6142 + v6104)
  t203 = (v6349 - v6341)
  t204 = (v6359 + v6351)
  t205 = (v6653 - v6373)
  t206 = (v6782 - v6373)
  t207 = (v6789 - v6676)
  t208 = (v6809 ^ v6805)
  t209 = (v6811 * v6805)
  t210 = (v6822 >> 0x3c)
  t211 = (v6831 >> 0x20)
  t212 = (v6833 >> (zext<64>(extract<7:0>(v6824)) & 0x3f))
  t213 = (v6847 + v6797)
  t214 = (v6840 ^ v6818)
  t215 = (v6857 * v6805)
  t216 = (v6870 ^ v6868)
  t217 = (v6872 * v6868)
  t218 = (v6883 >> 0x3c)
  t219 = (v6892 >> 0x20)
  t220 = (v6894 >> (zext<64>(extract<7:0>(v6885)) & 0x3f))
  t221 = (v6901 ^ v6879)
  t222 = (v6908 * v6868)
  t223 = (v6864 ^ v6915)
  t224 = (v6926 ^ v6919)
  t225 = (v6937 ^ v6935)
  t226 = (v6939 * v6935)
  t227 = (v6950 >> 0x3c)
  t228 = (v6959 >> 0x20)
  t229 = (v6961 >> (zext<64>(extract<7:0>(v6952)) & 0x3f))
  t230 = (v6968 ^ v6946)
  t231 = (v6975 * v6935)
  t232 = (v6982 ^ v6915)
  t233 = (v6993 ^ v6986)
  t234 = (v7017 + v6373)
  t235 = (v7027 - v7019)
  t236 = (v6995 | v6928)
  t237 = concat(0xa4b258, ((v7059 == 1) ? 0x1 : 0x0))
  t238 = (v7065 ^ v7063)
  t239 = (v7067 * v7063)
  t240 = (v7078 >> 0x3c)
  t241 = (v7087 >> 0x20)
  t242 = (v7089 >> (zext<64>(extract<7:0>(v7080)) & 0x3f))
  t243 = concat(0xa4b258, (((v7059 == 1) ? 0x1 : 0x0) & 0x1))
  t244 = (v7096 ^ v7074)
  t245 = (v7110 * v7063)
  t246 = (v7117 ^ v6915)
  t247 = concat(0x0, ((v7143 == 1) ? 0x1 : 0x0))
  t248 = (v7149 ^ v7147)
  t249 = (v7151 * v7147)
  t250 = (v7162 >> 0x3c)
  t251 = (v7171 >> 0x20)
  t252 = (v7173 >> (zext<64>(extract<7:0>(v7164)) & 0x3f))
  t253 = zext<?>(v7188)
  t254 = zext<?>(v7193)
  t255 = (v7180 ^ v7158)
  t256 = (v7201 * v7147)
  t257 = (v7208 ^ v6915)
  t258 = (v7230 - v6373)
  t259 = (v7232 - v6676)
  t260 = (v7248 - v7050)
  t261 = (v7264 + v7256)
  t262 = (v7019 + v3308)
  t263 = (v7274 + v7050)
  t264 = (v7266 * v7194)
  t265 = (v7282 + v7294)
  t266 = (v7296 + v7290)
  t267 = (v7353 * v7349)
  t268 = (v7359 * v7349)
  t269 = (v7365 * v7347)
  t270 = (v7355 + v7367)
  t271 = (v7379 * v7347)
  t272 = (v7381 + v7361)
  t273 = (v7371 + v7395)
  t274 = (v7361 - v7395)
  t275 = (v7417 * v7347)
  t276 = (v7347 * v7415)
  t277 = (v7423 + v3347)
  t278 = (v7438 + v7431)
  t279 = (v7419 + v7407)
  t280 = (v7446 + v7407)
  t281 = (v7486 + v7478)
  t282 = (v7496 + v7514)
  t283 = (v7504 - v7514)
  t284 = (v7526 * v7194)
  t285 = (v7534 + v7518)
  t286 = (v7612 + v7576)
  t287 = (v7614 * v5889)
  t288 = (v7646 | v7194)
  t289 = (v7680 + v7576)
  t290 = (v7682 - v7622)
  t291 = (v7690 * v7673)
  t292 = (v7622 + v7599)
  t293 = (v7702 + v7698)
  t294 = (v7731 - v7729)
  t295 = (v7747 - v7741)
  t296 = (v7729 + v7763)
  t297 = (v7773 - v7763)
  t298 = (v7777 + v7793)
  t299 = (v7793 + v7763)
  t300 = (v7653 | v7194)
  t301 = -(v7805)
  t302 = (v7831 * v7813)
  t303 = (v7839 + v7797)
  t304 = (v7851 * v3360)
  t305 = (v7853 * v7673)
  t306 = (v7857 + v3675)
  t307 = zext<?>(v7888)
  t308 = zext<?>(v7900)
  t309 = zext<?>(v7905)
  t310 = zext<?>(v7928)
  t311 = zext<?>(v7936)
  t312 = zext<?>(v7947)
  t313 = zext<?>(v7960)
  t314 = zext<?>(v7968)
  t315 = zext<?>(v7979)
  t316 = zext<?>(v7990)
  t317 = zext<?>(v8010)
  t318 = zext<?>(v8018)
  t319 = zext<?>(v8033)
  t320 = zext<?>(v8041)
  t321 = zext<?>(v8056)
  t322 = zext<?>(v8064)
  t323 = zext<?>(v8081)
  t324 = zext<?>(v8084)
  t325 = zext<?>(v8092)
  t326 = zext<?>(v8095)
  t327 = zext<?>(v8127)
  t328 = zext<?>(v8137)
  t329 = zext<?>(v8153)
  t330 = zext<?>(v8180)
  t331 = zext<?>(v8183)
  t332 = zext<?>(v8201)
  t333 = zext<?>(v8226)
  t334 = zext<?>(v8237)
  t335 = concat(0x0, (((~(v8254) & ~(v8258)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v8337)
  t337 = zext<?>(v8346)
  t338 = zext<?>(v8349)
  t339 = zext<?>(v8358)
  t340 = (v8359 << 0x15)
  t341 = (v8065 | v8367)
  t342 = (v8374 & v8381)
  t343 = (v8406 * v8399)
  t344 = (v8412 * v8399)
  t345 = (v8418 * v8426)
  t346 = (v8408 + v8428)
  t347 = (v8414 - v8428)
  t348 = (v8448 + v8440)
  t349 = (v8440 + v5440)
  t350 = (v8432 + v8502)
  t351 = (v8460 - v8502)
  t352 = (v8476 - v8502)
  t353 = (v8484 - v8502)
  t354 = (v8492 - v8502)
  t355 = (v8554 + v8588)
  t356 = (v8570 - v8588)
  t357 = (v8578 - v8588)
  t358 = (v8622 + v8646)
  t359 = (v8658 - v8646)
  t360 = (v8660 * v8668)
  t361 = (v8670 + v8650)
  t362 = (v8693 * v5003)
  t363 = (v8695 - v8699)
  t364 = (v8713 * v8699)
  t365 = (v8715 - v8709)
  t366 = (v8739 * v8699)
  t367 = (v8699 + v8731)
  t368 = (v8741 - v8731)
  t369 = (v8745 + v8761)
  t370 = (v8761 + v8731)
  t371 = -(v8773)
  t372 = (v8781 * v8789)
  t373 = (v8791 + v8765)
  t374 = (v8814 + v8816)
  t375 = (v8818 * v8426)
  t376 = (v8830 * v8832)
  t377 = (v8834 + v8816)
  t378 = (v8838 - v8826)
  t379 = (v8858 * v8832)
  t380 = (v8860 + v8816)
  t381 = (v8816 + v8832)
  t382 = (v8864 - v8826)
  t383 = (v8882 - v8854)
  t384 = (v8872 - v8826)
  t385 = (v8902 - v8854)
  t386 = (v8910 - v8898)
  t387 = (v8918 * v8789)
  t388 = (v8880 + v7591)
  t389 = (v8930 + v8854)
  t390 = (v8938 + v8898)
  t391 = (v8946 + v8926)
  t392 = (v8977 + v5744)
  t393 = (v8985 * v8426)
  t394 = (v8975 - v8993)
  t395 = (v9015 + v9007)
  t396 = (v9029 + v9007)
  t397 = (v9031 - v9025)
  t398 = (v9049 + v9047)
  t399 = (v9065 - v9063)
  t400 = (v9075 + v9067)
  t401 = (v9007 + v7212)
  t402 = (v9085 - v9025)
  t403 = (v9101 - v9109)
  t404 = (v9121 + v9113)
  t405 = (v8993 + v9063)
  t406 = (v9131 + v9109)
  t407 = (v9147 + v9139)
  t408 = (v9123 * v8668)
  t409 = (v9149 + v9157)
  t410 = (v9204 * v8426)
  t411 = (v9210 * v8426)
  t412 = (v9216 + v9212)
  t413 = (v9212 - v9226)
  t414 = (v9238 + v9230)
  t415 = (v9260 + v9252)
  t416 = (v9262 + 0x394b2)
  t417 = (v9252 - v9278)
  t418 = (v9290 + v9282)
  t419 = (v9312 + v9304)
  t420 = (v9304 - v9322)
  t421 = (v9334 + v9326)
  t422 = (v9336 * v8668)
  t423 = (v9206 + v3347)
  t424 = (v9348 + v9226)
  t425 = (v9364 + v9278)
  t426 = (v9380 + v9322)
  t427 = (v9388 + v9344)
  t428 = (v9404 + v9396)
  t429 = (v9406 + v7304)
  t430 = extract<63:56>(v2048)
  t431 = extract<55:48>(v2048)
  t432 = extract<47:40>(v2048)
  t433 = extract<39:32>(v2048)
  t434 = extract<31:24>(v2048)
  t435 = extract<23:16>(v2048)
  t436 = extract<15:8>(v2048)
  t437 = extract<63:56>(v2050)
  t438 = extract<55:48>(v2050)
  t439 = extract<47:40>(v2050)
  t440 = extract<39:32>(v2050)
  t441 = extract<31:24>(v2050)
  t442 = extract<23:16>(v2050)
  t443 = extract<15:8>(v2050)
  t444 = extract<63:56>(v2054)
  t445 = extract<55:48>(v2054)
  t446 = extract<47:40>(v2054)
  t447 = extract<39:32>(v2054)
  t448 = extract<31:24>(v2054)
  t449 = extract<23:16>(v2054)
  t450 = extract<15:8>(v2054)
  t451 = extract<63:56>(v2058)
  t452 = extract<55:48>(v2058)
  t453 = extract<47:40>(v2058)
  t454 = extract<39:32>(v2058)
  t455 = extract<31:24>(v2058)
  t456 = extract<23:16>(v2058)
  t457 = extract<15:8>(v2058)
  t458 = extract<63:56>(v2056)
  t459 = extract<55:48>(v2056)
  t460 = extract<47:40>(v2056)
  t461 = extract<39:32>(v2056)
  t462 = extract<31:24>(v2056)
  t463 = extract<23:16>(v2056)
  t464 = extract<15:8>(v2056)
  t465 = extract<63:56>(v2051)
  t466 = extract<55:48>(v2051)
  t467 = extract<47:40>(v2051)
  t468 = extract<39:32>(v2051)
  t469 = extract<31:24>(v2051)
  t470 = extract<23:16>(v2051)
  t471 = extract<15:8>(v2051)
  t472 = extract<63:56>(v2053)
  t473 = extract<55:48>(v2053)
  t474 = extract<47:40>(v2053)
  t475 = extract<39:32>(v2053)
  t476 = extract<31:24>(v2053)
  t477 = extract<23:16>(v2053)
  t478 = extract<15:8>(v2053)
  t479 = extract<63:56>(v2055)
  t480 = extract<55:48>(v2055)
  t481 = extract<47:40>(v2055)
  t482 = extract<39:32>(v2055)
  t483 = extract<31:24>(v2055)
  t484 = extract<23:16>(v2055)
  t485 = extract<15:8>(v2055)
  t486 = extract<63:56>(v2057)
  t487 = extract<55:48>(v2057)
  t488 = extract<47:40>(v2057)
  t489 = extract<39:32>(v2057)
  t490 = extract<31:24>(v2057)
  t491 = extract<23:16>(v2057)
  t492 = extract<15:8>(v2057)
  t493 = extract<63:56>(v2403)
  t494 = extract<55:48>(v2403)
  t495 = extract<47:40>(v2403)
  t496 = extract<39:32>(v2403)
  t497 = extract<31:24>(v2403)
  t498 = extract<23:16>(v2403)
  t499 = extract<15:8>(v2403)
  t500 = extract<63:56>(v2059)
  t501 = extract<55:48>(v2059)
  t502 = extract<47:40>(v2059)
  t503 = extract<39:32>(v2059)
  t504 = extract<31:24>(v2059)
  t505 = extract<23:16>(v2059)
  t506 = extract<15:8>(v2059)
  t507 = extract<63:56>(v2049)
  t508 = extract<55:48>(v2049)
  t509 = extract<47:40>(v2049)
  t510 = extract<39:32>(v2049)
  t511 = extract<31:24>(v2049)
  t512 = extract<23:16>(v2049)
  t513 = extract<15:8>(v2049)
  t514 = extract<63:56>(v2792)
  t515 = extract<55:48>(v2792)
  t516 = extract<47:40>(v2792)
  t517 = extract<39:32>(v2792)
  t518 = extract<31:24>(v2792)
  t519 = extract<23:16>(v2792)
  t520 = extract<15:8>(v2792)
  t521 = extract<63:56>(v2864)
  t522 = extract<55:48>(v2864)
  t523 = extract<47:40>(v2864)
  t524 = extract<39:32>(v2864)
  t525 = extract<31:24>(v2864)
  t526 = extract<23:16>(v2864)
  t527 = extract<15:8>(v2864)
  t528 = extract<63:56>(v2993)
  t529 = extract<55:48>(v2993)
  t530 = extract<47:40>(v2993)
  t531 = extract<39:32>(v2993)
  t532 = extract<31:24>(v2993)
  t533 = extract<23:16>(v2993)
  t534 = extract<15:8>(v2993)
  t535 = extract<31:0>(v3030)
  t536 = (v3036 & 0x27ed)
  t537 = (v3039 + v3039)
  t538 = extract<31:0>((v3030 + v3034))
  t539 = (v3056 & 0x7fff)
  t540 = -(v3047)
  t541 = extract<31:0>((v3030 + v3070))
  t542 = (v3078 + 0x27ed)
  t543 = (v3081 & 0x7fff)
  t544 = (v3098 >> 0xf)
  t545 = (v3109 >> 0xe)
  t546 = (v3112 & 0x2c3e)
  t547 = (v3061 - 0x27ed)
  t548 = (extract<15:0>(v3090) - extract<15:0>(v3061))
  t549 = (v3101 + extract<31:0>(v3143))
  t550 = extract<31:0>((v3163 + v3171))
  t551 = (v3173 - v3120)
  t552 = (v3178 - extract<31:0>(v3160))
  t553 = (v3187 << 0xf)
  t554 = (v3200 | v3090)
  t555 = (v3173 & 0x7fff)
  t556 = (v3187 & 0x7fff)
  t557 = extract<63:56>(v3030)
  t558 = extract<55:48>(v3030)
  t559 = extract<47:40>(v3030)
  t560 = extract<39:32>(v3030)
  t561 = extract<31:24>(v3030)
  t562 = extract<23:16>(v3030)
  t563 = extract<15:8>(v3030)
  t564 = (v3232 >> 0x1e)
  t565 = (v3162 & 0x7fff)
  t566 = (v3216 - 0x561f)
  t567 = (extract<15:0>(v3224) - extract<15:0>(v3216))
  t568 = extract<63:56>(v3321)
  t569 = extract<55:48>(v3321)
  t570 = extract<47:40>(v3321)
  t571 = extract<39:32>(v3321)
  t572 = extract<31:24>(v3321)
  t573 = extract<23:16>(v3321)
  t574 = extract<15:8>(v3321)
  t575 = extract<63:56>(v3360)
  t576 = extract<55:48>(v3360)
  t577 = extract<47:40>(v3360)
  t578 = extract<39:32>(v3360)
  t579 = extract<31:24>(v3360)
  t580 = extract<23:16>(v3360)
  t581 = extract<15:8>(v3360)
  t582 = extract<63:56>(v3386)
  t583 = extract<55:48>(v3386)
  t584 = extract<47:40>(v3386)
  t585 = extract<39:32>(v3386)
  t586 = extract<31:24>(v3386)
  t587 = extract<23:16>(v3386)
  t588 = extract<15:8>(v3386)
  t589 = extract<63:56>(v3399)
  t590 = extract<55:48>(v3399)
  t591 = extract<47:40>(v3399)
  t592 = extract<39:32>(v3399)
  t593 = extract<31:24>(v3399)
  t594 = extract<23:16>(v3399)
  t595 = extract<15:8>(v3399)
  t596 = extract<63:56>(v3414)
  t597 = extract<55:48>(v3414)
  t598 = extract<47:40>(v3414)
  t599 = extract<39:32>(v3414)
  t600 = extract<31:24>(v3414)
  t601 = extract<23:16>(v3414)
  t602 = extract<15:8>(v3414)
  t603 = extract<31:24>(v3429)
  t604 = extract<23:16>(v3429)
  t605 = extract<15:8>(v3429)
  t606 = extract<31:0>(v3429)
  t607 = (v3120 | extract<31:0>(v3160))
  t608 = -(v3438)
  t609 = (v3446 & 0x7fff)
  t610 = (((((v3272 == 1) ? 0x1 : 0x0) | (((v3137 == 1) ? 0x1 : 0x0) & ((v3259 == 1) ? 0x1 : 0x0))) + extract<7:0>(v3246)) - ((((((~(v3154) & ~(v3158)) == 1) ? 0x1 : 0x0) & ((v3460 == 1) ? 0x1 : 0x0)) | (((~(v3289) & ~(v3293)) == 1) ? 0x1 : 0x0)) + zext<?>(v3486)))
  t611 = zext<?>(v3496)
  t612 = (v3497 << 0x1e)
  t613 = (v3208 & 0x3fffffff)
  t614 = (v3510 | v3500)
  t615 = extract<31:24>(v3518)
  t616 = extract<23:16>(v3518)
  t617 = extract<15:8>(v3518)
  t618 = (v3518 & extract<31:0>(v3658))
  t619 = extract<31:0>((v3594 + v3658))
  t620 = (v3672 - v3664)
  t621 = (v3679 - v3664)
  t622 = (v3518 & 0x7fff)
  t623 = (v3672 & 0x7fff)
  t624 = (v3688 & 0x7fff)
  t625 = (v3518 >> 0xf)
  t626 = (v3725 & 0x7fff)
  t627 = extract<31:0>(v3675)
  t628 = extract<63:56>(v3675)
  t629 = extract<55:48>(v3675)
  t630 = extract<47:40>(v3675)
  t631 = extract<39:32>(v3675)
  t632 = extract<31:24>(v3675)
  t633 = extract<23:16>(v3675)
  t634 = extract<15:8>(v3675)
  t635 = (v3743 >> 0xf)
  t636 = (v3725 + v3759)
  t637 = (v3664 >> 0xe)
  t638 = (extract<15:0>(v3699) - extract<15:0>(v3707))
  t639 = (extract<15:0>(v3715) - extract<15:0>(v3707))
  t640 = (v3767 + extract<31:0>(v3801))
  t641 = (v3820 & 0x7fff)
  t642 = (v3820 - v3778)
  t643 = (v3839 - extract<31:0>(v3818))
  t644 = (0x7fff & v3848)
  t645 = (v3848 << 0xf)
  t646 = (v3865 | v3715)
  t647 = (v3518 >> 0x1e)
  t648 = extract<31:0>(v3746)
  t649 = (v3889 >> 0x1e)
  t650 = (v3664 >> 0x1d)
  t651 = (extract<15:0>(v3735) - extract<15:0>(v3831))
  t652 = (v3759 + extract<31:0>(v3801))
  t653 = (v3918 & 0x7fff)
  t654 = (extract<15:0>(v3857) - extract<15:0>(v3831))
  t655 = (v3778 + extract<31:0>(v3818))
  t656 = -(v3960)
  t657 = (v3969 & 0x7fff)
  t658 = (v3873 & 0x3fffffff)
  t659 = (((extract<7:0>(v3892) + extract<7:0>(v3881)) + (((((~(v3795) & ~(v3799)) == 1) ? 0x1 : 0x0) & ((v3932 == 1) ? 0x1 : 0x0)) | (((~(v3910) & ~(v3914)) == 1) ? 0x1 : 0x0))) - ((((((~(v3812) & ~(v3816)) == 1) ? 0x1 : 0x0) & ((v3983 == 1) ? 0x1 : 0x0)) | (((~(v3952) & ~(v3956)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3900)))
  t660 = zext<?>(v4041)
  t661 = (v4042 << 0x1e)
  t662 = (v4033 | v4045)
  t663 = extract<31:24>(v4053)
  t664 = extract<23:16>(v4053)
  t665 = extract<15:8>(v4053)
  t666 = (v4092 - v4088)
  t667 = extract<31:0>(v4081)
  t668 = (v4107 + zext<?>(v4101))
  t669 = extract<63:56>(v4126)
  t670 = extract<55:48>(v4126)
  t671 = extract<47:40>(v4126)
  t672 = extract<39:32>(v4126)
  t673 = extract<31:24>(v4126)
  t674 = extract<23:16>(v4126)
  t675 = extract<15:8>(v4126)
  t676 = extract<63:56>(v4201)
  t677 = extract<55:48>(v4201)
  t678 = extract<47:40>(v4201)
  t679 = extract<39:32>(v4201)
  t680 = extract<31:24>(v4201)
  t681 = extract<23:16>(v4201)
  t682 = extract<15:8>(v4201)
  t683 = (v4489 - v4072)
  t684 = (extract<31:0>(v4081) + zext<?>(v4498))
  t685 = extract<63:56>(v4679)
  t686 = extract<55:48>(v4679)
  t687 = extract<47:40>(v4679)
  t688 = extract<39:32>(v4679)
  t689 = extract<31:24>(v4679)
  t690 = extract<23:16>(v4679)
  t691 = extract<15:8>(v4679)
  t692 = extract<31:0>(v4737)
  t693 = (v4779 & 0x3ffff)
  t694 = (v4782 << 0xb)
  t695 = (extract<31:0>(v4737) & 0x1fc0000)
  t696 = (extract<31:0>(v4829) & 0xb21eb3)
  t697 = (v4763 - v4756)
  t698 = (extract<31:0>(v4822) + zext<?>(v4846))
  t699 = (v4763 - v4772)
  t700 = (v4852 - (v4836 + zext<?>(v4863)))
  t701 = (v4869 + 0x8590f59)
  t702 = (v4878 & 0xffe0000)
  t703 = (v4889 >> 0x11)
  t704 = (v4813 - v4905)
  t705 = (v4878 << 0xb)
  t706 = (v4813 - v4791)
  t707 = ((extract<31:0>(v4929) + v4936) + zext<?>(v4946))
  t708 = (v4963 - v4723)
  t709 = ((v4952 + extract<31:0>(v4927)) + zext<?>(v4972))
  t710 = (v4978 + 0x726f5e1)
  t711 = extract<63:56>(v5003)
  t712 = extract<55:48>(v5003)
  t713 = extract<47:40>(v5003)
  t714 = extract<39:32>(v5003)
  t715 = extract<31:24>(v5003)
  t716 = extract<23:16>(v5003)
  t717 = extract<15:8>(v5003)
  t718 = extract<63:56>(v5744)
  t719 = extract<55:48>(v5744)
  t720 = extract<47:40>(v5744)
  t721 = extract<39:32>(v5744)
  t722 = extract<31:24>(v5744)
  t723 = extract<23:16>(v5744)
  t724 = extract<15:8>(v5744)
  t725 = (v5867 - v5874)
  t726 = (extract<31:0>(v5886) & extract<31:0>(v5786))
  t727 = extract<63:56>(v5889)
  t728 = extract<55:48>(v5889)
  t729 = extract<47:40>(v5889)
  t730 = extract<39:32>(v5889)
  t731 = extract<31:24>(v5888)
  t732 = extract<23:16>(v5888)
  t733 = extract<15:8>(v5888)
  t734 = extract<63:56>(v5496)
  t735 = extract<55:48>(v5496)
  t736 = extract<47:40>(v5496)
  t737 = extract<39:32>(v5496)
  t738 = extract<31:24>(v5496)
  t739 = extract<23:16>(v5496)
  t740 = extract<15:8>(v5496)
  t741 = (v7121 - v7128)
  t742 = (((v7059 == 1) ? 0x1 : 0x0) & 0x1)
  t743 = zext<?>(v7187)
  t744 = (extract<31:0>(v7191) & v7188)
  t745 = extract<63:56>(v7212)
  t746 = extract<55:48>(v7212)
  t747 = extract<47:40>(v7212)
  t748 = extract<39:32>(v7212)
  t749 = extract<31:24>(v7212)
  t750 = extract<23:16>(v7212)
  t751 = extract<15:8>(v7212)
  t752 = extract<63:56>(v7304)
  t753 = extract<55:48>(v7304)
  t754 = extract<47:40>(v7304)
  t755 = extract<39:32>(v7304)
  t756 = extract<31:24>(v7304)
  t757 = extract<23:16>(v7304)
  t758 = extract<15:8>(v7304)
  t759 = extract<63:56>(v7538)
  t760 = extract<55:48>(v7538)
  t761 = extract<47:40>(v7538)
  t762 = extract<39:32>(v7538)
  t763 = extract<31:24>(v7538)
  t764 = extract<23:16>(v7538)
  t765 = extract<15:8>(v7538)
  t766 = extract<63:56>(v7194)
  t767 = extract<55:48>(v7194)
  t768 = extract<47:40>(v7194)
  t769 = extract<39:32>(v7194)
  t770 = extract<31:24>(v7193)
  t771 = extract<23:16>(v7193)
  t772 = extract<15:8>(v7193)
  t773 = extract<63:56>(v7710)
  t774 = extract<55:48>(v7710)
  t775 = extract<47:40>(v7710)
  t776 = extract<39:32>(v7710)
  t777 = extract<31:24>(v7710)
  t778 = extract<23:16>(v7710)
  t779 = extract<15:8>(v7710)
  t780 = extract<63:56>(v7813)
  t781 = extract<55:48>(v7813)
  t782 = extract<47:40>(v7813)
  t783 = extract<39:32>(v7813)
  t784 = extract<31:24>(v7813)
  t785 = extract<23:16>(v7813)
  t786 = extract<15:8>(v7813)
  t787 = extract<63:56>(v7861)
  t788 = extract<55:48>(v7861)
  t789 = extract<47:40>(v7861)
  t790 = extract<39:32>(v7861)
  t791 = extract<31:24>(v7861)
  t792 = extract<23:16>(v7861)
  t793 = extract<15:8>(v7861)
  t794 = extract<31:0>(v7886)
  t795 = extract<31:0>((v7901 + v7367))
  t796 = (v7900 & extract<31:0>(v7367))
  t797 = (v7928 + v7928)
  t798 = (v7905 - v7936)
  t799 = (v7947 & 0x1e071)
  t800 = (v7960 + v7960)
  t801 = (v7947 + 0x1e071)
  t802 = (v7979 - v7968)
  t803 = (v7900 & 0x1fffff)
  t804 = (v7905 & 0x1fffff)
  t805 = extract<31:24>(v8018)
  t806 = extract<23:16>(v8018)
  t807 = extract<15:8>(v8018)
  t808 = (v7947 & 0x1fffff)
  t809 = extract<31:24>(v8041)
  t810 = extract<23:16>(v8041)
  t811 = extract<15:8>(v8041)
  t812 = (v7979 & 0x1fffff)
  t813 = (v7990 & 0x1fffff)
  t814 = extract<31:0>(v7903)
  t815 = (v8081 >> 0x15)
  t816 = extract<31:0>(v7367)
  t817 = (v8092 >> 0x15)
  t818 = (extract<31:0>(v7367) >> 0x14)
  t819 = (v8033 >> 0x14)
  t820 = (v8084 + zext<?>(v8147))
  t821 = extract<31:0>((v8138 + (v8172 * 0x2)))
  t822 = (v8180 & v8127)
  t823 = (v8018 - v8033)
  t824 = ((v8153 + v8095) + zext<?>(v8195))
  t825 = (v8018 - v8041)
  t826 = (v8201 - (v8183 + zext<?>(v8220)))
  t827 = (v8226 & 0x223)
  t828 = (v8064 - v8056)
  t829 = (v8056 - 0x1e071)
  t830 = extract<63:56>(v8274)
  t831 = extract<55:48>(v8274)
  t832 = extract<47:40>(v8274)
  t833 = extract<39:32>(v8274)
  t834 = extract<31:24>(v8274)
  t835 = extract<23:16>(v8274)
  t836 = extract<15:8>(v8274)
  t837 = extract<63:56>(v8287)
  t838 = extract<55:48>(v8287)
  t839 = extract<47:40>(v8287)
  t840 = extract<39:32>(v8287)
  t841 = extract<31:24>(v8287)
  t842 = extract<23:16>(v8287)
  t843 = extract<15:8>(v8287)
  t844 = extract<63:56>(v8300)
  t845 = extract<55:48>(v8300)
  t846 = extract<47:40>(v8300)
  t847 = extract<39:32>(v8300)
  t848 = extract<31:24>(v8300)
  t849 = extract<23:16>(v8300)
  t850 = extract<15:8>(v8300)
  t851 = extract<63:56>(v7843)
  t852 = extract<55:48>(v7843)
  t853 = extract<47:40>(v7843)
  t854 = extract<39:32>(v7843)
  t855 = extract<31:24>(v7843)
  t856 = extract<23:16>(v7843)
  t857 = extract<15:8>(v7843)
  t858 = extract<63:56>(v8324)
  t859 = extract<55:48>(v8324)
  t860 = extract<47:40>(v8324)
  t861 = extract<39:32>(v8324)
  t862 = extract<31:24>(v8324)
  t863 = extract<23:16>(v8324)
  t864 = extract<15:8>(v8324)
  t865 = (v8226 + zext<?>(v8266))
  t866 = extract<31:0>((v8260 + (v8238 * 0x2)))
  t867 = (v8337 - v8346)
  t868 = (v8349 + 0x223)
  t869 = extract<63:56>(v8674)
  t870 = extract<55:48>(v8674)
  t871 = extract<47:40>(v8674)
  t872 = extract<39:32>(v8674)
  t873 = extract<31:24>(v8674)
  t874 = extract<23:16>(v8674)
  t875 = extract<15:8>(v8674)
  t876 = extract<63:56>(v8795)
  t877 = extract<55:48>(v8795)
  t878 = extract<47:40>(v8795)
  t879 = extract<39:32>(v8795)
  t880 = extract<31:24>(v8795)
  t881 = extract<23:16>(v8795)
  t882 = extract<15:8>(v8795)
  t883 = extract<63:56>(v8954)
  t884 = extract<55:48>(v8954)
  t885 = extract<47:40>(v8954)
  t886 = extract<39:32>(v8954)
  t887 = extract<31:24>(v8954)
  t888 = extract<23:16>(v8954)
  t889 = extract<15:8>(v8954)
  t890 = extract<63:56>(v9161)
  t891 = extract<55:48>(v9161)
  t892 = extract<47:40>(v9161)
  t893 = extract<39:32>(v9161)
  t894 = extract<31:24>(v9161)
  t895 = extract<23:16>(v9161)
  t896 = extract<15:8>(v9161)
  t897 = extract<7:0>(v9480)
  t898 = (0x2 * extract<7:0>(v9480))
  t899 = (0x3 * extract<7:0>(v9480))
  t900 = (0x4 * extract<7:0>(v9480))
  t901 = (0x5 * extract<7:0>(v9480))
  t902 = (0x6 * extract<7:0>(v9480))
  t903 = (0x7 * extract<7:0>(v9480))
  t904 = (0x8 * extract<7:0>(v9480))
  t905 = (0x9 * extract<7:0>(v9480))
  t906 = (0xa * extract<7:0>(v9480))
  t907 = (0xb * extract<7:0>(v9480))
  t908 = (0xc * extract<7:0>(v9480))
  t909 = (0xd * extract<7:0>(v9480))
  t910 = (0xe * extract<7:0>(v9480))
  t911 = (0xf * extract<7:0>(v9480))
  t912 = (0x10 * extract<7:0>(v9480))
  t913 = (0x11 * extract<7:0>(v9480))
  t914 = (0x12 * extract<7:0>(v9480))
  t915 = (0x13 * extract<7:0>(v9480))
  t916 = (0x14 * extract<7:0>(v9480))
  t917 = (0x15 * extract<7:0>(v9480))
  t918 = (0x16 * extract<7:0>(v9480))
  t919 = (0x17 * extract<7:0>(v9480))
  t920 = (0x18 * extract<7:0>(v9480))
  t921 = (0x19 * extract<7:0>(v9480))
  t922 = (0x1a * extract<7:0>(v9480))
  t923 = (0x1b * extract<7:0>(v9480))
  t924 = (0x1c * extract<7:0>(v9480))
  t925 = (0x1d * extract<7:0>(v9480))
  t926 = (0x1e * extract<7:0>(v9480))
  t927 = (0x1f * extract<7:0>(v9480))
  t928 = (0x20 * extract<7:0>(v9480))
  t929 = (0x21 * extract<7:0>(v9480))
  t930 = (0x22 * extract<7:0>(v9480))
  t931 = (0x23 * extract<7:0>(v9480))
  t932 = (0x24 * extract<7:0>(v9480))
  t933 = (0x25 * extract<7:0>(v9480))
  t934 = (0x26 * extract<7:0>(v9480))
  t935 = (0x27 * extract<7:0>(v9480))
  t936 = (0x28 * extract<7:0>(v9480))
  t937 = (0x29 * extract<7:0>(v9480))
  t938 = (0x2a * extract<7:0>(v9480))
  t939 = (0x2b * extract<7:0>(v9480))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f9d2ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428d72da: mov rbp, rsp
    rbp = v2770;

    // 0x1428d72e4: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1428d72f0: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1428d72f8: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1428d7334: mov r9, rdx
    r9 = v2860;

    // 0x1428d7337: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1428d7350: mov rax, rdx
    rax = v2879;

    // 0x1428d7353: mov rbx, rdx
    rbx = v2879;

    // 0x1428d736a: imul rdx, r9
    rdx = v2912;

    // 0x1428d7389: mov rax, rbx
    rax = v2889;

    // 0x1428d73a6: imul rax, rsi
    rax = t1;

    // 0x1428d73ae: imul rdx, r9
    rdx = v2983;

    // 0x1428d73c2: imul rax, rcx
    rax = t2;

    // 0x1428d73cb: mov esi, eax
    rsi = t3;

    // 0x1428d73cd: and esi, ecx
    rsi = t4;

    // 0x1428d73cf: add esi, esi
    rsi = t5;

    // 0x1428d73d1: lea r11d, [rax + rcx]
    r11 = t6;

    // 0x1428d73da: and r11d, edx
    r11 = t7;

    // 0x1428d73dd: neg esi
    rsi = t8;

    // 0x1428d73df: lea r14d, [rax + rsi]
    r14 = t9;

    // 0x1428d73e3: add r14d, 0x27ed
    r14 = t10;

    // 0x1428d73ea: and r14d, edx
    r14 = t11;

    // 0x1428d73ed: mov r8d, eax
    r8 = t12;

    // 0x1428d73f0: shr r8d, 0xf
    r8 = t13;

    // 0x1428d73f4: mov r9d, eax
    r9 = t14;

    // 0x1428d73f7: shr r9d, 0xe
    r9 = t15;

    // 0x1428d73fb: and r9d, 0x2c3e
    r9 = t16;

    // 0x1428d7407: setb sil
    rsi = t17;

    // 0x1428d7411: seta bl
    rbx = t18;

    // 0x1428d7414: add r8d, esi
    r8 = t19;

    // 0x1428d741d: lea r11d, [r8 + r13]
    r11 = t20;

    // 0x1428d7421: mov r15d, r11d
    r15 = t20;

    // 0x1428d7424: sub r11d, r9d
    r11 = t21;

    // 0x1428d7427: sub r11d, ebx
    r11 = t22;

    // 0x1428d742a: mov rcx, r12
    rcx = v2673;

    // 0x1428d742d: mov r12d, r11d
    r12 = t22;

    // 0x1428d7430: shl r11d, 0xf
    r11 = t23;

    // 0x1428d7434: or r11d, r14d
    r11 = t24;

    // 0x1428d7437: and r15d, edx
    r15 = t25;

    // 0x1428d743a: and r12d, edx
    r12 = t26;

    // 0x1428d743d: mov r14d, eax
    r14 = t27;

    // 0x1428d7447: shr r14d, 0x1e
    r14 = t28;

    // 0x1428d7452: sete r8b
    r8 = t29;

    // 0x1428d7456: and sil, r8b
    rsi = t30;

    // 0x1428d745c: setb r8b
    r8 = t31;

    // 0x1428d7460: or r8b, sil
    r8 = t32;

    // 0x1428d7467: seta r12b
    r12 = t33;

    // 0x1428d7472: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x1428d747c: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x1428d748c: mov rsi, qword ptr [rcx + 0xc0]
    rsi = v2390;

    // 0x1428d749a: mov r13, qword ptr [rcx + 0xe8]
    r13 = v2051;

    // 0x1428d74a8: mov rsi, qword ptr [rcx + 0xf0]
    rsi = v2406;

    // 0x1428d74b3: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x1428d74c1: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x1428d74cf: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2057;

    // 0x1428d74d6: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x1428d74eb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2993;

    // 0x1428d74f3: or r9d, ebx
    r9 = t34;

    // 0x1428d74f6: neg r9d
    r9 = t35;

    // 0x1428d7500: sete dil
    rdi = t36;

    // 0x1428d7504: add r8b, r14b
    r8 = t37;

    // 0x1428d7507: and bl, dil
    rbx = t38;

    // 0x1428d750a: or bl, r12b
    rbx = t39;

    // 0x1428d7511: sbb r8b, bl
    r8 = t40;

    // 0x1428d7514: movzx eax, r8b
    rax = t41;

    // 0x1428d7518: shl eax, 0x1e
    rax = t42;

    // 0x1428d7520: and r11d, edi
    r11 = t43;

    // 0x1428d7523: or r11d, eax
    r11 = t44;

    // 0x1428d753e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2807;

    // 0x1428d7545: mov r14, qword ptr [rbp - 8]
    r14 = v2879;

    // 0x1428d7549: mov r8, r14
    r8 = v3546;

    // 0x1428d755c: mov r11, qword ptr [rbp - 0x18]
    r11 = v2862;

    // 0x1428d7560: imul r9, r11
    r9 = v3560;

    // 0x1428d7564: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2805;

    // 0x1428d7578: mov r10d, dword ptr [r8 + rax]
    r10 = t44;

    // 0x1428d7589: mov rax, r14
    rax = v3546;

    // 0x1428d759c: imul r8, r11
    r8 = v3617;

    // 0x1428d75b4: imul rax, r13
    rax = t45;

    // 0x1428d75b8: mov r11d, r10d
    r11 = t44;

    // 0x1428d75bb: and r11d, eax
    r11 = t46;

    // 0x1428d75be: lea r8d, [r10 + rax]
    r8 = t47;

    // 0x1428d75c2: mov r12, rax
    r12 = v3658;

    // 0x1428d75c5: mov eax, r8d
    rax = t47;

    // 0x1428d75c8: sub r8d, r11d
    r8 = t48;

    // 0x1428d75cb: sub r8d, r11d
    r8 = t49;

    // 0x1428d75ce: mov r14d, r10d
    r14 = t44;

    // 0x1428d75d1: and r14d, edx
    r14 = t50;

    // 0x1428d75d4: and eax, edx
    rax = t51;

    // 0x1428d75d6: and r8d, edx
    r8 = t52;

    // 0x1428d75d9: mov ecx, r10d
    rcx = t44;

    // 0x1428d75dc: shr ecx, 0xf
    rcx = t53;

    // 0x1428d75df: mov r9d, ecx
    r9 = t53;

    // 0x1428d75e2: and r9d, edx
    r9 = t54;

    // 0x1428d75e5: mov r15d, r12d
    r15 = t55;

    // 0x1428d75e8: mov r13, r12
    r13 = v3675;

    // 0x1428d75ef: shr r15d, 0xf
    r15 = t56;

    // 0x1428d75f3: add ecx, r15d
    rcx = t57;

    // 0x1428d75f6: mov r12d, r11d
    r12 = t46;

    // 0x1428d75f9: shr r12d, 0xe
    r12 = t58;

    // 0x1428d7603: seta bl
    rbx = t59;

    // 0x1428d760d: seta r14b
    r14 = t60;

    // 0x1428d7611: add ecx, ebx
    rcx = t61;

    // 0x1428d7613: mov eax, ecx
    rax = t61;

    // 0x1428d7615: and eax, edx
    rax = t62;

    // 0x1428d7617: sub ecx, r12d
    rcx = t63;

    // 0x1428d761a: sub ecx, r14d
    rcx = t64;

    // 0x1428d761d: and edx, ecx
    rdx = t65;

    // 0x1428d761f: shl ecx, 0xf
    rcx = t66;

    // 0x1428d7622: or ecx, r8d
    rcx = t67;

    // 0x1428d7625: shr r10d, 0x1e
    r10 = t68;

    // 0x1428d7629: mov r8d, r13d
    r8 = t69;

    // 0x1428d762c: shr r8d, 0x1e
    r8 = t70;

    // 0x1428d7630: shr r11d, 0x1d
    r11 = t71;

    // 0x1428d7638: seta r9b
    r9 = t72;

    // 0x1428d763c: add r15d, ebx
    r15 = t73;

    // 0x1428d7646: sete r15b
    r15 = t74;

    // 0x1428d764a: and bl, r15b
    rbx = t75;

    // 0x1428d764d: or bl, r9b
    rbx = t76;

    // 0x1428d7653: seta al
    rax = t77;

    // 0x1428d7656: add r12d, r14d
    r12 = t78;

    // 0x1428d7659: neg r12d
    r12 = t79;

    // 0x1428d7663: sete dl
    rdx = t80;

    // 0x1428d7666: and r14b, dl
    r14 = t81;

    // 0x1428d7669: or r14b, al
    r14 = t82;

    // 0x1428d766c: add r14b, r11b
    r14 = t83;

    // 0x1428d766f: add r8b, r10b
    r8 = t84;

    // 0x1428d7672: add r8b, bl
    r8 = t85;

    // 0x1428d7675: sub r8b, r14b
    r8 = t86;

    // 0x1428d7678: and ecx, edi
    rcx = t87;

    // 0x1428d767a: movzx eax, r8b
    rax = t88;

    // 0x1428d767e: shl eax, 0x1e
    rax = t89;

    // 0x1428d7681: or ecx, eax
    rcx = t90;

    // 0x1428d7690: mov rdi, rsi
    rdi = v3412;

    // 0x1428d7693: and rdi, rdx
    rdi = t91;

    // 0x1428d7696: mov r10, rsi
    r10 = v3412;

    // 0x1428d7699: shr r10, 0x24
    r10 = t92;

    // 0x1428d76a2: lea r8, [rsi + rax]
    r8 = t93;

    // 0x1428d76a6: and r8, rdx
    r8 = t94;

    // 0x1428d76ac: mov eax, r10d
    rax = t95;

    // 0x1428d76af: adc eax, 0
    rax = t96;

    // 0x1428d76b2: shl rax, 0x24
    rax = t97;

    // 0x1428d76b6: or rax, r8
    rax = t98;

    // 0x1428d76b9: mov r8, rax
    r8 = v4126;

    // 0x1428d76cc: mov r13, qword ptr [rbp - 0x28]
    r13 = v2807;

    // 0x1428d76db: mov r15, rcx
    r15 = v4165;

    // 0x1428d76e9: sub rcx, r8
    rcx = t99;

    // 0x1428d76ef: imul rcx, rax
    rcx = v4191;

    // 0x1428d7714: mov rax, r9
    rax = v4220;

    // 0x1428d7720: mov rbx, r11
    rbx = v4243;

    // 0x1428d7726: mov r14, r9
    r14 = v4220;

    // 0x1428d772f: mov r12, r11
    r12 = v4253;

    // 0x1428d7735: mov rcx, r12
    rcx = v4279;

    // 0x1428d773c: mov r8, r9
    r8 = v4220;

    // 0x1428d77b7: add rsi, 0x130
    rsi = t100;

    // 0x1428d77be: and rsi, rdx
    rsi = t101;

    // 0x1428d77c4: adc r10d, 0
    r10 = t102;

    // 0x1428d77d5: mov rax, rdi
    rax = v4515;

    // 0x1428d77d8: mov r11, qword ptr [rbp - 0x20]
    r11 = v2805;

    // 0x1428d77df: add rax, rsi
    rax = t103;

    // 0x1428d77e2: shl r10, 0x24
    r10 = t104;

    // 0x1428d77e6: add rax, r10
    rax = t105;

    // 0x1428d77ed: mov r12, qword ptr [rbp - 0x18]
    r12 = v2862;

    // 0x1428d77f1: imul rax, r12
    rax = v4550;

    // 0x1428d77f5: sub rdi, rax
    rdi = t106;

    // 0x1428d77f8: mov r9, rax
    r9 = v4568;

    // 0x1428d77fb: imul rdi, r15
    rdi = v4572;

    // 0x1428d7816: add r9, r8
    r9 = t107;

    // 0x1428d7826: sub rax, r9
    rax = t108;

    // 0x1428d7829: sub rax, rdi
    rax = t109;

    // 0x1428d7836: add rcx, rax
    rcx = t110;

    // 0x1428d7839: add r9, r11
    r9 = t111;

    // 0x1428d783c: add r9, rdi
    r9 = t112;

    // 0x1428d783f: imul rcx, rsi
    rcx = v4651;

    // 0x1428d7843: add r9, rcx
    r9 = t113;

    // 0x1428d7858: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t114;

    // 0x1428d786a: and rdi, rsi
    rdi = t115;

    // 0x1428d786d: add rdi, rdi
    rdi = t116;

    // 0x1428d787a: lea rcx, [rsi + rax]
    rcx = t117;

    // 0x1428d787e: add rcx, 0x2095c329
    rcx = t118;

    // 0x1428d7885: mov r9, rcx
    r9 = v4727;

    // 0x1428d7888: sub rcx, rdi
    rcx = t119;

    // 0x1428d7898: mov r11, rsi
    r11 = v4702;

    // 0x1428d789b: and r11, rdx
    r11 = t120;

    // 0x1428d789e: and r9, rdx
    r9 = t121;

    // 0x1428d78a1: mov r10, rcx
    r10 = v4737;

    // 0x1428d78a4: and r10, rdx
    r10 = t122;

    // 0x1428d78a7: mov edi, ecx
    rdi = t123;

    // 0x1428d78a9: and edi, 0x3ffff
    rdi = t124;

    // 0x1428d78af: shl edi, 0xb
    rdi = t125;

    // 0x1428d78b2: and ecx, 0x1fc0000
    rcx = t126;

    // 0x1428d78b8: shl rcx, 0xb
    rcx = t127;

    // 0x1428d78bc: or rcx, rdi
    rcx = t128;

    // 0x1428d78bf: mov r8, rsi
    r8 = v4702;

    // 0x1428d78c2: shr r8, 0x24
    r8 = t129;

    // 0x1428d78c6: shr rsi, 0x23
    rsi = t130;

    // 0x1428d78ca: and esi, 0xb21eb3
    rsi = t131;

    // 0x1428d78d3: adc r8d, 0
    r8 = t132;

    // 0x1428d78da: sbb r8d, esi
    r8 = t133;

    // 0x1428d78dd: add r8d, 0x8590f59
    r8 = t134;

    // 0x1428d78e4: mov esi, r8d
    rsi = t134;

    // 0x1428d78e7: and esi, 0xffe0000
    rsi = t135;

    // 0x1428d78ed: shr esi, 0x11
    rsi = t136;

    // 0x1428d78f0: or rsi, rcx
    rsi = t137;

    // 0x1428d78f8: seta bl
    rbx = t138;

    // 0x1428d78fb: shr r10, 0x19
    r10 = t139;

    // 0x1428d78ff: shl r8d, 0xb
    r8 = t140;

    // 0x1428d7906: adc r10d, r8d
    r10 = t141;

    // 0x1428d7909: lea rcx, [rsi + rax]
    rcx = t142;

    // 0x1428d790d: and rcx, rdx
    rcx = t143;

    // 0x1428d7913: adc r10d, ebx
    r10 = t144;

    // 0x1428d7916: add r10d, 0x726f5e1
    r10 = t145;

    // 0x1428d791d: shl r10, 0x24
    r10 = t146;

    // 0x1428d7921: or r10, rcx
    r10 = t147;

    // 0x1428d792b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3373;

    // 0x1428d792f: mov rcx, rsi
    rcx = v5021;

    // 0x1428d7940: mov rax, rcx
    rax = v5025;

    // 0x1428d7946: mov rbx, rax
    rbx = v5036;

    // 0x1428d7968: mov rax, rsi
    rax = v5021;

    // 0x1428d797b: mov rsi, rax
    rsi = v5078;

    // 0x1428d797e: lea r11, [r8 + r10]
    r11 = t148;

    // 0x1428d7982: imul r11, r12
    r11 = v5085;

    // 0x1428d7986: add rsi, rbx
    rsi = v5041;

    // 0x1428d79b9: mov rcx, rsi
    rcx = v5091;

    // 0x1428d79c6: mov rax, rsi
    rax = v5091;

    // 0x1428d79f6: mov r9, rsi
    r9 = v5091;

    // 0x1428d7a5e: sub r8, r11
    r8 = t149;

    // 0x1428d7a61: add r11, r15
    r11 = t150;

    // 0x1428d7a6e: add rax, r11
    rax = t151;

    // 0x1428d7a71: imul r8, qword ptr [rbp - 0x10]
    r8 = v5466;

    // 0x1428d7a76: add rax, r8
    rax = t152;

    // 0x1428d7a83: mov r12, qword ptr [rbp - 0x50]
    r12 = v3675;

    // 0x1428d7a87: mov rdi, r12
    rdi = v5506;

    // 0x1428d7a8a: xor rdi, rdx
    rdi = t153;

    // 0x1428d7a8d: imul rdi, rdx
    rdi = t154;

    // 0x1428d7a91: mov rcx, rdi
    rcx = v5517;

    // 0x1428d7a94: shr rcx, 0x3c
    rcx = t155;

    // 0x1428d7a98: mov rsi, rdi
    rsi = v5517;

    // 0x1428d7a9b: shr rsi, 0x20
    rsi = t156;

    // 0x1428d7a9f: shr rsi, cl
    rsi = t157;

    // 0x1428d7aa2: xor rsi, rdi
    rsi = t158;

    // 0x1428d7aaf: mov r8, r12
    r8 = v5506;

    // 0x1428d7ab2: xor r8, rdi
    r8 = t159;

    // 0x1428d7ab5: imul r8, rdi
    r8 = t160;

    // 0x1428d7ab9: mov rcx, r8
    rcx = v5564;

    // 0x1428d7abc: shr rcx, 0x3c
    rcx = t161;

    // 0x1428d7ac0: mov r9, r8
    r9 = v5564;

    // 0x1428d7ac3: shr r9, 0x20
    r9 = t162;

    // 0x1428d7ac7: shr r9, cl
    r9 = t163;

    // 0x1428d7aca: imul rsi, rdx
    rsi = t164;

    // 0x1428d7ace: xor r9, r8
    r9 = t165;

    // 0x1428d7ad1: imul r9, rdi
    r9 = t166;

    // 0x1428d7ad5: mov r10, r9
    r10 = v5604;

    // 0x1428d7ae2: mov rdi, r12
    rdi = v5506;

    // 0x1428d7ae5: xor rdi, rdx
    rdi = t167;

    // 0x1428d7ae8: imul rdi, rdx
    rdi = t168;

    // 0x1428d7aec: mov rcx, rdi
    rcx = v5621;

    // 0x1428d7aef: shr rcx, 0x3c
    rcx = t169;

    // 0x1428d7af3: mov r9, rdi
    r9 = v5621;

    // 0x1428d7af6: shr r9, 0x20
    r9 = t170;

    // 0x1428d7afa: shr r9, cl
    r9 = t171;

    // 0x1428d7afd: xor r9, rdi
    r9 = t172;

    // 0x1428d7b00: imul r9, rdx
    r9 = t173;

    // 0x1428d7b04: xor r9, rsi
    r9 = t174;

    // 0x1428d7b11: xor r8, r9
    r8 = t175;

    // 0x1428d7b1e: mov rdi, r12
    rdi = v5506;

    // 0x1428d7b21: xor rdi, rdx
    rdi = t176;

    // 0x1428d7b24: imul rdi, rdx
    rdi = t177;

    // 0x1428d7b28: mov rcx, rdi
    rcx = v5688;

    // 0x1428d7b2b: shr rcx, 0x3c
    rcx = t178;

    // 0x1428d7b2f: mov r9, rdi
    r9 = v5688;

    // 0x1428d7b32: shr r9, 0x20
    r9 = t179;

    // 0x1428d7b36: shr r9, cl
    r9 = t180;

    // 0x1428d7b39: xor r9, rdi
    r9 = t181;

    // 0x1428d7b3c: imul r9, rdx
    r9 = t182;

    // 0x1428d7b40: xor r9, rsi
    r9 = t183;

    // 0x1428d7b4d: xor rcx, r9
    rcx = t184;

    // 0x1428d7b50: xor r10, rsi
    r10 = t185;

    // 0x1428d7b64: add rdx, r10
    rdx = t186;

    // 0x1428d7b69: or rcx, r8
    rcx = t187;

    // 0x1428d7b6c: sete dil
    rdi = t188;

    // 0x1428d7b7a: mov r9, r12
    r9 = v5506;

    // 0x1428d7b7d: xor r9, r8
    r9 = t189;

    // 0x1428d7b80: imul r9, r8
    r9 = t190;

    // 0x1428d7b84: mov rcx, r9
    rcx = v5799;

    // 0x1428d7b87: shr rcx, 0x3c
    rcx = t191;

    // 0x1428d7b8b: mov r10, r9
    r10 = v5799;

    // 0x1428d7b8e: shr r10, 0x20
    r10 = t192;

    // 0x1428d7b92: shr r10, cl
    r10 = t193;

    // 0x1428d7b9f: mov r11, qword ptr [rbp - 0x48]
    r11 = v3637;

    // 0x1428d7ba3: mov ebx, dword ptr [rbp - 0x40]
    rbx = t90;

    // 0x1428d7baa: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4126;

    // 0x1428d7bae: mov r11, qword ptr [rbp - 0x70]
    r11 = v4201;

    // 0x1428d7bb6: xor r10, r9
    r10 = t194;

    // 0x1428d7bb9: imul r10, r8
    r10 = t195;

    // 0x1428d7bbd: xor r10, rsi
    r10 = t196;

    // 0x1428d7bd2: sete cl
    rcx = t197;

    // 0x1428d7bd5: and ecx, edi
    rcx = t198;

    // 0x1428d7bd7: mov rbx, rcx
    rbx = v5889;

    // 0x1428d7bf7: mov r8, rcx
    r8 = v5911;

    // 0x1428d7bfa: mov r11, rcx
    r11 = v5911;

    // 0x1428d7bfd: xor r8, rdi
    r8 = v5915;

    // 0x1428d7c04: mov rcx, r8
    rcx = v5928;

    // 0x1428d7c0b: mov rsi, r8
    rsi = v5928;

    // 0x1428d7c1f: mov r10, r11
    r10 = v5919;

    // 0x1428d7c22: mov r14, r11
    r14 = v5919;

    // 0x1428d7c25: xor r10, r9
    r10 = v5957;

    // 0x1428d7c2c: mov rcx, r10
    rcx = v5970;

    // 0x1428d7c33: mov r11, r10
    r11 = v5970;

    // 0x1428d7c65: mov r9, r14
    r9 = v5961;

    // 0x1428d7c68: xor r9, rdi
    r9 = v6037;

    // 0x1428d7c6f: mov rcx, r9
    rcx = v6048;

    // 0x1428d7c76: mov r10, r9
    r10 = v6048;

    // 0x1428d7c97: imul rdx, rbx
    rdx = t199;

    // 0x1428d7c9b: mov r13, qword ptr [rbp - 0x28]
    r13 = v2807;

    // 0x1428d7ca2: mov r11, qword ptr [rbp - 0x18]
    r11 = v2862;

    // 0x1428d7cb7: sub rdi, rdx
    rdi = t200;

    // 0x1428d7cba: imul rdi, r9
    rdi = v6134;

    // 0x1428d7cc1: sete bl
    rbx = t201;

    // 0x1428d7cce: mov r9, r14
    r9 = v5961;

    // 0x1428d7cd8: xor r9, r8
    r9 = v6155;

    // 0x1428d7cdf: mov rcx, r9
    rcx = v6177;

    // 0x1428d7ce6: mov r10, r9
    r10 = v6177;

    // 0x1428d7d11: mov rbx, r8
    rbx = v6248;

    // 0x1428d7d1e: mov r9, r14
    r9 = v5961;

    // 0x1428d7d21: xor r9, r8
    r9 = v6252;

    // 0x1428d7d28: mov rcx, r9
    rcx = v6263;

    // 0x1428d7d2f: mov r10, r9
    r10 = v6263;

    // 0x1428d7d51: add rdi, rdx
    rdi = t202;

    // 0x1428d7d54: mov rcx, r10
    rcx = v6323;

    // 0x1428d7d57: sub rcx, rdi
    rcx = t203;

    // 0x1428d7d64: add r12, rcx
    r12 = t204;

    // 0x1428d7d6b: add r12, rdi
    r12 = v6341;

    // 0x1428d7d78: mov r11, qword ptr [rbp - 0x30]
    r11 = v3334;

    // 0x1428d7d7c: mov r8, r11
    r8 = v6383;

    // 0x1428d7d86: mov rcx, r8
    rcx = v6394;

    // 0x1428d7d8d: mov rdi, r8
    rdi = v6394;

    // 0x1428d7da1: mov r10, r11
    r10 = v6383;

    // 0x1428d7dab: mov rcx, r10
    rcx = v6434;

    // 0x1428d7db2: mov rsi, r10
    rsi = v6434;

    // 0x1428d7de4: mov r8, r11
    r8 = v6383;

    // 0x1428d7dee: mov rcx, r8
    rcx = v6512;

    // 0x1428d7df5: mov r9, r8
    r9 = v6512;

    // 0x1428d7dfc: shr r9, cl
    r9 = v6527;

    // 0x1428d7e20: mov r9, r11
    r9 = v6383;

    // 0x1428d7e2a: mov rcx, r9
    rcx = v6579;

    // 0x1428d7e31: mov r10, r9
    r10 = v6579;

    // 0x1428d7e55: mov r10, qword ptr [rbp - 0x68]
    r10 = v4165;

    // 0x1428d7e69: sub r15, r12
    r15 = t205;

    // 0x1428d7e73: imul r15, rdx
    r15 = v6655;

    // 0x1428d7e81: mov rbx, r8
    rbx = v6694;

    // 0x1428d7e8e: mov r9, r11
    r9 = v6383;

    // 0x1428d7e98: mov rcx, r9
    rcx = v6709;

    // 0x1428d7e9f: mov rdi, r9
    rdi = v6709;

    // 0x1428d7eb3: mov rdx, qword ptr [rbp - 8]
    rdx = v4679;

    // 0x1428d7ecc: sub rdi, r12
    rdi = t206;

    // 0x1428d7ecf: sub rdi, r15
    rdi = t207;

    // 0x1428d7edc: mov r14, qword ptr [rbp - 0x78]
    r14 = v3414;

    // 0x1428d7ee0: mov r8, r14
    r8 = v6807;

    // 0x1428d7ee3: xor r8, rsi
    r8 = t208;

    // 0x1428d7ee6: imul r8, rsi
    r8 = t209;

    // 0x1428d7eea: mov rcx, r8
    rcx = v6818;

    // 0x1428d7eed: shr rcx, 0x3c
    rcx = t210;

    // 0x1428d7ef1: mov r9, r8
    r9 = v6818;

    // 0x1428d7ef4: shr r9, 0x20
    r9 = t211;

    // 0x1428d7ef8: shr r9, cl
    r9 = t212;

    // 0x1428d7f05: add r11, rdi
    r11 = t213;

    // 0x1428d7f08: xor r9, r8
    r9 = t214;

    // 0x1428d7f0b: imul r9, rsi
    r9 = t215;

    // 0x1428d7f19: mov r8, r14
    r8 = v6807;

    // 0x1428d7f1c: xor r8, rdi
    r8 = t216;

    // 0x1428d7f1f: imul r8, rdi
    r8 = t217;

    // 0x1428d7f23: mov rcx, r8
    rcx = v6879;

    // 0x1428d7f26: shr rcx, 0x3c
    rcx = t218;

    // 0x1428d7f2a: mov rsi, r8
    rsi = v6879;

    // 0x1428d7f2d: shr rsi, 0x20
    rsi = t219;

    // 0x1428d7f31: shr rsi, cl
    rsi = t220;

    // 0x1428d7f34: xor rsi, r8
    rsi = t221;

    // 0x1428d7f37: imul rsi, rdi
    rsi = t222;

    // 0x1428d7f3b: xor r9, rsi
    r9 = t223;

    // 0x1428d7f48: xor r8, r9
    r8 = t224;

    // 0x1428d7f55: mov r9, r14
    r9 = v6807;

    // 0x1428d7f58: xor r9, rdi
    r9 = t225;

    // 0x1428d7f5b: imul r9, rdi
    r9 = t226;

    // 0x1428d7f5f: mov rcx, r9
    rcx = v6946;

    // 0x1428d7f62: shr rcx, 0x3c
    rcx = t227;

    // 0x1428d7f66: mov r10, r9
    r10 = v6946;

    // 0x1428d7f69: shr r10, 0x20
    r10 = t228;

    // 0x1428d7f6d: shr r10, cl
    r10 = t229;

    // 0x1428d7f70: xor r10, r9
    r10 = t230;

    // 0x1428d7f73: imul r10, rdi
    r10 = t231;

    // 0x1428d7f77: xor r10, rsi
    r10 = t232;

    // 0x1428d7f84: xor rcx, r10
    rcx = t233;

    // 0x1428d7f8e: mov rax, qword ptr [rbp - 0x10]
    rax = v4603;

    // 0x1428d7f94: lea rdx, [r15 + r11]
    rdx = v6676;

    // 0x1428d7f98: add rdx, r12
    rdx = t234;

    // 0x1428d7fa5: sub rdi, rdx
    rdi = t235;

    // 0x1428d7fb0: imul rdi, r9
    rdi = v7029;

    // 0x1428d7fb4: or rcx, r8
    rcx = t236;

    // 0x1428d7fb7: sete bl
    rbx = t237;

    // 0x1428d7fc4: mov r9, r14
    r9 = v6807;

    // 0x1428d7fc7: xor r9, r8
    r9 = t238;

    // 0x1428d7fca: imul r9, r8
    r9 = t239;

    // 0x1428d7fce: mov rcx, r9
    rcx = v7074;

    // 0x1428d7fd1: shr rcx, 0x3c
    rcx = t240;

    // 0x1428d7fd5: mov r10, r9
    r10 = v7074;

    // 0x1428d7fd8: shr r10, 0x20
    r10 = t241;

    // 0x1428d7fdc: shr r10, cl
    r10 = t242;

    // 0x1428d7fdf: and bl, al
    rbx = t243;

    // 0x1428d7fe1: xor r10, r9
    r10 = t244;

    // 0x1428d7fe4: imul r10, r8
    r10 = t245;

    // 0x1428d7fe8: xor r10, rsi
    r10 = t246;

    // 0x1428d7ffa: sete al
    rax = t247;

    // 0x1428d8007: mov r9, r14
    r9 = v6807;

    // 0x1428d800a: xor r9, r8
    r9 = t248;

    // 0x1428d800d: imul r9, r8
    r9 = t249;

    // 0x1428d8011: mov rcx, r9
    rcx = v7158;

    // 0x1428d8014: shr rcx, 0x3c
    rcx = t250;

    // 0x1428d8018: mov r14, r9
    r14 = v7158;

    // 0x1428d801b: shr r14, 0x20
    r14 = t251;

    // 0x1428d801f: shr r14, cl
    r14 = t252;

    // 0x1428d8022: movzx ecx, bl
    rcx = t253;

    // 0x1428d8025: mov r10, rax
    r10 = v7145;

    // 0x1428d8028: and r10d, ecx
    r10 = t254;

    // 0x1428d802b: xor r14, r9
    r14 = t255;

    // 0x1428d802e: imul r14, r8
    r14 = t256;

    // 0x1428d8032: xor r14, rsi
    r14 = t257;

    // 0x1428d8039: mov rcx, r14
    rcx = v7212;

    // 0x1428d803c: sub rcx, r12
    rcx = t258;

    // 0x1428d803f: sub rcx, r15
    rcx = t259;

    // 0x1428d8042: sub rcx, r11
    rcx = v7240;

    // 0x1428d8045: sub rcx, rdi
    rcx = t260;

    // 0x1428d8052: add rax, rcx
    rax = t261;

    // 0x1428d8055: add rdx, qword ptr [rbp - 0xa8]
    rdx = t262;

    // 0x1428d805c: add rdx, rdi
    rdx = t263;

    // 0x1428d805f: imul rax, r10
    rax = t264;

    // 0x1428d806d: add rdx, rcx
    rdx = t265;

    // 0x1428d8070: add rdx, rax
    rdx = t266;

    // 0x1428d8077: mov r12, qword ptr [rbp - 0x40]
    r12 = v6294;

    // 0x1428d807b: mov rdx, r12
    rdx = v7323;

    // 0x1428d807e: mov r8, qword ptr [rbp - 0x48]
    r8 = v6114;

    // 0x1428d8082: or rdx, r8
    rdx = v7327;

    // 0x1428d8089: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3321;

    // 0x1428d808d: imul rdx, rsi
    rdx = v7347;

    // 0x1428d809b: imul rax, rdx
    rax = t267;

    // 0x1428d80a9: imul rcx, rdx
    rcx = t268;

    // 0x1428d80b7: imul r15, rsi
    r15 = t269;

    // 0x1428d80bb: add rax, r15
    rax = t270;

    // 0x1428d80c8: imul rdx, rsi
    rdx = t271;

    // 0x1428d80cc: add rdx, rcx
    rdx = t272;

    // 0x1428d80cf: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6663;

    // 0x1428d80d3: imul rdx, rbx
    rdx = v7385;

    // 0x1428d80d7: add rax, rdx
    rax = t273;

    // 0x1428d80da: sub rcx, rdx
    rcx = t274;

    // 0x1428d80eb: imul r9, rsi
    r9 = t275;

    // 0x1428d80ef: imul rsi, rdx
    rsi = t276;

    // 0x1428d80fd: mov rdi, r13
    rdi = v6108;

    // 0x1428d8103: add rsi, qword ptr [rbp - 0xb0]
    rsi = t277;

    // 0x1428d810a: add rsi, rdx
    rsi = t278;

    // 0x1428d810d: add r9, rcx
    r9 = t279;

    // 0x1428d8110: add rsi, rcx
    rsi = t280;

    // 0x1428d8113: mov rcx, r9
    rcx = v7454;

    // 0x1428d8116: mov r13, qword ptr [rbp - 0x18]
    r13 = v6753;

    // 0x1428d811e: sub rsi, rcx
    rsi = v7462;

    // 0x1428d812b: add rdx, rsi
    rdx = t281;

    // 0x1428d812e: add rax, rcx
    rax = v7399;

    // 0x1428d8131: sub r9, rcx
    r9 = v7454;

    // 0x1428d8134: mov rsi, qword ptr [rbp - 8]
    rsi = v7037;

    // 0x1428d8138: imul rdx, rsi
    rdx = v7488;

    // 0x1428d813c: add rax, rdx
    rax = t282;

    // 0x1428d813f: sub r9, rdx
    r9 = t283;

    // 0x1428d8142: imul r9, r10
    r9 = t284;

    // 0x1428d8146: add r9, rax
    r9 = t285;

    // 0x1428d816a: mov r11, rcx
    r11 = v7568;

    // 0x1428d817e: mov r9, rcx
    r9 = v7591;

    // 0x1428d8185: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2993;

    // 0x1428d8189: add rcx, r11
    rcx = t286;

    // 0x1428d818c: imul rcx, qword ptr [rbp - 0x20]
    rcx = t287;

    // 0x1428d8191: mov rdx, r13
    rdx = v7472;

    // 0x1428d8194: or rdx, rsi
    rdx = v7512;

    // 0x1428d8197: mov rsi, r8
    rsi = v7327;

    // 0x1428d819a: mov rax, r8
    rax = v7327;

    // 0x1428d81a3: mov r8, rdx
    r8 = v7628;

    // 0x1428d81a6: or rax, r10
    rax = t288;

    // 0x1428d81b0: or rax, r12
    rax = v7655;

    // 0x1428d81b3: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2792;

    // 0x1428d81ba: add rdx, r11
    rdx = t289;

    // 0x1428d81bd: sub rdx, rcx
    rdx = t290;

    // 0x1428d81c0: imul rdx, rax
    rdx = t291;

    // 0x1428d81c4: add rcx, r9
    rcx = t292;

    // 0x1428d81c7: add rcx, rdx
    rcx = t293;

    // 0x1428d81ce: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3334;

    // 0x1428d81d2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3399;

    // 0x1428d81d9: sub rdx, rcx
    rdx = t294;

    // 0x1428d81dc: imul rdx, rsi
    rdx = v7733;

    // 0x1428d81ee: sub rsi, rdx
    rsi = t295;

    // 0x1428d81f5: add rsi, rdx
    rsi = v7741;

    // 0x1428d8206: add rcx, rsi
    rcx = t296;

    // 0x1428d8209: sub rdx, rsi
    rdx = t297;

    // 0x1428d820c: imul rdx, rbx
    rdx = v7785;

    // 0x1428d8210: add rcx, rdx
    rcx = t298;

    // 0x1428d8213: add rdx, rsi
    rdx = t299;

    // 0x1428d8216: or r8, r10
    r8 = t300;

    // 0x1428d821d: neg rdx
    rdx = t301;

    // 0x1428d8220: imul rdx, r8
    rdx = t302;

    // 0x1428d8224: add rdx, rcx
    rdx = t303;

    // 0x1428d8231: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t304;

    // 0x1428d8239: imul rcx, rax
    rcx = t305;

    // 0x1428d823d: add rcx, qword ptr [rbp - 0x50]
    rcx = t306;

    // 0x1428d8254: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3030;

    // 0x1428d825b: mov r12d, ecx
    r12 = t307;

    // 0x1428d8265: lea r11d, [rcx + r13]
    r11 = t308;

    // 0x1428d8269: mov rsi, rcx
    rsi = v7886;

    // 0x1428d826c: lea ecx, [r11 + r15]
    rcx = t309;

    // 0x1428d8270: sub ecx, eax
    rcx = t309;

    // 0x1428d8272: mov r14d, r11d
    r14 = t308;

    // 0x1428d8275: sub r11d, eax
    r11 = t308;

    // 0x1428d8278: mov r10d, r11d
    r10 = t308;

    // 0x1428d827b: and r11d, r15d
    r11 = t310;

    // 0x1428d827e: add r11d, r11d
    r11 = t311;

    // 0x1428d8281: mov ebx, ecx
    rbx = t309;

    // 0x1428d8283: sub ecx, r11d
    rcx = t312;

    // 0x1428d828b: mov eax, ecx
    rax = t312;

    // 0x1428d828d: and eax, edi
    rax = t313;

    // 0x1428d828f: add eax, eax
    rax = t314;

    // 0x1428d8291: mov r9d, ecx
    r9 = t312;

    // 0x1428d8294: add ecx, edi
    rcx = t315;

    // 0x1428d8296: mov r11d, ecx
    r11 = t315;

    // 0x1428d8299: sub ecx, eax
    rcx = t316;

    // 0x1428d82a6: and r14d, eax
    r14 = t317;

    // 0x1428d82a9: and ebx, eax
    rbx = t318;

    // 0x1428d82b1: and r10d, eax
    r10 = t319;

    // 0x1428d82b4: and r9d, eax
    r9 = t320;

    // 0x1428d82be: and r11d, eax
    r11 = t321;

    // 0x1428d82c1: and ecx, eax
    rcx = t322;

    // 0x1428d82c9: mov eax, esi
    rax = t323;

    // 0x1428d82cb: shr eax, 0x15
    rax = t324;

    // 0x1428d82ce: mov r9d, r15d
    r9 = t325;

    // 0x1428d82d1: shr r9d, 0x15
    r9 = t326;

    // 0x1428d82e2: shr r15d, 0x14
    r15 = t327;

    // 0x1428d82e6: mov esi, r10d
    rsi = t319;

    // 0x1428d82e9: shr esi, 0x14
    rsi = t328;

    // 0x1428d82ef: adc eax, ebx
    rax = t329;

    // 0x1428d82f1: sub eax, r12d
    rax = t329;

    // 0x1428d82f4: mov r8d, eax
    r8 = t329;

    // 0x1428d82f7: sub r8d, edi
    r8 = t329;

    // 0x1428d82fa: lea esi, [rsi + r8*2]
    rsi = t330;

    // 0x1428d82fe: and esi, r15d
    rsi = t331;

    // 0x1428d8301: mov ebx, dword ptr [rbp - 0x88]
    rbx = t318;

    // 0x1428d830a: adc eax, r9d
    rax = t332;

    // 0x1428d830d: sub eax, edi
    rax = t332;

    // 0x1428d8315: sbb eax, esi
    rax = t333;

    // 0x1428d8317: mov esi, eax
    rsi = t333;

    // 0x1428d8319: and esi, 0x223
    rsi = t334;

    // 0x1428d8324: seta dil
    rdi = t335;

    // 0x1428d8330: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3196;

    // 0x1428d8337: mov r8, qword ptr [rbp - 0x10]
    r8 = v7304;

    // 0x1428d833f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7538;

    // 0x1428d834b: mov r8, qword ptr [rbp - 0x60]
    r8 = v7710;

    // 0x1428d8359: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7861;

    // 0x1428d8365: adc eax, 0
    rax = t336;

    // 0x1428d8368: lea edx, [rdi + rsi*2]
    rdx = t337;

    // 0x1428d836b: sub eax, edx
    rax = t338;

    // 0x1428d836d: add eax, 0x223
    rax = t339;

    // 0x1428d8372: shl rax, 0x15
    rax = t340;

    // 0x1428d8376: or rcx, rax
    rcx = t341;

    // 0x1428d8383: and rcx, rax
    rcx = t342;

    // 0x1428d8393: or rcx, rax
    rcx = v8383;

    // 0x1428d83a0: imul rax, rcx
    rax = t343;

    // 0x1428d83ae: imul rdx, rcx
    rdx = t344;

    // 0x1428d83b2: add r13, rdx
    r13 = v8414;

    // 0x1428d83b5: mov r11, qword ptr [rbp - 0x20]
    r11 = v5889;

    // 0x1428d83b9: imul r13, r11
    r13 = t345;

    // 0x1428d83bd: add rax, r13
    rax = t346;

    // 0x1428d83c0: sub rdx, r13
    rdx = t347;

    // 0x1428d83cd: add rcx, rdx
    rcx = t348;

    // 0x1428d83d0: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5961;

    // 0x1428d83d7: add r8, rdx
    r8 = v8440;

    // 0x1428d83e4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3373;

    // 0x1428d83ec: add rsi, rdx
    rsi = v8440;

    // 0x1428d83ef: add rdi, rdx
    rdi = v8440;

    // 0x1428d83f2: add rdx, qword ptr [rbp - 0xd0]
    rdx = t349;

    // 0x1428d83f9: mov r14, qword ptr [rbp - 0x48]
    r14 = v6114;

    // 0x1428d83fd: imul rcx, r14
    rcx = v8450;

    // 0x1428d8401: add rax, rcx
    rax = t350;

    // 0x1428d8404: sub r8, rcx
    r8 = t351;

    // 0x1428d8407: sub rsi, rcx
    rsi = t352;

    // 0x1428d840a: sub rdi, rcx
    rdi = t353;

    // 0x1428d840d: sub rdx, rcx
    rdx = t354;

    // 0x1428d8410: mov rcx, r8
    rcx = v8514;

    // 0x1428d8413: mov r15, qword ptr [rbp - 0x40]
    r15 = v6294;

    // 0x1428d841b: add rax, rcx
    rax = v8506;

    // 0x1428d841e: sub rsi, rcx
    rsi = v8522;

    // 0x1428d8421: sub rdi, rcx
    rdi = v8530;

    // 0x1428d8424: sub rdx, rcx
    rdx = v8538;

    // 0x1428d8427: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6663;

    // 0x1428d842b: imul rsi, rbx
    rsi = v8562;

    // 0x1428d842f: add rax, rsi
    rax = t355;

    // 0x1428d8432: sub rdi, rsi
    rdi = t356;

    // 0x1428d8435: sub rdx, rsi
    rdx = t357;

    // 0x1428d8438: mov rcx, rdi
    rcx = v8600;

    // 0x1428d8440: add rax, rcx
    rax = v8592;

    // 0x1428d8443: sub rdx, rcx
    rdx = v8608;

    // 0x1428d8446: sub rdi, rcx
    rdi = v8600;

    // 0x1428d8449: imul rdx, qword ptr [rbp - 8]
    rdx = v8630;

    // 0x1428d844e: add rax, rdx
    rax = t358;

    // 0x1428d8451: mov rcx, rdi
    rcx = v8638;

    // 0x1428d8454: sub rcx, rdx
    rcx = t359;

    // 0x1428d8457: mov r13, qword ptr [rbp - 0xc0]
    r13 = v7194;

    // 0x1428d845e: imul rcx, r13
    rcx = t360;

    // 0x1428d8462: add rcx, rax
    rcx = t361;

    // 0x1428d8477: imul rax, qword ptr [rbp - 0xe0]
    rax = t362;

    // 0x1428d847f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3386;

    // 0x1428d8486: sub rax, rcx
    rax = t363;

    // 0x1428d8489: imul rax, r14
    rax = v8701;

    // 0x1428d8497: imul rdx, rcx
    rdx = t364;

    // 0x1428d849b: sub rdx, rax
    rdx = t365;

    // 0x1428d84a2: add rdx, rax
    rdx = v8709;

    // 0x1428d84af: imul rax, rcx
    rax = t366;

    // 0x1428d84b3: add rcx, rdx
    rcx = t367;

    // 0x1428d84b6: sub rax, rdx
    rax = t368;

    // 0x1428d84b9: imul rax, rbx
    rax = v8753;

    // 0x1428d84bd: add rcx, rax
    rcx = t369;

    // 0x1428d84c0: add rax, rdx
    rax = t370;

    // 0x1428d84c3: neg rax
    rax = t371;

    // 0x1428d84c6: mov r8, qword ptr [rbp - 0x30]
    r8 = v7813;

    // 0x1428d84ca: imul rax, r8
    rax = t372;

    // 0x1428d84ce: add rax, rcx
    rax = t373;

    // 0x1428d84d9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3030;

    // 0x1428d84e0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7568;

    // 0x1428d84e4: add rsi, rdi
    rsi = t374;

    // 0x1428d84e7: imul rsi, r11
    rsi = t375;

    // 0x1428d84f5: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2864;

    // 0x1428d84fc: imul rax, rdx
    rax = t376;

    // 0x1428d8500: add rax, rdi
    rax = t377;

    // 0x1428d8503: sub rax, rsi
    rax = t378;

    // 0x1428d8506: imul rax, qword ptr [rbp - 0x68]
    rax = v8846;

    // 0x1428d8515: imul rcx, rdx
    rcx = t379;

    // 0x1428d8519: add rcx, rdi
    rcx = t380;

    // 0x1428d851c: add rdi, rdx
    rdi = t381;

    // 0x1428d851f: mov rdx, rsi
    rdx = v8826;

    // 0x1428d8522: sub rcx, rsi
    rcx = t382;

    // 0x1428d8525: sub rcx, rax
    rcx = t383;

    // 0x1428d8528: imul rcx, rbx
    rcx = v8890;

    // 0x1428d852c: sub rdi, rsi
    rdi = t384;

    // 0x1428d852f: sub rdi, rax
    rdi = t385;

    // 0x1428d8532: sub rdi, rcx
    rdi = t386;

    // 0x1428d8535: imul rdi, r8
    rdi = t387;

    // 0x1428d8539: add rdx, qword ptr [rbp - 0x28]
    rdx = t388;

    // 0x1428d853d: add rdx, rax
    rdx = t389;

    // 0x1428d8540: add rdx, rcx
    rdx = t390;

    // 0x1428d8543: add rdx, rdi
    rdx = t391;

    // 0x1428d8558: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3308;

    // 0x1428d8562: add rax, qword ptr [rbp - 0xd8]
    rax = t392;

    // 0x1428d8569: imul rax, r11
    rax = t393;

    // 0x1428d857a: sub rdx, rax
    rdx = t394;

    // 0x1428d8587: add rsi, rdx
    rsi = t395;

    // 0x1428d858a: imul rsi, r14
    rsi = v9017;

    // 0x1428d858e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6323;

    // 0x1428d8592: add rdi, rdx
    rdi = t396;

    // 0x1428d8595: sub rdi, rsi
    rdi = t397;

    // 0x1428d8598: mov r8, rdi
    r8 = v9039;

    // 0x1428d85a5: add rdi, r8
    rdi = t398;

    // 0x1428d85ac: lea r8, [rsi + rdi]
    r8 = v9025;

    // 0x1428d85b0: mov r9, rdx
    r9 = v9007;

    // 0x1428d85b3: sub r9, r8
    r9 = t399;

    // 0x1428d85c0: add r10, r9
    r10 = t400;

    // 0x1428d85c3: add rdx, qword ptr [rbp - 0x78]
    rdx = t401;

    // 0x1428d85c7: sub rdx, rsi
    rdx = t402;

    // 0x1428d85ca: sub rdx, rdi
    rdx = v9093;

    // 0x1428d85cd: imul r10, rbx
    r10 = v9077;

    // 0x1428d85d1: sub rdx, r10
    rdx = t403;

    // 0x1428d85de: add rsi, rdx
    rsi = t404;

    // 0x1428d85e1: add rax, r8
    rax = t405;

    // 0x1428d85e4: add rax, r10
    rax = t406;

    // 0x1428d85f1: add rdx, rax
    rdx = t407;

    // 0x1428d85f4: imul rsi, r13
    rsi = t408;

    // 0x1428d85f8: add rdx, rsi
    rdx = t409;

    // 0x1428d8627: imul rax, r11
    rax = t410;

    // 0x1428d8635: imul rdx, r11
    rdx = t411;

    // 0x1428d8643: add rcx, rdx
    rcx = t412;

    // 0x1428d8646: imul rcx, r14
    rcx = v9218;

    // 0x1428d864a: sub rdx, rcx
    rdx = t413;

    // 0x1428d8657: add rsi, rdx
    rsi = t414;

    // 0x1428d865e: sub rdx, rsi
    rdx = v9230;

    // 0x1428d866b: add rdi, rdx
    rdi = t415;

    // 0x1428d866e: add rdi, 0x394b2
    rdi = t416;

    // 0x1428d8675: imul rdi, rbx
    rdi = v9270;

    // 0x1428d8679: sub rdx, rdi
    rdx = t417;

    // 0x1428d8686: add r8, rdx
    r8 = t418;

    // 0x1428d868e: sub rdx, r8
    rdx = v9282;

    // 0x1428d869b: add r9, rdx
    r9 = t419;

    // 0x1428d869e: imul r9, qword ptr [rbp - 8]
    r9 = v9314;

    // 0x1428d86a3: sub rdx, r9
    rdx = t420;

    // 0x1428d86b0: add r10, rdx
    r10 = t421;

    // 0x1428d86b3: imul r10, r13
    r10 = t422;

    // 0x1428d86b7: add rax, qword ptr [rbp - 0xb0]
    rax = t423;

    // 0x1428d86be: add rax, rcx
    rax = t424;

    // 0x1428d86c1: add rax, rsi
    rax = v9356;

    // 0x1428d86c4: add rax, rdi
    rax = t425;

    // 0x1428d86c7: add rax, r8
    rax = v9372;

    // 0x1428d86ca: add rax, r9
    rax = t426;

    // 0x1428d86cd: add rax, r10
    rax = t427;

    // 0x1428d86da: add rcx, rax
    rcx = t428;

    // 0x1428d86dd: add rcx, qword ptr [rbp - 0x10]
    rcx = t429;

    // 0x1428d86e8: pop rbp
    rbp = v2057;

    // 0x1403d92e4: mov rsp, r12
    rsp = v8272;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8287;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8300;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7843;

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
    r9 = v8324;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8674;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8795;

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
    rdx = v8954;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d92f4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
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
    *(uint8_t*)0x7fff001fee77 = t437;
    *(uint8_t*)0x7fff001fee76 = t438;
    *(uint8_t*)0x7fff001fee75 = t439;
    *(uint8_t*)0x7fff001fee74 = t440;
    *(uint8_t*)0x7fff001fee73 = t441;
    *(uint8_t*)0x7fff001fee72 = t442;
    *(uint8_t*)0x7fff001fee71 = t443;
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
    *(uint8_t*)0x7fff001fee97 = t444;
    *(uint8_t*)0x7fff001fee96 = t445;
    *(uint8_t*)0x7fff001fee95 = t446;
    *(uint8_t*)0x7fff001fee94 = t447;
    *(uint8_t*)0x7fff001fee93 = t448;
    *(uint8_t*)0x7fff001fee92 = t449;
    *(uint8_t*)0x7fff001fee91 = t450;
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
    *(uint8_t*)0x7fff001feecf = t451;
    *(uint8_t*)0x7fff001feece = t452;
    *(uint8_t*)0x7fff001feecd = t453;
    *(uint8_t*)0x7fff001feecc = t454;
    *(uint8_t*)0x7fff001feecb = t455;
    *(uint8_t*)0x7fff001feeca = t456;
    *(uint8_t*)0x7fff001feec9 = t457;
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
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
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
    *(uint8_t*)0x7fff001fef2f = t465;
    *(uint8_t*)0x7fff001fef2e = t466;
    *(uint8_t*)0x7fff001fef2d = t467;
    *(uint8_t*)0x7fff001fef2c = t468;
    *(uint8_t*)0x7fff001fef2b = t469;
    *(uint8_t*)0x7fff001fef2a = t470;
    *(uint8_t*)0x7fff001fef29 = t471;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t472;
    *(uint8_t*)0x7fff001fef3e = t473;
    *(uint8_t*)0x7fff001fef3d = t474;
    *(uint8_t*)0x7fff001fef3c = t475;
    *(uint8_t*)0x7fff001fef3b = t476;
    *(uint8_t*)0x7fff001fef3a = t477;
    *(uint8_t*)0x7fff001fef39 = t478;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t479;
    *(uint8_t*)0x7fff001fef46 = t480;
    *(uint8_t*)0x7fff001fef45 = t481;
    *(uint8_t*)0x7fff001fef44 = t482;
    *(uint8_t*)0x7fff001fef43 = t483;
    *(uint8_t*)0x7fff001fef42 = t484;
    *(uint8_t*)0x7fff001fef41 = t485;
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
    *(uint8_t*)0x7fff001fef67 = t486;
    *(uint8_t*)0x7fff001fef66 = t487;
    *(uint8_t*)0x7fff001fef65 = t488;
    *(uint8_t*)0x7fff001fef64 = t489;
    *(uint8_t*)0x7fff001fef63 = t490;
    *(uint8_t*)0x7fff001fef62 = t491;
    *(uint8_t*)0x7fff001fef61 = t492;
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
    *(uint8_t*)0x7fff001fef97 = t493;
    *(uint8_t*)0x7fff001fef96 = t494;
    *(uint8_t*)0x7fff001fef95 = t495;
    *(uint8_t*)0x7fff001fef94 = t496;
    *(uint8_t*)0x7fff001fef93 = t497;
    *(uint8_t*)0x7fff001fef92 = t498;
    *(uint8_t*)0x7fff001fef91 = t499;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t500;
    *(uint8_t*)0x7fff001fef9e = t501;
    *(uint8_t*)0x7fff001fef9d = t502;
    *(uint8_t*)0x7fff001fef9c = t503;
    *(uint8_t*)0x7fff001fef9b = t504;
    *(uint8_t*)0x7fff001fef9a = t505;
    *(uint8_t*)0x7fff001fef99 = t506;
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
    *(uint8_t*)0x7fff001fefb7 = t507;
    *(uint8_t*)0x7fff001fefb6 = t508;
    *(uint8_t*)0x7fff001fefb5 = t509;
    *(uint8_t*)0x7fff001fefb4 = t510;
    *(uint8_t*)0x7fff001fefb3 = t511;
    *(uint8_t*)0x7fff001fefb2 = t512;
    *(uint8_t*)0x7fff001fefb1 = t513;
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

    // 0x140473c64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f9d2df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f9d2f0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428d72d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t486;
    *(uint8_t*)0x7fff001fee36 = t487;
    *(uint8_t*)0x7fff001fee35 = t488;
    *(uint8_t*)0x7fff001fee34 = t489;
    *(uint8_t*)0x7fff001fee33 = t490;
    *(uint8_t*)0x7fff001fee32 = t491;
    *(uint8_t*)0x7fff001fee31 = t492;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428d72e9: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t514;
    *(uint8_t*)0x7fff001feda6 = t515;
    *(uint8_t*)0x7fff001feda5 = t516;
    *(uint8_t*)0x7fff001feda4 = t517;
    *(uint8_t*)0x7fff001feda3 = t518;
    *(uint8_t*)0x7fff001feda2 = t519;
    *(uint8_t*)0x7fff001feda1 = t520;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1428d7317: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa0c8c9fdfc32dfdb;

    // 0x1428d732a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa0c8c9fdfc32dfdc;

    // 0x1428d732d: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x1428d733f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t521;
    *(uint8_t*)0x7fff001fed3e = t522;
    *(uint8_t*)0x7fff001fed3d = t523;
    *(uint8_t*)0x7fff001fed3c = t524;
    *(uint8_t*)0x7fff001fed3b = t525;
    *(uint8_t*)0x7fff001fed3a = t526;
    *(uint8_t*)0x7fff001fed39 = t527;
    *(uint64_t*)0x7fff001fed38 = v2864;

    // 0x1428d7356: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2879;

    // 0x1428d736e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2862;

    // 0x1428d7375: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1428d73aa: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t528;
    *(uint8_t*)0x7fff001fedd6 = t529;
    *(uint8_t*)0x7fff001fedd5 = t530;
    *(uint8_t*)0x7fff001fedd4 = t531;
    *(uint8_t*)0x7fff001fedd3 = t532;
    *(uint8_t*)0x7fff001fedd2 = t533;
    *(uint8_t*)0x7fff001fedd1 = t534;
    *(uint64_t*)0x7fff001fedd0 = v2993;

    // 0x1428d73cb: mov esi, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1428d73cd: and esi, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x1428d73cf: add esi, esi
    *(bytes<0>*)<sym> = t537;

    // 0x1428d73d1: lea r11d, [rax + rcx]
    *(bytes<0>*)<sym> = t538;

    // 0x1428d73da: and r11d, edx
    *(bytes<0>*)<sym> = t539;

    // 0x1428d73dd: neg esi
    *(bytes<0>*)<sym> = t540;

    // 0x1428d73df: lea r14d, [rax + rsi]
    *(bytes<0>*)<sym> = t541;

    // 0x1428d73e3: add r14d, 0x27ed
    *(bytes<0>*)<sym> = t542;

    // 0x1428d73ea: and r14d, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1428d73ed: mov r8d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1428d73f0: shr r8d, 0xf
    *(bytes<0>*)<sym> = t544;

    // 0x1428d73f4: mov r9d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1428d73f7: shr r9d, 0xe
    *(bytes<0>*)<sym> = t545;

    // 0x1428d73fb: and r9d, 0x2c3e
    *(bytes<0>*)<sym> = t546;

    // 0x1428d7404: cmp r11d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x1428d740d: cmp r14w, r11w
    *(bytes<0>*)<sym> = t548;

    // 0x1428d7414: add r8d, esi
    *(bytes<0>*)<sym> = t549;

    // 0x1428d741d: lea r11d, [r8 + r13]
    *(bytes<0>*)<sym> = t550;

    // 0x1428d7424: sub r11d, r9d
    *(bytes<0>*)<sym> = t551;

    // 0x1428d7427: sub r11d, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x1428d7430: shl r11d, 0xf
    *(bytes<0>*)<sym> = t553;

    // 0x1428d7434: or r11d, r14d
    *(bytes<0>*)<sym> = t554;

    // 0x1428d7437: and r15d, edx
    *(bytes<0>*)<sym> = t555;

    // 0x1428d743a: and r12d, edx
    *(bytes<0>*)<sym> = t556;

    // 0x1428d743d: mov r14d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1428d7440: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t557;
    *(uint8_t*)0x7fff001fed9e = t558;
    *(uint8_t*)0x7fff001fed9d = t559;
    *(uint8_t*)0x7fff001fed9c = t560;
    *(uint8_t*)0x7fff001fed9b = t561;
    *(uint8_t*)0x7fff001fed9a = t562;
    *(uint8_t*)0x7fff001fed99 = t563;
    *(uint64_t*)0x7fff001fed98 = v3030;

    // 0x1428d7447: shr r14d, 0x1e
    *(bytes<0>*)<sym> = t564;

    // 0x1428d744b: test r8d, 0x7fff
    *(bytes<0>*)<sym> = t565;

    // 0x1428d7459: cmp r15d, r13d
    *(bytes<0>*)<sym> = t566;

    // 0x1428d7463: cmp r12w, r15w
    *(bytes<0>*)<sym> = t567;

    // 0x1428d746b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3196;

    // 0x1428d7475: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x9f;
    *(uint8_t*)0x7fff001fed8e = 0x4f;
    *(uint8_t*)0x7fff001fed8d = 0xbc;
    *(uint8_t*)0x7fff001fed8c = 0x84;
    *(uint8_t*)0x7fff001fed8b = 0xac;
    *(uint8_t*)0x7fff001fed8a = 0x2c;
    *(uint8_t*)0x7fff001fed89 = 0xea;
    *(uint64_t*)0x7fff001fed88 = v3308;

    // 0x1428d7480: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t568;
    *(uint8_t*)0x7fff001fedb6 = t569;
    *(uint8_t*)0x7fff001fedb5 = t570;
    *(uint8_t*)0x7fff001fedb4 = t571;
    *(uint8_t*)0x7fff001fedb3 = t572;
    *(uint8_t*)0x7fff001fedb2 = t573;
    *(uint8_t*)0x7fff001fedb1 = t574;
    *(uint64_t*)0x7fff001fedb0 = v3321;

    // 0x1428d7488: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3334;

    // 0x1428d7493: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3347;

    // 0x1428d74a1: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t575;
    *(uint8_t*)0x7fff001fed4e = t576;
    *(uint8_t*)0x7fff001fed4d = t577;
    *(uint8_t*)0x7fff001fed4c = t578;
    *(uint8_t*)0x7fff001fed4b = t579;
    *(uint8_t*)0x7fff001fed4a = t580;
    *(uint8_t*)0x7fff001fed49 = t581;
    *(uint64_t*)0x7fff001fed48 = v3360;

    // 0x1428d74af: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3373;

    // 0x1428d74ba: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t582;
    *(uint8_t*)0x7fff001fed96 = t583;
    *(uint8_t*)0x7fff001fed95 = t584;
    *(uint8_t*)0x7fff001fed94 = t585;
    *(uint8_t*)0x7fff001fed93 = t586;
    *(uint8_t*)0x7fff001fed92 = t587;
    *(uint8_t*)0x7fff001fed91 = t588;
    *(uint64_t*)0x7fff001fed90 = v3386;

    // 0x1428d74c8: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t589;
    *(uint8_t*)0x7fff001fedae = t590;
    *(uint8_t*)0x7fff001fedad = t591;
    *(uint8_t*)0x7fff001fedac = t592;
    *(uint8_t*)0x7fff001fedab = t593;
    *(uint8_t*)0x7fff001fedaa = t594;
    *(uint8_t*)0x7fff001feda9 = t595;
    *(uint64_t*)0x7fff001feda8 = v3399;

    // 0x1428d74dd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t596;
    *(uint8_t*)0x7fff001fedbe = t597;
    *(uint8_t*)0x7fff001fedbd = t598;
    *(uint8_t*)0x7fff001fedbc = t599;
    *(uint8_t*)0x7fff001fedbb = t600;
    *(uint8_t*)0x7fff001fedba = t601;
    *(uint8_t*)0x7fff001fedb9 = t602;
    *(uint64_t*)0x7fff001fedb8 = v3414;

    // 0x1428d74ef: mov dword ptr [r15 + rdi], ecx
    *(uint8_t*)0x7fff001fed33 = t603;
    *(uint8_t*)0x7fff001fed32 = t604;
    *(uint8_t*)0x7fff001fed31 = t605;
    *(uint32_t*)0x7fff001fed30 = t606;

    // 0x1428d74f3: or r9d, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x1428d74f6: neg r9d
    *(bytes<0>*)<sym> = t608;

    // 0x1428d74f9: test r9d, 0x7fff
    *(bytes<0>*)<sym> = t609;

    // 0x1428d7514: movzx eax, r8b
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x1428d7518: shl eax, 0x1e
    *(bytes<0>*)<sym> = t612;

    // 0x1428d7520: and r11d, edi
    *(bytes<0>*)<sym> = t613;

    // 0x1428d7523: or r11d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x1428d7530: mov dword ptr [rax + r10], r11d
    *(uint8_t*)0x7fff001fed33 = t615;
    *(uint8_t*)0x7fff001fed32 = t616;
    *(uint8_t*)0x7fff001fed31 = t617;
    *(uint32_t*)0x7fff001fed30 = v3518;

    // 0x1428d75a6: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3637;

    // 0x1428d75bb: and r11d, eax
    *(bytes<0>*)<sym> = t618;

    // 0x1428d75be: lea r8d, [r10 + rax]
    *(bytes<0>*)<sym> = t619;

    // 0x1428d75c8: sub r8d, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x1428d75cb: sub r8d, r11d
    *(bytes<0>*)<sym> = t621;

    // 0x1428d75d1: and r14d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x1428d75d4: and eax, edx
    *(bytes<0>*)<sym> = t623;

    // 0x1428d75d6: and r8d, edx
    *(bytes<0>*)<sym> = t624;

    // 0x1428d75dc: shr ecx, 0xf
    *(bytes<0>*)<sym> = t625;

    // 0x1428d75e2: and r9d, edx
    *(bytes<0>*)<sym> = t626;

    // 0x1428d75e5: mov r15d, r12d
    *(bytes<0>*)<sym> = t627;

    // 0x1428d75eb: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t628;
    *(uint8_t*)0x7fff001fede6 = t629;
    *(uint8_t*)0x7fff001fede5 = t630;
    *(uint8_t*)0x7fff001fede4 = t631;
    *(uint8_t*)0x7fff001fede3 = t632;
    *(uint8_t*)0x7fff001fede2 = t633;
    *(uint8_t*)0x7fff001fede1 = t634;
    *(uint64_t*)0x7fff001fede0 = v3675;

    // 0x1428d75ef: shr r15d, 0xf
    *(bytes<0>*)<sym> = t635;

    // 0x1428d75f3: add ecx, r15d
    *(bytes<0>*)<sym> = t636;

    // 0x1428d75f9: shr r12d, 0xe
    *(bytes<0>*)<sym> = t637;

    // 0x1428d75ff: cmp r14w, ax
    *(bytes<0>*)<sym> = t638;

    // 0x1428d7609: cmp r8w, ax
    *(bytes<0>*)<sym> = t639;

    // 0x1428d7611: add ecx, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x1428d7615: and eax, edx
    *(bytes<0>*)<sym> = t641;

    // 0x1428d7617: sub ecx, r12d
    *(bytes<0>*)<sym> = t642;

    // 0x1428d761a: sub ecx, r14d
    *(bytes<0>*)<sym> = t643;

    // 0x1428d761d: and edx, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x1428d761f: shl ecx, 0xf
    *(bytes<0>*)<sym> = t645;

    // 0x1428d7622: or ecx, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x1428d7625: shr r10d, 0x1e
    *(bytes<0>*)<sym> = t647;

    // 0x1428d7629: mov r8d, r13d
    *(bytes<0>*)<sym> = t648;

    // 0x1428d762c: shr r8d, 0x1e
    *(bytes<0>*)<sym> = t649;

    // 0x1428d7630: shr r11d, 0x1d
    *(bytes<0>*)<sym> = t650;

    // 0x1428d7634: cmp r9w, ax
    *(bytes<0>*)<sym> = t651;

    // 0x1428d763c: add r15d, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x1428d763f: test r15d, 0x7fff
    *(bytes<0>*)<sym> = t653;

    // 0x1428d7650: cmp dx, ax
    *(bytes<0>*)<sym> = t654;

    // 0x1428d7656: add r12d, r14d
    *(bytes<0>*)<sym> = t655;

    // 0x1428d7659: neg r12d
    *(bytes<0>*)<sym> = t656;

    // 0x1428d765c: test r12d, 0x7fff
    *(bytes<0>*)<sym> = t657;

    // 0x1428d7678: and ecx, edi
    *(bytes<0>*)<sym> = t658;

    // 0x1428d767a: movzx eax, r8b
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x1428d767e: shl eax, 0x1e
    *(bytes<0>*)<sym> = t661;

    // 0x1428d7681: or ecx, eax
    *(bytes<0>*)<sym> = t662;

    // 0x1428d7683: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t663;
    *(uint8_t*)0x7fff001fedf2 = t664;
    *(uint8_t*)0x7fff001fedf1 = t665;
    *(uint32_t*)0x7fff001fedf0 = v4053;

    // 0x1428d76a9: cmp r8, rax
    *(bytes<0>*)<sym> = t666;

    // 0x1428d76ac: mov eax, r10d
    *(bytes<0>*)<sym> = t667;

    // 0x1428d76af: adc eax, 0
    *(bytes<0>*)<sym> = t668;

    // 0x1428d76bc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t669;
    *(uint8_t*)0x7fff001fedfe = t670;
    *(uint8_t*)0x7fff001fedfd = t671;
    *(uint8_t*)0x7fff001fedfc = t672;
    *(uint8_t*)0x7fff001fedfb = t673;
    *(uint8_t*)0x7fff001fedfa = t674;
    *(uint8_t*)0x7fff001fedf9 = t675;
    *(uint64_t*)0x7fff001fedf8 = v4126;

    // 0x1428d76d0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x61b0bf4c841e6a4e;

    // 0x1428d76de: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4165;

    // 0x1428d76f3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t676;
    *(uint8_t*)0x7fff001fedc6 = t677;
    *(uint8_t*)0x7fff001fedc5 = t678;
    *(uint8_t*)0x7fff001fedc4 = t679;
    *(uint8_t*)0x7fff001fedc3 = t680;
    *(uint8_t*)0x7fff001fedc2 = t681;
    *(uint8_t*)0x7fff001fedc1 = t682;
    *(uint64_t*)0x7fff001fedc0 = v4201;

    // 0x1428d7750: cmp r12, rbx
    *(bytes<0>*)<sym> = 0xbf7bb7800;

    // 0x1428d7759: cmp rbx, r14
    *(bytes<0>*)<sym> = 0xfffffff33627cfff;

    // 0x1428d7799: cmp rax, r8
    *(bytes<0>*)<sym> = 0xfffffffb441a6377;

    // 0x1428d77c1: cmp rsi, rdi
    *(bytes<0>*)<sym> = t683;

    // 0x1428d77c4: adc r10d, 0
    *(bytes<0>*)<sym> = t684;

    // 0x1428d780b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x227419c97ac9481a;

    // 0x1428d7812: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4603;

    // 0x1428d7846: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t685;
    *(uint8_t*)0x7fff001fee2e = t686;
    *(uint8_t*)0x7fff001fee2d = t687;
    *(uint8_t*)0x7fff001fee2c = t688;
    *(uint8_t*)0x7fff001fee2b = t689;
    *(uint8_t*)0x7fff001fee2a = t690;
    *(uint8_t*)0x7fff001fee29 = t691;
    *(uint64_t*)0x7fff001fee28 = v4679;

    // 0x1428d78a7: mov edi, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x1428d78a9: and edi, 0x3ffff
    *(bytes<0>*)<sym> = t693;

    // 0x1428d78af: shl edi, 0xb
    *(bytes<0>*)<sym> = t694;

    // 0x1428d78b2: and ecx, 0x1fc0000
    *(bytes<0>*)<sym> = t695;

    // 0x1428d78ca: and esi, 0xb21eb3
    *(bytes<0>*)<sym> = t696;

    // 0x1428d78d0: cmp r9, r11
    *(bytes<0>*)<sym> = t697;

    // 0x1428d78d3: adc r8d, 0
    *(bytes<0>*)<sym> = t698;

    // 0x1428d78d7: cmp r9, r10
    *(bytes<0>*)<sym> = t699;

    // 0x1428d78da: sbb r8d, esi
    *(bytes<0>*)<sym> = t700;

    // 0x1428d78dd: add r8d, 0x8590f59
    *(bytes<0>*)<sym> = t701;

    // 0x1428d78e7: and esi, 0xffe0000
    *(bytes<0>*)<sym> = t702;

    // 0x1428d78ed: shr esi, 0x11
    *(bytes<0>*)<sym> = t703;

    // 0x1428d78f5: cmp rcx, rsi
    *(bytes<0>*)<sym> = t704;

    // 0x1428d78ff: shl r8d, 0xb
    *(bytes<0>*)<sym> = t705;

    // 0x1428d7903: cmp rcx, rdi
    *(bytes<0>*)<sym> = t706;

    // 0x1428d7906: adc r10d, r8d
    *(bytes<0>*)<sym> = t707;

    // 0x1428d7910: cmp rcx, rax
    *(bytes<0>*)<sym> = t708;

    // 0x1428d7913: adc r10d, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x1428d7916: add r10d, 0x726f5e1
    *(bytes<0>*)<sym> = t710;

    // 0x1428d7924: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t711;
    *(uint8_t*)0x7fff001fed56 = t712;
    *(uint8_t*)0x7fff001fed55 = t713;
    *(uint8_t*)0x7fff001fed54 = t714;
    *(uint8_t*)0x7fff001fed53 = t715;
    *(uint8_t*)0x7fff001fed52 = t716;
    *(uint8_t*)0x7fff001fed51 = t717;
    *(uint64_t*)0x7fff001fed50 = v5003;

    // 0x1428d79d4: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d79da: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x5f717f;

    // 0x1428d7a16: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d7a22: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d7a32: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x667ea3;

    // 0x1428d7a54: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xfe;
    *(uint8_t*)0x7fff001fed66 = 0x35;
    *(uint8_t*)0x7fff001fed65 = 0x73;
    *(uint8_t*)0x7fff001fed64 = 0x3f;
    *(uint8_t*)0x7fff001fed63 = 0x51;
    *(uint8_t*)0x7fff001fed62 = 0xdf;
    *(uint8_t*)0x7fff001fed61 = 0x71;
    *(uint64_t*)0x7fff001fed60 = v5440;

    // 0x1428d7b53: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t718;
    *(uint8_t*)0x7fff001fed5e = t719;
    *(uint8_t*)0x7fff001fed5d = t720;
    *(uint8_t*)0x7fff001fed5c = t721;
    *(uint8_t*)0x7fff001fed5b = t722;
    *(uint8_t*)0x7fff001fed5a = t723;
    *(uint8_t*)0x7fff001fed59 = t724;
    *(uint64_t*)0x7fff001fed58 = v5744;

    // 0x1428d7ba6: mov dword ptr [rcx + r11], ebx
    *(uint8_t*)0x7fff001fed33 = t663;
    *(uint8_t*)0x7fff001fed32 = t664;
    *(uint8_t*)0x7fff001fed31 = t665;
    *(uint32_t*)0x7fff001fed30 = v4053;

    // 0x1428d7bb2: mov qword ptr [r11 + rcx], r14
    *(uint8_t*)0x7fff001fed37 = 0x74;
    *(uint8_t*)0x7fff001fed36 = 0xb3;
    *(uint8_t*)0x7fff001fed35 = 0xdd;
    *(uint8_t*)0x7fff001fed34 = 0x99;
    *(uint8_t*)0x7fff001fed33 = 0x59;
    *(uint8_t*)0x7fff001fed32 = 0xc9;
    *(uint8_t*)0x7fff001fed31 = 0xbc;
    *(uint64_t*)0x7fff001fed30 = v4465;

    // 0x1428d7bca: cmp r10, rcx
    *(bytes<0>*)<sym> = t725;

    // 0x1428d7bd5: and ecx, edi
    *(bytes<0>*)<sym> = t726;

    // 0x1428d7bda: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t727;
    *(uint8_t*)0x7fff001fee16 = t728;
    *(uint8_t*)0x7fff001fee15 = t729;
    *(uint8_t*)0x7fff001fee14 = t730;
    *(uint8_t*)0x7fff001fee13 = t731;
    *(uint8_t*)0x7fff001fee12 = t732;
    *(uint8_t*)0x7fff001fee11 = t733;
    *(uint64_t*)0x7fff001fee10 = v5889;

    // 0x1428d7ca9: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6114;

    // 0x1428d7cd1: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5961;

    // 0x1428d7d0a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d65d2abb7cf5d83;

    // 0x1428d7d3f: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6294;

    // 0x1428d7d4d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x76;
    *(uint8_t*)0x7fff001fedc6 = 0xbe;
    *(uint8_t*)0x7fff001fedc5 = 0x1a;
    *(uint8_t*)0x7fff001fedc4 = 0x97;
    *(uint8_t*)0x7fff001fedc3 = 0xb1;
    *(uint8_t*)0x7fff001fedc2 = 0x72;
    *(uint8_t*)0x7fff001fedc1 = 0x85;
    *(uint64_t*)0x7fff001fedc0 = v6323;

    // 0x1428d7e6f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6663;

    // 0x1428d7eb7: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = t734;
    *(uint8_t*)0x7fff001ff00e = t735;
    *(uint8_t*)0x7fff001ff00d = t736;
    *(uint8_t*)0x7fff001ff00c = t737;
    *(uint8_t*)0x7fff001ff00b = t738;
    *(uint8_t*)0x7fff001ff00a = t739;
    *(uint8_t*)0x7fff001ff009 = t740;
    *(uint64_t*)0x7fff001ff008 = v5496;

    // 0x1428d7ebe: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6753;

    // 0x1428d7fac: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7037;

    // 0x1428d7ff7: cmp r10, rcx
    *(bytes<0>*)<sym> = t741;

    // 0x1428d8022: movzx ecx, bl
    *(bytes<0>*)<sym> = t742;
    *(bytes<0>*)<sym> = t743;

    // 0x1428d8028: and r10d, ecx
    *(bytes<0>*)<sym> = t744;

    // 0x1428d8035: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t745;
    *(uint8_t*)0x7fff001fedbe = t746;
    *(uint8_t*)0x7fff001fedbd = t747;
    *(uint8_t*)0x7fff001fedbc = t748;
    *(uint8_t*)0x7fff001fedbb = t749;
    *(uint8_t*)0x7fff001fedba = t750;
    *(uint8_t*)0x7fff001fedb9 = t751;
    *(uint64_t*)0x7fff001fedb8 = v7212;

    // 0x1428d8073: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t752;
    *(uint8_t*)0x7fff001fee26 = t753;
    *(uint8_t*)0x7fff001fee25 = t754;
    *(uint8_t*)0x7fff001fee24 = t755;
    *(uint8_t*)0x7fff001fee23 = t756;
    *(uint8_t*)0x7fff001fee22 = t757;
    *(uint8_t*)0x7fff001fee21 = t758;
    *(uint64_t*)0x7fff001fee20 = v7304;

    // 0x1428d8085: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7329;

    // 0x1428d8149: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t759;
    *(uint8_t*)0x7fff001fed7e = t760;
    *(uint8_t*)0x7fff001fed7d = t761;
    *(uint8_t*)0x7fff001fed7c = t762;
    *(uint8_t*)0x7fff001fed7b = t763;
    *(uint8_t*)0x7fff001fed7a = t764;
    *(uint8_t*)0x7fff001fed79 = t765;
    *(uint64_t*)0x7fff001fed78 = v7538;

    // 0x1428d816d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb3;
    *(uint8_t*)0x7fff001fedb6 = 0xe3;
    *(uint8_t*)0x7fff001fedb5 = 0x65;
    *(uint8_t*)0x7fff001fedb4 = 0xe4;
    *(uint8_t*)0x7fff001fedb3 = 0x42;
    *(uint8_t*)0x7fff001fedb2 = 0x8;
    *(uint8_t*)0x7fff001fedb1 = 0x65;
    *(uint64_t*)0x7fff001fedb0 = v7568;

    // 0x1428d8181: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x4c;
    *(uint8_t*)0x7fff001fee0e = 0x1c;
    *(uint8_t*)0x7fff001fee0d = 0x9a;
    *(uint8_t*)0x7fff001fee0c = 0x1b;
    *(uint8_t*)0x7fff001fee0b = 0xbd;
    *(uint8_t*)0x7fff001fee0a = 0xf7;
    *(uint8_t*)0x7fff001fee09 = 0x9a;
    *(uint64_t*)0x7fff001fee08 = v7591;

    // 0x1428d81a9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t766;
    *(uint8_t*)0x7fff001fed76 = t767;
    *(uint8_t*)0x7fff001fed75 = t768;
    *(uint8_t*)0x7fff001fed74 = t769;
    *(uint8_t*)0x7fff001fed73 = t770;
    *(uint8_t*)0x7fff001fed72 = t771;
    *(uint8_t*)0x7fff001fed71 = t772;
    *(uint64_t*)0x7fff001fed70 = v7194;

    // 0x1428d81ca: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t773;
    *(uint8_t*)0x7fff001fedd6 = t774;
    *(uint8_t*)0x7fff001fedd5 = t775;
    *(uint8_t*)0x7fff001fedd4 = t776;
    *(uint8_t*)0x7fff001fedd3 = t777;
    *(uint8_t*)0x7fff001fedd2 = t778;
    *(uint8_t*)0x7fff001fedd1 = t779;
    *(uint64_t*)0x7fff001fedd0 = v7710;

    // 0x1428d8219: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t780;
    *(uint8_t*)0x7fff001fee06 = t781;
    *(uint8_t*)0x7fff001fee05 = t782;
    *(uint8_t*)0x7fff001fee04 = t783;
    *(uint8_t*)0x7fff001fee03 = t784;
    *(uint8_t*)0x7fff001fee02 = t785;
    *(uint8_t*)0x7fff001fee01 = t786;
    *(uint64_t*)0x7fff001fee00 = v7813;

    // 0x1428d8241: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t787;
    *(uint8_t*)0x7fff001fede6 = t788;
    *(uint8_t*)0x7fff001fede5 = t789;
    *(uint8_t*)0x7fff001fede4 = t790;
    *(uint8_t*)0x7fff001fede3 = t791;
    *(uint8_t*)0x7fff001fede2 = t792;
    *(uint8_t*)0x7fff001fede1 = t793;
    *(uint64_t*)0x7fff001fede0 = v7861;

    // 0x1428d825b: mov r12d, ecx
    *(bytes<0>*)<sym> = t794;

    // 0x1428d8265: lea r11d, [rcx + r13]
    *(bytes<0>*)<sym> = t794;

    // 0x1428d826c: lea ecx, [r11 + r15]
    *(bytes<0>*)<sym> = t795;

    // 0x1428d827b: and r11d, r15d
    *(bytes<0>*)<sym> = t796;

    // 0x1428d827e: add r11d, r11d
    *(bytes<0>*)<sym> = t797;

    // 0x1428d8283: sub ecx, r11d
    *(bytes<0>*)<sym> = t798;

    // 0x1428d828d: and eax, edi
    *(bytes<0>*)<sym> = t799;

    // 0x1428d828f: add eax, eax
    *(bytes<0>*)<sym> = t800;

    // 0x1428d8294: add ecx, edi
    *(bytes<0>*)<sym> = t801;

    // 0x1428d8299: sub ecx, eax
    *(bytes<0>*)<sym> = t802;

    // 0x1428d82a6: and r14d, eax
    *(bytes<0>*)<sym> = t803;

    // 0x1428d82a9: and ebx, eax
    *(bytes<0>*)<sym> = t804;

    // 0x1428d82ab: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = t805;
    *(uint8_t*)0x7fff001fedaa = t806;
    *(uint8_t*)0x7fff001feda9 = t807;
    *(uint32_t*)0x7fff001feda8 = v8018;

    // 0x1428d82b1: and r10d, eax
    *(bytes<0>*)<sym> = t803;

    // 0x1428d82b4: and r9d, eax
    *(bytes<0>*)<sym> = t808;

    // 0x1428d82b7: mov dword ptr [rbp - 0x90], r9d
    *(uint8_t*)0x7fff001feda3 = t809;
    *(uint8_t*)0x7fff001feda2 = t810;
    *(uint8_t*)0x7fff001feda1 = t811;
    *(uint32_t*)0x7fff001feda0 = v8041;

    // 0x1428d82be: and r11d, eax
    *(bytes<0>*)<sym> = t812;

    // 0x1428d82c1: and ecx, eax
    *(bytes<0>*)<sym> = t813;

    // 0x1428d82c9: mov eax, esi
    *(bytes<0>*)<sym> = t814;

    // 0x1428d82cb: shr eax, 0x15
    *(bytes<0>*)<sym> = t815;

    // 0x1428d82ce: mov r9d, r15d
    *(bytes<0>*)<sym> = t816;

    // 0x1428d82d1: shr r9d, 0x15
    *(bytes<0>*)<sym> = t817;

    // 0x1428d82db: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d82e2: shr r15d, 0x14
    *(bytes<0>*)<sym> = t818;

    // 0x1428d82e9: shr esi, 0x14
    *(bytes<0>*)<sym> = t819;

    // 0x1428d82ec: cmp r14d, r8d
    *(bytes<0>*)<sym> = v8010;

    // 0x1428d82ef: adc eax, ebx
    *(bytes<0>*)<sym> = t820;

    // 0x1428d82fa: lea esi, [rsi + r8*2]
    *(bytes<0>*)<sym> = t821;

    // 0x1428d82fe: and esi, r15d
    *(bytes<0>*)<sym> = t822;

    // 0x1428d8307: cmp ebx, r10d
    *(bytes<0>*)<sym> = t823;

    // 0x1428d830a: adc eax, r9d
    *(bytes<0>*)<sym> = t824;

    // 0x1428d830f: cmp ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t825;

    // 0x1428d8315: sbb eax, esi
    *(bytes<0>*)<sym> = t826;

    // 0x1428d8319: and esi, 0x223
    *(bytes<0>*)<sym> = t827;

    // 0x1428d8321: cmp ecx, r11d
    *(bytes<0>*)<sym> = t828;

    // 0x1428d832d: cmp r11d, ebx
    *(bytes<0>*)<sym> = t829;

    // 0x1428d833b: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t830;
    *(uint8_t*)0x7fff001fee46 = t831;
    *(uint8_t*)0x7fff001fee45 = t832;
    *(uint8_t*)0x7fff001fee44 = t833;
    *(uint8_t*)0x7fff001fee43 = t834;
    *(uint8_t*)0x7fff001fee42 = t835;
    *(uint8_t*)0x7fff001fee41 = t836;
    *(uint64_t*)0x7fff001fee40 = v8274;

    // 0x1428d8346: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t837;
    *(uint8_t*)0x7fff001fee4e = t838;
    *(uint8_t*)0x7fff001fee4d = t839;
    *(uint8_t*)0x7fff001fee4c = t840;
    *(uint8_t*)0x7fff001fee4b = t841;
    *(uint8_t*)0x7fff001fee4a = t842;
    *(uint8_t*)0x7fff001fee49 = t843;
    *(uint64_t*)0x7fff001fee48 = v8287;

    // 0x1428d834f: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t844;
    *(uint8_t*)0x7fff001fee76 = t845;
    *(uint8_t*)0x7fff001fee75 = t846;
    *(uint8_t*)0x7fff001fee74 = t847;
    *(uint8_t*)0x7fff001fee73 = t848;
    *(uint8_t*)0x7fff001fee72 = t849;
    *(uint8_t*)0x7fff001fee71 = t850;
    *(uint64_t*)0x7fff001fee70 = v8300;

    // 0x1428d8354: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t851;
    *(uint8_t*)0x7fff001fee8e = t852;
    *(uint8_t*)0x7fff001fee8d = t853;
    *(uint8_t*)0x7fff001fee8c = t854;
    *(uint8_t*)0x7fff001fee8b = t855;
    *(uint8_t*)0x7fff001fee8a = t856;
    *(uint8_t*)0x7fff001fee89 = t857;
    *(uint64_t*)0x7fff001fee88 = v7843;

    // 0x1428d835d: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t858;
    *(uint8_t*)0x7fff001fef2e = t859;
    *(uint8_t*)0x7fff001fef2d = t860;
    *(uint8_t*)0x7fff001fef2c = t861;
    *(uint8_t*)0x7fff001fef2b = t862;
    *(uint8_t*)0x7fff001fef2a = t863;
    *(uint8_t*)0x7fff001fef29 = t864;
    *(uint64_t*)0x7fff001fef28 = v8324;

    // 0x1428d8365: adc eax, 0
    *(bytes<0>*)<sym> = t865;

    // 0x1428d8368: lea edx, [rdi + rsi*2]
    *(bytes<0>*)<sym> = t866;

    // 0x1428d836b: sub eax, edx
    *(bytes<0>*)<sym> = t867;

    // 0x1428d836d: add eax, 0x223
    *(bytes<0>*)<sym> = t868;

    // 0x1428d8465: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t869;
    *(uint8_t*)0x7fff001fef36 = t870;
    *(uint8_t*)0x7fff001fef35 = t871;
    *(uint8_t*)0x7fff001fef34 = t872;
    *(uint8_t*)0x7fff001fef33 = t873;
    *(uint8_t*)0x7fff001fef32 = t874;
    *(uint8_t*)0x7fff001fef31 = t875;
    *(uint64_t*)0x7fff001fef30 = v8674;

    // 0x1428d84d1: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t876;
    *(uint8_t*)0x7fff001fef3e = t877;
    *(uint8_t*)0x7fff001fef3d = t878;
    *(uint8_t*)0x7fff001fef3c = t879;
    *(uint8_t*)0x7fff001fef3b = t880;
    *(uint8_t*)0x7fff001fef3a = t881;
    *(uint8_t*)0x7fff001fef39 = t882;
    *(uint64_t*)0x7fff001fef38 = v8795;

    // 0x1428d8546: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t883;
    *(uint8_t*)0x7fff001fefb6 = t884;
    *(uint8_t*)0x7fff001fefb5 = t885;
    *(uint8_t*)0x7fff001fefb4 = t886;
    *(uint8_t*)0x7fff001fefb3 = t887;
    *(uint8_t*)0x7fff001fefb2 = t888;
    *(uint8_t*)0x7fff001fefb1 = t889;
    *(uint64_t*)0x7fff001fefb0 = v8954;

    // 0x1428d85fb: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t890;
    *(uint8_t*)0x7fff001fefde = t891;
    *(uint8_t*)0x7fff001fefdd = t892;
    *(uint8_t*)0x7fff001fefdc = t893;
    *(uint8_t*)0x7fff001fefdb = t894;
    *(uint8_t*)0x7fff001fefda = t895;
    *(uint8_t*)0x7fff001fefd9 = t896;
    *(uint64_t*)0x7fff001fefd8 = v9161;

    // 0x1428d860d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x43;
    *(uint8_t*)0x7fff001fefe6 = 0x76;
    *(uint8_t*)0x7fff001fefe5 = 0x20;
    *(uint8_t*)0x7fff001fefe4 = 0xc7;
    *(uint8_t*)0x7fff001fefe3 = 0xae;
    *(uint8_t*)0x7fff001fefe2 = 0xb9;
    *(uint8_t*)0x7fff001fefe1 = 0xd;
    *(uint64_t*)0x7fff001fefe0 = v9180;

    // 0x1428d8615: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xfa;
    *(uint8_t*)0x7fff001fefee = 0x15;
    *(uint8_t*)0x7fff001fefed = 0xa7;
    *(uint8_t*)0x7fff001fefec = 0x56;
    *(uint8_t*)0x7fff001fefeb = 0x7b;
    *(uint8_t*)0x7fff001fefea = 0xb7;
    *(uint8_t*)0x7fff001fefe9 = 0x9;
    *(uint64_t*)0x7fff001fefe8 = v8999;

    // 0x1403d92e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x1403d92ec;

    // 0x1403d92f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x92;
    *(uint64_t*)0x7fff001feff8 = 0x1403d92f8;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t897;
    *(uint8_t*)0xfe35733f51df717f = t897;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t898;
    *(uint8_t*)0xfe35733f51df717f = t898;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t899;
    *(uint8_t*)0xfe35733f51df717f = t899;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t900;
    *(uint8_t*)0xfe35733f51df717f = t900;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t901;
    *(uint8_t*)0xfe35733f51df717f = t901;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t902;
    *(uint8_t*)0xfe35733f51df717f = t902;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t903;
    *(uint8_t*)0xfe35733f51df717f = t903;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t904;
    *(uint8_t*)0xfe35733f51df717f = t904;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t905;
    *(uint8_t*)0xfe35733f51df717f = t905;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t906;
    *(uint8_t*)0xfe35733f51df717f = t906;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t907;
    *(uint8_t*)0xfe35733f51df717f = t907;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t908;
    *(uint8_t*)0xfe35733f51df717f = t908;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t909;
    *(uint8_t*)0xfe35733f51df717f = t909;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t910;
    *(uint8_t*)0xfe35733f51df717f = t910;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t911;
    *(uint8_t*)0xfe35733f51df717f = t911;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t912;
    *(uint8_t*)0xfe35733f51df717f = t912;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t913;
    *(uint8_t*)0xfe35733f51df717f = t913;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t914;
    *(uint8_t*)0xfe35733f51df717f = t914;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t915;
    *(uint8_t*)0xfe35733f51df717f = t915;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t916;
    *(uint8_t*)0xfe35733f51df717f = t916;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t917;
    *(uint8_t*)0xfe35733f51df717f = t917;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t918;
    *(uint8_t*)0xfe35733f51df717f = t918;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t919;
    *(uint8_t*)0xfe35733f51df717f = t919;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t920;
    *(uint8_t*)0xfe35733f51df717f = t920;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t921;
    *(uint8_t*)0xfe35733f51df717f = t921;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t922;
    *(uint8_t*)0xfe35733f51df717f = t922;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t923;
    *(uint8_t*)0xfe35733f51df717f = t923;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t924;
    *(uint8_t*)0xfe35733f51df717f = t924;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t925;
    *(uint8_t*)0xfe35733f51df717f = t925;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t926;
    *(uint8_t*)0xfe35733f51df717f = t926;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t927;
    *(uint8_t*)0xfe35733f51df717f = t927;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t928;
    *(uint8_t*)0xfe35733f51df717f = t928;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t929;
    *(uint8_t*)0xfe35733f51df717f = t929;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t930;
    *(uint8_t*)0xfe35733f51df717f = t930;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t931;
    *(uint8_t*)0xfe35733f51df717f = t931;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t932;
    *(uint8_t*)0xfe35733f51df717f = t932;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t933;
    *(uint8_t*)0xfe35733f51df717f = t933;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t934;
    *(uint8_t*)0xfe35733f51df717f = t934;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t935;
    *(uint8_t*)0xfe35733f51df717f = t935;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t936;
    *(uint8_t*)0xfe35733f51df717f = t936;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t937;
    *(uint8_t*)0xfe35733f51df717f = t937;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t938;
    *(uint8_t*)0xfe35733f51df717f = t938;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t939;
    *(uint8_t*)0xfe35733f51df717f = t939;
```
