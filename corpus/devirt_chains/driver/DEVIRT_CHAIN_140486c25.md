# Devirtualized pseudocode — chain driver_140486c25

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140486c25` |
| seed | `0x73a8edc2baae0a79` |
| insns_emulated | `1425` |
| expected_insns | `1364` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404789dd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1238 |
| raw mem_writes | 1709 |
| stmts after lifting | 2947 |
| constant-only writes before fold | 1433 |
| constant-only writes after fold  | 1433 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 995 |
| CSE duplicate RHS avoided | 30 |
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
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2881)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = (v3171 - v3179)
    t4 = (v3191 + v3183)
    t5 = (v3179 + v2881)
    t6 = (v3810 ^ v3806)
    t7 = (v3812 * v3806)
    t8 = (v3823 >> 0x3c)
    t9 = (v3832 >> 0x20)
   t10 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t11 = (v3850 ^ v3848)
   t12 = (v3854 * v3848)
   t13 = (v3865 >> 0x3c)
   t14 = (v3874 >> 0x20)
   t15 = (v3876 >> (zext<64>(extract<7:0>(v3867)) & 0x3f))
   t16 = (v3841 ^ v3819)
   t17 = (v3890 * v3806)
   t18 = (v3883 ^ v3861)
   t19 = (v3901 * v3848)
   t20 = (v3908 ^ v3897)
   t21 = (v3919 ^ v3912)
   t22 = (v3930 ^ v3928)
   t23 = (v3932 * v3928)
   t24 = (v3943 >> 0x3c)
   t25 = (v3952 >> 0x20)
   t26 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
   t27 = (v3961 ^ v3939)
   t28 = (v3968 * v3928)
   t29 = (v3975 ^ v3897)
   t30 = (v3986 ^ v3979)
   t31 = (v3988 | v3921)
   t32 = concat(extract<63:8>(v4029), ((v4034 == 1) ? 0x1 : 0x0))
   t33 = (v4040 ^ v4038)
   t34 = (v4042 * v4038)
   t35 = (v4053 >> 0x3c)
   t36 = (v4062 >> 0x20)
   t37 = (v4064 >> (zext<64>(extract<7:0>(v4055)) & 0x3f))
   t38 = (v4071 ^ v4049)
   t39 = (v4091 * v4038)
   t40 = concat(0x0, (0x1 & ((v4034 == 1) ? 0x1 : 0x0)))
   t41 = (v4098 ^ v3897)
   t42 = concat(0x0, ((v4131 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4142)
   t44 = (v4147 ^ v4145)
   t45 = (v4149 * v4145)
   t46 = (v4160 >> 0x3c)
   t47 = (v4169 >> 0x20)
   t48 = (v4171 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
   t49 = zext<?>(v4185)
   t50 = (v4178 ^ v4156)
   t51 = (v4204 * v4145)
   t52 = (v4211 ^ v3897)
   t53 = (v4241 - v4233)
   t54 = (v4251 + v4243)
   t55 = (v4253 * v4186)
   t56 = (v4261 + v4233)
   t57 = (v4471 - v4265)
   t58 = (v4695 - v4265)
   t59 = (v4697 - v4494)
   t60 = (v4717 ^ v4713)
   t61 = (v4719 * v4713)
   t62 = (v4730 >> 0x3c)
   t63 = (v4739 >> 0x20)
   t64 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t65 = (v4755 + v4705)
   t66 = (v4748 ^ v4726)
   t67 = (v4765 * v4713)
   t68 = (v4778 ^ v4776)
   t69 = (v4780 * v4776)
   t70 = (v4791 >> 0x3c)
   t71 = (v4800 >> 0x20)
   t72 = (v4802 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
   t73 = (v4809 ^ v4787)
   t74 = (v4816 * v4776)
   t75 = (v4823 ^ v4772)
   t76 = (v4834 ^ v4827)
   t77 = (v4845 ^ v4843)
   t78 = (v4847 * v4843)
   t79 = (v4858 >> 0x3c)
   t80 = (v4867 >> 0x20)
   t81 = (v4869 >> (zext<64>(extract<7:0>(v4860)) & 0x3f))
   t82 = (v4876 ^ v4854)
   t83 = (v4883 * v4843)
   t84 = (v4890 ^ v4772)
   t85 = (v4901 ^ v4894)
   t86 = (v4925 + v4265)
   t87 = (v4935 - v4927)
   t88 = (v4903 | v4836)
   t89 = concat(0x0, ((v4956 == 1) ? 0x1 : 0x0))
   t90 = (v4962 ^ v4960)
   t91 = (v4964 * v4960)
   t92 = (v4975 >> 0x3c)
   t93 = (v4984 >> 0x20)
   t94 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
   t95 = (v4993 ^ v4971)
   t96 = (v5007 * v4960)
   t97 = (v5014 ^ v4772)
   t98 = concat(0x0, ((v5040 == 1) ? 0x1 : 0x0))
   t99 = (v5048 ^ v5046)
  t100 = (v5050 * v5046)
  t101 = (v5061 >> 0x3c)
  t102 = (v5057 >> 0x20)
  t103 = (v5072 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
  t104 = (v5079 ^ v5063)
  t105 = (v5095 * v5046)
  t106 = (v5102 ^ v4772)
  t107 = (v5106 - v4265)
  t108 = (v5113 - v4494)
  t109 = (v5145 + v5137)
  t110 = (v4927 + v2805)
  t111 = (v5171 + v5163)
  t112 = (v5230 - v5223)
  t113 = (v5240 + v5232)
  t114 = (v5252 + v5314)
  t115 = (v5350 - v5352)
  t116 = (v5362 | v4186)
  t117 = (v5371 * v5364)
  t118 = (v5379 * v5364)
  t119 = (v5364 | v5391)
  t120 = (v5402 * v5354)
  t121 = (v5352 + v5409)
  t122 = (v5415 - v5409)
  t123 = (v5354 - v5409)
  t124 = (v5629 + v4215)
  t125 = (v5631 * v4186)
  t126 = (v5639 + v5647)
  t127 = (v5280 - v5655)
  t128 = (v5671 + v5663)
  t129 = (v5681 + v5655)
  t130 = (v5685 + v5693)
  t131 = (v5695 + 0xd2bc7)
  t132 = (v5763 + v5387)
  t133 = (v5387 - v5773)
  t134 = (v5794 + v5786)
  t135 = (v5373 + v5643)
  t136 = (v5808 + v5773)
  t137 = (v5832 + v5824)
  t138 = (v5834 + v5198)
  t139 = (v5326 + v5862)
  t140 = zext<?>(v5948)
  t141 = zext<?>(v6009)
  t142 = zext<?>(v6100)
  t143 = zext<?>(v6161)
  t144 = zext<?>(v6192)
  t145 = zext<?>(v6223)
  t146 = zext<?>(v6404)
  t147 = zext<?>(v6495)
  t148 = zext<?>(v6556)
  t149 = zext<?>(v6647)
  t150 = (v5868 + v5862)
  t151 = (v6670 & 0xfffffffffffffff0)
  t152 = (v6681 - 0x8)
  t153 = (v6700 + v6698)
  t154 = (v6721 + v6698)
  t155 = (v6702 + 0x140003dc3)
  t156 = (v6750 + v6742)
  t157 = (v6688 - 0x8)
  t158 = (v6762 - 0xa8)
  t159 = concat(0x0, (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0))
  t160 = (v6851 ^ v6816)
  t161 = (0xffffffffffffff58 + v6774)
  t162 = (v6862 - v6860)
  t163 = (v6853 + v6864)
  t164 = (v6880 + v6872)
  t165 = (v6882 * v6849)
  t166 = (v6944 ^ v6816)
  t167 = (v6955 + v6946)
  t168 = (v6973 ^ v6816)
  t169 = (v6982 + v6975)
  t170 = (v6992 - v6860)
  t171 = (v7005 * v6849)
  t172 = (v7028 ^ v6816)
  t173 = (v7037 - v6860)
  t174 = (v7050 + v7030)
  t175 = (v7066 + v7058)
  t176 = (v7068 * v6849)
  t177 = (v6810 - v6860)
  t178 = concat(0x1403cc6, ((v7103 == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, (((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0))
  t180 = (v7141 ^ v6816)
  t181 = (v7143 + v6864)
  t182 = (v7091 * v7128)
  t183 = (v7150 - v7158)
  t184 = (v7170 + v7162)
  t185 = (v7191 ^ v6816)
  t186 = (v7200 ^ v6816)
  t187 = (v7202 + v6814)
  t188 = (v7209 - v7193)
  t189 = (v7225 + v7217)
  t190 = (v7235 + v7193)
  t191 = (v7227 * v6849)
  t192 = (v7237 + v7247)
  t193 = (v7158 + v6860)
  t194 = (v7278 ^ v6816)
  t195 = (v6860 - v6812)
  t196 = (v7300 - v7280)
  t197 = (v7316 + v7308)
  t198 = concat(0x1403cc6, (((v7103 == 1) ? 0x1 : 0x0) | (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0)))
  t199 = zext<?>(v7347)
  t200 = (v7318 * v7348)
  t201 = (v7280 + v6812)
  t202 = (v7354 + v7350)
  t203 = (v7647 * v7333)
  t204 = concat(0x0, (((~(v7779) & ~(v7783)) == 1) ? 0x1 : 0x0))
  t205 = (v7791 ^ v7787)
  t206 = (v7793 * v7787)
  t207 = (v7804 >> 0x3c)
  t208 = (v7813 >> 0x20)
  t209 = (v7815 >> (zext<64>(extract<7:0>(v7806)) & 0x3f))
  t210 = (v7831 ^ v7829)
  t211 = (v7835 * v7829)
  t212 = (v7846 >> 0x3c)
  t213 = (v7855 >> 0x20)
  t214 = (v7857 >> (zext<64>(extract<7:0>(v7848)) & 0x3f))
  t215 = (v7822 ^ v7800)
  t216 = (v7871 * v7787)
  t217 = (v7864 ^ v7842)
  t218 = (v7882 * v7829)
  t219 = (v7889 ^ v7878)
  t220 = (v7900 ^ v7893)
  t221 = (v7911 ^ v7909)
  t222 = (v7913 * v7909)
  t223 = (v7924 >> 0x3c)
  t224 = (v7933 >> 0x20)
  t225 = (v7935 >> (zext<64>(extract<7:0>(v7926)) & 0x3f))
  t226 = (v7942 ^ v7920)
  t227 = (v7949 * v7909)
  t228 = (v7956 ^ v7878)
  t229 = (v7967 ^ v7960)
  t230 = zext<?>(v7976)
  t231 = zext<?>(v7979)
  t232 = (v8000 * v7980)
  t233 = (v7969 | v7902)
  t234 = concat(extract<63:8>(v8012), ((v8017 == 1) ? 0x1 : 0x0))
  t235 = (v8023 ^ v8021)
  t236 = (v8025 * v8021)
  t237 = (v8036 >> 0x3c)
  t238 = (v8045 >> 0x20)
  t239 = (v8047 >> (zext<64>(extract<7:0>(v8038)) & 0x3f))
  t240 = (v8054 ^ v8032)
  t241 = (v8074 * v8021)
  t242 = concat(0x0, ((((~(v7779) & ~(v7783)) == 1) ? 0x1 : 0x0) & ((v8017 == 1) ? 0x1 : 0x0)))
  t243 = (v8081 ^ v7878)
  t244 = concat(0x0, ((v8114 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v8125)
  t246 = (v8130 ^ v8128)
  t247 = (v8132 * v8128)
  t248 = (v8143 >> 0x3c)
  t249 = (v8152 >> 0x20)
  t250 = (v8154 >> (zext<64>(extract<7:0>(v8145)) & 0x3f))
  t251 = zext<?>(v8168)
  t252 = (v8161 ^ v8139)
  t253 = (v8187 * v8128)
  t254 = (v8194 ^ v7878)
  t255 = (v8224 - v8216)
  t256 = (v8234 + v8226)
  t257 = (v8236 * v8169)
  t258 = (v8244 + v8216)
  t259 = (v8258 ^ v8256)
  t260 = (v8260 * v8256)
  t261 = (v8271 >> 0x3c)
  t262 = (v8280 >> 0x20)
  t263 = (v8282 >> (zext<64>(extract<7:0>(v8273)) & 0x3f))
  t264 = (v8289 ^ v8267)
  t265 = (v8305 ^ v8303)
  t266 = (v8307 * v8303)
  t267 = (v8318 >> 0x3c)
  t268 = (v8327 >> 0x20)
  t269 = (v8329 >> (zext<64>(extract<7:0>(v8320)) & 0x3f))
  t270 = (v8296 * v8256)
  t271 = (v8336 ^ v8314)
  t272 = (v8347 * v8303)
  t273 = (v8343 ^ v8354)
  t274 = (v8367 ^ v8365)
  t275 = (v8369 * v8365)
  t276 = (v8380 >> 0x3c)
  t277 = (v8389 >> 0x20)
  t278 = (v8391 >> (zext<64>(extract<7:0>(v8382)) & 0x3f))
  t279 = (v8405 ^ v8358)
  t280 = (v8398 ^ v8376)
  t281 = (v8414 * v8365)
  t282 = (v8421 ^ v8354)
  t283 = (v8432 ^ v8425)
  t284 = zext<?>(v8443)
  t285 = concat(extract<63:8>(v8444), (extract<7:0>(v8441) & (((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0)))
  t286 = (v8455 - v8248)
  t287 = zext<?>(v8466)
  t288 = (v8457 * v8467)
  t289 = (v8434 | v8407)
  t290 = concat(extract<63:8>(v8484), ((v8489 == 1) ? 0x1 : 0x0))
  t291 = concat(extract<63:8>(v8484), (((v8489 == 1) ? 0x1 : 0x0) & (((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0)))
  t292 = (v8502 ^ v8500)
  t293 = (v8515 * v8500)
  t294 = (v8526 >> 0x3c)
  t295 = (v8535 >> 0x20)
  t296 = (v8537 >> (zext<64>(extract<7:0>(v8528)) & 0x3f))
  t297 = (v8544 ^ v8522)
  t298 = (v8551 * v8500)
  t299 = (v8558 ^ v8354)
  t300 = concat(0x0, ((v8584 == 1) ? 0x1 : 0x0))
  t301 = (v8592 ^ v8590)
  t302 = (v8594 * v8590)
  t303 = (v8605 >> 0x3c)
  t304 = (v8614 >> 0x20)
  t305 = (v8616 >> (zext<64>(extract<7:0>(v8607)) & 0x3f))
  t306 = zext<?>(v8631)
  t307 = zext<?>(v8634)
  t308 = (v8623 ^ v8601)
  t309 = (v8655 * v8590)
  t310 = (v8662 ^ v8354)
  t311 = (v8684 - v8248)
  t312 = (v8686 - v8480)
  t313 = (v8706 ^ v8702)
  t314 = (v8708 * v8702)
  t315 = (v8719 >> 0x3c)
  t316 = (v8728 >> 0x20)
  t317 = (v8730 >> (zext<64>(extract<7:0>(v8721)) & 0x3f))
  t318 = (v8744 + v8694)
  t319 = (v8737 ^ v8715)
  t320 = (v8754 * v8702)
  t321 = (v8767 ^ v8765)
  t322 = (v8769 * v8765)
  t323 = (v8780 >> 0x3c)
  t324 = (v8789 >> 0x20)
  t325 = (v8791 >> (zext<64>(extract<7:0>(v8782)) & 0x3f))
  t326 = (v8798 ^ v8776)
  t327 = (v8805 * v8765)
  t328 = (v8812 ^ v8761)
  t329 = (v8823 ^ v8816)
  t330 = (v8834 ^ v8832)
  t331 = (v8836 * v8832)
  t332 = (v8847 >> 0x3c)
  t333 = (v8856 >> 0x20)
  t334 = (v8858 >> (zext<64>(extract<7:0>(v8849)) & 0x3f))
  t335 = (v8865 ^ v8843)
  t336 = (v8872 * v8832)
  t337 = (v8879 ^ v8761)
  t338 = (v8890 ^ v8883)
  t339 = (v8746 * v8642)
  t340 = zext<?>(v8905)
  t341 = concat(extract<63:8>(v8906), ((((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8441)))
  t342 = (v8480 + v8899)
  t343 = (v8915 + v8248)
  t344 = (v8925 - v8917)
  t345 = zext<?>(v8936)
  t346 = (v8927 * v8937)
  t347 = (v8892 | v8825)
  t348 = concat(extract<63:8>(v8642), ((v8948 == 1) ? 0x1 : 0x0))
  t349 = (v8954 ^ v8952)
  t350 = (v8956 * v8952)
  t351 = (v8967 >> 0x3c)
  t352 = (v8976 >> 0x20)
  t353 = (v8978 >> (zext<64>(extract<7:0>(v8969)) & 0x3f))
  t354 = concat(extract<63:8>(v8642), (((v8948 == 1) ? 0x1 : 0x0) & (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0)))
  t355 = (v8985 ^ v8963)
  t356 = (v8999 * v8952)
  t357 = (v9006 ^ v8761)
  t358 = concat(0x0, ((v9032 == 1) ? 0x1 : 0x0))
  t359 = (v9040 ^ v9038)
  t360 = (v9042 * v9038)
  t361 = (v9053 >> 0x3c)
  t362 = (v9049 >> 0x20)
  t363 = (v9064 >> (zext<64>(extract<7:0>(v9057)) & 0x3f))
  t364 = zext<?>(v9079)
  t365 = zext<?>(v9082)
  t366 = (v9071 ^ v9055)
  t367 = (v9090 * v9038)
  t368 = (v9097 ^ v8761)
  t369 = (v9101 - v8248)
  t370 = (v9108 - v8480)
  t371 = (v9116 - v8899)
  t372 = (v9124 - v8939)
  t373 = (v9140 + v9132)
  t374 = (v8917 + v6784)
  t375 = (v9150 + v8939)
  t376 = (v9166 + v9158)
  t377 = (v9142 * v9083)
  t378 = (v9168 + v9176)
  t379 = (v9214 ^ v9216)
  t380 = (v9225 - v9218)
  t381 = (v9235 + v9227)
  t382 = (v9245 + v9218)
  t383 = (v9255 ^ v9216)
  t384 = (v9264 ^ v9216)
  t385 = (v9273 ^ v9216)
  t386 = zext<?>(v9282)
  t387 = concat(extract<63:8>(v9283), ~(extract<7:0>(v9216)))
  t388 = concat(extract<63:8>(v9283), (~(extract<7:0>(v9216)) | ((v6822 == 1) ? 0x1 : 0x0)))
  t389 = zext<?>(v9295)
  t390 = zext<?>(v9298)
  t391 = (v9299 | v9180)
  t392 = (v9237 * v9306)
  t393 = (v9247 + v9313)
  t394 = (v9361 | v8169)
  t395 = (v9370 * v9363)
  t396 = (v9378 * v9363)
  t397 = (v9363 | v9390)
  t398 = (v9392 | v9399)
  t399 = (v9401 * v9353)
  t400 = (v9414 - v9408)
  t401 = (v9353 - v9408)
  t402 = (v9430 * v8937)
  t403 = (v9422 + v9448)
  t404 = (v9446 - v9448)
  t405 = (v9460 * v9468)
  t406 = (v9470 + v9452)
  t407 = (v9497 - v9257)
  t408 = (v9515 + v9513)
  t409 = (v9517 * v9306)
  t410 = (v9257 + v9495)
  t411 = (v9537 + v9529)
  t412 = (v9539 + v9525)
  t413 = (v9566 - v9266)
  t414 = (v9576 + v9568)
  t415 = (v9586 + v9266)
  t416 = (v9390 | v9399)
  t417 = (v9578 * v9596)
  t418 = (v9588 + v9603)
  t419 = (v9628 + v8198)
  t420 = (v9630 * v8169)
  t421 = (v9644 + v9642)
  t422 = (v9638 + v9646)
  t423 = (v9275 - v9654)
  t424 = (v9670 + v9662)
  t425 = (v9672 * v9607)
  t426 = (v9680 + v9654)
  t427 = (v9684 + v9692)
  t428 = (v9694 + 0xd2bc7)
  t429 = (v9721 + v8666)
  t430 = (v9723 * v9399)
  t431 = (v9646 + v9692)
  t432 = (v9735 + v9731)
  t433 = (v9762 + v9386)
  t434 = (v9764 * v9607)
  t435 = (v9776 | v8937)
  t436 = (v9386 - v9772)
  t437 = (v9793 + v9785)
  t438 = (v9795 * v9778)
  t439 = (v9372 + v9642)
  t440 = (v9807 + v9772)
  t441 = (v9815 + v9803)
  t442 = (v9831 + v9823)
  t443 = (v9833 + v9193)
  t444 = (v6776 + 0xa8)
  t445 = (v9849 + 0x8)
  t446 = (v9861 - 0x8)
  t447 = (v9863 + 0x8)
  t448 = (0x1c0 + v9938)
  t449 = (v9939 + 0x8)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2050)
  t458 = extract<55:48>(v2050)
  t459 = extract<47:40>(v2050)
  t460 = extract<39:32>(v2050)
  t461 = extract<31:24>(v2050)
  t462 = extract<23:16>(v2050)
  t463 = extract<15:8>(v2050)
  t464 = extract<63:56>(v2054)
  t465 = extract<55:48>(v2054)
  t466 = extract<47:40>(v2054)
  t467 = extract<39:32>(v2054)
  t468 = extract<31:24>(v2054)
  t469 = extract<23:16>(v2054)
  t470 = extract<15:8>(v2054)
  t471 = extract<63:56>(v2058)
  t472 = extract<55:48>(v2058)
  t473 = extract<47:40>(v2058)
  t474 = extract<39:32>(v2058)
  t475 = extract<31:24>(v2058)
  t476 = extract<23:16>(v2058)
  t477 = extract<15:8>(v2058)
  t478 = extract<63:56>(v2056)
  t479 = extract<55:48>(v2056)
  t480 = extract<47:40>(v2056)
  t481 = extract<39:32>(v2056)
  t482 = extract<31:24>(v2056)
  t483 = extract<23:16>(v2056)
  t484 = extract<15:8>(v2056)
  t485 = extract<63:56>(v2051)
  t486 = extract<55:48>(v2051)
  t487 = extract<47:40>(v2051)
  t488 = extract<39:32>(v2051)
  t489 = extract<31:24>(v2051)
  t490 = extract<23:16>(v2051)
  t491 = extract<15:8>(v2051)
  t492 = extract<63:56>(v2053)
  t493 = extract<55:48>(v2053)
  t494 = extract<47:40>(v2053)
  t495 = extract<39:32>(v2053)
  t496 = extract<31:24>(v2053)
  t497 = extract<23:16>(v2053)
  t498 = extract<15:8>(v2053)
  t499 = extract<63:56>(v2055)
  t500 = extract<55:48>(v2055)
  t501 = extract<47:40>(v2055)
  t502 = extract<39:32>(v2055)
  t503 = extract<31:24>(v2055)
  t504 = extract<23:16>(v2055)
  t505 = extract<15:8>(v2055)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v2403)
  t514 = extract<55:48>(v2403)
  t515 = extract<47:40>(v2403)
  t516 = extract<39:32>(v2403)
  t517 = extract<31:24>(v2403)
  t518 = extract<23:16>(v2403)
  t519 = extract<15:8>(v2403)
  t520 = extract<63:56>(v2059)
  t521 = extract<55:48>(v2059)
  t522 = extract<47:40>(v2059)
  t523 = extract<39:32>(v2059)
  t524 = extract<31:24>(v2059)
  t525 = extract<23:16>(v2059)
  t526 = extract<15:8>(v2059)
  t527 = extract<63:56>(v2049)
  t528 = extract<55:48>(v2049)
  t529 = extract<47:40>(v2049)
  t530 = extract<39:32>(v2049)
  t531 = extract<31:24>(v2049)
  t532 = extract<23:16>(v2049)
  t533 = extract<15:8>(v2049)
  t534 = extract<63:56>(v2818)
  t535 = extract<55:48>(v2818)
  t536 = extract<47:40>(v2818)
  t537 = extract<39:32>(v2818)
  t538 = extract<31:24>(v2818)
  t539 = extract<23:16>(v2818)
  t540 = extract<15:8>(v2818)
  t541 = extract<63:56>(v2928)
  t542 = extract<55:48>(v2928)
  t543 = extract<47:40>(v2928)
  t544 = extract<39:32>(v2928)
  t545 = extract<31:24>(v2928)
  t546 = extract<23:16>(v2928)
  t547 = extract<15:8>(v2928)
  t548 = extract<63:56>(v2831)
  t549 = extract<55:48>(v2831)
  t550 = extract<47:40>(v2831)
  t551 = extract<39:32>(v2831)
  t552 = extract<31:24>(v2831)
  t553 = extract<23:16>(v2831)
  t554 = extract<15:8>(v2831)
  t555 = extract<63:56>(v3193)
  t556 = extract<55:48>(v3193)
  t557 = extract<47:40>(v3193)
  t558 = extract<39:32>(v3193)
  t559 = extract<31:24>(v3193)
  t560 = extract<23:16>(v3193)
  t561 = extract<15:8>(v3193)
  t562 = (v4109 - v4116)
  t563 = (0x1 & ((v4034 == 1) ? 0x1 : 0x0))
  t564 = zext<?>(v4141)
  t565 = (extract<31:0>(v4139) & v4142)
  t566 = extract<63:56>(v4186)
  t567 = extract<55:48>(v4186)
  t568 = extract<47:40>(v4186)
  t569 = extract<39:32>(v4186)
  t570 = extract<31:24>(v4185)
  t571 = extract<23:16>(v4185)
  t572 = extract<15:8>(v4185)
  t573 = extract<63:56>(v4215)
  t574 = extract<55:48>(v4215)
  t575 = extract<47:40>(v4215)
  t576 = extract<39:32>(v4215)
  t577 = extract<31:24>(v4215)
  t578 = extract<23:16>(v4215)
  t579 = extract<15:8>(v4215)
  t580 = (v5018 - v5025)
  t581 = extract<63:56>(v5198)
  t582 = extract<55:48>(v5198)
  t583 = extract<47:40>(v5198)
  t584 = extract<39:32>(v5198)
  t585 = extract<31:24>(v5198)
  t586 = extract<23:16>(v5198)
  t587 = extract<15:8>(v5198)
  t588 = extract<63:56>(v5206)
  t589 = extract<55:48>(v5206)
  t590 = extract<47:40>(v5206)
  t591 = extract<39:32>(v5206)
  t592 = extract<31:24>(v5206)
  t593 = extract<23:16>(v5206)
  t594 = extract<15:8>(v5206)
  t595 = extract<63:56>(v5318)
  t596 = extract<55:48>(v5318)
  t597 = extract<47:40>(v5318)
  t598 = extract<39:32>(v5318)
  t599 = extract<31:24>(v5318)
  t600 = extract<23:16>(v5318)
  t601 = extract<15:8>(v5318)
  t602 = extract<63:56>(v5475)
  t603 = extract<55:48>(v5475)
  t604 = extract<47:40>(v5475)
  t605 = extract<39:32>(v5475)
  t606 = extract<31:24>(v5475)
  t607 = extract<23:16>(v5475)
  t608 = extract<15:8>(v5475)
  t609 = extract<63:56>(v5703)
  t610 = extract<55:48>(v5703)
  t611 = extract<47:40>(v5703)
  t612 = extract<39:32>(v5703)
  t613 = extract<31:24>(v5703)
  t614 = extract<23:16>(v5703)
  t615 = extract<15:8>(v5703)
  t616 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t617 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t618 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t619 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t620 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5557, v5558, v5559, v5560, v5561, v5562, v5563, v5564)
  t621 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t622 = concat(v5484, v5485, v5486, v5487, v5488, v5489, v5490, v5491, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t623 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t624 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t625 = concat(v5340, v5341, v5342, v5343, v5344, v5345, v5346, v5347, v5329, v5330, v5331, v5332, v5333, v5334, v5335, v5336)
  t626 = extract<63:56>(v6702)
  t627 = extract<55:48>(v6702)
  t628 = extract<47:40>(v6702)
  t629 = extract<39:32>(v6702)
  t630 = extract<31:24>(v6702)
  t631 = extract<23:16>(v6702)
  t632 = extract<15:8>(v6702)
  t633 = extract<63:56>(v6723)
  t634 = extract<55:48>(v6723)
  t635 = extract<47:40>(v6723)
  t636 = extract<39:32>(v6723)
  t637 = extract<31:24>(v6723)
  t638 = extract<23:16>(v6723)
  t639 = extract<15:8>(v6723)
  t640 = extract<63:56>(v5858)
  t641 = extract<55:48>(v5858)
  t642 = extract<47:40>(v5858)
  t643 = extract<39:32>(v5858)
  t644 = extract<31:24>(v5858)
  t645 = extract<23:16>(v5858)
  t646 = extract<15:8>(v5858)
  t647 = extract<63:56>(v6784)
  t648 = extract<55:48>(v6784)
  t649 = extract<47:40>(v6784)
  t650 = extract<39:32>(v6784)
  t651 = extract<31:24>(v6784)
  t652 = extract<23:16>(v6784)
  t653 = extract<15:8>(v6784)
  t654 = extract<63:56>(v6797)
  t655 = extract<55:48>(v6797)
  t656 = extract<47:40>(v6797)
  t657 = extract<39:32>(v6797)
  t658 = extract<31:24>(v6797)
  t659 = extract<23:16>(v6797)
  t660 = extract<15:8>(v6797)
  t661 = (v6816 - v6818)
  t662 = ((v6822 == 1) ? 0x1 : 0x0)
  t663 = (v6816 - v6832)
  t664 = extract<63:56>(v6907)
  t665 = extract<55:48>(v6907)
  t666 = extract<47:40>(v6907)
  t667 = extract<39:32>(v6907)
  t668 = extract<31:24>(v6907)
  t669 = extract<23:16>(v6907)
  t670 = extract<15:8>(v6907)
  t671 = extract<63:56>(v6810)
  t672 = extract<55:48>(v6810)
  t673 = extract<47:40>(v6810)
  t674 = extract<39:32>(v6810)
  t675 = extract<31:24>(v6810)
  t676 = extract<23:16>(v6810)
  t677 = extract<15:8>(v6810)
  t678 = extract<63:56>(v6971)
  t679 = extract<55:48>(v6971)
  t680 = extract<47:40>(v6971)
  t681 = extract<39:32>(v6971)
  t682 = extract<31:24>(v6971)
  t683 = extract<23:16>(v6971)
  t684 = extract<15:8>(v6971)
  t685 = extract<63:56>(v6984)
  t686 = extract<55:48>(v6984)
  t687 = extract<47:40>(v6984)
  t688 = extract<39:32>(v6984)
  t689 = extract<31:24>(v6984)
  t690 = extract<23:16>(v6984)
  t691 = extract<15:8>(v6984)
  t692 = (v6816 - v7099)
  t693 = (v6816 - v7111)
  t694 = extract<63:56>(v7172)
  t695 = extract<55:48>(v7172)
  t696 = extract<47:40>(v7172)
  t697 = extract<39:32>(v7172)
  t698 = extract<31:24>(v7172)
  t699 = extract<23:16>(v7172)
  t700 = extract<15:8>(v7172)
  t701 = extract<63:56>(v7251)
  t702 = extract<55:48>(v7251)
  t703 = extract<47:40>(v7251)
  t704 = extract<39:32>(v7251)
  t705 = extract<31:24>(v7251)
  t706 = extract<23:16>(v7251)
  t707 = extract<15:8>(v7251)
  t708 = (((v7103 == 1) ? 0x1 : 0x0) | (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0))
  t709 = zext<?>(v7346)
  t710 = extract<63:56>(v6679)
  t711 = extract<55:48>(v6679)
  t712 = extract<47:40>(v6679)
  t713 = extract<39:32>(v6679)
  t714 = extract<31:24>(v6679)
  t715 = extract<23:16>(v6679)
  t716 = extract<15:8>(v6679)
  t717 = extract<63:56>(v7287)
  t718 = extract<55:48>(v7287)
  t719 = extract<47:40>(v7287)
  t720 = extract<39:32>(v7287)
  t721 = extract<31:24>(v7287)
  t722 = extract<23:16>(v7287)
  t723 = extract<15:8>(v7287)
  t724 = (v7287 - v7757)
  t725 = extract<31:0>(v7287)
  t726 = (v7976 & extract<31:0>(v7785))
  t727 = extract<63:56>(v7980)
  t728 = extract<55:48>(v7980)
  t729 = extract<47:40>(v7980)
  t730 = extract<39:32>(v7980)
  t731 = extract<31:24>(v7979)
  t732 = extract<23:16>(v7979)
  t733 = extract<15:8>(v7979)
  t734 = extract<63:56>(v8061)
  t735 = extract<55:48>(v8061)
  t736 = extract<47:40>(v8061)
  t737 = extract<39:32>(v8061)
  t738 = extract<31:24>(v8061)
  t739 = extract<23:16>(v8061)
  t740 = extract<15:8>(v8061)
  t741 = (v8092 - v8099)
  t742 = ((((~(v7779) & ~(v7783)) == 1) ? 0x1 : 0x0) & ((v8017 == 1) ? 0x1 : 0x0))
  t743 = zext<?>(v8124)
  t744 = (extract<31:0>(v8122) & v8125)
  t745 = extract<63:56>(v8169)
  t746 = extract<55:48>(v8169)
  t747 = extract<47:40>(v8169)
  t748 = extract<39:32>(v8169)
  t749 = extract<31:24>(v8168)
  t750 = extract<23:16>(v8168)
  t751 = extract<15:8>(v8168)
  t752 = extract<63:56>(v8198)
  t753 = extract<55:48>(v8198)
  t754 = extract<47:40>(v8198)
  t755 = extract<39:32>(v8198)
  t756 = extract<31:24>(v8198)
  t757 = extract<23:16>(v8198)
  t758 = extract<15:8>(v8198)
  t759 = extract<31:0>(v8441)
  t760 = (extract<7:0>(v8441) & (((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0))
  t761 = zext<?>(v8465)
  t762 = extract<63:56>(v8467)
  t763 = extract<55:48>(v8467)
  t764 = extract<47:40>(v8467)
  t765 = extract<39:32>(v8467)
  t766 = extract<31:24>(v8466)
  t767 = extract<23:16>(v8466)
  t768 = extract<15:8>(v8466)
  t769 = extract<63:56>(v8118)
  t770 = extract<55:48>(v8118)
  t771 = extract<47:40>(v8118)
  t772 = extract<39:32>(v8118)
  t773 = extract<31:24>(v8118)
  t774 = extract<23:16>(v8118)
  t775 = extract<15:8>(v8118)
  t776 = (v8562 - v8569)
  t777 = (((v8489 == 1) ? 0x1 : 0x0) & (((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0))
  t778 = zext<?>(v8630)
  t779 = (extract<31:0>(v8588) & v8631)
  t780 = extract<63:56>(v8635)
  t781 = extract<55:48>(v8635)
  t782 = extract<47:40>(v8635)
  t783 = extract<39:32>(v8635)
  t784 = extract<31:24>(v8634)
  t785 = extract<23:16>(v8634)
  t786 = extract<15:8>(v8634)
  t787 = extract<63:56>(v8666)
  t788 = extract<55:48>(v8666)
  t789 = extract<47:40>(v8666)
  t790 = extract<39:32>(v8666)
  t791 = extract<31:24>(v8666)
  t792 = extract<23:16>(v8666)
  t793 = extract<15:8>(v8666)
  t794 = extract<31:0>(v8903)
  t795 = ((((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8441))
  t796 = zext<?>(v8935)
  t797 = (v9010 - v9017)
  t798 = (((v8948 == 1) ? 0x1 : 0x0) & (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0))
  t799 = zext<?>(v9078)
  t800 = (extract<31:0>(v9036) & v9079)
  t801 = extract<63:56>(v9083)
  t802 = extract<55:48>(v9083)
  t803 = extract<47:40>(v9083)
  t804 = extract<39:32>(v9083)
  t805 = extract<31:24>(v9082)
  t806 = extract<23:16>(v9082)
  t807 = extract<15:8>(v9082)
  t808 = extract<63:56>(v9193)
  t809 = extract<55:48>(v9193)
  t810 = extract<47:40>(v9193)
  t811 = extract<39:32>(v9193)
  t812 = extract<31:24>(v9193)
  t813 = extract<23:16>(v9193)
  t814 = extract<15:8>(v9193)
  t815 = extract<31:0>(v9216)
  t816 = (~(extract<7:0>(v9216)) | ((v6822 == 1) ? 0x1 : 0x0))
  t817 = zext<?>(v9294)
  t818 = (v9295 & 0x1)
  t819 = extract<63:56>(v9201)
  t820 = extract<55:48>(v9201)
  t821 = extract<47:40>(v9201)
  t822 = extract<39:32>(v9201)
  t823 = extract<31:24>(v9201)
  t824 = extract<23:16>(v9201)
  t825 = extract<15:8>(v9201)
  t826 = extract<63:56>(v9317)
  t827 = extract<55:48>(v9317)
  t828 = extract<47:40>(v9317)
  t829 = extract<39:32>(v9317)
  t830 = extract<31:24>(v9317)
  t831 = extract<23:16>(v9317)
  t832 = extract<15:8>(v9317)
  t833 = extract<63:56>(v9474)
  t834 = extract<55:48>(v9474)
  t835 = extract<47:40>(v9474)
  t836 = extract<39:32>(v9474)
  t837 = extract<31:24>(v9474)
  t838 = extract<23:16>(v9474)
  t839 = extract<15:8>(v9474)
  t840 = extract<63:56>(v9547)
  t841 = extract<55:48>(v9547)
  t842 = extract<47:40>(v9547)
  t843 = extract<39:32>(v9547)
  t844 = extract<31:24>(v9547)
  t845 = extract<23:16>(v9547)
  t846 = extract<15:8>(v9547)
  t847 = extract<63:56>(v9609)
  t848 = extract<55:48>(v9609)
  t849 = extract<47:40>(v9609)
  t850 = extract<39:32>(v9609)
  t851 = extract<31:24>(v9609)
  t852 = extract<23:16>(v9609)
  t853 = extract<15:8>(v9609)
  t854 = extract<63:56>(v9702)
  t855 = extract<55:48>(v9702)
  t856 = extract<47:40>(v9702)
  t857 = extract<39:32>(v9702)
  t858 = extract<31:24>(v9702)
  t859 = extract<23:16>(v9702)
  t860 = extract<15:8>(v9702)
  t861 = extract<63:56>(v9743)
  t862 = extract<55:48>(v9743)
  t863 = extract<47:40>(v9743)
  t864 = extract<39:32>(v9743)
  t865 = extract<31:24>(v9743)
  t866 = extract<23:16>(v9743)
  t867 = extract<15:8>(v9743)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f65cf3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e39190: mov rbp, rsp
    rbp = v2783;

    // 0x140e3919a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e391a2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e391ab: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x140e391b3: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140e391bb: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140e391c3: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x140e39204: mov rdx, r11
    rdx = v2833;

    // 0x140e3921a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140e3922d: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140e39239: mov r13, qword ptr [r12 + 0x198]
    r13 = v2729;

    // 0x140e39269: mov r8, rsi
    r8 = v2984;

    // 0x140e39286: mov rax, r8
    rax = v2992;

    // 0x140e392a8: mov rsi, rdi
    rsi = v2835;

    // 0x140e392cd: sub r15, rcx
    r15 = t1;

    // 0x140e392dd: setb bl
    rbx = t2;

    // 0x140e39306: imul r15, rax
    r15 = v3112;

    // 0x140e3930a: sub rsi, r15
    rsi = t3;

    // 0x140e39317: add rax, rsi
    rax = t4;

    // 0x140e39358: mov rax, r10
    rax = v2870;

    // 0x140e3935f: add rsi, r9
    rsi = v3268;

    // 0x140e39366: add r15, rcx
    r15 = t5;

    // 0x140e39376: mov rdi, r14
    rdi = v2837;

    // 0x140e39390: or bl, al
    rbx = t2;

    // 0x140e39392: mov rsi, r10
    rsi = v2870;

    // 0x140e393a3: add r8, rdx
    r8 = v3373;

    // 0x140e393b0: mov rax, r13
    rax = v2941;

    // 0x140e393b3: mov r10, r13
    r10 = v2941;

    // 0x140e393bd: mov rcx, r10
    rcx = v3402;

    // 0x140e393c4: mov rdx, r10
    rdx = v3402;

    // 0x140e393df: mov r12, r13
    r12 = v2941;

    // 0x140e393e9: mov rcx, r12
    rcx = v3460;

    // 0x140e393f0: mov rbx, r12
    rbx = v3460;

    // 0x140e393f7: shr rbx, cl
    rbx = v3475;

    // 0x140e39412: mov r12, r13
    r12 = v2941;

    // 0x140e3941c: mov rcx, r12
    rcx = v3522;

    // 0x140e39423: mov r13, r12
    r13 = v3522;

    // 0x140e3945b: mov r12, rax
    r12 = v3391;

    // 0x140e39469: mov rcx, r12
    rcx = v3610;

    // 0x140e39470: mov r13, r12
    r13 = v3610;

    // 0x140e39491: mov r14, qword ptr [rbp - 0x28]
    r14 = v3193;

    // 0x140e394ab: mov r12, rax
    r12 = v3391;

    // 0x140e394b5: mov rcx, r12
    rcx = v3699;

    // 0x140e394bc: mov r13, r12
    r13 = v3699;

    // 0x140e3950b: mov rax, qword ptr [rbp - 0x40]
    rax = v2818;

    // 0x140e3950f: mov r12, rax
    r12 = v3808;

    // 0x140e39512: xor r12, r10
    r12 = t6;

    // 0x140e39515: imul r12, r10
    r12 = t7;

    // 0x140e39519: mov rcx, r12
    rcx = v3819;

    // 0x140e3951c: shr rcx, 0x3c
    rcx = t8;

    // 0x140e39520: mov rsi, r12
    rsi = v3819;

    // 0x140e39523: shr rsi, 0x20
    rsi = t9;

    // 0x140e39527: shr rsi, cl
    rsi = t10;

    // 0x140e39534: mov rdx, rax
    rdx = v3808;

    // 0x140e39537: mov r11, rax
    r11 = v3808;

    // 0x140e3953a: xor rdx, r13
    rdx = t11;

    // 0x140e3953d: imul rdx, r13
    rdx = t12;

    // 0x140e39541: mov rcx, rdx
    rcx = v3861;

    // 0x140e39544: shr rcx, 0x3c
    rcx = t13;

    // 0x140e39548: mov rax, rdx
    rax = v3861;

    // 0x140e3954b: shr rax, 0x20
    rax = t14;

    // 0x140e3954f: shr rax, cl
    rax = t15;

    // 0x140e39552: xor rsi, r12
    rsi = t16;

    // 0x140e39555: imul rsi, r10
    rsi = t17;

    // 0x140e39559: xor rax, rdx
    rax = t18;

    // 0x140e3955c: imul rax, r13
    rax = t19;

    // 0x140e39560: xor rax, rsi
    rax = t20;

    // 0x140e3956d: xor r12, rax
    r12 = t21;

    // 0x140e3957a: mov rdx, r11
    rdx = v3852;

    // 0x140e3957d: xor rdx, rax
    rdx = t22;

    // 0x140e39580: imul rdx, rax
    rdx = t23;

    // 0x140e39584: mov rcx, rdx
    rcx = v3939;

    // 0x140e39587: shr rcx, 0x3c
    rcx = t24;

    // 0x140e3958b: mov r10, rdx
    r10 = v3939;

    // 0x140e3958e: shr r10, 0x20
    r10 = t25;

    // 0x140e39592: shr r10, cl
    r10 = t26;

    // 0x140e39595: xor r10, rdx
    r10 = t27;

    // 0x140e39598: imul r10, rax
    r10 = t28;

    // 0x140e3959c: xor r10, rsi
    r10 = t29;

    // 0x140e395a9: xor rax, r10
    rax = t30;

    // 0x140e395be: sub r10, r9
    r10 = v4015;

    // 0x140e395c1: imul r10, rcx
    r10 = v4017;

    // 0x140e395c5: or rax, r12
    rax = t31;

    // 0x140e395c8: sete al
    rax = t32;

    // 0x140e395d5: mov r12, r11
    r12 = v3852;

    // 0x140e395d8: xor r12, rdx
    r12 = t33;

    // 0x140e395db: imul r12, rdx
    r12 = t34;

    // 0x140e395df: mov rcx, r12
    rcx = v4049;

    // 0x140e395e2: shr rcx, 0x3c
    rcx = t35;

    // 0x140e395e6: mov r13, r12
    r13 = v4049;

    // 0x140e395e9: shr r13, 0x20
    r13 = t36;

    // 0x140e395ed: shr r13, cl
    r13 = t37;

    // 0x140e395f0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3272;

    // 0x140e395f8: xor r13, r12
    r13 = t38;

    // 0x140e395fb: imul r13, rdx
    r13 = t39;

    // 0x140e395ff: and bl, al
    rbx = t40;

    // 0x140e39601: xor r13, rsi
    r13 = t41;

    // 0x140e39621: sete cl
    rcx = t42;

    // 0x140e39624: mov r8, rcx
    r8 = v4137;

    // 0x140e39627: movzx eax, bl
    rax = t43;

    // 0x140e39634: mov rdi, r11
    rdi = v3852;

    // 0x140e39637: xor rdi, rdx
    rdi = t44;

    // 0x140e3963a: imul rdi, rdx
    rdi = t45;

    // 0x140e3963e: mov rcx, rdi
    rcx = v4156;

    // 0x140e39641: shr rcx, 0x3c
    rcx = t46;

    // 0x140e39645: mov r11, rdi
    r11 = v4156;

    // 0x140e39648: shr r11, 0x20
    r11 = t47;

    // 0x140e3964c: shr r11, cl
    r11 = t48;

    // 0x140e3964f: and r8d, eax
    r8 = t49;

    // 0x140e39656: xor r11, rdi
    r11 = t50;

    // 0x140e39659: imul r11, rdx
    r11 = t51;

    // 0x140e3965d: xor r11, rsi
    r11 = t52;

    // 0x140e39664: add r10, r9
    r10 = v4025;

    // 0x140e39667: mov rax, r11
    rax = v4215;

    // 0x140e3966a: sub rax, r10
    rax = t53;

    // 0x140e39677: add r11, rax
    r11 = t54;

    // 0x140e3967a: imul r11, r8
    r11 = t55;

    // 0x140e3967e: add r11, r10
    r11 = t56;

    // 0x140e3968b: mov rax, r15
    rax = v4135;

    // 0x140e3968e: xor rax, rsi
    rax = v4273;

    // 0x140e39695: mov rcx, rax
    rcx = v4284;

    // 0x140e3969c: mov rdx, rax
    rdx = v4284;

    // 0x140e396a3: shr rdx, cl
    rdx = v4299;

    // 0x140e396b3: mov r9, r15
    r9 = v4135;

    // 0x140e396b6: xor r9, rdi
    r9 = v4320;

    // 0x140e396bd: mov rcx, r9
    rcx = v4331;

    // 0x140e396c4: mov rax, r9
    rax = v4331;

    // 0x140e396e6: mov rdi, r15
    rdi = v4135;

    // 0x140e396e9: xor rdi, rsi
    rdi = v4382;

    // 0x140e396f0: mov rcx, rdi
    rcx = v4393;

    // 0x140e396f7: mov r9, rdi
    r9 = v4393;

    // 0x140e39725: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3308;

    // 0x140e3972b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3149;

    // 0x140e3973c: sub r14, r11
    r14 = t57;

    // 0x140e39747: imul r14, rsi
    r14 = v4473;

    // 0x140e3975e: mov rdi, r15
    rdi = v4135;

    // 0x140e39765: xor rdi, rsi
    rdi = v4514;

    // 0x140e3976c: mov rcx, rdi
    rcx = v4536;

    // 0x140e39773: mov r9, rdi
    r9 = v4536;

    // 0x140e3979a: mov r9, rsi
    r9 = v4600;

    // 0x140e397a7: mov rdi, r15
    rdi = v4135;

    // 0x140e397aa: xor rdi, rsi
    rdi = v4604;

    // 0x140e397b1: mov rcx, rdi
    rcx = v4615;

    // 0x140e397b8: mov r8, rdi
    r8 = v4615;

    // 0x140e397c8: mov r13, r9
    r13 = v4646;

    // 0x140e397dd: mov rdx, r8
    rdx = v4677;

    // 0x140e397e0: sub rdx, r11
    rdx = t58;

    // 0x140e397e3: sub rdx, r14
    rdx = t59;

    // 0x140e397f0: mov r12, qword ptr [rbp - 0x30]
    r12 = v2928;

    // 0x140e397f4: mov r9, r12
    r9 = v4715;

    // 0x140e397f7: xor r9, rsi
    r9 = t60;

    // 0x140e397fa: imul r9, rsi
    r9 = t61;

    // 0x140e397fe: mov rcx, r9
    rcx = v4726;

    // 0x140e39801: shr rcx, 0x3c
    rcx = t62;

    // 0x140e39805: mov rdi, r9
    rdi = v4726;

    // 0x140e39808: shr rdi, 0x20
    rdi = t63;

    // 0x140e3980c: shr rdi, cl
    rdi = t64;

    // 0x140e39819: add r10, rdx
    r10 = t65;

    // 0x140e3981c: xor rdi, r9
    rdi = t66;

    // 0x140e3981f: imul rdi, rsi
    rdi = t67;

    // 0x140e3982d: mov rsi, r12
    rsi = v4715;

    // 0x140e39830: xor rsi, rdx
    rsi = t68;

    // 0x140e39833: imul rsi, rdx
    rsi = t69;

    // 0x140e39837: mov rcx, rsi
    rcx = v4787;

    // 0x140e3983a: shr rcx, 0x3c
    rcx = t70;

    // 0x140e3983e: mov r15, rsi
    r15 = v4787;

    // 0x140e39841: shr r15, 0x20
    r15 = t71;

    // 0x140e39845: shr r15, cl
    r15 = t72;

    // 0x140e39848: xor r15, rsi
    r15 = t73;

    // 0x140e3984b: imul r15, rdx
    r15 = t74;

    // 0x140e3984f: xor r15, rdi
    r15 = t75;

    // 0x140e3985c: xor r9, r15
    r9 = t76;

    // 0x140e39869: mov rsi, r12
    rsi = v4715;

    // 0x140e3986c: xor rsi, rdx
    rsi = t77;

    // 0x140e3986f: imul rsi, rdx
    rsi = t78;

    // 0x140e39873: mov rcx, rsi
    rcx = v4854;

    // 0x140e39876: shr rcx, 0x3c
    rcx = t79;

    // 0x140e3987a: mov r15, rsi
    r15 = v4854;

    // 0x140e3987d: shr r15, 0x20
    r15 = t80;

    // 0x140e39881: shr r15, cl
    r15 = t81;

    // 0x140e39884: xor r15, rsi
    r15 = t82;

    // 0x140e39887: imul r15, rdx
    r15 = t83;

    // 0x140e3988b: xor r15, rdi
    r15 = t84;

    // 0x140e39898: xor rcx, r15
    rcx = t85;

    // 0x140e3989f: mov r8, qword ptr [rbp - 0x20]
    r8 = v2870;

    // 0x140e398a9: lea rdx, [r14 + r10]
    rdx = v4494;

    // 0x140e398ad: add rdx, r11
    rdx = t86;

    // 0x140e398ba: sub rsi, rdx
    rsi = t87;

    // 0x140e398c5: or rcx, r9
    rcx = t88;

    // 0x140e398c8: sete r13b
    r13 = t89;

    // 0x140e398d6: mov rax, r12
    rax = v4715;

    // 0x140e398d9: xor rax, r9
    rax = t90;

    // 0x140e398dc: imul rax, r9
    rax = t91;

    // 0x140e398e0: mov rcx, rax
    rcx = v4971;

    // 0x140e398e3: shr rcx, 0x3c
    rcx = t92;

    // 0x140e398e7: mov r15, rax
    r15 = v4971;

    // 0x140e398ea: shr r15, 0x20
    r15 = t93;

    // 0x140e398ee: shr r15, cl
    r15 = t94;

    // 0x140e398f4: xor r15, rax
    r15 = t95;

    // 0x140e398f7: imul r15, r9
    r15 = t96;

    // 0x140e398fb: xor r15, rdi
    r15 = t97;

    // 0x140e3990d: sete cl
    rcx = t98;

    // 0x140e39910: mov r8, rcx
    r8 = v5042;

    // 0x140e3991d: mov r15, r12
    r15 = v4715;

    // 0x140e39920: xor r15, rax
    r15 = t99;

    // 0x140e39923: imul r15, rax
    r15 = t100;

    // 0x140e39927: mov rcx, r15
    rcx = v5057;

    // 0x140e3992a: mov r12, r15
    r12 = v5057;

    // 0x140e3992d: shr rcx, 0x3c
    rcx = t101;

    // 0x140e39931: shr r15, 0x20
    r15 = t102;

    // 0x140e39935: shr r15, cl
    r15 = t103;

    // 0x140e3993f: xor r15, r12
    r15 = t104;

    // 0x140e39942: imul r15, rax
    r15 = t105;

    // 0x140e39946: xor r15, rdi
    r15 = t106;

    // 0x140e39949: sub r15, r11
    r15 = t107;

    // 0x140e3994c: sub r15, r14
    r15 = t108;

    // 0x140e3994f: sub r15, r10
    r15 = v5121;

    // 0x140e39952: sub r15, rsi
    r15 = v5129;

    // 0x140e3995f: add rax, r15
    rax = t109;

    // 0x140e39962: add rdx, qword ptr [rbp - 0x48]
    rdx = t110;

    // 0x140e39966: add rdx, rsi
    rdx = v5155;

    // 0x140e39973: add rcx, rdx
    rcx = t111;

    // 0x140e3997a: mov r9, r8
    r9 = v5088;

    // 0x140e39981: add rcx, rax
    rcx = v5173;

    // 0x140e39984: mov rdi, rcx
    rdi = v5198;

    // 0x140e39995: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3308;

    // 0x140e3999c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2818;

    // 0x140e399a0: sub rsi, rax
    rsi = t112;

    // 0x140e399ad: add rdx, rsi
    rdx = t113;

    // 0x140e399f4: or rsi, r9
    rsi = v5300;

    // 0x140e399f7: imul rdx, rsi
    rdx = v5242;

    // 0x140e399fb: add r8, rdx
    r8 = t114;

    // 0x140e399fe: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x140e39a0b: mov r14, qword ptr [rbp - 0x88]
    r14 = v2831;

    // 0x140e39a12: mov r10, qword ptr [rbp - 0x70]
    r10 = v3391;

    // 0x140e39a16: sub r14, r10
    r14 = t115;

    // 0x140e39a19: mov r8, qword ptr [rbp - 0x68]
    r8 = v3997;

    // 0x140e39a1d: or r8, qword ptr [rbp - 0x10]
    r8 = t116;

    // 0x140e39a2b: imul rdx, r8
    rdx = t117;

    // 0x140e39a40: imul rcx, r8
    rcx = t118;

    // 0x140e39a44: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4481;

    // 0x140e39a48: or r8, rdi
    r8 = t119;

    // 0x140e39a4b: mov r9, qword ptr [rbp - 0x50]
    r9 = v4646;

    // 0x140e39a4f: or r8, r9
    r8 = v5393;

    // 0x140e39a52: imul r8, r14
    r8 = t120;

    // 0x140e39a56: mov r13, qword ptr [rbp - 0x98]
    r13 = v2992;

    // 0x140e39a60: add r10, r8
    r10 = t121;

    // 0x140e39a63: sub r13, r8
    r13 = t122;

    // 0x140e39a66: sub r14, r8
    r14 = t123;

    // 0x140e39a69: mov r8, r14
    r8 = v5439;

    // 0x140e39a70: add r10, r13
    r10 = v5423;

    // 0x140e39a73: sub r8, r13
    r8 = v5447;

    // 0x140e39a76: mov r13, qword ptr [rbp - 0x20]
    r13 = v5088;

    // 0x140e39a7e: add r8, r10
    r8 = v5453;

    // 0x140e39a89: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2911;

    // 0x140e39a90: mov r14, qword ptr [rbp - 0x80]
    r14 = v2833;

    // 0x140e39a9a: mov r10, r8
    r10 = v5506;

    // 0x140e39aaa: imul r8, rsi
    r8 = v5518;

    // 0x140e39ac9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4135;

    // 0x140e39aea: or rdi, r9
    rdi = v5391;

    // 0x140e39aed: imul rax, rdi
    rax = v5579;

    // 0x140e39af1: mov r10, rdi
    r10 = v5597;

    // 0x140e39b09: add rax, qword ptr [rbp - 0x28]
    rax = t124;

    // 0x140e39b0d: imul rax, qword ptr [rbp - 0x10]
    rax = t125;

    // 0x140e39b12: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2835;

    // 0x140e39b19: mov r8, qword ptr [rbp - 0x48]
    r8 = v2805;

    // 0x140e39b20: add rax, r8
    rax = t126;

    // 0x140e39b23: sub r15, rax
    r15 = t127;

    // 0x140e39b30: add rsi, r15
    rsi = t128;

    // 0x140e39b33: imul rsi, r10
    rsi = v5673;

    // 0x140e39b37: add rsi, rax
    rsi = t129;

    // 0x140e39b44: add rsi, rax
    rsi = t130;

    // 0x140e39b47: add rsi, 0xd2bc7
    rsi = t131;

    // 0x140e39b6b: add r8, rsi
    r8 = v5736;

    // 0x140e39b80: add rax, rcx
    rax = t132;

    // 0x140e39b83: imul rax, r10
    rax = v5765;

    // 0x140e39b87: mov r8, r13
    r8 = v5469;

    // 0x140e39b8a: or r8, rbx
    r8 = v4945;

    // 0x140e39b8d: sub rcx, rax
    rcx = t133;

    // 0x140e39b9a: add rsi, rcx
    rsi = t134;

    // 0x140e39ba1: add rdx, rdi
    rdx = t135;

    // 0x140e39ba4: add rdx, rax
    rdx = t136;

    // 0x140e39ba7: add rdx, rsi
    rdx = v5816;

    // 0x140e39bb4: add rax, rdx
    rax = t137;

    // 0x140e39bb7: add rax, qword ptr [rbp - 0x30]
    rax = t138;

    // 0x140e39bc2: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5703;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5744;

    // 0x14038d65a: mov rsp, r12
    rsp = v5326;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t139;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;

    // 0x14038d675: add rsp, rax
    rsp = t150;

    // 0x14038d691: mov r12, rsp
    r12 = v6670;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t151;

    // 0x14038d698: sub rsp, 8
    rsp = t152;

    // 0x1401e001f: mov rax, qword ptr [r12]
    rax = v5206;

    // 0x1401e002d: add rcx, rax
    rcx = t153;

    // 0x1401e003e: add rdx, rax
    rdx = t154;

    // 0x1401e0049: add rcx, qword ptr [r12 + 0xc0]
    rcx = t155;

    // 0x1401e005b: add rax, rcx
    rax = t156;

    // 0x140e3918f: push rbp
    rsp = t157;

    // 0x140e39190: mov rbp, rsp
    rbp = v6762;

    // 0x140e39193: sub rsp, 0xa8
    rsp = t158;

    // 0x140e3919a: mov rax, qword ptr [r12]
    rax = v6702;

    // 0x140e391a2: mov rax, qword ptr [r12 + 8]
    rax = v5318;

    // 0x140e391ab: mov r15, qword ptr [r12 + 0x88]
    r15 = v5475;

    // 0x140e391c3: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v6723;

    // 0x140e391ec: seta r10b
    r10 = t159;

    // 0x140e391fa: xor rax, r14
    rax = t160;

    // 0x140e391fd: lea rcx, [rbp - 0xa8]
    rcx = t161;

    // 0x140e39204: mov rdx, r11
    rdx = v6812;

    // 0x140e39207: sub rdx, rcx
    rdx = t162;

    // 0x140e3920a: add rax, rdx
    rax = t163;

    // 0x140e39217: add rsi, rax
    rsi = t164;

    // 0x140e39229: imul rsi, r10
    rsi = t165;

    // 0x140e3922d: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140e39256: xor rax, r14
    rax = t166;

    // 0x140e39266: add rsi, rax
    rsi = t167;

    // 0x140e39269: mov r8, rsi
    r8 = v6963;

    // 0x140e39276: xor rax, r14
    rax = t168;

    // 0x140e39283: add rsi, rax
    rsi = t169;

    // 0x140e39286: mov rax, r8
    rax = v6971;

    // 0x140e39290: sub rax, rcx
    rax = t170;

    // 0x140e39293: imul rax, r10
    rax = t171;

    // 0x140e392a5: xor rax, r14
    rax = t172;

    // 0x140e392a8: mov rsi, rdi
    rsi = v6814;

    // 0x140e392b2: sub rsi, rcx
    rsi = t173;

    // 0x140e392b5: add rsi, rax
    rsi = t174;

    // 0x140e392c2: add rax, rsi
    rax = t175;

    // 0x140e392c5: imul rax, r10
    rax = t176;

    // 0x140e392cd: sub r15, rcx
    r15 = t177;

    // 0x140e392dd: setb bl
    rbx = t178;

    // 0x140e392ef: seta al
    rax = t179;

    // 0x140e39300: xor rsi, r14
    rsi = t180;

    // 0x140e39303: add rsi, rdx
    rsi = t181;

    // 0x140e39306: imul r15, rax
    r15 = t182;

    // 0x140e3930a: sub rsi, r15
    rsi = t183;

    // 0x140e39317: add rax, rsi
    rax = t184;

    // 0x140e39328: xor rdx, r14
    rdx = t185;

    // 0x140e39335: xor rsi, r14
    rsi = t186;

    // 0x140e39338: add rsi, rdi
    rsi = t187;

    // 0x140e3933b: sub rsi, rdx
    rsi = t188;

    // 0x140e39348: add r9, rsi
    r9 = t189;

    // 0x140e39355: add rsi, rdx
    rsi = t190;

    // 0x140e39358: mov rax, r10
    rax = v6849;

    // 0x140e3935b: imul r9, r10
    r9 = t191;

    // 0x140e3935f: add rsi, r9
    rsi = t192;

    // 0x140e39366: add r15, rcx
    r15 = t193;

    // 0x140e39373: xor r8, r14
    r8 = t194;

    // 0x140e39376: mov rdi, r14
    rdi = v6816;

    // 0x140e3937d: sub rcx, r11
    rcx = t195;

    // 0x140e39380: sub rcx, r8
    rcx = t196;

    // 0x140e3938d: add rdx, rcx
    rdx = t197;

    // 0x140e39390: or bl, al
    rbx = t198;

    // 0x140e39392: mov rsi, r10
    rsi = v6849;

    // 0x140e39399: movzx ecx, bl
    rcx = t199;

    // 0x140e3939c: imul rdx, rcx
    rdx = t200;

    // 0x140e393a0: add r8, r11
    r8 = t201;

    // 0x140e393a3: add r8, rdx
    r8 = t202;

    // 0x140e393b0: mov rax, r13
    rax = v6920;

    // 0x140e393b3: mov r10, r13
    r10 = v6920;

    // 0x140e393b6: xor r10, r9
    r10 = v7370;

    // 0x140e393bd: mov rcx, r10
    rcx = v7383;

    // 0x140e393c4: mov rdx, r10
    rdx = v7383;

    // 0x140e393df: mov r12, r13
    r12 = v6920;

    // 0x140e393e2: xor r12, r10
    r12 = v7419;

    // 0x140e393e9: mov rcx, r12
    rcx = v7441;

    // 0x140e393f0: mov rbx, r12
    rbx = v7441;

    // 0x140e393f7: shr rbx, cl
    rbx = v7456;

    // 0x140e39412: mov r12, r13
    r12 = v6920;

    // 0x140e39415: xor r12, r9
    r12 = v7492;

    // 0x140e3941c: mov rcx, r12
    rcx = v7503;

    // 0x140e39423: mov r13, r12
    r13 = v7503;

    // 0x140e3945b: mov r12, rax
    r12 = v7372;

    // 0x140e39462: xor r12, rbx
    r12 = v7569;

    // 0x140e39469: mov rcx, r12
    rcx = v7591;

    // 0x140e39470: mov r13, r12
    r13 = v7591;

    // 0x140e39491: mov r14, qword ptr [rbp - 0x28]
    r14 = v7172;

    // 0x140e39495: imul r14, rsi
    r14 = t203;

    // 0x140e394ab: mov r12, rax
    r12 = v7372;

    // 0x140e394ae: xor r12, r9
    r12 = v7669;

    // 0x140e394b5: mov rcx, r12
    rcx = v7680;

    // 0x140e394bc: mov r13, r12
    r13 = v7680;

    // 0x140e394fe: seta bl
    rbx = t204;

    // 0x140e3950b: mov rax, qword ptr [rbp - 0x40]
    rax = v6797;

    // 0x140e3950f: mov r12, rax
    r12 = v7789;

    // 0x140e39512: xor r12, r10
    r12 = t205;

    // 0x140e39515: imul r12, r10
    r12 = t206;

    // 0x140e39519: mov rcx, r12
    rcx = v7800;

    // 0x140e3951c: shr rcx, 0x3c
    rcx = t207;

    // 0x140e39520: mov rsi, r12
    rsi = v7800;

    // 0x140e39523: shr rsi, 0x20
    rsi = t208;

    // 0x140e39527: shr rsi, cl
    rsi = t209;

    // 0x140e39534: mov rdx, rax
    rdx = v7789;

    // 0x140e39537: mov r11, rax
    r11 = v7789;

    // 0x140e3953a: xor rdx, r13
    rdx = t210;

    // 0x140e3953d: imul rdx, r13
    rdx = t211;

    // 0x140e39541: mov rcx, rdx
    rcx = v7842;

    // 0x140e39544: shr rcx, 0x3c
    rcx = t212;

    // 0x140e39548: mov rax, rdx
    rax = v7842;

    // 0x140e3954b: shr rax, 0x20
    rax = t213;

    // 0x140e3954f: shr rax, cl
    rax = t214;

    // 0x140e39552: xor rsi, r12
    rsi = t215;

    // 0x140e39555: imul rsi, r10
    rsi = t216;

    // 0x140e39559: xor rax, rdx
    rax = t217;

    // 0x140e3955c: imul rax, r13
    rax = t218;

    // 0x140e39560: xor rax, rsi
    rax = t219;

    // 0x140e3956d: xor r12, rax
    r12 = t220;

    // 0x140e3957a: mov rdx, r11
    rdx = v7833;

    // 0x140e3957d: xor rdx, rax
    rdx = t221;

    // 0x140e39580: imul rdx, rax
    rdx = t222;

    // 0x140e39584: mov rcx, rdx
    rcx = v7920;

    // 0x140e39587: shr rcx, 0x3c
    rcx = t223;

    // 0x140e3958b: mov r10, rdx
    r10 = v7920;

    // 0x140e3958e: shr r10, 0x20
    r10 = t224;

    // 0x140e39592: shr r10, cl
    r10 = t225;

    // 0x140e39595: xor r10, rdx
    r10 = t226;

    // 0x140e39598: imul r10, rax
    r10 = t227;

    // 0x140e3959c: xor r10, rsi
    r10 = t228;

    // 0x140e395a9: xor rax, r10
    rax = t229;

    // 0x140e395ac: mov ecx, edi
    rcx = t230;

    // 0x140e395ae: and ecx, ebx
    rcx = t231;

    // 0x140e395be: sub r10, r9
    r10 = v7998;

    // 0x140e395c1: imul r10, rcx
    r10 = t232;

    // 0x140e395c5: or rax, r12
    rax = t233;

    // 0x140e395c8: sete al
    rax = t234;

    // 0x140e395d5: mov r12, r11
    r12 = v7833;

    // 0x140e395d8: xor r12, rdx
    r12 = t235;

    // 0x140e395db: imul r12, rdx
    r12 = t236;

    // 0x140e395df: mov rcx, r12
    rcx = v8032;

    // 0x140e395e2: shr rcx, 0x3c
    rcx = t237;

    // 0x140e395e6: mov r13, r12
    r13 = v8032;

    // 0x140e395e9: shr r13, 0x20
    r13 = t238;

    // 0x140e395ed: shr r13, cl
    r13 = t239;

    // 0x140e395f0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7251;

    // 0x140e395f8: xor r13, r12
    r13 = t240;

    // 0x140e395fb: imul r13, rdx
    r13 = t241;

    // 0x140e395ff: and bl, al
    rbx = t242;

    // 0x140e39601: xor r13, rsi
    r13 = t243;

    // 0x140e3961d: mov r15, qword ptr [rax + r8]
    r15 = v8061;

    // 0x140e39621: sete cl
    rcx = t244;

    // 0x140e39624: mov r8, rcx
    r8 = v8120;

    // 0x140e39627: movzx eax, bl
    rax = t245;

    // 0x140e39634: mov rdi, r11
    rdi = v7833;

    // 0x140e39637: xor rdi, rdx
    rdi = t246;

    // 0x140e3963a: imul rdi, rdx
    rdi = t247;

    // 0x140e3963e: mov rcx, rdi
    rcx = v8139;

    // 0x140e39641: shr rcx, 0x3c
    rcx = t248;

    // 0x140e39645: mov r11, rdi
    r11 = v8139;

    // 0x140e39648: shr r11, 0x20
    r11 = t249;

    // 0x140e3964c: shr r11, cl
    r11 = t250;

    // 0x140e3964f: and r8d, eax
    r8 = t251;

    // 0x140e39656: xor r11, rdi
    r11 = t252;

    // 0x140e39659: imul r11, rdx
    r11 = t253;

    // 0x140e3965d: xor r11, rsi
    r11 = t254;

    // 0x140e39664: add r10, r9
    r10 = v8008;

    // 0x140e39667: mov rax, r11
    rax = v8198;

    // 0x140e3966a: sub rax, r10
    rax = t255;

    // 0x140e39677: add r11, rax
    r11 = t256;

    // 0x140e3967a: imul r11, r8
    r11 = t257;

    // 0x140e3967e: add r11, r10
    r11 = t258;

    // 0x140e3968b: mov rax, r15
    rax = v8118;

    // 0x140e3968e: xor rax, rsi
    rax = t259;

    // 0x140e39691: imul rax, rsi
    rax = t260;

    // 0x140e39695: mov rcx, rax
    rcx = v8267;

    // 0x140e39698: shr rcx, 0x3c
    rcx = t261;

    // 0x140e3969c: mov rdx, rax
    rdx = v8267;

    // 0x140e3969f: shr rdx, 0x20
    rdx = t262;

    // 0x140e396a3: shr rdx, cl
    rdx = t263;

    // 0x140e396a6: xor rdx, rax
    rdx = t264;

    // 0x140e396b3: mov r9, r15
    r9 = v8118;

    // 0x140e396b6: xor r9, rdi
    r9 = t265;

    // 0x140e396b9: imul r9, rdi
    r9 = t266;

    // 0x140e396bd: mov rcx, r9
    rcx = v8314;

    // 0x140e396c0: shr rcx, 0x3c
    rcx = t267;

    // 0x140e396c4: mov rax, r9
    rax = v8314;

    // 0x140e396c7: shr rax, 0x20
    rax = t268;

    // 0x140e396cb: shr rax, cl
    rax = t269;

    // 0x140e396ce: imul rdx, rsi
    rdx = t270;

    // 0x140e396d2: xor rax, r9
    rax = t271;

    // 0x140e396d5: imul rax, rdi
    rax = t272;

    // 0x140e396d9: xor rdx, rax
    rdx = t273;

    // 0x140e396e6: mov rdi, r15
    rdi = v8118;

    // 0x140e396e9: xor rdi, rsi
    rdi = t274;

    // 0x140e396ec: imul rdi, rsi
    rdi = t275;

    // 0x140e396f0: mov rcx, rdi
    rcx = v8376;

    // 0x140e396f3: shr rcx, 0x3c
    rcx = t276;

    // 0x140e396f7: mov r9, rdi
    r9 = v8376;

    // 0x140e396fa: shr r9, 0x20
    r9 = t277;

    // 0x140e396fe: shr r9, cl
    r9 = t278;

    // 0x140e3970b: xor rcx, rdx
    rcx = t279;

    // 0x140e3970e: xor r9, rdi
    r9 = t280;

    // 0x140e39711: imul r9, rsi
    r9 = t281;

    // 0x140e39715: xor r9, rax
    r9 = t282;

    // 0x140e39722: xor rdx, r9
    rdx = t283;

    // 0x140e39725: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7287;

    // 0x140e39729: mov esi, ebx
    rsi = t284;

    // 0x140e3972b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7128;

    // 0x140e3972f: and sil, dil
    rsi = t285;

    // 0x140e3973c: sub r14, r11
    r14 = t286;

    // 0x140e3973f: movzx esi, sil
    rsi = t287;

    // 0x140e39747: imul r14, rsi
    r14 = t288;

    // 0x140e3974b: or rdx, rcx
    rdx = t289;

    // 0x140e3974e: sete dl
    rdx = t290;

    // 0x140e39751: and dl, dil
    rdx = t291;

    // 0x140e3975e: mov rdi, r15
    rdi = v8118;

    // 0x140e39765: xor rdi, rsi
    rdi = t292;

    // 0x140e39768: imul rdi, rsi
    rdi = t293;

    // 0x140e3976c: mov rcx, rdi
    rcx = v8522;

    // 0x140e3976f: shr rcx, 0x3c
    rcx = t294;

    // 0x140e39773: mov r9, rdi
    r9 = v8522;

    // 0x140e39776: shr r9, 0x20
    r9 = t295;

    // 0x140e3977a: shr r9, cl
    r9 = t296;

    // 0x140e3977d: xor r9, rdi
    r9 = t297;

    // 0x140e39780: imul r9, rsi
    r9 = t298;

    // 0x140e39784: xor r9, rax
    r9 = t299;

    // 0x140e39796: sete sil
    rsi = t300;

    // 0x140e3979a: mov r9, rsi
    r9 = v8586;

    // 0x140e397a7: mov rdi, r15
    rdi = v8118;

    // 0x140e397aa: xor rdi, rsi
    rdi = t301;

    // 0x140e397ad: imul rdi, rsi
    rdi = t302;

    // 0x140e397b1: mov rcx, rdi
    rcx = v8601;

    // 0x140e397b4: shr rcx, 0x3c
    rcx = t303;

    // 0x140e397b8: mov r8, rdi
    r8 = v8601;

    // 0x140e397bb: shr r8, 0x20
    r8 = t304;

    // 0x140e397bf: shr r8, cl
    r8 = t305;

    // 0x140e397c2: movzx ecx, dl
    rcx = t306;

    // 0x140e397c5: and r9d, ecx
    r9 = t307;

    // 0x140e397c8: mov r13, r9
    r13 = v8635;

    // 0x140e397cf: xor r8, rdi
    r8 = t308;

    // 0x140e397d2: imul r8, rsi
    r8 = t309;

    // 0x140e397d6: xor r8, rax
    r8 = t310;

    // 0x140e397dd: mov rdx, r8
    rdx = v8666;

    // 0x140e397e0: sub rdx, r11
    rdx = t311;

    // 0x140e397e3: sub rdx, r14
    rdx = t312;

    // 0x140e397f0: mov r12, qword ptr [rbp - 0x30]
    r12 = v6907;

    // 0x140e397f4: mov r9, r12
    r9 = v8704;

    // 0x140e397f7: xor r9, rsi
    r9 = t313;

    // 0x140e397fa: imul r9, rsi
    r9 = t314;

    // 0x140e397fe: mov rcx, r9
    rcx = v8715;

    // 0x140e39801: shr rcx, 0x3c
    rcx = t315;

    // 0x140e39805: mov rdi, r9
    rdi = v8715;

    // 0x140e39808: shr rdi, 0x20
    rdi = t316;

    // 0x140e3980c: shr rdi, cl
    rdi = t317;

    // 0x140e39819: add r10, rdx
    r10 = t318;

    // 0x140e3981c: xor rdi, r9
    rdi = t319;

    // 0x140e3981f: imul rdi, rsi
    rdi = t320;

    // 0x140e3982d: mov rsi, r12
    rsi = v8704;

    // 0x140e39830: xor rsi, rdx
    rsi = t321;

    // 0x140e39833: imul rsi, rdx
    rsi = t322;

    // 0x140e39837: mov rcx, rsi
    rcx = v8776;

    // 0x140e3983a: shr rcx, 0x3c
    rcx = t323;

    // 0x140e3983e: mov r15, rsi
    r15 = v8776;

    // 0x140e39841: shr r15, 0x20
    r15 = t324;

    // 0x140e39845: shr r15, cl
    r15 = t325;

    // 0x140e39848: xor r15, rsi
    r15 = t326;

    // 0x140e3984b: imul r15, rdx
    r15 = t327;

    // 0x140e3984f: xor r15, rdi
    r15 = t328;

    // 0x140e3985c: xor r9, r15
    r9 = t329;

    // 0x140e39869: mov rsi, r12
    rsi = v8704;

    // 0x140e3986c: xor rsi, rdx
    rsi = t330;

    // 0x140e3986f: imul rsi, rdx
    rsi = t331;

    // 0x140e39873: mov rcx, rsi
    rcx = v8843;

    // 0x140e39876: shr rcx, 0x3c
    rcx = t332;

    // 0x140e3987a: mov r15, rsi
    r15 = v8843;

    // 0x140e3987d: shr r15, 0x20
    r15 = t333;

    // 0x140e39881: shr r15, cl
    r15 = t334;

    // 0x140e39884: xor r15, rsi
    r15 = t335;

    // 0x140e39887: imul r15, rdx
    r15 = t336;

    // 0x140e3988b: xor r15, rdi
    r15 = t337;

    // 0x140e39898: xor rcx, r15
    rcx = t338;

    // 0x140e3989b: imul r10, r13
    r10 = t339;

    // 0x140e3989f: mov r8, qword ptr [rbp - 0x20]
    r8 = v6849;

    // 0x140e398a3: mov r15d, r8d
    r15 = t340;

    // 0x140e398a6: and r15b, bl
    r15 = t341;

    // 0x140e398a9: lea rdx, [r14 + r10]
    rdx = t342;

    // 0x140e398ad: add rdx, r11
    rdx = t343;

    // 0x140e398ba: sub rsi, rdx
    rsi = t344;

    // 0x140e398bd: movzx ebx, r15b
    rbx = t345;

    // 0x140e398c1: imul rsi, rbx
    rsi = t346;

    // 0x140e398c5: or rcx, r9
    rcx = t347;

    // 0x140e398c8: sete r13b
    r13 = t348;

    // 0x140e398d6: mov rax, r12
    rax = v8704;

    // 0x140e398d9: xor rax, r9
    rax = t349;

    // 0x140e398dc: imul rax, r9
    rax = t350;

    // 0x140e398e0: mov rcx, rax
    rcx = v8963;

    // 0x140e398e3: shr rcx, 0x3c
    rcx = t351;

    // 0x140e398e7: mov r15, rax
    r15 = v8963;

    // 0x140e398ea: shr r15, 0x20
    r15 = t352;

    // 0x140e398ee: shr r15, cl
    r15 = t353;

    // 0x140e398f1: and r13b, r8b
    r13 = t354;

    // 0x140e398f4: xor r15, rax
    r15 = t355;

    // 0x140e398f7: imul r15, r9
    r15 = t356;

    // 0x140e398fb: xor r15, rdi
    r15 = t357;

    // 0x140e3990d: sete cl
    rcx = t358;

    // 0x140e39910: mov r8, rcx
    r8 = v9034;

    // 0x140e3991d: mov r15, r12
    r15 = v8704;

    // 0x140e39920: xor r15, rax
    r15 = t359;

    // 0x140e39923: imul r15, rax
    r15 = t360;

    // 0x140e39927: mov rcx, r15
    rcx = v9049;

    // 0x140e3992a: mov r12, r15
    r12 = v9049;

    // 0x140e3992d: shr rcx, 0x3c
    rcx = t361;

    // 0x140e39931: shr r15, 0x20
    r15 = t362;

    // 0x140e39935: shr r15, cl
    r15 = t363;

    // 0x140e39938: movzx ecx, r13b
    rcx = t364;

    // 0x140e3993c: and r8d, ecx
    r8 = t365;

    // 0x140e3993f: xor r15, r12
    r15 = t366;

    // 0x140e39942: imul r15, rax
    r15 = t367;

    // 0x140e39946: xor r15, rdi
    r15 = t368;

    // 0x140e39949: sub r15, r11
    r15 = t369;

    // 0x140e3994c: sub r15, r14
    r15 = t370;

    // 0x140e3994f: sub r15, r10
    r15 = t371;

    // 0x140e39952: sub r15, rsi
    r15 = t372;

    // 0x140e3995f: add rax, r15
    rax = t373;

    // 0x140e39962: add rdx, qword ptr [rbp - 0x48]
    rdx = t374;

    // 0x140e39966: add rdx, rsi
    rdx = t375;

    // 0x140e39973: add rcx, rdx
    rcx = t376;

    // 0x140e39976: imul rax, r8
    rax = t377;

    // 0x140e3997a: mov r9, r8
    r9 = v9083;

    // 0x140e39981: add rcx, rax
    rcx = t378;

    // 0x140e39984: mov rdi, rcx
    rdi = v9193;

    // 0x140e39995: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7287;

    // 0x140e39999: xor rax, rcx
    rax = t379;

    // 0x140e3999c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6797;

    // 0x140e399a0: sub rsi, rax
    rsi = t380;

    // 0x140e399ad: add rdx, rsi
    rdx = t381;

    // 0x140e399ba: add r8, rax
    r8 = t382;

    // 0x140e399c7: xor rax, rcx
    rax = t383;

    // 0x140e399d4: xor r11, rcx
    r11 = t384;

    // 0x140e399e1: xor r15, rcx
    r15 = t385;

    // 0x140e399e4: mov esi, ecx
    rsi = t386;

    // 0x140e399e6: not sil
    rsi = t387;

    // 0x140e399e9: or sil, byte ptr [rbp - 1]
    rsi = t388;

    // 0x140e399ed: movzx esi, sil
    rsi = t389;

    // 0x140e399f1: and esi, 1
    rsi = t390;

    // 0x140e399f4: or rsi, r9
    rsi = t391;

    // 0x140e399f7: imul rdx, rsi
    rdx = t392;

    // 0x140e399fb: add r8, rdx
    r8 = t393;

    // 0x140e399fe: mov r12, qword ptr [rbp - 0x78]
    r12 = v6679;

    // 0x140e39a0b: mov r14, qword ptr [rbp - 0x88]
    r14 = v6810;

    // 0x140e39a12: mov r10, qword ptr [rbp - 0x70]
    r10 = v7372;

    // 0x140e39a16: sub r14, r10
    r14 = v9349;

    // 0x140e39a19: mov r8, qword ptr [rbp - 0x68]
    r8 = v7980;

    // 0x140e39a1d: or r8, qword ptr [rbp - 0x10]
    r8 = t394;

    // 0x140e39a2b: imul rdx, r8
    rdx = t395;

    // 0x140e39a40: imul rcx, r8
    rcx = t396;

    // 0x140e39a44: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8467;

    // 0x140e39a48: or r8, rdi
    r8 = t397;

    // 0x140e39a4b: mov r9, qword ptr [rbp - 0x50]
    r9 = v8635;

    // 0x140e39a4f: or r8, r9
    r8 = t398;

    // 0x140e39a52: imul r8, r14
    r8 = t399;

    // 0x140e39a56: mov r13, qword ptr [rbp - 0x98]
    r13 = v6971;

    // 0x140e39a5d: sub r13, r10
    r13 = v9412;

    // 0x140e39a60: add r10, r8
    r10 = v9408;

    // 0x140e39a63: sub r13, r8
    r13 = t400;

    // 0x140e39a66: sub r14, r8
    r14 = t401;

    // 0x140e39a69: mov r8, r14
    r8 = v9438;

    // 0x140e39a6c: imul r13, rbx
    r13 = t402;

    // 0x140e39a70: add r10, r13
    r10 = t403;

    // 0x140e39a73: sub r8, r13
    r8 = t404;

    // 0x140e39a76: mov r13, qword ptr [rbp - 0x20]
    r13 = v9083;

    // 0x140e39a7a: imul r8, r13
    r8 = t405;

    // 0x140e39a7e: add r8, r10
    r8 = t406;

    // 0x140e39a89: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6890;

    // 0x140e39a90: mov r14, qword ptr [rbp - 0x80]
    r14 = v6812;

    // 0x140e39a97: sub r8, rax
    r8 = t407;

    // 0x140e39a9a: mov r10, r8
    r10 = v9505;

    // 0x140e39aa7: add r8, r10
    r8 = t408;

    // 0x140e39aaa: imul r8, rsi
    r8 = t409;

    // 0x140e39aae: add rax, r14
    rax = t410;

    // 0x140e39abb: add rsi, rax
    rsi = t411;

    // 0x140e39abe: add rsi, r8
    rsi = t412;

    // 0x140e39ac9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8118;

    // 0x140e39acd: sub rsi, r11
    rsi = t413;

    // 0x140e39ada: add rax, rsi
    rax = t414;

    // 0x140e39ae7: add rsi, r11
    rsi = t415;

    // 0x140e39aea: or rdi, r9
    rdi = t416;

    // 0x140e39aed: imul rax, rdi
    rax = t417;

    // 0x140e39af1: mov r10, rdi
    r10 = v9596;

    // 0x140e39af4: add rsi, rax
    rsi = t418;

    // 0x140e39b09: add rax, qword ptr [rbp - 0x28]
    rax = t419;

    // 0x140e39b0d: imul rax, qword ptr [rbp - 0x10]
    rax = t420;

    // 0x140e39b12: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6814;

    // 0x140e39b19: mov r8, qword ptr [rbp - 0x48]
    r8 = v6784;

    // 0x140e39b1d: add r8, rdi
    r8 = t421;

    // 0x140e39b20: add rax, r8
    rax = t422;

    // 0x140e39b23: sub r15, rax
    r15 = t423;

    // 0x140e39b30: add rsi, r15
    rsi = t424;

    // 0x140e39b33: imul rsi, r10
    rsi = t425;

    // 0x140e39b37: add rsi, rax
    rsi = t426;

    // 0x140e39b44: add rsi, rax
    rsi = t427;

    // 0x140e39b47: add rsi, 0xd2bc7
    rsi = t428;

    // 0x140e39b60: add rsi, qword ptr [rbp - 0x18]
    rsi = t429;

    // 0x140e39b64: imul rsi, r9
    rsi = t430;

    // 0x140e39b68: add r8, rax
    r8 = t431;

    // 0x140e39b6b: add r8, rsi
    r8 = t432;

    // 0x140e39b80: add rax, rcx
    rax = t433;

    // 0x140e39b83: imul rax, r10
    rax = t434;

    // 0x140e39b87: mov r8, r13
    r8 = v9468;

    // 0x140e39b8a: or r8, rbx
    r8 = t435;

    // 0x140e39b8d: sub rcx, rax
    rcx = t436;

    // 0x140e39b9a: add rsi, rcx
    rsi = t437;

    // 0x140e39b9d: imul rsi, r8
    rsi = t438;

    // 0x140e39ba1: add rdx, rdi
    rdx = t439;

    // 0x140e39ba4: add rdx, rax
    rdx = t440;

    // 0x140e39ba7: add rdx, rsi
    rdx = t441;

    // 0x140e39bb4: add rax, rdx
    rax = t442;

    // 0x140e39bb7: add rax, qword ptr [rbp - 0x30]
    rax = t443;

    // 0x140e39bbb: add rsp, 0xa8
    rsp = t444;

    // 0x140e39bc2: pop rbp
    rbp = v5858;
    rsp = t445;

    // 0x1404789cd: mov rsp, r12
    rsp = v9325;

    // 0x1404789d0: call 0x14038d18e
    rsp = t446;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9317;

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
    rsi = v9474;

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
    rax = v9547;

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
    rsp = t447;

    // 0x1404789d5: lea rsp, [rsp + 0x1c0]
    rsp = t448;

    // 0x1404789dd: ret
    rsp = t449;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t464;
    *(uint8_t*)0x7fff001fee96 = t465;
    *(uint8_t*)0x7fff001fee95 = t466;
    *(uint8_t*)0x7fff001fee94 = t467;
    *(uint8_t*)0x7fff001fee93 = t468;
    *(uint8_t*)0x7fff001fee92 = t469;
    *(uint8_t*)0x7fff001fee91 = t470;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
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
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t485;
    *(uint8_t*)0x7fff001fef2e = t486;
    *(uint8_t*)0x7fff001fef2d = t487;
    *(uint8_t*)0x7fff001fef2c = t488;
    *(uint8_t*)0x7fff001fef2b = t489;
    *(uint8_t*)0x7fff001fef2a = t490;
    *(uint8_t*)0x7fff001fef29 = t491;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t492;
    *(uint8_t*)0x7fff001fef3e = t493;
    *(uint8_t*)0x7fff001fef3d = t494;
    *(uint8_t*)0x7fff001fef3c = t495;
    *(uint8_t*)0x7fff001fef3b = t496;
    *(uint8_t*)0x7fff001fef3a = t497;
    *(uint8_t*)0x7fff001fef39 = t498;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t499;
    *(uint8_t*)0x7fff001fef46 = t500;
    *(uint8_t*)0x7fff001fef45 = t501;
    *(uint8_t*)0x7fff001fef44 = t502;
    *(uint8_t*)0x7fff001fef43 = t503;
    *(uint8_t*)0x7fff001fef42 = t504;
    *(uint8_t*)0x7fff001fef41 = t505;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t513;
    *(uint8_t*)0x7fff001fef96 = t514;
    *(uint8_t*)0x7fff001fef95 = t515;
    *(uint8_t*)0x7fff001fef94 = t516;
    *(uint8_t*)0x7fff001fef93 = t517;
    *(uint8_t*)0x7fff001fef92 = t518;
    *(uint8_t*)0x7fff001fef91 = t519;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t520;
    *(uint8_t*)0x7fff001fef9e = t521;
    *(uint8_t*)0x7fff001fef9d = t522;
    *(uint8_t*)0x7fff001fef9c = t523;
    *(uint8_t*)0x7fff001fef9b = t524;
    *(uint8_t*)0x7fff001fef9a = t525;
    *(uint8_t*)0x7fff001fef99 = t526;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140486c3c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f65d04: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f65d12: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140f65d27: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e3918f: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e3919e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x140e391a7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t534;
    *(uint8_t*)0x7fff001fedf6 = t535;
    *(uint8_t*)0x7fff001fedf5 = t536;
    *(uint8_t*)0x7fff001fedf4 = t537;
    *(uint8_t*)0x7fff001fedf3 = t538;
    *(uint8_t*)0x7fff001fedf2 = t539;
    *(uint8_t*)0x7fff001fedf1 = t540;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x140e391d5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xec8fc15f1d1df425;

    // 0x140e391e9: cmp r14, rax
    *(bytes<0>*)<sym> = 0xec8fc15f1d1df426;

    // 0x140e39222: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2911;

    // 0x140e39235: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t541;
    *(uint8_t*)0x7fff001fee06 = t542;
    *(uint8_t*)0x7fff001fee05 = t543;
    *(uint8_t*)0x7fff001fee04 = t544;
    *(uint8_t*)0x7fff001fee03 = t545;
    *(uint8_t*)0x7fff001fee02 = t546;
    *(uint8_t*)0x7fff001fee01 = t547;
    *(uint64_t*)0x7fff001fee00 = v2928;

    // 0x140e39241: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fed8f = t548;
    *(uint8_t*)0x7fff001fed8e = t549;
    *(uint8_t*)0x7fff001fed8d = t550;
    *(uint8_t*)0x7fff001fed8c = t551;
    *(uint8_t*)0x7fff001fed8b = t552;
    *(uint8_t*)0x7fff001fed8a = t553;
    *(uint8_t*)0x7fff001fed89 = t554;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x140e39245: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t548;
    *(uint8_t*)0x7fff001fedae = t549;
    *(uint8_t*)0x7fff001fedad = t550;
    *(uint8_t*)0x7fff001fedac = t551;
    *(uint8_t*)0x7fff001fedab = t552;
    *(uint8_t*)0x7fff001fedaa = t553;
    *(uint8_t*)0x7fff001feda9 = t554;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x140e39289: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x29;
    *(uint8_t*)0x7fff001fed9e = 0xb;
    *(uint8_t*)0x7fff001fed9d = 0xc2;
    *(uint8_t*)0x7fff001fed9c = 0x6e;
    *(uint8_t*)0x7fff001fed9b = 0xb;
    *(uint8_t*)0x7fff001fed9a = 0x20;
    *(uint8_t*)0x7fff001fed99 = 0x8c;
    *(uint64_t*)0x7fff001fed98 = v2992;

    // 0x140e39297: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed88 = v3005;

    // 0x140e392ab: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2835;

    // 0x140e392c9: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001fed8f = 0x29;
    *(uint8_t*)0x7fff001fed8e = 0xb;
    *(uint8_t*)0x7fff001fed8d = 0xc2;
    *(uint8_t*)0x7fff001fed8c = 0x6e;
    *(uint8_t*)0x7fff001fed8b = 0xb;
    *(uint8_t*)0x7fff001fed8a = 0x20;
    *(uint8_t*)0x7fff001fed89 = 0x8c;
    *(uint64_t*)0x7fff001fed88 = v2992;

    // 0x140e392da: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x380649f7d1245edb;

    // 0x140e392ec: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x380649f7d1245edc;

    // 0x140e392f2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3149;

    // 0x140e3931a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t555;
    *(uint8_t*)0x7fff001fee0e = t556;
    *(uint8_t*)0x7fff001fee0d = t557;
    *(uint8_t*)0x7fff001fee0c = t558;
    *(uint8_t*)0x7fff001fee0b = t559;
    *(uint8_t*)0x7fff001fee0a = t560;
    *(uint8_t*)0x7fff001fee09 = t561;
    *(uint64_t*)0x7fff001fee08 = v3193;

    // 0x140e39362: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3272;

    // 0x140e39379: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2833;

    // 0x140e39395: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2870;

    // 0x140e393db: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140e3945e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xaf;
    *(uint8_t*)0x7fff001fedc6 = 0xae;
    *(uint8_t*)0x7fff001fedc5 = 0xfb;
    *(uint8_t*)0x7fff001fedc4 = 0xef;
    *(uint8_t*)0x7fff001fedc3 = 0xec;
    *(uint8_t*)0x7fff001fedc2 = 0x1d;
    *(uint8_t*)0x7fff001fedc1 = 0x53;
    *(uint64_t*)0x7fff001fedc0 = v3391;

    // 0x140e394dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9ec5d7840319c870;

    // 0x140e394f7: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3308;

    // 0x140e394fb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6d93f178ca2e7164;

    // 0x140e395b0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3997;

    // 0x140e395f4: mov qword ptr [r14 + r15], rcx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v4078;

    // 0x140e39610: cmp r13, rax
    *(bytes<0>*)<sym> = t562;

    // 0x140e39627: movzx eax, bl
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x140e3964f: and r8d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x140e39652: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t566;
    *(uint8_t*)0x7fff001fee26 = t567;
    *(uint8_t*)0x7fff001fee25 = t568;
    *(uint8_t*)0x7fff001fee24 = t569;
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee22 = t571;
    *(uint8_t*)0x7fff001fee21 = t572;
    *(uint64_t*)0x7fff001fee20 = v4186;

    // 0x140e39660: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t573;
    *(uint8_t*)0x7fff001fee0e = t574;
    *(uint8_t*)0x7fff001fee0d = t575;
    *(uint8_t*)0x7fff001fee0c = t576;
    *(uint8_t*)0x7fff001fee0b = t577;
    *(uint8_t*)0x7fff001fee0a = t578;
    *(uint8_t*)0x7fff001fee09 = t579;
    *(uint64_t*)0x7fff001fee08 = v4215;

    // 0x140e39743: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4481;

    // 0x140e39761: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v4135;

    // 0x140e39793: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4ebe5e1162a1bd65;

    // 0x140e397cb: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4646;

    // 0x140e397d9: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4677;

    // 0x140e3990a: cmp r15, rax
    *(bytes<0>*)<sym> = t580;

    // 0x140e3997d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5088;

    // 0x140e39987: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t581;
    *(uint8_t*)0x7fff001fee06 = t582;
    *(uint8_t*)0x7fff001fee05 = t583;
    *(uint8_t*)0x7fff001fee04 = t584;
    *(uint8_t*)0x7fff001fee03 = t585;
    *(uint8_t*)0x7fff001fee02 = t586;
    *(uint8_t*)0x7fff001fee01 = t587;
    *(uint64_t*)0x7fff001fee00 = v5198;

    // 0x140e39a02: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t588;
    *(uint8_t*)0x7fff001fee46 = t589;
    *(uint8_t*)0x7fff001fee45 = t590;
    *(uint8_t*)0x7fff001fee44 = t591;
    *(uint8_t*)0x7fff001fee43 = t592;
    *(uint8_t*)0x7fff001fee42 = t593;
    *(uint8_t*)0x7fff001fee41 = t594;
    *(uint64_t*)0x7fff001fee40 = v5206;

    // 0x140e39a06: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t595;
    *(uint8_t*)0x7fff001fee4e = t596;
    *(uint8_t*)0x7fff001fee4d = t597;
    *(uint8_t*)0x7fff001fee4c = t598;
    *(uint8_t*)0x7fff001fee4b = t599;
    *(uint8_t*)0x7fff001fee4a = t600;
    *(uint8_t*)0x7fff001fee49 = t601;
    *(uint64_t*)0x7fff001fee48 = v5318;

    // 0x140e39a81: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t602;
    *(uint8_t*)0x7fff001feece = t603;
    *(uint8_t*)0x7fff001feecd = t604;
    *(uint8_t*)0x7fff001feecc = t605;
    *(uint8_t*)0x7fff001feecb = t606;
    *(uint8_t*)0x7fff001feeca = t607;
    *(uint8_t*)0x7fff001feec9 = t608;
    *(uint64_t*)0x7fff001feec8 = v5475;

    // 0x140e39ac1: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v5548;

    // 0x140e39af7: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5610;

    // 0x140e39b4e: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t609;
    *(uint8_t*)0x7fff001fefe6 = t610;
    *(uint8_t*)0x7fff001fefe5 = t611;
    *(uint8_t*)0x7fff001fefe4 = t612;
    *(uint8_t*)0x7fff001fefe3 = t613;
    *(uint8_t*)0x7fff001fefe2 = t614;
    *(uint8_t*)0x7fff001fefe1 = t615;
    *(uint64_t*)0x7fff001fefe0 = v5703;

    // 0x140e39b6e: mov qword ptr [r12 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v5744;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5862;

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
    *(bytes<0>*)<sym> = t616;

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
    *(uint128_t*)0x7fff001ff008 = v5948;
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
    *(bytes<0>*)<sym> = t617;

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
    *(uint128_t*)0x7fff001fefe8 = v6009;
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
    *(bytes<0>*)<sym> = t618;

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
    *(uint128_t*)0x7fff001fefb8 = v6100;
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
    *(bytes<0>*)<sym> = t619;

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
    *(uint128_t*)0x7fff001fef98 = v6161;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t620;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5557;
    *(uint8_t*)0x7fff001fef8e = v5558;
    *(uint8_t*)0x7fff001fef8d = v5559;
    *(uint8_t*)0x7fff001fef8c = v5560;
    *(uint8_t*)0x7fff001fef8b = v5561;
    *(uint8_t*)0x7fff001fef8a = v5562;
    *(uint8_t*)0x7fff001fef89 = v5563;
    *(uint128_t*)0x7fff001fef88 = v6192;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t621;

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
    *(uint128_t*)0x7fff001fef78 = v6223;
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
    *(bytes<0>*)<sym> = t622;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5484;
    *(uint8_t*)0x7fff001fef26 = v5485;
    *(uint8_t*)0x7fff001fef25 = v5486;
    *(uint8_t*)0x7fff001fef24 = v5487;
    *(uint8_t*)0x7fff001fef23 = v5488;
    *(uint8_t*)0x7fff001fef22 = v5489;
    *(uint8_t*)0x7fff001fef21 = v5490;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6404;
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
    *(bytes<0>*)<sym> = t623;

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
    *(uint128_t*)0x7fff001feee8 = v6495;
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
    *(bytes<0>*)<sym> = t624;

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
    *(uint128_t*)0x7fff001feec8 = v6556;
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
    *(bytes<0>*)<sym> = t625;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5340;
    *(uint8_t*)0x7fff001feea6 = v5341;
    *(uint8_t*)0x7fff001feea5 = v5342;
    *(uint8_t*)0x7fff001feea4 = v5343;
    *(uint8_t*)0x7fff001feea3 = v5344;
    *(uint8_t*)0x7fff001feea2 = v5345;
    *(uint8_t*)0x7fff001feea1 = v5346;
    *(uint8_t*)0x7fff001fee9f = v5329;
    *(uint8_t*)0x7fff001fee9e = v5330;
    *(uint8_t*)0x7fff001fee9d = v5331;
    *(uint8_t*)0x7fff001fee9c = v5332;
    *(uint8_t*)0x7fff001fee9b = v5333;
    *(uint8_t*)0x7fff001fee9a = v5334;
    *(uint8_t*)0x7fff001fee99 = v5335;
    *(uint128_t*)0x7fff001fee98 = v6647;

    // 0x1401e0030: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t626;
    *(uint8_t*)0x7fff001fee9e = t627;
    *(uint8_t*)0x7fff001fee9d = t628;
    *(uint8_t*)0x7fff001fee9c = t629;
    *(uint8_t*)0x7fff001fee9b = t630;
    *(uint8_t*)0x7fff001fee9a = t631;
    *(uint8_t*)0x7fff001fee99 = t632;
    *(uint64_t*)0x7fff001fee98 = v6702;

    // 0x1401e0041: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t633;
    *(uint8_t*)0x7fff001ff03e = t634;
    *(uint8_t*)0x7fff001ff03d = t635;
    *(uint8_t*)0x7fff001ff03c = t636;
    *(uint8_t*)0x7fff001ff03b = t637;
    *(uint8_t*)0x7fff001ff03a = t638;
    *(uint8_t*)0x7fff001ff039 = t639;
    *(uint64_t*)0x7fff001ff038 = v6723;

    // 0x140e3918f: push rbp
    *(uint8_t*)0x7fff001fee87 = t640;
    *(uint8_t*)0x7fff001fee86 = t641;
    *(uint8_t*)0x7fff001fee85 = t642;
    *(uint8_t*)0x7fff001fee84 = t643;
    *(uint8_t*)0x7fff001fee83 = t644;
    *(uint8_t*)0x7fff001fee82 = t645;
    *(uint8_t*)0x7fff001fee81 = t646;
    *(uint64_t*)0x7fff001fee80 = v5858;

    // 0x140e3919e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = t647;
    *(uint8_t*)0x7fff001fee3e = t648;
    *(uint8_t*)0x7fff001fee3d = t649;
    *(uint8_t*)0x7fff001fee3c = t650;
    *(uint8_t*)0x7fff001fee3b = t651;
    *(uint8_t*)0x7fff001fee3a = t652;
    *(uint8_t*)0x7fff001fee39 = t653;
    *(uint64_t*)0x7fff001fee38 = v6784;

    // 0x140e391a7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee47 = t654;
    *(uint8_t*)0x7fff001fee46 = t655;
    *(uint8_t*)0x7fff001fee45 = t656;
    *(uint8_t*)0x7fff001fee44 = t657;
    *(uint8_t*)0x7fff001fee43 = t658;
    *(uint8_t*)0x7fff001fee42 = t659;
    *(uint8_t*)0x7fff001fee41 = t660;
    *(uint64_t*)0x7fff001fee40 = v6797;

    // 0x140e391d5: cmp r14, rax
    *(bytes<0>*)<sym> = t661;

    // 0x140e391d8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee7f = t662;
    *(uint8_t*)0x7fff001fee7f = t662;

    // 0x140e391e9: cmp r14, rax
    *(bytes<0>*)<sym> = t663;

    // 0x140e39222: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6890;

    // 0x140e39235: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee57 = t664;
    *(uint8_t*)0x7fff001fee56 = t665;
    *(uint8_t*)0x7fff001fee55 = t666;
    *(uint8_t*)0x7fff001fee54 = t667;
    *(uint8_t*)0x7fff001fee53 = t668;
    *(uint8_t*)0x7fff001fee52 = t669;
    *(uint8_t*)0x7fff001fee51 = t670;
    *(uint64_t*)0x7fff001fee50 = v6907;

    // 0x140e39241: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001feddf = t671;
    *(uint8_t*)0x7fff001fedde = t672;
    *(uint8_t*)0x7fff001feddd = t673;
    *(uint8_t*)0x7fff001feddc = t674;
    *(uint8_t*)0x7fff001feddb = t675;
    *(uint8_t*)0x7fff001fedda = t676;
    *(uint8_t*)0x7fff001fedd9 = t677;
    *(uint64_t*)0x7fff001fedd8 = v6810;

    // 0x140e39245: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedff = t671;
    *(uint8_t*)0x7fff001fedfe = t672;
    *(uint8_t*)0x7fff001fedfd = t673;
    *(uint8_t*)0x7fff001fedfc = t674;
    *(uint8_t*)0x7fff001fedfb = t675;
    *(uint8_t*)0x7fff001fedfa = t676;
    *(uint8_t*)0x7fff001fedf9 = t677;
    *(uint64_t*)0x7fff001fedf8 = v6810;

    // 0x140e39289: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fedef = t678;
    *(uint8_t*)0x7fff001fedee = t679;
    *(uint8_t*)0x7fff001feded = t680;
    *(uint8_t*)0x7fff001fedec = t681;
    *(uint8_t*)0x7fff001fedeb = t682;
    *(uint8_t*)0x7fff001fedea = t683;
    *(uint8_t*)0x7fff001fede9 = t684;
    *(uint64_t*)0x7fff001fede8 = v6971;

    // 0x140e39297: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001feddf = t685;
    *(uint8_t*)0x7fff001fedde = t686;
    *(uint8_t*)0x7fff001feddd = t687;
    *(uint8_t*)0x7fff001feddc = t688;
    *(uint8_t*)0x7fff001feddb = t689;
    *(uint8_t*)0x7fff001fedda = t690;
    *(uint8_t*)0x7fff001fedd9 = t691;
    *(uint64_t*)0x7fff001fedd8 = v6984;

    // 0x140e392ab: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v6814;

    // 0x140e392c9: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001feddf = t678;
    *(uint8_t*)0x7fff001fedde = t679;
    *(uint8_t*)0x7fff001feddd = t680;
    *(uint8_t*)0x7fff001feddc = t681;
    *(uint8_t*)0x7fff001feddb = t682;
    *(uint8_t*)0x7fff001fedda = t683;
    *(uint8_t*)0x7fff001fedd9 = t684;
    *(uint64_t*)0x7fff001fedd8 = v6971;

    // 0x140e392da: cmp r14, rsi
    *(bytes<0>*)<sym> = t692;

    // 0x140e392ec: cmp r14, rsi
    *(bytes<0>*)<sym> = t693;

    // 0x140e392f2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee68 = v7128;

    // 0x140e3931a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t694;
    *(uint8_t*)0x7fff001fee5e = t695;
    *(uint8_t*)0x7fff001fee5d = t696;
    *(uint8_t*)0x7fff001fee5c = t697;
    *(uint8_t*)0x7fff001fee5b = t698;
    *(uint8_t*)0x7fff001fee5a = t699;
    *(uint8_t*)0x7fff001fee59 = t700;
    *(uint64_t*)0x7fff001fee58 = v7172;

    // 0x140e39362: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee77 = t701;
    *(uint8_t*)0x7fff001fee76 = t702;
    *(uint8_t*)0x7fff001fee75 = t703;
    *(uint8_t*)0x7fff001fee74 = t704;
    *(uint8_t*)0x7fff001fee73 = t705;
    *(uint8_t*)0x7fff001fee72 = t706;
    *(uint8_t*)0x7fff001fee71 = t707;
    *(uint64_t*)0x7fff001fee70 = v7251;

    // 0x140e39379: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v6812;

    // 0x140e39395: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee60 = v6849;

    // 0x140e39399: movzx ecx, bl
    *(bytes<0>*)<sym> = t708;
    *(bytes<0>*)<sym> = t709;

    // 0x140e393db: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fee0f = t710;
    *(uint8_t*)0x7fff001fee0e = t711;
    *(uint8_t*)0x7fff001fee0d = t712;
    *(uint8_t*)0x7fff001fee0c = t713;
    *(uint8_t*)0x7fff001fee0b = t714;
    *(uint8_t*)0x7fff001fee0a = t715;
    *(uint8_t*)0x7fff001fee09 = t716;
    *(uint64_t*)0x7fff001fee08 = v6679;

    // 0x140e3945e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7372;

    // 0x140e394dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaa75e50a0121d0e1;

    // 0x140e394f7: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fee4f = t717;
    *(uint8_t*)0x7fff001fee4e = t718;
    *(uint8_t*)0x7fff001fee4d = t719;
    *(uint8_t*)0x7fff001fee4c = t720;
    *(uint8_t*)0x7fff001fee4b = t721;
    *(uint8_t*)0x7fff001fee4a = t722;
    *(uint8_t*)0x7fff001fee49 = t723;
    *(uint64_t*)0x7fff001fee48 = v7287;

    // 0x140e394fb: cmp rdi, rcx
    *(bytes<0>*)<sym> = t724;

    // 0x140e395ac: mov ecx, edi
    *(bytes<0>*)<sym> = t725;

    // 0x140e395ae: and ecx, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x140e395b0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee1f = t727;
    *(uint8_t*)0x7fff001fee1e = t728;
    *(uint8_t*)0x7fff001fee1d = t729;
    *(uint8_t*)0x7fff001fee1c = t730;
    *(uint8_t*)0x7fff001fee1b = t731;
    *(uint8_t*)0x7fff001fee1a = t732;
    *(uint8_t*)0x7fff001fee19 = t733;
    *(uint64_t*)0x7fff001fee18 = v7980;

    // 0x140e395f4: mov qword ptr [r14 + r15], rcx
    *(uint8_t*)0x7fff001feddf = t734;
    *(uint8_t*)0x7fff001fedde = t735;
    *(uint8_t*)0x7fff001feddd = t736;
    *(uint8_t*)0x7fff001feddc = t737;
    *(uint8_t*)0x7fff001feddb = t738;
    *(uint8_t*)0x7fff001fedda = t739;
    *(uint8_t*)0x7fff001fedd9 = t740;
    *(uint64_t*)0x7fff001fedd8 = v8061;

    // 0x140e39610: cmp r13, rax
    *(bytes<0>*)<sym> = t741;

    // 0x140e39627: movzx eax, bl
    *(bytes<0>*)<sym> = t742;
    *(bytes<0>*)<sym> = t743;

    // 0x140e3964f: and r8d, eax
    *(bytes<0>*)<sym> = t744;

    // 0x140e39652: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee77 = t745;
    *(uint8_t*)0x7fff001fee76 = t746;
    *(uint8_t*)0x7fff001fee75 = t747;
    *(uint8_t*)0x7fff001fee74 = t748;
    *(uint8_t*)0x7fff001fee73 = t749;
    *(uint8_t*)0x7fff001fee72 = t750;
    *(uint8_t*)0x7fff001fee71 = t751;
    *(uint64_t*)0x7fff001fee70 = v8169;

    // 0x140e39660: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee5f = t752;
    *(uint8_t*)0x7fff001fee5e = t753;
    *(uint8_t*)0x7fff001fee5d = t754;
    *(uint8_t*)0x7fff001fee5c = t755;
    *(uint8_t*)0x7fff001fee5b = t756;
    *(uint8_t*)0x7fff001fee5a = t757;
    *(uint8_t*)0x7fff001fee59 = t758;
    *(uint64_t*)0x7fff001fee58 = v8198;

    // 0x140e39729: mov esi, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x140e3973f: movzx esi, sil
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x140e39743: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee27 = t762;
    *(uint8_t*)0x7fff001fee26 = t763;
    *(uint8_t*)0x7fff001fee25 = t764;
    *(uint8_t*)0x7fff001fee24 = t765;
    *(uint8_t*)0x7fff001fee23 = t766;
    *(uint8_t*)0x7fff001fee22 = t767;
    *(uint8_t*)0x7fff001fee21 = t768;
    *(uint64_t*)0x7fff001fee20 = v8467;

    // 0x140e39761: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001fee2f = t769;
    *(uint8_t*)0x7fff001fee2e = t770;
    *(uint8_t*)0x7fff001fee2d = t771;
    *(uint8_t*)0x7fff001fee2c = t772;
    *(uint8_t*)0x7fff001fee2b = t773;
    *(uint8_t*)0x7fff001fee2a = t774;
    *(uint8_t*)0x7fff001fee29 = t775;
    *(uint64_t*)0x7fff001fee28 = v8118;

    // 0x140e39793: cmp r9, rcx
    *(bytes<0>*)<sym> = t776;

    // 0x140e397c2: movzx ecx, dl
    *(bytes<0>*)<sym> = t777;
    *(bytes<0>*)<sym> = t778;

    // 0x140e397c5: and r9d, ecx
    *(bytes<0>*)<sym> = t779;

    // 0x140e397cb: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fee37 = t780;
    *(uint8_t*)0x7fff001fee36 = t781;
    *(uint8_t*)0x7fff001fee35 = t782;
    *(uint8_t*)0x7fff001fee34 = t783;
    *(uint8_t*)0x7fff001fee33 = t784;
    *(uint8_t*)0x7fff001fee32 = t785;
    *(uint8_t*)0x7fff001fee31 = t786;
    *(uint64_t*)0x7fff001fee30 = v8635;

    // 0x140e397d9: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee6f = t787;
    *(uint8_t*)0x7fff001fee6e = t788;
    *(uint8_t*)0x7fff001fee6d = t789;
    *(uint8_t*)0x7fff001fee6c = t790;
    *(uint8_t*)0x7fff001fee6b = t791;
    *(uint8_t*)0x7fff001fee6a = t792;
    *(uint8_t*)0x7fff001fee69 = t793;
    *(uint64_t*)0x7fff001fee68 = v8666;

    // 0x140e398a3: mov r15d, r8d
    *(bytes<0>*)<sym> = t794;

    // 0x140e398bd: movzx ebx, r15b
    *(bytes<0>*)<sym> = t795;
    *(bytes<0>*)<sym> = t796;

    // 0x140e3990a: cmp r15, rax
    *(bytes<0>*)<sym> = t797;

    // 0x140e39938: movzx ecx, r13b
    *(bytes<0>*)<sym> = t798;
    *(bytes<0>*)<sym> = t799;

    // 0x140e3993c: and r8d, ecx
    *(bytes<0>*)<sym> = t800;

    // 0x140e3997d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee67 = t801;
    *(uint8_t*)0x7fff001fee66 = t802;
    *(uint8_t*)0x7fff001fee65 = t803;
    *(uint8_t*)0x7fff001fee64 = t804;
    *(uint8_t*)0x7fff001fee63 = t805;
    *(uint8_t*)0x7fff001fee62 = t806;
    *(uint8_t*)0x7fff001fee61 = t807;
    *(uint64_t*)0x7fff001fee60 = v9083;

    // 0x140e39987: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee57 = t808;
    *(uint8_t*)0x7fff001fee56 = t809;
    *(uint8_t*)0x7fff001fee55 = t810;
    *(uint8_t*)0x7fff001fee54 = t811;
    *(uint8_t*)0x7fff001fee53 = t812;
    *(uint8_t*)0x7fff001fee52 = t813;
    *(uint8_t*)0x7fff001fee51 = t814;
    *(uint64_t*)0x7fff001fee50 = v9193;

    // 0x140e399e4: mov esi, ecx
    *(bytes<0>*)<sym> = t815;

    // 0x140e399ed: movzx esi, sil
    *(bytes<0>*)<sym> = t816;
    *(bytes<0>*)<sym> = t817;

    // 0x140e399f1: and esi, 1
    *(bytes<0>*)<sym> = t818;

    // 0x140e39a02: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee9f = t819;
    *(uint8_t*)0x7fff001fee9e = t820;
    *(uint8_t*)0x7fff001fee9d = t821;
    *(uint8_t*)0x7fff001fee9c = t822;
    *(uint8_t*)0x7fff001fee9b = t823;
    *(uint8_t*)0x7fff001fee9a = t824;
    *(uint8_t*)0x7fff001fee99 = t825;
    *(uint64_t*)0x7fff001fee98 = v9201;

    // 0x140e39a06: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001feea7 = t826;
    *(uint8_t*)0x7fff001feea6 = t827;
    *(uint8_t*)0x7fff001feea5 = t828;
    *(uint8_t*)0x7fff001feea4 = t829;
    *(uint8_t*)0x7fff001feea3 = t830;
    *(uint8_t*)0x7fff001feea2 = t831;
    *(uint8_t*)0x7fff001feea1 = t832;
    *(uint64_t*)0x7fff001feea0 = v9317;

    // 0x140e39a81: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001fef27 = t833;
    *(uint8_t*)0x7fff001fef26 = t834;
    *(uint8_t*)0x7fff001fef25 = t835;
    *(uint8_t*)0x7fff001fef24 = t836;
    *(uint8_t*)0x7fff001fef23 = t837;
    *(uint8_t*)0x7fff001fef22 = t838;
    *(uint8_t*)0x7fff001fef21 = t839;
    *(uint64_t*)0x7fff001fef20 = v9474;

    // 0x140e39ac1: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef8f = t840;
    *(uint8_t*)0x7fff001fef8e = t841;
    *(uint8_t*)0x7fff001fef8d = t842;
    *(uint8_t*)0x7fff001fef8c = t843;
    *(uint8_t*)0x7fff001fef8b = t844;
    *(uint8_t*)0x7fff001fef8a = t845;
    *(uint8_t*)0x7fff001fef89 = t846;
    *(uint64_t*)0x7fff001fef88 = v9547;

    // 0x140e39af7: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff037 = t847;
    *(uint8_t*)0x7fff001ff036 = t848;
    *(uint8_t*)0x7fff001ff035 = t849;
    *(uint8_t*)0x7fff001ff034 = t850;
    *(uint8_t*)0x7fff001ff033 = t851;
    *(uint8_t*)0x7fff001ff032 = t852;
    *(uint8_t*)0x7fff001ff031 = t853;
    *(uint64_t*)0x7fff001ff030 = v9609;

    // 0x140e39b4e: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff03f = t854;
    *(uint8_t*)0x7fff001ff03e = t855;
    *(uint8_t*)0x7fff001ff03d = t856;
    *(uint8_t*)0x7fff001ff03c = t857;
    *(uint8_t*)0x7fff001ff03b = t858;
    *(uint8_t*)0x7fff001ff03a = t859;
    *(uint8_t*)0x7fff001ff039 = t860;
    *(uint64_t*)0x7fff001ff038 = v9702;

    // 0x140e39b6e: mov qword ptr [r12 + 0x1a8], r8
    *(uint8_t*)0x7fff001ff047 = t861;
    *(uint8_t*)0x7fff001ff046 = t862;
    *(uint8_t*)0x7fff001ff045 = t863;
    *(uint8_t*)0x7fff001ff044 = t864;
    *(uint8_t*)0x7fff001ff043 = t865;
    *(uint8_t*)0x7fff001ff042 = t866;
    *(uint8_t*)0x7fff001ff041 = t867;
    *(uint64_t*)0x7fff001ff040 = v9743;

    // 0x1404789d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x47;
    *(uint8_t*)0x7fff001fee91 = 0x89;
    *(uint64_t*)0x7fff001fee90 = 0x1404789d5;
```
