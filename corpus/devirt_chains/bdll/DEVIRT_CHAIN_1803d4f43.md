# Devirtualized pseudocode — chain bdll_1803d4f43

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d4f43` |
| seed | `0x16e6b64f75c776aa` |
| insns_emulated | `1093` |
| expected_insns | `4429` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803c62f8)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c62f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 946 |
| raw mem_writes | 1275 |
| stmts after lifting | 2221 |
| constant-only writes before fold | 1256 |
| constant-only writes after fold  | 1256 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 639 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x1803c62e7
   rcx = 0xd831c0e0e2db0cc1
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803c62f8
```

## CSE common sub-expressions

```
    t1 = (v2846 - v2792)
    t2 = (v2848 - v2809)
    t3 = (v2875 + v2867)
    t4 = (v2809 + v2792)
    t5 = (v2889 + v2885)
    t6 = (v3340 * v3327)
    t7 = (v3348 ^ v3346)
    t8 = (v3352 * v3346)
    t9 = (v3363 >> 0x3c)
   t10 = (v3402 >> 0x2c)
   t11 = zext<?>(v3413)
   t12 = (v3406 >> (zext<64>(extract<7:0>(v3365)) & 0x3f))
   t13 = (v3416 ^ v3359)
   t14 = (v3432 ^ v3430)
   t15 = (v3434 * v3430)
   t16 = (v3445 >> 0x3c)
   t17 = (v3454 >> 0x2c)
   t18 = zext<?>(v3465)
   t19 = (v3458 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t20 = (v3423 * v3346)
   t21 = (v3468 ^ v3441)
   t22 = (v3479 * v3430)
   t23 = (v3486 ^ v3475)
   t24 = (v3497 ^ v3490)
   t25 = concat(0x0, ((v3511 == 1) ? 0x1 : 0x0))
   t26 = (v3546 ^ v3533)
   t27 = (v3548 * v3533)
   t28 = (v3559 >> 0x3c)
   t29 = (v3568 >> 0x2c)
   t30 = zext<?>(v3583)
   t31 = (v3576 >> (zext<64>(extract<7:0>(v3561)) & 0x3f))
   t32 = (v3586 ^ v3555)
   t33 = (v3593 * v3533)
   t34 = (v3600 ^ v3475)
   t35 = (v3611 ^ v3604)
   t36 = (v3637 ^ v3635)
   t37 = (v3639 * v3635)
   t38 = (v3650 >> 0x3c)
   t39 = (v3659 >> 0x2c)
   t40 = zext<?>(v3670)
   t41 = (v3663 >> (zext<64>(extract<7:0>(v3652)) & 0x3f))
   t42 = (v3673 ^ v3646)
   t43 = (v3680 * v3635)
   t44 = (v3687 ^ v3475)
   t45 = (v3698 ^ v3691)
   t46 = concat(0x0, ((v3712 == 1) ? 0x1 : 0x0))
   t47 = (v3742 ^ v3740)
   t48 = (v3746 * v3740)
   t49 = (v3757 >> 0x3c)
   t50 = (v3785 >> 0x20)
   t51 = zext<?>(v3796)
   t52 = (v3789 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t53 = (v3799 ^ v3753)
   t54 = (v3806 * v3740)
   t55 = (v3819 ^ v3817)
   t56 = (v3821 * v3817)
   t57 = (v3832 >> 0x3c)
   t58 = (v3841 >> 0x20)
   t59 = zext<?>(v3852)
   t60 = (v3845 >> (zext<64>(extract<7:0>(v3834)) & 0x3f))
   t61 = (v3855 ^ v3828)
   t62 = (v3862 * v3817)
   t63 = (v3869 ^ v3813)
   t64 = concat(extract<63:8>(v3350), ((v3888 == 1) ? 0x1 : 0x0))
   t65 = (v3898 ^ v3896)
   t66 = (v3911 * v3896)
   t67 = (v3922 >> 0x3c)
   t68 = (v3931 >> 0x20)
   t69 = zext<?>(v3946)
   t70 = (v3939 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
   t71 = (v3949 ^ v3918)
   t72 = (v3956 * v3896)
   t73 = (v3963 ^ v3813)
   t74 = concat(0x0, ((v4000 == 1) ? 0x1 : 0x0))
   t75 = (v4006 ^ v4004)
   t76 = (v4008 * v4004)
   t77 = (v4019 >> 0x3c)
   t78 = (v4028 >> 0x20)
   t79 = zext<?>(v4039)
   t80 = (v4032 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t81 = (v4042 ^ v4015)
   t82 = (v4049 * v4004)
   t83 = (v4056 ^ v3813)
   t84 = concat(0x0, ((v4082 == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v3350), (((v3888 == 1) ? 0x1 : 0x0) & ((v4082 == 1) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v3350), ((((v3888 == 1) ? 0x1 : 0x0) & ((v4082 == 1) ? 0x1 : 0x0)) & 0x1))
   t87 = zext<?>(v4197)
   t88 = zext<?>(v4200)
   t89 = zext<?>(v4208)
   t90 = concat(0x0, ((v3618 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, (((v3618 == 1) ? 0x1 : 0x0) & ((v3712 == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((v3618 == 1) ? 0x1 : 0x0) & ((v3712 == 1) ? 0x1 : 0x0)) & 0x1))
   t93 = zext<?>(v4233)
   t94 = zext<?>(v4236)
   t95 = zext<?>(v4244)
   t96 = (v4263 * v4245)
   t97 = (v4245 * v4269)
   t98 = extract<127:64>((zext<?>(v4245) * 0x81a0125416a5202a))
   t99 = (v4272 + v4265)
  t100 = (v4271 + v4284)
  t101 = ((v4307 + v4276) + zext<?>(v4288))
  t102 = (v4477 - v4470)
  t103 = (v4487 + v4479)
  t104 = (v4434 - v4556)
  t105 = (v4558 + v4536)
  t106 = (v4566 - v4470)
  t107 = (v4574 - v4514)
  t108 = (v4590 + v4582)
  t109 = (v4470 + v4556)
  t110 = (v4489 - v4514)
  t111 = (v4600 + v4514)
  t112 = (v4608 - v4624)
  t113 = (v4616 + v4624)
  t114 = (v4636 + v4644)
  t115 = zext<?>(v5158)
  t116 = concat(extract<63:8>(v5159), (((v3511 == 1) ? 0x1 : 0x0) & ((v3618 == 1) ? 0x1 : 0x0)))
  t117 = concat(extract<63:8>(v5159), ((((v3511 == 1) ? 0x1 : 0x0) & ((v3618 == 1) ? 0x1 : 0x0)) & 0x1))
  t118 = zext<?>(v5177)
  t119 = (v5182 ^ v5180)
  t120 = (v5184 * v5180)
  t121 = (v5195 >> 0x3c)
  t122 = concat(extract<63:8>(v5191), 0xac)
  t123 = (v5204 >> 0x2c)
  t124 = zext<?>(v5217)
  t125 = (v5210 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
  t126 = zext<?>(v5228)
  t127 = zext<?>(v5233)
  t128 = (v5220 ^ v5206)
  t129 = (v5252 * v5180)
  t130 = (v5259 ^ v3475)
  t131 = (v5384 + v5270)
  t132 = (v5419 - v5415)
  t133 = (v5429 + v5421)
  t134 = (v5431 * v5234)
  t135 = (v5415 + v5439)
  t136 = (v5445 - v5443)
  t137 = (v5455 + v5447)
  t138 = concat(0x0, (((v4000 == 1) ? 0x1 : 0x0) & ((v3888 == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, ((((v4000 == 1) ? 0x1 : 0x0) & ((v3888 == 1) ? 0x1 : 0x0)) & 0x1))
  t140 = zext<?>(v5491)
  t141 = zext<?>(v5496)
  t142 = (v5506 ^ v5504)
  t143 = (v5508 * v5504)
  t144 = (v5519 >> 0x3c)
  t145 = concat(extract<63:8>(v5234), 0x20)
  t146 = (v5528 >> 0x20)
  t147 = zext<?>(v5539)
  t148 = (v5532 >> (zext<64>(extract<7:0>(v5521)) & 0x3f))
  t149 = (v5542 ^ v5515)
  t150 = (v5549 * v5504)
  t151 = (v5556 ^ v3813)
  t152 = (v5384 + v5560)
  t153 = (v5578 - v5415)
  t154 = (v5586 - v5439)
  t155 = (v5594 - v5604)
  t156 = (v5629 + v5621)
  t157 = (v5673 + v5443)
  t158 = (v5681 + v5604)
  t159 = (v5697 + v5689)
  t160 = (v5631 * v5497)
  t161 = (v5699 + v5707)
  t162 = -(v5774)
  t163 = (v5788 * v5774)
  t164 = -(v5814)
  t165 = (v5818 - v5774)
  t166 = (v5828 + v4382)
  t167 = (v5860 * v5774)
  t168 = (v5862 - v5816)
  t169 = (v5874 - v5856)
  t170 = (v5816 + v5774)
  t171 = (v5898 + v5882)
  t172 = (v5816 + v5882)
  t173 = (v5890 * v5234)
  t174 = (v5900 + v5916)
  t175 = (v5908 + v5916)
  t176 = (v5497 | v5608)
  t177 = -(v5928)
  t178 = (v5954 * v5936)
  t179 = (v5962 + v5920)
  t180 = (v6906 * v6908)
  t181 = zext<?>(v6914)
  t182 = (v6910 >> 0x20)
  t183 = (v6936 & v6985)
  t184 = (v6955 >> 0x21)
  t185 = zext<?>(v7027)
  t186 = (v6938 & v6985)
  t187 = (v7051 << 0x21)
  t188 = (v7059 | v7036)
  t189 = (v7075 - v6981)
  t190 = (v7083 + v7105)
  t191 = -(v7105)
  t192 = (v7127 | v7129)
  t193 = (v7117 * v7131)
  t194 = (v7138 + v7109)
  t195 = (v7066 - v6908)
  t196 = (v6904 * v6908)
  t197 = (v7164 - v7160)
  t198 = (v7168 * v7129)
  t199 = (v7176 + v7160)
  t200 = (v7150 + v7180)
  t201 = -(v7180)
  t202 = (v7196 * v7125)
  t203 = (v7206 + v7188)
  t204 = (v7230 | v7204)
  t205 = (v7246 | v7129)
  t206 = (v7253 * v7220)
  t207 = (v7325 | v3506)
  t208 = (v7327 | v3613)
  t209 = concat(0x0, ((v7350 == 0) ? 0x1 : 0x0))
  t210 = concat(0x0, (((v7350 == 0) ? 0x1 : 0x0) & 0x50))
  t211 = zext<?>(v7452)
  t212 = (v7453 | v7204)
  t213 = (v7462 * v7455)
  t214 = (v7468 + v7464)
  t215 = (v7556 + v5263)
  t216 = (v7610 - v7576)
  t217 = (v7638 + v7630)
  t218 = (v7640 * v7260)
  t219 = (v7682 - v7678)
  t220 = (v7698 + v7690)
  t221 = (v7700 * v7204)
  t222 = (v7732 + v7678)
  t223 = (v7740 + v7708)
  t224 = (v7748 + v7756)
  t225 = (v7758 + 0xa5e7)
  t226 = (v7787 * v7803)
  t227 = (v7795 + v7805)
  t228 = (v7841 + v5560)
  t229 = (v7950 * v7260)
  t230 = (v7942 - v7958)
  t231 = (v7970 + v7962)
  t232 = (v7962 - v7980)
  t233 = (v7992 + v7984)
  t234 = (v7994 * v7803)
  t235 = (v8032 + v7958)
  t236 = (v8040 + v7980)
  t237 = (v8048 + v8002)
  t238 = (v8064 + v8056)
  t239 = (v8066 + v5722)
  t240 = zext<?>(v8096)
  t241 = extract<63:56>(v2059)
  t242 = extract<55:48>(v2059)
  t243 = extract<47:40>(v2059)
  t244 = extract<39:32>(v2059)
  t245 = extract<31:24>(v2059)
  t246 = extract<23:16>(v2059)
  t247 = extract<15:8>(v2059)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2048)
  t263 = extract<55:48>(v2048)
  t264 = extract<47:40>(v2048)
  t265 = extract<39:32>(v2048)
  t266 = extract<31:24>(v2048)
  t267 = extract<23:16>(v2048)
  t268 = extract<15:8>(v2048)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2247)
  t298 = extract<55:48>(v2247)
  t299 = extract<47:40>(v2247)
  t300 = extract<39:32>(v2247)
  t301 = extract<31:24>(v2247)
  t302 = extract<23:16>(v2247)
  t303 = extract<15:8>(v2247)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2057)
  t319 = extract<55:48>(v2057)
  t320 = extract<47:40>(v2057)
  t321 = extract<39:32>(v2057)
  t322 = extract<31:24>(v2057)
  t323 = extract<23:16>(v2057)
  t324 = extract<15:8>(v2057)
  t325 = extract<63:56>(v2792)
  t326 = extract<55:48>(v2792)
  t327 = extract<47:40>(v2792)
  t328 = extract<39:32>(v2792)
  t329 = extract<31:24>(v2792)
  t330 = extract<23:16>(v2792)
  t331 = extract<15:8>(v2792)
  t332 = extract<63:56>(v2848)
  t333 = extract<55:48>(v2848)
  t334 = extract<47:40>(v2848)
  t335 = extract<39:32>(v2848)
  t336 = extract<31:24>(v2848)
  t337 = extract<23:16>(v2848)
  t338 = extract<15:8>(v2848)
  t339 = extract<63:56>(v3327)
  t340 = extract<55:48>(v3327)
  t341 = extract<47:40>(v3327)
  t342 = extract<39:32>(v3327)
  t343 = extract<31:24>(v3327)
  t344 = extract<23:16>(v3327)
  t345 = extract<15:8>(v3327)
  t346 = extract<31:0>(v3365)
  t347 = extract<31:0>(v3447)
  t348 = extract<63:56>(v3506)
  t349 = extract<55:48>(v3506)
  t350 = extract<47:40>(v3506)
  t351 = extract<39:32>(v3506)
  t352 = extract<31:24>(v3506)
  t353 = extract<23:16>(v3506)
  t354 = extract<15:8>(v3506)
  t355 = extract<31:0>(v3524)
  t356 = extract<63:56>(v3350)
  t357 = extract<55:48>(v3350)
  t358 = extract<47:40>(v3350)
  t359 = extract<39:32>(v3350)
  t360 = extract<31:24>(v3350)
  t361 = extract<23:16>(v3350)
  t362 = extract<15:8>(v3350)
  t363 = extract<31:0>(v3561)
  t364 = extract<63:56>(v3613)
  t365 = extract<55:48>(v3613)
  t366 = extract<47:40>(v3613)
  t367 = extract<39:32>(v3613)
  t368 = extract<31:24>(v3613)
  t369 = extract<23:16>(v3613)
  t370 = extract<15:8>(v3613)
  t371 = extract<31:0>(v3652)
  t372 = extract<63:56>(v3707)
  t373 = extract<55:48>(v3707)
  t374 = extract<47:40>(v3707)
  t375 = extract<39:32>(v3707)
  t376 = extract<31:24>(v3707)
  t377 = extract<23:16>(v3707)
  t378 = extract<15:8>(v3707)
  t379 = extract<31:0>(v3759)
  t380 = extract<31:0>(v3834)
  t381 = (v3873 - v3880)
  t382 = ((v3888 == 1) ? 0x1 : 0x0)
  t383 = extract<63:56>(v3744)
  t384 = extract<55:48>(v3744)
  t385 = extract<47:40>(v3744)
  t386 = extract<39:32>(v3744)
  t387 = extract<31:24>(v3744)
  t388 = extract<23:16>(v3744)
  t389 = extract<15:8>(v3744)
  t390 = extract<31:0>(v3924)
  t391 = extract<63:56>(v3813)
  t392 = extract<55:48>(v3813)
  t393 = extract<47:40>(v3813)
  t394 = extract<39:32>(v3813)
  t395 = extract<31:24>(v3813)
  t396 = extract<23:16>(v3813)
  t397 = extract<15:8>(v3813)
  t398 = (v3978 - v3985)
  t399 = extract<31:0>(v4021)
  t400 = (v4060 - v4067)
  t401 = ((((v3888 == 1) ? 0x1 : 0x0) & ((v4082 == 1) ? 0x1 : 0x0)) & 0x1)
  t402 = zext<?>(v4196)
  t403 = (v4197 & extract<31:0>(v4002))
  t404 = (v4200 | 0x1)
  t405 = ((((v3618 == 1) ? 0x1 : 0x0) & ((v3712 == 1) ? 0x1 : 0x0)) & 0x1)
  t406 = zext<?>(v4232)
  t407 = (v4233 & extract<31:0>(v3524))
  t408 = (v4236 | v4208)
  t409 = extract<63:56>(v4245)
  t410 = extract<55:48>(v4245)
  t411 = extract<47:40>(v4245)
  t412 = extract<39:32>(v4245)
  t413 = extract<31:24>(v4244)
  t414 = extract<23:16>(v4244)
  t415 = extract<15:8>(v4244)
  t416 = extract<63:56>(v4286)
  t417 = extract<55:48>(v4286)
  t418 = extract<47:40>(v4286)
  t419 = extract<39:32>(v4286)
  t420 = extract<31:24>(v4286)
  t421 = extract<23:16>(v4286)
  t422 = extract<15:8>(v4286)
  t423 = extract<63:56>(v4309)
  t424 = extract<55:48>(v4309)
  t425 = extract<47:40>(v4309)
  t426 = extract<39:32>(v4309)
  t427 = extract<31:24>(v4309)
  t428 = extract<23:16>(v4309)
  t429 = extract<15:8>(v4309)
  t430 = extract<63:56>(v4356)
  t431 = extract<55:48>(v4356)
  t432 = extract<47:40>(v4356)
  t433 = extract<39:32>(v4356)
  t434 = extract<31:24>(v4356)
  t435 = extract<23:16>(v4356)
  t436 = extract<15:8>(v4356)
  t437 = extract<63:56>(v4369)
  t438 = extract<55:48>(v4369)
  t439 = extract<47:40>(v4369)
  t440 = extract<39:32>(v4369)
  t441 = extract<31:24>(v4369)
  t442 = extract<23:16>(v4369)
  t443 = extract<15:8>(v4369)
  t444 = extract<63:56>(v4382)
  t445 = extract<55:48>(v4382)
  t446 = extract<47:40>(v4382)
  t447 = extract<39:32>(v4382)
  t448 = extract<31:24>(v4382)
  t449 = extract<23:16>(v4382)
  t450 = extract<15:8>(v4382)
  t451 = extract<63:56>(v4395)
  t452 = extract<55:48>(v4395)
  t453 = extract<47:40>(v4395)
  t454 = extract<39:32>(v4395)
  t455 = extract<31:24>(v4395)
  t456 = extract<23:16>(v4395)
  t457 = extract<15:8>(v4395)
  t458 = extract<31:0>(v5170)
  t459 = extract<31:0>(v5197)
  t460 = ((((v3511 == 1) ? 0x1 : 0x0) & ((v3618 == 1) ? 0x1 : 0x0)) & 0x1)
  t461 = zext<?>(v5227)
  t462 = (extract<31:0>(v5231) & v5228)
  t463 = extract<63:56>(v5234)
  t464 = extract<55:48>(v5234)
  t465 = extract<47:40>(v5234)
  t466 = extract<39:32>(v5234)
  t467 = extract<31:24>(v5233)
  t468 = extract<23:16>(v5233)
  t469 = extract<15:8>(v5233)
  t470 = extract<63:56>(v5263)
  t471 = extract<55:48>(v5263)
  t472 = extract<47:40>(v5263)
  t473 = extract<39:32>(v5263)
  t474 = extract<31:24>(v5263)
  t475 = extract<23:16>(v5263)
  t476 = extract<15:8>(v5263)
  t477 = ((((v4000 == 1) ? 0x1 : 0x0) & ((v3888 == 1) ? 0x1 : 0x0)) & 0x1)
  t478 = zext<?>(v5490)
  t479 = (extract<31:0>(v5494) & v5491)
  t480 = extract<31:0>(v5521)
  t481 = extract<63:56>(v5560)
  t482 = extract<55:48>(v5560)
  t483 = extract<47:40>(v5560)
  t484 = extract<39:32>(v5560)
  t485 = extract<31:24>(v5560)
  t486 = extract<23:16>(v5560)
  t487 = extract<15:8>(v5560)
  t488 = extract<63:56>(v5497)
  t489 = extract<55:48>(v5497)
  t490 = extract<47:40>(v5497)
  t491 = extract<39:32>(v5497)
  t492 = extract<31:24>(v5496)
  t493 = extract<23:16>(v5496)
  t494 = extract<15:8>(v5496)
  t495 = extract<63:56>(v5722)
  t496 = extract<55:48>(v5722)
  t497 = extract<47:40>(v5722)
  t498 = extract<39:32>(v5722)
  t499 = extract<31:24>(v5722)
  t500 = extract<23:16>(v5722)
  t501 = extract<15:8>(v5722)
  t502 = extract<63:56>(v5936)
  t503 = extract<55:48>(v5936)
  t504 = extract<47:40>(v5936)
  t505 = extract<39:32>(v5936)
  t506 = extract<31:24>(v5936)
  t507 = extract<23:16>(v5936)
  t508 = extract<15:8>(v5936)
  t509 = extract<63:56>(v5966)
  t510 = extract<55:48>(v5966)
  t511 = extract<47:40>(v5966)
  t512 = extract<39:32>(v5966)
  t513 = extract<31:24>(v5966)
  t514 = extract<23:16>(v5966)
  t515 = extract<15:8>(v5966)
  t516 = extract<31:0>(v6910)
  t517 = (extract<31:0>(v7012) + zext<?>(v7021))
  t518 = extract<63:56>(v7354)
  t519 = extract<55:48>(v7354)
  t520 = extract<47:40>(v7354)
  t521 = extract<39:32>(v7354)
  t522 = extract<31:24>(v7354)
  t523 = extract<23:16>(v7354)
  t524 = extract<15:8>(v7354)
  t525 = extract<63:56>(v7367)
  t526 = extract<55:48>(v7367)
  t527 = extract<47:40>(v7367)
  t528 = extract<39:32>(v7367)
  t529 = extract<31:24>(v7367)
  t530 = extract<23:16>(v7367)
  t531 = extract<15:8>(v7367)
  t532 = extract<63:56>(v7142)
  t533 = extract<55:48>(v7142)
  t534 = extract<47:40>(v7142)
  t535 = extract<39:32>(v7142)
  t536 = extract<31:24>(v7142)
  t537 = extract<23:16>(v7142)
  t538 = extract<15:8>(v7142)
  t539 = extract<63:56>(v7210)
  t540 = extract<55:48>(v7210)
  t541 = extract<47:40>(v7210)
  t542 = extract<39:32>(v7210)
  t543 = extract<31:24>(v7210)
  t544 = extract<23:16>(v7210)
  t545 = extract<15:8>(v7210)
  t546 = extract<63:56>(v7266)
  t547 = extract<55:48>(v7266)
  t548 = extract<47:40>(v7266)
  t549 = extract<39:32>(v7266)
  t550 = extract<31:24>(v7266)
  t551 = extract<23:16>(v7266)
  t552 = extract<15:8>(v7266)
  t553 = (((v7350 == 0) ? 0x1 : 0x0) & 0x50)
  t554 = zext<?>(v7451)
  t555 = extract<63:56>(v7766)
  t556 = extract<55:48>(v7766)
  t557 = extract<47:40>(v7766)
  t558 = extract<39:32>(v7766)
  t559 = extract<31:24>(v7766)
  t560 = extract<23:16>(v7766)
  t561 = extract<15:8>(v7766)
  t562 = extract<63:56>(v7809)
  t563 = extract<55:48>(v7809)
  t564 = extract<47:40>(v7809)
  t565 = extract<39:32>(v7809)
  t566 = extract<31:24>(v7809)
  t567 = extract<23:16>(v7809)
  t568 = extract<15:8>(v7809)
  t569 = extract<63:56>(v7849)
  t570 = extract<55:48>(v7849)
  t571 = extract<47:40>(v7849)
  t572 = extract<39:32>(v7849)
  t573 = extract<31:24>(v7849)
  t574 = extract<23:16>(v7849)
  t575 = extract<15:8>(v7849)
  t576 = concat(v7818, v7819, v7820, v7821, v7822, v7823, v7824, v7825, v7775, v7776, v7777, v7778, v7779, v7780, v7781, v7782)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811caa02: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181291e35: mov rbp, rsp
    rbp = v2770;

    // 0x181291e3f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x181291e4b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x181291e7f: sub rax, rdx
    rax = t1;

    // 0x181291e86: sub rax, rdi
    rax = t2;

    // 0x181291e93: add rcx, rax
    rcx = t3;

    // 0x181291e96: imul rcx, r8
    rcx = v2877;

    // 0x181291e9a: add rdi, rdx
    rdi = t4;

    // 0x181291e9d: add rdi, rcx
    rdi = t5;

    // 0x181291eb6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181291ede: mov r8, rcx
    r8 = v2935;

    // 0x181291ee1: mov rsi, rcx
    rsi = v2935;

    // 0x181291ee4: xor r8, rdx
    r8 = v2967;

    // 0x181291eeb: mov rax, r8
    rax = v2980;

    // 0x181291ef5: mov r15, r9
    r15 = v2805;

    // 0x181291efe: mov r9, r8
    r9 = v2980;

    // 0x181291f0b: xor r9, r8
    r9 = v2980;

    // 0x181291f0e: mov r11, r9
    r11 = v3032;

    // 0x181291f1b: mov r9, rsi
    r9 = v2971;

    // 0x181291f1e: xor r9, r8
    r9 = v3041;

    // 0x181291f25: mov rax, r9
    rax = v3052;

    // 0x181291f2c: mov r10, r9
    r10 = v3052;

    // 0x181291f3d: xor r10, r9
    r10 = v3052;

    // 0x181291f66: mov r9, rsi
    r9 = v2971;

    // 0x181291f70: xor r9, rdx
    r9 = v3133;

    // 0x181291f77: mov rax, r9
    rax = v3155;

    // 0x181291f7e: mov r10, r9
    r10 = v3155;

    // 0x181291f91: xor r10, r9
    r10 = v3155;

    // 0x181291fbd: mov r9, rsi
    r9 = v2971;

    // 0x181291fc0: xor r9, rdx
    r9 = v3235;

    // 0x181291fc7: mov rax, r9
    rax = v3246;

    // 0x181291fce: mov r10, r9
    r10 = v3246;

    // 0x181291fdb: xor r10, r9
    r10 = v3246;

    // 0x181291ffb: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18129200e: imul rcx, rax
    rcx = t6;

    // 0x18129201c: mov r10, rcx
    r10 = v3342;

    // 0x18129201f: mov rsi, rcx
    rsi = v3342;

    // 0x181292022: xor r10, rdx
    r10 = t7;

    // 0x181292025: imul r10, rdx
    r10 = t8;

    // 0x181292029: mov rax, r10
    rax = v3359;

    // 0x18129202c: shr rax, 0x3c
    rax = t9;

    // 0x18129203b: mov r14, r12
    r14 = v2673;

    // 0x181292045: mov r12, r10
    r12 = v3359;

    // 0x18129204b: shr r12, cl
    r12 = t10;

    // 0x18129204e: mov ecx, eax
    rcx = t11;

    // 0x181292050: shr r12, cl
    r12 = t12;

    // 0x181292053: xor r12, r10
    r12 = t13;

    // 0x181292060: mov r11, rsi
    r11 = v3350;

    // 0x181292063: xor r11, r10
    r11 = t14;

    // 0x181292066: imul r11, r10
    r11 = t15;

    // 0x18129206a: mov rax, r11
    rax = v3441;

    // 0x18129206d: shr rax, 0x3c
    rax = t16;

    // 0x181292071: mov rbx, r11
    rbx = v3441;

    // 0x181292077: shr rbx, cl
    rbx = t17;

    // 0x18129207a: mov ecx, eax
    rcx = t18;

    // 0x18129207c: shr rbx, cl
    rbx = t19;

    // 0x18129207f: imul r12, rdx
    r12 = t20;

    // 0x181292083: xor rbx, r11
    rbx = t21;

    // 0x181292086: imul rbx, r10
    rbx = t22;

    // 0x18129208a: xor rbx, r12
    rbx = t23;

    // 0x181292099: xor rax, rbx
    rax = t24;

    // 0x1812920a3: sete cl
    rcx = t25;

    // 0x1812920b7: mov r10, rsi
    r10 = v3350;

    // 0x1812920ba: xor r10, rdx
    r10 = t26;

    // 0x1812920bd: imul r10, rdx
    r10 = t27;

    // 0x1812920c1: mov rax, r10
    rax = v3555;

    // 0x1812920c4: shr rax, 0x3c
    rax = t28;

    // 0x1812920c8: mov r11, r10
    r11 = v3555;

    // 0x1812920d5: shr r11, cl
    r11 = t29;

    // 0x1812920d8: mov ecx, eax
    rcx = t30;

    // 0x1812920da: shr r11, cl
    r11 = t31;

    // 0x1812920dd: xor r11, r10
    r11 = t32;

    // 0x1812920e0: imul r11, rdx
    r11 = t33;

    // 0x1812920e4: xor r11, r12
    r11 = t34;

    // 0x1812920f1: xor rax, r11
    rax = t35;

    // 0x181292109: mov r10, rsi
    r10 = v3350;

    // 0x18129210c: xor r10, rdx
    r10 = t36;

    // 0x18129210f: imul r10, rdx
    r10 = t37;

    // 0x181292113: mov rax, r10
    rax = v3646;

    // 0x181292116: shr rax, 0x3c
    rax = t38;

    // 0x18129211a: mov r11, r10
    r11 = v3646;

    // 0x181292120: shr r11, cl
    r11 = t39;

    // 0x181292123: mov ecx, eax
    rcx = t40;

    // 0x181292125: shr r11, cl
    r11 = t41;

    // 0x181292128: xor r11, r10
    r11 = t42;

    // 0x18129212b: imul r11, rdx
    r11 = t43;

    // 0x18129212f: xor r11, r12
    r11 = t44;

    // 0x18129213f: xor rcx, r11
    rcx = t45;

    // 0x181292149: sete r8b
    r8 = t46;

    // 0x181292151: mov rax, qword ptr [r14 + 0x120]
    rax = v2058;

    // 0x181292162: mov r11, rax
    r11 = v3738;

    // 0x181292165: mov r10, rax
    r10 = v3738;

    // 0x181292168: xor r11, rdx
    r11 = t47;

    // 0x18129216b: imul r11, rdx
    r11 = t48;

    // 0x18129216f: mov rax, r11
    rax = v3753;

    // 0x181292172: shr rax, 0x3c
    rax = t49;

    // 0x181292179: mov r14, r15
    r14 = v2995;

    // 0x181292182: mov r9, r11
    r9 = v3753;

    // 0x181292187: shr r9, cl
    r9 = t50;

    // 0x18129218a: mov ecx, eax
    rcx = t51;

    // 0x18129218c: shr r9, cl
    r9 = t52;

    // 0x18129218f: xor r9, r11
    r9 = t53;

    // 0x181292192: imul r9, rdx
    r9 = t54;

    // 0x1812921a0: mov r11, r10
    r11 = v3744;

    // 0x1812921a3: xor r11, rdx
    r11 = t55;

    // 0x1812921a6: imul r11, rdx
    r11 = t56;

    // 0x1812921aa: mov rax, r11
    rax = v3828;

    // 0x1812921ad: shr rax, 0x3c
    rax = t57;

    // 0x1812921b1: mov r15, r11
    r15 = v3828;

    // 0x1812921b6: shr r15, cl
    r15 = t58;

    // 0x1812921b9: mov ecx, eax
    rcx = t59;

    // 0x1812921bb: shr r15, cl
    r15 = t60;

    // 0x1812921be: xor r15, r11
    r15 = t61;

    // 0x1812921c1: imul r15, rdx
    r15 = t62;

    // 0x1812921c5: xor r15, r9
    r15 = t63;

    // 0x1812921d5: sete sil
    rsi = t64;

    // 0x1812921e7: mov r11, r10
    r11 = v3744;

    // 0x1812921f1: xor r11, rdx
    r11 = t65;

    // 0x1812921f4: imul r11, rdx
    r11 = t66;

    // 0x1812921f8: mov rax, r11
    rax = v3918;

    // 0x1812921fb: shr rax, 0x3c
    rax = t67;

    // 0x1812921ff: mov r13, r11
    r13 = v3918;

    // 0x18129220a: shr r13, cl
    r13 = t68;

    // 0x18129220d: mov ecx, eax
    rcx = t69;

    // 0x18129220f: shr r13, cl
    r13 = t70;

    // 0x181292212: xor r13, r11
    r13 = t71;

    // 0x181292215: imul r13, rdx
    r13 = t72;

    // 0x181292220: xor r13, r9
    r13 = t73;

    // 0x181292233: sete r15b
    r15 = t74;

    // 0x181292241: mov r11, r10
    r11 = v3744;

    // 0x181292244: xor r11, rdx
    r11 = t75;

    // 0x181292247: imul r11, rdx
    r11 = t76;

    // 0x18129224b: mov rax, r11
    rax = v4015;

    // 0x18129224e: shr rax, 0x3c
    rax = t77;

    // 0x181292252: mov r13, r11
    r13 = v4015;

    // 0x181292257: shr r13, cl
    r13 = t78;

    // 0x18129225a: mov ecx, eax
    rcx = t79;

    // 0x18129225c: shr r13, cl
    r13 = t80;

    // 0x18129225f: xor r13, r11
    r13 = t81;

    // 0x181292262: imul r13, rdx
    r13 = t82;

    // 0x181292266: xor r13, r9
    r13 = t83;

    // 0x181292278: sete cl
    rcx = t84;

    // 0x18129227b: mov rdx, rcx
    rdx = v4084;

    // 0x18129228b: mov r9, qword ptr [rbp - 0x30]
    r9 = v2954;

    // 0x181292292: mov r11, qword ptr [rbp - 0x38]
    r11 = v2922;

    // 0x18129229e: mov r10, qword ptr [rbp - 0x28]
    r10 = v2833;

    // 0x1812922a7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3314;

    // 0x1812922b1: mov r13, r10
    r13 = v4130;

    // 0x1812922bc: and sil, dl
    rsi = t85;

    // 0x1812922bf: and sil, r9b
    rsi = t86;

    // 0x1812922c2: mov r10, r9
    r10 = v4108;

    // 0x1812922c5: movzx edx, sil
    rdx = t87;

    // 0x1812922c9: and edx, r15d
    rdx = t88;

    // 0x1812922cc: or edx, ecx
    rdx = t89;

    // 0x1812922ce: mov cl, byte ptr [rbp - 0x48]
    rcx = t90;

    // 0x1812922d1: and cl, r8b
    rcx = t91;

    // 0x1812922d4: and cl, r11b
    rcx = t92;

    // 0x1812922d7: movzx eax, cl
    rax = t93;

    // 0x1812922da: and eax, dword ptr [rbp - 0x10]
    rax = t94;

    // 0x1812922dd: or eax, edx
    rax = t95;

    // 0x1812922f0: imul rcx, rax
    rcx = t96;

    // 0x1812922fe: mul rdx
    rax = t97;
    rdx = t98;

    // 0x181292301: add rdx, rcx
    rdx = t99;

    // 0x18129230e: add rax, rcx
    rax = t100;

    // 0x181292311: mov r9, rax
    r9 = v4286;

    // 0x181292325: adc rax, rdx
    rax = t101;

    // 0x18129232f: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2673;

    // 0x181292336: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x181292340: mov rax, qword ptr [r8 + 0x50]
    rax = v2234;

    // 0x18129234b: mov rax, qword ptr [r8 + 0x80]
    rax = v2049;

    // 0x181292359: mov rax, qword ptr [r8 + 0xa0]
    rax = v2055;

    // 0x181292367: mov rax, qword ptr [r8 + 0xb8]
    rax = v2054;

    // 0x181292372: mov rax, qword ptr [r8 + 0x138]
    rax = v2053;

    // 0x18129239c: mov rcx, qword ptr [r8 + 0x178]
    rcx = v2057;

    // 0x1812923d6: mov r8, r14
    r8 = v3768;

    // 0x1812923dc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2848;

    // 0x1812923e0: sub rsi, rdi
    rsi = t102;

    // 0x1812923ed: add rax, rsi
    rax = t103;

    // 0x1812923fb: mov rdx, rax
    rdx = v4489;

    // 0x1812923fe: imul rdx, r13
    rdx = v4512;

    // 0x181292402: mov r14, r13
    r14 = v4162;

    // 0x181292423: mov r9, r8
    r9 = v4468;

    // 0x18129242a: mov r8, qword ptr [rbp - 0x60]
    r8 = v2792;

    // 0x18129242e: sub rcx, r8
    rcx = t104;

    // 0x181292431: add rcx, rsi
    rcx = t105;

    // 0x181292434: sub rcx, rdi
    rcx = t106;

    // 0x181292437: sub rcx, rdx
    rcx = t107;

    // 0x181292444: add rsi, rcx
    rsi = t108;

    // 0x181292447: add rdi, r8
    rdi = t109;

    // 0x18129244a: sub rax, rdx
    rax = t110;

    // 0x18129244d: add rdi, rdx
    rdi = t111;

    // 0x181292450: imul rsi, r11
    rsi = v4592;

    // 0x181292454: sub rax, rsi
    rax = t112;

    // 0x181292457: add rdi, rsi
    rdi = t113;

    // 0x18129245a: imul rax, r10
    rax = v4628;

    // 0x18129245e: add rdi, rax
    rdi = t114;

    // 0x18129246b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2971;

    // 0x181292472: mov r13, r10
    r13 = v4658;

    // 0x181292475: xor r13, r11
    r13 = v4656;

    // 0x18129247c: mov rdx, r13
    rdx = v4669;

    // 0x18129248a: mov rsi, r13
    rsi = v4669;

    // 0x1812924b3: mov rdx, r10
    rdx = v4658;

    // 0x1812924b6: xor rdx, r9
    rdx = v4734;

    // 0x1812924bd: mov r8, rdx
    r8 = v4745;

    // 0x1812924c4: mov rdi, rdx
    rdi = v4745;

    // 0x1812924ed: mov r9, r10
    r9 = v4658;

    // 0x1812924f0: xor r9, r8
    r9 = v4807;

    // 0x1812924f7: mov rdx, r9
    rdx = v4818;

    // 0x1812924fe: mov r11, r9
    r11 = v4818;

    // 0x181292518: mov rdx, rcx
    rdx = v4853;

    // 0x18129254a: mov rcx, r8
    rcx = v4893;

    // 0x18129255e: mov r9, r10
    r9 = v4658;

    // 0x181292561: xor r9, r8
    r9 = v4947;

    // 0x181292568: mov rdx, r9
    rdx = v4958;

    // 0x18129256f: mov r11, r9
    r11 = v4958;

    // 0x1812925ba: mov rdi, r10
    rdi = v4658;

    // 0x1812925bd: xor rdi, rsi
    rdi = v5063;

    // 0x1812925c4: mov rax, rdi
    rax = v5074;

    // 0x1812925cb: mov r10, rdi
    r10 = v5074;

    // 0x1812925dc: mov r13, qword ptr [rbp - 0x20]
    r13 = v3314;

    // 0x1812925e7: xor r10, rdi
    r10 = v5074;

    // 0x1812925f5: mov r11, r10
    r11 = v5138;

    // 0x1812925ff: mov eax, dword ptr [rbp - 0x10]
    rax = t115;

    // 0x181292602: and al, byte ptr [rbp - 0x48]
    rax = t116;

    // 0x181292605: mov r8, qword ptr [rbp - 0x38]
    r8 = v2922;

    // 0x181292609: and al, r8b
    rax = t117;

    // 0x18129260c: mov edi, eax
    rdi = t118;

    // 0x181292618: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3350;

    // 0x18129261c: xor rcx, rdx
    rcx = t119;

    // 0x18129261f: imul rcx, rdx
    rcx = t120;

    // 0x181292623: mov rax, rcx
    rax = v5191;

    // 0x181292626: shr rax, 0x3c
    rax = t121;

    // 0x18129262a: mov rsi, rcx
    rsi = v5191;

    // 0x18129262d: mov r10, rcx
    r10 = v5191;

    // 0x181292630: mov cl, byte ptr [rbp - 0xa0]
    rcx = t122;

    // 0x181292636: shr rsi, cl
    rsi = t123;

    // 0x181292639: mov ecx, eax
    rcx = t124;

    // 0x18129263b: shr rsi, cl
    rsi = t125;

    // 0x18129263e: movzx eax, dil
    rax = t126;

    // 0x181292642: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3725;

    // 0x181292646: and ecx, eax
    rcx = t127;

    // 0x18129264c: xor rsi, r10
    rsi = t128;

    // 0x18129264f: imul rsi, rdx
    rsi = t129;

    // 0x181292653: xor rsi, r12
    rsi = t130;

    // 0x181292656: mov rbx, rsi
    rbx = v5263;

    // 0x181292663: mov rdi, r9
    rdi = v5038;

    // 0x181292666: or rdi, qword ptr [rbp - 0x60]
    rdi = v4911;

    // 0x181292671: mov r10, qword ptr [rbp - 0x68]
    r10 = v4468;

    // 0x181292694: add r8, rdi
    r8 = v5333;

    // 0x181292697: imul r8, rsi
    r8 = v5335;

    // 0x1812926b5: sub rdi, rsi
    rdi = v5347;

    // 0x1812926cc: imul r11, rax
    r11 = v5394;

    // 0x1812926d0: lea rax, [rdi + rbx]
    rax = t131;

    // 0x1812926d4: sub rax, r11
    rax = t132;

    // 0x1812926e1: add r14, rax
    r14 = t133;

    // 0x1812926e4: imul r14, rcx
    r14 = t134;

    // 0x1812926e8: lea rbx, [r11 + r14]
    rbx = t135;

    // 0x1812926ec: mov rax, rdi
    rax = v5384;

    // 0x1812926ef: sub rax, rbx
    rax = t136;

    // 0x1812926fc: add r9, rax
    r9 = t137;

    // 0x1812926ff: and r15b, byte ptr [rbp - 1]
    r15 = t138;

    // 0x181292706: mov rax, qword ptr [rbp - 0x30]
    rax = v2954;

    // 0x18129270d: and r15b, al
    r15 = t139;

    // 0x181292710: movzx eax, r15b
    rax = t140;

    // 0x181292714: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4084;

    // 0x18129271b: and r13d, eax
    r13 = t141;

    // 0x181292728: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3744;

    // 0x18129272f: xor rdx, r10
    rdx = t142;

    // 0x181292732: imul rdx, r10
    rdx = t143;

    // 0x181292736: mov rax, rdx
    rax = v5515;

    // 0x181292739: shr rax, 0x3c
    rax = t144;

    // 0x18129273d: mov r15, rdx
    r15 = v5515;

    // 0x181292740: mov cl, byte ptr [rbp - 0x98]
    rcx = t145;

    // 0x181292746: shr r15, cl
    r15 = t146;

    // 0x181292749: mov ecx, eax
    rcx = t147;

    // 0x18129274b: shr r15, cl
    r15 = t148;

    // 0x18129274e: xor r15, rdx
    r15 = t149;

    // 0x181292751: imul r15, r10
    r15 = t150;

    // 0x181292755: xor r15, qword ptr [rbp - 0x88]
    r15 = t151;

    // 0x181292763: add rdi, r15
    rdi = t152;

    // 0x181292766: sub rdi, r11
    rdi = t153;

    // 0x181292769: sub rdi, r14
    rdi = t154;

    // 0x181292770: imul r9, rax
    r9 = v5457;

    // 0x181292774: mov r11, rax
    r11 = v5602;

    // 0x18129277e: sub rdi, r9
    rdi = t155;

    // 0x18129278b: add rax, rdi
    rax = t156;

    // 0x1812927a0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5287;

    // 0x1812927a8: add rcx, qword ptr [rbp - 0xd8]
    rcx = v4330;

    // 0x1812927b2: add rcx, rsi
    rcx = v5665;

    // 0x1812927b5: add rcx, rbx
    rcx = t157;

    // 0x1812927b8: add rcx, r9
    rcx = t158;

    // 0x1812927c5: add rdx, rcx
    rdx = t159;

    // 0x1812927c8: imul rax, r13
    rax = t160;

    // 0x1812927d3: add rdx, rax
    rdx = t161;

    // 0x1812927da: mov rax, qword ptr [rbp - 0x68]
    rax = v4468;

    // 0x1812927e7: mov r8, qword ptr [rbp - 0x58]
    r8 = v4721;

    // 0x1812927eb: mov rax, r8
    rax = v5763;

    // 0x1812927f1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3327;

    // 0x1812927f5: sub rax, rsi
    rax = t162;

    // 0x181292806: imul rcx, rsi
    rcx = t163;

    // 0x18129280a: sub rcx, rax
    rcx = v5790;

    // 0x18129280d: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5794;

    // 0x181292812: add rcx, rax
    rcx = v5802;

    // 0x181292815: mov rax, rcx
    rax = v5806;

    // 0x181292818: mov rdi, rcx
    rdi = v5806;

    // 0x18129281b: neg rax
    rax = t164;

    // 0x18129281e: mov rcx, rax
    rcx = v5818;

    // 0x181292821: sub rax, rsi
    rax = t165;

    // 0x181292824: add rax, qword ptr [rbp - 0x80]
    rax = t166;

    // 0x18129282d: sub rax, rcx
    rax = v5836;

    // 0x181292830: imul rax, qword ptr [rbp - 0x18]
    rax = v5848;

    // 0x18129283f: imul rdx, rsi
    rdx = t167;

    // 0x181292843: sub rdx, rdi
    rdx = t168;

    // 0x181292846: sub rdx, rcx
    rdx = v5866;

    // 0x181292849: add rcx, rax
    rcx = v5856;

    // 0x18129284c: sub rdx, rax
    rdx = t169;

    // 0x18129284f: lea rax, [rdi + rsi]
    rax = t170;

    // 0x181292853: add rax, rcx
    rax = t171;

    // 0x181292856: add rdi, rcx
    rdi = t172;

    // 0x181292859: imul rdx, qword ptr [rbp - 0x70]
    rdx = t173;

    // 0x18129285e: add rax, rdx
    rax = t174;

    // 0x181292861: add rdi, rdx
    rdi = t175;

    // 0x181292864: or r13, r11
    r13 = t176;

    // 0x18129286e: neg rdi
    rdi = t177;

    // 0x181292871: imul rdi, r13
    rdi = t178;

    // 0x181292875: add rdi, rax
    rdi = t179;

    // 0x18129287f: mov rdx, r8
    rdx = v5763;

    // 0x18129288f: mov r10, r8
    r10 = v5763;

    // 0x1812928c5: mov r14, r10
    r14 = v6008;

    // 0x181292931: or r8, rax
    r8 = v6096;

    // 0x181292939: mov r11, r10
    r11 = v6008;

    // 0x181292a0d: or rbx, rcx
    rbx = v6612;

    // 0x181292a8c: btr rbx, 0x3f
    rbx = v6619;

    // 0x181292a91: or rbx, rax
    rbx = v6826;

    // 0x181292a94: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5018;

    // 0x181292aa2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5109;

    // 0x181292aa6: mov r13, qword ptr [rbp - 0x10]
    r13 = v5309;

    // 0x181292aaa: or rcx, r13
    rcx = v6854;

    // 0x181292aad: mov rax, qword ptr [rbp - 0x60]
    rax = v4911;

    // 0x181292ad5: mov r14, qword ptr [rbp - 0x108]
    r14 = v4369;

    // 0x181292adc: imul rsi, r14
    rsi = t180;

    // 0x181292ae0: mov edx, esi
    rdx = t181;

    // 0x181292ae2: mov r12, qword ptr [rbp - 0x58]
    r12 = v4721;

    // 0x181292ae9: add rdx, rdx
    rdx = v6919;

    // 0x181292aec: lea rdi, [r12 + rsi]
    rdi = v6910;

    // 0x181292af0: mov r8, rdi
    r8 = v6934;

    // 0x181292af3: sub rdi, rdx
    rdi = v6934;

    // 0x181292af6: mov r9, r12
    r9 = v6917;

    // 0x181292afd: mov rdx, rsi
    rdx = v6910;

    // 0x181292b00: shr rsi, 0x20
    rsi = t182;

    // 0x181292b07: mov r15, qword ptr [rbp - 0x110]
    r15 = v4356;

    // 0x181292b0e: sub r15, rbx
    r15 = v6971;

    // 0x181292b11: imul rax, r15
    rax = v6973;

    // 0x181292b1f: mov r10, r12
    r10 = v6917;

    // 0x181292b25: and r8, r9
    r8 = t183;

    // 0x181292b28: mov r11, r12
    r11 = v6917;

    // 0x181292b2f: shr rdx, 0x21
    rdx = t184;

    // 0x181292b36: adc edx, r11d
    rdx = t185;

    // 0x181292b39: and rdi, r9
    rdi = t186;

    // 0x181292b3f: sbb edx, esi
    rdx = t185;

    // 0x181292b41: shl rdx, 0x21
    rdx = t187;

    // 0x181292b45: or rdx, rdi
    rdx = t188;

    // 0x181292b48: mov rsi, rdx
    rsi = v7066;

    // 0x181292b4b: sub rsi, rbx
    rsi = v7073;

    // 0x181292b4e: lea rdi, [rax + rbx]
    rdi = v6981;

    // 0x181292b52: sub rsi, rax
    rsi = t189;

    // 0x181292b55: mov r8, r15
    r8 = v6973;

    // 0x181292b5b: mov r10, qword ptr [rbp - 0x18]
    r10 = v5402;

    // 0x181292b5f: imul rsi, r10
    rsi = v7085;

    // 0x181292b63: add rdi, rsi
    rdi = t190;

    // 0x181292b66: sub r8, rsi
    r8 = t191;

    // 0x181292b69: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5936;

    // 0x181292b70: mov rax, rsi
    rax = v7125;

    // 0x181292b73: mov r9, qword ptr [rbp - 0x70]
    r9 = v5234;

    // 0x181292b77: or rax, r9
    rax = t192;

    // 0x181292b7a: imul r8, rax
    r8 = t193;

    // 0x181292b7e: add r8, rdi
    r8 = t194;

    // 0x181292b81: mov rax, r14
    rax = v6908;

    // 0x181292b84: sub rdx, r14
    rdx = t195;

    // 0x181292b87: imul rdx, r10
    rdx = v7152;

    // 0x181292b8b: imul rcx, r14
    rcx = t196;

    // 0x181292b8f: sub rcx, rdx
    rcx = t197;

    // 0x181292b92: imul rcx, r9
    rcx = t198;

    // 0x181292b96: add rcx, rdx
    rcx = t199;

    // 0x181292b99: add rax, rcx
    rax = t200;

    // 0x181292b9c: neg rcx
    rcx = t201;

    // 0x181292b9f: mov r14, rsi
    r14 = v7125;

    // 0x181292ba2: imul rcx, rsi
    rcx = t202;

    // 0x181292ba6: add rcx, rax
    rcx = t203;

    // 0x181292ba9: mov rax, qword ptr [rbp - 0x118]
    rax = v4395;

    // 0x181292bb0: sub rax, r12
    rax = v7218;

    // 0x181292bb3: mov rsi, r10
    rsi = v7103;

    // 0x181292bb9: or rsi, r14
    rsi = t204;

    // 0x181292bbc: mov r15, qword ptr [rbp - 0x20]
    r15 = v5109;

    // 0x181292bc0: or rsi, r15
    rsi = v7237;

    // 0x181292bc3: or rsi, r9
    rsi = t205;

    // 0x181292bc6: mov r13, r9
    r13 = v7129;

    // 0x181292bc9: imul rsi, rax
    rsi = t206;

    // 0x181292bcd: add rsi, r12
    rsi = v7262;

    // 0x181292bd0: mov r11, qword ptr [rbp - 0x120]
    r11 = v4453;

    // 0x181292bd7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4421;

    // 0x181292bde: sub rdx, r11
    rdx = v7276;

    // 0x181292be1: mov r10, qword ptr [rbp - 0x130]
    r10 = v4408;

    // 0x181292be8: sbb r10, 0
    r10 = v7286;

    // 0x181292bec: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4245;

    // 0x181292bf3: mov rax, rdi
    rax = v7296;

    // 0x181292bfd: add rax, r11
    rax = v7274;

    // 0x181292c03: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3707;

    // 0x181292c0a: or rdi, qword ptr [rbp - 0x178]
    rdi = t207;

    // 0x181292c14: mov r9, qword ptr [rbp - 0x68]
    r9 = v5743;

    // 0x181292c1b: or rdi, qword ptr [rbp - 0x170]
    rdi = t208;

    // 0x181292c22: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x181292c29: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5722;

    // 0x181292c31: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5966;

    // 0x181292c65: setne al
    rax = t209;

    // 0x181292c68: or al, bl
    rax = t209;

    // 0x181292c6a: and al, r9b
    rax = t210;

    // 0x181292c6d: movzx eax, al
    rax = t211;

    // 0x181292c70: or rax, r14
    rax = t212;

    // 0x181292c7d: imul rcx, rax
    rcx = t213;

    // 0x181292c8b: add rax, rcx
    rax = t214;

    // 0x181292c9e: mov r8, qword ptr [rbp - 0x150]
    r8 = v4438;

    // 0x181292ca5: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4309;

    // 0x181292cb0: mov rax, qword ptr [rbp - 0x140]
    rax = v4286;

    // 0x181292cba: add rdx, rcx
    rdx = v7497;

    // 0x181292cbd: add rdx, qword ptr [rbp - 0x148]
    rdx = v4497;

    // 0x181292cd4: mov r9, qword ptr [rbp - 0x40]
    r9 = v5287;

    // 0x181292cdf: mov rsi, rcx
    rsi = v7548;

    // 0x181292ce2: mov r10, qword ptr [rbp - 0x160]
    r10 = v4343;

    // 0x181292cf9: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5309;

    // 0x181292cfd: imul rax, rbx
    rax = v7566;

    // 0x181292d01: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5138;

    // 0x181292d0e: mov rdi, rdx
    rdi = v7590;

    // 0x181292d1e: add rsi, qword ptr [rbp - 0xa8]
    rsi = t215;

    // 0x181292d29: sub rsi, rax
    rsi = t216;

    // 0x181292d2c: sub rsi, rdx
    rsi = v7622;

    // 0x181292d39: add rdi, rsi
    rdi = t217;

    // 0x181292d42: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4330;

    // 0x181292d50: add rcx, r8
    rcx = v7662;

    // 0x181292d53: imul rdi, r13
    rdi = t218;

    // 0x181292d57: sub rcx, rdx
    rcx = v7670;

    // 0x181292d5a: sub rcx, rdi
    rcx = t219;

    // 0x181292d67: add r8, rcx
    r8 = t220;

    // 0x181292d6a: imul r8, r14
    r8 = t221;

    // 0x181292d75: add rcx, rsi
    rcx = v7660;

    // 0x181292d7b: add rcx, rdx
    rcx = v7724;

    // 0x181292d7e: add rcx, rdi
    rcx = t222;

    // 0x181292d81: add rcx, r8
    rcx = t223;

    // 0x181292d8e: add rcx, rax
    rcx = t224;

    // 0x181292d91: add rcx, 0xa5e7
    rcx = t225;

    // 0x181292db0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5497;

    // 0x181292db7: imul rcx, r14
    rcx = t226;

    // 0x181292dbb: add rsi, rcx
    rsi = t227;

    // 0x181292ddf: add rax, qword ptr [rbp - 0xb0]
    rax = t228;

    // 0x181292e00: imul r11, r9
    r11 = 0x0;

    // 0x181292e1c: lea rcx, [r9 + rax]
    rcx = v7890;

    // 0x181292e20: imul rcx, rbx
    rcx = v7892;

    // 0x181292e34: imul rdx, r15
    rdx = 0x0;

    // 0x181292e38: sub r9, rdx
    r9 = v7898;

    // 0x181292e48: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7930;

    // 0x181292e53: imul rax, r13
    rax = t229;

    // 0x181292e57: sub r9, rax
    r9 = t230;

    // 0x181292e64: add rdi, r9
    rdi = t231;

    // 0x181292e67: imul rdi, qword ptr [rbp - 0xa0]
    rdi = v7972;

    // 0x181292e6f: sub r9, rdi
    r9 = t232;

    // 0x181292e7c: add r8, r9
    r8 = t233;

    // 0x181292e7f: imul r8, r14
    r8 = t234;

    // 0x181292e83: mov r9, r11
    r9 = v7880;

    // 0x181292e86: add r9, r10
    r9 = v7554;

    // 0x181292e8c: add r9, rdx
    r9 = v8016;

    // 0x181292e92: add r9, rax
    r9 = t235;

    // 0x181292e95: add r9, rdi
    r9 = t236;

    // 0x181292e98: add r9, r8
    r9 = t237;

    // 0x181292ea5: add rax, r9
    rax = t238;

    // 0x181292ea8: add rax, qword ptr [rbp - 0x48]
    rax = t239;

    // 0x181292eb3: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803c62e7: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v7809;

    // 0x1803c62ef: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t240;

    // 0x1803d4f4b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x1803d4f50;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee7f = t248;
    *(uint8_t*)0x7fff001fee7e = t249;
    *(uint8_t*)0x7fff001fee7d = t250;
    *(uint8_t*)0x7fff001fee7c = t251;
    *(uint8_t*)0x7fff001fee7b = t252;
    *(uint8_t*)0x7fff001fee7a = t253;
    *(uint8_t*)0x7fff001fee79 = t254;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001feebf = t262;
    *(uint8_t*)0x7fff001feebe = t263;
    *(uint8_t*)0x7fff001feebd = t264;
    *(uint8_t*)0x7fff001feebc = t265;
    *(uint8_t*)0x7fff001feebb = t266;
    *(uint8_t*)0x7fff001feeba = t267;
    *(uint8_t*)0x7fff001feeb9 = t268;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t269;
    *(uint8_t*)0x7fff001feec6 = t270;
    *(uint8_t*)0x7fff001feec5 = t271;
    *(uint8_t*)0x7fff001feec4 = t272;
    *(uint8_t*)0x7fff001feec3 = t273;
    *(uint8_t*)0x7fff001feec2 = t274;
    *(uint8_t*)0x7fff001feec1 = t275;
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
    *(uint8_t*)0x7fff001feee7 = t276;
    *(uint8_t*)0x7fff001feee6 = t277;
    *(uint8_t*)0x7fff001feee5 = t278;
    *(uint8_t*)0x7fff001feee4 = t279;
    *(uint8_t*)0x7fff001feee3 = t280;
    *(uint8_t*)0x7fff001feee2 = t281;
    *(uint8_t*)0x7fff001feee1 = t282;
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
    *(uint8_t*)0x7fff001feeff = t283;
    *(uint8_t*)0x7fff001feefe = t284;
    *(uint8_t*)0x7fff001feefd = t285;
    *(uint8_t*)0x7fff001feefc = t286;
    *(uint8_t*)0x7fff001feefb = t287;
    *(uint8_t*)0x7fff001feefa = t288;
    *(uint8_t*)0x7fff001feef9 = t289;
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
    *(uint8_t*)0x7fff001fef0f = t290;
    *(uint8_t*)0x7fff001fef0e = t291;
    *(uint8_t*)0x7fff001fef0d = t292;
    *(uint8_t*)0x7fff001fef0c = t293;
    *(uint8_t*)0x7fff001fef0b = t294;
    *(uint8_t*)0x7fff001fef0a = t295;
    *(uint8_t*)0x7fff001fef09 = t296;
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
    *(uint8_t*)0x7fff001fef37 = t297;
    *(uint8_t*)0x7fff001fef36 = t298;
    *(uint8_t*)0x7fff001fef35 = t299;
    *(uint8_t*)0x7fff001fef34 = t300;
    *(uint8_t*)0x7fff001fef33 = t301;
    *(uint8_t*)0x7fff001fef32 = t302;
    *(uint8_t*)0x7fff001fef31 = t303;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef7f = t311;
    *(uint8_t*)0x7fff001fef7e = t312;
    *(uint8_t*)0x7fff001fef7d = t313;
    *(uint8_t*)0x7fff001fef7c = t314;
    *(uint8_t*)0x7fff001fef7b = t315;
    *(uint8_t*)0x7fff001fef7a = t316;
    *(uint8_t*)0x7fff001fef79 = t317;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t318;
    *(uint8_t*)0x7fff001fefbe = t319;
    *(uint8_t*)0x7fff001fefbd = t320;
    *(uint8_t*)0x7fff001fefbc = t321;
    *(uint8_t*)0x7fff001fefbb = t322;
    *(uint8_t*)0x7fff001fefba = t323;
    *(uint8_t*)0x7fff001fefb9 = t324;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d4f5a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811caa13: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811caa24: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181291e34: push rbp
    *(uint8_t*)0x7fff001fee37 = t318;
    *(uint8_t*)0x7fff001fee36 = t319;
    *(uint8_t*)0x7fff001fee35 = t320;
    *(uint8_t*)0x7fff001fee34 = t321;
    *(uint8_t*)0x7fff001fee33 = t322;
    *(uint8_t*)0x7fff001fee32 = t323;
    *(uint8_t*)0x7fff001fee31 = t324;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181291e47: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t325;
    *(uint8_t*)0x7fff001fedd6 = t326;
    *(uint8_t*)0x7fff001fedd5 = t327;
    *(uint8_t*)0x7fff001fedd4 = t328;
    *(uint8_t*)0x7fff001fedd3 = t329;
    *(uint8_t*)0x7fff001fedd2 = t330;
    *(uint8_t*)0x7fff001fedd1 = t331;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x181291e6d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3447ef37db06772a;

    // 0x181291e74: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x181291e82: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t332;
    *(uint8_t*)0x7fff001fedde = t333;
    *(uint8_t*)0x7fff001feddd = t334;
    *(uint8_t*)0x7fff001feddc = t335;
    *(uint8_t*)0x7fff001feddb = t336;
    *(uint8_t*)0x7fff001fedda = t337;
    *(uint8_t*)0x7fff001fedd9 = t338;
    *(uint64_t*)0x7fff001fedd8 = v2848;

    // 0x181291eac: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe51a160683398d0;

    // 0x181291eb2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2922;

    // 0x181291eca: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1465ffcbcff06fa;

    // 0x181291ed0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2954;

    // 0x181291f53: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa6572c3bda40f5a1;

    // 0x181291f59: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181291f69: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2971;

    // 0x181291f9b: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3085;

    // 0x181291fac: cmp r10, rax
    *(bytes<0>*)<sym> = 0x32f69d5616f4184b;

    // 0x181291ff1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8d2f7f94e6e16a5d;

    // 0x181291ff7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3314;

    // 0x181292000: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t339;
    *(uint8_t*)0x7fff001fede6 = t340;
    *(uint8_t*)0x7fff001fede5 = t341;
    *(uint8_t*)0x7fff001fede4 = t342;
    *(uint8_t*)0x7fff001fede3 = t343;
    *(uint8_t*)0x7fff001fede2 = t344;
    *(uint8_t*)0x7fff001fede1 = t345;
    *(uint64_t*)0x7fff001fede0 = v3327;

    // 0x18129203e: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x18129204e: mov ecx, eax
    *(bytes<0>*)<sym> = t346;

    // 0x18129207a: mov ecx, eax
    *(bytes<0>*)<sym> = t347;

    // 0x18129209c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t348;
    *(uint8_t*)0x7fff001fecbe = t349;
    *(uint8_t*)0x7fff001fecbd = t350;
    *(uint8_t*)0x7fff001fecbc = t351;
    *(uint8_t*)0x7fff001fecbb = t352;
    *(uint8_t*)0x7fff001fecba = t353;
    *(uint8_t*)0x7fff001fecb9 = t354;
    *(uint64_t*)0x7fff001fecb8 = v3506;

    // 0x1812920a6: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = t355;

    // 0x1812920b3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t356;
    *(uint8_t*)0x7fff001fedbe = t357;
    *(uint8_t*)0x7fff001fedbd = t358;
    *(uint8_t*)0x7fff001fedbc = t359;
    *(uint8_t*)0x7fff001fedbb = t360;
    *(uint8_t*)0x7fff001fedba = t361;
    *(uint8_t*)0x7fff001fedb9 = t362;
    *(uint64_t*)0x7fff001fedb8 = v3350;

    // 0x1812920d8: mov ecx, eax
    *(bytes<0>*)<sym> = t363;

    // 0x1812920f4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t364;
    *(uint8_t*)0x7fff001fecc6 = t365;
    *(uint8_t*)0x7fff001fecc5 = t366;
    *(uint8_t*)0x7fff001fecc4 = t367;
    *(uint8_t*)0x7fff001fecc3 = t368;
    *(uint8_t*)0x7fff001fecc2 = t369;
    *(uint8_t*)0x7fff001fecc1 = t370;
    *(uint64_t*)0x7fff001fecc0 = v3613;

    // 0x181292123: mov ecx, eax
    *(bytes<0>*)<sym> = t371;

    // 0x181292142: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t372;
    *(uint8_t*)0x7fff001fecce = t373;
    *(uint8_t*)0x7fff001feccd = t374;
    *(uint8_t*)0x7fff001feccc = t375;
    *(uint8_t*)0x7fff001feccb = t376;
    *(uint8_t*)0x7fff001fecca = t377;
    *(uint8_t*)0x7fff001fecc9 = t378;
    *(uint64_t*)0x7fff001fecc8 = v3707;

    // 0x18129214d: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3725;

    // 0x18129218a: mov ecx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x1812921b9: mov ecx, eax
    *(bytes<0>*)<sym> = t380;

    // 0x1812921d2: cmp r15, rax
    *(bytes<0>*)<sym> = t381;

    // 0x1812921d9: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t382;
    *(uint8_t*)0x7fff001fee2f = t382;

    // 0x1812921ea: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t383;
    *(uint8_t*)0x7fff001feda6 = t384;
    *(uint8_t*)0x7fff001feda5 = t385;
    *(uint8_t*)0x7fff001feda4 = t386;
    *(uint8_t*)0x7fff001feda3 = t387;
    *(uint8_t*)0x7fff001feda2 = t388;
    *(uint8_t*)0x7fff001feda1 = t389;
    *(uint64_t*)0x7fff001feda0 = v3744;

    // 0x18129220d: mov ecx, eax
    *(bytes<0>*)<sym> = t390;

    // 0x181292219: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t391;
    *(uint8_t*)0x7fff001fedae = t392;
    *(uint8_t*)0x7fff001fedad = t393;
    *(uint8_t*)0x7fff001fedac = t394;
    *(uint8_t*)0x7fff001fedab = t395;
    *(uint8_t*)0x7fff001fedaa = t396;
    *(uint8_t*)0x7fff001feda9 = t397;
    *(uint64_t*)0x7fff001feda8 = v3813;

    // 0x181292230: cmp r13, rax
    *(bytes<0>*)<sym> = t398;

    // 0x18129225a: mov ecx, eax
    *(bytes<0>*)<sym> = t399;

    // 0x181292275: cmp r13, rax
    *(bytes<0>*)<sym> = t400;

    // 0x18129227e: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4084;

    // 0x1812922c5: movzx edx, sil
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x1812922c9: and edx, r15d
    *(bytes<0>*)<sym> = t403;

    // 0x1812922cc: or edx, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x1812922d7: movzx eax, cl
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x1812922da: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t407;

    // 0x1812922dd: or eax, edx
    *(bytes<0>*)<sym> = t408;

    // 0x1812922df: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t409;
    *(uint8_t*)0x7fff001fecfe = t410;
    *(uint8_t*)0x7fff001fecfd = t411;
    *(uint8_t*)0x7fff001fecfc = t412;
    *(uint8_t*)0x7fff001fecfb = t413;
    *(uint8_t*)0x7fff001fecfa = t414;
    *(uint8_t*)0x7fff001fecf9 = t415;
    *(uint64_t*)0x7fff001fecf8 = v4245;

    // 0x181292314: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t416;
    *(uint8_t*)0x7fff001fecf6 = t417;
    *(uint8_t*)0x7fff001fecf5 = t418;
    *(uint8_t*)0x7fff001fecf4 = t419;
    *(uint8_t*)0x7fff001fecf3 = t420;
    *(uint8_t*)0x7fff001fecf2 = t421;
    *(uint8_t*)0x7fff001fecf1 = t422;
    *(uint64_t*)0x7fff001fecf0 = v4286;

    // 0x181292328: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t423;
    *(uint8_t*)0x7fff001fecde = t424;
    *(uint8_t*)0x7fff001fecdd = t425;
    *(uint8_t*)0x7fff001fecdc = t426;
    *(uint8_t*)0x7fff001fecdb = t427;
    *(uint8_t*)0x7fff001fecda = t428;
    *(uint8_t*)0x7fff001fecd9 = t429;
    *(uint64_t*)0x7fff001fecd8 = v4309;

    // 0x181292339: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc0;
    *(uint8_t*)0x7fff001fed5e = 0x69;
    *(uint8_t*)0x7fff001fed5d = 0x78;
    *(uint8_t*)0x7fff001fed5c = 0x9e;
    *(uint8_t*)0x7fff001fed5b = 0xa9;
    *(uint8_t*)0x7fff001fed5a = 0x34;
    *(uint8_t*)0x7fff001fed59 = 0x48;
    *(uint64_t*)0x7fff001fed58 = v4330;

    // 0x181292344: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v4343;

    // 0x181292352: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t430;
    *(uint8_t*)0x7fff001fed26 = t431;
    *(uint8_t*)0x7fff001fed25 = t432;
    *(uint8_t*)0x7fff001fed24 = t433;
    *(uint8_t*)0x7fff001fed23 = t434;
    *(uint8_t*)0x7fff001fed22 = t435;
    *(uint8_t*)0x7fff001fed21 = t436;
    *(uint64_t*)0x7fff001fed20 = v4356;

    // 0x181292360: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t437;
    *(uint8_t*)0x7fff001fed2e = t438;
    *(uint8_t*)0x7fff001fed2d = t439;
    *(uint8_t*)0x7fff001fed2c = t440;
    *(uint8_t*)0x7fff001fed2b = t441;
    *(uint8_t*)0x7fff001fed2a = t442;
    *(uint8_t*)0x7fff001fed29 = t443;
    *(uint64_t*)0x7fff001fed28 = v4369;

    // 0x18129236e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t444;
    *(uint8_t*)0x7fff001fedb6 = t445;
    *(uint8_t*)0x7fff001fedb5 = t446;
    *(uint8_t*)0x7fff001fedb4 = t447;
    *(uint8_t*)0x7fff001fedb3 = t448;
    *(uint8_t*)0x7fff001fedb2 = t449;
    *(uint8_t*)0x7fff001fedb1 = t450;
    *(uint64_t*)0x7fff001fedb0 = v4382;

    // 0x181292379: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t451;
    *(uint8_t*)0x7fff001fed1e = t452;
    *(uint8_t*)0x7fff001fed1d = t453;
    *(uint8_t*)0x7fff001fed1c = t454;
    *(uint8_t*)0x7fff001fed1b = t455;
    *(uint8_t*)0x7fff001fed1a = t456;
    *(uint8_t*)0x7fff001fed19 = t457;
    *(uint64_t*)0x7fff001fed18 = v4395;

    // 0x181292387: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4408;

    // 0x181292395: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4421;

    // 0x1812923b1: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4438;

    // 0x1812923c5: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4453;

    // 0x1812923f4: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4497;

    // 0x18129240f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe51a160683398cf;

    // 0x181292412: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181292426: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4468;

    // 0x1812924a5: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4721;

    // 0x18129251b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xa6;
    *(uint8_t*)0x7fff001fed46 = 0x9e;
    *(uint8_t*)0x7fff001fed45 = 0xcb;
    *(uint8_t*)0x7fff001fed44 = 0xb;
    *(uint8_t*)0x7fff001fed43 = 0x4e;
    *(uint8_t*)0x7fff001fed42 = 0x44;
    *(uint8_t*)0x7fff001fed41 = 0xc6;
    *(uint64_t*)0x7fff001fed40 = v4853;

    // 0x181292539: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xe;
    *(uint8_t*)0x7fff001fed3e = 0x56;
    *(uint8_t*)0x7fff001fed3d = 0xb;
    *(uint8_t*)0x7fff001fed3c = 0xc0;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0xc7;
    *(uint8_t*)0x7fff001fed39 = 0x2c;
    *(uint64_t*)0x7fff001fed38 = v4893;

    // 0x181292544: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4911;

    // 0x181292596: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x2b;
    *(uint8_t*)0x7fff001fed4e = 0x96;
    *(uint8_t*)0x7fff001fed4d = 0xe2;
    *(uint8_t*)0x7fff001fed4c = 0xbf;
    *(uint8_t*)0x7fff001fed4b = 0xe9;
    *(uint8_t*)0x7fff001fed4a = 0x75;
    *(uint8_t*)0x7fff001fed49 = 0x6f;
    *(uint64_t*)0x7fff001fed48 = v5018;

    // 0x1812925e3: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5109;

    // 0x1812925f8: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xe0;
    *(uint8_t*)0x7fff001fed36 = 0x1c;
    *(uint8_t*)0x7fff001fed35 = 0x8d;
    *(uint8_t*)0x7fff001fed34 = 0x76;
    *(uint8_t*)0x7fff001fed33 = 0xbd;
    *(uint8_t*)0x7fff001fed32 = 0xe4;
    *(uint8_t*)0x7fff001fed31 = 0xc1;
    *(uint64_t*)0x7fff001fed30 = v5138;

    // 0x1812925ff: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t355;

    // 0x18129260c: mov edi, eax
    *(bytes<0>*)<sym> = t458;

    // 0x181292639: mov ecx, eax
    *(bytes<0>*)<sym> = t459;

    // 0x18129263e: movzx eax, dil
    *(bytes<0>*)<sym> = t460;
    *(bytes<0>*)<sym> = t461;

    // 0x181292646: and ecx, eax
    *(bytes<0>*)<sym> = t462;

    // 0x181292648: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t463;
    *(uint8_t*)0x7fff001fedc6 = t464;
    *(uint8_t*)0x7fff001fedc5 = t465;
    *(uint8_t*)0x7fff001fedc4 = t466;
    *(uint8_t*)0x7fff001fedc3 = t467;
    *(uint8_t*)0x7fff001fedc2 = t468;
    *(uint8_t*)0x7fff001fedc1 = t469;
    *(uint64_t*)0x7fff001fedc0 = v5234;

    // 0x181292659: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t470;
    *(uint8_t*)0x7fff001fed8e = t471;
    *(uint8_t*)0x7fff001fed8d = t472;
    *(uint8_t*)0x7fff001fed8c = t473;
    *(uint8_t*)0x7fff001fed8b = t474;
    *(uint8_t*)0x7fff001fed8a = t475;
    *(uint8_t*)0x7fff001fed89 = t476;
    *(uint64_t*)0x7fff001fed88 = v5263;

    // 0x18129266a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5287;

    // 0x181292678: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5309;

    // 0x1812926c8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5402;

    // 0x181292710: movzx eax, r15b
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x18129271b: and r13d, eax
    *(bytes<0>*)<sym> = t479;

    // 0x181292749: mov ecx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x18129275c: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t481;
    *(uint8_t*)0x7fff001fed86 = t482;
    *(uint8_t*)0x7fff001fed85 = t483;
    *(uint8_t*)0x7fff001fed84 = t484;
    *(uint8_t*)0x7fff001fed83 = t485;
    *(uint8_t*)0x7fff001fed82 = t486;
    *(uint8_t*)0x7fff001fed81 = t487;
    *(uint64_t*)0x7fff001fed80 = v5560;

    // 0x181292777: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5602;

    // 0x1812927cc: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t488;
    *(uint8_t*)0x7fff001fed7e = t489;
    *(uint8_t*)0x7fff001fed7d = t490;
    *(uint8_t*)0x7fff001fed7c = t491;
    *(uint8_t*)0x7fff001fed7b = t492;
    *(uint8_t*)0x7fff001fed7a = t493;
    *(uint8_t*)0x7fff001fed79 = t494;
    *(uint64_t*)0x7fff001fed78 = v5497;

    // 0x1812927d6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v5722;

    // 0x1812927e0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x4b;
    *(uint8_t*)0x7fff001fedce = 0xbe;
    *(uint8_t*)0x7fff001fedcd = 0xda;
    *(uint8_t*)0x7fff001fedcc = 0xc6;
    *(uint8_t*)0x7fff001fedcb = 0xe7;
    *(uint8_t*)0x7fff001fedca = 0x74;
    *(uint8_t*)0x7fff001fedc9 = 0xdb;
    *(uint64_t*)0x7fff001fedc8 = v5743;

    // 0x181292867: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t502;
    *(uint8_t*)0x7fff001feda6 = t503;
    *(uint8_t*)0x7fff001feda5 = t504;
    *(uint8_t*)0x7fff001feda4 = t505;
    *(uint8_t*)0x7fff001feda3 = t506;
    *(uint8_t*)0x7fff001feda2 = t507;
    *(uint8_t*)0x7fff001feda1 = t508;
    *(uint64_t*)0x7fff001feda0 = v5936;

    // 0x181292878: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t509;
    *(uint8_t*)0x7fff001fed9e = t510;
    *(uint8_t*)0x7fff001fed9d = t511;
    *(uint8_t*)0x7fff001fed9c = t512;
    *(uint8_t*)0x7fff001fed9b = t513;
    *(uint8_t*)0x7fff001fed9a = t514;
    *(uint8_t*)0x7fff001fed99 = t515;
    *(uint64_t*)0x7fff001fed98 = v5966;

    // 0x181292896: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x1812928d5: test ebx, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1812928de: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812928e4: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6152;

    // 0x1812928e8: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1812928f3: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x181292910: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18129291b: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292921: mov dword ptr [rbp - 0x38], edi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x181292957: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129295c: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x181292961: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292967: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x181292979: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292980: setbe byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1812929a2: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6297;

    // 0x1812929b8: mov dword ptr [rbp - 0x78], r9d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1812929cb: cmp dword ptr [rbp - 0x28], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812929d5: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812929f9: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x181292a19: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x181292a2c: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292a35: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292a42: cmp dword ptr [rbp - 0xe0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292a5a: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292a67: cmp dword ptr [rbp - 0x28], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292a74: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292ae0: mov edx, esi
    *(bytes<0>*)<sym> = t516;

    // 0x181292b33: cmp r8, r10
    *(bytes<0>*)<sym> = v6996;

    // 0x181292b36: adc edx, r11d
    *(bytes<0>*)<sym> = t517;

    // 0x181292b3c: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181292c2d: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t518;
    *(uint8_t*)0x7fff001fee46 = t519;
    *(uint8_t*)0x7fff001fee45 = t520;
    *(uint8_t*)0x7fff001fee44 = t521;
    *(uint8_t*)0x7fff001fee43 = t522;
    *(uint8_t*)0x7fff001fee42 = t523;
    *(uint8_t*)0x7fff001fee41 = t524;
    *(uint64_t*)0x7fff001fee40 = v7354;

    // 0x181292c38: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t525;
    *(uint8_t*)0x7fff001feebe = t526;
    *(uint8_t*)0x7fff001feebd = t527;
    *(uint8_t*)0x7fff001feebc = t528;
    *(uint8_t*)0x7fff001feebb = t529;
    *(uint8_t*)0x7fff001feeba = t530;
    *(uint8_t*)0x7fff001feeb9 = t531;
    *(uint64_t*)0x7fff001feeb8 = v7367;

    // 0x181292c3d: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t532;
    *(uint8_t*)0x7fff001feec6 = t533;
    *(uint8_t*)0x7fff001feec5 = t534;
    *(uint8_t*)0x7fff001feec4 = t535;
    *(uint8_t*)0x7fff001feec3 = t536;
    *(uint8_t*)0x7fff001feec2 = t537;
    *(uint8_t*)0x7fff001feec1 = t538;
    *(uint64_t*)0x7fff001feec0 = v7142;

    // 0x181292c45: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t539;
    *(uint8_t*)0x7fff001feee6 = t540;
    *(uint8_t*)0x7fff001feee5 = t541;
    *(uint8_t*)0x7fff001feee4 = t542;
    *(uint8_t*)0x7fff001feee3 = t543;
    *(uint8_t*)0x7fff001feee2 = t544;
    *(uint8_t*)0x7fff001feee1 = t545;
    *(uint64_t*)0x7fff001feee0 = v7210;

    // 0x181292c4d: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t546;
    *(uint8_t*)0x7fff001fef7e = t547;
    *(uint8_t*)0x7fff001fef7d = t548;
    *(uint8_t*)0x7fff001fef7c = t549;
    *(uint8_t*)0x7fff001fef7b = t550;
    *(uint8_t*)0x7fff001fef7a = t551;
    *(uint8_t*)0x7fff001fef79 = t552;
    *(uint64_t*)0x7fff001fef78 = v7266;

    // 0x181292c55: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7309;

    // 0x181292c5d: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7317;

    // 0x181292c6d: movzx eax, al
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x181292c96: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7478;

    // 0x181292cc4: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7516;

    // 0x181292ccc: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7503;

    // 0x181292d98: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t555;
    *(uint8_t*)0x7fff001fefde = t556;
    *(uint8_t*)0x7fff001fefdd = t557;
    *(uint8_t*)0x7fff001fefdc = t558;
    *(uint8_t*)0x7fff001fefdb = t559;
    *(uint8_t*)0x7fff001fefda = t560;
    *(uint8_t*)0x7fff001fefd9 = t561;
    *(uint64_t*)0x7fff001fefd8 = v7766;

    // 0x181292dbe: mov qword ptr [r12 + 0x1a0], 0
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = 0x0;

    // 0x181292dca: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t562;
    *(uint8_t*)0x7fff001fefee = t563;
    *(uint8_t*)0x7fff001fefed = t564;
    *(uint8_t*)0x7fff001fefec = t565;
    *(uint8_t*)0x7fff001fefeb = t566;
    *(uint8_t*)0x7fff001fefea = t567;
    *(uint8_t*)0x7fff001fefe9 = t568;
    *(uint64_t*)0x7fff001fefe8 = v7809;

    // 0x181292de6: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t569;
    *(uint8_t*)0x7fff001feff6 = t570;
    *(uint8_t*)0x7fff001feff5 = t571;
    *(uint8_t*)0x7fff001feff4 = t572;
    *(uint8_t*)0x7fff001feff3 = t573;
    *(uint8_t*)0x7fff001feff2 = t574;
    *(uint8_t*)0x7fff001feff1 = t575;
    *(uint64_t*)0x7fff001feff0 = v7849;

    // 0x1803c62ef: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t576;
```
