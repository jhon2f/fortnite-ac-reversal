# Devirtualized pseudocode — chain driver_1403c8af9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c8af9` |
| seed | `0x9be1d61191ee6e9e` |
| insns_emulated | `3612` |
| expected_insns | `1115` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1102 |
| raw mem_writes | 5942 |
| stmts after lifting | 2332 |
| constant-only writes before fold | 1333 |
| constant-only writes after fold  | 1333 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 706 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258d0
```

## CSE common sub-expressions

```
    t1 = (v3240 - v3052)
    t2 = (v3244 - v3233)
    t3 = (v3260 + v3252)
    t4 = (v3233 + v3052)
    t5 = (v3586 - v2792)
    t6 = (v3607 - v3559)
    t7 = (v3578 + v3609)
    t8 = (v3763 - v3052)
    t9 = (v3765 - v3775)
   t10 = (v3790 + v3782)
   t11 = (v3588 - v4020)
   t12 = (v3753 + v4027)
   t13 = (v3775 + v4027)
   t14 = (v4158 + v4150)
   t15 = (v4160 + v4168)
   t16 = (v4195 + v4027)
   t17 = (v4232 + v4224)
   t18 = (v4968 ^ v4964)
   t19 = (v4970 * v4964)
   t20 = (v4981 >> 0x3c)
   t21 = (v4990 >> 0x20)
   t22 = (v4992 >> (zext<64>(extract<7:0>(v4983)) & 0x3f))
   t23 = (v4999 ^ v4977)
   t24 = (v5026 * v4964)
   t25 = (v5039 ^ v5037)
   t26 = (v5041 * v5037)
   t27 = (v5052 >> 0x3c)
   t28 = (v5061 >> 0x20)
   t29 = (v5063 >> (zext<64>(extract<7:0>(v5054)) & 0x3f))
   t30 = (v5070 ^ v5048)
   t31 = (v5077 * v5037)
   t32 = (v5084 ^ v5033)
   t33 = (v5095 ^ v5088)
   t34 = (v5106 ^ v5104)
   t35 = (v5108 * v5104)
   t36 = (v5119 >> 0x3c)
   t37 = (v5128 >> 0x20)
   t38 = (v5130 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
   t39 = (v5137 ^ v5115)
   t40 = (v5144 * v5104)
   t41 = (v5151 ^ v5033)
   t42 = (v5162 ^ v5155)
   t43 = (v5164 | v5097)
   t44 = concat(extract<63:8>(v5097), ((v5218 == 1) ? 0x1 : 0x0))
   t45 = concat(extract<63:8>(v5097), 0x0)
   t46 = (v5242 ^ v5240)
   t47 = (v5244 * v5240)
   t48 = (v5255 >> 0x3c)
   t49 = (v5264 >> 0x20)
   t50 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
   t51 = (v5273 ^ v5251)
   t52 = (v5280 * v5240)
   t53 = (v5287 ^ v5033)
   t54 = (v5298 ^ v5291)
   t55 = concat(0x0, ((v5305 == 1) ? 0x1 : 0x0))
   t56 = (v5346 ^ v5344)
   t57 = (v5348 * v5344)
   t58 = (v5359 >> 0x3c)
   t59 = (v5368 >> 0x20)
   t60 = (v5370 >> (zext<64>(extract<7:0>(v5361)) & 0x3f))
   t61 = (v5377 ^ v5355)
   t62 = (v5384 * v5344)
   t63 = (v5391 ^ v5033)
   t64 = (v5418 + v5410)
   t65 = (v5882 ^ v5878)
   t66 = (v5884 * v5878)
   t67 = (v5895 >> 0x3c)
   t68 = (v5904 >> 0x20)
   t69 = (v5906 >> (zext<64>(extract<7:0>(v5897)) & 0x3f))
   t70 = (v5913 ^ v5891)
   t71 = (v5930 * v5878)
   t72 = (v5943 ^ v5941)
   t73 = (v5945 * v5941)
   t74 = (v5956 >> 0x3c)
   t75 = (v5965 >> 0x20)
   t76 = (v5967 >> (zext<64>(extract<7:0>(v5958)) & 0x3f))
   t77 = (v5974 ^ v5952)
   t78 = (v5981 * v5941)
   t79 = (v5937 ^ v5988)
   t80 = (v6001 ^ v5999)
   t81 = (v6003 * v5999)
   t82 = (v6014 >> 0x3c)
   t83 = (v6023 >> 0x20)
   t84 = (v6025 >> (zext<64>(extract<7:0>(v6016)) & 0x3f))
   t85 = (v6039 ^ v5992)
   t86 = (v6032 ^ v6010)
   t87 = (v6048 * v5999)
   t88 = (v6055 ^ v5988)
   t89 = (v6066 ^ v6059)
   t90 = (v6068 | v6041)
   t91 = (v6084 ^ v6082)
   t92 = (v6086 * v6082)
   t93 = (v6097 >> 0x3c)
   t94 = (v6106 >> 0x20)
   t95 = (v6108 >> (zext<64>(extract<7:0>(v6099)) & 0x3f))
   t96 = (v6115 ^ v6093)
   t97 = (v6122 * v6082)
   t98 = (v6129 ^ v5988)
   t99 = (v6140 ^ v6133)
  t100 = (v6142 | v6075)
  t101 = concat(0x0, ((v6237 == 1) ? 0x1 : 0x0))
  t102 = (v5880 ^ v5558)
  t103 = (v6241 * v5558)
  t104 = (v6252 >> 0x3c)
  t105 = (v6261 >> 0x20)
  t106 = (v6263 >> (zext<64>(extract<7:0>(v6254)) & 0x3f))
  t107 = (v6270 ^ v6248)
  t108 = (v6284 * v5558)
  t109 = (v6291 ^ v5988)
  t110 = (v6334 + v6326)
  t111 = (v6740 - v6738)
  t112 = -(v6738)
  t113 = (v6869 * v6871)
  t114 = (v6877 * v6871)
  t115 = (v7065 & v7067)
  t116 = (v7055 & v7067)
  t117 = (v7092 >> 0x21)
  t118 = zext<?>(v7103)
  t119 = zext<?>(v7119)
  t120 = zext<?>(v7145)
  t121 = (v7146 << 0x21)
  t122 = (v7168 - v7161)
  t123 = (v7272 | v5213)
  t124 = concat(extract<63:8>(v7307), ((v7279 == 0) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v7307), (((v7279 == 0) ? 0x1 : 0x0) | 0x1))
  t126 = concat(0x0, (0xb3 & (((v7279 == 0) ? 0x1 : 0x0) | 0x1)))
  t127 = zext<?>(v7370)
  t128 = (v7380 * v7373)
  t129 = (v7386 + v7382)
  t130 = (v7388 * v3453)
  t131 = (v7483 + v3479)
  t132 = (v7504 + v7500)
  t133 = (v7732 * v7734)
  t134 = (v7734 & 0xffffffffffffff00)
  t135 = (v7772 | v7757)
  t136 = (v7781 + v7789)
  t137 = (v7799 * v7774)
  t138 = (v8645 * v8643)
  t139 = (v8651 >> 0x20)
  t140 = (v8660 >> 0x3c)
  t141 = (v8653 >> (zext<64>(extract<7:0>(v8662)) & 0x3f))
  t142 = (v8669 ^ v8647)
  t143 = (v8678 * v8643)
  t144 = (v8685 ^ v8639)
  t145 = (v8710 * v8689)
  t146 = -(v8712)
  t147 = (v8728 * v8689)
  t148 = (v8734 ^ v8639)
  t149 = (v8736 ^ v8730)
  t150 = (v8750 * v8689)
  t151 = (v8756 - v8752)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v3375)
  t237 = extract<55:48>(v3375)
  t238 = extract<47:40>(v3375)
  t239 = extract<39:32>(v3375)
  t240 = extract<31:24>(v3375)
  t241 = extract<23:16>(v3375)
  t242 = extract<15:8>(v3375)
  t243 = extract<63:56>(v3388)
  t244 = extract<55:48>(v3388)
  t245 = extract<47:40>(v3388)
  t246 = extract<39:32>(v3388)
  t247 = extract<31:24>(v3388)
  t248 = extract<23:16>(v3388)
  t249 = extract<15:8>(v3388)
  t250 = extract<63:56>(v3401)
  t251 = extract<55:48>(v3401)
  t252 = extract<47:40>(v3401)
  t253 = extract<39:32>(v3401)
  t254 = extract<31:24>(v3401)
  t255 = extract<23:16>(v3401)
  t256 = extract<15:8>(v3401)
  t257 = extract<63:56>(v3414)
  t258 = extract<55:48>(v3414)
  t259 = extract<47:40>(v3414)
  t260 = extract<39:32>(v3414)
  t261 = extract<31:24>(v3414)
  t262 = extract<23:16>(v3414)
  t263 = extract<15:8>(v3414)
  t264 = extract<63:56>(v3440)
  t265 = extract<55:48>(v3440)
  t266 = extract<47:40>(v3440)
  t267 = extract<39:32>(v3440)
  t268 = extract<31:24>(v3440)
  t269 = extract<23:16>(v3440)
  t270 = extract<15:8>(v3440)
  t271 = extract<63:56>(v3453)
  t272 = extract<55:48>(v3453)
  t273 = extract<47:40>(v3453)
  t274 = extract<39:32>(v3453)
  t275 = extract<31:24>(v3453)
  t276 = extract<23:16>(v3453)
  t277 = extract<15:8>(v3453)
  t278 = extract<63:56>(v3466)
  t279 = extract<55:48>(v3466)
  t280 = extract<47:40>(v3466)
  t281 = extract<39:32>(v3466)
  t282 = extract<31:24>(v3466)
  t283 = extract<23:16>(v3466)
  t284 = extract<15:8>(v3466)
  t285 = extract<63:56>(v3479)
  t286 = extract<55:48>(v3479)
  t287 = extract<47:40>(v3479)
  t288 = extract<39:32>(v3479)
  t289 = extract<31:24>(v3479)
  t290 = extract<23:16>(v3479)
  t291 = extract<15:8>(v3479)
  t292 = extract<63:56>(v3492)
  t293 = extract<55:48>(v3492)
  t294 = extract<47:40>(v3492)
  t295 = extract<39:32>(v3492)
  t296 = extract<31:24>(v3492)
  t297 = extract<23:16>(v3492)
  t298 = extract<15:8>(v3492)
  t299 = extract<63:56>(v3505)
  t300 = extract<55:48>(v3505)
  t301 = extract<47:40>(v3505)
  t302 = extract<39:32>(v3505)
  t303 = extract<31:24>(v3505)
  t304 = extract<23:16>(v3505)
  t305 = extract<15:8>(v3505)
  t306 = extract<63:56>(v5213)
  t307 = extract<55:48>(v5213)
  t308 = extract<47:40>(v5213)
  t309 = extract<39:32>(v5213)
  t310 = extract<31:24>(v5213)
  t311 = extract<23:16>(v5213)
  t312 = extract<15:8>(v5213)
  t313 = extract<63:56>(v5300)
  t314 = extract<55:48>(v5300)
  t315 = extract<47:40>(v5300)
  t316 = extract<39:32>(v5300)
  t317 = extract<31:24>(v5300)
  t318 = extract<23:16>(v5300)
  t319 = extract<15:8>(v5300)
  t320 = extract<63:56>(v6850)
  t321 = extract<55:48>(v6850)
  t322 = extract<47:40>(v6850)
  t323 = extract<39:32>(v6850)
  t324 = extract<31:24>(v6850)
  t325 = extract<23:16>(v6850)
  t326 = extract<15:8>(v6850)
  t327 = extract<31:0>(v7094)
  t328 = (v7076 - v7069)
  t329 = (extract<31:0>(v7094) + zext<?>(v7113))
  t330 = (v7119 - (v7103 + zext<?>(v7139)))
  t331 = extract<63:56>(v7307)
  t332 = extract<55:48>(v7307)
  t333 = extract<47:40>(v7307)
  t334 = extract<39:32>(v7307)
  t335 = extract<31:24>(v7307)
  t336 = extract<23:16>(v7307)
  t337 = extract<15:8>(v7307)
  t338 = extract<63:56>(v7220)
  t339 = extract<55:48>(v7220)
  t340 = extract<47:40>(v7220)
  t341 = extract<39:32>(v7220)
  t342 = extract<31:24>(v7220)
  t343 = extract<23:16>(v7220)
  t344 = extract<15:8>(v7220)
  t345 = (0xb3 & (((v7279 == 0) ? 0x1 : 0x0) | 0x1))
  t346 = zext<?>(v7369)
  t347 = extract<63:56>(v7396)
  t348 = extract<55:48>(v7396)
  t349 = extract<47:40>(v7396)
  t350 = extract<39:32>(v7396)
  t351 = extract<31:24>(v7396)
  t352 = extract<23:16>(v7396)
  t353 = extract<15:8>(v7396)
  t354 = extract<63:56>(v7450)
  t355 = extract<55:48>(v7450)
  t356 = extract<47:40>(v7450)
  t357 = extract<39:32>(v7450)
  t358 = extract<31:24>(v7450)
  t359 = extract<23:16>(v7450)
  t360 = extract<15:8>(v7450)
  t361 = extract<63:56>(v7506)
  t362 = extract<55:48>(v7506)
  t363 = extract<47:40>(v7506)
  t364 = extract<39:32>(v7506)
  t365 = extract<31:24>(v7506)
  t366 = extract<23:16>(v7506)
  t367 = extract<15:8>(v7506)
  t368 = extract<63:56>(v8517)
  t369 = extract<55:48>(v8517)
  t370 = extract<47:40>(v8517)
  t371 = extract<39:32>(v8517)
  t372 = extract<31:24>(v8517)
  t373 = extract<23:16>(v8517)
  t374 = extract<15:8>(v8517)
  t375 = extract<63:56>(v8555)
  t376 = extract<55:48>(v8555)
  t377 = extract<47:40>(v8555)
  t378 = extract<39:32>(v8555)
  t379 = extract<31:24>(v8555)
  t380 = extract<23:16>(v8555)
  t381 = extract<15:8>(v8555)
  t382 = extract<7:0>(v8703)
  t383 = (0x2 * extract<7:0>(v8703))
  t384 = (0x3 * extract<7:0>(v8703))
  t385 = (0x4 * extract<7:0>(v8703))
  t386 = (0x5 * extract<7:0>(v8703))
  t387 = (0x6 * extract<7:0>(v8703))
  t388 = (0x7 * extract<7:0>(v8703))
  t389 = (0x8 * extract<7:0>(v8703))
  t390 = (0x9 * extract<7:0>(v8703))
  t391 = (0xa * extract<7:0>(v8703))
  t392 = (0xb * extract<7:0>(v8703))
  t393 = (0xc * extract<7:0>(v8703))
  t394 = (0xd * extract<7:0>(v8703))
  t395 = (0xe * extract<7:0>(v8703))
  t396 = (0xf * extract<7:0>(v8703))
  t397 = (0x10 * extract<7:0>(v8703))
  t398 = (0x11 * extract<7:0>(v8703))
  t399 = (0x12 * extract<7:0>(v8703))
  t400 = (0x13 * extract<7:0>(v8703))
  t401 = (0x14 * extract<7:0>(v8703))
  t402 = (0x15 * extract<7:0>(v8703))
  t403 = (0x16 * extract<7:0>(v8703))
  t404 = (0x17 * extract<7:0>(v8703))
  t405 = (0x18 * extract<7:0>(v8703))
  t406 = (0x19 * extract<7:0>(v8703))
  t407 = (0x1a * extract<7:0>(v8703))
  t408 = (0x1b * extract<7:0>(v8703))
  t409 = (0x1c * extract<7:0>(v8703))
  t410 = (0x1d * extract<7:0>(v8703))
  t411 = (0x1e * extract<7:0>(v8703))
  t412 = (0x1f * extract<7:0>(v8703))
  t413 = (0x20 * extract<7:0>(v8703))
  t414 = (0x21 * extract<7:0>(v8703))
  t415 = (0x22 * extract<7:0>(v8703))
  t416 = (0x23 * extract<7:0>(v8703))
  t417 = (0x24 * extract<7:0>(v8703))
  t418 = (0x25 * extract<7:0>(v8703))
  t419 = (0x26 * extract<7:0>(v8703))
  t420 = (0x27 * extract<7:0>(v8703))
  t421 = (0x28 * extract<7:0>(v8703))
  t422 = (0x29 * extract<7:0>(v8703))
  t423 = (0x2a * extract<7:0>(v8703))
  t424 = (0x2b * extract<7:0>(v8703))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142683292: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429df77a: mov rbp, rsp
    rbp = v2770;

    // 0x1429df784: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1429df78c: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1429df799: mov r9, rdi
    r9 = v2794;

    // 0x1429df7ad: mov rsi, rax
    rsi = v2811;

    // 0x1429df7b4: mov r10, rdi
    r10 = v2794;

    // 0x1429df7b7: mov r14, rdi
    r14 = v2794;

    // 0x1429df7cf: mov r11, r8
    r11 = v2853;

    // 0x1429df7d6: add r11, rcx
    r11 = v2807;

    // 0x1429df7d9: mov rdi, r11
    rdi = v2866;

    // 0x1429df7dc: add r11, rsi
    r11 = v2817;

    // 0x1429df7e8: add rbx, rbx
    rbx = v2886;

    // 0x1429df7f5: add rdx, r11
    rdx = v2901;

    // 0x1429df7f8: mov rsi, rdx
    rsi = v2903;

    // 0x1429df7fb: sub rdx, rbx
    rdx = v2903;

    // 0x1429df805: mov r9, r14
    r9 = v2826;

    // 0x1429df83a: mov r10, r11
    r10 = v2876;

    // 0x1429df84a: mov r11, r9
    r11 = v2961;

    // 0x1429df85d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1429df86b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1429df8d2: mov r9, rdx
    r9 = v3214;

    // 0x1429df8ed: mov rax, rsi
    rax = v3229;

    // 0x1429df8f0: mov r10, rsi
    r10 = v3229;

    // 0x1429df8f3: sub rax, rcx
    rax = t1;

    // 0x1429df8f6: sub rax, rdx
    rax = t2;

    // 0x1429df903: add rsi, rax
    rsi = t3;

    // 0x1429df90a: add rdx, rcx
    rdx = t4;

    // 0x1429df90d: add rdx, rsi
    rdx = v3274;

    // 0x1429df91d: mov r8, r10
    r8 = v3242;

    // 0x1429df933: mov r8, r10
    r8 = v3242;

    // 0x1429df950: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x1429df95b: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1429df964: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x1429df970: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1429df979: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1429df985: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1429df991: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1429df9a0: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1429df9af: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1429df9be: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x1429df9ca: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1429df9d9: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1429dfa0c: add rax, rsi
    rax = v3292;

    // 0x1429dfa29: mov r9, rcx
    r9 = v3052;

    // 0x1429dfa2c: sub r9, r15
    r9 = t5;

    // 0x1429dfa36: mov rsi, r9
    rsi = v3588;

    // 0x1429dfa39: sub rsi, rax
    rsi = t6;

    // 0x1429dfa3c: add rdx, rsi
    rdx = t7;

    // 0x1429dfa68: mov r10, r8
    r10 = v3660;

    // 0x1429dfa7f: sub rsi, rdx
    rsi = v3684;

    // 0x1429dfa92: add rax, rdx
    rax = v3710;

    // 0x1429dfa99: add rax, r8
    rax = v3718;

    // 0x1429dfacb: mov rax, r10
    rax = v3761;

    // 0x1429dface: sub rax, rcx
    rax = t8;

    // 0x1429dfade: sub rax, r13
    rax = t9;

    // 0x1429dfaeb: add rsi, rax
    rsi = t10;

    // 0x1429dfaf8: mov r15, r11
    r15 = v3740;

    // 0x1429dfafb: xor r15, rbx
    r15 = v3800;

    // 0x1429dfb02: mov rcx, r15
    rcx = v3811;

    // 0x1429dfb09: mov rax, r15
    rax = v3811;

    // 0x1429dfb24: mov r8, r11
    r8 = v3740;

    // 0x1429dfb27: xor r8, r12
    r8 = v3851;

    // 0x1429dfb2e: mov rcx, r8
    rcx = v3862;

    // 0x1429dfb35: mov rdx, r8
    rdx = v3862;

    // 0x1429dfb67: mov r8, r11
    r8 = v3740;

    // 0x1429dfb6e: xor r8, rax
    r8 = v3929;

    // 0x1429dfb75: mov rcx, r8
    rcx = v3951;

    // 0x1429dfb7c: mov r15, r8
    r15 = v3951;

    // 0x1429dfb83: shr r15, cl
    r15 = v3966;

    // 0x1429dfbae: sub r9, rax
    r9 = t11;

    // 0x1429dfbb1: add r14, r9
    r14 = t12;

    // 0x1429dfbbc: or rcx, rbx
    rcx = v3922;

    // 0x1429dfbcd: xor r11, r8
    r11 = v4063;

    // 0x1429dfbd4: mov rcx, r11
    rcx = v4072;

    // 0x1429dfbdb: mov r12, r11
    r12 = v4072;

    // 0x1429dfc07: mov rdx, rcx
    rdx = v4133;

    // 0x1429dfc0a: add r13, r9
    r13 = t13;

    // 0x1429dfc0d: sub r13, r14
    r13 = v4142;

    // 0x1429dfc1a: add rcx, r13
    rcx = t14;

    // 0x1429dfc1d: imul rsi, rdx
    rsi = v3792;

    // 0x1429dfc21: mov rbx, rdx
    rbx = v4140;

    // 0x1429dfc28: add rcx, rsi
    rcx = t15;

    // 0x1429dfc38: add rdx, r9
    rdx = t16;

    // 0x1429dfc3b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3531;

    // 0x1429dfc43: sub rdx, r14
    rdx = v4202;

    // 0x1429dfc46: sub rdx, rcx
    rdx = v4216;

    // 0x1429dfc53: add r8, rdx
    r8 = t17;

    // 0x1429dfc56: mov r9, qword ptr [rbp - 0x90]
    r9 = v2792;

    // 0x1429dfc60: add rax, r14
    rax = v4244;

    // 0x1429dfc63: add rax, rcx
    rax = v4252;

    // 0x1429dfc66: mov r14, qword ptr [rbp - 0x28]
    r14 = v3660;

    // 0x1429dfc6e: add rax, r8
    rax = v4260;

    // 0x1429dfc93: mov r8, qword ptr [rbp - 0x20]
    r8 = v3427;

    // 0x1429dfcca: mov r10, qword ptr [rbp - 0x18]
    r10 = v3214;

    // 0x1429dfcd2: add r13, rax
    r13 = v4288;

    // 0x1429dfce5: imul rdx, rbx
    rdx = v4352;

    // 0x1429dfd00: sub rcx, rax
    rcx = v4417;

    // 0x1429dfd13: add r13, rax
    r13 = v4443;

    // 0x1429dfd16: mov r8, r14
    r8 = v4268;

    // 0x1429dfd1d: add r13, rdx
    r13 = v4451;

    // 0x1429dfd2a: mov r14, rdi
    r14 = v3064;

    // 0x1429dfd61: sub rax, rdx
    rax = v4524;

    // 0x1429dfd74: add rcx, rdx
    rcx = v4550;

    // 0x1429dfd88: add rax, rsi
    rax = v4568;

    // 0x1429dfd95: mov rbx, r11
    rbx = v4284;

    // 0x1429dfd98: mov rdi, r11
    rdi = v4284;

    // 0x1429dfd9b: xor rdi, rdx
    rdi = v4588;

    // 0x1429dfda2: mov rcx, rdi
    rcx = v4601;

    // 0x1429dfda9: mov rsi, rdi
    rsi = v4601;

    // 0x1429dfdc0: mov r8, r11
    r8 = v4284;

    // 0x1429dfdc3: xor r8, rdi
    r8 = v4637;

    // 0x1429dfdca: mov rcx, r8
    rcx = v4648;

    // 0x1429dfdd1: mov r9, r8
    r9 = v4648;

    // 0x1429dfde6: mov r15, r9
    r15 = v4688;

    // 0x1429dfdf3: mov rdi, r11
    rdi = v4284;

    // 0x1429dfdf6: xor rdi, rdx
    rdi = v4694;

    // 0x1429dfdfd: mov rcx, rdi
    rcx = v4705;

    // 0x1429dfe04: mov r8, rdi
    r8 = v4705;

    // 0x1429dfe2f: mov rdi, r11
    rdi = v4284;

    // 0x1429dfe32: xor rdi, rdx
    rdi = v4761;

    // 0x1429dfe39: mov rcx, rdi
    rcx = v4772;

    // 0x1429dfe40: mov r8, rdi
    r8 = v4772;

    // 0x1429dfe8b: mov r9, r11
    r9 = v4284;

    // 0x1429dfe8e: xor r9, r8
    r9 = v4872;

    // 0x1429dfe95: mov rcx, r9
    rcx = v4883;

    // 0x1429dfe9c: mov r15, r9
    r15 = v4883;

    // 0x1429dfed0: mov r9, rcx
    r9 = v4960;

    // 0x1429dfedd: mov r12, qword ptr [rbp - 0x48]
    r12 = v3479;

    // 0x1429dfee1: mov r8, r12
    r8 = v4966;

    // 0x1429dfee4: xor r8, rsi
    r8 = t18;

    // 0x1429dfee7: imul r8, rsi
    r8 = t19;

    // 0x1429dfeeb: mov rcx, r8
    rcx = v4977;

    // 0x1429dfeee: shr rcx, 0x3c
    rcx = t20;

    // 0x1429dfef2: mov rax, r8
    rax = v4977;

    // 0x1429dfef5: shr rax, 0x20
    rax = t21;

    // 0x1429dfef9: shr rax, cl
    rax = t22;

    // 0x1429dfeff: mov r11, r9
    r11 = v5006;

    // 0x1429dff06: xor rax, r8
    rax = t23;

    // 0x1429dff09: imul rax, rsi
    rax = t24;

    // 0x1429dff17: mov rdi, r12
    rdi = v4966;

    // 0x1429dff1a: xor rdi, rsi
    rdi = t25;

    // 0x1429dff1d: imul rdi, rsi
    rdi = t26;

    // 0x1429dff21: mov rcx, rdi
    rcx = v5048;

    // 0x1429dff24: shr rcx, 0x3c
    rcx = t27;

    // 0x1429dff28: mov r8, rdi
    r8 = v5048;

    // 0x1429dff2b: shr r8, 0x20
    r8 = t28;

    // 0x1429dff2f: shr r8, cl
    r8 = t29;

    // 0x1429dff32: xor r8, rdi
    r8 = t30;

    // 0x1429dff35: imul r8, rsi
    r8 = t31;

    // 0x1429dff39: xor r8, rax
    r8 = t32;

    // 0x1429dff46: xor rsi, r8
    rsi = t33;

    // 0x1429dff53: mov r8, r12
    r8 = v4966;

    // 0x1429dff56: xor r8, rdi
    r8 = t34;

    // 0x1429dff59: imul r8, rdi
    r8 = t35;

    // 0x1429dff5d: mov rcx, r8
    rcx = v5115;

    // 0x1429dff60: shr rcx, 0x3c
    rcx = t36;

    // 0x1429dff64: mov r9, r8
    r9 = v5115;

    // 0x1429dff67: shr r9, 0x20
    r9 = t37;

    // 0x1429dff6b: shr r9, cl
    r9 = t38;

    // 0x1429dff6e: xor r9, r8
    r9 = t39;

    // 0x1429dff71: imul r9, rdi
    r9 = t40;

    // 0x1429dff75: xor r9, rax
    r9 = t41;

    // 0x1429dff82: xor rdi, r9
    rdi = t42;

    // 0x1429dff89: mov r8, r10
    r8 = v4360;

    // 0x1429dff9c: sub r9, rdx
    r9 = v5186;

    // 0x1429dffaa: or rdi, rsi
    rdi = t43;

    // 0x1429dffb4: sete sil
    rsi = t44;

    // 0x1429dffb8: and sil, r8b
    rsi = t45;

    // 0x1429dffc5: mov r8, r12
    r8 = v4966;

    // 0x1429dffc8: xor r8, rdi
    r8 = t46;

    // 0x1429dffcb: imul r8, rdi
    r8 = t47;

    // 0x1429dffcf: mov rcx, r8
    rcx = v5251;

    // 0x1429dffd2: shr rcx, 0x3c
    rcx = t48;

    // 0x1429dffd6: mov r10, r8
    r10 = v5251;

    // 0x1429dffd9: shr r10, 0x20
    r10 = t49;

    // 0x1429dffdd: shr r10, cl
    r10 = t50;

    // 0x1429dffe0: xor r10, r8
    r10 = t51;

    // 0x1429dffe3: imul r10, rdi
    r10 = t52;

    // 0x1429dffe7: xor r10, rax
    r10 = t53;

    // 0x1429dfff4: xor rcx, r10
    rcx = t54;

    // 0x1429e0003: sete dil
    rdi = t55;

    // 0x1429e000d: mov r10, rdi
    r10 = v5324;

    // 0x1429e001e: mov rdi, r12
    rdi = v4966;

    // 0x1429e0021: xor rdi, rsi
    rdi = t56;

    // 0x1429e0024: imul rdi, rsi
    rdi = t57;

    // 0x1429e0028: mov rcx, rdi
    rcx = v5355;

    // 0x1429e002b: shr rcx, 0x3c
    rcx = t58;

    // 0x1429e002f: mov r8, rdi
    r8 = v5355;

    // 0x1429e0032: shr r8, 0x20
    r8 = t59;

    // 0x1429e0036: shr r8, cl
    r8 = t60;

    // 0x1429e0039: xor r8, rdi
    r8 = t61;

    // 0x1429e003c: imul r8, rsi
    r8 = t62;

    // 0x1429e0040: xor r8, rax
    r8 = t63;

    // 0x1429e0043: add r9, rdx
    r9 = v5171;

    // 0x1429e0046: sub r8, r9
    r8 = v5395;

    // 0x1429e0053: add r12, r8
    r12 = t64;

    // 0x1429e0064: mov rsi, rbx
    rsi = v4590;

    // 0x1429e0067: xor rsi, rdx
    rsi = v5432;

    // 0x1429e006e: mov rcx, rsi
    rcx = v5443;

    // 0x1429e0075: mov rax, rsi
    rax = v5443;

    // 0x1429e007f: add r12, r9
    r12 = v5402;

    // 0x1429e0093: mov rsi, rbx
    rsi = v4590;

    // 0x1429e0096: xor rsi, rdx
    rsi = v5491;

    // 0x1429e009d: mov rcx, rsi
    rcx = v5502;

    // 0x1429e00a4: mov rdi, rsi
    rdi = v5502;

    // 0x1429e00cf: mov rdi, rbx
    rdi = v4590;

    // 0x1429e00d6: xor rdi, r15
    rdi = v5558;

    // 0x1429e00dd: mov rcx, rdi
    rcx = v5580;

    // 0x1429e00e4: mov rsi, rdi
    rsi = v5580;

    // 0x1429e0102: xor rbx, rdi
    rbx = v5627;

    // 0x1429e0109: mov rcx, rbx
    rcx = v5636;

    // 0x1429e0110: mov r9, rbx
    r9 = v5636;

    // 0x1429e0141: mov r9, qword ptr [rbp - 0x10]
    r9 = v3531;

    // 0x1429e0155: sub r10, r12
    r10 = v5719;

    // 0x1429e0176: mov r13, qword ptr [rbp - 0x50]
    r13 = v3740;

    // 0x1429e017a: mov rdx, r13
    rdx = v5764;

    // 0x1429e017d: xor rdx, rax
    rdx = v5762;

    // 0x1429e0184: mov rcx, rdx
    rcx = v5775;

    // 0x1429e018b: mov r8, rdx
    r8 = v5775;

    // 0x1429e019b: mov rdi, rsi
    rdi = v5811;

    // 0x1429e01b1: mov rax, r8
    rax = v5842;

    // 0x1429e01b4: sub rax, r12
    rax = v5860;

    // 0x1429e01b7: sub rax, r10
    rax = v5862;

    // 0x1429e01c4: mov r9, qword ptr [rbp - 0x38]
    r9 = v3401;

    // 0x1429e01c8: mov r8, r9
    r8 = v5880;

    // 0x1429e01cb: xor r8, rsi
    r8 = t65;

    // 0x1429e01ce: imul r8, rsi
    r8 = t66;

    // 0x1429e01d2: mov rcx, r8
    rcx = v5891;

    // 0x1429e01d5: shr rcx, 0x3c
    rcx = t67;

    // 0x1429e01d9: mov rdx, r8
    rdx = v5891;

    // 0x1429e01dc: shr rdx, 0x20
    rdx = t68;

    // 0x1429e01e0: shr rdx, cl
    rdx = t69;

    // 0x1429e01f0: xor rdx, r8
    rdx = t70;

    // 0x1429e01f3: imul rdx, rsi
    rdx = t71;

    // 0x1429e0201: mov r8, r9
    r8 = v5880;

    // 0x1429e0204: xor r8, rsi
    r8 = t72;

    // 0x1429e0207: imul r8, rsi
    r8 = t73;

    // 0x1429e020b: mov rcx, r8
    rcx = v5952;

    // 0x1429e020e: shr rcx, 0x3c
    rcx = t74;

    // 0x1429e0212: mov rax, r8
    rax = v5952;

    // 0x1429e0215: shr rax, 0x20
    rax = t75;

    // 0x1429e0219: shr rax, cl
    rax = t76;

    // 0x1429e021c: xor rax, r8
    rax = t77;

    // 0x1429e021f: imul rax, rsi
    rax = t78;

    // 0x1429e0223: xor rdx, rax
    rdx = t79;

    // 0x1429e0230: mov r8, r9
    r8 = v5880;

    // 0x1429e0233: xor r8, rsi
    r8 = t80;

    // 0x1429e0236: imul r8, rsi
    r8 = t81;

    // 0x1429e023a: mov rcx, r8
    rcx = v6010;

    // 0x1429e023d: shr rcx, 0x3c
    rcx = t82;

    // 0x1429e0241: mov r11, r8
    r11 = v6010;

    // 0x1429e0244: shr r11, 0x20
    r11 = t83;

    // 0x1429e0248: shr r11, cl
    r11 = t84;

    // 0x1429e0255: xor rcx, rdx
    rcx = t85;

    // 0x1429e0258: xor r11, r8
    r11 = t86;

    // 0x1429e025b: imul r11, rsi
    r11 = t87;

    // 0x1429e025f: xor r11, rax
    r11 = t88;

    // 0x1429e026c: xor rsi, r11
    rsi = t89;

    // 0x1429e026f: or rsi, rcx
    rsi = t90;

    // 0x1429e027c: mov r8, r9
    r8 = v5880;

    // 0x1429e027f: xor r8, rdx
    r8 = t91;

    // 0x1429e0282: imul r8, rdx
    r8 = t92;

    // 0x1429e0286: mov rcx, r8
    rcx = v6093;

    // 0x1429e0289: shr rcx, 0x3c
    rcx = t93;

    // 0x1429e028d: mov r11, r8
    r11 = v6093;

    // 0x1429e0290: shr r11, 0x20
    r11 = t94;

    // 0x1429e0294: shr r11, cl
    r11 = t95;

    // 0x1429e0297: xor r11, r8
    r11 = t96;

    // 0x1429e029a: imul r11, rdx
    r11 = t97;

    // 0x1429e029e: xor r11, rax
    r11 = t98;

    // 0x1429e02ab: xor rcx, r11
    rcx = t99;

    // 0x1429e02bd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3660;

    // 0x1429e02d2: add r8, r12
    r8 = v5472;

    // 0x1429e02df: sub rdx, r8
    rdx = v6198;

    // 0x1429e02f1: or rcx, rsi
    rcx = t100;

    // 0x1429e02f4: sete r11b
    r11 = t101;

    // 0x1429e02f8: xor r9, r15
    r9 = t102;

    // 0x1429e02fb: imul r9, r15
    r9 = t103;

    // 0x1429e02ff: mov rcx, r9
    rcx = v6248;

    // 0x1429e0302: shr rcx, 0x3c
    rcx = t104;

    // 0x1429e0306: mov rsi, r9
    rsi = v6248;

    // 0x1429e0309: shr rsi, 0x20
    rsi = t105;

    // 0x1429e030d: shr rsi, cl
    rsi = t106;

    // 0x1429e0313: xor rsi, r9
    rsi = t107;

    // 0x1429e0316: imul rsi, r15
    rsi = t108;

    // 0x1429e031a: xor rsi, rax
    rsi = t109;

    // 0x1429e031d: sub rsi, r12
    rsi = v6295;

    // 0x1429e0320: sub rsi, r10
    rsi = v6302;

    // 0x1429e0323: sub rsi, rbx
    rsi = v6310;

    // 0x1429e0326: sub rsi, rdx
    rsi = v6318;

    // 0x1429e0333: add rax, rsi
    rax = t110;

    // 0x1429e0336: add r8, qword ptr [rbp - 0xa0]
    r8 = v3362;

    // 0x1429e033d: add r8, rdx
    r8 = v6344;

    // 0x1429e0351: mov r9, r11
    r9 = v6277;

    // 0x1429e0354: add rcx, rax
    rcx = v6362;

    // 0x1429e0364: mov rdx, r13
    rdx = v5764;

    // 0x1429e036a: mov r15, qword ptr [rbp - 0x60]
    r15 = v3375;

    // 0x1429e036e: sub r15, rdx
    r15 = v6421;

    // 0x1429e0371: mov rax, qword ptr [rbp - 0x20]
    rax = v5006;

    // 0x1429e0375: or rax, qword ptr [rbp - 0x18]
    rax = v5324;

    // 0x1429e0379: mov rsi, rax
    rsi = v6433;

    // 0x1429e037c: or rsi, qword ptr [rbp - 0x40]
    rsi = v5196;

    // 0x1429e0388: add rdx, rsi
    rdx = v6460;

    // 0x1429e038b: mov r14, qword ptr [rbp - 0x78]
    r14 = v4590;

    // 0x1429e038f: mov rcx, r14
    rcx = v6472;

    // 0x1429e0392: sub rcx, rdx
    rcx = v6474;

    // 0x1429e039a: add rsi, rcx
    rsi = v6484;

    // 0x1429e039d: sub r15, rsi
    r15 = v6423;

    // 0x1429e03ad: add rdi, rdi
    rdi = v6506;

    // 0x1429e03ba: add rsi, r14
    rsi = v6521;

    // 0x1429e03bd: mov r8, rsi
    r8 = v6523;

    // 0x1429e03c0: sub rsi, rdi
    rsi = v6523;

    // 0x1429e03c3: mov rdi, r15
    rdi = v6496;

    // 0x1429e03c6: mov r13, qword ptr [rbp - 0x10]
    r13 = v5811;

    // 0x1429e03d8: mov r11, r14
    r11 = v6472;

    // 0x1429e03e1: mov rbx, r14
    rbx = v6472;

    // 0x1429e040c: sub rsi, rdx
    rsi = v6606;

    // 0x1429e040f: sub rsi, rcx
    rsi = v6644;

    // 0x1429e0415: add rcx, rdx
    rcx = v6464;

    // 0x1429e0418: sub rsi, rdi
    rsi = v6660;

    // 0x1429e041b: mov rdx, r15
    rdx = v6496;

    // 0x1429e041e: sub rdx, rdi
    rdx = v6684;

    // 0x1429e0421: add rcx, rdi
    rcx = v6545;

    // 0x1429e0424: mov r10, qword ptr [rbp - 0x30]
    r10 = v6208;

    // 0x1429e042c: sub rdx, rsi
    rdx = v6686;

    // 0x1429e042f: add rcx, rsi
    rcx = v6704;

    // 0x1429e0432: mov r15, r9
    r15 = v6374;

    // 0x1429e0439: add rcx, rdx
    rcx = v6726;

    // 0x1429e043c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3479;

    // 0x1429e0440: mov r8, qword ptr [rbp - 0x88]
    r8 = v3388;

    // 0x1429e0447: sub r8, rdi
    r8 = t111;

    // 0x1429e044a: mov r11, qword ptr [rbp - 0x80]
    r11 = v5729;

    // 0x1429e044e: mov rdx, r11
    rdx = v6750;

    // 0x1429e0451: mov r9, qword ptr [rbp - 0x40]
    r9 = v5196;

    // 0x1429e0455: or rdx, r9
    rdx = v6754;

    // 0x1429e0458: or rax, rdx
    rax = v6756;

    // 0x1429e045b: or rax, r13
    rax = v6543;

    // 0x1429e0466: sub rsi, rdi
    rsi = t112;

    // 0x1429e0469: sub rsi, rax
    rsi = v6783;

    // 0x1429e046c: sub r8, rax
    r8 = v6742;

    // 0x1429e046f: add rax, rdi
    rax = v6738;

    // 0x1429e0476: add rax, rsi
    rax = v6807;

    // 0x1429e0479: sub r8, rsi
    r8 = v6799;

    // 0x1429e0484: add r8, rax
    r8 = v6819;

    // 0x1429e0498: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3414;

    // 0x1429e049c: imul rbx, rdi
    rbx = t113;

    // 0x1429e04aa: imul rax, rdi
    rax = t114;

    // 0x1429e04ae: mov r8, qword ptr [rbp - 0x70]
    r8 = v3518;

    // 0x1429e04b2: sub rdi, r8
    rdi = v6871;

    // 0x1429e04b5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5006;

    // 0x1429e04bd: add r8, rsi
    r8 = v6895;

    // 0x1429e04c0: sub rbx, r8
    rbx = v6873;

    // 0x1429e04c7: add rsi, rbx
    rsi = v6915;

    // 0x1429e04ca: sub rdi, rsi
    rdi = v6885;

    // 0x1429e04cd: sub rax, r8
    rax = v6879;

    // 0x1429e04d0: sub rax, rbx
    rax = v6935;

    // 0x1429e04d3: add rbx, r8
    rbx = v6899;

    // 0x1429e04d6: mov r13, qword ptr [rbp - 0x18]
    r13 = v5324;

    // 0x1429e04de: sub rdi, rax
    rdi = v6927;

    // 0x1429e04e1: add rbx, rax
    rbx = v6961;

    // 0x1429e04e4: or r15, r10
    r15 = v6702;

    // 0x1429e04e7: mov rsi, r15
    rsi = v6981;

    // 0x1429e04ee: or rsi, r11
    rsi = v6750;

    // 0x1429e04f5: mov r12, qword ptr [rbp - 0x10]
    r12 = v5811;

    // 0x1429e04f9: or rsi, r12
    rsi = v7019;

    // 0x1429e0500: add rbx, rdi
    rbx = v7028;

    // 0x1429e0503: mov rax, qword ptr [rbp - 0x50]
    rax = v3740;

    // 0x1429e0507: mov rdi, rax
    rdi = v7040;

    // 0x1429e050a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3466;

    // 0x1429e0511: or rdi, r9
    rdi = v7044;

    // 0x1429e0514: lea r8, [rax + r9]
    r8 = v7044;

    // 0x1429e0518: mov r10, r8
    r10 = v7053;

    // 0x1429e051e: mov r11, r9
    r11 = v7044;

    // 0x1429e052b: and r11, rdi
    r11 = t115;

    // 0x1429e052e: and r10, rdi
    r10 = t116;

    // 0x1429e0531: mov rdi, rax
    rdi = v7040;

    // 0x1429e0538: mov r14, r9
    r14 = v7044;

    // 0x1429e053b: shr r14, 0x21
    r14 = t117;

    // 0x1429e0541: or eax, r14d
    rax = t118;

    // 0x1429e0547: adc edi, r14d
    rdi = t119;

    // 0x1429e055a: sbb edi, eax
    rdi = t120;

    // 0x1429e055c: shl rdi, 0x21
    rdi = t121;

    // 0x1429e0560: or rdi, r8
    rdi = v7154;

    // 0x1429e0563: mov rax, qword ptr [rbp - 0xd8]
    rax = v3440;

    // 0x1429e056a: sub rax, rdi
    rax = t122;

    // 0x1429e056d: or rdx, r15
    rdx = v6981;

    // 0x1429e0570: mov r15, r13
    r15 = v6959;

    // 0x1429e0573: or rdx, r13
    rdx = v6959;

    // 0x1429e0576: or rdx, qword ptr [rbp - 0x20]
    rdx = v5006;

    // 0x1429e057a: or rdx, r12
    rdx = v7019;

    // 0x1429e0581: add rax, rdi
    rax = v7161;

    // 0x1429e0584: mov r10, rax
    r10 = v7212;

    // 0x1429e0587: mov rax, qword ptr [rbp - 0xf8]
    rax = v2794;

    // 0x1429e058e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3165;

    // 0x1429e059c: add rax, rdi
    rax = v7224;

    // 0x1429e059f: mov rdi, rax
    rdi = v7238;

    // 0x1429e05b8: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5300;

    // 0x1429e05bf: or r11, qword ptr [rbp - 0xb8]
    r11 = t123;

    // 0x1429e05c6: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2673;

    // 0x1429e05cd: mov r14, qword ptr [rbp - 0x28]
    r14 = v6376;

    // 0x1429e05d8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6850;

    // 0x1429e05f8: setne cl
    rcx = t124;

    // 0x1429e05fb: or cl, r8b
    rcx = t125;

    // 0x1429e05fe: and al, cl
    rax = t126;

    // 0x1429e0600: movzx eax, al
    rax = t127;

    // 0x1429e0603: or rax, rsi
    rax = v7371;

    // 0x1429e0610: imul rcx, rax
    rcx = t128;

    // 0x1429e061e: add rax, rcx
    rax = t129;

    // 0x1429e0621: imul rax, qword ptr [rbp - 0xe8]
    rax = t130;

    // 0x1429e0636: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4590;

    // 0x1429e063a: sub r9, rcx
    r9 = v7044;

    // 0x1429e0643: or rax, qword ptr [rbp - 0x38]
    rax = v7432;

    // 0x1429e0647: imul rax, r9
    rax = v7422;

    // 0x1429e064b: add rax, rcx
    rax = v7446;

    // 0x1429e0655: or rdx, r15
    rdx = v7265;

    // 0x1429e0658: or rdx, qword ptr [rbp - 0x68]
    rdx = v7469;

    // 0x1429e0666: add rax, qword ptr [rbp - 0x48]
    rax = t131;

    // 0x1429e066a: or rdx, r12
    rdx = v7476;

    // 0x1429e066d: imul rdx, rax
    rdx = v7485;

    // 0x1429e067b: add rax, rdx
    rax = t132;

    // 0x1429e0685: mov r12, r11
    r12 = v7281;

    // 0x1429e0688: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3492;

    // 0x1429e068f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3546;

    // 0x1429e0696: sub rdx, r14
    rdx = v7527;

    // 0x1429e06a3: mov r8, qword ptr [rbp - 0x20]
    r8 = v5006;

    // 0x1429e06bd: add r14, r8
    r14 = v7553;

    // 0x1429e06c0: mov rax, rcx
    rax = v7420;

    // 0x1429e06c3: sub rax, r14
    rax = v7565;

    // 0x1429e06d5: mov r15, qword ptr [rbp - 0x50]
    r15 = v3740;

    // 0x1429e06d9: mov r9, r15
    r9 = v7581;

    // 0x1429e06dc: xor r9, rsi
    r9 = v7579;

    // 0x1429e06e3: mov rcx, r9
    rcx = v7592;

    // 0x1429e06ea: mov r10, r9
    r10 = v7592;

    // 0x1429e06f4: add r8, rax
    r8 = v7575;

    // 0x1429e06f7: sub rdx, r8
    rdx = v7531;

    // 0x1429e070b: mov r9, r15
    r9 = v7581;

    // 0x1429e070e: xor r9, r8
    r9 = v7648;

    // 0x1429e0715: mov rcx, r9
    rcx = v7659;

    // 0x1429e071c: mov r10, r9
    r10 = v7659;

    // 0x1429e072d: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4475;

    // 0x1429e074d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3492;

    // 0x1429e0754: imul rcx, rsi
    rcx = t133;

    // 0x1429e0763: and rsi, 0xffffffffffffff00
    rsi = t134;

    // 0x1429e0772: or r8, rsi
    r8 = t135;

    // 0x1429e0775: sub rsi, r14
    rsi = v7757;

    // 0x1429e077c: add rsi, r9
    rsi = t136;

    // 0x1429e0789: imul r9, r8
    r9 = t137;

    // 0x1429e078d: sub rsi, rax
    rsi = v7791;

    // 0x1429e0790: add rax, r14
    rax = v7557;

    // 0x1429e0793: mov r11, qword ptr [rbp - 0x18]
    r11 = v5324;

    // 0x1429e079b: sub rsi, rdx
    rsi = v7805;

    // 0x1429e079e: mov r8, qword ptr [rbp - 0x80]
    r8 = v5729;

    // 0x1429e07a6: sub r9, rax
    r9 = v7801;

    // 0x1429e07a9: sub r9, rdx
    r9 = v7841;

    // 0x1429e07ac: sub r9, rsi
    r9 = v7849;

    // 0x1429e07af: mov r10, qword ptr [rbp - 0x10]
    r10 = v5811;

    // 0x1429e07b7: sub rcx, rax
    rcx = v7736;

    // 0x1429e07ba: sub rcx, rdx
    rcx = v7871;

    // 0x1429e07bd: sub rcx, rsi
    rcx = v7879;

    // 0x1429e07c0: sub rcx, r9
    rcx = v7887;

    // 0x1429e07c8: add rax, rdx
    rax = v7823;

    // 0x1429e07cb: add rax, rsi
    rax = v7837;

    // 0x1429e07ce: add rax, r9
    rax = v7867;

    // 0x1429e07d1: add rax, rcx
    rax = v7903;

    // 0x1429e07dc: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3505;

    // 0x1429e07e3: mov rax, qword ptr [rbp - 0x78]
    rax = v4590;

    // 0x1429e07e7: sub rsi, rax
    rsi = v7950;

    // 0x1429e07ea: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6442;

    // 0x1429e07f2: add rax, rcx
    rax = v7964;

    // 0x1429e07f5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3479;

    // 0x1429e07f9: sub rdx, rax
    rdx = v7976;

    // 0x1429e0800: mov r9, r8
    r9 = v7835;

    // 0x1429e0803: add rcx, rdx
    rcx = v7986;

    // 0x1429e0806: sub rsi, rcx
    rsi = v7954;

    // 0x1429e0809: mov rcx, r13
    rcx = v7699;

    // 0x1429e0812: mov r8, r15
    r8 = v7581;

    // 0x1429e0818: sub r8, rax
    r8 = v8027;

    // 0x1429e081b: sub r8, rdx
    r8 = v8034;

    // 0x1429e081e: add rdx, rax
    rdx = v7968;

    // 0x1429e0821: mov rax, rsi
    rax = v8000;

    // 0x1429e0828: sub r8, rax
    r8 = v8042;

    // 0x1429e082b: sub rsi, rax
    rsi = v8000;

    // 0x1429e082e: add rdx, rax
    rdx = v8060;

    // 0x1429e0831: mov r15, qword ptr [rbp - 0x30]
    r15 = v6208;

    // 0x1429e0839: sub rsi, r8
    rsi = v8072;

    // 0x1429e083c: add rdx, r8
    rdx = v8090;

    // 0x1429e083f: mov r13, qword ptr [rbp - 0x38]
    r13 = v6724;

    // 0x1429e0847: add rdx, rsi
    rdx = v8112;

    // 0x1429e0852: mov rax, qword ptr [rbp - 0xd0]
    rax = v4828;

    // 0x1429e0859: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5842;

    // 0x1429e0860: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3362;

    // 0x1429e0877: mov r8, qword ptr [rbp - 0x40]
    r8 = v5196;

    // 0x1429e087f: sub rdx, rcx
    rdx = v8139;

    // 0x1429e0882: mov r14, rdx
    r14 = v8173;

    // 0x1429e0892: add rcx, rax
    rcx = v8149;

    // 0x1429e08a6: add rax, rdx
    rax = v8203;

    // 0x1429e08f4: add rax, rbx
    rax = v8281;

    // 0x1429e08fb: sub rbx, rax
    rbx = v7549;

    // 0x1429e0908: add rcx, rbx
    rcx = v8303;

    // 0x1429e090f: sub rbx, rcx
    rbx = v8295;

    // 0x1429e091c: add rdx, rbx
    rdx = v8325;

    // 0x1429e0923: sub rbx, rdx
    rbx = v8317;

    // 0x1429e0930: add rsi, rbx
    rsi = v8347;

    // 0x1429e0937: sub rbx, rsi
    rbx = v8339;

    // 0x1429e0944: add r8, rbx
    r8 = v8369;

    // 0x1429e094b: sub rbx, r8
    rbx = v8361;

    // 0x1429e0958: add r9, rbx
    r9 = v8391;

    // 0x1429e095f: add rdi, qword ptr [rbp - 0x90]
    rdi = v2792;

    // 0x1429e0966: add rdi, rax
    rdi = v8405;

    // 0x1429e0969: add rdi, rcx
    rdi = v8413;

    // 0x1429e096c: add rdi, rdx
    rdi = v8421;

    // 0x1429e096f: add rdi, rsi
    rdi = v8429;

    // 0x1429e0972: add rdi, r8
    rdi = v8437;

    // 0x1429e0975: add rdi, r9
    rdi = v8445;

    // 0x1429e0990: pop rbp
    rbp = v2057;

    // 0x1403fbca2: mov rsp, r12
    rsp = v7525;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6730;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7307;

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
    rsi = v7032;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7220;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7246;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7396;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7450;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7506;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7931;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8116;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8511;

    // 0x14014ff7b: mov rax, rcx
    rax = v8505;

    // 0x14014ff88: mov r10, rsi
    r10 = v8639;

    // 0x14014ff8b: imul r10, r8
    r10 = t138;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8647;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t139;

    // 0x14014ff96: mov rcx, r10
    rcx = v8647;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t140;

    // 0x14014ff9d: shr rbx, cl
    rbx = t141;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8561;

    // 0x14014ffa3: xor rbx, r10
    rbx = t142;

    // 0x14014ffa6: imul rbx, r8
    rbx = t143;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t144;

    // 0x14014ffb1: or rax, r9
    rax = v8535;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t145;

    // 0x14014ffc9: neg rcx
    rcx = t146;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t147;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t148;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t149;

    // 0x14014fff8: imul rdx, rbx
    rdx = t150;

    // 0x140150003: sub r9, rdx
    r9 = t151;

    // 0x140150006: mov rdx, rax
    rdx = v8703;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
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

    // 0x1403c8b10: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426832a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426832b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429df779: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429df7ba: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x1429df85a: cmp rcx, rdi
    *(bytes<0>*)<sym> = v2807;

    // 0x1429df868: cmp r9, rdi
    *(bytes<0>*)<sym> = v2961;

    // 0x1429df88b: cmp rsi, r10
    *(bytes<0>*)<sym> = v2991;

    // 0x1429df894: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429df8a8: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xe4;
    *(uint8_t*)0x7fff001fed56 = 0x74;
    *(uint8_t*)0x7fff001fed55 = 0x44;
    *(uint8_t*)0x7fff001fed54 = 0x77;
    *(uint8_t*)0x7fff001fed53 = 0xb2;
    *(uint8_t*)0x7fff001fed52 = 0x4d;
    *(uint8_t*)0x7fff001fed51 = 0xe7;
    *(uint64_t*)0x7fff001fed50 = v3165;

    // 0x1429df8b9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfd003e5fbbd3ad35;

    // 0x1429df8bc: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1429df8cc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfd003e5fbbd3ad36;

    // 0x1429df8d5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3214;

    // 0x1429df94d: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xdcbe9159dd05cdd0;

    // 0x1429df954: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xe5;
    *(uint8_t*)0x7fff001fed96 = 0x12;
    *(uint8_t*)0x7fff001fed95 = 0x7;
    *(uint8_t*)0x7fff001fed94 = 0x51;
    *(uint8_t*)0x7fff001fed93 = 0x43;
    *(uint8_t*)0x7fff001fed92 = 0x56;
    *(uint8_t*)0x7fff001fed91 = 0x6d;
    *(uint64_t*)0x7fff001fed90 = v3362;

    // 0x1429df960: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t236;
    *(uint8_t*)0x7fff001fedd6 = t237;
    *(uint8_t*)0x7fff001fedd5 = t238;
    *(uint8_t*)0x7fff001fedd4 = t239;
    *(uint8_t*)0x7fff001fedd3 = t240;
    *(uint8_t*)0x7fff001fedd2 = t241;
    *(uint8_t*)0x7fff001fedd1 = t242;
    *(uint64_t*)0x7fff001fedd0 = v3375;

    // 0x1429df969: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t243;
    *(uint8_t*)0x7fff001fedae = t244;
    *(uint8_t*)0x7fff001fedad = t245;
    *(uint8_t*)0x7fff001fedac = t246;
    *(uint8_t*)0x7fff001fedab = t247;
    *(uint8_t*)0x7fff001fedaa = t248;
    *(uint8_t*)0x7fff001feda9 = t249;
    *(uint64_t*)0x7fff001feda8 = v3388;

    // 0x1429df975: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t250;
    *(uint8_t*)0x7fff001fedfe = t251;
    *(uint8_t*)0x7fff001fedfd = t252;
    *(uint8_t*)0x7fff001fedfc = t253;
    *(uint8_t*)0x7fff001fedfb = t254;
    *(uint8_t*)0x7fff001fedfa = t255;
    *(uint8_t*)0x7fff001fedf9 = t256;
    *(uint64_t*)0x7fff001fedf8 = v3401;

    // 0x1429df981: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t257;
    *(uint8_t*)0x7fff001fedce = t258;
    *(uint8_t*)0x7fff001fedcd = t259;
    *(uint8_t*)0x7fff001fedcc = t260;
    *(uint8_t*)0x7fff001fedcb = t261;
    *(uint8_t*)0x7fff001fedca = t262;
    *(uint8_t*)0x7fff001fedc9 = t263;
    *(uint64_t*)0x7fff001fedc8 = v3414;

    // 0x1429df98d: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3427;

    // 0x1429df999: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t264;
    *(uint8_t*)0x7fff001fed5e = t265;
    *(uint8_t*)0x7fff001fed5d = t266;
    *(uint8_t*)0x7fff001fed5c = t267;
    *(uint8_t*)0x7fff001fed5b = t268;
    *(uint8_t*)0x7fff001fed5a = t269;
    *(uint8_t*)0x7fff001fed59 = t270;
    *(uint64_t*)0x7fff001fed58 = v3440;

    // 0x1429df9a8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t271;
    *(uint8_t*)0x7fff001fed4e = t272;
    *(uint8_t*)0x7fff001fed4d = t273;
    *(uint8_t*)0x7fff001fed4c = t274;
    *(uint8_t*)0x7fff001fed4b = t275;
    *(uint8_t*)0x7fff001fed4a = t276;
    *(uint8_t*)0x7fff001fed49 = t277;
    *(uint64_t*)0x7fff001fed48 = v3453;

    // 0x1429df9b7: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t278;
    *(uint8_t*)0x7fff001fed6e = t279;
    *(uint8_t*)0x7fff001fed6d = t280;
    *(uint8_t*)0x7fff001fed6c = t281;
    *(uint8_t*)0x7fff001fed6b = t282;
    *(uint8_t*)0x7fff001fed6a = t283;
    *(uint8_t*)0x7fff001fed69 = t284;
    *(uint64_t*)0x7fff001fed68 = v3466;

    // 0x1429df9c6: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t285;
    *(uint8_t*)0x7fff001fedee = t286;
    *(uint8_t*)0x7fff001feded = t287;
    *(uint8_t*)0x7fff001fedec = t288;
    *(uint8_t*)0x7fff001fedeb = t289;
    *(uint8_t*)0x7fff001fedea = t290;
    *(uint8_t*)0x7fff001fede9 = t291;
    *(uint64_t*)0x7fff001fede8 = v3479;

    // 0x1429df9d2: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t292;
    *(uint8_t*)0x7fff001fed9e = t293;
    *(uint8_t*)0x7fff001fed9d = t294;
    *(uint8_t*)0x7fff001fed9c = t295;
    *(uint8_t*)0x7fff001fed9b = t296;
    *(uint8_t*)0x7fff001fed9a = t297;
    *(uint8_t*)0x7fff001fed99 = t298;
    *(uint64_t*)0x7fff001fed98 = v3492;

    // 0x1429df9e1: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t299;
    *(uint8_t*)0x7fff001fed36 = t300;
    *(uint8_t*)0x7fff001fed35 = t301;
    *(uint8_t*)0x7fff001fed34 = t302;
    *(uint8_t*)0x7fff001fed33 = t303;
    *(uint8_t*)0x7fff001fed32 = t304;
    *(uint8_t*)0x7fff001fed31 = t305;
    *(uint64_t*)0x7fff001fed30 = v3505;

    // 0x1429df9ec: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3518;

    // 0x1429df9f3: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3531;

    // 0x1429dfa05: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3546;

    // 0x1429dfa2f: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1429dfa4d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xb7c6b21c81a1b3c9;

    // 0x1429dfa50: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1429dfa61: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xb7c6b21c81a1b3ca;

    // 0x1429dfa6b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3660;

    // 0x1429dfb13: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1429dfb6a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3740;

    // 0x1429dfb90: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3909;

    // 0x1429dfbf9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429dfc24: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4140;

    // 0x1429dfe64: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x67;
    *(uint8_t*)0x7fff001fed66 = 0x3c;
    *(uint8_t*)0x7fff001fed65 = 0x14;
    *(uint8_t*)0x7fff001fed64 = 0xd0;
    *(uint8_t*)0x7fff001fed63 = 0xbb;
    *(uint8_t*)0x7fff001fed62 = 0x99;
    *(uint8_t*)0x7fff001fed61 = 0xef;
    *(uint64_t*)0x7fff001fed60 = v4828;

    // 0x1429dfeb0: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4580;

    // 0x1429dfeca: cmp r15, rax
    *(bytes<0>*)<sym> = 0x598074da64ed1201;

    // 0x1429dff02: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5006;

    // 0x1429dffa2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5196;

    // 0x1429dffad: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t306;
    *(uint8_t*)0x7fff001fed7e = t307;
    *(uint8_t*)0x7fff001fed7d = t308;
    *(uint8_t*)0x7fff001fed7c = t309;
    *(uint8_t*)0x7fff001fed7b = t310;
    *(uint8_t*)0x7fff001fed7a = t311;
    *(uint8_t*)0x7fff001fed79 = t312;
    *(uint64_t*)0x7fff001fed78 = v5213;

    // 0x1429dfff7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t313;
    *(uint8_t*)0x7fff001fed86 = t314;
    *(uint8_t*)0x7fff001fed85 = t315;
    *(uint8_t*)0x7fff001fed84 = t316;
    *(uint8_t*)0x7fff001fed83 = t317;
    *(uint8_t*)0x7fff001fed82 = t318;
    *(uint8_t*)0x7fff001fed81 = t319;
    *(uint64_t*)0x7fff001fed80 = v5300;

    // 0x1429e0010: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5324;

    // 0x1429e00d2: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4590;

    // 0x1429e015b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5729;

    // 0x1429e019e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5811;

    // 0x1429e01ad: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x7d;
    *(uint8_t*)0x7fff001fedde = 0xfd;
    *(uint8_t*)0x7fff001feddd = 0x3d;
    *(uint8_t*)0x7fff001feddc = 0x47;
    *(uint8_t*)0x7fff001feddb = 0x91;
    *(uint8_t*)0x7fff001fedda = 0xd3;
    *(uint8_t*)0x7fff001fedd9 = 0x9c;
    *(uint64_t*)0x7fff001fedd8 = v5842;

    // 0x1429e02b9: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0xb2;

    // 0x1429e02c7: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x4f;
    *(uint8_t*)0x7fff001fed8e = 0x7f;
    *(uint8_t*)0x7fff001fed8d = 0xe7;
    *(uint8_t*)0x7fff001fed8c = 0xa0;
    *(uint8_t*)0x7fff001fed8b = 0x86;
    *(uint8_t*)0x7fff001fed8a = 0x8a;
    *(uint8_t*)0x7fff001fed89 = 0x90;
    *(uint64_t*)0x7fff001fed88 = v4475;

    // 0x1429e02e6: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6208;

    // 0x1429e0357: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc;
    *(uint8_t*)0x7fff001fee0e = 0xd;
    *(uint8_t*)0x7fff001fee0d = 0x55;
    *(uint8_t*)0x7fff001fee0c = 0xc7;
    *(uint8_t*)0x7fff001fee0b = 0x58;
    *(uint8_t*)0x7fff001fee0a = 0x10;
    *(uint8_t*)0x7fff001fee09 = 0x18;
    *(uint64_t*)0x7fff001fee08 = v6376;

    // 0x1429e0380: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6442;

    // 0x1429e03f3: cmp r8, r11
    *(bytes<0>*)<sym> = v6560;

    // 0x1429e03fc: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e0480: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6724;

    // 0x1429e0487: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t320;
    *(uint8_t*)0x7fff001fedae = t321;
    *(uint8_t*)0x7fff001fedad = t322;
    *(uint8_t*)0x7fff001fedac = t323;
    *(uint8_t*)0x7fff001fedab = t324;
    *(uint8_t*)0x7fff001fedaa = t325;
    *(uint8_t*)0x7fff001feda9 = t326;
    *(uint64_t*)0x7fff001feda8 = v6850;

    // 0x1429e04ea: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6981;

    // 0x1429e04f1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7001;

    // 0x1429e0541: or eax, r14d
    *(bytes<0>*)<sym> = t327;

    // 0x1429e0544: cmp r10, r11
    *(bytes<0>*)<sym> = t328;

    // 0x1429e0547: adc edi, r14d
    *(bytes<0>*)<sym> = t329;

    // 0x1429e0557: cmp r10, r8
    *(bytes<0>*)<sym> = v7076;

    // 0x1429e055a: sbb edi, eax
    *(bytes<0>*)<sym> = t330;

    // 0x1429e05d1: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = 0xc;
    *(uint8_t*)0x7fff001fee46 = 0xd;
    *(uint8_t*)0x7fff001fee45 = 0x55;
    *(uint8_t*)0x7fff001fee44 = 0xc7;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0x10;
    *(uint8_t*)0x7fff001fee41 = 0x18;
    *(uint64_t*)0x7fff001fee40 = v7283;

    // 0x1429e05d4: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6730;

    // 0x1429e05df: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t331;
    *(uint8_t*)0x7fff001fee76 = t332;
    *(uint8_t*)0x7fff001fee75 = t333;
    *(uint8_t*)0x7fff001fee74 = t334;
    *(uint8_t*)0x7fff001fee73 = t335;
    *(uint8_t*)0x7fff001fee72 = t336;
    *(uint8_t*)0x7fff001fee71 = t337;
    *(uint64_t*)0x7fff001fee70 = v7307;

    // 0x1429e05e3: mov qword ptr [r11 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7032;

    // 0x1429e05ea: mov qword ptr [r11 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t338;
    *(uint8_t*)0x7fff001fef2e = t339;
    *(uint8_t*)0x7fff001fef2d = t340;
    *(uint8_t*)0x7fff001fef2c = t341;
    *(uint8_t*)0x7fff001fef2b = t342;
    *(uint8_t*)0x7fff001fef2a = t343;
    *(uint8_t*)0x7fff001fef29 = t344;
    *(uint64_t*)0x7fff001fef28 = v7220;

    // 0x1429e05f1: mov qword ptr [r11 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0xe4;
    *(uint8_t*)0x7fff001fef36 = 0x74;
    *(uint8_t*)0x7fff001fef35 = 0x44;
    *(uint8_t*)0x7fff001fef34 = 0x77;
    *(uint8_t*)0x7fff001fef33 = 0xb2;
    *(uint8_t*)0x7fff001fef32 = 0x4d;
    *(uint8_t*)0x7fff001fef31 = 0xe7;
    *(uint64_t*)0x7fff001fef30 = v7246;

    // 0x1429e0600: movzx eax, al
    *(bytes<0>*)<sym> = t345;
    *(bytes<0>*)<sym> = t346;

    // 0x1429e0629: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v7396;

    // 0x1429e064e: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
    *(uint64_t*)0x7fff001fef40 = v7450;

    // 0x1429e067e: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v7506;

    // 0x1429e07d4: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7931;

    // 0x1429e084a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8116;

    // 0x1429e08a9: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8215;

    // 0x1429e08bb: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8234;

    // 0x1429e08cd: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8247;

    // 0x1429e08e2: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8262;

    // 0x1403fbca5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x1403fbcaa;

    // 0x1403fbcb2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x1403fbcb6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t368;
    *(uint8_t*)0x7fff001feff6 = t369;
    *(uint8_t*)0x7fff001feff5 = t370;
    *(uint8_t*)0x7fff001feff4 = t371;
    *(uint8_t*)0x7fff001feff3 = t372;
    *(uint8_t*)0x7fff001feff2 = t373;
    *(uint8_t*)0x7fff001feff1 = t374;
    *(uint64_t*)0x7fff001feff0 = v8517;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8525;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8557;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t375;
    *(uint8_t*)0x7fff001fefde = t376;
    *(uint8_t*)0x7fff001fefdd = t377;
    *(uint8_t*)0x7fff001fefdc = t378;
    *(uint8_t*)0x7fff001fefdb = t379;
    *(uint8_t*)0x7fff001fefda = t380;
    *(uint8_t*)0x7fff001fefd9 = t381;
    *(uint64_t*)0x7fff001fefd8 = v8555;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;
```
