# Devirtualized pseudocode — chain driver_1404535d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404535d7` |
| seed | `0x2eb563fbd19c0caf` |
| insns_emulated | `4000` |
| expected_insns | `1042` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8e357810524aea03` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 971 |
| raw mem_writes | 7036 |
| stmts after lifting | 8007 |
| constant-only writes before fold | 7128 |
| constant-only writes after fold  | 7128 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 6534 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x8e357810524ad363
   rcx = 0x1402fd148
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8e357810524aea05
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2818)
    t2 = (v2925 - v2818)
    t3 = (v2938 + v2918)
    t4 = (v2946 - v2878)
    t5 = (v2962 + v2954)
    t6 = (v2878 + v2818)
    t7 = (v4501 ^ v4497)
    t8 = (v4503 * v4497)
    t9 = (v4514 >> 0x3c)
   t10 = (v4523 >> 0x20)
   t11 = (v4525 >> (zext<64>(extract<7:0>(v4516)) & 0x3f))
   t12 = (v4532 ^ v4510)
   t13 = (v4548 ^ v4546)
   t14 = (v4550 * v4546)
   t15 = (v4561 >> 0x3c)
   t16 = (v4570 >> 0x20)
   t17 = (v4572 >> (zext<64>(extract<7:0>(v4563)) & 0x3f))
   t18 = (v4539 * v4497)
   t19 = (v4579 ^ v4557)
   t20 = (v4590 * v4546)
   t21 = (v4605 ^ v4603)
   t22 = (v4607 * v4603)
   t23 = (v4618 >> 0x3c)
   t24 = (v4627 >> 0x20)
   t25 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
   t26 = (v4636 ^ v4614)
   t27 = (v4643 * v4603)
   t28 = (v4650 ^ v4586)
   t29 = (v4661 ^ v4654)
   t30 = (v4672 ^ v4670)
   t31 = (v4674 * v4670)
   t32 = (v4685 >> 0x3c)
   t33 = (v4694 >> 0x20)
   t34 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t35 = (v4703 ^ v4681)
   t36 = (v4710 * v4670)
   t37 = (v4717 ^ v4586)
   t38 = (v4728 ^ v4721)
   t39 = (v4601 ^ v4586)
   t40 = (v4778 + v4760)
   t41 = (v4730 | v4663)
   t42 = concat(0x0, ((v4800 == 1) ? 0x1 : 0x0))
   t43 = (v4806 ^ v4804)
   t44 = (v4808 * v4804)
   t45 = (v4819 >> 0x3c)
   t46 = (v4828 >> 0x20)
   t47 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
   t48 = (v4837 ^ v4815)
   t49 = (v4844 * v4804)
   t50 = (v4851 ^ v4586)
   t51 = concat(0x0, ((v4870 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4876)
   t53 = (v4780 * v4877)
   t54 = (v5110 - v5084)
   t55 = (v5120 + v5084)
   t56 = (v5287 - v5294)
   t57 = (v5310 + v5302)
   t58 = (v5447 - v5324)
   t59 = (v5799 - v5324)
   t60 = (v5801 - v5470)
   t61 = (v5857 + v5809)
   t62 = (v6110 + v5324)
   t63 = (v6120 - v6112)
   t64 = (v6264 - v5324)
   t65 = (v6266 - v5470)
   t66 = (v6298 + v6290)
   t67 = (v6112 + v2792)
   t68 = (v6324 + v6316)
   t69 = (v6374 * v6370)
   t70 = (v6380 * v6370)
   t71 = (v6417 & v6413)
   t72 = (v6419 + v6419)
   t73 = (v6415 + v6413)
   t74 = (v6434 - v6426)
   t75 = (v6436 & v6446)
   t76 = (v6438 & v6446)
   t77 = (v6462 - v6368)
   t78 = (v6405 + v6464)
   t79 = (v6382 - v6482)
   t80 = (v6500 >> 0x29)
   t81 = (v6415 >> 0x28)
   t82 = zext<?>(v6516)
   t83 = concat(0x0, (((~(v6533) & ~(v6537)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v6541)
   t85 = zext<?>(v6557)
   t86 = zext<?>(v6583)
   t87 = zext<?>(v6592)
   t88 = (v6593 << 0x29)
   t89 = (v6601 + v6455)
   t90 = (v6608 + v6464)
   t91 = (v6376 + v6472)
   t92 = (v6616 - v6482)
   t93 = (v6624 + v6482)
   t94 = (v6736 * v6732)
   t95 = (v6744 * v6732)
   t96 = (v6742 + v6730)
   t97 = -(v6730)
   t98 = (v6789 * v6730)
   t99 = (v6781 + v6746)
  t100 = (v6771 + v6816)
  t101 = (v6746 - v6816)
  t102 = (v6978 * v6980)
  t103 = (v6998 * v6988)
  t104 = (v6982 - v7004)
  t105 = (v7000 + v7027)
  t106 = (v6988 - v7031)
  t107 = -(v7031)
  t108 = (v7121 + v4760)
  t109 = (v7129 * v6996)
  t110 = (v7141 - v7137)
  t111 = (v7153 + v7137)
  t112 = (v7165 - v7157)
  t113 = (v7175 + v7167)
  t114 = (v7200 - v7157)
  t115 = (v7220 + v7218)
  t116 = (v7241 * v6996)
  t117 = (v7247 + v7243)
  t118 = (v7243 - v7257)
  t119 = (v7280 + v7272)
  t120 = (v7313 + v7305)
  t121 = (v7305 - v7325)
  t122 = (v7348 + v7340)
  t123 = (v7372 + v7364)
  t124 = (v7396 + v7388)
  t125 = (v7039 - v7447)
  t126 = (v7031 + v7447)
  t127 = -(v7469)
  t128 = -(v7487)
  t129 = (v7565 + v7563)
  t130 = (v7624 - v7622)
  t131 = (v7638 * v7622)
  t132 = (v7640 - v7634)
  t133 = (v7622 + v7656)
  t134 = -(v7656)
  t135 = (v7874 | v7881)
  t136 = (v7897 * v7890)
  t137 = (v7903 + v7899)
  t138 = (v7905 * v2818)
  t139 = (v7027 + v7004)
  t140 = (v7928 + v7083)
  t141 = (v7157 + v2792)
  t142 = (v7995 + v7987)
  t143 = (v8024 * v7881)
  t144 = (v8026 + v3023)
  t145 = (v8030 + v7257)
  t146 = (v8046 + v7325)
  t147 = (v8086 + v8078)
  t148 = (v8088 + v6338)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v2805)
  t234 = extract<55:48>(v2805)
  t235 = extract<47:40>(v2805)
  t236 = extract<39:32>(v2805)
  t237 = extract<31:24>(v2805)
  t238 = extract<23:16>(v2805)
  t239 = extract<15:8>(v2805)
  t240 = extract<63:56>(v2818)
  t241 = extract<55:48>(v2818)
  t242 = extract<47:40>(v2818)
  t243 = extract<39:32>(v2818)
  t244 = extract<31:24>(v2818)
  t245 = extract<23:16>(v2818)
  t246 = extract<15:8>(v2818)
  t247 = extract<63:56>(v2972)
  t248 = extract<55:48>(v2972)
  t249 = extract<47:40>(v2972)
  t250 = extract<39:32>(v2972)
  t251 = extract<31:24>(v2972)
  t252 = extract<23:16>(v2972)
  t253 = extract<15:8>(v2972)
  t254 = extract<63:56>(v2997)
  t255 = extract<55:48>(v2997)
  t256 = extract<47:40>(v2997)
  t257 = extract<39:32>(v2997)
  t258 = extract<31:24>(v2997)
  t259 = extract<23:16>(v2997)
  t260 = extract<15:8>(v2997)
  t261 = extract<63:56>(v3010)
  t262 = extract<55:48>(v3010)
  t263 = extract<47:40>(v3010)
  t264 = extract<39:32>(v3010)
  t265 = extract<31:24>(v3010)
  t266 = extract<23:16>(v3010)
  t267 = extract<15:8>(v3010)
  t268 = extract<63:56>(v3036)
  t269 = extract<55:48>(v3036)
  t270 = extract<47:40>(v3036)
  t271 = extract<39:32>(v3036)
  t272 = extract<31:24>(v3036)
  t273 = extract<23:16>(v3036)
  t274 = extract<15:8>(v3036)
  t275 = extract<63:56>(v3064)
  t276 = extract<55:48>(v3064)
  t277 = extract<47:40>(v3064)
  t278 = extract<39:32>(v3064)
  t279 = extract<31:24>(v3064)
  t280 = extract<23:16>(v3064)
  t281 = extract<15:8>(v3064)
  t282 = extract<63:56>(v3090)
  t283 = extract<55:48>(v3090)
  t284 = extract<47:40>(v3090)
  t285 = extract<39:32>(v3090)
  t286 = extract<31:24>(v3090)
  t287 = extract<23:16>(v3090)
  t288 = extract<15:8>(v3090)
  t289 = extract<63:56>(v3103)
  t290 = extract<55:48>(v3103)
  t291 = extract<47:40>(v3103)
  t292 = extract<39:32>(v3103)
  t293 = extract<31:24>(v3103)
  t294 = extract<23:16>(v3103)
  t295 = extract<15:8>(v3103)
  t296 = extract<63:56>(v4760)
  t297 = extract<55:48>(v4760)
  t298 = extract<47:40>(v4760)
  t299 = extract<39:32>(v4760)
  t300 = extract<31:24>(v4760)
  t301 = extract<23:16>(v4760)
  t302 = extract<15:8>(v4760)
  t303 = (v4855 - v4862)
  t304 = (extract<31:0>(v4874) & extract<31:0>(v4802))
  t305 = extract<63:56>(v4877)
  t306 = extract<55:48>(v4877)
  t307 = extract<47:40>(v4877)
  t308 = extract<39:32>(v4877)
  t309 = extract<31:24>(v4876)
  t310 = extract<23:16>(v4876)
  t311 = extract<15:8>(v4876)
  t312 = extract<63:56>(v6338)
  t313 = extract<55:48>(v6338)
  t314 = extract<47:40>(v6338)
  t315 = extract<39:32>(v6338)
  t316 = extract<31:24>(v6338)
  t317 = extract<23:16>(v6338)
  t318 = extract<15:8>(v6338)
  t319 = (extract<31:0>(v6509) & 0x2b4750)
  t320 = (v6455 - v6448)
  t321 = (extract<31:0>(v6539) | v6516)
  t322 = (v6448 - v6413)
  t323 = (extract<31:0>(v6502) + zext<?>(v6551))
  t324 = (v6557 - v6541)
  t325 = (v6583 + 0x55a3a8)
  t326 = extract<63:56>(v6706)
  t327 = extract<55:48>(v6706)
  t328 = extract<47:40>(v6706)
  t329 = extract<39:32>(v6706)
  t330 = extract<31:24>(v6706)
  t331 = extract<23:16>(v6706)
  t332 = extract<15:8>(v6706)
  t333 = extract<63:56>(v6696)
  t334 = extract<55:48>(v6696)
  t335 = extract<47:40>(v6696)
  t336 = extract<39:32>(v6696)
  t337 = extract<31:24>(v6696)
  t338 = extract<23:16>(v6696)
  t339 = extract<15:8>(v6696)
  t340 = extract<63:56>(v6791)
  t341 = extract<55:48>(v6791)
  t342 = extract<47:40>(v6791)
  t343 = extract<39:32>(v6791)
  t344 = extract<31:24>(v6791)
  t345 = extract<23:16>(v6791)
  t346 = extract<15:8>(v6791)
  t347 = extract<63:56>(v6820)
  t348 = extract<55:48>(v6820)
  t349 = extract<47:40>(v6820)
  t350 = extract<39:32>(v6820)
  t351 = extract<31:24>(v6820)
  t352 = extract<23:16>(v6820)
  t353 = extract<15:8>(v6820)
  t354 = extract<63:56>(v6839)
  t355 = extract<55:48>(v6839)
  t356 = extract<47:40>(v6839)
  t357 = extract<39:32>(v6839)
  t358 = extract<31:24>(v6839)
  t359 = extract<23:16>(v6839)
  t360 = extract<15:8>(v6839)
  t361 = extract<63:56>(v7004)
  t362 = extract<55:48>(v7004)
  t363 = extract<47:40>(v7004)
  t364 = extract<39:32>(v7004)
  t365 = extract<31:24>(v7004)
  t366 = extract<23:16>(v7004)
  t367 = extract<15:8>(v7004)
  t368 = extract<63:56>(v7083)
  t369 = extract<55:48>(v7083)
  t370 = extract<47:40>(v7083)
  t371 = extract<39:32>(v7083)
  t372 = extract<31:24>(v7083)
  t373 = extract<23:16>(v7083)
  t374 = extract<15:8>(v7083)
  t375 = extract<63:56>(v7222)
  t376 = extract<55:48>(v7222)
  t377 = extract<47:40>(v7222)
  t378 = extract<39:32>(v7222)
  t379 = extract<31:24>(v7222)
  t380 = extract<23:16>(v7222)
  t381 = extract<15:8>(v7222)
  t382 = extract<63:56>(v7257)
  t383 = extract<55:48>(v7257)
  t384 = extract<47:40>(v7257)
  t385 = extract<39:32>(v7257)
  t386 = extract<31:24>(v7257)
  t387 = extract<23:16>(v7257)
  t388 = extract<15:8>(v7257)
  t389 = extract<63:56>(v7325)
  t390 = extract<55:48>(v7325)
  t391 = extract<47:40>(v7325)
  t392 = extract<39:32>(v7325)
  t393 = extract<31:24>(v7325)
  t394 = extract<23:16>(v7325)
  t395 = extract<15:8>(v7325)
  t396 = extract<63:56>(v7601)
  t397 = extract<55:48>(v7601)
  t398 = extract<47:40>(v7601)
  t399 = extract<39:32>(v7601)
  t400 = extract<31:24>(v7601)
  t401 = extract<23:16>(v7601)
  t402 = extract<15:8>(v7601)
  t403 = extract<63:56>(v7684)
  t404 = extract<55:48>(v7684)
  t405 = extract<47:40>(v7684)
  t406 = extract<39:32>(v7684)
  t407 = extract<31:24>(v7684)
  t408 = extract<23:16>(v7684)
  t409 = extract<15:8>(v7684)
  t410 = extract<63:56>(v7814)
  t411 = extract<55:48>(v7814)
  t412 = extract<47:40>(v7814)
  t413 = extract<39:32>(v7814)
  t414 = extract<31:24>(v7814)
  t415 = extract<23:16>(v7814)
  t416 = extract<15:8>(v7814)
  t417 = extract<63:56>(v7913)
  t418 = extract<55:48>(v7913)
  t419 = extract<47:40>(v7913)
  t420 = extract<39:32>(v7913)
  t421 = extract<31:24>(v7913)
  t422 = extract<23:16>(v7913)
  t423 = extract<15:8>(v7913)
  t424 = extract<63:56>(v7960)
  t425 = extract<55:48>(v7960)
  t426 = extract<47:40>(v7960)
  t427 = extract<39:32>(v7960)
  t428 = extract<31:24>(v7960)
  t429 = extract<23:16>(v7960)
  t430 = extract<15:8>(v7960)
  t431 = extract<63:56>(v8005)
  t432 = extract<55:48>(v8005)
  t433 = extract<47:40>(v8005)
  t434 = extract<39:32>(v8005)
  t435 = extract<31:24>(v8005)
  t436 = extract<23:16>(v8005)
  t437 = extract<15:8>(v8005)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f06d4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418abdf9: mov rbp, rsp
    rbp = v2770;

    // 0x1418abe03: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1418abe0e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1418abe1a: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1418abe22: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1418abe31: mov rcx, rdx
    rcx = v2822;

    // 0x1418abe34: mov r11, rdx
    r11 = v2822;

    // 0x1418abe37: sub rcx, r8
    rcx = t1;

    // 0x1418abe61: imul rcx, rsi
    rcx = v2828;

    // 0x1418abe78: mov r9, rsi
    r9 = v2899;

    // 0x1418abe7f: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1418abe94: mov rdi, rsi
    rdi = v2914;

    // 0x1418abe9e: sub rdi, r8
    rdi = t2;

    // 0x1418abea1: add rdi, rdx
    rdi = t3;

    // 0x1418abea4: sub rdi, rcx
    rdi = t4;

    // 0x1418abeb1: add rdx, rdi
    rdx = t5;

    // 0x1418abeb4: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1418abec0: add rcx, r8
    rcx = t6;

    // 0x1418abec7: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1418abed3: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1418abee2: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418abeee: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1418abefd: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1418abf14: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1418abf32: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1418abf3e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1418abf63: mov rdx, r11
    rdx = v2826;

    // 0x1418abf66: mov rbx, r11
    rbx = v2826;

    // 0x1418abfb5: imul rdi, rax
    rdi = v3171;

    // 0x1418abfda: mov rdx, r9
    rdx = v3049;

    // 0x1418abfe7: mov rcx, r9
    rcx = v3049;

    // 0x1418abff8: or rcx, r8
    rcx = v3291;

    // 0x1418abfff: mov rdx, rbx
    rdx = v3151;

    // 0x1418ac005: imul rdx, rax
    rdx = v3350;

    // 0x1418ac0eb: mov r13, qword ptr [rbp - 0x28]
    r13 = v2820;

    // 0x1418ac0fc: mov r9, rsi
    r9 = v2914;

    // 0x1418ac133: mov r11, qword ptr [rbp - 8]
    r11 = v3116;

    // 0x1418ac137: mov r10, r11
    r10 = v3808;

    // 0x1418ac13a: xor r10, rsi
    r10 = v3806;

    // 0x1418ac141: mov rcx, r10
    rcx = v3819;

    // 0x1418ac148: mov rdx, r10
    rdx = v3819;

    // 0x1418ac170: mov rsi, r11
    rsi = v3808;

    // 0x1418ac173: mov r10, r11
    r10 = v3808;

    // 0x1418ac176: xor rsi, rax
    rsi = v3869;

    // 0x1418ac17d: mov rcx, rsi
    rcx = v3882;

    // 0x1418ac184: mov r11, rsi
    r11 = v3882;

    // 0x1418ac195: imul r8, qword ptr [rbp - 0x10]
    r8 = v3781;

    // 0x1418ac1c0: mov r12, r10
    r12 = v3873;

    // 0x1418ac1c3: mov rsi, r10
    rsi = v3873;

    // 0x1418ac1c6: xor rsi, rdx
    rsi = v3971;

    // 0x1418ac1cd: mov rcx, rsi
    rcx = v3984;

    // 0x1418ac1d4: mov r10, rsi
    r10 = v3984;

    // 0x1418ac208: mov rsi, r12
    rsi = v3973;

    // 0x1418ac20b: xor rsi, rdx
    rsi = v4061;

    // 0x1418ac212: mov rcx, rsi
    rcx = v4072;

    // 0x1418ac219: mov r10, rsi
    r10 = v4072;

    // 0x1418ac251: imul rax, r15
    rax = v3850;

    // 0x1418ac25e: mov r15, qword ptr [rbp - 0x18]
    r15 = v3049;

    // 0x1418ac275: mov r8, r15
    r8 = v4184;

    // 0x1418ac278: mov r12, r15
    r12 = v4184;

    // 0x1418ac29e: add rsi, rdx
    rsi = v4257;

    // 0x1418ac2a1: add r8, rsi
    r8 = v4261;

    // 0x1418ac2ae: mov rdx, r8
    rdx = v4269;

    // 0x1418ac2b4: add rdx, rdx
    rdx = v4281;

    // 0x1418ac2b7: add rax, r8
    rax = v4277;

    // 0x1418ac2ba: mov rcx, rax
    rcx = v4296;

    // 0x1418ac2bd: sub rax, rdx
    rax = v4296;

    // 0x1418ac2ca: mov rsi, r8
    rsi = v4269;

    // 0x1418ac2d6: mov r15, qword ptr [rbp - 0x30]
    r15 = v2899;

    // 0x1418ac2e2: mov rdi, r8
    rdi = v4269;

    // 0x1418ac328: mov r11, rdi
    r11 = v4442;

    // 0x1418ac349: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3090;

    // 0x1418ac34d: mov rdx, rbx
    rdx = v4499;

    // 0x1418ac350: xor rdx, rax
    rdx = t7;

    // 0x1418ac353: imul rdx, rax
    rdx = t8;

    // 0x1418ac357: mov rcx, rdx
    rcx = v4510;

    // 0x1418ac35a: shr rcx, 0x3c
    rcx = t9;

    // 0x1418ac35e: mov r8, rdx
    r8 = v4510;

    // 0x1418ac361: shr r8, 0x20
    r8 = t10;

    // 0x1418ac365: shr r8, cl
    r8 = t11;

    // 0x1418ac368: xor r8, rdx
    r8 = t12;

    // 0x1418ac375: mov rsi, rbx
    rsi = v4499;

    // 0x1418ac378: xor rsi, rdx
    rsi = t13;

    // 0x1418ac37b: imul rsi, rdx
    rsi = t14;

    // 0x1418ac37f: mov rcx, rsi
    rcx = v4557;

    // 0x1418ac382: shr rcx, 0x3c
    rcx = t15;

    // 0x1418ac386: mov rdi, rsi
    rdi = v4557;

    // 0x1418ac389: shr rdi, 0x20
    rdi = t16;

    // 0x1418ac38d: shr rdi, cl
    rdi = t17;

    // 0x1418ac390: imul r8, rax
    r8 = t18;

    // 0x1418ac394: xor rdi, rsi
    rdi = t19;

    // 0x1418ac397: imul rdi, rdx
    rdi = t20;

    // 0x1418ac39b: mov r10, rdi
    r10 = v4597;

    // 0x1418ac3a8: mov rdx, rbx
    rdx = v4499;

    // 0x1418ac3ab: xor rdx, rax
    rdx = t21;

    // 0x1418ac3ae: imul rdx, rax
    rdx = t22;

    // 0x1418ac3b2: mov rcx, rdx
    rcx = v4614;

    // 0x1418ac3b5: shr rcx, 0x3c
    rcx = t23;

    // 0x1418ac3b9: mov rsi, rdx
    rsi = v4614;

    // 0x1418ac3bc: shr rsi, 0x20
    rsi = t24;

    // 0x1418ac3c0: shr rsi, cl
    rsi = t25;

    // 0x1418ac3c3: xor rsi, rdx
    rsi = t26;

    // 0x1418ac3c6: imul rsi, rax
    rsi = t27;

    // 0x1418ac3ca: xor rsi, r8
    rsi = t28;

    // 0x1418ac3d7: xor rax, rsi
    rax = t29;

    // 0x1418ac3e4: mov rsi, rbx
    rsi = v4499;

    // 0x1418ac3e7: xor rsi, rdx
    rsi = t30;

    // 0x1418ac3ea: imul rsi, rdx
    rsi = t31;

    // 0x1418ac3ee: mov rcx, rsi
    rcx = v4681;

    // 0x1418ac3f1: shr rcx, 0x3c
    rcx = t32;

    // 0x1418ac3f5: mov rdi, rsi
    rdi = v4681;

    // 0x1418ac3f8: shr rdi, 0x20
    rdi = t33;

    // 0x1418ac3fc: shr rdi, cl
    rdi = t34;

    // 0x1418ac3ff: xor rdi, rsi
    rdi = t35;

    // 0x1418ac402: imul rdi, rdx
    rdi = t36;

    // 0x1418ac406: xor rdi, r8
    rdi = t37;

    // 0x1418ac413: xor rcx, rdi
    rcx = t38;

    // 0x1418ac41a: add r9, r11
    r9 = v4474;

    // 0x1418ac424: xor r10, r8
    r10 = t39;

    // 0x1418ac435: add rdi, r10
    rdi = t40;

    // 0x1418ac43a: or rcx, rax
    rcx = t41;

    // 0x1418ac43d: sete dl
    rdx = t42;

    // 0x1418ac44a: mov r9, rbx
    r9 = v4499;

    // 0x1418ac44d: xor r9, rax
    r9 = t43;

    // 0x1418ac450: imul r9, rax
    r9 = t44;

    // 0x1418ac454: mov rcx, r9
    rcx = v4815;

    // 0x1418ac457: shr rcx, 0x3c
    rcx = t45;

    // 0x1418ac45b: mov rsi, r9
    rsi = v4815;

    // 0x1418ac45e: shr rsi, 0x20
    rsi = t46;

    // 0x1418ac462: shr rsi, cl
    rsi = t47;

    // 0x1418ac465: xor rsi, r9
    rsi = t48;

    // 0x1418ac468: imul rsi, rax
    rsi = t49;

    // 0x1418ac46c: xor rsi, r8
    rsi = t50;

    // 0x1418ac482: sete r11b
    r11 = t51;

    // 0x1418ac486: and r11d, edx
    r11 = t52;

    // 0x1418ac49a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3077;

    // 0x1418ac4a1: mov rdx, r10
    rdx = v4897;

    // 0x1418ac4a4: xor rdx, rax
    rdx = v4895;

    // 0x1418ac4ab: mov rcx, rdx
    rcx = v4908;

    // 0x1418ac4b2: mov r8, rdx
    r8 = v4908;

    // 0x1418ac4c6: mov r9, r10
    r9 = v4897;

    // 0x1418ac4c9: mov rbx, r10
    rbx = v4897;

    // 0x1418ac4cc: xor r9, rsi
    r9 = v4937;

    // 0x1418ac4d3: mov rcx, r9
    rcx = v4950;

    // 0x1418ac4da: mov r10, r9
    r10 = v4950;

    // 0x1418ac50c: mov rsi, rbx
    rsi = v4941;

    // 0x1418ac50f: xor rsi, rdx
    rsi = v5017;

    // 0x1418ac516: mov rcx, rsi
    rcx = v5028;

    // 0x1418ac51d: mov r9, rsi
    r9 = v5028;

    // 0x1418ac53e: imul rdi, r11
    rdi = t53;

    // 0x1418ac545: mov r11, qword ptr [rbp - 0x38]
    r11 = v2865;

    // 0x1418ac55a: sub r9, rdi
    r9 = t54;

    // 0x1418ac55d: imul r9, rdx
    r9 = v5112;

    // 0x1418ac571: mov rsi, rbx
    rsi = v4941;

    // 0x1418ac574: xor rsi, rdx
    rsi = v5133;

    // 0x1418ac57b: mov rcx, rsi
    rcx = v5144;

    // 0x1418ac582: mov r10, rsi
    r10 = v5144;

    // 0x1418ac593: mov rdx, r11
    rdx = v5090;

    // 0x1418ac5b5: mov rax, rcx
    rax = v5216;

    // 0x1418ac5c6: mov rdx, rbx
    rdx = v4941;

    // 0x1418ac5c9: xor rdx, rsi
    rdx = v5236;

    // 0x1418ac5d0: mov rcx, rdx
    rcx = v5247;

    // 0x1418ac5d7: mov r10, rdx
    r10 = v5247;

    // 0x1418ac5eb: add r9, rdi
    r9 = t55;

    // 0x1418ac5ee: sub r10, r9
    r10 = t56;

    // 0x1418ac5fb: add rsi, r10
    rsi = t57;

    // 0x1418ac602: add rsi, r9
    rsi = v5294;

    // 0x1418ac60f: mov r15, r12
    r15 = v4217;

    // 0x1418ac612: mov rdx, r12
    rdx = v4217;

    // 0x1418ac615: xor rdx, rax
    rdx = v5332;

    // 0x1418ac61c: mov rcx, rdx
    rcx = v5345;

    // 0x1418ac623: mov rdi, rdx
    rdi = v5345;

    // 0x1418ac637: mov r9, r12
    r9 = v4217;

    // 0x1418ac63a: xor r9, r8
    r9 = v5374;

    // 0x1418ac641: mov rcx, r9
    rcx = v5385;

    // 0x1418ac648: mov r10, r9
    r10 = v5385;

    // 0x1418ac663: mov r11, qword ptr [rbp - 0x10]
    r11 = v3221;

    // 0x1418ac674: sub r8, rsi
    r8 = t58;

    // 0x1418ac681: imul r8, rax
    r8 = v5449;

    // 0x1418ac6ab: mov r9, r12
    r9 = v4217;

    // 0x1418ac6ae: xor r9, rdx
    r9 = v5510;

    // 0x1418ac6b5: mov rcx, r9
    rcx = v5521;

    // 0x1418ac6bc: mov r10, r9
    r10 = v5521;

    // 0x1418ac6f9: mov r9, r12
    r9 = v4217;

    // 0x1418ac6fc: xor r9, rdx
    r9 = v5606;

    // 0x1418ac703: mov rcx, r9
    rcx = v5617;

    // 0x1418ac70a: mov r10, r9
    r10 = v5617;

    // 0x1418ac714: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3358;

    // 0x1418ac718: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3330;

    // 0x1418ac759: mov r9, r15
    r9 = v5334;

    // 0x1418ac75c: xor r9, rdx
    r9 = v5721;

    // 0x1418ac763: mov rcx, r9
    rcx = v5732;

    // 0x1418ac76a: mov r11, r9
    r11 = v5732;

    // 0x1418ac78b: mov rdi, r11
    rdi = v5781;

    // 0x1418ac78e: sub rdi, rsi
    rdi = t59;

    // 0x1418ac791: sub rdi, r8
    rdi = t60;

    // 0x1418ac79e: mov r10, r15
    r10 = v5334;

    // 0x1418ac7a1: xor r10, r9
    r10 = v5817;

    // 0x1418ac7a8: mov rcx, r10
    rcx = v5828;

    // 0x1418ac7af: mov rdx, r10
    rdx = v5828;

    // 0x1418ac7c3: add rax, rdi
    rax = t61;

    // 0x1418ac7d7: mov r9, r15
    r9 = v5334;

    // 0x1418ac7da: xor r9, rdi
    r9 = v5878;

    // 0x1418ac7e1: mov rcx, r9
    rcx = v5889;

    // 0x1418ac7e8: mov r10, r9
    r10 = v5889;

    // 0x1418ac813: mov rbx, r15
    rbx = v5334;

    // 0x1418ac816: xor rbx, r10
    rbx = v5945;

    // 0x1418ac81d: mov rcx, rbx
    rcx = v5956;

    // 0x1418ac824: mov r9, rbx
    r9 = v5956;

    // 0x1418ac842: xor r15, r10
    r15 = v6003;

    // 0x1418ac849: mov rcx, r15
    rcx = v6012;

    // 0x1418ac850: mov r14, r15
    r14 = v6012;

    // 0x1418ac88c: mov r10, qword ptr [rbp - 0x30]
    r10 = v2899;

    // 0x1418ac896: lea rdx, [r8 + rax]
    rdx = v5470;

    // 0x1418ac89a: add rdx, rsi
    rdx = t62;

    // 0x1418ac8a7: sub r9, rdx
    r9 = t63;

    // 0x1418ac8cd: mov r10, qword ptr [rbp - 8]
    r10 = v3116;

    // 0x1418ac8d1: xor r10, rdi
    r10 = v6170;

    // 0x1418ac8d8: mov rcx, r10
    rcx = v6181;

    // 0x1418ac8df: mov rbx, r10
    rbx = v6181;

    // 0x1418ac907: mov rcx, rbx
    rcx = v6246;

    // 0x1418ac90a: sub rcx, rsi
    rcx = t64;

    // 0x1418ac90d: sub rcx, r8
    rcx = t65;

    // 0x1418ac910: sub rcx, rax
    rcx = v6274;

    // 0x1418ac913: sub rcx, r9
    rcx = v6282;

    // 0x1418ac920: add rax, rcx
    rax = t66;

    // 0x1418ac923: add rdx, qword ptr [rbp - 0xe0]
    rdx = t67;

    // 0x1418ac92a: add rdx, r9
    rdx = v6308;

    // 0x1418ac937: add rcx, rdx
    rcx = t68;

    // 0x1418ac93e: add rcx, rax
    rcx = v6326;

    // 0x1418ac945: mov r10, qword ptr [rbp - 0x38]
    r10 = v5216;

    // 0x1418ac949: or r10, qword ptr [rbp - 0x40]
    r10 = v5092;

    // 0x1418ac94d: mov rsi, r10
    rsi = v6359;

    // 0x1418ac950: mov r8, qword ptr [rbp - 0x90]
    r8 = v2805;

    // 0x1418ac957: imul rsi, r8
    rsi = v6368;

    // 0x1418ac965: imul rcx, rsi
    rcx = t69;

    // 0x1418ac973: imul rdx, rsi
    rdx = t70;

    // 0x1418ac99f: mov rax, qword ptr [rbp - 0x88]
    rax = v3010;

    // 0x1418ac9a6: mov rdi, rax
    rdi = v6415;

    // 0x1418ac9a9: and rdi, r15
    rdi = t71;

    // 0x1418ac9ac: add rdi, rdi
    rdi = t72;

    // 0x1418ac9af: lea r9, [rax + r15]
    r9 = t73;

    // 0x1418ac9b3: mov r11, r9
    r11 = v6434;

    // 0x1418ac9b6: sub r9, rdi
    r9 = t74;

    // 0x1418ac9c3: and r11, rdi
    r11 = t75;

    // 0x1418ac9c6: and r9, rdi
    r9 = t76;

    // 0x1418ac9c9: mov r14, rdx
    r14 = v6382;

    // 0x1418ac9cc: sub r14, r8
    r14 = t77;

    // 0x1418ac9cf: mov r13, r8
    r13 = v6368;

    // 0x1418ac9d2: add rsi, r14
    rsi = t78;

    // 0x1418ac9d5: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v6474;

    // 0x1418ac9dd: sub rdx, rsi
    rdx = t79;

    // 0x1418ac9e0: mov r8, rdx
    r8 = v6486;

    // 0x1418ac9e7: mov rdi, rax
    rdi = v6415;

    // 0x1418ac9ea: shr rdi, 0x29
    rdi = t80;

    // 0x1418ac9ee: shr rax, 0x28
    rax = t81;

    // 0x1418ac9f2: and eax, 0x2b4750
    rax = t82;

    // 0x1418ac9fd: seta r12b
    r12 = t83;

    // 0x1418aca01: or r12d, eax
    r12 = t84;

    // 0x1418aca07: adc edi, 0
    rdi = t85;

    // 0x1418aca0a: mov rax, qword ptr [rbp - 0x78]
    rax = v3926;

    // 0x1418aca0e: mov r11, qword ptr [rbp - 0x70]
    r11 = v4341;

    // 0x1418aca12: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4741;

    // 0x1418aca1d: sub edi, r12d
    rdi = t86;

    // 0x1418aca20: add edi, 0x55a3a8
    rdi = t87;

    // 0x1418aca26: shl rdi, 0x29
    rdi = t88;

    // 0x1418aca2a: add rdi, r9
    rdi = t89;

    // 0x1418aca2d: add rdi, r14
    rdi = t90;

    // 0x1418aca30: add rcx, r13
    rcx = t91;

    // 0x1418aca33: sub rdi, rsi
    rdi = t92;

    // 0x1418aca36: add rcx, rsi
    rcx = t93;

    // 0x1418aca39: sub rdi, r8
    rdi = v6632;

    // 0x1418aca3c: sub rdx, r8
    rdx = v6486;

    // 0x1418aca3f: add rcx, r8
    rcx = v6640;

    // 0x1418aca47: sub rdx, rdi
    rdx = v6656;

    // 0x1418aca4a: add rcx, rdi
    rcx = v6664;

    // 0x1418aca52: add rcx, rdx
    rcx = v6684;

    // 0x1418aca55: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2673;

    // 0x1418aca5c: mov rax, qword ptr [rbp - 0x30]
    rax = v6338;

    // 0x1418aca67: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2972;

    // 0x1418aca6e: imul r10, rcx
    r10 = v6730;

    // 0x1418aca7c: imul rax, r10
    rax = t94;

    // 0x1418aca80: mov rdx, rax
    rdx = v6738;

    // 0x1418aca8d: imul rdi, r10
    rdi = t95;

    // 0x1418aca9b: mov r9, qword ptr [rbp - 0x28]
    r9 = v2820;

    // 0x1418acaaf: add rdx, rcx
    rdx = t96;

    // 0x1418acab2: mov rax, rsi
    rax = v6763;

    // 0x1418acab5: sub rax, rcx
    rax = t97;

    // 0x1418acac2: imul r8, rcx
    r8 = t98;

    // 0x1418acacd: add rax, rdi
    rax = t99;

    // 0x1418acad0: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5457;

    // 0x1418acad7: imul rax, r12
    rax = v6806;

    // 0x1418acadb: add rdx, rax
    rdx = t100;

    // 0x1418acae5: sub rdi, rax
    rdi = t101;

    // 0x1418acaf9: mov rcx, r9
    rcx = v6752;

    // 0x1418acaff: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3196;

    // 0x1418acb17: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5763;

    // 0x1418acb1e: or rdx, r14
    rdx = v6905;

    // 0x1418acb21: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3049;

    // 0x1418acb25: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4442;

    // 0x1418acb3e: sub rax, rdx
    rax = v6952;

    // 0x1418acb58: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3103;

    // 0x1418acb5c: imul r8, rbx
    r8 = t102;

    // 0x1418acb60: mov rcx, qword ptr [rbp - 8]
    rcx = v3116;

    // 0x1418acb64: sub rbx, rcx
    rbx = v6980;

    // 0x1418acb67: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4877;

    // 0x1418acb6e: mov rax, rdi
    rax = v6996;

    // 0x1418acb71: imul rax, rbx
    rax = t103;

    // 0x1418acb75: lea rdx, [rcx + rax]
    rdx = v7000;

    // 0x1418acb80: sub r8, rdx
    r8 = t104;

    // 0x1418acb83: mov r10, qword ptr [rbp - 0x40]
    r10 = v5092;

    // 0x1418acb87: imul r8, r10
    r8 = v7017;

    // 0x1418acb8b: add rax, r8
    rax = t105;

    // 0x1418acb8e: sub rbx, rax
    rbx = t106;

    // 0x1418acb91: mov rdx, rbx
    rdx = v7039;

    // 0x1418acb94: mov r11, qword ptr [rbp - 0x38]
    r11 = v5216;

    // 0x1418acb9c: sub rsi, rax
    rsi = t107;

    // 0x1418acb9f: sub rsi, rcx
    rsi = v7055;

    // 0x1418acba2: sub rsi, rdx
    rsi = v7063;

    // 0x1418acba5: imul rsi, r12
    rsi = v7071;

    // 0x1418acba9: add rsi, rdx
    rsi = v7079;

    // 0x1418acbd0: add rsi, qword ptr [rbp - 0x80]
    rsi = t108;

    // 0x1418acbd4: imul rsi, rdi
    rsi = t109;

    // 0x1418acbe2: sub r9, rsi
    r9 = t110;

    // 0x1418acbe5: mov rdx, r10
    rdx = v7025;

    // 0x1418acbe8: imul r9, r10
    r9 = v7143;

    // 0x1418acbec: add r9, rsi
    r9 = t111;

    // 0x1418acbef: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5781;

    // 0x1418acbf6: sub rsi, r9
    rsi = t112;

    // 0x1418acc03: add r10, rsi
    r10 = t113;

    // 0x1418acc0e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6246;

    // 0x1418acc12: sub rsi, r9
    rsi = t114;

    // 0x1418acc15: sub rsi, r10
    rsi = v7202;

    // 0x1418acc18: mov r10, rsi
    r10 = v7210;

    // 0x1418acc25: add rsi, r10
    rsi = t115;

    // 0x1418acc36: imul rsi, rdi
    rsi = t116;

    // 0x1418acc44: add rcx, rsi
    rcx = t117;

    // 0x1418acc47: imul rcx, rdx
    rcx = v7249;

    // 0x1418acc4f: sub rsi, rcx
    rsi = t118;

    // 0x1418acc5c: add rcx, rsi
    rcx = t119;

    // 0x1418acc67: sub rsi, rcx
    rsi = v7272;

    // 0x1418acc74: add rcx, rsi
    rcx = t120;

    // 0x1418acc77: mov r11, r12
    r11 = v6814;

    // 0x1418acc7a: imul rcx, r12
    rcx = v7315;

    // 0x1418acc82: sub rsi, rcx
    rsi = t121;

    // 0x1418acc8f: add r15, rsi
    r15 = t122;

    // 0x1418acc92: mov r12, r14
    r12 = v6905;

    // 0x1418acc99: sub rsi, r15
    rsi = v7340;

    // 0x1418acca6: add r14, rsi
    r14 = t123;

    // 0x1418acca9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6130;

    // 0x1418accb1: sub rsi, r14
    rsi = v7364;

    // 0x1418accbe: add rdx, rsi
    rdx = t124;

    // 0x1418accc1: mov rsi, r13
    rsi = v6970;

    // 0x1418acccc: mov r13, qword ptr [rbp - 0x18]
    r13 = v6918;

    // 0x1418accd0: sub r13, qword ptr [rbp - 0x28]
    r13 = v7423;

    // 0x1418accd4: sub r13, rsi
    r13 = v7425;

    // 0x1418accd7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6217;

    // 0x1418accdf: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7083;

    // 0x1418acce3: sub rbx, rdi
    rbx = t125;

    // 0x1418accea: add rax, rdi
    rax = t126;

    // 0x1418acced: add rax, rbx
    rax = v7461;

    // 0x1418accf0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7104;

    // 0x1418accf4: sub rdi, rax
    rdi = t127;

    // 0x1418accf7: mov r10, rax
    r10 = v7469;

    // 0x1418accfa: neg r10
    r10 = t128;

    // 0x1418acd01: sub rdi, r10
    rdi = v7479;

    // 0x1418acd0c: mov rax, qword ptr [rbp - 8]
    rax = v7222;

    // 0x1418acd20: or rsi, rcx
    rsi = v7382;

    // 0x1418acd23: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6839;

    // 0x1418acd2a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6791;

    // 0x1418acd31: add rdi, rcx
    rdi = t129;

    // 0x1418acd38: mov rax, qword ptr [rbp - 0x90]
    rax = v6820;

    // 0x1418acd3f: add rax, rdi
    rax = v7579;

    // 0x1418acd42: sub rcx, rdi
    rcx = v7563;

    // 0x1418acd49: add rcx, rax
    rcx = v7581;

    // 0x1418acd4c: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2673;

    // 0x1418acd57: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3036;

    // 0x1418acd5e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2997;

    // 0x1418acd65: sub rdx, rcx
    rdx = t130;

    // 0x1418acd68: imul rdx, r11
    rdx = v7626;

    // 0x1418acd76: imul rax, rcx
    rax = t131;

    // 0x1418acd7a: sub rax, rdx
    rax = t132;

    // 0x1418acd81: add rax, rdx
    rax = v7634;

    // 0x1418acd84: add rcx, rax
    rcx = t133;

    // 0x1418acd87: neg rax
    rax = t134;

    // 0x1418acd8e: add rax, rcx
    rax = v7664;

    // 0x1418acd98: mov rax, qword ptr [rbp - 0xc8]
    rax = v4442;

    // 0x1418acd9f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6937;

    // 0x1418acda3: add rax, rcx
    rax = v7703;

    // 0x1418acda6: add rax, qword ptr [rbp - 0x68]
    rax = v7707;

    // 0x1418acdaa: add r13, rax
    r13 = v7715;

    // 0x1418acdb4: mov rax, qword ptr [rbp - 0x108]
    rax = v5497;

    // 0x1418acdc2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5706;

    // 0x1418acdcc: or rcx, rsi
    rcx = v7753;

    // 0x1418acdd9: imul rax, rcx
    rax = v7767;

    // 0x1418ace03: imul rax, rcx
    rax = v7798;

    // 0x1418ace14: imul r13, qword ptr [rbp - 0x128]
    r13 = v3064;

    // 0x1418ace2d: imul rax, rcx
    rax = v7829;

    // 0x1418ace51: or r11, r12
    r11 = v7860;

    // 0x1418ace54: or r11, qword ptr [rbp - 0x38]
    r11 = v7867;

    // 0x1418ace58: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4877;

    // 0x1418ace5f: or r11, rdx
    r11 = t135;

    // 0x1418ace62: or r11, rsi
    r11 = v7883;

    // 0x1418ace6f: imul rcx, r11
    rcx = t136;

    // 0x1418ace7d: add rax, rcx
    rax = t137;

    // 0x1418ace80: imul rax, qword ptr [rbp - 0x130]
    rax = t138;

    // 0x1418ace8f: add r8, qword ptr [rbp - 0xa0]
    r8 = t139;

    // 0x1418ace96: add r8, qword ptr [rbp - 0x48]
    r8 = t140;

    // 0x1418ace9a: add r8, rbx
    r8 = v7936;

    // 0x1418ace9d: add r8, r10
    r8 = v7944;

    // 0x1418acea0: add r8, qword ptr [rbp - 0x10]
    r8 = v7952;

    // 0x1418aceab: add r9, qword ptr [rbp - 0xe0]
    r9 = t141;

    // 0x1418aceb2: add r9, qword ptr [rbp - 0x80]
    r9 = v7979;

    // 0x1418acec0: add rax, r9
    rax = t142;

    // 0x1418acec3: add rax, qword ptr [rbp - 8]
    rax = v7997;

    // 0x1418aced8: imul rax, rdx
    rax = t143;

    // 0x1418acedc: add rax, qword ptr [rbp - 0x60]
    rax = t144;

    // 0x1418acee0: add rax, qword ptr [rbp - 0x78]
    rax = t145;

    // 0x1418acee4: add rax, qword ptr [rbp - 0x70]
    rax = v8038;

    // 0x1418acee8: add rax, qword ptr [rbp - 0x20]
    rax = t146;

    // 0x1418aceec: add rax, r15
    rax = v8054;

    // 0x1418aceef: add rax, r14
    rax = v8062;

    // 0x1418acef2: add rax, qword ptr [rbp - 0x18]
    rax = v8070;

    // 0x1418acf00: add rcx, rax
    rcx = t147;

    // 0x1418acf03: add rcx, qword ptr [rbp - 0x30]
    rcx = t148;

    // 0x1418acf07: mov r12, rdi
    r12 = v7609;

    // 0x1418acf11: pop rbp
    rbp = v2057;

    // 0x140426128: mov rsp, r12
    rsp = v8104;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6696;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7601;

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
    r9 = v7684;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7723;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7783;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7814;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7845;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7913;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7960;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140426138: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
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
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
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
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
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
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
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
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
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

    // 0x1404535ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f06e5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f06f6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418abdf8: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418abe07: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xb6;
    *(uint8_t*)0x7fff001fed56 = 0x1f;
    *(uint8_t*)0x7fff001fed55 = 0xcf;
    *(uint8_t*)0x7fff001fed54 = 0x84;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0xe0;
    *(uint8_t*)0x7fff001fed51 = 0x55;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1418abe13: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t233;
    *(uint8_t*)0x7fff001feda6 = t234;
    *(uint8_t*)0x7fff001feda5 = t235;
    *(uint8_t*)0x7fff001feda4 = t236;
    *(uint8_t*)0x7fff001feda3 = t237;
    *(uint8_t*)0x7fff001feda2 = t238;
    *(uint8_t*)0x7fff001feda1 = t239;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1418abe44: cmp r10, rax
    *(bytes<0>*)<sym> = 0x58ceda81794cbdfb;

    // 0x1418abe56: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x58ceda81794cbdfc;

    // 0x1418abe5d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2865;

    // 0x1418abe71: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd1c86579cc7556d0;

    // 0x1418abe7b: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2899;

    // 0x1418abe97: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t240;
    *(uint8_t*)0x7fff001fed06 = t241;
    *(uint8_t*)0x7fff001fed05 = t242;
    *(uint8_t*)0x7fff001fed04 = t243;
    *(uint8_t*)0x7fff001fed03 = t244;
    *(uint8_t*)0x7fff001fed02 = t245;
    *(uint8_t*)0x7fff001fed01 = t246;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x1418abeb9: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t247;
    *(uint8_t*)0x7fff001fed9e = t248;
    *(uint8_t*)0x7fff001fed9d = t249;
    *(uint8_t*)0x7fff001fed9c = t250;
    *(uint8_t*)0x7fff001fed9b = t251;
    *(uint8_t*)0x7fff001fed9a = t252;
    *(uint8_t*)0x7fff001fed99 = t253;
    *(uint64_t*)0x7fff001fed98 = v2972;

    // 0x1418abecc: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t254;
    *(uint8_t*)0x7fff001fed1e = t255;
    *(uint8_t*)0x7fff001fed1d = t256;
    *(uint8_t*)0x7fff001fed1c = t257;
    *(uint8_t*)0x7fff001fed1b = t258;
    *(uint8_t*)0x7fff001fed1a = t259;
    *(uint8_t*)0x7fff001fed19 = t260;
    *(uint64_t*)0x7fff001fed18 = v2997;

    // 0x1418abedb: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t261;
    *(uint8_t*)0x7fff001fedae = t262;
    *(uint8_t*)0x7fff001fedad = t263;
    *(uint8_t*)0x7fff001fedac = t264;
    *(uint8_t*)0x7fff001fedab = t265;
    *(uint8_t*)0x7fff001fedaa = t266;
    *(uint8_t*)0x7fff001feda9 = t267;
    *(uint64_t*)0x7fff001feda8 = v3010;

    // 0x1418abeea: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3023;

    // 0x1418abef6: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t268;
    *(uint8_t*)0x7fff001fed26 = t269;
    *(uint8_t*)0x7fff001fed25 = t270;
    *(uint8_t*)0x7fff001fed24 = t271;
    *(uint8_t*)0x7fff001fed23 = t272;
    *(uint8_t*)0x7fff001fed22 = t273;
    *(uint8_t*)0x7fff001fed21 = t274;
    *(uint64_t*)0x7fff001fed20 = v3036;

    // 0x1418abf0d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3051;

    // 0x1418abf1c: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t275;
    *(uint8_t*)0x7fff001fed0e = t276;
    *(uint8_t*)0x7fff001fed0d = t277;
    *(uint8_t*)0x7fff001fed0c = t278;
    *(uint8_t*)0x7fff001fed0b = t279;
    *(uint8_t*)0x7fff001fed0a = t280;
    *(uint8_t*)0x7fff001fed09 = t281;
    *(uint64_t*)0x7fff001fed08 = v3064;

    // 0x1418abf2b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3077;

    // 0x1418abf3a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t282;
    *(uint8_t*)0x7fff001fedf6 = t283;
    *(uint8_t*)0x7fff001fedf5 = t284;
    *(uint8_t*)0x7fff001fedf4 = t285;
    *(uint8_t*)0x7fff001fedf3 = t286;
    *(uint8_t*)0x7fff001fedf2 = t287;
    *(uint8_t*)0x7fff001fedf1 = t288;
    *(uint64_t*)0x7fff001fedf0 = v3090;

    // 0x1418abf46: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t289;
    *(uint8_t*)0x7fff001fedee = t290;
    *(uint8_t*)0x7fff001feded = t291;
    *(uint8_t*)0x7fff001fedec = t292;
    *(uint8_t*)0x7fff001fedeb = t293;
    *(uint8_t*)0x7fff001fedea = t294;
    *(uint8_t*)0x7fff001fede9 = t295;
    *(uint64_t*)0x7fff001fede8 = v3103;

    // 0x1418abf4e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3116;

    // 0x1418abf5c: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x1418abf89: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xbe2fbb22015f3cf;

    // 0x1418abf90: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3196;

    // 0x1418abfa1: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xbe2fbb22015f3d0;

    // 0x1418abfac: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3221;

    // 0x1418abfd6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3049;

    // 0x1418abfee: cmp r8, rdx
    *(bytes<0>*)<sym> = v3291;

    // 0x1418abffb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3330;

    // 0x1418ac009: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3358;

    // 0x1418ac02a: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1418ac05b: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac065: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac091: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac09a: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac0a7: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac0b4: test r13d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac19d: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v3926;

    // 0x1418ac1b0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac1e8: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3918;

    // 0x1418ac1f8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac225: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1418ac23c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac247: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1418ac2de: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4341;

    // 0x1418ac2f6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ac2ff: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4325;

    // 0x1418ac32b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x8e;
    *(uint8_t*)0x7fff001fed6e = 0x35;
    *(uint8_t*)0x7fff001fed6d = 0x78;
    *(uint8_t*)0x7fff001fed6c = 0x10;
    *(uint8_t*)0x7fff001fed6b = 0x52;
    *(uint8_t*)0x7fff001fed6a = 0x4a;
    *(uint8_t*)0x7fff001fed69 = 0xd3;
    *(uint64_t*)0x7fff001fed68 = v4442;

    // 0x1418ac41d: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x8e;
    *(uint8_t*)0x7fff001fed3e = 0x35;
    *(uint8_t*)0x7fff001fed3d = 0x78;
    *(uint8_t*)0x7fff001fed3c = 0x10;
    *(uint8_t*)0x7fff001fed3b = 0x52;
    *(uint8_t*)0x7fff001fed3a = 0x4a;
    *(uint8_t*)0x7fff001fed39 = 0xd3;
    *(uint64_t*)0x7fff001fed38 = v4741;

    // 0x1418ac427: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t296;
    *(uint8_t*)0x7fff001fedb6 = t297;
    *(uint8_t*)0x7fff001fedb5 = t298;
    *(uint8_t*)0x7fff001fedb4 = t299;
    *(uint8_t*)0x7fff001fedb3 = t300;
    *(uint8_t*)0x7fff001fedb2 = t301;
    *(uint8_t*)0x7fff001fedb1 = t302;
    *(uint64_t*)0x7fff001fedb0 = v4760;

    // 0x1418ac479: cmp rsi, rax
    *(bytes<0>*)<sym> = t303;

    // 0x1418ac486: and r11d, edx
    *(bytes<0>*)<sym> = t304;

    // 0x1418ac489: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t305;
    *(uint8_t*)0x7fff001fed7e = t306;
    *(uint8_t*)0x7fff001fed7d = t307;
    *(uint8_t*)0x7fff001fed7c = t308;
    *(uint8_t*)0x7fff001fed7b = t309;
    *(uint8_t*)0x7fff001fed7a = t310;
    *(uint8_t*)0x7fff001fed79 = t311;
    *(uint64_t*)0x7fff001fed78 = v4877;

    // 0x1418ac54c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5092;

    // 0x1418ac5a5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x442b4747c936e7d9;

    // 0x1418ac5b8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5216;

    // 0x1418ac67a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5457;

    // 0x1418ac69a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5497;

    // 0x1418ac6e2: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5584;

    // 0x1418ac71c: mov dword ptr [rcx + rbx], r14d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1418ac73d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3a9c38026d963b6;

    // 0x1418ac744: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5706;

    // 0x1418ac784: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xc7;
    *(uint8_t*)0x7fff001fed46 = 0xe0;
    *(uint8_t*)0x7fff001fed45 = 0x9c;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0xe2;
    *(uint8_t*)0x7fff001fed42 = 0x58;
    *(uint8_t*)0x7fff001fed41 = 0x5f;
    *(uint64_t*)0x7fff001fed40 = v5781;

    // 0x1418ac885: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5763;

    // 0x1418ac8ae: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6130;

    // 0x1418ac8f4: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6217;

    // 0x1418ac903: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6246;

    // 0x1418ac941: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t312;
    *(uint8_t*)0x7fff001fee06 = t313;
    *(uint8_t*)0x7fff001fee05 = t314;
    *(uint8_t*)0x7fff001fee04 = t315;
    *(uint8_t*)0x7fff001fee03 = t316;
    *(uint8_t*)0x7fff001fee02 = t317;
    *(uint8_t*)0x7fff001fee01 = t318;
    *(uint64_t*)0x7fff001fee00 = v6338;

    // 0x1418ac9f2: and eax, 0x2b4750
    *(bytes<0>*)<sym> = t319;

    // 0x1418ac9fa: cmp r9, r11
    *(bytes<0>*)<sym> = t320;

    // 0x1418aca01: or r12d, eax
    *(bytes<0>*)<sym> = t321;

    // 0x1418aca04: cmp r11, r15
    *(bytes<0>*)<sym> = t322;

    // 0x1418aca07: adc edi, 0
    *(bytes<0>*)<sym> = t323;

    // 0x1418aca19: mov qword ptr [r11 + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x8e;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x78;
    *(uint8_t*)0x7fff001ff00c = 0x10;
    *(uint8_t*)0x7fff001ff00b = 0x52;
    *(uint8_t*)0x7fff001ff00a = 0x4a;
    *(uint8_t*)0x7fff001ff009 = 0xd3;
    *(uint64_t*)0x7fff001ff008 = v6570;

    // 0x1418aca1d: sub edi, r12d
    *(bytes<0>*)<sym> = t324;

    // 0x1418aca20: add edi, 0x55a3a8
    *(bytes<0>*)<sym> = t325;

    // 0x1418aca60: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t326;
    *(uint8_t*)0x7fff001fee46 = t327;
    *(uint8_t*)0x7fff001fee45 = t328;
    *(uint8_t*)0x7fff001fee44 = t329;
    *(uint8_t*)0x7fff001fee43 = t330;
    *(uint8_t*)0x7fff001fee42 = t331;
    *(uint8_t*)0x7fff001fee41 = t332;
    *(uint64_t*)0x7fff001fee40 = v6706;

    // 0x1418aca63: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
    *(uint64_t*)0x7fff001fee48 = v6696;

    // 0x1418acac6: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t340;
    *(uint8_t*)0x7fff001fed9e = t341;
    *(uint8_t*)0x7fff001fed9d = t342;
    *(uint8_t*)0x7fff001fed9c = t343;
    *(uint8_t*)0x7fff001fed9b = t344;
    *(uint8_t*)0x7fff001fed9a = t345;
    *(uint8_t*)0x7fff001fed99 = t346;
    *(uint64_t*)0x7fff001fed98 = v6791;

    // 0x1418acade: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t347;
    *(uint8_t*)0x7fff001feda6 = t348;
    *(uint8_t*)0x7fff001feda5 = t349;
    *(uint8_t*)0x7fff001feda4 = t350;
    *(uint8_t*)0x7fff001feda3 = t351;
    *(uint8_t*)0x7fff001feda2 = t352;
    *(uint8_t*)0x7fff001feda1 = t353;
    *(uint64_t*)0x7fff001feda0 = v6820;

    // 0x1418acae8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t354;
    *(uint8_t*)0x7fff001fedae = t355;
    *(uint8_t*)0x7fff001fedad = t356;
    *(uint8_t*)0x7fff001fedac = t357;
    *(uint8_t*)0x7fff001fedab = t358;
    *(uint8_t*)0x7fff001fedaa = t359;
    *(uint8_t*)0x7fff001feda9 = t360;
    *(uint64_t*)0x7fff001feda8 = v6839;

    // 0x1418acb06: or qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5584;

    // 0x1418acb2f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6918;

    // 0x1418acb37: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6937;

    // 0x1418acb79: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t361;
    *(uint8_t*)0x7fff001fed96 = t362;
    *(uint8_t*)0x7fff001fed95 = t363;
    *(uint8_t*)0x7fff001fed94 = t364;
    *(uint8_t*)0x7fff001fed93 = t365;
    *(uint8_t*)0x7fff001fed92 = t366;
    *(uint8_t*)0x7fff001fed91 = t367;
    *(uint64_t*)0x7fff001fed90 = v7004;

    // 0x1418acbac: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t368;
    *(uint8_t*)0x7fff001fedee = t369;
    *(uint8_t*)0x7fff001feded = t370;
    *(uint8_t*)0x7fff001fedec = t371;
    *(uint8_t*)0x7fff001fedeb = t372;
    *(uint8_t*)0x7fff001fedea = t373;
    *(uint8_t*)0x7fff001fede9 = t374;
    *(uint64_t*)0x7fff001fede8 = v7083;

    // 0x1418acbbe: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7104;

    // 0x1418acc0a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7185;

    // 0x1418acc28: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t375;
    *(uint8_t*)0x7fff001fee2e = t376;
    *(uint8_t*)0x7fff001fee2d = t377;
    *(uint8_t*)0x7fff001fee2c = t378;
    *(uint8_t*)0x7fff001fee2b = t379;
    *(uint8_t*)0x7fff001fee2a = t380;
    *(uint8_t*)0x7fff001fee29 = t381;
    *(uint64_t*)0x7fff001fee28 = v7222;

    // 0x1418acc4b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t382;
    *(uint8_t*)0x7fff001fedbe = t383;
    *(uint8_t*)0x7fff001fedbd = t384;
    *(uint8_t*)0x7fff001fedbc = t385;
    *(uint8_t*)0x7fff001fedbb = t386;
    *(uint8_t*)0x7fff001fedba = t387;
    *(uint8_t*)0x7fff001fedb9 = t388;
    *(uint64_t*)0x7fff001fedb8 = v7257;

    // 0x1418acc63: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7290;

    // 0x1418acc7e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t389;
    *(uint8_t*)0x7fff001fee16 = t390;
    *(uint8_t*)0x7fff001fee15 = t391;
    *(uint8_t*)0x7fff001fee14 = t392;
    *(uint8_t*)0x7fff001fee13 = t393;
    *(uint8_t*)0x7fff001fee12 = t394;
    *(uint8_t*)0x7fff001fee11 = t395;
    *(uint64_t*)0x7fff001fee10 = v7325;

    // 0x1418accc8: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7408;

    // 0x1418acd08: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7509;

    // 0x1418acd14: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7526;

    // 0x1418acd1c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7541;

    // 0x1418acd53: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t396;
    *(uint8_t*)0x7fff001fee76 = t397;
    *(uint8_t*)0x7fff001fee75 = t398;
    *(uint8_t*)0x7fff001fee74 = t399;
    *(uint8_t*)0x7fff001fee73 = t400;
    *(uint8_t*)0x7fff001fee72 = t401;
    *(uint8_t*)0x7fff001fee71 = t402;
    *(uint64_t*)0x7fff001fee70 = v7601;

    // 0x1418acd91: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t403;
    *(uint8_t*)0x7fff001fef2e = t404;
    *(uint8_t*)0x7fff001fef2d = t405;
    *(uint8_t*)0x7fff001fef2c = t406;
    *(uint8_t*)0x7fff001fef2b = t407;
    *(uint8_t*)0x7fff001fef2a = t408;
    *(uint8_t*)0x7fff001fef29 = t409;
    *(uint64_t*)0x7fff001fef28 = v7684;

    // 0x1418acdad: mov qword ptr [rdi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x8e;
    *(uint8_t*)0x7fff001fef36 = 0x35;
    *(uint8_t*)0x7fff001fef35 = 0x78;
    *(uint8_t*)0x7fff001fef34 = 0x10;
    *(uint8_t*)0x7fff001fef33 = 0x52;
    *(uint8_t*)0x7fff001fef32 = 0x4a;
    *(uint8_t*)0x7fff001fef31 = 0xd3;
    *(uint64_t*)0x7fff001fef30 = v7723;

    // 0x1418acdf2: mov qword ptr [rdi + 0x108], r13
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7783;

    // 0x1418ace1c: mov qword ptr [rdi + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t410;
    *(uint8_t*)0x7fff001fef66 = t411;
    *(uint8_t*)0x7fff001fef65 = t412;
    *(uint8_t*)0x7fff001fef64 = t413;
    *(uint8_t*)0x7fff001fef63 = t414;
    *(uint8_t*)0x7fff001fef62 = t415;
    *(uint8_t*)0x7fff001fef61 = t416;
    *(uint64_t*)0x7fff001fef60 = v7814;

    // 0x1418ace46: mov qword ptr [rdi + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7845;

    // 0x1418ace88: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t417;
    *(uint8_t*)0x7fff001fef96 = t418;
    *(uint8_t*)0x7fff001fef95 = t419;
    *(uint8_t*)0x7fff001fef94 = t420;
    *(uint8_t*)0x7fff001fef93 = t421;
    *(uint8_t*)0x7fff001fef92 = t422;
    *(uint8_t*)0x7fff001fef91 = t423;
    *(uint64_t*)0x7fff001fef90 = v7913;

    // 0x1418acea4: mov qword ptr [rdi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t424;
    *(uint8_t*)0x7fff001fefb6 = t425;
    *(uint8_t*)0x7fff001fefb5 = t426;
    *(uint8_t*)0x7fff001fefb4 = t427;
    *(uint8_t*)0x7fff001fefb3 = t428;
    *(uint8_t*)0x7fff001fefb2 = t429;
    *(uint8_t*)0x7fff001fefb1 = t430;
    *(uint64_t*)0x7fff001fefb0 = v7960;

    // 0x1418acec7: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t431;
    *(uint8_t*)0x7fff001fefde = t432;
    *(uint8_t*)0x7fff001fefdd = t433;
    *(uint8_t*)0x7fff001fefdc = t434;
    *(uint8_t*)0x7fff001fefdb = t435;
    *(uint8_t*)0x7fff001fefda = t436;
    *(uint8_t*)0x7fff001fefd9 = t437;
    *(uint64_t*)0x7fff001fefd8 = v8005;

    // 0x14042612b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x140426130;

    // 0x140426138: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x14042613c;

    // 0x8e357810524aea03: add byte ptr [rax], al
    *(uint8_t*)0x8e357810524ad363 = 0x53;
```
