# Devirtualized pseudocode — chain driver_14049d268

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049d268` |
| seed | `0x996bcd588160834` |
| insns_emulated | `4000` |
| expected_insns | `9332` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1416ac5c9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3568 |
| raw mem_writes | 2949 |
| stmts after lifting | 6517 |
| constant-only writes before fold | 4982 |
| constant-only writes after fold  | 4982 |
| byte-stores coalesced | 296 |
| stmts killed by DCE | 3346 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xb
   rdx = 0xffffffffffffffff
   r12 = 0x1
   r13 = 0x1
   rsp = 0x7fff001fe960
   rip = 0x1416ac5d3
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v3406), 0x0)
    t2 = (v13915 * v3406)
    t3 = zext<?>(v13941)
    t4 = zext<?>(v13944)
    t5 = zext<?>(v13952)
    t6 = zext<?>(v13979)
    t7 = zext<?>(v13999)
    t8 = zext<?>(v14032)
    t9 = zext<?>(v14050)
   t10 = zext<?>(v14075)
   t11 = zext<?>(v14126)
   t12 = zext<?>(v14152)
   t13 = zext<?>(v14160)
   t14 = zext<?>(v14227)
   t15 = concat(extract<63:16>(v14228), (extract<15:0>(v14227) + zext<?>(v14253)))
   t16 = zext<?>(v14267)
   t17 = zext<?>(v14276)
   t18 = zext<?>(v14284)
   t19 = zext<?>(v14301)
   t20 = zext<?>(v14310)
   t21 = zext<?>(v14323)
   t22 = (v16377 * v3523)
   t23 = (v16385 ^ v16383)
   t24 = (v16387 * v16383)
   t25 = (v16398 >> 0x3c)
   t26 = (v16407 >> 0x20)
   t27 = (v16409 >> (zext<64>(extract<7:0>(v16400)) & 0x3f))
   t28 = (v16416 ^ v16394)
   t29 = (v16433 * v16383)
   t30 = (v16444 ^ v16446)
   t31 = (v16448 * v16446)
   t32 = (v16459 >> 0x3c)
   t33 = (v16468 >> 0x20)
   t34 = (v16470 >> (zext<64>(extract<7:0>(v16461)) & 0x3f))
   t35 = (v16477 ^ v16455)
   t36 = (v16484 * v16446)
   t37 = (v16491 ^ v16440)
   t38 = (v16554 ^ v16556)
   t39 = (v16558 * v16556)
   t40 = (v16569 >> 0x3c)
   t41 = (v16578 >> 0x20)
   t42 = (v16580 >> (zext<64>(extract<7:0>(v16571)) & 0x3f))
   t43 = (v16587 ^ v16565)
   t44 = (v16617 * v16556)
   t45 = (v16624 ^ v16440)
   t46 = concat(0xf351b9, ((v16643 == 1) ? 0x1 : 0x0))
   t47 = (v16657 ^ v16670)
   t48 = (v16672 * v16670)
   t49 = (v16683 >> 0x3c)
   t50 = (v16692 >> 0x20)
   t51 = (v16694 >> (zext<64>(extract<7:0>(v16685)) & 0x3f))
   t52 = (v16701 ^ v16679)
   t53 = (v16719 * v16670)
   t54 = (v16726 ^ v16440)
   t55 = concat(0x24e25199da39bb, ((v16745 == 1) ? 0x1 : 0x0))
   t56 = (v16770 ^ v16772)
   t57 = (v16774 * v16772)
   t58 = (v16785 >> 0x3c)
   t59 = (v16794 >> 0x20)
   t60 = (v16796 >> (zext<64>(extract<7:0>(v16787)) & 0x3f))
   t61 = (v16803 ^ v16781)
   t62 = (v16833 * v16772)
   t63 = (v16840 ^ v16440)
   t64 = (v16864 - v15836)
   t65 = (v16872 - v15997)
   t66 = (v16904 + v16896)
   t67 = zext<?>(v16914)
   t68 = concat(extract<63:8>(v16915), (((v16643 == 1) ? 0x1 : 0x0) & ((v16548 == 1) ? 0x1 : 0x0)))
   t69 = concat(extract<63:8>(v16915), ((((v16643 == 1) ? 0x1 : 0x0) & ((v16548 == 1) ? 0x1 : 0x0)) & ((v16745 == 1) ? 0x1 : 0x0)))
   t70 = zext<?>(v16932)
   t71 = (v16978 * v16980)
   t72 = (v16986 * v16980)
   t73 = (v17005 + v16988)
   t74 = (v17041 + v17033)
   t75 = (v17051 * v17053)
   t76 = (v17059 * v17053)
   t77 = (v17053 + v17033)
   t78 = (v17055 + v17033)
   t79 = (v17061 + v17033)
   t80 = (v17095 + v17147)
   t81 = (v17111 - v17147)
   t82 = (v17119 - v17147)
   t83 = concat(0x0, ((v16745 == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, (((v16745 == 1) ? 0x1 : 0x0) & ((v16548 == 1) ? 0x1 : 0x0)))
   t85 = concat(0x0, ((((v16745 == 1) ? 0x1 : 0x0) & ((v16548 == 1) ? 0x1 : 0x0)) & ((v16643 == 1) ? 0x1 : 0x0)))
   t86 = zext<?>(v19013)
   t87 = zext<?>(v19026)
   t88 = (v19328 + v19332)
   t89 = (v19340 * v19332)
   t90 = (v19342 + v19328)
   t91 = (v19356 + v19336)
   t92 = (v19346 - v19336)
   t93 = (v19551 * v19549)
   t94 = (v19675 - v19677)
   t95 = (v19687 + v19677)
   t96 = (v20032 * v20006)
   t97 = -(v20006)
   t98 = (v20050 + v20092)
   t99 = -(v20092)
  t100 = (v20130 + v20096)
  t101 = zext<?>(v20249)
  t102 = (v20254 * v20250)
  t103 = (v20256 + v20195)
  t104 = (v20286 - v20294)
  t105 = (v20346 - v20308)
  t106 = (v20592 - v20590)
  t107 = (v20606 * v20590)
  t108 = (v20813 - v20815)
  t109 = (v20825 + v20815)
  t110 = (v20848 - v20850)
  t111 = (v20860 + v20850)
  t112 = extract<63:56>(v2048)
  t113 = extract<55:48>(v2048)
  t114 = extract<47:40>(v2048)
  t115 = extract<39:32>(v2048)
  t116 = extract<31:24>(v2048)
  t117 = extract<23:16>(v2048)
  t118 = extract<15:8>(v2048)
  t119 = extract<63:56>(v2050)
  t120 = extract<55:48>(v2050)
  t121 = extract<47:40>(v2050)
  t122 = extract<39:32>(v2050)
  t123 = extract<31:24>(v2050)
  t124 = extract<23:16>(v2050)
  t125 = extract<15:8>(v2050)
  t126 = extract<63:56>(v2054)
  t127 = extract<55:48>(v2054)
  t128 = extract<47:40>(v2054)
  t129 = extract<39:32>(v2054)
  t130 = extract<31:24>(v2054)
  t131 = extract<23:16>(v2054)
  t132 = extract<15:8>(v2054)
  t133 = extract<63:56>(v2058)
  t134 = extract<55:48>(v2058)
  t135 = extract<47:40>(v2058)
  t136 = extract<39:32>(v2058)
  t137 = extract<31:24>(v2058)
  t138 = extract<23:16>(v2058)
  t139 = extract<15:8>(v2058)
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2053)
  t155 = extract<55:48>(v2053)
  t156 = extract<47:40>(v2053)
  t157 = extract<39:32>(v2053)
  t158 = extract<31:24>(v2053)
  t159 = extract<23:16>(v2053)
  t160 = extract<15:8>(v2053)
  t161 = extract<63:56>(v2055)
  t162 = extract<55:48>(v2055)
  t163 = extract<47:40>(v2055)
  t164 = extract<39:32>(v2055)
  t165 = extract<31:24>(v2055)
  t166 = extract<23:16>(v2055)
  t167 = extract<15:8>(v2055)
  t168 = extract<63:56>(v2057)
  t169 = extract<55:48>(v2057)
  t170 = extract<47:40>(v2057)
  t171 = extract<39:32>(v2057)
  t172 = extract<31:24>(v2057)
  t173 = extract<23:16>(v2057)
  t174 = extract<15:8>(v2057)
  t175 = extract<63:56>(v2403)
  t176 = extract<55:48>(v2403)
  t177 = extract<47:40>(v2403)
  t178 = extract<39:32>(v2403)
  t179 = extract<31:24>(v2403)
  t180 = extract<23:16>(v2403)
  t181 = extract<15:8>(v2403)
  t182 = extract<63:56>(v2059)
  t183 = extract<55:48>(v2059)
  t184 = extract<47:40>(v2059)
  t185 = extract<39:32>(v2059)
  t186 = extract<31:24>(v2059)
  t187 = extract<23:16>(v2059)
  t188 = extract<15:8>(v2059)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v3406)
  t197 = extract<55:48>(v3406)
  t198 = extract<47:40>(v3406)
  t199 = extract<39:32>(v3406)
  t200 = extract<31:24>(v3406)
  t201 = extract<23:16>(v3406)
  t202 = extract<15:8>(v3406)
  t203 = extract<63:56>(v3471)
  t204 = extract<55:48>(v3471)
  t205 = extract<47:40>(v3471)
  t206 = extract<39:32>(v3471)
  t207 = extract<31:24>(v3471)
  t208 = extract<23:16>(v3471)
  t209 = extract<15:8>(v3471)
  t210 = extract<63:56>(v3523)
  t211 = extract<55:48>(v3523)
  t212 = extract<47:40>(v3523)
  t213 = extract<39:32>(v3523)
  t214 = extract<31:24>(v3523)
  t215 = extract<23:16>(v3523)
  t216 = extract<15:8>(v3523)
  t217 = extract<63:56>(v3562)
  t218 = extract<55:48>(v3562)
  t219 = extract<47:40>(v3562)
  t220 = extract<39:32>(v3562)
  t221 = extract<31:24>(v3562)
  t222 = extract<23:16>(v3562)
  t223 = extract<15:8>(v3562)
  t224 = extract<63:56>(v3653)
  t225 = extract<55:48>(v3653)
  t226 = extract<47:40>(v3653)
  t227 = extract<39:32>(v3653)
  t228 = extract<31:24>(v3653)
  t229 = extract<23:16>(v3653)
  t230 = extract<15:8>(v3653)
  t231 = extract<63:56>(v3666)
  t232 = extract<55:48>(v3666)
  t233 = extract<47:40>(v3666)
  t234 = extract<39:32>(v3666)
  t235 = extract<31:24>(v3666)
  t236 = extract<23:16>(v3666)
  t237 = extract<15:8>(v3666)
  t238 = extract<63:56>(v3705)
  t239 = extract<55:48>(v3705)
  t240 = extract<47:40>(v3705)
  t241 = extract<39:32>(v3705)
  t242 = extract<31:24>(v3705)
  t243 = extract<23:16>(v3705)
  t244 = extract<15:8>(v3705)
  t245 = extract<63:56>(v3757)
  t246 = extract<55:48>(v3757)
  t247 = extract<47:40>(v3757)
  t248 = extract<39:32>(v3757)
  t249 = extract<31:24>(v3757)
  t250 = extract<23:16>(v3757)
  t251 = extract<15:8>(v3757)
  t252 = extract<63:56>(v3770)
  t253 = extract<55:48>(v3770)
  t254 = extract<47:40>(v3770)
  t255 = extract<39:32>(v3770)
  t256 = extract<31:24>(v3770)
  t257 = extract<23:16>(v3770)
  t258 = extract<15:8>(v3770)
  t259 = extract<63:56>(v3809)
  t260 = extract<55:48>(v3809)
  t261 = extract<47:40>(v3809)
  t262 = extract<39:32>(v3809)
  t263 = extract<31:24>(v3809)
  t264 = extract<23:16>(v3809)
  t265 = extract<15:8>(v3809)
  t266 = extract<63:56>(v13917)
  t267 = extract<55:48>(v13917)
  t268 = extract<47:40>(v13917)
  t269 = extract<39:32>(v13917)
  t270 = extract<31:24>(v13917)
  t271 = extract<23:16>(v13917)
  t272 = extract<15:8>(v13917)
  t273 = extract<31:0>(v13917)
  t274 = (v13941 << 0x5)
  t275 = (v13944 ^ extract<31:0>(v13917))
  t276 = (v13952 >> 0x19)
  t277 = (v13979 ^ v13952)
  t278 = (v13999 << 0xd)
  t279 = (v14032 ^ v13999)
  t280 = (v14050 * 0xc3a39497)
  t281 = extract<63:56>(v14076)
  t282 = extract<55:48>(v14076)
  t283 = extract<47:40>(v14076)
  t284 = extract<39:32>(v14076)
  t285 = extract<31:24>(v14075)
  t286 = extract<23:16>(v14075)
  t287 = extract<15:8>(v14075)
  t288 = (v14075 >> 0x10)
  t289 = (v14075 & 0x1ffff)
  t290 = (v14075 >> 0x11)
  t291 = extract<31:0>(v14259)
  t292 = (v14267 << 0x11)
  t293 = (v14276 | v14160)
  t294 = (0xd90827ec - v14284)
  t295 = (v14301 + 0xeacaba04)
  t296 = (v14310 + v14284)
  t297 = extract<31:24>(v14323)
  t298 = extract<23:16>(v14323)
  t299 = extract<15:8>(v14323)
  t300 = extract<7:0>(v14323)
  t301 = (v16533 - v16540)
  t302 = (v16628 - v16635)
  t303 = extract<63:56>(v16379)
  t304 = extract<55:48>(v16379)
  t305 = extract<47:40>(v16379)
  t306 = extract<39:32>(v16379)
  t307 = extract<31:24>(v16379)
  t308 = extract<23:16>(v16379)
  t309 = extract<15:8>(v16379)
  t310 = (v16730 - v16737)
  t311 = extract<63:56>(v16844)
  t312 = extract<55:48>(v16844)
  t313 = extract<47:40>(v16844)
  t314 = extract<39:32>(v16844)
  t315 = extract<31:24>(v16844)
  t316 = extract<23:16>(v16844)
  t317 = extract<15:8>(v16844)
  t318 = extract<31:0>(v16651)
  t319 = ((((v16643 == 1) ? 0x1 : 0x0) & ((v16548 == 1) ? 0x1 : 0x0)) & ((v16745 == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v16931)
  t321 = extract<63:56>(v17219)
  t322 = extract<55:48>(v17219)
  t323 = extract<47:40>(v17219)
  t324 = extract<39:32>(v17219)
  t325 = extract<31:24>(v17219)
  t326 = extract<23:16>(v17219)
  t327 = extract<15:8>(v17219)
  t328 = extract<31:0>(v19006)
  t329 = ((((v16745 == 1) ? 0x1 : 0x0) & ((v16548 == 1) ? 0x1 : 0x0)) & ((v16643 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v19025)
  t331 = extract<63:56>(v19382)
  t332 = extract<55:48>(v19382)
  t333 = extract<47:40>(v19382)
  t334 = extract<39:32>(v19382)
  t335 = extract<31:24>(v19382)
  t336 = extract<23:16>(v19382)
  t337 = extract<15:8>(v19382)
  t338 = extract<63:56>(v19561)
  t339 = extract<55:48>(v19561)
  t340 = extract<47:40>(v19561)
  t341 = extract<39:32>(v19561)
  t342 = extract<31:24>(v19561)
  t343 = extract<23:16>(v19561)
  t344 = extract<15:8>(v19561)
  t345 = extract<63:56>(v19691)
  t346 = extract<55:48>(v19691)
  t347 = extract<47:40>(v19691)
  t348 = extract<39:32>(v19691)
  t349 = extract<31:24>(v19691)
  t350 = extract<23:16>(v19691)
  t351 = extract<15:8>(v19691)
  t352 = extract<63:56>(v20134)
  t353 = extract<55:48>(v20134)
  t354 = extract<47:40>(v20134)
  t355 = extract<39:32>(v20134)
  t356 = extract<31:24>(v20134)
  t357 = extract<23:16>(v20134)
  t358 = extract<15:8>(v20134)
  t359 = extract<31:0>(v16379)
  t360 = extract<63:56>(v20501)
  t361 = extract<55:48>(v20501)
  t362 = extract<47:40>(v20501)
  t363 = extract<39:32>(v20501)
  t364 = extract<31:24>(v20501)
  t365 = extract<23:16>(v20501)
  t366 = extract<15:8>(v20501)
  t367 = extract<63:56>(v20632)
  t368 = extract<55:48>(v20632)
  t369 = extract<47:40>(v20632)
  t370 = extract<39:32>(v20632)
  t371 = extract<31:24>(v20632)
  t372 = extract<23:16>(v20632)
  t373 = extract<15:8>(v20632)
  t374 = extract<63:56>(v20829)
  t375 = extract<55:48>(v20829)
  t376 = extract<47:40>(v20829)
  t377 = extract<39:32>(v20829)
  t378 = extract<31:24>(v20829)
  t379 = extract<23:16>(v20829)
  t380 = extract<15:8>(v20829)
  t381 = extract<63:56>(v20864)
  t382 = extract<55:48>(v20864)
  t383 = extract<47:40>(v20864)
  t384 = extract<39:32>(v20864)
  t385 = extract<31:24>(v20864)
  t386 = extract<23:16>(v20864)
  t387 = extract<15:8>(v20864)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cb9d8a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416a8625: mov rbp, rsp
    rbp = v2770;

    // 0x1416a8628: sub rsp, 0x4d0
    rsp = 0x7fff001fe960;

    // 0x1416a862f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1416a8637: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1416a867a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1416a869b: mov rdi, rdx
    rdi = v2884;

    // 0x1416a86bd: mov rcx, rsi
    rcx = v2910;

    // 0x1416a86d0: imul rsi, rdi
    rsi = v2941;

    // 0x1416a86f2: mov r8, rcx
    r8 = v2970;

    // 0x1416a86f5: mov r9, rcx
    r9 = v2970;

    // 0x1416a86f8: xor r8, rdi
    r8 = v2974;

    // 0x1416a86ff: mov rcx, r8
    rcx = v2987;

    // 0x1416a8706: mov r14, r8
    r14 = v2987;

    // 0x1416a8724: mov r8, r9
    r8 = v2978;

    // 0x1416a8727: xor r8, rdi
    r8 = v3035;

    // 0x1416a872e: mov rcx, r8
    rcx = v3046;

    // 0x1416a8735: mov rsi, r8
    rsi = v3046;

    // 0x1416a874c: mov r11, r9
    r11 = v2978;

    // 0x1416a8756: xor r9, rax
    r9 = v3082;

    // 0x1416a875d: mov rcx, r9
    rcx = v3104;

    // 0x1416a8764: mov r8, r9
    r8 = v3104;

    // 0x1416a8778: xor r11, r10
    r11 = v3133;

    // 0x1416a877f: mov rcx, r11
    rcx = v3142;

    // 0x1416a8786: mov rbx, r11
    rbx = v3142;

    // 0x1416a8811: mov rcx, r9
    rcx = v3266;

    // 0x1416a882f: movups xmm10, xmmword ptr [r12 + 0x188]
    zmm10 = 0x0;

    // 0x1416a8846: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1416a8855: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1416a8860: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1416a889c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1416a88cc: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1416a88f0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1416a8959: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1416a8968: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1416a8995: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1416a89d1: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1416a89e0: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1416a8a0d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1416a8a66: mov rdx, r13
    rdx = v2792;

    // 0x1416a8ab1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2841;

    // 0x1416a8ade: movdqu xmm4, xmmword ptr [rdi + rbx]
    zmm4 = 0xe0ea36780faff176;

    // 0x1416a8b04: movdqu xmm5, xmmword ptr [rdi + rbx]
    zmm5 = 0xe0ea36780faff176;

    // 0x1416a8b2a: movdqu xmm6, xmmword ptr [rdi + rbx]
    zmm6 = 0xe0ea36780faff176;

    // 0x1416a8b76: movdqu xmm1, xmmword ptr [rdi + rbx]
    zmm1 = 0xe0ea36780faff176;

    // 0x1416a8be9: movdqu xmm0, xmmword ptr [rdi + rbx]
    zmm0 = 0xe0ea36780faff176;

    // 0x1416a8c0b: imul rdi, qword ptr [rbp - 0x18]
    rdi = v4247;

    // 0x1416a8c41: mov r9, qword ptr [rbp - 0x20]
    r9 = v2910;

    // 0x1416a8c55: mov al, byte ptr [rbp - 0x10]
    rax = t1;

    // 0x1416a8c58: or al, cl
    rax = t1;

    // 0x1416a8c68: add rsi, r10
    rsi = v4360;

    // 0x1416a8c78: mov rdx, r11
    rdx = v3876;

    // 0x1416a8ca5: mov rax, rdx
    rax = v4390;

    // 0x1416a8cb1: mov rcx, r15
    rcx = v4401;

    // 0x1416a8ce0: movdqu xmm11, xmmword ptr [r8 + rdi]
    zmm11 = 0x0;

    // 0x1416a8cf3: or rax, r10
    rax = v4423;

    // 0x1416a8d4e: or rax, rdx
    rax = v4640;

    // 0x1416a8d5b: mov r15, qword ptr [rbp - 0x28]
    r15 = v2794;

    // 0x1416a8d73: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2792;

    // 0x1416a8d87: sub rdx, rax
    rdx = v4697;

    // 0x1416a8d8a: mov r10, qword ptr [rbp - 0x18]
    r10 = v2884;

    // 0x1416a8d8e: imul rdx, r10
    rdx = v4716;

    // 0x1416a8d99: sub rsi, rax
    rsi = v4730;

    // 0x1416a8d9c: add rax, rdx
    rax = v4726;

    // 0x1416a8da2: mov r14, qword ptr [rbp - 0x40]
    r14 = v2841;

    // 0x1416a8e32: mov r11, qword ptr [rbp - 0x20]
    r11 = v2910;

    // 0x1416a8e36: mov r8, r11
    r8 = v4892;

    // 0x1416a8e49: imul r9, r10
    r9 = v4906;

    // 0x1416a8e77: add rdi, r10
    rdi = v4961;

    // 0x1416a8e85: mov rax, qword ptr [rax + r8]
    rax = v3939;

    // 0x1416a8e94: mov rax, qword ptr [rdx + r8]
    rax = v3939;

    // 0x1416a8ea3: mov rax, qword ptr [rsi + r8]
    rax = v3939;

    // 0x1416a8eb2: mov rax, qword ptr [rcx + r8]
    rax = v3939;

    // 0x1416a8ec7: mov rax, qword ptr [rax + rdi]
    rax = v3939;

    // 0x1416a8edf: mov rdx, r11
    rdx = v4892;

    // 0x1416a8f12: movdqu xmm12, xmmword ptr [rdx + rsi]
    zmm12 = 0x0;

    // 0x1416a8f33: pshufd xmm13, xmm11, 0xee
    zmm13 = 0x0;

    // 0x1416a8f39: pshufd xmm14, xmm12, 0xee
    zmm14 = 0x0;

    // 0x1416a8f44: mov rax, r10
    rax = v5193;

    // 0x1416a8f57: mov rax, r15
    rax = v5215;

    // 0x1416a8f6f: mov rcx, r14
    rcx = v5235;

    // 0x1416a8f82: mov r8, rcx
    r8 = v5268;

    // 0x1416a8f85: mov r11, rcx
    r11 = v5268;

    // 0x1416a8f92: mov rcx, r10
    rcx = v5193;

    // 0x1416a8fa0: mov rcx, r15
    rcx = v5215;

    // 0x1416a8fb3: mov rsi, r14
    rsi = v5235;

    // 0x1416a8fc1: mov rdi, r11
    rdi = v5272;

    // 0x1416a8fc4: mov rsi, r11
    rsi = v5272;

    // 0x1416a8ffa: mov rax, r10
    rax = v5193;

    // 0x1416a900c: mov rax, r14
    rax = v5235;

    // 0x1416a9040: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x1416a9069: mov r13, r14
    r13 = v5235;

    // 0x1416a9072: mov r14, r10
    r14 = v5193;

    // 0x1416a9166: mov rdx, r13
    rdx = v5660;

    // 0x1416a916d: mov rax, r14
    rax = v5672;

    // 0x1416a91bb: mov rdi, r13
    rdi = v5660;

    // 0x1416a91c2: mov r8, r14
    r8 = v5672;

    // 0x1416a9209: mov r8, qword ptr [rbp - 0x60]
    r8 = v5272;

    // 0x1416a920d: mov rcx, r8
    rcx = v6345;

    // 0x1416a9214: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5215;

    // 0x1416a921b: mov rdx, r9
    rdx = v6356;

    // 0x1416a9239: mov rsi, r13
    rsi = v5660;

    // 0x1416a9242: mov r11, r14
    r11 = v5672;

    // 0x1416a9245: mov rbx, r14
    rbx = v5672;

    // 0x1416a9255: mov r12, rsi
    r12 = v6404;

    // 0x1416a9258: mov r14, rsi
    r14 = v6404;

    // 0x1416a925f: mov rsi, r8
    rsi = v6345;

    // 0x1416a9262: mov r15, r8
    r15 = v6345;

    // 0x1416a9270: mov rbx, r11
    rbx = v6420;

    // 0x1416a9282: mov rcx, r9
    rcx = v6356;

    // 0x1416a9285: mov rbx, r9
    rbx = v6356;

    // 0x1416a92d0: mov rdx, r14
    rdx = v6452;

    // 0x1416a92ed: mov rdx, rbx
    rdx = v6514;

    // 0x1416a9347: mov rdx, r10
    rdx = v6812;

    // 0x1416a934a: xor rdx, rax
    rdx = v6819;

    // 0x1416a9351: mov rcx, rdx
    rcx = v6830;

    // 0x1416a9358: mov rsi, rdx
    rsi = v6830;

    // 0x1416a9365: mov r8, rsi
    r8 = v6859;

    // 0x1416a9372: mov rsi, r10
    rsi = v6812;

    // 0x1416a9375: xor rsi, rdx
    rsi = v6868;

    // 0x1416a937c: mov rcx, rsi
    rcx = v6879;

    // 0x1416a9383: mov rdi, rsi
    rdi = v6879;

    // 0x1416a93bf: mov rdx, r10
    rdx = v6812;

    // 0x1416a93c9: xor rdx, rax
    rdx = v6958;

    // 0x1416a93d0: mov rcx, rdx
    rcx = v6980;

    // 0x1416a93d7: mov rsi, rdx
    rsi = v6980;

    // 0x1416a9416: xor r10, r9
    r10 = v7066;

    // 0x1416a941d: mov rcx, r10
    rcx = v7075;

    // 0x1416a9424: mov rdx, r10
    rdx = v7075;

    // 0x1416a945a: mov rax, qword ptr [rbp - 0xa0]
    rax = v5197;

    // 0x1416a9461: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5250;

    // 0x1416a9473: mov rsi, rax
    rsi = v7191;

    // 0x1416a947e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5299;

    // 0x1416a948a: mov rdi, rdx
    rdi = v7221;

    // 0x1416a948d: mov r9, qword ptr [rbp - 0x210]
    r9 = v5348;

    // 0x1416a94ed: mov r9, qword ptr [rbp - 0x38]
    r9 = v6420;

    // 0x1416a94f1: mov rax, r9
    rax = v7406;

    // 0x1416a94f8: mov rdx, r14
    rdx = v6452;

    // 0x1416a951b: mov rsi, r9
    rsi = v7406;

    // 0x1416a951e: mov r11, r9
    r11 = v7406;

    // 0x1416a9525: mov rax, r14
    rax = v6452;

    // 0x1416a9573: mov r8, r11
    r8 = v7482;

    // 0x1416a95c6: mov r11, qword ptr [rbp - 0x228]
    r11 = v4592;

    // 0x1416a95d3: mov r8, qword ptr [rbp - 0x68]
    r8 = v4762;

    // 0x1416a960a: mov r10, r8
    r10 = v7785;

    // 0x1416a96ad: mov rax, qword ptr [rbp - 0x208]
    rax = v6424;

    // 0x1416a96e4: mov rsi, qword ptr [rbp - 0x200]
    rsi = v6494;

    // 0x1416a96f0: mov r15, rsi
    r15 = v8233;

    // 0x1416a9778: mov r14, r8
    r14 = v8461;

    // 0x1416a977f: or r14, rcx
    r14 = v8444;

    // 0x1416a979b: mov r13, r10
    r13 = v7870;

    // 0x1416a97cd: mov rdi, r9
    rdi = v8590;

    // 0x1416a97e1: or r14, rdi
    r14 = v8605;

    // 0x1416a983f: or r14, rax
    r14 = v8760;

    // 0x1416a9854: mov rax, rcx
    rax = v8809;

    // 0x1416a9857: mov rdi, rcx
    rdi = v8809;

    // 0x1416a986b: or r14, rax
    r14 = v8815;

    // 0x1416a98ad: mov rsi, r8
    rsi = v8934;

    // 0x1416a98c1: or r14, rsi
    r14 = v8949;

    // 0x1416a9922: or r14, rax
    r14 = v9121;

    // 0x1416a9925: mov r13, qword ptr [rbp - 0x38]
    r13 = v6420;

    // 0x1416a992f: mov r8, qword ptr [rbp - 0x58]
    r8 = v6452;

    // 0x1416a993f: mov rax, rcx
    rax = v9174;

    // 0x1416a9942: mov rdi, rcx
    rdi = v9174;

    // 0x1416a9956: or r14, rax
    r14 = v9180;

    // 0x1416a9969: mov r9, r8
    r9 = v9155;

    // 0x1416a999b: mov rsi, r8
    rsi = v9301;

    // 0x1416a99af: or r14, rsi
    r14 = v9316;

    // 0x1416a9a0b: or r14, rax
    r14 = v9486;

    // 0x1416a9a0e: mov r12, qword ptr [rbp - 0x60]
    r12 = v5272;

    // 0x1416a9a18: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5215;

    // 0x1416a9a2c: mov rax, rdx
    rax = v9541;

    // 0x1416a9a2f: mov rdi, rdx
    rdi = v9541;

    // 0x1416a9a43: or r14, rax
    r14 = v9547;

    // 0x1416a9a4b: mov rsi, r12
    rsi = v9509;

    // 0x1416a9a57: mov rax, r11
    rax = v9520;

    // 0x1416a9a88: mov rsi, r8
    rsi = v9673;

    // 0x1416a9a9c: or r14, rsi
    r14 = v9688;

    // 0x1416a9aab: mov rsi, r12
    rsi = v9509;

    // 0x1416a9ab2: mov r10, r11
    r10 = v9520;

    // 0x1416a9b08: or r14, rax
    r14 = v9857;

    // 0x1416a9b0b: mov rax, r14
    rax = v9873;

    // 0x1416a9b18: xor rax, r8
    rax = v9882;

    // 0x1416a9b1f: mov rcx, rax
    rcx = v9891;

    // 0x1416a9b26: mov rdx, rax
    rdx = v9891;

    // 0x1416a9b33: mov rdi, rdx
    rdi = v9920;

    // 0x1416a9b40: mov rdx, r14
    rdx = v9873;

    // 0x1416a9b4a: xor rdx, rax
    rdx = v9929;

    // 0x1416a9b51: mov rcx, rdx
    rcx = v9951;

    // 0x1416a9b58: mov rsi, rdx
    rsi = v9951;

    // 0x1416a9b70: mov r8, rdi
    r8 = v9980;

    // 0x1416a9b8c: mov rdi, rcx
    rdi = v10032;

    // 0x1416a9ba0: mov rdx, r14
    rdx = v9873;

    // 0x1416a9ba3: xor rdx, rax
    rdx = v10047;

    // 0x1416a9baa: mov rcx, rdx
    rcx = v10058;

    // 0x1416a9bb1: mov rsi, rdx
    rsi = v10058;

    // 0x1416a9be0: mov rsi, r11
    rsi = v9520;

    // 0x1416a9be7: mov r14, r12
    r14 = v9509;

    // 0x1416a9bea: mov rcx, r12
    rcx = v9509;

    // 0x1416a9bf9: mov rdi, r11
    rdi = v9520;

    // 0x1416a9c00: mov rax, r12
    rax = v9509;

    // 0x1416a9c2c: mov rsi, r11
    rsi = v9520;

    // 0x1416a9c33: mov r10, r12
    r10 = v9509;

    // 0x1416a9c75: mov r9, qword ptr [rbp - 0x58]
    r9 = v6452;

    // 0x1416a9c9c: mov r15, r11
    r15 = v9520;

    // 0x1416a9ce8: mov rdx, r15
    rdx = v10481;

    // 0x1416a9d39: mov r8, qword ptr [rbp - 0x58]
    r8 = v6452;

    // 0x1416a9da5: mov rax, r13
    rax = v9144;

    // 0x1416a9dac: mov rsi, r8
    rsi = v10712;

    // 0x1416a9dd1: mov r10, r13
    r10 = v9144;

    // 0x1416a9ddf: mov rax, r8
    rax = v10712;

    // 0x1416a9de2: mov r9, r8
    r9 = v10712;

    // 0x1416a9e2e: mov r10, r13
    r10 = v9144;

    // 0x1416a9e35: mov r15, r9
    r15 = v10974;

    // 0x1416a9e38: mov r13, r9
    r13 = v10974;

    // 0x1416a9e7f: mov r9, qword ptr [rbp - 0x60]
    r9 = v5272;

    // 0x1416a9e89: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5215;

    // 0x1416a9f4f: mov rdx, r9
    rdx = v11235;

    // 0x1416a9f52: mov rcx, r9
    rcx = v11235;

    // 0x1416a9f59: mov rdi, r12
    rdi = v11246;

    // 0x1416a9f69: mov r14, r8
    r14 = v11620;

    // 0x1416a9f70: or r14, r11
    r14 = v11583;

    // 0x1416a9f73: mov rcx, r9
    rcx = v11235;

    // 0x1416a9f7a: mov r9, r13
    r9 = v11108;

    // 0x1416a9f8c: mov r13, qword ptr [rbp - 0x38]
    r13 = v6420;

    // 0x1416a9f90: mov rsi, r13
    rsi = v11680;

    // 0x1416a9fcc: mov rax, r10
    rax = v11761;

    // 0x1416a9fe0: or r14, rax
    r14 = v11776;

    // 0x1416a9fed: mov r8, rdx
    r8 = v11590;

    // 0x1416a9ff4: mov r10, r13
    r10 = v11680;

    // 0x1416aa04f: or r14, rax
    r14 = v11958;

    // 0x1416aa055: mov r15, rdx
    r15 = v11590;

    // 0x1416aa05e: mov rax, rsi
    rax = v11984;

    // 0x1416aa072: or r14, rax
    r14 = v11988;

    // 0x1416aa0b6: mov r8, r11
    r8 = v12109;

    // 0x1416aa0ca: or r14, r8
    r14 = v12124;

    // 0x1416aa12b: or r14, rax
    r14 = v12305;

    // 0x1416aa13c: mov rax, rsi
    rax = v12331;

    // 0x1416aa150: or r14, rax
    r14 = v12335;

    // 0x1416aa190: mov rsi, r8
    rsi = v12442;

    // 0x1416aa1a4: or r14, rsi
    r14 = v12457;

    // 0x1416aa201: or r14, rax
    r14 = v12622;

    // 0x1416aa204: mov r8, qword ptr [rbp - 0x68]
    r8 = v4762;

    // 0x1416aa20e: mov rcx, qword ptr [rbp - 0x228]
    rcx = v4592;

    // 0x1416aa221: mov rax, r10
    rax = v12666;

    // 0x1416aa235: or r14, rax
    r14 = v12670;

    // 0x1416aa242: mov r15, r8
    r15 = v12636;

    // 0x1416aa24a: mov r9, rcx
    r9 = v12647;

    // 0x1416aa28a: mov rdi, r8
    rdi = v12802;

    // 0x1416aa291: or r14, rdi
    r14 = v12817;

    // 0x1416aa2f0: or r14, rax
    r14 = v12985;

    // 0x1416aa2fd: mov rdi, r14
    rdi = v12992;

    // 0x1416aa300: xor rdi, rsi
    rdi = v12999;

    // 0x1416aa307: mov rcx, rdi
    rcx = v13010;

    // 0x1416aa30e: mov rax, rdi
    rax = v13010;

    // 0x1416aa329: mov rdi, r14
    rdi = v12992;

    // 0x1416aa32c: xor rdi, rsi
    rdi = v13050;

    // 0x1416aa333: mov rcx, rdi
    rcx = v13061;

    // 0x1416aa33a: mov r8, rdi
    r8 = v13061;

    // 0x1416aa34e: mov r9, r8
    r9 = v13097;

    // 0x1416aa37c: mov rdi, r14
    rdi = v12992;

    // 0x1416aa37f: xor rdi, rsi
    rdi = v13145;

    // 0x1416aa386: mov rcx, rdi
    rcx = v13156;

    // 0x1416aa38d: mov r8, rdi
    r8 = v13156;

    // 0x1416aa3cd: mov rdi, r14
    rdi = v12992;

    // 0x1416aa3d0: xor rdi, rsi
    rdi = v13249;

    // 0x1416aa3d7: mov rcx, rdi
    rcx = v13260;

    // 0x1416aa3de: mov r8, rdi
    r8 = v13260;

    // 0x1416aa415: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9873;

    // 0x1416aa41c: xor rdi, rsi
    rdi = v13335;

    // 0x1416aa423: mov rcx, rdi
    rcx = v13346;

    // 0x1416aa42a: mov r8, rdi
    r8 = v13346;

    // 0x1416aa466: mov rax, qword ptr [rbp - 0x70]
    rax = v5170;

    // 0x1416aa46a: imul rax, rsi
    rax = v13437;

    // 0x1416aa46e: mov rdi, rsi
    rdi = v13430;

    // 0x1416aa471: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5087;

    // 0x1416aa494: mov r10, qword ptr [rbp - 0x128]
    r10 = v5143;

    // 0x1416aa49f: imul rcx, rdi
    rcx = v13486;

    // 0x1416aa4a3: mov rbx, rdi
    rbx = v13443;

    // 0x1416aa4a6: mov r11, qword ptr [rbp - 0x20]
    r11 = v2910;

    // 0x1416aa4b0: mov r8, rax
    r8 = v13504;

    // 0x1416aa4cb: mov r9, qword ptr [rbp - 0x28]
    r9 = v2794;

    // 0x1416aa4e3: imul rcx, rbx
    rcx = v13554;

    // 0x1416aa4e7: mov r15, rbx
    r15 = v13492;

    // 0x1416aa4f4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2792;

    // 0x1416aa501: mov r12, qword ptr [rbp - 0x50]
    r12 = v4343;

    // 0x1416aa509: add rdi, rax
    rdi = v13599;

    // 0x1416aa539: mov rax, qword ptr [rbp - 0xd8]
    rax = v5053;

    // 0x1416aa540: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4401;

    // 0x1416aa550: mov rsi, rax
    rsi = v13686;

    // 0x1416aa553: mov r11, rax
    r11 = v13686;

    // 0x1416aa567: mov r8, qword ptr [rbp - 0x78]
    r8 = v4461;

    // 0x1416aa57a: mov rcx, r11
    rcx = v13709;

    // 0x1416aa5a8: mov r11, r8
    r11 = v13769;

    // 0x1416aa5be: mov rcx, r10
    rcx = v13484;

    // 0x1416aa5e5: imul r8, qword ptr [rbp - 0xd0]
    r8 = t2;

    // 0x1416aa5fa: mov edi, r8d
    rdi = t3;

    // 0x1416aa5fd: shl edi, cl
    rdi = t4;

    // 0x1416aa5ff: xor edi, r8d
    rdi = t5;

    // 0x1416aa60b: mov ebx, edi
    rbx = t5;

    // 0x1416aa60d: shr ebx, cl
    rbx = t6;

    // 0x1416aa61c: mov rdx, rcx
    rdx = v13989;

    // 0x1416aa61f: xor ebx, edi
    rbx = t7;

    // 0x1416aa621: imul rax, r15
    rax = v13880;

    // 0x1416aa625: mov r15, r9
    r15 = v13535;

    // 0x1416aa631: mov edi, ebx
    rdi = t7;

    // 0x1416aa633: shl edi, cl
    rdi = t8;

    // 0x1416aa638: mov r9, rdx
    r9 = v14040;

    // 0x1416aa63b: xor edi, ebx
    rdi = t9;

    // 0x1416aa64a: imul edi, eax
    rdi = t10;

    // 0x1416aa64d: mov r13, qword ptr [rbp - 0x68]
    r13 = v4762;

    // 0x1416aa658: lea eax, [rdi + r13]
    rax = t10;

    // 0x1416aa65c: mov rdx, rdi
    rdx = v14076;

    // 0x1416aa65f: mov ecx, eax
    rcx = t10;

    // 0x1416aa661: sub eax, esi
    rax = t10;

    // 0x1416aa663: mov esi, edx
    rsi = t10;

    // 0x1416aa66c: shr esi, 0x10
    rsi = t11;

    // 0x1416aa67f: and ecx, edi
    rcx = t12;

    // 0x1416aa681: and eax, edi
    rax = t13;

    // 0x1416aa683: mov r8, qword ptr [rbp - 0x18]
    r8 = v2884;

    // 0x1416aa687: imul r9, r8
    r9 = v14048;

    // 0x1416aa6af: mov edi, edx
    rdi = t10;

    // 0x1416aa6b1: shr edi, 0x11
    rdi = t14;

    // 0x1416aa6bc: adc di, r13w
    rdi = t15;

    // 0x1416aa6c0: sub edi, esi
    rdi = t16;

    // 0x1416aa6c2: shl edi, 0x11
    rdi = t17;

    // 0x1416aa6c5: or edi, eax
    rdi = t18;

    // 0x1416aa6cf: sub eax, edi
    rax = t19;

    // 0x1416aa6d1: add eax, 0xeacaba04
    rax = t20;

    // 0x1416aa6d6: imul eax, r8d
    rax = t20;

    // 0x1416aa6da: add eax, edi
    rax = t21;

    // 0x1416aa6ef: mov r9, r15
    r9 = v14011;

    // 0x1416aa6f2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2792;

    // 0x1416aa6f9: mov rax, rdi
    rax = v14350;

    // 0x1416aa734: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13492;

    // 0x1416aa738: imul rsi, rdx
    rsi = v14401;

    // 0x1416aa73c: mov r15, qword ptr [rbp - 0x20]
    r15 = v2910;

    // 0x1416aa750: add r8, rcx
    r8 = v14435;

    // 0x1416aa778: imul rsi, rdx
    rsi = v14485;

    // 0x1416aa78c: add r8, rcx
    r8 = v14515;

    // 0x1416aa7b4: imul rsi, rdx
    rsi = v14565;

    // 0x1416aa7c8: add r8, rcx
    r8 = v14595;

    // 0x1416aa7f0: imul rsi, rdx
    rsi = v14645;

    // 0x1416aa804: add r8, rcx
    r8 = v14675;

    // 0x1416aa82f: imul rsi, rdx
    rsi = v14725;

    // 0x1416aa840: add r8, rcx
    r8 = v14759;

    // 0x1416aa874: mov r13, r9
    r13 = v14348;

    // 0x1416aa887: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3344;

    // 0x1416aa895: sub rsi, rcx
    rsi = v14848;

    // 0x1416aa8a5: imul rdi, rdx
    rdi = v14834;

    // 0x1416aa8c0: mov rax, rbx
    rax = v14354;

    // 0x1416aa8cd: sub r15, r11
    r15 = v14911;

    // 0x1416aa8d0: add r11, rbx
    r11 = v14354;

    // 0x1416aa8da: add rax, rcx
    rax = v14907;

    // 0x1416aa8dd: sub rsi, rcx
    rsi = v14895;

    // 0x1416aa8e0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2884;

    // 0x1416aa8e8: add rax, r8
    rax = v14946;

    // 0x1416aa8f2: sub rsi, r8
    rsi = v14954;

    // 0x1416aa902: mov rbx, rax
    rbx = v14997;

    // 0x1416aa90f: mov rdi, qword ptr [rbp - 0x190]
    rdi = v2978;

    // 0x1416aa916: xor rdi, rax
    rdi = v15007;

    // 0x1416aa91d: mov rcx, rdi
    rcx = v15018;

    // 0x1416aa924: mov rsi, rdi
    rsi = v15018;

    // 0x1416aa93c: mov r11, rsi
    r11 = v15058;

    // 0x1416aa950: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5053;

    // 0x1416aa957: mov rdi, r9
    rdi = v15080;

    // 0x1416aa961: mov rcx, rdi
    rcx = v15091;

    // 0x1416aa968: mov rax, rdi
    rax = v15091;

    // 0x1416aa97f: mov r10, r9
    r10 = v15080;

    // 0x1416aa989: mov rcx, r10
    rcx = v15138;

    // 0x1416aa990: mov rdi, r10
    rdi = v15138;

    // 0x1416aa9a5: imul r15, rdx
    r15 = v14919;

    // 0x1416aa9f0: mov r8, r9
    r8 = v15080;

    // 0x1416aa9f3: mov r11, r9
    r11 = v15080;

    // 0x1416aa9fd: mov rcx, r8
    rcx = v15262;

    // 0x1416aaa04: mov r10, r8
    r10 = v15262;

    // 0x1416aaa2a: mov r9, rcx
    r9 = v15326;

    // 0x1416aaa3b: mov r8, r11
    r8 = v15253;

    // 0x1416aaa45: mov rcx, r8
    rcx = v15352;

    // 0x1416aaa4c: mov r10, r8
    r10 = v15352;

    // 0x1416aaa8a: mov r10, r11
    r10 = v15253;

    // 0x1416aaa94: mov rcx, r10
    rcx = v15447;

    // 0x1416aaa9b: mov r11, r10
    r11 = v15447;

    // 0x1416aaab6: mov rcx, r11
    rcx = v15487;

    // 0x1416aaab9: sub rcx, rsi
    rcx = v15505;

    // 0x1416aaad3: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9873;

    // 0x1416aaada: xor rdx, rdi
    rdx = v15525;

    // 0x1416aaae1: mov rcx, rdx
    rcx = v15536;

    // 0x1416aaae8: mov r11, rdx
    r11 = v15536;

    // 0x1416aaaf8: mov r8, rax
    r8 = v15567;

    // 0x1416aab09: mov r10, qword ptr [rbp - 0x148]
    r10 = v6812;

    // 0x1416aab10: xor r10, rax
    r10 = v15587;

    // 0x1416aab17: mov rcx, r10
    rcx = v15598;

    // 0x1416aab1e: mov r15, r10
    r15 = v15598;

    // 0x1416aab2c: add rbx, rsi
    rbx = v15222;

    // 0x1416aab3d: mov r9, r13
    r9 = v14822;

    // 0x1416aab5d: xor r14, rsi
    r14 = v15689;

    // 0x1416aab64: mov rcx, r14
    rcx = v15698;

    // 0x1416aab6b: mov r8, r14
    r8 = v15698;

    // 0x1416aab99: mov rdx, r8
    rdx = v15770;

    // 0x1416aaba3: mov r10, qword ptr [rbp - 0x18]
    r10 = v2884;

    // 0x1416aabbb: sub r13, rbx
    r13 = v15802;

    // 0x1416aabc5: imul r13, rax
    r13 = v15815;

    // 0x1416aabc9: lea r8, [rbx + r13]
    r8 = v15836;

    // 0x1416aabe1: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2854;

    // 0x1416aabe8: mov r9, rdi
    r9 = v15863;

    // 0x1416aabeb: xor r9, rsi
    r9 = v15861;

    // 0x1416aabf2: mov rcx, r9
    rcx = v15874;

    // 0x1416aabf9: mov rax, r9
    rax = v15874;

    // 0x1416aac21: mov rsi, rdi
    rsi = v15863;

    // 0x1416aac24: xor rsi, rdx
    rsi = v15924;

    // 0x1416aac2b: mov rcx, rsi
    rcx = v15935;

    // 0x1416aac32: mov r9, rsi
    r9 = v15935;

    // 0x1416aac43: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13492;

    // 0x1416aac4e: mov r11, r10
    r11 = v15791;

    // 0x1416aac51: imul rbx, rcx
    rbx = v15905;

    // 0x1416aac7a: mov rsi, rdi
    rsi = v15863;

    // 0x1416aac7d: xor rsi, rdx
    rsi = v16024;

    // 0x1416aac84: mov rcx, rsi
    rcx = v16035;

    // 0x1416aac8b: mov r9, rsi
    r9 = v16035;

    // 0x1416aacbe: mov rsi, rdi
    rsi = v15863;

    // 0x1416aacc1: xor rsi, rdx
    rsi = v16098;

    // 0x1416aacc8: mov rcx, rsi
    rcx = v16109;

    // 0x1416aaccf: mov r9, rsi
    r9 = v16109;

    // 0x1416aad02: mov rsi, rdi
    rsi = v15863;

    // 0x1416aad05: xor rsi, rdx
    rsi = v16172;

    // 0x1416aad0c: mov rcx, rsi
    rcx = v16183;

    // 0x1416aad13: mov rdi, rsi
    rdi = v16183;

    // 0x1416aad1d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13455;

    // 0x1416aad21: mov r9, qword ptr [rbp - 0x30]
    r9 = v13632;

    // 0x1416aad2a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v13514;

    // 0x1416aad31: mov r9, qword ptr [rbp - 0x100]
    r9 = v13647;

    // 0x1416aad54: mov rax, rdi
    rax = v16259;

    // 0x1416aad57: sub rax, qword ptr [rbp - 0x48]
    rax = v16277;

    // 0x1416aad85: mov rax, qword ptr [rbp - 0x338]
    rax = v3393;

    // 0x1416aad90: lea rax, [rbx + r9]
    rax = v15997;

    // 0x1416aada8: imul rsi, qword ptr [rbp - 0xf8]
    rsi = t22;

    // 0x1416aadba: mov r15, rsi
    r15 = v16379;

    // 0x1416aadbd: xor r15, r14
    r15 = t23;

    // 0x1416aadc0: imul r15, r14
    r15 = t24;

    // 0x1416aadc4: mov rcx, r15
    rcx = v16394;

    // 0x1416aadc7: shr rcx, 0x3c
    rcx = t25;

    // 0x1416aadcb: mov rdx, r15
    rdx = v16394;

    // 0x1416aadce: shr rdx, 0x20
    rdx = t26;

    // 0x1416aadd2: shr rdx, cl
    rdx = t27;

    // 0x1416aade2: xor rdx, r15
    rdx = t28;

    // 0x1416aade5: imul rdx, r14
    rdx = t29;

    // 0x1416aade9: mov r8, rsi
    r8 = v16379;

    // 0x1416aadf6: xor r8, r14
    r8 = t30;

    // 0x1416aadf9: imul r8, r14
    r8 = t31;

    // 0x1416aadfd: mov rcx, r8
    rcx = v16455;

    // 0x1416aae00: shr rcx, 0x3c
    rcx = t32;

    // 0x1416aae04: mov r15, r8
    r15 = v16455;

    // 0x1416aae07: shr r15, 0x20
    r15 = t33;

    // 0x1416aae0b: shr r15, cl
    r15 = t34;

    // 0x1416aae0e: xor r15, r8
    r15 = t35;

    // 0x1416aae11: imul r15, r14
    r15 = t36;

    // 0x1416aae15: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x1416aae1b: mov r11, qword ptr [rbp - 0x40]
    r11 = v2841;

    // 0x1416aae2d: add r10, rdi
    r10 = v16359;

    // 0x1416aae30: xor r15, rdx
    r15 = t37;

    // 0x1416aae44: mov r8, rsi
    r8 = v16379;

    // 0x1416aae51: xor r8, r14
    r8 = t38;

    // 0x1416aae54: imul r8, r14
    r8 = t39;

    // 0x1416aae58: mov rcx, r8
    rcx = v16565;

    // 0x1416aae5b: shr rcx, 0x3c
    rcx = t40;

    // 0x1416aae5f: mov r15, r8
    r15 = v16565;

    // 0x1416aae62: shr r15, 0x20
    r15 = t41;

    // 0x1416aae66: shr r15, cl
    r15 = t42;

    // 0x1416aae73: mov rax, qword ptr [rbp - 0x118]
    rax = v13613;

    // 0x1416aae7f: xor r15, r8
    r15 = t43;

    // 0x1416aae82: imul r15, r14
    r15 = t44;

    // 0x1416aae86: xor r15, rdx
    r15 = t45;

    // 0x1416aae96: mov rax, qword ptr [rbp - 0x78]
    rax = v13852;

    // 0x1416aae9a: mov rcx, qword ptr [rbp - 0x360]
    rcx = v14170;

    // 0x1416aaea5: sete r12b
    r12 = t46;

    // 0x1416aaeb0: mov rax, rsi
    rax = v16379;

    // 0x1416aaec4: xor rax, r15
    rax = t47;

    // 0x1416aaec7: imul rax, r15
    rax = t48;

    // 0x1416aaecb: mov rcx, rax
    rcx = v16679;

    // 0x1416aaece: shr rcx, 0x3c
    rcx = t49;

    // 0x1416aaed2: mov r14, rax
    r14 = v16679;

    // 0x1416aaed5: shr r14, 0x20
    r14 = t50;

    // 0x1416aaed9: shr r14, cl
    r14 = t51;

    // 0x1416aaedc: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v14203;

    // 0x1416aaee3: mov r13d, dword ptr [rbp - 0x2d4]
    r13 = t21;

    // 0x1416aaeee: xor r14, rax
    r14 = t52;

    // 0x1416aaef1: imul r14, r15
    r14 = t53;

    // 0x1416aaef5: xor r14, rdx
    r14 = t54;

    // 0x1416aaf05: mov rax, qword ptr [rbp - 0x350]
    rax = v14927;

    // 0x1416aaf0c: mov rcx, qword ptr [rbp - 0x348]
    rcx = v15182;

    // 0x1416aaf1e: sete r15b
    r15 = t55;

    // 0x1416aaf29: mov rax, rsi
    rax = v16379;

    // 0x1416aaf36: xor rax, r8
    rax = t56;

    // 0x1416aaf39: imul rax, r8
    rax = t57;

    // 0x1416aaf3d: mov rcx, rax
    rcx = v16781;

    // 0x1416aaf40: shr rcx, 0x3c
    rcx = t58;

    // 0x1416aaf44: mov r14, rax
    r14 = v16781;

    // 0x1416aaf47: shr r14, 0x20
    r14 = t59;

    // 0x1416aaf4b: shr r14, cl
    r14 = t60;

    // 0x1416aaf58: mov rsi, qword ptr [rbp - 0x358]
    rsi = v14447;

    // 0x1416aaf63: xor r14, rax
    r14 = t61;

    // 0x1416aaf66: imul r14, r8
    r14 = t62;

    // 0x1416aaf6a: xor r14, rdx
    r14 = t63;

    // 0x1416aaf74: mov rax, r14
    rax = v16844;

    // 0x1416aaf77: sub rax, qword ptr [rbp - 0x48]
    rax = v16862;

    // 0x1416aaf7b: sub rax, qword ptr [rbp - 0x340]
    rax = t64;

    // 0x1416aaf82: sub rax, rbx
    rax = t65;

    // 0x1416aaf85: sub rax, r9
    rax = v16880;

    // 0x1416aaf88: sub rax, rdi
    rax = v16888;

    // 0x1416aaf95: add rcx, rax
    rcx = t66;

    // 0x1416aaf98: mov eax, r12d
    rax = t67;

    // 0x1416aaf9b: and al, byte ptr [rbp - 0x50]
    rax = t68;

    // 0x1416aaf9e: and al, r15b
    rax = t69;

    // 0x1416aafa1: movzx eax, al
    rax = t70;

    // 0x1416aafab: mov r9, rax
    r9 = v16935;

    // 0x1416aafb2: add rcx, r10
    rcx = v16525;

    // 0x1416aafc3: mov rdx, qword ptr [rbp - 0x368]
    rdx = v14076;

    // 0x1416aafca: imul rax, rdx
    rax = t71;

    // 0x1416aafd8: imul rcx, rdx
    rcx = t72;

    // 0x1416aafe6: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x1416aaffa: add rsi, rcx
    rsi = t73;

    // 0x1416ab005: add rax, rsi
    rax = v16982;

    // 0x1416ab008: sub rcx, rsi
    rcx = v16988;

    // 0x1416ab00b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v13917;

    // 0x1416ab012: add r8, rcx
    r8 = t74;

    // 0x1416ab01f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3406;

    // 0x1416ab026: imul rdx, rsi
    rdx = t75;

    // 0x1416ab034: imul rdi, rsi
    rdi = t76;

    // 0x1416ab038: add rsi, rcx
    rsi = t77;

    // 0x1416ab03b: add rdx, rcx
    rdx = t78;

    // 0x1416ab03e: add rdi, rcx
    rdi = t79;

    // 0x1416ab041: mov rcx, r8
    rcx = v17043;

    // 0x1416ab049: add rax, rcx
    rax = v17025;

    // 0x1416ab04c: sub rsi, rcx
    rsi = v17065;

    // 0x1416ab04f: sub rdx, rcx
    rdx = v17073;

    // 0x1416ab052: sub rdi, rcx
    rdi = v17081;

    // 0x1416ab055: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15977;

    // 0x1416ab064: imul rsi, rcx
    rsi = v17103;

    // 0x1416ab068: add rax, rsi
    rax = t80;

    // 0x1416ab06b: sub rdx, rsi
    rdx = t81;

    // 0x1416ab06e: sub rdi, rsi
    rdi = t82;

    // 0x1416ab076: add rax, rdx
    rax = v17151;

    // 0x1416ab079: sub rdi, rdx
    rdi = v17167;

    // 0x1416ab07c: mov rcx, r9
    rcx = v16946;

    // 0x1416ab07f: or rcx, qword ptr [rbp - 0x20]
    rcx = v16508;

    // 0x1416ab08b: add rdi, rax
    rdi = v17179;

    // 0x1416ab095: mov rax, qword ptr [rbp - 0x398]
    rax = v8590;

    // 0x1416ab0a5: mov rcx, qword ptr [rbp - 0x390]
    rcx = v8747;

    // 0x1416ab0c0: mov rsi, rax
    rsi = v17278;

    // 0x1416ab0c3: xor rsi, rdi
    rsi = v17280;

    // 0x1416ab0ca: mov rcx, rsi
    rcx = v17291;

    // 0x1416ab0d1: mov rdx, rsi
    rdx = v17291;

    // 0x1416ab0de: mov r8, rax
    r8 = v17278;

    // 0x1416ab0eb: xor r8, r9
    r8 = v17329;

    // 0x1416ab0f2: mov rcx, r8
    rcx = v17338;

    // 0x1416ab0f9: mov rsi, r8
    rsi = v17338;

    // 0x1416ab11b: mov r8, rax
    r8 = v17278;

    // 0x1416ab11e: xor r8, rdi
    r8 = v17389;

    // 0x1416ab125: mov rcx, r8
    rcx = v17400;

    // 0x1416ab12c: mov r9, r8
    r9 = v17400;

    // 0x1416ab15a: or rsi, rcx
    rsi = v17431;

    // 0x1416ab167: xor rax, rdi
    rax = v17472;

    // 0x1416ab16e: mov rcx, rax
    rcx = v17481;

    // 0x1416ab175: mov r8, rax
    r8 = v17481;

    // 0x1416ab19d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2884;

    // 0x1416ab1a4: or rax, rsi
    rax = v17465;

    // 0x1416ab1aa: mov rcx, qword ptr [rbp - 0x380]
    rcx = v12802;

    // 0x1416ab1ba: mov rdx, qword ptr [rbp - 0x378]
    rdx = v12972;

    // 0x1416ab1d6: mov r9, rdx
    r9 = v17604;

    // 0x1416ab1d9: xor r9, r8
    r9 = v17606;

    // 0x1416ab1e0: mov rcx, r9
    rcx = v17617;

    // 0x1416ab1e7: mov rdi, r9
    rdi = v17617;

    // 0x1416ab1fb: mov r14, rdx
    r14 = v17604;

    // 0x1416ab1fe: xor r14, rbx
    r14 = v17646;

    // 0x1416ab205: mov rcx, r14
    rcx = v17657;

    // 0x1416ab20c: mov rsi, r14
    rsi = v17657;

    // 0x1416ab23e: mov r8, rdx
    r8 = v17604;

    // 0x1416ab241: xor r8, rdi
    r8 = v17724;

    // 0x1416ab248: mov rcx, r8
    rcx = v17735;

    // 0x1416ab24f: mov rbx, r8
    rbx = v17735;

    // 0x1416ab270: or r8, r9
    r8 = v17717;

    // 0x1416ab27d: xor rdx, rdi
    rdx = v17798;

    // 0x1416ab284: mov rcx, rdx
    rcx = v17807;

    // 0x1416ab28b: mov r9, rdx
    r9 = v17807;

    // 0x1416ab2b0: or rcx, r8
    rcx = v17791;

    // 0x1416ab2b3: mov rcx, qword ptr [rbp - 0x3d8]
    rcx = v7938;

    // 0x1416ab2e9: mov rbx, rdx
    rbx = v17929;

    // 0x1416ab2ec: xor rbx, r9
    rbx = v17931;

    // 0x1416ab2f3: mov rcx, rbx
    rcx = v17942;

    // 0x1416ab2fa: mov rsi, rbx
    rsi = v17942;

    // 0x1416ab31c: mov r9, rdx
    r9 = v17929;

    // 0x1416ab31f: xor r9, rax
    r9 = v17992;

    // 0x1416ab326: mov rcx, r9
    rcx = v18003;

    // 0x1416ab32d: mov rdi, r9
    rdi = v18003;

    // 0x1416ab34b: mov rbx, rdx
    rbx = v17929;

    // 0x1416ab34e: xor rbx, r9
    rbx = v18050;

    // 0x1416ab355: mov rcx, rbx
    rcx = v18061;

    // 0x1416ab35c: mov rax, rbx
    rax = v18061;

    // 0x1416ab363: shr rax, cl
    rax = v18076;

    // 0x1416ab387: xor rdx, rdi
    rdx = v18117;

    // 0x1416ab38e: mov rcx, rdx
    rcx = v18126;

    // 0x1416ab395: mov r9, rdx
    r9 = v18126;

    // 0x1416ab3ac: or rcx, r14
    rcx = v18092;

    // 0x1416ab3c8: or rax, rcx
    rax = v18164;

    // 0x1416ab3dc: mov rax, qword ptr [rbp - 0x3c8]
    rax = v8934;

    // 0x1416ab3ec: mov rcx, qword ptr [rbp - 0x3c0]
    rcx = v9108;

    // 0x1416ab407: mov rdi, rax
    rdi = v18278;

    // 0x1416ab40a: xor rdi, rsi
    rdi = v18280;

    // 0x1416ab411: mov rcx, rdi
    rcx = v18291;

    // 0x1416ab418: mov rdx, rdi
    rdx = v18291;

    // 0x1416ab42f: mov rbx, rax
    rbx = v18278;

    // 0x1416ab432: xor rbx, r9
    rbx = v18327;

    // 0x1416ab439: mov rcx, rbx
    rcx = v18338;

    // 0x1416ab440: mov rdi, rbx
    rdi = v18338;

    // 0x1416ab462: mov r9, rax
    r9 = v18278;

    // 0x1416ab465: xor r9, rsi
    r9 = v18389;

    // 0x1416ab46c: mov rcx, r9
    rcx = v18400;

    // 0x1416ab473: mov rbx, r9
    rbx = v18400;

    // 0x1416ab4a1: or rsi, rcx
    rsi = v18431;

    // 0x1416ab4ae: xor rax, rdi
    rax = v18472;

    // 0x1416ab4b5: mov rcx, rax
    rcx = v18481;

    // 0x1416ab4bc: mov r9, rax
    r9 = v18481;

    // 0x1416ab4df: or rax, rsi
    rax = v18465;

    // 0x1416ab535: mov rax, rcx
    rax = v18638;

    // 0x1416ab53b: mov r9, rax
    r9 = v18649;

    // 0x1416ab556: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3432;

    // 0x1416ab55d: sub r9, rdx
    r9 = v18654;

    // 0x1416ab560: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3419;

    // 0x1416ab567: sbb r12, r8
    r12 = v18674;

    // 0x1416ab571: imul r12, r10
    r12 = v18694;

    // 0x1416ab575: imul r9, r10
    r9 = v18684;

    // 0x1416ab579: mov r14, r9
    r14 = v18717;

    // 0x1416ab57c: add r14, rdx
    r14 = v18721;

    // 0x1416ab57f: mov r10, rdx
    r10 = v18682;

    // 0x1416ab582: mov r15, r12
    r15 = v18713;

    // 0x1416ab585: adc r15, r8
    r15 = v18733;

    // 0x1416ab592: mov rdx, qword ptr [rbp - 0x370]
    rdx = v14527;

    // 0x1416ab5b9: mov rax, rcx
    rax = v18638;

    // 0x1416ab5c5: sub rax, r10
    rax = v18780;

    // 0x1416ab5c8: sbb rdi, r8
    rdi = v18793;

    // 0x1416ab5cb: mov rcx, r9
    rcx = v18717;

    // 0x1416ab5ec: mov r8, qword ptr [rbp - 0x18]
    r8 = v2884;

    // 0x1416ab606: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10032;

    // 0x1416ab61f: imul rdi, rdx
    rdi = v18843;

    // 0x1416ab623: imul rax, rdx
    rax = v18835;

    // 0x1416ab63f: mov r8, rdx
    r8 = v18977;

    // 0x1416ab649: mov dl, byte ptr [rbp - 0x100]
    rdx = t83;

    // 0x1416ab64f: and dl, byte ptr [rbp - 0x50]
    rdx = t84;

    // 0x1416ab652: and dl, byte ptr [rbp - 0x108]
    rdx = t85;

    // 0x1416ab658: mov ebx, edx
    rbx = t86;

    // 0x1416ab65a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2841;

    // 0x1416ab661: movzx r9d, bl
    r9 = t87;

    // 0x1416ab672: or rdx, r8
    rdx = v18984;

    // 0x1416ab683: mov rax, rcx
    rax = v19074;

    // 0x1416ab689: or rdx, rsi
    rdx = v19090;

    // 0x1416ab68c: add rax, r14
    rax = v18943;

    // 0x1416ab696: adc rdx, r15
    rdx = v18951;

    // 0x1416ab6a0: pshufd xmm9, xmm8, 0xee
    zmm9 = 0x0;

    // 0x1416ab6ab: mov rdi, qword ptr [rbp - 0x220]
    rdi = v3458;

    // 0x1416ab6ba: mov rsi, qword ptr [rbp - 0x230]
    rsi = v3445;

    // 0x1416ab6d5: mov r13, rbx
    r13 = v19183;

    // 0x1416ab6d8: or r13, r9
    r13 = v19190;

    // 0x1416ab6db: imul rsi, r13
    rsi = v19164;

    // 0x1416ab6df: imul rdi, r13
    rdi = v19152;

    // 0x1416ab701: mov rax, qword ptr [rbp - 0x120]
    rax = v14607;

    // 0x1416ab70c: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3284;

    // 0x1416ab71a: mov rax, qword ptr [rbp - 0xf0]
    rax = v3253;

    // 0x1416ab72b: mov rcx, rax
    rcx = v19279;

    // 0x1416ab72e: mov r10, qword ptr [rbp - 0x30]
    r10 = v16331;

    // 0x1416ab732: or rcx, r10
    rcx = v19297;

    // 0x1416ab735: mov r15, qword ptr [rbp - 0x60]
    r15 = v15567;

    // 0x1416ab739: or rcx, r15
    rcx = v19301;

    // 0x1416ab74d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5053;

    // 0x1416ab758: mov rdi, qword ptr [rbp - 0x438]
    rdi = v3471;

    // 0x1416ab75f: lea rsi, [rdx + rdi]
    rsi = t88;

    // 0x1416ab763: imul rcx, rsi
    rcx = v19334;

    // 0x1416ab771: imul rsi, rdi
    rsi = t89;

    // 0x1416ab775: add rsi, rdx
    rsi = t90;

    // 0x1416ab786: add rdx, rcx
    rdx = t91;

    // 0x1416ab789: sub rsi, rcx
    rsi = t92;

    // 0x1416ab78c: mov rax, qword ptr [rbp - 0x78]
    rax = v17197;

    // 0x1416ab794: add rsi, rdx
    rsi = v19360;

    // 0x1416ab79b: pshufd xmm8, xmm7, 0xee
    zmm8 = 0x0;

    // 0x1416ab7a6: mov rdi, qword ptr [rbp - 0x238]
    rdi = v3497;

    // 0x1416ab7b5: mov rsi, qword ptr [rbp - 0x240]
    rsi = v3484;

    // 0x1416ab7bf: imul rsi, r13
    rsi = v19419;

    // 0x1416ab7c3: imul rdi, r13
    rdi = v19407;

    // 0x1416ab7e5: mov rdx, qword ptr [rbp - 0x130]
    rdx = v14687;

    // 0x1416ab7f0: mov rcx, qword ptr [rbp - 0x248]
    rcx = v3510;

    // 0x1416ab7fa: mov r11, qword ptr [rbp - 0x70]
    r11 = v16935;

    // 0x1416ab7fe: or rbx, r11
    rbx = v19183;

    // 0x1416ab801: imul rcx, rbx
    rcx = v19498;

    // 0x1416ab816: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3523;

    // 0x1416ab827: imul rdx, rcx
    rdx = t93;

    // 0x1416ab82f: add rdx, rcx
    rdx = v19549;

    // 0x1416ab839: pshufd xmm7, xmm6, 0xee
    zmm7 = 0x0;

    // 0x1416ab843: mov rdi, qword ptr [rbp - 0x250]
    rdi = v3549;

    // 0x1416ab852: mov rsi, qword ptr [rbp - 0x258]
    rsi = v3536;

    // 0x1416ab85c: imul rsi, r13
    rsi = v19598;

    // 0x1416ab860: imul rdi, r13
    rdi = v19586;

    // 0x1416ab882: mov rdx, qword ptr [rbp - 0x138]
    rdx = v14767;

    // 0x1416ab88d: mov rcx, qword ptr [rbp - 0x260]
    rcx = v3562;

    // 0x1416ab894: mov rdx, qword ptr [rbp - 0x428]
    rdx = v5038;

    // 0x1416ab89b: sub rcx, rdx
    rcx = t94;

    // 0x1416ab89e: imul rcx, rbx
    rcx = v19679;

    // 0x1416ab8a2: add rcx, rdx
    rcx = t95;

    // 0x1416ab8b6: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2792;

    // 0x1416ab8d3: sub rdx, rcx
    rdx = v19714;

    // 0x1416ab8d6: add rcx, r9
    rcx = v19712;

    // 0x1416ab8dd: add rdx, rcx
    rdx = v19740;

    // 0x1416ab8f1: mov rsi, qword ptr [rbp - 0x268]
    rsi = v3575;

    // 0x1416ab900: mov rdi, qword ptr [rbp - 0x270]
    rdi = v3588;

    // 0x1416ab90a: imul rdi, r13
    rdi = v19789;

    // 0x1416ab90e: imul rsi, r13
    rsi = v19777;

    // 0x1416ab926: mov rcx, qword ptr [rbp - 0x278]
    rcx = v3601;

    // 0x1416ab92d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5215;

    // 0x1416ab934: sub rcx, rdi
    rcx = v19843;

    // 0x1416ab937: mov rdx, qword ptr [rbp - 0x280]
    rdx = v3614;

    // 0x1416ab93e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6420;

    // 0x1416ab942: sbb rdx, rsi
    rdx = v19855;

    // 0x1416ab94d: add rcx, rdi
    rcx = v19845;

    // 0x1416ab961: mov rcx, qword ptr [rbp - 0x150]
    rcx = v14968;

    // 0x1416ab968: mov rdx, qword ptr [rbp - 0x128]
    rdx = v15197;

    // 0x1416ab981: mov rdi, qword ptr [rbp - 0x288]
    rdi = v3640;

    // 0x1416ab990: mov rsi, qword ptr [rbp - 0x290]
    rsi = v3627;

    // 0x1416ab99a: imul rsi, r13
    rsi = v19948;

    // 0x1416ab99e: imul rdi, r13
    rdi = v19936;

    // 0x1416ab9b6: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3344;

    // 0x1416ab9bd: mov rsi, r8
    rsi = v20002;

    // 0x1416ab9c0: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3653;

    // 0x1416ab9e7: add rcx, rdi
    rcx = v20006;

    // 0x1416ab9f4: imul rsi, rdi
    rsi = t96;

    // 0x1416ab9f8: add rsi, rdx
    rsi = v20034;

    // 0x1416ab9ff: add rcx, rsi
    rcx = v20024;

    // 0x1416aba02: sub rdx, rsi
    rdx = v20020;

    // 0x1416aba05: mov rsi, rdx
    rsi = v20058;

    // 0x1416aba08: sub rsi, rdi
    rsi = t97;

    // 0x1416aba19: add rsi, rdi
    rsi = v20068;

    // 0x1416aba1c: mov r12, qword ptr [rbp - 0x68]
    r12 = v15823;

    // 0x1416aba20: imul rsi, r12
    rsi = v20082;

    // 0x1416aba24: add rcx, rsi
    rcx = t98;

    // 0x1416aba27: sub rdx, rsi
    rdx = t99;

    // 0x1416aba2a: mov rsi, rax
    rsi = v19376;

    // 0x1416aba2d: or rsi, r10
    rsi = v19299;

    // 0x1416aba30: mov r14, qword ptr [rbp - 0x10]
    r14 = v15977;

    // 0x1416aba34: or rsi, r14
    rsi = v20121;

    // 0x1416aba37: imul rsi, rdx
    rsi = v20104;

    // 0x1416aba3b: add rsi, rcx
    rsi = t100;

    // 0x1416aba62: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2854;

    // 0x1416aba69: sub rcx, rbx
    rcx = v20155;

    // 0x1416aba8b: sub r10, rcx
    r10 = v20175;

    // 0x1416aba8e: add r11, r10
    r11 = v20195;

    // 0x1416aba95: add rcx, r11
    rcx = v20211;

    // 0x1416aba98: sub rsi, rcx
    rsi = v20161;

    // 0x1416aba9b: sub rsi, rbx
    rsi = v20223;

    // 0x1416abaab: mov r9d, dword ptr [rbp - 0x148]
    r9 = t101;

    // 0x1416abac0: imul rdi, r9
    rdi = t102;

    // 0x1416abac4: add rdi, r10
    rdi = t103;

    // 0x1416abac7: mov r9, r10
    r9 = v20195;

    // 0x1416abaca: sub r9, r11
    r9 = v20268;

    // 0x1416abacd: sub rdi, rbx
    rdi = v20260;

    // 0x1416abad0: sub rdi, r11
    rdi = v20278;

    // 0x1416abad3: imul rdx, r12
    rdx = v20241;

    // 0x1416abada: mov r11, r14
    r11 = v20121;

    // 0x1416abadd: imul r11, r9
    r11 = v20298;

    // 0x1416abaef: add r10, r9
    r10 = v20298;

    // 0x1416abaf6: add rsi, r9
    rsi = v20298;

    // 0x1416abaf9: add rcx, rbx
    rcx = v20165;

    // 0x1416abafc: sub rdi, rdx
    rdi = t104;

    // 0x1416abaff: add rcx, rdx
    rcx = v20294;

    // 0x1416abb05: sub rdi, r11
    rdi = t105;

    // 0x1416abb0e: mov rax, qword ptr [rbp - 0x30]
    rax = v16331;

    // 0x1416abb16: sub rdi, r10
    rdi = v20370;

    // 0x1416abb19: sub rsi, r10
    rsi = v20378;

    // 0x1416abb1c: add rcx, r10
    rcx = v20386;

    // 0x1416abb1f: mov r8, qword ptr [rbp - 0x20]
    r8 = v16508;

    // 0x1416abb27: sub rsi, rdi
    rsi = v20408;

    // 0x1416abb2a: add rcx, rdi
    rcx = v20416;

    // 0x1416abb3a: mov r9, qword ptr [rbp - 0x70]
    r9 = v16935;

    // 0x1416abb42: add rdx, rsi
    rdx = v20458;

    // 0x1416abb4c: pshufd xmm3, xmm2, 0xee
    zmm3 = 0x0;

    // 0x1416abb51: mov rcx, qword ptr [rbp - 0x298]
    rcx = v3666;

    // 0x1416abb58: mov rdx, qword ptr [rbp - 0x18]
    rdx = v19917;

    // 0x1416abb5c: sub rcx, rdx
    rcx = v20483;

    // 0x1416abb5f: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v19508;

    // 0x1416abb66: imul rcx, r10
    rcx = v20487;

    // 0x1416abb6a: add rcx, rdx
    rcx = v20497;

    // 0x1416abb79: mov rdi, qword ptr [rbp - 0x2a0]
    rdi = v3692;

    // 0x1416abb88: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v3679;

    // 0x1416abb92: imul rsi, r13
    rsi = v20536;

    // 0x1416abb96: imul rdi, r13
    rdi = v20524;

    // 0x1416abbae: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3705;

    // 0x1416abbb5: mov rdx, qword ptr [rbp - 0x430]
    rdx = v5004;

    // 0x1416abbbc: sub rdx, rcx
    rdx = t106;

    // 0x1416abbcd: imul rsi, rcx
    rsi = t107;

    // 0x1416abbd1: add rcx, rdx
    rcx = v20590;

    // 0x1416abbd4: sub rsi, rdx
    rsi = v20608;

    // 0x1416abbdb: add rsi, rcx
    rsi = v20612;

    // 0x1416abbe5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v19279;

    // 0x1416abbec: or rdx, r12
    rdx = v20651;

    // 0x1416abbef: or rdx, rax
    rdx = v20653;

    // 0x1416abbf2: or rdx, qword ptr [rbp - 0x78]
    rdx = v20660;

    // 0x1416abbf6: or rdx, r15
    rdx = v20667;

    // 0x1416abc0d: imul rcx, rdx
    rcx = v20699;

    // 0x1416abc2d: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x1416abc37: mov rax, qword ptr [rbp - 0x2b0]
    rax = v3744;

    // 0x1416abc46: mov rsi, qword ptr [rbp - 0x2b8]
    rsi = v3731;

    // 0x1416abc57: imul rsi, r13
    rsi = v20748;

    // 0x1416abc5b: imul rax, r13
    rax = v20736;

    // 0x1416abc73: mov rax, qword ptr [rbp - 0x2c0]
    rax = v3757;

    // 0x1416abc7a: mov rdx, qword ptr [rbp - 0x440]
    rdx = v4987;

    // 0x1416abc81: sub rax, rdx
    rax = t108;

    // 0x1416abc84: imul rax, r10
    rax = v20817;

    // 0x1416abc88: add rax, rdx
    rax = t109;

    // 0x1416abc92: mov rax, qword ptr [rbp - 0x2c8]
    rax = v3770;

    // 0x1416abc99: mov rdx, qword ptr [rbp - 0x448]
    rdx = v5021;

    // 0x1416abca0: sub rax, rdx
    rax = t110;

    // 0x1416abca3: imul rax, r10
    rax = v20852;

    // 0x1416abca7: add rax, rdx
    rax = t111;

    // 0x1416abcc0: mov r15, qword ptr [rbp - 0x58]
    r15 = v15326;

    // 0x1416abcce: mov rcx, r15
    rcx = v20903;

    // 0x1416abcd5: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v3783;

    // 0x1416abcea: mov rax, rcx
    rax = v20925;

    // 0x1416abcfe: add rdx, r8
    rdx = v20940;

    // 0x1416abd01: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3796;

    // 0x1416abd10: add rdi, rdx
    rdi = v20944;

    // 0x1416abd13: add rax, r9
    rax = v20923;

    // 0x1416abd27: mov rdi, r8
    rdi = v20952;

    // 0x1416abd34: mov rax, rcx
    rax = v20925;

    // 0x1416abd4f: add rdx, r8
    rdx = v21032;

    // 0x1416abd56: add r15, rdx
    r15 = v21036;

    // 0x1416abd59: sub rax, r9
    rax = v21014;

    // 0x1416abd63: mov rax, r15
    rax = v21048;

    // 0x1416abd66: sbb rax, rdi
    rax = v21075;

    // 0x1416abd7a: or rdx, qword ptr [rbp - 0x168]
    rdx = 0xffffffffffffffff;

    // 0x1416abd81: mov rax, qword ptr [rbp - 0x3b0]
    rax = v12109;

    // 0x1416abd91: mov rcx, qword ptr [rbp - 0x3a8]
    rcx = v12292;

    // 0x1416abdac: mov rsi, rax
    rsi = v21145;

    // 0x1416abdaf: xor rsi, r8
    rsi = v21147;

    // 0x1416abdb6: mov rcx, rsi
    rcx = v21158;

    // 0x1416abdbd: mov rdi, rsi
    rdi = v21158;

    // 0x1416abdd4: mov r10, rax
    r10 = v21145;

    // 0x1416abdd7: xor r10, r9
    r10 = v21194;

    // 0x1416abdde: mov rcx, r10
    rcx = v21205;

    // 0x1416abde5: mov rsi, r10
    rsi = v21205;

    // 0x1416abe07: mov r9, rax
    r9 = v21145;

    // 0x1416abe0a: xor r9, r8
    r9 = v21256;

    // 0x1416abe11: mov rcx, r9
    rcx = v21267;

    // 0x1416abe18: mov r10, r9
    r10 = v21267;

    // 0x1416abe46: or rdi, rcx
    rdi = v21298;

    // 0x1416abe53: xor rax, r8
    rax = v21339;

    // 0x1416abe5a: mov rcx, rax
    rcx = v21348;

    // 0x1416abe61: mov r9, rax
    r9 = v21348;

    // 0x1416abe82: or rax, rdi
    rax = v21332;

    // 0x1416abe85: mov rax, qword ptr [rbp - 0x3e8]
    rax = v10657;

    // 0x1416abeb9: mov r10, rsi
    r10 = v21448;

    // 0x1416abebc: xor r10, r9
    r10 = v21450;

    // 0x1416abec3: mov rcx, r10
    rcx = v21461;

    // 0x1416abeca: mov r8, r10
    r8 = v21461;

    // 0x1416abede: mov r14, rsi
    r14 = v21448;

    // 0x1416abee1: xor r14, r11
    r14 = v21490;

    // 0x1416abee8: mov rcx, r14
    rcx = v21501;

    // 0x1416abeef: mov rdi, r14
    rdi = v21501;

    // 0x1416abf21: mov r10, rsi
    r10 = v21448;

    // 0x1416abf24: xor r10, r8
    r10 = v21568;

    // 0x1416abf2b: mov rcx, r10
    rcx = v21579;

    // 0x1416abf32: mov r11, r10
    r11 = v21579;

    // 0x1416abf53: or r8, r9
    r8 = v21561;

    // 0x1416abf60: xor rsi, r9
    rsi = v21642;

    // 0x1416abf67: mov rcx, rsi
    rcx = v21651;

    // 0x1416abf6e: mov r10, rsi
    r10 = v21651;

    // 0x1416abf93: or rcx, r8
    rcx = v21635;

    // 0x1416abf96: mov rcx, qword ptr [rbp - 0x3e0]
    rcx = v11384;

    // 0x1416abfce: mov r11, rsi
    r11 = v21773;

    // 0x1416abfd1: xor r11, r10
    r11 = v21775;

    // 0x1416abfd8: mov rcx, r11
    rcx = v21786;

    // 0x1416abfdf: mov r8, r11
    r8 = v21786;

    // 0x1416ac001: mov r10, rsi
    r10 = v21773;

    // 0x1416ac004: xor r10, rax
    r10 = v21836;

    // 0x1416ac00b: mov rcx, r10
    rcx = v21847;

    // 0x1416ac012: mov rdi, r10
    rdi = v21847;

    // 0x1416ac030: mov r11, rsi
    r11 = v21773;

    // 0x1416ac033: xor r11, rax
    r11 = v21894;

    // 0x1416ac03a: mov rcx, r11
    rcx = v21905;

    // 0x1416ac041: mov r10, r11
    r10 = v21905;

    // 0x1416ac055: xor r14, r8
    r14 = 0x0;

    // 0x1416ac06c: xor rsi, rax
    rsi = v21961;

    // 0x1416ac073: mov rcx, rsi
    rcx = v21970;

    // 0x1416ac07a: mov r8, rsi
    r8 = v21970;

    // 0x1416ac091: or rcx, r14
    rcx = v21936;

    // 0x1416ac0ad: or rax, rcx
    rax = v22008;

    // 0x1416ac0c2: mov rax, qword ptr [rbp - 0x410]
    rax = v9673;

    // 0x1416ac0d2: mov rcx, qword ptr [rbp - 0x408]
    rcx = v9844;

    // 0x1416ac0ed: mov r8, rsi
    r8 = v22122;

    // 0x1416ac0f0: xor r8, rax
    r8 = v22124;

    // 0x1416ac0f7: mov rcx, r8
    rcx = v22135;

    // 0x1416ac0fe: mov rdi, r8
    rdi = v22135;

    // 0x1416ac115: mov r11, rsi
    r11 = v22122;

    // 0x1416ac118: xor r11, r10
    r11 = v22171;

    // 0x1416ac11f: mov rcx, r11
    rcx = v22182;

    // 0x1416ac126: mov r8, r11
    r8 = v22182;

    // 0x1416ac148: mov r10, rsi
    r10 = v22122;

    // 0x1416ac14b: xor r10, rax
    r10 = v22233;

    // 0x1416ac152: mov rcx, r10
    rcx = v22244;

    // 0x1416ac159: mov r11, r10
    r11 = v22244;

    // 0x1416ac187: or rax, rcx
    rax = v22275;

    // 0x1416ac194: xor rsi, r8
    rsi = v22316;

    // 0x1416ac19b: mov rcx, rsi
    rcx = v22325;

    // 0x1416ac1a2: mov r10, rsi
    r10 = v22325;

    // 0x1416ac1c5: or rcx, rax
    rcx = v22309;

    // 0x1416ac1de: mov rbx, qword ptr [rbp - 0x480]
    rbx = v5682;

    // 0x1416ac1e5: mov r8, rbx
    r8 = v22408;

    // 0x1416ac1e8: xor r8, rax
    r8 = v22406;

    // 0x1416ac1ef: mov rcx, r8
    rcx = v22419;

    // 0x1416ac1f6: mov rdi, r8
    rdi = v22419;

    // 0x1416ac217: mov r8, rbx
    r8 = v22408;

    // 0x1416ac21a: xor r8, rax
    r8 = v22474;

    // 0x1416ac221: mov rcx, r8
    rcx = v22485;

    // 0x1416ac228: mov rsi, r8
    rsi = v22485;

    // 0x1416ac246: mov r10, rbx
    r10 = v22408;

    // 0x1416ac249: xor r10, rax
    r10 = v22532;

    // 0x1416ac250: mov rcx, r10
    rcx = v22543;

    // 0x1416ac257: mov r8, r10
    r8 = v22543;

    // 0x1416ac282: mov r10, rbx
    r10 = v22408;

    // 0x1416ac285: xor r10, rax
    r10 = v22599;

    // 0x1416ac28c: mov rcx, r10
    rcx = v22610;

    // 0x1416ac293: mov rdi, r10
    rdi = v22610;

    // 0x1416ac2aa: or rcx, r11
    rcx = v22574;

    // 0x1416ac2c6: or rax, rcx
    rax = v22648;

    // 0x1416ac2dd: mov r11, qword ptr [rbp - 0x418]
    r11 = v10517;

    // 0x1416ac2e4: mov r8, r11
    r8 = v22715;

    // 0x1416ac2e7: xor r8, rax
    r8 = v22713;

    // 0x1416ac2ee: mov rcx, r8
    rcx = v22726;

    // 0x1416ac2f5: mov rsi, r8
    rsi = v22726;

    // 0x1416ac313: mov rdi, r11
    rdi = v22715;

    // 0x1416ac316: xor rdi, rax
    rdi = v22773;

    // 0x1416ac31d: mov rcx, rdi
    rcx = v22784;

    // 0x1416ac324: mov r8, rdi
    r8 = v22784;

    // 0x1416ac34f: mov r8, r11
    r8 = v22715;

    // 0x1416ac352: xor r8, rax
    r8 = v22840;

    // 0x1416ac359: mov rcx, r8
    rcx = v22851;

    // 0x1416ac360: mov r10, r8
    r10 = v22851;

    // 0x1416ac38b: mov r10, r11
    r10 = v22715;

    // 0x1416ac38e: xor r10, r8
    r10 = v22907;

    // 0x1416ac395: mov rcx, r10
    rcx = v22918;

    // 0x1416ac398: mov r11, r10
    r11 = v22918;

    // 0x1416ac3a6: or rax, rdi
    rax = v22833;

    // 0x1416ac3c2: or rcx, rax
    rcx = v22947;

    // 0x1416ac3d3: and r9, rax
    r9 = v22997;

    // 0x1416ac3df: mov rax, qword ptr [rbp - 0x478]
    rax = v6580;

    // 0x1416ac40d: mov r8, rsi
    r8 = v23063;

    // 0x1416ac410: xor r8, rax
    r8 = v23065;

    // 0x1416ac417: mov rcx, r8
    rcx = v23076;

    // 0x1416ac41e: mov rdi, r8
    rdi = v23076;

    // 0x1416ac435: mov r11, rsi
    r11 = v23063;

    // 0x1416ac438: xor r11, r10
    r11 = v23112;

    // 0x1416ac43f: mov rcx, r11
    rcx = v23123;

    // 0x1416ac446: mov r8, r11
    r8 = v23123;

    // 0x1416ac468: mov r10, rsi
    r10 = v23063;

    // 0x1416ac46b: xor r10, rax
    r10 = v23174;

    // 0x1416ac472: mov rcx, r10
    rcx = v23185;

    // 0x1416ac479: mov r11, r10
    r11 = v23185;

    // 0x1416ac4a7: or rax, rcx
    rax = v23216;

    // 0x1416ac4b4: xor rsi, r8
    rsi = v23257;

    // 0x1416ac4bb: mov rcx, rsi
    rcx = v23266;

    // 0x1416ac4c2: mov r10, rsi
    r10 = v23266;

    // 0x1416ac4e6: or rcx, rax
    rcx = v23250;

    // 0x1416ac4f7: and r9, rax
    r9 = v23338;

    // 0x1416ac4fa: mov rax, qword ptr [rbp - 0x3f8]
    rax = v11761;

    // 0x1416ac50a: mov rcx, qword ptr [rbp - 0x3f0]
    rcx = v11945;

    // 0x1416ac51f: movzx esi, al
    rsi = 0x0;

    // 0x1416ac52c: mov r10, rsi
    r10 = v23402;

    // 0x1416ac52f: xor r10, rax
    r10 = v23404;

    // 0x1416ac536: mov rcx, r10
    rcx = v23415;

    // 0x1416ac53d: mov rdi, r10
    rdi = v23415;

    // 0x1416ac547: or r9, r8
    r9 = 0xffffffffffffffff;

    // 0x1416ac54d: imul rdi, rax
    rdi = 0x18ec947904769eed;

    // 0x1416ac55b: mov r8, rsi
    r8 = v23402;

    // 0x1416ac55e: xor r8, rax
    r8 = v23462;

    // 0x1416ac565: mov rcx, r8
    rcx = v23473;

    // 0x1416ac56c: mov r10, r8
    r10 = v23473;

    // 0x1416ac58a: xor r8, r10
    r8 = 0x0;

    // 0x1416ac597: mov r10, rsi
    r10 = v23402;

    // 0x1416ac59a: xor r10, rax
    r10 = v23529;

    // 0x1416ac5a1: mov rcx, r10
    rcx = v23540;

    // 0x1416ac5a4: shr rcx, 0x3c
    rcx = 0xb;

    // 0x1416ac5a8: mov r11, r10
    r11 = v23540;

    // 0x1416ac5b9: xor r11, rdi
    r11 = 0x4bf874f4bba66a86;

    // 0x1416ac5c6: xor rax, r11
    rax = 0x0;

    // 0x1416ac5c9: movabs r10, 0x19b239469545644f
    r10 = 0x19b239469545644f;

    // 0x14049d270: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x14049d275;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t112;
    *(uint8_t*)0x7fff001fee4e = t113;
    *(uint8_t*)0x7fff001fee4d = t114;
    *(uint8_t*)0x7fff001fee4c = t115;
    *(uint8_t*)0x7fff001fee4b = t116;
    *(uint8_t*)0x7fff001fee4a = t117;
    *(uint8_t*)0x7fff001fee49 = t118;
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
    *(uint8_t*)0x7fff001fee77 = t119;
    *(uint8_t*)0x7fff001fee76 = t120;
    *(uint8_t*)0x7fff001fee75 = t121;
    *(uint8_t*)0x7fff001fee74 = t122;
    *(uint8_t*)0x7fff001fee73 = t123;
    *(uint8_t*)0x7fff001fee72 = t124;
    *(uint8_t*)0x7fff001fee71 = t125;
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
    *(uint8_t*)0x7fff001fee97 = t126;
    *(uint8_t*)0x7fff001fee96 = t127;
    *(uint8_t*)0x7fff001fee95 = t128;
    *(uint8_t*)0x7fff001fee94 = t129;
    *(uint8_t*)0x7fff001fee93 = t130;
    *(uint8_t*)0x7fff001fee92 = t131;
    *(uint8_t*)0x7fff001fee91 = t132;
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
    *(uint8_t*)0x7fff001feecf = t133;
    *(uint8_t*)0x7fff001feece = t134;
    *(uint8_t*)0x7fff001feecd = t135;
    *(uint8_t*)0x7fff001feecc = t136;
    *(uint8_t*)0x7fff001feecb = t137;
    *(uint8_t*)0x7fff001feeca = t138;
    *(uint8_t*)0x7fff001feec9 = t139;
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
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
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
    *(uint8_t*)0x7fff001fef2f = t147;
    *(uint8_t*)0x7fff001fef2e = t148;
    *(uint8_t*)0x7fff001fef2d = t149;
    *(uint8_t*)0x7fff001fef2c = t150;
    *(uint8_t*)0x7fff001fef2b = t151;
    *(uint8_t*)0x7fff001fef2a = t152;
    *(uint8_t*)0x7fff001fef29 = t153;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t154;
    *(uint8_t*)0x7fff001fef3e = t155;
    *(uint8_t*)0x7fff001fef3d = t156;
    *(uint8_t*)0x7fff001fef3c = t157;
    *(uint8_t*)0x7fff001fef3b = t158;
    *(uint8_t*)0x7fff001fef3a = t159;
    *(uint8_t*)0x7fff001fef39 = t160;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t161;
    *(uint8_t*)0x7fff001fef46 = t162;
    *(uint8_t*)0x7fff001fef45 = t163;
    *(uint8_t*)0x7fff001fef44 = t164;
    *(uint8_t*)0x7fff001fef43 = t165;
    *(uint8_t*)0x7fff001fef42 = t166;
    *(uint8_t*)0x7fff001fef41 = t167;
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
    *(uint8_t*)0x7fff001fef67 = t168;
    *(uint8_t*)0x7fff001fef66 = t169;
    *(uint8_t*)0x7fff001fef65 = t170;
    *(uint8_t*)0x7fff001fef64 = t171;
    *(uint8_t*)0x7fff001fef63 = t172;
    *(uint8_t*)0x7fff001fef62 = t173;
    *(uint8_t*)0x7fff001fef61 = t174;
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
    *(uint8_t*)0x7fff001fef97 = t175;
    *(uint8_t*)0x7fff001fef96 = t176;
    *(uint8_t*)0x7fff001fef95 = t177;
    *(uint8_t*)0x7fff001fef94 = t178;
    *(uint8_t*)0x7fff001fef93 = t179;
    *(uint8_t*)0x7fff001fef92 = t180;
    *(uint8_t*)0x7fff001fef91 = t181;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t182;
    *(uint8_t*)0x7fff001fef9e = t183;
    *(uint8_t*)0x7fff001fef9d = t184;
    *(uint8_t*)0x7fff001fef9c = t185;
    *(uint8_t*)0x7fff001fef9b = t186;
    *(uint8_t*)0x7fff001fef9a = t187;
    *(uint8_t*)0x7fff001fef99 = t188;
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
    *(uint8_t*)0x7fff001fefb7 = t189;
    *(uint8_t*)0x7fff001fefb6 = t190;
    *(uint8_t*)0x7fff001fefb5 = t191;
    *(uint8_t*)0x7fff001fefb4 = t192;
    *(uint8_t*)0x7fff001fefb3 = t193;
    *(uint8_t*)0x7fff001fefb2 = t194;
    *(uint8_t*)0x7fff001fefb1 = t195;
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

    // 0x14049d27f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cb9d9b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x29;
    *(uint8_t*)0x7fff001fee46 = 0x75;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0x8f;
    *(uint8_t*)0x7fff001fee43 = 0xa2;
    *(uint8_t*)0x7fff001fee42 = 0x81;
    *(uint8_t*)0x7fff001fee41 = 0xd5;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cb9dac: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x2a;
    *(uint8_t*)0x7fff001fefde = 0x5a;
    *(uint8_t*)0x7fff001fefdd = 0xea;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x33;
    *(uint8_t*)0x7fff001fefda = 0x10;
    *(uint8_t*)0x7fff001fefd9 = 0xb6;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416a8624: push rbp
    *(uint8_t*)0x7fff001fee37 = t168;
    *(uint8_t*)0x7fff001fee36 = t169;
    *(uint8_t*)0x7fff001fee35 = t170;
    *(uint8_t*)0x7fff001fee34 = t171;
    *(uint8_t*)0x7fff001fee33 = t172;
    *(uint8_t*)0x7fff001fee32 = t173;
    *(uint8_t*)0x7fff001fee31 = t174;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416a8649: cmp r15, rax
    *(bytes<0>*)<sym> = 0x61941dd90724b689;

    // 0x1416a865d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5966321b6ed6517;

    // 0x1416a8670: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x61941dd90724b68a;

    // 0x1416a8676: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2841;

    // 0x1416a8682: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v2854;

    // 0x1416a8695: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5966321b6ed6518;

    // 0x1416a869e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x1416a86b9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2910;

    // 0x1416a874f: mov qword ptr [rbp - 0x190], r9
    *(uint64_t*)0x7fff001feca0 = v2978;

    // 0x1416a879e: mov qword ptr [rbp - 0x188], r14
    *(uint64_t*)0x7fff001feca8 = v3031;

    // 0x1416a87c1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7e2eafb84797f9b5;

    // 0x1416a87c8: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v3253;

    // 0x1416a87e6: mov qword ptr [rbp - 0x1a8], rdi
    *(uint64_t*)0x7fff001fec88 = v3284;

    // 0x1416a8801: mov qword ptr [rbp - 0x450], r8
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v3313;

    // 0x1416a8816: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3344;

    // 0x1416a884e: mov qword ptr [rbp - 0x4c0], rcx
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x1;
    *(uint8_t*)0x7fff001fe973 = 0x40;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x3d;
    *(uint64_t*)0x7fff001fe970 = v3374;

    // 0x1416a8859: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x29;
    *(uint8_t*)0x7fff001feafe = 0x75;
    *(uint8_t*)0x7fff001feafd = 0x5d;
    *(uint8_t*)0x7fff001feafc = 0x8f;
    *(uint8_t*)0x7fff001feafb = 0xa2;
    *(uint8_t*)0x7fff001feafa = 0x81;
    *(uint8_t*)0x7fff001feaf9 = 0xd5;
    *(uint64_t*)0x7fff001feaf8 = v3393;

    // 0x1416a8865: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t196;
    *(uint8_t*)0x7fff001fed66 = t197;
    *(uint8_t*)0x7fff001fed65 = t198;
    *(uint8_t*)0x7fff001fed64 = t199;
    *(uint8_t*)0x7fff001fed63 = t200;
    *(uint8_t*)0x7fff001fed62 = t201;
    *(uint8_t*)0x7fff001fed61 = t202;
    *(uint64_t*)0x7fff001fed60 = v3406;

    // 0x1416a8871: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v3419;

    // 0x1416a887d: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3432;

    // 0x1416a8889: mov qword ptr [rbp - 0x230], rcx
    *(uint64_t*)0x7fff001fec00 = v3445;

    // 0x1416a8895: mov qword ptr [rbp - 0x220], rcx
    *(uint64_t*)0x7fff001fec10 = v3458;

    // 0x1416a88a1: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = t203;
    *(uint8_t*)0x7fff001fe9fe = t204;
    *(uint8_t*)0x7fff001fe9fd = t205;
    *(uint8_t*)0x7fff001fe9fc = t206;
    *(uint8_t*)0x7fff001fe9fb = t207;
    *(uint8_t*)0x7fff001fe9fa = t208;
    *(uint8_t*)0x7fff001fe9f9 = t209;
    *(uint64_t*)0x7fff001fe9f8 = v3471;

    // 0x1416a88ad: mov qword ptr [rbp - 0x240], rcx
    *(uint64_t*)0x7fff001febf0 = v3484;

    // 0x1416a88b9: mov qword ptr [rbp - 0x238], rcx
    *(uint64_t*)0x7fff001febf8 = v3497;

    // 0x1416a88c5: mov qword ptr [rbp - 0x248], rcx
    *(uint64_t*)0x7fff001febe8 = v3510;

    // 0x1416a88d1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t210;
    *(uint8_t*)0x7fff001fed3e = t211;
    *(uint8_t*)0x7fff001fed3d = t212;
    *(uint8_t*)0x7fff001fed3c = t213;
    *(uint8_t*)0x7fff001fed3b = t214;
    *(uint8_t*)0x7fff001fed3a = t215;
    *(uint8_t*)0x7fff001fed39 = t216;
    *(uint64_t*)0x7fff001fed38 = v3523;

    // 0x1416a88dd: mov qword ptr [rbp - 0x258], rcx
    *(uint64_t*)0x7fff001febd8 = v3536;

    // 0x1416a88e9: mov qword ptr [rbp - 0x250], rcx
    *(uint64_t*)0x7fff001febe0 = v3549;

    // 0x1416a88f8: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t217;
    *(uint8_t*)0x7fff001febd6 = t218;
    *(uint8_t*)0x7fff001febd5 = t219;
    *(uint8_t*)0x7fff001febd4 = t220;
    *(uint8_t*)0x7fff001febd3 = t221;
    *(uint8_t*)0x7fff001febd2 = t222;
    *(uint8_t*)0x7fff001febd1 = t223;
    *(uint64_t*)0x7fff001febd0 = v3562;

    // 0x1416a8907: mov qword ptr [rbp - 0x268], rcx
    *(uint64_t*)0x7fff001febc8 = v3575;

    // 0x1416a8916: mov qword ptr [rbp - 0x270], rcx
    *(uint64_t*)0x7fff001febc0 = v3588;

    // 0x1416a8925: mov qword ptr [rbp - 0x278], rcx
    *(uint64_t*)0x7fff001febb8 = v3601;

    // 0x1416a8934: mov qword ptr [rbp - 0x280], rcx
    *(uint64_t*)0x7fff001febb0 = v3614;

    // 0x1416a8943: mov qword ptr [rbp - 0x290], rcx
    *(uint64_t*)0x7fff001feba0 = v3627;

    // 0x1416a8952: mov qword ptr [rbp - 0x288], rcx
    *(uint64_t*)0x7fff001feba8 = v3640;

    // 0x1416a8961: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t224;
    *(uint8_t*)0x7fff001fec7e = t225;
    *(uint8_t*)0x7fff001fec7d = t226;
    *(uint8_t*)0x7fff001fec7c = t227;
    *(uint8_t*)0x7fff001fec7b = t228;
    *(uint8_t*)0x7fff001fec7a = t229;
    *(uint8_t*)0x7fff001fec79 = t230;
    *(uint64_t*)0x7fff001fec78 = v3653;

    // 0x1416a8970: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = t231;
    *(uint8_t*)0x7fff001feb9e = t232;
    *(uint8_t*)0x7fff001feb9d = t233;
    *(uint8_t*)0x7fff001feb9c = t234;
    *(uint8_t*)0x7fff001feb9b = t235;
    *(uint8_t*)0x7fff001feb9a = t236;
    *(uint8_t*)0x7fff001feb99 = t237;
    *(uint64_t*)0x7fff001feb98 = v3666;

    // 0x1416a897f: mov qword ptr [rbp - 0x2a8], rcx
    *(uint64_t*)0x7fff001feb88 = v3679;

    // 0x1416a898e: mov qword ptr [rbp - 0x2a0], rcx
    *(uint64_t*)0x7fff001feb90 = v3692;

    // 0x1416a899d: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t238;
    *(uint8_t*)0x7fff001fec6e = t239;
    *(uint8_t*)0x7fff001fec6d = t240;
    *(uint8_t*)0x7fff001fec6c = t241;
    *(uint8_t*)0x7fff001fec6b = t242;
    *(uint8_t*)0x7fff001fec6a = t243;
    *(uint8_t*)0x7fff001fec69 = t244;
    *(uint64_t*)0x7fff001fec68 = v3705;

    // 0x1416a89ac: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v3718;

    // 0x1416a89bb: mov qword ptr [rbp - 0x2b8], rcx
    *(uint64_t*)0x7fff001feb78 = v3731;

    // 0x1416a89ca: mov qword ptr [rbp - 0x2b0], rcx
    *(uint64_t*)0x7fff001feb80 = v3744;

    // 0x1416a89d9: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t245;
    *(uint8_t*)0x7fff001feb76 = t246;
    *(uint8_t*)0x7fff001feb75 = t247;
    *(uint8_t*)0x7fff001feb74 = t248;
    *(uint8_t*)0x7fff001feb73 = t249;
    *(uint8_t*)0x7fff001feb72 = t250;
    *(uint8_t*)0x7fff001feb71 = t251;
    *(uint64_t*)0x7fff001feb70 = v3757;

    // 0x1416a89e8: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = t252;
    *(uint8_t*)0x7fff001feb6e = t253;
    *(uint8_t*)0x7fff001feb6d = t254;
    *(uint8_t*)0x7fff001feb6c = t255;
    *(uint8_t*)0x7fff001feb6b = t256;
    *(uint8_t*)0x7fff001feb6a = t257;
    *(uint8_t*)0x7fff001feb69 = t258;
    *(uint64_t*)0x7fff001feb68 = v3770;

    // 0x1416a89f7: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v3783;

    // 0x1416a8a06: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v3796;

    // 0x1416a8a15: mov qword ptr [rbp - 0x498], rcx
    *(uint8_t*)0x7fff001fe99f = t259;
    *(uint8_t*)0x7fff001fe99e = t260;
    *(uint8_t*)0x7fff001fe99d = t261;
    *(uint8_t*)0x7fff001fe99c = t262;
    *(uint8_t*)0x7fff001fe99b = t263;
    *(uint8_t*)0x7fff001fe99a = t264;
    *(uint8_t*)0x7fff001fe999 = t265;
    *(uint64_t*)0x7fff001fe998 = v3809;

    // 0x1416a8a24: mov qword ptr [rbp - 0x4a0], rcx
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v3822;

    // 0x1416a8a33: mov qword ptr [rbp - 0x4a8], rcx
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v3835;

    // 0x1416a8a42: mov qword ptr [rbp - 0x4b0], rcx
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v3848;

    // 0x1416a8a51: mov qword ptr [rbp - 0x4b8], rcx
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v3861;

    // 0x1416a8a69: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1416a8ab9: mov qword ptr [rdi + rbx], r8
    *(uint8_t*)0x7fff001feb07 = 0xe0;
    *(uint8_t*)0x7fff001feb06 = 0xea;
    *(uint8_t*)0x7fff001feb05 = 0x36;
    *(uint8_t*)0x7fff001feb04 = 0x78;
    *(uint8_t*)0x7fff001feb03 = 0xf;
    *(uint8_t*)0x7fff001feb02 = 0xaf;
    *(uint8_t*)0x7fff001feb01 = 0xf1;
    *(uint64_t*)0x7fff001feb00 = v3939;

    // 0x1416a8c1d: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1416a8c5d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4343;

    // 0x1416a8c98: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1416a8cb4: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4401;

    // 0x1416a8cc2: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4461;

    // 0x1416a8cc9: mov dword ptr [rbp - 0xc8], r14d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1416a8cd9: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a8d01: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4556;

    // 0x1416a8d0b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a8d1c: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4592;

    // 0x1416a8d26: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a8d62: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4667;

    // 0x1416a8d80: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v4697;

    // 0x1416a8dad: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4762;

    // 0x1416a8e89: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0xe0;
    *(uint8_t*)0x7fff001fe9f6 = 0xea;
    *(uint8_t*)0x7fff001fe9f5 = 0x36;
    *(uint8_t*)0x7fff001fe9f4 = 0x78;
    *(uint8_t*)0x7fff001fe9f3 = 0xf;
    *(uint8_t*)0x7fff001fe9f2 = 0xaf;
    *(uint8_t*)0x7fff001fe9f1 = 0xf1;
    *(uint64_t*)0x7fff001fe9f0 = v4987;

    // 0x1416a8e98: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = 0xe0;
    *(uint8_t*)0x7fff001fea06 = 0xea;
    *(uint8_t*)0x7fff001fea05 = 0x36;
    *(uint8_t*)0x7fff001fea04 = 0x78;
    *(uint8_t*)0x7fff001fea03 = 0xf;
    *(uint8_t*)0x7fff001fea02 = 0xaf;
    *(uint8_t*)0x7fff001fea01 = 0xf1;
    *(uint64_t*)0x7fff001fea00 = v5004;

    // 0x1416a8ea7: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = 0xe0;
    *(uint8_t*)0x7fff001fe9ee = 0xea;
    *(uint8_t*)0x7fff001fe9ed = 0x36;
    *(uint8_t*)0x7fff001fe9ec = 0x78;
    *(uint8_t*)0x7fff001fe9eb = 0xf;
    *(uint8_t*)0x7fff001fe9ea = 0xaf;
    *(uint8_t*)0x7fff001fe9e9 = 0xf1;
    *(uint64_t*)0x7fff001fe9e8 = v5021;

    // 0x1416a8eb6: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0xe0;
    *(uint8_t*)0x7fff001fea0e = 0xea;
    *(uint8_t*)0x7fff001fea0d = 0x36;
    *(uint8_t*)0x7fff001fea0c = 0x78;
    *(uint8_t*)0x7fff001fea0b = 0xf;
    *(uint8_t*)0x7fff001fea0a = 0xaf;
    *(uint8_t*)0x7fff001fea09 = 0xf1;
    *(uint64_t*)0x7fff001fea08 = v5038;

    // 0x1416a8ecb: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5053;

    // 0x1416a8ef2: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5087;

    // 0x1416a8f0b: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v5120;

    // 0x1416a8f22: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v5143;

    // 0x1416a8f2f: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5170;

    // 0x1416a8f4b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5197;

    // 0x1416a8f68: mov qword ptr [rbp - 0x2d0], r12
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x7f;
    *(uint8_t*)0x7fff001feb64 = 0xff;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x1f;
    *(uint8_t*)0x7fff001feb61 = 0xee;
    *(uint64_t*)0x7fff001feb60 = v2673;

    // 0x1416a8f76: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5250;

    // 0x1416a8f99: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5299;

    // 0x1416a8fa3: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v5215;

    // 0x1416a8fba: mov qword ptr [rbp - 0x210], rsi
    *(uint64_t*)0x7fff001fec20 = v5348;

    // 0x1416a8fc7: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v5272;

    // 0x1416a8fcf: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a8fd9: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9001: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5473;

    // 0x1416a9013: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint64_t*)0x7fff001fec18 = v5500;

    // 0x1416a901e: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a902f: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9035: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9047: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x3310b683;

    // 0x1416a907b: mov qword ptr [rbp - 0x480], rdx
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v5682;

    // 0x1416a90a5: mov dword ptr [rbp - 0x1f8], ecx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x1416a90ab: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a90b0: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a90c6: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v5799;

    // 0x1416a90f6: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9105: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a910b: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9127: mov dword ptr [rbp - 0x30c], eax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x1416a9174: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a917e: mov dword ptr [rbp - 0x318], esi
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x1416a9184: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9198: mov qword ptr [rbp - 0x490], r8
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v6139;

    // 0x1416a91cb: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a91d3: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a91db: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a91f5: mov dword ptr [rbp - 0x314], eax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x1416a924c: mov qword ptr [rbp - 0x208], rbx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6424;

    // 0x1416a9273: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6420;

    // 0x1416a927b: mov qword ptr [rbp - 0x200], rbx
    *(uint64_t*)0x7fff001fec30 = v6494;

    // 0x1416a928c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9297: mov dword ptr [rbp - 0x308], edi
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0x0;

    // 0x1416a929d: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a92b1: mov qword ptr [rbp - 0x478], rsi
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v6580;

    // 0x1416a92d7: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6637;

    // 0x1416a92e6: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6662;

    // 0x1416a92f4: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9301: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a930c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9329: mov dword ptr [rbp - 0x304], eax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0x0;

    // 0x1416a93a7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a93af: mov dword ptr [rbp - 0x2f8], ecx
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x1;
    *(uint32_t*)0x7fff001feb38 = 0x1;

    // 0x1416a93c2: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v6812;

    // 0x1416a93eb: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v6908;

    // 0x1416a93fe: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9406: mov dword ptr [rbp - 0x2fc], ecx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x1;
    *(uint32_t*)0x7fff001feb34 = 0x1;

    // 0x1416a9444: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a944f: mov dword ptr [rbp - 0x2f4], eax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x1;
    *(uint32_t*)0x7fff001feb3c = 0x1;

    // 0x1416a9471: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9479: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a94a7: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a94ba: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a94c2: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9512: mov qword ptr [rbp - 0x488], rax
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v7460;

    // 0x1416a9528: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v6452;

    // 0x1416a9534: mov dword ptr [rbp - 0x218], edi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x1416a953a: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9540: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9554: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v7570;

    // 0x1416a957e: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a958f: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9598: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a95b4: mov dword ptr [rbp - 0x310], eax
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x1416a95e1: mov dword ptr [rbp - 0x120], edx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1416a9610: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9619: mov dword ptr [rbp - 0x168], edi
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1416a961f: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9633: mov qword ptr [rbp - 0x3d8], r9
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v7938;

    // 0x1416a965f: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9670: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a967a: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a969b: mov dword ptr [rbp - 0x2e0], eax
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x1416a96d2: mov dword ptr [rbp - 0x208], edx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1416a96d8: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a96de: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a96fc: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v8261;

    // 0x1416a9718: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a972d: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9736: test r12b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a975c: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1416a97a1: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a97ab: mov qword ptr [rbp - 0x3a0], r8
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v8536;

    // 0x1416a97b2: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a97c6: mov qword ptr [rbp - 0x398], r9
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v8590;

    // 0x1416a97f8: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a97fe: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a980c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9827: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v8747;

    // 0x1416a9881: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a988b: mov qword ptr [rbp - 0x3d0], rdi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v8880;

    // 0x1416a9892: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a98a6: mov qword ptr [rbp - 0x3c8], r8
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v8934;

    // 0x1416a98de: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a98e5: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a98f0: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a990a: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v9108;

    // 0x1416a996f: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9979: mov qword ptr [rbp - 0x468], rdi
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v9247;

    // 0x1416a9980: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9994: mov qword ptr [rbp - 0x460], r8
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v9301;

    // 0x1416a99c3: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a99d1: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a99d9: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a99f3: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v9473;

    // 0x1416a9a5e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9a68: mov qword ptr [rbp - 0x420], rdi
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v9621;

    // 0x1416a9a6f: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9a81: mov qword ptr [rbp - 0x410], r8
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v9673;

    // 0x1416a9ab9: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9ac5: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9ad3: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9af0: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v9844;

    // 0x1416a9b43: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v9873;

    // 0x1416a9b73: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v9980;

    // 0x1416a9b86: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9b8f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v10032;

    // 0x1416a9bc2: and dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1416a9bd4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9bda: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1416a9c07: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9c10: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9c3a: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9c4b: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9c54: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9c7f: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1416a9cb5: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v10517;

    // 0x1416a9cdf: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1416a9cf2: mov dword ptr [rbp - 0x2f0], esi
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x1416a9cf8: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9cff: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9d16: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v10657;

    // 0x1416a9d43: mov dword ptr [rbp - 0x170], ecx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1416a9d5e: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9d64: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9d72: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9d99: mov dword ptr [rbp - 0x2ec], eax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x1416a9dec: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1416a9df2: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9df8: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9e0e: mov qword ptr [rbp - 0x470], r10
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v11042;

    // 0x1416a9e3f: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9e4b: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9e51: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9e73: mov dword ptr [rbp - 0x300], eax
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x1416a9ec0: mov dword ptr [rbp - 0x2e8], esi
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x1416a9ec6: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9ecd: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9edf: mov qword ptr [rbp - 0x3e0], r8
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v11384;

    // 0x1416a9f0e: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9f16: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9f21: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9f43: mov dword ptr [rbp - 0x2e4], eax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x1416a9f9e: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9faa: mov qword ptr [rbp - 0x400], r8
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v11709;

    // 0x1416a9fb1: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a9fc5: mov qword ptr [rbp - 0x3f8], r10
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v11761;

    // 0x1416a9ffc: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa00b: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa01a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa044: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v11945;

    // 0x1416aa08d: mov qword ptr [rbp - 0x3b8], rsi
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v12046;

    // 0x1416aa094: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa09b: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa0af: mov qword ptr [rbp - 0x3b0], r11
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v12109;

    // 0x1416aa0e5: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa0ea: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa0f5: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa120: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v12292;

    // 0x1416aa159: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa162: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v12384;

    // 0x1416aa169: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa189: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v12442;

    // 0x1416aa1b2: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa1be: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa1ca: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa1f6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v12609;

    // 0x1416aa250: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa25a: mov qword ptr [rbp - 0x388], r10
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v12739;

    // 0x1416aa261: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa283: mov qword ptr [rbp - 0x380], r8
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v12802;

    // 0x1416aa2a8: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa2af: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa2bd: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa2e5: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v12972;

    // 0x1416aa35d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa364: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x1416aa3a4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x52;
    *(uint8_t*)0x7fff001fed26 = 0x62;
    *(uint8_t*)0x7fff001fed25 = 0x6a;
    *(uint8_t*)0x7fff001fed24 = 0x17;
    *(uint8_t*)0x7fff001fed23 = 0x9d;
    *(uint8_t*)0x7fff001fed22 = 0x9e;
    *(uint8_t*)0x7fff001fed21 = 0xab;
    *(uint64_t*)0x7fff001fed20 = v13108;

    // 0x1416aa3b7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa3c0: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x1;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x1416aa3fe: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa408: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x1416aa451: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa45c: mov dword ptr [rbp - 0x2dc], ecx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x1;
    *(uint32_t*)0x7fff001feb54 = 0x1;

    // 0x1416aa47f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v13455;

    // 0x1416aa4ba: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xe9;
    *(uint64_t*)0x7fff001fed28 = v13514;

    // 0x1416aa4ea: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v13492;

    // 0x1416aa50c: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v13613;

    // 0x1416aa517: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v13632;

    // 0x1416aa51f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13647;

    // 0x1416aa533: mov dword ptr [rbp - 0x2d8], eax
    *(uint8_t*)0x7fff001feb5b = 0xf3;
    *(uint8_t*)0x7fff001feb5a = 0x51;
    *(uint8_t*)0x7fff001feb59 = 0xb9;
    *(uint8_t*)0x7fff001feb58 = 0x24;
    *(uint32_t*)0x7fff001feb58 = 0xf351b924;

    // 0x1416aa55c: cmp dword ptr [rbp - 0xc0], ecx
    *(bytes<0>*)<sym> = 0xf0500e8a;

    // 0x1416aa587: cmp dword ptr [rbp - 0xc8], edi
    *(bytes<0>*)<sym> = 0xf15c9880;

    // 0x1416aa590: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0xea36780;

    // 0x1416aa5d7: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v13852;

    // 0x1416aa5ed: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t266;
    *(uint8_t*)0x7fff001fed76 = t267;
    *(uint8_t*)0x7fff001fed75 = t268;
    *(uint8_t*)0x7fff001fed74 = t269;
    *(uint8_t*)0x7fff001fed73 = t270;
    *(uint8_t*)0x7fff001fed72 = t271;
    *(uint8_t*)0x7fff001fed71 = t272;
    *(uint64_t*)0x7fff001fed70 = v13917;

    // 0x1416aa5fa: mov edi, r8d
    *(bytes<0>*)<sym> = t273;

    // 0x1416aa5fd: shl edi, cl
    *(bytes<0>*)<sym> = t274;

    // 0x1416aa5ff: xor edi, r8d
    *(bytes<0>*)<sym> = t275;

    // 0x1416aa60d: shr ebx, cl
    *(bytes<0>*)<sym> = t276;

    // 0x1416aa61f: xor ebx, edi
    *(bytes<0>*)<sym> = t277;

    // 0x1416aa633: shl edi, cl
    *(bytes<0>*)<sym> = t278;

    // 0x1416aa63b: xor edi, ebx
    *(bytes<0>*)<sym> = t279;

    // 0x1416aa64a: imul edi, eax
    *(bytes<0>*)<sym> = t280;

    // 0x1416aa665: mov qword ptr [rbp - 0x368], rdi
    *(uint8_t*)0x7fff001feacf = t281;
    *(uint8_t*)0x7fff001feace = t282;
    *(uint8_t*)0x7fff001feacd = t283;
    *(uint8_t*)0x7fff001feacc = t284;
    *(uint8_t*)0x7fff001feacb = t285;
    *(uint8_t*)0x7fff001feaca = t286;
    *(uint8_t*)0x7fff001feac9 = t287;
    *(uint64_t*)0x7fff001feac8 = v14076;

    // 0x1416aa66c: shr esi, 0x10
    *(bytes<0>*)<sym> = t288;

    // 0x1416aa67f: and ecx, edi
    *(bytes<0>*)<sym> = t289;

    // 0x1416aa681: and eax, edi
    *(bytes<0>*)<sym> = t289;

    // 0x1416aa68b: mov qword ptr [rbp - 0x360], r9
    *(uint8_t*)0x7fff001fead7 = 0x1f;
    *(uint8_t*)0x7fff001fead6 = 0x16;
    *(uint8_t*)0x7fff001fead5 = 0x49;
    *(uint8_t*)0x7fff001fead4 = 0x86;
    *(uint8_t*)0x7fff001fead3 = 0xf0;
    *(uint8_t*)0x7fff001fead2 = 0x6f;
    *(uint8_t*)0x7fff001fead1 = 0xf7;
    *(uint64_t*)0x7fff001fead0 = v14170;

    // 0x1416aa6a4: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v14203;

    // 0x1416aa6b1: shr edi, 0x11
    *(bytes<0>*)<sym> = t290;

    // 0x1416aa6b4: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416aa6ba: cmp ecx, ebx
    *(bytes<0>*)<sym> = v14152;

    // 0x1416aa6c0: sub edi, esi
    *(bytes<0>*)<sym> = t291;

    // 0x1416aa6c2: shl edi, 0x11
    *(bytes<0>*)<sym> = t292;

    // 0x1416aa6c5: or edi, eax
    *(bytes<0>*)<sym> = t293;

    // 0x1416aa6cf: sub eax, edi
    *(bytes<0>*)<sym> = t294;

    // 0x1416aa6d1: add eax, 0xeacaba04
    *(bytes<0>*)<sym> = t295;

    // 0x1416aa6da: add eax, edi
    *(bytes<0>*)<sym> = t296;

    // 0x1416aa6dc: mov dword ptr [rbp - 0x2d4], eax
    *(uint8_t*)0x7fff001feb5f = t297;
    *(uint8_t*)0x7fff001feb5e = t298;
    *(uint8_t*)0x7fff001feb5d = t299;
    *(uint8_t*)0x7fff001feb5c = t300;
    *(uint32_t*)0x7fff001feb5c = v14323;

    // 0x1416aa753: mov qword ptr [rbp - 0x358], r8
    *(uint8_t*)0x7fff001feadf = 0x9e;
    *(uint8_t*)0x7fff001feade = 0x35;
    *(uint8_t*)0x7fff001feadd = 0xdb;
    *(uint8_t*)0x7fff001feadc = 0x9e;
    *(uint8_t*)0x7fff001feadb = 0xe4;
    *(uint8_t*)0x7fff001feada = 0x3d;
    *(uint8_t*)0x7fff001fead9 = 0x23;
    *(uint64_t*)0x7fff001fead8 = v14447;

    // 0x1416aa78f: mov qword ptr [rbp - 0x370], r8
    *(uint8_t*)0x7fff001feac7 = 0xda;
    *(uint8_t*)0x7fff001feac6 = 0x1b;
    *(uint8_t*)0x7fff001feac5 = 0xee;
    *(uint8_t*)0x7fff001feac4 = 0xbf;
    *(uint8_t*)0x7fff001feac3 = 0x7;
    *(uint8_t*)0x7fff001feac2 = 0x50;
    *(uint8_t*)0x7fff001feac1 = 0xc9;
    *(uint64_t*)0x7fff001feac0 = v14527;

    // 0x1416aa7cb: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0xa9;
    *(uint8_t*)0x7fff001fed16 = 0x86;
    *(uint8_t*)0x7fff001fed15 = 0x6;
    *(uint8_t*)0x7fff001fed14 = 0xe7;
    *(uint8_t*)0x7fff001fed13 = 0x64;
    *(uint8_t*)0x7fff001fed12 = 0x3a;
    *(uint8_t*)0x7fff001fed11 = 0x8b;
    *(uint64_t*)0x7fff001fed10 = v14607;

    // 0x1416aa807: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xc4;
    *(uint8_t*)0x7fff001fed06 = 0x7a;
    *(uint8_t*)0x7fff001fed05 = 0xd2;
    *(uint8_t*)0x7fff001fed04 = 0x55;
    *(uint8_t*)0x7fff001fed03 = 0x9e;
    *(uint8_t*)0x7fff001fed02 = 0x70;
    *(uint8_t*)0x7fff001fed01 = 0xcd;
    *(uint64_t*)0x7fff001fed00 = v14687;

    // 0x1416aa843: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xbe;
    *(uint8_t*)0x7fff001fecfd = 0xd;
    *(uint8_t*)0x7fff001fecfc = 0xc9;
    *(uint8_t*)0x7fff001fecfb = 0xb6;
    *(uint8_t*)0x7fff001fecfa = 0x65;
    *(uint8_t*)0x7fff001fecf9 = 0xba;
    *(uint64_t*)0x7fff001fecf8 = v14767;

    // 0x1416aa8d3: mov qword ptr [rbp - 0x350], r11
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x7f;
    *(uint8_t*)0x7fff001feae4 = 0xff;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x1f;
    *(uint8_t*)0x7fff001feae1 = 0xe9;
    *(uint64_t*)0x7fff001feae0 = v14927;

    // 0x1416aa8eb: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xe9;
    *(uint64_t*)0x7fff001fece0 = v14968;

    // 0x1416aa93f: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x83;
    *(uint8_t*)0x7fff001feca6 = 0x30;
    *(uint8_t*)0x7fff001feca5 = 0x12;
    *(uint8_t*)0x7fff001feca4 = 0xee;
    *(uint8_t*)0x7fff001feca3 = 0x1c;
    *(uint8_t*)0x7fff001feca2 = 0x57;
    *(uint8_t*)0x7fff001feca1 = 0xc3;
    *(uint64_t*)0x7fff001feca0 = v15058;

    // 0x1416aa9a9: mov qword ptr [rbp - 0x348], r15
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x1;
    *(uint64_t*)0x7fff001feae8 = v15182;

    // 0x1416aa9b5: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15197;

    // 0x1416aa9da: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2ddd94a7d17377e5;

    // 0x1416aaa24: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1f9952a163a47575;

    // 0x1416aaa2d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v15326;

    // 0x1416aaa71: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe77d0e238d6010cf;

    // 0x1416aaa7a: mov dword ptr [rbp - 0x158], ebx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1416aaaaf: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0xc2;
    *(uint8_t*)0x7fff001fecae = 0xa9;
    *(uint8_t*)0x7fff001fecad = 0x6;
    *(uint8_t*)0x7fff001fecac = 0x69;
    *(uint8_t*)0x7fff001fecab = 0xf9;
    *(uint8_t*)0x7fff001fecaa = 0xc;
    *(uint8_t*)0x7fff001feca9 = 0x67;
    *(uint64_t*)0x7fff001feca8 = v15487;

    // 0x1416aaafb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15567;

    // 0x1416aab9c: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x7b;
    *(uint8_t*)0x7fff001fed9e = 0x75;
    *(uint8_t*)0x7fff001fed9d = 0x6e;
    *(uint8_t*)0x7fff001fed9c = 0x26;
    *(uint8_t*)0x7fff001fed9b = 0x12;
    *(uint8_t*)0x7fff001fed9a = 0x9e;
    *(uint8_t*)0x7fff001fed99 = 0x25;
    *(uint64_t*)0x7fff001fed98 = v15770;

    // 0x1416aabb7: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v15631;

    // 0x1416aabc1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15823;

    // 0x1416aabcd: mov qword ptr [rbp - 0x340], r13
    *(uint8_t*)0x7fff001feaf7 = 0xe4;
    *(uint8_t*)0x7fff001feaf6 = 0x78;
    *(uint8_t*)0x7fff001feaf5 = 0x7f;
    *(uint8_t*)0x7fff001feaf4 = 0x13;
    *(uint8_t*)0x7fff001feaf3 = 0xa;
    *(uint8_t*)0x7fff001feaf2 = 0x99;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v15836;

    // 0x1416aac4a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15977;

    // 0x1416aac62: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd24525919ad47199;

    // 0x1416aaca9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x48511133d0f16c27;

    // 0x1416aacb0: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1416aaced: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xeec74a080e4eca11;

    // 0x1416aacf4: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1416aad4d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x4d;
    *(uint8_t*)0x7fff001feda6 = 0x79;
    *(uint8_t*)0x7fff001feda5 = 0xb7;
    *(uint8_t*)0x7fff001feda4 = 0x2;
    *(uint8_t*)0x7fff001feda3 = 0xa2;
    *(uint8_t*)0x7fff001feda2 = 0x26;
    *(uint8_t*)0x7fff001feda1 = 0x7;
    *(uint64_t*)0x7fff001feda0 = v16259;

    // 0x1416aad7d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16331;

    // 0x1416aae25: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16508;

    // 0x1416aae3d: cmp r15, rcx
    *(bytes<0>*)<sym> = t301;

    // 0x1416aae93: cmp r15, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x1416aaeb3: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t303;
    *(uint8_t*)0x7fff001fecee = t304;
    *(uint8_t*)0x7fff001feced = t305;
    *(uint8_t*)0x7fff001fecec = t306;
    *(uint8_t*)0x7fff001feceb = t307;
    *(uint8_t*)0x7fff001fecea = t308;
    *(uint8_t*)0x7fff001fece9 = t309;
    *(uint64_t*)0x7fff001fece8 = v16379;

    // 0x1416aaeea: mov dword ptr [rcx + r8], r13d
    *(uint8_t*)0x7fff001fe963 = t297;
    *(uint8_t*)0x7fff001fe962 = t298;
    *(uint8_t*)0x7fff001fe961 = t299;
    *(uint32_t*)0x7fff001fe960 = v14323;

    // 0x1416aaf02: cmp r14, rax
    *(bytes<0>*)<sym> = t310;

    // 0x1416aaf17: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0xf1;
    *(uint64_t*)0x7fff001fecf0 = v16751;

    // 0x1416aaf6d: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t311;
    *(uint8_t*)0x7fff001fed6e = t312;
    *(uint8_t*)0x7fff001fed6d = t313;
    *(uint8_t*)0x7fff001fed6c = t314;
    *(uint8_t*)0x7fff001fed6b = t315;
    *(uint8_t*)0x7fff001fed6a = t316;
    *(uint8_t*)0x7fff001fed69 = t317;
    *(uint64_t*)0x7fff001fed68 = v16844;

    // 0x1416aaf98: mov eax, r12d
    *(bytes<0>*)<sym> = t318;

    // 0x1416aafa1: movzx eax, al
    *(bytes<0>*)<sym> = t319;
    *(bytes<0>*)<sym> = t320;

    // 0x1416aafae: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16935;

    // 0x1416aafb5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xb9;
    *(uint8_t*)0x7fff001fedee = 0x57;
    *(uint8_t*)0x7fff001feded = 0x45;
    *(uint8_t*)0x7fff001fedec = 0x2a;
    *(uint8_t*)0x7fff001fedeb = 0xd5;
    *(uint8_t*)0x7fff001fedea = 0xac;
    *(uint8_t*)0x7fff001fede9 = 0xa;
    *(uint64_t*)0x7fff001fede8 = v16959;

    // 0x1416ab05d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17129;

    // 0x1416ab083: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17197;

    // 0x1416ab08e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t321;
    *(uint8_t*)0x7fff001fed76 = t322;
    *(uint8_t*)0x7fff001fed75 = t323;
    *(uint8_t*)0x7fff001fed74 = t324;
    *(uint8_t*)0x7fff001fed73 = t325;
    *(uint8_t*)0x7fff001fed72 = t326;
    *(uint8_t*)0x7fff001fed71 = t327;
    *(uint64_t*)0x7fff001fed70 = v17219;

    // 0x1416ab4f3: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint64_t*)0x7fff001fecc8 = v18569;

    // 0x1416ab56a: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v17548;

    // 0x1416ab618: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18917;

    // 0x1416ab642: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18977;

    // 0x1416ab658: mov ebx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x1416ab661: movzx r9d, bl
    *(bytes<0>*)<sym> = t329;
    *(bytes<0>*)<sym> = t330;

    // 0x1416ab66e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19038;

    // 0x1416ab675: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19056;

    // 0x1416ab68f: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0xd0;
    *(uint8_t*)0x7fff001fec96 = 0xa;
    *(uint8_t*)0x7fff001fec95 = 0x42;
    *(uint8_t*)0x7fff001fec94 = 0x19;
    *(uint8_t*)0x7fff001fec93 = 0x4f;
    *(uint8_t*)0x7fff001fec92 = 0x2a;
    *(uint8_t*)0x7fff001fec91 = 0x7c;
    *(uint64_t*)0x7fff001fec90 = v19108;

    // 0x1416ab699: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x2c;
    *(uint8_t*)0x7fff001fec9e = 0x25;
    *(uint8_t*)0x7fff001fec9d = 0x80;
    *(uint8_t*)0x7fff001fec9c = 0x1c;
    *(uint8_t*)0x7fff001fec9b = 0x66;
    *(uint8_t*)0x7fff001fec9a = 0xf4;
    *(uint8_t*)0x7fff001fec99 = 0x5a;
    *(uint64_t*)0x7fff001fec98 = v19127;

    // 0x1416ab6e6: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v19207;

    // 0x1416ab6f0: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v19226;

    // 0x1416ab724: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v19279;

    // 0x1416ab797: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t331;
    *(uint8_t*)0x7fff001fee0e = t332;
    *(uint8_t*)0x7fff001fee0d = t333;
    *(uint8_t*)0x7fff001fee0c = t334;
    *(uint8_t*)0x7fff001fee0b = t335;
    *(uint8_t*)0x7fff001fee0a = t336;
    *(uint8_t*)0x7fff001fee09 = t337;
    *(uint64_t*)0x7fff001fee08 = v19382;

    // 0x1416ab7ca: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v19435;

    // 0x1416ab7d4: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v19454;

    // 0x1416ab805: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v19508;

    // 0x1416ab80f: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x60;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x4;
    *(uint64_t*)0x7fff001febe8 = v19530;

    // 0x1416ab832: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t338;
    *(uint8_t*)0x7fff001fed5e = t339;
    *(uint8_t*)0x7fff001fed5d = t340;
    *(uint8_t*)0x7fff001fed5c = t341;
    *(uint8_t*)0x7fff001fed5b = t342;
    *(uint8_t*)0x7fff001fed5a = t343;
    *(uint8_t*)0x7fff001fed59 = t344;
    *(uint64_t*)0x7fff001fed58 = v19561;

    // 0x1416ab867: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v19614;

    // 0x1416ab871: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v19633;

    // 0x1416ab889: movups xmmword ptr [rcx + rdx], xmm3
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint8_t*)0x7fff001fe968 = 0x0;
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint128_t*)0x7fff001fe960 = 0x0;

    // 0x1416ab8a5: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t345;
    *(uint8_t*)0x7fff001febd6 = t346;
    *(uint8_t*)0x7fff001febd5 = t347;
    *(uint8_t*)0x7fff001febd4 = t348;
    *(uint8_t*)0x7fff001febd3 = t349;
    *(uint8_t*)0x7fff001febd2 = t350;
    *(uint8_t*)0x7fff001febd1 = t351;
    *(uint64_t*)0x7fff001febd0 = v19691;

    // 0x1416ab8e0: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v19752;

    // 0x1416ab915: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v19805;

    // 0x1416ab91f: mov qword ptr [rbp - 0x270], rdi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v19824;

    // 0x1416ab950: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v19875;

    // 0x1416ab95a: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v19894;

    // 0x1416ab973: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19917;

    // 0x1416ab9a5: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v19964;

    // 0x1416ab9af: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v19983;

    // 0x1416aba3e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t352;
    *(uint8_t*)0x7fff001fedfe = t353;
    *(uint8_t*)0x7fff001fedfd = t354;
    *(uint8_t*)0x7fff001fedfc = t355;
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint64_t*)0x7fff001fedf8 = v20134;

    // 0x1416abaab: mov r9d, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t359;

    // 0x1416abb45: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v20462;

    // 0x1416abb6d: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = t360;
    *(uint8_t*)0x7fff001feb9e = t361;
    *(uint8_t*)0x7fff001feb9d = t362;
    *(uint8_t*)0x7fff001feb9c = t363;
    *(uint8_t*)0x7fff001feb9b = t364;
    *(uint8_t*)0x7fff001feb9a = t365;
    *(uint8_t*)0x7fff001feb99 = t366;
    *(uint64_t*)0x7fff001feb98 = v20501;

    // 0x1416abb9d: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v20552;

    // 0x1416abba7: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v20571;

    // 0x1416abbde: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t367;
    *(uint8_t*)0x7fff001fed8e = t368;
    *(uint8_t*)0x7fff001fed8d = t369;
    *(uint8_t*)0x7fff001fed8c = t370;
    *(uint8_t*)0x7fff001fed8b = t371;
    *(uint8_t*)0x7fff001fed8a = t372;
    *(uint8_t*)0x7fff001fed89 = t373;
    *(uint64_t*)0x7fff001fed88 = v20632;

    // 0x1416abbfc: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v20681;

    // 0x1416abc26: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20715;

    // 0x1416abc50: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v19192;

    // 0x1416abc62: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v20775;

    // 0x1416abc6c: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v20794;

    // 0x1416abc8b: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t374;
    *(uint8_t*)0x7fff001feb76 = t375;
    *(uint8_t*)0x7fff001feb75 = t376;
    *(uint8_t*)0x7fff001feb74 = t377;
    *(uint8_t*)0x7fff001feb73 = t378;
    *(uint8_t*)0x7fff001feb72 = t379;
    *(uint8_t*)0x7fff001feb71 = t380;
    *(uint64_t*)0x7fff001feb70 = v20829;

    // 0x1416abcaa: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = t381;
    *(uint8_t*)0x7fff001feb6e = t382;
    *(uint8_t*)0x7fff001feb6d = t383;
    *(uint8_t*)0x7fff001feb6c = t384;
    *(uint8_t*)0x7fff001feb6b = t385;
    *(uint8_t*)0x7fff001feb6a = t386;
    *(uint8_t*)0x7fff001feb69 = t387;
    *(uint64_t*)0x7fff001feb68 = v20864;

    // 0x1416abcd1: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20903;

    // 0x1416abd16: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v20970;

    // 0x1416abd20: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v20989;

    // 0x1416abd3a: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v21014;

    // 0x1416abd5c: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v21056;

    // 0x1416abd69: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v21077;
```
