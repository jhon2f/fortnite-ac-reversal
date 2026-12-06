# Devirtualized pseudocode — chain driver_140491b52

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140491b52` |
| seed | `0xffebb88e6ba4f75e` |
| insns_emulated | `3971` |
| expected_insns | `1091` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d2584e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 6832 |
| stmts after lifting | 2301 |
| constant-only writes before fold | 1442 |
| constant-only writes after fold  | 1442 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 820 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.16 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25850
```

## CSE common sub-expressions

```
    t1 = (v3029 ^ v3027)
    t2 = (v3031 * v3027)
    t3 = (v3042 >> 0x3c)
    t4 = (v3051 >> 0x20)
    t5 = (v3053 >> (zext<64>(extract<7:0>(v3044)) & 0x3f))
    t6 = (v3060 ^ v3038)
    t7 = (v3088 * v3027)
    t8 = (v3101 ^ v3099)
    t9 = (v3103 * v3099)
   t10 = (v3114 >> 0x3c)
   t11 = (v3123 >> 0x20)
   t12 = (v3125 >> (zext<64>(extract<7:0>(v3116)) & 0x3f))
   t13 = (v3132 ^ v3110)
   t14 = (v3139 * v3099)
   t15 = (v3146 ^ v3095)
   t16 = (v3157 ^ v3150)
   t17 = (v3168 ^ v3166)
   t18 = (v3181 * v3166)
   t19 = (v3192 >> 0x3c)
   t20 = (v3201 >> 0x20)
   t21 = (v3203 >> (zext<64>(extract<7:0>(v3194)) & 0x3f))
   t22 = (v3210 ^ v3188)
   t23 = (v3217 * v3166)
   t24 = (v3224 ^ v3095)
   t25 = (v3246 ^ v3228)
   t26 = (v3248 | v3159)
   t27 = concat(0x0, ((v3357 == 1) ? 0x1 : 0x0))
   t28 = (v2922 ^ v3361)
   t29 = (v3363 * v3361)
   t30 = (v3374 >> 0x3c)
   t31 = (v3383 >> 0x20)
   t32 = (v3385 >> (zext<64>(extract<7:0>(v3376)) & 0x3f))
   t33 = (v3392 ^ v3370)
   t34 = (v3399 * v3361)
   t35 = (v3406 ^ v3095)
   t36 = concat(0x0, ((v3425 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3431)
   t38 = (v3758 * v3439)
   t39 = (v3760 + v2390)
   t40 = (v5868 ^ v5864)
   t41 = (v5870 * v5864)
   t42 = (v5881 >> 0x3c)
   t43 = (v5890 >> 0x20)
   t44 = (v5892 >> (zext<64>(extract<7:0>(v5883)) & 0x3f))
   t45 = (v5899 ^ v5877)
   t46 = (v5929 * v5864)
   t47 = (v5936 ^ v3095)
   t48 = (v5947 + v5940)
   t49 = (v5949 * v3432)
   t50 = (v6170 - v6142)
   t51 = (v6180 + v6142)
   t52 = (v6376 - v6368)
   t53 = (v6386 + v6378)
   t54 = (v6412 ^ v6410)
   t55 = (v6414 * v6410)
   t56 = (v6425 >> 0x3c)
   t57 = (v6434 >> 0x20)
   t58 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
   t59 = (v6443 ^ v6421)
   t60 = (v6459 ^ v6457)
   t61 = (v6461 * v6457)
   t62 = (v6472 >> 0x3c)
   t63 = (v6481 >> 0x20)
   t64 = (v6483 >> (zext<64>(extract<7:0>(v6474)) & 0x3f))
   t65 = (v6450 * v6410)
   t66 = (v6490 ^ v6468)
   t67 = (v6501 * v6457)
   t68 = (v6497 ^ v6508)
   t69 = (v6521 ^ v6519)
   t70 = (v6523 * v6519)
   t71 = (v6534 >> 0x3c)
   t72 = (v6543 >> 0x20)
   t73 = (v6545 >> (zext<64>(extract<7:0>(v6536)) & 0x3f))
   t74 = (v6559 ^ v6512)
   t75 = (v6552 ^ v6530)
   t76 = (v6568 * v6519)
   t77 = (v6575 ^ v6508)
   t78 = (v6586 ^ v6579)
   t79 = (v6606 - v6408)
   t80 = (v6588 | v6561)
   t81 = concat(extract<63:8>(v6635), ((v6640 == 1) ? 0x1 : 0x0))
   t82 = concat(extract<63:8>(v6635), 0x0)
   t83 = (v6653 ^ v6651)
   t84 = (v6655 * v6651)
   t85 = (v6666 >> 0x3c)
   t86 = (v6675 >> 0x20)
   t87 = (v6677 >> (zext<64>(extract<7:0>(v6668)) & 0x3f))
   t88 = (v6684 ^ v6662)
   t89 = (v6691 * v6651)
   t90 = (v6698 ^ v6508)
   t91 = concat(0x0, ((v6717 == 1) ? 0x1 : 0x0))
   t92 = (v6745 ^ v6743)
   t93 = (v6747 * v6743)
   t94 = (v6758 >> 0x3c)
   t95 = (v6767 >> 0x20)
   t96 = (v6769 >> (zext<64>(extract<7:0>(v6760)) & 0x3f))
   t97 = (v6776 ^ v6754)
   t98 = (v6783 * v6743)
   t99 = (v6790 ^ v6508)
  t100 = (v6812 - v6408)
  t101 = (v6854 + v6833)
  t102 = (v7093 - v7085)
  t103 = concat(extract<63:8>(v6616), 0x0)
  t104 = (v7284 - v6408)
  t105 = (v7318 + v7310)
  t106 = (v7085 + v5519)
  t107 = (v7344 + v7336)
  t108 = (v7387 * v7391)
  t109 = (v7397 - v7393)
  t110 = (v7409 + v7393)
  t111 = (v7436 - v7434)
  t112 = (v7446 * v7391)
  t113 = (v7391 * v7438)
  t114 = -(v7434)
  t115 = (v7456 - v7452)
  t116 = (v7478 + v7448)
  t117 = (v7452 + v7474)
  t118 = (v7438 - v7503)
  t119 = (v7389 - v7421)
  t120 = (v7448 - v7488)
  t121 = (v7579 + v7571)
  t122 = (v7464 - v7608)
  t123 = (v7638 + v7503)
  t124 = -(v7690)
  t125 = (v7774 - v7772)
  t126 = (v7784 + v7776)
  t127 = (v7847 + v7839)
  t128 = (v7882 + v7874)
  t129 = (v7915 + v7907)
  t130 = (v7937 + v7929)
  t131 = (v7986 - v7984)
  t132 = (v7988 + v7996)
  t133 = (v8062 - v8064)
  t134 = (v8155 - v7984)
  t135 = (v8157 + v8165)
  t136 = (v8252 + v8064)
  t137 = (v8270 - v8064)
  t138 = (v8335 - v2992)
  t139 = (v8337 + v8345)
  t140 = (v7488 + v3764)
  t141 = (v8525 + v8517)
  t142 = (v8527 + v7358)
  t143 = extract<63:56>(v2048)
  t144 = extract<55:48>(v2048)
  t145 = extract<47:40>(v2048)
  t146 = extract<39:32>(v2048)
  t147 = extract<31:24>(v2048)
  t148 = extract<23:16>(v2048)
  t149 = extract<15:8>(v2048)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2057)
  t200 = extract<55:48>(v2057)
  t201 = extract<47:40>(v2057)
  t202 = extract<39:32>(v2057)
  t203 = extract<31:24>(v2057)
  t204 = extract<23:16>(v2057)
  t205 = extract<15:8>(v2057)
  t206 = extract<63:56>(v2403)
  t207 = extract<55:48>(v2403)
  t208 = extract<47:40>(v2403)
  t209 = extract<39:32>(v2403)
  t210 = extract<31:24>(v2403)
  t211 = extract<23:16>(v2403)
  t212 = extract<15:8>(v2403)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2049)
  t221 = extract<55:48>(v2049)
  t222 = extract<47:40>(v2049)
  t223 = extract<39:32>(v2049)
  t224 = extract<31:24>(v2049)
  t225 = extract<23:16>(v2049)
  t226 = extract<15:8>(v2049)
  t227 = extract<63:56>(v2922)
  t228 = extract<55:48>(v2922)
  t229 = extract<47:40>(v2922)
  t230 = extract<39:32>(v2922)
  t231 = extract<31:24>(v2922)
  t232 = extract<23:16>(v2922)
  t233 = extract<15:8>(v2922)
  t234 = extract<63:56>(v3095)
  t235 = extract<55:48>(v3095)
  t236 = extract<47:40>(v3095)
  t237 = extract<39:32>(v3095)
  t238 = extract<31:24>(v3095)
  t239 = extract<23:16>(v3095)
  t240 = extract<15:8>(v3095)
  t241 = (v3410 - v3417)
  t242 = (extract<31:0>(v3429) & extract<31:0>(v3359))
  t243 = extract<63:56>(v3432)
  t244 = extract<55:48>(v3432)
  t245 = extract<47:40>(v3432)
  t246 = extract<39:32>(v3432)
  t247 = extract<31:24>(v3431)
  t248 = extract<23:16>(v3431)
  t249 = extract<15:8>(v3431)
  t250 = extract<63:56>(v3764)
  t251 = extract<55:48>(v3764)
  t252 = extract<47:40>(v3764)
  t253 = extract<39:32>(v3764)
  t254 = extract<31:24>(v3764)
  t255 = extract<23:16>(v3764)
  t256 = extract<15:8>(v3764)
  t257 = extract<63:56>(v5532)
  t258 = extract<55:48>(v5532)
  t259 = extract<47:40>(v5532)
  t260 = extract<39:32>(v5532)
  t261 = extract<31:24>(v5532)
  t262 = extract<23:16>(v5532)
  t263 = extract<15:8>(v5532)
  t264 = extract<63:56>(v5545)
  t265 = extract<55:48>(v5545)
  t266 = extract<47:40>(v5545)
  t267 = extract<39:32>(v5545)
  t268 = extract<31:24>(v5545)
  t269 = extract<23:16>(v5545)
  t270 = extract<15:8>(v5545)
  t271 = extract<63:56>(v5558)
  t272 = extract<55:48>(v5558)
  t273 = extract<47:40>(v5558)
  t274 = extract<39:32>(v5558)
  t275 = extract<31:24>(v5558)
  t276 = extract<23:16>(v5558)
  t277 = extract<15:8>(v5558)
  t278 = extract<63:56>(v5571)
  t279 = extract<55:48>(v5571)
  t280 = extract<47:40>(v5571)
  t281 = extract<39:32>(v5571)
  t282 = extract<31:24>(v5571)
  t283 = extract<23:16>(v5571)
  t284 = extract<15:8>(v5571)
  t285 = extract<63:56>(v5584)
  t286 = extract<55:48>(v5584)
  t287 = extract<47:40>(v5584)
  t288 = extract<39:32>(v5584)
  t289 = extract<31:24>(v5584)
  t290 = extract<23:16>(v5584)
  t291 = extract<15:8>(v5584)
  t292 = (v6702 - v6709)
  t293 = extract<63:56>(v6794)
  t294 = extract<55:48>(v6794)
  t295 = extract<47:40>(v6794)
  t296 = extract<39:32>(v6794)
  t297 = extract<31:24>(v6794)
  t298 = extract<23:16>(v6794)
  t299 = extract<15:8>(v6794)
  t300 = extract<63:56>(v6408)
  t301 = extract<55:48>(v6408)
  t302 = extract<47:40>(v6408)
  t303 = extract<39:32>(v6408)
  t304 = extract<31:24>(v6408)
  t305 = extract<23:16>(v6408)
  t306 = extract<15:8>(v6408)
  t307 = extract<63:56>(v7358)
  t308 = extract<55:48>(v7358)
  t309 = extract<47:40>(v7358)
  t310 = extract<39:32>(v7358)
  t311 = extract<31:24>(v7358)
  t312 = extract<23:16>(v7358)
  t313 = extract<15:8>(v7358)
  t314 = extract<63:56>(v7413)
  t315 = extract<55:48>(v7413)
  t316 = extract<47:40>(v7413)
  t317 = extract<39:32>(v7413)
  t318 = extract<31:24>(v7413)
  t319 = extract<23:16>(v7413)
  t320 = extract<15:8>(v7413)
  t321 = extract<63:56>(v7537)
  t322 = extract<55:48>(v7537)
  t323 = extract<47:40>(v7537)
  t324 = extract<39:32>(v7537)
  t325 = extract<31:24>(v7537)
  t326 = extract<23:16>(v7537)
  t327 = extract<15:8>(v7537)
  t328 = extract<63:56>(v7366)
  t329 = extract<55:48>(v7366)
  t330 = extract<47:40>(v7366)
  t331 = extract<39:32>(v7366)
  t332 = extract<31:24>(v7366)
  t333 = extract<23:16>(v7366)
  t334 = extract<15:8>(v7366)
  t335 = extract<63:56>(v7740)
  t336 = extract<55:48>(v7740)
  t337 = extract<47:40>(v7740)
  t338 = extract<39:32>(v7740)
  t339 = extract<31:24>(v7740)
  t340 = extract<23:16>(v7740)
  t341 = extract<15:8>(v7740)
  t342 = extract<63:56>(v8316)
  t343 = extract<55:48>(v8316)
  t344 = extract<47:40>(v8316)
  t345 = extract<39:32>(v8316)
  t346 = extract<31:24>(v8316)
  t347 = extract<23:16>(v8316)
  t348 = extract<15:8>(v8316)
  t349 = extract<7:0>(v8603)
  t350 = (0x2 * extract<7:0>(v8603))
  t351 = (0x3 * extract<7:0>(v8603))
  t352 = (0x4 * extract<7:0>(v8603))
  t353 = (0x5 * extract<7:0>(v8603))
  t354 = (0x6 * extract<7:0>(v8603))
  t355 = (0x7 * extract<7:0>(v8603))
  t356 = (0x8 * extract<7:0>(v8603))
  t357 = (0x9 * extract<7:0>(v8603))
  t358 = (0xa * extract<7:0>(v8603))
  t359 = (0xb * extract<7:0>(v8603))
  t360 = (0xc * extract<7:0>(v8603))
  t361 = (0xd * extract<7:0>(v8603))
  t362 = (0xe * extract<7:0>(v8603))
  t363 = (0xf * extract<7:0>(v8603))
  t364 = (0x10 * extract<7:0>(v8603))
  t365 = (0x11 * extract<7:0>(v8603))
  t366 = (0x12 * extract<7:0>(v8603))
  t367 = (0x13 * extract<7:0>(v8603))
  t368 = (0x14 * extract<7:0>(v8603))
  t369 = (0x15 * extract<7:0>(v8603))
  t370 = (0x16 * extract<7:0>(v8603))
  t371 = (0x17 * extract<7:0>(v8603))
  t372 = (0x18 * extract<7:0>(v8603))
  t373 = (0x19 * extract<7:0>(v8603))
  t374 = (0x1a * extract<7:0>(v8603))
  t375 = (0x1b * extract<7:0>(v8603))
  t376 = (0x1c * extract<7:0>(v8603))
  t377 = (0x1d * extract<7:0>(v8603))
  t378 = (0x1e * extract<7:0>(v8603))
  t379 = (0x1f * extract<7:0>(v8603))
  t380 = (0x20 * extract<7:0>(v8603))
  t381 = (0x21 * extract<7:0>(v8603))
  t382 = (0x22 * extract<7:0>(v8603))
  t383 = (0x23 * extract<7:0>(v8603))
  t384 = (0x24 * extract<7:0>(v8603))
  t385 = (0x25 * extract<7:0>(v8603))
  t386 = (0x26 * extract<7:0>(v8603))
  t387 = (0x27 * extract<7:0>(v8603))
  t388 = (0x28 * extract<7:0>(v8603))
  t389 = (0x29 * extract<7:0>(v8603))
  t390 = (0x2a * extract<7:0>(v8603))
  t391 = (0x2b * extract<7:0>(v8603))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b6fa5c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142811864: mov rbp, rsp
    rbp = v2770;

    // 0x14281186e: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14281187a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1428118d7: imul rsi, rdx
    rsi = v2891;

    // 0x1428118ef: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14281191b: add rdx, rsi
    rdx = v2899;

    // 0x142811960: mov r8, r10
    r8 = v2922;

    // 0x142811963: xor r8, rdi
    r8 = t1;

    // 0x142811966: imul r8, rdi
    r8 = t2;

    // 0x14281196a: mov rcx, r8
    rcx = v3038;

    // 0x14281196d: shr rcx, 0x3c
    rcx = t3;

    // 0x142811971: mov rax, r8
    rax = v3038;

    // 0x142811974: shr rax, 0x20
    rax = t4;

    // 0x142811978: shr rax, cl
    rax = t5;

    // 0x14281198f: xor rax, r8
    rax = t6;

    // 0x142811992: imul rax, rdi
    rax = t7;

    // 0x1428119a0: mov rdi, r10
    rdi = v2922;

    // 0x1428119a3: xor rdi, rsi
    rdi = t8;

    // 0x1428119a6: imul rdi, rsi
    rdi = t9;

    // 0x1428119aa: mov rcx, rdi
    rcx = v3110;

    // 0x1428119ad: shr rcx, 0x3c
    rcx = t10;

    // 0x1428119b1: mov r8, rdi
    r8 = v3110;

    // 0x1428119b4: shr r8, 0x20
    r8 = t11;

    // 0x1428119b8: shr r8, cl
    r8 = t12;

    // 0x1428119bb: xor r8, rdi
    r8 = t13;

    // 0x1428119be: imul r8, rsi
    r8 = t14;

    // 0x1428119c2: xor r8, rax
    r8 = t15;

    // 0x1428119cf: xor rsi, r8
    rsi = t16;

    // 0x1428119dc: mov r8, r10
    r8 = v2922;

    // 0x1428119e3: xor r8, rdi
    r8 = t17;

    // 0x1428119e6: imul r8, rdi
    r8 = t18;

    // 0x1428119ea: mov rcx, r8
    rcx = v3188;

    // 0x1428119ed: shr rcx, 0x3c
    rcx = t19;

    // 0x1428119f1: mov r9, r8
    r9 = v3188;

    // 0x1428119f4: shr r9, 0x20
    r9 = t20;

    // 0x1428119f8: shr r9, cl
    r9 = t21;

    // 0x1428119fb: xor r9, r8
    r9 = t22;

    // 0x1428119fe: imul r9, rdi
    r9 = t23;

    // 0x142811a02: xor r9, rax
    r9 = t24;

    // 0x142811a13: xor rcx, r9
    rcx = t25;

    // 0x142811a33: mov rdx, r13
    rdx = v2920;

    // 0x142811a4e: add r11, rdi
    r11 = v3307;

    // 0x142811a5a: or rcx, rsi
    rcx = t26;

    // 0x142811a5d: sete dil
    rdi = t27;

    // 0x142811a6b: xor r10, rsi
    r10 = t28;

    // 0x142811a6e: imul r10, rsi
    r10 = t29;

    // 0x142811a72: mov rcx, r10
    rcx = v3370;

    // 0x142811a75: shr rcx, 0x3c
    rcx = t30;

    // 0x142811a79: mov r9, r10
    r9 = v3370;

    // 0x142811a7c: shr r9, 0x20
    r9 = t31;

    // 0x142811a80: shr r9, cl
    r9 = t32;

    // 0x142811a83: xor r9, r10
    r9 = t33;

    // 0x142811a86: imul r9, rsi
    r9 = t34;

    // 0x142811a8a: xor r9, rax
    r9 = t35;

    // 0x142811a9f: sete cl
    rcx = t36;

    // 0x142811aa2: and ecx, edi
    rcx = t37;

    // 0x142811aa4: mov rdi, rcx
    rdi = v3432;

    // 0x142811ad8: mov r13, qword ptr [rbp - 8]
    r13 = v2849;

    // 0x142811adc: imul rsi, r13
    rsi = v3471;

    // 0x142811af0: mov r15, rdx
    r15 = v3299;

    // 0x142811afb: add rax, rsi
    rax = v3498;

    // 0x142811afe: mov r9, rax
    r9 = v3537;

    // 0x142811b2f: imul r8, r13
    r8 = v3586;

    // 0x142811b67: sub rcx, rdx
    rcx = v3646;

    // 0x142811b7b: add r8, rdx
    r8 = v3672;

    // 0x142811b86: add r8, rsi
    r8 = v3680;

    // 0x142811b90: mov r8, qword ptr [rbp - 0x70]
    r8 = v2673;

    // 0x142811b94: mov r15, qword ptr [r8 + 0xf0]
    r15 = v2406;

    // 0x142811b9b: mov rcx, r15
    rcx = v3724;

    // 0x142811bac: mov rax, rcx
    rax = v3728;

    // 0x142811bb2: mov rsi, rax
    rsi = v3739;

    // 0x142811bc7: imul rax, rdi
    rax = t38;

    // 0x142811bcb: add rax, qword ptr [r8 + 0xc0]
    rax = t39;

    // 0x142811bf7: mov rax, r15
    rax = v3724;

    // 0x142811c15: add rax, rsi
    rax = v3744;

    // 0x142811c49: mov rcx, rax
    rcx = v3845;

    // 0x142811c54: mov r9, rax
    r9 = v3845;

    // 0x142811c86: mov r11, rax
    r11 = v3845;

    // 0x142811cec: mov r11, r15
    r11 = v3724;

    // 0x142811cf3: mov rdx, r15
    rdx = v3724;

    // 0x142811d0b: mov r12, rbx
    r12 = v4260;

    // 0x142811d20: add r12, rax
    r12 = v4273;

    // 0x142811d31: mov rcx, r15
    rcx = v4296;

    // 0x142811d38: add rcx, r12
    rcx = v4288;

    // 0x142811d48: mov r8, rcx
    r8 = v4320;

    // 0x142811d78: mov rsi, rcx
    rsi = v4320;

    // 0x142811dbf: mov rax, qword ptr [rbp - 0x68]
    rax = v3724;

    // 0x142811dc3: mov rdi, rax
    rdi = v4549;

    // 0x142811df7: mov rbx, r8
    rbx = v4339;

    // 0x142811e72: mov rdi, rax
    rdi = v4549;

    // 0x142811e75: mov rsi, rax
    rsi = v4549;

    // 0x142811e86: mov rax, rsi
    rax = v4843;

    // 0x142811e8c: mov rcx, rax
    rcx = v4854;

    // 0x142811ea1: mov rdx, rdi
    rdx = v4839;

    // 0x142811ebb: mov r11, qword ptr [rbp - 0x10]
    r11 = v4193;

    // 0x142811ec6: mov rbx, r8
    rbx = v4916;

    // 0x142811ec9: imul rbx, qword ptr [rbp - 8]
    rbx = v4935;

    // 0x142811ece: add rax, rcx
    rax = v4859;

    // 0x142811edd: lea rcx, [rax + rdi]
    rcx = v4957;

    // 0x142811ee4: add rdi, rdi
    rdi = v4961;

    // 0x142811ee7: mov rsi, rcx
    rsi = v4959;

    // 0x142811eea: sub rcx, rdi
    rcx = v4959;

    // 0x142811ef0: mov r15, rax
    r15 = v4941;

    // 0x142811efa: mov rdx, rax
    rdx = v4941;

    // 0x142811f3c: mov rax, qword ptr [rbp - 0x40]
    rax = v4228;

    // 0x142811f4e: mov rax, rsi
    rax = v5124;

    // 0x142811f55: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4253;

    // 0x142811f63: mov rdx, rcx
    rdx = v5139;

    // 0x142811f6a: add rdx, r13
    rdx = v5120;

    // 0x142811f6d: mov r9, rdx
    r9 = v5152;

    // 0x142811f70: add rdx, rax
    rdx = v5130;

    // 0x142811f8a: add rax, r15
    rax = v5212;

    // 0x142811fc3: mov r11, rdx
    r11 = v5162;

    // 0x14281202c: mov rax, r10
    rax = v5240;

    // 0x14281203c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x142812040: mov r13, qword ptr [rcx]
    r13 = v2710;

    // 0x142812047: mov r13, qword ptr [rcx + 8]
    r13 = v2048;

    // 0x142812052: mov r13, qword ptr [rcx + 0x30]
    r13 = v2050;

    // 0x14281205d: mov r13, qword ptr [rcx + 0x88]
    r13 = v2058;

    // 0x14281206b: mov r13, qword ptr [rcx + 0xe8]
    r13 = v2051;

    // 0x142812079: mov r13, qword ptr [rcx + 0x170]
    r13 = v2049;

    // 0x142812087: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3257;

    // 0x14281208e: mov r13, qword ptr [rbp - 0x18]
    r13 = v3284;

    // 0x142812092: mov r14, qword ptr [rbp - 0x98]
    r14 = v3326;

    // 0x1428120b2: mov r13, qword ptr [rbp - 0x50]
    r13 = v2805;

    // 0x1428120f9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3785;

    // 0x142812100: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3830;

    // 0x142812135: mov rdi, rcx
    rdi = v5827;

    // 0x14281213c: sub rdi, r15
    rdi = v5848;

    // 0x142812149: mov r15, qword ptr [rbp - 0x20]
    r15 = v2922;

    // 0x14281214d: mov rdx, r15
    rdx = v5866;

    // 0x142812150: xor rdx, rax
    rdx = t40;

    // 0x142812153: imul rdx, rax
    rdx = t41;

    // 0x142812157: mov rcx, rdx
    rcx = v5877;

    // 0x14281215a: shr rcx, 0x3c
    rcx = t42;

    // 0x14281215e: mov rsi, rdx
    rsi = v5877;

    // 0x142812161: shr rsi, 0x20
    rsi = t43;

    // 0x142812165: shr rsi, cl
    rsi = t44;

    // 0x14281216d: add rdi, qword ptr [rbp - 0x80]
    rdi = v5214;

    // 0x142812178: xor rsi, rdx
    rsi = t45;

    // 0x14281217b: imul rsi, rax
    rsi = t46;

    // 0x14281217f: xor rsi, qword ptr [rbp - 0x48]
    rsi = t47;

    // 0x14281218d: add rax, rsi
    rax = t48;

    // 0x14281219a: mov rdx, r14
    rdx = v5778;

    // 0x14281219d: xor rdx, r9
    rdx = v5957;

    // 0x1428121a4: mov rcx, rdx
    rcx = v5968;

    // 0x1428121ab: mov r8, rdx
    r8 = v5968;

    // 0x1428121c2: mov r10, r14
    r10 = v5778;

    // 0x1428121c5: xor r10, rdx
    r10 = v6004;

    // 0x1428121cc: mov rcx, r10
    rcx = v6015;

    // 0x1428121d3: mov rsi, r10
    rsi = v6015;

    // 0x1428121f5: mov r9, r14
    r9 = v5778;

    // 0x1428121f8: xor r9, rdx
    r9 = v6066;

    // 0x1428121ff: mov rcx, r9
    rcx = v6077;

    // 0x142812206: mov r10, r9
    r10 = v6077;

    // 0x142812234: imul rax, qword ptr [rbp - 0x30]
    rax = t49;

    // 0x142812239: mov rbx, r13
    rbx = v5660;

    // 0x14281223f: mov rdi, qword ptr [rbp - 8]
    rdi = v2849;

    // 0x142812257: sub r9, rax
    r9 = t50;

    // 0x14281225a: imul r9, r8
    r9 = v6172;

    // 0x14281226e: mov r10, r14
    r10 = v5778;

    // 0x142812271: xor r10, r8
    r10 = v6193;

    // 0x142812278: mov rcx, r10
    rcx = v6204;

    // 0x14281227f: mov r11, r10
    r11 = v6204;

    // 0x1428122a8: mov r11, rdx
    r11 = v6275;

    // 0x1428122b9: mov r10, r14
    r10 = v5778;

    // 0x1428122bc: xor r10, r8
    r10 = v6281;

    // 0x1428122c3: mov rcx, r10
    rcx = v6292;

    // 0x1428122ca: mov rdi, r10
    rdi = v6292;

    // 0x1428122e9: add r9, rax
    r9 = t51;

    // 0x1428122ec: mov rax, rdi
    rax = v6350;

    // 0x1428122ef: sub rax, r9
    rax = t52;

    // 0x1428122fc: add rcx, rax
    rcx = t53;

    // 0x142812303: add rcx, r9
    rcx = v6368;

    // 0x142812306: mov r8, rcx
    r8 = v6400;

    // 0x142812313: mov rax, r15
    rax = v5866;

    // 0x142812316: xor rax, r9
    rax = t54;

    // 0x142812319: imul rax, r9
    rax = t55;

    // 0x14281231d: mov rcx, rax
    rcx = v6421;

    // 0x142812320: shr rcx, 0x3c
    rcx = t56;

    // 0x142812324: mov rsi, rax
    rsi = v6421;

    // 0x142812327: shr rsi, 0x20
    rsi = t57;

    // 0x14281232b: shr rsi, cl
    rsi = t58;

    // 0x14281232e: xor rsi, rax
    rsi = t59;

    // 0x14281233b: mov r10, r15
    r10 = v5866;

    // 0x14281233e: xor r10, rdx
    r10 = t60;

    // 0x142812341: imul r10, rdx
    r10 = t61;

    // 0x142812345: mov rcx, r10
    rcx = v6468;

    // 0x142812348: shr rcx, 0x3c
    rcx = t62;

    // 0x14281234c: mov rax, r10
    rax = v6468;

    // 0x14281234f: shr rax, 0x20
    rax = t63;

    // 0x142812353: shr rax, cl
    rax = t64;

    // 0x142812356: imul rsi, r9
    rsi = t65;

    // 0x14281235a: xor rax, r10
    rax = t66;

    // 0x14281235d: imul rax, rdx
    rax = t67;

    // 0x142812361: xor rsi, rax
    rsi = t68;

    // 0x14281236e: mov r9, r15
    r9 = v5866;

    // 0x142812371: xor r9, rdx
    r9 = t69;

    // 0x142812374: imul r9, rdx
    r9 = t70;

    // 0x142812378: mov rcx, r9
    rcx = v6530;

    // 0x14281237b: shr rcx, 0x3c
    rcx = t71;

    // 0x14281237f: mov r10, r9
    r10 = v6530;

    // 0x142812382: shr r10, 0x20
    r10 = t72;

    // 0x142812386: shr r10, cl
    r10 = t73;

    // 0x142812393: xor rcx, rsi
    rcx = t74;

    // 0x142812396: xor r10, r9
    r10 = t75;

    // 0x142812399: imul r10, rdx
    r10 = t76;

    // 0x14281239d: xor r10, rax
    r10 = t77;

    // 0x1428123aa: xor rdx, r10
    rdx = t78;

    // 0x1428123ad: mov r10, qword ptr [rbp - 0x28]
    r10 = v3299;

    // 0x1428123c1: sub r9, r8
    r9 = t79;

    // 0x1428123c4: mov rbx, r8
    rbx = v6408;

    // 0x1428123d3: or rdx, rcx
    rdx = t80;

    // 0x1428123d6: sete dl
    rdx = t81;

    // 0x1428123d9: and dl, r10b
    rdx = t82;

    // 0x1428123e6: mov r10, r15
    r10 = v5866;

    // 0x1428123e9: xor r10, rsi
    r10 = t83;

    // 0x1428123ec: imul r10, rsi
    r10 = t84;

    // 0x1428123f0: mov rcx, r10
    rcx = v6662;

    // 0x1428123f3: shr rcx, 0x3c
    rcx = t85;

    // 0x1428123f7: mov r11, r10
    r11 = v6662;

    // 0x1428123fa: shr r11, 0x20
    r11 = t86;

    // 0x1428123fe: shr r11, cl
    r11 = t87;

    // 0x142812401: xor r11, r10
    r11 = t88;

    // 0x142812404: imul r11, rsi
    r11 = t89;

    // 0x142812408: xor r11, rax
    r11 = t90;

    // 0x14281241e: sete r12b
    r12 = t91;

    // 0x142812436: mov rsi, r15
    rsi = v5866;

    // 0x142812439: xor rsi, rdx
    rsi = t92;

    // 0x14281243c: imul rsi, rdx
    rsi = t93;

    // 0x142812440: mov rcx, rsi
    rcx = v6754;

    // 0x142812443: shr rcx, 0x3c
    rcx = t94;

    // 0x142812447: mov rdi, rsi
    rdi = v6754;

    // 0x14281244a: shr rdi, 0x20
    rdi = t95;

    // 0x14281244e: shr rdi, cl
    rdi = t96;

    // 0x142812451: xor rdi, rsi
    rdi = t97;

    // 0x142812454: imul rdi, rdx
    rdi = t98;

    // 0x142812458: xor rdi, rax
    rdi = t99;

    // 0x14281245f: mov rax, rdi
    rax = v6794;

    // 0x142812462: sub rax, r8
    rax = t100;

    // 0x142812469: sub rax, r9
    rax = v6814;

    // 0x14281246c: mov r8, r9
    r8 = v6631;

    // 0x14281247d: add r9, rax
    r9 = t101;

    // 0x14281248a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3724;

    // 0x14281248e: mov r15, rdx
    r15 = v6866;

    // 0x142812491: xor r15, r11
    r15 = v6864;

    // 0x142812498: mov rcx, r15
    rcx = v6877;

    // 0x14281249f: mov r10, r15
    r10 = v6877;

    // 0x1428124b3: mov r13, rdx
    r13 = v6866;

    // 0x1428124b6: xor r13, rax
    r13 = v6906;

    // 0x1428124bd: mov rcx, r13
    rcx = v6917;

    // 0x1428124c4: mov rsi, r13
    rsi = v6917;

    // 0x1428124f6: mov r10, rdx
    r10 = v6866;

    // 0x1428124f9: xor r10, rax
    r10 = v6984;

    // 0x142812500: mov rcx, r10
    rcx = v6995;

    // 0x142812507: mov r15, r10
    r15 = v6995;

    // 0x14281252c: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x142812536: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2988;

    // 0x142812548: add r10, rbx
    r10 = v6616;

    // 0x142812555: sub r15, r10
    r15 = t102;

    // 0x14281255f: sete bl
    rbx = t103;

    // 0x14281256c: mov r8, rdx
    r8 = v6866;

    // 0x14281256f: xor rdx, r11
    rdx = v7116;

    // 0x142812576: mov rcx, rdx
    rcx = v7127;

    // 0x14281257d: mov rax, rdx
    rax = v7127;

    // 0x142812591: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3703;

    // 0x142812598: mov r12, qword ptr [rbp - 0x88]
    r12 = v5910;

    // 0x1428125a3: and bl, dil
    rbx = t103;

    // 0x1428125d4: mov rdx, r8
    rdx = v7118;

    // 0x1428125d7: xor rdx, rax
    rdx = v7226;

    // 0x1428125de: mov rcx, rdx
    rcx = v7237;

    // 0x1428125e5: mov r12, rdx
    r12 = v7237;

    // 0x1428125f9: mov rax, r12
    rax = v7277;

    // 0x1428125fc: sub rax, qword ptr [rbp - 0x78]
    rax = t104;

    // 0x142812600: sub rax, qword ptr [rbp - 0x80]
    rax = v7286;

    // 0x142812604: sub rax, r9
    rax = v7294;

    // 0x142812607: sub rax, r15
    rax = v7302;

    // 0x142812614: add rcx, rax
    rcx = t105;

    // 0x142812617: add r10, qword ptr [rbp - 0x58]
    r10 = t106;

    // 0x14281261b: add r10, r15
    r10 = v7328;

    // 0x142812628: add rax, r10
    rax = t107;

    // 0x14281262f: add rax, rcx
    rax = v7346;

    // 0x142812632: mov r13, rax
    r13 = v7358;

    // 0x14281263d: mov rax, r8
    rax = v7379;

    // 0x142812640: mov r10, r8
    r10 = v7379;

    // 0x142812643: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3432;

    // 0x142812647: imul rax, rcx
    rax = t108;

    // 0x14281264b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4916;

    // 0x14281264f: sub rdx, rax
    rdx = t109;

    // 0x142812652: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6152;

    // 0x142812659: imul rdx, rdi
    rdx = v7399;

    // 0x14281265d: add rdx, rax
    rdx = t110;

    // 0x142812660: mov r15, rdx
    r15 = v7413;

    // 0x142812667: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5558;

    // 0x14281266e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5532;

    // 0x142812675: sub r9, rbx
    r9 = t111;

    // 0x142812682: imul rax, rcx
    rax = t112;

    // 0x142812686: imul rcx, r9
    rcx = t113;

    // 0x14281268a: sub r14, rbx
    r14 = t114;

    // 0x14281268d: sub r14, rcx
    r14 = t115;

    // 0x142812690: mov rdx, r14
    rdx = v7464;

    // 0x142812693: imul rdx, rdi
    rdx = v7472;

    // 0x1428126a1: add rsi, rax
    rsi = t116;

    // 0x1428126a4: imul rsi, rdi
    rsi = v7480;

    // 0x1428126b9: add rcx, rdx
    rcx = t117;

    // 0x1428126bc: sub r9, rcx
    r9 = t118;

    // 0x1428126c7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6321;

    // 0x1428126cb: or r8, rdi
    r8 = v7528;

    // 0x1428126ce: sub r10, r15
    r10 = t119;

    // 0x1428126dd: sub rax, rsi
    rax = t120;

    // 0x1428126ea: add r10, rax
    r10 = t121;

    // 0x1428126fc: add rdx, rdi
    rdx = v7474;

    // 0x1428126ff: sub r14, rdx
    r14 = t122;

    // 0x142812702: mov r15, qword ptr [rbp - 0x48]
    r15 = v6618;

    // 0x14281270a: add r14, rdi
    r14 = v7604;

    // 0x14281270d: mov rdi, rbx
    rdi = v7434;

    // 0x142812710: add rdi, rcx
    rdi = t123;

    // 0x142812713: add rdi, r14
    rdi = v7640;

    // 0x142812716: mov rdx, r9
    rdx = v7511;

    // 0x142812719: sub rdx, r14
    rdx = v7656;

    // 0x14281271c: add r14, rcx
    r14 = v7503;

    // 0x14281271f: mov rcx, rdx
    rcx = v7658;

    // 0x142812722: mov r9, qword ptr [rbp - 0x28]
    r9 = v6725;

    // 0x14281272a: add rdi, rcx
    rdi = v7648;

    // 0x14281272d: add r14, rcx
    r14 = v7666;

    // 0x142812730: sub rdx, rcx
    rdx = v7658;

    // 0x142812733: neg r14
    r14 = t124;

    // 0x142812736: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7070;

    // 0x14281273e: add rdi, r14
    rdi = v7682;

    // 0x142812741: sub rdx, r14
    rdx = v7698;

    // 0x142812748: add rdx, rdi
    rdx = v7720;

    // 0x14281274b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x142812756: mov rcx, qword ptr [rbp - 8]
    rcx = v6350;

    // 0x14281275a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6794;

    // 0x14281275e: sub rdx, rcx
    rdx = t125;

    // 0x14281276b: add rdi, rdx
    rdi = t126;

    // 0x142812779: mov r14, r9
    r14 = v7676;

    // 0x14281277f: sub r12, rdi
    r12 = v7811;

    // 0x14281278f: mov rdx, rcx
    rdx = v7829;

    // 0x142812792: sub rax, r10
    rax = v7571;

    // 0x14281279f: add rcx, rax
    rcx = t127;

    // 0x1428127a2: mov r9, r15
    r9 = v7624;

    // 0x1428127ad: sub rax, rcx
    rax = v7839;

    // 0x1428127ba: add rcx, rax
    rcx = t128;

    // 0x1428127c8: sub rax, rcx
    rax = v7874;

    // 0x1428127d5: add r15, rax
    r15 = t129;

    // 0x1428127dc: sub rax, r15
    rax = v7907;

    // 0x1428127e9: add rdi, rax
    rdi = t130;

    // 0x1428127ff: or r11, rbx
    r11 = v7714;

    // 0x142812802: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2992;

    // 0x142812809: mov rax, qword ptr [rbp - 0xb8]
    rax = v5545;

    // 0x142812810: sub rax, rdi
    rax = t131;

    // 0x14281281d: add rax, rcx
    rax = t132;

    // 0x142812820: mov rbx, r8
    rbx = v7530;

    // 0x142812827: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3069;

    // 0x14281282e: mov r12, rdx
    r12 = v8012;

    // 0x142812831: sub r12, rbx
    r12 = v8014;

    // 0x142812838: sub rax, rbx
    rax = v7998;

    // 0x14281283b: sub rax, r12
    rax = v8028;

    // 0x14281283e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3307;

    // 0x142812845: add rbx, rcx
    rbx = v8044;

    // 0x142812848: add rbx, r12
    rbx = v8024;

    // 0x14281284b: mov r14, qword ptr [rbp - 0x40]
    r14 = v5170;

    // 0x14281284f: mov r13, qword ptr [rbp - 0x38]
    r13 = v7413;

    // 0x142812853: sub r14, r13
    r14 = t133;

    // 0x142812856: mov r10, qword ptr [rbp - 0x30]
    r10 = v7556;

    // 0x14281285a: sub r14, r10
    r14 = v8066;

    // 0x142812865: add r14, r10
    r14 = v8074;

    // 0x142812868: mov r10, qword ptr [rbp - 0x68]
    r10 = v7537;

    // 0x14281286c: sub r10, r14
    r10 = v8107;

    // 0x14281286f: mov r12, qword ptr [rbp - 0x28]
    r12 = v6725;

    // 0x142812877: or r12, r11
    r12 = v7977;

    // 0x14281287e: add rbx, rax
    rbx = v8130;

    // 0x142812881: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x142812889: mov rax, qword ptr [rbp - 0xc0]
    rax = v5571;

    // 0x142812890: sub rax, rdi
    rax = t134;

    // 0x14281289d: add rax, rdi
    rax = t135;

    // 0x1428128a0: mov rbx, r8
    rbx = v7530;

    // 0x1428128a7: mov rdi, rdx
    rdi = v8012;

    // 0x1428128aa: sub rdi, rbx
    rdi = v8181;

    // 0x1428128ad: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6618;

    // 0x1428128b5: sub rax, rbx
    rax = v8167;

    // 0x1428128b8: sub rax, rdi
    rax = v8197;

    // 0x1428128bb: add rbx, rcx
    rbx = v8044;

    // 0x1428128be: add rbx, rdi
    rbx = v8193;

    // 0x1428128c5: add rbx, rax
    rbx = v8229;

    // 0x1428128cf: mov rax, qword ptr [rbp - 0x10]
    rax = v4193;

    // 0x1428128d3: add rax, r13
    rax = t136;

    // 0x1428128d6: add rax, r14
    rax = v8254;

    // 0x1428128d9: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5827;

    // 0x1428128e0: sub rdi, r13
    rdi = t137;

    // 0x1428128e3: sub rdi, qword ptr [rbp - 0x30]
    rdi = v8272;

    // 0x1428128e7: sub rdi, qword ptr [rbp - 0x40]
    rdi = v8280;

    // 0x1428128eb: add rax, r10
    rax = v8262;

    // 0x1428128ee: sub rdi, r10
    rdi = v8288;

    // 0x1428128f5: add rdi, rax
    rdi = v8296;

    // 0x1428128ff: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5584;

    // 0x142812906: sub rdi, qword ptr [rbp - 0xe8]
    rdi = t138;

    // 0x142812917: add rdi, rax
    rdi = t139;

    // 0x14281291e: mov rax, qword ptr [rbp - 0xf0]
    rax = v3069;

    // 0x142812925: sub rax, r8
    rax = v8359;

    // 0x14281292c: sub rdi, r8
    rdi = v8347;

    // 0x14281292f: sub rdi, rax
    rdi = v8373;

    // 0x142812936: add r8, rcx
    r8 = v8044;

    // 0x142812939: add r8, rax
    r8 = v8369;

    // 0x14281293c: add r8, rdi
    r8 = v8389;

    // 0x142812946: mov rax, qword ptr [rbp - 8]
    rax = v6350;

    // 0x14281294e: add rax, qword ptr [rbp - 0xd0]
    rax = v8430;

    // 0x142812955: mov rcx, rax
    rcx = v8438;

    // 0x142812965: add rax, qword ptr [rbp - 0x18]
    rax = v8450;

    // 0x142812970: add rsi, qword ptr [rbp - 0x100]
    rsi = t140;

    // 0x142812977: add rsi, qword ptr [rbp - 0xd8]
    rsi = v8477;

    // 0x14281297e: add rsi, qword ptr [rbp - 0x20]
    rsi = v8485;

    // 0x142812982: add rsi, qword ptr [rbp - 0xa8]
    rsi = v8493;

    // 0x142812989: add rsi, r15
    rsi = v8501;

    // 0x14281298c: add rsi, qword ptr [rbp - 0xa0]
    rsi = v8509;

    // 0x14281299d: add rax, rsi
    rax = t141;

    // 0x1428129a0: add rax, qword ptr [rbp - 0x60]
    rax = t142;

    // 0x1428129a4: mov r12, r9
    r12 = v8142;

    // 0x1428129ae: pop rbp
    rbp = v2057;

    // 0x1403e97c8: mov rsp, r12
    rsp = v8543;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7740;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8134;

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
    r9 = v8233;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8316;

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
    rdx = v8409;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e97d8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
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
    *(uint8_t*)0x7fff001fee77 = t150;
    *(uint8_t*)0x7fff001fee76 = t151;
    *(uint8_t*)0x7fff001fee75 = t152;
    *(uint8_t*)0x7fff001fee74 = t153;
    *(uint8_t*)0x7fff001fee73 = t154;
    *(uint8_t*)0x7fff001fee72 = t155;
    *(uint8_t*)0x7fff001fee71 = t156;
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
    *(uint8_t*)0x7fff001fee97 = t157;
    *(uint8_t*)0x7fff001fee96 = t158;
    *(uint8_t*)0x7fff001fee95 = t159;
    *(uint8_t*)0x7fff001fee94 = t160;
    *(uint8_t*)0x7fff001fee93 = t161;
    *(uint8_t*)0x7fff001fee92 = t162;
    *(uint8_t*)0x7fff001fee91 = t163;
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
    *(uint8_t*)0x7fff001feecf = t164;
    *(uint8_t*)0x7fff001feece = t165;
    *(uint8_t*)0x7fff001feecd = t166;
    *(uint8_t*)0x7fff001feecc = t167;
    *(uint8_t*)0x7fff001feecb = t168;
    *(uint8_t*)0x7fff001feeca = t169;
    *(uint8_t*)0x7fff001feec9 = t170;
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
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001fef2f = t178;
    *(uint8_t*)0x7fff001fef2e = t179;
    *(uint8_t*)0x7fff001fef2d = t180;
    *(uint8_t*)0x7fff001fef2c = t181;
    *(uint8_t*)0x7fff001fef2b = t182;
    *(uint8_t*)0x7fff001fef2a = t183;
    *(uint8_t*)0x7fff001fef29 = t184;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t185;
    *(uint8_t*)0x7fff001fef3e = t186;
    *(uint8_t*)0x7fff001fef3d = t187;
    *(uint8_t*)0x7fff001fef3c = t188;
    *(uint8_t*)0x7fff001fef3b = t189;
    *(uint8_t*)0x7fff001fef3a = t190;
    *(uint8_t*)0x7fff001fef39 = t191;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t192;
    *(uint8_t*)0x7fff001fef46 = t193;
    *(uint8_t*)0x7fff001fef45 = t194;
    *(uint8_t*)0x7fff001fef44 = t195;
    *(uint8_t*)0x7fff001fef43 = t196;
    *(uint8_t*)0x7fff001fef42 = t197;
    *(uint8_t*)0x7fff001fef41 = t198;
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
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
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
    *(uint8_t*)0x7fff001fef97 = t206;
    *(uint8_t*)0x7fff001fef96 = t207;
    *(uint8_t*)0x7fff001fef95 = t208;
    *(uint8_t*)0x7fff001fef94 = t209;
    *(uint8_t*)0x7fff001fef93 = t210;
    *(uint8_t*)0x7fff001fef92 = t211;
    *(uint8_t*)0x7fff001fef91 = t212;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t213;
    *(uint8_t*)0x7fff001fef9e = t214;
    *(uint8_t*)0x7fff001fef9d = t215;
    *(uint8_t*)0x7fff001fef9c = t216;
    *(uint8_t*)0x7fff001fef9b = t217;
    *(uint8_t*)0x7fff001fef9a = t218;
    *(uint8_t*)0x7fff001fef99 = t219;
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
    *(uint8_t*)0x7fff001fefb7 = t220;
    *(uint8_t*)0x7fff001fefb6 = t221;
    *(uint8_t*)0x7fff001fefb5 = t222;
    *(uint8_t*)0x7fff001fefb4 = t223;
    *(uint8_t*)0x7fff001fefb3 = t224;
    *(uint8_t*)0x7fff001fefb2 = t225;
    *(uint8_t*)0x7fff001fefb1 = t226;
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

    // 0x140491b69: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b6fa6d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b6fa7e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142811863: push rbp
    *(uint8_t*)0x7fff001fee37 = t199;
    *(uint8_t*)0x7fff001fee36 = t200;
    *(uint8_t*)0x7fff001fee35 = t201;
    *(uint8_t*)0x7fff001fee34 = t202;
    *(uint8_t*)0x7fff001fee33 = t203;
    *(uint8_t*)0x7fff001fee32 = t204;
    *(uint8_t*)0x7fff001fee31 = t205;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142811876: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142811882: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142811890: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x53365530cff3c81d;

    // 0x1428118a6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x53365530cff3c81e;

    // 0x1428118ac: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2849;

    // 0x1428118e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe5e59638ecedb24a;

    // 0x14281192b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc7cf2464732aba84;

    // 0x14281194f: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xf5;
    *(uint8_t*)0x7fff001fed4e = 0x99;
    *(uint8_t*)0x7fff001fed4d = 0x68;
    *(uint8_t*)0x7fff001fed4c = 0xdb;
    *(uint8_t*)0x7fff001fed4b = 0xe8;
    *(uint8_t*)0x7fff001fed4a = 0xcd;
    *(uint8_t*)0x7fff001fed49 = 0x9b;
    *(uint64_t*)0x7fff001fed48 = v2992;

    // 0x142811988: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x91;
    *(uint8_t*)0x7fff001fed46 = 0x1;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0xad;
    *(uint8_t*)0x7fff001fed43 = 0xc9;
    *(uint8_t*)0x7fff001fed42 = 0xab;
    *(uint8_t*)0x7fff001fed41 = 0xae;
    *(uint64_t*)0x7fff001fed40 = v3069;

    // 0x1428119df: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t227;
    *(uint8_t*)0x7fff001fee16 = t228;
    *(uint8_t*)0x7fff001fee15 = t229;
    *(uint8_t*)0x7fff001fee14 = t230;
    *(uint8_t*)0x7fff001fee13 = t231;
    *(uint8_t*)0x7fff001fee12 = t232;
    *(uint8_t*)0x7fff001fee11 = t233;
    *(uint64_t*)0x7fff001fee10 = v2922;

    // 0x142811a05: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t234;
    *(uint8_t*)0x7fff001fedee = t235;
    *(uint8_t*)0x7fff001feded = t236;
    *(uint8_t*)0x7fff001fedec = t237;
    *(uint8_t*)0x7fff001fedeb = t238;
    *(uint8_t*)0x7fff001fedea = t239;
    *(uint8_t*)0x7fff001fede9 = t240;
    *(uint64_t*)0x7fff001fede8 = v3095;

    // 0x142811a21: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3257;

    // 0x142811a2f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3284;

    // 0x142811a47: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3307;

    // 0x142811a51: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v3326;

    // 0x142811a97: cmp r9, rcx
    *(bytes<0>*)<sym> = t241;

    // 0x142811aa2: and ecx, edi
    *(bytes<0>*)<sym> = t242;

    // 0x142811aa7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t243;
    *(uint8_t*)0x7fff001fee06 = t244;
    *(uint8_t*)0x7fff001fee05 = t245;
    *(uint8_t*)0x7fff001fee04 = t246;
    *(uint8_t*)0x7fff001fee03 = t247;
    *(uint8_t*)0x7fff001fee02 = t248;
    *(uint8_t*)0x7fff001fee01 = t249;
    *(uint64_t*)0x7fff001fee00 = v3432;

    // 0x142811af3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3299;

    // 0x142811b1b: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x142811b7e: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2988;

    // 0x142811b89: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3703;

    // 0x142811bd2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t250;
    *(uint8_t*)0x7fff001fed36 = t251;
    *(uint8_t*)0x7fff001fed35 = t252;
    *(uint8_t*)0x7fff001fed34 = t253;
    *(uint8_t*)0x7fff001fed33 = t254;
    *(uint8_t*)0x7fff001fed32 = t255;
    *(uint8_t*)0x7fff001fed31 = t256;
    *(uint64_t*)0x7fff001fed30 = v3764;

    // 0x142811be3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3785;

    // 0x142811c0e: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3830;

    // 0x142811c64: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811c6a: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x2be578;

    // 0x142811ca9: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811cb8: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811cc2: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1b5918;

    // 0x142811ce3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x8c;
    *(uint8_t*)0x7fff001fee26 = 0x6;
    *(uint8_t*)0x7fff001fee25 = 0x26;
    *(uint8_t*)0x7fff001fee24 = 0xd6;
    *(uint8_t*)0x7fff001fee23 = 0x46;
    *(uint8_t*)0x7fff001fee22 = 0x2b;
    *(uint8_t*)0x7fff001fee21 = 0xe5;
    *(uint64_t*)0x7fff001fee20 = v4193;

    // 0x142811cef: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3724;

    // 0x142811cf9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4228;

    // 0x142811d19: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4273;

    // 0x142811d2a: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4253;

    // 0x142811d83: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142811d93: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811d9a: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xd2424a;

    // 0x142811dca: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4553;

    // 0x142811ddd: mov dword ptr [rbp - 0xc8], r14d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142811e01: cmp qword ptr [rbp - 0xb8], r12
    *(bytes<0>*)<sym> = v4273;

    // 0x142811e0c: cmp r8, r12
    *(bytes<0>*)<sym> = v4339;

    // 0x142811e2d: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811e3c: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811e51: cmp esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x2eaa3c7;

    // 0x142811ec2: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4916;

    // 0x142811f1b: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811f24: cmp rsi, rdx
    *(bytes<0>*)<sym> = v5020;

    // 0x142811f76: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v5170;

    // 0x142811f7a: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4937;

    // 0x142811f8d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5214;

    // 0x142811fd0: mov dword ptr [rbp - 0xdc], r8d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x142811fe4: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142811feb: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x54e926;

    // 0x142812035: cmp r13, r9
    *(bytes<0>*)<sym> = v5120;

    // 0x142812043: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xb9;
    *(uint8_t*)0x7fff001fedde = 0x32;
    *(uint8_t*)0x7fff001feddd = 0x9f;
    *(uint8_t*)0x7fff001feddc = 0x15;
    *(uint8_t*)0x7fff001feddb = 0x72;
    *(uint8_t*)0x7fff001fedda = 0x83;
    *(uint8_t*)0x7fff001fedd9 = 0x1;
    *(uint64_t*)0x7fff001fedd8 = v5519;

    // 0x14281204b: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t257;
    *(uint8_t*)0x7fff001fed8e = t258;
    *(uint8_t*)0x7fff001fed8d = t259;
    *(uint8_t*)0x7fff001fed8c = t260;
    *(uint8_t*)0x7fff001fed8b = t261;
    *(uint8_t*)0x7fff001fed8a = t262;
    *(uint8_t*)0x7fff001fed89 = t263;
    *(uint64_t*)0x7fff001fed88 = v5532;

    // 0x142812056: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t264;
    *(uint8_t*)0x7fff001fed7e = t265;
    *(uint8_t*)0x7fff001fed7d = t266;
    *(uint8_t*)0x7fff001fed7c = t267;
    *(uint8_t*)0x7fff001fed7b = t268;
    *(uint8_t*)0x7fff001fed7a = t269;
    *(uint8_t*)0x7fff001fed79 = t270;
    *(uint64_t*)0x7fff001fed78 = v5545;

    // 0x142812064: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t271;
    *(uint8_t*)0x7fff001fed96 = t272;
    *(uint8_t*)0x7fff001fed95 = t273;
    *(uint8_t*)0x7fff001fed94 = t274;
    *(uint8_t*)0x7fff001fed93 = t275;
    *(uint8_t*)0x7fff001fed92 = t276;
    *(uint8_t*)0x7fff001fed91 = t277;
    *(uint64_t*)0x7fff001fed90 = v5558;

    // 0x142812072: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t278;
    *(uint8_t*)0x7fff001fed76 = t279;
    *(uint8_t*)0x7fff001fed75 = t280;
    *(uint8_t*)0x7fff001fed74 = t281;
    *(uint8_t*)0x7fff001fed73 = t282;
    *(uint8_t*)0x7fff001fed72 = t283;
    *(uint8_t*)0x7fff001fed71 = t284;
    *(uint64_t*)0x7fff001fed70 = v5571;

    // 0x142812080: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t285;
    *(uint8_t*)0x7fff001fed6e = t286;
    *(uint8_t*)0x7fff001fed6d = t287;
    *(uint8_t*)0x7fff001fed6c = t288;
    *(uint8_t*)0x7fff001fed6b = t289;
    *(uint8_t*)0x7fff001fed6a = t290;
    *(uint8_t*)0x7fff001fed69 = t291;
    *(uint64_t*)0x7fff001fed68 = v5584;

    // 0x142812099: mov qword ptr [r13 + rcx], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5601;

    // 0x14281209e: cmp r10, r9
    *(bytes<0>*)<sym> = v5240;

    // 0x1428120d3: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428120e2: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428120f2: cmp r11d, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = 0x49f7a2;

    // 0x14281212e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xa7;
    *(uint8_t*)0x7fff001fed86 = 0x35;
    *(uint8_t*)0x7fff001fed85 = 0x23;
    *(uint8_t*)0x7fff001fed84 = 0x21;
    *(uint8_t*)0x7fff001fed83 = 0x5c;
    *(uint8_t*)0x7fff001fed82 = 0x29;
    *(uint8_t*)0x7fff001fed81 = 0x3;
    *(uint64_t*)0x7fff001fed80 = v5827;

    // 0x142812171: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x13;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0x55;
    *(uint8_t*)0x7fff001fedac = 0x1e;
    *(uint8_t*)0x7fff001fedab = 0x38;
    *(uint8_t*)0x7fff001fedaa = 0xd2;
    *(uint8_t*)0x7fff001feda9 = 0x42;
    *(uint64_t*)0x7fff001feda8 = v5910;

    // 0x142812246: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6152;

    // 0x1428122a2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d4454c49ec2f4dd;

    // 0x1428122d7: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6321;

    // 0x1428122e5: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x4e;
    *(uint8_t*)0x7fff001fee2e = 0x2f;
    *(uint8_t*)0x7fff001fee2d = 0xc6;
    *(uint8_t*)0x7fff001fee2c = 0x68;
    *(uint8_t*)0x7fff001fee2b = 0xb1;
    *(uint8_t*)0x7fff001fee2a = 0x3e;
    *(uint8_t*)0x7fff001fee29 = 0x71;
    *(uint64_t*)0x7fff001fee28 = v6350;

    // 0x1428123cb: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6618;

    // 0x142812415: cmp r11, rcx
    *(bytes<0>*)<sym> = t292;

    // 0x142812428: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6725;

    // 0x14281245b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t293;
    *(uint8_t*)0x7fff001fee16 = t294;
    *(uint8_t*)0x7fff001fee15 = t295;
    *(uint8_t*)0x7fff001fee14 = t296;
    *(uint8_t*)0x7fff001fee13 = t297;
    *(uint8_t*)0x7fff001fee12 = t298;
    *(uint8_t*)0x7fff001fee11 = t299;
    *(uint64_t*)0x7fff001fee10 = v6794;

    // 0x142812465: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t300;
    *(uint8_t*)0x7fff001fedbe = t301;
    *(uint8_t*)0x7fff001fedbd = t302;
    *(uint8_t*)0x7fff001fedbc = t303;
    *(uint8_t*)0x7fff001fedbb = t304;
    *(uint8_t*)0x7fff001fedba = t305;
    *(uint8_t*)0x7fff001fedb9 = t306;
    *(uint64_t*)0x7fff001fedb8 = v6408;

    // 0x14281246f: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6631;

    // 0x142812540: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7070;

    // 0x14281259f: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v7160;

    // 0x1428125bd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x55ea84f73c9f5197;

    // 0x142812635: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t307;
    *(uint8_t*)0x7fff001fedd6 = t308;
    *(uint8_t*)0x7fff001fedd5 = t309;
    *(uint8_t*)0x7fff001fedd4 = t310;
    *(uint8_t*)0x7fff001fedd3 = t311;
    *(uint8_t*)0x7fff001fedd2 = t312;
    *(uint8_t*)0x7fff001fedd1 = t313;
    *(uint64_t*)0x7fff001fedd0 = v7358;

    // 0x142812663: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t314;
    *(uint8_t*)0x7fff001fedfe = t315;
    *(uint8_t*)0x7fff001fedfd = t316;
    *(uint8_t*)0x7fff001fedfc = t317;
    *(uint8_t*)0x7fff001fedfb = t318;
    *(uint8_t*)0x7fff001fedfa = t319;
    *(uint8_t*)0x7fff001fedf9 = t320;
    *(uint64_t*)0x7fff001fedf8 = v7413;

    // 0x1428126d1: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t321;
    *(uint8_t*)0x7fff001fedce = t322;
    *(uint8_t*)0x7fff001fedcd = t323;
    *(uint8_t*)0x7fff001fedcc = t324;
    *(uint8_t*)0x7fff001fedcb = t325;
    *(uint8_t*)0x7fff001fedca = t326;
    *(uint8_t*)0x7fff001fedc9 = t327;
    *(uint64_t*)0x7fff001fedc8 = v7537;

    // 0x1428126d9: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7556;

    // 0x1428126f1: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7589;

    // 0x14281274f: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t328;
    *(uint8_t*)0x7fff001fee46 = t329;
    *(uint8_t*)0x7fff001fee45 = t330;
    *(uint8_t*)0x7fff001fee44 = t331;
    *(uint8_t*)0x7fff001fee43 = t332;
    *(uint8_t*)0x7fff001fee42 = t333;
    *(uint8_t*)0x7fff001fee41 = t334;
    *(uint64_t*)0x7fff001fee40 = v7366;

    // 0x142812752: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
    *(uint64_t*)0x7fff001fee48 = v7740;

    // 0x142812772: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7794;

    // 0x1428127a9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7859;

    // 0x1428127c1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7892;

    // 0x1428127f0: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7947;

    // 0x1428127f8: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7962;

    // 0x142812861: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8084;

    // 0x142812885: mov qword ptr [r9 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8134;

    // 0x1428128c8: mov qword ptr [r9 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8233;

    // 0x1428128f8: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t342;
    *(uint8_t*)0x7fff001fef36 = t343;
    *(uint8_t*)0x7fff001fef35 = t344;
    *(uint8_t*)0x7fff001fef34 = t345;
    *(uint8_t*)0x7fff001fef33 = t346;
    *(uint8_t*)0x7fff001fef32 = t347;
    *(uint8_t*)0x7fff001fef31 = t348;
    *(uint64_t*)0x7fff001fef30 = v8316;

    // 0x14281293f: mov qword ptr [r9 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8409;

    // 0x142812969: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x2f;
    *(uint8_t*)0x7fff001fefde = 0xcd;
    *(uint8_t*)0x7fff001fefdd = 0xe2;
    *(uint8_t*)0x7fff001fefdc = 0xfa;
    *(uint8_t*)0x7fff001fefdb = 0xe4;
    *(uint8_t*)0x7fff001fefda = 0x6b;
    *(uint8_t*)0x7fff001fefd9 = 0xa;
    *(uint64_t*)0x7fff001fefd8 = v8458;

    // 0x1403e97cb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1403e97d0;

    // 0x1403e97d8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1403e97dc;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t349;
    *(uint8_t*)0x13d7551e38d2424a = t349;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t350;
    *(uint8_t*)0x13d7551e38d2424a = t350;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t351;
    *(uint8_t*)0x13d7551e38d2424a = t351;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t352;
    *(uint8_t*)0x13d7551e38d2424a = t352;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t353;
    *(uint8_t*)0x13d7551e38d2424a = t353;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t354;
    *(uint8_t*)0x13d7551e38d2424a = t354;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t355;
    *(uint8_t*)0x13d7551e38d2424a = t355;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t356;
    *(uint8_t*)0x13d7551e38d2424a = t356;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t357;
    *(uint8_t*)0x13d7551e38d2424a = t357;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t358;
    *(uint8_t*)0x13d7551e38d2424a = t358;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t359;
    *(uint8_t*)0x13d7551e38d2424a = t359;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t360;
    *(uint8_t*)0x13d7551e38d2424a = t360;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t361;
    *(uint8_t*)0x13d7551e38d2424a = t361;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t362;
    *(uint8_t*)0x13d7551e38d2424a = t362;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t363;
    *(uint8_t*)0x13d7551e38d2424a = t363;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t364;
    *(uint8_t*)0x13d7551e38d2424a = t364;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t365;
    *(uint8_t*)0x13d7551e38d2424a = t365;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t366;
    *(uint8_t*)0x13d7551e38d2424a = t366;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t367;
    *(uint8_t*)0x13d7551e38d2424a = t367;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t368;
    *(uint8_t*)0x13d7551e38d2424a = t368;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t369;
    *(uint8_t*)0x13d7551e38d2424a = t369;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t370;
    *(uint8_t*)0x13d7551e38d2424a = t370;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t371;
    *(uint8_t*)0x13d7551e38d2424a = t371;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t372;
    *(uint8_t*)0x13d7551e38d2424a = t372;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t373;
    *(uint8_t*)0x13d7551e38d2424a = t373;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t374;
    *(uint8_t*)0x13d7551e38d2424a = t374;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t375;
    *(uint8_t*)0x13d7551e38d2424a = t375;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t376;
    *(uint8_t*)0x13d7551e38d2424a = t376;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t377;
    *(uint8_t*)0x13d7551e38d2424a = t377;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t378;
    *(uint8_t*)0x13d7551e38d2424a = t378;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t379;
    *(uint8_t*)0x13d7551e38d2424a = t379;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t380;
    *(uint8_t*)0x13d7551e38d2424a = t380;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t381;
    *(uint8_t*)0x13d7551e38d2424a = t381;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t382;
    *(uint8_t*)0x13d7551e38d2424a = t382;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t383;
    *(uint8_t*)0x13d7551e38d2424a = t383;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t384;
    *(uint8_t*)0x13d7551e38d2424a = t384;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t385;
    *(uint8_t*)0x13d7551e38d2424a = t385;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t386;
    *(uint8_t*)0x13d7551e38d2424a = t386;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t387;
    *(uint8_t*)0x13d7551e38d2424a = t387;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t388;
    *(uint8_t*)0x13d7551e38d2424a = t388;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t389;
    *(uint8_t*)0x13d7551e38d2424a = t389;

    // 0x13d7551e38d2429c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t390;
    *(uint8_t*)0x13d7551e38d2424a = t390;

    // 0x13d7551e38d2429e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t391;
    *(uint8_t*)0x13d7551e38d2424a = t391;
```
