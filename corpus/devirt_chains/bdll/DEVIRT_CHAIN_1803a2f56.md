# Devirtualized pseudocode — chain bdll_1803a2f56

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a2f56` |
| seed | `0x9dbf81a91522e75c` |
| insns_emulated | `2157` |
| expected_insns | `2063` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1893 |
| raw mem_writes | 2281 |
| stmts after lifting | 4174 |
| constant-only writes before fold | 2137 |
| constant-only writes after fold  | 2137 |
| byte-stores coalesced | 242 |
| stmts killed by DCE | 1440 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2807)
    t2 = (v3578 ^ v3576)
    t3 = (v3580 * v3576)
    t4 = (v3591 >> 0x3c)
    t5 = (v3600 >> 0x20)
    t6 = (v3602 >> (zext<64>(extract<7:0>(v3593)) & 0x3f))
    t7 = (v3618 ^ v3616)
    t8 = (v3620 * v3616)
    t9 = (v3631 >> 0x3c)
   t10 = (v3640 >> 0x20)
   t11 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t12 = (v3609 ^ v3587)
   t13 = (v3656 * v3576)
   t14 = (v3649 ^ v3627)
   t15 = (v3667 * v3616)
   t16 = (v3674 ^ v3663)
   t17 = (v3685 ^ v3678)
   t18 = (v3722 ^ v3709)
   t19 = (v3724 * v3709)
   t20 = (v3735 >> 0x3c)
   t21 = (v3744 >> 0x20)
   t22 = (v3746 >> (zext<64>(extract<7:0>(v3737)) & 0x3f))
   t23 = (v3753 ^ v3731)
   t24 = (v3760 * v3709)
   t25 = (v3767 ^ v3663)
   t26 = (v3778 ^ v3771)
   t27 = concat(0x0, ((v3792 == 1) ? 0x1 : 0x0))
   t28 = (v3574 ^ v3814)
   t29 = (v3816 * v3814)
   t30 = (v3827 >> 0x3c)
   t31 = (v3836 >> 0x20)
   t32 = (v3838 >> (zext<64>(extract<7:0>(v3829)) & 0x3f))
   t33 = (v3845 ^ v3823)
   t34 = (v3852 * v3814)
   t35 = (v3859 ^ v3663)
   t36 = (v3870 ^ v3863)
   t37 = concat(0x0, ((v3884 == 1) ? 0x1 : 0x0))
   t38 = (v3914 ^ v3910)
   t39 = (v3916 * v3910)
   t40 = (v3927 >> 0x3c)
   t41 = (v3936 >> 0x20)
   t42 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t43 = (v3954 ^ v3952)
   t44 = (v3956 * v3952)
   t45 = (v3967 >> 0x3c)
   t46 = (v3976 >> 0x20)
   t47 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t48 = (v3945 ^ v3923)
   t49 = (v3992 * v3910)
   t50 = (v3985 ^ v3963)
   t51 = (v4003 * v3952)
   t52 = (v3999 ^ v4010)
   t53 = concat(extract<63:8>(v4010), ((v4031 == 1) ? 0x1 : 0x0))
   t54 = (v4041 ^ v4039)
   t55 = (v4043 * v4039)
   t56 = (v4054 >> 0x3c)
   t57 = (v4063 >> 0x20)
   t58 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t59 = (v4072 ^ v4050)
   t60 = (v4079 * v4039)
   t61 = (v4086 ^ v4021)
   t62 = concat(extract<63:8>(v4021), ((v4118 == 1) ? 0x1 : 0x0))
   t63 = (v4128 ^ v4126)
   t64 = (v4130 * v4126)
   t65 = (v4141 >> 0x3c)
   t66 = (v4150 >> 0x20)
   t67 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t68 = (v4159 ^ v4137)
   t69 = (v4166 * v4126)
   t70 = (v4173 ^ v4097)
   t71 = concat(extract<63:8>(v4177), ((v4192 == 1) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v4137), 0x0)
   t73 = zext<?>(v4202)
   t74 = concat(extract<63:8>(v4203), 0x0)
   t75 = concat(extract<63:8>(v4203), v3245)
   t76 = zext<?>(v4239)
   t77 = concat(extract<63:8>(v4240), (((v4118 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)))
   t78 = concat(extract<63:8>(v4240), ((((v4118 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)) & ((v4031 == 1) ? 0x1 : 0x0)))
   t79 = zext<?>(v4257)
   t80 = concat(0x0, ((v3692 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((v3692 == 1) ? 0x1 : 0x0) & ((v3884 == 1) ? 0x1 : 0x0)))
   t82 = (v4501 >> 0x26)
   t83 = (0x8 + v3912)
   t84 = (v4510 & v4512)
   t85 = zext<?>(v4529)
   t86 = (v4530 << 0x26)
   t87 = (v4514 - v4545)
   t88 = (v4547 + v4538)
   t89 = zext<?>(v4741)
   t90 = zext<?>(v5302)
   t91 = concat(extract<63:8>(v5303), (((v3792 == 1) ? 0x1 : 0x0) & ((v3692 == 1) ? 0x1 : 0x0)))
   t92 = concat(extract<63:8>(v5303), 0x0)
   t93 = (v5334 ^ v5332)
   t94 = (v5336 * v5332)
   t95 = (v5347 >> 0x3c)
   t96 = (v5356 >> 0x20)
   t97 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
   t98 = (v5365 ^ v5343)
   t99 = (v5372 * v5332)
  t100 = (v5379 ^ v3663)
  t101 = (v5448 ^ v5444)
  t102 = (v5450 * v5444)
  t103 = (v5461 >> 0x3c)
  t104 = (v5470 >> 0x20)
  t105 = (v5472 >> (zext<64>(extract<7:0>(v5463)) & 0x3f))
  t106 = (v5486 + v5436)
  t107 = (v5479 ^ v5457)
  t108 = (v5496 * v5444)
  t109 = (v5503 ^ v4021)
  t110 = concat(0xb467127717644a, ((v4118 == 1) ? 0x1 : 0x0))
  t111 = concat(0xb467127717644a, (((v4118 == 1) ? 0x1 : 0x0) & ((v4031 == 1) ? 0x1 : 0x0)))
  t112 = concat(0xb467127717644a, ((((v4118 == 1) ? 0x1 : 0x0) & ((v4031 == 1) ? 0x1 : 0x0)) & ((v4192 == 1) ? 0x1 : 0x0)))
  t113 = zext<?>(v5593)
  t114 = (v5638 + v5630)
  t115 = (v5699 - v5701)
  t116 = (v5722 - v5701)
  t117 = -(v5795)
  t118 = (v5872 - v5876)
  t119 = (v5912 - v5921)
  t120 = (v5937 + v5929)
  t121 = -(v5921)
  t122 = -(v6133)
  t123 = (v6160 - v5874)
  t124 = (v6162 + v6153)
  t125 = (v6178 + v6170)
  t126 = (v6342 - v6205)
  t127 = (v6398 + v6391)
  t128 = (v6489 - v6482)
  t129 = (v6499 + v6491)
  t130 = (v6509 | v3787)
  t131 = (v6511 | v3687)
  t132 = concat(extract<63:8>(v6418), ((v6536 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v6418), (((v6536 == 0) ? 0x1 : 0x0) | 0x1))
  t134 = concat(extract<63:8>(v6418), ((((v6536 == 0) ? 0x1 : 0x0) | 0x1) & 0xed))
  t135 = zext<?>(v6638)
  t136 = (v6643 * v6501)
  t137 = (v6656 + v6650)
  t138 = zext<?>(v6937)
  t139 = (v6938 ^ v6910)
  t140 = -(v6942)
  t141 = (v6982 + v6942)
  t142 = zext<?>(v7057)
  t143 = (v7058 ^ v7005)
  t144 = (v7062 - v6986)
  t145 = (v7015 - v6986)
  t146 = (v7107 + v7099)
  t147 = (v7380 + v7378)
  t148 = (v7449 + v5383)
  t149 = (v7941 * v7732)
  t150 = (v7949 ^ v7947)
  t151 = (v7953 * v7947)
  t152 = (v7964 >> 0x3c)
  t153 = (v7973 >> 0x20)
  t154 = (v7975 >> (zext<64>(extract<7:0>(v7966)) & 0x3f))
  t155 = (v7982 ^ v7960)
  t156 = (v7989 * v7947)
  t157 = (v8002 ^ v8000)
  t158 = (v8006 * v8000)
  t159 = (v8017 >> 0x3c)
  t160 = (v8026 >> 0x20)
  t161 = (v8028 >> (zext<64>(extract<7:0>(v8019)) & 0x3f))
  t162 = (v8035 ^ v8013)
  t163 = (v8042 * v8000)
  t164 = (v7996 ^ v8049)
  t165 = (v8062 ^ v8060)
  t166 = (v8075 * v8060)
  t167 = (v8086 >> 0x3c)
  t168 = (v8095 >> 0x20)
  t169 = (v8097 >> (zext<64>(extract<7:0>(v8088)) & 0x3f))
  t170 = (v8111 ^ v8053)
  t171 = (v8104 ^ v8082)
  t172 = (v8131 * v8060)
  t173 = (v8138 ^ v8049)
  t174 = (v8164 ^ v8162)
  t175 = (v8166 * v8162)
  t176 = (v8177 >> 0x3c)
  t177 = (v8188 >> 0x20)
  t178 = (v8190 >> (zext<64>(extract<7:0>(v8179)) & 0x3f))
  t179 = (v8204 ^ v8142)
  t180 = (v8197 ^ v8173)
  t181 = (v8248 ^ v8246)
  t182 = (v8252 * v8246)
  t183 = (v8263 >> 0x3c)
  t184 = (v8272 >> 0x20)
  t185 = (v8274 >> (zext<64>(extract<7:0>(v8265)) & 0x3f))
  t186 = (v8224 * v8162)
  t187 = (v8281 ^ v8259)
  t188 = (v8292 * v8246)
  t189 = (v8305 ^ v8303)
  t190 = (v8307 * v8303)
  t191 = (v8318 >> 0x3c)
  t192 = (v8327 >> 0x20)
  t193 = (v8329 >> (zext<64>(extract<7:0>(v8320)) & 0x3f))
  t194 = (v8336 ^ v8314)
  t195 = (v8343 * v8303)
  t196 = (v8288 ^ v8149)
  t197 = (v8299 ^ v8350)
  t198 = (v8377 ^ v8370)
  t199 = concat(0x0, ((v8384 == 0) ? 0x1 : 0x0))
  t200 = (v8405 ^ v8403)
  t201 = (v8420 * v8403)
  t202 = (v8431 >> 0x3c)
  t203 = (v8440 >> 0x20)
  t204 = (v8442 >> (zext<64>(extract<7:0>(v8433)) & 0x3f))
  t205 = (v8449 ^ v8427)
  t206 = (v8456 * v8403)
  t207 = (v8463 ^ v8350)
  t208 = (v8485 ^ v8467)
  t209 = concat(extract<63:8>(v8259), ((v8492 == 0) ? 0x1 : 0x0))
  t210 = (v8502 ^ v8500)
  t211 = (v8504 * v8500)
  t212 = (v8515 >> 0x3c)
  t213 = (v8524 >> 0x20)
  t214 = (v8526 >> (zext<64>(extract<7:0>(v8517)) & 0x3f))
  t215 = (v8533 ^ v8511)
  t216 = (v8540 * v8500)
  t217 = (v8547 ^ v8350)
  t218 = (v8558 ^ v8551)
  t219 = concat(0x210a99adf12bb8, ((v8565 == 0) ? 0x1 : 0x0))
  t220 = (v8577 ^ v8575)
  t221 = (v8581 * v8575)
  t222 = (v8592 >> 0x3c)
  t223 = (v8601 >> 0x20)
  t224 = (v8603 >> (zext<64>(extract<7:0>(v8594)) & 0x3f))
  t225 = (v8610 ^ v8588)
  t226 = (v8617 * v8575)
  t227 = (v8632 ^ v8630)
  t228 = (v8634 * v8630)
  t229 = (v8645 >> 0x3c)
  t230 = (v8654 >> 0x20)
  t231 = (v8656 >> (zext<64>(extract<7:0>(v8647)) & 0x3f))
  t232 = (v8663 ^ v8641)
  t233 = (v8670 * v8630)
  t234 = (v8677 ^ v8628)
  t235 = (v8690 ^ v8688)
  t236 = (v8705 * v8688)
  t237 = (v8716 >> 0x3c)
  t238 = (v8725 >> 0x20)
  t239 = (v8727 >> (zext<64>(extract<7:0>(v8718)) & 0x3f))
  t240 = (v8741 ^ v8681)
  t241 = (v8734 ^ v8712)
  t242 = (v8750 * v8688)
  t243 = (v8757 ^ v8628)
  t244 = (v8781 ^ v8761)
  t245 = (v8783 | v8743)
  t246 = (v8799 ^ v8797)
  t247 = (v8801 * v8797)
  t248 = (v8812 >> 0x3c)
  t249 = (v8821 >> 0x20)
  t250 = (v8823 >> (zext<64>(extract<7:0>(v8814)) & 0x3f))
  t251 = (v8830 ^ v8808)
  t252 = (v8837 * v8797)
  t253 = (v8844 ^ v8768)
  t254 = (v8855 ^ v8848)
  t255 = (v8857 | v8790)
  t256 = concat(0x0, ((v8889 == 1) ? 0x1 : 0x0))
  t257 = concat(extract<63:8>(v8259), (((v8492 == 0) ? 0x1 : 0x0) | ((v8384 == 0) ? 0x1 : 0x0)))
  t258 = zext<?>(v8900)
  t259 = concat(extract<63:8>(v8901), ((v8565 == 0) ? 0x1 : 0x0))
  t260 = concat(extract<63:8>(v8901), (((v8565 == 0) ? 0x1 : 0x0) | (((v8492 == 0) ? 0x1 : 0x0) | ((v8384 == 0) ? 0x1 : 0x0))))
  t261 = concat(extract<63:8>(v8901), ((((v8565 == 0) ? 0x1 : 0x0) | (((v8492 == 0) ? 0x1 : 0x0) | ((v8384 == 0) ? 0x1 : 0x0))) & 0x2))
  t262 = zext<?>(v8980)
  t263 = (v9005 * v9003)
  t264 = extract<127:64>((zext<?>(v9005) * 0xfbd6cc853addb95c))
  t265 = (v9012 * v8983)
  t266 = (v9008 | v9014)
  t267 = (v9025 * v8983)
  t268 = (v9031 * v8983)
  t269 = (v9037 + v9033)
  t270 = ((v9060 + v9027) + zext<?>(v9041))
  t271 = (v9007 + v9081)
  t272 = ((v9104 + v9018) + zext<?>(v9085))
  t273 = (v9125 ^ v8363)
  t274 = concat(0x0, ((v9139 == 1) ? 0x1 : 0x0))
  t275 = (v8487 | v8379)
  t276 = (v9154 | v8560)
  t277 = concat(0x0, ((v9186 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v9190)
  t279 = concat(extract<63:8>(v8560), 0x0)
  t280 = (v9134 | v8206)
  t281 = (v9220 | v8113)
  t282 = concat(extract<63:8>(v9227), ((v9232 == 0) ? 0x1 : 0x0))
  t283 = concat(extract<63:8>(v9227), (((v9232 == 0) ? 0x1 : 0x0) & 0x2))
  t284 = (v9263 | v9191)
  t285 = zext<?>(v9293)
  t286 = (v9285 | v9294)
  t287 = (v9314 * v9296)
  t288 = (v9320 + v9316)
  t289 = (v9322 * v6664)
  t290 = concat(extract<63:8>(v8560), 0x1)
  t291 = (v9661 - v9654)
  t292 = (v9682 + v9674)
  t293 = (v11246 ^ v11242)
  t294 = (v11248 * v11242)
  t295 = (v11259 >> 0x3c)
  t296 = (v11268 >> 0x20)
  t297 = (v11270 >> (zext<64>(extract<7:0>(v11261)) & 0x3f))
  t298 = (v11286 ^ v11284)
  t299 = (v11290 * v11284)
  t300 = (v11301 >> 0x3c)
  t301 = (v11310 >> 0x20)
  t302 = (v11312 >> (zext<64>(extract<7:0>(v11303)) & 0x3f))
  t303 = (v11277 ^ v11255)
  t304 = (v11326 * v11242)
  t305 = (v11319 ^ v11297)
  t306 = (v11337 * v11284)
  t307 = (v11344 ^ v11333)
  t308 = (v11355 + v11348)
  t309 = (v11367 ^ v11365)
  t310 = (v11369 * v11365)
  t311 = (v11380 >> 0x3c)
  t312 = (v11389 >> 0x20)
  t313 = (v11391 >> (zext<64>(extract<7:0>(v11382)) & 0x3f))
  t314 = (v11398 ^ v11376)
  t315 = (v11405 * v11365)
  t316 = (v11412 ^ v11333)
  t317 = (v11423 ^ v11416)
  t318 = (v11434 ^ v11432)
  t319 = (v11436 * v11432)
  t320 = (v11447 >> 0x3c)
  t321 = (v11456 >> 0x20)
  t322 = (v11458 >> (zext<64>(extract<7:0>(v11449)) & 0x3f))
  t323 = (v11465 ^ v11443)
  t324 = (v11472 * v11432)
  t325 = (v11479 ^ v11333)
  t326 = (v11490 ^ v11483)
  t327 = (v11492 | v11425)
  t328 = concat(0x0, ((v11511 == 1) ? 0x1 : 0x0))
  t329 = (v11517 ^ v11515)
  t330 = (v11519 * v11515)
  t331 = (v11530 >> 0x3c)
  t332 = (v11539 >> 0x20)
  t333 = (v11541 >> (zext<64>(extract<7:0>(v11532)) & 0x3f))
  t334 = (v11548 ^ v11526)
  t335 = (v11582 * v11515)
  t336 = (v11589 ^ v11333)
  t337 = concat(0x0, ((v11608 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v11614)
  t339 = (v11615 * v11357)
  t340 = (v11637 - v11622)
  t341 = (v11639 + 0x6af)
  t342 = (v11672 | v8113)
  t343 = concat(0x882c506778e9bd, ((v11679 == 1) ? 0x1 : 0x0))
  t344 = concat(0x0, (0x1 & ((v11679 == 1) ? 0x1 : 0x0)))
  t345 = (v11811 ^ v11809)
  t346 = (v11813 * v11809)
  t347 = (v11824 >> 0x3c)
  t348 = (v11833 >> 0x20)
  t349 = (v11837 >> (zext<64>(extract<7:0>(v11826)) & 0x3f))
  t350 = zext<?>(v11852)
  t351 = zext<?>(v11857)
  t352 = (v11844 ^ v11835)
  t353 = (v11865 * v11809)
  t354 = (v11872 ^ v8049)
  t355 = (v11668 + v11647)
  t356 = (v11891 + v11876)
  t357 = (v11876 - v11883)
  t358 = (v11920 + v11912)
  t359 = (v11932 ^ v11930)
  t360 = (v11934 * v11930)
  t361 = (v11945 >> 0x3c)
  t362 = (v11954 >> 0x20)
  t363 = (v11956 >> (zext<64>(extract<7:0>(v11947)) & 0x3f))
  t364 = (v11922 * v11858)
  t365 = (v11981 + v11883)
  t366 = (v11963 ^ v11941)
  t367 = (v11993 * v11930)
  t368 = (v12000 ^ v8350)
  t369 = (v12011 - v11985)
  t370 = (v12004 - v11985)
  t371 = (v12025 - v12021)
  t372 = (v12041 + v12033)
  t373 = (v12055 ^ v12051)
  t374 = (v12057 * v12051)
  t375 = (v12068 >> 0x3c)
  t376 = (v12077 >> 0x20)
  t377 = (v12079 >> (zext<64>(extract<7:0>(v12070)) & 0x3f))
  t378 = (v12086 ^ v12064)
  t379 = (v12093 * v12051)
  t380 = (v12100 ^ v8628)
  t381 = (v12043 * v9191)
  t382 = (v12021 + v12111)
  t383 = (v12115 + v11985)
  t384 = (v12125 - v11985)
  t385 = (v12127 - v12021)
  t386 = (v12135 - v12111)
  t387 = (v12151 - v12117)
  t388 = (v12173 + v12165)
  t389 = (v12117 + v10943)
  t390 = (v12199 + v12191)
  t391 = (v12234 - v12236)
  t392 = (v12238 * v12246)
  t393 = (v12248 + v12236)
  t394 = (v11630 | v11858)
  t395 = (v12278 * v12280)
  t396 = (v12286 * v12282)
  t397 = (v12288 + v12280)
  t398 = (v12232 - v12280)
  t399 = (v12310 * v12282)
  t400 = (v12316 + v12312)
  t401 = (v12318 * v12326)
  t402 = (v12292 + v12328)
  t403 = (v12312 - v12328)
  t404 = (v12373 * v12375)
  t405 = (v12381 * v12377)
  t406 = (v12383 + v12375)
  t407 = (v12397 * v12246)
  t408 = -(v12375)
  t409 = (v12425 * v12377)
  t410 = (v12417 + v12427)
  t411 = (v12431 * v12326)
  t412 = (v12387 + v12439)
  t413 = (v12427 - v12439)
  t414 = (v12482 * v12484)
  t415 = (v12490 * v12486)
  t416 = (v12496 * v12486)
  t417 = (v12492 + v12484)
  t418 = (v12510 - v12484)
  t419 = (v12522 * v12326)
  t420 = (v12502 + v12530)
  t421 = (v12498 - v12530)
  t422 = concat(extract<63:8>(v12534), ((v8565 == 0) ? 0x1 : 0x0))
  t423 = concat(extract<63:8>(v12534), (((v8565 == 0) ? 0x1 : 0x0) | ((v8384 == 0) ? 0x1 : 0x0)))
  t424 = concat(extract<63:8>(v12530), ((v8492 == 0) ? 0x1 : 0x0))
  t425 = concat(extract<63:8>(v12530), (((v8492 == 0) ? 0x1 : 0x0) | (((v8565 == 0) ? 0x1 : 0x0) | ((v8384 == 0) ? 0x1 : 0x0))))
  t426 = concat(extract<63:8>(v12530), ((((v8492 == 0) ? 0x1 : 0x0) | (((v8565 == 0) ? 0x1 : 0x0) | ((v8384 == 0) ? 0x1 : 0x0))) & 0x2))
  t427 = zext<?>(v12620)
  t428 = (v12611 * v12623)
  t429 = -(v12653)
  t430 = (v12655 * v12271)
  t431 = (v12671 - v12663)
  t432 = (v12679 * v12326)
  t433 = (v12687 + v12663)
  t434 = (v12653 + v12691)
  t435 = -(v12691)
  t436 = (v12740 * v12623)
  t437 = (v12744 + v10131)
  t438 = (v12780 - v12782)
  t439 = (v12784 * v12246)
  t440 = (v12792 + v12782)
  t441 = (v12890 - v12892)
  t442 = (v12894 * v12246)
  t443 = (v12902 + v12892)
  t444 = (v12993 * v12246)
  t445 = (v13024 - v13026)
  t446 = (v13028 * v12246)
  t447 = (v13036 + v13026)
  t448 = (v13133 * v12271)
  t449 = (v12104 + v13145)
  t450 = (v13147 - v13116)
  t451 = (v13155 - v13141)
  t452 = (v13171 + v13163)
  t453 = (v13141 + v13116)
  t454 = (v13189 + v13181)
  t455 = (v13245 - v13253)
  t456 = (v13263 + v13255)
  t457 = (v13265 * v12271)
  t458 = (v13253 + v13237)
  t459 = (v13277 + v13273)
  t460 = (v13293 + v13285)
  t461 = (v13295 + 0x60802)
  t462 = (v13316 * v11858)
  t463 = (v13322 + v13318)
  t464 = (v13349 * v12271)
  t465 = (v12271 * v13355)
  t466 = (v13361 + v13357)
  t467 = (v13357 - v13371)
  t468 = (v13383 + v13375)
  t469 = (v13385 * v9191)
  t470 = (v13375 - v13393)
  t471 = (v13405 + v13397)
  t472 = (v13427 + v13419)
  t473 = (v13351 + v13233)
  t474 = (v13441 + v13371)
  t475 = (v13449 + v13393)
  t476 = (v13473 + v12213)
  t477 = (v13489 + v13481)
  t478 = (v13645 * v13643)
  t479 = (v13651 >> 0x20)
  t480 = (v13660 >> 0x3c)
  t481 = (v13653 >> (zext<64>(extract<7:0>(v13662)) & 0x3f))
  t482 = (v13669 ^ v13647)
  t483 = (v13676 * v13643)
  t484 = (v13683 ^ v13531)
  t485 = (v13694 * v13687)
  t486 = (v13700 ^ v13696)
  t487 = (v13709 * v13687)
  t488 = (v13715 ^ v13711)
  t489 = (v13724 * v13687)
  t490 = (v13730 ^ v13726)
  t491 = (v13749 * v13641)
  t492 = extract<127:64>((zext<?>(v13749) * zext<?>(v13641)))
  t493 = extract<63:0>(bvudiv(concat(v13752, v13751), zext<?>(v13639)))
  t494 = extract<63:0>(bvurem(concat(v13752, v13751), zext<?>(v13639)))
  t495 = extract<63:56>(v2059)
  t496 = extract<55:48>(v2059)
  t497 = extract<47:40>(v2059)
  t498 = extract<39:32>(v2059)
  t499 = extract<31:24>(v2059)
  t500 = extract<23:16>(v2059)
  t501 = extract<15:8>(v2059)
  t502 = extract<63:56>(v2050)
  t503 = extract<55:48>(v2050)
  t504 = extract<47:40>(v2050)
  t505 = extract<39:32>(v2050)
  t506 = extract<31:24>(v2050)
  t507 = extract<23:16>(v2050)
  t508 = extract<15:8>(v2050)
  t509 = extract<63:56>(v2056)
  t510 = extract<55:48>(v2056)
  t511 = extract<47:40>(v2056)
  t512 = extract<39:32>(v2056)
  t513 = extract<31:24>(v2056)
  t514 = extract<23:16>(v2056)
  t515 = extract<15:8>(v2056)
  t516 = extract<63:56>(v2048)
  t517 = extract<55:48>(v2048)
  t518 = extract<47:40>(v2048)
  t519 = extract<39:32>(v2048)
  t520 = extract<31:24>(v2048)
  t521 = extract<23:16>(v2048)
  t522 = extract<15:8>(v2048)
  t523 = extract<63:56>(v2049)
  t524 = extract<55:48>(v2049)
  t525 = extract<47:40>(v2049)
  t526 = extract<39:32>(v2049)
  t527 = extract<31:24>(v2049)
  t528 = extract<23:16>(v2049)
  t529 = extract<15:8>(v2049)
  t530 = extract<63:56>(v2055)
  t531 = extract<55:48>(v2055)
  t532 = extract<47:40>(v2055)
  t533 = extract<39:32>(v2055)
  t534 = extract<31:24>(v2055)
  t535 = extract<23:16>(v2055)
  t536 = extract<15:8>(v2055)
  t537 = extract<63:56>(v2054)
  t538 = extract<55:48>(v2054)
  t539 = extract<47:40>(v2054)
  t540 = extract<39:32>(v2054)
  t541 = extract<31:24>(v2054)
  t542 = extract<23:16>(v2054)
  t543 = extract<15:8>(v2054)
  t544 = extract<63:56>(v2051)
  t545 = extract<55:48>(v2051)
  t546 = extract<47:40>(v2051)
  t547 = extract<39:32>(v2051)
  t548 = extract<31:24>(v2051)
  t549 = extract<23:16>(v2051)
  t550 = extract<15:8>(v2051)
  t551 = extract<63:56>(v2247)
  t552 = extract<55:48>(v2247)
  t553 = extract<47:40>(v2247)
  t554 = extract<39:32>(v2247)
  t555 = extract<31:24>(v2247)
  t556 = extract<23:16>(v2247)
  t557 = extract<15:8>(v2247)
  t558 = extract<63:56>(v2058)
  t559 = extract<55:48>(v2058)
  t560 = extract<47:40>(v2058)
  t561 = extract<39:32>(v2058)
  t562 = extract<31:24>(v2058)
  t563 = extract<23:16>(v2058)
  t564 = extract<15:8>(v2058)
  t565 = extract<63:56>(v2053)
  t566 = extract<55:48>(v2053)
  t567 = extract<47:40>(v2053)
  t568 = extract<39:32>(v2053)
  t569 = extract<31:24>(v2053)
  t570 = extract<23:16>(v2053)
  t571 = extract<15:8>(v2053)
  t572 = extract<63:56>(v2057)
  t573 = extract<55:48>(v2057)
  t574 = extract<47:40>(v2057)
  t575 = extract<39:32>(v2057)
  t576 = extract<31:24>(v2057)
  t577 = extract<23:16>(v2057)
  t578 = extract<15:8>(v2057)
  t579 = extract<63:56>(v2792)
  t580 = extract<55:48>(v2792)
  t581 = extract<47:40>(v2792)
  t582 = extract<39:32>(v2792)
  t583 = extract<31:24>(v2792)
  t584 = extract<23:16>(v2792)
  t585 = extract<15:8>(v2792)
  t586 = extract<63:56>(v3687)
  t587 = extract<55:48>(v3687)
  t588 = extract<47:40>(v3687)
  t589 = extract<39:32>(v3687)
  t590 = extract<31:24>(v3687)
  t591 = extract<23:16>(v3687)
  t592 = extract<15:8>(v3687)
  t593 = extract<63:56>(v3574)
  t594 = extract<55:48>(v3574)
  t595 = extract<47:40>(v3574)
  t596 = extract<39:32>(v3574)
  t597 = extract<31:24>(v3574)
  t598 = extract<23:16>(v3574)
  t599 = extract<15:8>(v3574)
  t600 = extract<63:56>(v3787)
  t601 = extract<55:48>(v3787)
  t602 = extract<47:40>(v3787)
  t603 = extract<39:32>(v3787)
  t604 = extract<31:24>(v3787)
  t605 = extract<23:16>(v3787)
  t606 = extract<15:8>(v3787)
  t607 = extract<31:0>(v3805)
  t608 = extract<63:56>(v3879)
  t609 = extract<55:48>(v3879)
  t610 = extract<47:40>(v3879)
  t611 = extract<39:32>(v3879)
  t612 = extract<31:24>(v3879)
  t613 = extract<23:16>(v3879)
  t614 = extract<15:8>(v3879)
  t615 = (v4014 - v4023)
  t616 = ((v4031 == 1) ? 0x1 : 0x0)
  t617 = extract<63:56>(v4021)
  t618 = extract<55:48>(v4021)
  t619 = extract<47:40>(v4021)
  t620 = extract<39:32>(v4021)
  t621 = extract<31:24>(v4021)
  t622 = extract<23:16>(v4021)
  t623 = extract<15:8>(v4021)
  t624 = (v4090 - v4110)
  t625 = (v4177 - v4184)
  t626 = extract<31:0>(v4200)
  t627 = extract<31:0>(v4120)
  t628 = ((((v4118 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)) & ((v4031 == 1) ? 0x1 : 0x0))
  t629 = zext<?>(v4256)
  t630 = (v4514 - 0x8)
  t631 = (extract<31:0>(v4503) + zext<?>(v4523))
  t632 = extract<63:56>(v4624)
  t633 = extract<55:48>(v4624)
  t634 = extract<47:40>(v4624)
  t635 = extract<39:32>(v4624)
  t636 = extract<31:24>(v4624)
  t637 = extract<23:16>(v4624)
  t638 = extract<15:8>(v4624)
  t639 = extract<63:56>(v4637)
  t640 = extract<55:48>(v4637)
  t641 = extract<47:40>(v4637)
  t642 = extract<39:32>(v4637)
  t643 = extract<31:24>(v4637)
  t644 = extract<23:16>(v4637)
  t645 = extract<15:8>(v4637)
  t646 = extract<63:56>(v4663)
  t647 = extract<55:48>(v4663)
  t648 = extract<47:40>(v4663)
  t649 = extract<39:32>(v4663)
  t650 = extract<31:24>(v4663)
  t651 = extract<23:16>(v4663)
  t652 = extract<15:8>(v4663)
  t653 = extract<63:56>(v4676)
  t654 = extract<55:48>(v4676)
  t655 = extract<47:40>(v4676)
  t656 = extract<39:32>(v4676)
  t657 = extract<31:24>(v4676)
  t658 = extract<23:16>(v4676)
  t659 = extract<15:8>(v4676)
  t660 = extract<63:56>(v4689)
  t661 = extract<55:48>(v4689)
  t662 = extract<47:40>(v4689)
  t663 = extract<39:32>(v4689)
  t664 = extract<31:24>(v4689)
  t665 = extract<23:16>(v4689)
  t666 = extract<15:8>(v4689)
  t667 = extract<63:56>(v4702)
  t668 = extract<55:48>(v4702)
  t669 = extract<47:40>(v4702)
  t670 = extract<39:32>(v4702)
  t671 = extract<31:24>(v4702)
  t672 = extract<23:16>(v4702)
  t673 = extract<15:8>(v4702)
  t674 = extract<63:56>(v4715)
  t675 = extract<55:48>(v4715)
  t676 = extract<47:40>(v4715)
  t677 = extract<39:32>(v4715)
  t678 = extract<31:24>(v4715)
  t679 = extract<23:16>(v4715)
  t680 = extract<15:8>(v4715)
  t681 = extract<31:0>(v2057)
  t682 = extract<7:0>(v2057)
  t683 = extract<63:56>(v5383)
  t684 = extract<55:48>(v5383)
  t685 = extract<47:40>(v5383)
  t686 = extract<39:32>(v5383)
  t687 = extract<31:24>(v5383)
  t688 = extract<23:16>(v5383)
  t689 = extract<15:8>(v5383)
  t690 = extract<63:56>(v5507)
  t691 = extract<55:48>(v5507)
  t692 = extract<47:40>(v5507)
  t693 = extract<39:32>(v5507)
  t694 = extract<31:24>(v5507)
  t695 = extract<23:16>(v5507)
  t696 = extract<15:8>(v5507)
  t697 = ((((v4118 == 1) ? 0x1 : 0x0) & ((v4031 == 1) ? 0x1 : 0x0)) & ((v4192 == 1) ? 0x1 : 0x0))
  t698 = zext<?>(v5592)
  t699 = extract<63:56>(v5774)
  t700 = extract<55:48>(v5774)
  t701 = extract<47:40>(v5774)
  t702 = extract<39:32>(v5774)
  t703 = extract<31:24>(v5774)
  t704 = extract<23:16>(v5774)
  t705 = extract<15:8>(v5774)
  t706 = extract<63:56>(v5853)
  t707 = extract<55:48>(v5853)
  t708 = extract<47:40>(v5853)
  t709 = extract<39:32>(v5853)
  t710 = extract<31:24>(v5853)
  t711 = extract<23:16>(v5853)
  t712 = extract<15:8>(v5853)
  t713 = extract<63:56>(v6551)
  t714 = extract<55:48>(v6551)
  t715 = extract<47:40>(v6551)
  t716 = extract<39:32>(v6551)
  t717 = extract<31:24>(v6551)
  t718 = extract<23:16>(v6551)
  t719 = extract<15:8>(v6551)
  t720 = extract<63:56>(v6564)
  t721 = extract<55:48>(v6564)
  t722 = extract<47:40>(v6564)
  t723 = extract<39:32>(v6564)
  t724 = extract<31:24>(v6564)
  t725 = extract<23:16>(v6564)
  t726 = extract<15:8>(v6564)
  t727 = extract<63:56>(v6015)
  t728 = extract<55:48>(v6015)
  t729 = extract<47:40>(v6015)
  t730 = extract<39:32>(v6015)
  t731 = extract<31:24>(v6015)
  t732 = extract<23:16>(v6015)
  t733 = extract<15:8>(v6015)
  t734 = extract<63:56>(v6248)
  t735 = extract<55:48>(v6248)
  t736 = extract<47:40>(v6248)
  t737 = extract<39:32>(v6248)
  t738 = extract<31:24>(v6248)
  t739 = extract<23:16>(v6248)
  t740 = extract<15:8>(v6248)
  t741 = extract<63:56>(v6418)
  t742 = extract<55:48>(v6418)
  t743 = extract<47:40>(v6418)
  t744 = extract<39:32>(v6418)
  t745 = extract<31:24>(v6418)
  t746 = extract<23:16>(v6418)
  t747 = extract<15:8>(v6418)
  t748 = ((((v6536 == 0) ? 0x1 : 0x0) | 0x1) & 0xed)
  t749 = zext<?>(v6637)
  t750 = extract<63:56>(v6664)
  t751 = extract<55:48>(v6664)
  t752 = extract<47:40>(v6664)
  t753 = extract<39:32>(v6664)
  t754 = extract<31:24>(v6664)
  t755 = extract<23:16>(v6664)
  t756 = extract<15:8>(v6664)
  t757 = extract<63:56>(v6827)
  t758 = extract<55:48>(v6827)
  t759 = extract<47:40>(v6827)
  t760 = extract<39:32>(v6827)
  t761 = extract<31:24>(v6827)
  t762 = extract<23:16>(v6827)
  t763 = extract<15:8>(v6827)
  t764 = (0xbb736911 * v4741)
  t765 = (0x7dbd0c4d * v4741)
  t766 = extract<63:56>(v7121)
  t767 = extract<55:48>(v7121)
  t768 = extract<47:40>(v7121)
  t769 = extract<39:32>(v7121)
  t770 = extract<31:24>(v7121)
  t771 = extract<23:16>(v7121)
  t772 = extract<15:8>(v7121)
  t773 = extract<63:56>(v7692)
  t774 = extract<55:48>(v7692)
  t775 = extract<47:40>(v7692)
  t776 = extract<39:32>(v7692)
  t777 = extract<31:24>(v7692)
  t778 = extract<23:16>(v7692)
  t779 = extract<15:8>(v7692)
  t780 = extract<63:56>(v7732)
  t781 = extract<55:48>(v7732)
  t782 = extract<47:40>(v7732)
  t783 = extract<39:32>(v7732)
  t784 = extract<31:24>(v7732)
  t785 = extract<23:16>(v7732)
  t786 = extract<15:8>(v7732)
  t787 = extract<63:56>(v8004)
  t788 = extract<55:48>(v8004)
  t789 = extract<47:40>(v8004)
  t790 = extract<39:32>(v8004)
  t791 = extract<31:24>(v8004)
  t792 = extract<23:16>(v8004)
  t793 = extract<15:8>(v8004)
  t794 = extract<63:56>(v8113)
  t795 = extract<55:48>(v8113)
  t796 = extract<47:40>(v8113)
  t797 = extract<39:32>(v8113)
  t798 = extract<31:24>(v8113)
  t799 = extract<23:16>(v8113)
  t800 = extract<15:8>(v8113)
  t801 = extract<63:56>(v8049)
  t802 = extract<55:48>(v8049)
  t803 = extract<47:40>(v8049)
  t804 = extract<39:32>(v8049)
  t805 = extract<31:24>(v8049)
  t806 = extract<23:16>(v8049)
  t807 = extract<15:8>(v8049)
  t808 = extract<63:56>(v8206)
  t809 = extract<55:48>(v8206)
  t810 = extract<47:40>(v8206)
  t811 = extract<39:32>(v8206)
  t812 = extract<31:24>(v8206)
  t813 = extract<23:16>(v8206)
  t814 = extract<15:8>(v8206)
  t815 = extract<63:56>(v8379)
  t816 = extract<55:48>(v8379)
  t817 = extract<47:40>(v8379)
  t818 = extract<39:32>(v8379)
  t819 = extract<31:24>(v8379)
  t820 = extract<23:16>(v8379)
  t821 = extract<15:8>(v8379)
  t822 = ((v8384 == 0) ? 0x1 : 0x0)
  t823 = extract<63:56>(v8250)
  t824 = extract<55:48>(v8250)
  t825 = extract<47:40>(v8250)
  t826 = extract<39:32>(v8250)
  t827 = extract<31:24>(v8250)
  t828 = extract<23:16>(v8250)
  t829 = extract<15:8>(v8250)
  t830 = extract<63:56>(v8350)
  t831 = extract<55:48>(v8350)
  t832 = extract<47:40>(v8350)
  t833 = extract<39:32>(v8350)
  t834 = extract<31:24>(v8350)
  t835 = extract<23:16>(v8350)
  t836 = extract<15:8>(v8350)
  t837 = ((v8492 == 0) ? 0x1 : 0x0)
  t838 = ((v8565 == 0) ? 0x1 : 0x0)
  t839 = extract<63:56>(v8579)
  t840 = extract<55:48>(v8579)
  t841 = extract<47:40>(v8579)
  t842 = extract<39:32>(v8579)
  t843 = extract<31:24>(v8579)
  t844 = extract<23:16>(v8579)
  t845 = extract<15:8>(v8579)
  t846 = extract<63:56>(v8628)
  t847 = extract<55:48>(v8628)
  t848 = extract<47:40>(v8628)
  t849 = extract<39:32>(v8628)
  t850 = extract<31:24>(v8628)
  t851 = extract<23:16>(v8628)
  t852 = extract<15:8>(v8628)
  t853 = extract<31:0>(v8567)
  t854 = ((((v8565 == 0) ? 0x1 : 0x0) | (((v8492 == 0) ? 0x1 : 0x0) | ((v8384 == 0) ? 0x1 : 0x0))) & 0x2)
  t855 = zext<?>(v8979)
  t856 = extract<63:56>(v9039)
  t857 = extract<55:48>(v9039)
  t858 = extract<47:40>(v9039)
  t859 = extract<39:32>(v9039)
  t860 = extract<31:24>(v9039)
  t861 = extract<23:16>(v9039)
  t862 = extract<15:8>(v9039)
  t863 = extract<63:56>(v9062)
  t864 = extract<55:48>(v9062)
  t865 = extract<47:40>(v9062)
  t866 = extract<39:32>(v9062)
  t867 = extract<31:24>(v9062)
  t868 = extract<23:16>(v9062)
  t869 = extract<15:8>(v9062)
  t870 = extract<63:56>(v9083)
  t871 = extract<55:48>(v9083)
  t872 = extract<47:40>(v9083)
  t873 = extract<39:32>(v9083)
  t874 = extract<31:24>(v9083)
  t875 = extract<23:16>(v9083)
  t876 = extract<15:8>(v9083)
  t877 = extract<63:56>(v9106)
  t878 = extract<55:48>(v9106)
  t879 = extract<47:40>(v9106)
  t880 = extract<39:32>(v9106)
  t881 = extract<31:24>(v9106)
  t882 = extract<23:16>(v9106)
  t883 = extract<15:8>(v9106)
  t884 = (extract<31:0>(v9188) & 0x1)
  t885 = extract<63:56>(v9191)
  t886 = extract<55:48>(v9191)
  t887 = extract<47:40>(v9191)
  t888 = extract<39:32>(v9191)
  t889 = extract<31:24>(v9190)
  t890 = extract<23:16>(v9190)
  t891 = extract<15:8>(v9190)
  t892 = extract<63:56>(v9265)
  t893 = extract<55:48>(v9265)
  t894 = extract<47:40>(v9265)
  t895 = extract<39:32>(v9265)
  t896 = extract<31:24>(v9265)
  t897 = extract<23:16>(v9265)
  t898 = extract<15:8>(v9265)
  t899 = (((v9232 == 0) ? 0x1 : 0x0) & 0x2)
  t900 = zext<?>(v9292)
  t901 = extract<63:56>(v9296)
  t902 = extract<55:48>(v9296)
  t903 = extract<47:40>(v9296)
  t904 = extract<39:32>(v9296)
  t905 = extract<31:24>(v9296)
  t906 = extract<23:16>(v9296)
  t907 = extract<15:8>(v9296)
  t908 = extract<63:56>(v9393)
  t909 = extract<55:48>(v9393)
  t910 = extract<47:40>(v9393)
  t911 = extract<39:32>(v9393)
  t912 = extract<31:24>(v9393)
  t913 = extract<23:16>(v9393)
  t914 = extract<15:8>(v9393)
  t915 = extract<63:56>(v9661)
  t916 = extract<55:48>(v9661)
  t917 = extract<47:40>(v9661)
  t918 = extract<39:32>(v9661)
  t919 = extract<31:24>(v9661)
  t920 = extract<23:16>(v9661)
  t921 = extract<15:8>(v9661)
  t922 = extract<63:56>(v10956)
  t923 = extract<55:48>(v10956)
  t924 = extract<47:40>(v10956)
  t925 = extract<39:32>(v10956)
  t926 = extract<31:24>(v10956)
  t927 = extract<23:16>(v10956)
  t928 = extract<15:8>(v10956)
  t929 = extract<63:56>(v10969)
  t930 = extract<55:48>(v10969)
  t931 = extract<47:40>(v10969)
  t932 = extract<39:32>(v10969)
  t933 = extract<31:24>(v10969)
  t934 = extract<23:16>(v10969)
  t935 = extract<15:8>(v10969)
  t936 = extract<63:56>(v10982)
  t937 = extract<55:48>(v10982)
  t938 = extract<47:40>(v10982)
  t939 = extract<39:32>(v10982)
  t940 = extract<31:24>(v10982)
  t941 = extract<23:16>(v10982)
  t942 = extract<15:8>(v10982)
  t943 = extract<63:56>(v10995)
  t944 = extract<55:48>(v10995)
  t945 = extract<47:40>(v10995)
  t946 = extract<39:32>(v10995)
  t947 = extract<31:24>(v10995)
  t948 = extract<23:16>(v10995)
  t949 = extract<15:8>(v10995)
  t950 = extract<63:56>(v11008)
  t951 = extract<55:48>(v11008)
  t952 = extract<47:40>(v11008)
  t953 = extract<39:32>(v11008)
  t954 = extract<31:24>(v11008)
  t955 = extract<23:16>(v11008)
  t956 = extract<15:8>(v11008)
  t957 = extract<63:56>(v11047)
  t958 = extract<55:48>(v11047)
  t959 = extract<47:40>(v11047)
  t960 = extract<39:32>(v11047)
  t961 = extract<31:24>(v11047)
  t962 = extract<23:16>(v11047)
  t963 = extract<15:8>(v11047)
  t964 = extract<63:56>(v11060)
  t965 = extract<55:48>(v11060)
  t966 = extract<47:40>(v11060)
  t967 = extract<39:32>(v11060)
  t968 = extract<31:24>(v11060)
  t969 = extract<23:16>(v11060)
  t970 = extract<15:8>(v11060)
  t971 = (v11593 - v11600)
  t972 = (extract<31:0>(v11612) & extract<31:0>(v11513))
  t973 = extract<63:56>(v11622)
  t974 = extract<55:48>(v11622)
  t975 = extract<47:40>(v11622)
  t976 = extract<39:32>(v11622)
  t977 = extract<31:24>(v11622)
  t978 = extract<23:16>(v11622)
  t979 = extract<15:8>(v11622)
  t980 = (0x1 & ((v11679 == 1) ? 0x1 : 0x0))
  t981 = zext<?>(v11851)
  t982 = (extract<31:0>(v11855) & v11852)
  t983 = extract<63:56>(v11893)
  t984 = extract<55:48>(v11893)
  t985 = extract<47:40>(v11893)
  t986 = extract<39:32>(v11893)
  t987 = extract<31:24>(v11893)
  t988 = extract<23:16>(v11893)
  t989 = extract<15:8>(v11893)
  t990 = extract<63:56>(v11858)
  t991 = extract<55:48>(v11858)
  t992 = extract<47:40>(v11858)
  t993 = extract<39:32>(v11858)
  t994 = extract<31:24>(v11857)
  t995 = extract<23:16>(v11857)
  t996 = extract<15:8>(v11857)
  t997 = extract<63:56>(v12213)
  t998 = extract<55:48>(v12213)
  t999 = extract<47:40>(v12213)
  t1000 = extract<39:32>(v12213)
  t1001 = extract<31:24>(v12213)
  t1002 = extract<23:16>(v12213)
  t1003 = extract<15:8>(v12213)
  t1004 = extract<63:56>(v12252)
  t1005 = extract<55:48>(v12252)
  t1006 = extract<47:40>(v12252)
  t1007 = extract<39:32>(v12252)
  t1008 = extract<31:24>(v12252)
  t1009 = extract<23:16>(v12252)
  t1010 = extract<15:8>(v12252)
  t1011 = extract<63:56>(v12354)
  t1012 = extract<55:48>(v12354)
  t1013 = extract<47:40>(v12354)
  t1014 = extract<39:32>(v12354)
  t1015 = extract<31:24>(v12354)
  t1016 = extract<23:16>(v12354)
  t1017 = extract<15:8>(v12354)
  t1018 = extract<63:56>(v12463)
  t1019 = extract<55:48>(v12463)
  t1020 = extract<47:40>(v12463)
  t1021 = extract<39:32>(v12463)
  t1022 = extract<31:24>(v12463)
  t1023 = extract<23:16>(v12463)
  t1024 = extract<15:8>(v12463)
  t1025 = extract<63:56>(v12556)
  t1026 = extract<55:48>(v12556)
  t1027 = extract<47:40>(v12556)
  t1028 = extract<39:32>(v12556)
  t1029 = extract<31:24>(v12556)
  t1030 = extract<23:16>(v12556)
  t1031 = extract<15:8>(v12556)
  t1032 = ((((v8492 == 0) ? 0x1 : 0x0) | (((v8565 == 0) ? 0x1 : 0x0) | ((v8384 == 0) ? 0x1 : 0x0))) & 0x2)
  t1033 = zext<?>(v12619)
  t1034 = extract<63:56>(v12634)
  t1035 = extract<55:48>(v12634)
  t1036 = extract<47:40>(v12634)
  t1037 = extract<39:32>(v12634)
  t1038 = extract<31:24>(v12634)
  t1039 = extract<23:16>(v12634)
  t1040 = extract<15:8>(v12634)
  t1041 = extract<63:56>(v12719)
  t1042 = extract<55:48>(v12719)
  t1043 = extract<47:40>(v12719)
  t1044 = extract<39:32>(v12719)
  t1045 = extract<31:24>(v12719)
  t1046 = extract<23:16>(v12719)
  t1047 = extract<15:8>(v12719)
  t1048 = extract<63:56>(v12748)
  t1049 = extract<55:48>(v12748)
  t1050 = extract<47:40>(v12748)
  t1051 = extract<39:32>(v12748)
  t1052 = extract<31:24>(v12748)
  t1053 = extract<23:16>(v12748)
  t1054 = extract<15:8>(v12748)
  t1055 = extract<63:56>(v12767)
  t1056 = extract<55:48>(v12767)
  t1057 = extract<47:40>(v12767)
  t1058 = extract<39:32>(v12767)
  t1059 = extract<31:24>(v12767)
  t1060 = extract<23:16>(v12767)
  t1061 = extract<15:8>(v12767)
  t1062 = extract<63:56>(v12796)
  t1063 = extract<55:48>(v12796)
  t1064 = extract<47:40>(v12796)
  t1065 = extract<39:32>(v12796)
  t1066 = extract<31:24>(v12796)
  t1067 = extract<23:16>(v12796)
  t1068 = extract<15:8>(v12796)
  t1069 = extract<63:56>(v12906)
  t1070 = extract<55:48>(v12906)
  t1071 = extract<47:40>(v12906)
  t1072 = extract<39:32>(v12906)
  t1073 = extract<31:24>(v12906)
  t1074 = extract<23:16>(v12906)
  t1075 = extract<15:8>(v12906)
  t1076 = extract<63:56>(v12409)
  t1077 = extract<55:48>(v12409)
  t1078 = extract<47:40>(v12409)
  t1079 = extract<39:32>(v12409)
  t1080 = extract<31:24>(v12409)
  t1081 = extract<23:16>(v12409)
  t1082 = extract<15:8>(v12409)
  t1083 = extract<63:56>(v13005)
  t1084 = extract<55:48>(v13005)
  t1085 = extract<47:40>(v13005)
  t1086 = extract<39:32>(v13005)
  t1087 = extract<31:24>(v13005)
  t1088 = extract<23:16>(v13005)
  t1089 = extract<15:8>(v13005)
  t1090 = extract<63:56>(v13040)
  t1091 = extract<55:48>(v13040)
  t1092 = extract<47:40>(v13040)
  t1093 = extract<39:32>(v13040)
  t1094 = extract<31:24>(v13040)
  t1095 = extract<23:16>(v13040)
  t1096 = extract<15:8>(v13040)
  t1097 = extract<63:56>(v13205)
  t1098 = extract<55:48>(v13205)
  t1099 = extract<47:40>(v13205)
  t1100 = extract<39:32>(v13205)
  t1101 = extract<31:24>(v13205)
  t1102 = extract<23:16>(v13205)
  t1103 = extract<15:8>(v13205)
  t1104 = extract<63:56>(v13297)
  t1105 = extract<55:48>(v13297)
  t1106 = extract<47:40>(v13297)
  t1107 = extract<39:32>(v13297)
  t1108 = extract<31:24>(v13297)
  t1109 = extract<23:16>(v13297)
  t1110 = extract<15:8>(v13297)
  t1111 = extract<63:56>(v13330)
  t1112 = extract<55:48>(v13330)
  t1113 = extract<47:40>(v13330)
  t1114 = extract<39:32>(v13330)
  t1115 = extract<31:24>(v13330)
  t1116 = extract<23:16>(v13330)
  t1117 = extract<15:8>(v13330)
  t1118 = extract<63:56>(v13567)
  t1119 = extract<55:48>(v13567)
  t1120 = extract<47:40>(v13567)
  t1121 = extract<39:32>(v13567)
  t1122 = extract<31:24>(v13567)
  t1123 = extract<23:16>(v13567)
  t1124 = extract<15:8>(v13567)
  t1125 = extract<63:56>(v13525)
  t1126 = extract<55:48>(v13525)
  t1127 = extract<47:40>(v13525)
  t1128 = extract<39:32>(v13525)
  t1129 = extract<31:24>(v13525)
  t1130 = extract<23:16>(v13525)
  t1131 = extract<15:8>(v13525)
  t1132 = extract<63:56>(v13559)
  t1133 = extract<55:48>(v13559)
  t1134 = extract<47:40>(v13559)
  t1135 = extract<39:32>(v13559)
  t1136 = extract<31:24>(v13559)
  t1137 = extract<23:16>(v13559)
  t1138 = extract<15:8>(v13559)
  t1139 = (v13717 & v13702)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814259ea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816c8f1f: mov rbp, rsp
    rbp = v2770;

    // 0x1816c8f29: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1816c8f47: sub rcx, rax
    rcx = t1;

    // 0x1816c8f4a: mov r8, rcx
    r8 = v2809;

    // 0x1816c8f4d: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1816c8f78: mov r9, rdx
    r9 = v2852;

    // 0x1816c8f89: mov rdx, rsi
    rdx = v2805;

    // 0x1816c8f93: mov rcx, rdx
    rcx = v2878;

    // 0x1816c8f9a: mov rdi, rdx
    rdi = v2878;

    // 0x1816c8fb3: mov r8, rdi
    r8 = v2929;

    // 0x1816c8fc0: mov rdx, rsi
    rdx = v2805;

    // 0x1816c8fc3: mov rdi, rsi
    rdi = v2805;

    // 0x1816c8fcd: mov rcx, rdx
    rcx = v2948;

    // 0x1816c8fd4: mov rsi, rdx
    rsi = v2948;

    // 0x1816c8fe8: mov r9, r8
    r9 = v2933;

    // 0x1816c9002: mov rsi, rdi
    rsi = v2939;

    // 0x1816c9005: mov r8, rdi
    r8 = v2939;

    // 0x1816c9016: mov rcx, rsi
    rcx = v3030;

    // 0x1816c901d: mov rdi, rsi
    rdi = v3030;

    // 0x1816c9054: mov rsi, r8
    rsi = v3010;

    // 0x1816c905e: mov rcx, rsi
    rcx = v3124;

    // 0x1816c9065: mov rdi, rsi
    rdi = v3124;

    // 0x1816c9086: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1816c90b5: mov r9, rcx
    r9 = v3233;

    // 0x1816c90c6: mov rdx, rsi
    rdx = v3181;

    // 0x1816c90c9: xor rdx, rax
    rdx = v3248;

    // 0x1816c90d0: mov rcx, rdx
    rcx = v3259;

    // 0x1816c90d7: mov rdi, rdx
    rdi = v3259;

    // 0x1816c90e8: mov r8, rdi
    r8 = v3295;

    // 0x1816c90f5: mov rdx, rsi
    rdx = v3181;

    // 0x1816c90f8: mov rdi, rsi
    rdi = v3181;

    // 0x1816c90fb: xor rdx, rax
    rdx = v3301;

    // 0x1816c9102: mov rcx, rdx
    rcx = v3314;

    // 0x1816c9109: mov rsi, rdx
    rsi = v3314;

    // 0x1816c911d: mov r11, r8
    r11 = v3299;

    // 0x1816c9137: mov rsi, rdi
    rsi = v3305;

    // 0x1816c913a: mov r8, rdi
    r8 = v3305;

    // 0x1816c9144: xor rsi, rdx
    rsi = v3372;

    // 0x1816c914b: mov rcx, rsi
    rcx = v3396;

    // 0x1816c9152: mov rdi, rsi
    rdi = v3396;

    // 0x1816c9187: mov rsi, r8
    rsi = v3376;

    // 0x1816c918a: xor rsi, rdx
    rsi = v3472;

    // 0x1816c9191: mov rcx, rsi
    rcx = v3483;

    // 0x1816c9198: mov rdi, rsi
    rdi = v3483;

    // 0x1816c91d5: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1816c91e7: mov rsi, rax
    rsi = v3574;

    // 0x1816c91ea: xor rsi, rdx
    rsi = t2;

    // 0x1816c91ed: imul rsi, rdx
    rsi = t3;

    // 0x1816c91f1: mov rcx, rsi
    rcx = v3587;

    // 0x1816c91f4: shr rcx, 0x3c
    rcx = t4;

    // 0x1816c91f8: mov r15, rsi
    r15 = v3587;

    // 0x1816c91fb: shr r15, 0x20
    r15 = t5;

    // 0x1816c91ff: shr r15, cl
    r15 = t6;

    // 0x1816c920c: mov r8, rax
    r8 = v3574;

    // 0x1816c920f: xor r8, rdi
    r8 = t7;

    // 0x1816c9212: imul r8, rdi
    r8 = t8;

    // 0x1816c9216: mov rcx, r8
    rcx = v3627;

    // 0x1816c9219: shr rcx, 0x3c
    rcx = t9;

    // 0x1816c921d: mov r9, r8
    r9 = v3627;

    // 0x1816c9220: shr r9, 0x20
    r9 = t10;

    // 0x1816c9224: shr r9, cl
    r9 = t11;

    // 0x1816c9227: xor r15, rsi
    r15 = t12;

    // 0x1816c922a: imul r15, rdx
    r15 = t13;

    // 0x1816c922e: xor r9, r8
    r9 = t14;

    // 0x1816c9231: imul r9, rdi
    r9 = t15;

    // 0x1816c9235: xor r9, r15
    r9 = t16;

    // 0x1816c9242: xor rcx, r9
    rcx = t17;

    // 0x1816c925e: mov rsi, rax
    rsi = v3574;

    // 0x1816c9261: xor rsi, rdx
    rsi = t18;

    // 0x1816c9264: imul rsi, rdx
    rsi = t19;

    // 0x1816c9268: mov rcx, rsi
    rcx = v3731;

    // 0x1816c926b: shr rcx, 0x3c
    rcx = t20;

    // 0x1816c926f: mov rdi, rsi
    rdi = v3731;

    // 0x1816c9272: shr rdi, 0x20
    rdi = t21;

    // 0x1816c9276: shr rdi, cl
    rdi = t22;

    // 0x1816c9279: xor rdi, rsi
    rdi = t23;

    // 0x1816c927c: imul rdi, rdx
    rdi = t24;

    // 0x1816c9280: xor rdi, r15
    rdi = t25;

    // 0x1816c9290: xor rcx, rdi
    rcx = t26;

    // 0x1816c929a: sete r13b
    r13 = t27;

    // 0x1816c92ac: xor rax, rdx
    rax = t28;

    // 0x1816c92af: imul rax, rdx
    rax = t29;

    // 0x1816c92b3: mov rcx, rax
    rcx = v3823;

    // 0x1816c92b6: shr rcx, 0x3c
    rcx = t30;

    // 0x1816c92ba: mov rdi, rax
    rdi = v3823;

    // 0x1816c92bd: shr rdi, 0x20
    rdi = t31;

    // 0x1816c92c1: shr rdi, cl
    rdi = t32;

    // 0x1816c92c4: xor rdi, rax
    rdi = t33;

    // 0x1816c92c7: imul rdi, rdx
    rdi = t34;

    // 0x1816c92cb: xor rdi, r15
    rdi = t35;

    // 0x1816c92db: xor rdx, rdi
    rdx = t36;

    // 0x1816c92e5: sete r14b
    r14 = t37;

    // 0x1816c92fa: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2792;

    // 0x1816c9301: mov rdi, r11
    rdi = v3912;

    // 0x1816c9304: xor rdi, rsi
    rdi = t38;

    // 0x1816c9307: imul rdi, rsi
    rdi = t39;

    // 0x1816c930b: mov rcx, rdi
    rcx = v3923;

    // 0x1816c930e: shr rcx, 0x3c
    rcx = t40;

    // 0x1816c9312: mov rdx, rdi
    rdx = v3923;

    // 0x1816c9315: shr rdx, 0x20
    rdx = t41;

    // 0x1816c9319: shr rdx, cl
    rdx = t42;

    // 0x1816c9326: mov r9, r11
    r9 = v3912;

    // 0x1816c9329: xor r9, r8
    r9 = t43;

    // 0x1816c932c: imul r9, r8
    r9 = t44;

    // 0x1816c9330: mov rcx, r9
    rcx = v3963;

    // 0x1816c9333: shr rcx, 0x3c
    rcx = t45;

    // 0x1816c9337: mov rax, r9
    rax = v3963;

    // 0x1816c933a: shr rax, 0x20
    rax = t46;

    // 0x1816c933e: shr rax, cl
    rax = t47;

    // 0x1816c9341: xor rdx, rdi
    rdx = t48;

    // 0x1816c9344: imul rdx, rsi
    rdx = t49;

    // 0x1816c9348: xor rax, r9
    rax = t50;

    // 0x1816c934b: imul rax, r8
    rax = t51;

    // 0x1816c934f: xor rdx, rax
    rdx = t52;

    // 0x1816c9352: mov r8, rax
    r8 = v4010;

    // 0x1816c9362: sete al
    rax = t53;

    // 0x1816c9372: mov rsi, r11
    rsi = v3912;

    // 0x1816c9375: xor rsi, rdx
    rsi = t54;

    // 0x1816c9378: imul rsi, rdx
    rsi = t55;

    // 0x1816c937c: mov rcx, rsi
    rcx = v4050;

    // 0x1816c937f: shr rcx, 0x3c
    rcx = t56;

    // 0x1816c9383: mov rdi, rsi
    rdi = v4050;

    // 0x1816c9386: shr rdi, 0x20
    rdi = t57;

    // 0x1816c938a: shr rdi, cl
    rdi = t58;

    // 0x1816c938d: xor rdi, rsi
    rdi = t59;

    // 0x1816c9390: imul rdi, rdx
    rdi = t60;

    // 0x1816c9394: xor rdi, r8
    rdi = t61;

    // 0x1816c9397: mov r9, r8
    r9 = v4021;

    // 0x1816c93ab: sete r8b
    r8 = t62;

    // 0x1816c93bd: mov rsi, r11
    rsi = v3912;

    // 0x1816c93c0: xor rsi, rdx
    rsi = t63;

    // 0x1816c93c3: imul rsi, rdx
    rsi = t64;

    // 0x1816c93c7: mov rcx, rsi
    rcx = v4137;

    // 0x1816c93ca: shr rcx, 0x3c
    rcx = t65;

    // 0x1816c93ce: mov rdi, rsi
    rdi = v4137;

    // 0x1816c93d1: shr rdi, 0x20
    rdi = t66;

    // 0x1816c93d5: shr rdi, cl
    rdi = t67;

    // 0x1816c93d8: xor rdi, rsi
    rdi = t68;

    // 0x1816c93db: imul rdi, rdx
    rdi = t69;

    // 0x1816c93df: xor rdi, r9
    rdi = t70;

    // 0x1816c93ef: sete dil
    rdi = t71;

    // 0x1816c93f7: mov sil, byte ptr [rbp - 0x38]
    rsi = t72;

    // 0x1816c93fb: mov ecx, esi
    rcx = t73;

    // 0x1816c93fd: mov r9, qword ptr [rbp - 0x18]
    r9 = v2852;

    // 0x1816c9401: or cl, r9b
    rcx = t74;

    // 0x1816c9404: or cl, byte ptr [rbp - 0x10]
    rcx = t75;

    // 0x1816c940a: mov r10, qword ptr [rbp - 0x98]
    r10 = v2819;

    // 0x1816c9417: mov edx, r8d
    rdx = t76;

    // 0x1816c941a: and dl, dil
    rdx = t77;

    // 0x1816c941d: and dl, al
    rdx = t78;

    // 0x1816c941f: movzx edx, dl
    rdx = t79;

    // 0x1816c9431: mov al, byte ptr [rbp - 0x20]
    rax = t80;

    // 0x1816c9434: and al, r14b
    rax = t81;

    // 0x1816c944e: mov rax, rsi
    rax = v4326;

    // 0x1816c9454: mov rdi, rax
    rdi = v4337;

    // 0x1816c9457: mov rcx, rdx
    rcx = v4338;

    // 0x1816c9468: add rcx, rax
    rcx = v4348;

    // 0x1816c9483: mov rax, rsi
    rax = v4326;

    // 0x1816c9489: add rdx, r8
    rdx = v4362;

    // 0x1816c9496: add rax, rsi
    rax = v4383;

    // 0x1816c94aa: adc rsi, rdx
    rsi = v4404;

    // 0x1816c94be: add rsi, rdi
    rsi = v4425;

    // 0x1816c94d2: adc rdx, rcx
    rdx = v4446;

    // 0x1816c9502: mov rcx, r11
    rcx = v3912;

    // 0x1816c9505: shr rcx, 0x26
    rcx = t82;

    // 0x1816c9509: lea rax, [r11 + 8]
    rax = t83;

    // 0x1816c9517: and rax, rdi
    rax = t84;

    // 0x1816c951e: adc ecx, 0
    rcx = t85;

    // 0x1816c9521: shl rcx, 0x26
    rcx = t86;

    // 0x1816c952c: sub rax, r11
    rax = t87;

    // 0x1816c952f: add rax, rcx
    rax = t88;

    // 0x1816c953f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1816c9561: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1816c956c: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1816c9575: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1816c9581: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1816c958d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1816c9599: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1816c95a8: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1816c95b7: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1816c95c6: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1816c95e4: mov edx, dword ptr [r12 + 0x178]
    rdx = t89;

    // 0x1816c9610: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2907;

    // 0x1816c962f: mov r13, r9
    r13 = v4205;

    // 0x1816c9636: mov rdx, rcx
    rdx = v4815;

    // 0x1816c9639: mov rax, rdi
    rax = v4512;

    // 0x1816c965a: add rdi, rcx
    rdi = v4867;

    // 0x1816c965d: mov rcx, rsi
    rcx = v4650;

    // 0x1816c968d: mov r14, r10
    r14 = v4223;

    // 0x1816c96ba: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2939;

    // 0x1816c96c8: mov rcx, rdx
    rcx = v4977;

    // 0x1816c96cf: mov rax, rdx
    rax = v4977;

    // 0x1816c9748: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3305;

    // 0x1816c974f: xor r9, rsi
    r9 = v5115;

    // 0x1816c9756: mov rcx, r9
    rcx = v5126;

    // 0x1816c975d: mov rdi, r9
    rdi = v5126;

    // 0x1816c9785: mov rax, qword ptr [rbp - 0x10]
    rax = v3233;

    // 0x1816c979a: sub rcx, rdx
    rcx = v5219;

    // 0x1816c97a1: add rcx, rdx
    rcx = v5071;

    // 0x1816c97a4: mov rdx, rdi
    rdx = v5181;

    // 0x1816c97a7: sub rdx, rcx
    rdx = v5241;

    // 0x1816c97b7: mov rdi, r14
    rdi = v4929;

    // 0x1816c97d8: add r11, rcx
    r11 = v5233;

    // 0x1816c97db: mov ecx, dword ptr [rbp - 0x60]
    rcx = t90;

    // 0x1816c97de: and cl, byte ptr [rbp - 0x20]
    rcx = t91;

    // 0x1816c97e4: and cl, al
    rcx = t92;

    // 0x1816c97e9: mov r10, qword ptr [rbp - 0x88]
    r10 = v3897;

    // 0x1816c97fd: mov r8, qword ptr [rbp - 0x70]
    r8 = v3574;

    // 0x1816c9801: xor r8, rdx
    r8 = t93;

    // 0x1816c9804: imul r8, rdx
    r8 = t94;

    // 0x1816c9808: mov rcx, r8
    rcx = v5343;

    // 0x1816c980b: shr rcx, 0x3c
    rcx = t95;

    // 0x1816c980f: mov rsi, r8
    rsi = v5343;

    // 0x1816c9812: shr rsi, 0x20
    rsi = t96;

    // 0x1816c9816: shr rsi, cl
    rsi = t97;

    // 0x1816c9819: xor rsi, r8
    rsi = t98;

    // 0x1816c981c: imul rsi, rdx
    rsi = t99;

    // 0x1816c9820: xor rsi, r15
    rsi = t100;

    // 0x1816c9823: mov rdx, rsi
    rdx = v5383;

    // 0x1816c9838: sub r15, r11
    r15 = v5412;

    // 0x1816c9843: sub rdx, r11
    rdx = v5390;

    // 0x1816c9846: sub rdx, r15
    rdx = v5428;

    // 0x1816c9853: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x1816c985a: mov r8, rax
    r8 = v5446;

    // 0x1816c985d: xor r8, rsi
    r8 = t101;

    // 0x1816c9860: imul r8, rsi
    r8 = t102;

    // 0x1816c9864: mov rcx, r8
    rcx = v5457;

    // 0x1816c9867: shr rcx, 0x3c
    rcx = t103;

    // 0x1816c986b: mov rbx, r8
    rbx = v5457;

    // 0x1816c986e: shr rbx, 0x20
    rbx = t104;

    // 0x1816c9872: shr rbx, cl
    rbx = t105;

    // 0x1816c987f: add r9, rdx
    r9 = t106;

    // 0x1816c9882: xor rbx, r8
    rbx = t107;

    // 0x1816c9885: imul rbx, rsi
    rbx = t108;

    // 0x1816c9889: xor rbx, qword ptr [rbp - 0x68]
    rbx = t109;

    // 0x1816c98a0: add rcx, r11
    rcx = v5294;

    // 0x1816c98a3: mov rdx, rbx
    rdx = v5507;

    // 0x1816c98a6: sub rdx, r11
    rdx = v5550;

    // 0x1816c98a9: sub rdx, r15
    rdx = v5552;

    // 0x1816c98ac: sub rdx, r9
    rdx = v5560;

    // 0x1816c98af: mov sil, byte ptr [rbp - 0x50]
    rsi = t110;

    // 0x1816c98b3: and sil, byte ptr [rbp - 3]
    rsi = t111;

    // 0x1816c98b7: and sil, byte ptr [rbp - 0x58]
    rsi = t112;

    // 0x1816c98bb: movzx r9d, sil
    r9 = t113;

    // 0x1816c98bf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2852;

    // 0x1816c98d3: sub r8, rcx
    r8 = v5612;

    // 0x1816c98de: mov r11, rsi
    r11 = v5622;

    // 0x1816c98e1: sub rdx, r8
    rdx = v5568;

    // 0x1816c98ee: add rsi, rdx
    rsi = t114;

    // 0x1816c98f1: add rcx, qword ptr [rbp - 0xb8]
    rcx = v4611;

    // 0x1816c98f8: add rcx, r8
    rcx = v5648;

    // 0x1816c990c: add rdx, rsi
    rdx = v5666;

    // 0x1816c9913: mov r8, rax
    r8 = v5446;

    // 0x1816c9916: mov rcx, rax
    rcx = v5446;

    // 0x1816c9919: mov rax, qword ptr [rbp - 0xd0]
    rax = v4637;

    // 0x1816c9920: sub rcx, rax
    rcx = t115;

    // 0x1816c9923: or r14, r10
    r14 = v5325;

    // 0x1816c992a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4624;

    // 0x1816c992e: sub rdx, rax
    rdx = t116;

    // 0x1816c9931: sub rdx, rcx
    rdx = v5724;

    // 0x1816c9938: add rdx, rcx
    rdx = v5718;

    // 0x1816c993b: add rax, rdx
    rax = v5701;

    // 0x1816c9941: mov rcx, r9
    rcx = v5598;

    // 0x1816c9948: add rdx, rax
    rdx = v5752;

    // 0x1816c994f: mov r9, qword ptr [rbp - 0x28]
    r9 = v5098;

    // 0x1816c9953: mov rax, qword ptr [rbp - 0xe0]
    rax = v4663;

    // 0x1816c995a: sub r9, rax
    r9 = t117;

    // 0x1816c995d: mov rdx, rcx
    rdx = v5768;

    // 0x1816c9960: mov rsi, rcx
    rsi = v5768;

    // 0x1816c9967: or rdx, r11
    rdx = v5628;

    // 0x1816c9976: add r9, rax
    r9 = v5795;

    // 0x1816c997d: mov rcx, r8
    rcx = v5697;

    // 0x1816c9980: mov r9, r8
    r9 = v5697;

    // 0x1816c9983: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4676;

    // 0x1816c998a: sub rcx, r8
    rcx = t118;

    // 0x1816c998d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4276;

    // 0x1816c9991: or rdx, qword ptr [rbp - 0x10]
    rdx = v5201;

    // 0x1816c99aa: mov rbx, rdi
    rbx = v5261;

    // 0x1816c99ad: add r8, rcx
    r8 = v5876;

    // 0x1816c99b0: sub rdx, r8
    rdx = t119;

    // 0x1816c99bd: add r15, rdx
    r15 = t120;

    // 0x1816c99c4: sub r13, r8
    r13 = t121;

    // 0x1816c99c7: sub r13, r15
    r13 = v5951;

    // 0x1816c99ca: add rcx, r15
    rcx = v5947;

    // 0x1816c99cd: add r15, r8
    r15 = v5921;

    // 0x1816c99d4: add rcx, r13
    rcx = v5983;

    // 0x1816c99d7: add r15, r13
    r15 = v5975;

    // 0x1816c99e1: add r15, rcx
    r15 = v5995;

    // 0x1816c99e4: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4796;

    // 0x1816c99eb: mov rax, rdi
    rax = v6023;

    // 0x1816c99fb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4779;

    // 0x1816c99ff: mov rdx, rsi
    rdx = v6036;

    // 0x1816c9a08: mov r10, rdi
    r10 = v6023;

    // 0x1816c9a0b: sub r10, rsi
    r10 = v6055;

    // 0x1816c9a2c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4689;

    // 0x1816c9a33: sub r10, r8
    r10 = t122;

    // 0x1816c9a36: add r10, rdi
    r10 = v6135;

    // 0x1816c9a46: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4572;

    // 0x1816c9a4d: sub rdx, r9
    rdx = t123;

    // 0x1816c9a50: add rdx, rax
    rdx = t124;

    // 0x1816c9a5d: add rcx, rdx
    rcx = t125;

    // 0x1816c9a60: mov r13, r14
    r13 = v5711;

    // 0x1816c9a6b: add rcx, r9
    rcx = v5874;

    // 0x1816c9a78: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5085;

    // 0x1816c9a82: add rdx, rdx
    rdx = v6217;

    // 0x1816c9a85: mov rsi, rbx
    rsi = v6215;

    // 0x1816c9a88: sub rsi, rdx
    rsi = v6232;

    // 0x1816c9a8b: mov r11, qword ptr [rbp - 0x18]
    r11 = v5820;

    // 0x1816c9a93: add r10, r8
    r10 = v6133;

    // 0x1816c9aa0: add rdx, rsi
    rdx = v6256;

    // 0x1816c9aa3: mov r8, rbx
    r8 = v6215;

    // 0x1816c9aaa: mov r9, rbx
    r9 = v6215;

    // 0x1816c9ac2: add rbx, r14
    rbx = v6291;

    // 0x1816c9ada: add rsi, r14
    rsi = v6291;

    // 0x1816c9b02: sub rdx, rcx
    rdx = t126;

    // 0x1816c9b05: add rdx, rax
    rdx = t127;

    // 0x1816c9b0c: add rdx, rcx
    rdx = v6205;

    // 0x1816c9b0f: mov r8, qword ptr [rbp - 0x10]
    r8 = v5201;

    // 0x1816c9b13: or r8, qword ptr [rbp - 0x48]
    r8 = v3187;

    // 0x1816c9b17: or r8, r13
    r8 = v6188;

    // 0x1816c9b1a: mov r13, qword ptr [rbp - 0x80]
    r13 = v4276;

    // 0x1816c9b1e: or r11, r13
    r11 = v6442;

    // 0x1816c9b21: or r11, r8
    r11 = v6435;

    // 0x1816c9b3c: add rsi, rcx
    rsi = v6464;

    // 0x1816c9b51: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2819;

    // 0x1816c9b5b: mov rax, qword ptr [rbp - 0x100]
    rax = v4702;

    // 0x1816c9b62: sub rax, rdi
    rax = t128;

    // 0x1816c9b6f: add r11, rax
    r11 = t129;

    // 0x1816c9b72: mov rax, qword ptr [rbp - 0x138]
    rax = v3879;

    // 0x1816c9b79: or rax, qword ptr [rbp - 0x150]
    rax = t130;

    // 0x1816c9b8d: or rax, qword ptr [rbp - 0x168]
    rax = t131;

    // 0x1816c9b94: mov rax, qword ptr [rbp - 0x20]
    rax = v5678;

    // 0x1816c9b9c: mov rax, qword ptr [rbp - 0x30]
    rax = v5774;

    // 0x1816c9ba5: mov rax, qword ptr [rbp - 0x28]
    rax = v5853;

    // 0x1816c9bce: setne dl
    rdx = t132;

    // 0x1816c9bd1: or dl, cl
    rdx = t133;

    // 0x1816c9bd3: and dl, r9b
    rdx = t134;

    // 0x1816c9bd6: movzx edx, dl
    rdx = t135;

    // 0x1816c9bd9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5820;

    // 0x1816c9bdd: or rdx, rsi
    rdx = v6639;

    // 0x1816c9be0: imul rdx, r11
    rdx = t136;

    // 0x1816c9bf1: add rcx, rdx
    rcx = t137;

    // 0x1816c9c16: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2939;

    // 0x1816c9c1d: add rdx, rcx
    rdx = v6702;

    // 0x1816c9c20: mov r10, r13
    r10 = v6442;

    // 0x1816c9c23: or r8, r13
    r8 = v6442;

    // 0x1816c9c2a: add rcx, qword ptr [rbp - 0x40]
    rcx = v4779;

    // 0x1816c9c2e: sub rcx, r8
    rcx = v6725;

    // 0x1816c9c31: add r8, rax
    r8 = v6685;

    // 0x1816c9c45: mov r11, rsi
    r11 = v6641;

    // 0x1816c9c48: add rax, rcx
    rax = v6759;

    // 0x1816c9c53: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4715;

    // 0x1816c9c5a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5155;

    // 0x1816c9c61: sub rcx, rdx
    rcx = v6784;

    // 0x1816c9c70: mov r13, qword ptr [rbp - 0x50]
    r13 = v5768;

    // 0x1816c9c74: or rax, r13
    rax = v6807;

    // 0x1816c9c77: imul rax, rcx
    rax = v6788;

    // 0x1816c9c7b: add rax, rdx
    rax = v6823;

    // 0x1816c9c86: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4448;

    // 0x1816c9c8d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4728;

    // 0x1816c9c98: mov rax, qword ptr [rbp - 0x118]
    rax = v4427;

    // 0x1816c9ca2: add rdx, rcx
    rdx = v6850;

    // 0x1816c9ca5: add rdx, qword ptr [rbp - 0x128]
    rdx = v4469;

    // 0x1816c9ce4: mov edi, dword ptr [rbp - 0x8c]
    rdi = t89;

    // 0x1816c9cea: imul edx, edi
    rdx = t138;

    // 0x1816c9ced: xor rdx, rcx
    rdx = t139;

    // 0x1816c9cf4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3305;

    // 0x1816c9cfb: sub rcx, rdx
    rcx = t140;

    // 0x1816c9d05: or rax, r10
    rax = v6968;

    // 0x1816c9d08: imul rax, rcx
    rax = v6958;

    // 0x1816c9d0c: add rax, rdx
    rax = t141;

    // 0x1816c9d61: imul r9d, edi
    r9 = t142;

    // 0x1816c9d65: xor r9, rdx
    r9 = t143;

    // 0x1816c9d68: sub r9, rax
    r9 = t144;

    // 0x1816c9d6b: mov r15, qword ptr [rbp - 0x58]
    r15 = v5711;

    // 0x1816c9d73: sub rsi, rax
    rsi = t145;

    // 0x1816c9d76: add rax, r9
    rax = v6986;

    // 0x1816c9d79: sub rsi, r9
    rsi = v7083;

    // 0x1816c9d86: add rdx, rsi
    rdx = t146;

    // 0x1816c9d8d: add rdx, rax
    rdx = v7091;

    // 0x1816c9d98: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4406;

    // 0x1816c9d9f: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4751;

    // 0x1816c9daa: mov rax, qword ptr [rbp - 0x160]
    rax = v4385;

    // 0x1816c9db4: add rdx, rsi
    rdx = v7144;

    // 0x1816c9db7: add rdx, qword ptr [rbp - 0x170]
    rdx = v4486;

    // 0x1816c9dce: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4764;

    // 0x1816c9dd5: sub r8, rsi
    r8 = v7024;

    // 0x1816c9dea: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4689;

    // 0x1816c9df1: sub rdx, rsi
    rdx = v7217;

    // 0x1816c9df4: sub rdx, rax
    rdx = v7219;

    // 0x1816c9dfb: add rdx, rax
    rdx = v7213;

    // 0x1816c9dfe: add rsi, rdx
    rsi = v7239;

    // 0x1816c9e08: add rdx, rsi
    rdx = v7247;

    // 0x1816c9e24: mov r9, qword ptr [rbp - 0x48]
    r9 = v3187;

    // 0x1816c9e2c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5181;

    // 0x1816c9e30: sub rsi, rax
    rsi = v7302;

    // 0x1816c9e48: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4611;

    // 0x1816c9e4f: sub rcx, rsi
    rcx = v7033;

    // 0x1816c9e62: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5507;

    // 0x1816c9e66: sub rcx, rsi
    rcx = v7356;

    // 0x1816c9e6d: sub rcx, r8
    rcx = v7358;

    // 0x1816c9e70: mov rsi, rcx
    rsi = v7370;

    // 0x1816c9e7d: add rcx, rsi
    rcx = t147;

    // 0x1816c9e80: add rax, r11
    rax = v7328;

    // 0x1816c9e83: mov rsi, r11
    rsi = v7328;

    // 0x1816c9e86: add rax, rdx
    rax = v7390;

    // 0x1816c9e89: add rax, r8
    rax = v7400;

    // 0x1816c9e9d: add rdx, rcx
    rdx = v7418;

    // 0x1816c9eb2: add rax, qword ptr [rbp - 0x70]
    rax = t148;

    // 0x1816c9ebe: mov r11, qword ptr [rbp - 0x158]
    r11 = v4650;

    // 0x1816c9ec5: mov rdx, rsi
    rdx = v7398;

    // 0x1816c9ed8: add rcx, rax
    rcx = v7477;

    // 0x1816c9f09: add rcx, rdx
    rcx = v7516;

    // 0x1816c9f11: sub rdx, rcx
    rdx = v7512;

    // 0x1816c9f1e: add rsi, rdx
    rsi = v7538;

    // 0x1816c9f25: sub rdx, rsi
    rdx = v7530;

    // 0x1816c9f32: add rdi, rdx
    rdi = v7560;

    // 0x1816c9f39: sub rdx, rdi
    rdx = v7552;

    // 0x1816c9f46: add r8, rdx
    r8 = v7582;

    // 0x1816c9f4e: sub rdx, r8
    rdx = v7574;

    // 0x1816c9f5b: add r9, rdx
    r9 = v7604;

    // 0x1816c9f62: add rax, r11
    rax = v7463;

    // 0x1816c9f65: add rax, rcx
    rax = v7618;

    // 0x1816c9f68: add rax, rsi
    rax = v7626;

    // 0x1816c9f6b: add rax, rdi
    rax = v7634;

    // 0x1816c9f6e: add rax, r8
    rax = v7642;

    // 0x1816c9f71: add rax, r9
    rax = v7650;

    // 0x1816c9f8c: pop rbp
    rbp = v2057;

    // 0x180e37243: mov rbp, rsp
    rbp = v7697;

    // 0x180e3724d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v6474;

    // 0x180e3725c: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180e3726b: mov r11, qword ptr [r12 + 0x198]
    r11 = v7430;

    // 0x180e37286: mov r8, rsi
    r8 = v7764;

    // 0x180e37325: imul rax, rdx
    rax = t149;

    // 0x180e37333: mov rdi, rax
    rdi = v7943;

    // 0x180e37336: mov rsi, rax
    rsi = v7943;

    // 0x180e37339: xor rdi, rdx
    rdi = t150;

    // 0x180e3733c: imul rdi, rdx
    rdi = t151;

    // 0x180e37340: mov rcx, rdi
    rcx = v7960;

    // 0x180e37343: shr rcx, 0x3c
    rcx = t152;

    // 0x180e37347: mov rax, rdi
    rax = v7960;

    // 0x180e3734a: shr rax, 0x20
    rax = t153;

    // 0x180e3734e: shr rax, cl
    rax = t154;

    // 0x180e37351: xor rax, rdi
    rax = t155;

    // 0x180e37354: imul rax, rdx
    rax = t156;

    // 0x180e37362: mov rdi, rsi
    rdi = v7951;

    // 0x180e37365: mov r9, rsi
    r9 = v7951;

    // 0x180e37368: xor rdi, rdx
    rdi = t157;

    // 0x180e3736b: imul rdi, rdx
    rdi = t158;

    // 0x180e3736f: mov rcx, rdi
    rcx = v8013;

    // 0x180e37372: shr rcx, 0x3c
    rcx = t159;

    // 0x180e37376: mov rsi, rdi
    rsi = v8013;

    // 0x180e37379: shr rsi, 0x20
    rsi = t160;

    // 0x180e3737d: shr rsi, cl
    rsi = t161;

    // 0x180e37380: xor rsi, rdi
    rsi = t162;

    // 0x180e37383: imul rsi, rdx
    rsi = t163;

    // 0x180e37387: xor rax, rsi
    rax = t164;

    // 0x180e37394: mov r8, r9
    r8 = v8004;

    // 0x180e3739e: xor r8, rdi
    r8 = t165;

    // 0x180e373a1: imul r8, rdi
    r8 = t166;

    // 0x180e373a5: mov rcx, r8
    rcx = v8082;

    // 0x180e373a8: shr rcx, 0x3c
    rcx = t167;

    // 0x180e373ac: mov rdx, r8
    rdx = v8082;

    // 0x180e373af: shr rdx, 0x20
    rdx = t168;

    // 0x180e373b3: shr rdx, cl
    rdx = t169;

    // 0x180e373c0: xor rcx, rax
    rcx = t170;

    // 0x180e373c7: xor rdx, r8
    rdx = t171;

    // 0x180e373ca: imul rdx, rdi
    rdx = t172;

    // 0x180e373ce: xor rdx, rsi
    rdx = t173;

    // 0x180e373d1: mov rdi, rsi
    rdi = v8049;

    // 0x180e373e5: mov r8, r9
    r8 = v8004;

    // 0x180e373e8: xor r8, rax
    r8 = t174;

    // 0x180e373eb: imul r8, rax
    r8 = t175;

    // 0x180e373ef: mov rcx, r8
    rcx = v8173;

    // 0x180e373f2: shr rcx, 0x3c
    rcx = t176;

    // 0x180e373f6: mov rsi, r12
    rsi = v2673;

    // 0x180e373f9: mov r12, r8
    r12 = v8173;

    // 0x180e373fc: shr r12, 0x20
    r12 = t177;

    // 0x180e37400: shr r12, cl
    r12 = t178;

    // 0x180e3740d: xor rcx, rdx
    rcx = t179;

    // 0x180e37414: xor r12, r8
    r12 = t180;

    // 0x180e37417: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v6418;

    // 0x180e3741e: mov r15, rsi
    r15 = v8186;

    // 0x180e37432: mov r9, rcx
    r9 = v8231;

    // 0x180e37435: mov r10, rcx
    r10 = v8231;

    // 0x180e37438: xor r9, r8
    r9 = t181;

    // 0x180e3743b: imul r9, r8
    r9 = t182;

    // 0x180e3743f: mov rcx, r9
    rcx = v8259;

    // 0x180e37442: shr rcx, 0x3c
    rcx = t183;

    // 0x180e37446: mov rdx, r9
    rdx = v8259;

    // 0x180e37449: shr rdx, 0x20
    rdx = t184;

    // 0x180e3744d: shr rdx, cl
    rdx = t185;

    // 0x180e37450: imul r12, rax
    r12 = t186;

    // 0x180e37454: xor rdx, r9
    rdx = t187;

    // 0x180e37457: imul rdx, r8
    rdx = t188;

    // 0x180e37465: mov r8, r10
    r8 = v8250;

    // 0x180e37468: xor r8, rax
    r8 = t189;

    // 0x180e3746b: imul r8, rax
    r8 = t190;

    // 0x180e3746f: mov rcx, r8
    rcx = v8314;

    // 0x180e37472: shr rcx, 0x3c
    rcx = t191;

    // 0x180e37476: mov rsi, r8
    rsi = v8314;

    // 0x180e37479: shr rsi, 0x20
    rsi = t192;

    // 0x180e3747d: shr rsi, cl
    rsi = t193;

    // 0x180e37480: xor rsi, r8
    rsi = t194;

    // 0x180e37483: imul rsi, rax
    rsi = t195;

    // 0x180e3748e: xor r12, rdi
    r12 = t196;

    // 0x180e37491: xor rdx, rsi
    rdx = t197;

    // 0x180e3749e: xor rax, rdx
    rax = t198;

    // 0x180e374a5: setne r13b
    r13 = t199;

    // 0x180e374b7: mov rdx, r10
    rdx = v8250;

    // 0x180e374ba: mov r14, r10
    r14 = v8250;

    // 0x180e374c4: xor rdx, rax
    rdx = t200;

    // 0x180e374c7: imul rdx, rax
    rdx = t201;

    // 0x180e374cb: mov rcx, rdx
    rcx = v8427;

    // 0x180e374ce: shr rcx, 0x3c
    rcx = t202;

    // 0x180e374d2: mov r11, rdx
    r11 = v8427;

    // 0x180e374d5: shr r11, 0x20
    r11 = t203;

    // 0x180e374d9: shr r11, cl
    r11 = t204;

    // 0x180e374dc: xor r11, rdx
    r11 = t205;

    // 0x180e374df: imul r11, rax
    r11 = t206;

    // 0x180e374e3: xor r11, rsi
    r11 = t207;

    // 0x180e374f7: xor r10, r11
    r10 = t208;

    // 0x180e374fa: setne r9b
    r9 = t209;

    // 0x180e3750c: mov rdx, r14
    rdx = v8407;

    // 0x180e3750f: xor rdx, rax
    rdx = t210;

    // 0x180e37512: imul rdx, rax
    rdx = t211;

    // 0x180e37516: mov rcx, rdx
    rcx = v8511;

    // 0x180e37519: shr rcx, 0x3c
    rcx = t212;

    // 0x180e3751d: mov r14, rdx
    r14 = v8511;

    // 0x180e37520: shr r14, 0x20
    r14 = t213;

    // 0x180e37524: shr r14, cl
    r14 = t214;

    // 0x180e37527: xor r14, rdx
    r14 = t215;

    // 0x180e3752a: imul r14, rax
    r14 = t216;

    // 0x180e3752e: xor r14, rsi
    r14 = t217;

    // 0x180e3753b: xor r11, r14
    r11 = t218;

    // 0x180e3753e: setne bl
    rbx = t219;

    // 0x180e37544: mov rcx, qword ptr [r15 + 8]
    rcx = v2059;

    // 0x180e37552: mov rdx, rcx
    rdx = v8573;

    // 0x180e37555: mov r15, rcx
    r15 = v8573;

    // 0x180e37558: xor rdx, rax
    rdx = t220;

    // 0x180e3755b: imul rdx, rax
    rdx = t221;

    // 0x180e3755f: mov rcx, rdx
    rcx = v8588;

    // 0x180e37562: shr rcx, 0x3c
    rcx = t222;

    // 0x180e37566: mov r14, rdx
    r14 = v8588;

    // 0x180e37569: shr r14, 0x20
    r14 = t223;

    // 0x180e3756d: shr r14, cl
    r14 = t224;

    // 0x180e37570: xor r14, rdx
    r14 = t225;

    // 0x180e37573: imul r14, rax
    r14 = t226;

    // 0x180e37577: mov rdx, r14
    rdx = v8624;

    // 0x180e37584: mov r14, r15
    r14 = v8579;

    // 0x180e37587: xor r14, rsi
    r14 = t227;

    // 0x180e3758a: imul r14, rsi
    r14 = t228;

    // 0x180e3758e: mov rcx, r14
    rcx = v8641;

    // 0x180e37591: shr rcx, 0x3c
    rcx = t229;

    // 0x180e37595: mov rax, r14
    rax = v8641;

    // 0x180e37598: shr rax, 0x20
    rax = t230;

    // 0x180e3759c: shr rax, cl
    rax = t231;

    // 0x180e3759f: xor rax, r14
    rax = t232;

    // 0x180e375a2: imul rax, rsi
    rax = t233;

    // 0x180e375a6: xor rax, rdx
    rax = t234;

    // 0x180e375b3: mov r14, r15
    r14 = v8579;

    // 0x180e375b6: mov rsi, r15
    rsi = v8579;

    // 0x180e375c0: xor r14, rdi
    r14 = t235;

    // 0x180e375c3: imul r14, rdi
    r14 = t236;

    // 0x180e375c7: mov rcx, r14
    rcx = v8712;

    // 0x180e375ca: shr rcx, 0x3c
    rcx = t237;

    // 0x180e375ce: mov r15, r14
    r15 = v8712;

    // 0x180e375d1: shr r15, 0x20
    r15 = t238;

    // 0x180e375d5: shr r15, cl
    r15 = t239;

    // 0x180e375e2: xor rcx, rax
    rcx = t240;

    // 0x180e375e5: xor r15, r14
    r15 = t241;

    // 0x180e375e8: imul r15, rdi
    r15 = t242;

    // 0x180e375ec: xor r15, rdx
    r15 = t243;

    // 0x180e375ef: mov rdi, rdx
    rdi = v8628;

    // 0x180e37603: xor rax, r15
    rax = t244;

    // 0x180e37606: or rax, rcx
    rax = t245;

    // 0x180e37613: mov r14, rsi
    r14 = v8692;

    // 0x180e37616: xor r14, rdx
    r14 = t246;

    // 0x180e37619: imul r14, rdx
    r14 = t247;

    // 0x180e3761d: mov rcx, r14
    rcx = v8808;

    // 0x180e37620: shr rcx, 0x3c
    rcx = t248;

    // 0x180e37624: mov r15, r14
    r15 = v8808;

    // 0x180e37627: shr r15, 0x20
    r15 = t249;

    // 0x180e3762b: shr r15, cl
    r15 = t250;

    // 0x180e3762e: xor r15, r14
    r15 = t251;

    // 0x180e37631: imul r15, rdx
    r15 = t252;

    // 0x180e37635: xor r15, rdi
    r15 = t253;

    // 0x180e37642: xor rcx, r15
    rcx = t254;

    // 0x180e37645: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7764;

    // 0x180e3764b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7745;

    // 0x180e37658: or rcx, rax
    rcx = t255;

    // 0x180e3765b: sete r15b
    r15 = t256;

    // 0x180e3765f: or r9b, r13b
    r9 = t257;

    // 0x180e37662: mov ecx, ebx
    rcx = t258;

    // 0x180e37667: or cl, bl
    rcx = t259;

    // 0x180e37669: or cl, r9b
    rcx = t260;

    // 0x180e37680: mov rdx, r15
    rdx = v8919;

    // 0x180e37683: or rdx, rax
    rdx = v8937;

    // 0x180e3768e: and cl, al
    rcx = t261;

    // 0x180e37690: movzx ecx, cl
    rcx = t262;

    // 0x180e37693: or rcx, rdx
    rcx = v8981;

    // 0x180e37696: mov rbx, rdx
    rbx = v8952;

    // 0x180e376aa: mov rax, rcx
    rax = v8983;

    // 0x180e376ad: mul rdx
    rax = t263;
    rdx = t264;

    // 0x180e376ba: imul rsi, rcx
    rsi = t265;

    // 0x180e376be: or rdx, rsi
    rdx = t266;

    // 0x180e376cb: imul r9, rcx
    r9 = t267;

    // 0x180e376d9: imul r14, rcx
    r14 = t268;

    // 0x180e376e7: add rcx, r14
    rcx = t269;

    // 0x180e376ea: mov rsi, rcx
    rsi = v9039;

    // 0x180e376fe: adc rcx, r9
    rcx = t270;

    // 0x180e37712: add rax, rcx
    rax = t271;

    // 0x180e37715: mov r9, rax
    r9 = v9083;

    // 0x180e37729: adc rax, rdx
    rax = t272;

    // 0x180e3773f: xor rax, r12
    rax = t273;

    // 0x180e37742: sete cl
    rcx = t274;

    // 0x180e3774c: or r10, qword ptr [rbp - 0x50]
    r10 = t275;

    // 0x180e37750: mov r13, rdi
    r13 = v8868;

    // 0x180e37756: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7903;

    // 0x180e3775f: or r10, r11
    r10 = t276;

    // 0x180e37762: sete dl
    rdx = t277;

    // 0x180e37765: and edx, edi
    rdx = t278;

    // 0x180e37767: mov r14, rdi
    r14 = v9165;

    // 0x180e3776e: mov r11b, byte ptr [rbp - 0x38]
    r11 = t279;

    // 0x180e37775: or rax, qword ptr [rbp - 0x40]
    rax = t280;

    // 0x180e37779: or rax, qword ptr [rbp - 0x48]
    rax = t281;

    // 0x180e3777d: setne al
    rax = t282;

    // 0x180e37780: or al, r11b
    rax = t282;

    // 0x180e37783: and al, r8b
    rax = t283;

    // 0x180e37790: mov rdi, rcx
    rdi = v9250;

    // 0x180e37793: or rdi, rdx
    rdi = t284;

    // 0x180e3779d: mov rcx, rbx
    rcx = v8990;

    // 0x180e377a0: or rcx, rdi
    rcx = v9265;

    // 0x180e377a3: movzx eax, al
    rax = t285;

    // 0x180e377a6: or rcx, rax
    rcx = t286;

    // 0x180e377ba: imul rax, rcx
    rax = t287;

    // 0x180e377c8: add rcx, rax
    rcx = t288;

    // 0x180e377e9: mov r8, rdx
    r8 = v9349;

    // 0x180e377f9: mov rdi, r13
    rdi = v9161;

    // 0x180e3780d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8186;

    // 0x180e37814: imul rcx, qword ptr [rbx + 0xc8]
    rcx = t289;

    // 0x180e37823: mov rax, qword ptr [rbx + 0x148]
    rax = v6869;

    // 0x180e37835: mov rax, qword ptr [rbx + 0x188]
    rax = v7163;

    // 0x180e37847: mov r10, qword ptr [rbp - 0x28]
    r10 = v7764;

    // 0x180e37860: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7719;

    // 0x180e37867: mov rax, rdx
    rax = v9461;

    // 0x180e37871: mov r13, rdx
    r13 = v9461;

    // 0x180e37881: mov r8, rdx
    r8 = v9461;

    // 0x180e37897: mov rdx, rax
    rdx = v9530;

    // 0x180e378bf: mov rcx, r8
    rcx = v9496;

    // 0x180e378c8: or r11b, r14b
    r11 = t290;

    // 0x180e378cf: mov rsi, r9
    rsi = v9603;

    // 0x180e378d9: imul rsi, rax
    rsi = v9607;

    // 0x180e378f1: mov r11, rdx
    r11 = v9642;

    // 0x180e37901: mov rdx, qword ptr [rbx + 0x138]
    rdx = v6827;

    // 0x180e3790c: sub rdx, rcx
    rdx = t291;

    // 0x180e37919: add rsi, rdx
    rsi = t292;

    // 0x180e37929: mov r14, r10
    r14 = v9442;

    // 0x180e37930: add rdx, rsi
    rdx = v9694;

    // 0x180e37968: mov r11, r9
    r11 = v9603;

    // 0x180e3796b: mov rdx, r9
    rdx = v9603;

    // 0x180e37971: imul rdx, rax
    rdx = v9800;

    // 0x180e3799f: mov rdx, r9
    rdx = v9603;

    // 0x180e379a5: imul rdx, rax
    rdx = v9879;

    // 0x180e379d3: mov rdx, r9
    rdx = v9603;

    // 0x180e379d9: imul rdx, rax
    rdx = v9958;

    // 0x180e37a07: mov rdx, r9
    rdx = v9603;

    // 0x180e37a0d: imul rdx, rax
    rdx = v10037;

    // 0x180e37a37: mov r10, r15
    r10 = v9567;

    // 0x180e37a3e: imul rax, r15
    rax = v10104;

    // 0x180e37a50: mov r12, r8
    r12 = v9496;

    // 0x180e37a64: mov rbx, rsi
    rbx = v10131;

    // 0x180e37a67: mov rdi, rsi
    rdi = v10131;

    // 0x180e37a8b: mov rdx, rdi
    rdx = v10159;

    // 0x180e37aaf: add rbx, rcx
    rbx = v10270;

    // 0x180e37ab5: mov r15, qword ptr [rbp - 0x20]
    r15 = v7903;

    // 0x180e37ab9: imul rbx, r15
    rbx = v10286;

    // 0x180e37aea: mov r8, qword ptr [rbp - 0x10]
    r8 = v9465;

    // 0x180e37b01: imul rdx, r10
    rdx = v10387;

    // 0x180e37b05: mov rax, qword ptr [rbp - 0x88]
    rax = v8186;

    // 0x180e37b0c: mov rax, qword ptr [rax + 0x50]
    rax = v2234;

    // 0x180e37b28: mov rdi, rax
    rdi = v10401;

    // 0x180e37b49: mov r14, r9
    r14 = v10474;

    // 0x180e37b53: mov rcx, rax
    rcx = v10401;

    // 0x180e37b56: mov r11, rax
    r11 = v10401;

    // 0x180e37b85: add r14, rax
    r14 = v10552;

    // 0x180e37b8b: imul r14, r15
    r14 = v10568;

    // 0x180e37ba4: mov r10, qword ptr [rbp - 0x28]
    r10 = v7764;

    // 0x180e37bd4: mov r8, qword ptr [rbp - 0x30]
    r8 = v9567;

    // 0x180e37bd8: imul rax, r8
    rax = v10667;

    // 0x180e37be5: mov r15, r11
    r15 = v10494;

    // 0x180e37c05: mov r11, rdx
    r11 = v10724;

    // 0x180e37c38: add r11, rsi
    r11 = v10791;

    // 0x180e37c3e: imul r11, qword ptr [rbp - 0x20]
    r11 = v10807;

    // 0x180e37c83: imul rax, r8
    rax = v10902;

    // 0x180e37c9d: mov r12, qword ptr [rbp - 0x88]
    r12 = v8186;

    // 0x180e37ca4: mov rsi, qword ptr [r12]
    rsi = v6538;

    // 0x180e37cac: mov rsi, qword ptr [r12 + 0x38]
    rsi = v6551;

    // 0x180e37cb8: mov rsi, qword ptr [r12 + 0x78]
    rsi = v6564;

    // 0x180e37cc4: mov rsi, qword ptr [r12 + 0x80]
    rsi = v6015;

    // 0x180e37cd3: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v6248;

    // 0x180e37ce2: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180e37cf1: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v6765;

    // 0x180e37d00: mov rsi, qword ptr [r12 + 0x140]
    rsi = v6856;

    // 0x180e37d0f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7121;

    // 0x180e37d1e: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180e37d2d: mov rsi, qword ptr [r12 + 0x180]
    rsi = v7150;

    // 0x180e37d39: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7827;

    // 0x180e37d3d: mov r8, qword ptr [rbp - 0x78]
    r8 = v7853;

    // 0x180e37d5b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9372;

    // 0x180e37d5f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9444;

    // 0x180e37d81: add rdi, rcx
    rdi = v11164;

    // 0x180e37d87: imul rdi, qword ptr [rbp - 0x20]
    rdi = v11189;

    // 0x180e37dac: mov r15, qword ptr [rbp - 0x38]
    r15 = v9661;

    // 0x180e37db0: mov r10, r15
    r10 = v11244;

    // 0x180e37db3: xor r10, rax
    r10 = t293;

    // 0x180e37db6: imul r10, rax
    r10 = t294;

    // 0x180e37dba: mov rcx, r10
    rcx = v11255;

    // 0x180e37dbd: shr rcx, 0x3c
    rcx = t295;

    // 0x180e37dc1: mov r8, r10
    r8 = v11255;

    // 0x180e37dc4: shr r8, 0x20
    r8 = t296;

    // 0x180e37dc8: shr r8, cl
    r8 = t297;

    // 0x180e37dd5: mov r9, r15
    r9 = v11244;

    // 0x180e37dd8: mov r13, r15
    r13 = v11244;

    // 0x180e37ddb: xor r9, rdx
    r9 = t298;

    // 0x180e37dde: imul r9, rdx
    r9 = t299;

    // 0x180e37de2: mov rcx, r9
    rcx = v11297;

    // 0x180e37de5: shr rcx, 0x3c
    rcx = t300;

    // 0x180e37de9: mov r15, r9
    r15 = v11297;

    // 0x180e37dec: shr r15, 0x20
    r15 = t301;

    // 0x180e37df0: shr r15, cl
    r15 = t302;

    // 0x180e37df3: xor r8, r10
    r8 = t303;

    // 0x180e37df6: imul r8, rax
    r8 = t304;

    // 0x180e37dfa: xor r15, r9
    r15 = t305;

    // 0x180e37dfd: imul r15, rdx
    r15 = t306;

    // 0x180e37e01: xor r15, r8
    r15 = t307;

    // 0x180e37e0e: add rax, r15
    rax = t308;

    // 0x180e37e1b: mov r9, r13
    r9 = v11288;

    // 0x180e37e1e: xor r9, rdx
    r9 = t309;

    // 0x180e37e21: imul r9, rdx
    r9 = t310;

    // 0x180e37e25: mov rcx, r9
    rcx = v11376;

    // 0x180e37e28: shr rcx, 0x3c
    rcx = t311;

    // 0x180e37e2c: mov r10, r9
    r10 = v11376;

    // 0x180e37e2f: shr r10, 0x20
    r10 = t312;

    // 0x180e37e33: shr r10, cl
    r10 = t313;

    // 0x180e37e36: xor r10, r9
    r10 = t314;

    // 0x180e37e39: imul r10, rdx
    r10 = t315;

    // 0x180e37e3d: xor r10, r8
    r10 = t316;

    // 0x180e37e4a: xor rdx, r10
    rdx = t317;

    // 0x180e37e57: mov r10, r13
    r10 = v11288;

    // 0x180e37e5a: xor r10, r9
    r10 = t318;

    // 0x180e37e5d: imul r10, r9
    r10 = t319;

    // 0x180e37e61: mov rcx, r10
    rcx = v11443;

    // 0x180e37e64: shr rcx, 0x3c
    rcx = t320;

    // 0x180e37e68: mov r15, r10
    r15 = v11443;

    // 0x180e37e6b: shr r15, 0x20
    r15 = t321;

    // 0x180e37e6f: shr r15, cl
    r15 = t322;

    // 0x180e37e72: xor r15, r10
    r15 = t323;

    // 0x180e37e75: imul r15, r9
    r15 = t324;

    // 0x180e37e79: xor r15, r8
    r15 = t325;

    // 0x180e37e86: xor rcx, r15
    rcx = t326;

    // 0x180e37e8c: or rcx, rdx
    rcx = t327;

    // 0x180e37e8f: sete r10b
    r10 = t328;

    // 0x180e37e9d: mov r9, r13
    r9 = v11288;

    // 0x180e37ea0: xor r9, rdx
    r9 = t329;

    // 0x180e37ea3: imul r9, rdx
    r9 = t330;

    // 0x180e37ea7: mov rcx, r9
    rcx = v11526;

    // 0x180e37eaa: shr rcx, 0x3c
    rcx = t331;

    // 0x180e37eae: mov r15, r9
    r15 = v11526;

    // 0x180e37eb1: shr r15, 0x20
    r15 = t332;

    // 0x180e37eb5: shr r15, cl
    r15 = t333;

    // 0x180e37eb8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9530;

    // 0x180e37ebc: mov r13, qword ptr [rbp - 0x60]
    r13 = v9617;

    // 0x180e37ec3: mov r13, qword ptr [rbp - 0x120]
    r13 = v9708;

    // 0x180e37eca: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9727;

    // 0x180e37ed5: xor r15, r9
    r15 = t334;

    // 0x180e37ed8: imul r15, rdx
    r15 = t335;

    // 0x180e37edc: xor r15, r8
    r15 = t336;

    // 0x180e37ef1: sete cl
    rcx = t337;

    // 0x180e37ef4: and ecx, r10d
    rcx = t338;

    // 0x180e37ef7: imul rcx, rax
    rcx = t339;

    // 0x180e37efb: mov r10, qword ptr [rbp - 0x98]
    r10 = v7745;

    // 0x180e37f02: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9567;

    // 0x180e37f13: sub r13, rcx
    r13 = t340;

    // 0x180e37f16: mov r9, rcx
    r9 = v11622;

    // 0x180e37f1d: add r13, 0x6af
    r13 = t341;

    // 0x180e37f24: imul r13, r10
    r13 = v11660;

    // 0x180e37f28: mov rax, qword ptr [rbp - 0x40]
    rax = v8206;

    // 0x180e37f2c: or rax, qword ptr [rbp - 0x48]
    rax = t342;

    // 0x180e37f30: mov rax, qword ptr [rbp - 0x138]
    rax = v9778;

    // 0x180e37f37: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9808;

    // 0x180e37f3e: mov rax, qword ptr [rcx + rax]
    rax = v11567;

    // 0x180e37f46: mov rax, qword ptr [rbp - 0x128]
    rax = v9859;

    // 0x180e37f4d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9887;

    // 0x180e37f54: mov rax, qword ptr [rcx + rax]
    rax = v11567;

    // 0x180e37f5c: mov rax, qword ptr [rbp - 0x108]
    rax = v9938;

    // 0x180e37f63: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9966;

    // 0x180e37f6a: mov rax, qword ptr [rcx + rax]
    rax = v11567;

    // 0x180e37f72: mov rax, qword ptr [rbp - 0xf8]
    rax = v10017;

    // 0x180e37f79: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10045;

    // 0x180e37f80: mov rax, qword ptr [rcx + rax]
    rax = v11567;

    // 0x180e37f88: mov rax, qword ptr [rbp - 0xe0]
    rax = v10310;

    // 0x180e37f97: mov rax, qword ptr [rbp - 0xd8]
    rax = v10590;

    // 0x180e37fa2: mov rax, qword ptr [rbp - 0xd0]
    rax = v10840;

    // 0x180e37fb1: mov rax, qword ptr [rbp - 0x58]
    rax = v11211;

    // 0x180e37fbd: sete cl
    rcx = t343;

    // 0x180e37fc0: and dl, cl
    rdx = t344;

    // 0x180e37fc2: mov rdi, rdx
    rdi = v11800;

    // 0x180e37fcf: mov rax, qword ptr [rbp - 0x1a0]
    rax = v8004;

    // 0x180e37fd6: xor rax, rsi
    rax = t345;

    // 0x180e37fd9: imul rax, rsi
    rax = t346;

    // 0x180e37fdd: mov rcx, rax
    rcx = v11820;

    // 0x180e37fe0: shr rcx, 0x3c
    rcx = t347;

    // 0x180e37fe4: mov rbx, rax
    rbx = v11820;

    // 0x180e37fe7: mov rdx, rax
    rdx = v11820;

    // 0x180e37fea: shr rbx, 0x20
    rbx = t348;

    // 0x180e37fee: shr rbx, cl
    rbx = t349;

    // 0x180e37ff1: movzx ecx, dil
    rcx = t350;

    // 0x180e37ff5: mov rax, qword ptr [rbp - 0x90]
    rax = v9141;

    // 0x180e37ffc: and eax, ecx
    rax = t351;

    // 0x180e37ffe: xor rbx, rdx
    rbx = t352;

    // 0x180e38001: imul rbx, rsi
    rbx = t353;

    // 0x180e38005: xor rbx, qword ptr [rbp - 0x190]
    rbx = t354;

    // 0x180e3800c: add r13, r9
    r13 = t355;

    // 0x180e38019: add rcx, rbx
    rcx = t356;

    // 0x180e38020: sub rbx, r13
    rbx = t357;

    // 0x180e3802d: add rsi, rbx
    rsi = t358;

    // 0x180e3803a: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v8250;

    // 0x180e38041: xor rbx, r11
    rbx = t359;

    // 0x180e38044: imul rbx, r11
    rbx = t360;

    // 0x180e38048: mov rcx, rbx
    rcx = v11941;

    // 0x180e3804b: shr rcx, 0x3c
    rcx = t361;

    // 0x180e3804f: mov r14, rbx
    r14 = v11941;

    // 0x180e38052: shr r14, 0x20
    r14 = t362;

    // 0x180e38056: shr r14, cl
    r14 = t363;

    // 0x180e38060: imul rsi, rax
    rsi = t364;

    // 0x180e38064: add rsi, r13
    rsi = t365;

    // 0x180e38067: xor r14, rbx
    r14 = t366;

    // 0x180e3806a: imul r14, r11
    r14 = t367;

    // 0x180e3806e: xor r14, qword ptr [rbp - 0x200]
    r14 = t368;

    // 0x180e3807f: sub r11, rsi
    r11 = t369;

    // 0x180e38082: imul r11, qword ptr [rbp - 0xc8]
    r11 = v12013;

    // 0x180e3808a: sub r14, rsi
    r14 = t370;

    // 0x180e3808d: sub r14, r11
    r14 = t371;

    // 0x180e3809a: add r15, r14
    r15 = t372;

    // 0x180e380a7: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v8579;

    // 0x180e380ae: mov r13, rdx
    r13 = v12053;

    // 0x180e380b1: xor r13, r14
    r13 = t373;

    // 0x180e380b4: imul r13, r14
    r13 = t374;

    // 0x180e380b8: mov rcx, r13
    rcx = v12064;

    // 0x180e380bb: shr rcx, 0x3c
    rcx = t375;

    // 0x180e380bf: mov rbx, r13
    rbx = v12064;

    // 0x180e380c2: shr rbx, 0x20
    rbx = t376;

    // 0x180e380c6: shr rbx, cl
    rbx = t377;

    // 0x180e380c9: xor rbx, r13
    rbx = t378;

    // 0x180e380cc: imul rbx, r14
    rbx = t379;

    // 0x180e380d0: xor rbx, qword ptr [rbp - 0x1e0]
    rbx = t380;

    // 0x180e380d7: imul r15, qword ptr [rbp - 0x50]
    r15 = t381;

    // 0x180e380dc: lea rcx, [r11 + r15]
    rcx = t382;

    // 0x180e380e0: add rcx, rsi
    rcx = t383;

    // 0x180e380e3: mov r14, rbx
    r14 = v12104;

    // 0x180e380e6: sub r14, rsi
    r14 = t384;

    // 0x180e380e9: sub r14, r11
    r14 = t385;

    // 0x180e380ec: sub r14, r15
    r14 = t386;

    // 0x180e380f9: sub rsi, rcx
    rsi = t387;

    // 0x180e38104: sub r14, rsi
    r14 = v12143;

    // 0x180e38111: add r11, r14
    r11 = t388;

    // 0x180e38114: add rcx, qword ptr [rbp - 0x10]
    rcx = t389;

    // 0x180e38118: add rcx, rsi
    rcx = v12183;

    // 0x180e38125: add rsi, rcx
    rsi = t390;

    // 0x180e38130: add rsi, r11
    rsi = v12201;

    // 0x180e38137: mov r11, rdx
    r11 = v12053;

    // 0x180e3813a: mov rcx, rdx
    rcx = v12053;

    // 0x180e3813d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11719;

    // 0x180e38141: sub rcx, rdx
    rcx = t391;

    // 0x180e38144: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v9296;

    // 0x180e3814b: imul rcx, r15
    rcx = t392;

    // 0x180e3814f: add rcx, rdx
    rcx = t393;

    // 0x180e38157: or r10, rax
    r10 = t394;

    // 0x180e3815a: mov rcx, r10
    rcx = v12271;

    // 0x180e3815d: mov rax, qword ptr [rbp - 0x140]
    rax = v10956;

    // 0x180e38164: imul rcx, rax
    rcx = t395;

    // 0x180e38172: imul rsi, rcx
    rsi = t396;

    // 0x180e38176: add rsi, rax
    rsi = t397;

    // 0x180e38179: sub r11, rax
    r11 = t398;

    // 0x180e3817c: mov r13, r11
    r13 = v12300;

    // 0x180e38189: imul r11, rcx
    r11 = t399;

    // 0x180e3818d: mov rcx, r13
    rcx = v12308;

    // 0x180e38190: add rcx, r11
    rcx = t400;

    // 0x180e38193: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v9265;

    // 0x180e3819a: imul rcx, r13
    rcx = t401;

    // 0x180e3819e: add rsi, rcx
    rsi = t402;

    // 0x180e381a1: sub r11, rcx
    r11 = t403;

    // 0x180e381a4: mov rax, qword ptr [rbp - 0x1b8]
    rax = v8952;

    // 0x180e381af: add r11, rsi
    r11 = v12332;

    // 0x180e381b7: mov rcx, r10
    rcx = v12271;

    // 0x180e381ba: mov rdx, qword ptr [rbp - 0x148]
    rdx = v10969;

    // 0x180e381c1: imul rcx, rdx
    rcx = t404;

    // 0x180e381cf: imul rsi, rcx
    rsi = t405;

    // 0x180e381d3: add rsi, rdx
    rsi = t406;

    // 0x180e381d6: mov r14, qword ptr [rbp - 0x38]
    r14 = v9661;

    // 0x180e381da: sub r14, r8
    r14 = v12395;

    // 0x180e381dd: imul r14, r15
    r14 = t407;

    // 0x180e381e1: add r14, r8
    r14 = v12405;

    // 0x180e381e4: sub r8, rdx
    r8 = t408;

    // 0x180e381f1: imul r11, rcx
    r11 = t409;

    // 0x180e381f5: add r8, r11
    r8 = t410;

    // 0x180e381f8: imul r8, r13
    r8 = t411;

    // 0x180e381fc: add rsi, r8
    rsi = t412;

    // 0x180e381ff: sub r11, r8
    r11 = t413;

    // 0x180e38206: add r11, rsi
    r11 = v12443;

    // 0x180e3820e: mov rcx, r10
    rcx = v12271;

    // 0x180e38211: mov rdx, qword ptr [rbp - 0x150]
    rdx = v10982;

    // 0x180e38218: imul rcx, rdx
    rcx = t414;

    // 0x180e38226: imul rsi, rcx
    rsi = t415;

    // 0x180e38234: imul r8, rcx
    r8 = t416;

    // 0x180e38238: add rsi, rdx
    rsi = t417;

    // 0x180e3823b: mov rcx, r8
    rcx = v12498;

    // 0x180e3823e: sub rcx, rdx
    rcx = t418;

    // 0x180e38241: mov r9, qword ptr [rbp - 0x68]
    r9 = v11785;

    // 0x180e38245: add rcx, r9
    rcx = v12512;

    // 0x180e38248: imul rcx, r13
    rcx = t419;

    // 0x180e3824c: add rsi, rcx
    rsi = t420;

    // 0x180e3824f: sub r8, rcx
    r8 = t421;

    // 0x180e38252: mov r11, rax
    r11 = v12348;

    // 0x180e38259: add r8, rsi
    r8 = v12534;

    // 0x180e38264: mov sil, byte ptr [rbp - 3]
    rsi = t422;

    // 0x180e38268: or sil, byte ptr [rbp - 4]
    rsi = t423;

    // 0x180e3826c: mov cl, byte ptr [rbp - 5]
    rcx = t424;

    // 0x180e3826f: or cl, byte ptr [rbp - 1]
    rcx = t424;

    // 0x180e38272: or cl, sil
    rcx = t425;

    // 0x180e38275: and cl, byte ptr [rbp - 2]
    rcx = t426;

    // 0x180e38278: mov rax, qword ptr [rbp - 0x158]
    rax = v10995;

    // 0x180e3827f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11770;

    // 0x180e38283: sub rax, rdx
    rax = v12607;

    // 0x180e38286: movzx ecx, cl
    rcx = t427;

    // 0x180e38289: or rcx, r11
    rcx = v12621;

    // 0x180e3828c: imul rax, rcx
    rax = t428;

    // 0x180e38290: add rax, rdx
    rax = v12630;

    // 0x180e3829b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8250;

    // 0x180e382a2: sub rdx, r8
    rdx = t429;

    // 0x180e382a5: imul rdx, r10
    rdx = t430;

    // 0x180e382a9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11751;

    // 0x180e382ad: mov rsi, rdi
    rsi = v12667;

    // 0x180e382b0: sub rsi, r8
    rsi = t429;

    // 0x180e382b3: sub rsi, rdx
    rsi = t431;

    // 0x180e382b6: imul rsi, r13
    rsi = t432;

    // 0x180e382ba: add rsi, rdx
    rsi = t433;

    // 0x180e382bd: add r8, rsi
    r8 = t434;

    // 0x180e382c0: neg rsi
    rsi = t435;

    // 0x180e382c7: add rsi, r8
    rsi = v12699;

    // 0x180e382e4: imul rdx, rcx
    rdx = t436;

    // 0x180e382e8: add rdx, qword ptr [rbp - 0x198]
    rdx = t437;

    // 0x180e382f7: mov rax, qword ptr [rbp - 0x1c0]
    rax = v9393;

    // 0x180e38306: mov rax, qword ptr [rbp - 0x160]
    rax = v11008;

    // 0x180e3830d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11685;

    // 0x180e38311: sub rax, rcx
    rax = t438;

    // 0x180e38314: imul rax, r15
    rax = t439;

    // 0x180e38318: add rax, rcx
    rax = t440;

    // 0x180e38323: mov rdx, qword ptr [rbp - 0x168]
    rdx = v11021;

    // 0x180e3832a: sub rdi, rdx
    rdi = v12667;

    // 0x180e3833f: sub rcx, rdi
    rcx = v12831;

    // 0x180e38346: add rcx, rdi
    rcx = v12825;

    // 0x180e3834d: mov rdi, rdx
    rdi = v12815;

    // 0x180e38357: add rcx, rax
    rcx = v12855;

    // 0x180e38362: mov rax, qword ptr [rbp - 0x210]
    rax = v7732;

    // 0x180e38369: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11736;

    // 0x180e3836d: sub rax, rcx
    rax = t441;

    // 0x180e38370: imul rax, r15
    rax = t442;

    // 0x180e38374: add rax, rcx
    rax = t443;

    // 0x180e38387: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v9106;

    // 0x180e3838e: mov rdx, qword ptr [rbp - 0x170]
    rdx = v11034;

    // 0x180e38399: mov rax, qword ptr [rbp - 0x1c8]
    rax = v9083;

    // 0x180e383a3: add rdx, rcx
    rdx = v12940;

    // 0x180e383a6: add rdx, qword ptr [rbp - 0x1d0]
    rdx = v9410;

    // 0x180e383bf: mov rdx, qword ptr [rbp - 0x178]
    rdx = v11047;

    // 0x180e383c6: sub rdx, rax
    rdx = v12991;

    // 0x180e383c9: imul rdx, r15
    rdx = t444;

    // 0x180e383cd: add rdx, rax
    rdx = v13001;

    // 0x180e383d8: mov rax, qword ptr [rbp - 0x180]
    rax = v11060;

    // 0x180e383df: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11702;

    // 0x180e383e3: sub rax, rdx
    rax = t445;

    // 0x180e383e6: imul rax, r15
    rax = t446;

    // 0x180e383ea: add rax, rdx
    rax = t447;

    // 0x180e383f5: mov rcx, qword ptr [rbp - 0x208]
    rcx = v9062;

    // 0x180e383fc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11073;

    // 0x180e38404: mov rax, qword ptr [rbp - 0x1d8]
    rax = v9039;

    // 0x180e3840e: add rdx, rcx
    rdx = v13063;

    // 0x180e38411: add rdx, qword ptr [rbp - 0x1e8]
    rdx = v9427;

    // 0x180e38432: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7745;

    // 0x180e3844c: imul rcx, r10
    rcx = t448;

    // 0x180e38450: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10943;

    // 0x180e38454: add rbx, rdi
    rbx = t449;

    // 0x180e38457: sub rbx, rax
    rbx = t450;

    // 0x180e3845a: sub rbx, rcx
    rbx = t451;

    // 0x180e38467: add rdx, rbx
    rdx = t452;

    // 0x180e3846a: add rcx, rax
    rcx = t453;

    // 0x180e38477: add rax, rcx
    rax = t454;

    // 0x180e3847a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8919;

    // 0x180e38485: add rax, rdx
    rax = v13191;

    // 0x180e3849d: mov r11, qword ptr [rbp - 0x188]
    r11 = v10494;

    // 0x180e384a4: mov rdx, rdi
    rdx = v13145;

    // 0x180e384ad: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11622;

    // 0x180e384b1: sub rax, rsi
    rax = t455;

    // 0x180e384be: add rcx, rax
    rcx = t456;

    // 0x180e384c1: imul rcx, r10
    rcx = t457;

    // 0x180e384c5: add rsi, rdx
    rsi = t458;

    // 0x180e384c8: add rsi, rcx
    rsi = t459;

    // 0x180e384d5: lea rcx, [rax + rsi]
    rcx = t460;

    // 0x180e384d9: add rcx, 0x60802
    rcx = t461;

    // 0x180e384e8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11893;

    // 0x180e384ec: imul rcx, qword ptr [rbp - 0x90]
    rcx = t462;

    // 0x180e384f7: add rdx, rcx
    rdx = t463;

    // 0x180e3850c: imul rax, r10
    rax = t464;

    // 0x180e3851a: imul r10, rcx
    r10 = t465;

    // 0x180e38528: add rcx, r10
    rcx = t466;

    // 0x180e3852b: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v13363;

    // 0x180e38533: sub r10, rcx
    r10 = t467;

    // 0x180e38540: add rdx, r10
    rdx = t468;

    // 0x180e38543: imul rdx, qword ptr [rbp - 0x50]
    rdx = t469;

    // 0x180e38548: sub r10, rdx
    r10 = t470;

    // 0x180e38555: add rsi, r10
    rsi = t471;

    // 0x180e38560: sub r10, rsi
    r10 = v13397;

    // 0x180e3856d: add rdi, r10
    rdi = t472;

    // 0x180e38574: add rax, r11
    rax = t473;

    // 0x180e38577: add rax, rcx
    rax = t474;

    // 0x180e3857a: add rax, rdx
    rax = t475;

    // 0x180e3857d: add rax, rsi
    rax = v13457;

    // 0x180e38580: add rax, rdi
    rax = v13465;

    // 0x180e38583: add rax, qword ptr [r12]
    rax = t476;

    // 0x180e38591: add rcx, rax
    rcx = t477;

    // 0x180e3859b: pop rbp
    rbp = v7692;

    // 0x1803e38d3: mov rsp, r12
    rsp = v10941;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12252;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12354;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12463;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12556;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12634;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12719;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12767;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12796;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12871;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12906;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12409;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13005;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13040;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7267;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v13541;

    // 0x18000fb7c: mov r9, rcx
    r9 = v13539;

    // 0x18000fb89: mov rdx, r8
    rdx = v13531;

    // 0x18000fb8c: imul rdx, rax
    rdx = t478;

    // 0x18000fb90: mov r10, rdx
    r10 = v13647;

    // 0x18000fb93: shr r10, 0x20
    r10 = t479;

    // 0x18000fb97: mov rcx, rdx
    rcx = v13647;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t480;

    // 0x18000fb9e: shr r10, cl
    r10 = t481;

    // 0x18000fba1: xor r10, rdx
    r10 = t482;

    // 0x18000fba4: imul r10, rax
    r10 = t483;

    // 0x18000fba8: xor r10, r8
    r10 = t484;

    // 0x18000fbb5: imul rax, r10
    rax = t485;

    // 0x18000fbc3: xor rcx, rax
    rcx = t486;

    // 0x18000fbd0: imul rax, r10
    rax = t487;

    // 0x18000fbde: xor r8, rax
    r8 = t488;

    // 0x18000fbeb: imul rax, r10
    rax = t489;

    // 0x18000fbf9: xor rsi, rax
    rsi = t490;

    // 0x18000fbfc: mov r10, rcx
    r10 = v13702;

    // 0x18000fc04: mov rax, r10
    rax = v13739;

    // 0x18000fc07: mul r9
    rax = t491;
    rdx = t492;

    // 0x18000fc0a: div r11
    rax = t493;
    rdx = t494;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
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
    *(uint8_t*)0x7fff001fee7f = t502;
    *(uint8_t*)0x7fff001fee7e = t503;
    *(uint8_t*)0x7fff001fee7d = t504;
    *(uint8_t*)0x7fff001fee7c = t505;
    *(uint8_t*)0x7fff001fee7b = t506;
    *(uint8_t*)0x7fff001fee7a = t507;
    *(uint8_t*)0x7fff001fee79 = t508;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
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
    *(uint8_t*)0x7fff001feebf = t516;
    *(uint8_t*)0x7fff001feebe = t517;
    *(uint8_t*)0x7fff001feebd = t518;
    *(uint8_t*)0x7fff001feebc = t519;
    *(uint8_t*)0x7fff001feebb = t520;
    *(uint8_t*)0x7fff001feeba = t521;
    *(uint8_t*)0x7fff001feeb9 = t522;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t523;
    *(uint8_t*)0x7fff001feec6 = t524;
    *(uint8_t*)0x7fff001feec5 = t525;
    *(uint8_t*)0x7fff001feec4 = t526;
    *(uint8_t*)0x7fff001feec3 = t527;
    *(uint8_t*)0x7fff001feec2 = t528;
    *(uint8_t*)0x7fff001feec1 = t529;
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
    *(uint8_t*)0x7fff001feee7 = t530;
    *(uint8_t*)0x7fff001feee6 = t531;
    *(uint8_t*)0x7fff001feee5 = t532;
    *(uint8_t*)0x7fff001feee4 = t533;
    *(uint8_t*)0x7fff001feee3 = t534;
    *(uint8_t*)0x7fff001feee2 = t535;
    *(uint8_t*)0x7fff001feee1 = t536;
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
    *(uint8_t*)0x7fff001feeff = t537;
    *(uint8_t*)0x7fff001feefe = t538;
    *(uint8_t*)0x7fff001feefd = t539;
    *(uint8_t*)0x7fff001feefc = t540;
    *(uint8_t*)0x7fff001feefb = t541;
    *(uint8_t*)0x7fff001feefa = t542;
    *(uint8_t*)0x7fff001feef9 = t543;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t544;
    *(uint8_t*)0x7fff001fef0e = t545;
    *(uint8_t*)0x7fff001fef0d = t546;
    *(uint8_t*)0x7fff001fef0c = t547;
    *(uint8_t*)0x7fff001fef0b = t548;
    *(uint8_t*)0x7fff001fef0a = t549;
    *(uint8_t*)0x7fff001fef09 = t550;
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
    *(uint8_t*)0x7fff001fef37 = t551;
    *(uint8_t*)0x7fff001fef36 = t552;
    *(uint8_t*)0x7fff001fef35 = t553;
    *(uint8_t*)0x7fff001fef34 = t554;
    *(uint8_t*)0x7fff001fef33 = t555;
    *(uint8_t*)0x7fff001fef32 = t556;
    *(uint8_t*)0x7fff001fef31 = t557;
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
    *(uint8_t*)0x7fff001fef67 = t558;
    *(uint8_t*)0x7fff001fef66 = t559;
    *(uint8_t*)0x7fff001fef65 = t560;
    *(uint8_t*)0x7fff001fef64 = t561;
    *(uint8_t*)0x7fff001fef63 = t562;
    *(uint8_t*)0x7fff001fef62 = t563;
    *(uint8_t*)0x7fff001fef61 = t564;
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
    *(uint8_t*)0x7fff001fef7f = t565;
    *(uint8_t*)0x7fff001fef7e = t566;
    *(uint8_t*)0x7fff001fef7d = t567;
    *(uint8_t*)0x7fff001fef7c = t568;
    *(uint8_t*)0x7fff001fef7b = t569;
    *(uint8_t*)0x7fff001fef7a = t570;
    *(uint8_t*)0x7fff001fef79 = t571;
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
    *(uint8_t*)0x7fff001fefbf = t572;
    *(uint8_t*)0x7fff001fefbe = t573;
    *(uint8_t*)0x7fff001fefbd = t574;
    *(uint8_t*)0x7fff001fefbc = t575;
    *(uint8_t*)0x7fff001fefbb = t576;
    *(uint8_t*)0x7fff001fefba = t577;
    *(uint8_t*)0x7fff001fefb9 = t578;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a2f6d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814259fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181425a0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816c8f1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t572;
    *(uint8_t*)0x7fff001fee36 = t573;
    *(uint8_t*)0x7fff001fee35 = t574;
    *(uint8_t*)0x7fff001fee34 = t575;
    *(uint8_t*)0x7fff001fee33 = t576;
    *(uint8_t*)0x7fff001fee32 = t577;
    *(uint8_t*)0x7fff001fee31 = t578;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816c8f31: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t579;
    *(uint8_t*)0x7fff001fed96 = t580;
    *(uint8_t*)0x7fff001fed95 = t581;
    *(uint8_t*)0x7fff001fed94 = t582;
    *(uint8_t*)0x7fff001fed93 = t583;
    *(uint8_t*)0x7fff001fed92 = t584;
    *(uint8_t*)0x7fff001fed91 = t585;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1816c8f5f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x56364c3f7ccebacd;

    // 0x1816c8f72: cmp r10, rax
    *(bytes<0>*)<sym> = 0x56364c3f7ccebace;

    // 0x1816c8f7b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x1816c8fa8: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2907;

    // 0x1816c9008: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v2939;

    // 0x1816c9031: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2995;

    // 0x1816c9083: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x208da7cd2c898ca5;

    // 0x1816c9098: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3187;

    // 0x1816c90a8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xff446a4f65042a52;

    // 0x1816c90ab: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v2819;

    // 0x1816c90b8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3233;

    // 0x1816c913d: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3305;

    // 0x1816c9166: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3361;

    // 0x1816c91be: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x97296cdc36dd4295;

    // 0x1816c91ce: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x841a9f23c94e811c;

    // 0x1816c9245: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t586;
    *(uint8_t*)0x7fff001fecce = t587;
    *(uint8_t*)0x7fff001feccd = t588;
    *(uint8_t*)0x7fff001feccc = t589;
    *(uint8_t*)0x7fff001feccb = t590;
    *(uint8_t*)0x7fff001fecca = t591;
    *(uint8_t*)0x7fff001fecc9 = t592;
    *(uint64_t*)0x7fff001fecc8 = v3687;

    // 0x1816c925a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t593;
    *(uint8_t*)0x7fff001fedc6 = t594;
    *(uint8_t*)0x7fff001fedc5 = t595;
    *(uint8_t*)0x7fff001fedc4 = t596;
    *(uint8_t*)0x7fff001fedc3 = t597;
    *(uint8_t*)0x7fff001fedc2 = t598;
    *(uint8_t*)0x7fff001fedc1 = t599;
    *(uint64_t*)0x7fff001fedc0 = v3574;

    // 0x1816c9293: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t600;
    *(uint8_t*)0x7fff001fece6 = t601;
    *(uint8_t*)0x7fff001fece5 = t602;
    *(uint8_t*)0x7fff001fece4 = t603;
    *(uint8_t*)0x7fff001fece3 = t604;
    *(uint8_t*)0x7fff001fece2 = t605;
    *(uint8_t*)0x7fff001fece1 = t606;
    *(uint64_t*)0x7fff001fece0 = v3787;

    // 0x1816c929e: mov dword ptr [rbp - 0x60], r13d
    *(uint32_t*)0x7fff001fedd0 = t607;

    // 0x1816c92de: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t608;
    *(uint8_t*)0x7fff001fecfe = t609;
    *(uint8_t*)0x7fff001fecfd = t610;
    *(uint8_t*)0x7fff001fecfc = t611;
    *(uint8_t*)0x7fff001fecfb = t612;
    *(uint8_t*)0x7fff001fecfa = t613;
    *(uint8_t*)0x7fff001fecf9 = t614;
    *(uint64_t*)0x7fff001fecf8 = v3879;

    // 0x1816c92e9: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3897;

    // 0x1816c935f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t615;

    // 0x1816c9365: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = t616;
    *(uint8_t*)0x7fff001fee2d = t616;

    // 0x1816c939a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t617;
    *(uint8_t*)0x7fff001fedce = t618;
    *(uint8_t*)0x7fff001fedcd = t619;
    *(uint8_t*)0x7fff001fedcc = t620;
    *(uint8_t*)0x7fff001fedcb = t621;
    *(uint8_t*)0x7fff001fedca = t622;
    *(uint8_t*)0x7fff001fedc9 = t623;
    *(uint64_t*)0x7fff001fedc8 = v4021;

    // 0x1816c93a8: cmp rdi, rcx
    *(bytes<0>*)<sym> = t624;

    // 0x1816c93ec: cmp rdi, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x1816c93fb: mov ecx, esi
    *(bytes<0>*)<sym> = t626;

    // 0x1816c9417: mov edx, r8d
    *(bytes<0>*)<sym> = t627;

    // 0x1816c941f: movzx edx, dl
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x1816c942d: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4276;

    // 0x1816c9499: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v4385;

    // 0x1816c94ad: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v4406;

    // 0x1816c94c1: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v4427;

    // 0x1816c94d5: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v4448;

    // 0x1816c94e8: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4469;

    // 0x1816c94fb: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4486;

    // 0x1816c951a: cmp rax, 8
    *(bytes<0>*)<sym> = t630;

    // 0x1816c951e: adc ecx, 0
    *(bytes<0>*)<sym> = t631;

    // 0x1816c9547: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4572;

    // 0x1816c9565: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4611;

    // 0x1816c9571: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t632;
    *(uint8_t*)0x7fff001fee06 = t633;
    *(uint8_t*)0x7fff001fee05 = t634;
    *(uint8_t*)0x7fff001fee04 = t635;
    *(uint8_t*)0x7fff001fee03 = t636;
    *(uint8_t*)0x7fff001fee02 = t637;
    *(uint8_t*)0x7fff001fee01 = t638;
    *(uint64_t*)0x7fff001fee00 = v4624;

    // 0x1816c957a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t639;
    *(uint8_t*)0x7fff001fed66 = t640;
    *(uint8_t*)0x7fff001fed65 = t641;
    *(uint8_t*)0x7fff001fed64 = t642;
    *(uint8_t*)0x7fff001fed63 = t643;
    *(uint8_t*)0x7fff001fed62 = t644;
    *(uint8_t*)0x7fff001fed61 = t645;
    *(uint64_t*)0x7fff001fed60 = v4637;

    // 0x1816c9586: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4650;

    // 0x1816c9592: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t646;
    *(uint8_t*)0x7fff001fed56 = t647;
    *(uint8_t*)0x7fff001fed55 = t648;
    *(uint8_t*)0x7fff001fed54 = t649;
    *(uint8_t*)0x7fff001fed53 = t650;
    *(uint8_t*)0x7fff001fed52 = t651;
    *(uint8_t*)0x7fff001fed51 = t652;
    *(uint64_t*)0x7fff001fed50 = v4663;

    // 0x1816c95a1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t653;
    *(uint8_t*)0x7fff001fed4e = t654;
    *(uint8_t*)0x7fff001fed4d = t655;
    *(uint8_t*)0x7fff001fed4c = t656;
    *(uint8_t*)0x7fff001fed4b = t657;
    *(uint8_t*)0x7fff001fed4a = t658;
    *(uint8_t*)0x7fff001fed49 = t659;
    *(uint64_t*)0x7fff001fed48 = v4676;

    // 0x1816c95b0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t660;
    *(uint8_t*)0x7fff001fed8e = t661;
    *(uint8_t*)0x7fff001fed8d = t662;
    *(uint8_t*)0x7fff001fed8c = t663;
    *(uint8_t*)0x7fff001fed8b = t664;
    *(uint8_t*)0x7fff001fed8a = t665;
    *(uint8_t*)0x7fff001fed89 = t666;
    *(uint64_t*)0x7fff001fed88 = v4689;

    // 0x1816c95bf: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t667;
    *(uint8_t*)0x7fff001fed36 = t668;
    *(uint8_t*)0x7fff001fed35 = t669;
    *(uint8_t*)0x7fff001fed34 = t670;
    *(uint8_t*)0x7fff001fed33 = t671;
    *(uint8_t*)0x7fff001fed32 = t672;
    *(uint8_t*)0x7fff001fed31 = t673;
    *(uint64_t*)0x7fff001fed30 = v4702;

    // 0x1816c95ce: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t674;
    *(uint8_t*)0x7fff001fed2e = t675;
    *(uint8_t*)0x7fff001fed2d = t676;
    *(uint8_t*)0x7fff001fed2c = t677;
    *(uint8_t*)0x7fff001fed2b = t678;
    *(uint8_t*)0x7fff001fed2a = t679;
    *(uint8_t*)0x7fff001fed29 = t680;
    *(uint64_t*)0x7fff001fed28 = v4715;

    // 0x1816c95dd: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4728;

    // 0x1816c95e4: mov edx, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t681;

    // 0x1816c95ec: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = t576;
    *(uint8_t*)0x7fff001feda6 = t577;
    *(uint8_t*)0x7fff001feda5 = t578;
    *(uint8_t*)0x7fff001feda4 = t682;
    *(uint32_t*)0x7fff001feda4 = v4741;

    // 0x1816c95fa: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v4751;

    // 0x1816c9609: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v4764;

    // 0x1816c9618: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4779;

    // 0x1816c9624: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4796;

    // 0x1816c964d: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4830;

    // 0x1816c96f1: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5027;

    // 0x1816c9724: cmp r14, rax
    *(bytes<0>*)<sym> = 0xff446a4f65042a51;

    // 0x1816c972b: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5085;

    // 0x1816c9736: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5098;

    // 0x1816c976b: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5155;

    // 0x1816c9781: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5181;

    // 0x1816c978c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5201;

    // 0x1816c97d1: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x841a9f23c94e811b;

    // 0x1816c97db: mov ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t607;

    // 0x1816c9826: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t683;
    *(uint8_t*)0x7fff001fedc6 = t684;
    *(uint8_t*)0x7fff001fedc5 = t685;
    *(uint8_t*)0x7fff001fedc4 = t686;
    *(uint8_t*)0x7fff001fedc3 = t687;
    *(uint8_t*)0x7fff001fedc2 = t688;
    *(uint8_t*)0x7fff001fedc1 = t689;
    *(uint64_t*)0x7fff001fedc0 = v5383;

    // 0x1816c988d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t690;
    *(uint8_t*)0x7fff001fedd6 = t691;
    *(uint8_t*)0x7fff001fedd5 = t692;
    *(uint8_t*)0x7fff001fedd4 = t693;
    *(uint8_t*)0x7fff001fedd3 = t694;
    *(uint8_t*)0x7fff001fedd2 = t695;
    *(uint8_t*)0x7fff001fedd1 = t696;
    *(uint64_t*)0x7fff001fedd0 = v5507;

    // 0x1816c9895: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5325;

    // 0x1816c98bb: movzx r9d, sil
    *(bytes<0>*)<sym> = t697;
    *(bytes<0>*)<sym> = t698;

    // 0x1816c990f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5678;

    // 0x1816c994b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t699;
    *(uint8_t*)0x7fff001fee06 = t700;
    *(uint8_t*)0x7fff001fee05 = t701;
    *(uint8_t*)0x7fff001fee04 = t702;
    *(uint8_t*)0x7fff001fee03 = t703;
    *(uint8_t*)0x7fff001fee02 = t704;
    *(uint8_t*)0x7fff001fee01 = t705;
    *(uint64_t*)0x7fff001fee00 = v5774;

    // 0x1816c9963: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5768;

    // 0x1816c996a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5820;

    // 0x1816c996e: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5628;

    // 0x1816c9979: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t706;
    *(uint8_t*)0x7fff001fee0e = t707;
    *(uint8_t*)0x7fff001fee0d = t708;
    *(uint8_t*)0x7fff001fee0c = t709;
    *(uint8_t*)0x7fff001fee0b = t710;
    *(uint8_t*)0x7fff001fee0a = t711;
    *(uint8_t*)0x7fff001fee09 = t712;
    *(uint64_t*)0x7fff001fee08 = v5853;

    // 0x1816c9995: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5888;

    // 0x1816c9a19: cmp r10, rax
    *(bytes<0>*)<sym> = v6079;

    // 0x1816c9a1f: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1816c9a63: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v5711;

    // 0x1816c9ad4: cmp rbx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c9aed: cmp rdx, r14
    *(bytes<0>*)<sym> = 0xfffffff81cf24942;

    // 0x1816c9af3: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c9b98: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6538;

    // 0x1816c9ba0: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t713;
    *(uint8_t*)0x7fff001fee7e = t714;
    *(uint8_t*)0x7fff001fee7d = t715;
    *(uint8_t*)0x7fff001fee7c = t716;
    *(uint8_t*)0x7fff001fee7b = t717;
    *(uint8_t*)0x7fff001fee7a = t718;
    *(uint8_t*)0x7fff001fee79 = t719;
    *(uint64_t*)0x7fff001fee78 = v6551;

    // 0x1816c9ba9: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t720;
    *(uint8_t*)0x7fff001feebe = t721;
    *(uint8_t*)0x7fff001feebd = t722;
    *(uint8_t*)0x7fff001feebc = t723;
    *(uint8_t*)0x7fff001feebb = t724;
    *(uint8_t*)0x7fff001feeba = t725;
    *(uint8_t*)0x7fff001feeb9 = t726;
    *(uint64_t*)0x7fff001feeb8 = v6564;

    // 0x1816c9bae: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t727;
    *(uint8_t*)0x7fff001feec6 = t728;
    *(uint8_t*)0x7fff001feec5 = t729;
    *(uint8_t*)0x7fff001feec4 = t730;
    *(uint8_t*)0x7fff001feec3 = t731;
    *(uint8_t*)0x7fff001feec2 = t732;
    *(uint8_t*)0x7fff001feec1 = t733;
    *(uint64_t*)0x7fff001feec0 = v6015;

    // 0x1816c9bb6: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t734;
    *(uint8_t*)0x7fff001feee6 = t735;
    *(uint8_t*)0x7fff001feee5 = t736;
    *(uint8_t*)0x7fff001feee4 = t737;
    *(uint8_t*)0x7fff001feee3 = t738;
    *(uint8_t*)0x7fff001feee2 = t739;
    *(uint8_t*)0x7fff001feee1 = t740;
    *(uint64_t*)0x7fff001feee0 = v6248;

    // 0x1816c9bbe: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t741;
    *(uint8_t*)0x7fff001feefe = t742;
    *(uint8_t*)0x7fff001feefd = t743;
    *(uint8_t*)0x7fff001feefc = t744;
    *(uint8_t*)0x7fff001feefb = t745;
    *(uint8_t*)0x7fff001feefa = t746;
    *(uint8_t*)0x7fff001feef9 = t747;
    *(uint64_t*)0x7fff001feef8 = v6418;

    // 0x1816c9bc6: mov qword ptr [r12 + 0xc0], rsi
    *(uint64_t*)0x7fff001fef00 = v6474;

    // 0x1816c9bd6: movzx edx, dl
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x1816c9bf4: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t750;
    *(uint8_t*)0x7fff001fef0e = t751;
    *(uint8_t*)0x7fff001fef0d = t752;
    *(uint8_t*)0x7fff001fef0c = t753;
    *(uint8_t*)0x7fff001fef0b = t754;
    *(uint8_t*)0x7fff001fef0a = t755;
    *(uint8_t*)0x7fff001fef09 = t756;
    *(uint64_t*)0x7fff001fef08 = v6664;

    // 0x1816c9c4b: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v6765;

    // 0x1816c9c7e: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t757;
    *(uint8_t*)0x7fff001fef7e = t758;
    *(uint8_t*)0x7fff001fef7d = t759;
    *(uint8_t*)0x7fff001fef7c = t760;
    *(uint8_t*)0x7fff001fef7b = t761;
    *(uint8_t*)0x7fff001fef7a = t762;
    *(uint8_t*)0x7fff001fef79 = t763;
    *(uint64_t*)0x7fff001fef78 = v6827;

    // 0x1816c9cac: mov qword ptr [r12 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v6869;

    // 0x1816c9cb4: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v6856;

    // 0x1816c9cea: imul edx, edi
    *(bytes<0>*)<sym> = t764;

    // 0x1816c9d61: imul r9d, edi
    *(bytes<0>*)<sym> = t765;

    // 0x1816c9d90: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t766;
    *(uint8_t*)0x7fff001fefb6 = t767;
    *(uint8_t*)0x7fff001fefb5 = t768;
    *(uint8_t*)0x7fff001fefb4 = t769;
    *(uint8_t*)0x7fff001fefb3 = t770;
    *(uint8_t*)0x7fff001fefb2 = t771;
    *(uint8_t*)0x7fff001fefb1 = t772;
    *(uint64_t*)0x7fff001fefb0 = v7121;

    // 0x1816c9dbe: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7163;

    // 0x1816c9dc6: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7150;

    // 0x1816c9e0b: mov qword ptr [r12 + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7267;

    // 0x1816c9ea0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7430;

    // 0x1816c9edb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7485;

    // 0x180e37242: push rbp
    *(uint8_t*)0x7fff001fee37 = t773;
    *(uint8_t*)0x7fff001fee36 = t774;
    *(uint8_t*)0x7fff001fee35 = t775;
    *(uint8_t*)0x7fff001fee34 = t776;
    *(uint8_t*)0x7fff001fee33 = t777;
    *(uint8_t*)0x7fff001fee32 = t778;
    *(uint8_t*)0x7fff001fee31 = t779;
    *(uint64_t*)0x7fff001fee30 = v7692;

    // 0x180e37255: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x77;
    *(uint8_t*)0x7fff001fed8e = 0xd4;
    *(uint8_t*)0x7fff001fed8d = 0x2f;
    *(uint8_t*)0x7fff001fed8c = 0x97;
    *(uint8_t*)0x7fff001fed8b = 0x87;
    *(uint8_t*)0x7fff001fed8a = 0x36;
    *(uint8_t*)0x7fff001fed89 = 0x30;
    *(uint64_t*)0x7fff001fed88 = v7719;

    // 0x180e37264: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t780;
    *(uint8_t*)0x7fff001fec26 = t781;
    *(uint8_t*)0x7fff001fec25 = t782;
    *(uint8_t*)0x7fff001fec24 = t783;
    *(uint8_t*)0x7fff001fec23 = t784;
    *(uint8_t*)0x7fff001fec22 = t785;
    *(uint8_t*)0x7fff001fec21 = t786;
    *(uint64_t*)0x7fff001fec20 = v7732;

    // 0x180e3727f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc4e10e828e7becea;

    // 0x180e37289: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7764;

    // 0x180e37294: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7781;

    // 0x180e372b9: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7827;

    // 0x180e372d7: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7853;

    // 0x180e372e5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x134d930406ee38d3;

    // 0x180e372e8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180e372f8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x134d930406ee38d4;

    // 0x180e372ff: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7903;

    // 0x180e3730d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3cd92de5006493bb;

    // 0x180e37310: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x89;
    *(uint8_t*)0x7fff001fed9e = 0x86;
    *(uint8_t*)0x7fff001fed9d = 0x9b;
    *(uint8_t*)0x7fff001fed9c = 0xcd;
    *(uint8_t*)0x7fff001fed9b = 0x43;
    *(uint8_t*)0x7fff001fed9a = 0x1e;
    *(uint8_t*)0x7fff001fed99 = 0x8d;
    *(uint64_t*)0x7fff001fed98 = v7745;

    // 0x180e37397: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t787;
    *(uint8_t*)0x7fff001fec96 = t788;
    *(uint8_t*)0x7fff001fec95 = t789;
    *(uint8_t*)0x7fff001fec94 = t790;
    *(uint8_t*)0x7fff001fec93 = t791;
    *(uint8_t*)0x7fff001fec92 = t792;
    *(uint8_t*)0x7fff001fec91 = t793;
    *(uint64_t*)0x7fff001fec90 = v8004;

    // 0x180e373c3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t794;
    *(uint8_t*)0x7fff001fedee = t795;
    *(uint8_t*)0x7fff001feded = t796;
    *(uint8_t*)0x7fff001fedec = t797;
    *(uint8_t*)0x7fff001fedeb = t798;
    *(uint8_t*)0x7fff001fedea = t799;
    *(uint8_t*)0x7fff001fede9 = t800;
    *(uint64_t*)0x7fff001fede8 = v8113;

    // 0x180e373d4: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t801;
    *(uint8_t*)0x7fff001feca6 = t802;
    *(uint8_t*)0x7fff001feca5 = t803;
    *(uint8_t*)0x7fff001feca4 = t804;
    *(uint8_t*)0x7fff001feca3 = t805;
    *(uint8_t*)0x7fff001feca2 = t806;
    *(uint8_t*)0x7fff001feca1 = t807;
    *(uint64_t*)0x7fff001feca0 = v8049;

    // 0x180e37410: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t808;
    *(uint8_t*)0x7fff001fedf6 = t809;
    *(uint8_t*)0x7fff001fedf5 = t810;
    *(uint8_t*)0x7fff001fedf4 = t811;
    *(uint8_t*)0x7fff001fedf3 = t812;
    *(uint8_t*)0x7fff001fedf2 = t813;
    *(uint8_t*)0x7fff001fedf1 = t814;
    *(uint64_t*)0x7fff001fedf0 = v8206;

    // 0x180e37421: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v8186;

    // 0x180e374a1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t815;
    *(uint8_t*)0x7fff001fede6 = t816;
    *(uint8_t*)0x7fff001fede5 = t817;
    *(uint8_t*)0x7fff001fede4 = t818;
    *(uint8_t*)0x7fff001fede3 = t819;
    *(uint8_t*)0x7fff001fede2 = t820;
    *(uint8_t*)0x7fff001fede1 = t821;
    *(uint64_t*)0x7fff001fede0 = v8379;

    // 0x180e374a9: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t822;
    *(uint8_t*)0x7fff001fee2c = t822;

    // 0x180e374bd: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t823;
    *(uint8_t*)0x7fff001fed76 = t824;
    *(uint8_t*)0x7fff001fed75 = t825;
    *(uint8_t*)0x7fff001fed74 = t826;
    *(uint8_t*)0x7fff001fed73 = t827;
    *(uint8_t*)0x7fff001fed72 = t828;
    *(uint8_t*)0x7fff001fed71 = t829;
    *(uint64_t*)0x7fff001fed70 = v8250;

    // 0x180e374e6: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t830;
    *(uint8_t*)0x7fff001fec36 = t831;
    *(uint8_t*)0x7fff001fec35 = t832;
    *(uint8_t*)0x7fff001fec34 = t833;
    *(uint8_t*)0x7fff001fec33 = t834;
    *(uint8_t*)0x7fff001fec32 = t835;
    *(uint8_t*)0x7fff001fec31 = t836;
    *(uint64_t*)0x7fff001fec30 = v8350;

    // 0x180e374fe: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = t837;
    *(uint8_t*)0x7fff001fee2b = t837;

    // 0x180e37541: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t838;
    *(uint8_t*)0x7fff001fee2d = t838;

    // 0x180e375b9: mov qword ptr [rbp - 0x1f0], r15
    *(uint8_t*)0x7fff001fec47 = t839;
    *(uint8_t*)0x7fff001fec46 = t840;
    *(uint8_t*)0x7fff001fec45 = t841;
    *(uint8_t*)0x7fff001fec44 = t842;
    *(uint8_t*)0x7fff001fec43 = t843;
    *(uint8_t*)0x7fff001fec42 = t844;
    *(uint8_t*)0x7fff001fec41 = t845;
    *(uint64_t*)0x7fff001fec40 = v8579;

    // 0x180e375f2: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t846;
    *(uint8_t*)0x7fff001fec56 = t847;
    *(uint8_t*)0x7fff001fec55 = t848;
    *(uint8_t*)0x7fff001fec54 = t849;
    *(uint8_t*)0x7fff001fec53 = t850;
    *(uint8_t*)0x7fff001fec52 = t851;
    *(uint8_t*)0x7fff001fec51 = t852;
    *(uint64_t*)0x7fff001fec50 = v8628;

    // 0x180e37662: mov ecx, ebx
    *(bytes<0>*)<sym> = t853;

    // 0x180e3766f: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8919;

    // 0x180e37679: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8937;

    // 0x180e3768b: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x2;

    // 0x180e37690: movzx ecx, cl
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x180e37699: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8952;

    // 0x180e376ed: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t856;
    *(uint8_t*)0x7fff001fec5e = t857;
    *(uint8_t*)0x7fff001fec5d = t858;
    *(uint8_t*)0x7fff001fec5c = t859;
    *(uint8_t*)0x7fff001fec5b = t860;
    *(uint8_t*)0x7fff001fec5a = t861;
    *(uint8_t*)0x7fff001fec59 = t862;
    *(uint64_t*)0x7fff001fec58 = v9039;

    // 0x180e37701: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t863;
    *(uint8_t*)0x7fff001fec2e = t864;
    *(uint8_t*)0x7fff001fec2d = t865;
    *(uint8_t*)0x7fff001fec2c = t866;
    *(uint8_t*)0x7fff001fec2b = t867;
    *(uint8_t*)0x7fff001fec2a = t868;
    *(uint8_t*)0x7fff001fec29 = t869;
    *(uint64_t*)0x7fff001fec28 = v9062;

    // 0x180e37718: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t870;
    *(uint8_t*)0x7fff001fec6e = t871;
    *(uint8_t*)0x7fff001fec6d = t872;
    *(uint8_t*)0x7fff001fec6c = t873;
    *(uint8_t*)0x7fff001fec6b = t874;
    *(uint8_t*)0x7fff001fec6a = t875;
    *(uint8_t*)0x7fff001fec69 = t876;
    *(uint64_t*)0x7fff001fec68 = v9083;

    // 0x180e3772c: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t877;
    *(uint8_t*)0x7fff001fec3e = t878;
    *(uint8_t*)0x7fff001fec3d = t879;
    *(uint8_t*)0x7fff001fec3c = t880;
    *(uint8_t*)0x7fff001fec3b = t881;
    *(uint8_t*)0x7fff001fec3a = t882;
    *(uint8_t*)0x7fff001fec39 = t883;
    *(uint64_t*)0x7fff001fec38 = v9106;

    // 0x180e37745: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9141;

    // 0x180e37765: and edx, edi
    *(bytes<0>*)<sym> = t884;

    // 0x180e3776a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t885;
    *(uint8_t*)0x7fff001fede6 = t886;
    *(uint8_t*)0x7fff001fede5 = t887;
    *(uint8_t*)0x7fff001fede4 = t888;
    *(uint8_t*)0x7fff001fede3 = t889;
    *(uint8_t*)0x7fff001fede2 = t890;
    *(uint8_t*)0x7fff001fede1 = t891;
    *(uint64_t*)0x7fff001fede0 = v9191;

    // 0x180e37789: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9250;

    // 0x180e37796: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t892;
    *(uint8_t*)0x7fff001fec86 = t893;
    *(uint8_t*)0x7fff001fec85 = t894;
    *(uint8_t*)0x7fff001fec84 = t895;
    *(uint8_t*)0x7fff001fec83 = t896;
    *(uint8_t*)0x7fff001fec82 = t897;
    *(uint8_t*)0x7fff001fec81 = t898;
    *(uint64_t*)0x7fff001fec80 = v9265;

    // 0x180e377a3: movzx eax, al
    *(bytes<0>*)<sym> = t899;
    *(bytes<0>*)<sym> = t900;

    // 0x180e377a9: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t901;
    *(uint8_t*)0x7fff001fec8e = t902;
    *(uint8_t*)0x7fff001fec8d = t903;
    *(uint8_t*)0x7fff001fec8c = t904;
    *(uint8_t*)0x7fff001fec8b = t905;
    *(uint8_t*)0x7fff001fec8a = t906;
    *(uint8_t*)0x7fff001fec89 = t907;
    *(uint64_t*)0x7fff001fec88 = v9296;

    // 0x180e37809: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9372;

    // 0x180e3781c: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t908;
    *(uint8_t*)0x7fff001fec76 = t909;
    *(uint8_t*)0x7fff001fec75 = t910;
    *(uint8_t*)0x7fff001fec74 = t911;
    *(uint8_t*)0x7fff001fec73 = t912;
    *(uint8_t*)0x7fff001fec72 = t913;
    *(uint8_t*)0x7fff001fec71 = t914;
    *(uint64_t*)0x7fff001fec70 = v9393;

    // 0x180e3782e: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v9410;

    // 0x180e37840: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v9427;

    // 0x180e3784f: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9444;

    // 0x180e3786d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9465;

    // 0x180e37887: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9787363000;

    // 0x180e3789a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9530;

    // 0x180e378ab: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3cd92de5006493bc;

    // 0x180e378dd: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9617;

    // 0x180e37908: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t915;
    *(uint8_t*)0x7fff001fedfe = t916;
    *(uint8_t*)0x7fff001fedfd = t917;
    *(uint8_t*)0x7fff001fedfc = t918;
    *(uint8_t*)0x7fff001fedfb = t919;
    *(uint8_t*)0x7fff001fedfa = t920;
    *(uint8_t*)0x7fff001fedf9 = t921;
    *(uint64_t*)0x7fff001fedf8 = v9661;

    // 0x180e37933: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xa6;
    *(uint8_t*)0x7fff001fed16 = 0xc1;
    *(uint8_t*)0x7fff001fed15 = 0x2e;
    *(uint8_t*)0x7fff001fed14 = 0x11;
    *(uint8_t*)0x7fff001fed13 = 0xcb;
    *(uint8_t*)0x7fff001fed12 = 0x74;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v9708;

    // 0x180e3793e: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9727;

    // 0x180e37951: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9787363000;

    // 0x180e37961: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x77;
    *(uint8_t*)0x7fff001fecfe = 0xd4;
    *(uint8_t*)0x7fff001fecfd = 0x2f;
    *(uint8_t*)0x7fff001fecfc = 0x97;
    *(uint8_t*)0x7fff001fecfb = 0x87;
    *(uint8_t*)0x7fff001fecfa = 0x36;
    *(uint8_t*)0x7fff001fecf9 = 0x30;
    *(uint64_t*)0x7fff001fecf8 = v9778;

    // 0x180e37975: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x88;
    *(uint8_t*)0x7fff001fed06 = 0x2c;
    *(uint8_t*)0x7fff001fed05 = 0x50;
    *(uint8_t*)0x7fff001fed04 = 0x67;
    *(uint8_t*)0x7fff001fed03 = 0x78;
    *(uint8_t*)0x7fff001fed02 = 0xe9;
    *(uint8_t*)0x7fff001fed01 = 0xbd;
    *(uint64_t*)0x7fff001fed00 = v9808;

    // 0x180e37988: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9787363000;

    // 0x180e37998: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x77;
    *(uint8_t*)0x7fff001fed0e = 0xd4;
    *(uint8_t*)0x7fff001fed0d = 0x2f;
    *(uint8_t*)0x7fff001fed0c = 0x97;
    *(uint8_t*)0x7fff001fed0b = 0x87;
    *(uint8_t*)0x7fff001fed0a = 0x36;
    *(uint8_t*)0x7fff001fed09 = 0x30;
    *(uint64_t*)0x7fff001fed08 = v9859;

    // 0x180e379a9: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x88;
    *(uint8_t*)0x7fff001fed26 = 0x2c;
    *(uint8_t*)0x7fff001fed25 = 0x50;
    *(uint8_t*)0x7fff001fed24 = 0x67;
    *(uint8_t*)0x7fff001fed23 = 0x78;
    *(uint8_t*)0x7fff001fed22 = 0xe9;
    *(uint8_t*)0x7fff001fed21 = 0xbd;
    *(uint64_t*)0x7fff001fed20 = v9887;

    // 0x180e379bc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9787363000;

    // 0x180e379cc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x77;
    *(uint8_t*)0x7fff001fed2e = 0xd4;
    *(uint8_t*)0x7fff001fed2d = 0x2f;
    *(uint8_t*)0x7fff001fed2c = 0x97;
    *(uint8_t*)0x7fff001fed2b = 0x87;
    *(uint8_t*)0x7fff001fed2a = 0x36;
    *(uint8_t*)0x7fff001fed29 = 0x30;
    *(uint64_t*)0x7fff001fed28 = v9938;

    // 0x180e379dd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x88;
    *(uint8_t*)0x7fff001fed36 = 0x2c;
    *(uint8_t*)0x7fff001fed35 = 0x50;
    *(uint8_t*)0x7fff001fed34 = 0x67;
    *(uint8_t*)0x7fff001fed33 = 0x78;
    *(uint8_t*)0x7fff001fed32 = 0xe9;
    *(uint8_t*)0x7fff001fed31 = 0xbd;
    *(uint64_t*)0x7fff001fed30 = v9966;

    // 0x180e379f0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9787363000;

    // 0x180e37a00: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x77;
    *(uint8_t*)0x7fff001fed3e = 0xd4;
    *(uint8_t*)0x7fff001fed3d = 0x2f;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0x87;
    *(uint8_t*)0x7fff001fed3a = 0x36;
    *(uint8_t*)0x7fff001fed39 = 0x31;
    *(uint64_t*)0x7fff001fed38 = v10017;

    // 0x180e37a11: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x88;
    *(uint8_t*)0x7fff001fed46 = 0x2c;
    *(uint8_t*)0x7fff001fed45 = 0x50;
    *(uint8_t*)0x7fff001fed44 = 0x67;
    *(uint8_t*)0x7fff001fed43 = 0x78;
    *(uint8_t*)0x7fff001fed42 = 0xe9;
    *(uint8_t*)0x7fff001fed41 = 0xbd;
    *(uint64_t*)0x7fff001fed40 = v10045;

    // 0x180e37a24: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x9787363000;

    // 0x180e37a3a: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v9567;

    // 0x180e37a6a: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xf0;
    *(uint64_t*)0x7fff001fec98 = v10131;

    // 0x180e37a7a: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x38;

    // 0x180e37a92: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e37ac8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v10310;

    // 0x180e37aee: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x110;

    // 0x180e37b19: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x7ffb669;

    // 0x180e37b35: mov dword ptr [rbp - 0x9c], r10d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x2f;
    *(uint32_t*)0x7fff001fed94 = 0x2f;

    // 0x180e37b3e: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x180e37b5f: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x30;

    // 0x180e37b9a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x80;
    *(uint8_t*)0x7fff001fed5a = 0x33;
    *(uint8_t*)0x7fff001fed59 = 0xd;
    *(uint64_t*)0x7fff001fed58 = v10590;

    // 0x180e37bc1: cmp rax, r8
    *(bytes<0>*)<sym> = 0x118;

    // 0x180e37be8: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v10494;

    // 0x180e37bfb: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x180e37c11: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x30;

    // 0x180e37c63: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x80;
    *(uint8_t*)0x7fff001fed62 = 0x33;
    *(uint8_t*)0x7fff001fed61 = 0xd;
    *(uint64_t*)0x7fff001fed60 = v10840;

    // 0x180e37c71: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x120;

    // 0x180e37c97: cmp edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0xf83458ef;

    // 0x180e37ca8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x6b;
    *(uint8_t*)0x7fff001fee26 = 0x1f;
    *(uint8_t*)0x7fff001fee25 = 0x9c;
    *(uint8_t*)0x7fff001fee24 = 0xc4;
    *(uint8_t*)0x7fff001fee23 = 0x34;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0x2a;
    *(uint64_t*)0x7fff001fee20 = v10943;

    // 0x180e37cb1: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t922;
    *(uint8_t*)0x7fff001fecf6 = t923;
    *(uint8_t*)0x7fff001fecf5 = t924;
    *(uint8_t*)0x7fff001fecf4 = t925;
    *(uint8_t*)0x7fff001fecf3 = t926;
    *(uint8_t*)0x7fff001fecf2 = t927;
    *(uint8_t*)0x7fff001fecf1 = t928;
    *(uint64_t*)0x7fff001fecf0 = v10956;

    // 0x180e37cbd: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t929;
    *(uint8_t*)0x7fff001fecee = t930;
    *(uint8_t*)0x7fff001feced = t931;
    *(uint8_t*)0x7fff001fecec = t932;
    *(uint8_t*)0x7fff001feceb = t933;
    *(uint8_t*)0x7fff001fecea = t934;
    *(uint8_t*)0x7fff001fece9 = t935;
    *(uint64_t*)0x7fff001fece8 = v10969;

    // 0x180e37ccc: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t936;
    *(uint8_t*)0x7fff001fece6 = t937;
    *(uint8_t*)0x7fff001fece5 = t938;
    *(uint8_t*)0x7fff001fece4 = t939;
    *(uint8_t*)0x7fff001fece3 = t940;
    *(uint8_t*)0x7fff001fece2 = t941;
    *(uint8_t*)0x7fff001fece1 = t942;
    *(uint64_t*)0x7fff001fece0 = v10982;

    // 0x180e37cdb: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t943;
    *(uint8_t*)0x7fff001fecde = t944;
    *(uint8_t*)0x7fff001fecdd = t945;
    *(uint8_t*)0x7fff001fecdc = t946;
    *(uint8_t*)0x7fff001fecdb = t947;
    *(uint8_t*)0x7fff001fecda = t948;
    *(uint8_t*)0x7fff001fecd9 = t949;
    *(uint64_t*)0x7fff001fecd8 = v10995;

    // 0x180e37cea: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t950;
    *(uint8_t*)0x7fff001fecd6 = t951;
    *(uint8_t*)0x7fff001fecd5 = t952;
    *(uint8_t*)0x7fff001fecd4 = t953;
    *(uint8_t*)0x7fff001fecd3 = t954;
    *(uint8_t*)0x7fff001fecd2 = t955;
    *(uint8_t*)0x7fff001fecd1 = t956;
    *(uint64_t*)0x7fff001fecd0 = v11008;

    // 0x180e37cf9: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11021;

    // 0x180e37d08: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11034;

    // 0x180e37d17: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t957;
    *(uint8_t*)0x7fff001fecbe = t958;
    *(uint8_t*)0x7fff001fecbd = t959;
    *(uint8_t*)0x7fff001fecbc = t960;
    *(uint8_t*)0x7fff001fecbb = t961;
    *(uint8_t*)0x7fff001fecba = t962;
    *(uint8_t*)0x7fff001fecb9 = t963;
    *(uint64_t*)0x7fff001fecb8 = v11047;

    // 0x180e37d26: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t964;
    *(uint8_t*)0x7fff001fecb6 = t965;
    *(uint8_t*)0x7fff001fecb5 = t966;
    *(uint8_t*)0x7fff001fecb4 = t967;
    *(uint8_t*)0x7fff001fecb3 = t968;
    *(uint8_t*)0x7fff001fecb2 = t969;
    *(uint8_t*)0x7fff001fecb1 = t970;
    *(uint64_t*)0x7fff001fecb0 = v11060;

    // 0x180e37d35: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11073;

    // 0x180e37d41: mov qword ptr [rsi + r9], r8
    *(uint64_t*)0x7fff001fee18 = v11088;

    // 0x180e37d51: cmp esi, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180e37d66: mov qword ptr [rsi + r9], rdx
    *(uint64_t*)0x7fff001fee18 = v11140;

    // 0x180e37d97: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x80;
    *(uint8_t*)0x7fff001fedda = 0x34;
    *(uint8_t*)0x7fff001fedd9 = 0xf;
    *(uint64_t*)0x7fff001fedd8 = v11211;

    // 0x180e37ed1: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001fee1f = 0xa6;
    *(uint8_t*)0x7fff001fee1e = 0xc1;
    *(uint8_t*)0x7fff001fee1d = 0x2e;
    *(uint8_t*)0x7fff001fee1c = 0x11;
    *(uint8_t*)0x7fff001fee1b = 0xcb;
    *(uint8_t*)0x7fff001fee1a = 0x74;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v11567;

    // 0x180e37ee9: cmp r15, rcx
    *(bytes<0>*)<sym> = t971;

    // 0x180e37ef4: and ecx, r10d
    *(bytes<0>*)<sym> = t972;

    // 0x180e37f19: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t973;
    *(uint8_t*)0x7fff001fee0e = t974;
    *(uint8_t*)0x7fff001fee0d = t975;
    *(uint8_t*)0x7fff001fee0c = t976;
    *(uint8_t*)0x7fff001fee0b = t977;
    *(uint8_t*)0x7fff001fee0a = t978;
    *(uint8_t*)0x7fff001fee09 = t979;
    *(uint64_t*)0x7fff001fee08 = v11622;

    // 0x180e37f42: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xa6;
    *(uint8_t*)0x7fff001fedf6 = 0xc1;
    *(uint8_t*)0x7fff001fedf5 = 0x2e;
    *(uint8_t*)0x7fff001fedf4 = 0x11;
    *(uint8_t*)0x7fff001fedf3 = 0xcb;
    *(uint8_t*)0x7fff001fedf2 = 0x74;
    *(uint8_t*)0x7fff001fedf1 = 0xff;
    *(uint64_t*)0x7fff001fedf0 = v11685;

    // 0x180e37f58: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xa6;
    *(uint8_t*)0x7fff001fee16 = 0xc1;
    *(uint8_t*)0x7fff001fee15 = 0x2e;
    *(uint8_t*)0x7fff001fee14 = 0x11;
    *(uint8_t*)0x7fff001fee13 = 0xcb;
    *(uint8_t*)0x7fff001fee12 = 0x74;
    *(uint8_t*)0x7fff001fee11 = 0xff;
    *(uint64_t*)0x7fff001fee10 = v11702;

    // 0x180e37f6e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa6;
    *(uint8_t*)0x7fff001fedd6 = 0xc1;
    *(uint8_t*)0x7fff001fedd5 = 0x2e;
    *(uint8_t*)0x7fff001fedd4 = 0x11;
    *(uint8_t*)0x7fff001fedd3 = 0xcb;
    *(uint8_t*)0x7fff001fedd2 = 0x74;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v11719;

    // 0x180e37f84: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xa6;
    *(uint8_t*)0x7fff001fedee = 0xc1;
    *(uint8_t*)0x7fff001feded = 0x2e;
    *(uint8_t*)0x7fff001fedec = 0x11;
    *(uint8_t*)0x7fff001fedeb = 0xcb;
    *(uint8_t*)0x7fff001fedea = 0x74;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v11736;

    // 0x180e37f93: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11751;

    // 0x180e37fad: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11770;

    // 0x180e37fb9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11785;

    // 0x180e37ff1: movzx ecx, dil
    *(bytes<0>*)<sym> = t980;
    *(bytes<0>*)<sym> = t981;

    // 0x180e37ffc: and eax, ecx
    *(bytes<0>*)<sym> = t982;

    // 0x180e3801c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t983;
    *(uint8_t*)0x7fff001fee06 = t984;
    *(uint8_t*)0x7fff001fee05 = t985;
    *(uint8_t*)0x7fff001fee04 = t986;
    *(uint8_t*)0x7fff001fee03 = t987;
    *(uint8_t*)0x7fff001fee02 = t988;
    *(uint8_t*)0x7fff001fee01 = t989;
    *(uint64_t*)0x7fff001fee00 = v11893;

    // 0x180e38059: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t990;
    *(uint8_t*)0x7fff001feda6 = t991;
    *(uint8_t*)0x7fff001feda5 = t992;
    *(uint8_t*)0x7fff001feda4 = t993;
    *(uint8_t*)0x7fff001feda3 = t994;
    *(uint8_t*)0x7fff001feda2 = t995;
    *(uint8_t*)0x7fff001feda1 = t996;
    *(uint64_t*)0x7fff001feda0 = v11858;

    // 0x180e38133: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t997;
    *(uint8_t*)0x7fff001fee46 = t998;
    *(uint8_t*)0x7fff001fee45 = t999;
    *(uint8_t*)0x7fff001fee44 = t1000;
    *(uint8_t*)0x7fff001fee43 = t1001;
    *(uint8_t*)0x7fff001fee42 = t1002;
    *(uint8_t*)0x7fff001fee41 = t1003;
    *(uint64_t*)0x7fff001fee40 = v12213;

    // 0x180e38152: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1004;
    *(uint8_t*)0x7fff001fee4e = t1005;
    *(uint8_t*)0x7fff001fee4d = t1006;
    *(uint8_t*)0x7fff001fee4c = t1007;
    *(uint8_t*)0x7fff001fee4b = t1008;
    *(uint8_t*)0x7fff001fee4a = t1009;
    *(uint8_t*)0x7fff001fee49 = t1010;
    *(uint64_t*)0x7fff001fee48 = v12252;

    // 0x180e381b2: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t1011;
    *(uint8_t*)0x7fff001fee7e = t1012;
    *(uint8_t*)0x7fff001fee7d = t1013;
    *(uint8_t*)0x7fff001fee7c = t1014;
    *(uint8_t*)0x7fff001fee7b = t1015;
    *(uint8_t*)0x7fff001fee7a = t1016;
    *(uint8_t*)0x7fff001fee79 = t1017;
    *(uint64_t*)0x7fff001fee78 = v12354;

    // 0x180e38209: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t1018;
    *(uint8_t*)0x7fff001feebe = t1019;
    *(uint8_t*)0x7fff001feebd = t1020;
    *(uint8_t*)0x7fff001feebc = t1021;
    *(uint8_t*)0x7fff001feebb = t1022;
    *(uint8_t*)0x7fff001feeba = t1023;
    *(uint8_t*)0x7fff001feeb9 = t1024;
    *(uint64_t*)0x7fff001feeb8 = v12463;

    // 0x180e3825c: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t1025;
    *(uint8_t*)0x7fff001feec6 = t1026;
    *(uint8_t*)0x7fff001feec5 = t1027;
    *(uint8_t*)0x7fff001feec4 = t1028;
    *(uint8_t*)0x7fff001feec3 = t1029;
    *(uint8_t*)0x7fff001feec2 = t1030;
    *(uint8_t*)0x7fff001feec1 = t1031;
    *(uint64_t*)0x7fff001feec0 = v12556;

    // 0x180e38286: movzx ecx, cl
    *(bytes<0>*)<sym> = t1032;
    *(bytes<0>*)<sym> = t1033;

    // 0x180e38293: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1034;
    *(uint8_t*)0x7fff001feee6 = t1035;
    *(uint8_t*)0x7fff001feee5 = t1036;
    *(uint8_t*)0x7fff001feee4 = t1037;
    *(uint8_t*)0x7fff001feee3 = t1038;
    *(uint8_t*)0x7fff001feee2 = t1039;
    *(uint8_t*)0x7fff001feee1 = t1040;
    *(uint64_t*)0x7fff001feee0 = v12634;

    // 0x180e382ca: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t1041;
    *(uint8_t*)0x7fff001feefe = t1042;
    *(uint8_t*)0x7fff001feefd = t1043;
    *(uint8_t*)0x7fff001feefc = t1044;
    *(uint8_t*)0x7fff001feefb = t1045;
    *(uint8_t*)0x7fff001feefa = t1046;
    *(uint8_t*)0x7fff001feef9 = t1047;
    *(uint64_t*)0x7fff001feef8 = v12719;

    // 0x180e382ef: mov qword ptr [r12 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t1048;
    *(uint8_t*)0x7fff001fef06 = t1049;
    *(uint8_t*)0x7fff001fef05 = t1050;
    *(uint8_t*)0x7fff001fef04 = t1051;
    *(uint8_t*)0x7fff001fef03 = t1052;
    *(uint8_t*)0x7fff001fef02 = t1053;
    *(uint8_t*)0x7fff001fef01 = t1054;
    *(uint64_t*)0x7fff001fef00 = v12748;

    // 0x180e382fe: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1055;
    *(uint8_t*)0x7fff001fef0e = t1056;
    *(uint8_t*)0x7fff001fef0d = t1057;
    *(uint8_t*)0x7fff001fef0c = t1058;
    *(uint8_t*)0x7fff001fef0b = t1059;
    *(uint8_t*)0x7fff001fef0a = t1060;
    *(uint8_t*)0x7fff001fef09 = t1061;
    *(uint64_t*)0x7fff001fef08 = v12767;

    // 0x180e3831b: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1062;
    *(uint8_t*)0x7fff001fef36 = t1063;
    *(uint8_t*)0x7fff001fef35 = t1064;
    *(uint8_t*)0x7fff001fef34 = t1065;
    *(uint8_t*)0x7fff001fef33 = t1066;
    *(uint8_t*)0x7fff001fef32 = t1067;
    *(uint8_t*)0x7fff001fef31 = t1068;
    *(uint64_t*)0x7fff001fef30 = v12796;

    // 0x180e3835a: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v12871;

    // 0x180e38377: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1069;
    *(uint8_t*)0x7fff001fef66 = t1070;
    *(uint8_t*)0x7fff001fef65 = t1071;
    *(uint8_t*)0x7fff001fef64 = t1072;
    *(uint8_t*)0x7fff001fef63 = t1073;
    *(uint8_t*)0x7fff001fef62 = t1074;
    *(uint8_t*)0x7fff001fef61 = t1075;
    *(uint64_t*)0x7fff001fef60 = v12906;

    // 0x180e3837f: mov qword ptr [r12 + 0x138], r14
    *(uint8_t*)0x7fff001fef7f = t1076;
    *(uint8_t*)0x7fff001fef7e = t1077;
    *(uint8_t*)0x7fff001fef7d = t1078;
    *(uint8_t*)0x7fff001fef7c = t1079;
    *(uint8_t*)0x7fff001fef7b = t1080;
    *(uint8_t*)0x7fff001fef7a = t1081;
    *(uint8_t*)0x7fff001fef79 = t1082;
    *(uint64_t*)0x7fff001fef78 = v12409;

    // 0x180e383ad: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v12946;

    // 0x180e383b5: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v12959;

    // 0x180e383d0: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1083;
    *(uint8_t*)0x7fff001fefb6 = t1084;
    *(uint8_t*)0x7fff001fefb5 = t1085;
    *(uint8_t*)0x7fff001fefb4 = t1086;
    *(uint8_t*)0x7fff001fefb3 = t1087;
    *(uint8_t*)0x7fff001fefb2 = t1088;
    *(uint8_t*)0x7fff001fefb1 = t1089;
    *(uint64_t*)0x7fff001fefb0 = v13005;

    // 0x180e383ed: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t1090;
    *(uint8_t*)0x7fff001fefbe = t1091;
    *(uint8_t*)0x7fff001fefbd = t1092;
    *(uint8_t*)0x7fff001fefbc = t1093;
    *(uint8_t*)0x7fff001fefbb = t1094;
    *(uint8_t*)0x7fff001fefba = t1095;
    *(uint8_t*)0x7fff001fefb9 = t1096;
    *(uint64_t*)0x7fff001fefb8 = v13040;

    // 0x180e38418: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v13082;

    // 0x180e38420: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v13069;

    // 0x180e38488: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1097;
    *(uint8_t*)0x7fff001fefde = t1098;
    *(uint8_t*)0x7fff001fefdd = t1099;
    *(uint8_t*)0x7fff001fefdc = t1100;
    *(uint8_t*)0x7fff001fefdb = t1101;
    *(uint8_t*)0x7fff001fefda = t1102;
    *(uint8_t*)0x7fff001fefd9 = t1103;
    *(uint64_t*)0x7fff001fefd8 = v13205;

    // 0x180e384e0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1104;
    *(uint8_t*)0x7fff001fefe6 = t1105;
    *(uint8_t*)0x7fff001fefe5 = t1106;
    *(uint8_t*)0x7fff001fefe4 = t1107;
    *(uint8_t*)0x7fff001fefe3 = t1108;
    *(uint8_t*)0x7fff001fefe2 = t1109;
    *(uint8_t*)0x7fff001fefe1 = t1110;
    *(uint64_t*)0x7fff001fefe0 = v13297;

    // 0x180e384fa: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1111;
    *(uint8_t*)0x7fff001fefee = t1112;
    *(uint8_t*)0x7fff001fefed = t1113;
    *(uint8_t*)0x7fff001fefec = t1114;
    *(uint8_t*)0x7fff001fefeb = t1115;
    *(uint8_t*)0x7fff001fefea = t1116;
    *(uint8_t*)0x7fff001fefe9 = t1117;
    *(uint64_t*)0x7fff001fefe8 = v13330;

    // 0x1803e38d6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x1803e38db;

    // 0x1803e38e3: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x1803e38e8;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t1118;
    *(uint8_t*)0x7fff001feff6 = t1119;
    *(uint8_t*)0x7fff001feff5 = t1120;
    *(uint8_t*)0x7fff001feff4 = t1121;
    *(uint8_t*)0x7fff001feff3 = t1122;
    *(uint8_t*)0x7fff001feff2 = t1123;
    *(uint8_t*)0x7fff001feff1 = t1124;
    *(uint64_t*)0x7fff001feff0 = v13567;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t1125;
    *(uint8_t*)0x7fff001fefee = t1126;
    *(uint8_t*)0x7fff001fefed = t1127;
    *(uint8_t*)0x7fff001fefec = t1128;
    *(uint8_t*)0x7fff001fefeb = t1129;
    *(uint8_t*)0x7fff001fefea = t1130;
    *(uint8_t*)0x7fff001fefe9 = t1131;
    *(uint64_t*)0x7fff001fefe8 = v13525;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1132;
    *(uint8_t*)0x7fff001fefe6 = t1133;
    *(uint8_t*)0x7fff001fefe5 = t1134;
    *(uint8_t*)0x7fff001fefe4 = t1135;
    *(uint8_t*)0x7fff001fefe3 = t1136;
    *(uint8_t*)0x7fff001fefe2 = t1137;
    *(uint8_t*)0x7fff001fefe1 = t1138;
    *(uint64_t*)0x7fff001fefe0 = v13559;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t1139;
```
