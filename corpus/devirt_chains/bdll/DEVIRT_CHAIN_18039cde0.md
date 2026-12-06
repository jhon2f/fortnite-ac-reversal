# Devirtualized pseudocode — chain bdll_18039cde0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039cde0` |
| seed | `0xccb63a3fb1620a4f` |
| insns_emulated | `3840` |
| expected_insns | `1396` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbd01158ce3b59f55` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1283 |
| raw mem_writes | 6496 |
| stmts after lifting | 3181 |
| constant-only writes before fold | 1442 |
| constant-only writes after fold  | 1442 |
| byte-stores coalesced | 190 |
| stmts killed by DCE | 1032 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef50
   rip = 0xbd01158ce3b59f57
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x1)
    t2 = (v3729 ^ v3727)
    t3 = (v3731 * v3727)
    t4 = (v3742 >> 0x3c)
    t5 = (v3751 >> 0x20)
    t6 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
    t7 = (v3760 ^ v3738)
    t8 = (v3776 * v3727)
    t9 = (v3789 ^ v3787)
   t10 = (v3791 * v3787)
   t11 = (v3802 >> 0x3c)
   t12 = (v3811 >> 0x20)
   t13 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t14 = (v3820 ^ v3798)
   t15 = (v3827 * v3787)
   t16 = (v3783 ^ v3834)
   t17 = (v3847 ^ v3845)
   t18 = (v3849 * v3845)
   t19 = (v3860 >> 0x3c)
   t20 = (v3869 >> 0x20)
   t21 = (v3871 >> (zext<64>(extract<7:0>(v3862)) & 0x3f))
   t22 = (v3885 ^ v3838)
   t23 = (v3878 ^ v3856)
   t24 = (v3894 * v3845)
   t25 = (v3901 ^ v3834)
   t26 = (v3912 ^ v3905)
   t27 = (v3914 | v3887)
   t28 = concat(extract<63:8>(v3993), ((v3998 == 1) ? 0x1 : 0x0))
   t29 = (v4004 ^ v4002)
   t30 = (v4006 * v4002)
   t31 = (v4017 >> 0x3c)
   t32 = (v4026 >> 0x20)
   t33 = (v4028 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t34 = (v4035 ^ v4013)
   t35 = (v4042 * v4002)
   t36 = concat(0x0, (0x1 & ((v3998 == 1) ? 0x1 : 0x0)))
   t37 = (v4049 ^ v3834)
   t38 = concat(0x0, ((v4082 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4089)
   t40 = (v3334 ^ v4092)
   t41 = (v4094 * v4092)
   t42 = (v4105 >> 0x3c)
   t43 = (v4114 >> 0x20)
   t44 = (v4116 >> (zext<64>(extract<7:0>(v4107)) & 0x3f))
   t45 = zext<?>(v4130)
   t46 = (v4123 ^ v4101)
   t47 = (v4151 * v4092)
   t48 = (v4158 ^ v3834)
   t49 = (v4162 - v4169)
   t50 = (v4179 + v4171)
   t51 = (v4181 * v4138)
   t52 = (v4169 + v4398)
   t53 = (v4432 - v4424)
   t54 = (v4646 - v4424)
   t55 = (v4653 - v4455)
   t56 = (v4669 + v4661)
   t57 = (v4424 + v4683)
   t58 = (v4708 ^ v4704)
   t59 = (v4710 * v4704)
   t60 = (v4721 >> 0x3c)
   t61 = (v4730 >> 0x20)
   t62 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t63 = (v4746 - v4696)
   t64 = (v4739 ^ v4717)
   t65 = (v4756 * v4704)
   t66 = (v4769 ^ v4767)
   t67 = (v4771 * v4767)
   t68 = (v4782 >> 0x3c)
   t69 = (v4791 >> 0x20)
   t70 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t71 = (v4800 ^ v4778)
   t72 = (v4807 * v4767)
   t73 = (v4763 ^ v4814)
   t74 = (v4827 ^ v4825)
   t75 = (v4829 * v4825)
   t76 = (v4840 >> 0x3c)
   t77 = (v4849 >> 0x20)
   t78 = (v4851 >> (zext<64>(extract<7:0>(v4842)) & 0x3f))
   t79 = (v4865 ^ v4818)
   t80 = (v4858 ^ v4836)
   t81 = (v4874 * v4825)
   t82 = (v4881 ^ v4814)
   t83 = (v4892 ^ v4885)
   t84 = concat(extract<63:8>(v4885), 0x1)
   t85 = zext<?>(v4903)
   t86 = concat(extract<63:8>(v4904), 0x1)
   t87 = (v4894 | v4867)
   t88 = concat(0x0, ((v4935 == 1) ? 0x1 : 0x0))
   t89 = (v4941 ^ v4939)
   t90 = (v4943 * v4939)
   t91 = (v4954 >> 0x3c)
   t92 = (v4963 >> 0x20)
   t93 = (v4965 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
   t94 = (v4972 ^ v4950)
   t95 = (v4992 * v4939)
   t96 = concat(0x0, (((v4935 == 1) ? 0x1 : 0x0) & 0x1))
   t97 = (v4999 ^ v4814)
   t98 = concat(0x0, ((v5032 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5037)
  t100 = zext<?>(v5040)
  t101 = (v4706 ^ v5048)
  t102 = (v5050 * v5048)
  t103 = (v5061 >> 0x3c)
  t104 = (v5070 >> 0x20)
  t105 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
  t106 = (v5079 ^ v5057)
  t107 = (v5086 * v5048)
  t108 = (v5093 ^ v4814)
  t109 = (v4398 + v3976)
  t110 = (v5120 - v5104)
  t111 = (v5122 - v4455)
  t112 = (v5138 - v4926)
  t113 = (v5154 + v5146)
  t114 = (v5104 + v3687)
  t115 = (v5164 + v4683)
  t116 = (v5172 + v4926)
  t117 = (v5188 + v5180)
  t118 = (v5156 * v5041)
  t119 = (v5190 + v5198)
  t120 = (v4981 - v5225)
  t121 = (v5235 | v4913)
  t122 = concat(extract<63:8>(v5057), 0x1)
  t123 = concat(extract<63:8>(v5057), 0x0)
  t124 = (v5227 * v5291)
  t125 = (v5298 + v5225)
  t126 = -(v5225)
  t127 = (v5325 * v5291)
  t128 = (v5333 + v5225)
  t129 = zext<?>(v5349)
  t130 = (v5310 - v5350)
  t131 = (v5352 * v5291)
  t132 = (v5360 + v5350)
  t133 = (v5418 * v5291)
  t134 = (v5436 + v5444)
  t135 = (v5347 - v5469)
  t136 = (v5484 + v5476)
  t137 = (v5486 * v5291)
  t138 = (v5496 + v5504)
  t139 = -(v5350)
  t140 = (v5540 * v5291)
  t141 = (v5548 + v5350)
  t142 = (v5599 * v5237)
  t143 = (v5609 + v5617)
  t144 = (v5112 - v5650)
  t145 = (v5662 + v5654)
  t146 = (v5664 * v5041)
  t147 = (v5700 + v5672)
  t148 = (v5727 | v3932)
  t149 = (v5745 * v5729)
  t150 = (v5729 * v5751)
  t151 = (v5757 + v5753)
  t152 = (v5753 - v5767)
  t153 = (v5781 + v5779)
  t154 = (v5783 * v5237)
  t155 = (v5747 + v5676)
  t156 = (v5795 + v5767)
  t157 = (v5803 + v5791)
  t158 = (v5819 + v5811)
  t159 = (v5821 + v5202)
  t160 = (v5276 + v5849)
  t161 = (v5855 + v5849)
  t162 = zext<?>(v5882)
  t163 = zext<?>(v5997)
  t164 = zext<?>(v6150)
  t165 = zext<?>(v6189)
  t166 = zext<?>(v6266)
  t167 = zext<?>(v6305)
  t168 = zext<?>(v6344)
  t169 = zext<?>(v6459)
  t170 = zext<?>(v6574)
  t171 = zext<?>(v6613)
  t172 = zext<?>(v6766)
  t173 = zext<?>(v6843)
  t174 = (v5867 & 0xfffffffffffffff0)
  t175 = (v6884 - 0x8)
  t176 = (v6903 + v6901)
  t177 = (v6924 + v6901)
  t178 = (v6905 + 0x17fffb669)
  t179 = (v6953 + v6945)
  t180 = (v6891 - 0x8)
  t181 = (v6965 - 0xc8)
  t182 = (v6993 ^ v6991)
  t183 = concat(extract<63:8>(v5767), (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0))
  t184 = concat(0xb5c4538e8eff6d, ((v7036 == 1) ? 0x1 : 0x0))
  t185 = concat(0xb5c4538e8eff6d, (((v7036 == 1) ? 0x1 : 0x0) | (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0)))
  t186 = zext<?>(v7056)
  t187 = (0xffffffffffffff38 + v6977)
  t188 = (v7059 - v6987)
  t189 = (v7069 - v6995)
  t190 = (v7079 + v7071)
  t191 = (v7081 * v7057)
  t192 = (v6995 + v6987)
  t193 = (v7093 + v7089)
  t194 = (v7111 ^ v7109)
  t195 = (v7113 * v7109)
  t196 = (v7124 >> 0x3c)
  t197 = (v7133 >> 0x20)
  t198 = (v7135 >> (zext<64>(extract<7:0>(v7126)) & 0x3f))
  t199 = (v7142 ^ v7120)
  t200 = (v7158 ^ v7156)
  t201 = (v7160 * v7156)
  t202 = (v7171 >> 0x3c)
  t203 = (v7180 >> 0x20)
  t204 = (v7182 >> (zext<64>(extract<7:0>(v7173)) & 0x3f))
  t205 = (v7149 * v7109)
  t206 = (v7189 ^ v7167)
  t207 = (v7200 * v7156)
  t208 = (v7196 ^ v7207)
  t209 = (v7220 ^ v7218)
  t210 = (v7224 * v7218)
  t211 = (v7235 >> 0x3c)
  t212 = (v7244 >> 0x20)
  t213 = (v7246 >> (zext<64>(extract<7:0>(v7237)) & 0x3f))
  t214 = (v7260 + v7211)
  t215 = (v7253 ^ v7231)
  t216 = (v7270 * v7218)
  t217 = (v7277 ^ v7207)
  t218 = (v7288 ^ v7281)
  t219 = (v7299 ^ v7297)
  t220 = (v7312 * v7297)
  t221 = (v7323 >> 0x3c)
  t222 = (v7332 >> 0x20)
  t223 = (v7334 >> (zext<64>(extract<7:0>(v7325)) & 0x3f))
  t224 = (v7341 ^ v7319)
  t225 = (v7348 * v7297)
  t226 = (v7355 ^ v7207)
  t227 = (v7366 ^ v7359)
  t228 = (v7368 | v7290)
  t229 = concat(0x0, ((v7387 == 1) ? 0x1 : 0x0))
  t230 = (v7393 ^ v7391)
  t231 = (v7395 * v7391)
  t232 = (v7406 >> 0x3c)
  t233 = (v7415 >> 0x20)
  t234 = (v7417 >> (zext<64>(extract<7:0>(v7408)) & 0x3f))
  t235 = (v7424 ^ v7402)
  t236 = (v7431 * v7391)
  t237 = (v7438 ^ v7207)
  t238 = concat(0x0, ((v7464 == 1) ? 0x1 : 0x0))
  t239 = (v7561 ^ v6991)
  t240 = (v7570 - v7563)
  t241 = (v7580 + v7572)
  t242 = (v7582 * v7057)
  t243 = (v7563 + v6987)
  t244 = (v7594 + v7590)
  t245 = (v7625 ^ v6991)
  t246 = (v7634 - v7627)
  t247 = (v7644 + v7636)
  t248 = (v7646 * v7057)
  t249 = (v7627 + v6987)
  t250 = (v7658 + v7654)
  t251 = (v7674 ^ v6991)
  t252 = (v7683 + v7676)
  t253 = zext<?>(v7706)
  t254 = (v7707 * v7262)
  t255 = (v7718 ^ v6991)
  t256 = (v7727 - v7720)
  t257 = (v7737 + v7729)
  t258 = (v7739 * v7057)
  t259 = (v7720 + v6987)
  t260 = (v7751 + v7747)
  t261 = (v7767 ^ v6991)
  t262 = (v7776 - v7769)
  t263 = (v7786 + v7778)
  t264 = (v7788 * v7057)
  t265 = (v7769 + v6987)
  t266 = (v7800 + v7796)
  t267 = (v7827 ^ v6991)
  t268 = (v7061 - v7829)
  t269 = (v7844 + v7836)
  t270 = (v7846 * v7057)
  t271 = (v7829 + v6987)
  t272 = (v7858 + v7854)
  t273 = (v7546 + v7714)
  t274 = concat(0x0, (((~(v7915) & ~(v7919)) == 1) ? 0x1 : 0x0))
  t275 = (v7927 ^ v7925)
  t276 = (v7929 * v7925)
  t277 = (v7940 >> 0x3c)
  t278 = (v7949 >> 0x20)
  t279 = (v7951 >> (zext<64>(extract<7:0>(v7942)) & 0x3f))
  t280 = (v7958 ^ v7936)
  t281 = (v7974 * v7925)
  t282 = (v7987 ^ v7985)
  t283 = (v7989 * v7985)
  t284 = (v8000 >> 0x3c)
  t285 = (v8009 >> 0x20)
  t286 = (v8011 >> (zext<64>(extract<7:0>(v8002)) & 0x3f))
  t287 = (v8018 ^ v7996)
  t288 = (v8025 * v7985)
  t289 = (v7981 ^ v8032)
  t290 = (v8045 ^ v8043)
  t291 = (v8047 * v8043)
  t292 = (v8058 >> 0x3c)
  t293 = (v8067 >> 0x20)
  t294 = (v8069 >> (zext<64>(extract<7:0>(v8060)) & 0x3f))
  t295 = (v8083 ^ v8036)
  t296 = (v8076 ^ v8054)
  t297 = (v8092 * v8043)
  t298 = (v8099 ^ v8032)
  t299 = (v8110 ^ v8103)
  t300 = zext<?>(v8119)
  t301 = zext<?>(v8124)
  t302 = zext<?>(v8133)
  t303 = (v8147 - v7714)
  t304 = (v8149 + 0x60566)
  t305 = (v8170 * v8134)
  t306 = (v8112 | v8085)
  t307 = concat(extract<63:8>(v8195), ((v8200 == 1) ? 0x1 : 0x0))
  t308 = (v8206 ^ v8204)
  t309 = (v8208 * v8204)
  t310 = (v8219 >> 0x3c)
  t311 = (v8228 >> 0x20)
  t312 = (v8230 >> (zext<64>(extract<7:0>(v8221)) & 0x3f))
  t313 = (v8237 ^ v8215)
  t314 = (v8244 * v8204)
  t315 = concat(0x0, ((((~(v7915) & ~(v7919)) == 1) ? 0x1 : 0x0) & ((v8200 == 1) ? 0x1 : 0x0)))
  t316 = (v8251 ^ v8032)
  t317 = concat(0x0, ((v8284 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v8291)
  t319 = (v7531 ^ v8294)
  t320 = (v8296 * v8294)
  t321 = (v8307 >> 0x3c)
  t322 = (v8316 >> 0x20)
  t323 = (v8318 >> (zext<64>(extract<7:0>(v8309)) & 0x3f))
  t324 = zext<?>(v8332)
  t325 = (v8325 ^ v8303)
  t326 = (v8353 * v8294)
  t327 = (v8360 ^ v8032)
  t328 = (v8157 + v8182)
  t329 = (v8364 - v8371)
  t330 = (v8381 + v8373)
  t331 = (v8383 * v8340)
  t332 = zext<?>(v8615)
  t333 = concat(0x59452e8d5ada59, (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0))
  t334 = concat(extract<63:8>(v8616), (extract<7:0>(v8122) & (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0)))
  t335 = (v8371 + v8600)
  t336 = (v8635 - v8627)
  t337 = zext<?>(v8646)
  t338 = (v8637 * v8647)
  t339 = (v8851 - v8627)
  t340 = (v8858 - v8660)
  t341 = (v8874 + v8866)
  t342 = (v8627 + v8888)
  t343 = (v8913 ^ v8909)
  t344 = (v8915 * v8909)
  t345 = (v8926 >> 0x3c)
  t346 = (v8935 >> 0x20)
  t347 = (v8937 >> (zext<64>(extract<7:0>(v8928)) & 0x3f))
  t348 = (v8951 - v8901)
  t349 = (v8944 ^ v8922)
  t350 = (v8961 * v8909)
  t351 = (v8974 ^ v8972)
  t352 = (v8976 * v8972)
  t353 = (v8987 >> 0x3c)
  t354 = (v8996 >> 0x20)
  t355 = (v8998 >> (zext<64>(extract<7:0>(v8989)) & 0x3f))
  t356 = (v9005 ^ v8983)
  t357 = (v9012 * v8972)
  t358 = (v8968 ^ v9019)
  t359 = (v9032 ^ v9030)
  t360 = (v9034 * v9030)
  t361 = (v9045 >> 0x3c)
  t362 = (v9054 >> 0x20)
  t363 = (v9056 >> (zext<64>(extract<7:0>(v9047)) & 0x3f))
  t364 = (v9070 ^ v9023)
  t365 = (v9063 ^ v9041)
  t366 = (v9079 * v9030)
  t367 = (v9086 ^ v9019)
  t368 = (v9097 ^ v9090)
  t369 = concat(extract<63:8>(v9090), (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v9108)
  t371 = concat(extract<63:8>(v9109), ((((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0) & v8612))
  t372 = zext<?>(v9119)
  t373 = (v8953 * v9120)
  t374 = (v9099 | v9072)
  t375 = concat(extract<63:8>(v9120), ((v9142 == 1) ? 0x1 : 0x0))
  t376 = (v9148 ^ v9146)
  t377 = (v9150 * v9146)
  t378 = (v9161 >> 0x3c)
  t379 = (v9170 >> 0x20)
  t380 = (v9172 >> (zext<64>(extract<7:0>(v9163)) & 0x3f))
  t381 = (v9179 ^ v9157)
  t382 = (v9199 * v9146)
  t383 = concat(extract<63:8>(v9120), (((v9142 == 1) ? 0x1 : 0x0) & (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0)))
  t384 = (v9206 ^ v9019)
  t385 = concat(0x0, ((v9239 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v9244)
  t387 = zext<?>(v9247)
  t388 = (v8911 ^ v9255)
  t389 = (v9257 * v9255)
  t390 = (v9268 >> 0x3c)
  t391 = (v9277 >> 0x20)
  t392 = (v9279 >> (zext<64>(extract<7:0>(v9270)) & 0x3f))
  t393 = (v9286 ^ v9264)
  t394 = (v9293 * v9255)
  t395 = (v9300 ^ v9019)
  t396 = (v8600 + v8178)
  t397 = (v9304 - v7714)
  t398 = (v9327 - v9311)
  t399 = (v9329 - v8660)
  t400 = (v9345 - v9133)
  t401 = (v9361 + v9353)
  t402 = (v9311 + v7885)
  t403 = (v9371 + v8888)
  t404 = (v9379 + v9133)
  t405 = (v9395 + v9387)
  t406 = (v9363 * v9248)
  t407 = (v9397 + v9405)
  t408 = zext<?>(v9428)
  t409 = concat(extract<63:8>(v9429), ~(extract<7:0>(v9426)))
  t410 = (v9188 - v9433)
  t411 = (v9443 | v9120)
  t412 = concat(0x0, ((v7036 == 1) ? 0x1 : 0x0))
  t413 = concat(extract<63:8>(v9429), (~(extract<7:0>(v9426)) | ((v7036 == 1) ? 0x1 : 0x0)))
  t414 = concat(extract<63:8>(v9264), 0x1)
  t415 = concat(extract<63:8>(v9264), (0x1 | ((v7036 == 1) ? 0x1 : 0x0)))
  t416 = concat(extract<63:8>(v9264), ((0x1 | ((v7036 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v9426)) | ((v7036 == 1) ? 0x1 : 0x0))))
  t417 = zext<?>(v9498)
  t418 = (v9499 | v9445)
  t419 = (v9435 * v9501)
  t420 = (v9508 + v9433)
  t421 = (v9533 - v9433)
  t422 = (v9535 * v9501)
  t423 = (v9543 + v9433)
  t424 = zext<?>(v9559)
  t425 = (v9520 - v9560)
  t426 = (v9562 * v9501)
  t427 = (v9570 + v9560)
  t428 = (v9593 ^ v9426)
  t429 = (v9606 - v9604)
  t430 = (v9608 - v9597)
  t431 = (v9626 + v9624)
  t432 = (v9597 + v9604)
  t433 = (v9644 + v9636)
  t434 = (v9628 * v9501)
  t435 = (v9646 + v9654)
  t436 = (v9677 ^ v9595)
  t437 = (v9557 - v9679)
  t438 = (v9694 + v9686)
  t439 = (v9704 + v9679)
  t440 = (v9696 * v9501)
  t441 = (v9706 + v9714)
  t442 = (v9748 - v9560)
  t443 = (v9750 * v9501)
  t444 = (v9758 + v9560)
  t445 = (v9781 ^ v9595)
  t446 = (v9790 ^ v9595)
  t447 = (v9792 - v9783)
  t448 = (v9807 + v9799)
  t449 = (v9817 + v9783)
  t450 = (v9809 * v9445)
  t451 = (v9819 + v9827)
  t452 = (v9850 - v7714)
  t453 = (v9852 * v9120)
  t454 = (v9319 - v9860)
  t455 = (v9872 + v9864)
  t456 = (v9874 * v9248)
  t457 = (v9888 + v9886)
  t458 = (v9890 + v9860)
  t459 = (v9908 + v9906)
  t460 = (v9910 + v9882)
  t461 = (v9937 | v8134)
  t462 = (v9955 * v9939)
  t463 = (v9939 * v9961)
  t464 = (v9967 + v9963)
  t465 = (v9969 * v9948)
  t466 = (v9963 - v9977)
  t467 = (v9991 + v9989)
  t468 = (v9993 * v9445)
  t469 = (v9957 + v9886)
  t470 = (v10005 + v9977)
  t471 = (v10013 + v10001)
  t472 = (v10029 + v10021)
  t473 = (v10031 + v9409)
  t474 = (v6979 + 0xc8)
  t475 = (v10047 + 0x8)
  t476 = (v10059 - 0x8)
  t477 = (v10061 + 0x8)
  t478 = (0x1c0 + v10136)
  t479 = (v10137 - 0x8)
  t480 = (v10139 - 0x8)
  t481 = (v10151 - 0x8)
  t482 = (v10163 - 0x8)
  t483 = (v10175 - 0x8)
  t484 = (v10187 - 0x8)
  t485 = (v10199 - 0x30)
  t486 = zext<?>(v10223)
  t487 = zext<?>(v10228)
  t488 = (v10233 * v10231)
  t489 = (v10239 >> 0x20)
  t490 = (v10248 >> 0x3c)
  t491 = (v10241 >> (zext<64>(extract<7:0>(v10250)) & 0x3f))
  t492 = (v10257 ^ v10235)
  t493 = (v10266 * v10231)
  t494 = (v10273 ^ v10219)
  t495 = (v10284 * v10277)
  t496 = -(v10286)
  t497 = (v10300 * v10277)
  t498 = (v10315 ^ v10306)
  t499 = (v10324 * v10277)
  t500 = (v10330 ^ v10326)
  t501 = (v10332 * v10317)
  t502 = (v10211 - 0x8)
  t503 = extract<63:56>(v2059)
  t504 = extract<55:48>(v2059)
  t505 = extract<47:40>(v2059)
  t506 = extract<39:32>(v2059)
  t507 = extract<31:24>(v2059)
  t508 = extract<23:16>(v2059)
  t509 = extract<15:8>(v2059)
  t510 = extract<63:56>(v2050)
  t511 = extract<55:48>(v2050)
  t512 = extract<47:40>(v2050)
  t513 = extract<39:32>(v2050)
  t514 = extract<31:24>(v2050)
  t515 = extract<23:16>(v2050)
  t516 = extract<15:8>(v2050)
  t517 = extract<63:56>(v2056)
  t518 = extract<55:48>(v2056)
  t519 = extract<47:40>(v2056)
  t520 = extract<39:32>(v2056)
  t521 = extract<31:24>(v2056)
  t522 = extract<23:16>(v2056)
  t523 = extract<15:8>(v2056)
  t524 = extract<63:56>(v2048)
  t525 = extract<55:48>(v2048)
  t526 = extract<47:40>(v2048)
  t527 = extract<39:32>(v2048)
  t528 = extract<31:24>(v2048)
  t529 = extract<23:16>(v2048)
  t530 = extract<15:8>(v2048)
  t531 = extract<63:56>(v2049)
  t532 = extract<55:48>(v2049)
  t533 = extract<47:40>(v2049)
  t534 = extract<39:32>(v2049)
  t535 = extract<31:24>(v2049)
  t536 = extract<23:16>(v2049)
  t537 = extract<15:8>(v2049)
  t538 = extract<63:56>(v2055)
  t539 = extract<55:48>(v2055)
  t540 = extract<47:40>(v2055)
  t541 = extract<39:32>(v2055)
  t542 = extract<31:24>(v2055)
  t543 = extract<23:16>(v2055)
  t544 = extract<15:8>(v2055)
  t545 = extract<63:56>(v2054)
  t546 = extract<55:48>(v2054)
  t547 = extract<47:40>(v2054)
  t548 = extract<39:32>(v2054)
  t549 = extract<31:24>(v2054)
  t550 = extract<23:16>(v2054)
  t551 = extract<15:8>(v2054)
  t552 = extract<63:56>(v2051)
  t553 = extract<55:48>(v2051)
  t554 = extract<47:40>(v2051)
  t555 = extract<39:32>(v2051)
  t556 = extract<31:24>(v2051)
  t557 = extract<23:16>(v2051)
  t558 = extract<15:8>(v2051)
  t559 = extract<63:56>(v2247)
  t560 = extract<55:48>(v2247)
  t561 = extract<47:40>(v2247)
  t562 = extract<39:32>(v2247)
  t563 = extract<31:24>(v2247)
  t564 = extract<23:16>(v2247)
  t565 = extract<15:8>(v2247)
  t566 = extract<63:56>(v2058)
  t567 = extract<55:48>(v2058)
  t568 = extract<47:40>(v2058)
  t569 = extract<39:32>(v2058)
  t570 = extract<31:24>(v2058)
  t571 = extract<23:16>(v2058)
  t572 = extract<15:8>(v2058)
  t573 = extract<63:56>(v2053)
  t574 = extract<55:48>(v2053)
  t575 = extract<47:40>(v2053)
  t576 = extract<39:32>(v2053)
  t577 = extract<31:24>(v2053)
  t578 = extract<23:16>(v2053)
  t579 = extract<15:8>(v2053)
  t580 = extract<63:56>(v2057)
  t581 = extract<55:48>(v2057)
  t582 = extract<47:40>(v2057)
  t583 = extract<39:32>(v2057)
  t584 = extract<31:24>(v2057)
  t585 = extract<23:16>(v2057)
  t586 = extract<15:8>(v2057)
  t587 = extract<63:56>(v3269)
  t588 = extract<55:48>(v3269)
  t589 = extract<47:40>(v3269)
  t590 = extract<39:32>(v3269)
  t591 = extract<31:24>(v3269)
  t592 = extract<23:16>(v3269)
  t593 = extract<15:8>(v3269)
  t594 = extract<63:56>(v3295)
  t595 = extract<55:48>(v3295)
  t596 = extract<47:40>(v3295)
  t597 = extract<39:32>(v3295)
  t598 = extract<31:24>(v3295)
  t599 = extract<23:16>(v3295)
  t600 = extract<15:8>(v3295)
  t601 = extract<63:56>(v3321)
  t602 = extract<55:48>(v3321)
  t603 = extract<47:40>(v3321)
  t604 = extract<39:32>(v3321)
  t605 = extract<31:24>(v3321)
  t606 = extract<23:16>(v3321)
  t607 = extract<15:8>(v3321)
  t608 = (v4060 - v4067)
  t609 = (0x1 & ((v3998 == 1) ? 0x1 : 0x0))
  t610 = zext<?>(v4088)
  t611 = (extract<31:0>(v4086) & v4089)
  t612 = extract<63:56>(v4131)
  t613 = extract<55:48>(v4131)
  t614 = extract<47:40>(v4131)
  t615 = extract<39:32>(v4131)
  t616 = extract<31:24>(v4130)
  t617 = extract<23:16>(v4130)
  t618 = extract<15:8>(v4130)
  t619 = extract<63:56>(v4683)
  t620 = extract<55:48>(v4683)
  t621 = extract<47:40>(v4683)
  t622 = extract<39:32>(v4683)
  t623 = extract<31:24>(v4683)
  t624 = extract<23:16>(v4683)
  t625 = extract<15:8>(v4683)
  t626 = extract<31:0>(v4901)
  t627 = extract<31:24>(v4981)
  t628 = extract<23:16>(v4981)
  t629 = extract<15:8>(v4981)
  t630 = extract<31:0>(v4981)
  t631 = (v5010 - v5017)
  t632 = (((v4935 == 1) ? 0x1 : 0x0) & 0x1)
  t633 = zext<?>(v5036)
  t634 = (extract<31:0>(v5034) & v5037)
  t635 = extract<63:56>(v5202)
  t636 = extract<55:48>(v5202)
  t637 = extract<47:40>(v5202)
  t638 = extract<39:32>(v5202)
  t639 = extract<31:24>(v5202)
  t640 = extract<23:16>(v5202)
  t641 = extract<15:8>(v5202)
  t642 = extract<63:56>(v5302)
  t643 = extract<55:48>(v5302)
  t644 = extract<47:40>(v5302)
  t645 = extract<39:32>(v5302)
  t646 = extract<31:24>(v5302)
  t647 = extract<23:16>(v5302)
  t648 = extract<15:8>(v5302)
  t649 = extract<31:0>(v5347)
  t650 = extract<63:56>(v5364)
  t651 = extract<55:48>(v5364)
  t652 = extract<47:40>(v5364)
  t653 = extract<39:32>(v5364)
  t654 = extract<31:24>(v5364)
  t655 = extract<23:16>(v5364)
  t656 = extract<15:8>(v5364)
  t657 = extract<63:56>(v5448)
  t658 = extract<55:48>(v5448)
  t659 = extract<47:40>(v5448)
  t660 = extract<39:32>(v5448)
  t661 = extract<31:24>(v5448)
  t662 = extract<23:16>(v5448)
  t663 = extract<15:8>(v5448)
  t664 = extract<63:56>(v5508)
  t665 = extract<55:48>(v5508)
  t666 = extract<47:40>(v5508)
  t667 = extract<39:32>(v5508)
  t668 = extract<31:24>(v5508)
  t669 = extract<23:16>(v5508)
  t670 = extract<15:8>(v5508)
  t671 = extract<63:56>(v5345)
  t672 = extract<55:48>(v5345)
  t673 = extract<47:40>(v5345)
  t674 = extract<39:32>(v5345)
  t675 = extract<31:24>(v5345)
  t676 = extract<23:16>(v5345)
  t677 = extract<15:8>(v5345)
  t678 = extract<63:56>(v5552)
  t679 = extract<55:48>(v5552)
  t680 = extract<47:40>(v5552)
  t681 = extract<39:32>(v5552)
  t682 = extract<31:24>(v5552)
  t683 = extract<23:16>(v5552)
  t684 = extract<15:8>(v5552)
  t685 = extract<63:56>(v5621)
  t686 = extract<55:48>(v5621)
  t687 = extract<47:40>(v5621)
  t688 = extract<39:32>(v5621)
  t689 = extract<31:24>(v5621)
  t690 = extract<23:16>(v5621)
  t691 = extract<15:8>(v5621)
  t692 = extract<63:56>(v5708)
  t693 = extract<55:48>(v5708)
  t694 = extract<47:40>(v5708)
  t695 = extract<39:32>(v5708)
  t696 = extract<31:24>(v5708)
  t697 = extract<23:16>(v5708)
  t698 = extract<15:8>(v5708)
  t699 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5279, v5280, v5281, v5282, v5283, v5284, v5285, v5286)
  t700 = concat(v5313, v5314, v5315, v5316, v5317, v5318, v5319, v5320, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t701 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t702 = concat(v5457, v5458, v5459, v5460, v5461, v5462, v5463, v5464, v5373, v5374, v5375, v5376, v5377, v5378, v5379, v5380)
  t703 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t704 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t705 = concat(v5517, v5518, v5519, v5520, v5521, v5522, v5523, v5524, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t706 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t707 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t708 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t709 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5528, v5529, v5530, v5531, v5532, v5533, v5534, v5535)
  t710 = concat(v5630, v5631, v5632, v5633, v5634, v5635, v5636, v5637, v5561, v5562, v5563, v5564, v5565, v5566, v5567, v5568)
  t711 = extract<63:56>(v6905)
  t712 = extract<55:48>(v6905)
  t713 = extract<47:40>(v6905)
  t714 = extract<39:32>(v6905)
  t715 = extract<31:24>(v6905)
  t716 = extract<23:16>(v6905)
  t717 = extract<15:8>(v6905)
  t718 = extract<63:56>(v6926)
  t719 = extract<55:48>(v6926)
  t720 = extract<47:40>(v6926)
  t721 = extract<39:32>(v6926)
  t722 = extract<31:24>(v6926)
  t723 = extract<23:16>(v6926)
  t724 = extract<15:8>(v6926)
  t725 = extract<63:56>(v5845)
  t726 = extract<55:48>(v5845)
  t727 = extract<47:40>(v5845)
  t728 = extract<39:32>(v5845)
  t729 = extract<31:24>(v5845)
  t730 = extract<23:16>(v5845)
  t731 = extract<15:8>(v5845)
  t732 = (v6991 - v7002)
  t733 = (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0)
  t734 = (v6991 - v7018)
  t735 = (v6991 - v7032)
  t736 = ((v7036 == 1) ? 0x1 : 0x0)
  t737 = (((v7036 == 1) ? 0x1 : 0x0) | (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0))
  t738 = zext<?>(v7055)
  t739 = extract<63:56>(v7222)
  t740 = extract<55:48>(v7222)
  t741 = extract<47:40>(v7222)
  t742 = extract<39:32>(v7222)
  t743 = extract<31:24>(v7222)
  t744 = extract<23:16>(v7222)
  t745 = extract<15:8>(v7222)
  t746 = (v7442 - v7449)
  t747 = extract<63:56>(v7466)
  t748 = extract<55:48>(v7466)
  t749 = extract<47:40>(v7466)
  t750 = extract<39:32>(v7466)
  t751 = extract<31:24>(v7466)
  t752 = extract<23:16>(v7466)
  t753 = extract<15:8>(v7466)
  t754 = extract<63:56>(v7492)
  t755 = extract<55:48>(v7492)
  t756 = extract<47:40>(v7492)
  t757 = extract<39:32>(v7492)
  t758 = extract<31:24>(v7492)
  t759 = extract<23:16>(v7492)
  t760 = extract<15:8>(v7492)
  t761 = extract<63:56>(v7505)
  t762 = extract<55:48>(v7505)
  t763 = extract<47:40>(v7505)
  t764 = extract<39:32>(v7505)
  t765 = extract<31:24>(v7505)
  t766 = extract<23:16>(v7505)
  t767 = extract<15:8>(v7505)
  t768 = extract<63:56>(v7518)
  t769 = extract<55:48>(v7518)
  t770 = extract<47:40>(v7518)
  t771 = extract<39:32>(v7518)
  t772 = extract<31:24>(v7518)
  t773 = extract<23:16>(v7518)
  t774 = extract<15:8>(v7518)
  t775 = extract<63:56>(v7533)
  t776 = extract<55:48>(v7533)
  t777 = extract<47:40>(v7533)
  t778 = extract<39:32>(v7533)
  t779 = extract<31:24>(v7533)
  t780 = extract<23:16>(v7533)
  t781 = extract<15:8>(v7533)
  t782 = extract<63:56>(v6882)
  t783 = extract<55:48>(v6882)
  t784 = extract<47:40>(v6882)
  t785 = extract<39:32>(v6882)
  t786 = extract<31:24>(v6882)
  t787 = extract<23:16>(v6882)
  t788 = extract<15:8>(v6882)
  t789 = extract<63:56>(v7685)
  t790 = extract<55:48>(v7685)
  t791 = extract<47:40>(v7685)
  t792 = extract<39:32>(v7685)
  t793 = extract<31:24>(v7685)
  t794 = extract<23:16>(v7685)
  t795 = extract<15:8>(v7685)
  t796 = (extract<31:0>(v7559) & extract<31:0>(v7389))
  t797 = extract<63:56>(v7866)
  t798 = extract<55:48>(v7866)
  t799 = extract<47:40>(v7866)
  t800 = extract<39:32>(v7866)
  t801 = extract<31:24>(v7866)
  t802 = extract<23:16>(v7866)
  t803 = extract<15:8>(v7866)
  t804 = extract<63:56>(v7885)
  t805 = extract<55:48>(v7885)
  t806 = extract<47:40>(v7885)
  t807 = extract<39:32>(v7885)
  t808 = extract<31:24>(v7885)
  t809 = extract<23:16>(v7885)
  t810 = extract<15:8>(v7885)
  t811 = (v6991 - v7904)
  t812 = extract<31:0>(v7921)
  t813 = (v8119 & extract<31:0>(v7923))
  t814 = extract<7:0>(v8124)
  t815 = zext<?>(v8132)
  t816 = extract<63:56>(v8134)
  t817 = extract<55:48>(v8134)
  t818 = extract<47:40>(v8134)
  t819 = extract<39:32>(v8134)
  t820 = extract<31:24>(v8133)
  t821 = extract<23:16>(v8133)
  t822 = extract<15:8>(v8133)
  t823 = extract<63:56>(v7714)
  t824 = extract<55:48>(v7714)
  t825 = extract<47:40>(v7714)
  t826 = extract<39:32>(v7714)
  t827 = extract<31:24>(v7714)
  t828 = extract<23:16>(v7714)
  t829 = extract<15:8>(v7714)
  t830 = extract<63:56>(v8178)
  t831 = extract<55:48>(v8178)
  t832 = extract<47:40>(v8178)
  t833 = extract<39:32>(v8178)
  t834 = extract<31:24>(v8178)
  t835 = extract<23:16>(v8178)
  t836 = extract<15:8>(v8178)
  t837 = (v8262 - v8269)
  t838 = ((((~(v7915) & ~(v7919)) == 1) ? 0x1 : 0x0) & ((v8200 == 1) ? 0x1 : 0x0))
  t839 = zext<?>(v8290)
  t840 = (extract<31:0>(v8288) & v8291)
  t841 = extract<63:56>(v8333)
  t842 = extract<55:48>(v8333)
  t843 = extract<47:40>(v8333)
  t844 = extract<39:32>(v8333)
  t845 = extract<31:24>(v8332)
  t846 = extract<23:16>(v8332)
  t847 = extract<15:8>(v8332)
  t848 = extract<63:56>(v8122)
  t849 = extract<55:48>(v8122)
  t850 = extract<47:40>(v8122)
  t851 = extract<39:32>(v8122)
  t852 = extract<31:24>(v8122)
  t853 = extract<23:16>(v8122)
  t854 = extract<15:8>(v8122)
  t855 = extract<31:0>(v8122)
  t856 = (extract<7:0>(v8122) & (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0))
  t857 = zext<?>(v8645)
  t858 = extract<63:56>(v8647)
  t859 = extract<55:48>(v8647)
  t860 = extract<47:40>(v8647)
  t861 = extract<39:32>(v8647)
  t862 = extract<31:24>(v8646)
  t863 = extract<23:16>(v8646)
  t864 = extract<15:8>(v8646)
  t865 = extract<63:56>(v8888)
  t866 = extract<55:48>(v8888)
  t867 = extract<47:40>(v8888)
  t868 = extract<39:32>(v8888)
  t869 = extract<31:24>(v8888)
  t870 = extract<23:16>(v8888)
  t871 = extract<15:8>(v8888)
  t872 = extract<31:0>(v9106)
  t873 = ((((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0) & v8612)
  t874 = zext<?>(v9118)
  t875 = extract<63:56>(v9120)
  t876 = extract<55:48>(v9120)
  t877 = extract<47:40>(v9120)
  t878 = extract<39:32>(v9120)
  t879 = extract<31:24>(v9119)
  t880 = extract<23:16>(v9119)
  t881 = extract<15:8>(v9119)
  t882 = extract<31:24>(v9188)
  t883 = extract<23:16>(v9188)
  t884 = extract<15:8>(v9188)
  t885 = extract<31:0>(v9188)
  t886 = (v9217 - v9224)
  t887 = (((v9142 == 1) ? 0x1 : 0x0) & (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0))
  t888 = zext<?>(v9243)
  t889 = (extract<31:0>(v9241) & v9244)
  t890 = extract<31:0>(v9426)
  t891 = extract<63:56>(v9409)
  t892 = extract<55:48>(v9409)
  t893 = extract<47:40>(v9409)
  t894 = extract<39:32>(v9409)
  t895 = extract<31:24>(v9409)
  t896 = extract<23:16>(v9409)
  t897 = extract<15:8>(v9409)
  t898 = ((0x1 | ((v7036 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v9426)) | ((v7036 == 1) ? 0x1 : 0x0)))
  t899 = zext<?>(v9497)
  t900 = extract<63:56>(v9512)
  t901 = extract<55:48>(v9512)
  t902 = extract<47:40>(v9512)
  t903 = extract<39:32>(v9512)
  t904 = extract<31:24>(v9512)
  t905 = extract<23:16>(v9512)
  t906 = extract<15:8>(v9512)
  t907 = extract<31:0>(v9557)
  t908 = extract<63:56>(v9574)
  t909 = extract<55:48>(v9574)
  t910 = extract<47:40>(v9574)
  t911 = extract<39:32>(v9574)
  t912 = extract<31:24>(v9574)
  t913 = extract<23:16>(v9574)
  t914 = extract<15:8>(v9574)
  t915 = extract<63:56>(v9658)
  t916 = extract<55:48>(v9658)
  t917 = extract<47:40>(v9658)
  t918 = extract<39:32>(v9658)
  t919 = extract<31:24>(v9658)
  t920 = extract<23:16>(v9658)
  t921 = extract<15:8>(v9658)
  t922 = extract<63:56>(v9718)
  t923 = extract<55:48>(v9718)
  t924 = extract<47:40>(v9718)
  t925 = extract<39:32>(v9718)
  t926 = extract<31:24>(v9718)
  t927 = extract<23:16>(v9718)
  t928 = extract<15:8>(v9718)
  t929 = extract<63:56>(v9555)
  t930 = extract<55:48>(v9555)
  t931 = extract<47:40>(v9555)
  t932 = extract<39:32>(v9555)
  t933 = extract<31:24>(v9555)
  t934 = extract<23:16>(v9555)
  t935 = extract<15:8>(v9555)
  t936 = extract<63:56>(v9762)
  t937 = extract<55:48>(v9762)
  t938 = extract<47:40>(v9762)
  t939 = extract<39:32>(v9762)
  t940 = extract<31:24>(v9762)
  t941 = extract<23:16>(v9762)
  t942 = extract<15:8>(v9762)
  t943 = extract<63:56>(v9831)
  t944 = extract<55:48>(v9831)
  t945 = extract<47:40>(v9831)
  t946 = extract<39:32>(v9831)
  t947 = extract<31:24>(v9831)
  t948 = extract<23:16>(v9831)
  t949 = extract<15:8>(v9831)
  t950 = extract<63:56>(v9918)
  t951 = extract<55:48>(v9918)
  t952 = extract<47:40>(v9918)
  t953 = extract<39:32>(v9918)
  t954 = extract<31:24>(v9918)
  t955 = extract<23:16>(v9918)
  t956 = extract<15:8>(v9918)
  t957 = extract<63:56>(v10099)
  t958 = extract<55:48>(v10099)
  t959 = extract<47:40>(v10099)
  t960 = extract<39:32>(v10099)
  t961 = extract<31:24>(v10099)
  t962 = extract<23:16>(v10099)
  t963 = extract<15:8>(v10099)
  t964 = extract<63:56>(v10115)
  t965 = extract<55:48>(v10115)
  t966 = extract<47:40>(v10115)
  t967 = extract<39:32>(v10115)
  t968 = extract<31:24>(v10115)
  t969 = extract<23:16>(v10115)
  t970 = extract<15:8>(v10115)
  t971 = extract<63:56>(v10073)
  t972 = extract<55:48>(v10073)
  t973 = extract<47:40>(v10073)
  t974 = extract<39:32>(v10073)
  t975 = extract<31:24>(v10073)
  t976 = extract<23:16>(v10073)
  t977 = extract<15:8>(v10073)
  t978 = extract<63:56>(v10129)
  t979 = extract<55:48>(v10129)
  t980 = extract<47:40>(v10129)
  t981 = extract<39:32>(v10129)
  t982 = extract<31:24>(v10129)
  t983 = extract<23:16>(v10129)
  t984 = extract<15:8>(v10129)
  t985 = extract<63:56>(v10107)
  t986 = extract<55:48>(v10107)
  t987 = extract<47:40>(v10107)
  t988 = extract<39:32>(v10107)
  t989 = extract<31:24>(v10107)
  t990 = extract<23:16>(v10107)
  t991 = extract<15:8>(v10107)
  t992 = extract<31:0>(v10089)
  t993 = extract<7:0>(v10221)
  t994 = (0x2 * extract<7:0>(v10221))
  t995 = (0x3 * extract<7:0>(v10221))
  t996 = (0x4 * extract<7:0>(v10221))
  t997 = (0x5 * extract<7:0>(v10221))
  t998 = (0x6 * extract<7:0>(v10221))
  t999 = (0x7 * extract<7:0>(v10221))
  t1000 = (0x8 * extract<7:0>(v10221))
  t1001 = (0x9 * extract<7:0>(v10221))
  t1002 = (0xa * extract<7:0>(v10221))
  t1003 = (0xb * extract<7:0>(v10221))
  t1004 = (0xc * extract<7:0>(v10221))
  t1005 = (0xd * extract<7:0>(v10221))
  t1006 = (0xe * extract<7:0>(v10221))
  t1007 = (0xf * extract<7:0>(v10221))
  t1008 = (0x10 * extract<7:0>(v10221))
  t1009 = (0x11 * extract<7:0>(v10221))
  t1010 = (0x12 * extract<7:0>(v10221))
  t1011 = (0x13 * extract<7:0>(v10221))
  t1012 = (0x14 * extract<7:0>(v10221))
  t1013 = (0x15 * extract<7:0>(v10221))
  t1014 = (0x16 * extract<7:0>(v10221))
  t1015 = (0x17 * extract<7:0>(v10221))
  t1016 = (0x18 * extract<7:0>(v10221))
  t1017 = (0x19 * extract<7:0>(v10221))
  t1018 = (0x1a * extract<7:0>(v10221))
  t1019 = (0x1b * extract<7:0>(v10221))
  t1020 = (0x1c * extract<7:0>(v10221))
  t1021 = (0x1d * extract<7:0>(v10221))
  t1022 = (0x1e * extract<7:0>(v10221))
  t1023 = (0x1f * extract<7:0>(v10221))
  t1024 = (0x20 * extract<7:0>(v10221))
  t1025 = (0x21 * extract<7:0>(v10221))
  t1026 = (0x22 * extract<7:0>(v10221))
  t1027 = (0x23 * extract<7:0>(v10221))
  t1028 = (0x24 * extract<7:0>(v10221))
  t1029 = (0x25 * extract<7:0>(v10221))
  t1030 = (0x26 * extract<7:0>(v10221))
  t1031 = (0x27 * extract<7:0>(v10221))
  t1032 = (0x28 * extract<7:0>(v10221))
  t1033 = (0x29 * extract<7:0>(v10221))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18012134d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18132b98f: mov rbp, rsp
    rbp = v2770;

    // 0x18132b999: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18132b9a1: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x18132b9a9: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18132b9cb: seta sil
    rsi = t1;

    // 0x18132ba07: mov rax, r8
    rax = v2864;

    // 0x18132ba1a: imul rcx, rdi
    rcx = v2884;

    // 0x18132ba2e: mov rax, rbx
    rax = v2794;

    // 0x18132ba31: xor rax, rsi
    rax = v2912;

    // 0x18132ba38: mov rcx, rax
    rcx = v2923;

    // 0x18132ba3f: mov r9, rax
    r9 = v2923;

    // 0x18132ba56: mov r11, rbx
    r11 = v2794;

    // 0x18132ba59: xor r11, r10
    r11 = v2959;

    // 0x18132ba60: mov rcx, r11
    rcx = v2970;

    // 0x18132ba67: mov rax, r11
    rax = v2970;

    // 0x18132ba89: mov r11, rbx
    r11 = v2794;

    // 0x18132ba8c: mov r13, rbx
    r13 = v2794;

    // 0x18132ba8f: xor r11, r10
    r11 = v3021;

    // 0x18132ba96: mov rcx, r11
    rcx = v3034;

    // 0x18132ba9d: mov rbx, r11
    rbx = v3034;

    // 0x18132bad5: mov r11, r13
    r11 = v3025;

    // 0x18132badf: xor r11, r10
    r11 = v3100;

    // 0x18132bae6: mov rcx, r11
    rcx = v3122;

    // 0x18132baed: mov rbx, r11
    rbx = v3122;

    // 0x18132bb20: mov r10, r13
    r10 = v3025;

    // 0x18132bb23: xor r10, r9
    r10 = v3194;

    // 0x18132bb2a: mov rcx, r10
    rcx = v3205;

    // 0x18132bb31: mov r11, r10
    r11 = v3205;

    // 0x18132bb55: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18132bb5e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18132bb6a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18132bb88: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18132bb94: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18132bbab: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x18132bbd0: mov rdx, r8
    rdx = v2864;

    // 0x18132bbe3: imul r9, rdi
    r9 = v3385;

    // 0x18132bc0f: mov rdx, r8
    rdx = v2864;

    // 0x18132bc22: imul r10, rdi
    r10 = v3449;

    // 0x18132bc68: mov rcx, r8
    rcx = v2864;

    // 0x18132bc7b: imul rdx, rdi
    rdx = v3541;

    // 0x18132bc92: mov rcx, r8
    rcx = v2864;

    // 0x18132bca5: imul rdx, rdi
    rdx = v3590;

    // 0x18132bcd3: imul rcx, rdi
    rcx = v3648;

    // 0x18132bce1: add r11, r13
    r11 = v3349;

    // 0x18132bcf7: mov r9, r14
    r9 = v2796;

    // 0x18132bd07: mov r11, rax
    r11 = v3334;

    // 0x18132bd0a: xor r11, rdi
    r11 = t2;

    // 0x18132bd0d: imul r11, rdi
    r11 = t3;

    // 0x18132bd11: mov rcx, r11
    rcx = v3738;

    // 0x18132bd14: shr rcx, 0x3c
    rcx = t4;

    // 0x18132bd18: mov r8, r11
    r8 = v3738;

    // 0x18132bd1b: shr r8, 0x20
    r8 = t5;

    // 0x18132bd1f: shr r8, cl
    r8 = t6;

    // 0x18132bd30: xor r8, r11
    r8 = t7;

    // 0x18132bd33: imul r8, rdi
    r8 = t8;

    // 0x18132bd41: mov r11, rax
    r11 = v3334;

    // 0x18132bd44: xor r11, rsi
    r11 = t9;

    // 0x18132bd47: imul r11, rsi
    r11 = t10;

    // 0x18132bd4b: mov rcx, r11
    rcx = v3798;

    // 0x18132bd4e: shr rcx, 0x3c
    rcx = t11;

    // 0x18132bd52: mov rdi, r11
    rdi = v3798;

    // 0x18132bd55: shr rdi, 0x20
    rdi = t12;

    // 0x18132bd59: shr rdi, cl
    rdi = t13;

    // 0x18132bd5c: xor rdi, r11
    rdi = t14;

    // 0x18132bd5f: imul rdi, rsi
    rdi = t15;

    // 0x18132bd63: xor r8, rdi
    r8 = t16;

    // 0x18132bd70: mov r11, rax
    r11 = v3334;

    // 0x18132bd73: xor r11, rsi
    r11 = t17;

    // 0x18132bd76: imul r11, rsi
    r11 = t18;

    // 0x18132bd7a: mov rcx, r11
    rcx = v3856;

    // 0x18132bd7d: shr rcx, 0x3c
    rcx = t19;

    // 0x18132bd81: mov r14, r11
    r14 = v3856;

    // 0x18132bd84: shr r14, 0x20
    r14 = t20;

    // 0x18132bd88: shr r14, cl
    r14 = t21;

    // 0x18132bd95: xor rcx, r8
    rcx = t22;

    // 0x18132bd98: xor r14, r11
    r14 = t23;

    // 0x18132bd9b: imul r14, rsi
    r14 = t24;

    // 0x18132bd9f: xor r14, rdi
    r14 = t25;

    // 0x18132bdac: xor rsi, r14
    rsi = t26;

    // 0x18132bdb2: mov r14, r9
    r14 = v3723;

    // 0x18132bdcd: sub r8, r13
    r8 = v3945;

    // 0x18132bdd0: mov r10, r13
    r10 = v3516;

    // 0x18132bdde: imul r8, r9
    r8 = v3968;

    // 0x18132bde2: mov r15, r8
    r15 = v3976;

    // 0x18132bde9: or rsi, rcx
    rsi = t27;

    // 0x18132bdec: sete sil
    rsi = t28;

    // 0x18132bdfa: mov r11, rax
    r11 = v3334;

    // 0x18132bdfd: xor r11, r8
    r11 = t29;

    // 0x18132be00: imul r11, r8
    r11 = t30;

    // 0x18132be04: mov rcx, r11
    rcx = v4013;

    // 0x18132be07: shr rcx, 0x3c
    rcx = t31;

    // 0x18132be0b: mov r13, r11
    r13 = v4013;

    // 0x18132be0e: shr r13, 0x20
    r13 = t32;

    // 0x18132be12: shr r13, cl
    r13 = t33;

    // 0x18132be15: xor r13, r11
    r13 = t34;

    // 0x18132be18: imul r13, r8
    r13 = t35;

    // 0x18132be1c: and dl, sil
    rdx = t36;

    // 0x18132be1f: xor r13, rdi
    r13 = t37;

    // 0x18132be31: sete sil
    rsi = t38;

    // 0x18132be35: mov r9, rsi
    r9 = v4084;

    // 0x18132be38: movzx edx, dl
    rdx = t39;

    // 0x18132be45: xor rax, rsi
    rax = t40;

    // 0x18132be48: imul rax, rsi
    rax = t41;

    // 0x18132be4c: mov rcx, rax
    rcx = v4101;

    // 0x18132be4f: shr rcx, 0x3c
    rcx = t42;

    // 0x18132be53: mov r8, rax
    r8 = v4101;

    // 0x18132be56: shr r8, 0x20
    r8 = t43;

    // 0x18132be5a: shr r8, cl
    r8 = t44;

    // 0x18132be5d: and r9d, edx
    r9 = t45;

    // 0x18132be60: mov r11, r9
    r11 = v4131;

    // 0x18132be67: xor r8, rax
    r8 = t46;

    // 0x18132be6a: imul r8, rsi
    r8 = t47;

    // 0x18132be6e: xor r8, rdi
    r8 = t48;

    // 0x18132be71: lea rax, [r10 + r15]
    rax = v3980;

    // 0x18132be75: sub r8, rax
    r8 = t49;

    // 0x18132be82: add r10, r8
    r10 = t50;

    // 0x18132be8f: mov r8, r12
    r8 = v3426;

    // 0x18132be92: xor r8, rdx
    r8 = v4189;

    // 0x18132be99: mov rcx, r8
    rcx = v4200;

    // 0x18132bea0: mov rdi, r8
    rdi = v4200;

    // 0x18132beb4: mov r15, r12
    r15 = v3426;

    // 0x18132beb7: xor r15, r13
    r15 = v4229;

    // 0x18132bebe: mov rcx, r15
    rcx = v4240;

    // 0x18132bec5: mov r9, r15
    r9 = v4240;

    // 0x18132beed: mov r15, rcx
    r15 = v4300;

    // 0x18132befe: mov r8, r12
    r8 = v3426;

    // 0x18132bf01: xor r8, rdx
    r8 = v4320;

    // 0x18132bf08: mov rcx, r8
    rcx = v4331;

    // 0x18132bf0f: mov r9, r8
    r9 = v4331;

    // 0x18132bf16: shr r9, cl
    r9 = v4346;

    // 0x18132bf34: imul r10, r11
    r10 = t51;

    // 0x18132bf46: add rax, r10
    rax = t52;

    // 0x18132bf53: sub r11, rax
    r11 = t53;

    // 0x18132bf5d: imul r11, rcx
    r11 = v4434;

    // 0x18132bf61: mov rcx, r15
    rcx = v4307;

    // 0x18132bf74: mov r13, r12
    r13 = v3426;

    // 0x18132bf77: xor r13, r9
    r13 = v4470;

    // 0x18132bf7e: mov rcx, r13
    rcx = v4481;

    // 0x18132bf85: mov r15, r13
    r15 = v4481;

    // 0x18132bfc4: mov rsi, rcx
    rsi = v4573;

    // 0x18132bfd1: xor r12, r9
    r12 = v4577;

    // 0x18132bfd8: mov rcx, r12
    rcx = v4586;

    // 0x18132bfdf: mov r15, r12
    r15 = v4586;

    // 0x18132bffc: sub r15, rax
    r15 = t54;

    // 0x18132bfff: sub r15, r11
    r15 = t55;

    // 0x18132c00c: add r8, r15
    r8 = t56;

    // 0x18132c013: lea rcx, [r11 + r8]
    rcx = v4455;

    // 0x18132c01b: add rax, rcx
    rax = t57;

    // 0x18132c028: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3321;

    // 0x18132c02c: mov r12, rdi
    r12 = v4706;

    // 0x18132c02f: xor r12, r15
    r12 = t58;

    // 0x18132c032: imul r12, r15
    r12 = t59;

    // 0x18132c036: mov rcx, r12
    rcx = v4717;

    // 0x18132c039: shr rcx, 0x3c
    rcx = t60;

    // 0x18132c03d: mov rdx, r12
    rdx = v4717;

    // 0x18132c040: shr rdx, 0x20
    rdx = t61;

    // 0x18132c044: shr rdx, cl
    rdx = t62;

    // 0x18132c051: sub r9, rax
    r9 = t63;

    // 0x18132c054: xor rdx, r12
    rdx = t64;

    // 0x18132c057: imul rdx, r15
    rdx = t65;

    // 0x18132c065: mov r12, rdi
    r12 = v4706;

    // 0x18132c068: xor r12, r15
    r12 = t66;

    // 0x18132c06b: imul r12, r15
    r12 = t67;

    // 0x18132c06f: mov rcx, r12
    rcx = v4778;

    // 0x18132c072: shr rcx, 0x3c
    rcx = t68;

    // 0x18132c076: mov rsi, r12
    rsi = v4778;

    // 0x18132c079: shr rsi, 0x20
    rsi = t69;

    // 0x18132c07d: shr rsi, cl
    rsi = t70;

    // 0x18132c080: xor rsi, r12
    rsi = t71;

    // 0x18132c083: imul rsi, r15
    rsi = t72;

    // 0x18132c087: xor rdx, rsi
    rdx = t73;

    // 0x18132c094: mov rax, rdi
    rax = v4706;

    // 0x18132c097: xor rax, r15
    rax = t74;

    // 0x18132c09a: imul rax, r15
    rax = t75;

    // 0x18132c09e: mov rcx, rax
    rcx = v4836;

    // 0x18132c0a1: shr rcx, 0x3c
    rcx = t76;

    // 0x18132c0a5: mov r12, rax
    r12 = v4836;

    // 0x18132c0a8: shr r12, 0x20
    r12 = t77;

    // 0x18132c0ac: shr r12, cl
    r12 = t78;

    // 0x18132c0b9: xor rcx, rdx
    rcx = t79;

    // 0x18132c0bc: xor r12, rax
    r12 = t80;

    // 0x18132c0bf: imul r12, r15
    r12 = t81;

    // 0x18132c0c3: xor r12, rsi
    r12 = t82;

    // 0x18132c0d0: xor rax, r12
    rax = t83;

    // 0x18132c0d3: mov r12b, byte ptr [rbp - 1]
    r12 = t84;

    // 0x18132c0d7: mov edx, r12d
    rdx = t85;

    // 0x18132c0da: and dl, byte ptr [rbp - 0x20]
    rdx = t86;

    // 0x18132c0e4: imul r9, rdx
    r9 = v4748;

    // 0x18132c0e8: or rax, rcx
    rax = t87;

    // 0x18132c0eb: sete dl
    rdx = t88;

    // 0x18132c0f8: mov rbx, rdi
    rbx = v4706;

    // 0x18132c0fb: xor rbx, rax
    rbx = t89;

    // 0x18132c0fe: imul rbx, rax
    rbx = t90;

    // 0x18132c102: mov rcx, rbx
    rcx = v4950;

    // 0x18132c105: shr rcx, 0x3c
    rcx = t91;

    // 0x18132c109: mov r15, rbx
    r15 = v4950;

    // 0x18132c10c: shr r15, 0x20
    r15 = t92;

    // 0x18132c110: shr r15, cl
    r15 = t93;

    // 0x18132c11d: mov r14, qword ptr [rbp - 0x80]
    r14 = v3269;

    // 0x18132c121: mov r13, qword ptr [rbp - 0x78]
    r13 = v3668;

    // 0x18132c129: xor r15, rbx
    r15 = t94;

    // 0x18132c12c: imul r15, rax
    r15 = t95;

    // 0x18132c130: and dl, r12b
    rdx = t96;

    // 0x18132c133: xor r15, rsi
    r15 = t97;

    // 0x18132c145: sete bl
    rbx = t98;

    // 0x18132c148: movzx eax, dl
    rax = t99;

    // 0x18132c14b: and ebx, eax
    rbx = t100;

    // 0x18132c157: xor rdi, rax
    rdi = t101;

    // 0x18132c15a: imul rdi, rax
    rdi = t102;

    // 0x18132c15e: mov rcx, rdi
    rcx = v5057;

    // 0x18132c161: shr rcx, 0x3c
    rcx = t103;

    // 0x18132c165: mov rdx, rdi
    rdx = v5057;

    // 0x18132c168: shr rdx, 0x20
    rdx = t104;

    // 0x18132c16c: shr rdx, cl
    rdx = t105;

    // 0x18132c16f: xor rdx, rdi
    rdx = t106;

    // 0x18132c172: imul rdx, rax
    rdx = t107;

    // 0x18132c176: xor rdx, rsi
    rdx = t108;

    // 0x18132c179: add r10, qword ptr [rbp - 0x60]
    r10 = t109;

    // 0x18132c17d: sub rdx, qword ptr [rbp - 0x30]
    rdx = v5097;

    // 0x18132c181: mov rax, rdx
    rax = v5112;

    // 0x18132c184: sub rax, r10
    rax = t110;

    // 0x18132c187: sub rax, r11
    rax = t111;

    // 0x18132c18a: sub rax, r8
    rax = v5130;

    // 0x18132c18d: sub rax, r9
    rax = t112;

    // 0x18132c19a: add rsi, rax
    rsi = t113;

    // 0x18132c19d: add r10, qword ptr [rbp - 0x38]
    r10 = t114;

    // 0x18132c1a1: add r10, qword ptr [rbp - 0x40]
    r10 = t115;

    // 0x18132c1a5: add r10, r9
    r10 = t116;

    // 0x18132c1b2: add rcx, r10
    rcx = t117;

    // 0x18132c1b5: imul rsi, rbx
    rsi = t118;

    // 0x18132c1b9: add rcx, rsi
    rcx = t119;

    // 0x18132c1bc: mov rax, qword ptr [rbp - 0x48]
    rax = v4555;

    // 0x18132c1c4: mov r15, qword ptr [rbp - 0x20]
    r15 = v3923;

    // 0x18132c1ce: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3295;

    // 0x18132c1d5: sub r14, r9
    r14 = t120;

    // 0x18132c1d8: mov r13, rbx
    r13 = v5041;

    // 0x18132c1db: or r13, qword ptr [rbp - 0x10]
    r13 = t121;

    // 0x18132c1ea: setne dil
    rdi = t122;

    // 0x18132c1ee: or dil, r8b
    rdi = t122;

    // 0x18132c1f1: and dil, sil
    rdi = t123;

    // 0x18132c1f4: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x18132c203: or rsi, r13
    rsi = v5237;

    // 0x18132c206: imul r14, rsi
    r14 = t124;

    // 0x18132c20a: add r14, r9
    r14 = t125;

    // 0x18132c20d: mov r8, r9
    r8 = v5225;

    // 0x18132c215: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3025;

    // 0x18132c21c: sub rdi, r9
    rdi = t126;

    // 0x18132c21f: imul rdi, rsi
    rdi = t127;

    // 0x18132c223: add rdi, r9
    rdi = t128;

    // 0x18132c226: mov r11, rdi
    r11 = v5337;

    // 0x18132c229: mov rax, qword ptr [rbp - 0x28]
    rax = v3321;

    // 0x18132c22d: mov edi, eax
    rdi = t129;

    // 0x18132c22f: sub r8, rdi
    r8 = t130;

    // 0x18132c232: imul r8, rsi
    r8 = t131;

    // 0x18132c236: add r8, rdi
    r8 = t132;

    // 0x18132c24b: mov r14, r15
    r14 = v5219;

    // 0x18132c251: mov r10, qword ptr [rbp - 0x90]
    r10 = v2792;

    // 0x18132c258: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3308;

    // 0x18132c265: mov r15, r9
    r15 = v5406;

    // 0x18132c285: imul r9, rsi
    r9 = t133;

    // 0x18132c289: add r10, r9
    r10 = t134;

    // 0x18132c2a1: sub rax, r8
    rax = t135;

    // 0x18132c2ae: add r9, rax
    r9 = t136;

    // 0x18132c2be: imul r9, rsi
    r9 = t137;

    // 0x18132c2c2: add r10, r9
    r10 = t138;

    // 0x18132c2d5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3336;

    // 0x18132c2dc: sub r8, rdi
    r8 = t139;

    // 0x18132c2df: imul r8, rsi
    r8 = t140;

    // 0x18132c2e3: add r8, rdi
    r8 = t141;

    // 0x18132c325: imul r8, r13
    r8 = t142;

    // 0x18132c329: add rdi, r8
    rdi = t143;

    // 0x18132c33b: sub rsi, qword ptr [rbp - 0x30]
    rsi = v5640;

    // 0x18132c33f: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5642;

    // 0x18132c344: sub rdx, rsi
    rdx = t144;

    // 0x18132c351: add rdi, rdx
    rdi = t145;

    // 0x18132c354: imul rdi, rbx
    rdi = t146;

    // 0x18132c358: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3282;

    // 0x18132c35f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3687;

    // 0x18132c369: mov rsi, rdx
    rsi = v5688;

    // 0x18132c379: add rdx, rdi
    rdx = t147;

    // 0x18132c384: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4131;

    // 0x18132c388: or rdi, qword ptr [rbp - 0x88]
    rdi = t148;

    // 0x18132c38f: mov r9, qword ptr [rbp - 0x18]
    r9 = v4617;

    // 0x18132c393: or r9, qword ptr [rbp - 0x68]
    r9 = v4442;

    // 0x18132c3a1: imul rdx, rdi
    rdx = t149;

    // 0x18132c3af: imul rdi, rsi
    rdi = t150;

    // 0x18132c3bd: add rsi, rdi
    rsi = t151;

    // 0x18132c3c0: imul rsi, r9
    rsi = v5759;

    // 0x18132c3c4: sub rdi, rsi
    rdi = t152;

    // 0x18132c3c7: mov r9, rdi
    r9 = v5771;

    // 0x18132c3d4: add rdi, r9
    rdi = t153;

    // 0x18132c3d7: imul rdi, r13
    rdi = t154;

    // 0x18132c3db: add rdx, r8
    rdx = t155;

    // 0x18132c3de: add rdx, rsi
    rdx = t156;

    // 0x18132c3e1: add rdx, rdi
    rdx = t157;

    // 0x18132c3ee: add rax, rdx
    rax = t158;

    // 0x18132c3f1: add rax, rcx
    rax = t159;

    // 0x18132c3fb: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5621;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5708;

    // 0x18039059f: mov rsp, r12
    rsp = v5276;

    // 0x1803905a2: lea rdx, [r12 + rax]
    rdx = t160;

    // 0x1803905bf: add rsp, rax
    rsp = t161;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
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
    zmm0 = t173;

    // 0x1803905d6: mov r12, rsp
    r12 = v5867;

    // 0x1803905d9: and rsp, 0xfffffffffffffff0
    rsp = t174;

    // 0x1803905dd: sub rsp, 8
    rsp = t175;

    // 0x180a31ca6: mov rax, qword ptr [r12]
    rax = v5202;

    // 0x180a31cb4: add rcx, rax
    rcx = t176;

    // 0x180a31cc5: add rdx, rax
    rdx = t177;

    // 0x180a31cd0: add rcx, qword ptr [r12 + 0x50]
    rcx = t178;

    // 0x180a31cdf: add rax, rcx
    rax = t179;

    // 0x18132b98e: push rbp
    rsp = t180;

    // 0x18132b98f: mov rbp, rsp
    rbp = v6965;

    // 0x18132b992: sub rsp, 0xc8
    rsp = t181;

    // 0x18132b9a1: mov rbx, qword ptr [r12 + 0x170]
    rbx = v5345;

    // 0x18132b9a9: mov r14, qword ptr [r12 + 0x198]
    r14 = v6926;

    // 0x18132b9bb: xor rdx, r14
    rdx = t182;

    // 0x18132b9cb: seta sil
    rsi = t183;

    // 0x18132b9f1: setb al
    rax = t184;

    // 0x18132b9f7: or al, sil
    rax = t185;

    // 0x18132b9fa: movzx edi, al
    rdi = t186;

    // 0x18132b9fd: lea r8, [rbp - 0xc8]
    r8 = t187;

    // 0x18132ba04: sub r8, r15
    r8 = t188;

    // 0x18132ba07: mov rax, r8
    rax = v7061;

    // 0x18132ba0a: sub rax, rdx
    rax = t189;

    // 0x18132ba17: add rcx, rax
    rcx = t190;

    // 0x18132ba1a: imul rcx, rdi
    rcx = t191;

    // 0x18132ba1e: add rdx, r15
    rdx = t192;

    // 0x18132ba21: add rdx, rcx
    rdx = t193;

    // 0x18132ba2e: mov rax, rbx
    rax = v6989;

    // 0x18132ba31: xor rax, rsi
    rax = t194;

    // 0x18132ba34: imul rax, rsi
    rax = t195;

    // 0x18132ba38: mov rcx, rax
    rcx = v7120;

    // 0x18132ba3b: shr rcx, 0x3c
    rcx = t196;

    // 0x18132ba3f: mov r9, rax
    r9 = v7120;

    // 0x18132ba42: shr r9, 0x20
    r9 = t197;

    // 0x18132ba46: shr r9, cl
    r9 = t198;

    // 0x18132ba49: xor r9, rax
    r9 = t199;

    // 0x18132ba56: mov r11, rbx
    r11 = v6989;

    // 0x18132ba59: xor r11, r10
    r11 = t200;

    // 0x18132ba5c: imul r11, r10
    r11 = t201;

    // 0x18132ba60: mov rcx, r11
    rcx = v7167;

    // 0x18132ba63: shr rcx, 0x3c
    rcx = t202;

    // 0x18132ba67: mov rax, r11
    rax = v7167;

    // 0x18132ba6a: shr rax, 0x20
    rax = t203;

    // 0x18132ba6e: shr rax, cl
    rax = t204;

    // 0x18132ba71: imul r9, rsi
    r9 = t205;

    // 0x18132ba75: xor rax, r11
    rax = t206;

    // 0x18132ba78: imul rax, r10
    rax = t207;

    // 0x18132ba7c: xor r9, rax
    r9 = t208;

    // 0x18132ba89: mov r11, rbx
    r11 = v6989;

    // 0x18132ba8c: mov r13, rbx
    r13 = v6989;

    // 0x18132ba8f: xor r11, r10
    r11 = t209;

    // 0x18132ba92: imul r11, r10
    r11 = t210;

    // 0x18132ba96: mov rcx, r11
    rcx = v7231;

    // 0x18132ba99: shr rcx, 0x3c
    rcx = t211;

    // 0x18132ba9d: mov rbx, r11
    rbx = v7231;

    // 0x18132baa0: shr rbx, 0x20
    rbx = t212;

    // 0x18132baa4: shr rbx, cl
    rbx = t213;

    // 0x18132bab1: add rsi, r9
    rsi = t214;

    // 0x18132bab4: xor rbx, r11
    rbx = t215;

    // 0x18132bab7: imul rbx, r10
    rbx = t216;

    // 0x18132babb: xor rbx, rax
    rbx = t217;

    // 0x18132bac8: xor r9, rbx
    r9 = t218;

    // 0x18132bad5: mov r11, r13
    r11 = v7222;

    // 0x18132badf: xor r11, r10
    r11 = t219;

    // 0x18132bae2: imul r11, r10
    r11 = t220;

    // 0x18132bae6: mov rcx, r11
    rcx = v7319;

    // 0x18132bae9: shr rcx, 0x3c
    rcx = t221;

    // 0x18132baed: mov rbx, r11
    rbx = v7319;

    // 0x18132baf0: shr rbx, 0x20
    rbx = t222;

    // 0x18132baf4: shr rbx, cl
    rbx = t223;

    // 0x18132baf7: xor rbx, r11
    rbx = t224;

    // 0x18132bafa: imul rbx, r10
    rbx = t225;

    // 0x18132bafe: xor rbx, rax
    rbx = t226;

    // 0x18132bb0b: xor rcx, rbx
    rcx = t227;

    // 0x18132bb10: or rcx, r9
    rcx = t228;

    // 0x18132bb13: sete bl
    rbx = t229;

    // 0x18132bb20: mov r10, r13
    r10 = v7222;

    // 0x18132bb23: xor r10, r9
    r10 = t230;

    // 0x18132bb26: imul r10, r9
    r10 = t231;

    // 0x18132bb2a: mov rcx, r10
    rcx = v7402;

    // 0x18132bb2d: shr rcx, 0x3c
    rcx = t232;

    // 0x18132bb31: mov r11, r10
    r11 = v7402;

    // 0x18132bb34: shr r11, 0x20
    r11 = t233;

    // 0x18132bb38: shr r11, cl
    r11 = t234;

    // 0x18132bb3b: xor r11, r10
    r11 = t235;

    // 0x18132bb3e: imul r11, r9
    r11 = t236;

    // 0x18132bb42: xor r11, rax
    r11 = t237;

    // 0x18132bb55: mov rax, qword ptr [r12 + 0x38]
    rax = v5302;

    // 0x18132bb6a: mov rax, qword ptr [r12 + 0x80]
    rax = v5364;

    // 0x18132bb79: mov rax, qword ptr [r12 + 0x88]
    rax = v5448;

    // 0x18132bb88: mov rax, qword ptr [r12 + 0xc8]
    rax = v5508;

    // 0x18132bb94: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18132bb9c: mov rcx, qword ptr [r12 + 0x190]
    rcx = v5552;

    // 0x18132bbab: mov r11, qword ptr [r12]
    r11 = v6905;

    // 0x18132bbbf: sete r13b
    r13 = t238;

    // 0x18132bbcd: xor rcx, r14
    rcx = t239;

    // 0x18132bbd0: mov rdx, r8
    rdx = v7061;

    // 0x18132bbd3: sub rdx, rcx
    rdx = t240;

    // 0x18132bbe0: add r9, rdx
    r9 = t241;

    // 0x18132bbe3: imul r9, rdi
    r9 = t242;

    // 0x18132bbe7: add rcx, r15
    rcx = t243;

    // 0x18132bbea: add rcx, r9
    rcx = t244;

    // 0x18132bc0c: xor rcx, r14
    rcx = t245;

    // 0x18132bc0f: mov rdx, r8
    rdx = v7061;

    // 0x18132bc12: sub rdx, rcx
    rdx = t246;

    // 0x18132bc1f: add r10, rdx
    r10 = t247;

    // 0x18132bc22: imul r10, rdi
    r10 = t248;

    // 0x18132bc26: add rcx, r15
    rcx = t249;

    // 0x18132bc29: add rcx, r10
    rcx = t250;

    // 0x18132bc36: xor rdx, r14
    rdx = t251;

    // 0x18132bc43: add r10, rdx
    r10 = t252;

    // 0x18132bc54: and r13d, ebx
    r13 = t253;

    // 0x18132bc57: imul r13, rsi
    r13 = t254;

    // 0x18132bc65: xor rsi, r14
    rsi = t255;

    // 0x18132bc68: mov rcx, r8
    rcx = v7061;

    // 0x18132bc6b: sub rcx, rsi
    rcx = t256;

    // 0x18132bc78: add rdx, rcx
    rdx = t257;

    // 0x18132bc7b: imul rdx, rdi
    rdx = t258;

    // 0x18132bc7f: add rsi, r15
    rsi = t259;

    // 0x18132bc82: add rsi, rdx
    rsi = t260;

    // 0x18132bc8f: xor rbx, r14
    rbx = t261;

    // 0x18132bc92: mov rcx, r8
    rcx = v7061;

    // 0x18132bc95: sub rcx, rbx
    rcx = t262;

    // 0x18132bca2: add rdx, rcx
    rdx = t263;

    // 0x18132bca5: imul rdx, rdi
    rdx = t264;

    // 0x18132bca9: add rbx, r15
    rbx = t265;

    // 0x18132bcb3: add rbx, rdx
    rbx = t266;

    // 0x18132bcc0: xor rdx, r14
    rdx = t267;

    // 0x18132bcc3: sub r8, rdx
    r8 = t268;

    // 0x18132bcd0: add rcx, r8
    rcx = t269;

    // 0x18132bcd3: imul rcx, rdi
    rcx = t270;

    // 0x18132bcd7: add rdx, r15
    rdx = t271;

    // 0x18132bcda: add rdx, rcx
    rdx = t272;

    // 0x18132bce1: add r11, r13
    r11 = t273;

    // 0x18132bcf7: mov r9, r14
    r9 = v6991;

    // 0x18132bcfa: seta dl
    rdx = t274;

    // 0x18132bd07: mov r11, rax
    r11 = v7531;

    // 0x18132bd0a: xor r11, rdi
    r11 = t275;

    // 0x18132bd0d: imul r11, rdi
    r11 = t276;

    // 0x18132bd11: mov rcx, r11
    rcx = v7936;

    // 0x18132bd14: shr rcx, 0x3c
    rcx = t277;

    // 0x18132bd18: mov r8, r11
    r8 = v7936;

    // 0x18132bd1b: shr r8, 0x20
    r8 = t278;

    // 0x18132bd1f: shr r8, cl
    r8 = t279;

    // 0x18132bd30: xor r8, r11
    r8 = t280;

    // 0x18132bd33: imul r8, rdi
    r8 = t281;

    // 0x18132bd41: mov r11, rax
    r11 = v7531;

    // 0x18132bd44: xor r11, rsi
    r11 = t282;

    // 0x18132bd47: imul r11, rsi
    r11 = t283;

    // 0x18132bd4b: mov rcx, r11
    rcx = v7996;

    // 0x18132bd4e: shr rcx, 0x3c
    rcx = t284;

    // 0x18132bd52: mov rdi, r11
    rdi = v7996;

    // 0x18132bd55: shr rdi, 0x20
    rdi = t285;

    // 0x18132bd59: shr rdi, cl
    rdi = t286;

    // 0x18132bd5c: xor rdi, r11
    rdi = t287;

    // 0x18132bd5f: imul rdi, rsi
    rdi = t288;

    // 0x18132bd63: xor r8, rdi
    r8 = t289;

    // 0x18132bd70: mov r11, rax
    r11 = v7531;

    // 0x18132bd73: xor r11, rsi
    r11 = t290;

    // 0x18132bd76: imul r11, rsi
    r11 = t291;

    // 0x18132bd7a: mov rcx, r11
    rcx = v8054;

    // 0x18132bd7d: shr rcx, 0x3c
    rcx = t292;

    // 0x18132bd81: mov r14, r11
    r14 = v8054;

    // 0x18132bd84: shr r14, 0x20
    r14 = t293;

    // 0x18132bd88: shr r14, cl
    r14 = t294;

    // 0x18132bd95: xor rcx, r8
    rcx = t295;

    // 0x18132bd98: xor r14, r11
    r14 = t296;

    // 0x18132bd9b: imul r14, rsi
    r14 = t297;

    // 0x18132bd9f: xor r14, rdi
    r14 = t298;

    // 0x18132bdac: xor rsi, r14
    rsi = t299;

    // 0x18132bdaf: mov r8d, r9d
    r8 = t300;

    // 0x18132bdb2: mov r14, r9
    r14 = v7921;

    // 0x18132bdb5: and r8d, edx
    r8 = t301;

    // 0x18132bdb8: movzx r9d, r8b
    r9 = t302;

    // 0x18132bdcd: sub r8, r13
    r8 = t303;

    // 0x18132bdd0: mov r10, r13
    r10 = v7714;

    // 0x18132bdd7: add r8, 0x60566
    r8 = t304;

    // 0x18132bdde: imul r8, r9
    r8 = t305;

    // 0x18132bde2: mov r15, r8
    r15 = v8178;

    // 0x18132bde9: or rsi, rcx
    rsi = t306;

    // 0x18132bdec: sete sil
    rsi = t307;

    // 0x18132bdfa: mov r11, rax
    r11 = v7531;

    // 0x18132bdfd: xor r11, r8
    r11 = t308;

    // 0x18132be00: imul r11, r8
    r11 = t309;

    // 0x18132be04: mov rcx, r11
    rcx = v8215;

    // 0x18132be07: shr rcx, 0x3c
    rcx = t310;

    // 0x18132be0b: mov r13, r11
    r13 = v8215;

    // 0x18132be0e: shr r13, 0x20
    r13 = t311;

    // 0x18132be12: shr r13, cl
    r13 = t312;

    // 0x18132be15: xor r13, r11
    r13 = t313;

    // 0x18132be18: imul r13, r8
    r13 = t314;

    // 0x18132be1c: and dl, sil
    rdx = t315;

    // 0x18132be1f: xor r13, rdi
    r13 = t316;

    // 0x18132be31: sete sil
    rsi = t317;

    // 0x18132be35: mov r9, rsi
    r9 = v8286;

    // 0x18132be38: movzx edx, dl
    rdx = t318;

    // 0x18132be45: xor rax, rsi
    rax = t319;

    // 0x18132be48: imul rax, rsi
    rax = t320;

    // 0x18132be4c: mov rcx, rax
    rcx = v8303;

    // 0x18132be4f: shr rcx, 0x3c
    rcx = t321;

    // 0x18132be53: mov r8, rax
    r8 = v8303;

    // 0x18132be56: shr r8, 0x20
    r8 = t322;

    // 0x18132be5a: shr r8, cl
    r8 = t323;

    // 0x18132be5d: and r9d, edx
    r9 = t324;

    // 0x18132be60: mov r11, r9
    r11 = v8333;

    // 0x18132be67: xor r8, rax
    r8 = t325;

    // 0x18132be6a: imul r8, rsi
    r8 = t326;

    // 0x18132be6e: xor r8, rdi
    r8 = t327;

    // 0x18132be71: lea rax, [r10 + r15]
    rax = t328;

    // 0x18132be75: sub r8, rax
    r8 = t329;

    // 0x18132be82: add r10, r8
    r10 = t330;

    // 0x18132be8f: mov r8, r12
    r8 = v7623;

    // 0x18132be92: xor r8, rdx
    r8 = v8391;

    // 0x18132be99: mov rcx, r8
    rcx = v8402;

    // 0x18132bea0: mov rdi, r8
    rdi = v8402;

    // 0x18132beb4: mov r15, r12
    r15 = v7623;

    // 0x18132beb7: xor r15, r13
    r15 = v8431;

    // 0x18132bebe: mov rcx, r15
    rcx = v8442;

    // 0x18132bec5: mov r9, r15
    r9 = v8442;

    // 0x18132beed: mov r15, rcx
    r15 = v8502;

    // 0x18132befe: mov r8, r12
    r8 = v7623;

    // 0x18132bf01: xor r8, rdx
    r8 = v8522;

    // 0x18132bf08: mov rcx, r8
    rcx = v8533;

    // 0x18132bf0f: mov r9, r8
    r9 = v8533;

    // 0x18132bf16: shr r9, cl
    r9 = v8548;

    // 0x18132bf34: imul r10, r11
    r10 = t331;

    // 0x18132bf3c: mov ecx, r14d
    rcx = t332;

    // 0x18132bf3f: mov sil, byte ptr [rbp - 0x10]
    rsi = t333;

    // 0x18132bf43: and cl, sil
    rcx = t334;

    // 0x18132bf46: add rax, r10
    rax = t335;

    // 0x18132bf53: sub r11, rax
    r11 = t336;

    // 0x18132bf56: movzx ecx, cl
    rcx = t337;

    // 0x18132bf5d: imul r11, rcx
    r11 = t338;

    // 0x18132bf61: mov rcx, r15
    rcx = v8509;

    // 0x18132bf74: mov r13, r12
    r13 = v7623;

    // 0x18132bf77: xor r13, r9
    r13 = v8675;

    // 0x18132bf7e: mov rcx, r13
    rcx = v8686;

    // 0x18132bf85: mov r15, r13
    r15 = v8686;

    // 0x18132bfc4: mov rsi, rcx
    rsi = v8778;

    // 0x18132bfd1: xor r12, r9
    r12 = v8782;

    // 0x18132bfd8: mov rcx, r12
    rcx = v8791;

    // 0x18132bfdf: mov r15, r12
    r15 = v8791;

    // 0x18132bffc: sub r15, rax
    r15 = t339;

    // 0x18132bfff: sub r15, r11
    r15 = t340;

    // 0x18132c00c: add r8, r15
    r8 = t341;

    // 0x18132c013: lea rcx, [r11 + r8]
    rcx = v8660;

    // 0x18132c01b: add rax, rcx
    rax = t342;

    // 0x18132c028: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7518;

    // 0x18132c02c: mov r12, rdi
    r12 = v8911;

    // 0x18132c02f: xor r12, r15
    r12 = t343;

    // 0x18132c032: imul r12, r15
    r12 = t344;

    // 0x18132c036: mov rcx, r12
    rcx = v8922;

    // 0x18132c039: shr rcx, 0x3c
    rcx = t345;

    // 0x18132c03d: mov rdx, r12
    rdx = v8922;

    // 0x18132c040: shr rdx, 0x20
    rdx = t346;

    // 0x18132c044: shr rdx, cl
    rdx = t347;

    // 0x18132c051: sub r9, rax
    r9 = t348;

    // 0x18132c054: xor rdx, r12
    rdx = t349;

    // 0x18132c057: imul rdx, r15
    rdx = t350;

    // 0x18132c065: mov r12, rdi
    r12 = v8911;

    // 0x18132c068: xor r12, r15
    r12 = t351;

    // 0x18132c06b: imul r12, r15
    r12 = t352;

    // 0x18132c06f: mov rcx, r12
    rcx = v8983;

    // 0x18132c072: shr rcx, 0x3c
    rcx = t353;

    // 0x18132c076: mov rsi, r12
    rsi = v8983;

    // 0x18132c079: shr rsi, 0x20
    rsi = t354;

    // 0x18132c07d: shr rsi, cl
    rsi = t355;

    // 0x18132c080: xor rsi, r12
    rsi = t356;

    // 0x18132c083: imul rsi, r15
    rsi = t357;

    // 0x18132c087: xor rdx, rsi
    rdx = t358;

    // 0x18132c094: mov rax, rdi
    rax = v8911;

    // 0x18132c097: xor rax, r15
    rax = t359;

    // 0x18132c09a: imul rax, r15
    rax = t360;

    // 0x18132c09e: mov rcx, rax
    rcx = v9041;

    // 0x18132c0a1: shr rcx, 0x3c
    rcx = t361;

    // 0x18132c0a5: mov r12, rax
    r12 = v9041;

    // 0x18132c0a8: shr r12, 0x20
    r12 = t362;

    // 0x18132c0ac: shr r12, cl
    r12 = t363;

    // 0x18132c0b9: xor rcx, rdx
    rcx = t364;

    // 0x18132c0bc: xor r12, rax
    r12 = t365;

    // 0x18132c0bf: imul r12, r15
    r12 = t366;

    // 0x18132c0c3: xor r12, rsi
    r12 = t367;

    // 0x18132c0d0: xor rax, r12
    rax = t368;

    // 0x18132c0d3: mov r12b, byte ptr [rbp - 1]
    r12 = t369;

    // 0x18132c0d7: mov edx, r12d
    rdx = t370;

    // 0x18132c0da: and dl, byte ptr [rbp - 0x20]
    rdx = t371;

    // 0x18132c0dd: movzx edx, dl
    rdx = t372;

    // 0x18132c0e4: imul r9, rdx
    r9 = t373;

    // 0x18132c0e8: or rax, rcx
    rax = t374;

    // 0x18132c0eb: sete dl
    rdx = t375;

    // 0x18132c0f8: mov rbx, rdi
    rbx = v8911;

    // 0x18132c0fb: xor rbx, rax
    rbx = t376;

    // 0x18132c0fe: imul rbx, rax
    rbx = t377;

    // 0x18132c102: mov rcx, rbx
    rcx = v9157;

    // 0x18132c105: shr rcx, 0x3c
    rcx = t378;

    // 0x18132c109: mov r15, rbx
    r15 = v9157;

    // 0x18132c10c: shr r15, 0x20
    r15 = t379;

    // 0x18132c110: shr r15, cl
    r15 = t380;

    // 0x18132c11d: mov r14, qword ptr [rbp - 0x80]
    r14 = v7466;

    // 0x18132c121: mov r13, qword ptr [rbp - 0x78]
    r13 = v7866;

    // 0x18132c129: xor r15, rbx
    r15 = t381;

    // 0x18132c12c: imul r15, rax
    r15 = t382;

    // 0x18132c130: and dl, r12b
    rdx = t383;

    // 0x18132c133: xor r15, rsi
    r15 = t384;

    // 0x18132c145: sete bl
    rbx = t385;

    // 0x18132c148: movzx eax, dl
    rax = t386;

    // 0x18132c14b: and ebx, eax
    rbx = t387;

    // 0x18132c157: xor rdi, rax
    rdi = t388;

    // 0x18132c15a: imul rdi, rax
    rdi = t389;

    // 0x18132c15e: mov rcx, rdi
    rcx = v9264;

    // 0x18132c161: shr rcx, 0x3c
    rcx = t390;

    // 0x18132c165: mov rdx, rdi
    rdx = v9264;

    // 0x18132c168: shr rdx, 0x20
    rdx = t391;

    // 0x18132c16c: shr rdx, cl
    rdx = t392;

    // 0x18132c16f: xor rdx, rdi
    rdx = t393;

    // 0x18132c172: imul rdx, rax
    rdx = t394;

    // 0x18132c176: xor rdx, rsi
    rdx = t395;

    // 0x18132c179: add r10, qword ptr [rbp - 0x60]
    r10 = t396;

    // 0x18132c17d: sub rdx, qword ptr [rbp - 0x30]
    rdx = t397;

    // 0x18132c181: mov rax, rdx
    rax = v9319;

    // 0x18132c184: sub rax, r10
    rax = t398;

    // 0x18132c187: sub rax, r11
    rax = t399;

    // 0x18132c18a: sub rax, r8
    rax = v9337;

    // 0x18132c18d: sub rax, r9
    rax = t400;

    // 0x18132c19a: add rsi, rax
    rsi = t401;

    // 0x18132c19d: add r10, qword ptr [rbp - 0x38]
    r10 = t402;

    // 0x18132c1a1: add r10, qword ptr [rbp - 0x40]
    r10 = t403;

    // 0x18132c1a5: add r10, r9
    r10 = t404;

    // 0x18132c1b2: add rcx, r10
    rcx = t405;

    // 0x18132c1b5: imul rsi, rbx
    rsi = t406;

    // 0x18132c1b9: add rcx, rsi
    rcx = t407;

    // 0x18132c1bc: mov rax, qword ptr [rbp - 0x48]
    rax = v8760;

    // 0x18132c1c4: mov r15, qword ptr [rbp - 0x20]
    r15 = v8122;

    // 0x18132c1c8: mov esi, r15d
    rsi = t408;

    // 0x18132c1cb: not sil
    rsi = t409;

    // 0x18132c1ce: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7492;

    // 0x18132c1d5: sub r14, r9
    r14 = t410;

    // 0x18132c1d8: mov r13, rbx
    r13 = v9248;

    // 0x18132c1db: or r13, qword ptr [rbp - 0x10]
    r13 = t411;

    // 0x18132c1df: mov r8b, byte ptr [rbp - 2]
    r8 = t412;

    // 0x18132c1e3: or sil, r8b
    rsi = t413;

    // 0x18132c1ea: setne dil
    rdi = t414;

    // 0x18132c1ee: or dil, r8b
    rdi = t415;

    // 0x18132c1f1: and dil, sil
    rdi = t416;

    // 0x18132c1f4: mov r12, qword ptr [rbp - 0x98]
    r12 = v6882;

    // 0x18132c1ff: movzx esi, dil
    rsi = t417;

    // 0x18132c203: or rsi, r13
    rsi = t418;

    // 0x18132c206: imul r14, rsi
    r14 = t419;

    // 0x18132c20a: add r14, r9
    r14 = t420;

    // 0x18132c20d: mov r8, r9
    r8 = v9433;

    // 0x18132c215: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7222;

    // 0x18132c21c: sub rdi, r9
    rdi = t421;

    // 0x18132c21f: imul rdi, rsi
    rdi = t422;

    // 0x18132c223: add rdi, r9
    rdi = t423;

    // 0x18132c226: mov r11, rdi
    r11 = v9547;

    // 0x18132c229: mov rax, qword ptr [rbp - 0x28]
    rax = v7518;

    // 0x18132c22d: mov edi, eax
    rdi = t424;

    // 0x18132c22f: sub r8, rdi
    r8 = t425;

    // 0x18132c232: imul r8, rsi
    r8 = t426;

    // 0x18132c236: add r8, rdi
    r8 = t427;

    // 0x18132c24b: mov r14, r15
    r14 = v9426;

    // 0x18132c24e: xor r8, r15
    r8 = t428;

    // 0x18132c251: mov r10, qword ptr [rbp - 0x90]
    r10 = v6987;

    // 0x18132c258: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7505;

    // 0x18132c25f: sub r9, r10
    r9 = t429;

    // 0x18132c262: sub r9, r8
    r9 = t430;

    // 0x18132c265: mov r15, r9
    r15 = v9616;

    // 0x18132c272: add r9, r15
    r9 = t431;

    // 0x18132c275: add r8, r10
    r8 = t432;

    // 0x18132c282: add r10, r8
    r10 = t433;

    // 0x18132c285: imul r9, rsi
    r9 = t434;

    // 0x18132c289: add r10, r9
    r10 = t435;

    // 0x18132c29e: xor r8, r14
    r8 = t436;

    // 0x18132c2a1: sub rax, r8
    rax = t437;

    // 0x18132c2ae: add r9, rax
    r9 = t438;

    // 0x18132c2bb: add r10, r8
    r10 = t439;

    // 0x18132c2be: imul r9, rsi
    r9 = t440;

    // 0x18132c2c2: add r10, r9
    r10 = t441;

    // 0x18132c2d5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7533;

    // 0x18132c2dc: sub r8, rdi
    r8 = t442;

    // 0x18132c2df: imul r8, rsi
    r8 = t443;

    // 0x18132c2e3: add r8, rdi
    r8 = t444;

    // 0x18132c2f8: xor rsi, r14
    rsi = t445;

    // 0x18132c305: xor rdi, r14
    rdi = t446;

    // 0x18132c308: sub rdi, rsi
    rdi = t447;

    // 0x18132c315: add r8, rdi
    r8 = t448;

    // 0x18132c322: add rdi, rsi
    rdi = t449;

    // 0x18132c325: imul r8, r13
    r8 = t450;

    // 0x18132c329: add rdi, r8
    rdi = t451;

    // 0x18132c33b: sub rsi, qword ptr [rbp - 0x30]
    rsi = t452;

    // 0x18132c33f: imul rsi, qword ptr [rbp - 0x10]
    rsi = t453;

    // 0x18132c344: sub rdx, rsi
    rdx = t454;

    // 0x18132c351: add rdi, rdx
    rdi = t455;

    // 0x18132c354: imul rdi, rbx
    rdi = t456;

    // 0x18132c358: mov r8, qword ptr [rbp - 0xc0]
    r8 = v7479;

    // 0x18132c35f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7885;

    // 0x18132c363: add rdx, r8
    rdx = t457;

    // 0x18132c366: add rdx, rsi
    rdx = t458;

    // 0x18132c369: mov rsi, rdx
    rsi = v9898;

    // 0x18132c376: add rdx, rsi
    rdx = t459;

    // 0x18132c379: add rdx, rdi
    rdx = t460;

    // 0x18132c384: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8333;

    // 0x18132c388: or rdi, qword ptr [rbp - 0x88]
    rdi = t461;

    // 0x18132c38f: mov r9, qword ptr [rbp - 0x18]
    r9 = v8822;

    // 0x18132c393: or r9, qword ptr [rbp - 0x68]
    r9 = v8647;

    // 0x18132c3a1: imul rdx, rdi
    rdx = t462;

    // 0x18132c3af: imul rdi, rsi
    rdi = t463;

    // 0x18132c3bd: add rsi, rdi
    rsi = t464;

    // 0x18132c3c0: imul rsi, r9
    rsi = t465;

    // 0x18132c3c4: sub rdi, rsi
    rdi = t466;

    // 0x18132c3c7: mov r9, rdi
    r9 = v9981;

    // 0x18132c3d4: add rdi, r9
    rdi = t467;

    // 0x18132c3d7: imul rdi, r13
    rdi = t468;

    // 0x18132c3db: add rdx, r8
    rdx = t469;

    // 0x18132c3de: add rdx, rsi
    rdx = t470;

    // 0x18132c3e1: add rdx, rdi
    rdx = t471;

    // 0x18132c3ee: add rax, rdx
    rax = t472;

    // 0x18132c3f1: add rax, rcx
    rax = t473;

    // 0x18132c3f4: add rsp, 0xc8
    rsp = t474;

    // 0x18132c3fb: pop rbp
    rbp = v5845;
    rsp = t475;

    // 0x180405f20: mov rsp, r12
    rsp = v9484;

    // 0x180405f23: call 0x180390039
    rsp = t476;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9512;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v2048;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9574;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9658;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9718;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9555;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9762;

    // 0x180390124: ret
    rsp = t477;

    // 0x180405f28: lea rsp, [rsp + 0x1c0]
    rsp = t478;

    // 0x180405f30: call 0x180074be2
    rsp = t479;

    // 0x180074be2: push r14
    rsp = t480;

    // 0x180074be4: push rsi
    rsp = t481;

    // 0x180074be5: push rdi
    rsp = t482;

    // 0x180074be6: push rbp
    rsp = t483;

    // 0x180074be7: push rbx
    rsp = t484;

    // 0x180074be8: sub rsp, 0x30
    rsp = t485;

    // 0x180074bec: mov rsi, r9
    rsi = v10101;

    // 0x180074bef: mov rax, r8
    rax = v10079;

    // 0x180074bf2: mov r9d, edx
    r9 = t486;

    // 0x180074bf5: mov rdi, rcx
    rdi = v10087;

    // 0x180074bf8: mov r8d, dword ptr [rsp + 0x80]
    r8 = t487;

    // 0x180074c0a: mov r10, rsi
    r10 = v10219;

    // 0x180074c0d: imul r10, rdx
    r10 = t488;

    // 0x180074c11: mov r14, r10
    r14 = v10235;

    // 0x180074c14: shr r14, 0x20
    r14 = t489;

    // 0x180074c18: mov rcx, r10
    rcx = v10235;

    // 0x180074c1b: shr rcx, 0x3c
    rcx = t490;

    // 0x180074c1f: shr r14, cl
    r14 = t491;

    // 0x180074c22: mov ebp, dword ptr [rsp + 0x90]
    rbp = 0x0;

    // 0x180074c29: xor r14, r10
    r14 = t492;

    // 0x180074c2c: imul r14, rdx
    r14 = t493;

    // 0x180074c30: xor r14, rsi
    r14 = t494;

    // 0x180074c3d: imul rcx, r14
    rcx = t495;

    // 0x180074c48: neg rcx
    rcx = t496;

    // 0x180074c55: imul r10, r14
    r10 = t497;

    // 0x180074c59: xor r10, qword ptr [rdx + rcx]
    r10 = v10302;

    // 0x180074c6e: xor rdx, r10
    rdx = t498;

    // 0x180074c7b: imul r10, r14
    r10 = t499;

    // 0x180074c89: xor r11, r10
    r11 = t500;

    // 0x180074c8c: imul r11, rdx
    r11 = t501;

    // 0x180074c98: mov rcx, rdi
    rcx = v10226;

    // 0x180074c9b: mov rdx, rax
    rdx = v10221;

    // 0x180074c9e: call r11
    rsp = t502;

    // 0x18039cde8: call 0x180390136
    *(uint64_t*)0x7fff001fee38 = 0x18039cded;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t503;
    *(uint8_t*)0x7fff001fee4e = t504;
    *(uint8_t*)0x7fff001fee4d = t505;
    *(uint8_t*)0x7fff001fee4c = t506;
    *(uint8_t*)0x7fff001fee4b = t507;
    *(uint8_t*)0x7fff001fee4a = t508;
    *(uint8_t*)0x7fff001fee49 = t509;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t510;
    *(uint8_t*)0x7fff001fee7e = t511;
    *(uint8_t*)0x7fff001fee7d = t512;
    *(uint8_t*)0x7fff001fee7c = t513;
    *(uint8_t*)0x7fff001fee7b = t514;
    *(uint8_t*)0x7fff001fee7a = t515;
    *(uint8_t*)0x7fff001fee79 = t516;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t517;
    *(uint8_t*)0x7fff001fee26 = t518;
    *(uint8_t*)0x7fff001fee25 = t519;
    *(uint8_t*)0x7fff001fee24 = t520;
    *(uint8_t*)0x7fff001fee23 = t521;
    *(uint8_t*)0x7fff001fee22 = t522;
    *(uint8_t*)0x7fff001fee21 = t523;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t524;
    *(uint8_t*)0x7fff001feebe = t525;
    *(uint8_t*)0x7fff001feebd = t526;
    *(uint8_t*)0x7fff001feebc = t527;
    *(uint8_t*)0x7fff001feebb = t528;
    *(uint8_t*)0x7fff001feeba = t529;
    *(uint8_t*)0x7fff001feeb9 = t530;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t531;
    *(uint8_t*)0x7fff001feec6 = t532;
    *(uint8_t*)0x7fff001feec5 = t533;
    *(uint8_t*)0x7fff001feec4 = t534;
    *(uint8_t*)0x7fff001feec3 = t535;
    *(uint8_t*)0x7fff001feec2 = t536;
    *(uint8_t*)0x7fff001feec1 = t537;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t538;
    *(uint8_t*)0x7fff001feee6 = t539;
    *(uint8_t*)0x7fff001feee5 = t540;
    *(uint8_t*)0x7fff001feee4 = t541;
    *(uint8_t*)0x7fff001feee3 = t542;
    *(uint8_t*)0x7fff001feee2 = t543;
    *(uint8_t*)0x7fff001feee1 = t544;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t545;
    *(uint8_t*)0x7fff001feefe = t546;
    *(uint8_t*)0x7fff001feefd = t547;
    *(uint8_t*)0x7fff001feefc = t548;
    *(uint8_t*)0x7fff001feefb = t549;
    *(uint8_t*)0x7fff001feefa = t550;
    *(uint8_t*)0x7fff001feef9 = t551;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t552;
    *(uint8_t*)0x7fff001fef0e = t553;
    *(uint8_t*)0x7fff001fef0d = t554;
    *(uint8_t*)0x7fff001fef0c = t555;
    *(uint8_t*)0x7fff001fef0b = t556;
    *(uint8_t*)0x7fff001fef0a = t557;
    *(uint8_t*)0x7fff001fef09 = t558;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t559;
    *(uint8_t*)0x7fff001fef36 = t560;
    *(uint8_t*)0x7fff001fef35 = t561;
    *(uint8_t*)0x7fff001fef34 = t562;
    *(uint8_t*)0x7fff001fef33 = t563;
    *(uint8_t*)0x7fff001fef32 = t564;
    *(uint8_t*)0x7fff001fef31 = t565;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t566;
    *(uint8_t*)0x7fff001fef66 = t567;
    *(uint8_t*)0x7fff001fef65 = t568;
    *(uint8_t*)0x7fff001fef64 = t569;
    *(uint8_t*)0x7fff001fef63 = t570;
    *(uint8_t*)0x7fff001fef62 = t571;
    *(uint8_t*)0x7fff001fef61 = t572;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t573;
    *(uint8_t*)0x7fff001fef7e = t574;
    *(uint8_t*)0x7fff001fef7d = t575;
    *(uint8_t*)0x7fff001fef7c = t576;
    *(uint8_t*)0x7fff001fef7b = t577;
    *(uint8_t*)0x7fff001fef7a = t578;
    *(uint8_t*)0x7fff001fef79 = t579;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t580;
    *(uint8_t*)0x7fff001fefbe = t581;
    *(uint8_t*)0x7fff001fefbd = t582;
    *(uint8_t*)0x7fff001fefbc = t583;
    *(uint8_t*)0x7fff001fefbb = t584;
    *(uint8_t*)0x7fff001fefba = t585;
    *(uint8_t*)0x7fff001fefb9 = t586;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039cdf7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18012135e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18012136f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18132b98e: push rbp
    *(uint8_t*)0x7fff001fee37 = t580;
    *(uint8_t*)0x7fff001fee36 = t581;
    *(uint8_t*)0x7fff001fee35 = t582;
    *(uint8_t*)0x7fff001fee34 = t583;
    *(uint8_t*)0x7fff001fee33 = t584;
    *(uint8_t*)0x7fff001fee32 = t585;
    *(uint8_t*)0x7fff001fee31 = t586;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18132b9c8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x626816d0248b008;

    // 0x18132b9dd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4a24da73b0386f88;

    // 0x18132b9ee: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4a24da73b0386f87;

    // 0x18132bad8: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v3025;

    // 0x18132bb52: cmp r11, rax
    *(bytes<0>*)<sym> = 0x42e78f28db94a419;

    // 0x18132bb5a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t587;
    *(uint8_t*)0x7fff001fedb6 = t588;
    *(uint8_t*)0x7fff001fedb5 = t589;
    *(uint8_t*)0x7fff001fedb4 = t590;
    *(uint8_t*)0x7fff001fedb3 = t591;
    *(uint8_t*)0x7fff001fedb2 = t592;
    *(uint8_t*)0x7fff001fedb1 = t593;
    *(uint64_t*)0x7fff001fedb0 = v3269;

    // 0x18132bb63: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3282;

    // 0x18132bb72: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t594;
    *(uint8_t*)0x7fff001fed96 = t595;
    *(uint8_t*)0x7fff001fed95 = t596;
    *(uint8_t*)0x7fff001fed94 = t597;
    *(uint8_t*)0x7fff001fed93 = t598;
    *(uint8_t*)0x7fff001fed92 = t599;
    *(uint8_t*)0x7fff001fed91 = t600;
    *(uint64_t*)0x7fff001fed90 = v3295;

    // 0x18132bb81: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3308;

    // 0x18132bb90: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t601;
    *(uint8_t*)0x7fff001fee0e = t602;
    *(uint8_t*)0x7fff001fee0d = t603;
    *(uint8_t*)0x7fff001fee0c = t604;
    *(uint8_t*)0x7fff001fee0b = t605;
    *(uint8_t*)0x7fff001fee0a = t606;
    *(uint8_t*)0x7fff001fee09 = t607;
    *(uint64_t*)0x7fff001fee08 = v3321;

    // 0x18132bba4: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3336;

    // 0x18132bbbc: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18132bbf7: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x18132bc50: mov qword ptr [rdx + rcx], r10
    *(uint64_t*)0x7fff001fed68 = v3488;

    // 0x18132bcac: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x18132bcdd: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3668;

    // 0x18132bce4: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3687;

    // 0x18132bcf4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9a9af5171931e142;

    // 0x18132bdbc: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3932;

    // 0x18132bdd3: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3516;

    // 0x18132bde5: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3976;

    // 0x18132be2e: cmp r13, rcx
    *(bytes<0>*)<sym> = t608;

    // 0x18132be38: movzx edx, dl
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x18132be5d: and r9d, edx
    *(bytes<0>*)<sym> = t611;

    // 0x18132be63: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t612;
    *(uint8_t*)0x7fff001fedc6 = t613;
    *(uint8_t*)0x7fff001fedc5 = t614;
    *(uint8_t*)0x7fff001fedc4 = t615;
    *(uint8_t*)0x7fff001fedc3 = t616;
    *(uint8_t*)0x7fff001fedc2 = t617;
    *(uint8_t*)0x7fff001fedc1 = t618;
    *(uint64_t*)0x7fff001fedc0 = v4131;

    // 0x18132bef0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddd = 0x62;
    *(uint8_t*)0x7fff001feddc = 0x5e;
    *(uint8_t*)0x7fff001feddb = 0x69;
    *(uint8_t*)0x7fff001fedda = 0x25;
    *(uint8_t*)0x7fff001fedd9 = 0x9d;
    *(uint64_t*)0x7fff001fedd8 = v4300;

    // 0x18132bf30: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4380;

    // 0x18132bf38: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3923;

    // 0x18132bf59: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4442;

    // 0x18132bfbd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x4e;
    *(uint8_t*)0x7fff001fedee = 0x7c;
    *(uint8_t*)0x7fff001feded = 0x23;
    *(uint8_t*)0x7fff001fedec = 0xfc;
    *(uint8_t*)0x7fff001fedeb = 0x94;
    *(uint8_t*)0x7fff001fedea = 0x8f;
    *(uint8_t*)0x7fff001fede9 = 0x2;
    *(uint64_t*)0x7fff001fede8 = v4555;

    // 0x18132bfee: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4617;

    // 0x18132c017: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t619;
    *(uint8_t*)0x7fff001fedf6 = t620;
    *(uint8_t*)0x7fff001fedf5 = t621;
    *(uint8_t*)0x7fff001fedf4 = t622;
    *(uint8_t*)0x7fff001fedf3 = t623;
    *(uint8_t*)0x7fff001fedf2 = t624;
    *(uint8_t*)0x7fff001fedf1 = t625;
    *(uint64_t*)0x7fff001fedf0 = v4683;

    // 0x18132c0d7: mov edx, r12d
    *(bytes<0>*)<sym> = t626;

    // 0x18132c0e0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4913;

    // 0x18132c125: mov dword ptr [rcx + r13], r14d
    *(uint8_t*)0x7fff001fed6b = t627;
    *(uint8_t*)0x7fff001fed6a = t628;
    *(uint8_t*)0x7fff001fed69 = t629;
    *(uint32_t*)0x7fff001fed68 = t630;

    // 0x18132c142: cmp r15, rax
    *(bytes<0>*)<sym> = t631;

    // 0x18132c148: movzx eax, dl
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x18132c14b: and ebx, eax
    *(bytes<0>*)<sym> = t634;

    // 0x18132c1fb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t635;
    *(uint8_t*)0x7fff001fee46 = t636;
    *(uint8_t*)0x7fff001fee45 = t637;
    *(uint8_t*)0x7fff001fee44 = t638;
    *(uint8_t*)0x7fff001fee43 = t639;
    *(uint8_t*)0x7fff001fee42 = t640;
    *(uint8_t*)0x7fff001fee41 = t641;
    *(uint64_t*)0x7fff001fee40 = v5202;

    // 0x18132c210: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t642;
    *(uint8_t*)0x7fff001fee7e = t643;
    *(uint8_t*)0x7fff001fee7d = t644;
    *(uint8_t*)0x7fff001fee7c = t645;
    *(uint8_t*)0x7fff001fee7b = t646;
    *(uint8_t*)0x7fff001fee7a = t647;
    *(uint8_t*)0x7fff001fee79 = t648;
    *(uint64_t*)0x7fff001fee78 = v5302;

    // 0x18132c22d: mov edi, eax
    *(bytes<0>*)<sym> = t649;

    // 0x18132c239: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t650;
    *(uint8_t*)0x7fff001feec6 = t651;
    *(uint8_t*)0x7fff001feec5 = t652;
    *(uint8_t*)0x7fff001feec4 = t653;
    *(uint8_t*)0x7fff001feec3 = t654;
    *(uint8_t*)0x7fff001feec2 = t655;
    *(uint8_t*)0x7fff001feec1 = t656;
    *(uint64_t*)0x7fff001feec0 = v5364;

    // 0x18132c28c: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t657;
    *(uint8_t*)0x7fff001feece = t658;
    *(uint8_t*)0x7fff001feecd = t659;
    *(uint8_t*)0x7fff001feecc = t660;
    *(uint8_t*)0x7fff001feecb = t661;
    *(uint8_t*)0x7fff001feeca = t662;
    *(uint8_t*)0x7fff001feec9 = t663;
    *(uint64_t*)0x7fff001feec8 = v5448;

    // 0x18132c2c5: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t664;
    *(uint8_t*)0x7fff001fef0e = t665;
    *(uint8_t*)0x7fff001fef0d = t666;
    *(uint8_t*)0x7fff001fef0c = t667;
    *(uint8_t*)0x7fff001fef0b = t668;
    *(uint8_t*)0x7fff001fef0a = t669;
    *(uint8_t*)0x7fff001fef09 = t670;
    *(uint64_t*)0x7fff001fef08 = v5508;

    // 0x18132c2cd: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t671;
    *(uint8_t*)0x7fff001fefb6 = t672;
    *(uint8_t*)0x7fff001fefb5 = t673;
    *(uint8_t*)0x7fff001fefb4 = t674;
    *(uint8_t*)0x7fff001fefb3 = t675;
    *(uint8_t*)0x7fff001fefb2 = t676;
    *(uint8_t*)0x7fff001fefb1 = t677;
    *(uint64_t*)0x7fff001fefb0 = v5345;

    // 0x18132c2e6: mov qword ptr [r12 + 0x190], r8
    *(uint8_t*)0x7fff001fefd7 = t678;
    *(uint8_t*)0x7fff001fefd6 = t679;
    *(uint8_t*)0x7fff001fefd5 = t680;
    *(uint8_t*)0x7fff001fefd4 = t681;
    *(uint8_t*)0x7fff001fefd3 = t682;
    *(uint8_t*)0x7fff001fefd2 = t683;
    *(uint8_t*)0x7fff001fefd1 = t684;
    *(uint64_t*)0x7fff001fefd0 = v5552;

    // 0x18132c32c: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t685;
    *(uint8_t*)0x7fff001fefde = t686;
    *(uint8_t*)0x7fff001fefdd = t687;
    *(uint8_t*)0x7fff001fefdc = t688;
    *(uint8_t*)0x7fff001fefdb = t689;
    *(uint8_t*)0x7fff001fefda = t690;
    *(uint8_t*)0x7fff001fefd9 = t691;
    *(uint64_t*)0x7fff001fefd8 = v5621;

    // 0x18132c37c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t692;
    *(uint8_t*)0x7fff001fefe6 = t693;
    *(uint8_t*)0x7fff001fefe5 = t694;
    *(uint8_t*)0x7fff001fefe4 = t695;
    *(uint8_t*)0x7fff001fefe3 = t696;
    *(uint8_t*)0x7fff001fefe2 = t697;
    *(uint8_t*)0x7fff001fefe1 = t698;
    *(uint64_t*)0x7fff001fefe0 = v5708;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5849;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t699;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = v2075;
    *(uint8_t*)0x7fff001fee06 = v2076;
    *(uint8_t*)0x7fff001fee05 = v2077;
    *(uint8_t*)0x7fff001fee04 = v2078;
    *(uint8_t*)0x7fff001fee03 = v2079;
    *(uint8_t*)0x7fff001fee02 = v2080;
    *(uint8_t*)0x7fff001fee01 = v2081;
    *(uint8_t*)0x7fff001fedff = v5279;
    *(uint8_t*)0x7fff001fedfe = v5280;
    *(uint8_t*)0x7fff001fedfd = v5281;
    *(uint8_t*)0x7fff001fedfc = v5282;
    *(uint8_t*)0x7fff001fedfb = v5283;
    *(uint8_t*)0x7fff001fedfa = v5284;
    *(uint8_t*)0x7fff001fedf9 = v5285;
    *(uint128_t*)0x7fff001fedf8 = v5882;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x2;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t700;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v5313;
    *(uint8_t*)0x7fff001fee36 = v5314;
    *(uint8_t*)0x7fff001fee35 = v5315;
    *(uint8_t*)0x7fff001fee34 = v5316;
    *(uint8_t*)0x7fff001fee33 = v5317;
    *(uint8_t*)0x7fff001fee32 = v5318;
    *(uint8_t*)0x7fff001fee31 = v5319;
    *(uint8_t*)0x7fff001fee2f = v2146;
    *(uint8_t*)0x7fff001fee2e = v2147;
    *(uint8_t*)0x7fff001fee2d = v2148;
    *(uint8_t*)0x7fff001fee2c = v2149;
    *(uint8_t*)0x7fff001fee2b = v2150;
    *(uint8_t*)0x7fff001fee2a = v2151;
    *(uint8_t*)0x7fff001fee29 = v2152;
    *(uint128_t*)0x7fff001fee28 = v5997;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x7f;
    *(uint8_t*)0x7fff001fee4a = 0xff;
    *(uint8_t*)0x7fff001fee49 = 0xb6;
    *(uint128_t*)0x7fff001fee48 = 0x17fffb669;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t701;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = v2294;
    *(uint8_t*)0x7fff001fee76 = v2295;
    *(uint8_t*)0x7fff001fee75 = v2296;
    *(uint8_t*)0x7fff001fee74 = v2297;
    *(uint8_t*)0x7fff001fee73 = v2298;
    *(uint8_t*)0x7fff001fee72 = v2299;
    *(uint8_t*)0x7fff001fee71 = v2300;
    *(uint8_t*)0x7fff001fee70 = v2301;
    *(uint8_t*)0x7fff001fee6f = v2275;
    *(uint8_t*)0x7fff001fee6e = v2276;
    *(uint8_t*)0x7fff001fee6d = v2277;
    *(uint8_t*)0x7fff001fee6c = v2278;
    *(uint8_t*)0x7fff001fee6b = v2279;
    *(uint8_t*)0x7fff001fee6a = v2280;
    *(uint8_t*)0x7fff001fee69 = v2281;
    *(uint128_t*)0x7fff001fee68 = v6150;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t702;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v5457;
    *(uint8_t*)0x7fff001fee86 = v5458;
    *(uint8_t*)0x7fff001fee85 = v5459;
    *(uint8_t*)0x7fff001fee84 = v5460;
    *(uint8_t*)0x7fff001fee83 = v5461;
    *(uint8_t*)0x7fff001fee82 = v5462;
    *(uint8_t*)0x7fff001fee81 = v5463;
    *(uint8_t*)0x7fff001fee7f = v5373;
    *(uint8_t*)0x7fff001fee7e = v5374;
    *(uint8_t*)0x7fff001fee7d = v5375;
    *(uint8_t*)0x7fff001fee7c = v5376;
    *(uint8_t*)0x7fff001fee7b = v5377;
    *(uint8_t*)0x7fff001fee7a = v5378;
    *(uint8_t*)0x7fff001fee79 = v5379;
    *(uint128_t*)0x7fff001fee78 = v6189;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t703;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = v2365;
    *(uint8_t*)0x7fff001feea6 = v2366;
    *(uint8_t*)0x7fff001feea5 = v2367;
    *(uint8_t*)0x7fff001feea4 = v2368;
    *(uint8_t*)0x7fff001feea3 = v2369;
    *(uint8_t*)0x7fff001feea2 = v2370;
    *(uint8_t*)0x7fff001feea1 = v2371;
    *(uint8_t*)0x7fff001feea0 = v2372;
    *(uint8_t*)0x7fff001fee9f = v2346;
    *(uint8_t*)0x7fff001fee9e = v2347;
    *(uint8_t*)0x7fff001fee9d = v2348;
    *(uint8_t*)0x7fff001fee9c = v2349;
    *(uint8_t*)0x7fff001fee9b = v2350;
    *(uint8_t*)0x7fff001fee9a = v2351;
    *(uint8_t*)0x7fff001fee99 = v2352;
    *(uint128_t*)0x7fff001fee98 = v6266;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t704;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2376;
    *(uint8_t*)0x7fff001feeb6 = v2377;
    *(uint8_t*)0x7fff001feeb5 = v2378;
    *(uint8_t*)0x7fff001feeb4 = v2379;
    *(uint8_t*)0x7fff001feeb3 = v2380;
    *(uint8_t*)0x7fff001feeb2 = v2381;
    *(uint8_t*)0x7fff001feeb1 = v2382;
    *(uint8_t*)0x7fff001feeb0 = v2383;
    *(uint8_t*)0x7fff001feeaf = v2357;
    *(uint8_t*)0x7fff001feeae = v2358;
    *(uint8_t*)0x7fff001feead = v2359;
    *(uint8_t*)0x7fff001feeac = v2360;
    *(uint8_t*)0x7fff001feeab = v2361;
    *(uint8_t*)0x7fff001feeaa = v2362;
    *(uint8_t*)0x7fff001feea9 = v2363;
    *(uint128_t*)0x7fff001feea8 = v6305;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t705;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = v5517;
    *(uint8_t*)0x7fff001feec6 = v5518;
    *(uint8_t*)0x7fff001feec5 = v5519;
    *(uint8_t*)0x7fff001feec4 = v5520;
    *(uint8_t*)0x7fff001feec3 = v5521;
    *(uint8_t*)0x7fff001feec2 = v5522;
    *(uint8_t*)0x7fff001feec1 = v5523;
    *(uint8_t*)0x7fff001feebf = v2401;
    *(uint8_t*)0x7fff001feebe = v2402;
    *(uint8_t*)0x7fff001feebd = v2403;
    *(uint8_t*)0x7fff001feebc = v2404;
    *(uint8_t*)0x7fff001feebb = v2405;
    *(uint8_t*)0x7fff001feeba = v2406;
    *(uint8_t*)0x7fff001feeb9 = v2407;
    *(uint128_t*)0x7fff001feeb8 = v6344;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t706;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v2475;
    *(uint8_t*)0x7fff001feef6 = v2476;
    *(uint8_t*)0x7fff001feef5 = v2477;
    *(uint8_t*)0x7fff001feef4 = v2478;
    *(uint8_t*)0x7fff001feef3 = v2479;
    *(uint8_t*)0x7fff001feef2 = v2480;
    *(uint8_t*)0x7fff001feef1 = v2481;
    *(uint8_t*)0x7fff001feef0 = v2482;
    *(uint8_t*)0x7fff001feeef = v2464;
    *(uint8_t*)0x7fff001feeee = v2465;
    *(uint8_t*)0x7fff001feeed = v2466;
    *(uint8_t*)0x7fff001feeec = v2467;
    *(uint8_t*)0x7fff001feeeb = v2468;
    *(uint8_t*)0x7fff001feeea = v2469;
    *(uint8_t*)0x7fff001feee9 = v2470;
    *(uint128_t*)0x7fff001feee8 = v6459;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t707;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = v2543;
    *(uint8_t*)0x7fff001fef26 = v2544;
    *(uint8_t*)0x7fff001fef25 = v2545;
    *(uint8_t*)0x7fff001fef24 = v2546;
    *(uint8_t*)0x7fff001fef23 = v2547;
    *(uint8_t*)0x7fff001fef22 = v2548;
    *(uint8_t*)0x7fff001fef21 = v2549;
    *(uint8_t*)0x7fff001fef1f = v2524;
    *(uint8_t*)0x7fff001fef1e = v2525;
    *(uint8_t*)0x7fff001fef1d = v2526;
    *(uint8_t*)0x7fff001fef1c = v2527;
    *(uint8_t*)0x7fff001fef1b = v2528;
    *(uint8_t*)0x7fff001fef1a = v2529;
    *(uint8_t*)0x7fff001fef19 = v2530;
    *(uint128_t*)0x7fff001fef18 = v6574;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t708;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = v2554;
    *(uint8_t*)0x7fff001fef36 = v2555;
    *(uint8_t*)0x7fff001fef35 = v2556;
    *(uint8_t*)0x7fff001fef34 = v2557;
    *(uint8_t*)0x7fff001fef33 = v2558;
    *(uint8_t*)0x7fff001fef32 = v2559;
    *(uint8_t*)0x7fff001fef31 = v2560;
    *(uint8_t*)0x7fff001fef2f = v2535;
    *(uint8_t*)0x7fff001fef2e = v2536;
    *(uint8_t*)0x7fff001fef2d = v2537;
    *(uint8_t*)0x7fff001fef2c = v2538;
    *(uint8_t*)0x7fff001fef2b = v2539;
    *(uint8_t*)0x7fff001fef2a = v2540;
    *(uint8_t*)0x7fff001fef29 = v2541;
    *(uint128_t*)0x7fff001fef28 = v6613;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t709;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef77 = v2633;
    *(uint8_t*)0x7fff001fef76 = v2634;
    *(uint8_t*)0x7fff001fef75 = v2635;
    *(uint8_t*)0x7fff001fef74 = v2636;
    *(uint8_t*)0x7fff001fef73 = v2637;
    *(uint8_t*)0x7fff001fef72 = v2638;
    *(uint8_t*)0x7fff001fef71 = v2639;
    *(uint8_t*)0x7fff001fef70 = v2640;
    *(uint8_t*)0x7fff001fef6f = v5528;
    *(uint8_t*)0x7fff001fef6e = v5529;
    *(uint8_t*)0x7fff001fef6d = v5530;
    *(uint8_t*)0x7fff001fef6c = v5531;
    *(uint8_t*)0x7fff001fef6b = v5532;
    *(uint8_t*)0x7fff001fef6a = v5533;
    *(uint8_t*)0x7fff001fef69 = v5534;
    *(uint128_t*)0x7fff001fef68 = v6766;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t710;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef97 = v5630;
    *(uint8_t*)0x7fff001fef96 = v5631;
    *(uint8_t*)0x7fff001fef95 = v5632;
    *(uint8_t*)0x7fff001fef94 = v5633;
    *(uint8_t*)0x7fff001fef93 = v5634;
    *(uint8_t*)0x7fff001fef92 = v5635;
    *(uint8_t*)0x7fff001fef91 = v5636;
    *(uint8_t*)0x7fff001fef8f = v5561;
    *(uint8_t*)0x7fff001fef8e = v5562;
    *(uint8_t*)0x7fff001fef8d = v5563;
    *(uint8_t*)0x7fff001fef8c = v5564;
    *(uint8_t*)0x7fff001fef8b = v5565;
    *(uint8_t*)0x7fff001fef8a = v5566;
    *(uint8_t*)0x7fff001fef89 = v5567;
    *(uint128_t*)0x7fff001fef88 = v6843;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31cb7: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedff = t711;
    *(uint8_t*)0x7fff001fedfe = t712;
    *(uint8_t*)0x7fff001fedfd = t713;
    *(uint8_t*)0x7fff001fedfc = t714;
    *(uint8_t*)0x7fff001fedfb = t715;
    *(uint8_t*)0x7fff001fedfa = t716;
    *(uint8_t*)0x7fff001fedf9 = t717;
    *(uint64_t*)0x7fff001fedf8 = v6905;

    // 0x180a31cc8: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef97 = t718;
    *(uint8_t*)0x7fff001fef96 = t719;
    *(uint8_t*)0x7fff001fef95 = t720;
    *(uint8_t*)0x7fff001fef94 = t721;
    *(uint8_t*)0x7fff001fef93 = t722;
    *(uint8_t*)0x7fff001fef92 = t723;
    *(uint8_t*)0x7fff001fef91 = t724;
    *(uint64_t*)0x7fff001fef90 = v6926;

    // 0x18132b98e: push rbp
    *(uint8_t*)0x7fff001fede7 = t725;
    *(uint8_t*)0x7fff001fede6 = t726;
    *(uint8_t*)0x7fff001fede5 = t727;
    *(uint8_t*)0x7fff001fede4 = t728;
    *(uint8_t*)0x7fff001fede3 = t729;
    *(uint8_t*)0x7fff001fede2 = t730;
    *(uint8_t*)0x7fff001fede1 = t731;
    *(uint64_t*)0x7fff001fede0 = v5845;

    // 0x18132b9c8: cmp r14, rax
    *(bytes<0>*)<sym> = t732;

    // 0x18132b9cf: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001feddf = t733;
    *(uint8_t*)0x7fff001feddf = t733;

    // 0x18132b9dd: cmp r14, rax
    *(bytes<0>*)<sym> = t734;

    // 0x18132b9ee: cmp r14, rax
    *(bytes<0>*)<sym> = t735;

    // 0x18132b9f4: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fedde = t736;
    *(uint8_t*)0x7fff001fedde = t736;

    // 0x18132b9fa: movzx edi, al
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x18132bad8: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed37 = t739;
    *(uint8_t*)0x7fff001fed36 = t740;
    *(uint8_t*)0x7fff001fed35 = t741;
    *(uint8_t*)0x7fff001fed34 = t742;
    *(uint8_t*)0x7fff001fed33 = t743;
    *(uint8_t*)0x7fff001fed32 = t744;
    *(uint8_t*)0x7fff001fed31 = t745;
    *(uint64_t*)0x7fff001fed30 = v7222;

    // 0x18132bb52: cmp r11, rax
    *(bytes<0>*)<sym> = t746;

    // 0x18132bb5a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fed67 = t747;
    *(uint8_t*)0x7fff001fed66 = t748;
    *(uint8_t*)0x7fff001fed65 = t749;
    *(uint8_t*)0x7fff001fed64 = t750;
    *(uint8_t*)0x7fff001fed63 = t751;
    *(uint8_t*)0x7fff001fed62 = t752;
    *(uint8_t*)0x7fff001fed61 = t753;
    *(uint64_t*)0x7fff001fed60 = v7466;

    // 0x18132bb63: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v7479;

    // 0x18132bb72: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed47 = t754;
    *(uint8_t*)0x7fff001fed46 = t755;
    *(uint8_t*)0x7fff001fed45 = t756;
    *(uint8_t*)0x7fff001fed44 = t757;
    *(uint8_t*)0x7fff001fed43 = t758;
    *(uint8_t*)0x7fff001fed42 = t759;
    *(uint8_t*)0x7fff001fed41 = t760;
    *(uint64_t*)0x7fff001fed40 = v7492;

    // 0x18132bb81: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed3f = t761;
    *(uint8_t*)0x7fff001fed3e = t762;
    *(uint8_t*)0x7fff001fed3d = t763;
    *(uint8_t*)0x7fff001fed3c = t764;
    *(uint8_t*)0x7fff001fed3b = t765;
    *(uint8_t*)0x7fff001fed3a = t766;
    *(uint8_t*)0x7fff001fed39 = t767;
    *(uint64_t*)0x7fff001fed38 = v7505;

    // 0x18132bb90: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedbf = t768;
    *(uint8_t*)0x7fff001fedbe = t769;
    *(uint8_t*)0x7fff001fedbd = t770;
    *(uint8_t*)0x7fff001fedbc = t771;
    *(uint8_t*)0x7fff001fedbb = t772;
    *(uint8_t*)0x7fff001fedba = t773;
    *(uint8_t*)0x7fff001fedb9 = t774;
    *(uint64_t*)0x7fff001fedb8 = v7518;

    // 0x18132bba4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed2f = t775;
    *(uint8_t*)0x7fff001fed2e = t776;
    *(uint8_t*)0x7fff001fed2d = t777;
    *(uint8_t*)0x7fff001fed2c = t778;
    *(uint8_t*)0x7fff001fed2b = t779;
    *(uint8_t*)0x7fff001fed2a = t780;
    *(uint8_t*)0x7fff001fed29 = t781;
    *(uint64_t*)0x7fff001fed28 = v7533;

    // 0x18132bbbc: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18132bbf7: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed4f = t782;
    *(uint8_t*)0x7fff001fed4e = t783;
    *(uint8_t*)0x7fff001fed4d = t784;
    *(uint8_t*)0x7fff001fed4c = t785;
    *(uint8_t*)0x7fff001fed4b = t786;
    *(uint8_t*)0x7fff001fed4a = t787;
    *(uint8_t*)0x7fff001fed49 = t788;
    *(uint64_t*)0x7fff001fed48 = v6882;

    // 0x18132bc50: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fefff = t789;
    *(uint8_t*)0x7fff001feffe = t790;
    *(uint8_t*)0x7fff001feffd = t791;
    *(uint8_t*)0x7fff001feffc = t792;
    *(uint8_t*)0x7fff001feffb = t793;
    *(uint8_t*)0x7fff001feffa = t794;
    *(uint8_t*)0x7fff001feff9 = t795;
    *(uint64_t*)0x7fff001feff8 = v7685;

    // 0x18132bc54: and r13d, ebx
    *(bytes<0>*)<sym> = t796;

    // 0x18132bcac: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v6987;

    // 0x18132bcdd: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fed6f = t797;
    *(uint8_t*)0x7fff001fed6e = t798;
    *(uint8_t*)0x7fff001fed6d = t799;
    *(uint8_t*)0x7fff001fed6c = t800;
    *(uint8_t*)0x7fff001fed6b = t801;
    *(uint8_t*)0x7fff001fed6a = t802;
    *(uint8_t*)0x7fff001fed69 = t803;
    *(uint64_t*)0x7fff001fed68 = v7866;

    // 0x18132bce4: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedaf = t804;
    *(uint8_t*)0x7fff001fedae = t805;
    *(uint8_t*)0x7fff001fedad = t806;
    *(uint8_t*)0x7fff001fedac = t807;
    *(uint8_t*)0x7fff001fedab = t808;
    *(uint8_t*)0x7fff001fedaa = t809;
    *(uint8_t*)0x7fff001feda9 = t810;
    *(uint64_t*)0x7fff001feda8 = v7885;

    // 0x18132bcf4: cmp r14, rcx
    *(bytes<0>*)<sym> = t811;

    // 0x18132bd2c: mov dword ptr [rcx + rsi], r12d
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x0;
    *(uint32_t*)0x7fff001fefe8 = 0x0;

    // 0x18132bdaf: mov r8d, r9d
    *(bytes<0>*)<sym> = t812;

    // 0x18132bdb5: and r8d, edx
    *(bytes<0>*)<sym> = t813;

    // 0x18132bdb8: movzx r9d, r8b
    *(bytes<0>*)<sym> = t814;
    *(bytes<0>*)<sym> = t815;

    // 0x18132bdbc: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fed5f = t816;
    *(uint8_t*)0x7fff001fed5e = t817;
    *(uint8_t*)0x7fff001fed5d = t818;
    *(uint8_t*)0x7fff001fed5c = t819;
    *(uint8_t*)0x7fff001fed5b = t820;
    *(uint8_t*)0x7fff001fed5a = t821;
    *(uint8_t*)0x7fff001fed59 = t822;
    *(uint64_t*)0x7fff001fed58 = v8134;

    // 0x18132bdd3: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fedb7 = t823;
    *(uint8_t*)0x7fff001fedb6 = t824;
    *(uint8_t*)0x7fff001fedb5 = t825;
    *(uint8_t*)0x7fff001fedb4 = t826;
    *(uint8_t*)0x7fff001fedb3 = t827;
    *(uint8_t*)0x7fff001fedb2 = t828;
    *(uint8_t*)0x7fff001fedb1 = t829;
    *(uint64_t*)0x7fff001fedb0 = v7714;

    // 0x18132bde5: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fed87 = t830;
    *(uint8_t*)0x7fff001fed86 = t831;
    *(uint8_t*)0x7fff001fed85 = t832;
    *(uint8_t*)0x7fff001fed84 = t833;
    *(uint8_t*)0x7fff001fed83 = t834;
    *(uint8_t*)0x7fff001fed82 = t835;
    *(uint8_t*)0x7fff001fed81 = t836;
    *(uint64_t*)0x7fff001fed80 = v8178;

    // 0x18132be2e: cmp r13, rcx
    *(bytes<0>*)<sym> = t837;

    // 0x18132be38: movzx edx, dl
    *(bytes<0>*)<sym> = t838;
    *(bytes<0>*)<sym> = t839;

    // 0x18132be5d: and r9d, edx
    *(bytes<0>*)<sym> = t840;

    // 0x18132be63: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fed77 = t841;
    *(uint8_t*)0x7fff001fed76 = t842;
    *(uint8_t*)0x7fff001fed75 = t843;
    *(uint8_t*)0x7fff001fed74 = t844;
    *(uint8_t*)0x7fff001fed73 = t845;
    *(uint8_t*)0x7fff001fed72 = t846;
    *(uint8_t*)0x7fff001fed71 = t847;
    *(uint64_t*)0x7fff001fed70 = v8333;

    // 0x18132bef0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fed8f = 0x4d;
    *(uint8_t*)0x7fff001fed8e = 0xe5;
    *(uint8_t*)0x7fff001fed8d = 0x62;
    *(uint8_t*)0x7fff001fed8c = 0x5e;
    *(uint8_t*)0x7fff001fed8b = 0x69;
    *(uint8_t*)0x7fff001fed8a = 0x25;
    *(uint8_t*)0x7fff001fed89 = 0x9d;
    *(uint64_t*)0x7fff001fed88 = v8502;

    // 0x18132bf30: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fed97 = 0xb0;
    *(uint8_t*)0x7fff001fed96 = 0xcd;
    *(uint8_t*)0x7fff001fed95 = 0x5c;
    *(uint8_t*)0x7fff001fed94 = 0xdc;
    *(uint8_t*)0x7fff001fed93 = 0x59;
    *(uint8_t*)0x7fff001fed92 = 0xe1;
    *(uint8_t*)0x7fff001fed91 = 0x47;
    *(uint64_t*)0x7fff001fed90 = v8582;

    // 0x18132bf38: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fedc7 = t848;
    *(uint8_t*)0x7fff001fedc6 = t849;
    *(uint8_t*)0x7fff001fedc5 = t850;
    *(uint8_t*)0x7fff001fedc4 = t851;
    *(uint8_t*)0x7fff001fedc3 = t852;
    *(uint8_t*)0x7fff001fedc2 = t853;
    *(uint8_t*)0x7fff001fedc1 = t854;
    *(uint64_t*)0x7fff001fedc0 = v8122;

    // 0x18132bf3c: mov ecx, r14d
    *(bytes<0>*)<sym> = t855;

    // 0x18132bf56: movzx ecx, cl
    *(bytes<0>*)<sym> = t856;
    *(bytes<0>*)<sym> = t857;

    // 0x18132bf59: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fed7f = t858;
    *(uint8_t*)0x7fff001fed7e = t859;
    *(uint8_t*)0x7fff001fed7d = t860;
    *(uint8_t*)0x7fff001fed7c = t861;
    *(uint8_t*)0x7fff001fed7b = t862;
    *(uint8_t*)0x7fff001fed7a = t863;
    *(uint8_t*)0x7fff001fed79 = t864;
    *(uint64_t*)0x7fff001fed78 = v8647;

    // 0x18132bf9d: mov dword ptr [rcx + rbx], r14d
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint32_t*)0x7fff001fefe0 = 0x0;

    // 0x18132bfbd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fed9f = 0x4e;
    *(uint8_t*)0x7fff001fed9e = 0x7c;
    *(uint8_t*)0x7fff001fed9d = 0x23;
    *(uint8_t*)0x7fff001fed9c = 0xfc;
    *(uint8_t*)0x7fff001fed9b = 0x94;
    *(uint8_t*)0x7fff001fed9a = 0x8f;
    *(uint8_t*)0x7fff001fed99 = 0x2;
    *(uint64_t*)0x7fff001fed98 = v8760;

    // 0x18132bfee: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8822;

    // 0x18132c017: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001feda7 = t865;
    *(uint8_t*)0x7fff001feda6 = t866;
    *(uint8_t*)0x7fff001feda5 = t867;
    *(uint8_t*)0x7fff001feda4 = t868;
    *(uint8_t*)0x7fff001feda3 = t869;
    *(uint8_t*)0x7fff001feda2 = t870;
    *(uint8_t*)0x7fff001feda1 = t871;
    *(uint64_t*)0x7fff001feda0 = v8888;

    // 0x18132c0d7: mov edx, r12d
    *(bytes<0>*)<sym> = t872;

    // 0x18132c0dd: movzx edx, dl
    *(bytes<0>*)<sym> = t873;
    *(bytes<0>*)<sym> = t874;

    // 0x18132c0e0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fedd7 = t875;
    *(uint8_t*)0x7fff001fedd6 = t876;
    *(uint8_t*)0x7fff001fedd5 = t877;
    *(uint8_t*)0x7fff001fedd4 = t878;
    *(uint8_t*)0x7fff001fedd3 = t879;
    *(uint8_t*)0x7fff001fedd2 = t880;
    *(uint8_t*)0x7fff001fedd1 = t881;
    *(uint64_t*)0x7fff001fedd0 = v9120;

    // 0x18132c125: mov dword ptr [rcx + r13], r14d
    *(uint8_t*)0x7fff001fefdb = t882;
    *(uint8_t*)0x7fff001fefda = t883;
    *(uint8_t*)0x7fff001fefd9 = t884;
    *(uint32_t*)0x7fff001fefd8 = t885;

    // 0x18132c142: cmp r15, rax
    *(bytes<0>*)<sym> = t886;

    // 0x18132c148: movzx eax, dl
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x18132c14b: and ebx, eax
    *(bytes<0>*)<sym> = t889;

    // 0x18132c1c8: mov esi, r15d
    *(bytes<0>*)<sym> = t890;

    // 0x18132c1fb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedff = t891;
    *(uint8_t*)0x7fff001fedfe = t892;
    *(uint8_t*)0x7fff001fedfd = t893;
    *(uint8_t*)0x7fff001fedfc = t894;
    *(uint8_t*)0x7fff001fedfb = t895;
    *(uint8_t*)0x7fff001fedfa = t896;
    *(uint8_t*)0x7fff001fedf9 = t897;
    *(uint64_t*)0x7fff001fedf8 = v9409;

    // 0x18132c1ff: movzx esi, dil
    *(bytes<0>*)<sym> = t898;
    *(bytes<0>*)<sym> = t899;

    // 0x18132c210: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee37 = t900;
    *(uint8_t*)0x7fff001fee36 = t901;
    *(uint8_t*)0x7fff001fee35 = t902;
    *(uint8_t*)0x7fff001fee34 = t903;
    *(uint8_t*)0x7fff001fee33 = t904;
    *(uint8_t*)0x7fff001fee32 = t905;
    *(uint8_t*)0x7fff001fee31 = t906;
    *(uint64_t*)0x7fff001fee30 = v9512;

    // 0x18132c22d: mov edi, eax
    *(bytes<0>*)<sym> = t907;

    // 0x18132c239: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001fee7f = t908;
    *(uint8_t*)0x7fff001fee7e = t909;
    *(uint8_t*)0x7fff001fee7d = t910;
    *(uint8_t*)0x7fff001fee7c = t911;
    *(uint8_t*)0x7fff001fee7b = t912;
    *(uint8_t*)0x7fff001fee7a = t913;
    *(uint8_t*)0x7fff001fee79 = t914;
    *(uint64_t*)0x7fff001fee78 = v9574;

    // 0x18132c28c: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001fee87 = t915;
    *(uint8_t*)0x7fff001fee86 = t916;
    *(uint8_t*)0x7fff001fee85 = t917;
    *(uint8_t*)0x7fff001fee84 = t918;
    *(uint8_t*)0x7fff001fee83 = t919;
    *(uint8_t*)0x7fff001fee82 = t920;
    *(uint8_t*)0x7fff001fee81 = t921;
    *(uint64_t*)0x7fff001fee80 = v9658;

    // 0x18132c2c5: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001feec7 = t922;
    *(uint8_t*)0x7fff001feec6 = t923;
    *(uint8_t*)0x7fff001feec5 = t924;
    *(uint8_t*)0x7fff001feec4 = t925;
    *(uint8_t*)0x7fff001feec3 = t926;
    *(uint8_t*)0x7fff001feec2 = t927;
    *(uint8_t*)0x7fff001feec1 = t928;
    *(uint64_t*)0x7fff001feec0 = v9718;

    // 0x18132c2cd: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fef6f = t929;
    *(uint8_t*)0x7fff001fef6e = t930;
    *(uint8_t*)0x7fff001fef6d = t931;
    *(uint8_t*)0x7fff001fef6c = t932;
    *(uint8_t*)0x7fff001fef6b = t933;
    *(uint8_t*)0x7fff001fef6a = t934;
    *(uint8_t*)0x7fff001fef69 = t935;
    *(uint64_t*)0x7fff001fef68 = v9555;

    // 0x18132c2e6: mov qword ptr [r12 + 0x190], r8
    *(uint8_t*)0x7fff001fef8f = t936;
    *(uint8_t*)0x7fff001fef8e = t937;
    *(uint8_t*)0x7fff001fef8d = t938;
    *(uint8_t*)0x7fff001fef8c = t939;
    *(uint8_t*)0x7fff001fef8b = t940;
    *(uint8_t*)0x7fff001fef8a = t941;
    *(uint8_t*)0x7fff001fef89 = t942;
    *(uint64_t*)0x7fff001fef88 = v9762;

    // 0x18132c32c: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fef97 = t943;
    *(uint8_t*)0x7fff001fef96 = t944;
    *(uint8_t*)0x7fff001fef95 = t945;
    *(uint8_t*)0x7fff001fef94 = t946;
    *(uint8_t*)0x7fff001fef93 = t947;
    *(uint8_t*)0x7fff001fef92 = t948;
    *(uint8_t*)0x7fff001fef91 = t949;
    *(uint64_t*)0x7fff001fef90 = v9831;

    // 0x18132c37c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fef9f = t950;
    *(uint8_t*)0x7fff001fef9e = t951;
    *(uint8_t*)0x7fff001fef9d = t952;
    *(uint8_t*)0x7fff001fef9c = t953;
    *(uint8_t*)0x7fff001fef9b = t954;
    *(uint8_t*)0x7fff001fef9a = t955;
    *(uint8_t*)0x7fff001fef99 = t956;
    *(uint64_t*)0x7fff001fef98 = v9918;

    // 0x180405f23: call 0x180390039
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0x40;
    *(uint8_t*)0x7fff001fedf1 = 0x5f;
    *(uint64_t*)0x7fff001fedf0 = 0x180405f28;

    // 0x180405f30: call 0x180074be2
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0x40;
    *(uint8_t*)0x7fff001fefb1 = 0x5f;
    *(uint64_t*)0x7fff001fefb0 = 0x180405f35;

    // 0x180074be2: push r14
    *(uint8_t*)0x7fff001fefaf = t957;
    *(uint8_t*)0x7fff001fefae = t958;
    *(uint8_t*)0x7fff001fefad = t959;
    *(uint8_t*)0x7fff001fefac = t960;
    *(uint8_t*)0x7fff001fefab = t961;
    *(uint8_t*)0x7fff001fefaa = t962;
    *(uint8_t*)0x7fff001fefa9 = t963;
    *(uint64_t*)0x7fff001fefa8 = v10099;

    // 0x180074be4: push rsi
    *(uint8_t*)0x7fff001fefa7 = t964;
    *(uint8_t*)0x7fff001fefa6 = t965;
    *(uint8_t*)0x7fff001fefa5 = t966;
    *(uint8_t*)0x7fff001fefa4 = t967;
    *(uint8_t*)0x7fff001fefa3 = t968;
    *(uint8_t*)0x7fff001fefa2 = t969;
    *(uint8_t*)0x7fff001fefa1 = t970;
    *(uint64_t*)0x7fff001fefa0 = v10115;

    // 0x180074be5: push rdi
    *(uint8_t*)0x7fff001fef9f = t971;
    *(uint8_t*)0x7fff001fef9e = t972;
    *(uint8_t*)0x7fff001fef9d = t973;
    *(uint8_t*)0x7fff001fef9c = t974;
    *(uint8_t*)0x7fff001fef9b = t975;
    *(uint8_t*)0x7fff001fef9a = t976;
    *(uint8_t*)0x7fff001fef99 = t977;
    *(uint64_t*)0x7fff001fef98 = v10073;

    // 0x180074be6: push rbp
    *(uint8_t*)0x7fff001fef97 = t978;
    *(uint8_t*)0x7fff001fef96 = t979;
    *(uint8_t*)0x7fff001fef95 = t980;
    *(uint8_t*)0x7fff001fef94 = t981;
    *(uint8_t*)0x7fff001fef93 = t982;
    *(uint8_t*)0x7fff001fef92 = t983;
    *(uint8_t*)0x7fff001fef91 = t984;
    *(uint64_t*)0x7fff001fef90 = v10129;

    // 0x180074be7: push rbx
    *(uint8_t*)0x7fff001fef8f = t985;
    *(uint8_t*)0x7fff001fef8e = t986;
    *(uint8_t*)0x7fff001fef8d = t987;
    *(uint8_t*)0x7fff001fef8c = t988;
    *(uint8_t*)0x7fff001fef8b = t989;
    *(uint8_t*)0x7fff001fef8a = t990;
    *(uint8_t*)0x7fff001fef89 = t991;
    *(uint64_t*)0x7fff001fef88 = v10107;

    // 0x180074bf2: mov r9d, edx
    *(bytes<0>*)<sym> = t992;

    // 0x180074bf8: mov r8d, dword ptr [rsp + 0x80]
    *(bytes<0>*)<sym> = t885;

    // 0x180074c90: mov dword ptr [rsp + 0x28], ecx
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint32_t*)0x7fff001fef80 = 0x0;

    // 0x180074c94: mov dword ptr [rsp + 0x20], ebp
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint32_t*)0x7fff001fef78 = 0x0;

    // 0x180074c9e: call r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x1;
    *(uint8_t*)0x7fff001fef53 = 0x80;
    *(uint8_t*)0x7fff001fef52 = 0x7;
    *(uint8_t*)0x7fff001fef51 = 0x4c;
    *(uint64_t*)0x7fff001fef50 = 0x180074ca1;

    // 0xbd01158ce3b58d0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xbd01158ce3b58d11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xbd01158ce3b58d13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0xbd01158ce3b58d15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0xbd01158ce3b58d17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0xbd01158ce3b58d19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0xbd01158ce3b58d1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0xbd01158ce3b58d1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0xbd01158ce3b58d1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0xbd01158ce3b58d21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0xbd01158ce3b58d23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0xbd01158ce3b58d25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0xbd01158ce3b58d27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0xbd01158ce3b58d29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0xbd01158ce3b58d2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0xbd01158ce3b58d2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0xbd01158ce3b58d2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0xbd01158ce3b58d31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0xbd01158ce3b58d33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0xbd01158ce3b58d35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0xbd01158ce3b58d37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0xbd01158ce3b58d39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0xbd01158ce3b58d3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0xbd01158ce3b58d3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0xbd01158ce3b58d3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0xbd01158ce3b58d41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0xbd01158ce3b58d43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0xbd01158ce3b58d45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0xbd01158ce3b58d47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0xbd01158ce3b58d49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0xbd01158ce3b58d4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0xbd01158ce3b58d4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0xbd01158ce3b58d4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0xbd01158ce3b58d51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0xbd01158ce3b58d53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0xbd01158ce3b58d55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0xbd01158ce3b58d57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0xbd01158ce3b58d59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0xbd01158ce3b58d5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0xbd01158ce3b58d5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0xbd01158ce3b58d5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;
```
