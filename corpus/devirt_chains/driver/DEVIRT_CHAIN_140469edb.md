# Devirtualized pseudocode — chain driver_140469edb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140469edb` |
| seed | `0xe55a8480150cf512` |
| insns_emulated | `1365` |
| expected_insns | `1304` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403dfb7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1186 |
| raw mem_writes | 1663 |
| stmts after lifting | 2849 |
| constant-only writes before fold | 1410 |
| constant-only writes after fold  | 1410 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 989 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3113 - v2860)
    t2 = concat(extract<63:8>(v2833), 0x0)
    t3 = (v3185 - v3193)
    t4 = (v3205 + v3197)
    t5 = (v3193 + v2860)
    t6 = (v3790 ^ v3788)
    t7 = (v3792 * v3788)
    t8 = (v3803 >> 0x3c)
    t9 = (v3812 >> 0x20)
   t10 = (v3814 >> (zext<64>(extract<7:0>(v3805)) & 0x3f))
   t11 = (v3830 ^ v3828)
   t12 = (v3832 * v3828)
   t13 = (v3843 >> 0x3c)
   t14 = (v3852 >> 0x20)
   t15 = (v3854 >> (zext<64>(extract<7:0>(v3845)) & 0x3f))
   t16 = (v3821 ^ v3799)
   t17 = (v3868 * v3788)
   t18 = (v3861 ^ v3839)
   t19 = (v3879 * v3828)
   t20 = (v3875 ^ v3886)
   t21 = (v3897 ^ v3890)
   t22 = (v3908 ^ v3906)
   t23 = (v3910 * v3906)
   t24 = (v3921 >> 0x3c)
   t25 = (v3930 >> 0x20)
   t26 = (v3932 >> (zext<64>(extract<7:0>(v3923)) & 0x3f))
   t27 = (v3939 ^ v3917)
   t28 = (v3946 * v3906)
   t29 = (v3953 ^ v3886)
   t30 = (v3964 ^ v3957)
   t31 = (v3966 | v3899)
   t32 = concat(0x0, ((v4012 == 1) ? 0x1 : 0x0))
   t33 = (v4018 ^ v4016)
   t34 = (v4020 * v4016)
   t35 = (v4031 >> 0x3c)
   t36 = (v4040 >> 0x20)
   t37 = (v4042 >> (zext<64>(extract<7:0>(v4033)) & 0x3f))
   t38 = (v4049 ^ v4027)
   t39 = (v4069 * v4016)
   t40 = concat(0x0, (0x1 & ((v4012 == 1) ? 0x1 : 0x0)))
   t41 = (v4076 ^ v3886)
   t42 = concat(0x0, ((v4102 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4113)
   t44 = zext<?>(v4116)
   t45 = (v2831 ^ v4137)
   t46 = (v4139 * v4137)
   t47 = (v4150 >> 0x3c)
   t48 = (v4159 >> 0x20)
   t49 = (v4161 >> (zext<64>(extract<7:0>(v4152)) & 0x3f))
   t50 = (v4168 ^ v4146)
   t51 = (v4175 * v4137)
   t52 = (v4182 ^ v3886)
   t53 = (v4212 - v4204)
   t54 = (v4222 + v4214)
   t55 = (v4224 * v4124)
   t56 = (v4272 + v4204)
   t57 = (v4442 - v4276)
   t58 = (v4648 - v4276)
   t59 = (v4650 - v4465)
   t60 = (v4666 + v4658)
   t61 = (v4680 ^ v4676)
   t62 = (v4682 * v4676)
   t63 = (v4693 >> 0x3c)
   t64 = (v4702 >> 0x20)
   t65 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
   t66 = (v4720 ^ v4718)
   t67 = (v4722 * v4718)
   t68 = (v4733 >> 0x3c)
   t69 = (v4742 >> 0x20)
   t70 = (v4744 >> (zext<64>(extract<7:0>(v4735)) & 0x3f))
   t71 = (v4711 ^ v4689)
   t72 = (v4758 * v4676)
   t73 = (v4751 ^ v4729)
   t74 = (v4769 * v4718)
   t75 = (v4776 ^ v4765)
   t76 = (v4787 ^ v4780)
   t77 = (v4798 ^ v4796)
   t78 = (v4800 * v4796)
   t79 = (v4811 >> 0x3c)
   t80 = (v4820 >> 0x20)
   t81 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
   t82 = (v4829 ^ v4807)
   t83 = (v4836 * v4796)
   t84 = (v4843 ^ v4765)
   t85 = (v4854 ^ v4847)
   t86 = (v4878 + v4276)
   t87 = (v4888 - v4880)
   t88 = (v4856 | v4789)
   t89 = concat(0x0, ((v4920 == 1) ? 0x1 : 0x0))
   t90 = (v4933 ^ v4931)
   t91 = (v4935 * v4931)
   t92 = (v4946 >> 0x3c)
   t93 = (v4955 >> 0x20)
   t94 = (v4957 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
   t95 = (v4964 ^ v4942)
   t96 = (v4971 * v4931)
   t97 = (v4978 ^ v4765)
   t98 = concat(0x0, ((v5004 == 1) ? 0x1 : 0x0))
   t99 = (v4678 ^ v5017)
  t100 = (v5019 * v5017)
  t101 = (v5030 >> 0x3c)
  t102 = (v5039 >> 0x20)
  t103 = (v5041 >> (zext<64>(extract<7:0>(v5032)) & 0x3f))
  t104 = (v5048 ^ v5026)
  t105 = (v5055 * v5017)
  t106 = (v5062 ^ v4765)
  t107 = (v5066 - v4276)
  t108 = (v5073 - v4465)
  t109 = (v5105 + v5097)
  t110 = (v4880 + v5115)
  t111 = (v5133 + v5125)
  t112 = (v5159 - v5166)
  t113 = (v5176 + v5168)
  t114 = (v5229 - v5231)
  t115 = (v5241 | v4117)
  t116 = (v5250 * v5243)
  t117 = (v5258 * v5243)
  t118 = (v5243 | v5270)
  t119 = (v5281 * v5233)
  t120 = (v5294 - v5288)
  t121 = (v5314 + v5231)
  t122 = (v5476 + v4186)
  t123 = (v5478 * v4117)
  t124 = (v5509 - v5496)
  t125 = (v5525 + v5517)
  t126 = (v5496 + v5537)
  t127 = (v5549 + v5545)
  t128 = (v5617 + v5266)
  t129 = (v5266 - v5627)
  t130 = (v5639 + v5631)
  t131 = (v5252 + v5486)
  t132 = (v5653 + v5627)
  t133 = (v5677 + v5669)
  t134 = (v5679 + v5147)
  t135 = (v5205 + v5707)
  t136 = zext<?>(v5793)
  t137 = zext<?>(v5854)
  t138 = zext<?>(v5945)
  t139 = zext<?>(v6006)
  t140 = zext<?>(v6037)
  t141 = zext<?>(v6068)
  t142 = zext<?>(v6249)
  t143 = zext<?>(v6340)
  t144 = zext<?>(v6401)
  t145 = zext<?>(v6492)
  t146 = (v5713 + v5707)
  t147 = (v6515 & 0xfffffffffffffff0)
  t148 = (v6526 - 0x8)
  t149 = (v6545 + v6543)
  t150 = (v6566 + v6543)
  t151 = (v6547 + 0x140003dc3)
  t152 = (v6595 + v6587)
  t153 = (v6533 - 0x8)
  t154 = (v6607 - 0xa0)
  t155 = concat(0x0, (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0))
  t156 = (0xffffffffffffff60 + v6619)
  t157 = (v6686 - v6684)
  t158 = (v6698 ^ v6663)
  t159 = (v6700 + v6690)
  t160 = (v6715 + v6707)
  t161 = (v6717 * v6682)
  t162 = (v6790 ^ v6663)
  t163 = (v6799 + v6792)
  t164 = (v6809 ^ v6663)
  t165 = (v6690 + v6811)
  t166 = (v6818 + v6820)
  t167 = (v6822 * v6682)
  t168 = (v6845 ^ v6663)
  t169 = (v6854 - v6684)
  t170 = (v6867 + v6847)
  t171 = (v6883 + v6875)
  t172 = (v6904 + v6811)
  t173 = (v6885 * v6682)
  t174 = (v6937 - v6684)
  t175 = concat(extract<63:8>(v6657), ((v6951 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0))
  t177 = (v7000 ^ v6663)
  t178 = (v7002 + v6690)
  t179 = (v6939 * v6976)
  t180 = (v7009 - v7017)
  t181 = (v7029 + v7021)
  t182 = (v7050 ^ v6663)
  t183 = (v7059 ^ v6663)
  t184 = (v7061 + v6661)
  t185 = (v7068 - v7052)
  t186 = (v7084 + v7076)
  t187 = (v7094 + v7052)
  t188 = (v7086 * v6682)
  t189 = (v7096 + v7104)
  t190 = (v7017 + v6684)
  t191 = (v7124 ^ v6663)
  t192 = (v7126 + v6688)
  t193 = (v6684 - v7135)
  t194 = (v7151 + v7143)
  t195 = concat(extract<63:8>(v6657), (((v6951 == 1) ? 0x1 : 0x0) | (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0)))
  t196 = zext<?>(v7180)
  t197 = (v7153 * v7181)
  t198 = (v7183 + v7135)
  t199 = (v7461 * v6682)
  t200 = concat(0x0, (((~(v7606) & ~(v7610)) == 1) ? 0x1 : 0x0))
  t201 = (v7616 ^ v7614)
  t202 = (v7618 * v7614)
  t203 = (v7629 >> 0x3c)
  t204 = (v7638 >> 0x20)
  t205 = (v7640 >> (zext<64>(extract<7:0>(v7631)) & 0x3f))
  t206 = (v7656 ^ v7654)
  t207 = (v7658 * v7654)
  t208 = (v7669 >> 0x3c)
  t209 = (v7678 >> 0x20)
  t210 = (v7680 >> (zext<64>(extract<7:0>(v7671)) & 0x3f))
  t211 = (v7647 ^ v7625)
  t212 = (v7694 * v7614)
  t213 = (v7687 ^ v7665)
  t214 = (v7705 * v7654)
  t215 = (v7701 ^ v7712)
  t216 = (v7723 ^ v7716)
  t217 = (v7734 ^ v7732)
  t218 = (v7736 * v7732)
  t219 = (v7747 >> 0x3c)
  t220 = (v7756 >> 0x20)
  t221 = (v7758 >> (zext<64>(extract<7:0>(v7749)) & 0x3f))
  t222 = (v7765 ^ v7743)
  t223 = (v7772 * v7732)
  t224 = (v7779 ^ v7712)
  t225 = (v7790 ^ v7783)
  t226 = zext<?>(v7799)
  t227 = zext<?>(v7802)
  t228 = (v7823 * v7803)
  t229 = (v7792 | v7725)
  t230 = concat(extract<63:8>(v7803), ((v7840 == 1) ? 0x1 : 0x0))
  t231 = (v7846 ^ v7844)
  t232 = (v7848 * v7844)
  t233 = (v7859 >> 0x3c)
  t234 = (v7868 >> 0x20)
  t235 = (v7870 >> (zext<64>(extract<7:0>(v7861)) & 0x3f))
  t236 = (v7877 ^ v7855)
  t237 = (v7897 * v7844)
  t238 = concat(0x0, ((((~(v7606) & ~(v7610)) == 1) ? 0x1 : 0x0) & ((v7840 == 1) ? 0x1 : 0x0)))
  t239 = (v7904 ^ v7712)
  t240 = concat(0x0, ((v7930 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7941)
  t242 = zext<?>(v7944)
  t243 = (v6655 ^ v7965)
  t244 = (v7967 * v7965)
  t245 = (v7978 >> 0x3c)
  t246 = (v7987 >> 0x20)
  t247 = (v7989 >> (zext<64>(extract<7:0>(v7980)) & 0x3f))
  t248 = (v7996 ^ v7974)
  t249 = (v8003 * v7965)
  t250 = (v8010 ^ v7712)
  t251 = (v8040 - v8032)
  t252 = (v8050 + v8042)
  t253 = (v8062 ^ v8060)
  t254 = (v8064 * v8060)
  t255 = (v8075 >> 0x3c)
  t256 = (v8084 >> 0x20)
  t257 = (v8086 >> (zext<64>(extract<7:0>(v8077)) & 0x3f))
  t258 = (v8052 * v7952)
  t259 = (v8100 + v8032)
  t260 = (v8093 ^ v8071)
  t261 = (v8112 * v8060)
  t262 = (v8125 ^ v8123)
  t263 = (v8127 * v8123)
  t264 = (v8138 >> 0x3c)
  t265 = (v8147 >> 0x20)
  t266 = (v8149 >> (zext<64>(extract<7:0>(v8140)) & 0x3f))
  t267 = (v8156 ^ v8134)
  t268 = (v8163 * v8123)
  t269 = (v8119 ^ v8170)
  t270 = (v8183 ^ v8181)
  t271 = (v8185 * v8181)
  t272 = (v8196 >> 0x3c)
  t273 = (v8205 >> 0x20)
  t274 = (v8207 >> (zext<64>(extract<7:0>(v8198)) & 0x3f))
  t275 = (v8221 ^ v8174)
  t276 = (v8214 ^ v8192)
  t277 = (v8230 * v8181)
  t278 = (v8237 ^ v8170)
  t279 = (v8248 ^ v8241)
  t280 = zext<?>(v8259)
  t281 = concat(extract<63:8>(v8260), (extract<7:0>(v8257) & (((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0)))
  t282 = (v8271 - v8104)
  t283 = zext<?>(v8282)
  t284 = (v8273 * v8283)
  t285 = (v8250 | v8223)
  t286 = concat(extract<63:8>(v8300), ((v8305 == 1) ? 0x1 : 0x0))
  t287 = concat(extract<63:8>(v8300), (((v8305 == 1) ? 0x1 : 0x0) & (((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0)))
  t288 = (v8318 ^ v8316)
  t289 = (v8331 * v8316)
  t290 = (v8342 >> 0x3c)
  t291 = (v8351 >> 0x20)
  t292 = (v8353 >> (zext<64>(extract<7:0>(v8344)) & 0x3f))
  t293 = (v8360 ^ v8338)
  t294 = (v8367 * v8316)
  t295 = (v8374 ^ v8170)
  t296 = concat(0x0, ((v8393 == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v8400)
  t298 = zext<?>(v8403)
  t299 = (v8426 ^ v8424)
  t300 = (v8428 * v8424)
  t301 = (v8439 >> 0x3c)
  t302 = (v8448 >> 0x20)
  t303 = (v8450 >> (zext<64>(extract<7:0>(v8441)) & 0x3f))
  t304 = (v8457 ^ v8435)
  t305 = (v8464 * v8424)
  t306 = (v8471 ^ v8170)
  t307 = (v8482 - v8104)
  t308 = (v8484 - v8296)
  t309 = (v8500 + v8492)
  t310 = (v8514 ^ v8510)
  t311 = (v8516 * v8510)
  t312 = (v8527 >> 0x3c)
  t313 = (v8536 >> 0x20)
  t314 = (v8538 >> (zext<64>(extract<7:0>(v8529)) & 0x3f))
  t315 = (v8554 ^ v8552)
  t316 = (v8556 * v8552)
  t317 = (v8567 >> 0x3c)
  t318 = (v8576 >> 0x20)
  t319 = (v8578 >> (zext<64>(extract<7:0>(v8569)) & 0x3f))
  t320 = (v8545 ^ v8523)
  t321 = (v8592 * v8510)
  t322 = (v8585 ^ v8563)
  t323 = (v8603 * v8552)
  t324 = (v8610 ^ v8599)
  t325 = (v8621 ^ v8614)
  t326 = (v8632 ^ v8630)
  t327 = (v8634 * v8630)
  t328 = (v8645 >> 0x3c)
  t329 = (v8654 >> 0x20)
  t330 = (v8656 >> (zext<64>(extract<7:0>(v8647)) & 0x3f))
  t331 = (v8663 ^ v8641)
  t332 = (v8670 * v8630)
  t333 = (v8677 ^ v8599)
  t334 = (v8688 ^ v8681)
  t335 = (v8502 * v8411)
  t336 = zext<?>(v8701)
  t337 = concat(extract<63:8>(v8702), (extract<7:0>(v8257) & (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0)))
  t338 = (v8697 + v8296)
  t339 = (v8713 + v8104)
  t340 = (v8723 - v8715)
  t341 = zext<?>(v8734)
  t342 = (v8725 * v8735)
  t343 = (v8690 | v8623)
  t344 = concat(extract<63:8>(v8735), ((v8757 == 1) ? 0x1 : 0x0))
  t345 = concat(extract<63:8>(v8735), (((v8757 == 1) ? 0x1 : 0x0) & (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0)))
  t346 = (v8770 ^ v8768)
  t347 = (v8772 * v8768)
  t348 = (v8783 >> 0x3c)
  t349 = (v8792 >> 0x20)
  t350 = (v8794 >> (zext<64>(extract<7:0>(v8785)) & 0x3f))
  t351 = (v8801 ^ v8779)
  t352 = (v8808 * v8768)
  t353 = (v8815 ^ v8599)
  t354 = concat(0x0, ((v8841 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v8846)
  t356 = zext<?>(v8849)
  t357 = (v8512 ^ v8857)
  t358 = (v8859 * v8857)
  t359 = (v8870 >> 0x3c)
  t360 = (v8879 >> 0x20)
  t361 = (v8881 >> (zext<64>(extract<7:0>(v8872)) & 0x3f))
  t362 = (v8888 ^ v8866)
  t363 = (v8895 * v8857)
  t364 = (v8902 ^ v8599)
  t365 = (v8906 - v8104)
  t366 = (v8913 - v8296)
  t367 = (v8921 - v8697)
  t368 = (v8929 - v8748)
  t369 = (v8945 + v8937)
  t370 = (v8715 + v8955)
  t371 = (v8957 + v8748)
  t372 = (v8973 + v8965)
  t373 = (v8947 * v8850)
  t374 = (v8975 + v8983)
  t375 = (v8995 ^ v8997)
  t376 = (v8999 - v9006)
  t377 = (v9016 + v9008)
  t378 = (v8850 | v8735)
  t379 = (v9018 * v9026)
  t380 = (v9033 + v9006)
  t381 = (v9081 | v7945)
  t382 = (v9090 * v9083)
  t383 = (v9098 * v9083)
  t384 = (v9083 | v9110)
  t385 = (v9112 | v9119)
  t386 = (v9121 * v9073)
  t387 = (v9134 - v9128)
  t388 = (v9142 * v9026)
  t389 = (v9150 + v9128)
  t390 = (v9181 ^ v8997)
  t391 = (v9194 + v9183)
  t392 = (v9210 + v9202)
  t393 = (v9212 * v9026)
  t394 = (v9243 ^ v8997)
  t395 = (v9252 - v9245)
  t396 = (v9262 + v9254)
  t397 = (v9272 + v9245)
  t398 = (v9282 | v9119)
  t399 = (v9264 * v9284)
  t400 = (v9274 + v9291)
  t401 = (v9316 + v8014)
  t402 = (v8955 + v9326)
  t403 = (v9318 * v7945)
  t404 = (v9340 ^ v8997)
  t405 = (v9342 - v9328)
  t406 = (v9349 - v9336)
  t407 = (v9365 + v9357)
  t408 = (v9375 + v9328)
  t409 = (v9367 * v9295)
  t410 = (v9336 + v9377)
  t411 = (v9389 + v9385)
  t412 = (v9416 + v8475)
  t413 = (v9418 * v9119)
  t414 = (v9426 + v9377)
  t415 = (v9430 + 0xdfd0)
  t416 = (v9457 + v9106)
  t417 = (v9459 * v9295)
  t418 = (v9106 - v9467)
  t419 = (v9479 + v9471)
  t420 = (v9481 * v9026)
  t421 = (v9092 + v9326)
  t422 = (v9493 + v9467)
  t423 = (v9501 + v9489)
  t424 = (v9517 + v9509)
  t425 = (v9519 + v8987)
  t426 = (v6621 + 0xa0)
  t427 = (v9535 + 0x8)
  t428 = (v9547 - 0x8)
  t429 = (v9549 + 0x8)
  t430 = (0x1c0 + v9624)
  t431 = (v9625 + 0x8)
  t432 = extract<63:56>(v2048)
  t433 = extract<55:48>(v2048)
  t434 = extract<47:40>(v2048)
  t435 = extract<39:32>(v2048)
  t436 = extract<31:24>(v2048)
  t437 = extract<23:16>(v2048)
  t438 = extract<15:8>(v2048)
  t439 = extract<63:56>(v2050)
  t440 = extract<55:48>(v2050)
  t441 = extract<47:40>(v2050)
  t442 = extract<39:32>(v2050)
  t443 = extract<31:24>(v2050)
  t444 = extract<23:16>(v2050)
  t445 = extract<15:8>(v2050)
  t446 = extract<63:56>(v2054)
  t447 = extract<55:48>(v2054)
  t448 = extract<47:40>(v2054)
  t449 = extract<39:32>(v2054)
  t450 = extract<31:24>(v2054)
  t451 = extract<23:16>(v2054)
  t452 = extract<15:8>(v2054)
  t453 = extract<63:56>(v2058)
  t454 = extract<55:48>(v2058)
  t455 = extract<47:40>(v2058)
  t456 = extract<39:32>(v2058)
  t457 = extract<31:24>(v2058)
  t458 = extract<23:16>(v2058)
  t459 = extract<15:8>(v2058)
  t460 = extract<63:56>(v2056)
  t461 = extract<55:48>(v2056)
  t462 = extract<47:40>(v2056)
  t463 = extract<39:32>(v2056)
  t464 = extract<31:24>(v2056)
  t465 = extract<23:16>(v2056)
  t466 = extract<15:8>(v2056)
  t467 = extract<63:56>(v2051)
  t468 = extract<55:48>(v2051)
  t469 = extract<47:40>(v2051)
  t470 = extract<39:32>(v2051)
  t471 = extract<31:24>(v2051)
  t472 = extract<23:16>(v2051)
  t473 = extract<15:8>(v2051)
  t474 = extract<63:56>(v2053)
  t475 = extract<55:48>(v2053)
  t476 = extract<47:40>(v2053)
  t477 = extract<39:32>(v2053)
  t478 = extract<31:24>(v2053)
  t479 = extract<23:16>(v2053)
  t480 = extract<15:8>(v2053)
  t481 = extract<63:56>(v2055)
  t482 = extract<55:48>(v2055)
  t483 = extract<47:40>(v2055)
  t484 = extract<39:32>(v2055)
  t485 = extract<31:24>(v2055)
  t486 = extract<23:16>(v2055)
  t487 = extract<15:8>(v2055)
  t488 = extract<63:56>(v2057)
  t489 = extract<55:48>(v2057)
  t490 = extract<47:40>(v2057)
  t491 = extract<39:32>(v2057)
  t492 = extract<31:24>(v2057)
  t493 = extract<23:16>(v2057)
  t494 = extract<15:8>(v2057)
  t495 = extract<63:56>(v2403)
  t496 = extract<55:48>(v2403)
  t497 = extract<47:40>(v2403)
  t498 = extract<39:32>(v2403)
  t499 = extract<31:24>(v2403)
  t500 = extract<23:16>(v2403)
  t501 = extract<15:8>(v2403)
  t502 = extract<63:56>(v2059)
  t503 = extract<55:48>(v2059)
  t504 = extract<47:40>(v2059)
  t505 = extract<39:32>(v2059)
  t506 = extract<31:24>(v2059)
  t507 = extract<23:16>(v2059)
  t508 = extract<15:8>(v2059)
  t509 = extract<63:56>(v2049)
  t510 = extract<55:48>(v2049)
  t511 = extract<47:40>(v2049)
  t512 = extract<39:32>(v2049)
  t513 = extract<31:24>(v2049)
  t514 = extract<23:16>(v2049)
  t515 = extract<15:8>(v2049)
  t516 = extract<63:56>(v2818)
  t517 = extract<55:48>(v2818)
  t518 = extract<47:40>(v2818)
  t519 = extract<39:32>(v2818)
  t520 = extract<31:24>(v2818)
  t521 = extract<23:16>(v2818)
  t522 = extract<15:8>(v2818)
  t523 = extract<63:56>(v2918)
  t524 = extract<55:48>(v2918)
  t525 = extract<47:40>(v2918)
  t526 = extract<39:32>(v2918)
  t527 = extract<31:24>(v2918)
  t528 = extract<23:16>(v2918)
  t529 = extract<15:8>(v2918)
  t530 = extract<63:56>(v2833)
  t531 = extract<55:48>(v2833)
  t532 = extract<47:40>(v2833)
  t533 = extract<39:32>(v2833)
  t534 = extract<31:24>(v2833)
  t535 = extract<23:16>(v2833)
  t536 = extract<15:8>(v2833)
  t537 = extract<63:56>(v3207)
  t538 = extract<55:48>(v3207)
  t539 = extract<47:40>(v3207)
  t540 = extract<39:32>(v3207)
  t541 = extract<31:24>(v3207)
  t542 = extract<23:16>(v3207)
  t543 = extract<15:8>(v3207)
  t544 = (v4087 - v4094)
  t545 = (0x1 & ((v4012 == 1) ? 0x1 : 0x0))
  t546 = zext<?>(v4112)
  t547 = (extract<31:0>(v4110) & v4113)
  t548 = extract<63:56>(v4117)
  t549 = extract<55:48>(v4117)
  t550 = extract<47:40>(v4117)
  t551 = extract<39:32>(v4117)
  t552 = extract<31:24>(v4116)
  t553 = extract<23:16>(v4116)
  t554 = extract<15:8>(v4116)
  t555 = extract<63:56>(v4186)
  t556 = extract<55:48>(v4186)
  t557 = extract<47:40>(v4186)
  t558 = extract<39:32>(v4186)
  t559 = extract<31:24>(v4186)
  t560 = extract<23:16>(v4186)
  t561 = extract<15:8>(v4186)
  t562 = (v4982 - v4989)
  t563 = extract<63:56>(v5147)
  t564 = extract<55:48>(v5147)
  t565 = extract<47:40>(v5147)
  t566 = extract<39:32>(v5147)
  t567 = extract<31:24>(v5147)
  t568 = extract<23:16>(v5147)
  t569 = extract<15:8>(v5147)
  t570 = extract<63:56>(v5197)
  t571 = extract<55:48>(v5197)
  t572 = extract<47:40>(v5197)
  t573 = extract<39:32>(v5197)
  t574 = extract<31:24>(v5197)
  t575 = extract<23:16>(v5197)
  t576 = extract<15:8>(v5197)
  t577 = extract<63:56>(v5322)
  t578 = extract<55:48>(v5322)
  t579 = extract<47:40>(v5322)
  t580 = extract<39:32>(v5322)
  t581 = extract<31:24>(v5322)
  t582 = extract<23:16>(v5322)
  t583 = extract<15:8>(v5322)
  t584 = extract<63:56>(v5557)
  t585 = extract<55:48>(v5557)
  t586 = extract<47:40>(v5557)
  t587 = extract<39:32>(v5557)
  t588 = extract<31:24>(v5557)
  t589 = extract<23:16>(v5557)
  t590 = extract<15:8>(v5557)
  t591 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t592 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t593 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t594 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t595 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5393, v5394, v5395, v5396, v5397, v5398, v5399, v5400)
  t596 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t597 = concat(v5331, v5332, v5333, v5334, v5335, v5336, v5337, v5338, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t598 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t599 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t600 = concat(v5219, v5220, v5221, v5222, v5223, v5224, v5225, v5226, v5208, v5209, v5210, v5211, v5212, v5213, v5214, v5215)
  t601 = extract<63:56>(v6547)
  t602 = extract<55:48>(v6547)
  t603 = extract<47:40>(v6547)
  t604 = extract<39:32>(v6547)
  t605 = extract<31:24>(v6547)
  t606 = extract<23:16>(v6547)
  t607 = extract<15:8>(v6547)
  t608 = extract<63:56>(v6568)
  t609 = extract<55:48>(v6568)
  t610 = extract<47:40>(v6568)
  t611 = extract<39:32>(v6568)
  t612 = extract<31:24>(v6568)
  t613 = extract<23:16>(v6568)
  t614 = extract<15:8>(v6568)
  t615 = extract<63:56>(v5703)
  t616 = extract<55:48>(v5703)
  t617 = extract<47:40>(v5703)
  t618 = extract<39:32>(v5703)
  t619 = extract<31:24>(v5703)
  t620 = extract<23:16>(v5703)
  t621 = extract<15:8>(v5703)
  t622 = extract<63:56>(v6629)
  t623 = extract<55:48>(v6629)
  t624 = extract<47:40>(v6629)
  t625 = extract<39:32>(v6629)
  t626 = extract<31:24>(v6629)
  t627 = extract<23:16>(v6629)
  t628 = extract<15:8>(v6629)
  t629 = extract<63:56>(v6642)
  t630 = extract<55:48>(v6642)
  t631 = extract<47:40>(v6642)
  t632 = extract<39:32>(v6642)
  t633 = extract<31:24>(v6642)
  t634 = extract<23:16>(v6642)
  t635 = extract<15:8>(v6642)
  t636 = (v6663 - v6665)
  t637 = extract<63:56>(v6742)
  t638 = extract<55:48>(v6742)
  t639 = extract<47:40>(v6742)
  t640 = extract<39:32>(v6742)
  t641 = extract<31:24>(v6742)
  t642 = extract<23:16>(v6742)
  t643 = extract<15:8>(v6742)
  t644 = extract<63:56>(v6657)
  t645 = extract<55:48>(v6657)
  t646 = extract<47:40>(v6657)
  t647 = extract<39:32>(v6657)
  t648 = extract<31:24>(v6657)
  t649 = extract<23:16>(v6657)
  t650 = extract<15:8>(v6657)
  t651 = extract<63:56>(v6801)
  t652 = extract<55:48>(v6801)
  t653 = extract<47:40>(v6801)
  t654 = extract<39:32>(v6801)
  t655 = extract<31:24>(v6801)
  t656 = extract<23:16>(v6801)
  t657 = extract<15:8>(v6801)
  t658 = extract<63:56>(v6912)
  t659 = extract<55:48>(v6912)
  t660 = extract<47:40>(v6912)
  t661 = extract<39:32>(v6912)
  t662 = extract<31:24>(v6912)
  t663 = extract<23:16>(v6912)
  t664 = extract<15:8>(v6912)
  t665 = (v6663 - v6947)
  t666 = (v6663 - v6959)
  t667 = extract<63:56>(v6920)
  t668 = extract<55:48>(v6920)
  t669 = extract<47:40>(v6920)
  t670 = extract<39:32>(v6920)
  t671 = extract<31:24>(v6920)
  t672 = extract<23:16>(v6920)
  t673 = extract<15:8>(v6920)
  t674 = extract<63:56>(v7031)
  t675 = extract<55:48>(v7031)
  t676 = extract<47:40>(v7031)
  t677 = extract<39:32>(v7031)
  t678 = extract<31:24>(v7031)
  t679 = extract<23:16>(v7031)
  t680 = extract<15:8>(v7031)
  t681 = (((v6951 == 1) ? 0x1 : 0x0) | (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0))
  t682 = zext<?>(v7179)
  t683 = extract<63:56>(v6524)
  t684 = extract<55:48>(v6524)
  t685 = extract<47:40>(v6524)
  t686 = extract<39:32>(v6524)
  t687 = extract<31:24>(v6524)
  t688 = extract<23:16>(v6524)
  t689 = extract<15:8>(v6524)
  t690 = extract<63:56>(v7463)
  t691 = extract<55:48>(v7463)
  t692 = extract<47:40>(v7463)
  t693 = extract<39:32>(v7463)
  t694 = extract<31:24>(v7463)
  t695 = extract<23:16>(v7463)
  t696 = extract<15:8>(v7463)
  t697 = extract<63:56>(v7133)
  t698 = extract<55:48>(v7133)
  t699 = extract<47:40>(v7133)
  t700 = extract<39:32>(v7133)
  t701 = extract<31:24>(v7133)
  t702 = extract<23:16>(v7133)
  t703 = extract<15:8>(v7133)
  t704 = (v7133 - v7582)
  t705 = extract<31:0>(v7591)
  t706 = (v7799 & extract<31:0>(v7612))
  t707 = extract<63:56>(v7803)
  t708 = extract<55:48>(v7803)
  t709 = extract<47:40>(v7803)
  t710 = extract<39:32>(v7803)
  t711 = extract<31:24>(v7802)
  t712 = extract<23:16>(v7802)
  t713 = extract<15:8>(v7802)
  t714 = extract<63:56>(v7108)
  t715 = extract<55:48>(v7108)
  t716 = extract<47:40>(v7108)
  t717 = extract<39:32>(v7108)
  t718 = extract<31:24>(v7108)
  t719 = extract<23:16>(v7108)
  t720 = extract<15:8>(v7108)
  t721 = (v7915 - v7922)
  t722 = ((((~(v7606) & ~(v7610)) == 1) ? 0x1 : 0x0) & ((v7840 == 1) ? 0x1 : 0x0))
  t723 = zext<?>(v7940)
  t724 = (extract<31:0>(v7938) & v7941)
  t725 = extract<63:56>(v7945)
  t726 = extract<55:48>(v7945)
  t727 = extract<47:40>(v7945)
  t728 = extract<39:32>(v7945)
  t729 = extract<31:24>(v7944)
  t730 = extract<23:16>(v7944)
  t731 = extract<15:8>(v7944)
  t732 = extract<63:56>(v8014)
  t733 = extract<55:48>(v8014)
  t734 = extract<47:40>(v8014)
  t735 = extract<39:32>(v8014)
  t736 = extract<31:24>(v8014)
  t737 = extract<23:16>(v8014)
  t738 = extract<15:8>(v8014)
  t739 = extract<31:0>(v8257)
  t740 = (extract<7:0>(v8257) & (((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0))
  t741 = zext<?>(v8281)
  t742 = extract<63:56>(v8283)
  t743 = extract<55:48>(v8283)
  t744 = extract<47:40>(v8283)
  t745 = extract<39:32>(v8283)
  t746 = extract<31:24>(v8282)
  t747 = extract<23:16>(v8282)
  t748 = extract<15:8>(v8282)
  t749 = extract<63:56>(v7934)
  t750 = extract<55:48>(v7934)
  t751 = extract<47:40>(v7934)
  t752 = extract<39:32>(v7934)
  t753 = extract<31:24>(v7934)
  t754 = extract<23:16>(v7934)
  t755 = extract<15:8>(v7934)
  t756 = (v8378 - v8385)
  t757 = (((v8305 == 1) ? 0x1 : 0x0) & (((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0))
  t758 = zext<?>(v8399)
  t759 = (extract<31:0>(v8397) & v8400)
  t760 = extract<63:56>(v8404)
  t761 = extract<55:48>(v8404)
  t762 = extract<47:40>(v8404)
  t763 = extract<39:32>(v8404)
  t764 = extract<31:24>(v8403)
  t765 = extract<23:16>(v8403)
  t766 = extract<15:8>(v8403)
  t767 = (extract<7:0>(v8257) & (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0))
  t768 = zext<?>(v8733)
  t769 = extract<63:56>(v8735)
  t770 = extract<55:48>(v8735)
  t771 = extract<47:40>(v8735)
  t772 = extract<39:32>(v8735)
  t773 = extract<31:24>(v8734)
  t774 = extract<23:16>(v8734)
  t775 = extract<15:8>(v8734)
  t776 = (v8819 - v8826)
  t777 = (((v8757 == 1) ? 0x1 : 0x0) & (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0))
  t778 = zext<?>(v8845)
  t779 = (extract<31:0>(v8843) & v8846)
  t780 = extract<63:56>(v8987)
  t781 = extract<55:48>(v8987)
  t782 = extract<47:40>(v8987)
  t783 = extract<39:32>(v8987)
  t784 = extract<31:24>(v8987)
  t785 = extract<23:16>(v8987)
  t786 = extract<15:8>(v8987)
  t787 = extract<63:56>(v9037)
  t788 = extract<55:48>(v9037)
  t789 = extract<47:40>(v9037)
  t790 = extract<39:32>(v9037)
  t791 = extract<31:24>(v9037)
  t792 = extract<23:16>(v9037)
  t793 = extract<15:8>(v9037)
  t794 = extract<63:56>(v9162)
  t795 = extract<55:48>(v9162)
  t796 = extract<47:40>(v9162)
  t797 = extract<39:32>(v9162)
  t798 = extract<31:24>(v9162)
  t799 = extract<23:16>(v9162)
  t800 = extract<15:8>(v9162)
  t801 = extract<63:56>(v9224)
  t802 = extract<55:48>(v9224)
  t803 = extract<47:40>(v9224)
  t804 = extract<39:32>(v9224)
  t805 = extract<31:24>(v9224)
  t806 = extract<23:16>(v9224)
  t807 = extract<15:8>(v9224)
  t808 = extract<63:56>(v9297)
  t809 = extract<55:48>(v9297)
  t810 = extract<47:40>(v9297)
  t811 = extract<39:32>(v9297)
  t812 = extract<31:24>(v9297)
  t813 = extract<23:16>(v9297)
  t814 = extract<15:8>(v9297)
  t815 = extract<63:56>(v9397)
  t816 = extract<55:48>(v9397)
  t817 = extract<47:40>(v9397)
  t818 = extract<39:32>(v9397)
  t819 = extract<31:24>(v9397)
  t820 = extract<23:16>(v9397)
  t821 = extract<15:8>(v9397)
  t822 = extract<63:56>(v9438)
  t823 = extract<55:48>(v9438)
  t824 = extract<47:40>(v9438)
  t825 = extract<39:32>(v9438)
  t826 = extract<31:24>(v9438)
  t827 = extract<23:16>(v9438)
  t828 = extract<15:8>(v9438)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423a57c2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c648f4: mov rbp, rsp
    rbp = v2783;

    // 0x141c648fe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c64906: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c6490f: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x141c64914: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141c6491c: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141c64924: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141c6492c: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x141c6494f: mov rax, rdx
    rax = v2835;

    // 0x141c64952: mov r11, rdx
    r11 = v2835;

    // 0x141c64975: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c64988: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141c64994: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141c649f5: mov rdi, r8
    rdi = v2837;

    // 0x141c64a1c: mov rdx, r14
    rdx = v3088;

    // 0x141c64a2a: mov r14, rbx
    r14 = v2833;

    // 0x141c64a2d: sub r14, rcx
    r14 = t1;

    // 0x141c64a3d: setb bl
    rbx = t2;

    // 0x141c64a6c: imul r14, r13
    r14 = v3115;

    // 0x141c64a70: sub rsi, r14
    rsi = t3;

    // 0x141c64a7d: add rax, rsi
    rax = t4;

    // 0x141c64ac2: add r13, rdi
    r13 = v3280;

    // 0x141c64ac5: add r14, rcx
    r14 = t5;

    // 0x141c64ad5: mov r8, r9
    r8 = v2839;

    // 0x141c64aeb: or bl, r10b
    rbx = t2;

    // 0x141c64af9: add r9, rax
    r9 = v3311;

    // 0x141c64b06: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2931;

    // 0x141c64b0a: mov rax, rdx
    rax = v3371;

    // 0x141c64b14: mov rcx, rax
    rcx = v3382;

    // 0x141c64b1b: mov rsi, rax
    rsi = v3382;

    // 0x141c64b22: shr rsi, cl
    rsi = v3397;

    // 0x141c64b32: mov rbx, rdx
    rbx = v3371;

    // 0x141c64b3c: mov rcx, rbx
    rcx = v3429;

    // 0x141c64b43: mov rax, rbx
    rax = v3429;

    // 0x141c64b65: mov rbx, rdx
    rbx = v3371;

    // 0x141c64b6f: mov rcx, rbx
    rcx = v3491;

    // 0x141c64b7a: mov r12, rbx
    r12 = v3491;

    // 0x141c64bb2: mov rbx, rdx
    rbx = v3371;

    // 0x141c64bbc: mov rcx, rbx
    rcx = v3579;

    // 0x141c64bc3: mov r12, rbx
    r12 = v3579;

    // 0x141c64be4: mov r11, qword ptr [rbp - 8]
    r11 = v3207;

    // 0x141c64c02: mov r11, rdx
    r11 = v3371;

    // 0x141c64c0c: mov rcx, r11
    rcx = v3679;

    // 0x141c64c13: mov r12, r11
    r12 = v3679;

    // 0x141c64c4c: mov r10, r8
    r10 = v3309;

    // 0x141c64c63: mov r12, r15
    r12 = v2831;

    // 0x141c64c66: xor r12, r11
    r12 = t6;

    // 0x141c64c69: imul r12, r11
    r12 = t7;

    // 0x141c64c6d: mov rcx, r12
    rcx = v3799;

    // 0x141c64c70: shr rcx, 0x3c
    rcx = t8;

    // 0x141c64c74: mov rax, r12
    rax = v3799;

    // 0x141c64c77: shr rax, 0x20
    rax = t9;

    // 0x141c64c7b: shr rax, cl
    rax = t10;

    // 0x141c64c88: mov rdi, r15
    rdi = v2831;

    // 0x141c64c8b: xor rdi, r8
    rdi = t11;

    // 0x141c64c8e: imul rdi, r8
    rdi = t12;

    // 0x141c64c92: mov rcx, rdi
    rcx = v3839;

    // 0x141c64c95: shr rcx, 0x3c
    rcx = t13;

    // 0x141c64c99: mov rdx, rdi
    rdx = v3839;

    // 0x141c64c9c: shr rdx, 0x20
    rdx = t14;

    // 0x141c64ca0: shr rdx, cl
    rdx = t15;

    // 0x141c64ca3: xor rax, r12
    rax = t16;

    // 0x141c64ca6: imul rax, r11
    rax = t17;

    // 0x141c64caa: xor rdx, rdi
    rdx = t18;

    // 0x141c64cad: imul rdx, r8
    rdx = t19;

    // 0x141c64cb1: xor rax, rdx
    rax = t20;

    // 0x141c64cbe: xor r11, rax
    r11 = t21;

    // 0x141c64ccb: mov rdi, r15
    rdi = v2831;

    // 0x141c64cce: xor rdi, rax
    rdi = t22;

    // 0x141c64cd1: imul rdi, rax
    rdi = t23;

    // 0x141c64cd5: mov rcx, rdi
    rcx = v3917;

    // 0x141c64cd8: shr rcx, 0x3c
    rcx = t24;

    // 0x141c64cdc: mov r8, rdi
    r8 = v3917;

    // 0x141c64cdf: shr r8, 0x20
    r8 = t25;

    // 0x141c64ce3: shr r8, cl
    r8 = t26;

    // 0x141c64ce6: xor r8, rdi
    r8 = t27;

    // 0x141c64ce9: imul r8, rax
    r8 = t28;

    // 0x141c64ced: xor r8, rdx
    r8 = t29;

    // 0x141c64cfa: xor rcx, r8
    rcx = t30;

    // 0x141c64d10: sub rax, rsi
    rax = v3993;

    // 0x141c64d13: imul rax, rdi
    rax = v3995;

    // 0x141c64d17: or rcx, r11
    rcx = t31;

    // 0x141c64d1a: sete dil
    rdi = t32;

    // 0x141c64d28: mov r11, r15
    r11 = v2831;

    // 0x141c64d2b: xor r11, r8
    r11 = t33;

    // 0x141c64d2e: imul r11, r8
    r11 = t34;

    // 0x141c64d32: mov rcx, r11
    rcx = v4027;

    // 0x141c64d35: shr rcx, 0x3c
    rcx = t35;

    // 0x141c64d39: mov r12, r11
    r12 = v4027;

    // 0x141c64d3c: shr r12, 0x20
    r12 = t36;

    // 0x141c64d40: shr r12, cl
    r12 = t37;

    // 0x141c64d43: mov rcx, qword ptr [rbp - 8]
    rcx = v3637;

    // 0x141c64d4b: xor r12, r11
    r12 = t38;

    // 0x141c64d4e: imul r12, r8
    r12 = t39;

    // 0x141c64d52: and bl, dil
    rbx = t40;

    // 0x141c64d55: xor r12, rdx
    r12 = t41;

    // 0x141c64d78: sete dil
    rdi = t42;

    // 0x141c64d7c: movzx ecx, bl
    rcx = t43;

    // 0x141c64d7f: and edi, ecx
    rdi = t44;

    // 0x141c64d81: mov r8, rdi
    r8 = v4117;

    // 0x141c64d92: xor r15, rdi
    r15 = t45;

    // 0x141c64d95: imul r15, rdi
    r15 = t46;

    // 0x141c64d99: mov rcx, r15
    rcx = v4146;

    // 0x141c64d9c: shr rcx, 0x3c
    rcx = t47;

    // 0x141c64da0: mov r10, r15
    r10 = v4146;

    // 0x141c64da3: shr r10, 0x20
    r10 = t48;

    // 0x141c64da7: shr r10, cl
    r10 = t49;

    // 0x141c64daa: xor r10, r15
    r10 = t50;

    // 0x141c64dad: imul r10, rdi
    r10 = t51;

    // 0x141c64db1: xor r10, rdx
    r10 = t52;

    // 0x141c64db8: add rax, rsi
    rax = v4003;

    // 0x141c64dbb: mov rcx, r10
    rcx = v4186;

    // 0x141c64dbe: sub rcx, rax
    rcx = t53;

    // 0x141c64dcb: add r12, rcx
    r12 = t54;

    // 0x141c64dd8: mov rdi, r9
    rdi = v4106;

    // 0x141c64ddb: xor rdi, rsi
    rdi = v4232;

    // 0x141c64de2: mov rcx, rdi
    rcx = v4243;

    // 0x141c64de9: mov rdx, rdi
    rdx = v4243;

    // 0x141c64df3: imul r12, r8
    r12 = t55;

    // 0x141c64df7: add r12, rax
    r12 = t56;

    // 0x141c64e0b: mov rdi, r9
    rdi = v4106;

    // 0x141c64e0e: xor rdi, rsi
    rdi = v4295;

    // 0x141c64e15: mov rcx, rdi
    rcx = v4306;

    // 0x141c64e1c: mov rax, rdi
    rax = v4306;

    // 0x141c64e3a: mov rdi, r9
    rdi = v4106;

    // 0x141c64e3d: xor rdi, rsi
    rdi = v4353;

    // 0x141c64e44: mov rcx, rdi
    rcx = v4364;

    // 0x141c64e4b: mov r8, rdi
    r8 = v4364;

    // 0x141c64e79: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3309;

    // 0x141c64e7f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3152;

    // 0x141c64e90: sub r13, r12
    r13 = t57;

    // 0x141c64e9b: imul r13, rsi
    r13 = v4444;

    // 0x141c64eb2: mov rdi, r9
    rdi = v4106;

    // 0x141c64eb9: xor rdi, rsi
    rdi = v4485;

    // 0x141c64ec0: mov rcx, rdi
    rcx = v4507;

    // 0x141c64ec7: mov r8, rdi
    r8 = v4507;

    // 0x141c64ef6: mov r8, rsi
    r8 = v4570;

    // 0x141c64f07: mov rsi, r9
    rsi = v4106;

    // 0x141c64f0a: xor rsi, rdx
    rsi = v4590;

    // 0x141c64f11: mov rcx, rsi
    rcx = v4601;

    // 0x141c64f18: mov r10, rsi
    r10 = v4601;

    // 0x141c64f2c: mov rax, r10
    rax = v4641;

    // 0x141c64f2f: sub rax, r12
    rax = t58;

    // 0x141c64f32: sub rax, r13
    rax = t59;

    // 0x141c64f3f: add r9, rax
    r9 = t60;

    // 0x141c64f4c: mov r11, qword ptr [rbp - 0x60]
    r11 = v2918;

    // 0x141c64f50: mov rsi, r11
    rsi = v4678;

    // 0x141c64f53: xor rsi, rax
    rsi = t61;

    // 0x141c64f56: imul rsi, rax
    rsi = t62;

    // 0x141c64f5a: mov rcx, rsi
    rcx = v4689;

    // 0x141c64f5d: shr rcx, 0x3c
    rcx = t63;

    // 0x141c64f61: mov rdi, rsi
    rdi = v4689;

    // 0x141c64f64: shr rdi, 0x20
    rdi = t64;

    // 0x141c64f68: shr rdi, cl
    rdi = t65;

    // 0x141c64f75: mov r14, r11
    r14 = v4678;

    // 0x141c64f78: xor r14, rdx
    r14 = t66;

    // 0x141c64f7b: imul r14, rdx
    r14 = t67;

    // 0x141c64f7f: mov rcx, r14
    rcx = v4729;

    // 0x141c64f82: shr rcx, 0x3c
    rcx = t68;

    // 0x141c64f86: mov r15, r14
    r15 = v4729;

    // 0x141c64f89: shr r15, 0x20
    r15 = t69;

    // 0x141c64f8d: shr r15, cl
    r15 = t70;

    // 0x141c64f90: xor rdi, rsi
    rdi = t71;

    // 0x141c64f93: imul rdi, rax
    rdi = t72;

    // 0x141c64f97: xor r15, r14
    r15 = t73;

    // 0x141c64f9a: imul r15, rdx
    r15 = t74;

    // 0x141c64f9e: xor r15, rdi
    r15 = t75;

    // 0x141c64fab: xor rdx, r15
    rdx = t76;

    // 0x141c64fb8: mov rsi, r11
    rsi = v4678;

    // 0x141c64fbb: xor rsi, rax
    rsi = t77;

    // 0x141c64fbe: imul rsi, rax
    rsi = t78;

    // 0x141c64fc2: mov rcx, rsi
    rcx = v4807;

    // 0x141c64fc5: shr rcx, 0x3c
    rcx = t79;

    // 0x141c64fc9: mov r14, rsi
    r14 = v4807;

    // 0x141c64fcc: shr r14, 0x20
    r14 = t80;

    // 0x141c64fd0: shr r14, cl
    r14 = t81;

    // 0x141c64fd3: xor r14, rsi
    r14 = t82;

    // 0x141c64fd6: imul r14, rax
    r14 = t83;

    // 0x141c64fda: xor r14, rdi
    r14 = t84;

    // 0x141c64fe7: xor rcx, r14
    rcx = t85;

    // 0x141c64ff1: mov rax, qword ptr [rbp - 0x48]
    rax = v2858;

    // 0x141c64ff8: lea rsi, [r9 + r13]
    rsi = v4465;

    // 0x141c64ffc: add rsi, r12
    rsi = t86;

    // 0x141c65009: sub r8, rsi
    r8 = t87;

    // 0x141c65018: or rcx, rdx
    rcx = t88;

    // 0x141c6501b: sete bl
    rbx = t89;

    // 0x141c6502a: mov rdx, r11
    rdx = v4678;

    // 0x141c6502d: xor rdx, r15
    rdx = t90;

    // 0x141c65030: imul rdx, r15
    rdx = t91;

    // 0x141c65034: mov rcx, rdx
    rcx = v4942;

    // 0x141c65037: shr rcx, 0x3c
    rcx = t92;

    // 0x141c6503b: mov rax, rdx
    rax = v4942;

    // 0x141c6503e: shr rax, 0x20
    rax = t93;

    // 0x141c65042: shr rax, cl
    rax = t94;

    // 0x141c65045: xor rax, rdx
    rax = t95;

    // 0x141c65048: imul rax, r15
    rax = t96;

    // 0x141c6504c: xor rax, rdi
    rax = t97;

    // 0x141c6505f: sete r15b
    r15 = t98;

    // 0x141c65073: xor r11, rax
    r11 = t99;

    // 0x141c65076: imul r11, rax
    r11 = t100;

    // 0x141c6507a: mov rcx, r11
    rcx = v5026;

    // 0x141c6507d: shr rcx, 0x3c
    rcx = t101;

    // 0x141c65081: mov rdx, r11
    rdx = v5026;

    // 0x141c65084: shr rdx, 0x20
    rdx = t102;

    // 0x141c65088: shr rdx, cl
    rdx = t103;

    // 0x141c6508b: xor rdx, r11
    rdx = t104;

    // 0x141c6508e: imul rdx, rax
    rdx = t105;

    // 0x141c65092: xor rdx, rdi
    rdx = t106;

    // 0x141c65095: sub rdx, r12
    rdx = t107;

    // 0x141c65098: sub rdx, r13
    rdx = t108;

    // 0x141c6509b: sub rdx, r9
    rdx = v5081;

    // 0x141c6509e: sub rdx, r8
    rdx = v5089;

    // 0x141c650ab: add rax, rdx
    rax = t109;

    // 0x141c650ae: mov r9, qword ptr [rbp - 0x78]
    r9 = v2805;

    // 0x141c650b2: add rsi, r9
    rsi = t110;

    // 0x141c650b5: add rsi, r8
    rsi = v5117;

    // 0x141c650c2: add r14, rsi
    r14 = t111;

    // 0x141c650c9: add r14, rax
    r14 = v5135;

    // 0x141c650d6: mov r11, qword ptr [rbp - 0x18]
    r11 = v3309;

    // 0x141c650dd: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2818;

    // 0x141c650e1: sub rax, rsi
    rax = t112;

    // 0x141c650ee: add rdx, rax
    rdx = t113;

    // 0x141c650f1: or r15, qword ptr [rbp - 0x28]
    r15 = v4898;

    // 0x141c650f9: add rdx, rsi
    rdx = v5166;

    // 0x141c650fc: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x141c65109: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2833;

    // 0x141c6510d: mov r8, qword ptr [rbp - 0x20]
    r8 = v2931;

    // 0x141c65111: sub rsi, r8
    rsi = t114;

    // 0x141c65114: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3975;

    // 0x141c65118: or rdx, qword ptr [rbp - 8]
    rdx = t115;

    // 0x141c65126: imul rax, rdx
    rax = t116;

    // 0x141c6513b: imul rbx, rdx
    rbx = t117;

    // 0x141c6513f: mov r13, qword ptr [rbp - 0x38]
    r13 = v4452;

    // 0x141c65143: or rdx, r13
    rdx = t118;

    // 0x141c65146: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4570;

    // 0x141c6514a: or rdx, rcx
    rdx = v5272;

    // 0x141c6514d: imul rdx, rsi
    rdx = t119;

    // 0x141c65151: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3088;

    // 0x141c6515b: sub rdi, rdx
    rdi = t120;

    // 0x141c65162: add rdi, rdx
    rdi = v5288;

    // 0x141c65165: add rdi, r8
    rdi = t121;

    // 0x141c6517d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2864;

    // 0x141c65181: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2901;

    // 0x141c65188: sub rsi, rdi
    rsi = v5350;

    // 0x141c6519f: add rdx, rdi
    rdx = v5352;

    // 0x141c651b7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4106;

    // 0x141c651d8: mov rdx, r13
    rdx = v5270;

    // 0x141c651db: or rdx, rcx
    rdx = v5442;

    // 0x141c651de: imul rsi, rdx
    rsi = v5424;

    // 0x141c651e2: mov r13, rdx
    r13 = v5444;

    // 0x141c651fa: add rdx, qword ptr [rbp - 0x50]
    rdx = t122;

    // 0x141c651fe: mov r8, qword ptr [rbp - 0x90]
    r8 = v2837;

    // 0x141c65208: imul rdx, qword ptr [rbp - 8]
    rdx = t123;

    // 0x141c6521d: sub rsi, rdx
    rsi = t124;

    // 0x141c6522a: add rdi, rsi
    rdi = t125;

    // 0x141c6523a: imul rdi, r13
    rdi = v5527;

    // 0x141c6523e: add rdx, rsi
    rdx = t126;

    // 0x141c65241: add rdx, rdi
    rdx = t127;

    // 0x141c6525d: add rdx, rsi
    rdx = v5537;

    // 0x141c65279: add rdx, rbx
    rdx = t128;

    // 0x141c6527c: imul rdx, r13
    rdx = v5619;

    // 0x141c65280: sub rbx, rdx
    rbx = t129;

    // 0x141c6528d: add rsi, rbx
    rsi = t130;

    // 0x141c65294: add rax, r8
    rax = t131;

    // 0x141c65297: add rax, rdx
    rax = t132;

    // 0x141c6529a: add rax, rsi
    rax = v5661;

    // 0x141c652a7: add rdx, rax
    rdx = t133;

    // 0x141c652aa: add rdx, r14
    rdx = t134;

    // 0x141c652b4: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5557;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5598;

    // 0x14038d65a: mov rsp, r12
    rsp = v5205;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t135;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t136;
    zmm0 = t137;
    zmm0 = t138;
    zmm0 = t139;
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;

    // 0x14038d675: add rsp, rax
    rsp = t146;

    // 0x14038d691: mov r12, rsp
    r12 = v6515;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t147;

    // 0x14038d698: sub rsp, 8
    rsp = t148;

    // 0x1427584d7: mov rax, qword ptr [r12]
    rax = v5147;

    // 0x1427584e5: add rcx, rax
    rcx = t149;

    // 0x1427584f6: add rdx, rax
    rdx = t150;

    // 0x142758501: add rcx, qword ptr [r12 + 0xc0]
    rcx = t151;

    // 0x142758513: add rax, rcx
    rax = t152;

    // 0x141c648f3: push rbp
    rsp = t153;

    // 0x141c648f4: mov rbp, rsp
    rbp = v6607;

    // 0x141c648f7: sub rsp, 0xa0
    rsp = t154;

    // 0x141c648fe: mov rax, qword ptr [r12]
    rax = v6547;

    // 0x141c64906: mov rax, qword ptr [r12 + 8]
    rax = v5197;

    // 0x141c6490f: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x141c64914: mov rbx, qword ptr [r12 + 0x88]
    rbx = v5322;

    // 0x141c6492c: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v6568;

    // 0x141c64944: seta r10b
    r10 = t155;

    // 0x141c64948: lea rcx, [rbp - 0xa0]
    rcx = t156;

    // 0x141c6494f: mov rax, rdx
    rax = v6659;

    // 0x141c64952: mov r11, rdx
    r11 = v6659;

    // 0x141c64955: sub rax, rcx
    rax = t157;

    // 0x141c64962: xor rdx, r9
    rdx = t158;

    // 0x141c64965: add rdx, rax
    rdx = t159;

    // 0x141c64972: add rsi, rdx
    rsi = t160;

    // 0x141c64984: imul rsi, r10
    rsi = t161;

    // 0x141c64988: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141c649b2: xor rdx, r9
    rdx = t162;

    // 0x141c649bf: add rsi, rdx
    rsi = t163;

    // 0x141c649cc: xor rdx, r9
    rdx = t164;

    // 0x141c649cf: lea rdi, [rax + rdx]
    rdi = t165;

    // 0x141c649dd: add rdi, r14
    rdi = t166;

    // 0x141c649e0: imul rdi, r10
    rdi = t167;

    // 0x141c649f2: xor rsi, r9
    rsi = t168;

    // 0x141c649f5: mov rdi, r8
    rdi = v6661;

    // 0x141c649ff: sub rdi, rcx
    rdi = t169;

    // 0x141c64a02: add rdi, rsi
    rdi = t170;

    // 0x141c64a0f: add rsi, rdi
    rsi = t171;

    // 0x141c64a19: add r14, rdx
    r14 = t172;

    // 0x141c64a1c: mov rdx, r14
    rdx = v6912;

    // 0x141c64a26: imul rsi, r10
    rsi = t173;

    // 0x141c64a2a: mov r14, rbx
    r14 = v6657;

    // 0x141c64a2d: sub r14, rcx
    r14 = t174;

    // 0x141c64a3d: setb bl
    rbx = t175;

    // 0x141c64a50: seta r13b
    r13 = t176;

    // 0x141c64a66: xor rsi, r9
    rsi = t177;

    // 0x141c64a69: add rsi, rax
    rsi = t178;

    // 0x141c64a6c: imul r14, r13
    r14 = t179;

    // 0x141c64a70: sub rsi, r14
    rsi = t180;

    // 0x141c64a7d: add rax, rsi
    rax = t181;

    // 0x141c64a8e: xor rax, r9
    rax = t182;

    // 0x141c64a9b: xor rsi, r9
    rsi = t183;

    // 0x141c64a9e: add rsi, r8
    rsi = t184;

    // 0x141c64aa1: sub rsi, rax
    rsi = t185;

    // 0x141c64aae: add rdi, rsi
    rdi = t186;

    // 0x141c64abb: add r13, rax
    r13 = t187;

    // 0x141c64abe: imul rdi, r10
    rdi = t188;

    // 0x141c64ac2: add r13, rdi
    r13 = t189;

    // 0x141c64ac5: add r14, rcx
    r14 = t190;

    // 0x141c64ad2: xor rax, r9
    rax = t191;

    // 0x141c64ad5: mov r8, r9
    r8 = v6663;

    // 0x141c64ad8: add rax, r11
    rax = t192;

    // 0x141c64adb: sub rcx, rax
    rcx = t193;

    // 0x141c64ae8: add r9, rcx
    r9 = t194;

    // 0x141c64aeb: or bl, r10b
    rbx = t195;

    // 0x141c64af2: movzx ecx, bl
    rcx = t196;

    // 0x141c64af5: imul r9, rcx
    r9 = t197;

    // 0x141c64af9: add r9, rax
    r9 = t198;

    // 0x141c64b06: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6755;

    // 0x141c64b0a: mov rax, rdx
    rax = v7197;

    // 0x141c64b0d: xor rax, rdi
    rax = v7195;

    // 0x141c64b14: mov rcx, rax
    rcx = v7208;

    // 0x141c64b1b: mov rsi, rax
    rsi = v7208;

    // 0x141c64b32: mov rbx, rdx
    rbx = v7197;

    // 0x141c64b35: xor rbx, r11
    rbx = v7244;

    // 0x141c64b3c: mov rcx, rbx
    rcx = v7255;

    // 0x141c64b43: mov rax, rbx
    rax = v7255;

    // 0x141c64b65: mov rbx, rdx
    rbx = v7197;

    // 0x141c64b68: xor rbx, r11
    rbx = v7306;

    // 0x141c64b6f: mov rcx, rbx
    rcx = v7317;

    // 0x141c64b7a: mov r12, rbx
    r12 = v7317;

    // 0x141c64bb2: mov rbx, rdx
    rbx = v7197;

    // 0x141c64bb5: xor rbx, r11
    rbx = v7394;

    // 0x141c64bbc: mov rcx, rbx
    rcx = v7405;

    // 0x141c64bc3: mov r12, rbx
    r12 = v7405;

    // 0x141c64be4: mov r11, qword ptr [rbp - 8]
    r11 = v7031;

    // 0x141c64be8: imul r11, r10
    r11 = t199;

    // 0x141c64c02: mov r11, rdx
    r11 = v7197;

    // 0x141c64c05: xor r11, rsi
    r11 = v7494;

    // 0x141c64c0c: mov rcx, r11
    rcx = v7505;

    // 0x141c64c13: mov r12, r11
    r12 = v7505;

    // 0x141c64c4c: mov r10, r8
    r10 = v7133;

    // 0x141c64c56: seta bl
    rbx = t200;

    // 0x141c64c63: mov r12, r15
    r12 = v6655;

    // 0x141c64c66: xor r12, r11
    r12 = t201;

    // 0x141c64c69: imul r12, r11
    r12 = t202;

    // 0x141c64c6d: mov rcx, r12
    rcx = v7625;

    // 0x141c64c70: shr rcx, 0x3c
    rcx = t203;

    // 0x141c64c74: mov rax, r12
    rax = v7625;

    // 0x141c64c77: shr rax, 0x20
    rax = t204;

    // 0x141c64c7b: shr rax, cl
    rax = t205;

    // 0x141c64c88: mov rdi, r15
    rdi = v6655;

    // 0x141c64c8b: xor rdi, r8
    rdi = t206;

    // 0x141c64c8e: imul rdi, r8
    rdi = t207;

    // 0x141c64c92: mov rcx, rdi
    rcx = v7665;

    // 0x141c64c95: shr rcx, 0x3c
    rcx = t208;

    // 0x141c64c99: mov rdx, rdi
    rdx = v7665;

    // 0x141c64c9c: shr rdx, 0x20
    rdx = t209;

    // 0x141c64ca0: shr rdx, cl
    rdx = t210;

    // 0x141c64ca3: xor rax, r12
    rax = t211;

    // 0x141c64ca6: imul rax, r11
    rax = t212;

    // 0x141c64caa: xor rdx, rdi
    rdx = t213;

    // 0x141c64cad: imul rdx, r8
    rdx = t214;

    // 0x141c64cb1: xor rax, rdx
    rax = t215;

    // 0x141c64cbe: xor r11, rax
    r11 = t216;

    // 0x141c64ccb: mov rdi, r15
    rdi = v6655;

    // 0x141c64cce: xor rdi, rax
    rdi = t217;

    // 0x141c64cd1: imul rdi, rax
    rdi = t218;

    // 0x141c64cd5: mov rcx, rdi
    rcx = v7743;

    // 0x141c64cd8: shr rcx, 0x3c
    rcx = t219;

    // 0x141c64cdc: mov r8, rdi
    r8 = v7743;

    // 0x141c64cdf: shr r8, 0x20
    r8 = t220;

    // 0x141c64ce3: shr r8, cl
    r8 = t221;

    // 0x141c64ce6: xor r8, rdi
    r8 = t222;

    // 0x141c64ce9: imul r8, rax
    r8 = t223;

    // 0x141c64ced: xor r8, rdx
    r8 = t224;

    // 0x141c64cfa: xor rcx, r8
    rcx = t225;

    // 0x141c64cfd: mov edi, r10d
    rdi = t226;

    // 0x141c64d00: and edi, ebx
    rdi = t227;

    // 0x141c64d10: sub rax, rsi
    rax = v7821;

    // 0x141c64d13: imul rax, rdi
    rax = t228;

    // 0x141c64d17: or rcx, r11
    rcx = t229;

    // 0x141c64d1a: sete dil
    rdi = t230;

    // 0x141c64d28: mov r11, r15
    r11 = v6655;

    // 0x141c64d2b: xor r11, r8
    r11 = t231;

    // 0x141c64d2e: imul r11, r8
    r11 = t232;

    // 0x141c64d32: mov rcx, r11
    rcx = v7855;

    // 0x141c64d35: shr rcx, 0x3c
    rcx = t233;

    // 0x141c64d39: mov r12, r11
    r12 = v7855;

    // 0x141c64d3c: shr r12, 0x20
    r12 = t234;

    // 0x141c64d40: shr r12, cl
    r12 = t235;

    // 0x141c64d43: mov rcx, qword ptr [rbp - 8]
    rcx = v7463;

    // 0x141c64d4b: xor r12, r11
    r12 = t236;

    // 0x141c64d4e: imul r12, r8
    r12 = t237;

    // 0x141c64d52: and bl, dil
    rbx = t238;

    // 0x141c64d55: xor r12, rdx
    r12 = t239;

    // 0x141c64d6f: mov r9, qword ptr [rcx + r9]
    r9 = v7108;

    // 0x141c64d78: sete dil
    rdi = t240;

    // 0x141c64d7c: movzx ecx, bl
    rcx = t241;

    // 0x141c64d7f: and edi, ecx
    rdi = t242;

    // 0x141c64d81: mov r8, rdi
    r8 = v7945;

    // 0x141c64d92: xor r15, rdi
    r15 = t243;

    // 0x141c64d95: imul r15, rdi
    r15 = t244;

    // 0x141c64d99: mov rcx, r15
    rcx = v7974;

    // 0x141c64d9c: shr rcx, 0x3c
    rcx = t245;

    // 0x141c64da0: mov r10, r15
    r10 = v7974;

    // 0x141c64da3: shr r10, 0x20
    r10 = t246;

    // 0x141c64da7: shr r10, cl
    r10 = t247;

    // 0x141c64daa: xor r10, r15
    r10 = t248;

    // 0x141c64dad: imul r10, rdi
    r10 = t249;

    // 0x141c64db1: xor r10, rdx
    r10 = t250;

    // 0x141c64db8: add rax, rsi
    rax = v7831;

    // 0x141c64dbb: mov rcx, r10
    rcx = v8014;

    // 0x141c64dbe: sub rcx, rax
    rcx = t251;

    // 0x141c64dcb: add r12, rcx
    r12 = t252;

    // 0x141c64dd8: mov rdi, r9
    rdi = v7934;

    // 0x141c64ddb: xor rdi, rsi
    rdi = t253;

    // 0x141c64dde: imul rdi, rsi
    rdi = t254;

    // 0x141c64de2: mov rcx, rdi
    rcx = v8071;

    // 0x141c64de5: shr rcx, 0x3c
    rcx = t255;

    // 0x141c64de9: mov rdx, rdi
    rdx = v8071;

    // 0x141c64dec: shr rdx, 0x20
    rdx = t256;

    // 0x141c64df0: shr rdx, cl
    rdx = t257;

    // 0x141c64df3: imul r12, r8
    r12 = t258;

    // 0x141c64df7: add r12, rax
    r12 = t259;

    // 0x141c64dfa: xor rdx, rdi
    rdx = t260;

    // 0x141c64dfd: imul rdx, rsi
    rdx = t261;

    // 0x141c64e0b: mov rdi, r9
    rdi = v7934;

    // 0x141c64e0e: xor rdi, rsi
    rdi = t262;

    // 0x141c64e11: imul rdi, rsi
    rdi = t263;

    // 0x141c64e15: mov rcx, rdi
    rcx = v8134;

    // 0x141c64e18: shr rcx, 0x3c
    rcx = t264;

    // 0x141c64e1c: mov rax, rdi
    rax = v8134;

    // 0x141c64e1f: shr rax, 0x20
    rax = t265;

    // 0x141c64e23: shr rax, cl
    rax = t266;

    // 0x141c64e26: xor rax, rdi
    rax = t267;

    // 0x141c64e29: imul rax, rsi
    rax = t268;

    // 0x141c64e2d: xor rdx, rax
    rdx = t269;

    // 0x141c64e3a: mov rdi, r9
    rdi = v7934;

    // 0x141c64e3d: xor rdi, rsi
    rdi = t270;

    // 0x141c64e40: imul rdi, rsi
    rdi = t271;

    // 0x141c64e44: mov rcx, rdi
    rcx = v8192;

    // 0x141c64e47: shr rcx, 0x3c
    rcx = t272;

    // 0x141c64e4b: mov r8, rdi
    r8 = v8192;

    // 0x141c64e4e: shr r8, 0x20
    r8 = t273;

    // 0x141c64e52: shr r8, cl
    r8 = t274;

    // 0x141c64e5f: xor rcx, rdx
    rcx = t275;

    // 0x141c64e62: xor r8, rdi
    r8 = t276;

    // 0x141c64e65: imul r8, rsi
    r8 = t277;

    // 0x141c64e69: xor r8, rax
    r8 = t278;

    // 0x141c64e76: xor rdx, r8
    rdx = t279;

    // 0x141c64e79: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7133;

    // 0x141c64e7d: mov esi, ebx
    rsi = t280;

    // 0x141c64e7f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6976;

    // 0x141c64e83: and sil, dil
    rsi = t281;

    // 0x141c64e90: sub r13, r12
    r13 = t282;

    // 0x141c64e93: movzx esi, sil
    rsi = t283;

    // 0x141c64e9b: imul r13, rsi
    r13 = t284;

    // 0x141c64e9f: or rdx, rcx
    rdx = t285;

    // 0x141c64ea2: sete dl
    rdx = t286;

    // 0x141c64ea5: and dl, dil
    rdx = t287;

    // 0x141c64eb2: mov rdi, r9
    rdi = v7934;

    // 0x141c64eb9: xor rdi, rsi
    rdi = t288;

    // 0x141c64ebc: imul rdi, rsi
    rdi = t289;

    // 0x141c64ec0: mov rcx, rdi
    rcx = v8338;

    // 0x141c64ec3: shr rcx, 0x3c
    rcx = t290;

    // 0x141c64ec7: mov r8, rdi
    r8 = v8338;

    // 0x141c64eca: shr r8, 0x20
    r8 = t291;

    // 0x141c64ece: shr r8, cl
    r8 = t292;

    // 0x141c64ed1: xor r8, rdi
    r8 = t293;

    // 0x141c64ed4: imul r8, rsi
    r8 = t294;

    // 0x141c64ed8: xor r8, rax
    r8 = t295;

    // 0x141c64eed: sete sil
    rsi = t296;

    // 0x141c64ef1: movzx ecx, dl
    rcx = t297;

    // 0x141c64ef4: and esi, ecx
    rsi = t298;

    // 0x141c64ef6: mov r8, rsi
    r8 = v8404;

    // 0x141c64f07: mov rsi, r9
    rsi = v7934;

    // 0x141c64f0a: xor rsi, rdx
    rsi = t299;

    // 0x141c64f0d: imul rsi, rdx
    rsi = t300;

    // 0x141c64f11: mov rcx, rsi
    rcx = v8435;

    // 0x141c64f14: shr rcx, 0x3c
    rcx = t301;

    // 0x141c64f18: mov r10, rsi
    r10 = v8435;

    // 0x141c64f1b: shr r10, 0x20
    r10 = t302;

    // 0x141c64f1f: shr r10, cl
    r10 = t303;

    // 0x141c64f22: xor r10, rsi
    r10 = t304;

    // 0x141c64f25: imul r10, rdx
    r10 = t305;

    // 0x141c64f29: xor r10, rax
    r10 = t306;

    // 0x141c64f2c: mov rax, r10
    rax = v8475;

    // 0x141c64f2f: sub rax, r12
    rax = t307;

    // 0x141c64f32: sub rax, r13
    rax = t308;

    // 0x141c64f3f: add r9, rax
    r9 = t309;

    // 0x141c64f4c: mov r11, qword ptr [rbp - 0x60]
    r11 = v6742;

    // 0x141c64f50: mov rsi, r11
    rsi = v8512;

    // 0x141c64f53: xor rsi, rax
    rsi = t310;

    // 0x141c64f56: imul rsi, rax
    rsi = t311;

    // 0x141c64f5a: mov rcx, rsi
    rcx = v8523;

    // 0x141c64f5d: shr rcx, 0x3c
    rcx = t312;

    // 0x141c64f61: mov rdi, rsi
    rdi = v8523;

    // 0x141c64f64: shr rdi, 0x20
    rdi = t313;

    // 0x141c64f68: shr rdi, cl
    rdi = t314;

    // 0x141c64f75: mov r14, r11
    r14 = v8512;

    // 0x141c64f78: xor r14, rdx
    r14 = t315;

    // 0x141c64f7b: imul r14, rdx
    r14 = t316;

    // 0x141c64f7f: mov rcx, r14
    rcx = v8563;

    // 0x141c64f82: shr rcx, 0x3c
    rcx = t317;

    // 0x141c64f86: mov r15, r14
    r15 = v8563;

    // 0x141c64f89: shr r15, 0x20
    r15 = t318;

    // 0x141c64f8d: shr r15, cl
    r15 = t319;

    // 0x141c64f90: xor rdi, rsi
    rdi = t320;

    // 0x141c64f93: imul rdi, rax
    rdi = t321;

    // 0x141c64f97: xor r15, r14
    r15 = t322;

    // 0x141c64f9a: imul r15, rdx
    r15 = t323;

    // 0x141c64f9e: xor r15, rdi
    r15 = t324;

    // 0x141c64fab: xor rdx, r15
    rdx = t325;

    // 0x141c64fb8: mov rsi, r11
    rsi = v8512;

    // 0x141c64fbb: xor rsi, rax
    rsi = t326;

    // 0x141c64fbe: imul rsi, rax
    rsi = t327;

    // 0x141c64fc2: mov rcx, rsi
    rcx = v8641;

    // 0x141c64fc5: shr rcx, 0x3c
    rcx = t328;

    // 0x141c64fc9: mov r14, rsi
    r14 = v8641;

    // 0x141c64fcc: shr r14, 0x20
    r14 = t329;

    // 0x141c64fd0: shr r14, cl
    r14 = t330;

    // 0x141c64fd3: xor r14, rsi
    r14 = t331;

    // 0x141c64fd6: imul r14, rax
    r14 = t332;

    // 0x141c64fda: xor r14, rdi
    r14 = t333;

    // 0x141c64fe7: xor rcx, r14
    rcx = t334;

    // 0x141c64fea: imul r9, r8
    r9 = t335;

    // 0x141c64fee: mov r14d, ebx
    r14 = t336;

    // 0x141c64ff1: mov rax, qword ptr [rbp - 0x48]
    rax = v6682;

    // 0x141c64ff5: and r14b, al
    r14 = t337;

    // 0x141c64ff8: lea rsi, [r9 + r13]
    rsi = t338;

    // 0x141c64ffc: add rsi, r12
    rsi = t339;

    // 0x141c65009: sub r8, rsi
    r8 = t340;

    // 0x141c6500c: movzx ebx, r14b
    rbx = t341;

    // 0x141c65014: imul r8, rbx
    r8 = t342;

    // 0x141c65018: or rcx, rdx
    rcx = t343;

    // 0x141c6501b: sete bl
    rbx = t344;

    // 0x141c6501e: and bl, al
    rbx = t345;

    // 0x141c6502a: mov rdx, r11
    rdx = v8512;

    // 0x141c6502d: xor rdx, r15
    rdx = t346;

    // 0x141c65030: imul rdx, r15
    rdx = t347;

    // 0x141c65034: mov rcx, rdx
    rcx = v8779;

    // 0x141c65037: shr rcx, 0x3c
    rcx = t348;

    // 0x141c6503b: mov rax, rdx
    rax = v8779;

    // 0x141c6503e: shr rax, 0x20
    rax = t349;

    // 0x141c65042: shr rax, cl
    rax = t350;

    // 0x141c65045: xor rax, rdx
    rax = t351;

    // 0x141c65048: imul rax, r15
    rax = t352;

    // 0x141c6504c: xor rax, rdi
    rax = t353;

    // 0x141c6505f: sete r15b
    r15 = t354;

    // 0x141c65063: movzx eax, bl
    rax = t355;

    // 0x141c65066: and r15d, eax
    r15 = t356;

    // 0x141c65073: xor r11, rax
    r11 = t357;

    // 0x141c65076: imul r11, rax
    r11 = t358;

    // 0x141c6507a: mov rcx, r11
    rcx = v8866;

    // 0x141c6507d: shr rcx, 0x3c
    rcx = t359;

    // 0x141c65081: mov rdx, r11
    rdx = v8866;

    // 0x141c65084: shr rdx, 0x20
    rdx = t360;

    // 0x141c65088: shr rdx, cl
    rdx = t361;

    // 0x141c6508b: xor rdx, r11
    rdx = t362;

    // 0x141c6508e: imul rdx, rax
    rdx = t363;

    // 0x141c65092: xor rdx, rdi
    rdx = t364;

    // 0x141c65095: sub rdx, r12
    rdx = t365;

    // 0x141c65098: sub rdx, r13
    rdx = t366;

    // 0x141c6509b: sub rdx, r9
    rdx = t367;

    // 0x141c6509e: sub rdx, r8
    rdx = t368;

    // 0x141c650ab: add rax, rdx
    rax = t369;

    // 0x141c650ae: mov r9, qword ptr [rbp - 0x78]
    r9 = v6629;

    // 0x141c650b2: add rsi, r9
    rsi = t370;

    // 0x141c650b5: add rsi, r8
    rsi = t371;

    // 0x141c650c2: add r14, rsi
    r14 = t372;

    // 0x141c650c5: imul rax, r15
    rax = t373;

    // 0x141c650c9: add r14, rax
    r14 = t374;

    // 0x141c650d6: mov r11, qword ptr [rbp - 0x18]
    r11 = v7133;

    // 0x141c650da: xor rax, r11
    rax = t375;

    // 0x141c650dd: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6642;

    // 0x141c650e1: sub rax, rsi
    rax = t376;

    // 0x141c650ee: add rdx, rax
    rdx = t377;

    // 0x141c650f1: or r15, qword ptr [rbp - 0x28]
    r15 = t378;

    // 0x141c650f5: imul rdx, r15
    rdx = t379;

    // 0x141c650f9: add rdx, rsi
    rdx = t380;

    // 0x141c650fc: mov r12, qword ptr [rbp - 0x58]
    r12 = v6524;

    // 0x141c65109: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6657;

    // 0x141c6510d: mov r8, qword ptr [rbp - 0x20]
    r8 = v6755;

    // 0x141c65111: sub rsi, r8
    rsi = v9069;

    // 0x141c65114: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7803;

    // 0x141c65118: or rdx, qword ptr [rbp - 8]
    rdx = t381;

    // 0x141c65126: imul rax, rdx
    rax = t382;

    // 0x141c6513b: imul rbx, rdx
    rbx = t383;

    // 0x141c6513f: mov r13, qword ptr [rbp - 0x38]
    r13 = v8283;

    // 0x141c65143: or rdx, r13
    rdx = t384;

    // 0x141c65146: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8404;

    // 0x141c6514a: or rdx, rcx
    rdx = t385;

    // 0x141c6514d: imul rdx, rsi
    rdx = t386;

    // 0x141c65151: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6912;

    // 0x141c65158: sub rdi, r8
    rdi = v9132;

    // 0x141c6515b: sub rdi, rdx
    rdi = t387;

    // 0x141c6515e: imul rdi, r15
    rdi = t388;

    // 0x141c65162: add rdi, rdx
    rdi = t389;

    // 0x141c65165: add rdi, r8
    rdi = v9154;

    // 0x141c6517a: xor rdx, r11
    rdx = t390;

    // 0x141c6517d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6688;

    // 0x141c65181: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6725;

    // 0x141c65188: sub rsi, rdi
    rsi = v9190;

    // 0x141c6518b: add rsi, rdx
    rsi = t391;

    // 0x141c65198: add rdx, rsi
    rdx = t392;

    // 0x141c6519b: imul rdx, r15
    rdx = t393;

    // 0x141c6519f: add rdx, rdi
    rdx = v9220;

    // 0x141c651b4: xor rdx, r11
    rdx = t394;

    // 0x141c651b7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7934;

    // 0x141c651bb: sub rdi, rdx
    rdi = t395;

    // 0x141c651c8: add rsi, rdi
    rsi = t396;

    // 0x141c651d5: add rdi, rdx
    rdi = t397;

    // 0x141c651d8: mov rdx, r13
    rdx = v9110;

    // 0x141c651db: or rdx, rcx
    rdx = t398;

    // 0x141c651de: imul rsi, rdx
    rsi = t399;

    // 0x141c651e2: mov r13, rdx
    r13 = v9284;

    // 0x141c651e5: add rdi, rsi
    rdi = t400;

    // 0x141c651fa: add rdx, qword ptr [rbp - 0x50]
    rdx = t401;

    // 0x141c651fe: mov r8, qword ptr [rbp - 0x90]
    r8 = v6661;

    // 0x141c65205: add r9, r8
    r9 = t402;

    // 0x141c65208: imul rdx, qword ptr [rbp - 8]
    rdx = t403;

    // 0x141c65217: xor rsi, r11
    rsi = t404;

    // 0x141c6521a: sub rsi, r9
    rsi = t405;

    // 0x141c6521d: sub rsi, rdx
    rsi = t406;

    // 0x141c6522a: add rdi, rsi
    rdi = t407;

    // 0x141c65237: add rsi, r9
    rsi = t408;

    // 0x141c6523a: imul rdi, r13
    rdi = t409;

    // 0x141c6523e: add rdx, rsi
    rdx = t410;

    // 0x141c65241: add rdx, rdi
    rdx = t411;

    // 0x141c65256: add rdx, r10
    rdx = t412;

    // 0x141c65259: imul rdx, rcx
    rdx = t413;

    // 0x141c6525d: add rdx, rsi
    rdx = t414;

    // 0x141c65260: add rdx, 0xdfd0
    rdx = t415;

    // 0x141c65279: add rdx, rbx
    rdx = t416;

    // 0x141c6527c: imul rdx, r13
    rdx = t417;

    // 0x141c65280: sub rbx, rdx
    rbx = t418;

    // 0x141c6528d: add rsi, rbx
    rsi = t419;

    // 0x141c65290: imul rsi, r15
    rsi = t420;

    // 0x141c65294: add rax, r8
    rax = t421;

    // 0x141c65297: add rax, rdx
    rax = t422;

    // 0x141c6529a: add rax, rsi
    rax = t423;

    // 0x141c652a7: add rdx, rax
    rdx = t424;

    // 0x141c652aa: add rdx, r14
    rdx = t425;

    // 0x141c652ad: add rsp, 0xa0
    rsp = t426;

    // 0x141c652b4: pop rbp
    rbp = v5703;
    rsp = t427;

    // 0x1403dfb6e: mov rsp, r12
    rsp = v9045;

    // 0x1403dfb71: call 0x14038d18e
    rsp = t428;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9037;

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
    rsi = v9162;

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
    rax = v9224;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t429;

    // 0x1403dfb76: lea rsp, [rsp + 0x1c0]
    rsp = t430;

    // 0x1403dfb7e: ret
    rsp = t431;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t432;
    *(uint8_t*)0x7fff001fee4e = t433;
    *(uint8_t*)0x7fff001fee4d = t434;
    *(uint8_t*)0x7fff001fee4c = t435;
    *(uint8_t*)0x7fff001fee4b = t436;
    *(uint8_t*)0x7fff001fee4a = t437;
    *(uint8_t*)0x7fff001fee49 = t438;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t439;
    *(uint8_t*)0x7fff001fee76 = t440;
    *(uint8_t*)0x7fff001fee75 = t441;
    *(uint8_t*)0x7fff001fee74 = t442;
    *(uint8_t*)0x7fff001fee73 = t443;
    *(uint8_t*)0x7fff001fee72 = t444;
    *(uint8_t*)0x7fff001fee71 = t445;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t446;
    *(uint8_t*)0x7fff001fee96 = t447;
    *(uint8_t*)0x7fff001fee95 = t448;
    *(uint8_t*)0x7fff001fee94 = t449;
    *(uint8_t*)0x7fff001fee93 = t450;
    *(uint8_t*)0x7fff001fee92 = t451;
    *(uint8_t*)0x7fff001fee91 = t452;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t453;
    *(uint8_t*)0x7fff001feece = t454;
    *(uint8_t*)0x7fff001feecd = t455;
    *(uint8_t*)0x7fff001feecc = t456;
    *(uint8_t*)0x7fff001feecb = t457;
    *(uint8_t*)0x7fff001feeca = t458;
    *(uint8_t*)0x7fff001feec9 = t459;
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
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t467;
    *(uint8_t*)0x7fff001fef2e = t468;
    *(uint8_t*)0x7fff001fef2d = t469;
    *(uint8_t*)0x7fff001fef2c = t470;
    *(uint8_t*)0x7fff001fef2b = t471;
    *(uint8_t*)0x7fff001fef2a = t472;
    *(uint8_t*)0x7fff001fef29 = t473;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t474;
    *(uint8_t*)0x7fff001fef3e = t475;
    *(uint8_t*)0x7fff001fef3d = t476;
    *(uint8_t*)0x7fff001fef3c = t477;
    *(uint8_t*)0x7fff001fef3b = t478;
    *(uint8_t*)0x7fff001fef3a = t479;
    *(uint8_t*)0x7fff001fef39 = t480;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t481;
    *(uint8_t*)0x7fff001fef46 = t482;
    *(uint8_t*)0x7fff001fef45 = t483;
    *(uint8_t*)0x7fff001fef44 = t484;
    *(uint8_t*)0x7fff001fef43 = t485;
    *(uint8_t*)0x7fff001fef42 = t486;
    *(uint8_t*)0x7fff001fef41 = t487;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t488;
    *(uint8_t*)0x7fff001fef66 = t489;
    *(uint8_t*)0x7fff001fef65 = t490;
    *(uint8_t*)0x7fff001fef64 = t491;
    *(uint8_t*)0x7fff001fef63 = t492;
    *(uint8_t*)0x7fff001fef62 = t493;
    *(uint8_t*)0x7fff001fef61 = t494;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t495;
    *(uint8_t*)0x7fff001fef96 = t496;
    *(uint8_t*)0x7fff001fef95 = t497;
    *(uint8_t*)0x7fff001fef94 = t498;
    *(uint8_t*)0x7fff001fef93 = t499;
    *(uint8_t*)0x7fff001fef92 = t500;
    *(uint8_t*)0x7fff001fef91 = t501;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t502;
    *(uint8_t*)0x7fff001fef9e = t503;
    *(uint8_t*)0x7fff001fef9d = t504;
    *(uint8_t*)0x7fff001fef9c = t505;
    *(uint8_t*)0x7fff001fef9b = t506;
    *(uint8_t*)0x7fff001fef9a = t507;
    *(uint8_t*)0x7fff001fef99 = t508;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t509;
    *(uint8_t*)0x7fff001fefb6 = t510;
    *(uint8_t*)0x7fff001fefb5 = t511;
    *(uint8_t*)0x7fff001fefb4 = t512;
    *(uint8_t*)0x7fff001fefb3 = t513;
    *(uint8_t*)0x7fff001fefb2 = t514;
    *(uint8_t*)0x7fff001fefb1 = t515;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140469ef2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423a57d3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423a57e1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1423a57f6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141c648f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t488;
    *(uint8_t*)0x7fff001fee36 = t489;
    *(uint8_t*)0x7fff001fee35 = t490;
    *(uint8_t*)0x7fff001fee34 = t491;
    *(uint8_t*)0x7fff001fee33 = t492;
    *(uint8_t*)0x7fff001fee32 = t493;
    *(uint8_t*)0x7fff001fee31 = t494;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c64902: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x2e;
    *(uint8_t*)0x7fff001fedbe = 0x14;
    *(uint8_t*)0x7fff001fedbd = 0xe5;
    *(uint8_t*)0x7fff001fedbc = 0xbb;
    *(uint8_t*)0x7fff001fedbb = 0x6;
    *(uint8_t*)0x7fff001fedba = 0xc8;
    *(uint8_t*)0x7fff001fedb9 = 0x15;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141c6490b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t516;
    *(uint8_t*)0x7fff001fedb6 = t517;
    *(uint8_t*)0x7fff001fedb5 = t518;
    *(uint8_t*)0x7fff001fedb4 = t519;
    *(uint8_t*)0x7fff001fedb3 = t520;
    *(uint8_t*)0x7fff001fedb2 = t521;
    *(uint8_t*)0x7fff001fedb1 = t522;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x141c64941: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea44bfe96ce5f500;

    // 0x141c6497d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2901;

    // 0x141c64990: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t523;
    *(uint8_t*)0x7fff001fedd6 = t524;
    *(uint8_t*)0x7fff001fedd5 = t525;
    *(uint8_t*)0x7fff001fedd4 = t526;
    *(uint8_t*)0x7fff001fedd3 = t527;
    *(uint8_t*)0x7fff001fedd2 = t528;
    *(uint8_t*)0x7fff001fedd1 = t529;
    *(uint64_t*)0x7fff001fedd0 = v2918;

    // 0x141c6499c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2931;

    // 0x141c649a0: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x7fff001fed97 = t530;
    *(uint8_t*)0x7fff001fed96 = t531;
    *(uint8_t*)0x7fff001fed95 = t532;
    *(uint8_t*)0x7fff001fed94 = t533;
    *(uint8_t*)0x7fff001fed93 = t534;
    *(uint8_t*)0x7fff001fed92 = t535;
    *(uint8_t*)0x7fff001fed91 = t536;
    *(uint64_t*)0x7fff001fed90 = v2833;

    // 0x141c649a4: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t530;
    *(uint8_t*)0x7fff001fedce = t531;
    *(uint8_t*)0x7fff001fedcd = t532;
    *(uint8_t*)0x7fff001fedcc = t533;
    *(uint8_t*)0x7fff001fedcb = t534;
    *(uint8_t*)0x7fff001fedca = t535;
    *(uint8_t*)0x7fff001fedc9 = t536;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x141c649e4: mov qword ptr [rdi + rcx], rsi
    *(uint64_t*)0x7fff001fed90 = v2977;

    // 0x141c649f8: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2837;

    // 0x141c64a12: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2864;

    // 0x141c64a1f: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x57;
    *(uint8_t*)0x7fff001fedae = 0xed;
    *(uint8_t*)0x7fff001fedad = 0x8d;
    *(uint8_t*)0x7fff001fedac = 0xae;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0x18;
    *(uint8_t*)0x7fff001feda9 = 0xd6;
    *(uint64_t*)0x7fff001feda8 = v3088;

    // 0x141c64a3a: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x28dbe68e35c0e097;

    // 0x141c64a4d: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x28dbe68e35c0e098;

    // 0x141c64a54: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3152;

    // 0x141c64a58: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed97 = 0x57;
    *(uint8_t*)0x7fff001fed96 = 0xed;
    *(uint8_t*)0x7fff001fed95 = 0x8d;
    *(uint8_t*)0x7fff001fed94 = 0xae;
    *(uint8_t*)0x7fff001fed93 = 0x1;
    *(uint8_t*)0x7fff001fed92 = 0x18;
    *(uint8_t*)0x7fff001fed91 = 0xd6;
    *(uint64_t*)0x7fff001fed90 = v3096;

    // 0x141c64a80: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t537;
    *(uint8_t*)0x7fff001fee2e = t538;
    *(uint8_t*)0x7fff001fee2d = t539;
    *(uint8_t*)0x7fff001fee2c = t540;
    *(uint8_t*)0x7fff001fee2b = t541;
    *(uint8_t*)0x7fff001fee2a = t542;
    *(uint8_t*)0x7fff001fee29 = t543;
    *(uint64_t*)0x7fff001fee28 = v3207;

    // 0x141c64aee: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2858;

    // 0x141c64b76: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x141c64bec: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3637;

    // 0x141c64c33: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbbd6636f0b67a6d6;

    // 0x141c64c4f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3309;

    // 0x141c64c53: cmp r8, rax
    *(bytes<0>*)<sym> = 0x66512cea75de0f62;

    // 0x141c64d02: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3975;

    // 0x141c64d47: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3284;

    // 0x141c64d62: cmp r12, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x141c64d7c: movzx ecx, bl
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x141c64d7f: and edi, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x141c64d84: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t548;
    *(uint8_t*)0x7fff001fee2e = t549;
    *(uint8_t*)0x7fff001fee2d = t550;
    *(uint8_t*)0x7fff001fee2c = t551;
    *(uint8_t*)0x7fff001fee2b = t552;
    *(uint8_t*)0x7fff001fee2a = t553;
    *(uint8_t*)0x7fff001fee29 = t554;
    *(uint64_t*)0x7fff001fee28 = v4117;

    // 0x141c64db4: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t555;
    *(uint8_t*)0x7fff001fede6 = t556;
    *(uint8_t*)0x7fff001fede5 = t557;
    *(uint8_t*)0x7fff001fede4 = t558;
    *(uint8_t*)0x7fff001fede3 = t559;
    *(uint8_t*)0x7fff001fede2 = t560;
    *(uint8_t*)0x7fff001fede1 = t561;
    *(uint64_t*)0x7fff001fede0 = v4186;

    // 0x141c64e97: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4452;

    // 0x141c64eb5: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4106;

    // 0x141c64ee5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5e07e16c67f08a08;

    // 0x141c64ef9: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4570;

    // 0x141c65010: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4898;

    // 0x141c6505c: cmp rax, rcx
    *(bytes<0>*)<sym> = t562;

    // 0x141c65100: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t563;
    *(uint8_t*)0x7fff001fee46 = t564;
    *(uint8_t*)0x7fff001fee45 = t565;
    *(uint8_t*)0x7fff001fee44 = t566;
    *(uint8_t*)0x7fff001fee43 = t567;
    *(uint8_t*)0x7fff001fee42 = t568;
    *(uint8_t*)0x7fff001fee41 = t569;
    *(uint64_t*)0x7fff001fee40 = v5147;

    // 0x141c65104: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t570;
    *(uint8_t*)0x7fff001fee4e = t571;
    *(uint8_t*)0x7fff001fee4d = t572;
    *(uint8_t*)0x7fff001fee4c = t573;
    *(uint8_t*)0x7fff001fee4b = t574;
    *(uint8_t*)0x7fff001fee4a = t575;
    *(uint8_t*)0x7fff001fee49 = t576;
    *(uint64_t*)0x7fff001fee48 = v5197;

    // 0x141c65168: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t577;
    *(uint8_t*)0x7fff001feece = t578;
    *(uint8_t*)0x7fff001feecd = t579;
    *(uint8_t*)0x7fff001feecc = t580;
    *(uint8_t*)0x7fff001feecb = t581;
    *(uint8_t*)0x7fff001feeca = t582;
    *(uint8_t*)0x7fff001feec9 = t583;
    *(uint64_t*)0x7fff001feec8 = v5322;

    // 0x141c651a2: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v5384;

    // 0x141c651e8: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5457;

    // 0x141c65244: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t584;
    *(uint8_t*)0x7fff001fefe6 = t585;
    *(uint8_t*)0x7fff001fefe5 = t586;
    *(uint8_t*)0x7fff001fefe4 = t587;
    *(uint8_t*)0x7fff001fefe3 = t588;
    *(uint8_t*)0x7fff001fefe2 = t589;
    *(uint8_t*)0x7fff001fefe1 = t590;
    *(uint64_t*)0x7fff001fefe0 = v5557;

    // 0x141c65267: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v5598;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5707;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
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
    *(bytes<0>*)<sym> = t591;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v2625;
    *(uint8_t*)0x7fff001ff00e = v2626;
    *(uint8_t*)0x7fff001ff00d = v2627;
    *(uint8_t*)0x7fff001ff00c = v2628;
    *(uint8_t*)0x7fff001ff00b = v2629;
    *(uint8_t*)0x7fff001ff00a = v2630;
    *(uint8_t*)0x7fff001ff009 = v2631;
    *(uint128_t*)0x7fff001ff008 = v5793;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t592;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v5854;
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
    *(bytes<0>*)<sym> = t593;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v5945;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t594;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6006;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t595;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5393;
    *(uint8_t*)0x7fff001fef8e = v5394;
    *(uint8_t*)0x7fff001fef8d = v5395;
    *(uint8_t*)0x7fff001fef8c = v5396;
    *(uint8_t*)0x7fff001fef8b = v5397;
    *(uint8_t*)0x7fff001fef8a = v5398;
    *(uint8_t*)0x7fff001fef89 = v5399;
    *(uint128_t*)0x7fff001fef88 = v6037;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6068;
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
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5331;
    *(uint8_t*)0x7fff001fef26 = v5332;
    *(uint8_t*)0x7fff001fef25 = v5333;
    *(uint8_t*)0x7fff001fef24 = v5334;
    *(uint8_t*)0x7fff001fef23 = v5335;
    *(uint8_t*)0x7fff001fef22 = v5336;
    *(uint8_t*)0x7fff001fef21 = v5337;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6249;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6340;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6401;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5219;
    *(uint8_t*)0x7fff001feea6 = v5220;
    *(uint8_t*)0x7fff001feea5 = v5221;
    *(uint8_t*)0x7fff001feea4 = v5222;
    *(uint8_t*)0x7fff001feea3 = v5223;
    *(uint8_t*)0x7fff001feea2 = v5224;
    *(uint8_t*)0x7fff001feea1 = v5225;
    *(uint8_t*)0x7fff001fee9f = v5208;
    *(uint8_t*)0x7fff001fee9e = v5209;
    *(uint8_t*)0x7fff001fee9d = v5210;
    *(uint8_t*)0x7fff001fee9c = v5211;
    *(uint8_t*)0x7fff001fee9b = v5212;
    *(uint8_t*)0x7fff001fee9a = v5213;
    *(uint8_t*)0x7fff001fee99 = v5214;
    *(uint128_t*)0x7fff001fee98 = v6492;

    // 0x1427584e8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t601;
    *(uint8_t*)0x7fff001fee9e = t602;
    *(uint8_t*)0x7fff001fee9d = t603;
    *(uint8_t*)0x7fff001fee9c = t604;
    *(uint8_t*)0x7fff001fee9b = t605;
    *(uint8_t*)0x7fff001fee9a = t606;
    *(uint8_t*)0x7fff001fee99 = t607;
    *(uint64_t*)0x7fff001fee98 = v6547;

    // 0x1427584f9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t608;
    *(uint8_t*)0x7fff001ff03e = t609;
    *(uint8_t*)0x7fff001ff03d = t610;
    *(uint8_t*)0x7fff001ff03c = t611;
    *(uint8_t*)0x7fff001ff03b = t612;
    *(uint8_t*)0x7fff001ff03a = t613;
    *(uint8_t*)0x7fff001ff039 = t614;
    *(uint64_t*)0x7fff001ff038 = v6568;

    // 0x141c648f3: push rbp
    *(uint8_t*)0x7fff001fee87 = t615;
    *(uint8_t*)0x7fff001fee86 = t616;
    *(uint8_t*)0x7fff001fee85 = t617;
    *(uint8_t*)0x7fff001fee84 = t618;
    *(uint8_t*)0x7fff001fee83 = t619;
    *(uint8_t*)0x7fff001fee82 = t620;
    *(uint8_t*)0x7fff001fee81 = t621;
    *(uint64_t*)0x7fff001fee80 = v5703;

    // 0x141c64902: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee0f = t622;
    *(uint8_t*)0x7fff001fee0e = t623;
    *(uint8_t*)0x7fff001fee0d = t624;
    *(uint8_t*)0x7fff001fee0c = t625;
    *(uint8_t*)0x7fff001fee0b = t626;
    *(uint8_t*)0x7fff001fee0a = t627;
    *(uint8_t*)0x7fff001fee09 = t628;
    *(uint64_t*)0x7fff001fee08 = v6629;

    // 0x141c6490b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee07 = t629;
    *(uint8_t*)0x7fff001fee06 = t630;
    *(uint8_t*)0x7fff001fee05 = t631;
    *(uint8_t*)0x7fff001fee04 = t632;
    *(uint8_t*)0x7fff001fee03 = t633;
    *(uint8_t*)0x7fff001fee02 = t634;
    *(uint8_t*)0x7fff001fee01 = t635;
    *(uint64_t*)0x7fff001fee00 = v6642;

    // 0x141c64941: cmp r9, rax
    *(bytes<0>*)<sym> = t636;

    // 0x141c6497d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6725;

    // 0x141c64990: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v6742;

    // 0x141c6499c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v6755;

    // 0x141c649a0: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x7fff001fede7 = t644;
    *(uint8_t*)0x7fff001fede6 = t645;
    *(uint8_t*)0x7fff001fede5 = t646;
    *(uint8_t*)0x7fff001fede4 = t647;
    *(uint8_t*)0x7fff001fede3 = t648;
    *(uint8_t*)0x7fff001fede2 = t649;
    *(uint8_t*)0x7fff001fede1 = t650;
    *(uint64_t*)0x7fff001fede0 = v6657;

    // 0x141c649a4: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fee1f = t644;
    *(uint8_t*)0x7fff001fee1e = t645;
    *(uint8_t*)0x7fff001fee1d = t646;
    *(uint8_t*)0x7fff001fee1c = t647;
    *(uint8_t*)0x7fff001fee1b = t648;
    *(uint8_t*)0x7fff001fee1a = t649;
    *(uint8_t*)0x7fff001fee19 = t650;
    *(uint64_t*)0x7fff001fee18 = v6657;

    // 0x141c649e4: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001fede7 = t651;
    *(uint8_t*)0x7fff001fede6 = t652;
    *(uint8_t*)0x7fff001fede5 = t653;
    *(uint8_t*)0x7fff001fede4 = t654;
    *(uint8_t*)0x7fff001fede3 = t655;
    *(uint8_t*)0x7fff001fede2 = t656;
    *(uint8_t*)0x7fff001fede1 = t657;
    *(uint64_t*)0x7fff001fede0 = v6801;

    // 0x141c649f8: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v6661;

    // 0x141c64a12: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v6688;

    // 0x141c64a1f: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedff = t658;
    *(uint8_t*)0x7fff001fedfe = t659;
    *(uint8_t*)0x7fff001fedfd = t660;
    *(uint8_t*)0x7fff001fedfc = t661;
    *(uint8_t*)0x7fff001fedfb = t662;
    *(uint8_t*)0x7fff001fedfa = t663;
    *(uint8_t*)0x7fff001fedf9 = t664;
    *(uint64_t*)0x7fff001fedf8 = v6912;

    // 0x141c64a3a: cmp r9, rdi
    *(bytes<0>*)<sym> = t665;

    // 0x141c64a4d: cmp r9, rdi
    *(bytes<0>*)<sym> = t666;

    // 0x141c64a54: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee70 = v6976;

    // 0x141c64a58: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fede7 = t667;
    *(uint8_t*)0x7fff001fede6 = t668;
    *(uint8_t*)0x7fff001fede5 = t669;
    *(uint8_t*)0x7fff001fede4 = t670;
    *(uint8_t*)0x7fff001fede3 = t671;
    *(uint8_t*)0x7fff001fede2 = t672;
    *(uint8_t*)0x7fff001fede1 = t673;
    *(uint64_t*)0x7fff001fede0 = v6920;

    // 0x141c64a80: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee7f = t674;
    *(uint8_t*)0x7fff001fee7e = t675;
    *(uint8_t*)0x7fff001fee7d = t676;
    *(uint8_t*)0x7fff001fee7c = t677;
    *(uint8_t*)0x7fff001fee7b = t678;
    *(uint8_t*)0x7fff001fee7a = t679;
    *(uint8_t*)0x7fff001fee79 = t680;
    *(uint64_t*)0x7fff001fee78 = v7031;

    // 0x141c64aee: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v6682;

    // 0x141c64af2: movzx ecx, bl
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x141c64b76: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fee2f = t683;
    *(uint8_t*)0x7fff001fee2e = t684;
    *(uint8_t*)0x7fff001fee2d = t685;
    *(uint8_t*)0x7fff001fee2c = t686;
    *(uint8_t*)0x7fff001fee2b = t687;
    *(uint8_t*)0x7fff001fee2a = t688;
    *(uint8_t*)0x7fff001fee29 = t689;
    *(uint64_t*)0x7fff001fee28 = v6524;

    // 0x141c64bec: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee7f = t690;
    *(uint8_t*)0x7fff001fee7e = t691;
    *(uint8_t*)0x7fff001fee7d = t692;
    *(uint8_t*)0x7fff001fee7c = t693;
    *(uint8_t*)0x7fff001fee7b = t694;
    *(uint8_t*)0x7fff001fee7a = t695;
    *(uint8_t*)0x7fff001fee79 = t696;
    *(uint64_t*)0x7fff001fee78 = v7463;

    // 0x141c64c33: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5de2ae62f54895b3;

    // 0x141c64c4f: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee6f = t697;
    *(uint8_t*)0x7fff001fee6e = t698;
    *(uint8_t*)0x7fff001fee6d = t699;
    *(uint8_t*)0x7fff001fee6c = t700;
    *(uint8_t*)0x7fff001fee6b = t701;
    *(uint8_t*)0x7fff001fee6a = t702;
    *(uint8_t*)0x7fff001fee69 = t703;
    *(uint64_t*)0x7fff001fee68 = v7133;

    // 0x141c64c53: cmp r8, rax
    *(bytes<0>*)<sym> = t704;

    // 0x141c64cfd: mov edi, r10d
    *(bytes<0>*)<sym> = t705;

    // 0x141c64d00: and edi, ebx
    *(bytes<0>*)<sym> = t706;

    // 0x141c64d02: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fee47 = t707;
    *(uint8_t*)0x7fff001fee46 = t708;
    *(uint8_t*)0x7fff001fee45 = t709;
    *(uint8_t*)0x7fff001fee44 = t710;
    *(uint8_t*)0x7fff001fee43 = t711;
    *(uint8_t*)0x7fff001fee42 = t712;
    *(uint8_t*)0x7fff001fee41 = t713;
    *(uint64_t*)0x7fff001fee40 = v7803;

    // 0x141c64d47: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7fff001fede7 = t714;
    *(uint8_t*)0x7fff001fede6 = t715;
    *(uint8_t*)0x7fff001fede5 = t716;
    *(uint8_t*)0x7fff001fede4 = t717;
    *(uint8_t*)0x7fff001fede3 = t718;
    *(uint8_t*)0x7fff001fede2 = t719;
    *(uint8_t*)0x7fff001fede1 = t720;
    *(uint64_t*)0x7fff001fede0 = v7108;

    // 0x141c64d62: cmp r12, rcx
    *(bytes<0>*)<sym> = t721;

    // 0x141c64d7c: movzx ecx, bl
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x141c64d7f: and edi, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x141c64d84: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee7f = t725;
    *(uint8_t*)0x7fff001fee7e = t726;
    *(uint8_t*)0x7fff001fee7d = t727;
    *(uint8_t*)0x7fff001fee7c = t728;
    *(uint8_t*)0x7fff001fee7b = t729;
    *(uint8_t*)0x7fff001fee7a = t730;
    *(uint8_t*)0x7fff001fee79 = t731;
    *(uint64_t*)0x7fff001fee78 = v7945;

    // 0x141c64db4: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fee37 = t732;
    *(uint8_t*)0x7fff001fee36 = t733;
    *(uint8_t*)0x7fff001fee35 = t734;
    *(uint8_t*)0x7fff001fee34 = t735;
    *(uint8_t*)0x7fff001fee33 = t736;
    *(uint8_t*)0x7fff001fee32 = t737;
    *(uint8_t*)0x7fff001fee31 = t738;
    *(uint64_t*)0x7fff001fee30 = v8014;

    // 0x141c64e7d: mov esi, ebx
    *(bytes<0>*)<sym> = t739;

    // 0x141c64e93: movzx esi, sil
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x141c64e97: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fee4f = t742;
    *(uint8_t*)0x7fff001fee4e = t743;
    *(uint8_t*)0x7fff001fee4d = t744;
    *(uint8_t*)0x7fff001fee4c = t745;
    *(uint8_t*)0x7fff001fee4b = t746;
    *(uint8_t*)0x7fff001fee4a = t747;
    *(uint8_t*)0x7fff001fee49 = t748;
    *(uint64_t*)0x7fff001fee48 = v8283;

    // 0x141c64eb5: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee57 = t749;
    *(uint8_t*)0x7fff001fee56 = t750;
    *(uint8_t*)0x7fff001fee55 = t751;
    *(uint8_t*)0x7fff001fee54 = t752;
    *(uint8_t*)0x7fff001fee53 = t753;
    *(uint8_t*)0x7fff001fee52 = t754;
    *(uint8_t*)0x7fff001fee51 = t755;
    *(uint64_t*)0x7fff001fee50 = v7934;

    // 0x141c64ee5: cmp r8, rcx
    *(bytes<0>*)<sym> = t756;

    // 0x141c64ef1: movzx ecx, dl
    *(bytes<0>*)<sym> = t757;
    *(bytes<0>*)<sym> = t758;

    // 0x141c64ef4: and esi, ecx
    *(bytes<0>*)<sym> = t759;

    // 0x141c64ef9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee77 = t760;
    *(uint8_t*)0x7fff001fee76 = t761;
    *(uint8_t*)0x7fff001fee75 = t762;
    *(uint8_t*)0x7fff001fee74 = t763;
    *(uint8_t*)0x7fff001fee73 = t764;
    *(uint8_t*)0x7fff001fee72 = t765;
    *(uint8_t*)0x7fff001fee71 = t766;
    *(uint64_t*)0x7fff001fee70 = v8404;

    // 0x141c64fee: mov r14d, ebx
    *(bytes<0>*)<sym> = t739;

    // 0x141c6500c: movzx ebx, r14b
    *(bytes<0>*)<sym> = t767;
    *(bytes<0>*)<sym> = t768;

    // 0x141c65010: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee5f = t769;
    *(uint8_t*)0x7fff001fee5e = t770;
    *(uint8_t*)0x7fff001fee5d = t771;
    *(uint8_t*)0x7fff001fee5c = t772;
    *(uint8_t*)0x7fff001fee5b = t773;
    *(uint8_t*)0x7fff001fee5a = t774;
    *(uint8_t*)0x7fff001fee59 = t775;
    *(uint64_t*)0x7fff001fee58 = v8735;

    // 0x141c6505c: cmp rax, rcx
    *(bytes<0>*)<sym> = t776;

    // 0x141c65063: movzx eax, bl
    *(bytes<0>*)<sym> = t777;
    *(bytes<0>*)<sym> = t778;

    // 0x141c65066: and r15d, eax
    *(bytes<0>*)<sym> = t779;

    // 0x141c65100: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee9f = t780;
    *(uint8_t*)0x7fff001fee9e = t781;
    *(uint8_t*)0x7fff001fee9d = t782;
    *(uint8_t*)0x7fff001fee9c = t783;
    *(uint8_t*)0x7fff001fee9b = t784;
    *(uint8_t*)0x7fff001fee9a = t785;
    *(uint8_t*)0x7fff001fee99 = t786;
    *(uint64_t*)0x7fff001fee98 = v8987;

    // 0x141c65104: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001feea7 = t787;
    *(uint8_t*)0x7fff001feea6 = t788;
    *(uint8_t*)0x7fff001feea5 = t789;
    *(uint8_t*)0x7fff001feea4 = t790;
    *(uint8_t*)0x7fff001feea3 = t791;
    *(uint8_t*)0x7fff001feea2 = t792;
    *(uint8_t*)0x7fff001feea1 = t793;
    *(uint64_t*)0x7fff001feea0 = v9037;

    // 0x141c65168: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001fef27 = t794;
    *(uint8_t*)0x7fff001fef26 = t795;
    *(uint8_t*)0x7fff001fef25 = t796;
    *(uint8_t*)0x7fff001fef24 = t797;
    *(uint8_t*)0x7fff001fef23 = t798;
    *(uint8_t*)0x7fff001fef22 = t799;
    *(uint8_t*)0x7fff001fef21 = t800;
    *(uint64_t*)0x7fff001fef20 = v9162;

    // 0x141c651a2: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef8f = t801;
    *(uint8_t*)0x7fff001fef8e = t802;
    *(uint8_t*)0x7fff001fef8d = t803;
    *(uint8_t*)0x7fff001fef8c = t804;
    *(uint8_t*)0x7fff001fef8b = t805;
    *(uint8_t*)0x7fff001fef8a = t806;
    *(uint8_t*)0x7fff001fef89 = t807;
    *(uint64_t*)0x7fff001fef88 = v9224;

    // 0x141c651e8: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001ff037 = t808;
    *(uint8_t*)0x7fff001ff036 = t809;
    *(uint8_t*)0x7fff001ff035 = t810;
    *(uint8_t*)0x7fff001ff034 = t811;
    *(uint8_t*)0x7fff001ff033 = t812;
    *(uint8_t*)0x7fff001ff032 = t813;
    *(uint8_t*)0x7fff001ff031 = t814;
    *(uint64_t*)0x7fff001ff030 = v9297;

    // 0x141c65244: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t815;
    *(uint8_t*)0x7fff001ff03e = t816;
    *(uint8_t*)0x7fff001ff03d = t817;
    *(uint8_t*)0x7fff001ff03c = t818;
    *(uint8_t*)0x7fff001ff03b = t819;
    *(uint8_t*)0x7fff001ff03a = t820;
    *(uint8_t*)0x7fff001ff039 = t821;
    *(uint64_t*)0x7fff001ff038 = v9397;

    // 0x141c65267: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff047 = t822;
    *(uint8_t*)0x7fff001ff046 = t823;
    *(uint8_t*)0x7fff001ff045 = t824;
    *(uint8_t*)0x7fff001ff044 = t825;
    *(uint8_t*)0x7fff001ff043 = t826;
    *(uint8_t*)0x7fff001ff042 = t827;
    *(uint8_t*)0x7fff001ff041 = t828;
    *(uint64_t*)0x7fff001ff040 = v9438;

    // 0x1403dfb71: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x3d;
    *(uint8_t*)0x7fff001fee91 = 0xfb;
    *(uint64_t*)0x7fff001fee90 = 0x1403dfb76;
```
