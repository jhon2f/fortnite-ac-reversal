# Devirtualized pseudocode — chain driver_14039dd40

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039dd40` |
| seed | `0xed2fbb616b4e87cf` |
| insns_emulated | `10000` |
| expected_insns | `1063` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2849a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1832 |
| raw mem_writes | 17573 |
| stmts after lifting | 19405 |
| constant-only writes before fold | 18141 |
| constant-only writes after fold  | 18141 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 17485 |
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
   rip = 0x17d7a31d5cd2849c
```

## CSE common sub-expressions

```
    t1 = (v6341 - v6343)
    t2 = (v6392 - v6384)
    t3 = (v6345 - v6406)
    t4 = (v6402 + v6384)
    t5 = -(v6422)
    t6 = (v6487 - v6472)
    t7 = (v6464 + v6472)
    t8 = (v6497 + v6505)
    t9 = (v6535 - v6537)
   t10 = -(v6537)
   t11 = (v6581 + v6605)
   t12 = (v6617 - v6605)
   t13 = (v6627 + v6609)
   t14 = (v6652 * v6654)
   t15 = (v6706 * v6704)
   t16 = (v6708 + v6656)
   t17 = (v6700 * v6650)
   t18 = (v6743 * v6654)
   t19 = (v6654 * v6704)
   t20 = (v6745 + v6720)
   t21 = (v6735 + v6753)
   t22 = (v6720 - v6769)
   t23 = (v6773 + v6749)
   t24 = (v6789 - v6769)
   t25 = (v6769 + v6712)
   t26 = (v6827 - v6845)
   t27 = (v6835 + v6845)
   t28 = (v6857 + v6867)
   t29 = (v7325 & 0xffffffffffffff00)
   t30 = (v7459 * v7376)
   t31 = (v7376 * v7465)
   t32 = (v7467 + v7493)
   t33 = (v7461 - v7493)
   t34 = (v7513 + v7505)
   t35 = (v7497 + v7531)
   t36 = (v7523 - v7531)
   t37 = (v7515 - v7531)
   t38 = (v7535 + v7561)
   t39 = (v7551 - v7561)
   t40 = (v7583 + v7565)
   t41 = (v7615 - v7608)
   t42 = (v7617 + v7625)
   t43 = (v7641 - v7608)
   t44 = (v7649 + v7625)
   t45 = (v7627 - v7665)
   t46 = (v7685 + v7665)
   t47 = (v7701 + v7693)
   t48 = (v7703 + v7713)
   t49 = (v10903 ^ v8281)
   t50 = (v11040 - v11042)
   t51 = (v11044 + v11033)
   t52 = (v11060 - v11042)
   t53 = (v11107 + v11099)
   t54 = (v11140 * v11142)
   t55 = (v11633 * v11635)
   t56 = (v11684 * v11666)
   t57 = concat(extract<63:8>(v11666), 0x1)
   t58 = (v11918 * v11920)
   t59 = (v11962 ^ v8281)
   t60 = (v12620 * v12618)
   t61 = (v12626 >> 0x20)
   t62 = (v12635 >> 0x3c)
   t63 = (v12628 >> (zext<64>(extract<7:0>(v12637)) & 0x3f))
   t64 = (v12644 ^ v12622)
   t65 = (v12653 * v12618)
   t66 = (v12660 ^ v12614)
   t67 = (v12685 * v12664)
   t68 = -(v12687)
   t69 = (v12703 * v12664)
   t70 = (v12709 ^ v12614)
   t71 = (v12711 ^ v12705)
   t72 = (v12725 * v12664)
   t73 = (v12731 - v12727)
   t74 = extract<63:56>(v2048)
   t75 = extract<55:48>(v2048)
   t76 = extract<47:40>(v2048)
   t77 = extract<39:32>(v2048)
   t78 = extract<31:24>(v2048)
   t79 = extract<23:16>(v2048)
   t80 = extract<15:8>(v2048)
   t81 = extract<63:56>(v2050)
   t82 = extract<55:48>(v2050)
   t83 = extract<47:40>(v2050)
   t84 = extract<39:32>(v2050)
   t85 = extract<31:24>(v2050)
   t86 = extract<23:16>(v2050)
   t87 = extract<15:8>(v2050)
   t88 = extract<63:56>(v2054)
   t89 = extract<55:48>(v2054)
   t90 = extract<47:40>(v2054)
   t91 = extract<39:32>(v2054)
   t92 = extract<31:24>(v2054)
   t93 = extract<23:16>(v2054)
   t94 = extract<15:8>(v2054)
   t95 = extract<63:56>(v2058)
   t96 = extract<55:48>(v2058)
   t97 = extract<47:40>(v2058)
   t98 = extract<39:32>(v2058)
   t99 = extract<31:24>(v2058)
  t100 = extract<23:16>(v2058)
  t101 = extract<15:8>(v2058)
  t102 = extract<63:56>(v2056)
  t103 = extract<55:48>(v2056)
  t104 = extract<47:40>(v2056)
  t105 = extract<39:32>(v2056)
  t106 = extract<31:24>(v2056)
  t107 = extract<23:16>(v2056)
  t108 = extract<15:8>(v2056)
  t109 = extract<63:56>(v2051)
  t110 = extract<55:48>(v2051)
  t111 = extract<47:40>(v2051)
  t112 = extract<39:32>(v2051)
  t113 = extract<31:24>(v2051)
  t114 = extract<23:16>(v2051)
  t115 = extract<15:8>(v2051)
  t116 = extract<63:56>(v2053)
  t117 = extract<55:48>(v2053)
  t118 = extract<47:40>(v2053)
  t119 = extract<39:32>(v2053)
  t120 = extract<31:24>(v2053)
  t121 = extract<23:16>(v2053)
  t122 = extract<15:8>(v2053)
  t123 = extract<63:56>(v2055)
  t124 = extract<55:48>(v2055)
  t125 = extract<47:40>(v2055)
  t126 = extract<39:32>(v2055)
  t127 = extract<31:24>(v2055)
  t128 = extract<23:16>(v2055)
  t129 = extract<15:8>(v2055)
  t130 = extract<63:56>(v2057)
  t131 = extract<55:48>(v2057)
  t132 = extract<47:40>(v2057)
  t133 = extract<39:32>(v2057)
  t134 = extract<31:24>(v2057)
  t135 = extract<23:16>(v2057)
  t136 = extract<15:8>(v2057)
  t137 = extract<63:56>(v2403)
  t138 = extract<55:48>(v2403)
  t139 = extract<47:40>(v2403)
  t140 = extract<39:32>(v2403)
  t141 = extract<31:24>(v2403)
  t142 = extract<23:16>(v2403)
  t143 = extract<15:8>(v2403)
  t144 = extract<63:56>(v2059)
  t145 = extract<55:48>(v2059)
  t146 = extract<47:40>(v2059)
  t147 = extract<39:32>(v2059)
  t148 = extract<31:24>(v2059)
  t149 = extract<23:16>(v2059)
  t150 = extract<15:8>(v2059)
  t151 = extract<63:56>(v2049)
  t152 = extract<55:48>(v2049)
  t153 = extract<47:40>(v2049)
  t154 = extract<39:32>(v2049)
  t155 = extract<31:24>(v2049)
  t156 = extract<23:16>(v2049)
  t157 = extract<15:8>(v2049)
  t158 = extract<63:56>(v2805)
  t159 = extract<55:48>(v2805)
  t160 = extract<47:40>(v2805)
  t161 = extract<39:32>(v2805)
  t162 = extract<31:24>(v2805)
  t163 = extract<23:16>(v2805)
  t164 = extract<15:8>(v2805)
  t165 = extract<63:56>(v2818)
  t166 = extract<55:48>(v2818)
  t167 = extract<47:40>(v2818)
  t168 = extract<39:32>(v2818)
  t169 = extract<31:24>(v2818)
  t170 = extract<23:16>(v2818)
  t171 = extract<15:8>(v2818)
  t172 = extract<63:56>(v2948)
  t173 = extract<55:48>(v2948)
  t174 = extract<47:40>(v2948)
  t175 = extract<39:32>(v2948)
  t176 = extract<31:24>(v2948)
  t177 = extract<23:16>(v2948)
  t178 = extract<15:8>(v2948)
  t179 = extract<63:56>(v2974)
  t180 = extract<55:48>(v2974)
  t181 = extract<47:40>(v2974)
  t182 = extract<39:32>(v2974)
  t183 = extract<31:24>(v2974)
  t184 = extract<23:16>(v2974)
  t185 = extract<15:8>(v2974)
  t186 = extract<63:56>(v2989)
  t187 = extract<55:48>(v2989)
  t188 = extract<47:40>(v2989)
  t189 = extract<39:32>(v2989)
  t190 = extract<31:24>(v2989)
  t191 = extract<23:16>(v2989)
  t192 = extract<15:8>(v2989)
  t193 = extract<63:56>(v3002)
  t194 = extract<55:48>(v3002)
  t195 = extract<47:40>(v3002)
  t196 = extract<39:32>(v3002)
  t197 = extract<31:24>(v3002)
  t198 = extract<23:16>(v3002)
  t199 = extract<15:8>(v3002)
  t200 = extract<63:56>(v3015)
  t201 = extract<55:48>(v3015)
  t202 = extract<47:40>(v3015)
  t203 = extract<39:32>(v3015)
  t204 = extract<31:24>(v3015)
  t205 = extract<23:16>(v3015)
  t206 = extract<15:8>(v3015)
  t207 = extract<63:56>(v6631)
  t208 = extract<55:48>(v6631)
  t209 = extract<47:40>(v6631)
  t210 = extract<39:32>(v6631)
  t211 = extract<31:24>(v6631)
  t212 = extract<23:16>(v6631)
  t213 = extract<15:8>(v6631)
  t214 = extract<63:56>(v6520)
  t215 = extract<55:48>(v6520)
  t216 = extract<47:40>(v6520)
  t217 = extract<39:32>(v6520)
  t218 = extract<31:24>(v6520)
  t219 = extract<23:16>(v6520)
  t220 = extract<15:8>(v6520)
  t221 = extract<63:56>(v7284)
  t222 = extract<55:48>(v7284)
  t223 = extract<47:40>(v7284)
  t224 = extract<39:32>(v7284)
  t225 = extract<31:24>(v7284)
  t226 = extract<23:16>(v7284)
  t227 = extract<15:8>(v7284)
  t228 = extract<63:56>(v6871)
  t229 = extract<55:48>(v6871)
  t230 = extract<47:40>(v6871)
  t231 = extract<39:32>(v6871)
  t232 = extract<31:24>(v6871)
  t233 = extract<23:16>(v6871)
  t234 = extract<15:8>(v6871)
  t235 = extract<63:56>(v7587)
  t236 = extract<55:48>(v7587)
  t237 = extract<47:40>(v7587)
  t238 = extract<39:32>(v7587)
  t239 = extract<31:24>(v7587)
  t240 = extract<23:16>(v7587)
  t241 = extract<15:8>(v7587)
  t242 = extract<63:56>(v7717)
  t243 = extract<55:48>(v7717)
  t244 = extract<47:40>(v7717)
  t245 = extract<39:32>(v7717)
  t246 = extract<31:24>(v7717)
  t247 = extract<23:16>(v7717)
  t248 = extract<15:8>(v7717)
  t249 = extract<63:56>(v8047)
  t250 = extract<55:48>(v8047)
  t251 = extract<47:40>(v8047)
  t252 = extract<39:32>(v8047)
  t253 = extract<31:24>(v8047)
  t254 = extract<23:16>(v8047)
  t255 = extract<15:8>(v8047)
  t256 = extract<63:56>(v8087)
  t257 = extract<55:48>(v8087)
  t258 = extract<47:40>(v8087)
  t259 = extract<39:32>(v8087)
  t260 = extract<31:24>(v8087)
  t261 = extract<23:16>(v8087)
  t262 = extract<15:8>(v8087)
  t263 = extract<63:56>(v8100)
  t264 = extract<55:48>(v8100)
  t265 = extract<47:40>(v8100)
  t266 = extract<39:32>(v8100)
  t267 = extract<31:24>(v8100)
  t268 = extract<23:16>(v8100)
  t269 = extract<15:8>(v8100)
  t270 = extract<63:56>(v8191)
  t271 = extract<55:48>(v8191)
  t272 = extract<47:40>(v8191)
  t273 = extract<39:32>(v8191)
  t274 = extract<31:24>(v8191)
  t275 = extract<23:16>(v8191)
  t276 = extract<15:8>(v8191)
  t277 = extract<63:56>(v8227)
  t278 = extract<55:48>(v8227)
  t279 = extract<47:40>(v8227)
  t280 = extract<39:32>(v8227)
  t281 = extract<31:24>(v8227)
  t282 = extract<23:16>(v8227)
  t283 = extract<15:8>(v8227)
  t284 = extract<63:56>(v8242)
  t285 = extract<55:48>(v8242)
  t286 = extract<47:40>(v8242)
  t287 = extract<39:32>(v8242)
  t288 = extract<31:24>(v8242)
  t289 = extract<23:16>(v8242)
  t290 = extract<15:8>(v8242)
  t291 = extract<63:56>(v8268)
  t292 = extract<55:48>(v8268)
  t293 = extract<47:40>(v8268)
  t294 = extract<39:32>(v8268)
  t295 = extract<31:24>(v8268)
  t296 = extract<23:16>(v8268)
  t297 = extract<15:8>(v8268)
  t298 = extract<63:56>(v8281)
  t299 = extract<55:48>(v8281)
  t300 = extract<47:40>(v8281)
  t301 = extract<39:32>(v8281)
  t302 = extract<31:24>(v8281)
  t303 = extract<23:16>(v8281)
  t304 = extract<15:8>(v8281)
  t305 = extract<63:56>(v8294)
  t306 = extract<55:48>(v8294)
  t307 = extract<47:40>(v8294)
  t308 = extract<39:32>(v8294)
  t309 = extract<31:24>(v8294)
  t310 = extract<23:16>(v8294)
  t311 = extract<15:8>(v8294)
  t312 = extract<63:56>(v8307)
  t313 = extract<55:48>(v8307)
  t314 = extract<47:40>(v8307)
  t315 = extract<39:32>(v8307)
  t316 = extract<31:24>(v8307)
  t317 = extract<23:16>(v8307)
  t318 = extract<15:8>(v8307)
  t319 = extract<63:56>(v8320)
  t320 = extract<55:48>(v8320)
  t321 = extract<47:40>(v8320)
  t322 = extract<39:32>(v8320)
  t323 = extract<31:24>(v8320)
  t324 = extract<23:16>(v8320)
  t325 = extract<15:8>(v8320)
  t326 = extract<63:56>(v8333)
  t327 = extract<55:48>(v8333)
  t328 = extract<47:40>(v8333)
  t329 = extract<39:32>(v8333)
  t330 = extract<31:24>(v8333)
  t331 = extract<23:16>(v8333)
  t332 = extract<15:8>(v8333)
  t333 = extract<63:56>(v9721)
  t334 = extract<55:48>(v9721)
  t335 = extract<47:40>(v9721)
  t336 = extract<39:32>(v9721)
  t337 = extract<31:24>(v9721)
  t338 = extract<23:16>(v9721)
  t339 = extract<15:8>(v9721)
  t340 = extract<63:56>(v11121)
  t341 = extract<55:48>(v11121)
  t342 = extract<47:40>(v11121)
  t343 = extract<39:32>(v11121)
  t344 = extract<31:24>(v11121)
  t345 = extract<23:16>(v11121)
  t346 = extract<15:8>(v11121)
  t347 = extract<63:56>(v11154)
  t348 = extract<55:48>(v11154)
  t349 = extract<47:40>(v11154)
  t350 = extract<39:32>(v11154)
  t351 = extract<31:24>(v11154)
  t352 = extract<23:16>(v11154)
  t353 = extract<15:8>(v11154)
  t354 = extract<63:56>(v11793)
  t355 = extract<55:48>(v11793)
  t356 = extract<47:40>(v11793)
  t357 = extract<39:32>(v11793)
  t358 = extract<31:24>(v11793)
  t359 = extract<23:16>(v11793)
  t360 = extract<15:8>(v11793)
  t361 = extract<63:56>(v11806)
  t362 = extract<55:48>(v11806)
  t363 = extract<47:40>(v11806)
  t364 = extract<39:32>(v11806)
  t365 = extract<31:24>(v11806)
  t366 = extract<23:16>(v11806)
  t367 = extract<15:8>(v11806)
  t368 = extract<63:56>(v11658)
  t369 = extract<55:48>(v11658)
  t370 = extract<47:40>(v11658)
  t371 = extract<39:32>(v11658)
  t372 = extract<31:24>(v11658)
  t373 = extract<23:16>(v11658)
  t374 = extract<15:8>(v11658)
  t375 = extract<63:56>(v11899)
  t376 = extract<55:48>(v11899)
  t377 = extract<47:40>(v11899)
  t378 = extract<39:32>(v11899)
  t379 = extract<31:24>(v11899)
  t380 = extract<23:16>(v11899)
  t381 = extract<15:8>(v11899)
  t382 = extract<63:56>(v11932)
  t383 = extract<55:48>(v11932)
  t384 = extract<47:40>(v11932)
  t385 = extract<39:32>(v11932)
  t386 = extract<31:24>(v11932)
  t387 = extract<23:16>(v11932)
  t388 = extract<15:8>(v11932)
  t389 = extract<63:56>(v12492)
  t390 = extract<55:48>(v12492)
  t391 = extract<47:40>(v12492)
  t392 = extract<39:32>(v12492)
  t393 = extract<31:24>(v12492)
  t394 = extract<23:16>(v12492)
  t395 = extract<15:8>(v12492)
  t396 = extract<63:56>(v12500)
  t397 = extract<55:48>(v12500)
  t398 = extract<47:40>(v12500)
  t399 = extract<39:32>(v12500)
  t400 = extract<31:24>(v12500)
  t401 = extract<23:16>(v12500)
  t402 = extract<15:8>(v12500)
  t403 = extract<63:56>(v12532)
  t404 = extract<55:48>(v12532)
  t405 = extract<47:40>(v12532)
  t406 = extract<39:32>(v12532)
  t407 = extract<31:24>(v12532)
  t408 = extract<23:16>(v12532)
  t409 = extract<15:8>(v12532)
  t410 = extract<63:56>(v12530)
  t411 = extract<55:48>(v12530)
  t412 = extract<47:40>(v12530)
  t413 = extract<39:32>(v12530)
  t414 = extract<31:24>(v12530)
  t415 = extract<23:16>(v12530)
  t416 = extract<15:8>(v12530)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140236dd4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f41e99: mov rbp, rsp
    rbp = v2770;

    // 0x141f41ea3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f41eab: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f41eb7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f41ec0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141f41ec8: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141f41f07: mov r11, rcx
    r11 = v2877;

    // 0x141f41f0a: mov r8, rcx
    r8 = v2877;

    // 0x141f41f0d: mov rsi, rdi
    rsi = v2831;

    // 0x141f41f13: mov rcx, r11
    rcx = v2885;

    // 0x141f41f2f: imul rdi, rdx
    rdi = v2905;

    // 0x141f41f36: mov r9, rsi
    r9 = v2883;

    // 0x141f41f3c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141f41f4b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141f41f5a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141f41f69: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141f41f71: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141f41f80: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141f41f8f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141f41fac: mov rcx, r8
    rcx = v2881;

    // 0x141f41faf: mov rbx, r8
    rbx = v2881;

    // 0x141f41fb2: sub rcx, rax
    rcx = v3032;

    // 0x141f41fb5: imul rcx, rdx
    rcx = v3036;

    // 0x141f41fc9: mov rdi, r11
    rdi = v2885;

    // 0x141f41fdc: imul r8, rdx
    r8 = v3071;

    // 0x141f42000: mov rcx, r11
    rcx = v2885;

    // 0x141f42013: mov r8, rdx
    r8 = v2875;

    // 0x141f4201a: imul rdi, rdx
    rdi = v3129;

    // 0x141f42036: mov rdx, rbx
    rdx = v3034;

    // 0x141f42039: sub rdx, rax
    rdx = v3185;

    // 0x141f4203c: imul rdx, r8
    rdx = v3187;

    // 0x141f4206e: mov r15, rdi
    r15 = v3249;

    // 0x141f4208c: mov r13, rsi
    r13 = v2987;

    // 0x141f4208f: xor r13, r12
    r13 = v3291;

    // 0x141f42096: mov rcx, r13
    rcx = v3302;

    // 0x141f4209d: mov r14, r13
    r14 = v3302;

    // 0x141f420c5: mov r12, rsi
    r12 = v2987;

    // 0x141f420c8: xor r12, r15
    r12 = v3352;

    // 0x141f420cf: mov rcx, r12
    rcx = v3363;

    // 0x141f420d6: mov rax, r12
    rax = v3363;

    // 0x141f42101: mov r12, rsi
    r12 = v2987;

    // 0x141f42108: xor r12, r14
    r12 = v3419;

    // 0x141f4210f: mov rcx, r12
    rcx = v3441;

    // 0x141f42116: mov r13, r12
    r13 = v3441;

    // 0x141f42141: or rcx, r15
    rcx = v3412;

    // 0x141f42152: mov r12, rsi
    r12 = v2987;

    // 0x141f42155: xor r12, r15
    r12 = v3524;

    // 0x141f4215c: mov rcx, r12
    rcx = v3535;

    // 0x141f42163: mov r13, r12
    r13 = v3535;

    // 0x141f4218f: mov rax, rcx
    rax = v3596;

    // 0x141f42199: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3172;

    // 0x141f4219d: sub r8, rsi
    r8 = v3616;

    // 0x141f421b0: imul r10, rax
    r10 = v3333;

    // 0x141f421b7: lea rax, [rdx + rsi]
    rax = v3195;

    // 0x141f421bb: imul rcx, rbx
    rcx = v3656;

    // 0x141f421cd: mov r10, rax
    r10 = v3670;

    // 0x141f421d0: mov rsi, rax
    rsi = v3670;

    // 0x141f421d3: xor r10, r8
    r10 = v3672;

    // 0x141f421da: mov rcx, r10
    rcx = v3685;

    // 0x141f421e1: mov rax, r10
    rax = v3685;

    // 0x141f421fc: mov r10, rsi
    r10 = v3676;

    // 0x141f421ff: xor r10, r8
    r10 = v3725;

    // 0x141f42206: mov rcx, r10
    rcx = v3736;

    // 0x141f4220d: mov r14, r10
    r14 = v3736;

    // 0x141f42238: mov r14, rsi
    r14 = v3676;

    // 0x141f4223b: mov r12, rsi
    r12 = v3676;

    // 0x141f42242: xor r14, r10
    r14 = v3792;

    // 0x141f42249: mov rcx, r14
    rcx = v3816;

    // 0x141f42250: mov r15, r14
    r15 = v3816;

    // 0x141f4227f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2833;

    // 0x141f42296: or rcx, r8
    rcx = v3785;

    // 0x141f422a7: xor r12, r8
    r12 = v3920;

    // 0x141f422ae: mov rcx, r12
    rcx = v3929;

    // 0x141f422b5: mov r13, r12
    r13 = v3929;

    // 0x141f422e5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3253;

    // 0x141f422fd: mov r13, rdx
    r13 = v3885;

    // 0x141f42300: mov r15, rbx
    r15 = v4008;

    // 0x141f42313: imul rcx, rax
    rcx = v4010;

    // 0x141f4231d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3596;

    // 0x141f42321: imul r12, rdx
    r12 = v4043;

    // 0x141f4232b: imul r10, qword ptr [rbp - 0x10]
    r10 = v4055;

    // 0x141f4234a: mov rax, qword ptr [rbp - 0x18]
    rax = v3227;

    // 0x141f4234e: imul r14, rax
    r14 = v4107;

    // 0x141f42398: mov rcx, r9
    rcx = v2938;

    // 0x141f423c2: mov r14, rbx
    r14 = v4008;

    // 0x141f423c5: mov r9, rbx
    r9 = v4008;

    // 0x141f423d8: imul r10, rsi
    r10 = v4235;

    // 0x141f423ef: imul r15, rdx
    r15 = v4266;

    // 0x141f423f9: imul r14, rax
    r14 = v4308;

    // 0x141f423fd: mov r11, r12
    r11 = v4158;

    // 0x141f42400: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2913;

    // 0x141f42407: imul r11, rax
    r11 = v4332;

    // 0x141f4242c: sub rdi, r12
    rdi = v3249;

    // 0x141f4242f: imul rdi, qword ptr [rbp - 0x38]
    rdi = v4382;

    // 0x141f42434: mov r14, qword ptr [rbp - 0x40]
    r14 = v2938;

    // 0x141f42438: sub r14, r12
    r14 = v4394;

    // 0x141f4243b: mov rbx, r12
    rbx = v4158;

    // 0x141f42454: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2875;

    // 0x141f42458: imul r10, rsi
    r10 = v4431;

    // 0x141f4247c: mov r15, r9
    r15 = v4254;

    // 0x141f4248f: mov r8, qword ptr [rbp - 0x28]
    r8 = v3596;

    // 0x141f42493: imul r12, r8
    r12 = v4492;

    // 0x141f4249d: mov rax, qword ptr [rbp - 0x30]
    rax = v4191;

    // 0x141f424a1: imul rdx, rax
    rdx = v4463;

    // 0x141f424b8: add rdi, rbx
    rdi = v4390;

    // 0x141f424bb: mov r12, rbx
    r12 = v4404;

    // 0x141f424c4: imul r11, qword ptr [rbp - 0x18]
    r11 = v4546;

    // 0x141f424c9: mov r10, qword ptr [r11 + rdi]
    r10 = v4344;

    // 0x141f424ea: imul rdx, rsi
    rdx = v4605;

    // 0x141f4253b: imul r11, rax
    r11 = v4644;

    // 0x141f42556: imul r14, r8
    r14 = v4671;

    // 0x141f42571: sub rcx, r10
    rcx = v4767;

    // 0x141f4258b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3676;

    // 0x141f4258f: xor r9, rdi
    r9 = v4793;

    // 0x141f42596: mov rcx, r9
    rcx = v4804;

    // 0x141f4259d: mov r15, r9
    r15 = v4804;

    // 0x141f425c9: mov rsi, r12
    rsi = v4562;

    // 0x141f425cc: mov r15, r12
    r15 = v4562;

    // 0x141f425cf: xor r15, rdi
    r15 = v4861;

    // 0x141f425d6: mov rcx, r15
    rcx = v4874;

    // 0x141f425dd: mov r9, r15
    r9 = v4874;

    // 0x141f425f1: mov rax, rsi
    rax = v4863;

    // 0x141f425f4: xor rax, r12
    rax = v4903;

    // 0x141f425fb: mov rcx, rax
    rcx = v4914;

    // 0x141f42602: mov rdx, rax
    rdx = v4914;

    // 0x141f42634: mov r9, rsi
    r9 = v4863;

    // 0x141f4263e: xor r9, rax
    r9 = v4981;

    // 0x141f42645: mov rcx, r9
    rcx = v5003;

    // 0x141f4264c: mov r15, r9
    r15 = v5003;

    // 0x141f42677: xor rsi, rax
    rsi = v5059;

    // 0x141f4267e: mov rcx, rsi
    rcx = v5068;

    // 0x141f42685: mov r12, rsi
    r12 = v5068;

    // 0x141f426a9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3227;

    // 0x141f426ad: imul rbx, rcx
    rbx = v4750;

    // 0x141f426b1: imul r11, rcx
    r11 = v4785;

    // 0x141f426b5: add r11, r10
    r11 = v5137;

    // 0x141f426c0: mov rdi, rdx
    rdi = v5163;

    // 0x141f426cd: mov rdx, r10
    rdx = v4584;

    // 0x141f426d0: mov r15, r10
    r15 = v4584;

    // 0x141f426d3: xor rdx, rax
    rdx = v5167;

    // 0x141f426da: mov rcx, rdx
    rcx = v5180;

    // 0x141f426e1: mov r9, rdx
    r9 = v5180;

    // 0x141f426ee: mov r10, rdi
    r10 = v5209;

    // 0x141f42706: mov rdi, r15
    rdi = v5171;

    // 0x141f42709: xor rdi, rdx
    rdi = v5240;

    // 0x141f42710: mov rcx, rdi
    rcx = v5251;

    // 0x141f42717: mov rax, rdi
    rax = v5251;

    // 0x141f42742: mov r8, r15
    r8 = v5171;

    // 0x141f42745: xor r8, rdx
    r8 = v5307;

    // 0x141f4274c: mov rcx, r8
    rcx = v5318;

    // 0x141f42753: mov r9, r8
    r9 = v5318;

    // 0x141f4277f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2875;

    // 0x141f42794: sub r8, r14
    r8 = v5417;

    // 0x141f4279e: imul r8, rdx
    r8 = v5427;

    // 0x141f427b2: mov r9, r15
    r9 = v5171;

    // 0x141f427b5: xor r9, rdi
    r9 = v5448;

    // 0x141f427bc: mov rcx, r9
    rcx = v5459;

    // 0x141f427c3: mov r12, r9
    r12 = v5459;

    // 0x141f427cd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4709;

    // 0x141f427dc: mov rsi, r10
    rsi = v5397;

    // 0x141f42800: mov rdi, rdx
    rdi = v5544;

    // 0x141f42811: mov rsi, r15
    rsi = v5171;

    // 0x141f42814: xor rsi, rdx
    rsi = v5564;

    // 0x141f4281b: mov rcx, rsi
    rcx = v5575;

    // 0x141f42822: mov r9, rsi
    r9 = v5575;

    // 0x141f42836: sub r9, r14
    r9 = v5615;

    // 0x141f42840: mov rax, r9
    rax = v5622;

    // 0x141f42861: mov rdi, r15
    rdi = v5171;

    // 0x141f42864: xor rdi, rax
    rdi = v5665;

    // 0x141f4286b: mov rcx, rdi
    rcx = v5676;

    // 0x141f42872: mov rdx, rdi
    rdx = v5676;

    // 0x141f4287c: add rsi, r8
    rsi = v5435;

    // 0x141f42890: mov rdi, r15
    rdi = v5171;

    // 0x141f42893: xor rdi, rax
    rdi = v5724;

    // 0x141f4289a: mov rcx, rdi
    rcx = v5735;

    // 0x141f428a1: mov r8, rdi
    r8 = v5735;

    // 0x141f428cc: mov rdi, r15
    rdi = v5171;

    // 0x141f428cf: mov r11, r15
    r11 = v5171;

    // 0x141f428d2: xor rdi, rdx
    rdi = v5791;

    // 0x141f428d9: mov rcx, rdi
    rcx = v5804;

    // 0x141f428e0: mov r9, rdi
    r9 = v5804;

    // 0x141f4290a: mov r15, qword ptr [rbp - 0x30]
    r15 = v4191;

    // 0x141f42911: lea r9, [r14 + rsi]
    r9 = v5705;

    // 0x141f42929: imul rdi, rdx
    rdi = v5884;

    // 0x141f4293d: mov r10, r11
    r10 = v5795;

    // 0x141f42940: mov r12, r11
    r12 = v5795;

    // 0x141f42947: xor r10, rdx
    r10 = v5918;

    // 0x141f4294e: mov rcx, r10
    rcx = v5942;

    // 0x141f42955: mov r11, r10
    r11 = v5942;

    // 0x141f4297e: mov r11, rdx
    r11 = v6013;

    // 0x141f4298b: mov r10, r12
    r10 = v5922;

    // 0x141f4298e: xor r10, rdx
    r10 = v6017;

    // 0x141f42995: mov rcx, r10
    rcx = v6028;

    // 0x141f4299c: mov r12, r10
    r12 = v6028;

    // 0x141f429b6: sub r12, r14
    r12 = v6077;

    // 0x141f429b9: mov rcx, r12
    rcx = v6084;

    // 0x141f429d3: lea r8, [rdi + rax]
    r8 = v5905;

    // 0x141f429f1: mov r13, qword ptr [rbp - 0x78]
    r13 = v2987;

    // 0x141f429f5: mov r9, r13
    r9 = v6146;

    // 0x141f429f8: xor r9, r10
    r9 = v6144;

    // 0x141f429ff: mov rcx, r9
    rcx = v6157;

    // 0x141f42a06: mov r15, r9
    r15 = v6157;

    // 0x141f42a1e: sub r15, r14
    r15 = v6197;

    // 0x141f42a21: mov rcx, r15
    rcx = v6204;

    // 0x141f42a2a: sub rcx, rax
    rcx = v6222;

    // 0x141f42a2d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3596;

    // 0x141f42a31: mov rax, qword ptr [rbp - 0x18]
    rax = v3227;

    // 0x141f42a3d: imul rdx, rax
    rdx = v6136;

    // 0x141f42a41: mov r14, rax
    r14 = v6256;

    // 0x141f42a6b: imul rax, rdi
    rax = v6274;

    // 0x141f42a6f: mov rsi, rdi
    rsi = v6242;

    // 0x141f42a79: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2805;

    // 0x141f42a80: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2913;

    // 0x141f42a84: sub rdx, rcx
    rdx = t1;

    // 0x141f42a92: mov r10, qword ptr [rbp - 0x20]
    r10 = v5544;

    // 0x141f42a96: or rax, r10
    rax = v6371;

    // 0x141f42a9d: add rcx, rax
    rcx = v6343;

    // 0x141f42aa0: mov r8, qword ptr [rbp - 0x88]
    r8 = v2989;

    // 0x141f42aa7: sub r8, rcx
    r8 = t2;

    // 0x141f42aaa: imul r8, qword ptr [rbp - 0x10]
    r8 = v6394;

    // 0x141f42aaf: add rax, r8
    rax = v6402;

    // 0x141f42ab2: sub rdx, rax
    rdx = t3;

    // 0x141f42ab5: add r8, rcx
    r8 = t4;

    // 0x141f42ab8: mov rax, rdx
    rax = v6414;

    // 0x141f42abb: mov r9, r11
    r9 = v6059;

    // 0x141f42ac2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5795;

    // 0x141f42ac6: sub rcx, r8
    rcx = t5;

    // 0x141f42ac9: sub rcx, rax
    rcx = v6440;

    // 0x141f42acc: sub rdx, rax
    rdx = v6414;

    // 0x141f42acf: add r8, rax
    r8 = v6422;

    // 0x141f42ad2: imul rcx, r14
    rcx = v6448;

    // 0x141f42ada: mov rax, rdx
    rax = v6456;

    // 0x141f42add: sub rax, rcx
    rax = t6;

    // 0x141f42ae0: add r8, rcx
    r8 = t7;

    // 0x141f42ae3: imul rax, rdi
    rax = v6489;

    // 0x141f42aeb: add r8, rax
    r8 = t8;

    // 0x141f42af1: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2818;

    // 0x141f42af5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2948;

    // 0x141f42afc: sub rdi, rdx
    rdi = t9;

    // 0x141f42b07: or r11, r9
    r11 = v6432;

    // 0x141f42b0a: mov rax, r11
    rax = v6556;

    // 0x141f42b11: mov rbx, r13
    rbx = v6146;

    // 0x141f42b14: mov rcx, r13
    rcx = v6146;

    // 0x141f42b17: sub rcx, rdx
    rcx = t10;

    // 0x141f42b1a: add rdx, rax
    rdx = v6537;

    // 0x141f42b1d: sub rcx, rax
    rcx = v6573;

    // 0x141f42b20: sub rdi, rax
    rdi = v6539;

    // 0x141f42b23: imul rcx, r14
    rcx = v6589;

    // 0x141f42b27: add rdx, rcx
    rdx = t11;

    // 0x141f42b2a: mov rax, rdi
    rax = v6597;

    // 0x141f42b2d: sub rax, rcx
    rax = t12;

    // 0x141f42b30: imul rax, rsi
    rax = v6619;

    // 0x141f42b34: add rax, rdx
    rax = t13;

    // 0x141f42b49: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2974;

    // 0x141f42b50: imul rcx, r14
    rcx = t14;

    // 0x141f42b54: or r10, qword ptr [rbp - 0x38]
    r10 = v5399;

    // 0x141f42b58: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5892;

    // 0x141f42b5c: mov rdi, rsi
    rdi = v6667;

    // 0x141f42b5f: mov r13, r9
    r13 = v6432;

    // 0x141f42b69: or rdi, r9
    rdi = v6669;

    // 0x141f42b6f: mov rdx, r10
    rdx = v6660;

    // 0x141f42b72: imul rdx, r14
    rdx = v6654;

    // 0x141f42b80: mov r10, rdx
    r10 = v6700;

    // 0x141f42b83: imul r10, r9
    r10 = t15;

    // 0x141f42b87: add r10, rcx
    r10 = t16;

    // 0x141f42b8a: imul rdx, rax
    rdx = t17;

    // 0x141f42bad: imul rcx, r14
    rcx = t18;

    // 0x141f42bb1: imul r14, r9
    r14 = t19;

    // 0x141f42bb5: add rcx, rdx
    rcx = t20;

    // 0x141f42bb8: add rax, rcx
    rax = t21;

    // 0x141f42bbb: imul rax, rsi
    rax = v6761;

    // 0x141f42bbf: sub rdx, rax
    rdx = t22;

    // 0x141f42bc2: add rdx, r14
    rdx = t23;

    // 0x141f42bc5: add rcx, qword ptr [rbp - 0x58]
    rcx = v6753;

    // 0x141f42bc9: sub rcx, rax
    rcx = t24;

    // 0x141f42bcc: add rax, r10
    rax = t25;

    // 0x141f42bcf: mov r9, rdx
    r9 = v6781;

    // 0x141f42bd6: sub rcx, r9
    rcx = v6797;

    // 0x141f42bd9: sub rdx, r9
    rdx = v6781;

    // 0x141f42bdc: add rax, r9
    rax = v6805;

    // 0x141f42bdf: mov r14, qword ptr [rbp - 0x30]
    r14 = v6262;

    // 0x141f42be3: imul rcx, r14
    rcx = v6819;

    // 0x141f42be7: sub rdx, rcx
    rdx = t26;

    // 0x141f42bea: add rax, rcx
    rax = t27;

    // 0x141f42bed: mov r10, qword ptr [rbp - 0x28]
    r10 = v6242;

    // 0x141f42bf1: imul rdx, r10
    rdx = v6849;

    // 0x141f42bf5: add rax, rdx
    rax = t28;

    // 0x141f42bf8: mov r9, qword ptr [rbp - 0x80]
    r9 = v3172;

    // 0x141f42bfc: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4863;

    // 0x141f42c03: sub r9, rsi
    r9 = v6879;

    // 0x141f42c0b: mov rdx, rbx
    rdx = v6569;

    // 0x141f42c0e: sub rdx, rsi
    rdx = v6895;

    // 0x141f42c11: sub rdx, r9
    rdx = v6897;

    // 0x141f42c14: mov rcx, rdi
    rcx = v6691;

    // 0x141f42c1b: add r9, rcx
    r9 = v6915;

    // 0x141f42c1e: sub rdx, rcx
    rdx = v6905;

    // 0x141f42c21: add rsi, r9
    rsi = v6919;

    // 0x141f42c2b: add rsi, r9
    rsi = v6951;

    // 0x141f42c2e: sub rdx, r9
    rdx = v6927;

    // 0x141f42c3f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5795;

    // 0x141f42c43: mov r10, rbx
    r10 = v6977;

    // 0x141f42c46: xor r10, r9
    r10 = v6975;

    // 0x141f42c4d: mov rcx, r10
    rcx = v6988;

    // 0x141f42c54: mov r14, r10
    r14 = v6988;

    // 0x141f42c5b: shr r14, cl
    r14 = v7003;

    // 0x141f42c5e: add rdx, rsi
    rdx = v6955;

    // 0x141f42c72: mov r10, rbx
    r10 = v6977;

    // 0x141f42c75: mov rsi, rbx
    rsi = v6977;

    // 0x141f42c78: xor r10, r9
    r10 = v7036;

    // 0x141f42c7f: mov rcx, r10
    rcx = v7049;

    // 0x141f42c86: mov r13, r10
    r13 = v7049;

    // 0x141f42cb1: mov r14, rsi
    r14 = v7040;

    // 0x141f42cb4: xor r14, r9
    r14 = v7105;

    // 0x141f42cbb: mov rcx, r14
    rcx = v7116;

    // 0x141f42cc2: mov r10, r14
    r10 = v7116;

    // 0x141f42ced: xor rsi, r9
    rsi = v7172;

    // 0x141f42cf4: mov rcx, rsi
    rcx = v7181;

    // 0x141f42cfb: mov r10, rsi
    r10 = v7181;

    // 0x141f42d05: or r14, rbx
    r14 = v7098;

    // 0x141f42d22: or rcx, r14
    rcx = v7210;

    // 0x141f42d25: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2673;

    // 0x141f42d2c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6322;

    // 0x141f42d37: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6631;

    // 0x141f42d4d: mov r8, r14
    r8 = v7258;

    // 0x141f42d54: mov r13, qword ptr [rbp - 0x88]
    r13 = v2989;

    // 0x141f42d5b: mov r9, r13
    r9 = v7323;

    // 0x141f42d5e: and r9, 0xffffffffffffff00
    r9 = t29;

    // 0x141f42d6f: mov rax, qword ptr [rbp - 0x58]
    rax = v3676;

    // 0x141f42d73: mov rsi, rax
    rsi = v7336;

    // 0x141f42d76: xor rsi, r14
    rsi = v7334;

    // 0x141f42d7d: mov rcx, rsi
    rcx = v7347;

    // 0x141f42d84: mov rdx, rsi
    rdx = v7347;

    // 0x141f42d8b: shr rdx, cl
    rdx = v7362;

    // 0x141f42d8e: or r10, r9
    r10 = v7327;

    // 0x141f42d9b: xor rax, r9
    rax = v7383;

    // 0x141f42da2: mov rcx, rax
    rcx = v7392;

    // 0x141f42da9: mov rbx, rax
    rbx = v7392;

    // 0x141f42ddb: imul rax, r10
    rax = t30;

    // 0x141f42de9: imul r10, rdx
    r10 = t31;

    // 0x141f42dfe: add rdx, rax
    rdx = v7461;

    // 0x141f42e01: imul rdx, qword ptr [rbp - 0x48]
    rdx = v7485;

    // 0x141f42e06: add r10, rdx
    r10 = t32;

    // 0x141f42e09: sub rax, rdx
    rax = t33;

    // 0x141f42e0c: mov rcx, r13
    rcx = v7323;

    // 0x141f42e0f: add rcx, rax
    rcx = t34;

    // 0x141f42e12: add rax, qword ptr [rbp - 0x78]
    rax = v7505;

    // 0x141f42e16: imul rdi, rcx
    rdi = v7515;

    // 0x141f42e1a: add r10, rdi
    r10 = t35;

    // 0x141f42e1d: sub rax, rdi
    rax = t36;

    // 0x141f42e20: sub rcx, rdi
    rcx = t37;

    // 0x141f42e23: mov r9, qword ptr [rbp - 0x30]
    r9 = v6262;

    // 0x141f42e27: imul rax, r9
    rax = v7543;

    // 0x141f42e2b: add r10, rax
    r10 = t38;

    // 0x141f42e2e: sub rcx, rax
    rcx = t39;

    // 0x141f42e31: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6242;

    // 0x141f42e35: imul rcx, rdi
    rcx = v7573;

    // 0x141f42e39: add rcx, r10
    rcx = t40;

    // 0x141f42e51: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3015;

    // 0x141f42e58: sub rdx, rax
    rdx = t41;

    // 0x141f42e65: add rdx, rcx
    rdx = t42;

    // 0x141f42e6c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3002;

    // 0x141f42e73: sub rsi, r11
    rsi = v7639;

    // 0x141f42e76: sub rsi, rax
    rsi = t43;

    // 0x141f42e79: add rsi, rcx
    rsi = t44;

    // 0x141f42e7c: imul rsi, r9
    rsi = v7657;

    // 0x141f42e80: sub rdx, rsi
    rdx = t45;

    // 0x141f42e83: sub rdx, r11
    rdx = v7669;

    // 0x141f42e86: add r11, rax
    r11 = v7608;

    // 0x141f42e89: add r11, rsi
    r11 = t46;

    // 0x141f42e96: add rax, r11
    rax = t47;

    // 0x141f42e99: mov r10, rdi
    r10 = v7581;

    // 0x141f42e9c: imul rdx, rdi
    rdx = v7677;

    // 0x141f42ea0: add rax, rdx
    rax = t48;

    // 0x141f42eaa: mov r11, r8
    r11 = v7319;

    // 0x141f42ebe: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5544;

    // 0x141f42ec6: sub r12, rax
    r12 = v6084;

    // 0x141f42ed6: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6432;

    // 0x141f42ee1: sub r15, rax
    r15 = v6204;

    // 0x141f42ee4: sub r15, rcx
    r15 = v7778;

    // 0x141f42ef4: add rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x141f42ef8: add rax, rcx
    rax = v7804;

    // 0x141f42f08: imul rdx, r10
    rdx = v7796;

    // 0x141f42f20: mov r8, qword ptr [rbp - 0x38]
    r8 = v5399;

    // 0x141f42f24: imul rax, r8
    rax = v7853;

    // 0x141f42f32: imul r8, rcx
    r8 = v7861;

    // 0x141f42f47: sub r8, rcx
    r8 = v7863;

    // 0x141f42f57: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7891;

    // 0x141f42f70: sub r8, rsi
    r8 = v7903;

    // 0x141f42f80: imul rdi, r9
    rdi = v7935;

    // 0x141f42f87: mov r9, r8
    r9 = v7947;

    // 0x141f42f97: imul r8, r10
    r8 = v7959;

    // 0x141f42fa2: add rax, rcx
    rax = v7971;

    // 0x141f42fa8: add rax, rsi
    rax = v7987;

    // 0x141f42fc2: mov r12, r11
    r12 = v7736;

    // 0x141f42fcc: pop rbp
    rbp = v2057;

    // 0x140a3598a: mov rbp, rsp
    rbp = v8052;

    // 0x140a35994: mov rax, qword ptr [r12]
    rax = v7260;

    // 0x140a3599f: mov rax, qword ptr [r12 + 8]
    rax = v6520;

    // 0x140a359a8: mov rax, qword ptr [r12 + 0x30]
    rax = v7284;

    // 0x140a359b6: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140a359be: mov r13, qword ptr [r12 + 0x198]
    r13 = v7834;

    // 0x140a35a00: mov rcx, r11
    rcx = v8169;

    // 0x140a35a13: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a35a23: add rsi, rax
    rsi = v8161;

    // 0x140a35a2d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140a35a39: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x140a35a41: mov rax, qword ptr [r12 + 0xe8]
    rax = v6871;

    // 0x140a35a50: mov rax, qword ptr [r12 + 0xf0]
    rax = v7017;

    // 0x140a35a5c: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140a35a6b: mov rax, qword ptr [r12 + 0x100]
    rax = v7587;

    // 0x140a35a77: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140a35a86: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140a35a95: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a35aa4: mov rax, qword ptr [r12 + 0x170]
    rax = v7717;

    // 0x140a35ad2: mov rcx, r11
    rcx = v8169;

    // 0x140a35ad8: mov rax, rcx
    rax = v8372;

    // 0x140a35af2: add r9, rsi
    r9 = v8404;

    // 0x140a35b20: add rdi, rsi
    rdi = v8451;

    // 0x140a35b35: mov r14, rax
    r14 = v8495;

    // 0x140a35b45: mov rsi, r8
    rsi = v8115;

    // 0x140a35b48: mov r12, r8
    r12 = v8115;

    // 0x140a35b8c: mov rsi, r14
    rsi = v8497;

    // 0x140a35ba9: add rax, rcx
    rax = v8551;

    // 0x140a35be1: sub rcx, r8
    rcx = v8673;

    // 0x140a35bf4: add rax, r8
    rax = v8699;

    // 0x140a35bff: add rax, r14
    rax = v8707;

    // 0x140a35c13: mov r12, r13
    r12 = v8117;

    // 0x140a35c3a: add rcx, r8
    rcx = v8753;

    // 0x140a35c6e: sub r8, r14
    r8 = v8839;

    // 0x140a35c81: add rcx, r14
    rcx = v8865;

    // 0x140a35c95: add rax, r13
    rax = v8883;

    // 0x140a35ca9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8348;

    // 0x140a35cad: mov r14, rsi
    r14 = v8916;

    // 0x140a35cb0: xor r14, r8
    r14 = v8914;

    // 0x140a35cb7: mov rcx, r14
    rcx = v8927;

    // 0x140a35cbe: mov rax, r14
    rax = v8927;

    // 0x140a35cd2: mov r13, rsi
    r13 = v8916;

    // 0x140a35cd5: mov r15, rsi
    r15 = v8916;

    // 0x140a35cd8: xor r13, rdx
    r13 = v8956;

    // 0x140a35cdf: mov rcx, r13
    rcx = v8969;

    // 0x140a35ce6: mov rsi, r13
    rsi = v8969;

    // 0x140a35d08: mov r14, r15
    r14 = v8960;

    // 0x140a35d0b: xor r14, rdx
    r14 = v9020;

    // 0x140a35d12: mov rcx, r14
    rcx = v9031;

    // 0x140a35d19: mov r8, r14
    r8 = v9031;

    // 0x140a35d20: shr r8, cl
    r8 = v9046;

    // 0x140a35d37: mov r14, r15
    r14 = v8960;

    // 0x140a35d3a: xor r14, rdx
    r14 = v9078;

    // 0x140a35d41: mov rcx, r14
    rcx = v9089;

    // 0x140a35d48: mov r13, r14
    r13 = v9089;

    // 0x140a35da1: mov rax, r15
    rax = v8960;

    // 0x140a35da4: xor rax, rdx
    rax = v9198;

    // 0x140a35dab: mov rcx, rax
    rcx = v9209;

    // 0x140a35db2: mov r13, rax
    r13 = v9209;

    // 0x140a35dff: mov rdi, rcx
    rdi = v9303;

    // 0x140a35e0c: mov rsi, r10
    rsi = v8113;

    // 0x140a35e16: mov rcx, rsi
    rcx = v9318;

    // 0x140a35e1d: mov rax, rsi
    rax = v9318;

    // 0x140a35e2a: mov r13, rdi
    r13 = v9347;

    // 0x140a35e42: mov rsi, r10
    rsi = v8113;

    // 0x140a35e4c: mov rcx, rsi
    rcx = v9389;

    // 0x140a35e53: mov rdi, rsi
    rdi = v9389;

    // 0x140a35e74: mov r9, rcx
    r9 = v9438;

    // 0x140a35e88: mov rsi, r10
    rsi = v8113;

    // 0x140a35e92: mov rcx, rsi
    rcx = v9469;

    // 0x140a35e99: mov r8, rsi
    r8 = v9469;

    // 0x140a35eb7: mov rsi, r10
    rsi = v8113;

    // 0x140a35ec1: mov rcx, rsi
    rcx = v9527;

    // 0x140a35ec8: mov rdi, rsi
    rdi = v9527;

    // 0x140a35edf: mov r15, rcx
    r15 = v9558;

    // 0x140a35f00: mov rsi, rcx
    rsi = v9598;

    // 0x140a35f21: sub r8, r14
    r8 = v9642;

    // 0x140a35f28: mov rcx, r15
    rcx = v9565;

    // 0x140a35f36: mov rdi, rdx
    rdi = v9679;

    // 0x140a35f4a: mov rcx, r10
    rcx = v9692;

    // 0x140a35f51: mov rsi, r10
    rsi = v9692;

    // 0x140a35f5b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8191;

    // 0x140a35f7d: add r8, r14
    r8 = v9618;

    // 0x140a35f80: sub rsi, r8
    rsi = v9765;

    // 0x140a35f94: add r15, r8
    r15 = v9772;

    // 0x140a35fa1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8255;

    // 0x140a35fa5: mov rsi, rdi
    rsi = v9812;

    // 0x140a35fa8: xor rsi, rax
    rsi = v9810;

    // 0x140a35faf: mov rcx, rsi
    rcx = v9823;

    // 0x140a35fb6: mov rdx, rsi
    rdx = v9823;

    // 0x140a35fc3: mov rsi, rdi
    rsi = v9812;

    // 0x140a35fc6: mov r14, rdi
    r14 = v9812;

    // 0x140a35fd3: xor rsi, r8
    rsi = v9863;

    // 0x140a35fda: mov rcx, rsi
    rcx = v9872;

    // 0x140a35fe1: mov rdi, rsi
    rdi = v9872;

    // 0x140a35ff9: mov rax, r14
    rax = v9861;

    // 0x140a36006: xor rax, rsi
    rax = v9925;

    // 0x140a3600d: mov rcx, rax
    rcx = v9934;

    // 0x140a36014: mov r8, rax
    r8 = v9934;

    // 0x140a36042: mov r13, r12
    r13 = v8751;

    // 0x140a36048: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8612;

    // 0x140a36059: sub r12, r15
    r12 = v10012;

    // 0x140a36070: mov rsi, r14
    rsi = v9861;

    // 0x140a3607d: xor rsi, rdi
    rsi = v10057;

    // 0x140a36084: mov rcx, rsi
    rcx = v10066;

    // 0x140a3608b: mov r8, rsi
    r8 = v10066;

    // 0x140a360b2: mov r10, rsi
    r10 = v10130;

    // 0x140a360b5: mov rsi, r14
    rsi = v9861;

    // 0x140a360c2: xor rsi, rdi
    rsi = v10136;

    // 0x140a360c9: mov rcx, rsi
    rcx = v10145;

    // 0x140a360d0: mov r8, rsi
    r8 = v10145;

    // 0x140a360e0: mov rbx, r10
    rbx = v10176;

    // 0x140a360f8: mov rax, r8
    rax = v10207;

    // 0x140a360fb: sub rax, r15
    rax = v10225;

    // 0x140a360fe: sub rax, r12
    rax = v10227;

    // 0x140a36101: mov rdx, r14
    rdx = v9861;

    // 0x140a3610e: xor rdx, rsi
    rdx = v10245;

    // 0x140a36115: mov rcx, rdx
    rcx = v10254;

    // 0x140a3611c: mov rdi, rdx
    rdi = v10254;

    // 0x140a3613a: mov rax, r14
    rax = v9861;

    // 0x140a36147: xor rax, rdx
    rax = v10306;

    // 0x140a3614e: mov rcx, rax
    rcx = v10315;

    // 0x140a36155: mov rsi, rax
    rsi = v10315;

    // 0x140a3615c: shr rsi, cl
    rsi = v10330;

    // 0x140a36176: mov rax, r14
    rax = v9861;

    // 0x140a36183: xor rax, rdi
    rax = v10373;

    // 0x140a3618a: mov rcx, rax
    rcx = v10382;

    // 0x140a36191: mov r10, rax
    r10 = v10382;

    // 0x140a361b6: mov r8, qword ptr [rbp - 0x20]
    r8 = v8585;

    // 0x140a361c4: add rdi, r15
    rdi = v9802;

    // 0x140a361d1: sub rax, rdi
    rax = v10463;

    // 0x140a361e6: mov r10, r14
    r10 = v9861;

    // 0x140a361e9: mov r9, r14
    r9 = v9861;

    // 0x140a361f6: xor r10, rbx
    r10 = v10503;

    // 0x140a361fd: mov rcx, r10
    rcx = v10512;

    // 0x140a36204: mov r14, r10
    r14 = v10512;

    // 0x140a36239: xor r9, rbx
    r9 = v10585;

    // 0x140a36240: mov rcx, r9
    rcx = v10594;

    // 0x140a36247: mov r14, r9
    r14 = v10594;

    // 0x140a36261: sub r14, r15
    r14 = v10643;

    // 0x140a36264: sub r14, r12
    r14 = v10650;

    // 0x140a36267: sub r14, r11
    r14 = v10658;

    // 0x140a3626a: sub r14, rax
    r14 = v10666;

    // 0x140a3627a: add rdi, qword ptr [rbp - 0x98]
    rdi = v8074;

    // 0x140a36281: add rdi, rax
    rdi = v10692;

    // 0x140a36295: mov rbx, r8
    rbx = v10625;

    // 0x140a3629c: add rax, rcx
    rax = v10710;

    // 0x140a362a6: mov r8, r13
    r8 = v9999;

    // 0x140a362af: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9275;

    // 0x140a362b6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8087;

    // 0x140a362ba: sub rdi, rsi
    rdi = v10774;

    // 0x140a362bd: mov r13, qword ptr [rbp - 0x38]
    r13 = v9347;

    // 0x140a362c1: mov rax, r13
    rax = v10784;

    // 0x140a362c8: mov r10, qword ptr [rbp - 0x60]
    r10 = v9736;

    // 0x140a362cc: or r10, qword ptr [rbp - 0x80]
    r10 = v9624;

    // 0x140a362d0: add rsi, rax
    rsi = v10788;

    // 0x140a362d3: mov r11, qword ptr [rbp - 0x90]
    r11 = v8320;

    // 0x140a362da: sub r11, rsi
    r11 = v10809;

    // 0x140a362e5: add rax, r11
    rax = v10819;

    // 0x140a362e8: sub rdi, rax
    rdi = v10776;

    // 0x140a362f8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8115;

    // 0x140a362fc: mov rcx, rdx
    rcx = v10859;

    // 0x140a362ff: sub rcx, rsi
    rcx = v10861;

    // 0x140a36312: mov r14, r8
    r14 = v10754;

    // 0x140a36329: xor rax, qword ptr [rbp - 0x40]
    rax = t49;

    // 0x140a3632d: sub rax, rsi
    rax = v10911;

    // 0x140a36330: sub rax, r11
    rax = v10918;

    // 0x140a36333: mov r12, qword ptr [rbp - 0x48]
    r12 = v10022;

    // 0x140a3633b: sub rdi, rax
    rdi = v10842;

    // 0x140a3633e: mov r9, qword ptr [rbp - 0x10]
    r9 = v10176;

    // 0x140a36346: sub rcx, r11
    rcx = v10871;

    // 0x140a36349: sub rcx, rax
    rcx = v10954;

    // 0x140a3634c: sub rcx, rdi
    rcx = v10962;

    // 0x140a3635c: add r11, rsi
    r11 = v10801;

    // 0x140a3635f: add r11, rax
    r11 = v10936;

    // 0x140a36362: add r11, rdi
    r11 = v10950;

    // 0x140a36365: or rbx, qword ptr [rbp - 0x68]
    rbx = v10473;

    // 0x140a3636d: add r11, r8
    r11 = v11019;

    // 0x140a3637d: mov rcx, rdx
    rcx = v10859;

    // 0x140a36380: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8307;

    // 0x140a36387: sub rcx, rsi
    rcx = t50;

    // 0x140a3638a: add rcx, rax
    rcx = t51;

    // 0x140a3638d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8100;

    // 0x140a36391: sub rdx, rsi
    rdx = t52;

    // 0x140a36394: mov r14, r12
    r14 = v10934;

    // 0x140a36397: or r14, r9
    r14 = v10948;

    // 0x140a3639a: or r14, r10
    r14 = v10794;

    // 0x140a3639d: or r14, r13
    r14 = v10784;

    // 0x140a363a4: lea rax, [rdx + rsi]
    rax = v11042;

    // 0x140a363a8: sub rcx, rdx
    rcx = v11052;

    // 0x140a363b5: add rdx, rcx
    rdx = t53;

    // 0x140a363bc: add rdx, rax
    rdx = v11097;

    // 0x140a363cd: mov rax, qword ptr [rbp - 0x28]
    rax = v8227;

    // 0x140a363d1: imul rcx, rax
    rcx = t54;

    // 0x140a363d9: mov r12, rbx
    r12 = v11012;

    // 0x140a363dc: add rcx, rax
    rcx = v11142;

    // 0x140a363e3: mov rax, qword ptr [rbp - 0x58]
    rax = v9275;

    // 0x140a363e7: mov r9, rax
    r9 = v11173;

    // 0x140a36411: or r8, r10
    r8 = v11213;

    // 0x140a3643d: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8730;

    // 0x140a36444: mov r13, qword ptr [rbp - 0xe0]
    r13 = v8895;

    // 0x140a3648a: or rax, rcx
    rax = v11399;

    // 0x140a36497: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10754;

    // 0x140a364a5: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8242;

    // 0x140a364ac: sub rsi, rax
    rsi = v11432;

    // 0x140a364b3: sub rcx, rax
    rcx = v11424;

    // 0x140a364b6: add rax, rsi
    rax = v11442;

    // 0x140a364b9: sub rcx, rsi
    rcx = v11446;

    // 0x140a364c9: mov rsi, r12
    rsi = v11152;

    // 0x140a364d0: add r10, rax
    r10 = v11454;

    // 0x140a364e0: mov r13, qword ptr [rbp - 0x50]
    r13 = v8255;

    // 0x140a364e4: mov rdx, r13
    rdx = v11503;

    // 0x140a364f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v10794;

    // 0x140a364fb: or r9, qword ptr [rbp - 0x38]
    r9 = v9347;

    // 0x140a36506: sub r15, r9
    r15 = v11538;

    // 0x140a36516: sub rax, r9
    rax = v11517;

    // 0x140a36519: add r9, rcx
    r9 = v11496;

    // 0x140a3651c: mov r12, qword ptr [rbp - 0x48]
    r12 = v10022;

    // 0x140a36524: sub rax, rdx
    rax = v11564;

    // 0x140a36527: add r9, rdx
    r9 = v11572;

    // 0x140a36537: mov rdx, rsi
    rdx = v11480;

    // 0x140a3653a: or rdx, qword ptr [rbp - 0x10]
    rdx = v10176;

    // 0x140a36542: add r8, rax
    r8 = v11604;

    // 0x140a3654f: mov rax, qword ptr [rbp - 0x110]
    rax = v8268;

    // 0x140a36556: imul r9, rax
    r9 = t55;

    // 0x140a3655e: mov r15, rsi
    r15 = v11480;

    // 0x140a36568: add r9, rax
    r9 = v11635;

    // 0x140a3656b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8281;

    // 0x140a3656f: mov rcx, rsi
    rcx = v11666;

    // 0x140a36572: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8348;

    // 0x140a36576: sub rcx, rbx
    rcx = v11668;

    // 0x140a36587: imul rax, rsi
    rax = t56;

    // 0x140a3658b: sub rax, rbx
    rax = v11686;

    // 0x140a3658e: sub rax, rcx
    rax = v11690;

    // 0x140a36595: add rax, rcx
    rax = v11680;

    // 0x140a36598: add rax, rbx
    rax = v11670;

    // 0x140a3659b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9598;

    // 0x140a365b0: mov r14, qword ptr [rbp - 0x118]
    r14 = v8294;

    // 0x140a365b7: sub r14, rcx
    r14 = v11741;

    // 0x140a365ba: mov sil, byte ptr [rbp - 1]
    rsi = t57;

    // 0x140a365c8: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10735;

    // 0x140a365cf: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8037;

    // 0x140a365de: mov r11, qword ptr [rbp - 0x30]
    r11 = v11121;

    // 0x140a365e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v11154;

    // 0x140a36618: or rax, r12
    rax = v11879;

    // 0x140a3661b: or rax, rdx
    rax = v11881;

    // 0x140a3661e: imul rax, r14
    rax = v11743;

    // 0x140a36622: add rax, rcx
    rax = v11895;

    // 0x140a36636: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8320;

    // 0x140a3663d: imul rax, rcx
    rax = t58;

    // 0x140a36641: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11480;

    // 0x140a3664c: add rax, rcx
    rax = v11920;

    // 0x140a36670: xor rax, qword ptr [rbp - 0x40]
    rax = t59;

    // 0x140a36674: mov r9, qword ptr [rbp - 0x128]
    r9 = v8333;

    // 0x140a3667b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9290;

    // 0x140a36682: sub r9, r10
    r9 = v11977;

    // 0x140a3668f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9347;

    // 0x140a366a9: add r10, rsi
    r10 = v12003;

    // 0x140a366ac: sub rax, r10
    rax = v11970;

    // 0x140a366b4: add rsi, rax
    rsi = v12023;

    // 0x140a366b7: sub r9, rsi
    r9 = v11981;

    // 0x140a366c7: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8240;

    // 0x140a366ce: add rcx, rdi
    rcx = v12052;

    // 0x140a366d1: sub rdi, r10
    rdi = v12052;

    // 0x140a366d7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8191;

    // 0x140a366de: sub rsi, r10
    rsi = v12078;

    // 0x140a366e1: sub rsi, rax
    rsi = v12080;

    // 0x140a366e8: sub r9, rsi
    r9 = v12035;

    // 0x140a366eb: mov r11, qword ptr [rbp - 0x10]
    r11 = v10176;

    // 0x140a366f3: sub rdi, rax
    rdi = v12070;

    // 0x140a366f6: sub rdi, rsi
    rdi = v12114;

    // 0x140a366f9: mov r8, rsi
    r8 = v12096;

    // 0x140a366fc: sub rdi, r9
    rdi = v12122;

    // 0x140a36710: add rax, r10
    rax = v12007;

    // 0x140a36713: add rax, r8
    rax = v12130;

    // 0x140a36716: add rax, r9
    rax = v12110;

    // 0x140a36719: add rax, rsi
    rax = v12150;

    // 0x140a36723: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9154;

    // 0x140a3672a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v10207;

    // 0x140a36748: mov rdi, rsi
    rdi = v12219;

    // 0x140a3675c: add rsi, rax
    rsi = v12231;

    // 0x140a36770: add rax, rdx
    rax = v12262;

    // 0x140a36778: sub rdx, rax
    rdx = v11999;

    // 0x140a36785: add rsi, rdx
    rsi = v12284;

    // 0x140a3678d: sub rdx, rsi
    rdx = v12276;

    // 0x140a3679a: add rdi, rdx
    rdi = v12306;

    // 0x140a367a1: sub rdx, rdi
    rdx = v12298;

    // 0x140a367ae: add r8, rdx
    r8 = v12328;

    // 0x140a367b5: sub rdx, r8
    rdx = v12320;

    // 0x140a367c2: add r9, rdx
    r9 = v12350;

    // 0x140a367ca: sub rdx, r9
    rdx = v12342;

    // 0x140a367d7: add r10, rdx
    r10 = v12372;

    // 0x140a367df: add rcx, rax
    rcx = v12054;

    // 0x140a367e2: add rcx, rsi
    rcx = v12386;

    // 0x140a367e5: add rcx, rdi
    rcx = v12394;

    // 0x140a367e8: add rcx, r8
    rcx = v12402;

    // 0x140a367eb: add rcx, r9
    rcx = v12410;

    // 0x140a367ee: add rcx, r10
    rcx = v12418;

    // 0x140a36801: mov r12, r13
    r12 = v11769;

    // 0x140a3680b: pop rbp
    rbp = v8047;

    // 0x140453e88: mov rsp, r12
    rsp = v12452;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11023;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11793;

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
    rsi = v11806;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11486;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11625;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11658;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11718;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11899;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11932;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12178;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12486;

    // 0x14014ff7b: mov rax, rcx
    rax = v12480;

    // 0x14014ff88: mov r10, rsi
    r10 = v12614;

    // 0x14014ff8b: imul r10, r8
    r10 = t60;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12622;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t61;

    // 0x14014ff96: mov rcx, r10
    rcx = v12622;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t62;

    // 0x14014ff9d: shr rbx, cl
    rbx = t63;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12536;

    // 0x14014ffa3: xor rbx, r10
    rbx = t64;

    // 0x14014ffa6: imul rbx, r8
    rbx = t65;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t66;

    // 0x14014ffb1: or rax, r9
    rax = v12510;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t67;

    // 0x14014ffc9: neg rcx
    rcx = t68;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t69;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t70;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t71;

    // 0x14014fff8: imul rdx, rbx
    rdx = t72;

    // 0x140150003: sub r9, rdx
    r9 = t73;

    // 0x140150006: mov rdx, rax
    rdx = v12678;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t74;
    *(uint8_t*)0x7fff001fee4e = t75;
    *(uint8_t*)0x7fff001fee4d = t76;
    *(uint8_t*)0x7fff001fee4c = t77;
    *(uint8_t*)0x7fff001fee4b = t78;
    *(uint8_t*)0x7fff001fee4a = t79;
    *(uint8_t*)0x7fff001fee49 = t80;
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
    *(uint8_t*)0x7fff001fee77 = t81;
    *(uint8_t*)0x7fff001fee76 = t82;
    *(uint8_t*)0x7fff001fee75 = t83;
    *(uint8_t*)0x7fff001fee74 = t84;
    *(uint8_t*)0x7fff001fee73 = t85;
    *(uint8_t*)0x7fff001fee72 = t86;
    *(uint8_t*)0x7fff001fee71 = t87;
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
    *(uint8_t*)0x7fff001fee97 = t88;
    *(uint8_t*)0x7fff001fee96 = t89;
    *(uint8_t*)0x7fff001fee95 = t90;
    *(uint8_t*)0x7fff001fee94 = t91;
    *(uint8_t*)0x7fff001fee93 = t92;
    *(uint8_t*)0x7fff001fee92 = t93;
    *(uint8_t*)0x7fff001fee91 = t94;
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
    *(uint8_t*)0x7fff001feecf = t95;
    *(uint8_t*)0x7fff001feece = t96;
    *(uint8_t*)0x7fff001feecd = t97;
    *(uint8_t*)0x7fff001feecc = t98;
    *(uint8_t*)0x7fff001feecb = t99;
    *(uint8_t*)0x7fff001feeca = t100;
    *(uint8_t*)0x7fff001feec9 = t101;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t102;
    *(uint8_t*)0x7fff001fee26 = t103;
    *(uint8_t*)0x7fff001fee25 = t104;
    *(uint8_t*)0x7fff001fee24 = t105;
    *(uint8_t*)0x7fff001fee23 = t106;
    *(uint8_t*)0x7fff001fee22 = t107;
    *(uint8_t*)0x7fff001fee21 = t108;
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
    *(uint8_t*)0x7fff001fef2f = t109;
    *(uint8_t*)0x7fff001fef2e = t110;
    *(uint8_t*)0x7fff001fef2d = t111;
    *(uint8_t*)0x7fff001fef2c = t112;
    *(uint8_t*)0x7fff001fef2b = t113;
    *(uint8_t*)0x7fff001fef2a = t114;
    *(uint8_t*)0x7fff001fef29 = t115;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t116;
    *(uint8_t*)0x7fff001fef3e = t117;
    *(uint8_t*)0x7fff001fef3d = t118;
    *(uint8_t*)0x7fff001fef3c = t119;
    *(uint8_t*)0x7fff001fef3b = t120;
    *(uint8_t*)0x7fff001fef3a = t121;
    *(uint8_t*)0x7fff001fef39 = t122;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t123;
    *(uint8_t*)0x7fff001fef46 = t124;
    *(uint8_t*)0x7fff001fef45 = t125;
    *(uint8_t*)0x7fff001fef44 = t126;
    *(uint8_t*)0x7fff001fef43 = t127;
    *(uint8_t*)0x7fff001fef42 = t128;
    *(uint8_t*)0x7fff001fef41 = t129;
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
    *(uint8_t*)0x7fff001fef67 = t130;
    *(uint8_t*)0x7fff001fef66 = t131;
    *(uint8_t*)0x7fff001fef65 = t132;
    *(uint8_t*)0x7fff001fef64 = t133;
    *(uint8_t*)0x7fff001fef63 = t134;
    *(uint8_t*)0x7fff001fef62 = t135;
    *(uint8_t*)0x7fff001fef61 = t136;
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
    *(uint8_t*)0x7fff001fef97 = t137;
    *(uint8_t*)0x7fff001fef96 = t138;
    *(uint8_t*)0x7fff001fef95 = t139;
    *(uint8_t*)0x7fff001fef94 = t140;
    *(uint8_t*)0x7fff001fef93 = t141;
    *(uint8_t*)0x7fff001fef92 = t142;
    *(uint8_t*)0x7fff001fef91 = t143;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t144;
    *(uint8_t*)0x7fff001fef9e = t145;
    *(uint8_t*)0x7fff001fef9d = t146;
    *(uint8_t*)0x7fff001fef9c = t147;
    *(uint8_t*)0x7fff001fef9b = t148;
    *(uint8_t*)0x7fff001fef9a = t149;
    *(uint8_t*)0x7fff001fef99 = t150;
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
    *(uint8_t*)0x7fff001fefb7 = t151;
    *(uint8_t*)0x7fff001fefb6 = t152;
    *(uint8_t*)0x7fff001fefb5 = t153;
    *(uint8_t*)0x7fff001fefb4 = t154;
    *(uint8_t*)0x7fff001fefb3 = t155;
    *(uint8_t*)0x7fff001fefb2 = t156;
    *(uint8_t*)0x7fff001fefb1 = t157;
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

    // 0x14039dd57: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140236de5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140236df6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f41e98: push rbp
    *(uint8_t*)0x7fff001fee37 = t130;
    *(uint8_t*)0x7fff001fee36 = t131;
    *(uint8_t*)0x7fff001fee35 = t132;
    *(uint8_t*)0x7fff001fee34 = t133;
    *(uint8_t*)0x7fff001fee33 = t134;
    *(uint8_t*)0x7fff001fee32 = t135;
    *(uint8_t*)0x7fff001fee31 = t136;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f41ea7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141f41eb0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t158;
    *(uint8_t*)0x7fff001fed76 = t159;
    *(uint8_t*)0x7fff001fed75 = t160;
    *(uint8_t*)0x7fff001fed74 = t161;
    *(uint8_t*)0x7fff001fed73 = t162;
    *(uint8_t*)0x7fff001fed72 = t163;
    *(uint8_t*)0x7fff001fed71 = t164;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141f41ebc: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t165;
    *(uint8_t*)0x7fff001fedd6 = t166;
    *(uint8_t*)0x7fff001fedd5 = t167;
    *(uint8_t*)0x7fff001fedd4 = t168;
    *(uint8_t*)0x7fff001fedd3 = t169;
    *(uint8_t*)0x7fff001fedd2 = t170;
    *(uint8_t*)0x7fff001fedd1 = t171;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141f41ee7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9ce560be39a67c85;

    // 0x141f41eea: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f41efa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9ce560be39a67c86;

    // 0x141f41f2b: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2913;

    // 0x141f41f44: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t172;
    *(uint8_t*)0x7fff001fed6e = t173;
    *(uint8_t*)0x7fff001fed6d = t174;
    *(uint8_t*)0x7fff001fed6c = t175;
    *(uint8_t*)0x7fff001fed6b = t176;
    *(uint8_t*)0x7fff001fed6a = t177;
    *(uint8_t*)0x7fff001fed69 = t178;
    *(uint64_t*)0x7fff001fed68 = v2948;

    // 0x141f41f53: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2961;

    // 0x141f41f62: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t179;
    *(uint8_t*)0x7fff001fed66 = t180;
    *(uint8_t*)0x7fff001fed65 = t181;
    *(uint8_t*)0x7fff001fed64 = t182;
    *(uint8_t*)0x7fff001fed63 = t183;
    *(uint8_t*)0x7fff001fed62 = t184;
    *(uint8_t*)0x7fff001fed61 = t185;
    *(uint64_t*)0x7fff001fed60 = v2974;

    // 0x141f41f79: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t186;
    *(uint8_t*)0x7fff001fedae = t187;
    *(uint8_t*)0x7fff001fedad = t188;
    *(uint8_t*)0x7fff001fedac = t189;
    *(uint8_t*)0x7fff001fedab = t190;
    *(uint8_t*)0x7fff001fedaa = t191;
    *(uint8_t*)0x7fff001feda9 = t192;
    *(uint64_t*)0x7fff001feda8 = v2989;

    // 0x141f41f88: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t193;
    *(uint8_t*)0x7fff001fed4e = t194;
    *(uint8_t*)0x7fff001fed4d = t195;
    *(uint8_t*)0x7fff001fed4c = t196;
    *(uint8_t*)0x7fff001fed4b = t197;
    *(uint8_t*)0x7fff001fed4a = t198;
    *(uint8_t*)0x7fff001fed49 = t199;
    *(uint64_t*)0x7fff001fed48 = v3002;

    // 0x141f41f97: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t200;
    *(uint8_t*)0x7fff001fed56 = t201;
    *(uint8_t*)0x7fff001fed55 = t202;
    *(uint8_t*)0x7fff001fed54 = t203;
    *(uint8_t*)0x7fff001fed53 = t204;
    *(uint8_t*)0x7fff001fed52 = t205;
    *(uint8_t*)0x7fff001fed51 = t206;
    *(uint64_t*)0x7fff001fed50 = v3015;

    // 0x141f41ff0: mov dword ptr [rdi + rcx], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141f42016: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x141f42032: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3172;

    // 0x141f4204c: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x141f42050: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1f3f580089f46e2;

    // 0x141f42056: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3227;

    // 0x141f42074: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3253;

    // 0x141f4207b: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141f42104: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2987;

    // 0x141f4212a: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3399;

    // 0x141f42181: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f42192: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3596;

    // 0x141f4223e: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3676;

    // 0x141f42261: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3721;

    // 0x141f422d3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f422e1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3990;

    // 0x141f42340: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2938;

    // 0x141f4236d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x257ed536f5165655;

    // 0x141f42380: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x257ed536f5165656;

    // 0x141f42387: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4191;

    // 0x141f4240e: mov qword ptr [r14 + r10], r11
    *(uint64_t*)0x7fff001fed40 = v4344;

    // 0x141f42542: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4709;

    // 0x141f42637: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4863;

    // 0x141f426f1: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5209;

    // 0x141f42778: add qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141f42786: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5399;

    // 0x141f427d1: mov qword ptr [rbx + rcx], r11
    *(uint64_t*)0x7fff001fed40 = v5141;

    // 0x141f427ef: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x164b8d17167ee7ef;

    // 0x141f42803: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5544;

    // 0x141f42839: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v5622;

    // 0x141f42925: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5892;

    // 0x141f42943: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v5795;

    // 0x141f42978: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x49d576086fa9ee;

    // 0x141f42a75: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6322;

    // 0x141f42ad6: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v6262;

    // 0x141f42ae7: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6242;

    // 0x141f42b37: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t207;
    *(uint8_t*)0x7fff001fedd6 = t208;
    *(uint8_t*)0x7fff001fedd5 = t209;
    *(uint8_t*)0x7fff001fedd4 = t210;
    *(uint8_t*)0x7fff001fedd3 = t211;
    *(uint8_t*)0x7fff001fedd2 = t212;
    *(uint8_t*)0x7fff001fedd1 = t213;
    *(uint64_t*)0x7fff001fedd0 = v6631;

    // 0x141f42b62: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v6432;

    // 0x141f42d30: mov qword ptr [r14], rcx
    *(uint64_t*)0x7fff001fee40 = v7260;

    // 0x141f42d33: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
    *(uint64_t*)0x7fff001fee48 = v6520;

    // 0x141f42d3b: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
    *(uint64_t*)0x7fff001fee70 = v7284;

    // 0x141f42d3f: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v6871;

    // 0x141f42d46: mov qword ptr [r14 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7017;

    // 0x141f42e3c: mov qword ptr [r8 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t235;
    *(uint8_t*)0x7fff001fef46 = t236;
    *(uint8_t*)0x7fff001fef45 = t237;
    *(uint8_t*)0x7fff001fef44 = t238;
    *(uint8_t*)0x7fff001fef43 = t239;
    *(uint8_t*)0x7fff001fef42 = t240;
    *(uint8_t*)0x7fff001fef41 = t241;
    *(uint64_t*)0x7fff001fef40 = v7587;

    // 0x141f42ea3: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t242;
    *(uint8_t*)0x7fff001fefb6 = t243;
    *(uint8_t*)0x7fff001fefb5 = t244;
    *(uint8_t*)0x7fff001fefb4 = t245;
    *(uint8_t*)0x7fff001fefb3 = t246;
    *(uint8_t*)0x7fff001fefb2 = t247;
    *(uint8_t*)0x7fff001fefb1 = t248;
    *(uint64_t*)0x7fff001fefb0 = v7717;

    // 0x141f42f0f: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7834;

    // 0x140a35989: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v8047;

    // 0x140a35998: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x27;
    *(uint8_t*)0x7fff001fed9e = 0xe6;
    *(uint8_t*)0x7fff001fed9d = 0xf5;
    *(uint8_t*)0x7fff001fed9c = 0x46;
    *(uint8_t*)0x7fff001fed9b = 0x65;
    *(uint8_t*)0x7fff001fed9a = 0xd6;
    *(uint8_t*)0x7fff001fed99 = 0xcc;
    *(uint64_t*)0x7fff001fed98 = v8074;

    // 0x140a359a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t256;
    *(uint8_t*)0x7fff001fee1e = t257;
    *(uint8_t*)0x7fff001fee1d = t258;
    *(uint8_t*)0x7fff001fee1c = t259;
    *(uint8_t*)0x7fff001fee1b = t260;
    *(uint8_t*)0x7fff001fee1a = t261;
    *(uint8_t*)0x7fff001fee19 = t262;
    *(uint64_t*)0x7fff001fee18 = v8087;

    // 0x140a359ad: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t263;
    *(uint8_t*)0x7fff001fee06 = t264;
    *(uint8_t*)0x7fff001fee05 = t265;
    *(uint8_t*)0x7fff001fee04 = t266;
    *(uint8_t*)0x7fff001fee03 = t267;
    *(uint8_t*)0x7fff001fee02 = t268;
    *(uint8_t*)0x7fff001fee01 = t269;
    *(uint64_t*)0x7fff001fee00 = v8100;

    // 0x140a359dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdd3da118a60499d;

    // 0x140a359e0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a359f0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdd3da118a60499e;

    // 0x140a35a18: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t270;
    *(uint8_t*)0x7fff001fedae = t271;
    *(uint8_t*)0x7fff001fedad = t272;
    *(uint8_t*)0x7fff001fedac = t273;
    *(uint8_t*)0x7fff001fedab = t274;
    *(uint8_t*)0x7fff001fedaa = t275;
    *(uint8_t*)0x7fff001feda9 = t276;
    *(uint64_t*)0x7fff001feda8 = v8191;

    // 0x140a35a26: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v8037;

    // 0x140a35a35: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t277;
    *(uint8_t*)0x7fff001fee0e = t278;
    *(uint8_t*)0x7fff001fee0d = t279;
    *(uint8_t*)0x7fff001fee0c = t280;
    *(uint8_t*)0x7fff001fee0b = t281;
    *(uint8_t*)0x7fff001fee0a = t282;
    *(uint8_t*)0x7fff001fee09 = t283;
    *(uint64_t*)0x7fff001fee08 = v8227;

    // 0x140a35a49: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t284;
    *(uint8_t*)0x7fff001fed36 = t285;
    *(uint8_t*)0x7fff001fed35 = t286;
    *(uint8_t*)0x7fff001fed34 = t287;
    *(uint8_t*)0x7fff001fed33 = t288;
    *(uint8_t*)0x7fff001fed32 = t289;
    *(uint8_t*)0x7fff001fed31 = t290;
    *(uint64_t*)0x7fff001fed30 = v8242;

    // 0x140a35a58: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8255;

    // 0x140a35a64: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t291;
    *(uint8_t*)0x7fff001fed26 = t292;
    *(uint8_t*)0x7fff001fed25 = t293;
    *(uint8_t*)0x7fff001fed24 = t294;
    *(uint8_t*)0x7fff001fed23 = t295;
    *(uint8_t*)0x7fff001fed22 = t296;
    *(uint8_t*)0x7fff001fed21 = t297;
    *(uint64_t*)0x7fff001fed20 = v8268;

    // 0x140a35a73: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t298;
    *(uint8_t*)0x7fff001fedf6 = t299;
    *(uint8_t*)0x7fff001fedf5 = t300;
    *(uint8_t*)0x7fff001fedf4 = t301;
    *(uint8_t*)0x7fff001fedf3 = t302;
    *(uint8_t*)0x7fff001fedf2 = t303;
    *(uint8_t*)0x7fff001fedf1 = t304;
    *(uint64_t*)0x7fff001fedf0 = v8281;

    // 0x140a35a7f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t305;
    *(uint8_t*)0x7fff001fed1e = t306;
    *(uint8_t*)0x7fff001fed1d = t307;
    *(uint8_t*)0x7fff001fed1c = t308;
    *(uint8_t*)0x7fff001fed1b = t309;
    *(uint8_t*)0x7fff001fed1a = t310;
    *(uint8_t*)0x7fff001fed19 = t311;
    *(uint64_t*)0x7fff001fed18 = v8294;

    // 0x140a35a8e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t312;
    *(uint8_t*)0x7fff001fed3e = t313;
    *(uint8_t*)0x7fff001fed3d = t314;
    *(uint8_t*)0x7fff001fed3c = t315;
    *(uint8_t*)0x7fff001fed3b = t316;
    *(uint8_t*)0x7fff001fed3a = t317;
    *(uint8_t*)0x7fff001fed39 = t318;
    *(uint64_t*)0x7fff001fed38 = v8307;

    // 0x140a35a9d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t319;
    *(uint8_t*)0x7fff001feda6 = t320;
    *(uint8_t*)0x7fff001feda5 = t321;
    *(uint8_t*)0x7fff001feda4 = t322;
    *(uint8_t*)0x7fff001feda3 = t323;
    *(uint8_t*)0x7fff001feda2 = t324;
    *(uint8_t*)0x7fff001feda1 = t325;
    *(uint64_t*)0x7fff001feda0 = v8320;

    // 0x140a35aac: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t326;
    *(uint8_t*)0x7fff001fed0e = t327;
    *(uint8_t*)0x7fff001fed0d = t328;
    *(uint8_t*)0x7fff001fed0c = t329;
    *(uint8_t*)0x7fff001fed0b = t330;
    *(uint8_t*)0x7fff001fed0a = t331;
    *(uint8_t*)0x7fff001fed09 = t332;
    *(uint64_t*)0x7fff001fed08 = v8333;

    // 0x140a35ac1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8348;

    // 0x140a35b19: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v8240;

    // 0x140a35b2f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x73e6205f67550758;

    // 0x140a35b4b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v8115;

    // 0x140a35ba3: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa9f755c019924a80;

    // 0x140a35bcd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8612;

    // 0x140a35bfb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8585;

    // 0x140a35c02: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1f;
    *(uint8_t*)0x7fff001fed4e = 0x2d;
    *(uint8_t*)0x7fff001fed4d = 0x2;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x8;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0x3;
    *(uint64_t*)0x7fff001fed48 = v8730;

    // 0x140a35c98: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v8895;

    // 0x140a35d79: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x35;
    *(uint8_t*)0x7fff001fed2e = 0x7f;
    *(uint8_t*)0x7fff001fed2d = 0x63;
    *(uint8_t*)0x7fff001fed2c = 0x7f;
    *(uint8_t*)0x7fff001fed2b = 0x28;
    *(uint8_t*)0x7fff001fed2a = 0x13;
    *(uint8_t*)0x7fff001fed29 = 0xc7;
    *(uint64_t*)0x7fff001fed28 = v9154;

    // 0x140a35dd2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe4de30b78fc6053;

    // 0x140a35de3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9275;

    // 0x140a35df5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9290;

    // 0x140a35e2d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9347;

    // 0x140a35e77: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x86;
    *(uint8_t*)0x7fff001fed76 = 0x41;
    *(uint8_t*)0x7fff001fed75 = 0x2f;
    *(uint8_t*)0x7fff001fed74 = 0x29;
    *(uint8_t*)0x7fff001fed73 = 0xd;
    *(uint8_t*)0x7fff001fed72 = 0xe4;
    *(uint8_t*)0x7fff001fed71 = 0x6c;
    *(uint64_t*)0x7fff001fed70 = v9438;

    // 0x140a35ee2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x43;
    *(uint8_t*)0x7fff001fed6e = 0xe9;
    *(uint8_t*)0x7fff001fed6d = 0x8c;
    *(uint8_t*)0x7fff001fed6c = 0x2a;
    *(uint8_t*)0x7fff001fed6b = 0xfb;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0x45;
    *(uint64_t*)0x7fff001fed68 = v9558;

    // 0x140a35f03: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xaf;
    *(uint8_t*)0x7fff001fed7e = 0xf2;
    *(uint8_t*)0x7fff001fed7d = 0x59;
    *(uint8_t*)0x7fff001fed7c = 0x5;
    *(uint8_t*)0x7fff001fed7b = 0x30;
    *(uint8_t*)0x7fff001fed7a = 0x5c;
    *(uint8_t*)0x7fff001fed79 = 0x92;
    *(uint64_t*)0x7fff001fed78 = v9598;

    // 0x140a35f13: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9624;

    // 0x140a35f69: mov qword ptr [r11 + r9], rcx
    *(uint8_t*)0x7fff001fed07 = t333;
    *(uint8_t*)0x7fff001fed06 = t334;
    *(uint8_t*)0x7fff001fed05 = t335;
    *(uint8_t*)0x7fff001fed04 = t336;
    *(uint8_t*)0x7fff001fed03 = t337;
    *(uint8_t*)0x7fff001fed02 = t338;
    *(uint8_t*)0x7fff001fed01 = t339;
    *(uint64_t*)0x7fff001fed00 = v9721;

    // 0x140a35f6f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9736;

    // 0x140a3605f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10022;

    // 0x140a360ab: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd725de1544518790;

    // 0x140a360e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10176;

    // 0x140a360f1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x4f;
    *(uint8_t*)0x7fff001fed66 = 0x6a;
    *(uint8_t*)0x7fff001fed65 = 0xf4;
    *(uint8_t*)0x7fff001fed64 = 0x8f;
    *(uint8_t*)0x7fff001fed63 = 0x71;
    *(uint8_t*)0x7fff001fed62 = 0xf0;
    *(uint8_t*)0x7fff001fed61 = 0xf9;
    *(uint64_t*)0x7fff001fed60 = v10207;

    // 0x140a361d8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10473;

    // 0x140a36228: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x925731944af45b45;

    // 0x140a36298: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10625;

    // 0x140a3629f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xcc;
    *(uint8_t*)0x7fff001fed86 = 0x1e;
    *(uint8_t*)0x7fff001fed85 = 0xf1;
    *(uint8_t*)0x7fff001fed84 = 0xc0;
    *(uint8_t*)0x7fff001fed83 = 0xca;
    *(uint8_t*)0x7fff001fed82 = 0x9b;
    *(uint8_t*)0x7fff001fed81 = 0x1f;
    *(uint64_t*)0x7fff001fed80 = v10735;

    // 0x140a362e1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10794;

    // 0x140a36315: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x2e;
    *(uint8_t*)0x7fff001fed8e = 0x4;
    *(uint8_t*)0x7fff001fed8d = 0x46;
    *(uint8_t*)0x7fff001fed8c = 0x4d;
    *(uint8_t*)0x7fff001fed8b = 0x3;
    *(uint8_t*)0x7fff001fed8a = 0x10;
    *(uint8_t*)0x7fff001fed89 = 0x81;
    *(uint64_t*)0x7fff001fed88 = v10754;

    // 0x140a363bf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t340;
    *(uint8_t*)0x7fff001fee06 = t341;
    *(uint8_t*)0x7fff001fee05 = t342;
    *(uint8_t*)0x7fff001fee04 = t343;
    *(uint8_t*)0x7fff001fee03 = t344;
    *(uint8_t*)0x7fff001fee02 = t345;
    *(uint8_t*)0x7fff001fee01 = t346;
    *(uint64_t*)0x7fff001fee00 = v11121;

    // 0x140a363df: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t347;
    *(uint8_t*)0x7fff001fee0e = t348;
    *(uint8_t*)0x7fff001fee0d = t349;
    *(uint8_t*)0x7fff001fee0c = t350;
    *(uint8_t*)0x7fff001fee0b = t351;
    *(uint8_t*)0x7fff001fee0a = t352;
    *(uint8_t*)0x7fff001fee09 = t353;
    *(uint64_t*)0x7fff001fee08 = v11154;

    // 0x140a3642d: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140a3644b: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11293;

    // 0x140a3645d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140a36468: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x140a3646f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140a36561: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11480;

    // 0x140a365d6: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = 0xcc;
    *(uint8_t*)0x7fff001fee46 = 0x1e;
    *(uint8_t*)0x7fff001fee45 = 0xf1;
    *(uint8_t*)0x7fff001fee44 = 0xc0;
    *(uint8_t*)0x7fff001fee43 = 0xca;
    *(uint8_t*)0x7fff001fee42 = 0x9b;
    *(uint8_t*)0x7fff001fee41 = 0x1f;
    *(uint64_t*)0x7fff001fee40 = v11767;

    // 0x140a365da: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11023;

    // 0x140a365e2: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t354;
    *(uint8_t*)0x7fff001fee76 = t355;
    *(uint8_t*)0x7fff001fee75 = t356;
    *(uint8_t*)0x7fff001fee74 = t357;
    *(uint8_t*)0x7fff001fee73 = t358;
    *(uint8_t*)0x7fff001fee72 = t359;
    *(uint8_t*)0x7fff001fee71 = t360;
    *(uint64_t*)0x7fff001fee70 = v11793;

    // 0x140a365ea: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
    *(uint64_t*)0x7fff001feec8 = v11806;

    // 0x140a365f1: mov qword ptr [r13 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11486;

    // 0x140a365f8: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v11625;

    // 0x140a365ff: mov qword ptr [r13 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t368;
    *(uint8_t*)0x7fff001fef3e = t369;
    *(uint8_t*)0x7fff001fef3d = t370;
    *(uint8_t*)0x7fff001fef3c = t371;
    *(uint8_t*)0x7fff001fef3b = t372;
    *(uint8_t*)0x7fff001fef3a = t373;
    *(uint8_t*)0x7fff001fef39 = t374;
    *(uint64_t*)0x7fff001fef38 = v11658;

    // 0x140a36606: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v11718;

    // 0x140a36625: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
    *(uint64_t*)0x7fff001fef60 = v11899;

    // 0x140a3664f: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
    *(uint64_t*)0x7fff001fef98 = v11932;

    // 0x140a3671c: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12178;

    // 0x140a3675f: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v12243;

    // 0x140453e8b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x140453e90;

    // 0x140453e98: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x140453e9c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t389;
    *(uint8_t*)0x7fff001feff6 = t390;
    *(uint8_t*)0x7fff001feff5 = t391;
    *(uint8_t*)0x7fff001feff4 = t392;
    *(uint8_t*)0x7fff001feff3 = t393;
    *(uint8_t*)0x7fff001feff2 = t394;
    *(uint8_t*)0x7fff001feff1 = t395;
    *(uint64_t*)0x7fff001feff0 = v12492;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t396;
    *(uint8_t*)0x7fff001fefee = t397;
    *(uint8_t*)0x7fff001fefed = t398;
    *(uint8_t*)0x7fff001fefec = t399;
    *(uint8_t*)0x7fff001fefeb = t400;
    *(uint8_t*)0x7fff001fefea = t401;
    *(uint8_t*)0x7fff001fefe9 = t402;
    *(uint64_t*)0x7fff001fefe8 = v12500;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t403;
    *(uint8_t*)0x7fff001fefe6 = t404;
    *(uint8_t*)0x7fff001fefe5 = t405;
    *(uint8_t*)0x7fff001fefe4 = t406;
    *(uint8_t*)0x7fff001fefe3 = t407;
    *(uint8_t*)0x7fff001fefe2 = t408;
    *(uint8_t*)0x7fff001fefe1 = t409;
    *(uint64_t*)0x7fff001fefe0 = v12532;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t410;
    *(uint8_t*)0x7fff001fefde = t411;
    *(uint8_t*)0x7fff001fefdd = t412;
    *(uint8_t*)0x7fff001fefdc = t413;
    *(uint8_t*)0x7fff001fefdb = t414;
    *(uint8_t*)0x7fff001fefda = t415;
    *(uint8_t*)0x7fff001fefd9 = t416;
    *(uint64_t*)0x7fff001fefd8 = v12530;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd2849a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
