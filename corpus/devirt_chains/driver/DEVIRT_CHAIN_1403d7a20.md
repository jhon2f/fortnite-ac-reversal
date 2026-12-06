# Devirtualized pseudocode — chain driver_1403d7a20

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d7a20` |
| seed | `0xf6427eba0fa8b88` |
| insns_emulated | `3558` |
| expected_insns | `1127` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1282` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1053 |
| raw mem_writes | 5974 |
| stmts after lifting | 2373 |
| constant-only writes before fold | 1030 |
| constant-only writes after fold  | 1030 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1284
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2928)
    t2 = zext<?>(v2931)
    t3 = (v2948 * v2794)
    t4 = zext<?>(v2956)
    t5 = zext<?>(v2959)
    t6 = zext<?>(v2967)
    t7 = zext<?>(v2975)
    t8 = zext<?>(v2978)
    t9 = zext<?>(v2988)
   t10 = zext<?>(v2996)
   t11 = (v3015 >> 0x16)
   t12 = zext<?>(v3024)
   t13 = zext<?>(v3027)
   t14 = zext<?>(v3035)
   t15 = zext<?>(v3043)
   t16 = zext<?>(v3059)
   t17 = zext<?>(v3067)
   t18 = zext<?>(v3075)
   t19 = zext<?>(v3078)
   t20 = zext<?>(v3086)
   t21 = zext<?>(v3094)
   t22 = zext<?>(v3102)
   t23 = zext<?>(v3118)
   t24 = zext<?>(v3142)
   t25 = zext<?>(v3163)
   t26 = zext<?>(v3171)
   t27 = zext<?>(v3192)
   t28 = zext<?>(v3200)
   t29 = zext<?>(v3207)
   t30 = zext<?>(v3215)
   t31 = zext<?>(v3218)
   t32 = zext<?>(v3227)
   t33 = (v3235 >> 0x17)
   t34 = zext<?>(v3255)
   t35 = zext<?>(v3269)
   t36 = concat(0x0, (((~(v3293) & ~(v3297)) == 1) ? 0x1 : 0x0))
   t37 = (v3308 >> 0x2c)
   t38 = zext<?>(v3317)
   t39 = zext<?>(v3325)
   t40 = zext<?>(v3333)
   t41 = zext<?>(v3341)
   t42 = zext<?>(v3349)
   t43 = zext<?>(v3357)
   t44 = zext<?>(v3367)
   t45 = zext<?>(v3375)
   t46 = zext<?>(v3385)
   t47 = concat(0x0, (((~(v3402) & ~(v3406)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3418)
   t49 = zext<?>(v3440)
   t50 = zext<?>(v3448)
   t51 = zext<?>(v3456)
   t52 = zext<?>(v3468)
   t53 = zext<?>(v3476)
   t54 = zext<?>(v3479)
   t55 = zext<?>(v3493)
   t56 = zext<?>(v3524)
   t57 = (v3525 << 0x17)
   t58 = (v3228 | v3535)
   t59 = zext<?>(v3549)
   t60 = (v2792 >> 0x2e)
   t61 = zext<?>(v3575)
   t62 = zext<?>(v3583)
   t63 = concat(0x0, ((v3604 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v3608)
   t65 = concat(0x0, (((~(v3632) & ~(v3636)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v3640)
   t67 = zext<?>(v3658)
   t68 = (v3659 << 0x2e)
   t69 = (v3542 & v3676)
   t70 = (v3678 - v3685)
   t71 = (v3687 + v3669)
   t72 = concat(extract<63:8>(v3550), 0x0)
   t73 = zext<?>(v3864)
   t74 = zext<?>(v3869)
   t75 = concat(0x0, ((v3886 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3896)
   t77 = (v3905 << 0x17)
   t78 = (v3870 | v3907)
   t79 = concat(0x0, ((v3933 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v3937)
   t81 = zext<?>(v3945)
   t82 = zext<?>(v3966)
   t83 = (v3967 << 0x2e)
   t84 = (v3914 & v3982)
   t85 = (v3984 - v3685)
   t86 = (v3991 + v3975)
   t87 = zext<?>(v4054)
   t88 = zext<?>(v4057)
   t89 = zext<?>(v4068)
   t90 = zext<?>(v4088)
   t91 = (v4089 << 0x17)
   t92 = (v4069 | v4099)
   t93 = zext<?>(v4113)
   t94 = zext<?>(v4131)
   t95 = (v4132 << 0x2e)
   t96 = (v4106 & v4147)
   t97 = (v4149 - v4156)
   t98 = (v4158 + v4140)
   t99 = zext<?>(v4232)
  t100 = zext<?>(v4243)
  t101 = concat(0x0, ((v4260 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4270)
  t103 = (v4279 << 0x17)
  t104 = (v4244 | v4281)
  t105 = concat(0x0, ((v4307 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4311)
  t107 = zext<?>(v4319)
  t108 = (v4320 << 0x2e)
  t109 = (v4288 & v4335)
  t110 = (v4337 - v4156)
  t111 = (v4344 + v4328)
  t112 = zext<?>(v4414)
  t113 = zext<?>(v4423)
  t114 = zext<?>(v4434)
  t115 = zext<?>(v4454)
  t116 = (v4455 << 0x17)
  t117 = (v4435 | v4465)
  t118 = zext<?>(v4479)
  t119 = zext<?>(v4497)
  t120 = (v4498 << 0x2e)
  t121 = (v4472 & v4513)
  t122 = (v4515 - v4156)
  t123 = (v4522 + v4506)
  t124 = zext<?>(v4737)
  t125 = zext<?>(v4746)
  t126 = zext<?>(v4761)
  t127 = zext<?>(v4777)
  t128 = (v4778 << 0x17)
  t129 = (v4762 | v4788)
  t130 = zext<?>(v4802)
  t131 = zext<?>(v4818)
  t132 = (v4819 << 0x2e)
  t133 = (v4795 & v4513)
  t134 = (v4834 - v4156)
  t135 = (v4841 + v4827)
  t136 = zext<?>(v4960)
  t137 = zext<?>(v5020)
  t138 = zext<?>(v5038)
  t139 = (v5039 << 0x17)
  t140 = (v5021 | v5049)
  t141 = zext<?>(v5063)
  t142 = zext<?>(v5081)
  t143 = (v5056 & v4513)
  t144 = (v5090 + v4982)
  t145 = (v5082 << 0x2e)
  t146 = (v5097 + v5105)
  t147 = (v5112 - v4880)
  t148 = (v5206 >> 0x21)
  t149 = (v5227 & v3783)
  t150 = (v5345 >> 0x22)
  t151 = (v5305 & v5370)
  t152 = (v5386 >> 0x23)
  t153 = zext<?>(v5403)
  t154 = (v5307 & v5370)
  t155 = (v5427 << 0x23)
  t156 = (v5435 | v5412)
  t157 = (v3783 >> 0x23)
  t158 = zext<?>(v5483)
  t159 = zext<?>(v5488)
  t160 = (v5462 & v5370)
  t161 = zext<?>(v5564)
  t162 = (v5577 >> 0x15)
  t163 = zext<?>(v5611)
  t164 = zext<?>(v5619)
  t165 = (v5627 >> 0x16)
  t166 = zext<?>(v5645)
  t167 = zext<?>(v5648)
  t168 = zext<?>(v5702)
  t169 = zext<?>(v5726)
  t170 = (v5718 << 0x16)
  t171 = (v5620 | v5734)
  t172 = (v5771 >> 0x2b)
  t173 = (v5286 >> 0x2c)
  t174 = concat(0x0, (((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v5849)
  t176 = zext<?>(v5928)
  t177 = zext<?>(v5937)
  t178 = (v5954 & v5741)
  t179 = (v5946 << 0x2c)
  t180 = (v5956 | v5963)
  t181 = zext<?>(v5992)
  t182 = zext<?>(v5997)
  t183 = (v5977 - v5442)
  t184 = (v6019 >> 0x17)
  t185 = concat(0x0, ((v6042 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6046)
  t187 = (v6055 << 0x17)
  t188 = (v5998 | v6057)
  t189 = (v6021 >> 0x2e)
  t190 = concat(0x0, ((v6090 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6094)
  t192 = zext<?>(v6102)
  t193 = (v6064 & v6111)
  t194 = (v6103 << 0x2e)
  t195 = (v6113 | v6120)
  t196 = (v6127 - v5442)
  t197 = (v6177 ^ v6173)
  t198 = (v6179 * v6173)
  t199 = (v6190 >> 0x3c)
  t200 = (v6199 >> 0x20)
  t201 = (v6201 >> (zext<64>(extract<7:0>(v6192)) & 0x3f))
  t202 = (v6208 ^ v6186)
  t203 = (v6234 * v6173)
  t204 = (v6247 ^ v6245)
  t205 = (v6249 * v6245)
  t206 = (v6260 >> 0x3c)
  t207 = (v6269 >> 0x20)
  t208 = (v6271 >> (zext<64>(extract<7:0>(v6262)) & 0x3f))
  t209 = (v6278 ^ v6256)
  t210 = (v6296 ^ v6294)
  t211 = (v6298 * v6294)
  t212 = (v6309 >> 0x3c)
  t213 = (v6318 >> 0x20)
  t214 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
  t215 = (v6292 * v6245)
  t216 = (v6327 ^ v6305)
  t217 = (v6338 * v6294)
  t218 = (v6345 ^ v6241)
  t219 = (v6358 ^ v6356)
  t220 = (v6360 * v6356)
  t221 = (v6371 >> 0x3c)
  t222 = (v6380 >> 0x20)
  t223 = (v6382 >> (zext<64>(extract<7:0>(v6373)) & 0x3f))
  t224 = (v6396 ^ v6349)
  t225 = (v6389 ^ v6367)
  t226 = (v6405 * v6356)
  t227 = (v6412 ^ v6241)
  t228 = (v6423 ^ v6416)
  t229 = (v6334 ^ v6241)
  t230 = (v6450 + v6432)
  t231 = (v6425 | v6398)
  t232 = concat(0x0, ((v6472 == 1) ? 0x1 : 0x0))
  t233 = (v6175 ^ v6476)
  t234 = (v6478 * v6476)
  t235 = (v6489 >> 0x3c)
  t236 = (v6498 >> 0x20)
  t237 = (v6500 >> (zext<64>(extract<7:0>(v6491)) & 0x3f))
  t238 = (v6507 ^ v6485)
  t239 = (v6514 * v6476)
  t240 = (v6521 ^ v6241)
  t241 = concat(0x0, ((v6547 == 1) ? 0x1 : 0x0))
  t242 = (v6557 ^ v6553)
  t243 = (v6559 * v6553)
  t244 = (v6570 >> 0x3c)
  t245 = (v6579 >> 0x20)
  t246 = (v6581 >> (zext<64>(extract<7:0>(v6572)) & 0x3f))
  t247 = zext<?>(v6595)
  t248 = (v6588 ^ v6566)
  t249 = (v6614 * v6553)
  t250 = (v6627 ^ v6625)
  t251 = (v6629 * v6625)
  t252 = (v6640 >> 0x3c)
  t253 = (v6649 >> 0x20)
  t254 = (v6651 >> (zext<64>(extract<7:0>(v6642)) & 0x3f))
  t255 = (v6658 ^ v6636)
  t256 = (v6665 * v6625)
  t257 = (v6621 ^ v6672)
  t258 = (v6683 ^ v6676)
  t259 = (v6694 ^ v6692)
  t260 = (v6696 * v6692)
  t261 = (v6707 >> 0x3c)
  t262 = (v6716 >> 0x20)
  t263 = (v6718 >> (zext<64>(extract<7:0>(v6709)) & 0x3f))
  t264 = (v6725 ^ v6703)
  t265 = (v6732 * v6692)
  t266 = (v6739 ^ v6672)
  t267 = (v6752 ^ v6750)
  t268 = (v6756 * v6750)
  t269 = (v6767 >> 0x3c)
  t270 = (v6776 >> 0x20)
  t271 = (v6778 >> (zext<64>(extract<7:0>(v6769)) & 0x3f))
  t272 = (v6792 ^ v6743)
  t273 = (v6794 | v6685)
  t274 = (v6785 ^ v6763)
  t275 = (v6808 * v6750)
  t276 = (v6815 ^ v6672)
  t277 = (v6826 ^ v6819)
  t278 = (v6452 * v6596)
  t279 = (v6863 - v6835)
  t280 = (v6828 | v6801)
  t281 = concat(0x0, ((v6889 == 1) ? 0x1 : 0x0))
  t282 = (v6897 ^ v6895)
  t283 = (v6899 * v6895)
  t284 = (v6910 >> 0x3c)
  t285 = (v6919 >> 0x20)
  t286 = (v6921 >> (zext<64>(extract<7:0>(v6912)) & 0x3f))
  t287 = (v6928 ^ v6906)
  t288 = (v6953 * v6895)
  t289 = (v6960 ^ v6672)
  t290 = (v6964 - v6971)
  t291 = (v6987 + v6979)
  t292 = (v7001 ^ v6997)
  t293 = (v7003 * v6997)
  t294 = (v7014 >> 0x3c)
  t295 = (v7023 >> 0x20)
  t296 = (v7025 >> (zext<64>(extract<7:0>(v7016)) & 0x3f))
  t297 = (v7032 ^ v7010)
  t298 = (v7053 * v6997)
  t299 = (v7066 ^ v7064)
  t300 = (v7068 * v7064)
  t301 = (v7079 >> 0x3c)
  t302 = (v7088 >> 0x20)
  t303 = (v7090 >> (zext<64>(extract<7:0>(v7081)) & 0x3f))
  t304 = (v7097 ^ v7075)
  t305 = (v7104 * v7064)
  t306 = (v7060 ^ v7111)
  t307 = (v7124 ^ v7122)
  t308 = (v7126 * v7122)
  t309 = (v7137 >> 0x3c)
  t310 = (v7146 >> 0x20)
  t311 = (v7148 >> (zext<64>(extract<7:0>(v7139)) & 0x3f))
  t312 = (v7162 ^ v7115)
  t313 = (v7155 ^ v7133)
  t314 = (v7171 * v7122)
  t315 = (v7178 ^ v7111)
  t316 = (v7189 ^ v7182)
  t317 = (v7191 | v7164)
  t318 = (v7207 ^ v7205)
  t319 = (v7209 * v7205)
  t320 = (v7220 >> 0x3c)
  t321 = (v7229 >> 0x20)
  t322 = (v7231 >> (zext<64>(extract<7:0>(v7222)) & 0x3f))
  t323 = (v7238 ^ v7216)
  t324 = (v7245 * v7205)
  t325 = (v7252 ^ v7111)
  t326 = (v7263 ^ v7256)
  t327 = (v7285 - v7051)
  t328 = (v7265 | v7198)
  t329 = concat(0x0, ((v7324 == 1) ? 0x1 : 0x0))
  t330 = (v7332 ^ v7330)
  t331 = (v7334 * v7330)
  t332 = (v7345 >> 0x3c)
  t333 = (v7354 >> 0x20)
  t334 = (v7356 >> (zext<64>(extract<7:0>(v7347)) & 0x3f))
  t335 = (v7363 ^ v7341)
  t336 = (v7390 * v7330)
  t337 = (v7397 ^ v7111)
  t338 = (v7419 - v7051)
  t339 = (v7492 + v7442)
  t340 = (v7670 - v7662)
  t341 = (v7874 - v7051)
  t342 = (v7908 + v7900)
  t343 = (v7662 + v7918)
  t344 = (v7936 + v7928)
  t345 = (v8005 - v8013)
  t346 = (v8023 + v8015)
  t347 = (v8065 - v8057)
  t348 = (v7867 - v8057)
  t349 = (v8097 + v8089)
  t350 = -(v8120)
  t351 = (v8168 * v8166)
  t352 = (v8197 * v8199)
  t353 = (v8228 * v8230)
  t354 = (v8236 + v8232)
  t355 = (v8260 + v8252)
  t356 = -(v8285)
  t357 = (v8295 * v8230)
  t358 = (v8285 + v8297)
  t359 = (v8309 - v8301)
  t360 = (v8287 - v8323)
  t361 = (v8339 << 0x16)
  t362 = (v8348 | v8341)
  t363 = (v8357 & v8350)
  t364 = (v8366 << 0x2c)
  t365 = (v8359 | v8368)
  t366 = (v8382 * v8375)
  t367 = (v8384 - v8301)
  t368 = (v8057 + v8457)
  t369 = (v8475 + v8467)
  t370 = (v8504 + v7401)
  t371 = (v8557 * v6596)
  t372 = (v8571 + v8563)
  t373 = (v8593 + v8585)
  t374 = (v8559 + v8518)
  t375 = (v8647 + v8639)
  t376 = (v8649 + v7950)
  t377 = extract<63:56>(v2048)
  t378 = extract<55:48>(v2048)
  t379 = extract<47:40>(v2048)
  t380 = extract<39:32>(v2048)
  t381 = extract<31:24>(v2048)
  t382 = extract<23:16>(v2048)
  t383 = extract<15:8>(v2048)
  t384 = extract<63:56>(v2050)
  t385 = extract<55:48>(v2050)
  t386 = extract<47:40>(v2050)
  t387 = extract<39:32>(v2050)
  t388 = extract<31:24>(v2050)
  t389 = extract<23:16>(v2050)
  t390 = extract<15:8>(v2050)
  t391 = extract<63:56>(v2054)
  t392 = extract<55:48>(v2054)
  t393 = extract<47:40>(v2054)
  t394 = extract<39:32>(v2054)
  t395 = extract<31:24>(v2054)
  t396 = extract<23:16>(v2054)
  t397 = extract<15:8>(v2054)
  t398 = extract<63:56>(v2058)
  t399 = extract<55:48>(v2058)
  t400 = extract<47:40>(v2058)
  t401 = extract<39:32>(v2058)
  t402 = extract<31:24>(v2058)
  t403 = extract<23:16>(v2058)
  t404 = extract<15:8>(v2058)
  t405 = extract<63:56>(v2056)
  t406 = extract<55:48>(v2056)
  t407 = extract<47:40>(v2056)
  t408 = extract<39:32>(v2056)
  t409 = extract<31:24>(v2056)
  t410 = extract<23:16>(v2056)
  t411 = extract<15:8>(v2056)
  t412 = extract<63:56>(v2051)
  t413 = extract<55:48>(v2051)
  t414 = extract<47:40>(v2051)
  t415 = extract<39:32>(v2051)
  t416 = extract<31:24>(v2051)
  t417 = extract<23:16>(v2051)
  t418 = extract<15:8>(v2051)
  t419 = extract<63:56>(v2053)
  t420 = extract<55:48>(v2053)
  t421 = extract<47:40>(v2053)
  t422 = extract<39:32>(v2053)
  t423 = extract<31:24>(v2053)
  t424 = extract<23:16>(v2053)
  t425 = extract<15:8>(v2053)
  t426 = extract<63:56>(v2055)
  t427 = extract<55:48>(v2055)
  t428 = extract<47:40>(v2055)
  t429 = extract<39:32>(v2055)
  t430 = extract<31:24>(v2055)
  t431 = extract<23:16>(v2055)
  t432 = extract<15:8>(v2055)
  t433 = extract<63:56>(v2057)
  t434 = extract<55:48>(v2057)
  t435 = extract<47:40>(v2057)
  t436 = extract<39:32>(v2057)
  t437 = extract<31:24>(v2057)
  t438 = extract<23:16>(v2057)
  t439 = extract<15:8>(v2057)
  t440 = extract<63:56>(v2403)
  t441 = extract<55:48>(v2403)
  t442 = extract<47:40>(v2403)
  t443 = extract<39:32>(v2403)
  t444 = extract<31:24>(v2403)
  t445 = extract<23:16>(v2403)
  t446 = extract<15:8>(v2403)
  t447 = extract<63:56>(v2059)
  t448 = extract<55:48>(v2059)
  t449 = extract<47:40>(v2059)
  t450 = extract<39:32>(v2059)
  t451 = extract<31:24>(v2059)
  t452 = extract<23:16>(v2059)
  t453 = extract<15:8>(v2059)
  t454 = extract<63:56>(v2049)
  t455 = extract<55:48>(v2049)
  t456 = extract<47:40>(v2049)
  t457 = extract<39:32>(v2049)
  t458 = extract<31:24>(v2049)
  t459 = extract<23:16>(v2049)
  t460 = extract<15:8>(v2049)
  t461 = extract<63:56>(v2794)
  t462 = extract<55:48>(v2794)
  t463 = extract<47:40>(v2794)
  t464 = extract<39:32>(v2794)
  t465 = extract<31:24>(v2794)
  t466 = extract<23:16>(v2794)
  t467 = extract<15:8>(v2794)
  t468 = extract<31:0>(v2792)
  t469 = (v2928 & 0x7fffff)
  t470 = extract<31:24>(v2931)
  t471 = extract<23:16>(v2931)
  t472 = extract<15:8>(v2931)
  t473 = extract<31:0>(v2950)
  t474 = (v2956 & 0x7ff)
  t475 = (v2959 << 0x5)
  t476 = (v2975 << 0x5)
  t477 = (v2978 & 0x3f0000)
  t478 = (v2988 | v2967)
  t479 = extract<63:56>(v2997)
  t480 = extract<55:48>(v2997)
  t481 = extract<47:40>(v2997)
  t482 = extract<39:32>(v2997)
  t483 = extract<31:24>(v2996)
  t484 = extract<23:16>(v2996)
  t485 = extract<15:8>(v2996)
  t486 = extract<31:0>(v3017)
  t487 = (v3024 & 0x7ff)
  t488 = (v3027 << 0x5)
  t489 = extract<63:56>(v2950)
  t490 = extract<55:48>(v2950)
  t491 = extract<47:40>(v2950)
  t492 = extract<39:32>(v2950)
  t493 = extract<31:24>(v2950)
  t494 = extract<23:16>(v2950)
  t495 = extract<15:8>(v2950)
  t496 = (v3043 >> 0x11)
  t497 = (v3059 & 0x1f)
  t498 = (v3075 << 0x5)
  t499 = (v3078 & 0x3f0000)
  t500 = (v3086 | v3035)
  t501 = (v3067 | v3094)
  t502 = (v2996 - v2967)
  t503 = (v3102 + zext<?>(v3112))
  t504 = extract<63:56>(v3119)
  t505 = extract<55:48>(v3119)
  t506 = extract<47:40>(v3119)
  t507 = extract<39:32>(v3119)
  t508 = extract<31:24>(v3118)
  t509 = extract<23:16>(v3118)
  t510 = extract<15:8>(v3118)
  t511 = (v3118 & 0x3fffff)
  t512 = (v3118 << 0x16)
  t513 = (v3163 | v2996)
  t514 = extract<63:56>(v3172)
  t515 = extract<55:48>(v3172)
  t516 = extract<47:40>(v3172)
  t517 = extract<39:32>(v3172)
  t518 = extract<31:24>(v3171)
  t519 = extract<23:16>(v3171)
  t520 = extract<15:8>(v3171)
  t521 = (v3171 & 0x7fffe0)
  t522 = extract<31:0>((v3172 + v2792))
  t523 = (v3200 & 0x7fffff)
  t524 = extract<31:0>((v2792 + v3172))
  t525 = (v3215 + 0xd8)
  t526 = (v3218 & 0x7fffff)
  t527 = extract<63:56>(v2792)
  t528 = extract<55:48>(v2792)
  t529 = extract<47:40>(v2792)
  t530 = extract<39:32>(v2792)
  t531 = extract<31:24>(v2792)
  t532 = extract<23:16>(v2792)
  t533 = extract<15:8>(v2792)
  t534 = extract<31:0>(v3248)
  t535 = extract<63:56>(v3248)
  t536 = extract<55:48>(v3248)
  t537 = extract<47:40>(v3248)
  t538 = extract<39:32>(v3248)
  t539 = extract<31:24>(v3248)
  t540 = extract<23:16>(v3248)
  t541 = extract<15:8>(v3248)
  t542 = (v3255 & 0x7fffff)
  t543 = extract<31:24>(v3269)
  t544 = extract<23:16>(v3269)
  t545 = extract<15:8>(v3269)
  t546 = (v3192 - v3207)
  t547 = extract<31:24>(v3207)
  t548 = extract<23:16>(v3207)
  t549 = extract<15:8>(v3207)
  t550 = (0x7ff & extract<31:0>(v3310))
  t551 = (v3317 << 0x5)
  t552 = (extract<31:0>(v3017) >> 0x11)
  t553 = (v3333 & 0x1f)
  t554 = (v3341 | v3325)
  t555 = (extract<31:0>(v3310) << 0x5)
  t556 = (v3357 & 0x3f0000)
  t557 = (v3367 | v3349)
  t558 = (v3142 >> 0x1)
  t559 = (v3035 - v3094)
  t560 = (v3142 - v3094)
  t561 = ((extract<31:0>(v3408) + v3375) + zext<?>(v3412))
  t562 = extract<63:56>(v3419)
  t563 = extract<55:48>(v3419)
  t564 = extract<47:40>(v3419)
  t565 = extract<39:32>(v3419)
  t566 = extract<31:24>(v3418)
  t567 = extract<23:16>(v3418)
  t568 = extract<15:8>(v3418)
  t569 = (v3418 << 0x15)
  t570 = (v3440 | v3385)
  t571 = (v3418 & 0x3ffffc)
  t572 = (v3448 & 0x7fffff)
  t573 = extract<31:0>((v3306 + v3248))
  t574 = extract<31:0>((v3477 + v3449))
  t575 = extract<63:56>(v3480)
  t576 = extract<55:48>(v3480)
  t577 = extract<47:40>(v3480)
  t578 = extract<39:32>(v3480)
  t579 = extract<31:24>((v3477 + v3449))
  t580 = extract<23:16>((v3477 + v3449))
  t581 = extract<15:8>((v3477 + v3449))
  t582 = (v3479 & 0x7fffff)
  t583 = (v3227 - v3207)
  t584 = extract<63:56>(v3477)
  t585 = extract<55:48>(v3477)
  t586 = extract<47:40>(v3477)
  t587 = extract<39:32>(v3477)
  t588 = extract<31:24>((v3306 + v3248))
  t589 = extract<23:16>((v3306 + v3248))
  t590 = extract<15:8>((v3306 + v3248))
  t591 = ((v3476 + v3448) + zext<?>(v3505))
  t592 = (v3524 & 0x7fffff)
  t593 = extract<63:56>(v3557)
  t594 = extract<55:48>(v3557)
  t595 = extract<47:40>(v3557)
  t596 = extract<39:32>(v3557)
  t597 = extract<31:24>(v3557)
  t598 = extract<23:16>(v3557)
  t599 = extract<15:8>(v3557)
  t600 = (v3456 >> 0x2)
  t601 = (v3575 + extract<31:0>(v3557))
  t602 = (v3476 & 0x7fffff)
  t603 = (extract<31:0>(v3606) & extract<31:0>(v3306))
  t604 = extract<31:24>(v3493)
  t605 = extract<23:16>(v3493)
  t606 = extract<15:8>(v3493)
  t607 = (v3468 - v3493)
  t608 = (extract<31:0>(v3638) | v3608)
  t609 = (v3549 - v3493)
  t610 = ((v3640 + v3583) + zext<?>(v3650))
  t611 = extract<63:56>(v3718)
  t612 = extract<55:48>(v3718)
  t613 = extract<47:40>(v3718)
  t614 = extract<39:32>(v3718)
  t615 = extract<31:24>(v3718)
  t616 = extract<23:16>(v3718)
  t617 = extract<15:8>(v3718)
  t618 = extract<63:56>(v3731)
  t619 = extract<55:48>(v3731)
  t620 = extract<47:40>(v3731)
  t621 = extract<39:32>(v3731)
  t622 = extract<31:24>(v3731)
  t623 = extract<23:16>(v3731)
  t624 = extract<15:8>(v3731)
  t625 = extract<63:56>(v3757)
  t626 = extract<55:48>(v3757)
  t627 = extract<47:40>(v3757)
  t628 = extract<39:32>(v3757)
  t629 = extract<31:24>(v3757)
  t630 = extract<23:16>(v3757)
  t631 = extract<15:8>(v3757)
  t632 = extract<63:56>(v3785)
  t633 = extract<55:48>(v3785)
  t634 = extract<47:40>(v3785)
  t635 = extract<39:32>(v3785)
  t636 = extract<31:24>(v3785)
  t637 = extract<23:16>(v3785)
  t638 = extract<15:8>(v3785)
  t639 = extract<63:56>(v3798)
  t640 = extract<55:48>(v3798)
  t641 = extract<47:40>(v3798)
  t642 = extract<39:32>(v3798)
  t643 = extract<31:24>(v3798)
  t644 = extract<23:16>(v3798)
  t645 = extract<15:8>(v3798)
  t646 = extract<31:0>((v3201 + v3862))
  t647 = (v3864 & 0x7fffff)
  t648 = (v3869 - 0xd9)
  t649 = (v3479 + extract<31:0>(v3892))
  t650 = (v3896 & 0x7fffff)
  t651 = (extract<31:0>(v3935) & extract<31:0>(v3892))
  t652 = extract<31:0>((v3641 + v3667))
  t653 = extract<31:24>((v3641 + v3667))
  t654 = extract<23:16>((v3641 + v3667))
  t655 = extract<15:8>((v3641 + v3667))
  t656 = extract<7:0>((v3641 + v3667))
  t657 = extract<63:56>(v3667)
  t658 = extract<55:48>(v3667)
  t659 = extract<47:40>(v3667)
  t660 = extract<39:32>(v3667)
  t661 = extract<31:24>(v3583)
  t662 = extract<23:16>(v3583)
  t663 = extract<15:8>(v3583)
  t664 = (v3937 + v3945)
  t665 = extract<31:0>((v4052 + v4050))
  t666 = (v4054 + 0xf0)
  t667 = (v4057 & 0x7fffff)
  t668 = (v4068 - v3207)
  t669 = ((v3476 + v3448) + zext<?>(v4078))
  t670 = (v4088 & 0x7fffff)
  t671 = (v4113 - v3493)
  t672 = ((v3640 + v3583) + zext<?>(v4123))
  t673 = (v3200 + 0xe0)
  t674 = (v4232 & 0x7fffff)
  t675 = (v4243 - 0xe0)
  t676 = (v3479 + extract<31:0>(v4266))
  t677 = (v4270 & 0x7fffff)
  t678 = (extract<31:0>(v4309) & extract<31:0>(v4266))
  t679 = (v4311 + v3945)
  t680 = (extract<31:0>(v4412) + v3171)
  t681 = (v4414 + 0xe8)
  t682 = (v4423 & 0x7fffff)
  t683 = (v4434 - v3207)
  t684 = ((v3476 + v3448) + zext<?>(v4446))
  t685 = (v4454 & 0x7fffff)
  t686 = (v4479 - v3493)
  t687 = ((v3640 + v3583) + zext<?>(v4489))
  t688 = (v3171 + extract<31:0>(v4733))
  t689 = (v4737 + 0xf1)
  t690 = (v4746 & 0x7fffff)
  t691 = (v4761 - v3207)
  t692 = ((v3448 + extract<31:0>((v3306 + v3248))) + zext<?>(v4771))
  t693 = (v4777 & 0x7fffff)
  t694 = (v4802 - v3493)
  t695 = ((v3640 + v3583) + zext<?>(v4812))
  t696 = extract<31:0>((0xd0 + v4733))
  t697 = (v4960 & 0x7fffff)
  t698 = (v5020 - v2931)
  t699 = (extract<31:0>(v5036) + zext<?>(v5030))
  t700 = (v5038 & 0x7fffff)
  t701 = (v5063 - v3269)
  t702 = (extract<31:0>(v5079) + zext<?>(v5073))
  t703 = (extract<31:0>(v5388) + zext<?>(v5397))
  t704 = extract<31:0>(v5286)
  t705 = (v5483 & 0x3fffff)
  t706 = (v5564 & 0x3fffff)
  t707 = extract<31:0>(v5629)
  t708 = (extract<31:0>(v5629) & 0x3fffff)
  t709 = (v5645 & 0x3fffff)
  t710 = (0x3fffff & v5645)
  t711 = (v5648 - v5702)
  t712 = extract<31:0>(v5816)
  t713 = extract<31:0>(v5794)
  t714 = (v5928 + v5849)
  t715 = extract<63:56>(v5970)
  t716 = extract<55:48>(v5970)
  t717 = extract<47:40>(v5970)
  t718 = extract<39:32>(v5970)
  t719 = extract<31:24>(v5970)
  t720 = extract<23:16>(v5970)
  t721 = extract<15:8>(v5970)
  t722 = extract<31:0>((0x1 + v5990))
  t723 = (v5992 & 0x7fffff)
  t724 = (extract<31:0>(v6023) + extract<31:0>(v6044))
  t725 = (v6046 & 0x7fffff)
  t726 = (extract<31:0>(v6092) & extract<31:0>(v6044))
  t727 = (v6094 + extract<31:0>(v6071))
  t728 = extract<63:56>(v5442)
  t729 = extract<55:48>(v5442)
  t730 = extract<47:40>(v5442)
  t731 = extract<39:32>(v5442)
  t732 = extract<31:24>(v5442)
  t733 = extract<23:16>(v5442)
  t734 = extract<15:8>(v5442)
  t735 = extract<63:56>(v6215)
  t736 = extract<55:48>(v6215)
  t737 = extract<47:40>(v6215)
  t738 = extract<39:32>(v6215)
  t739 = extract<31:24>(v6215)
  t740 = extract<23:16>(v6215)
  t741 = extract<15:8>(v6215)
  t742 = extract<63:56>(v6432)
  t743 = extract<55:48>(v6432)
  t744 = extract<47:40>(v6432)
  t745 = extract<39:32>(v6432)
  t746 = extract<31:24>(v6432)
  t747 = extract<23:16>(v6432)
  t748 = extract<15:8>(v6432)
  t749 = (v6525 - v6532)
  t750 = (extract<31:0>(v6551) & extract<31:0>(v6474))
  t751 = extract<63:56>(v6596)
  t752 = extract<55:48>(v6596)
  t753 = extract<47:40>(v6596)
  t754 = extract<39:32>(v6596)
  t755 = extract<31:24>(v6595)
  t756 = extract<23:16>(v6595)
  t757 = extract<15:8>(v6595)
  t758 = extract<63:56>(v7401)
  t759 = extract<55:48>(v7401)
  t760 = extract<47:40>(v7401)
  t761 = extract<39:32>(v7401)
  t762 = extract<31:24>(v7401)
  t763 = extract<23:16>(v7401)
  t764 = extract<15:8>(v7401)
  t765 = extract<63:56>(v7051)
  t766 = extract<55:48>(v7051)
  t767 = extract<47:40>(v7051)
  t768 = extract<39:32>(v7051)
  t769 = extract<31:24>(v7051)
  t770 = extract<23:16>(v7051)
  t771 = extract<15:8>(v7051)
  t772 = extract<63:56>(v7750)
  t773 = extract<55:48>(v7750)
  t774 = extract<47:40>(v7750)
  t775 = extract<39:32>(v7750)
  t776 = extract<31:24>(v7750)
  t777 = extract<23:16>(v7750)
  t778 = extract<15:8>(v7750)
  t779 = extract<63:56>(v7950)
  t780 = extract<55:48>(v7950)
  t781 = extract<47:40>(v7950)
  t782 = extract<39:32>(v7950)
  t783 = extract<31:24>(v7950)
  t784 = extract<23:16>(v7950)
  t785 = extract<15:8>(v7950)
  t786 = extract<63:56>(v7958)
  t787 = extract<55:48>(v7958)
  t788 = extract<47:40>(v7958)
  t789 = extract<39:32>(v7958)
  t790 = extract<31:24>(v7958)
  t791 = extract<23:16>(v7958)
  t792 = extract<15:8>(v7958)
  t793 = extract<63:56>(v8134)
  t794 = extract<55:48>(v8134)
  t795 = extract<47:40>(v8134)
  t796 = extract<39:32>(v8134)
  t797 = extract<31:24>(v8134)
  t798 = extract<23:16>(v8134)
  t799 = extract<15:8>(v8134)
  t800 = extract<63:56>(v8178)
  t801 = extract<55:48>(v8178)
  t802 = extract<47:40>(v8178)
  t803 = extract<39:32>(v8178)
  t804 = extract<31:24>(v8178)
  t805 = extract<23:16>(v8178)
  t806 = extract<15:8>(v8178)
  t807 = extract<63:56>(v8209)
  t808 = extract<55:48>(v8209)
  t809 = extract<47:40>(v8209)
  t810 = extract<39:32>(v8209)
  t811 = extract<31:24>(v8209)
  t812 = extract<23:16>(v8209)
  t813 = extract<15:8>(v8209)
  t814 = extract<63:56>(v8438)
  t815 = extract<55:48>(v8438)
  t816 = extract<47:40>(v8438)
  t817 = extract<39:32>(v8438)
  t818 = extract<31:24>(v8438)
  t819 = extract<23:16>(v8438)
  t820 = extract<15:8>(v8438)
  t821 = extract<63:56>(v8485)
  t822 = extract<55:48>(v8485)
  t823 = extract<47:40>(v8485)
  t824 = extract<39:32>(v8485)
  t825 = extract<31:24>(v8485)
  t826 = extract<23:16>(v8485)
  t827 = extract<15:8>(v8485)
  t828 = extract<7:0>(v8723)
  t829 = (0x2 * extract<7:0>(v8723))
  t830 = (0x3 * extract<7:0>(v8723))
  t831 = (0x4 * extract<7:0>(v8723))
  t832 = (0x5 * extract<7:0>(v8723))
  t833 = (0x6 * extract<7:0>(v8723))
  t834 = (0x7 * extract<7:0>(v8723))
  t835 = (0x8 * extract<7:0>(v8723))
  t836 = (0x9 * extract<7:0>(v8723))
  t837 = (0xa * extract<7:0>(v8723))
  t838 = (0xb * extract<7:0>(v8723))
  t839 = (0xc * extract<7:0>(v8723))
  t840 = (0xd * extract<7:0>(v8723))
  t841 = (0xe * extract<7:0>(v8723))
  t842 = (0xf * extract<7:0>(v8723))
  t843 = (0x10 * extract<7:0>(v8723))
  t844 = (0x11 * extract<7:0>(v8723))
  t845 = (0x12 * extract<7:0>(v8723))
  t846 = (0x13 * extract<7:0>(v8723))
  t847 = (0x14 * extract<7:0>(v8723))
  t848 = (0x15 * extract<7:0>(v8723))
  t849 = (0x16 * extract<7:0>(v8723))
  t850 = (0x17 * extract<7:0>(v8723))
  t851 = (0x18 * extract<7:0>(v8723))
  t852 = (0x19 * extract<7:0>(v8723))
  t853 = (0x1a * extract<7:0>(v8723))
  t854 = (0x1b * extract<7:0>(v8723))
  t855 = (0x1c * extract<7:0>(v8723))
  t856 = (0x1d * extract<7:0>(v8723))
  t857 = (0x1e * extract<7:0>(v8723))
  t858 = (0x1f * extract<7:0>(v8723))
  t859 = (0x20 * extract<7:0>(v8723))
  t860 = (0x21 * extract<7:0>(v8723))
  t861 = (0x22 * extract<7:0>(v8723))
  t862 = (0x23 * extract<7:0>(v8723))
  t863 = (0x24 * extract<7:0>(v8723))
  t864 = (0x25 * extract<7:0>(v8723))
  t865 = (0x26 * extract<7:0>(v8723))
  t866 = (0x27 * extract<7:0>(v8723))
  t867 = (0x28 * extract<7:0>(v8723))
  t868 = (0x29 * extract<7:0>(v8723))
  t869 = (0x2a * extract<7:0>(v8723))
  t870 = (0x2b * extract<7:0>(v8723))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14107e619: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c5a17b: mov rbp, rsp
    rbp = v2770;

    // 0x141c5a185: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141c5a18a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141c5a199: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141c5a1a5: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141c5a202: mov ecx, r11d
    rcx = t1;

    // 0x141c5a205: and ecx, eax
    rcx = t2;

    // 0x141c5a218: imul r10, rdx
    r10 = t3;

    // 0x141c5a221: mov eax, r10d
    rax = t4;

    // 0x141c5a224: and eax, esi
    rax = t5;

    // 0x141c5a226: shl eax, 5
    rax = t6;

    // 0x141c5a229: mov ecx, r10d
    rcx = t7;

    // 0x141c5a22c: shl ecx, 5
    rcx = t8;

    // 0x141c5a234: and ecx, edx
    rcx = t9;

    // 0x141c5a236: or ecx, eax
    rcx = t10;

    // 0x141c5a23f: mov r9, r10
    r9 = v2950;

    // 0x141c5a242: shr r9, 0x16
    r9 = t11;

    // 0x141c5a246: mov ebx, r9d
    rbx = t12;

    // 0x141c5a249: and ebx, esi
    rbx = t13;

    // 0x141c5a24b: shl ebx, 5
    rbx = t14;

    // 0x141c5a24e: mov edi, r10d
    rdi = t15;

    // 0x141c5a251: mov r14, r10
    r14 = v2950;

    // 0x141c5a258: shr edi, 0x11
    rdi = t16;

    // 0x141c5a25b: and edi, 0x1f
    rdi = t17;

    // 0x141c5a25e: mov r10d, r9d
    r10 = t18;

    // 0x141c5a261: shl r10d, 5
    r10 = t19;

    // 0x141c5a265: and r10d, edx
    r10 = t20;

    // 0x141c5a268: or r10d, ebx
    r10 = t21;

    // 0x141c5a26b: or edi, r10d
    rdi = t22;

    // 0x141c5a270: adc edi, 0
    rdi = t23;

    // 0x141c5a27f: mov r15d, edi
    r15 = t23;

    // 0x141c5a282: and r15d, eax
    r15 = t24;

    // 0x141c5a28c: mov r12d, edi
    r12 = t23;

    // 0x141c5a28f: shl r12d, 0x16
    r12 = t25;

    // 0x141c5a293: or r12d, ecx
    r12 = t26;

    // 0x141c5a29a: mov r13d, r12d
    r13 = t26;

    // 0x141c5a29d: and r13d, 0x7fffe0
    r13 = t27;

    // 0x141c5a2a4: lea r8d, [r12 + r11]
    r8 = t28;

    // 0x141c5a2a8: mov ecx, r8d
    rcx = t28;

    // 0x141c5a2b0: and ecx, edx
    rcx = t29;

    // 0x141c5a2b2: lea edi, [r11 + r12]
    rdi = t30;

    // 0x141c5a2b6: add edi, 0xd8
    rdi = t31;

    // 0x141c5a2bc: and edi, edx
    rdi = t32;

    // 0x141c5a2be: mov r12, r11
    r12 = v2792;

    // 0x141c5a2c5: shr r12, 0x17
    r12 = t33;

    // 0x141c5a2c9: mov eax, r12d
    rax = t34;

    // 0x141c5a2d3: and eax, edx
    rax = t35;

    // 0x141c5a2e0: seta dl
    rdx = t36;

    // 0x141c5a2e3: mov r13, r14
    r13 = v3046;

    // 0x141c5a2e6: shr r13, 0x2c
    r13 = t37;

    // 0x141c5a2ea: and esi, r13d
    rsi = t38;

    // 0x141c5a2ed: shl esi, 5
    rsi = t39;

    // 0x141c5a2f0: shr r9d, 0x11
    r9 = t40;

    // 0x141c5a2f4: and r9d, 0x1f
    r9 = t41;

    // 0x141c5a2f8: or r9d, esi
    r9 = t42;

    // 0x141c5a2fb: shl r13d, 5
    r13 = t43;

    // 0x141c5a304: and r13d, eax
    r13 = t44;

    // 0x141c5a307: or r13d, r9d
    r13 = t45;

    // 0x141c5a30a: mov esi, r15d
    rsi = t24;

    // 0x141c5a30d: shr esi, 1
    rsi = t46;

    // 0x141c5a315: seta r14b
    r14 = t47;

    // 0x141c5a31c: adc r14d, r13d
    r14 = t48;

    // 0x141c5a326: mov r9d, r14d
    r9 = t48;

    // 0x141c5a329: shl r9d, 0x15
    r9 = t49;

    // 0x141c5a32d: or r9d, esi
    r9 = t50;

    // 0x141c5a330: and r14d, 0x3ffffc
    r14 = t51;

    // 0x141c5a337: mov esi, r9d
    rsi = t50;

    // 0x141c5a33f: and esi, ebx
    rsi = t52;

    // 0x141c5a341: lea r10d, [rdx + r12]
    r10 = t53;

    // 0x141c5a345: lea eax, [r10 + r9]
    rax = t54;

    // 0x141c5a34d: and eax, ebx
    rax = t55;

    // 0x141c5a357: mov r13d, r10d
    r13 = t53;

    // 0x141c5a35e: adc r13d, r9d
    r13 = t56;

    // 0x141c5a361: mov ebx, r13d
    rbx = t56;

    // 0x141c5a364: shl r13, 0x17
    r13 = t57;

    // 0x141c5a368: or rdi, r13
    rdi = t58;

    // 0x141c5a36b: and ebx, r12d
    rbx = t59;

    // 0x141c5a36e: shr r11, 0x2e
    r11 = t60;

    // 0x141c5a379: shr r14d, 2
    r14 = t61;

    // 0x141c5a37d: add r14d, r11d
    r14 = t62;

    // 0x141c5a38a: sete r13b
    r13 = t63;

    // 0x141c5a38e: and r13d, edx
    r13 = t64;

    // 0x141c5a399: seta r10b
    r10 = t65;

    // 0x141c5a39d: or r10d, r13d
    r10 = t66;

    // 0x141c5a3a2: mov esi, r10d
    rsi = t66;

    // 0x141c5a3a5: adc esi, r14d
    rsi = t67;

    // 0x141c5a3a8: mov r15, r14
    r15 = v3584;

    // 0x141c5a3ab: shl rsi, 0x2e
    rsi = t68;

    // 0x141c5a3b9: and rdi, rax
    rdi = t69;

    // 0x141c5a3c3: sub rdi, r12
    rdi = t70;

    // 0x141c5a3c6: add rdi, rsi
    rdi = t71;

    // 0x141c5a3c9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x141c5a3d0: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x141c5a3da: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x141c5a3e5: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x141c5a3f0: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x141c5a3fe: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x141c5a40c: mov rax, qword ptr [rcx + 0xf0]
    rax = v2406;

    // 0x141c5a41a: mov r14, qword ptr [rcx + 0x120]
    r14 = v2057;

    // 0x141c5a421: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x141c5a42c: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x141c5a437: mov rax, qword ptr [rbp - 0x90]
    rax = v2911;

    // 0x141c5a43e: mov bl, byte ptr [rax + r12]
    rbx = t72;

    // 0x141c5a442: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2850;

    // 0x141c5a458: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2820;

    // 0x141c5a45f: mov r13, qword ptr [rbp - 0x48]
    r13 = v2865;

    // 0x141c5a477: mov rdi, rcx
    rdi = v3815;

    // 0x141c5a47f: lea eax, [r8 + rbx]
    rax = t73;

    // 0x141c5a488: and eax, ecx
    rax = t74;

    // 0x141c5a48e: setb cl
    rcx = t75;

    // 0x141c5a491: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3480;

    // 0x141c5a495: add edx, ecx
    rdx = t76;

    // 0x141c5a497: mov rbx, rdx
    rbx = v3897;

    // 0x141c5a49a: shl rbx, 0x17
    rbx = t77;

    // 0x141c5a49e: or rax, rbx
    rax = t78;

    // 0x141c5a4a9: sete bl
    rbx = t79;

    // 0x141c5a4ac: and ebx, ecx
    rbx = t80;

    // 0x141c5a4ae: lea ecx, [r10 + r15]
    rcx = t81;

    // 0x141c5a4bc: add ebx, ecx
    rbx = t82;

    // 0x141c5a4be: shl rbx, 0x2e
    rbx = t83;

    // 0x141c5a4cc: and rax, rdx
    rax = t84;

    // 0x141c5a4cf: sub rax, r12
    rax = t85;

    // 0x141c5a4d2: add rax, rbx
    rax = t86;

    // 0x141c5a4ee: mov rcx, rsi
    rcx = v3827;

    // 0x141c5a505: mov r12, qword ptr [rbp - 0x40]
    r12 = v3172;

    // 0x141c5a509: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x141c5a50d: lea r11d, [rdx + r12]
    r11 = t87;

    // 0x141c5a511: add r11d, 0xf0
    r11 = t88;

    // 0x141c5a51d: and r11d, esi
    r11 = t89;

    // 0x141c5a524: mov r13, qword ptr [rbp - 0x28]
    r13 = v3477;

    // 0x141c5a528: mov edx, r13d
    rdx = t53;

    // 0x141c5a52b: adc edx, r9d
    rdx = t90;

    // 0x141c5a52e: mov ebx, edx
    rbx = t90;

    // 0x141c5a530: shl rdx, 0x17
    rdx = t91;

    // 0x141c5a534: or r11, rdx
    r11 = t92;

    // 0x141c5a537: and ebx, esi
    rbx = t93;

    // 0x141c5a53c: mov edx, r10d
    rdx = t66;

    // 0x141c5a53f: adc edx, r15d
    rdx = t94;

    // 0x141c5a542: shl rdx, 0x2e
    rdx = t95;

    // 0x141c5a550: and r11, r15
    r11 = t96;

    // 0x141c5a55a: sub r11, rsi
    r11 = t97;

    // 0x141c5a55d: add r11, rdx
    r11 = t98;

    // 0x141c5a580: mov r15, qword ptr [rbp - 0x48]
    r15 = v2865;

    // 0x141c5a598: mov rbx, rdi
    rbx = v3860;

    // 0x141c5a5a0: add r8d, eax
    r8 = t99;

    // 0x141c5a5a8: and r8d, ecx
    r8 = t100;

    // 0x141c5a5b0: setb dl
    rdx = t101;

    // 0x141c5a5b3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3480;

    // 0x141c5a5b7: add edi, edx
    rdi = t102;

    // 0x141c5a5b9: mov rax, rdi
    rax = v4271;

    // 0x141c5a5bc: shl rax, 0x17
    rax = t103;

    // 0x141c5a5c0: or r8, rax
    r8 = t104;

    // 0x141c5a5cb: sete al
    rax = t105;

    // 0x141c5a5ce: and eax, edx
    rax = t106;

    // 0x141c5a5d0: add eax, dword ptr [rbp - 0x94]
    rax = t107;

    // 0x141c5a5d6: shl rax, 0x2e
    rax = t108;

    // 0x141c5a5e4: and r8, rcx
    r8 = t109;

    // 0x141c5a5e7: sub r8, rsi
    r8 = t110;

    // 0x141c5a5ea: add r8, rax
    r8 = t111;

    // 0x141c5a603: mov r8, qword ptr [rbp - 0x50]
    r8 = v2820;

    // 0x141c5a60a: mov r11, r15
    r11 = v4204;

    // 0x141c5a621: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x141c5a625: add ecx, r12d
    rcx = t112;

    // 0x141c5a628: add ecx, 0xe8
    rcx = t113;

    // 0x141c5a634: and ecx, r12d
    rcx = t114;

    // 0x141c5a637: mov r15d, dword ptr [rbp - 0x10]
    r15 = t29;

    // 0x141c5a63e: mov edx, r13d
    rdx = t53;

    // 0x141c5a641: adc edx, r9d
    rdx = t115;

    // 0x141c5a644: mov edi, edx
    rdi = t115;

    // 0x141c5a646: shl rdx, 0x17
    rdx = t116;

    // 0x141c5a64a: or rcx, rdx
    rcx = t117;

    // 0x141c5a64d: and edi, r12d
    rdi = t118;

    // 0x141c5a653: mov edx, r10d
    rdx = t66;

    // 0x141c5a656: adc edx, dword ptr [rbp - 0x30]
    rdx = t119;

    // 0x141c5a659: shl rdx, 0x2e
    rdx = t120;

    // 0x141c5a667: and rcx, r13
    rcx = t121;

    // 0x141c5a66a: sub rcx, rsi
    rcx = t122;

    // 0x141c5a66d: add rcx, rdx
    rcx = t123;

    // 0x141c5a670: mov rax, qword ptr [rax + rsi]
    rax = v4360;

    // 0x141c5a69d: mov rdi, qword ptr [rcx + rsi]
    rdi = v4538;

    // 0x141c5a6af: mov rdx, rdi
    rdx = v4586;

    // 0x141c5a6b2: mov r11, rdi
    r11 = v4586;

    // 0x141c5a6cd: or rax, rdx
    rax = v4601;

    // 0x141c5a6d3: mov rdx, r11
    rdx = v4610;

    // 0x141c5a6e9: add rax, rdx
    rax = v4717;

    // 0x141c5a6ec: mov r11, qword ptr [rbp - 0x18]
    r11 = v2792;

    // 0x141c5a6f0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3172;

    // 0x141c5a6f4: add ecx, r11d
    rcx = t124;

    // 0x141c5a6f7: add ecx, 0xf1
    rcx = t125;

    // 0x141c5a706: and ecx, edi
    rcx = t126;

    // 0x141c5a70b: adc r9d, dword ptr [rbp - 0x28]
    r9 = t127;

    // 0x141c5a70f: mov edx, r9d
    rdx = t127;

    // 0x141c5a712: shl r9, 0x17
    r9 = t128;

    // 0x141c5a716: or rcx, r9
    rcx = t129;

    // 0x141c5a719: and edx, edi
    rdx = t130;

    // 0x141c5a71e: adc r10d, dword ptr [rbp - 0x30]
    r10 = t131;

    // 0x141c5a722: shl r10, 0x2e
    r10 = t132;

    // 0x141c5a726: and rcx, r13
    rcx = t133;

    // 0x141c5a729: sub rcx, rsi
    rcx = t134;

    // 0x141c5a72c: add rcx, r10
    rcx = t135;

    // 0x141c5a75d: mov rdi, rcx
    rdi = v4904;

    // 0x141c5a792: lea ecx, [r11 + 0xd0]
    rcx = t136;

    // 0x141c5a7af: mov r10, qword ptr [rbp - 0x70]
    r10 = v2807;

    // 0x141c5a7bc: sub rsi, rax
    rsi = v4998;

    // 0x141c5a7c9: and ecx, r11d
    rcx = t137;

    // 0x141c5a7cf: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3248;

    // 0x141c5a7d6: adc r8d, 0
    r8 = t138;

    // 0x141c5a7da: mov edx, r8d
    rdx = t138;

    // 0x141c5a7dd: shl r8, 0x17
    r8 = t139;

    // 0x141c5a7e1: or rcx, r8
    rcx = t140;

    // 0x141c5a7e4: and edx, r11d
    rdx = t141;

    // 0x141c5a7ea: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3557;

    // 0x141c5a7f1: adc edx, 0
    rdx = t142;

    // 0x141c5a7f4: and rcx, r13
    rcx = t143;

    // 0x141c5a7f7: add rcx, rdi
    rcx = t144;

    // 0x141c5a7fa: shl rdx, 0x2e
    rdx = t145;

    // 0x141c5a7fe: add rcx, rdx
    rcx = t146;

    // 0x141c5a801: sub rcx, r9
    rcx = t147;

    // 0x141c5a807: sub rcx, rax
    rcx = v5120;

    // 0x141c5a80a: add r9, rax
    r9 = v5128;

    // 0x141c5a80d: sub rcx, rsi
    rcx = v5136;

    // 0x141c5a810: add r9, rsi
    r9 = v5144;

    // 0x141c5a817: add r9, rcx
    r9 = v5160;

    // 0x141c5a81e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3770;

    // 0x141c5a825: mov rax, rdx
    rax = v5191;

    // 0x141c5a830: mov r13, r14
    r13 = v3783;

    // 0x141c5a833: shr r13, 0x21
    r13 = t148;

    // 0x141c5a83b: add r13, rax
    r13 = v5202;

    // 0x141c5a848: mov rcx, rdx
    rcx = v5191;

    // 0x141c5a84b: mov r9, rdx
    r9 = v5191;

    // 0x141c5a851: and rax, r14
    rax = t149;

    // 0x141c5a857: mov rcx, r13
    rcx = v5219;

    // 0x141c5a862: add rcx, rax
    rcx = v5247;

    // 0x141c5a868: mov rdx, rcx
    rdx = v5268;

    // 0x141c5a86b: mov r12, qword ptr [rbp - 0x58]
    r12 = v3785;

    // 0x141c5a872: add rdx, rdx
    rdx = v5288;

    // 0x141c5a875: lea rax, [rcx + r12]
    rax = v5286;

    // 0x141c5a879: mov rdi, rax
    rdi = v5303;

    // 0x141c5a87c: sub rax, rdx
    rax = v5303;

    // 0x141c5a883: mov rdx, rcx
    rdx = v5268;

    // 0x141c5a891: mov rdx, r12
    rdx = v5286;

    // 0x141c5a894: shr rdx, 0x22
    rdx = t150;

    // 0x141c5a898: mov r8, rcx
    r8 = v5268;

    // 0x141c5a8ae: and rdi, rdx
    rdi = t151;

    // 0x141c5a8b1: mov r10, r12
    r10 = v5286;

    // 0x141c5a8b4: shr r10, 0x23
    r10 = t152;

    // 0x141c5a8bb: adc r13d, r10d
    r13 = t153;

    // 0x141c5a8be: and rax, rdx
    rax = t154;

    // 0x141c5a8c4: sbb r13d, ecx
    r13 = t153;

    // 0x141c5a8c7: shl r13, 0x23
    r13 = t155;

    // 0x141c5a8cb: or r13, rax
    r13 = t156;

    // 0x141c5a8ce: mov rcx, r9
    rcx = v5231;

    // 0x141c5a8d9: mov rax, r14
    rax = v3783;

    // 0x141c5a8dc: shr r14, 0x23
    r14 = t157;

    // 0x141c5a8e4: add r14, rcx
    r14 = v5458;

    // 0x141c5a8e7: mov edi, r12d
    rdi = t158;

    // 0x141c5a8ef: and edi, ecx
    rdi = t159;

    // 0x141c5a8f1: and rax, rdx
    rax = t160;

    // 0x141c5a8fa: mov rcx, r14
    rcx = v5475;

    // 0x141c5a905: add rcx, rax
    rcx = v5510;

    // 0x141c5a912: lea eax, [rcx + r12]
    rax = t161;

    // 0x141c5a916: mov r11d, eax
    r11 = t161;

    // 0x141c5a919: sub eax, edx
    rax = t161;

    // 0x141c5a91b: mov r8, r12
    r8 = v5286;

    // 0x141c5a91e: shr r8, 0x15
    r8 = t162;

    // 0x141c5a922: mov rdx, rcx
    rdx = v5531;

    // 0x141c5a935: and r11d, ebx
    r11 = t163;

    // 0x141c5a938: and eax, ebx
    rax = t164;

    // 0x141c5a93a: mov r10, r12
    r10 = v5286;

    // 0x141c5a93d: shr r10, 0x16
    r10 = t165;

    // 0x141c5a941: mov r8, rcx
    r8 = v5531;

    // 0x141c5a948: lea r15d, [r8 + r10]
    r15 = t166;

    // 0x141c5a94c: and r10d, ebx
    r10 = t167;

    // 0x141c5a966: add r15d, ebx
    r15 = t166;

    // 0x141c5a969: mov r11d, r15d
    r11 = t166;

    // 0x141c5a96c: and r11d, r9d
    r11 = t168;

    // 0x141c5a96f: sub r15d, edx
    r15 = t166;

    // 0x141c5a972: sub r15d, edi
    r15 = t166;

    // 0x141c5a975: and r9d, r15d
    r9 = t169;

    // 0x141c5a978: shl r15, 0x16
    r15 = t170;

    // 0x141c5a97c: or rax, r15
    rax = t171;

    // 0x141c5a97f: mov r15, rcx
    r15 = v5531;

    // 0x141c5a98d: mov r15, r12
    r15 = v5286;

    // 0x141c5a990: shr r15, 0x2b
    r15 = t172;

    // 0x141c5a99b: shr r12, 0x2c
    r12 = t173;

    // 0x141c5a9a5: seta r15b
    r15 = t174;

    // 0x141c5a9bd: or r10d, r15d
    r10 = t175;

    // 0x141c5a9e2: add r14d, r12d
    r14 = t176;

    // 0x141c5a9e5: add r14d, r10d
    r14 = t177;

    // 0x141c5a9e8: sub r14d, r8d
    r14 = t177;

    // 0x141c5a9f5: and rcx, rax
    rcx = t178;

    // 0x141c5a9f8: shl r14, 0x2c
    r14 = t179;

    // 0x141c5a9fc: or rcx, r14
    rcx = t180;

    // 0x141c5a9ff: mov rax, rcx
    rax = v5970;

    // 0x141c5aa06: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2950;

    // 0x141c5aa0a: lea r8d, [rdx + 1]
    r8 = t181;

    // 0x141c5aa13: and r8d, ecx
    r8 = t182;

    // 0x141c5aa16: sub rax, r13
    rax = t183;

    // 0x141c5aa19: mov r12, qword ptr [rbp - 8]
    r12 = v4904;

    // 0x141c5aa21: mov rcx, rdx
    rcx = v5990;

    // 0x141c5aa24: mov rdi, rdx
    rdi = v5990;

    // 0x141c5aa27: shr rcx, 0x17
    rcx = t184;

    // 0x141c5aa30: sete dl
    rdx = t185;

    // 0x141c5aa33: add ecx, edx
    rcx = t186;

    // 0x141c5aa35: mov rsi, rcx
    rsi = v6047;

    // 0x141c5aa38: shl rsi, 0x17
    rsi = t187;

    // 0x141c5aa3c: or r8, rsi
    r8 = t188;

    // 0x141c5aa3f: shr rdi, 0x2e
    rdi = t189;

    // 0x141c5aa4b: sete sil
    rsi = t190;

    // 0x141c5aa4f: and esi, edx
    rsi = t191;

    // 0x141c5aa51: add esi, edi
    rsi = t192;

    // 0x141c5aa5d: and r8, rcx
    r8 = t193;

    // 0x141c5aa60: shl rsi, 0x2e
    rsi = t194;

    // 0x141c5aa64: or r8, rsi
    r8 = t195;

    // 0x141c5aa6b: sub r8, r13
    r8 = t196;

    // 0x141c5aa6e: sub r8, rax
    r8 = v6145;

    // 0x141c5aa71: add rax, r13
    rax = v5442;

    // 0x141c5aa83: mov r13, qword ptr [rbp - 0x78]
    r13 = v3798;

    // 0x141c5aa87: mov rdi, r13
    rdi = v6175;

    // 0x141c5aa8a: xor rdi, rsi
    rdi = t197;

    // 0x141c5aa8d: imul rdi, rsi
    rdi = t198;

    // 0x141c5aa91: mov rcx, rdi
    rcx = v6186;

    // 0x141c5aa94: shr rcx, 0x3c
    rcx = t199;

    // 0x141c5aa98: mov rdx, rdi
    rdx = v6186;

    // 0x141c5aa9b: shr rdx, 0x20
    rdx = t200;

    // 0x141c5aa9f: shr rdx, cl
    rdx = t201;

    // 0x141c5aaa2: add r8, rax
    r8 = v6161;

    // 0x141c5aaa9: xor rdx, rdi
    rdx = t202;

    // 0x141c5aaac: imul rdx, rsi
    rdx = t203;

    // 0x141c5aaba: mov rsi, r13
    rsi = v6175;

    // 0x141c5aabd: xor rsi, rax
    rsi = t204;

    // 0x141c5aac0: imul rsi, rax
    rsi = t205;

    // 0x141c5aac4: mov rcx, rsi
    rcx = v6256;

    // 0x141c5aac7: shr rcx, 0x3c
    rcx = t206;

    // 0x141c5aacb: mov rdi, rsi
    rdi = v6256;

    // 0x141c5aace: shr rdi, 0x20
    rdi = t207;

    // 0x141c5aad2: shr rdi, cl
    rdi = t208;

    // 0x141c5aad5: xor rdi, rsi
    rdi = t209;

    // 0x141c5aad8: mov r9, rdi
    r9 = v6285;

    // 0x141c5aae5: mov r8, r13
    r8 = v6175;

    // 0x141c5aae8: xor r8, rdi
    r8 = t210;

    // 0x141c5aaeb: imul r8, rdi
    r8 = t211;

    // 0x141c5aaef: mov rcx, r8
    rcx = v6305;

    // 0x141c5aaf2: shr rcx, 0x3c
    rcx = t212;

    // 0x141c5aaf6: mov rsi, r8
    rsi = v6305;

    // 0x141c5aaf9: shr rsi, 0x20
    rsi = t213;

    // 0x141c5aafd: shr rsi, cl
    rsi = t214;

    // 0x141c5ab00: imul r9, rax
    r9 = t215;

    // 0x141c5ab04: xor rsi, r8
    rsi = t216;

    // 0x141c5ab07: imul rsi, rdi
    rsi = t217;

    // 0x141c5ab0b: xor rsi, rdx
    rsi = t218;

    // 0x141c5ab18: mov rdi, r13
    rdi = v6175;

    // 0x141c5ab1b: xor rdi, rax
    rdi = t219;

    // 0x141c5ab1e: imul rdi, rax
    rdi = t220;

    // 0x141c5ab22: mov rcx, rdi
    rcx = v6367;

    // 0x141c5ab25: shr rcx, 0x3c
    rcx = t221;

    // 0x141c5ab29: mov r8, rdi
    r8 = v6367;

    // 0x141c5ab2c: shr r8, 0x20
    r8 = t222;

    // 0x141c5ab30: shr r8, cl
    r8 = t223;

    // 0x141c5ab3d: xor rcx, rsi
    rcx = t224;

    // 0x141c5ab40: xor r8, rdi
    r8 = t225;

    // 0x141c5ab43: imul r8, rax
    r8 = t226;

    // 0x141c5ab47: xor r8, rdx
    r8 = t227;

    // 0x141c5ab54: xor rdi, r8
    rdi = t228;

    // 0x141c5ab57: xor r9, rdx
    r9 = t229;

    // 0x141c5ab68: add rax, r9
    rax = t230;

    // 0x141c5ab6d: or rdi, rcx
    rdi = t231;

    // 0x141c5ab70: sete sil
    rsi = t232;

    // 0x141c5ab7e: xor r13, r10
    r13 = t233;

    // 0x141c5ab81: imul r13, r10
    r13 = t234;

    // 0x141c5ab85: mov rcx, r13
    rcx = v6485;

    // 0x141c5ab88: shr rcx, 0x3c
    rcx = t235;

    // 0x141c5ab8c: mov rdi, r13
    rdi = v6485;

    // 0x141c5ab8f: shr rdi, 0x20
    rdi = t236;

    // 0x141c5ab93: shr rdi, cl
    rdi = t237;

    // 0x141c5ab96: xor rdi, r13
    rdi = t238;

    // 0x141c5ab99: imul rdi, r10
    rdi = t239;

    // 0x141c5ab9d: xor rdi, rdx
    rdi = t240;

    // 0x141c5abaf: sete dl
    rdx = t241;

    // 0x141c5abb2: mov r11, rdx
    r11 = v6549;

    // 0x141c5abbf: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2794;

    // 0x141c5abc6: mov r8, r9
    r8 = v6555;

    // 0x141c5abc9: xor r8, rdx
    r8 = t242;

    // 0x141c5abcc: imul r8, rdx
    r8 = t243;

    // 0x141c5abd0: mov rcx, r8
    rcx = v6566;

    // 0x141c5abd3: shr rcx, 0x3c
    rcx = t244;

    // 0x141c5abd7: mov rdi, r8
    rdi = v6566;

    // 0x141c5abda: shr rdi, 0x20
    rdi = t245;

    // 0x141c5abde: shr rdi, cl
    rdi = t246;

    // 0x141c5abe1: and r11d, esi
    r11 = t247;

    // 0x141c5abe8: xor rdi, r8
    rdi = t248;

    // 0x141c5abeb: imul rdi, rdx
    rdi = t249;

    // 0x141c5abf9: mov r8, r9
    r8 = v6555;

    // 0x141c5abfc: xor r8, rsi
    r8 = t250;

    // 0x141c5abff: imul r8, rsi
    r8 = t251;

    // 0x141c5ac03: mov rcx, r8
    rcx = v6636;

    // 0x141c5ac06: shr rcx, 0x3c
    rcx = t252;

    // 0x141c5ac0a: mov rdx, r8
    rdx = v6636;

    // 0x141c5ac0d: shr rdx, 0x20
    rdx = t253;

    // 0x141c5ac11: shr rdx, cl
    rdx = t254;

    // 0x141c5ac14: xor rdx, r8
    rdx = t255;

    // 0x141c5ac17: imul rdx, rsi
    rdx = t256;

    // 0x141c5ac1b: xor rdi, rdx
    rdi = t257;

    // 0x141c5ac28: xor rsi, rdi
    rsi = t258;

    // 0x141c5ac35: mov rbx, r9
    rbx = v6555;

    // 0x141c5ac38: xor rbx, r8
    rbx = t259;

    // 0x141c5ac3b: imul rbx, r8
    rbx = t260;

    // 0x141c5ac3f: mov rcx, rbx
    rcx = v6703;

    // 0x141c5ac42: shr rcx, 0x3c
    rcx = t261;

    // 0x141c5ac46: mov rdi, rbx
    rdi = v6703;

    // 0x141c5ac49: shr rdi, 0x20
    rdi = t262;

    // 0x141c5ac4d: shr rdi, cl
    rdi = t263;

    // 0x141c5ac50: xor rdi, rbx
    rdi = t264;

    // 0x141c5ac53: imul rdi, r8
    rdi = t265;

    // 0x141c5ac57: xor rdi, rdx
    rdi = t266;

    // 0x141c5ac64: mov rbx, r9
    rbx = v6555;

    // 0x141c5ac67: mov r13, r9
    r13 = v6555;

    // 0x141c5ac6a: xor rbx, r8
    rbx = t267;

    // 0x141c5ac6d: imul rbx, r8
    rbx = t268;

    // 0x141c5ac71: mov rcx, rbx
    rcx = v6763;

    // 0x141c5ac74: shr rcx, 0x3c
    rcx = t269;

    // 0x141c5ac78: mov r15, rbx
    r15 = v6763;

    // 0x141c5ac7b: shr r15, 0x20
    r15 = t270;

    // 0x141c5ac7f: shr r15, cl
    r15 = t271;

    // 0x141c5ac8c: xor rcx, rdi
    rcx = t272;

    // 0x141c5ac8f: or rcx, rsi
    rcx = t273;

    // 0x141c5ac92: xor r15, rbx
    r15 = t274;

    // 0x141c5ac95: imul r15, r8
    r15 = t275;

    // 0x141c5ac99: xor r15, rdx
    r15 = t276;

    // 0x141c5aca6: xor rdi, r15
    rdi = t277;

    // 0x141c5aca9: imul rax, r11
    rax = t278;

    // 0x141c5acad: mov r11, qword ptr [rbp - 0x50]
    r11 = v2820;

    // 0x141c5acb4: mov r9, r12
    r9 = v6013;

    // 0x141c5acc8: sub rsi, rax
    rsi = t279;

    // 0x141c5acd2: or rdi, rcx
    rdi = t280;

    // 0x141c5acd5: sete r8b
    r8 = t281;

    // 0x141c5acd9: mov r14, r8
    r14 = v6891;

    // 0x141c5ace6: mov r8, r13
    r8 = v6754;

    // 0x141c5ace9: xor r8, rdi
    r8 = t282;

    // 0x141c5acec: imul r8, rdi
    r8 = t283;

    // 0x141c5acf0: mov rcx, r8
    rcx = v6906;

    // 0x141c5acf3: shr rcx, 0x3c
    rcx = t284;

    // 0x141c5acf7: mov rbx, r8
    rbx = v6906;

    // 0x141c5acfa: shr rbx, 0x20
    rbx = t285;

    // 0x141c5acfe: shr rbx, cl
    rbx = t286;

    // 0x141c5ad08: xor rbx, r8
    rbx = t287;

    // 0x141c5ad0b: imul rbx, rdi
    rbx = t288;

    // 0x141c5ad0f: xor rbx, rdx
    rbx = t289;

    // 0x141c5ad12: add rsi, rax
    rsi = v6835;

    // 0x141c5ad15: sub rbx, rsi
    rbx = t290;

    // 0x141c5ad22: add r8, rbx
    r8 = t291;

    // 0x141c5ad2f: mov r9, qword ptr [rbp - 0x88]
    r9 = v3731;

    // 0x141c5ad36: mov rdi, r9
    rdi = v6999;

    // 0x141c5ad39: xor rdi, rax
    rdi = t292;

    // 0x141c5ad3c: imul rdi, rax
    rdi = t293;

    // 0x141c5ad40: mov rcx, rdi
    rcx = v7010;

    // 0x141c5ad43: shr rcx, 0x3c
    rcx = t294;

    // 0x141c5ad47: mov rdx, rdi
    rdx = v7010;

    // 0x141c5ad4a: shr rdx, 0x20
    rdx = t295;

    // 0x141c5ad4e: shr rdx, cl
    rdx = t296;

    // 0x141c5ad55: add r8, rsi
    r8 = v6971;

    // 0x141c5ad58: mov r14, r8
    r14 = v7043;

    // 0x141c5ad5b: xor rdx, rdi
    rdx = t297;

    // 0x141c5ad5e: imul rdx, rax
    rdx = t298;

    // 0x141c5ad6c: mov rdi, r9
    rdi = v6999;

    // 0x141c5ad6f: xor rdi, rsi
    rdi = t299;

    // 0x141c5ad72: imul rdi, rsi
    rdi = t300;

    // 0x141c5ad76: mov rcx, rdi
    rcx = v7075;

    // 0x141c5ad79: shr rcx, 0x3c
    rcx = t301;

    // 0x141c5ad7d: mov rax, rdi
    rax = v7075;

    // 0x141c5ad80: shr rax, 0x20
    rax = t302;

    // 0x141c5ad84: shr rax, cl
    rax = t303;

    // 0x141c5ad87: xor rax, rdi
    rax = t304;

    // 0x141c5ad8a: imul rax, rsi
    rax = t305;

    // 0x141c5ad8e: xor rdx, rax
    rdx = t306;

    // 0x141c5ad9b: mov rdi, r9
    rdi = v6999;

    // 0x141c5ad9e: xor rdi, rsi
    rdi = t307;

    // 0x141c5ada1: imul rdi, rsi
    rdi = t308;

    // 0x141c5ada5: mov rcx, rdi
    rcx = v7133;

    // 0x141c5ada8: shr rcx, 0x3c
    rcx = t309;

    // 0x141c5adac: mov r8, rdi
    r8 = v7133;

    // 0x141c5adaf: shr r8, 0x20
    r8 = t310;

    // 0x141c5adb3: shr r8, cl
    r8 = t311;

    // 0x141c5adc0: xor rcx, rdx
    rcx = t312;

    // 0x141c5adc3: xor r8, rdi
    r8 = t313;

    // 0x141c5adc6: imul r8, rsi
    r8 = t314;

    // 0x141c5adca: xor r8, rax
    r8 = t315;

    // 0x141c5add7: xor rdx, r8
    rdx = t316;

    // 0x141c5adda: or rdx, rcx
    rdx = t317;

    // 0x141c5ade7: mov rdi, r9
    rdi = v6999;

    // 0x141c5adea: xor rdi, rsi
    rdi = t318;

    // 0x141c5aded: imul rdi, rsi
    rdi = t319;

    // 0x141c5adf1: mov rcx, rdi
    rcx = v7216;

    // 0x141c5adf4: shr rcx, 0x3c
    rcx = t320;

    // 0x141c5adf8: mov r8, rdi
    r8 = v7216;

    // 0x141c5adfb: shr r8, 0x20
    r8 = t321;

    // 0x141c5adff: shr r8, cl
    r8 = t322;

    // 0x141c5ae02: xor r8, rdi
    r8 = t323;

    // 0x141c5ae05: imul r8, rsi
    r8 = t324;

    // 0x141c5ae09: xor r8, rax
    r8 = t325;

    // 0x141c5ae16: xor rcx, r8
    rcx = t326;

    // 0x141c5ae19: mov r8, qword ptr [rbp - 0x10]
    r8 = v4965;

    // 0x141c5ae20: mov rdi, r11
    rdi = v6839;

    // 0x141c5ae30: sub r15, r14
    r15 = t327;

    // 0x141c5ae40: or rcx, rdx
    rcx = t328;

    // 0x141c5ae43: sete sil
    rsi = t329;

    // 0x141c5ae47: mov r11, rsi
    r11 = v7326;

    // 0x141c5ae54: mov rsi, r9
    rsi = v6999;

    // 0x141c5ae57: xor rsi, rdx
    rsi = t330;

    // 0x141c5ae5a: imul rsi, rdx
    rsi = t331;

    // 0x141c5ae5e: mov rcx, rsi
    rcx = v7341;

    // 0x141c5ae61: shr rcx, 0x3c
    rcx = t332;

    // 0x141c5ae65: mov r9, rsi
    r9 = v7341;

    // 0x141c5ae68: shr r9, 0x20
    r9 = t333;

    // 0x141c5ae6c: shr r9, cl
    r9 = t334;

    // 0x141c5ae72: mov r8, r11
    r8 = v7370;

    // 0x141c5ae79: xor r9, rsi
    r9 = t335;

    // 0x141c5ae7c: imul r9, rdx
    r9 = t336;

    // 0x141c5ae80: xor r9, rax
    r9 = t337;

    // 0x141c5ae8a: mov rdx, r9
    rdx = v7401;

    // 0x141c5ae8d: sub rdx, r14
    rdx = t338;

    // 0x141c5ae90: mov r12, r14
    r12 = v7051;

    // 0x141c5ae97: sub rdx, r15
    rdx = v7421;

    // 0x141c5aea4: mov r14, qword ptr [rbp - 0x90]
    r14 = v4174;

    // 0x141c5aeab: mov rbx, r14
    rbx = v7452;

    // 0x141c5aeae: xor rbx, r9
    rbx = v7450;

    // 0x141c5aeb5: mov rcx, rbx
    rcx = v7463;

    // 0x141c5aebc: mov rsi, rbx
    rsi = v7463;

    // 0x141c5aed0: add r11, rdx
    r11 = t339;

    // 0x141c5aed3: mov rax, r14
    rax = v7452;

    // 0x141c5aed6: xor rax, r10
    rax = v6476;

    // 0x141c5aedd: mov rcx, rax
    rcx = v7511;

    // 0x141c5aee4: mov rdx, rax
    rdx = v7511;

    // 0x141c5af16: mov rdx, r14
    rdx = v7452;

    // 0x141c5af19: xor rdx, rax
    rdx = v7578;

    // 0x141c5af20: mov rcx, rdx
    rcx = v7589;

    // 0x141c5af27: mov r9, rdx
    r9 = v7589;

    // 0x141c5af4f: mov r10, qword ptr [rbp - 0x20]
    r10 = v2850;

    // 0x141c5af5a: add rdi, r12
    rdi = v7429;

    // 0x141c5af67: sub r8, rdi
    r8 = t340;

    // 0x141c5af86: mov rdx, r14
    rdx = v7452;

    // 0x141c5af89: xor rdx, r9
    rdx = v7706;

    // 0x141c5af90: mov rcx, rdx
    rcx = v7717;

    // 0x141c5af97: mov rax, rdx
    rax = v7717;

    // 0x141c5afab: mov r13, qword ptr [rbp - 0x38]
    r13 = v5172;

    // 0x141c5afaf: mov r12, qword ptr [rbp - 0x70]
    r12 = v6215;

    // 0x141c5afe2: mov rdx, r14
    rdx = v7452;

    // 0x141c5afe5: xor rdx, rax
    rdx = v7807;

    // 0x141c5afec: mov rcx, rdx
    rcx = v7818;

    // 0x141c5aff3: mov r14, rdx
    r14 = v7818;

    // 0x141c5b00d: mov rax, r14
    rax = v7867;

    // 0x141c5b010: sub rax, qword ptr [rbp - 0x58]
    rax = t341;

    // 0x141c5b014: sub rax, r15
    rax = v7876;

    // 0x141c5b017: sub rax, r11
    rax = v7884;

    // 0x141c5b01a: sub rax, r8
    rax = v7892;

    // 0x141c5b027: add rdx, rax
    rdx = t342;

    // 0x141c5b02a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3705;

    // 0x141c5b031: add rdi, rcx
    rdi = t343;

    // 0x141c5b034: add rdi, r8
    rdi = v7920;

    // 0x141c5b041: add rax, rdi
    rax = t344;

    // 0x141c5b048: add rax, rdx
    rax = v7938;

    // 0x141c5b04b: mov r8, rax
    r8 = v7950;

    // 0x141c5b052: mov rax, qword ptr [rbp - 0x48]
    rax = v4586;

    // 0x141c5b05c: add rax, qword ptr [rbp - 0x40]
    rax = v4857;

    // 0x141c5b060: mov rdx, rax
    rdx = v7980;

    // 0x141c5b082: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6432;

    // 0x141c5b086: sub rsi, rcx
    rsi = t345;

    // 0x141c5b093: add rdx, rsi
    rdx = t346;

    // 0x141c5b096: mov rsi, qword ptr [rbp - 8]
    rsi = v7295;

    // 0x141c5b09a: or rsi, qword ptr [rbp - 0x10]
    rsi = v7370;

    // 0x141c5b0a6: add rdx, rcx
    rdx = v8013;

    // 0x141c5b0b3: sub rsi, rdx
    rsi = t347;

    // 0x141c5b0b6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7680;

    // 0x141c5b0be: sub r14, rdx
    r14 = t348;

    // 0x141c5b0c1: sub r14, rsi
    r14 = v8081;

    // 0x141c5b0ce: add r10, r14
    r10 = t349;

    // 0x141c5b0d5: mov r11, r9
    r11 = v7849;

    // 0x141c5b0d8: or r11, rcx
    r11 = v8075;

    // 0x141c5b0db: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3718;

    // 0x141c5b0e2: sub rax, rdi
    rax = t350;

    // 0x141c5b0e9: add rax, rdi
    rax = v8120;

    // 0x141c5b0ec: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x141c5b0fc: mov rax, qword ptr [rbp - 0xa8]
    rax = v2794;

    // 0x141c5b10d: imul rdi, rax
    rdi = t351;

    // 0x141c5b115: add rdi, rax
    rdi = v8166;

    // 0x141c5b12a: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3757;

    // 0x141c5b131: imul rax, rdi
    rax = t352;

    // 0x141c5b139: add rax, rdi
    rax = v8199;

    // 0x141c5b14e: mov r15, qword ptr [rbp - 0x18]
    r15 = v6596;

    // 0x141c5b152: imul rdi, r15
    rdi = t353;

    // 0x141c5b160: add rax, rdi
    rax = t354;

    // 0x141c5b163: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6845;

    // 0x141c5b16b: sub rdi, rax
    rdi = v8232;

    // 0x141c5b178: add r8, rdi
    r8 = t355;

    // 0x141c5b17b: mov r9, qword ptr [rbp - 0x68]
    r9 = v6935;

    // 0x141c5b183: or r9, rcx
    r9 = v8246;

    // 0x141c5b186: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3770;

    // 0x141c5b18d: mov r13, qword ptr [rbp - 0x28]
    r13 = v5442;

    // 0x141c5b191: sub r14, r13
    r14 = t356;

    // 0x141c5b194: mov rbx, r14
    rbx = v8287;

    // 0x141c5b197: imul rbx, r15
    rbx = t357;

    // 0x141c5b19b: add r13, rbx
    r13 = t358;

    // 0x141c5b19e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5970;

    // 0x141c5b1a2: sub rcx, r13
    rcx = t359;

    // 0x141c5b1a9: add rbx, rcx
    rbx = v8297;

    // 0x141c5b1ac: sub r14, rbx
    r14 = t360;

    // 0x141c5b1af: mov r9, qword ptr [rbp - 0x100]
    r9 = v3119;

    // 0x141c5b1b6: shl r9, 0x16
    r9 = t361;

    // 0x141c5b1ba: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2997;

    // 0x141c5b1c1: or rbx, r9
    rbx = t362;

    // 0x141c5b1ce: and r9, rbx
    r9 = t363;

    // 0x141c5b1d1: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3419;

    // 0x141c5b1d8: shl rbx, 0x2c
    rbx = t364;

    // 0x141c5b1dc: or r9, rbx
    r9 = t365;

    // 0x141c5b1e9: imul rbx, r9
    rbx = t366;

    // 0x141c5b1ed: mov r15, qword ptr [rbp - 8]
    r15 = v8035;

    // 0x141c5b1f5: sub rbx, r13
    rbx = t367;

    // 0x141c5b1f8: sub rbx, r14
    rbx = v8394;

    // 0x141c5b1fb: sub rbx, rcx
    rbx = v8402;

    // 0x141c5b1fe: add rcx, r13
    rcx = v8301;

    // 0x141c5b201: add rcx, r14
    rcx = v8418;

    // 0x141c5b208: add rcx, rbx
    rcx = v8426;

    // 0x141c5b213: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3705;

    // 0x141c5b21a: add rdx, r9
    rdx = t368;

    // 0x141c5b21d: add rdx, rsi
    rdx = v8459;

    // 0x141c5b22a: add rsi, rdx
    rsi = t369;

    // 0x141c5b22d: add rsi, r10
    rsi = v8477;

    // 0x141c5b242: add rdx, qword ptr [rbp - 0x88]
    rdx = t370;

    // 0x141c5b24e: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3744;

    // 0x141c5b265: add rsi, rdx
    rsi = v8530;

    // 0x141c5b27a: imul rdx, qword ptr [rbp - 0x18]
    rdx = t371;

    // 0x141c5b27f: sub rdi, r8
    rdi = v8252;

    // 0x141c5b28c: add rsi, rdi
    rsi = t372;

    // 0x141c5b293: sub rdi, rsi
    rdi = v8563;

    // 0x141c5b2a0: add r9, rdi
    r9 = t373;

    // 0x141c5b2a7: add rdx, r10
    rdx = t374;

    // 0x141c5b2aa: add rdx, rax
    rdx = v8607;

    // 0x141c5b2ad: add rdx, r8
    rdx = v8615;

    // 0x141c5b2b0: add rdx, rsi
    rdx = v8623;

    // 0x141c5b2b3: add rdx, r9
    rdx = v8631;

    // 0x141c5b2c0: add rax, rdx
    rax = t375;

    // 0x141c5b2c3: add rax, qword ptr [rbp - 0x20]
    rax = t376;

    // 0x141c5b2ce: pop rbp
    rbp = v2057;

    // 0x1403b4f96: mov rsp, r12
    rsp = v8142;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8134;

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
    rsi = v8178;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8209;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8438;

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

    // 0x1403b4fa6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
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
    *(uint8_t*)0x7fff001fee77 = t384;
    *(uint8_t*)0x7fff001fee76 = t385;
    *(uint8_t*)0x7fff001fee75 = t386;
    *(uint8_t*)0x7fff001fee74 = t387;
    *(uint8_t*)0x7fff001fee73 = t388;
    *(uint8_t*)0x7fff001fee72 = t389;
    *(uint8_t*)0x7fff001fee71 = t390;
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
    *(uint8_t*)0x7fff001fee97 = t391;
    *(uint8_t*)0x7fff001fee96 = t392;
    *(uint8_t*)0x7fff001fee95 = t393;
    *(uint8_t*)0x7fff001fee94 = t394;
    *(uint8_t*)0x7fff001fee93 = t395;
    *(uint8_t*)0x7fff001fee92 = t396;
    *(uint8_t*)0x7fff001fee91 = t397;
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
    *(uint8_t*)0x7fff001feecf = t398;
    *(uint8_t*)0x7fff001feece = t399;
    *(uint8_t*)0x7fff001feecd = t400;
    *(uint8_t*)0x7fff001feecc = t401;
    *(uint8_t*)0x7fff001feecb = t402;
    *(uint8_t*)0x7fff001feeca = t403;
    *(uint8_t*)0x7fff001feec9 = t404;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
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
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t419;
    *(uint8_t*)0x7fff001fef3e = t420;
    *(uint8_t*)0x7fff001fef3d = t421;
    *(uint8_t*)0x7fff001fef3c = t422;
    *(uint8_t*)0x7fff001fef3b = t423;
    *(uint8_t*)0x7fff001fef3a = t424;
    *(uint8_t*)0x7fff001fef39 = t425;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t426;
    *(uint8_t*)0x7fff001fef46 = t427;
    *(uint8_t*)0x7fff001fef45 = t428;
    *(uint8_t*)0x7fff001fef44 = t429;
    *(uint8_t*)0x7fff001fef43 = t430;
    *(uint8_t*)0x7fff001fef42 = t431;
    *(uint8_t*)0x7fff001fef41 = t432;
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
    *(uint8_t*)0x7fff001fef67 = t433;
    *(uint8_t*)0x7fff001fef66 = t434;
    *(uint8_t*)0x7fff001fef65 = t435;
    *(uint8_t*)0x7fff001fef64 = t436;
    *(uint8_t*)0x7fff001fef63 = t437;
    *(uint8_t*)0x7fff001fef62 = t438;
    *(uint8_t*)0x7fff001fef61 = t439;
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
    *(uint8_t*)0x7fff001fef97 = t440;
    *(uint8_t*)0x7fff001fef96 = t441;
    *(uint8_t*)0x7fff001fef95 = t442;
    *(uint8_t*)0x7fff001fef94 = t443;
    *(uint8_t*)0x7fff001fef93 = t444;
    *(uint8_t*)0x7fff001fef92 = t445;
    *(uint8_t*)0x7fff001fef91 = t446;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t447;
    *(uint8_t*)0x7fff001fef9e = t448;
    *(uint8_t*)0x7fff001fef9d = t449;
    *(uint8_t*)0x7fff001fef9c = t450;
    *(uint8_t*)0x7fff001fef9b = t451;
    *(uint8_t*)0x7fff001fef9a = t452;
    *(uint8_t*)0x7fff001fef99 = t453;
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
    *(uint8_t*)0x7fff001fefb7 = t454;
    *(uint8_t*)0x7fff001fefb6 = t455;
    *(uint8_t*)0x7fff001fefb5 = t456;
    *(uint8_t*)0x7fff001fefb4 = t457;
    *(uint8_t*)0x7fff001fefb3 = t458;
    *(uint8_t*)0x7fff001fefb2 = t459;
    *(uint8_t*)0x7fff001fefb1 = t460;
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

    // 0x1403d7a37: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14107e62a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14107e63b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c5a17a: push rbp
    *(uint8_t*)0x7fff001fee37 = t433;
    *(uint8_t*)0x7fff001fee36 = t434;
    *(uint8_t*)0x7fff001fee35 = t435;
    *(uint8_t*)0x7fff001fee34 = t436;
    *(uint8_t*)0x7fff001fee33 = t437;
    *(uint8_t*)0x7fff001fee32 = t438;
    *(uint8_t*)0x7fff001fee31 = t439;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c5a192: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t461;
    *(uint8_t*)0x7fff001fed8e = t462;
    *(uint8_t*)0x7fff001fed8d = t463;
    *(uint8_t*)0x7fff001fed8c = t464;
    *(uint8_t*)0x7fff001fed8b = t465;
    *(uint8_t*)0x7fff001fed8a = t466;
    *(uint8_t*)0x7fff001fed89 = t467;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x141c5a1a1: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x141c5a1ad: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x65;
    *(uint8_t*)0x7fff001fede6 = 0x1;
    *(uint8_t*)0x7fff001fede5 = 0x65;
    *(uint8_t*)0x7fff001fede4 = 0x47;
    *(uint8_t*)0x7fff001fede3 = 0x5c;
    *(uint8_t*)0x7fff001fede2 = 0xf5;
    *(uint8_t*)0x7fff001fede1 = 0x58;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x141c5a1bd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb452d1e2966a4b72;

    // 0x141c5a1c3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2850;

    // 0x141c5a1d1: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x141c5a1f6: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2911;

    // 0x141c5a202: mov ecx, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x141c5a205: and ecx, eax
    *(bytes<0>*)<sym> = t469;

    // 0x141c5a207: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t470;
    *(uint8_t*)0x7fff001fedca = t471;
    *(uint8_t*)0x7fff001fedc9 = t472;
    *(uint32_t*)0x7fff001fedc8 = v2931;

    // 0x141c5a221: mov eax, r10d
    *(bytes<0>*)<sym> = t473;

    // 0x141c5a224: and eax, esi
    *(bytes<0>*)<sym> = t474;

    // 0x141c5a226: shl eax, 5
    *(bytes<0>*)<sym> = t475;

    // 0x141c5a229: mov ecx, r10d
    *(bytes<0>*)<sym> = t473;

    // 0x141c5a22c: shl ecx, 5
    *(bytes<0>*)<sym> = t476;

    // 0x141c5a234: and ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x141c5a236: or ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x141c5a238: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t479;
    *(uint8_t*)0x7fff001fed3e = t480;
    *(uint8_t*)0x7fff001fed3d = t481;
    *(uint8_t*)0x7fff001fed3c = t482;
    *(uint8_t*)0x7fff001fed3b = t483;
    *(uint8_t*)0x7fff001fed3a = t484;
    *(uint8_t*)0x7fff001fed39 = t485;
    *(uint64_t*)0x7fff001fed38 = v2997;

    // 0x141c5a246: mov ebx, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x141c5a249: and ebx, esi
    *(bytes<0>*)<sym> = t487;

    // 0x141c5a24b: shl ebx, 5
    *(bytes<0>*)<sym> = t488;

    // 0x141c5a24e: mov edi, r10d
    *(bytes<0>*)<sym> = t473;

    // 0x141c5a254: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t489;
    *(uint8_t*)0x7fff001fedb6 = t490;
    *(uint8_t*)0x7fff001fedb5 = t491;
    *(uint8_t*)0x7fff001fedb4 = t492;
    *(uint8_t*)0x7fff001fedb3 = t493;
    *(uint8_t*)0x7fff001fedb2 = t494;
    *(uint8_t*)0x7fff001fedb1 = t495;
    *(uint64_t*)0x7fff001fedb0 = v2950;

    // 0x141c5a258: shr edi, 0x11
    *(bytes<0>*)<sym> = t496;

    // 0x141c5a25b: and edi, 0x1f
    *(bytes<0>*)<sym> = t497;

    // 0x141c5a25e: mov r10d, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x141c5a261: shl r10d, 5
    *(bytes<0>*)<sym> = t498;

    // 0x141c5a265: and r10d, edx
    *(bytes<0>*)<sym> = t499;

    // 0x141c5a268: or r10d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x141c5a26b: or edi, r10d
    *(bytes<0>*)<sym> = t501;

    // 0x141c5a26e: cmp ecx, eax
    *(bytes<0>*)<sym> = t502;

    // 0x141c5a270: adc edi, 0
    *(bytes<0>*)<sym> = t503;

    // 0x141c5a273: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t504;
    *(uint8_t*)0x7fff001fed36 = t505;
    *(uint8_t*)0x7fff001fed35 = t506;
    *(uint8_t*)0x7fff001fed34 = t507;
    *(uint8_t*)0x7fff001fed33 = t508;
    *(uint8_t*)0x7fff001fed32 = t509;
    *(uint8_t*)0x7fff001fed31 = t510;
    *(uint64_t*)0x7fff001fed30 = v3119;

    // 0x141c5a282: and r15d, eax
    *(bytes<0>*)<sym> = t511;

    // 0x141c5a285: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141c5a28f: shl r12d, 0x16
    *(bytes<0>*)<sym> = t512;

    // 0x141c5a293: or r12d, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x141c5a296: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t514;
    *(uint8_t*)0x7fff001fedf6 = t515;
    *(uint8_t*)0x7fff001fedf5 = t516;
    *(uint8_t*)0x7fff001fedf4 = t517;
    *(uint8_t*)0x7fff001fedf3 = t518;
    *(uint8_t*)0x7fff001fedf2 = t519;
    *(uint8_t*)0x7fff001fedf1 = t520;
    *(uint64_t*)0x7fff001fedf0 = v3172;

    // 0x141c5a29d: and r13d, 0x7fffe0
    *(bytes<0>*)<sym> = t521;

    // 0x141c5a2a4: lea r8d, [r12 + r11]
    *(bytes<0>*)<sym> = t522;

    // 0x141c5a2b0: and ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x141c5a2b2: lea edi, [r11 + r12]
    *(bytes<0>*)<sym> = t524;

    // 0x141c5a2b6: add edi, 0xd8
    *(bytes<0>*)<sym> = t525;

    // 0x141c5a2bc: and edi, edx
    *(bytes<0>*)<sym> = t526;

    // 0x141c5a2c1: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t527;
    *(uint8_t*)0x7fff001fee1e = t528;
    *(uint8_t*)0x7fff001fee1d = t529;
    *(uint8_t*)0x7fff001fee1c = t530;
    *(uint8_t*)0x7fff001fee1b = t531;
    *(uint8_t*)0x7fff001fee1a = t532;
    *(uint8_t*)0x7fff001fee19 = t533;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x141c5a2c9: mov eax, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x141c5a2cc: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t535;
    *(uint8_t*)0x7fff001fed66 = t536;
    *(uint8_t*)0x7fff001fed65 = t537;
    *(uint8_t*)0x7fff001fed64 = t538;
    *(uint8_t*)0x7fff001fed63 = t539;
    *(uint8_t*)0x7fff001fed62 = t540;
    *(uint8_t*)0x7fff001fed61 = t541;
    *(uint64_t*)0x7fff001fed60 = v3248;

    // 0x141c5a2d3: and eax, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141c5a2d5: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t543;
    *(uint8_t*)0x7fff001fedd2 = t544;
    *(uint8_t*)0x7fff001fedd1 = t545;
    *(uint32_t*)0x7fff001fedd0 = v3269;

    // 0x141c5a2da: cmp r13d, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x141c5a2dd: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
    *(uint32_t*)0x7fff001fee20 = v3207;

    // 0x141c5a2ea: and esi, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x141c5a2ed: shl esi, 5
    *(bytes<0>*)<sym> = t551;

    // 0x141c5a2f0: shr r9d, 0x11
    *(bytes<0>*)<sym> = t552;

    // 0x141c5a2f4: and r9d, 0x1f
    *(bytes<0>*)<sym> = t553;

    // 0x141c5a2f8: or r9d, esi
    *(bytes<0>*)<sym> = t554;

    // 0x141c5a2fb: shl r13d, 5
    *(bytes<0>*)<sym> = t555;

    // 0x141c5a304: and r13d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x141c5a307: or r13d, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x141c5a30d: shr esi, 1
    *(bytes<0>*)<sym> = t558;

    // 0x141c5a312: cmp ebx, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x141c5a319: cmp r15d, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x141c5a31c: adc r14d, r13d
    *(bytes<0>*)<sym> = t561;

    // 0x141c5a31f: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t562;
    *(uint8_t*)0x7fff001fed46 = t563;
    *(uint8_t*)0x7fff001fed45 = t564;
    *(uint8_t*)0x7fff001fed44 = t565;
    *(uint8_t*)0x7fff001fed43 = t566;
    *(uint8_t*)0x7fff001fed42 = t567;
    *(uint8_t*)0x7fff001fed41 = t568;
    *(uint64_t*)0x7fff001fed40 = v3419;

    // 0x141c5a329: shl r9d, 0x15
    *(bytes<0>*)<sym> = t569;

    // 0x141c5a32d: or r9d, esi
    *(bytes<0>*)<sym> = t570;

    // 0x141c5a330: and r14d, 0x3ffffc
    *(bytes<0>*)<sym> = t571;

    // 0x141c5a33f: and esi, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x141c5a341: lea r10d, [rdx + r12]
    *(bytes<0>*)<sym> = t573;

    // 0x141c5a345: lea eax, [r10 + r9]
    *(bytes<0>*)<sym> = t574;

    // 0x141c5a349: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t575;
    *(uint8_t*)0x7fff001fedfe = t576;
    *(uint8_t*)0x7fff001fedfd = t577;
    *(uint8_t*)0x7fff001fedfc = t578;
    *(uint8_t*)0x7fff001fedfb = t579;
    *(uint8_t*)0x7fff001fedfa = t580;
    *(uint8_t*)0x7fff001fedf9 = t581;
    *(uint64_t*)0x7fff001fedf8 = v3480;

    // 0x141c5a34d: and eax, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x141c5a355: cmp edi, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x141c5a35a: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t584;
    *(uint8_t*)0x7fff001fee0e = t585;
    *(uint8_t*)0x7fff001fee0d = t586;
    *(uint8_t*)0x7fff001fee0c = t587;
    *(uint8_t*)0x7fff001fee0b = t588;
    *(uint8_t*)0x7fff001fee0a = t589;
    *(uint8_t*)0x7fff001fee09 = t590;
    *(uint64_t*)0x7fff001fee08 = v3477;

    // 0x141c5a35e: adc r13d, r9d
    *(bytes<0>*)<sym> = t591;

    // 0x141c5a36b: and ebx, r12d
    *(bytes<0>*)<sym> = t592;

    // 0x141c5a372: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t593;
    *(uint8_t*)0x7fff001fed6e = t594;
    *(uint8_t*)0x7fff001fed6d = t595;
    *(uint8_t*)0x7fff001fed6c = t596;
    *(uint8_t*)0x7fff001fed6b = t597;
    *(uint8_t*)0x7fff001fed6a = t598;
    *(uint8_t*)0x7fff001fed69 = t599;
    *(uint64_t*)0x7fff001fed68 = v3557;

    // 0x141c5a379: shr r14d, 2
    *(bytes<0>*)<sym> = t600;

    // 0x141c5a37d: add r14d, r11d
    *(bytes<0>*)<sym> = t601;

    // 0x141c5a383: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t602;

    // 0x141c5a38e: and r13d, edx
    *(bytes<0>*)<sym> = t603;

    // 0x141c5a394: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t604;
    *(uint8_t*)0x7fff001fee2a = t605;
    *(uint8_t*)0x7fff001fee29 = t606;
    *(uint32_t*)0x7fff001fee28 = v3493;

    // 0x141c5a397: cmp esi, eax
    *(bytes<0>*)<sym> = t607;

    // 0x141c5a39d: or r10d, r13d
    *(bytes<0>*)<sym> = t608;

    // 0x141c5a3a0: cmp ebx, eax
    *(bytes<0>*)<sym> = t609;

    // 0x141c5a3a5: adc esi, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x141c5a3d3: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x26;
    *(uint8_t*)0x7fff001fed86 = 0x13;
    *(uint8_t*)0x7fff001fed85 = 0x8a;
    *(uint8_t*)0x7fff001fed84 = 0x87;
    *(uint8_t*)0x7fff001fed83 = 0xb7;
    *(uint8_t*)0x7fff001fed82 = 0xcf;
    *(uint8_t*)0x7fff001fed81 = 0x3c;
    *(uint64_t*)0x7fff001fed80 = v3705;

    // 0x141c5a3de: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t611;
    *(uint8_t*)0x7fff001fed5e = t612;
    *(uint8_t*)0x7fff001fed5d = t613;
    *(uint8_t*)0x7fff001fed5c = t614;
    *(uint8_t*)0x7fff001fed5b = t615;
    *(uint8_t*)0x7fff001fed5a = t616;
    *(uint8_t*)0x7fff001fed59 = t617;
    *(uint64_t*)0x7fff001fed58 = v3718;

    // 0x141c5a3e9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t618;
    *(uint8_t*)0x7fff001fedae = t619;
    *(uint8_t*)0x7fff001fedad = t620;
    *(uint8_t*)0x7fff001fedac = t621;
    *(uint8_t*)0x7fff001fedab = t622;
    *(uint8_t*)0x7fff001fedaa = t623;
    *(uint8_t*)0x7fff001feda9 = t624;
    *(uint64_t*)0x7fff001feda8 = v3731;

    // 0x141c5a3f7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3744;

    // 0x141c5a405: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t625;
    *(uint8_t*)0x7fff001fed56 = t626;
    *(uint8_t*)0x7fff001fed55 = t627;
    *(uint8_t*)0x7fff001fed54 = t628;
    *(uint8_t*)0x7fff001fed53 = t629;
    *(uint8_t*)0x7fff001fed52 = t630;
    *(uint8_t*)0x7fff001fed51 = t631;
    *(uint64_t*)0x7fff001fed50 = v3757;

    // 0x141c5a413: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3770;

    // 0x141c5a428: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t632;
    *(uint8_t*)0x7fff001fedde = t633;
    *(uint8_t*)0x7fff001feddd = t634;
    *(uint8_t*)0x7fff001feddc = t635;
    *(uint8_t*)0x7fff001feddb = t636;
    *(uint8_t*)0x7fff001fedda = t637;
    *(uint8_t*)0x7fff001fedd9 = t638;
    *(uint64_t*)0x7fff001fedd8 = v3785;

    // 0x141c5a433: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t639;
    *(uint8_t*)0x7fff001fedbe = t640;
    *(uint8_t*)0x7fff001fedbd = t641;
    *(uint8_t*)0x7fff001fedbc = t642;
    *(uint8_t*)0x7fff001fedbb = t643;
    *(uint8_t*)0x7fff001fedba = t644;
    *(uint8_t*)0x7fff001fedb9 = t645;
    *(uint64_t*)0x7fff001fedb8 = v3798;

    // 0x141c5a47f: lea eax, [r8 + rbx]
    *(bytes<0>*)<sym> = t646;

    // 0x141c5a488: and eax, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x141c5a48c: cmp eax, ebx
    *(bytes<0>*)<sym> = t648;

    // 0x141c5a495: add edx, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x141c5a4a3: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t650;

    // 0x141c5a4ac: and ebx, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x141c5a4ae: lea ecx, [r10 + r15]
    *(bytes<0>*)<sym> = t652;

    // 0x141c5a4b2: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = t653;
    *(uint8_t*)0x7fff001fed9e = t654;
    *(uint8_t*)0x7fff001fed9d = t655;
    *(uint8_t*)0x7fff001fed9c = t656;
    *(uint32_t*)0x7fff001fed9c = v3945;

    // 0x141c5a4b8: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t657;
    *(uint8_t*)0x7fff001fee06 = t658;
    *(uint8_t*)0x7fff001fee05 = t659;
    *(uint8_t*)0x7fff001fee04 = t660;
    *(uint8_t*)0x7fff001fee03 = t661;
    *(uint8_t*)0x7fff001fee02 = t662;
    *(uint8_t*)0x7fff001fee01 = t663;
    *(uint64_t*)0x7fff001fee00 = v3667;

    // 0x141c5a4bc: add ebx, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x141c5a50d: lea r11d, [rdx + r12]
    *(bytes<0>*)<sym> = t665;

    // 0x141c5a511: add r11d, 0xf0
    *(bytes<0>*)<sym> = t666;

    // 0x141c5a51d: and r11d, esi
    *(bytes<0>*)<sym> = t667;

    // 0x141c5a520: cmp r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t668;

    // 0x141c5a52b: adc edx, r9d
    *(bytes<0>*)<sym> = t669;

    // 0x141c5a537: and ebx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x141c5a539: cmp ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t671;

    // 0x141c5a53f: adc edx, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x141c5a564: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4174;

    // 0x141c5a5a0: add r8d, eax
    *(bytes<0>*)<sym> = t673;

    // 0x141c5a5a8: and r8d, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x141c5a5ad: cmp r8d, eax
    *(bytes<0>*)<sym> = t675;

    // 0x141c5a5b7: add edi, edx
    *(bytes<0>*)<sym> = t676;

    // 0x141c5a5c5: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t677;

    // 0x141c5a5ce: and eax, edx
    *(bytes<0>*)<sym> = t678;

    // 0x141c5a5d0: add eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t679;

    // 0x141c5a5f5: mov qword ptr [r8 + rsi], rax
    *(uint64_t*)0x7fff001fed70 = v4360;

    // 0x141c5a625: add ecx, r12d
    *(bytes<0>*)<sym> = t680;

    // 0x141c5a628: add ecx, 0xe8
    *(bytes<0>*)<sym> = t681;

    // 0x141c5a634: and ecx, r12d
    *(bytes<0>*)<sym> = t682;

    // 0x141c5a63b: cmp ecx, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x141c5a641: adc edx, r9d
    *(bytes<0>*)<sym> = t684;

    // 0x141c5a64d: and edi, r12d
    *(bytes<0>*)<sym> = t685;

    // 0x141c5a650: cmp edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t686;

    // 0x141c5a656: adc edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t687;

    // 0x141c5a678: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4538;

    // 0x141c5a6b5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4586;

    // 0x141c5a6c2: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x38;

    // 0x141c5a6da: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5a6f4: add ecx, r11d
    *(bytes<0>*)<sym> = t688;

    // 0x141c5a6f7: add ecx, 0xf1
    *(bytes<0>*)<sym> = t689;

    // 0x141c5a706: and ecx, edi
    *(bytes<0>*)<sym> = t690;

    // 0x141c5a708: cmp ecx, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x141c5a70b: adc r9d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t692;

    // 0x141c5a719: and edx, edi
    *(bytes<0>*)<sym> = t693;

    // 0x141c5a71b: cmp edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t694;

    // 0x141c5a71e: adc r10d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t695;

    // 0x141c5a733: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4857;

    // 0x141c5a757: cmp r8, rax
    *(bytes<0>*)<sym> = 0xed2e86e681026770;

    // 0x141c5a760: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4904;

    // 0x141c5a78f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe57724d2df48c3cc;

    // 0x141c5a792: lea ecx, [r11 + 0xd0]
    *(bytes<0>*)<sym> = t696;

    // 0x141c5a7a1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4965;

    // 0x141c5a7c9: and ecx, r11d
    *(bytes<0>*)<sym> = t697;

    // 0x141c5a7cc: cmp ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t698;

    // 0x141c5a7d6: adc r8d, 0
    *(bytes<0>*)<sym> = t699;

    // 0x141c5a7e4: and edx, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x141c5a7e7: cmp edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t701;

    // 0x141c5a7f1: adc edx, 0
    *(bytes<0>*)<sym> = t702;

    // 0x141c5a81a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xc5;
    *(uint8_t*)0x7fff001fedfe = 0x50;
    *(uint8_t*)0x7fff001fedfd = 0xd0;
    *(uint8_t*)0x7fff001fedfc = 0x89;
    *(uint8_t*)0x7fff001fedfb = 0xcf;
    *(uint8_t*)0x7fff001fedfa = 0x4f;
    *(uint8_t*)0x7fff001fedf9 = 0xc6;
    *(uint64_t*)0x7fff001fedf8 = v5172;

    // 0x141c5a8b8: cmp rdi, r8
    *(bytes<0>*)<sym> = v5379;

    // 0x141c5a8bb: adc r13d, r10d
    *(bytes<0>*)<sym> = t703;

    // 0x141c5a8c1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5a8e7: mov edi, r12d
    *(bytes<0>*)<sym> = t704;

    // 0x141c5a8ef: and edi, ecx
    *(bytes<0>*)<sym> = t705;

    // 0x141c5a912: lea eax, [rcx + r12]
    *(bytes<0>*)<sym> = t704;

    // 0x141c5a935: and r11d, ebx
    *(bytes<0>*)<sym> = t706;

    // 0x141c5a938: and eax, ebx
    *(bytes<0>*)<sym> = t706;

    // 0x141c5a948: lea r15d, [r8 + r10]
    *(bytes<0>*)<sym> = t707;

    // 0x141c5a94c: and r10d, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x141c5a957: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5a95f: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5a96c: and r11d, r9d
    *(bytes<0>*)<sym> = t709;

    // 0x141c5a975: and r9d, r15d
    *(bytes<0>*)<sym> = t710;

    // 0x141c5a9a2: cmp r10d, r11d
    *(bytes<0>*)<sym> = t711;

    // 0x141c5a9af: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5a9bd: or r10d, r15d
    *(bytes<0>*)<sym> = t712;

    // 0x141c5a9c2: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5a9cf: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5a9e2: add r14d, r12d
    *(bytes<0>*)<sym> = t713;

    // 0x141c5a9e5: add r14d, r10d
    *(bytes<0>*)<sym> = t714;

    // 0x141c5aa02: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t715;
    *(uint8_t*)0x7fff001fee06 = t716;
    *(uint8_t*)0x7fff001fee05 = t717;
    *(uint8_t*)0x7fff001fee04 = t718;
    *(uint8_t*)0x7fff001fee03 = t719;
    *(uint8_t*)0x7fff001fee02 = t720;
    *(uint8_t*)0x7fff001fee01 = t721;
    *(uint64_t*)0x7fff001fee00 = v5970;

    // 0x141c5aa0a: lea r8d, [rdx + 1]
    *(bytes<0>*)<sym> = t722;

    // 0x141c5aa13: and r8d, ecx
    *(bytes<0>*)<sym> = t723;

    // 0x141c5aa2d: test r8d, r8d
    *(bytes<0>*)<sym> = v5997;

    // 0x141c5aa33: add ecx, edx
    *(bytes<0>*)<sym> = t724;

    // 0x141c5aa45: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t725;

    // 0x141c5aa4f: and esi, edx
    *(bytes<0>*)<sym> = t726;

    // 0x141c5aa51: add esi, edi
    *(bytes<0>*)<sym> = t727;

    // 0x141c5aa67: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t728;
    *(uint8_t*)0x7fff001fee0e = t729;
    *(uint8_t*)0x7fff001fee0d = t730;
    *(uint8_t*)0x7fff001fee0c = t731;
    *(uint8_t*)0x7fff001fee0b = t732;
    *(uint8_t*)0x7fff001fee0a = t733;
    *(uint8_t*)0x7fff001fee09 = t734;
    *(uint64_t*)0x7fff001fee08 = v5442;

    // 0x141c5aaa5: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t735;
    *(uint8_t*)0x7fff001fedc6 = t736;
    *(uint8_t*)0x7fff001fedc5 = t737;
    *(uint8_t*)0x7fff001fedc4 = t738;
    *(uint8_t*)0x7fff001fedc3 = t739;
    *(uint8_t*)0x7fff001fedc2 = t740;
    *(uint8_t*)0x7fff001fedc1 = t741;
    *(uint64_t*)0x7fff001fedc0 = v6215;

    // 0x141c5ab5a: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t742;
    *(uint8_t*)0x7fff001fedb6 = t743;
    *(uint8_t*)0x7fff001fedb5 = t744;
    *(uint8_t*)0x7fff001fedb4 = t745;
    *(uint8_t*)0x7fff001fedb3 = t746;
    *(uint8_t*)0x7fff001fedb2 = t747;
    *(uint8_t*)0x7fff001fedb1 = t748;
    *(uint64_t*)0x7fff001fedb0 = v6432;

    // 0x141c5abac: cmp rdi, rcx
    *(bytes<0>*)<sym> = t749;

    // 0x141c5abe1: and r11d, esi
    *(bytes<0>*)<sym> = t750;

    // 0x141c5abe4: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t751;
    *(uint8_t*)0x7fff001fee1e = t752;
    *(uint8_t*)0x7fff001fee1d = t753;
    *(uint8_t*)0x7fff001fee1c = t754;
    *(uint8_t*)0x7fff001fee1b = t755;
    *(uint8_t*)0x7fff001fee1a = t756;
    *(uint8_t*)0x7fff001fee19 = t757;
    *(uint64_t*)0x7fff001fee18 = v6596;

    // 0x141c5acba: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6845;

    // 0x141c5ad04: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6935;

    // 0x141c5ae36: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7295;

    // 0x141c5ae75: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7370;

    // 0x141c5ae83: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t758;
    *(uint8_t*)0x7fff001fedae = t759;
    *(uint8_t*)0x7fff001fedad = t760;
    *(uint8_t*)0x7fff001fedac = t761;
    *(uint8_t*)0x7fff001fedab = t762;
    *(uint8_t*)0x7fff001fedaa = t763;
    *(uint8_t*)0x7fff001feda9 = t764;
    *(uint64_t*)0x7fff001feda8 = v7401;

    // 0x141c5ae93: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t765;
    *(uint8_t*)0x7fff001fedde = t766;
    *(uint8_t*)0x7fff001feddd = t767;
    *(uint8_t*)0x7fff001feddc = t768;
    *(uint8_t*)0x7fff001feddb = t769;
    *(uint8_t*)0x7fff001fedda = t770;
    *(uint8_t*)0x7fff001fedd9 = t771;
    *(uint64_t*)0x7fff001fedd8 = v7051;

    // 0x141c5af6e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7680;

    // 0x141c5afb3: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001ff00f = t772;
    *(uint8_t*)0x7fff001ff00e = t773;
    *(uint8_t*)0x7fff001ff00d = t774;
    *(uint8_t*)0x7fff001ff00c = t775;
    *(uint8_t*)0x7fff001ff00b = t776;
    *(uint8_t*)0x7fff001ff00a = t777;
    *(uint8_t*)0x7fff001ff009 = t778;
    *(uint64_t*)0x7fff001ff008 = v7750;

    // 0x141c5afd1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf0c484194da97c4;

    // 0x141c5b04e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t779;
    *(uint8_t*)0x7fff001fee16 = t780;
    *(uint8_t*)0x7fff001fee15 = t781;
    *(uint8_t*)0x7fff001fee14 = t782;
    *(uint8_t*)0x7fff001fee13 = t783;
    *(uint8_t*)0x7fff001fee12 = t784;
    *(uint8_t*)0x7fff001fee11 = t785;
    *(uint64_t*)0x7fff001fee10 = v7950;

    // 0x141c5b09e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8035;

    // 0x141c5b0f3: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t786;
    *(uint8_t*)0x7fff001fee46 = t787;
    *(uint8_t*)0x7fff001fee45 = t788;
    *(uint8_t*)0x7fff001fee44 = t789;
    *(uint8_t*)0x7fff001fee43 = t790;
    *(uint8_t*)0x7fff001fee42 = t791;
    *(uint8_t*)0x7fff001fee41 = t792;
    *(uint64_t*)0x7fff001fee40 = v7958;

    // 0x141c5b0f7: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t793;
    *(uint8_t*)0x7fff001fee4e = t794;
    *(uint8_t*)0x7fff001fee4d = t795;
    *(uint8_t*)0x7fff001fee4c = t796;
    *(uint8_t*)0x7fff001fee4b = t797;
    *(uint8_t*)0x7fff001fee4a = t798;
    *(uint8_t*)0x7fff001fee49 = t799;
    *(uint64_t*)0x7fff001fee48 = v8134;

    // 0x141c5b118: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t800;
    *(uint8_t*)0x7fff001feece = t801;
    *(uint8_t*)0x7fff001feecd = t802;
    *(uint8_t*)0x7fff001feecc = t803;
    *(uint8_t*)0x7fff001feecb = t804;
    *(uint8_t*)0x7fff001feeca = t805;
    *(uint8_t*)0x7fff001feec9 = t806;
    *(uint64_t*)0x7fff001feec8 = v8178;

    // 0x141c5b13c: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t807;
    *(uint8_t*)0x7fff001fef2e = t808;
    *(uint8_t*)0x7fff001fef2d = t809;
    *(uint8_t*)0x7fff001fef2c = t810;
    *(uint8_t*)0x7fff001fef2b = t811;
    *(uint8_t*)0x7fff001fef2a = t812;
    *(uint8_t*)0x7fff001fef29 = t813;
    *(uint64_t*)0x7fff001fef28 = v8209;

    // 0x141c5b20b: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t814;
    *(uint8_t*)0x7fff001fef36 = t815;
    *(uint8_t*)0x7fff001fef35 = t816;
    *(uint8_t*)0x7fff001fef34 = t817;
    *(uint8_t*)0x7fff001fef33 = t818;
    *(uint8_t*)0x7fff001fef32 = t819;
    *(uint8_t*)0x7fff001fef31 = t820;
    *(uint64_t*)0x7fff001fef30 = v8438;

    // 0x141c5b230: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t821;
    *(uint8_t*)0x7fff001fefde = t822;
    *(uint8_t*)0x7fff001fefdd = t823;
    *(uint8_t*)0x7fff001fefdc = t824;
    *(uint8_t*)0x7fff001fefdb = t825;
    *(uint8_t*)0x7fff001fefda = t826;
    *(uint8_t*)0x7fff001fefd9 = t827;
    *(uint64_t*)0x7fff001fefd8 = v8485;

    // 0x141c5b268: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x42;
    *(uint8_t*)0x7fff001fefe1 = 0x49;
    *(uint64_t*)0x7fff001fefe0 = v8538;

    // 0x1403b4f99: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4f9e;

    // 0x1403b4fa6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4faa;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;
```
