# Devirtualized pseudocode — chain bdll_1803e598a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e598a` |
| seed | `0xb50418a496d6c2a9` |
| insns_emulated | `4000` |
| expected_insns | `1455` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16c2639fc1aa77fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1401 |
| raw mem_writes | 6346 |
| stmts after lifting | 2947 |
| constant-only writes before fold | 1551 |
| constant-only writes after fold  | 1551 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 909 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.29 |

## Final register state (meta.final_regs)

```
   rax = 0x26a5a5b2
   rcx = 0x1a575aa
   rdx = 0x26a5a5b2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x16c2639fc1aa77fc
```

## CSE common sub-expressions

```
    t1 = (v3306 ^ v3304)
    t2 = (v3308 * v3304)
    t3 = (v3319 >> 0x3c)
    t4 = (v3328 >> 0x20)
    t5 = (v3330 >> (zext<64>(extract<7:0>(v3321)) & 0x3f))
    t6 = (v3337 ^ v3315)
    t7 = (v3344 * v3304)
    t8 = (v3357 ^ v3355)
    t9 = (v3361 * v3355)
   t10 = (v3372 >> 0x3c)
   t11 = (v3381 >> 0x20)
   t12 = (v3383 >> (zext<64>(extract<7:0>(v3374)) & 0x3f))
   t13 = (v3390 ^ v3368)
   t14 = (v3397 * v3355)
   t15 = (v3404 ^ v3351)
   t16 = (v3417 ^ v3408)
   t17 = (v3441 ^ v3439)
   t18 = (v3456 * v3439)
   t19 = (v3467 >> 0x3c)
   t20 = (v3476 >> 0x20)
   t21 = (v3478 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t22 = (v3485 ^ v3463)
   t23 = (v3492 * v3439)
   t24 = (v3499 ^ v3415)
   t25 = (v3523 ^ v3503)
   t26 = (v3604 * v3591)
   t27 = (v3610 >> 0x16)
   t28 = (v3630 >> 0x2c)
   t29 = (v3722 | v3426)
   t30 = concat(0x0, ((v3729 == 1) ? 0x1 : 0x0))
   t31 = (v3735 ^ v3733)
   t32 = (v3737 * v3733)
   t33 = (v3748 >> 0x3c)
   t34 = (v3757 >> 0x20)
   t35 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t36 = (v3766 ^ v3744)
   t37 = (v3773 * v3733)
   t38 = (v3780 ^ v3510)
   t39 = (v3791 ^ v3784)
   t40 = concat(0x0, ((v3798 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3815)
   t42 = zext<?>(v3873)
   t43 = zext<?>(v3884)
   t44 = zext<?>(v3894)
   t45 = zext<?>(v3903)
   t46 = concat(0x0, (((~(v3929) & ~(v3933)) == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, ((v3949 == 0) ? 0x1 : 0x0))
   t48 = zext<?>(v3953)
   t49 = zext<?>(v3958)
   t50 = zext<?>(v3967)
   t51 = (v3968 << 0x16)
   t52 = (v3904 | v3978)
   t53 = zext<?>(v3992)
   t54 = zext<?>(v4001)
   t55 = zext<?>(v4009)
   t56 = concat(0x0, (((~(v4033) & ~(v4037)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4041)
   t58 = concat(0x0, ((v4062 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4066)
   t60 = zext<?>(v4074)
   t61 = concat(0x0, ((v4101 == 0) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v4101 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4107)
   t64 = zext<?>(v4115)
   t65 = zext<?>(v4123)
   t66 = zext<?>(v4132)
   t67 = zext<?>(v4141)
   t68 = (v4142 << 0x2c)
   t69 = (v3985 & v4157)
   t70 = (v4159 | v4150)
   t71 = (v4175 ^ v4173)
   t72 = (v4190 * v4173)
   t73 = (v4201 >> 0x3c)
   t74 = (v4210 >> 0x20)
   t75 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t76 = (v4219 ^ v4197)
   t77 = (v4177 ^ v4233)
   t78 = (v4235 * v4233)
   t79 = (v4246 >> 0x3c)
   t80 = (v4255 >> 0x20)
   t81 = (v4257 >> (zext<64>(extract<7:0>(v4248)) & 0x3f))
   t82 = (v4226 * v4173)
   t83 = (v4264 ^ v4242)
   t84 = (v4275 * v4233)
   t85 = (v4286 ^ v4271)
   t86 = zext<?>(v4295)
   t87 = (v4303 ^ v4288)
   t88 = (v4312 + v4305)
   t89 = zext<?>(v4322)
   t90 = zext<?>(v4330)
   t91 = zext<?>(v4335)
   t92 = (v4314 >> 0x16)
   t93 = zext<?>(v4370)
   t94 = zext<?>(v4438)
   t95 = concat(extract<63:8>(v4439), (extract<7:0>(v4288) ^ 0xe0))
   t96 = concat(extract<63:8>(v4439), ((extract<7:0>(v4288) ^ 0xe0) + 0xa2))
   t97 = zext<?>(v4456)
   t98 = concat(extract<63:8>(v4457), (((extract<7:0>(v4288) ^ 0xe0) + 0xa2) & 0x1f))
   t99 = concat(extract<63:8>(v4288), (extract<7:0>(v4288) ^ 0xbb))
  t100 = concat(extract<63:8>(v4288), ((extract<7:0>(v4288) ^ 0xbb) + 0xe7))
  t101 = zext<?>(v4481)
  t102 = zext<?>(v4489)
  t103 = zext<?>(v4494)
  t104 = zext<?>(v4607)
  t105 = zext<?>(v4616)
  t106 = zext<?>(v4640)
  t107 = concat(0x0, (((~(v4659) & ~(v4663)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v4667)
  t109 = zext<?>(v4688)
  t110 = concat(0x0, (((~(v4705) & ~(v4709)) == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, ((v4725 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4729)
  t113 = zext<?>(v4737)
  t114 = zext<?>(v4745)
  t115 = zext<?>(v4756)
  t116 = zext<?>(v4764)
  t117 = concat(extract<63:8>(v4765), (extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)))
  t118 = zext<?>(v4780)
  t119 = zext<?>(v4783)
  t120 = concat(extract<63:8>(v4765), ((extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)) | ((extract<7:0>(v4288) ^ 0xbb) + 0xe7)))
  t121 = concat(extract<63:8>(v4784), (extract<7:0>((v4772 + v4473)) - ((extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)) | ((extract<7:0>(v4288) ^ 0xbb) + 0xe7))))
  t122 = concat(extract<63:8>(v4781), ((extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)) & 0x1f))
  t123 = concat(extract<63:8>(v4793), (extract<7:0>((v4772 + v4473)) & 0x1f))
  t124 = concat(extract<63:8>(v4288), (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5))
  t125 = concat(extract<63:8>(v4439), (((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5))
  t126 = concat(extract<63:8>(v4439), ((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)))
  t127 = zext<?>(v4847)
  t128 = concat(extract<63:8>(v4848), (((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) | (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)))
  t129 = concat(extract<63:8>(v4439), ((((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) + (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)) + zext<?>(v4859)))
  t130 = concat(extract<63:8>(v4784), ((extract<7:0>((v4772 + v4473)) - ((extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)) | ((extract<7:0>(v4288) ^ 0xbb) + 0xe7))) & 0x1f))
  t131 = concat(extract<63:8>(v4439), (((((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) + (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)) + zext<?>(v4859)) - ((((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) | (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)) + zext<?>(v4882))))
  t132 = concat(extract<63:8>(v4439), ((((((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) + (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)) + zext<?>(v4859)) - ((((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) | (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)) + zext<?>(v4882))) << 0x5))
  t133 = concat(extract<63:8>(v4439), (((((((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) + (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)) + zext<?>(v4859)) - ((((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) | (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)) + zext<?>(v4882))) << 0x5) | ((extract<7:0>((v4772 + v4473)) - ((extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)) | ((extract<7:0>(v4288) ^ 0xbb) + 0xe7))) & 0x1f)))
  t134 = zext<?>(v4910)
  t135 = zext<?>(v4918)
  t136 = zext<?>(v4926)
  t137 = zext<?>(v4934)
  t138 = zext<?>(v4942)
  t139 = zext<?>(v4961)
  t140 = (v4980 * v4962)
  t141 = (v5005 * v3816)
  t142 = (v5007 + v2234)
  t143 = zext<?>(v6252)
  t144 = zext<?>(v6257)
  t145 = zext<?>(v6267)
  t146 = zext<?>(v6276)
  t147 = (v6284 >> 0x16)
  t148 = zext<?>(v6297)
  t149 = zext<?>(v6300)
  t150 = concat(0x0, (((~(v6317) & ~(v6321)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6325)
  t152 = zext<?>(v6334)
  t153 = (v6335 << 0x16)
  t154 = (v6277 | v6339)
  t155 = zext<?>(v6353)
  t156 = (v6286 >> 0x2c)
  t157 = zext<?>(v6368)
  t158 = concat(0x0, (((~(v6386) & ~(v6390)) == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, ((v6406 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6410)
  t161 = zext<?>(v6418)
  t162 = zext<?>(v6426)
  t163 = (v6427 << 0x2c)
  t164 = (v6346 & v6442)
  t165 = (v6444 - v6451)
  t166 = (v6453 + v6435)
  t167 = (v6461 - v6246)
  t168 = (v7101 ^ v7097)
  t169 = (v7103 * v7097)
  t170 = (v7114 >> 0x3c)
  t171 = (v7123 >> 0x20)
  t172 = (v7125 >> (zext<64>(extract<7:0>(v7116)) & 0x3f))
  t173 = (v7132 ^ v7110)
  t174 = (v7158 * v7097)
  t175 = (v7165 ^ v3415)
  t176 = (v7218 + v7169)
  t177 = (v7220 * v3816)
  t178 = (v7239 - v7246)
  t179 = (v7258 + v7250)
  t180 = (v7272 ^ v7268)
  t181 = (v7274 * v7268)
  t182 = (v7285 >> 0x3c)
  t183 = (v7294 >> 0x20)
  t184 = (v7296 >> (zext<64>(extract<7:0>(v7287)) & 0x3f))
  t185 = (v7310 + v7246)
  t186 = (v7303 ^ v7281)
  t187 = (v7322 * v7268)
  t188 = (v7335 ^ v7333)
  t189 = (v7337 * v7333)
  t190 = (v7348 >> 0x3c)
  t191 = (v7357 >> 0x20)
  t192 = (v7359 >> (zext<64>(extract<7:0>(v7350)) & 0x3f))
  t193 = (v7366 ^ v7344)
  t194 = (v7373 * v7333)
  t195 = (v7406 - v7314)
  t196 = (v7420 ^ v7380)
  t197 = (v7422 - v7440)
  t198 = (v7463 ^ v7461)
  t199 = (v7465 * v7461)
  t200 = (v7476 >> 0x3c)
  t201 = (v7485 >> 0x20)
  t202 = (v7487 >> (zext<64>(extract<7:0>(v7478)) & 0x3f))
  t203 = (v7501 + v7453)
  t204 = (v7494 ^ v7472)
  t205 = (v7511 * v7461)
  t206 = (v7518 ^ v7380)
  t207 = (v7529 ^ v7522)
  t208 = concat(0x0, ((v7543 == 0) ? 0x1 : 0x0))
  t209 = (v7560 ^ v7558)
  t210 = (v7562 * v7558)
  t211 = (v7573 >> 0x3c)
  t212 = (v7582 >> 0x20)
  t213 = (v7584 >> (zext<64>(extract<7:0>(v7575)) & 0x3f))
  t214 = (v7591 ^ v7569)
  t215 = (v7598 * v7558)
  t216 = (v7605 ^ v7380)
  t217 = (v7616 ^ v7609)
  t218 = concat(0x0, ((v7630 == 0) ? 0x1 : 0x0))
  t219 = (v7625 | v7538)
  t220 = concat(extract<63:8>(v7538), ((v7650 == 1) ? 0x1 : 0x0))
  t221 = (v7656 ^ v7654)
  t222 = (v7658 * v7654)
  t223 = (v7669 >> 0x3c)
  t224 = (v7678 >> 0x20)
  t225 = (v7680 >> (zext<64>(extract<7:0>(v7671)) & 0x3f))
  t226 = (v7687 ^ v7665)
  t227 = (v7694 * v7654)
  t228 = (v7701 ^ v7380)
  t229 = concat(extract<63:8>(v7538), 0x0)
  t230 = concat(0x0, ((v7734 == 0) ? 0x1 : 0x0))
  t231 = concat(0x0, ((v7734 == 1) ? 0x1 : 0x0))
  t232 = (v7777 ^ v7775)
  t233 = (v7779 * v7775)
  t234 = (v7790 >> 0x3c)
  t235 = (v7799 >> 0x20)
  t236 = (v7801 >> (zext<64>(extract<7:0>(v7792)) & 0x3f))
  t237 = (v7817 ^ v7815)
  t238 = (v7819 * v7815)
  t239 = (v7830 >> 0x3c)
  t240 = (v7839 >> 0x20)
  t241 = (v7841 >> (zext<64>(extract<7:0>(v7832)) & 0x3f))
  t242 = (v7808 ^ v7786)
  t243 = (v7855 * v7775)
  t244 = (v7848 ^ v7826)
  t245 = (v7866 * v7815)
  t246 = (v7862 ^ v7873)
  t247 = (v7884 ^ v7877)
  t248 = (v7895 ^ v7893)
  t249 = (v7897 * v7893)
  t250 = (v7908 >> 0x3c)
  t251 = (v7917 >> 0x20)
  t252 = (v7919 >> (zext<64>(extract<7:0>(v7910)) & 0x3f))
  t253 = (v7926 ^ v7904)
  t254 = (v7933 * v7893)
  t255 = (v7940 ^ v7873)
  t256 = (v7951 ^ v7944)
  t257 = (v7953 | v7886)
  t258 = concat(0x18a93a32add6a5, ((v7969 == 1) ? 0x1 : 0x0))
  t259 = (v7982 ^ v7980)
  t260 = (v7984 * v7980)
  t261 = (v7995 >> 0x3c)
  t262 = (v8004 >> 0x20)
  t263 = (v8006 >> (zext<64>(extract<7:0>(v7997)) & 0x3f))
  t264 = (v8013 ^ v7991)
  t265 = (v8020 * v7980)
  t266 = (v8027 ^ v7873)
  t267 = concat(0x0, ((v8046 == 1) ? 0x1 : 0x0))
  t268 = (v8074 ^ v8072)
  t269 = (v8076 * v8072)
  t270 = (v8087 >> 0x3c)
  t271 = (v8096 >> 0x20)
  t272 = (v8098 >> (zext<64>(extract<7:0>(v8089)) & 0x3f))
  t273 = (v8105 ^ v8083)
  t274 = (v8112 * v8072)
  t275 = (v8119 ^ v7873)
  t276 = (v8141 - v7314)
  t277 = (v8209 + v8159)
  t278 = (v8397 - v8389)
  t279 = (v8584 - v7314)
  t280 = (v8626 + v8618)
  t281 = (v8389 + v5164)
  t282 = (v8705 | v3419)
  t283 = (v8716 - v8698)
  t284 = (v8707 | v3525)
  t285 = concat(0x0, ((v8747 == 0) ? 0x1 : 0x0))
  t286 = (v8804 * v8714)
  t287 = (v8806 - v8698)
  t288 = (v8866 + v8669)
  t289 = (v8868 + 0x55ca1)
  t290 = (v8919 & v5203)
  t291 = (v8936 | v3816)
  t292 = (v8928 * v8938)
  t293 = (v8951 - v8945)
  t294 = -(v9016)
  t295 = (v9018 * v8938)
  t296 = zext<?>(v9032)
  t297 = zext<?>(v9044)
  t298 = concat(0x0, ((v9050 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v9056)
  t300 = (v9065 << 0x16)
  t301 = (v9045 | v9067)
  t302 = concat(0x0, ((v9093 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v9097)
  t304 = zext<?>(v9105)
  t305 = (v9074 & v9114)
  t306 = (v9106 << 0x2c)
  t307 = (v9116 | v9123)
  t308 = (v9137 * v9130)
  t309 = (v9026 + v9016)
  t310 = (v9139 - v9143)
  t311 = (v9030 - v9143)
  t312 = (v9198 * v9200)
  t313 = (v9206 * v9200)
  t314 = (v9202 - v9143)
  t315 = (v9208 - v9143)
  t316 = (v9323 * v4962)
  t317 = (v9329 | v7632)
  t318 = (v9351 | v7545)
  t319 = (v9358 | v9331)
  t320 = (v9365 * v4986)
  t321 = (v9372 + v9325)
  t322 = (v9399 - v9406)
  t323 = (v9416 + v9408)
  t324 = (v9458 - v9460)
  t325 = (v9462 - v9451)
  t326 = (v9478 + v9470)
  t327 = (v9575 * v4943)
  t328 = (v9766 * v3816)
  t329 = (v9772 + v9768)
  t330 = (v9768 - v9782)
  t331 = (v9794 + v9786)
  t332 = (v9834 + v9826)
  t333 = (v10036 + v8123)
  t334 = (v10174 - v10176)
  t335 = (v10176 + v9810)
  t336 = (v10194 + v10186)
  t337 = (v10229 + v10237)
  t338 = (v10253 + v10245)
  t339 = (v10267 + v10237)
  t340 = (v9782 + v5011)
  t341 = (v10335 + v10327)
  t342 = (v10337 + v8876)
  t343 = (v10533 * v10531)
  t344 = (v10539 >> 0x20)
  t345 = (v10548 >> 0x3c)
  t346 = (v10541 >> (zext<64>(extract<7:0>(v10550)) & 0x3f))
  t347 = (v10557 ^ v10535)
  t348 = (v10564 * v10531)
  t349 = (v10571 ^ v10395)
  t350 = (v10582 | v10529)
  t351 = (v10607 * v10575)
  t352 = (v10395 ^ v10613)
  t353 = (v10615 ^ v10609)
  t354 = (v10629 & v10622)
  t355 = (v10622 >> 0x27)
  t356 = (v10645 * v10575)
  t357 = (v10651 - v10647)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2050)
  t366 = extract<55:48>(v2050)
  t367 = extract<47:40>(v2050)
  t368 = extract<39:32>(v2050)
  t369 = extract<31:24>(v2050)
  t370 = extract<23:16>(v2050)
  t371 = extract<15:8>(v2050)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2048)
  t380 = extract<55:48>(v2048)
  t381 = extract<47:40>(v2048)
  t382 = extract<39:32>(v2048)
  t383 = extract<31:24>(v2048)
  t384 = extract<23:16>(v2048)
  t385 = extract<15:8>(v2048)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2054)
  t401 = extract<55:48>(v2054)
  t402 = extract<47:40>(v2054)
  t403 = extract<39:32>(v2054)
  t404 = extract<31:24>(v2054)
  t405 = extract<23:16>(v2054)
  t406 = extract<15:8>(v2054)
  t407 = extract<63:56>(v2051)
  t408 = extract<55:48>(v2051)
  t409 = extract<47:40>(v2051)
  t410 = extract<39:32>(v2051)
  t411 = extract<31:24>(v2051)
  t412 = extract<23:16>(v2051)
  t413 = extract<15:8>(v2051)
  t414 = extract<63:56>(v2247)
  t415 = extract<55:48>(v2247)
  t416 = extract<47:40>(v2247)
  t417 = extract<39:32>(v2247)
  t418 = extract<31:24>(v2247)
  t419 = extract<23:16>(v2247)
  t420 = extract<15:8>(v2247)
  t421 = extract<63:56>(v2058)
  t422 = extract<55:48>(v2058)
  t423 = extract<47:40>(v2058)
  t424 = extract<39:32>(v2058)
  t425 = extract<31:24>(v2058)
  t426 = extract<23:16>(v2058)
  t427 = extract<15:8>(v2058)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2057)
  t436 = extract<55:48>(v2057)
  t437 = extract<47:40>(v2057)
  t438 = extract<39:32>(v2057)
  t439 = extract<31:24>(v2057)
  t440 = extract<23:16>(v2057)
  t441 = extract<15:8>(v2057)
  t442 = extract<63:56>(v3419)
  t443 = extract<55:48>(v3419)
  t444 = extract<47:40>(v3419)
  t445 = extract<39:32>(v3419)
  t446 = extract<31:24>(v3419)
  t447 = extract<23:16>(v3419)
  t448 = extract<15:8>(v3419)
  t449 = extract<63:56>(v3359)
  t450 = extract<55:48>(v3359)
  t451 = extract<47:40>(v3359)
  t452 = extract<39:32>(v3359)
  t453 = extract<31:24>(v3359)
  t454 = extract<23:16>(v3359)
  t455 = extract<15:8>(v3359)
  t456 = extract<63:56>(v3415)
  t457 = extract<55:48>(v3415)
  t458 = extract<47:40>(v3415)
  t459 = extract<39:32>(v3415)
  t460 = extract<31:24>(v3415)
  t461 = extract<23:16>(v3415)
  t462 = extract<15:8>(v3415)
  t463 = extract<63:56>(v3525)
  t464 = extract<55:48>(v3525)
  t465 = extract<47:40>(v3525)
  t466 = extract<39:32>(v3525)
  t467 = extract<31:24>(v3525)
  t468 = extract<23:16>(v3525)
  t469 = extract<15:8>(v3525)
  t470 = extract<63:56>(v3591)
  t471 = extract<55:48>(v3591)
  t472 = extract<47:40>(v3591)
  t473 = extract<39:32>(v3591)
  t474 = extract<31:24>(v3591)
  t475 = extract<23:16>(v3591)
  t476 = extract<15:8>(v3591)
  t477 = extract<63:56>(v3612)
  t478 = extract<55:48>(v3612)
  t479 = extract<47:40>(v3612)
  t480 = extract<39:32>(v3612)
  t481 = extract<31:24>(v3612)
  t482 = extract<23:16>(v3612)
  t483 = extract<15:8>(v3612)
  t484 = extract<63:56>(v3634)
  t485 = extract<55:48>(v3634)
  t486 = extract<47:40>(v3634)
  t487 = extract<39:32>(v3634)
  t488 = extract<31:24>(v3634)
  t489 = extract<23:16>(v3634)
  t490 = extract<15:8>(v3634)
  t491 = extract<63:56>(v3793)
  t492 = extract<55:48>(v3793)
  t493 = extract<47:40>(v3793)
  t494 = extract<39:32>(v3793)
  t495 = extract<31:24>(v3793)
  t496 = extract<23:16>(v3793)
  t497 = extract<15:8>(v3793)
  t498 = (extract<31:0>(v3813) & extract<31:0>(v3731))
  t499 = extract<63:56>(v3816)
  t500 = extract<55:48>(v3816)
  t501 = extract<47:40>(v3816)
  t502 = extract<39:32>(v3816)
  t503 = extract<31:24>(v3815)
  t504 = extract<23:16>(v3815)
  t505 = extract<15:8>(v3815)
  t506 = extract<63:56>(v3632)
  t507 = extract<55:48>(v3632)
  t508 = extract<47:40>(v3632)
  t509 = extract<39:32>(v3632)
  t510 = extract<31:24>(v3632)
  t511 = extract<23:16>(v3632)
  t512 = extract<15:8>(v3632)
  t513 = -(extract<31:0>(v3632))
  t514 = (v3873 & 0x3fffff)
  t515 = -(extract<31:0>(v3860))
  t516 = (v3894 & 0x3fffff)
  t517 = (v3884 - v3903)
  t518 = extract<31:0>((v3612 + v3951))
  t519 = -(v3953)
  t520 = (v3958 + extract<31:0>(v3935))
  t521 = (v3992 & 0x3fffff)
  t522 = (v3967 & 0x3fffff)
  t523 = (v4001 - v4009)
  t524 = extract<31:0>(v3935)
  t525 = (v4041 & 0x3fffff)
  t526 = (extract<31:0>(v4064) & extract<31:0>(v3935))
  t527 = (v4066 | extract<31:0>(v4039))
  t528 = (extract<31:0>(v4105) & extract<31:0>(v3951))
  t529 = (v4107 | extract<31:0>(v4103))
  t530 = (v4115 + extract<31:0>(v3634))
  t531 = -(v4123)
  t532 = (v4132 + v4074)
  t533 = extract<63:56>(v4166)
  t534 = extract<55:48>(v4166)
  t535 = extract<47:40>(v4166)
  t536 = extract<39:32>(v4166)
  t537 = extract<31:24>(v4166)
  t538 = extract<23:16>(v4166)
  t539 = extract<15:8>(v4166)
  t540 = (extract<31:0>(v4271) ^ extract<31:0>(v4282))
  t541 = (0x3ff800 & extract<31:0>(v4314))
  t542 = extract<31:0>(v4314)
  t543 = (v4330 & 0x7ff)
  t544 = (v4322 >> 0xb)
  t545 = extract<31:0>(v4288)
  t546 = extract<31:0>(v4448)
  t547 = (v4295 ^ 0x817f5423)
  t548 = extract<31:0>((0x57802fb5 + v4482))
  t549 = (v4489 >> 0x16)
  t550 = (v4481 + 0x57802fb5)
  t551 = (v4489 >> 0xb)
  t552 = (v4607 & 0x7ff)
  t553 = -(extract<15:0>(v4640))
  t554 = (v4616 + extract<31:0>(v4665))
  t555 = (v4667 & 0x7ff)
  t556 = -(extract<15:0>(v4688))
  t557 = (extract<31:0>(v4727) & extract<31:0>(v4665))
  t558 = (v4729 | extract<31:0>(v4711))
  t559 = (v4737 + v4494)
  t560 = (v4745 >> 0x6)
  t561 = (v4756 & 0xf)
  t562 = extract<31:0>(v4772)
  t563 = extract<31:0>((v4772 + v4473))
  t564 = (((extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)) & 0x1f) - (((extract<7:0>(v4288) ^ 0xe0) + 0xa2) & 0x1f))
  t565 = extract<31:0>(v4839)
  t566 = ((extract<7:0>((v4772 + v4473)) & 0x1f) - ((extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)) & 0x1f))
  t567 = ((extract<7:0>((v4772 + v4473)) & 0x1f) - ((extract<7:0>((v4772 + v4473)) - ((extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)) | ((extract<7:0>(v4288) ^ 0xbb) + 0xe7))) & 0x1f))
  t568 = (v4667 << 0xb)
  t569 = (v4910 | v4640)
  t570 = (v4745 << 0x16)
  t571 = (v4918 & 0x3fffff)
  t572 = (v4934 | v4926)
  t573 = extract<63:56>(v4943)
  t574 = extract<55:48>(v4943)
  t575 = extract<47:40>(v4943)
  t576 = extract<39:32>(v4943)
  t577 = extract<31:24>(v4942)
  t578 = extract<23:16>(v4942)
  t579 = extract<15:8>(v4942)
  t580 = (v4942 >> (zext<32>((((((((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) + (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)) + zext<?>(v4859)) - ((((((extract<7:0>(v4288) ^ 0xe0) + 0xa2) >> 0x5) + zext<?>(v4833)) | (((extract<7:0>(v4288) ^ 0xbb) + 0xe7) >> 0x5)) + zext<?>(v4882))) << 0x5) | ((extract<7:0>((v4772 + v4473)) - ((extract<7:0>(v4764) + ((extract<7:0>(v4288) ^ 0xe0) + 0xa2)) | ((extract<7:0>(v4288) ^ 0xbb) + 0xe7))) & 0x1f))) & 0x1f))
  t581 = extract<63:56>(v4962)
  t582 = extract<55:48>(v4962)
  t583 = extract<47:40>(v4962)
  t584 = extract<39:32>(v4962)
  t585 = extract<31:24>(v4961)
  t586 = extract<23:16>(v4961)
  t587 = extract<15:8>(v4961)
  t588 = extract<63:56>(v4986)
  t589 = extract<55:48>(v4986)
  t590 = extract<47:40>(v4986)
  t591 = extract<39:32>(v4986)
  t592 = extract<31:24>(v4986)
  t593 = extract<23:16>(v4986)
  t594 = extract<15:8>(v4986)
  t595 = extract<63:56>(v5011)
  t596 = extract<55:48>(v5011)
  t597 = extract<47:40>(v5011)
  t598 = extract<39:32>(v5011)
  t599 = extract<31:24>(v5011)
  t600 = extract<23:16>(v5011)
  t601 = extract<15:8>(v5011)
  t602 = extract<63:56>(v5177)
  t603 = extract<55:48>(v5177)
  t604 = extract<47:40>(v5177)
  t605 = extract<39:32>(v5177)
  t606 = extract<31:24>(v5177)
  t607 = extract<23:16>(v5177)
  t608 = extract<15:8>(v5177)
  t609 = extract<63:56>(v5190)
  t610 = extract<55:48>(v5190)
  t611 = extract<47:40>(v5190)
  t612 = extract<39:32>(v5190)
  t613 = extract<31:24>(v5190)
  t614 = extract<23:16>(v5190)
  t615 = extract<15:8>(v5190)
  t616 = extract<63:56>(v5203)
  t617 = extract<55:48>(v5203)
  t618 = extract<47:40>(v5203)
  t619 = extract<39:32>(v5203)
  t620 = extract<31:24>(v5203)
  t621 = extract<23:16>(v5203)
  t622 = extract<15:8>(v5203)
  t623 = extract<63:56>(v5216)
  t624 = extract<55:48>(v5216)
  t625 = extract<47:40>(v5216)
  t626 = extract<39:32>(v5216)
  t627 = extract<31:24>(v5216)
  t628 = extract<23:16>(v5216)
  t629 = extract<15:8>(v5216)
  t630 = extract<63:56>(v5229)
  t631 = extract<55:48>(v5229)
  t632 = extract<47:40>(v5229)
  t633 = extract<39:32>(v5229)
  t634 = extract<31:24>(v5229)
  t635 = extract<23:16>(v5229)
  t636 = extract<15:8>(v5229)
  t637 = extract<63:56>(v5242)
  t638 = extract<55:48>(v5242)
  t639 = extract<47:40>(v5242)
  t640 = extract<39:32>(v5242)
  t641 = extract<31:24>(v5242)
  t642 = extract<23:16>(v5242)
  t643 = extract<15:8>(v5242)
  t644 = extract<31:0>(v6250)
  t645 = (v6252 & 0x3fffff)
  t646 = (extract<31:0>(v6250) + extract<31:0>(v6265))
  t647 = (v6267 & 0x3fffff)
  t648 = extract<31:0>(v6295)
  t649 = (v6297 & 0x3fffff)
  t650 = (v6257 - v6276)
  t651 = (extract<31:0>(v6288) + extract<31:0>(v6323))
  t652 = extract<31:0>((v6326 + v6295))
  t653 = (v6334 & 0x3fffff)
  t654 = (extract<31:0>(v6361) + extract<31:0>(v3634))
  t655 = (v6300 - v6353)
  t656 = (v6325 & 0x3fffff)
  t657 = (extract<31:0>(v6408) & extract<31:0>(v6323))
  t658 = (v6410 | extract<31:0>(v6392))
  t659 = (v6418 + v6368)
  t660 = extract<63:56>(v7422)
  t661 = extract<55:48>(v7422)
  t662 = extract<47:40>(v7422)
  t663 = extract<39:32>(v7422)
  t664 = extract<31:24>(v7422)
  t665 = extract<23:16>(v7422)
  t666 = extract<15:8>(v7422)
  t667 = (v7705 - v7719)
  t668 = (v8031 - v8038)
  t669 = extract<63:56>(v8123)
  t670 = extract<55:48>(v8123)
  t671 = extract<47:40>(v8123)
  t672 = extract<39:32>(v8123)
  t673 = extract<31:24>(v8123)
  t674 = extract<23:16>(v8123)
  t675 = extract<15:8>(v8123)
  t676 = extract<63:56>(v8876)
  t677 = extract<55:48>(v8876)
  t678 = extract<47:40>(v8876)
  t679 = extract<39:32>(v8876)
  t680 = extract<31:24>(v8876)
  t681 = extract<23:16>(v8876)
  t682 = extract<15:8>(v8876)
  t683 = extract<63:56>(v8995)
  t684 = extract<55:48>(v8995)
  t685 = extract<47:40>(v8995)
  t686 = extract<39:32>(v8995)
  t687 = extract<31:24>(v8995)
  t688 = extract<23:16>(v8995)
  t689 = extract<15:8>(v8995)
  t690 = extract<31:0>((0x1 + v9030))
  t691 = (v9032 & 0x3fffff)
  t692 = (extract<31:0>(v9054) + extract<31:0>(v9052))
  t693 = (v9056 & 0x3fffff)
  t694 = (extract<31:0>(v9095) & extract<31:0>(v9052))
  t695 = (v9097 + extract<31:0>(v3634))
  t696 = extract<63:56>(v9304)
  t697 = extract<55:48>(v9304)
  t698 = extract<47:40>(v9304)
  t699 = extract<39:32>(v9304)
  t700 = extract<31:24>(v9304)
  t701 = extract<23:16>(v9304)
  t702 = extract<15:8>(v9304)
  t703 = extract<63:56>(v9376)
  t704 = extract<55:48>(v9376)
  t705 = extract<47:40>(v9376)
  t706 = extract<39:32>(v9376)
  t707 = extract<31:24>(v9376)
  t708 = extract<23:16>(v9376)
  t709 = extract<15:8>(v9376)
  t710 = extract<63:56>(v9430)
  t711 = extract<55:48>(v9430)
  t712 = extract<47:40>(v9430)
  t713 = extract<39:32>(v9430)
  t714 = extract<31:24>(v9430)
  t715 = extract<23:16>(v9430)
  t716 = extract<15:8>(v9430)
  t717 = extract<63:56>(v10210)
  t718 = extract<55:48>(v10210)
  t719 = extract<47:40>(v10210)
  t720 = extract<39:32>(v10210)
  t721 = extract<31:24>(v10210)
  t722 = extract<23:16>(v10210)
  t723 = extract<15:8>(v10210)
  t724 = extract<63:56>(v10401)
  t725 = extract<55:48>(v10401)
  t726 = extract<47:40>(v10401)
  t727 = extract<39:32>(v10401)
  t728 = extract<31:24>(v10401)
  t729 = extract<23:16>(v10401)
  t730 = extract<15:8>(v10401)
  t731 = extract<63:56>(v10405)
  t732 = extract<55:48>(v10405)
  t733 = extract<47:40>(v10405)
  t734 = extract<39:32>(v10405)
  t735 = extract<31:24>(v10405)
  t736 = extract<23:16>(v10405)
  t737 = extract<15:8>(v10405)
  t738 = extract<63:56>(v10421)
  t739 = extract<55:48>(v10421)
  t740 = extract<47:40>(v10421)
  t741 = extract<39:32>(v10421)
  t742 = extract<31:24>(v10421)
  t743 = extract<23:16>(v10421)
  t744 = extract<15:8>(v10421)
  t745 = extract<63:56>(v10379)
  t746 = extract<55:48>(v10379)
  t747 = extract<47:40>(v10379)
  t748 = extract<39:32>(v10379)
  t749 = extract<31:24>(v10379)
  t750 = extract<23:16>(v10379)
  t751 = extract<15:8>(v10379)
  t752 = extract<63:56>(v10413)
  t753 = extract<55:48>(v10413)
  t754 = extract<47:40>(v10413)
  t755 = extract<39:32>(v10413)
  t756 = extract<31:24>(v10413)
  t757 = extract<23:16>(v10413)
  t758 = extract<15:8>(v10413)
  t759 = extract<7:0>(v10631)
  t760 = (0x2 * extract<7:0>(v10631))
  t761 = (0x3 * extract<7:0>(v10631))
  t762 = (0x4 * extract<7:0>(v10631))
  t763 = (0x5 * extract<7:0>(v10631))
  t764 = (0x6 * extract<7:0>(v10631))
  t765 = (0x7 * extract<7:0>(v10631))
  t766 = (0x8 * extract<7:0>(v10631))
  t767 = (0x9 * extract<7:0>(v10631))
  t768 = (0xa * extract<7:0>(v10631))
  t769 = (0xb * extract<7:0>(v10631))
  t770 = (0xc * extract<7:0>(v10631))
  t771 = (0xd * extract<7:0>(v10631))
  t772 = (0xe * extract<7:0>(v10631))
  t773 = (0xf * extract<7:0>(v10631))
  t774 = (0x10 * extract<7:0>(v10631))
  t775 = (0x11 * extract<7:0>(v10631))
  t776 = (0x12 * extract<7:0>(v10631))
  t777 = (0x13 * extract<7:0>(v10631))
  t778 = (0x14 * extract<7:0>(v10631))
  t779 = (0x15 * extract<7:0>(v10631))
  t780 = (0x16 * extract<7:0>(v10631))
  t781 = (0x17 * extract<7:0>(v10631))
  t782 = (0x18 * extract<7:0>(v10631))
  t783 = (0x19 * extract<7:0>(v10631))
  t784 = (0x1a * extract<7:0>(v10631))
  t785 = (0x1b * extract<7:0>(v10631))
  t786 = (0x1c * extract<7:0>(v10631))
  t787 = (0x1d * extract<7:0>(v10631))
  t788 = (0x1e * extract<7:0>(v10631))
  t789 = (0x1f * extract<7:0>(v10631))
  t790 = (0x20 * extract<7:0>(v10631))
  t791 = (0x21 * extract<7:0>(v10631))
  t792 = (0x22 * extract<7:0>(v10631))
  t793 = (0x23 * extract<7:0>(v10631))
  t794 = (0x24 * extract<7:0>(v10631))
  t795 = (0x25 * extract<7:0>(v10631))
  t796 = (0x26 * extract<7:0>(v10631))
  t797 = (0x27 * extract<7:0>(v10631))
  t798 = (0x28 * extract<7:0>(v10631))
  t799 = (0x29 * extract<7:0>(v10631))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e230b7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180425cfa: mov rbp, rsp
    rbp = v2770;

    // 0x180425d04: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180425d13: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180425d1b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180425d51: mov rax, rcx
    rax = v2805;

    // 0x180425d65: mov rsi, rdi
    rsi = v2849;

    // 0x180425d68: mov r9, rdi
    r9 = v2849;

    // 0x180425d6b: xor rsi, rdx
    rsi = v2864;

    // 0x180425d72: mov rcx, rsi
    rcx = v2877;

    // 0x180425d79: mov rdi, rsi
    rdi = v2877;

    // 0x180425d80: shr rdi, cl
    rdi = v2892;

    // 0x180425d8d: mov r8, rdi
    r8 = v2921;

    // 0x180425d9a: mov rsi, r9
    rsi = v2868;

    // 0x180425d9d: mov r10, r9
    r10 = v2868;

    // 0x180425da0: xor rsi, rdx
    rsi = v2927;

    // 0x180425da7: mov rcx, rsi
    rcx = v2940;

    // 0x180425dae: mov rdi, rsi
    rdi = v2940;

    // 0x180425dc2: mov r9, r8
    r9 = v2925;

    // 0x180425ddc: mov rdi, r10
    rdi = v2931;

    // 0x180425de3: xor rdi, rdx
    rdi = v2998;

    // 0x180425dea: mov rcx, rdi
    rcx = v3020;

    // 0x180425df1: mov r8, rdi
    r8 = v3020;

    // 0x180425e1b: or rcx, rsi
    rcx = v2991;

    // 0x180425e32: mov rdi, r10
    rdi = v2931;

    // 0x180425e35: xor rdi, rsi
    rdi = v3114;

    // 0x180425e3c: mov rcx, rdi
    rcx = v3125;

    // 0x180425e43: mov r8, rdi
    r8 = v3125;

    // 0x180425e79: imul r13, rcx
    r13 = v2906;

    // 0x180425eb3: mov rbx, rdx
    rbx = v3287;

    // 0x180425eba: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180425ecc: mov rsi, rdi
    rsi = v3302;

    // 0x180425ecf: xor rsi, rdx
    rsi = t1;

    // 0x180425ed2: imul rsi, rdx
    rsi = t2;

    // 0x180425ed6: mov rcx, rsi
    rcx = v3315;

    // 0x180425ed9: shr rcx, 0x3c
    rcx = t3;

    // 0x180425edd: mov r8, rsi
    r8 = v3315;

    // 0x180425ee0: shr r8, 0x20
    r8 = t4;

    // 0x180425ee4: shr r8, cl
    r8 = t5;

    // 0x180425ee7: xor r8, rsi
    r8 = t6;

    // 0x180425eea: imul r8, rdx
    r8 = t7;

    // 0x180425ef8: mov rsi, rdi
    rsi = v3302;

    // 0x180425efb: mov r9, rdi
    r9 = v3302;

    // 0x180425efe: xor rsi, rdx
    rsi = t8;

    // 0x180425f01: imul rsi, rdx
    rsi = t9;

    // 0x180425f05: mov rcx, rsi
    rcx = v3368;

    // 0x180425f08: shr rcx, 0x3c
    rcx = t10;

    // 0x180425f0c: mov rdi, rsi
    rdi = v3368;

    // 0x180425f0f: shr rdi, 0x20
    rdi = t11;

    // 0x180425f13: shr rdi, cl
    rdi = t12;

    // 0x180425f16: xor rdi, rsi
    rdi = t13;

    // 0x180425f19: imul rdi, rdx
    rdi = t14;

    // 0x180425f1d: xor rdi, r8
    rdi = t15;

    // 0x180425f20: mov r11, r8
    r11 = v3351;

    // 0x180425f2d: xor rcx, rdi
    rcx = t16;

    // 0x180425f30: mov r8, rcx
    r8 = v3419;

    // 0x180425f44: mov rsi, r9
    rsi = v3359;

    // 0x180425f47: mov r10, r9
    r10 = v3359;

    // 0x180425f51: xor rsi, rdx
    rsi = t17;

    // 0x180425f54: imul rsi, rdx
    rsi = t18;

    // 0x180425f58: mov rcx, rsi
    rcx = v3463;

    // 0x180425f5b: shr rcx, 0x3c
    rcx = t19;

    // 0x180425f5f: mov rdi, rsi
    rdi = v3463;

    // 0x180425f62: shr rdi, 0x20
    rdi = t20;

    // 0x180425f66: shr rdi, cl
    rdi = t21;

    // 0x180425f69: xor rdi, rsi
    rdi = t22;

    // 0x180425f6c: imul rdi, rdx
    rdi = t23;

    // 0x180425f70: xor rdi, r11
    rdi = t24;

    // 0x180425f73: mov r14, r11
    r14 = v3415;

    // 0x180425f84: xor rcx, rdi
    rcx = t25;

    // 0x180425f87: mov rsi, rcx
    rsi = v3525;

    // 0x180425f9f: mov rdx, rcx
    rdx = v3547;

    // 0x180425fad: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180425fc6: imul rdx, rcx
    rdx = t26;

    // 0x180425fca: mov r11, rdx
    r11 = v3606;

    // 0x180425fcd: shr r11, 0x16
    r11 = t27;

    // 0x180425fd8: mov r15, rdx
    r15 = v3606;

    // 0x180425fdb: mov rbx, rdx
    rbx = v3606;

    // 0x180425fde: shr r15, 0x2c
    r15 = t28;

    // 0x180426017: mov rcx, rsi
    rcx = v3532;

    // 0x18042601a: or rcx, r8
    rcx = t29;

    // 0x18042601d: sete dl
    rdx = t30;

    // 0x18042602a: mov rdi, r10
    rdi = v3443;

    // 0x18042602d: xor rdi, rsi
    rdi = t31;

    // 0x180426030: imul rdi, rsi
    rdi = t32;

    // 0x180426034: mov rcx, rdi
    rcx = v3744;

    // 0x180426037: shr rcx, 0x3c
    rcx = t33;

    // 0x18042603b: mov r8, rdi
    r8 = v3744;

    // 0x18042603e: shr r8, 0x20
    r8 = t34;

    // 0x180426042: shr r8, cl
    r8 = t35;

    // 0x180426045: xor r8, rdi
    r8 = t36;

    // 0x180426048: imul r8, rsi
    r8 = t37;

    // 0x18042604c: xor r8, r14
    r8 = t38;

    // 0x180426059: xor rax, r8
    rax = t39;

    // 0x180426068: sete al
    rax = t40;

    // 0x18042606b: and eax, edx
    rax = t41;

    // 0x180426091: mov rdx, rbx
    rdx = v3632;

    // 0x18042609b: neg ebx
    rbx = t42;

    // 0x1804260a2: and ebx, eax
    rbx = t43;

    // 0x1804260a7: sub r14d, edx
    r14 = t44;

    // 0x1804260aa: and r14d, eax
    r14 = t45;

    // 0x1804260ad: mov rdi, rcx
    rdi = v3856;

    // 0x1804260b9: seta sil
    rsi = t46;

    // 0x1804260c1: setne dl
    rdx = t47;

    // 0x1804260c4: lea ebx, [r11 + rdx]
    rbx = t48;

    // 0x1804260cb: sub r8d, ebx
    r8 = t49;

    // 0x1804260ce: add r8d, esi
    r8 = t50;

    // 0x1804260d1: mov r10d, r8d
    r10 = t50;

    // 0x1804260d4: shl r8, 0x16
    r8 = t51;

    // 0x1804260d8: or r14, r8
    r14 = t52;

    // 0x1804260db: neg ebx
    rbx = t53;

    // 0x1804260dd: and ebx, eax
    rbx = t54;

    // 0x1804260df: and r10d, eax
    r10 = t55;

    // 0x1804260ec: seta r8b
    r8 = t56;

    // 0x1804260f0: add edi, esi
    rdi = t57;

    // 0x1804260fb: sete r10b
    r10 = t58;

    // 0x1804260ff: and r10d, esi
    r10 = t59;

    // 0x180426102: or r10d, r8d
    r10 = t60;

    // 0x18042610b: setne sil
    rsi = t61;

    // 0x18042610f: sete dil
    rdi = t62;

    // 0x180426113: and edi, edx
    rdi = t63;

    // 0x180426115: or edi, esi
    rdi = t64;

    // 0x180426117: add edi, r15d
    rdi = t65;

    // 0x18042611a: sub ecx, edi
    rcx = t66;

    // 0x18042611c: add ecx, r10d
    rcx = t67;

    // 0x18042611f: shl rcx, 0x2c
    rcx = t68;

    // 0x18042612d: and r14, rax
    r14 = t69;

    // 0x180426130: or r14, rcx
    r14 = t70;

    // 0x18042613d: mov rdi, r14
    rdi = v4166;

    // 0x180426140: mov r8, r14
    r8 = v4166;

    // 0x180426147: xor rdi, rsi
    rdi = t71;

    // 0x18042614a: imul rdi, rsi
    rdi = t72;

    // 0x18042614e: mov rcx, rdi
    rcx = v4197;

    // 0x180426151: shr rcx, 0x3c
    rcx = t73;

    // 0x180426155: mov rdx, rdi
    rdx = v4197;

    // 0x180426158: shr rdx, 0x20
    rdx = t74;

    // 0x18042615c: shr rdx, cl
    rdx = t75;

    // 0x18042615f: xor rdx, rdi
    rdx = t76;

    // 0x18042616c: xor r8, rdi
    r8 = t77;

    // 0x18042616f: imul r8, rdi
    r8 = t78;

    // 0x180426173: mov rcx, r8
    rcx = v4242;

    // 0x180426176: shr rcx, 0x3c
    rcx = t79;

    // 0x18042617a: mov r10, r8
    r10 = v4242;

    // 0x18042617d: shr r10, 0x20
    r10 = t80;

    // 0x180426181: shr r10, cl
    r10 = t81;

    // 0x180426184: imul rdx, rsi
    rdx = t82;

    // 0x180426188: xor r10, r8
    r10 = t83;

    // 0x18042618b: imul r10, rdi
    r10 = t84;

    // 0x18042618f: mov rsi, r10
    rsi = v4282;

    // 0x180426192: xor rsi, rdx
    rsi = t85;

    // 0x180426195: xor edx, r10d
    rdx = t86;

    // 0x1804261a2: xor rcx, rsi
    rcx = t87;

    // 0x1804261af: add rdi, rcx
    rdi = t88;

    // 0x1804261b2: and r9d, edi
    r9 = t89;

    // 0x1804261b5: mov r14d, edi
    r14 = t90;

    // 0x1804261bd: and r14d, eax
    r14 = t91;

    // 0x1804261c0: mov ecx, r14d
    rcx = t91;

    // 0x1804261c7: shr rdi, 0x16
    rdi = t92;

    // 0x1804261d5: shr r9d, 0xb
    r9 = t93;

    // 0x1804261d9: mov ecx, r9d
    rcx = t93;

    // 0x1804261f0: mov ebx, r14d
    rbx = t91;

    // 0x180426200: mov ecx, esi
    rcx = t94;

    // 0x180426202: xor cl, 0xe0
    rcx = t95;

    // 0x180426205: add cl, 0xa2
    rcx = t96;

    // 0x180426208: mov edi, ecx
    rdi = t97;

    // 0x18042620a: and dil, 0x1f
    rdi = t98;

    // 0x18042620e: xor sil, 0xbb
    rsi = t99;

    // 0x180426212: add sil, 0xe7
    rsi = t100;

    // 0x180426216: xor edx, 0x817f5423
    rdx = t101;

    // 0x18042621c: lea r8d, [rdx + 0x57802fb5]
    r8 = t102;

    // 0x180426223: mov r15d, r8d
    r15 = t102;

    // 0x180426226: shr r15d, 0x16
    r15 = t103;

    // 0x180426235: mov rax, r12
    rax = v2673;

    // 0x180426260: add r10d, r15d
    r10 = t103;

    // 0x180426263: add edx, ebx
    rdx = t101;

    // 0x180426265: add edx, 0x57802fb5
    rdx = t104;

    // 0x18042626b: shr r8d, 0xb
    r8 = t105;

    // 0x18042627c: and edx, r11d
    rdx = t106;

    // 0x18042628b: seta r11b
    r11 = t107;

    // 0x18042628f: add r8d, r11d
    r8 = t108;

    // 0x180426295: add r15d, r8d
    r15 = t108;

    // 0x180426298: mov ebx, r15d
    rbx = t108;

    // 0x18042629b: and ebx, r14d
    rbx = t109;

    // 0x1804262a5: seta r14b
    r14 = t110;

    // 0x1804262b2: sete bl
    rbx = t111;

    // 0x1804262b5: and ebx, r11d
    rbx = t112;

    // 0x1804262b8: or ebx, r14d
    rbx = t113;

    // 0x1804262bb: add ebx, r10d
    rbx = t114;

    // 0x1804262be: mov r9d, ebx
    r9 = t114;

    // 0x1804262c1: shr r9d, 6
    r9 = t115;

    // 0x1804262c5: and r9d, 0xf
    r9 = t116;

    // 0x1804262c9: add r9b, cl
    r9 = t117;

    // 0x1804262cc: mov r10d, r9d
    r10 = t118;

    // 0x1804262cf: lea r8d, [r9 + rsi]
    r8 = t119;

    // 0x1804262d3: or r9b, sil
    r9 = t120;

    // 0x1804262d6: mov r11d, r8d
    r11 = t119;

    // 0x1804262d9: sub r8b, r9b
    r8 = t121;

    // 0x1804262dc: and r10b, 0x1f
    r10 = t122;

    // 0x1804262e0: and r11b, 0x1f
    r11 = t123;

    // 0x1804262e4: shr sil, 5
    rsi = t124;

    // 0x1804262e8: shr cl, 5
    rcx = t125;

    // 0x1804262ee: adc cl, 0
    rcx = t126;

    // 0x1804262f1: mov edi, ecx
    rdi = t127;

    // 0x1804262f3: or dil, sil
    rdi = t128;

    // 0x1804262f9: adc cl, sil
    rcx = t129;

    // 0x1804262fc: and r8b, 0x1f
    r8 = t130;

    // 0x180426303: sbb cl, dil
    rcx = t131;

    // 0x180426306: shl cl, 5
    rcx = t132;

    // 0x180426309: or cl, r8b
    rcx = t133;

    // 0x18042630c: shl r15d, 0xb
    r15 = t134;

    // 0x180426310: or r15d, edx
    r15 = t135;

    // 0x180426313: shl ebx, 0x16
    rbx = t136;

    // 0x180426316: and r15d, r13d
    r15 = t137;

    // 0x180426319: or r15d, ebx
    r15 = t138;

    // 0x180426323: shr r15d, cl
    r15 = t139;

    // 0x180426337: imul rcx, r15
    rcx = t140;

    // 0x18042633b: add rcx, qword ptr [rax + 0x88]
    rcx = v4982;

    // 0x180426353: imul rcx, qword ptr [rbp - 0x48]
    rcx = t141;

    // 0x180426358: add rcx, qword ptr [rax + 0x50]
    rcx = t142;

    // 0x180426370: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2807;

    // 0x18042638b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x180426392: mov rdx, rdi
    rdx = v5060;

    // 0x1804263a2: mov rsi, rdx
    rsi = v5066;

    // 0x1804263c2: mov r11, rsi
    r11 = v5082;

    // 0x1804263eb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3214;

    // 0x1804263f7: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1804263fe: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180426409: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180426414: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x180426422: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x18042642d: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x18042643b: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x180426457: mov rax, qword ptr [rbp - 0x28]
    rax = v3576;

    // 0x180426464: mov rax, r9
    rax = v5064;

    // 0x180426473: mov r10, rax
    r10 = v5293;

    // 0x1804264b7: imul rdx, qword ptr [rbp - 0x30]
    rdx = v5379;

    // 0x1804264bc: mov rcx, qword ptr [rbp - 8]
    rcx = v3547;

    // 0x1804264de: add rdx, rcx
    rdx = v5426;

    // 0x1804264e8: sub rsi, rcx
    rsi = v5418;

    // 0x1804264fc: mov rax, qword ptr [rax + r10]
    rax = v5295;

    // 0x180426523: add rcx, rax
    rcx = v5503;

    // 0x18042653d: mov r8, r9
    r8 = v5295;

    // 0x18042655d: mov r14, r8
    r14 = v5530;

    // 0x180426570: mov r10, rcx
    r10 = v5507;

    // 0x180426593: or rdx, r10
    rdx = v5638;

    // 0x180426599: mov r10, r8
    r10 = v5530;

    // 0x1804265eb: add rcx, rax
    rcx = v5754;

    // 0x1804265ff: add rax, rcx
    rax = v5781;

    // 0x180426602: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5438;

    // 0x180426638: mov r11, qword ptr [rbp - 0x38]
    r11 = v5350;

    // 0x18042664c: mov r9, qword ptr [rbp - 0x30]
    r9 = v3196;

    // 0x180426650: imul rcx, r9
    rcx = v5862;

    // 0x180426654: mov rsi, qword ptr [rbp - 8]
    rsi = v3547;

    // 0x18042667d: add rax, rsi
    rax = v5913;

    // 0x180426680: sub rdi, rsi
    rdi = v5903;

    // 0x18042669b: mov rdx, qword ptr [rdx + rsi]
    rdx = v5295;

    // 0x1804266b7: mov rdi, rdx
    rdi = v5957;

    // 0x1804266d9: or r11, r14
    r11 = v6030;

    // 0x180426715: or r11, rdx
    r11 = v6111;

    // 0x18042671c: mov rdx, r11
    rdx = v6118;

    // 0x180426740: mov r10, r15
    r10 = v5049;

    // 0x180426743: add rdx, rdi
    rdx = v6158;

    // 0x18042674a: mov r11, r13
    r11 = v5039;

    // 0x18042675a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3576;

    // 0x18042675e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5151;

    // 0x180426784: imul rax, r9
    rax = v6238;

    // 0x180426788: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3632;

    // 0x18042678f: mov edi, ecx
    rdi = t143;

    // 0x180426797: and edi, r9d
    rdi = t144;

    // 0x18042679a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5216;

    // 0x18042679e: add ecx, edx
    rcx = t145;

    // 0x1804267a0: and ecx, r9d
    rcx = t146;

    // 0x1804267a3: mov rsi, rdx
    rsi = v6265;

    // 0x1804267a6: mov r14, rdx
    r14 = v6265;

    // 0x1804267a9: shr rsi, 0x16
    rsi = t147;

    // 0x1804267ad: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3612;

    // 0x1804267b4: mov ebx, r8d
    rbx = t148;

    // 0x1804267b7: and ebx, r9d
    rbx = t149;

    // 0x1804267be: seta dl
    rdx = t150;

    // 0x1804267c1: add esi, edx
    rsi = t151;

    // 0x1804267c3: lea edi, [rsi + r8]
    rdi = t152;

    // 0x1804267c7: mov r8d, edi
    r8 = t152;

    // 0x1804267ca: shl rdi, 0x16
    rdi = t153;

    // 0x1804267ce: or rcx, rdi
    rcx = t154;

    // 0x1804267d1: and r8d, r9d
    r8 = t155;

    // 0x1804267d4: shr r14, 0x2c
    r14 = t156;

    // 0x1804267d8: add r14d, dword ptr [rbp - 0xd0]
    r14 = t157;

    // 0x1804267e4: seta dil
    rdi = t158;

    // 0x1804267f1: sete r8b
    r8 = t159;

    // 0x1804267f5: and r8d, edx
    r8 = t160;

    // 0x1804267f8: or r8d, edi
    r8 = t161;

    // 0x1804267fb: add r8d, r14d
    r8 = t162;

    // 0x1804267fe: shl r8, 0x2c
    r8 = t163;

    // 0x18042680c: and rcx, rdx
    rcx = t164;

    // 0x180426816: sub rcx, rdx
    rcx = t165;

    // 0x180426819: add rcx, r8
    rcx = t166;

    // 0x18042681f: sub rcx, rax
    rcx = t167;

    // 0x180426822: mov r14, qword ptr [rbp - 8]
    r14 = v3547;

    // 0x180426829: mov r15, qword ptr [rbp - 0x10]
    r15 = v3287;

    // 0x180426831: add rdx, rcx
    rdx = v6469;

    // 0x180426834: sub r14, rcx
    r14 = v6487;

    // 0x180426871: mov r13, r10
    r13 = v6170;

    // 0x180426932: mov r9, r15
    r9 = v6495;

    // 0x18042695b: mov r10, r11
    r10 = v6191;

    // 0x18042696e: mov r11, qword ptr [rbp - 0x30]
    r11 = v3196;

    // 0x180426972: imul rax, r11
    rax = v6982;

    // 0x180426984: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2792;

    // 0x18042698e: mov rsi, rdx
    rsi = v7010;

    // 0x1804269b2: sub rdi, rdx
    rdi = v7039;

    // 0x1804269c8: add rbx, rdx
    rbx = v7077;

    // 0x1804269d9: mov r12, qword ptr [rbp - 0x110]
    r12 = v3359;

    // 0x1804269e0: mov rdi, r12
    rdi = v7099;

    // 0x1804269e3: xor rdi, rax
    rdi = t168;

    // 0x1804269e6: imul rdi, rax
    rdi = t169;

    // 0x1804269ea: mov rcx, rdi
    rcx = v7110;

    // 0x1804269ed: shr rcx, 0x3c
    rcx = t170;

    // 0x1804269f1: mov rdx, rdi
    rdx = v7110;

    // 0x1804269f4: shr rdx, 0x20
    rdx = t171;

    // 0x1804269f8: shr rdx, cl
    rdx = t172;

    // 0x1804269fb: add rbx, rsi
    rbx = v7085;

    // 0x180426a02: xor rdx, rdi
    rdx = t173;

    // 0x180426a05: imul rdx, rax
    rdx = t174;

    // 0x180426a09: xor rdx, qword ptr [rbp - 0x70]
    rdx = t175;

    // 0x180426a17: mov rax, qword ptr [rbp - 0x80]
    rax = v2931;

    // 0x180426a1b: xor rax, rsi
    rax = v7176;

    // 0x180426a22: mov rcx, rax
    rcx = v7187;

    // 0x180426a29: mov rdi, rax
    rdi = v7187;

    // 0x180426a2c: mov r8, rax
    r8 = v7187;

    // 0x180426a40: add rax, rdx
    rax = t176;

    // 0x180426a51: imul rax, qword ptr [rbp - 0x48]
    rax = t177;

    // 0x180426a56: sub rdi, rax
    rdi = t178;

    // 0x180426a63: add r9, rdi
    r9 = t179;

    // 0x180426a70: mov r14, qword ptr [rbp - 0x68]
    r14 = v4166;

    // 0x180426a74: mov rsi, r14
    rsi = v7270;

    // 0x180426a77: xor rsi, rdx
    rsi = t180;

    // 0x180426a7a: imul rsi, rdx
    rsi = t181;

    // 0x180426a7e: mov rcx, rsi
    rcx = v7281;

    // 0x180426a81: shr rcx, 0x3c
    rcx = t182;

    // 0x180426a85: mov rdi, rsi
    rdi = v7281;

    // 0x180426a88: shr rdi, 0x20
    rdi = t183;

    // 0x180426a8c: shr rdi, cl
    rdi = t184;

    // 0x180426a8f: imul r9, r11
    r9 = v7260;

    // 0x180426a93: add r9, rax
    r9 = t185;

    // 0x180426a96: xor rdi, rsi
    rdi = t186;

    // 0x180426a99: imul rdi, rdx
    rdi = t187;

    // 0x180426aa7: mov rsi, r14
    rsi = v7270;

    // 0x180426aaa: xor rsi, rdx
    rsi = t188;

    // 0x180426aad: imul rsi, rdx
    rsi = t189;

    // 0x180426ab1: mov rcx, rsi
    rcx = v7344;

    // 0x180426ab4: shr rcx, 0x3c
    rcx = t190;

    // 0x180426ab8: mov rax, rsi
    rax = v7344;

    // 0x180426abb: shr rax, 0x20
    rax = t191;

    // 0x180426abf: shr rax, cl
    rax = t192;

    // 0x180426ac2: xor rax, rsi
    rax = t193;

    // 0x180426ac5: imul rax, rdx
    rax = t194;

    // 0x180426ac9: mov r8, r15
    r8 = v6495;

    // 0x180426ae0: sub r10, r9
    r10 = t195;

    // 0x180426ae7: mov rdx, rdi
    rdx = v7329;

    // 0x180426aea: xor rdx, rax
    rdx = t196;

    // 0x180426af1: lea r13, [r9 + r10]
    r13 = v7314;

    // 0x180426af9: sub rdx, r13
    rdx = t197;

    // 0x180426b06: mov r11, r14
    r11 = v7270;

    // 0x180426b09: xor r11, rdi
    r11 = t198;

    // 0x180426b0c: imul r11, rdi
    r11 = t199;

    // 0x180426b10: mov rcx, r11
    rcx = v7472;

    // 0x180426b13: shr rcx, 0x3c
    rcx = t200;

    // 0x180426b17: mov rbx, r11
    rbx = v7472;

    // 0x180426b1a: shr rbx, 0x20
    rbx = t201;

    // 0x180426b1e: shr rbx, cl
    rbx = t202;

    // 0x180426b2b: add r15, rdx
    r15 = t203;

    // 0x180426b2e: xor rbx, r11
    rbx = t204;

    // 0x180426b31: imul rbx, rdi
    rbx = t205;

    // 0x180426b35: xor rbx, rax
    rbx = t206;

    // 0x180426b44: xor rdx, rbx
    rdx = t207;

    // 0x180426b47: setne cl
    rcx = t208;

    // 0x180426b58: mov r11, r14
    r11 = v7270;

    // 0x180426b5b: xor r11, rdi
    r11 = t209;

    // 0x180426b5e: imul r11, rdi
    r11 = t210;

    // 0x180426b62: mov rcx, r11
    rcx = v7569;

    // 0x180426b65: shr rcx, 0x3c
    rcx = t211;

    // 0x180426b69: mov rbx, r11
    rbx = v7569;

    // 0x180426b6c: shr rbx, 0x20
    rbx = t212;

    // 0x180426b70: shr rbx, cl
    rbx = t213;

    // 0x180426b73: xor rbx, r11
    rbx = t214;

    // 0x180426b76: imul rbx, rdi
    rbx = t215;

    // 0x180426b7a: xor rbx, rax
    rbx = t216;

    // 0x180426b89: xor rcx, rbx
    rcx = t217;

    // 0x180426b8c: setne sil
    rsi = t218;

    // 0x180426b94: or rcx, rdx
    rcx = t219;

    // 0x180426b97: sete dl
    rdx = t220;

    // 0x180426ba4: mov rbx, r14
    rbx = v7270;

    // 0x180426ba7: xor rbx, rdi
    rbx = t221;

    // 0x180426baa: imul rbx, rdi
    rbx = t222;

    // 0x180426bae: mov rcx, rbx
    rcx = v7665;

    // 0x180426bb1: shr rcx, 0x3c
    rcx = t223;

    // 0x180426bb5: mov r11, rbx
    r11 = v7665;

    // 0x180426bb8: shr r11, 0x20
    r11 = t224;

    // 0x180426bbc: shr r11, cl
    r11 = t225;

    // 0x180426bbf: xor r11, rbx
    r11 = t226;

    // 0x180426bc2: imul r11, rdi
    r11 = t227;

    // 0x180426bc6: xor r11, rax
    r11 = t228;

    // 0x180426bc9: and dl, r8b
    rdx = t229;

    // 0x180426bdb: setne cl
    rcx = t230;

    // 0x180426be7: sete cl
    rcx = t231;

    // 0x180426bef: mov rsi, rcx
    rsi = v7755;

    // 0x180426c00: mov r11, r12
    r11 = v7099;

    // 0x180426c03: xor r11, rdi
    r11 = t232;

    // 0x180426c06: imul r11, rdi
    r11 = t233;

    // 0x180426c0a: mov rcx, r11
    rcx = v7786;

    // 0x180426c0d: shr rcx, 0x3c
    rcx = t234;

    // 0x180426c11: mov rdx, r11
    rdx = v7786;

    // 0x180426c14: shr rdx, 0x20
    rdx = t235;

    // 0x180426c18: shr rdx, cl
    rdx = t236;

    // 0x180426c25: mov r14, r12
    r14 = v7099;

    // 0x180426c28: xor r14, rbx
    r14 = t237;

    // 0x180426c2b: imul r14, rbx
    r14 = t238;

    // 0x180426c2f: mov rcx, r14
    rcx = v7826;

    // 0x180426c32: shr rcx, 0x3c
    rcx = t239;

    // 0x180426c36: mov rax, r14
    rax = v7826;

    // 0x180426c39: shr rax, 0x20
    rax = t240;

    // 0x180426c3d: shr rax, cl
    rax = t241;

    // 0x180426c40: xor rdx, r11
    rdx = t242;

    // 0x180426c43: imul rdx, rdi
    rdx = t243;

    // 0x180426c47: xor rax, r14
    rax = t244;

    // 0x180426c4a: imul rax, rbx
    rax = t245;

    // 0x180426c4e: xor rdx, rax
    rdx = t246;

    // 0x180426c5b: xor rdi, rdx
    rdi = t247;

    // 0x180426c68: mov r11, r12
    r11 = v7099;

    // 0x180426c6b: xor r11, rdx
    r11 = t248;

    // 0x180426c6e: imul r11, rdx
    r11 = t249;

    // 0x180426c72: mov rcx, r11
    rcx = v7904;

    // 0x180426c75: shr rcx, 0x3c
    rcx = t250;

    // 0x180426c79: mov rbx, r11
    rbx = v7904;

    // 0x180426c7c: shr rbx, 0x20
    rbx = t251;

    // 0x180426c80: shr rbx, cl
    rbx = t252;

    // 0x180426c83: xor rbx, r11
    rbx = t253;

    // 0x180426c86: imul rbx, rdx
    rbx = t254;

    // 0x180426c8a: xor rbx, rax
    rbx = t255;

    // 0x180426c97: xor rcx, rbx
    rcx = t256;

    // 0x180426c9e: or rcx, rdi
    rcx = t257;

    // 0x180426ca1: sete dl
    rdx = t258;

    // 0x180426cb1: mov r11, r12
    r11 = v7099;

    // 0x180426cb4: xor r11, rdi
    r11 = t259;

    // 0x180426cb7: imul r11, rdi
    r11 = t260;

    // 0x180426cbb: mov rcx, r11
    rcx = v7991;

    // 0x180426cbe: shr rcx, 0x3c
    rcx = t261;

    // 0x180426cc2: mov rbx, r11
    rbx = v7991;

    // 0x180426cc5: shr rbx, 0x20
    rbx = t262;

    // 0x180426cc9: shr rbx, cl
    rbx = t263;

    // 0x180426ccc: xor rbx, r11
    rbx = t264;

    // 0x180426ccf: imul rbx, rdi
    rbx = t265;

    // 0x180426cd3: xor rbx, rax
    rbx = t266;

    // 0x180426ce9: sete r8b
    r8 = t267;

    // 0x180426d01: mov rdi, r12
    rdi = v7099;

    // 0x180426d04: xor rdi, rdx
    rdi = t268;

    // 0x180426d07: imul rdi, rdx
    rdi = t269;

    // 0x180426d0b: mov rcx, rdi
    rcx = v8083;

    // 0x180426d0e: shr rcx, 0x3c
    rcx = t270;

    // 0x180426d12: mov rsi, rdi
    rsi = v8083;

    // 0x180426d15: shr rsi, 0x20
    rsi = t271;

    // 0x180426d19: shr rsi, cl
    rsi = t272;

    // 0x180426d1c: xor rsi, rdi
    rsi = t273;

    // 0x180426d1f: imul rsi, rdx
    rsi = t274;

    // 0x180426d23: xor rsi, rax
    rsi = t275;

    // 0x180426d2d: mov rax, rsi
    rax = v8123;

    // 0x180426d30: sub rax, r9
    rax = t276;

    // 0x180426d33: sub rax, r10
    rax = v8143;

    // 0x180426d36: sub rax, r15
    rax = v8151;

    // 0x180426d43: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5530;

    // 0x180426d4a: mov r11, rsi
    r11 = v8169;

    // 0x180426d4d: xor r11, rdi
    r11 = v8167;

    // 0x180426d54: mov rcx, r11
    rcx = v8180;

    // 0x180426d5b: mov rdx, r11
    rdx = v8180;

    // 0x180426d6f: add r14, rax
    r14 = t277;

    // 0x180426d83: mov r11, rsi
    r11 = v8169;

    // 0x180426d86: xor r11, rdi
    r11 = v8230;

    // 0x180426d8d: mov rcx, r11
    rcx = v8241;

    // 0x180426d94: mov rax, r11
    rax = v8241;

    // 0x180426dbf: mov r11, rsi
    r11 = v8169;

    // 0x180426dc2: xor r11, rdx
    r11 = v8297;

    // 0x180426dc9: mov rcx, r11
    rcx = v8308;

    // 0x180426dd0: mov rbx, r11
    rbx = v8308;

    // 0x180426df5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2807;

    // 0x180426dff: mov r10, qword ptr [rbp - 0x100]
    r10 = v6170;

    // 0x180426e09: add r13, r15
    r13 = v7440;

    // 0x180426e0c: add r13, r14
    r13 = v8381;

    // 0x180426e19: sub rdx, r13
    rdx = t278;

    // 0x180426e38: mov r12, rsi
    r12 = v8169;

    // 0x180426e3b: xor r12, rdi
    r12 = v8433;

    // 0x180426e42: mov rcx, r12
    rcx = v8444;

    // 0x180426e49: mov r11, r12
    r11 = v8444;

    // 0x180426e73: mov r10, rdi
    r10 = v8515;

    // 0x180426e80: xor rsi, r11
    rsi = v8519;

    // 0x180426e87: mov rcx, rsi
    rcx = v8528;

    // 0x180426e8e: mov rdi, rsi
    rdi = v8528;

    // 0x180426ea8: mov rax, rdi
    rax = v8577;

    // 0x180426eab: sub rax, r9
    rax = t279;

    // 0x180426eae: sub rax, qword ptr [rbp - 0x50]
    rax = v8586;

    // 0x180426eb2: sub rax, r15
    rax = v8594;

    // 0x180426eb5: sub rax, r14
    rax = v8602;

    // 0x180426eb8: sub rax, rdx
    rax = v8610;

    // 0x180426ec5: add rcx, rax
    rcx = t280;

    // 0x180426ec8: add r13, qword ptr [rbp - 0x40]
    r13 = t281;

    // 0x180426ecc: add r13, rdx
    r13 = v8636;

    // 0x180426ed3: mov rsi, r10
    rsi = v8559;

    // 0x180426eda: add r13, rcx
    r13 = v8644;

    // 0x180426ee6: mov r15, qword ptr [rbp - 0x188]
    r15 = v2828;

    // 0x180426eed: mov rax, r15
    rax = v8694;

    // 0x180426ef3: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3793;

    // 0x180426efa: or rcx, qword ptr [rbp - 0x168]
    rcx = t282;

    // 0x180426f01: mov r12, qword ptr [rbp - 0x118]
    r12 = v5177;

    // 0x180426f08: mov rdx, r12
    rdx = v8714;

    // 0x180426f0b: sub rdx, rax
    rdx = t283;

    // 0x180426f0e: mov r9, qword ptr [rbp - 8]
    r9 = v8054;

    // 0x180426f12: or r9, qword ptr [rbp - 0x28]
    r9 = v7388;

    // 0x180426f18: or rcx, qword ptr [rbp - 0x170]
    rcx = t284;

    // 0x180426f1f: setne bl
    rbx = t285;

    // 0x180426f25: mov r8, qword ptr [rbp - 0x90]
    r8 = v3174;

    // 0x180426f2c: or r8, qword ptr [rbp - 0x98]
    r8 = v3094;

    // 0x180426f3d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7139;

    // 0x180426f4c: mov r8, r9
    r8 = v8728;

    // 0x180426f4f: or r8, r10
    r8 = v8775;

    // 0x180426f52: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7755;

    // 0x180426f56: or r8, rcx
    r8 = v8791;

    // 0x180426f67: imul r11, r12
    r11 = t286;

    // 0x180426f6b: sub r11, rax
    r11 = t287;

    // 0x180426f6e: add rax, r8
    rax = v8698;

    // 0x180426f71: sub r11, r8
    r11 = v8810;

    // 0x180426f74: mov rdx, rsi
    rdx = v8656;

    // 0x180426f77: or rdx, qword ptr [rbp - 0x10]
    rdx = v8407;

    // 0x180426f86: add r11, rax
    r11 = v8818;

    // 0x180426f93: add rax, r13
    rax = t288;

    // 0x180426f96: add rax, 0x55ca1
    rax = t289;

    // 0x180426fa3: mov r12, qword ptr [rbp - 0x120]
    r12 = v4521;

    // 0x180426fb3: mov rsi, r15
    rsi = v8694;

    // 0x180426fb6: and rsi, qword ptr [rbp - 0xc8]
    rsi = t290;

    // 0x180426fbd: sub rsi, r14
    rsi = v8921;

    // 0x180426fc0: mov r8, qword ptr [rbp - 0x30]
    r8 = v3196;

    // 0x180426fc4: or r8, qword ptr [rbp - 0x48]
    r8 = t291;

    // 0x180426fc8: imul rsi, r8
    rsi = t292;

    // 0x180426fcc: mov rax, qword ptr [rbp - 0x128]
    rax = v5190;

    // 0x180426fd3: sub rax, r14
    rax = v8949;

    // 0x180426fd6: sub rax, rsi
    rax = t293;

    // 0x180426fd9: add rsi, r14
    rsi = v8945;

    // 0x180426fdc: or r9, rdx
    r9 = v8836;

    // 0x180426fdf: or r9, rcx
    r9 = v8791;

    // 0x180426fe2: mov r13, rcx
    r13 = v8791;

    // 0x180426fe9: add rax, rsi
    rax = v8967;

    // 0x180426ff1: mov rsi, r14
    rsi = v8771;

    // 0x180426ff4: mov r15, qword ptr [rbp - 0x130]
    r15 = v5242;

    // 0x180426ffb: sub rsi, r15
    rsi = t294;

    // 0x180426ffe: imul rsi, r8
    rsi = t295;

    // 0x180427002: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3632;

    // 0x180427009: lea ebx, [rcx + 1]
    rbx = t296;

    // 0x180427014: and ebx, eax
    rbx = t297;

    // 0x180427016: sete r8b
    r8 = t298;

    // 0x18042701a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3612;

    // 0x180427021: add eax, r8d
    rax = t299;

    // 0x180427024: mov r11, rax
    r11 = v9057;

    // 0x180427027: shl r11, 0x16
    r11 = t300;

    // 0x18042702b: or rbx, r11
    rbx = t301;

    // 0x180427036: sete r11b
    r11 = t302;

    // 0x18042703a: and r11d, r8d
    r11 = t303;

    // 0x18042703d: add r11d, dword ptr [rbp - 0xd0]
    r11 = t304;

    // 0x18042704e: and rbx, rax
    rbx = t305;

    // 0x180427051: shl r11, 0x2c
    r11 = t306;

    // 0x180427055: or rbx, r11
    rbx = t307;

    // 0x180427062: imul r8, rbx
    r8 = t308;

    // 0x180427066: add rsi, r15
    rsi = t309;

    // 0x180427069: sub r8, rsi
    r8 = t310;

    // 0x18042706c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7388;

    // 0x180427074: sub rcx, rsi
    rcx = t311;

    // 0x180427077: sub rcx, r8
    rcx = v9165;

    // 0x18042707a: mov rax, rcx
    rax = v9173;

    // 0x18042707d: mov rbx, r13
    rbx = v8989;

    // 0x180427080: mov rcx, qword ptr [rbp - 8]
    rcx = v8054;

    // 0x180427084: or rbx, rcx
    rbx = v9185;

    // 0x180427095: mov rax, qword ptr [rbp - 0x178]
    rax = v3591;

    // 0x18042709c: imul r15, rax
    r15 = t312;

    // 0x1804270aa: imul r11, rax
    r11 = t313;

    // 0x1804270ae: sub r15, rsi
    r15 = t314;

    // 0x1804270b1: sub r15, r8
    r15 = v9212;

    // 0x1804270b4: sub r11, rsi
    r11 = t315;

    // 0x1804270b7: sub r11, r8
    r11 = v9228;

    // 0x1804270ba: add r8, rsi
    r8 = v9143;

    // 0x1804270bd: sub r15, rbx
    r15 = v9220;

    // 0x1804270c0: sub r11, rbx
    r11 = v9236;

    // 0x1804270c3: add r8, rbx
    r8 = v9244;

    // 0x1804270c6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8407;

    // 0x1804270ce: sub r11, r15
    r11 = v9260;

    // 0x1804270d1: add r8, r15
    r8 = v9268;

    // 0x1804270d4: mov r15, qword ptr [rbp - 0x18]
    r15 = v8559;

    // 0x1804270dc: add r8, r11
    r8 = v9290;

    // 0x1804270f1: imul rsi, qword ptr [rbp - 0x138]
    rsi = t316;

    // 0x1804270f9: mov rax, qword ptr [rbp - 0x68]
    rax = v7736;

    // 0x1804270fd: or rax, qword ptr [rbp - 0x70]
    rax = t317;

    // 0x180427101: mov r8, qword ptr [rbp - 0x198]
    r8 = v3257;

    // 0x180427108: or r8, rcx
    r8 = v9338;

    // 0x18042710b: mov r11, rcx
    r11 = v9185;

    // 0x18042710e: mov r13, qword ptr [rbp - 0x90]
    r13 = v8836;

    // 0x180427115: or r8, r13
    r8 = v9340;

    // 0x180427118: or r8, qword ptr [rbp - 0x80]
    r8 = t318;

    // 0x18042711c: or r8, rax
    r8 = t319;

    // 0x18042711f: imul r8, qword ptr [rbp - 0x150]
    r8 = t320;

    // 0x180427127: add r8, rsi
    r8 = t321;

    // 0x18042713c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2807;

    // 0x180427146: mov rax, qword ptr [rbp - 0xc8]
    rax = v5203;

    // 0x18042714d: sub rsi, rax
    rsi = t322;

    // 0x18042715a: add r8, rsi
    r8 = t323;

    // 0x180427161: add r8, rax
    r8 = v9406;

    // 0x180427179: mov rax, qword ptr [rbp - 0x140]
    rax = v5229;

    // 0x180427180: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x180427187: sub rax, rcx
    rax = t324;

    // 0x18042718a: sub rax, rsi
    rax = t325;

    // 0x180427197: add r8, rax
    r8 = t326;

    // 0x18042719a: or r9, r10
    r9 = v8775;

    // 0x1804271b1: add rcx, r9
    rcx = v9509;

    // 0x1804271bc: mov rax, qword ptr [rbp - 0x148]
    rax = v5255;

    // 0x1804271ca: add r14, rax
    r14 = v9536;

    // 0x1804271ee: imul rcx, qword ptr [rbp - 0x158]
    rcx = t327;

    // 0x1804271f6: mov r8, qword ptr [rbp - 0x190]
    r8 = v2805;

    // 0x1804271fd: sub r9, r8
    r9 = v9571;

    // 0x180427204: mov r14, rdx
    r14 = v9159;

    // 0x180427215: add r8, r9
    r8 = v9591;

    // 0x180427218: sub rcx, r8
    rcx = v9577;

    // 0x18042721b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7755;

    // 0x180427223: add r9, rcx
    r9 = v9621;

    // 0x180427226: sub rsi, r9
    rsi = v9599;

    // 0x180427233: mov rax, qword ptr [rbp - 0x78]
    rax = v6118;

    // 0x18042724d: sub r9, r8
    r9 = v9645;

    // 0x180427250: sub r9, rsi
    r9 = v9659;

    // 0x180427253: sub r9, rcx
    r9 = v9667;

    // 0x180427256: sub r10, r8
    r10 = v9651;

    // 0x180427259: sub r10, rsi
    r10 = v9683;

    // 0x18042725c: sub r10, rcx
    r10 = v9691;

    // 0x18042725f: add rcx, r8
    rcx = v9603;

    // 0x180427262: add rcx, rsi
    rcx = v9655;

    // 0x180427269: sub r10, r9
    r10 = v9699;

    // 0x18042726c: add rcx, r9
    rcx = v9723;

    // 0x180427273: add rcx, r10
    rcx = v9743;

    // 0x180427288: imul rsi, qword ptr [rbp - 0x48]
    rsi = t328;

    // 0x180427297: add rcx, rsi
    rcx = t329;

    // 0x18042729a: imul rcx, qword ptr [rbp - 0x30]
    rcx = v9774;

    // 0x18042729f: sub rsi, rcx
    rsi = t330;

    // 0x1804272ac: add r15, rsi
    r15 = t331;

    // 0x1804272bd: mov rax, qword ptr [rbp - 0x40]
    rax = v5164;

    // 0x1804272c4: mov r10, rdx
    r10 = v9619;

    // 0x1804272cb: sub rsi, r15
    rsi = v9786;

    // 0x1804272d8: add r8, rsi
    r8 = t332;

    // 0x1804272df: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v3834;

    // 0x1804272f8: add r11, r14
    r11 = v9848;

    // 0x180427317: add r14, rbx
    r14 = v9876;

    // 0x18042731a: mov rdx, qword ptr [rbp - 8]
    rdx = v8054;

    // 0x180427322: add r11, r14
    r11 = v9890;

    // 0x180427325: sub rbx, r14
    rbx = v9876;

    // 0x18042732c: add rbx, r11
    rbx = v9894;

    // 0x180427337: add r9, rax
    r9 = v9810;

    // 0x180427347: mov rbx, rdx
    rbx = v9888;

    // 0x18042734e: add r10, r9
    r10 = v9933;

    // 0x18042735e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8407;

    // 0x180427366: add r9, r10
    r9 = v9957;

    // 0x180427383: mov r14, qword ptr [rbp - 0x18]
    r14 = v8559;

    // 0x18042738b: add r11, r10
    r11 = v10001;

    // 0x1804273a3: add r9, qword ptr [rbp - 0x88]
    r9 = t333;

    // 0x1804273b8: sub r10, r9
    r10 = v10056;

    // 0x1804273c2: sub rdi, r9
    rdi = v10070;

    // 0x1804273c5: sub rdi, r10
    rdi = v10078;

    // 0x1804273d5: add r10, r9
    r10 = v10052;

    // 0x1804273e2: add rdi, r10
    rdi = v10112;

    // 0x1804273e9: add rdi, r11
    rdi = v10114;

    // 0x1804273fe: mov r10, rdx
    r10 = v9975;

    // 0x18042740f: add r9, rdi
    r9 = v10153;

    // 0x180427424: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7422;

    // 0x180427428: sub rdi, rdx
    rdi = t334;

    // 0x18042742b: add rdx, rax
    rdx = t335;

    // 0x180427438: add r9, rdx
    r9 = t336;

    // 0x18042743f: mov rax, r10
    rax = v10147;

    // 0x180427442: add r9, rdi
    r9 = v10196;

    // 0x18042744d: sub rsi, r8
    rsi = v9826;

    // 0x18042745a: lea r9, [rsi + rdi]
    r9 = t337;

    // 0x180427462: sub rsi, r9
    rsi = v10229;

    // 0x18042746f: add r10, rsi
    r10 = t338;

    // 0x180427476: sub rsi, r10
    rsi = v10245;

    // 0x180427479: add rsi, rdi
    rsi = t339;

    // 0x180427480: add rcx, qword ptr [rbp - 0x180]
    rcx = t340;

    // 0x180427487: add rcx, r15
    rcx = v10287;

    // 0x18042748a: add rcx, r8
    rcx = v10295;

    // 0x18042748d: add rcx, r9
    rcx = v10303;

    // 0x180427490: add rcx, r10
    rcx = v10311;

    // 0x180427493: add rcx, rsi
    rcx = v10319;

    // 0x1804274a0: add rax, rcx
    rax = t341;

    // 0x1804274a3: add rax, qword ptr [rbp - 0x98]
    rax = t342;

    // 0x1804274b1: pop rbp
    rbp = v2057;

    // 0x1803c725f: mov rsp, r12
    rsp = v8895;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8858;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8995;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9304;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9376;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9430;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9517;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9550;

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
    rax = v9747;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9914;

    // 0x180085221: mov rsi, r9
    rsi = v10407;

    // 0x180085224: mov rdi, r8
    rdi = v10385;

    // 0x180085227: mov rax, rcx
    rax = v10393;

    // 0x180085234: mov r9, rdx
    r9 = v10395;

    // 0x180085237: imul r9, r8
    r9 = t343;

    // 0x18008523b: mov r15, r9
    r15 = v10535;

    // 0x18008523e: shr r15, 0x20
    r15 = t344;

    // 0x180085242: mov rcx, r9
    rcx = v10535;

    // 0x180085245: shr rcx, 0x3c
    rcx = t345;

    // 0x180085249: shr r15, cl
    r15 = t346;

    // 0x18008524c: xor r15, r9
    r15 = t347;

    // 0x18008524f: imul r15, r8
    r15 = t348;

    // 0x180085253: xor r15, rdx
    r15 = t349;

    // 0x18008525a: or rdi, rax
    rdi = t350;

    // 0x18008525d: mov rbx, qword ptr [rsi + 8]
    rbx = 0x0;

    // 0x1800852d8: imul rax, r15
    rax = t351;

    // 0x1800852e6: xor rdx, rcx
    rdx = t352;

    // 0x1800852e9: xor rdx, rax
    rdx = t353;

    // 0x1800852f6: and rax, rdx
    rax = t354;

    // 0x1800852f9: shr rdx, 0x27
    rdx = t355;

    // 0x180085307: imul rcx, r15
    rcx = t356;

    // 0x180085312: sub r10, rcx
    r10 = t357;

    // 0x18008531a: mov rcx, rdx
    rcx = v10638;

    // 0x18008531d: mov rdx, rax
    rdx = v10631;

    // 0x180085320: mov r8, rsi
    r8 = v10525;

    // 0x180085323: mov r9, rdi
    r9 = v10589;

    // 0x180085326: call r10
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t365;
    *(uint8_t*)0x7fff001fee7e = t366;
    *(uint8_t*)0x7fff001fee7d = t367;
    *(uint8_t*)0x7fff001fee7c = t368;
    *(uint8_t*)0x7fff001fee7b = t369;
    *(uint8_t*)0x7fff001fee7a = t370;
    *(uint8_t*)0x7fff001fee79 = t371;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t379;
    *(uint8_t*)0x7fff001feebe = t380;
    *(uint8_t*)0x7fff001feebd = t381;
    *(uint8_t*)0x7fff001feebc = t382;
    *(uint8_t*)0x7fff001feebb = t383;
    *(uint8_t*)0x7fff001feeba = t384;
    *(uint8_t*)0x7fff001feeb9 = t385;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t386;
    *(uint8_t*)0x7fff001feec6 = t387;
    *(uint8_t*)0x7fff001feec5 = t388;
    *(uint8_t*)0x7fff001feec4 = t389;
    *(uint8_t*)0x7fff001feec3 = t390;
    *(uint8_t*)0x7fff001feec2 = t391;
    *(uint8_t*)0x7fff001feec1 = t392;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t393;
    *(uint8_t*)0x7fff001feee6 = t394;
    *(uint8_t*)0x7fff001feee5 = t395;
    *(uint8_t*)0x7fff001feee4 = t396;
    *(uint8_t*)0x7fff001feee3 = t397;
    *(uint8_t*)0x7fff001feee2 = t398;
    *(uint8_t*)0x7fff001feee1 = t399;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t400;
    *(uint8_t*)0x7fff001feefe = t401;
    *(uint8_t*)0x7fff001feefd = t402;
    *(uint8_t*)0x7fff001feefc = t403;
    *(uint8_t*)0x7fff001feefb = t404;
    *(uint8_t*)0x7fff001feefa = t405;
    *(uint8_t*)0x7fff001feef9 = t406;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t407;
    *(uint8_t*)0x7fff001fef0e = t408;
    *(uint8_t*)0x7fff001fef0d = t409;
    *(uint8_t*)0x7fff001fef0c = t410;
    *(uint8_t*)0x7fff001fef0b = t411;
    *(uint8_t*)0x7fff001fef0a = t412;
    *(uint8_t*)0x7fff001fef09 = t413;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t414;
    *(uint8_t*)0x7fff001fef36 = t415;
    *(uint8_t*)0x7fff001fef35 = t416;
    *(uint8_t*)0x7fff001fef34 = t417;
    *(uint8_t*)0x7fff001fef33 = t418;
    *(uint8_t*)0x7fff001fef32 = t419;
    *(uint8_t*)0x7fff001fef31 = t420;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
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

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t428;
    *(uint8_t*)0x7fff001fef7e = t429;
    *(uint8_t*)0x7fff001fef7d = t430;
    *(uint8_t*)0x7fff001fef7c = t431;
    *(uint8_t*)0x7fff001fef7b = t432;
    *(uint8_t*)0x7fff001fef7a = t433;
    *(uint8_t*)0x7fff001fef79 = t434;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t435;
    *(uint8_t*)0x7fff001fefbe = t436;
    *(uint8_t*)0x7fff001fefbd = t437;
    *(uint8_t*)0x7fff001fefbc = t438;
    *(uint8_t*)0x7fff001fefbb = t439;
    *(uint8_t*)0x7fff001fefba = t440;
    *(uint8_t*)0x7fff001fefb9 = t441;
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
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e59a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e230c8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e230d9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180425cf9: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180425d0c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x180425d40: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf1;
    *(uint64_t*)0x7fff001feca8 = v2828;

    // 0x180425d54: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2805;

    // 0x180425ddf: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2931;

    // 0x180425e05: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v2987;

    // 0x180425e1e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3094;

    // 0x180425e64: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3174;

    // 0x180425e75: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3196;

    // 0x180425e7d: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3214;

    // 0x180425e8d: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x27;
    *(uint8_t*)0x7fff001fed96 = 0xb8;
    *(uint8_t*)0x7fff001fed95 = 0x66;
    *(uint8_t*)0x7fff001fed94 = 0xa0;
    *(uint8_t*)0x7fff001fed93 = 0x13;
    *(uint8_t*)0x7fff001fed92 = 0xec;
    *(uint8_t*)0x7fff001fed91 = 0xd5;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x180425e94: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf3b43555781e2371;

    // 0x180425e9a: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3257;

    // 0x180425ead: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf3b43555781e2372;

    // 0x180425eb6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3287;

    // 0x180425f33: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t442;
    *(uint8_t*)0x7fff001fecce = t443;
    *(uint8_t*)0x7fff001feccd = t444;
    *(uint8_t*)0x7fff001feccc = t445;
    *(uint8_t*)0x7fff001feccb = t446;
    *(uint8_t*)0x7fff001fecca = t447;
    *(uint8_t*)0x7fff001fecc9 = t448;
    *(uint64_t*)0x7fff001fecc8 = v3419;

    // 0x180425f4a: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t449;
    *(uint8_t*)0x7fff001fed26 = t450;
    *(uint8_t*)0x7fff001fed25 = t451;
    *(uint8_t*)0x7fff001fed24 = t452;
    *(uint8_t*)0x7fff001fed23 = t453;
    *(uint8_t*)0x7fff001fed22 = t454;
    *(uint8_t*)0x7fff001fed21 = t455;
    *(uint64_t*)0x7fff001fed20 = v3359;

    // 0x180425f76: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t456;
    *(uint8_t*)0x7fff001fedc6 = t457;
    *(uint8_t*)0x7fff001fedc5 = t458;
    *(uint8_t*)0x7fff001fedc4 = t459;
    *(uint8_t*)0x7fff001fedc3 = t460;
    *(uint8_t*)0x7fff001fedc2 = t461;
    *(uint8_t*)0x7fff001fedc1 = t462;
    *(uint64_t*)0x7fff001fedc0 = v3415;

    // 0x180425f8a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t463;
    *(uint8_t*)0x7fff001fecc6 = t464;
    *(uint8_t*)0x7fff001fecc5 = t465;
    *(uint8_t*)0x7fff001fecc4 = t466;
    *(uint8_t*)0x7fff001fecc3 = t467;
    *(uint8_t*)0x7fff001fecc2 = t468;
    *(uint8_t*)0x7fff001fecc1 = t469;
    *(uint64_t*)0x7fff001fecc0 = v3525;

    // 0x180425f9b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3547;

    // 0x180425fa9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3576;

    // 0x180425fb5: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t470;
    *(uint8_t*)0x7fff001fecbe = t471;
    *(uint8_t*)0x7fff001fecbd = t472;
    *(uint8_t*)0x7fff001fecbc = t473;
    *(uint8_t*)0x7fff001fecbb = t474;
    *(uint8_t*)0x7fff001fecba = t475;
    *(uint8_t*)0x7fff001fecb9 = t476;
    *(uint64_t*)0x7fff001fecb8 = v3591;

    // 0x180425fd1: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t477;
    *(uint8_t*)0x7fff001fed7e = t478;
    *(uint8_t*)0x7fff001fed7d = t479;
    *(uint8_t*)0x7fff001fed7c = t480;
    *(uint8_t*)0x7fff001fed7b = t481;
    *(uint8_t*)0x7fff001fed7a = t482;
    *(uint8_t*)0x7fff001fed79 = t483;
    *(uint64_t*)0x7fff001fed78 = v3612;

    // 0x180425fe2: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t484;
    *(uint8_t*)0x7fff001fed66 = t485;
    *(uint8_t*)0x7fff001fed65 = t486;
    *(uint8_t*)0x7fff001fed64 = t487;
    *(uint8_t*)0x7fff001fed63 = t488;
    *(uint8_t*)0x7fff001fed62 = t489;
    *(uint8_t*)0x7fff001fed61 = t490;
    *(uint64_t*)0x7fff001fed60 = v3634;

    // 0x180425ffd: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180426009: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180426012: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18042605c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t491;
    *(uint8_t*)0x7fff001fecd6 = t492;
    *(uint8_t*)0x7fff001fecd5 = t493;
    *(uint8_t*)0x7fff001fecd4 = t494;
    *(uint8_t*)0x7fff001fecd3 = t495;
    *(uint8_t*)0x7fff001fecd2 = t496;
    *(uint8_t*)0x7fff001fecd1 = t497;
    *(uint64_t*)0x7fff001fecd0 = v3793;

    // 0x18042606b: and eax, edx
    *(bytes<0>*)<sym> = t498;

    // 0x18042606d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t499;
    *(uint8_t*)0x7fff001fedee = t500;
    *(uint8_t*)0x7fff001feded = t501;
    *(uint8_t*)0x7fff001fedec = t502;
    *(uint8_t*)0x7fff001fedeb = t503;
    *(uint8_t*)0x7fff001fedea = t504;
    *(uint8_t*)0x7fff001fede9 = t505;
    *(uint64_t*)0x7fff001fede8 = v3816;

    // 0x180426079: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3834;

    // 0x180426094: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t506;
    *(uint8_t*)0x7fff001fed76 = t507;
    *(uint8_t*)0x7fff001fed75 = t508;
    *(uint8_t*)0x7fff001fed74 = t509;
    *(uint8_t*)0x7fff001fed73 = t510;
    *(uint8_t*)0x7fff001fed72 = t511;
    *(uint8_t*)0x7fff001fed71 = t512;
    *(uint64_t*)0x7fff001fed70 = v3632;

    // 0x18042609b: neg ebx
    *(bytes<0>*)<sym> = t513;

    // 0x1804260a2: and ebx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x1804260a7: sub r14d, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1804260aa: and r14d, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1804260b6: cmp ebx, r14d
    *(bytes<0>*)<sym> = t517;

    // 0x1804260bf: test ebx, ebx
    *(bytes<0>*)<sym> = v3884;

    // 0x1804260c4: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t518;

    // 0x1804260cb: sub r8d, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1804260ce: add r8d, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1804260db: neg ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1804260dd: and ebx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x1804260df: and r10d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1804260e9: cmp ebx, r10d
    *(bytes<0>*)<sym> = t523;

    // 0x1804260f0: add edi, esi
    *(bytes<0>*)<sym> = t524;

    // 0x1804260f5: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t525;

    // 0x1804260ff: and r10d, esi
    *(bytes<0>*)<sym> = t526;

    // 0x180426102: or r10d, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x180426109: test ebx, ebx
    *(bytes<0>*)<sym> = v4001;

    // 0x180426113: and edi, edx
    *(bytes<0>*)<sym> = t528;

    // 0x180426115: or edi, esi
    *(bytes<0>*)<sym> = t529;

    // 0x180426117: add edi, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x18042611a: sub ecx, edi
    *(bytes<0>*)<sym> = t531;

    // 0x18042611c: add ecx, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x180426143: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t533;
    *(uint8_t*)0x7fff001fedce = t534;
    *(uint8_t*)0x7fff001fedcd = t535;
    *(uint8_t*)0x7fff001fedcc = t536;
    *(uint8_t*)0x7fff001fedcb = t537;
    *(uint8_t*)0x7fff001fedca = t538;
    *(uint8_t*)0x7fff001fedc9 = t539;
    *(uint64_t*)0x7fff001fedc8 = v4166;

    // 0x180426195: xor edx, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x1804261b2: and r9d, edi
    *(bytes<0>*)<sym> = t541;

    // 0x1804261b5: mov r14d, edi
    *(bytes<0>*)<sym> = t542;

    // 0x1804261bd: and r14d, eax
    *(bytes<0>*)<sym> = t543;

    // 0x1804261d5: shr r9d, 0xb
    *(bytes<0>*)<sym> = t544;

    // 0x180426200: mov ecx, esi
    *(bytes<0>*)<sym> = t545;

    // 0x180426208: mov edi, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x180426216: xor edx, 0x817f5423
    *(bytes<0>*)<sym> = t547;

    // 0x18042621c: lea r8d, [rdx + 0x57802fb5]
    *(bytes<0>*)<sym> = t548;

    // 0x180426226: shr r15d, 0x16
    *(bytes<0>*)<sym> = t549;

    // 0x180426247: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042625a: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180426265: add edx, 0x57802fb5
    *(bytes<0>*)<sym> = t550;

    // 0x18042626b: shr r8d, 0xb
    *(bytes<0>*)<sym> = t551;

    // 0x18042627c: and edx, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x180426288: cmp bx, dx
    *(bytes<0>*)<sym> = t553;

    // 0x18042628f: add r8d, r11d
    *(bytes<0>*)<sym> = t554;

    // 0x18042629b: and ebx, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x1804262a1: cmp r9w, bx
    *(bytes<0>*)<sym> = t556;

    // 0x1804262ab: test r8d, 0x7ff
    *(bytes<0>*)<sym> = t555;

    // 0x1804262b5: and ebx, r11d
    *(bytes<0>*)<sym> = t557;

    // 0x1804262b8: or ebx, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x1804262bb: add ebx, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x1804262c1: shr r9d, 6
    *(bytes<0>*)<sym> = t560;

    // 0x1804262c5: and r9d, 0xf
    *(bytes<0>*)<sym> = t561;

    // 0x1804262cc: mov r10d, r9d
    *(bytes<0>*)<sym> = t562;

    // 0x1804262cf: lea r8d, [r9 + rsi]
    *(bytes<0>*)<sym> = t563;

    // 0x1804262eb: cmp r10b, dil
    *(bytes<0>*)<sym> = t564;

    // 0x1804262f1: mov edi, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x1804262f6: cmp r11b, r10b
    *(bytes<0>*)<sym> = t566;

    // 0x180426300: cmp r11b, r8b
    *(bytes<0>*)<sym> = t567;

    // 0x18042630c: shl r15d, 0xb
    *(bytes<0>*)<sym> = t568;

    // 0x180426310: or r15d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x180426313: shl ebx, 0x16
    *(bytes<0>*)<sym> = t570;

    // 0x180426316: and r15d, r13d
    *(bytes<0>*)<sym> = t571;

    // 0x180426319: or r15d, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x18042631c: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = t573;
    *(uint8_t*)0x7fff001fecde = t574;
    *(uint8_t*)0x7fff001fecdd = t575;
    *(uint8_t*)0x7fff001fecdc = t576;
    *(uint8_t*)0x7fff001fecdb = t577;
    *(uint8_t*)0x7fff001fecda = t578;
    *(uint8_t*)0x7fff001fecd9 = t579;
    *(uint64_t*)0x7fff001fecd8 = v4943;

    // 0x180426323: shr r15d, cl
    *(bytes<0>*)<sym> = t580;

    // 0x180426326: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = t581;
    *(uint8_t*)0x7fff001fecfe = t582;
    *(uint8_t*)0x7fff001fecfd = t583;
    *(uint8_t*)0x7fff001fecfc = t584;
    *(uint8_t*)0x7fff001fecfb = t585;
    *(uint8_t*)0x7fff001fecfa = t586;
    *(uint8_t*)0x7fff001fecf9 = t587;
    *(uint64_t*)0x7fff001fecf8 = v4962;

    // 0x180426342: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t588;
    *(uint8_t*)0x7fff001fece6 = t589;
    *(uint8_t*)0x7fff001fece5 = t590;
    *(uint8_t*)0x7fff001fece4 = t591;
    *(uint8_t*)0x7fff001fece3 = t592;
    *(uint8_t*)0x7fff001fece2 = t593;
    *(uint8_t*)0x7fff001fece1 = t594;
    *(uint64_t*)0x7fff001fece0 = v4986;

    // 0x18042635c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t595;
    *(uint8_t*)0x7fff001fecb6 = t596;
    *(uint8_t*)0x7fff001fecb5 = t597;
    *(uint8_t*)0x7fff001fecb4 = t598;
    *(uint8_t*)0x7fff001fecb3 = t599;
    *(uint8_t*)0x7fff001fecb2 = t600;
    *(uint8_t*)0x7fff001fecb1 = t601;
    *(uint64_t*)0x7fff001fecb0 = v5011;

    // 0x180426377: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb73eb153d84b3b2c;

    // 0x1804263c5: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5082;

    // 0x1804263d6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v4521;

    // 0x1804263f3: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5151;

    // 0x1804263fa: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x26;
    *(uint8_t*)0x7fff001fedf6 = 0xe0;
    *(uint8_t*)0x7fff001fedf5 = 0xd3;
    *(uint8_t*)0x7fff001fedf4 = 0x33;
    *(uint8_t*)0x7fff001fedf3 = 0x28;
    *(uint8_t*)0x7fff001fedf2 = 0xb3;
    *(uint8_t*)0x7fff001fedf1 = 0x6d;
    *(uint64_t*)0x7fff001fedf0 = v5164;

    // 0x180426402: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t602;
    *(uint8_t*)0x7fff001fed1e = t603;
    *(uint8_t*)0x7fff001fed1d = t604;
    *(uint8_t*)0x7fff001fed1c = t605;
    *(uint8_t*)0x7fff001fed1b = t606;
    *(uint8_t*)0x7fff001fed1a = t607;
    *(uint8_t*)0x7fff001fed19 = t608;
    *(uint64_t*)0x7fff001fed18 = v5177;

    // 0x18042640d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t609;
    *(uint8_t*)0x7fff001fed0e = t610;
    *(uint8_t*)0x7fff001fed0d = t611;
    *(uint8_t*)0x7fff001fed0c = t612;
    *(uint8_t*)0x7fff001fed0b = t613;
    *(uint8_t*)0x7fff001fed0a = t614;
    *(uint8_t*)0x7fff001fed09 = t615;
    *(uint64_t*)0x7fff001fed08 = v5190;

    // 0x18042641b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t616;
    *(uint8_t*)0x7fff001fed6e = t617;
    *(uint8_t*)0x7fff001fed6d = t618;
    *(uint8_t*)0x7fff001fed6c = t619;
    *(uint8_t*)0x7fff001fed6b = t620;
    *(uint8_t*)0x7fff001fed6a = t621;
    *(uint8_t*)0x7fff001fed69 = t622;
    *(uint64_t*)0x7fff001fed68 = v5203;

    // 0x180426429: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t623;
    *(uint8_t*)0x7fff001fedde = t624;
    *(uint8_t*)0x7fff001feddd = t625;
    *(uint8_t*)0x7fff001feddc = t626;
    *(uint8_t*)0x7fff001feddb = t627;
    *(uint8_t*)0x7fff001fedda = t628;
    *(uint8_t*)0x7fff001fedd9 = t629;
    *(uint64_t*)0x7fff001fedd8 = v5216;

    // 0x180426434: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t630;
    *(uint8_t*)0x7fff001fecf6 = t631;
    *(uint8_t*)0x7fff001fecf5 = t632;
    *(uint8_t*)0x7fff001fecf4 = t633;
    *(uint8_t*)0x7fff001fecf3 = t634;
    *(uint8_t*)0x7fff001fecf2 = t635;
    *(uint8_t*)0x7fff001fecf1 = t636;
    *(uint64_t*)0x7fff001fecf0 = v5229;

    // 0x180426442: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t637;
    *(uint8_t*)0x7fff001fed06 = t638;
    *(uint8_t*)0x7fff001fed05 = t639;
    *(uint8_t*)0x7fff001fed04 = t640;
    *(uint8_t*)0x7fff001fed03 = t641;
    *(uint8_t*)0x7fff001fed02 = t642;
    *(uint8_t*)0x7fff001fed01 = t643;
    *(uint64_t*)0x7fff001fed00 = v5242;

    // 0x180426450: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v5255;

    // 0x18042645b: movups xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint8_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint128_t*)0x7fff001ff1e0 = 0x0;

    // 0x18042646f: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5295;

    // 0x1804264a6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5350;

    // 0x1804264e1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf1;
    *(uint64_t*)0x7fff001fed38 = v5438;

    // 0x180426546: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18042656a: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18042657f: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042659c: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5530;

    // 0x1804265ae: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804265b4: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180426609: mov qword ptr [rbx + rcx], rax
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint64_t*)0x7fff001ff1f0 = v5793;

    // 0x1804266c1: cmp dword ptr [rbp - 0xac], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804266e3: cmp dword ptr [rbp - 0xb0], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804266ed: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180426718: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6118;

    // 0x180426746: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint64_t*)0x7fff001ff1f8 = v6172;

    // 0x180426762: mov word ptr [rcx + rdx], ax
    *(uint8_t*)0x7fff001ff1e1 = 0x6e;
    *(uint16_t*)0x7fff001ff1e0 = 0x6e75;

    // 0x18042678f: mov edi, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x180426797: and edi, r9d
    *(bytes<0>*)<sym> = t645;

    // 0x18042679e: add ecx, edx
    *(bytes<0>*)<sym> = t646;

    // 0x1804267a0: and ecx, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x1804267b4: mov ebx, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x1804267b7: and ebx, r9d
    *(bytes<0>*)<sym> = t649;

    // 0x1804267bc: cmp edi, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x1804267c1: add esi, edx
    *(bytes<0>*)<sym> = t651;

    // 0x1804267c3: lea edi, [rsi + r8]
    *(bytes<0>*)<sym> = t652;

    // 0x1804267d1: and r8d, r9d
    *(bytes<0>*)<sym> = t653;

    // 0x1804267d8: add r14d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t654;

    // 0x1804267e1: cmp ebx, r8d
    *(bytes<0>*)<sym> = t655;

    // 0x1804267eb: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t656;

    // 0x1804267f5: and r8d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1804267f8: or r8d, edi
    *(bytes<0>*)<sym> = t658;

    // 0x1804267fb: add r8d, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x180426874: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6170;

    // 0x1804268a1: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804268b2: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804268c9: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804268d7: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804268f5: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042691b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x38;
    *(uint8_t*)0x7fff001fedd2 = 0x1a;
    *(uint8_t*)0x7fff001fedd1 = 0xa3;
    *(uint64_t*)0x7fff001fedd0 = v6861;

    // 0x18042693d: mov byte ptr [r14 + rdx], al
    *(uint8_t*)0x7fff001ff1e2 = 0x6b;

    // 0x1804269fe: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x42;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0xde;
    *(uint8_t*)0x7fff001feddc = 0x35;
    *(uint8_t*)0x7fff001feddb = 0x48;
    *(uint8_t*)0x7fff001fedda = 0xc9;
    *(uint8_t*)0x7fff001fedd9 = 0x42;
    *(uint64_t*)0x7fff001fedd8 = v7139;

    // 0x180426ad2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7388;

    // 0x180426aed: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t660;
    *(uint8_t*)0x7fff001fedfe = t661;
    *(uint8_t*)0x7fff001fedfd = t662;
    *(uint8_t*)0x7fff001fedfc = t663;
    *(uint8_t*)0x7fff001fedfb = t664;
    *(uint8_t*)0x7fff001fedfa = t665;
    *(uint8_t*)0x7fff001fedf9 = t666;
    *(uint64_t*)0x7fff001fedf8 = v7422;

    // 0x180426af5: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7416;

    // 0x180426b4a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7545;

    // 0x180426b90: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7632;

    // 0x180426bd8: cmp r11, rax
    *(bytes<0>*)<sym> = t667;

    // 0x180426bde: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7736;

    // 0x180426bf2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7755;

    // 0x180426ce0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t668;

    // 0x180426cf3: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8054;

    // 0x180426d26: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t669;
    *(uint8_t*)0x7fff001fedae = t670;
    *(uint8_t*)0x7fff001fedad = t671;
    *(uint8_t*)0x7fff001fedac = t672;
    *(uint8_t*)0x7fff001fedab = t673;
    *(uint8_t*)0x7fff001fedaa = t674;
    *(uint8_t*)0x7fff001feda9 = t675;
    *(uint64_t*)0x7fff001feda8 = v8123;

    // 0x180426e20: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8407;

    // 0x180426e6c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2b2444203576ecf7;

    // 0x180426ed6: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8559;

    // 0x180426f7f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8836;

    // 0x180426f9c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t676;
    *(uint8_t*)0x7fff001fed9e = t677;
    *(uint8_t*)0x7fff001fed9d = t678;
    *(uint8_t*)0x7fff001fed9c = t679;
    *(uint8_t*)0x7fff001fed9b = t680;
    *(uint8_t*)0x7fff001fed9a = t681;
    *(uint8_t*)0x7fff001fed99 = t682;
    *(uint64_t*)0x7fff001fed98 = v8876;

    // 0x180426faa: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t676;
    *(uint8_t*)0x7fff001fee46 = t677;
    *(uint8_t*)0x7fff001fee45 = t678;
    *(uint8_t*)0x7fff001fee44 = t679;
    *(uint8_t*)0x7fff001fee43 = t680;
    *(uint8_t*)0x7fff001fee42 = t681;
    *(uint8_t*)0x7fff001fee41 = t682;
    *(uint64_t*)0x7fff001fee40 = v8876;

    // 0x180426fae: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8858;

    // 0x180426fec: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t683;
    *(uint8_t*)0x7fff001feebe = t684;
    *(uint8_t*)0x7fff001feebd = t685;
    *(uint8_t*)0x7fff001feebc = t686;
    *(uint8_t*)0x7fff001feebb = t687;
    *(uint8_t*)0x7fff001feeba = t688;
    *(uint8_t*)0x7fff001feeb9 = t689;
    *(uint64_t*)0x7fff001feeb8 = v8995;

    // 0x180427009: lea ebx, [rcx + 1]
    *(bytes<0>*)<sym> = t690;

    // 0x180427014: and ebx, eax
    *(bytes<0>*)<sym> = t691;

    // 0x180427021: add eax, r8d
    *(bytes<0>*)<sym> = t692;

    // 0x180427031: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t693;

    // 0x18042703a: and r11d, r8d
    *(bytes<0>*)<sym> = t694;

    // 0x18042703d: add r11d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t695;

    // 0x1804270df: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t696;
    *(uint8_t*)0x7fff001feec6 = t697;
    *(uint8_t*)0x7fff001feec5 = t698;
    *(uint8_t*)0x7fff001feec4 = t699;
    *(uint8_t*)0x7fff001feec3 = t700;
    *(uint8_t*)0x7fff001feec2 = t701;
    *(uint8_t*)0x7fff001feec1 = t702;
    *(uint64_t*)0x7fff001feec0 = v9304;

    // 0x18042712a: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t703;
    *(uint8_t*)0x7fff001feece = t704;
    *(uint8_t*)0x7fff001feecd = t705;
    *(uint8_t*)0x7fff001feecc = t706;
    *(uint8_t*)0x7fff001feecb = t707;
    *(uint8_t*)0x7fff001feeca = t708;
    *(uint8_t*)0x7fff001feec9 = t709;
    *(uint64_t*)0x7fff001feec8 = v9376;

    // 0x180427164: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t710;
    *(uint8_t*)0x7fff001feee6 = t711;
    *(uint8_t*)0x7fff001feee5 = t712;
    *(uint8_t*)0x7fff001feee4 = t713;
    *(uint8_t*)0x7fff001feee3 = t714;
    *(uint8_t*)0x7fff001feee2 = t715;
    *(uint8_t*)0x7fff001feee1 = t716;
    *(uint64_t*)0x7fff001feee0 = v9430;

    // 0x1804271b4: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf0;
    *(uint64_t*)0x7fff001fef08 = v9517;

    // 0x1804271cd: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9550;

    // 0x180427276: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9747;

    // 0x18042732f: mov qword ptr [r12 + 0x190], rbx
    *(uint64_t*)0x7fff001fefd0 = v9914;

    // 0x18042738e: mov qword ptr [r12 + 0x198], r11
    *(uint64_t*)0x7fff001fefd8 = v10015;

    // 0x1804273ec: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v10126;

    // 0x180427412: mov qword ptr [r12 + 0x1a8], r9
    *(uint64_t*)0x7fff001fefe8 = v10155;

    // 0x180427445: mov qword ptr [r12 + 0x1b0], r9
    *(uint8_t*)0x7fff001feff7 = t717;
    *(uint8_t*)0x7fff001feff6 = t718;
    *(uint8_t*)0x7fff001feff5 = t719;
    *(uint8_t*)0x7fff001feff4 = t720;
    *(uint8_t*)0x7fff001feff3 = t721;
    *(uint8_t*)0x7fff001feff2 = t722;
    *(uint8_t*)0x7fff001feff1 = t723;
    *(uint64_t*)0x7fff001feff0 = v10210;

    // 0x1803c7262: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1803c7267;

    // 0x1803c726f: call 0x180085216
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1803c7274;

    // 0x180085216: push r15
    *(uint8_t*)0x7fff001feff7 = t724;
    *(uint8_t*)0x7fff001feff6 = t725;
    *(uint8_t*)0x7fff001feff5 = t726;
    *(uint8_t*)0x7fff001feff4 = t727;
    *(uint8_t*)0x7fff001feff3 = t728;
    *(uint8_t*)0x7fff001feff2 = t729;
    *(uint8_t*)0x7fff001feff1 = t730;
    *(uint64_t*)0x7fff001feff0 = v10401;

    // 0x180085218: push r14
    *(uint8_t*)0x7fff001fefef = t731;
    *(uint8_t*)0x7fff001fefee = t732;
    *(uint8_t*)0x7fff001fefed = t733;
    *(uint8_t*)0x7fff001fefec = t734;
    *(uint8_t*)0x7fff001fefeb = t735;
    *(uint8_t*)0x7fff001fefea = t736;
    *(uint8_t*)0x7fff001fefe9 = t737;
    *(uint64_t*)0x7fff001fefe8 = v10405;

    // 0x18008521a: push rsi
    *(uint8_t*)0x7fff001fefe7 = t738;
    *(uint8_t*)0x7fff001fefe6 = t739;
    *(uint8_t*)0x7fff001fefe5 = t740;
    *(uint8_t*)0x7fff001fefe4 = t741;
    *(uint8_t*)0x7fff001fefe3 = t742;
    *(uint8_t*)0x7fff001fefe2 = t743;
    *(uint8_t*)0x7fff001fefe1 = t744;
    *(uint64_t*)0x7fff001fefe0 = v10421;

    // 0x18008521b: push rdi
    *(uint8_t*)0x7fff001fefdf = t745;
    *(uint8_t*)0x7fff001fefde = t746;
    *(uint8_t*)0x7fff001fefdd = t747;
    *(uint8_t*)0x7fff001fefdc = t748;
    *(uint8_t*)0x7fff001fefdb = t749;
    *(uint8_t*)0x7fff001fefda = t750;
    *(uint8_t*)0x7fff001fefd9 = t751;
    *(uint64_t*)0x7fff001fefd8 = v10379;

    // 0x18008521c: push rbx
    *(uint8_t*)0x7fff001fefd7 = t752;
    *(uint8_t*)0x7fff001fefd6 = t753;
    *(uint8_t*)0x7fff001fefd5 = t754;
    *(uint8_t*)0x7fff001fefd4 = t755;
    *(uint8_t*)0x7fff001fefd3 = t756;
    *(uint8_t*)0x7fff001fefd2 = t757;
    *(uint8_t*)0x7fff001fefd1 = t758;
    *(uint64_t*)0x7fff001fefd0 = v10413;

    // 0x180085261: cmp rbx, qword ptr [rsi + 0x10]
    *(bytes<0>*)<sym> = v10596;

    // 0x180085315: mov qword ptr [rsp + 0x20], rbx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10596;

    // 0x180085326: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x8;
    *(uint8_t*)0x7fff001fef99 = 0x53;
    *(uint64_t*)0x7fff001fef98 = 0x180085329;

    // 0x16c2639fc1aa64ea: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t759;
    *(uint8_t*)0x26a5a5b2 = t759;

    // 0x16c2639fc1aa64ec: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t760;
    *(uint8_t*)0x26a5a5b2 = t760;

    // 0x16c2639fc1aa64ee: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t761;
    *(uint8_t*)0x26a5a5b2 = t761;

    // 0x16c2639fc1aa64f0: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t762;
    *(uint8_t*)0x26a5a5b2 = t762;

    // 0x16c2639fc1aa64f2: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t763;
    *(uint8_t*)0x26a5a5b2 = t763;

    // 0x16c2639fc1aa64f4: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t764;
    *(uint8_t*)0x26a5a5b2 = t764;

    // 0x16c2639fc1aa64f6: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t765;
    *(uint8_t*)0x26a5a5b2 = t765;

    // 0x16c2639fc1aa64f8: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t766;
    *(uint8_t*)0x26a5a5b2 = t766;

    // 0x16c2639fc1aa64fa: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t767;
    *(uint8_t*)0x26a5a5b2 = t767;

    // 0x16c2639fc1aa64fc: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t768;
    *(uint8_t*)0x26a5a5b2 = t768;

    // 0x16c2639fc1aa64fe: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t769;
    *(uint8_t*)0x26a5a5b2 = t769;

    // 0x16c2639fc1aa6500: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t770;
    *(uint8_t*)0x26a5a5b2 = t770;

    // 0x16c2639fc1aa6502: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t771;
    *(uint8_t*)0x26a5a5b2 = t771;

    // 0x16c2639fc1aa6504: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t772;
    *(uint8_t*)0x26a5a5b2 = t772;

    // 0x16c2639fc1aa6506: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t773;
    *(uint8_t*)0x26a5a5b2 = t773;

    // 0x16c2639fc1aa6508: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t774;
    *(uint8_t*)0x26a5a5b2 = t774;

    // 0x16c2639fc1aa650a: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t775;
    *(uint8_t*)0x26a5a5b2 = t775;

    // 0x16c2639fc1aa650c: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t776;
    *(uint8_t*)0x26a5a5b2 = t776;

    // 0x16c2639fc1aa650e: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t777;
    *(uint8_t*)0x26a5a5b2 = t777;

    // 0x16c2639fc1aa6510: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t778;
    *(uint8_t*)0x26a5a5b2 = t778;

    // 0x16c2639fc1aa6512: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t779;
    *(uint8_t*)0x26a5a5b2 = t779;

    // 0x16c2639fc1aa6514: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t780;
    *(uint8_t*)0x26a5a5b2 = t780;

    // 0x16c2639fc1aa6516: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t781;
    *(uint8_t*)0x26a5a5b2 = t781;

    // 0x16c2639fc1aa6518: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t782;
    *(uint8_t*)0x26a5a5b2 = t782;

    // 0x16c2639fc1aa651a: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t783;
    *(uint8_t*)0x26a5a5b2 = t783;

    // 0x16c2639fc1aa651c: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t784;
    *(uint8_t*)0x26a5a5b2 = t784;

    // 0x16c2639fc1aa651e: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t785;
    *(uint8_t*)0x26a5a5b2 = t785;

    // 0x16c2639fc1aa6520: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t786;
    *(uint8_t*)0x26a5a5b2 = t786;

    // 0x16c2639fc1aa6522: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t787;
    *(uint8_t*)0x26a5a5b2 = t787;

    // 0x16c2639fc1aa6524: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t788;
    *(uint8_t*)0x26a5a5b2 = t788;

    // 0x16c2639fc1aa6526: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t789;
    *(uint8_t*)0x26a5a5b2 = t789;

    // 0x16c2639fc1aa6528: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t790;
    *(uint8_t*)0x26a5a5b2 = t790;

    // 0x16c2639fc1aa652a: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t791;
    *(uint8_t*)0x26a5a5b2 = t791;

    // 0x16c2639fc1aa652c: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t792;
    *(uint8_t*)0x26a5a5b2 = t792;

    // 0x16c2639fc1aa652e: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t793;
    *(uint8_t*)0x26a5a5b2 = t793;

    // 0x16c2639fc1aa6530: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t794;
    *(uint8_t*)0x26a5a5b2 = t794;

    // 0x16c2639fc1aa6532: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t795;
    *(uint8_t*)0x26a5a5b2 = t795;

    // 0x16c2639fc1aa6534: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t796;
    *(uint8_t*)0x26a5a5b2 = t796;

    // 0x16c2639fc1aa6536: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t797;
    *(uint8_t*)0x26a5a5b2 = t797;

    // 0x16c2639fc1aa6538: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t798;
    *(uint8_t*)0x26a5a5b2 = t798;

    // 0x16c2639fc1aa653a: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t799;
    *(uint8_t*)0x26a5a5b2 = t799;
```
