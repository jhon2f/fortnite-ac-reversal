# Devirtualized pseudocode — chain driver_14046a08a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046a08a` |
| seed | `0xbd41d1e438465394` |
| insns_emulated | `4000` |
| expected_insns | `1331` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x145e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1252 |
| raw mem_writes | 6477 |
| stmts after lifting | 2598 |
| constant-only writes before fold | 1144 |
| constant-only writes after fold  | 1144 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 623 |
| CSE duplicate RHS avoided | 95 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff078
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1460
```

## CSE common sub-expressions

```
    t1 = (v3213 * v3001)
    t2 = zext<?>(v3219)
    t3 = zext<?>(v3222)
    t4 = zext<?>(v3237)
    t5 = zext<?>(v3240)
    t6 = (v3266 >> 0x16)
    t7 = zext<?>(v3275)
    t8 = zext<?>(v3278)
    t9 = concat(0x0, (((~(v3302) & ~(v3306)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3310)
   t11 = (v3313 << 0x16)
   t12 = (v3241 | v3334)
   t13 = zext<?>(v3348)
   t14 = (v3365 >> 0x2c)
   t15 = zext<?>(v3374)
   t16 = concat(0x0, (((~(v3392) & ~(v3396)) == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((v3412 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3416)
   t19 = zext<?>(v3424)
   t20 = zext<?>(v3432)
   t21 = (v3433 << 0x2c)
   t22 = (v3341 & v3448)
   t23 = (v3450 | v3441)
   t24 = -(v3457)
   t25 = (v3550 - v3457)
   t26 = (v3457 + v3546)
   t27 = (v3552 - v3546)
   t28 = zext<?>(v3684)
   t29 = zext<?>(v3693)
   t30 = concat(0x0, (((~(v3719) & ~(v3723)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3727)
   t32 = zext<?>(v3736)
   t33 = zext<?>(v3745)
   t34 = (v3737 << 0x16)
   t35 = (v3694 | v3753)
   t36 = zext<?>(v3776)
   t37 = concat(0x0, (((~(v3794) & ~(v3798)) == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((v3814 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3818)
   t40 = zext<?>(v3826)
   t41 = zext<?>(v3834)
   t42 = (v3760 & v3843)
   t43 = (v3835 << 0x2c)
   t44 = (v3845 | v3852)
   t45 = (v3953 * v3185)
   t46 = zext<?>(v3970)
   t47 = zext<?>(v3975)
   t48 = zext<?>(v3978)
   t49 = zext<?>(v3987)
   t50 = zext<?>(v3998)
   t51 = -(v3859)
   t52 = (v4068 - v3859)
   t53 = (v4070 - v4053)
   t54 = zext<?>(v4121)
   t55 = zext<?>(v4129)
   t56 = zext<?>(v4164)
   t57 = zext<?>(v4190)
   t58 = concat(0x0, (((~(v4214) & ~(v4218)) == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4241)
   t60 = zext<?>(v4270)
   t61 = zext<?>(v4278)
   t62 = zext<?>(v4286)
   t63 = zext<?>(v4294)
   t64 = zext<?>(v4331)
   t65 = zext<?>(v4355)
   t66 = concat(0x0, (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4380)
   t68 = concat(extract<63:8>(v4381), ((v4394 == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, ((((~(v4214) & ~(v4218)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)))
   t70 = concat(0x0, (((((~(v4214) & ~(v4218)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)) | (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0)))
   t71 = concat(extract<63:8>(v4381), 0x0)
   t72 = concat(extract<63:8>(v4332), extract<7:0>(v4331))
   t73 = concat(extract<63:8>(v4332), (extract<7:0>(v4331) + (((((~(v4214) & ~(v4218)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)) | (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0))))
   t74 = zext<?>(v4496)
   t75 = zext<?>(v4499)
   t76 = zext<?>(v4509)
   t77 = zext<?>(v4517)
   t78 = zext<?>(v4525)
   t79 = zext<?>(v4559)
   t80 = zext<?>(v4574)
   t81 = zext<?>(v4582)
   t82 = zext<?>(v4594)
   t83 = concat(0x0, (((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4644)
   t85 = zext<?>(v4655)
   t86 = zext<?>(v4679)
   t87 = zext<?>(v4687)
   t88 = zext<?>(v4695)
   t89 = zext<?>(v4716)
   t90 = zext<?>(v4733)
   t91 = concat(extract<63:8>(v4592), (((~(v4743) & ~(v4747)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4751)
   t93 = concat(extract<63:8>(v4752), ((v4765 == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, ((((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0) & ((v4765 == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, (((((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0) & ((v4765 == 1) ? 0x1 : 0x0)) | (((~(v4743) & ~(v4747)) == 1) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v4592), 0x0)
   t97 = concat(extract<63:8>(v4734), extract<7:0>(v4733))
   t98 = concat(extract<63:8>(v4734), (extract<7:0>(v4733) + (((((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0) & ((v4765 == 1) ? 0x1 : 0x0)) | (((~(v4743) & ~(v4747)) == 1) ? 0x1 : 0x0))))
   t99 = zext<?>(v4864)
  t100 = zext<?>(v4873)
  t101 = zext<?>(v4876)
  t102 = zext<?>(v4884)
  t103 = zext<?>(v4892)
  t104 = zext<?>(v4907)
  t105 = (v5243 + v5241)
  t106 = (v5421 * v3107)
  t107 = (v5581 * v5577)
  t108 = (v5607 * v5579)
  t109 = (v5624 + v5609)
  t110 = (v5662 >> 0x28)
  t111 = (0x10 + v5649)
  t112 = (v5671 & v5673)
  t113 = zext<?>(v5690)
  t114 = (v5691 << 0x28)
  t115 = (v5675 - v5389)
  t116 = (v5706 + v5699)
  t117 = zext<?>(v5750)
  t118 = (v5777 & v5673)
  t119 = (0x10 + v5775)
  t120 = (v5786 & v5673)
  t121 = (v5775 >> 0x28)
  t122 = zext<?>(v5810)
  t123 = (v5811 << 0x28)
  t124 = (v5788 - v5389)
  t125 = (v5826 + v5819)
  t126 = concat(extract<63:8>(v5842), (v5435 >> 0x3))
  t127 = concat(extract<63:8>(v5842), ((v5435 >> 0x3) + 0x4))
  t128 = concat(extract<63:8>(v5859), (v5435 & 0x7))
  t129 = zext<?>(v5868)
  t130 = concat(extract<63:8>(v5859), ((v5435 & 0x7) | extract<7:0>((v5851 * 0x8))))
  t131 = concat(extract<63:8>(v5904), (v5435 >> 0x6))
  t132 = concat(extract<63:8>(v5904), ((v5435 >> 0x6) - zext<?>(v5913)))
  t133 = concat(extract<63:8>(v5842), (((v5435 >> 0x3) + 0x4) & 0x4))
  t134 = concat(extract<63:8>(v5904), (((v5435 >> 0x6) - zext<?>(v5913)) + zext<?>(v5932)))
  t135 = concat(extract<63:8>(v5904), ((((v5435 >> 0x6) - zext<?>(v5913)) + zext<?>(v5932)) << 0x6))
  t136 = concat(extract<63:8>(v5859), (((v5435 & 0x7) | extract<7:0>((v5851 * 0x8))) & 0x3f))
  t137 = concat(extract<63:8>(v5859), ((((v5435 & 0x7) | extract<7:0>((v5851 * 0x8))) & 0x3f) | ((((v5435 >> 0x6) - zext<?>(v5913)) + zext<?>(v5932)) << 0x6)))
  t138 = concat(v5428, v5429, v5430, v5431, v5432, v5433, v5434, v5972)
  t139 = (v6104 - v5530)
  t140 = (v6106 - v6100)
  t141 = (v6311 ^ v6307)
  t142 = (v6313 * v6307)
  t143 = (v6324 >> 0x3c)
  t144 = (v6333 >> 0x20)
  t145 = (v6335 >> (zext<64>(extract<7:0>(v6326)) & 0x3f))
  t146 = (v6351 ^ v6349)
  t147 = (v6355 * v6349)
  t148 = (v6366 >> 0x3c)
  t149 = (v6375 >> 0x20)
  t150 = (v6377 >> (zext<64>(extract<7:0>(v6368)) & 0x3f))
  t151 = (v6342 ^ v6320)
  t152 = (v6391 * v6307)
  t153 = (v6384 ^ v6362)
  t154 = (v6402 * v6349)
  t155 = (v6415 ^ v6413)
  t156 = (v6417 * v6413)
  t157 = (v6428 >> 0x3c)
  t158 = (v6437 >> 0x20)
  t159 = (v6439 >> (zext<64>(extract<7:0>(v6430)) & 0x3f))
  t160 = (v6446 ^ v6424)
  t161 = (v6453 * v6413)
  t162 = (v6460 ^ v6409)
  t163 = (v6473 ^ v6471)
  t164 = (v6475 * v6471)
  t165 = (v6486 >> 0x3c)
  t166 = (v6495 >> 0x20)
  t167 = (v6497 >> (zext<64>(extract<7:0>(v6488)) & 0x3f))
  t168 = (v6511 ^ v6464)
  t169 = (v6504 ^ v6482)
  t170 = (v6520 * v6471)
  t171 = (v6527 ^ v6409)
  t172 = (v6538 ^ v6531)
  t173 = (v6398 ^ v6409)
  t174 = (v6565 + v6547)
  t175 = (v6540 | v6513)
  t176 = concat(0x0, ((v6587 == 1) ? 0x1 : 0x0))
  t177 = (v6593 ^ v6591)
  t178 = (v6595 * v6591)
  t179 = (v6606 >> 0x3c)
  t180 = (v6615 >> 0x20)
  t181 = (v6617 >> (zext<64>(extract<7:0>(v6608)) & 0x3f))
  t182 = (v6624 ^ v6602)
  t183 = (v6631 * v6591)
  t184 = (v6638 ^ v6409)
  t185 = concat(0x0, ((v6657 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6663)
  t187 = (v6686 * v6688)
  t188 = (v6696 ^ v6694)
  t189 = (v6698 * v6694)
  t190 = (v6709 >> 0x3c)
  t191 = (v6718 >> 0x20)
  t192 = (v6720 >> (zext<64>(extract<7:0>(v6711)) & 0x3f))
  t193 = (v6727 ^ v6705)
  t194 = (v6743 ^ v6741)
  t195 = (v6745 * v6741)
  t196 = (v6756 >> 0x3c)
  t197 = (v6765 >> 0x20)
  t198 = (v6767 >> (zext<64>(extract<7:0>(v6758)) & 0x3f))
  t199 = (v6734 * v6694)
  t200 = (v6774 ^ v6752)
  t201 = (v6785 * v6741)
  t202 = (v6792 ^ v6781)
  t203 = (v6805 ^ v6803)
  t204 = (v6807 * v6803)
  t205 = (v6818 >> 0x3c)
  t206 = (v6827 >> 0x20)
  t207 = (v6829 >> (zext<64>(extract<7:0>(v6820)) & 0x3f))
  t208 = (v6843 ^ v6796)
  t209 = (v6836 ^ v6814)
  t210 = (v6852 * v6803)
  t211 = (v6859 ^ v6781)
  t212 = (v6870 ^ v6863)
  t213 = (v6567 * v6671)
  t214 = (v6872 | v6845)
  t215 = concat(0x0, ((v6895 == 1) ? 0x1 : 0x0))
  t216 = (v6901 ^ v6899)
  t217 = (v6903 * v6899)
  t218 = (v6914 >> 0x3c)
  t219 = (v6923 >> 0x20)
  t220 = (v6925 >> (zext<64>(extract<7:0>(v6916)) & 0x3f))
  t221 = (v6932 ^ v6910)
  t222 = (v6939 * v6899)
  t223 = (v6946 ^ v6781)
  t224 = concat(0x0, ((v6965 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6971)
  t226 = (v6994 ^ v6992)
  t227 = (v6996 * v6992)
  t228 = (v7007 >> 0x3c)
  t229 = (v7016 >> 0x20)
  t230 = (v7018 >> (zext<64>(extract<7:0>(v7009)) & 0x3f))
  t231 = (v7025 ^ v7003)
  t232 = (v7032 * v6992)
  t233 = (v7039 ^ v6781)
  t234 = (v7061 - v6879)
  t235 = (v7071 + v7063)
  t236 = (v7073 * v6979)
  t237 = (v7081 + v6879)
  t238 = -(v7450)
  t239 = (v7443 - v7085)
  t240 = (v7477 - v7473)
  t241 = (v7493 + v7485)
  t242 = (v7085 + v7507)
  t243 = (v7509 + v7511)
  t244 = (v7511 + v7085)
  t245 = (v7529 - v7521)
  t246 = (v7543 ^ v7539)
  t247 = (v7545 * v7539)
  t248 = (v7556 >> 0x3c)
  t249 = (v7565 >> 0x20)
  t250 = (v7567 >> (zext<64>(extract<7:0>(v7558)) & 0x3f))
  t251 = (v7574 ^ v7552)
  t252 = (v7590 ^ v7588)
  t253 = (v7592 * v7588)
  t254 = (v7603 >> 0x3c)
  t255 = (v7612 >> 0x20)
  t256 = (v7614 >> (zext<64>(extract<7:0>(v7605)) & 0x3f))
  t257 = (v7581 * v7539)
  t258 = (v7621 ^ v7599)
  t259 = (v7632 * v7588)
  t260 = (v7639 ^ v7628)
  t261 = (v7652 ^ v7650)
  t262 = (v7654 * v7650)
  t263 = (v7665 >> 0x3c)
  t264 = (v7674 >> 0x20)
  t265 = (v7676 >> (zext<64>(extract<7:0>(v7667)) & 0x3f))
  t266 = (v7690 ^ v7643)
  t267 = (v7683 ^ v7661)
  t268 = (v7699 * v7650)
  t269 = (v7706 ^ v7628)
  t270 = (v7717 ^ v7710)
  t271 = (v7719 | v7692)
  t272 = (v7735 ^ v7733)
  t273 = (v7737 * v7733)
  t274 = (v7748 >> 0x3c)
  t275 = (v7757 >> 0x20)
  t276 = (v7759 >> (zext<64>(extract<7:0>(v7750)) & 0x3f))
  t277 = (v7766 ^ v7744)
  t278 = (v7773 * v7733)
  t279 = (v7780 ^ v7628)
  t280 = (v7791 ^ v7784)
  t281 = (v7513 + v7824)
  t282 = (v7793 | v7726)
  t283 = concat(0x0, ((v7848 == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v7852)
  t285 = (v7541 ^ v7860)
  t286 = (v7862 * v7860)
  t287 = (v7873 >> 0x3c)
  t288 = (v7882 >> 0x20)
  t289 = (v7884 >> (zext<64>(extract<7:0>(v7875)) & 0x3f))
  t290 = (v7891 ^ v7869)
  t291 = (v7898 * v7860)
  t292 = (v7905 ^ v7628)
  t293 = (v7909 - v7085)
  t294 = (v7916 - v7473)
  t295 = (v7932 - v7824)
  t296 = (v7948 + v7940)
  t297 = (v7950 * v7853)
  t298 = (v7958 + v7828)
  t299 = (v8002 * v8000)
  t300 = (v8010 ^ v8008)
  t301 = (v8012 * v8008)
  t302 = (v8023 >> 0x3c)
  t303 = (v8032 >> 0x20)
  t304 = (v8034 >> (zext<64>(extract<7:0>(v8025)) & 0x3f))
  t305 = (v7992 + v8004)
  t306 = (v6690 ^ v8056)
  t307 = (v8058 * v8056)
  t308 = (v8069 >> 0x3c)
  t309 = (v8078 >> 0x20)
  t310 = (v8080 >> (zext<64>(extract<7:0>(v8071)) & 0x3f))
  t311 = (v8041 ^ v8019)
  t312 = (v8094 * v8008)
  t313 = (v8087 ^ v8065)
  t314 = (v8105 * v8056)
  t315 = (v8112 ^ v8101)
  t316 = (v8123 ^ v8116)
  t317 = (v8125 + v8132)
  t318 = zext<?>(v8163)
  t319 = (v8171 * v8134)
  t320 = zext<?>(v8177)
  t321 = (v8048 * v6664)
  t322 = zext<?>(v8210)
  t323 = (v8185 + v8000)
  t324 = zext<?>(v8226)
  t325 = (v8173 - v8218)
  t326 = zext<?>(v8261)
  t327 = (v8269 + v8234)
  t328 = zext<?>(v8279)
  t329 = zext<?>(v8287)
  t330 = (v8292 * v8288)
  t331 = (v8271 * v6972)
  t332 = (v8218 + v8298)
  t333 = (v8304 - v8302)
  t334 = (v8294 + v8306)
  t335 = (v8341 >> 0x20)
  t336 = (v8343 + v8306)
  t337 = (v7853 | v7806)
  t338 = (v8365 - v8218)
  t339 = (v8367 + v8377)
  t340 = (v8384 - v8298)
  t341 = (v8350 - v8402)
  t342 = (v8392 - v8402)
  t343 = (v8436 + v8428)
  t344 = (v8402 + v8302)
  t345 = (v8462 + v8454)
  t346 = (v8438 * v8358)
  t347 = (v8464 + v8472)
  t348 = (v8667 - v8669)
  t349 = (v8685 - v8669)
  t350 = (v8703 * v8358)
  t351 = (v8711 + v8695)
  t352 = (v8734 >> 0x28)
  t353 = zext<?>(v8745)
  t354 = zext<?>(v8748)
  t355 = (0xffffffffffffffff + v8339)
  t356 = (v8756 & v8525)
  t357 = concat(0x0, ((v8778 == 0) ? 0x1 : 0x0))
  t358 = zext<?>(v8782)
  t359 = (v8791 & v8525)
  t360 = zext<?>(v8808)
  t361 = zext<?>(v8817)
  t362 = (v8818 << 0x28)
  t363 = (v8793 - v8833)
  t364 = (v8835 + v8826)
  t365 = (v8862 - v8833)
  t366 = (v8864 + v8855)
  t367 = (v8896 + v8894)
  t368 = (v8898 * v8358)
  t369 = (v8906 + v8884)
  t370 = (v8961 & 0xffffffffffffff00)
  t371 = (v8953 + v8963)
  t372 = zext<?>(v8979)
  t373 = (v8970 + v8980)
  t374 = (v9002 * v8358)
  t375 = (v9010 + v8994)
  t376 = (v9044 | v8358)
  t377 = (v9051 | v9035)
  t378 = (v9065 - v8660)
  t379 = (v9067 * v9058)
  t380 = (v9075 + v8660)
  t381 = (v9107 - v9100)
  t382 = (v9117 + v9109)
  t383 = (v9119 * v9058)
  t384 = (v9129 + v9137)
  t385 = (v9169 - v9162)
  t386 = (v9179 + v9171)
  t387 = (v9181 * v9058)
  t388 = (v9191 + v9199)
  t389 = (v9224 * v3172)
  t390 = (v9231 * v9058)
  t391 = (v9235 + v5609)
  t392 = (v9260 * v9262)
  t393 = (v9268 * v9272)
  t394 = (v9280 * v9274)
  t395 = (v9282 + v9264)
  t396 = (v9270 * v9278)
  t397 = (v9274 * v9258)
  t398 = (v9298 + v9294)
  t399 = (v9310 + v9302)
  t400 = (v9312 * v9320)
  t401 = (v9286 + v9322)
  t402 = (v9302 - v9322)
  t403 = (v9342 + v9334)
  t404 = (v9334 + v3055)
  t405 = (v9326 + v9370)
  t406 = (v9354 - v9370)
  t407 = (v9362 - v9370)
  t408 = (v9410 * v8358)
  t409 = (v9418 + v9402)
  t410 = (v9441 + v6547)
  t411 = (v9443 * v9272)
  t412 = (v9455 - v9451)
  t413 = (v9465 + v9457)
  t414 = (v9467 * v9320)
  t415 = (v9475 + v9451)
  t416 = (v9487 - v9479)
  t417 = (v9479 + v2792)
  t418 = (v9505 + v9497)
  t419 = (v9507 + v9515)
  t420 = (v9538 * v9272)
  t421 = (v9544 * v9272)
  t422 = (v9550 + v9546)
  t423 = (v9552 * v9320)
  t424 = (v9546 - v9560)
  t425 = (v9564 - v9572)
  t426 = (v9584 + v9576)
  t427 = (v9606 + v9598)
  t428 = (v9608 * v8358)
  t429 = (v9540 + v3094)
  t430 = (v9620 + v9560)
  t431 = (v9628 + v9572)
  t432 = (v9644 + v9616)
  t433 = (v9660 + v9652)
  t434 = (v9662 + v7962)
  t435 = extract<63:56>(v2048)
  t436 = extract<55:48>(v2048)
  t437 = extract<47:40>(v2048)
  t438 = extract<39:32>(v2048)
  t439 = extract<31:24>(v2048)
  t440 = extract<23:16>(v2048)
  t441 = extract<15:8>(v2048)
  t442 = extract<63:56>(v2050)
  t443 = extract<55:48>(v2050)
  t444 = extract<47:40>(v2050)
  t445 = extract<39:32>(v2050)
  t446 = extract<31:24>(v2050)
  t447 = extract<23:16>(v2050)
  t448 = extract<15:8>(v2050)
  t449 = extract<63:56>(v2054)
  t450 = extract<55:48>(v2054)
  t451 = extract<47:40>(v2054)
  t452 = extract<39:32>(v2054)
  t453 = extract<31:24>(v2054)
  t454 = extract<23:16>(v2054)
  t455 = extract<15:8>(v2054)
  t456 = extract<63:56>(v2058)
  t457 = extract<55:48>(v2058)
  t458 = extract<47:40>(v2058)
  t459 = extract<39:32>(v2058)
  t460 = extract<31:24>(v2058)
  t461 = extract<23:16>(v2058)
  t462 = extract<15:8>(v2058)
  t463 = extract<63:56>(v2056)
  t464 = extract<55:48>(v2056)
  t465 = extract<47:40>(v2056)
  t466 = extract<39:32>(v2056)
  t467 = extract<31:24>(v2056)
  t468 = extract<23:16>(v2056)
  t469 = extract<15:8>(v2056)
  t470 = extract<63:56>(v2051)
  t471 = extract<55:48>(v2051)
  t472 = extract<47:40>(v2051)
  t473 = extract<39:32>(v2051)
  t474 = extract<31:24>(v2051)
  t475 = extract<23:16>(v2051)
  t476 = extract<15:8>(v2051)
  t477 = extract<63:56>(v2053)
  t478 = extract<55:48>(v2053)
  t479 = extract<47:40>(v2053)
  t480 = extract<39:32>(v2053)
  t481 = extract<31:24>(v2053)
  t482 = extract<23:16>(v2053)
  t483 = extract<15:8>(v2053)
  t484 = extract<63:56>(v2055)
  t485 = extract<55:48>(v2055)
  t486 = extract<47:40>(v2055)
  t487 = extract<39:32>(v2055)
  t488 = extract<31:24>(v2055)
  t489 = extract<23:16>(v2055)
  t490 = extract<15:8>(v2055)
  t491 = extract<63:56>(v2057)
  t492 = extract<55:48>(v2057)
  t493 = extract<47:40>(v2057)
  t494 = extract<39:32>(v2057)
  t495 = extract<31:24>(v2057)
  t496 = extract<23:16>(v2057)
  t497 = extract<15:8>(v2057)
  t498 = extract<63:56>(v2403)
  t499 = extract<55:48>(v2403)
  t500 = extract<47:40>(v2403)
  t501 = extract<39:32>(v2403)
  t502 = extract<31:24>(v2403)
  t503 = extract<23:16>(v2403)
  t504 = extract<15:8>(v2403)
  t505 = extract<63:56>(v2059)
  t506 = extract<55:48>(v2059)
  t507 = extract<47:40>(v2059)
  t508 = extract<39:32>(v2059)
  t509 = extract<31:24>(v2059)
  t510 = extract<23:16>(v2059)
  t511 = extract<15:8>(v2059)
  t512 = extract<63:56>(v2049)
  t513 = extract<55:48>(v2049)
  t514 = extract<47:40>(v2049)
  t515 = extract<39:32>(v2049)
  t516 = extract<31:24>(v2049)
  t517 = extract<23:16>(v2049)
  t518 = extract<15:8>(v2049)
  t519 = extract<63:56>(v3001)
  t520 = extract<55:48>(v3001)
  t521 = extract<47:40>(v3001)
  t522 = extract<39:32>(v3001)
  t523 = extract<31:24>(v3001)
  t524 = extract<23:16>(v3001)
  t525 = extract<15:8>(v3001)
  t526 = extract<63:56>(v3030)
  t527 = extract<55:48>(v3030)
  t528 = extract<47:40>(v3030)
  t529 = extract<39:32>(v3030)
  t530 = extract<31:24>(v3030)
  t531 = extract<23:16>(v3030)
  t532 = extract<15:8>(v3030)
  t533 = extract<63:56>(v3068)
  t534 = extract<55:48>(v3068)
  t535 = extract<47:40>(v3068)
  t536 = extract<39:32>(v3068)
  t537 = extract<31:24>(v3068)
  t538 = extract<23:16>(v3068)
  t539 = extract<15:8>(v3068)
  t540 = extract<63:56>(v3081)
  t541 = extract<55:48>(v3081)
  t542 = extract<47:40>(v3081)
  t543 = extract<39:32>(v3081)
  t544 = extract<31:24>(v3081)
  t545 = extract<23:16>(v3081)
  t546 = extract<15:8>(v3081)
  t547 = extract<63:56>(v3107)
  t548 = extract<55:48>(v3107)
  t549 = extract<47:40>(v3107)
  t550 = extract<39:32>(v3107)
  t551 = extract<31:24>(v3107)
  t552 = extract<23:16>(v3107)
  t553 = extract<15:8>(v3107)
  t554 = extract<63:56>(v3133)
  t555 = extract<55:48>(v3133)
  t556 = extract<47:40>(v3133)
  t557 = extract<39:32>(v3133)
  t558 = extract<31:24>(v3133)
  t559 = extract<23:16>(v3133)
  t560 = extract<15:8>(v3133)
  t561 = extract<63:56>(v3146)
  t562 = extract<55:48>(v3146)
  t563 = extract<47:40>(v3146)
  t564 = extract<39:32>(v3146)
  t565 = extract<31:24>(v3146)
  t566 = extract<23:16>(v3146)
  t567 = extract<15:8>(v3146)
  t568 = extract<63:56>(v3159)
  t569 = extract<55:48>(v3159)
  t570 = extract<47:40>(v3159)
  t571 = extract<39:32>(v3159)
  t572 = extract<31:24>(v3159)
  t573 = extract<23:16>(v3159)
  t574 = extract<15:8>(v3159)
  t575 = extract<63:56>(v3172)
  t576 = extract<55:48>(v3172)
  t577 = extract<47:40>(v3172)
  t578 = extract<39:32>(v3172)
  t579 = extract<31:24>(v3172)
  t580 = extract<23:16>(v3172)
  t581 = extract<15:8>(v3172)
  t582 = extract<63:56>(v3185)
  t583 = extract<55:48>(v3185)
  t584 = extract<47:40>(v3185)
  t585 = extract<39:32>(v3185)
  t586 = extract<31:24>(v3185)
  t587 = extract<23:16>(v3185)
  t588 = extract<15:8>(v3185)
  t589 = extract<31:0>(v3215)
  t590 = (v3219 & 0x3ffffc)
  t591 = extract<31:24>(v3222)
  t592 = extract<23:16>(v3222)
  t593 = extract<15:8>(v3222)
  t594 = (v3237 & 0x3fffff)
  t595 = extract<31:0>(v3268)
  t596 = (v3275 & 0x3fffff)
  t597 = extract<31:24>(v3278)
  t598 = extract<23:16>(v3278)
  t599 = extract<15:8>(v3278)
  t600 = -(v3240)
  t601 = extract<31:0>((v3308 + v3268))
  t602 = (v3310 & 0x3fffff)
  t603 = extract<31:0>(v3367)
  t604 = -(v3348)
  t605 = (extract<31:0>(v3414) & extract<31:0>(v3308))
  t606 = (v3416 | extract<31:0>(v3398))
  t607 = (v3424 + v3374)
  t608 = (v3684 & 0x3fffff)
  t609 = (v3222 - v3693)
  t610 = extract<31:0>(v3725)
  t611 = (extract<31:0>(v3268) + v3727)
  t612 = (0x3fffff & v3736)
  t613 = (v3278 - v3745)
  t614 = (v3727 & 0x3fffff)
  t615 = (extract<31:0>(v3816) & extract<31:0>(v3725))
  t616 = (v3818 | extract<31:0>(v3800))
  t617 = (v3826 + v3776)
  t618 = extract<63:56>(v3955)
  t619 = extract<55:48>(v3955)
  t620 = extract<47:40>(v3955)
  t621 = extract<39:32>(v3955)
  t622 = extract<31:24>(v3955)
  t623 = extract<23:16>(v3955)
  t624 = extract<15:8>(v3955)
  t625 = (0x2f70466f * extract<31:0>(v3955))
  t626 = extract<31:0>((v3931 + v3971))
  t627 = (v3975 + 0xeb5d4760)
  t628 = (0xc5c98749 + v3970)
  t629 = (v3987 + 0xeb5d4760)
  t630 = extract<63:56>(v3859)
  t631 = extract<55:48>(v3859)
  t632 = extract<47:40>(v3859)
  t633 = extract<39:32>(v3859)
  t634 = extract<31:24>(v3859)
  t635 = extract<23:16>(v3859)
  t636 = extract<15:8>(v3859)
  t637 = extract<63:56>(v4053)
  t638 = extract<55:48>(v4053)
  t639 = extract<47:40>(v4053)
  t640 = extract<39:32>(v4053)
  t641 = extract<31:24>(v4053)
  t642 = extract<23:16>(v4053)
  t643 = extract<15:8>(v4053)
  t644 = extract<63:56>(v4086)
  t645 = extract<55:48>(v4086)
  t646 = extract<47:40>(v4086)
  t647 = extract<39:32>(v4086)
  t648 = extract<31:24>(v4086)
  t649 = extract<23:16>(v4086)
  t650 = extract<15:8>(v4086)
  t651 = (v3998 & 0x1fff)
  t652 = (v3978 >> 0xd)
  t653 = (v3978 >> 0xc)
  t654 = -(extract<15:0>(v4121))
  t655 = (v4164 + extract<31:0>(v4220))
  t656 = (v4241 << 0xd)
  t657 = (v4270 | v4129)
  t658 = (v4241 & 0x1fff)
  t659 = extract<63:56>(v3979)
  t660 = extract<55:48>(v3979)
  t661 = extract<47:40>(v3979)
  t662 = extract<39:32>(v3979)
  t663 = extract<31:24>(v3978)
  t664 = extract<23:16>(v3978)
  t665 = extract<15:8>(v3978)
  t666 = (v3978 >> 0x1a)
  t667 = (v3978 >> 0x19)
  t668 = -(extract<15:0>(v4286))
  t669 = (v4380 & 0x1fff)
  t670 = (extract<7:0>(v4331) + (((((~(v4214) & ~(v4218)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)) | (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0)))
  t671 = zext<?>(v4495)
  t672 = (v4496 << 0x1a)
  t673 = (v4278 & 0x3ffffff)
  t674 = (v4509 | v4499)
  t675 = (extract<31:0>(v3001) * 0xd858a50d)
  t676 = (v4525 >> 0xc)
  t677 = (v4525 & 0x1fff)
  t678 = (v4525 >> 0xd)
  t679 = -(extract<15:0>(v4574))
  t680 = (v4594 + extract<31:0>(v4625))
  t681 = (v4644 & 0x1fff)
  t682 = (0x1fff & v4644)
  t683 = (v4644 << 0xd)
  t684 = (v4687 | v4582)
  t685 = extract<63:56>(v4592)
  t686 = extract<55:48>(v4592)
  t687 = extract<47:40>(v4592)
  t688 = extract<39:32>(v4592)
  t689 = extract<31:24>(v4525)
  t690 = extract<23:16>(v4525)
  t691 = extract<15:8>(v4525)
  t692 = (v4525 >> 0x19)
  t693 = (v4525 >> 0x1a)
  t694 = -(extract<15:0>(v4655))
  t695 = (v4751 & 0x1fff)
  t696 = (v4695 & 0x3ffffff)
  t697 = (extract<7:0>(v4733) + (((((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0) & ((v4765 == 1) ? 0x1 : 0x0)) | (((~(v4743) & ~(v4747)) == 1) ? 0x1 : 0x0)))
  t698 = zext<?>(v4872)
  t699 = (v4873 << 0x1a)
  t700 = (v4864 | v4876)
  t701 = (v4884 - v4517)
  t702 = (v4892 + v4517)
  t703 = extract<31:24>(v4907)
  t704 = extract<23:16>(v4907)
  t705 = extract<15:8>(v4907)
  t706 = extract<63:56>(v5423)
  t707 = extract<55:48>(v5423)
  t708 = extract<47:40>(v5423)
  t709 = extract<39:32>(v5423)
  t710 = extract<31:24>(v5423)
  t711 = extract<23:16>(v5423)
  t712 = extract<15:8>(v5423)
  t713 = extract<63:56>(v5609)
  t714 = extract<55:48>(v5609)
  t715 = extract<47:40>(v5609)
  t716 = extract<39:32>(v5609)
  t717 = extract<31:24>(v5609)
  t718 = extract<23:16>(v5609)
  t719 = extract<15:8>(v5609)
  t720 = extract<63:56>(v5630)
  t721 = extract<55:48>(v5630)
  t722 = extract<47:40>(v5630)
  t723 = extract<39:32>(v5630)
  t724 = extract<31:24>(v5630)
  t725 = extract<23:16>(v5630)
  t726 = extract<15:8>(v5630)
  t727 = extract<63:56>(v5649)
  t728 = extract<55:48>(v5649)
  t729 = extract<47:40>(v5649)
  t730 = extract<39:32>(v5649)
  t731 = extract<31:24>(v5649)
  t732 = extract<23:16>(v5649)
  t733 = extract<15:8>(v5649)
  t734 = (v5675 - 0x10)
  t735 = (extract<31:0>(v5664) + zext<?>(v5684))
  t736 = zext<?>(v5435)
  t737 = (v5788 - v5779)
  t738 = (extract<31:0>(v5795) + zext<?>(v5804))
  t739 = extract<31:0>((v5851 * 0x8))
  t740 = ((((v5435 >> 0x3) + 0x4) & 0x4) - 0x1)
  t741 = ((((v5435 & 0x7) | extract<7:0>((v5851 * 0x8))) & 0x3f) | ((((v5435 >> 0x6) - zext<?>(v5913)) + zext<?>(v5932)) << 0x6))
  t742 = extract<63:56>(v6547)
  t743 = extract<55:48>(v6547)
  t744 = extract<47:40>(v6547)
  t745 = extract<39:32>(v6547)
  t746 = extract<31:24>(v6547)
  t747 = extract<23:16>(v6547)
  t748 = extract<15:8>(v6547)
  t749 = (v6642 - v6649)
  t750 = (extract<31:0>(v6661) & extract<31:0>(v6589))
  t751 = extract<63:56>(v6664)
  t752 = extract<55:48>(v6664)
  t753 = extract<47:40>(v6664)
  t754 = extract<39:32>(v6664)
  t755 = extract<31:24>(v6663)
  t756 = extract<23:16>(v6663)
  t757 = extract<15:8>(v6663)
  t758 = (v6950 - v6957)
  t759 = (extract<31:0>(v6969) & extract<31:0>(v6897))
  t760 = extract<63:56>(v6972)
  t761 = extract<55:48>(v6972)
  t762 = extract<47:40>(v6972)
  t763 = extract<39:32>(v6972)
  t764 = extract<31:24>(v6971)
  t765 = extract<23:16>(v6971)
  t766 = extract<15:8>(v6971)
  t767 = extract<63:56>(v7043)
  t768 = extract<55:48>(v7043)
  t769 = extract<47:40>(v7043)
  t770 = extract<39:32>(v7043)
  t771 = extract<31:24>(v7043)
  t772 = extract<23:16>(v7043)
  t773 = extract<15:8>(v7043)
  t774 = (extract<31:0>(v7850) & 0x1)
  t775 = extract<63:56>(v7962)
  t776 = extract<55:48>(v7962)
  t777 = extract<47:40>(v7962)
  t778 = extract<39:32>(v7962)
  t779 = extract<31:24>(v7962)
  t780 = extract<23:16>(v7962)
  t781 = extract<15:8>(v7962)
  t782 = (v4525 << 0x1d)
  t783 = (v8163 ^ v4525)
  t784 = (v8177 >> 0x1)
  t785 = (v8210 ^ v8177)
  t786 = (v8226 << 0x15)
  t787 = (v8261 ^ v8226)
  t788 = extract<63:56>(v8605)
  t789 = extract<55:48>(v8605)
  t790 = extract<47:40>(v8605)
  t791 = extract<39:32>(v8605)
  t792 = extract<31:24>(v8605)
  t793 = extract<23:16>(v8605)
  t794 = extract<15:8>(v8605)
  t795 = extract<63:56>(v8476)
  t796 = extract<55:48>(v8476)
  t797 = extract<47:40>(v8476)
  t798 = extract<39:32>(v8476)
  t799 = extract<31:24>(v8476)
  t800 = extract<23:16>(v8476)
  t801 = extract<15:8>(v8476)
  t802 = extract<63:56>(v8715)
  t803 = extract<55:48>(v8715)
  t804 = extract<47:40>(v8715)
  t805 = extract<39:32>(v8715)
  t806 = extract<31:24>(v8715)
  t807 = extract<23:16>(v8715)
  t808 = extract<15:8>(v8715)
  t809 = extract<31:0>(v8736)
  t810 = (v8745 | 0xff)
  t811 = (v8758 - v8525)
  t812 = (extract<31:0>(v8780) + extract<31:0>(v8736))
  t813 = (v8758 - v8793)
  t814 = (v8782 - (v8748 + zext<?>(v8802)))
  t815 = (v8808 + 0xff)
  t816 = extract<63:56>(v8910)
  t817 = extract<55:48>(v8910)
  t818 = extract<47:40>(v8910)
  t819 = extract<39:32>(v8910)
  t820 = extract<31:24>(v8910)
  t821 = extract<23:16>(v8910)
  t822 = extract<15:8>(v8910)
  t823 = zext<?>(v8978)
  t824 = extract<63:56>(v9014)
  t825 = extract<55:48>(v9014)
  t826 = extract<47:40>(v9014)
  t827 = extract<39:32>(v9014)
  t828 = extract<31:24>(v9014)
  t829 = extract<23:16>(v9014)
  t830 = extract<15:8>(v9014)
  t831 = extract<63:56>(v9079)
  t832 = extract<55:48>(v9079)
  t833 = extract<47:40>(v9079)
  t834 = extract<39:32>(v9079)
  t835 = extract<31:24>(v9079)
  t836 = extract<23:16>(v9079)
  t837 = extract<15:8>(v9079)
  t838 = extract<63:56>(v9141)
  t839 = extract<55:48>(v9141)
  t840 = extract<47:40>(v9141)
  t841 = extract<39:32>(v9141)
  t842 = extract<31:24>(v9141)
  t843 = extract<23:16>(v9141)
  t844 = extract<15:8>(v9141)
  t845 = extract<63:56>(v9203)
  t846 = extract<55:48>(v9203)
  t847 = extract<47:40>(v9203)
  t848 = extract<39:32>(v9203)
  t849 = extract<31:24>(v9203)
  t850 = extract<23:16>(v9203)
  t851 = extract<15:8>(v9203)
  t852 = extract<63:56>(v9239)
  t853 = extract<55:48>(v9239)
  t854 = extract<47:40>(v9239)
  t855 = extract<39:32>(v9239)
  t856 = extract<31:24>(v9239)
  t857 = extract<23:16>(v9239)
  t858 = extract<15:8>(v9239)
  t859 = extract<63:56>(v9422)
  t860 = extract<55:48>(v9422)
  t861 = extract<47:40>(v9422)
  t862 = extract<39:32>(v9422)
  t863 = extract<31:24>(v9422)
  t864 = extract<23:16>(v9422)
  t865 = extract<15:8>(v9422)
  t866 = extract<63:56>(v9519)
  t867 = extract<55:48>(v9519)
  t868 = extract<47:40>(v9519)
  t869 = extract<39:32>(v9519)
  t870 = extract<31:24>(v9519)
  t871 = extract<23:16>(v9519)
  t872 = extract<15:8>(v9519)
  t873 = extract<7:0>(v9738)
  t874 = (0x2 * extract<7:0>(v9738))
  t875 = (0x3 * extract<7:0>(v9738))
  t876 = (0x4 * extract<7:0>(v9738))
  t877 = (0x5 * extract<7:0>(v9738))
  t878 = (0x6 * extract<7:0>(v9738))
  t879 = (0x7 * extract<7:0>(v9738))
  t880 = (0x8 * extract<7:0>(v9738))
  t881 = (0x9 * extract<7:0>(v9738))
  t882 = (0xa * extract<7:0>(v9738))
  t883 = (0xb * extract<7:0>(v9738))
  t884 = (0xc * extract<7:0>(v9738))
  t885 = (0xd * extract<7:0>(v9738))
  t886 = (0xe * extract<7:0>(v9738))
  t887 = (0xf * extract<7:0>(v9738))
  t888 = (0x10 * extract<7:0>(v9738))
  t889 = (0x11 * extract<7:0>(v9738))
  t890 = (0x12 * extract<7:0>(v9738))
  t891 = (0x13 * extract<7:0>(v9738))
  t892 = (0x14 * extract<7:0>(v9738))
  t893 = (0x15 * extract<7:0>(v9738))
  t894 = (0x16 * extract<7:0>(v9738))
  t895 = (0x17 * extract<7:0>(v9738))
  t896 = (0x18 * extract<7:0>(v9738))
  t897 = (0x19 * extract<7:0>(v9738))
  t898 = (0x1a * extract<7:0>(v9738))
  t899 = (0x1b * extract<7:0>(v9738))
  t900 = (0x1c * extract<7:0>(v9738))
  t901 = (0x1d * extract<7:0>(v9738))
  t902 = (0x1e * extract<7:0>(v9738))
  t903 = (0x1f * extract<7:0>(v9738))
  t904 = (0x20 * extract<7:0>(v9738))
  t905 = (0x21 * extract<7:0>(v9738))
  t906 = (0x22 * extract<7:0>(v9738))
  t907 = (0x23 * extract<7:0>(v9738))
  t908 = (0x24 * extract<7:0>(v9738))
  t909 = (0x25 * extract<7:0>(v9738))
  t910 = (0x26 * extract<7:0>(v9738))
  t911 = (0x27 * extract<7:0>(v9738))
  t912 = (0x28 * extract<7:0>(v9738))
  t913 = (0x29 * extract<7:0>(v9738))
  t914 = (0x2a * extract<7:0>(v9738))
  t915 = (0x2b * extract<7:0>(v9738))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140176974: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140579cfc: mov rbp, rsp
    rbp = v2770;

    // 0x140579d06: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140579d11: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140579d57: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140579d84: imul rdx, rsi
    rdx = v2919;

    // 0x140579d9b: mov r9, rsi
    r9 = v2948;

    // 0x140579daf: mov rcx, rsi
    rcx = v2965;

    // 0x140579dc5: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x140579dd7: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140579de3: imul rdi, r9
    rdi = v2993;

    // 0x140579df6: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140579e02: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140579e0e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140579e1d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140579e2c: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140579e3b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140579e4a: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140579e59: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140579e68: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140579e77: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140579ea9: imul r9, r10
    r9 = t1;

    // 0x140579ead: mov ecx, r9d
    rcx = t2;

    // 0x140579eb0: and ecx, 0x3ffffc
    rcx = t3;

    // 0x140579eb9: lea r8d, [rax + r9]
    r8 = t4;

    // 0x140579ebd: and r8d, edx
    r8 = t5;

    // 0x140579ec0: mov r15, rax
    r15 = v3200;

    // 0x140579ecd: mov r10, r9
    r10 = v3215;

    // 0x140579ed0: shr r10, 0x16
    r10 = t6;

    // 0x140579ed4: mov ecx, r10d
    rcx = t7;

    // 0x140579ed7: and ecx, edx
    rcx = t8;

    // 0x140579ee1: seta dil
    rdi = t9;

    // 0x140579ee5: lea r14d, [rdi + r10]
    r14 = t10;

    // 0x140579ee9: add r15d, r14d
    r15 = t10;

    // 0x140579ef3: mov r12d, r15d
    r12 = t10;

    // 0x140579ef6: shl r15, 0x16
    r15 = t11;

    // 0x140579efa: or r8, r15
    r8 = t12;

    // 0x140579efd: and r12d, edx
    r12 = t13;

    // 0x140579f00: mov r15, rax
    r15 = v3200;

    // 0x140579f07: mov r13, r9
    r13 = v3215;

    // 0x140579f0a: shr r13, 0x2c
    r13 = t14;

    // 0x140579f0e: add r15d, r13d
    r15 = t15;

    // 0x140579f16: seta cl
    rcx = t16;

    // 0x140579f23: sete r11b
    r11 = t17;

    // 0x140579f27: and r11d, edi
    r11 = t18;

    // 0x140579f2a: or r11d, ecx
    r11 = t19;

    // 0x140579f2d: add r11d, r15d
    r11 = t20;

    // 0x140579f30: shl r11, 0x2c
    r11 = t21;

    // 0x140579f3e: and r8, rcx
    r8 = t22;

    // 0x140579f41: or r8, r11
    r8 = t23;

    // 0x140579f74: mov rdi, r11
    rdi = v3466;

    // 0x140579f84: or rax, r15
    rax = v3483;

    // 0x140579f87: sub rax, r8
    rax = t24;

    // 0x140579f8a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2863;

    // 0x140579f8e: imul rax, rbx
    rax = v3536;

    // 0x140579f99: sub rcx, r8
    rcx = t25;

    // 0x140579f9c: add r8, rax
    r8 = t26;

    // 0x140579f9f: sub rcx, rax
    rcx = t27;

    // 0x140579fa2: mov r15, qword ptr [rbp - 0x90]
    r15 = v2948;

    // 0x140579fa9: imul rcx, r15
    rcx = v3568;

    // 0x140579fbb: mov r8, qword ptr [rbp - 0x28]
    r8 = v2805;

    // 0x140579fdf: imul r8, rbx
    r8 = v3614;

    // 0x140579ffd: imul rcx, r15
    rcx = v3644;

    // 0x14057a012: add r9d, r8d
    r9 = t28;

    // 0x14057a015: and r9d, edx
    r9 = t29;

    // 0x14057a018: mov rsi, r8
    rsi = v3682;

    // 0x14057a025: seta al
    rax = t30;

    // 0x14057a028: add esi, eax
    rsi = t31;

    // 0x14057a02a: add r10d, esi
    r10 = t32;

    // 0x14057a02d: and edx, r10d
    rdx = t33;

    // 0x14057a030: shl r10, 0x16
    r10 = t34;

    // 0x14057a034: or r9, r10
    r9 = t35;

    // 0x14057a037: mov rcx, r8
    rcx = v3682;

    // 0x14057a03e: add ecx, r13d
    rcx = t36;

    // 0x14057a046: seta bl
    rbx = t37;

    // 0x14057a051: sete dl
    rdx = t38;

    // 0x14057a054: and edx, eax
    rdx = t39;

    // 0x14057a056: or edx, ebx
    rdx = t40;

    // 0x14057a058: add edx, ecx
    rdx = t41;

    // 0x14057a064: and r9, rax
    r9 = t42;

    // 0x14057a067: shl rdx, 0x2c
    rdx = t43;

    // 0x14057a06b: or r9, rdx
    r9 = t44;

    // 0x14057a06e: mov rax, r8
    rax = v3682;

    // 0x14057a074: add r11, r8
    r11 = v3682;

    // 0x14057a088: or r8, r11
    r8 = v3883;

    // 0x14057a08b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x14057a0ac: imul rdx, qword ptr [rbp - 0xd8]
    rdx = t45;

    // 0x14057a0bb: imul ecx, edx
    rcx = t46;

    // 0x14057a0be: lea esi, [rax + rcx]
    rsi = t47;

    // 0x14057a0c1: add esi, 0xeb5d4760
    rsi = t48;

    // 0x14057a0c7: add eax, ecx
    rax = t49;

    // 0x14057a0c9: lea r10d, [r12 + rax]
    r10 = t49;

    // 0x14057a0cd: add r10d, 0xeb5d4760
    r10 = t50;

    // 0x14057a0d4: mov ecx, esi
    rcx = t48;

    // 0x14057a0db: mov eax, r10d
    rax = t50;

    // 0x14057a0de: sub r10d, ecx
    r10 = t50;

    // 0x14057a0e5: sub r8, r9
    r8 = t51;

    // 0x14057a0e8: imul r8, qword ptr [rbp - 0x20]
    r8 = v4045;

    // 0x14057a0f8: sub rcx, r9
    rcx = t52;

    // 0x14057a0fb: sub rcx, r8
    rcx = t53;

    // 0x14057a0fe: imul rcx, r15
    rcx = v4078;

    // 0x14057a117: and eax, r15d
    rax = t54;

    // 0x14057a11a: and r10d, r15d
    r10 = t55;

    // 0x14057a12e: mov edi, esi
    rdi = t48;

    // 0x14057a130: shr edi, 0xd
    rdi = t56;

    // 0x14057a13f: mov edx, esi
    rdx = t48;

    // 0x14057a141: shr edx, 0xc
    rdx = t57;

    // 0x14057a14c: seta r13b
    r13 = t58;

    // 0x14057a159: lea ebx, [rdi + r14]
    rbx = t56;

    // 0x14057a15d: add ebx, r13d
    rbx = t59;

    // 0x14057a160: mov r8d, ebx
    r8 = t59;

    // 0x14057a163: sub ebx, edx
    rbx = t59;

    // 0x14057a165: sub ebx, ecx
    rbx = t59;

    // 0x14057a167: mov r9d, ebx
    r9 = t59;

    // 0x14057a16a: shl ebx, 0xd
    rbx = t60;

    // 0x14057a16d: or ebx, r10d
    rbx = t61;

    // 0x14057a170: and r8d, r15d
    r8 = t62;

    // 0x14057a173: and r9d, r15d
    r9 = t63;

    // 0x14057a186: mov eax, esi
    rax = t48;

    // 0x14057a188: shr eax, 0x1a
    rax = t64;

    // 0x14057a196: shr esi, 0x19
    rsi = t65;

    // 0x14057a1a0: seta r10b
    r10 = t66;

    // 0x14057a1a4: add edi, r13d
    rdi = t67;

    // 0x14057a1ad: sete dil
    rdi = t68;

    // 0x14057a1b1: and r13b, dil
    r13 = t69;

    // 0x14057a1b4: or r13b, r10b
    r13 = t70;

    // 0x14057a1bb: seta dil
    rdi = t71;

    // 0x14057a1d8: add al, r10b
    rax = t72;

    // 0x14057a1db: add al, r13b
    rax = t73;

    // 0x14057a1de: sub al, cl
    rax = t73;

    // 0x14057a1e0: movzx eax, al
    rax = t74;

    // 0x14057a1e3: shl eax, 0x1a
    rax = t75;

    // 0x14057a1ec: and ebx, r13d
    rbx = t76;

    // 0x14057a1ef: or ebx, eax
    rbx = t77;

    // 0x14057a1f1: imul eax, dword ptr [rbp - 0xa0], 0xd858a50d
    rax = t78;

    // 0x14057a1fb: lea esi, [r12 + rax]
    rsi = t78;

    // 0x14057a205: mov edx, esi
    rdx = t78;

    // 0x14057a207: sub esi, r12d
    rsi = t78;

    // 0x14057a20a: mov ecx, eax
    rcx = t78;

    // 0x14057a20c: shr ecx, 0xc
    rcx = t79;

    // 0x14057a215: and edx, r15d
    rdx = t80;

    // 0x14057a218: and esi, r15d
    rsi = t81;

    // 0x14057a21b: mov r9d, eax
    r9 = t78;

    // 0x14057a21e: mov r8, rax
    r8 = v4526;

    // 0x14057a221: shr r9d, 0xd
    r9 = t82;

    // 0x14057a225: add r14d, r9d
    r14 = t82;

    // 0x14057a22e: seta al
    rax = t83;

    // 0x14057a23a: add r14d, eax
    r14 = t84;

    // 0x14057a23d: mov r11d, r14d
    r11 = t84;

    // 0x14057a240: and r11d, r15d
    r11 = t85;

    // 0x14057a243: sub r14d, ecx
    r14 = t84;

    // 0x14057a246: sub r14d, edi
    r14 = t84;

    // 0x14057a249: and r15d, r14d
    r15 = t86;

    // 0x14057a24c: shl r14d, 0xd
    r14 = t87;

    // 0x14057a250: or r14d, esi
    r14 = t88;

    // 0x14057a25a: mov esi, r8d
    rsi = t78;

    // 0x14057a25d: shr esi, 0x19
    rsi = t89;

    // 0x14057a263: mov edx, r8d
    rdx = t78;

    // 0x14057a266: shr edx, 0x1a
    rdx = t90;

    // 0x14057a26e: seta r8b
    r8 = t91;

    // 0x14057a272: add r9d, eax
    r9 = t92;

    // 0x14057a27c: sete r9b
    r9 = t93;

    // 0x14057a280: and al, r9b
    rax = t94;

    // 0x14057a283: or al, r8b
    rax = t95;

    // 0x14057a28a: seta r8b
    r8 = t96;

    // 0x14057a2a4: add dl, r10b
    rdx = t97;

    // 0x14057a2a7: add dl, al
    rdx = t98;

    // 0x14057a2a9: sub dl, dil
    rdx = t98;

    // 0x14057a2ac: and r14d, r13d
    r14 = t99;

    // 0x14057a2af: movzx eax, dl
    rax = t100;

    // 0x14057a2b2: shl eax, 0x1a
    rax = t101;

    // 0x14057a2b5: or r14d, eax
    r14 = t102;

    // 0x14057a2b8: sub r14d, ebx
    r14 = t103;

    // 0x14057a2bb: mov r12, qword ptr [rbp - 0x20]
    r12 = v2863;

    // 0x14057a2bf: imul r14d, r12d
    r14 = t103;

    // 0x14057a2c3: add r14d, ebx
    r14 = t104;

    // 0x14057a2cd: mov rax, qword ptr [rbp - 0x38]
    rax = v2876;

    // 0x14057a2d1: mov rdx, rax
    rdx = v4918;

    // 0x14057a2e5: mov r13, qword ptr [rbp - 0x28]
    r13 = v2805;

    // 0x14057a318: mov r9, rcx
    r9 = v4972;

    // 0x14057a31b: mov rsi, rcx
    rsi = v4972;

    // 0x14057a31e: xor r9, r8
    r9 = v4976;

    // 0x14057a325: mov rcx, r9
    rcx = v4989;

    // 0x14057a32c: mov rdx, r9
    rdx = v4989;

    // 0x14057a343: mov r10, rsi
    r10 = v4980;

    // 0x14057a346: xor r10, r9
    r10 = v5025;

    // 0x14057a34d: mov rcx, r10
    rcx = v5036;

    // 0x14057a354: mov rbx, r10
    rbx = v5036;

    // 0x14057a38f: mov r10, rsi
    r10 = v4980;

    // 0x14057a392: mov r11, rsi
    r11 = v4980;

    // 0x14057a399: xor r10, r9
    r10 = v5116;

    // 0x14057a3a0: mov rcx, r10
    rcx = v5140;

    // 0x14057a3a7: mov rbx, r10
    rbx = v5140;

    // 0x14057a3db: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3859;

    // 0x14057a3df: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4053;

    // 0x14057a3e3: lea r8, [rsi + rcx]
    r8 = t105;

    // 0x14057a3f4: mov r10, r11
    r10 = v5120;

    // 0x14057a3f7: xor r10, r9
    r10 = v5249;

    // 0x14057a3fe: mov rcx, r10
    rcx = v5260;

    // 0x14057a405: mov r15, r10
    r15 = v5260;

    // 0x14057a40f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4086;

    // 0x14057a446: mov r15, rcx
    r15 = v5350;

    // 0x14057a44d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2833;

    // 0x14057a454: mov r11, qword ptr [rbp - 0x90]
    r11 = v2948;

    // 0x14057a45b: or r8, r11
    r8 = v5376;

    // 0x14057a465: mov r14, rdx
    r14 = v5385;

    // 0x14057a472: mov r10, r14
    r10 = v5391;

    // 0x14057a475: sub r10, rdi
    r10 = v5399;

    // 0x14057a478: add rdi, rsi
    rdi = v5389;

    // 0x14057a47b: imul r10, r8
    r10 = v5401;

    // 0x14057a489: imul rcx, qword ptr [rbp - 0x98]
    rcx = t106;

    // 0x14057a49f: mov rbx, r13
    rbx = v4943;

    // 0x14057a4b6: mov r13, rsi
    r13 = v5389;

    // 0x14057a4b9: mov rcx, rdx
    rcx = v5385;

    // 0x14057a4c7: lea r15, [r9 + r13]
    r15 = v5471;

    // 0x14057a4cb: imul r15, r12
    r15 = v5494;

    // 0x14057a4dc: mov rdx, rbx
    rdx = v5440;

    // 0x14057a4e6: mov rbx, rcx
    rbx = v5469;

    // 0x14057a520: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3172;

    // 0x14057a527: mov r13, rcx
    r13 = v5579;

    // 0x14057a52a: imul r13, rdx
    r13 = t107;

    // 0x14057a52e: add rax, r13
    rax = v5583;

    // 0x14057a534: imul r12, r11
    r12 = v5550;

    // 0x14057a542: imul rdx, rcx
    rdx = t108;

    // 0x14057a54a: imul rax, r11
    rax = v5587;

    // 0x14057a54e: mov r13, r11
    r13 = v5376;

    // 0x14057a551: add rax, rdx
    rax = t109;

    // 0x14057a558: mov rcx, qword ptr [r10 + rdi]
    rcx = v5423;

    // 0x14057a560: mov rax, rcx
    rax = v5649;

    // 0x14057a563: shr rax, 0x28
    rax = t110;

    // 0x14057a567: lea rdi, [rcx + 0x10]
    rdi = t111;

    // 0x14057a575: and rdi, rcx
    rdi = t112;

    // 0x14057a57c: adc eax, 0
    rax = t113;

    // 0x14057a57f: shl rax, 0x28
    rax = t114;

    // 0x14057a583: sub rdi, rsi
    rdi = t115;

    // 0x14057a586: add rdi, rax
    rdi = t116;

    // 0x14057a589: mov r11, qword ptr [rbp - 0x18]
    r11 = v5350;

    // 0x14057a591: mov rax, r14
    rax = v5391;

    // 0x14057a594: sub rax, rdi
    rax = v5728;

    // 0x14057a597: add rdi, rsi
    rdi = v5389;

    // 0x14057a59a: imul rax, r8
    rax = v5730;

    // 0x14057a59e: movzx r10d, byte ptr [rax + rdi]
    r10 = t117;

    // 0x14057a5a3: mov rax, r14
    rax = v5391;

    // 0x14057a5a6: sub rax, r9
    rax = v5753;

    // 0x14057a5a9: add r9, rsi
    r9 = v5389;

    // 0x14057a5ac: imul rax, r8
    rax = v5755;

    // 0x14057a5b0: mov rax, qword ptr [rax + r9]
    rax = v5423;

    // 0x14057a5b4: mov r9, rax
    r9 = v5775;

    // 0x14057a5b7: and r9, rcx
    r9 = t118;

    // 0x14057a5ba: lea rdi, [rax + 0x10]
    rdi = t119;

    // 0x14057a5be: and rdi, rcx
    rdi = t120;

    // 0x14057a5c1: shr rax, 0x28
    rax = t121;

    // 0x14057a5c8: adc eax, 0
    rax = t122;

    // 0x14057a5cb: shl rax, 0x28
    rax = t123;

    // 0x14057a5cf: sub rdi, rsi
    rdi = t124;

    // 0x14057a5d2: add rdi, rax
    rdi = t125;

    // 0x14057a5d5: mov eax, r10d
    rax = t117;

    // 0x14057a5d8: shr al, 3
    rax = t126;

    // 0x14057a5db: add al, 4
    rax = t127;

    // 0x14057a5dd: mov ecx, r10d
    rcx = t117;

    // 0x14057a5e0: and cl, 7
    rcx = t128;

    // 0x14057a5e3: lea r9d, [rax*8]
    r9 = t129;

    // 0x14057a5eb: or cl, r9b
    rcx = t130;

    // 0x14057a5f2: mov r9, r14
    r9 = v5391;

    // 0x14057a5f5: sub r9, rdi
    r9 = v5882;

    // 0x14057a5f8: add rdi, rsi
    rdi = v5389;

    // 0x14057a5fb: imul r9, r8
    r9 = v5884;

    // 0x14057a5ff: mov r15d, r10d
    r15 = t117;

    // 0x14057a602: shr r15b, 6
    r15 = t131;

    // 0x14057a60b: sbb r15b, 0
    r15 = t132;

    // 0x14057a60f: and al, 4
    rax = t133;

    // 0x14057a613: adc r15b, 0
    r15 = t134;

    // 0x14057a617: shl r15b, 6
    r15 = t135;

    // 0x14057a61b: and cl, 0x3f
    rcx = t136;

    // 0x14057a61e: or cl, r15b
    rcx = t137;

    // 0x14057a628: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3094;

    // 0x14057a62f: mov rax, r10
    rax = v5975;

    // 0x14057a63f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x14057a65a: add rsi, r9
    rsi = v5389;

    // 0x14057a65d: sub r14, r9
    r14 = v5391;

    // 0x14057a660: imul r14, r8
    r14 = v6028;

    // 0x14057a664: mov rdx, qword ptr [r14 + rsi]
    rdx = t138;

    // 0x14057a67c: mov r9, rcx
    r9 = v5989;

    // 0x14057a693: mov r14, r11
    r14 = v5722;

    // 0x14057a696: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5471;

    // 0x14057a69a: add rax, rsi
    rax = v6088;

    // 0x14057a69d: mov r11, qword ptr [rbp - 0x20]
    r11 = v2863;

    // 0x14057a6a1: imul rax, r11
    rax = v6090;

    // 0x14057a6a5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3081;

    // 0x14057a6a9: sub rcx, rbx
    rcx = t139;

    // 0x14057a6ac: sub rcx, rax
    rcx = t140;

    // 0x14057a6b2: imul rcx, r13
    rcx = v6114;

    // 0x14057a6e0: add rdx, rsi
    rdx = v6088;

    // 0x14057a6f4: imul rdx, r11
    rdx = v6178;

    // 0x14057a71b: mov rdx, rdi
    rdx = v6134;

    // 0x14057a73b: imul rsi, r13
    rsi = v6262;

    // 0x14057a742: imul rcx, r13
    rcx = v6225;

    // 0x14057a754: mov rax, qword ptr [rbp - 0x98]
    rax = v3107;

    // 0x14057a75b: mov rdi, rax
    rdi = v6309;

    // 0x14057a75e: xor rdi, rsi
    rdi = t141;

    // 0x14057a761: imul rdi, rsi
    rdi = t142;

    // 0x14057a765: mov rcx, rdi
    rcx = v6320;

    // 0x14057a768: shr rcx, 0x3c
    rcx = t143;

    // 0x14057a76c: mov r9, rdi
    r9 = v6320;

    // 0x14057a76f: shr r9, 0x20
    r9 = t144;

    // 0x14057a773: shr r9, cl
    r9 = t145;

    // 0x14057a780: mov r8, rax
    r8 = v6309;

    // 0x14057a783: mov r10, rax
    r10 = v6309;

    // 0x14057a786: xor r8, rdx
    r8 = t146;

    // 0x14057a789: imul r8, rdx
    r8 = t147;

    // 0x14057a78d: mov rcx, r8
    rcx = v6362;

    // 0x14057a790: shr rcx, 0x3c
    rcx = t148;

    // 0x14057a794: mov rax, r8
    rax = v6362;

    // 0x14057a797: shr rax, 0x20
    rax = t149;

    // 0x14057a79b: shr rax, cl
    rax = t150;

    // 0x14057a79e: xor r9, rdi
    r9 = t151;

    // 0x14057a7a1: imul r9, rsi
    r9 = t152;

    // 0x14057a7a5: xor rax, r8
    rax = t153;

    // 0x14057a7a8: imul rax, rdx
    rax = t154;

    // 0x14057a7b6: mov rdi, r10
    rdi = v6353;

    // 0x14057a7b9: xor rdi, rdx
    rdi = t155;

    // 0x14057a7bc: imul rdi, rdx
    rdi = t156;

    // 0x14057a7c0: mov rcx, rdi
    rcx = v6424;

    // 0x14057a7c3: shr rcx, 0x3c
    rcx = t157;

    // 0x14057a7c7: mov rsi, rdi
    rsi = v6424;

    // 0x14057a7ca: shr rsi, 0x20
    rsi = t158;

    // 0x14057a7ce: shr rsi, cl
    rsi = t159;

    // 0x14057a7d1: xor rsi, rdi
    rsi = t160;

    // 0x14057a7d4: imul rsi, rdx
    rsi = t161;

    // 0x14057a7d8: xor rsi, rax
    rsi = t162;

    // 0x14057a7e5: mov rdi, r10
    rdi = v6353;

    // 0x14057a7e8: xor rdi, rdx
    rdi = t163;

    // 0x14057a7eb: imul rdi, rdx
    rdi = t164;

    // 0x14057a7ef: mov rcx, rdi
    rcx = v6482;

    // 0x14057a7f2: shr rcx, 0x3c
    rcx = t165;

    // 0x14057a7f6: mov r8, rdi
    r8 = v6482;

    // 0x14057a7f9: shr r8, 0x20
    r8 = t166;

    // 0x14057a7fd: shr r8, cl
    r8 = t167;

    // 0x14057a80a: xor rcx, rsi
    rcx = t168;

    // 0x14057a80d: xor r8, rdi
    r8 = t169;

    // 0x14057a810: imul r8, rdx
    r8 = t170;

    // 0x14057a814: xor r8, rax
    r8 = t171;

    // 0x14057a821: xor rdx, r8
    rdx = t172;

    // 0x14057a824: xor r9, rax
    r9 = t173;

    // 0x14057a835: add r15, r9
    r15 = t174;

    // 0x14057a83a: or rdx, rcx
    rdx = t175;

    // 0x14057a83d: sete sil
    rsi = t176;

    // 0x14057a84b: mov rdi, r10
    rdi = v6353;

    // 0x14057a84e: xor rdi, rdx
    rdi = t177;

    // 0x14057a851: imul rdi, rdx
    rdi = t178;

    // 0x14057a855: mov rcx, rdi
    rcx = v6602;

    // 0x14057a858: shr rcx, 0x3c
    rcx = t179;

    // 0x14057a85c: mov r8, rdi
    r8 = v6602;

    // 0x14057a85f: shr r8, 0x20
    r8 = t180;

    // 0x14057a863: shr r8, cl
    r8 = t181;

    // 0x14057a866: xor r8, rdi
    r8 = t182;

    // 0x14057a869: imul r8, rdx
    r8 = t183;

    // 0x14057a86d: xor r8, rax
    r8 = t184;

    // 0x14057a882: sete al
    rax = t185;

    // 0x14057a885: and eax, esi
    rax = t186;

    // 0x14057a887: mov r9, rax
    r9 = v6664;

    // 0x14057a89c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3001;

    // 0x14057a8a3: imul r12, rax
    r12 = t187;

    // 0x14057a8b1: mov rdx, r12
    rdx = v6690;

    // 0x14057a8b4: xor rdx, rsi
    rdx = t188;

    // 0x14057a8b7: imul rdx, rsi
    rdx = t189;

    // 0x14057a8bb: mov rcx, rdx
    rcx = v6705;

    // 0x14057a8be: shr rcx, 0x3c
    rcx = t190;

    // 0x14057a8c2: mov rax, rdx
    rax = v6705;

    // 0x14057a8c5: shr rax, 0x20
    rax = t191;

    // 0x14057a8c9: shr rax, cl
    rax = t192;

    // 0x14057a8cc: xor rax, rdx
    rax = t193;

    // 0x14057a8d9: mov r8, r12
    r8 = v6690;

    // 0x14057a8dc: xor r8, rdx
    r8 = t194;

    // 0x14057a8df: imul r8, rdx
    r8 = t195;

    // 0x14057a8e3: mov rcx, r8
    rcx = v6752;

    // 0x14057a8e6: shr rcx, 0x3c
    rcx = t196;

    // 0x14057a8ea: mov rdi, r8
    rdi = v6752;

    // 0x14057a8ed: shr rdi, 0x20
    rdi = t197;

    // 0x14057a8f1: shr rdi, cl
    rdi = t198;

    // 0x14057a8f4: imul rax, rsi
    rax = t199;

    // 0x14057a8f8: xor rdi, r8
    rdi = t200;

    // 0x14057a8fb: imul rdi, rdx
    rdi = t201;

    // 0x14057a8ff: xor rdi, rax
    rdi = t202;

    // 0x14057a90c: mov rsi, r12
    rsi = v6690;

    // 0x14057a90f: xor rsi, rdx
    rsi = t203;

    // 0x14057a912: imul rsi, rdx
    rsi = t204;

    // 0x14057a916: mov rcx, rsi
    rcx = v6814;

    // 0x14057a919: shr rcx, 0x3c
    rcx = t205;

    // 0x14057a91d: mov r8, rsi
    r8 = v6814;

    // 0x14057a920: shr r8, 0x20
    r8 = t206;

    // 0x14057a924: shr r8, cl
    r8 = t207;

    // 0x14057a931: xor rcx, rdi
    rcx = t208;

    // 0x14057a934: xor r8, rsi
    r8 = t209;

    // 0x14057a937: imul r8, rdx
    r8 = t210;

    // 0x14057a93b: xor r8, rax
    r8 = t211;

    // 0x14057a948: xor rdx, r8
    rdx = t212;

    // 0x14057a94b: imul r15, r9
    r15 = t213;

    // 0x14057a951: or rdx, rcx
    rdx = t214;

    // 0x14057a954: sete sil
    rsi = t215;

    // 0x14057a962: mov rdi, r12
    rdi = v6690;

    // 0x14057a965: xor rdi, rdx
    rdi = t216;

    // 0x14057a968: imul rdi, rdx
    rdi = t217;

    // 0x14057a96c: mov rcx, rdi
    rcx = v6910;

    // 0x14057a96f: shr rcx, 0x3c
    rcx = t218;

    // 0x14057a973: mov r8, rdi
    r8 = v6910;

    // 0x14057a976: shr r8, 0x20
    r8 = t219;

    // 0x14057a97a: shr r8, cl
    r8 = t220;

    // 0x14057a97d: xor r8, rdi
    r8 = t221;

    // 0x14057a980: imul r8, rdx
    r8 = t222;

    // 0x14057a984: xor r8, rax
    r8 = t223;

    // 0x14057a999: sete cl
    rcx = t224;

    // 0x14057a99c: and ecx, esi
    rcx = t225;

    // 0x14057a99e: mov rdi, rcx
    rdi = v6972;

    // 0x14057a9af: mov rsi, r12
    rsi = v6690;

    // 0x14057a9b2: xor rsi, rdx
    rsi = t226;

    // 0x14057a9b5: imul rsi, rdx
    rsi = t227;

    // 0x14057a9b9: mov rcx, rsi
    rcx = v7003;

    // 0x14057a9bc: shr rcx, 0x3c
    rcx = t228;

    // 0x14057a9c0: mov r8, rsi
    r8 = v7003;

    // 0x14057a9c3: shr r8, 0x20
    r8 = t229;

    // 0x14057a9c7: shr r8, cl
    r8 = t230;

    // 0x14057a9ca: xor r8, rsi
    r8 = t231;

    // 0x14057a9cd: imul r8, rdx
    r8 = t232;

    // 0x14057a9d1: xor r8, rax
    r8 = t233;

    // 0x14057a9d8: mov rax, r8
    rax = v7043;

    // 0x14057a9db: sub rax, r15
    rax = t234;

    // 0x14057a9e8: add rbx, rax
    rbx = t235;

    // 0x14057a9eb: imul rbx, rdi
    rbx = t236;

    // 0x14057a9ef: add rbx, r15
    rbx = t237;

    // 0x14057a9fc: mov rax, qword ptr [rbp - 0xa8]
    rax = v3055;

    // 0x14057aa03: mov r9, rax
    r9 = v7095;

    // 0x14057aa0d: mov rcx, r9
    rcx = v7106;

    // 0x14057aa14: mov rdi, r9
    rdi = v7106;

    // 0x14057aa28: mov r15, rax
    r15 = v7095;

    // 0x14057aa2b: mov r8, rax
    r8 = v7095;

    // 0x14057aa35: mov rcx, r15
    rcx = v7148;

    // 0x14057aa3c: mov rax, r15
    rax = v7148;

    // 0x14057aa6e: mov rdi, r8
    rdi = v7139;

    // 0x14057aa78: mov rcx, rdi
    rcx = v7226;

    // 0x14057aa7f: mov r9, rdi
    r9 = v7226;

    // 0x14057aaaa: mov r9, r8
    r9 = v7139;

    // 0x14057aab4: mov rcx, r9
    rcx = v7293;

    // 0x14057aabb: mov r15, r9
    r15 = v7293;

    // 0x14057aaef: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4980;

    // 0x14057aaf3: xor rsi, rdx
    rsi = v7365;

    // 0x14057aafa: mov rcx, rsi
    rcx = v7376;

    // 0x14057ab01: mov r9, rsi
    r9 = v7376;

    // 0x14057ab0b: mov rcx, r11
    rcx = v6098;

    // 0x14057ab22: mov rdi, rbx
    rdi = v7085;

    // 0x14057ab25: neg rdi
    rdi = t238;

    // 0x14057ab2f: imul rdi, rax
    rdi = v7452;

    // 0x14057ab33: sub r9, rbx
    r9 = t239;

    // 0x14057ab36: sub r9, rdi
    r9 = t240;

    // 0x14057ab43: add r10, r9
    r10 = t241;

    // 0x14057ab4a: mov rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x14057ab51: lea r14, [rbx + rax]
    r14 = t242;

    // 0x14057ab55: lea rax, [rdi + r10]
    rax = v7473;

    // 0x14057ab59: add r14, rax
    r14 = t243;

    // 0x14057ab5c: add rax, rbx
    rax = t244;

    // 0x14057ab69: sub r8, rax
    r8 = t245;

    // 0x14057ab76: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3068;

    // 0x14057ab7d: mov r15, r9
    r15 = v7541;

    // 0x14057ab80: xor r15, r11
    r15 = t246;

    // 0x14057ab83: imul r15, r11
    r15 = t247;

    // 0x14057ab87: mov rcx, r15
    rcx = v7552;

    // 0x14057ab8a: shr rcx, 0x3c
    rcx = t248;

    // 0x14057ab8e: mov rdx, r15
    rdx = v7552;

    // 0x14057ab91: shr rdx, 0x20
    rdx = t249;

    // 0x14057ab95: shr rdx, cl
    rdx = t250;

    // 0x14057ab98: xor rdx, r15
    rdx = t251;

    // 0x14057aba5: mov rax, r9
    rax = v7541;

    // 0x14057aba8: xor rax, r13
    rax = t252;

    // 0x14057abab: imul rax, r13
    rax = t253;

    // 0x14057abaf: mov rcx, rax
    rcx = v7599;

    // 0x14057abb2: shr rcx, 0x3c
    rcx = t254;

    // 0x14057abb6: mov r15, rax
    r15 = v7599;

    // 0x14057abb9: shr r15, 0x20
    r15 = t255;

    // 0x14057abbd: shr r15, cl
    r15 = t256;

    // 0x14057abc0: imul rdx, r11
    rdx = t257;

    // 0x14057abc4: xor r15, rax
    r15 = t258;

    // 0x14057abc7: imul r15, r13
    r15 = t259;

    // 0x14057abcb: xor r15, rdx
    r15 = t260;

    // 0x14057abd8: mov r13, r9
    r13 = v7541;

    // 0x14057abdb: xor r13, rax
    r13 = t261;

    // 0x14057abde: imul r13, rax
    r13 = t262;

    // 0x14057abe2: mov rcx, r13
    rcx = v7661;

    // 0x14057abe5: shr rcx, 0x3c
    rcx = t263;

    // 0x14057abe9: mov r11, r13
    r11 = v7661;

    // 0x14057abec: shr r11, 0x20
    r11 = t264;

    // 0x14057abf0: shr r11, cl
    r11 = t265;

    // 0x14057abfd: xor rcx, r15
    rcx = t266;

    // 0x14057ac00: xor r11, r13
    r11 = t267;

    // 0x14057ac03: imul r11, rax
    r11 = t268;

    // 0x14057ac07: xor r11, rdx
    r11 = t269;

    // 0x14057ac14: xor r13, r11
    r13 = t270;

    // 0x14057ac17: or r13, rcx
    r13 = t271;

    // 0x14057ac24: mov r11, r9
    r11 = v7541;

    // 0x14057ac27: xor r11, rax
    r11 = t272;

    // 0x14057ac2a: imul r11, rax
    r11 = t273;

    // 0x14057ac2e: mov rcx, r11
    rcx = v7744;

    // 0x14057ac31: shr rcx, 0x3c
    rcx = t274;

    // 0x14057ac35: mov r15, r11
    r15 = v7744;

    // 0x14057ac38: shr r15, 0x20
    r15 = t275;

    // 0x14057ac3c: shr r15, cl
    r15 = t276;

    // 0x14057ac3f: xor r15, r11
    r15 = t277;

    // 0x14057ac42: imul r15, rax
    r15 = t278;

    // 0x14057ac46: xor r15, rdx
    r15 = t279;

    // 0x14057ac53: xor rax, r15
    rax = t280;

    // 0x14057ac56: mov r15, qword ptr [rbp - 0x28]
    r15 = v2805;

    // 0x14057ac5d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2948;

    // 0x14057ac6a: imul r8, rsi
    r8 = v7531;

    // 0x14057ac6e: add r14, r8
    r14 = t281;

    // 0x14057ac74: or rax, r13
    rax = t282;

    // 0x14057ac77: sete r11b
    r11 = t283;

    // 0x14057ac7b: and r11d, ecx
    r11 = t284;

    // 0x14057ac88: xor r9, rsi
    r9 = t285;

    // 0x14057ac8b: imul r9, rsi
    r9 = t286;

    // 0x14057ac8f: mov rcx, r9
    rcx = v7869;

    // 0x14057ac92: shr rcx, 0x3c
    rcx = t287;

    // 0x14057ac96: mov r13, r9
    r13 = v7869;

    // 0x14057ac99: shr r13, 0x20
    r13 = t288;

    // 0x14057ac9d: shr r13, cl
    r13 = t289;

    // 0x14057aca0: xor r13, r9
    r13 = t290;

    // 0x14057aca3: imul r13, rsi
    r13 = t291;

    // 0x14057aca7: xor r13, rdx
    r13 = t292;

    // 0x14057acaa: sub r13, rbx
    r13 = t293;

    // 0x14057acad: sub r13, rdi
    r13 = t294;

    // 0x14057acb0: sub r13, r10
    r13 = v7924;

    // 0x14057acb3: sub r13, r8
    r13 = t295;

    // 0x14057acc0: add rax, r13
    rax = t296;

    // 0x14057acc3: imul rax, r11
    rax = t297;

    // 0x14057acc7: add rax, r14
    rax = t298;

    // 0x14057ace8: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3001;

    // 0x14057acf9: imul r8, r10
    r8 = t299;

    // 0x14057ad07: mov rdi, r12
    rdi = v6690;

    // 0x14057ad0a: xor rdi, rdx
    rdi = t300;

    // 0x14057ad0d: imul rdi, rdx
    rdi = t301;

    // 0x14057ad11: mov rcx, rdi
    rcx = v8019;

    // 0x14057ad14: shr rcx, 0x3c
    rcx = t302;

    // 0x14057ad18: mov rsi, rdi
    rsi = v8019;

    // 0x14057ad1b: shr rsi, 0x20
    rsi = t303;

    // 0x14057ad1f: shr rsi, cl
    rsi = t304;

    // 0x14057ad22: add rax, r8
    rax = t305;

    // 0x14057ad2f: xor r12, r8
    r12 = t306;

    // 0x14057ad32: imul r12, r8
    r12 = t307;

    // 0x14057ad36: mov rcx, r12
    rcx = v8065;

    // 0x14057ad39: shr rcx, 0x3c
    rcx = t308;

    // 0x14057ad3d: mov r9, r12
    r9 = v8065;

    // 0x14057ad40: shr r9, 0x20
    r9 = t309;

    // 0x14057ad44: shr r9, cl
    r9 = t310;

    // 0x14057ad47: xor rsi, rdi
    rsi = t311;

    // 0x14057ad4a: imul rsi, rdx
    rsi = t312;

    // 0x14057ad4e: xor r9, r12
    r9 = t313;

    // 0x14057ad51: imul r9, r8
    r9 = t314;

    // 0x14057ad55: xor r9, rsi
    r9 = t315;

    // 0x14057ad62: xor rdx, r9
    rdx = t316;

    // 0x14057ad65: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2876;

    // 0x14057ad69: add rdx, rbx
    rdx = t317;

    // 0x14057ad75: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4592;

    // 0x14057ad7c: mov esi, edi
    rsi = t78;

    // 0x14057ad7e: shl esi, cl
    rsi = t318;

    // 0x14057ad8a: imul r8, rdx
    r8 = t319;

    // 0x14057ad8e: xor esi, edi
    rsi = t320;

    // 0x14057ad90: imul rax, qword ptr [rbp - 0x10]
    rax = t321;

    // 0x14057ad98: mov r14, r15
    r14 = v7800;

    // 0x14057ada1: mov edx, esi
    rdx = t320;

    // 0x14057ada3: shr edx, cl
    rdx = t322;

    // 0x14057ada5: add rax, r10
    rax = t323;

    // 0x14057ada8: xor edx, esi
    rdx = t324;

    // 0x14057adaa: sub r8, rax
    r8 = t325;

    // 0x14057adb6: mov esi, edx
    rsi = t324;

    // 0x14057adb8: shl esi, cl
    rsi = t326;

    // 0x14057adc4: add rdi, r8
    rdi = t327;

    // 0x14057adc7: xor esi, edx
    rsi = t328;

    // 0x14057adc9: rol esi, 0x1d
    rsi = t329;

    // 0x14057add6: imul rdx, rsi
    rdx = t330;

    // 0x14057adda: imul rdi, qword ptr [rbp - 0x30]
    rdi = t331;

    // 0x14057addf: lea rsi, [rax + rdi]
    rsi = t332;

    // 0x14057aded: sub r9, rsi
    r9 = t333;

    // 0x14057adf0: add rdx, r9
    rdx = t334;

    // 0x14057adfc: mov r12, qword ptr [rbp - 0xe8]
    r12 = v6040;

    // 0x14057ae03: mov r8, r12
    r8 = v8339;

    // 0x14057ae06: shr r8, cl
    r8 = t335;

    // 0x14057ae09: add r8, r9
    r8 = t336;

    // 0x14057ae0c: or r11, qword ptr [rbp - 0x40]
    r11 = t337;

    // 0x14057ae10: mov rcx, rbx
    rcx = v8132;

    // 0x14057ae13: sub rcx, rax
    rcx = t338;

    // 0x14057ae23: add rcx, rax
    rcx = t339;

    // 0x14057ae26: sub rcx, rdi
    rcx = t340;

    // 0x14057ae29: mov r15, qword ptr [rbp - 0x48]
    r15 = v7460;

    // 0x14057ae2d: imul rdx, r15
    rdx = v8314;

    // 0x14057ae31: sub r8, rdx
    r8 = t341;

    // 0x14057ae34: mov r13, qword ptr [rbp - 0x18]
    r13 = v7414;

    // 0x14057ae3c: sub rcx, rdx
    rcx = t342;

    // 0x14057ae3f: sub rcx, r8
    rcx = v8420;

    // 0x14057ae4c: add rax, rcx
    rax = t343;

    // 0x14057ae4f: add rdx, rsi
    rdx = t344;

    // 0x14057ae52: add rdx, r8
    rdx = v8446;

    // 0x14057ae5f: add rsi, rdx
    rsi = t345;

    // 0x14057ae62: imul rax, r11
    rax = t346;

    // 0x14057ae66: add rsi, rax
    rsi = t347;

    // 0x14057ae73: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3055;

    // 0x14057ae7a: mov rax, r8
    rax = v8486;

    // 0x14057ae80: add rax, rax
    rax = v8490;

    // 0x14057ae86: mov rdx, rcx
    rdx = v8505;

    // 0x14057ae89: sub rcx, rax
    rcx = v8505;

    // 0x14057ae8c: mov rdi, r8
    rdi = v8486;

    // 0x14057ae9f: mov rax, r8
    rax = v8486;

    // 0x14057aec2: mov r9, qword ptr [rbp - 0x110]
    r9 = v2673;

    // 0x14057aec9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7962;

    // 0x14057aee5: mov rcx, rax
    rcx = v8660;

    // 0x14057aee8: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3030;

    // 0x14057aeef: sub rcx, rsi
    rcx = t348;

    // 0x14057aef6: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3159;

    // 0x14057aefd: mov rdx, rbx
    rdx = v8683;

    // 0x14057af00: sub rdx, rsi
    rdx = t349;

    // 0x14057af03: add rsi, rcx
    rsi = v8669;

    // 0x14057af06: sub rdx, rcx
    rdx = v8687;

    // 0x14057af09: imul rdx, r11
    rdx = t350;

    // 0x14057af0d: add rdx, rsi
    rdx = t351;

    // 0x14057af14: mov rcx, r12
    rcx = v8339;

    // 0x14057af17: shr rcx, 0x28
    rcx = t352;

    // 0x14057af20: mov esi, ecx
    rsi = t353;

    // 0x14057af22: or esi, edx
    rsi = t354;

    // 0x14057af24: lea rdi, [r12 - 1]
    rdi = t355;

    // 0x14057af29: and rdi, r10
    rdi = t356;

    // 0x14057af32: setne r8b
    r8 = t357;

    // 0x14057af36: add r8d, ecx
    r8 = t358;

    // 0x14057af39: mov rcx, r12
    rcx = v8339;

    // 0x14057af3c: and rcx, r10
    rcx = t359;

    // 0x14057af42: sbb r8d, esi
    r8 = t360;

    // 0x14057af45: add r8d, edx
    r8 = t361;

    // 0x14057af48: shl r8, 0x28
    r8 = t362;

    // 0x14057af4c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3107;

    // 0x14057af53: sub rcx, rsi
    rcx = t363;

    // 0x14057af56: add rcx, r8
    rcx = t364;

    // 0x14057af59: mov rdi, rcx
    rdi = v8843;

    // 0x14057af69: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2876;

    // 0x14057af6d: sub rdx, rsi
    rdx = t365;

    // 0x14057af70: add rdx, rcx
    rdx = t366;

    // 0x14057af77: lea rcx, [rdi + rsi]
    rcx = v8833;

    // 0x14057af7b: sub rdx, rdi
    rdx = v8872;

    // 0x14057af7e: mov rsi, rdx
    rsi = v8886;

    // 0x14057af8b: add rdx, rsi
    rdx = t367;

    // 0x14057af8e: imul rdx, r11
    rdx = t368;

    // 0x14057af92: add rdx, rcx
    rdx = t369;

    // 0x14057afa6: imul rcx, r15
    rcx = v8929;

    // 0x14057afaa: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3120;

    // 0x14057afb1: add rcx, rdi
    rcx = v8931;

    // 0x14057afbe: imul rdx, r15
    rdx = v8945;

    // 0x14057afc2: mov rsi, rdx
    rsi = v8947;

    // 0x14057afc5: sub rsi, rdi
    rsi = v8951;

    // 0x14057afc8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5649;

    // 0x14057afcc: and rdi, 0xffffffffffffff00
    rdi = t370;

    // 0x14057afd3: add rsi, rdi
    rsi = t371;

    // 0x14057afd6: movzx edi, byte ptr [rbp - 1]
    rdi = t372;

    // 0x14057afda: add rsi, rdi
    rsi = t373;

    // 0x14057afe1: add rcx, rsi
    rcx = v8937;

    // 0x14057afe4: sub rdx, rsi
    rdx = v8947;

    // 0x14057afe7: imul rdx, r11
    rdx = t374;

    // 0x14057afeb: add rdx, rcx
    rdx = t375;

    // 0x14057aff5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5103;

    // 0x14057b000: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5333;

    // 0x14057b004: or rsi, qword ptr [rbp - 0xd0]
    rsi = v9042;

    // 0x14057b00b: or rsi, r11
    rsi = t376;

    // 0x14057b00e: or rsi, rcx
    rsi = t377;

    // 0x14057b011: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3133;

    // 0x14057b018: sub rcx, rax
    rcx = t378;

    // 0x14057b01b: imul rcx, rsi
    rcx = t379;

    // 0x14057b01f: add rcx, rax
    rcx = t380;

    // 0x14057b036: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3146;

    // 0x14057b03d: sub rdx, rax
    rdx = t381;

    // 0x14057b04a: add rcx, rdx
    rcx = t382;

    // 0x14057b05a: imul rcx, rsi
    rcx = t383;

    // 0x14057b05e: add rdx, rcx
    rdx = t384;

    // 0x14057b075: mov rdx, rbx
    rdx = v8683;

    // 0x14057b078: sub rdx, rax
    rdx = t385;

    // 0x14057b085: add rcx, rdx
    rcx = t386;

    // 0x14057b095: imul rcx, rsi
    rcx = t387;

    // 0x14057b099: add rdx, rcx
    rdx = t388;

    // 0x14057b0b0: imul rax, qword ptr [rbp - 0xc0]
    rax = t389;

    // 0x14057b0b8: imul rax, rsi
    rax = t390;

    // 0x14057b0bc: add rax, qword ptr [rbp - 0x70]
    rax = t391;

    // 0x14057b0d5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3979;

    // 0x14057b0dc: imul rsi, rcx
    rsi = t392;

    // 0x14057b0e0: mov rax, rcx
    rax = v9262;

    // 0x14057b0e3: mov r8, rcx
    r8 = v9262;

    // 0x14057b0e6: mov r10, qword ptr [rbp - 0x10]
    r10 = v6664;

    // 0x14057b0ea: imul rax, r10
    rax = t393;

    // 0x14057b0fc: imul rcx, rax
    rcx = t394;

    // 0x14057b100: add rcx, rsi
    rcx = t395;

    // 0x14057b103: imul r8, rdi
    r8 = t396;

    // 0x14057b107: imul rax, rdx
    rax = t397;

    // 0x14057b10b: add rax, r8
    rax = t398;

    // 0x14057b10e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3955;

    // 0x14057b115: add rdx, rax
    rdx = t399;

    // 0x14057b118: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6972;

    // 0x14057b11c: imul rdx, rdi
    rdx = t400;

    // 0x14057b120: add rcx, rdx
    rcx = t401;

    // 0x14057b123: sub rax, rdx
    rax = t402;

    // 0x14057b126: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3185;

    // 0x14057b12d: add rdx, rax
    rdx = t403;

    // 0x14057b130: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6134;

    // 0x14057b134: add rsi, rax
    rsi = v9334;

    // 0x14057b137: add rax, qword ptr [rbp - 0xa8]
    rax = t404;

    // 0x14057b13e: imul rdx, r15
    rdx = v9344;

    // 0x14057b142: add rcx, rdx
    rcx = t405;

    // 0x14057b145: sub rsi, rdx
    rsi = t406;

    // 0x14057b148: sub rax, rdx
    rax = t407;

    // 0x14057b14f: add rcx, rsi
    rcx = v9374;

    // 0x14057b152: sub rax, rsi
    rax = v9390;

    // 0x14057b155: imul rax, r11
    rax = t408;

    // 0x14057b159: add rax, rcx
    rax = t409;

    // 0x14057b16d: add rax, qword ptr [rbp - 0x58]
    rax = t410;

    // 0x14057b171: imul rax, r10
    rax = t411;

    // 0x14057b175: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7043;

    // 0x14057b179: sub rdx, rax
    rdx = t412;

    // 0x14057b186: add rcx, rdx
    rcx = t413;

    // 0x14057b189: imul rcx, rdi
    rcx = t414;

    // 0x14057b18d: add rcx, rax
    rcx = t415;

    // 0x14057b19a: sub rax, rcx
    rax = t416;

    // 0x14057b19d: add rcx, qword ptr [rbp - 0xe0]
    rcx = t417;

    // 0x14057b1ae: add rdx, rcx
    rdx = t418;

    // 0x14057b1b1: imul rax, r15
    rax = v9489;

    // 0x14057b1b5: add rdx, rax
    rdx = t419;

    // 0x14057b1c9: imul rax, r10
    rax = t420;

    // 0x14057b1d7: imul rcx, r10
    rcx = t421;

    // 0x14057b1e5: add rdx, rcx
    rdx = t422;

    // 0x14057b1e8: imul rdx, rdi
    rdx = t423;

    // 0x14057b1ec: sub rcx, rdx
    rcx = t424;

    // 0x14057b1ef: imul r15, rcx
    r15 = v9564;

    // 0x14057b1f3: sub rcx, r15
    rcx = t425;

    // 0x14057b200: add rsi, rcx
    rsi = t426;

    // 0x14057b207: sub rcx, rsi
    rcx = v9576;

    // 0x14057b214: add rdi, rcx
    rdi = t427;

    // 0x14057b217: imul rdi, r11
    rdi = t428;

    // 0x14057b21b: add rax, qword ptr [rbp - 0xb8]
    rax = t429;

    // 0x14057b222: add rax, rdx
    rax = t430;

    // 0x14057b225: add rax, r15
    rax = t431;

    // 0x14057b228: add rax, rsi
    rax = v9636;

    // 0x14057b22b: add rax, rdi
    rax = t432;

    // 0x14057b238: add rcx, rax
    rcx = t433;

    // 0x14057b23b: add rcx, qword ptr [rbp - 0x20]
    rcx = t434;

    // 0x14057b23f: mov r12, r9
    r12 = v8603;

    // 0x14057b249: pop rbp
    rbp = v2057;

    // 0x14048c42f: mov rsp, r12
    rsp = v9678;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8476;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8715;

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
    r9 = v8910;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9014;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9079;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9141;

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
    rbx = v9203;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9239;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9422;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048c43f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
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
    *(uint8_t*)0x7fff001fee77 = t442;
    *(uint8_t*)0x7fff001fee76 = t443;
    *(uint8_t*)0x7fff001fee75 = t444;
    *(uint8_t*)0x7fff001fee74 = t445;
    *(uint8_t*)0x7fff001fee73 = t446;
    *(uint8_t*)0x7fff001fee72 = t447;
    *(uint8_t*)0x7fff001fee71 = t448;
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
    *(uint8_t*)0x7fff001fee97 = t449;
    *(uint8_t*)0x7fff001fee96 = t450;
    *(uint8_t*)0x7fff001fee95 = t451;
    *(uint8_t*)0x7fff001fee94 = t452;
    *(uint8_t*)0x7fff001fee93 = t453;
    *(uint8_t*)0x7fff001fee92 = t454;
    *(uint8_t*)0x7fff001fee91 = t455;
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
    *(uint8_t*)0x7fff001feecf = t456;
    *(uint8_t*)0x7fff001feece = t457;
    *(uint8_t*)0x7fff001feecd = t458;
    *(uint8_t*)0x7fff001feecc = t459;
    *(uint8_t*)0x7fff001feecb = t460;
    *(uint8_t*)0x7fff001feeca = t461;
    *(uint8_t*)0x7fff001feec9 = t462;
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
    *(uint8_t*)0x7fff001fee27 = t463;
    *(uint8_t*)0x7fff001fee26 = t464;
    *(uint8_t*)0x7fff001fee25 = t465;
    *(uint8_t*)0x7fff001fee24 = t466;
    *(uint8_t*)0x7fff001fee23 = t467;
    *(uint8_t*)0x7fff001fee22 = t468;
    *(uint8_t*)0x7fff001fee21 = t469;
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
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t477;
    *(uint8_t*)0x7fff001fef3e = t478;
    *(uint8_t*)0x7fff001fef3d = t479;
    *(uint8_t*)0x7fff001fef3c = t480;
    *(uint8_t*)0x7fff001fef3b = t481;
    *(uint8_t*)0x7fff001fef3a = t482;
    *(uint8_t*)0x7fff001fef39 = t483;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t484;
    *(uint8_t*)0x7fff001fef46 = t485;
    *(uint8_t*)0x7fff001fef45 = t486;
    *(uint8_t*)0x7fff001fef44 = t487;
    *(uint8_t*)0x7fff001fef43 = t488;
    *(uint8_t*)0x7fff001fef42 = t489;
    *(uint8_t*)0x7fff001fef41 = t490;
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
    *(uint8_t*)0x7fff001fef67 = t491;
    *(uint8_t*)0x7fff001fef66 = t492;
    *(uint8_t*)0x7fff001fef65 = t493;
    *(uint8_t*)0x7fff001fef64 = t494;
    *(uint8_t*)0x7fff001fef63 = t495;
    *(uint8_t*)0x7fff001fef62 = t496;
    *(uint8_t*)0x7fff001fef61 = t497;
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
    *(uint8_t*)0x7fff001fef97 = t498;
    *(uint8_t*)0x7fff001fef96 = t499;
    *(uint8_t*)0x7fff001fef95 = t500;
    *(uint8_t*)0x7fff001fef94 = t501;
    *(uint8_t*)0x7fff001fef93 = t502;
    *(uint8_t*)0x7fff001fef92 = t503;
    *(uint8_t*)0x7fff001fef91 = t504;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t505;
    *(uint8_t*)0x7fff001fef9e = t506;
    *(uint8_t*)0x7fff001fef9d = t507;
    *(uint8_t*)0x7fff001fef9c = t508;
    *(uint8_t*)0x7fff001fef9b = t509;
    *(uint8_t*)0x7fff001fef9a = t510;
    *(uint8_t*)0x7fff001fef99 = t511;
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
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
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

    // 0x14046a0a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140176985: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140176996: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140579cfb: push rbp
    *(uint8_t*)0x7fff001fee37 = t491;
    *(uint8_t*)0x7fff001fee36 = t492;
    *(uint8_t*)0x7fff001fee35 = t493;
    *(uint8_t*)0x7fff001fee34 = t494;
    *(uint8_t*)0x7fff001fee33 = t495;
    *(uint8_t*)0x7fff001fee32 = t496;
    *(uint8_t*)0x7fff001fee31 = t497;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140579d0a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x9e;
    *(uint8_t*)0x7fff001fed56 = 0xf7;
    *(uint8_t*)0x7fff001fed55 = 0xc2;
    *(uint8_t*)0x7fff001fed54 = 0xb9;
    *(uint8_t*)0x7fff001fed53 = 0xeb;
    *(uint8_t*)0x7fff001fed52 = 0x38;
    *(uint8_t*)0x7fff001fed51 = 0x7;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x140579d32: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6eb72e5c855c2117;

    // 0x140579d39: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2833;

    // 0x140579d4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6eb72e5c855c2118;

    // 0x140579d53: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2863;

    // 0x140579d5f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2876;

    // 0x140579d70: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xdc;
    *(uint8_t*)0x7fff001fee0e = 0x86;
    *(uint8_t*)0x7fff001fee0d = 0xc0;
    *(uint8_t*)0x7fff001fee0c = 0x2;
    *(uint8_t*)0x7fff001fee0b = 0x32;
    *(uint8_t*)0x7fff001fee0a = 0x7e;
    *(uint8_t*)0x7fff001fee09 = 0xb5;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x140579d94: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x296598438f15c3d8;

    // 0x140579d9e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2948;

    // 0x140579dca: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t519;
    *(uint8_t*)0x7fff001fed96 = t520;
    *(uint8_t*)0x7fff001fed95 = t521;
    *(uint8_t*)0x7fff001fed94 = t522;
    *(uint8_t*)0x7fff001fed93 = t523;
    *(uint8_t*)0x7fff001fed92 = t524;
    *(uint8_t*)0x7fff001fed91 = t525;
    *(uint64_t*)0x7fff001fed90 = v3001;

    // 0x140579ddc: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t526;
    *(uint8_t*)0x7fff001fed16 = t527;
    *(uint8_t*)0x7fff001fed15 = t528;
    *(uint8_t*)0x7fff001fed14 = t529;
    *(uint8_t*)0x7fff001fed13 = t530;
    *(uint8_t*)0x7fff001fed12 = t531;
    *(uint8_t*)0x7fff001fed11 = t532;
    *(uint64_t*)0x7fff001fed10 = v3030;

    // 0x140579def: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3055;

    // 0x140579dfb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t533;
    *(uint8_t*)0x7fff001fed3e = t534;
    *(uint8_t*)0x7fff001fed3d = t535;
    *(uint8_t*)0x7fff001fed3c = t536;
    *(uint8_t*)0x7fff001fed3b = t537;
    *(uint8_t*)0x7fff001fed3a = t538;
    *(uint8_t*)0x7fff001fed39 = t539;
    *(uint64_t*)0x7fff001fed38 = v3068;

    // 0x140579e0a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t540;
    *(uint8_t*)0x7fff001fee06 = t541;
    *(uint8_t*)0x7fff001fee05 = t542;
    *(uint8_t*)0x7fff001fee04 = t543;
    *(uint8_t*)0x7fff001fee03 = t544;
    *(uint8_t*)0x7fff001fee02 = t545;
    *(uint8_t*)0x7fff001fee01 = t546;
    *(uint64_t*)0x7fff001fee00 = v3081;

    // 0x140579e16: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3094;

    // 0x140579e25: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t547;
    *(uint8_t*)0x7fff001fed9e = t548;
    *(uint8_t*)0x7fff001fed9d = t549;
    *(uint8_t*)0x7fff001fed9c = t550;
    *(uint8_t*)0x7fff001fed9b = t551;
    *(uint8_t*)0x7fff001fed9a = t552;
    *(uint8_t*)0x7fff001fed99 = t553;
    *(uint64_t*)0x7fff001fed98 = v3107;

    // 0x140579e34: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3120;

    // 0x140579e43: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t554;
    *(uint8_t*)0x7fff001fed0e = t555;
    *(uint8_t*)0x7fff001fed0d = t556;
    *(uint8_t*)0x7fff001fed0c = t557;
    *(uint8_t*)0x7fff001fed0b = t558;
    *(uint8_t*)0x7fff001fed0a = t559;
    *(uint8_t*)0x7fff001fed09 = t560;
    *(uint64_t*)0x7fff001fed08 = v3133;

    // 0x140579e52: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t561;
    *(uint8_t*)0x7fff001fed06 = t562;
    *(uint8_t*)0x7fff001fed05 = t563;
    *(uint8_t*)0x7fff001fed04 = t564;
    *(uint8_t*)0x7fff001fed03 = t565;
    *(uint8_t*)0x7fff001fed02 = t566;
    *(uint8_t*)0x7fff001fed01 = t567;
    *(uint64_t*)0x7fff001fed00 = v3146;

    // 0x140579e61: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t568;
    *(uint8_t*)0x7fff001fed1e = t569;
    *(uint8_t*)0x7fff001fed1d = t570;
    *(uint8_t*)0x7fff001fed1c = t571;
    *(uint8_t*)0x7fff001fed1b = t572;
    *(uint8_t*)0x7fff001fed1a = t573;
    *(uint8_t*)0x7fff001fed19 = t574;
    *(uint64_t*)0x7fff001fed18 = v3159;

    // 0x140579e70: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t575;
    *(uint8_t*)0x7fff001fed76 = t576;
    *(uint8_t*)0x7fff001fed75 = t577;
    *(uint8_t*)0x7fff001fed74 = t578;
    *(uint8_t*)0x7fff001fed73 = t579;
    *(uint8_t*)0x7fff001fed72 = t580;
    *(uint8_t*)0x7fff001fed71 = t581;
    *(uint64_t*)0x7fff001fed70 = v3172;

    // 0x140579e7f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t582;
    *(uint8_t*)0x7fff001fed5e = t583;
    *(uint8_t*)0x7fff001fed5d = t584;
    *(uint8_t*)0x7fff001fed5c = t585;
    *(uint8_t*)0x7fff001fed5b = t586;
    *(uint8_t*)0x7fff001fed5a = t587;
    *(uint8_t*)0x7fff001fed59 = t588;
    *(uint64_t*)0x7fff001fed58 = v3185;

    // 0x140579ead: mov ecx, r9d
    *(bytes<0>*)<sym> = t589;

    // 0x140579eb0: and ecx, 0x3ffffc
    *(bytes<0>*)<sym> = t590;

    // 0x140579eb6: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t591;
    *(uint8_t*)0x7fff001fee22 = t592;
    *(uint8_t*)0x7fff001fee21 = t593;
    *(uint32_t*)0x7fff001fee20 = v3222;

    // 0x140579eb9: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t589;

    // 0x140579ebd: and r8d, edx
    *(bytes<0>*)<sym> = t594;

    // 0x140579ed4: mov ecx, r10d
    *(bytes<0>*)<sym> = t595;

    // 0x140579ed7: and ecx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x140579ed9: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t597;
    *(uint8_t*)0x7fff001fee1a = t598;
    *(uint8_t*)0x7fff001fee19 = t599;
    *(uint32_t*)0x7fff001fee18 = v3278;

    // 0x140579ede: cmp r14d, r8d
    *(bytes<0>*)<sym> = t600;

    // 0x140579ee5: lea r14d, [rdi + r10]
    *(bytes<0>*)<sym> = t601;

    // 0x140579eec: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x140579efd: and r12d, edx
    *(bytes<0>*)<sym> = t602;

    // 0x140579f0e: add r15d, r13d
    *(bytes<0>*)<sym> = t603;

    // 0x140579f13: cmp r11d, r12d
    *(bytes<0>*)<sym> = t604;

    // 0x140579f1c: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t602;

    // 0x140579f27: and r11d, edi
    *(bytes<0>*)<sym> = t605;

    // 0x140579f2a: or r11d, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x140579f2d: add r11d, r15d
    *(bytes<0>*)<sym> = t607;

    // 0x140579f7b: cmp r15, rcx
    *(bytes<0>*)<sym> = v3483;

    // 0x14057a012: add r9d, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x14057a015: and r9d, edx
    *(bytes<0>*)<sym> = t608;

    // 0x14057a021: cmp dword ptr [rbp - 0x10], r9d
    *(bytes<0>*)<sym> = t609;

    // 0x14057a028: add esi, eax
    *(bytes<0>*)<sym> = t610;

    // 0x14057a02a: add r10d, esi
    *(bytes<0>*)<sym> = t611;

    // 0x14057a02d: and edx, r10d
    *(bytes<0>*)<sym> = t612;

    // 0x14057a03e: add ecx, r13d
    *(bytes<0>*)<sym> = t603;

    // 0x14057a043: cmp dword ptr [rbp - 0x18], edx
    *(bytes<0>*)<sym> = t613;

    // 0x14057a04b: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t614;

    // 0x14057a054: and edx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x14057a056: or edx, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x14057a058: add edx, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x14057a07e: cmp r11, rax
    *(bytes<0>*)<sym> = v3883;

    // 0x14057a0b4: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t618;
    *(uint8_t*)0x7fff001fed2e = t619;
    *(uint8_t*)0x7fff001fed2d = t620;
    *(uint8_t*)0x7fff001fed2c = t621;
    *(uint8_t*)0x7fff001fed2b = t622;
    *(uint8_t*)0x7fff001fed2a = t623;
    *(uint8_t*)0x7fff001fed29 = t624;
    *(uint64_t*)0x7fff001fed28 = v3955;

    // 0x14057a0bb: imul ecx, edx
    *(bytes<0>*)<sym> = t625;

    // 0x14057a0be: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t626;

    // 0x14057a0c1: add esi, 0xeb5d4760
    *(bytes<0>*)<sym> = t627;

    // 0x14057a0c7: add eax, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x14057a0cd: add r10d, 0xeb5d4760
    *(bytes<0>*)<sym> = t629;

    // 0x14057a0e1: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t630;
    *(uint8_t*)0x7fff001fedbe = t631;
    *(uint8_t*)0x7fff001fedbd = t632;
    *(uint8_t*)0x7fff001fedbc = t633;
    *(uint8_t*)0x7fff001fedbb = t634;
    *(uint8_t*)0x7fff001fedba = t635;
    *(uint8_t*)0x7fff001fedb9 = t636;
    *(uint64_t*)0x7fff001fedb8 = v3859;

    // 0x14057a0ed: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t637;
    *(uint8_t*)0x7fff001fedc6 = t638;
    *(uint8_t*)0x7fff001fedc5 = t639;
    *(uint8_t*)0x7fff001fedc4 = t640;
    *(uint8_t*)0x7fff001fedc3 = t641;
    *(uint8_t*)0x7fff001fedc2 = t642;
    *(uint8_t*)0x7fff001fedc1 = t643;
    *(uint64_t*)0x7fff001fedc0 = v4053;

    // 0x14057a102: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t644;
    *(uint8_t*)0x7fff001fee1e = t645;
    *(uint8_t*)0x7fff001fee1d = t646;
    *(uint8_t*)0x7fff001fee1c = t647;
    *(uint8_t*)0x7fff001fee1b = t648;
    *(uint8_t*)0x7fff001fee1a = t649;
    *(uint8_t*)0x7fff001fee19 = t650;
    *(uint64_t*)0x7fff001fee18 = v4086;

    // 0x14057a114: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14057a117: and eax, r15d
    *(bytes<0>*)<sym> = t651;

    // 0x14057a11a: and r10d, r15d
    *(bytes<0>*)<sym> = t651;

    // 0x14057a12a: mov dword ptr [rbp - 0x80], r11d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14057a130: shr edi, 0xd
    *(bytes<0>*)<sym> = t652;

    // 0x14057a139: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14057a141: shr edx, 0xc
    *(bytes<0>*)<sym> = t653;

    // 0x14057a149: cmp bx, ax
    *(bytes<0>*)<sym> = t654;

    // 0x14057a152: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057a15d: add ebx, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x14057a16a: shl ebx, 0xd
    *(bytes<0>*)<sym> = t656;

    // 0x14057a16d: or ebx, r10d
    *(bytes<0>*)<sym> = t657;

    // 0x14057a170: and r8d, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x14057a173: and r9d, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x14057a17c: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14057a17f: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t659;
    *(uint8_t*)0x7fff001fed36 = t660;
    *(uint8_t*)0x7fff001fed35 = t661;
    *(uint8_t*)0x7fff001fed34 = t662;
    *(uint8_t*)0x7fff001fed33 = t663;
    *(uint8_t*)0x7fff001fed32 = t664;
    *(uint8_t*)0x7fff001fed31 = t665;
    *(uint64_t*)0x7fff001fed30 = v3979;

    // 0x14057a188: shr eax, 0x1a
    *(bytes<0>*)<sym> = t666;

    // 0x14057a192: mov dword ptr [rbp - 0x68], r10d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14057a196: shr esi, 0x19
    *(bytes<0>*)<sym> = t667;

    // 0x14057a19c: cmp r11w, r8w
    *(bytes<0>*)<sym> = t668;

    // 0x14057a1a4: add edi, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x14057a1a7: test edi, 0x1fff
    *(bytes<0>*)<sym> = t669;

    // 0x14057a1b7: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057a1c3: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057a1e0: movzx eax, al
    *(bytes<0>*)<sym> = t670;
    *(bytes<0>*)<sym> = t671;

    // 0x14057a1e3: shl eax, 0x1a
    *(bytes<0>*)<sym> = t672;

    // 0x14057a1ec: and ebx, r13d
    *(bytes<0>*)<sym> = t673;

    // 0x14057a1ef: or ebx, eax
    *(bytes<0>*)<sym> = t674;

    // 0x14057a1f1: imul eax, dword ptr [rbp - 0xa0], 0xd858a50d
    *(bytes<0>*)<sym> = t675;

    // 0x14057a20c: shr ecx, 0xc
    *(bytes<0>*)<sym> = t676;

    // 0x14057a215: and edx, r15d
    *(bytes<0>*)<sym> = t677;

    // 0x14057a218: and esi, r15d
    *(bytes<0>*)<sym> = t677;

    // 0x14057a221: shr r9d, 0xd
    *(bytes<0>*)<sym> = t678;

    // 0x14057a22a: cmp word ptr [rbp - 0x10], dx
    *(bytes<0>*)<sym> = t679;

    // 0x14057a233: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057a23a: add r14d, eax
    *(bytes<0>*)<sym> = t680;

    // 0x14057a240: and r11d, r15d
    *(bytes<0>*)<sym> = t681;

    // 0x14057a249: and r15d, r14d
    *(bytes<0>*)<sym> = t682;

    // 0x14057a24c: shl r14d, 0xd
    *(bytes<0>*)<sym> = t683;

    // 0x14057a250: or r14d, esi
    *(bytes<0>*)<sym> = t684;

    // 0x14057a253: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t685;
    *(uint8_t*)0x7fff001fed46 = t686;
    *(uint8_t*)0x7fff001fed45 = t687;
    *(uint8_t*)0x7fff001fed44 = t688;
    *(uint8_t*)0x7fff001fed43 = t689;
    *(uint8_t*)0x7fff001fed42 = t690;
    *(uint8_t*)0x7fff001fed41 = t691;
    *(uint64_t*)0x7fff001fed40 = v4592;

    // 0x14057a25d: shr esi, 0x19
    *(bytes<0>*)<sym> = t692;

    // 0x14057a266: shr edx, 0x1a
    *(bytes<0>*)<sym> = t693;

    // 0x14057a269: cmp word ptr [rbp - 0x80], r11w
    *(bytes<0>*)<sym> = t694;

    // 0x14057a272: add r9d, eax
    *(bytes<0>*)<sym> = t680;

    // 0x14057a275: test r9d, 0x1fff
    *(bytes<0>*)<sym> = t695;

    // 0x14057a286: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057a292: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057a2ac: and r14d, r13d
    *(bytes<0>*)<sym> = t696;

    // 0x14057a2af: movzx eax, dl
    *(bytes<0>*)<sym> = t697;
    *(bytes<0>*)<sym> = t698;

    // 0x14057a2b2: shl eax, 0x1a
    *(bytes<0>*)<sym> = t699;

    // 0x14057a2b5: or r14d, eax
    *(bytes<0>*)<sym> = t700;

    // 0x14057a2b8: sub r14d, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x14057a2c3: add r14d, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x14057a2d7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4922;

    // 0x14057a37e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5103;

    // 0x14057a395: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4980;

    // 0x14057a3bb: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5065;

    // 0x14057a3d2: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5214;

    // 0x14057a413: mov dword ptr [rcx + r8], r14d
    *(uint8_t*)0x7fff001fed83 = t703;
    *(uint8_t*)0x7fff001fed82 = t704;
    *(uint8_t*)0x7fff001fed81 = t705;
    *(uint32_t*)0x7fff001fed80 = v4907;

    // 0x14057a42d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x397fce8879ecc25;

    // 0x14057a434: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5333;

    // 0x14057a449: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5350;

    // 0x14057a491: mov qword ptr [r10 + rdi], rcx
    *(uint8_t*)0x7fff001fed87 = t706;
    *(uint8_t*)0x7fff001fed86 = t707;
    *(uint8_t*)0x7fff001fed85 = t708;
    *(uint8_t*)0x7fff001fed84 = t709;
    *(uint8_t*)0x7fff001fed83 = t710;
    *(uint8_t*)0x7fff001fed82 = t711;
    *(uint8_t*)0x7fff001fed81 = t712;
    *(uint64_t*)0x7fff001fed80 = v5423;

    // 0x14057a4bf: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v5471;

    // 0x14057a4e2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5511;

    // 0x14057a546: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t713;
    *(uint8_t*)0x7fff001fedc6 = t714;
    *(uint8_t*)0x7fff001fedc5 = t715;
    *(uint8_t*)0x7fff001fedc4 = t716;
    *(uint8_t*)0x7fff001fedc3 = t717;
    *(uint8_t*)0x7fff001fedc2 = t718;
    *(uint8_t*)0x7fff001fedc1 = t719;
    *(uint64_t*)0x7fff001fedc0 = v5609;

    // 0x14057a554: mov qword ptr [r12 + r15], rax
    *(uint8_t*)0x7fff001ff027 = t720;
    *(uint8_t*)0x7fff001ff026 = t721;
    *(uint8_t*)0x7fff001ff025 = t722;
    *(uint8_t*)0x7fff001ff024 = t723;
    *(uint8_t*)0x7fff001ff023 = t724;
    *(uint8_t*)0x7fff001ff022 = t725;
    *(uint8_t*)0x7fff001ff021 = t726;
    *(uint64_t*)0x7fff001ff020 = v5630;

    // 0x14057a55c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t727;
    *(uint8_t*)0x7fff001fedce = t728;
    *(uint8_t*)0x7fff001fedcd = t729;
    *(uint8_t*)0x7fff001fedcc = t730;
    *(uint8_t*)0x7fff001fedcb = t731;
    *(uint8_t*)0x7fff001fedca = t732;
    *(uint8_t*)0x7fff001fedc9 = t733;
    *(uint64_t*)0x7fff001fedc8 = v5649;

    // 0x14057a578: cmp rdi, 0x10
    *(bytes<0>*)<sym> = t734;

    // 0x14057a57c: adc eax, 0
    *(bytes<0>*)<sym> = t735;

    // 0x14057a59e: movzx r10d, byte ptr [rax + rdi]
    *(bytes<0>*)<sym> = t736;

    // 0x14057a5c5: cmp rdi, r9
    *(bytes<0>*)<sym> = t737;

    // 0x14057a5c8: adc eax, 0
    *(bytes<0>*)<sym> = t738;

    // 0x14057a5e3: lea r9d, [rax*8]
    *(bytes<0>*)<sym> = t739;

    // 0x14057a611: cmp al, 1
    *(bytes<0>*)<sym> = t740;

    // 0x14057a621: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t741;
    *(uint8_t*)0x7fff001fee2f = t741;

    // 0x14057a668: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = v5428;
    *(uint8_t*)0x7fff001fed4e = v5429;
    *(uint8_t*)0x7fff001fed4d = v5430;
    *(uint8_t*)0x7fff001fed4c = v5431;
    *(uint8_t*)0x7fff001fed4b = v5432;
    *(uint8_t*)0x7fff001fed4a = v5433;
    *(uint8_t*)0x7fff001fed49 = v5434;
    *(uint64_t*)0x7fff001fed48 = v6040;

    // 0x14057a6ba: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6134;

    // 0x14057a746: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6284;

    // 0x14057a827: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t742;
    *(uint8_t*)0x7fff001fedde = t743;
    *(uint8_t*)0x7fff001feddd = t744;
    *(uint8_t*)0x7fff001feddc = t745;
    *(uint8_t*)0x7fff001feddb = t746;
    *(uint8_t*)0x7fff001fedda = t747;
    *(uint8_t*)0x7fff001fedd9 = t748;
    *(uint64_t*)0x7fff001fedd8 = v6547;

    // 0x14057a87a: cmp r8, rax
    *(bytes<0>*)<sym> = t749;

    // 0x14057a885: and eax, esi
    *(bytes<0>*)<sym> = t750;

    // 0x14057a88a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t751;
    *(uint8_t*)0x7fff001fee26 = t752;
    *(uint8_t*)0x7fff001fee25 = t753;
    *(uint8_t*)0x7fff001fee24 = t754;
    *(uint8_t*)0x7fff001fee23 = t755;
    *(uint8_t*)0x7fff001fee22 = t756;
    *(uint8_t*)0x7fff001fee21 = t757;
    *(uint64_t*)0x7fff001fee20 = v6664;

    // 0x14057a991: cmp r8, rcx
    *(bytes<0>*)<sym> = t758;

    // 0x14057a99c: and ecx, esi
    *(bytes<0>*)<sym> = t759;

    // 0x14057a9a1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t760;
    *(uint8_t*)0x7fff001fee06 = t761;
    *(uint8_t*)0x7fff001fee05 = t762;
    *(uint8_t*)0x7fff001fee04 = t763;
    *(uint8_t*)0x7fff001fee03 = t764;
    *(uint8_t*)0x7fff001fee02 = t765;
    *(uint8_t*)0x7fff001fee01 = t766;
    *(uint64_t*)0x7fff001fee00 = v6972;

    // 0x14057a9d4: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t767;
    *(uint8_t*)0x7fff001fede6 = t768;
    *(uint8_t*)0x7fff001fede5 = t769;
    *(uint8_t*)0x7fff001fede4 = t770;
    *(uint8_t*)0x7fff001fede3 = t771;
    *(uint8_t*)0x7fff001fede2 = t772;
    *(uint8_t*)0x7fff001fede1 = t773;
    *(uint64_t*)0x7fff001fede0 = v7043;

    // 0x14057ab13: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7414;

    // 0x14057ab2b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7460;

    // 0x14057ac66: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7806;

    // 0x14057ac7b: and r11d, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x14057acca: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t775;
    *(uint8_t*)0x7fff001fee16 = t776;
    *(uint8_t*)0x7fff001fee15 = t777;
    *(uint8_t*)0x7fff001fee14 = t778;
    *(uint8_t*)0x7fff001fee13 = t779;
    *(uint8_t*)0x7fff001fee12 = t780;
    *(uint8_t*)0x7fff001fee11 = t781;
    *(uint64_t*)0x7fff001fee10 = v7962;

    // 0x14057ad7e: shl esi, cl
    *(bytes<0>*)<sym> = t782;

    // 0x14057ad8e: xor esi, edi
    *(bytes<0>*)<sym> = t783;

    // 0x14057ada3: shr edx, cl
    *(bytes<0>*)<sym> = t784;

    // 0x14057ada8: xor edx, esi
    *(bytes<0>*)<sym> = t785;

    // 0x14057adb8: shl esi, cl
    *(bytes<0>*)<sym> = t786;

    // 0x14057adc7: xor esi, edx
    *(bytes<0>*)<sym> = t787;

    // 0x14057aeb6: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057aebf: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x78433a0b1f;

    // 0x14057aecd: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t788;
    *(uint8_t*)0x7fff001fee46 = t789;
    *(uint8_t*)0x7fff001fee45 = t790;
    *(uint8_t*)0x7fff001fee44 = t791;
    *(uint8_t*)0x7fff001fee43 = t792;
    *(uint8_t*)0x7fff001fee42 = t793;
    *(uint8_t*)0x7fff001fee41 = t794;
    *(uint64_t*)0x7fff001fee40 = v8605;

    // 0x14057aed0: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t795;
    *(uint8_t*)0x7fff001fee4e = t796;
    *(uint8_t*)0x7fff001fee4d = t797;
    *(uint8_t*)0x7fff001fee4c = t798;
    *(uint8_t*)0x7fff001fee4b = t799;
    *(uint8_t*)0x7fff001fee4a = t800;
    *(uint8_t*)0x7fff001fee49 = t801;
    *(uint64_t*)0x7fff001fee48 = v8476;

    // 0x14057af10: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t802;
    *(uint8_t*)0x7fff001fee76 = t803;
    *(uint8_t*)0x7fff001fee75 = t804;
    *(uint8_t*)0x7fff001fee74 = t805;
    *(uint8_t*)0x7fff001fee73 = t806;
    *(uint8_t*)0x7fff001fee72 = t807;
    *(uint8_t*)0x7fff001fee71 = t808;
    *(uint64_t*)0x7fff001fee70 = v8715;

    // 0x14057af20: mov esi, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x14057af22: or esi, edx
    *(bytes<0>*)<sym> = t810;

    // 0x14057af2f: cmp rdi, r10
    *(bytes<0>*)<sym> = t811;

    // 0x14057af36: add r8d, ecx
    *(bytes<0>*)<sym> = t812;

    // 0x14057af3f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t813;

    // 0x14057af42: sbb r8d, esi
    *(bytes<0>*)<sym> = t814;

    // 0x14057af45: add r8d, edx
    *(bytes<0>*)<sym> = t815;

    // 0x14057af95: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t816;
    *(uint8_t*)0x7fff001fef2e = t817;
    *(uint8_t*)0x7fff001fef2d = t818;
    *(uint8_t*)0x7fff001fef2c = t819;
    *(uint8_t*)0x7fff001fef2b = t820;
    *(uint8_t*)0x7fff001fef2a = t821;
    *(uint8_t*)0x7fff001fef29 = t822;
    *(uint64_t*)0x7fff001fef28 = v8910;

    // 0x14057afd6: movzx edi, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t823;

    // 0x14057afee: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t824;
    *(uint8_t*)0x7fff001fef36 = t825;
    *(uint8_t*)0x7fff001fef35 = t826;
    *(uint8_t*)0x7fff001fef34 = t827;
    *(uint8_t*)0x7fff001fef33 = t828;
    *(uint8_t*)0x7fff001fef32 = t829;
    *(uint8_t*)0x7fff001fef31 = t830;
    *(uint64_t*)0x7fff001fef30 = v9014;

    // 0x14057b022: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t831;
    *(uint8_t*)0x7fff001fef3e = t832;
    *(uint8_t*)0x7fff001fef3d = t833;
    *(uint8_t*)0x7fff001fef3c = t834;
    *(uint8_t*)0x7fff001fef3b = t835;
    *(uint8_t*)0x7fff001fef3a = t836;
    *(uint8_t*)0x7fff001fef39 = t837;
    *(uint64_t*)0x7fff001fef38 = v9079;

    // 0x14057b061: mov qword ptr [r9 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t838;
    *(uint8_t*)0x7fff001fef46 = t839;
    *(uint8_t*)0x7fff001fef45 = t840;
    *(uint8_t*)0x7fff001fef44 = t841;
    *(uint8_t*)0x7fff001fef43 = t842;
    *(uint8_t*)0x7fff001fef42 = t843;
    *(uint8_t*)0x7fff001fef41 = t844;
    *(uint64_t*)0x7fff001fef40 = v9141;

    // 0x14057b09c: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t845;
    *(uint8_t*)0x7fff001fef96 = t846;
    *(uint8_t*)0x7fff001fef95 = t847;
    *(uint8_t*)0x7fff001fef94 = t848;
    *(uint8_t*)0x7fff001fef93 = t849;
    *(uint8_t*)0x7fff001fef92 = t850;
    *(uint8_t*)0x7fff001fef91 = t851;
    *(uint64_t*)0x7fff001fef90 = v9203;

    // 0x14057b0c0: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t852;
    *(uint8_t*)0x7fff001fef9e = t853;
    *(uint8_t*)0x7fff001fef9d = t854;
    *(uint8_t*)0x7fff001fef9c = t855;
    *(uint8_t*)0x7fff001fef9b = t856;
    *(uint8_t*)0x7fff001fef9a = t857;
    *(uint8_t*)0x7fff001fef99 = t858;
    *(uint64_t*)0x7fff001fef98 = v9239;

    // 0x14057b15c: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t859;
    *(uint8_t*)0x7fff001fefb6 = t860;
    *(uint8_t*)0x7fff001fefb5 = t861;
    *(uint8_t*)0x7fff001fefb4 = t862;
    *(uint8_t*)0x7fff001fefb3 = t863;
    *(uint8_t*)0x7fff001fefb2 = t864;
    *(uint8_t*)0x7fff001fefb1 = t865;
    *(uint64_t*)0x7fff001fefb0 = v9422;

    // 0x14057b1b8: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t866;
    *(uint8_t*)0x7fff001fefde = t867;
    *(uint8_t*)0x7fff001fefdd = t868;
    *(uint8_t*)0x7fff001fefdc = t869;
    *(uint8_t*)0x7fff001fefdb = t870;
    *(uint8_t*)0x7fff001fefda = t871;
    *(uint8_t*)0x7fff001fefd9 = t872;
    *(uint64_t*)0x7fff001fefd8 = v9519;

    // 0x14048c432: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14048c437;

    // 0x14048c43f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14048c443;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;
```
