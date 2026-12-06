# Devirtualized pseudocode — chain driver_1403e3f5d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e3f5d` |
| seed | `0xd641063815902f78` |
| insns_emulated | `1716` |
| expected_insns | `1655` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403e603b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1502 |
| raw mem_writes | 1908 |
| stmts after lifting | 3410 |
| constant-only writes before fold | 1740 |
| constant-only writes after fold  | 1740 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1140 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff070
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3060)
    t2 = zext<?>(v3065)
    t3 = (v3073 >> 0x17)
    t4 = concat(0x0, ((v3093 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3101)
    t6 = (v3110 << 0x17)
    t7 = (v3066 | v3112)
    t8 = (v3126 >> 0x2e)
    t9 = concat(0x0, ((v3147 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3151)
   t11 = zext<?>(v3159)
   t12 = (v3160 << 0x2e)
   t13 = (v3119 & v3175)
   t14 = (v3177 | v3168)
   t15 = (v3075 ^ v3191)
   t16 = (v3195 * v3191)
   t17 = (v3206 >> 0x3c)
   t18 = (v3215 >> 0x20)
   t19 = (v3217 >> (zext<64>(extract<7:0>(v3208)) & 0x3f))
   t20 = (v3224 ^ v3202)
   t21 = (v3240 ^ v3238)
   t22 = (v3242 * v3238)
   t23 = (v3253 >> 0x3c)
   t24 = (v3262 >> 0x20)
   t25 = (v3264 >> (zext<64>(extract<7:0>(v3255)) & 0x3f))
   t26 = (v3231 * v3191)
   t27 = (v3271 ^ v3249)
   t28 = (v3282 * v3238)
   t29 = (v3289 ^ v3278)
   t30 = (v3302 ^ v3300)
   t31 = (v3315 * v3300)
   t32 = (v3326 >> 0x3c)
   t33 = (v3335 >> 0x20)
   t34 = (v3337 >> (zext<64>(extract<7:0>(v3328)) & 0x3f))
   t35 = (v3351 ^ v3293)
   t36 = (v3344 ^ v3322)
   t37 = (v3360 * v3300)
   t38 = (v3367 ^ v3278)
   t39 = (v3389 ^ v3371)
   t40 = (v3398 - v3023)
   t41 = (v3391 | v3353)
   t42 = concat(0x0, ((v3420 == 1) ? 0x1 : 0x0))
   t43 = (v3426 ^ v3424)
   t44 = (v3428 * v3424)
   t45 = (v3439 >> 0x3c)
   t46 = (v3448 >> 0x20)
   t47 = (v3450 >> (zext<64>(extract<7:0>(v3441)) & 0x3f))
   t48 = (v3457 ^ v3435)
   t49 = (v3477 * v3424)
   t50 = (v3484 ^ v3278)
   t51 = concat(0x0, ((v3503 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3509)
   t53 = (v3519 - v3184)
   t54 = (v3521 * v3510)
   t55 = (v3529 + v3400)
   t56 = (v3942 * v3935)
   t57 = (v3803 + v3944)
   t58 = (v3948 + 0xffffffffffffffc8)
   t59 = (v3975 * v3935)
   t60 = (v3803 + v3977)
   t61 = (v3981 + 0xffffffffffffffc0)
   t62 = zext<?>(v4008)
   t63 = zext<?>(v4013)
   t64 = zext<?>(v4021)
   t65 = zext<?>(v4024)
   t66 = zext<?>(v4032)
   t67 = zext<?>(v4052)
   t68 = zext<?>(v4055)
   t69 = zext<?>(v4063)
   t70 = zext<?>(v4072)
   t71 = zext<?>(v4075)
   t72 = zext<?>(v4084)
   t73 = (v4092 >> 0x17)
   t74 = zext<?>(v4101)
   t75 = zext<?>(v4104)
   t76 = (v4112 >> 0x16)
   t77 = zext<?>(v4123)
   t78 = concat(0x0, (((~(v4140) & ~(v4144)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4156)
   t80 = zext<?>(v4167)
   t81 = zext<?>(v4176)
   t82 = (v4177 << 0x17)
   t83 = (v4085 | v4187)
   t84 = zext<?>(v4201)
   t85 = (v4209 >> 0x2e)
   t86 = (v4114 >> 0x2d)
   t87 = zext<?>(v4225)
   t88 = zext<?>(v4233)
   t89 = concat(0x0, (((~(v4250) & ~(v4254)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4258)
   t91 = zext<?>(v4267)
   t92 = concat(0x0, ((v4288 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4292)
   t94 = zext<?>(v4300)
   t95 = zext<?>(v4308)
   t96 = zext<?>(v4324)
   t97 = zext<?>(v4333)
   t98 = zext<?>(v4342)
   t99 = (v4343 << 0x2e)
  t100 = (v4194 & v4358)
  t101 = (v4360 | v4351)
  t102 = (v4427 * v3935)
  t103 = (v4433 * v3935)
  t104 = (v3803 + v4429)
  t105 = (v4445 + 0xffffffffffffffb8)
  t106 = (v3803 + v4441)
  t107 = (v4455 + 0xffffffffffffffa0)
  t108 = (v4914 ^ v4910)
  t109 = (v4916 * v4910)
  t110 = (v4927 >> 0x3c)
  t111 = (v4936 >> 0x20)
  t112 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
  t113 = (v4945 ^ v4923)
  t114 = (v4961 ^ v4959)
  t115 = (v4963 * v4959)
  t116 = (v4974 >> 0x3c)
  t117 = (v4983 >> 0x20)
  t118 = (v4985 >> (zext<64>(extract<7:0>(v4976)) & 0x3f))
  t119 = (v4952 * v4910)
  t120 = (v4992 ^ v4970)
  t121 = (v5003 * v4959)
  t122 = (v5010 ^ v4999)
  t123 = (v5023 ^ v5021)
  t124 = (v5025 * v5021)
  t125 = (v5036 >> 0x3c)
  t126 = (v5045 >> 0x20)
  t127 = (v5047 >> (zext<64>(extract<7:0>(v5038)) & 0x3f))
  t128 = (v5061 ^ v5014)
  t129 = (v5054 ^ v5032)
  t130 = (v5070 * v5021)
  t131 = (v5077 ^ v4999)
  t132 = (v5088 ^ v5081)
  t133 = (v5090 | v5063)
  t134 = concat(extract<63:8>(v5133), ((v5138 == 1) ? 0x1 : 0x0))
  t135 = (v5144 ^ v5142)
  t136 = (v5146 * v5142)
  t137 = (v5157 >> 0x3c)
  t138 = (v5166 >> 0x20)
  t139 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
  t140 = (v5175 ^ v5153)
  t141 = (v5182 * v5142)
  t142 = (v5189 ^ v4999)
  t143 = concat(0x0, ((v5222 == 1) ? 0x1 : 0x0))
  t144 = (v4912 ^ v5228)
  t145 = (v5230 * v5228)
  t146 = (v5241 >> 0x3c)
  t147 = (v5250 >> 0x20)
  t148 = (v5252 >> (zext<64>(extract<7:0>(v5243)) & 0x3f))
  t149 = (v5259 ^ v5237)
  t150 = (v5286 * v5228)
  t151 = (v5293 ^ v4999)
  t152 = (v5333 + v5325)
  t153 = (v5820 ^ v5818)
  t154 = (v5822 * v5818)
  t155 = (v5833 >> 0x3c)
  t156 = (v5842 >> 0x20)
  t157 = (v5844 >> (zext<64>(extract<7:0>(v5835)) & 0x3f))
  t158 = (v5851 ^ v5829)
  t159 = (v5858 * v5818)
  t160 = (v5865 ^ v3278)
  t161 = (v5961 + v5987)
  t162 = (v6052 >> 0x8)
  t163 = zext<?>(v6063)
  t164 = zext<?>(v6066)
  t165 = zext<?>(v6074)
  t166 = zext<?>(v6083)
  t167 = zext<?>(v6092)
  t168 = zext<?>(v6101)
  t169 = zext<?>(v6110)
  t170 = zext<?>(v6115)
  t171 = zext<?>(v6123)
  t172 = (v6102 << 0x8)
  t173 = (v6138 | v6131)
  t174 = (v6147 >> 0x26)
  t175 = (v6156 >> 0x25)
  t176 = zext<?>(v6167)
  t177 = concat(0x0, (((~(v6184) & ~(v6188)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6192)
  t179 = zext<?>(v6208)
  t180 = zext<?>(v6232)
  t181 = (v6241 & v6140)
  t182 = zext<?>(v6250)
  t183 = (v6251 << 0x26)
  t184 = (v6243 | v6259)
  t185 = (v6273 - v6266)
  t186 = (v6359 + v6266)
  t187 = (v6443 ^ v6439)
  t188 = (v6445 * v6439)
  t189 = (v6456 >> 0x3c)
  t190 = (v6465 >> 0x20)
  t191 = (v6467 >> (zext<64>(extract<7:0>(v6458)) & 0x3f))
  t192 = (v6474 ^ v6452)
  t193 = (v6485 * v6439)
  t194 = (v6498 ^ v6496)
  t195 = (v6500 * v6496)
  t196 = (v6511 >> 0x3c)
  t197 = (v6520 >> 0x20)
  t198 = (v6522 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
  t199 = (v6529 ^ v6507)
  t200 = (v6536 * v6496)
  t201 = (v6543 ^ v6492)
  t202 = (v6554 ^ v6547)
  t203 = (v6563 + v6556)
  t204 = zext<?>(v6608)
  t205 = zext<?>(v6611)
  t206 = (v6650 >> 0x17)
  t207 = concat(0x0, (((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6695)
  t209 = zext<?>(v6704)
  t210 = (v6705 << 0x17)
  t211 = (v6612 | v6709)
  t212 = zext<?>(v6725)
  t213 = (v6565 >> 0x2e)
  t214 = zext<?>(v6760)
  t215 = concat(0x0, (((~(v6778) & ~(v6782)) == 1) ? 0x1 : 0x0))
  t216 = concat(0x0, ((v6830 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v6834)
  t218 = zext<?>(v6842)
  t219 = zext<?>(v6850)
  t220 = (v6851 << 0x2e)
  t221 = (v6716 & v6866)
  t222 = (v6868 | v6859)
  t223 = (v6882 - v6875)
  t224 = (v6884 * v6892)
  t225 = (v6937 - v6939)
  t226 = (v6983 + v6939)
  t227 = (v7049 ^ v6547)
  t228 = (v7058 + v7051)
  t229 = zext<?>(v7068)
  t230 = zext<?>(v7120)
  t231 = zext<?>(v7125)
  t232 = zext<?>(v7133)
  t233 = (v7141 >> 0x17)
  t234 = zext<?>(v7150)
  t235 = zext<?>(v7153)
  t236 = concat(0x0, (((~(v7170) & ~(v7174)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v7180)
  t238 = zext<?>(v7189)
  t239 = zext<?>(v7198)
  t240 = (v7190 << 0x17)
  t241 = (v7134 | v7206)
  t242 = (v7060 >> 0x2e)
  t243 = zext<?>(v7227)
  t244 = concat(0x0, (((~(v7245) & ~(v7249)) == 1) ? 0x1 : 0x0))
  t245 = concat(0x0, ((v7315 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v7319)
  t247 = zext<?>(v7327)
  t248 = zext<?>(v7335)
  t249 = (v7213 & v7344)
  t250 = (v7336 << 0x2e)
  t251 = (v7346 | v7353)
  t252 = (v7360 * v7367)
  t253 = (v7459 - v7451)
  t254 = (v7469 + v7461)
  t255 = (v7485 + v7479)
  t256 = (v7589 + v7597)
  t257 = (v7656 + v5297)
  t258 = (v8119 ^ v8117)
  t259 = (v8121 * v8117)
  t260 = (v8132 >> 0x3c)
  t261 = (v8141 >> 0x20)
  t262 = (v8143 >> (zext<64>(extract<7:0>(v8134)) & 0x3f))
  t263 = (v8150 ^ v8128)
  t264 = (v8166 ^ v8164)
  t265 = (v8168 * v8164)
  t266 = (v8179 >> 0x3c)
  t267 = (v8188 >> 0x20)
  t268 = (v8190 >> (zext<64>(extract<7:0>(v8181)) & 0x3f))
  t269 = (v8157 * v8117)
  t270 = (v8197 ^ v8175)
  t271 = (v8208 * v8164)
  t272 = (v8215 ^ v8204)
  t273 = (v8228 ^ v8226)
  t274 = (v8230 * v8226)
  t275 = (v8241 >> 0x3c)
  t276 = (v8250 >> 0x20)
  t277 = (v8252 >> (zext<64>(extract<7:0>(v8243)) & 0x3f))
  t278 = (v8266 + v8219)
  t279 = (v8259 ^ v8237)
  t280 = (v8276 * v8226)
  t281 = (v8283 ^ v8204)
  t282 = (v8294 ^ v8287)
  t283 = (v8305 ^ v8303)
  t284 = (v8307 * v8303)
  t285 = (v8318 >> 0x3c)
  t286 = (v8327 >> 0x20)
  t287 = (v8329 >> (zext<64>(extract<7:0>(v8320)) & 0x3f))
  t288 = (v8336 ^ v8314)
  t289 = (v8343 * v8303)
  t290 = (v8350 ^ v8204)
  t291 = (v8361 ^ v8354)
  t292 = (v8363 | v8296)
  t293 = concat(0x0, ((v8386 == 1) ? 0x1 : 0x0))
  t294 = (v7866 ^ v8390)
  t295 = (v8392 * v8390)
  t296 = (v8403 >> 0x3c)
  t297 = (v8412 >> 0x20)
  t298 = (v8414 >> (zext<64>(extract<7:0>(v8405)) & 0x3f))
  t299 = (v8421 ^ v8399)
  t300 = (v8428 * v8390)
  t301 = (v8435 ^ v8204)
  t302 = concat(0x0, ((v8461 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v8467)
  t304 = (v8477 ^ v8475)
  t305 = (v8479 * v8475)
  t306 = (v8490 >> 0x3c)
  t307 = (v8499 >> 0x20)
  t308 = (v8501 >> (zext<64>(extract<7:0>(v8492)) & 0x3f))
  t309 = (v8468 * v8268)
  t310 = (v8508 ^ v8486)
  t311 = (v8519 * v8475)
  t312 = (v8532 ^ v8530)
  t313 = (v8534 * v8530)
  t314 = (v8545 >> 0x3c)
  t315 = (v8554 >> 0x20)
  t316 = (v8556 >> (zext<64>(extract<7:0>(v8547)) & 0x3f))
  t317 = (v8563 ^ v8541)
  t318 = (v8570 * v8530)
  t319 = (v8526 ^ v8577)
  t320 = (v8588 ^ v8581)
  t321 = (v8599 ^ v8597)
  t322 = (v8601 * v8597)
  t323 = (v8612 >> 0x3c)
  t324 = (v8621 >> 0x20)
  t325 = (v8623 >> (zext<64>(extract<7:0>(v8614)) & 0x3f))
  t326 = (v8630 ^ v8608)
  t327 = (v8637 * v8597)
  t328 = (v8644 ^ v8577)
  t329 = (v8655 ^ v8648)
  t330 = (v8673 - v8515)
  t331 = (v8657 | v8590)
  t332 = concat(0x7c00000000, ((v8692 == 1) ? 0x1 : 0x0))
  t333 = (v8698 ^ v8696)
  t334 = (v8700 * v8696)
  t335 = (v8711 >> 0x3c)
  t336 = (v8720 >> 0x20)
  t337 = (v8722 >> (zext<64>(extract<7:0>(v8713)) & 0x3f))
  t338 = (v8729 ^ v8707)
  t339 = (v8790 * v8696)
  t340 = concat(0x0, (0x1 & ((v8692 == 1) ? 0x1 : 0x0)))
  t341 = (v8797 ^ v8577)
  t342 = concat(0x0, ((v8830 == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v8835)
  t344 = zext<?>(v8838)
  t345 = (v8463 ^ v8846)
  t346 = (v8848 * v8846)
  t347 = (v8859 >> 0x3c)
  t348 = (v8868 >> 0x20)
  t349 = (v8870 >> (zext<64>(extract<7:0>(v8861)) & 0x3f))
  t350 = (v8877 ^ v8855)
  t351 = (v8884 * v8846)
  t352 = (v8891 ^ v8577)
  t353 = (v8902 + v8895)
  t354 = (v8895 - v8515)
  t355 = (v8912 - v8683)
  t356 = (v8928 + v8920)
  t357 = (v8515 + v8938)
  t358 = (v8940 + v8683)
  t359 = (v8956 + v8948)
  t360 = (v8930 * v8839)
  t361 = (v8958 + v8966)
  t362 = (v8666 | v8839)
  t363 = (v8989 * v8978)
  t364 = (v8993 + v8985)
  t365 = (v8904 * v8839)
  t366 = (v9106 + v9088)
  t367 = (v9133 * v8978)
  t368 = (v9135 + v9092)
  t369 = (v9147 + v9139)
  t370 = (v9149 + v8970)
  t371 = zext<?>(v9263)
  t372 = zext<?>(v9324)
  t373 = zext<?>(v9415)
  t374 = zext<?>(v9476)
  t375 = zext<?>(v9507)
  t376 = zext<?>(v9538)
  t377 = zext<?>(v9659)
  t378 = zext<?>(v9720)
  t379 = zext<?>(v9811)
  t380 = zext<?>(v9872)
  t381 = zext<?>(v9963)
  t382 = (v10016 + v10014)
  t383 = (v10037 + v10014)
  t384 = (v10018 + 0x140003dc3)
  t385 = (v10066 + v10058)
  t386 = concat(0x0, (((~(v10126) & ~(v10130)) == 1) ? 0x1 : 0x0))
  t387 = (v10138 * v10100)
  t388 = zext<?>(v10151)
  t389 = zext<?>(v10154)
  t390 = zext<?>(v10162)
  t391 = zext<?>(v10165)
  t392 = (v10173 >> 0x15)
  t393 = zext<?>(v10182)
  t394 = zext<?>(v10185)
  t395 = zext<?>(v10201)
  t396 = zext<?>(v10212)
  t397 = (v10202 << 0x15)
  t398 = (v10166 | v10220)
  t399 = (v10234 >> 0x2a)
  t400 = zext<?>(v10243)
  t401 = zext<?>(v10246)
  t402 = zext<?>(v10262)
  t403 = zext<?>(v10271)
  t404 = (v10263 << 0x2a)
  t405 = (v10286 & v10227)
  t406 = (v10288 | v10279)
  t407 = (v10145 >> 0x3f)
  t408 = concat(extract<63:8>(v10272), (((~(v10311) & ~(v10315)) == 1) ? 0x1 : 0x0))
  t409 = concat(extract<63:8>(v10272), ((((~(v10311) & ~(v10315)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v10302)))
  t410 = zext<?>(v10327)
  t411 = (v10328 << 0x3f)
  t412 = ((extract<0:0>((v10295 >> 0x3f)) == 0) ? v10295 : (v10295 & (v10295 - 0x8000000000000000)))
  t413 = (v10338 - v10340)
  t414 = (v10342 + v10330)
  t415 = (v10358 ^ v10113)
  t416 = (v10378 + v10360)
  t417 = (v10401 ^ v10399)
  t418 = (v10403 * v10399)
  t419 = (v10414 >> 0x3c)
  t420 = (v10423 >> 0x20)
  t421 = (v10425 >> (zext<64>(extract<7:0>(v10416)) & 0x3f))
  t422 = (v10432 ^ v10410)
  t423 = (v10448 ^ v10446)
  t424 = (v10450 * v10446)
  t425 = (v10461 >> 0x3c)
  t426 = (v10470 >> 0x20)
  t427 = (v10472 >> (zext<64>(extract<7:0>(v10463)) & 0x3f))
  t428 = (v10439 * v10399)
  t429 = (v10479 ^ v10457)
  t430 = (v10490 * v10446)
  t431 = (v10497 ^ v10486)
  t432 = (v10510 ^ v10508)
  t433 = (v10512 * v10508)
  t434 = (v10523 >> 0x3c)
  t435 = (v10532 >> 0x20)
  t436 = (v10534 >> (zext<64>(extract<7:0>(v10525)) & 0x3f))
  t437 = (v10548 + v10501)
  t438 = (v10541 ^ v10519)
  t439 = (v10558 * v10508)
  t440 = (v10565 ^ v10486)
  t441 = (v10576 ^ v10569)
  t442 = (v10587 ^ v10585)
  t443 = (v10589 * v10585)
  t444 = (v10600 >> 0x3c)
  t445 = (v10609 >> 0x20)
  t446 = (v10611 >> (zext<64>(extract<7:0>(v10602)) & 0x3f))
  t447 = (v10618 ^ v10596)
  t448 = (v10625 * v10585)
  t449 = (v10632 ^ v10486)
  t450 = (v10643 ^ v10636)
  t451 = (v10350 * v10132)
  t452 = (v10645 | v10578)
  t453 = concat(0x0, ((v10668 == 1) ? 0x1 : 0x0))
  t454 = (v10134 ^ v10672)
  t455 = (v10674 * v10672)
  t456 = (v10685 >> 0x3c)
  t457 = (v10694 >> 0x20)
  t458 = (v10696 >> (zext<64>(extract<7:0>(v10687)) & 0x3f))
  t459 = (v10703 ^ v10681)
  t460 = (v10710 * v10672)
  t461 = (v10717 ^ v10486)
  t462 = concat(0x0, ((v10743 == 1) ? 0x1 : 0x0))
  t463 = zext<?>(v10749)
  t464 = (v10759 ^ v10757)
  t465 = (v10761 * v10757)
  t466 = (v10772 >> 0x3c)
  t467 = (v10781 >> 0x20)
  t468 = (v10783 >> (zext<64>(extract<7:0>(v10774)) & 0x3f))
  t469 = (v10750 * v10550)
  t470 = (v10790 ^ v10768)
  t471 = (v10801 * v10757)
  t472 = (v10814 ^ v10812)
  t473 = (v10816 * v10812)
  t474 = (v10827 >> 0x3c)
  t475 = (v10836 >> 0x20)
  t476 = (v10838 >> (zext<64>(extract<7:0>(v10829)) & 0x3f))
  t477 = (v10845 ^ v10823)
  t478 = (v10852 * v10812)
  t479 = (v10808 ^ v10859)
  t480 = (v10870 ^ v10863)
  t481 = (v10881 ^ v10879)
  t482 = (v10883 * v10879)
  t483 = (v10894 >> 0x3c)
  t484 = (v10903 >> 0x20)
  t485 = (v10905 >> (zext<64>(extract<7:0>(v10896)) & 0x3f))
  t486 = (v10912 ^ v10890)
  t487 = (v10919 * v10879)
  t488 = (v10926 ^ v10859)
  t489 = (v10937 ^ v10930)
  t490 = zext<?>(v10946)
  t491 = zext<?>(v10949)
  t492 = (v10957 - v10797)
  t493 = (v10959 * v10950)
  t494 = (v10939 | v10872)
  t495 = concat(extract<63:8>(v10279), ((v10976 == 1) ? 0x1 : 0x0))
  t496 = (v10982 ^ v10980)
  t497 = (v10984 * v10980)
  t498 = (v10995 >> 0x3c)
  t499 = (v11004 >> 0x20)
  t500 = (v11006 >> (zext<64>(extract<7:0>(v10997)) & 0x3f))
  t501 = (v11013 ^ v10991)
  t502 = (v11074 * v10980)
  t503 = concat(0x0, ((((~(v10126) & ~(v10130)) == 1) ? 0x1 : 0x0) & ((v10976 == 1) ? 0x1 : 0x0)))
  t504 = (v11081 ^ v10859)
  t505 = concat(0x0, ((v11114 == 1) ? 0x1 : 0x0))
  t506 = zext<?>(v11119)
  t507 = zext<?>(v11122)
  t508 = (v10745 ^ v11130)
  t509 = (v11132 * v11130)
  t510 = (v11143 >> 0x3c)
  t511 = (v11152 >> 0x20)
  t512 = (v11154 >> (zext<64>(extract<7:0>(v11145)) & 0x3f))
  t513 = (v11161 ^ v11139)
  t514 = (v11168 * v11130)
  t515 = (v11175 ^ v10859)
  t516 = (v11186 + v11179)
  t517 = (v11179 - v10797)
  t518 = (v11196 - v10967)
  t519 = (v11212 + v11204)
  t520 = (v10797 + v11222)
  t521 = (v11224 + v10967)
  t522 = (v11240 + v11232)
  t523 = (v11214 * v11123)
  t524 = (v11242 + v11250)
  t525 = (v10950 | v11123)
  t526 = (v11271 * v11269)
  t527 = (v11273 * v11262)
  t528 = (v11277 + v11269)
  t529 = (v11342 ^ v10113)
  t530 = (v11351 + v11344)
  t531 = (v11188 * v11123)
  t532 = (v11378 + v11376)
  t533 = (v11388 + v11380)
  t534 = (v11390 + v11372)
  t535 = (v11417 * v11262)
  t536 = (v11419 + v11376)
  t537 = (v11431 + v11423)
  t538 = (v11433 + v11254)
  t539 = extract<63:56>(v2048)
  t540 = extract<55:48>(v2048)
  t541 = extract<47:40>(v2048)
  t542 = extract<39:32>(v2048)
  t543 = extract<31:24>(v2048)
  t544 = extract<23:16>(v2048)
  t545 = extract<15:8>(v2048)
  t546 = extract<63:56>(v2050)
  t547 = extract<55:48>(v2050)
  t548 = extract<47:40>(v2050)
  t549 = extract<39:32>(v2050)
  t550 = extract<31:24>(v2050)
  t551 = extract<23:16>(v2050)
  t552 = extract<15:8>(v2050)
  t553 = extract<63:56>(v2054)
  t554 = extract<55:48>(v2054)
  t555 = extract<47:40>(v2054)
  t556 = extract<39:32>(v2054)
  t557 = extract<31:24>(v2054)
  t558 = extract<23:16>(v2054)
  t559 = extract<15:8>(v2054)
  t560 = extract<63:56>(v2058)
  t561 = extract<55:48>(v2058)
  t562 = extract<47:40>(v2058)
  t563 = extract<39:32>(v2058)
  t564 = extract<31:24>(v2058)
  t565 = extract<23:16>(v2058)
  t566 = extract<15:8>(v2058)
  t567 = extract<63:56>(v2056)
  t568 = extract<55:48>(v2056)
  t569 = extract<47:40>(v2056)
  t570 = extract<39:32>(v2056)
  t571 = extract<31:24>(v2056)
  t572 = extract<23:16>(v2056)
  t573 = extract<15:8>(v2056)
  t574 = extract<63:56>(v2051)
  t575 = extract<55:48>(v2051)
  t576 = extract<47:40>(v2051)
  t577 = extract<39:32>(v2051)
  t578 = extract<31:24>(v2051)
  t579 = extract<23:16>(v2051)
  t580 = extract<15:8>(v2051)
  t581 = extract<63:56>(v2053)
  t582 = extract<55:48>(v2053)
  t583 = extract<47:40>(v2053)
  t584 = extract<39:32>(v2053)
  t585 = extract<31:24>(v2053)
  t586 = extract<23:16>(v2053)
  t587 = extract<15:8>(v2053)
  t588 = extract<63:56>(v2055)
  t589 = extract<55:48>(v2055)
  t590 = extract<47:40>(v2055)
  t591 = extract<39:32>(v2055)
  t592 = extract<31:24>(v2055)
  t593 = extract<23:16>(v2055)
  t594 = extract<15:8>(v2055)
  t595 = extract<63:56>(v2057)
  t596 = extract<55:48>(v2057)
  t597 = extract<47:40>(v2057)
  t598 = extract<39:32>(v2057)
  t599 = extract<31:24>(v2057)
  t600 = extract<23:16>(v2057)
  t601 = extract<15:8>(v2057)
  t602 = extract<63:56>(v2403)
  t603 = extract<55:48>(v2403)
  t604 = extract<47:40>(v2403)
  t605 = extract<39:32>(v2403)
  t606 = extract<31:24>(v2403)
  t607 = extract<23:16>(v2403)
  t608 = extract<15:8>(v2403)
  t609 = extract<63:56>(v2059)
  t610 = extract<55:48>(v2059)
  t611 = extract<47:40>(v2059)
  t612 = extract<39:32>(v2059)
  t613 = extract<31:24>(v2059)
  t614 = extract<23:16>(v2059)
  t615 = extract<15:8>(v2059)
  t616 = extract<63:56>(v2049)
  t617 = extract<55:48>(v2049)
  t618 = extract<47:40>(v2049)
  t619 = extract<39:32>(v2049)
  t620 = extract<31:24>(v2049)
  t621 = extract<23:16>(v2049)
  t622 = extract<15:8>(v2049)
  t623 = extract<63:56>(v2805)
  t624 = extract<55:48>(v2805)
  t625 = extract<47:40>(v2805)
  t626 = extract<39:32>(v2805)
  t627 = extract<31:24>(v2805)
  t628 = extract<23:16>(v2805)
  t629 = extract<15:8>(v2805)
  t630 = extract<63:56>(v2818)
  t631 = extract<55:48>(v2818)
  t632 = extract<47:40>(v2818)
  t633 = extract<39:32>(v2818)
  t634 = extract<31:24>(v2818)
  t635 = extract<23:16>(v2818)
  t636 = extract<15:8>(v2818)
  t637 = extract<63:56>(v2965)
  t638 = extract<55:48>(v2965)
  t639 = extract<47:40>(v2965)
  t640 = extract<39:32>(v2965)
  t641 = extract<31:24>(v2965)
  t642 = extract<23:16>(v2965)
  t643 = extract<15:8>(v2965)
  t644 = extract<31:0>((v2991 + v3058))
  t645 = (v3060 & 0x7fffff)
  t646 = (v3065 - 0x598)
  t647 = (extract<31:0>(v3077) + extract<31:0>(v3099))
  t648 = (v3101 & 0x7fffff)
  t649 = (extract<31:0>(v3149) & extract<31:0>(v3099))
  t650 = (v3151 + extract<31:0>(v3128))
  t651 = extract<63:56>(v3193)
  t652 = extract<55:48>(v3193)
  t653 = extract<47:40>(v3193)
  t654 = extract<39:32>(v3193)
  t655 = extract<31:24>(v3193)
  t656 = extract<23:16>(v3193)
  t657 = extract<15:8>(v3193)
  t658 = extract<63:56>(v3278)
  t659 = extract<55:48>(v3278)
  t660 = extract<47:40>(v3278)
  t661 = extract<39:32>(v3278)
  t662 = extract<31:24>(v3278)
  t663 = extract<23:16>(v3278)
  t664 = extract<15:8>(v3278)
  t665 = (v3488 - v3495)
  t666 = (extract<31:0>(v3507) & extract<31:0>(v3422))
  t667 = extract<63:56>(v3510)
  t668 = extract<55:48>(v3510)
  t669 = extract<47:40>(v3510)
  t670 = extract<39:32>(v3510)
  t671 = extract<31:24>(v3509)
  t672 = extract<23:16>(v3509)
  t673 = extract<15:8>(v3509)
  t674 = extract<31:0>(v4006)
  t675 = (v4008 & 0x7fffff)
  t676 = (v4021 & 0x1894a5)
  t677 = (v4024 + v4024)
  t678 = extract<31:0>((0x5894a5 + v4006))
  t679 = (v4052 & 0x7fffff)
  t680 = -(v4032)
  t681 = extract<31:0>((v4006 + v4064))
  t682 = (v4072 + 0x5894a5)
  t683 = (v4075 & 0x7fffff)
  t684 = extract<31:0>(v4094)
  t685 = (v4101 & 0x7fffff)
  t686 = (extract<31:0>(v4116) & 0x780701)
  t687 = (v4084 - v4055)
  t688 = (v4055 - v4013)
  t689 = ((extract<31:0>(v4094) + 0x3c0380) + zext<?>(v4150))
  t690 = (v4156 - v4123)
  t691 = (v4167 - extract<31:0>(v4146))
  t692 = (v4176 & 0x7fffff)
  t693 = (extract<31:0>(v4218) & 0x17236)
  t694 = (v4156 & 0x7fffff)
  t695 = (v4201 - v4233)
  t696 = (v4123 + extract<31:0>(v4146))
  t697 = -(v4258)
  t698 = (v4267 & 0x7fffff)
  t699 = (extract<31:0>(v4290) & extract<31:0>(v4146))
  t700 = (v4292 | extract<31:0>(v4256))
  t701 = (v4300 | v4225)
  t702 = (v4233 - v4104)
  t703 = (extract<31:0>(v4211) + zext<?>(v4318))
  t704 = (v4324 - v4308)
  t705 = (v4333 + 0xb91b)
  t706 = extract<63:56>(v4367)
  t707 = extract<55:48>(v4367)
  t708 = extract<47:40>(v4367)
  t709 = extract<39:32>(v4367)
  t710 = extract<31:24>(v4367)
  t711 = extract<23:16>(v4367)
  t712 = extract<15:8>(v4367)
  t713 = (v5200 - v5207)
  t714 = extract<63:56>(v5297)
  t715 = extract<55:48>(v5297)
  t716 = extract<47:40>(v5297)
  t717 = extract<39:32>(v5297)
  t718 = extract<31:24>(v5297)
  t719 = extract<23:16>(v5297)
  t720 = extract<15:8>(v5297)
  t721 = extract<63:56>(v5887)
  t722 = extract<55:48>(v5887)
  t723 = extract<47:40>(v5887)
  t724 = extract<39:32>(v5887)
  t725 = extract<31:24>(v5887)
  t726 = extract<23:16>(v5887)
  t727 = extract<15:8>(v5887)
  t728 = extract<31:0>(v6054)
  t729 = (v6063 & 0x1c05894)
  t730 = (v6066 + v6066)
  t731 = -(v6074)
  t732 = (v6083 + extract<31:0>(v6054))
  t733 = (v6092 + 0x1c05894)
  t734 = extract<31:0>((v6054 + v6061))
  t735 = (v6110 & 0x3fffffff)
  t736 = (0x3fffffff & v6101)
  t737 = (extract<31:0>(v6160) & 0x17236f0)
  t738 = (v6123 - v6115)
  t739 = (extract<31:0>(v6190) | v6167)
  t740 = (v6115 - 0x1c05894)
  t741 = (extract<31:0>(v6149) + zext<?>(v6202))
  t742 = (v6208 - v6192)
  t743 = (v6232 + 0xb91b78)
  t744 = extract<63:56>(v6363)
  t745 = extract<55:48>(v6363)
  t746 = extract<47:40>(v6363)
  t747 = extract<39:32>(v6363)
  t748 = extract<31:24>(v6363)
  t749 = extract<23:16>(v6363)
  t750 = extract<15:8>(v6363)
  t751 = extract<31:0>((v6565 + v6386))
  t752 = (v6608 & 0x7fffff)
  t753 = (0x1ff000 - v6611)
  t754 = extract<63:56>(v6678)
  t755 = extract<55:48>(v6678)
  t756 = extract<47:40>(v6678)
  t757 = extract<39:32>(v6678)
  t758 = extract<31:24>(v6678)
  t759 = extract<23:16>(v6678)
  t760 = extract<15:8>(v6678)
  t761 = (extract<31:0>(v6652) + extract<31:0>(v6674))
  t762 = extract<31:0>((v6696 + v6630))
  t763 = (v6704 & 0x7fffff)
  t764 = (extract<31:0>(v6753) + 0x1)
  t765 = (0x7ffe00 - v6725)
  t766 = (v6695 & 0x7fffff)
  t767 = (extract<31:0>(v6832) & extract<31:0>(v6674))
  t768 = (v6834 | extract<31:0>(v6801))
  t769 = (v6842 + v6760)
  t770 = extract<31:0>((v7060 + v6733))
  t771 = extract<31:0>(v7060)
  t772 = (v7120 & 0x7fffff)
  t773 = (v7068 & 0x7fffff)
  t774 = extract<31:0>(v7143)
  t775 = (v7150 & 0x7fffff)
  t776 = (v7125 - v7133)
  t777 = (0xfffe00 + extract<31:0>(v7176))
  t778 = (extract<31:0>(v7143) + v7180)
  t779 = (0x7fffff & v7189)
  t780 = (extract<31:0>(v7220) + 0x1)
  t781 = (v7153 - v7198)
  t782 = extract<63:56>(v7266)
  t783 = extract<55:48>(v7266)
  t784 = extract<47:40>(v7266)
  t785 = extract<39:32>(v7266)
  t786 = extract<31:24>(v7266)
  t787 = extract<23:16>(v7266)
  t788 = extract<15:8>(v7266)
  t789 = extract<63:56>(v6987)
  t790 = extract<55:48>(v6987)
  t791 = extract<47:40>(v6987)
  t792 = extract<39:32>(v6987)
  t793 = extract<31:24>(v6987)
  t794 = extract<23:16>(v6987)
  t795 = extract<15:8>(v6987)
  t796 = (v7180 & 0x7fffff)
  t797 = (extract<31:0>(v7317) & extract<31:0>(v7176))
  t798 = (v7319 | extract<31:0>(v7301))
  t799 = (v7327 + v7227)
  t800 = extract<63:56>(v7493)
  t801 = extract<55:48>(v7493)
  t802 = extract<47:40>(v7493)
  t803 = extract<39:32>(v7493)
  t804 = extract<31:24>(v7493)
  t805 = extract<23:16>(v7493)
  t806 = extract<15:8>(v7493)
  t807 = extract<63:56>(v7805)
  t808 = extract<55:48>(v7805)
  t809 = extract<47:40>(v7805)
  t810 = extract<39:32>(v7805)
  t811 = extract<31:24>(v7805)
  t812 = extract<23:16>(v7805)
  t813 = extract<15:8>(v7805)
  t814 = (v8439 - v8446)
  t815 = (extract<31:0>(v8465) & extract<31:0>(v8388))
  t816 = (v8808 - v8815)
  t817 = (0x1 & ((v8692 == 1) ? 0x1 : 0x0))
  t818 = zext<?>(v8834)
  t819 = (extract<31:0>(v8832) & v8835)
  t820 = extract<63:56>(v8970)
  t821 = extract<55:48>(v8970)
  t822 = extract<47:40>(v8970)
  t823 = extract<39:32>(v8970)
  t824 = extract<31:24>(v8970)
  t825 = extract<23:16>(v8970)
  t826 = extract<15:8>(v8970)
  t827 = extract<63:56>(v8997)
  t828 = extract<55:48>(v8997)
  t829 = extract<47:40>(v8997)
  t830 = extract<39:32>(v8997)
  t831 = extract<31:24>(v8997)
  t832 = extract<23:16>(v8997)
  t833 = extract<15:8>(v8997)
  t834 = extract<63:56>(v9114)
  t835 = extract<55:48>(v9114)
  t836 = extract<47:40>(v9114)
  t837 = extract<39:32>(v9114)
  t838 = extract<31:24>(v9114)
  t839 = extract<23:16>(v9114)
  t840 = extract<15:8>(v9114)
  t841 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7502, v7503, v7504, v7505, v7506, v7507, v7508, v7509)
  t842 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t843 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t844 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t845 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v9048, v9049, v9050, v9051, v9052, v9053, v9054, v9055)
  t846 = concat(v7291, v7292, v7293, v7294, v7295, v7296, v7297, v7298, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t847 = concat(v9017, v9018, v9019, v9020, v9021, v9022, v9023, v9024, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t848 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t849 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t850 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7269, v7270, v7271, v7272, v7273, v7274, v7275, v7276)
  t851 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v9006, v9007, v9008, v9009, v9010, v9011, v9012, v9013)
  t852 = extract<63:56>(v10018)
  t853 = extract<55:48>(v10018)
  t854 = extract<47:40>(v10018)
  t855 = extract<39:32>(v10018)
  t856 = extract<31:24>(v10018)
  t857 = extract<23:16>(v10018)
  t858 = extract<15:8>(v10018)
  t859 = extract<63:56>(v10039)
  t860 = extract<55:48>(v10039)
  t861 = extract<47:40>(v10039)
  t862 = extract<39:32>(v10039)
  t863 = extract<31:24>(v10039)
  t864 = extract<23:16>(v10039)
  t865 = extract<15:8>(v10039)
  t866 = extract<63:56>(v9173)
  t867 = extract<55:48>(v9173)
  t868 = extract<47:40>(v9173)
  t869 = extract<39:32>(v9173)
  t870 = extract<31:24>(v9173)
  t871 = extract<23:16>(v9173)
  t872 = extract<15:8>(v9173)
  t873 = extract<63:56>(v10100)
  t874 = extract<55:48>(v10100)
  t875 = extract<47:40>(v10100)
  t876 = extract<39:32>(v10100)
  t877 = extract<31:24>(v10100)
  t878 = extract<23:16>(v10100)
  t879 = extract<15:8>(v10100)
  t880 = (v10113 - v10115)
  t881 = extract<31:0>(v10145)
  t882 = (v10151 & 0x1fffff)
  t883 = extract<31:0>((0x60 + v10145))
  t884 = (v10162 & 0x1fffff)
  t885 = extract<31:0>(v10175)
  t886 = (v10182 & 0x1fffff)
  t887 = (v10165 - v10154)
  t888 = (extract<31:0>(v10175) + zext<?>(v10195))
  t889 = (v10201 & 0x1fffff)
  t890 = extract<31:0>(v10236)
  t891 = (v10243 & 0x1fffff)
  t892 = (v10212 - v10185)
  t893 = (extract<31:0>(v10236) + zext<?>(v10256))
  t894 = (0x1fffff & v10262)
  t895 = (v10246 - v10271)
  t896 = ((((~(v10311) & ~(v10315)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v10302))
  t897 = zext<?>(v10326)
  t898 = extract<63:56>(v10113)
  t899 = extract<55:48>(v10113)
  t900 = extract<47:40>(v10113)
  t901 = extract<39:32>(v10113)
  t902 = extract<31:24>(v10113)
  t903 = extract<23:16>(v10113)
  t904 = extract<15:8>(v10113)
  t905 = extract<63:56>(v10380)
  t906 = extract<55:48>(v10380)
  t907 = extract<47:40>(v10380)
  t908 = extract<39:32>(v10380)
  t909 = extract<31:24>(v10380)
  t910 = extract<23:16>(v10380)
  t911 = extract<15:8>(v10380)
  t912 = (v10721 - v10728)
  t913 = (extract<31:0>(v10747) & extract<31:0>(v10670))
  t914 = extract<31:0>(v10113)
  t915 = (v10946 & extract<31:0>(v10132))
  t916 = extract<63:56>(v11020)
  t917 = extract<55:48>(v11020)
  t918 = extract<47:40>(v11020)
  t919 = extract<39:32>(v11020)
  t920 = extract<31:24>(v11020)
  t921 = extract<23:16>(v11020)
  t922 = extract<15:8>(v11020)
  t923 = extract<63:56>(v11061)
  t924 = extract<55:48>(v11061)
  t925 = extract<47:40>(v11061)
  t926 = extract<39:32>(v11061)
  t927 = extract<31:24>(v11061)
  t928 = extract<23:16>(v11061)
  t929 = extract<15:8>(v11061)
  t930 = (v11092 - v11099)
  t931 = ((((~(v10126) & ~(v10130)) == 1) ? 0x1 : 0x0) & ((v10976 == 1) ? 0x1 : 0x0))
  t932 = zext<?>(v11118)
  t933 = (extract<31:0>(v11116) & v11119)
  t934 = extract<63:56>(v11254)
  t935 = extract<55:48>(v11254)
  t936 = extract<47:40>(v11254)
  t937 = extract<39:32>(v11254)
  t938 = extract<31:24>(v11254)
  t939 = extract<23:16>(v11254)
  t940 = extract<15:8>(v11254)
  t941 = extract<63:56>(v11281)
  t942 = extract<55:48>(v11281)
  t943 = extract<47:40>(v11281)
  t944 = extract<39:32>(v11281)
  t945 = extract<31:24>(v11281)
  t946 = extract<23:16>(v11281)
  t947 = extract<15:8>(v11281)
  t948 = extract<63:56>(v11353)
  t949 = extract<55:48>(v11353)
  t950 = extract<47:40>(v11353)
  t951 = extract<39:32>(v11353)
  t952 = extract<31:24>(v11353)
  t953 = extract<23:16>(v11353)
  t954 = extract<15:8>(v11353)
  t955 = extract<63:56>(v11398)
  t956 = extract<55:48>(v11398)
  t957 = extract<47:40>(v11398)
  t958 = extract<39:32>(v11398)
  t959 = extract<31:24>(v11398)
  t960 = extract<23:16>(v11398)
  t961 = extract<15:8>(v11398)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14020c9fc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426a0dc0: mov rbp, rsp
    rbp = v2770;

    // 0x1426a0dca: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426a0dd5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426a0dde: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1426a0de7: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1426a0df6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1426a0e05: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1426a0e74: mov rcx, r11
    rcx = v2922;

    // 0x1426a0e7e: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1426a0e8d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1426a0e9c: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1426a0eb5: mov rdi, rsi
    rdi = v2844;

    // 0x1426a0ebb: mov rdx, r8
    rdx = v2930;

    // 0x1426a0edb: lea edi, [r9 + rcx]
    rdi = t1;

    // 0x1426a0ee4: and edi, eax
    rdi = t2;

    // 0x1426a0ee6: mov r8, r9
    r8 = v2991;

    // 0x1426a0ee9: mov r10, r9
    r10 = v2991;

    // 0x1426a0eec: shr r8, 0x17
    r8 = t3;

    // 0x1426a0ef4: setb bl
    rbx = t4;

    // 0x1426a0ef7: add r8d, ebx
    r8 = t5;

    // 0x1426a0efa: mov rcx, r8
    rcx = v3102;

    // 0x1426a0efd: shl rcx, 0x17
    rcx = t6;

    // 0x1426a0f01: or rdi, rcx
    rdi = t7;

    // 0x1426a0f04: mov rcx, r9
    rcx = v2991;

    // 0x1426a0f07: shr rcx, 0x2e
    rcx = t8;

    // 0x1426a0f15: sete r9b
    r9 = t9;

    // 0x1426a0f19: and r9d, ebx
    r9 = t10;

    // 0x1426a0f1c: add r9d, ecx
    r9 = t11;

    // 0x1426a0f1f: shl r9, 0x2e
    r9 = t12;

    // 0x1426a0f2d: and rdi, rcx
    rdi = t13;

    // 0x1426a0f30: or rdi, r9
    rdi = t14;

    // 0x1426a0f3d: mov r8, r10
    r8 = v3075;

    // 0x1426a0f40: xor r10, r9
    r10 = t15;

    // 0x1426a0f43: imul r10, r9
    r10 = t16;

    // 0x1426a0f47: mov rcx, r10
    rcx = v3202;

    // 0x1426a0f4a: shr rcx, 0x3c
    rcx = t17;

    // 0x1426a0f4e: mov rax, r10
    rax = v3202;

    // 0x1426a0f51: shr rax, 0x20
    rax = t18;

    // 0x1426a0f55: shr rax, cl
    rax = t19;

    // 0x1426a0f58: xor rax, r10
    rax = t20;

    // 0x1426a0f65: mov r14, r8
    r14 = v3193;

    // 0x1426a0f68: xor r14, rbx
    r14 = t21;

    // 0x1426a0f6b: imul r14, rbx
    r14 = t22;

    // 0x1426a0f6f: mov rcx, r14
    rcx = v3249;

    // 0x1426a0f72: shr rcx, 0x3c
    rcx = t23;

    // 0x1426a0f76: mov r10, r14
    r10 = v3249;

    // 0x1426a0f79: shr r10, 0x20
    r10 = t24;

    // 0x1426a0f7d: shr r10, cl
    r10 = t25;

    // 0x1426a0f80: imul rax, r9
    rax = t26;

    // 0x1426a0f84: xor r10, r14
    r10 = t27;

    // 0x1426a0f87: imul r10, rbx
    r10 = t28;

    // 0x1426a0f8b: xor r10, rax
    r10 = t29;

    // 0x1426a0f98: mov rbx, r8
    rbx = v3193;

    // 0x1426a0f9f: xor rbx, r9
    rbx = t30;

    // 0x1426a0fa2: imul rbx, r9
    rbx = t31;

    // 0x1426a0fa6: mov rcx, rbx
    rcx = v3322;

    // 0x1426a0fa9: shr rcx, 0x3c
    rcx = t32;

    // 0x1426a0fad: mov r14, rbx
    r14 = v3322;

    // 0x1426a0fb0: shr r14, 0x20
    r14 = t33;

    // 0x1426a0fb4: shr r14, cl
    r14 = t34;

    // 0x1426a0fc1: xor rcx, r10
    rcx = t35;

    // 0x1426a0fc4: xor r14, rbx
    r14 = t36;

    // 0x1426a0fc7: imul r14, r9
    r14 = t37;

    // 0x1426a0fcb: xor r14, rax
    r14 = t38;

    // 0x1426a0fdc: xor r10, r14
    r10 = t39;

    // 0x1426a0fdf: mov r9, rdi
    r9 = v3184;

    // 0x1426a0fe2: sub r9, rdx
    r9 = t40;

    // 0x1426a0fe7: or r10, rcx
    r10 = t41;

    // 0x1426a0fea: sete bl
    rbx = t42;

    // 0x1426a0ff7: mov r14, r8
    r14 = v3193;

    // 0x1426a0ffa: xor r14, r10
    r14 = t43;

    // 0x1426a0ffd: imul r14, r10
    r14 = t44;

    // 0x1426a1001: mov rcx, r14
    rcx = v3435;

    // 0x1426a1004: shr rcx, 0x3c
    rcx = t45;

    // 0x1426a1008: mov r15, r14
    r15 = v3435;

    // 0x1426a100b: shr r15, 0x20
    r15 = t46;

    // 0x1426a100f: shr r15, cl
    r15 = t47;

    // 0x1426a1016: mov r8, rdx
    r8 = v3023;

    // 0x1426a1019: xor r15, r14
    r15 = t48;

    // 0x1426a101c: imul r15, r10
    r15 = t49;

    // 0x1426a1020: xor r15, rax
    r15 = t50;

    // 0x1426a1035: sete cl
    rcx = t51;

    // 0x1426a1038: and ecx, ebx
    rcx = t52;

    // 0x1426a1041: mov rax, rdx
    rax = v3517;

    // 0x1426a1044: sub rax, rdi
    rax = t53;

    // 0x1426a1047: imul rax, rcx
    rax = t54;

    // 0x1426a104b: mov r15, rcx
    r15 = v3510;

    // 0x1426a1052: add rax, r9
    rax = t55;

    // 0x1426a1059: mov rax, qword ptr [rax + r8]
    rax = v2922;

    // 0x1426a105d: mov r11, r8
    r11 = v3475;

    // 0x1426a106a: mov r9, rax
    r9 = v3558;

    // 0x1426a1074: mov rcx, r9
    rcx = v3573;

    // 0x1426a107b: mov rsi, r9
    rsi = v3573;

    // 0x1426a1096: mov r9, rax
    r9 = v3558;

    // 0x1426a1099: mov rbx, rax
    rbx = v3558;

    // 0x1426a10a3: mov rcx, r9
    rcx = v3626;

    // 0x1426a10aa: mov r10, r9
    r10 = v3626;

    // 0x1426a10be: mov r8, rsi
    r8 = v3609;

    // 0x1426a10ce: mov rsi, rax
    rsi = v3677;

    // 0x1426a10e2: mov rax, rbx
    rax = v3617;

    // 0x1426a10e9: mov r9, rbx
    r9 = v3617;

    // 0x1426a10f3: mov rcx, r9
    rcx = v3721;

    // 0x1426a10fa: mov r10, r9
    r10 = v3721;

    // 0x1426a1126: mov r13, qword ptr [rbp - 0x90]
    r13 = v2831;

    // 0x1426a112d: mov rdi, r13
    rdi = v3799;

    // 0x1426a1148: mov r10, rax
    r10 = v3699;

    // 0x1426a1152: mov rcx, r10
    rcx = v3846;

    // 0x1426a1159: mov r14, r10
    r14 = v3846;

    // 0x1426a118f: or ecx, r15d
    rcx = t52;

    // 0x1426a1196: imul r9, rcx
    r9 = t56;

    // 0x1426a119a: lea rax, [rdi + r9]
    rax = t57;

    // 0x1426a119e: add rax, -0x38
    rax = t58;

    // 0x1426a11a2: mov r11, qword ptr [rbp - 0x38]
    r11 = v2890;

    // 0x1426a11b2: imul r9, rcx
    r9 = t59;

    // 0x1426a11b6: lea rax, [rdi + r9]
    rax = t60;

    // 0x1426a11ba: add rax, -0x40
    rax = t61;

    // 0x1426a11c6: mov rax, qword ptr [rbp - 0x30]
    rax = v2818;

    // 0x1426a11ca: mov r15d, eax
    r15 = t62;

    // 0x1426a11d3: and r15d, r8d
    r15 = t63;

    // 0x1426a11d6: mov r9d, eax
    r9 = t64;

    // 0x1426a11d9: and r9d, 0x1894a5
    r9 = t65;

    // 0x1426a11e0: add r9d, r9d
    r9 = t66;

    // 0x1426a11ea: lea r12d, [rax + 0x5894a5]
    r12 = t67;

    // 0x1426a11f1: and r12d, r8d
    r12 = t68;

    // 0x1426a11f4: neg r9d
    r9 = t69;

    // 0x1426a11f7: lea esi, [rax + r9]
    rsi = t70;

    // 0x1426a11fb: add esi, 0x5894a5
    rsi = t71;

    // 0x1426a1201: and esi, r8d
    rsi = t72;

    // 0x1426a1204: mov r9, rax
    r9 = v4006;

    // 0x1426a1207: shr r9, 0x17
    r9 = t73;

    // 0x1426a120b: mov ebx, r9d
    rbx = t74;

    // 0x1426a120e: and ebx, r8d
    rbx = t75;

    // 0x1426a1211: mov r10, rax
    r10 = v4006;

    // 0x1426a1214: mov r13, rax
    r13 = v4006;

    // 0x1426a1217: shr r10, 0x16
    r10 = t76;

    // 0x1426a121b: and r10d, 0x780701
    r10 = t77;

    // 0x1426a1228: seta r14b
    r14 = t78;

    // 0x1426a122f: adc r9d, 0x3c0380
    r9 = t79;

    // 0x1426a1236: mov r15d, r9d
    r15 = t79;

    // 0x1426a1239: sub r15d, r10d
    r15 = t80;

    // 0x1426a123c: sub r15d, r14d
    r15 = t81;

    // 0x1426a123f: mov r12d, r15d
    r12 = t81;

    // 0x1426a1242: shl r15, 0x17
    r15 = t82;

    // 0x1426a1246: or rsi, r15
    rsi = t83;

    // 0x1426a1249: and r12d, r8d
    r12 = t84;

    // 0x1426a124c: mov r15, rax
    r15 = v4006;

    // 0x1426a124f: shr r15, 0x2e
    r15 = t85;

    // 0x1426a1253: shr r13, 0x2d
    r13 = t86;

    // 0x1426a1257: and r13d, 0x17236
    r13 = t87;

    // 0x1426a125e: and r9d, r8d
    r9 = t88;

    // 0x1426a1266: seta al
    rax = t89;

    // 0x1426a1269: add r10d, r14d
    r10 = t90;

    // 0x1426a126c: neg r10d
    r10 = t91;

    // 0x1426a1279: sete r12b
    r12 = t92;

    // 0x1426a127d: and r12d, r14d
    r12 = t93;

    // 0x1426a1280: or r12d, eax
    r12 = t94;

    // 0x1426a1283: or r12d, r13d
    r12 = t95;

    // 0x1426a1289: adc r15d, 0
    r15 = t96;

    // 0x1426a128d: sub r15d, r12d
    r15 = t97;

    // 0x1426a1290: add r15d, 0xb91b
    r15 = t98;

    // 0x1426a1297: shl r15, 0x2e
    r15 = t99;

    // 0x1426a12a5: and rsi, rax
    rsi = t100;

    // 0x1426a12a8: or rsi, r15
    rsi = t101;

    // 0x1426a12bc: mov r15, qword ptr [rbp - 0x70]
    r15 = v2857;

    // 0x1426a12cd: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2844;

    // 0x1426a12e2: imul rax, rcx
    rax = t102;

    // 0x1426a12ea: imul rdx, rcx
    rdx = t103;

    // 0x1426a12ee: lea r12, [rdi + rax]
    r12 = t104;

    // 0x1426a12f2: add r12, -0x48
    r12 = t105;

    // 0x1426a12f6: lea r14, [rdi + rdx]
    r14 = t106;

    // 0x1426a12fa: add r14, -0x60
    r14 = t107;

    // 0x1426a1315: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2978;

    // 0x1426a131c: mov r9, rbx
    r9 = v4476;

    // 0x1426a131f: xor r9, rdi
    r9 = v4474;

    // 0x1426a1326: mov rcx, r9
    rcx = v4487;

    // 0x1426a132d: mov rdx, r9
    rdx = v4487;

    // 0x1426a135f: mov rdi, rbx
    rdi = v4476;

    // 0x1426a1362: mov rsi, rbx
    rsi = v4476;

    // 0x1426a1365: xor rdi, rax
    rdi = v4556;

    // 0x1426a136c: mov rcx, rdi
    rcx = v4569;

    // 0x1426a1373: mov r10, rdi
    r10 = v4569;

    // 0x1426a137a: shr r10, cl
    r10 = v4584;

    // 0x1426a1391: xor rbx, rax
    rbx = v4616;

    // 0x1426a1398: mov rcx, rbx
    rcx = v4625;

    // 0x1426a139f: mov r9, rbx
    r9 = v4625;

    // 0x1426a13ca: mov r10, rsi
    r10 = v4560;

    // 0x1426a13cd: xor r10, rax
    r10 = v4682;

    // 0x1426a13d4: mov rcx, r10
    rcx = v4693;

    // 0x1426a13db: mov rbx, r10
    rbx = v4693;

    // 0x1426a1409: mov r13, r11
    r13 = v3958;

    // 0x1426a1434: mov r9, rsi
    r9 = v4560;

    // 0x1426a1437: xor r9, rax
    r9 = v4806;

    // 0x1426a143e: mov rcx, r9
    rcx = v4817;

    // 0x1426a1445: mov r10, r9
    r10 = v4817;

    // 0x1426a1474: mov r12, rax
    r12 = v4885;

    // 0x1426a1493: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2805;

    // 0x1426a1497: mov rax, rsi
    rax = v4912;

    // 0x1426a149a: xor rax, r9
    rax = t108;

    // 0x1426a149d: imul rax, r9
    rax = t109;

    // 0x1426a14a1: mov rcx, rax
    rcx = v4923;

    // 0x1426a14a4: shr rcx, 0x3c
    rcx = t110;

    // 0x1426a14a8: mov rdi, rax
    rdi = v4923;

    // 0x1426a14ab: shr rdi, 0x20
    rdi = t111;

    // 0x1426a14af: shr rdi, cl
    rdi = t112;

    // 0x1426a14b2: xor rdi, rax
    rdi = t113;

    // 0x1426a14bf: mov rbx, rsi
    rbx = v4912;

    // 0x1426a14c2: xor rbx, rax
    rbx = t114;

    // 0x1426a14c5: imul rbx, rax
    rbx = t115;

    // 0x1426a14c9: mov rcx, rbx
    rcx = v4970;

    // 0x1426a14cc: shr rcx, 0x3c
    rcx = t116;

    // 0x1426a14d0: mov r10, rbx
    r10 = v4970;

    // 0x1426a14d3: shr r10, 0x20
    r10 = t117;

    // 0x1426a14d7: shr r10, cl
    r10 = t118;

    // 0x1426a14da: imul rdi, r9
    rdi = t119;

    // 0x1426a14de: xor r10, rbx
    r10 = t120;

    // 0x1426a14e1: imul r10, rax
    r10 = t121;

    // 0x1426a14e5: xor r10, rdi
    r10 = t122;

    // 0x1426a14f2: mov r9, rsi
    r9 = v4912;

    // 0x1426a14f5: xor r9, rax
    r9 = t123;

    // 0x1426a14f8: imul r9, rax
    r9 = t124;

    // 0x1426a14fc: mov rcx, r9
    rcx = v5032;

    // 0x1426a14ff: shr rcx, 0x3c
    rcx = t125;

    // 0x1426a1503: mov rbx, r9
    rbx = v5032;

    // 0x1426a1506: shr rbx, 0x20
    rbx = t126;

    // 0x1426a150a: shr rbx, cl
    rbx = t127;

    // 0x1426a1517: xor rcx, r10
    rcx = t128;

    // 0x1426a151a: xor rbx, r9
    rbx = t129;

    // 0x1426a151d: imul rbx, rax
    rbx = t130;

    // 0x1426a1521: xor rbx, rdi
    rbx = t131;

    // 0x1426a152e: xor rax, rbx
    rax = t132;

    // 0x1426a1548: sub r9, r12
    r9 = v5119;

    // 0x1426a154f: or rax, rcx
    rax = t133;

    // 0x1426a1552: sete al
    rax = t134;

    // 0x1426a155f: mov rbx, rsi
    rbx = v4912;

    // 0x1426a1562: xor rbx, r10
    rbx = t135;

    // 0x1426a1565: imul rbx, r10
    rbx = t136;

    // 0x1426a1569: mov rcx, rbx
    rcx = v5153;

    // 0x1426a156c: shr rcx, 0x3c
    rcx = t137;

    // 0x1426a1570: mov r14, rbx
    r14 = v5153;

    // 0x1426a1573: shr r14, 0x20
    r14 = t138;

    // 0x1426a1577: shr r14, cl
    r14 = t139;

    // 0x1426a157a: xor r14, rbx
    r14 = t140;

    // 0x1426a157d: imul r14, r10
    r14 = t141;

    // 0x1426a1583: xor r14, rdi
    r14 = t142;

    // 0x1426a1595: sete cl
    rcx = t143;

    // 0x1426a1598: mov r10, rcx
    r10 = v5224;

    // 0x1426a15a5: xor rsi, rax
    rsi = t144;

    // 0x1426a15a8: imul rsi, rax
    rsi = t145;

    // 0x1426a15ac: mov rcx, rsi
    rcx = v5237;

    // 0x1426a15af: shr rcx, 0x3c
    rcx = t146;

    // 0x1426a15b3: mov rbx, rsi
    rbx = v5237;

    // 0x1426a15b6: shr rbx, 0x20
    rbx = t147;

    // 0x1426a15ba: shr rbx, cl
    rbx = t148;

    // 0x1426a15c7: xor rbx, rsi
    rbx = t149;

    // 0x1426a15ca: imul rbx, rax
    rbx = t150;

    // 0x1426a15ce: xor rbx, rdi
    rbx = t151;

    // 0x1426a15d8: mov rcx, rbx
    rcx = v5297;

    // 0x1426a15db: sub rcx, r12
    rcx = v5315;

    // 0x1426a15de: sub rcx, r9
    rcx = v5317;

    // 0x1426a15eb: add rdi, rcx
    rdi = t152;

    // 0x1426a15f2: add rdi, r9
    rdi = v5129;

    // 0x1426a15ff: sub r10, rdi
    r10 = v5355;

    // 0x1426a1602: sub r10, r12
    r10 = v5357;

    // 0x1426a160f: mov r14, qword ptr [rbp - 0x78]
    r14 = v3617;

    // 0x1426a1613: mov rax, r14
    rax = v5375;

    // 0x1426a161d: mov rcx, rax
    rcx = v5386;

    // 0x1426a1624: mov rdx, rax
    rdx = v5386;

    // 0x1426a1631: mov rbx, rdx
    rbx = v5415;

    // 0x1426a163e: mov r9, r14
    r9 = v5375;

    // 0x1426a1648: mov rcx, r9
    rcx = v5435;

    // 0x1426a164f: mov rdx, r9
    rdx = v5435;

    // 0x1426a1672: mov r8, r14
    r8 = v5375;

    // 0x1426a167c: mov rcx, r8
    rcx = v5497;

    // 0x1426a1683: mov rax, r8
    rax = v5497;

    // 0x1426a16a1: mov r8, r14
    r8 = v5375;

    // 0x1426a16ab: mov rcx, r8
    rcx = v5555;

    // 0x1426a16b2: mov r9, r8
    r9 = v5555;

    // 0x1426a16ed: mov r8, r14
    r8 = v5375;

    // 0x1426a16f7: mov rcx, r8
    rcx = v5638;

    // 0x1426a16fe: mov r9, r8
    r9 = v5638;

    // 0x1426a171f: mov r11, r15
    r11 = v4387;

    // 0x1426a1738: mov r15, qword ptr [rbp - 0x28]
    r15 = v3917;

    // 0x1426a173f: mov rdx, rbx
    rdx = v5468;

    // 0x1426a1742: sub rdx, r12
    rdx = v5740;

    // 0x1426a1749: sub rdx, rdi
    rdx = v5742;

    // 0x1426a174c: sub rdx, r10
    rdx = v5761;

    // 0x1426a176b: or ecx, dword ptr [rbp - 0x18]
    rcx = t52;

    // 0x1426a1771: mov rbx, rcx
    rbx = v5809;

    // 0x1426a177e: mov r8, qword ptr [rbp - 0x68]
    r8 = v3193;

    // 0x1426a1782: xor r8, rsi
    r8 = t153;

    // 0x1426a1785: imul r8, rsi
    r8 = t154;

    // 0x1426a1789: mov rcx, r8
    rcx = v5829;

    // 0x1426a178c: shr rcx, 0x3c
    rcx = t155;

    // 0x1426a1790: mov r9, r8
    r9 = v5829;

    // 0x1426a1793: shr r9, 0x20
    r9 = t156;

    // 0x1426a1797: shr r9, cl
    r9 = t157;

    // 0x1426a179a: xor r9, r8
    r9 = t158;

    // 0x1426a179d: imul r9, rsi
    r9 = t159;

    // 0x1426a17a1: xor r9, qword ptr [rbp - 0x50]
    r9 = t160;

    // 0x1426a17ac: sub r9, r12
    r9 = v5869;

    // 0x1426a17b3: mov rcx, r9
    rcx = v5887;

    // 0x1426a17b6: sub rcx, rdi
    rcx = v5906;

    // 0x1426a17b9: sub rcx, r10
    rcx = v5908;

    // 0x1426a17bc: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x1426a17c3: add rsi, r12
    rsi = v5924;

    // 0x1426a17ca: add rdi, rsi
    rdi = v5926;

    // 0x1426a17cd: add rdi, r10
    rdi = v5945;

    // 0x1426a17d0: sub rcx, rdx
    rcx = v5916;

    // 0x1426a17d3: add rdi, rdx
    rdi = v5953;

    // 0x1426a17ed: add rcx, rsi
    rcx = t161;

    // 0x1426a17f4: mov r12, rbx
    r12 = v5816;

    // 0x1426a17fb: add rdx, rcx
    rdx = v5979;

    // 0x1426a180e: mov r9, qword ptr [rbp - 0x30]
    r9 = v2818;

    // 0x1426a1812: mov rsi, r9
    rsi = v6050;

    // 0x1426a1815: shr rsi, 8
    rsi = t162;

    // 0x1426a181e: mov edi, esi
    rdi = t163;

    // 0x1426a1820: and edi, ecx
    rdi = t164;

    // 0x1426a1822: add edi, edi
    rdi = t165;

    // 0x1426a1824: neg edi
    rdi = t166;

    // 0x1426a1826: add edi, esi
    rdi = t167;

    // 0x1426a1828: add edi, 0x1c05894
    rdi = t168;

    // 0x1426a182e: lea ebx, [rsi + rcx]
    rbx = t169;

    // 0x1426a1837: and ebx, r8d
    rbx = t170;

    // 0x1426a183a: and r8d, edi
    r8 = t171;

    // 0x1426a183d: shl rdi, 8
    rdi = t172;

    // 0x1426a1844: or rdx, rdi
    rdx = t173;

    // 0x1426a1847: mov rsi, r9
    rsi = v6050;

    // 0x1426a184a: shr rsi, 0x26
    rsi = t174;

    // 0x1426a184e: mov rdi, r9
    rdi = v6050;

    // 0x1426a1851: mov r10, r9
    r10 = v6050;

    // 0x1426a1854: shr rdi, 0x25
    rdi = t175;

    // 0x1426a1858: and edi, 0x17236f0
    rdi = t176;

    // 0x1426a1864: seta r9b
    r9 = t177;

    // 0x1426a1868: or r9d, edi
    r9 = t178;

    // 0x1426a186d: adc esi, 0
    rsi = t179;

    // 0x1426a1877: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3960;

    // 0x1426a187f: sub esi, r9d
    rsi = t180;

    // 0x1426a188c: and rcx, rdx
    rcx = t181;

    // 0x1426a188f: add esi, 0xb91b78
    rsi = t182;

    // 0x1426a1895: shl rsi, 0x26
    rsi = t183;

    // 0x1426a1899: or rcx, rsi
    rcx = t184;

    // 0x1426a189c: mov rdx, r10
    rdx = v6158;

    // 0x1426a189f: sub rdx, rcx
    rdx = t185;

    // 0x1426a18b2: mov rax, r12
    rax = v6001;

    // 0x1426a18b9: or rax, r15
    rax = v5733;

    // 0x1426a18c0: or rsi, rax
    rsi = v6303;

    // 0x1426a18ca: imul rdx, rsi
    rdx = v6275;

    // 0x1426a18ce: add rdx, rcx
    rdx = t186;

    // 0x1426a18e3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2831;

    // 0x1426a18ee: mov r13, qword ptr [rbp - 0x20]
    r13 = v5106;

    // 0x1426a18f2: or r13, qword ptr [rbp - 0x80]
    r13 = v5268;

    // 0x1426a18fa: or r13, qword ptr [rbp - 0x10]
    r13 = v5714;

    // 0x1426a1914: add r11, rcx
    r11 = v6388;

    // 0x1426a1921: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3193;

    // 0x1426a1925: mov r8, rsi
    r8 = v6441;

    // 0x1426a1928: xor r8, rdx
    r8 = t187;

    // 0x1426a192b: imul r8, rdx
    r8 = t188;

    // 0x1426a192f: mov rcx, r8
    rcx = v6452;

    // 0x1426a1932: shr rcx, 0x3c
    rcx = t189;

    // 0x1426a1936: mov rdi, r8
    rdi = v6452;

    // 0x1426a1939: shr rdi, 0x20
    rdi = t190;

    // 0x1426a193d: shr rdi, cl
    rdi = t191;

    // 0x1426a1944: xor rdi, r8
    rdi = t192;

    // 0x1426a1947: imul rdi, rdx
    rdi = t193;

    // 0x1426a1955: mov r8, rsi
    r8 = v6441;

    // 0x1426a1958: xor r8, rax
    r8 = t194;

    // 0x1426a195b: imul r8, rax
    r8 = t195;

    // 0x1426a195f: mov rcx, r8
    rcx = v6507;

    // 0x1426a1962: shr rcx, 0x3c
    rcx = t196;

    // 0x1426a1966: mov r9, r8
    r9 = v6507;

    // 0x1426a1969: shr r9, 0x20
    r9 = t197;

    // 0x1426a196d: shr r9, cl
    r9 = t198;

    // 0x1426a1970: xor r9, r8
    r9 = t199;

    // 0x1426a1973: imul r9, rax
    r9 = t200;

    // 0x1426a1977: xor r9, rdi
    r9 = t201;

    // 0x1426a1984: xor rax, r9
    rax = t202;

    // 0x1426a1991: add rcx, rax
    rcx = t203;

    // 0x1426a199e: add rsi, r13
    rsi = v6573;

    // 0x1426a19a5: add r11, rsi
    r11 = v6431;

    // 0x1426a19a8: mov rax, rbx
    rax = v6386;

    // 0x1426a19b6: lea edi, [rcx + rbx]
    rdi = t204;

    // 0x1426a19b9: and edi, edx
    rdi = t205;

    // 0x1426a19bb: mov r8, rbx
    r8 = v6386;

    // 0x1426a19c5: mov r10, r8
    r10 = v6621;

    // 0x1426a19d1: mov r12, rcx
    r12 = v6565;

    // 0x1426a19d4: shr r12, 0x17
    r12 = t206;

    // 0x1426a19de: seta r8b
    r8 = t207;

    // 0x1426a19e2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3991;

    // 0x1426a19e6: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4367;

    // 0x1426a19f8: mov r14, r15
    r14 = v6680;

    // 0x1426a19fb: add r12d, r8d
    r12 = t208;

    // 0x1426a19fe: lea r15d, [r12 + r10]
    r15 = t209;

    // 0x1426a1a02: mov edx, r15d
    rdx = t209;

    // 0x1426a1a05: shl r15, 0x17
    r15 = t210;

    // 0x1426a1a09: or rdi, r15
    rdi = t211;

    // 0x1426a1a12: and edx, r10d
    rdx = t212;

    // 0x1426a1a15: mov r15, rax
    r15 = v6595;

    // 0x1426a1a20: shr rcx, 0x2e
    rcx = t213;

    // 0x1426a1a24: add ecx, eax
    rcx = t214;

    // 0x1426a1a2a: mov rdx, r14
    rdx = v6693;

    // 0x1426a1a2d: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4408;

    // 0x1426a1a31: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4760;

    // 0x1426a1a3c: seta al
    rax = t215;

    // 0x1426a1a3f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4526;

    // 0x1426a1a46: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4775;

    // 0x1426a1a5a: sete dl
    rdx = t216;

    // 0x1426a1a5d: and edx, r8d
    rdx = t217;

    // 0x1426a1a60: or edx, eax
    rdx = t218;

    // 0x1426a1a62: add edx, ecx
    rdx = t219;

    // 0x1426a1a64: shl rdx, 0x2e
    rdx = t220;

    // 0x1426a1a72: and rdi, rax
    rdi = t221;

    // 0x1426a1a75: or rdi, rdx
    rdi = t222;

    // 0x1426a1a78: mov rax, r15
    rax = v6733;

    // 0x1426a1a7b: sub rax, rdi
    rax = t223;

    // 0x1426a1a88: imul rax, rcx
    rax = t224;

    // 0x1426a1a8c: sub r13, rsi
    r13 = v6481;

    // 0x1426a1a8f: add r13, rax
    r13 = v6894;

    // 0x1426a1a92: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5816;

    // 0x1426a1a9a: add r13, r11
    r13 = v6587;

    // 0x1426a1a9d: mov rax, qword ptr [rbp - 0x100]
    rax = v3895;

    // 0x1426a1aab: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2965;

    // 0x1426a1ab2: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3617;

    // 0x1426a1ab6: sub rcx, rsi
    rcx = t225;

    // 0x1426a1ac6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6290;

    // 0x1426a1ad7: imul r14, rcx
    r14 = v6941;

    // 0x1426a1adb: add r14, rsi
    r14 = t226;

    // 0x1426a1ade: mov rax, qword ptr [rbp - 0x20]
    rax = v6394;

    // 0x1426a1ae2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2978;

    // 0x1426a1aed: mov r12, rdx
    r12 = v6997;

    // 0x1426a1b18: add rsi, rdx
    rsi = v7007;

    // 0x1426a1b1b: mov rax, r15
    rax = v6733;

    // 0x1426a1b39: xor rdx, r9
    rdx = t227;

    // 0x1426a1b46: add rcx, rdx
    rcx = t228;

    // 0x1426a1b49: lea edx, [rcx + r15]
    rdx = t229;

    // 0x1426a1b51: mov rax, rbx
    rax = v6786;

    // 0x1426a1b54: add rax, rsi
    rax = v7075;

    // 0x1426a1b60: sub rsi, rax
    rsi = v7025;

    // 0x1426a1b63: add r11, rsi
    r11 = v7041;

    // 0x1426a1b6b: mov r9d, ecx
    r9 = t230;

    // 0x1426a1b73: and r9d, ebx
    r9 = t231;

    // 0x1426a1b76: and edx, ebx
    rdx = t232;

    // 0x1426a1b78: mov rax, rcx
    rax = v7060;

    // 0x1426a1b7b: shr rax, 0x17
    rax = t233;

    // 0x1426a1b7f: mov r8d, eax
    r8 = t234;

    // 0x1426a1b82: and r8d, ebx
    r8 = t235;

    // 0x1426a1b8b: seta r10b
    r10 = t236;

    // 0x1426a1b8f: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6621;

    // 0x1426a1b96: add r15d, r10d
    r15 = t237;

    // 0x1426a1b99: add eax, r15d
    rax = t238;

    // 0x1426a1b9c: and ebx, eax
    rbx = t239;

    // 0x1426a1b9e: shl rax, 0x17
    rax = t240;

    // 0x1426a1ba2: or rdx, rax
    rdx = t241;

    // 0x1426a1ba5: shr rcx, 0x2e
    rcx = t242;

    // 0x1426a1ba9: add ecx, dword ptr [rbp - 0x58]
    rcx = t243;

    // 0x1426a1bb1: mov r9, qword ptr [rbp - 0x118]
    r9 = v2673;

    // 0x1426a1bb8: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6014;

    // 0x1426a1bc2: mov r8, qword ptr [rbp - 0x30]
    r8 = v6363;

    // 0x1426a1bd8: seta al
    rax = t244;

    // 0x1426a1be5: sete r8b
    r8 = t245;

    // 0x1426a1be9: and r8d, r10d
    r8 = t246;

    // 0x1426a1bec: or r8d, eax
    r8 = t247;

    // 0x1426a1bef: add r8d, ecx
    r8 = t248;

    // 0x1426a1bfc: and rdx, rax
    rdx = t249;

    // 0x1426a1bff: shl r8, 0x2e
    r8 = t250;

    // 0x1426a1c03: or rdx, r8
    rdx = t251;

    // 0x1426a1c10: imul rdx, rax
    rdx = t252;

    // 0x1426a1c14: sub rsi, r11
    rsi = v7100;

    // 0x1426a1c17: add rsi, rdx
    rsi = v7369;

    // 0x1426a1c1a: add rdi, r12
    rdi = v7071;

    // 0x1426a1c1d: add rdi, qword ptr [rbp - 0x60]
    rdi = v7085;

    // 0x1426a1c21: add rdi, r11
    rdi = v7116;

    // 0x1426a1c24: mov r11, qword ptr [rbp - 0x18]
    r11 = v5816;

    // 0x1426a1c2c: add rdi, rsi
    rdi = v7415;

    // 0x1426a1c40: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2857;

    // 0x1426a1c47: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2844;

    // 0x1426a1c51: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3193;

    // 0x1426a1c55: sub rdx, rax
    rdx = t253;

    // 0x1426a1c62: add rcx, rdx
    rcx = t254;

    // 0x1426a1c65: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v7471;

    // 0x1426a1c7a: add rdx, rcx
    rdx = t255;

    // 0x1426a1c91: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2792;

    // 0x1426a1c9b: sub rax, qword ptr [rbp - 0xd0]
    rax = v7523;

    // 0x1426a1caf: mov r10, qword ptr [rbp - 0x20]
    r10 = v6394;

    // 0x1426a1cb7: mov rax, qword ptr [rbp - 0x40]
    rax = v5742;

    // 0x1426a1cbb: sub rax, rcx
    rax = v7555;

    // 0x1426a1cd0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5887;

    // 0x1426a1cd4: sub rdi, rcx
    rdi = v7579;

    // 0x1426a1cd7: sub rdi, rax
    rdi = v7581;

    // 0x1426a1ce4: add rdi, r8
    rdi = t256;

    // 0x1426a1ceb: add rcx, qword ptr [rbp - 0x38]
    rcx = v5926;

    // 0x1426a1cef: add rcx, rax
    rcx = v7611;

    // 0x1426a1cff: add rax, rdi
    rax = v7629;

    // 0x1426a1d13: add rax, qword ptr [rbp - 0xe8]
    rax = t257;

    // 0x1426a1d2f: add rcx, rax
    rcx = v7680;

    // 0x1426a1d66: add rcx, rdx
    rcx = v7727;

    // 0x1426a1d6e: sub rdx, rcx
    rdx = v7723;

    // 0x1426a1d76: add rax, rsi
    rax = v7449;

    // 0x1426a1d79: add rax, rcx
    rax = v7753;

    // 0x1426a1d7c: add rax, rdx
    rax = v7761;

    // 0x1426a1d8f: mov r12, r9
    r12 = v7251;

    // 0x1426a1d99: pop rbp
    rbp = v2057;

    // 0x1428b795b: mov rbp, rsp
    rbp = v7810;

    // 0x1428b7962: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v6920;

    // 0x1428b796e: mov r9, qword ptr [r12 + 0x198]
    r9 = v7637;

    // 0x1428b798a: mov r11, qword ptr [r12 + 0xe8]
    r11 = v6987;

    // 0x1428b79b1: mov r8, rax
    r8 = v7877;

    // 0x1428b79cf: mov r10, rax
    r10 = v7877;

    // 0x1428b7a0c: btr rdi, 0x3f
    rdi = v8015;

    // 0x1428b7a18: add rdi, rax
    rdi = v8060;

    // 0x1428b7a47: mov rsi, r11
    rsi = v7866;

    // 0x1428b7a4a: xor rsi, rdx
    rsi = t258;

    // 0x1428b7a4d: imul rsi, rdx
    rsi = t259;

    // 0x1428b7a51: mov rcx, rsi
    rcx = v8128;

    // 0x1428b7a54: shr rcx, 0x3c
    rcx = t260;

    // 0x1428b7a58: mov rax, rsi
    rax = v8128;

    // 0x1428b7a5b: shr rax, 0x20
    rax = t261;

    // 0x1428b7a5f: shr rax, cl
    rax = t262;

    // 0x1428b7a62: xor rax, rsi
    rax = t263;

    // 0x1428b7a6f: mov r14, r11
    r14 = v7866;

    // 0x1428b7a72: xor r14, rbx
    r14 = t264;

    // 0x1428b7a75: imul r14, rbx
    r14 = t265;

    // 0x1428b7a79: mov rcx, r14
    rcx = v8175;

    // 0x1428b7a7c: shr rcx, 0x3c
    rcx = t266;

    // 0x1428b7a80: mov rsi, r14
    rsi = v8175;

    // 0x1428b7a83: shr rsi, 0x20
    rsi = t267;

    // 0x1428b7a87: shr rsi, cl
    rsi = t268;

    // 0x1428b7a8a: imul rax, rdx
    rax = t269;

    // 0x1428b7a8e: xor rsi, r14
    rsi = t270;

    // 0x1428b7a91: imul rsi, rbx
    rsi = t271;

    // 0x1428b7a95: xor rsi, rax
    rsi = t272;

    // 0x1428b7aa2: mov r14, r11
    r14 = v7866;

    // 0x1428b7aa5: xor r14, rbx
    r14 = t273;

    // 0x1428b7aa8: imul r14, rbx
    r14 = t274;

    // 0x1428b7aac: mov rcx, r14
    rcx = v8237;

    // 0x1428b7aaf: shr rcx, 0x3c
    rcx = t275;

    // 0x1428b7ab3: mov r15, r14
    r15 = v8237;

    // 0x1428b7ab6: shr r15, 0x20
    r15 = t276;

    // 0x1428b7aba: shr r15, cl
    r15 = t277;

    // 0x1428b7ac7: add rdx, rsi
    rdx = t278;

    // 0x1428b7aca: xor r15, r14
    r15 = t279;

    // 0x1428b7acd: imul r15, rbx
    r15 = t280;

    // 0x1428b7ad1: xor r15, rax
    r15 = t281;

    // 0x1428b7ade: xor rbx, r15
    rbx = t282;

    // 0x1428b7aeb: mov r14, r11
    r14 = v7866;

    // 0x1428b7aee: xor r14, rsi
    r14 = t283;

    // 0x1428b7af1: imul r14, rsi
    r14 = t284;

    // 0x1428b7af5: mov rcx, r14
    rcx = v8314;

    // 0x1428b7af8: shr rcx, 0x3c
    rcx = t285;

    // 0x1428b7afc: mov r15, r14
    r15 = v8314;

    // 0x1428b7aff: shr r15, 0x20
    r15 = t286;

    // 0x1428b7b03: shr r15, cl
    r15 = t287;

    // 0x1428b7b06: xor r15, r14
    r15 = t288;

    // 0x1428b7b09: imul r15, rsi
    r15 = t289;

    // 0x1428b7b0d: xor r15, rax
    r15 = t290;

    // 0x1428b7b1a: xor rcx, r15
    rcx = t291;

    // 0x1428b7b1d: imul rdi, r13
    rdi = v8068;

    // 0x1428b7b23: or rcx, rbx
    rcx = t292;

    // 0x1428b7b26: sete sil
    rsi = t293;

    // 0x1428b7b34: xor r11, rbx
    r11 = t294;

    // 0x1428b7b37: imul r11, rbx
    r11 = t295;

    // 0x1428b7b3b: mov rcx, r11
    rcx = v8399;

    // 0x1428b7b3e: shr rcx, 0x3c
    rcx = t296;

    // 0x1428b7b42: mov r14, r11
    r14 = v8399;

    // 0x1428b7b45: shr r14, 0x20
    r14 = t297;

    // 0x1428b7b49: shr r14, cl
    r14 = t298;

    // 0x1428b7b4c: xor r14, r11
    r14 = t299;

    // 0x1428b7b4f: imul r14, rbx
    r14 = t300;

    // 0x1428b7b53: xor r14, rax
    r14 = t301;

    // 0x1428b7b66: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1428b7b6b: sete r11b
    r11 = t302;

    // 0x1428b7b6f: and r11d, esi
    r11 = t303;

    // 0x1428b7b7c: mov rbx, r8
    rbx = v8463;

    // 0x1428b7b7f: xor rbx, rax
    rbx = t304;

    // 0x1428b7b82: imul rbx, rax
    rbx = t305;

    // 0x1428b7b86: mov rcx, rbx
    rcx = v8486;

    // 0x1428b7b89: shr rcx, 0x3c
    rcx = t306;

    // 0x1428b7b8d: mov rsi, rbx
    rsi = v8486;

    // 0x1428b7b90: shr rsi, 0x20
    rsi = t307;

    // 0x1428b7b94: shr rsi, cl
    rsi = t308;

    // 0x1428b7b97: imul r11, rdx
    r11 = t309;

    // 0x1428b7b9b: xor rsi, rbx
    rsi = t310;

    // 0x1428b7b9e: imul rsi, rax
    rsi = t311;

    // 0x1428b7bac: mov rbx, r8
    rbx = v8463;

    // 0x1428b7baf: xor rbx, rdx
    rbx = t312;

    // 0x1428b7bb2: imul rbx, rdx
    rbx = t313;

    // 0x1428b7bb6: mov rcx, rbx
    rcx = v8541;

    // 0x1428b7bb9: shr rcx, 0x3c
    rcx = t314;

    // 0x1428b7bbd: mov rax, rbx
    rax = v8541;

    // 0x1428b7bc0: shr rax, 0x20
    rax = t315;

    // 0x1428b7bc4: shr rax, cl
    rax = t316;

    // 0x1428b7bc7: xor rax, rbx
    rax = t317;

    // 0x1428b7bca: imul rax, rdx
    rax = t318;

    // 0x1428b7bce: xor rsi, rax
    rsi = t319;

    // 0x1428b7bdb: xor r15, rsi
    r15 = t320;

    // 0x1428b7be8: mov rsi, r8
    rsi = v8463;

    // 0x1428b7beb: xor rsi, rdx
    rsi = t321;

    // 0x1428b7bee: imul rsi, rdx
    rsi = t322;

    // 0x1428b7bf2: mov rcx, rsi
    rcx = v8608;

    // 0x1428b7bf5: shr rcx, 0x3c
    rcx = t323;

    // 0x1428b7bf9: mov rbx, rsi
    rbx = v8608;

    // 0x1428b7bfc: shr rbx, 0x20
    rbx = t324;

    // 0x1428b7c00: shr rbx, cl
    rbx = t325;

    // 0x1428b7c03: xor rbx, rsi
    rbx = t326;

    // 0x1428b7c06: imul rbx, rdx
    rbx = t327;

    // 0x1428b7c0a: xor rbx, rax
    rbx = t328;

    // 0x1428b7c17: xor rcx, rbx
    rcx = t329;

    // 0x1428b7c2a: sub rsi, r11
    rsi = t330;

    // 0x1428b7c2d: imul rsi, rbx
    rsi = v8675;

    // 0x1428b7c31: or rcx, r15
    rcx = t331;

    // 0x1428b7c34: sete r10b
    r10 = t332;

    // 0x1428b7c42: mov rdx, r8
    rdx = v8463;

    // 0x1428b7c45: xor rdx, r9
    rdx = t333;

    // 0x1428b7c48: imul rdx, r9
    rdx = t334;

    // 0x1428b7c4c: mov rcx, rdx
    rcx = v8707;

    // 0x1428b7c4f: shr rcx, 0x3c
    rcx = t335;

    // 0x1428b7c53: mov r14, rdx
    r14 = v8707;

    // 0x1428b7c56: shr r14, 0x20
    r14 = t336;

    // 0x1428b7c5a: shr r14, cl
    r14 = t337;

    // 0x1428b7c5d: mov rcx, qword ptr [r12]
    rcx = v7253;

    // 0x1428b7c65: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1428b7c71: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7419;

    // 0x1428b7c81: mov r15, qword ptr [rbp - 0x28]
    r15 = v8098;

    // 0x1428b7c89: xor r14, rdx
    r14 = t338;

    // 0x1428b7c8c: imul r14, r9
    r14 = t339;

    // 0x1428b7c90: and r13b, r10b
    r13 = t340;

    // 0x1428b7c93: xor r14, rax
    r14 = t341;

    // 0x1428b7ca5: sete dl
    rdx = t342;

    // 0x1428b7ca8: movzx ecx, r13b
    rcx = t343;

    // 0x1428b7cac: and edx, ecx
    rdx = t344;

    // 0x1428b7cb8: xor r8, r9
    r8 = t345;

    // 0x1428b7cbb: imul r8, r9
    r8 = t346;

    // 0x1428b7cbf: mov rcx, r8
    rcx = v8855;

    // 0x1428b7cc2: shr rcx, 0x3c
    rcx = t347;

    // 0x1428b7cc6: mov rdi, r8
    rdi = v8855;

    // 0x1428b7cc9: shr rdi, 0x20
    rdi = t348;

    // 0x1428b7ccd: shr rdi, cl
    rdi = t349;

    // 0x1428b7cd0: xor rdi, r8
    rdi = t350;

    // 0x1428b7cd3: imul rdi, r9
    rdi = t351;

    // 0x1428b7cd7: xor rdi, rax
    rdi = t352;

    // 0x1428b7ce4: add rcx, rdi
    rcx = t353;

    // 0x1428b7ce7: sub rdi, r11
    rdi = t354;

    // 0x1428b7cea: sub rdi, rsi
    rdi = t355;

    // 0x1428b7cf7: add r8, rdi
    r8 = t356;

    // 0x1428b7cfa: mov r9, qword ptr [rbp - 8]
    r9 = v8736;

    // 0x1428b7cfe: add r11, r9
    r11 = t357;

    // 0x1428b7d01: add r11, rsi
    r11 = t358;

    // 0x1428b7d0e: add rax, r11
    rax = t359;

    // 0x1428b7d11: imul r8, rdx
    r8 = t360;

    // 0x1428b7d15: add rax, r8
    rax = t361;

    // 0x1428b7d18: or rbx, rdx
    rbx = t362;

    // 0x1428b7d1b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7832;

    // 0x1428b7d2d: imul rdi, rbx
    rdi = t363;

    // 0x1428b7d31: add rdi, rsi
    rdi = t364;

    // 0x1428b7d4a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8762;

    // 0x1428b7d56: add rsi, rdi
    rsi = v9029;

    // 0x1428b7d84: imul rcx, rdx
    rcx = t365;

    // 0x1428b7d88: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8749;

    // 0x1428b7d8c: mov rdi, r9
    rdi = v8938;

    // 0x1428b7d9f: add rdx, rcx
    rdx = t366;

    // 0x1428b7db4: imul rcx, rbx
    rcx = t367;

    // 0x1428b7db8: add rcx, rsi
    rcx = t368;

    // 0x1428b7dc5: add rdx, rcx
    rdx = t369;

    // 0x1428b7dc8: add rdx, rax
    rdx = t370;

    // 0x1428b7dcf: pop rbp
    rbp = v7805;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v9069;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v9114;

    // 0x14038d534: mov rsp, r12
    rsp = v7795;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t371;
    zmm0 = t372;
    zmm0 = t373;
    zmm0 = t374;
    zmm0 = t375;
    zmm0 = t376;
    zmm0 = t377;
    zmm0 = t378;
    zmm0 = t379;
    zmm0 = t380;
    zmm0 = t381;

    // 0x14038d56b: mov r12, rsp
    r12 = v9986;

    // 0x14010f6ff: mov rax, qword ptr [r12]
    rax = v8970;

    // 0x14010f70d: add rcx, rax
    rcx = t382;

    // 0x14010f71e: add rdx, rax
    rdx = t383;

    // 0x14010f729: add rcx, qword ptr [r12 + 0xc0]
    rcx = t384;

    // 0x14010f73b: add rax, rcx
    rax = t385;

    // 0x1428b795b: mov rbp, rsp
    rbp = v10078;

    // 0x1428b7962: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v8997;

    // 0x1428b796e: mov r9, qword ptr [r12 + 0x198]
    r9 = v10039;

    // 0x1428b7986: seta r13b
    r13 = t386;

    // 0x1428b798a: mov r11, qword ptr [r12 + 0xe8]
    r11 = v6987;

    // 0x1428b799f: imul rax, rdx
    rax = t387;

    // 0x1428b79a8: mov esi, eax
    rsi = t388;

    // 0x1428b79aa: and esi, ecx
    rsi = t389;

    // 0x1428b79ac: lea edx, [rax + 0x60]
    rdx = t390;

    // 0x1428b79af: and edx, ecx
    rdx = t391;

    // 0x1428b79b1: mov r8, rax
    r8 = v10145;

    // 0x1428b79b4: shr r8, 0x15
    r8 = t392;

    // 0x1428b79b8: mov ebx, r8d
    rbx = t393;

    // 0x1428b79bb: and ebx, ecx
    rbx = t394;

    // 0x1428b79bf: adc r8d, 0
    r8 = t395;

    // 0x1428b79c3: mov esi, r8d
    rsi = t395;

    // 0x1428b79c6: and esi, ecx
    rsi = t396;

    // 0x1428b79c8: shl r8, 0x15
    r8 = t397;

    // 0x1428b79cc: or rdx, r8
    rdx = t398;

    // 0x1428b79cf: mov r10, rax
    r10 = v10145;

    // 0x1428b79d2: shr r10, 0x2a
    r10 = t399;

    // 0x1428b79d6: mov r14d, r10d
    r14 = t400;

    // 0x1428b79d9: and r14d, ecx
    r14 = t401;

    // 0x1428b79de: adc r10d, 0
    r10 = t402;

    // 0x1428b79e2: and ecx, r10d
    rcx = t403;

    // 0x1428b79e5: shl r10, 0x2a
    r10 = t404;

    // 0x1428b79f3: and rdi, rdx
    rdi = t405;

    // 0x1428b79f6: or rdi, r10
    rdi = t406;

    // 0x1428b79f9: shr rax, 0x3f
    rax = t407;

    // 0x1428b7a00: seta cl
    rcx = t408;

    // 0x1428b7a03: xor cl, al
    rcx = t409;

    // 0x1428b7a05: movzx eax, cl
    rax = t410;

    // 0x1428b7a08: shl rax, 0x3f
    rax = t411;

    // 0x1428b7a0c: btr rdi, 0x3f
    rdi = t412;

    // 0x1428b7a15: sub rdi, rcx
    rdi = t413;

    // 0x1428b7a18: add rdi, rax
    rdi = t414;

    // 0x1428b7a25: xor rax, r9
    rax = t415;

    // 0x1428b7a36: add rcx, rax
    rcx = t416;

    // 0x1428b7a47: mov rsi, r11
    rsi = v10134;

    // 0x1428b7a4a: xor rsi, rdx
    rsi = t417;

    // 0x1428b7a4d: imul rsi, rdx
    rsi = t418;

    // 0x1428b7a51: mov rcx, rsi
    rcx = v10410;

    // 0x1428b7a54: shr rcx, 0x3c
    rcx = t419;

    // 0x1428b7a58: mov rax, rsi
    rax = v10410;

    // 0x1428b7a5b: shr rax, 0x20
    rax = t420;

    // 0x1428b7a5f: shr rax, cl
    rax = t421;

    // 0x1428b7a62: xor rax, rsi
    rax = t422;

    // 0x1428b7a6f: mov r14, r11
    r14 = v10134;

    // 0x1428b7a72: xor r14, rbx
    r14 = t423;

    // 0x1428b7a75: imul r14, rbx
    r14 = t424;

    // 0x1428b7a79: mov rcx, r14
    rcx = v10457;

    // 0x1428b7a7c: shr rcx, 0x3c
    rcx = t425;

    // 0x1428b7a80: mov rsi, r14
    rsi = v10457;

    // 0x1428b7a83: shr rsi, 0x20
    rsi = t426;

    // 0x1428b7a87: shr rsi, cl
    rsi = t427;

    // 0x1428b7a8a: imul rax, rdx
    rax = t428;

    // 0x1428b7a8e: xor rsi, r14
    rsi = t429;

    // 0x1428b7a91: imul rsi, rbx
    rsi = t430;

    // 0x1428b7a95: xor rsi, rax
    rsi = t431;

    // 0x1428b7aa2: mov r14, r11
    r14 = v10134;

    // 0x1428b7aa5: xor r14, rbx
    r14 = t432;

    // 0x1428b7aa8: imul r14, rbx
    r14 = t433;

    // 0x1428b7aac: mov rcx, r14
    rcx = v10519;

    // 0x1428b7aaf: shr rcx, 0x3c
    rcx = t434;

    // 0x1428b7ab3: mov r15, r14
    r15 = v10519;

    // 0x1428b7ab6: shr r15, 0x20
    r15 = t435;

    // 0x1428b7aba: shr r15, cl
    r15 = t436;

    // 0x1428b7ac7: add rdx, rsi
    rdx = t437;

    // 0x1428b7aca: xor r15, r14
    r15 = t438;

    // 0x1428b7acd: imul r15, rbx
    r15 = t439;

    // 0x1428b7ad1: xor r15, rax
    r15 = t440;

    // 0x1428b7ade: xor rbx, r15
    rbx = t441;

    // 0x1428b7aeb: mov r14, r11
    r14 = v10134;

    // 0x1428b7aee: xor r14, rsi
    r14 = t442;

    // 0x1428b7af1: imul r14, rsi
    r14 = t443;

    // 0x1428b7af5: mov rcx, r14
    rcx = v10596;

    // 0x1428b7af8: shr rcx, 0x3c
    rcx = t444;

    // 0x1428b7afc: mov r15, r14
    r15 = v10596;

    // 0x1428b7aff: shr r15, 0x20
    r15 = t445;

    // 0x1428b7b03: shr r15, cl
    r15 = t446;

    // 0x1428b7b06: xor r15, r14
    r15 = t447;

    // 0x1428b7b09: imul r15, rsi
    r15 = t448;

    // 0x1428b7b0d: xor r15, rax
    r15 = t449;

    // 0x1428b7b1a: xor rcx, r15
    rcx = t450;

    // 0x1428b7b1d: imul rdi, r13
    rdi = t451;

    // 0x1428b7b23: or rcx, rbx
    rcx = t452;

    // 0x1428b7b26: sete sil
    rsi = t453;

    // 0x1428b7b34: xor r11, rbx
    r11 = t454;

    // 0x1428b7b37: imul r11, rbx
    r11 = t455;

    // 0x1428b7b3b: mov rcx, r11
    rcx = v10681;

    // 0x1428b7b3e: shr rcx, 0x3c
    rcx = t456;

    // 0x1428b7b42: mov r14, r11
    r14 = v10681;

    // 0x1428b7b45: shr r14, 0x20
    r14 = t457;

    // 0x1428b7b49: shr r14, cl
    r14 = t458;

    // 0x1428b7b4c: xor r14, r11
    r14 = t459;

    // 0x1428b7b4f: imul r14, rbx
    r14 = t460;

    // 0x1428b7b53: xor r14, rax
    r14 = t461;

    // 0x1428b7b66: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1428b7b6b: sete r11b
    r11 = t462;

    // 0x1428b7b6f: and r11d, esi
    r11 = t463;

    // 0x1428b7b7c: mov rbx, r8
    rbx = v10745;

    // 0x1428b7b7f: xor rbx, rax
    rbx = t464;

    // 0x1428b7b82: imul rbx, rax
    rbx = t465;

    // 0x1428b7b86: mov rcx, rbx
    rcx = v10768;

    // 0x1428b7b89: shr rcx, 0x3c
    rcx = t466;

    // 0x1428b7b8d: mov rsi, rbx
    rsi = v10768;

    // 0x1428b7b90: shr rsi, 0x20
    rsi = t467;

    // 0x1428b7b94: shr rsi, cl
    rsi = t468;

    // 0x1428b7b97: imul r11, rdx
    r11 = t469;

    // 0x1428b7b9b: xor rsi, rbx
    rsi = t470;

    // 0x1428b7b9e: imul rsi, rax
    rsi = t471;

    // 0x1428b7bac: mov rbx, r8
    rbx = v10745;

    // 0x1428b7baf: xor rbx, rdx
    rbx = t472;

    // 0x1428b7bb2: imul rbx, rdx
    rbx = t473;

    // 0x1428b7bb6: mov rcx, rbx
    rcx = v10823;

    // 0x1428b7bb9: shr rcx, 0x3c
    rcx = t474;

    // 0x1428b7bbd: mov rax, rbx
    rax = v10823;

    // 0x1428b7bc0: shr rax, 0x20
    rax = t475;

    // 0x1428b7bc4: shr rax, cl
    rax = t476;

    // 0x1428b7bc7: xor rax, rbx
    rax = t477;

    // 0x1428b7bca: imul rax, rdx
    rax = t478;

    // 0x1428b7bce: xor rsi, rax
    rsi = t479;

    // 0x1428b7bdb: xor r15, rsi
    r15 = t480;

    // 0x1428b7be8: mov rsi, r8
    rsi = v10745;

    // 0x1428b7beb: xor rsi, rdx
    rsi = t481;

    // 0x1428b7bee: imul rsi, rdx
    rsi = t482;

    // 0x1428b7bf2: mov rcx, rsi
    rcx = v10890;

    // 0x1428b7bf5: shr rcx, 0x3c
    rcx = t483;

    // 0x1428b7bf9: mov rbx, rsi
    rbx = v10890;

    // 0x1428b7bfc: shr rbx, 0x20
    rbx = t484;

    // 0x1428b7c00: shr rbx, cl
    rbx = t485;

    // 0x1428b7c03: xor rbx, rsi
    rbx = t486;

    // 0x1428b7c06: imul rbx, rdx
    rbx = t487;

    // 0x1428b7c0a: xor rbx, rax
    rbx = t488;

    // 0x1428b7c17: xor rcx, rbx
    rcx = t489;

    // 0x1428b7c1a: mov ebx, r9d
    rbx = t490;

    // 0x1428b7c1d: and ebx, r13d
    rbx = t491;

    // 0x1428b7c2a: sub rsi, r11
    rsi = t492;

    // 0x1428b7c2d: imul rsi, rbx
    rsi = t493;

    // 0x1428b7c31: or rcx, r15
    rcx = t494;

    // 0x1428b7c34: sete r10b
    r10 = t495;

    // 0x1428b7c42: mov rdx, r8
    rdx = v10745;

    // 0x1428b7c45: xor rdx, r9
    rdx = t496;

    // 0x1428b7c48: imul rdx, r9
    rdx = t497;

    // 0x1428b7c4c: mov rcx, rdx
    rcx = v10991;

    // 0x1428b7c4f: shr rcx, 0x3c
    rcx = t498;

    // 0x1428b7c53: mov r14, rdx
    r14 = v10991;

    // 0x1428b7c56: shr r14, 0x20
    r14 = t499;

    // 0x1428b7c5a: shr r14, cl
    r14 = t500;

    // 0x1428b7c5d: mov rcx, qword ptr [r12]
    rcx = v10018;

    // 0x1428b7c81: mov r15, qword ptr [rbp - 0x28]
    r15 = v10380;

    // 0x1428b7c89: xor r14, rdx
    r14 = t501;

    // 0x1428b7c8c: imul r14, r9
    r14 = t502;

    // 0x1428b7c90: and r13b, r10b
    r13 = t503;

    // 0x1428b7c93: xor r14, rax
    r14 = t504;

    // 0x1428b7ca5: sete dl
    rdx = t505;

    // 0x1428b7ca8: movzx ecx, r13b
    rcx = t506;

    // 0x1428b7cac: and edx, ecx
    rdx = t507;

    // 0x1428b7cb8: xor r8, r9
    r8 = t508;

    // 0x1428b7cbb: imul r8, r9
    r8 = t509;

    // 0x1428b7cbf: mov rcx, r8
    rcx = v11139;

    // 0x1428b7cc2: shr rcx, 0x3c
    rcx = t510;

    // 0x1428b7cc6: mov rdi, r8
    rdi = v11139;

    // 0x1428b7cc9: shr rdi, 0x20
    rdi = t511;

    // 0x1428b7ccd: shr rdi, cl
    rdi = t512;

    // 0x1428b7cd0: xor rdi, r8
    rdi = t513;

    // 0x1428b7cd3: imul rdi, r9
    rdi = t514;

    // 0x1428b7cd7: xor rdi, rax
    rdi = t515;

    // 0x1428b7ce4: add rcx, rdi
    rcx = t516;

    // 0x1428b7ce7: sub rdi, r11
    rdi = t517;

    // 0x1428b7cea: sub rdi, rsi
    rdi = t518;

    // 0x1428b7cf7: add r8, rdi
    r8 = t519;

    // 0x1428b7cfa: mov r9, qword ptr [rbp - 8]
    r9 = v11020;

    // 0x1428b7cfe: add r11, r9
    r11 = t520;

    // 0x1428b7d01: add r11, rsi
    r11 = t521;

    // 0x1428b7d0e: add rax, r11
    rax = t522;

    // 0x1428b7d11: imul r8, rdx
    r8 = t523;

    // 0x1428b7d15: add rax, r8
    rax = t524;

    // 0x1428b7d18: or rbx, rdx
    rbx = t525;

    // 0x1428b7d1b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10100;

    // 0x1428b7d29: imul rdi, rsi
    rdi = t526;

    // 0x1428b7d2d: imul rdi, rbx
    rdi = t527;

    // 0x1428b7d31: add rdi, rsi
    rdi = t528;

    // 0x1428b7d4a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11046;

    // 0x1428b7d56: add rsi, rdi
    rsi = v11313;

    // 0x1428b7d6b: xor rsi, qword ptr [rbp - 0x20]
    rsi = t529;

    // 0x1428b7d79: add rdi, rsi
    rdi = t530;

    // 0x1428b7d84: imul rcx, rdx
    rcx = t531;

    // 0x1428b7d88: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11033;

    // 0x1428b7d8c: mov rdi, r9
    rdi = v11222;

    // 0x1428b7d8f: add rdi, rsi
    rdi = t532;

    // 0x1428b7d9c: add rdx, rdi
    rdx = t533;

    // 0x1428b7d9f: add rdx, rcx
    rdx = t534;

    // 0x1428b7db4: imul rcx, rbx
    rcx = t535;

    // 0x1428b7db8: add rcx, rsi
    rcx = t536;

    // 0x1428b7dc5: add rdx, rcx
    rdx = t537;

    // 0x1428b7dc8: add rdx, rax
    rdx = t538;

    // 0x1428b7dcf: pop rbp
    rbp = v9173;

    // 0x1403e602b: mov rsp, r12
    rsp = v9995;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v2048;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7266;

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
    r9 = v6987;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11323;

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
    rdx = v7493;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e603b: ret
    rsp = 0x7fff001ff070;

    // 0x1403e3f65: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x1403e3f6a;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t539;
    *(uint8_t*)0x7fff001fee4e = t540;
    *(uint8_t*)0x7fff001fee4d = t541;
    *(uint8_t*)0x7fff001fee4c = t542;
    *(uint8_t*)0x7fff001fee4b = t543;
    *(uint8_t*)0x7fff001fee4a = t544;
    *(uint8_t*)0x7fff001fee49 = t545;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t546;
    *(uint8_t*)0x7fff001fee76 = t547;
    *(uint8_t*)0x7fff001fee75 = t548;
    *(uint8_t*)0x7fff001fee74 = t549;
    *(uint8_t*)0x7fff001fee73 = t550;
    *(uint8_t*)0x7fff001fee72 = t551;
    *(uint8_t*)0x7fff001fee71 = t552;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t553;
    *(uint8_t*)0x7fff001fee96 = t554;
    *(uint8_t*)0x7fff001fee95 = t555;
    *(uint8_t*)0x7fff001fee94 = t556;
    *(uint8_t*)0x7fff001fee93 = t557;
    *(uint8_t*)0x7fff001fee92 = t558;
    *(uint8_t*)0x7fff001fee91 = t559;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t560;
    *(uint8_t*)0x7fff001feece = t561;
    *(uint8_t*)0x7fff001feecd = t562;
    *(uint8_t*)0x7fff001feecc = t563;
    *(uint8_t*)0x7fff001feecb = t564;
    *(uint8_t*)0x7fff001feeca = t565;
    *(uint8_t*)0x7fff001feec9 = t566;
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
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t574;
    *(uint8_t*)0x7fff001fef2e = t575;
    *(uint8_t*)0x7fff001fef2d = t576;
    *(uint8_t*)0x7fff001fef2c = t577;
    *(uint8_t*)0x7fff001fef2b = t578;
    *(uint8_t*)0x7fff001fef2a = t579;
    *(uint8_t*)0x7fff001fef29 = t580;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t581;
    *(uint8_t*)0x7fff001fef3e = t582;
    *(uint8_t*)0x7fff001fef3d = t583;
    *(uint8_t*)0x7fff001fef3c = t584;
    *(uint8_t*)0x7fff001fef3b = t585;
    *(uint8_t*)0x7fff001fef3a = t586;
    *(uint8_t*)0x7fff001fef39 = t587;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t588;
    *(uint8_t*)0x7fff001fef46 = t589;
    *(uint8_t*)0x7fff001fef45 = t590;
    *(uint8_t*)0x7fff001fef44 = t591;
    *(uint8_t*)0x7fff001fef43 = t592;
    *(uint8_t*)0x7fff001fef42 = t593;
    *(uint8_t*)0x7fff001fef41 = t594;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t595;
    *(uint8_t*)0x7fff001fef66 = t596;
    *(uint8_t*)0x7fff001fef65 = t597;
    *(uint8_t*)0x7fff001fef64 = t598;
    *(uint8_t*)0x7fff001fef63 = t599;
    *(uint8_t*)0x7fff001fef62 = t600;
    *(uint8_t*)0x7fff001fef61 = t601;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t602;
    *(uint8_t*)0x7fff001fef96 = t603;
    *(uint8_t*)0x7fff001fef95 = t604;
    *(uint8_t*)0x7fff001fef94 = t605;
    *(uint8_t*)0x7fff001fef93 = t606;
    *(uint8_t*)0x7fff001fef92 = t607;
    *(uint8_t*)0x7fff001fef91 = t608;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t609;
    *(uint8_t*)0x7fff001fef9e = t610;
    *(uint8_t*)0x7fff001fef9d = t611;
    *(uint8_t*)0x7fff001fef9c = t612;
    *(uint8_t*)0x7fff001fef9b = t613;
    *(uint8_t*)0x7fff001fef9a = t614;
    *(uint8_t*)0x7fff001fef99 = t615;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t616;
    *(uint8_t*)0x7fff001fefb6 = t617;
    *(uint8_t*)0x7fff001fefb5 = t618;
    *(uint8_t*)0x7fff001fefb4 = t619;
    *(uint8_t*)0x7fff001fefb3 = t620;
    *(uint8_t*)0x7fff001fefb2 = t621;
    *(uint8_t*)0x7fff001fefb1 = t622;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403e3f74: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14020ca0d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020ca1e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426a0dbf: push rbp
    *(uint8_t*)0x7fff001fee37 = t595;
    *(uint8_t*)0x7fff001fee36 = t596;
    *(uint8_t*)0x7fff001fee35 = t597;
    *(uint8_t*)0x7fff001fee34 = t598;
    *(uint8_t*)0x7fff001fee33 = t599;
    *(uint8_t*)0x7fff001fee32 = t600;
    *(uint8_t*)0x7fff001fee31 = t601;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426a0dce: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xa8;
    *(uint8_t*)0x7fff001fed96 = 0x3c;
    *(uint8_t*)0x7fff001fed95 = 0xdb;
    *(uint8_t*)0x7fff001fed94 = 0xf0;
    *(uint8_t*)0x7fff001fed93 = 0xb6;
    *(uint8_t*)0x7fff001fed92 = 0x8b;
    *(uint8_t*)0x7fff001fed91 = 0x28;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1426a0dda: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t623;
    *(uint8_t*)0x7fff001fee26 = t624;
    *(uint8_t*)0x7fff001fee25 = t625;
    *(uint8_t*)0x7fff001fee24 = t626;
    *(uint8_t*)0x7fff001fee23 = t627;
    *(uint8_t*)0x7fff001fee22 = t628;
    *(uint8_t*)0x7fff001fee21 = t629;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1426a0de3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t630;
    *(uint8_t*)0x7fff001fee06 = t631;
    *(uint8_t*)0x7fff001fee05 = t632;
    *(uint8_t*)0x7fff001fee04 = t633;
    *(uint8_t*)0x7fff001fee03 = t634;
    *(uint8_t*)0x7fff001fee02 = t635;
    *(uint8_t*)0x7fff001fee01 = t636;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1426a0def: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x1426a0dfe: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x1426a0e17: cmp r10, rax
    *(bytes<0>*)<sym> = 0xea26eeb34d96c3d1;

    // 0x1426a0e2b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xea26eeb34d96c3d2;

    // 0x1426a0e3f: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xa8;
    *(uint8_t*)0x7fff001fedc6 = 0x99;
    *(uint8_t*)0x7fff001fedc5 = 0x12;
    *(uint8_t*)0x7fff001fedc4 = 0xfd;
    *(uint8_t*)0x7fff001fedc3 = 0x9f;
    *(uint8_t*)0x7fff001fedc2 = 0xd4;
    *(uint8_t*)0x7fff001fedc1 = 0x11;
    *(uint64_t*)0x7fff001fedc0 = v2857;

    // 0x1426a0e86: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t637;
    *(uint8_t*)0x7fff001fed16 = t638;
    *(uint8_t*)0x7fff001fed15 = t639;
    *(uint8_t*)0x7fff001fed14 = t640;
    *(uint8_t*)0x7fff001fed13 = t641;
    *(uint8_t*)0x7fff001fed12 = t642;
    *(uint8_t*)0x7fff001fed11 = t643;
    *(uint64_t*)0x7fff001fed10 = v2965;

    // 0x1426a0e95: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2978;

    // 0x1426a0ea4: mov qword ptr [rcx + r8], rdx
    *(uint64_t*)0x7fff001fed88 = v2943;

    // 0x1426a0ed2: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2890;

    // 0x1426a0edb: lea edi, [r9 + rcx]
    *(bytes<0>*)<sym> = t644;

    // 0x1426a0ee4: and edi, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1426a0ef2: cmp edi, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x1426a0ef7: add r8d, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x1426a0f0e: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t648;

    // 0x1426a0f19: and r9d, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x1426a0f1c: add r9d, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x1426a0f9b: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t651;
    *(uint8_t*)0x7fff001fedce = t652;
    *(uint8_t*)0x7fff001fedcd = t653;
    *(uint8_t*)0x7fff001fedcc = t654;
    *(uint8_t*)0x7fff001fedcb = t655;
    *(uint8_t*)0x7fff001fedca = t656;
    *(uint8_t*)0x7fff001fedc9 = t657;
    *(uint64_t*)0x7fff001fedc8 = v3193;

    // 0x1426a0fce: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t658;
    *(uint8_t*)0x7fff001fede6 = t659;
    *(uint8_t*)0x7fff001fede5 = t660;
    *(uint8_t*)0x7fff001fede4 = t661;
    *(uint8_t*)0x7fff001fede3 = t662;
    *(uint8_t*)0x7fff001fede2 = t663;
    *(uint8_t*)0x7fff001fede1 = t664;
    *(uint64_t*)0x7fff001fede0 = v3278;

    // 0x1426a1012: mov qword ptr [rsi + rdx], r11
    *(uint64_t*)0x7fff001fed88 = v2922;

    // 0x1426a102d: cmp r15, rax
    *(bytes<0>*)<sym> = t665;

    // 0x1426a1038: and ecx, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x1426a104e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t667;
    *(uint8_t*)0x7fff001fee1e = t668;
    *(uint8_t*)0x7fff001fee1d = t669;
    *(uint8_t*)0x7fff001fee1c = t670;
    *(uint8_t*)0x7fff001fee1b = t671;
    *(uint8_t*)0x7fff001fee1a = t672;
    *(uint8_t*)0x7fff001fee19 = t673;
    *(uint64_t*)0x7fff001fee18 = v3510;

    // 0x1426a10d1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xe2;
    *(uint8_t*)0x7fff001fed2e = 0xbf;
    *(uint8_t*)0x7fff001fed2d = 0xd7;
    *(uint8_t*)0x7fff001fed2c = 0xa1;
    *(uint8_t*)0x7fff001fed2b = 0x34;
    *(uint8_t*)0x7fff001fed2a = 0x10;
    *(uint8_t*)0x7fff001fed29 = 0x94;
    *(uint64_t*)0x7fff001fed28 = v3677;

    // 0x1426a10e5: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x2a;
    *(uint8_t*)0x7fff001fedbe = 0xd9;
    *(uint8_t*)0x7fff001fedbd = 0xcb;
    *(uint8_t*)0x7fff001fedbc = 0x5d;
    *(uint8_t*)0x7fff001fedbb = 0x16;
    *(uint8_t*)0x7fff001fedba = 0xe1;
    *(uint8_t*)0x7fff001fedb9 = 0x3;
    *(uint64_t*)0x7fff001fedb8 = v3617;

    // 0x1426a110e: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3673;

    // 0x1426a111f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x86;
    *(uint8_t*)0x7fff001fed26 = 0x94;
    *(uint8_t*)0x7fff001fed25 = 0x79;
    *(uint8_t*)0x7fff001fed24 = 0x28;
    *(uint8_t*)0x7fff001fed23 = 0x76;
    *(uint8_t*)0x7fff001fed22 = 0x47;
    *(uint8_t*)0x7fff001fed21 = 0x3f;
    *(uint64_t*)0x7fff001fed20 = v3781;

    // 0x1426a117a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x96;
    *(uint8_t*)0x7fff001fed36 = 0x4;
    *(uint8_t*)0x7fff001fed35 = 0x5d;
    *(uint8_t*)0x7fff001fed34 = 0xaf;
    *(uint8_t*)0x7fff001fed33 = 0xd6;
    *(uint8_t*)0x7fff001fed32 = 0xa8;
    *(uint8_t*)0x7fff001fed31 = 0x10;
    *(uint64_t*)0x7fff001fed30 = v3895;

    // 0x1426a118b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3917;

    // 0x1426a11aa: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3960;

    // 0x1426a11c2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3991;

    // 0x1426a11ca: mov r15d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x1426a11d3: and r15d, r8d
    *(bytes<0>*)<sym> = t675;

    // 0x1426a11d6: mov r9d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x1426a11d9: and r9d, 0x1894a5
    *(bytes<0>*)<sym> = t676;

    // 0x1426a11e0: add r9d, r9d
    *(bytes<0>*)<sym> = t677;

    // 0x1426a11e3: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1426a11ea: lea r12d, [rax + 0x5894a5]
    *(bytes<0>*)<sym> = t678;

    // 0x1426a11f1: and r12d, r8d
    *(bytes<0>*)<sym> = t679;

    // 0x1426a11f4: neg r9d
    *(bytes<0>*)<sym> = t680;

    // 0x1426a11f7: lea esi, [rax + r9]
    *(bytes<0>*)<sym> = t681;

    // 0x1426a11fb: add esi, 0x5894a5
    *(bytes<0>*)<sym> = t682;

    // 0x1426a1201: and esi, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x1426a120b: mov ebx, r9d
    *(bytes<0>*)<sym> = t684;

    // 0x1426a120e: and ebx, r8d
    *(bytes<0>*)<sym> = t685;

    // 0x1426a121b: and r10d, 0x780701
    *(bytes<0>*)<sym> = t686;

    // 0x1426a1225: cmp esi, r12d
    *(bytes<0>*)<sym> = t687;

    // 0x1426a122c: cmp r12d, r15d
    *(bytes<0>*)<sym> = t688;

    // 0x1426a122f: adc r9d, 0x3c0380
    *(bytes<0>*)<sym> = t689;

    // 0x1426a1239: sub r15d, r10d
    *(bytes<0>*)<sym> = t690;

    // 0x1426a123c: sub r15d, r14d
    *(bytes<0>*)<sym> = t691;

    // 0x1426a1249: and r12d, r8d
    *(bytes<0>*)<sym> = t692;

    // 0x1426a1257: and r13d, 0x17236
    *(bytes<0>*)<sym> = t693;

    // 0x1426a125e: and r9d, r8d
    *(bytes<0>*)<sym> = t694;

    // 0x1426a1263: cmp r12d, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x1426a1269: add r10d, r14d
    *(bytes<0>*)<sym> = t696;

    // 0x1426a126c: neg r10d
    *(bytes<0>*)<sym> = t697;

    // 0x1426a1272: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t698;

    // 0x1426a127d: and r12d, r14d
    *(bytes<0>*)<sym> = t699;

    // 0x1426a1280: or r12d, eax
    *(bytes<0>*)<sym> = t700;

    // 0x1426a1283: or r12d, r13d
    *(bytes<0>*)<sym> = t701;

    // 0x1426a1286: cmp r9d, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x1426a1289: adc r15d, 0
    *(bytes<0>*)<sym> = t703;

    // 0x1426a128d: sub r15d, r12d
    *(bytes<0>*)<sym> = t704;

    // 0x1426a1290: add r15d, 0xb91b
    *(bytes<0>*)<sym> = t705;

    // 0x1426a12ab: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t706;
    *(uint8_t*)0x7fff001fed3e = t707;
    *(uint8_t*)0x7fff001fed3d = t708;
    *(uint8_t*)0x7fff001fed3c = t709;
    *(uint8_t*)0x7fff001fed3b = t710;
    *(uint8_t*)0x7fff001fed3a = t711;
    *(uint8_t*)0x7fff001fed39 = t712;
    *(uint64_t*)0x7fff001fed38 = v4367;

    // 0x1426a12da: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4408;

    // 0x1426a1347: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xd5;
    *(uint8_t*)0x7fff001fed46 = 0x54;
    *(uint8_t*)0x7fff001fed45 = 0xca;
    *(uint8_t*)0x7fff001fed44 = 0xa3;
    *(uint8_t*)0x7fff001fed43 = 0x47;
    *(uint8_t*)0x7fff001fed42 = 0x4f;
    *(uint8_t*)0x7fff001fed41 = 0xce;
    *(uint64_t*)0x7fff001fed40 = v4526;

    // 0x1426a1410: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4760;

    // 0x1426a141b: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4775;

    // 0x1426a1463: cmp r10, rax
    *(bytes<0>*)<sym> = 0x71824cb4cc3160e6;

    // 0x1426a1483: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf9bd67b7fabd3c88;

    // 0x1426a153a: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5106;

    // 0x1426a1592: cmp r14, rax
    *(bytes<0>*)<sym> = t713;

    // 0x1426a15c3: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5268;

    // 0x1426a15d1: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t714;
    *(uint8_t*)0x7fff001fed4e = t715;
    *(uint8_t*)0x7fff001fed4d = t716;
    *(uint8_t*)0x7fff001fed4c = t717;
    *(uint8_t*)0x7fff001fed4b = t718;
    *(uint8_t*)0x7fff001fed4a = t719;
    *(uint8_t*)0x7fff001fed49 = t720;
    *(uint64_t*)0x7fff001fed48 = v5297;

    // 0x1426a1730: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5714;

    // 0x1426a1745: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x61;
    *(uint8_t*)0x7fff001fedf6 = 0x58;
    *(uint8_t*)0x7fff001fedf5 = 0x95;
    *(uint8_t*)0x7fff001fedf4 = 0x83;
    *(uint8_t*)0x7fff001fedf3 = 0x34;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0x1;
    *(uint64_t*)0x7fff001fedf0 = v5742;

    // 0x1426a17a5: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4889;

    // 0x1426a17af: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t721;
    *(uint8_t*)0x7fff001fede6 = t722;
    *(uint8_t*)0x7fff001fede5 = t723;
    *(uint8_t*)0x7fff001fede4 = t724;
    *(uint8_t*)0x7fff001fede3 = t725;
    *(uint8_t*)0x7fff001fede2 = t726;
    *(uint8_t*)0x7fff001fede1 = t727;
    *(uint64_t*)0x7fff001fede0 = v5887;

    // 0x1426a17c6: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xa8;
    *(uint8_t*)0x7fff001fedfe = 0x3c;
    *(uint8_t*)0x7fff001fedfd = 0xdb;
    *(uint8_t*)0x7fff001fedfc = 0xf0;
    *(uint8_t*)0x7fff001fedfb = 0xb6;
    *(uint8_t*)0x7fff001fedfa = 0x8b;
    *(uint8_t*)0x7fff001fedf9 = 0x28;
    *(uint64_t*)0x7fff001fedf8 = v5926;

    // 0x1426a17f7: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5816;

    // 0x1426a17fe: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x3a;
    *(uint8_t*)0x7fff001fed6e = 0xfb;
    *(uint8_t*)0x7fff001fed6d = 0xf5;
    *(uint8_t*)0x7fff001fed6c = 0xa3;
    *(uint8_t*)0x7fff001fed6b = 0x9b;
    *(uint8_t*)0x7fff001fed6a = 0x90;
    *(uint8_t*)0x7fff001fed69 = 0x35;
    *(uint64_t*)0x7fff001fed68 = v6014;

    // 0x1426a181e: mov edi, esi
    *(bytes<0>*)<sym> = t728;

    // 0x1426a1820: and edi, ecx
    *(bytes<0>*)<sym> = t729;

    // 0x1426a1822: add edi, edi
    *(bytes<0>*)<sym> = t730;

    // 0x1426a1824: neg edi
    *(bytes<0>*)<sym> = t731;

    // 0x1426a1826: add edi, esi
    *(bytes<0>*)<sym> = t732;

    // 0x1426a1828: add edi, 0x1c05894
    *(bytes<0>*)<sym> = t733;

    // 0x1426a182e: lea ebx, [rsi + rcx]
    *(bytes<0>*)<sym> = t734;

    // 0x1426a1837: and ebx, r8d
    *(bytes<0>*)<sym> = t735;

    // 0x1426a183a: and r8d, edi
    *(bytes<0>*)<sym> = t736;

    // 0x1426a1858: and edi, 0x17236f0
    *(bytes<0>*)<sym> = t737;

    // 0x1426a1861: cmp r8d, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x1426a1868: or r9d, edi
    *(bytes<0>*)<sym> = t739;

    // 0x1426a186b: cmp ebx, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x1426a186d: adc esi, 0
    *(bytes<0>*)<sym> = t741;

    // 0x1426a187b: mov qword ptr [rdi + rcx], r14
    *(uint64_t*)0x7fff001fed88 = v5375;

    // 0x1426a187f: sub esi, r9d
    *(bytes<0>*)<sym> = t742;

    // 0x1426a188f: add esi, 0xb91b78
    *(bytes<0>*)<sym> = t743;

    // 0x1426a18a8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6290;

    // 0x1426a18b5: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5733;

    // 0x1426a18bc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6323;

    // 0x1426a18c3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6341;

    // 0x1426a18d1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t744;
    *(uint8_t*)0x7fff001fee06 = t745;
    *(uint8_t*)0x7fff001fee05 = t746;
    *(uint8_t*)0x7fff001fee04 = t747;
    *(uint8_t*)0x7fff001fee03 = t748;
    *(uint8_t*)0x7fff001fee02 = t749;
    *(uint8_t*)0x7fff001fee01 = t750;
    *(uint64_t*)0x7fff001fee00 = v6363;

    // 0x1426a18f6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v6394;

    // 0x1426a19b6: lea edi, [rcx + rbx]
    *(bytes<0>*)<sym> = t751;

    // 0x1426a19b9: and edi, edx
    *(bytes<0>*)<sym> = t752;

    // 0x1426a19c8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xfe;
    *(uint64_t*)0x7fff001fed80 = v6621;

    // 0x1426a19db: cmp r15d, edi
    *(bytes<0>*)<sym> = t753;

    // 0x1426a19f4: mov qword ptr [rdx + r15], r14
    *(uint8_t*)0x7fff001fed8f = t754;
    *(uint8_t*)0x7fff001fed8e = t755;
    *(uint8_t*)0x7fff001fed8d = t756;
    *(uint8_t*)0x7fff001fed8c = t757;
    *(uint8_t*)0x7fff001fed8b = t758;
    *(uint8_t*)0x7fff001fed8a = t759;
    *(uint8_t*)0x7fff001fed89 = t760;
    *(uint64_t*)0x7fff001fed88 = v6678;

    // 0x1426a19fb: add r12d, r8d
    *(bytes<0>*)<sym> = t761;

    // 0x1426a19fe: lea r15d, [r12 + r10]
    *(bytes<0>*)<sym> = t762;

    // 0x1426a1a12: and edx, r10d
    *(bytes<0>*)<sym> = t763;

    // 0x1426a1a1c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6735;

    // 0x1426a1a24: add ecx, eax
    *(bytes<0>*)<sym> = t764;

    // 0x1426a1a28: cmp ebx, edx
    *(bytes<0>*)<sym> = t765;

    // 0x1426a1a38: mov qword ptr [r10 + r14], rbx
    *(uint64_t*)0x7fff001fed88 = v6786;

    // 0x1426a1a4d: mov qword ptr [r10 + rdx], r14
    *(uint8_t*)0x7fff001fed8f = 0xd5;
    *(uint8_t*)0x7fff001fed8e = 0x54;
    *(uint8_t*)0x7fff001fed8d = 0xca;
    *(uint8_t*)0x7fff001fed8c = 0xa3;
    *(uint8_t*)0x7fff001fed8b = 0x47;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xce;
    *(uint64_t*)0x7fff001fed88 = v6803;

    // 0x1426a1a53: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t766;

    // 0x1426a1a5d: and edx, r8d
    *(bytes<0>*)<sym> = t767;

    // 0x1426a1a60: or edx, eax
    *(bytes<0>*)<sym> = t768;

    // 0x1426a1a62: add edx, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x1426a1b49: lea edx, [rcx + r15]
    *(bytes<0>*)<sym> = t770;

    // 0x1426a1b5c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7085;

    // 0x1426a1b6b: mov r9d, ecx
    *(bytes<0>*)<sym> = t771;

    // 0x1426a1b73: and r9d, ebx
    *(bytes<0>*)<sym> = t772;

    // 0x1426a1b76: and edx, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x1426a1b7f: mov r8d, eax
    *(bytes<0>*)<sym> = t774;

    // 0x1426a1b82: and r8d, ebx
    *(bytes<0>*)<sym> = t775;

    // 0x1426a1b88: cmp r9d, edx
    *(bytes<0>*)<sym> = t776;

    // 0x1426a1b96: add r15d, r10d
    *(bytes<0>*)<sym> = t777;

    // 0x1426a1b99: add eax, r15d
    *(bytes<0>*)<sym> = t778;

    // 0x1426a1b9c: and ebx, eax
    *(bytes<0>*)<sym> = t779;

    // 0x1426a1ba9: add ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t780;

    // 0x1426a1bae: cmp r8d, ebx
    *(bytes<0>*)<sym> = t781;

    // 0x1426a1bbf: mov qword ptr [r9], rbx
    *(uint64_t*)0x7fff001fee40 = v7253;

    // 0x1426a1bc6: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t782;
    *(uint8_t*)0x7fff001fee76 = t783;
    *(uint8_t*)0x7fff001fee75 = t784;
    *(uint8_t*)0x7fff001fee74 = t785;
    *(uint8_t*)0x7fff001fee73 = t786;
    *(uint8_t*)0x7fff001fee72 = t787;
    *(uint8_t*)0x7fff001fee71 = t788;
    *(uint64_t*)0x7fff001fee70 = v7266;

    // 0x1426a1bca: mov qword ptr [r9 + 0xa8], r13
    *(uint64_t*)0x7fff001feee8 = v6920;

    // 0x1426a1bd1: mov qword ptr [r9 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t789;
    *(uint8_t*)0x7fff001fef2e = t790;
    *(uint8_t*)0x7fff001fef2d = t791;
    *(uint8_t*)0x7fff001fef2c = t792;
    *(uint8_t*)0x7fff001fef2b = t793;
    *(uint8_t*)0x7fff001fef2a = t794;
    *(uint8_t*)0x7fff001fef29 = t795;
    *(uint64_t*)0x7fff001fef28 = v6987;

    // 0x1426a1bde: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t796;

    // 0x1426a1be9: and r8d, r10d
    *(bytes<0>*)<sym> = t797;

    // 0x1426a1bec: or r8d, eax
    *(bytes<0>*)<sym> = t798;

    // 0x1426a1bef: add r8d, ecx
    *(bytes<0>*)<sym> = t799;

    // 0x1426a1c2f: mov qword ptr [r9 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v7419;

    // 0x1426a1c7d: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t800;
    *(uint8_t*)0x7fff001fefb6 = t801;
    *(uint8_t*)0x7fff001fefb5 = t802;
    *(uint8_t*)0x7fff001fefb4 = t803;
    *(uint8_t*)0x7fff001fefb3 = t804;
    *(uint8_t*)0x7fff001fefb2 = t805;
    *(uint8_t*)0x7fff001fefb1 = t806;
    *(uint64_t*)0x7fff001fefb0 = v7493;

    // 0x1426a1d02: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7637;

    // 0x1426a1d32: mov qword ptr [r9 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7688;

    // 0x1428b795a: push rbp
    *(uint8_t*)0x7fff001fee37 = t807;
    *(uint8_t*)0x7fff001fee36 = t808;
    *(uint8_t*)0x7fff001fee35 = t809;
    *(uint8_t*)0x7fff001fee34 = t810;
    *(uint8_t*)0x7fff001fee33 = t811;
    *(uint8_t*)0x7fff001fee32 = t812;
    *(uint8_t*)0x7fff001fee31 = t813;
    *(uint64_t*)0x7fff001fee30 = v7805;

    // 0x1428b796a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xa5;
    *(uint8_t*)0x7fff001fee06 = 0x69;
    *(uint8_t*)0x7fff001fee05 = 0x6e;
    *(uint8_t*)0x7fff001fee04 = 0xce;
    *(uint8_t*)0x7fff001fee03 = 0x49;
    *(uint8_t*)0x7fff001fee02 = 0xf6;
    *(uint8_t*)0x7fff001fee01 = 0xb0;
    *(uint64_t*)0x7fff001fee00 = v7832;

    // 0x1428b7983: cmp r9, rax
    *(bytes<0>*)<sym> = 0x88a4537f8a10313c;

    // 0x1428b79bd: cmp edx, esi
    *(bytes<0>*)<sym> = 0x60;

    // 0x1428b79dc: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b79fd: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b7a28: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xf3;
    *(uint8_t*)0x7fff001fee16 = 0x52;
    *(uint8_t*)0x7fff001fee15 = 0xd7;
    *(uint8_t*)0x7fff001fee14 = 0x60;
    *(uint8_t*)0x7fff001fee13 = 0x39;
    *(uint8_t*)0x7fff001fee12 = 0xc4;
    *(uint8_t*)0x7fff001fee11 = 0x1;
    *(uint64_t*)0x7fff001fee10 = v7845;

    // 0x1428b7a39: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8098;

    // 0x1428b7b63: cmp r14, rax
    *(bytes<0>*)<sym> = t814;

    // 0x1428b7b6f: and r11d, esi
    *(bytes<0>*)<sym> = t815;

    // 0x1428b7c61: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x3a;
    *(uint8_t*)0x7fff001fee2e = 0xfb;
    *(uint8_t*)0x7fff001fee2d = 0xf5;
    *(uint8_t*)0x7fff001fee2c = 0xa3;
    *(uint8_t*)0x7fff001fee2b = 0x9b;
    *(uint8_t*)0x7fff001fee2a = 0x90;
    *(uint8_t*)0x7fff001fee29 = 0x35;
    *(uint64_t*)0x7fff001fee28 = v8736;

    // 0x1428b7c6d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3d;
    *(uint64_t*)0x7fff001fee18 = v8749;

    // 0x1428b7c79: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8762;

    // 0x1428b7c85: mov qword ptr [rdi + rcx], r15
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v8777;

    // 0x1428b7ca2: cmp r14, rcx
    *(bytes<0>*)<sym> = t816;

    // 0x1428b7ca8: movzx ecx, r13b
    *(bytes<0>*)<sym> = t817;
    *(bytes<0>*)<sym> = t818;

    // 0x1428b7cac: and edx, ecx
    *(bytes<0>*)<sym> = t819;

    // 0x1428b7d34: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t820;
    *(uint8_t*)0x7fff001fee46 = t821;
    *(uint8_t*)0x7fff001fee45 = t822;
    *(uint8_t*)0x7fff001fee44 = t823;
    *(uint8_t*)0x7fff001fee43 = t824;
    *(uint8_t*)0x7fff001fee42 = t825;
    *(uint8_t*)0x7fff001fee41 = t826;
    *(uint64_t*)0x7fff001fee40 = v8970;

    // 0x1428b7d38: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t827;
    *(uint8_t*)0x7fff001feeee = t828;
    *(uint8_t*)0x7fff001feeed = t829;
    *(uint8_t*)0x7fff001feeec = t830;
    *(uint8_t*)0x7fff001feeeb = t831;
    *(uint8_t*)0x7fff001feeea = t832;
    *(uint8_t*)0x7fff001feee9 = t833;
    *(uint64_t*)0x7fff001feee8 = v8997;

    // 0x1428b7d59: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v9039;

    // 0x1428b7d7c: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v9069;

    // 0x1428b7da2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t834;
    *(uint8_t*)0x7fff001fefe6 = t835;
    *(uint8_t*)0x7fff001fefe5 = t836;
    *(uint8_t*)0x7fff001fefe4 = t837;
    *(uint8_t*)0x7fff001fefe3 = t838;
    *(uint8_t*)0x7fff001fefe2 = t839;
    *(uint8_t*)0x7fff001fefe1 = t840;
    *(uint64_t*)0x7fff001fefe0 = v9114;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v9177;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x680000000000000000;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t841;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2644;
    *(uint8_t*)0x7fff001ff026 = v2645;
    *(uint8_t*)0x7fff001ff025 = v2646;
    *(uint8_t*)0x7fff001ff024 = v2647;
    *(uint8_t*)0x7fff001ff023 = v2648;
    *(uint8_t*)0x7fff001ff022 = v2649;
    *(uint8_t*)0x7fff001ff021 = v2650;
    *(uint8_t*)0x7fff001ff020 = v2651;
    *(uint8_t*)0x7fff001ff01f = v7502;
    *(uint8_t*)0x7fff001ff01e = v7503;
    *(uint8_t*)0x7fff001ff01d = v7504;
    *(uint8_t*)0x7fff001ff01c = v7505;
    *(uint8_t*)0x7fff001ff01b = v7506;
    *(uint8_t*)0x7fff001ff01a = v7507;
    *(uint8_t*)0x7fff001ff019 = v7508;
    *(uint128_t*)0x7fff001ff018 = v9263;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t842;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2595;
    *(uint8_t*)0x7fff001ff006 = v2596;
    *(uint8_t*)0x7fff001ff005 = v2597;
    *(uint8_t*)0x7fff001ff004 = v2598;
    *(uint8_t*)0x7fff001ff003 = v2599;
    *(uint8_t*)0x7fff001ff002 = v2600;
    *(uint8_t*)0x7fff001ff001 = v2601;
    *(uint8_t*)0x7fff001ff000 = v2602;
    *(uint8_t*)0x7fff001fefff = v2584;
    *(uint8_t*)0x7fff001feffe = v2585;
    *(uint8_t*)0x7fff001feffd = v2586;
    *(uint8_t*)0x7fff001feffc = v2587;
    *(uint8_t*)0x7fff001feffb = v2588;
    *(uint8_t*)0x7fff001feffa = v2589;
    *(uint8_t*)0x7fff001feff9 = v2590;
    *(uint128_t*)0x7fff001feff8 = v9324;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t843;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2535;
    *(uint8_t*)0x7fff001fefd6 = v2536;
    *(uint8_t*)0x7fff001fefd5 = v2537;
    *(uint8_t*)0x7fff001fefd4 = v2538;
    *(uint8_t*)0x7fff001fefd3 = v2539;
    *(uint8_t*)0x7fff001fefd2 = v2540;
    *(uint8_t*)0x7fff001fefd1 = v2541;
    *(uint8_t*)0x7fff001fefd0 = v2542;
    *(uint8_t*)0x7fff001fefcf = v2524;
    *(uint8_t*)0x7fff001fefce = v2525;
    *(uint8_t*)0x7fff001fefcd = v2526;
    *(uint8_t*)0x7fff001fefcc = v2527;
    *(uint8_t*)0x7fff001fefcb = v2528;
    *(uint8_t*)0x7fff001fefca = v2529;
    *(uint8_t*)0x7fff001fefc9 = v2530;
    *(uint128_t*)0x7fff001fefc8 = v9415;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t844;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2494;
    *(uint8_t*)0x7fff001fefb6 = v2495;
    *(uint8_t*)0x7fff001fefb5 = v2496;
    *(uint8_t*)0x7fff001fefb4 = v2497;
    *(uint8_t*)0x7fff001fefb3 = v2498;
    *(uint8_t*)0x7fff001fefb2 = v2499;
    *(uint8_t*)0x7fff001fefb1 = v2500;
    *(uint8_t*)0x7fff001fefaf = v2483;
    *(uint8_t*)0x7fff001fefae = v2484;
    *(uint8_t*)0x7fff001fefad = v2485;
    *(uint8_t*)0x7fff001fefac = v2486;
    *(uint8_t*)0x7fff001fefab = v2487;
    *(uint8_t*)0x7fff001fefaa = v2488;
    *(uint8_t*)0x7fff001fefa9 = v2489;
    *(uint128_t*)0x7fff001fefa8 = v9476;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t845;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2472;
    *(uint8_t*)0x7fff001fefa6 = v2473;
    *(uint8_t*)0x7fff001fefa5 = v2474;
    *(uint8_t*)0x7fff001fefa4 = v2475;
    *(uint8_t*)0x7fff001fefa3 = v2476;
    *(uint8_t*)0x7fff001fefa2 = v2477;
    *(uint8_t*)0x7fff001fefa1 = v2478;
    *(uint8_t*)0x7fff001fef9f = v9048;
    *(uint8_t*)0x7fff001fef9e = v9049;
    *(uint8_t*)0x7fff001fef9d = v9050;
    *(uint8_t*)0x7fff001fef9c = v9051;
    *(uint8_t*)0x7fff001fef9b = v9052;
    *(uint8_t*)0x7fff001fef9a = v9053;
    *(uint8_t*)0x7fff001fef99 = v9054;
    *(uint128_t*)0x7fff001fef98 = v9507;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t846;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v7291;
    *(uint8_t*)0x7fff001fef96 = v7292;
    *(uint8_t*)0x7fff001fef95 = v7293;
    *(uint8_t*)0x7fff001fef94 = v7294;
    *(uint8_t*)0x7fff001fef93 = v7295;
    *(uint8_t*)0x7fff001fef92 = v7296;
    *(uint8_t*)0x7fff001fef91 = v7297;
    *(uint8_t*)0x7fff001fef8f = v2431;
    *(uint8_t*)0x7fff001fef8e = v2432;
    *(uint8_t*)0x7fff001fef8d = v2433;
    *(uint8_t*)0x7fff001fef8c = v2434;
    *(uint8_t*)0x7fff001fef8b = v2435;
    *(uint8_t*)0x7fff001fef8a = v2436;
    *(uint8_t*)0x7fff001fef89 = v2437;
    *(uint128_t*)0x7fff001fef88 = v9538;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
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
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x3d;
    *(uint128_t*)0x7fff001fef68 = 0x140003dc3;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t847;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v9017;
    *(uint8_t*)0x7fff001fef56 = v9018;
    *(uint8_t*)0x7fff001fef55 = v9019;
    *(uint8_t*)0x7fff001fef54 = v9020;
    *(uint8_t*)0x7fff001fef53 = v9021;
    *(uint8_t*)0x7fff001fef52 = v9022;
    *(uint8_t*)0x7fff001fef51 = v9023;
    *(uint8_t*)0x7fff001fef4f = v2285;
    *(uint8_t*)0x7fff001fef4e = v2286;
    *(uint8_t*)0x7fff001fef4d = v2287;
    *(uint8_t*)0x7fff001fef4c = v2288;
    *(uint8_t*)0x7fff001fef4b = v2289;
    *(uint8_t*)0x7fff001fef4a = v2290;
    *(uint8_t*)0x7fff001fef49 = v2291;
    *(uint128_t*)0x7fff001fef48 = v9659;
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
    *(uint128_t*)0x7fff001fef38 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t848;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2233;
    *(uint8_t*)0x7fff001fef36 = v2234;
    *(uint8_t*)0x7fff001fef35 = v2235;
    *(uint8_t*)0x7fff001fef34 = v2236;
    *(uint8_t*)0x7fff001fef33 = v2237;
    *(uint8_t*)0x7fff001fef32 = v2238;
    *(uint8_t*)0x7fff001fef31 = v2239;
    *(uint8_t*)0x7fff001fef2f = v2214;
    *(uint8_t*)0x7fff001fef2e = v2215;
    *(uint8_t*)0x7fff001fef2d = v2216;
    *(uint8_t*)0x7fff001fef2c = v2217;
    *(uint8_t*)0x7fff001fef2b = v2218;
    *(uint8_t*)0x7fff001fef2a = v2219;
    *(uint8_t*)0x7fff001fef29 = v2220;
    *(uint128_t*)0x7fff001fef28 = v9720;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t849;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2184;
    *(uint8_t*)0x7fff001fef06 = v2185;
    *(uint8_t*)0x7fff001fef05 = v2186;
    *(uint8_t*)0x7fff001fef04 = v2187;
    *(uint8_t*)0x7fff001fef03 = v2188;
    *(uint8_t*)0x7fff001fef02 = v2189;
    *(uint8_t*)0x7fff001fef01 = v2190;
    *(uint8_t*)0x7fff001feeff = v2165;
    *(uint8_t*)0x7fff001feefe = v2166;
    *(uint8_t*)0x7fff001feefd = v2167;
    *(uint8_t*)0x7fff001feefc = v2168;
    *(uint8_t*)0x7fff001feefb = v2169;
    *(uint8_t*)0x7fff001feefa = v2170;
    *(uint8_t*)0x7fff001feef9 = v2171;
    *(uint128_t*)0x7fff001feef8 = v9811;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x60;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x4;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t850;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2143;
    *(uint8_t*)0x7fff001feee6 = v2144;
    *(uint8_t*)0x7fff001feee5 = v2145;
    *(uint8_t*)0x7fff001feee4 = v2146;
    *(uint8_t*)0x7fff001feee3 = v2147;
    *(uint8_t*)0x7fff001feee2 = v2148;
    *(uint8_t*)0x7fff001feee1 = v2149;
    *(uint8_t*)0x7fff001feee0 = v2150;
    *(uint8_t*)0x7fff001feedf = v7269;
    *(uint8_t*)0x7fff001feede = v7270;
    *(uint8_t*)0x7fff001feedd = v7271;
    *(uint8_t*)0x7fff001feedc = v7272;
    *(uint8_t*)0x7fff001feedb = v7273;
    *(uint8_t*)0x7fff001feeda = v7274;
    *(uint8_t*)0x7fff001feed9 = v7275;
    *(uint128_t*)0x7fff001feed8 = v9872;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t851;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2075;
    *(uint8_t*)0x7fff001feeb6 = v2076;
    *(uint8_t*)0x7fff001feeb5 = v2077;
    *(uint8_t*)0x7fff001feeb4 = v2078;
    *(uint8_t*)0x7fff001feeb3 = v2079;
    *(uint8_t*)0x7fff001feeb2 = v2080;
    *(uint8_t*)0x7fff001feeb1 = v2081;
    *(uint8_t*)0x7fff001feeb0 = v2082;
    *(uint8_t*)0x7fff001feeaf = v9006;
    *(uint8_t*)0x7fff001feeae = v9007;
    *(uint8_t*)0x7fff001feead = v9008;
    *(uint8_t*)0x7fff001feeac = v9009;
    *(uint8_t*)0x7fff001feeab = v9010;
    *(uint8_t*)0x7fff001feeaa = v9011;
    *(uint8_t*)0x7fff001feea9 = v9012;
    *(uint128_t*)0x7fff001feea8 = v9963;

    // 0x14010f710: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeaf = t852;
    *(uint8_t*)0x7fff001feeae = t853;
    *(uint8_t*)0x7fff001feead = t854;
    *(uint8_t*)0x7fff001feeac = t855;
    *(uint8_t*)0x7fff001feeab = t856;
    *(uint8_t*)0x7fff001feeaa = t857;
    *(uint8_t*)0x7fff001feea9 = t858;
    *(uint64_t*)0x7fff001feea8 = v10018;

    // 0x14010f721: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff047 = t859;
    *(uint8_t*)0x7fff001ff046 = t860;
    *(uint8_t*)0x7fff001ff045 = t861;
    *(uint8_t*)0x7fff001ff044 = t862;
    *(uint8_t*)0x7fff001ff043 = t863;
    *(uint8_t*)0x7fff001ff042 = t864;
    *(uint8_t*)0x7fff001ff041 = t865;
    *(uint64_t*)0x7fff001ff040 = v10039;

    // 0x1428b795a: push rbp
    *(uint8_t*)0x7fff001fee97 = t866;
    *(uint8_t*)0x7fff001fee96 = t867;
    *(uint8_t*)0x7fff001fee95 = t868;
    *(uint8_t*)0x7fff001fee94 = t869;
    *(uint8_t*)0x7fff001fee93 = t870;
    *(uint8_t*)0x7fff001fee92 = t871;
    *(uint8_t*)0x7fff001fee91 = t872;
    *(uint64_t*)0x7fff001fee90 = v9173;

    // 0x1428b796a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee67 = t873;
    *(uint8_t*)0x7fff001fee66 = t874;
    *(uint8_t*)0x7fff001fee65 = t875;
    *(uint8_t*)0x7fff001fee64 = t876;
    *(uint8_t*)0x7fff001fee63 = t877;
    *(uint8_t*)0x7fff001fee62 = t878;
    *(uint8_t*)0x7fff001fee61 = t879;
    *(uint64_t*)0x7fff001fee60 = v10100;

    // 0x1428b7983: cmp r9, rax
    *(bytes<0>*)<sym> = t880;

    // 0x1428b79a8: mov esi, eax
    *(bytes<0>*)<sym> = t881;

    // 0x1428b79aa: and esi, ecx
    *(bytes<0>*)<sym> = t882;

    // 0x1428b79ac: lea edx, [rax + 0x60]
    *(bytes<0>*)<sym> = t883;

    // 0x1428b79af: and edx, ecx
    *(bytes<0>*)<sym> = t884;

    // 0x1428b79b8: mov ebx, r8d
    *(bytes<0>*)<sym> = t885;

    // 0x1428b79bb: and ebx, ecx
    *(bytes<0>*)<sym> = t886;

    // 0x1428b79bd: cmp edx, esi
    *(bytes<0>*)<sym> = t887;

    // 0x1428b79bf: adc r8d, 0
    *(bytes<0>*)<sym> = t888;

    // 0x1428b79c6: and esi, ecx
    *(bytes<0>*)<sym> = t889;

    // 0x1428b79d6: mov r14d, r10d
    *(bytes<0>*)<sym> = t890;

    // 0x1428b79d9: and r14d, ecx
    *(bytes<0>*)<sym> = t891;

    // 0x1428b79dc: cmp esi, ebx
    *(bytes<0>*)<sym> = t892;

    // 0x1428b79de: adc r10d, 0
    *(bytes<0>*)<sym> = t893;

    // 0x1428b79e2: and ecx, r10d
    *(bytes<0>*)<sym> = t894;

    // 0x1428b79fd: cmp r14d, ecx
    *(bytes<0>*)<sym> = t895;

    // 0x1428b7a05: movzx eax, cl
    *(bytes<0>*)<sym> = t896;
    *(bytes<0>*)<sym> = t897;

    // 0x1428b7a28: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee77 = t898;
    *(uint8_t*)0x7fff001fee76 = t899;
    *(uint8_t*)0x7fff001fee75 = t900;
    *(uint8_t*)0x7fff001fee74 = t901;
    *(uint8_t*)0x7fff001fee73 = t902;
    *(uint8_t*)0x7fff001fee72 = t903;
    *(uint8_t*)0x7fff001fee71 = t904;
    *(uint64_t*)0x7fff001fee70 = v10113;

    // 0x1428b7a39: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = t905;
    *(uint8_t*)0x7fff001fee6e = t906;
    *(uint8_t*)0x7fff001fee6d = t907;
    *(uint8_t*)0x7fff001fee6c = t908;
    *(uint8_t*)0x7fff001fee6b = t909;
    *(uint8_t*)0x7fff001fee6a = t910;
    *(uint8_t*)0x7fff001fee69 = t911;
    *(uint64_t*)0x7fff001fee68 = v10380;

    // 0x1428b7b63: cmp r14, rax
    *(bytes<0>*)<sym> = t912;

    // 0x1428b7b6f: and r11d, esi
    *(bytes<0>*)<sym> = t913;

    // 0x1428b7c1a: mov ebx, r9d
    *(bytes<0>*)<sym> = t914;

    // 0x1428b7c1d: and ebx, r13d
    *(bytes<0>*)<sym> = t915;

    // 0x1428b7c61: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee8f = t916;
    *(uint8_t*)0x7fff001fee8e = t917;
    *(uint8_t*)0x7fff001fee8d = t918;
    *(uint8_t*)0x7fff001fee8c = t919;
    *(uint8_t*)0x7fff001fee8b = t920;
    *(uint8_t*)0x7fff001fee8a = t921;
    *(uint8_t*)0x7fff001fee89 = t922;
    *(uint64_t*)0x7fff001fee88 = v11020;

    // 0x1428b7c6d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x3d;
    *(uint64_t*)0x7fff001fee78 = v11033;

    // 0x1428b7c79: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v11046;

    // 0x1428b7c85: mov qword ptr [rdi + rcx], r15
    *(uint8_t*)0x7fff001fee5f = t923;
    *(uint8_t*)0x7fff001fee5e = t924;
    *(uint8_t*)0x7fff001fee5d = t925;
    *(uint8_t*)0x7fff001fee5c = t926;
    *(uint8_t*)0x7fff001fee5b = t927;
    *(uint8_t*)0x7fff001fee5a = t928;
    *(uint8_t*)0x7fff001fee59 = t929;
    *(uint64_t*)0x7fff001fee58 = v11061;

    // 0x1428b7ca2: cmp r14, rcx
    *(bytes<0>*)<sym> = t930;

    // 0x1428b7ca8: movzx ecx, r13b
    *(bytes<0>*)<sym> = t931;
    *(bytes<0>*)<sym> = t932;

    // 0x1428b7cac: and edx, ecx
    *(bytes<0>*)<sym> = t933;

    // 0x1428b7d34: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001feeaf = t934;
    *(uint8_t*)0x7fff001feeae = t935;
    *(uint8_t*)0x7fff001feead = t936;
    *(uint8_t*)0x7fff001feeac = t937;
    *(uint8_t*)0x7fff001feeab = t938;
    *(uint8_t*)0x7fff001feeaa = t939;
    *(uint8_t*)0x7fff001feea9 = t940;
    *(uint64_t*)0x7fff001feea8 = v11254;

    // 0x1428b7d38: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001fef57 = t941;
    *(uint8_t*)0x7fff001fef56 = t942;
    *(uint8_t*)0x7fff001fef55 = t943;
    *(uint8_t*)0x7fff001fef54 = t944;
    *(uint8_t*)0x7fff001fef53 = t945;
    *(uint8_t*)0x7fff001fef52 = t946;
    *(uint8_t*)0x7fff001fef51 = t947;
    *(uint64_t*)0x7fff001fef50 = v11281;

    // 0x1428b7d59: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11323;

    // 0x1428b7d7c: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001ff047 = t948;
    *(uint8_t*)0x7fff001ff046 = t949;
    *(uint8_t*)0x7fff001ff045 = t950;
    *(uint8_t*)0x7fff001ff044 = t951;
    *(uint8_t*)0x7fff001ff043 = t952;
    *(uint8_t*)0x7fff001ff042 = t953;
    *(uint8_t*)0x7fff001ff041 = t954;
    *(uint64_t*)0x7fff001ff040 = v11353;

    // 0x1428b7da2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff04f = t955;
    *(uint8_t*)0x7fff001ff04e = t956;
    *(uint8_t*)0x7fff001ff04d = t957;
    *(uint8_t*)0x7fff001ff04c = t958;
    *(uint8_t*)0x7fff001ff04b = t959;
    *(uint8_t*)0x7fff001ff04a = t960;
    *(uint8_t*)0x7fff001ff049 = t961;
    *(uint64_t*)0x7fff001ff048 = v11398;

    // 0x1403e602e: call 0x14038d18e
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x3e;
    *(uint8_t*)0x7fff001feea1 = 0x60;
    *(uint64_t*)0x7fff001feea0 = 0x1403e6033;
```
