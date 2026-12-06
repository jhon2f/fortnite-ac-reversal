# Devirtualized pseudocode — chain driver_14047e0b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047e0b3` |
| seed | `0xf3e1b1db4a82575e` |
| insns_emulated | `1137` |
| expected_insns | `973` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 986 |
| raw mem_writes | 1443 |
| stmts after lifting | 2429 |
| constant-only writes before fold | 1575 |
| constant-only writes after fold  | 1575 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 854 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2887 * v2870)
    t2 = (v2894 - v2909)
    t3 = (v3582 + v3073)
    t4 = (v3608 + v3589)
    t5 = (v5344 ^ v5340)
    t6 = (v5346 * v5340)
    t7 = (v5357 >> 0x3c)
    t8 = (v5366 >> 0x20)
    t9 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
   t10 = (v5384 ^ v5382)
   t11 = (v5388 * v5382)
   t12 = (v5399 >> 0x3c)
   t13 = (v5408 >> 0x20)
   t14 = (v5410 >> (zext<64>(extract<7:0>(v5401)) & 0x3f))
   t15 = (v5375 ^ v5353)
   t16 = (v5424 * v5340)
   t17 = (v5417 ^ v5395)
   t18 = (v5435 * v5382)
   t19 = (v5431 ^ v5442)
   t20 = concat(0x0, ((v5494 == 1) ? 0x1 : 0x0))
   t21 = (v5500 ^ v5498)
   t22 = (v5504 * v5498)
   t23 = (v5515 >> 0x3c)
   t24 = (v5524 >> 0x20)
   t25 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
   t26 = (v5533 ^ v5511)
   t27 = (v5540 * v5498)
   t28 = (v5547 ^ v5442)
   t29 = concat(0x0, ((v5580 == 1) ? 0x1 : 0x0))
   t30 = (v5586 ^ v5584)
   t31 = (v5588 * v5584)
   t32 = (v5599 >> 0x3c)
   t33 = (v5608 >> 0x20)
   t34 = (v5610 >> (zext<64>(extract<7:0>(v5601)) & 0x3f))
   t35 = (v5617 ^ v5595)
   t36 = (v5641 * v5584)
   t37 = (v5648 ^ v5442)
   t38 = concat(0x0, ((v5674 == 1) ? 0x1 : 0x0))
   t39 = (v5502 ^ v5678)
   t40 = (v5680 * v5678)
   t41 = (v5691 >> 0x3c)
   t42 = (v5700 >> 0x20)
   t43 = (v5702 >> (zext<64>(extract<7:0>(v5693)) & 0x3f))
   t44 = zext<?>(v5716)
   t45 = (v5709 ^ v5687)
   t46 = (v5731 * v5678)
   t47 = (v5738 ^ v5442)
   t48 = (v5781 + v5773)
   t49 = (v5861 - v5863)
   t50 = (v5865 + v5854)
   t51 = (v5881 - v5863)
   t52 = (v5936 + v5928)
   t53 = (v6024 - v6031)
   t54 = (v6041 + v6033)
   t55 = concat(extract<63:8>(v6014), 0x0)
   t56 = concat(extract<63:8>(v6014), 0x1)
   t57 = (v6293 + v6301)
   t58 = (v6526 - v6524)
   t59 = (v6542 - v6524)
   t60 = (v6703 * v6705)
   t61 = (v6736 - v6734)
   t62 = (v6738 + v3073)
   t63 = (v6985 + v3060)
   t64 = (v6987 + v6981)
   t65 = (v7038 * v7036)
   t66 = (v7088 + v3086)
   t67 = (v7090 + v7084)
   t68 = (v7112 + v7106)
   t69 = (v7870 * v7868)
   t70 = (v7876 >> 0x20)
   t71 = (v7885 >> 0x3c)
   t72 = (v7894 >> (zext<64>(extract<7:0>(v7887)) & 0x3f))
   t73 = (v7896 ^ v7872)
   t74 = (v7911 * v7868)
   t75 = (v7918 ^ v7866)
   t76 = (v7878 >> (zext<64>(extract<7:0>(v7887)) & 0x3f))
   t77 = (v7929 ^ v7872)
   t78 = (v7936 * v7868)
   t79 = (v7943 ^ v7866)
   t80 = (v7954 * v7947)
   t81 = (v7960 ^ v7956)
   t82 = (v7986 * v7922)
   t83 = -(v7988)
   t84 = (v8019 * v7947)
   t85 = (v8025 ^ v8021)
   t86 = (v8034 * v7922)
   t87 = -(v8036)
   t88 = (v7962 + v7776)
   t89 = (v8071 * v7947)
   t90 = (v8077 ^ v8073)
   t91 = concat(extract<63:8>(v8086), 0x0)
   t92 = concat(extract<63:8>(v8086), 0x8)
   t93 = extract<63:56>(v2048)
   t94 = extract<55:48>(v2048)
   t95 = extract<47:40>(v2048)
   t96 = extract<39:32>(v2048)
   t97 = extract<31:24>(v2048)
   t98 = extract<23:16>(v2048)
   t99 = extract<15:8>(v2048)
  t100 = extract<63:56>(v2050)
  t101 = extract<55:48>(v2050)
  t102 = extract<47:40>(v2050)
  t103 = extract<39:32>(v2050)
  t104 = extract<31:24>(v2050)
  t105 = extract<23:16>(v2050)
  t106 = extract<15:8>(v2050)
  t107 = extract<63:56>(v2054)
  t108 = extract<55:48>(v2054)
  t109 = extract<47:40>(v2054)
  t110 = extract<39:32>(v2054)
  t111 = extract<31:24>(v2054)
  t112 = extract<23:16>(v2054)
  t113 = extract<15:8>(v2054)
  t114 = extract<63:56>(v2058)
  t115 = extract<55:48>(v2058)
  t116 = extract<47:40>(v2058)
  t117 = extract<39:32>(v2058)
  t118 = extract<31:24>(v2058)
  t119 = extract<23:16>(v2058)
  t120 = extract<15:8>(v2058)
  t121 = extract<63:56>(v2056)
  t122 = extract<55:48>(v2056)
  t123 = extract<47:40>(v2056)
  t124 = extract<39:32>(v2056)
  t125 = extract<31:24>(v2056)
  t126 = extract<23:16>(v2056)
  t127 = extract<15:8>(v2056)
  t128 = extract<63:56>(v2051)
  t129 = extract<55:48>(v2051)
  t130 = extract<47:40>(v2051)
  t131 = extract<39:32>(v2051)
  t132 = extract<31:24>(v2051)
  t133 = extract<23:16>(v2051)
  t134 = extract<15:8>(v2051)
  t135 = extract<63:56>(v2053)
  t136 = extract<55:48>(v2053)
  t137 = extract<47:40>(v2053)
  t138 = extract<39:32>(v2053)
  t139 = extract<31:24>(v2053)
  t140 = extract<23:16>(v2053)
  t141 = extract<15:8>(v2053)
  t142 = extract<63:56>(v2055)
  t143 = extract<55:48>(v2055)
  t144 = extract<47:40>(v2055)
  t145 = extract<39:32>(v2055)
  t146 = extract<31:24>(v2055)
  t147 = extract<23:16>(v2055)
  t148 = extract<15:8>(v2055)
  t149 = extract<63:56>(v2057)
  t150 = extract<55:48>(v2057)
  t151 = extract<47:40>(v2057)
  t152 = extract<39:32>(v2057)
  t153 = extract<31:24>(v2057)
  t154 = extract<23:16>(v2057)
  t155 = extract<15:8>(v2057)
  t156 = extract<63:56>(v2403)
  t157 = extract<55:48>(v2403)
  t158 = extract<47:40>(v2403)
  t159 = extract<39:32>(v2403)
  t160 = extract<31:24>(v2403)
  t161 = extract<23:16>(v2403)
  t162 = extract<15:8>(v2403)
  t163 = extract<63:56>(v2059)
  t164 = extract<55:48>(v2059)
  t165 = extract<47:40>(v2059)
  t166 = extract<39:32>(v2059)
  t167 = extract<31:24>(v2059)
  t168 = extract<23:16>(v2059)
  t169 = extract<15:8>(v2059)
  t170 = extract<63:56>(v2049)
  t171 = extract<55:48>(v2049)
  t172 = extract<47:40>(v2049)
  t173 = extract<39:32>(v2049)
  t174 = extract<31:24>(v2049)
  t175 = extract<23:16>(v2049)
  t176 = extract<15:8>(v2049)
  t177 = extract<63:56>(v2844)
  t178 = extract<55:48>(v2844)
  t179 = extract<47:40>(v2844)
  t180 = extract<39:32>(v2844)
  t181 = extract<31:24>(v2844)
  t182 = extract<23:16>(v2844)
  t183 = extract<15:8>(v2844)
  t184 = extract<63:56>(v2857)
  t185 = extract<55:48>(v2857)
  t186 = extract<47:40>(v2857)
  t187 = extract<39:32>(v2857)
  t188 = extract<31:24>(v2857)
  t189 = extract<23:16>(v2857)
  t190 = extract<15:8>(v2857)
  t191 = extract<63:56>(v2870)
  t192 = extract<55:48>(v2870)
  t193 = extract<47:40>(v2870)
  t194 = extract<39:32>(v2870)
  t195 = extract<31:24>(v2870)
  t196 = extract<23:16>(v2870)
  t197 = extract<15:8>(v2870)
  t198 = extract<63:56>(v2894)
  t199 = extract<55:48>(v2894)
  t200 = extract<47:40>(v2894)
  t201 = extract<39:32>(v2894)
  t202 = extract<31:24>(v2894)
  t203 = extract<23:16>(v2894)
  t204 = extract<15:8>(v2894)
  t205 = extract<63:56>(v2980)
  t206 = extract<55:48>(v2980)
  t207 = extract<47:40>(v2980)
  t208 = extract<39:32>(v2980)
  t209 = extract<31:24>(v2980)
  t210 = extract<23:16>(v2980)
  t211 = extract<15:8>(v2980)
  t212 = extract<63:56>(v2993)
  t213 = extract<55:48>(v2993)
  t214 = extract<47:40>(v2993)
  t215 = extract<39:32>(v2993)
  t216 = extract<31:24>(v2993)
  t217 = extract<23:16>(v2993)
  t218 = extract<15:8>(v2993)
  t219 = extract<63:56>(v3021)
  t220 = extract<55:48>(v3021)
  t221 = extract<47:40>(v3021)
  t222 = extract<39:32>(v3021)
  t223 = extract<31:24>(v3021)
  t224 = extract<23:16>(v3021)
  t225 = extract<15:8>(v3021)
  t226 = extract<63:56>(v3047)
  t227 = extract<55:48>(v3047)
  t228 = extract<47:40>(v3047)
  t229 = extract<39:32>(v3047)
  t230 = extract<31:24>(v3047)
  t231 = extract<23:16>(v3047)
  t232 = extract<15:8>(v3047)
  t233 = extract<63:56>(v3060)
  t234 = extract<55:48>(v3060)
  t235 = extract<47:40>(v3060)
  t236 = extract<39:32>(v3060)
  t237 = extract<31:24>(v3060)
  t238 = extract<23:16>(v3060)
  t239 = extract<15:8>(v3060)
  t240 = extract<63:56>(v3073)
  t241 = extract<55:48>(v3073)
  t242 = extract<47:40>(v3073)
  t243 = extract<39:32>(v3073)
  t244 = extract<31:24>(v3073)
  t245 = extract<23:16>(v3073)
  t246 = extract<15:8>(v3073)
  t247 = extract<63:56>(v3086)
  t248 = extract<55:48>(v3086)
  t249 = extract<47:40>(v3086)
  t250 = extract<39:32>(v3086)
  t251 = extract<31:24>(v3086)
  t252 = extract<23:16>(v3086)
  t253 = extract<15:8>(v3086)
  t254 = extract<63:56>(v3099)
  t255 = extract<55:48>(v3099)
  t256 = extract<47:40>(v3099)
  t257 = extract<39:32>(v3099)
  t258 = extract<31:24>(v3099)
  t259 = extract<23:16>(v3099)
  t260 = extract<15:8>(v3099)
  t261 = extract<63:56>(v3589)
  t262 = extract<55:48>(v3589)
  t263 = extract<47:40>(v3589)
  t264 = extract<39:32>(v3589)
  t265 = extract<31:24>(v3589)
  t266 = extract<23:16>(v3589)
  t267 = extract<15:8>(v3589)
  t268 = extract<63:56>(v3610)
  t269 = extract<55:48>(v3610)
  t270 = extract<47:40>(v3610)
  t271 = extract<39:32>(v3610)
  t272 = extract<31:24>(v3610)
  t273 = extract<23:16>(v3610)
  t274 = extract<15:8>(v3610)
  t275 = (v5472 - v5479)
  t276 = (v5558 - v5565)
  t277 = (v5652 - v5659)
  t278 = (extract<31:0>(v5676) & extract<31:0>(v5582))
  t279 = extract<63:56>(v6014)
  t280 = extract<55:48>(v6014)
  t281 = extract<47:40>(v6014)
  t282 = extract<39:32>(v6014)
  t283 = extract<31:24>(v6014)
  t284 = extract<23:16>(v6014)
  t285 = extract<15:8>(v6014)
  t286 = extract<63:56>(v6146)
  t287 = extract<55:48>(v6146)
  t288 = extract<47:40>(v6146)
  t289 = extract<39:32>(v6146)
  t290 = extract<31:24>(v6146)
  t291 = extract<23:16>(v6146)
  t292 = extract<15:8>(v6146)
  t293 = extract<63:56>(v6715)
  t294 = extract<55:48>(v6715)
  t295 = extract<47:40>(v6715)
  t296 = extract<39:32>(v6715)
  t297 = extract<31:24>(v6715)
  t298 = extract<23:16>(v6715)
  t299 = extract<15:8>(v6715)
  t300 = extract<63:56>(v6758)
  t301 = extract<55:48>(v6758)
  t302 = extract<47:40>(v6758)
  t303 = extract<39:32>(v6758)
  t304 = extract<31:24>(v6758)
  t305 = extract<23:16>(v6758)
  t306 = extract<15:8>(v6758)
  t307 = extract<63:56>(v6838)
  t308 = extract<55:48>(v6838)
  t309 = extract<47:40>(v6838)
  t310 = extract<39:32>(v6838)
  t311 = extract<31:24>(v6838)
  t312 = extract<23:16>(v6838)
  t313 = extract<15:8>(v6838)
  t314 = extract<63:56>(v7017)
  t315 = extract<55:48>(v7017)
  t316 = extract<47:40>(v7017)
  t317 = extract<39:32>(v7017)
  t318 = extract<31:24>(v7017)
  t319 = extract<23:16>(v7017)
  t320 = extract<15:8>(v7017)
  t321 = extract<63:56>(v7048)
  t322 = extract<55:48>(v7048)
  t323 = extract<47:40>(v7048)
  t324 = extract<39:32>(v7048)
  t325 = extract<31:24>(v7048)
  t326 = extract<23:16>(v7048)
  t327 = extract<15:8>(v7048)
  t328 = extract<63:56>(v7120)
  t329 = extract<55:48>(v7120)
  t330 = extract<47:40>(v7120)
  t331 = extract<39:32>(v7120)
  t332 = extract<31:24>(v7120)
  t333 = extract<23:16>(v7120)
  t334 = extract<15:8>(v7120)
  t335 = extract<63:56>(v7756)
  t336 = extract<55:48>(v7756)
  t337 = extract<47:40>(v7756)
  t338 = extract<39:32>(v7756)
  t339 = extract<31:24>(v7756)
  t340 = extract<23:16>(v7756)
  t341 = extract<15:8>(v7756)
  t342 = extract<63:56>(v7732)
  t343 = extract<55:48>(v7732)
  t344 = extract<47:40>(v7732)
  t345 = extract<39:32>(v7732)
  t346 = extract<31:24>(v7732)
  t347 = extract<23:16>(v7732)
  t348 = extract<15:8>(v7732)
  t349 = extract<63:56>(v7740)
  t350 = extract<55:48>(v7740)
  t351 = extract<47:40>(v7740)
  t352 = extract<39:32>(v7740)
  t353 = extract<31:24>(v7740)
  t354 = extract<23:16>(v7740)
  t355 = extract<15:8>(v7740)
  t356 = extract<63:56>(v7772)
  t357 = extract<55:48>(v7772)
  t358 = extract<47:40>(v7772)
  t359 = extract<39:32>(v7772)
  t360 = extract<31:24>(v7772)
  t361 = extract<23:16>(v7772)
  t362 = extract<15:8>(v7772)
  t363 = extract<63:56>(v7770)
  t364 = extract<55:48>(v7770)
  t365 = extract<47:40>(v7770)
  t366 = extract<39:32>(v7770)
  t367 = extract<31:24>(v7770)
  t368 = extract<23:16>(v7770)
  t369 = extract<15:8>(v7770)
  t370 = extract<63:56>(-(v8027))
  t371 = extract<55:48>(-(v8027))
  t372 = extract<47:40>(-(v8027))
  t373 = extract<39:32>(-(v8027))
  t374 = extract<31:24>(-(v8027))
  t375 = extract<23:16>(-(v8027))
  t376 = extract<15:8>(-(v8027))
  t377 = -(v8027)
  t378 = (v8086 - 0x40)
  t379 = (v8086 - 0x320)
  t380 = extract<63:56>(v8067)
  t381 = extract<55:48>(v8067)
  t382 = extract<47:40>(v8067)
  t383 = extract<39:32>(v8067)
  t384 = extract<31:24>(v8067)
  t385 = extract<23:16>(v8067)
  t386 = extract<15:8>(v8067)
  t387 = extract<63:56>(v8086)
  t388 = extract<55:48>(v8086)
  t389 = extract<47:40>(v8086)
  t390 = extract<39:32>(v8086)
  t391 = extract<31:24>(v8086)
  t392 = extract<23:16>(v8086)
  t393 = extract<15:8>(v8086)
  t394 = extract<63:56>(v8094)
  t395 = extract<55:48>(v8094)
  t396 = extract<47:40>(v8094)
  t397 = extract<39:32>(v8094)
  t398 = extract<31:24>(v8094)
  t399 = extract<23:16>(v8094)
  t400 = extract<15:8>(v8094)
  t401 = extract<63:56>(v8115)
  t402 = extract<55:48>(v8115)
  t403 = extract<47:40>(v8115)
  t404 = extract<39:32>(v8115)
  t405 = extract<31:24>(v8115)
  t406 = extract<23:16>(v8115)
  t407 = extract<15:8>(v8115)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141156d9d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142567fb2: mov rbp, rsp
    rbp = v2796;

    // 0x142567fbc: mov rdi, r12
    rdi = v2673;

    // 0x142567fc6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142567fd1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142567fda: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142567fe3: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142567ff2: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2757;

    // 0x142568007: imul rcx, rax
    rcx = t1;

    // 0x142568016: sub rcx, rdx
    rcx = t2;

    // 0x14256804e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142568057: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142568066: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x14256806e: mov rsi, qword ptr [rdi + 0xc0]
    rsi = v2390;

    // 0x14256807c: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x14256808a: mov rax, qword ptr [rdi + 0xf0]
    rax = v2406;

    // 0x142568098: mov rax, qword ptr [rdi + 0xf8]
    rax = v2053;

    // 0x1425680a6: mov rsi, qword ptr [rdi + 0x100]
    rsi = v2055;

    // 0x1425680b4: mov rax, qword ptr [rdi + 0x120]
    rax = v2057;

    // 0x1425680bf: mov rsi, qword ptr [rdi + 0x158]
    rsi = v2059;

    // 0x1425680cd: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x1425680d8: mov r15, qword ptr [rdi + 0x1a0]
    r15 = v2742;

    // 0x1425680fb: mov r11, rdi
    r11 = v3127;

    // 0x14256810b: mov r14, r13
    r14 = v3114;

    // 0x14256810e: xor r14, rbx
    r14 = v3145;

    // 0x142568115: mov rcx, r14
    rcx = v3156;

    // 0x14256811c: mov r10, r14
    r10 = v3156;

    // 0x142568144: mov r14, r13
    r14 = v3114;

    // 0x142568147: mov rbx, r13
    rbx = v3114;

    // 0x14256814a: xor rbx, r11
    rbx = v3206;

    // 0x142568151: mov rcx, rbx
    rcx = v3219;

    // 0x142568158: mov r13, rbx
    r13 = v3219;

    // 0x14256818e: mov r11, r14
    r11 = v3208;

    // 0x142568198: xor r11, r10
    r11 = v3297;

    // 0x14256819f: mov rcx, r11
    rcx = v3319;

    // 0x1425681a6: mov rbx, r11
    rbx = v3319;

    // 0x1425681e2: mov r11, r14
    r11 = v3208;

    // 0x1425681e5: xor r11, r10
    r11 = v3409;

    // 0x1425681ec: mov rcx, r11
    rcx = v3420;

    // 0x1425681f3: mov rbx, r11
    rbx = v3420;

    // 0x142568239: imul r9, rax
    r9 = v3187;

    // 0x14256823d: mov r11, rax
    r11 = v3524;

    // 0x142568244: mov rcx, r10
    rcx = v3505;

    // 0x142568250: mov r10, qword ptr [rbp - 0x68]
    r10 = v2963;

    // 0x142568265: add rax, qword ptr [rbp - 0x80]
    rax = t3;

    // 0x142568277: add rsi, rax
    rsi = t4;

    // 0x1425682ae: mov r14, rax
    r14 = v3669;

    // 0x1425682e8: sub rdx, rcx
    rdx = v3730;

    // 0x1425682f8: imul r9, r11
    r9 = v3718;

    // 0x1425682ff: mov rax, rsi
    rax = v3631;

    // 0x142568305: add rax, rcx
    rax = v3770;

    // 0x14256830c: add rax, rdi
    rax = v3778;

    // 0x14256831d: mov r12, r8
    r12 = v2883;

    // 0x142568358: add rcx, rdx
    rcx = v3857;

    // 0x14256836c: mov rax, qword ptr [rbp - 0x70]
    rax = v2950;

    // 0x142568370: mov r9, rax
    r9 = v3890;

    // 0x14256837a: mov rcx, r9
    rcx = v3901;

    // 0x142568381: mov rdi, r9
    rdi = v3901;

    // 0x142568395: mov r11, rax
    r11 = v3890;

    // 0x142568398: mov rsi, rax
    rsi = v3890;

    // 0x1425683a2: mov rcx, r11
    rcx = v3943;

    // 0x1425683a9: mov rax, r11
    rax = v3943;

    // 0x1425683db: mov r9, rsi
    r9 = v3934;

    // 0x1425683e5: mov rcx, r9
    rcx = v4022;

    // 0x1425683ec: mov r10, r9
    r10 = v4022;

    // 0x142568417: mov r10, rsi
    r10 = v3934;

    // 0x142568421: mov rcx, r10
    rcx = v4089;

    // 0x142568428: mov r11, r10
    r11 = v4089;

    // 0x14256845c: mov r10, rsi
    r10 = v3934;

    // 0x142568466: mov rcx, r10
    rcx = v4172;

    // 0x14256846d: mov r11, r10
    r11 = v4172;

    // 0x142568498: mov rsi, rax
    rsi = v4233;

    // 0x1425684ac: mov r10, r15
    r10 = v3112;

    // 0x1425684b6: mov rcx, r10
    rcx = v4264;

    // 0x1425684bd: mov r9, r10
    r9 = v4264;

    // 0x1425684d1: mov rbx, r15
    rbx = v3112;

    // 0x1425684db: mov rcx, rbx
    rcx = v4304;

    // 0x1425684e2: mov rdi, rbx
    rdi = v4304;

    // 0x14256851c: sub rax, rdx
    rax = v4390;

    // 0x142568546: mov r10, r15
    r10 = v3112;

    // 0x142568550: mov rcx, r10
    rcx = v4445;

    // 0x142568557: mov r11, r10
    r11 = v4445;

    // 0x14256856b: mov rsi, r14
    rsi = v3671;

    // 0x14256859a: mov r11, r15
    r11 = v3112;

    // 0x1425685a4: mov rcx, r11
    rcx = v4546;

    // 0x1425685ab: mov r14, r11
    r14 = v4546;

    // 0x1425685db: mov r11, rcx
    r11 = v4611;

    // 0x1425685e8: mov r10, r15
    r10 = v3112;

    // 0x1425685f2: mov rcx, r10
    rcx = v4631;

    // 0x1425685f9: mov r8, r10
    r8 = v4631;

    // 0x14256861e: add rax, rdx
    rax = v4355;

    // 0x142568621: mov rdi, r8
    rdi = v4689;

    // 0x142568624: sub rdi, rax
    rdi = v4715;

    // 0x142568631: mov r10, r15
    r10 = v3112;

    // 0x14256863b: mov rcx, r10
    rcx = v4736;

    // 0x142568642: mov rdx, r10
    rdx = v4736;

    // 0x14256866a: mov r9, r15
    r9 = v3112;

    // 0x142568674: mov rcx, r9
    rcx = v4797;

    // 0x14256867b: mov r10, r9
    r10 = v4797;

    // 0x1425686b8: mov r9, r15
    r9 = v3112;

    // 0x1425686c2: mov rcx, r9
    rcx = v4887;

    // 0x1425686c9: mov r10, r9
    r10 = v4887;

    // 0x142568704: mov r10, r15
    r10 = v3112;

    // 0x14256870e: mov rcx, r10
    rcx = v4980;

    // 0x142568715: mov r11, r10
    r11 = v4980;

    // 0x142568748: mov r8, rsi
    r8 = v5055;

    // 0x142568763: mov rcx, r15
    rcx = v5084;

    // 0x14256876a: mov rsi, r15
    rsi = v5084;

    // 0x142568785: add r14, rax
    r14 = v4707;

    // 0x142568788: mov rcx, rsi
    rcx = v5124;

    // 0x14256878b: sub rcx, r14
    rcx = v5150;

    // 0x14256878e: mov rsi, r14
    rsi = v5142;

    // 0x1425687a8: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3208;

    // 0x1425687af: xor rdi, rdx
    rdi = v5172;

    // 0x1425687b6: mov rcx, rdi
    rcx = v5183;

    // 0x1425687bd: mov rax, rdi
    rax = v5183;

    // 0x1425687dc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2963;

    // 0x1425687e5: mov r8, rsi
    r8 = v5160;

    // 0x1425687ef: add rsi, r14
    rsi = v5241;

    // 0x1425687fc: sub rdi, rsi
    rdi = v5277;

    // 0x14256880d: mov rcx, rax
    rcx = v5223;

    // 0x142568810: sub rcx, r8
    rcx = v5304;

    // 0x142568813: sub rcx, r14
    rcx = v5306;

    // 0x142568816: sub rcx, rdi
    rcx = v5314;

    // 0x142568830: mov rax, qword ptr [rbp - 0x20]
    rax = v2894;

    // 0x142568834: mov r11, rax
    r11 = v5342;

    // 0x142568837: xor r11, r10
    r11 = t5;

    // 0x14256883a: imul r11, r10
    r11 = t6;

    // 0x14256883e: mov rcx, r11
    rcx = v5353;

    // 0x142568841: shr rcx, 0x3c
    rcx = t7;

    // 0x142568845: mov r9, r11
    r9 = v5353;

    // 0x142568848: shr r9, 0x20
    r9 = t8;

    // 0x14256884c: shr r9, cl
    r9 = t9;

    // 0x142568859: mov r15, rax
    r15 = v5342;

    // 0x14256885c: mov r13, rax
    r13 = v5342;

    // 0x14256885f: xor r15, rbx
    r15 = t10;

    // 0x142568862: imul r15, rbx
    r15 = t11;

    // 0x142568866: mov rcx, r15
    rcx = v5395;

    // 0x142568869: shr rcx, 0x3c
    rcx = t12;

    // 0x14256886d: mov rax, r15
    rax = v5395;

    // 0x142568870: shr rax, 0x20
    rax = t13;

    // 0x142568874: shr rax, cl
    rax = t14;

    // 0x142568877: xor r9, r11
    r9 = t15;

    // 0x14256887a: imul r9, r10
    r9 = t16;

    // 0x14256887e: xor rax, r15
    rax = t17;

    // 0x142568881: imul rax, rbx
    rax = t18;

    // 0x142568885: mov r15, rdx
    r15 = v5245;

    // 0x142568888: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3524;

    // 0x142568897: xor r9, rax
    r9 = t19;

    // 0x1425688a9: sete bl
    rbx = t20;

    // 0x1425688b6: mov r10, r13
    r10 = v5386;

    // 0x1425688b9: mov rdx, r13
    rdx = v5386;

    // 0x1425688bc: xor r10, r9
    r10 = t21;

    // 0x1425688bf: imul r10, r9
    r10 = t22;

    // 0x1425688c3: mov rcx, r10
    rcx = v5511;

    // 0x1425688c6: shr rcx, 0x3c
    rcx = t23;

    // 0x1425688ca: mov r11, r10
    r11 = v5511;

    // 0x1425688cd: shr r11, 0x20
    r11 = t24;

    // 0x1425688d1: shr r11, cl
    r11 = t25;

    // 0x1425688d4: xor r11, r10
    r11 = t26;

    // 0x1425688d7: imul r11, r9
    r11 = t27;

    // 0x1425688de: xor r11, rax
    r11 = t28;

    // 0x1425688f1: sete r9b
    r9 = t29;

    // 0x1425688ff: mov r11, r13
    r11 = v5386;

    // 0x142568902: xor r11, r10
    r11 = t30;

    // 0x142568905: imul r11, r10
    r11 = t31;

    // 0x142568909: mov rcx, r11
    rcx = v5595;

    // 0x14256890c: shr rcx, 0x3c
    rcx = t32;

    // 0x142568910: mov r15, r11
    r15 = v5595;

    // 0x142568913: shr r15, 0x20
    r15 = t33;

    // 0x142568917: shr r15, cl
    r15 = t34;

    // 0x142568924: mov r13, qword ptr [rbp - 0x28]
    r13 = v3790;

    // 0x142568928: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3869;

    // 0x142568933: xor r15, r11
    r15 = t35;

    // 0x142568936: imul r15, r10
    r15 = t36;

    // 0x14256893a: xor r15, rax
    r15 = t37;

    // 0x14256894d: sete r10b
    r10 = t38;

    // 0x14256895b: xor rdx, r11
    rdx = t39;

    // 0x14256895e: imul rdx, r11
    rdx = t40;

    // 0x142568962: mov rcx, rdx
    rcx = v5687;

    // 0x142568965: shr rcx, 0x3c
    rcx = t41;

    // 0x142568969: mov r13, rdx
    r13 = v5687;

    // 0x14256896c: shr r13, 0x20
    r13 = t42;

    // 0x142568970: shr r13, cl
    r13 = t43;

    // 0x142568973: and r10d, r9d
    r10 = t44;

    // 0x142568979: xor r13, rdx
    r13 = t45;

    // 0x14256897c: imul r13, r11
    r13 = t46;

    // 0x142568980: xor r13, rax
    r13 = t47;

    // 0x142568983: sub r13, qword ptr [rbp - 0xd8]
    r13 = v5742;

    // 0x14256898a: sub r13, r14
    r13 = v5749;

    // 0x14256898d: sub r13, rdi
    r13 = v5757;

    // 0x142568990: sub r13, r8
    r13 = v5765;

    // 0x14256899d: add rax, r13
    rax = t48;

    // 0x1425689a0: add rsi, qword ptr [rbp - 0xd0]
    rsi = v2831;

    // 0x1425689a7: add rsi, rdi
    rsi = v5791;

    // 0x1425689aa: add rsi, r8
    rsi = v5799;

    // 0x1425689be: add rcx, rax
    rcx = v5817;

    // 0x1425689c1: mov r11, rcx
    r11 = v5829;

    // 0x1425689d2: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2883;

    // 0x1425689dc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3073;

    // 0x1425689e0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2980;

    // 0x1425689e4: sub rcx, rdi
    rcx = t49;

    // 0x1425689e7: add rcx, rax
    rcx = t50;

    // 0x1425689ea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2844;

    // 0x1425689ee: sub rsi, rdi
    rsi = t51;

    // 0x1425689f1: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4660;

    // 0x1425689f8: mov rdx, r13
    rdx = v5891;

    // 0x1425689fb: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4372;

    // 0x142568a02: or rdx, r8
    rdx = v5895;

    // 0x142568a05: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5055;

    // 0x142568a0c: or rdx, r14
    rdx = v5904;

    // 0x142568a17: sub rcx, rdx
    rcx = v5873;

    // 0x142568a24: add rax, rcx
    rax = t52;

    // 0x142568a27: lea rcx, [rdx + rdi]
    rcx = v5863;

    // 0x142568a2b: sub rsi, rdx
    rsi = v5883;

    // 0x142568a2e: mov rdx, rax
    rdx = v5938;

    // 0x142568a31: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5287;

    // 0x142568a3c: add rcx, rdx
    rcx = v5946;

    // 0x142568a3f: sub rsi, rdx
    rsi = v5948;

    // 0x142568a42: sub rax, rdx
    rax = v5938;

    // 0x142568a45: mov r15, qword ptr [rbp - 0x60]
    r15 = v5450;

    // 0x142568a4d: add rcx, rsi
    rcx = v5964;

    // 0x142568a50: sub rax, rsi
    rax = v5980;

    // 0x142568a57: add rax, rcx
    rax = v5994;

    // 0x142568a67: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2857;

    // 0x142568a6b: sub rcx, rsi
    rcx = t53;

    // 0x142568a78: add rdx, rcx
    rdx = t54;

    // 0x142568a7b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3476;

    // 0x142568a7f: or rcx, qword ptr [rbp - 0x30]
    rcx = v3375;

    // 0x142568a83: or rcx, qword ptr [rbp - 0x38]
    rcx = v3275;

    // 0x142568a87: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x142568a97: setne al
    rax = t55;

    // 0x142568a9a: or al, byte ptr [rbp - 0x48]
    rax = t56;

    // 0x142568aa8: mov r11, rdi
    r11 = v5958;

    // 0x142568ab6: add rdx, rsi
    rdx = v6031;

    // 0x142568acb: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3034;

    // 0x142568ad2: sub rax, rsi
    rax = v6167;

    // 0x142568b0c: add rdi, rbx
    rdi = v6225;

    // 0x142568b0f: mov rcx, r8
    rcx = v5895;

    // 0x142568b16: mov r8, rdi
    r8 = v6237;

    // 0x142568b25: mov rdi, r14
    rdi = v5904;

    // 0x142568b2e: mov r9, qword ptr [rbp - 0x58]
    r9 = v3589;

    // 0x142568b32: sub r9, rsi
    r9 = v6283;

    // 0x142568b35: sub r9, rcx
    r9 = v6285;

    // 0x142568b42: add r9, rax
    r9 = t57;

    // 0x142568b45: sub rbx, r8
    rbx = v6221;

    // 0x142568b52: add rax, rbx
    rax = v6319;

    // 0x142568b5d: sub rbx, rax
    rbx = v6311;

    // 0x142568b6a: add rax, rbx
    rax = v6352;

    // 0x142568b75: sub rbx, rax
    rbx = v6344;

    // 0x142568b82: add rdi, rbx
    rdi = v6385;

    // 0x142568b85: mov rax, r11
    rax = v6122;

    // 0x142568b90: sub rbx, rdi
    rbx = v6377;

    // 0x142568b9d: add r8, rbx
    r8 = v6420;

    // 0x142568ba8: sub rbx, r8
    rbx = v6412;

    // 0x142568bb5: add r11, rbx
    r11 = v6453;

    // 0x142568bb8: mov r8, r9
    r8 = v6303;

    // 0x142568bcd: sub rdx, rcx
    rdx = v6471;

    // 0x142568bd0: sub rdx, r8
    rdx = v6475;

    // 0x142568bd7: sub r9, r8
    r9 = v6303;

    // 0x142568bda: sub r9, rdx
    r9 = v6495;

    // 0x142568be1: mov r13, qword ptr [rbp - 0x10]
    r13 = v6100;

    // 0x142568be5: or r13, r10
    r13 = v6515;

    // 0x142568be8: mov rax, qword ptr [rbp - 0x70]
    rax = v2950;

    // 0x142568bec: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3099;

    // 0x142568bf0: sub rsi, rax
    rsi = t58;

    // 0x142568bf3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5906;

    // 0x142568bfb: mov r14, qword ptr [rbp - 0x20]
    r14 = v2894;

    // 0x142568bff: sub r14, rax
    r14 = t59;

    // 0x142568c02: sub r14, rbx
    r14 = v6544;

    // 0x142568c09: mov rax, r14
    rax = v6552;

    // 0x142568c0c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5287;

    // 0x142568c1b: sub rsi, rbx
    rsi = v6528;

    // 0x142568c1e: sub rsi, rax
    rsi = v6590;

    // 0x142568c29: sub r14, rax
    r14 = v6552;

    // 0x142568c2c: sub r14, rsi
    r14 = v6621;

    // 0x142568c33: mov rbx, r14
    rbx = v6637;

    // 0x142568c3e: or r10, rdi
    r10 = v6573;

    // 0x142568c41: or r10, r15
    r10 = v5988;

    // 0x142568c4e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2950;

    // 0x142568c5a: add r14, rdi
    r14 = v6674;

    // 0x142568c6c: mov rsi, qword ptr [rbp - 0x130]
    rsi = v2993;

    // 0x142568c73: imul r14, rsi
    r14 = t60;

    // 0x142568c7b: add r14, rsi
    r14 = v6705;

    // 0x142568c86: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3021;

    // 0x142568c8d: mov r14, qword ptr [rbp - 0x128]
    r14 = v3505;

    // 0x142568c94: sub r14, rsi
    r14 = t61;

    // 0x142568c97: add r14, qword ptr [rbp - 0x80]
    r14 = t62;

    // 0x142568ca0: add r14, rsi
    r14 = v6734;

    // 0x142568cab: mov rax, qword ptr [rbp - 0xb0]
    rax = v3034;

    // 0x142568cb2: add rcx, rax
    rcx = v6777;

    // 0x142568cb5: add rcx, r8
    rcx = v6465;

    // 0x142568cb8: add rcx, rdx
    rcx = v6491;

    // 0x142568cbb: add r9, rcx
    r9 = v6795;

    // 0x142568cd0: imul rax, r13
    rax = v6822;

    // 0x142568ce1: imul rcx, qword ptr [rbp - 0x140]
    rcx = v3047;

    // 0x142568cfb: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3208;

    // 0x142568d02: mov rdx, r9
    rdx = v6855;

    // 0x142568d05: xor rdx, rax
    rdx = v6853;

    // 0x142568d0c: mov rcx, rdx
    rcx = v6866;

    // 0x142568d13: mov r14, rdx
    r14 = v6866;

    // 0x142568d2e: mov rax, r9
    rax = v6855;

    // 0x142568d31: xor rax, rsi
    rax = v6906;

    // 0x142568d38: mov rcx, rax
    rcx = v6917;

    // 0x142568d3f: mov rdx, rax
    rdx = v6917;

    // 0x142568d86: add rax, qword ptr [rbp - 0x148]
    rax = t63;

    // 0x142568d8d: add rax, r14
    rax = t64;

    // 0x142568d9d: imul rax, r13
    rax = v6995;

    // 0x142568da1: add r14, rax
    r14 = v7013;

    // 0x142568dac: mov rax, qword ptr [rbp - 0x158]
    rax = v2870;

    // 0x142568dbd: imul rcx, rax
    rcx = t65;

    // 0x142568dc5: add rcx, rax
    rcx = v7036;

    // 0x142568e03: add rax, qword ptr [rbp - 0x150]
    rax = t66;

    // 0x142568e0a: add rax, rdx
    rax = t67;

    // 0x142568e0d: imul rax, r13
    rax = v7098;

    // 0x142568e1e: add rdx, rax
    rdx = t68;

    // 0x142568e29: mov rax, qword ptr [rbp - 0x18]
    rax = v6538;

    // 0x142568e2d: add rax, rdi
    rax = v6674;

    // 0x142568e30: add rax, qword ptr [rbp - 0x10]
    rax = v7141;

    // 0x142568e34: add rax, qword ptr [rbp - 0x78]
    rax = v7149;

    // 0x142568e38: add rbx, rax
    rbx = v7157;

    // 0x142568e4d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2831;

    // 0x142568e8a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2883;

    // 0x142568ec7: mov rdx, rdi
    rdx = v7245;

    // 0x142568f0b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3008;

    // 0x142568faa: add rax, r8
    rax = v7428;

    // 0x142568fad: add rax, qword ptr [rbp - 0x50]
    rax = v7620;

    // 0x142568fb1: add rax, qword ptr [rbp - 0x58]
    rax = v7628;

    // 0x142568fb5: add rax, qword ptr [rbp - 0x40]
    rax = v7636;

    // 0x142568fb9: add rax, qword ptr [rbp - 0x38]
    rax = v7644;

    // 0x142568fbd: add rax, qword ptr [rbp - 0x30]
    rax = v7652;

    // 0x142568fc1: add rax, qword ptr [rbp - 0x20]
    rax = v7660;

    // 0x142568fdd: pop rbp
    rbp = v2057;

    // 0x14046214a: mov rsp, r12
    rsp = v6067;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6014;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6146;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6684;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6715;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6758;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6803;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6838;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7017;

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
    rbx = v7048;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7120;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7165;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v7720;

    // 0x1401b0df3: mov r8, rcx
    r8 = v7720;

    // 0x1401b0df6: imul r8, rax
    r8 = t69;

    // 0x1401b0dfa: mov r14, r8
    r14 = v7872;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t70;

    // 0x1401b0e01: mov rcx, r8
    rcx = v7872;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t71;

    // 0x1401b0e08: mov r15, r14
    r15 = v7878;

    // 0x1401b0e0b: shr r15, cl
    r15 = t72;

    // 0x1401b0e17: xor r15, r8
    r15 = t73;

    // 0x1401b0e1a: imul r15, rax
    r15 = t74;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t75;

    // 0x1401b0e21: shr r14, cl
    r14 = t76;

    // 0x1401b0e24: xor r14, r8
    r14 = t77;

    // 0x1401b0e27: imul r14, rax
    r14 = t78;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t79;

    // 0x1401b0e38: imul rcx, r14
    rcx = t80;

    // 0x1401b0e46: xor rax, rcx
    rax = t81;

    // 0x1401b0e51: sub r8, rcx
    r8 = v7971;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t82;

    // 0x1401b0e69: neg rcx
    rcx = t83;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t84;

    // 0x1401b0e89: xor r8, rcx
    r8 = t85;

    // 0x1401b0e96: imul rcx, r15
    rcx = t86;

    // 0x1401b0ea1: neg rcx
    rcx = t87;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t88;

    // 0x1401b0eba: imul rcx, r14
    rcx = t89;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t90;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v8079;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v8067;

    // 0x14027c200: mov rax, rcx
    rax = v8094;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t91;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t92;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t93;
    *(uint8_t*)0x7fff001fee4e = t94;
    *(uint8_t*)0x7fff001fee4d = t95;
    *(uint8_t*)0x7fff001fee4c = t96;
    *(uint8_t*)0x7fff001fee4b = t97;
    *(uint8_t*)0x7fff001fee4a = t98;
    *(uint8_t*)0x7fff001fee49 = t99;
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
    *(uint8_t*)0x7fff001fee77 = t100;
    *(uint8_t*)0x7fff001fee76 = t101;
    *(uint8_t*)0x7fff001fee75 = t102;
    *(uint8_t*)0x7fff001fee74 = t103;
    *(uint8_t*)0x7fff001fee73 = t104;
    *(uint8_t*)0x7fff001fee72 = t105;
    *(uint8_t*)0x7fff001fee71 = t106;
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
    *(uint8_t*)0x7fff001fee97 = t107;
    *(uint8_t*)0x7fff001fee96 = t108;
    *(uint8_t*)0x7fff001fee95 = t109;
    *(uint8_t*)0x7fff001fee94 = t110;
    *(uint8_t*)0x7fff001fee93 = t111;
    *(uint8_t*)0x7fff001fee92 = t112;
    *(uint8_t*)0x7fff001fee91 = t113;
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
    *(uint8_t*)0x7fff001feecf = t114;
    *(uint8_t*)0x7fff001feece = t115;
    *(uint8_t*)0x7fff001feecd = t116;
    *(uint8_t*)0x7fff001feecc = t117;
    *(uint8_t*)0x7fff001feecb = t118;
    *(uint8_t*)0x7fff001feeca = t119;
    *(uint8_t*)0x7fff001feec9 = t120;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t121;
    *(uint8_t*)0x7fff001fee26 = t122;
    *(uint8_t*)0x7fff001fee25 = t123;
    *(uint8_t*)0x7fff001fee24 = t124;
    *(uint8_t*)0x7fff001fee23 = t125;
    *(uint8_t*)0x7fff001fee22 = t126;
    *(uint8_t*)0x7fff001fee21 = t127;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t128;
    *(uint8_t*)0x7fff001fef2e = t129;
    *(uint8_t*)0x7fff001fef2d = t130;
    *(uint8_t*)0x7fff001fef2c = t131;
    *(uint8_t*)0x7fff001fef2b = t132;
    *(uint8_t*)0x7fff001fef2a = t133;
    *(uint8_t*)0x7fff001fef29 = t134;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t135;
    *(uint8_t*)0x7fff001fef3e = t136;
    *(uint8_t*)0x7fff001fef3d = t137;
    *(uint8_t*)0x7fff001fef3c = t138;
    *(uint8_t*)0x7fff001fef3b = t139;
    *(uint8_t*)0x7fff001fef3a = t140;
    *(uint8_t*)0x7fff001fef39 = t141;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t142;
    *(uint8_t*)0x7fff001fef46 = t143;
    *(uint8_t*)0x7fff001fef45 = t144;
    *(uint8_t*)0x7fff001fef44 = t145;
    *(uint8_t*)0x7fff001fef43 = t146;
    *(uint8_t*)0x7fff001fef42 = t147;
    *(uint8_t*)0x7fff001fef41 = t148;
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
    *(uint8_t*)0x7fff001fef67 = t149;
    *(uint8_t*)0x7fff001fef66 = t150;
    *(uint8_t*)0x7fff001fef65 = t151;
    *(uint8_t*)0x7fff001fef64 = t152;
    *(uint8_t*)0x7fff001fef63 = t153;
    *(uint8_t*)0x7fff001fef62 = t154;
    *(uint8_t*)0x7fff001fef61 = t155;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t156;
    *(uint8_t*)0x7fff001fef96 = t157;
    *(uint8_t*)0x7fff001fef95 = t158;
    *(uint8_t*)0x7fff001fef94 = t159;
    *(uint8_t*)0x7fff001fef93 = t160;
    *(uint8_t*)0x7fff001fef92 = t161;
    *(uint8_t*)0x7fff001fef91 = t162;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t163;
    *(uint8_t*)0x7fff001fef9e = t164;
    *(uint8_t*)0x7fff001fef9d = t165;
    *(uint8_t*)0x7fff001fef9c = t166;
    *(uint8_t*)0x7fff001fef9b = t167;
    *(uint8_t*)0x7fff001fef9a = t168;
    *(uint8_t*)0x7fff001fef99 = t169;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t170;
    *(uint8_t*)0x7fff001fefb6 = t171;
    *(uint8_t*)0x7fff001fefb5 = t172;
    *(uint8_t*)0x7fff001fefb4 = t173;
    *(uint8_t*)0x7fff001fefb3 = t174;
    *(uint8_t*)0x7fff001fefb2 = t175;
    *(uint8_t*)0x7fff001fefb1 = t176;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047e0ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141156dae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141156dbc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141156dce: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141156de3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142567fb1: push rbp
    *(uint8_t*)0x7fff001fee37 = t149;
    *(uint8_t*)0x7fff001fee36 = t150;
    *(uint8_t*)0x7fff001fee35 = t151;
    *(uint8_t*)0x7fff001fee34 = t152;
    *(uint8_t*)0x7fff001fee33 = t153;
    *(uint8_t*)0x7fff001fee32 = t154;
    *(uint8_t*)0x7fff001fee31 = t155;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142567fbf: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x142567fca: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc1;
    *(uint8_t*)0x7fff001fed66 = 0x8;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0x88;
    *(uint8_t*)0x7fff001fed63 = 0x58;
    *(uint8_t*)0x7fff001fed62 = 0xe9;
    *(uint8_t*)0x7fff001fed61 = 0x36;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x142567fd6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t177;
    *(uint8_t*)0x7fff001fee1e = t178;
    *(uint8_t*)0x7fff001fee1d = t179;
    *(uint8_t*)0x7fff001fee1c = t180;
    *(uint8_t*)0x7fff001fee1b = t181;
    *(uint8_t*)0x7fff001fee1a = t182;
    *(uint8_t*)0x7fff001fee19 = t183;
    *(uint64_t*)0x7fff001fee18 = v2844;

    // 0x142567fdf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t184;
    *(uint8_t*)0x7fff001fede6 = t185;
    *(uint8_t*)0x7fff001fede5 = t186;
    *(uint8_t*)0x7fff001fede4 = t187;
    *(uint8_t*)0x7fff001fede3 = t188;
    *(uint8_t*)0x7fff001fede2 = t189;
    *(uint8_t*)0x7fff001fede1 = t190;
    *(uint64_t*)0x7fff001fede0 = v2857;

    // 0x142567feb: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t191;
    *(uint8_t*)0x7fff001fecde = t192;
    *(uint8_t*)0x7fff001fecdd = t193;
    *(uint8_t*)0x7fff001fecdc = t194;
    *(uint8_t*)0x7fff001fecdb = t195;
    *(uint8_t*)0x7fff001fecda = t196;
    *(uint8_t*)0x7fff001fecd9 = t197;
    *(uint64_t*)0x7fff001fecd8 = v2870;

    // 0x14256800b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t198;
    *(uint8_t*)0x7fff001fee16 = t199;
    *(uint8_t*)0x7fff001fee15 = t200;
    *(uint8_t*)0x7fff001fee14 = t201;
    *(uint8_t*)0x7fff001fee13 = t202;
    *(uint8_t*)0x7fff001fee12 = t203;
    *(uint8_t*)0x7fff001fee11 = t204;
    *(uint64_t*)0x7fff001fee10 = v2894;

    // 0x142568023: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7a3d1cd71439067b;

    // 0x142568036: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7a3d1cd71439067c;

    // 0x14256803e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v2950;

    // 0x142568046: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2963;

    // 0x142568053: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t205;
    *(uint8_t*)0x7fff001fedf6 = t206;
    *(uint8_t*)0x7fff001fedf5 = t207;
    *(uint8_t*)0x7fff001fedf4 = t208;
    *(uint8_t*)0x7fff001fedf3 = t209;
    *(uint8_t*)0x7fff001fedf2 = t210;
    *(uint8_t*)0x7fff001fedf1 = t211;
    *(uint64_t*)0x7fff001fedf0 = v2980;

    // 0x14256805f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t212;
    *(uint8_t*)0x7fff001fed06 = t213;
    *(uint8_t*)0x7fff001fed05 = t214;
    *(uint8_t*)0x7fff001fed04 = t215;
    *(uint8_t*)0x7fff001fed03 = t216;
    *(uint8_t*)0x7fff001fed02 = t217;
    *(uint8_t*)0x7fff001fed01 = t218;
    *(uint64_t*)0x7fff001fed00 = v2993;

    // 0x142568075: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3008;

    // 0x142568083: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t219;
    *(uint8_t*)0x7fff001fecfe = t220;
    *(uint8_t*)0x7fff001fecfd = t221;
    *(uint8_t*)0x7fff001fecfc = t222;
    *(uint8_t*)0x7fff001fecfb = t223;
    *(uint8_t*)0x7fff001fecfa = t224;
    *(uint8_t*)0x7fff001fecf9 = t225;
    *(uint64_t*)0x7fff001fecf8 = v3021;

    // 0x142568091: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3034;

    // 0x14256809f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t226;
    *(uint8_t*)0x7fff001fecf6 = t227;
    *(uint8_t*)0x7fff001fecf5 = t228;
    *(uint8_t*)0x7fff001fecf4 = t229;
    *(uint8_t*)0x7fff001fecf3 = t230;
    *(uint8_t*)0x7fff001fecf2 = t231;
    *(uint8_t*)0x7fff001fecf1 = t232;
    *(uint64_t*)0x7fff001fecf0 = v3047;

    // 0x1425680ad: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t233;
    *(uint8_t*)0x7fff001fecee = t234;
    *(uint8_t*)0x7fff001feced = t235;
    *(uint8_t*)0x7fff001fecec = t236;
    *(uint8_t*)0x7fff001feceb = t237;
    *(uint8_t*)0x7fff001fecea = t238;
    *(uint8_t*)0x7fff001fece9 = t239;
    *(uint64_t*)0x7fff001fece8 = v3060;

    // 0x1425680bb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t240;
    *(uint8_t*)0x7fff001fedb6 = t241;
    *(uint8_t*)0x7fff001fedb5 = t242;
    *(uint8_t*)0x7fff001fedb4 = t243;
    *(uint8_t*)0x7fff001fedb3 = t244;
    *(uint8_t*)0x7fff001fedb2 = t245;
    *(uint8_t*)0x7fff001fedb1 = t246;
    *(uint64_t*)0x7fff001fedb0 = v3073;

    // 0x1425680c6: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t247;
    *(uint8_t*)0x7fff001fece6 = t248;
    *(uint8_t*)0x7fff001fece5 = t249;
    *(uint8_t*)0x7fff001fece4 = t250;
    *(uint8_t*)0x7fff001fece3 = t251;
    *(uint8_t*)0x7fff001fece2 = t252;
    *(uint8_t*)0x7fff001fece1 = t253;
    *(uint64_t*)0x7fff001fece0 = v3086;

    // 0x1425680d4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t254;
    *(uint8_t*)0x7fff001fedbe = t255;
    *(uint8_t*)0x7fff001fedbd = t256;
    *(uint8_t*)0x7fff001fedbc = t257;
    *(uint8_t*)0x7fff001fedbb = t258;
    *(uint8_t*)0x7fff001fedba = t259;
    *(uint8_t*)0x7fff001fedb9 = t260;
    *(uint64_t*)0x7fff001fedb8 = v3099;

    // 0x14256817b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3275;

    // 0x142568191: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3208;

    // 0x1425681c9: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3375;

    // 0x1425681d2: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x142568216: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3476;

    // 0x14256821d: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x142568230: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xd3;
    *(uint8_t*)0x7fff001fed0e = 0x21;
    *(uint8_t*)0x7fff001fed0d = 0xed;
    *(uint8_t*)0x7fff001fed0c = 0x23;
    *(uint8_t*)0x7fff001fed0b = 0x6d;
    *(uint8_t*)0x7fff001fed0a = 0x7e;
    *(uint8_t*)0x7fff001fed09 = 0xa4;
    *(uint64_t*)0x7fff001fed08 = v3505;

    // 0x142568240: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3524;

    // 0x142568269: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t261;
    *(uint8_t*)0x7fff001fedde = t262;
    *(uint8_t*)0x7fff001feddd = t263;
    *(uint8_t*)0x7fff001feddc = t264;
    *(uint8_t*)0x7fff001feddb = t265;
    *(uint8_t*)0x7fff001fedda = t266;
    *(uint8_t*)0x7fff001fedd9 = t267;
    *(uint64_t*)0x7fff001fedd8 = v3589;

    // 0x14256827a: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001feccf = t268;
    *(uint8_t*)0x7fff001fecce = t269;
    *(uint8_t*)0x7fff001feccd = t270;
    *(uint8_t*)0x7fff001feccc = t271;
    *(uint8_t*)0x7fff001feccb = t272;
    *(uint8_t*)0x7fff001fecca = t273;
    *(uint8_t*)0x7fff001fecc9 = t274;
    *(uint64_t*)0x7fff001fecc8 = v3610;

    // 0x142568295: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfc0d5ba17a1321f1;

    // 0x1425682a8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfc0d5ba17a1321f2;

    // 0x14256830f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3790;

    // 0x14256835b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x1b;
    *(uint8_t*)0x7fff001fed39 = 0xd;
    *(uint64_t*)0x7fff001fed38 = v3869;

    // 0x14256848b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2d6fbf1096640a70;

    // 0x14256849b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4233;

    // 0x142568501: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x35;
    *(uint8_t*)0x7fff001fed8e = 0x1b;
    *(uint8_t*)0x7fff001fed8d = 0x7;
    *(uint8_t*)0x7fff001fed8c = 0xf5;
    *(uint8_t*)0x7fff001fed8b = 0xc0;
    *(uint8_t*)0x7fff001fed8a = 0xc6;
    *(uint8_t*)0x7fff001fed89 = 0xea;
    *(uint64_t*)0x7fff001fed88 = v2883;

    // 0x14256850b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4372;

    // 0x142568532: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9894ed40249ca782;

    // 0x142568538: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14256856e: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3671;

    // 0x142568585: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x86176429766f4d8e;

    // 0x14256858c: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1425685c9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4d6853377265013a;

    // 0x1425685d4: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142568606: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4660;

    // 0x142568617: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x93;
    *(uint8_t*)0x7fff001fed16 = 0x7d;
    *(uint8_t*)0x7fff001fed15 = 0x13;
    *(uint8_t*)0x7fff001fed14 = 0x36;
    *(uint8_t*)0x7fff001fed13 = 0x43;
    *(uint8_t*)0x7fff001fed12 = 0x1b;
    *(uint8_t*)0x7fff001fed11 = 0x8e;
    *(uint64_t*)0x7fff001fed10 = v4689;

    // 0x14256869f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfd3bca88de172e2c;

    // 0x1425686a8: mov dword ptr [rbp - 0x8c], edi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1425686ed: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf7189828649349d3;

    // 0x1425686f4: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142568733: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc1ac0a6dbfdacf8;

    // 0x14256873e: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14256874b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5055;

    // 0x14256877e: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x35;
    *(uint8_t*)0x7fff001fed2e = 0x8c;
    *(uint8_t*)0x7fff001fed2d = 0x79;
    *(uint8_t*)0x7fff001fed2c = 0x12;
    *(uint8_t*)0x7fff001fed2b = 0x51;
    *(uint8_t*)0x7fff001fed2a = 0x9a;
    *(uint8_t*)0x7fff001fed29 = 0x2c;
    *(uint64_t*)0x7fff001fed28 = v5124;

    // 0x1425687d1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x4a;
    *(uint8_t*)0x7fff001fed36 = 0x71;
    *(uint8_t*)0x7fff001fed35 = 0x7d;
    *(uint8_t*)0x7fff001fed34 = 0xc2;
    *(uint8_t*)0x7fff001fed33 = 0x13;
    *(uint8_t*)0x7fff001fed32 = 0xba;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v5223;

    // 0x1425687e8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5160;

    // 0x142568802: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5287;

    // 0x14256888f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5450;

    // 0x1425688a6: cmp r9, rcx
    *(bytes<0>*)<sym> = t275;

    // 0x1425688ee: cmp r11, rcx
    *(bytes<0>*)<sym> = t276;

    // 0x14256892f: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v5628;

    // 0x14256894a: cmp r15, rcx
    *(bytes<0>*)<sym> = t277;

    // 0x142568973: and r10d, r9d
    *(bytes<0>*)<sym> = t278;

    // 0x1425689c4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x74;
    *(uint8_t*)0x7fff001fee0d = 0xad;
    *(uint8_t*)0x7fff001fee0c = 0xf;
    *(uint8_t*)0x7fff001fee0b = 0x26;
    *(uint8_t*)0x7fff001fee0a = 0xa5;
    *(uint8_t*)0x7fff001fee09 = 0x78;
    *(uint64_t*)0x7fff001fee08 = v5829;

    // 0x142568a0f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5906;

    // 0x142568a8e: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xc6;
    *(uint8_t*)0x7fff001fee46 = 0x74;
    *(uint8_t*)0x7fff001fee45 = 0xad;
    *(uint8_t*)0x7fff001fee44 = 0xf;
    *(uint8_t*)0x7fff001fee43 = 0x26;
    *(uint8_t*)0x7fff001fee42 = 0xa5;
    *(uint8_t*)0x7fff001fee41 = 0x78;
    *(uint64_t*)0x7fff001fee40 = v5837;

    // 0x142568a92: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
    *(uint64_t*)0x7fff001fee48 = v6014;

    // 0x142568aa0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6100;

    // 0x142568aae: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6124;

    // 0x142568ab9: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
    *(uint64_t*)0x7fff001fee70 = v6146;

    // 0x142568b19: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6237;

    // 0x142568b20: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x142568b59: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6329;

    // 0x142568b71: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6362;

    // 0x142568b8c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6397;

    // 0x142568ba4: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6430;

    // 0x142568c05: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6538;

    // 0x142568c17: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6575;

    // 0x142568c25: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6606;

    // 0x142568c3a: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6643;

    // 0x142568c5d: mov qword ptr [r12 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6684;

    // 0x142568c7e: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
    *(uint64_t*)0x7fff001feec8 = v6715;

    // 0x142568ca3: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v6758;

    // 0x142568cbe: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v6803;

    // 0x142568ce9: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v6838;

    // 0x142568da4: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
    *(uint64_t*)0x7fff001fef40 = v7017;

    // 0x142568dc8: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t321;
    *(uint8_t*)0x7fff001fef96 = t322;
    *(uint8_t*)0x7fff001fef95 = t323;
    *(uint8_t*)0x7fff001fef94 = t324;
    *(uint8_t*)0x7fff001fef93 = t325;
    *(uint8_t*)0x7fff001fef92 = t326;
    *(uint8_t*)0x7fff001fef91 = t327;
    *(uint64_t*)0x7fff001fef90 = v7048;

    // 0x142568e21: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t328;
    *(uint8_t*)0x7fff001fef9e = t329;
    *(uint8_t*)0x7fff001fef9d = t330;
    *(uint8_t*)0x7fff001fef9c = t331;
    *(uint8_t*)0x7fff001fef9b = t332;
    *(uint8_t*)0x7fff001fef9a = t333;
    *(uint8_t*)0x7fff001fef99 = t334;
    *(uint64_t*)0x7fff001fef98 = v7120;

    // 0x142568e3b: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v7165;

    // 0x142568ebb: mov dword ptr [r12 + 0x198], ebx
    *(uint32_t*)0x7fff001fefd8 = 0x78e9eb7e;

    // 0x142568eea: mov dword ptr [r12 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x8afa19df;

    // 0x142568f03: mov dword ptr [r12 + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0x78e9eb7e;

    // 0x142568f4d: mov dword ptr [r12 + 0x1a4], ebx
    *(uint32_t*)0x7fff001fefe4 = 0x403982f0;

    // 0x142568f84: mov dword ptr [r12 + 0x1a8], ebx
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x142568f90: mov dword ptr [r12 + 0x1ac], eax
    *(uint32_t*)0x7fff001fefec = 0x57785af2;

    // 0x14046214d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x140462152;

    // 0x14046215a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x14046215e;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t335;
    *(uint8_t*)0x7fff001feff6 = t336;
    *(uint8_t*)0x7fff001feff5 = t337;
    *(uint8_t*)0x7fff001feff4 = t338;
    *(uint8_t*)0x7fff001feff3 = t339;
    *(uint8_t*)0x7fff001feff2 = t340;
    *(uint8_t*)0x7fff001feff1 = t341;
    *(uint64_t*)0x7fff001feff0 = v7756;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t342;
    *(uint8_t*)0x7fff001fefee = t343;
    *(uint8_t*)0x7fff001fefed = t344;
    *(uint8_t*)0x7fff001fefec = t345;
    *(uint8_t*)0x7fff001fefeb = t346;
    *(uint8_t*)0x7fff001fefea = t347;
    *(uint8_t*)0x7fff001fefe9 = t348;
    *(uint64_t*)0x7fff001fefe8 = v7732;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t349;
    *(uint8_t*)0x7fff001fefe6 = t350;
    *(uint8_t*)0x7fff001fefe5 = t351;
    *(uint8_t*)0x7fff001fefe4 = t352;
    *(uint8_t*)0x7fff001fefe3 = t353;
    *(uint8_t*)0x7fff001fefe2 = t354;
    *(uint8_t*)0x7fff001fefe1 = t355;
    *(uint64_t*)0x7fff001fefe0 = v7740;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t356;
    *(uint8_t*)0x7fff001fefde = t357;
    *(uint8_t*)0x7fff001fefdd = t358;
    *(uint8_t*)0x7fff001fefdc = t359;
    *(uint8_t*)0x7fff001fefdb = t360;
    *(uint8_t*)0x7fff001fefda = t361;
    *(uint8_t*)0x7fff001fefd9 = t362;
    *(uint64_t*)0x7fff001fefd8 = v7772;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t363;
    *(uint8_t*)0x7fff001fefd6 = t364;
    *(uint8_t*)0x7fff001fefd5 = t365;
    *(uint8_t*)0x7fff001fefd4 = t366;
    *(uint8_t*)0x7fff001fefd3 = t367;
    *(uint8_t*)0x7fff001fefd2 = t368;
    *(uint8_t*)0x7fff001fefd1 = t369;
    *(uint64_t*)0x7fff001fefd0 = v7770;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v7776;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v7978;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t370;
    *(uint8_t*)0xbd3692db420d234d = t371;
    *(uint8_t*)0xbd3692db420d234c = t372;
    *(uint8_t*)0xbd3692db420d234b = t373;
    *(uint8_t*)0xbd3692db420d234a = t374;
    *(uint8_t*)0xbd3692db420d2349 = t375;
    *(uint8_t*)0xbd3692db420d2348 = t376;
    *(uint64_t*)0xbd3692db420d2347 = t377;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t378;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t379;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t380;
    *(uint8_t*)0x7fff001fefa6 = t381;
    *(uint8_t*)0x7fff001fefa5 = t382;
    *(uint8_t*)0x7fff001fefa4 = t383;
    *(uint8_t*)0x7fff001fefa3 = t384;
    *(uint8_t*)0x7fff001fefa2 = t385;
    *(uint8_t*)0x7fff001fefa1 = t386;
    *(uint64_t*)0x7fff001fefa0 = v8067;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v8119;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t387;
    *(uint8_t*)0x7fff001fef8e = t388;
    *(uint8_t*)0x7fff001fef8d = t389;
    *(uint8_t*)0x7fff001fef8c = t390;
    *(uint8_t*)0x7fff001fef8b = t391;
    *(uint8_t*)0x7fff001fef8a = t392;
    *(uint8_t*)0x7fff001fef89 = t393;
    *(uint64_t*)0x7fff001fef88 = v8086;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8121;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t394;
    *(uint8_t*)0x7fff001fef7e = t395;
    *(uint8_t*)0x7fff001fef7d = t396;
    *(uint8_t*)0x7fff001fef7c = t397;
    *(uint8_t*)0x7fff001fef7b = t398;
    *(uint8_t*)0x7fff001fef7a = t399;
    *(uint8_t*)0x7fff001fef79 = t400;
    *(uint64_t*)0x7fff001fef78 = v8094;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t401;
    *(uint8_t*)0x7fff001fef76 = t402;
    *(uint8_t*)0x7fff001fef75 = t403;
    *(uint8_t*)0x7fff001fef74 = t404;
    *(uint8_t*)0x7fff001fef73 = t405;
    *(uint8_t*)0x7fff001fef72 = t406;
    *(uint8_t*)0x7fff001fef71 = t407;
    *(uint64_t*)0x7fff001fef70 = v8115;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8069;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
