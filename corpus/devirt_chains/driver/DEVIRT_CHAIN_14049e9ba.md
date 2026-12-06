# Devirtualized pseudocode — chain driver_14049e9ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049e9ba` |
| seed | `0xd32e847f3c3a97e8` |
| insns_emulated | `4000` |
| expected_insns | `1238` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1518` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1160 |
| raw mem_writes | 6712 |
| stmts after lifting | 2556 |
| constant-only writes before fold | 1471 |
| constant-only writes after fold  | 1471 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 898 |
| CSE duplicate RHS avoided | 111 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1403375d0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x151a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4364)
    t2 = zext<?>(v4367)
    t3 = zext<?>(v4445)
    t4 = (v4458 >> 0x15)
    t5 = zext<?>(v4483)
    t6 = zext<?>(v4491)
    t7 = (v4499 >> 0x16)
    t8 = zext<?>(v4517)
    t9 = zext<?>(v4520)
   t10 = zext<?>(v4572)
   t11 = zext<?>(v4598)
   t12 = (v4588 << 0x16)
   t13 = (v4606 | v4492)
   t14 = (v4643 >> 0x2b)
   t15 = (v4362 >> 0x2c)
   t16 = concat(0x0, (((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v4721)
   t18 = zext<?>(v4800)
   t19 = zext<?>(v4809)
   t20 = (v4826 & v4613)
   t21 = (v4818 << 0x2c)
   t22 = (v4828 | v4835)
   t23 = (v4860 - v4842)
   t24 = (v4889 + v4868)
   t25 = zext<?>(v5047)
   t26 = zext<?>(v5050)
   t27 = (v5058 >> 0x1a)
   t28 = concat(0x0, ((v5078 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v5086)
   t30 = (v5095 << 0x1a)
   t31 = (v5051 | v5097)
   t32 = (v5111 >> 0x34)
   t33 = concat(0x0, ((v5132 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v5136)
   t35 = zext<?>(v5144)
   t36 = (v5153 & v5104)
   t37 = (v5145 << 0x34)
   t38 = (v5155 | v5162)
   t39 = (v5176 - v5169)
   t40 = (v5169 - v4899)
   t41 = (v6023 ^ v6019)
   t42 = (v6025 * v6019)
   t43 = (v6036 >> 0x3c)
   t44 = (v6045 >> 0x20)
   t45 = (v6047 >> (zext<64>(extract<7:0>(v6038)) & 0x3f))
   t46 = (v6054 ^ v6032)
   t47 = (v6072 * v6019)
   t48 = (v6085 ^ v6083)
   t49 = (v6087 * v6083)
   t50 = (v6098 >> 0x3c)
   t51 = (v6107 >> 0x20)
   t52 = (v6109 >> (zext<64>(extract<7:0>(v6100)) & 0x3f))
   t53 = (v6116 ^ v6094)
   t54 = (v6123 * v6083)
   t55 = (v6130 ^ v6079)
   t56 = (v6143 ^ v6141)
   t57 = (v6145 * v6141)
   t58 = (v6156 >> 0x3c)
   t59 = (v6165 >> 0x20)
   t60 = (v6167 >> (zext<64>(extract<7:0>(v6158)) & 0x3f))
   t61 = (v6181 ^ v6134)
   t62 = (v6174 ^ v6152)
   t63 = (v6190 * v6141)
   t64 = (v6197 ^ v6079)
   t65 = (v6208 ^ v6201)
   t66 = (v6210 | v6183)
   t67 = (v6226 ^ v6224)
   t68 = (v6230 * v6224)
   t69 = (v6241 >> 0x3c)
   t70 = (v6250 >> 0x20)
   t71 = (v6252 >> (zext<64>(extract<7:0>(v6243)) & 0x3f))
   t72 = (v6259 ^ v6237)
   t73 = (v6266 * v6224)
   t74 = (v6273 ^ v6079)
   t75 = (v6284 ^ v6277)
   t76 = (v6286 | v6217)
   t77 = concat(0x0, ((v6366 == 1) ? 0x1 : 0x0))
   t78 = (v6374 ^ v6372)
   t79 = (v6376 * v6372)
   t80 = (v6387 >> 0x3c)
   t81 = (v6396 >> 0x20)
   t82 = (v6398 >> (zext<64>(extract<7:0>(v6389)) & 0x3f))
   t83 = (v6405 ^ v6383)
   t84 = (v6439 * v6372)
   t85 = (v6446 ^ v6079)
   t86 = (v6473 + v6465)
   t87 = (v6499 ^ v6495)
   t88 = (v6501 * v6495)
   t89 = (v6512 >> 0x3c)
   t90 = (v6521 >> 0x20)
   t91 = (v6523 >> (zext<64>(extract<7:0>(v6514)) & 0x3f))
   t92 = (v6530 ^ v6508)
   t93 = (v6546 ^ v6544)
   t94 = (v6548 * v6544)
   t95 = (v6559 >> 0x3c)
   t96 = (v6568 >> 0x20)
   t97 = (v6570 >> (zext<64>(extract<7:0>(v6561)) & 0x3f))
   t98 = (v6537 * v6495)
   t99 = (v6577 ^ v6555)
  t100 = (v6588 * v6544)
  t101 = (v6584 ^ v6595)
  t102 = (v6608 ^ v6606)
  t103 = (v6610 * v6606)
  t104 = (v6621 >> 0x3c)
  t105 = (v6630 >> 0x20)
  t106 = (v6632 >> (zext<64>(extract<7:0>(v6623)) & 0x3f))
  t107 = (v6646 ^ v6599)
  t108 = (v6639 ^ v6617)
  t109 = (v6655 * v6606)
  t110 = (v6662 ^ v6595)
  t111 = (v6673 ^ v6666)
  t112 = (v6675 | v6648)
  t113 = (v6691 ^ v6689)
  t114 = (v6693 * v6689)
  t115 = (v6704 >> 0x3c)
  t116 = (v6713 >> 0x20)
  t117 = (v6715 >> (zext<64>(extract<7:0>(v6706)) & 0x3f))
  t118 = (v6722 ^ v6700)
  t119 = (v6729 * v6689)
  t120 = (v6736 ^ v6595)
  t121 = (v6747 ^ v6740)
  t122 = (v6749 | v6682)
  t123 = concat(0x0, ((v6809 == 1) ? 0x1 : 0x0))
  t124 = (v6837 ^ v6835)
  t125 = (v6839 * v6835)
  t126 = (v6850 >> 0x3c)
  t127 = (v6859 >> 0x20)
  t128 = (v6861 >> (zext<64>(extract<7:0>(v6852)) & 0x3f))
  t129 = (v6868 ^ v6846)
  t130 = (v6875 * v6835)
  t131 = (v6882 ^ v6595)
  t132 = (v6914 + v6886)
  t133 = (v7158 - v7148)
  t134 = (v7160 + v7168)
  t135 = (v7198 * v7156)
  t136 = (v7200 + v7214)
  t137 = zext<?>(v7379)
  t138 = zext<?>(v7382)
  t139 = (v7383 + v7383)
  t140 = (v7398 + v7204)
  t141 = (v7408 - v7390)
  t142 = (v7442 & v7440)
  t143 = (v7204 >> 0x21)
  t144 = (v7451 >> 0x20)
  t145 = zext<?>(v7467)
  t146 = (v7400 >> 0x1)
  t147 = (v7410 & v7440)
  t148 = concat(0x0, (((~(v7498) & ~(v7502)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7506)
  t150 = zext<?>(v7522)
  t151 = zext<?>(v7531)
  t152 = zext<?>(v7540)
  t153 = (v7541 << 0x21)
  t154 = (v7549 | v7482)
  t155 = (v7574 - v7420)
  t156 = (v7946 - v7928)
  t157 = (v7996 + v7928)
  t158 = -(v8027)
  t159 = -(v8043)
  t160 = -(v8069)
  t161 = (v8154 + v8133)
  t162 = (v8275 + v8133)
  t163 = (v8351 * v8318)
  t164 = (v8403 * v8386)
  t165 = -(v8386)
  t166 = (v8374 + v8450)
  t167 = (v8476 + v6886)
  t168 = (v8776 - v8769)
  t169 = (v8786 + v8778)
  t170 = (v8798 + v8808)
  t171 = (v8831 - v8833)
  t172 = (v8843 + v8833)
  t173 = (v9008 - v9010)
  t174 = (v9022 + v9010)
  t175 = (v9045 - v9047)
  t176 = (v9057 + v9047)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2403)
  t241 = extract<55:48>(v2403)
  t242 = extract<47:40>(v2403)
  t243 = extract<39:32>(v2403)
  t244 = extract<31:24>(v2403)
  t245 = extract<23:16>(v2403)
  t246 = extract<15:8>(v2403)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2805)
  t262 = extract<55:48>(v2805)
  t263 = extract<47:40>(v2805)
  t264 = extract<39:32>(v2805)
  t265 = extract<31:24>(v2805)
  t266 = extract<23:16>(v2805)
  t267 = extract<15:8>(v2805)
  t268 = extract<63:56>(v2818)
  t269 = extract<55:48>(v2818)
  t270 = extract<47:40>(v2818)
  t271 = extract<39:32>(v2818)
  t272 = extract<31:24>(v2818)
  t273 = extract<23:16>(v2818)
  t274 = extract<15:8>(v2818)
  t275 = extract<63:56>(v2931)
  t276 = extract<55:48>(v2931)
  t277 = extract<47:40>(v2931)
  t278 = extract<39:32>(v2931)
  t279 = extract<31:24>(v2931)
  t280 = extract<23:16>(v2931)
  t281 = extract<15:8>(v2931)
  t282 = extract<63:56>(v2950)
  t283 = extract<55:48>(v2950)
  t284 = extract<47:40>(v2950)
  t285 = extract<39:32>(v2950)
  t286 = extract<31:24>(v2950)
  t287 = extract<23:16>(v2950)
  t288 = extract<15:8>(v2950)
  t289 = extract<63:56>(v2976)
  t290 = extract<55:48>(v2976)
  t291 = extract<47:40>(v2976)
  t292 = extract<39:32>(v2976)
  t293 = extract<31:24>(v2976)
  t294 = extract<23:16>(v2976)
  t295 = extract<15:8>(v2976)
  t296 = extract<63:56>(v3002)
  t297 = extract<55:48>(v3002)
  t298 = extract<47:40>(v3002)
  t299 = extract<39:32>(v3002)
  t300 = extract<31:24>(v3002)
  t301 = extract<23:16>(v3002)
  t302 = extract<15:8>(v3002)
  t303 = extract<63:56>(v3015)
  t304 = extract<55:48>(v3015)
  t305 = extract<47:40>(v3015)
  t306 = extract<39:32>(v3015)
  t307 = extract<31:24>(v3015)
  t308 = extract<23:16>(v3015)
  t309 = extract<15:8>(v3015)
  t310 = extract<63:56>(v3028)
  t311 = extract<55:48>(v3028)
  t312 = extract<47:40>(v3028)
  t313 = extract<39:32>(v3028)
  t314 = extract<31:24>(v3028)
  t315 = extract<23:16>(v3028)
  t316 = extract<15:8>(v3028)
  t317 = extract<63:56>(v3054)
  t318 = extract<55:48>(v3054)
  t319 = extract<47:40>(v3054)
  t320 = extract<39:32>(v3054)
  t321 = extract<31:24>(v3054)
  t322 = extract<23:16>(v3054)
  t323 = extract<15:8>(v3054)
  t324 = extract<63:56>(v3067)
  t325 = extract<55:48>(v3067)
  t326 = extract<47:40>(v3067)
  t327 = extract<39:32>(v3067)
  t328 = extract<31:24>(v3067)
  t329 = extract<23:16>(v3067)
  t330 = extract<15:8>(v3067)
  t331 = extract<63:56>(v3080)
  t332 = extract<55:48>(v3080)
  t333 = extract<47:40>(v3080)
  t334 = extract<39:32>(v3080)
  t335 = extract<31:24>(v3080)
  t336 = extract<23:16>(v3080)
  t337 = extract<15:8>(v3080)
  t338 = extract<31:0>(v4362)
  t339 = (v4364 & 0x3fffff)
  t340 = (v4445 & 0x3fffff)
  t341 = extract<31:0>(v4501)
  t342 = (extract<31:0>(v4501) & 0x3fffff)
  t343 = (v4517 & 0x3fffff)
  t344 = (v4520 - v4572)
  t345 = extract<31:0>(v4688)
  t346 = extract<31:0>(v4666)
  t347 = (v4800 + v4721)
  t348 = extract<63:56>(v4842)
  t349 = extract<55:48>(v4842)
  t350 = extract<47:40>(v4842)
  t351 = extract<39:32>(v4842)
  t352 = extract<31:24>(v4842)
  t353 = extract<23:16>(v4842)
  t354 = extract<15:8>(v4842)
  t355 = extract<63:56>(v4937)
  t356 = extract<55:48>(v4937)
  t357 = extract<47:40>(v4937)
  t358 = extract<39:32>(v4937)
  t359 = extract<31:24>(v4937)
  t360 = extract<23:16>(v4937)
  t361 = extract<15:8>(v4937)
  t362 = extract<31:0>((0x1c + v5045))
  t363 = (v5047 & 0x3ffffff)
  t364 = (v5050 - 0x1c)
  t365 = (extract<31:0>(v5062) + extract<31:0>(v5084))
  t366 = (v5086 & 0x3ffffff)
  t367 = (extract<31:0>(v5134) & extract<31:0>(v5084))
  t368 = (v5136 + extract<31:0>(v5113))
  t369 = extract<63:56>(v6886)
  t370 = extract<55:48>(v6886)
  t371 = extract<47:40>(v6886)
  t372 = extract<39:32>(v6886)
  t373 = extract<31:24>(v6886)
  t374 = extract<23:16>(v6886)
  t375 = extract<15:8>(v6886)
  t376 = extract<31:0>(v7204)
  t377 = (v7379 & 0xeac00dca)
  t378 = (extract<31:0>(v7460) & 0x20eacb4c)
  t379 = (v7482 - v7444)
  t380 = (extract<31:0>(v7504) | v7467)
  t381 = (extract<31:0>(v7475) - 0x756006e5)
  t382 = (extract<31:0>(v7453) + zext<?>(v7516))
  t383 = (v7522 - v7506)
  t384 = (v7531 + 0x507565a6)
  t385 = extract<63:56>(v7556)
  t386 = extract<55:48>(v7556)
  t387 = extract<47:40>(v7556)
  t388 = extract<39:32>(v7556)
  t389 = extract<31:24>(v7556)
  t390 = extract<23:16>(v7556)
  t391 = extract<15:8>(v7556)
  t392 = extract<63:56>(v7622)
  t393 = extract<55:48>(v7622)
  t394 = extract<47:40>(v7622)
  t395 = extract<39:32>(v7622)
  t396 = extract<31:24>(v7622)
  t397 = extract<23:16>(v7622)
  t398 = extract<15:8>(v7622)
  t399 = extract<63:56>(v8000)
  t400 = extract<55:48>(v8000)
  t401 = extract<47:40>(v8000)
  t402 = extract<39:32>(v8000)
  t403 = extract<31:24>(v8000)
  t404 = extract<23:16>(v8000)
  t405 = extract<15:8>(v8000)
  t406 = extract<63:56>(v8299)
  t407 = extract<55:48>(v8299)
  t408 = extract<47:40>(v8299)
  t409 = extract<39:32>(v8299)
  t410 = extract<31:24>(v8299)
  t411 = extract<23:16>(v8299)
  t412 = extract<15:8>(v8299)
  t413 = extract<63:56>(v8332)
  t414 = extract<55:48>(v8332)
  t415 = extract<47:40>(v8332)
  t416 = extract<39:32>(v8332)
  t417 = extract<31:24>(v8332)
  t418 = extract<23:16>(v8332)
  t419 = extract<15:8>(v8332)
  t420 = extract<63:56>(v8746)
  t421 = extract<55:48>(v8746)
  t422 = extract<47:40>(v8746)
  t423 = extract<39:32>(v8746)
  t424 = extract<31:24>(v8746)
  t425 = extract<23:16>(v8746)
  t426 = extract<15:8>(v8746)
  t427 = extract<63:56>(v8812)
  t428 = extract<55:48>(v8812)
  t429 = extract<47:40>(v8812)
  t430 = extract<39:32>(v8812)
  t431 = extract<31:24>(v8812)
  t432 = extract<23:16>(v8812)
  t433 = extract<15:8>(v8812)
  t434 = extract<63:56>(v8847)
  t435 = extract<55:48>(v8847)
  t436 = extract<47:40>(v8847)
  t437 = extract<39:32>(v8847)
  t438 = extract<31:24>(v8847)
  t439 = extract<23:16>(v8847)
  t440 = extract<15:8>(v8847)
  t441 = extract<63:56>(v8989)
  t442 = extract<55:48>(v8989)
  t443 = extract<47:40>(v8989)
  t444 = extract<39:32>(v8989)
  t445 = extract<31:24>(v8989)
  t446 = extract<23:16>(v8989)
  t447 = extract<15:8>(v8989)
  t448 = extract<63:56>(v9026)
  t449 = extract<55:48>(v9026)
  t450 = extract<47:40>(v9026)
  t451 = extract<39:32>(v9026)
  t452 = extract<31:24>(v9026)
  t453 = extract<23:16>(v9026)
  t454 = extract<15:8>(v9026)
  t455 = extract<63:56>(v9061)
  t456 = extract<55:48>(v9061)
  t457 = extract<47:40>(v9061)
  t458 = extract<39:32>(v9061)
  t459 = extract<31:24>(v9061)
  t460 = extract<23:16>(v9061)
  t461 = extract<15:8>(v9061)
  t462 = extract<7:0>(v9253)
  t463 = (0x2 * extract<7:0>(v9253))
  t464 = (0x3 * extract<7:0>(v9253))
  t465 = (0x4 * extract<7:0>(v9253))
  t466 = (0x5 * extract<7:0>(v9253))
  t467 = (0x6 * extract<7:0>(v9253))
  t468 = (0x7 * extract<7:0>(v9253))
  t469 = (0x8 * extract<7:0>(v9253))
  t470 = (0x9 * extract<7:0>(v9253))
  t471 = (0xa * extract<7:0>(v9253))
  t472 = (0xb * extract<7:0>(v9253))
  t473 = (0xc * extract<7:0>(v9253))
  t474 = (0xd * extract<7:0>(v9253))
  t475 = (0xe * extract<7:0>(v9253))
  t476 = (0xf * extract<7:0>(v9253))
  t477 = (0x10 * extract<7:0>(v9253))
  t478 = (0x11 * extract<7:0>(v9253))
  t479 = (0x12 * extract<7:0>(v9253))
  t480 = (0x13 * extract<7:0>(v9253))
  t481 = (0x14 * extract<7:0>(v9253))
  t482 = (0x15 * extract<7:0>(v9253))
  t483 = (0x16 * extract<7:0>(v9253))
  t484 = (0x17 * extract<7:0>(v9253))
  t485 = (0x18 * extract<7:0>(v9253))
  t486 = (0x19 * extract<7:0>(v9253))
  t487 = (0x1a * extract<7:0>(v9253))
  t488 = (0x1b * extract<7:0>(v9253))
  t489 = (0x1c * extract<7:0>(v9253))
  t490 = (0x1d * extract<7:0>(v9253))
  t491 = (0x1e * extract<7:0>(v9253))
  t492 = (0x1f * extract<7:0>(v9253))
  t493 = (0x20 * extract<7:0>(v9253))
  t494 = (0x21 * extract<7:0>(v9253))
  t495 = (0x22 * extract<7:0>(v9253))
  t496 = (0x23 * extract<7:0>(v9253))
  t497 = (0x24 * extract<7:0>(v9253))
  t498 = (0x25 * extract<7:0>(v9253))
  t499 = (0x26 * extract<7:0>(v9253))
  t500 = (0x27 * extract<7:0>(v9253))
  t501 = (0x28 * extract<7:0>(v9253))
  t502 = (0x29 * extract<7:0>(v9253))
  t503 = (0x2a * extract<7:0>(v9253))
  t504 = (0x2b * extract<7:0>(v9253))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427e708e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142146ece: mov rbp, rsp
    rbp = v2770;

    // 0x142146ed8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142146ee3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142146eef: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142146f04: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142146f31: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142146f57: mov r9, rcx
    r9 = v2894;

    // 0x142146f67: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x142146f80: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142146f8c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142146f98: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142146fa4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142146fb0: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x142146fbf: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142146fce: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142146fec: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x142146ffb: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14214700a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142147088: mov rax, qword ptr [rbp - 0x18]
    rax = v2831;

    // 0x14214718e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2963;

    // 0x142147192: mov rdx, rdi
    rdx = v3516;

    // 0x1421471ff: mov r13, rax
    r13 = v3631;

    // 0x142147205: mov rsi, r13
    rsi = v3635;

    // 0x142147215: mov r8, r9
    r8 = v3620;

    // 0x14214721f: mov rcx, r8
    rcx = v3664;

    // 0x142147226: mov rdx, r8
    rdx = v3664;

    // 0x14214724e: mov rdi, r9
    rdi = v3620;

    // 0x142147258: mov rcx, rdi
    rcx = v3725;

    // 0x14214725f: mov r8, rdi
    r8 = v3725;

    // 0x14214728a: mov r8, r9
    r8 = v3620;

    // 0x142147298: mov rcx, r8
    rcx = v3803;

    // 0x14214729f: mov r10, r8
    r10 = v3803;

    // 0x1421472de: mov rcx, r9
    rcx = v3895;

    // 0x1421472e5: mov r10, r9
    r10 = v3895;

    // 0x142147310: mov r8, qword ptr [rbp - 0x10]
    r8 = v3520;

    // 0x142147328: mov rdx, rcx
    rdx = v3956;

    // 0x14214732b: add rsi, rbx
    rsi = v3975;

    // 0x14214732e: mov rdi, rsi
    rdi = v3989;

    // 0x142147362: mov r8, rdx
    r8 = v3987;

    // 0x14214736c: add r10, rsi
    r10 = v4036;

    // 0x1421473c1: mov r11, rsi
    r11 = v4177;

    // 0x1421473cf: mov r13, qword ptr [rbp - 0x20]
    r13 = v2879;

    // 0x1421473fc: add r14, rcx
    r14 = v4123;

    // 0x142147410: add r14, rax
    r14 = v4295;

    // 0x142147413: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2989;

    // 0x142147417: mov rax, rdx
    rax = v4311;

    // 0x14214741e: mov r10, qword ptr [rbp - 0x18]
    r10 = v2831;

    // 0x142147426: mov rcx, r10
    rcx = v4322;

    // 0x142147431: add r10, rax
    r10 = v4324;

    // 0x142147441: mov r15, qword ptr [rbp - 0x28]
    r15 = v2950;

    // 0x142147445: mov ebx, r15d
    rbx = t1;

    // 0x142147448: and ebx, r12d
    rbx = t2;

    // 0x14214745e: mov r11, r10
    r11 = v4341;

    // 0x142147469: add r10, rax
    r10 = v4391;

    // 0x142147477: lea ecx, [r10 + r15]
    rcx = t3;

    // 0x14214747b: mov r8d, ecx
    r8 = t3;

    // 0x14214747e: sub ecx, eax
    rcx = t3;

    // 0x142147480: mov rax, r15
    rax = v4362;

    // 0x142147483: shr rax, 0x15
    rax = t4;

    // 0x142147487: mov rdx, r10
    rdx = v4412;

    // 0x142147490: and r8d, r12d
    r8 = t5;

    // 0x142147493: and ecx, r12d
    rcx = t6;

    // 0x142147496: mov r13, r15
    r13 = v4362;

    // 0x142147499: shr r13, 0x16
    r13 = t7;

    // 0x14214749d: mov rsi, r10
    rsi = v4412;

    // 0x1421474a4: lea eax, [rsi + r13]
    rax = t8;

    // 0x1421474a8: and r13d, r12d
    r13 = t9;

    // 0x1421474be: add eax, edi
    rax = t8;

    // 0x1421474c0: mov ebx, eax
    rbx = t8;

    // 0x1421474c2: and ebx, r12d
    rbx = t10;

    // 0x1421474c5: sub eax, edx
    rax = t8;

    // 0x1421474c7: sub eax, r9d
    rax = t8;

    // 0x1421474ca: mov r8d, eax
    r8 = t8;

    // 0x1421474cd: and r8d, r12d
    r8 = t11;

    // 0x1421474d0: shl rax, 0x16
    rax = t12;

    // 0x1421474d4: or rax, rcx
    rax = t13;

    // 0x1421474db: mov r12, r10
    r12 = v4412;

    // 0x1421474e5: mov rcx, r15
    rcx = v4362;

    // 0x1421474e8: shr rcx, 0x2b
    rcx = t14;

    // 0x1421474f3: shr r15, 0x2c
    r15 = t15;

    // 0x1421474fc: seta cl
    rcx = t16;

    // 0x142147511: or r11d, ecx
    r11 = t17;

    // 0x142147535: add r12d, r15d
    r12 = t18;

    // 0x142147538: add r12d, r11d
    r12 = t19;

    // 0x14214753b: sub r12d, esi
    r12 = t19;

    // 0x142147548: and rcx, rax
    rcx = t20;

    // 0x14214754b: shl r12, 0x2c
    r12 = t21;

    // 0x14214754f: or rcx, r12
    rcx = t22;

    // 0x14214755c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2844;

    // 0x142147567: sub rax, rcx
    rax = t23;

    // 0x14214756a: mov rdx, rcx
    rdx = v4842;

    // 0x14214757e: add rcx, rax
    rcx = t24;

    // 0x142147588: mov rax, qword ptr [rbp - 0x90]
    rax = v4069;

    // 0x14214758f: mov rax, qword ptr [rax + rbx]
    rax = v3570;

    // 0x142147597: mov rax, qword ptr [rbp - 0x78]
    rax = v4084;

    // 0x14214759b: mov rax, qword ptr [rax + rbx]
    rax = v3570;

    // 0x1421475a6: mov r11, qword ptr [rbp - 0x30]
    r11 = v2877;

    // 0x1421475ae: add rcx, rdx
    rcx = v4876;

    // 0x1421475c9: mov rdx, rsi
    rdx = v4851;

    // 0x1421475de: mov r10, rdx
    r10 = v4960;

    // 0x1421475e5: mov rax, qword ptr [rbp - 0x50]
    rax = v4196;

    // 0x1421475f9: mov rax, qword ptr [rbp - 0x60]
    rax = v4147;

    // 0x1421475fd: or rax, rsi
    rax = v5010;

    // 0x142147600: mov r15, rsi
    r15 = v4988;

    // 0x142147603: imul rdx, rax
    rdx = v5002;

    // 0x14214761b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2818;

    // 0x142147622: lea edx, [rdi + 0x1c]
    rdx = t25;

    // 0x142147625: and edx, 0x3ffffff
    rdx = t26;

    // 0x14214762b: mov rsi, rdi
    rsi = v5045;

    // 0x14214762e: mov r9, rdi
    r9 = v5045;

    // 0x142147631: shr rsi, 0x1a
    rsi = t27;

    // 0x14214763a: setb dil
    rdi = t28;

    // 0x14214763e: add esi, edi
    rsi = t29;

    // 0x142147640: mov r8, rsi
    r8 = v5087;

    // 0x142147643: shl r8, 0x1a
    r8 = t30;

    // 0x142147647: or rdx, r8
    rdx = t31;

    // 0x14214764a: mov r8, r9
    r8 = v5060;

    // 0x14214764d: shr r8, 0x34
    r8 = t32;

    // 0x14214765a: sete r9b
    r9 = t33;

    // 0x14214765e: and r9d, edi
    r9 = t34;

    // 0x142147661: add r9d, r8d
    r9 = t35;

    // 0x14214766e: and rdi, rdx
    rdi = t36;

    // 0x142147671: shl r9, 0x34
    r9 = t37;

    // 0x142147675: or rdi, r9
    rdi = t38;

    // 0x142147678: mov rdx, rbx
    rdx = v4899;

    // 0x14214767b: sub rdx, rdi
    rdx = t39;

    // 0x14214767e: imul rdx, rax
    rdx = v5178;

    // 0x142147685: sub rdi, rbx
    rdi = t40;

    // 0x14214769e: sub rax, rdi
    rax = v5209;

    // 0x1421476b2: mov r10, r15
    r10 = v5019;

    // 0x1421476b5: add rdx, rdi
    rdx = v5217;

    // 0x1421476cb: lea rdi, [rdx + rbp]
    rdi = v2782;

    // 0x142147796: mov r13, qword ptr [rbp - 0x68]
    r13 = v2844;

    // 0x1421477bf: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2989;

    // 0x1421477c3: mov r8, rsi
    r8 = v5671;

    // 0x1421477c6: xor r8, rdi
    r8 = v5669;

    // 0x1421477cd: mov rcx, r8
    rcx = v5682;

    // 0x1421477d4: mov rax, r8
    rax = v5682;

    // 0x1421477db: shr rax, cl
    rax = v5697;

    // 0x1421477e8: mov rbx, rsi
    rbx = v5671;

    // 0x1421477eb: mov r14, rsi
    r14 = v5671;

    // 0x1421477ee: xor rbx, r11
    rbx = v5711;

    // 0x1421477f5: mov rcx, rbx
    rcx = v5724;

    // 0x1421477fc: mov rsi, rbx
    rsi = v5724;

    // 0x14214782e: mov rdi, r14
    rdi = v5715;

    // 0x142147831: xor rdi, rax
    rdi = v5792;

    // 0x142147838: mov rcx, rdi
    rcx = v5803;

    // 0x14214783f: mov r8, rdi
    r8 = v5803;

    // 0x14214786a: mov r8, r14
    r8 = v5715;

    // 0x14214786d: xor r8, rdi
    r8 = v5859;

    // 0x142147874: mov rcx, r8
    rcx = v5870;

    // 0x14214787b: mov rbx, r8
    rbx = v5870;

    // 0x142147882: shr rbx, cl
    rbx = v5885;

    // 0x1421478af: mov r8, r14
    r8 = v5715;

    // 0x1421478b2: xor r8, rax
    r8 = v5942;

    // 0x1421478b9: mov rcx, r8
    rcx = v5953;

    // 0x1421478c0: mov rbx, r8
    rbx = v5953;

    // 0x1421478f1: mov r12, qword ptr [rbp - 0x58]
    r12 = v2976;

    // 0x1421478f5: mov rbx, r12
    rbx = v6021;

    // 0x1421478f8: xor rbx, rax
    rbx = t41;

    // 0x1421478fb: imul rbx, rax
    rbx = t42;

    // 0x1421478ff: mov rcx, rbx
    rcx = v6032;

    // 0x142147902: shr rcx, 0x3c
    rcx = t43;

    // 0x142147906: mov r8, rbx
    r8 = v6032;

    // 0x142147909: shr r8, 0x20
    r8 = t44;

    // 0x14214790d: shr r8, cl
    r8 = t45;

    // 0x142147916: xor r8, rbx
    r8 = t46;

    // 0x142147919: imul r8, rax
    r8 = t47;

    // 0x142147927: mov r11, r12
    r11 = v6021;

    // 0x14214792a: xor r11, rdi
    r11 = t48;

    // 0x14214792d: imul r11, rdi
    r11 = t49;

    // 0x142147931: mov rcx, r11
    rcx = v6094;

    // 0x142147934: shr rcx, 0x3c
    rcx = t50;

    // 0x142147938: mov rax, r11
    rax = v6094;

    // 0x14214793b: shr rax, 0x20
    rax = t51;

    // 0x14214793f: shr rax, cl
    rax = t52;

    // 0x142147942: xor rax, r11
    rax = t53;

    // 0x142147945: imul rax, rdi
    rax = t54;

    // 0x142147949: xor rax, r8
    rax = t55;

    // 0x142147956: mov r11, r12
    r11 = v6021;

    // 0x142147959: xor r11, rdi
    r11 = t56;

    // 0x14214795c: imul r11, rdi
    r11 = t57;

    // 0x142147960: mov rcx, r11
    rcx = v6152;

    // 0x142147963: shr rcx, 0x3c
    rcx = t58;

    // 0x142147967: mov rbx, r11
    rbx = v6152;

    // 0x14214796a: shr rbx, 0x20
    rbx = t59;

    // 0x14214796e: shr rbx, cl
    rbx = t60;

    // 0x14214797b: xor rcx, rax
    rcx = t61;

    // 0x14214797e: xor rbx, r11
    rbx = t62;

    // 0x142147981: imul rbx, rdi
    rbx = t63;

    // 0x142147985: xor rbx, r8
    rbx = t64;

    // 0x142147992: xor r11, rbx
    r11 = t65;

    // 0x142147995: or r11, rcx
    r11 = t66;

    // 0x1421479a2: mov rdi, r12
    rdi = v6021;

    // 0x1421479a5: mov r15, r12
    r15 = v6021;

    // 0x1421479a8: xor rdi, rax
    rdi = t67;

    // 0x1421479ab: imul rdi, rax
    rdi = t68;

    // 0x1421479af: mov rcx, rdi
    rcx = v6237;

    // 0x1421479b2: shr rcx, 0x3c
    rcx = t69;

    // 0x1421479b6: mov rbx, rdi
    rbx = v6237;

    // 0x1421479b9: shr rbx, 0x20
    rbx = t70;

    // 0x1421479bd: shr rbx, cl
    rbx = t71;

    // 0x1421479c0: xor rbx, rdi
    rbx = t72;

    // 0x1421479c3: imul rbx, rax
    rbx = t73;

    // 0x1421479c7: xor rbx, r8
    rbx = t74;

    // 0x1421479d4: xor rax, rbx
    rax = t75;

    // 0x1421479d7: mov rcx, r13
    rcx = v5630;

    // 0x1421479e4: mov r12, r13
    r12 = v5630;

    // 0x1421479e7: mov r13, qword ptr [rbp - 0x10]
    r13 = v4177;

    // 0x1421479fc: sub rdi, rsi
    rdi = v6332;

    // 0x142147a0c: or rax, r11
    rax = t76;

    // 0x142147a0f: sete cl
    rcx = t77;

    // 0x142147a12: mov r14, rcx
    r14 = v6368;

    // 0x142147a1f: mov r11, r15
    r11 = v6228;

    // 0x142147a22: xor r11, rax
    r11 = t78;

    // 0x142147a25: imul r11, rax
    r11 = t79;

    // 0x142147a29: mov rcx, r11
    rcx = v6383;

    // 0x142147a2c: shr rcx, 0x3c
    rcx = t80;

    // 0x142147a30: mov rbx, r11
    rbx = v6383;

    // 0x142147a33: shr rbx, 0x20
    rbx = t81;

    // 0x142147a37: shr rbx, cl
    rbx = t82;

    // 0x142147a3a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5284;

    // 0x142147a49: xor rbx, r11
    rbx = t83;

    // 0x142147a4c: imul rbx, rax
    rbx = t84;

    // 0x142147a50: xor rbx, r8
    rbx = t85;

    // 0x142147a53: add rdi, rsi
    rdi = v6068;

    // 0x142147a56: sub rbx, rdi
    rbx = v6450;

    // 0x142147a63: add rax, rbx
    rax = t86;

    // 0x142147a6a: add rax, rdi
    rax = v6457;

    // 0x142147a77: mov r11, qword ptr [rbp - 0x88]
    r11 = v2931;

    // 0x142147a7e: mov rdx, r11
    rdx = v6497;

    // 0x142147a81: xor rdx, rdi
    rdx = t87;

    // 0x142147a84: imul rdx, rdi
    rdx = t88;

    // 0x142147a88: mov rcx, rdx
    rcx = v6508;

    // 0x142147a8b: shr rcx, 0x3c
    rcx = t89;

    // 0x142147a8f: mov rsi, rdx
    rsi = v6508;

    // 0x142147a92: shr rsi, 0x20
    rsi = t90;

    // 0x142147a96: shr rsi, cl
    rsi = t91;

    // 0x142147a99: xor rsi, rdx
    rsi = t92;

    // 0x142147aa6: mov r9, r11
    r9 = v6497;

    // 0x142147aa9: xor r9, r8
    r9 = t93;

    // 0x142147aac: imul r9, r8
    r9 = t94;

    // 0x142147ab0: mov rcx, r9
    rcx = v6555;

    // 0x142147ab3: shr rcx, 0x3c
    rcx = t95;

    // 0x142147ab7: mov rdx, r9
    rdx = v6555;

    // 0x142147aba: shr rdx, 0x20
    rdx = t96;

    // 0x142147abe: shr rdx, cl
    rdx = t97;

    // 0x142147ac1: imul rsi, rdi
    rsi = t98;

    // 0x142147ac5: xor rdx, r9
    rdx = t99;

    // 0x142147ac8: imul rdx, r8
    rdx = t100;

    // 0x142147acc: xor rsi, rdx
    rsi = t101;

    // 0x142147ad9: mov r8, r11
    r8 = v6497;

    // 0x142147adc: xor r8, rdi
    r8 = t102;

    // 0x142147adf: imul r8, rdi
    r8 = t103;

    // 0x142147ae3: mov rcx, r8
    rcx = v6617;

    // 0x142147ae6: shr rcx, 0x3c
    rcx = t104;

    // 0x142147aea: mov r9, r8
    r9 = v6617;

    // 0x142147aed: shr r9, 0x20
    r9 = t105;

    // 0x142147af1: shr r9, cl
    r9 = t106;

    // 0x142147afe: xor rcx, rsi
    rcx = t107;

    // 0x142147b01: xor r9, r8
    r9 = t108;

    // 0x142147b04: imul r9, rdi
    r9 = t109;

    // 0x142147b08: xor r9, rdx
    r9 = t110;

    // 0x142147b15: xor rdi, r9
    rdi = t111;

    // 0x142147b18: or rdi, rcx
    rdi = t112;

    // 0x142147b25: mov r8, r11
    r8 = v6497;

    // 0x142147b28: xor r8, rsi
    r8 = t113;

    // 0x142147b2b: imul r8, rsi
    r8 = t114;

    // 0x142147b2f: mov rcx, r8
    rcx = v6700;

    // 0x142147b32: shr rcx, 0x3c
    rcx = t115;

    // 0x142147b36: mov r9, r8
    r9 = v6700;

    // 0x142147b39: shr r9, 0x20
    r9 = t116;

    // 0x142147b3d: shr r9, cl
    r9 = t117;

    // 0x142147b40: xor r9, r8
    r9 = t118;

    // 0x142147b43: imul r9, rsi
    r9 = t119;

    // 0x142147b47: xor r9, rdx
    r9 = t120;

    // 0x142147b54: xor rcx, r9
    rcx = t121;

    // 0x142147b5d: mov r8, rax
    r8 = v6487;

    // 0x142147b6d: sub rsi, rax
    rsi = v6775;

    // 0x142147b78: mov r14, r9
    r14 = v6785;

    // 0x142147b7f: or rcx, rdi
    rcx = t122;

    // 0x142147b87: sete cl
    rcx = t123;

    // 0x142147b8d: mov r10, rcx
    r10 = v6815;

    // 0x142147b9e: mov r9, r11
    r9 = v6497;

    // 0x142147ba1: xor r9, rdi
    r9 = t124;

    // 0x142147ba4: imul r9, rdi
    r9 = t125;

    // 0x142147ba8: mov rcx, r9
    rcx = v6846;

    // 0x142147bab: shr rcx, 0x3c
    rcx = t126;

    // 0x142147baf: mov r11, r9
    r11 = v6846;

    // 0x142147bb2: shr r11, 0x20
    r11 = t127;

    // 0x142147bb6: shr r11, cl
    r11 = t128;

    // 0x142147bb9: xor r11, r9
    r11 = t129;

    // 0x142147bbc: imul r11, rdi
    r11 = t130;

    // 0x142147bc0: xor r11, rdx
    r11 = t131;

    // 0x142147bc7: mov rdx, r8
    rdx = v6767;

    // 0x142147bca: sub rdx, rsi
    rdx = v6904;

    // 0x142147bd7: add rdi, r11
    rdi = t132;

    // 0x142147bda: add rdi, rdx
    rdi = v6916;

    // 0x142147be1: add rsi, rdi
    rsi = v6932;

    // 0x142147be4: sub r8, rsi
    r8 = v6767;

    // 0x142147bf1: mov r10, qword ptr [rbp - 0x38]
    r10 = v3620;

    // 0x142147bfc: mov rcx, r10
    rcx = v6963;

    // 0x142147c03: mov r13, r10
    r13 = v6963;

    // 0x142147c17: add rcx, r8
    rcx = v6992;

    // 0x142147c25: sub rdx, rdi
    rdx = v6906;

    // 0x142147c28: mov r15, qword ptr [rbp - 0x98]
    r15 = v3987;

    // 0x142147c2f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2877;

    // 0x142147c43: sub rdx, rcx
    rdx = v7020;

    // 0x142147c53: add rdi, rdx
    rdi = v7064;

    // 0x142147c56: add rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x142147c5d: add rax, rsi
    rax = v7080;

    // 0x142147c60: add rax, rcx
    rax = v7088;

    // 0x142147c74: add rcx, rdi
    rcx = v7106;

    // 0x142147c77: mov rbx, rcx
    rbx = v7118;

    // 0x142147c92: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2805;

    // 0x142147c99: mov rax, r10
    rax = v7156;

    // 0x142147c9c: sub rax, rdx
    rax = t133;

    // 0x142147ca9: add rax, rsi
    rax = t134;

    // 0x142147cac: mov r8, qword ptr [rbp - 0x50]
    r8 = v6314;

    // 0x142147cb0: or r8, r14
    r8 = v6791;

    // 0x142147cb3: or r8, qword ptr [rbp - 0x10]
    r8 = v6421;

    // 0x142147cc5: imul rdi, r10
    rdi = t135;

    // 0x142147cc9: mov r14, r10
    r14 = v7156;

    // 0x142147ccc: add rdx, r8
    rdx = v7148;

    // 0x142147cdb: mov r9, qword ptr [rbp - 0x28]
    r9 = v4903;

    // 0x142147ce2: add rdi, rsi
    rdi = t136;

    // 0x142147ce5: mov r10, qword ptr [rbp - 0x18]
    r10 = v6815;

    // 0x142147ced: sub rsi, rdi
    rsi = v7214;

    // 0x142147cf3: sub rax, r8
    rax = v7170;

    // 0x142147cf6: sub rax, rdi
    rax = v7278;

    // 0x142147cf9: add rdi, rdx
    rdi = v7206;

    // 0x142147d04: sub rax, rsi
    rax = v7286;

    // 0x142147d07: add rdi, rsi
    rdi = v7294;

    // 0x142147d1b: add rcx, rax
    rcx = v7335;

    // 0x142147d1e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x142147d2c: mov eax, r14d
    rax = t137;

    // 0x142147d2f: and eax, 0xeac00dca
    rax = t138;

    // 0x142147d34: add rax, rax
    rax = t139;

    // 0x142147d3c: add rsi, r14
    rsi = t140;

    // 0x142147d3f: mov rdx, rsi
    rdx = v7400;

    // 0x142147d42: sub rdx, rax
    rdx = t141;

    // 0x142147d45: mov rcx, r10
    rcx = v7256;

    // 0x142147d48: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2818;

    // 0x142147d61: add rax, r10
    rax = v7420;

    // 0x142147d6e: mov r8, rsi
    r8 = v7400;

    // 0x142147d71: and r8, r12
    r8 = t142;

    // 0x142147d74: mov r9, r14
    r9 = v7204;

    // 0x142147d77: shr r14, 0x21
    r14 = t143;

    // 0x142147d7b: shr r9, 0x20
    r9 = t144;

    // 0x142147d7f: and r9d, 0x20eacb4c
    r9 = t145;

    // 0x142147d86: shr rsi, 1
    rsi = t146;

    // 0x142147d89: and rdx, r12
    rdx = t147;

    // 0x142147d91: seta bl
    rbx = t148;

    // 0x142147d94: or ebx, r9d
    rbx = t149;

    // 0x142147d9d: adc r14d, 0
    r14 = t150;

    // 0x142147da1: sub r14d, ebx
    r14 = t151;

    // 0x142147da4: add r14d, 0x507565a6
    r14 = t152;

    // 0x142147dab: shl r14, 0x21
    r14 = t153;

    // 0x142147daf: or r14, rdx
    r14 = t154;

    // 0x142147db6: mov rdx, r14
    rdx = v7556;

    // 0x142147db9: sub rdx, r10
    rdx = t155;

    // 0x142147dca: add rdx, rsi
    rdx = v7576;

    // 0x142147dd1: add rax, rdx
    rax = v7432;

    // 0x142147dd4: sub rsi, rdx
    rsi = v7586;

    // 0x142147ddb: add rsi, rax
    rsi = v7602;

    // 0x142147de8: mov r10, qword ptr [rbp - 0x38]
    r10 = v3620;

    // 0x142147dec: mov r9, r10
    r9 = v7632;

    // 0x142147df6: mov rcx, r9
    rcx = v7643;

    // 0x142147dfd: mov r8, r9
    r8 = v7643;

    // 0x142147e1c: mov rcx, r10
    rcx = v7692;

    // 0x142147e23: mov rax, r10
    rax = v7692;

    // 0x142147e58: mov r9, qword ptr [rbp - 0x20]
    r9 = v2879;

    // 0x142147e5c: mov r14, r9
    r14 = v7769;

    // 0x142147e69: mov rdx, r9
    rdx = v7769;

    // 0x142147e6c: mov r11, r9
    r11 = v7769;

    // 0x142147e98: add r8, r9
    r8 = v7769;

    // 0x142147ea2: mov r9, qword ptr [rbp - 0x28]
    r9 = v4903;

    // 0x142147ea6: mov rsi, r9
    rsi = v7874;

    // 0x142147ec1: mov r8, r9
    r8 = v7874;

    // 0x142147ed4: mov r9, qword ptr [rbp - 0x58]
    r9 = v2976;

    // 0x142147ed8: sub r9, r8
    r9 = t156;

    // 0x142147ee3: or r10, r15
    r10 = v7958;

    // 0x142147ef1: mov rsi, r9
    rsi = v7948;

    // 0x142147ef4: imul rsi, r10
    rsi = v7994;

    // 0x142147ef8: add rsi, r8
    rsi = t157;

    // 0x142147f0c: mov r10, qword ptr [rbp - 0x48]
    r10 = v2989;

    // 0x142147f14: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4842;

    // 0x142147f1b: sub r8, rsi
    r8 = t158;

    // 0x142147f1e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6314;

    // 0x142147f26: add r8, rsi
    r8 = v8027;

    // 0x142147f37: sub rsi, r8
    rsi = t159;

    // 0x142147f3f: add rsi, r8
    rsi = v8043;

    // 0x142147f50: sub r10, rsi
    r10 = t160;

    // 0x142147f58: lea r8, [rsi + r10]
    r8 = v8069;

    // 0x142147f5c: neg rsi
    rsi = t160;

    // 0x142147f5f: sub rsi, r10
    rsi = v8097;

    // 0x142147f62: add r9, rsi
    r9 = v8105;

    // 0x142147f6a: add r8, r9
    r8 = v8095;

    // 0x142147f6d: sub rsi, r9
    rsi = v8105;

    // 0x142147f7a: mov r12, qword ptr [rbp - 0x68]
    r12 = v2844;

    // 0x142147fbf: add r9, rsi
    r9 = t161;

    // 0x142147fc7: add r8, r9
    r8 = v8125;

    // 0x142147fe8: add rcx, rsi
    rcx = t162;

    // 0x142147feb: sub rcx, r9
    rcx = v8279;

    // 0x142147ff2: add rcx, r8
    rcx = v8228;

    // 0x142147ffc: mov rax, qword ptr [rbp - 0xe0]
    rax = v3002;

    // 0x142148003: mov rcx, rbx
    rcx = v8037;

    // 0x142148018: add rdx, rax
    rdx = v8318;

    // 0x142148029: imul r11, rax
    r11 = t163;

    // 0x142148055: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6785;

    // 0x142148059: mov rax, rsi
    rax = v8382;

    // 0x14214805c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3054;

    // 0x142148075: imul r8, rcx
    r8 = t164;

    // 0x142148087: add r8, rdi
    r8 = v8405;

    // 0x14214808a: mov r9, qword ptr [rbp - 0x18]
    r9 = v6815;

    // 0x142148096: sub rdi, r8
    rdi = v8411;

    // 0x142148099: mov rax, rdi
    rax = v8440;

    // 0x14214809c: sub rax, rcx
    rax = t165;

    // 0x14214809f: add r10, rax
    r10 = t166;

    // 0x1421480b0: mov r8, rsi
    r8 = v8382;

    // 0x1421480bd: add r14, rax
    r14 = v8474;

    // 0x1421480c0: add r14, qword ptr [rbp - 0x78]
    r14 = t167;

    // 0x1421480c8: sub rax, r14
    rax = v8468;

    // 0x1421480d5: add rsi, rax
    rsi = v8504;

    // 0x1421480db: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8198;

    // 0x1421480df: or rcx, qword ptr [rbp - 0x60]
    rcx = v4147;

    // 0x1421480e3: add r11, rbx
    r11 = v8353;

    // 0x1421480e6: mov rax, qword ptr [rbp - 0x10]
    rax = v6421;

    // 0x1421480ee: or rcx, rax
    rcx = v8524;

    // 0x1421480ff: imul rax, rcx
    rax = v8563;

    // 0x142148110: mov rcx, r8
    rcx = v8472;

    // 0x142148117: sub rax, r13
    rax = v8565;

    // 0x14214812b: sub rax, r15
    rax = v8585;

    // 0x14214813b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7048;

    // 0x142148143: sub rax, r8
    rax = v8607;

    // 0x14214815b: mov rax, rdx
    rax = v8625;

    // 0x14214815e: sub rdi, r10
    rdi = v8440;

    // 0x142148161: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7032;

    // 0x142148178: mov rsi, rdx
    rsi = v8674;

    // 0x14214817b: or rsi, rax
    rsi = v8664;

    // 0x14214817e: mov rax, qword ptr [rbp - 0x48]
    rax = v8332;

    // 0x142148182: add rax, r11
    rax = v8708;

    // 0x142148185: sub rbx, r11
    rbx = v8359;

    // 0x142148188: mov r11, rcx
    r11 = v8579;

    // 0x14214818b: or r11, r9
    r11 = v8423;

    // 0x14214818e: or r11, rsi
    r11 = v8701;

    // 0x142148195: add rbx, rax
    rbx = v8710;

    // 0x142148198: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x1421481b4: mov rax, qword ptr [rbp - 0xf8]
    rax = v3015;

    // 0x1421481bb: sub rax, r10
    rax = t168;

    // 0x1421481c8: add r11, rax
    r11 = t169;

    // 0x1421481d8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7965;

    // 0x1421481dc: imul r11, rcx
    r11 = v8788;

    // 0x1421481e0: add rbx, r11
    rbx = t170;

    // 0x1421481ea: mov rax, qword ptr [rbp - 0xe8]
    rax = v3028;

    // 0x1421481f1: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2805;

    // 0x1421481f8: sub rax, r11
    rax = t171;

    // 0x1421481fb: imul rax, rcx
    rax = v8835;

    // 0x1421481ff: add rax, r11
    rax = t172;

    // 0x142148213: mov r11, qword ptr [rbp - 0x40]
    r11 = v6785;

    // 0x14214821b: mov rax, qword ptr [rbp - 0x100]
    rax = v3041;

    // 0x142148234: add rbx, rax
    rbx = v8874;

    // 0x142148253: add rcx, rax
    rcx = v8902;

    // 0x14214825a: add rbx, rcx
    rbx = v8914;

    // 0x14214825d: sub rax, rcx
    rax = v8902;

    // 0x142148264: add rax, rbx
    rax = v8918;

    // 0x142148267: mov rcx, rdx
    rcx = v8754;

    // 0x142148280: add rax, qword ptr [rbp - 0xb8]
    rax = v3054;

    // 0x142148287: add rax, qword ptr [rbp - 0x28]
    rax = v8965;

    // 0x14214828b: add rax, qword ptr [rbp - 0x60]
    rax = v8973;

    // 0x14214828f: add rdi, rax
    rdi = v8981;

    // 0x142148299: mov rax, qword ptr [rbp - 0xf0]
    rax = v3067;

    // 0x1421482a0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7556;

    // 0x1421482a4: sub rax, rdx
    rax = t173;

    // 0x1421482a7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7965;

    // 0x1421482ab: imul rax, rsi
    rax = v9012;

    // 0x1421482af: add rax, rdx
    rax = t174;

    // 0x1421482b9: mov rax, qword ptr [rbp - 0x108]
    rax = v3080;

    // 0x1421482c0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4918;

    // 0x1421482c7: sub rax, rdx
    rax = t175;

    // 0x1421482ca: imul rax, rsi
    rax = v9049;

    // 0x1421482ce: add rax, rdx
    rax = t176;

    // 0x1421482d8: add r10, qword ptr [rbp - 0xc0]
    r10 = v2792;

    // 0x1421482df: add r10, r14
    r10 = v9080;

    // 0x1421482ef: add rax, qword ptr [rbp - 0x10]
    rax = v9098;

    // 0x1421482fa: mov rdx, rcx
    rdx = v8946;

    // 0x142148307: imul rax, qword ptr [rbp - 0x20]
    rax = v9127;

    // 0x142148310: add rax, r13
    rax = v9133;

    // 0x142148313: add rax, r15
    rax = v9141;

    // 0x142148316: add rax, r8
    rax = v9149;

    // 0x142148319: add rax, r12
    rax = v9157;

    // 0x14214831c: mov rcx, rax
    rcx = v9165;

    // 0x142148333: mov r12, rdx
    r12 = v9125;

    // 0x14214833d: pop rbp
    rbp = v2057;

    // 0x14046b0ba: mov rsp, r12
    rsp = v9193;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7347;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7622;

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
    r9 = v8000;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8299;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8746;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8812;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8847;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8938;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8989;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9026;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9061;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046b0ca: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee77 = t184;
    *(uint8_t*)0x7fff001fee76 = t185;
    *(uint8_t*)0x7fff001fee75 = t186;
    *(uint8_t*)0x7fff001fee74 = t187;
    *(uint8_t*)0x7fff001fee73 = t188;
    *(uint8_t*)0x7fff001fee72 = t189;
    *(uint8_t*)0x7fff001fee71 = t190;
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
    *(uint8_t*)0x7fff001fee97 = t191;
    *(uint8_t*)0x7fff001fee96 = t192;
    *(uint8_t*)0x7fff001fee95 = t193;
    *(uint8_t*)0x7fff001fee94 = t194;
    *(uint8_t*)0x7fff001fee93 = t195;
    *(uint8_t*)0x7fff001fee92 = t196;
    *(uint8_t*)0x7fff001fee91 = t197;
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
    *(uint8_t*)0x7fff001feecf = t198;
    *(uint8_t*)0x7fff001feece = t199;
    *(uint8_t*)0x7fff001feecd = t200;
    *(uint8_t*)0x7fff001feecc = t201;
    *(uint8_t*)0x7fff001feecb = t202;
    *(uint8_t*)0x7fff001feeca = t203;
    *(uint8_t*)0x7fff001feec9 = t204;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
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
    *(uint8_t*)0x7fff001fef2f = t212;
    *(uint8_t*)0x7fff001fef2e = t213;
    *(uint8_t*)0x7fff001fef2d = t214;
    *(uint8_t*)0x7fff001fef2c = t215;
    *(uint8_t*)0x7fff001fef2b = t216;
    *(uint8_t*)0x7fff001fef2a = t217;
    *(uint8_t*)0x7fff001fef29 = t218;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t219;
    *(uint8_t*)0x7fff001fef3e = t220;
    *(uint8_t*)0x7fff001fef3d = t221;
    *(uint8_t*)0x7fff001fef3c = t222;
    *(uint8_t*)0x7fff001fef3b = t223;
    *(uint8_t*)0x7fff001fef3a = t224;
    *(uint8_t*)0x7fff001fef39 = t225;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t226;
    *(uint8_t*)0x7fff001fef46 = t227;
    *(uint8_t*)0x7fff001fef45 = t228;
    *(uint8_t*)0x7fff001fef44 = t229;
    *(uint8_t*)0x7fff001fef43 = t230;
    *(uint8_t*)0x7fff001fef42 = t231;
    *(uint8_t*)0x7fff001fef41 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t240;
    *(uint8_t*)0x7fff001fef96 = t241;
    *(uint8_t*)0x7fff001fef95 = t242;
    *(uint8_t*)0x7fff001fef94 = t243;
    *(uint8_t*)0x7fff001fef93 = t244;
    *(uint8_t*)0x7fff001fef92 = t245;
    *(uint8_t*)0x7fff001fef91 = t246;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t247;
    *(uint8_t*)0x7fff001fef9e = t248;
    *(uint8_t*)0x7fff001fef9d = t249;
    *(uint8_t*)0x7fff001fef9c = t250;
    *(uint8_t*)0x7fff001fef9b = t251;
    *(uint8_t*)0x7fff001fef9a = t252;
    *(uint8_t*)0x7fff001fef99 = t253;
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
    *(uint8_t*)0x7fff001fefb7 = t254;
    *(uint8_t*)0x7fff001fefb6 = t255;
    *(uint8_t*)0x7fff001fefb5 = t256;
    *(uint8_t*)0x7fff001fefb4 = t257;
    *(uint8_t*)0x7fff001fefb3 = t258;
    *(uint8_t*)0x7fff001fefb2 = t259;
    *(uint8_t*)0x7fff001fefb1 = t260;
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

    // 0x14049e9d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427e709f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427e70b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142146ecd: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142146edc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x2;
    *(uint8_t*)0x7fff001fed76 = 0xc6;
    *(uint8_t*)0x7fff001fed75 = 0x54;
    *(uint8_t*)0x7fff001fed74 = 0xeb;
    *(uint8_t*)0x7fff001fed73 = 0xc5;
    *(uint8_t*)0x7fff001fed72 = 0x7f;
    *(uint8_t*)0x7fff001fed71 = 0xec;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x142146ee8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t261;
    *(uint8_t*)0x7fff001fed86 = t262;
    *(uint8_t*)0x7fff001fed85 = t263;
    *(uint8_t*)0x7fff001fed84 = t264;
    *(uint8_t*)0x7fff001fed83 = t265;
    *(uint8_t*)0x7fff001fed82 = t266;
    *(uint8_t*)0x7fff001fed81 = t267;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x142146ef4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t268;
    *(uint8_t*)0x7fff001fed96 = t269;
    *(uint8_t*)0x7fff001fed95 = t270;
    *(uint8_t*)0x7fff001fed94 = t271;
    *(uint8_t*)0x7fff001fed93 = t272;
    *(uint8_t*)0x7fff001fed92 = t273;
    *(uint8_t*)0x7fff001fed91 = t274;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x142146f00: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x142146f16: cmp r14, rax
    *(bytes<0>*)<sym> = 0x15145b08e98eb299;

    // 0x142146f19: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142146f2a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x15145b08e98eb29a;

    // 0x142146f39: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2879;

    // 0x142146f6c: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t275;
    *(uint8_t*)0x7fff001fedae = t276;
    *(uint8_t*)0x7fff001fedad = t277;
    *(uint8_t*)0x7fff001fedac = t278;
    *(uint8_t*)0x7fff001fedab = t279;
    *(uint8_t*)0x7fff001fedaa = t280;
    *(uint8_t*)0x7fff001feda9 = t281;
    *(uint64_t*)0x7fff001feda8 = v2931;

    // 0x142146f88: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t282;
    *(uint8_t*)0x7fff001fee0e = t283;
    *(uint8_t*)0x7fff001fee0d = t284;
    *(uint8_t*)0x7fff001fee0c = t285;
    *(uint8_t*)0x7fff001fee0b = t286;
    *(uint8_t*)0x7fff001fee0a = t287;
    *(uint8_t*)0x7fff001fee09 = t288;
    *(uint64_t*)0x7fff001fee08 = v2950;

    // 0x142146f94: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2963;

    // 0x142146fa0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t289;
    *(uint8_t*)0x7fff001fedde = t290;
    *(uint8_t*)0x7fff001feddd = t291;
    *(uint8_t*)0x7fff001feddc = t292;
    *(uint8_t*)0x7fff001feddb = t293;
    *(uint8_t*)0x7fff001fedda = t294;
    *(uint8_t*)0x7fff001fedd9 = t295;
    *(uint64_t*)0x7fff001fedd8 = v2976;

    // 0x142146fac: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2989;

    // 0x142146fb8: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t296;
    *(uint8_t*)0x7fff001fed56 = t297;
    *(uint8_t*)0x7fff001fed55 = t298;
    *(uint8_t*)0x7fff001fed54 = t299;
    *(uint8_t*)0x7fff001fed53 = t300;
    *(uint8_t*)0x7fff001fed52 = t301;
    *(uint8_t*)0x7fff001fed51 = t302;
    *(uint64_t*)0x7fff001fed50 = v3002;

    // 0x142146fc7: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t303;
    *(uint8_t*)0x7fff001fed3e = t304;
    *(uint8_t*)0x7fff001fed3d = t305;
    *(uint8_t*)0x7fff001fed3c = t306;
    *(uint8_t*)0x7fff001fed3b = t307;
    *(uint8_t*)0x7fff001fed3a = t308;
    *(uint8_t*)0x7fff001fed39 = t309;
    *(uint64_t*)0x7fff001fed38 = v3015;

    // 0x142146fd6: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t310;
    *(uint8_t*)0x7fff001fed4e = t311;
    *(uint8_t*)0x7fff001fed4d = t312;
    *(uint8_t*)0x7fff001fed4c = t313;
    *(uint8_t*)0x7fff001fed4b = t314;
    *(uint8_t*)0x7fff001fed4a = t315;
    *(uint8_t*)0x7fff001fed49 = t316;
    *(uint64_t*)0x7fff001fed48 = v3028;

    // 0x142146fe5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3041;

    // 0x142146ff4: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t317;
    *(uint8_t*)0x7fff001fed7e = t318;
    *(uint8_t*)0x7fff001fed7d = t319;
    *(uint8_t*)0x7fff001fed7c = t320;
    *(uint8_t*)0x7fff001fed7b = t321;
    *(uint8_t*)0x7fff001fed7a = t322;
    *(uint8_t*)0x7fff001fed79 = t323;
    *(uint64_t*)0x7fff001fed78 = v3054;

    // 0x142147003: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t324;
    *(uint8_t*)0x7fff001fed46 = t325;
    *(uint8_t*)0x7fff001fed45 = t326;
    *(uint8_t*)0x7fff001fed44 = t327;
    *(uint8_t*)0x7fff001fed43 = t328;
    *(uint8_t*)0x7fff001fed42 = t329;
    *(uint8_t*)0x7fff001fed41 = t330;
    *(uint64_t*)0x7fff001fed40 = v3067;

    // 0x142147012: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t331;
    *(uint8_t*)0x7fff001fed2e = t332;
    *(uint8_t*)0x7fff001fed2d = t333;
    *(uint8_t*)0x7fff001fed2c = t334;
    *(uint8_t*)0x7fff001fed2b = t335;
    *(uint8_t*)0x7fff001fed2a = t336;
    *(uint8_t*)0x7fff001fed29 = t337;
    *(uint64_t*)0x7fff001fed28 = v3080;

    // 0x142147019: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001fed67 = t303;
    *(uint8_t*)0x7fff001fed66 = t304;
    *(uint8_t*)0x7fff001fed65 = t305;
    *(uint8_t*)0x7fff001fed64 = t306;
    *(uint8_t*)0x7fff001fed63 = t307;
    *(uint8_t*)0x7fff001fed62 = t308;
    *(uint8_t*)0x7fff001fed61 = t309;
    *(uint64_t*)0x7fff001fed60 = v3015;

    // 0x14214703e: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001fed67 = t275;
    *(uint8_t*)0x7fff001fed66 = t276;
    *(uint8_t*)0x7fff001fed65 = t277;
    *(uint8_t*)0x7fff001fed64 = t278;
    *(uint8_t*)0x7fff001fed63 = t279;
    *(uint8_t*)0x7fff001fed62 = t280;
    *(uint8_t*)0x7fff001fed61 = t281;
    *(uint64_t*)0x7fff001fed60 = v2931;

    // 0x142147063: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001fed67 = t296;
    *(uint8_t*)0x7fff001fed66 = t297;
    *(uint8_t*)0x7fff001fed65 = t298;
    *(uint8_t*)0x7fff001fed64 = t299;
    *(uint8_t*)0x7fff001fed63 = t300;
    *(uint8_t*)0x7fff001fed62 = t301;
    *(uint8_t*)0x7fff001fed61 = t302;
    *(uint64_t*)0x7fff001fed60 = v3002;

    // 0x14214708c: mov qword ptr [rcx + r13], rax
    *(uint64_t*)0x7fff001fed60 = v3219;

    // 0x1421470b1: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7fff001fed67 = t282;
    *(uint8_t*)0x7fff001fed66 = t283;
    *(uint8_t*)0x7fff001fed65 = t284;
    *(uint8_t*)0x7fff001fed64 = t285;
    *(uint8_t*)0x7fff001fed63 = t286;
    *(uint8_t*)0x7fff001fed62 = t287;
    *(uint8_t*)0x7fff001fed61 = t288;
    *(uint64_t*)0x7fff001fed60 = v2950;

    // 0x1421470d6: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001fed67 = t324;
    *(uint8_t*)0x7fff001fed66 = t325;
    *(uint8_t*)0x7fff001fed65 = t326;
    *(uint8_t*)0x7fff001fed64 = t327;
    *(uint8_t*)0x7fff001fed63 = t328;
    *(uint8_t*)0x7fff001fed62 = t329;
    *(uint8_t*)0x7fff001fed61 = t330;
    *(uint64_t*)0x7fff001fed60 = v3067;

    // 0x1421470fb: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001fed67 = t310;
    *(uint8_t*)0x7fff001fed66 = t311;
    *(uint8_t*)0x7fff001fed65 = t312;
    *(uint8_t*)0x7fff001fed64 = t313;
    *(uint8_t*)0x7fff001fed63 = t314;
    *(uint8_t*)0x7fff001fed62 = t315;
    *(uint8_t*)0x7fff001fed61 = t316;
    *(uint64_t*)0x7fff001fed60 = v3028;

    // 0x142147120: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001fed67 = t317;
    *(uint8_t*)0x7fff001fed66 = t318;
    *(uint8_t*)0x7fff001fed65 = t319;
    *(uint8_t*)0x7fff001fed64 = t320;
    *(uint8_t*)0x7fff001fed63 = t321;
    *(uint8_t*)0x7fff001fed62 = t322;
    *(uint8_t*)0x7fff001fed61 = t323;
    *(uint64_t*)0x7fff001fed60 = v3054;

    // 0x142147134: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2919;

    // 0x142147149: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14214718a: mov qword ptr [rcx + r13], rdx
    *(uint64_t*)0x7fff001fed60 = v3491;

    // 0x1421471a8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3520;

    // 0x1421471c1: mov qword ptr [rsi + r13], rax
    *(uint8_t*)0x7fff001fed67 = 0x71;
    *(uint8_t*)0x7fff001fed66 = 0xd2;
    *(uint8_t*)0x7fff001fed65 = 0xb5;
    *(uint8_t*)0x7fff001fed64 = 0x67;
    *(uint64_t*)0x7fff001fed60 = v3570;

    // 0x14214728d: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3620;

    // 0x1421472b3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3710;

    // 0x142147303: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7199f96b91b676e8;

    // 0x142147365: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3987;

    // 0x142147373: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4069;

    // 0x14214737e: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4084;

    // 0x142147382: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2877;

    // 0x142147390: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x8;
    *(uint8_t*)0x7fff001fedce = 0xd4;
    *(uint8_t*)0x7fff001fedcd = 0x6a;
    *(uint8_t*)0x7fff001fedcc = 0x9c;
    *(uint8_t*)0x7fff001fedcb = 0xad;
    *(uint8_t*)0x7fff001fedca = 0xa0;
    *(uint8_t*)0x7fff001fedc9 = 0x3a;
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x1421473a3: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xc19e7b682ed524bb;

    // 0x1421473aa: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4147;

    // 0x1421473ba: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xc19e7b682ed524bc;

    // 0x1421473c4: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4177;

    // 0x1421473d6: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4196;

    // 0x142147434: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x142147445: mov ebx, r15d
    *(bytes<0>*)<sym> = t338;

    // 0x142147448: and ebx, r12d
    *(bytes<0>*)<sym> = t339;

    // 0x142147477: lea ecx, [r10 + r15]
    *(bytes<0>*)<sym> = t338;

    // 0x142147490: and r8d, r12d
    *(bytes<0>*)<sym> = t340;

    // 0x142147493: and ecx, r12d
    *(bytes<0>*)<sym> = t340;

    // 0x1421474a4: lea eax, [rsi + r13]
    *(bytes<0>*)<sym> = t341;

    // 0x1421474a8: and r13d, r12d
    *(bytes<0>*)<sym> = t342;

    // 0x1421474ad: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421474b7: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421474c2: and ebx, r12d
    *(bytes<0>*)<sym> = t343;

    // 0x1421474cd: and r8d, r12d
    *(bytes<0>*)<sym> = t343;

    // 0x1421474f9: cmp r13d, ebx
    *(bytes<0>*)<sym> = t344;

    // 0x142147504: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142147511: or r11d, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x142147516: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142147523: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142147535: add r12d, r15d
    *(bytes<0>*)<sym> = t346;

    // 0x142147538: add r12d, r11d
    *(bytes<0>*)<sym> = t347;

    // 0x14214756d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t348;
    *(uint8_t*)0x7fff001fed5e = t349;
    *(uint8_t*)0x7fff001fed5d = t350;
    *(uint8_t*)0x7fff001fed5c = t351;
    *(uint8_t*)0x7fff001fed5b = t352;
    *(uint8_t*)0x7fff001fed5a = t353;
    *(uint8_t*)0x7fff001fed59 = t354;
    *(uint64_t*)0x7fff001fed58 = v4842;

    // 0x142147593: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4903;

    // 0x14214759f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x71;
    *(uint8_t*)0x7fff001feda6 = 0xd2;
    *(uint8_t*)0x7fff001feda5 = 0xb5;
    *(uint8_t*)0x7fff001feda4 = 0x67;
    *(uint8_t*)0x7fff001feda3 = 0x52;
    *(uint8_t*)0x7fff001feda2 = 0x61;
    *(uint8_t*)0x7fff001feda1 = 0x2b;
    *(uint64_t*)0x7fff001feda0 = v4918;

    // 0x1421475bb: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001ff00f = t355;
    *(uint8_t*)0x7fff001ff00e = t356;
    *(uint8_t*)0x7fff001ff00d = t357;
    *(uint8_t*)0x7fff001ff00c = t358;
    *(uint8_t*)0x7fff001ff00b = t359;
    *(uint8_t*)0x7fff001ff00a = t360;
    *(uint8_t*)0x7fff001ff009 = t361;
    *(uint64_t*)0x7fff001ff008 = v4937;

    // 0x1421475db: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x77481ec578f81ee0;

    // 0x142147622: lea edx, [rdi + 0x1c]
    *(bytes<0>*)<sym> = t362;

    // 0x142147625: and edx, 0x3ffffff
    *(bytes<0>*)<sym> = t363;

    // 0x142147637: cmp edx, 0x1c
    *(bytes<0>*)<sym> = t364;

    // 0x14214763e: add esi, edi
    *(bytes<0>*)<sym> = t365;

    // 0x142147654: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t366;

    // 0x14214765e: and r9d, edi
    *(bytes<0>*)<sym> = t367;

    // 0x142147661: add r9d, r8d
    *(bytes<0>*)<sym> = t368;

    // 0x1421476d6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5284;

    // 0x142147710: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x1424;

    // 0x14214771b: cmp r15w, ax
    *(bytes<0>*)<sym> = 0xe848;

    // 0x142147742: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xf67b;

    // 0x14214774d: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x985;

    // 0x14214775e: cmp di, ax
    *(bytes<0>*)<sym> = 0xecf7;

    // 0x14214776a: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x2cf7;

    // 0x1421478e0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x13cf015433e922fb;

    // 0x1421479df: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x2a;

    // 0x1421479ee: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6314;

    // 0x142147a3e: mov dword ptr [rdx + rcx], r9d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142147a45: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6421;

    // 0x142147b7b: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6785;

    // 0x142147b90: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6815;

    // 0x142147bc3: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t369;
    *(uint8_t*)0x7fff001fedbe = t370;
    *(uint8_t*)0x7fff001fedbd = t371;
    *(uint8_t*)0x7fff001fedbc = t372;
    *(uint8_t*)0x7fff001fedbb = t373;
    *(uint8_t*)0x7fff001fedba = t374;
    *(uint8_t*)0x7fff001fedb9 = t375;
    *(uint64_t*)0x7fff001fedb8 = v6886;

    // 0x142147c7a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x6c;
    *(uint8_t*)0x7fff001fedae = 0x8c;
    *(uint8_t*)0x7fff001fedad = 0xe5;
    *(uint8_t*)0x7fff001fedac = 0x9c;
    *(uint8_t*)0x7fff001fedab = 0x24;
    *(uint8_t*)0x7fff001fedaa = 0x37;
    *(uint8_t*)0x7fff001feda9 = 0xc;
    *(uint64_t*)0x7fff001feda8 = v7118;

    // 0x142147cfc: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7048;

    // 0x142147d25: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = 0x6c;
    *(uint8_t*)0x7fff001fee46 = 0x8c;
    *(uint8_t*)0x7fff001fee45 = 0xe5;
    *(uint8_t*)0x7fff001fee44 = 0x9c;
    *(uint8_t*)0x7fff001fee43 = 0x24;
    *(uint8_t*)0x7fff001fee42 = 0x37;
    *(uint8_t*)0x7fff001fee41 = 0xc;
    *(uint64_t*)0x7fff001fee40 = v7126;

    // 0x142147d28: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x33;
    *(uint8_t*)0x7fff001fee49 = 0x75;
    *(uint64_t*)0x7fff001fee48 = v7347;

    // 0x142147d2c: mov eax, r14d
    *(bytes<0>*)<sym> = t376;

    // 0x142147d2f: and eax, 0xeac00dca
    *(bytes<0>*)<sym> = t377;

    // 0x142147d7f: and r9d, 0x20eacb4c
    *(bytes<0>*)<sym> = t378;

    // 0x142147d8e: cmp rdx, r8
    *(bytes<0>*)<sym> = t379;

    // 0x142147d94: or ebx, r9d
    *(bytes<0>*)<sym> = t380;

    // 0x142147d97: cmp esi, 0x756006e5
    *(bytes<0>*)<sym> = t381;

    // 0x142147d9d: adc r14d, 0
    *(bytes<0>*)<sym> = t382;

    // 0x142147da1: sub r14d, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x142147da4: add r14d, 0x507565a6
    *(bytes<0>*)<sym> = t384;

    // 0x142147db2: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t385;
    *(uint8_t*)0x7fff001fedb6 = t386;
    *(uint8_t*)0x7fff001fedb5 = t387;
    *(uint8_t*)0x7fff001fedb4 = t388;
    *(uint8_t*)0x7fff001fedb3 = t389;
    *(uint8_t*)0x7fff001fedb2 = t390;
    *(uint8_t*)0x7fff001fedb1 = t391;
    *(uint64_t*)0x7fff001fedb0 = v7556;

    // 0x142147e07: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t392;
    *(uint8_t*)0x7fff001fee76 = t393;
    *(uint8_t*)0x7fff001fee75 = t394;
    *(uint8_t*)0x7fff001fee74 = t395;
    *(uint8_t*)0x7fff001fee73 = t396;
    *(uint8_t*)0x7fff001fee72 = t397;
    *(uint8_t*)0x7fff001fee71 = t398;
    *(uint64_t*)0x7fff001fee70 = v7622;

    // 0x142147e77: cmp r8, r14
    *(bytes<0>*)<sym> = 0xffffffff755db45c;

    // 0x142147e9b: mov qword ptr [rdi + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7855;

    // 0x142147ee6: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7965;

    // 0x142147eea: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7032;

    // 0x142147efb: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t399;
    *(uint8_t*)0x7fff001fef2e = t400;
    *(uint8_t*)0x7fff001fef2d = t401;
    *(uint8_t*)0x7fff001fef2c = t402;
    *(uint8_t*)0x7fff001fef2b = t403;
    *(uint8_t*)0x7fff001fef2a = t404;
    *(uint8_t*)0x7fff001fef29 = t405;
    *(uint64_t*)0x7fff001fef28 = v8000;

    // 0x142147fbb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8198;

    // 0x142147fce: cmp r11, r14
    *(bytes<0>*)<sym> = 0x935daa4c;

    // 0x142147ff5: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t406;
    *(uint8_t*)0x7fff001fef36 = t407;
    *(uint8_t*)0x7fff001fef35 = t408;
    *(uint8_t*)0x7fff001fef34 = t409;
    *(uint8_t*)0x7fff001fef33 = t410;
    *(uint8_t*)0x7fff001fef32 = t411;
    *(uint8_t*)0x7fff001fef31 = t412;
    *(uint64_t*)0x7fff001fef30 = v8299;

    // 0x14214801b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t413;
    *(uint8_t*)0x7fff001fedee = t414;
    *(uint8_t*)0x7fff001feded = t415;
    *(uint8_t*)0x7fff001fedec = t416;
    *(uint8_t*)0x7fff001fedeb = t417;
    *(uint8_t*)0x7fff001fedea = t418;
    *(uint8_t*)0x7fff001fede9 = t419;
    *(uint64_t*)0x7fff001fede8 = v8332;

    // 0x142148067: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8388;

    // 0x142148092: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8425;

    // 0x1421480f1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8545;

    // 0x142148157: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8649;

    // 0x142148170: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8680;

    // 0x14214819f: mov qword ptr [rdx + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t420;
    *(uint8_t*)0x7fff001fef3e = t421;
    *(uint8_t*)0x7fff001fef3d = t422;
    *(uint8_t*)0x7fff001fef3c = t423;
    *(uint8_t*)0x7fff001fef3b = t424;
    *(uint8_t*)0x7fff001fef3a = t425;
    *(uint8_t*)0x7fff001fef39 = t426;
    *(uint64_t*)0x7fff001fef38 = v8746;

    // 0x1421481e3: mov qword ptr [rdx + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t427;
    *(uint8_t*)0x7fff001fef46 = t428;
    *(uint8_t*)0x7fff001fef45 = t429;
    *(uint8_t*)0x7fff001fef44 = t430;
    *(uint8_t*)0x7fff001fef43 = t431;
    *(uint8_t*)0x7fff001fef42 = t432;
    *(uint8_t*)0x7fff001fef41 = t433;
    *(uint64_t*)0x7fff001fef40 = v8812;

    // 0x142148202: mov qword ptr [rdx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
    *(uint64_t*)0x7fff001fef60 = v8847;

    // 0x14214826a: mov qword ptr [rdx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8938;

    // 0x142148292: mov qword ptr [rdx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t441;
    *(uint8_t*)0x7fff001fef96 = t442;
    *(uint8_t*)0x7fff001fef95 = t443;
    *(uint8_t*)0x7fff001fef94 = t444;
    *(uint8_t*)0x7fff001fef93 = t445;
    *(uint8_t*)0x7fff001fef92 = t446;
    *(uint8_t*)0x7fff001fef91 = t447;
    *(uint64_t*)0x7fff001fef90 = v8989;

    // 0x1421482b2: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t448;
    *(uint8_t*)0x7fff001fef9e = t449;
    *(uint8_t*)0x7fff001fef9d = t450;
    *(uint8_t*)0x7fff001fef9c = t451;
    *(uint8_t*)0x7fff001fef9b = t452;
    *(uint8_t*)0x7fff001fef9a = t453;
    *(uint8_t*)0x7fff001fef99 = t454;
    *(uint64_t*)0x7fff001fef98 = v9026;

    // 0x1421482d1: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
    *(uint64_t*)0x7fff001fefb0 = v9061;

    // 0x1421482f3: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc7;
    *(uint8_t*)0x7fff001fefde = 0x63;
    *(uint8_t*)0x7fff001fefdd = 0xaa;
    *(uint8_t*)0x7fff001fefdc = 0x8f;
    *(uint8_t*)0x7fff001fefdb = 0x5f;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0x7a;
    *(uint64_t*)0x7fff001fefd8 = v9106;

    // 0x14046b0bd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x14046b0c2;

    // 0x14046b0ca: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x14046b0ce;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;
```
