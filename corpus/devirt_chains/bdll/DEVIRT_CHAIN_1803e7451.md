# Devirtualized pseudocode — chain bdll_1803e7451

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e7451` |
| seed | `0x98a84457939dab71` |
| insns_emulated | `3878` |
| expected_insns | `1162` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7fb6b6c9e1b92f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1126 |
| raw mem_writes | 6544 |
| stmts after lifting | 2534 |
| constant-only writes before fold | 1171 |
| constant-only writes after fold  | 1171 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 629 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x8ba984862f3f8f94
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc7fb6b6c9e1b92f8
```

## CSE common sub-expressions

```
    t1 = (v3495 ^ v3491)
    t2 = (v3497 * v3491)
    t3 = (v3508 >> 0x3c)
    t4 = (v3517 >> 0x20)
    t5 = (v3519 >> (zext<64>(extract<7:0>(v3510)) & 0x3f))
    t6 = (v3526 ^ v3504)
    t7 = (v3542 ^ v3540)
    t8 = (v3544 * v3540)
    t9 = (v3555 >> 0x3c)
   t10 = (v3564 >> 0x20)
   t11 = (v3566 >> (zext<64>(extract<7:0>(v3557)) & 0x3f))
   t12 = (v3533 * v3491)
   t13 = (v3573 ^ v3551)
   t14 = (v3584 * v3540)
   t15 = (v3580 ^ v3591)
   t16 = (v3604 ^ v3602)
   t17 = (v3606 * v3602)
   t18 = (v3617 >> 0x3c)
   t19 = (v3637 >> 0x20)
   t20 = (v3639 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t21 = (v3653 + v3595)
   t22 = (v3646 ^ v3613)
   t23 = (v3663 * v3602)
   t24 = (v3670 ^ v3591)
   t25 = (v3681 ^ v3674)
   t26 = (v3692 ^ v3690)
   t27 = (v3694 * v3690)
   t28 = (v3705 >> 0x3c)
   t29 = (v3714 >> 0x20)
   t30 = (v3716 >> (zext<64>(extract<7:0>(v3707)) & 0x3f))
   t31 = (v3723 ^ v3701)
   t32 = (v3730 * v3690)
   t33 = (v3737 ^ v3591)
   t34 = (v3748 ^ v3741)
   t35 = (v3750 | v3683)
   t36 = concat(0x0, ((v3769 == 1) ? 0x1 : 0x0))
   t37 = (v3493 ^ v3773)
   t38 = (v3775 * v3773)
   t39 = (v3786 >> 0x3c)
   t40 = (v3795 >> 0x20)
   t41 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t42 = (v3804 ^ v3782)
   t43 = (v3811 * v3773)
   t44 = (v3818 ^ v3591)
   t45 = concat(0x0, ((v3844 == 1) ? 0x1 : 0x0))
   t46 = (v3861 * v3208)
   t47 = (v3869 + v3234)
   t48 = (v3883 ^ v3881)
   t49 = (v3885 * v3881)
   t50 = (v3896 >> 0x3c)
   t51 = (v3905 >> 0x20)
   t52 = (v3907 >> (zext<64>(extract<7:0>(v3898)) & 0x3f))
   t53 = zext<?>(v3921)
   t54 = (v3922 * v3655)
   t55 = (v3914 ^ v3892)
   t56 = (v3933 * v3881)
   t57 = (v3946 ^ v3944)
   t58 = (v3948 * v3944)
   t59 = (v3959 >> 0x3c)
   t60 = (v3968 >> 0x20)
   t61 = (v3970 >> (zext<64>(extract<7:0>(v3961)) & 0x3f))
   t62 = (v3977 ^ v3955)
   t63 = (v3984 * v3944)
   t64 = (v4015 - v3929)
   t65 = (v3940 ^ v3991)
   t66 = (v4047 ^ v4040)
   t67 = (v4062 ^ v4060)
   t68 = (v4064 * v4060)
   t69 = (v4075 >> 0x3c)
   t70 = (v4084 >> 0x20)
   t71 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
   t72 = (v4093 ^ v4071)
   t73 = (v4100 * v4060)
   t74 = (v4107 ^ v3991)
   t75 = (v4118 ^ v4111)
   t76 = (v4120 | v4049)
   t77 = concat(0x38baddb314b2d5, ((v4136 == 1) ? 0x1 : 0x0))
   t78 = (v4142 ^ v4140)
   t79 = (v4155 * v4140)
   t80 = (v4166 >> 0x3c)
   t81 = (v4175 >> 0x20)
   t82 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t83 = (v4184 ^ v4162)
   t84 = (v4191 * v4140)
   t85 = concat(0x0, (0x1 & ((v4136 == 1) ? 0x1 : 0x0)))
   t86 = (v4198 ^ v3991)
   t87 = concat(0x0, ((v4231 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4293)
   t89 = (v3873 ^ v4300)
   t90 = (v4302 * v4300)
   t91 = (v4313 >> 0x3c)
   t92 = (v4322 >> 0x20)
   t93 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t94 = zext<?>(v4338)
   t95 = (v4331 ^ v4309)
   t96 = (v4357 * v4300)
   t97 = (v4364 ^ v3991)
   t98 = (v4375 + v3929)
   t99 = (v3929 + v4025)
  t100 = (v4368 - v4396)
  t101 = (v4412 + v4404)
  t102 = (v4414 * v4339)
  t103 = (v4396 + v4422)
  t104 = (v4465 - v4446)
  t105 = (v5127 - v5134)
  t106 = (v5138 - v5136)
  t107 = (v5154 + v5146)
  t108 = (v5781 - v5134)
  t109 = (v5783 - v5136)
  t110 = (v5791 - v5593)
  t111 = (v5807 + v5799)
  t112 = (v5817 + v4377)
  t113 = (v5819 + v4422)
  t114 = (v5827 + v5136)
  t115 = (v5835 + v5593)
  t116 = (v5843 + v5866)
  t117 = (v5895 - v5897)
  t118 = (v5953 | v5955)
  t119 = (v5933 | v5957)
  t120 = (v5975 * v5899)
  t121 = (v5982 + v5897)
  t122 = (v6013 + v3234)
  t123 = (v6030 - v6022)
  t124 = (v6032 + v6040)
  t125 = (v6066 * v6042)
  t126 = -(v6022)
  t127 = (v6079 - v6073)
  t128 = (v6087 + v6040)
  t129 = (v6103 + v6022)
  t130 = (v6128 - v6073)
  t131 = (v6130 - v6124)
  t132 = (v6073 + v6105)
  t133 = (v6146 + v6124)
  t134 = (v6172 ^ v6168)
  t135 = (v6174 * v6168)
  t136 = (v6185 >> 0x3c)
  t137 = (v6194 >> 0x20)
  t138 = (v6196 >> (zext<64>(extract<7:0>(v6187)) & 0x3f))
  t139 = (v6154 + v6166)
  t140 = (v6170 ^ v6229)
  t141 = (v6231 * v6229)
  t142 = (v6242 >> 0x3c)
  t143 = (v6251 >> 0x20)
  t144 = (v6253 >> (zext<64>(extract<7:0>(v6244)) & 0x3f))
  t145 = (v6203 ^ v6181)
  t146 = (v6267 * v6168)
  t147 = (v6260 ^ v6238)
  t148 = (v6278 * v6229)
  t149 = (v6285 ^ v6274)
  t150 = (v6326 - v6328)
  t151 = (v6328 + v6338)
  t152 = (v6361 ^ v6289)
  t153 = (v6381 + v6363)
  t154 = (v6383 ^ v6402)
  t155 = (v6404 - v6353)
  t156 = (v6422 * v5955)
  t157 = (v6434 ^ v6402)
  t158 = (v6436 - v6353)
  t159 = (v6454 - v6430)
  t160 = (v6472 + v6430)
  t161 = zext<?>(v6647)
  t162 = zext<?>(v6655)
  t163 = zext<?>(v6664)
  t164 = zext<?>(v6671)
  t165 = (v6680 >> 0x14)
  t166 = zext<?>(v6698)
  t167 = (v6462 + v6476)
  t168 = zext<?>(v6736)
  t169 = zext<?>(v6744)
  t170 = (v6752 >> 0x15)
  t171 = zext<?>(v6779)
  t172 = concat(0x0, (((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((~(v6814) & ~(v6818)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6822)
  t175 = zext<?>(v6833)
  t176 = zext<?>(v6842)
  t177 = (v6843 << 0x15)
  t178 = (v6745 | v6853)
  t179 = (v6867 >> 0x29)
  t180 = zext<?>(v6885)
  t181 = zext<?>(v6895)
  t182 = zext<?>(v6903)
  t183 = (v6911 >> 0x2a)
  t184 = zext<?>(v6956)
  t185 = concat(0x0, (((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6989)
  t187 = concat(0x0, ((v7010 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7014)
  t189 = zext<?>(v7017)
  t190 = zext<?>(v7025)
  t191 = concat(0x0, (((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7057)
  t193 = zext<?>(v7066)
  t194 = concat(0x0, ((v7087 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7091)
  t196 = zext<?>(v7094)
  t197 = zext<?>(v7102)
  t198 = zext<?>(v7110)
  t199 = zext<?>(v7121)
  t200 = zext<?>(v7130)
  t201 = (v7131 << 0x2a)
  t202 = (v6860 & v7148)
  t203 = (v7150 | v7141)
  t204 = (v7166 >> 0x3f)
  t205 = zext<?>(v7184)
  t206 = (v7192 >> 0x3e)
  t207 = zext<?>(v7208)
  t208 = zext<?>(v7216)
  t209 = zext<?>(v7226)
  t210 = zext<?>(v7234)
  t211 = concat(0x1fff, (((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0))
  t212 = concat(0x0, (((v7010 == 1) ? 0x1 : 0x0) & v6986))
  t213 = concat(0x0, ((((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0) | (((v7010 == 1) ? 0x1 : 0x0) & v6986)))
  t214 = zext<?>(v7266)
  t215 = concat(extract<63:8>(v7164), ((v7280 == 1) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v7164), (((v7280 == 1) ? 0x1 : 0x0) & ((((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0) | (((v7010 == 1) ? 0x1 : 0x0) & v6986))))
  t217 = concat(extract<63:8>(v7164), ((((v7280 == 1) ? 0x1 : 0x0) & ((((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0) | (((v7010 == 1) ? 0x1 : 0x0) & v6986))) | (((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0)))
  t218 = concat(extract<63:8>(v7164), (((((v7280 == 1) ? 0x1 : 0x0) & ((((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0) | (((v7010 == 1) ? 0x1 : 0x0) & v6986))) | (((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7216)))
  t219 = concat(0x1fff, (((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, (((v7087 == 1) ? 0x1 : 0x0) & v7054))
  t221 = concat(0x0, ((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) | (((v7087 == 1) ? 0x1 : 0x0) & v7054)))
  t222 = zext<?>(v7329)
  t223 = zext<?>(v7338)
  t224 = concat(extract<63:8>(v7217), ((v7352 == 1) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v7217), (((v7352 == 1) ? 0x1 : 0x0) & ((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) | (((v7087 == 1) ? 0x1 : 0x0) & v7054))))
  t226 = concat(extract<63:8>(v7217), ((((v7352 == 1) ? 0x1 : 0x0) & ((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) | (((v7087 == 1) ? 0x1 : 0x0) & v7054))) | (((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0)))
  t227 = concat(extract<63:8>(v7217), (((((v7352 == 1) ? 0x1 : 0x0) & ((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) | (((v7087 == 1) ? 0x1 : 0x0) & v7054))) | (((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0)) ^ (((((v7280 == 1) ? 0x1 : 0x0) & ((((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0) | (((v7010 == 1) ? 0x1 : 0x0) & v6986))) | (((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7216))))
  t228 = zext<?>(v7378)
  t229 = (v7379 << 0x3f)
  t230 = ((extract<0:0>((v7157 >> 0x3f)) == 0) ? v7157 : (v7157 & (v7157 - 0x8000000000000000)))
  t231 = (v7389 | v7381)
  t232 = (v7409 + v6338)
  t233 = (v7391 - v7419)
  t234 = (v7419 + v7429)
  t235 = (v7411 + v7429)
  t236 = -(v7441)
  t237 = (v7482 - v7480)
  t238 = (v7494 + v7480)
  t239 = (v7513 - v7498)
  t240 = (v7523 + v7515)
  t241 = (v7533 ^ v6289)
  t242 = (v7525 + v7535)
  t243 = (v7542 * v4339)
  t244 = (v7494 + v7569)
  t245 = (v7484 - v7573)
  t246 = (v7573 + v7960)
  t247 = -(v7962)
  t248 = (v7978 - v3195)
  t249 = (v7980 + v7989)
  t250 = (v7569 + v7498)
  t251 = (v8016 + v7960)
  t252 = (v7970 - v8034)
  t253 = (v8024 + v8034)
  t254 = -(v8123)
  t255 = (v8135 + v8123)
  t256 = (v8170 * v8162)
  t257 = (v8178 - v8172)
  t258 = (v8162 - v8172)
  t259 = (v8202 + v8212)
  t260 = (v8194 - v8212)
  t261 = (v8234 + v8216)
  t262 = (v8259 - v8257)
  t263 = (v8271 + v8257)
  t264 = (v8283 ^ v6289)
  t265 = (v8292 - v8275)
  t266 = (v8302 + v8294)
  t267 = (v8304 + v8285)
  t268 = (v8312 * v8320)
  t269 = -(v8275)
  t270 = (v8275 + v8322)
  t271 = (v8328 - v8322)
  t272 = (v8352 + v8336)
  t273 = (v8375 - v8377)
  t274 = (v8377 + v8389)
  t275 = (v8379 - v8389)
  t276 = (v8411 - v8395)
  t277 = (v8413 * v8320)
  t278 = (v8395 + v8421)
  t279 = (v8403 - v8421)
  t280 = (v8443 + v8427)
  t281 = (v8457 - v8449)
  t282 = (v8467 + v8449)
  t283 = -(v8492)
  t284 = (v8502 + v8494)
  t285 = (v8530 * v8425)
  t286 = (v8524 - v8532)
  t287 = (v8536 + v8542)
  t288 = concat(0x0, (0x1 | ((v4231 == 0) ? 0x1 : 0x0)))
  t289 = concat(extract<63:8>(v8427), ((v4125 == 0) ? 0x1 : 0x0))
  t290 = concat(extract<63:8>(v8427), (((v4125 == 0) ? 0x1 : 0x0) | ((v4054 == 0) ? 0x1 : 0x0)))
  t291 = concat(extract<63:8>(v8427), ((((v4125 == 0) ? 0x1 : 0x0) | ((v4054 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4231 == 0) ? 0x1 : 0x0))))
  t292 = zext<?>(v8593)
  t293 = (v8594 * v8504)
  t294 = (v8600 + v8596)
  t295 = (v8610 - v8602)
  t296 = (v8620 + v8612)
  t297 = (v8596 + v6383)
  t298 = (v8634 + v8630)
  t299 = (v8706 + v4377)
  t300 = (v8542 - v8558)
  t301 = (v8528 + v8733)
  t302 = (v8733 - v8749)
  t303 = (v8761 + v8753)
  t304 = (v8763 + 0x6bed6)
  t305 = (v8783 + v8532)
  t306 = (v8791 + v8558)
  t307 = (v8799 + v8749)
  t308 = (v8815 + v5876)
  t309 = (v8831 + v8823)
  t310 = (v9017 * v9015)
  t311 = (v9023 >> 0x20)
  t312 = (v9032 >> 0x3c)
  t313 = (v9025 >> (zext<64>(extract<7:0>(v9034)) & 0x3f))
  t314 = (v9041 ^ v9019)
  t315 = (v9050 * v9015)
  t316 = (v9057 ^ v9013)
  t317 = (v9068 * v9061)
  t318 = -(v9070)
  t319 = (v9086 * v9061)
  t320 = -(v9088)
  t321 = (v9104 * v9061)
  t322 = -(v9106)
  t323 = (v9122 * v9061)
  t324 = (v9128 ^ v9013)
  t325 = (v9130 ^ v9124)
  t326 = (v9144 * v9061)
  t327 = (v9150 - v9146)
  t328 = extract<63:56>(v2059)
  t329 = extract<55:48>(v2059)
  t330 = extract<47:40>(v2059)
  t331 = extract<39:32>(v2059)
  t332 = extract<31:24>(v2059)
  t333 = extract<23:16>(v2059)
  t334 = extract<15:8>(v2059)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2048)
  t350 = extract<55:48>(v2048)
  t351 = extract<47:40>(v2048)
  t352 = extract<39:32>(v2048)
  t353 = extract<31:24>(v2048)
  t354 = extract<23:16>(v2048)
  t355 = extract<15:8>(v2048)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2054)
  t371 = extract<55:48>(v2054)
  t372 = extract<47:40>(v2054)
  t373 = extract<39:32>(v2054)
  t374 = extract<31:24>(v2054)
  t375 = extract<23:16>(v2054)
  t376 = extract<15:8>(v2054)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2247)
  t385 = extract<55:48>(v2247)
  t386 = extract<47:40>(v2247)
  t387 = extract<39:32>(v2247)
  t388 = extract<31:24>(v2247)
  t389 = extract<23:16>(v2247)
  t390 = extract<15:8>(v2247)
  t391 = extract<63:56>(v2058)
  t392 = extract<55:48>(v2058)
  t393 = extract<47:40>(v2058)
  t394 = extract<39:32>(v2058)
  t395 = extract<31:24>(v2058)
  t396 = extract<23:16>(v2058)
  t397 = extract<15:8>(v2058)
  t398 = extract<63:56>(v2053)
  t399 = extract<55:48>(v2053)
  t400 = extract<47:40>(v2053)
  t401 = extract<39:32>(v2053)
  t402 = extract<31:24>(v2053)
  t403 = extract<23:16>(v2053)
  t404 = extract<15:8>(v2053)
  t405 = extract<63:56>(v2057)
  t406 = extract<55:48>(v2057)
  t407 = extract<47:40>(v2057)
  t408 = extract<39:32>(v2057)
  t409 = extract<31:24>(v2057)
  t410 = extract<23:16>(v2057)
  t411 = extract<15:8>(v2057)
  t412 = extract<63:56>(v3143)
  t413 = extract<55:48>(v3143)
  t414 = extract<47:40>(v3143)
  t415 = extract<39:32>(v3143)
  t416 = extract<31:24>(v3143)
  t417 = extract<23:16>(v3143)
  t418 = extract<15:8>(v3143)
  t419 = extract<63:56>(v3156)
  t420 = extract<55:48>(v3156)
  t421 = extract<47:40>(v3156)
  t422 = extract<39:32>(v3156)
  t423 = extract<31:24>(v3156)
  t424 = extract<23:16>(v3156)
  t425 = extract<15:8>(v3156)
  t426 = extract<63:56>(v3182)
  t427 = extract<55:48>(v3182)
  t428 = extract<47:40>(v3182)
  t429 = extract<39:32>(v3182)
  t430 = extract<31:24>(v3182)
  t431 = extract<23:16>(v3182)
  t432 = extract<15:8>(v3182)
  t433 = extract<63:56>(v3195)
  t434 = extract<55:48>(v3195)
  t435 = extract<47:40>(v3195)
  t436 = extract<39:32>(v3195)
  t437 = extract<31:24>(v3195)
  t438 = extract<23:16>(v3195)
  t439 = extract<15:8>(v3195)
  t440 = extract<63:56>(v3208)
  t441 = extract<55:48>(v3208)
  t442 = extract<47:40>(v3208)
  t443 = extract<39:32>(v3208)
  t444 = extract<31:24>(v3208)
  t445 = extract<23:16>(v3208)
  t446 = extract<15:8>(v3208)
  t447 = extract<63:56>(v3221)
  t448 = extract<55:48>(v3221)
  t449 = extract<47:40>(v3221)
  t450 = extract<39:32>(v3221)
  t451 = extract<31:24>(v3221)
  t452 = extract<23:16>(v3221)
  t453 = extract<15:8>(v3221)
  t454 = extract<63:56>(v3234)
  t455 = extract<55:48>(v3234)
  t456 = extract<47:40>(v3234)
  t457 = extract<39:32>(v3234)
  t458 = extract<31:24>(v3234)
  t459 = extract<23:16>(v3234)
  t460 = extract<15:8>(v3234)
  t461 = extract<63:56>(v3247)
  t462 = extract<55:48>(v3247)
  t463 = extract<47:40>(v3247)
  t464 = extract<39:32>(v3247)
  t465 = extract<31:24>(v3247)
  t466 = extract<23:16>(v3247)
  t467 = extract<15:8>(v3247)
  t468 = (v3822 - v3829)
  t469 = (extract<31:0>(v3846) & extract<31:0>(v3771))
  t470 = extract<63:56>(v4025)
  t471 = extract<55:48>(v4025)
  t472 = extract<47:40>(v4025)
  t473 = extract<39:32>(v4025)
  t474 = extract<31:24>(v4025)
  t475 = extract<23:16>(v4025)
  t476 = extract<15:8>(v4025)
  t477 = ((v4054 == 0) ? 0x1 : 0x0)
  t478 = ((v4125 == 0) ? 0x1 : 0x0)
  t479 = extract<63:56>(v3873)
  t480 = extract<55:48>(v3873)
  t481 = extract<47:40>(v3873)
  t482 = extract<39:32>(v3873)
  t483 = extract<31:24>(v3873)
  t484 = extract<23:16>(v3873)
  t485 = extract<15:8>(v3873)
  t486 = (v4209 - v4216)
  t487 = (0x1 & ((v4136 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v4292)
  t489 = ((v4231 == 0) ? 0x1 : 0x0)
  t490 = (extract<31:0>(v4290) & v4293)
  t491 = extract<63:56>(v4339)
  t492 = extract<55:48>(v4339)
  t493 = extract<47:40>(v4339)
  t494 = extract<39:32>(v4339)
  t495 = extract<31:24>(v4338)
  t496 = extract<23:16>(v4338)
  t497 = extract<15:8>(v4338)
  t498 = extract<63:56>(v4377)
  t499 = extract<55:48>(v4377)
  t500 = extract<47:40>(v4377)
  t501 = extract<39:32>(v4377)
  t502 = extract<31:24>(v4377)
  t503 = extract<23:16>(v4377)
  t504 = extract<15:8>(v4377)
  t505 = extract<63:56>(v4422)
  t506 = extract<55:48>(v4422)
  t507 = extract<47:40>(v4422)
  t508 = extract<39:32>(v4422)
  t509 = extract<31:24>(v4422)
  t510 = extract<23:16>(v4422)
  t511 = extract<15:8>(v4422)
  t512 = extract<63:56>(v4446)
  t513 = extract<55:48>(v4446)
  t514 = extract<47:40>(v4446)
  t515 = extract<39:32>(v4446)
  t516 = extract<31:24>(v4446)
  t517 = extract<23:16>(v4446)
  t518 = extract<15:8>(v4446)
  t519 = extract<63:56>(v4488)
  t520 = extract<55:48>(v4488)
  t521 = extract<47:40>(v4488)
  t522 = extract<39:32>(v4488)
  t523 = extract<31:24>(v4488)
  t524 = extract<23:16>(v4488)
  t525 = extract<15:8>(v4488)
  t526 = extract<63:56>(v5876)
  t527 = extract<55:48>(v5876)
  t528 = extract<47:40>(v5876)
  t529 = extract<39:32>(v5876)
  t530 = extract<31:24>(v5876)
  t531 = extract<23:16>(v5876)
  t532 = extract<15:8>(v5876)
  t533 = extract<63:56>(v5957)
  t534 = extract<55:48>(v5957)
  t535 = extract<47:40>(v5957)
  t536 = extract<39:32>(v5957)
  t537 = extract<31:24>(v5957)
  t538 = extract<23:16>(v5957)
  t539 = extract<15:8>(v5957)
  t540 = extract<63:56>(v5986)
  t541 = extract<55:48>(v5986)
  t542 = extract<47:40>(v5986)
  t543 = extract<39:32>(v5986)
  t544 = extract<31:24>(v5986)
  t545 = extract<23:16>(v5986)
  t546 = extract<15:8>(v5986)
  t547 = extract<63:56>(v6105)
  t548 = extract<55:48>(v6105)
  t549 = extract<47:40>(v6105)
  t550 = extract<39:32>(v6105)
  t551 = extract<31:24>(v6105)
  t552 = extract<23:16>(v6105)
  t553 = extract<15:8>(v6105)
  t554 = extract<63:56>(v6210)
  t555 = extract<55:48>(v6210)
  t556 = extract<47:40>(v6210)
  t557 = extract<39:32>(v6210)
  t558 = extract<31:24>(v6210)
  t559 = extract<23:16>(v6210)
  t560 = extract<15:8>(v6210)
  t561 = extract<63:56>(v6289)
  t562 = extract<55:48>(v6289)
  t563 = extract<47:40>(v6289)
  t564 = extract<39:32>(v6289)
  t565 = extract<31:24>(v6289)
  t566 = extract<23:16>(v6289)
  t567 = extract<15:8>(v6289)
  t568 = extract<63:56>(v6338)
  t569 = extract<55:48>(v6338)
  t570 = extract<47:40>(v6338)
  t571 = extract<39:32>(v6338)
  t572 = extract<31:24>(v6338)
  t573 = extract<23:16>(v6338)
  t574 = extract<15:8>(v6338)
  t575 = extract<63:56>(v6363)
  t576 = extract<55:48>(v6363)
  t577 = extract<47:40>(v6363)
  t578 = extract<39:32>(v6363)
  t579 = extract<31:24>(v6363)
  t580 = extract<23:16>(v6363)
  t581 = extract<15:8>(v6363)
  t582 = extract<63:56>(v6383)
  t583 = extract<55:48>(v6383)
  t584 = extract<47:40>(v6383)
  t585 = extract<39:32>(v6383)
  t586 = extract<31:24>(v6383)
  t587 = extract<23:16>(v6383)
  t588 = extract<15:8>(v6383)
  t589 = extract<63:56>(v6404)
  t590 = extract<55:48>(v6404)
  t591 = extract<47:40>(v6404)
  t592 = extract<39:32>(v6404)
  t593 = extract<31:24>(v6404)
  t594 = extract<23:16>(v6404)
  t595 = extract<15:8>(v6404)
  t596 = extract<63:56>(v6436)
  t597 = extract<55:48>(v6436)
  t598 = extract<47:40>(v6436)
  t599 = extract<39:32>(v6436)
  t600 = extract<31:24>(v6436)
  t601 = extract<23:16>(v6436)
  t602 = extract<15:8>(v6436)
  t603 = extract<63:56>(v6476)
  t604 = extract<55:48>(v6476)
  t605 = extract<47:40>(v6476)
  t606 = extract<39:32>(v6476)
  t607 = extract<31:24>(v6476)
  t608 = extract<23:16>(v6476)
  t609 = extract<15:8>(v6476)
  t610 = (0x57ac157f & extract<31:0>(v6645))
  t611 = (v6647 + v6647)
  t612 = extract<31:0>((v6635 + v6402))
  t613 = (v6664 - v6655)
  t614 = (extract<31:0>(v6682) & 0xa232e57a)
  t615 = extract<63:56>(v6706)
  t616 = extract<55:48>(v6706)
  t617 = extract<47:40>(v6706)
  t618 = extract<39:32>(v6706)
  t619 = extract<31:24>(v6706)
  t620 = extract<23:16>(v6706)
  t621 = extract<15:8>(v6706)
  t622 = (v6664 & 0x1fffff)
  t623 = (v6671 & 0x1fffff)
  t624 = (0xd11972bd + extract<31:0>(v6754))
  t625 = (0xc157f - v6736)
  t626 = (v6744 - v6736)
  t627 = (v6779 + extract<31:0>(v6803))
  t628 = (v6822 - v6698)
  t629 = (v6833 - extract<31:0>(v6820))
  t630 = (extract<31:0>(v6869) & 0x725d11)
  t631 = (v6822 & 0x1fffff)
  t632 = (v6842 & 0x1fffff)
  t633 = extract<63:56>(v6913)
  t634 = extract<55:48>(v6913)
  t635 = extract<47:40>(v6913)
  t636 = extract<39:32>(v6913)
  t637 = extract<31:24>(v6913)
  t638 = extract<23:16>(v6913)
  t639 = extract<15:8>(v6913)
  t640 = (0x392e88 + extract<31:0>(v6913))
  t641 = (0x1972bd - v6895)
  t642 = (((~(v6797) & ~(v6801)) == 1) ? 0x1 : 0x0)
  t643 = extract<31:0>(v6803)
  t644 = (extract<31:0>(v6754) + extract<31:0>(v6803))
  t645 = (v6989 & 0x1fffff)
  t646 = extract<31:0>(v7012)
  t647 = (v7014 & extract<31:0>(v6803))
  t648 = (v7017 | extract<31:0>(v6980))
  t649 = (v6903 - v6895)
  t650 = (((~(v6814) & ~(v6818)) == 1) ? 0x1 : 0x0)
  t651 = extract<31:0>(v6820)
  t652 = (v6698 + extract<31:0>(v6820))
  t653 = -(v7057)
  t654 = (v7066 & 0x1fffff)
  t655 = extract<31:0>(v7089)
  t656 = (v7091 & extract<31:0>(v6820))
  t657 = (v7094 | extract<31:0>(v7048))
  t658 = (v6956 + v7025)
  t659 = (v7110 - v6885)
  t660 = (v7121 - v7102)
  t661 = (extract<31:0>(v7168) ^ 0x1)
  t662 = (extract<31:0>(v7194) & 0x3)
  t663 = (v7208 ^ v7184)
  t664 = (v7110 & 0x1fffff)
  t665 = (v7130 & 0x1fffff)
  t666 = (0x192e88 - v7226)
  t667 = (v7025 + extract<31:0>(v6913))
  t668 = (v7266 & 0x1fffff)
  t669 = (v7234 - v7226)
  t670 = (v7102 + v6885)
  t671 = -(v7329)
  t672 = (v7338 & 0x1fffff)
  t673 = (((((v7352 == 1) ? 0x1 : 0x0) & ((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) | (((v7087 == 1) ? 0x1 : 0x0) & v7054))) | (((~(v7307) & ~(v7311)) == 1) ? 0x1 : 0x0)) ^ (((((v7280 == 1) ? 0x1 : 0x0) & ((((~(v6974) & ~(v6978)) == 1) ? 0x1 : 0x0) | (((v7010 == 1) ? 0x1 : 0x0) & v6986))) | (((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7216)))
  t674 = zext<?>(v7377)
  t675 = extract<63:56>(v7391)
  t676 = extract<55:48>(v7391)
  t677 = extract<47:40>(v7391)
  t678 = extract<39:32>(v7391)
  t679 = extract<31:24>(v7391)
  t680 = extract<23:16>(v7391)
  t681 = extract<15:8>(v7391)
  t682 = extract<63:56>(v7461)
  t683 = extract<55:48>(v7461)
  t684 = extract<47:40>(v7461)
  t685 = extract<39:32>(v7461)
  t686 = extract<31:24>(v7461)
  t687 = extract<23:16>(v7461)
  t688 = extract<15:8>(v7461)
  t689 = extract<63:56>(v7498)
  t690 = extract<55:48>(v7498)
  t691 = extract<47:40>(v7498)
  t692 = extract<39:32>(v7498)
  t693 = extract<31:24>(v7498)
  t694 = extract<23:16>(v7498)
  t695 = extract<15:8>(v7498)
  t696 = extract<63:56>(v7589)
  t697 = extract<55:48>(v7589)
  t698 = extract<47:40>(v7589)
  t699 = extract<39:32>(v7589)
  t700 = extract<31:24>(v7589)
  t701 = extract<23:16>(v7589)
  t702 = extract<15:8>(v7589)
  t703 = extract<63:56>(v7862)
  t704 = extract<55:48>(v7862)
  t705 = extract<47:40>(v7862)
  t706 = extract<39:32>(v7862)
  t707 = extract<31:24>(v7862)
  t708 = extract<23:16>(v7862)
  t709 = extract<15:8>(v7862)
  t710 = extract<63:56>(v7875)
  t711 = extract<55:48>(v7875)
  t712 = extract<47:40>(v7875)
  t713 = extract<39:32>(v7875)
  t714 = extract<31:24>(v7875)
  t715 = extract<23:16>(v7875)
  t716 = extract<15:8>(v7875)
  t717 = extract<63:56>(v7888)
  t718 = extract<55:48>(v7888)
  t719 = extract<47:40>(v7888)
  t720 = extract<39:32>(v7888)
  t721 = extract<31:24>(v7888)
  t722 = extract<23:16>(v7888)
  t723 = extract<15:8>(v7888)
  t724 = extract<63:56>(v7901)
  t725 = extract<55:48>(v7901)
  t726 = extract<47:40>(v7901)
  t727 = extract<39:32>(v7901)
  t728 = extract<31:24>(v7901)
  t729 = extract<23:16>(v7901)
  t730 = extract<15:8>(v7901)
  t731 = extract<63:56>(v8060)
  t732 = extract<55:48>(v8060)
  t733 = extract<47:40>(v8060)
  t734 = extract<39:32>(v8060)
  t735 = extract<31:24>(v8060)
  t736 = extract<23:16>(v8060)
  t737 = extract<15:8>(v8060)
  t738 = extract<63:56>(v8139)
  t739 = extract<55:48>(v8139)
  t740 = extract<47:40>(v8139)
  t741 = extract<39:32>(v8139)
  t742 = extract<31:24>(v8139)
  t743 = extract<23:16>(v8139)
  t744 = extract<15:8>(v8139)
  t745 = extract<63:56>(v8238)
  t746 = extract<55:48>(v8238)
  t747 = extract<47:40>(v8238)
  t748 = extract<39:32>(v8238)
  t749 = extract<31:24>(v8238)
  t750 = extract<23:16>(v8238)
  t751 = extract<15:8>(v8238)
  t752 = extract<63:56>(v8356)
  t753 = extract<55:48>(v8356)
  t754 = extract<47:40>(v8356)
  t755 = extract<39:32>(v8356)
  t756 = extract<31:24>(v8356)
  t757 = extract<23:16>(v8356)
  t758 = extract<15:8>(v8356)
  t759 = extract<63:56>(v8471)
  t760 = extract<55:48>(v8471)
  t761 = extract<47:40>(v8471)
  t762 = extract<39:32>(v8471)
  t763 = extract<31:24>(v8471)
  t764 = extract<23:16>(v8471)
  t765 = extract<15:8>(v8471)
  t766 = ((((v4125 == 0) ? 0x1 : 0x0) | ((v4054 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4231 == 0) ? 0x1 : 0x0)))
  t767 = zext<?>(v8592)
  t768 = extract<63:56>(v8642)
  t769 = extract<55:48>(v8642)
  t770 = extract<47:40>(v8642)
  t771 = extract<39:32>(v8642)
  t772 = extract<31:24>(v8642)
  t773 = extract<23:16>(v8642)
  t774 = extract<15:8>(v8642)
  t775 = extract<63:56>(v8714)
  t776 = extract<55:48>(v8714)
  t777 = extract<47:40>(v8714)
  t778 = extract<39:32>(v8714)
  t779 = extract<31:24>(v8714)
  t780 = extract<23:16>(v8714)
  t781 = extract<15:8>(v8714)
  t782 = extract<63:56>(v8889)
  t783 = extract<55:48>(v8889)
  t784 = extract<47:40>(v8889)
  t785 = extract<39:32>(v8889)
  t786 = extract<31:24>(v8889)
  t787 = extract<23:16>(v8889)
  t788 = extract<15:8>(v8889)
  t789 = extract<63:56>(v8893)
  t790 = extract<55:48>(v8893)
  t791 = extract<47:40>(v8893)
  t792 = extract<39:32>(v8893)
  t793 = extract<31:24>(v8893)
  t794 = extract<23:16>(v8893)
  t795 = extract<15:8>(v8893)
  t796 = extract<63:56>(v8909)
  t797 = extract<55:48>(v8909)
  t798 = extract<47:40>(v8909)
  t799 = extract<39:32>(v8909)
  t800 = extract<31:24>(v8909)
  t801 = extract<23:16>(v8909)
  t802 = extract<15:8>(v8909)
  t803 = extract<63:56>(v8867)
  t804 = extract<55:48>(v8867)
  t805 = extract<47:40>(v8867)
  t806 = extract<39:32>(v8867)
  t807 = extract<31:24>(v8867)
  t808 = extract<23:16>(v8867)
  t809 = extract<15:8>(v8867)
  t810 = extract<63:56>(v8901)
  t811 = extract<55:48>(v8901)
  t812 = extract<47:40>(v8901)
  t813 = extract<39:32>(v8901)
  t814 = extract<31:24>(v8901)
  t815 = extract<23:16>(v8901)
  t816 = extract<15:8>(v8901)
  t817 = extract<7:0>(v9146)
  t818 = (0x2 * extract<7:0>(v9146))
  t819 = (0x3 * extract<7:0>(v9146))
  t820 = (0x4 * extract<7:0>(v9146))
  t821 = (0x5 * extract<7:0>(v9146))
  t822 = (0x6 * extract<7:0>(v9146))
  t823 = (0x7 * extract<7:0>(v9146))
  t824 = (0x8 * extract<7:0>(v9146))
  t825 = (0x9 * extract<7:0>(v9146))
  t826 = (0xa * extract<7:0>(v9146))
  t827 = (0xb * extract<7:0>(v9146))
  t828 = (0xc * extract<7:0>(v9146))
  t829 = (0xd * extract<7:0>(v9146))
  t830 = (0xe * extract<7:0>(v9146))
  t831 = (0xf * extract<7:0>(v9146))
  t832 = (0x10 * extract<7:0>(v9146))
  t833 = (0x11 * extract<7:0>(v9146))
  t834 = (0x12 * extract<7:0>(v9146))
  t835 = (0x13 * extract<7:0>(v9146))
  t836 = (0x14 * extract<7:0>(v9146))
  t837 = (0x15 * extract<7:0>(v9146))
  t838 = (0x16 * extract<7:0>(v9146))
  t839 = (0x17 * extract<7:0>(v9146))
  t840 = (0x18 * extract<7:0>(v9146))
  t841 = (0x19 * extract<7:0>(v9146))
  t842 = (0x1a * extract<7:0>(v9146))
  t843 = (0x1b * extract<7:0>(v9146))
  t844 = (0x1c * extract<7:0>(v9146))
  t845 = (0x1d * extract<7:0>(v9146))
  t846 = (0x1e * extract<7:0>(v9146))
  t847 = (0x1f * extract<7:0>(v9146))
  t848 = (0x20 * extract<7:0>(v9146))
  t849 = (0x21 * extract<7:0>(v9146))
  t850 = (0x22 * extract<7:0>(v9146))
  t851 = (0x23 * extract<7:0>(v9146))
  t852 = (0x24 * extract<7:0>(v9146))
  t853 = (0x25 * extract<7:0>(v9146))
  t854 = (0x26 * extract<7:0>(v9146))
  t855 = (0x27 * extract<7:0>(v9146))
  t856 = (0x28 * extract<7:0>(v9146))
  t857 = (0x29 * extract<7:0>(v9146))
  t858 = (0x2a * extract<7:0>(v9146))
  t859 = (0x2b * extract<7:0>(v9146))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fa9d43: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18150a111: mov rbp, rsp
    rbp = v2770;

    // 0x18150a11b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18150a123: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18150a167: mov rax, rdi
    rax = v2840;

    // 0x18150a17a: imul rsi, r11
    rsi = v2860;

    // 0x18150a1ab: mov rax, r8
    rax = v2794;

    // 0x18150a1ae: mov rsi, rdi
    rsi = v2840;

    // 0x18150a1c1: imul r8, r11
    r8 = v2930;

    // 0x18150a1dc: mov rsi, rdi
    rsi = v2840;

    // 0x18150a1ef: imul r9, r11
    r9 = v2990;

    // 0x18150a20a: mov rsi, rdi
    rsi = v2840;

    // 0x18150a21d: imul r9, r11
    r9 = v3050;

    // 0x18150a234: mov r9, rdi
    r9 = v2840;

    // 0x18150a247: imul rsi, r11
    rsi = v3099;

    // 0x18150a25d: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x18150a268: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x18150a271: mov r9, qword ptr [r12 + 0x38]
    r9 = v2050;

    // 0x18150a27a: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x18150a286: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x18150a28f: mov r9, qword ptr [r12 + 0x80]
    r9 = v2049;

    // 0x18150a29e: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x18150a2ad: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x18150a2bc: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18150a2cb: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x18150a2da: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x18150a2f7: mov r9, r15
    r9 = v3169;

    // 0x18150a32a: imul r14, rdx
    r14 = v3331;

    // 0x18150a362: imul rsi, r11
    rsi = v3408;

    // 0x18150a37f: imul r9, rdx
    r9 = v3455;

    // 0x18150a390: mov rax, qword ptr [rbp - 0x38]
    rax = v3143;

    // 0x18150a394: mov rdi, rax
    rdi = v3493;

    // 0x18150a397: xor rdi, r9
    rdi = t1;

    // 0x18150a39a: imul rdi, r9
    rdi = t2;

    // 0x18150a39e: mov rcx, rdi
    rcx = v3504;

    // 0x18150a3a1: shr rcx, 0x3c
    rcx = t3;

    // 0x18150a3a5: mov rsi, rdi
    rsi = v3504;

    // 0x18150a3a8: shr rsi, 0x20
    rsi = t4;

    // 0x18150a3ac: shr rsi, cl
    rsi = t5;

    // 0x18150a3af: xor rsi, rdi
    rsi = t6;

    // 0x18150a3bc: mov r15, rax
    r15 = v3493;

    // 0x18150a3bf: xor r15, r10
    r15 = t7;

    // 0x18150a3c2: imul r15, r10
    r15 = t8;

    // 0x18150a3c6: mov rcx, r15
    rcx = v3551;

    // 0x18150a3c9: shr rcx, 0x3c
    rcx = t9;

    // 0x18150a3cd: mov rdi, r15
    rdi = v3551;

    // 0x18150a3d0: shr rdi, 0x20
    rdi = t10;

    // 0x18150a3d4: shr rdi, cl
    rdi = t11;

    // 0x18150a3d7: imul rsi, r9
    rsi = t12;

    // 0x18150a3db: xor rdi, r15
    rdi = t13;

    // 0x18150a3de: imul rdi, r10
    rdi = t14;

    // 0x18150a3e2: xor rsi, rdi
    rsi = t15;

    // 0x18150a3ef: mov r10, rax
    r10 = v3493;

    // 0x18150a3f2: xor r10, r9
    r10 = t16;

    // 0x18150a3f5: imul r10, r9
    r10 = t17;

    // 0x18150a3f9: mov rcx, r10
    rcx = v3613;

    // 0x18150a3fc: shr rcx, 0x3c
    rcx = t18;

    // 0x18150a407: mov r12, r10
    r12 = v3613;

    // 0x18150a40a: shr r12, 0x20
    r12 = t19;

    // 0x18150a40e: shr r12, cl
    r12 = t20;

    // 0x18150a41b: add r15, rsi
    r15 = t21;

    // 0x18150a41e: xor r12, r10
    r12 = t22;

    // 0x18150a421: imul r12, r9
    r12 = t23;

    // 0x18150a425: xor r12, rdi
    r12 = t24;

    // 0x18150a432: xor rsi, r12
    rsi = t25;

    // 0x18150a43f: mov r10, rax
    r10 = v3493;

    // 0x18150a442: xor r10, r9
    r10 = t26;

    // 0x18150a445: imul r10, r9
    r10 = t27;

    // 0x18150a449: mov rcx, r10
    rcx = v3701;

    // 0x18150a44c: shr rcx, 0x3c
    rcx = t28;

    // 0x18150a450: mov r12, r10
    r12 = v3701;

    // 0x18150a453: shr r12, 0x20
    r12 = t29;

    // 0x18150a457: shr r12, cl
    r12 = t30;

    // 0x18150a45a: xor r12, r10
    r12 = t31;

    // 0x18150a45d: imul r12, r9
    r12 = t32;

    // 0x18150a461: xor r12, rdi
    r12 = t33;

    // 0x18150a46e: xor rcx, r12
    rcx = t34;

    // 0x18150a474: or rcx, rsi
    rcx = t35;

    // 0x18150a477: sete r12b
    r12 = t36;

    // 0x18150a485: xor rax, rsi
    rax = t37;

    // 0x18150a488: imul rax, rsi
    rax = t38;

    // 0x18150a48c: mov rcx, rax
    rcx = v3782;

    // 0x18150a48f: shr rcx, 0x3c
    rcx = t39;

    // 0x18150a493: mov r10, rax
    r10 = v3782;

    // 0x18150a496: shr r10, 0x20
    r10 = t40;

    // 0x18150a49a: shr r10, cl
    r10 = t41;

    // 0x18150a49d: xor r10, rax
    r10 = t42;

    // 0x18150a4a0: imul r10, rsi
    r10 = t43;

    // 0x18150a4a4: xor r10, rdi
    r10 = t44;

    // 0x18150a4b7: sete r8b
    r8 = t45;

    // 0x18150a4c5: mov rax, qword ptr [rbp - 0x48]
    rax = v2916;

    // 0x18150a4d9: imul r10, qword ptr [rbp - 0xe8]
    r10 = t46;

    // 0x18150a4e1: add r10, qword ptr [rbp - 0x98]
    r10 = t47;

    // 0x18150a4f2: mov r9, r10
    r9 = v3873;

    // 0x18150a4f5: xor r9, rdi
    r9 = t48;

    // 0x18150a4f8: imul r9, rdi
    r9 = t49;

    // 0x18150a4fc: mov rcx, r9
    rcx = v3892;

    // 0x18150a4ff: shr rcx, 0x3c
    rcx = t50;

    // 0x18150a503: mov rsi, r9
    rsi = v3892;

    // 0x18150a506: shr rsi, 0x20
    rsi = t51;

    // 0x18150a50a: shr rsi, cl
    rsi = t52;

    // 0x18150a50d: and r8d, r12d
    r8 = t53;

    // 0x18150a510: imul r8, r15
    r8 = t54;

    // 0x18150a514: xor rsi, r9
    rsi = t55;

    // 0x18150a517: imul rsi, rdi
    rsi = t56;

    // 0x18150a525: mov r9, r10
    r9 = v3873;

    // 0x18150a528: xor r9, rdi
    r9 = t57;

    // 0x18150a52b: imul r9, rdi
    r9 = t58;

    // 0x18150a52f: mov rcx, r9
    rcx = v3955;

    // 0x18150a532: shr rcx, 0x3c
    rcx = t59;

    // 0x18150a536: mov r15, r9
    r15 = v3955;

    // 0x18150a539: shr r15, 0x20
    r15 = t60;

    // 0x18150a53d: shr r15, cl
    r15 = t61;

    // 0x18150a540: xor r15, r9
    r15 = t62;

    // 0x18150a543: imul r15, rdi
    r15 = t63;

    // 0x18150a55d: sub rax, r8
    rax = t64;

    // 0x18150a560: imul rax, rcx
    rax = v4017;

    // 0x18150a568: xor rsi, r15
    rsi = t65;

    // 0x18150a575: xor rdi, rsi
    rdi = t66;

    // 0x18150a586: mov r9, r10
    r9 = v3873;

    // 0x18150a589: xor r9, rsi
    r9 = t67;

    // 0x18150a58c: imul r9, rsi
    r9 = t68;

    // 0x18150a590: mov rcx, r9
    rcx = v4071;

    // 0x18150a593: shr rcx, 0x3c
    rcx = t69;

    // 0x18150a597: mov r12, r9
    r12 = v4071;

    // 0x18150a59a: shr r12, 0x20
    r12 = t70;

    // 0x18150a59e: shr r12, cl
    r12 = t71;

    // 0x18150a5a1: xor r12, r9
    r12 = t72;

    // 0x18150a5a4: imul r12, rsi
    r12 = t73;

    // 0x18150a5a8: xor r12, r15
    r12 = t74;

    // 0x18150a5b5: xor rcx, r12
    rcx = t75;

    // 0x18150a5bc: or rcx, rdi
    rcx = t76;

    // 0x18150a5bf: sete sil
    rsi = t77;

    // 0x18150a5cd: mov r9, r10
    r9 = v3873;

    // 0x18150a5d4: xor r9, rdi
    r9 = t78;

    // 0x18150a5d7: imul r9, rdi
    r9 = t79;

    // 0x18150a5db: mov rcx, r9
    rcx = v4162;

    // 0x18150a5de: shr rcx, 0x3c
    rcx = t80;

    // 0x18150a5e2: mov r12, r9
    r12 = v4162;

    // 0x18150a5e5: shr r12, 0x20
    r12 = t81;

    // 0x18150a5e9: shr r12, cl
    r12 = t82;

    // 0x18150a5ec: xor r12, r9
    r12 = t83;

    // 0x18150a5ef: imul r12, rdi
    r12 = t84;

    // 0x18150a5f3: and r11b, sil
    r11 = t85;

    // 0x18150a5f6: xor r12, r15
    r12 = t86;

    // 0x18150a613: mov rax, qword ptr [rbp - 0x20]
    rax = v2950;

    // 0x18150a617: mov rax, qword ptr [rcx + rax]
    rax = v2899;

    // 0x18150a62c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3010;

    // 0x18150a630: mov rax, qword ptr [rax + rcx]
    rax = v2899;

    // 0x18150a642: mov rax, qword ptr [rax + r13]
    rax = v2899;

    // 0x18150a669: sete r9b
    r9 = t87;

    // 0x18150a66d: movzx eax, r11b
    rax = t88;

    // 0x18150a67f: xor r10, rdx
    r10 = t89;

    // 0x18150a682: imul r10, rdx
    r10 = t90;

    // 0x18150a686: mov rcx, r10
    rcx = v4309;

    // 0x18150a689: shr rcx, 0x3c
    rcx = t91;

    // 0x18150a68d: mov rdi, r10
    rdi = v4309;

    // 0x18150a690: shr rdi, 0x20
    rdi = t92;

    // 0x18150a694: shr rdi, cl
    rdi = t93;

    // 0x18150a697: and r9d, eax
    r9 = t94;

    // 0x18150a69e: xor rdi, r10
    rdi = t95;

    // 0x18150a6a1: imul rdi, rdx
    rdi = t96;

    // 0x18150a6a5: xor rdi, r15
    rdi = t97;

    // 0x18150a6a8: mov rax, qword ptr [rbp - 0xe0]
    rax = v3130;

    // 0x18150a6af: add rax, r8
    rax = t98;

    // 0x18150a6b9: add r8, qword ptr [rbp - 0x30]
    r8 = t99;

    // 0x18150a6bd: sub rdi, r8
    rdi = t100;

    // 0x18150a6ca: add rcx, rdi
    rcx = t101;

    // 0x18150a6cd: imul rcx, r9
    rcx = t102;

    // 0x18150a6d5: mov rax, qword ptr [rbp - 0x48]
    rax = v2916;

    // 0x18150a6dc: add r8, rcx
    r8 = t103;

    // 0x18150a6ed: sub rcx, r8
    rcx = t104;

    // 0x18150a6f7: imul rcx, rax
    rcx = v4467;

    // 0x18150a6ff: mov rdx, r12
    rdx = v4284;

    // 0x18150a71b: mov rax, r12
    rax = v4284;

    // 0x18150a71e: mov r8, r12
    r8 = v4284;

    // 0x18150a729: mov r13, rbx
    r13 = v4288;

    // 0x18150a754: or r11, rcx
    r11 = v4635;

    // 0x18150a75d: mov rsi, rbx
    rsi = v4288;

    // 0x18150a760: mov r14, rbx
    r14 = v4288;

    // 0x18150a7c9: or r11, rax
    r11 = v4826;

    // 0x18150a7cc: mov rax, r14
    rax = v4665;

    // 0x18150a7d3: mov r14, qword ptr [rbp - 0x20]
    r14 = v4284;

    // 0x18150a82a: btr r11, 0x3f
    r11 = v4842;

    // 0x18150a82f: or r11, rax
    r11 = v5008;

    // 0x18150a83c: mov rdx, r11
    rdx = v5018;

    // 0x18150a83f: xor rdx, rax
    rdx = v5025;

    // 0x18150a846: mov rcx, rdx
    rcx = v5036;

    // 0x18150a84d: mov r8, rdx
    r8 = v5036;

    // 0x18150a868: mov rdx, r11
    rdx = v5018;

    // 0x18150a86b: xor rdx, rax
    rdx = v5076;

    // 0x18150a872: mov rcx, rdx
    rcx = v5087;

    // 0x18150a879: mov rsi, rdx
    rsi = v5087;

    // 0x18150a88d: mov r15, qword ptr [rbp - 0x70]
    r15 = v4446;

    // 0x18150a891: mov r12, qword ptr [rbp - 0x58]
    r12 = v4488;

    // 0x18150a895: sub rsi, r15
    rsi = t105;

    // 0x18150a898: sub rsi, r12
    rsi = t106;

    // 0x18150a8a5: add rdx, rsi
    rdx = t107;

    // 0x18150a8b2: mov rsi, r11
    rsi = v5018;

    // 0x18150a8b5: xor rsi, rax
    rsi = v5164;

    // 0x18150a8bc: mov rcx, rsi
    rcx = v5175;

    // 0x18150a8c3: mov rdi, rsi
    rdi = v5175;

    // 0x18150a8ee: mov rdi, r11
    rdi = v5018;

    // 0x18150a8f1: xor rdi, rsi
    rdi = v5231;

    // 0x18150a8f8: mov rcx, rdi
    rcx = v5242;

    // 0x18150a8ff: mov r9, rdi
    r9 = v5242;

    // 0x18150a920: or rcx, rax
    rcx = v5224;

    // 0x18150a930: mov rdi, r11
    rdi = v5018;

    // 0x18150a933: xor rdi, rsi
    rdi = v5307;

    // 0x18150a93a: mov rcx, rdi
    rcx = v5318;

    // 0x18150a941: mov r9, rdi
    r9 = v5318;

    // 0x18150a955: mov r10, qword ptr [rbp - 0x10]
    r10 = v3128;

    // 0x18150a96f: mov rbx, rsi
    rbx = v5391;

    // 0x18150a97c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3260;

    // 0x18150a983: mov r8, r9
    r8 = v5397;

    // 0x18150a986: xor r8, rdi
    r8 = v5395;

    // 0x18150a98d: mov rcx, r8
    rcx = v5408;

    // 0x18150a994: mov rsi, r8
    rsi = v5408;

    // 0x18150a9b4: mov rdi, r9
    rdi = v5397;

    // 0x18150a9b7: xor rdi, rax
    rdi = v5457;

    // 0x18150a9be: mov rcx, rdi
    rcx = v5468;

    // 0x18150a9c5: mov r8, rdi
    r8 = v5468;

    // 0x18150a9f0: mov rdi, r9
    rdi = v5397;

    // 0x18150a9f3: mov r14, r9
    r14 = v5397;

    // 0x18150a9f6: xor rdi, rsi
    rdi = v5524;

    // 0x18150a9fd: mov rcx, rdi
    rcx = v5537;

    // 0x18150aa04: mov r9, rdi
    r9 = v5537;

    // 0x18150aa25: imul rdx, rbx
    rdx = v5156;

    // 0x18150aa40: mov rdi, r14
    rdi = v5528;

    // 0x18150aa43: xor rdi, rsi
    rdi = v5617;

    // 0x18150aa4a: mov rcx, rdi
    rcx = v5628;

    // 0x18150aa51: mov r9, rdi
    r9 = v5628;

    // 0x18150aa7b: mov r9, rsi
    r9 = v5699;

    // 0x18150aa88: mov rdi, r14
    rdi = v5528;

    // 0x18150aa8b: xor rdi, rsi
    rdi = v5703;

    // 0x18150aa92: mov rcx, rdi
    rcx = v5714;

    // 0x18150aa99: mov r10, rdi
    r10 = v5714;

    // 0x18150aaba: mov rax, r10
    rax = v5763;

    // 0x18150aabd: sub rax, r15
    rax = t108;

    // 0x18150aac0: sub rax, r12
    rax = t109;

    // 0x18150aac3: sub rax, rdx
    rax = t110;

    // 0x18150aad0: add rcx, rax
    rcx = t111;

    // 0x18150aad3: mov rax, qword ptr [rbp - 0x30]
    rax = v4025;

    // 0x18150aad7: add rax, qword ptr [rbp - 0xd8]
    rax = t112;

    // 0x18150aade: add rax, qword ptr [rbp - 0x78]
    rax = t113;

    // 0x18150aae2: add rax, r12
    rax = t114;

    // 0x18150aae5: add rax, rdx
    rax = t115;

    // 0x18150aafd: add rax, rdx
    rax = t116;

    // 0x18150ab00: add rax, rcx
    rax = v5868;

    // 0x18150ab07: mov rax, qword ptr [rbp - 0x38]
    rax = v3143;

    // 0x18150ab0b: mov r10, qword ptr [rbp - 0x60]
    r10 = v4254;

    // 0x18150ab0f: sub rax, r10
    rax = t117;

    // 0x18150ab12: mov rcx, rbx
    rcx = v5439;

    // 0x18150ab15: or rcx, r9
    rcx = v5907;

    // 0x18150ab18: mov rdx, rcx
    rdx = v5909;

    // 0x18150ab1b: mov rbx, rcx
    rbx = v5909;

    // 0x18150ab22: mov r15, qword ptr [rbp - 0x80]
    r15 = v4475;

    // 0x18150ab2d: mov r8, qword ptr [rbp - 0x88]
    r8 = v3997;

    // 0x18150ab34: mov rcx, r8
    rcx = v5951;

    // 0x18150ab37: mov r14, qword ptr [rbp - 0x18]
    r14 = v4339;

    // 0x18150ab3b: or rcx, r14
    rcx = t118;

    // 0x18150ab42: or rdx, rcx
    rdx = t119;

    // 0x18150ab45: imul rdx, rax
    rdx = t120;

    // 0x18150ab49: add rdx, r10
    rdx = t121;

    // 0x18150ab53: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2916;

    // 0x18150ab68: mov r10, rdx
    r10 = v6005;

    // 0x18150ab6b: add rax, qword ptr [rbp - 0x98]
    rax = t122;

    // 0x18150ab72: mov r9, qword ptr [rbp - 0x40]
    r9 = v3156;

    // 0x18150ab76: sub r9, rax
    r9 = t123;

    // 0x18150ab83: add r9, rdx
    r9 = t124;

    // 0x18150ab91: or r12, r14
    r12 = v5955;

    // 0x18150ab94: imul r12, r9
    r12 = t125;

    // 0x18150ab98: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4284;

    // 0x18150ab9c: sub rcx, rax
    rcx = t126;

    // 0x18150ab9f: sub rcx, r12
    rcx = t127;

    // 0x18150aba2: add rcx, rdx
    rcx = t128;

    // 0x18150abaf: add rdx, rax
    rdx = t129;

    // 0x18150abb6: imul rcx, r15
    rcx = v6095;

    // 0x18150abba: mov rax, r9
    rax = v6042;

    // 0x18150abbd: sub rax, r12
    rax = t130;

    // 0x18150abc0: sub rax, rcx
    rax = t131;

    // 0x18150abc3: add r12, rdx
    r12 = t132;

    // 0x18150abc6: add r12, rcx
    r12 = t133;

    // 0x18150abc9: imul rax, rbx
    rax = v6138;

    // 0x18150abcd: mov rdi, rax
    rdi = v6162;

    // 0x18150abda: mov r9, qword ptr [rbp - 0x68]
    r9 = v3873;

    // 0x18150abde: mov rsi, r9
    rsi = v6170;

    // 0x18150abe1: xor rsi, rax
    rsi = t134;

    // 0x18150abe4: imul rsi, rax
    rsi = t135;

    // 0x18150abe8: mov rcx, rsi
    rcx = v6181;

    // 0x18150abeb: shr rcx, 0x3c
    rcx = t136;

    // 0x18150abef: mov rdx, rsi
    rdx = v6181;

    // 0x18150abf2: shr rdx, 0x20
    rdx = t137;

    // 0x18150abf6: shr rdx, cl
    rdx = t138;

    // 0x18150abf9: add r12, rdi
    r12 = t139;

    // 0x18150ac0d: xor r9, rdi
    r9 = t140;

    // 0x18150ac10: imul r9, rdi
    r9 = t141;

    // 0x18150ac14: mov rcx, r9
    rcx = v6238;

    // 0x18150ac17: shr rcx, 0x3c
    rcx = t142;

    // 0x18150ac1b: mov rbx, r9
    rbx = v6238;

    // 0x18150ac1e: shr rbx, 0x20
    rbx = t143;

    // 0x18150ac22: shr rbx, cl
    rbx = t144;

    // 0x18150ac25: xor rdx, rsi
    rdx = t145;

    // 0x18150ac28: imul rdx, rax
    rdx = t146;

    // 0x18150ac2c: xor rbx, r9
    rbx = t147;

    // 0x18150ac2f: imul rbx, rdi
    rbx = t148;

    // 0x18150ac33: xor rbx, rdx
    rbx = t149;

    // 0x18150ac54: mov rax, qword ptr [rbp - 0xf0]
    rax = v3221;

    // 0x18150ac5b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3182;

    // 0x18150ac5f: sub rax, rcx
    rax = t150;

    // 0x18150ac62: imul rax, r8
    rax = v6330;

    // 0x18150ac6d: add rcx, rax
    rcx = t151;

    // 0x18150ac7a: xor rdx, rbx
    rdx = t152;

    // 0x18150ac8e: add rax, rdx
    rax = t153;

    // 0x18150ac95: mov r8, qword ptr [rbp - 0x90]
    r8 = v3247;

    // 0x18150ac9c: xor rax, r8
    rax = t154;

    // 0x18150aca6: sub rax, rcx
    rax = t155;

    // 0x18150aca9: imul rax, r14
    rax = t156;

    // 0x18150acad: mov r12, rsi
    r12 = v6318;

    // 0x18150acb0: xor r12, r8
    r12 = t157;

    // 0x18150acba: sub r12, rcx
    r12 = t158;

    // 0x18150acbd: mov r9, rcx
    r9 = v6353;

    // 0x18150acc0: sub r12, rax
    r12 = t159;

    // 0x18150acc3: imul r12, r15
    r12 = v6464;

    // 0x18150acc7: add r12, rax
    r12 = t160;

    // 0x18150acd8: mov rsi, r11
    rsi = v5018;

    // 0x18150acdb: xor rsi, rax
    rsi = v6495;

    // 0x18150ace2: mov rcx, rsi
    rcx = v6506;

    // 0x18150ace9: mov rdx, rsi
    rdx = v6506;

    // 0x18150ad00: xor r11, rsi
    r11 = v6542;

    // 0x18150ad07: mov rcx, r11
    rcx = v6551;

    // 0x18150ad0e: mov rdi, r11
    rdi = v6551;

    // 0x18150ad50: mov rcx, r8
    rcx = v6402;

    // 0x18150ad53: and eax, ecx
    rax = t161;

    // 0x18150ad55: add eax, eax
    rax = t162;

    // 0x18150ad57: lea r13d, [rdi + r8]
    r13 = t163;

    // 0x18150ad5b: mov r11, r8
    r11 = v6402;

    // 0x18150ad5e: mov ecx, r13d
    rcx = t163;

    // 0x18150ad61: sub r13d, eax
    r13 = t164;

    // 0x18150ad64: mov rax, r8
    rax = v6402;

    // 0x18150ad67: shr rax, 0x14
    rax = t165;

    // 0x18150ad6b: mov rdx, rdi
    rdx = v6635;

    // 0x18150ad72: and eax, edx
    rax = t166;

    // 0x18150ad74: add r9, r12
    r9 = t167;

    // 0x18150ad86: and ecx, r9d
    rcx = t168;

    // 0x18150ad89: and r13d, r9d
    r13 = t169;

    // 0x18150ad8c: mov rdx, r8
    rdx = v6402;

    // 0x18150ad8f: shr rdx, 0x15
    rdx = t170;

    // 0x18150ad93: mov r8, rdi
    r8 = v6635;

    // 0x18150ada0: add r8d, edx
    r8 = t171;

    // 0x18150ada8: seta r14b
    r14 = t172;

    // 0x18150adb2: seta r15b
    r15 = t173;

    // 0x18150adb6: add r8d, r14d
    r8 = t174;

    // 0x18150adb9: mov ebx, r8d
    rbx = t174;

    // 0x18150adbc: sub r8d, eax
    r8 = t175;

    // 0x18150adbf: sub r8d, r15d
    r8 = t176;

    // 0x18150adc2: mov r9d, r8d
    r9 = t176;

    // 0x18150adc5: shl r8, 0x15
    r8 = t177;

    // 0x18150adc9: or r13, r8
    r13 = t178;

    // 0x18150adcc: mov r12, r11
    r12 = v6667;

    // 0x18150adcf: shr r12, 0x29
    r12 = t179;

    // 0x18150add3: mov rcx, rdi
    rcx = v6635;

    // 0x18150adda: and r12d, ecx
    r12 = t180;

    // 0x18150ade3: and ebx, r8d
    rbx = t181;

    // 0x18150ade6: and r9d, r8d
    r9 = t182;

    // 0x18150ade9: mov r10, r11
    r10 = v6667;

    // 0x18150adec: shr r10, 0x2a
    r10 = t183;

    // 0x18150adf4: mov rcx, rdi
    rcx = v6635;

    // 0x18150ae08: add ecx, r10d
    rcx = t184;

    // 0x18150ae10: seta r10b
    r10 = t185;

    // 0x18150ae1b: add edx, r14d
    rdx = t186;

    // 0x18150ae27: sete r8b
    r8 = t187;

    // 0x18150ae2b: mov esi, r8d
    rsi = t188;

    // 0x18150ae2e: and esi, r14d
    rsi = t189;

    // 0x18150ae31: or esi, r10d
    rsi = t190;

    // 0x18150ae3a: seta r14b
    r14 = t191;

    // 0x18150ae45: add eax, r15d
    rax = t192;

    // 0x18150ae48: neg eax
    rax = t193;

    // 0x18150ae52: sete r9b
    r9 = t194;

    // 0x18150ae56: mov ebx, r9d
    rbx = t195;

    // 0x18150ae59: and ebx, r15d
    rbx = t196;

    // 0x18150ae5c: or ebx, r14d
    rbx = t197;

    // 0x18150ae5f: add ecx, esi
    rcx = t198;

    // 0x18150ae61: mov r11d, ecx
    r11 = t198;

    // 0x18150ae64: sub ecx, r12d
    rcx = t199;

    // 0x18150ae67: sub ecx, ebx
    rcx = t200;

    // 0x18150ae69: mov r15d, ecx
    r15 = t200;

    // 0x18150ae6c: shl rcx, 0x2a
    rcx = t201;

    // 0x18150ae7a: and r13, rax
    r13 = t202;

    // 0x18150ae7d: or r13, rcx
    r13 = t203;

    // 0x18150ae80: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3247;

    // 0x18150ae87: mov rax, rdx
    rax = v7164;

    // 0x18150ae8a: shr rax, 0x3f
    rax = t204;

    // 0x18150ae8e: mov rcx, rdi
    rcx = v6635;

    // 0x18150ae95: xor eax, ecx
    rax = t205;

    // 0x18150ae97: mov rcx, rdx
    rcx = v7164;

    // 0x18150ae9a: shr rcx, 0x3e
    rcx = t206;

    // 0x18150aea2: and ecx, edi
    rcx = t207;

    // 0x18150aea4: xor ecx, eax
    rcx = t208;

    // 0x18150aeab: and r11d, eax
    r11 = t209;

    // 0x18150aeae: and r15d, eax
    r15 = t210;

    // 0x18150aeb8: seta al
    rax = t211;

    // 0x18150aebb: and r8b, byte ptr [rbp - 0x9c]
    r8 = t212;

    // 0x18150aec2: or r10b, r8b
    r10 = t213;

    // 0x18150aec5: add esi, dword ptr [rbp - 0x50]
    rsi = t214;

    // 0x18150aece: sete dl
    rdx = t215;

    // 0x18150aed1: and dl, r10b
    rdx = t216;

    // 0x18150aed4: or dl, al
    rdx = t217;

    // 0x18150aed6: xor dl, cl
    rdx = t218;

    // 0x18150aedb: seta al
    rax = t219;

    // 0x18150aede: and r9b, byte ptr [rbp - 0xa0]
    r9 = t220;

    // 0x18150aee5: or r14b, r9b
    r14 = t221;

    // 0x18150aee8: add ebx, r12d
    rbx = t222;

    // 0x18150aeeb: neg ebx
    rbx = t223;

    // 0x18150aef3: sete cl
    rcx = t224;

    // 0x18150aef6: and cl, r14b
    rcx = t225;

    // 0x18150aef9: or cl, al
    rcx = t226;

    // 0x18150aefb: xor cl, dl
    rcx = t227;

    // 0x18150aefd: movzx eax, cl
    rax = t228;

    // 0x18150af00: shl rax, 0x3f
    rax = t229;

    // 0x18150af04: btr r13, 0x3f
    r13 = t230;

    // 0x18150af09: or r13, rax
    r13 = t231;

    // 0x18150af10: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6476;

    // 0x18150af14: add rdx, qword ptr [rbp - 0x100]
    rdx = t232;

    // 0x18150af1b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6706;

    // 0x18150af1f: sub r13, rcx
    r13 = t233;

    // 0x18150af22: imul r13, qword ptr [rbp - 0xb0]
    r13 = v7421;

    // 0x18150af2a: add rcx, r13
    rcx = t234;

    // 0x18150af2d: add rdx, r13
    rdx = t235;

    // 0x18150af30: neg rdx
    rdx = t236;

    // 0x18150af3b: add rdx, rcx
    rdx = v7433;

    // 0x18150af42: mov rax, qword ptr [rbp - 0xd0]
    rax = v3195;

    // 0x18150af49: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3143;

    // 0x18150af4d: sub rcx, rax
    rcx = t237;

    // 0x18150af50: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3997;

    // 0x18150af57: imul rdi, rcx
    rdi = v7484;

    // 0x18150af5b: lea rsi, [rdi + rax]
    rsi = t238;

    // 0x18150af63: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3169;

    // 0x18150af6a: mov rdx, r12
    rdx = v7511;

    // 0x18150af6d: sub rdx, rsi
    rdx = t239;

    // 0x18150af7a: add rax, rdx
    rax = t240;

    // 0x18150af87: xor rdx, qword ptr [rbp - 0x40]
    rdx = t241;

    // 0x18150af8b: add rax, rdx
    rax = t242;

    // 0x18150afac: imul rax, qword ptr [rbp - 0x18]
    rax = t243;

    // 0x18150afb1: add rdi, rax
    rdi = t244;

    // 0x18150afb4: sub rcx, rdi
    rcx = t245;

    // 0x18150afb7: imul rcx, qword ptr [rbp - 0x80]
    rcx = v7581;

    // 0x18150afd1: mov r10, r12
    r10 = v7511;

    // 0x18150afde: mov r11, rsi
    r11 = v7561;

    // 0x18150b000: mov r14, r12
    r14 = v7511;

    // 0x18150b00d: mov r13, rsi
    r13 = v7561;

    // 0x18150b04f: or rdx, r14
    rdx = v7793;

    // 0x18150b052: mov r14, r12
    r14 = v7511;

    // 0x18150b063: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x18150b06a: mov r10, qword ptr [rbp - 0x30]
    r10 = v5876;

    // 0x18150b072: mov r10, qword ptr [rbp - 0x110]
    r10 = v5986;

    // 0x18150b07e: mov r10, qword ptr [rbp - 0x108]
    r10 = v6210;

    // 0x18150b08a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7461;

    // 0x18150b0b0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7589;

    // 0x18150b0b4: add rdi, rcx
    rdi = t246;

    // 0x18150b0b7: neg rdi
    rdi = t247;

    // 0x18150b0ba: mov rsi, rdi
    rsi = v7970;

    // 0x18150b0bd: sub rsi, qword ptr [rbp - 0xd0]
    rsi = t248;

    // 0x18150b0c4: btr rdx, 0x3f
    rdx = v7822;

    // 0x18150b0c9: add rsi, rdx
    rsi = t249;

    // 0x18150b0d3: add rsi, rdx
    rsi = v7991;

    // 0x18150b0d6: add rax, qword ptr [rbp - 0x28]
    rax = t250;

    // 0x18150b0da: add rax, rcx
    rax = t251;

    // 0x18150b0dd: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5439;

    // 0x18150b0e4: imul rsi, r13
    rsi = v8008;

    // 0x18150b0e8: sub rdi, rsi
    rdi = t252;

    // 0x18150b0eb: add rax, rsi
    rax = t253;

    // 0x18150b0ee: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5745;

    // 0x18150b0f9: add rax, rdi
    rax = v8046;

    // 0x18150b104: mov rax, qword ptr [rbp - 0x138]
    rax = v5763;

    // 0x18150b112: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4288;

    // 0x18150b119: sub rax, rcx
    rax = v8081;

    // 0x18150b11c: mov rsi, rax
    rsi = v8091;

    // 0x18150b130: add rax, rcx
    rax = v8089;

    // 0x18150b133: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3208;

    // 0x18150b13a: sub rcx, rdx
    rcx = t254;

    // 0x18150b13d: mov r10, qword ptr [rbp - 0x70]
    r10 = v5933;

    // 0x18150b141: imul rcx, r10
    rcx = v8125;

    // 0x18150b145: add rcx, rdx
    rcx = t255;

    // 0x18150b150: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3221;

    // 0x18150b157: mov r9, qword ptr [rbp - 0x20]
    r9 = v4284;

    // 0x18150b15b: sub rdx, r9
    rdx = v8158;

    // 0x18150b15e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5957;

    // 0x18150b162: imul rcx, rdx
    rcx = t256;

    // 0x18150b166: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6436;

    // 0x18150b16d: sub rsi, r9
    rsi = v8176;

    // 0x18150b170: sub rsi, rcx
    rsi = t257;

    // 0x18150b173: sub rdx, rcx
    rdx = t258;

    // 0x18150b176: add rcx, r9
    rcx = v8172;

    // 0x18150b179: mov r11, qword ptr [rbp - 0x80]
    r11 = v4475;

    // 0x18150b17d: imul rsi, r11
    rsi = v8186;

    // 0x18150b181: add rcx, rsi
    rcx = t259;

    // 0x18150b184: sub rdx, rsi
    rdx = t260;

    // 0x18150b187: mov r14, qword ptr [rbp - 0x58]
    r14 = v5909;

    // 0x18150b18b: imul rdx, r14
    rdx = v8224;

    // 0x18150b18f: add rdx, rcx
    rdx = t261;

    // 0x18150b19a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4237;

    // 0x18150b1a1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6105;

    // 0x18150b1a5: sub rbx, rcx
    rbx = t262;

    // 0x18150b1a8: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3997;

    // 0x18150b1af: imul rbx, rdi
    rbx = v8261;

    // 0x18150b1b3: add rbx, rcx
    rbx = t263;

    // 0x18150b1c0: xor rcx, qword ptr [rbp - 0x40]
    rcx = t264;

    // 0x18150b1c4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3234;

    // 0x18150b1cb: sub rsi, rbx
    rsi = t265;

    // 0x18150b1d8: add rdx, rsi
    rdx = t266;

    // 0x18150b1db: add rdx, rcx
    rdx = t267;

    // 0x18150b1de: mov r8, qword ptr [rbp - 0x18]
    r8 = v4339;

    // 0x18150b1e2: imul rdx, r8
    rdx = t268;

    // 0x18150b1e6: mov rcx, r9
    rcx = v8160;

    // 0x18150b1e9: sub rcx, rbx
    rcx = t269;

    // 0x18150b1ec: add rbx, rdx
    rbx = t270;

    // 0x18150b1ef: sub rcx, rdx
    rcx = t271;

    // 0x18150b1f2: imul rcx, r10
    rcx = v8344;

    // 0x18150b1f6: add rcx, rbx
    rcx = t272;

    // 0x18150b201: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3247;

    // 0x18150b208: mov r9, qword ptr [rbp - 0x158]
    r9 = v4269;

    // 0x18150b20f: sub rdx, r9
    rdx = t273;

    // 0x18150b212: mov rcx, rdx
    rcx = v8379;

    // 0x18150b215: imul rcx, rdi
    rcx = v8387;

    // 0x18150b219: mov rsi, rdi
    rsi = v8269;

    // 0x18150b21c: add r9, rcx
    r9 = t274;

    // 0x18150b21f: sub rdx, rcx
    rdx = t275;

    // 0x18150b222: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6404;

    // 0x18150b229: sub rcx, r9
    rcx = t276;

    // 0x18150b22c: imul rcx, r8
    rcx = t277;

    // 0x18150b230: mov rdi, r8
    rdi = v8320;

    // 0x18150b233: add r9, rcx
    r9 = t278;

    // 0x18150b236: sub rdx, rcx
    rdx = t279;

    // 0x18150b239: imul rdx, r11
    rdx = v8435;

    // 0x18150b23d: mov rbx, r11
    rbx = v8210;

    // 0x18150b240: add rdx, r9
    rdx = t280;

    // 0x18150b243: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7391;

    // 0x18150b247: sub rcx, rdx
    rcx = t281;

    // 0x18150b24a: imul rcx, r14
    rcx = v8459;

    // 0x18150b24e: add rcx, rdx
    rcx = t282;

    // 0x18150b259: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3260;

    // 0x18150b260: mov r11, qword ptr [rbp - 0x130]
    r11 = v6363;

    // 0x18150b267: sub rcx, r11
    rcx = t283;

    // 0x18150b274: add r8, rcx
    r8 = t284;

    // 0x18150b288: mov rcx, rsi
    rcx = v8393;

    // 0x18150b28b: imul r10, rsi
    r10 = v8514;

    // 0x18150b29d: imul rsi, rdi
    rsi = t285;

    // 0x18150b2ab: imul rcx, rdi
    rcx = v8536;

    // 0x18150b2af: sub r10, rsi
    r10 = t286;

    // 0x18150b2b2: add rdi, r10
    rdi = t287;

    // 0x18150b2b5: imul rdi, rbx
    rdi = v8550;

    // 0x18150b2bc: or bl, byte ptr [rbp - 2]
    rbx = t288;

    // 0x18150b2bf: mov r9b, byte ptr [rbp - 3]
    r9 = t289;

    // 0x18150b2c3: or r9b, byte ptr [rbp - 4]
    r9 = t290;

    // 0x18150b2c7: or r9b, bl
    r9 = t291;

    // 0x18150b2ca: movzx r9d, r9b
    r9 = t292;

    // 0x18150b2ce: imul r9, r8
    r9 = t293;

    // 0x18150b2d2: mov r8, r11
    r8 = v8492;

    // 0x18150b2d5: add r8, r9
    r8 = t294;

    // 0x18150b2d8: mov r11, qword ptr [rbp - 0x120]
    r11 = v6615;

    // 0x18150b2df: sub r11, r8
    r11 = t295;

    // 0x18150b2ec: add r8, r11
    r8 = t296;

    // 0x18150b2ef: imul r8, r14
    r8 = v8622;

    // 0x18150b2f3: add r9, qword ptr [rbp - 0x68]
    r9 = t297;

    // 0x18150b2f7: add r9, r8
    r9 = t298;

    // 0x18150b337: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3169;

    // 0x18150b341: add rax, qword ptr [rbp - 0xd8]
    rax = t299;

    // 0x18150b350: sub r10, rdi
    r10 = t300;

    // 0x18150b353: add rdx, r10
    rdx = t301;

    // 0x18150b356: imul rdx, r13
    rdx = v8741;

    // 0x18150b35a: sub r10, rdx
    r10 = t302;

    // 0x18150b367: add rax, r10
    rax = t303;

    // 0x18150b36a: add rax, 0x6bed6
    rax = t304;

    // 0x18150b377: add rcx, rsi
    rcx = t305;

    // 0x18150b37a: add rcx, rdi
    rcx = t306;

    // 0x18150b37d: add rcx, rdx
    rcx = t307;

    // 0x18150b380: add rcx, rax
    rcx = v8807;

    // 0x18150b383: add rcx, qword ptr [rbp - 0x30]
    rcx = t308;

    // 0x18150b391: add rax, rcx
    rax = t309;

    // 0x18150b39b: pop rbp
    rbp = v2057;

    // 0x1803dd369: mov rsp, r12
    rsp = v7860;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7875;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7888;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7901;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8060;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8139;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8238;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8356;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8471;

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
    rax = v8642;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v8881;

    // 0x180198970: mov r8, rcx
    r8 = v8881;

    // 0x180198973: imul r8, rax
    r8 = t310;

    // 0x180198977: mov r14, r8
    r14 = v9019;

    // 0x18019897a: shr r14, 0x20
    r14 = t311;

    // 0x18019897e: mov rcx, r8
    rcx = v9019;

    // 0x180198981: shr rcx, 0x3c
    rcx = t312;

    // 0x180198985: shr r14, cl
    r14 = t313;

    // 0x180198988: mov rsi, rdx
    rsi = v8883;

    // 0x18019898b: xor r14, r8
    r14 = t314;

    // 0x18019898e: imul r14, rax
    r14 = t315;

    // 0x180198992: xor r14, rdi
    r14 = t316;

    // 0x18019899f: imul rax, r14
    rax = t317;

    // 0x1801989aa: neg rax
    rax = t318;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t319;

    // 0x1801989c6: neg rax
    rax = t320;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t321;

    // 0x1801989e2: neg rax
    rax = t322;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t323;

    // 0x180198a01: xor r8, rdi
    r8 = t324;

    // 0x180198a04: xor r8, rax
    r8 = t325;

    // 0x180198a11: imul rax, r14
    rax = t326;

    // 0x180198a1c: sub r9, rax
    r9 = t327;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee7f = t335;
    *(uint8_t*)0x7fff001fee7e = t336;
    *(uint8_t*)0x7fff001fee7d = t337;
    *(uint8_t*)0x7fff001fee7c = t338;
    *(uint8_t*)0x7fff001fee7b = t339;
    *(uint8_t*)0x7fff001fee7a = t340;
    *(uint8_t*)0x7fff001fee79 = t341;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001feebf = t349;
    *(uint8_t*)0x7fff001feebe = t350;
    *(uint8_t*)0x7fff001feebd = t351;
    *(uint8_t*)0x7fff001feebc = t352;
    *(uint8_t*)0x7fff001feebb = t353;
    *(uint8_t*)0x7fff001feeba = t354;
    *(uint8_t*)0x7fff001feeb9 = t355;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t356;
    *(uint8_t*)0x7fff001feec6 = t357;
    *(uint8_t*)0x7fff001feec5 = t358;
    *(uint8_t*)0x7fff001feec4 = t359;
    *(uint8_t*)0x7fff001feec3 = t360;
    *(uint8_t*)0x7fff001feec2 = t361;
    *(uint8_t*)0x7fff001feec1 = t362;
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
    *(uint8_t*)0x7fff001feee7 = t363;
    *(uint8_t*)0x7fff001feee6 = t364;
    *(uint8_t*)0x7fff001feee5 = t365;
    *(uint8_t*)0x7fff001feee4 = t366;
    *(uint8_t*)0x7fff001feee3 = t367;
    *(uint8_t*)0x7fff001feee2 = t368;
    *(uint8_t*)0x7fff001feee1 = t369;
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
    *(uint8_t*)0x7fff001feeff = t370;
    *(uint8_t*)0x7fff001feefe = t371;
    *(uint8_t*)0x7fff001feefd = t372;
    *(uint8_t*)0x7fff001feefc = t373;
    *(uint8_t*)0x7fff001feefb = t374;
    *(uint8_t*)0x7fff001feefa = t375;
    *(uint8_t*)0x7fff001feef9 = t376;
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
    *(uint8_t*)0x7fff001fef0f = t377;
    *(uint8_t*)0x7fff001fef0e = t378;
    *(uint8_t*)0x7fff001fef0d = t379;
    *(uint8_t*)0x7fff001fef0c = t380;
    *(uint8_t*)0x7fff001fef0b = t381;
    *(uint8_t*)0x7fff001fef0a = t382;
    *(uint8_t*)0x7fff001fef09 = t383;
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
    *(uint8_t*)0x7fff001fef37 = t384;
    *(uint8_t*)0x7fff001fef36 = t385;
    *(uint8_t*)0x7fff001fef35 = t386;
    *(uint8_t*)0x7fff001fef34 = t387;
    *(uint8_t*)0x7fff001fef33 = t388;
    *(uint8_t*)0x7fff001fef32 = t389;
    *(uint8_t*)0x7fff001fef31 = t390;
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
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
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
    *(uint8_t*)0x7fff001fef7f = t398;
    *(uint8_t*)0x7fff001fef7e = t399;
    *(uint8_t*)0x7fff001fef7d = t400;
    *(uint8_t*)0x7fff001fef7c = t401;
    *(uint8_t*)0x7fff001fef7b = t402;
    *(uint8_t*)0x7fff001fef7a = t403;
    *(uint8_t*)0x7fff001fef79 = t404;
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
    *(uint8_t*)0x7fff001fefbf = t405;
    *(uint8_t*)0x7fff001fefbe = t406;
    *(uint8_t*)0x7fff001fefbd = t407;
    *(uint8_t*)0x7fff001fefbc = t408;
    *(uint8_t*)0x7fff001fefbb = t409;
    *(uint8_t*)0x7fff001fefba = t410;
    *(uint8_t*)0x7fff001fefb9 = t411;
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

    // 0x1803e7468: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fa9d54: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fa9d65: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18150a110: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18150a142: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2e3afc9b7f8792eb;

    // 0x18150a145: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18150a156: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2e3afc9b7f8792ec;

    // 0x18150a1cb: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2950;

    // 0x18150a1f9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3010;

    // 0x18150a257: cmp rax, r9
    *(bytes<0>*)<sym> = 0x88a43915f688334;

    // 0x18150a261: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xb2;
    *(uint8_t*)0x7fff001fed56 = 0x23;
    *(uint8_t*)0x7fff001fed55 = 0xa5;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x63;
    *(uint8_t*)0x7fff001fed52 = 0xde;
    *(uint8_t*)0x7fff001fed51 = 0x5c;
    *(uint64_t*)0x7fff001fed50 = v3130;

    // 0x18150a26d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t412;
    *(uint8_t*)0x7fff001fedfe = t413;
    *(uint8_t*)0x7fff001fedfd = t414;
    *(uint8_t*)0x7fff001fedfc = t415;
    *(uint8_t*)0x7fff001fedfb = t416;
    *(uint8_t*)0x7fff001fedfa = t417;
    *(uint8_t*)0x7fff001fedf9 = t418;
    *(uint64_t*)0x7fff001fedf8 = v3143;

    // 0x18150a276: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t419;
    *(uint8_t*)0x7fff001fedf6 = t420;
    *(uint8_t*)0x7fff001fedf5 = t421;
    *(uint8_t*)0x7fff001fedf4 = t422;
    *(uint8_t*)0x7fff001fedf3 = t423;
    *(uint8_t*)0x7fff001fedf2 = t424;
    *(uint8_t*)0x7fff001fedf1 = t425;
    *(uint64_t*)0x7fff001fedf0 = v3156;

    // 0x18150a27f: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v3169;

    // 0x18150a28b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t426;
    *(uint8_t*)0x7fff001fee0e = t427;
    *(uint8_t*)0x7fff001fee0d = t428;
    *(uint8_t*)0x7fff001fee0c = t429;
    *(uint8_t*)0x7fff001fee0b = t430;
    *(uint8_t*)0x7fff001fee0a = t431;
    *(uint8_t*)0x7fff001fee09 = t432;
    *(uint64_t*)0x7fff001fee08 = v3182;

    // 0x18150a297: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t433;
    *(uint8_t*)0x7fff001fed66 = t434;
    *(uint8_t*)0x7fff001fed65 = t435;
    *(uint8_t*)0x7fff001fed64 = t436;
    *(uint8_t*)0x7fff001fed63 = t437;
    *(uint8_t*)0x7fff001fed62 = t438;
    *(uint8_t*)0x7fff001fed61 = t439;
    *(uint64_t*)0x7fff001fed60 = v3195;

    // 0x18150a2a6: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t440;
    *(uint8_t*)0x7fff001fed4e = t441;
    *(uint8_t*)0x7fff001fed4d = t442;
    *(uint8_t*)0x7fff001fed4c = t443;
    *(uint8_t*)0x7fff001fed4b = t444;
    *(uint8_t*)0x7fff001fed4a = t445;
    *(uint8_t*)0x7fff001fed49 = t446;
    *(uint64_t*)0x7fff001fed48 = v3208;

    // 0x18150a2b5: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t447;
    *(uint8_t*)0x7fff001fed46 = t448;
    *(uint8_t*)0x7fff001fed45 = t449;
    *(uint8_t*)0x7fff001fed44 = t450;
    *(uint8_t*)0x7fff001fed43 = t451;
    *(uint8_t*)0x7fff001fed42 = t452;
    *(uint8_t*)0x7fff001fed41 = t453;
    *(uint64_t*)0x7fff001fed40 = v3221;

    // 0x18150a2c4: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t454;
    *(uint8_t*)0x7fff001fed9e = t455;
    *(uint8_t*)0x7fff001fed9d = t456;
    *(uint8_t*)0x7fff001fed9c = t457;
    *(uint8_t*)0x7fff001fed9b = t458;
    *(uint8_t*)0x7fff001fed9a = t459;
    *(uint8_t*)0x7fff001fed99 = t460;
    *(uint64_t*)0x7fff001fed98 = v3234;

    // 0x18150a2d3: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t461;
    *(uint8_t*)0x7fff001feda6 = t462;
    *(uint8_t*)0x7fff001feda5 = t463;
    *(uint8_t*)0x7fff001feda4 = t464;
    *(uint8_t*)0x7fff001feda3 = t465;
    *(uint8_t*)0x7fff001feda2 = t466;
    *(uint8_t*)0x7fff001feda1 = t467;
    *(uint64_t*)0x7fff001feda0 = v3247;

    // 0x18150a2e2: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3260;

    // 0x18150a2f3: mov qword ptr [r9 + r10], r14
    *(uint8_t*)0x7fff001fecd7 = 0xa6;
    *(uint8_t*)0x7fff001fecd6 = 0xcd;
    *(uint8_t*)0x7fff001fecd5 = 0xb7;
    *(uint8_t*)0x7fff001fecd4 = 0x8;
    *(uint8_t*)0x7fff001fecd3 = 0x61;
    *(uint8_t*)0x7fff001fecd2 = 0x31;
    *(uint8_t*)0x7fff001fecd1 = 0xa7;
    *(uint64_t*)0x7fff001fecd0 = v2899;

    // 0x18150a326: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3128;

    // 0x18150a33b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xee;
    *(uint8_t*)0x7fff001fedee = 0x81;
    *(uint8_t*)0x7fff001feded = 0xdd;
    *(uint8_t*)0x7fff001fedec = 0x80;
    *(uint8_t*)0x7fff001fedeb = 0x4;
    *(uint8_t*)0x7fff001fedea = 0xba;
    *(uint8_t*)0x7fff001fede9 = 0x79;
    *(uint64_t*)0x7fff001fede8 = v2916;

    // 0x18150a400: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x18150a4b4: cmp r10, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x18150a50d: and r8d, r12d
    *(bytes<0>*)<sym> = t469;

    // 0x18150a54c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3997;

    // 0x18150a564: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t470;
    *(uint8_t*)0x7fff001fee06 = t471;
    *(uint8_t*)0x7fff001fee05 = t472;
    *(uint8_t*)0x7fff001fee04 = t473;
    *(uint8_t*)0x7fff001fee03 = t474;
    *(uint8_t*)0x7fff001fee02 = t475;
    *(uint8_t*)0x7fff001fee01 = t476;
    *(uint64_t*)0x7fff001fee00 = v4025;

    // 0x18150a578: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t477;
    *(uint8_t*)0x7fff001fee2c = t477;

    // 0x18150a5b8: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t478;
    *(uint8_t*)0x7fff001fee2d = t478;

    // 0x18150a5d0: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t479;
    *(uint8_t*)0x7fff001fedce = t480;
    *(uint8_t*)0x7fff001fedcd = t481;
    *(uint8_t*)0x7fff001fedcc = t482;
    *(uint8_t*)0x7fff001fedcb = t483;
    *(uint8_t*)0x7fff001fedca = t484;
    *(uint8_t*)0x7fff001fedc9 = t485;
    *(uint64_t*)0x7fff001fedc8 = v3873;

    // 0x18150a606: cmp r12, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x18150a61b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xa6;
    *(uint8_t*)0x7fff001fece6 = 0xcd;
    *(uint8_t*)0x7fff001fece5 = 0xb7;
    *(uint8_t*)0x7fff001fece4 = 0x8;
    *(uint8_t*)0x7fff001fece3 = 0x61;
    *(uint8_t*)0x7fff001fece2 = 0x31;
    *(uint8_t*)0x7fff001fece1 = 0xa7;
    *(uint64_t*)0x7fff001fece0 = v4237;

    // 0x18150a634: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4254;

    // 0x18150a646: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xa6;
    *(uint8_t*)0x7fff001fecde = 0xcd;
    *(uint8_t*)0x7fff001fecdd = 0xb7;
    *(uint8_t*)0x7fff001fecdc = 0x8;
    *(uint8_t*)0x7fff001fecdb = 0x61;
    *(uint8_t*)0x7fff001fecda = 0x31;
    *(uint8_t*)0x7fff001fecd9 = 0xa7;
    *(uint64_t*)0x7fff001fecd8 = v4269;

    // 0x18150a66d: movzx eax, r11b
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x18150a671: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t489;
    *(uint8_t*)0x7fff001fee2e = t489;

    // 0x18150a697: and r9d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x18150a69a: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t491;
    *(uint8_t*)0x7fff001fee1e = t492;
    *(uint8_t*)0x7fff001fee1d = t493;
    *(uint8_t*)0x7fff001fee1c = t494;
    *(uint8_t*)0x7fff001fee1b = t495;
    *(uint8_t*)0x7fff001fee1a = t496;
    *(uint8_t*)0x7fff001fee19 = t497;
    *(uint64_t*)0x7fff001fee18 = v4339;

    // 0x18150a6b2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t498;
    *(uint8_t*)0x7fff001fed5e = t499;
    *(uint8_t*)0x7fff001fed5d = t500;
    *(uint8_t*)0x7fff001fed5c = t501;
    *(uint8_t*)0x7fff001fed5b = t502;
    *(uint8_t*)0x7fff001fed5a = t503;
    *(uint8_t*)0x7fff001fed59 = t504;
    *(uint64_t*)0x7fff001fed58 = v4377;

    // 0x18150a6d1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t505;
    *(uint8_t*)0x7fff001fedbe = t506;
    *(uint8_t*)0x7fff001fedbd = t507;
    *(uint8_t*)0x7fff001fedbc = t508;
    *(uint8_t*)0x7fff001fedbb = t509;
    *(uint8_t*)0x7fff001fedba = t510;
    *(uint8_t*)0x7fff001fedb9 = t511;
    *(uint64_t*)0x7fff001fedb8 = v4422;

    // 0x18150a6df: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t512;
    *(uint8_t*)0x7fff001fedc6 = t513;
    *(uint8_t*)0x7fff001fedc5 = t514;
    *(uint8_t*)0x7fff001fedc4 = t515;
    *(uint8_t*)0x7fff001fedc3 = t516;
    *(uint8_t*)0x7fff001fedc2 = t517;
    *(uint8_t*)0x7fff001fedc1 = t518;
    *(uint64_t*)0x7fff001fedc0 = v4446;

    // 0x18150a6f3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4475;

    // 0x18150a6fb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t519;
    *(uint8_t*)0x7fff001fedde = t520;
    *(uint8_t*)0x7fff001feddd = t521;
    *(uint8_t*)0x7fff001feddc = t522;
    *(uint8_t*)0x7fff001feddb = t523;
    *(uint8_t*)0x7fff001fedda = t524;
    *(uint8_t*)0x7fff001fedd9 = t525;
    *(uint64_t*)0x7fff001fedd8 = v4488;

    // 0x18150a721: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4284;

    // 0x18150a733: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150a73d: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150a763: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4288;

    // 0x18150a771: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150a78b: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150a798: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150a7eb: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150a7fb: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150a811: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150a968: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150aa29: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5439;

    // 0x18150aa74: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc96b714b59246dfe;

    // 0x18150aab3: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0xb9;
    *(uint8_t*)0x7fff001fecfe = 0x2e;
    *(uint8_t*)0x7fff001fecfd = 0xb2;
    *(uint8_t*)0x7fff001fecfc = 0xeb;
    *(uint8_t*)0x7fff001fecfb = 0x5d;
    *(uint8_t*)0x7fff001fecfa = 0x7;
    *(uint8_t*)0x7fff001fecf9 = 0xf1;
    *(uint64_t*)0x7fff001fecf8 = v5763;

    // 0x18150aae8: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5745;

    // 0x18150ab03: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t526;
    *(uint8_t*)0x7fff001fee06 = t527;
    *(uint8_t*)0x7fff001fee05 = t528;
    *(uint8_t*)0x7fff001fee04 = t529;
    *(uint8_t*)0x7fff001fee03 = t530;
    *(uint8_t*)0x7fff001fee02 = t531;
    *(uint8_t*)0x7fff001fee01 = t532;
    *(uint64_t*)0x7fff001fee00 = v5876;

    // 0x18150ab1e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5909;

    // 0x18150ab29: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5933;

    // 0x18150ab3e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t533;
    *(uint8_t*)0x7fff001fedbe = t534;
    *(uint8_t*)0x7fff001fedbd = t535;
    *(uint8_t*)0x7fff001fedbc = t536;
    *(uint8_t*)0x7fff001fedbb = t537;
    *(uint8_t*)0x7fff001fedba = t538;
    *(uint8_t*)0x7fff001fedb9 = t539;
    *(uint64_t*)0x7fff001fedb8 = v5957;

    // 0x18150ab4c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t540;
    *(uint8_t*)0x7fff001fed26 = t541;
    *(uint8_t*)0x7fff001fed25 = t542;
    *(uint8_t*)0x7fff001fed24 = t543;
    *(uint8_t*)0x7fff001fed23 = t544;
    *(uint8_t*)0x7fff001fed22 = t545;
    *(uint8_t*)0x7fff001fed21 = t546;
    *(uint64_t*)0x7fff001fed20 = v5986;

    // 0x18150abb2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t547;
    *(uint8_t*)0x7fff001fedd6 = t548;
    *(uint8_t*)0x7fff001fedd5 = t549;
    *(uint8_t*)0x7fff001fedd4 = t550;
    *(uint8_t*)0x7fff001fedd3 = t551;
    *(uint8_t*)0x7fff001fedd2 = t552;
    *(uint8_t*)0x7fff001fedd1 = t553;
    *(uint64_t*)0x7fff001fedd0 = v6105;

    // 0x18150abfc: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t554;
    *(uint8_t*)0x7fff001fed2e = t555;
    *(uint8_t*)0x7fff001fed2d = t556;
    *(uint8_t*)0x7fff001fed2c = t557;
    *(uint8_t*)0x7fff001fed2b = t558;
    *(uint8_t*)0x7fff001fed2a = t559;
    *(uint8_t*)0x7fff001fed29 = t560;
    *(uint64_t*)0x7fff001fed28 = v6210;

    // 0x18150ac36: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t561;
    *(uint8_t*)0x7fff001fedf6 = t562;
    *(uint8_t*)0x7fff001fedf5 = t563;
    *(uint8_t*)0x7fff001fedf4 = t564;
    *(uint8_t*)0x7fff001fedf3 = t565;
    *(uint8_t*)0x7fff001fedf2 = t566;
    *(uint8_t*)0x7fff001fedf1 = t567;
    *(uint64_t*)0x7fff001fedf0 = v6289;

    // 0x18150ac66: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t568;
    *(uint8_t*)0x7fff001fed36 = t569;
    *(uint8_t*)0x7fff001fed35 = t570;
    *(uint8_t*)0x7fff001fed34 = t571;
    *(uint8_t*)0x7fff001fed33 = t572;
    *(uint8_t*)0x7fff001fed32 = t573;
    *(uint8_t*)0x7fff001fed31 = t574;
    *(uint64_t*)0x7fff001fed30 = v6338;

    // 0x18150ac7d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t575;
    *(uint8_t*)0x7fff001fed06 = t576;
    *(uint8_t*)0x7fff001fed05 = t577;
    *(uint8_t*)0x7fff001fed04 = t578;
    *(uint8_t*)0x7fff001fed03 = t579;
    *(uint8_t*)0x7fff001fed02 = t580;
    *(uint8_t*)0x7fff001fed01 = t581;
    *(uint64_t*)0x7fff001fed00 = v6363;

    // 0x18150ac91: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t582;
    *(uint8_t*)0x7fff001fedce = t583;
    *(uint8_t*)0x7fff001fedcd = t584;
    *(uint8_t*)0x7fff001fedcc = t585;
    *(uint8_t*)0x7fff001fedcb = t586;
    *(uint8_t*)0x7fff001fedca = t587;
    *(uint8_t*)0x7fff001fedc9 = t588;
    *(uint64_t*)0x7fff001fedc8 = v6383;

    // 0x18150ac9f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t589;
    *(uint8_t*)0x7fff001fed0e = t590;
    *(uint8_t*)0x7fff001fed0d = t591;
    *(uint8_t*)0x7fff001fed0c = t592;
    *(uint8_t*)0x7fff001fed0b = t593;
    *(uint8_t*)0x7fff001fed0a = t594;
    *(uint8_t*)0x7fff001fed09 = t595;
    *(uint64_t*)0x7fff001fed08 = v6404;

    // 0x18150acb3: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t596;
    *(uint8_t*)0x7fff001fed1e = t597;
    *(uint8_t*)0x7fff001fed1d = t598;
    *(uint8_t*)0x7fff001fed1c = t599;
    *(uint8_t*)0x7fff001fed1b = t600;
    *(uint8_t*)0x7fff001fed1a = t601;
    *(uint8_t*)0x7fff001fed19 = t602;
    *(uint64_t*)0x7fff001fed18 = v6436;

    // 0x18150acca: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t603;
    *(uint8_t*)0x7fff001fee26 = t604;
    *(uint8_t*)0x7fff001fee25 = t605;
    *(uint8_t*)0x7fff001fee24 = t606;
    *(uint8_t*)0x7fff001fee23 = t607;
    *(uint8_t*)0x7fff001fee22 = t608;
    *(uint8_t*)0x7fff001fee21 = t609;
    *(uint64_t*)0x7fff001fee20 = v6476;

    // 0x18150ad26: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xe4;
    *(uint8_t*)0x7fff001fed3e = 0x90;
    *(uint8_t*)0x7fff001fed3d = 0x8b;
    *(uint8_t*)0x7fff001fed3c = 0xe4;
    *(uint8_t*)0x7fff001fed3b = 0x2d;
    *(uint8_t*)0x7fff001fed3a = 0x31;
    *(uint8_t*)0x7fff001fed39 = 0xaf;
    *(uint64_t*)0x7fff001fed38 = v6595;

    // 0x18150ad3a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xbb;
    *(uint8_t*)0x7fff001fed16 = 0x1c;
    *(uint8_t*)0x7fff001fed15 = 0x3a;
    *(uint8_t*)0x7fff001fed14 = 0x9;
    *(uint8_t*)0x7fff001fed13 = 0x4c;
    *(uint8_t*)0x7fff001fed12 = 0x6a;
    *(uint8_t*)0x7fff001fed11 = 0x9;
    *(uint64_t*)0x7fff001fed10 = v6615;

    // 0x18150ad53: and eax, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x18150ad55: add eax, eax
    *(bytes<0>*)<sym> = t611;

    // 0x18150ad57: lea r13d, [rdi + r8]
    *(bytes<0>*)<sym> = t612;

    // 0x18150ad61: sub r13d, eax
    *(bytes<0>*)<sym> = t613;

    // 0x18150ad72: and eax, edx
    *(bytes<0>*)<sym> = t614;

    // 0x18150ad77: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t615;
    *(uint8_t*)0x7fff001fee0e = t616;
    *(uint8_t*)0x7fff001fee0d = t617;
    *(uint8_t*)0x7fff001fee0c = t618;
    *(uint8_t*)0x7fff001fee0b = t619;
    *(uint8_t*)0x7fff001fee0a = t620;
    *(uint8_t*)0x7fff001fee09 = t621;
    *(uint64_t*)0x7fff001fee08 = v6706;

    // 0x18150ad86: and ecx, r9d
    *(bytes<0>*)<sym> = t622;

    // 0x18150ad89: and r13d, r9d
    *(bytes<0>*)<sym> = t623;

    // 0x18150ada0: add r8d, edx
    *(bytes<0>*)<sym> = t624;

    // 0x18150ada6: cmp ebx, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x18150adaf: cmp r13d, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x18150adb6: add r8d, r14d
    *(bytes<0>*)<sym> = t627;

    // 0x18150adbc: sub r8d, eax
    *(bytes<0>*)<sym> = t628;

    // 0x18150adbf: sub r8d, r15d
    *(bytes<0>*)<sym> = t629;

    // 0x18150adda: and r12d, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x18150ade3: and ebx, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x18150ade6: and r9d, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x18150adf0: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t633;
    *(uint8_t*)0x7fff001fede6 = t634;
    *(uint8_t*)0x7fff001fede5 = t635;
    *(uint8_t*)0x7fff001fede4 = t636;
    *(uint8_t*)0x7fff001fede3 = t637;
    *(uint8_t*)0x7fff001fede2 = t638;
    *(uint8_t*)0x7fff001fede1 = t639;
    *(uint64_t*)0x7fff001fede0 = v6913;

    // 0x18150ae01: mov dword ptr [rbp - 0xa4], r11d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x19;
    *(uint8_t*)0x7fff001fed8d = 0x2e;
    *(uint8_t*)0x7fff001fed8c = 0x88;
    *(uint32_t*)0x7fff001fed8c = 0x192e88;

    // 0x18150ae08: add ecx, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x18150ae0e: cmp esi, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x18150ae14: mov dword ptr [rbp - 0x9c], r14d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t642;
    *(uint32_t*)0x7fff001fed94 = t643;

    // 0x18150ae1b: add edx, r14d
    *(bytes<0>*)<sym> = t644;

    // 0x18150ae21: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t645;

    // 0x18150ae2b: mov esi, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x18150ae2e: and esi, r14d
    *(bytes<0>*)<sym> = t647;

    // 0x18150ae31: or esi, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x18150ae37: cmp r9d, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x18150ae3e: mov dword ptr [rbp - 0xa0], r15d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t650;
    *(uint32_t*)0x7fff001fed90 = t651;

    // 0x18150ae45: add eax, r15d
    *(bytes<0>*)<sym> = t652;

    // 0x18150ae48: neg eax
    *(bytes<0>*)<sym> = t653;

    // 0x18150ae4d: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t654;

    // 0x18150ae56: mov ebx, r9d
    *(bytes<0>*)<sym> = t655;

    // 0x18150ae59: and ebx, r15d
    *(bytes<0>*)<sym> = t656;

    // 0x18150ae5c: or ebx, r14d
    *(bytes<0>*)<sym> = t657;

    // 0x18150ae5f: add ecx, esi
    *(bytes<0>*)<sym> = t658;

    // 0x18150ae64: sub ecx, r12d
    *(bytes<0>*)<sym> = t659;

    // 0x18150ae67: sub ecx, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x18150ae95: xor eax, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x18150aea2: and ecx, edi
    *(bytes<0>*)<sym> = t662;

    // 0x18150aea4: xor ecx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x18150aeab: and r11d, eax
    *(bytes<0>*)<sym> = t664;

    // 0x18150aeae: and r15d, eax
    *(bytes<0>*)<sym> = t665;

    // 0x18150aeb1: cmp dword ptr [rbp - 0xa4], r11d
    *(bytes<0>*)<sym> = t666;

    // 0x18150aec5: add esi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t667;

    // 0x18150aec8: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t668;

    // 0x18150aed8: cmp r15d, r11d
    *(bytes<0>*)<sym> = t669;

    // 0x18150aee8: add ebx, r12d
    *(bytes<0>*)<sym> = t670;

    // 0x18150aeeb: neg ebx
    *(bytes<0>*)<sym> = t671;

    // 0x18150aeed: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t672;

    // 0x18150aefd: movzx eax, cl
    *(bytes<0>*)<sym> = t673;
    *(bytes<0>*)<sym> = t674;

    // 0x18150af0c: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t675;
    *(uint8_t*)0x7fff001fede6 = t676;
    *(uint8_t*)0x7fff001fede5 = t677;
    *(uint8_t*)0x7fff001fede4 = t678;
    *(uint8_t*)0x7fff001fede3 = t679;
    *(uint8_t*)0x7fff001fede2 = t680;
    *(uint8_t*)0x7fff001fede1 = t681;
    *(uint64_t*)0x7fff001fede0 = v7391;

    // 0x18150af3e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t682;
    *(uint8_t*)0x7fff001fee26 = t683;
    *(uint8_t*)0x7fff001fee25 = t684;
    *(uint8_t*)0x7fff001fee24 = t685;
    *(uint8_t*)0x7fff001fee23 = t686;
    *(uint8_t*)0x7fff001fee22 = t687;
    *(uint8_t*)0x7fff001fee21 = t688;
    *(uint64_t*)0x7fff001fee20 = v7461;

    // 0x18150af5f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t689;
    *(uint8_t*)0x7fff001fee0e = t690;
    *(uint8_t*)0x7fff001fee0d = t691;
    *(uint8_t*)0x7fff001fee0c = t692;
    *(uint8_t*)0x7fff001fee0b = t693;
    *(uint8_t*)0x7fff001fee0a = t694;
    *(uint8_t*)0x7fff001fee09 = t695;
    *(uint64_t*)0x7fff001fee08 = v7498;

    // 0x18150afbc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t696;
    *(uint8_t*)0x7fff001fedfe = t697;
    *(uint8_t*)0x7fff001fedfd = t698;
    *(uint8_t*)0x7fff001fedfc = t699;
    *(uint8_t*)0x7fff001fedfb = t700;
    *(uint8_t*)0x7fff001fedfa = t701;
    *(uint8_t*)0x7fff001fedf9 = t702;
    *(uint64_t*)0x7fff001fedf8 = v7589;

    // 0x18150afe7: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xca551;

    // 0x18150b017: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x18150b021: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x2;

    // 0x18150b060: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150b06e: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t703;
    *(uint8_t*)0x7fff001fee46 = t704;
    *(uint8_t*)0x7fff001fee45 = t705;
    *(uint8_t*)0x7fff001fee44 = t706;
    *(uint8_t*)0x7fff001fee43 = t707;
    *(uint8_t*)0x7fff001fee42 = t708;
    *(uint8_t*)0x7fff001fee41 = t709;
    *(uint64_t*)0x7fff001fee40 = v7862;

    // 0x18150b079: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t710;
    *(uint8_t*)0x7fff001fee4e = t711;
    *(uint8_t*)0x7fff001fee4d = t712;
    *(uint8_t*)0x7fff001fee4c = t713;
    *(uint8_t*)0x7fff001fee4b = t714;
    *(uint8_t*)0x7fff001fee4a = t715;
    *(uint8_t*)0x7fff001fee49 = t716;
    *(uint64_t*)0x7fff001fee48 = v7875;

    // 0x18150b085: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t717;
    *(uint8_t*)0x7fff001fee7e = t718;
    *(uint8_t*)0x7fff001fee7d = t719;
    *(uint8_t*)0x7fff001fee7c = t720;
    *(uint8_t*)0x7fff001fee7b = t721;
    *(uint8_t*)0x7fff001fee7a = t722;
    *(uint8_t*)0x7fff001fee79 = t723;
    *(uint64_t*)0x7fff001fee78 = v7888;

    // 0x18150b08e: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t724;
    *(uint8_t*)0x7fff001feebe = t725;
    *(uint8_t*)0x7fff001feebd = t726;
    *(uint8_t*)0x7fff001feebc = t727;
    *(uint8_t*)0x7fff001feebb = t728;
    *(uint8_t*)0x7fff001feeba = t729;
    *(uint8_t*)0x7fff001feeb9 = t730;
    *(uint64_t*)0x7fff001feeb8 = v7901;

    // 0x18150b09d: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150b0fc: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t731;
    *(uint8_t*)0x7fff001feec6 = t732;
    *(uint8_t*)0x7fff001feec5 = t733;
    *(uint8_t*)0x7fff001feec4 = t734;
    *(uint8_t*)0x7fff001feec3 = t735;
    *(uint8_t*)0x7fff001feec2 = t736;
    *(uint8_t*)0x7fff001feec1 = t737;
    *(uint64_t*)0x7fff001feec0 = v8060;

    // 0x18150b148: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t738;
    *(uint8_t*)0x7fff001feee6 = t739;
    *(uint8_t*)0x7fff001feee5 = t740;
    *(uint8_t*)0x7fff001feee4 = t741;
    *(uint8_t*)0x7fff001feee3 = t742;
    *(uint8_t*)0x7fff001feee2 = t743;
    *(uint8_t*)0x7fff001feee1 = t744;
    *(uint64_t*)0x7fff001feee0 = v8139;

    // 0x18150b192: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t745;
    *(uint8_t*)0x7fff001feefe = t746;
    *(uint8_t*)0x7fff001feefd = t747;
    *(uint8_t*)0x7fff001feefc = t748;
    *(uint8_t*)0x7fff001feefb = t749;
    *(uint8_t*)0x7fff001feefa = t750;
    *(uint8_t*)0x7fff001feef9 = t751;
    *(uint64_t*)0x7fff001feef8 = v8238;

    // 0x18150b1f9: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t752;
    *(uint8_t*)0x7fff001fef36 = t753;
    *(uint8_t*)0x7fff001fef35 = t754;
    *(uint8_t*)0x7fff001fef34 = t755;
    *(uint8_t*)0x7fff001fef33 = t756;
    *(uint8_t*)0x7fff001fef32 = t757;
    *(uint8_t*)0x7fff001fef31 = t758;
    *(uint64_t*)0x7fff001fef30 = v8356;

    // 0x18150b251: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t759;
    *(uint8_t*)0x7fff001fef66 = t760;
    *(uint8_t*)0x7fff001fef65 = t761;
    *(uint8_t*)0x7fff001fef64 = t762;
    *(uint8_t*)0x7fff001fef63 = t763;
    *(uint8_t*)0x7fff001fef62 = t764;
    *(uint8_t*)0x7fff001fef61 = t765;
    *(uint64_t*)0x7fff001fef60 = v8471;

    // 0x18150b2ca: movzx r9d, r9b
    *(bytes<0>*)<sym> = t766;
    *(bytes<0>*)<sym> = t767;

    // 0x18150b2fa: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v8642;

    // 0x18150b302: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8115;

    // 0x18150b325: mov qword ptr [r12 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v8683;

    // 0x18150b348: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t775;
    *(uint8_t*)0x7fff001fefee = t776;
    *(uint8_t*)0x7fff001fefed = t777;
    *(uint8_t*)0x7fff001fefec = t778;
    *(uint8_t*)0x7fff001fefeb = t779;
    *(uint8_t*)0x7fff001fefea = t780;
    *(uint8_t*)0x7fff001fefe9 = t781;
    *(uint64_t*)0x7fff001fefe8 = v8714;

    // 0x1803dd36c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x1803dd371;

    // 0x1803dd379: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd3;
    *(uint64_t*)0x7fff001feff8 = 0x1803dd37e;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t782;
    *(uint8_t*)0x7fff001feff6 = t783;
    *(uint8_t*)0x7fff001feff5 = t784;
    *(uint8_t*)0x7fff001feff4 = t785;
    *(uint8_t*)0x7fff001feff3 = t786;
    *(uint8_t*)0x7fff001feff2 = t787;
    *(uint8_t*)0x7fff001feff1 = t788;
    *(uint64_t*)0x7fff001feff0 = v8889;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t789;
    *(uint8_t*)0x7fff001fefee = t790;
    *(uint8_t*)0x7fff001fefed = t791;
    *(uint8_t*)0x7fff001fefec = t792;
    *(uint8_t*)0x7fff001fefeb = t793;
    *(uint8_t*)0x7fff001fefea = t794;
    *(uint8_t*)0x7fff001fefe9 = t795;
    *(uint64_t*)0x7fff001fefe8 = v8893;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t796;
    *(uint8_t*)0x7fff001fefe6 = t797;
    *(uint8_t*)0x7fff001fefe5 = t798;
    *(uint8_t*)0x7fff001fefe4 = t799;
    *(uint8_t*)0x7fff001fefe3 = t800;
    *(uint8_t*)0x7fff001fefe2 = t801;
    *(uint8_t*)0x7fff001fefe1 = t802;
    *(uint64_t*)0x7fff001fefe0 = v8909;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t803;
    *(uint8_t*)0x7fff001fefde = t804;
    *(uint8_t*)0x7fff001fefdd = t805;
    *(uint8_t*)0x7fff001fefdc = t806;
    *(uint8_t*)0x7fff001fefdb = t807;
    *(uint8_t*)0x7fff001fefda = t808;
    *(uint8_t*)0x7fff001fefd9 = t809;
    *(uint64_t*)0x7fff001fefd8 = v8867;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t810;
    *(uint8_t*)0x7fff001fefd6 = t811;
    *(uint8_t*)0x7fff001fefd5 = t812;
    *(uint8_t*)0x7fff001fefd4 = t813;
    *(uint8_t*)0x7fff001fefd3 = t814;
    *(uint8_t*)0x7fff001fefd2 = t815;
    *(uint8_t*)0x7fff001fefd1 = t816;
    *(uint64_t*)0x7fff001fefd0 = v8901;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xc7fb6b6c9e1b7e92: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t817;
    *(uint8_t*)0x8ba984862f3f8f94 = t817;

    // 0xc7fb6b6c9e1b7e94: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t818;
    *(uint8_t*)0x8ba984862f3f8f94 = t818;

    // 0xc7fb6b6c9e1b7e96: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t819;
    *(uint8_t*)0x8ba984862f3f8f94 = t819;

    // 0xc7fb6b6c9e1b7e98: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t820;
    *(uint8_t*)0x8ba984862f3f8f94 = t820;

    // 0xc7fb6b6c9e1b7e9a: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t821;
    *(uint8_t*)0x8ba984862f3f8f94 = t821;

    // 0xc7fb6b6c9e1b7e9c: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t822;
    *(uint8_t*)0x8ba984862f3f8f94 = t822;

    // 0xc7fb6b6c9e1b7e9e: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t823;
    *(uint8_t*)0x8ba984862f3f8f94 = t823;

    // 0xc7fb6b6c9e1b7ea0: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t824;
    *(uint8_t*)0x8ba984862f3f8f94 = t824;

    // 0xc7fb6b6c9e1b7ea2: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t825;
    *(uint8_t*)0x8ba984862f3f8f94 = t825;

    // 0xc7fb6b6c9e1b7ea4: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t826;
    *(uint8_t*)0x8ba984862f3f8f94 = t826;

    // 0xc7fb6b6c9e1b7ea6: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t827;
    *(uint8_t*)0x8ba984862f3f8f94 = t827;

    // 0xc7fb6b6c9e1b7ea8: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t828;
    *(uint8_t*)0x8ba984862f3f8f94 = t828;

    // 0xc7fb6b6c9e1b7eaa: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t829;
    *(uint8_t*)0x8ba984862f3f8f94 = t829;

    // 0xc7fb6b6c9e1b7eac: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t830;
    *(uint8_t*)0x8ba984862f3f8f94 = t830;

    // 0xc7fb6b6c9e1b7eae: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t831;
    *(uint8_t*)0x8ba984862f3f8f94 = t831;

    // 0xc7fb6b6c9e1b7eb0: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t832;
    *(uint8_t*)0x8ba984862f3f8f94 = t832;

    // 0xc7fb6b6c9e1b7eb2: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t833;
    *(uint8_t*)0x8ba984862f3f8f94 = t833;

    // 0xc7fb6b6c9e1b7eb4: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t834;
    *(uint8_t*)0x8ba984862f3f8f94 = t834;

    // 0xc7fb6b6c9e1b7eb6: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t835;
    *(uint8_t*)0x8ba984862f3f8f94 = t835;

    // 0xc7fb6b6c9e1b7eb8: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t836;
    *(uint8_t*)0x8ba984862f3f8f94 = t836;

    // 0xc7fb6b6c9e1b7eba: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t837;
    *(uint8_t*)0x8ba984862f3f8f94 = t837;

    // 0xc7fb6b6c9e1b7ebc: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t838;
    *(uint8_t*)0x8ba984862f3f8f94 = t838;

    // 0xc7fb6b6c9e1b7ebe: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t839;
    *(uint8_t*)0x8ba984862f3f8f94 = t839;

    // 0xc7fb6b6c9e1b7ec0: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t840;
    *(uint8_t*)0x8ba984862f3f8f94 = t840;

    // 0xc7fb6b6c9e1b7ec2: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t841;
    *(uint8_t*)0x8ba984862f3f8f94 = t841;

    // 0xc7fb6b6c9e1b7ec4: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t842;
    *(uint8_t*)0x8ba984862f3f8f94 = t842;

    // 0xc7fb6b6c9e1b7ec6: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t843;
    *(uint8_t*)0x8ba984862f3f8f94 = t843;

    // 0xc7fb6b6c9e1b7ec8: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t844;
    *(uint8_t*)0x8ba984862f3f8f94 = t844;

    // 0xc7fb6b6c9e1b7eca: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t845;
    *(uint8_t*)0x8ba984862f3f8f94 = t845;

    // 0xc7fb6b6c9e1b7ecc: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t846;
    *(uint8_t*)0x8ba984862f3f8f94 = t846;

    // 0xc7fb6b6c9e1b7ece: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t847;
    *(uint8_t*)0x8ba984862f3f8f94 = t847;

    // 0xc7fb6b6c9e1b7ed0: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t848;
    *(uint8_t*)0x8ba984862f3f8f94 = t848;

    // 0xc7fb6b6c9e1b7ed2: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t849;
    *(uint8_t*)0x8ba984862f3f8f94 = t849;

    // 0xc7fb6b6c9e1b7ed4: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t850;
    *(uint8_t*)0x8ba984862f3f8f94 = t850;

    // 0xc7fb6b6c9e1b7ed6: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t851;
    *(uint8_t*)0x8ba984862f3f8f94 = t851;

    // 0xc7fb6b6c9e1b7ed8: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t852;
    *(uint8_t*)0x8ba984862f3f8f94 = t852;

    // 0xc7fb6b6c9e1b7eda: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t853;
    *(uint8_t*)0x8ba984862f3f8f94 = t853;

    // 0xc7fb6b6c9e1b7edc: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t854;
    *(uint8_t*)0x8ba984862f3f8f94 = t854;

    // 0xc7fb6b6c9e1b7ede: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t855;
    *(uint8_t*)0x8ba984862f3f8f94 = t855;

    // 0xc7fb6b6c9e1b7ee0: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t856;
    *(uint8_t*)0x8ba984862f3f8f94 = t856;

    // 0xc7fb6b6c9e1b7ee2: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t857;
    *(uint8_t*)0x8ba984862f3f8f94 = t857;

    // 0xc7fb6b6c9e1b7ee4: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t858;
    *(uint8_t*)0x8ba984862f3f8f94 = t858;

    // 0xc7fb6b6c9e1b7ee6: add byte ptr [rax], al
    *(uint8_t*)0x8ba984862f3f8f94 = t859;
    *(uint8_t*)0x8ba984862f3f8f94 = t859;
```
