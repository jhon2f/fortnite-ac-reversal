# Devirtualized pseudocode — chain driver_14046171d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046171d` |
| seed | `0x184bef0e9e351d7d` |
| insns_emulated | `4000` |
| expected_insns | `1303` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9778289a962e2a74` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1272 |
| raw mem_writes | 6464 |
| stmts after lifting | 2614 |
| constant-only writes before fold | 1615 |
| constant-only writes after fold  | 1615 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 951 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xf7f81bbe0fdec514
   rcx = 0x8dd7755e3805caa7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x9778289a962e2a76
```

## CSE common sub-expressions

```
    t1 = (v5903 ^ v5899)
    t2 = (v5905 * v5899)
    t3 = (v5916 >> 0x3c)
    t4 = (v5925 >> 0x20)
    t5 = (v5927 >> (zext<64>(extract<7:0>(v5918)) & 0x3f))
    t6 = (v5934 ^ v5912)
    t7 = (v5950 ^ v5948)
    t8 = (v5952 * v5948)
    t9 = (v5963 >> 0x3c)
   t10 = (v5972 >> 0x20)
   t11 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
   t12 = (v5941 * v5899)
   t13 = (v5981 ^ v5959)
   t14 = (v5992 * v5948)
   t15 = (v5999 ^ v5988)
   t16 = (v6012 ^ v6010)
   t17 = (v6014 * v6010)
   t18 = (v6025 >> 0x3c)
   t19 = (v6034 >> 0x20)
   t20 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
   t21 = (v6050 ^ v6003)
   t22 = (v6043 ^ v6021)
   t23 = (v6059 * v6010)
   t24 = (v6066 ^ v5988)
   t25 = (v6077 ^ v6070)
   t26 = (v6079 | v6052)
   t27 = (v5901 ^ v6093)
   t28 = (v6095 * v6093)
   t29 = (v6106 >> 0x3c)
   t30 = (v6115 >> 0x20)
   t31 = (v6117 >> (zext<64>(extract<7:0>(v6108)) & 0x3f))
   t32 = (v6124 ^ v6102)
   t33 = (v6131 * v6093)
   t34 = (v6138 ^ v5988)
   t35 = (v6149 ^ v6142)
   t36 = (v6151 | v6086)
   t37 = concat(0x0, ((v6197 == 0) ? 0x1 : 0x0))
   t38 = zext<?>(v6203)
   t39 = zext<?>(v6213)
   t40 = zext<?>(v6221)
   t41 = (v6354 * v6229)
   t42 = (v6397 - v6391)
   t43 = (v6413 + v6405)
   t44 = (v6520 - v6391)
   t45 = (v6528 - v6516)
   t46 = (v6600 + v6536)
   t47 = (v6995 - v6391)
   t48 = (v7003 - v6516)
   t49 = (v7011 - v6694)
   t50 = (v7027 + v7019)
   t51 = (v7045 + v6391)
   t52 = (v7053 + v6516)
   t53 = (v7061 + v6694)
   t54 = (v7077 + v7069)
   t55 = (v7079 + v7087)
   t56 = (v7300 - v7231)
   t57 = (v7334 + v7231)
   t58 = (v7440 - v7334)
   t59 = (v7470 * v7450)
   t60 = (v7448 + v7472)
   t61 = -(v7472)
   t62 = (v7450 - v7472)
   t63 = (v7476 + v7509)
   t64 = (v7492 - v7509)
   t65 = (v7586 + v7526)
   t66 = (v7797 - v7762)
   t67 = (v7827 | v7468)
   t68 = (v7836 | v7584)
   t69 = (v7815 * v7843)
   t70 = (v7861 + v7807)
   t71 = (v8163 - v8128)
   t72 = (v8173 * v7843)
   t73 = (v8185 + v8128)
   t74 = concat(extract<63:8>(v8212), 0x0)
   t75 = (v8459 - v8461)
   t76 = (v8471 + v8461)
   t77 = (v8496 - v8498)
   t78 = (v8508 + v8498)
   t79 = (v8522 - v8512)
   t80 = (v8579 + v8529)
   t81 = (v8581 * v8332)
   t82 = (v8665 + v8512)
   t83 = (v8679 - v8669)
   t84 = (v8733 + v8683)
   t85 = (v8827 - v8669)
   t86 = (v8831 - v8823)
   t87 = (v8847 + v8839)
   t88 = (v8814 - v8669)
   t89 = (v8863 - v8823)
   t90 = (v8871 - v8859)
   t91 = (v8887 + v8879)
   t92 = (v8823 + v8669)
   t93 = (v8897 + v8859)
   t94 = (v8905 + v8915)
   t95 = (v8988 * v7843)
   t96 = (v8452 - v9019)
   t97 = (v9029 + v9019)
   t98 = (v9203 * v8332)
   t99 = (v9193 - v9205)
  t100 = (v9185 + v9209)
  t101 = (v9209 - v9225)
  t102 = (v9229 + v9201)
  t103 = (v9257 + v9205)
  t104 = (v9265 + v9225)
  t105 = (v9273 + v9245)
  t106 = (v9289 + v9281)
  t107 = (v9291 + v7091)
  t108 = (v9463 * v9461)
  t109 = (v9469 >> 0x20)
  t110 = (v9478 >> 0x3c)
  t111 = (v9471 >> (zext<64>(extract<7:0>(v9480)) & 0x3f))
  t112 = (v9487 ^ v9465)
  t113 = (v9494 * v9461)
  t114 = (v9501 ^ v9459)
  t115 = (v9512 * v9505)
  t116 = (v9518 ^ v9459)
  t117 = (v9520 ^ v9514)
  t118 = (v9534 * v9505)
  t119 = (v9540 ^ v9536)
  t120 = (v9549 * v9505)
  t121 = (v9555 - v9551)
  t122 = extract<63:56>(v2048)
  t123 = extract<55:48>(v2048)
  t124 = extract<47:40>(v2048)
  t125 = extract<39:32>(v2048)
  t126 = extract<31:24>(v2048)
  t127 = extract<23:16>(v2048)
  t128 = extract<15:8>(v2048)
  t129 = extract<63:56>(v2050)
  t130 = extract<55:48>(v2050)
  t131 = extract<47:40>(v2050)
  t132 = extract<39:32>(v2050)
  t133 = extract<31:24>(v2050)
  t134 = extract<23:16>(v2050)
  t135 = extract<15:8>(v2050)
  t136 = extract<63:56>(v2054)
  t137 = extract<55:48>(v2054)
  t138 = extract<47:40>(v2054)
  t139 = extract<39:32>(v2054)
  t140 = extract<31:24>(v2054)
  t141 = extract<23:16>(v2054)
  t142 = extract<15:8>(v2054)
  t143 = extract<63:56>(v2058)
  t144 = extract<55:48>(v2058)
  t145 = extract<47:40>(v2058)
  t146 = extract<39:32>(v2058)
  t147 = extract<31:24>(v2058)
  t148 = extract<23:16>(v2058)
  t149 = extract<15:8>(v2058)
  t150 = extract<63:56>(v2056)
  t151 = extract<55:48>(v2056)
  t152 = extract<47:40>(v2056)
  t153 = extract<39:32>(v2056)
  t154 = extract<31:24>(v2056)
  t155 = extract<23:16>(v2056)
  t156 = extract<15:8>(v2056)
  t157 = extract<63:56>(v2051)
  t158 = extract<55:48>(v2051)
  t159 = extract<47:40>(v2051)
  t160 = extract<39:32>(v2051)
  t161 = extract<31:24>(v2051)
  t162 = extract<23:16>(v2051)
  t163 = extract<15:8>(v2051)
  t164 = extract<63:56>(v2053)
  t165 = extract<55:48>(v2053)
  t166 = extract<47:40>(v2053)
  t167 = extract<39:32>(v2053)
  t168 = extract<31:24>(v2053)
  t169 = extract<23:16>(v2053)
  t170 = extract<15:8>(v2053)
  t171 = extract<63:56>(v2055)
  t172 = extract<55:48>(v2055)
  t173 = extract<47:40>(v2055)
  t174 = extract<39:32>(v2055)
  t175 = extract<31:24>(v2055)
  t176 = extract<23:16>(v2055)
  t177 = extract<15:8>(v2055)
  t178 = extract<63:56>(v2057)
  t179 = extract<55:48>(v2057)
  t180 = extract<47:40>(v2057)
  t181 = extract<39:32>(v2057)
  t182 = extract<31:24>(v2057)
  t183 = extract<23:16>(v2057)
  t184 = extract<15:8>(v2057)
  t185 = extract<63:56>(v2403)
  t186 = extract<55:48>(v2403)
  t187 = extract<47:40>(v2403)
  t188 = extract<39:32>(v2403)
  t189 = extract<31:24>(v2403)
  t190 = extract<23:16>(v2403)
  t191 = extract<15:8>(v2403)
  t192 = extract<63:56>(v2059)
  t193 = extract<55:48>(v2059)
  t194 = extract<47:40>(v2059)
  t195 = extract<39:32>(v2059)
  t196 = extract<31:24>(v2059)
  t197 = extract<23:16>(v2059)
  t198 = extract<15:8>(v2059)
  t199 = extract<63:56>(v2049)
  t200 = extract<55:48>(v2049)
  t201 = extract<47:40>(v2049)
  t202 = extract<39:32>(v2049)
  t203 = extract<31:24>(v2049)
  t204 = extract<23:16>(v2049)
  t205 = extract<15:8>(v2049)
  t206 = extract<63:56>(v2805)
  t207 = extract<55:48>(v2805)
  t208 = extract<47:40>(v2805)
  t209 = extract<39:32>(v2805)
  t210 = extract<31:24>(v2805)
  t211 = extract<23:16>(v2805)
  t212 = extract<15:8>(v2805)
  t213 = extract<63:56>(v2971)
  t214 = extract<55:48>(v2971)
  t215 = extract<47:40>(v2971)
  t216 = extract<39:32>(v2971)
  t217 = extract<31:24>(v2971)
  t218 = extract<23:16>(v2971)
  t219 = extract<15:8>(v2971)
  t220 = extract<63:56>(v3010)
  t221 = extract<55:48>(v3010)
  t222 = extract<47:40>(v3010)
  t223 = extract<39:32>(v3010)
  t224 = extract<31:24>(v3010)
  t225 = extract<23:16>(v3010)
  t226 = extract<15:8>(v3010)
  t227 = extract<63:56>(v3023)
  t228 = extract<55:48>(v3023)
  t229 = extract<47:40>(v3023)
  t230 = extract<39:32>(v3023)
  t231 = extract<31:24>(v3023)
  t232 = extract<23:16>(v3023)
  t233 = extract<15:8>(v3023)
  t234 = extract<63:56>(v3036)
  t235 = extract<55:48>(v3036)
  t236 = extract<47:40>(v3036)
  t237 = extract<39:32>(v3036)
  t238 = extract<31:24>(v3036)
  t239 = extract<23:16>(v3036)
  t240 = extract<15:8>(v3036)
  t241 = extract<63:56>(v3049)
  t242 = extract<55:48>(v3049)
  t243 = extract<47:40>(v3049)
  t244 = extract<39:32>(v3049)
  t245 = extract<31:24>(v3049)
  t246 = extract<23:16>(v3049)
  t247 = extract<15:8>(v3049)
  t248 = extract<63:56>(v3062)
  t249 = extract<55:48>(v3062)
  t250 = extract<47:40>(v3062)
  t251 = extract<39:32>(v3062)
  t252 = extract<31:24>(v3062)
  t253 = extract<23:16>(v3062)
  t254 = extract<15:8>(v3062)
  t255 = extract<63:56>(v3075)
  t256 = extract<55:48>(v3075)
  t257 = extract<47:40>(v3075)
  t258 = extract<39:32>(v3075)
  t259 = extract<31:24>(v3075)
  t260 = extract<23:16>(v3075)
  t261 = extract<15:8>(v3075)
  t262 = (extract<31:0>(v6201) & 0x1)
  t263 = (v6203 & 0x1)
  t264 = (v6213 & 0x1)
  t265 = extract<63:56>(v6222)
  t266 = extract<55:48>(v6222)
  t267 = extract<47:40>(v6222)
  t268 = extract<39:32>(v6222)
  t269 = extract<31:24>(v6221)
  t270 = extract<23:16>(v6221)
  t271 = extract<15:8>(v6221)
  t272 = extract<63:56>(v7091)
  t273 = extract<55:48>(v7091)
  t274 = extract<47:40>(v7091)
  t275 = extract<39:32>(v7091)
  t276 = extract<31:24>(v7091)
  t277 = extract<23:16>(v7091)
  t278 = extract<15:8>(v7091)
  t279 = extract<63:56>(v7843)
  t280 = extract<55:48>(v7843)
  t281 = extract<47:40>(v7843)
  t282 = extract<39:32>(v7843)
  t283 = extract<31:24>(v7843)
  t284 = extract<23:16>(v7843)
  t285 = extract<15:8>(v7843)
  t286 = extract<63:56>(v7865)
  t287 = extract<55:48>(v7865)
  t288 = extract<47:40>(v7865)
  t289 = extract<39:32>(v7865)
  t290 = extract<31:24>(v7865)
  t291 = extract<23:16>(v7865)
  t292 = extract<15:8>(v7865)
  t293 = extract<63:56>(v8212)
  t294 = extract<55:48>(v8212)
  t295 = extract<47:40>(v8212)
  t296 = extract<39:32>(v8212)
  t297 = extract<31:24>(v8212)
  t298 = extract<23:16>(v8212)
  t299 = extract<15:8>(v8212)
  t300 = extract<63:56>(v7590)
  t301 = extract<55:48>(v7590)
  t302 = extract<47:40>(v7590)
  t303 = extract<39:32>(v7590)
  t304 = extract<31:24>(v7590)
  t305 = extract<23:16>(v7590)
  t306 = extract<15:8>(v7590)
  t307 = extract<63:56>(v8236)
  t308 = extract<55:48>(v8236)
  t309 = extract<47:40>(v8236)
  t310 = extract<39:32>(v8236)
  t311 = extract<31:24>(v8236)
  t312 = extract<23:16>(v8236)
  t313 = extract<15:8>(v8236)
  t314 = extract<63:56>(v8193)
  t315 = extract<55:48>(v8193)
  t316 = extract<47:40>(v8193)
  t317 = extract<39:32>(v8193)
  t318 = extract<31:24>(v8193)
  t319 = extract<23:16>(v8193)
  t320 = extract<15:8>(v8193)
  t321 = extract<63:56>(v8475)
  t322 = extract<55:48>(v8475)
  t323 = extract<47:40>(v8475)
  t324 = extract<39:32>(v8475)
  t325 = extract<31:24>(v8475)
  t326 = extract<23:16>(v8475)
  t327 = extract<15:8>(v8475)
  t328 = extract<63:56>(v8919)
  t329 = extract<55:48>(v8919)
  t330 = extract<47:40>(v8919)
  t331 = extract<39:32>(v8919)
  t332 = extract<31:24>(v8919)
  t333 = extract<23:16>(v8919)
  t334 = extract<15:8>(v8919)
  t335 = extract<63:56>(v9000)
  t336 = extract<55:48>(v9000)
  t337 = extract<47:40>(v9000)
  t338 = extract<39:32>(v9000)
  t339 = extract<31:24>(v9000)
  t340 = extract<23:16>(v9000)
  t341 = extract<15:8>(v9000)
  t342 = extract<63:56>(v9033)
  t343 = extract<55:48>(v9033)
  t344 = extract<47:40>(v9033)
  t345 = extract<39:32>(v9033)
  t346 = extract<31:24>(v9033)
  t347 = extract<23:16>(v9033)
  t348 = extract<15:8>(v9033)
  t349 = extract<63:56>(v9355)
  t350 = extract<55:48>(v9355)
  t351 = extract<47:40>(v9355)
  t352 = extract<39:32>(v9355)
  t353 = extract<31:24>(v9355)
  t354 = extract<23:16>(v9355)
  t355 = extract<15:8>(v9355)
  t356 = extract<63:56>(v9387)
  t357 = extract<55:48>(v9387)
  t358 = extract<47:40>(v9387)
  t359 = extract<39:32>(v9387)
  t360 = extract<31:24>(v9387)
  t361 = extract<23:16>(v9387)
  t362 = extract<15:8>(v9387)
  t363 = extract<63:56>(v9385)
  t364 = extract<55:48>(v9385)
  t365 = extract<47:40>(v9385)
  t366 = extract<39:32>(v9385)
  t367 = extract<31:24>(v9385)
  t368 = extract<23:16>(v9385)
  t369 = extract<15:8>(v9385)
  t370 = extract<7:0>(v9551)
  t371 = (0x2 * extract<7:0>(v9551))
  t372 = (0x3 * extract<7:0>(v9551))
  t373 = (0x4 * extract<7:0>(v9551))
  t374 = (0x5 * extract<7:0>(v9551))
  t375 = (0x6 * extract<7:0>(v9551))
  t376 = (0x7 * extract<7:0>(v9551))
  t377 = (0x8 * extract<7:0>(v9551))
  t378 = (0x9 * extract<7:0>(v9551))
  t379 = (0xa * extract<7:0>(v9551))
  t380 = (0xb * extract<7:0>(v9551))
  t381 = (0xc * extract<7:0>(v9551))
  t382 = (0xd * extract<7:0>(v9551))
  t383 = (0xe * extract<7:0>(v9551))
  t384 = (0xf * extract<7:0>(v9551))
  t385 = (0x10 * extract<7:0>(v9551))
  t386 = (0x11 * extract<7:0>(v9551))
  t387 = (0x12 * extract<7:0>(v9551))
  t388 = (0x13 * extract<7:0>(v9551))
  t389 = (0x14 * extract<7:0>(v9551))
  t390 = (0x15 * extract<7:0>(v9551))
  t391 = (0x16 * extract<7:0>(v9551))
  t392 = (0x17 * extract<7:0>(v9551))
  t393 = (0x18 * extract<7:0>(v9551))
  t394 = (0x19 * extract<7:0>(v9551))
  t395 = (0x1a * extract<7:0>(v9551))
  t396 = (0x1b * extract<7:0>(v9551))
  t397 = (0x1c * extract<7:0>(v9551))
  t398 = (0x1d * extract<7:0>(v9551))
  t399 = (0x1e * extract<7:0>(v9551))
  t400 = (0x1f * extract<7:0>(v9551))
  t401 = (0x20 * extract<7:0>(v9551))
  t402 = (0x21 * extract<7:0>(v9551))
  t403 = (0x22 * extract<7:0>(v9551))
  t404 = (0x23 * extract<7:0>(v9551))
  t405 = (0x24 * extract<7:0>(v9551))
  t406 = (0x25 * extract<7:0>(v9551))
  t407 = (0x26 * extract<7:0>(v9551))
  t408 = (0x27 * extract<7:0>(v9551))
  t409 = (0x28 * extract<7:0>(v9551))
  t410 = (0x29 * extract<7:0>(v9551))
  t411 = (0x2a * extract<7:0>(v9551))
  t412 = (0x2b * extract<7:0>(v9551))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426d2775: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dc89d0: mov rbp, rsp
    rbp = v2770;

    // 0x141dc89da: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141dc89e5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141dc89fa: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141dc8a02: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141dc8a3b: mov rbx, rsi
    rbx = v2875;

    // 0x141dc8a45: mov rax, rdx
    rax = v2879;

    // 0x141dc8a48: mov r11, rdx
    r11 = v2879;

    // 0x141dc8a4e: mov rdx, rax
    rdx = v2885;

    // 0x141dc8a61: imul rsi, rbx
    rsi = v2905;

    // 0x141dc8a8f: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141dc8a9e: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141dc8aad: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141dc8ab9: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141dc8ac8: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141dc8ad7: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141dc8ae6: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141dc8af5: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141dc8b01: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141dc8b1e: mov rcx, rax
    rcx = v2885;

    // 0x141dc8b31: imul rdx, rbx
    rdx = v3113;

    // 0x141dc8b46: mov rdx, rax
    rdx = v2885;

    // 0x141dc8b59: imul rsi, rbx
    rsi = v3157;

    // 0x141dc8b9e: imul rcx, rbx
    rcx = v3235;

    // 0x141dc8ba6: mov rsi, r10
    rsi = v2831;

    // 0x141dc8bb0: mov rcx, r10
    rcx = v2831;

    // 0x141dc8bd7: imul rcx, rbx
    rcx = v3311;

    // 0x141dc8bdb: mov r14, rbx
    r14 = v2877;

    // 0x141dc8be3: mov rbx, r11
    rbx = v2883;

    // 0x141dc8bf3: mov r13, r8
    r13 = v2833;

    // 0x141dc8c04: mov rcx, rax
    rcx = v3351;

    // 0x141dc8c07: mov r11, rax
    r11 = v3351;

    // 0x141dc8c11: mov rax, rcx
    rax = v3357;

    // 0x141dc8c21: mov rdi, rdx
    rdi = v3325;

    // 0x141dc8c24: xor rdi, rsi
    rdi = v3386;

    // 0x141dc8c2b: mov rcx, rdi
    rcx = v3397;

    // 0x141dc8c32: mov r8, rdi
    r8 = v3397;

    // 0x141dc8c5e: mov rsi, rdx
    rsi = v3325;

    // 0x141dc8c61: mov r15, rdx
    r15 = v3325;

    // 0x141dc8c64: xor rsi, rax
    rsi = v3458;

    // 0x141dc8c6b: mov rcx, rsi
    rcx = v3471;

    // 0x141dc8c72: mov rdi, rsi
    rdi = v3471;

    // 0x141dc8c83: mov rdx, r8
    rdx = v3454;

    // 0x141dc8ca0: mov rdi, r15
    rdi = v3462;

    // 0x141dc8caa: xor rdi, rax
    rdi = v3529;

    // 0x141dc8cb1: mov rcx, rdi
    rcx = v3551;

    // 0x141dc8cb8: mov r8, rdi
    r8 = v3551;

    // 0x141dc8cdf: or rcx, rsi
    rcx = v3522;

    // 0x141dc8cf6: mov rdi, r15
    rdi = v3462;

    // 0x141dc8cf9: xor rdi, rsi
    rdi = v3645;

    // 0x141dc8d00: mov rcx, rdi
    rcx = v3656;

    // 0x141dc8d07: mov r8, rdi
    r8 = v3656;

    // 0x141dc8d49: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2984;

    // 0x141dc8d50: mov rdx, r11
    rdx = v3355;

    // 0x141dc8d59: mov rcx, r12
    rcx = v3727;

    // 0x141dc8d60: imul rcx, r9
    rcx = v3428;

    // 0x141dc8d64: mov rax, qword ptr [rbp - 0x10]
    rax = v3273;

    // 0x141dc8d7f: imul rcx, r14
    rcx = v3811;

    // 0x141dc8d83: mov r13, r14
    r13 = v3323;

    // 0x141dc8d8a: mov r8, rbx
    r8 = v3327;

    // 0x141dc8d9a: mov r11, rax
    r11 = v3838;

    // 0x141dc8d9d: xor r11, r9
    r11 = v3840;

    // 0x141dc8da4: mov rcx, r11
    rcx = v3851;

    // 0x141dc8dab: mov rbx, r11
    rbx = v3851;

    // 0x141dc8dc9: mov r14, rbx
    r14 = v3897;

    // 0x141dc8dd6: mov r9, rax
    r9 = v3838;

    // 0x141dc8dd9: xor r9, rsi
    r9 = v3903;

    // 0x141dc8de0: mov rcx, r9
    rcx = v3914;

    // 0x141dc8de7: mov r11, r9
    r11 = v3914;

    // 0x141dc8df8: mov rbx, rdx
    rbx = v3745;

    // 0x141dc8dfe: mov rdx, r8
    rdx = v3836;

    // 0x141dc8e24: mov r11, rax
    r11 = v3838;

    // 0x141dc8e2e: xor r11, rsi
    r11 = v4002;

    // 0x141dc8e35: mov rcx, r11
    rcx = v4024;

    // 0x141dc8e3c: mov r15, r11
    r15 = v4024;

    // 0x141dc8e61: or r9, r8
    r9 = v4084;

    // 0x141dc8e72: xor rax, r9
    rax = v4100;

    // 0x141dc8e79: mov rcx, rax
    rcx = v4109;

    // 0x141dc8e80: mov r15, rax
    r15 = v4109;

    // 0x141dc8eb1: or rax, r12
    rax = v3727;

    // 0x141dc8eb4: imul rax, rdi
    rax = v3882;

    // 0x141dc8ebb: imul rax, r13
    rax = v4198;

    // 0x141dc8ecd: mov rax, rcx
    rax = v4210;

    // 0x141dc8ed0: mov rdx, rcx
    rdx = v4210;

    // 0x141dc8ed3: xor rax, rdi
    rax = v4212;

    // 0x141dc8eda: mov rcx, rax
    rcx = v4225;

    // 0x141dc8ee1: mov r13, rax
    r13 = v4225;

    // 0x141dc8ee8: shr r13, cl
    r13 = v4240;

    // 0x141dc8ef8: mov r15, rdx
    r15 = v4216;

    // 0x141dc8efb: mov rsi, rdx
    rsi = v4216;

    // 0x141dc8efe: xor r15, rax
    r15 = v4261;

    // 0x141dc8f05: mov rcx, r15
    rcx = v4274;

    // 0x141dc8f0c: mov rbx, r15
    rbx = v4274;

    // 0x141dc8f13: shr rbx, cl
    rbx = v4289;

    // 0x141dc8f42: mov rax, rsi
    rax = v4265;

    // 0x141dc8f45: mov r11, rsi
    r11 = v4265;

    // 0x141dc8f4f: xor rax, rdx
    rax = v4343;

    // 0x141dc8f56: mov rcx, rax
    rcx = v4367;

    // 0x141dc8f5d: mov rbx, rax
    rbx = v4367;

    // 0x141dc8f8f: mov rax, r11
    rax = v4347;

    // 0x141dc8f92: xor rax, rsi
    rax = v4432;

    // 0x141dc8f99: mov rcx, rax
    rcx = v4443;

    // 0x141dc8fa0: mov rbx, rax
    rbx = v4443;

    // 0x141dc8faa: or rdx, rdi
    rdx = v4334;

    // 0x141dc8fd3: or rax, rdx
    rax = v4472;

    // 0x141dc8fdb: or r9, r8
    r9 = v4084;

    // 0x141dc8fe1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3989;

    // 0x141dc8feb: or rbx, rcx
    rbx = v4558;

    // 0x141dc8fee: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2831;

    // 0x141dc9016: mov r11, rbx
    r11 = v4576;

    // 0x141dc9019: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3428;

    // 0x141dc901d: imul r11, rdx
    r11 = v4629;

    // 0x141dc9026: imul r10, rax
    r10 = v4605;

    // 0x141dc9034: mov r8, qword ptr [rbp - 0x20]
    r8 = v3727;

    // 0x141dc9038: imul r10, r8
    r10 = v4656;

    // 0x141dc9049: mov r10, qword ptr [rbp - 0x90]
    r10 = v2833;

    // 0x141dc9053: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3357;

    // 0x141dc9074: mov rcx, rbx
    rcx = v4576;

    // 0x141dc9077: imul rcx, rdi
    rcx = v4709;

    // 0x141dc907f: imul rdx, rax
    rdx = v4733;

    // 0x141dc9090: imul rdx, r8
    rdx = v4755;

    // 0x141dc90b5: mov r10, rcx
    r10 = v4800;

    // 0x141dc90b8: mov r15, rcx
    r15 = v4800;

    // 0x141dc90bb: xor r10, r14
    r10 = v4802;

    // 0x141dc90c2: mov rcx, r10
    rcx = v4815;

    // 0x141dc90c9: mov rdi, r10
    rdi = v4815;

    // 0x141dc90f1: mov r10, r15
    r10 = v4806;

    // 0x141dc90f4: xor r10, r14
    r10 = v4865;

    // 0x141dc90fb: mov rcx, r10
    rcx = v4876;

    // 0x141dc9102: mov rdx, r10
    rdx = v4876;

    // 0x141dc9113: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3323;

    // 0x141dc9117: imul r11, rcx
    r11 = v4678;

    // 0x141dc911f: imul r9, rcx
    r9 = v4775;

    // 0x141dc914d: mov r10, r15
    r10 = v4806;

    // 0x141dc9150: xor r10, rdi
    r10 = v4984;

    // 0x141dc9157: mov rcx, r10
    rcx = v4995;

    // 0x141dc915e: mov r14, r10
    r14 = v4995;

    // 0x141dc918b: or rcx, r9
    rcx = v4964;

    // 0x141dc919c: mov r10, r15
    r10 = v4806;

    // 0x141dc91a6: xor r10, r9
    r10 = v5087;

    // 0x141dc91ad: mov rcx, r10
    rcx = v5109;

    // 0x141dc91b4: mov r14, r10
    r14 = v5109;

    // 0x141dc91f7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2833;

    // 0x141dc9204: mov r10, qword ptr [rbp - 0x28]
    r10 = v3357;

    // 0x141dc9225: imul rbx, rcx
    rbx = v5233;

    // 0x141dc9229: imul rax, r10
    rax = v5243;

    // 0x141dc9230: imul r8, r9
    r8 = v4846;

    // 0x141dc9247: imul rax, qword ptr [rbp - 0x20]
    rax = v5298;

    // 0x141dc924f: mov r11, r10
    r11 = v5318;

    // 0x141dc926c: mov rbx, rdi
    rbx = v5204;

    // 0x141dc9293: mov r10, rcx
    r10 = v5376;

    // 0x141dc92a0: mov rdi, r15
    rdi = v4806;

    // 0x141dc92a3: xor rdi, rax
    rdi = v5386;

    // 0x141dc92aa: mov rcx, rdi
    rcx = v5397;

    // 0x141dc92b1: mov r8, rdi
    r8 = v5397;

    // 0x141dc92bb: mov r15, qword ptr [rbp - 0x30]
    r15 = v3323;

    // 0x141dc92bf: imul rsi, r15
    rsi = v5358;

    // 0x141dc92e4: imul rax, r9
    rax = v5471;

    // 0x141dc92f2: mov r10, qword ptr [rbp - 0x58]
    r10 = v2997;

    // 0x141dc92f6: mov rdi, r10
    rdi = v5485;

    // 0x141dc92f9: xor rdi, rsi
    rdi = v5483;

    // 0x141dc9300: mov rcx, rdi
    rcx = v5496;

    // 0x141dc9307: mov rdx, rdi
    rdx = v5496;

    // 0x141dc930e: shr rdx, cl
    rdx = v5511;

    // 0x141dc931b: mov r9, r10
    r9 = v5485;

    // 0x141dc931e: mov r14, r10
    r14 = v5485;

    // 0x141dc9321: xor r9, r8
    r9 = v5525;

    // 0x141dc9328: mov rcx, r9
    rcx = v5538;

    // 0x141dc932f: mov r10, r9
    r10 = v5538;

    // 0x141dc9361: mov r8, r14
    r8 = v5529;

    // 0x141dc9364: xor r8, rsi
    r8 = v5605;

    // 0x141dc936b: mov rcx, r8
    rcx = v5616;

    // 0x141dc9372: mov r9, r8
    r9 = v5616;

    // 0x141dc9393: imul r11, r15
    r11 = v5326;

    // 0x141dc93b1: mov r8, r14
    r8 = v5529;

    // 0x141dc93b4: xor r8, rdi
    r8 = v5703;

    // 0x141dc93bb: mov rcx, r8
    rcx = v5714;

    // 0x141dc93c2: mov r9, r8
    r9 = v5714;

    // 0x141dc93e9: mov r10, rdi
    r10 = v5778;

    // 0x141dc93f6: mov r8, r14
    r8 = v5529;

    // 0x141dc93f9: xor r8, rdi
    r8 = v5782;

    // 0x141dc9400: mov rcx, r8
    rcx = v5793;

    // 0x141dc9407: mov r9, r8
    r9 = v5793;

    // 0x141dc943a: add r11, rax
    r11 = v5479;

    // 0x141dc9447: mov r8, qword ptr [rbp - 0x48]
    r8 = v3062;

    // 0x141dc944b: mov rsi, r8
    rsi = v5901;

    // 0x141dc944e: xor rsi, rdx
    rsi = t1;

    // 0x141dc9451: imul rsi, rdx
    rsi = t2;

    // 0x141dc9455: mov rcx, rsi
    rcx = v5912;

    // 0x141dc9458: shr rcx, 0x3c
    rcx = t3;

    // 0x141dc945c: mov rax, rsi
    rax = v5912;

    // 0x141dc945f: shr rax, 0x20
    rax = t4;

    // 0x141dc9463: shr rax, cl
    rax = t5;

    // 0x141dc9466: xor rax, rsi
    rax = t6;

    // 0x141dc9473: mov r9, r8
    r9 = v5901;

    // 0x141dc9476: xor r9, rdi
    r9 = t7;

    // 0x141dc9479: imul r9, rdi
    r9 = t8;

    // 0x141dc947d: mov rcx, r9
    rcx = v5959;

    // 0x141dc9480: shr rcx, 0x3c
    rcx = t9;

    // 0x141dc9484: mov rsi, r9
    rsi = v5959;

    // 0x141dc9487: shr rsi, 0x20
    rsi = t10;

    // 0x141dc948b: shr rsi, cl
    rsi = t11;

    // 0x141dc948e: imul rax, rdx
    rax = t12;

    // 0x141dc9492: xor rsi, r9
    rsi = t13;

    // 0x141dc9495: imul rsi, rdi
    rsi = t14;

    // 0x141dc9499: xor rsi, rax
    rsi = t15;

    // 0x141dc94a6: mov rdi, r8
    rdi = v5901;

    // 0x141dc94a9: xor rdi, rdx
    rdi = t16;

    // 0x141dc94ac: imul rdi, rdx
    rdi = t17;

    // 0x141dc94b0: mov rcx, rdi
    rcx = v6021;

    // 0x141dc94b3: shr rcx, 0x3c
    rcx = t18;

    // 0x141dc94b7: mov r9, rdi
    r9 = v6021;

    // 0x141dc94ba: shr r9, 0x20
    r9 = t19;

    // 0x141dc94be: shr r9, cl
    r9 = t20;

    // 0x141dc94cb: xor rcx, rsi
    rcx = t21;

    // 0x141dc94ce: xor r9, rdi
    r9 = t22;

    // 0x141dc94d1: imul r9, rdx
    r9 = t23;

    // 0x141dc94d5: xor r9, rax
    r9 = t24;

    // 0x141dc94e2: xor rdx, r9
    rdx = t25;

    // 0x141dc94e5: or rdx, rcx
    rdx = t26;

    // 0x141dc94f2: xor r8, rsi
    r8 = t27;

    // 0x141dc94f5: imul r8, rsi
    r8 = t28;

    // 0x141dc94f9: mov rcx, r8
    rcx = v6102;

    // 0x141dc94fc: shr rcx, 0x3c
    rcx = t29;

    // 0x141dc9500: mov rdi, r8
    rdi = v6102;

    // 0x141dc9503: shr rdi, 0x20
    rdi = t30;

    // 0x141dc9507: shr rdi, cl
    rdi = t31;

    // 0x141dc950a: xor rdi, r8
    rdi = t32;

    // 0x141dc950d: imul rdi, rsi
    rdi = t33;

    // 0x141dc9511: xor rdi, rax
    rdi = t34;

    // 0x141dc951e: xor rax, rdi
    rax = t35;

    // 0x141dc9521: mov rsi, r15
    rsi = v5426;

    // 0x141dc9537: imul r12, rbx
    r12 = v6180;

    // 0x141dc953b: or rax, rdx
    rax = t36;

    // 0x141dc9543: setne al
    rax = t37;

    // 0x141dc9546: and eax, esi
    rax = t38;

    // 0x141dc9548: mov r10, r15
    r10 = v5426;

    // 0x141dc954b: and eax, dword ptr [rbp - 0xa4]
    rax = t39;

    // 0x141dc9551: and eax, dword ptr [rbp - 0x70]
    rax = t40;

    // 0x141dc9554: mov r8, rax
    r8 = v6222;

    // 0x141dc9565: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4265;

    // 0x141dc956c: mov rsi, r9
    rsi = v6244;

    // 0x141dc956f: xor rsi, rdx
    rsi = v6242;

    // 0x141dc9576: mov rcx, rsi
    rcx = v6255;

    // 0x141dc957d: mov rax, rsi
    rax = v6255;

    // 0x141dc95a2: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3838;

    // 0x141dc95a9: xor rsi, rdx
    rsi = v6312;

    // 0x141dc95b0: mov rcx, rsi
    rcx = v6323;

    // 0x141dc95b7: mov rdi, rsi
    rdi = v6323;

    // 0x141dc95dd: imul r14, r8
    r14 = t41;

    // 0x141dc95e1: mov rax, rdi
    rax = v6373;

    // 0x141dc95e7: sub rax, r14
    rax = t42;

    // 0x141dc95f4: add r15, rax
    r15 = t43;

    // 0x141dc9601: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3462;

    // 0x141dc9608: mov rdx, rdi
    rdx = v6425;

    // 0x141dc960b: xor rdx, rax
    rdx = v6423;

    // 0x141dc9612: mov rcx, rdx
    rcx = v6436;

    // 0x141dc9619: mov rsi, rdx
    rsi = v6436;

    // 0x141dc9632: mov rax, qword ptr [rbp - 0x18]
    rax = v4558;

    // 0x141dc9636: mov rdx, r10
    rdx = v6211;

    // 0x141dc963f: imul r15, rax
    r15 = v6415;

    // 0x141dc9646: sub rsi, r14
    rsi = t44;

    // 0x141dc9649: sub rsi, r15
    rsi = t45;

    // 0x141dc9653: or r8, rdi
    r8 = v6425;

    // 0x141dc9660: mov rax, r8
    rax = v6553;

    // 0x141dc9663: xor rax, r9
    rax = v6560;

    // 0x141dc966a: mov rcx, rax
    rcx = v6571;

    // 0x141dc9671: mov r10, rax
    r10 = v6571;

    // 0x141dc9685: add rbx, rsi
    rbx = t46;

    // 0x141dc9699: mov rsi, r8
    rsi = v6553;

    // 0x141dc969c: xor rsi, rax
    rsi = v6621;

    // 0x141dc96a3: mov rcx, rsi
    rcx = v6632;

    // 0x141dc96aa: mov r9, rsi
    r9 = v6632;

    // 0x141dc96bb: mov rax, qword ptr [rbp - 0x20]
    rax = v3727;

    // 0x141dc96bf: mov rdi, rdx
    rdi = v6496;

    // 0x141dc96c8: imul rbx, rax
    rbx = v6602;

    // 0x141dc96eb: mov rdx, r8
    rdx = v6553;

    // 0x141dc96ee: xor rdx, rsi
    rdx = v6724;

    // 0x141dc96f5: mov rcx, rdx
    rcx = v6735;

    // 0x141dc96fc: mov r9, rdx
    r9 = v6735;

    // 0x141dc972f: mov rdi, r8
    rdi = v6553;

    // 0x141dc9732: xor rdi, rdx
    rdi = v6808;

    // 0x141dc9739: mov rcx, rdi
    rcx = v6819;

    // 0x141dc9740: mov r9, rdi
    r9 = v6819;

    // 0x141dc9768: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4918;

    // 0x141dc9773: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4933;

    // 0x141dc978a: mov rsi, rcx
    rsi = v6919;

    // 0x141dc979b: xor r8, rax
    r8 = v6939;

    // 0x141dc97a2: mov rcx, r8
    rcx = v6948;

    // 0x141dc97a9: mov rdx, r8
    rdx = v6948;

    // 0x141dc97c0: sub rdx, r14
    rdx = t47;

    // 0x141dc97c3: sub rdx, r15
    rdx = t48;

    // 0x141dc97c6: sub rdx, rbx
    rdx = t49;

    // 0x141dc97d3: add rax, rdx
    rax = t50;

    // 0x141dc97e0: add r11, r14
    r11 = t51;

    // 0x141dc97e3: add r11, r15
    r11 = t52;

    // 0x141dc97e6: add r11, rbx
    r11 = t53;

    // 0x141dc97f3: add rcx, r11
    rcx = t54;

    // 0x141dc97f6: imul rax, rsi
    rax = v7029;

    // 0x141dc97fa: add rcx, rax
    rcx = t55;

    // 0x141dc980b: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2818;

    // 0x141dc9815: add rcx, rcx
    rcx = v7114;

    // 0x141dc9826: mov rdi, rax
    rdi = v7131;

    // 0x141dc9829: sub rax, rcx
    rax = v7131;

    // 0x141dc9839: mov rcx, rbx
    rcx = v7112;

    // 0x141dc9840: mov r8, rbx
    r8 = v7112;

    // 0x141dc986a: mov rax, qword ptr [rbp - 0x10]
    rax = v5058;

    // 0x141dc986e: or rax, qword ptr [rbp - 0xf0]
    rax = v4971;

    // 0x141dc9875: or rax, qword ptr [rbp - 0x50]
    rax = v5822;

    // 0x141dc9879: or rax, qword ptr [rbp - 0xe0]
    rax = v5180;

    // 0x141dc9880: mov rsi, rax
    rsi = v7254;

    // 0x141dc9899: mov r8, rdi
    r8 = v7282;

    // 0x141dc989f: mov r11, qword ptr [rbp - 0x40]
    r11 = v2805;

    // 0x141dc98a3: sub r11, rcx
    r11 = t56;

    // 0x141dc98a6: mov rdx, rsi
    rdx = v7261;

    // 0x141dc98a9: mov r13, rsi
    r13 = v7261;

    // 0x141dc98b0: mov r12, qword ptr [rbp - 0x28]
    r12 = v6160;

    // 0x141dc98b4: or rdx, r12
    rdx = v7325;

    // 0x141dc98b7: imul rdx, r11
    rdx = v7302;

    // 0x141dc98c5: mov r10, rbx
    r10 = v7112;

    // 0x141dc98ce: mov rax, rbx
    rax = v7112;

    // 0x141dc98fc: lea rdi, [rdx + rcx]
    rdi = t57;

    // 0x141dc9900: sub rax, rdx
    rax = t58;

    // 0x141dc9903: mov r8, r11
    r8 = v7302;

    // 0x141dc9909: mov r14, qword ptr [rbp - 0x48]
    r14 = v6222;

    // 0x141dc990d: mov rcx, r14
    rcx = v7468;

    // 0x141dc9910: imul rcx, rax
    rcx = t59;

    // 0x141dc9914: add rdi, rcx
    rdi = t60;

    // 0x141dc9917: sub r8, rcx
    r8 = t61;

    // 0x141dc991a: sub rax, rcx
    rax = t62;

    // 0x141dc991d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6498;

    // 0x141dc9925: imul r8, rcx
    r8 = v7484;

    // 0x141dc9929: mov r15, rcx
    r15 = v7502;

    // 0x141dc9933: add rdi, r8
    rdi = t63;

    // 0x141dc9936: sub rax, r8
    rax = t64;

    // 0x141dc9943: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4806;

    // 0x141dc994a: mov r10, rdx
    r10 = v7544;

    // 0x141dc994d: xor r10, r9
    r10 = v7542;

    // 0x141dc9954: mov rcx, r10
    rcx = v7555;

    // 0x141dc995b: mov r8, r10
    r8 = v7555;

    // 0x141dc9965: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6919;

    // 0x141dc9969: imul rax, rsi
    rax = v7534;

    // 0x141dc996d: add rax, rdi
    rax = t65;

    // 0x141dc9981: xor rdx, r9
    rdx = v7609;

    // 0x141dc9988: mov rcx, rdx
    rcx = v7618;

    // 0x141dc998f: mov rdi, rdx
    rdi = v7618;

    // 0x141dc99bd: mov r9, r8
    r9 = v7676;

    // 0x141dc99cd: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2831;

    // 0x141dc99db: mov rcx, rdx
    rcx = v7695;

    // 0x141dc99ec: mov r9, qword ptr [rbp - 0x100]
    r9 = v5271;

    // 0x141dc99f3: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5432;

    // 0x141dc99fa: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5672;

    // 0x141dc9a2e: mov r11, qword ptr [rbp - 0x98]
    r11 = v2971;

    // 0x141dc9a35: sub r11, r8
    r11 = t66;

    // 0x141dc9a38: add r8, r10
    r8 = v7762;

    // 0x141dc9a3b: sub r11, r10
    r11 = v7799;

    // 0x141dc9a3e: mov r10, r15
    r10 = v7513;

    // 0x141dc9a41: mov rbx, r12
    rbx = v7325;

    // 0x141dc9a47: mov r15, r14
    r15 = v7468;

    // 0x141dc9a4a: or r10, r14
    r10 = t67;

    // 0x141dc9a4d: or r10, rsi
    r10 = t68;

    // 0x141dc9a54: imul r11, r10
    r11 = t69;

    // 0x141dc9a58: add r11, r8
    r11 = t70;

    // 0x141dc9a62: mov r12, qword ptr [rbp - 0x58]
    r12 = v2997;

    // 0x141dc9a66: mov r8, r12
    r8 = v7884;

    // 0x141dc9a70: add r8, qword ptr [rbp - 0xb0]
    r8 = v4265;

    // 0x141dc9a89: sub r10, r12
    r10 = v7907;

    // 0x141dc9a8c: mov r14, r10
    r14 = v7911;

    // 0x141dc9a93: mov r13, qword ptr [rbp - 0x60]
    r13 = v6880;

    // 0x141dc9a97: mov rbx, r13
    rbx = v7925;

    // 0x141dc9a9a: sub rbx, r12
    rbx = v7927;

    // 0x141dc9a9d: sub rbx, r14
    rbx = v7929;

    // 0x141dc9aa0: mov r8, r15
    r8 = v7834;

    // 0x141dc9aaf: add r14, r8
    r14 = v7947;

    // 0x141dc9ab2: sub r11, r14
    r11 = v7951;

    // 0x141dc9ab5: sub r10, r14
    r10 = v7911;

    // 0x141dc9abd: sub rbx, r8
    rbx = v7937;

    // 0x141dc9ac0: sub rbx, r11
    rbx = v7985;

    // 0x141dc9ac3: add r8, r15
    r8 = v7955;

    // 0x141dc9ac6: sub r10, r11
    r10 = v7973;

    // 0x141dc9ac9: add r8, r11
    r8 = v7981;

    // 0x141dc9ad1: sub rbx, r10
    rbx = v7993;

    // 0x141dc9ad4: add r8, r10
    r8 = v8025;

    // 0x141dc9ad7: mov r9, rsi
    r9 = v7584;

    // 0x141dc9ade: add r8, rbx
    r8 = v8047;

    // 0x141dc9afb: mov r10, rdi
    r10 = v8070;

    // 0x141dc9b45: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3010;

    // 0x141dc9b4c: sub rdx, rdi
    rdx = t71;

    // 0x141dc9b4f: sub rdx, rsi
    rdx = v8165;

    // 0x141dc9b52: imul rdx, qword ptr [rbp - 0x40]
    rdx = t72;

    // 0x141dc9b57: add rdx, rsi
    rdx = v8181;

    // 0x141dc9b5a: add rdx, rdi
    rdx = t73;

    // 0x141dc9b5d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3705;

    // 0x141dc9b64: or rcx, qword ptr [rbp - 0x118]
    rcx = v3625;

    // 0x141dc9b6b: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x141dc9b72: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7091;

    // 0x141dc9b7f: mov rax, qword ptr [rbp - 0x98]
    rax = v7865;

    // 0x141dc9b9e: setne cl
    rcx = t74;

    // 0x141dc9ba9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6895;

    // 0x141dc9bc5: or cl, bl
    rcx = t74;

    // 0x141dc9bc7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4174;

    // 0x141dc9bd5: mov r13, qword ptr [rbp - 0x48]
    r13 = v6222;

    // 0x141dc9c1f: mov rax, r11
    rax = v8452;

    // 0x141dc9c22: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3023;

    // 0x141dc9c29: sub rax, rcx
    rax = t75;

    // 0x141dc9c2c: imul rax, rdi
    rax = v8463;

    // 0x141dc9c30: add rax, rcx
    rax = t76;

    // 0x141dc9c3b: mov r9, r12
    r9 = v8210;

    // 0x141dc9c48: mov rax, qword ptr [rbp - 0x138]
    rax = v3036;

    // 0x141dc9c4f: sub rsi, rax
    rsi = t77;

    // 0x141dc9c52: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8500;

    // 0x141dc9c57: add rsi, rax
    rsi = t78;

    // 0x141dc9c6b: sub r14, rsi
    r14 = t79;

    // 0x141dc9c78: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3838;

    // 0x141dc9c7f: mov rbx, rdx
    rbx = v8539;

    // 0x141dc9c82: xor rbx, r8
    rbx = v8537;

    // 0x141dc9c89: mov rcx, rbx
    rcx = v8550;

    // 0x141dc9c90: mov r10, rbx
    r10 = v8550;

    // 0x141dc9ca4: add rax, r14
    rax = t80;

    // 0x141dc9cb1: xor rdx, r14
    rdx = v8589;

    // 0x141dc9cb8: mov rcx, rdx
    rcx = v8598;

    // 0x141dc9cbf: mov r15, rdx
    r15 = v8598;

    // 0x141dc9ce7: imul rax, r13
    rax = t81;

    // 0x141dc9ceb: add rax, rsi
    rax = t82;

    // 0x141dc9cfc: sub r10, rax
    r10 = t83;

    // 0x141dc9d09: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3462;

    // 0x141dc9d10: mov r15, rdx
    r15 = v8693;

    // 0x141dc9d13: xor r15, r14
    r15 = v8691;

    // 0x141dc9d1a: mov rcx, r15
    rcx = v8704;

    // 0x141dc9d21: mov rbx, r15
    rbx = v8704;

    // 0x141dc9d35: add r8, r10
    r8 = t84;

    // 0x141dc9d49: mov r15, rdx
    r15 = v8693;

    // 0x141dc9d4c: xor r15, r10
    r15 = v8754;

    // 0x141dc9d53: mov rcx, r15
    rcx = v8765;

    // 0x141dc9d5a: mov r14, r15
    r14 = v8765;

    // 0x141dc9d7b: mov r14, qword ptr [rbp - 0x18]
    r14 = v6498;

    // 0x141dc9d7f: imul r8, r14
    r8 = v8735;

    // 0x141dc9d87: sub rsi, rax
    rsi = t85;

    // 0x141dc9d8a: sub rsi, r8
    rsi = t86;

    // 0x141dc9d97: add r10, rsi
    r10 = t87;

    // 0x141dc9d9a: mov r15, qword ptr [rbp - 0x20]
    r15 = v6676;

    // 0x141dc9d9e: imul r10, r15
    r10 = v8849;

    // 0x141dc9da2: sub rcx, rax
    rcx = t88;

    // 0x141dc9da5: sub rcx, r8
    rcx = t89;

    // 0x141dc9da8: sub rcx, r10
    rcx = t90;

    // 0x141dc9db5: add rsi, rcx
    rsi = t91;

    // 0x141dc9db8: add r8, rax
    r8 = t92;

    // 0x141dc9dbb: add r8, r10
    r8 = t93;

    // 0x141dc9dbe: mov r12, qword ptr [rbp - 0x38]
    r12 = v6919;

    // 0x141dc9dc2: imul rsi, r12
    rsi = v8889;

    // 0x141dc9dc6: add r8, rsi
    r8 = t94;

    // 0x141dc9ddd: mov r8, qword ptr [rbp - 0x10]
    r8 = v7261;

    // 0x141dc9e05: add r10, rcx
    r10 = v8938;

    // 0x141dc9e08: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3049;

    // 0x141dc9e0f: sub rbx, rcx
    rbx = v8972;

    // 0x141dc9e20: add rcx, rbx
    rcx = v8974;

    // 0x141dc9e23: imul rcx, qword ptr [rbp - 0x40]
    rcx = t95;

    // 0x141dc9e28: add rcx, r10
    rcx = v8996;

    // 0x141dc9e32: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3075;

    // 0x141dc9e39: sub r11, rcx
    r11 = t96;

    // 0x141dc9e3c: imul r11, rdi
    r11 = v9021;

    // 0x141dc9e40: add r11, rcx
    r11 = t97;

    // 0x141dc9e4a: mov r10, r9
    r10 = v8494;

    // 0x141dc9e4d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5860;

    // 0x141dc9e60: sub rcx, rdx
    rcx = v9060;

    // 0x141dc9e63: mov r9, qword ptr [rbp - 0x28]
    r9 = v6160;

    // 0x141dc9e67: imul rcx, r9
    rcx = v9062;

    // 0x141dc9e6b: add rcx, rdx
    rcx = v9072;

    // 0x141dc9e6e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6373;

    // 0x141dc9e86: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6476;

    // 0x141dc9e8d: sub rdx, rdi
    rdx = v9110;

    // 0x141dc9ea8: add rcx, rdi
    rcx = v9140;

    // 0x141dc9eb8: add rdi, r8
    rdi = v9158;

    // 0x141dc9ecc: lea rdi, [rsi + rcx]
    rdi = v9185;

    // 0x141dc9ed0: imul rdi, r9
    rdi = v9187;

    // 0x141dc9ee5: imul r9, r13
    r9 = t98;

    // 0x141dc9ee9: sub rsi, r9
    rsi = t99;

    // 0x141dc9eec: add rcx, rsi
    rcx = t100;

    // 0x141dc9eef: imul rcx, qword ptr [rbp - 0x88]
    rcx = v9217;

    // 0x141dc9ef7: sub rsi, rcx
    rsi = t101;

    // 0x141dc9efa: add rsi, r8
    rsi = t102;

    // 0x141dc9efd: imul rsi, r12
    rsi = v9237;

    // 0x141dc9f01: add rax, qword ptr [rbp - 0xa0]
    rax = v2984;

    // 0x141dc9f0b: add rax, r9
    rax = t103;

    // 0x141dc9f0e: add rax, rcx
    rax = t104;

    // 0x141dc9f11: add rax, rsi
    rax = t105;

    // 0x141dc9f1e: add rcx, rax
    rcx = t106;

    // 0x141dc9f21: add rcx, qword ptr [rbp - 0x30]
    rcx = t107;

    // 0x141dc9f25: mov r12, r10
    r12 = v9052;

    // 0x141dc9f2f: pop rbp
    rbp = v2057;

    // 0x140472354: mov rsp, r12
    rsp = v9307;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7590;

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
    rsi = v8236;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8051;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8193;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8475;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8919;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9000;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9033;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9391;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9335;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9335;

    // 0x1401b0898: imul rdx, rax
    rdx = t108;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9465;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t109;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9465;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t110;

    // 0x1401b08aa: shr rbx, cl
    rbx = t111;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t112;

    // 0x1401b08b0: imul rbx, rax
    rbx = t113;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t114;

    // 0x1401b08c1: imul rax, rbx
    rax = t115;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t116;

    // 0x1401b08d2: xor rcx, rax
    rcx = t117;

    // 0x1401b08df: imul rax, rbx
    rax = t118;

    // 0x1401b08ed: xor r8, rax
    r8 = t119;

    // 0x1401b08fa: imul rax, rbx
    rax = t120;

    // 0x1401b0905: sub r9, rax
    r9 = t121;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t122;
    *(uint8_t*)0x7fff001fee4e = t123;
    *(uint8_t*)0x7fff001fee4d = t124;
    *(uint8_t*)0x7fff001fee4c = t125;
    *(uint8_t*)0x7fff001fee4b = t126;
    *(uint8_t*)0x7fff001fee4a = t127;
    *(uint8_t*)0x7fff001fee49 = t128;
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
    *(uint8_t*)0x7fff001fee77 = t129;
    *(uint8_t*)0x7fff001fee76 = t130;
    *(uint8_t*)0x7fff001fee75 = t131;
    *(uint8_t*)0x7fff001fee74 = t132;
    *(uint8_t*)0x7fff001fee73 = t133;
    *(uint8_t*)0x7fff001fee72 = t134;
    *(uint8_t*)0x7fff001fee71 = t135;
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
    *(uint8_t*)0x7fff001fee97 = t136;
    *(uint8_t*)0x7fff001fee96 = t137;
    *(uint8_t*)0x7fff001fee95 = t138;
    *(uint8_t*)0x7fff001fee94 = t139;
    *(uint8_t*)0x7fff001fee93 = t140;
    *(uint8_t*)0x7fff001fee92 = t141;
    *(uint8_t*)0x7fff001fee91 = t142;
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
    *(uint8_t*)0x7fff001feecf = t143;
    *(uint8_t*)0x7fff001feece = t144;
    *(uint8_t*)0x7fff001feecd = t145;
    *(uint8_t*)0x7fff001feecc = t146;
    *(uint8_t*)0x7fff001feecb = t147;
    *(uint8_t*)0x7fff001feeca = t148;
    *(uint8_t*)0x7fff001feec9 = t149;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t150;
    *(uint8_t*)0x7fff001fee26 = t151;
    *(uint8_t*)0x7fff001fee25 = t152;
    *(uint8_t*)0x7fff001fee24 = t153;
    *(uint8_t*)0x7fff001fee23 = t154;
    *(uint8_t*)0x7fff001fee22 = t155;
    *(uint8_t*)0x7fff001fee21 = t156;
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
    *(uint8_t*)0x7fff001fef2f = t157;
    *(uint8_t*)0x7fff001fef2e = t158;
    *(uint8_t*)0x7fff001fef2d = t159;
    *(uint8_t*)0x7fff001fef2c = t160;
    *(uint8_t*)0x7fff001fef2b = t161;
    *(uint8_t*)0x7fff001fef2a = t162;
    *(uint8_t*)0x7fff001fef29 = t163;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t164;
    *(uint8_t*)0x7fff001fef3e = t165;
    *(uint8_t*)0x7fff001fef3d = t166;
    *(uint8_t*)0x7fff001fef3c = t167;
    *(uint8_t*)0x7fff001fef3b = t168;
    *(uint8_t*)0x7fff001fef3a = t169;
    *(uint8_t*)0x7fff001fef39 = t170;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t171;
    *(uint8_t*)0x7fff001fef46 = t172;
    *(uint8_t*)0x7fff001fef45 = t173;
    *(uint8_t*)0x7fff001fef44 = t174;
    *(uint8_t*)0x7fff001fef43 = t175;
    *(uint8_t*)0x7fff001fef42 = t176;
    *(uint8_t*)0x7fff001fef41 = t177;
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
    *(uint8_t*)0x7fff001fef67 = t178;
    *(uint8_t*)0x7fff001fef66 = t179;
    *(uint8_t*)0x7fff001fef65 = t180;
    *(uint8_t*)0x7fff001fef64 = t181;
    *(uint8_t*)0x7fff001fef63 = t182;
    *(uint8_t*)0x7fff001fef62 = t183;
    *(uint8_t*)0x7fff001fef61 = t184;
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
    *(uint8_t*)0x7fff001fef97 = t185;
    *(uint8_t*)0x7fff001fef96 = t186;
    *(uint8_t*)0x7fff001fef95 = t187;
    *(uint8_t*)0x7fff001fef94 = t188;
    *(uint8_t*)0x7fff001fef93 = t189;
    *(uint8_t*)0x7fff001fef92 = t190;
    *(uint8_t*)0x7fff001fef91 = t191;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t192;
    *(uint8_t*)0x7fff001fef9e = t193;
    *(uint8_t*)0x7fff001fef9d = t194;
    *(uint8_t*)0x7fff001fef9c = t195;
    *(uint8_t*)0x7fff001fef9b = t196;
    *(uint8_t*)0x7fff001fef9a = t197;
    *(uint8_t*)0x7fff001fef99 = t198;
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
    *(uint8_t*)0x7fff001fefb7 = t199;
    *(uint8_t*)0x7fff001fefb6 = t200;
    *(uint8_t*)0x7fff001fefb5 = t201;
    *(uint8_t*)0x7fff001fefb4 = t202;
    *(uint8_t*)0x7fff001fefb3 = t203;
    *(uint8_t*)0x7fff001fefb2 = t204;
    *(uint8_t*)0x7fff001fefb1 = t205;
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

    // 0x140461734: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426d2786: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426d2797: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dc89cf: push rbp
    *(uint8_t*)0x7fff001fee37 = t178;
    *(uint8_t*)0x7fff001fee36 = t179;
    *(uint8_t*)0x7fff001fee35 = t180;
    *(uint8_t*)0x7fff001fee34 = t181;
    *(uint8_t*)0x7fff001fee33 = t182;
    *(uint8_t*)0x7fff001fee32 = t183;
    *(uint8_t*)0x7fff001fee31 = t184;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dc89de: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc9;
    *(uint8_t*)0x7fff001fed66 = 0x93;
    *(uint8_t*)0x7fff001fed65 = 0x11;
    *(uint8_t*)0x7fff001fed64 = 0x28;
    *(uint8_t*)0x7fff001fed63 = 0x8c;
    *(uint8_t*)0x7fff001fed62 = 0x6d;
    *(uint8_t*)0x7fff001fed61 = 0xf9;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141dc89ea: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t206;
    *(uint8_t*)0x7fff001fedf6 = t207;
    *(uint8_t*)0x7fff001fedf5 = t208;
    *(uint8_t*)0x7fff001fedf4 = t209;
    *(uint8_t*)0x7fff001fedf3 = t210;
    *(uint8_t*)0x7fff001fedf2 = t211;
    *(uint8_t*)0x7fff001fedf1 = t212;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141dc89f3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x141dc8a21: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8943acf789c7aa7;

    // 0x141dc8a24: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141dc8a34: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8943acf789c7aa8;

    // 0x141dc8a88: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141dc8a97: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t213;
    *(uint8_t*)0x7fff001fed9e = t214;
    *(uint8_t*)0x7fff001fed9d = t215;
    *(uint8_t*)0x7fff001fed9c = t216;
    *(uint8_t*)0x7fff001fed9b = t217;
    *(uint8_t*)0x7fff001fed9a = t218;
    *(uint8_t*)0x7fff001fed99 = t219;
    *(uint64_t*)0x7fff001fed98 = v2971;

    // 0x141dc8aa6: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2984;

    // 0x141dc8ab5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2997;

    // 0x141dc8ac1: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t220;
    *(uint8_t*)0x7fff001fed16 = t221;
    *(uint8_t*)0x7fff001fed15 = t222;
    *(uint8_t*)0x7fff001fed14 = t223;
    *(uint8_t*)0x7fff001fed13 = t224;
    *(uint8_t*)0x7fff001fed12 = t225;
    *(uint8_t*)0x7fff001fed11 = t226;
    *(uint64_t*)0x7fff001fed10 = v3010;

    // 0x141dc8ad0: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t227;
    *(uint8_t*)0x7fff001fed06 = t228;
    *(uint8_t*)0x7fff001fed05 = t229;
    *(uint8_t*)0x7fff001fed04 = t230;
    *(uint8_t*)0x7fff001fed03 = t231;
    *(uint8_t*)0x7fff001fed02 = t232;
    *(uint8_t*)0x7fff001fed01 = t233;
    *(uint64_t*)0x7fff001fed00 = v3023;

    // 0x141dc8adf: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t234;
    *(uint8_t*)0x7fff001fecfe = t235;
    *(uint8_t*)0x7fff001fecfd = t236;
    *(uint8_t*)0x7fff001fecfc = t237;
    *(uint8_t*)0x7fff001fecfb = t238;
    *(uint8_t*)0x7fff001fecfa = t239;
    *(uint8_t*)0x7fff001fecf9 = t240;
    *(uint64_t*)0x7fff001fecf8 = v3036;

    // 0x141dc8aee: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t241;
    *(uint8_t*)0x7fff001fecf6 = t242;
    *(uint8_t*)0x7fff001fecf5 = t243;
    *(uint8_t*)0x7fff001fecf4 = t244;
    *(uint8_t*)0x7fff001fecf3 = t245;
    *(uint8_t*)0x7fff001fecf2 = t246;
    *(uint8_t*)0x7fff001fecf1 = t247;
    *(uint64_t*)0x7fff001fecf0 = v3049;

    // 0x141dc8afd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t248;
    *(uint8_t*)0x7fff001fedee = t249;
    *(uint8_t*)0x7fff001feded = t250;
    *(uint8_t*)0x7fff001fedec = t251;
    *(uint8_t*)0x7fff001fedeb = t252;
    *(uint8_t*)0x7fff001fedea = t253;
    *(uint8_t*)0x7fff001fede9 = t254;
    *(uint64_t*)0x7fff001fede8 = v3062;

    // 0x141dc8b09: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t255;
    *(uint8_t*)0x7fff001fecee = t256;
    *(uint8_t*)0x7fff001feced = t257;
    *(uint8_t*)0x7fff001fecec = t258;
    *(uint8_t*)0x7fff001feceb = t259;
    *(uint8_t*)0x7fff001fecea = t260;
    *(uint8_t*)0x7fff001fece9 = t261;
    *(uint64_t*)0x7fff001fece8 = v3075;

    // 0x141dc8b1a: mov qword ptr [rdi + rcx], rsi
    *(uint64_t*)0x7fff001fecd8 = v2952;

    // 0x141dc8b35: mov qword ptr [rdx + rsi], rsi
    *(uint64_t*)0x7fff001fecd8 = v2952;

    // 0x141dc8b8a: mov qword ptr [rdi + rcx], rsi
    *(uint64_t*)0x7fff001fecd8 = v3204;

    // 0x141dc8ba2: mov qword ptr [rcx + rsi], rsi
    *(uint8_t*)0x7fff001fecdf = 0x65;
    *(uint8_t*)0x7fff001fecde = 0xed;
    *(uint8_t*)0x7fff001fecdd = 0xb;
    *(uint8_t*)0x7fff001fecdc = 0x73;
    *(uint8_t*)0x7fff001fecdb = 0x2a;
    *(uint8_t*)0x7fff001fecda = 0xa7;
    *(uint8_t*)0x7fff001fecd9 = 0xb4;
    *(uint64_t*)0x7fff001fecd8 = v3204;

    // 0x141dc8ba9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x141dc8bb6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3273;

    // 0x141dc8bf6: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xc4;
    *(uint8_t*)0x7fff001feda6 = 0xe9;
    *(uint8_t*)0x7fff001feda5 = 0xf4;
    *(uint8_t*)0x7fff001feda4 = 0x1b;
    *(uint8_t*)0x7fff001feda3 = 0x45;
    *(uint8_t*)0x7fff001feda2 = 0xf1;
    *(uint8_t*)0x7fff001feda1 = 0xae;
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x141dc8c0d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3357;

    // 0x141dc8c49: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3428;

    // 0x141dc8ca3: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3462;

    // 0x141dc8ccc: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3511;

    // 0x141dc8ce2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3625;

    // 0x141dc8d28: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3705;

    // 0x141dc8d5c: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3727;

    // 0x141dc8d78: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3792;

    // 0x141dc8d86: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3323;

    // 0x141dc8e16: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3989;

    // 0x141dc8e27: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3838;

    // 0x141dc8e50: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3901;

    // 0x141dc8eaa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4174;

    // 0x141dc8f48: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4265;

    // 0x141dc8fcb: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x141dc8fe7: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4558;

    // 0x141dc9012: mov dword ptr [rbp - 0x70], r14d
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x141dc911b: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4918;

    // 0x141dc9123: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4933;

    // 0x141dc913c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4971;

    // 0x141dc9185: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5058;

    // 0x141dc919f: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4806;

    // 0x141dc91d8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc91df: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5180;

    // 0x141dc9237: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0xa5;
    *(uint8_t*)0x7fff001fed36 = 0xea;
    *(uint8_t*)0x7fff001fed35 = 0x94;
    *(uint8_t*)0x7fff001fed34 = 0x33;
    *(uint8_t*)0x7fff001fed33 = 0x35;
    *(uint8_t*)0x7fff001fed32 = 0x98;
    *(uint8_t*)0x7fff001fed31 = 0x23;
    *(uint64_t*)0x7fff001fed30 = v5271;

    // 0x141dc92c6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x1b;
    *(uint8_t*)0x7fff001fed39 = 0x8;
    *(uint64_t*)0x7fff001fed38 = v5432;

    // 0x141dc9397: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x5a;
    *(uint8_t*)0x7fff001fed5e = 0x15;
    *(uint8_t*)0x7fff001fed5d = 0xeb;
    *(uint8_t*)0x7fff001fed5c = 0xcb;
    *(uint8_t*)0x7fff001fed5b = 0xca;
    *(uint8_t*)0x7fff001fed5a = 0x87;
    *(uint8_t*)0x7fff001fed59 = 0xcc;
    *(uint64_t*)0x7fff001fed58 = v5672;

    // 0x141dc93e2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x425e005c5c4a9b1f;

    // 0x141dc9414: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5822;

    // 0x141dc942f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x8;
    *(uint8_t*)0x7fff001fedb6 = 0x41;
    *(uint8_t*)0x7fff001fedb5 = 0x35;
    *(uint8_t*)0x7fff001fedb4 = 0xa0;
    *(uint8_t*)0x7fff001fedb3 = 0x1e;
    *(uint8_t*)0x7fff001fedb2 = 0x11;
    *(uint8_t*)0x7fff001fedb1 = 0x71;
    *(uint64_t*)0x7fff001fedb0 = v5860;

    // 0x141dc9526: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6160;

    // 0x141dc9546: and eax, esi
    *(bytes<0>*)<sym> = t262;

    // 0x141dc954b: and eax, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t263;

    // 0x141dc9551: and eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t264;

    // 0x141dc9557: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t265;
    *(uint8_t*)0x7fff001fedee = t266;
    *(uint8_t*)0x7fff001feded = t267;
    *(uint8_t*)0x7fff001fedec = t268;
    *(uint8_t*)0x7fff001fedeb = t269;
    *(uint8_t*)0x7fff001fedea = t270;
    *(uint8_t*)0x7fff001fede9 = t271;
    *(uint64_t*)0x7fff001fede8 = v6222;

    // 0x141dc95d9: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0x3d;
    *(uint8_t*)0x7fff001fedbd = 0x69;
    *(uint8_t*)0x7fff001fedbc = 0xb4;
    *(uint8_t*)0x7fff001fedbb = 0x25;
    *(uint8_t*)0x7fff001fedba = 0x6e;
    *(uint8_t*)0x7fff001fedb9 = 0xd9;
    *(uint64_t*)0x7fff001fedb8 = v6373;

    // 0x141dc962e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x22;
    *(uint8_t*)0x7fff001fedc6 = 0x9a;
    *(uint8_t*)0x7fff001fedc5 = 0xc9;
    *(uint8_t*)0x7fff001fedc4 = 0xa7;
    *(uint8_t*)0x7fff001fedc3 = 0x86;
    *(uint8_t*)0x7fff001fedc2 = 0xd7;
    *(uint8_t*)0x7fff001fedc1 = 0x3c;
    *(uint64_t*)0x7fff001fedc0 = v6476;

    // 0x141dc963b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6498;

    // 0x141dc96c4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6676;

    // 0x141dc96db: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc971e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc975e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc976f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6880;

    // 0x141dc977a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6895;

    // 0x141dc978d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6919;

    // 0x141dc97fd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t272;
    *(uint8_t*)0x7fff001fee06 = t273;
    *(uint8_t*)0x7fff001fee05 = t274;
    *(uint8_t*)0x7fff001fee04 = t275;
    *(uint8_t*)0x7fff001fee03 = t276;
    *(uint8_t*)0x7fff001fee02 = t277;
    *(uint8_t*)0x7fff001fee01 = t278;
    *(uint64_t*)0x7fff001fee00 = v7091;

    // 0x141dc984e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x400;

    // 0x141dc9857: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc98ac: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7261;

    // 0x141dc98df: cmp r8, r10
    *(bytes<0>*)<sym> = 0x231e2e6b1;

    // 0x141dc98e8: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x800;

    // 0x141dc992c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7502;

    // 0x141dc99e6: cmp r10, r9
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141dc9a01: mov qword ptr [rbx + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v7740;

    // 0x141dc9a50: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t279;
    *(uint8_t*)0x7fff001fedf6 = t280;
    *(uint8_t*)0x7fff001fedf5 = t281;
    *(uint8_t*)0x7fff001fedf4 = t282;
    *(uint8_t*)0x7fff001fedf3 = t283;
    *(uint8_t*)0x7fff001fedf2 = t284;
    *(uint8_t*)0x7fff001fedf1 = t285;
    *(uint64_t*)0x7fff001fedf0 = v7843;

    // 0x141dc9a5b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t286;
    *(uint8_t*)0x7fff001fed9e = t287;
    *(uint8_t*)0x7fff001fed9d = t288;
    *(uint8_t*)0x7fff001fed9c = t289;
    *(uint8_t*)0x7fff001fed9b = t290;
    *(uint8_t*)0x7fff001fed9a = t291;
    *(uint8_t*)0x7fff001fed99 = t292;
    *(uint64_t*)0x7fff001fed98 = v7865;

    // 0x141dc9b16: cmp r11, r10
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141dc9b76: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t293;
    *(uint8_t*)0x7fff001fee46 = t294;
    *(uint8_t*)0x7fff001fee45 = t295;
    *(uint8_t*)0x7fff001fee44 = t296;
    *(uint8_t*)0x7fff001fee43 = t297;
    *(uint8_t*)0x7fff001fee42 = t298;
    *(uint8_t*)0x7fff001fee41 = t299;
    *(uint64_t*)0x7fff001fee40 = v8212;

    // 0x141dc9b7a: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
    *(uint64_t*)0x7fff001fee48 = v7590;

    // 0x141dc9b86: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
    *(uint64_t*)0x7fff001feec8 = v8236;

    // 0x141dc9b8e: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8051;

    // 0x141dc9b96: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v8193;

    // 0x141dc9bec: cmp si, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc9c02: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc9c33: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
    *(uint64_t*)0x7fff001fef40 = v8475;

    // 0x141dc9dc9: mov qword ptr [r9 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
    *(uint64_t*)0x7fff001fef60 = v8919;

    // 0x141dc9e2b: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v9000;

    // 0x141dc9e43: mov qword ptr [r9 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
    *(uint64_t*)0x7fff001fefb0 = v9033;

    // 0x141dc9ebb: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x8;
    *(uint8_t*)0x7fff001fefde = 0x3c;
    *(uint8_t*)0x7fff001fefdd = 0x4;
    *(uint8_t*)0x7fff001fefdc = 0x26;
    *(uint8_t*)0x7fff001fefdb = 0x73;
    *(uint8_t*)0x7fff001fefda = 0xe0;
    *(uint8_t*)0x7fff001fefd9 = 0xe0;
    *(uint64_t*)0x7fff001fefd8 = v9166;

    // 0x140472357: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x14047235c;

    // 0x140472364: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x140472368;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t349;
    *(uint8_t*)0x7fff001feff6 = t350;
    *(uint8_t*)0x7fff001feff5 = t351;
    *(uint8_t*)0x7fff001feff4 = t352;
    *(uint8_t*)0x7fff001feff3 = t353;
    *(uint8_t*)0x7fff001feff2 = t354;
    *(uint8_t*)0x7fff001feff1 = t355;
    *(uint64_t*)0x7fff001feff0 = v9355;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t356;
    *(uint8_t*)0x7fff001fefee = t357;
    *(uint8_t*)0x7fff001fefed = t358;
    *(uint8_t*)0x7fff001fefec = t359;
    *(uint8_t*)0x7fff001fefeb = t360;
    *(uint8_t*)0x7fff001fefea = t361;
    *(uint8_t*)0x7fff001fefe9 = t362;
    *(uint64_t*)0x7fff001fefe8 = v9387;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t363;
    *(uint8_t*)0x7fff001fefe6 = t364;
    *(uint8_t*)0x7fff001fefe5 = t365;
    *(uint8_t*)0x7fff001fefe4 = t366;
    *(uint8_t*)0x7fff001fefe3 = t367;
    *(uint8_t*)0x7fff001fefe2 = t368;
    *(uint8_t*)0x7fff001fefe1 = t369;
    *(uint64_t*)0x7fff001fefe0 = v9385;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x9778289a962e161e: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t370;
    *(uint8_t*)0xf7f81bbe0fdec514 = t370;

    // 0x9778289a962e1620: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t371;
    *(uint8_t*)0xf7f81bbe0fdec514 = t371;

    // 0x9778289a962e1622: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t372;
    *(uint8_t*)0xf7f81bbe0fdec514 = t372;

    // 0x9778289a962e1624: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t373;
    *(uint8_t*)0xf7f81bbe0fdec514 = t373;

    // 0x9778289a962e1626: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t374;
    *(uint8_t*)0xf7f81bbe0fdec514 = t374;

    // 0x9778289a962e1628: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t375;
    *(uint8_t*)0xf7f81bbe0fdec514 = t375;

    // 0x9778289a962e162a: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t376;
    *(uint8_t*)0xf7f81bbe0fdec514 = t376;

    // 0x9778289a962e162c: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t377;
    *(uint8_t*)0xf7f81bbe0fdec514 = t377;

    // 0x9778289a962e162e: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t378;
    *(uint8_t*)0xf7f81bbe0fdec514 = t378;

    // 0x9778289a962e1630: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t379;
    *(uint8_t*)0xf7f81bbe0fdec514 = t379;

    // 0x9778289a962e1632: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t380;
    *(uint8_t*)0xf7f81bbe0fdec514 = t380;

    // 0x9778289a962e1634: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t381;
    *(uint8_t*)0xf7f81bbe0fdec514 = t381;

    // 0x9778289a962e1636: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t382;
    *(uint8_t*)0xf7f81bbe0fdec514 = t382;

    // 0x9778289a962e1638: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t383;
    *(uint8_t*)0xf7f81bbe0fdec514 = t383;

    // 0x9778289a962e163a: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t384;
    *(uint8_t*)0xf7f81bbe0fdec514 = t384;

    // 0x9778289a962e163c: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t385;
    *(uint8_t*)0xf7f81bbe0fdec514 = t385;

    // 0x9778289a962e163e: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t386;
    *(uint8_t*)0xf7f81bbe0fdec514 = t386;

    // 0x9778289a962e1640: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t387;
    *(uint8_t*)0xf7f81bbe0fdec514 = t387;

    // 0x9778289a962e1642: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t388;
    *(uint8_t*)0xf7f81bbe0fdec514 = t388;

    // 0x9778289a962e1644: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t389;
    *(uint8_t*)0xf7f81bbe0fdec514 = t389;

    // 0x9778289a962e1646: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t390;
    *(uint8_t*)0xf7f81bbe0fdec514 = t390;

    // 0x9778289a962e1648: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t391;
    *(uint8_t*)0xf7f81bbe0fdec514 = t391;

    // 0x9778289a962e164a: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t392;
    *(uint8_t*)0xf7f81bbe0fdec514 = t392;

    // 0x9778289a962e164c: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t393;
    *(uint8_t*)0xf7f81bbe0fdec514 = t393;

    // 0x9778289a962e164e: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t394;
    *(uint8_t*)0xf7f81bbe0fdec514 = t394;

    // 0x9778289a962e1650: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t395;
    *(uint8_t*)0xf7f81bbe0fdec514 = t395;

    // 0x9778289a962e1652: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t396;
    *(uint8_t*)0xf7f81bbe0fdec514 = t396;

    // 0x9778289a962e1654: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t397;
    *(uint8_t*)0xf7f81bbe0fdec514 = t397;

    // 0x9778289a962e1656: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t398;
    *(uint8_t*)0xf7f81bbe0fdec514 = t398;

    // 0x9778289a962e1658: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t399;
    *(uint8_t*)0xf7f81bbe0fdec514 = t399;

    // 0x9778289a962e165a: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t400;
    *(uint8_t*)0xf7f81bbe0fdec514 = t400;

    // 0x9778289a962e165c: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t401;
    *(uint8_t*)0xf7f81bbe0fdec514 = t401;

    // 0x9778289a962e165e: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t402;
    *(uint8_t*)0xf7f81bbe0fdec514 = t402;

    // 0x9778289a962e1660: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t403;
    *(uint8_t*)0xf7f81bbe0fdec514 = t403;

    // 0x9778289a962e1662: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t404;
    *(uint8_t*)0xf7f81bbe0fdec514 = t404;

    // 0x9778289a962e1664: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t405;
    *(uint8_t*)0xf7f81bbe0fdec514 = t405;

    // 0x9778289a962e1666: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t406;
    *(uint8_t*)0xf7f81bbe0fdec514 = t406;

    // 0x9778289a962e1668: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t407;
    *(uint8_t*)0xf7f81bbe0fdec514 = t407;

    // 0x9778289a962e166a: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t408;
    *(uint8_t*)0xf7f81bbe0fdec514 = t408;

    // 0x9778289a962e166c: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t409;
    *(uint8_t*)0xf7f81bbe0fdec514 = t409;

    // 0x9778289a962e166e: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t410;
    *(uint8_t*)0xf7f81bbe0fdec514 = t410;

    // 0x9778289a962e1670: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t411;
    *(uint8_t*)0xf7f81bbe0fdec514 = t411;

    // 0x9778289a962e1672: add byte ptr [rax], al
    *(uint8_t*)0xf7f81bbe0fdec514 = t412;
    *(uint8_t*)0xf7f81bbe0fdec514 = t412;
```
