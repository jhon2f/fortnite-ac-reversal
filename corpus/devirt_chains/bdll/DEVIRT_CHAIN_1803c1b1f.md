# Devirtualized pseudocode — chain bdll_1803c1b1f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c1b1f` |
| seed | `0xf4dfa1b3d6e7c400` |
| insns_emulated | `4000` |
| expected_insns | `1480` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2bb11267f88dd53a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1450 |
| raw mem_writes | 6182 |
| stmts after lifting | 2904 |
| constant-only writes before fold | 1325 |
| constant-only writes after fold  | 1325 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 734 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x2bb11267f88dc272
   rcx = 0x7d31b83fa178550d
   rdx = 0x1fcf80dd6a7fca10
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2bb11267f88dd53c
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2792)
    t2 = (v2807 - v2798)
    t3 = (v2823 + v2815)
    t4 = (v2798 + v2792)
    t5 = (v3001 - v2920)
    t6 = (v3003 - v2994)
    t7 = (v3019 + v3011)
    t8 = (v3029 + v2984)
    t9 = (v3061 + v2984)
   t10 = (v3082 + v2984)
   t11 = zext<?>(v3109)
   t12 = zext<?>(v3118)
   t13 = zext<?>(v3123)
   t14 = zext<?>(v3134)
   t15 = zext<?>(v3142)
   t16 = (v3174 >> 0x17)
   t17 = concat(0x0, (((~(v3205) & ~(v3209)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3225 == 0) ? 0x1 : 0x0))
   t19 = zext<?>(v3229)
   t20 = zext<?>(v3240)
   t21 = zext<?>(v3249)
   t22 = (v3250 << 0x17)
   t23 = (v3143 | v3262)
   t24 = zext<?>(v3276)
   t25 = (v3293 >> 0x2e)
   t26 = zext<?>(v3302)
   t27 = zext<?>(v3311)
   t28 = zext<?>(v3320)
   t29 = concat(0x0, (((~(v3337) & ~(v3341)) == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v3357 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3361)
   t32 = zext<?>(v3369)
   t33 = concat(0x0, ((v3396 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3396 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v3402)
   t36 = zext<?>(v3410)
   t37 = zext<?>(v3418)
   t38 = zext<?>(v3427)
   t39 = zext<?>(v3436)
   t40 = (v3437 << 0x2e)
   t41 = (v3269 & v3452)
   t42 = (v3454 | v3445)
   t43 = (v3470 ^ v3468)
   t44 = (v3472 * v3468)
   t45 = (v3483 >> 0x3c)
   t46 = (v3492 >> 0x20)
   t47 = (v3494 >> (zext<64>(extract<7:0>(v3485)) & 0x3f))
   t48 = (v3501 ^ v3479)
   t49 = (v3508 * v3468)
   t50 = (v3521 ^ v3519)
   t51 = (v3523 * v3519)
   t52 = (v3534 >> 0x3c)
   t53 = (v3543 >> 0x20)
   t54 = (v3545 >> (zext<64>(extract<7:0>(v3536)) & 0x3f))
   t55 = (v3552 ^ v3530)
   t56 = (v3559 * v3519)
   t57 = (v3566 ^ v3515)
   t58 = (v3577 ^ v3570)
   t59 = (v3588 ^ v3586)
   t60 = (v3590 * v3586)
   t61 = (v3601 >> 0x3c)
   t62 = (v3610 >> 0x20)
   t63 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t64 = (v3619 ^ v3597)
   t65 = (v3626 * v3586)
   t66 = (v3633 ^ v3515)
   t67 = (v3644 ^ v3637)
   t68 = (v3646 | v3579)
   t69 = concat(0x0, ((v3665 == 1) ? 0x1 : 0x0))
   t70 = (v3461 ^ v3669)
   t71 = (v3671 * v3669)
   t72 = (v3682 >> 0x3c)
   t73 = (v3691 >> 0x20)
   t74 = (v3693 >> (zext<64>(extract<7:0>(v3684)) & 0x3f))
   t75 = (v3700 ^ v3678)
   t76 = (v3707 * v3669)
   t77 = (v3714 ^ v3515)
   t78 = concat(0x0, ((v3740 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v3865)
   t80 = (v3866 * v3021)
   t81 = (v3879 - v3881)
   t82 = (v3883 + v2994)
   t83 = (v3899 + v3891)
   t84 = (v3901 + v3873)
   t85 = (v5234 ^ v5230)
   t86 = (v5236 * v5230)
   t87 = (v5247 >> 0x3c)
   t88 = (v5256 >> 0x20)
   t89 = (v5258 >> (zext<64>(extract<7:0>(v5249)) & 0x3f))
   t90 = (v5265 ^ v5243)
   t91 = (v5282 * v5230)
   t92 = (v5295 ^ v5293)
   t93 = (v5297 * v5293)
   t94 = (v5308 >> 0x3c)
   t95 = (v5317 >> 0x20)
   t96 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
   t97 = (v5335 ^ v5333)
   t98 = (v5337 * v5333)
   t99 = (v5348 >> 0x3c)
  t100 = (v5357 >> 0x20)
  t101 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t102 = (v5326 ^ v5304)
  t103 = (v5373 * v5293)
  t104 = (v5366 ^ v5344)
  t105 = (v5384 * v5333)
  t106 = (v5391 ^ v5289)
  t107 = (v5402 ^ v5395)
  t108 = (v5413 ^ v5411)
  t109 = (v5415 * v5411)
  t110 = (v5426 >> 0x3c)
  t111 = (v5435 >> 0x20)
  t112 = (v5437 >> (zext<64>(extract<7:0>(v5428)) & 0x3f))
  t113 = (v5444 ^ v5422)
  t114 = (v5451 * v5411)
  t115 = (v5458 ^ v5289)
  t116 = (v5469 ^ v5462)
  t117 = (v5380 ^ v5289)
  t118 = (v5500 + v5482)
  t119 = (v5471 | v5404)
  t120 = concat(0x0, ((v5522 == 1) ? 0x1 : 0x0))
  t121 = (v5528 ^ v5526)
  t122 = (v5530 * v5526)
  t123 = (v5541 >> 0x3c)
  t124 = (v5550 >> 0x20)
  t125 = (v5552 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
  t126 = (v5559 ^ v5537)
  t127 = (v5566 * v5526)
  t128 = (v5573 ^ v5289)
  t129 = concat(0x0, ((v5592 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5598)
  t131 = (v5502 * v5606)
  t132 = zext<?>(v5650)
  t133 = zext<?>(v5653)
  t134 = zext<?>(v5661)
  t135 = zext<?>(v5670)
  t136 = (v5678 >> 0x16)
  t137 = zext<?>(v5689)
  t138 = zext<?>(v5692)
  t139 = concat(0x0, (((~(v5720) & ~(v5724)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5728)
  t141 = zext<?>(v5737)
  t142 = (v5738 << 0x16)
  t143 = (v5671 | v5748)
  t144 = (v5762 >> 0x2c)
  t145 = zext<?>(v5778)
  t146 = zext<?>(v5787)
  t147 = concat(0x0, (((~(v5804) & ~(v5808)) == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((v5824 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5828)
  t150 = zext<?>(v5836)
  t151 = zext<?>(v5844)
  t152 = (v5845 << 0x2c)
  t153 = (v5862 & v5860)
  t154 = (v5864 | v5853)
  t155 = (v5880 ^ v5878)
  t156 = (v5884 * v5878)
  t157 = (v5895 >> 0x3c)
  t158 = (v5904 >> 0x20)
  t159 = (v5906 >> (zext<64>(extract<7:0>(v5897)) & 0x3f))
  t160 = (v5922 ^ v5920)
  t161 = (v5924 * v5920)
  t162 = (v5935 >> 0x3c)
  t163 = (v5944 >> 0x20)
  t164 = (v5946 >> (zext<64>(extract<7:0>(v5937)) & 0x3f))
  t165 = (v5913 ^ v5891)
  t166 = (v5960 * v5878)
  t167 = (v5953 ^ v5931)
  t168 = (v5971 * v5920)
  t169 = (v5967 ^ v5978)
  t170 = (v6000 - v5638)
  t171 = (v6012 ^ v6010)
  t172 = (v6014 * v6010)
  t173 = (v6025 >> 0x3c)
  t174 = (v6034 >> 0x20)
  t175 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
  t176 = (v6050 + v6002)
  t177 = (v6043 ^ v6021)
  t178 = (v6060 * v6010)
  t179 = (v6067 ^ v5978)
  t180 = (v6078 ^ v6071)
  t181 = concat(0x0, ((v6092 == 0) ? 0x1 : 0x0))
  t182 = (v6120 ^ v6107)
  t183 = (v6122 * v6107)
  t184 = (v6133 >> 0x3c)
  t185 = (v6142 >> 0x20)
  t186 = (v6144 >> (zext<64>(extract<7:0>(v6135)) & 0x3f))
  t187 = (v6151 ^ v6129)
  t188 = (v6158 * v6107)
  t189 = (v6165 ^ v5978)
  t190 = (v6176 ^ v6169)
  t191 = concat(0x0, ((v6190 == 0) ? 0x1 : 0x0))
  t192 = (v6185 | v6087)
  t193 = concat(0x0, ((v6217 == 1) ? 0x1 : 0x0))
  t194 = (v6223 ^ v6221)
  t195 = (v6225 * v6221)
  t196 = (v6236 >> 0x3c)
  t197 = (v6245 >> 0x20)
  t198 = (v6247 >> (zext<64>(extract<7:0>(v6238)) & 0x3f))
  t199 = (v6254 ^ v6232)
  t200 = (v6261 * v6221)
  t201 = (v6268 ^ v5978)
  t202 = concat(0x0, ((v6294 == 0) ? 0x1 : 0x0))
  t203 = concat(0x0, ((v6294 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v6315)
  t205 = (v6052 * v6316)
  t206 = (v6334 + v5638)
  t207 = (v6508 - v6378)
  t208 = (v6813 - v6378)
  t209 = (v6815 - v6518)
  t210 = (v6831 + v6823)
  t211 = (v6912 - v6378)
  t212 = (v6923 - v6518)
  t213 = (v6947 + v6939)
  t214 = (v6378 + v6961)
  t215 = (v6963 + v6957)
  t216 = (v6973 - v6965)
  t217 = (v6987 ^ v6983)
  t218 = (v6989 * v6983)
  t219 = (v7000 >> 0x3c)
  t220 = (v7009 >> 0x20)
  t221 = (v7011 >> (zext<64>(extract<7:0>(v7002)) & 0x3f))
  t222 = (v7027 ^ v7025)
  t223 = (v7029 * v7025)
  t224 = (v7040 >> 0x3c)
  t225 = (v7049 >> 0x20)
  t226 = (v7051 >> (zext<64>(extract<7:0>(v7042)) & 0x3f))
  t227 = (v7018 ^ v6996)
  t228 = (v7065 * v6983)
  t229 = (v7058 ^ v7036)
  t230 = (v7076 * v7025)
  t231 = (v7083 ^ v7072)
  t232 = (v7094 ^ v7087)
  t233 = (v7105 ^ v7103)
  t234 = (v7107 * v7103)
  t235 = (v7118 >> 0x3c)
  t236 = (v7127 >> 0x20)
  t237 = (v7129 >> (zext<64>(extract<7:0>(v7120)) & 0x3f))
  t238 = (v7136 ^ v7114)
  t239 = (v7143 * v7103)
  t240 = (v7150 ^ v7072)
  t241 = (v7161 ^ v7154)
  t242 = (v7163 | v7096)
  t243 = concat(extract<63:8>(v7198), ((v7203 == 1) ? 0x1 : 0x0))
  t244 = concat(extract<63:8>(v7198), 0x0)
  t245 = (v7216 ^ v7214)
  t246 = (v7220 * v7214)
  t247 = (v7231 >> 0x3c)
  t248 = (v7240 >> 0x20)
  t249 = (v7242 >> (zext<64>(extract<7:0>(v7233)) & 0x3f))
  t250 = (v7249 ^ v7227)
  t251 = (v7256 * v7214)
  t252 = (v7263 ^ v7072)
  t253 = concat(0x0, ((v7282 == 1) ? 0x1 : 0x0))
  t254 = (v7301 ^ v7299)
  t255 = (v7303 * v7299)
  t256 = (v7314 >> 0x3c)
  t257 = (v7323 >> 0x20)
  t258 = (v7325 >> (zext<64>(extract<7:0>(v7316)) & 0x3f))
  t259 = (v7332 ^ v7310)
  t260 = (v7339 * v7299)
  t261 = (v7346 ^ v7072)
  t262 = (v7350 - v6378)
  t263 = (v7357 - v6518)
  t264 = (v7373 - v6957)
  t265 = (v7397 + v7389)
  t266 = (v6378 + v3753)
  t267 = (v7407 + v6961)
  t268 = (v7415 + v6957)
  t269 = (v7439 + v7431)
  t270 = (v7487 & v7489)
  t271 = (v7491 + v7491)
  t272 = (v7485 + v7489)
  t273 = (v7506 - v7498)
  t274 = (v7518 >> 0x21)
  t275 = (v7485 >> 0x21)
  t276 = zext<?>(v7536)
  t277 = (v7546 & v7548)
  t278 = (v7508 & v7548)
  t279 = (v7564 >> 0x22)
  t280 = (v7527 >> 0x22)
  t281 = zext<?>(v7588)
  t282 = (v7510 & v7548)
  t283 = zext<?>(v7612)
  t284 = (v7613 << 0x22)
  t285 = (v7621 | v7597)
  t286 = (v7635 - v7489)
  t287 = (v7651 * v7628)
  t288 = (v7653 - v7489)
  t289 = (v7657 - v7647)
  t290 = (v7489 + v7677)
  t291 = -(v7677)
  t292 = (v7741 + v7685)
  t293 = (v7766 * v7768)
  t294 = (v7774 * v7770)
  t295 = (v7859 * v7770)
  t296 = (v7872 - v7768)
  t297 = (v7776 + v7768)
  t298 = (v8005 - v7898)
  t299 = (v8007 - v7898)
  t300 = (v7861 - v7898)
  t301 = (v8015 + v7898)
  t302 = (v8031 - v8055)
  t303 = (v8039 - v8055)
  t304 = (v8047 + v8055)
  t305 = (v8097 + v8105)
  t306 = (v7764 | v5599)
  t307 = (v8128 * v8146)
  t308 = (v7628 + v8152)
  t309 = (v8154 - v8148)
  t310 = (v8148 + v8170)
  t311 = (v8146 - v8174)
  t312 = (v8152 + v8199)
  t313 = (v8201 - v8148)
  t314 = (v8203 - v8170)
  t315 = (v8577 - v8148)
  t316 = (v8585 - v8170)
  t317 = (v8174 + v8603)
  t318 = (v8611 - v8227)
  t319 = (v8621 - v8227)
  t320 = (v8650 + v8227)
  t321 = (v8746 * v8748)
  t322 = (v8791 - v8750)
  t323 = (v8835 - v8750)
  t324 = (v8843 - v8825)
  t325 = (v8859 - v8750)
  t326 = (v8867 - v8825)
  t327 = (v8883 - v8750)
  t328 = (v8885 - v8825)
  t329 = (v8903 - v8750)
  t330 = (v8905 - v8825)
  t331 = (v8748 - v8750)
  t332 = (v8921 - v8825)
  t333 = (v8750 + v8637)
  t334 = (v8937 + v8825)
  t335 = (v8875 - v8955)
  t336 = (v8893 - v8955)
  t337 = (v8913 - v8955)
  t338 = (v8929 - v8955)
  t339 = (v8945 + v8955)
  t340 = (v9013 - v9043)
  t341 = (v9023 - v9043)
  t342 = (v9031 + v9043)
  t343 = -(v9131)
  t344 = (v9131 + v9141)
  t345 = -(v9145)
  t346 = (v9145 + v9172)
  t347 = (v9141 + v9172)
  t348 = (v9176 - v9172)
  t349 = -(v9186)
  t350 = (v9216 + v9242)
  t351 = (v9232 - v9242)
  t352 = (v9299 - v9301)
  t353 = (v9318 | v8953)
  t354 = (v9320 | v9311)
  t355 = (v9327 * v9303)
  t356 = (v9334 + v9301)
  t357 = (v9357 | v6094)
  t358 = (v9366 | v9359)
  t359 = (v9368 | v8953)
  t360 = (v9375 | v9311)
  t361 = (v9389 * v9382)
  t362 = (v9395 + v9391)
  t363 = (v9397 * v3103)
  t364 = (v9431 - v9433)
  t365 = (v9435 + v9422)
  t366 = (v9451 + v9443)
  t367 = (v9467 - v9433)
  t368 = (v9471 - v9461)
  t369 = (v9487 + v9479)
  t370 = (v9433 + v9501)
  t371 = -(v9501)
  t372 = (v9525 + v9509)
  t373 = (v9539 ^ v9541)
  t374 = (v9543 * v9541)
  t375 = (v9554 >> 0x3c)
  t376 = (v9563 >> 0x20)
  t377 = (v9565 >> (zext<64>(extract<7:0>(v9556)) & 0x3f))
  t378 = (v9572 ^ v9550)
  t379 = (v9579 * v9541)
  t380 = (v9537 ^ v9590)
  t381 = (v9592 * v9590)
  t382 = (v9603 >> 0x3c)
  t383 = (v9612 >> 0x20)
  t384 = (v9614 >> (zext<64>(extract<7:0>(v9605)) & 0x3f))
  t385 = (v9621 ^ v9599)
  t386 = (v9628 * v9590)
  t387 = (v9635 ^ v9586)
  t388 = (v9646 ^ v9639)
  t389 = (v9655 + v9648)
  t390 = (v9671 * v5599)
  t391 = zext<?>(v9677)
  t392 = zext<?>(v9682)
  t393 = zext<?>(v9692)
  t394 = zext<?>(v9695)
  t395 = (v9712 >> 0x16)
  t396 = zext<?>(v9721)
  t397 = zext<?>(v9724)
  t398 = concat(0x0, (((~(v9741) & ~(v9745)) == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v9749)
  t400 = zext<?>(v9758)
  t401 = zext<?>(v9767)
  t402 = (v9759 << 0x16)
  t403 = (v9696 | v9775)
  t404 = (v9657 >> 0x2c)
  t405 = zext<?>(v9803)
  t406 = concat(0x0, (((~(v9821) & ~(v9825)) == 1) ? 0x1 : 0x0))
  t407 = concat(0x0, ((v9956 == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v9960)
  t409 = zext<?>(v9968)
  t410 = zext<?>(v9976)
  t411 = (v9782 & v9985)
  t412 = (v9977 << 0x2c)
  t413 = (v9987 | v9994)
  t414 = (v10008 * v10001)
  t415 = (v10014 - v9673)
  t416 = (v10010 + v10016)
  t417 = (v10024 * v10034)
  t418 = (v9669 - v9673)
  t419 = (v10040 - v10036)
  t420 = (v10070 * v10072)
  t421 = (v10074 + v10078)
  t422 = (v10080 * v10034)
  t423 = (v10074 - v10082)
  t424 = (v10094 + v10086)
  t425 = (v10062 - v10110)
  t426 = (v10114 - v10036)
  t427 = (v10048 - v10110)
  t428 = (v9673 + v8603)
  t429 = (v10156 + v10036)
  t430 = (v10164 + v10110)
  t431 = (v10180 + v10152)
  t432 = (v10242 + v5482)
  t433 = (v10250 * v10072)
  t434 = (v10232 - v10258)
  t435 = (v10270 + v10262)
  t436 = (v10272 + v5982)
  t437 = (v10280 * v6316)
  t438 = (v10262 + v6795)
  t439 = (v10292 - v10288)
  t440 = (v10308 + v10300)
  t441 = (v10258 + v10220)
  t442 = (v10318 + v10288)
  t443 = (v10334 + v10326)
  t444 = (v10398 * v10072)
  t445 = (v10086 - v10106)
  t446 = (v10078 + v10404)
  t447 = (v10432 + v10424)
  t448 = (v10424 - v10442)
  t449 = (v10454 + v10446)
  t450 = (v10476 + v10468)
  t451 = (v10400 + v10218)
  t452 = (v10490 + v10082)
  t453 = (v10498 + v10106)
  t454 = (v10514 + v10442)
  t455 = (v10538 + v7466)
  t456 = (v10554 + v10546)
  t457 = (v10766 * v10764)
  t458 = (v10772 >> 0x20)
  t459 = (v10781 >> 0x3c)
  t460 = (v10774 >> (zext<64>(extract<7:0>(v10783)) & 0x3f))
  t461 = (v10790 ^ v10768)
  t462 = (v10797 * v10764)
  t463 = (v10804 ^ v10606)
  t464 = (v10832 * v10808)
  t465 = (v10838 ^ v10606)
  t466 = (v10840 ^ v10834)
  t467 = (v10854 * v10808)
  t468 = (v10860 ^ v10856)
  t469 = (v10808 * v10762)
  t470 = (v10899 - v10895)
  t471 = extract<63:56>(v2059)
  t472 = extract<55:48>(v2059)
  t473 = extract<47:40>(v2059)
  t474 = extract<39:32>(v2059)
  t475 = extract<31:24>(v2059)
  t476 = extract<23:16>(v2059)
  t477 = extract<15:8>(v2059)
  t478 = extract<63:56>(v2050)
  t479 = extract<55:48>(v2050)
  t480 = extract<47:40>(v2050)
  t481 = extract<39:32>(v2050)
  t482 = extract<31:24>(v2050)
  t483 = extract<23:16>(v2050)
  t484 = extract<15:8>(v2050)
  t485 = extract<63:56>(v2056)
  t486 = extract<55:48>(v2056)
  t487 = extract<47:40>(v2056)
  t488 = extract<39:32>(v2056)
  t489 = extract<31:24>(v2056)
  t490 = extract<23:16>(v2056)
  t491 = extract<15:8>(v2056)
  t492 = extract<63:56>(v2048)
  t493 = extract<55:48>(v2048)
  t494 = extract<47:40>(v2048)
  t495 = extract<39:32>(v2048)
  t496 = extract<31:24>(v2048)
  t497 = extract<23:16>(v2048)
  t498 = extract<15:8>(v2048)
  t499 = extract<63:56>(v2049)
  t500 = extract<55:48>(v2049)
  t501 = extract<47:40>(v2049)
  t502 = extract<39:32>(v2049)
  t503 = extract<31:24>(v2049)
  t504 = extract<23:16>(v2049)
  t505 = extract<15:8>(v2049)
  t506 = extract<63:56>(v2055)
  t507 = extract<55:48>(v2055)
  t508 = extract<47:40>(v2055)
  t509 = extract<39:32>(v2055)
  t510 = extract<31:24>(v2055)
  t511 = extract<23:16>(v2055)
  t512 = extract<15:8>(v2055)
  t513 = extract<63:56>(v2054)
  t514 = extract<55:48>(v2054)
  t515 = extract<47:40>(v2054)
  t516 = extract<39:32>(v2054)
  t517 = extract<31:24>(v2054)
  t518 = extract<23:16>(v2054)
  t519 = extract<15:8>(v2054)
  t520 = extract<63:56>(v2051)
  t521 = extract<55:48>(v2051)
  t522 = extract<47:40>(v2051)
  t523 = extract<39:32>(v2051)
  t524 = extract<31:24>(v2051)
  t525 = extract<23:16>(v2051)
  t526 = extract<15:8>(v2051)
  t527 = extract<63:56>(v2247)
  t528 = extract<55:48>(v2247)
  t529 = extract<47:40>(v2247)
  t530 = extract<39:32>(v2247)
  t531 = extract<31:24>(v2247)
  t532 = extract<23:16>(v2247)
  t533 = extract<15:8>(v2247)
  t534 = extract<63:56>(v2058)
  t535 = extract<55:48>(v2058)
  t536 = extract<47:40>(v2058)
  t537 = extract<39:32>(v2058)
  t538 = extract<31:24>(v2058)
  t539 = extract<23:16>(v2058)
  t540 = extract<15:8>(v2058)
  t541 = extract<63:56>(v2053)
  t542 = extract<55:48>(v2053)
  t543 = extract<47:40>(v2053)
  t544 = extract<39:32>(v2053)
  t545 = extract<31:24>(v2053)
  t546 = extract<23:16>(v2053)
  t547 = extract<15:8>(v2053)
  t548 = extract<63:56>(v2057)
  t549 = extract<55:48>(v2057)
  t550 = extract<47:40>(v2057)
  t551 = extract<39:32>(v2057)
  t552 = extract<31:24>(v2057)
  t553 = extract<23:16>(v2057)
  t554 = extract<15:8>(v2057)
  t555 = extract<63:56>(v2792)
  t556 = extract<55:48>(v2792)
  t557 = extract<47:40>(v2792)
  t558 = extract<39:32>(v2792)
  t559 = extract<31:24>(v2792)
  t560 = extract<23:16>(v2792)
  t561 = extract<15:8>(v2792)
  t562 = extract<63:56>(v3042)
  t563 = extract<55:48>(v3042)
  t564 = extract<47:40>(v3042)
  t565 = extract<39:32>(v3042)
  t566 = extract<31:24>(v3042)
  t567 = extract<23:16>(v3042)
  t568 = extract<15:8>(v3042)
  t569 = extract<63:56>(v3063)
  t570 = extract<55:48>(v3063)
  t571 = extract<47:40>(v3063)
  t572 = extract<39:32>(v3063)
  t573 = extract<31:24>(v3063)
  t574 = extract<23:16>(v3063)
  t575 = extract<15:8>(v3063)
  t576 = extract<63:56>(v3084)
  t577 = extract<55:48>(v3084)
  t578 = extract<47:40>(v3084)
  t579 = extract<39:32>(v3084)
  t580 = extract<31:24>(v3084)
  t581 = extract<23:16>(v3084)
  t582 = extract<15:8>(v3084)
  t583 = (0x400 - extract<31:0>(v3105))
  t584 = extract<31:0>(v3105)
  t585 = -(v3118)
  t586 = (v3123 & 0x7fffff)
  t587 = (v3109 & 0x7fffff)
  t588 = extract<63:56>(v3121)
  t589 = extract<55:48>(v3121)
  t590 = extract<47:40>(v3121)
  t591 = extract<39:32>(v3121)
  t592 = extract<31:24>(v3121)
  t593 = extract<23:16>(v3121)
  t594 = extract<15:8>(v3121)
  t595 = (v3134 - v3142)
  t596 = (0xc00000 + extract<31:0>(v3211))
  t597 = (v3229 - extract<31:0>(v3189))
  t598 = (v3240 - extract<31:0>(v3227))
  t599 = (v3249 & 0x7fffff)
  t600 = (extract<31:0>(v3189) + extract<31:0>(v3227))
  t601 = -(v3302)
  t602 = (v3311 & 0x7fffff)
  t603 = (v3320 - v3276)
  t604 = (v3229 & 0x7fffff)
  t605 = (extract<31:0>(v3359) & extract<31:0>(v3211))
  t606 = (v3361 | extract<31:0>(v3343))
  t607 = (extract<31:0>(v3400) & extract<31:0>(v3227))
  t608 = (v3402 | extract<31:0>(v3398))
  t609 = (v3410 + extract<31:0>(v3295))
  t610 = (v3369 + 0x1)
  t611 = (v3427 - v3418)
  t612 = (v3718 - v3725)
  t613 = extract<63:56>(v3766)
  t614 = extract<55:48>(v3766)
  t615 = extract<47:40>(v3766)
  t616 = extract<39:32>(v3766)
  t617 = extract<31:24>(v3766)
  t618 = extract<23:16>(v3766)
  t619 = extract<15:8>(v3766)
  t620 = extract<63:56>(v3779)
  t621 = extract<55:48>(v3779)
  t622 = extract<47:40>(v3779)
  t623 = extract<39:32>(v3779)
  t624 = extract<31:24>(v3779)
  t625 = extract<23:16>(v3779)
  t626 = extract<15:8>(v3779)
  t627 = extract<63:56>(v3805)
  t628 = extract<55:48>(v3805)
  t629 = extract<47:40>(v3805)
  t630 = extract<39:32>(v3805)
  t631 = extract<31:24>(v3805)
  t632 = extract<23:16>(v3805)
  t633 = extract<15:8>(v3805)
  t634 = extract<63:56>(v3820)
  t635 = extract<55:48>(v3820)
  t636 = extract<47:40>(v3820)
  t637 = extract<39:32>(v3820)
  t638 = extract<31:24>(v3820)
  t639 = extract<23:16>(v3820)
  t640 = extract<15:8>(v3820)
  t641 = extract<63:56>(v3833)
  t642 = extract<55:48>(v3833)
  t643 = extract<47:40>(v3833)
  t644 = extract<39:32>(v3833)
  t645 = extract<31:24>(v3833)
  t646 = extract<23:16>(v3833)
  t647 = extract<15:8>(v3833)
  t648 = (extract<31:0>(v3863) & extract<31:0>(v3667))
  t649 = extract<63:56>(v3877)
  t650 = extract<55:48>(v3877)
  t651 = extract<47:40>(v3877)
  t652 = extract<39:32>(v3877)
  t653 = extract<31:24>(v3877)
  t654 = extract<23:16>(v3877)
  t655 = extract<15:8>(v3877)
  t656 = extract<63:56>(v5482)
  t657 = extract<55:48>(v5482)
  t658 = extract<47:40>(v5482)
  t659 = extract<39:32>(v5482)
  t660 = extract<31:24>(v5482)
  t661 = extract<23:16>(v5482)
  t662 = extract<15:8>(v5482)
  t663 = (v5577 - v5584)
  t664 = (extract<31:0>(v5596) & extract<31:0>(v5524))
  t665 = extract<63:56>(v5599)
  t666 = extract<55:48>(v5599)
  t667 = extract<47:40>(v5599)
  t668 = extract<39:32>(v5599)
  t669 = extract<31:24>(v5598)
  t670 = extract<23:16>(v5598)
  t671 = extract<15:8>(v5598)
  t672 = extract<31:0>(v5648)
  t673 = (v5650 & 0x3fffff)
  t674 = (extract<31:0>(v5232) + 0x67347000)
  t675 = (v5661 & 0x3fffff)
  t676 = extract<31:0>(v5682)
  t677 = (v5689 & 0x3fffff)
  t678 = (v5653 - v5670)
  t679 = (0xe87899c + extract<31:0>(v5726))
  t680 = (extract<31:0>(v5682) + v5728)
  t681 = (0x2343a + extract<31:0>(v5764))
  t682 = (v5737 & 0x3fffff)
  t683 = (v5692 - v5787)
  t684 = (v5728 & 0x3fffff)
  t685 = (extract<31:0>(v5826) & extract<31:0>(v5726))
  t686 = (v5828 | extract<31:0>(v5810))
  t687 = (v5836 + v5778)
  t688 = extract<63:56>(v5982)
  t689 = extract<55:48>(v5982)
  t690 = extract<47:40>(v5982)
  t691 = extract<39:32>(v5982)
  t692 = extract<31:24>(v5982)
  t693 = extract<23:16>(v5982)
  t694 = extract<15:8>(v5982)
  t695 = extract<63:56>(v5882)
  t696 = extract<55:48>(v5882)
  t697 = extract<47:40>(v5882)
  t698 = extract<39:32>(v5882)
  t699 = extract<31:24>(v5882)
  t700 = extract<23:16>(v5882)
  t701 = extract<15:8>(v5882)
  t702 = (v6272 - v6279)
  t703 = (extract<31:0>(v6313) & extract<31:0>(v6219))
  t704 = extract<63:56>(v6316)
  t705 = extract<55:48>(v6316)
  t706 = extract<47:40>(v6316)
  t707 = extract<39:32>(v6316)
  t708 = extract<31:24>(v6315)
  t709 = extract<23:16>(v6315)
  t710 = extract<15:8>(v6315)
  t711 = (v7267 - v7274)
  t712 = extract<63:56>(v7466)
  t713 = extract<55:48>(v7466)
  t714 = extract<47:40>(v7466)
  t715 = extract<39:32>(v7466)
  t716 = extract<31:24>(v7466)
  t717 = extract<23:16>(v7466)
  t718 = extract<15:8>(v7466)
  t719 = (extract<31:0>(v7529) & extract<31:0>(v7520))
  t720 = (v7557 - v7550)
  t721 = ((extract<31:0>(v7573) + extract<31:0>(v7566)) + zext<?>(v7582))
  t722 = (v7557 - v7597)
  t723 = (v7588 - (v7536 + zext<?>(v7606)))
  t724 = extract<63:56>(v7745)
  t725 = extract<55:48>(v7745)
  t726 = extract<47:40>(v7745)
  t727 = extract<39:32>(v7745)
  t728 = extract<31:24>(v7745)
  t729 = extract<23:16>(v7745)
  t730 = extract<15:8>(v7745)
  t731 = extract<63:56>(v8109)
  t732 = extract<55:48>(v8109)
  t733 = extract<47:40>(v8109)
  t734 = extract<39:32>(v8109)
  t735 = extract<31:24>(v8109)
  t736 = extract<23:16>(v8109)
  t737 = extract<15:8>(v8109)
  t738 = extract<63:56>(v8128)
  t739 = extract<55:48>(v8128)
  t740 = extract<47:40>(v8128)
  t741 = extract<39:32>(v8128)
  t742 = extract<31:24>(v8128)
  t743 = extract<23:16>(v8128)
  t744 = extract<15:8>(v8128)
  t745 = extract<63:56>(v8176)
  t746 = extract<55:48>(v8176)
  t747 = extract<47:40>(v8176)
  t748 = extract<39:32>(v8176)
  t749 = extract<31:24>(v8176)
  t750 = extract<23:16>(v8176)
  t751 = extract<15:8>(v8176)
  t752 = extract<63:56>(v8708)
  t753 = extract<55:48>(v8708)
  t754 = extract<47:40>(v8708)
  t755 = extract<39:32>(v8708)
  t756 = extract<31:24>(v8708)
  t757 = extract<23:16>(v8708)
  t758 = extract<15:8>(v8708)
  t759 = extract<63:56>(v9338)
  t760 = extract<55:48>(v9338)
  t761 = extract<47:40>(v9338)
  t762 = extract<39:32>(v9338)
  t763 = extract<31:24>(v9338)
  t764 = extract<23:16>(v9338)
  t765 = extract<15:8>(v9338)
  t766 = extract<63:56>(v9405)
  t767 = extract<55:48>(v9405)
  t768 = extract<47:40>(v9405)
  t769 = extract<39:32>(v9405)
  t770 = extract<31:24>(v9405)
  t771 = extract<23:16>(v9405)
  t772 = extract<15:8>(v9405)
  t773 = extract<31:0>(v9657)
  t774 = (v9677 & 0x3fffff)
  t775 = extract<31:0>((v9429 + v9657))
  t776 = (v9692 & 0x3fffff)
  t777 = extract<31:0>(v9714)
  t778 = (v9721 & 0x3fffff)
  t779 = (v9682 - v9695)
  t780 = (0x1fffc00 + extract<31:0>(v9747))
  t781 = (extract<31:0>(v9714) + v9749)
  t782 = (0x3fffff & v9758)
  t783 = (extract<31:0>(v9796) + 0x7)
  t784 = (v9724 - v9767)
  t785 = extract<63:56>(v9829)
  t786 = extract<55:48>(v9829)
  t787 = extract<47:40>(v9829)
  t788 = extract<39:32>(v9829)
  t789 = extract<31:24>(v9829)
  t790 = extract<23:16>(v9829)
  t791 = extract<15:8>(v9829)
  t792 = extract<63:56>(v9842)
  t793 = extract<55:48>(v9842)
  t794 = extract<47:40>(v9842)
  t795 = extract<39:32>(v9842)
  t796 = extract<31:24>(v9842)
  t797 = extract<23:16>(v9842)
  t798 = extract<15:8>(v9842)
  t799 = extract<63:56>(v9855)
  t800 = extract<55:48>(v9855)
  t801 = extract<47:40>(v9855)
  t802 = extract<39:32>(v9855)
  t803 = extract<31:24>(v9855)
  t804 = extract<23:16>(v9855)
  t805 = extract<15:8>(v9855)
  t806 = extract<63:56>(v9868)
  t807 = extract<55:48>(v9868)
  t808 = extract<47:40>(v9868)
  t809 = extract<39:32>(v9868)
  t810 = extract<31:24>(v9868)
  t811 = extract<23:16>(v9868)
  t812 = extract<15:8>(v9868)
  t813 = extract<63:56>(v9097)
  t814 = extract<55:48>(v9097)
  t815 = extract<47:40>(v9097)
  t816 = extract<39:32>(v9097)
  t817 = extract<31:24>(v9097)
  t818 = extract<23:16>(v9097)
  t819 = extract<15:8>(v9097)
  t820 = extract<63:56>(v9275)
  t821 = extract<55:48>(v9275)
  t822 = extract<47:40>(v9275)
  t823 = extract<39:32>(v9275)
  t824 = extract<31:24>(v9275)
  t825 = extract<23:16>(v9275)
  t826 = extract<15:8>(v9275)
  t827 = extract<63:56>(v9903)
  t828 = extract<55:48>(v9903)
  t829 = extract<47:40>(v9903)
  t830 = extract<39:32>(v9903)
  t831 = extract<31:24>(v9903)
  t832 = extract<23:16>(v9903)
  t833 = extract<15:8>(v9903)
  t834 = extract<63:56>(v9916)
  t835 = extract<55:48>(v9916)
  t836 = extract<47:40>(v9916)
  t837 = extract<39:32>(v9916)
  t838 = extract<31:24>(v9916)
  t839 = extract<23:16>(v9916)
  t840 = extract<15:8>(v9916)
  t841 = extract<63:56>(v9529)
  t842 = extract<55:48>(v9529)
  t843 = extract<47:40>(v9529)
  t844 = extract<39:32>(v9529)
  t845 = extract<31:24>(v9529)
  t846 = extract<23:16>(v9529)
  t847 = extract<15:8>(v9529)
  t848 = (v9749 & 0x3fffff)
  t849 = (extract<31:0>(v9958) & extract<31:0>(v9747))
  t850 = (v9960 | extract<31:0>(v9929))
  t851 = (v9968 + v9803)
  t852 = extract<63:56>(v10188)
  t853 = extract<55:48>(v10188)
  t854 = extract<47:40>(v10188)
  t855 = extract<39:32>(v10188)
  t856 = extract<31:24>(v10188)
  t857 = extract<23:16>(v10188)
  t858 = extract<15:8>(v10188)
  t859 = extract<63:56>(v10348)
  t860 = extract<55:48>(v10348)
  t861 = extract<47:40>(v10348)
  t862 = extract<39:32>(v10348)
  t863 = extract<31:24>(v10348)
  t864 = extract<23:16>(v10348)
  t865 = extract<15:8>(v10348)
  t866 = extract<63:56>(v10612)
  t867 = extract<55:48>(v10612)
  t868 = extract<47:40>(v10612)
  t869 = extract<39:32>(v10612)
  t870 = extract<31:24>(v10612)
  t871 = extract<23:16>(v10612)
  t872 = extract<15:8>(v10612)
  t873 = extract<63:56>(v10616)
  t874 = extract<55:48>(v10616)
  t875 = extract<47:40>(v10616)
  t876 = extract<39:32>(v10616)
  t877 = extract<31:24>(v10616)
  t878 = extract<23:16>(v10616)
  t879 = extract<15:8>(v10616)
  t880 = extract<63:56>(v10636)
  t881 = extract<55:48>(v10636)
  t882 = extract<47:40>(v10636)
  t883 = extract<39:32>(v10636)
  t884 = extract<31:24>(v10636)
  t885 = extract<23:16>(v10636)
  t886 = extract<15:8>(v10636)
  t887 = extract<63:56>(v10626)
  t888 = extract<55:48>(v10626)
  t889 = extract<47:40>(v10626)
  t890 = extract<39:32>(v10626)
  t891 = extract<31:24>(v10626)
  t892 = extract<23:16>(v10626)
  t893 = extract<15:8>(v10626)
  t894 = extract<63:56>(v10632)
  t895 = extract<55:48>(v10632)
  t896 = extract<47:40>(v10632)
  t897 = extract<39:32>(v10632)
  t898 = extract<31:24>(v10632)
  t899 = extract<23:16>(v10632)
  t900 = extract<15:8>(v10632)
  t901 = extract<63:56>(v10590)
  t902 = extract<55:48>(v10590)
  t903 = extract<47:40>(v10590)
  t904 = extract<39:32>(v10590)
  t905 = extract<31:24>(v10590)
  t906 = extract<23:16>(v10590)
  t907 = extract<15:8>(v10590)
  t908 = extract<63:56>(v10624)
  t909 = extract<55:48>(v10624)
  t910 = extract<47:40>(v10624)
  t911 = extract<39:32>(v10624)
  t912 = extract<31:24>(v10624)
  t913 = extract<23:16>(v10624)
  t914 = extract<15:8>(v10624)
  t915 = extract<7:0>(v10901)
  t916 = (0x2 * extract<7:0>(v10901))
  t917 = (0x3 * extract<7:0>(v10901))
  t918 = (0x4 * extract<7:0>(v10901))
  t919 = (0x5 * extract<7:0>(v10901))
  t920 = (0x6 * extract<7:0>(v10901))
  t921 = (0x7 * extract<7:0>(v10901))
  t922 = (0x8 * extract<7:0>(v10901))
  t923 = (0x9 * extract<7:0>(v10901))
  t924 = (0xa * extract<7:0>(v10901))
  t925 = (0xb * extract<7:0>(v10901))
  t926 = (0xc * extract<7:0>(v10901))
  t927 = (0xd * extract<7:0>(v10901))
  t928 = (0xe * extract<7:0>(v10901))
  t929 = (0xf * extract<7:0>(v10901))
  t930 = (0x10 * extract<7:0>(v10901))
  t931 = (0x11 * extract<7:0>(v10901))
  t932 = (0x12 * extract<7:0>(v10901))
  t933 = (0x13 * extract<7:0>(v10901))
  t934 = (0x14 * extract<7:0>(v10901))
  t935 = (0x15 * extract<7:0>(v10901))
  t936 = (0x16 * extract<7:0>(v10901))
  t937 = (0x17 * extract<7:0>(v10901))
  t938 = (0x18 * extract<7:0>(v10901))
  t939 = (0x19 * extract<7:0>(v10901))
  t940 = (0x1a * extract<7:0>(v10901))
  t941 = (0x1b * extract<7:0>(v10901))
  t942 = (0x1c * extract<7:0>(v10901))
  t943 = (0x1d * extract<7:0>(v10901))
  t944 = (0x1e * extract<7:0>(v10901))
  t945 = (0x1f * extract<7:0>(v10901))
  t946 = (0x20 * extract<7:0>(v10901))
  t947 = (0x21 * extract<7:0>(v10901))
  t948 = (0x22 * extract<7:0>(v10901))
  t949 = (0x23 * extract<7:0>(v10901))
  t950 = (0x24 * extract<7:0>(v10901))
  t951 = (0x25 * extract<7:0>(v10901))
  t952 = (0x26 * extract<7:0>(v10901))
  t953 = (0x27 * extract<7:0>(v10901))
  t954 = (0x28 * extract<7:0>(v10901))
  t955 = (0x29 * extract<7:0>(v10901))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181747a0c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181279370: mov rbp, rsp
    rbp = v2770;

    // 0x18127937a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x181279382: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x18127939e: sub rcx, rdi
    rcx = t1;

    // 0x1812793a1: sub rcx, rsi
    rcx = t2;

    // 0x1812793ae: add rdx, rcx
    rdx = t3;

    // 0x1812793c5: mov r9, r8
    r9 = v2850;

    // 0x1812793fe: mov r8, rdi
    r8 = v2792;

    // 0x181279405: add rsi, rdi
    rsi = t4;

    // 0x181279408: add rsi, rcx
    rsi = v2933;

    // 0x181279415: mov rdi, rax
    rdi = v2794;

    // 0x181279444: sub rcx, r8
    rcx = t5;

    // 0x181279447: sub rcx, rax
    rcx = t6;

    // 0x181279454: add r8, rcx
    r8 = t7;

    // 0x181279457: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181279460: add rcx, rdx
    rcx = t8;

    // 0x181279467: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18127946f: add rcx, rdx
    rcx = t9;

    // 0x181279479: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181279481: add rcx, rdx
    rcx = t10;

    // 0x181279493: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x18127949e: sub r9d, edx
    r9 = t11;

    // 0x1812794a1: mov r14d, edx
    r14 = t12;

    // 0x1812794a4: mov r11, rdx
    r11 = v3105;

    // 0x1812794a7: neg r14d
    r14 = t13;

    // 0x1812794af: and r14d, edx
    r14 = t14;

    // 0x1812794b2: and r9d, edx
    r9 = t15;

    // 0x1812794ba: mov r10, rcx
    r10 = v3103;

    // 0x1812794bd: mov r15, rcx
    r15 = v3103;

    // 0x1812794cb: mov rcx, r11
    rcx = v3121;

    // 0x1812794ce: mov r13, r11
    r13 = v3121;

    // 0x1812794d5: shr rcx, 0x17
    rcx = t16;

    // 0x1812794df: seta r11b
    r11 = t17;

    // 0x1812794e8: setne bl
    rbx = t18;

    // 0x1812794eb: add r10d, r11d
    r10 = t19;

    // 0x1812794ee: mov r14d, r10d
    r14 = t19;

    // 0x1812794f1: sub r14d, ecx
    r14 = t20;

    // 0x1812794f4: sub r14d, ebx
    r14 = t21;

    // 0x1812794f7: mov rdx, r12
    rdx = v2673;

    // 0x1812794fa: mov r12d, r14d
    r12 = t21;

    // 0x1812794fd: shl r14, 0x17
    r14 = t22;

    // 0x181279501: or r9, r14
    r9 = t23;

    // 0x181279504: and r12d, edi
    r12 = t24;

    // 0x181279507: mov r14, r15
    r14 = v3154;

    // 0x18127950e: mov r15, r13
    r15 = v3176;

    // 0x181279511: shr r15, 0x2e
    r15 = t25;

    // 0x181279515: add ecx, ebx
    rcx = t26;

    // 0x181279517: neg ecx
    rcx = t27;

    // 0x181279519: and ecx, edi
    rcx = t28;

    // 0x181279521: seta r13b
    r13 = t29;

    // 0x18127952f: sete r12b
    r12 = t30;

    // 0x181279533: and r12d, r11d
    r12 = t31;

    // 0x181279536: or r12d, r13d
    r12 = t32;

    // 0x181279541: setne r10b
    r10 = t33;

    // 0x181279545: sete r11b
    r11 = t34;

    // 0x181279549: and r11d, ebx
    r11 = t35;

    // 0x18127954c: or r11d, r10d
    r11 = t36;

    // 0x18127954f: add r11d, r15d
    r11 = t37;

    // 0x181279552: add r12d, r14d
    r12 = t38;

    // 0x181279555: sub r12d, r11d
    r12 = t39;

    // 0x181279558: shl r12, 0x2e
    r12 = t40;

    // 0x181279566: and r9, rcx
    r9 = t41;

    // 0x181279569: or r9, r12
    r9 = t42;

    // 0x181279576: mov rbx, r9
    rbx = v3461;

    // 0x181279579: xor rbx, r11
    rbx = t43;

    // 0x18127957c: imul rbx, r11
    rbx = t44;

    // 0x181279580: mov rcx, rbx
    rcx = v3479;

    // 0x181279583: shr rcx, 0x3c
    rcx = t45;

    // 0x181279587: mov r10, rbx
    r10 = v3479;

    // 0x18127958a: shr r10, 0x20
    r10 = t46;

    // 0x18127958e: shr r10, cl
    r10 = t47;

    // 0x181279591: xor r10, rbx
    r10 = t48;

    // 0x181279594: imul r10, r11
    r10 = t49;

    // 0x1812795a2: mov rbx, r9
    rbx = v3461;

    // 0x1812795a5: xor rbx, r11
    rbx = t50;

    // 0x1812795a8: imul rbx, r11
    rbx = t51;

    // 0x1812795ac: mov rcx, rbx
    rcx = v3530;

    // 0x1812795af: shr rcx, 0x3c
    rcx = t52;

    // 0x1812795b3: mov r14, rbx
    r14 = v3530;

    // 0x1812795b6: shr r14, 0x20
    r14 = t53;

    // 0x1812795ba: shr r14, cl
    r14 = t54;

    // 0x1812795bd: xor r14, rbx
    r14 = t55;

    // 0x1812795c0: imul r14, r11
    r14 = t56;

    // 0x1812795c4: xor r14, r10
    r14 = t57;

    // 0x1812795d1: xor r11, r14
    r11 = t58;

    // 0x1812795de: mov r14, r9
    r14 = v3461;

    // 0x1812795e1: xor r14, rbx
    r14 = t59;

    // 0x1812795e4: imul r14, rbx
    r14 = t60;

    // 0x1812795e8: mov rcx, r14
    rcx = v3597;

    // 0x1812795eb: shr rcx, 0x3c
    rcx = t61;

    // 0x1812795ef: mov r15, r14
    r15 = v3597;

    // 0x1812795f2: shr r15, 0x20
    r15 = t62;

    // 0x1812795f6: shr r15, cl
    r15 = t63;

    // 0x1812795f9: xor r15, r14
    r15 = t64;

    // 0x1812795fc: imul r15, rbx
    r15 = t65;

    // 0x181279600: xor r15, r10
    r15 = t66;

    // 0x18127960d: xor rcx, r15
    rcx = t67;

    // 0x181279612: or rcx, r11
    rcx = t68;

    // 0x181279615: sete bl
    rbx = t69;

    // 0x181279622: xor r9, r11
    r9 = t70;

    // 0x181279625: imul r9, r11
    r9 = t71;

    // 0x181279629: mov rcx, r9
    rcx = v3678;

    // 0x18127962c: shr rcx, 0x3c
    rcx = t72;

    // 0x181279630: mov r14, r9
    r14 = v3678;

    // 0x181279633: shr r14, 0x20
    r14 = t73;

    // 0x181279637: shr r14, cl
    r14 = t74;

    // 0x18127963a: xor r14, r9
    r14 = t75;

    // 0x18127963d: imul r14, r11
    r14 = t76;

    // 0x181279641: xor r14, r10
    r14 = t77;

    // 0x18127965a: mov r9, qword ptr [rdx]
    r9 = v2710;

    // 0x181279664: mov rdi, qword ptr [rdx + 8]
    rdi = v2059;

    // 0x18127966c: mov rdi, qword ptr [rdx + 0x38]
    rdi = v2050;

    // 0x181279674: mov r9, qword ptr [rdx + 0x50]
    r9 = v2234;

    // 0x18127967f: mov rdi, qword ptr [rdx + 0xb8]
    rdi = v2054;

    // 0x18127968d: mov r10, qword ptr [rdx + 0xc0]
    r10 = v2398;

    // 0x181279694: mov rdi, qword ptr [rdx + 0xc8]
    rdi = v2051;

    // 0x1812796a2: mov rdi, qword ptr [rdx + 0x120]
    rdi = v2058;

    // 0x1812796b0: mov r9, qword ptr [rdx + 0x170]
    r9 = v2411;

    // 0x1812796cc: sete cl
    rcx = t78;

    // 0x1812796cf: and ecx, ebx
    rcx = t79;

    // 0x1812796d1: imul rcx, r8
    rcx = t80;

    // 0x1812796d5: mov r13, qword ptr [rbp - 0x40]
    r13 = v2792;

    // 0x1812796d9: mov rsi, r13
    rsi = v3877;

    // 0x1812796e3: sub rsi, rdx
    rsi = t81;

    // 0x1812796e6: add rsi, rax
    rsi = t82;

    // 0x1812796f3: add r8, rsi
    r8 = t83;

    // 0x1812796f6: add r8, rcx
    r8 = t84;

    // 0x181279703: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x18127970a: mov rsi, r10
    rsi = v3818;

    // 0x181279714: mov r9, r10
    r9 = v3818;

    // 0x181279763: mov r14, rdi
    r14 = v3861;

    // 0x181279766: xor r14, rbx
    r14 = v4025;

    // 0x18127976d: mov rcx, r14
    rcx = v4036;

    // 0x181279774: mov rax, r14
    rax = v4036;

    // 0x18127978b: mov r12, rdi
    r12 = v3861;

    // 0x18127978e: xor r12, r15
    r12 = v4072;

    // 0x181279795: mov rcx, r12
    rcx = v4083;

    // 0x18127979c: mov r14, r12
    r14 = v4083;

    // 0x1812797be: mov r15, rdi
    r15 = v3861;

    // 0x1812797c1: xor r15, rbx
    r15 = v4134;

    // 0x1812797c8: mov rcx, r15
    rcx = v4145;

    // 0x1812797cf: mov r12, r15
    r12 = v4145;

    // 0x181279801: mov rdx, qword ptr [rbp - 8]
    rdx = v2850;

    // 0x18127980f: or r14, rcx
    r14 = v4176;

    // 0x18127981f: mov r15, rdi
    r15 = v3861;

    // 0x181279822: xor r15, r14
    r15 = v4247;

    // 0x181279829: mov rcx, r15
    rcx = v4258;

    // 0x181279830: mov r12, r15
    r12 = v4258;

    // 0x181279837: shr r12, cl
    r12 = v4273;

    // 0x181279851: mov rax, qword ptr [rbp - 0xe0]
    rax = v3103;

    // 0x181279875: mov r10, qword ptr [rbp - 0x10]
    r10 = v3943;

    // 0x181279889: imul r11, rax
    r11 = v4017;

    // 0x181279890: mov r13, qword ptr [rbp - 0x18]
    r13 = v2882;

    // 0x181279894: imul rcx, r13
    rcx = v4387;

    // 0x1812798b9: mov r11, rsi
    r11 = v4317;

    // 0x1812798d1: mov r8, rdi
    r8 = v3861;

    // 0x1812798e1: add r10, rdi
    r10 = v4463;

    // 0x1812798e7: mov rcx, rdi
    rcx = v3861;

    // 0x1812798ea: mov rdx, rdi
    rdx = v3861;

    // 0x18127990f: mov rdi, rax
    rdi = v4450;

    // 0x181279916: mov r11, rax
    r11 = v4450;

    // 0x181279926: mov rbx, rdx
    rbx = v4482;

    // 0x181279929: sub rbx, rax
    rbx = v4578;

    // 0x18127992c: mov r8, rax
    r8 = v4450;

    // 0x181279936: mov r10, rbx
    r10 = v4580;

    // 0x181279969: mov rbx, rdx
    rbx = v4482;

    // 0x181279972: sub r8, rdx
    r8 = v4588;

    // 0x18127997c: mov rdx, r8
    rdx = v4716;

    // 0x1812799ae: or rax, r10
    rax = v4603;

    // 0x1812799ce: mov r12, rax
    r12 = v4825;

    // 0x1812799d1: xor r12, r15
    r12 = v4861;

    // 0x1812799d8: mov rcx, r12
    rcx = v4872;

    // 0x1812799df: mov r14, r12
    r14 = v4872;

    // 0x181279a03: mov r12, rax
    r12 = v4825;

    // 0x181279a06: xor r12, r15
    r12 = v4928;

    // 0x181279a0d: mov rcx, r12
    rcx = v4939;

    // 0x181279a14: mov r11, r12
    r11 = v4939;

    // 0x181279a32: mov r8, rax
    r8 = v4825;

    // 0x181279a35: xor r8, r12
    r8 = v4986;

    // 0x181279a3c: mov rcx, r8
    rcx = v4997;

    // 0x181279a43: mov r15, r8
    r15 = v4997;

    // 0x181279a6e: xor rax, r8
    rax = v5053;

    // 0x181279a75: mov rcx, rax
    rcx = v5062;

    // 0x181279a7c: mov r14, rax
    r14 = v5062;

    // 0x181279ac1: mov rax, r8
    rax = v5166;

    // 0x181279ac8: imul rax, rsi
    rax = v4525;

    // 0x181279ad9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x181279ae4: imul rax, r13
    rax = v5181;

    // 0x181279aff: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3805;

    // 0x181279b06: mov r10, r12
    r10 = v5232;

    // 0x181279b09: xor r10, rax
    r10 = t85;

    // 0x181279b0c: imul r10, rax
    r10 = t86;

    // 0x181279b10: mov rcx, r10
    rcx = v5243;

    // 0x181279b13: shr rcx, 0x3c
    rcx = t87;

    // 0x181279b17: mov rdi, r10
    rdi = v5243;

    // 0x181279b1a: shr rdi, 0x20
    rdi = t88;

    // 0x181279b1e: shr rdi, cl
    rdi = t89;

    // 0x181279b2e: xor rdi, r10
    rdi = t90;

    // 0x181279b31: imul rdi, rax
    rdi = t91;

    // 0x181279b3f: mov r10, r12
    r10 = v5232;

    // 0x181279b42: xor r10, r9
    r10 = t92;

    // 0x181279b45: imul r10, r9
    r10 = t93;

    // 0x181279b49: mov rcx, r10
    rcx = v5304;

    // 0x181279b4c: shr rcx, 0x3c
    rcx = t94;

    // 0x181279b50: mov r14, r10
    r14 = v5304;

    // 0x181279b53: shr r14, 0x20
    r14 = t95;

    // 0x181279b57: shr r14, cl
    r14 = t96;

    // 0x181279b64: mov r11, r12
    r11 = v5232;

    // 0x181279b67: xor r11, rax
    r11 = t97;

    // 0x181279b6a: imul r11, rax
    r11 = t98;

    // 0x181279b6e: mov rcx, r11
    rcx = v5344;

    // 0x181279b71: shr rcx, 0x3c
    rcx = t99;

    // 0x181279b75: mov rbx, r11
    rbx = v5344;

    // 0x181279b78: shr rbx, 0x20
    rbx = t100;

    // 0x181279b7c: shr rbx, cl
    rbx = t101;

    // 0x181279b7f: xor r14, r10
    r14 = t102;

    // 0x181279b82: imul r14, r9
    r14 = t103;

    // 0x181279b86: xor rbx, r11
    rbx = t104;

    // 0x181279b89: imul rbx, rax
    rbx = t105;

    // 0x181279b8d: xor rbx, rdi
    rbx = t106;

    // 0x181279b9a: xor r9, rbx
    r9 = t107;

    // 0x181279ba7: mov rax, r12
    rax = v5232;

    // 0x181279baa: xor rax, r11
    rax = t108;

    // 0x181279bad: imul rax, r11
    rax = t109;

    // 0x181279bb1: mov rcx, rax
    rcx = v5422;

    // 0x181279bb4: shr rcx, 0x3c
    rcx = t110;

    // 0x181279bb8: mov r10, rax
    r10 = v5422;

    // 0x181279bbb: shr r10, 0x20
    r10 = t111;

    // 0x181279bbf: shr r10, cl
    r10 = t112;

    // 0x181279bc2: xor r10, rax
    r10 = t113;

    // 0x181279bc5: imul r10, r11
    r10 = t114;

    // 0x181279bc9: xor r10, rdi
    r10 = t115;

    // 0x181279bd6: xor rax, r10
    rax = t116;

    // 0x181279bde: xor r14, rdi
    r14 = t117;

    // 0x181279bf2: add r11, r14
    r11 = t118;

    // 0x181279bf7: or rax, r9
    rax = t119;

    // 0x181279bfa: sete bl
    rbx = t120;

    // 0x181279c07: mov r9, r12
    r9 = v5232;

    // 0x181279c0a: xor r9, rax
    r9 = t121;

    // 0x181279c0d: imul r9, rax
    r9 = t122;

    // 0x181279c11: mov rcx, r9
    rcx = v5537;

    // 0x181279c14: shr rcx, 0x3c
    rcx = t123;

    // 0x181279c18: mov r10, r9
    r10 = v5537;

    // 0x181279c1b: shr r10, 0x20
    r10 = t124;

    // 0x181279c1f: shr r10, cl
    r10 = t125;

    // 0x181279c22: xor r10, r9
    r10 = t126;

    // 0x181279c25: imul r10, rax
    r10 = t127;

    // 0x181279c29: xor r10, rdi
    r10 = t128;

    // 0x181279c3e: sete al
    rax = t129;

    // 0x181279c41: and eax, ebx
    rax = t130;

    // 0x181279c43: mov rdi, rax
    rdi = v5599;

    // 0x181279c67: imul r11, rdi
    r11 = t131;

    // 0x181279c79: mov rdi, r12
    rdi = v5232;

    // 0x181279c7c: mov eax, edi
    rax = t132;

    // 0x181279c7e: and eax, r9d
    rax = t133;

    // 0x181279c81: add r12d, ecx
    r12 = t134;

    // 0x181279c84: and r12d, r9d
    r12 = t135;

    // 0x181279c87: mov r10, rdi
    r10 = v5648;

    // 0x181279c8a: mov r15, rdi
    r15 = v5648;

    // 0x181279c8d: shr r10, 0x16
    r10 = t136;

    // 0x181279c91: mov ebx, r10d
    rbx = t137;

    // 0x181279c94: and ebx, r9d
    rbx = t138;

    // 0x181279c9d: mov r9, rcx
    r9 = v5642;

    // 0x181279ca9: seta dil
    rdi = t139;

    // 0x181279cad: add r9d, edi
    r9 = t140;

    // 0x181279cb0: add r10d, r9d
    r10 = t141;

    // 0x181279cb3: mov eax, r10d
    rax = t141;

    // 0x181279cb6: shl r10, 0x16
    r10 = t142;

    // 0x181279cba: or r12, r10
    r12 = t143;

    // 0x181279cbd: mov r10, r15
    r10 = v5680;

    // 0x181279cc0: shr r10, 0x2c
    r10 = t144;

    // 0x181279cc8: add ecx, r10d
    rcx = t145;

    // 0x181279ccb: and eax, r14d
    rax = t146;

    // 0x181279cd3: seta r10b
    r10 = t147;

    // 0x181279ce0: sete al
    rax = t148;

    // 0x181279ce3: and eax, edi
    rax = t149;

    // 0x181279ce5: or eax, r10d
    rax = t150;

    // 0x181279ce8: add eax, ecx
    rax = t151;

    // 0x181279cea: shl rax, 0x2c
    rax = t152;

    // 0x181279cf8: mov r9, r12
    r9 = v5755;

    // 0x181279cfb: and r9, rcx
    r9 = t153;

    // 0x181279cfe: or r9, rax
    r9 = t154;

    // 0x181279d0b: mov rbx, r9
    rbx = v5871;

    // 0x181279d0e: mov r15, r9
    r15 = v5871;

    // 0x181279d11: xor rbx, rdi
    rbx = t155;

    // 0x181279d14: imul rbx, rdi
    rbx = t156;

    // 0x181279d18: mov rcx, rbx
    rcx = v5891;

    // 0x181279d1b: shr rcx, 0x3c
    rcx = t157;

    // 0x181279d1f: mov r14, rbx
    r14 = v5891;

    // 0x181279d22: shr r14, 0x20
    r14 = t158;

    // 0x181279d26: shr r14, cl
    r14 = t159;

    // 0x181279d33: mov r10, r9
    r10 = v5871;

    // 0x181279d36: xor r10, rax
    r10 = t160;

    // 0x181279d39: imul r10, rax
    r10 = t161;

    // 0x181279d3d: mov rcx, r10
    rcx = v5931;

    // 0x181279d40: shr rcx, 0x3c
    rcx = t162;

    // 0x181279d44: mov r9, r10
    r9 = v5931;

    // 0x181279d47: shr r9, 0x20
    r9 = t163;

    // 0x181279d4b: shr r9, cl
    r9 = t164;

    // 0x181279d4e: xor r14, rbx
    r14 = t165;

    // 0x181279d51: imul r14, rdi
    r14 = t166;

    // 0x181279d55: xor r9, r10
    r9 = t167;

    // 0x181279d58: imul r9, rax
    r9 = t168;

    // 0x181279d5c: xor r14, r9
    r14 = t169;

    // 0x181279d66: mov rax, r14
    rax = v5982;

    // 0x181279d69: sub rax, r11
    rax = t170;

    // 0x181279d76: mov rbx, r15
    rbx = v5882;

    // 0x181279d79: xor rbx, r10
    rbx = t171;

    // 0x181279d7c: imul rbx, r10
    rbx = t172;

    // 0x181279d80: mov rcx, rbx
    rcx = v6021;

    // 0x181279d83: shr rcx, 0x3c
    rcx = t173;

    // 0x181279d87: mov r12, rbx
    r12 = v6021;

    // 0x181279d8a: shr r12, 0x20
    r12 = t174;

    // 0x181279d8e: shr r12, cl
    r12 = t175;

    // 0x181279d9b: add rdi, rax
    rdi = t176;

    // 0x181279d9e: xor r12, rbx
    r12 = t177;

    // 0x181279da1: imul r12, r10
    r12 = t178;

    // 0x181279da5: xor r12, r9
    r12 = t179;

    // 0x181279db4: xor r14, r12
    r14 = t180;

    // 0x181279db7: setne al
    rax = t181;

    // 0x181279dd2: mov r10, r15
    r10 = v5882;

    // 0x181279dd5: xor r10, rax
    r10 = t182;

    // 0x181279dd8: imul r10, rax
    r10 = t183;

    // 0x181279ddc: mov rcx, r10
    rcx = v6129;

    // 0x181279ddf: shr rcx, 0x3c
    rcx = t184;

    // 0x181279de3: mov rbx, r10
    rbx = v6129;

    // 0x181279de6: shr rbx, 0x20
    rbx = t185;

    // 0x181279dea: shr rbx, cl
    rbx = t186;

    // 0x181279ded: xor rbx, r10
    rbx = t187;

    // 0x181279df0: imul rbx, rax
    rbx = t188;

    // 0x181279df4: xor rbx, r9
    rbx = t189;

    // 0x181279e03: xor rax, rbx
    rax = t190;

    // 0x181279e06: setne cl
    rcx = t191;

    // 0x181279e12: or rax, r14
    rax = t192;

    // 0x181279e15: sete bl
    rbx = t193;

    // 0x181279e22: mov r10, r15
    r10 = v5882;

    // 0x181279e25: xor r10, rax
    r10 = t194;

    // 0x181279e28: imul r10, rax
    r10 = t195;

    // 0x181279e2c: mov rcx, r10
    rcx = v6232;

    // 0x181279e2f: shr rcx, 0x3c
    rcx = t196;

    // 0x181279e33: mov r14, r10
    r14 = v6232;

    // 0x181279e36: shr r14, 0x20
    r14 = t197;

    // 0x181279e3a: shr r14, cl
    r14 = t198;

    // 0x181279e3d: xor r14, r10
    r14 = t199;

    // 0x181279e40: imul r14, rax
    r14 = t200;

    // 0x181279e44: xor r14, r9
    r14 = t201;

    // 0x181279e5a: setne cl
    rcx = t202;

    // 0x181279e69: sete al
    rax = t203;

    // 0x181279e6c: and eax, ebx
    rax = t204;

    // 0x181279e72: imul rdi, rax
    rdi = t205;

    // 0x181279e80: mov rbx, rdx
    rbx = v6296;

    // 0x181279e83: xor rdx, rax
    rdx = v6338;

    // 0x181279e8a: mov rcx, rdx
    rcx = v6349;

    // 0x181279e91: mov r9, rdx
    r9 = v6349;

    // 0x181279e9b: add rdi, r11
    rdi = t206;

    // 0x181279eaf: mov r10, rbx
    r10 = v6340;

    // 0x181279eb2: mov r11, rbx
    r11 = v6340;

    // 0x181279eb5: xor r10, rdx
    r10 = v6397;

    // 0x181279ebc: mov rcx, r10
    rcx = v6410;

    // 0x181279ec3: mov rax, r10
    rax = v6410;

    // 0x181279eca: shr rax, cl
    rax = v6425;

    // 0x181279ed4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2882;

    // 0x181279eef: or rcx, rsi
    rcx = v6477;

    // 0x181279f00: sub r15, rdi
    r15 = t207;

    // 0x181279f03: imul r15, rcx
    r15 = v6510;

    // 0x181279f26: mov r9, r11
    r9 = v6401;

    // 0x181279f29: xor r9, r8
    r9 = v6548;

    // 0x181279f30: mov rcx, r9
    rcx = v6559;

    // 0x181279f37: mov r10, r9
    r10 = v6559;

    // 0x181279f6b: mov r10, r11
    r10 = v6401;

    // 0x181279f6e: mov rsi, r11
    rsi = v6401;

    // 0x181279f78: xor r10, r9
    r10 = v6632;

    // 0x181279f7f: mov rcx, r10
    rcx = v6656;

    // 0x181279f86: mov r11, r10
    r11 = v6656;

    // 0x181279fb4: mov rbx, rcx
    rbx = v6724;

    // 0x181279fc5: mov r9, rsi
    r9 = v6636;

    // 0x181279fc8: xor r9, r8
    r9 = v6744;

    // 0x181279fcf: mov rcx, r9
    rcx = v6755;

    // 0x181279fd6: mov r10, r9
    r10 = v6755;

    // 0x181279ff1: mov rax, r10
    rax = v6795;

    // 0x181279ff4: sub rax, rdi
    rax = t208;

    // 0x181279ff7: sub rax, r15
    rax = t209;

    // 0x18127a004: add r11, rax
    r11 = t210;

    // 0x18127a011: mov r9, qword ptr [rbp - 0x88]
    r9 = v4482;

    // 0x18127a018: xor r9, rax
    r9 = v6841;

    // 0x18127a01f: mov rcx, r9
    rcx = v6852;

    // 0x18127a026: mov r10, r9
    r10 = v6852;

    // 0x18127a02d: shr r10, cl
    r10 = v6867;

    // 0x18127a030: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4345;

    // 0x18127a049: sub r10, rdi
    r10 = t211;

    // 0x18127a04c: sub r10, r15
    r10 = t212;

    // 0x18127a04f: sub r10, r11
    r10 = v6931;

    // 0x18127a05c: add rsi, r10
    rsi = t213;

    // 0x18127a05f: imul rsi, rcx
    rsi = v6949;

    // 0x18127a063: lea r13, [r15 + r11]
    r13 = v6518;

    // 0x18127a067: lea rcx, [rdi + r13]
    rcx = t214;

    // 0x18127a06b: add rcx, rsi
    rcx = t215;

    // 0x18127a078: sub r8, rcx
    r8 = t216;

    // 0x18127a085: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3833;

    // 0x18127a08c: mov r14, rdx
    r14 = v6985;

    // 0x18127a08f: xor r14, r9
    r14 = t217;

    // 0x18127a092: imul r14, r9
    r14 = t218;

    // 0x18127a096: mov rcx, r14
    rcx = v6996;

    // 0x18127a099: shr rcx, 0x3c
    rcx = t219;

    // 0x18127a09d: mov rbx, r14
    rbx = v6996;

    // 0x18127a0a0: shr rbx, 0x20
    rbx = t220;

    // 0x18127a0a4: shr rbx, cl
    rbx = t221;

    // 0x18127a0b1: mov rax, rdx
    rax = v6985;

    // 0x18127a0b4: xor rax, r10
    rax = t222;

    // 0x18127a0b7: imul rax, r10
    rax = t223;

    // 0x18127a0bb: mov rcx, rax
    rcx = v7036;

    // 0x18127a0be: shr rcx, 0x3c
    rcx = t224;

    // 0x18127a0c2: mov r12, rax
    r12 = v7036;

    // 0x18127a0c5: shr r12, 0x20
    r12 = t225;

    // 0x18127a0c9: shr r12, cl
    r12 = t226;

    // 0x18127a0cc: xor rbx, r14
    rbx = t227;

    // 0x18127a0cf: imul rbx, r9
    rbx = t228;

    // 0x18127a0d3: xor r12, rax
    r12 = t229;

    // 0x18127a0d6: imul r12, r10
    r12 = t230;

    // 0x18127a0da: xor r12, rbx
    r12 = t231;

    // 0x18127a0e7: xor r9, r12
    r9 = t232;

    // 0x18127a0f4: mov r10, rdx
    r10 = v6985;

    // 0x18127a0f7: xor r10, rax
    r10 = t233;

    // 0x18127a0fa: imul r10, rax
    r10 = t234;

    // 0x18127a0fe: mov rcx, r10
    rcx = v7114;

    // 0x18127a101: shr rcx, 0x3c
    rcx = t235;

    // 0x18127a105: mov r14, r10
    r14 = v7114;

    // 0x18127a108: shr r14, 0x20
    r14 = t236;

    // 0x18127a10c: shr r14, cl
    r14 = t237;

    // 0x18127a10f: xor r14, r10
    r14 = t238;

    // 0x18127a112: imul r14, rax
    r14 = t239;

    // 0x18127a116: xor r14, rbx
    r14 = t240;

    // 0x18127a123: xor rax, r14
    rax = t241;

    // 0x18127a126: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2794;

    // 0x18127a12a: mov r10, qword ptr [rbp - 8]
    r10 = v2850;

    // 0x18127a13c: or rax, r9
    rax = t242;

    // 0x18127a13f: sete al
    rax = t243;

    // 0x18127a142: and al, r10b
    rax = t244;

    // 0x18127a14f: mov r10, rdx
    r10 = v6985;

    // 0x18127a152: mov r12, rdx
    r12 = v6985;

    // 0x18127a155: xor r10, r9
    r10 = t245;

    // 0x18127a158: imul r10, r9
    r10 = t246;

    // 0x18127a15c: mov rcx, r10
    rcx = v7227;

    // 0x18127a15f: shr rcx, 0x3c
    rcx = t247;

    // 0x18127a163: mov r14, r10
    r14 = v7227;

    // 0x18127a166: shr r14, 0x20
    r14 = t248;

    // 0x18127a16a: shr r14, cl
    r14 = t249;

    // 0x18127a16d: xor r14, r10
    r14 = t250;

    // 0x18127a170: imul r14, r9
    r14 = t251;

    // 0x18127a174: xor r14, rbx
    r14 = t252;

    // 0x18127a189: sete cl
    rcx = t253;

    // 0x18127a191: mov rdx, rcx
    rdx = v7290;

    // 0x18127a19e: mov r9, r12
    r9 = v7218;

    // 0x18127a1a1: xor r9, rax
    r9 = t254;

    // 0x18127a1a4: imul r9, rax
    r9 = t255;

    // 0x18127a1a8: mov rcx, r9
    rcx = v7310;

    // 0x18127a1ab: shr rcx, 0x3c
    rcx = t256;

    // 0x18127a1af: mov r10, r9
    r10 = v7310;

    // 0x18127a1b2: shr r10, 0x20
    r10 = t257;

    // 0x18127a1b6: shr r10, cl
    r10 = t258;

    // 0x18127a1b9: xor r10, r9
    r10 = t259;

    // 0x18127a1bc: imul r10, rax
    r10 = t260;

    // 0x18127a1c0: xor r10, rbx
    r10 = t261;

    // 0x18127a1c3: sub r10, rdi
    r10 = t262;

    // 0x18127a1c6: sub r10, r15
    r10 = t263;

    // 0x18127a1c9: sub r10, r11
    r10 = v7365;

    // 0x18127a1cc: sub r10, rsi
    r10 = t264;

    // 0x18127a1cf: sub r10, r8
    r10 = v7381;

    // 0x18127a1dc: add rax, r10
    rax = t265;

    // 0x18127a1df: add rdi, qword ptr [rbp - 0xe8]
    rdi = t266;

    // 0x18127a1e6: add rdi, r13
    rdi = t267;

    // 0x18127a1e9: add rdi, rsi
    rdi = t268;

    // 0x18127a1ec: add rdi, r8
    rdi = v7423;

    // 0x18127a1f9: add rcx, rdi
    rcx = t269;

    // 0x18127a200: mov r10, rdx
    r10 = v7297;

    // 0x18127a207: add rcx, rax
    rcx = v7441;

    // 0x18127a211: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3121;

    // 0x18127a215: mov rdx, rsi
    rdx = v7485;

    // 0x18127a218: mov r8, qword ptr [rbp - 0x50]
    r8 = v3766;

    // 0x18127a21c: and rdx, r8
    rdx = t270;

    // 0x18127a21f: add rdx, rdx
    rdx = t271;

    // 0x18127a222: lea rax, [rsi + r8]
    rax = t272;

    // 0x18127a226: mov rcx, rax
    rcx = v7506;

    // 0x18127a229: sub rax, rdx
    rax = t273;

    // 0x18127a22c: mov rdx, r8
    rdx = v7489;

    // 0x18127a22f: shr rdx, 0x21
    rdx = t274;

    // 0x18127a233: mov r9, rsi
    r9 = v7485;

    // 0x18127a236: shr rsi, 0x21
    rsi = t275;

    // 0x18127a23a: and esi, edx
    rsi = t276;

    // 0x18127a23c: mov rdi, rsi
    rdi = v7537;

    // 0x18127a23f: mov rdx, r8
    rdx = v7489;

    // 0x18127a24c: and rdx, rbx
    rdx = t277;

    // 0x18127a24f: and rcx, rbx
    rcx = t278;

    // 0x18127a252: mov rsi, r8
    rsi = v7489;

    // 0x18127a255: shr rsi, 0x22
    rsi = t279;

    // 0x18127a259: shr r9, 0x22
    r9 = t280;

    // 0x18127a260: adc r9d, esi
    r9 = t281;

    // 0x18127a263: and rax, rbx
    rax = t282;

    // 0x18127a269: sbb r9d, edi
    r9 = t283;

    // 0x18127a26c: shl r9, 0x22
    r9 = t284;

    // 0x18127a270: or r9, rax
    r9 = t285;

    // 0x18127a273: mov rax, r9
    rax = v7628;

    // 0x18127a276: sub rax, r8
    rax = t286;

    // 0x18127a279: mov r13, qword ptr [rbp - 0x80]
    r13 = v6490;

    // 0x18127a27d: imul rax, r13
    rax = v7637;

    // 0x18127a28b: imul rcx, r9
    rcx = t287;

    // 0x18127a28f: sub rcx, r8
    rcx = t288;

    // 0x18127a292: sub rcx, rax
    rcx = t289;

    // 0x18127a29a: add rcx, rax
    rcx = v7647;

    // 0x18127a29d: add r8, rcx
    r8 = t290;

    // 0x18127a2a0: mov r15, qword ptr [rbp - 0x20]
    r15 = v6883;

    // 0x18127a2a4: mov rax, r15
    rax = v7693;

    // 0x18127a2a7: or rax, r10
    rax = v7695;

    // 0x18127a2ae: or rax, qword ptr [rbp - 0x70]
    rax = v7697;

    // 0x18127a2b6: neg rcx
    rcx = t291;

    // 0x18127a2b9: imul rcx, rax
    rcx = v7733;

    // 0x18127a2bd: add rcx, r8
    rcx = t292;

    // 0x18127a2c4: mov r14, qword ptr [rbp - 0x78]
    r14 = v6316;

    // 0x18127a2c8: mov rdx, r14
    rdx = v7764;

    // 0x18127a2cb: mov r11, qword ptr [rbp - 0x58]
    r11 = v3779;

    // 0x18127a2cf: imul rdx, r11
    rdx = t293;

    // 0x18127a2dd: imul r12, rdx
    r12 = t294;

    // 0x18127a2ec: mov rax, rsi
    rax = v7780;

    // 0x18127a2ef: or rax, rcx
    rax = v7782;

    // 0x18127a2f5: add rax, rsi
    rax = v7793;

    // 0x18127a2fe: lea rdi, [rsi + rcx]
    rdi = v7782;

    // 0x18127a320: imul rsi, rdx
    rsi = t295;

    // 0x18127a328: mov rdx, rsi
    rdx = v7861;

    // 0x18127a32b: sub rdx, r11
    rdx = t296;

    // 0x18127a32e: add rax, rdx
    rax = v7874;

    // 0x18127a331: add rax, r8
    rax = v7882;

    // 0x18127a334: imul rax, qword ptr [rbp - 0xa8]
    rax = v7890;

    // 0x18127a342: mov r8, rdi
    r8 = v7902;

    // 0x18127a345: or r8, rcx
    r8 = v7782;

    // 0x18127a348: add rcx, rdi
    rcx = v7782;

    // 0x18127a34e: add r8, rdi
    r8 = v7921;

    // 0x18127a370: or r10, r8
    r10 = v7962;

    // 0x18127a381: lea rdi, [rdx + r10]
    rdi = v7874;

    // 0x18127a385: add rcx, rdx
    rcx = v7874;

    // 0x18127a388: add r12, r11
    r12 = t297;

    // 0x18127a38b: sub rdi, rax
    rdi = t298;

    // 0x18127a38e: sub rcx, rax
    rcx = t299;

    // 0x18127a391: sub rsi, rax
    rsi = t300;

    // 0x18127a394: add r12, rax
    r12 = t301;

    // 0x18127a397: imul rdi, qword ptr [rbp - 0xb0]
    rdi = v8023;

    // 0x18127a39f: sub rcx, rdi
    rcx = t302;

    // 0x18127a3a2: sub rsi, rdi
    rsi = t303;

    // 0x18127a3a5: add r12, rdi
    r12 = t304;

    // 0x18127a3a8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6724;

    // 0x18127a3b0: sub rsi, rcx
    rsi = v8067;

    // 0x18127a3b3: add r12, rcx
    r12 = v8075;

    // 0x18127a3b6: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8089;

    // 0x18127a3bb: add r12, rsi
    r12 = t305;

    // 0x18127a3c2: or r14, qword ptr [rbp - 0x90]
    r14 = t306;

    // 0x18127a3cd: mov r11, qword ptr [rbp - 0x38]
    r11 = v3042;

    // 0x18127a3d1: imul r14, r11
    r14 = t307;

    // 0x18127a3d5: mov rax, qword ptr [rbp - 0x48]
    rax = v2984;

    // 0x18127a3d9: add r9, rax
    r9 = t308;

    // 0x18127a3dc: sub r9, r14
    r9 = t309;

    // 0x18127a3df: imul r9, r13
    r9 = v8162;

    // 0x18127a3e3: lea r13, [r14 + r9]
    r13 = t310;

    // 0x18127a3e7: sub r11, r13
    r11 = t311;

    // 0x18127a3f2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2792;

    // 0x18127a3f6: lea r8, [rax + rcx]
    r8 = t312;

    // 0x18127a3fa: sub r8, r14
    r8 = t313;

    // 0x18127a3fd: sub r8, r9
    r8 = t314;

    // 0x18127a400: sub r8, r11
    r8 = v8211;

    // 0x18127a403: imul r8, r15
    r8 = v8219;

    // 0x18127a407: mov r12, qword ptr [rbp - 0x118]
    r12 = v4450;

    // 0x18127a436: mov rsi, r12
    rsi = v8231;

    // 0x18127a449: mov rdx, r12
    rdx = v8231;

    // 0x18127a47b: mov rax, r12
    rax = v8231;

    // 0x18127a4cb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2984;

    // 0x18127a4d5: sub rcx, r14
    rcx = t315;

    // 0x18127a4d8: sub rcx, r9
    rcx = t316;

    // 0x18127a4e9: sub rcx, r11
    rcx = v8593;

    // 0x18127a4ec: mov rax, qword ptr [rbp - 0x38]
    rax = v8176;

    // 0x18127a4f0: sub rax, r11
    rax = v8619;

    // 0x18127a4f3: add r13, rdx
    r13 = t317;

    // 0x18127a4f6: mov rsi, rdx
    rsi = v8603;

    // 0x18127a4fd: add r13, r11
    r13 = v8629;

    // 0x18127a500: sub rcx, r8
    rcx = t318;

    // 0x18127a503: sub rax, r8
    rax = t319;

    // 0x18127a506: add r13, r8
    r13 = t320;

    // 0x18127a509: mov r12, qword ptr [rbp - 0x70]
    r12 = v7181;

    // 0x18127a511: sub rax, rcx
    rax = v8666;

    // 0x18127a514: add r13, rcx
    r13 = v8674;

    // 0x18127a51c: add r13, rax
    r13 = v8696;

    // 0x18127a523: mov r9, qword ptr [rbp - 0x140]
    r9 = v4716;

    // 0x18127a53b: mov r11, qword ptr [rbp - 8]
    r11 = v8128;

    // 0x18127a53f: mov r8, qword ptr [rbp - 0x168]
    r8 = v3063;

    // 0x18127a546: imul r11, r8
    r11 = t321;

    // 0x18127a54a: mov rax, qword ptr [rbp - 0x148]
    rax = v4737;

    // 0x18127a554: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4799;

    // 0x18127a565: mov r13, rdi
    r13 = v8567;

    // 0x18127a56b: add r9, rcx
    r9 = v8783;

    // 0x18127a56e: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4832;

    // 0x18127a579: or rcx, rax
    rcx = v8754;

    // 0x18127a57c: sub r9, r11
    r9 = t322;

    // 0x18127a57f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6452;

    // 0x18127a586: imul r9, r14
    r9 = v8815;

    // 0x18127a598: add rcx, rdi
    rcx = v8567;

    // 0x18127a59b: sub rcx, r11
    rcx = t323;

    // 0x18127a59e: sub rcx, r9
    rcx = t324;

    // 0x18127a5a1: add rax, rdi
    rax = v8567;

    // 0x18127a5a4: sub rax, r11
    rax = t325;

    // 0x18127a5a7: sub rax, r9
    rax = t326;

    // 0x18127a5aa: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3084;

    // 0x18127a5b1: sub rdi, r11
    rdi = t327;

    // 0x18127a5b4: sub rdi, r9
    rdi = t328;

    // 0x18127a5b7: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6401;

    // 0x18127a5be: lea rdx, [rbx + r13]
    rdx = v8781;

    // 0x18127a5c2: sub rdx, r11
    rdx = t329;

    // 0x18127a5c5: sub rdx, r9
    rdx = t330;

    // 0x18127a5c8: sub r8, r11
    r8 = t331;

    // 0x18127a5cb: sub r8, r9
    r8 = t332;

    // 0x18127a5ce: add r11, rsi
    r11 = t333;

    // 0x18127a5d1: add r11, r9
    r11 = t334;

    // 0x18127a5d4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6477;

    // 0x18127a5db: imul rcx, r10
    rcx = v8851;

    // 0x18127a5df: sub rax, rcx
    rax = t335;

    // 0x18127a5e2: sub rdi, rcx
    rdi = t336;

    // 0x18127a5e5: sub rdx, rcx
    rdx = t337;

    // 0x18127a5e8: sub r8, rcx
    r8 = t338;

    // 0x18127a5eb: add r11, rcx
    r11 = t339;

    // 0x18127a5ee: mov r15, qword ptr [rbp - 0x10]
    r15 = v6724;

    // 0x18127a5f6: sub rdi, rax
    rdi = v8967;

    // 0x18127a5f9: sub rdx, rax
    rdx = v8975;

    // 0x18127a5fc: mov rcx, r8
    rcx = v8983;

    // 0x18127a5ff: sub rcx, rax
    rcx = v9021;

    // 0x18127a602: add r11, rax
    r11 = v8991;

    // 0x18127a605: mov rax, rdi
    rax = v9005;

    // 0x18127a608: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6883;

    // 0x18127a60c: imul rax, rsi
    rax = v9039;

    // 0x18127a610: sub rdx, rax
    rdx = t340;

    // 0x18127a613: sub rcx, rax
    rcx = t341;

    // 0x18127a616: add r11, rax
    r11 = t342;

    // 0x18127a61d: sub rcx, rdx
    rcx = v9055;

    // 0x18127a620: add r11, rdx
    r11 = v9063;

    // 0x18127a623: mov r9, qword ptr [rbp - 0x30]
    r9 = v7297;

    // 0x18127a62b: add r11, rcx
    r11 = v9083;

    // 0x18127a62e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x18127a63d: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3820;

    // 0x18127a644: sub rbx, rdi
    rbx = t343;

    // 0x18127a647: imul rbx, r14
    rbx = v9133;

    // 0x18127a64b: add rdi, rbx
    rdi = t344;

    // 0x18127a64e: mov r8, qword ptr [rbp - 0x88]
    r8 = v4482;

    // 0x18127a655: mov rax, r8
    rax = v9153;

    // 0x18127a65b: sub rax, rdi
    rax = t345;

    // 0x18127a65e: imul rax, r10
    rax = v9164;

    // 0x18127a662: sub r8, rdi
    r8 = t345;

    // 0x18127a665: lea rcx, [rdi + rax]
    rcx = t346;

    // 0x18127a669: add rbx, rax
    rbx = t347;

    // 0x18127a66c: sub r8, rax
    r8 = t348;

    // 0x18127a66f: neg rbx
    rbx = t349;

    // 0x18127a672: mov rax, rbx
    rax = v9202;

    // 0x18127a679: add rcx, rax
    rcx = v9184;

    // 0x18127a67c: sub r8, rax
    r8 = v9194;

    // 0x18127a67f: sub rbx, rax
    rbx = v9202;

    // 0x18127a682: mov rax, r8
    rax = v9224;

    // 0x18127a685: imul rax, rsi
    rax = v9240;

    // 0x18127a689: add rcx, rax
    rcx = t350;

    // 0x18127a68c: sub rbx, rax
    rbx = t351;

    // 0x18127a68f: mov rax, r9
    rax = v9091;

    // 0x18127a692: or rax, r12
    rax = v8682;

    // 0x18127a699: add rbx, rcx
    rbx = v9246;

    // 0x18127a69c: mov rdi, r14
    rdi = v8823;

    // 0x18127a69f: or rdi, r12
    rdi = v9283;

    // 0x18127a6a2: or rdi, qword ptr [rbp - 0x50]
    rdi = v9285;

    // 0x18127a6a6: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x18127a6aa: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3805;

    // 0x18127a6b1: sub rax, rcx
    rax = t352;

    // 0x18127a6b4: or rdi, r15
    rdi = v9292;

    // 0x18127a6b7: mov r8, qword ptr [rbp - 8]
    r8 = v8128;

    // 0x18127a6bb: or r8, r10
    r8 = t353;

    // 0x18127a6be: or r8, rdi
    r8 = t354;

    // 0x18127a6c1: imul r8, rax
    r8 = t355;

    // 0x18127a6c5: add r8, rcx
    r8 = t356;

    // 0x18127a6cc: mov rax, qword ptr [rbp - 0x108]
    rax = v6192;

    // 0x18127a6d3: or rax, qword ptr [rbp - 0x110]
    rax = t357;

    // 0x18127a6da: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6298;

    // 0x18127a6e1: or rcx, rax
    rcx = t358;

    // 0x18127a6e4: or rcx, r10
    rcx = t359;

    // 0x18127a6e7: or rcx, rdi
    rcx = t360;

    // 0x18127a6f4: imul rax, rcx
    rax = t361;

    // 0x18127a702: add rcx, rax
    rcx = t362;

    // 0x18127a705: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t363;

    // 0x18127a71e: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3818;

    // 0x18127a725: mov rcx, r9
    rcx = v9429;

    // 0x18127a728: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3833;

    // 0x18127a72f: sub rcx, rdi
    rcx = t364;

    // 0x18127a732: add rcx, rax
    rcx = t365;

    // 0x18127a73f: add rdx, rcx
    rdx = t366;

    // 0x18127a742: imul rdx, qword ptr [rbp - 0x80]
    rdx = v9453;

    // 0x18127a755: sub rcx, rdi
    rcx = t367;

    // 0x18127a758: sub rcx, rdx
    rcx = t368;

    // 0x18127a765: add rax, rcx
    rax = t369;

    // 0x18127a76c: add rax, rdx
    rax = v9461;

    // 0x18127a76f: add rdi, rax
    rdi = t370;

    // 0x18127a772: neg rax
    rax = t371;

    // 0x18127a775: imul rax, qword ptr [rbp - 0x18]
    rax = v9517;

    // 0x18127a77a: add rax, rdi
    rax = t372;

    // 0x18127a77d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5882;

    // 0x18127a784: mov rdx, rsi
    rdx = v9537;

    // 0x18127a791: xor rdx, r8
    rdx = t373;

    // 0x18127a794: imul rdx, r8
    rdx = t374;

    // 0x18127a798: mov rcx, rdx
    rcx = v9550;

    // 0x18127a79b: shr rcx, 0x3c
    rcx = t375;

    // 0x18127a79f: mov rdi, rdx
    rdi = v9550;

    // 0x18127a7a2: shr rdi, 0x20
    rdi = t376;

    // 0x18127a7a6: shr rdi, cl
    rdi = t377;

    // 0x18127a7a9: xor rdi, rdx
    rdi = t378;

    // 0x18127a7ac: imul rdi, r8
    rdi = t379;

    // 0x18127a7ba: xor rsi, rdx
    rsi = t380;

    // 0x18127a7bd: imul rsi, rdx
    rsi = t381;

    // 0x18127a7c1: mov rcx, rsi
    rcx = v9599;

    // 0x18127a7c4: shr rcx, 0x3c
    rcx = t382;

    // 0x18127a7c8: mov r8, rsi
    r8 = v9599;

    // 0x18127a7cb: shr r8, 0x20
    r8 = t383;

    // 0x18127a7cf: shr r8, cl
    r8 = t384;

    // 0x18127a7d2: xor r8, rsi
    r8 = t385;

    // 0x18127a7d5: imul r8, rdx
    r8 = t386;

    // 0x18127a7d9: xor r8, rdi
    r8 = t387;

    // 0x18127a7e6: xor rcx, r8
    rcx = t388;

    // 0x18127a7f3: add r13, rcx
    r13 = t389;

    // 0x18127a7f6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3846;

    // 0x18127a7fd: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2984;

    // 0x18127a801: lea r12, [rdx + rcx]
    r12 = v9667;

    // 0x18127a805: mov r10, r12
    r10 = v9669;

    // 0x18127a808: imul r10, qword ptr [rbp - 0x90]
    r10 = t390;

    // 0x18127a810: mov r8d, r13d
    r8 = t391;

    // 0x18127a818: and r8d, ecx
    r8 = t392;

    // 0x18127a81b: mov rdi, r9
    rdi = v9429;

    // 0x18127a81e: lea r15d, [r9 + r13]
    r15 = t393;

    // 0x18127a822: and r15d, ecx
    r15 = t394;

    // 0x18127a825: mov rdx, r9
    rdx = v9429;

    // 0x18127a82c: mov r9, r13
    r9 = v9657;

    // 0x18127a82f: shr r9, 0x16
    r9 = t395;

    // 0x18127a833: mov r14d, r9d
    r14 = t396;

    // 0x18127a836: and r14d, ecx
    r14 = t397;

    // 0x18127a83e: seta sil
    rsi = t398;

    // 0x18127a842: add edx, esi
    rdx = t399;

    // 0x18127a844: add r9d, edx
    r9 = t400;

    // 0x18127a847: and ecx, r9d
    rcx = t401;

    // 0x18127a84a: shl r9, 0x16
    r9 = t402;

    // 0x18127a84e: or r15, r9
    r15 = t403;

    // 0x18127a855: shr r13, 0x2c
    r13 = t404;

    // 0x18127a859: add r13d, edi
    r13 = t405;

    // 0x18127a862: mov r9, qword ptr [rbp - 0x178]
    r9 = v3258;

    // 0x18127a869: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7466;

    // 0x18127a873: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7745;

    // 0x18127a87b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8109;

    // 0x18127a883: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8708;

    // 0x18127a899: mov rcx, qword ptr [rbp - 8]
    rcx = v9338;

    // 0x18127a8a4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9405;

    // 0x18127a8af: seta r8b
    r8 = t406;

    // 0x18127a8ba: mov rbx, r9
    rbx = v9827;

    // 0x18127a8c5: sete al
    rax = t407;

    // 0x18127a8c8: and eax, esi
    rax = t408;

    // 0x18127a8ca: or eax, r8d
    rax = t409;

    // 0x18127a8cd: add eax, r13d
    rax = t410;

    // 0x18127a8da: and r15, rcx
    r15 = t411;

    // 0x18127a8dd: shl rax, 0x2c
    rax = t412;

    // 0x18127a8e1: or r15, rax
    r15 = t413;

    // 0x18127a8ee: imul rax, r15
    rax = t414;

    // 0x18127a8f2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2984;

    // 0x18127a8f6: sub rdx, r10
    rdx = t415;

    // 0x18127a8f9: add rax, rdx
    rax = t416;

    // 0x18127a8fc: mov rsi, rdx
    rsi = v10016;

    // 0x18127a8ff: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6316;

    // 0x18127a903: imul rax, rcx
    rax = t417;

    // 0x18127a907: sub r12, r10
    r12 = t418;

    // 0x18127a90a: sub r12, rax
    r12 = t419;

    // 0x18127a91f: add rdx, rsi
    rdx = v10032;

    // 0x18127a92c: mov r15, qword ptr [rbp - 0x90]
    r15 = v5599;

    // 0x18127a933: imul r9, r15
    r9 = t420;

    // 0x18127a941: lea r13, [r9 + rsi]
    r13 = t421;

    // 0x18127a945: imul r13, rcx
    r13 = t422;

    // 0x18127a949: sub r9, r13
    r9 = t423;

    // 0x18127a956: add r11, r9
    r11 = t424;

    // 0x18127a959: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6490;

    // 0x18127a95d: imul r11, rdi
    r11 = v10096;

    // 0x18127a961: imul rdi, r12
    rdi = v10048;

    // 0x18127a965: sub rdx, rdi
    rdx = t425;

    // 0x18127a968: sub rdx, rax
    rdx = t426;

    // 0x18127a96b: mov r8, qword ptr [rbp - 0x10]
    r8 = v6724;

    // 0x18127a973: sub r12, rdi
    r12 = t427;

    // 0x18127a976: sub r12, rdx
    r12 = v10136;

    // 0x18127a979: imul r12, qword ptr [rbp - 0x18]
    r12 = v10144;

    // 0x18127a97e: add r10, qword ptr [rbp - 0x68]
    r10 = t428;

    // 0x18127a982: add r10, rax
    r10 = t429;

    // 0x18127a985: add r10, rdi
    r10 = t430;

    // 0x18127a988: add r10, rdx
    r10 = v10172;

    // 0x18127a98b: add r10, r12
    r10 = t431;

    // 0x18127a98e: mov r12, rbx
    r12 = v9942;

    // 0x18127a9a6: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3792;

    // 0x18127a9b0: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3753;

    // 0x18127a9b7: mov rcx, r14
    rcx = v10228;

    // 0x18127a9ca: add rdx, qword ptr [rbp - 0x158]
    rdx = t432;

    // 0x18127a9d1: imul rdx, r15
    rdx = t433;

    // 0x18127a9d5: sub rcx, rdx
    rcx = t434;

    // 0x18127a9e2: add rdi, rcx
    rdi = t435;

    // 0x18127a9e5: add rdi, qword ptr [rbp - 0x150]
    rdi = t436;

    // 0x18127a9ec: imul rdi, qword ptr [rbp - 0x78]
    rdi = t437;

    // 0x18127a9f1: add rcx, qword ptr [rbp - 0x120]
    rcx = t438;

    // 0x18127a9f8: sub rcx, rdi
    rcx = t439;

    // 0x18127aa05: add r10, rcx
    r10 = t440;

    // 0x18127aa08: add rdx, rax
    rdx = t441;

    // 0x18127aa0b: add rdx, rdi
    rdx = t442;

    // 0x18127aa18: add rax, rdx
    rax = t443;

    // 0x18127aa1f: add rax, r10
    rax = v10336;

    // 0x18127aa2a: mov rcx, r14
    rcx = v10228;

    // 0x18127aa4f: imul rax, r15
    rax = t444;

    // 0x18127aa53: sub r9, r11
    r9 = t445;

    // 0x18127aa56: add rsi, r9
    rsi = t446;

    // 0x18127aa5d: sub r9, rsi
    r9 = v10404;

    // 0x18127aa6a: add rcx, r9
    rcx = t447;

    // 0x18127aa6d: imul rcx, qword ptr [rbp - 0x20]
    rcx = v10434;

    // 0x18127aa72: sub r9, rcx
    r9 = t448;

    // 0x18127aa7f: add rdx, r9
    rdx = t449;

    // 0x18127aa87: sub r9, rdx
    r9 = v10446;

    // 0x18127aa94: add rdi, r9
    rdi = t450;

    // 0x18127aa9c: add rax, rbx
    rax = t451;

    // 0x18127aa9f: add rax, r13
    rax = t452;

    // 0x18127aaa2: add rax, r11
    rax = t453;

    // 0x18127aaa5: add rax, rsi
    rax = v10506;

    // 0x18127aaa8: add rax, rcx
    rax = t454;

    // 0x18127aaab: add rax, rdx
    rax = v10522;

    // 0x18127aaae: add rax, rdi
    rax = v10530;

    // 0x18127aab1: add rax, qword ptr [rbp - 0xb8]
    rax = t455;

    // 0x18127aac2: add rcx, rax
    rcx = t456;

    // 0x18127aacc: pop rbp
    rbp = v2057;

    // 0x1803ec2cf: mov rsp, r12
    rsp = v10196;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9842;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9855;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9868;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9097;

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
    r9 = v9275;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9903;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9916;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9529;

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
    rax = v10188;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18009c515: mov rsi, rcx
    rsi = v10604;

    // 0x18009c52c: mov r8, rdx
    r8 = v10606;

    // 0x18009c52f: imul r8, rax
    r8 = t457;

    // 0x18009c533: mov r15, r8
    r15 = v10768;

    // 0x18009c536: shr r15, 0x20
    r15 = t458;

    // 0x18009c53a: mov rcx, r8
    rcx = v10768;

    // 0x18009c53d: shr rcx, 0x3c
    rcx = t459;

    // 0x18009c541: shr r15, cl
    r15 = t460;

    // 0x18009c544: xor r15, r8
    r15 = t461;

    // 0x18009c547: imul r15, rax
    r15 = t462;

    // 0x18009c54b: xor r15, rdx
    r15 = t463;

    // 0x18009c569: imul rax, r15
    rax = t464;

    // 0x18009c577: xor rdi, rdx
    rdi = t465;

    // 0x18009c57a: xor rdi, rax
    rdi = t466;

    // 0x18009c587: imul rax, r15
    rax = t467;

    // 0x18009c595: xor rbx, rax
    rbx = t468;

    // 0x18009c5d5: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18009c5dc: shr r9, 9
    r9 = 0x0;

    // 0x18009c5e0: imul r15, r14
    r15 = t469;

    // 0x18009c5eb: sub rax, r15
    rax = t470;

    // 0x18009c5ee: mov rcx, rdi
    rcx = v10847;

    // 0x18009c5f1: mov rdx, rbx
    rdx = v10862;

    // 0x18009c5f8: pop rbx
    rbx = v10624;

    // 0x18009c5f9: pop rdi
    rdi = v10590;

    // 0x18009c5fa: pop rsi
    rsi = v10632;

    // 0x18009c5fb: pop r12
    r12 = v10626;

    // 0x18009c5fd: pop r13
    r13 = v10636;

    // 0x18009c5ff: pop r14
    r14 = v10616;

    // 0x18009c601: pop r15
    r15 = v10612;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t471;
    *(uint8_t*)0x7fff001fee4e = t472;
    *(uint8_t*)0x7fff001fee4d = t473;
    *(uint8_t*)0x7fff001fee4c = t474;
    *(uint8_t*)0x7fff001fee4b = t475;
    *(uint8_t*)0x7fff001fee4a = t476;
    *(uint8_t*)0x7fff001fee49 = t477;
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
    *(uint8_t*)0x7fff001fee7f = t478;
    *(uint8_t*)0x7fff001fee7e = t479;
    *(uint8_t*)0x7fff001fee7d = t480;
    *(uint8_t*)0x7fff001fee7c = t481;
    *(uint8_t*)0x7fff001fee7b = t482;
    *(uint8_t*)0x7fff001fee7a = t483;
    *(uint8_t*)0x7fff001fee79 = t484;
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
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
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
    *(uint8_t*)0x7fff001feebf = t492;
    *(uint8_t*)0x7fff001feebe = t493;
    *(uint8_t*)0x7fff001feebd = t494;
    *(uint8_t*)0x7fff001feebc = t495;
    *(uint8_t*)0x7fff001feebb = t496;
    *(uint8_t*)0x7fff001feeba = t497;
    *(uint8_t*)0x7fff001feeb9 = t498;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t499;
    *(uint8_t*)0x7fff001feec6 = t500;
    *(uint8_t*)0x7fff001feec5 = t501;
    *(uint8_t*)0x7fff001feec4 = t502;
    *(uint8_t*)0x7fff001feec3 = t503;
    *(uint8_t*)0x7fff001feec2 = t504;
    *(uint8_t*)0x7fff001feec1 = t505;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t506;
    *(uint8_t*)0x7fff001feee6 = t507;
    *(uint8_t*)0x7fff001feee5 = t508;
    *(uint8_t*)0x7fff001feee4 = t509;
    *(uint8_t*)0x7fff001feee3 = t510;
    *(uint8_t*)0x7fff001feee2 = t511;
    *(uint8_t*)0x7fff001feee1 = t512;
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
    *(uint8_t*)0x7fff001feeff = t513;
    *(uint8_t*)0x7fff001feefe = t514;
    *(uint8_t*)0x7fff001feefd = t515;
    *(uint8_t*)0x7fff001feefc = t516;
    *(uint8_t*)0x7fff001feefb = t517;
    *(uint8_t*)0x7fff001feefa = t518;
    *(uint8_t*)0x7fff001feef9 = t519;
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
    *(uint8_t*)0x7fff001fef0f = t520;
    *(uint8_t*)0x7fff001fef0e = t521;
    *(uint8_t*)0x7fff001fef0d = t522;
    *(uint8_t*)0x7fff001fef0c = t523;
    *(uint8_t*)0x7fff001fef0b = t524;
    *(uint8_t*)0x7fff001fef0a = t525;
    *(uint8_t*)0x7fff001fef09 = t526;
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
    *(uint8_t*)0x7fff001fef37 = t527;
    *(uint8_t*)0x7fff001fef36 = t528;
    *(uint8_t*)0x7fff001fef35 = t529;
    *(uint8_t*)0x7fff001fef34 = t530;
    *(uint8_t*)0x7fff001fef33 = t531;
    *(uint8_t*)0x7fff001fef32 = t532;
    *(uint8_t*)0x7fff001fef31 = t533;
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
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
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
    *(uint8_t*)0x7fff001fef7f = t541;
    *(uint8_t*)0x7fff001fef7e = t542;
    *(uint8_t*)0x7fff001fef7d = t543;
    *(uint8_t*)0x7fff001fef7c = t544;
    *(uint8_t*)0x7fff001fef7b = t545;
    *(uint8_t*)0x7fff001fef7a = t546;
    *(uint8_t*)0x7fff001fef79 = t547;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t548;
    *(uint8_t*)0x7fff001fefbe = t549;
    *(uint8_t*)0x7fff001fefbd = t550;
    *(uint8_t*)0x7fff001fefbc = t551;
    *(uint8_t*)0x7fff001fefbb = t552;
    *(uint8_t*)0x7fff001fefba = t553;
    *(uint8_t*)0x7fff001fefb9 = t554;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c1b36: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181747a1d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181747a2e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18127936f: push rbp
    *(uint8_t*)0x7fff001fee37 = t548;
    *(uint8_t*)0x7fff001fee36 = t549;
    *(uint8_t*)0x7fff001fee35 = t550;
    *(uint8_t*)0x7fff001fee34 = t551;
    *(uint8_t*)0x7fff001fee33 = t552;
    *(uint8_t*)0x7fff001fee32 = t553;
    *(uint8_t*)0x7fff001fee31 = t554;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812793be: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8928a6c50e23d07c;

    // 0x1812793c8: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2850;

    // 0x1812793d9: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2c992e304b64590a;

    // 0x1812793e0: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2882;

    // 0x1812793ee: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2c992e304b645909;

    // 0x181279401: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t555;
    *(uint8_t*)0x7fff001fedf6 = t556;
    *(uint8_t*)0x7fff001fedf5 = t557;
    *(uint8_t*)0x7fff001fedf4 = t558;
    *(uint8_t*)0x7fff001fedf3 = t559;
    *(uint8_t*)0x7fff001fedf2 = t560;
    *(uint8_t*)0x7fff001fedf1 = t561;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x181279418: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x68;
    *(uint8_t*)0x7fff001fee0e = 0xd8;
    *(uint8_t*)0x7fff001fee0d = 0x1;
    *(uint8_t*)0x7fff001fee0c = 0x72;
    *(uint8_t*)0x7fff001fee0b = 0x6a;
    *(uint8_t*)0x7fff001fee0a = 0x34;
    *(uint8_t*)0x7fff001fee09 = 0x45;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x18127941f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2964;

    // 0x18127945c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x9;
    *(uint8_t*)0x7fff001fedee = 0xae;
    *(uint8_t*)0x7fff001feded = 0x56;
    *(uint8_t*)0x7fff001fedec = 0xc6;
    *(uint8_t*)0x7fff001fedeb = 0xe4;
    *(uint8_t*)0x7fff001fedea = 0x48;
    *(uint8_t*)0x7fff001fede9 = 0xfd;
    *(uint64_t*)0x7fff001fede8 = v2984;

    // 0x181279463: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t562;
    *(uint8_t*)0x7fff001fedfe = t563;
    *(uint8_t*)0x7fff001fedfd = t564;
    *(uint8_t*)0x7fff001fedfc = t565;
    *(uint8_t*)0x7fff001fedfb = t566;
    *(uint8_t*)0x7fff001fedfa = t567;
    *(uint8_t*)0x7fff001fedf9 = t568;
    *(uint64_t*)0x7fff001fedf8 = v3042;

    // 0x181279472: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t569;
    *(uint8_t*)0x7fff001fecce = t570;
    *(uint8_t*)0x7fff001feccd = t571;
    *(uint8_t*)0x7fff001feccc = t572;
    *(uint8_t*)0x7fff001feccb = t573;
    *(uint8_t*)0x7fff001fecca = t574;
    *(uint8_t*)0x7fff001fecc9 = t575;
    *(uint64_t*)0x7fff001fecc8 = v3063;

    // 0x181279484: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t576;
    *(uint8_t*)0x7fff001fecc6 = t577;
    *(uint8_t*)0x7fff001fecc5 = t578;
    *(uint8_t*)0x7fff001fecc4 = t579;
    *(uint8_t*)0x7fff001fecc3 = t580;
    *(uint8_t*)0x7fff001fecc2 = t581;
    *(uint8_t*)0x7fff001fecc1 = t582;
    *(uint64_t*)0x7fff001fecc0 = v3084;

    // 0x18127949e: sub r9d, edx
    *(bytes<0>*)<sym> = t583;

    // 0x1812794a1: mov r14d, edx
    *(bytes<0>*)<sym> = t584;

    // 0x1812794a7: neg r14d
    *(bytes<0>*)<sym> = t585;

    // 0x1812794af: and r14d, edx
    *(bytes<0>*)<sym> = t586;

    // 0x1812794b2: and r9d, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1812794c0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3103;

    // 0x1812794d1: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t588;
    *(uint8_t*)0x7fff001fedd6 = t589;
    *(uint8_t*)0x7fff001fedd5 = t590;
    *(uint8_t*)0x7fff001fedd4 = t591;
    *(uint8_t*)0x7fff001fedd3 = t592;
    *(uint8_t*)0x7fff001fedd2 = t593;
    *(uint8_t*)0x7fff001fedd1 = t594;
    *(uint64_t*)0x7fff001fedd0 = v3121;

    // 0x1812794dc: cmp r14d, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x1812794e5: test r14d, r14d
    *(bytes<0>*)<sym> = v3134;

    // 0x1812794eb: add r10d, r11d
    *(bytes<0>*)<sym> = t596;

    // 0x1812794f1: sub r14d, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x1812794f4: sub r14d, ebx
    *(bytes<0>*)<sym> = t598;

    // 0x181279504: and r12d, edi
    *(bytes<0>*)<sym> = t599;

    // 0x181279515: add ecx, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x181279517: neg ecx
    *(bytes<0>*)<sym> = t601;

    // 0x181279519: and ecx, edi
    *(bytes<0>*)<sym> = t602;

    // 0x18127951e: cmp ecx, r12d
    *(bytes<0>*)<sym> = t603;

    // 0x181279528: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t604;

    // 0x181279533: and r12d, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x181279536: or r12d, r13d
    *(bytes<0>*)<sym> = t606;

    // 0x18127953f: test ecx, ecx
    *(bytes<0>*)<sym> = v3320;

    // 0x181279549: and r11d, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x18127954c: or r11d, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x18127954f: add r11d, r15d
    *(bytes<0>*)<sym> = t609;

    // 0x181279552: add r12d, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x181279555: sub r12d, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x181279650: cmp r14, r9
    *(bytes<0>*)<sym> = t612;

    // 0x181279653: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v3258;

    // 0x18127965d: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x7f;
    *(uint8_t*)0x7fff001fed4e = 0xbd;
    *(uint8_t*)0x7fff001fed4d = 0x6e;
    *(uint8_t*)0x7fff001fed4c = 0x78;
    *(uint8_t*)0x7fff001fed4b = 0x17;
    *(uint8_t*)0x7fff001fed4a = 0x10;
    *(uint8_t*)0x7fff001fed49 = 0xe7;
    *(uint64_t*)0x7fff001fed48 = v3753;

    // 0x181279668: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t613;
    *(uint8_t*)0x7fff001fede6 = t614;
    *(uint8_t*)0x7fff001fede5 = t615;
    *(uint8_t*)0x7fff001fede4 = t616;
    *(uint8_t*)0x7fff001fede3 = t617;
    *(uint8_t*)0x7fff001fede2 = t618;
    *(uint8_t*)0x7fff001fede1 = t619;
    *(uint64_t*)0x7fff001fede0 = v3766;

    // 0x181279670: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t620;
    *(uint8_t*)0x7fff001fedde = t621;
    *(uint8_t*)0x7fff001feddd = t622;
    *(uint8_t*)0x7fff001feddc = t623;
    *(uint8_t*)0x7fff001feddb = t624;
    *(uint8_t*)0x7fff001fedda = t625;
    *(uint8_t*)0x7fff001fedd9 = t626;
    *(uint64_t*)0x7fff001fedd8 = v3779;

    // 0x181279678: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3792;

    // 0x181279686: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t627;
    *(uint8_t*)0x7fff001fed6e = t628;
    *(uint8_t*)0x7fff001fed6d = t629;
    *(uint8_t*)0x7fff001fed6c = t630;
    *(uint8_t*)0x7fff001fed6b = t631;
    *(uint8_t*)0x7fff001fed6a = t632;
    *(uint8_t*)0x7fff001fed69 = t633;
    *(uint64_t*)0x7fff001fed68 = v3805;

    // 0x18127969b: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t634;
    *(uint8_t*)0x7fff001fecd6 = t635;
    *(uint8_t*)0x7fff001fecd5 = t636;
    *(uint8_t*)0x7fff001fecd4 = t637;
    *(uint8_t*)0x7fff001fecd3 = t638;
    *(uint8_t*)0x7fff001fecd2 = t639;
    *(uint8_t*)0x7fff001fecd1 = t640;
    *(uint64_t*)0x7fff001fecd0 = v3820;

    // 0x1812796a9: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t641;
    *(uint8_t*)0x7fff001fed76 = t642;
    *(uint8_t*)0x7fff001fed75 = t643;
    *(uint8_t*)0x7fff001fed74 = t644;
    *(uint8_t*)0x7fff001fed73 = t645;
    *(uint8_t*)0x7fff001fed72 = t646;
    *(uint8_t*)0x7fff001fed71 = t647;
    *(uint64_t*)0x7fff001fed70 = v3833;

    // 0x1812796b7: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3846;

    // 0x1812796cf: and ecx, ebx
    *(bytes<0>*)<sym> = t648;

    // 0x18127970d: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3818;

    // 0x18127971a: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3943;

    // 0x1812797f0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4112;

    // 0x18127984e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127985f: mov qword ptr [r8 + rsi], rax
    *(uint64_t*)0x7fff001fed98 = v4315;

    // 0x181279863: mov qword ptr [r10 + rsi], r13
    *(uint8_t*)0x7fff001fed9f = t649;
    *(uint8_t*)0x7fff001fed9e = t650;
    *(uint8_t*)0x7fff001fed9d = t651;
    *(uint8_t*)0x7fff001fed9c = t652;
    *(uint8_t*)0x7fff001fed9b = t653;
    *(uint8_t*)0x7fff001fed9a = t654;
    *(uint8_t*)0x7fff001fed99 = t655;
    *(uint64_t*)0x7fff001fed98 = v3877;

    // 0x181279871: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4345;

    // 0x1812798f1: cmp r10, r8
    *(bytes<0>*)<sym> = v4473;

    // 0x18127991f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4482;

    // 0x18127992f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4450;

    // 0x18127993c: cmp r10, r11
    *(bytes<0>*)<sym> = v4603;

    // 0x181279944: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181279957: cmp rbx, r10
    *(bytes<0>*)<sym> = v4660;

    // 0x181279975: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4716;

    // 0x181279982: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4737;

    // 0x18127998c: cmp rbx, rdx
    *(bytes<0>*)<sym> = v4709;

    // 0x181279993: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4770;

    // 0x18127999a: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812799a3: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4799;

    // 0x1812799b5: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4832;

    // 0x181279be1: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = t656;
    *(uint8_t*)0x7fff001fecde = t657;
    *(uint8_t*)0x7fff001fecdd = t658;
    *(uint8_t*)0x7fff001fecdc = t659;
    *(uint8_t*)0x7fff001fecdb = t660;
    *(uint8_t*)0x7fff001fecda = t661;
    *(uint8_t*)0x7fff001fecd9 = t662;
    *(uint64_t*)0x7fff001fecd8 = v5482;

    // 0x181279c36: cmp r10, rax
    *(bytes<0>*)<sym> = t663;

    // 0x181279c41: and eax, ebx
    *(bytes<0>*)<sym> = t664;

    // 0x181279c46: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t665;
    *(uint8_t*)0x7fff001feda6 = t666;
    *(uint8_t*)0x7fff001feda5 = t667;
    *(uint8_t*)0x7fff001feda4 = t668;
    *(uint8_t*)0x7fff001feda3 = t669;
    *(uint8_t*)0x7fff001feda2 = t670;
    *(uint8_t*)0x7fff001feda1 = t671;
    *(uint64_t*)0x7fff001feda0 = v5599;

    // 0x181279c7c: mov eax, edi
    *(bytes<0>*)<sym> = t672;

    // 0x181279c7e: and eax, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x181279c81: add r12d, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x181279c84: and r12d, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x181279c91: mov ebx, r10d
    *(bytes<0>*)<sym> = t676;

    // 0x181279c94: and ebx, r9d
    *(bytes<0>*)<sym> = t677;

    // 0x181279ca6: cmp eax, r12d
    *(bytes<0>*)<sym> = t678;

    // 0x181279cad: add r9d, edi
    *(bytes<0>*)<sym> = t679;

    // 0x181279cb0: add r10d, r9d
    *(bytes<0>*)<sym> = t680;

    // 0x181279cc8: add ecx, r10d
    *(bytes<0>*)<sym> = t681;

    // 0x181279ccb: and eax, r14d
    *(bytes<0>*)<sym> = t682;

    // 0x181279cd1: cmp ebx, eax
    *(bytes<0>*)<sym> = t683;

    // 0x181279cd9: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t684;

    // 0x181279ce3: and eax, edi
    *(bytes<0>*)<sym> = t685;

    // 0x181279ce5: or eax, r10d
    *(bytes<0>*)<sym> = t686;

    // 0x181279ce8: add eax, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x181279d5f: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t688;
    *(uint8_t*)0x7fff001fece6 = t689;
    *(uint8_t*)0x7fff001fece5 = t690;
    *(uint8_t*)0x7fff001fece4 = t691;
    *(uint8_t*)0x7fff001fece3 = t692;
    *(uint8_t*)0x7fff001fece2 = t693;
    *(uint8_t*)0x7fff001fece1 = t694;
    *(uint64_t*)0x7fff001fece0 = v5982;

    // 0x181279dba: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6094;

    // 0x181279dcb: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t695;
    *(uint8_t*)0x7fff001fed3e = t696;
    *(uint8_t*)0x7fff001fed3d = t697;
    *(uint8_t*)0x7fff001fed3c = t698;
    *(uint8_t*)0x7fff001fed3b = t699;
    *(uint8_t*)0x7fff001fed3a = t700;
    *(uint8_t*)0x7fff001fed39 = t701;
    *(uint64_t*)0x7fff001fed38 = v5882;

    // 0x181279e09: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6192;

    // 0x181279e53: cmp r14, rax
    *(bytes<0>*)<sym> = t702;

    // 0x181279e5d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6298;

    // 0x181279e6c: and eax, ebx
    *(bytes<0>*)<sym> = t703;

    // 0x181279e6e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t704;
    *(uint8_t*)0x7fff001fedbe = t705;
    *(uint8_t*)0x7fff001fedbd = t706;
    *(uint8_t*)0x7fff001fedbc = t707;
    *(uint8_t*)0x7fff001fedbb = t708;
    *(uint8_t*)0x7fff001fedba = t709;
    *(uint8_t*)0x7fff001fedb9 = t710;
    *(uint64_t*)0x7fff001fedb8 = v6316;

    // 0x181279eda: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6452;

    // 0x181279ee8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6477;

    // 0x181279ef2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6490;

    // 0x181279f16: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x90524cc807de18e8;

    // 0x181279f5a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x17bd92a0d59738bc;

    // 0x181279f71: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6401;

    // 0x181279fa4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3dd70ec378b139d2;

    // 0x181279fb7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6724;

    // 0x181279fea: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xc9;
    *(uint8_t*)0x7fff001fed16 = 0x7;
    *(uint8_t*)0x7fff001fed15 = 0x7c;
    *(uint8_t*)0x7fff001fed14 = 0x44;
    *(uint8_t*)0x7fff001fed13 = 0xa9;
    *(uint8_t*)0x7fff001fed12 = 0x97;
    *(uint8_t*)0x7fff001fed11 = 0x1c;
    *(uint64_t*)0x7fff001fed10 = v6795;

    // 0x18127a036: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6883;

    // 0x18127a134: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7181;

    // 0x18127a181: cmp r14, rcx
    *(bytes<0>*)<sym> = t711;

    // 0x18127a203: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7297;

    // 0x18127a20a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t712;
    *(uint8_t*)0x7fff001fed7e = t713;
    *(uint8_t*)0x7fff001fed7d = t714;
    *(uint8_t*)0x7fff001fed7c = t715;
    *(uint8_t*)0x7fff001fed7b = t716;
    *(uint8_t*)0x7fff001fed7a = t717;
    *(uint8_t*)0x7fff001fed79 = t718;
    *(uint64_t*)0x7fff001fed78 = v7466;

    // 0x18127a23a: and esi, edx
    *(bytes<0>*)<sym> = t719;

    // 0x18127a25d: cmp rcx, rdx
    *(bytes<0>*)<sym> = t720;

    // 0x18127a260: adc r9d, esi
    *(bytes<0>*)<sym> = t721;

    // 0x18127a266: cmp rcx, rax
    *(bytes<0>*)<sym> = t722;

    // 0x18127a269: sbb r9d, edi
    *(bytes<0>*)<sym> = t723;

    // 0x18127a2aa: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7697;

    // 0x18127a2b2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7715;

    // 0x18127a2c0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t724;
    *(uint8_t*)0x7fff001fedd6 = t725;
    *(uint8_t*)0x7fff001fedd5 = t726;
    *(uint8_t*)0x7fff001fedd4 = t727;
    *(uint8_t*)0x7fff001fedd3 = t728;
    *(uint8_t*)0x7fff001fedd2 = t729;
    *(uint8_t*)0x7fff001fedd1 = t730;
    *(uint64_t*)0x7fff001fedd0 = v7745;

    // 0x18127a305: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x18127a30f: cmp rdi, rax
    *(bytes<0>*)<sym> = v7817;

    // 0x18127a35b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x18127a365: cmp rcx, r8
    *(bytes<0>*)<sym> = v7913;

    // 0x18127a3be: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t731;
    *(uint8_t*)0x7fff001fedde = t732;
    *(uint8_t*)0x7fff001feddd = t733;
    *(uint8_t*)0x7fff001feddc = t734;
    *(uint8_t*)0x7fff001feddb = t735;
    *(uint8_t*)0x7fff001fedda = t736;
    *(uint8_t*)0x7fff001fedd9 = t737;
    *(uint64_t*)0x7fff001fedd8 = v8109;

    // 0x18127a3c9: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t738;
    *(uint8_t*)0x7fff001fee2e = t739;
    *(uint8_t*)0x7fff001fee2d = t740;
    *(uint8_t*)0x7fff001fee2c = t741;
    *(uint8_t*)0x7fff001fee2b = t742;
    *(uint8_t*)0x7fff001fee2a = t743;
    *(uint8_t*)0x7fff001fee29 = t744;
    *(uint64_t*)0x7fff001fee28 = v8128;

    // 0x18127a3ea: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t745;
    *(uint8_t*)0x7fff001fedfe = t746;
    *(uint8_t*)0x7fff001fedfd = t747;
    *(uint8_t*)0x7fff001fedfc = t748;
    *(uint8_t*)0x7fff001fedfb = t749;
    *(uint8_t*)0x7fff001fedfa = t750;
    *(uint8_t*)0x7fff001fedf9 = t751;
    *(uint64_t*)0x7fff001fedf8 = v8176;

    // 0x18127a458: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127a45e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x382554;

    // 0x18127a490: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127a49c: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18127a4ad: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x6c37f9;

    // 0x18127a4f9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xf6;
    *(uint8_t*)0x7fff001fedce = 0x51;
    *(uint8_t*)0x7fff001fedcd = 0xa9;
    *(uint8_t*)0x7fff001fedcc = 0x39;
    *(uint8_t*)0x7fff001fedcb = 0x1b;
    *(uint8_t*)0x7fff001fedca = 0xb7;
    *(uint8_t*)0x7fff001fedc9 = 0x2;
    *(uint64_t*)0x7fff001fedc8 = v8603;

    // 0x18127a51f: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t752;
    *(uint8_t*)0x7fff001fedfe = t753;
    *(uint8_t*)0x7fff001fedfd = t754;
    *(uint8_t*)0x7fff001fedfc = t755;
    *(uint8_t*)0x7fff001fedfb = t756;
    *(uint8_t*)0x7fff001fedfa = t757;
    *(uint8_t*)0x7fff001fedf9 = t758;
    *(uint64_t*)0x7fff001fedf8 = v8708;

    // 0x18127a551: cmp r9, rax
    *(bytes<0>*)<sym> = v8739;

    // 0x18127a6c8: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t759;
    *(uint8_t*)0x7fff001fee2e = t760;
    *(uint8_t*)0x7fff001fee2d = t761;
    *(uint8_t*)0x7fff001fee2c = t762;
    *(uint8_t*)0x7fff001fee2b = t763;
    *(uint8_t*)0x7fff001fee2a = t764;
    *(uint8_t*)0x7fff001fee29 = t765;
    *(uint64_t*)0x7fff001fee28 = v9338;

    // 0x18127a70d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t766;
    *(uint8_t*)0x7fff001fedf6 = t767;
    *(uint8_t*)0x7fff001fedf5 = t768;
    *(uint8_t*)0x7fff001fedf4 = t769;
    *(uint8_t*)0x7fff001fedf3 = t770;
    *(uint8_t*)0x7fff001fedf2 = t771;
    *(uint8_t*)0x7fff001fedf1 = t772;
    *(uint64_t*)0x7fff001fedf0 = v9405;

    // 0x18127a810: mov r8d, r13d
    *(bytes<0>*)<sym> = t773;

    // 0x18127a818: and r8d, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x18127a81e: lea r15d, [r9 + r13]
    *(bytes<0>*)<sym> = t775;

    // 0x18127a822: and r15d, ecx
    *(bytes<0>*)<sym> = t776;

    // 0x18127a833: mov r14d, r9d
    *(bytes<0>*)<sym> = t777;

    // 0x18127a836: and r14d, ecx
    *(bytes<0>*)<sym> = t778;

    // 0x18127a83b: cmp r8d, r15d
    *(bytes<0>*)<sym> = t779;

    // 0x18127a842: add edx, esi
    *(bytes<0>*)<sym> = t780;

    // 0x18127a844: add r9d, edx
    *(bytes<0>*)<sym> = t781;

    // 0x18127a847: and ecx, r9d
    *(bytes<0>*)<sym> = t782;

    // 0x18127a859: add r13d, edi
    *(bytes<0>*)<sym> = t783;

    // 0x18127a85f: cmp r14d, ecx
    *(bytes<0>*)<sym> = t784;

    // 0x18127a870: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t785;
    *(uint8_t*)0x7fff001fee46 = t786;
    *(uint8_t*)0x7fff001fee45 = t787;
    *(uint8_t*)0x7fff001fee44 = t788;
    *(uint8_t*)0x7fff001fee43 = t789;
    *(uint8_t*)0x7fff001fee42 = t790;
    *(uint8_t*)0x7fff001fee41 = t791;
    *(uint64_t*)0x7fff001fee40 = v9829;

    // 0x18127a877: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t792;
    *(uint8_t*)0x7fff001fee4e = t793;
    *(uint8_t*)0x7fff001fee4d = t794;
    *(uint8_t*)0x7fff001fee4c = t795;
    *(uint8_t*)0x7fff001fee4b = t796;
    *(uint8_t*)0x7fff001fee4a = t797;
    *(uint8_t*)0x7fff001fee49 = t798;
    *(uint64_t*)0x7fff001fee48 = v9842;

    // 0x18127a87f: mov qword ptr [r9 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t799;
    *(uint8_t*)0x7fff001fee7e = t800;
    *(uint8_t*)0x7fff001fee7d = t801;
    *(uint8_t*)0x7fff001fee7c = t802;
    *(uint8_t*)0x7fff001fee7b = t803;
    *(uint8_t*)0x7fff001fee7a = t804;
    *(uint8_t*)0x7fff001fee79 = t805;
    *(uint64_t*)0x7fff001fee78 = v9855;

    // 0x18127a887: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t806;
    *(uint8_t*)0x7fff001feebe = t807;
    *(uint8_t*)0x7fff001feebd = t808;
    *(uint8_t*)0x7fff001feebc = t809;
    *(uint8_t*)0x7fff001feebb = t810;
    *(uint8_t*)0x7fff001feeba = t811;
    *(uint8_t*)0x7fff001feeb9 = t812;
    *(uint64_t*)0x7fff001feeb8 = v9868;

    // 0x18127a88b: mov qword ptr [r9 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t813;
    *(uint8_t*)0x7fff001feec6 = t814;
    *(uint8_t*)0x7fff001feec5 = t815;
    *(uint8_t*)0x7fff001feec4 = t816;
    *(uint8_t*)0x7fff001feec3 = t817;
    *(uint8_t*)0x7fff001feec2 = t818;
    *(uint8_t*)0x7fff001feec1 = t819;
    *(uint64_t*)0x7fff001feec0 = v9097;

    // 0x18127a892: mov qword ptr [r9 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t820;
    *(uint8_t*)0x7fff001fef0e = t821;
    *(uint8_t*)0x7fff001fef0d = t822;
    *(uint8_t*)0x7fff001fef0c = t823;
    *(uint8_t*)0x7fff001fef0b = t824;
    *(uint8_t*)0x7fff001fef0a = t825;
    *(uint8_t*)0x7fff001fef09 = t826;
    *(uint64_t*)0x7fff001fef08 = v9275;

    // 0x18127a89d: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t827;
    *(uint8_t*)0x7fff001fef36 = t828;
    *(uint8_t*)0x7fff001fef35 = t829;
    *(uint8_t*)0x7fff001fef34 = t830;
    *(uint8_t*)0x7fff001fef33 = t831;
    *(uint8_t*)0x7fff001fef32 = t832;
    *(uint8_t*)0x7fff001fef31 = t833;
    *(uint64_t*)0x7fff001fef30 = v9903;

    // 0x18127a8a8: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t834;
    *(uint8_t*)0x7fff001fef3e = t835;
    *(uint8_t*)0x7fff001fef3d = t836;
    *(uint8_t*)0x7fff001fef3c = t837;
    *(uint8_t*)0x7fff001fef3b = t838;
    *(uint8_t*)0x7fff001fef3a = t839;
    *(uint8_t*)0x7fff001fef39 = t840;
    *(uint64_t*)0x7fff001fef38 = v9916;

    // 0x18127a8b3: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t841;
    *(uint8_t*)0x7fff001fef66 = t842;
    *(uint8_t*)0x7fff001fef65 = t843;
    *(uint8_t*)0x7fff001fef64 = t844;
    *(uint8_t*)0x7fff001fef63 = t845;
    *(uint8_t*)0x7fff001fef62 = t846;
    *(uint8_t*)0x7fff001fef61 = t847;
    *(uint64_t*)0x7fff001fef60 = v9529;

    // 0x18127a8bf: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t848;

    // 0x18127a8c8: and eax, esi
    *(bytes<0>*)<sym> = t849;

    // 0x18127a8ca: or eax, r8d
    *(bytes<0>*)<sym> = t850;

    // 0x18127a8cd: add eax, r13d
    *(bytes<0>*)<sym> = t851;

    // 0x18127a991: mov qword ptr [rbx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t852;
    *(uint8_t*)0x7fff001fefb6 = t853;
    *(uint8_t*)0x7fff001fefb5 = t854;
    *(uint8_t*)0x7fff001fefb4 = t855;
    *(uint8_t*)0x7fff001fefb3 = t856;
    *(uint8_t*)0x7fff001fefb2 = t857;
    *(uint8_t*)0x7fff001fefb1 = t858;
    *(uint64_t*)0x7fff001fefb0 = v10188;

    // 0x18127aa22: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t859;
    *(uint8_t*)0x7fff001fefde = t860;
    *(uint8_t*)0x7fff001fefdd = t861;
    *(uint8_t*)0x7fff001fefdc = t862;
    *(uint8_t*)0x7fff001fefdb = t863;
    *(uint8_t*)0x7fff001fefda = t864;
    *(uint8_t*)0x7fff001fefd9 = t865;
    *(uint64_t*)0x7fff001fefd8 = v10348;

    // 0x18127aa3d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10379;

    // 0x1803ec2d2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec2d7;

    // 0x1803ec2df: call 0x18009c506
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x1803ec2e4;

    // 0x18009c506: push r15
    *(uint8_t*)0x7fff001feff7 = t866;
    *(uint8_t*)0x7fff001feff6 = t867;
    *(uint8_t*)0x7fff001feff5 = t868;
    *(uint8_t*)0x7fff001feff4 = t869;
    *(uint8_t*)0x7fff001feff3 = t870;
    *(uint8_t*)0x7fff001feff2 = t871;
    *(uint8_t*)0x7fff001feff1 = t872;
    *(uint64_t*)0x7fff001feff0 = v10612;

    // 0x18009c508: push r14
    *(uint8_t*)0x7fff001fefef = t873;
    *(uint8_t*)0x7fff001fefee = t874;
    *(uint8_t*)0x7fff001fefed = t875;
    *(uint8_t*)0x7fff001fefec = t876;
    *(uint8_t*)0x7fff001fefeb = t877;
    *(uint8_t*)0x7fff001fefea = t878;
    *(uint8_t*)0x7fff001fefe9 = t879;
    *(uint64_t*)0x7fff001fefe8 = v10616;

    // 0x18009c50a: push r13
    *(uint8_t*)0x7fff001fefe7 = t880;
    *(uint8_t*)0x7fff001fefe6 = t881;
    *(uint8_t*)0x7fff001fefe5 = t882;
    *(uint8_t*)0x7fff001fefe4 = t883;
    *(uint8_t*)0x7fff001fefe3 = t884;
    *(uint8_t*)0x7fff001fefe2 = t885;
    *(uint8_t*)0x7fff001fefe1 = t886;
    *(uint64_t*)0x7fff001fefe0 = v10636;

    // 0x18009c50c: push r12
    *(uint8_t*)0x7fff001fefdf = t887;
    *(uint8_t*)0x7fff001fefde = t888;
    *(uint8_t*)0x7fff001fefdd = t889;
    *(uint8_t*)0x7fff001fefdc = t890;
    *(uint8_t*)0x7fff001fefdb = t891;
    *(uint8_t*)0x7fff001fefda = t892;
    *(uint8_t*)0x7fff001fefd9 = t893;
    *(uint64_t*)0x7fff001fefd8 = v10626;

    // 0x18009c50e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t894;
    *(uint8_t*)0x7fff001fefd6 = t895;
    *(uint8_t*)0x7fff001fefd5 = t896;
    *(uint8_t*)0x7fff001fefd4 = t897;
    *(uint8_t*)0x7fff001fefd3 = t898;
    *(uint8_t*)0x7fff001fefd2 = t899;
    *(uint8_t*)0x7fff001fefd1 = t900;
    *(uint64_t*)0x7fff001fefd0 = v10632;

    // 0x18009c50f: push rdi
    *(uint8_t*)0x7fff001fefcf = t901;
    *(uint8_t*)0x7fff001fefce = t902;
    *(uint8_t*)0x7fff001fefcd = t903;
    *(uint8_t*)0x7fff001fefcc = t904;
    *(uint8_t*)0x7fff001fefcb = t905;
    *(uint8_t*)0x7fff001fefca = t906;
    *(uint8_t*)0x7fff001fefc9 = t907;
    *(uint64_t*)0x7fff001fefc8 = v10590;

    // 0x18009c510: push rbx
    *(uint8_t*)0x7fff001fefc7 = t908;
    *(uint8_t*)0x7fff001fefc6 = t909;
    *(uint8_t*)0x7fff001fefc5 = t910;
    *(uint8_t*)0x7fff001fefc4 = t911;
    *(uint8_t*)0x7fff001fefc3 = t912;
    *(uint8_t*)0x7fff001fefc2 = t913;
    *(uint8_t*)0x7fff001fefc1 = t914;
    *(uint64_t*)0x7fff001fefc0 = v10624;

    // 0x18009c555: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18009c598: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x2bb11267f88dc272: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t915;
    *(uint8_t*)0x2bb11267f88dc272 = t915;

    // 0x2bb11267f88dc274: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t916;
    *(uint8_t*)0x2bb11267f88dc272 = t916;

    // 0x2bb11267f88dc276: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t917;
    *(uint8_t*)0x2bb11267f88dc272 = t917;

    // 0x2bb11267f88dc278: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t918;
    *(uint8_t*)0x2bb11267f88dc272 = t918;

    // 0x2bb11267f88dc27a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t919;
    *(uint8_t*)0x2bb11267f88dc272 = t919;

    // 0x2bb11267f88dc27c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t920;
    *(uint8_t*)0x2bb11267f88dc272 = t920;

    // 0x2bb11267f88dc27e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t921;
    *(uint8_t*)0x2bb11267f88dc272 = t921;

    // 0x2bb11267f88dc280: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t922;
    *(uint8_t*)0x2bb11267f88dc272 = t922;

    // 0x2bb11267f88dc282: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t923;
    *(uint8_t*)0x2bb11267f88dc272 = t923;

    // 0x2bb11267f88dc284: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t924;
    *(uint8_t*)0x2bb11267f88dc272 = t924;

    // 0x2bb11267f88dc286: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t925;
    *(uint8_t*)0x2bb11267f88dc272 = t925;

    // 0x2bb11267f88dc288: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t926;
    *(uint8_t*)0x2bb11267f88dc272 = t926;

    // 0x2bb11267f88dc28a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t927;
    *(uint8_t*)0x2bb11267f88dc272 = t927;

    // 0x2bb11267f88dc28c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t928;
    *(uint8_t*)0x2bb11267f88dc272 = t928;

    // 0x2bb11267f88dc28e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t929;
    *(uint8_t*)0x2bb11267f88dc272 = t929;

    // 0x2bb11267f88dc290: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t930;
    *(uint8_t*)0x2bb11267f88dc272 = t930;

    // 0x2bb11267f88dc292: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t931;
    *(uint8_t*)0x2bb11267f88dc272 = t931;

    // 0x2bb11267f88dc294: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t932;
    *(uint8_t*)0x2bb11267f88dc272 = t932;

    // 0x2bb11267f88dc296: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t933;
    *(uint8_t*)0x2bb11267f88dc272 = t933;

    // 0x2bb11267f88dc298: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t934;
    *(uint8_t*)0x2bb11267f88dc272 = t934;

    // 0x2bb11267f88dc29a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t935;
    *(uint8_t*)0x2bb11267f88dc272 = t935;

    // 0x2bb11267f88dc29c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t936;
    *(uint8_t*)0x2bb11267f88dc272 = t936;

    // 0x2bb11267f88dc29e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t937;
    *(uint8_t*)0x2bb11267f88dc272 = t937;

    // 0x2bb11267f88dc2a0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t938;
    *(uint8_t*)0x2bb11267f88dc272 = t938;

    // 0x2bb11267f88dc2a2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t939;
    *(uint8_t*)0x2bb11267f88dc272 = t939;

    // 0x2bb11267f88dc2a4: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t940;
    *(uint8_t*)0x2bb11267f88dc272 = t940;

    // 0x2bb11267f88dc2a6: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t941;
    *(uint8_t*)0x2bb11267f88dc272 = t941;

    // 0x2bb11267f88dc2a8: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t942;
    *(uint8_t*)0x2bb11267f88dc272 = t942;

    // 0x2bb11267f88dc2aa: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t943;
    *(uint8_t*)0x2bb11267f88dc272 = t943;

    // 0x2bb11267f88dc2ac: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t944;
    *(uint8_t*)0x2bb11267f88dc272 = t944;

    // 0x2bb11267f88dc2ae: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t945;
    *(uint8_t*)0x2bb11267f88dc272 = t945;

    // 0x2bb11267f88dc2b0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t946;
    *(uint8_t*)0x2bb11267f88dc272 = t946;

    // 0x2bb11267f88dc2b2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t947;
    *(uint8_t*)0x2bb11267f88dc272 = t947;

    // 0x2bb11267f88dc2b4: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t948;
    *(uint8_t*)0x2bb11267f88dc272 = t948;

    // 0x2bb11267f88dc2b6: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t949;
    *(uint8_t*)0x2bb11267f88dc272 = t949;

    // 0x2bb11267f88dc2b8: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t950;
    *(uint8_t*)0x2bb11267f88dc272 = t950;

    // 0x2bb11267f88dc2ba: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t951;
    *(uint8_t*)0x2bb11267f88dc272 = t951;

    // 0x2bb11267f88dc2bc: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t952;
    *(uint8_t*)0x2bb11267f88dc272 = t952;

    // 0x2bb11267f88dc2be: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t953;
    *(uint8_t*)0x2bb11267f88dc272 = t953;

    // 0x2bb11267f88dc2c0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t954;
    *(uint8_t*)0x2bb11267f88dc272 = t954;

    // 0x2bb11267f88dc2c2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t955;
    *(uint8_t*)0x2bb11267f88dc272 = t955;
```
