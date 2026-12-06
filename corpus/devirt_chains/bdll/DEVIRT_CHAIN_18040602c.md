# Devirtualized pseudocode — chain bdll_18040602c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040602c` |
| seed | `0xeb5d74c43089d223` |
| insns_emulated | `1397` |
| expected_insns | `1336` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18039d665` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1215 |
| raw mem_writes | 1674 |
| stmts after lifting | 2889 |
| constant-only writes before fold | 1289 |
| constant-only writes after fold  | 1289 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 916 |
| CSE duplicate RHS avoided | 37 |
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
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3226 ^ v3224)
    t3 = (v3228 * v3224)
    t4 = (v3239 >> 0x3c)
    t5 = (v3248 >> 0x20)
    t6 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
    t7 = (v3266 ^ v3264)
    t8 = (v3268 * v3264)
    t9 = (v3279 >> 0x3c)
   t10 = (v3288 >> 0x20)
   t11 = (v3290 >> (zext<64>(extract<7:0>(v3281)) & 0x3f))
   t12 = (v3257 ^ v3235)
   t13 = (v3304 * v3224)
   t14 = (v3297 ^ v3275)
   t15 = (v3315 * v3264)
   t16 = (v3322 ^ v3311)
   t17 = (v3333 + v3326)
   t18 = (v3345 ^ v3343)
   t19 = (v3347 * v3343)
   t20 = (v3358 >> 0x3c)
   t21 = (v3367 >> 0x20)
   t22 = (v3369 >> (zext<64>(extract<7:0>(v3360)) & 0x3f))
   t23 = (v3376 ^ v3354)
   t24 = (v3383 * v3343)
   t25 = (v3390 ^ v3311)
   t26 = (v3401 ^ v3394)
   t27 = (v3412 ^ v3410)
   t28 = (v3414 * v3410)
   t29 = (v3425 >> 0x3c)
   t30 = (v3434 >> 0x20)
   t31 = (v3436 >> (zext<64>(extract<7:0>(v3427)) & 0x3f))
   t32 = (v3443 ^ v3421)
   t33 = (v3450 * v3410)
   t34 = (v3457 ^ v3311)
   t35 = (v3468 ^ v3461)
   t36 = (v3470 | v3403)
   t37 = concat(0x0, ((v3489 == 1) ? 0x1 : 0x0))
   t38 = (v2980 ^ v3493)
   t39 = (v3495 * v3493)
   t40 = (v3506 >> 0x3c)
   t41 = (v3515 >> 0x20)
   t42 = (v3517 >> (zext<64>(extract<7:0>(v3508)) & 0x3f))
   t43 = (v3524 ^ v3502)
   t44 = (v3544 * v3493)
   t45 = (v3551 ^ v3311)
   t46 = concat(0x0, ((v3577 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3581)
   t48 = (v3582 * v3335)
   t49 = (v3834 - v3589)
   t50 = (v3844 + v3589)
   t51 = (v4040 - v4032)
   t52 = (v4050 + v4042)
   t53 = (v4074 ^ v4072)
   t54 = (v4076 * v4072)
   t55 = (v4087 >> 0x3c)
   t56 = (v4096 >> 0x20)
   t57 = (v4098 >> (zext<64>(extract<7:0>(v4089)) & 0x3f))
   t58 = (v4114 ^ v4112)
   t59 = (v4116 * v4112)
   t60 = (v4127 >> 0x3c)
   t61 = (v4136 >> 0x20)
   t62 = (v4138 >> (zext<64>(extract<7:0>(v4129)) & 0x3f))
   t63 = (v4105 ^ v4083)
   t64 = (v4152 * v4072)
   t65 = (v4145 ^ v4123)
   t66 = (v4163 * v4112)
   t67 = (v4170 ^ v4159)
   t68 = (v4181 ^ v4174)
   t69 = (v4192 ^ v4190)
   t70 = (v4194 * v4190)
   t71 = (v4205 >> 0x3c)
   t72 = (v4214 >> 0x20)
   t73 = (v4216 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t74 = (v4223 ^ v4201)
   t75 = (v4230 * v4190)
   t76 = (v4237 ^ v4159)
   t77 = (v4248 ^ v4241)
   t78 = concat(extract<63:8>(v4241), 0x0)
   t79 = (v4268 - v4064)
   t80 = (v4250 | v4183)
   t81 = concat(0x447a05, ((v4300 == 1) ? 0x1 : 0x0))
   t82 = (v4306 ^ v4304)
   t83 = (v4308 * v4304)
   t84 = (v4319 >> 0x3c)
   t85 = (v4328 >> 0x20)
   t86 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t87 = (v4337 ^ v4315)
   t88 = (v4368 * v4304)
   t89 = (v4375 ^ v4159)
   t90 = concat(0x0, ((v4401 == 1) ? 0x1 : 0x0))
   t91 = (v4429 ^ v4427)
   t92 = (v4431 * v4427)
   t93 = (v4442 >> 0x3c)
   t94 = (v4451 >> 0x20)
   t95 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
   t96 = (v4460 ^ v4438)
   t97 = (v4467 * v4427)
   t98 = (v4474 ^ v4159)
   t99 = (v4496 - v4064)
  t100 = (v4514 + v4506)
  t101 = (v4528 ^ v4524)
  t102 = (v4530 * v4524)
  t103 = (v4541 >> 0x3c)
  t104 = (v4550 >> 0x20)
  t105 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
  t106 = (v4568 ^ v4566)
  t107 = (v4570 * v4566)
  t108 = (v4581 >> 0x3c)
  t109 = (v4601 >> 0x20)
  t110 = (v4603 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
  t111 = (v4559 ^ v4537)
  t112 = (v4617 * v4524)
  t113 = (v4610 ^ v4577)
  t114 = (v4628 * v4566)
  t115 = (v4635 ^ v4624)
  t116 = (v4646 ^ v4639)
  t117 = (v4657 ^ v4655)
  t118 = (v4659 * v4655)
  t119 = (v4670 >> 0x3c)
  t120 = (v4679 >> 0x20)
  t121 = (v4681 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
  t122 = (v4688 ^ v4666)
  t123 = (v4695 * v4655)
  t124 = (v4702 ^ v4624)
  t125 = (v4713 ^ v4706)
  t126 = (v4749 - v4741)
  t127 = (v4715 | v4648)
  t128 = concat(extract<63:8>(v4639), ((v4781 == 1) ? 0x1 : 0x0))
  t129 = (v4787 ^ v4785)
  t130 = (v4789 * v4785)
  t131 = (v4800 >> 0x3c)
  t132 = (v4809 >> 0x20)
  t133 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
  t134 = (v4818 ^ v4796)
  t135 = (v4825 * v4785)
  t136 = concat(extract<63:8>(v4639), 0x0)
  t137 = (v4832 ^ v4624)
  t138 = concat(0x0, ((v4865 == 1) ? 0x1 : 0x0))
  t139 = (v4526 ^ v4869)
  t140 = (v4871 * v4869)
  t141 = (v4882 >> 0x3c)
  t142 = (v4891 >> 0x20)
  t143 = (v4893 >> (zext<64>(extract<7:0>(v4884)) & 0x3f))
  t144 = (v4900 ^ v4878)
  t145 = (v4916 * v4869)
  t146 = (v4923 ^ v4624)
  t147 = (v4934 - v4064)
  t148 = (v4968 + v4960)
  t149 = (v4741 + v2792)
  t150 = (v4986 + v4998)
  t151 = (v5038 - v5031)
  t152 = (v5048 + v5040)
  t153 = (v5151 + v5143)
  t154 = (v5176 + v5200)
  t155 = zext<?>(v5238)
  t156 = (v5241 - v5239)
  t157 = (v5251 + v5239)
  t158 = zext<?>(v5311)
  t159 = (v5236 - v5312)
  t160 = (v5322 + v5312)
  t161 = -(v5312)
  t162 = (v5355 + v5312)
  t163 = (v5453 + v5451)
  t164 = (v5455 - v5069)
  t165 = (v5473 + v5471)
  t166 = (v5744 + v5008)
  t167 = zext<?>(v5858)
  t168 = zext<?>(v5979)
  t169 = zext<?>(v6010)
  t170 = zext<?>(v6101)
  t171 = zext<?>(v6192)
  t172 = zext<?>(v6223)
  t173 = zext<?>(v6254)
  t174 = zext<?>(v6315)
  t175 = zext<?>(v6346)
  t176 = zext<?>(v6467)
  t177 = zext<?>(v6558)
  t178 = (v6611 + v6609)
  t179 = (v6632 + v6609)
  t180 = (v6613 + 0x17fffb669)
  t181 = (v6661 + v6653)
  t182 = (v6740 ^ v6738)
  t183 = (v6759 - v6742)
  t184 = (v6769 + v6761)
  t185 = concat(0x1803b27, (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, ((v6820 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6839)
  t188 = concat(extract<63:8>(v6840), (((v6820 == 1) ? 0x1 : 0x0) | (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0)))
  t189 = zext<?>(v6850)
  t190 = (v6771 * v6851)
  t191 = (v6742 + v6736)
  t192 = (v6857 + v6853)
  t193 = zext<?>(v6930)
  t194 = (v6944 ^ v6738)
  t195 = (v6953 - v6946)
  t196 = (v6963 + v6955)
  t197 = (v6965 * v6851)
  t198 = (v6946 + v6736)
  t199 = (v6977 + v6973)
  t200 = (v6993 ^ v6738)
  t201 = (v7002 + v6995)
  t202 = (v7025 ^ v6738)
  t203 = (v7034 - v7027)
  t204 = (v7044 + v7036)
  t205 = (v7046 * v6851)
  t206 = (v7027 + v6736)
  t207 = (v7069 + v7054)
  t208 = (v7085 ^ v6738)
  t209 = (v6751 - v7087)
  t210 = (v7102 + v7094)
  t211 = (v7104 * v6851)
  t212 = (v7087 + v6736)
  t213 = (v7116 + v7112)
  t214 = (v7134 ^ v7132)
  t215 = (v7136 * v7132)
  t216 = (v7147 >> 0x3c)
  t217 = (v7156 >> 0x20)
  t218 = (v7158 >> (zext<64>(extract<7:0>(v7149)) & 0x3f))
  t219 = (v7174 ^ v7172)
  t220 = (v7176 * v7172)
  t221 = (v7187 >> 0x3c)
  t222 = (v7196 >> 0x20)
  t223 = (v7198 >> (zext<64>(extract<7:0>(v7189)) & 0x3f))
  t224 = (v7165 ^ v7143)
  t225 = (v7212 * v7132)
  t226 = (v7205 ^ v7183)
  t227 = (v7223 * v7172)
  t228 = (v7230 ^ v7219)
  t229 = (v7241 + v7234)
  t230 = (v7253 ^ v7251)
  t231 = (v7255 * v7251)
  t232 = (v7266 >> 0x3c)
  t233 = (v7275 >> 0x20)
  t234 = (v7277 >> (zext<64>(extract<7:0>(v7268)) & 0x3f))
  t235 = (v7284 ^ v7262)
  t236 = (v7291 * v7251)
  t237 = (v7298 ^ v7219)
  t238 = (v7309 ^ v7302)
  t239 = (v7320 ^ v7318)
  t240 = (v7322 * v7318)
  t241 = (v7333 >> 0x3c)
  t242 = (v7342 >> 0x20)
  t243 = (v7344 >> (zext<64>(extract<7:0>(v7335)) & 0x3f))
  t244 = (v7351 ^ v7329)
  t245 = (v7358 * v7318)
  t246 = (v7365 ^ v7219)
  t247 = (v7376 ^ v7369)
  t248 = (v7378 | v7311)
  t249 = concat(0x0, ((v7397 == 1) ? 0x1 : 0x0))
  t250 = (v6886 ^ v7401)
  t251 = (v7403 * v7401)
  t252 = (v7414 >> 0x3c)
  t253 = (v7423 >> 0x20)
  t254 = (v7425 >> (zext<64>(extract<7:0>(v7416)) & 0x3f))
  t255 = (v7432 ^ v7410)
  t256 = (v7452 * v7401)
  t257 = (v7459 ^ v7219)
  t258 = concat(0x0, ((v7485 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v7489)
  t260 = (v7490 * v7243)
  t261 = concat(0x0, (((~(v7512) & ~(v7516)) == 1) ? 0x1 : 0x0))
  t262 = (v7524 ^ v7520)
  t263 = (v7526 * v7520)
  t264 = (v7537 >> 0x3c)
  t265 = (v7546 >> 0x20)
  t266 = (v7548 >> (zext<64>(extract<7:0>(v7539)) & 0x3f))
  t267 = (v7555 ^ v7533)
  t268 = (v7571 ^ v7569)
  t269 = (v7573 * v7569)
  t270 = (v7584 >> 0x3c)
  t271 = (v7593 >> 0x20)
  t272 = (v7595 >> (zext<64>(extract<7:0>(v7586)) & 0x3f))
  t273 = (v7562 * v7520)
  t274 = (v7602 ^ v7580)
  t275 = (v7613 * v7569)
  t276 = (v7609 ^ v7620)
  t277 = (v7633 ^ v7631)
  t278 = (v7637 * v7631)
  t279 = (v7648 >> 0x3c)
  t280 = (v7657 >> 0x20)
  t281 = (v7659 >> (zext<64>(extract<7:0>(v7650)) & 0x3f))
  t282 = (v7673 ^ v7624)
  t283 = (v7666 ^ v7644)
  t284 = (v7682 * v7631)
  t285 = (v7689 ^ v7620)
  t286 = (v7700 ^ v7693)
  t287 = zext<?>(v7709)
  t288 = zext<?>(v7723)
  t289 = zext<?>(v7732)
  t290 = (v7746 - v7497)
  t291 = (v7748 * v7733)
  t292 = (v7702 | v7675)
  t293 = concat(extract<63:8>(v7724), ((v7765 == 1) ? 0x1 : 0x0))
  t294 = (v7771 ^ v7769)
  t295 = (v7773 * v7769)
  t296 = (v7784 >> 0x3c)
  t297 = (v7793 >> 0x20)
  t298 = (v7795 >> (zext<64>(extract<7:0>(v7786)) & 0x3f))
  t299 = (v7802 ^ v7780)
  t300 = (v7809 * v7769)
  t301 = concat(0x0, ((((~(v7512) & ~(v7516)) == 1) ? 0x1 : 0x0) & ((v7765 == 1) ? 0x1 : 0x0)))
  t302 = (v7816 ^ v7620)
  t303 = concat(0x0, ((v7849 == 1) ? 0x1 : 0x0))
  t304 = (v7857 ^ v7855)
  t305 = (v7859 * v7855)
  t306 = (v7870 >> 0x3c)
  t307 = (v7879 >> 0x20)
  t308 = (v7881 >> (zext<64>(extract<7:0>(v7872)) & 0x3f))
  t309 = zext<?>(v7896)
  t310 = zext<?>(v7899)
  t311 = (v7888 ^ v7866)
  t312 = (v7918 * v7855)
  t313 = (v7925 ^ v7620)
  t314 = (v7756 + v7497)
  t315 = (v7955 - v7947)
  t316 = (v7965 + v7957)
  t317 = (v7967 * v7900)
  t318 = (v7975 + v7947)
  t319 = (v7989 ^ v7987)
  t320 = (v7991 * v7987)
  t321 = (v8002 >> 0x3c)
  t322 = (v8011 >> 0x20)
  t323 = (v8013 >> (zext<64>(extract<7:0>(v8004)) & 0x3f))
  t324 = (v8029 ^ v8027)
  t325 = (v8031 * v8027)
  t326 = (v8042 >> 0x3c)
  t327 = (v8051 >> 0x20)
  t328 = (v8053 >> (zext<64>(extract<7:0>(v8044)) & 0x3f))
  t329 = (v8020 ^ v7998)
  t330 = (v8067 * v7987)
  t331 = (v8060 ^ v8038)
  t332 = (v8078 * v8027)
  t333 = (v8085 ^ v8074)
  t334 = (v8096 ^ v8089)
  t335 = (v8107 ^ v8105)
  t336 = (v8109 * v8105)
  t337 = (v8120 >> 0x3c)
  t338 = (v8129 >> 0x20)
  t339 = (v8131 >> (zext<64>(extract<7:0>(v8122)) & 0x3f))
  t340 = (v8138 ^ v8116)
  t341 = (v8145 * v8105)
  t342 = (v8152 ^ v8074)
  t343 = (v8163 ^ v8156)
  t344 = zext<?>(v8172)
  t345 = concat(extract<63:8>(v8156), (((~(v6799) & ~(v6803)) == 1) ? 0x1 : 0x0))
  t346 = concat(extract<63:8>(v8173), (extract<7:0>(v6738) & (((~(v6799) & ~(v6803)) == 1) ? 0x1 : 0x0)))
  t347 = (v8184 - v7979)
  t348 = zext<?>(v8195)
  t349 = (v8186 * v8196)
  t350 = (v8165 | v8098)
  t351 = concat(extract<63:8>(v8173), ((v8218 == 1) ? 0x1 : 0x0))
  t352 = (v8224 ^ v8222)
  t353 = (v8226 * v8222)
  t354 = (v8237 >> 0x3c)
  t355 = (v8246 >> 0x20)
  t356 = (v8248 >> (zext<64>(extract<7:0>(v8239)) & 0x3f))
  t357 = (v8255 ^ v8233)
  t358 = (v8286 * v8222)
  t359 = concat(extract<63:8>(v8173), (((v8218 == 1) ? 0x1 : 0x0) & (((~(v6799) & ~(v6803)) == 1) ? 0x1 : 0x0)))
  t360 = (v8293 ^ v8074)
  t361 = concat(0x0, ((v8319 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v8326)
  t363 = zext<?>(v8329)
  t364 = (v8350 ^ v8348)
  t365 = (v8352 * v8348)
  t366 = (v8363 >> 0x3c)
  t367 = (v8372 >> 0x20)
  t368 = (v8374 >> (zext<64>(extract<7:0>(v8365)) & 0x3f))
  t369 = (v8381 ^ v8359)
  t370 = (v8388 * v8348)
  t371 = (v8395 ^ v8074)
  t372 = (v8417 - v7979)
  t373 = (v8419 - v8209)
  t374 = (v8435 + v8427)
  t375 = (v8449 ^ v8445)
  t376 = (v8451 * v8445)
  t377 = (v8462 >> 0x3c)
  t378 = (v8471 >> 0x20)
  t379 = (v8473 >> (zext<64>(extract<7:0>(v8464)) & 0x3f))
  t380 = (v8489 ^ v8487)
  t381 = (v8491 * v8487)
  t382 = (v8502 >> 0x3c)
  t383 = (v8522 >> 0x20)
  t384 = (v8524 >> (zext<64>(extract<7:0>(v8504)) & 0x3f))
  t385 = (v8480 ^ v8458)
  t386 = (v8538 * v8445)
  t387 = (v8531 ^ v8498)
  t388 = (v8549 * v8487)
  t389 = (v8556 ^ v8545)
  t390 = (v8567 ^ v8560)
  t391 = (v8578 ^ v8576)
  t392 = (v8580 * v8576)
  t393 = (v8591 >> 0x3c)
  t394 = (v8600 >> 0x20)
  t395 = (v8602 >> (zext<64>(extract<7:0>(v8593)) & 0x3f))
  t396 = (v8609 ^ v8587)
  t397 = (v8616 * v8576)
  t398 = (v8623 ^ v8545)
  t399 = (v8634 ^ v8627)
  t400 = (v8437 * v8330)
  t401 = zext<?>(v8649)
  t402 = concat(0x3a5bb518a3a454, (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0))
  t403 = concat(extract<63:8>(v8650), (extract<7:0>(v8647) & (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0)))
  t404 = (v8209 + v8643)
  t405 = (v8661 + v7979)
  t406 = (v8671 - v8663)
  t407 = zext<?>(v8682)
  t408 = (v8673 * v8683)
  t409 = (v8636 | v8569)
  t410 = concat(extract<63:8>(v8560), ((v8705 == 1) ? 0x1 : 0x0))
  t411 = (v8711 ^ v8709)
  t412 = (v8713 * v8709)
  t413 = (v8724 >> 0x3c)
  t414 = (v8733 >> 0x20)
  t415 = (v8735 >> (zext<64>(extract<7:0>(v8726)) & 0x3f))
  t416 = (v8742 ^ v8720)
  t417 = (v8749 * v8709)
  t418 = concat(extract<63:8>(v8560), (((v8705 == 1) ? 0x1 : 0x0) & (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0)))
  t419 = (v8756 ^ v8545)
  t420 = concat(0x0, ((v8789 == 1) ? 0x1 : 0x0))
  t421 = (v8447 ^ v8793)
  t422 = (v8795 * v8793)
  t423 = (v8806 >> 0x3c)
  t424 = (v8815 >> 0x20)
  t425 = (v8817 >> (zext<64>(extract<7:0>(v8808)) & 0x3f))
  t426 = zext<?>(v8832)
  t427 = zext<?>(v8835)
  t428 = (v8824 ^ v8802)
  t429 = (v8843 * v8793)
  t430 = (v8850 ^ v8545)
  t431 = (v8861 - v7979)
  t432 = (v8863 - v8209)
  t433 = (v8871 - v8643)
  t434 = (v8879 - v8696)
  t435 = (v8895 + v8887)
  t436 = (v8663 + v6695)
  t437 = (v8905 + v8696)
  t438 = (v8897 * v8836)
  t439 = (v8913 + v8925)
  t440 = (v8927 + v8921)
  t441 = (v8956 ^ v8647)
  t442 = (v8965 - v8958)
  t443 = (v8975 + v8967)
  t444 = (v8985 ^ v8647)
  t445 = (v8994 ^ v8647)
  t446 = (v9005 ^ v8647)
  t447 = concat(extract<63:8>(v9003), ~(extract<7:0>(v9003)))
  t448 = zext<?>(v9017)
  t449 = zext<?>(v9020)
  t450 = (v9021 | v6826)
  t451 = (v9035 + v7929)
  t452 = (v9037 * v7900)
  t453 = (v9049 - v9045)
  t454 = (v9051 * v9059)
  t455 = (v8854 - v9045)
  t456 = (v9065 - v9061)
  t457 = (v9081 + v9073)
  t458 = (v9083 * v8836)
  t459 = (v9095 | v9059)
  t460 = (v9104 + v8958)
  t461 = (v9028 | v9114)
  t462 = (v9116 | v9097)
  t463 = (v8977 * v9123)
  t464 = (v9106 + v9130)
  t465 = zext<?>(v9168)
  t466 = (v9171 - v9169)
  t467 = (v9173 * v9123)
  t468 = (v9181 + v9169)
  t469 = (v9206 - v9208)
  t470 = (v9210 * v9123)
  t471 = (v9218 + v9208)
  t472 = zext<?>(v9241)
  t473 = (v9166 - v9242)
  t474 = (v9244 * v9123)
  t475 = (v9252 + v9242)
  t476 = (v9275 - v9242)
  t477 = (v9277 * v9123)
  t478 = (v9285 + v9242)
  t479 = (v9312 - v8987)
  t480 = (v9330 + v9328)
  t481 = (v9332 * v9123)
  t482 = (v8987 + v9308)
  t483 = (v9352 + v9344)
  t484 = (v9354 + v9340)
  t485 = (v9383 + v9381)
  t486 = (v9385 - v8996)
  t487 = (v9403 + v9401)
  t488 = (v9405 * v9114)
  t489 = (v9007 - v8996)
  t490 = (v9417 - v9413)
  t491 = (v9433 + v9425)
  t492 = (v9413 + v8996)
  t493 = (v9451 + v9443)
  t494 = (v9435 * v9097)
  t495 = (v9453 + v9461)
  t496 = (v9486 + v9484)
  t497 = (v9488 + v9045)
  t498 = (v9496 + v9061)
  t499 = (v9514 + v9512)
  t500 = (v9516 + v9091)
  t501 = (v9543 | v7733)
  t502 = (v9552 * v9545)
  t503 = (v9560 * v9545)
  t504 = (v9572 + v9568)
  t505 = (v9574 * v8196)
  t506 = (v9568 - v9582)
  t507 = (v9594 + v9586)
  t508 = (v9596 + 0xd3f8)
  t509 = (v9604 * v9114)
  t510 = (v9586 - v9612)
  t511 = (v9626 + v9624)
  t512 = (v9628 * v9097)
  t513 = (v9554 + v9484)
  t514 = (v9640 + v9582)
  t515 = (v9648 + v9612)
  t516 = (v9656 + v9636)
  t517 = (v9672 + v9664)
  t518 = (v9674 + v8935)
  t519 = extract<63:56>(v2059)
  t520 = extract<55:48>(v2059)
  t521 = extract<47:40>(v2059)
  t522 = extract<39:32>(v2059)
  t523 = extract<31:24>(v2059)
  t524 = extract<23:16>(v2059)
  t525 = extract<15:8>(v2059)
  t526 = extract<63:56>(v2050)
  t527 = extract<55:48>(v2050)
  t528 = extract<47:40>(v2050)
  t529 = extract<39:32>(v2050)
  t530 = extract<31:24>(v2050)
  t531 = extract<23:16>(v2050)
  t532 = extract<15:8>(v2050)
  t533 = extract<63:56>(v2056)
  t534 = extract<55:48>(v2056)
  t535 = extract<47:40>(v2056)
  t536 = extract<39:32>(v2056)
  t537 = extract<31:24>(v2056)
  t538 = extract<23:16>(v2056)
  t539 = extract<15:8>(v2056)
  t540 = extract<63:56>(v2048)
  t541 = extract<55:48>(v2048)
  t542 = extract<47:40>(v2048)
  t543 = extract<39:32>(v2048)
  t544 = extract<31:24>(v2048)
  t545 = extract<23:16>(v2048)
  t546 = extract<15:8>(v2048)
  t547 = extract<63:56>(v2049)
  t548 = extract<55:48>(v2049)
  t549 = extract<47:40>(v2049)
  t550 = extract<39:32>(v2049)
  t551 = extract<31:24>(v2049)
  t552 = extract<23:16>(v2049)
  t553 = extract<15:8>(v2049)
  t554 = extract<63:56>(v2055)
  t555 = extract<55:48>(v2055)
  t556 = extract<47:40>(v2055)
  t557 = extract<39:32>(v2055)
  t558 = extract<31:24>(v2055)
  t559 = extract<23:16>(v2055)
  t560 = extract<15:8>(v2055)
  t561 = extract<63:56>(v2054)
  t562 = extract<55:48>(v2054)
  t563 = extract<47:40>(v2054)
  t564 = extract<39:32>(v2054)
  t565 = extract<31:24>(v2054)
  t566 = extract<23:16>(v2054)
  t567 = extract<15:8>(v2054)
  t568 = extract<63:56>(v2051)
  t569 = extract<55:48>(v2051)
  t570 = extract<47:40>(v2051)
  t571 = extract<39:32>(v2051)
  t572 = extract<31:24>(v2051)
  t573 = extract<23:16>(v2051)
  t574 = extract<15:8>(v2051)
  t575 = extract<63:56>(v2247)
  t576 = extract<55:48>(v2247)
  t577 = extract<47:40>(v2247)
  t578 = extract<39:32>(v2247)
  t579 = extract<31:24>(v2247)
  t580 = extract<23:16>(v2247)
  t581 = extract<15:8>(v2247)
  t582 = extract<63:56>(v2058)
  t583 = extract<55:48>(v2058)
  t584 = extract<47:40>(v2058)
  t585 = extract<39:32>(v2058)
  t586 = extract<31:24>(v2058)
  t587 = extract<23:16>(v2058)
  t588 = extract<15:8>(v2058)
  t589 = extract<63:56>(v2053)
  t590 = extract<55:48>(v2053)
  t591 = extract<47:40>(v2053)
  t592 = extract<39:32>(v2053)
  t593 = extract<31:24>(v2053)
  t594 = extract<23:16>(v2053)
  t595 = extract<15:8>(v2053)
  t596 = extract<63:56>(v2057)
  t597 = extract<55:48>(v2057)
  t598 = extract<47:40>(v2057)
  t599 = extract<39:32>(v2057)
  t600 = extract<31:24>(v2057)
  t601 = extract<23:16>(v2057)
  t602 = extract<15:8>(v2057)
  t603 = extract<63:56>(v2805)
  t604 = extract<55:48>(v2805)
  t605 = extract<47:40>(v2805)
  t606 = extract<39:32>(v2805)
  t607 = extract<31:24>(v2805)
  t608 = extract<23:16>(v2805)
  t609 = extract<15:8>(v2805)
  t610 = extract<63:56>(v2967)
  t611 = extract<55:48>(v2967)
  t612 = extract<47:40>(v2967)
  t613 = extract<39:32>(v2967)
  t614 = extract<31:24>(v2967)
  t615 = extract<23:16>(v2967)
  t616 = extract<15:8>(v2967)
  t617 = extract<63:56>(v2982)
  t618 = extract<55:48>(v2982)
  t619 = extract<47:40>(v2982)
  t620 = extract<39:32>(v2982)
  t621 = extract<31:24>(v2982)
  t622 = extract<23:16>(v2982)
  t623 = extract<15:8>(v2982)
  t624 = (v3555 - v3562)
  t625 = (extract<31:0>(v3579) & extract<31:0>(v3491))
  t626 = extract<63:56>(v2831)
  t627 = extract<55:48>(v2831)
  t628 = extract<47:40>(v2831)
  t629 = extract<39:32>(v2831)
  t630 = extract<31:24>(v2831)
  t631 = extract<23:16>(v2831)
  t632 = extract<15:8>(v2831)
  t633 = (v4386 - v4393)
  t634 = extract<63:56>(v4478)
  t635 = extract<55:48>(v4478)
  t636 = extract<47:40>(v4478)
  t637 = extract<39:32>(v4478)
  t638 = extract<31:24>(v4478)
  t639 = extract<23:16>(v4478)
  t640 = extract<15:8>(v4478)
  t641 = (v4843 - v4850)
  t642 = extract<63:56>(v5008)
  t643 = extract<55:48>(v5008)
  t644 = extract<47:40>(v5008)
  t645 = extract<39:32>(v5008)
  t646 = extract<31:24>(v5008)
  t647 = extract<23:16>(v5008)
  t648 = extract<15:8>(v5008)
  t649 = extract<63:56>(v5016)
  t650 = extract<55:48>(v5016)
  t651 = extract<47:40>(v5016)
  t652 = extract<39:32>(v5016)
  t653 = extract<31:24>(v5016)
  t654 = extract<23:16>(v5016)
  t655 = extract<15:8>(v5016)
  t656 = extract<63:56>(v5204)
  t657 = extract<55:48>(v5204)
  t658 = extract<47:40>(v5204)
  t659 = extract<39:32>(v5204)
  t660 = extract<31:24>(v5204)
  t661 = extract<23:16>(v5204)
  t662 = extract<15:8>(v5204)
  t663 = extract<31:0>(v5236)
  t664 = extract<63:56>(v5255)
  t665 = extract<55:48>(v5255)
  t666 = extract<47:40>(v5255)
  t667 = extract<39:32>(v5255)
  t668 = extract<31:24>(v5255)
  t669 = extract<23:16>(v5255)
  t670 = extract<15:8>(v5255)
  t671 = extract<63:56>(v5292)
  t672 = extract<55:48>(v5292)
  t673 = extract<47:40>(v5292)
  t674 = extract<39:32>(v5292)
  t675 = extract<31:24>(v5292)
  t676 = extract<23:16>(v5292)
  t677 = extract<15:8>(v5292)
  t678 = extract<31:0>(v5274)
  t679 = extract<63:56>(v5326)
  t680 = extract<55:48>(v5326)
  t681 = extract<47:40>(v5326)
  t682 = extract<39:32>(v5326)
  t683 = extract<31:24>(v5326)
  t684 = extract<23:16>(v5326)
  t685 = extract<15:8>(v5326)
  t686 = extract<63:56>(v5359)
  t687 = extract<55:48>(v5359)
  t688 = extract<47:40>(v5359)
  t689 = extract<39:32>(v5359)
  t690 = extract<31:24>(v5359)
  t691 = extract<23:16>(v5359)
  t692 = extract<15:8>(v5359)
  t693 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5368, v5369, v5370, v5371, v5372, v5373, v5374, v5375)
  t694 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t695 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t696 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t697 = concat(v5335, v5336, v5337, v5338, v5339, v5340, v5341, v5342, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t698 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t699 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t700 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5301, v5302, v5303, v5304, v5305, v5306, v5307, v5308)
  t701 = concat(v5264, v5265, v5266, v5267, v5268, v5269, v5270, v5271, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t702 = concat(v5226, v5227, v5228, v5229, v5230, v5231, v5232, v5233, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t703 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5215, v5216, v5217, v5218, v5219, v5220, v5221, v5222)
  t704 = extract<63:56>(v6613)
  t705 = extract<55:48>(v6613)
  t706 = extract<47:40>(v6613)
  t707 = extract<39:32>(v6613)
  t708 = extract<31:24>(v6613)
  t709 = extract<23:16>(v6613)
  t710 = extract<15:8>(v6613)
  t711 = extract<63:56>(v6634)
  t712 = extract<55:48>(v6634)
  t713 = extract<47:40>(v6634)
  t714 = extract<39:32>(v6634)
  t715 = extract<31:24>(v6634)
  t716 = extract<23:16>(v6634)
  t717 = extract<15:8>(v6634)
  t718 = extract<63:56>(v5768)
  t719 = extract<55:48>(v5768)
  t720 = extract<47:40>(v5768)
  t721 = extract<39:32>(v5768)
  t722 = extract<31:24>(v5768)
  t723 = extract<23:16>(v5768)
  t724 = extract<15:8>(v5768)
  t725 = extract<63:56>(v6695)
  t726 = extract<55:48>(v6695)
  t727 = extract<47:40>(v6695)
  t728 = extract<39:32>(v6695)
  t729 = extract<31:24>(v6695)
  t730 = extract<23:16>(v6695)
  t731 = extract<15:8>(v6695)
  t732 = extract<63:56>(v6708)
  t733 = extract<55:48>(v6708)
  t734 = extract<47:40>(v6708)
  t735 = extract<39:32>(v6708)
  t736 = extract<31:24>(v6708)
  t737 = extract<23:16>(v6708)
  t738 = extract<15:8>(v6708)
  t739 = (v6738 - v6779)
  t740 = (v6738 - v6795)
  t741 = (v6738 - v6809)
  t742 = extract<31:0>(v6826)
  t743 = (((v6820 == 1) ? 0x1 : 0x0) | (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0))
  t744 = zext<?>(v6849)
  t745 = extract<63:56>(v6873)
  t746 = extract<55:48>(v6873)
  t747 = extract<47:40>(v6873)
  t748 = extract<39:32>(v6873)
  t749 = extract<31:24>(v6873)
  t750 = extract<23:16>(v6873)
  t751 = extract<15:8>(v6873)
  t752 = extract<63:56>(v6888)
  t753 = extract<55:48>(v6888)
  t754 = extract<47:40>(v6888)
  t755 = extract<39:32>(v6888)
  t756 = extract<31:24>(v6888)
  t757 = extract<23:16>(v6888)
  t758 = extract<15:8>(v6888)
  t759 = extract<63:56>(v6901)
  t760 = extract<55:48>(v6901)
  t761 = extract<47:40>(v6901)
  t762 = extract<39:32>(v6901)
  t763 = extract<31:24>(v6901)
  t764 = extract<23:16>(v6901)
  t765 = extract<15:8>(v6901)
  t766 = extract<15:0>(v2805)
  t767 = zext<?>(v6929)
  t768 = extract<63:56>(v6931)
  t769 = extract<55:48>(v6931)
  t770 = extract<47:40>(v6931)
  t771 = extract<39:32>(v6931)
  t772 = extract<31:24>(v6930)
  t773 = extract<23:16>(v6930)
  t774 = extract<63:56>(v7004)
  t775 = extract<55:48>(v7004)
  t776 = extract<47:40>(v7004)
  t777 = extract<39:32>(v7004)
  t778 = extract<31:24>(v7004)
  t779 = extract<23:16>(v7004)
  t780 = extract<15:8>(v7004)
  t781 = (v7463 - v7470)
  t782 = (extract<31:0>(v7487) & extract<31:0>(v7399))
  t783 = (v6738 - v7501)
  t784 = extract<31:0>(v6738)
  t785 = extract<63:56>(v6738)
  t786 = extract<55:48>(v6738)
  t787 = extract<47:40>(v6738)
  t788 = extract<39:32>(v6738)
  t789 = extract<31:24>(v6738)
  t790 = extract<23:16>(v6738)
  t791 = extract<15:8>(v6738)
  t792 = (v7709 & extract<31:0>(v7518))
  t793 = extract<7:0>(v7723)
  t794 = zext<?>(v7731)
  t795 = extract<63:56>(v7733)
  t796 = extract<55:48>(v7733)
  t797 = extract<47:40>(v7733)
  t798 = extract<39:32>(v7733)
  t799 = extract<31:24>(v7732)
  t800 = extract<23:16>(v7732)
  t801 = extract<15:8>(v7732)
  t802 = (v7827 - v7834)
  t803 = ((((~(v7512) & ~(v7516)) == 1) ? 0x1 : 0x0) & ((v7765 == 1) ? 0x1 : 0x0))
  t804 = zext<?>(v7895)
  t805 = (extract<31:0>(v7853) & v7896)
  t806 = extract<63:56>(v7900)
  t807 = extract<55:48>(v7900)
  t808 = extract<47:40>(v7900)
  t809 = extract<39:32>(v7900)
  t810 = extract<31:24>(v7899)
  t811 = extract<23:16>(v7899)
  t812 = extract<15:8>(v7899)
  t813 = extract<63:56>(v7929)
  t814 = extract<55:48>(v7929)
  t815 = extract<47:40>(v7929)
  t816 = extract<39:32>(v7929)
  t817 = extract<31:24>(v7929)
  t818 = extract<23:16>(v7929)
  t819 = extract<15:8>(v7929)
  t820 = (extract<7:0>(v6738) & (((~(v6799) & ~(v6803)) == 1) ? 0x1 : 0x0))
  t821 = zext<?>(v8194)
  t822 = extract<63:56>(v8196)
  t823 = extract<55:48>(v8196)
  t824 = extract<47:40>(v8196)
  t825 = extract<39:32>(v8196)
  t826 = extract<31:24>(v8195)
  t827 = extract<23:16>(v8195)
  t828 = extract<15:8>(v8195)
  t829 = extract<63:56>(v6734)
  t830 = extract<55:48>(v6734)
  t831 = extract<47:40>(v6734)
  t832 = extract<39:32>(v6734)
  t833 = extract<31:24>(v6734)
  t834 = extract<23:16>(v6734)
  t835 = extract<15:8>(v6734)
  t836 = (v8304 - v8311)
  t837 = (((v8218 == 1) ? 0x1 : 0x0) & (((~(v6799) & ~(v6803)) == 1) ? 0x1 : 0x0))
  t838 = zext<?>(v8325)
  t839 = (extract<31:0>(v8323) & v8326)
  t840 = extract<63:56>(v8330)
  t841 = extract<55:48>(v8330)
  t842 = extract<47:40>(v8330)
  t843 = extract<39:32>(v8330)
  t844 = extract<31:24>(v8329)
  t845 = extract<23:16>(v8329)
  t846 = extract<15:8>(v8329)
  t847 = extract<63:56>(v8399)
  t848 = extract<55:48>(v8399)
  t849 = extract<47:40>(v8399)
  t850 = extract<39:32>(v8399)
  t851 = extract<31:24>(v8399)
  t852 = extract<23:16>(v8399)
  t853 = extract<15:8>(v8399)
  t854 = extract<31:0>(v8647)
  t855 = (extract<7:0>(v8647) & (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0))
  t856 = zext<?>(v8681)
  t857 = extract<63:56>(v8683)
  t858 = extract<55:48>(v8683)
  t859 = extract<47:40>(v8683)
  t860 = extract<39:32>(v8683)
  t861 = extract<31:24>(v8682)
  t862 = extract<23:16>(v8682)
  t863 = extract<15:8>(v8682)
  t864 = (v8767 - v8774)
  t865 = (((v8705 == 1) ? 0x1 : 0x0) & (((~(v6783) & ~(v6787)) == 1) ? 0x1 : 0x0))
  t866 = zext<?>(v8831)
  t867 = (extract<31:0>(v8791) & v8832)
  t868 = extract<63:56>(v8935)
  t869 = extract<55:48>(v8935)
  t870 = extract<47:40>(v8935)
  t871 = extract<39:32>(v8935)
  t872 = extract<31:24>(v8935)
  t873 = extract<23:16>(v8935)
  t874 = extract<15:8>(v8935)
  t875 = ~(extract<7:0>(v9003))
  t876 = zext<?>(v9016)
  t877 = (v9017 & 0x1)
  t878 = extract<63:56>(v8943)
  t879 = extract<55:48>(v8943)
  t880 = extract<47:40>(v8943)
  t881 = extract<39:32>(v8943)
  t882 = extract<31:24>(v8943)
  t883 = extract<23:16>(v8943)
  t884 = extract<15:8>(v8943)
  t885 = extract<63:56>(v9134)
  t886 = extract<55:48>(v9134)
  t887 = extract<47:40>(v9134)
  t888 = extract<39:32>(v9134)
  t889 = extract<31:24>(v9134)
  t890 = extract<23:16>(v9134)
  t891 = extract<15:8>(v9134)
  t892 = extract<31:0>(v9166)
  t893 = extract<63:56>(v9185)
  t894 = extract<55:48>(v9185)
  t895 = extract<47:40>(v9185)
  t896 = extract<39:32>(v9185)
  t897 = extract<31:24>(v9185)
  t898 = extract<23:16>(v9185)
  t899 = extract<15:8>(v9185)
  t900 = extract<63:56>(v9222)
  t901 = extract<55:48>(v9222)
  t902 = extract<47:40>(v9222)
  t903 = extract<39:32>(v9222)
  t904 = extract<31:24>(v9222)
  t905 = extract<23:16>(v9222)
  t906 = extract<15:8>(v9222)
  t907 = extract<31:0>(v9204)
  t908 = extract<63:56>(v9256)
  t909 = extract<55:48>(v9256)
  t910 = extract<47:40>(v9256)
  t911 = extract<39:32>(v9256)
  t912 = extract<31:24>(v9256)
  t913 = extract<23:16>(v9256)
  t914 = extract<15:8>(v9256)
  t915 = extract<63:56>(v9289)
  t916 = extract<55:48>(v9289)
  t917 = extract<47:40>(v9289)
  t918 = extract<39:32>(v9289)
  t919 = extract<31:24>(v9289)
  t920 = extract<23:16>(v9289)
  t921 = extract<15:8>(v9289)
  t922 = extract<63:56>(v9362)
  t923 = extract<55:48>(v9362)
  t924 = extract<47:40>(v9362)
  t925 = extract<39:32>(v9362)
  t926 = extract<31:24>(v9362)
  t927 = extract<23:16>(v9362)
  t928 = extract<15:8>(v9362)
  t929 = extract<63:56>(v9465)
  t930 = extract<55:48>(v9465)
  t931 = extract<47:40>(v9465)
  t932 = extract<39:32>(v9465)
  t933 = extract<31:24>(v9465)
  t934 = extract<23:16>(v9465)
  t935 = extract<15:8>(v9465)
  t936 = extract<63:56>(v9524)
  t937 = extract<55:48>(v9524)
  t938 = extract<47:40>(v9524)
  t939 = extract<39:32>(v9524)
  t940 = extract<31:24>(v9524)
  t941 = extract<23:16>(v9524)
  t942 = extract<15:8>(v9524)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18132c695: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807e77cc: mov rbp, rsp
    rbp = v2770;

    // 0x1807e77d6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807e77de: mov r14, qword ptr [r12 + 0x38]
    r14 = v2050;

    // 0x1807e77e7: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1807e77f3: mov r13, qword ptr [r12 + 0x78]
    r13 = v2048;

    // 0x1807e77f8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1807e7800: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1807e781f: mov rdx, rcx
    rdx = v2848;

    // 0x1807e783f: seta bl
    rbx = t1;

    // 0x1807e7877: imul rsi, rdi
    rsi = v2868;

    // 0x1807e7881: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1807e7890: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1807e7898: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1807e78a4: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1807e78e1: mov rsi, rcx
    rsi = v2848;

    // 0x1807e78f4: imul r8, rdi
    r8 = v3057;

    // 0x1807e7933: mov rax, rcx
    rax = v2848;

    // 0x1807e7946: imul r8, rdi
    r8 = v3138;

    // 0x1807e7971: imul r8, rdi
    r8 = v3196;

    // 0x1807e7985: mov r9, rdx
    r9 = v2980;

    // 0x1807e7988: xor r9, r8
    r9 = t2;

    // 0x1807e798b: imul r9, r8
    r9 = t3;

    // 0x1807e798f: mov rcx, r9
    rcx = v3235;

    // 0x1807e7992: shr rcx, 0x3c
    rcx = t4;

    // 0x1807e7996: mov rdi, r9
    rdi = v3235;

    // 0x1807e7999: shr rdi, 0x20
    rdi = t5;

    // 0x1807e799d: shr rdi, cl
    rdi = t6;

    // 0x1807e79aa: mov r11, rdx
    r11 = v2980;

    // 0x1807e79ad: xor r11, r10
    r11 = t7;

    // 0x1807e79b0: imul r11, r10
    r11 = t8;

    // 0x1807e79b4: mov rcx, r11
    rcx = v3275;

    // 0x1807e79b7: shr rcx, 0x3c
    rcx = t9;

    // 0x1807e79bb: mov rbx, r11
    rbx = v3275;

    // 0x1807e79be: shr rbx, 0x20
    rbx = t10;

    // 0x1807e79c2: shr rbx, cl
    rbx = t11;

    // 0x1807e79c5: xor rdi, r9
    rdi = t12;

    // 0x1807e79c8: imul rdi, r8
    rdi = t13;

    // 0x1807e79cc: xor rbx, r11
    rbx = t14;

    // 0x1807e79cf: imul rbx, r10
    rbx = t15;

    // 0x1807e79d3: xor rbx, rdi
    rbx = t16;

    // 0x1807e79e0: add r8, rbx
    r8 = t17;

    // 0x1807e79ed: mov r10, rdx
    r10 = v2980;

    // 0x1807e79f0: xor r10, r9
    r10 = t18;

    // 0x1807e79f3: imul r10, r9
    r10 = t19;

    // 0x1807e79f7: mov rcx, r10
    rcx = v3354;

    // 0x1807e79fa: shr rcx, 0x3c
    rcx = t20;

    // 0x1807e79fe: mov r11, r10
    r11 = v3354;

    // 0x1807e7a01: shr r11, 0x20
    r11 = t21;

    // 0x1807e7a05: shr r11, cl
    r11 = t22;

    // 0x1807e7a08: xor r11, r10
    r11 = t23;

    // 0x1807e7a0b: imul r11, r9
    r11 = t24;

    // 0x1807e7a0f: xor r11, rdi
    r11 = t25;

    // 0x1807e7a1c: xor r9, r11
    r9 = t26;

    // 0x1807e7a29: mov r11, rdx
    r11 = v2980;

    // 0x1807e7a2c: xor r11, r10
    r11 = t27;

    // 0x1807e7a2f: imul r11, r10
    r11 = t28;

    // 0x1807e7a33: mov rcx, r11
    rcx = v3421;

    // 0x1807e7a36: shr rcx, 0x3c
    rcx = t29;

    // 0x1807e7a3a: mov rbx, r11
    rbx = v3421;

    // 0x1807e7a3d: shr rbx, 0x20
    rbx = t30;

    // 0x1807e7a41: shr rbx, cl
    rbx = t31;

    // 0x1807e7a44: xor rbx, r11
    rbx = t32;

    // 0x1807e7a47: imul rbx, r10
    rbx = t33;

    // 0x1807e7a4b: xor rbx, rdi
    rbx = t34;

    // 0x1807e7a58: xor rcx, rbx
    rcx = t35;

    // 0x1807e7a5d: or rcx, r9
    rcx = t36;

    // 0x1807e7a60: sete bl
    rbx = t37;

    // 0x1807e7a6d: xor rdx, r9
    rdx = t38;

    // 0x1807e7a70: imul rdx, r9
    rdx = t39;

    // 0x1807e7a74: mov rcx, rdx
    rcx = v3502;

    // 0x1807e7a77: shr rcx, 0x3c
    rcx = t40;

    // 0x1807e7a7b: mov r10, rdx
    r10 = v3502;

    // 0x1807e7a7e: shr r10, 0x20
    r10 = t41;

    // 0x1807e7a82: shr r10, cl
    r10 = t42;

    // 0x1807e7a93: xor r10, rdx
    r10 = t43;

    // 0x1807e7a96: imul r10, r9
    r10 = t44;

    // 0x1807e7a9a: xor r10, rdi
    r10 = t45;

    // 0x1807e7aac: sete dl
    rdx = t46;

    // 0x1807e7aaf: and edx, ebx
    rdx = t47;

    // 0x1807e7ab1: imul rdx, r8
    rdx = t48;

    // 0x1807e7ad2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2995;

    // 0x1807e7ad6: mov rdi, rbx
    rdi = v3614;

    // 0x1807e7ad9: xor rdi, r9
    rdi = v3612;

    // 0x1807e7ae0: mov rcx, rdi
    rcx = v3625;

    // 0x1807e7ae7: mov r8, rdi
    r8 = v3625;

    // 0x1807e7afe: mov r11, rbx
    r11 = v3614;

    // 0x1807e7b01: xor r11, r10
    r11 = v3661;

    // 0x1807e7b08: mov rcx, r11
    rcx = v3672;

    // 0x1807e7b0f: mov rdi, r11
    rdi = v3672;

    // 0x1807e7b16: shr rdi, cl
    rdi = v3687;

    // 0x1807e7b31: mov r10, rbx
    r10 = v3614;

    // 0x1807e7b34: mov r14, rbx
    r14 = v3614;

    // 0x1807e7b37: xor r10, r9
    r10 = v3723;

    // 0x1807e7b3e: mov rcx, r10
    rcx = v3736;

    // 0x1807e7b45: mov r11, r10
    r11 = v3736;

    // 0x1807e7b8e: sub r8, rdx
    r8 = t49;

    // 0x1807e7b91: imul r8, r10
    r8 = v3836;

    // 0x1807e7ba5: mov r10, r14
    r10 = v3727;

    // 0x1807e7ba8: xor r10, r9
    r10 = v3857;

    // 0x1807e7baf: mov rcx, r10
    rcx = v3868;

    // 0x1807e7bb6: mov r11, r10
    r11 = v3868;

    // 0x1807e7be1: mov r11, r9
    r11 = v3939;

    // 0x1807e7bee: mov r10, r14
    r10 = v3727;

    // 0x1807e7bf1: xor r10, r9
    r10 = v3943;

    // 0x1807e7bf8: mov rcx, r10
    rcx = v3954;

    // 0x1807e7bff: mov rbx, r10
    rbx = v3954;

    // 0x1807e7c22: add r8, rdx
    r8 = t50;

    // 0x1807e7c25: mov rcx, rbx
    rcx = v4014;

    // 0x1807e7c28: sub rcx, r8
    rcx = t51;

    // 0x1807e7c35: add r14, rcx
    r14 = t52;

    // 0x1807e7c3c: add r14, r8
    r14 = v4032;

    // 0x1807e7c49: mov rdi, r13
    rdi = v2831;

    // 0x1807e7c4c: xor rdi, rsi
    rdi = t53;

    // 0x1807e7c4f: imul rdi, rsi
    rdi = t54;

    // 0x1807e7c53: mov rcx, rdi
    rcx = v4083;

    // 0x1807e7c56: shr rcx, 0x3c
    rcx = t55;

    // 0x1807e7c5a: mov rdx, rdi
    rdx = v4083;

    // 0x1807e7c5d: shr rdx, 0x20
    rdx = t56;

    // 0x1807e7c61: shr rdx, cl
    rdx = t57;

    // 0x1807e7c6e: mov r9, r13
    r9 = v2831;

    // 0x1807e7c71: xor r9, r8
    r9 = t58;

    // 0x1807e7c74: imul r9, r8
    r9 = t59;

    // 0x1807e7c78: mov rcx, r9
    rcx = v4123;

    // 0x1807e7c7b: shr rcx, 0x3c
    rcx = t60;

    // 0x1807e7c7f: mov r11, r9
    r11 = v4123;

    // 0x1807e7c82: shr r11, 0x20
    r11 = t61;

    // 0x1807e7c86: shr r11, cl
    r11 = t62;

    // 0x1807e7c89: xor rdx, rdi
    rdx = t63;

    // 0x1807e7c8c: imul rdx, rsi
    rdx = t64;

    // 0x1807e7c90: xor r11, r9
    r11 = t65;

    // 0x1807e7c93: imul r11, r8
    r11 = t66;

    // 0x1807e7c97: xor r11, rdx
    r11 = t67;

    // 0x1807e7ca4: xor rsi, r11
    rsi = t68;

    // 0x1807e7cb1: mov r8, r13
    r8 = v2831;

    // 0x1807e7cb4: xor r8, rdi
    r8 = t69;

    // 0x1807e7cb7: imul r8, rdi
    r8 = t70;

    // 0x1807e7cbb: mov rcx, r8
    rcx = v4201;

    // 0x1807e7cbe: shr rcx, 0x3c
    rcx = t71;

    // 0x1807e7cc2: mov r9, r8
    r9 = v4201;

    // 0x1807e7cc5: shr r9, 0x20
    r9 = t72;

    // 0x1807e7cc9: shr r9, cl
    r9 = t73;

    // 0x1807e7ccc: xor r9, r8
    r9 = t74;

    // 0x1807e7ccf: imul r9, rdi
    r9 = t75;

    // 0x1807e7cd3: xor r9, rdx
    r9 = t76;

    // 0x1807e7ce0: xor rcx, r9
    rcx = t77;

    // 0x1807e7ce6: mov r9b, byte ptr [rbp - 8]
    r9 = t78;

    // 0x1807e7cf7: sub r11, r14
    r11 = t79;

    // 0x1807e7d05: or rcx, rsi
    rcx = t80;

    // 0x1807e7d08: sete bl
    rbx = t81;

    // 0x1807e7d15: mov rdi, r13
    rdi = v2831;

    // 0x1807e7d18: xor rdi, rsi
    rdi = t82;

    // 0x1807e7d1b: imul rdi, rsi
    rdi = t83;

    // 0x1807e7d1f: mov rcx, rdi
    rcx = v4315;

    // 0x1807e7d22: shr rcx, 0x3c
    rcx = t84;

    // 0x1807e7d26: mov r8, rdi
    r8 = v4315;

    // 0x1807e7d29: shr r8, 0x20
    r8 = t85;

    // 0x1807e7d2d: shr r8, cl
    r8 = t86;

    // 0x1807e7d42: xor r8, rdi
    r8 = t87;

    // 0x1807e7d45: imul r8, rsi
    r8 = t88;

    // 0x1807e7d4c: xor r8, rdx
    r8 = t89;

    // 0x1807e7d62: sete r15b
    r15 = t90;

    // 0x1807e7d7a: mov rsi, r13
    rsi = v2831;

    // 0x1807e7d7d: xor rsi, rax
    rsi = t91;

    // 0x1807e7d80: imul rsi, rax
    rsi = t92;

    // 0x1807e7d84: mov rcx, rsi
    rcx = v4438;

    // 0x1807e7d87: shr rcx, 0x3c
    rcx = t93;

    // 0x1807e7d8b: mov rdi, rsi
    rdi = v4438;

    // 0x1807e7d8e: shr rdi, 0x20
    rdi = t94;

    // 0x1807e7d92: shr rdi, cl
    rdi = t95;

    // 0x1807e7d95: xor rdi, rsi
    rdi = t96;

    // 0x1807e7d98: imul rdi, rax
    rdi = t97;

    // 0x1807e7d9c: xor rdi, rdx
    rdi = t98;

    // 0x1807e7da3: mov rax, rdi
    rax = v4478;

    // 0x1807e7da6: sub rax, r14
    rax = t99;

    // 0x1807e7da9: sub rax, r11
    rax = v4498;

    // 0x1807e7db6: add r10, rax
    r10 = t100;

    // 0x1807e7dc3: mov r8, qword ptr [rbp - 0x18]
    r8 = v2982;

    // 0x1807e7dc7: mov rsi, r8
    rsi = v4526;

    // 0x1807e7dca: xor rsi, rdx
    rsi = t101;

    // 0x1807e7dcd: imul rsi, rdx
    rsi = t102;

    // 0x1807e7dd1: mov rcx, rsi
    rcx = v4537;

    // 0x1807e7dd4: shr rcx, 0x3c
    rcx = t103;

    // 0x1807e7dd8: mov rax, rsi
    rax = v4537;

    // 0x1807e7ddb: shr rax, 0x20
    rax = t104;

    // 0x1807e7ddf: shr rax, cl
    rax = t105;

    // 0x1807e7dec: mov rbx, r8
    rbx = v4526;

    // 0x1807e7def: xor rbx, r9
    rbx = t106;

    // 0x1807e7df2: imul rbx, r9
    rbx = t107;

    // 0x1807e7df6: mov rcx, rbx
    rcx = v4577;

    // 0x1807e7df9: shr rcx, 0x3c
    rcx = t108;

    // 0x1807e7e01: mov r12, rbx
    r12 = v4577;

    // 0x1807e7e04: shr r12, 0x20
    r12 = t109;

    // 0x1807e7e08: shr r12, cl
    r12 = t110;

    // 0x1807e7e0b: xor rax, rsi
    rax = t111;

    // 0x1807e7e0e: imul rax, rdx
    rax = t112;

    // 0x1807e7e12: xor r12, rbx
    r12 = t113;

    // 0x1807e7e15: imul r12, r9
    r12 = t114;

    // 0x1807e7e19: xor r12, rax
    r12 = t115;

    // 0x1807e7e26: xor rdx, r12
    rdx = t116;

    // 0x1807e7e33: mov r9, r8
    r9 = v4526;

    // 0x1807e7e36: xor r9, rsi
    r9 = t117;

    // 0x1807e7e39: imul r9, rsi
    r9 = t118;

    // 0x1807e7e3d: mov rcx, r9
    rcx = v4666;

    // 0x1807e7e40: shr rcx, 0x3c
    rcx = t119;

    // 0x1807e7e44: mov rbx, r9
    rbx = v4666;

    // 0x1807e7e47: shr rbx, 0x20
    rbx = t120;

    // 0x1807e7e4b: shr rbx, cl
    rbx = t121;

    // 0x1807e7e4e: xor rbx, r9
    rbx = t122;

    // 0x1807e7e51: imul rbx, rsi
    rbx = t123;

    // 0x1807e7e55: xor rbx, rax
    rbx = t124;

    // 0x1807e7e62: xor rcx, rbx
    rcx = t125;

    // 0x1807e7e69: mov r15, qword ptr [rbp - 0x38]
    r15 = v2835;

    // 0x1807e7e7b: add rbx, r14
    rbx = v4064;

    // 0x1807e7e88: sub rdi, rbx
    rdi = t126;

    // 0x1807e7e97: or rcx, rdx
    rcx = t127;

    // 0x1807e7e9a: sete r12b
    r12 = t128;

    // 0x1807e7ea8: mov r13, r8
    r13 = v4526;

    // 0x1807e7eab: xor r13, rdx
    r13 = t129;

    // 0x1807e7eae: imul r13, rdx
    r13 = t130;

    // 0x1807e7eb2: mov rcx, r13
    rcx = v4796;

    // 0x1807e7eb5: shr rcx, 0x3c
    rcx = t131;

    // 0x1807e7eb9: mov r9, r13
    r9 = v4796;

    // 0x1807e7ebc: shr r9, 0x20
    r9 = t132;

    // 0x1807e7ec0: shr r9, cl
    r9 = t133;

    // 0x1807e7ec3: xor r9, r13
    r9 = t134;

    // 0x1807e7ec6: imul r9, rdx
    r9 = t135;

    // 0x1807e7eca: and r12b, sil
    r12 = t136;

    // 0x1807e7ecd: xor r9, rax
    r9 = t137;

    // 0x1807e7ee0: sete r13b
    r13 = t138;

    // 0x1807e7eee: xor r8, r9
    r8 = t139;

    // 0x1807e7ef1: imul r8, r9
    r8 = t140;

    // 0x1807e7ef5: mov rcx, r8
    rcx = v4878;

    // 0x1807e7ef8: shr rcx, 0x3c
    rcx = t141;

    // 0x1807e7efc: mov rsi, r8
    rsi = v4878;

    // 0x1807e7eff: shr rsi, 0x20
    rsi = t142;

    // 0x1807e7f03: shr rsi, cl
    rsi = t143;

    // 0x1807e7f0d: xor rsi, r8
    rsi = t144;

    // 0x1807e7f10: imul rsi, r9
    rsi = t145;

    // 0x1807e7f14: xor rsi, rax
    rsi = t146;

    // 0x1807e7f17: mov rax, rsi
    rax = v4927;

    // 0x1807e7f1a: sub rax, r14
    rax = t147;

    // 0x1807e7f1d: sub rax, r11
    rax = v4936;

    // 0x1807e7f20: sub rax, r10
    rax = v4944;

    // 0x1807e7f23: sub rax, rdi
    rax = v4952;

    // 0x1807e7f30: add rcx, rax
    rcx = t148;

    // 0x1807e7f33: add rbx, qword ptr [rbp - 0x30]
    rbx = t149;

    // 0x1807e7f37: add rbx, rdi
    rbx = v4978;

    // 0x1807e7f48: add rbx, rax
    rbx = t150;

    // 0x1807e7f4b: add rbx, rcx
    rbx = v5000;

    // 0x1807e7f4e: mov rdi, rbx
    rdi = v5008;

    // 0x1807e7f62: mov rax, qword ptr [rbp - 0x70]
    rax = v2805;

    // 0x1807e7f66: sub rax, r12
    rax = t151;

    // 0x1807e7f73: add rdx, rax
    rdx = t152;

    // 0x1807e7f90: mov rcx, r15
    rcx = v4726;

    // 0x1807e7faa: or r15, qword ptr [rbp - 0x88]
    r15 = v2923;

    // 0x1807e7fca: sub r14, r8
    r14 = v5119;

    // 0x1807e7fcd: mov rax, qword ptr [rbp - 0x40]
    rax = v4759;

    // 0x1807e7fd5: sub rsi, r8
    rsi = v4927;

    // 0x1807e7fd8: sub rsi, r14
    rsi = v5135;

    // 0x1807e7fe5: add rcx, rsi
    rcx = t153;

    // 0x1807e7fec: mov r11, r13
    r11 = v4909;

    // 0x1807e7fef: or r11, rax
    r11 = v5129;

    // 0x1807e7fff: mov r13, qword ptr [rbp - 0x48]
    r13 = v4409;

    // 0x1807e8003: or r15, r13
    r15 = v5098;

    // 0x1807e8006: or r15, r11
    r15 = v5186;

    // 0x1807e8009: imul rdx, r15
    rdx = v5050;

    // 0x1807e800d: add rsi, rdx
    rsi = t154;

    // 0x1807e8010: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1807e801d: mov rax, qword ptr [rbp - 0x18]
    rax = v2982;

    // 0x1807e8021: mov edx, eax
    rdx = t155;

    // 0x1807e8023: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2831;

    // 0x1807e8027: sub rsi, rdx
    rsi = t156;

    // 0x1807e802a: imul rsi, r15
    rsi = v5243;

    // 0x1807e802e: add rsi, rdx
    rsi = t157;

    // 0x1807e8036: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2967;

    // 0x1807e803d: mov rdx, rsi
    rdx = v5274;

    // 0x1807e8040: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3023;

    // 0x1807e8047: sub rdx, rdi
    rdx = v5276;

    // 0x1807e804a: imul rdx, r15
    rdx = v5280;

    // 0x1807e804e: add rdx, rdi
    rdx = v5288;

    // 0x1807e8059: mov edx, esi
    rdx = t158;

    // 0x1807e805b: sub rax, rdx
    rax = t159;

    // 0x1807e805e: imul rax, r15
    rax = v5314;

    // 0x1807e8062: add rax, rdx
    rax = t160;

    // 0x1807e806d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2995;

    // 0x1807e8071: sub rsi, rdx
    rsi = t161;

    // 0x1807e8074: imul rsi, r15
    rsi = v5347;

    // 0x1807e8078: add rsi, rdx
    rsi = t162;

    // 0x1807e8083: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2833;

    // 0x1807e8087: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3008;

    // 0x1807e8094: mov rdi, rdx
    rdi = v5390;

    // 0x1807e80a4: imul rdx, r15
    rdx = v5402;

    // 0x1807e80c3: mov r10, qword ptr [rbp - 0x30]
    r10 = v2792;

    // 0x1807e80c7: mov rdx, qword ptr [rbp - 8]
    rdx = v4478;

    // 0x1807e80cb: add rdx, r10
    rdx = t163;

    // 0x1807e80ce: sub rdx, rbx
    rdx = t164;

    // 0x1807e80d1: mov rsi, rdx
    rsi = v5463;

    // 0x1807e80de: add rdx, rsi
    rdx = t165;

    // 0x1807e80e8: sub r9, rdx
    r9 = v5487;

    // 0x1807e80f8: add rdx, rbx
    rdx = v5069;

    // 0x1807e810c: add rax, rsi
    rax = v5523;

    // 0x1807e8117: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2818;

    // 0x1807e811e: mov rax, r10
    rax = v5451;

    // 0x1807e8124: add rax, r8
    rax = v5558;

    // 0x1807e8127: add rax, r14
    rax = v5566;

    // 0x1807e812a: mov rdx, rax
    rdx = v5574;

    // 0x1807e813a: add rax, rcx
    rax = v5586;

    // 0x1807e8145: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3985;

    // 0x1807e8149: or rcx, qword ptr [rbp - 0x78]
    rcx = v3821;

    // 0x1807e8157: imul rax, rcx
    rax = v5622;

    // 0x1807e816c: imul rsi, rcx
    rsi = v5630;

    // 0x1807e8182: sub rsi, rcx
    rsi = v5638;

    // 0x1807e819d: sub rsi, rdx
    rsi = v5656;

    // 0x1807e81a0: mov r8, rsi
    r8 = v5686;

    // 0x1807e81b7: add rax, rcx
    rax = v5710;

    // 0x1807e81ba: add rax, rdx
    rax = v5718;

    // 0x1807e81bd: add rax, rsi
    rax = v5726;

    // 0x1807e81cd: add rcx, qword ptr [rbp - 0x10]
    rcx = t166;

    // 0x1807e81d8: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5535;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5594;

    // 0x18039059f: mov rsp, r12
    rsp = v5212;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;
    zmm0 = t176;
    zmm0 = t177;

    // 0x1803905d6: mov r12, rsp
    r12 = v6581;

    // 0x18091c4cd: mov rax, qword ptr [r12]
    rax = v5016;

    // 0x18091c4db: add rcx, rax
    rcx = t178;

    // 0x18091c4ec: add rdx, rax
    rdx = t179;

    // 0x18091c4f7: add rcx, qword ptr [r12 + 0x50]
    rcx = t180;

    // 0x18091c506: add rax, rcx
    rax = t181;

    // 0x1807e77cc: mov rbp, rsp
    rbp = v6673;

    // 0x1807e77d6: mov rax, qword ptr [r12]
    rax = v6613;

    // 0x1807e77de: mov r14, qword ptr [r12 + 0x38]
    r14 = v5204;

    // 0x1807e77f3: mov r13, qword ptr [r12 + 0x78]
    r13 = v5255;

    // 0x1807e7800: mov r15, qword ptr [r12 + 0x198]
    r15 = v6634;

    // 0x1807e7812: xor rax, r15
    rax = t182;

    // 0x1807e781f: mov rdx, rcx
    rdx = v6751;

    // 0x1807e7822: sub rdx, rax
    rdx = t183;

    // 0x1807e782f: add rsi, rdx
    rsi = t184;

    // 0x1807e783f: seta bl
    rbx = t185;

    // 0x1807e7865: setb dil
    rdi = t186;

    // 0x1807e7870: mov edx, edi
    rdx = t187;

    // 0x1807e7872: or dl, bl
    rdx = t188;

    // 0x1807e7874: movzx edi, dl
    rdi = t189;

    // 0x1807e7877: imul rsi, rdi
    rsi = t190;

    // 0x1807e787b: add rax, r9
    rax = t191;

    // 0x1807e787e: add rax, rsi
    rax = t192;

    // 0x1807e7881: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5292;

    // 0x1807e7890: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1807e7898: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v5326;

    // 0x1807e78a4: mov rsi, qword ptr [r12 + 0x170]
    rsi = v5359;

    // 0x1807e78c9: movzx eax, word ptr [rsi + rax]
    rax = t193;

    // 0x1807e78de: xor rax, r15
    rax = t194;

    // 0x1807e78e1: mov rsi, rcx
    rsi = v6751;

    // 0x1807e78e4: sub rsi, rax
    rsi = t195;

    // 0x1807e78f1: add r8, rsi
    r8 = t196;

    // 0x1807e78f4: imul r8, rdi
    r8 = t197;

    // 0x1807e78f8: add rax, r9
    rax = t198;

    // 0x1807e78fb: add rax, r8
    rax = t199;

    // 0x1807e7908: xor rsi, r15
    rsi = t200;

    // 0x1807e7915: add r8, rsi
    r8 = t201;

    // 0x1807e7930: xor rsi, r15
    rsi = t202;

    // 0x1807e7933: mov rax, rcx
    rax = v6751;

    // 0x1807e7936: sub rax, rsi
    rax = t203;

    // 0x1807e7943: add r8, rax
    r8 = t204;

    // 0x1807e7946: imul r8, rdi
    r8 = t205;

    // 0x1807e794e: add rsi, r9
    rsi = t206;

    // 0x1807e7951: add rsi, r8
    rsi = t207;

    // 0x1807e795e: xor rax, r15
    rax = t208;

    // 0x1807e7961: sub rcx, rax
    rcx = t209;

    // 0x1807e796e: add r8, rcx
    r8 = t210;

    // 0x1807e7971: imul r8, rdi
    r8 = t211;

    // 0x1807e7975: add rax, r9
    rax = t212;

    // 0x1807e7978: add rax, r8
    rax = t213;

    // 0x1807e7985: mov r9, rdx
    r9 = v6886;

    // 0x1807e7988: xor r9, r8
    r9 = t214;

    // 0x1807e798b: imul r9, r8
    r9 = t215;

    // 0x1807e798f: mov rcx, r9
    rcx = v7143;

    // 0x1807e7992: shr rcx, 0x3c
    rcx = t216;

    // 0x1807e7996: mov rdi, r9
    rdi = v7143;

    // 0x1807e7999: shr rdi, 0x20
    rdi = t217;

    // 0x1807e799d: shr rdi, cl
    rdi = t218;

    // 0x1807e79aa: mov r11, rdx
    r11 = v6886;

    // 0x1807e79ad: xor r11, r10
    r11 = t219;

    // 0x1807e79b0: imul r11, r10
    r11 = t220;

    // 0x1807e79b4: mov rcx, r11
    rcx = v7183;

    // 0x1807e79b7: shr rcx, 0x3c
    rcx = t221;

    // 0x1807e79bb: mov rbx, r11
    rbx = v7183;

    // 0x1807e79be: shr rbx, 0x20
    rbx = t222;

    // 0x1807e79c2: shr rbx, cl
    rbx = t223;

    // 0x1807e79c5: xor rdi, r9
    rdi = t224;

    // 0x1807e79c8: imul rdi, r8
    rdi = t225;

    // 0x1807e79cc: xor rbx, r11
    rbx = t226;

    // 0x1807e79cf: imul rbx, r10
    rbx = t227;

    // 0x1807e79d3: xor rbx, rdi
    rbx = t228;

    // 0x1807e79e0: add r8, rbx
    r8 = t229;

    // 0x1807e79ed: mov r10, rdx
    r10 = v6886;

    // 0x1807e79f0: xor r10, r9
    r10 = t230;

    // 0x1807e79f3: imul r10, r9
    r10 = t231;

    // 0x1807e79f7: mov rcx, r10
    rcx = v7262;

    // 0x1807e79fa: shr rcx, 0x3c
    rcx = t232;

    // 0x1807e79fe: mov r11, r10
    r11 = v7262;

    // 0x1807e7a01: shr r11, 0x20
    r11 = t233;

    // 0x1807e7a05: shr r11, cl
    r11 = t234;

    // 0x1807e7a08: xor r11, r10
    r11 = t235;

    // 0x1807e7a0b: imul r11, r9
    r11 = t236;

    // 0x1807e7a0f: xor r11, rdi
    r11 = t237;

    // 0x1807e7a1c: xor r9, r11
    r9 = t238;

    // 0x1807e7a29: mov r11, rdx
    r11 = v6886;

    // 0x1807e7a2c: xor r11, r10
    r11 = t239;

    // 0x1807e7a2f: imul r11, r10
    r11 = t240;

    // 0x1807e7a33: mov rcx, r11
    rcx = v7329;

    // 0x1807e7a36: shr rcx, 0x3c
    rcx = t241;

    // 0x1807e7a3a: mov rbx, r11
    rbx = v7329;

    // 0x1807e7a3d: shr rbx, 0x20
    rbx = t242;

    // 0x1807e7a41: shr rbx, cl
    rbx = t243;

    // 0x1807e7a44: xor rbx, r11
    rbx = t244;

    // 0x1807e7a47: imul rbx, r10
    rbx = t245;

    // 0x1807e7a4b: xor rbx, rdi
    rbx = t246;

    // 0x1807e7a58: xor rcx, rbx
    rcx = t247;

    // 0x1807e7a5d: or rcx, r9
    rcx = t248;

    // 0x1807e7a60: sete bl
    rbx = t249;

    // 0x1807e7a6d: xor rdx, r9
    rdx = t250;

    // 0x1807e7a70: imul rdx, r9
    rdx = t251;

    // 0x1807e7a74: mov rcx, rdx
    rcx = v7410;

    // 0x1807e7a77: shr rcx, 0x3c
    rcx = t252;

    // 0x1807e7a7b: mov r10, rdx
    r10 = v7410;

    // 0x1807e7a7e: shr r10, 0x20
    r10 = t253;

    // 0x1807e7a82: shr r10, cl
    r10 = t254;

    // 0x1807e7a93: xor r10, rdx
    r10 = t255;

    // 0x1807e7a96: imul r10, r9
    r10 = t256;

    // 0x1807e7a9a: xor r10, rdi
    r10 = t257;

    // 0x1807e7aac: sete dl
    rdx = t258;

    // 0x1807e7aaf: and edx, ebx
    rdx = t259;

    // 0x1807e7ab1: imul rdx, r8
    rdx = t260;

    // 0x1807e7ac4: seta sil
    rsi = t261;

    // 0x1807e7ad2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6901;

    // 0x1807e7ad6: mov rdi, rbx
    rdi = v7522;

    // 0x1807e7ad9: xor rdi, r9
    rdi = t262;

    // 0x1807e7adc: imul rdi, r9
    rdi = t263;

    // 0x1807e7ae0: mov rcx, rdi
    rcx = v7533;

    // 0x1807e7ae3: shr rcx, 0x3c
    rcx = t264;

    // 0x1807e7ae7: mov r8, rdi
    r8 = v7533;

    // 0x1807e7aea: shr r8, 0x20
    r8 = t265;

    // 0x1807e7aee: shr r8, cl
    r8 = t266;

    // 0x1807e7af1: xor r8, rdi
    r8 = t267;

    // 0x1807e7afe: mov r11, rbx
    r11 = v7522;

    // 0x1807e7b01: xor r11, r10
    r11 = t268;

    // 0x1807e7b04: imul r11, r10
    r11 = t269;

    // 0x1807e7b08: mov rcx, r11
    rcx = v7580;

    // 0x1807e7b0b: shr rcx, 0x3c
    rcx = t270;

    // 0x1807e7b0f: mov rdi, r11
    rdi = v7580;

    // 0x1807e7b12: shr rdi, 0x20
    rdi = t271;

    // 0x1807e7b16: shr rdi, cl
    rdi = t272;

    // 0x1807e7b19: imul r8, r9
    r8 = t273;

    // 0x1807e7b1d: xor rdi, r11
    rdi = t274;

    // 0x1807e7b20: imul rdi, r10
    rdi = t275;

    // 0x1807e7b24: xor r8, rdi
    r8 = t276;

    // 0x1807e7b31: mov r10, rbx
    r10 = v7522;

    // 0x1807e7b34: mov r14, rbx
    r14 = v7522;

    // 0x1807e7b37: xor r10, r9
    r10 = t277;

    // 0x1807e7b3a: imul r10, r9
    r10 = t278;

    // 0x1807e7b3e: mov rcx, r10
    rcx = v7644;

    // 0x1807e7b41: shr rcx, 0x3c
    rcx = t279;

    // 0x1807e7b45: mov r11, r10
    r11 = v7644;

    // 0x1807e7b48: shr r11, 0x20
    r11 = t280;

    // 0x1807e7b4c: shr r11, cl
    r11 = t281;

    // 0x1807e7b59: xor rcx, r8
    rcx = t282;

    // 0x1807e7b5c: xor r11, r10
    r11 = t283;

    // 0x1807e7b5f: imul r11, r9
    r11 = t284;

    // 0x1807e7b63: xor r11, rdi
    r11 = t285;

    // 0x1807e7b70: xor r9, r11
    r9 = t286;

    // 0x1807e7b73: mov ebx, r15d
    rbx = t287;

    // 0x1807e7b7a: and ebx, esi
    rbx = t288;

    // 0x1807e7b7c: movzx r10d, bl
    r10 = t289;

    // 0x1807e7b8e: sub r8, rdx
    r8 = t290;

    // 0x1807e7b91: imul r8, r10
    r8 = t291;

    // 0x1807e7b95: or r9, rcx
    r9 = t292;

    // 0x1807e7b98: sete bl
    rbx = t293;

    // 0x1807e7ba5: mov r10, r14
    r10 = v7635;

    // 0x1807e7ba8: xor r10, r9
    r10 = t294;

    // 0x1807e7bab: imul r10, r9
    r10 = t295;

    // 0x1807e7baf: mov rcx, r10
    rcx = v7780;

    // 0x1807e7bb2: shr rcx, 0x3c
    rcx = t296;

    // 0x1807e7bb6: mov r11, r10
    r11 = v7780;

    // 0x1807e7bb9: shr r11, 0x20
    r11 = t297;

    // 0x1807e7bbd: shr r11, cl
    r11 = t298;

    // 0x1807e7bc0: xor r11, r10
    r11 = t299;

    // 0x1807e7bc3: imul r11, r9
    r11 = t300;

    // 0x1807e7bc7: and sil, bl
    rsi = t301;

    // 0x1807e7bca: xor r11, rdi
    r11 = t302;

    // 0x1807e7bdd: sete r9b
    r9 = t303;

    // 0x1807e7be1: mov r11, r9
    r11 = v7851;

    // 0x1807e7bee: mov r10, r14
    r10 = v7635;

    // 0x1807e7bf1: xor r10, r9
    r10 = t304;

    // 0x1807e7bf4: imul r10, r9
    r10 = t305;

    // 0x1807e7bf8: mov rcx, r10
    rcx = v7866;

    // 0x1807e7bfb: shr rcx, 0x3c
    rcx = t306;

    // 0x1807e7bff: mov rbx, r10
    rbx = v7866;

    // 0x1807e7c02: shr rbx, 0x20
    rbx = t307;

    // 0x1807e7c06: shr rbx, cl
    rbx = t308;

    // 0x1807e7c09: movzx ecx, sil
    rcx = t309;

    // 0x1807e7c0d: and r11d, ecx
    r11 = t310;

    // 0x1807e7c14: xor rbx, r10
    rbx = t311;

    // 0x1807e7c17: imul rbx, r9
    rbx = t312;

    // 0x1807e7c1b: xor rbx, rdi
    rbx = t313;

    // 0x1807e7c22: add r8, rdx
    r8 = t314;

    // 0x1807e7c25: mov rcx, rbx
    rcx = v7929;

    // 0x1807e7c28: sub rcx, r8
    rcx = t315;

    // 0x1807e7c35: add r14, rcx
    r14 = t316;

    // 0x1807e7c38: imul r14, r11
    r14 = t317;

    // 0x1807e7c3c: add r14, r8
    r14 = t318;

    // 0x1807e7c49: mov rdi, r13
    rdi = v6734;

    // 0x1807e7c4c: xor rdi, rsi
    rdi = t319;

    // 0x1807e7c4f: imul rdi, rsi
    rdi = t320;

    // 0x1807e7c53: mov rcx, rdi
    rcx = v7998;

    // 0x1807e7c56: shr rcx, 0x3c
    rcx = t321;

    // 0x1807e7c5a: mov rdx, rdi
    rdx = v7998;

    // 0x1807e7c5d: shr rdx, 0x20
    rdx = t322;

    // 0x1807e7c61: shr rdx, cl
    rdx = t323;

    // 0x1807e7c6e: mov r9, r13
    r9 = v6734;

    // 0x1807e7c71: xor r9, r8
    r9 = t324;

    // 0x1807e7c74: imul r9, r8
    r9 = t325;

    // 0x1807e7c78: mov rcx, r9
    rcx = v8038;

    // 0x1807e7c7b: shr rcx, 0x3c
    rcx = t326;

    // 0x1807e7c7f: mov r11, r9
    r11 = v8038;

    // 0x1807e7c82: shr r11, 0x20
    r11 = t327;

    // 0x1807e7c86: shr r11, cl
    r11 = t328;

    // 0x1807e7c89: xor rdx, rdi
    rdx = t329;

    // 0x1807e7c8c: imul rdx, rsi
    rdx = t330;

    // 0x1807e7c90: xor r11, r9
    r11 = t331;

    // 0x1807e7c93: imul r11, r8
    r11 = t332;

    // 0x1807e7c97: xor r11, rdx
    r11 = t333;

    // 0x1807e7ca4: xor rsi, r11
    rsi = t334;

    // 0x1807e7cb1: mov r8, r13
    r8 = v6734;

    // 0x1807e7cb4: xor r8, rdi
    r8 = t335;

    // 0x1807e7cb7: imul r8, rdi
    r8 = t336;

    // 0x1807e7cbb: mov rcx, r8
    rcx = v8116;

    // 0x1807e7cbe: shr rcx, 0x3c
    rcx = t337;

    // 0x1807e7cc2: mov r9, r8
    r9 = v8116;

    // 0x1807e7cc5: shr r9, 0x20
    r9 = t338;

    // 0x1807e7cc9: shr r9, cl
    r9 = t339;

    // 0x1807e7ccc: xor r9, r8
    r9 = t340;

    // 0x1807e7ccf: imul r9, rdi
    r9 = t341;

    // 0x1807e7cd3: xor r9, rdx
    r9 = t342;

    // 0x1807e7ce0: xor rcx, r9
    rcx = t343;

    // 0x1807e7ce3: mov ebx, r15d
    rbx = t344;

    // 0x1807e7ce6: mov r9b, byte ptr [rbp - 8]
    r9 = t345;

    // 0x1807e7cea: and bl, r9b
    rbx = t346;

    // 0x1807e7cf7: sub r11, r14
    r11 = t347;

    // 0x1807e7cfa: movzx edi, bl
    rdi = t348;

    // 0x1807e7d01: imul r11, rdi
    r11 = t349;

    // 0x1807e7d05: or rcx, rsi
    rcx = t350;

    // 0x1807e7d08: sete bl
    rbx = t351;

    // 0x1807e7d15: mov rdi, r13
    rdi = v6734;

    // 0x1807e7d18: xor rdi, rsi
    rdi = t352;

    // 0x1807e7d1b: imul rdi, rsi
    rdi = t353;

    // 0x1807e7d1f: mov rcx, rdi
    rcx = v8233;

    // 0x1807e7d22: shr rcx, 0x3c
    rcx = t354;

    // 0x1807e7d26: mov r8, rdi
    r8 = v8233;

    // 0x1807e7d29: shr r8, 0x20
    r8 = t355;

    // 0x1807e7d2d: shr r8, cl
    r8 = t356;

    // 0x1807e7d42: xor r8, rdi
    r8 = t357;

    // 0x1807e7d45: imul r8, rsi
    r8 = t358;

    // 0x1807e7d49: and bl, r9b
    rbx = t359;

    // 0x1807e7d4c: xor r8, rdx
    r8 = t360;

    // 0x1807e7d62: sete r15b
    r15 = t361;

    // 0x1807e7d66: movzx eax, bl
    rax = t362;

    // 0x1807e7d69: and r15d, eax
    r15 = t363;

    // 0x1807e7d7a: mov rsi, r13
    rsi = v6734;

    // 0x1807e7d7d: xor rsi, rax
    rsi = t364;

    // 0x1807e7d80: imul rsi, rax
    rsi = t365;

    // 0x1807e7d84: mov rcx, rsi
    rcx = v8359;

    // 0x1807e7d87: shr rcx, 0x3c
    rcx = t366;

    // 0x1807e7d8b: mov rdi, rsi
    rdi = v8359;

    // 0x1807e7d8e: shr rdi, 0x20
    rdi = t367;

    // 0x1807e7d92: shr rdi, cl
    rdi = t368;

    // 0x1807e7d95: xor rdi, rsi
    rdi = t369;

    // 0x1807e7d98: imul rdi, rax
    rdi = t370;

    // 0x1807e7d9c: xor rdi, rdx
    rdi = t371;

    // 0x1807e7da3: mov rax, rdi
    rax = v8399;

    // 0x1807e7da6: sub rax, r14
    rax = t372;

    // 0x1807e7da9: sub rax, r11
    rax = t373;

    // 0x1807e7db6: add r10, rax
    r10 = t374;

    // 0x1807e7dc3: mov r8, qword ptr [rbp - 0x18]
    r8 = v6888;

    // 0x1807e7dc7: mov rsi, r8
    rsi = v8447;

    // 0x1807e7dca: xor rsi, rdx
    rsi = t375;

    // 0x1807e7dcd: imul rsi, rdx
    rsi = t376;

    // 0x1807e7dd1: mov rcx, rsi
    rcx = v8458;

    // 0x1807e7dd4: shr rcx, 0x3c
    rcx = t377;

    // 0x1807e7dd8: mov rax, rsi
    rax = v8458;

    // 0x1807e7ddb: shr rax, 0x20
    rax = t378;

    // 0x1807e7ddf: shr rax, cl
    rax = t379;

    // 0x1807e7dec: mov rbx, r8
    rbx = v8447;

    // 0x1807e7def: xor rbx, r9
    rbx = t380;

    // 0x1807e7df2: imul rbx, r9
    rbx = t381;

    // 0x1807e7df6: mov rcx, rbx
    rcx = v8498;

    // 0x1807e7df9: shr rcx, 0x3c
    rcx = t382;

    // 0x1807e7e01: mov r12, rbx
    r12 = v8498;

    // 0x1807e7e04: shr r12, 0x20
    r12 = t383;

    // 0x1807e7e08: shr r12, cl
    r12 = t384;

    // 0x1807e7e0b: xor rax, rsi
    rax = t385;

    // 0x1807e7e0e: imul rax, rdx
    rax = t386;

    // 0x1807e7e12: xor r12, rbx
    r12 = t387;

    // 0x1807e7e15: imul r12, r9
    r12 = t388;

    // 0x1807e7e19: xor r12, rax
    r12 = t389;

    // 0x1807e7e26: xor rdx, r12
    rdx = t390;

    // 0x1807e7e33: mov r9, r8
    r9 = v8447;

    // 0x1807e7e36: xor r9, rsi
    r9 = t391;

    // 0x1807e7e39: imul r9, rsi
    r9 = t392;

    // 0x1807e7e3d: mov rcx, r9
    rcx = v8587;

    // 0x1807e7e40: shr rcx, 0x3c
    rcx = t393;

    // 0x1807e7e44: mov rbx, r9
    rbx = v8587;

    // 0x1807e7e47: shr rbx, 0x20
    rbx = t394;

    // 0x1807e7e4b: shr rbx, cl
    rbx = t395;

    // 0x1807e7e4e: xor rbx, r9
    rbx = t396;

    // 0x1807e7e51: imul rbx, rsi
    rbx = t397;

    // 0x1807e7e55: xor rbx, rax
    rbx = t398;

    // 0x1807e7e62: xor rcx, rbx
    rcx = t399;

    // 0x1807e7e65: imul r10, r15
    r10 = t400;

    // 0x1807e7e69: mov r15, qword ptr [rbp - 0x38]
    r15 = v6738;

    // 0x1807e7e6d: mov r9d, r15d
    r9 = t401;

    // 0x1807e7e70: mov sil, byte ptr [rbp - 0x10]
    rsi = t402;

    // 0x1807e7e74: and r9b, sil
    r9 = t403;

    // 0x1807e7e77: lea rbx, [r11 + r10]
    rbx = t404;

    // 0x1807e7e7b: add rbx, r14
    rbx = t405;

    // 0x1807e7e88: sub rdi, rbx
    rdi = t406;

    // 0x1807e7e8b: movzx r9d, r9b
    r9 = t407;

    // 0x1807e7e93: imul rdi, r9
    rdi = t408;

    // 0x1807e7e97: or rcx, rdx
    rcx = t409;

    // 0x1807e7e9a: sete r12b
    r12 = t410;

    // 0x1807e7ea8: mov r13, r8
    r13 = v8447;

    // 0x1807e7eab: xor r13, rdx
    r13 = t411;

    // 0x1807e7eae: imul r13, rdx
    r13 = t412;

    // 0x1807e7eb2: mov rcx, r13
    rcx = v8720;

    // 0x1807e7eb5: shr rcx, 0x3c
    rcx = t413;

    // 0x1807e7eb9: mov r9, r13
    r9 = v8720;

    // 0x1807e7ebc: shr r9, 0x20
    r9 = t414;

    // 0x1807e7ec0: shr r9, cl
    r9 = t415;

    // 0x1807e7ec3: xor r9, r13
    r9 = t416;

    // 0x1807e7ec6: imul r9, rdx
    r9 = t417;

    // 0x1807e7eca: and r12b, sil
    r12 = t418;

    // 0x1807e7ecd: xor r9, rax
    r9 = t419;

    // 0x1807e7ee0: sete r13b
    r13 = t420;

    // 0x1807e7eee: xor r8, r9
    r8 = t421;

    // 0x1807e7ef1: imul r8, r9
    r8 = t422;

    // 0x1807e7ef5: mov rcx, r8
    rcx = v8802;

    // 0x1807e7ef8: shr rcx, 0x3c
    rcx = t423;

    // 0x1807e7efc: mov rsi, r8
    rsi = v8802;

    // 0x1807e7eff: shr rsi, 0x20
    rsi = t424;

    // 0x1807e7f03: shr rsi, cl
    rsi = t425;

    // 0x1807e7f06: movzx ecx, r12b
    rcx = t426;

    // 0x1807e7f0a: and r13d, ecx
    r13 = t427;

    // 0x1807e7f0d: xor rsi, r8
    rsi = t428;

    // 0x1807e7f10: imul rsi, r9
    rsi = t429;

    // 0x1807e7f14: xor rsi, rax
    rsi = t430;

    // 0x1807e7f17: mov rax, rsi
    rax = v8854;

    // 0x1807e7f1a: sub rax, r14
    rax = t431;

    // 0x1807e7f1d: sub rax, r11
    rax = t432;

    // 0x1807e7f20: sub rax, r10
    rax = t433;

    // 0x1807e7f23: sub rax, rdi
    rax = t434;

    // 0x1807e7f30: add rcx, rax
    rcx = t435;

    // 0x1807e7f33: add rbx, qword ptr [rbp - 0x30]
    rbx = t436;

    // 0x1807e7f37: add rbx, rdi
    rbx = t437;

    // 0x1807e7f3a: imul rcx, r13
    rcx = t438;

    // 0x1807e7f48: add rbx, rax
    rbx = t439;

    // 0x1807e7f4b: add rbx, rcx
    rbx = t440;

    // 0x1807e7f4e: mov rdi, rbx
    rdi = v8935;

    // 0x1807e7f5f: xor r12, r15
    r12 = t441;

    // 0x1807e7f62: mov rax, qword ptr [rbp - 0x70]
    rax = v6708;

    // 0x1807e7f66: sub rax, r12
    rax = t442;

    // 0x1807e7f73: add rdx, rax
    rdx = t443;

    // 0x1807e7f80: xor r10, r15
    r10 = t444;

    // 0x1807e7f8d: xor rbx, r15
    rbx = t445;

    // 0x1807e7f90: mov rcx, r15
    rcx = v8647;

    // 0x1807e7f9d: xor r9, r15
    r9 = t446;

    // 0x1807e7fa0: not cl
    rcx = t447;

    // 0x1807e7fa2: movzx r15d, cl
    r15 = t448;

    // 0x1807e7fa6: and r15d, 1
    r15 = t449;

    // 0x1807e7faa: or r15, qword ptr [rbp - 0x88]
    r15 = t450;

    // 0x1807e7fbb: add r8, qword ptr [rbp - 0x50]
    r8 = t451;

    // 0x1807e7fbf: imul r8, qword ptr [rbp - 0x28]
    r8 = t452;

    // 0x1807e7fca: sub r14, r8
    r14 = t453;

    // 0x1807e7fcd: mov rax, qword ptr [rbp - 0x40]
    rax = v8683;

    // 0x1807e7fd1: imul r14, rax
    r14 = t454;

    // 0x1807e7fd5: sub rsi, r8
    rsi = t455;

    // 0x1807e7fd8: sub rsi, r14
    rsi = t456;

    // 0x1807e7fe5: add rcx, rsi
    rcx = t457;

    // 0x1807e7fe8: imul rcx, r13
    rcx = t458;

    // 0x1807e7fec: mov r11, r13
    r11 = v8836;

    // 0x1807e7fef: or r11, rax
    r11 = t459;

    // 0x1807e7ffc: add rsi, r12
    rsi = t460;

    // 0x1807e7fff: mov r13, qword ptr [rbp - 0x48]
    r13 = v8330;

    // 0x1807e8003: or r15, r13
    r15 = t461;

    // 0x1807e8006: or r15, r11
    r15 = t462;

    // 0x1807e8009: imul rdx, r15
    rdx = t463;

    // 0x1807e800d: add rsi, rdx
    rsi = t464;

    // 0x1807e8010: mov r12, qword ptr [rbp - 0x58]
    r12 = v6590;

    // 0x1807e801d: mov rax, qword ptr [rbp - 0x18]
    rax = v6888;

    // 0x1807e8021: mov edx, eax
    rdx = t465;

    // 0x1807e8023: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6734;

    // 0x1807e8027: sub rsi, rdx
    rsi = t466;

    // 0x1807e802a: imul rsi, r15
    rsi = t467;

    // 0x1807e802e: add rsi, rdx
    rsi = t468;

    // 0x1807e8036: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6873;

    // 0x1807e803d: mov rdx, rsi
    rdx = v9204;

    // 0x1807e8040: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6931;

    // 0x1807e8047: sub rdx, rdi
    rdx = t469;

    // 0x1807e804a: imul rdx, r15
    rdx = t470;

    // 0x1807e804e: add rdx, rdi
    rdx = t471;

    // 0x1807e8059: mov edx, esi
    rdx = t472;

    // 0x1807e805b: sub rax, rdx
    rax = t473;

    // 0x1807e805e: imul rax, r15
    rax = t474;

    // 0x1807e8062: add rax, rdx
    rax = t475;

    // 0x1807e806d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6901;

    // 0x1807e8071: sub rsi, rdx
    rsi = t476;

    // 0x1807e8074: imul rsi, r15
    rsi = t477;

    // 0x1807e8078: add rsi, rdx
    rsi = t478;

    // 0x1807e8083: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6736;

    // 0x1807e8087: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6914;

    // 0x1807e8091: sub rdx, r10
    rdx = t479;

    // 0x1807e8094: mov rdi, rdx
    rdi = v9320;

    // 0x1807e80a1: add rdx, rdi
    rdx = t480;

    // 0x1807e80a4: imul rdx, r15
    rdx = t481;

    // 0x1807e80a8: add r10, rsi
    r10 = t482;

    // 0x1807e80b5: add rsi, r10
    rsi = t483;

    // 0x1807e80b8: add rsi, rdx
    rsi = t484;

    // 0x1807e80c3: mov r10, qword ptr [rbp - 0x30]
    r10 = v6695;

    // 0x1807e80c7: mov rdx, qword ptr [rbp - 8]
    rdx = v8399;

    // 0x1807e80cb: add rdx, r10
    rdx = t485;

    // 0x1807e80ce: sub rdx, rbx
    rdx = t486;

    // 0x1807e80d1: mov rsi, rdx
    rsi = v9393;

    // 0x1807e80de: add rdx, rsi
    rdx = t487;

    // 0x1807e80e1: imul rdx, r13
    rdx = t488;

    // 0x1807e80e5: sub r9, rbx
    r9 = t489;

    // 0x1807e80e8: sub r9, rdx
    r9 = t490;

    // 0x1807e80f5: add rsi, r9
    rsi = t491;

    // 0x1807e80f8: add rdx, rbx
    rdx = t492;

    // 0x1807e8105: add rax, rdx
    rax = t493;

    // 0x1807e8108: imul rsi, r11
    rsi = t494;

    // 0x1807e810c: add rax, rsi
    rax = t495;

    // 0x1807e8117: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6721;

    // 0x1807e811e: mov rax, r10
    rax = v9381;

    // 0x1807e8121: add rax, rdi
    rax = t496;

    // 0x1807e8124: add rax, r8
    rax = t497;

    // 0x1807e8127: add rax, r14
    rax = t498;

    // 0x1807e812a: mov rdx, rax
    rdx = v9504;

    // 0x1807e8137: add rax, rdx
    rax = t499;

    // 0x1807e813a: add rax, rcx
    rax = t500;

    // 0x1807e8145: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7900;

    // 0x1807e8149: or rcx, qword ptr [rbp - 0x78]
    rcx = t501;

    // 0x1807e8157: imul rax, rcx
    rax = t502;

    // 0x1807e816c: imul rsi, rcx
    rsi = t503;

    // 0x1807e817a: add rcx, rsi
    rcx = t504;

    // 0x1807e817d: imul rcx, qword ptr [rbp - 0x68]
    rcx = t505;

    // 0x1807e8182: sub rsi, rcx
    rsi = t506;

    // 0x1807e818f: add rdx, rsi
    rdx = t507;

    // 0x1807e8192: add rdx, 0xd3f8
    rdx = t508;

    // 0x1807e8199: imul rdx, r13
    rdx = t509;

    // 0x1807e819d: sub rsi, rdx
    rsi = t510;

    // 0x1807e81a0: mov r8, rsi
    r8 = v9616;

    // 0x1807e81ad: add rsi, r8
    rsi = t511;

    // 0x1807e81b0: imul rsi, r11
    rsi = t512;

    // 0x1807e81b4: add rax, rdi
    rax = t513;

    // 0x1807e81b7: add rax, rcx
    rax = t514;

    // 0x1807e81ba: add rax, rdx
    rax = t515;

    // 0x1807e81bd: add rax, rsi
    rax = t516;

    // 0x1807e81ca: add rcx, rax
    rcx = t517;

    // 0x1807e81cd: add rcx, qword ptr [rbp - 0x10]
    rcx = t518;

    // 0x1807e81d8: pop rbp
    rbp = v5768;

    // 0x18039d655: mov rsp, r12
    rsp = v9142;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9134;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9185;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9222;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9256;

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
    rax = v9289;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9362;

    // 0x18039d665: ret
    rsp = 0x7fff001ff050;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t526;
    *(uint8_t*)0x7fff001fee7e = t527;
    *(uint8_t*)0x7fff001fee7d = t528;
    *(uint8_t*)0x7fff001fee7c = t529;
    *(uint8_t*)0x7fff001fee7b = t530;
    *(uint8_t*)0x7fff001fee7a = t531;
    *(uint8_t*)0x7fff001fee79 = t532;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t533;
    *(uint8_t*)0x7fff001fee26 = t534;
    *(uint8_t*)0x7fff001fee25 = t535;
    *(uint8_t*)0x7fff001fee24 = t536;
    *(uint8_t*)0x7fff001fee23 = t537;
    *(uint8_t*)0x7fff001fee22 = t538;
    *(uint8_t*)0x7fff001fee21 = t539;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t540;
    *(uint8_t*)0x7fff001feebe = t541;
    *(uint8_t*)0x7fff001feebd = t542;
    *(uint8_t*)0x7fff001feebc = t543;
    *(uint8_t*)0x7fff001feebb = t544;
    *(uint8_t*)0x7fff001feeba = t545;
    *(uint8_t*)0x7fff001feeb9 = t546;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t547;
    *(uint8_t*)0x7fff001feec6 = t548;
    *(uint8_t*)0x7fff001feec5 = t549;
    *(uint8_t*)0x7fff001feec4 = t550;
    *(uint8_t*)0x7fff001feec3 = t551;
    *(uint8_t*)0x7fff001feec2 = t552;
    *(uint8_t*)0x7fff001feec1 = t553;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t554;
    *(uint8_t*)0x7fff001feee6 = t555;
    *(uint8_t*)0x7fff001feee5 = t556;
    *(uint8_t*)0x7fff001feee4 = t557;
    *(uint8_t*)0x7fff001feee3 = t558;
    *(uint8_t*)0x7fff001feee2 = t559;
    *(uint8_t*)0x7fff001feee1 = t560;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t561;
    *(uint8_t*)0x7fff001feefe = t562;
    *(uint8_t*)0x7fff001feefd = t563;
    *(uint8_t*)0x7fff001feefc = t564;
    *(uint8_t*)0x7fff001feefb = t565;
    *(uint8_t*)0x7fff001feefa = t566;
    *(uint8_t*)0x7fff001feef9 = t567;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t568;
    *(uint8_t*)0x7fff001fef0e = t569;
    *(uint8_t*)0x7fff001fef0d = t570;
    *(uint8_t*)0x7fff001fef0c = t571;
    *(uint8_t*)0x7fff001fef0b = t572;
    *(uint8_t*)0x7fff001fef0a = t573;
    *(uint8_t*)0x7fff001fef09 = t574;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t575;
    *(uint8_t*)0x7fff001fef36 = t576;
    *(uint8_t*)0x7fff001fef35 = t577;
    *(uint8_t*)0x7fff001fef34 = t578;
    *(uint8_t*)0x7fff001fef33 = t579;
    *(uint8_t*)0x7fff001fef32 = t580;
    *(uint8_t*)0x7fff001fef31 = t581;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t582;
    *(uint8_t*)0x7fff001fef66 = t583;
    *(uint8_t*)0x7fff001fef65 = t584;
    *(uint8_t*)0x7fff001fef64 = t585;
    *(uint8_t*)0x7fff001fef63 = t586;
    *(uint8_t*)0x7fff001fef62 = t587;
    *(uint8_t*)0x7fff001fef61 = t588;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t589;
    *(uint8_t*)0x7fff001fef7e = t590;
    *(uint8_t*)0x7fff001fef7d = t591;
    *(uint8_t*)0x7fff001fef7c = t592;
    *(uint8_t*)0x7fff001fef7b = t593;
    *(uint8_t*)0x7fff001fef7a = t594;
    *(uint8_t*)0x7fff001fef79 = t595;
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
    *(uint8_t*)0x7fff001fefbf = t596;
    *(uint8_t*)0x7fff001fefbe = t597;
    *(uint8_t*)0x7fff001fefbd = t598;
    *(uint8_t*)0x7fff001fefbc = t599;
    *(uint8_t*)0x7fff001fefbb = t600;
    *(uint8_t*)0x7fff001fefba = t601;
    *(uint8_t*)0x7fff001fefb9 = t602;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180406043: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18132c6a6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18132c6b7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807e77cb: push rbp
    *(uint8_t*)0x7fff001fee37 = t596;
    *(uint8_t*)0x7fff001fee36 = t597;
    *(uint8_t*)0x7fff001fee35 = t598;
    *(uint8_t*)0x7fff001fee34 = t599;
    *(uint8_t*)0x7fff001fee33 = t600;
    *(uint8_t*)0x7fff001fee32 = t601;
    *(uint8_t*)0x7fff001fee31 = t602;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807e77da: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1807e77e3: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t603;
    *(uint8_t*)0x7fff001fedc6 = t604;
    *(uint8_t*)0x7fff001fedc5 = t605;
    *(uint8_t*)0x7fff001fedc4 = t606;
    *(uint8_t*)0x7fff001fedc3 = t607;
    *(uint8_t*)0x7fff001fedc2 = t608;
    *(uint8_t*)0x7fff001fedc1 = t609;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1807e77ec: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x1807e783c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xcd04037551c3ef56;

    // 0x1807e784f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdf2dd10d7a537484;

    // 0x1807e7862: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdf2dd10d7a537483;

    // 0x1807e7869: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2923;

    // 0x1807e7889: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t610;
    *(uint8_t*)0x7fff001fed9e = t611;
    *(uint8_t*)0x7fff001fed9d = t612;
    *(uint8_t*)0x7fff001fed9c = t613;
    *(uint8_t*)0x7fff001fed9b = t614;
    *(uint8_t*)0x7fff001fed9a = t615;
    *(uint8_t*)0x7fff001fed99 = t616;
    *(uint64_t*)0x7fff001fed98 = v2967;

    // 0x1807e78a0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t617;
    *(uint8_t*)0x7fff001fee1e = t618;
    *(uint8_t*)0x7fff001fee1d = t619;
    *(uint8_t*)0x7fff001fee1c = t620;
    *(uint8_t*)0x7fff001fee1b = t621;
    *(uint8_t*)0x7fff001fee1a = t622;
    *(uint8_t*)0x7fff001fee19 = t623;
    *(uint64_t*)0x7fff001fee18 = v2982;

    // 0x1807e78ac: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2995;

    // 0x1807e78b8: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3008;

    // 0x1807e78cd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3023;

    // 0x1807e7922: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001fed80 = v3096;

    // 0x1807e794a: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2833;

    // 0x1807e7a8f: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001fed87 = t603;
    *(uint8_t*)0x7fff001fed86 = t604;
    *(uint8_t*)0x7fff001fed85 = t605;
    *(uint8_t*)0x7fff001fed84 = t606;
    *(uint8_t*)0x7fff001fed83 = t607;
    *(uint8_t*)0x7fff001fed82 = t608;
    *(uint8_t*)0x7fff001fed81 = t609;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x1807e7aa9: cmp r10, rcx
    *(bytes<0>*)<sym> = t624;

    // 0x1807e7aaf: and edx, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x1807e7ac1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x80a11bf9737f45c;

    // 0x1807e7b76: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2835;

    // 0x1807e7b80: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3821;

    // 0x1807e7bda: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8e4aaab9ac612ed5;

    // 0x1807e7c10: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3985;

    // 0x1807e7c1e: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4014;

    // 0x1807e7cfd: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4278;

    // 0x1807e7d3a: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fed87 = t626;
    *(uint8_t*)0x7fff001fed86 = t627;
    *(uint8_t*)0x7fff001fed85 = t628;
    *(uint8_t*)0x7fff001fed84 = t629;
    *(uint8_t*)0x7fff001fed83 = t630;
    *(uint8_t*)0x7fff001fed82 = t631;
    *(uint8_t*)0x7fff001fed81 = t632;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x1807e7d3e: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t626;
    *(uint8_t*)0x7fff001fedd6 = t627;
    *(uint8_t*)0x7fff001fedd5 = t628;
    *(uint8_t*)0x7fff001fedd4 = t629;
    *(uint8_t*)0x7fff001fedd3 = t630;
    *(uint8_t*)0x7fff001fedd2 = t631;
    *(uint8_t*)0x7fff001fedd1 = t632;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1807e7d59: cmp r8, rax
    *(bytes<0>*)<sym> = t633;

    // 0x1807e7d6c: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4409;

    // 0x1807e7d9f: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t634;
    *(uint8_t*)0x7fff001fee2e = t635;
    *(uint8_t*)0x7fff001fee2d = t636;
    *(uint8_t*)0x7fff001fee2c = t637;
    *(uint8_t*)0x7fff001fee2b = t638;
    *(uint8_t*)0x7fff001fee2a = t639;
    *(uint8_t*)0x7fff001fee29 = t640;
    *(uint64_t*)0x7fff001fee28 = v4478;

    // 0x1807e7dfd: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1807e7e8f: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4759;

    // 0x1807e7edd: cmp r9, rcx
    *(bytes<0>*)<sym> = t641;

    // 0x1807e7f51: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t642;
    *(uint8_t*)0x7fff001fee26 = t643;
    *(uint8_t*)0x7fff001fee25 = t644;
    *(uint8_t*)0x7fff001fee24 = t645;
    *(uint8_t*)0x7fff001fee23 = t646;
    *(uint8_t*)0x7fff001fee22 = t647;
    *(uint8_t*)0x7fff001fee21 = t648;
    *(uint64_t*)0x7fff001fee20 = v5008;

    // 0x1807e8014: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t649;
    *(uint8_t*)0x7fff001fee46 = t650;
    *(uint8_t*)0x7fff001fee45 = t651;
    *(uint8_t*)0x7fff001fee44 = t652;
    *(uint8_t*)0x7fff001fee43 = t653;
    *(uint8_t*)0x7fff001fee42 = t654;
    *(uint8_t*)0x7fff001fee41 = t655;
    *(uint64_t*)0x7fff001fee40 = v5016;

    // 0x1807e8018: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t656;
    *(uint8_t*)0x7fff001fee7e = t657;
    *(uint8_t*)0x7fff001fee7d = t658;
    *(uint8_t*)0x7fff001fee7c = t659;
    *(uint8_t*)0x7fff001fee7b = t660;
    *(uint8_t*)0x7fff001fee7a = t661;
    *(uint8_t*)0x7fff001fee79 = t662;
    *(uint64_t*)0x7fff001fee78 = v5204;

    // 0x1807e8021: mov edx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x1807e8031: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t664;
    *(uint8_t*)0x7fff001feebe = t665;
    *(uint8_t*)0x7fff001feebd = t666;
    *(uint8_t*)0x7fff001feebc = t667;
    *(uint8_t*)0x7fff001feebb = t668;
    *(uint8_t*)0x7fff001feeba = t669;
    *(uint8_t*)0x7fff001feeb9 = t670;
    *(uint64_t*)0x7fff001feeb8 = v5255;

    // 0x1807e8051: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t671;
    *(uint8_t*)0x7fff001feec6 = t672;
    *(uint8_t*)0x7fff001feec5 = t673;
    *(uint8_t*)0x7fff001feec4 = t674;
    *(uint8_t*)0x7fff001feec3 = t675;
    *(uint8_t*)0x7fff001feec2 = t676;
    *(uint8_t*)0x7fff001feec1 = t677;
    *(uint64_t*)0x7fff001feec0 = v5292;

    // 0x1807e8059: mov edx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x1807e8065: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t679;
    *(uint8_t*)0x7fff001fef0e = t680;
    *(uint8_t*)0x7fff001fef0d = t681;
    *(uint8_t*)0x7fff001fef0c = t682;
    *(uint8_t*)0x7fff001fef0b = t683;
    *(uint8_t*)0x7fff001fef0a = t684;
    *(uint8_t*)0x7fff001fef09 = t685;
    *(uint64_t*)0x7fff001fef08 = v5326;

    // 0x1807e807b: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v5359;

    // 0x1807e80bb: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v5432;

    // 0x1807e810f: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5535;

    // 0x1807e813d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5594;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5772;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001ff018 = 0x480000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t693;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2633;
    *(uint8_t*)0x7fff001ff006 = v2634;
    *(uint8_t*)0x7fff001ff005 = v2635;
    *(uint8_t*)0x7fff001ff004 = v2636;
    *(uint8_t*)0x7fff001ff003 = v2637;
    *(uint8_t*)0x7fff001ff002 = v2638;
    *(uint8_t*)0x7fff001ff001 = v2639;
    *(uint8_t*)0x7fff001ff000 = v2640;
    *(uint8_t*)0x7fff001fefff = v5368;
    *(uint8_t*)0x7fff001feffe = v5369;
    *(uint8_t*)0x7fff001feffd = v5370;
    *(uint8_t*)0x7fff001feffc = v5371;
    *(uint8_t*)0x7fff001feffb = v5372;
    *(uint8_t*)0x7fff001feffa = v5373;
    *(uint8_t*)0x7fff001feff9 = v5374;
    *(uint128_t*)0x7fff001feff8 = v5858;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t694;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2554;
    *(uint8_t*)0x7fff001fefc6 = v2555;
    *(uint8_t*)0x7fff001fefc5 = v2556;
    *(uint8_t*)0x7fff001fefc4 = v2557;
    *(uint8_t*)0x7fff001fefc3 = v2558;
    *(uint8_t*)0x7fff001fefc2 = v2559;
    *(uint8_t*)0x7fff001fefc1 = v2560;
    *(uint8_t*)0x7fff001fefbf = v2535;
    *(uint8_t*)0x7fff001fefbe = v2536;
    *(uint8_t*)0x7fff001fefbd = v2537;
    *(uint8_t*)0x7fff001fefbc = v2538;
    *(uint8_t*)0x7fff001fefbb = v2539;
    *(uint8_t*)0x7fff001fefba = v2540;
    *(uint8_t*)0x7fff001fefb9 = v2541;
    *(uint128_t*)0x7fff001fefb8 = v5979;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2543;
    *(uint8_t*)0x7fff001fefb6 = v2544;
    *(uint8_t*)0x7fff001fefb5 = v2545;
    *(uint8_t*)0x7fff001fefb4 = v2546;
    *(uint8_t*)0x7fff001fefb3 = v2547;
    *(uint8_t*)0x7fff001fefb2 = v2548;
    *(uint8_t*)0x7fff001fefb1 = v2549;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v6010;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2475;
    *(uint8_t*)0x7fff001fef86 = v2476;
    *(uint8_t*)0x7fff001fef85 = v2477;
    *(uint8_t*)0x7fff001fef84 = v2478;
    *(uint8_t*)0x7fff001fef83 = v2479;
    *(uint8_t*)0x7fff001fef82 = v2480;
    *(uint8_t*)0x7fff001fef81 = v2481;
    *(uint8_t*)0x7fff001fef7f = v2464;
    *(uint8_t*)0x7fff001fef7e = v2465;
    *(uint8_t*)0x7fff001fef7d = v2466;
    *(uint8_t*)0x7fff001fef7c = v2467;
    *(uint8_t*)0x7fff001fef7b = v2468;
    *(uint8_t*)0x7fff001fef7a = v2469;
    *(uint8_t*)0x7fff001fef79 = v2470;
    *(uint128_t*)0x7fff001fef78 = v6101;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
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
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t697;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v5335;
    *(uint8_t*)0x7fff001fef56 = v5336;
    *(uint8_t*)0x7fff001fef55 = v5337;
    *(uint8_t*)0x7fff001fef54 = v5338;
    *(uint8_t*)0x7fff001fef53 = v5339;
    *(uint8_t*)0x7fff001fef52 = v5340;
    *(uint8_t*)0x7fff001fef51 = v5341;
    *(uint8_t*)0x7fff001fef4f = v2401;
    *(uint8_t*)0x7fff001fef4e = v2402;
    *(uint8_t*)0x7fff001fef4d = v2403;
    *(uint8_t*)0x7fff001fef4c = v2404;
    *(uint8_t*)0x7fff001fef4b = v2405;
    *(uint8_t*)0x7fff001fef4a = v2406;
    *(uint8_t*)0x7fff001fef49 = v2407;
    *(uint128_t*)0x7fff001fef48 = v6192;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t698;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2376;
    *(uint8_t*)0x7fff001fef46 = v2377;
    *(uint8_t*)0x7fff001fef45 = v2378;
    *(uint8_t*)0x7fff001fef44 = v2379;
    *(uint8_t*)0x7fff001fef43 = v2380;
    *(uint8_t*)0x7fff001fef42 = v2381;
    *(uint8_t*)0x7fff001fef41 = v2382;
    *(uint8_t*)0x7fff001fef3f = v2357;
    *(uint8_t*)0x7fff001fef3e = v2358;
    *(uint8_t*)0x7fff001fef3d = v2359;
    *(uint8_t*)0x7fff001fef3c = v2360;
    *(uint8_t*)0x7fff001fef3b = v2361;
    *(uint8_t*)0x7fff001fef3a = v2362;
    *(uint8_t*)0x7fff001fef39 = v2363;
    *(uint128_t*)0x7fff001fef38 = v6223;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t699;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2365;
    *(uint8_t*)0x7fff001fef36 = v2366;
    *(uint8_t*)0x7fff001fef35 = v2367;
    *(uint8_t*)0x7fff001fef34 = v2368;
    *(uint8_t*)0x7fff001fef33 = v2369;
    *(uint8_t*)0x7fff001fef32 = v2370;
    *(uint8_t*)0x7fff001fef31 = v2371;
    *(uint8_t*)0x7fff001fef2f = v2346;
    *(uint8_t*)0x7fff001fef2e = v2347;
    *(uint8_t*)0x7fff001fef2d = v2348;
    *(uint8_t*)0x7fff001fef2c = v2349;
    *(uint8_t*)0x7fff001fef2b = v2350;
    *(uint8_t*)0x7fff001fef2a = v2351;
    *(uint8_t*)0x7fff001fef29 = v2352;
    *(uint128_t*)0x7fff001fef28 = v6254;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t700;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2316;
    *(uint8_t*)0x7fff001fef16 = v2317;
    *(uint8_t*)0x7fff001fef15 = v2318;
    *(uint8_t*)0x7fff001fef14 = v2319;
    *(uint8_t*)0x7fff001fef13 = v2320;
    *(uint8_t*)0x7fff001fef12 = v2321;
    *(uint8_t*)0x7fff001fef11 = v2322;
    *(uint8_t*)0x7fff001fef0f = v5301;
    *(uint8_t*)0x7fff001fef0e = v5302;
    *(uint8_t*)0x7fff001fef0d = v5303;
    *(uint8_t*)0x7fff001fef0c = v5304;
    *(uint8_t*)0x7fff001fef0b = v5305;
    *(uint8_t*)0x7fff001fef0a = v5306;
    *(uint8_t*)0x7fff001fef09 = v5307;
    *(uint128_t*)0x7fff001fef08 = v6315;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t701;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v5264;
    *(uint8_t*)0x7fff001fef06 = v5265;
    *(uint8_t*)0x7fff001fef05 = v5266;
    *(uint8_t*)0x7fff001fef04 = v5267;
    *(uint8_t*)0x7fff001fef03 = v5268;
    *(uint8_t*)0x7fff001fef02 = v5269;
    *(uint8_t*)0x7fff001fef01 = v5270;
    *(uint8_t*)0x7fff001feeff = v2275;
    *(uint8_t*)0x7fff001feefe = v2276;
    *(uint8_t*)0x7fff001feefd = v2277;
    *(uint8_t*)0x7fff001feefc = v2278;
    *(uint8_t*)0x7fff001feefb = v2279;
    *(uint8_t*)0x7fff001feefa = v2280;
    *(uint8_t*)0x7fff001feef9 = v2281;
    *(uint128_t*)0x7fff001feef8 = v6346;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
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
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x7f;
    *(uint8_t*)0x7fff001feeda = 0xff;
    *(uint8_t*)0x7fff001feed9 = 0xb6;
    *(uint128_t*)0x7fff001feed8 = 0x17fffb669;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t702;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v5226;
    *(uint8_t*)0x7fff001feec6 = v5227;
    *(uint8_t*)0x7fff001feec5 = v5228;
    *(uint8_t*)0x7fff001feec4 = v5229;
    *(uint8_t*)0x7fff001feec3 = v5230;
    *(uint8_t*)0x7fff001feec2 = v5231;
    *(uint8_t*)0x7fff001feec1 = v5232;
    *(uint8_t*)0x7fff001feebf = v2146;
    *(uint8_t*)0x7fff001feebe = v2147;
    *(uint8_t*)0x7fff001feebd = v2148;
    *(uint8_t*)0x7fff001feebc = v2149;
    *(uint8_t*)0x7fff001feebb = v2150;
    *(uint8_t*)0x7fff001feeba = v2151;
    *(uint8_t*)0x7fff001feeb9 = v2152;
    *(uint128_t*)0x7fff001feeb8 = v6467;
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
    *(uint128_t*)0x7fff001fee98 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v2075;
    *(uint8_t*)0x7fff001fee96 = v2076;
    *(uint8_t*)0x7fff001fee95 = v2077;
    *(uint8_t*)0x7fff001fee94 = v2078;
    *(uint8_t*)0x7fff001fee93 = v2079;
    *(uint8_t*)0x7fff001fee92 = v2080;
    *(uint8_t*)0x7fff001fee91 = v2081;
    *(uint8_t*)0x7fff001fee8f = v5215;
    *(uint8_t*)0x7fff001fee8e = v5216;
    *(uint8_t*)0x7fff001fee8d = v5217;
    *(uint8_t*)0x7fff001fee8c = v5218;
    *(uint8_t*)0x7fff001fee8b = v5219;
    *(uint8_t*)0x7fff001fee8a = v5220;
    *(uint8_t*)0x7fff001fee89 = v5221;
    *(uint128_t*)0x7fff001fee88 = v6558;

    // 0x18091c4de: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t704;
    *(uint8_t*)0x7fff001fee8e = t705;
    *(uint8_t*)0x7fff001fee8d = t706;
    *(uint8_t*)0x7fff001fee8c = t707;
    *(uint8_t*)0x7fff001fee8b = t708;
    *(uint8_t*)0x7fff001fee8a = t709;
    *(uint8_t*)0x7fff001fee89 = t710;
    *(uint64_t*)0x7fff001fee88 = v6613;

    // 0x18091c4ef: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t711;
    *(uint8_t*)0x7fff001ff026 = t712;
    *(uint8_t*)0x7fff001ff025 = t713;
    *(uint8_t*)0x7fff001ff024 = t714;
    *(uint8_t*)0x7fff001ff023 = t715;
    *(uint8_t*)0x7fff001ff022 = t716;
    *(uint8_t*)0x7fff001ff021 = t717;
    *(uint64_t*)0x7fff001ff020 = v6634;

    // 0x1807e77cb: push rbp
    *(uint8_t*)0x7fff001fee77 = t718;
    *(uint8_t*)0x7fff001fee76 = t719;
    *(uint8_t*)0x7fff001fee75 = t720;
    *(uint8_t*)0x7fff001fee74 = t721;
    *(uint8_t*)0x7fff001fee73 = t722;
    *(uint8_t*)0x7fff001fee72 = t723;
    *(uint8_t*)0x7fff001fee71 = t724;
    *(uint64_t*)0x7fff001fee70 = v5768;

    // 0x1807e77da: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee47 = t725;
    *(uint8_t*)0x7fff001fee46 = t726;
    *(uint8_t*)0x7fff001fee45 = t727;
    *(uint8_t*)0x7fff001fee44 = t728;
    *(uint8_t*)0x7fff001fee43 = t729;
    *(uint8_t*)0x7fff001fee42 = t730;
    *(uint8_t*)0x7fff001fee41 = t731;
    *(uint64_t*)0x7fff001fee40 = v6695;

    // 0x1807e77e3: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fee07 = t732;
    *(uint8_t*)0x7fff001fee06 = t733;
    *(uint8_t*)0x7fff001fee05 = t734;
    *(uint8_t*)0x7fff001fee04 = t735;
    *(uint8_t*)0x7fff001fee03 = t736;
    *(uint8_t*)0x7fff001fee02 = t737;
    *(uint8_t*)0x7fff001fee01 = t738;
    *(uint64_t*)0x7fff001fee00 = v6708;

    // 0x1807e77ec: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v6721;

    // 0x1807e783c: cmp r15, rdx
    *(bytes<0>*)<sym> = t739;

    // 0x1807e784f: cmp r15, rdx
    *(bytes<0>*)<sym> = t740;

    // 0x1807e7862: cmp r15, rdx
    *(bytes<0>*)<sym> = t741;

    // 0x1807e7869: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6826;

    // 0x1807e7870: mov edx, edi
    *(bytes<0>*)<sym> = t742;

    // 0x1807e7874: movzx edi, dl
    *(bytes<0>*)<sym> = t743;
    *(bytes<0>*)<sym> = t744;

    // 0x1807e7889: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001feddf = t745;
    *(uint8_t*)0x7fff001fedde = t746;
    *(uint8_t*)0x7fff001feddd = t747;
    *(uint8_t*)0x7fff001feddc = t748;
    *(uint8_t*)0x7fff001feddb = t749;
    *(uint8_t*)0x7fff001fedda = t750;
    *(uint8_t*)0x7fff001fedd9 = t751;
    *(uint64_t*)0x7fff001fedd8 = v6873;

    // 0x1807e78a0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = t752;
    *(uint8_t*)0x7fff001fee5e = t753;
    *(uint8_t*)0x7fff001fee5d = t754;
    *(uint8_t*)0x7fff001fee5c = t755;
    *(uint8_t*)0x7fff001fee5b = t756;
    *(uint8_t*)0x7fff001fee5a = t757;
    *(uint8_t*)0x7fff001fee59 = t758;
    *(uint64_t*)0x7fff001fee58 = v6888;

    // 0x1807e78ac: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee57 = t759;
    *(uint8_t*)0x7fff001fee56 = t760;
    *(uint8_t*)0x7fff001fee55 = t761;
    *(uint8_t*)0x7fff001fee54 = t762;
    *(uint8_t*)0x7fff001fee53 = t763;
    *(uint8_t*)0x7fff001fee52 = t764;
    *(uint8_t*)0x7fff001fee51 = t765;
    *(uint64_t*)0x7fff001fee50 = v6901;

    // 0x1807e78b8: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6914;

    // 0x1807e78c9: movzx eax, word ptr [rsi + rax]
    *(bytes<0>*)<sym> = t766;
    *(bytes<0>*)<sym> = t767;

    // 0x1807e78cd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fede7 = t768;
    *(uint8_t*)0x7fff001fede6 = t769;
    *(uint8_t*)0x7fff001fede5 = t770;
    *(uint8_t*)0x7fff001fede4 = t771;
    *(uint8_t*)0x7fff001fede3 = t772;
    *(uint8_t*)0x7fff001fede2 = t773;
    *(uint8_t*)0x7fff001fede1 = t609;
    *(uint64_t*)0x7fff001fede0 = v6931;

    // 0x1807e7922: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x7fff001fedc7 = t774;
    *(uint8_t*)0x7fff001fedc6 = t775;
    *(uint8_t*)0x7fff001fedc5 = t776;
    *(uint8_t*)0x7fff001fedc4 = t777;
    *(uint8_t*)0x7fff001fedc3 = t778;
    *(uint8_t*)0x7fff001fedc2 = t779;
    *(uint8_t*)0x7fff001fedc1 = t780;
    *(uint64_t*)0x7fff001fedc0 = v7004;

    // 0x1807e794a: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v6736;

    // 0x1807e7a8f: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001fedc7 = t732;
    *(uint8_t*)0x7fff001fedc6 = t733;
    *(uint8_t*)0x7fff001fedc5 = t734;
    *(uint8_t*)0x7fff001fedc4 = t735;
    *(uint8_t*)0x7fff001fedc3 = t736;
    *(uint8_t*)0x7fff001fedc2 = t737;
    *(uint8_t*)0x7fff001fedc1 = t738;
    *(uint64_t*)0x7fff001fedc0 = v6708;

    // 0x1807e7aa9: cmp r10, rcx
    *(bytes<0>*)<sym> = t781;

    // 0x1807e7aaf: and edx, ebx
    *(bytes<0>*)<sym> = t782;

    // 0x1807e7ac1: cmp r15, rcx
    *(bytes<0>*)<sym> = t783;

    // 0x1807e7b73: mov ebx, r15d
    *(bytes<0>*)<sym> = t784;

    // 0x1807e7b76: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fee3f = t785;
    *(uint8_t*)0x7fff001fee3e = t786;
    *(uint8_t*)0x7fff001fee3d = t787;
    *(uint8_t*)0x7fff001fee3c = t788;
    *(uint8_t*)0x7fff001fee3b = t789;
    *(uint8_t*)0x7fff001fee3a = t790;
    *(uint8_t*)0x7fff001fee39 = t791;
    *(uint64_t*)0x7fff001fee38 = v6738;

    // 0x1807e7b7a: and ebx, esi
    *(bytes<0>*)<sym> = t792;

    // 0x1807e7b7c: movzx r10d, bl
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x1807e7b80: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedff = t795;
    *(uint8_t*)0x7fff001fedfe = t796;
    *(uint8_t*)0x7fff001fedfd = t797;
    *(uint8_t*)0x7fff001fedfc = t798;
    *(uint8_t*)0x7fff001fedfb = t799;
    *(uint8_t*)0x7fff001fedfa = t800;
    *(uint8_t*)0x7fff001fedf9 = t801;
    *(uint64_t*)0x7fff001fedf8 = v7733;

    // 0x1807e7bda: cmp r11, rcx
    *(bytes<0>*)<sym> = t802;

    // 0x1807e7c09: movzx ecx, sil
    *(bytes<0>*)<sym> = t803;
    *(bytes<0>*)<sym> = t804;

    // 0x1807e7c0d: and r11d, ecx
    *(bytes<0>*)<sym> = t805;

    // 0x1807e7c10: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee4f = t806;
    *(uint8_t*)0x7fff001fee4e = t807;
    *(uint8_t*)0x7fff001fee4d = t808;
    *(uint8_t*)0x7fff001fee4c = t809;
    *(uint8_t*)0x7fff001fee4b = t810;
    *(uint8_t*)0x7fff001fee4a = t811;
    *(uint8_t*)0x7fff001fee49 = t812;
    *(uint64_t*)0x7fff001fee48 = v7900;

    // 0x1807e7c1e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fee27 = t813;
    *(uint8_t*)0x7fff001fee26 = t814;
    *(uint8_t*)0x7fff001fee25 = t815;
    *(uint8_t*)0x7fff001fee24 = t816;
    *(uint8_t*)0x7fff001fee23 = t817;
    *(uint8_t*)0x7fff001fee22 = t818;
    *(uint8_t*)0x7fff001fee21 = t819;
    *(uint64_t*)0x7fff001fee20 = v7929;

    // 0x1807e7ce3: mov ebx, r15d
    *(bytes<0>*)<sym> = t784;

    // 0x1807e7cfa: movzx edi, bl
    *(bytes<0>*)<sym> = t820;
    *(bytes<0>*)<sym> = t821;

    // 0x1807e7cfd: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fee0f = t822;
    *(uint8_t*)0x7fff001fee0e = t823;
    *(uint8_t*)0x7fff001fee0d = t824;
    *(uint8_t*)0x7fff001fee0c = t825;
    *(uint8_t*)0x7fff001fee0b = t826;
    *(uint8_t*)0x7fff001fee0a = t827;
    *(uint8_t*)0x7fff001fee09 = t828;
    *(uint64_t*)0x7fff001fee08 = v8196;

    // 0x1807e7d3a: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fedc7 = t829;
    *(uint8_t*)0x7fff001fedc6 = t830;
    *(uint8_t*)0x7fff001fedc5 = t831;
    *(uint8_t*)0x7fff001fedc4 = t832;
    *(uint8_t*)0x7fff001fedc3 = t833;
    *(uint8_t*)0x7fff001fedc2 = t834;
    *(uint8_t*)0x7fff001fedc1 = t835;
    *(uint64_t*)0x7fff001fedc0 = v6734;

    // 0x1807e7d3e: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fee17 = t829;
    *(uint8_t*)0x7fff001fee16 = t830;
    *(uint8_t*)0x7fff001fee15 = t831;
    *(uint8_t*)0x7fff001fee14 = t832;
    *(uint8_t*)0x7fff001fee13 = t833;
    *(uint8_t*)0x7fff001fee12 = t834;
    *(uint8_t*)0x7fff001fee11 = t835;
    *(uint64_t*)0x7fff001fee10 = v6734;

    // 0x1807e7d59: cmp r8, rax
    *(bytes<0>*)<sym> = t836;

    // 0x1807e7d66: movzx eax, bl
    *(bytes<0>*)<sym> = t837;
    *(bytes<0>*)<sym> = t838;

    // 0x1807e7d69: and r15d, eax
    *(bytes<0>*)<sym> = t839;

    // 0x1807e7d6c: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fee2f = t840;
    *(uint8_t*)0x7fff001fee2e = t841;
    *(uint8_t*)0x7fff001fee2d = t842;
    *(uint8_t*)0x7fff001fee2c = t843;
    *(uint8_t*)0x7fff001fee2b = t844;
    *(uint8_t*)0x7fff001fee2a = t845;
    *(uint8_t*)0x7fff001fee29 = t846;
    *(uint64_t*)0x7fff001fee28 = v8330;

    // 0x1807e7d9f: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee6f = t847;
    *(uint8_t*)0x7fff001fee6e = t848;
    *(uint8_t*)0x7fff001fee6d = t849;
    *(uint8_t*)0x7fff001fee6c = t850;
    *(uint8_t*)0x7fff001fee6b = t851;
    *(uint8_t*)0x7fff001fee6a = t852;
    *(uint8_t*)0x7fff001fee69 = t853;
    *(uint64_t*)0x7fff001fee68 = v8399;

    // 0x1807e7dfd: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v6590;

    // 0x1807e7e6d: mov r9d, r15d
    *(bytes<0>*)<sym> = t854;

    // 0x1807e7e8b: movzx r9d, r9b
    *(bytes<0>*)<sym> = t855;
    *(bytes<0>*)<sym> = t856;

    // 0x1807e7e8f: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fee37 = t857;
    *(uint8_t*)0x7fff001fee36 = t858;
    *(uint8_t*)0x7fff001fee35 = t859;
    *(uint8_t*)0x7fff001fee34 = t860;
    *(uint8_t*)0x7fff001fee33 = t861;
    *(uint8_t*)0x7fff001fee32 = t862;
    *(uint8_t*)0x7fff001fee31 = t863;
    *(uint64_t*)0x7fff001fee30 = v8683;

    // 0x1807e7edd: cmp r9, rcx
    *(bytes<0>*)<sym> = t864;

    // 0x1807e7f06: movzx ecx, r12b
    *(bytes<0>*)<sym> = t865;
    *(bytes<0>*)<sym> = t866;

    // 0x1807e7f0a: and r13d, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x1807e7f51: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee67 = t868;
    *(uint8_t*)0x7fff001fee66 = t869;
    *(uint8_t*)0x7fff001fee65 = t870;
    *(uint8_t*)0x7fff001fee64 = t871;
    *(uint8_t*)0x7fff001fee63 = t872;
    *(uint8_t*)0x7fff001fee62 = t873;
    *(uint8_t*)0x7fff001fee61 = t874;
    *(uint64_t*)0x7fff001fee60 = v8935;

    // 0x1807e7fa2: movzx r15d, cl
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x1807e7fa6: and r15d, 1
    *(bytes<0>*)<sym> = t877;

    // 0x1807e8014: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee8f = t878;
    *(uint8_t*)0x7fff001fee8e = t879;
    *(uint8_t*)0x7fff001fee8d = t880;
    *(uint8_t*)0x7fff001fee8c = t881;
    *(uint8_t*)0x7fff001fee8b = t882;
    *(uint8_t*)0x7fff001fee8a = t883;
    *(uint8_t*)0x7fff001fee89 = t884;
    *(uint64_t*)0x7fff001fee88 = v8943;

    // 0x1807e8018: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001feec7 = t885;
    *(uint8_t*)0x7fff001feec6 = t886;
    *(uint8_t*)0x7fff001feec5 = t887;
    *(uint8_t*)0x7fff001feec4 = t888;
    *(uint8_t*)0x7fff001feec3 = t889;
    *(uint8_t*)0x7fff001feec2 = t890;
    *(uint8_t*)0x7fff001feec1 = t891;
    *(uint64_t*)0x7fff001feec0 = v9134;

    // 0x1807e8021: mov edx, eax
    *(bytes<0>*)<sym> = t892;

    // 0x1807e8031: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001fef07 = t893;
    *(uint8_t*)0x7fff001fef06 = t894;
    *(uint8_t*)0x7fff001fef05 = t895;
    *(uint8_t*)0x7fff001fef04 = t896;
    *(uint8_t*)0x7fff001fef03 = t897;
    *(uint8_t*)0x7fff001fef02 = t898;
    *(uint8_t*)0x7fff001fef01 = t899;
    *(uint64_t*)0x7fff001fef00 = v9185;

    // 0x1807e8051: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fef0f = t900;
    *(uint8_t*)0x7fff001fef0e = t901;
    *(uint8_t*)0x7fff001fef0d = t902;
    *(uint8_t*)0x7fff001fef0c = t903;
    *(uint8_t*)0x7fff001fef0b = t904;
    *(uint8_t*)0x7fff001fef0a = t905;
    *(uint8_t*)0x7fff001fef09 = t906;
    *(uint64_t*)0x7fff001fef08 = v9222;

    // 0x1807e8059: mov edx, esi
    *(bytes<0>*)<sym> = t907;

    // 0x1807e8065: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef57 = t908;
    *(uint8_t*)0x7fff001fef56 = t909;
    *(uint8_t*)0x7fff001fef55 = t910;
    *(uint8_t*)0x7fff001fef54 = t911;
    *(uint8_t*)0x7fff001fef53 = t912;
    *(uint8_t*)0x7fff001fef52 = t913;
    *(uint8_t*)0x7fff001fef51 = t914;
    *(uint64_t*)0x7fff001fef50 = v9256;

    // 0x1807e807b: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefff = t915;
    *(uint8_t*)0x7fff001feffe = t916;
    *(uint8_t*)0x7fff001feffd = t917;
    *(uint8_t*)0x7fff001feffc = t918;
    *(uint8_t*)0x7fff001feffb = t919;
    *(uint8_t*)0x7fff001feffa = t920;
    *(uint8_t*)0x7fff001feff9 = t921;
    *(uint64_t*)0x7fff001feff8 = v9289;

    // 0x1807e80bb: mov qword ptr [r12 + 0x190], rsi
    *(uint8_t*)0x7fff001ff01f = t922;
    *(uint8_t*)0x7fff001ff01e = t923;
    *(uint8_t*)0x7fff001ff01d = t924;
    *(uint8_t*)0x7fff001ff01c = t925;
    *(uint8_t*)0x7fff001ff01b = t926;
    *(uint8_t*)0x7fff001ff01a = t927;
    *(uint8_t*)0x7fff001ff019 = t928;
    *(uint64_t*)0x7fff001ff018 = v9362;

    // 0x1807e810f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff027 = t929;
    *(uint8_t*)0x7fff001ff026 = t930;
    *(uint8_t*)0x7fff001ff025 = t931;
    *(uint8_t*)0x7fff001ff024 = t932;
    *(uint8_t*)0x7fff001ff023 = t933;
    *(uint8_t*)0x7fff001ff022 = t934;
    *(uint8_t*)0x7fff001ff021 = t935;
    *(uint64_t*)0x7fff001ff020 = v9465;

    // 0x1807e813d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff02f = t936;
    *(uint8_t*)0x7fff001ff02e = t937;
    *(uint8_t*)0x7fff001ff02d = t938;
    *(uint8_t*)0x7fff001ff02c = t939;
    *(uint8_t*)0x7fff001ff02b = t940;
    *(uint8_t*)0x7fff001ff02a = t941;
    *(uint8_t*)0x7fff001ff029 = t942;
    *(uint64_t*)0x7fff001ff028 = v9524;

    // 0x18039d658: call 0x180390039
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x80;
    *(uint8_t*)0x7fff001fee82 = 0x39;
    *(uint8_t*)0x7fff001fee81 = 0xd6;
    *(uint64_t*)0x7fff001fee80 = 0x18039d65d;
```
