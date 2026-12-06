# Devirtualized pseudocode — chain driver_1403ada19

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ada19` |
| seed | `0xb61f147a58c2ddb5` |
| insns_emulated | `3400` |
| expected_insns | `911` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff548438909b2cd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 859 |
| raw mem_writes | 5959 |
| stmts after lifting | 2048 |
| constant-only writes before fold | 1262 |
| constant-only writes after fold  | 1262 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 706 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.82 |

## Final register state (meta.final_regs)

```
   rax = 0xff5484389099fd7
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xff548438909b2cf
```

## CSE common sub-expressions

```
    t1 = (v4133 + v2057)
    t2 = (v5634 ^ v5630)
    t3 = (v5636 * v5630)
    t4 = (v5647 >> 0x3c)
    t5 = (v5656 >> 0x20)
    t6 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
    t7 = (v5665 ^ v5643)
    t8 = (v5681 ^ v5679)
    t9 = (v5683 * v5679)
   t10 = (v5694 >> 0x3c)
   t11 = (v5703 >> 0x20)
   t12 = (v5705 >> (zext<64>(extract<7:0>(v5696)) & 0x3f))
   t13 = (v5672 * v5630)
   t14 = (v5712 ^ v5690)
   t15 = (v5723 * v5679)
   t16 = (v5719 ^ v5730)
   t17 = (v5743 ^ v5741)
   t18 = (v5745 * v5741)
   t19 = (v5756 >> 0x3c)
   t20 = (v5765 >> 0x20)
   t21 = (v5767 >> (zext<64>(extract<7:0>(v5758)) & 0x3f))
   t22 = (v5781 ^ v5734)
   t23 = (v5774 ^ v5752)
   t24 = (v5790 * v5741)
   t25 = (v5797 ^ v5730)
   t26 = (v5808 ^ v5801)
   t27 = (v5810 | v5783)
   t28 = concat(0x4811b7d02d7148, ((v5885 == 1) ? 0x1 : 0x0))
   t29 = concat(0x4811b7d02d7148, (((v5885 == 1) ? 0x1 : 0x0) & 0x1))
   t30 = (v5898 ^ v5896)
   t31 = (v5900 * v5896)
   t32 = (v5911 >> 0x3c)
   t33 = (v5920 >> 0x20)
   t34 = (v5922 >> (zext<64>(extract<7:0>(v5913)) & 0x3f))
   t35 = (v5929 ^ v5907)
   t36 = (v5936 * v5896)
   t37 = (v5943 ^ v5730)
   t38 = concat(0x0, ((v5969 == 1) ? 0x1 : 0x0))
   t39 = (v5632 ^ v5992)
   t40 = (v5994 * v5992)
   t41 = (v6005 >> 0x3c)
   t42 = (v6014 >> 0x20)
   t43 = (v6016 >> (zext<64>(extract<7:0>(v6007)) & 0x3f))
   t44 = zext<?>(v6031)
   t45 = zext<?>(v6034)
   t46 = (v6023 ^ v6001)
   t47 = (v6053 * v5992)
   t48 = (v6060 ^ v5730)
   t49 = (v6115 + v6064)
   t50 = (v6064 - v5164)
   t51 = (v6156 - v5489)
   t52 = (v6172 - v5876)
   t53 = (v6188 + v6180)
   t54 = (v6190 * v6035)
   t55 = (v6216 + v6224)
   t56 = (v6249 - v6247)
   t57 = concat(extract<63:8>(v6228), 0x0)
   t58 = concat(extract<63:8>(v6228), 0xae)
   t59 = (v6317 - v6296)
   t60 = (v6331 - v6296)
   t61 = (v6296 + v6327)
   t62 = (v6333 - v6327)
   t63 = (v6294 - v6357)
   t64 = (v6341 + v6375)
   t65 = (v6365 - v6375)
   t66 = (v6387 * v6395)
   t67 = (v6397 + v6379)
   t68 = (v6434 * v6395)
   t69 = (v6438 + v6432)
   t70 = (v6506 * v6442)
   t71 = (v6514 + v6498)
   t72 = (v6560 * v6553)
   t73 = (v6566 * v6553)
   t74 = (v6617 - v6619)
   t75 = (v6635 - v6619)
   t76 = (v6642 - v6629)
   t77 = (v6658 + v6650)
   t78 = (v6629 + v6619)
   t79 = (v6621 - v6629)
   t80 = (v6668 + v6678)
   t81 = (v6670 - v6678)
   t82 = (v6690 * v6442)
   t83 = (v6700 + v6682)
   t84 = (v6767 + v6759)
   t85 = (v6769 * v6698)
   t86 = (v6795 + v6803)
   t87 = (v6817 + v4142)
   t88 = (v7382 * v6807)
   t89 = (v7434 + v7390)
   t90 = (v7450 + v7442)
   t91 = (v7452 + v7068)
   t92 = extract<63:56>(v2048)
   t93 = extract<55:48>(v2048)
   t94 = extract<47:40>(v2048)
   t95 = extract<39:32>(v2048)
   t96 = extract<31:24>(v2048)
   t97 = extract<23:16>(v2048)
   t98 = extract<15:8>(v2048)
   t99 = extract<63:56>(v2050)
  t100 = extract<55:48>(v2050)
  t101 = extract<47:40>(v2050)
  t102 = extract<39:32>(v2050)
  t103 = extract<31:24>(v2050)
  t104 = extract<23:16>(v2050)
  t105 = extract<15:8>(v2050)
  t106 = extract<63:56>(v2054)
  t107 = extract<55:48>(v2054)
  t108 = extract<47:40>(v2054)
  t109 = extract<39:32>(v2054)
  t110 = extract<31:24>(v2054)
  t111 = extract<23:16>(v2054)
  t112 = extract<15:8>(v2054)
  t113 = extract<63:56>(v2058)
  t114 = extract<55:48>(v2058)
  t115 = extract<47:40>(v2058)
  t116 = extract<39:32>(v2058)
  t117 = extract<31:24>(v2058)
  t118 = extract<23:16>(v2058)
  t119 = extract<15:8>(v2058)
  t120 = extract<63:56>(v2056)
  t121 = extract<55:48>(v2056)
  t122 = extract<47:40>(v2056)
  t123 = extract<39:32>(v2056)
  t124 = extract<31:24>(v2056)
  t125 = extract<23:16>(v2056)
  t126 = extract<15:8>(v2056)
  t127 = extract<63:56>(v2051)
  t128 = extract<55:48>(v2051)
  t129 = extract<47:40>(v2051)
  t130 = extract<39:32>(v2051)
  t131 = extract<31:24>(v2051)
  t132 = extract<23:16>(v2051)
  t133 = extract<15:8>(v2051)
  t134 = extract<63:56>(v2053)
  t135 = extract<55:48>(v2053)
  t136 = extract<47:40>(v2053)
  t137 = extract<39:32>(v2053)
  t138 = extract<31:24>(v2053)
  t139 = extract<23:16>(v2053)
  t140 = extract<15:8>(v2053)
  t141 = extract<63:56>(v2055)
  t142 = extract<55:48>(v2055)
  t143 = extract<47:40>(v2055)
  t144 = extract<39:32>(v2055)
  t145 = extract<31:24>(v2055)
  t146 = extract<23:16>(v2055)
  t147 = extract<15:8>(v2055)
  t148 = extract<63:56>(v2057)
  t149 = extract<55:48>(v2057)
  t150 = extract<47:40>(v2057)
  t151 = extract<39:32>(v2057)
  t152 = extract<31:24>(v2057)
  t153 = extract<23:16>(v2057)
  t154 = extract<15:8>(v2057)
  t155 = extract<63:56>(v2403)
  t156 = extract<55:48>(v2403)
  t157 = extract<47:40>(v2403)
  t158 = extract<39:32>(v2403)
  t159 = extract<31:24>(v2403)
  t160 = extract<23:16>(v2403)
  t161 = extract<15:8>(v2403)
  t162 = extract<63:56>(v2059)
  t163 = extract<55:48>(v2059)
  t164 = extract<47:40>(v2059)
  t165 = extract<39:32>(v2059)
  t166 = extract<31:24>(v2059)
  t167 = extract<23:16>(v2059)
  t168 = extract<15:8>(v2059)
  t169 = extract<63:56>(v2049)
  t170 = extract<55:48>(v2049)
  t171 = extract<47:40>(v2049)
  t172 = extract<39:32>(v2049)
  t173 = extract<31:24>(v2049)
  t174 = extract<23:16>(v2049)
  t175 = extract<15:8>(v2049)
  t176 = extract<63:56>(v4142)
  t177 = extract<55:48>(v4142)
  t178 = extract<47:40>(v4142)
  t179 = extract<39:32>(v4142)
  t180 = extract<31:24>(v4142)
  t181 = extract<23:16>(v4142)
  t182 = extract<15:8>(v4142)
  t183 = extract<63:56>(v4174)
  t184 = extract<55:48>(v4174)
  t185 = extract<47:40>(v4174)
  t186 = extract<39:32>(v4174)
  t187 = extract<31:24>(v4174)
  t188 = extract<23:16>(v4174)
  t189 = extract<15:8>(v4174)
  t190 = extract<63:56>(v4189)
  t191 = extract<55:48>(v4189)
  t192 = extract<47:40>(v4189)
  t193 = extract<39:32>(v4189)
  t194 = extract<31:24>(v4189)
  t195 = extract<23:16>(v4189)
  t196 = extract<15:8>(v4189)
  t197 = extract<63:56>(v4202)
  t198 = extract<55:48>(v4202)
  t199 = extract<47:40>(v4202)
  t200 = extract<39:32>(v4202)
  t201 = extract<31:24>(v4202)
  t202 = extract<23:16>(v4202)
  t203 = extract<15:8>(v4202)
  t204 = extract<63:56>(v4215)
  t205 = extract<55:48>(v4215)
  t206 = extract<47:40>(v4215)
  t207 = extract<39:32>(v4215)
  t208 = extract<31:24>(v4215)
  t209 = extract<23:16>(v4215)
  t210 = extract<15:8>(v4215)
  t211 = extract<63:56>(v4228)
  t212 = extract<55:48>(v4228)
  t213 = extract<47:40>(v4228)
  t214 = extract<39:32>(v4228)
  t215 = extract<31:24>(v4228)
  t216 = extract<23:16>(v4228)
  t217 = extract<15:8>(v4228)
  t218 = extract<63:56>(v4241)
  t219 = extract<55:48>(v4241)
  t220 = extract<47:40>(v4241)
  t221 = extract<39:32>(v4241)
  t222 = extract<31:24>(v4241)
  t223 = extract<23:16>(v4241)
  t224 = extract<15:8>(v4241)
  t225 = extract<63:56>(v4565)
  t226 = extract<55:48>(v4565)
  t227 = extract<47:40>(v4565)
  t228 = extract<39:32>(v4565)
  t229 = extract<31:24>(v4565)
  t230 = extract<23:16>(v4565)
  t231 = extract<15:8>(v4565)
  t232 = (v5947 - v5954)
  t233 = extract<63:56>(v5632)
  t234 = extract<55:48>(v5632)
  t235 = extract<47:40>(v5632)
  t236 = extract<39:32>(v5632)
  t237 = extract<31:24>(v5632)
  t238 = extract<23:16>(v5632)
  t239 = extract<15:8>(v5632)
  t240 = (((v5885 == 1) ? 0x1 : 0x0) & 0x1)
  t241 = zext<?>(v6030)
  t242 = (extract<31:0>(v5973) & v6031)
  t243 = extract<63:56>(v6035)
  t244 = extract<55:48>(v6035)
  t245 = extract<47:40>(v6035)
  t246 = extract<39:32>(v6035)
  t247 = extract<31:24>(v6034)
  t248 = extract<23:16>(v6034)
  t249 = extract<15:8>(v6034)
  t250 = extract<63:56>(v6228)
  t251 = extract<55:48>(v6228)
  t252 = extract<47:40>(v6228)
  t253 = extract<39:32>(v6228)
  t254 = extract<31:24>(v6228)
  t255 = extract<23:16>(v6228)
  t256 = extract<15:8>(v6228)
  t257 = extract<63:56>(v6401)
  t258 = extract<55:48>(v6401)
  t259 = extract<47:40>(v6401)
  t260 = extract<39:32>(v6401)
  t261 = extract<31:24>(v6401)
  t262 = extract<23:16>(v6401)
  t263 = extract<15:8>(v6401)
  t264 = extract<63:56>(v6518)
  t265 = extract<55:48>(v6518)
  t266 = extract<47:40>(v6518)
  t267 = extract<39:32>(v6518)
  t268 = extract<31:24>(v6518)
  t269 = extract<23:16>(v6518)
  t270 = extract<15:8>(v6518)
  t271 = extract<63:56>(v6572)
  t272 = extract<55:48>(v6572)
  t273 = extract<47:40>(v6572)
  t274 = extract<39:32>(v6572)
  t275 = extract<31:24>(v6572)
  t276 = extract<23:16>(v6572)
  t277 = extract<15:8>(v6572)
  t278 = extract<63:56>(v6591)
  t279 = extract<55:48>(v6591)
  t280 = extract<47:40>(v6591)
  t281 = extract<39:32>(v6591)
  t282 = extract<31:24>(v6591)
  t283 = extract<23:16>(v6591)
  t284 = extract<15:8>(v6591)
  t285 = extract<63:56>(v6704)
  t286 = extract<55:48>(v6704)
  t287 = extract<47:40>(v6704)
  t288 = extract<39:32>(v6704)
  t289 = extract<31:24>(v6704)
  t290 = extract<23:16>(v6704)
  t291 = extract<15:8>(v6704)
  t292 = extract<63:56>(v7068)
  t293 = extract<55:48>(v7068)
  t294 = extract<47:40>(v7068)
  t295 = extract<39:32>(v7068)
  t296 = extract<31:24>(v7068)
  t297 = extract<23:16>(v7068)
  t298 = extract<15:8>(v7068)
  t299 = extract<63:56>(v7081)
  t300 = extract<55:48>(v7081)
  t301 = extract<47:40>(v7081)
  t302 = extract<39:32>(v7081)
  t303 = extract<31:24>(v7081)
  t304 = extract<23:16>(v7081)
  t305 = extract<15:8>(v7081)
  t306 = extract<63:56>(v7094)
  t307 = extract<55:48>(v7094)
  t308 = extract<47:40>(v7094)
  t309 = extract<39:32>(v7094)
  t310 = extract<31:24>(v7094)
  t311 = extract<23:16>(v7094)
  t312 = extract<15:8>(v7094)
  t313 = extract<63:56>(v6444)
  t314 = extract<55:48>(v6444)
  t315 = extract<47:40>(v6444)
  t316 = extract<39:32>(v6444)
  t317 = extract<31:24>(v6444)
  t318 = extract<23:16>(v6444)
  t319 = extract<15:8>(v6444)
  t320 = extract<63:56>(v7118)
  t321 = extract<55:48>(v7118)
  t322 = extract<47:40>(v7118)
  t323 = extract<39:32>(v7118)
  t324 = extract<31:24>(v7118)
  t325 = extract<23:16>(v7118)
  t326 = extract<15:8>(v7118)
  t327 = extract<63:56>(v7131)
  t328 = extract<55:48>(v7131)
  t329 = extract<47:40>(v7131)
  t330 = extract<39:32>(v7131)
  t331 = extract<31:24>(v7131)
  t332 = extract<23:16>(v7131)
  t333 = extract<15:8>(v7131)
  t334 = extract<63:56>(v7144)
  t335 = extract<55:48>(v7144)
  t336 = extract<47:40>(v7144)
  t337 = extract<39:32>(v7144)
  t338 = extract<31:24>(v7144)
  t339 = extract<23:16>(v7144)
  t340 = extract<15:8>(v7144)
  t341 = extract<63:56>(v6809)
  t342 = extract<55:48>(v6809)
  t343 = extract<47:40>(v6809)
  t344 = extract<39:32>(v6809)
  t345 = extract<31:24>(v6809)
  t346 = extract<23:16>(v6809)
  t347 = extract<15:8>(v6809)
  t348 = extract<63:56>(v6819)
  t349 = extract<55:48>(v6819)
  t350 = extract<47:40>(v6819)
  t351 = extract<39:32>(v6819)
  t352 = extract<31:24>(v6819)
  t353 = extract<23:16>(v6819)
  t354 = extract<15:8>(v6819)
  t355 = extract<7:0>(v7528)
  t356 = (0x2 * extract<7:0>(v7528))
  t357 = (0x3 * extract<7:0>(v7528))
  t358 = (0x4 * extract<7:0>(v7528))
  t359 = (0x5 * extract<7:0>(v7528))
  t360 = (0x6 * extract<7:0>(v7528))
  t361 = (0x7 * extract<7:0>(v7528))
  t362 = (0x8 * extract<7:0>(v7528))
  t363 = (0x9 * extract<7:0>(v7528))
  t364 = (0xa * extract<7:0>(v7528))
  t365 = (0xb * extract<7:0>(v7528))
  t366 = (0xc * extract<7:0>(v7528))
  t367 = (0xd * extract<7:0>(v7528))
  t368 = (0xe * extract<7:0>(v7528))
  t369 = (0xf * extract<7:0>(v7528))
  t370 = (0x10 * extract<7:0>(v7528))
  t371 = (0x11 * extract<7:0>(v7528))
  t372 = (0x12 * extract<7:0>(v7528))
  t373 = (0x13 * extract<7:0>(v7528))
  t374 = (0x14 * extract<7:0>(v7528))
  t375 = (0x15 * extract<7:0>(v7528))
  t376 = (0x16 * extract<7:0>(v7528))
  t377 = (0x17 * extract<7:0>(v7528))
  t378 = (0x18 * extract<7:0>(v7528))
  t379 = (0x19 * extract<7:0>(v7528))
  t380 = (0x1a * extract<7:0>(v7528))
  t381 = (0x1b * extract<7:0>(v7528))
  t382 = (0x1c * extract<7:0>(v7528))
  t383 = (0x1d * extract<7:0>(v7528))
  t384 = (0x1e * extract<7:0>(v7528))
  t385 = (0x1f * extract<7:0>(v7528))
  t386 = (0x20 * extract<7:0>(v7528))
  t387 = (0x21 * extract<7:0>(v7528))
  t388 = (0x22 * extract<7:0>(v7528))
  t389 = (0x23 * extract<7:0>(v7528))
  t390 = (0x24 * extract<7:0>(v7528))
  t391 = (0x25 * extract<7:0>(v7528))
  t392 = (0x26 * extract<7:0>(v7528))
  t393 = (0x27 * extract<7:0>(v7528))
  t394 = (0x28 * extract<7:0>(v7528))
  t395 = (0x29 * extract<7:0>(v7528))
  t396 = (0x2a * extract<7:0>(v7528))
  t397 = (0x2b * extract<7:0>(v7528))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416d4749: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141efec71: mov rbp, rsp
    rbp = v2809;

    // 0x141efec7b: mov rcx, r12
    rcx = v2673;

    // 0x141efec7e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141efec86: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141efec8e: mov r12, qword ptr [r12 + 0x1b0]
    r12 = v2770;

    // 0x141efec96: mov r9, rcx
    r9 = v2831;

    // 0x141efecc3: mov rsi, rdx
    rsi = v2883;

    // 0x141efecf1: imul rdx, rsi
    rdx = v2927;

    // 0x141efed2f: imul rdx, rsi
    rdx = v3004;

    // 0x141efed5e: mov r8, rsi
    r8 = v3066;

    // 0x141efed85: mov r10, rax
    r10 = v3108;

    // 0x141efed95: mov rdi, r13
    rdi = v2835;

    // 0x141efeda6: mov rax, rdi
    rax = v3129;

    // 0x141efedac: mov rcx, rax
    rcx = v3140;

    // 0x141efedca: mov rax, rsi
    rax = v3120;

    // 0x141efedd2: imul r10, r8
    r10 = v3116;

    // 0x141efede7: mov rsi, qword ptr [r9 + 0xc0]
    rsi = v2390;

    // 0x141efedf8: add rax, rcx
    rax = v3145;

    // 0x141efee2c: mov rcx, rax
    rcx = v3238;

    // 0x141efee37: mov rbx, rax
    rbx = v3238;

    // 0x141efee6d: mov r15, rax
    r15 = v3238;

    // 0x141efeec1: mov r8, rax
    r8 = v3572;

    // 0x141efeecb: mov rax, r13
    rax = v2835;

    // 0x141efeee8: mov rsi, rax
    rsi = v3628;

    // 0x141efeeeb: mov rcx, rdx
    rcx = v3629;

    // 0x141efef29: imul r8, qword ptr [rbp - 0x18]
    r8 = v3707;

    // 0x141efef2e: add rax, rsi
    rax = v3633;

    // 0x141efef62: mov rcx, rax
    rcx = v3719;

    // 0x141efef6f: mov r13, rax
    r13 = v3719;

    // 0x141efefa5: mov r15, rax
    r15 = v3719;

    // 0x141eff01e: imul rdi, qword ptr [rbp - 0x30]
    rdi = v4093;

    // 0x141eff033: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2831;

    // 0x141eff03a: add rdx, qword ptr [rcx + 0x120]
    rdx = t1;

    // 0x141eff048: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x141eff052: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x141eff05e: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x141eff06c: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x141eff07a: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x141eff088: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x141eff093: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x141eff09e: mov rdx, qword ptr [rcx + 0x198]
    rdx = v2729;

    // 0x141eff0a9: mov rdx, qword ptr [rcx + 0x1a8]
    rdx = v2755;

    // 0x141eff0b0: mov r10, qword ptr [rcx + 0x30]
    r10 = v2050;

    // 0x141eff0b4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3016;

    // 0x141eff0b8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3193;

    // 0x141eff0ca: mov rdi, rdx
    rdi = v4267;

    // 0x141eff0d4: mov rcx, rdi
    rcx = v4297;

    // 0x141eff0db: mov rsi, rdi
    rsi = v4297;

    // 0x141eff0f2: mov r8, rdx
    r8 = v4267;

    // 0x141eff0fc: mov rcx, r8
    rcx = v4344;

    // 0x141eff103: mov r9, r8
    r9 = v4344;

    // 0x141eff118: mov r11, r9
    r11 = v4384;

    // 0x141eff125: mov rdi, rdx
    rdi = v4267;

    // 0x141eff12f: mov rcx, rdi
    rcx = v4401;

    // 0x141eff136: mov r8, rdi
    r8 = v4401;

    // 0x141eff161: mov r8, rdx
    r8 = v4267;

    // 0x141eff16b: mov rcx, r8
    rcx = v4468;

    // 0x141eff172: mov r9, r8
    r9 = v4468;

    // 0x141eff1b8: add r10, rax
    r10 = v4269;

    // 0x141eff1ef: mov rcx, rdx
    rcx = v4637;

    // 0x141eff1f6: mov r8, rdx
    r8 = v4637;

    // 0x141eff221: mov r11, rcx
    r11 = v4698;

    // 0x141eff235: mov r10, qword ptr [rbp - 0x70]
    r10 = v2835;

    // 0x141eff239: mov rdx, r10
    rdx = v4720;

    // 0x141eff23c: xor rdx, rdi
    rdx = v4718;

    // 0x141eff243: mov rcx, rdx
    rcx = v4731;

    // 0x141eff24a: mov rsi, rdx
    rsi = v4731;

    // 0x141eff261: mov r9, r10
    r9 = v4720;

    // 0x141eff264: xor r9, r8
    r9 = v4767;

    // 0x141eff26b: mov rcx, r9
    rcx = v4778;

    // 0x141eff272: mov rdx, r9
    rdx = v4778;

    // 0x141eff294: mov r8, r10
    r8 = v4720;

    // 0x141eff297: xor r8, rdi
    r8 = v4829;

    // 0x141eff29e: mov rcx, r8
    rcx = v4840;

    // 0x141eff2a5: mov r9, r8
    r9 = v4840;

    // 0x141eff2e0: mov r8, r10
    r8 = v4720;

    // 0x141eff2e3: mov rbx, r10
    rbx = v4720;

    // 0x141eff2e6: xor r8, rsi
    r8 = v4912;

    // 0x141eff2ed: mov rcx, r8
    rcx = v4925;

    // 0x141eff2f4: mov r9, r8
    r9 = v4925;

    // 0x141eff327: mov r11, r12
    r11 = v2837;

    // 0x141eff32a: mov r8, rsi
    r8 = v4998;

    // 0x141eff32d: mov r10, qword ptr [rbp - 0x20]
    r10 = v2883;

    // 0x141eff345: sub rsi, rax
    rsi = v5024;

    // 0x141eff348: imul rsi, r8
    rsi = v5026;

    // 0x141eff356: mov r9, r8
    r9 = v5052;

    // 0x141eff363: mov r8, rbx
    r8 = v4916;

    // 0x141eff366: xor r8, rdi
    r8 = v5056;

    // 0x141eff36d: mov rcx, r8
    rcx = v5067;

    // 0x141eff374: mov rbx, r8
    rbx = v5067;

    // 0x141eff38f: add rsi, rax
    rsi = v5034;

    // 0x141eff392: mov rax, rbx
    rax = v5125;

    // 0x141eff3a9: add r12, rsi
    r12 = v5132;

    // 0x141eff3b6: mov rax, r14
    rax = v4187;

    // 0x141eff3c0: mov rcx, rax
    rcx = v5183;

    // 0x141eff3c7: mov rdx, rax
    rdx = v5183;

    // 0x141eff3de: mov r8, r14
    r8 = v4187;

    // 0x141eff3e8: mov rcx, r8
    rcx = v5230;

    // 0x141eff3ef: mov rax, r8
    rax = v5230;

    // 0x141eff411: mov rdi, r14
    rdi = v4187;

    // 0x141eff41b: mov rcx, rdi
    rcx = v5292;

    // 0x141eff422: mov r8, rdi
    r8 = v5292;

    // 0x141eff45d: mov rdi, r14
    rdi = v4187;

    // 0x141eff46e: mov rcx, rdi
    rcx = v5386;

    // 0x141eff475: mov r8, rdi
    r8 = v5386;

    // 0x141eff496: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2964;

    // 0x141eff49f: mov r15, r11
    r15 = v5000;

    // 0x141eff4bb: imul r8, rsi
    r8 = v5468;

    // 0x141eff4e4: mov rcx, r14
    rcx = v5531;

    // 0x141eff4eb: mov rdi, r14
    rdi = v5531;

    // 0x141eff503: mov rax, rdi
    rax = v5571;

    // 0x141eff50c: mov r14, r8
    r14 = v5489;

    // 0x141eff52d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4228;

    // 0x141eff531: mov rdx, rsi
    rdx = v5632;

    // 0x141eff534: xor rdx, r11
    rdx = t2;

    // 0x141eff537: imul rdx, r11
    rdx = t3;

    // 0x141eff53b: mov rcx, rdx
    rcx = v5643;

    // 0x141eff53e: shr rcx, 0x3c
    rcx = t4;

    // 0x141eff542: mov rax, rdx
    rax = v5643;

    // 0x141eff545: shr rax, 0x20
    rax = t5;

    // 0x141eff549: shr rax, cl
    rax = t6;

    // 0x141eff54c: xor rax, rdx
    rax = t7;

    // 0x141eff559: mov r10, rsi
    r10 = v5632;

    // 0x141eff55c: xor r10, r8
    r10 = t8;

    // 0x141eff55f: imul r10, r8
    r10 = t9;

    // 0x141eff563: mov rcx, r10
    rcx = v5690;

    // 0x141eff566: shr rcx, 0x3c
    rcx = t10;

    // 0x141eff56a: mov r9, r10
    r9 = v5690;

    // 0x141eff56d: shr r9, 0x20
    r9 = t11;

    // 0x141eff571: shr r9, cl
    r9 = t12;

    // 0x141eff574: imul rax, r11
    rax = t13;

    // 0x141eff578: xor r9, r10
    r9 = t14;

    // 0x141eff57b: imul r9, r8
    r9 = t15;

    // 0x141eff57f: xor rax, r9
    rax = t16;

    // 0x141eff58c: mov r8, rsi
    r8 = v5632;

    // 0x141eff58f: xor r8, rdx
    r8 = t17;

    // 0x141eff592: imul r8, rdx
    r8 = t18;

    // 0x141eff596: mov rcx, r8
    rcx = v5752;

    // 0x141eff599: shr rcx, 0x3c
    rcx = t19;

    // 0x141eff59d: mov r10, r8
    r10 = v5752;

    // 0x141eff5a0: shr r10, 0x20
    r10 = t20;

    // 0x141eff5a4: shr r10, cl
    r10 = t21;

    // 0x141eff5b1: xor rcx, rax
    rcx = t22;

    // 0x141eff5b4: xor r10, r8
    r10 = t23;

    // 0x141eff5b7: imul r10, rdx
    r10 = t24;

    // 0x141eff5bb: xor r10, r9
    r10 = t25;

    // 0x141eff5c8: xor rax, r10
    rax = t26;

    // 0x141eff5d9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3066;

    // 0x141eff5e0: lea r10, [r14 + rdi]
    r10 = v5607;

    // 0x141eff5fc: imul r15, rdi
    r15 = v5855;

    // 0x141eff600: or rax, rcx
    rax = t27;

    // 0x141eff603: sete r14b
    r14 = t28;

    // 0x141eff607: and r14b, dl
    r14 = t29;

    // 0x141eff614: mov r11, rsi
    r11 = v5632;

    // 0x141eff617: xor r11, rax
    r11 = t30;

    // 0x141eff61a: imul r11, rax
    r11 = t31;

    // 0x141eff61e: mov rcx, r11
    rcx = v5907;

    // 0x141eff621: shr rcx, 0x3c
    rcx = t32;

    // 0x141eff625: mov r8, r11
    r8 = v5907;

    // 0x141eff628: shr r8, 0x20
    r8 = t33;

    // 0x141eff62c: shr r8, cl
    r8 = t34;

    // 0x141eff62f: xor r8, r11
    r8 = t35;

    // 0x141eff632: imul r8, rax
    r8 = t36;

    // 0x141eff636: xor r8, r9
    r8 = t37;

    // 0x141eff648: sete cl
    rcx = t38;

    // 0x141eff64b: mov rdi, rcx
    rdi = v5971;

    // 0x141eff65c: xor rsi, rdx
    rsi = t39;

    // 0x141eff65f: imul rsi, rdx
    rsi = t40;

    // 0x141eff663: mov rcx, rsi
    rcx = v6001;

    // 0x141eff666: shr rcx, 0x3c
    rcx = t41;

    // 0x141eff66a: mov rax, rsi
    rax = v6001;

    // 0x141eff66d: shr rax, 0x20
    rax = t42;

    // 0x141eff671: shr rax, cl
    rax = t43;

    // 0x141eff674: movzx ecx, r14b
    rcx = t44;

    // 0x141eff678: and edi, ecx
    rdi = t45;

    // 0x141eff67e: xor rax, rsi
    rax = t46;

    // 0x141eff681: imul rax, rdx
    rax = t47;

    // 0x141eff685: xor rax, r9
    rax = t48;

    // 0x141eff688: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4161;

    // 0x141eff68f: mov r14, rcx
    r14 = v6071;

    // 0x141eff6bf: sub r14, r11
    r14 = v6075;

    // 0x141eff6c9: add r14, rax
    r14 = t49;

    // 0x141eff6cc: sub rax, r12
    rax = t50;

    // 0x141eff6cf: sub rax, qword ptr [rbp - 0xa0]
    rax = t51;

    // 0x141eff6d6: sub rax, qword ptr [rbp - 0xb0]
    rax = v6164;

    // 0x141eff6dd: sub rax, r15
    rax = t52;

    // 0x141eff6ea: add rdx, rax
    rdx = t53;

    // 0x141eff700: imul rdx, rdi
    rdx = t54;

    // 0x141eff704: add rax, rdx
    rax = t55;

    // 0x141eff70b: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4215;

    // 0x141eff712: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4174;

    // 0x141eff716: sub rdx, r10
    rdx = t56;

    // 0x141eff719: mov al, byte ptr [rbp - 3]
    rax = t57;

    // 0x141eff720: or al, r15b
    rax = t58;

    // 0x141eff72b: mov rax, qword ptr [rbp - 0x20]
    rax = v5096;

    // 0x141eff72f: or r9, rax
    r9 = v6279;

    // 0x141eff732: mov rsi, r9
    rsi = v6281;

    // 0x141eff739: mov rax, rdx
    rax = v6251;

    // 0x141eff73c: add r10, rsi
    r10 = v6247;

    // 0x141eff73f: mov r12, qword ptr [rbp - 0x58]
    r12 = v5504;

    // 0x141eff743: mov rdx, r12
    rdx = v6304;

    // 0x141eff746: or rdx, qword ptr [rbp - 0x78]
    rdx = v5476;

    // 0x141eff74a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4187;

    // 0x141eff754: sub r8, r10
    r8 = t59;

    // 0x141eff757: imul r8, rdx
    r8 = v6319;

    // 0x141eff75b: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4189;

    // 0x141eff762: sub rbx, r10
    rbx = t60;

    // 0x141eff765: add r10, r8
    r10 = t61;

    // 0x141eff768: sub rbx, r8
    rbx = t62;

    // 0x141eff76b: add r8, rsi
    r8 = v6327;

    // 0x141eff76e: sub rax, r8
    rax = t63;

    // 0x141eff771: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5863;

    // 0x141eff775: imul rbx, rcx
    rbx = v6349;

    // 0x141eff779: add r10, rbx
    r10 = t64;

    // 0x141eff77c: sub rax, rbx
    rax = t65;

    // 0x141eff77f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6035;

    // 0x141eff783: imul rax, rbx
    rax = t66;

    // 0x141eff787: add rax, r10
    rax = t67;

    // 0x141eff7a9: mov rax, rdi
    rax = v6315;

    // 0x141eff7b0: imul rsi, rbx
    rsi = t68;

    // 0x141eff7b4: mov rdi, rbx
    rdi = v6395;

    // 0x141eff7b7: add rsi, rax
    rsi = t69;

    // 0x141eff7ba: mov rax, qword ptr [rbp - 0xf0]
    rax = v3572;

    // 0x141eff7c1: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2835;

    // 0x141eff7c5: sub rax, rbx
    rax = v6452;

    // 0x141eff7c8: imul rax, rdx
    rax = v6456;

    // 0x141eff7cc: mov r10, qword ptr [rbp - 0x50]
    r10 = v4067;

    // 0x141eff7d0: sub r10, rbx
    r10 = v6468;

    // 0x141eff7d6: imul r10, rcx
    r10 = v6478;

    // 0x141eff7dd: add rbx, r10
    rbx = v6490;

    // 0x141eff7e3: imul r10, rdi
    r10 = t70;

    // 0x141eff7e7: add r10, rbx
    r10 = t71;

    // 0x141eff7fa: or r10, rdi
    r10 = v6442;

    // 0x141eff7fd: mov rax, qword ptr [rbp - 0x28]
    rax = v4565;

    // 0x141eff801: imul rax, r10
    rax = t72;

    // 0x141eff805: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5632;

    // 0x141eff809: imul rbx, r10
    rbx = t73;

    // 0x141eff80d: add rax, r8
    rax = v6562;

    // 0x141eff814: add rbx, r8
    rbx = v6568;

    // 0x141eff81b: or rdx, r9
    rdx = v6308;

    // 0x141eff81e: mov rax, qword ptr [rbp - 0x48]
    rax = v4241;

    // 0x141eff822: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4202;

    // 0x141eff829: sub rax, r10
    rax = t74;

    // 0x141eff82c: imul rdx, rax
    rdx = v6621;

    // 0x141eff83e: sub r8, r10
    r8 = t75;

    // 0x141eff841: sub r8, rdx
    r8 = t76;

    // 0x141eff84e: add r9, r8
    r9 = t77;

    // 0x141eff851: lea r8, [rdx + r10]
    r8 = t78;

    // 0x141eff855: sub rax, rdx
    rax = t79;

    // 0x141eff858: imul r9, rcx
    r9 = v6660;

    // 0x141eff85c: add r8, r9
    r8 = t80;

    // 0x141eff85f: sub rax, r9
    rax = t81;

    // 0x141eff862: mov rcx, rdi
    rcx = v6442;

    // 0x141eff865: imul rax, rdi
    rax = t82;

    // 0x141eff869: add rax, r8
    rax = t83;

    // 0x141eff879: sub rax, r13
    rax = v6727;

    // 0x141eff88d: sub r14, r13
    r14 = v6148;

    // 0x141eff890: sub r14, rdx
    r14 = v6751;

    // 0x141eff89d: add rdi, r14
    rdi = t84;

    // 0x141eff8a0: mov rax, qword ptr [rbp - 0x80]
    rax = v4254;

    // 0x141eff8a4: add r11, rax
    r11 = v6777;

    // 0x141eff8a7: add r11, r13
    r11 = v6779;

    // 0x141eff8aa: add r11, rdx
    r11 = v6787;

    // 0x141eff8ad: imul rdi, rcx
    rdi = t85;

    // 0x141eff8b1: mov r12, rcx
    r12 = v6698;

    // 0x141eff8b4: add r11, rdi
    r11 = t86;

    // 0x141eff8c1: add rcx, qword ptr [rbp - 0xe8]
    rcx = t87;

    // 0x141eff8e1: mov r14, rax
    r14 = v6777;

    // 0x141eff8e4: mov rdx, rax
    rdx = v6777;

    // 0x141eff919: mov rax, qword ptr [rbp - 0x68]
    rax = v5000;

    // 0x141eff953: mov r14, qword ptr [rbp - 0x98]
    r14 = v2831;

    // 0x141eff95a: mov r15, qword ptr [rbp - 0x30]
    r15 = v6228;

    // 0x141eff961: mov rax, qword ptr [rbp - 0x40]
    rax = v6401;

    // 0x141eff969: mov rax, qword ptr [rbp - 0x28]
    rax = v6572;

    // 0x141eff975: mov rax, qword ptr [rbp - 0x50]
    rax = v6518;

    // 0x141eff980: mov rax, qword ptr [rbp - 0x10]
    rax = v6591;

    // 0x141eff98b: mov rax, qword ptr [rbp - 0x48]
    rax = v6704;

    // 0x141eff9c6: mov rax, qword ptr [rbp - 0xf8]
    rax = v3217;

    // 0x141eff9cd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4161;

    // 0x141eff9f5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4698;

    // 0x141effa18: add rdx, rsi
    rdx = v7270;

    // 0x141effa1b: imul rdx, qword ptr [rbp - 0xc8]
    rdx = v7272;

    // 0x141effa38: sub rsi, rdi
    rsi = v7284;

    // 0x141effa48: imul r9, qword ptr [rbp - 0x78]
    r9 = v7316;

    // 0x141effa62: sub rsi, r8
    rsi = v7328;

    // 0x141effa72: imul r10, qword ptr [rbp - 0x60]
    r10 = v7360;

    // 0x141effa87: imul rbx, r12
    rbx = t88;

    // 0x141effa8b: add rcx, rax
    rcx = v7223;

    // 0x141effa91: add rcx, rdi
    rcx = v7402;

    // 0x141effa97: add rcx, r8
    rcx = v7418;

    // 0x141effa9d: add rcx, rbx
    rcx = t89;

    // 0x141effaaa: add rdx, rcx
    rdx = t90;

    // 0x141effaad: add rdx, r15
    rdx = t91;

    // 0x141effab0: mov r12, r14
    r12 = v7066;

    // 0x141effaba: pop rbp
    rbp = v2057;

    // 0x140499895: mov rsp, r12
    rsp = v7468;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7081;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7094;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6444;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7118;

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
    rdi = v7131;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7144;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404998a5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t92;
    *(uint8_t*)0x7fff001fee4e = t93;
    *(uint8_t*)0x7fff001fee4d = t94;
    *(uint8_t*)0x7fff001fee4c = t95;
    *(uint8_t*)0x7fff001fee4b = t96;
    *(uint8_t*)0x7fff001fee4a = t97;
    *(uint8_t*)0x7fff001fee49 = t98;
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
    *(uint8_t*)0x7fff001fee77 = t99;
    *(uint8_t*)0x7fff001fee76 = t100;
    *(uint8_t*)0x7fff001fee75 = t101;
    *(uint8_t*)0x7fff001fee74 = t102;
    *(uint8_t*)0x7fff001fee73 = t103;
    *(uint8_t*)0x7fff001fee72 = t104;
    *(uint8_t*)0x7fff001fee71 = t105;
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
    *(uint8_t*)0x7fff001fee97 = t106;
    *(uint8_t*)0x7fff001fee96 = t107;
    *(uint8_t*)0x7fff001fee95 = t108;
    *(uint8_t*)0x7fff001fee94 = t109;
    *(uint8_t*)0x7fff001fee93 = t110;
    *(uint8_t*)0x7fff001fee92 = t111;
    *(uint8_t*)0x7fff001fee91 = t112;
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
    *(uint8_t*)0x7fff001feecf = t113;
    *(uint8_t*)0x7fff001feece = t114;
    *(uint8_t*)0x7fff001feecd = t115;
    *(uint8_t*)0x7fff001feecc = t116;
    *(uint8_t*)0x7fff001feecb = t117;
    *(uint8_t*)0x7fff001feeca = t118;
    *(uint8_t*)0x7fff001feec9 = t119;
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
    *(uint8_t*)0x7fff001fee27 = t120;
    *(uint8_t*)0x7fff001fee26 = t121;
    *(uint8_t*)0x7fff001fee25 = t122;
    *(uint8_t*)0x7fff001fee24 = t123;
    *(uint8_t*)0x7fff001fee23 = t124;
    *(uint8_t*)0x7fff001fee22 = t125;
    *(uint8_t*)0x7fff001fee21 = t126;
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
    *(uint8_t*)0x7fff001fef2f = t127;
    *(uint8_t*)0x7fff001fef2e = t128;
    *(uint8_t*)0x7fff001fef2d = t129;
    *(uint8_t*)0x7fff001fef2c = t130;
    *(uint8_t*)0x7fff001fef2b = t131;
    *(uint8_t*)0x7fff001fef2a = t132;
    *(uint8_t*)0x7fff001fef29 = t133;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t134;
    *(uint8_t*)0x7fff001fef3e = t135;
    *(uint8_t*)0x7fff001fef3d = t136;
    *(uint8_t*)0x7fff001fef3c = t137;
    *(uint8_t*)0x7fff001fef3b = t138;
    *(uint8_t*)0x7fff001fef3a = t139;
    *(uint8_t*)0x7fff001fef39 = t140;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t141;
    *(uint8_t*)0x7fff001fef46 = t142;
    *(uint8_t*)0x7fff001fef45 = t143;
    *(uint8_t*)0x7fff001fef44 = t144;
    *(uint8_t*)0x7fff001fef43 = t145;
    *(uint8_t*)0x7fff001fef42 = t146;
    *(uint8_t*)0x7fff001fef41 = t147;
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
    *(uint8_t*)0x7fff001fef67 = t148;
    *(uint8_t*)0x7fff001fef66 = t149;
    *(uint8_t*)0x7fff001fef65 = t150;
    *(uint8_t*)0x7fff001fef64 = t151;
    *(uint8_t*)0x7fff001fef63 = t152;
    *(uint8_t*)0x7fff001fef62 = t153;
    *(uint8_t*)0x7fff001fef61 = t154;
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
    *(uint8_t*)0x7fff001fef97 = t155;
    *(uint8_t*)0x7fff001fef96 = t156;
    *(uint8_t*)0x7fff001fef95 = t157;
    *(uint8_t*)0x7fff001fef94 = t158;
    *(uint8_t*)0x7fff001fef93 = t159;
    *(uint8_t*)0x7fff001fef92 = t160;
    *(uint8_t*)0x7fff001fef91 = t161;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t162;
    *(uint8_t*)0x7fff001fef9e = t163;
    *(uint8_t*)0x7fff001fef9d = t164;
    *(uint8_t*)0x7fff001fef9c = t165;
    *(uint8_t*)0x7fff001fef9b = t166;
    *(uint8_t*)0x7fff001fef9a = t167;
    *(uint8_t*)0x7fff001fef99 = t168;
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
    *(uint8_t*)0x7fff001fefb7 = t169;
    *(uint8_t*)0x7fff001fefb6 = t170;
    *(uint8_t*)0x7fff001fefb5 = t171;
    *(uint8_t*)0x7fff001fefb4 = t172;
    *(uint8_t*)0x7fff001fefb3 = t173;
    *(uint8_t*)0x7fff001fefb2 = t174;
    *(uint8_t*)0x7fff001fefb1 = t175;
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

    // 0x1403ada30: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416d475a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416d4768: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1416d477a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1416d478c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1416d47a1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141efec70: push rbp
    *(uint8_t*)0x7fff001fee37 = t148;
    *(uint8_t*)0x7fff001fee36 = t149;
    *(uint8_t*)0x7fff001fee35 = t150;
    *(uint8_t*)0x7fff001fee34 = t151;
    *(uint8_t*)0x7fff001fee33 = t152;
    *(uint8_t*)0x7fff001fee32 = t153;
    *(uint8_t*)0x7fff001fee31 = t154;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141efec99: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x141efecaa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x908a070ec580110d;

    // 0x141efecad: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141efecbd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x908a070ec580110e;

    // 0x141efecc6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2883;

    // 0x141efed04: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6eededbe968082aa;

    // 0x141efed0b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2964;

    // 0x141efed36: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3016;

    // 0x141efed44: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x252260a28395708b;

    // 0x141efed47: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141efed57: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x252260a28395708c;

    // 0x141efed61: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3066;

    // 0x141efedd6: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3193;

    // 0x141efedee: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3217;

    // 0x141efee47: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141efee4e: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x2fcd1d;

    // 0x141efee87: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141efee9d: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x226cfa;

    // 0x141efeec4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xaf;
    *(uint8_t*)0x7fff001fed46 = 0x80;
    *(uint8_t*)0x7fff001fed45 = 0x68;
    *(uint8_t*)0x7fff001fed44 = 0x9b;
    *(uint8_t*)0x7fff001fed43 = 0x3e;
    *(uint8_t*)0x7fff001fed42 = 0xaf;
    *(uint8_t*)0x7fff001fed41 = 0xcd;
    *(uint64_t*)0x7fff001fed40 = v3572;

    // 0x141efeefa: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2835;

    // 0x141efef7f: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141efef86: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x1099fd7;

    // 0x141efefc6: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141efefd4: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141efefde: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xa421c4;

    // 0x141eff004: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4067;

    // 0x141eff041: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t176;
    *(uint8_t*)0x7fff001fed4e = t177;
    *(uint8_t*)0x7fff001fed4d = t178;
    *(uint8_t*)0x7fff001fed4c = t179;
    *(uint8_t*)0x7fff001fed4b = t180;
    *(uint8_t*)0x7fff001fed4a = t181;
    *(uint8_t*)0x7fff001fed49 = t182;
    *(uint64_t*)0x7fff001fed48 = v4142;

    // 0x141eff04b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x6c;
    *(uint8_t*)0x7fff001feda6 = 0xc3;
    *(uint8_t*)0x7fff001feda5 = 0xca;
    *(uint8_t*)0x7fff001feda4 = 0x9c;
    *(uint8_t*)0x7fff001feda3 = 0x2c;
    *(uint8_t*)0x7fff001feda2 = 0x31;
    *(uint8_t*)0x7fff001feda1 = 0x5c;
    *(uint64_t*)0x7fff001feda0 = v4161;

    // 0x141eff056: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t183;
    *(uint8_t*)0x7fff001fedf6 = t184;
    *(uint8_t*)0x7fff001fedf5 = t185;
    *(uint8_t*)0x7fff001fedf4 = t186;
    *(uint8_t*)0x7fff001fedf3 = t187;
    *(uint8_t*)0x7fff001fedf2 = t188;
    *(uint8_t*)0x7fff001fedf1 = t189;
    *(uint64_t*)0x7fff001fedf0 = v4174;

    // 0x141eff065: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t190;
    *(uint8_t*)0x7fff001fed5e = t191;
    *(uint8_t*)0x7fff001fed5d = t192;
    *(uint8_t*)0x7fff001fed5c = t193;
    *(uint8_t*)0x7fff001fed5b = t194;
    *(uint8_t*)0x7fff001fed5a = t195;
    *(uint8_t*)0x7fff001fed59 = t196;
    *(uint64_t*)0x7fff001fed58 = v4189;

    // 0x141eff073: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t197;
    *(uint8_t*)0x7fff001fed56 = t198;
    *(uint8_t*)0x7fff001fed55 = t199;
    *(uint8_t*)0x7fff001fed54 = t200;
    *(uint8_t*)0x7fff001fed53 = t201;
    *(uint8_t*)0x7fff001fed52 = t202;
    *(uint8_t*)0x7fff001fed51 = t203;
    *(uint64_t*)0x7fff001fed50 = v4202;

    // 0x141eff081: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t204;
    *(uint8_t*)0x7fff001fed66 = t205;
    *(uint8_t*)0x7fff001fed65 = t206;
    *(uint8_t*)0x7fff001fed64 = t207;
    *(uint8_t*)0x7fff001fed63 = t208;
    *(uint8_t*)0x7fff001fed62 = t209;
    *(uint8_t*)0x7fff001fed61 = t210;
    *(uint64_t*)0x7fff001fed60 = v4215;

    // 0x141eff08f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t211;
    *(uint8_t*)0x7fff001fedfe = t212;
    *(uint8_t*)0x7fff001fedfd = t213;
    *(uint8_t*)0x7fff001fedfc = t214;
    *(uint8_t*)0x7fff001fedfb = t215;
    *(uint8_t*)0x7fff001fedfa = t216;
    *(uint8_t*)0x7fff001fedf9 = t217;
    *(uint64_t*)0x7fff001fedf8 = v4228;

    // 0x141eff09a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t218;
    *(uint8_t*)0x7fff001fedee = t219;
    *(uint8_t*)0x7fff001feded = t220;
    *(uint8_t*)0x7fff001fedec = t221;
    *(uint8_t*)0x7fff001fedeb = t222;
    *(uint8_t*)0x7fff001fedea = t223;
    *(uint8_t*)0x7fff001fede9 = t224;
    *(uint64_t*)0x7fff001fede8 = v4241;

    // 0x141eff0a5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x11;
    *(uint8_t*)0x7fff001fedb6 = 0x50;
    *(uint8_t*)0x7fff001fedb5 = 0x26;
    *(uint8_t*)0x7fff001fedb4 = 0xb9;
    *(uint8_t*)0x7fff001fedb3 = 0x4d;
    *(uint8_t*)0x7fff001fedb2 = 0x8d;
    *(uint8_t*)0x7fff001fedb1 = 0xf8;
    *(uint64_t*)0x7fff001fedb0 = v4254;

    // 0x141eff0bc: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0xf5;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x43;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x9f;
    *(uint64_t*)0x7fff001ff008 = v4123;

    // 0x141eff1a0: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x45;
    *(uint8_t*)0x7fff001fed76 = 0xb8;
    *(uint8_t*)0x7fff001fed75 = 0x15;
    *(uint8_t*)0x7fff001fed74 = 0xc3;
    *(uint8_t*)0x7fff001fed73 = 0x3f;
    *(uint8_t*)0x7fff001fed72 = 0x24;
    *(uint8_t*)0x7fff001fed71 = 0xda;
    *(uint64_t*)0x7fff001fed70 = v4526;

    // 0x141eff1b4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4546;

    // 0x141eff1bb: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t225;
    *(uint8_t*)0x7fff001fee0e = t226;
    *(uint8_t*)0x7fff001fee0d = t227;
    *(uint8_t*)0x7fff001fee0c = t228;
    *(uint8_t*)0x7fff001fee0b = t229;
    *(uint8_t*)0x7fff001fee0a = t230;
    *(uint8_t*)0x7fff001fee09 = t231;
    *(uint64_t*)0x7fff001fee08 = v4565;

    // 0x141eff1c2: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xf7;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0x25;
    *(uint8_t*)0x7fff001fed8c = 0x3e;
    *(uint8_t*)0x7fff001fed8b = 0x4a;
    *(uint8_t*)0x7fff001fed8a = 0x1e;
    *(uint8_t*)0x7fff001fed89 = 0xce;
    *(uint64_t*)0x7fff001fed88 = v4584;

    // 0x141eff214: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4acb157cec4781ee;

    // 0x141eff224: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4698;

    // 0x141eff320: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xae;

    // 0x141eff334: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5006;

    // 0x141eff381: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5096;

    // 0x141eff460: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v4187;

    // 0x141eff4a2: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xf5;
    *(uint8_t*)0x7fff001fedce = 0xa8;
    *(uint8_t*)0x7fff001fedcd = 0xa4;
    *(uint8_t*)0x7fff001fedcc = 0x98;
    *(uint8_t*)0x7fff001fedcb = 0x90;
    *(uint8_t*)0x7fff001fedca = 0x37;
    *(uint8_t*)0x7fff001fedc9 = 0xf1;
    *(uint64_t*)0x7fff001fedc8 = v5000;

    // 0x141eff4b7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5476;

    // 0x141eff4cf: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5504;

    // 0x141eff4ff: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5571;

    // 0x141eff50f: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x48;
    *(uint8_t*)0x7fff001fed96 = 0x11;
    *(uint8_t*)0x7fff001fed95 = 0xb7;
    *(uint8_t*)0x7fff001fed94 = 0xd0;
    *(uint8_t*)0x7fff001fed93 = 0x2d;
    *(uint8_t*)0x7fff001fed92 = 0x71;
    *(uint8_t*)0x7fff001fed91 = 0x48;
    *(uint64_t*)0x7fff001fed90 = v5489;

    // 0x141eff5cf: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5817;

    // 0x141eff5f8: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5863;

    // 0x141eff645: cmp r8, rax
    *(bytes<0>*)<sym> = t232;

    // 0x141eff64e: add qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
    *(uint64_t*)0x7fff001fee20 = v5632;

    // 0x141eff674: movzx ecx, r14b
    *(bytes<0>*)<sym> = t240;
    *(bytes<0>*)<sym> = t241;

    // 0x141eff678: and edi, ecx
    *(bytes<0>*)<sym> = t242;

    // 0x141eff67a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t243;
    *(uint8_t*)0x7fff001fedfe = t244;
    *(uint8_t*)0x7fff001fedfd = t245;
    *(uint8_t*)0x7fff001fedfc = t246;
    *(uint8_t*)0x7fff001fedfb = t247;
    *(uint8_t*)0x7fff001fedfa = t248;
    *(uint8_t*)0x7fff001fedf9 = t249;
    *(uint64_t*)0x7fff001fedf8 = v6035;

    // 0x141eff6c5: add qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x57;
    *(uint8_t*)0x7fff001fee1e = 0xcb;
    *(uint8_t*)0x7fff001fee1d = 0x84;
    *(uint8_t*)0x7fff001fee1c = 0x6c;
    *(uint8_t*)0x7fff001fee1b = 0x22;
    *(uint8_t*)0x7fff001fee1a = 0xef;
    *(uint8_t*)0x7fff001fee19 = 0xf8;
    *(uint64_t*)0x7fff001fee18 = 0x57cb846c22eff8b4;

    // 0x141eff707: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t250;
    *(uint8_t*)0x7fff001fee06 = t251;
    *(uint8_t*)0x7fff001fee05 = t252;
    *(uint8_t*)0x7fff001fee04 = t253;
    *(uint8_t*)0x7fff001fee03 = t254;
    *(uint8_t*)0x7fff001fee02 = t255;
    *(uint8_t*)0x7fff001fee01 = t256;
    *(uint64_t*)0x7fff001fee00 = v6228;

    // 0x141eff78a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t257;
    *(uint8_t*)0x7fff001fedf6 = t258;
    *(uint8_t*)0x7fff001fedf5 = t259;
    *(uint8_t*)0x7fff001fedf4 = t260;
    *(uint8_t*)0x7fff001fedf3 = t261;
    *(uint8_t*)0x7fff001fedf2 = t262;
    *(uint8_t*)0x7fff001fedf1 = t263;
    *(uint64_t*)0x7fff001fedf0 = v6401;

    // 0x141eff7ea: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t264;
    *(uint8_t*)0x7fff001fede6 = t265;
    *(uint8_t*)0x7fff001fede5 = t266;
    *(uint8_t*)0x7fff001fede4 = t267;
    *(uint8_t*)0x7fff001fede3 = t268;
    *(uint8_t*)0x7fff001fede2 = t269;
    *(uint8_t*)0x7fff001fede1 = t270;
    *(uint64_t*)0x7fff001fede0 = v6518;

    // 0x141eff810: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t271;
    *(uint8_t*)0x7fff001fee0e = t272;
    *(uint8_t*)0x7fff001fee0d = t273;
    *(uint8_t*)0x7fff001fee0c = t274;
    *(uint8_t*)0x7fff001fee0b = t275;
    *(uint8_t*)0x7fff001fee0a = t276;
    *(uint8_t*)0x7fff001fee09 = t277;
    *(uint64_t*)0x7fff001fee08 = v6572;

    // 0x141eff817: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
    *(uint64_t*)0x7fff001fee20 = v6591;

    // 0x141eff86c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t285;
    *(uint8_t*)0x7fff001fedee = t286;
    *(uint8_t*)0x7fff001feded = t287;
    *(uint8_t*)0x7fff001fedec = t288;
    *(uint8_t*)0x7fff001fedeb = t289;
    *(uint8_t*)0x7fff001fedea = t290;
    *(uint8_t*)0x7fff001fede9 = t291;
    *(uint64_t*)0x7fff001fede8 = v6704;

    // 0x141eff8ee: test r8d, r8d
    *(bytes<0>*)<sym> = 0x8df870;

    // 0x141eff8fe: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x141eff92f: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x6e5039;

    // 0x141eff93e: cmp r14d, 0x85b8a2
    *(bytes<0>*)<sym> = 0xff91afc7;

    // 0x141eff950: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eff95e: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t292;
    *(uint8_t*)0x7fff001fee46 = t293;
    *(uint8_t*)0x7fff001fee45 = t294;
    *(uint8_t*)0x7fff001fee44 = t295;
    *(uint8_t*)0x7fff001fee43 = t296;
    *(uint8_t*)0x7fff001fee42 = t297;
    *(uint8_t*)0x7fff001fee41 = t298;
    *(uint64_t*)0x7fff001fee40 = v7068;

    // 0x141eff965: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
    *(uint64_t*)0x7fff001fee48 = v7081;

    // 0x141eff96d: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
    *(uint64_t*)0x7fff001fee70 = v7094;

    // 0x141eff971: mov qword ptr [r14 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t313;
    *(uint8_t*)0x7fff001fee8e = t314;
    *(uint8_t*)0x7fff001fee8d = t315;
    *(uint8_t*)0x7fff001fee8c = t316;
    *(uint8_t*)0x7fff001fee8b = t317;
    *(uint8_t*)0x7fff001fee8a = t318;
    *(uint8_t*)0x7fff001fee89 = t319;
    *(uint64_t*)0x7fff001fee88 = v6444;

    // 0x141eff979: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t320;
    *(uint8_t*)0x7fff001fef36 = t321;
    *(uint8_t*)0x7fff001fef35 = t322;
    *(uint8_t*)0x7fff001fef34 = t323;
    *(uint8_t*)0x7fff001fef33 = t324;
    *(uint8_t*)0x7fff001fef32 = t325;
    *(uint8_t*)0x7fff001fef31 = t326;
    *(uint64_t*)0x7fff001fef30 = v7118;

    // 0x141eff984: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v7131;

    // 0x141eff98f: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v7144;

    // 0x141eff996: mov qword ptr [r14 + 0x198], r11
    *(uint8_t*)0x7fff001fefdf = t341;
    *(uint8_t*)0x7fff001fefde = t342;
    *(uint8_t*)0x7fff001fefdd = t343;
    *(uint8_t*)0x7fff001fefdc = t344;
    *(uint8_t*)0x7fff001fefdb = t345;
    *(uint8_t*)0x7fff001fefda = t346;
    *(uint8_t*)0x7fff001fefd9 = t347;
    *(uint64_t*)0x7fff001fefd8 = v6809;

    // 0x141eff99d: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t348;
    *(uint8_t*)0x7fff001fefe6 = t349;
    *(uint8_t*)0x7fff001fefe5 = t350;
    *(uint8_t*)0x7fff001fefe4 = t351;
    *(uint8_t*)0x7fff001fefe3 = t352;
    *(uint8_t*)0x7fff001fefe2 = t353;
    *(uint8_t*)0x7fff001fefe1 = t354;
    *(uint64_t*)0x7fff001fefe0 = v6819;

    // 0x141eff9bf: mov qword ptr [r14 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x11;
    *(uint8_t*)0x7fff001fefee = 0x51;
    *(uint8_t*)0x7fff001fefed = 0x26;
    *(uint8_t*)0x7fff001fefec = 0xb9;
    *(uint8_t*)0x7fff001fefeb = 0x4d;
    *(uint8_t*)0x7fff001fefea = 0x8d;
    *(uint8_t*)0x7fff001fefe9 = 0xf8;
    *(uint64_t*)0x7fff001fefe8 = v7205;

    // 0x141eff9e4: mov qword ptr [r14 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x40;
    *(uint8_t*)0x7fff001feff2 = 0x3d;
    *(uint8_t*)0x7fff001feff1 = 0x71;
    *(uint64_t*)0x7fff001feff0 = v7237;

    // 0x140499898: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x14049989d;

    // 0x1404998a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1404998a9;

    // 0xff5484389099fd7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t355;
    *(uint8_t*)0xff5484389099fd7 = t355;

    // 0xff5484389099fd9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t356;
    *(uint8_t*)0xff5484389099fd7 = t356;

    // 0xff5484389099fdb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t357;
    *(uint8_t*)0xff5484389099fd7 = t357;

    // 0xff5484389099fdd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t358;
    *(uint8_t*)0xff5484389099fd7 = t358;

    // 0xff5484389099fdf: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t359;
    *(uint8_t*)0xff5484389099fd7 = t359;

    // 0xff5484389099fe1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t360;
    *(uint8_t*)0xff5484389099fd7 = t360;

    // 0xff5484389099fe3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t361;
    *(uint8_t*)0xff5484389099fd7 = t361;

    // 0xff5484389099fe5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t362;
    *(uint8_t*)0xff5484389099fd7 = t362;

    // 0xff5484389099fe7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t363;
    *(uint8_t*)0xff5484389099fd7 = t363;

    // 0xff5484389099fe9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t364;
    *(uint8_t*)0xff5484389099fd7 = t364;

    // 0xff5484389099feb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t365;
    *(uint8_t*)0xff5484389099fd7 = t365;

    // 0xff5484389099fed: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t366;
    *(uint8_t*)0xff5484389099fd7 = t366;

    // 0xff5484389099fef: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t367;
    *(uint8_t*)0xff5484389099fd7 = t367;

    // 0xff5484389099ff1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t368;
    *(uint8_t*)0xff5484389099fd7 = t368;

    // 0xff5484389099ff3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t369;
    *(uint8_t*)0xff5484389099fd7 = t369;

    // 0xff5484389099ff5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t370;
    *(uint8_t*)0xff5484389099fd7 = t370;

    // 0xff5484389099ff7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t371;
    *(uint8_t*)0xff5484389099fd7 = t371;

    // 0xff5484389099ff9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t372;
    *(uint8_t*)0xff5484389099fd7 = t372;

    // 0xff5484389099ffb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t373;
    *(uint8_t*)0xff5484389099fd7 = t373;

    // 0xff5484389099ffd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t374;
    *(uint8_t*)0xff5484389099fd7 = t374;

    // 0xff5484389099fff: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t375;
    *(uint8_t*)0xff5484389099fd7 = t375;

    // 0xff548438909a001: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t376;
    *(uint8_t*)0xff5484389099fd7 = t376;

    // 0xff548438909a003: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t377;
    *(uint8_t*)0xff5484389099fd7 = t377;

    // 0xff548438909a005: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t378;
    *(uint8_t*)0xff5484389099fd7 = t378;

    // 0xff548438909a007: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t379;
    *(uint8_t*)0xff5484389099fd7 = t379;

    // 0xff548438909a009: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t380;
    *(uint8_t*)0xff5484389099fd7 = t380;

    // 0xff548438909a00b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t381;
    *(uint8_t*)0xff5484389099fd7 = t381;

    // 0xff548438909a00d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t382;
    *(uint8_t*)0xff5484389099fd7 = t382;

    // 0xff548438909a00f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t383;
    *(uint8_t*)0xff5484389099fd7 = t383;

    // 0xff548438909a011: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t384;
    *(uint8_t*)0xff5484389099fd7 = t384;

    // 0xff548438909a013: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t385;
    *(uint8_t*)0xff5484389099fd7 = t385;

    // 0xff548438909a015: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t386;
    *(uint8_t*)0xff5484389099fd7 = t386;

    // 0xff548438909a017: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t387;
    *(uint8_t*)0xff5484389099fd7 = t387;

    // 0xff548438909a019: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t388;
    *(uint8_t*)0xff5484389099fd7 = t388;

    // 0xff548438909a01b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t389;
    *(uint8_t*)0xff5484389099fd7 = t389;

    // 0xff548438909a01d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t390;
    *(uint8_t*)0xff5484389099fd7 = t390;

    // 0xff548438909a01f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t391;
    *(uint8_t*)0xff5484389099fd7 = t391;

    // 0xff548438909a021: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t392;
    *(uint8_t*)0xff5484389099fd7 = t392;

    // 0xff548438909a023: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t393;
    *(uint8_t*)0xff5484389099fd7 = t393;

    // 0xff548438909a025: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t394;
    *(uint8_t*)0xff5484389099fd7 = t394;

    // 0xff548438909a027: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t395;
    *(uint8_t*)0xff5484389099fd7 = t395;

    // 0xff548438909a029: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t396;
    *(uint8_t*)0xff5484389099fd7 = t396;

    // 0xff548438909a02b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t397;
    *(uint8_t*)0xff5484389099fd7 = t397;
```
