# Devirtualized pseudocode — chain driver_1403d6150

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d6150` |
| seed | `0xe49be1eb2af3e75b` |
| insns_emulated | `3610` |
| expected_insns | `1141` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f9573537c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1086 |
| raw mem_writes | 5947 |
| stmts after lifting | 2303 |
| constant-only writes before fold | 1362 |
| constant-only writes after fold  | 1362 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 794 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.82 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f9573537e
```

## CSE common sub-expressions

```
    t1 = (v2863 * v2807)
    t2 = (v2805 - v2869)
    t3 = (v2871 + v2856)
    t4 = (v2887 + v2879)
    t5 = (v2889 + v2865)
    t6 = (v5662 ^ v5658)
    t7 = (v5664 * v5658)
    t8 = (v5675 >> 0x3c)
    t9 = (v5684 >> 0x20)
   t10 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
   t11 = (v5693 ^ v5671)
   t12 = (v5708 * v5658)
   t13 = (v5721 ^ v5719)
   t14 = (v5723 * v5719)
   t15 = (v5734 >> 0x3c)
   t16 = (v5743 >> 0x20)
   t17 = (v5745 >> (zext<64>(extract<7:0>(v5736)) & 0x3f))
   t18 = (v5752 ^ v5730)
   t19 = (v5759 * v5719)
   t20 = (v5715 ^ v5766)
   t21 = (v5777 ^ v5770)
   t22 = (v5788 ^ v5786)
   t23 = (v5790 * v5786)
   t24 = (v5801 >> 0x3c)
   t25 = (v5810 >> 0x20)
   t26 = (v5812 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
   t27 = (v5819 ^ v5797)
   t28 = (v5826 * v5786)
   t29 = (v5833 ^ v5766)
   t30 = (v5844 ^ v5837)
   t31 = (v5846 | v5779)
   t32 = concat(extract<63:8>(v5891), ((v5896 == 1) ? 0x1 : 0x0))
   t33 = (v5902 ^ v5900)
   t34 = (v5904 * v5900)
   t35 = (v5915 >> 0x3c)
   t36 = (v5924 >> 0x20)
   t37 = (v5926 >> (zext<64>(extract<7:0>(v5917)) & 0x3f))
   t38 = (v5933 ^ v5911)
   t39 = (v5940 * v5900)
   t40 = concat(0x0, (0x1 & ((v5896 == 1) ? 0x1 : 0x0)))
   t41 = (v5947 ^ v5766)
   t42 = concat(0x0, ((v5975 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5982)
   t44 = zext<?>(v5985)
   t45 = (v6006 ^ v6004)
   t46 = (v6008 * v6004)
   t47 = (v6019 >> 0x3c)
   t48 = (v6028 >> 0x20)
   t49 = (v6030 >> (zext<64>(extract<7:0>(v6021)) & 0x3f))
   t50 = (v6037 ^ v6015)
   t51 = (v6044 * v6004)
   t52 = (v6051 ^ v5766)
   t53 = (v6073 - v5700)
   t54 = (v6075 - v5889)
   t55 = (v6091 + v6083)
   t56 = (v6093 * v5986)
   t57 = (v5889 + v6141)
   t58 = (v6169 - v6145)
   t59 = (v6171 - v5700)
   t60 = (v6254 - v6141)
   t61 = (v6324 + v6270)
   t62 = (v6740 - v6141)
   t63 = (v6772 + v6764)
   t64 = (v6782 + v6145)
   t65 = (v6814 + v6806)
   t66 = (v6899 - v6886)
   t67 = (v6909 + v6901)
   t68 = (v6911 * v6919)
   t69 = (v7025 * v6919)
   t70 = (v6919 | v6987)
   t71 = (v7066 * v7068)
   t72 = (v7159 * v7161)
   t73 = (v7256 * v7068)
   t74 = (v7258 - v7088)
   t75 = (v7274 * v7161)
   t76 = (v7276 - v7181)
   t77 = (v7361 * v7363)
   t78 = (v7402 * v7363)
   t79 = (v7404 - v7383)
   t80 = (v7452 - v7444)
   t81 = (v7454 * v7462)
   t82 = (v7440 + v7464)
   t83 = (v7248 - v7468)
   t84 = -(v7444)
   t85 = (v7486 - v7464)
   t86 = (v7464 + v7444)
   t87 = (v7606 - v7088)
   t88 = (v7616 - v7088)
   t89 = (v7650 * v7462)
   t90 = (v7626 + v7652)
   t91 = (v7642 - v7652)
   t92 = (v7634 - v7652)
   t93 = (v7664 + v7680)
   t94 = (v7765 - v7181)
   t95 = (v7775 - v7181)
   t96 = (v7803 * v7462)
   t97 = (v7785 + v7805)
   t98 = (v7795 - v7805)
   t99 = (v7787 - v7805)
  t100 = (v7817 + v7833)
  t101 = (v7940 * v7462)
  t102 = (v7962 - v7948)
  t103 = (v7970 + v7978)
  t104 = -(v7948)
  t105 = (v8002 + v7948)
  t106 = (v8078 + v8070)
  t107 = (v8113 - v8115)
  t108 = (v7462 * v8127)
  t109 = (v7193 - v8115)
  t110 = (v8147 - v8135)
  t111 = (v8155 + v8165)
  t112 = (v8179 - v8187)
  t113 = (v8197 + v8189)
  t114 = (v8209 - v8187)
  t115 = (v8237 + v8229)
  t116 = (v8249 - v8247)
  t117 = (v8259 + v8251)
  t118 = (v8281 + v8273)
  t119 = (v8305 + v8303)
  t120 = (v8127 - v8163)
  t121 = (v8383 * v8385)
  t122 = (v8420 + v8163)
  t123 = (v8481 + v6921)
  t124 = (v8505 + v8497)
  t125 = (v8558 + v8247)
  t126 = (v8598 + v8590)
  t127 = (v8600 + v6828)
  t128 = extract<63:56>(v2048)
  t129 = extract<55:48>(v2048)
  t130 = extract<47:40>(v2048)
  t131 = extract<39:32>(v2048)
  t132 = extract<31:24>(v2048)
  t133 = extract<23:16>(v2048)
  t134 = extract<15:8>(v2048)
  t135 = extract<63:56>(v2050)
  t136 = extract<55:48>(v2050)
  t137 = extract<47:40>(v2050)
  t138 = extract<39:32>(v2050)
  t139 = extract<31:24>(v2050)
  t140 = extract<23:16>(v2050)
  t141 = extract<15:8>(v2050)
  t142 = extract<63:56>(v2054)
  t143 = extract<55:48>(v2054)
  t144 = extract<47:40>(v2054)
  t145 = extract<39:32>(v2054)
  t146 = extract<31:24>(v2054)
  t147 = extract<23:16>(v2054)
  t148 = extract<15:8>(v2054)
  t149 = extract<63:56>(v2058)
  t150 = extract<55:48>(v2058)
  t151 = extract<47:40>(v2058)
  t152 = extract<39:32>(v2058)
  t153 = extract<31:24>(v2058)
  t154 = extract<23:16>(v2058)
  t155 = extract<15:8>(v2058)
  t156 = extract<63:56>(v2056)
  t157 = extract<55:48>(v2056)
  t158 = extract<47:40>(v2056)
  t159 = extract<39:32>(v2056)
  t160 = extract<31:24>(v2056)
  t161 = extract<23:16>(v2056)
  t162 = extract<15:8>(v2056)
  t163 = extract<63:56>(v2051)
  t164 = extract<55:48>(v2051)
  t165 = extract<47:40>(v2051)
  t166 = extract<39:32>(v2051)
  t167 = extract<31:24>(v2051)
  t168 = extract<23:16>(v2051)
  t169 = extract<15:8>(v2051)
  t170 = extract<63:56>(v2053)
  t171 = extract<55:48>(v2053)
  t172 = extract<47:40>(v2053)
  t173 = extract<39:32>(v2053)
  t174 = extract<31:24>(v2053)
  t175 = extract<23:16>(v2053)
  t176 = extract<15:8>(v2053)
  t177 = extract<63:56>(v2055)
  t178 = extract<55:48>(v2055)
  t179 = extract<47:40>(v2055)
  t180 = extract<39:32>(v2055)
  t181 = extract<31:24>(v2055)
  t182 = extract<23:16>(v2055)
  t183 = extract<15:8>(v2055)
  t184 = extract<63:56>(v2057)
  t185 = extract<55:48>(v2057)
  t186 = extract<47:40>(v2057)
  t187 = extract<39:32>(v2057)
  t188 = extract<31:24>(v2057)
  t189 = extract<23:16>(v2057)
  t190 = extract<15:8>(v2057)
  t191 = extract<63:56>(v2403)
  t192 = extract<55:48>(v2403)
  t193 = extract<47:40>(v2403)
  t194 = extract<39:32>(v2403)
  t195 = extract<31:24>(v2403)
  t196 = extract<23:16>(v2403)
  t197 = extract<15:8>(v2403)
  t198 = extract<63:56>(v2059)
  t199 = extract<55:48>(v2059)
  t200 = extract<47:40>(v2059)
  t201 = extract<39:32>(v2059)
  t202 = extract<31:24>(v2059)
  t203 = extract<23:16>(v2059)
  t204 = extract<15:8>(v2059)
  t205 = extract<63:56>(v2049)
  t206 = extract<55:48>(v2049)
  t207 = extract<47:40>(v2049)
  t208 = extract<39:32>(v2049)
  t209 = extract<31:24>(v2049)
  t210 = extract<23:16>(v2049)
  t211 = extract<15:8>(v2049)
  t212 = extract<63:56>(v2807)
  t213 = extract<55:48>(v2807)
  t214 = extract<47:40>(v2807)
  t215 = extract<39:32>(v2807)
  t216 = extract<31:24>(v2807)
  t217 = extract<23:16>(v2807)
  t218 = extract<15:8>(v2807)
  t219 = extract<63:56>(v3307)
  t220 = extract<55:48>(v3307)
  t221 = extract<47:40>(v3307)
  t222 = extract<39:32>(v3307)
  t223 = extract<31:24>(v3307)
  t224 = extract<23:16>(v3307)
  t225 = extract<15:8>(v3307)
  t226 = extract<63:56>(v3320)
  t227 = extract<55:48>(v3320)
  t228 = extract<47:40>(v3320)
  t229 = extract<39:32>(v3320)
  t230 = extract<31:24>(v3320)
  t231 = extract<23:16>(v3320)
  t232 = extract<15:8>(v3320)
  t233 = extract<63:56>(v3346)
  t234 = extract<55:48>(v3346)
  t235 = extract<47:40>(v3346)
  t236 = extract<39:32>(v3346)
  t237 = extract<31:24>(v3346)
  t238 = extract<23:16>(v3346)
  t239 = extract<15:8>(v3346)
  t240 = extract<63:56>(v3359)
  t241 = extract<55:48>(v3359)
  t242 = extract<47:40>(v3359)
  t243 = extract<39:32>(v3359)
  t244 = extract<31:24>(v3359)
  t245 = extract<23:16>(v3359)
  t246 = extract<15:8>(v3359)
  t247 = extract<63:56>(v3372)
  t248 = extract<55:48>(v3372)
  t249 = extract<47:40>(v3372)
  t250 = extract<39:32>(v3372)
  t251 = extract<31:24>(v3372)
  t252 = extract<23:16>(v3372)
  t253 = extract<15:8>(v3372)
  t254 = (v5960 - v5967)
  t255 = (0x1 & ((v5896 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v5981)
  t257 = (extract<31:0>(v5979) & v5982)
  t258 = extract<63:56>(v5986)
  t259 = extract<55:48>(v5986)
  t260 = extract<47:40>(v5986)
  t261 = extract<39:32>(v5986)
  t262 = extract<31:24>(v5985)
  t263 = extract<23:16>(v5985)
  t264 = extract<15:8>(v5985)
  t265 = extract<63:56>(v6055)
  t266 = extract<55:48>(v6055)
  t267 = extract<47:40>(v6055)
  t268 = extract<39:32>(v6055)
  t269 = extract<31:24>(v6055)
  t270 = extract<23:16>(v6055)
  t271 = extract<15:8>(v6055)
  t272 = extract<63:56>(v6145)
  t273 = extract<55:48>(v6145)
  t274 = extract<47:40>(v6145)
  t275 = extract<39:32>(v6145)
  t276 = extract<31:24>(v6145)
  t277 = extract<23:16>(v6145)
  t278 = extract<15:8>(v6145)
  t279 = extract<63:56>(v6828)
  t280 = extract<55:48>(v6828)
  t281 = extract<47:40>(v6828)
  t282 = extract<39:32>(v6828)
  t283 = extract<31:24>(v6828)
  t284 = extract<23:16>(v6828)
  t285 = extract<15:8>(v6828)
  t286 = extract<63:56>(v6921)
  t287 = extract<55:48>(v6921)
  t288 = extract<47:40>(v6921)
  t289 = extract<39:32>(v6921)
  t290 = extract<31:24>(v6921)
  t291 = extract<23:16>(v6921)
  t292 = extract<15:8>(v6921)
  t293 = extract<63:56>(v7033)
  t294 = extract<55:48>(v7033)
  t295 = extract<47:40>(v7033)
  t296 = extract<39:32>(v7033)
  t297 = extract<31:24>(v7033)
  t298 = extract<23:16>(v7033)
  t299 = extract<15:8>(v7033)
  t300 = extract<63:56>(v7048)
  t301 = extract<55:48>(v7048)
  t302 = extract<47:40>(v7048)
  t303 = extract<39:32>(v7048)
  t304 = extract<31:24>(v7048)
  t305 = extract<23:16>(v7048)
  t306 = extract<15:8>(v7048)
  t307 = extract<63:56>(v7383)
  t308 = extract<55:48>(v7383)
  t309 = extract<47:40>(v7383)
  t310 = extract<39:32>(v7383)
  t311 = extract<31:24>(v7383)
  t312 = extract<23:16>(v7383)
  t313 = extract<15:8>(v7383)
  t314 = extract<63:56>(v7580)
  t315 = extract<55:48>(v7580)
  t316 = extract<47:40>(v7580)
  t317 = extract<39:32>(v7580)
  t318 = extract<31:24>(v7580)
  t319 = extract<23:16>(v7580)
  t320 = extract<15:8>(v7580)
  t321 = extract<63:56>(v7570)
  t322 = extract<55:48>(v7570)
  t323 = extract<47:40>(v7570)
  t324 = extract<39:32>(v7570)
  t325 = extract<31:24>(v7570)
  t326 = extract<23:16>(v7570)
  t327 = extract<15:8>(v7570)
  t328 = extract<63:56>(v7746)
  t329 = extract<55:48>(v7746)
  t330 = extract<47:40>(v7746)
  t331 = extract<39:32>(v7746)
  t332 = extract<31:24>(v7746)
  t333 = extract<23:16>(v7746)
  t334 = extract<15:8>(v7746)
  t335 = extract<63:56>(v7901)
  t336 = extract<55:48>(v7901)
  t337 = extract<47:40>(v7901)
  t338 = extract<39:32>(v7901)
  t339 = extract<31:24>(v7901)
  t340 = extract<23:16>(v7901)
  t341 = extract<15:8>(v7901)
  t342 = extract<63:56>(v8094)
  t343 = extract<55:48>(v8094)
  t344 = extract<47:40>(v8094)
  t345 = extract<39:32>(v8094)
  t346 = extract<31:24>(v8094)
  t347 = extract<23:16>(v8094)
  t348 = extract<15:8>(v8094)
  t349 = extract<63:56>(v8395)
  t350 = extract<55:48>(v8395)
  t351 = extract<47:40>(v8395)
  t352 = extract<39:32>(v8395)
  t353 = extract<31:24>(v8395)
  t354 = extract<23:16>(v8395)
  t355 = extract<15:8>(v8395)
  t356 = extract<63:56>(v8452)
  t357 = extract<55:48>(v8452)
  t358 = extract<47:40>(v8452)
  t359 = extract<39:32>(v8452)
  t360 = extract<31:24>(v8452)
  t361 = extract<23:16>(v8452)
  t362 = extract<15:8>(v8452)
  t363 = extract<63:56>(v8515)
  t364 = extract<55:48>(v8515)
  t365 = extract<47:40>(v8515)
  t366 = extract<39:32>(v8515)
  t367 = extract<31:24>(v8515)
  t368 = extract<23:16>(v8515)
  t369 = extract<15:8>(v8515)
  t370 = extract<7:0>(v8674)
  t371 = (0x2 * extract<7:0>(v8674))
  t372 = (0x3 * extract<7:0>(v8674))
  t373 = (0x4 * extract<7:0>(v8674))
  t374 = (0x5 * extract<7:0>(v8674))
  t375 = (0x6 * extract<7:0>(v8674))
  t376 = (0x7 * extract<7:0>(v8674))
  t377 = (0x8 * extract<7:0>(v8674))
  t378 = (0x9 * extract<7:0>(v8674))
  t379 = (0xa * extract<7:0>(v8674))
  t380 = (0xb * extract<7:0>(v8674))
  t381 = (0xc * extract<7:0>(v8674))
  t382 = (0xd * extract<7:0>(v8674))
  t383 = (0xe * extract<7:0>(v8674))
  t384 = (0xf * extract<7:0>(v8674))
  t385 = (0x10 * extract<7:0>(v8674))
  t386 = (0x11 * extract<7:0>(v8674))
  t387 = (0x12 * extract<7:0>(v8674))
  t388 = (0x13 * extract<7:0>(v8674))
  t389 = (0x14 * extract<7:0>(v8674))
  t390 = (0x15 * extract<7:0>(v8674))
  t391 = (0x16 * extract<7:0>(v8674))
  t392 = (0x17 * extract<7:0>(v8674))
  t393 = (0x18 * extract<7:0>(v8674))
  t394 = (0x19 * extract<7:0>(v8674))
  t395 = (0x1a * extract<7:0>(v8674))
  t396 = (0x1b * extract<7:0>(v8674))
  t397 = (0x1c * extract<7:0>(v8674))
  t398 = (0x1d * extract<7:0>(v8674))
  t399 = (0x1e * extract<7:0>(v8674))
  t400 = (0x1f * extract<7:0>(v8674))
  t401 = (0x20 * extract<7:0>(v8674))
  t402 = (0x21 * extract<7:0>(v8674))
  t403 = (0x22 * extract<7:0>(v8674))
  t404 = (0x23 * extract<7:0>(v8674))
  t405 = (0x24 * extract<7:0>(v8674))
  t406 = (0x25 * extract<7:0>(v8674))
  t407 = (0x26 * extract<7:0>(v8674))
  t408 = (0x27 * extract<7:0>(v8674))
  t409 = (0x28 * extract<7:0>(v8674))
  t410 = (0x29 * extract<7:0>(v8674))
  t411 = (0x2a * extract<7:0>(v8674))
  t412 = (0x2b * extract<7:0>(v8674))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401fdf09: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141066e18: mov rbp, rsp
    rbp = v2770;

    // 0x141066e22: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141066e2e: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141066e36: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141066e45: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141066e60: mov r15, rsi
    r15 = v2839;

    // 0x141066e7e: imul rdx, rdi
    rdx = t1;

    // 0x141066e89: sub rax, r14
    rax = t2;

    // 0x141066e8c: add rax, rcx
    rax = t3;

    // 0x141066e99: add rdi, rax
    rdi = t4;

    // 0x141066e9c: add rdi, rdx
    rdi = t5;

    // 0x141066eb3: mov rsi, rcx
    rsi = v2909;

    // 0x141066eb6: mov r8, rcx
    r8 = v2909;

    // 0x141066eb9: xor rsi, rax
    rsi = v2911;

    // 0x141066ec0: mov rcx, rsi
    rcx = v2924;

    // 0x141066ec7: mov rdx, rsi
    rdx = v2924;

    // 0x141066edb: mov r10, r8
    r10 = v2915;

    // 0x141066ede: mov r11, r8
    r11 = v2915;

    // 0x141066ee1: xor r10, r9
    r10 = v2953;

    // 0x141066ee8: mov rcx, r10
    rcx = v2966;

    // 0x141066eef: mov r8, r10
    r8 = v2966;

    // 0x141066f21: mov rsi, r11
    rsi = v2957;

    // 0x141066f2b: xor rsi, rdx
    rsi = v3033;

    // 0x141066f32: mov rcx, rsi
    rcx = v3055;

    // 0x141066f39: mov r9, rsi
    r9 = v3055;

    // 0x141066f46: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x141066f74: mov r10, rbx
    r10 = v2820;

    // 0x141066f93: or rcx, rax
    rcx = v3026;

    // 0x141066fa3: mov rsi, r11
    rsi = v2957;

    // 0x141066fa6: xor rsi, rax
    rsi = v3175;

    // 0x141066fad: mov rcx, rsi
    rcx = v3186;

    // 0x141066fb4: mov r11, rsi
    r11 = v3186;

    // 0x141066fe7: imul rax, rcx
    rax = v3265;

    // 0x141066ff8: mov r8, r10
    r8 = v3130;

    // 0x141066fff: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14106700a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141067016: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141067022: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141067031: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141067040: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14106704f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14106707b: imul rdx, rcx
    rdx = v3412;

    // 0x14106707f: mov r11, rcx
    r11 = v3389;

    // 0x141067092: lea r12, [rsi + rdi]
    r12 = v3437;

    // 0x1410670b7: add r15, rsi
    r15 = v3492;

    // 0x1410670ce: add r9, r15
    r9 = v3547;

    // 0x1410670df: mov rax, rsi
    rax = v3569;

    // 0x14106710c: imul rbx, qword ptr [rbp - 0x28]
    rbx = v3608;

    // 0x141067117: imul r14, r11
    r14 = v3628;

    // 0x14106711b: mov r12, rsi
    r12 = v3569;

    // 0x14106712d: or r12, rdx
    r12 = v3582;

    // 0x14106713a: mov rdx, rsi
    rdx = v3569;

    // 0x14106713d: mov r9, rsi
    r9 = v3569;

    // 0x141067140: xor rdx, rax
    rdx = v3679;

    // 0x141067147: mov rcx, rdx
    rcx = v3692;

    // 0x14106714e: mov r8, rdx
    r8 = v3692;

    // 0x141067165: mov rdi, r9
    rdi = v3683;

    // 0x141067168: xor rdi, rsi
    rdi = v3728;

    // 0x14106716f: mov rcx, rdi
    rcx = v3739;

    // 0x141067176: mov rdx, rdi
    rdx = v3739;

    // 0x141067198: mov rsi, r9
    rsi = v3683;

    // 0x14106719f: xor rsi, rax
    rsi = v3790;

    // 0x1410671a6: mov rcx, rsi
    rcx = v3812;

    // 0x1410671ad: mov rdi, rsi
    rdi = v3812;

    // 0x1410671e6: mov rax, r11
    rax = v3888;

    // 0x1410671ee: or rsi, rcx
    rsi = v3843;

    // 0x1410671fe: mov rdi, r9
    rdi = v3683;

    // 0x141067201: xor rdi, rsi
    rdi = v3916;

    // 0x141067208: mov rcx, rdi
    rcx = v3927;

    // 0x14106720f: mov r13, rdi
    r13 = v3927;

    // 0x14106723a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3091;

    // 0x141067247: imul rax, rcx
    rax = v3892;

    // 0x14106724b: mov r12, rcx
    r12 = v3988;

    // 0x141067260: mov rbx, qword ptr [rbp - 8]
    rbx = v2839;

    // 0x141067268: add r10, r15
    r10 = v4059;

    // 0x141067279: mov r13, qword ptr [rbp - 0x10]
    r13 = v3130;

    // 0x141067280: mov r10, r11
    r10 = v3888;

    // 0x141067283: mov r11, qword ptr [rbp - 0x98]
    r11 = v3333;

    // 0x1410672b5: mov rsi, r10
    rsi = v4107;

    // 0x1410672c8: mov r9, qword ptr [rbp - 0x28]
    r9 = v3247;

    // 0x1410672cc: imul rdi, r9
    rdi = v4125;

    // 0x1410672e0: imul r8, r12
    r8 = v4158;

    // 0x1410672ea: mov r14, qword ptr [rbp - 0x18]
    r14 = v3389;

    // 0x1410672ee: imul rax, r14
    rax = v4180;

    // 0x14106730c: mov r15, rbx
    r15 = v4067;

    // 0x14106730f: add rdi, rcx
    rdi = v4259;

    // 0x14106731f: mov rcx, r10
    rcx = v4107;

    // 0x141067332: imul rax, r9
    rax = v4302;

    // 0x141067364: mov r9, r13
    r9 = v4094;

    // 0x14106737a: imul rcx, r14
    rcx = v4335;

    // 0x14106738e: imul r8, r12
    r8 = v4364;

    // 0x1410673a2: add rbx, rsi
    rbx = v4430;

    // 0x1410673ae: mov r13, qword ptr [rbp - 0x48]
    r13 = v2792;

    // 0x1410673b2: mov rax, r13
    rax = v4463;

    // 0x1410673d3: mov rsi, r12
    rsi = v4497;

    // 0x1410673e1: add rsi, r15
    rsi = v4510;

    // 0x1410673eb: mov rcx, rdx
    rcx = v4522;

    // 0x1410673f2: add rcx, rsi
    rcx = v4514;

    // 0x141067458: mov r13, qword ptr [rbp - 0x48]
    r13 = v2792;

    // 0x14106745c: mov rax, r13
    rax = v4675;

    // 0x141067470: mov rax, r11
    rax = v4552;

    // 0x141067503: mov r8, qword ptr [rbp - 0x40]
    r8 = v4073;

    // 0x14106757b: mov r15, qword ptr [rbp - 0x18]
    r15 = v3389;

    // 0x14106757f: imul rcx, r15
    rcx = v5107;

    // 0x141067583: add rax, rdi
    rax = v5099;

    // 0x141067599: mov r14, qword ptr [rbp - 8]
    r14 = v2839;

    // 0x1410675a1: add rdx, rax
    rdx = v5141;

    // 0x1410675b2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2957;

    // 0x1410675b9: xor rsi, rax
    rsi = v5174;

    // 0x1410675c0: mov rcx, rsi
    rcx = v5185;

    // 0x1410675c7: mov rdx, rsi
    rdx = v5185;

    // 0x1410675d4: mov r8, rdx
    r8 = v5214;

    // 0x1410675e1: mov rdi, rbx
    rdi = v4959;

    // 0x1410675e4: xor rdi, rsi
    rdi = v5223;

    // 0x1410675eb: mov rcx, rdi
    rcx = v5234;

    // 0x1410675f2: mov rdx, rdi
    rdx = v5234;

    // 0x1410675f9: shr rdx, cl
    rdx = v5249;

    // 0x141067604: mov r10, r8
    r10 = v5267;

    // 0x14106761c: mov rdi, rbx
    rdi = v4959;

    // 0x14106761f: xor rdi, rsi
    rdi = v5298;

    // 0x141067626: mov rcx, rdi
    rcx = v5309;

    // 0x14106762d: mov rax, rdi
    rax = v5309;

    // 0x14106764b: mov rdi, rbx
    rdi = v4959;

    // 0x14106764e: xor rdi, rsi
    rdi = v5356;

    // 0x141067655: mov rcx, rdi
    rcx = v5367;

    // 0x14106765c: mov r8, rdi
    r8 = v5367;

    // 0x141067697: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5434;

    // 0x1410676ae: mov r8, rbx
    r8 = v4959;

    // 0x1410676b5: xor r8, rdi
    r8 = v5462;

    // 0x1410676bc: mov rcx, r8
    rcx = v5484;

    // 0x1410676c3: mov r9, r8
    r9 = v5484;

    // 0x1410676ee: mov r8, rcx
    r8 = v5545;

    // 0x141067702: mov rdi, rbx
    rdi = v4959;

    // 0x141067705: xor rdi, rax
    rdi = v5565;

    // 0x14106770c: mov rcx, rdi
    rcx = v5576;

    // 0x141067713: mov r9, rdi
    r9 = v5576;

    // 0x14106772b: mov rax, r9
    rax = v5616;

    // 0x14106774c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2807;

    // 0x141067753: mov r9, r8
    r9 = v5660;

    // 0x141067756: xor r9, rdi
    r9 = t6;

    // 0x141067759: imul r9, rdi
    r9 = t7;

    // 0x14106775d: mov rcx, r9
    rcx = v5671;

    // 0x141067760: shr rcx, 0x3c
    rcx = t8;

    // 0x141067764: mov rax, r9
    rax = v5671;

    // 0x141067767: shr rax, 0x20
    rax = t9;

    // 0x14106776b: shr rax, cl
    rax = t10;

    // 0x14106776e: add rdx, rsi
    rdx = v5442;

    // 0x141067771: xor rax, r9
    rax = t11;

    // 0x141067774: imul rax, rdi
    rax = t12;

    // 0x141067782: mov rdi, r8
    rdi = v5660;

    // 0x141067785: xor rdi, rsi
    rdi = t13;

    // 0x141067788: imul rdi, rsi
    rdi = t14;

    // 0x14106778c: mov rcx, rdi
    rcx = v5730;

    // 0x14106778f: shr rcx, 0x3c
    rcx = t15;

    // 0x141067793: mov r10, rdi
    r10 = v5730;

    // 0x141067796: shr r10, 0x20
    r10 = t16;

    // 0x14106779a: shr r10, cl
    r10 = t17;

    // 0x14106779d: xor r10, rdi
    r10 = t18;

    // 0x1410677a0: imul r10, rsi
    r10 = t19;

    // 0x1410677a4: xor rax, r10
    rax = t20;

    // 0x1410677b1: xor rsi, rax
    rsi = t21;

    // 0x1410677be: mov rdi, r8
    rdi = v5660;

    // 0x1410677c1: xor rdi, rax
    rdi = t22;

    // 0x1410677c4: imul rdi, rax
    rdi = t23;

    // 0x1410677c8: mov rcx, rdi
    rcx = v5797;

    // 0x1410677cb: shr rcx, 0x3c
    rcx = t24;

    // 0x1410677cf: mov r9, rdi
    r9 = v5797;

    // 0x1410677d2: shr r9, 0x20
    r9 = t25;

    // 0x1410677d6: shr r9, cl
    r9 = t26;

    // 0x1410677d9: xor r9, rdi
    r9 = t27;

    // 0x1410677dc: imul r9, rax
    r9 = t28;

    // 0x1410677e0: xor r9, r10
    r9 = t29;

    // 0x1410677ed: xor rax, r9
    rax = t30;

    // 0x1410677f0: mov r11, qword ptr [rbp - 0x10]
    r11 = v3130;

    // 0x14106780b: imul rdi, rcx
    rdi = v5877;

    // 0x14106780f: mov r9, rdi
    r9 = v5885;

    // 0x141067812: or rax, rsi
    rax = t31;

    // 0x141067815: sete al
    rax = t32;

    // 0x141067822: mov rdi, r8
    rdi = v5660;

    // 0x141067825: xor rdi, rsi
    rdi = t33;

    // 0x141067828: imul rdi, rsi
    rdi = t34;

    // 0x14106782c: mov rcx, rdi
    rcx = v5911;

    // 0x14106782f: shr rcx, 0x3c
    rcx = t35;

    // 0x141067833: mov rbx, rdi
    rbx = v5911;

    // 0x141067836: shr rbx, 0x20
    rbx = t36;

    // 0x14106783a: shr rbx, cl
    rbx = t37;

    // 0x14106783d: xor rbx, rdi
    rbx = t38;

    // 0x141067840: imul rbx, rsi
    rbx = t39;

    // 0x141067844: mov rcx, r15
    rcx = v5109;

    // 0x141067847: and cl, al
    rcx = t40;

    // 0x141067849: xor rbx, r10
    rbx = t41;

    // 0x14106785e: sete sil
    rsi = t42;

    // 0x141067862: movzx eax, cl
    rax = t43;

    // 0x141067865: and esi, eax
    rsi = t44;

    // 0x141067878: mov rdi, r8
    rdi = v5660;

    // 0x14106787b: xor rdi, rax
    rdi = t45;

    // 0x14106787e: imul rdi, rax
    rdi = t46;

    // 0x141067882: mov rcx, rdi
    rcx = v6015;

    // 0x141067885: shr rcx, 0x3c
    rcx = t47;

    // 0x141067889: mov r8, rdi
    r8 = v6015;

    // 0x14106788c: shr r8, 0x20
    r8 = t48;

    // 0x141067890: shr r8, cl
    r8 = t49;

    // 0x141067893: xor r8, rdi
    r8 = t50;

    // 0x141067896: imul r8, rax
    r8 = t51;

    // 0x14106789a: xor r8, r10
    r8 = t52;

    // 0x1410678a1: mov rax, r8
    rax = v6055;

    // 0x1410678a4: sub rax, rdx
    rax = t53;

    // 0x1410678a7: sub rax, r9
    rax = t54;

    // 0x1410678b4: add r10, rax
    r10 = t55;

    // 0x1410678c1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3683;

    // 0x1410678c5: xor rbx, rdi
    rbx = v6101;

    // 0x1410678cc: mov rcx, rbx
    rcx = v6112;

    // 0x1410678d3: mov r15, rbx
    r15 = v6112;

    // 0x1410678dd: imul r10, rsi
    r10 = t56;

    // 0x1410678e1: lea rax, [r9 + r10]
    rax = t57;

    // 0x1410678f7: sub r8, rax
    r8 = t58;

    // 0x1410678fa: sub r8, rdx
    r8 = t59;

    // 0x14106790f: mov rsi, r14
    rsi = v5149;

    // 0x141067925: mov r14, r15
    r14 = v6198;

    // 0x14106792e: sub r14, r10
    r14 = t60;

    // 0x141067931: sub r14, r8
    r14 = v6262;

    // 0x14106794c: mov r12, rax
    r12 = v6280;

    // 0x14106794f: xor r12, r15
    r12 = v6284;

    // 0x141067956: mov rcx, r12
    rcx = v6295;

    // 0x14106795d: mov rbx, r12
    rbx = v6295;

    // 0x141067971: add rdi, r14
    rdi = t61;

    // 0x141067985: mov r15, rax
    r15 = v6280;

    // 0x141067988: mov r11, rax
    r11 = v6280;

    // 0x14106798b: xor r15, r14
    r15 = v6345;

    // 0x141067992: mov rcx, r15
    rcx = v6358;

    // 0x141067999: mov r12, r15
    r12 = v6358;

    // 0x1410679aa: mov rax, qword ptr [rbp - 0xa8]
    rax = v4017;

    // 0x1410679df: mov r12, r11
    r12 = v6349;

    // 0x1410679e2: xor r12, r15
    r12 = v6448;

    // 0x1410679e9: mov rcx, r12
    rcx = v6459;

    // 0x1410679f0: mov r13, r12
    r13 = v6459;

    // 0x141067a25: mov rax, r11
    rax = v6349;

    // 0x141067a28: mov rsi, r11
    rsi = v6349;

    // 0x141067a32: xor rax, r12
    rax = v6532;

    // 0x141067a39: mov rcx, rax
    rcx = v6556;

    // 0x141067a40: mov r13, rax
    r13 = v6556;

    // 0x141067a54: mov r11, qword ptr [rbp - 0x80]
    r11 = v4442;

    // 0x141067a58: mov r9, qword ptr [rbp - 0x60]
    r9 = v5155;

    // 0x141067a85: mov r11, rax
    r11 = v6641;

    // 0x141067a96: mov r14, rsi
    r14 = v6536;

    // 0x141067a99: xor r14, rax
    r14 = v6661;

    // 0x141067aa0: mov rcx, r14
    rcx = v6672;

    // 0x141067aa7: mov rsi, r14
    rsi = v6672;

    // 0x141067abf: mov rax, rsi
    rax = v6712;

    // 0x141067ac9: sub rax, r10
    rax = t62;

    // 0x141067acc: sub rax, r8
    rax = v6748;

    // 0x141067acf: sub rax, rdi
    rax = v6756;

    // 0x141067adc: add rcx, rax
    rcx = t63;

    // 0x141067ae6: add rdx, qword ptr [rbp - 0x58]
    rdx = t64;

    // 0x141067aea: add rdx, r8
    rdx = v6790;

    // 0x141067aed: add rdx, rdi
    rdx = v6798;

    // 0x141067afa: add rax, rdx
    rax = t65;

    // 0x141067b01: add rax, rcx
    rax = v6816;

    // 0x141067b08: mov rax, qword ptr [rbp - 0x38]
    rax = v5267;

    // 0x141067b0c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5616;

    // 0x141067b20: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5545;

    // 0x141067b2f: lea rcx, [rax + rdx]
    rcx = v6847;

    // 0x141067b37: mov rax, qword ptr [rbp - 0x68]
    rax = v6055;

    // 0x141067b3b: sub rax, rcx
    rax = t66;

    // 0x141067b48: add rcx, rax
    rcx = t67;

    // 0x141067b4b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5986;

    // 0x141067b52: imul rcx, rdx
    rcx = t68;

    // 0x141067b64: mov r8, qword ptr [rbp - 0x28]
    r8 = v3247;

    // 0x141067b68: imul rdi, r8
    rdi = v6936;

    // 0x141067b81: sub rdi, rcx
    rdi = v6940;

    // 0x141067b91: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5857;

    // 0x141067b95: imul rsi, rcx
    rsi = v6979;

    // 0x141067bb1: imul rsi, rdx
    rsi = t69;

    // 0x141067bbc: or rdx, rcx
    rdx = t70;

    // 0x141067bcd: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3320;

    // 0x141067bd4: imul rdi, r9
    rdi = t71;

    // 0x141067bd8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4965;

    // 0x141067bdf: sub rdi, rcx
    rdi = v7070;

    // 0x141067be2: imul rdi, r8
    rdi = v7076;

    // 0x141067be6: add rdi, rcx
    rdi = v7084;

    // 0x141067be9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3683;

    // 0x141067bed: mov rax, rsi
    rax = v7096;

    // 0x141067c12: mov rdx, rsi
    rdx = v7096;

    // 0x141067c15: or rcx, rax
    rcx = v7134;

    // 0x141067c22: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3346;

    // 0x141067c29: imul r10, r14
    r10 = t72;

    // 0x141067c2d: sub r10, rcx
    r10 = v7163;

    // 0x141067c30: imul r10, r8
    r10 = v7167;

    // 0x141067c34: mov rsi, r8
    rsi = v6938;

    // 0x141067c37: add r10, rcx
    r10 = v7175;

    // 0x141067c44: mov rax, qword ptr [rbp - 0x10]
    rax = v3130;

    // 0x141067c58: mov r15, rcx
    r15 = v7202;

    // 0x141067c6d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3307;

    // 0x141067c74: sub r12, rdx
    r12 = v7246;

    // 0x141067c81: imul r8, r9
    r8 = t73;

    // 0x141067c85: sub r8, rdi
    r8 = t74;

    // 0x141067c96: imul r11, r14
    r11 = t75;

    // 0x141067c9a: sub r11, r10
    r11 = t76;

    // 0x141067ca1: mov r14, rbx
    r14 = v6869;

    // 0x141067cae: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x141067cc3: add r9, rbx
    r9 = v7304;

    // 0x141067cc6: imul r9, rsi
    r9 = v7312;

    // 0x141067cdb: add rcx, rbx
    rcx = v7330;

    // 0x141067cf3: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3372;

    // 0x141067cfa: imul rax, r15
    rax = t77;

    // 0x141067cfe: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4959;

    // 0x141067d02: sub rax, rcx
    rax = v7365;

    // 0x141067d05: imul rax, rsi
    rax = v7371;

    // 0x141067d09: add rax, rcx
    rax = v7379;

    // 0x141067d1a: imul rcx, r15
    rcx = t78;

    // 0x141067d1e: sub rcx, rax
    rcx = t79;

    // 0x141067d29: mov rax, r14
    rax = v7292;

    // 0x141067d2c: or rax, rsi
    rax = v7179;

    // 0x141067d2f: imul rax, r12
    rax = v7248;

    // 0x141067d33: add rdx, rax
    rdx = v7440;

    // 0x141067d36: mov r15, qword ptr [rbp - 0x110]
    r15 = v3359;

    // 0x141067d3d: sub r15, rdx
    r15 = t80;

    // 0x141067d40: mov r14, qword ptr [rbp - 0x70]
    r14 = v7048;

    // 0x141067d44: imul r15, r14
    r15 = t81;

    // 0x141067d48: add rax, r15
    rax = t82;

    // 0x141067d4b: sub r12, rax
    r12 = t83;

    // 0x141067d4e: mov rax, qword ptr [rbp - 0x40]
    rax = v4959;

    // 0x141067d52: sub rax, rdx
    rax = t84;

    // 0x141067d55: sub rax, r15
    rax = t85;

    // 0x141067d58: add r15, rdx
    r15 = t86;

    // 0x141067d5b: mov rdx, rax
    rdx = v7494;

    // 0x141067d5e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6227;

    // 0x141067d69: sub r12, rdx
    r12 = v7476;

    // 0x141067d6c: sub rax, rdx
    rax = v7494;

    // 0x141067d6f: add r15, rdx
    r15 = v7502;

    // 0x141067d72: mov rdx, r12
    rdx = v7518;

    // 0x141067d75: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6400;

    // 0x141067d80: sub rax, rdx
    rax = v7526;

    // 0x141067d83: add r15, rdx
    r15 = v7534;

    // 0x141067d8b: add r15, rax
    r15 = v7558;

    // 0x141067d8e: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x141067d95: mov rdx, qword ptr [rbp - 8]
    rdx = v6828;

    // 0x141067da0: mov r15, rax
    r15 = v7578;

    // 0x141067da3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3320;

    // 0x141067daa: sub rdx, rdi
    rdx = t87;

    // 0x141067dad: mov rax, r13
    rax = v7193;

    // 0x141067db0: sub rax, rdi
    rax = t88;

    // 0x141067db3: add rdi, r8
    rdi = v7088;

    // 0x141067db6: sub rdx, r8
    rdx = v7608;

    // 0x141067db9: sub rax, r8
    rax = v7618;

    // 0x141067dbc: mov rsi, rdx
    rsi = v7634;

    // 0x141067dbf: imul rsi, r14
    rsi = t89;

    // 0x141067dc3: add rdi, rsi
    rdi = t90;

    // 0x141067dc6: sub rax, rsi
    rax = t91;

    // 0x141067dc9: sub rdx, rsi
    rdx = t92;

    // 0x141067dd6: add rax, rsi
    rax = t93;

    // 0x141067dd9: mov rsi, rax
    rsi = v7682;

    // 0x141067de0: add rdi, rsi
    rdi = v7656;

    // 0x141067de3: sub rdx, rsi
    rdx = v7672;

    // 0x141067de6: sub rax, rsi
    rax = v7682;

    // 0x141067ded: add rdi, rdx
    rdi = v7696;

    // 0x141067df0: sub rax, rdx
    rax = v7712;

    // 0x141067df3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6641;

    // 0x141067dfb: add rax, rdi
    rax = v7724;

    // 0x141067e02: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3346;

    // 0x141067e09: sub rdi, r10
    rdi = t94;

    // 0x141067e0c: mov rax, r13
    rax = v7193;

    // 0x141067e0f: sub rax, r10
    rax = t95;

    // 0x141067e12: lea rsi, [r10 + r11]
    rsi = v7181;

    // 0x141067e16: sub rdi, r11
    rdi = v7767;

    // 0x141067e19: sub rax, r11
    rax = v7777;

    // 0x141067e1c: mov r8, rdi
    r8 = v7787;

    // 0x141067e1f: imul r8, r14
    r8 = t96;

    // 0x141067e23: add rsi, r8
    rsi = t97;

    // 0x141067e26: sub rax, r8
    rax = t98;

    // 0x141067e29: sub rdi, r8
    rdi = t99;

    // 0x141067e36: add rax, r8
    rax = t100;

    // 0x141067e39: mov r8, rax
    r8 = v7835;

    // 0x141067e40: mov r10, rcx
    r10 = v7512;

    // 0x141067e43: add rsi, r8
    rsi = v7809;

    // 0x141067e46: sub rdi, r8
    rdi = v7825;

    // 0x141067e49: sub rax, r8
    rax = v7835;

    // 0x141067e50: add rsi, rdi
    rsi = v7851;

    // 0x141067e53: sub rax, rdi
    rax = v7867;

    // 0x141067e5a: mov r8, rdx
    r8 = v7740;

    // 0x141067e5d: add rax, rsi
    rax = v7879;

    // 0x141067e6e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7346;

    // 0x141067e75: sub rbx, rsi
    rbx = v7330;

    // 0x141067e78: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5071;

    // 0x141067e7f: add rdx, rbx
    rdx = v7938;

    // 0x141067e82: imul rdx, r14
    rdx = t101;

    // 0x141067e86: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6349;

    // 0x141067e90: sub rdi, rsi
    rdi = v7954;

    // 0x141067e93: sub rdi, rdx
    rdi = t102;

    // 0x141067ea0: add rdi, rax
    rdi = t103;

    // 0x141067eb2: add rax, rbx
    rax = v7930;

    // 0x141067eb5: add r9, rsi
    r9 = v7920;

    // 0x141067eb8: sub rax, rdx
    rax = t104;

    // 0x141067ebb: add r9, rdx
    r9 = t105;

    // 0x141067ebe: mov rsi, rdi
    rsi = v7980;

    // 0x141067ec5: sub rax, rsi
    rax = v8010;

    // 0x141067ec8: sub rdi, rsi
    rdi = v7980;

    // 0x141067ecb: add r9, rsi
    r9 = v8018;

    // 0x141067ece: mov rbx, r12
    rbx = v7544;

    // 0x141067ed5: sub rdi, rax
    rdi = v8040;

    // 0x141067ed8: add r9, rax
    r9 = v8048;

    // 0x141067ee5: add rax, r9
    rax = t106;

    // 0x141067eec: mov r9, r8
    r9 = v7899;

    // 0x141067eef: add rax, rdi
    rax = v8080;

    // 0x141067ef9: mov rax, qword ptr [rbp - 0xd0]
    rax = v3372;

    // 0x141067f00: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7383;

    // 0x141067f04: sub rax, rdx
    rax = t107;

    // 0x141067f07: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7416;

    // 0x141067f0b: sub rax, rsi
    rax = v8117;

    // 0x141067f0e: imul r14, rax
    r14 = t108;

    // 0x141067f12: sub r13, rdx
    r13 = t109;

    // 0x141067f15: sub r13, rsi
    r13 = v8139;

    // 0x141067f18: sub r13, r14
    r13 = t110;

    // 0x141067f1b: mov r12, r14
    r12 = v8135;

    // 0x141067f28: add r13, rcx
    r13 = t111;

    // 0x141067f2b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6198;

    // 0x141067f32: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6886;

    // 0x141067f39: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6921;

    // 0x141067f3d: sub rcx, rdi
    rcx = t112;

    // 0x141067f4a: add rdx, rcx
    rdx = t113;

    // 0x141067f4d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6712;

    // 0x141067f58: sub rcx, rdi
    rcx = t114;

    // 0x141067f5b: sub rcx, rdx
    rcx = v8221;

    // 0x141067f68: add r15, rcx
    r15 = t115;

    // 0x141067f6b: mov r14, qword ptr [rbp - 0xe8]
    r14 = v7033;

    // 0x141067f72: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7004;

    // 0x141067f76: sub rdi, r14
    rdi = t116;

    // 0x141067f83: add rsi, rdi
    rsi = t117;

    // 0x141067f8a: sub rdi, rsi
    rdi = v8251;

    // 0x141067f97: add rcx, rdi
    rcx = t118;

    // 0x141067f9e: sub rdi, rcx
    rdi = v8273;

    // 0x141067fa1: mov r8, rdi
    r8 = v8295;

    // 0x141067fae: add rdi, r8
    rdi = t119;

    // 0x141067fb1: mov r8, r13
    r8 = v8167;

    // 0x141067fb8: sub rax, r12
    rax = t120;

    // 0x141067fbb: sub rax, r8
    rax = v8321;

    // 0x141067fc2: sub r13, r8
    r13 = v8167;

    // 0x141067fc5: sub r13, rax
    r13 = v8341;

    // 0x141067fd4: or r9, r10
    r9 = v7849;

    // 0x141067fd7: or r9, rbx
    r9 = v8056;

    // 0x141067fe4: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2807;

    // 0x141067feb: imul r11, rbx
    r11 = t121;

    // 0x141067ff3: add r11, rbx
    r11 = v8385;

    // 0x141067ff6: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2673;

    // 0x141068004: mov r10, qword ptr [rbp - 0x10]
    r10 = v7383;

    // 0x141068008: mov r11, qword ptr [rbp - 0x20]
    r11 = v7416;

    // 0x14106800c: add r10, r11
    r10 = v8416;

    // 0x14106800f: add r10, r12
    r10 = t122;

    // 0x141068012: add r10, r8
    r10 = v8428;

    // 0x141068015: add r10, rax
    r10 = v8436;

    // 0x141068018: add r13, r10
    r13 = v8444;

    // 0x141068022: mov rax, qword ptr [rbp - 0x38]
    rax = v5267;

    // 0x14106802d: add rax, qword ptr [rbp - 0x78]
    rax = v8473;

    // 0x141068031: add rax, qword ptr [rbp - 0x30]
    rax = t123;

    // 0x141068035: add rax, rdx
    rax = v8489;

    // 0x141068042: add rdx, rax
    rdx = t124;

    // 0x141068045: add rdx, r15
    rdx = v8507;

    // 0x14106804f: mov r12, r9
    r12 = v8403;

    // 0x14106805c: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8536;

    // 0x141068068: add rdx, qword ptr [rbp - 0x68]
    rdx = v8542;

    // 0x141068070: add rdx, r14
    rdx = t125;

    // 0x141068073: add rdx, rsi
    rdx = v8566;

    // 0x141068076: add rdx, rcx
    rdx = v8574;

    // 0x141068079: add rdx, rdi
    rdx = v8582;

    // 0x141068086: add rax, rdx
    rax = t126;

    // 0x141068089: add rax, qword ptr [rbp - 8]
    rax = t127;

    // 0x141068094: pop rbp
    rbp = v2057;

    // 0x140494d71: mov rsp, r12
    rsp = v8534;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7570;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7746;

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
    r9 = v7901;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8094;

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
    rdi = v8395;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8452;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140494d81: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t128;
    *(uint8_t*)0x7fff001fee4e = t129;
    *(uint8_t*)0x7fff001fee4d = t130;
    *(uint8_t*)0x7fff001fee4c = t131;
    *(uint8_t*)0x7fff001fee4b = t132;
    *(uint8_t*)0x7fff001fee4a = t133;
    *(uint8_t*)0x7fff001fee49 = t134;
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
    *(uint8_t*)0x7fff001fee77 = t135;
    *(uint8_t*)0x7fff001fee76 = t136;
    *(uint8_t*)0x7fff001fee75 = t137;
    *(uint8_t*)0x7fff001fee74 = t138;
    *(uint8_t*)0x7fff001fee73 = t139;
    *(uint8_t*)0x7fff001fee72 = t140;
    *(uint8_t*)0x7fff001fee71 = t141;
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
    *(uint8_t*)0x7fff001fee97 = t142;
    *(uint8_t*)0x7fff001fee96 = t143;
    *(uint8_t*)0x7fff001fee95 = t144;
    *(uint8_t*)0x7fff001fee94 = t145;
    *(uint8_t*)0x7fff001fee93 = t146;
    *(uint8_t*)0x7fff001fee92 = t147;
    *(uint8_t*)0x7fff001fee91 = t148;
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
    *(uint8_t*)0x7fff001feecf = t149;
    *(uint8_t*)0x7fff001feece = t150;
    *(uint8_t*)0x7fff001feecd = t151;
    *(uint8_t*)0x7fff001feecc = t152;
    *(uint8_t*)0x7fff001feecb = t153;
    *(uint8_t*)0x7fff001feeca = t154;
    *(uint8_t*)0x7fff001feec9 = t155;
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
    *(uint8_t*)0x7fff001fee27 = t156;
    *(uint8_t*)0x7fff001fee26 = t157;
    *(uint8_t*)0x7fff001fee25 = t158;
    *(uint8_t*)0x7fff001fee24 = t159;
    *(uint8_t*)0x7fff001fee23 = t160;
    *(uint8_t*)0x7fff001fee22 = t161;
    *(uint8_t*)0x7fff001fee21 = t162;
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
    *(uint8_t*)0x7fff001fef2f = t163;
    *(uint8_t*)0x7fff001fef2e = t164;
    *(uint8_t*)0x7fff001fef2d = t165;
    *(uint8_t*)0x7fff001fef2c = t166;
    *(uint8_t*)0x7fff001fef2b = t167;
    *(uint8_t*)0x7fff001fef2a = t168;
    *(uint8_t*)0x7fff001fef29 = t169;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t170;
    *(uint8_t*)0x7fff001fef3e = t171;
    *(uint8_t*)0x7fff001fef3d = t172;
    *(uint8_t*)0x7fff001fef3c = t173;
    *(uint8_t*)0x7fff001fef3b = t174;
    *(uint8_t*)0x7fff001fef3a = t175;
    *(uint8_t*)0x7fff001fef39 = t176;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t177;
    *(uint8_t*)0x7fff001fef46 = t178;
    *(uint8_t*)0x7fff001fef45 = t179;
    *(uint8_t*)0x7fff001fef44 = t180;
    *(uint8_t*)0x7fff001fef43 = t181;
    *(uint8_t*)0x7fff001fef42 = t182;
    *(uint8_t*)0x7fff001fef41 = t183;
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
    *(uint8_t*)0x7fff001fef67 = t184;
    *(uint8_t*)0x7fff001fef66 = t185;
    *(uint8_t*)0x7fff001fef65 = t186;
    *(uint8_t*)0x7fff001fef64 = t187;
    *(uint8_t*)0x7fff001fef63 = t188;
    *(uint8_t*)0x7fff001fef62 = t189;
    *(uint8_t*)0x7fff001fef61 = t190;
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
    *(uint8_t*)0x7fff001fef97 = t191;
    *(uint8_t*)0x7fff001fef96 = t192;
    *(uint8_t*)0x7fff001fef95 = t193;
    *(uint8_t*)0x7fff001fef94 = t194;
    *(uint8_t*)0x7fff001fef93 = t195;
    *(uint8_t*)0x7fff001fef92 = t196;
    *(uint8_t*)0x7fff001fef91 = t197;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t198;
    *(uint8_t*)0x7fff001fef9e = t199;
    *(uint8_t*)0x7fff001fef9d = t200;
    *(uint8_t*)0x7fff001fef9c = t201;
    *(uint8_t*)0x7fff001fef9b = t202;
    *(uint8_t*)0x7fff001fef9a = t203;
    *(uint8_t*)0x7fff001fef99 = t204;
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
    *(uint8_t*)0x7fff001fefb7 = t205;
    *(uint8_t*)0x7fff001fefb6 = t206;
    *(uint8_t*)0x7fff001fefb5 = t207;
    *(uint8_t*)0x7fff001fefb4 = t208;
    *(uint8_t*)0x7fff001fefb3 = t209;
    *(uint8_t*)0x7fff001fefb2 = t210;
    *(uint8_t*)0x7fff001fefb1 = t211;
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

    // 0x1403d6167: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401fdf1a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401fdf2b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141066e17: push rbp
    *(uint8_t*)0x7fff001fee37 = t184;
    *(uint8_t*)0x7fff001fee36 = t185;
    *(uint8_t*)0x7fff001fee35 = t186;
    *(uint8_t*)0x7fff001fee34 = t187;
    *(uint8_t*)0x7fff001fee33 = t188;
    *(uint8_t*)0x7fff001fee32 = t189;
    *(uint8_t*)0x7fff001fee31 = t190;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141066e2a: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141066e3e: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t212;
    *(uint8_t*)0x7fff001fed7e = t213;
    *(uint8_t*)0x7fff001fed7d = t214;
    *(uint8_t*)0x7fff001fed7c = t215;
    *(uint8_t*)0x7fff001fed7b = t216;
    *(uint8_t*)0x7fff001fed7a = t217;
    *(uint8_t*)0x7fff001fed79 = t218;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x141066e59: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd8ffaf0cc63c0f4e;

    // 0x141066e63: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2839;

    // 0x141066f24: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v2957;

    // 0x141066f59: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3013;

    // 0x141066fd2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141066fdf: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3247;

    // 0x141066ff5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x18f15e0f95ea14e6;

    // 0x141066ffb: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3130;

    // 0x141067003: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0x1d;
    *(uint8_t*)0x7fff001fed55 = 0xa9;
    *(uint8_t*)0x7fff001fed54 = 0xb3;
    *(uint8_t*)0x7fff001fed53 = 0xf8;
    *(uint8_t*)0x7fff001fed52 = 0xa2;
    *(uint8_t*)0x7fff001fed51 = 0x9f;
    *(uint64_t*)0x7fff001fed50 = v3294;

    // 0x14106700f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t219;
    *(uint8_t*)0x7fff001fed96 = t220;
    *(uint8_t*)0x7fff001fed95 = t221;
    *(uint8_t*)0x7fff001fed94 = t222;
    *(uint8_t*)0x7fff001fed93 = t223;
    *(uint8_t*)0x7fff001fed92 = t224;
    *(uint8_t*)0x7fff001fed91 = t225;
    *(uint64_t*)0x7fff001fed90 = v3307;

    // 0x14106701b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t226;
    *(uint8_t*)0x7fff001fed76 = t227;
    *(uint8_t*)0x7fff001fed75 = t228;
    *(uint8_t*)0x7fff001fed74 = t229;
    *(uint8_t*)0x7fff001fed73 = t230;
    *(uint8_t*)0x7fff001fed72 = t231;
    *(uint8_t*)0x7fff001fed71 = t232;
    *(uint64_t*)0x7fff001fed70 = v3320;

    // 0x14106702a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3333;

    // 0x141067039: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t233;
    *(uint8_t*)0x7fff001fed6e = t234;
    *(uint8_t*)0x7fff001fed6d = t235;
    *(uint8_t*)0x7fff001fed6c = t236;
    *(uint8_t*)0x7fff001fed6b = t237;
    *(uint8_t*)0x7fff001fed6a = t238;
    *(uint8_t*)0x7fff001fed69 = t239;
    *(uint64_t*)0x7fff001fed68 = v3346;

    // 0x141067048: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t240;
    *(uint8_t*)0x7fff001fed26 = t241;
    *(uint8_t*)0x7fff001fed25 = t242;
    *(uint8_t*)0x7fff001fed24 = t243;
    *(uint8_t*)0x7fff001fed23 = t244;
    *(uint8_t*)0x7fff001fed22 = t245;
    *(uint8_t*)0x7fff001fed21 = t246;
    *(uint64_t*)0x7fff001fed20 = v3359;

    // 0x141067057: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t247;
    *(uint8_t*)0x7fff001fed66 = t248;
    *(uint8_t*)0x7fff001fed65 = t249;
    *(uint8_t*)0x7fff001fed64 = t250;
    *(uint8_t*)0x7fff001fed63 = t251;
    *(uint8_t*)0x7fff001fed62 = t252;
    *(uint8_t*)0x7fff001fed61 = t253;
    *(uint64_t*)0x7fff001fed60 = v3372;

    // 0x14106706a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3091;

    // 0x141067082: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3389;

    // 0x14106708b: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1410670a7: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141067122: cmp rdx, rax
    *(bytes<0>*)<sym> = v3582;

    // 0x14106719b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3683;

    // 0x1410671ce: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3768;

    // 0x14106722d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106726b: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4073;

    // 0x1410672d9: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v4017;

    // 0x1410673a5: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4442;

    // 0x141067436: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106747a: cmp r15, rsi
    *(bytes<0>*)<sym> = v4510;

    // 0x141067481: cmp r11, rsi
    *(bytes<0>*)<sym> = v4552;

    // 0x141067495: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410674df: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410674e7: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410674f7: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106751c: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4965;

    // 0x14106752b: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106755c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xe5;
    *(uint8_t*)0x7fff001fed9e = 0xed;
    *(uint8_t*)0x7fff001fed9d = 0x4c;
    *(uint8_t*)0x7fff001fed9c = 0xf;
    *(uint8_t*)0x7fff001fed9b = 0x95;
    *(uint8_t*)0x7fff001fed9a = 0x73;
    *(uint8_t*)0x7fff001fed99 = 0x40;
    *(uint64_t*)0x7fff001fed98 = v5071;

    // 0x1410675a4: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5155;

    // 0x141067607: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xdb;
    *(uint8_t*)0x7fff001fedfe = 0x6f;
    *(uint8_t*)0x7fff001fedfd = 0x50;
    *(uint8_t*)0x7fff001fedfc = 0x87;
    *(uint8_t*)0x7fff001fedfb = 0xe;
    *(uint8_t*)0x7fff001fedfa = 0x6;
    *(uint8_t*)0x7fff001fedf9 = 0x4f;
    *(uint64_t*)0x7fff001fedf8 = v5267;

    // 0x1410676b1: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4959;

    // 0x1410676e1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3fb0c6126c904f0d;

    // 0x1410676f1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5545;

    // 0x141067727: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5616;

    // 0x1410677fa: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5857;

    // 0x141067856: cmp rbx, rax
    *(bytes<0>*)<sym> = t254;

    // 0x141067862: movzx eax, cl
    *(bytes<0>*)<sym> = t255;
    *(bytes<0>*)<sym> = t256;

    // 0x141067865: and esi, eax
    *(bytes<0>*)<sym> = t257;

    // 0x141067867: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t258;
    *(uint8_t*)0x7fff001fed46 = t259;
    *(uint8_t*)0x7fff001fed45 = t260;
    *(uint8_t*)0x7fff001fed44 = t261;
    *(uint8_t*)0x7fff001fed43 = t262;
    *(uint8_t*)0x7fff001fed42 = t263;
    *(uint8_t*)0x7fff001fed41 = t264;
    *(uint64_t*)0x7fff001fed40 = v5986;

    // 0x14106789d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t265;
    *(uint8_t*)0x7fff001fedce = t266;
    *(uint8_t*)0x7fff001fedcd = t267;
    *(uint8_t*)0x7fff001fedcc = t268;
    *(uint8_t*)0x7fff001fedcb = t269;
    *(uint8_t*)0x7fff001fedca = t270;
    *(uint8_t*)0x7fff001fedc9 = t271;
    *(uint64_t*)0x7fff001fedc8 = v6055;

    // 0x1410678e5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t272;
    *(uint8_t*)0x7fff001fedde = t273;
    *(uint8_t*)0x7fff001feddd = t274;
    *(uint8_t*)0x7fff001feddc = t275;
    *(uint8_t*)0x7fff001feddb = t276;
    *(uint8_t*)0x7fff001fedda = t277;
    *(uint8_t*)0x7fff001fedd9 = t278;
    *(uint64_t*)0x7fff001fedd8 = v6145;

    // 0x1410678e9: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v5889;

    // 0x141067908: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x20;
    *(uint8_t*)0x7fff001fedae = 0xef;
    *(uint8_t*)0x7fff001fedad = 0x16;
    *(uint8_t*)0x7fff001fedac = 0x35;
    *(uint8_t*)0x7fff001fedab = 0x78;
    *(uint8_t*)0x7fff001fedaa = 0x69;
    *(uint8_t*)0x7fff001feda9 = 0x5d;
    *(uint64_t*)0x7fff001feda8 = v6198;

    // 0x14106791a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6227;

    // 0x1410679b3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6400;

    // 0x1410679ce: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9e91a6aa3adae1c5;

    // 0x141067a14: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa4edf7d86575972c;

    // 0x141067a2b: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6349;

    // 0x141067a5c: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v6589;

    // 0x141067a74: cmp r13, rax
    *(bytes<0>*)<sym> = 0xba585d377265297c;

    // 0x141067a88: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6641;

    // 0x141067abb: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x2c;
    *(uint8_t*)0x7fff001fedb6 = 0x23;
    *(uint8_t*)0x7fff001fedb5 = 0xb9;
    *(uint8_t*)0x7fff001fedb4 = 0x2d;
    *(uint8_t*)0x7fff001fedb3 = 0x71;
    *(uint8_t*)0x7fff001fedb2 = 0xc6;
    *(uint8_t*)0x7fff001fedb1 = 0xd6;
    *(uint64_t*)0x7fff001fedb0 = v6712;

    // 0x141067b04: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t279;
    *(uint8_t*)0x7fff001fee2e = t280;
    *(uint8_t*)0x7fff001fee2d = t281;
    *(uint8_t*)0x7fff001fee2c = t282;
    *(uint8_t*)0x7fff001fee2b = t283;
    *(uint8_t*)0x7fff001fee2a = t284;
    *(uint8_t*)0x7fff001fee29 = t285;
    *(uint64_t*)0x7fff001fee28 = v6828;

    // 0x141067b2b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6871;

    // 0x141067b33: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xdb;
    *(uint8_t*)0x7fff001fedde = 0x6f;
    *(uint8_t*)0x7fff001feddd = 0x50;
    *(uint8_t*)0x7fff001feddc = 0x87;
    *(uint8_t*)0x7fff001feddb = 0xe;
    *(uint8_t*)0x7fff001fedda = 0x6;
    *(uint8_t*)0x7fff001fedd9 = 0x4f;
    *(uint64_t*)0x7fff001fedd8 = v6886;

    // 0x141067b56: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t286;
    *(uint8_t*)0x7fff001fee06 = t287;
    *(uint8_t*)0x7fff001fee05 = t288;
    *(uint8_t*)0x7fff001fee04 = t289;
    *(uint8_t*)0x7fff001fee03 = t290;
    *(uint8_t*)0x7fff001fee02 = t291;
    *(uint8_t*)0x7fff001fee01 = t292;
    *(uint64_t*)0x7fff001fee00 = v6921;

    // 0x141067b7d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6954;

    // 0x141067b99: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x9f;
    *(uint8_t*)0x7fff001fedd6 = 0x7e;
    *(uint8_t*)0x7fff001fedd5 = 0x67;
    *(uint8_t*)0x7fff001fedd4 = 0x87;
    *(uint8_t*)0x7fff001fedd3 = 0x93;
    *(uint8_t*)0x7fff001fedd2 = 0x62;
    *(uint8_t*)0x7fff001fedd1 = 0x72;
    *(uint64_t*)0x7fff001fedd0 = v6989;

    // 0x141067ba0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xbc;
    *(uint8_t*)0x7fff001fede6 = 0x3e;
    *(uint8_t*)0x7fff001fede5 = 0x99;
    *(uint8_t*)0x7fff001fede4 = 0xf4;
    *(uint8_t*)0x7fff001fede3 = 0x3f;
    *(uint8_t*)0x7fff001fede2 = 0x83;
    *(uint8_t*)0x7fff001fede1 = 0x2a;
    *(uint64_t*)0x7fff001fede0 = v7004;

    // 0x141067bb5: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t293;
    *(uint8_t*)0x7fff001fed4e = t294;
    *(uint8_t*)0x7fff001fed4d = t295;
    *(uint8_t*)0x7fff001fed4c = t296;
    *(uint8_t*)0x7fff001fed4b = t297;
    *(uint8_t*)0x7fff001fed4a = t298;
    *(uint8_t*)0x7fff001fed49 = t299;
    *(uint64_t*)0x7fff001fed48 = v7033;

    // 0x141067bbf: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t300;
    *(uint8_t*)0x7fff001fedc6 = t301;
    *(uint8_t*)0x7fff001fedc5 = t302;
    *(uint8_t*)0x7fff001fedc4 = t303;
    *(uint8_t*)0x7fff001fedc3 = t304;
    *(uint8_t*)0x7fff001fedc2 = t305;
    *(uint8_t*)0x7fff001fedc1 = t306;
    *(uint64_t*)0x7fff001fedc0 = v7048;

    // 0x141067c5b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x5f;
    *(uint8_t*)0x7fff001feda6 = 0x8d;
    *(uint8_t*)0x7fff001feda5 = 0x21;
    *(uint8_t*)0x7fff001feda4 = 0xd4;
    *(uint8_t*)0x7fff001feda3 = 0x43;
    *(uint8_t*)0x7fff001feda2 = 0x41;
    *(uint8_t*)0x7fff001feda1 = 0xf2;
    *(uint64_t*)0x7fff001feda0 = v7202;

    // 0x141067ce2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7346;

    // 0x141067d0c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
    *(uint64_t*)0x7fff001fee20 = v7383;

    // 0x141067d25: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7416;

    // 0x141067d99: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t314;
    *(uint8_t*)0x7fff001fee46 = t315;
    *(uint8_t*)0x7fff001fee45 = t316;
    *(uint8_t*)0x7fff001fee44 = t317;
    *(uint8_t*)0x7fff001fee43 = t318;
    *(uint8_t*)0x7fff001fee42 = t319;
    *(uint8_t*)0x7fff001fee41 = t320;
    *(uint64_t*)0x7fff001fee40 = v7580;

    // 0x141067d9c: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
    *(uint64_t*)0x7fff001fee48 = v7570;

    // 0x141067dfe: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
    *(uint64_t*)0x7fff001fee70 = v7746;

    // 0x141067e60: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v7901;

    // 0x141067ef2: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t342;
    *(uint8_t*)0x7fff001fef36 = t343;
    *(uint8_t*)0x7fff001fef35 = t344;
    *(uint8_t*)0x7fff001fef34 = t345;
    *(uint8_t*)0x7fff001fef33 = t346;
    *(uint8_t*)0x7fff001fef32 = t347;
    *(uint8_t*)0x7fff001fef31 = t348;
    *(uint64_t*)0x7fff001fef30 = v8094;

    // 0x141067ffd: mov qword ptr [r9 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
    *(uint64_t*)0x7fff001fef98 = v8395;

    // 0x14106801b: mov qword ptr [r9 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
    *(uint64_t*)0x7fff001fefb0 = v8452;

    // 0x141068048: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t363;
    *(uint8_t*)0x7fff001fefde = t364;
    *(uint8_t*)0x7fff001fefdd = t365;
    *(uint8_t*)0x7fff001fefdc = t366;
    *(uint8_t*)0x7fff001fefdb = t367;
    *(uint8_t*)0x7fff001fefda = t368;
    *(uint8_t*)0x7fff001fefd9 = t369;
    *(uint64_t*)0x7fff001fefd8 = v8515;

    // 0x140494d74: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x140494d79;

    // 0x140494d81: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x140494d85;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t370;
    *(uint8_t*)0xe5ed4c0f957340ae = t370;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t371;
    *(uint8_t*)0xe5ed4c0f957340ae = t371;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t372;
    *(uint8_t*)0xe5ed4c0f957340ae = t372;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t373;
    *(uint8_t*)0xe5ed4c0f957340ae = t373;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t374;
    *(uint8_t*)0xe5ed4c0f957340ae = t374;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t375;
    *(uint8_t*)0xe5ed4c0f957340ae = t375;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t376;
    *(uint8_t*)0xe5ed4c0f957340ae = t376;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t377;
    *(uint8_t*)0xe5ed4c0f957340ae = t377;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t378;
    *(uint8_t*)0xe5ed4c0f957340ae = t378;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t379;
    *(uint8_t*)0xe5ed4c0f957340ae = t379;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t380;
    *(uint8_t*)0xe5ed4c0f957340ae = t380;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t381;
    *(uint8_t*)0xe5ed4c0f957340ae = t381;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t382;
    *(uint8_t*)0xe5ed4c0f957340ae = t382;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t383;
    *(uint8_t*)0xe5ed4c0f957340ae = t383;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t384;
    *(uint8_t*)0xe5ed4c0f957340ae = t384;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t385;
    *(uint8_t*)0xe5ed4c0f957340ae = t385;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t386;
    *(uint8_t*)0xe5ed4c0f957340ae = t386;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t387;
    *(uint8_t*)0xe5ed4c0f957340ae = t387;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t388;
    *(uint8_t*)0xe5ed4c0f957340ae = t388;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t389;
    *(uint8_t*)0xe5ed4c0f957340ae = t389;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t390;
    *(uint8_t*)0xe5ed4c0f957340ae = t390;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t391;
    *(uint8_t*)0xe5ed4c0f957340ae = t391;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t392;
    *(uint8_t*)0xe5ed4c0f957340ae = t392;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t393;
    *(uint8_t*)0xe5ed4c0f957340ae = t393;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t394;
    *(uint8_t*)0xe5ed4c0f957340ae = t394;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t395;
    *(uint8_t*)0xe5ed4c0f957340ae = t395;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t396;
    *(uint8_t*)0xe5ed4c0f957340ae = t396;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t397;
    *(uint8_t*)0xe5ed4c0f957340ae = t397;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t398;
    *(uint8_t*)0xe5ed4c0f957340ae = t398;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t399;
    *(uint8_t*)0xe5ed4c0f957340ae = t399;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t400;
    *(uint8_t*)0xe5ed4c0f957340ae = t400;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t401;
    *(uint8_t*)0xe5ed4c0f957340ae = t401;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t402;
    *(uint8_t*)0xe5ed4c0f957340ae = t402;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t403;
    *(uint8_t*)0xe5ed4c0f957340ae = t403;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t404;
    *(uint8_t*)0xe5ed4c0f957340ae = t404;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t405;
    *(uint8_t*)0xe5ed4c0f957340ae = t405;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t406;
    *(uint8_t*)0xe5ed4c0f957340ae = t406;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t407;
    *(uint8_t*)0xe5ed4c0f957340ae = t407;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t408;
    *(uint8_t*)0xe5ed4c0f957340ae = t408;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t409;
    *(uint8_t*)0xe5ed4c0f957340ae = t409;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t410;
    *(uint8_t*)0xe5ed4c0f957340ae = t410;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t411;
    *(uint8_t*)0xe5ed4c0f957340ae = t411;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t412;
    *(uint8_t*)0xe5ed4c0f957340ae = t412;
```
