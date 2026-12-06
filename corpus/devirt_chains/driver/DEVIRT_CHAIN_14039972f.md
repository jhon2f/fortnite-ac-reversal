# Devirtualized pseudocode — chain driver_14039972f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039972f` |
| seed | `0x62aecceaa3543463` |
| insns_emulated | `10000` |
| expected_insns | `1241` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd289ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1199 |
| raw mem_writes | 18797 |
| stmts after lifting | 19996 |
| constant-only writes before fold | 19014 |
| constant-only writes after fold  | 19014 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 18339 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd289bc
```

## CSE common sub-expressions

```
    t1 = (v4087 - v4079)
    t2 = (v4097 + v4089)
    t3 = (v4157 + v4165)
    t4 = (v4186 + v4180)
    t5 = (v4228 * v4230)
    t6 = (v4358 & 0xffffffffffffff00)
    t7 = (v4367 | v4360)
    t8 = (v4376 * v4369)
    t9 = (v4382 * v4369)
   t10 = (v4384 + v4356)
   t11 = (v4446 * v4165)
   t12 = (v4448 + v4157)
   t13 = (v4452 - v4169)
   t14 = (v4169 + v4148)
   t15 = (v4476 + v4468)
   t16 = (0x8 + v4711)
   t17 = (v4719 >> 0x27)
   t18 = (v4717 & v4728)
   t19 = zext<?>(v4745)
   t20 = (v4746 << 0x27)
   t21 = (v4754 | v4730)
   t22 = (v4789 - v4761)
   t23 = (v6387 ^ v6385)
   t24 = (v6389 * v6385)
   t25 = (v6400 >> 0x3c)
   t26 = (v6409 >> 0x20)
   t27 = (v6411 >> (zext<64>(extract<7:0>(v6402)) & 0x3f))
   t28 = (v6418 ^ v6396)
   t29 = (v6434 ^ v6432)
   t30 = (v6436 * v6432)
   t31 = (v6447 >> 0x3c)
   t32 = (v6456 >> 0x20)
   t33 = (v6458 >> (zext<64>(extract<7:0>(v6449)) & 0x3f))
   t34 = (v6425 * v6385)
   t35 = (v6465 ^ v6443)
   t36 = (v6476 * v6432)
   t37 = (v6472 ^ v6483)
   t38 = (v6496 ^ v6494)
   t39 = (v6498 * v6494)
   t40 = (v6509 >> 0x3c)
   t41 = (v6518 >> 0x20)
   t42 = (v6520 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
   t43 = (v6534 ^ v6487)
   t44 = (v6527 ^ v6505)
   t45 = (v6543 * v6494)
   t46 = (v6550 ^ v6483)
   t47 = (v6561 ^ v6554)
   t48 = (v6563 | v6536)
   t49 = (v6579 ^ v6577)
   t50 = (v6581 * v6577)
   t51 = (v6592 >> 0x3c)
   t52 = (v6601 >> 0x20)
   t53 = (v6603 >> (zext<64>(extract<7:0>(v6594)) & 0x3f))
   t54 = (v6610 ^ v6588)
   t55 = (v6617 * v6577)
   t56 = (v6624 ^ v6483)
   t57 = (v6635 ^ v6628)
   t58 = (v6637 | v6570)
   t59 = concat(0x0, ((v6696 == 1) ? 0x1 : 0x0))
   t60 = (v4711 ^ v6717)
   t61 = (v6719 * v6717)
   t62 = (v6730 >> 0x3c)
   t63 = (v6739 >> 0x20)
   t64 = (v6741 >> (zext<64>(extract<7:0>(v6732)) & 0x3f))
   t65 = (v6748 ^ v6726)
   t66 = (v6790 * v6717)
   t67 = (v6797 ^ v6483)
   t68 = (v6879 + v6829)
   t69 = (v7366 * v7368)
   t70 = (v7761 * v7763)
   t71 = (v7769 * v7763)
   t72 = (v7763 - v7775)
   t73 = (v7765 - v7789)
   t74 = (v8003 - v7984)
   t75 = (v8013 + v8005)
   t76 = (v7771 - v7789)
   t77 = (v8090 * v8092)
   t78 = (v8478 * v8459)
   t79 = (v8476 * v8459)
   t80 = (v8514 * v8459)
   t81 = (v8459 & 0xffffffffffffff00)
   t82 = (v8555 | v8548)
   t83 = (v8564 * v8557)
   t84 = (v8566 + v8506)
   t85 = (v8557 + v8506)
   t86 = (v9365 * v9363)
   t87 = (v9371 >> 0x20)
   t88 = (v9380 >> 0x3c)
   t89 = (v9373 >> (zext<64>(extract<7:0>(v9382)) & 0x3f))
   t90 = (v9389 ^ v9367)
   t91 = (v9398 * v9363)
   t92 = (v9405 ^ v9359)
   t93 = (v9430 * v9409)
   t94 = -(v9432)
   t95 = (v9448 * v9409)
   t96 = (v9454 ^ v9359)
   t97 = (v9456 ^ v9450)
   t98 = (v9470 * v9409)
   t99 = (v9476 - v9472)
  t100 = extract<63:56>(v2048)
  t101 = extract<55:48>(v2048)
  t102 = extract<47:40>(v2048)
  t103 = extract<39:32>(v2048)
  t104 = extract<31:24>(v2048)
  t105 = extract<23:16>(v2048)
  t106 = extract<15:8>(v2048)
  t107 = extract<63:56>(v2050)
  t108 = extract<55:48>(v2050)
  t109 = extract<47:40>(v2050)
  t110 = extract<39:32>(v2050)
  t111 = extract<31:24>(v2050)
  t112 = extract<23:16>(v2050)
  t113 = extract<15:8>(v2050)
  t114 = extract<63:56>(v2054)
  t115 = extract<55:48>(v2054)
  t116 = extract<47:40>(v2054)
  t117 = extract<39:32>(v2054)
  t118 = extract<31:24>(v2054)
  t119 = extract<23:16>(v2054)
  t120 = extract<15:8>(v2054)
  t121 = extract<63:56>(v2058)
  t122 = extract<55:48>(v2058)
  t123 = extract<47:40>(v2058)
  t124 = extract<39:32>(v2058)
  t125 = extract<31:24>(v2058)
  t126 = extract<23:16>(v2058)
  t127 = extract<15:8>(v2058)
  t128 = extract<63:56>(v2056)
  t129 = extract<55:48>(v2056)
  t130 = extract<47:40>(v2056)
  t131 = extract<39:32>(v2056)
  t132 = extract<31:24>(v2056)
  t133 = extract<23:16>(v2056)
  t134 = extract<15:8>(v2056)
  t135 = extract<63:56>(v2051)
  t136 = extract<55:48>(v2051)
  t137 = extract<47:40>(v2051)
  t138 = extract<39:32>(v2051)
  t139 = extract<31:24>(v2051)
  t140 = extract<23:16>(v2051)
  t141 = extract<15:8>(v2051)
  t142 = extract<63:56>(v2053)
  t143 = extract<55:48>(v2053)
  t144 = extract<47:40>(v2053)
  t145 = extract<39:32>(v2053)
  t146 = extract<31:24>(v2053)
  t147 = extract<23:16>(v2053)
  t148 = extract<15:8>(v2053)
  t149 = extract<63:56>(v2055)
  t150 = extract<55:48>(v2055)
  t151 = extract<47:40>(v2055)
  t152 = extract<39:32>(v2055)
  t153 = extract<31:24>(v2055)
  t154 = extract<23:16>(v2055)
  t155 = extract<15:8>(v2055)
  t156 = extract<63:56>(v2057)
  t157 = extract<55:48>(v2057)
  t158 = extract<47:40>(v2057)
  t159 = extract<39:32>(v2057)
  t160 = extract<31:24>(v2057)
  t161 = extract<23:16>(v2057)
  t162 = extract<15:8>(v2057)
  t163 = extract<63:56>(v2403)
  t164 = extract<55:48>(v2403)
  t165 = extract<47:40>(v2403)
  t166 = extract<39:32>(v2403)
  t167 = extract<31:24>(v2403)
  t168 = extract<23:16>(v2403)
  t169 = extract<15:8>(v2403)
  t170 = extract<63:56>(v2059)
  t171 = extract<55:48>(v2059)
  t172 = extract<47:40>(v2059)
  t173 = extract<39:32>(v2059)
  t174 = extract<31:24>(v2059)
  t175 = extract<23:16>(v2059)
  t176 = extract<15:8>(v2059)
  t177 = extract<63:56>(v2049)
  t178 = extract<55:48>(v2049)
  t179 = extract<47:40>(v2049)
  t180 = extract<39:32>(v2049)
  t181 = extract<31:24>(v2049)
  t182 = extract<23:16>(v2049)
  t183 = extract<15:8>(v2049)
  t184 = extract<63:56>(v3081)
  t185 = extract<55:48>(v3081)
  t186 = extract<47:40>(v3081)
  t187 = extract<39:32>(v3081)
  t188 = extract<31:24>(v3081)
  t189 = extract<23:16>(v3081)
  t190 = extract<15:8>(v3081)
  t191 = extract<63:56>(v3146)
  t192 = extract<55:48>(v3146)
  t193 = extract<47:40>(v3146)
  t194 = extract<39:32>(v3146)
  t195 = extract<31:24>(v3146)
  t196 = extract<23:16>(v3146)
  t197 = extract<15:8>(v3146)
  t198 = extract<63:56>(v3205)
  t199 = extract<55:48>(v3205)
  t200 = extract<47:40>(v3205)
  t201 = extract<39:32>(v3205)
  t202 = extract<31:24>(v3205)
  t203 = extract<23:16>(v3205)
  t204 = extract<15:8>(v3205)
  t205 = extract<63:56>(v3218)
  t206 = extract<55:48>(v3218)
  t207 = extract<47:40>(v3218)
  t208 = extract<39:32>(v3218)
  t209 = extract<31:24>(v3218)
  t210 = extract<23:16>(v3218)
  t211 = extract<15:8>(v3218)
  t212 = extract<63:56>(v4194)
  t213 = extract<55:48>(v4194)
  t214 = extract<47:40>(v4194)
  t215 = extract<39:32>(v4194)
  t216 = extract<31:24>(v4194)
  t217 = extract<23:16>(v4194)
  t218 = extract<15:8>(v4194)
  t219 = extract<63:56>(v4240)
  t220 = extract<55:48>(v4240)
  t221 = extract<47:40>(v4240)
  t222 = extract<39:32>(v4240)
  t223 = extract<31:24>(v4240)
  t224 = extract<23:16>(v4240)
  t225 = extract<15:8>(v4240)
  t226 = extract<63:56>(v4427)
  t227 = extract<55:48>(v4427)
  t228 = extract<47:40>(v4427)
  t229 = extract<39:32>(v4427)
  t230 = extract<31:24>(v4427)
  t231 = extract<23:16>(v4427)
  t232 = extract<15:8>(v4427)
  t233 = extract<63:56>(v4490)
  t234 = extract<55:48>(v4490)
  t235 = extract<47:40>(v4490)
  t236 = extract<39:32>(v4490)
  t237 = extract<31:24>(v4490)
  t238 = extract<23:16>(v4490)
  t239 = extract<15:8>(v4490)
  t240 = extract<63:56>(v4632)
  t241 = extract<55:48>(v4632)
  t242 = extract<47:40>(v4632)
  t243 = extract<39:32>(v4632)
  t244 = extract<31:24>(v4632)
  t245 = extract<23:16>(v4632)
  t246 = extract<15:8>(v4632)
  t247 = extract<63:56>(v4672)
  t248 = extract<55:48>(v4672)
  t249 = extract<47:40>(v4672)
  t250 = extract<39:32>(v4672)
  t251 = extract<31:24>(v4672)
  t252 = extract<23:16>(v4672)
  t253 = extract<15:8>(v4672)
  t254 = extract<63:56>(v4685)
  t255 = extract<55:48>(v4685)
  t256 = extract<47:40>(v4685)
  t257 = extract<39:32>(v4685)
  t258 = extract<31:24>(v4685)
  t259 = extract<23:16>(v4685)
  t260 = extract<15:8>(v4685)
  t261 = (v4730 - 0x8)
  t262 = (extract<31:0>(v4721) + zext<?>(v4739))
  t263 = extract<63:56>(v4805)
  t264 = extract<55:48>(v4805)
  t265 = extract<47:40>(v4805)
  t266 = extract<39:32>(v4805)
  t267 = extract<31:24>(v4805)
  t268 = extract<23:16>(v4805)
  t269 = extract<15:8>(v4805)
  t270 = extract<63:56>(v4831)
  t271 = extract<55:48>(v4831)
  t272 = extract<47:40>(v4831)
  t273 = extract<39:32>(v4831)
  t274 = extract<31:24>(v4831)
  t275 = extract<23:16>(v4831)
  t276 = extract<15:8>(v4831)
  t277 = extract<63:56>(v4844)
  t278 = extract<55:48>(v4844)
  t279 = extract<47:40>(v4844)
  t280 = extract<39:32>(v4844)
  t281 = extract<31:24>(v4844)
  t282 = extract<23:16>(v4844)
  t283 = extract<15:8>(v4844)
  t284 = extract<63:56>(v4857)
  t285 = extract<55:48>(v4857)
  t286 = extract<47:40>(v4857)
  t287 = extract<39:32>(v4857)
  t288 = extract<31:24>(v4857)
  t289 = extract<23:16>(v4857)
  t290 = extract<15:8>(v4857)
  t291 = extract<63:56>(v4870)
  t292 = extract<55:48>(v4870)
  t293 = extract<47:40>(v4870)
  t294 = extract<39:32>(v4870)
  t295 = extract<31:24>(v4870)
  t296 = extract<23:16>(v4870)
  t297 = extract<15:8>(v4870)
  t298 = extract<63:56>(v4883)
  t299 = extract<55:48>(v4883)
  t300 = extract<47:40>(v4883)
  t301 = extract<39:32>(v4883)
  t302 = extract<31:24>(v4883)
  t303 = extract<23:16>(v4883)
  t304 = extract<15:8>(v4883)
  t305 = extract<63:56>(v6801)
  t306 = extract<55:48>(v6801)
  t307 = extract<47:40>(v6801)
  t308 = extract<39:32>(v6801)
  t309 = extract<31:24>(v6801)
  t310 = extract<23:16>(v6801)
  t311 = extract<15:8>(v6801)
  t312 = extract<63:56>(v7442)
  t313 = extract<55:48>(v7442)
  t314 = extract<47:40>(v7442)
  t315 = extract<39:32>(v7442)
  t316 = extract<31:24>(v7442)
  t317 = extract<23:16>(v7442)
  t318 = extract<15:8>(v7442)
  t319 = extract<63:56>(v7789)
  t320 = extract<55:48>(v7789)
  t321 = extract<47:40>(v7789)
  t322 = extract<39:32>(v7789)
  t323 = extract<31:24>(v7789)
  t324 = extract<23:16>(v7789)
  t325 = extract<15:8>(v7789)
  t326 = extract<63:56>(v8328)
  t327 = extract<55:48>(v8328)
  t328 = extract<47:40>(v8328)
  t329 = extract<39:32>(v8328)
  t330 = extract<31:24>(v8328)
  t331 = extract<23:16>(v8328)
  t332 = extract<15:8>(v8328)
  t333 = extract<63:56>(v8370)
  t334 = extract<55:48>(v8370)
  t335 = extract<47:40>(v8370)
  t336 = extract<39:32>(v8370)
  t337 = extract<31:24>(v8370)
  t338 = extract<23:16>(v8370)
  t339 = extract<15:8>(v8370)
  t340 = extract<63:56>(v8406)
  t341 = extract<55:48>(v8406)
  t342 = extract<47:40>(v8406)
  t343 = extract<39:32>(v8406)
  t344 = extract<31:24>(v8406)
  t345 = extract<23:16>(v8406)
  t346 = extract<15:8>(v8406)
  t347 = extract<63:56>(v8516)
  t348 = extract<55:48>(v8516)
  t349 = extract<47:40>(v8516)
  t350 = extract<39:32>(v8516)
  t351 = extract<31:24>(v8516)
  t352 = extract<23:16>(v8516)
  t353 = extract<15:8>(v8516)
  t354 = extract<63:56>(v8754)
  t355 = extract<55:48>(v8754)
  t356 = extract<47:40>(v8754)
  t357 = extract<39:32>(v8754)
  t358 = extract<31:24>(v8754)
  t359 = extract<23:16>(v8754)
  t360 = extract<15:8>(v8754)
  t361 = extract<63:56>(v8982)
  t362 = extract<55:48>(v8982)
  t363 = extract<47:40>(v8982)
  t364 = extract<39:32>(v8982)
  t365 = extract<31:24>(v8982)
  t366 = extract<23:16>(v8982)
  t367 = extract<15:8>(v8982)
  t368 = extract<63:56>(v9237)
  t369 = extract<55:48>(v9237)
  t370 = extract<47:40>(v9237)
  t371 = extract<39:32>(v9237)
  t372 = extract<31:24>(v9237)
  t373 = extract<23:16>(v9237)
  t374 = extract<15:8>(v9237)
  t375 = extract<63:56>(v9245)
  t376 = extract<55:48>(v9245)
  t377 = extract<47:40>(v9245)
  t378 = extract<39:32>(v9245)
  t379 = extract<31:24>(v9245)
  t380 = extract<23:16>(v9245)
  t381 = extract<15:8>(v9245)
  t382 = extract<63:56>(v9277)
  t383 = extract<55:48>(v9277)
  t384 = extract<47:40>(v9277)
  t385 = extract<39:32>(v9277)
  t386 = extract<31:24>(v9277)
  t387 = extract<23:16>(v9277)
  t388 = extract<15:8>(v9277)
  t389 = extract<63:56>(v9275)
  t390 = extract<55:48>(v9275)
  t391 = extract<47:40>(v9275)
  t392 = extract<39:32>(v9275)
  t393 = extract<31:24>(v9275)
  t394 = extract<23:16>(v9275)
  t395 = extract<15:8>(v9275)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ac0cbc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14011485d: mov rbp, rsp
    rbp = v2770;

    // 0x140114864: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14011486c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140114874: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1401148ce: imul r11, r8
    r11 = v2882;

    // 0x1401148e2: mov rsi, r10
    rsi = v2805;

    // 0x1401148f3: mov rax, rsi
    rax = v2913;

    // 0x1401148f9: mov rdi, rax
    rdi = v2924;

    // 0x14011490c: mov rax, rcx
    rax = v2904;

    // 0x140114912: add rax, rdi
    rax = v2929;

    // 0x14011491f: lea rcx, [rax + rdi]
    rcx = v2958;

    // 0x140114932: add rdi, rdi
    rdi = v2972;

    // 0x140114935: mov rsi, rcx
    rsi = v2960;

    // 0x140114938: sub rcx, rdi
    rcx = v2960;

    // 0x14011493b: mov rdi, rax
    rdi = v2950;

    // 0x140114947: mov rdi, rax
    rdi = v2950;

    // 0x140114966: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140114972: mov rax, r12
    rax = v2673;

    // 0x140114981: mov r9, qword ptr [rax + 0xc0]
    r9 = v2390;

    // 0x14011498e: mov rsi, qword ptr [rax + 0xe8]
    rsi = v2051;

    // 0x1401149b5: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1401149c0: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1401149e3: mov rdi, r10
    rdi = v2805;

    // 0x1401149e6: xor rdi, rsi
    rdi = v3244;

    // 0x1401149ed: mov rcx, rdi
    rcx = v3255;

    // 0x1401149f4: mov rax, rdi
    rax = v3255;

    // 0x140114a0b: mov rbx, r10
    rbx = v2805;

    // 0x140114a0e: xor rbx, r11
    rbx = v3291;

    // 0x140114a15: mov rcx, rbx
    rcx = v3302;

    // 0x140114a1c: mov rdi, rbx
    rdi = v3302;

    // 0x140114a3e: mov r11, r10
    r11 = v2805;

    // 0x140114a41: xor r11, rsi
    r11 = v3353;

    // 0x140114a48: mov rcx, r11
    rcx = v3364;

    // 0x140114a4f: mov rbx, r11
    rbx = v3364;

    // 0x140114a87: mov r11, r10
    r11 = v2805;

    // 0x140114a8a: xor r11, rsi
    r11 = v3430;

    // 0x140114a91: mov rcx, r11
    rcx = v3441;

    // 0x140114a98: mov rbx, r11
    rbx = v3441;

    // 0x140114acc: mov r11, r10
    r11 = v2805;

    // 0x140114acf: xor r11, rdi
    r11 = v3513;

    // 0x140114ad6: mov rcx, r11
    rcx = v3524;

    // 0x140114add: mov rbx, r11
    rbx = v3524;

    // 0x140114b10: mov r11, r12
    r11 = v3115;

    // 0x140114b1a: mov rcx, r11
    rcx = v3608;

    // 0x140114b21: mov rax, r11
    rax = v3608;

    // 0x140114b38: mov r14, r12
    r14 = v3115;

    // 0x140114b42: mov rcx, r14
    rcx = v3655;

    // 0x140114b49: mov rbx, r14
    rbx = v3655;

    // 0x140114b6b: mov r11, r12
    r11 = v3115;

    // 0x140114b75: mov rcx, r11
    rcx = v3717;

    // 0x140114b7c: mov r15, r11
    r15 = v3717;

    // 0x140114bb7: mov rsi, r12
    rsi = v3115;

    // 0x140114bc1: mov rcx, rsi
    rcx = v3800;

    // 0x140114bc8: mov r11, rsi
    r11 = v3800;

    // 0x140114bf0: mov r11, qword ptr [rbp - 0x18]
    r11 = v2807;

    // 0x140114c01: sub rsi, r13
    rsi = v3871;

    // 0x140114c07: imul rsi, rax
    rsi = v3873;

    // 0x140114c0b: mov r15, rax
    r15 = v3881;

    // 0x140114c31: mov rcx, r12
    rcx = v3927;

    // 0x140114c38: mov r8, r12
    r8 = v3927;

    // 0x140114c5d: sub r8, r13
    r8 = v3967;

    // 0x140114c70: add r13, qword ptr [rbp - 0x20]
    r13 = v2792;

    // 0x140114c88: add rcx, rbx
    rcx = v4039;

    // 0x140114c9f: mov rax, qword ptr [rbp - 0x48]
    rax = v3081;

    // 0x140114ca3: sub rax, r13
    rax = t1;

    // 0x140114cb0: add r14, rax
    r14 = t2;

    // 0x140114ccf: or rdi, r15
    rdi = v3887;

    // 0x140114ce0: mov r8, qword ptr [rbp - 0x40]
    r8 = v3174;

    // 0x140114ce7: imul r10, rdi
    r10 = v4134;

    // 0x140114d05: mov r11, qword ptr [rbp - 0x50]
    r11 = v3218;

    // 0x140114d09: lea rcx, [rbx + r11]
    rcx = t3;

    // 0x140114d0d: imul rcx, rdi
    rcx = v4167;

    // 0x140114d11: or rdi, rdx
    rdi = v4119;

    // 0x140114d14: imul rdi, r14
    rdi = v4099;

    // 0x140114d25: add r14, rdi
    r14 = t4;

    // 0x140114d28: mov r13, qword ptr [rbp - 0x58]
    r13 = v2673;

    // 0x140114d2c: mov rax, qword ptr [rbp - 0x10]
    rax = v4051;

    // 0x140114d42: mov rax, qword ptr [rbp - 0x60]
    rax = v3146;

    // 0x140114d46: imul rdi, rax
    rdi = t5;

    // 0x140114d4e: add rdi, rax
    rdi = v4230;

    // 0x140114d62: add r15, r10
    r15 = v4142;

    // 0x140114d79: mov rax, qword ptr [rbp - 0x68]
    rax = v3192;

    // 0x140114d85: add rdi, rax
    rdi = v4308;

    // 0x140114d8f: mov r15, qword ptr [rbp - 0x18]
    r15 = v2807;

    // 0x140114d9e: mov rax, qword ptr [rbp - 0x70]
    rax = v3205;

    // 0x140114da2: mov r10, rax
    r10 = v4356;

    // 0x140114da5: and r10, 0xffffffffffffff00
    r10 = t6;

    // 0x140114db0: or rdi, r10
    rdi = t7;

    // 0x140114dbd: imul r10, rdi
    r10 = t8;

    // 0x140114dcb: imul r14, rdi
    r14 = t9;

    // 0x140114dcf: add r14, rax
    r14 = t10;

    // 0x140114de3: or rdi, rdx
    rdi = v3911;

    // 0x140114dea: add rdi, r10
    rdi = v4378;

    // 0x140114dfe: imul rdi, r11
    rdi = t11;

    // 0x140114e02: add rdi, rbx
    rdi = t12;

    // 0x140114e05: sub rdi, rcx
    rdi = t13;

    // 0x140114e08: add rcx, r9
    rcx = t14;

    // 0x140114e15: add r9, rcx
    r9 = t15;

    // 0x140114e1c: add r9, rdi
    r9 = v4478;

    // 0x140114e34: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3976;

    // 0x140114e3c: add rax, rcx
    rax = v4511;

    // 0x140114e50: add rax, r12
    rax = v4544;

    // 0x140114e53: imul rax, qword ptr [rbp - 0x28]
    rax = v4546;

    // 0x140114e6c: add rsi, qword ptr [rbp - 0x38]
    rsi = v3125;

    // 0x140114e73: add rsi, rdi
    rsi = v4588;

    // 0x140114e87: mov r12, r13
    r12 = v4202;

    // 0x140114e8e: pop rbp
    rbp = v2057;

    // 0x141a71ad6: mov rbp, rsp
    rbp = v4637;

    // 0x141a71ae0: mov rax, qword ptr [r12]
    rax = v4204;

    // 0x141a71aeb: mov rax, qword ptr [r12 + 8]
    rax = v4194;

    // 0x141a71af4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141a71b06: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141a71b0b: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141a71b13: mov r15, qword ptr [r12 + 0x198]
    r15 = v4525;

    // 0x141a71b1b: lea rdx, [r9 + 8]
    rdx = t16;

    // 0x141a71b1f: mov rcx, r9
    rcx = v4711;

    // 0x141a71b22: shr rcx, 0x27
    rcx = t17;

    // 0x141a71b30: and rdx, rsi
    rdx = t18;

    // 0x141a71b37: adc ecx, 0
    rcx = t19;

    // 0x141a71b3a: shl rcx, 0x27
    rcx = t20;

    // 0x141a71b3e: or rcx, rdx
    rcx = t21;

    // 0x141a71b5c: mov rsi, rdx
    rsi = v4787;

    // 0x141a71b5f: sub rsi, rcx
    rsi = t22;

    // 0x141a71b66: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141a71b6e: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v4240;

    // 0x141a71b7d: mov rax, qword ptr [r12 + 0xf0]
    rax = v4287;

    // 0x141a71b89: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141a71b98: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141a71ba7: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141a71bb6: mov rdi, qword ptr [r12 + 0x150]
    rdi = v4427;

    // 0x141a71bc5: mov rdi, qword ptr [r12 + 0x170]
    rdi = v4490;

    // 0x141a71bec: mov rsi, rdx
    rsi = v4787;

    // 0x141a71bf2: mov rdi, rsi
    rdi = v4920;

    // 0x141a71c0c: add rcx, r11
    rcx = v4952;

    // 0x141a71c19: mov r11, r15
    r11 = v4715;

    // 0x141a71c36: mov r15, rbx
    r15 = v4803;

    // 0x141a71c40: add rax, rdi
    rax = v5001;

    // 0x141a71c54: mov r13, r11
    r13 = v4970;

    // 0x141a71c6a: mov rdx, rsi
    rdx = v5070;

    // 0x141a71c95: sub r11, rdx
    r11 = v5112;

    // 0x141a71cdf: sub rsi, rdx
    rsi = v5070;

    // 0x141a71ce2: add rdi, rdx
    rdi = v5209;

    // 0x141a71ce5: sub rsi, rbx
    rsi = v5217;

    // 0x141a71ce8: add rdi, rbx
    rdi = v5225;

    // 0x141a71cef: add rdi, rsi
    rdi = v5241;

    // 0x141a71cf2: mov r11, qword ptr [rbp - 8]
    r11 = v4818;

    // 0x141a71cf6: mov rcx, r11
    rcx = v5261;

    // 0x141a71d07: mov rax, rcx
    rax = v5265;

    // 0x141a71d0d: mov rsi, rax
    rsi = v5276;

    // 0x141a71d3f: add rax, rsi
    rax = v5281;

    // 0x141a71d58: add rsi, rax
    rsi = v5350;

    // 0x141a71d5b: add r11, r11
    r11 = v5343;

    // 0x141a71d5e: mov rbx, rsi
    rbx = v5352;

    // 0x141a71d61: sub rsi, r11
    rsi = v5352;

    // 0x141a71d67: mov r13, rax
    r13 = v5325;

    // 0x141a71d7b: mov r11, rax
    r11 = v5325;

    // 0x141a71db2: mov rax, r13
    rax = v5487;

    // 0x141a71dd6: add rax, rdx
    rax = v5535;

    // 0x141a71de7: mov rax, qword ptr [rbp - 0x40]
    rax = v5196;

    // 0x141a71deb: mov r11, rax
    r11 = v5568;

    // 0x141a71dee: xor r11, rdx
    r11 = v5566;

    // 0x141a71df5: mov rcx, r11
    rcx = v5579;

    // 0x141a71dfc: mov rsi, r11
    rsi = v5579;

    // 0x141a71e10: mov r15, rax
    r15 = v5568;

    // 0x141a71e13: xor r15, rbx
    r15 = v5608;

    // 0x141a71e1a: mov rcx, r15
    rcx = v5619;

    // 0x141a71e21: mov r13, r15
    r13 = v5619;

    // 0x141a71e43: mov rbx, rax
    rbx = v5568;

    // 0x141a71e46: xor rbx, r11
    rbx = v5670;

    // 0x141a71e4d: mov rcx, rbx
    rcx = v5681;

    // 0x141a71e54: mov rdx, rbx
    rdx = v5681;

    // 0x141a71e72: mov rbx, rax
    rbx = v5568;

    // 0x141a71e75: xor rbx, r11
    rbx = v5728;

    // 0x141a71e7c: mov rcx, rbx
    rcx = v5739;

    // 0x141a71e83: mov r15, rbx
    r15 = v5739;

    // 0x141a71ed7: xor rax, r11
    rax = v5848;

    // 0x141a71ede: mov rcx, rax
    rcx = v5857;

    // 0x141a71eec: mov r12, rax
    r12 = v5857;

    // 0x141a71f1c: mov r10, qword ptr [rbp - 0x10]
    r10 = v4698;

    // 0x141a71f20: mov r15, r10
    r15 = v5936;

    // 0x141a71f2a: mov rcx, r15
    rcx = v5947;

    // 0x141a71f31: mov rsi, r15
    rsi = v5947;

    // 0x141a71f52: mov rbx, r10
    rbx = v5936;

    // 0x141a71f5c: mov rcx, rbx
    rcx = v6016;

    // 0x141a71f63: mov r15, rbx
    r15 = v6016;

    // 0x141a71f8e: mov r12, r10
    r12 = v5936;

    // 0x141a71f98: mov rcx, r12
    rcx = v6083;

    // 0x141a71f9f: mov rbx, r12
    rbx = v6083;

    // 0x141a71fbd: mov r12, r10
    r12 = v5936;

    // 0x141a71fc0: mov r8, r10
    r8 = v5936;

    // 0x141a71fca: mov rcx, r12
    rcx = v6143;

    // 0x141a71fd1: mov r13, r12
    r13 = v6143;

    // 0x141a72006: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5050;

    // 0x141a72024: sub r11, rdx
    r11 = v6241;

    // 0x141a7203d: mov r15, r8
    r15 = v6134;

    // 0x141a72047: mov rcx, r15
    rcx = v6282;

    // 0x141a7204e: mov r12, r15
    r12 = v6282;

    // 0x141a72069: add r11, rdx
    r11 = v6215;

    // 0x141a7206c: sub r12, r11
    r12 = v6340;

    // 0x141a72080: add r13, r11
    r13 = v6347;

    // 0x141a7208d: mov r8, r9
    r8 = v4711;

    // 0x141a72090: xor r8, r11
    r8 = t23;

    // 0x141a72093: imul r8, r11
    r8 = t24;

    // 0x141a72097: mov rcx, r8
    rcx = v6396;

    // 0x141a7209a: shr rcx, 0x3c
    rcx = t25;

    // 0x141a7209e: mov rsi, r8
    rsi = v6396;

    // 0x141a720a1: shr rsi, 0x20
    rsi = t26;

    // 0x141a720a5: shr rsi, cl
    rsi = t27;

    // 0x141a720a8: xor rsi, r8
    rsi = t28;

    // 0x141a720b5: mov r15, r9
    r15 = v4711;

    // 0x141a720b8: xor r15, rbx
    r15 = t29;

    // 0x141a720bb: imul r15, rbx
    r15 = t30;

    // 0x141a720bf: mov rcx, r15
    rcx = v6443;

    // 0x141a720c2: shr rcx, 0x3c
    rcx = t31;

    // 0x141a720c6: mov r8, r15
    r8 = v6443;

    // 0x141a720c9: shr r8, 0x20
    r8 = t32;

    // 0x141a720cd: shr r8, cl
    r8 = t33;

    // 0x141a720d0: imul rsi, r11
    rsi = t34;

    // 0x141a720d4: xor r8, r15
    r8 = t35;

    // 0x141a720d7: imul r8, rbx
    r8 = t36;

    // 0x141a720db: xor rsi, r8
    rsi = t37;

    // 0x141a720e8: mov rbx, r9
    rbx = v4711;

    // 0x141a720eb: xor rbx, r11
    rbx = t38;

    // 0x141a720ee: imul rbx, r11
    rbx = t39;

    // 0x141a720f2: mov rcx, rbx
    rcx = v6505;

    // 0x141a720f5: shr rcx, 0x3c
    rcx = t40;

    // 0x141a720f9: mov r15, rbx
    r15 = v6505;

    // 0x141a720fc: shr r15, 0x20
    r15 = t41;

    // 0x141a72100: shr r15, cl
    r15 = t42;

    // 0x141a7210d: xor rcx, rsi
    rcx = t43;

    // 0x141a72110: xor r15, rbx
    r15 = t44;

    // 0x141a72113: imul r15, r11
    r15 = t45;

    // 0x141a72117: xor r15, r8
    r15 = t46;

    // 0x141a72124: xor r11, r15
    r11 = t47;

    // 0x141a72127: or r11, rcx
    r11 = t48;

    // 0x141a72134: mov rbx, r9
    rbx = v4711;

    // 0x141a72137: xor rbx, rsi
    rbx = t49;

    // 0x141a7213a: imul rbx, rsi
    rbx = t50;

    // 0x141a7213e: mov rcx, rbx
    rcx = v6588;

    // 0x141a72141: shr rcx, 0x3c
    rcx = t51;

    // 0x141a72145: mov r15, rbx
    r15 = v6588;

    // 0x141a72148: shr r15, 0x20
    r15 = t52;

    // 0x141a7214c: shr r15, cl
    r15 = t53;

    // 0x141a7214f: xor r15, rbx
    r15 = t54;

    // 0x141a72152: imul r15, rsi
    r15 = t55;

    // 0x141a72156: xor r15, r8
    r15 = t56;

    // 0x141a72163: xor rcx, r15
    rcx = t57;

    // 0x141a72166: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5101;

    // 0x141a7216f: mov r14, r10
    r14 = v6219;

    // 0x141a7217c: sub r15, r13
    r15 = v6657;

    // 0x141a7218c: or rcx, r11
    rcx = t58;

    // 0x141a72199: mov rax, qword ptr [rbp - 0x30]
    rax = v5022;

    // 0x141a721a8: sete bl
    rbx = t59;

    // 0x141a721b5: xor r9, r11
    r9 = t60;

    // 0x141a721b8: imul r9, r11
    r9 = t61;

    // 0x141a721bc: mov rcx, r9
    rcx = v6726;

    // 0x141a721bf: shr rcx, 0x3c
    rcx = t62;

    // 0x141a721c3: mov rax, r9
    rax = v6726;

    // 0x141a721c6: shr rax, 0x20
    rax = t63;

    // 0x141a721ca: shr rax, cl
    rax = t64;

    // 0x141a721d7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5547;

    // 0x141a721e1: mov r10, rbx
    r10 = v6770;

    // 0x141a721e8: xor rax, r9
    rax = t65;

    // 0x141a721eb: imul rax, r11
    rax = t66;

    // 0x141a721ef: xor rax, r8
    rax = t67;

    // 0x141a721f6: mov r8, rax
    r8 = v6801;

    // 0x141a721f9: sub r8, r13
    r8 = v6819;

    // 0x141a721fc: sub r8, r15
    r8 = v6821;

    // 0x141a72209: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4698;

    // 0x141a7220d: mov r11, rdx
    r11 = v6839;

    // 0x141a72217: mov rcx, r11
    rcx = v6850;

    // 0x141a7221e: mov rdi, r11
    rdi = v6850;

    // 0x141a72232: add rsi, r8
    rsi = t68;

    // 0x141a72246: mov r11, rdx
    r11 = v6839;

    // 0x141a72250: mov rcx, r11
    rcx = v6911;

    // 0x141a72257: mov r8, r11
    r8 = v6911;

    // 0x141a72275: mov r11, rdx
    r11 = v6839;

    // 0x141a7227f: mov rcx, r11
    rcx = v6969;

    // 0x141a72286: mov rbx, r11
    rbx = v6969;

    // 0x141a722c1: mov r11, rdx
    r11 = v6839;

    // 0x141a722cb: mov rcx, r11
    rcx = v7052;

    // 0x141a722d2: mov rbx, r11
    rbx = v7052;

    // 0x141a722f7: mov r11, qword ptr [rbp - 0x20]
    r11 = v5181;

    // 0x141a72305: add r12, r13
    r12 = v6377;

    // 0x141a72312: sub r8, r12
    r8 = v7133;

    // 0x141a72341: mov rax, rdx
    rax = v7187;

    // 0x141a72348: mov r11, rdx
    r11 = v7187;

    // 0x141a7235e: sub r11, r13
    r11 = v7229;

    // 0x141a72361: sub r11, r15
    r11 = v7236;

    // 0x141a72364: sub r11, rsi
    r11 = v7244;

    // 0x141a72367: sub r11, r8
    r11 = v7252;

    // 0x141a72377: add r12, qword ptr [rbp - 0xc8]
    r12 = v4659;

    // 0x141a7237e: add r12, r8
    r12 = v7278;

    // 0x141a72385: mov r8, r10
    r8 = v7171;

    // 0x141a7239c: add r12, rax
    r12 = v7313;

    // 0x141a723ac: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5196;

    // 0x141a723bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4672;

    // 0x141a723c1: imul rbx, rcx
    rbx = t69;

    // 0x141a723c5: sub rcx, rdx
    rcx = v7368;

    // 0x141a723c8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5976;

    // 0x141a723cc: mov rax, rsi
    rax = v7382;

    // 0x141a723d3: add rdx, rax
    rdx = v7386;

    // 0x141a723dd: sub rbx, rdx
    rbx = v7370;

    // 0x141a723e0: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6223;

    // 0x141a723ef: add rax, rbx
    rax = v7419;

    // 0x141a723f2: sub rcx, rax
    rcx = v7374;

    // 0x141a72407: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6311;

    // 0x141a7240b: mov rdi, rdx
    rdi = v7467;

    // 0x141a7240e: or rdi, r9
    rdi = v7417;

    // 0x141a72411: mov r12, rdi
    r12 = v7471;

    // 0x141a72414: mov r11, qword ptr [rbp - 0x38]
    r11 = v6667;

    // 0x141a72418: or r12, r11
    r12 = v7480;

    // 0x141a7241b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7143;

    // 0x141a7241f: or rcx, qword ptr [rbp - 0x48]
    rcx = v6770;

    // 0x141a7242d: add r13, rbx
    r13 = v7498;

    // 0x141a7243b: sub rbx, r13
    rbx = v7463;

    // 0x141a72448: lea r13, [rbx + r10]
    r13 = v7531;

    // 0x141a72457: sub rbx, r13
    rbx = v7523;

    // 0x141a72464: add rdx, rbx
    rdx = v7558;

    // 0x141a72472: sub rbx, rdx
    rbx = v7550;

    // 0x141a72483: add rdx, rbx
    rdx = v7602;

    // 0x141a72491: or rcx, r8
    rcx = v7298;

    // 0x141a72494: or rcx, r12
    rcx = v7482;

    // 0x141a72497: mov rdx, rcx
    rdx = v7634;

    // 0x141a7249a: or r12, rsi
    r12 = v7382;

    // 0x141a724b4: mov rcx, qword ptr [rbp - 8]
    rcx = v4818;

    // 0x141a724d4: or rdx, rsi
    rdx = v7382;

    // 0x141a724de: or rdi, rsi
    rdi = v7382;

    // 0x141a7250b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4685;

    // 0x141a7250f: imul rdx, rbx
    rdx = t70;

    // 0x141a7251d: imul r11, rbx
    r11 = t71;

    // 0x141a72521: mov r10, qword ptr [rbp - 0x90]
    r10 = v4844;

    // 0x141a72528: sub rbx, r10
    rbx = t72;

    // 0x141a7252f: add r10, rsi
    r10 = v7775;

    // 0x141a72532: sub rdx, r10
    rdx = t73;

    // 0x141a72540: mov r14, r9
    r14 = v7417;

    // 0x141a72543: add rsi, rdx
    rsi = v7816;

    // 0x141a72546: sub rbx, rsi
    rbx = v7777;

    // 0x141a72549: mov r9, qword ptr [rbp - 0x40]
    r9 = v5196;

    // 0x141a7254d: mov rsi, r9
    rsi = v7838;

    // 0x141a72564: mov rdi, r9
    rdi = v7838;

    // 0x141a72578: or rdi, rsi
    rdi = v7887;

    // 0x141a7257b: mov r9, rdi
    r9 = v7894;

    // 0x141a7257e: add rax, rcx
    rax = v7652;

    // 0x141a7258b: add rcx, r13
    rcx = v7927;

    // 0x141a7258e: mov rsi, qword ptr [rbp - 8]
    rsi = v7667;

    // 0x141a72592: sub rsi, rcx
    rsi = v7939;

    // 0x141a72599: add r13, rax
    r13 = v7903;

    // 0x141a725a6: mov rax, qword ptr [rbp - 0x70]
    rax = v5804;

    // 0x141a725b1: add rcx, rax
    rcx = v7970;

    // 0x141a725b8: mov rax, qword ptr [rbp - 0x68]
    rax = v6801;

    // 0x141a725bc: sub rax, rcx
    rax = t74;

    // 0x141a725c9: add rcx, rax
    rcx = t75;

    // 0x141a725cc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6311;

    // 0x141a725d0: mov rax, rdi
    rax = v8023;

    // 0x141a725d3: or rax, qword ptr [rbp - 0x38]
    rax = v6667;

    // 0x141a725df: sub r11, r10
    r11 = t76;

    // 0x141a725e2: sub r11, rdx
    r11 = v8049;

    // 0x141a725e5: sub r11, rax
    r11 = v8057;

    // 0x141a725e8: mov r14, qword ptr [rbp - 0x48]
    r14 = v6770;

    // 0x141a72601: mov r8, qword ptr [rbp - 0x88]
    r8 = v4805;

    // 0x141a72608: imul r11, r8
    r11 = t77;

    // 0x141a72610: sub r8, r9
    r8 = v8092;

    // 0x141a7261b: sub r11, r9
    r11 = v8094;

    // 0x141a7261e: sub r11, r12
    r11 = v8132;

    // 0x141a72631: sub r15, rax
    r15 = v7686;

    // 0x141a7263e: mov rax, qword ptr [rbp - 0x78]
    rax = v5487;

    // 0x141a7264d: mov rax, qword ptr [rbp - 0x38]
    rax = v6667;

    // 0x141a7265f: sub rsi, r9
    rsi = v8220;

    // 0x141a72671: or r14, rax
    r14 = v8195;

    // 0x141a72674: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4857;

    // 0x141a7267b: mov rax, qword ptr [rbp - 0x108]
    rax = v7390;

    // 0x141a72682: sub rcx, rax
    rcx = v8262;

    // 0x141a72685: mov r10, qword ptr [rbp - 0x28]
    r10 = v7419;

    // 0x141a72689: sub rcx, r10
    rcx = v8266;

    // 0x141a7268c: add r10, rax
    r10 = v8264;

    // 0x141a7268f: mov r9, qword ptr [rbp - 0x10]
    r9 = v7442;

    // 0x141a72693: mov rax, r9
    rax = v8292;

    // 0x141a7269a: sub rcx, rax
    rcx = v8276;

    // 0x141a7269d: sub r9, rax
    r9 = v8292;

    // 0x141a726a0: add r10, rax
    r10 = v8296;

    // 0x141a726a7: sub r9, rcx
    r9 = v8308;

    // 0x141a726ae: add r10, rcx
    r10 = v8324;

    // 0x141a726b5: mov rax, qword ptr [rbp - 0x98]
    rax = v4883;

    // 0x141a726bc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6702;

    // 0x141a726c3: sub rax, rcx
    rax = v8366;

    // 0x141a726cd: mov r9, qword ptr [rbp - 0x18]
    r9 = v7718;

    // 0x141a726d9: mov rax, qword ptr [rbp - 0xa0]
    rax = v4831;

    // 0x141a726e4: sub rax, rcx
    rax = v8406;

    // 0x141a726e7: sub rax, r9
    rax = v8419;

    // 0x141a726f5: or r14, rdi
    r14 = v8023;

    // 0x141a726f8: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6223;

    // 0x141a726ff: mov r9, qword ptr [rbp - 0x128]
    r9 = v4870;

    // 0x141a7271c: imul rax, r9
    rax = t78;

    // 0x141a7272e: add rax, rcx
    rax = v8480;

    // 0x141a72735: imul rdi, r9
    rdi = t79;

    // 0x141a72739: add rdi, rcx
    rdi = v8502;

    // 0x141a72746: imul rax, r9
    rax = t80;

    // 0x141a7274e: mov rax, qword ptr [rbp - 0xb0]
    rax = v5050;

    // 0x141a72759: and r9, 0xffffffffffffff00
    r9 = t81;

    // 0x141a72763: or rax, r9
    rax = t82;

    // 0x141a72770: imul r10, rax
    r10 = t83;

    // 0x141a72774: add r10, rdi
    r10 = t84;

    // 0x141a72777: add rax, rdi
    rax = t85;

    // 0x141a7277a: mov r12, qword ptr [rbp - 0x20]
    r12 = v7583;

    // 0x141a7277e: sub r12, qword ptr [rbp - 0xa8]
    r12 = v8586;

    // 0x141a7278f: add r12, rdi
    r12 = v8596;

    // 0x141a72792: sub r10, r14
    r10 = v8570;

    // 0x141a72795: mov r9, qword ptr [rbp - 0x30]
    r9 = v7143;

    // 0x141a7279d: sub rax, r14
    rax = v8578;

    // 0x141a727a0: sub rax, r10
    rax = v8620;

    // 0x141a727a3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7171;

    // 0x141a727b6: or rdi, r9
    rdi = v8614;

    // 0x141a727b9: mov r9, qword ptr [rbp - 0x10]
    r9 = v8328;

    // 0x141a727c1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8347;

    // 0x141a727c5: add rcx, r9
    rcx = v8666;

    // 0x141a727c8: mov r9, qword ptr [rbp - 0x110]
    r9 = v4622;

    // 0x141a727cf: mov r12, qword ptr [rbp - 0x50]
    r12 = v7321;

    // 0x141a727da: add rdx, qword ptr [rbp - 0x90]
    rdx = v7789;

    // 0x141a727e1: mov r12, qword ptr [rbp - 0x68]
    r12 = v8034;

    // 0x141a727e5: sub rbx, r12
    rbx = v7830;

    // 0x141a727e8: add rdx, r12
    rdx = v8706;

    // 0x141a727eb: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8075;

    // 0x141a727f2: sub rbx, rcx
    rbx = v8716;

    // 0x141a727f5: add rdx, rcx
    rdx = v8724;

    // 0x141a727fc: add rdx, rbx
    rdx = v8742;

    // 0x141a72803: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8117;

    // 0x141a72807: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7901;

    // 0x141a7280b: add rdx, rbx
    rdx = v8773;

    // 0x141a7280e: sub r8, rbx
    r8 = v8109;

    // 0x141a72811: add rdx, r11
    rdx = v8148;

    // 0x141a72814: sub r8, r11
    r8 = v8785;

    // 0x141a7281b: add r8, rdx
    r8 = v8793;

    // 0x141a72829: add r13, qword ptr [rbp - 0x70]
    r13 = v7960;

    // 0x141a7282d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8197;

    // 0x141a72831: sub r15, rdx
    r15 = v8832;

    // 0x141a72834: add r13, rdx
    r13 = v8840;

    // 0x141a72837: sub r15, rsi
    r15 = v8850;

    // 0x141a7283a: add r13, rsi
    r13 = v8858;

    // 0x141a7284e: add rdx, r15
    rdx = v8884;

    // 0x141a72858: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4896;

    // 0x141a7285f: mov r8, qword ptr [rbp - 0x38]
    r8 = v8406;

    // 0x141a72863: sub r8, rdx
    r8 = v8917;

    // 0x141a72866: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7700;

    // 0x141a72871: add rsi, rdx
    rsi = v8915;

    // 0x141a7288a: add rdx, qword ptr [rbp - 0x48]
    rdx = v8516;

    // 0x141a7288e: add rdx, r14
    rdx = v8958;

    // 0x141a72891: add rdx, r10
    rdx = v8966;

    // 0x141a72894: add rax, rdx
    rax = v8974;

    // 0x141a7289e: mov rax, qword ptr [rbp - 0xc0]
    rax = v6702;

    // 0x141a728a5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8391;

    // 0x141a728a9: add rax, rdx
    rax = v9003;

    // 0x141a728ac: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8370;

    // 0x141a728b3: sub rcx, rdx
    rcx = v9013;

    // 0x141a728b6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8435;

    // 0x141a728bd: add rax, rdx
    rax = v9023;

    // 0x141a728c0: sub rcx, rdx
    rcx = v9015;

    // 0x141a728c7: add rcx, rax
    rcx = v9025;

    // 0x141a728d1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8240;

    // 0x141a728d8: add rcx, qword ptr [rbp - 0x80]
    rcx = v7984;

    // 0x141a728f5: mov rdx, rcx
    rdx = v9088;

    // 0x141a72905: add rcx, rax
    rcx = v9100;

    // 0x141a7290f: mov rax, qword ptr [rbp - 0xe8]
    rax = v7746;

    // 0x141a72916: add rax, qword ptr [rbp - 0x118]
    rax = v4803;

    // 0x141a7291d: add rax, qword ptr [rbp - 0x100]
    rax = v9129;

    // 0x141a72924: add rax, qword ptr [rbp - 0xf8]
    rax = v9137;

    // 0x141a7292b: add rax, qword ptr [rbp - 0xf0]
    rax = v9145;

    // 0x141a72932: add rax, qword ptr [rbp - 0xa8]
    rax = v9153;

    // 0x141a72939: add rax, qword ptr [rbp - 0x20]
    rax = v9161;

    // 0x141a7293d: mov rcx, rax
    rcx = v9169;

    // 0x141a72951: mov r12, r9
    r12 = v8680;

    // 0x141a7295b: pop rbp
    rbp = v4632;

    // 0x14042122b: mov rsp, r12
    rsp = v9197;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8672;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8754;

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
    r9 = v8813;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8896;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8933;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v4318;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8982;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9045;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9231;

    // 0x14014ff7b: mov rax, rcx
    rax = v9225;

    // 0x14014ff88: mov r10, rsi
    r10 = v9359;

    // 0x14014ff8b: imul r10, r8
    r10 = t86;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9367;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t87;

    // 0x14014ff96: mov rcx, r10
    rcx = v9367;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t88;

    // 0x14014ff9d: shr rbx, cl
    rbx = t89;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9281;

    // 0x14014ffa3: xor rbx, r10
    rbx = t90;

    // 0x14014ffa6: imul rbx, r8
    rbx = t91;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t92;

    // 0x14014ffb1: or rax, r9
    rax = v9255;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t93;

    // 0x14014ffc9: neg rcx
    rcx = t94;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t95;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t96;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t97;

    // 0x14014fff8: imul rdx, rbx
    rdx = t98;

    // 0x140150003: sub r9, rdx
    r9 = t99;

    // 0x140150006: mov rdx, rax
    rdx = v9423;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t100;
    *(uint8_t*)0x7fff001fee4e = t101;
    *(uint8_t*)0x7fff001fee4d = t102;
    *(uint8_t*)0x7fff001fee4c = t103;
    *(uint8_t*)0x7fff001fee4b = t104;
    *(uint8_t*)0x7fff001fee4a = t105;
    *(uint8_t*)0x7fff001fee49 = t106;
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
    *(uint8_t*)0x7fff001fee77 = t107;
    *(uint8_t*)0x7fff001fee76 = t108;
    *(uint8_t*)0x7fff001fee75 = t109;
    *(uint8_t*)0x7fff001fee74 = t110;
    *(uint8_t*)0x7fff001fee73 = t111;
    *(uint8_t*)0x7fff001fee72 = t112;
    *(uint8_t*)0x7fff001fee71 = t113;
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
    *(uint8_t*)0x7fff001fee97 = t114;
    *(uint8_t*)0x7fff001fee96 = t115;
    *(uint8_t*)0x7fff001fee95 = t116;
    *(uint8_t*)0x7fff001fee94 = t117;
    *(uint8_t*)0x7fff001fee93 = t118;
    *(uint8_t*)0x7fff001fee92 = t119;
    *(uint8_t*)0x7fff001fee91 = t120;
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
    *(uint8_t*)0x7fff001feecf = t121;
    *(uint8_t*)0x7fff001feece = t122;
    *(uint8_t*)0x7fff001feecd = t123;
    *(uint8_t*)0x7fff001feecc = t124;
    *(uint8_t*)0x7fff001feecb = t125;
    *(uint8_t*)0x7fff001feeca = t126;
    *(uint8_t*)0x7fff001feec9 = t127;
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
    *(uint8_t*)0x7fff001fee27 = t128;
    *(uint8_t*)0x7fff001fee26 = t129;
    *(uint8_t*)0x7fff001fee25 = t130;
    *(uint8_t*)0x7fff001fee24 = t131;
    *(uint8_t*)0x7fff001fee23 = t132;
    *(uint8_t*)0x7fff001fee22 = t133;
    *(uint8_t*)0x7fff001fee21 = t134;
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
    *(uint8_t*)0x7fff001fef2f = t135;
    *(uint8_t*)0x7fff001fef2e = t136;
    *(uint8_t*)0x7fff001fef2d = t137;
    *(uint8_t*)0x7fff001fef2c = t138;
    *(uint8_t*)0x7fff001fef2b = t139;
    *(uint8_t*)0x7fff001fef2a = t140;
    *(uint8_t*)0x7fff001fef29 = t141;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t142;
    *(uint8_t*)0x7fff001fef3e = t143;
    *(uint8_t*)0x7fff001fef3d = t144;
    *(uint8_t*)0x7fff001fef3c = t145;
    *(uint8_t*)0x7fff001fef3b = t146;
    *(uint8_t*)0x7fff001fef3a = t147;
    *(uint8_t*)0x7fff001fef39 = t148;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t149;
    *(uint8_t*)0x7fff001fef46 = t150;
    *(uint8_t*)0x7fff001fef45 = t151;
    *(uint8_t*)0x7fff001fef44 = t152;
    *(uint8_t*)0x7fff001fef43 = t153;
    *(uint8_t*)0x7fff001fef42 = t154;
    *(uint8_t*)0x7fff001fef41 = t155;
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
    *(uint8_t*)0x7fff001fef67 = t156;
    *(uint8_t*)0x7fff001fef66 = t157;
    *(uint8_t*)0x7fff001fef65 = t158;
    *(uint8_t*)0x7fff001fef64 = t159;
    *(uint8_t*)0x7fff001fef63 = t160;
    *(uint8_t*)0x7fff001fef62 = t161;
    *(uint8_t*)0x7fff001fef61 = t162;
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
    *(uint8_t*)0x7fff001fef97 = t163;
    *(uint8_t*)0x7fff001fef96 = t164;
    *(uint8_t*)0x7fff001fef95 = t165;
    *(uint8_t*)0x7fff001fef94 = t166;
    *(uint8_t*)0x7fff001fef93 = t167;
    *(uint8_t*)0x7fff001fef92 = t168;
    *(uint8_t*)0x7fff001fef91 = t169;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t170;
    *(uint8_t*)0x7fff001fef9e = t171;
    *(uint8_t*)0x7fff001fef9d = t172;
    *(uint8_t*)0x7fff001fef9c = t173;
    *(uint8_t*)0x7fff001fef9b = t174;
    *(uint8_t*)0x7fff001fef9a = t175;
    *(uint8_t*)0x7fff001fef99 = t176;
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
    *(uint8_t*)0x7fff001fefb7 = t177;
    *(uint8_t*)0x7fff001fefb6 = t178;
    *(uint8_t*)0x7fff001fefb5 = t179;
    *(uint8_t*)0x7fff001fefb4 = t180;
    *(uint8_t*)0x7fff001fefb3 = t181;
    *(uint8_t*)0x7fff001fefb2 = t182;
    *(uint8_t*)0x7fff001fefb1 = t183;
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

    // 0x140399746: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ac0ccd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ac0cde: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14011485c: push rbp
    *(uint8_t*)0x7fff001fee37 = t156;
    *(uint8_t*)0x7fff001fee36 = t157;
    *(uint8_t*)0x7fff001fee35 = t158;
    *(uint8_t*)0x7fff001fee34 = t159;
    *(uint8_t*)0x7fff001fee33 = t160;
    *(uint8_t*)0x7fff001fee32 = t161;
    *(uint8_t*)0x7fff001fee31 = t162;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140114868: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14011487c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x140114897: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x255985ce577ec089;

    // 0x1401148ab: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x255985ce577ec08a;

    // 0x14011495e: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14011496b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t184;
    *(uint8_t*)0x7fff001fedee = t185;
    *(uint8_t*)0x7fff001feded = t186;
    *(uint8_t*)0x7fff001fedec = t187;
    *(uint8_t*)0x7fff001fedeb = t188;
    *(uint8_t*)0x7fff001fedea = t189;
    *(uint8_t*)0x7fff001fede9 = t190;
    *(uint64_t*)0x7fff001fede8 = v3081;

    // 0x14011496f: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3029;

    // 0x140114975: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140114988: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3125;

    // 0x140114995: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t191;
    *(uint8_t*)0x7fff001fedd6 = t192;
    *(uint8_t*)0x7fff001fedd5 = t193;
    *(uint8_t*)0x7fff001fedd4 = t194;
    *(uint8_t*)0x7fff001fedd3 = t195;
    *(uint8_t*)0x7fff001fedd2 = t196;
    *(uint8_t*)0x7fff001fedd1 = t197;
    *(uint64_t*)0x7fff001fedd0 = v3146;

    // 0x1401149a6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3174;

    // 0x1401149b1: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3192;

    // 0x1401149bc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t198;
    *(uint8_t*)0x7fff001fedc6 = t199;
    *(uint8_t*)0x7fff001fedc5 = t200;
    *(uint8_t*)0x7fff001fedc4 = t201;
    *(uint8_t*)0x7fff001fedc3 = t202;
    *(uint8_t*)0x7fff001fedc2 = t203;
    *(uint8_t*)0x7fff001fedc1 = t204;
    *(uint64_t*)0x7fff001fedc0 = v3205;

    // 0x1401149c7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t205;
    *(uint8_t*)0x7fff001fede6 = t206;
    *(uint8_t*)0x7fff001fede5 = t207;
    *(uint8_t*)0x7fff001fede4 = t208;
    *(uint8_t*)0x7fff001fede3 = t209;
    *(uint8_t*)0x7fff001fede2 = t210;
    *(uint8_t*)0x7fff001fede1 = t211;
    *(uint64_t*)0x7fff001fede0 = v3218;

    // 0x1401149d5: mov qword ptr [rax + r11], rdx
    *(uint64_t*)0x7fff001fedb8 = v3174;

    // 0x140114afd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7d280edadc6f3c6d;

    // 0x140114c0e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3881;

    // 0x140114c59: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3976;

    // 0x140114c8b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4051;

    // 0x140114d30: mov qword ptr [r13], rax
    *(uint64_t*)0x7fff001fee40 = v4204;

    // 0x140114d34: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
    *(uint64_t*)0x7fff001fee48 = v4194;

    // 0x140114d51: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t219;
    *(uint8_t*)0x7fff001fef2e = t220;
    *(uint8_t*)0x7fff001fef2d = t221;
    *(uint8_t*)0x7fff001fef2c = t222;
    *(uint8_t*)0x7fff001fef2b = t223;
    *(uint8_t*)0x7fff001fef2a = t224;
    *(uint8_t*)0x7fff001fef29 = t225;
    *(uint64_t*)0x7fff001fef28 = v4240;

    // 0x140114d68: mov qword ptr [r13 + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v4287;

    // 0x140114d88: mov qword ptr [r13 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v4318;

    // 0x140114ded: mov qword ptr [r13 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v4427;

    // 0x140114e1f: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t233;
    *(uint8_t*)0x7fff001fefb6 = t234;
    *(uint8_t*)0x7fff001fefb5 = t235;
    *(uint8_t*)0x7fff001fefb4 = t236;
    *(uint8_t*)0x7fff001fefb3 = t237;
    *(uint8_t*)0x7fff001fefb2 = t238;
    *(uint8_t*)0x7fff001fefb1 = t239;
    *(uint64_t*)0x7fff001fefb0 = v4490;

    // 0x140114e3f: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4525;

    // 0x141a71ad5: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v4632;

    // 0x141a71ae4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xf1;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x40;
    *(uint8_t*)0x7fff001fed6c = 0xb5;
    *(uint8_t*)0x7fff001fed6b = 0x91;
    *(uint8_t*)0x7fff001fed6a = 0x23;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v4659;

    // 0x141a71af0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t247;
    *(uint8_t*)0x7fff001fee0e = t248;
    *(uint8_t*)0x7fff001fee0d = t249;
    *(uint8_t*)0x7fff001fee0c = t250;
    *(uint8_t*)0x7fff001fee0b = t251;
    *(uint8_t*)0x7fff001fee0a = t252;
    *(uint8_t*)0x7fff001fee09 = t253;
    *(uint64_t*)0x7fff001fee08 = v4672;

    // 0x141a71af9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t254;
    *(uint8_t*)0x7fff001fedb6 = t255;
    *(uint8_t*)0x7fff001fedb5 = t256;
    *(uint8_t*)0x7fff001fedb4 = t257;
    *(uint8_t*)0x7fff001fedb3 = t258;
    *(uint8_t*)0x7fff001fedb2 = t259;
    *(uint8_t*)0x7fff001fedb1 = t260;
    *(uint64_t*)0x7fff001fedb0 = v4685;

    // 0x141a71b02: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4698;

    // 0x141a71b33: cmp rdx, 8
    *(bytes<0>*)<sym> = t261;

    // 0x141a71b37: adc ecx, 0
    *(bytes<0>*)<sym> = t262;

    // 0x141a71b4e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfaadc4dfd250e92a;

    // 0x141a71b76: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t263;
    *(uint8_t*)0x7fff001fedae = t264;
    *(uint8_t*)0x7fff001fedad = t265;
    *(uint8_t*)0x7fff001fedac = t266;
    *(uint8_t*)0x7fff001fedab = t267;
    *(uint8_t*)0x7fff001fedaa = t268;
    *(uint8_t*)0x7fff001feda9 = t269;
    *(uint64_t*)0x7fff001feda8 = v4805;

    // 0x141a71b85: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4818;

    // 0x141a71b91: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t270;
    *(uint8_t*)0x7fff001fed96 = t271;
    *(uint8_t*)0x7fff001fed95 = t272;
    *(uint8_t*)0x7fff001fed94 = t273;
    *(uint8_t*)0x7fff001fed93 = t274;
    *(uint8_t*)0x7fff001fed92 = t275;
    *(uint8_t*)0x7fff001fed91 = t276;
    *(uint64_t*)0x7fff001fed90 = v4831;

    // 0x141a71ba0: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t277;
    *(uint8_t*)0x7fff001feda6 = t278;
    *(uint8_t*)0x7fff001feda5 = t279;
    *(uint8_t*)0x7fff001feda4 = t280;
    *(uint8_t*)0x7fff001feda3 = t281;
    *(uint8_t*)0x7fff001feda2 = t282;
    *(uint8_t*)0x7fff001feda1 = t283;
    *(uint64_t*)0x7fff001feda0 = v4844;

    // 0x141a71baf: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t284;
    *(uint8_t*)0x7fff001fed16 = t285;
    *(uint8_t*)0x7fff001fed15 = t286;
    *(uint8_t*)0x7fff001fed14 = t287;
    *(uint8_t*)0x7fff001fed13 = t288;
    *(uint8_t*)0x7fff001fed12 = t289;
    *(uint8_t*)0x7fff001fed11 = t290;
    *(uint64_t*)0x7fff001fed10 = v4857;

    // 0x141a71bbe: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t291;
    *(uint8_t*)0x7fff001fed0e = t292;
    *(uint8_t*)0x7fff001fed0d = t293;
    *(uint8_t*)0x7fff001fed0c = t294;
    *(uint8_t*)0x7fff001fed0b = t295;
    *(uint8_t*)0x7fff001fed0a = t296;
    *(uint8_t*)0x7fff001fed09 = t297;
    *(uint64_t*)0x7fff001fed08 = v4870;

    // 0x141a71bcd: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t298;
    *(uint8_t*)0x7fff001fed9e = t299;
    *(uint8_t*)0x7fff001fed9d = t300;
    *(uint8_t*)0x7fff001fed9c = t301;
    *(uint8_t*)0x7fff001fed9b = t302;
    *(uint8_t*)0x7fff001fed9a = t303;
    *(uint8_t*)0x7fff001fed99 = t304;
    *(uint64_t*)0x7fff001fed98 = v4883;

    // 0x141a71bd8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4896;

    // 0x141a71c39: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v4803;

    // 0x141a71c43: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5022;

    // 0x141a71c7e: cmp r13, r11
    *(bytes<0>*)<sym> = 0xe25ebed53577bca0;

    // 0x141a71ca9: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v5101;

    // 0x141a71cb9: cmp r13, r11
    *(bytes<0>*)<sym> = 0xc5753152ac54842a;

    // 0x141a71cbc: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xaa;
    *(uint8_t*)0x7fff001fed86 = 0x89;
    *(uint8_t*)0x7fff001fed85 = 0x8b;
    *(uint8_t*)0x7fff001fed84 = 0x2;
    *(uint8_t*)0x7fff001fed83 = 0x67;
    *(uint8_t*)0x7fff001fed82 = 0x3e;
    *(uint8_t*)0x7fff001fed81 = 0xa7;
    *(uint64_t*)0x7fff001fed80 = v5050;

    // 0x141a71cc6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5181;

    // 0x141a71cd8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5196;

    // 0x141a71d8d: cmp rbx, r11
    *(bytes<0>*)<sym> = v5412;

    // 0x141a71d97: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a71dab: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v5487;

    // 0x141a71dd9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5547;

    // 0x141a71eb4: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v5804;

    // 0x141a71ee5: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v4622;

    // 0x141a71f0c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x92bdbe4f487723f1;

    // 0x141a71f3d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5976;

    // 0x141a72013: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6223;

    // 0x141a7205b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6311;

    // 0x141a72182: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6667;

    // 0x141a721a1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6702;

    // 0x141a721db: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6757;

    // 0x141a721e4: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6770;

    // 0x141a721f2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t305;
    *(uint8_t*)0x7fff001fedce = t306;
    *(uint8_t*)0x7fff001fedcd = t307;
    *(uint8_t*)0x7fff001fedcc = t308;
    *(uint8_t*)0x7fff001fedcb = t309;
    *(uint8_t*)0x7fff001fedca = t310;
    *(uint8_t*)0x7fff001fedc9 = t311;
    *(uint64_t*)0x7fff001fedc8 = v6801;

    // 0x141a72318: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7143;

    // 0x141a72388: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7171;

    // 0x141a7239f: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x68;
    *(uint8_t*)0x7fff001fede6 = 0x53;
    *(uint8_t*)0x7fff001fede5 = 0xe7;
    *(uint8_t*)0x7fff001fede4 = 0x9;
    *(uint8_t*)0x7fff001fede3 = 0x57;
    *(uint8_t*)0x7fff001fede2 = 0x4a;
    *(uint8_t*)0x7fff001fede1 = 0x13;
    *(uint64_t*)0x7fff001fede0 = v7321;

    // 0x141a723d6: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7390;

    // 0x141a723eb: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7419;

    // 0x141a723f5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
    *(uint64_t*)0x7fff001fee20 = v7442;

    // 0x141a72434: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7508;

    // 0x141a72450: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7535;

    // 0x141a7246b: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7568;

    // 0x141a72475: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7583;

    // 0x141a7248a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7612;

    // 0x141a724bf: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7667;

    // 0x141a724d7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7700;

    // 0x141a724e1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7718;

    // 0x141a724fa: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7746;

    // 0x141a72535: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t319;
    *(uint8_t*)0x7fff001feda6 = t320;
    *(uint8_t*)0x7fff001feda5 = t321;
    *(uint8_t*)0x7fff001feda4 = t322;
    *(uint8_t*)0x7fff001feda3 = t323;
    *(uint8_t*)0x7fff001feda2 = t324;
    *(uint8_t*)0x7fff001feda1 = t325;
    *(uint64_t*)0x7fff001feda0 = v7789;

    // 0x141a72595: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x3d;
    *(uint8_t*)0x7fff001fee2e = 0x3e;
    *(uint8_t*)0x7fff001fee2d = 0x93;
    *(uint8_t*)0x7fff001fee2c = 0xd5;
    *(uint8_t*)0x7fff001fee2b = 0xc4;
    *(uint8_t*)0x7fff001fee2a = 0x90;
    *(uint8_t*)0x7fff001fee29 = 0x3c;
    *(uint64_t*)0x7fff001fee28 = v7941;

    // 0x141a725b4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb9;
    *(uint8_t*)0x7fff001fedb6 = 0xe5;
    *(uint8_t*)0x7fff001fedb5 = 0xe9;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint8_t*)0x7fff001fedb3 = 0xc7;
    *(uint8_t*)0x7fff001fedb2 = 0xe8;
    *(uint8_t*)0x7fff001fedb1 = 0xe2;
    *(uint64_t*)0x7fff001fedb0 = v7984;

    // 0x141a725db: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8034;

    // 0x141a725f0: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8075;

    // 0x141a7260c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7901;

    // 0x141a72617: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8117;

    // 0x141a7262d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8154;

    // 0x141a72655: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8197;

    // 0x141a7266a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8240;

    // 0x141a726aa: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
    *(uint64_t*)0x7fff001fee20 = v8328;

    // 0x141a726b1: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8347;

    // 0x141a726c6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t333;
    *(uint8_t*)0x7fff001fed9e = t334;
    *(uint8_t*)0x7fff001fed9d = t335;
    *(uint8_t*)0x7fff001fed9c = t336;
    *(uint8_t*)0x7fff001fed9b = t337;
    *(uint8_t*)0x7fff001fed9a = t338;
    *(uint8_t*)0x7fff001fed99 = t339;
    *(uint64_t*)0x7fff001fed98 = v8370;

    // 0x141a726d5: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8391;

    // 0x141a726e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t340;
    *(uint8_t*)0x7fff001fedfe = t341;
    *(uint8_t*)0x7fff001fedfd = t342;
    *(uint8_t*)0x7fff001fedfc = t343;
    *(uint8_t*)0x7fff001fedfb = t344;
    *(uint8_t*)0x7fff001fedfa = t345;
    *(uint8_t*)0x7fff001fedf9 = t346;
    *(uint64_t*)0x7fff001fedf8 = v8406;

    // 0x141a726ee: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8435;

    // 0x141a7270a: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8461;

    // 0x141a7274a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t347;
    *(uint8_t*)0x7fff001fedee = t348;
    *(uint8_t*)0x7fff001feded = t349;
    *(uint8_t*)0x7fff001fedec = t350;
    *(uint8_t*)0x7fff001fedeb = t351;
    *(uint8_t*)0x7fff001fedea = t352;
    *(uint8_t*)0x7fff001fede9 = t353;
    *(uint64_t*)0x7fff001fede8 = v8516;

    // 0x141a727b2: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8642;

    // 0x141a727d3: mov qword ptr [r9], r12
    *(uint8_t*)0x7fff001fee47 = 0x68;
    *(uint8_t*)0x7fff001fee46 = 0x53;
    *(uint8_t*)0x7fff001fee45 = 0xe7;
    *(uint8_t*)0x7fff001fee44 = 0x9;
    *(uint8_t*)0x7fff001fee43 = 0x57;
    *(uint8_t*)0x7fff001fee42 = 0x4a;
    *(uint8_t*)0x7fff001fee41 = 0x13;
    *(uint64_t*)0x7fff001fee40 = v8682;

    // 0x141a727d6: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8672;

    // 0x141a727ff: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t354;
    *(uint8_t*)0x7fff001fee76 = t355;
    *(uint8_t*)0x7fff001fee75 = t356;
    *(uint8_t*)0x7fff001fee74 = t357;
    *(uint8_t*)0x7fff001fee73 = t358;
    *(uint8_t*)0x7fff001fee72 = t359;
    *(uint8_t*)0x7fff001fee71 = t360;
    *(uint64_t*)0x7fff001fee70 = v8754;

    // 0x141a7281e: mov qword ptr [r9 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8813;

    // 0x141a72851: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v8896;

    // 0x141a72874: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8933;

    // 0x141a72897: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v8982;

    // 0x141a728ca: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9045;

    // 0x141a72908: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9108;

    // 0x14042122e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x140421233;

    // 0x14042123b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x14042123f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t368;
    *(uint8_t*)0x7fff001feff6 = t369;
    *(uint8_t*)0x7fff001feff5 = t370;
    *(uint8_t*)0x7fff001feff4 = t371;
    *(uint8_t*)0x7fff001feff3 = t372;
    *(uint8_t*)0x7fff001feff2 = t373;
    *(uint8_t*)0x7fff001feff1 = t374;
    *(uint64_t*)0x7fff001feff0 = v9237;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t375;
    *(uint8_t*)0x7fff001fefee = t376;
    *(uint8_t*)0x7fff001fefed = t377;
    *(uint8_t*)0x7fff001fefec = t378;
    *(uint8_t*)0x7fff001fefeb = t379;
    *(uint8_t*)0x7fff001fefea = t380;
    *(uint8_t*)0x7fff001fefe9 = t381;
    *(uint64_t*)0x7fff001fefe8 = v9245;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t382;
    *(uint8_t*)0x7fff001fefe6 = t383;
    *(uint8_t*)0x7fff001fefe5 = t384;
    *(uint8_t*)0x7fff001fefe4 = t385;
    *(uint8_t*)0x7fff001fefe3 = t386;
    *(uint8_t*)0x7fff001fefe2 = t387;
    *(uint8_t*)0x7fff001fefe1 = t388;
    *(uint64_t*)0x7fff001fefe0 = v9277;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t389;
    *(uint8_t*)0x7fff001fefde = t390;
    *(uint8_t*)0x7fff001fefdd = t391;
    *(uint8_t*)0x7fff001fefdc = t392;
    *(uint8_t*)0x7fff001fefdb = t393;
    *(uint8_t*)0x7fff001fefda = t394;
    *(uint8_t*)0x7fff001fefd9 = t395;
    *(uint64_t*)0x7fff001fefd8 = v9275;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd289ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
