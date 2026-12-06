# Devirtualized pseudocode — chain driver_140455227

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140455227` |
| seed | `0xef70aaebd560c8de` |
| insns_emulated | `4000` |
| expected_insns | `1532` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1429 |
| raw mem_writes | 6333 |
| stmts after lifting | 3030 |
| constant-only writes before fold | 1668 |
| constant-only writes after fold  | 1668 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 1035 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x9a0779c3563d3f55
   rcx = 0x0
   rdx = 0x64b87de9d07842bf
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12ce
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2794)
    t2 = (v2809 + v2828)
    t3 = (v2830 - v2800)
    t4 = (v2809 + v3199)
    t5 = (v3201 - v2800)
    t6 = (v3209 - v3161)
    t7 = (v2800 + v2794)
    t8 = (v3229 + v3161)
    t9 = (v3237 + v3225)
   t10 = (v3477 + v3458)
   t11 = (v3833 - v4005)
   t12 = (v4062 + v4053)
   t13 = (v4078 + v4070)
   t14 = (v4219 - v4211)
   t15 = (v4221 + v4196)
   t16 = (v4136 - v4088)
   t17 = (v4088 + v4237)
   t18 = (v4229 - v4336)
   t19 = (v4348 + v4340)
   t20 = (v4459 - v4364)
   t21 = (v4467 + v4364)
   t22 = zext<?>(v5680)
   t23 = zext<?>(v5698)
   t24 = (v6644 ^ v6640)
   t25 = (v6646 * v6640)
   t26 = (v6657 >> 0x3c)
   t27 = (v6666 >> 0x20)
   t28 = (v6668 >> (zext<64>(extract<7:0>(v6659)) & 0x3f))
   t29 = (v6675 ^ v6653)
   t30 = (v6692 * v6640)
   t31 = (v6705 ^ v6703)
   t32 = (v6707 * v6703)
   t33 = (v6718 >> 0x3c)
   t34 = (v6727 >> 0x20)
   t35 = (v6729 >> (zext<64>(extract<7:0>(v6720)) & 0x3f))
   t36 = (v6736 ^ v6714)
   t37 = (v6743 * v6703)
   t38 = (v6750 ^ v6699)
   t39 = (v6761 ^ v6754)
   t40 = (v6772 ^ v6770)
   t41 = (v6776 * v6770)
   t42 = (v6787 >> 0x3c)
   t43 = (v6796 >> 0x20)
   t44 = (v6798 >> (zext<64>(extract<7:0>(v6789)) & 0x3f))
   t45 = (v6805 ^ v6783)
   t46 = (v6812 * v6770)
   t47 = (v6819 ^ v6699)
   t48 = (v6830 ^ v6823)
   t49 = (v6832 | v6763)
   t50 = concat(0x0, ((v6872 == 1) ? 0x1 : 0x0))
   t51 = (v6885 ^ v6883)
   t52 = (v6887 * v6883)
   t53 = (v6898 >> 0x3c)
   t54 = (v6907 >> 0x20)
   t55 = (v6909 >> (zext<64>(extract<7:0>(v6900)) & 0x3f))
   t56 = (v6916 ^ v6894)
   t57 = (v6923 * v6883)
   t58 = (v6930 ^ v6699)
   t59 = concat(0x0, ((v6956 == 1) ? 0x1 : 0x0))
   t60 = (v6964 ^ v6962)
   t61 = (v6966 * v6962)
   t62 = (v6977 >> 0x3c)
   t63 = (v6986 >> 0x20)
   t64 = (v6988 >> (zext<64>(extract<7:0>(v6979)) & 0x3f))
   t65 = (v6995 ^ v6973)
   t66 = (v7022 * v6962)
   t67 = (v7029 ^ v6699)
   t68 = (v7051 - v6224)
   t69 = (v7053 - v6413)
   t70 = (v7085 + v7077)
   t71 = (v7199 - v7190)
   t72 = (v7190 + v7211)
   t73 = zext<?>(v7240)
   t74 = zext<?>(v7255)
   t75 = concat(extract<63:8>(v7247), (extract<7:0>(v7240) >> 0x5))
   t76 = concat(extract<63:8>(v7265), (extract<7:0>((0x10 + v7247)) & 0x10))
   t77 = concat(extract<63:8>(v7247), ((extract<7:0>(v7240) >> 0x5) + zext<?>(v7276)))
   t78 = concat(extract<63:8>(v7247), (((extract<7:0>(v7240) >> 0x5) + zext<?>(v7276)) << 0x5))
   t79 = concat(extract<63:8>(v7256), (extract<7:0>((0x10 + v7247)) & 0x1f))
   t80 = concat(extract<63:8>(v7256), ((extract<7:0>((0x10 + v7247)) & 0x1f) | (((extract<7:0>(v7240) >> 0x5) + zext<?>(v7276)) << 0x5)))
   t81 = zext<?>(v7526)
   t82 = zext<?>(v7636)
   t83 = zext<?>(v7650)
   t84 = zext<?>(v7659)
   t85 = zext<?>(v7672)
   t86 = (v7673 - v7215)
   t87 = (v7211 + v7691)
   t88 = (v7201 - v7695)
   t89 = (v7711 * v7197)
   t90 = -(v7215)
   t91 = (v7713 - v7215)
   t92 = (v7215 + v7691)
   t93 = (v7721 - v7691)
   t94 = (v7735 - v7691)
   t95 = (v7743 - v7691)
   t96 = (v7789 + v7825)
   t97 = (v7805 - v7825)
   t98 = (v7815 - v7825)
   t99 = (v7913 + v2794)
  t100 = (v7928 - v7920)
  t101 = (v7930 + v7966)
  t102 = (v7966 & 0xffffffffffffff00)
  t103 = (v7970 + v7930)
  t104 = (v7977 + v7985)
  t105 = (v7987 - v7999)
  t106 = (v8019 - v7920)
  t107 = (v8026 - v7999)
  t108 = (v7999 + v8015)
  t109 = (v8034 - v8015)
  t110 = (v7968 - v8042)
  t111 = (v8076 + v8068)
  t112 = (v8086 + v7920)
  t113 = (v8042 + v8088)
  t114 = (v8107 - v8142)
  t115 = (v8123 + v8142)
  t116 = -(v8222)
  t117 = (v8303 - v8296)
  t118 = (v8296 + v8358)
  t119 = (v8364 - v8358)
  t120 = (v8413 + v8411)
  t121 = (v8440 - v8425)
  t122 = (v8450 + v8411)
  t123 = (v8415 - v8425)
  t124 = (v8478 - v8474)
  t125 = (v8442 - v8425)
  t126 = (v8508 - v8474)
  t127 = (v8524 + v8516)
  t128 = (v8542 + v8425)
  t129 = (v8550 + v8474)
  t130 = (v8566 - v8534)
  t131 = (v8574 + v8534)
  t132 = (v8598 + v8590)
  t133 = -(v8639)
  t134 = (v8639 + v8651)
  t135 = (v8665 - v8655)
  t136 = (v8680 + v8672)
  t137 = (v8655 + v8690)
  t138 = (v8690 + v8651)
  t139 = (v8641 - v8702)
  t140 = (v8724 - v8733)
  t141 = (v8743 + v8735)
  t142 = -(v8694)
  t143 = (v8733 + v8773)
  t144 = (v8763 - v8773)
  t145 = (v8793 - v8777)
  t146 = -(v8852)
  t147 = (v8885 * v8887)
  t148 = (v8889 + v8893)
  t149 = (v8893 + v8887)
  t150 = (v8895 - v8913)
  t151 = (v8903 - v8913)
  t152 = (v8913 + v8088)
  t153 = (v9008 - v8988)
  t154 = (v9057 - v9112)
  t155 = (v9114 + v9099)
  t156 = (v9130 + v9122)
  t157 = (v9140 + v9112)
  t158 = (v9108 - v9144)
  t159 = (v9160 + v9152)
  t160 = (v9174 - v9144)
  t161 = (v9245 - v9225)
  t162 = concat(extract<63:8>(v9294), 0x0)
  t163 = (v9292 - v9298)
  t164 = (v9298 + v9312)
  t165 = (v9324 - v9316)
  t166 = (v9316 + v9334)
  t167 = (v9334 + v9312)
  t168 = (v9310 - v9346)
  t169 = zext<?>(v9379)
  t170 = zext<?>(v9387)
  t171 = zext<?>(v9396)
  t172 = zext<?>(v9399)
  t173 = zext<?>(v9410)
  t174 = zext<?>(v9462)
  t175 = zext<?>(v9465)
  t176 = zext<?>(v9473)
  t177 = zext<?>(v9481)
  t178 = (v9516 >> 0x1a)
  t179 = zext<?>(v9525)
  t180 = zext<?>(v9528)
  t181 = concat(0x0, (((~(v9552) & ~(v9556)) == 1) ? 0x1 : 0x0))
  t182 = (v9576 >> 0x19)
  t183 = zext<?>(v9602)
  t184 = zext<?>(v9610)
  t185 = zext<?>(v9619)
  t186 = concat(0x0, (((~(v9648) & ~(v9652)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v9656)
  t188 = zext<?>(v9667)
  t189 = zext<?>(v9676)
  t190 = (v9677 << 0x1a)
  t191 = (v9489 | v9687)
  t192 = zext<?>(v9712)
  t193 = zext<?>(v9720)
  t194 = (v9737 >> 0x34)
  t195 = concat(0x0, (((~(v9755) & ~(v9759)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v9763)
  t197 = zext<?>(v9772)
  t198 = concat(0x0, ((v9793 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v9797)
  t200 = zext<?>(v9805)
  t201 = (v9112 >> 0x33)
  t202 = zext<?>(v9872)
  t203 = concat(0x0, (((~(v9889) & ~(v9893)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v10081)
  t205 = zext<?>(v10090)
  t206 = concat(0x0, ((v10111 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v10115)
  t208 = zext<?>(v10123)
  t209 = zext<?>(v10131)
  t210 = zext<?>(v10140)
  t211 = zext<?>(v10143)
  t212 = zext<?>(v10152)
  t213 = zext<?>(v10161)
  t214 = (v10170 & v9694)
  t215 = (v10162 << 0x34)
  t216 = (v10172 | v10179)
  t217 = (v10193 & v10186)
  t218 = (v10186 >> 0x2a)
  t219 = (v10209 * v10202)
  t220 = (v10215 * v10195)
  t221 = (v10217 + v10211)
  t222 = (v10239 * v10221)
  t223 = (v10221 - v9436)
  t224 = (v10241 - v9436)
  t225 = (v9436 + v10255)
  t226 = (v10259 - v10255)
  t227 = (v10231 - v10255)
  t228 = (v10553 + v7033)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2403)
  t293 = extract<55:48>(v2403)
  t294 = extract<47:40>(v2403)
  t295 = extract<39:32>(v2403)
  t296 = extract<31:24>(v2403)
  t297 = extract<23:16>(v2403)
  t298 = extract<15:8>(v2403)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<63:56>(v2794)
  t314 = extract<55:48>(v2794)
  t315 = extract<47:40>(v2794)
  t316 = extract<39:32>(v2794)
  t317 = extract<31:24>(v2794)
  t318 = extract<23:16>(v2794)
  t319 = extract<15:8>(v2794)
  t320 = extract<63:56>(v3479)
  t321 = extract<55:48>(v3479)
  t322 = extract<47:40>(v3479)
  t323 = extract<39:32>(v3479)
  t324 = extract<31:24>(v3479)
  t325 = extract<23:16>(v3479)
  t326 = extract<15:8>(v3479)
  t327 = extract<63:56>(v3742)
  t328 = extract<55:48>(v3742)
  t329 = extract<47:40>(v3742)
  t330 = extract<39:32>(v3742)
  t331 = extract<31:24>(v3742)
  t332 = extract<23:16>(v3742)
  t333 = extract<15:8>(v3742)
  t334 = extract<63:56>(v3755)
  t335 = extract<55:48>(v3755)
  t336 = extract<47:40>(v3755)
  t337 = extract<39:32>(v3755)
  t338 = extract<31:24>(v3755)
  t339 = extract<23:16>(v3755)
  t340 = extract<15:8>(v3755)
  t341 = extract<63:56>(v3781)
  t342 = extract<55:48>(v3781)
  t343 = extract<47:40>(v3781)
  t344 = extract<39:32>(v3781)
  t345 = extract<31:24>(v3781)
  t346 = extract<23:16>(v3781)
  t347 = extract<15:8>(v3781)
  t348 = extract<63:56>(v3794)
  t349 = extract<55:48>(v3794)
  t350 = extract<47:40>(v3794)
  t351 = extract<39:32>(v3794)
  t352 = extract<31:24>(v3794)
  t353 = extract<23:16>(v3794)
  t354 = extract<15:8>(v3794)
  t355 = extract<63:56>(v3820)
  t356 = extract<55:48>(v3820)
  t357 = extract<47:40>(v3820)
  t358 = extract<39:32>(v3820)
  t359 = extract<31:24>(v3820)
  t360 = extract<23:16>(v3820)
  t361 = extract<15:8>(v3820)
  t362 = extract<63:56>(v3833)
  t363 = extract<55:48>(v3833)
  t364 = extract<47:40>(v3833)
  t365 = extract<39:32>(v3833)
  t366 = extract<31:24>(v3833)
  t367 = extract<23:16>(v3833)
  t368 = extract<15:8>(v3833)
  t369 = extract<63:56>(v3846)
  t370 = extract<55:48>(v3846)
  t371 = extract<47:40>(v3846)
  t372 = extract<39:32>(v3846)
  t373 = extract<31:24>(v3846)
  t374 = extract<23:16>(v3846)
  t375 = extract<15:8>(v3846)
  t376 = extract<63:56>(v3859)
  t377 = extract<55:48>(v3859)
  t378 = extract<47:40>(v3859)
  t379 = extract<39:32>(v3859)
  t380 = extract<31:24>(v3859)
  t381 = extract<23:16>(v3859)
  t382 = extract<15:8>(v3859)
  t383 = extract<63:56>(v3872)
  t384 = extract<55:48>(v3872)
  t385 = extract<47:40>(v3872)
  t386 = extract<39:32>(v3872)
  t387 = extract<31:24>(v3872)
  t388 = extract<23:16>(v3872)
  t389 = extract<15:8>(v3872)
  t390 = (0x970e329b * extract<31:0>(v3833))
  t391 = (v5680 + 0x4)
  t392 = (v6934 - v6941)
  t393 = extract<63:56>(v7033)
  t394 = extract<55:48>(v7033)
  t395 = extract<47:40>(v7033)
  t396 = extract<39:32>(v7033)
  t397 = extract<31:24>(v7033)
  t398 = extract<23:16>(v7033)
  t399 = extract<15:8>(v7033)
  t400 = (0x9b9e021b * extract<31:0>(v3833))
  t401 = extract<31:0>((0x10 + v7247))
  t402 = ((extract<7:0>((0x10 + v7247)) & 0x10) - 0x1)
  t403 = extract<7:0>(v5698)
  t404 = zext<?>(v7525)
  t405 = extract<63:56>(v7527)
  t406 = extract<55:48>(v7527)
  t407 = extract<47:40>(v7527)
  t408 = extract<39:32>(v7527)
  t409 = extract<31:24>(v7526)
  t410 = extract<23:16>(v7526)
  t411 = extract<15:8>(v7526)
  t412 = extract<15:0>(v7526)
  t413 = ((extract<7:0>((0x10 + v7247)) & 0x1f) | (((extract<7:0>(v7240) >> 0x5) + zext<?>(v7276)) << 0x5))
  t414 = zext<?>(v7635)
  t415 = (0x6e52135c - v7636)
  t416 = (v7650 + 0x836d2690)
  t417 = (v7659 + v7636)
  t418 = extract<63:56>(v7890)
  t419 = extract<55:48>(v7890)
  t420 = extract<47:40>(v7890)
  t421 = extract<39:32>(v7890)
  t422 = extract<31:24>(v7890)
  t423 = extract<23:16>(v7890)
  t424 = extract<15:8>(v7890)
  t425 = extract<63:56>(v7930)
  t426 = extract<55:48>(v7930)
  t427 = extract<47:40>(v7930)
  t428 = extract<39:32>(v7930)
  t429 = extract<31:24>(v7930)
  t430 = extract<23:16>(v7930)
  t431 = extract<15:8>(v7930)
  t432 = extract<63:56>(v8088)
  t433 = extract<55:48>(v8088)
  t434 = extract<47:40>(v8088)
  t435 = extract<39:32>(v8088)
  t436 = extract<31:24>(v8088)
  t437 = extract<23:16>(v8088)
  t438 = extract<15:8>(v8088)
  t439 = extract<63:56>(v8166)
  t440 = extract<55:48>(v8166)
  t441 = extract<47:40>(v8166)
  t442 = extract<39:32>(v8166)
  t443 = extract<31:24>(v8166)
  t444 = extract<23:16>(v8166)
  t445 = extract<15:8>(v8166)
  t446 = extract<63:56>(v8236)
  t447 = extract<55:48>(v8236)
  t448 = extract<47:40>(v8236)
  t449 = extract<39:32>(v8236)
  t450 = extract<31:24>(v8236)
  t451 = extract<23:16>(v8236)
  t452 = extract<15:8>(v8236)
  t453 = extract<63:56>(v8392)
  t454 = extract<55:48>(v8392)
  t455 = extract<47:40>(v8392)
  t456 = extract<39:32>(v8392)
  t457 = extract<31:24>(v8392)
  t458 = extract<23:16>(v8392)
  t459 = extract<15:8>(v8392)
  t460 = extract<63:56>(v8612)
  t461 = extract<55:48>(v8612)
  t462 = extract<47:40>(v8612)
  t463 = extract<39:32>(v8612)
  t464 = extract<31:24>(v8612)
  t465 = extract<23:16>(v8612)
  t466 = extract<15:8>(v8612)
  t467 = extract<63:56>(v8829)
  t468 = extract<55:48>(v8829)
  t469 = extract<47:40>(v8829)
  t470 = extract<39:32>(v8829)
  t471 = extract<31:24>(v8829)
  t472 = extract<23:16>(v8829)
  t473 = extract<15:8>(v8829)
  t474 = extract<63:56>(v8866)
  t475 = extract<55:48>(v8866)
  t476 = extract<47:40>(v8866)
  t477 = extract<39:32>(v8866)
  t478 = extract<31:24>(v8866)
  t479 = extract<23:16>(v8866)
  t480 = extract<15:8>(v8866)
  t481 = extract<63:56>(v8965)
  t482 = extract<55:48>(v8965)
  t483 = extract<47:40>(v8965)
  t484 = extract<39:32>(v8965)
  t485 = extract<31:24>(v8965)
  t486 = extract<23:16>(v8965)
  t487 = extract<15:8>(v8965)
  t488 = extract<63:56>(v9036)
  t489 = extract<55:48>(v9036)
  t490 = extract<47:40>(v9036)
  t491 = extract<39:32>(v9036)
  t492 = extract<31:24>(v9036)
  t493 = extract<23:16>(v9036)
  t494 = extract<15:8>(v9036)
  t495 = extract<63:56>(v9204)
  t496 = extract<55:48>(v9204)
  t497 = extract<47:40>(v9204)
  t498 = extract<39:32>(v9204)
  t499 = extract<31:24>(v9204)
  t500 = extract<23:16>(v9204)
  t501 = extract<15:8>(v9204)
  t502 = extract<63:56>(v9273)
  t503 = extract<55:48>(v9273)
  t504 = extract<47:40>(v9273)
  t505 = extract<39:32>(v9273)
  t506 = extract<31:24>(v9273)
  t507 = extract<23:16>(v9273)
  t508 = extract<15:8>(v9273)
  t509 = extract<63:56>(v9354)
  t510 = extract<55:48>(v9354)
  t511 = extract<47:40>(v9354)
  t512 = extract<39:32>(v9354)
  t513 = extract<31:24>(v9354)
  t514 = extract<23:16>(v9354)
  t515 = extract<15:8>(v9354)
  t516 = (0x26af1c3 & extract<31:0>(v9112))
  t517 = (v9379 + v9379)
  t518 = extract<31:0>(v9112)
  t519 = (v9396 + 0x26af1c3)
  t520 = (v9399 - v9387)
  t521 = (v9462 & 0x3ffffff)
  t522 = (v9399 & 0x3ffffff)
  t523 = (v9410 & 0x3ffffff)
  t524 = extract<31:0>(v9518)
  t525 = (v9525 & 0x3ffffff)
  t526 = extract<31:24>(v9528)
  t527 = extract<23:16>(v9528)
  t528 = extract<15:8>(v9528)
  t529 = (v9465 - v9473)
  t530 = (0x56e1d23 & extract<31:0>(v9578))
  t531 = (v9610 + extract<31:0>(v9558))
  t532 = (v9481 - v9473)
  t533 = (v9619 + 0x2b70e91)
  t534 = (v9656 - extract<31:0>(v9654))
  t535 = (v9667 - v9602)
  t536 = extract<63:56>(v9694)
  t537 = extract<55:48>(v9694)
  t538 = extract<47:40>(v9694)
  t539 = extract<39:32>(v9694)
  t540 = extract<31:24>(v9694)
  t541 = extract<23:16>(v9694)
  t542 = extract<15:8>(v9694)
  t543 = (v9656 & 0x3ffffff)
  t544 = (v9676 & 0x3ffffff)
  t545 = (v9528 - v9712)
  t546 = extract<31:0>(v9558)
  t547 = (v9763 & 0x3ffffff)
  t548 = (v9772 - 0x148f16f)
  t549 = (extract<31:0>(v9795) & extract<31:0>(v9558))
  t550 = (v9797 | extract<31:0>(v9761))
  t551 = (0x703 & extract<31:0>(v9813))
  t552 = (v9720 - v9712)
  t553 = extract<63:56>(v9910)
  t554 = extract<55:48>(v9910)
  t555 = extract<47:40>(v9910)
  t556 = extract<39:32>(v9910)
  t557 = extract<31:24>(v9910)
  t558 = extract<23:16>(v9910)
  t559 = extract<15:8>(v9910)
  t560 = extract<63:56>(v9923)
  t561 = extract<55:48>(v9923)
  t562 = extract<47:40>(v9923)
  t563 = extract<39:32>(v9923)
  t564 = extract<31:24>(v9923)
  t565 = extract<23:16>(v9923)
  t566 = extract<15:8>(v9923)
  t567 = extract<63:56>(v9949)
  t568 = extract<55:48>(v9949)
  t569 = extract<47:40>(v9949)
  t570 = extract<39:32>(v9949)
  t571 = extract<31:24>(v9949)
  t572 = extract<23:16>(v9949)
  t573 = extract<15:8>(v9949)
  t574 = extract<63:56>(v9962)
  t575 = extract<55:48>(v9962)
  t576 = extract<47:40>(v9962)
  t577 = extract<39:32>(v9962)
  t578 = extract<31:24>(v9962)
  t579 = extract<23:16>(v9962)
  t580 = extract<15:8>(v9962)
  t581 = extract<63:56>(v9988)
  t582 = extract<55:48>(v9988)
  t583 = extract<47:40>(v9988)
  t584 = extract<39:32>(v9988)
  t585 = extract<31:24>(v9988)
  t586 = extract<23:16>(v9988)
  t587 = extract<15:8>(v9988)
  t588 = extract<63:56>(v10001)
  t589 = extract<55:48>(v10001)
  t590 = extract<47:40>(v10001)
  t591 = extract<39:32>(v10001)
  t592 = extract<31:24>(v10001)
  t593 = extract<23:16>(v10001)
  t594 = extract<15:8>(v10001)
  t595 = extract<63:56>(v10014)
  t596 = extract<55:48>(v10014)
  t597 = extract<47:40>(v10014)
  t598 = extract<39:32>(v10014)
  t599 = extract<31:24>(v10014)
  t600 = extract<23:16>(v10014)
  t601 = extract<15:8>(v10014)
  t602 = extract<63:56>(v10027)
  t603 = extract<55:48>(v10027)
  t604 = extract<47:40>(v10027)
  t605 = extract<39:32>(v10027)
  t606 = extract<31:24>(v10027)
  t607 = extract<23:16>(v10027)
  t608 = extract<15:8>(v10027)
  t609 = extract<63:56>(v10040)
  t610 = extract<55:48>(v10040)
  t611 = extract<47:40>(v10040)
  t612 = extract<39:32>(v10040)
  t613 = extract<31:24>(v10040)
  t614 = extract<23:16>(v10040)
  t615 = extract<15:8>(v10040)
  t616 = extract<63:56>(v10053)
  t617 = extract<55:48>(v10053)
  t618 = extract<47:40>(v10053)
  t619 = extract<39:32>(v10053)
  t620 = extract<31:24>(v10053)
  t621 = extract<23:16>(v10053)
  t622 = extract<15:8>(v10053)
  t623 = extract<63:56>(v10068)
  t624 = extract<55:48>(v10068)
  t625 = extract<47:40>(v10068)
  t626 = extract<39:32>(v10068)
  t627 = extract<31:24>(v10068)
  t628 = extract<23:16>(v10068)
  t629 = extract<15:8>(v10068)
  t630 = (v9602 + extract<31:0>(v9654))
  t631 = -(v10081)
  t632 = (v10090 & 0x3ffffff)
  t633 = (extract<31:0>(v10113) & extract<31:0>(v9654))
  t634 = (v10115 | extract<31:0>(v10066))
  t635 = (v10123 + v9872)
  t636 = extract<31:0>(v9739)
  t637 = (v10140 + 0x381)
  t638 = (v10143 + v9805)
  t639 = (v10152 - v10131)
  t640 = extract<63:56>(v10321)
  t641 = extract<55:48>(v10321)
  t642 = extract<47:40>(v10321)
  t643 = extract<39:32>(v10321)
  t644 = extract<31:24>(v10321)
  t645 = extract<23:16>(v10321)
  t646 = extract<15:8>(v10321)
  t647 = extract<7:0>(v10848)
  t648 = (0x2 * extract<7:0>(v10848))
  t649 = (0x3 * extract<7:0>(v10848))
  t650 = (0x4 * extract<7:0>(v10848))
  t651 = (0x5 * extract<7:0>(v10848))
  t652 = (0x6 * extract<7:0>(v10848))
  t653 = (0x7 * extract<7:0>(v10848))
  t654 = (0x8 * extract<7:0>(v10848))
  t655 = (0x9 * extract<7:0>(v10848))
  t656 = (0xa * extract<7:0>(v10848))
  t657 = (0xb * extract<7:0>(v10848))
  t658 = (0xc * extract<7:0>(v10848))
  t659 = (0xd * extract<7:0>(v10848))
  t660 = (0xe * extract<7:0>(v10848))
  t661 = (0xf * extract<7:0>(v10848))
  t662 = (0x10 * extract<7:0>(v10848))
  t663 = (0x11 * extract<7:0>(v10848))
  t664 = (0x12 * extract<7:0>(v10848))
  t665 = (0x13 * extract<7:0>(v10848))
  t666 = (0x14 * extract<7:0>(v10848))
  t667 = (0x15 * extract<7:0>(v10848))
  t668 = (0x16 * extract<7:0>(v10848))
  t669 = (0x17 * extract<7:0>(v10848))
  t670 = (0x18 * extract<7:0>(v10848))
  t671 = (0x19 * extract<7:0>(v10848))
  t672 = (0x1a * extract<7:0>(v10848))
  t673 = (0x1b * extract<7:0>(v10848))
  t674 = (0x1c * extract<7:0>(v10848))
  t675 = (0x1d * extract<7:0>(v10848))
  t676 = (0x1e * extract<7:0>(v10848))
  t677 = (0x1f * extract<7:0>(v10848))
  t678 = (0x20 * extract<7:0>(v10848))
  t679 = (0x21 * extract<7:0>(v10848))
  t680 = (0x22 * extract<7:0>(v10848))
  t681 = (0x23 * extract<7:0>(v10848))
  t682 = (0x24 * extract<7:0>(v10848))
  t683 = (0x25 * extract<7:0>(v10848))
  t684 = (0x26 * extract<7:0>(v10848))
  t685 = (0x27 * extract<7:0>(v10848))
  t686 = (0x28 * extract<7:0>(v10848))
  t687 = (0x29 * extract<7:0>(v10848))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14121ae0e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407ca238: mov rbp, rsp
    rbp = v2770;

    // 0x1407ca242: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1407ca24a: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x1407ca252: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1407ca271: sub rax, r11
    rax = t1;

    // 0x1407ca27f: lea rsi, [rax + rcx]
    rsi = t2;

    // 0x1407ca28d: mov rdi, r9
    rdi = v2792;

    // 0x1407ca290: mov rbx, r9
    rbx = v2792;

    // 0x1407ca293: xor rdi, rdx
    rdi = v2832;

    // 0x1407ca29a: mov rcx, rdi
    rcx = v2845;

    // 0x1407ca2a1: mov r9, rdi
    r9 = v2845;

    // 0x1407ca2ab: sub rsi, r8
    rsi = t3;

    // 0x1407ca2b5: mov r10, r9
    r10 = v2889;

    // 0x1407ca2c2: mov rdi, rbx
    rdi = v2836;

    // 0x1407ca2c5: mov r14, rbx
    r14 = v2836;

    // 0x1407ca2c8: xor rdi, rdx
    rdi = v2895;

    // 0x1407ca2cf: mov rcx, rdi
    rcx = v2908;

    // 0x1407ca2d6: mov r9, rdi
    r9 = v2908;

    // 0x1407ca2ea: mov rbx, r10
    rbx = v2893;

    // 0x1407ca304: mov r9, r14
    r9 = v2899;

    // 0x1407ca30b: xor r9, rdx
    r9 = v2966;

    // 0x1407ca312: mov rcx, r9
    rcx = v2988;

    // 0x1407ca319: mov r10, r9
    r10 = v2988;

    // 0x1407ca340: or rcx, rdi
    rcx = v2959;

    // 0x1407ca350: mov r9, r14
    r9 = v2899;

    // 0x1407ca353: xor r9, rdi
    r9 = v3071;

    // 0x1407ca35a: mov rcx, r9
    rcx = v3082;

    // 0x1407ca361: mov r10, r9
    r10 = v3082;

    // 0x1407ca390: imul rsi, rcx
    rsi = v2874;

    // 0x1407ca3a0: mov rdi, r15
    rdi = v2796;

    // 0x1407ca3ad: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1407ca3bc: add rax, r15
    rax = t4;

    // 0x1407ca3bf: sub rax, r8
    rax = t5;

    // 0x1407ca3c2: sub rax, rsi
    rax = t6;

    // 0x1407ca3c5: imul rax, rdx
    rax = v3217;

    // 0x1407ca3c9: add r8, r11
    r8 = t7;

    // 0x1407ca3cc: add r8, rsi
    r8 = t8;

    // 0x1407ca3cf: add r8, rax
    r8 = t9;

    // 0x1407ca3e2: mov r14, rdi
    r14 = v3174;

    // 0x1407ca408: mov rdx, rax
    rdx = v3283;

    // 0x1407ca418: mov r11, rax
    r11 = v3283;

    // 0x1407ca41b: mov r10, rax
    r10 = v3283;

    // 0x1407ca425: mov rdi, rdx
    rdi = v3302;

    // 0x1407ca45e: mov rdx, rbx
    rdx = v3197;

    // 0x1407ca486: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1407ca48e: add rax, rdx
    rax = t10;

    // 0x1407ca4a6: mov rdx, rsi
    rdx = v3298;

    // 0x1407ca4d0: mov rbx, rdi
    rbx = v3337;

    // 0x1407ca4e4: mov rdi, r15
    rdi = v3199;

    // 0x1407ca4f3: mov rsi, r10
    rsi = v3320;

    // 0x1407ca51b: mov rdi, rsi
    rdi = v3636;

    // 0x1407ca52a: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2673;

    // 0x1407ca531: mov rdx, qword ptr [rsi]
    rdx = v2710;

    // 0x1407ca53b: mov rdx, qword ptr [rsi + 8]
    rdx = v2048;

    // 0x1407ca546: mov rdx, qword ptr [rsi + 0x30]
    rdx = v2050;

    // 0x1407ca55c: mov rdx, qword ptr [rsi + 0x50]
    rdx = v2054;

    // 0x1407ca567: mov rdx, qword ptr [rsi + 0x88]
    rdx = v2058;

    // 0x1407ca575: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x1407ca583: mov rdx, qword ptr [rsi + 0x100]
    rdx = v2055;

    // 0x1407ca591: mov r14, qword ptr [rsi + 0x120]
    r14 = v2057;

    // 0x1407ca59c: mov rdx, qword ptr [rsi + 0x150]
    rdx = v2403;

    // 0x1407ca5aa: mov rdx, qword ptr [rsi + 0x158]
    rdx = v2059;

    // 0x1407ca5b5: mov rdx, qword ptr [rsi + 0x170]
    rdx = v2049;

    // 0x1407ca5f6: mov rbx, rdi
    rbx = v3700;

    // 0x1407ca613: mov rdx, qword ptr [rbp - 8]
    rdx = v3394;

    // 0x1407ca622: mov rdi, rsi
    rdi = v3900;

    // 0x1407ca638: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3270;

    // 0x1407ca653: mov r9, rdi
    r9 = v4005;

    // 0x1407ca656: sub r14, rdi
    r14 = t11;

    // 0x1407ca659: add r14, rax
    r14 = t12;

    // 0x1407ca666: add rdi, r14
    rdi = t13;

    // 0x1407ca669: imul rdi, rcx
    rdi = v4080;

    // 0x1407ca6a2: mov r14, rsi
    r14 = v4028;

    // 0x1407ca6a5: mov rax, qword ptr [rbp - 0x50]
    rax = v3197;

    // 0x1407ca6cb: imul rbx, qword ptr [rbp - 0x38]
    rbx = v4188;

    // 0x1407ca6e3: mov rax, qword ptr [rbp - 0x58]
    rax = v2794;

    // 0x1407ca6e7: sub rax, rcx
    rax = t14;

    // 0x1407ca6ea: add rax, rsi
    rax = t15;

    // 0x1407ca6f4: mov rsi, qword ptr [r12 + r14]
    rsi = v3977;

    // 0x1407ca6ff: mov rsi, qword ptr [r13 + r14]
    rsi = v3977;

    // 0x1407ca70b: mov rsi, qword ptr [r15 + r14]
    rsi = v3977;

    // 0x1407ca716: mov rsi, qword ptr [r10 + r14]
    rsi = v3977;

    // 0x1407ca721: mov rsi, qword ptr [r8 + r14]
    rsi = v3977;

    // 0x1407ca72c: sub rdx, rdi
    rdx = t16;

    // 0x1407ca72f: lea r8, [rdi + r14]
    r8 = t17;

    // 0x1407ca733: mov r15, r14
    r15 = v4237;

    // 0x1407ca736: mov r14, qword ptr [rbp - 0x50]
    r14 = v3197;

    // 0x1407ca744: imul rdi, qword ptr [rbp - 0x30]
    rdi = v4328;

    // 0x1407ca749: sub rax, rdi
    rax = t18;

    // 0x1407ca756: add rsi, rax
    rsi = t19;

    // 0x1407ca759: mov r12, qword ptr [rbp - 0x18]
    r12 = v3272;

    // 0x1407ca761: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4350;

    // 0x1407ca76b: mov r10, qword ptr [rbp - 0x28]
    r10 = v3700;

    // 0x1407ca7a9: sub r9, rsi
    r9 = t20;

    // 0x1407ca7ac: add rcx, rsi
    rcx = t21;

    // 0x1407ca7b3: add rcx, r9
    rcx = v4483;

    // 0x1407ca7d2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3270;

    // 0x1407ca7e6: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4159;

    // 0x1407ca7f1: mov r10, qword ptr [rbp - 0x38]
    r10 = v3143;

    // 0x1407ca7f5: imul rdx, r10
    rdx = v4541;

    // 0x1407ca805: mov r8, qword ptr [rbp - 0x30]
    r8 = v3184;

    // 0x1407ca809: imul rcx, r8
    rcx = v4557;

    // 0x1407ca82b: mov rax, r9
    rax = v4539;

    // 0x1407ca83e: imul rax, r10
    rax = v4629;

    // 0x1407ca862: imul rdx, r8
    rdx = v4668;

    // 0x1407ca886: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3700;

    // 0x1407ca894: mov r13, qword ptr [rbp - 0x20]
    r13 = v4038;

    // 0x1407ca898: imul rsi, r13
    rsi = v4707;

    // 0x1407ca8ab: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3419;

    // 0x1407ca8cb: add rax, r11
    rax = v4827;

    // 0x1407ca8fe: imul rcx, r10
    rcx = v4881;

    // 0x1407ca90e: mov r11, r8
    r11 = v4581;

    // 0x1407ca911: imul rax, r8
    rax = v4895;

    // 0x1407ca93d: imul rcx, r10
    rcx = v4963;

    // 0x1407ca94d: imul rax, r8
    rax = v4977;

    // 0x1407ca978: imul r9, r10
    r9 = v5043;

    // 0x1407ca99c: imul rcx, r8
    rcx = v5082;

    // 0x1407ca9c0: mov r8, r13
    r8 = v4732;

    // 0x1407ca9c3: imul rsi, r13
    rsi = v5121;

    // 0x1407ca9c7: mov rdx, r9
    rdx = v5055;

    // 0x1407ca9e3: add rdx, r15
    rdx = v5185;

    // 0x1407ca9f7: mov r13, rbx
    r13 = v4520;

    // 0x1407caa1a: imul rdx, r11
    rdx = v5246;

    // 0x1407caa28: mov rcx, rdi
    rcx = v4849;

    // 0x1407caa48: imul rdx, r8
    rdx = v5286;

    // 0x1407caa4c: mov r15, r8
    r15 = v5129;

    // 0x1407caa63: mov r12, qword ptr [rbp - 0x48]
    r12 = v2899;

    // 0x1407caa67: mov rax, r12
    rax = v5331;

    // 0x1407caa6a: xor rax, rdx
    rax = v5329;

    // 0x1407caa71: mov rcx, rax
    rcx = v5342;

    // 0x1407caa78: mov rsi, rax
    rsi = v5342;

    // 0x1407caa85: mov r8, rsi
    r8 = v5371;

    // 0x1407caa92: mov rdi, r12
    rdi = v5331;

    // 0x1407caa95: xor rdi, rsi
    rdi = v5380;

    // 0x1407caa9c: mov rcx, rdi
    rcx = v5391;

    // 0x1407caaa3: mov rax, rdi
    rax = v5391;

    // 0x1407caab5: mov r9, r8
    r9 = v5424;

    // 0x1407caad0: mov rdi, r12
    rdi = v5331;

    // 0x1407caad3: xor rdi, rsi
    rdi = v5455;

    // 0x1407caada: mov rcx, rdi
    rcx = v5466;

    // 0x1407caae1: mov rdx, rdi
    rdx = v5466;

    // 0x1407caaff: mov rdi, r12
    rdi = v5331;

    // 0x1407cab02: xor rdi, rsi
    rdi = v5513;

    // 0x1407cab09: mov rcx, rdi
    rcx = v5524;

    // 0x1407cab10: mov r8, rdi
    r8 = v5524;

    // 0x1407cab4b: mov rdi, r12
    rdi = v5331;

    // 0x1407cab4e: xor rdi, rsi
    rdi = v5596;

    // 0x1407cab55: mov rcx, rdi
    rcx = v5607;

    // 0x1407cab5c: mov r8, rdi
    r8 = v5607;

    // 0x1407cab8c: imul esi, dword ptr [rbp - 0x60]
    rsi = t22;

    // 0x1407cab9c: add esi, eax
    rsi = t23;

    // 0x1407cabb9: mov r14, rcx
    r14 = v5728;

    // 0x1407cabca: mov r9, r12
    r9 = v5331;

    // 0x1407cabcd: xor r9, r8
    r9 = v5748;

    // 0x1407cabd4: mov rcx, r9
    rcx = v5759;

    // 0x1407cabdb: mov rdi, r9
    rdi = v5759;

    // 0x1407cabef: mov rbx, r12
    rbx = v5331;

    // 0x1407cabf2: xor rbx, r10
    rbx = v5788;

    // 0x1407cabf9: mov rcx, rbx
    rcx = v5799;

    // 0x1407cac00: mov rdx, rbx
    rdx = v5799;

    // 0x1407cac32: mov r8, r12
    r8 = v5331;

    // 0x1407cac35: xor r8, rdi
    r8 = v5866;

    // 0x1407cac3c: mov rcx, r8
    rcx = v5877;

    // 0x1407cac43: mov r10, r8
    r10 = v5877;

    // 0x1407cac4a: shr r10, cl
    r10 = v5892;

    // 0x1407cac64: imul rax, r14
    rax = v5709;

    // 0x1407cac82: imul r8, rdi
    r8 = v5959;

    // 0x1407cac96: mov r9, r12
    r9 = v5331;

    // 0x1407cac99: xor r9, rdi
    r9 = v5980;

    // 0x1407caca0: mov rcx, r9
    rcx = v5991;

    // 0x1407caca7: mov r10, r9
    r10 = v5991;

    // 0x1407cacda: mov r11, rdi
    r11 = v6061;

    // 0x1407caceb: mov r9, r12
    r9 = v5331;

    // 0x1407cacee: xor r9, rdi
    r9 = v6081;

    // 0x1407cacf5: mov rcx, r9
    rcx = v6092;

    // 0x1407cacfc: mov r10, r9
    r10 = v6092;

    // 0x1407cad1a: mov rcx, r10
    rcx = v6132;

    // 0x1407cad37: mov r10, qword ptr [rbp - 8]
    r10 = v4505;

    // 0x1407cad3b: mov r9, r10
    r9 = v6180;

    // 0x1407cad3e: xor r9, rdx
    r9 = v6178;

    // 0x1407cad45: mov rcx, r9
    rcx = v6191;

    // 0x1407cad4c: mov rdi, r9
    rdi = v6191;

    // 0x1407cad5a: add rax, r8
    rax = v6150;

    // 0x1407cad6e: mov r9, r10
    r9 = v6180;

    // 0x1407cad71: xor r9, r8
    r9 = v6243;

    // 0x1407cad78: mov rcx, r9
    rcx = v6254;

    // 0x1407cad7f: mov rdx, r9
    rdx = v6254;

    // 0x1407cad9d: mov r9, r10
    r9 = v6180;

    // 0x1407cada0: mov r11, r10
    r11 = v6180;

    // 0x1407cada3: xor r9, r8
    r9 = v6301;

    // 0x1407cadaa: mov rcx, r9
    rcx = v6314;

    // 0x1407cadb1: mov r10, r9
    r10 = v6314;

    // 0x1407cade2: mov r10, r15
    r10 = v5308;

    // 0x1407cadfd: imul rdx, r9
    rdx = v6392;

    // 0x1407cae14: mov r9, r11
    r9 = v6305;

    // 0x1407cae17: mov r14, r11
    r14 = v6305;

    // 0x1407cae1a: xor r9, r8
    r9 = v6433;

    // 0x1407cae21: mov rcx, r9
    rcx = v6446;

    // 0x1407cae28: mov r10, r9
    r10 = v6446;

    // 0x1407cae59: mov r11, r8
    r11 = v6509;

    // 0x1407cae6d: mov r9, r14
    r9 = v6437;

    // 0x1407cae70: xor r9, r8
    r9 = v6529;

    // 0x1407cae77: mov rcx, r9
    rcx = v6540;

    // 0x1407cae7e: mov r10, r9
    r10 = v6540;

    // 0x1407cae99: mov rcx, r10
    rcx = v6580;

    // 0x1407caeb3: lea r10, [rdx + rdi]
    r10 = v6413;

    // 0x1407caec4: mov r15, qword ptr [rbp - 0x78]
    r15 = v3859;

    // 0x1407caec8: mov r14, r15
    r14 = v6642;

    // 0x1407caecb: xor r14, rbx
    r14 = t24;

    // 0x1407caece: imul r14, rbx
    r14 = t25;

    // 0x1407caed2: mov rcx, r14
    rcx = v6653;

    // 0x1407caed5: shr rcx, 0x3c
    rcx = t26;

    // 0x1407caed9: mov r9, r14
    r9 = v6653;

    // 0x1407caedc: shr r9, 0x20
    r9 = t27;

    // 0x1407caee0: shr r9, cl
    r9 = t28;

    // 0x1407caef0: xor r9, r14
    r9 = t29;

    // 0x1407caef3: imul r9, rbx
    r9 = t30;

    // 0x1407caf01: mov rbx, r15
    rbx = v6642;

    // 0x1407caf04: xor rbx, r10
    rbx = t31;

    // 0x1407caf07: imul rbx, r10
    rbx = t32;

    // 0x1407caf0b: mov rcx, rbx
    rcx = v6714;

    // 0x1407caf0e: shr rcx, 0x3c
    rcx = t33;

    // 0x1407caf12: mov r14, rbx
    r14 = v6714;

    // 0x1407caf15: shr r14, 0x20
    r14 = t34;

    // 0x1407caf19: shr r14, cl
    r14 = t35;

    // 0x1407caf1c: xor r14, rbx
    r14 = t36;

    // 0x1407caf1f: imul r14, r10
    r14 = t37;

    // 0x1407caf23: xor r14, r9
    r14 = t38;

    // 0x1407caf30: xor r10, r14
    r10 = t39;

    // 0x1407caf3d: mov r14, r15
    r14 = v6642;

    // 0x1407caf40: mov r11, r15
    r11 = v6642;

    // 0x1407caf43: xor r14, rbx
    r14 = t40;

    // 0x1407caf46: imul r14, rbx
    r14 = t41;

    // 0x1407caf4a: mov rcx, r14
    rcx = v6783;

    // 0x1407caf4d: shr rcx, 0x3c
    rcx = t42;

    // 0x1407caf51: mov r15, r14
    r15 = v6783;

    // 0x1407caf54: shr r15, 0x20
    r15 = t43;

    // 0x1407caf58: shr r15, cl
    r15 = t44;

    // 0x1407caf5b: xor r15, r14
    r15 = t45;

    // 0x1407caf5e: imul r15, rbx
    r15 = t46;

    // 0x1407caf62: xor r15, r9
    r15 = t47;

    // 0x1407caf6f: xor rcx, r15
    rcx = t48;

    // 0x1407caf75: mov r14, qword ptr [rbp - 0x18]
    r14 = v3272;

    // 0x1407caf87: or rcx, r10
    rcx = t49;

    // 0x1407caf8a: sete bl
    rbx = t50;

    // 0x1407caf9a: mov r14, r11
    r14 = v6774;

    // 0x1407caf9d: xor r14, r10
    r14 = t51;

    // 0x1407cafa0: imul r14, r10
    r14 = t52;

    // 0x1407cafa4: mov rcx, r14
    rcx = v6894;

    // 0x1407cafa7: shr rcx, 0x3c
    rcx = t53;

    // 0x1407cafab: mov r15, r14
    r15 = v6894;

    // 0x1407cafae: shr r15, 0x20
    r15 = t54;

    // 0x1407cafb2: shr r15, cl
    r15 = t55;

    // 0x1407cafb5: xor r15, r14
    r15 = t56;

    // 0x1407cafb8: imul r15, r10
    r15 = t57;

    // 0x1407cafbc: xor r15, r9
    r15 = t58;

    // 0x1407cafcf: sete r10b
    r10 = t59;

    // 0x1407cafd3: mov r15, r10
    r15 = v6958;

    // 0x1407cafe0: mov r14, r11
    r14 = v6774;

    // 0x1407cafe3: xor r14, r10
    r14 = t60;

    // 0x1407cafe6: imul r14, r10
    r14 = t61;

    // 0x1407cafea: mov rcx, r14
    rcx = v6973;

    // 0x1407cafed: shr rcx, 0x3c
    rcx = t62;

    // 0x1407caff1: mov r12, r14
    r12 = v6973;

    // 0x1407caff4: shr r12, 0x20
    r12 = t63;

    // 0x1407caff8: shr r12, cl
    r12 = t64;

    // 0x1407cb005: xor r12, r14
    r12 = t65;

    // 0x1407cb008: imul r12, r10
    r12 = t66;

    // 0x1407cb00c: xor r12, r9
    r12 = t67;

    // 0x1407cb016: mov rcx, r12
    rcx = v7033;

    // 0x1407cb019: sub rcx, rax
    rcx = t68;

    // 0x1407cb01c: sub rcx, rdx
    rcx = t69;

    // 0x1407cb01f: sub rcx, r8
    rcx = v7061;

    // 0x1407cb022: sub rcx, rdi
    rcx = v7069;

    // 0x1407cb02f: add r9, rcx
    r9 = t70;

    // 0x1407cb03c: add rax, rdi
    rax = v7103;

    // 0x1407cb03f: add rax, r8
    rax = v7111;

    // 0x1407cb053: add rcx, r9
    rcx = v7129;

    // 0x1407cb067: mov r9, qword ptr [rbp - 0x40]
    r9 = v4849;

    // 0x1407cb06b: mov rcx, r9
    rcx = v7177;

    // 0x1407cb079: or r8, rcx
    r8 = v7188;

    // 0x1407cb07c: mov r12, qword ptr [rbp - 0x98]
    r12 = v3742;

    // 0x1407cb083: mov rax, r12
    rax = v7197;

    // 0x1407cb086: sub rax, r8
    rax = t71;

    // 0x1407cb089: mov rdx, rax
    rdx = v7201;

    // 0x1407cb08c: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7209;

    // 0x1407cb091: add r8, rdx
    r8 = t72;

    // 0x1407cb0a0: imul ecx, dword ptr [rbp - 0x60]
    rcx = t73;

    // 0x1407cb0a4: mov r13, qword ptr [rbp - 0x48]
    r13 = v2899;

    // 0x1407cb0a8: add ecx, r13d
    rcx = t73;

    // 0x1407cb0ab: lea ebx, [rcx + 0x10]
    rbx = t74;

    // 0x1407cb0ae: shr cl, 5
    rcx = t75;

    // 0x1407cb0b1: mov edi, ebx
    rdi = t74;

    // 0x1407cb0b3: and dil, 0x10
    rdi = t76;

    // 0x1407cb0bb: adc cl, 0
    rcx = t77;

    // 0x1407cb0c8: mov r10, qword ptr [rbp - 0x88]
    r10 = v4925;

    // 0x1407cb0d3: shl cl, 5
    rcx = t78;

    // 0x1407cb0d6: and bl, 0x1f
    rbx = t79;

    // 0x1407cb0d9: or bl, cl
    rbx = t80;

    // 0x1407cb0e5: mov r11, r13
    r11 = v7245;

    // 0x1407cb0e8: xor r11, r10
    r11 = v7326;

    // 0x1407cb0ef: mov rcx, r11
    rcx = v7337;

    // 0x1407cb0f6: mov r9, r11
    r9 = v7337;

    // 0x1407cb10a: mov r15, r13
    r15 = v7245;

    // 0x1407cb10d: xor r15, r14
    r15 = v7366;

    // 0x1407cb114: mov rcx, r15
    rcx = v7377;

    // 0x1407cb11b: mov rdi, r15
    rdi = v7377;

    // 0x1407cb14d: mov r11, r13
    r11 = v7245;

    // 0x1407cb150: xor r11, r9
    r11 = v7444;

    // 0x1407cb157: mov rcx, r11
    rcx = v7455;

    // 0x1407cb15e: mov r14, r11
    r14 = v7455;

    // 0x1407cb182: or rcx, r10
    rcx = v7437;

    // 0x1407cb185: movzx esi, sil
    rsi = t81;

    // 0x1407cb19e: mov r11, r13
    r11 = v7245;

    // 0x1407cb1a1: xor r11, r10
    r11 = v7542;

    // 0x1407cb1a8: mov rcx, r11
    rcx = v7553;

    // 0x1407cb1af: mov r14, r11
    r14 = v7553;

    // 0x1407cb1c3: mov r15, qword ptr [rbp - 0x90]
    r15 = v5005;

    // 0x1407cb1ef: movzx ebx, bl
    rbx = t82;

    // 0x1407cb1f2: mov r13, qword ptr [rbp - 0x68]
    r13 = v3270;

    // 0x1407cb1ff: sub ecx, ebx
    rcx = t83;

    // 0x1407cb201: add ecx, 0x836d2690
    rcx = t84;

    // 0x1407cb207: imul ecx, edi
    rcx = t84;

    // 0x1407cb20a: add ecx, ebx
    rcx = t85;

    // 0x1407cb20c: sub rcx, r8
    rcx = t86;

    // 0x1407cb20f: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5939;

    // 0x1407cb216: imul rcx, r14
    rcx = v7681;

    // 0x1407cb21a: add rdx, rcx
    rdx = t87;

    // 0x1407cb21d: sub rax, rdx
    rax = t88;

    // 0x1407cb22a: imul rsi, r12
    rsi = t89;

    // 0x1407cb22e: mov r10, qword ptr [rbp - 8]
    r10 = v4505;

    // 0x1407cb232: mov rdx, r10
    rdx = v7717;

    // 0x1407cb235: sub rdx, r8
    rdx = t90;

    // 0x1407cb246: sub rdi, r8
    rdi = t90;

    // 0x1407cb249: sub rsi, r8
    rsi = t91;

    // 0x1407cb24c: add r8, rcx
    r8 = t92;

    // 0x1407cb24f: sub rdx, rcx
    rdx = t93;

    // 0x1407cb252: sub rdi, rcx
    rdi = t94;

    // 0x1407cb255: sub rsi, rcx
    rsi = t95;

    // 0x1407cb258: mov r10, qword ptr [rbp - 0x30]
    r10 = v6061;

    // 0x1407cb260: add r8, rax
    r8 = v7751;

    // 0x1407cb263: sub rdx, rax
    rdx = v7759;

    // 0x1407cb266: sub rdi, rax
    rdi = v7767;

    // 0x1407cb269: mov rcx, rsi
    rcx = v7775;

    // 0x1407cb26c: sub rcx, rax
    rcx = v7813;

    // 0x1407cb26f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6400;

    // 0x1407cb273: imul rdx, rbx
    rdx = v7797;

    // 0x1407cb277: add r8, rdx
    r8 = t96;

    // 0x1407cb27a: sub rdi, rdx
    rdi = t97;

    // 0x1407cb27d: sub rcx, rdx
    rcx = t98;

    // 0x1407cb280: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6509;

    // 0x1407cb28b: add r8, rdi
    r8 = v7829;

    // 0x1407cb28e: sub rcx, rdi
    rcx = v7845;

    // 0x1407cb291: mov rax, qword ptr [rbp - 0x20]
    rax = v6850;

    // 0x1407cb295: or rax, qword ptr [rbp - 0x80]
    rax = v7004;

    // 0x1407cb29d: mov r15, rax
    r15 = v7877;

    // 0x1407cb2a0: add rcx, r8
    rcx = v7859;

    // 0x1407cb2b4: mov rcx, r13
    rcx = v7639;

    // 0x1407cb2ba: add rax, qword ptr [rbp - 0x58]
    rax = t99;

    // 0x1407cb2c8: sub rsi, rax
    rsi = t100;

    // 0x1407cb2da: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3755;

    // 0x1407cb2e1: lea rcx, [rsi + rdi]
    rcx = t101;

    // 0x1407cb2e5: and rdi, 0xffffffffffffff00
    rdi = t102;

    // 0x1407cb2ec: add rdi, rsi
    rdi = t103;

    // 0x1407cb2f2: add rdi, rdx
    rdi = t104;

    // 0x1407cb2f5: mov r12, qword ptr [rbp - 0x38]
    r12 = v5728;

    // 0x1407cb2f9: mov rdx, r12
    rdx = v7995;

    // 0x1407cb2fc: imul rdx, rcx
    rdx = v7968;

    // 0x1407cb300: sub rdi, rdx
    rdi = t105;

    // 0x1407cb303: imul rdi, r14
    rdi = v8003;

    // 0x1407cb307: mov r8, rdi
    r8 = v8011;

    // 0x1407cb317: sub rdi, rax
    rdi = t106;

    // 0x1407cb31a: sub rdi, rdx
    rdi = t107;

    // 0x1407cb31d: lea rsi, [rdx + r8]
    rsi = t108;

    // 0x1407cb321: sub rdi, r8
    rdi = t109;

    // 0x1407cb324: sub rcx, rsi
    rcx = t110;

    // 0x1407cb327: mov rdx, rcx
    rdx = v8052;

    // 0x1407cb32e: mov r8, r10
    r8 = v7783;

    // 0x1407cb331: sub rdi, rdx
    rdi = v8044;

    // 0x1407cb33e: add r9, rdi
    r9 = t111;

    // 0x1407cb34b: add rdi, rax
    rdi = t112;

    // 0x1407cb355: sub rcx, rdx
    rcx = v8052;

    // 0x1407cb358: add rsi, rdi
    rsi = t113;

    // 0x1407cb35b: add rsi, rdx
    rsi = v8115;

    // 0x1407cb35e: mov rax, r11
    rax = v7853;

    // 0x1407cb361: mov r13, r11
    r13 = v7853;

    // 0x1407cb364: or rax, rbx
    rax = v7823;

    // 0x1407cb367: imul r9, rax
    r9 = v8078;

    // 0x1407cb36b: sub rcx, r9
    rcx = t114;

    // 0x1407cb36e: add rsi, r9
    rsi = t115;

    // 0x1407cb375: add rsi, rcx
    rsi = v8154;

    // 0x1407cb37f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4291;

    // 0x1407cb386: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3768;

    // 0x1407cb394: add rcx, rdx
    rcx = v8187;

    // 0x1407cb39e: mov rcx, qword ptr [rbp - 8]
    rcx = v4505;

    // 0x1407cb3a2: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3781;

    // 0x1407cb3a9: sub rcx, rdx
    rcx = t116;

    // 0x1407cb3b0: add rcx, rdx
    rcx = v8222;

    // 0x1407cb3c8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2899;

    // 0x1407cb3db: or rdx, rcx
    rdx = v8257;

    // 0x1407cb3de: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3794;

    // 0x1407cb3e5: sub rdi, rdx
    rdi = t117;

    // 0x1407cb3e8: mov r11, r14
    r11 = v7689;

    // 0x1407cb3eb: or rbx, r14
    rbx = v7823;

    // 0x1407cb3ee: or rbx, r10
    rbx = v8315;

    // 0x1407cb3f8: mov rcx, rbx
    rcx = v8329;

    // 0x1407cb3fb: or rcx, r13
    rcx = v8347;

    // 0x1407cb3fe: mov rbx, r13
    rbx = v8133;

    // 0x1407cb401: imul rcx, rdi
    rcx = v8305;

    // 0x1407cb405: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4278;

    // 0x1407cb40f: add rdx, rcx
    rdx = t118;

    // 0x1407cb412: sub rdi, rcx
    rdi = t119;

    // 0x1407cb419: add rdi, rdx
    rdi = v8372;

    // 0x1407cb42d: mov r14, qword ptr [rbp - 0x178]
    r14 = v3479;

    // 0x1407cb434: add r14, rdi
    r14 = t120;

    // 0x1407cb437: mov rcx, r12
    rcx = v7995;

    // 0x1407cb43a: imul rcx, r14
    rcx = v8415;

    // 0x1407cb448: mov r13, qword ptr [rbp - 0x68]
    r13 = v3270;

    // 0x1407cb44f: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3458;

    // 0x1407cb459: sub rdx, rcx
    rdx = t121;

    // 0x1407cb45c: add rdx, rdi
    rdx = t122;

    // 0x1407cb45f: add rdx, qword ptr [rbp - 0x40]
    rdx = v8458;

    // 0x1407cb463: imul rdx, r11
    rdx = v8466;

    // 0x1407cb467: sub r14, rcx
    r14 = t123;

    // 0x1407cb46a: sub r14, rdx
    r14 = t124;

    // 0x1407cb46d: mov rdi, r14
    rdi = v8486;

    // 0x1407cb474: sub r9, rcx
    r9 = t125;

    // 0x1407cb477: sub r9, rdi
    r9 = v8500;

    // 0x1407cb47a: sub r9, rdx
    r9 = t126;

    // 0x1407cb487: add r10, r9
    r10 = t127;

    // 0x1407cb48a: imul r10, rax
    r10 = v8526;

    // 0x1407cb48e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3440;

    // 0x1407cb495: mov r9, qword ptr [rbp - 0x50]
    r9 = v3197;

    // 0x1407cb49c: add rax, rcx
    rax = t128;

    // 0x1407cb49f: add rax, rdx
    rax = t129;

    // 0x1407cb4a2: sub r14, rdi
    r14 = v8486;

    // 0x1407cb4a5: add rax, rdi
    rax = v8558;

    // 0x1407cb4a8: sub r14, r10
    r14 = t130;

    // 0x1407cb4ab: add rax, r10
    rax = t131;

    // 0x1407cb4b8: add rcx, rax
    rcx = t132;

    // 0x1407cb4bf: add rcx, r14
    rcx = v8600;

    // 0x1407cb4d3: mov rax, qword ptr [rbp - 0x48]
    rax = v2899;

    // 0x1407cb4db: mov r10, qword ptr [rbp - 0x88]
    r10 = v7527;

    // 0x1407cb4e2: sub rax, r10
    rax = t133;

    // 0x1407cb4e5: mov rcx, rax
    rcx = v8641;

    // 0x1407cb4e8: imul rcx, r12
    rcx = v8649;

    // 0x1407cb4ec: add r10, rcx
    r10 = t134;

    // 0x1407cb4fc: sub rdx, r10
    rdx = t135;

    // 0x1407cb509: add rdi, rdx
    rdi = t136;

    // 0x1407cb50c: imul rdi, r11
    rdi = v8682;

    // 0x1407cb510: add r10, rdi
    r10 = t137;

    // 0x1407cb513: add rdi, rcx
    rdi = t138;

    // 0x1407cb516: sub rax, rdi
    rax = t139;

    // 0x1407cb52a: mov r14, r13
    r14 = v8431;

    // 0x1407cb52d: lea rdx, [r10 + rax]
    rdx = v8694;

    // 0x1407cb531: sub rcx, rdx
    rcx = t140;

    // 0x1407cb53e: add rdi, rcx
    rdi = t141;

    // 0x1407cb541: mov rcx, rsi
    rcx = v8635;

    // 0x1407cb544: sub rcx, r10
    rcx = t142;

    // 0x1407cb547: sub rcx, rax
    rcx = v8755;

    // 0x1407cb54a: mov r8, qword ptr [rbp - 0x28]
    r8 = v6400;

    // 0x1407cb54e: imul rdi, r8
    rdi = v8745;

    // 0x1407cb552: add rdx, rdi
    rdx = t143;

    // 0x1407cb555: sub rcx, rdi
    rcx = t144;

    // 0x1407cb562: sub rax, rdx
    rax = t145;

    // 0x1407cb565: mov rsi, rbx
    rsi = v8356;

    // 0x1407cb56c: add rdx, rax
    rdx = v8777;

    // 0x1407cb56f: sub rcx, rax
    rcx = v8785;

    // 0x1407cb576: add rcx, rdx
    rcx = v8809;

    // 0x1407cb57d: mov r13, qword ptr [rbp - 0x100]
    r13 = v4407;

    // 0x1407cb584: mov rcx, r13
    rcx = v8848;

    // 0x1407cb587: mov rax, qword ptr [rbp - 0x58]
    rax = v2794;

    // 0x1407cb58b: sub rcx, rax
    rcx = t146;

    // 0x1407cb592: add rcx, rax
    rcx = v8852;

    // 0x1407cb5a3: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3820;

    // 0x1407cb5aa: imul rax, rdi
    rax = t147;

    // 0x1407cb5ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7930;

    // 0x1407cb5b5: add rax, rcx
    rax = t148;

    // 0x1407cb5b8: add rcx, rdi
    rcx = t149;

    // 0x1407cb5bb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8329;

    // 0x1407cb5bf: imul rbx, rcx
    rbx = v8903;

    // 0x1407cb5c3: sub rax, rbx
    rax = t150;

    // 0x1407cb5c6: sub rcx, rbx
    rcx = t151;

    // 0x1407cb5c9: add rbx, qword ptr [rbp - 0x128]
    rbx = t152;

    // 0x1407cb5d4: sub rcx, rax
    rcx = v8925;

    // 0x1407cb5d7: add rbx, rax
    rbx = v8933;

    // 0x1407cb5de: add rbx, rcx
    rbx = v8953;

    // 0x1407cb5e5: mov rax, rsi
    rax = v8803;

    // 0x1407cb5e8: mov r10, rsi
    r10 = v8803;

    // 0x1407cb5eb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3833;

    // 0x1407cb601: add rcx, rdx
    rcx = v8988;

    // 0x1407cb604: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4252;

    // 0x1407cb60b: sub rsi, rdx
    rsi = t153;

    // 0x1407cb61c: add rdx, rsi
    rdx = v9010;

    // 0x1407cb623: add rdx, rcx
    rdx = v9000;

    // 0x1407cb634: mov rdx, r9
    rdx = v8540;

    // 0x1407cb643: add rax, r9
    rax = v8540;

    // 0x1407cb668: mov r14, qword ptr [rbp - 0x188]
    r14 = v3846;

    // 0x1407cb66f: sub rdx, r14
    rdx = t154;

    // 0x1407cb672: add rdx, rax
    rdx = t155;

    // 0x1407cb67f: add rax, rdx
    rax = t156;

    // 0x1407cb682: imul rax, r8
    rax = v9132;

    // 0x1407cb686: add rax, r14
    rax = t157;

    // 0x1407cb689: sub rcx, rax
    rcx = t158;

    // 0x1407cb696: add rdx, rcx
    rdx = t159;

    // 0x1407cb69d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4239;

    // 0x1407cb6a4: sub rcx, rax
    rcx = t160;

    // 0x1407cb6a7: add rax, rdx
    rax = v9144;

    // 0x1407cb6aa: sub rcx, rdx
    rcx = v9176;

    // 0x1407cb6b1: add rcx, rax
    rcx = v9184;

    // 0x1407cb6bb: mov rax, r10
    rax = v8986;

    // 0x1407cb6be: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3859;

    // 0x1407cb6d4: add rcx, rdx
    rcx = v9225;

    // 0x1407cb6d7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4265;

    // 0x1407cb6de: sub rsi, rdx
    rsi = t161;

    // 0x1407cb6ef: add rdx, rsi
    rdx = v9247;

    // 0x1407cb6f6: add rdx, rcx
    rdx = v9237;

    // 0x1407cb6fd: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3872;

    // 0x1407cb704: mov r8, rcx
    r8 = v9292;

    // 0x1407cb70a: mov r8b, al
    r8 = t162;

    // 0x1407cb70d: sub rcx, r8
    rcx = t163;

    // 0x1407cb710: mov rax, rcx
    rax = v9300;

    // 0x1407cb713: mov rdx, rcx
    rdx = v9300;

    // 0x1407cb716: imul rax, r12
    rax = v9308;

    // 0x1407cb71a: add r8, rax
    r8 = t164;

    // 0x1407cb71d: mov rcx, rdi
    rcx = v8887;

    // 0x1407cb720: sub rcx, r8
    rcx = t165;

    // 0x1407cb723: imul rcx, r11
    rcx = v9326;

    // 0x1407cb727: add r8, rcx
    r8 = t166;

    // 0x1407cb72a: add rcx, rax
    rcx = t167;

    // 0x1407cb72d: sub rdx, rcx
    rdx = t168;

    // 0x1407cb730: mov rcx, rdx
    rcx = v9354;

    // 0x1407cb744: and eax, r14d
    rax = t169;

    // 0x1407cb747: add eax, eax
    rax = t170;

    // 0x1407cb749: lea esi, [r14 + r13]
    rsi = t171;

    // 0x1407cb74d: add esi, 0x26af1c3
    rsi = t172;

    // 0x1407cb753: mov edx, esi
    rdx = t172;

    // 0x1407cb755: sub esi, eax
    rsi = t173;

    // 0x1407cb757: mov rax, rsi
    rax = v9411;

    // 0x1407cb763: add r8, rcx
    r8 = v9338;

    // 0x1407cb775: mov esi, r14d
    rsi = t174;

    // 0x1407cb778: and esi, r11d
    rsi = t175;

    // 0x1407cb77b: and edx, r11d
    rdx = t176;

    // 0x1407cb77e: and eax, r11d
    rax = t177;

    // 0x1407cb781: mov rbx, rax
    rbx = v9482;

    // 0x1407cb784: mov rax, r13
    rax = v8848;

    // 0x1407cb793: mov r10, r14
    r10 = v9112;

    // 0x1407cb796: shr r10, 0x1a
    r10 = t178;

    // 0x1407cb79a: mov edi, r10d
    rdi = t179;

    // 0x1407cb79d: and edi, r11d
    rdi = t180;

    // 0x1407cb7ab: seta r9b
    r9 = t181;

    // 0x1407cb7b5: mov rcx, r14
    rcx = v9112;

    // 0x1407cb7b8: shr rcx, 0x19
    rcx = t182;

    // 0x1407cb7cb: and r12d, ecx
    r12 = t183;

    // 0x1407cb7ce: add r10d, eax
    r10 = t184;

    // 0x1407cb7d1: add r10d, r9d
    r10 = t185;

    // 0x1407cb7e4: seta r13b
    r13 = t186;

    // 0x1407cb7e8: add r10d, ecx
    r10 = t187;

    // 0x1407cb7eb: mov edi, r10d
    rdi = t187;

    // 0x1407cb7ee: sub r10d, r13d
    r10 = t188;

    // 0x1407cb7f1: sub r10d, r12d
    r10 = t189;

    // 0x1407cb7f4: mov r15d, r10d
    r15 = t189;

    // 0x1407cb7f7: shl r10, 0x1a
    r10 = t190;

    // 0x1407cb7fb: or rbx, r10
    rbx = t191;

    // 0x1407cb805: and edi, r11d
    rdi = t192;

    // 0x1407cb808: and r15d, r11d
    r15 = t193;

    // 0x1407cb80b: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4407;

    // 0x1407cb816: mov r10, r14
    r10 = v9112;

    // 0x1407cb819: shr r10, 0x34
    r10 = t194;

    // 0x1407cb825: seta cl
    rcx = t195;

    // 0x1407cb828: add eax, r9d
    rax = t196;

    // 0x1407cb82b: and eax, r11d
    rax = t197;

    // 0x1407cb835: sete dl
    rdx = t198;

    // 0x1407cb838: and edx, r9d
    rdx = t199;

    // 0x1407cb83b: or edx, ecx
    rdx = t200;

    // 0x1407cb83d: shr r14, 0x33
    r14 = t201;

    // 0x1407cb857: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5197;

    // 0x1407cb85e: mov r11, qword ptr [rbp - 0x170]
    r11 = v5310;

    // 0x1407cb871: and eax, r14d
    rax = t202;

    // 0x1407cb879: mov r11, qword ptr [rbp - 0x108]
    r11 = v2673;

    // 0x1407cb880: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7141;

    // 0x1407cb887: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7890;

    // 0x1407cb892: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8166;

    // 0x1407cb89d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8201;

    // 0x1407cb8a8: mov rsi, qword ptr [rbp - 8]
    rsi = v8236;

    // 0x1407cb8b0: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8392;

    // 0x1407cb8be: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9078;

    // 0x1407cb8cc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8612;

    // 0x1407cb8da: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8829;

    // 0x1407cb8e5: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8866;

    // 0x1407cb8f0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8965;

    // 0x1407cb8fb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9036;

    // 0x1407cb906: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9204;

    // 0x1407cb914: seta cl
    rcx = t203;

    // 0x1407cb917: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9273;

    // 0x1407cb922: add r12d, r13d
    r12 = t204;

    // 0x1407cb925: neg r12d
    r12 = t205;

    // 0x1407cb931: sete sil
    rsi = t206;

    // 0x1407cb935: and esi, r13d
    rsi = t207;

    // 0x1407cb938: or esi, ecx
    rsi = t208;

    // 0x1407cb93a: add esi, eax
    rsi = t209;

    // 0x1407cb93c: lea eax, [rbx + r10]
    rax = t210;

    // 0x1407cb940: add eax, 0x381
    rax = t211;

    // 0x1407cb945: add eax, edx
    rax = t212;

    // 0x1407cb947: sub eax, esi
    rax = t213;

    // 0x1407cb953: and rcx, qword ptr [rbp - 0xc0]
    rcx = t214;

    // 0x1407cb95a: shl rax, 0x34
    rax = t215;

    // 0x1407cb95e: or rcx, rax
    rcx = t216;

    // 0x1407cb96b: and rax, rcx
    rax = t217;

    // 0x1407cb96e: shr rcx, 0x2a
    rcx = t218;

    // 0x1407cb97c: imul rdx, rcx
    rdx = t219;

    // 0x1407cb98a: imul rcx, rax
    rcx = t220;

    // 0x1407cb98e: add rcx, rdx
    rcx = t221;

    // 0x1407cb991: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9354;

    // 0x1407cb998: sub rdx, qword ptr [rbp - 0x50]
    rdx = v10229;

    // 0x1407cb9a6: imul rax, rcx
    rax = t222;

    // 0x1407cb9aa: sub rcx, r8
    rcx = t223;

    // 0x1407cb9ad: mov r9, qword ptr [rbp - 0x28]
    r9 = v6400;

    // 0x1407cb9b1: imul rcx, r9
    rcx = v10245;

    // 0x1407cb9b5: sub rax, r8
    rax = t224;

    // 0x1407cb9b8: add r8, rcx
    r8 = t225;

    // 0x1407cb9bb: sub rax, rcx
    rax = t226;

    // 0x1407cb9be: sub rdx, rcx
    rdx = t227;

    // 0x1407cb9c1: mov rcx, rdx
    rcx = v10283;

    // 0x1407cb9c4: mov r15, qword ptr [rbp - 0xf0]
    r15 = v6509;

    // 0x1407cb9cf: add r8, rax
    r8 = v10267;

    // 0x1407cb9d2: sub rcx, rax
    rcx = v10291;

    // 0x1407cb9d5: mov r14, qword ptr [rbp - 0x20]
    r14 = v7888;

    // 0x1407cb9dd: add rcx, r8
    rcx = v10299;

    // 0x1407cb9e7: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5424;

    // 0x1407cb9ee: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6132;

    // 0x1407cba05: mov r8, qword ptr [rbp - 0x30]
    r8 = v6061;

    // 0x1407cba0d: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3729;

    // 0x1407cba17: add rdx, rax
    rdx = v10370;

    // 0x1407cba2b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4849;

    // 0x1407cba32: mov rdi, rdx
    rdi = v10378;

    // 0x1407cba35: sub rcx, rax
    rcx = v10402;

    // 0x1407cba38: mov rdx, rcx
    rdx = v10412;

    // 0x1407cba48: add rax, rdi
    rax = v10410;

    // 0x1407cba5c: add rdx, rcx
    rdx = v10442;

    // 0x1407cba74: mov rdx, rsi
    rdx = v10368;

    // 0x1407cba7a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6580;

    // 0x1407cbaa5: add rax, rcx
    rax = v10522;

    // 0x1407cbab9: add rax, qword ptr [rbp - 0x138]
    rax = t228;

    // 0x1407cbac5: mov r10, qword ptr [rbp - 0x118]
    r10 = v3807;

    // 0x1407cbadc: add rcx, rax
    rcx = v10579;

    // 0x1407cbaf0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5728;

    // 0x1407cbaf4: imul rax, rcx
    rax = v10606;

    // 0x1407cbb02: imul rdx, rcx
    rdx = v10614;

    // 0x1407cbb13: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v10622;

    // 0x1407cbb2f: sub rdx, rsi
    rdx = v10634;

    // 0x1407cbb3f: imul rdi, r9
    rdi = v10666;

    // 0x1407cbb57: sub rdx, r8
    rdx = v10678;

    // 0x1407cbb71: add rax, rsi
    rax = v10730;

    // 0x1407cbb77: add rax, r8
    rax = v10746;

    // 0x1407cbb7a: add rax, r9
    rax = v10754;

    // 0x1407cbb8e: mov r12, r11
    r12 = v9895;

    // 0x1407cbb98: pop rbp
    rbp = v2057;

    // 0x140436e2c: mov rsp, r12
    rsp = v10788;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9910;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9923;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9936;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9949;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9962;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9988;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10001;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10014;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10027;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10040;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10053;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10068;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10321;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140436e3c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint8_t*)0x7fff001fee77 = t236;
    *(uint8_t*)0x7fff001fee76 = t237;
    *(uint8_t*)0x7fff001fee75 = t238;
    *(uint8_t*)0x7fff001fee74 = t239;
    *(uint8_t*)0x7fff001fee73 = t240;
    *(uint8_t*)0x7fff001fee72 = t241;
    *(uint8_t*)0x7fff001fee71 = t242;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t243;
    *(uint8_t*)0x7fff001fee96 = t244;
    *(uint8_t*)0x7fff001fee95 = t245;
    *(uint8_t*)0x7fff001fee94 = t246;
    *(uint8_t*)0x7fff001fee93 = t247;
    *(uint8_t*)0x7fff001fee92 = t248;
    *(uint8_t*)0x7fff001fee91 = t249;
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
    *(uint8_t*)0x7fff001feecf = t250;
    *(uint8_t*)0x7fff001feece = t251;
    *(uint8_t*)0x7fff001feecd = t252;
    *(uint8_t*)0x7fff001feecc = t253;
    *(uint8_t*)0x7fff001feecb = t254;
    *(uint8_t*)0x7fff001feeca = t255;
    *(uint8_t*)0x7fff001feec9 = t256;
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
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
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
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t271;
    *(uint8_t*)0x7fff001fef3e = t272;
    *(uint8_t*)0x7fff001fef3d = t273;
    *(uint8_t*)0x7fff001fef3c = t274;
    *(uint8_t*)0x7fff001fef3b = t275;
    *(uint8_t*)0x7fff001fef3a = t276;
    *(uint8_t*)0x7fff001fef39 = t277;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t278;
    *(uint8_t*)0x7fff001fef46 = t279;
    *(uint8_t*)0x7fff001fef45 = t280;
    *(uint8_t*)0x7fff001fef44 = t281;
    *(uint8_t*)0x7fff001fef43 = t282;
    *(uint8_t*)0x7fff001fef42 = t283;
    *(uint8_t*)0x7fff001fef41 = t284;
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
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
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
    *(uint8_t*)0x7fff001fef97 = t292;
    *(uint8_t*)0x7fff001fef96 = t293;
    *(uint8_t*)0x7fff001fef95 = t294;
    *(uint8_t*)0x7fff001fef94 = t295;
    *(uint8_t*)0x7fff001fef93 = t296;
    *(uint8_t*)0x7fff001fef92 = t297;
    *(uint8_t*)0x7fff001fef91 = t298;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t299;
    *(uint8_t*)0x7fff001fef9e = t300;
    *(uint8_t*)0x7fff001fef9d = t301;
    *(uint8_t*)0x7fff001fef9c = t302;
    *(uint8_t*)0x7fff001fef9b = t303;
    *(uint8_t*)0x7fff001fef9a = t304;
    *(uint8_t*)0x7fff001fef99 = t305;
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
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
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

    // 0x14045523e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14121ae1f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14121ae30: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407ca237: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407ca274: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t313;
    *(uint8_t*)0x7fff001fedde = t314;
    *(uint8_t*)0x7fff001feddd = t315;
    *(uint8_t*)0x7fff001feddc = t316;
    *(uint8_t*)0x7fff001feddb = t317;
    *(uint8_t*)0x7fff001fedda = t318;
    *(uint8_t*)0x7fff001fedd9 = t319;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x1407ca307: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2899;

    // 0x1407ca32d: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v2955;

    // 0x1407ca37f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ca38c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3143;

    // 0x1407ca3a3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5eddae742ed19e12;

    // 0x1407ca3a9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3184;

    // 0x1407ca3df: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf081c0de8d759c8a;

    // 0x1407ca3fa: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3197;

    // 0x1407ca422: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x1d0;

    // 0x1407ca442: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0xcb;
    *(uint8_t*)0x7fff001fedce = 0x7;
    *(uint8_t*)0x7fff001fedcd = 0x33;
    *(uint8_t*)0x7fff001fedcc = 0x80;
    *(uint8_t*)0x7fff001fedcb = 0x66;
    *(uint8_t*)0x7fff001fedca = 0xc6;
    *(uint8_t*)0x7fff001fedc9 = 0x50;
    *(uint64_t*)0x7fff001fedc8 = v3270;

    // 0x1407ca456: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3394;

    // 0x1407ca464: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3419;

    // 0x1407ca475: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3440;

    // 0x1407ca47f: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x57;
    *(uint8_t*)0x7fff001fecb6 = 0x24;
    *(uint8_t*)0x7fff001fecb5 = 0xf4;
    *(uint8_t*)0x7fff001fecb4 = 0xb2;
    *(uint8_t*)0x7fff001fecb3 = 0xd1;
    *(uint8_t*)0x7fff001fecb2 = 0x9f;
    *(uint8_t*)0x7fff001fecb1 = 0x74;
    *(uint64_t*)0x7fff001fecb0 = v3458;

    // 0x1407ca491: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t320;
    *(uint8_t*)0x7fff001fecbe = t321;
    *(uint8_t*)0x7fff001fecbd = t322;
    *(uint8_t*)0x7fff001fecbc = t323;
    *(uint8_t*)0x7fff001fecbb = t324;
    *(uint8_t*)0x7fff001fecba = t325;
    *(uint8_t*)0x7fff001fecb9 = t326;
    *(uint64_t*)0x7fff001fecb8 = v3479;

    // 0x1407ca498: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1407ca4ac: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x1d8;

    // 0x1407ca4cd: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x1e0;

    // 0x1407ca4d3: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3337;

    // 0x1407ca4fd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfbdc9000;

    // 0x1407ca521: cmp r10, rbx
    *(bytes<0>*)<sym> = 0x1f0;

    // 0x1407ca534: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x4e;
    *(uint8_t*)0x7fff001fed26 = 0x68;
    *(uint8_t*)0x7fff001fed25 = 0x95;
    *(uint8_t*)0x7fff001fed24 = 0xe1;
    *(uint8_t*)0x7fff001fed23 = 0x73;
    *(uint8_t*)0x7fff001fed22 = 0x69;
    *(uint8_t*)0x7fff001fed21 = 0x77;
    *(uint64_t*)0x7fff001fed20 = v3729;

    // 0x1407ca53f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t327;
    *(uint8_t*)0x7fff001fed9e = t328;
    *(uint8_t*)0x7fff001fed9d = t329;
    *(uint8_t*)0x7fff001fed9c = t330;
    *(uint8_t*)0x7fff001fed9b = t331;
    *(uint8_t*)0x7fff001fed9a = t332;
    *(uint8_t*)0x7fff001fed99 = t333;
    *(uint64_t*)0x7fff001fed98 = v3742;

    // 0x1407ca54a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t334;
    *(uint8_t*)0x7fff001fed96 = t335;
    *(uint8_t*)0x7fff001fed95 = t336;
    *(uint8_t*)0x7fff001fed94 = t337;
    *(uint8_t*)0x7fff001fed93 = t338;
    *(uint8_t*)0x7fff001fed92 = t339;
    *(uint8_t*)0x7fff001fed91 = t340;
    *(uint64_t*)0x7fff001fed90 = v3755;

    // 0x1407ca555: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3768;

    // 0x1407ca560: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t341;
    *(uint8_t*)0x7fff001fecde = t342;
    *(uint8_t*)0x7fff001fecdd = t343;
    *(uint8_t*)0x7fff001fecdc = t344;
    *(uint8_t*)0x7fff001fecdb = t345;
    *(uint8_t*)0x7fff001fecda = t346;
    *(uint8_t*)0x7fff001fecd9 = t347;
    *(uint64_t*)0x7fff001fecd8 = v3781;

    // 0x1407ca56e: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t348;
    *(uint8_t*)0x7fff001fecd6 = t349;
    *(uint8_t*)0x7fff001fecd5 = t350;
    *(uint8_t*)0x7fff001fecd4 = t351;
    *(uint8_t*)0x7fff001fecd3 = t352;
    *(uint8_t*)0x7fff001fecd2 = t353;
    *(uint8_t*)0x7fff001fecd1 = t354;
    *(uint64_t*)0x7fff001fecd0 = v3794;

    // 0x1407ca57c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3807;

    // 0x1407ca58a: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t355;
    *(uint8_t*)0x7fff001fed76 = t356;
    *(uint8_t*)0x7fff001fed75 = t357;
    *(uint8_t*)0x7fff001fed74 = t358;
    *(uint8_t*)0x7fff001fed73 = t359;
    *(uint8_t*)0x7fff001fed72 = t360;
    *(uint8_t*)0x7fff001fed71 = t361;
    *(uint64_t*)0x7fff001fed70 = v3820;

    // 0x1407ca598: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t362;
    *(uint8_t*)0x7fff001fedd6 = t363;
    *(uint8_t*)0x7fff001fedd5 = t364;
    *(uint8_t*)0x7fff001fedd4 = t365;
    *(uint8_t*)0x7fff001fedd3 = t366;
    *(uint8_t*)0x7fff001fedd2 = t367;
    *(uint8_t*)0x7fff001fedd1 = t368;
    *(uint64_t*)0x7fff001fedd0 = v3833;

    // 0x1407ca5a3: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t369;
    *(uint8_t*)0x7fff001fecae = t370;
    *(uint8_t*)0x7fff001fecad = t371;
    *(uint8_t*)0x7fff001fecac = t372;
    *(uint8_t*)0x7fff001fecab = t373;
    *(uint8_t*)0x7fff001fecaa = t374;
    *(uint8_t*)0x7fff001feca9 = t375;
    *(uint64_t*)0x7fff001feca8 = v3846;

    // 0x1407ca5b1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t376;
    *(uint8_t*)0x7fff001fedbe = t377;
    *(uint8_t*)0x7fff001fedbd = t378;
    *(uint8_t*)0x7fff001fedbc = t379;
    *(uint8_t*)0x7fff001fedbb = t380;
    *(uint8_t*)0x7fff001fedba = t381;
    *(uint8_t*)0x7fff001fedb9 = t382;
    *(uint64_t*)0x7fff001fedb8 = v3859;

    // 0x1407ca5bc: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t383;
    *(uint8_t*)0x7fff001fed4e = t384;
    *(uint8_t*)0x7fff001fed4d = t385;
    *(uint8_t*)0x7fff001fed4c = t386;
    *(uint8_t*)0x7fff001fed4b = t387;
    *(uint8_t*)0x7fff001fed4a = t388;
    *(uint8_t*)0x7fff001fed49 = t389;
    *(uint64_t*)0x7fff001fed48 = v3872;

    // 0x1407ca5e5: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3272;

    // 0x1407ca5f9: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3700;

    // 0x1407ca60a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfbdc9000;

    // 0x1407ca617: mov qword ptr [rcx + rsi], rdx
    *(uint64_t*)0x7fff001fed10 = v3977;

    // 0x1407ca63c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3eadd9cdbddbaff2;

    // 0x1407ca642: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4038;

    // 0x1407ca681: cmp rdx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x200;

    // 0x1407ca6b3: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4159;

    // 0x1407ca6f8: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4239;

    // 0x1407ca704: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4252;

    // 0x1407ca70f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xd9;
    *(uint8_t*)0x7fff001fed7e = 0xbe;
    *(uint8_t*)0x7fff001fed7d = 0xe;
    *(uint8_t*)0x7fff001fed7c = 0x6a;
    *(uint64_t*)0x7fff001fed78 = v4265;

    // 0x1407ca71a: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4278;

    // 0x1407ca725: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4291;

    // 0x1407ca77f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfbdc9000;

    // 0x1407ca78c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4407;

    // 0x1407ca7c4: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4505;

    // 0x1407ca81a: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed10 = v4505;

    // 0x1407ca89c: cmp rdi, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x210;

    // 0x1407ca8dc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4849;

    // 0x1407ca918: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4925;

    // 0x1407ca954: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5005;

    // 0x1407ca9e6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x37;
    *(uint8_t*)0x7fff001fed5e = 0x42;
    *(uint8_t*)0x7fff001fed5d = 0xb1;
    *(uint8_t*)0x7fff001fed5c = 0xbf;
    *(uint8_t*)0x7fff001fed5b = 0xdc;
    *(uint8_t*)0x7fff001fed5a = 0x71;
    *(uint8_t*)0x7fff001fed59 = 0x7f;
    *(uint64_t*)0x7fff001fed58 = v5197;

    // 0x1407caa52: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5310;

    // 0x1407caab8: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0xc;
    *(uint8_t*)0x7fff001fecce = 0xe8;
    *(uint8_t*)0x7fff001feccd = 0x23;
    *(uint8_t*)0x7fff001feccc = 0x99;
    *(uint8_t*)0x7fff001feccb = 0x15;
    *(uint8_t*)0x7fff001fecca = 0x27;
    *(uint8_t*)0x7fff001fecc9 = 0x6b;
    *(uint64_t*)0x7fff001fecc8 = v5424;

    // 0x1407cab8c: imul esi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t390;

    // 0x1407cab95: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5685;

    // 0x1407cab9c: add esi, eax
    *(bytes<0>*)<sym> = t391;

    // 0x1407cabbc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5728;

    // 0x1407cac6e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5939;

    // 0x1407cacc8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x676dbaeb1fd5ec03;

    // 0x1407cacdd: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6061;

    // 0x1407cad10: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x9;
    *(uint8_t*)0x7fff001fecee = 0xfa;
    *(uint8_t*)0x7fff001feced = 0x24;
    *(uint8_t*)0x7fff001fecec = 0xe4;
    *(uint8_t*)0x7fff001feceb = 0xdb;
    *(uint8_t*)0x7fff001fecea = 0xc5;
    *(uint8_t*)0x7fff001fece9 = 0x26;
    *(uint64_t*)0x7fff001fece8 = v6132;

    // 0x1407cadf9: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6400;

    // 0x1407cae46: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe3e0c50c4946866d;

    // 0x1407cae5c: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6509;

    // 0x1407cae92: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x2a;
    *(uint8_t*)0x7fff001fecf6 = 0x93;
    *(uint8_t*)0x7fff001fecf5 = 0x37;
    *(uint8_t*)0x7fff001fecf4 = 0x2e;
    *(uint8_t*)0x7fff001fecf3 = 0xfe;
    *(uint8_t*)0x7fff001fecf2 = 0x69;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6580;

    // 0x1407caf7f: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6850;

    // 0x1407cafcc: cmp r15, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x1407cb001: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7004;

    // 0x1407cb00f: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = t393;
    *(uint8_t*)0x7fff001fecfe = t394;
    *(uint8_t*)0x7fff001fecfd = t395;
    *(uint8_t*)0x7fff001fecfc = t396;
    *(uint8_t*)0x7fff001fecfb = t397;
    *(uint8_t*)0x7fff001fecfa = t398;
    *(uint8_t*)0x7fff001fecf9 = t399;
    *(uint64_t*)0x7fff001fecf8 = v7033;

    // 0x1407cb056: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x38;
    *(uint8_t*)0x7fff001fedc6 = 0x97;
    *(uint8_t*)0x7fff001fedc5 = 0x4c;
    *(uint8_t*)0x7fff001fedc4 = 0xa;
    *(uint8_t*)0x7fff001fedc3 = 0x75;
    *(uint8_t*)0x7fff001fedc2 = 0xf7;
    *(uint8_t*)0x7fff001fedc1 = 0x1f;
    *(uint64_t*)0x7fff001fedc0 = v7141;

    // 0x1407cb0a0: imul ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t400;

    // 0x1407cb0ab: lea ebx, [rcx + 0x10]
    *(bytes<0>*)<sym> = t401;

    // 0x1407cb0b7: cmp dil, 1
    *(bytes<0>*)<sym> = t402;

    // 0x1407cb0cf: mov qword ptr [rdi + r10], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7177;

    // 0x1407cb185: movzx esi, sil
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x1407cb189: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t405;
    *(uint8_t*)0x7fff001fedae = t406;
    *(uint8_t*)0x7fff001fedad = t407;
    *(uint8_t*)0x7fff001fedac = t408;
    *(uint8_t*)0x7fff001fedab = t409;
    *(uint8_t*)0x7fff001fedaa = t410;
    *(uint8_t*)0x7fff001feda9 = t411;
    *(uint64_t*)0x7fff001feda8 = v7527;

    // 0x1407cb1ca: mov word ptr [rcx + r15], si
    *(uint8_t*)0x7fff001fed11 = t411;
    *(uint16_t*)0x7fff001fed10 = t412;

    // 0x1407cb1e5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407cb1ef: movzx ebx, bl
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x1407cb1ff: sub ecx, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x1407cb201: add ecx, 0x836d2690
    *(bytes<0>*)<sym> = t416;

    // 0x1407cb20a: add ecx, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x1407cb2a3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t418;
    *(uint8_t*)0x7fff001fed9e = t419;
    *(uint8_t*)0x7fff001fed9d = t420;
    *(uint8_t*)0x7fff001fed9c = t421;
    *(uint8_t*)0x7fff001fed9b = t422;
    *(uint8_t*)0x7fff001fed9a = t423;
    *(uint8_t*)0x7fff001fed99 = t424;
    *(uint64_t*)0x7fff001fed98 = v7890;

    // 0x1407cb2cb: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t425;
    *(uint8_t*)0x7fff001feda6 = t426;
    *(uint8_t*)0x7fff001feda5 = t427;
    *(uint8_t*)0x7fff001feda4 = t428;
    *(uint8_t*)0x7fff001feda3 = t429;
    *(uint8_t*)0x7fff001feda2 = t430;
    *(uint8_t*)0x7fff001feda1 = t431;
    *(uint64_t*)0x7fff001feda0 = v7930;

    // 0x1407cb34e: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t432;
    *(uint8_t*)0x7fff001fed0e = t433;
    *(uint8_t*)0x7fff001fed0d = t434;
    *(uint8_t*)0x7fff001fed0c = t435;
    *(uint8_t*)0x7fff001fed0b = t436;
    *(uint8_t*)0x7fff001fed0a = t437;
    *(uint8_t*)0x7fff001fed09 = t438;
    *(uint64_t*)0x7fff001fed08 = v8088;

    // 0x1407cb378: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t439;
    *(uint8_t*)0x7fff001fed96 = t440;
    *(uint8_t*)0x7fff001fed95 = t441;
    *(uint8_t*)0x7fff001fed94 = t442;
    *(uint8_t*)0x7fff001fed93 = t443;
    *(uint8_t*)0x7fff001fed92 = t444;
    *(uint8_t*)0x7fff001fed91 = t445;
    *(uint64_t*)0x7fff001fed90 = v8166;

    // 0x1407cb397: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v8201;

    // 0x1407cb3b3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t446;
    *(uint8_t*)0x7fff001fee2e = t447;
    *(uint8_t*)0x7fff001fee2d = t448;
    *(uint8_t*)0x7fff001fee2c = t449;
    *(uint8_t*)0x7fff001fee2b = t450;
    *(uint8_t*)0x7fff001fee2a = t451;
    *(uint8_t*)0x7fff001fee29 = t452;
    *(uint64_t*)0x7fff001fee28 = v8236;

    // 0x1407cb3d0: cmp rcx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407cb3f4: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v8329;

    // 0x1407cb41c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t453;
    *(uint8_t*)0x7fff001fed66 = t454;
    *(uint8_t*)0x7fff001fed65 = t455;
    *(uint8_t*)0x7fff001fed64 = t456;
    *(uint8_t*)0x7fff001fed63 = t457;
    *(uint8_t*)0x7fff001fed62 = t458;
    *(uint8_t*)0x7fff001fed61 = t459;
    *(uint64_t*)0x7fff001fed60 = v8392;

    // 0x1407cb4c2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t460;
    *(uint8_t*)0x7fff001fed86 = t461;
    *(uint8_t*)0x7fff001fed85 = t462;
    *(uint8_t*)0x7fff001fed84 = t463;
    *(uint8_t*)0x7fff001fed83 = t464;
    *(uint8_t*)0x7fff001fed82 = t465;
    *(uint8_t*)0x7fff001fed81 = t466;
    *(uint64_t*)0x7fff001fed80 = v8612;

    // 0x1407cb579: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t467;
    *(uint8_t*)0x7fff001fedee = t468;
    *(uint8_t*)0x7fff001feded = t469;
    *(uint8_t*)0x7fff001fedec = t470;
    *(uint8_t*)0x7fff001fedeb = t471;
    *(uint8_t*)0x7fff001fedea = t472;
    *(uint8_t*)0x7fff001fede9 = t473;
    *(uint64_t*)0x7fff001fede8 = v8829;

    // 0x1407cb595: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t474;
    *(uint8_t*)0x7fff001fedde = t475;
    *(uint8_t*)0x7fff001feddd = t476;
    *(uint8_t*)0x7fff001feddc = t477;
    *(uint8_t*)0x7fff001feddb = t478;
    *(uint8_t*)0x7fff001fedda = t479;
    *(uint8_t*)0x7fff001fedd9 = t480;
    *(uint64_t*)0x7fff001fedd8 = v8866;

    // 0x1407cb5e1: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t481;
    *(uint8_t*)0x7fff001fee1e = t482;
    *(uint8_t*)0x7fff001fee1d = t483;
    *(uint8_t*)0x7fff001fee1c = t484;
    *(uint8_t*)0x7fff001fee1b = t485;
    *(uint8_t*)0x7fff001fee1a = t486;
    *(uint8_t*)0x7fff001fee19 = t487;
    *(uint64_t*)0x7fff001fee18 = v8965;

    // 0x1407cb626: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t488;
    *(uint8_t*)0x7fff001fedd6 = t489;
    *(uint8_t*)0x7fff001fedd5 = t490;
    *(uint8_t*)0x7fff001fedd4 = t491;
    *(uint8_t*)0x7fff001fedd3 = t492;
    *(uint8_t*)0x7fff001fedd2 = t493;
    *(uint8_t*)0x7fff001fedd1 = t494;
    *(uint64_t*)0x7fff001fedd0 = v9036;

    // 0x1407cb63f: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7888;

    // 0x1407cb646: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v9078;

    // 0x1407cb6b4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t495;
    *(uint8_t*)0x7fff001fed56 = t496;
    *(uint8_t*)0x7fff001fed55 = t497;
    *(uint8_t*)0x7fff001fed54 = t498;
    *(uint8_t*)0x7fff001fed53 = t499;
    *(uint8_t*)0x7fff001fed52 = t500;
    *(uint8_t*)0x7fff001fed51 = t501;
    *(uint64_t*)0x7fff001fed50 = v9204;

    // 0x1407cb6f9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t502;
    *(uint8_t*)0x7fff001fedbe = t503;
    *(uint8_t*)0x7fff001fedbd = t504;
    *(uint8_t*)0x7fff001fedbc = t505;
    *(uint8_t*)0x7fff001fedbb = t506;
    *(uint8_t*)0x7fff001fedba = t507;
    *(uint8_t*)0x7fff001fedb9 = t508;
    *(uint64_t*)0x7fff001fedb8 = v9273;

    // 0x1407cb733: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t509;
    *(uint8_t*)0x7fff001fed4e = t510;
    *(uint8_t*)0x7fff001fed4d = t511;
    *(uint8_t*)0x7fff001fed4c = t512;
    *(uint8_t*)0x7fff001fed4b = t513;
    *(uint8_t*)0x7fff001fed4a = t514;
    *(uint8_t*)0x7fff001fed49 = t515;
    *(uint64_t*)0x7fff001fed48 = v9354;

    // 0x1407cb744: and eax, r14d
    *(bytes<0>*)<sym> = t516;

    // 0x1407cb747: add eax, eax
    *(bytes<0>*)<sym> = t517;

    // 0x1407cb749: lea esi, [r14 + r13]
    *(bytes<0>*)<sym> = t518;

    // 0x1407cb74d: add esi, 0x26af1c3
    *(bytes<0>*)<sym> = t519;

    // 0x1407cb755: sub esi, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1407cb75f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9421;

    // 0x1407cb775: mov esi, r14d
    *(bytes<0>*)<sym> = t518;

    // 0x1407cb778: and esi, r11d
    *(bytes<0>*)<sym> = t521;

    // 0x1407cb77b: and edx, r11d
    *(bytes<0>*)<sym> = t522;

    // 0x1407cb77e: and eax, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x1407cb790: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x1407cb79a: mov edi, r10d
    *(bytes<0>*)<sym> = t524;

    // 0x1407cb79d: and edi, r11d
    *(bytes<0>*)<sym> = t525;

    // 0x1407cb7a0: mov dword ptr [rbp - 0xb8], edi
    *(uint8_t*)0x7fff001fed7b = t526;
    *(uint8_t*)0x7fff001fed7a = t527;
    *(uint8_t*)0x7fff001fed79 = t528;
    *(uint32_t*)0x7fff001fed78 = v9528;

    // 0x1407cb7a9: cmp esi, edx
    *(bytes<0>*)<sym> = t529;

    // 0x1407cb7af: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x26af1c3;

    // 0x1407cb7cb: and r12d, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x1407cb7ce: add r10d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1407cb7d1: add r10d, r9d
    *(bytes<0>*)<sym> = t531;

    // 0x1407cb7e2: cmp ebx, edx
    *(bytes<0>*)<sym> = t532;

    // 0x1407cb7e8: add r10d, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x1407cb7ee: sub r10d, r13d
    *(bytes<0>*)<sym> = t534;

    // 0x1407cb7f1: sub r10d, r12d
    *(bytes<0>*)<sym> = t535;

    // 0x1407cb7fe: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t536;
    *(uint8_t*)0x7fff001fed76 = t537;
    *(uint8_t*)0x7fff001fed75 = t538;
    *(uint8_t*)0x7fff001fed74 = t539;
    *(uint8_t*)0x7fff001fed73 = t540;
    *(uint8_t*)0x7fff001fed72 = t541;
    *(uint8_t*)0x7fff001fed71 = t542;
    *(uint64_t*)0x7fff001fed70 = v9694;

    // 0x1407cb805: and edi, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x1407cb808: and r15d, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x1407cb81f: cmp dword ptr [rbp - 0xb8], edi
    *(bytes<0>*)<sym> = t545;

    // 0x1407cb828: add eax, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x1407cb82b: and eax, r11d
    *(bytes<0>*)<sym> = t547;

    // 0x1407cb830: cmp eax, 0x148f16f
    *(bytes<0>*)<sym> = t548;

    // 0x1407cb838: and edx, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x1407cb83b: or edx, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x1407cb846: cmp esi, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x2b70e91;

    // 0x1407cb865: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v9849;

    // 0x1407cb871: and eax, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x1407cb876: cmp r15d, edi
    *(bytes<0>*)<sym> = t552;

    // 0x1407cb884: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0x97;
    *(uint8_t*)0x7fff001fee45 = 0x4c;
    *(uint8_t*)0x7fff001fee44 = 0xa;
    *(uint8_t*)0x7fff001fee43 = 0x75;
    *(uint8_t*)0x7fff001fee42 = 0xf7;
    *(uint8_t*)0x7fff001fee41 = 0x1f;
    *(uint64_t*)0x7fff001fee40 = v9897;

    // 0x1407cb88e: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v9910;

    // 0x1407cb899: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t560;
    *(uint8_t*)0x7fff001fee76 = t561;
    *(uint8_t*)0x7fff001fee75 = t562;
    *(uint8_t*)0x7fff001fee74 = t563;
    *(uint8_t*)0x7fff001fee73 = t564;
    *(uint8_t*)0x7fff001fee72 = t565;
    *(uint8_t*)0x7fff001fee71 = t566;
    *(uint64_t*)0x7fff001fee70 = v9923;

    // 0x1407cb8a4: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9936;

    // 0x1407cb8ac: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t567;
    *(uint8_t*)0x7fff001fee96 = t568;
    *(uint8_t*)0x7fff001fee95 = t569;
    *(uint8_t*)0x7fff001fee94 = t570;
    *(uint8_t*)0x7fff001fee93 = t571;
    *(uint8_t*)0x7fff001fee92 = t572;
    *(uint8_t*)0x7fff001fee91 = t573;
    *(uint64_t*)0x7fff001fee90 = v9949;

    // 0x1407cb8b7: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t574;
    *(uint8_t*)0x7fff001feece = t575;
    *(uint8_t*)0x7fff001feecd = t576;
    *(uint8_t*)0x7fff001feecc = t577;
    *(uint8_t*)0x7fff001feecb = t578;
    *(uint8_t*)0x7fff001feeca = t579;
    *(uint8_t*)0x7fff001feec9 = t580;
    *(uint64_t*)0x7fff001feec8 = v9962;

    // 0x1407cb8c5: mov qword ptr [r11 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9975;

    // 0x1407cb8d3: mov qword ptr [r11 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t581;
    *(uint8_t*)0x7fff001fef2e = t582;
    *(uint8_t*)0x7fff001fef2d = t583;
    *(uint8_t*)0x7fff001fef2c = t584;
    *(uint8_t*)0x7fff001fef2b = t585;
    *(uint8_t*)0x7fff001fef2a = t586;
    *(uint8_t*)0x7fff001fef29 = t587;
    *(uint64_t*)0x7fff001fef28 = v9988;

    // 0x1407cb8de: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t588;
    *(uint8_t*)0x7fff001fef36 = t589;
    *(uint8_t*)0x7fff001fef35 = t590;
    *(uint8_t*)0x7fff001fef34 = t591;
    *(uint8_t*)0x7fff001fef33 = t592;
    *(uint8_t*)0x7fff001fef32 = t593;
    *(uint8_t*)0x7fff001fef31 = t594;
    *(uint64_t*)0x7fff001fef30 = v10001;

    // 0x1407cb8e9: mov qword ptr [r11 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t595;
    *(uint8_t*)0x7fff001fef3e = t596;
    *(uint8_t*)0x7fff001fef3d = t597;
    *(uint8_t*)0x7fff001fef3c = t598;
    *(uint8_t*)0x7fff001fef3b = t599;
    *(uint8_t*)0x7fff001fef3a = t600;
    *(uint8_t*)0x7fff001fef39 = t601;
    *(uint64_t*)0x7fff001fef38 = v10014;

    // 0x1407cb8f4: mov qword ptr [r11 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t602;
    *(uint8_t*)0x7fff001fef46 = t603;
    *(uint8_t*)0x7fff001fef45 = t604;
    *(uint8_t*)0x7fff001fef44 = t605;
    *(uint8_t*)0x7fff001fef43 = t606;
    *(uint8_t*)0x7fff001fef42 = t607;
    *(uint8_t*)0x7fff001fef41 = t608;
    *(uint64_t*)0x7fff001fef40 = v10027;

    // 0x1407cb8ff: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t609;
    *(uint8_t*)0x7fff001fef66 = t610;
    *(uint8_t*)0x7fff001fef65 = t611;
    *(uint8_t*)0x7fff001fef64 = t612;
    *(uint8_t*)0x7fff001fef63 = t613;
    *(uint8_t*)0x7fff001fef62 = t614;
    *(uint8_t*)0x7fff001fef61 = t615;
    *(uint64_t*)0x7fff001fef60 = v10040;

    // 0x1407cb90d: mov qword ptr [r11 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t616;
    *(uint8_t*)0x7fff001fef96 = t617;
    *(uint8_t*)0x7fff001fef95 = t618;
    *(uint8_t*)0x7fff001fef94 = t619;
    *(uint8_t*)0x7fff001fef93 = t620;
    *(uint8_t*)0x7fff001fef92 = t621;
    *(uint8_t*)0x7fff001fef91 = t622;
    *(uint64_t*)0x7fff001fef90 = v10053;

    // 0x1407cb91b: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t623;
    *(uint8_t*)0x7fff001fef9e = t624;
    *(uint8_t*)0x7fff001fef9d = t625;
    *(uint8_t*)0x7fff001fef9c = t626;
    *(uint8_t*)0x7fff001fef9b = t627;
    *(uint8_t*)0x7fff001fef9a = t628;
    *(uint8_t*)0x7fff001fef99 = t629;
    *(uint64_t*)0x7fff001fef98 = v10068;

    // 0x1407cb922: add r12d, r13d
    *(bytes<0>*)<sym> = t630;

    // 0x1407cb925: neg r12d
    *(bytes<0>*)<sym> = t631;

    // 0x1407cb92a: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t632;

    // 0x1407cb935: and esi, r13d
    *(bytes<0>*)<sym> = t633;

    // 0x1407cb938: or esi, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x1407cb93a: add esi, eax
    *(bytes<0>*)<sym> = t635;

    // 0x1407cb93c: lea eax, [rbx + r10]
    *(bytes<0>*)<sym> = t636;

    // 0x1407cb940: add eax, 0x381
    *(bytes<0>*)<sym> = t637;

    // 0x1407cb945: add eax, edx
    *(bytes<0>*)<sym> = t638;

    // 0x1407cb947: sub eax, esi
    *(bytes<0>*)<sym> = t639;

    // 0x1407cb9e0: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t640;
    *(uint8_t*)0x7fff001fefb6 = t641;
    *(uint8_t*)0x7fff001fefb5 = t642;
    *(uint8_t*)0x7fff001fefb4 = t643;
    *(uint8_t*)0x7fff001fefb3 = t644;
    *(uint8_t*)0x7fff001fefb2 = t645;
    *(uint8_t*)0x7fff001fefb1 = t646;
    *(uint64_t*)0x7fff001fefb0 = v10321;

    // 0x1407cba5f: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x24;
    *(uint8_t*)0x7fff001fefde = 0x76;
    *(uint8_t*)0x7fff001fefdd = 0xd9;
    *(uint8_t*)0x7fff001fefdc = 0xb7;
    *(uint8_t*)0x7fff001fefdb = 0x7e;
    *(uint8_t*)0x7fff001fefda = 0xc5;
    *(uint8_t*)0x7fff001fefd9 = 0x94;
    *(uint64_t*)0x7fff001fefd8 = v10454;

    // 0x1407cbaa8: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x42;
    *(uint8_t*)0x7fff001fefe6 = 0x19;
    *(uint8_t*)0x7fff001fefe5 = 0x89;
    *(uint8_t*)0x7fff001fefe4 = 0x65;
    *(uint8_t*)0x7fff001fefe3 = 0xb0;
    *(uint8_t*)0x7fff001fefe2 = 0xf2;
    *(uint8_t*)0x7fff001fefe1 = 0x7;
    *(uint64_t*)0x7fff001fefe0 = v10534;

    // 0x1407cbadf: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x42;
    *(uint8_t*)0x7fff001fefe9 = 0x68;
    *(uint64_t*)0x7fff001fefe8 = v10587;

    // 0x140436e2f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = 0x140436e34;

    // 0x140436e3c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x6e;
    *(uint64_t*)0x7fff001feff8 = 0x140436e40;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t647;
    *(uint8_t*)0x9a0779c3563d3f55 = t647;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t648;
    *(uint8_t*)0x9a0779c3563d3f55 = t648;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t649;
    *(uint8_t*)0x9a0779c3563d3f55 = t649;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t650;
    *(uint8_t*)0x9a0779c3563d3f55 = t650;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t651;
    *(uint8_t*)0x9a0779c3563d3f55 = t651;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t652;
    *(uint8_t*)0x9a0779c3563d3f55 = t652;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t653;
    *(uint8_t*)0x9a0779c3563d3f55 = t653;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t654;
    *(uint8_t*)0x9a0779c3563d3f55 = t654;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t655;
    *(uint8_t*)0x9a0779c3563d3f55 = t655;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t656;
    *(uint8_t*)0x9a0779c3563d3f55 = t656;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t657;
    *(uint8_t*)0x9a0779c3563d3f55 = t657;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t658;
    *(uint8_t*)0x9a0779c3563d3f55 = t658;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t659;
    *(uint8_t*)0x9a0779c3563d3f55 = t659;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t660;
    *(uint8_t*)0x9a0779c3563d3f55 = t660;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t661;
    *(uint8_t*)0x9a0779c3563d3f55 = t661;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t662;
    *(uint8_t*)0x9a0779c3563d3f55 = t662;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t663;
    *(uint8_t*)0x9a0779c3563d3f55 = t663;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t664;
    *(uint8_t*)0x9a0779c3563d3f55 = t664;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t665;
    *(uint8_t*)0x9a0779c3563d3f55 = t665;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t666;
    *(uint8_t*)0x9a0779c3563d3f55 = t666;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t667;
    *(uint8_t*)0x9a0779c3563d3f55 = t667;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t668;
    *(uint8_t*)0x9a0779c3563d3f55 = t668;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t669;
    *(uint8_t*)0x9a0779c3563d3f55 = t669;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t670;
    *(uint8_t*)0x9a0779c3563d3f55 = t670;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t671;
    *(uint8_t*)0x9a0779c3563d3f55 = t671;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t672;
    *(uint8_t*)0x9a0779c3563d3f55 = t672;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t673;
    *(uint8_t*)0x9a0779c3563d3f55 = t673;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t674;
    *(uint8_t*)0x9a0779c3563d3f55 = t674;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t675;
    *(uint8_t*)0x9a0779c3563d3f55 = t675;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t676;
    *(uint8_t*)0x9a0779c3563d3f55 = t676;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t677;
    *(uint8_t*)0x9a0779c3563d3f55 = t677;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t678;
    *(uint8_t*)0x9a0779c3563d3f55 = t678;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t679;
    *(uint8_t*)0x9a0779c3563d3f55 = t679;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t680;
    *(uint8_t*)0x9a0779c3563d3f55 = t680;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t681;
    *(uint8_t*)0x9a0779c3563d3f55 = t681;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t682;
    *(uint8_t*)0x9a0779c3563d3f55 = t682;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t683;
    *(uint8_t*)0x9a0779c3563d3f55 = t683;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t684;
    *(uint8_t*)0x9a0779c3563d3f55 = t684;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t685;
    *(uint8_t*)0x9a0779c3563d3f55 = t685;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t686;
    *(uint8_t*)0x9a0779c3563d3f55 = t686;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x9a0779c3563d3f55 = t687;
    *(uint8_t*)0x9a0779c3563d3f55 = t687;
```
