# Devirtualized pseudocode — chain driver_1403d7e37

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d7e37` |
| seed | `0xb53df886f4ae2130` |
| insns_emulated | `4000` |
| expected_insns | `3927` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140cf2eb2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3470 |
| raw mem_writes | 3518 |
| stmts after lifting | 6988 |
| constant-only writes before fold | 5364 |
| constant-only writes after fold  | 5364 |
| byte-stores coalesced | 371 |
| stmts killed by DCE | 4092 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fec08
   rip = 0x140cf2eb9
```

## CSE common sub-expressions

```
    t1 = (v3873 + v3863)
    t2 = (v3863 + v2051)
    t3 = (v4016 + v3997)
    t4 = (v6510 - v6495)
    t5 = (v6512 + 0x1f8e00e4ff74701)
    t6 = (v7555 * v7536)
    t7 = (v7566 * v7538)
    t8 = (v7562 + v7568)
    t9 = (v7487 + v7583)
   t10 = (v7583 - v7599)
   t11 = (v7614 + 0x1f8e00e4ff74701)
   t12 = -(v7672)
   t13 = (v7689 + 0x1f8e00e4ff74701)
   t14 = (v11484 - v11262)
   t15 = (v11545 + v11262)
   t16 = (v11634 + v11551)
   t17 = -(v11841)
   t18 = (v11894 * v11896)
   t19 = (v11902 * v11904)
   t20 = (v11906 + v11898)
   t21 = (v11896 * v11904)
   t22 = (v11922 - v11924)
   t23 = (v11926 + v11918)
   t24 = (v11910 + v11924)
   t25 = (v11954 - v11950)
   t26 = (v11942 + v11950)
   t27 = (v12028 + v11551)
   t28 = (v12139 + v3977)
   t29 = (v12149 + v12141)
   t30 = (v12197 * v12199)
   t31 = (v12213 * v12211)
   t32 = (v12215 + v12201)
   t33 = (v12207 * v12195)
   t34 = (v12231 * v12199)
   t35 = (v12199 * v12211)
   t36 = (v12233 + v7499)
   t37 = (v12241 + v12227)
   t38 = (v12249 + v12227)
   t39 = (v12277 - v12265)
   t40 = (v12279 + v12237)
   t41 = (v12219 + v12265)
   t42 = (v12269 - v12265)
   t43 = (v12299 + v12295)
   t44 = (v12307 - v12295)
   t45 = (v12935 - v12933)
   t46 = (v16189 + v16185)
   t47 = (v16251 - v16239)
   t48 = (v16272 + v16243)
   t49 = zext<?>(v16504)
   t50 = zext<?>(v16513)
   t51 = zext<?>(v16554)
   t52 = zext<?>(v16563)
   t53 = (v22828 - v22830)
   t54 = (v22830 + v22863)
   t55 = -(v22863)
   t56 = (v22832 - v22863)
   t57 = extract<63:56>(v2048)
   t58 = extract<55:48>(v2048)
   t59 = extract<47:40>(v2048)
   t60 = extract<39:32>(v2048)
   t61 = extract<31:24>(v2048)
   t62 = extract<23:16>(v2048)
   t63 = extract<15:8>(v2048)
   t64 = extract<63:56>(v2050)
   t65 = extract<55:48>(v2050)
   t66 = extract<47:40>(v2050)
   t67 = extract<39:32>(v2050)
   t68 = extract<31:24>(v2050)
   t69 = extract<23:16>(v2050)
   t70 = extract<15:8>(v2050)
   t71 = extract<63:56>(v2054)
   t72 = extract<55:48>(v2054)
   t73 = extract<47:40>(v2054)
   t74 = extract<39:32>(v2054)
   t75 = extract<31:24>(v2054)
   t76 = extract<23:16>(v2054)
   t77 = extract<15:8>(v2054)
   t78 = extract<63:56>(v2058)
   t79 = extract<55:48>(v2058)
   t80 = extract<47:40>(v2058)
   t81 = extract<39:32>(v2058)
   t82 = extract<31:24>(v2058)
   t83 = extract<23:16>(v2058)
   t84 = extract<15:8>(v2058)
   t85 = extract<63:56>(v2056)
   t86 = extract<55:48>(v2056)
   t87 = extract<47:40>(v2056)
   t88 = extract<39:32>(v2056)
   t89 = extract<31:24>(v2056)
   t90 = extract<23:16>(v2056)
   t91 = extract<15:8>(v2056)
   t92 = extract<63:56>(v2051)
   t93 = extract<55:48>(v2051)
   t94 = extract<47:40>(v2051)
   t95 = extract<39:32>(v2051)
   t96 = extract<31:24>(v2051)
   t97 = extract<23:16>(v2051)
   t98 = extract<15:8>(v2051)
   t99 = extract<63:56>(v2053)
  t100 = extract<55:48>(v2053)
  t101 = extract<47:40>(v2053)
  t102 = extract<39:32>(v2053)
  t103 = extract<31:24>(v2053)
  t104 = extract<23:16>(v2053)
  t105 = extract<15:8>(v2053)
  t106 = extract<63:56>(v2055)
  t107 = extract<55:48>(v2055)
  t108 = extract<47:40>(v2055)
  t109 = extract<39:32>(v2055)
  t110 = extract<31:24>(v2055)
  t111 = extract<23:16>(v2055)
  t112 = extract<15:8>(v2055)
  t113 = extract<63:56>(v2057)
  t114 = extract<55:48>(v2057)
  t115 = extract<47:40>(v2057)
  t116 = extract<39:32>(v2057)
  t117 = extract<31:24>(v2057)
  t118 = extract<23:16>(v2057)
  t119 = extract<15:8>(v2057)
  t120 = extract<63:56>(v2403)
  t121 = extract<55:48>(v2403)
  t122 = extract<47:40>(v2403)
  t123 = extract<39:32>(v2403)
  t124 = extract<31:24>(v2403)
  t125 = extract<23:16>(v2403)
  t126 = extract<15:8>(v2403)
  t127 = extract<63:56>(v2059)
  t128 = extract<55:48>(v2059)
  t129 = extract<47:40>(v2059)
  t130 = extract<39:32>(v2059)
  t131 = extract<31:24>(v2059)
  t132 = extract<23:16>(v2059)
  t133 = extract<15:8>(v2059)
  t134 = extract<63:56>(v2049)
  t135 = extract<55:48>(v2049)
  t136 = extract<47:40>(v2049)
  t137 = extract<39:32>(v2049)
  t138 = extract<31:24>(v2049)
  t139 = extract<23:16>(v2049)
  t140 = extract<15:8>(v2049)
  t141 = extract<63:56>(v3875)
  t142 = extract<55:48>(v3875)
  t143 = extract<47:40>(v3875)
  t144 = extract<39:32>(v3875)
  t145 = extract<31:24>(v3875)
  t146 = extract<23:16>(v3875)
  t147 = extract<15:8>(v3875)
  t148 = extract<63:56>(v3894)
  t149 = extract<55:48>(v3894)
  t150 = extract<47:40>(v3894)
  t151 = extract<39:32>(v3894)
  t152 = extract<31:24>(v3894)
  t153 = extract<23:16>(v3894)
  t154 = extract<15:8>(v3894)
  t155 = extract<63:56>(v3956)
  t156 = extract<55:48>(v3956)
  t157 = extract<47:40>(v3956)
  t158 = extract<39:32>(v3956)
  t159 = extract<31:24>(v3956)
  t160 = extract<23:16>(v3956)
  t161 = extract<15:8>(v3956)
  t162 = extract<63:56>(v4018)
  t163 = extract<55:48>(v4018)
  t164 = extract<47:40>(v4018)
  t165 = extract<39:32>(v4018)
  t166 = extract<31:24>(v4018)
  t167 = extract<23:16>(v4018)
  t168 = extract<15:8>(v4018)
  t169 = extract<63:56>(v4307)
  t170 = extract<55:48>(v4307)
  t171 = extract<47:40>(v4307)
  t172 = extract<39:32>(v4307)
  t173 = extract<31:24>(v4307)
  t174 = extract<23:16>(v4307)
  t175 = extract<15:8>(v4307)
  t176 = extract<63:56>(v4333)
  t177 = extract<55:48>(v4333)
  t178 = extract<47:40>(v4333)
  t179 = extract<39:32>(v4333)
  t180 = extract<31:24>(v4333)
  t181 = extract<23:16>(v4333)
  t182 = extract<15:8>(v4333)
  t183 = extract<63:56>(v4346)
  t184 = extract<55:48>(v4346)
  t185 = extract<47:40>(v4346)
  t186 = extract<39:32>(v4346)
  t187 = extract<31:24>(v4346)
  t188 = extract<23:16>(v4346)
  t189 = extract<15:8>(v4346)
  t190 = extract<63:56>(v4385)
  t191 = extract<55:48>(v4385)
  t192 = extract<47:40>(v4385)
  t193 = extract<39:32>(v4385)
  t194 = extract<31:24>(v4385)
  t195 = extract<23:16>(v4385)
  t196 = extract<15:8>(v4385)
  t197 = extract<63:56>(v4398)
  t198 = extract<55:48>(v4398)
  t199 = extract<47:40>(v4398)
  t200 = extract<39:32>(v4398)
  t201 = extract<31:24>(v4398)
  t202 = extract<23:16>(v4398)
  t203 = extract<15:8>(v4398)
  t204 = extract<63:56>(v4411)
  t205 = extract<55:48>(v4411)
  t206 = extract<47:40>(v4411)
  t207 = extract<39:32>(v4411)
  t208 = extract<31:24>(v4411)
  t209 = extract<23:16>(v4411)
  t210 = extract<15:8>(v4411)
  t211 = extract<63:56>(v6495)
  t212 = extract<55:48>(v6495)
  t213 = extract<47:40>(v6495)
  t214 = extract<39:32>(v6495)
  t215 = extract<31:24>(v6495)
  t216 = extract<23:16>(v6495)
  t217 = extract<15:8>(v6495)
  t218 = extract<63:56>(v6520)
  t219 = extract<55:48>(v6520)
  t220 = extract<47:40>(v6520)
  t221 = extract<39:32>(v6520)
  t222 = extract<31:24>(v6520)
  t223 = extract<23:16>(v6520)
  t224 = extract<15:8>(v6520)
  t225 = extract<63:56>(v7538)
  t226 = extract<55:48>(v7538)
  t227 = extract<47:40>(v7538)
  t228 = extract<39:32>(v7538)
  t229 = extract<31:24>(v7538)
  t230 = extract<23:16>(v7538)
  t231 = extract<15:8>(v7538)
  t232 = extract<63:56>(v7568)
  t233 = extract<55:48>(v7568)
  t234 = extract<47:40>(v7568)
  t235 = extract<39:32>(v7568)
  t236 = extract<31:24>(v7568)
  t237 = extract<23:16>(v7568)
  t238 = extract<15:8>(v7568)
  t239 = extract<63:56>(v7599)
  t240 = extract<55:48>(v7599)
  t241 = extract<47:40>(v7599)
  t242 = extract<39:32>(v7599)
  t243 = extract<31:24>(v7599)
  t244 = extract<23:16>(v7599)
  t245 = extract<15:8>(v7599)
  t246 = extract<63:56>(v7624)
  t247 = extract<55:48>(v7624)
  t248 = extract<47:40>(v7624)
  t249 = extract<39:32>(v7624)
  t250 = extract<31:24>(v7624)
  t251 = extract<23:16>(v7624)
  t252 = extract<15:8>(v7624)
  t253 = extract<63:56>(v7672)
  t254 = extract<55:48>(v7672)
  t255 = extract<47:40>(v7672)
  t256 = extract<39:32>(v7672)
  t257 = extract<31:24>(v7672)
  t258 = extract<23:16>(v7672)
  t259 = extract<15:8>(v7672)
  t260 = extract<63:56>(v7697)
  t261 = extract<55:48>(v7697)
  t262 = extract<47:40>(v7697)
  t263 = extract<39:32>(v7697)
  t264 = extract<31:24>(v7697)
  t265 = extract<23:16>(v7697)
  t266 = extract<15:8>(v7697)
  t267 = extract<63:56>(v11559)
  t268 = extract<55:48>(v11559)
  t269 = extract<47:40>(v11559)
  t270 = extract<39:32>(v11559)
  t271 = extract<31:24>(v11559)
  t272 = extract<23:16>(v11559)
  t273 = extract<15:8>(v11559)
  t274 = extract<63:56>(v11638)
  t275 = extract<55:48>(v11638)
  t276 = extract<47:40>(v11638)
  t277 = extract<39:32>(v11638)
  t278 = extract<31:24>(v11638)
  t279 = extract<23:16>(v11638)
  t280 = extract<15:8>(v11638)
  t281 = extract<63:56>(v11875)
  t282 = extract<55:48>(v11875)
  t283 = extract<47:40>(v11875)
  t284 = extract<39:32>(v11875)
  t285 = extract<31:24>(v11875)
  t286 = extract<23:16>(v11875)
  t287 = extract<15:8>(v11875)
  t288 = extract<63:56>(v11976)
  t289 = extract<55:48>(v11976)
  t290 = extract<47:40>(v11976)
  t291 = extract<39:32>(v11976)
  t292 = extract<31:24>(v11976)
  t293 = extract<23:16>(v11976)
  t294 = extract<15:8>(v11976)
  t295 = extract<63:56>(v12032)
  t296 = extract<55:48>(v12032)
  t297 = extract<47:40>(v12032)
  t298 = extract<39:32>(v12032)
  t299 = extract<31:24>(v12032)
  t300 = extract<23:16>(v12032)
  t301 = extract<15:8>(v12032)
  t302 = extract<63:56>(v12077)
  t303 = extract<55:48>(v12077)
  t304 = extract<47:40>(v12077)
  t305 = extract<39:32>(v12077)
  t306 = extract<31:24>(v12077)
  t307 = extract<23:16>(v12077)
  t308 = extract<15:8>(v12077)
  t309 = extract<63:56>(v12176)
  t310 = extract<55:48>(v12176)
  t311 = extract<47:40>(v12176)
  t312 = extract<39:32>(v12176)
  t313 = extract<31:24>(v12176)
  t314 = extract<23:16>(v12176)
  t315 = extract<15:8>(v12176)
  t316 = extract<63:56>(v12335)
  t317 = extract<55:48>(v12335)
  t318 = extract<47:40>(v12335)
  t319 = extract<39:32>(v12335)
  t320 = extract<31:24>(v12335)
  t321 = extract<23:16>(v12335)
  t322 = extract<15:8>(v12335)
  t323 = extract<63:56>(v12949)
  t324 = extract<55:48>(v12949)
  t325 = extract<47:40>(v12949)
  t326 = extract<39:32>(v12949)
  t327 = extract<31:24>(v12949)
  t328 = extract<23:16>(v12949)
  t329 = extract<15:8>(v12949)
  t330 = extract<63:56>(v16276)
  t331 = extract<55:48>(v16276)
  t332 = extract<47:40>(v16276)
  t333 = extract<39:32>(v16276)
  t334 = extract<31:24>(v16276)
  t335 = extract<23:16>(v16276)
  t336 = extract<15:8>(v16276)
  t337 = (extract<31:0>(v16502) - 0xf8c7a6b5)
  t338 = (v16504 - 0x61dc8dac)
  t339 = (0xf55312a0 - v16513)
  t340 = (0x5aa43461 + v16513)
  t341 = extract<63:56>(v16936)
  t342 = extract<55:48>(v16936)
  t343 = extract<47:40>(v16936)
  t344 = extract<39:32>(v16936)
  t345 = extract<31:24>(v16936)
  t346 = extract<23:16>(v16936)
  t347 = extract<15:8>(v16936)
  t348 = extract<63:56>(v16949)
  t349 = extract<55:48>(v16949)
  t350 = extract<47:40>(v16949)
  t351 = extract<39:32>(v16949)
  t352 = extract<31:24>(v16949)
  t353 = extract<23:16>(v16949)
  t354 = extract<15:8>(v16949)
  t355 = extract<63:56>(v16975)
  t356 = extract<55:48>(v16975)
  t357 = extract<47:40>(v16975)
  t358 = extract<39:32>(v16975)
  t359 = extract<31:24>(v16975)
  t360 = extract<23:16>(v16975)
  t361 = extract<15:8>(v16975)
  t362 = extract<63:56>(v16988)
  t363 = extract<55:48>(v16988)
  t364 = extract<47:40>(v16988)
  t365 = extract<39:32>(v16988)
  t366 = extract<31:24>(v16988)
  t367 = extract<23:16>(v16988)
  t368 = extract<15:8>(v16988)
  t369 = extract<63:56>(v17014)
  t370 = extract<55:48>(v17014)
  t371 = extract<47:40>(v17014)
  t372 = extract<39:32>(v17014)
  t373 = extract<31:24>(v17014)
  t374 = extract<23:16>(v17014)
  t375 = extract<15:8>(v17014)
  t376 = extract<63:56>(v17040)
  t377 = extract<55:48>(v17040)
  t378 = extract<47:40>(v17040)
  t379 = extract<39:32>(v17040)
  t380 = extract<31:24>(v17040)
  t381 = extract<23:16>(v17040)
  t382 = extract<15:8>(v17040)
  t383 = extract<63:56>(v17066)
  t384 = extract<55:48>(v17066)
  t385 = extract<47:40>(v17066)
  t386 = extract<39:32>(v17066)
  t387 = extract<31:24>(v17066)
  t388 = extract<23:16>(v17066)
  t389 = extract<15:8>(v17066)
  t390 = extract<63:56>(v17079)
  t391 = extract<55:48>(v17079)
  t392 = extract<47:40>(v17079)
  t393 = extract<39:32>(v17079)
  t394 = extract<31:24>(v17079)
  t395 = extract<23:16>(v17079)
  t396 = extract<15:8>(v17079)
  t397 = extract<63:56>(v17092)
  t398 = extract<55:48>(v17092)
  t399 = extract<47:40>(v17092)
  t400 = extract<39:32>(v17092)
  t401 = extract<31:24>(v17092)
  t402 = extract<23:16>(v17092)
  t403 = extract<15:8>(v17092)
  t404 = extract<63:56>(v17105)
  t405 = extract<55:48>(v17105)
  t406 = extract<47:40>(v17105)
  t407 = extract<39:32>(v17105)
  t408 = extract<31:24>(v17105)
  t409 = extract<23:16>(v17105)
  t410 = extract<15:8>(v17105)
  t411 = extract<31:24>(v16563)
  t412 = extract<23:16>(v16563)
  t413 = extract<15:8>(v16563)
  t414 = extract<7:0>(v16563)
  t415 = extract<63:56>(v18250)
  t416 = extract<55:48>(v18250)
  t417 = extract<47:40>(v18250)
  t418 = extract<39:32>(v18250)
  t419 = extract<31:24>(v18250)
  t420 = extract<23:16>(v18250)
  t421 = extract<15:8>(v18250)
  t422 = extract<63:56>(v18302)
  t423 = extract<55:48>(v18302)
  t424 = extract<47:40>(v18302)
  t425 = extract<39:32>(v18302)
  t426 = extract<31:24>(v18302)
  t427 = extract<23:16>(v18302)
  t428 = extract<15:8>(v18302)
  t429 = extract<63:56>(v18315)
  t430 = extract<55:48>(v18315)
  t431 = extract<47:40>(v18315)
  t432 = extract<39:32>(v18315)
  t433 = extract<31:24>(v18315)
  t434 = extract<23:16>(v18315)
  t435 = extract<15:8>(v18315)
  t436 = extract<63:56>(v22945)
  t437 = extract<55:48>(v22945)
  t438 = extract<47:40>(v22945)
  t439 = extract<39:32>(v22945)
  t440 = extract<31:24>(v22945)
  t441 = extract<23:16>(v22945)
  t442 = extract<15:8>(v22945)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aaa568: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417e50eb: mov rbp, rsp
    rbp = v2770;

    // 0x1417e50f5: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1417e50fd: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1417e5130: mov rdi, r15
    rdi = v2792;

    // 0x1417e5133: xor rdi, rsi
    rdi = v2826;

    // 0x1417e513a: mov rcx, rdi
    rcx = v2837;

    // 0x1417e5141: mov r8, rdi
    r8 = v2837;

    // 0x1417e514e: mov r10, r8
    r10 = v2866;

    // 0x1417e515b: mov r8, r15
    r8 = v2792;

    // 0x1417e515e: xor r8, rdi
    r8 = v2875;

    // 0x1417e5165: mov rcx, r8
    rcx = v2886;

    // 0x1417e516c: mov r9, r8
    r9 = v2886;

    // 0x1417e51a7: mov r8, r15
    r8 = v2792;

    // 0x1417e51aa: xor r8, rdi
    r8 = v2966;

    // 0x1417e51b1: mov rcx, r8
    rcx = v2977;

    // 0x1417e51b8: mov r9, r8
    r9 = v2977;

    // 0x1417e51ec: or rcx, rsi
    rcx = v2946;

    // 0x1417e51fd: mov r8, r15
    r8 = v2792;

    // 0x1417e5200: xor r8, rsi
    r8 = v3080;

    // 0x1417e5207: mov rcx, r8
    rcx = v3091;

    // 0x1417e520e: mov r9, r8
    r9 = v3091;

    // 0x1417e5251: imul r8, rcx
    r8 = v3157;

    // 0x1417e5255: mov rdi, rcx
    rdi = v3176;

    // 0x1417e5285: mov r9, rsi
    r9 = v3236;

    // 0x1417e5298: imul rdx, r9
    rdx = v3250;

    // 0x1417e52c1: imul rdx, rdi
    rdx = v3308;

    // 0x1417e52ce: imul rcx, r9
    rcx = v3322;

    // 0x1417e52f7: imul r10, rdi
    r10 = v3380;

    // 0x1417e5304: imul rcx, r9
    rcx = v3394;

    // 0x1417e5329: imul rbx, rdi
    rbx = v3441;

    // 0x1417e532d: mov r8, rdi
    r8 = v3187;

    // 0x1417e5339: imul rcx, r9
    rcx = v3457;

    // 0x1417e534d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1417e5359: mov rdx, r13
    rdx = v3155;

    // 0x1417e535c: mov r14, r13
    r14 = v3155;

    // 0x1417e5376: imul rdx, r8
    rdx = v3540;

    // 0x1417e537a: mov r13, rsi
    r13 = v3240;

    // 0x1417e5397: imul rcx, r9
    rcx = v3581;

    // 0x1417e53c3: imul rax, r8
    rax = v3658;

    // 0x1417e53c7: mov r12, r8
    r12 = v3447;

    // 0x1417e53da: imul rdi, r9
    rdi = v3685;

    // 0x1417e53f2: mov rsi, r15
    rsi = v2792;

    // 0x1417e53f5: mov r8, r15
    r8 = v2792;

    // 0x1417e53f8: xor r8, rdi
    r8 = v3724;

    // 0x1417e53ff: mov rcx, r8
    rcx = v3737;

    // 0x1417e5406: mov rax, r8
    rax = v3737;

    // 0x1417e5413: mov rdx, rax
    rdx = v3766;

    // 0x1417e5420: mov r9, r15
    r9 = v2792;

    // 0x1417e5423: xor r9, r8
    r9 = v3775;

    // 0x1417e542a: mov rcx, r9
    rcx = v3786;

    // 0x1417e5431: mov r13, r9
    r13 = v3786;

    // 0x1417e546b: mov rdi, qword ptr [rbp - 0x288]
    rdi = v2673;

    // 0x1417e5472: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x1417e5476: add rcx, rax
    rcx = t1;

    // 0x1417e5480: add rax, qword ptr [rdi + 0xe8]
    rax = t2;

    // 0x1417e54b3: mov rax, qword ptr [rdi + 0xf8]
    rax = v2053;

    // 0x1417e54ba: add rax, rcx
    rax = v3954;

    // 0x1417e54e9: mov rax, qword ptr [rdi + 0x120]
    rax = v2057;

    // 0x1417e54f0: add rax, rcx
    rax = t3;

    // 0x1417e5515: imul r11, r12
    r11 = v4056;

    // 0x1417e5519: mov r12, r14
    r12 = v3509;

    // 0x1417e551c: mov r8, rsi
    r8 = v3726;

    // 0x1417e551f: sub r12, rsi
    r12 = v4062;

    // 0x1417e5522: mov rax, rdx
    rax = v3815;

    // 0x1417e554b: mov r14, r8
    r14 = v4064;

    // 0x1417e554e: xor r14, r9
    r14 = v4109;

    // 0x1417e5555: mov rcx, r14
    rcx = v4120;

    // 0x1417e555c: mov r13, r14
    r13 = v4120;

    // 0x1417e559c: mov r14, r8
    r14 = v4064;

    // 0x1417e55a6: xor r14, rdx
    r14 = v4204;

    // 0x1417e55ad: mov rcx, r14
    rcx = v4226;

    // 0x1417e55b4: mov r13, r14
    r13 = v4226;

    // 0x1417e55da: mov rcx, qword ptr [rbp - 0x288]
    rcx = v2673;

    // 0x1417e55e1: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1417e55eb: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1417e5601: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x1417e560c: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x1417e5617: mov r9, qword ptr [rcx + 0xc0]
    r9 = v2390;

    // 0x1417e5633: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x1417e5641: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x1417e564f: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1417e5667: mov rax, qword ptr [rbp - 0x70]
    rax = v3270;

    // 0x1417e567f: mov rax, qword ptr [rbp - 0x68]
    rax = v3342;

    // 0x1417e56c7: imul r12, rdx
    r12 = v4066;

    // 0x1417e56ce: add r12, r8
    r12 = v4521;

    // 0x1417e56d4: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3238;

    // 0x1417e56eb: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x1417e5709: sub rdi, r12
    rdi = v4593;

    // 0x1417e570c: add r11, r12
    r11 = v4601;

    // 0x1417e5713: add r11, rdi
    r11 = v4617;

    // 0x1417e5737: mov r13, qword ptr [rbp - 0x10]
    r13 = v3511;

    // 0x1417e573f: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3447;

    // 0x1417e5746: imul r8, r12
    r8 = v4669;

    // 0x1417e574a: mov rax, qword ptr [rbp - 0x40]
    rax = v3554;

    // 0x1417e5755: imul rdi, rdx
    rdi = v4681;

    // 0x1417e5767: mov r14, qword ptr [rbp - 8]
    r14 = v3494;

    // 0x1417e578b: mov rax, rdx
    rax = v4699;

    // 0x1417e578e: mov r15, rdx
    r15 = v4699;

    // 0x1417e57b9: mov rax, qword ptr [rbp - 0xa0]
    rax = v3620;

    // 0x1417e57d6: mov rdx, r15
    rdx = v4734;

    // 0x1417e57f9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3705;

    // 0x1417e5837: mov r8, qword ptr [rbp - 0x70]
    r8 = v4570;

    // 0x1417e583f: add r11, rcx
    r11 = v4961;

    // 0x1417e5853: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x1417e589c: imul rcx, r12
    rcx = v5062;

    // 0x1417e58ad: imul rax, qword ptr [rbp - 0xa8]
    rax = v5076;

    // 0x1417e58d7: add r10, rax
    r10 = v5129;

    // 0x1417e58f0: mov rdx, r15
    rdx = v4734;

    // 0x1417e5909: mov r10, qword ptr [rbp - 0x88]
    r10 = v4736;

    // 0x1417e5929: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4825;

    // 0x1417e593b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4629;

    // 0x1417e5973: mov r14, rdx
    r14 = v5191;

    // 0x1417e598f: mov r11, r10
    r11 = v5218;

    // 0x1417e5992: mov rdx, rax
    rdx = v5364;

    // 0x1417e59a6: mov r10, rbx
    r10 = v5263;

    // 0x1417e59b9: mov rbx, rsi
    rbx = v5299;

    // 0x1417e59db: mov rdx, rax
    rdx = v5476;

    // 0x1417e5a06: mov rsi, rdi
    rsi = v5279;

    // 0x1417e5a09: xor rsi, rdx
    rsi = v5534;

    // 0x1417e5a10: mov rcx, rsi
    rcx = v5545;

    // 0x1417e5a17: mov r13, rsi
    r13 = v5545;

    // 0x1417e5a27: mov r14, r8
    r14 = v5582;

    // 0x1417e5a3b: mov rsi, rdi
    rsi = v5279;

    // 0x1417e5a3e: mov rdx, rdi
    rdx = v5279;

    // 0x1417e5a41: xor rsi, rax
    rsi = v5603;

    // 0x1417e5a48: mov rcx, rsi
    rcx = v5616;

    // 0x1417e5a4f: mov rdi, rsi
    rdi = v5616;

    // 0x1417e5a63: mov r10, rdx
    r10 = v5607;

    // 0x1417e5a66: mov r11, rdx
    r11 = v5607;

    // 0x1417e5a70: xor r10, r8
    r10 = v5645;

    // 0x1417e5a77: mov rcx, r10
    rcx = v5669;

    // 0x1417e5a7e: mov rdx, r10
    rdx = v5669;

    // 0x1417e5a85: shr rdx, cl
    rdx = v5684;

    // 0x1417e5aa0: mov r10, r11
    r10 = v5649;

    // 0x1417e5aa3: xor r10, r9
    r10 = v5720;

    // 0x1417e5aaa: mov rcx, r10
    rcx = v5731;

    // 0x1417e5ab1: mov rax, r10
    rax = v5731;

    // 0x1417e5ac5: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4064;

    // 0x1417e5acc: mov rsi, rbx
    rsi = v5762;

    // 0x1417e5acf: xor rsi, r8
    rsi = v5760;

    // 0x1417e5ad6: mov rcx, rsi
    rcx = v5773;

    // 0x1417e5add: mov r11, rsi
    r11 = v5773;

    // 0x1417e5aff: mov r8, rbx
    r8 = v5762;

    // 0x1417e5b02: xor r8, rsi
    r8 = v5824;

    // 0x1417e5b09: mov rcx, r8
    rcx = v5835;

    // 0x1417e5b10: mov r9, r8
    r9 = v5835;

    // 0x1417e5bdb: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4064;

    // 0x1417e5be2: mov rsi, rdi
    rsi = v6105;

    // 0x1417e5be5: xor rsi, rax
    rsi = v6103;

    // 0x1417e5bec: mov rcx, rsi
    rcx = v6116;

    // 0x1417e5bf3: mov r8, rsi
    r8 = v6116;

    // 0x1417e5c07: mov r14, qword ptr [rbp - 0x98]
    r14 = v4975;

    // 0x1417e5c0e: mov r13, qword ptr [rbp - 0x20]
    r13 = v5148;

    // 0x1417e5c1f: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x1417e5c54: mov rsi, rdi
    rsi = v6105;

    // 0x1417e5c57: xor rsi, rdx
    rsi = v6234;

    // 0x1417e5c5e: mov rcx, rsi
    rcx = v6245;

    // 0x1417e5c65: mov r8, rsi
    r8 = v6245;

    // 0x1417e5c79: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5104;

    // 0x1417e5cd1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3238;

    // 0x1417e5cef: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4499;

    // 0x1417e5cff: or rcx, rdx
    rcx = v6383;

    // 0x1417e5d1c: or rax, rcx
    rax = v6430;

    // 0x1417e5d26: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4018;

    // 0x1417e5d2a: imul rcx, rax
    rcx = v6493;

    // 0x1417e5d32: mov rax, qword ptr [rbp - 0x38]
    rax = v3997;

    // 0x1417e5d36: sub rax, rcx
    rax = t4;

    // 0x1417e5d39: add rax, qword ptr [r12 + r13]
    rax = t5;

    // 0x1417e5d46: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5191;

    // 0x1417e5d5d: mov r14, qword ptr [rbp - 0x88]
    r14 = v4736;

    // 0x1417e5d68: mov rsi, rax
    rsi = v6573;

    // 0x1417e5d7c: mov r11, qword ptr [rbp - 0x18]
    r11 = v4825;

    // 0x1417e5d9d: mov r9, qword ptr [rbp - 0x70]
    r9 = v4570;

    // 0x1417e5dbb: mov r12, rax
    r12 = v6685;

    // 0x1417e5dec: mov r10, rbx
    r10 = v6541;

    // 0x1417e5e32: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2794;

    // 0x1417e5e39: mov rax, qword ptr [rbp - 0x10]
    rax = v3511;

    // 0x1417e5e60: mov r8, qword ptr [rbp - 8]
    r8 = v3494;

    // 0x1417e5e77: imul rdi, rax
    rdi = v6890;

    // 0x1417e5e82: mov rax, r9
    rax = v6651;

    // 0x1417e5e85: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v6957;

    // 0x1417e5e8d: mov r15, rcx
    r15 = v6971;

    // 0x1417e5eb6: mov rdi, rcx
    rdi = v7018;

    // 0x1417e5ef1: mov r11, qword ptr [rbp - 0x60]
    r11 = v4475;

    // 0x1417e5ef5: mov r10, r11
    r10 = v7088;

    // 0x1417e5ef8: xor r10, r9
    r10 = v7086;

    // 0x1417e5eff: mov rcx, r10
    rcx = v7099;

    // 0x1417e5f06: mov r14, r10
    r14 = v7099;

    // 0x1417e5f24: mov r9, r11
    r9 = v7088;

    // 0x1417e5f27: mov r8, r11
    r8 = v7088;

    // 0x1417e5f2a: xor r9, r10
    r9 = v7147;

    // 0x1417e5f31: mov rcx, r9
    rcx = v7160;

    // 0x1417e5f38: mov r11, r9
    r11 = v7160;

    // 0x1417e5f53: mov r15, r14
    r15 = v7143;

    // 0x1417e5f7b: mov r9, r8
    r9 = v7151;

    // 0x1417e5f7e: xor r9, rax
    r9 = v7250;

    // 0x1417e5f85: mov rcx, r9
    rcx = v7261;

    // 0x1417e5f8c: mov r14, r9
    r14 = v7261;

    // 0x1417e5fcc: xor r8, rax
    r8 = v7348;

    // 0x1417e5fd3: mov rcx, r8
    rcx = v7357;

    // 0x1417e5fda: mov r14, r8
    r14 = v7357;

    // 0x1417e600e: or rax, r11
    rax = v7441;

    // 0x1417e6011: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3447;

    // 0x1417e602f: mov rcx, qword ptr [rbp - 0x280]
    rcx = v4359;

    // 0x1417e6047: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5875;

    // 0x1417e604e: mov r15, r13
    r15 = v6334;

    // 0x1417e605b: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3238;

    // 0x1417e606c: mov r11, rax
    r11 = v7459;

    // 0x1417e606f: mov r8, qword ptr [rbp - 0x80]
    r8 = v4346;

    // 0x1417e6073: imul r11, r8
    r11 = v7536;

    // 0x1417e608b: imul rax, r8
    rax = t6;

    // 0x1417e6093: imul r8, r11
    r8 = t7;

    // 0x1417e609e: add rax, r8
    rax = t8;

    // 0x1417e60a1: add r9, rax
    r9 = t9;

    // 0x1417e60a4: imul r9, rcx
    r9 = v7591;

    // 0x1417e60af: sub rax, r9
    rax = t10;

    // 0x1417e60b2: mov r8, r15
    r8 = v7497;

    // 0x1417e60b5: add rax, qword ptr [rsi + r15]
    rax = t11;

    // 0x1417e60ca: mov rax, qword ptr [rbp - 0x250]
    rax = v4320;

    // 0x1417e60e0: mov r15, qword ptr [rbp - 0x98]
    r15 = v6475;

    // 0x1417e60e7: imul r15, qword ptr [rbp - 0x108]
    r15 = v3956;

    // 0x1417e60f6: mov rax, qword ptr [rbp - 0x30]
    rax = v3935;

    // 0x1417e60fa: sub rax, r15
    rax = t12;

    // 0x1417e60fd: add rax, qword ptr [rbx + r8]
    rax = t13;

    // 0x1417e6112: mov rax, qword ptr [rbp - 0x10]
    rax = v3511;

    // 0x1417e6116: mov rcx, rax
    rcx = v7725;

    // 0x1417e6147: imul r9, r14
    r9 = v7766;

    // 0x1417e615e: imul r8, qword ptr [rbp - 0x20]
    r8 = v7739;

    // 0x1417e6171: sub rcx, r10
    rcx = v7818;

    // 0x1417e6178: add rbx, r10
    rbx = v7838;

    // 0x1417e6180: add rbx, rcx
    rbx = v7846;

    // 0x1417e6183: mov rax, qword ptr [rbp - 0x110]
    rax = v4460;

    // 0x1417e618c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4445;

    // 0x1417e6196: mov r11, rsi
    r11 = v7870;

    // 0x1417e6216: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6971;

    // 0x1417e626c: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3238;

    // 0x1417e6297: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x1417e62ab: mov r10, qword ptr [rbp - 0x10]
    r10 = v3511;

    // 0x1417e62b3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3447;

    // 0x1417e62ba: imul r8, r14
    r8 = v8241;

    // 0x1417e62be: mov r15, qword ptr [rbp - 0x40]
    r15 = v3554;

    // 0x1417e62c8: mov r11, qword ptr [rbp - 8]
    r11 = v3494;

    // 0x1417e62d2: imul rdi, r13
    rdi = v8259;

    // 0x1417e62f3: mov rsi, r10
    rsi = v8239;

    // 0x1417e6323: imul r10, r14
    r10 = v8349;

    // 0x1417e633a: mov r12, qword ptr [rbp - 0x20]
    r12 = v6907;

    // 0x1417e633e: imul r9, r12
    r9 = v8322;

    // 0x1417e634f: sub rsi, r14
    rsi = v8409;

    // 0x1417e6355: add rbx, r14
    rbx = v8429;

    // 0x1417e6358: mov r11, qword ptr [rbp - 0x70]
    r11 = v4570;

    // 0x1417e6360: add rbx, rsi
    rbx = v8437;

    // 0x1417e6366: mov rax, qword ptr [rbp - 0x60]
    rax = v4475;

    // 0x1417e6437: mov r8, qword ptr [rbp - 0x48]
    r8 = v2794;

    // 0x1417e643e: mov rax, qword ptr [rbp - 0x10]
    rax = v3511;

    // 0x1417e6442: mov rcx, rax
    rcx = v8799;

    // 0x1417e6473: imul r8, qword ptr [rbp - 0xb0]
    r8 = v8840;

    // 0x1417e6481: mov rax, r9
    rax = v8846;

    // 0x1417e6491: imul rdi, r12
    rdi = v8813;

    // 0x1417e64a2: sub rcx, r9
    rcx = v8894;

    // 0x1417e64a9: add rax, r9
    rax = v8914;

    // 0x1417e64ac: mov r10, r11
    r10 = v8445;

    // 0x1417e64b3: add rax, rcx
    rax = v8922;

    // 0x1417e64bd: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4874;

    // 0x1417e64c6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4428;

    // 0x1417e64d3: mov r11, rcx
    r11 = v8959;

    // 0x1417e64e2: mov rax, rsi
    rax = v8955;

    // 0x1417e6571: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3238;

    // 0x1417e6594: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x1417e65b5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3511;

    // 0x1417e65c0: mov r8, rdi
    r8 = v9284;

    // 0x1417e65d0: imul rdi, qword ptr [rbp - 0x20]
    rdi = v9296;

    // 0x1417e65d5: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v9282;

    // 0x1417e65fe: sub rcx, rax
    rcx = v9354;

    // 0x1417e6605: add r9, rax
    r9 = v9374;

    // 0x1417e660c: add r9, rcx
    r9 = v9382;

    // 0x1417e6616: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4064;

    // 0x1417e6668: mov r9, qword ptr [rbp - 0x90]
    r9 = v5607;

    // 0x1417e6697: mov rdi, r8
    rdi = v9512;

    // 0x1417e66ea: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4064;

    // 0x1417e676f: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v8936;

    // 0x1417e67a2: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v8738;

    // 0x1417e67ac: mov r14, qword ptr [rbp - 8]
    r14 = v3494;

    // 0x1417e67b0: mov rax, r14
    rax = v10027;

    // 0x1417e67c7: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x1417e67e3: mov rax, qword ptr [rbp - 0x28]
    rax = v5191;

    // 0x1417e67f1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3238;

    // 0x1417e67fc: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3447;

    // 0x1417e6803: imul rcx, r12
    rcx = v10062;

    // 0x1417e681b: imul rcx, r15
    rcx = v10109;

    // 0x1417e681f: mov r10, rcx
    r10 = v10117;

    // 0x1417e6829: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4736;

    // 0x1417e6832: mov r11, rdx
    r11 = v10142;

    // 0x1417e6898: imul rcx, r12
    rcx = v10279;

    // 0x1417e689c: mov rax, qword ptr [rbp - 0x40]
    rax = v3554;

    // 0x1417e68a6: mov rsi, rax
    rsi = v10301;

    // 0x1417e68bc: imul rax, r15
    rax = v10313;

    // 0x1417e6908: mov r10, rcx
    r10 = v10406;

    // 0x1417e690b: imul rsi, r12
    rsi = v10396;

    // 0x1417e6919: mov r8, qword ptr [rbp - 0x60]
    r8 = v4475;

    // 0x1417e691d: xor r8, rax
    r8 = v10420;

    // 0x1417e6924: mov rcx, r8
    rcx = v10431;

    // 0x1417e692b: mov r9, r8
    r9 = v10431;

    // 0x1417e6968: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v7328;

    // 0x1417e698c: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4064;

    // 0x1417e6993: mov r9, rbx
    r9 = v10544;

    // 0x1417e6996: xor r9, r8
    r9 = v10542;

    // 0x1417e699d: mov rcx, r9
    rcx = v10555;

    // 0x1417e69a4: mov r10, r9
    r10 = v10555;

    // 0x1417e69b8: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v9394;

    // 0x1417e69c3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7428;

    // 0x1417e69e5: sub r10, rax
    r10 = v10626;

    // 0x1417e69f5: imul rsi, r12
    rsi = v10647;

    // 0x1417e69f9: add rsi, rax
    rsi = v10655;

    // 0x1417e6a06: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5607;

    // 0x1417e6a0d: xor rdi, rax
    rdi = v10667;

    // 0x1417e6a14: mov rcx, rdi
    rcx = v10678;

    // 0x1417e6a1b: mov rdx, rdi
    rdx = v10678;

    // 0x1417e6a47: imul r9, qword ptr [rbp - 0x120]
    r9 = v10738;

    // 0x1417e6a4f: mov rax, rdx
    rax = v10718;

    // 0x1417e6a6f: mov r8, rbx
    r8 = v10544;

    // 0x1417e6a72: xor r8, rax
    r8 = v10778;

    // 0x1417e6a79: mov rcx, r8
    rcx = v10789;

    // 0x1417e6a80: mov rdx, r8
    rdx = v10789;

    // 0x1417e6a9f: imul rdi, qword ptr [rbp - 0x2c8]
    rdi = v10770;

    // 0x1417e6aa7: mov rax, rdx
    rax = v10829;

    // 0x1417e6ac4: imul r15, qword ptr [rbp - 0x128]
    r15 = v10890;

    // 0x1417e6af4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7499;

    // 0x1417e6af8: mov r10, rdx
    r10 = v10943;

    // 0x1417e6b02: mov rcx, r10
    rcx = v10954;

    // 0x1417e6b09: mov r8, r10
    r8 = v10954;

    // 0x1417e6b20: mov r14, rdx
    r14 = v10943;

    // 0x1417e6b2a: mov rcx, r14
    rcx = v11001;

    // 0x1417e6b31: mov r13, r14
    r13 = v11001;

    // 0x1417e6b46: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4570;

    // 0x1417e6b79: mov r10, rdx
    r10 = v10943;

    // 0x1417e6b83: mov rcx, r10
    rcx = v11110;

    // 0x1417e6b8a: mov r14, r10
    r14 = v11110;

    // 0x1417e6bbe: mov rax, rdx
    rax = v10943;

    // 0x1417e6bc1: mov rdi, rdx
    rdi = v10943;

    // 0x1417e6bcb: mov rcx, rax
    rcx = v11196;

    // 0x1417e6bd2: mov r14, rax
    r14 = v11196;

    // 0x1417e6bf5: mov rax, qword ptr [rbp - 0x18]
    rax = v10232;

    // 0x1417e6c0a: mov r10, rdi
    r10 = v11187;

    // 0x1417e6c14: mov rcx, r10
    rcx = v11277;

    // 0x1417e6c1b: mov r11, r10
    r11 = v11277;

    // 0x1417e6c3b: mov rax, r11
    rax = v11331;

    // 0x1417e6c4b: sub rax, r12
    rax = v11375;

    // 0x1417e6c6c: add rsi, r12
    rsi = v11417;

    // 0x1417e6c80: add rax, rcx
    rax = v11435;

    // 0x1417e6c8a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3051;

    // 0x1417e6c8e: or rcx, qword ptr [rbp - 0x168]
    rcx = v3159;

    // 0x1417e6c95: mov rax, qword ptr [rbp - 0x268]
    rax = v2953;

    // 0x1417e6c9c: or rax, rcx
    rax = v11468;

    // 0x1417e6c9f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4307;

    // 0x1417e6cad: sub rcx, r14
    rcx = t14;

    // 0x1417e6cb0: mov r15, qword ptr [rbp - 0x120]
    r15 = v7516;

    // 0x1417e6cb7: mov rsi, r15
    rsi = v11505;

    // 0x1417e6cba: mov r9, qword ptr [rbp - 0x40]
    r9 = v11056;

    // 0x1417e6cbe: or rsi, r9
    rsi = v11507;

    // 0x1417e6cc1: or rax, rsi
    rax = v11511;

    // 0x1417e6cc4: mov rdi, rsi
    rdi = v11511;

    // 0x1417e6cc7: or rax, rdx
    rax = v11518;

    // 0x1417e6cca: mov rsi, rdx
    rsi = v11313;

    // 0x1417e6ccd: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v6430;

    // 0x1417e6cd7: imul rax, rcx
    rax = v11497;

    // 0x1417e6cec: add rax, r14
    rax = t15;

    // 0x1417e6d00: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3447;

    // 0x1417e6d07: or rcx, qword ptr [rbp - 0xc8]
    rcx = v11596;

    // 0x1417e6d0e: or rcx, rsi
    rcx = v11598;

    // 0x1417e6d11: mov rbx, rsi
    rbx = v11534;

    // 0x1417e6d1e: mov rax, qword ptr [rbp - 0x258]
    rax = v3875;

    // 0x1417e6d25: imul rax, rcx
    rax = v11632;

    // 0x1417e6d29: add rax, rdx
    rax = t16;

    // 0x1417e6d41: mov r8, qword ptr [rbp - 0x250]
    r8 = v4320;

    // 0x1417e6d4e: mov r11, qword ptr [rbp - 0x200]
    r11 = v6316;

    // 0x1417e6d60: mov r11, qword ptr [rbp - 0x220]
    r11 = v5953;

    // 0x1417e6d6a: or r11, qword ptr [rbp - 0xb8]
    r11 = v3206;

    // 0x1417e6d71: or r11, qword ptr [rbp - 0x218]
    r11 = v6088;

    // 0x1417e6d78: mov rdi, r11
    rdi = v11701;

    // 0x1417e6d7b: mov r11, qword ptr [rbp - 0x238]
    r11 = v6001;

    // 0x1417e6d82: or r11, qword ptr [rbp - 0x228]
    r11 = v6049;

    // 0x1417e6d89: or r11, rdi
    r11 = v11708;

    // 0x1417e6d8c: mov r14, r11
    r14 = v11719;

    // 0x1417e6d8f: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6412;

    // 0x1417e6d96: or r14, rdi
    r14 = v11728;

    // 0x1417e6d99: imul r14, r8
    r14 = v11661;

    // 0x1417e6dbc: mov rax, r9
    rax = v11509;

    // 0x1417e6dbf: or rax, rbx
    rax = v11612;

    // 0x1417e6dc6: mov r9, rax
    r9 = v11776;

    // 0x1417e6dc9: add r14, r8
    r14 = v11754;

    // 0x1417e6dda: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4064;

    // 0x1417e6de1: mov rax, qword ptr [rbp - 0x150]
    rax = v4333;

    // 0x1417e6de8: sub rax, rsi
    rax = v11817;

    // 0x1417e6df2: imul r11, rax
    r11 = v11819;

    // 0x1417e6df6: mov rax, qword ptr [rbp - 0xc0]
    rax = v8086;

    // 0x1417e6dfd: sub rax, rsi
    rax = v11845;

    // 0x1417e6e00: sub rax, r11
    rax = t17;

    // 0x1417e6e03: add r11, rsi
    r11 = v11841;

    // 0x1417e6e0a: add rax, r11
    rax = v11863;

    // 0x1417e6e1e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4346;

    // 0x1417e6e22: imul rsi, rdi
    rsi = t18;

    // 0x1417e6e26: mov rax, qword ptr [rbp - 0x118]
    rax = v7538;

    // 0x1417e6e37: imul rax, r8
    rax = t19;

    // 0x1417e6e3b: add rax, rsi
    rax = t20;

    // 0x1417e6e3e: imul rdi, r8
    rdi = t21;

    // 0x1417e6e42: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v7568;

    // 0x1417e6e49: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v7599;

    // 0x1417e6e50: sub rsi, r8
    rsi = t22;

    // 0x1417e6e53: add rsi, rdi
    rsi = t23;

    // 0x1417e6e56: add rax, r8
    rax = t24;

    // 0x1417e6e59: imul rsi, r10
    rsi = v11934;

    // 0x1417e6e5d: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v7624;

    // 0x1417e6e64: sub rdi, rsi
    rdi = t25;

    // 0x1417e6e67: add rax, rsi
    rax = t26;

    // 0x1417e6e6e: add rax, rdi
    rax = v11964;

    // 0x1417e6e82: mov rsi, qword ptr [rbp - 8]
    rsi = v3494;

    // 0x1417e6e8e: add rax, rsi
    rax = v11997;

    // 0x1417e6e98: mov rax, qword ptr [rbp - 0x260]
    rax = v3894;

    // 0x1417e6e9f: imul rax, rcx
    rax = v12026;

    // 0x1417e6ea3: add rax, rdx
    rax = t27;

    // 0x1417e6ebe: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7697;

    // 0x1417e6ec6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7672;

    // 0x1417e6ecd: add rdx, rax
    rdx = v12067;

    // 0x1417e6ed0: add rdx, rsi
    rdx = v12069;

    // 0x1417e6eda: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4372;

    // 0x1417e6ef5: imul rsi, rcx
    rsi = v12108;

    // 0x1417e6f07: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6495;

    // 0x1417e6f0b: add rcx, qword ptr [rbp - 0x160]
    rcx = t28;

    // 0x1417e6f1c: add rdx, rcx
    rdx = t29;

    // 0x1417e6f1f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6520;

    // 0x1417e6f2b: add rdx, rcx
    rdx = v12151;

    // 0x1417e6f43: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4398;

    // 0x1417e6f4a: imul rsi, r8
    rsi = t30;

    // 0x1417e6f4e: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v7459;

    // 0x1417e6f55: imul r11, r8
    r11 = v12199;

    // 0x1417e6f63: mov rcx, r11
    rcx = v12207;

    // 0x1417e6f66: imul rcx, rdi
    rcx = t31;

    // 0x1417e6f6a: add rcx, rsi
    rcx = t32;

    // 0x1417e6f6d: imul r11, rdx
    r11 = t33;

    // 0x1417e6f75: imul rsi, r8
    rsi = t34;

    // 0x1417e6f79: imul r8, rdi
    r8 = t35;

    // 0x1417e6f7d: add rax, rsi
    rax = v12233;

    // 0x1417e6f80: add rsi, qword ptr [rbp - 0x78]
    rsi = t36;

    // 0x1417e6f84: add rax, r11
    rax = t37;

    // 0x1417e6f87: imul rax, r15
    rax = v12257;

    // 0x1417e6f8b: add rsi, r11
    rsi = t38;

    // 0x1417e6f8e: mov rdx, r11
    rdx = v12227;

    // 0x1417e6f91: sub rdx, rax
    rdx = t39;

    // 0x1417e6f94: add rdx, r8
    rdx = t40;

    // 0x1417e6f97: imul rdx, r10
    rdx = v12287;

    // 0x1417e6f9b: add rcx, rax
    rcx = t41;

    // 0x1417e6f9e: sub rsi, rax
    rsi = t42;

    // 0x1417e6fa1: add rcx, rdx
    rcx = t43;

    // 0x1417e6fa4: sub rsi, rdx
    rsi = t44;

    // 0x1417e6fab: add rsi, rcx
    rsi = v12315;

    // 0x1417e6fb5: mov rax, qword ptr [rbp - 0xa0]
    rax = v4787;

    // 0x1417e6fbc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4445;

    // 0x1417e6fc3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4428;

    // 0x1417e6fcd: mov r9, rcx
    r9 = v12358;

    // 0x1417e6fd0: mov r13, qword ptr [rbp - 0x60]
    r13 = v4475;

    // 0x1417e6fd4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4874;

    // 0x1417e6fe9: mov rdi, rcx
    rdi = v12382;

    // 0x1417e7005: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9475;

    // 0x1417e7021: mov rax, qword ptr [rbp - 0x10]
    rax = v9493;

    // 0x1417e7029: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5607;

    // 0x1417e7033: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4460;

    // 0x1417e705a: mov rdx, r12
    rdx = v12368;

    // 0x1417e709b: mov r11, rcx
    r11 = v12697;

    // 0x1417e70e2: mov r15, rax
    r15 = v12890;

    // 0x1417e70ef: mov rax, qword ptr [rbp - 0xd0]
    rax = v4064;

    // 0x1417e70fa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11787;

    // 0x1417e7102: add rsi, rax
    rsi = v12902;

    // 0x1417e710c: mov rax, qword ptr [rbp - 0x2c0]
    rax = v4385;

    // 0x1417e7113: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6336;

    // 0x1417e711a: sub rsi, rax
    rsi = t45;

    // 0x1417e7121: add rsi, rax
    rsi = v12933;

    // 0x1417e712b: mov rcx, r13
    rcx = v12366;

    // 0x1417e713d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4787;

    // 0x1417e714a: mov rax, qword ptr [rbp - 0x30]
    rax = v12364;

    // 0x1417e715e: mov rax, qword ptr [rbp - 0x78]
    rax = v12559;

    // 0x1417e7173: mov rax, qword ptr [rbp - 0x18]
    rax = v12646;

    // 0x1417e7180: mov rax, qword ptr [rbp - 0x38]
    rax = v12713;

    // 0x1417e718d: mov rax, qword ptr [rbp - 0x10]
    rax = v12774;

    // 0x1417e71d4: mov r15, rcx
    r15 = v13258;

    // 0x1417e71de: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4428;

    // 0x1417e71f2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5607;

    // 0x1417e7203: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4874;

    // 0x1417e7215: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4445;

    // 0x1417e7239: mov rax, qword ptr [rbp - 0x110]
    rax = v4460;

    // 0x1417e7253: mov r15, rax
    r15 = v13423;

    // 0x1417e7256: mov r13, qword ptr [rbp - 0x58]
    r13 = v12382;

    // 0x1417e7264: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13010;

    // 0x1417e727c: mov rsi, rax
    rsi = v13494;

    // 0x1417e72a0: mov r12, qword ptr [rbp - 0x78]
    r12 = v13042;

    // 0x1417e72cc: mov r13, rsi
    r13 = v13602;

    // 0x1417e72e9: mov rdx, qword ptr [rbp - 0x168]
    rdx = v13302;

    // 0x1417e72f9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13466;

    // 0x1417e731d: mov r9, qword ptr [rbp - 8]
    r9 = v13552;

    // 0x1417e7338: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13078;

    // 0x1417e735d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4475;

    // 0x1417e7364: mov r8, r12
    r8 = v13542;

    // 0x1417e736b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v13340;

    // 0x1417e7375: mov rdx, qword ptr [rbp - 0x160]
    rdx = v13282;

    // 0x1417e737c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v13358;

    // 0x1417e7386: mov r12, r15
    r12 = v13425;

    // 0x1417e7393: mov r15, qword ptr [rbp - 0x28]
    r15 = v13625;

    // 0x1417e73b0: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v13824;

    // 0x1417e73d5: mov rbx, rsi
    rbx = v13939;

    // 0x1417e73de: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13110;

    // 0x1417e73fe: mov r8, r12
    r8 = v13879;

    // 0x1417e7401: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13466;

    // 0x1417e740a: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4874;

    // 0x1417e7415: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13078;

    // 0x1417e743c: mov r14, r9
    r14 = v14062;

    // 0x1417e7465: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13142;

    // 0x1417e748b: mov r9, qword ptr [rbp - 0x90]
    r9 = v5607;

    // 0x1417e7496: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13110;

    // 0x1417e74ae: mov r12, qword ptr [rbp - 0x150]
    r12 = v13494;

    // 0x1417e74c3: mov r13, qword ptr [rbp - 0x148]
    r13 = v13780;

    // 0x1417e74cd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v13824;

    // 0x1417e7525: mov rsi, qword ptr [rbp - 0x158]
    rsi = v13190;

    // 0x1417e7564: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4460;

    // 0x1417e756e: mov r12, qword ptr [rbp - 0x10]
    r12 = v13142;

    // 0x1417e7576: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14026;

    // 0x1417e757d: mov r10, qword ptr [rbp - 0x80]
    r10 = v14062;

    // 0x1417e7584: mov r15, qword ptr [rbp - 0x2d8]
    r15 = v14171;

    // 0x1417e7591: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v14297;

    // 0x1417e75db: mov r12, qword ptr [rbp - 0x190]
    r12 = v13208;

    // 0x1417e7603: mov rsi, qword ptr [rbp - 0x178]
    rsi = v9594;

    // 0x1417e760d: mov r8, qword ptr [rbp - 0x108]
    r8 = v9811;

    // 0x1417e7638: mov rcx, qword ptr [rbp - 0x158]
    rcx = v13190;

    // 0x1417e769f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13240;

    // 0x1417e76df: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v13579;

    // 0x1417e76ef: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v14080;

    // 0x1417e76f6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v13340;

    // 0x1417e770d: mov rcx, qword ptr [rbp - 0x160]
    rcx = v13282;

    // 0x1417e7714: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13466;

    // 0x1417e778c: mov r9, qword ptr [rbp - 0x2e8]
    r9 = v13918;

    // 0x1417e77ae: mov rcx, qword ptr [rbp - 0x148]
    rcx = v13780;

    // 0x1417e77f6: mov rcx, qword ptr [rbp - 0x168]
    rcx = v13302;

    // 0x1417e77fd: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14026;

    // 0x1417e7921: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v10341;

    // 0x1417e7928: mov r15, qword ptr [rbp - 0x1c8]
    r15 = v10460;

    // 0x1417e7977: or rcx, rsi
    rcx = v16156;

    // 0x1417e7996: mov rsi, qword ptr [rbp - 0x270]
    rsi = v4411;

    // 0x1417e799d: add rsi, rdx
    rsi = t46;

    // 0x1417e79a7: mov rcx, rsi
    rcx = v16191;

    // 0x1417e79aa: mov r15, qword ptr [rbp - 0xc8]
    r15 = v10597;

    // 0x1417e79b5: add rax, rcx
    rax = v16179;

    // 0x1417e79b8: sub rdx, rcx
    rdx = v16199;

    // 0x1417e79bb: sub rsi, rcx
    rsi = v16191;

    // 0x1417e79be: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v16223;

    // 0x1417e79c9: mov rcx, rsi
    rcx = v16231;

    // 0x1417e79cc: sub rcx, rdx
    rcx = t47;

    // 0x1417e79cf: mov r13, qword ptr [rbp - 0x170]
    r13 = v11534;

    // 0x1417e79d6: mov rdx, qword ptr [rbp - 0x198]
    rdx = v11578;

    // 0x1417e79dd: or rdx, r13
    rdx = v16263;

    // 0x1417e79e0: imul rcx, rdx
    rcx = v16253;

    // 0x1417e79e4: add rcx, rax
    rcx = t48;

    // 0x1417e79f8: mov r11, qword ptr [rbp - 0x278]
    r11 = v4294;

    // 0x1417e7a1e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3238;

    // 0x1417e7a60: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x1417e7a6b: mov r10, rdx
    r10 = v16331;

    // 0x1417e7aad: mov r10, qword ptr [rbp - 0x2c0]
    r10 = v4385;

    // 0x1417e7ab4: sub r10d, edx
    r10 = t49;

    // 0x1417e7ab7: sub r10d, edi
    r10 = t50;

    // 0x1417e7aba: mov r11, r10
    r11 = v16514;

    // 0x1417e7abd: mov r10, qword ptr [rbp - 0x180]
    r10 = v11262;

    // 0x1417e7acc: imul r11d, r12d
    r11 = t50;

    // 0x1417e7ad0: sub r10d, r11d
    r10 = t51;

    // 0x1417e7ad3: add edi, r11d
    rdi = t52;

    // 0x1417e7adf: add edi, r10d
    rdi = t52;

    // 0x1417e7b13: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4064;

    // 0x1417e7b1a: mov r11, r15
    r11 = v16671;

    // 0x1417e7b1d: xor r11, r9
    r11 = v16669;

    // 0x1417e7b24: mov rcx, r11
    rcx = v16682;

    // 0x1417e7b2b: mov r10, r11
    r10 = v16682;

    // 0x1417e7b43: xor r15, rbx
    r15 = v16715;

    // 0x1417e7b4a: mov rcx, r15
    rcx = v16724;

    // 0x1417e7b51: mov r14, r15
    r14 = v16724;

    // 0x1417e7b58: shr r14, cl
    r14 = v16739;

    // 0x1417e7b93: mov r10, rcx
    r10 = v16793;

    // 0x1417e7b99: mov rbx, qword ptr [rbp - 0x280]
    rbx = v4359;

    // 0x1417e7bae: mov r11, qword ptr [rbp - 0x180]
    r11 = v11262;

    // 0x1417e7bc9: mov rsi, r9
    rsi = v16824;

    // 0x1417e7bd0: mov r11, rbx
    r11 = v16820;

    // 0x1417e7bde: mov r12, qword ptr [rbp - 0x288]
    r12 = v2673;

    // 0x1417e7be5: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v11447;

    // 0x1417e7bf0: mov r9, qword ptr [rbp - 0x268]
    r9 = v11559;

    // 0x1417e7bfc: mov r9, qword ptr [rbp - 0x258]
    r9 = v11638;

    // 0x1417e7c08: mov r9, qword ptr [rbp - 0x238]
    r9 = v11789;

    // 0x1417e7c14: mov r9, qword ptr [rbp - 0xc0]
    r9 = v11875;

    // 0x1417e7c20: mov r9, qword ptr [rbp - 0x118]
    r9 = v11976;

    // 0x1417e7c2f: mov r9, qword ptr [rbp - 0x228]
    r9 = v12007;

    // 0x1417e7c3e: mov r9, qword ptr [rbp - 0x260]
    r9 = v12032;

    // 0x1417e7c4d: mov r9, qword ptr [rbp - 0x218]
    r9 = v12914;

    // 0x1417e7c5c: mov r9, qword ptr [rbp - 0x98]
    r9 = v12077;

    // 0x1417e7c6b: mov r9, qword ptr [rbp - 0x248]
    r9 = v12120;

    // 0x1417e7c7a: mov r9, qword ptr [rbp - 0x240]
    r9 = v12176;

    // 0x1417e7c89: mov r9, qword ptr [rbp - 0x130]
    r9 = v12949;

    // 0x1417e7c98: mov r9, qword ptr [rbp - 0x220]
    r9 = v12335;

    // 0x1417e7ca7: mov r9, qword ptr [rbp - 0x270]
    r9 = v16276;

    // 0x1417e7cfa: mov rcx, qword ptr [rbp - 0x278]
    rcx = v4294;

    // 0x1417e7d11: mov r8, rcx
    r8 = v17204;

    // 0x1417e7d60: mov rdi, qword ptr [rbp - 0x170]
    rdi = v11534;

    // 0x1417e7d9c: mov rax, qword ptr [rbp - 0xc8]
    rax = v10597;

    // 0x1417e7db1: add rcx, r8
    rcx = v17411;

    // 0x1417e7db4: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v17413;

    // 0x1417e7dd0: imul rdx, qword ptr [rbp - 0x120]
    rdx = v17439;

    // 0x1417e7de8: imul rsi, qword ptr [rbp - 0x2c8]
    rsi = v17461;

    // 0x1417e7e00: imul rdi, qword ptr [rbp - 0x128]
    rdi = v17483;

    // 0x1417e7e0b: mov r9, r8
    r9 = v17495;

    // 0x1417e7e20: add rax, rbx
    rax = v16820;

    // 0x1417e7e2f: add rax, r8
    rax = v17551;

    // 0x1417e7e4a: pop rbp
    rbp = v2057;

    // 0x1403ae5c0: mov eax, dword ptr [r12 + 0x198]
    rax = t52;

    // 0x1424e7413: mov rax, qword ptr [r12]
    rax = v16923;

    // 0x140cf1ace: mov rbp, rsp
    rbp = v17684;

    // 0x140cf1ad1: sub rsp, 0x228
    rsp = 0x7fff001fec08;

    // 0x140cf1ad8: mov rax, qword ptr [r12 + 0xa8]
    rax = v17001;

    // 0x140cf1aec: mov r13, qword ptr [r12 + 0x19c]
    r13 = v17645;

    // 0x140cf1b41: mov rcx, rdx
    rcx = v17794;

    // 0x140cf1b54: imul rdx, rsi
    rdx = v17825;

    // 0x140cf1b68: mov rsi, r11
    rsi = v17719;

    // 0x140cf1b72: mov rcx, rsi
    rcx = v17864;

    // 0x140cf1b79: mov rdi, rsi
    rdi = v17864;

    // 0x140cf1b8d: mov r9, r11
    r9 = v17719;

    // 0x140cf1b97: mov rcx, r9
    rcx = v17904;

    // 0x140cf1b9e: mov rax, r9
    rax = v17904;

    // 0x140cf1c03: mov r8, r11
    r8 = v17719;

    // 0x140cf1c14: mov rcx, r8
    rcx = v18049;

    // 0x140cf1c1b: mov r9, r8
    r9 = v18049;

    // 0x140cf1c71: mov rcx, r11
    rcx = v18164;

    // 0x140cf1c78: mov r9, r11
    r9 = v18164;

    // 0x140cf1ca1: mov rdi, qword ptr [r12]
    rdi = v17624;

    // 0x140cf1cac: mov rdi, qword ptr [r12 + 8]
    rdi = v16936;

    // 0x140cf1cb8: mov rdi, qword ptr [r12 + 0x48]
    rdi = v16962;

    // 0x140cf1cc4: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140cf1cd3: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v17027;

    // 0x140cf1ce2: mov rdi, qword ptr [r12 + 0x150]
    rdi = v17079;

    // 0x140cf1cf1: mov rdi, qword ptr [r12 + 0x170]
    rdi = v17105;

    // 0x140cf1d0a: mov rax, qword ptr [rdi + r14]
    rax = v6412;

    // 0x140cf1d3f: mov r8, rcx
    r8 = v18369;

    // 0x140cf1d66: sub rdx, rax
    rdx = v18418;

    // 0x140cf1d69: add rax, rsi
    rax = v17953;

    // 0x140cf1d6c: or r15, rdi
    r15 = v18403;

    // 0x140cf1d73: add rax, rdx
    rax = v18434;

    // 0x140cf1d94: mov r14, r13
    r14 = v17721;

    // 0x140cf1daf: mov r13, r10
    r13 = v18416;

    // 0x140cf1db5: sub rcx, rdx
    rcx = v18505;

    // 0x140cf1db8: add rdx, rax
    rdx = v18480;

    // 0x140cf1dbf: add rdx, rcx
    rdx = v18521;

    // 0x140cf1df4: mov rdi, r9
    rdi = v18376;

    // 0x140cf1dfb: mov r9, r8
    r9 = v18384;

    // 0x140cf1e01: sub rcx, rdx
    rcx = v18585;

    // 0x140cf1e04: add rdx, rax
    rdx = v18558;

    // 0x140cf1e0b: add rdx, rcx
    rdx = v18601;

    // 0x140cf1e41: sub rcx, rdx
    rcx = v18650;

    // 0x140cf1e44: add rdx, rax
    rdx = v18627;

    // 0x140cf1e4b: mov rbx, r15
    rbx = v18442;

    // 0x140cf1e4e: add rdx, rcx
    rdx = v18666;

    // 0x140cf1e87: sub rcx, rdx
    rcx = v18728;

    // 0x140cf1e8a: add rdx, rax
    rdx = v18705;

    // 0x140cf1e91: add rdx, rcx
    rdx = v18744;

    // 0x140cf1ec3: mov r11, rdi
    r11 = v18577;

    // 0x140cf1ecd: sub rcx, rdx
    rcx = v18806;

    // 0x140cf1ed0: add rdx, rax
    rdx = v18781;

    // 0x140cf1ed7: add rdx, rcx
    rdx = v18822;

    // 0x140cf1f0f: mov r15, qword ptr [rbp - 8]
    r15 = v17706;

    // 0x140cf1f19: mov rsi, rdx
    rsi = v18888;

    // 0x140cf1f45: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17794;

    // 0x140cf1f4c: sub rax, rcx
    rax = v18944;

    // 0x140cf1f53: add rcx, rsi
    rcx = v18896;

    // 0x140cf1f7c: mov rcx, r9
    rcx = v18583;

    // 0x140cf1f8a: mov r9, rdi
    r9 = v18942;

    // 0x140cf1f8d: sub rax, rdx
    rax = v19032;

    // 0x140cf1f93: add r8, rdx
    r8 = v19050;

    // 0x140cf1f9e: add r8, rax
    r8 = v19058;

    // 0x140cf1fc6: sub rax, rsi
    rax = v19114;

    // 0x140cf1fcc: add rdi, rsi
    rdi = v19130;

    // 0x140cf1fd3: add rdi, rax
    rdi = v19138;

    // 0x140cf1fd6: mov r11, r10
    r11 = v18623;

    // 0x140cf1fdc: mov r10, qword ptr [rbp - 0x90]
    r10 = v18543;

    // 0x140cf1ff1: mov r13, r10
    r13 = v19162;

    // 0x140cf20d7: mov r10, qword ptr [rbp - 0x78]
    r10 = v18928;

    // 0x140cf20e4: mov r8, qword ptr [rbp - 0x30]
    r8 = v17794;

    // 0x140cf20eb: sub rcx, rdx
    rcx = v19504;

    // 0x140cf20f2: add rax, rdx
    rax = v19520;

    // 0x140cf20fa: add rax, rcx
    rax = v19528;

    // 0x140cf2100: mov r11, r14
    r11 = v18478;

    // 0x140cf2116: mov rdi, qword ptr [rbp - 0x58]
    rdi = v18888;

    // 0x140cf2123: mov rsi, qword ptr [rbp - 0x50]
    rsi = v18690;

    // 0x140cf212d: mov rbx, rdi
    rbx = v19587;

    // 0x140cf21e0: mov r10, qword ptr [rbp - 0x38]
    r10 = v18583;

    // 0x140cf21eb: sub rcx, rdx
    rcx = v19887;

    // 0x140cf21ee: mov r11, qword ptr [rbp - 8]
    r11 = v17706;

    // 0x140cf21f5: add rax, rdx
    rax = v19905;

    // 0x140cf21f8: mov r14, qword ptr [rbp - 0x10]
    r14 = v18678;

    // 0x140cf2200: add rax, rcx
    rax = v19913;

    // 0x140cf2203: mov rsi, qword ptr [rbp - 0x70]
    rsi = v18766;

    // 0x140cf2209: mov rcx, qword ptr [rbp - 0x88]
    rcx = v18463;

    // 0x140cf2216: mov r8, rcx
    r8 = v19939;

    // 0x140cf2224: mov r12, rsi
    r12 = v19935;

    // 0x140cf22c0: mov rdi, qword ptr [rbp - 0x170]
    rdi = v18478;

    // 0x140cf22d7: mov r12, qword ptr [rbp - 0x78]
    r12 = v18928;

    // 0x140cf22e7: sub rax, rcx
    rax = v20228;

    // 0x140cf22f1: mov r13, r11
    r13 = v19903;

    // 0x140cf22f4: add rdx, rcx
    rdx = v20252;

    // 0x140cf22f7: add rdx, rax
    rdx = v20262;

    // 0x140cf22fe: mov r8, qword ptr [rbp - 0x18]
    r8 = v18844;

    // 0x140cf235d: mov r14, r9
    r14 = v20439;

    // 0x140cf236d: mov r8, r12
    r8 = v20224;

    // 0x140cf237d: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v17719;

    // 0x140cf2384: mov r11, rbx
    r11 = v20470;

    // 0x140cf238e: mov rcx, r11
    rcx = v20481;

    // 0x140cf2395: mov rsi, r11
    rsi = v20481;

    // 0x140cf23bd: mov r10, rbx
    r10 = v20470;

    // 0x140cf23c0: mov rdx, rbx
    rdx = v20470;

    // 0x140cf23ca: mov rcx, r10
    rcx = v20544;

    // 0x140cf23d1: mov r11, r10
    r11 = v20544;

    // 0x140cf240c: mov r8, rdx
    r8 = v20535;

    // 0x140cf2416: mov rcx, r8
    rcx = v20639;

    // 0x140cf241d: mov r10, r8
    r10 = v20639;

    // 0x140cf245a: mov r8, rdx
    r8 = v20535;

    // 0x140cf2464: mov rcx, r8
    rcx = v20741;

    // 0x140cf246b: mov r10, r8
    r10 = v20741;

    // 0x140cf249b: mov rsi, r13
    rsi = v20260;

    // 0x140cf249e: mov rcx, r13
    rcx = v20260;

    // 0x140cf24c4: mov r11, rax
    r11 = v20850;

    // 0x140cf24ce: add r13, r9
    r13 = v20840;

    // 0x140cf24de: mov r9, r12
    r9 = v20224;

    // 0x140cf24e1: mov rax, r12
    rax = v20224;

    // 0x140cf2501: mov r14, rdi
    r14 = v20205;

    // 0x140cf2519: add rax, r8
    rax = v20934;

    // 0x140cf2540: add rcx, r8
    rcx = v20985;

    // 0x140cf2543: mov rdi, qword ptr [rbp - 0x178]
    rdi = v17779;

    // 0x140cf254a: imul rax, rdi
    rax = v20946;

    // 0x140cf2564: mov r15, qword ptr [rbp - 0x168]
    r15 = v18403;

    // 0x140cf256f: add rdx, r8
    rdx = v21033;

    // 0x140cf2593: mov r10, qword ptr [rbp - 0x190]
    r10 = v18276;

    // 0x140cf25ad: imul r8, rdi
    r8 = v21104;

    // 0x140cf25e4: mov rdx, rcx
    rdx = v21169;

    // 0x140cf25f1: mov r11, qword ptr [rbp - 0x180]
    r11 = v18263;

    // 0x140cf25f8: mov r10, r11
    r10 = v21181;

    // 0x140cf2602: mov rcx, r10
    rcx = v21192;

    // 0x140cf2609: mov r8, r10
    r8 = v21192;

    // 0x140cf2617: add rdx, r9
    rdx = v21177;

    // 0x140cf2632: mov r9, r11
    r9 = v21181;

    // 0x140cf2635: mov r12, r11
    r12 = v21181;

    // 0x140cf263f: mov rcx, r9
    rcx = v21268;

    // 0x140cf2646: mov rdx, r9
    rdx = v21268;

    // 0x140cf2661: mov rcx, r11
    rcx = v21306;

    // 0x140cf2668: mov rbx, r11
    rbx = v21306;

    // 0x140cf269a: mov r10, r12
    r10 = v21259;

    // 0x140cf26a4: mov rcx, r10
    rcx = v21384;

    // 0x140cf26ab: mov r11, r10
    r11 = v21384;

    // 0x140cf2700: mov r10, r12
    r10 = v21259;

    // 0x140cf270a: mov rcx, r10
    rcx = v21510;

    // 0x140cf2711: mov r11, r10
    r11 = v21510;

    // 0x140cf273c: mov rdx, rcx
    rdx = v21571;

    // 0x140cf2750: mov rsi, qword ptr [rbp - 0x18]
    rsi = v18844;

    // 0x140cf2754: mov r8, rsi
    r8 = v21593;

    // 0x140cf2757: xor r8, r9
    r8 = v21591;

    // 0x140cf275e: mov rcx, r8
    rcx = v21604;

    // 0x140cf2765: mov r12, r8
    r12 = v21604;

    // 0x140cf277c: mov r11, rsi
    r11 = v21593;

    // 0x140cf277f: xor r11, r10
    r11 = v21640;

    // 0x140cf2786: mov rcx, r11
    rcx = v21651;

    // 0x140cf278d: mov r8, r11
    r8 = v21651;

    // 0x140cf27a8: mov rdx, r14
    rdx = v20922;

    // 0x140cf27b7: sub r9, rax
    r9 = v21710;

    // 0x140cf27c1: imul r9, rcx
    r9 = v21712;

    // 0x140cf27e4: mov r11, rsi
    r11 = v21593;

    // 0x140cf27e7: xor r11, r10
    r11 = v21763;

    // 0x140cf27ee: mov rcx, r11
    rcx = v21774;

    // 0x140cf27f5: mov r14, r11
    r14 = v21774;

    // 0x140cf2829: mov r14, rsi
    r14 = v21593;

    // 0x140cf282c: xor r14, r11
    r14 = v21847;

    // 0x140cf2833: mov rcx, r14
    rcx = v21858;

    // 0x140cf283a: mov r12, r14
    r12 = v21858;

    // 0x140cf2868: mov r14, rcx
    r14 = v21926;

    // 0x140cf287c: mov r11, rsi
    r11 = v21593;

    // 0x140cf287f: xor r11, r10
    r11 = v21946;

    // 0x140cf2886: mov rcx, r11
    rcx = v21957;

    // 0x140cf288d: mov rbx, r11
    rbx = v21957;

    // 0x140cf28a1: add r9, rax
    r9 = v21733;

    // 0x140cf28be: mov r10, qword ptr [rbp - 0xf0]
    r10 = v17719;

    // 0x140cf28cc: mov rcx, r10
    rcx = v22041;

    // 0x140cf28d3: mov r11, r10
    r11 = v22041;

    // 0x140cf28f6: add r8, r9
    r8 = v22004;

    // 0x140cf28f9: mov rax, r11
    rax = v22081;

    // 0x140cf2916: mov rsi, qword ptr [rbp - 0x118]
    rsi = v18289;

    // 0x140cf291d: mov r10, rsi
    r10 = v22133;

    // 0x140cf2920: xor r10, rax
    r10 = v22131;

    // 0x140cf2927: mov rcx, r10
    rcx = v22144;

    // 0x140cf292e: mov r14, r10
    r14 = v22144;

    // 0x140cf2942: mov rbx, rsi
    rbx = v22133;

    // 0x140cf2945: xor rbx, r11
    rbx = v22173;

    // 0x140cf294c: mov rcx, rbx
    rcx = v22184;

    // 0x140cf2953: mov r13, rbx
    r13 = v22184;

    // 0x140cf296b: mov rax, qword ptr [rbp - 0x38]
    rax = v18583;

    // 0x140cf297e: lea rax, [r8 + r9]
    rax = v22103;

    // 0x140cf29ad: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v20356;

    // 0x140cf29b4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v20584;

    // 0x140cf29d0: mov r11, rsi
    r11 = v22133;

    // 0x140cf29d3: xor r11, r10
    r11 = v22329;

    // 0x140cf29da: mov rcx, r11
    rcx = v22340;

    // 0x140cf29e1: mov r13, r11
    r13 = v22340;

    // 0x140cf29f5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v20270;

    // 0x140cf2a23: mov r10, rsi
    r10 = v22133;

    // 0x140cf2a26: xor r10, rdx
    r10 = v22417;

    // 0x140cf2a2d: mov rcx, r10
    rcx = v22428;

    // 0x140cf2a34: mov r11, r10
    r11 = v22428;

    // 0x140cf2a5f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v21440;

    // 0x140cf2a66: mov rdx, qword ptr [rdx + rcx]
    rdx = v6412;

    // 0x140cf2a77: mov r11, rcx
    r11 = v22509;

    // 0x140cf2a84: xor rsi, r12
    rsi = v22518;

    // 0x140cf2a8b: mov rcx, rsi
    rcx = v22527;

    // 0x140cf2a92: mov r10, rsi
    r10 = v22527;

    // 0x140cf2aad: mov rcx, r10
    rcx = v22567;

    // 0x140cf2ab3: sub rcx, r9
    rcx = v22587;

    // 0x140cf2ab6: sub rcx, rbx
    rcx = v22595;

    // 0x140cf2ad0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v17719;

    // 0x140cf2ade: mov rcx, r10
    rcx = v22632;

    // 0x140cf2ae5: mov r14, r10
    r14 = v22632;

    // 0x140cf2b01: mov rcx, r14
    rcx = v22672;

    // 0x140cf2b07: sub rcx, r9
    rcx = v22692;

    // 0x140cf2b15: sub rcx, rbx
    rcx = v22700;

    // 0x140cf2b18: sub rcx, rsi
    rcx = v22723;

    // 0x140cf2b2f: add rax, rbx
    rax = v22749;

    // 0x140cf2b32: add rax, rsi
    rax = v22757;

    // 0x140cf2b42: mov rax, qword ptr [rbp - 0x110]
    rax = v20850;

    // 0x140cf2b50: mov r8, rax
    r8 = v22785;

    // 0x140cf2b5a: add rcx, rdi
    rcx = v22775;

    // 0x140cf2b64: mov rsi, qword ptr [rbp - 0x120]
    rsi = v18250;

    // 0x140cf2b6b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v18330;

    // 0x140cf2b72: sub rsi, rcx
    rsi = t53;

    // 0x140cf2b75: mov rax, qword ptr [rbp - 0x188]
    rax = v21571;

    // 0x140cf2b7c: or rax, qword ptr [rbp - 0x30]
    rax = v21720;

    // 0x140cf2b80: or rax, qword ptr [rbp - 0x38]
    rax = v22842;

    // 0x140cf2b84: or rax, qword ptr [rbp - 0x108]
    rax = v22849;

    // 0x140cf2b8b: imul rax, rsi
    rax = v22832;

    // 0x140cf2b92: add rcx, rax
    rcx = t54;

    // 0x140cf2b95: sub rdx, rax
    rdx = t55;

    // 0x140cf2b98: sub rsi, rax
    rsi = t56;

    // 0x140cf2b9b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v22280;

    // 0x140cf2ba3: add rcx, rdx
    rcx = v22875;

    // 0x140cf2ba6: mov rax, rsi
    rax = v22891;

    // 0x140cf2ba9: sub rax, rdx
    rax = v22913;

    // 0x140cf2bac: or r8, r11
    r8 = v22516;

    // 0x140cf2bba: add rax, rcx
    rax = v22905;

    // 0x140cf2bc4: mov rax, qword ptr [rbp - 0xa0]
    rax = v18131;

    // 0x140cf2bcb: or rax, qword ptr [rbp - 0x40]
    rax = v22964;

    // 0x140cf2bd6: or rax, qword ptr [rbp - 0x48]
    rax = v22973;

    // 0x140cf2bda: mov rcx, r8
    rcx = v22923;

    // 0x140cf2bdd: or rcx, rdi
    rcx = v22899;

    // 0x140cf2be7: or rax, rcx
    rax = v22980;

    // 0x140cf2bea: mov rcx, rax
    rcx = v23007;

    // 0x140cf2bf7: imul rax, rcx
    rax = v23016;

    // 0x140cf2c08: imul rcx, qword ptr [rbp - 8]
    rcx = v17706;

    // 0x140cf2c14: mov rax, qword ptr [rbp - 0x50]
    rax = v18690;

    // 0x140cf2c1a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v18463;

    // 0x140cf2c2d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v18844;

    // 0x140cf2c38: mov r14, rsi
    r14 = v23051;

    // 0x140cf2c3e: mov r9, qword ptr [rbp - 0x70]
    r9 = v18766;

    // 0x140cf2c4c: mov r11, qword ptr [rbp - 0xd8]
    r11 = v19171;

    // 0x140cf2c76: mov r15, r9
    r15 = v23091;

    // 0x140cf2c84: mov rax, qword ptr [rbp - 0x80]
    rax = v19158;

    // 0x140cf2caf: mov rax, qword ptr [rbp - 0x90]
    rax = v18543;

    // 0x140cf2cba: mov rdi, qword ptr [rbp - 0x58]
    rdi = v19587;

    // 0x140cf2cf2: mov r9, r14
    r9 = v23087;

    // 0x140cf2cff: mov r10, r15
    r10 = v23185;

    // 0x140cf2d0d: mov r11, qword ptr [rbp - 8]
    r11 = v23165;

    // 0x140cf2d1b: mov r11, qword ptr [rbp - 0x40]
    r11 = v23240;

    // 0x140cf2d2c: mov r11, qword ptr [rbp - 0x48]
    r11 = v23291;

    // 0x140cf2d64: mov r12, qword ptr [rbp - 0x80]
    r12 = v19158;

    // 0x140cf2d73: mov rax, qword ptr [rbp - 0x50]
    rax = v18690;

    // 0x140cf2d96: mov r10, qword ptr [rbp - 0x18]
    r10 = v18844;

    // 0x140cf2db3: mov rax, qword ptr [rbp - 0x90]
    rax = v18543;

    // 0x140cf2dc4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v23053;

    // 0x140cf2e00: add ebx, ecx
    rbx = 0x0;

    // 0x140cf2e02: mov rax, qword ptr [rbp - 0x58]
    rax = v19587;

    // 0x140cf2e14: seta sil
    rsi = 0x0;

    // 0x140cf2e23: mov r14d, eax
    r14 = 0x0;

    // 0x140cf2e26: shr r10d, 0x1e
    r10 = 0x0;

    // 0x140cf2e2a: shr r13d, 0x1e
    r13 = 0x0;

    // 0x140cf2e54: mov r12, r8
    r12 = v23998;

    // 0x140cf2e69: mov r8, qword ptr [rbp - 8]
    r8 = v23461;

    // 0x140cf2e70: seta r11b
    r11 = 0x0;

    // 0x140cf2e76: mov r9, qword ptr [rbp - 0x40]
    r9 = v23493;

    // 0x140cf2e7a: mov r15d, dword ptr [rbp - 0x98]
    r15 = 0x0;

    // 0x140cf2e8f: seta dl
    rdx = 0x0;

    // 0x140cf2e96: mov rdi, qword ptr [rbp - 0x70]
    rdi = v18766;

    // 0x140cf2e9a: shr edi, 0x1e
    rdi = 0x0;

    // 0x140cf2e9d: shr r8d, 0x1e
    r8 = 0x0;

    // 0x140cf2ead: sub eax, esi
    rax = 0x0;

    // 0x140cf2eaf: mov rcx, r12
    rcx = v24005;

    // 0x1403d7e3f: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x7e;
    *(uint64_t*)0x7fff001fee38 = 0x1403d7e44;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t57;
    *(uint8_t*)0x7fff001fee4e = t58;
    *(uint8_t*)0x7fff001fee4d = t59;
    *(uint8_t*)0x7fff001fee4c = t60;
    *(uint8_t*)0x7fff001fee4b = t61;
    *(uint8_t*)0x7fff001fee4a = t62;
    *(uint8_t*)0x7fff001fee49 = t63;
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
    *(uint8_t*)0x7fff001fee77 = t64;
    *(uint8_t*)0x7fff001fee76 = t65;
    *(uint8_t*)0x7fff001fee75 = t66;
    *(uint8_t*)0x7fff001fee74 = t67;
    *(uint8_t*)0x7fff001fee73 = t68;
    *(uint8_t*)0x7fff001fee72 = t69;
    *(uint8_t*)0x7fff001fee71 = t70;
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
    *(uint8_t*)0x7fff001fee97 = t71;
    *(uint8_t*)0x7fff001fee96 = t72;
    *(uint8_t*)0x7fff001fee95 = t73;
    *(uint8_t*)0x7fff001fee94 = t74;
    *(uint8_t*)0x7fff001fee93 = t75;
    *(uint8_t*)0x7fff001fee92 = t76;
    *(uint8_t*)0x7fff001fee91 = t77;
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
    *(uint8_t*)0x7fff001feecf = t78;
    *(uint8_t*)0x7fff001feece = t79;
    *(uint8_t*)0x7fff001feecd = t80;
    *(uint8_t*)0x7fff001feecc = t81;
    *(uint8_t*)0x7fff001feecb = t82;
    *(uint8_t*)0x7fff001feeca = t83;
    *(uint8_t*)0x7fff001feec9 = t84;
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
    *(uint8_t*)0x7fff001fee27 = t85;
    *(uint8_t*)0x7fff001fee26 = t86;
    *(uint8_t*)0x7fff001fee25 = t87;
    *(uint8_t*)0x7fff001fee24 = t88;
    *(uint8_t*)0x7fff001fee23 = t89;
    *(uint8_t*)0x7fff001fee22 = t90;
    *(uint8_t*)0x7fff001fee21 = t91;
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
    *(uint8_t*)0x7fff001fef2f = t92;
    *(uint8_t*)0x7fff001fef2e = t93;
    *(uint8_t*)0x7fff001fef2d = t94;
    *(uint8_t*)0x7fff001fef2c = t95;
    *(uint8_t*)0x7fff001fef2b = t96;
    *(uint8_t*)0x7fff001fef2a = t97;
    *(uint8_t*)0x7fff001fef29 = t98;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t99;
    *(uint8_t*)0x7fff001fef3e = t100;
    *(uint8_t*)0x7fff001fef3d = t101;
    *(uint8_t*)0x7fff001fef3c = t102;
    *(uint8_t*)0x7fff001fef3b = t103;
    *(uint8_t*)0x7fff001fef3a = t104;
    *(uint8_t*)0x7fff001fef39 = t105;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t106;
    *(uint8_t*)0x7fff001fef46 = t107;
    *(uint8_t*)0x7fff001fef45 = t108;
    *(uint8_t*)0x7fff001fef44 = t109;
    *(uint8_t*)0x7fff001fef43 = t110;
    *(uint8_t*)0x7fff001fef42 = t111;
    *(uint8_t*)0x7fff001fef41 = t112;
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
    *(uint8_t*)0x7fff001fef67 = t113;
    *(uint8_t*)0x7fff001fef66 = t114;
    *(uint8_t*)0x7fff001fef65 = t115;
    *(uint8_t*)0x7fff001fef64 = t116;
    *(uint8_t*)0x7fff001fef63 = t117;
    *(uint8_t*)0x7fff001fef62 = t118;
    *(uint8_t*)0x7fff001fef61 = t119;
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
    *(uint8_t*)0x7fff001fef97 = t120;
    *(uint8_t*)0x7fff001fef96 = t121;
    *(uint8_t*)0x7fff001fef95 = t122;
    *(uint8_t*)0x7fff001fef94 = t123;
    *(uint8_t*)0x7fff001fef93 = t124;
    *(uint8_t*)0x7fff001fef92 = t125;
    *(uint8_t*)0x7fff001fef91 = t126;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t127;
    *(uint8_t*)0x7fff001fef9e = t128;
    *(uint8_t*)0x7fff001fef9d = t129;
    *(uint8_t*)0x7fff001fef9c = t130;
    *(uint8_t*)0x7fff001fef9b = t131;
    *(uint8_t*)0x7fff001fef9a = t132;
    *(uint8_t*)0x7fff001fef99 = t133;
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
    *(uint8_t*)0x7fff001fefb7 = t134;
    *(uint8_t*)0x7fff001fefb6 = t135;
    *(uint8_t*)0x7fff001fefb5 = t136;
    *(uint8_t*)0x7fff001fefb4 = t137;
    *(uint8_t*)0x7fff001fefb3 = t138;
    *(uint8_t*)0x7fff001fefb2 = t139;
    *(uint8_t*)0x7fff001fefb1 = t140;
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

    // 0x1403d7e4e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aaa579: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aaa58a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417e50ea: push rbp
    *(uint8_t*)0x7fff001fee37 = t113;
    *(uint8_t*)0x7fff001fee36 = t114;
    *(uint8_t*)0x7fff001fee35 = t115;
    *(uint8_t*)0x7fff001fee34 = t116;
    *(uint8_t*)0x7fff001fee33 = t117;
    *(uint8_t*)0x7fff001fee32 = t118;
    *(uint8_t*)0x7fff001fee31 = t119;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417e5105: mov qword ptr [rbp - 0x288], r12
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x7f;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x1f;
    *(uint8_t*)0x7fff001feba9 = 0xee;
    *(uint64_t*)0x7fff001feba8 = v2673;

    // 0x1417e5196: mov qword ptr [rbp - 0x268], rcx
    *(uint64_t*)0x7fff001febc8 = v2953;

    // 0x1417e51cc: mov qword ptr [rbp - 0x180], r10
    *(uint64_t*)0x7fff001fecb0 = v2915;

    // 0x1417e51e6: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3051;

    // 0x1417e522e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e5240: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v3159;

    // 0x1417e5264: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe2ddf122f5b2e91;

    // 0x1417e526b: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3206;

    // 0x1417e527e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe2ddf122f5b2e92;

    // 0x1417e529f: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3270;

    // 0x1417e52d5: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3342;

    // 0x1417e5355: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3494;

    // 0x1417e5362: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3511;

    // 0x1417e5380: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3554;

    // 0x1417e5390: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3238;

    // 0x1417e539e: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3620;

    // 0x1417e53ca: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v3447;

    // 0x1417e53e1: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3705;

    // 0x1417e5450: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x1417e5457: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3843;

    // 0x1417e5479: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t141;
    *(uint8_t*)0x7fff001febde = t142;
    *(uint8_t*)0x7fff001febdd = t143;
    *(uint8_t*)0x7fff001febdc = t144;
    *(uint8_t*)0x7fff001febdb = t145;
    *(uint8_t*)0x7fff001febda = t146;
    *(uint8_t*)0x7fff001febd9 = t147;
    *(uint64_t*)0x7fff001febd8 = v3875;

    // 0x1417e5487: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t148;
    *(uint8_t*)0x7fff001febd6 = t149;
    *(uint8_t*)0x7fff001febd5 = t150;
    *(uint8_t*)0x7fff001febd4 = t151;
    *(uint8_t*)0x7fff001febd3 = t152;
    *(uint8_t*)0x7fff001febd2 = t153;
    *(uint8_t*)0x7fff001febd1 = t154;
    *(uint64_t*)0x7fff001febd0 = v3894;

    // 0x1417e549b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xd6;
    *(uint8_t*)0x7fff001fed36 = 0xb1;
    *(uint8_t*)0x7fff001fed35 = 0x6c;
    *(uint8_t*)0x7fff001fed34 = 0x76;
    *(uint64_t*)0x7fff001fed30 = v3915;

    // 0x1417e54af: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3935;

    // 0x1417e54bd: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t155;
    *(uint8_t*)0x7fff001fed2e = t156;
    *(uint8_t*)0x7fff001fed2d = t157;
    *(uint8_t*)0x7fff001fed2c = t158;
    *(uint8_t*)0x7fff001fed2b = t159;
    *(uint8_t*)0x7fff001fed2a = t160;
    *(uint8_t*)0x7fff001fed29 = t161;
    *(uint64_t*)0x7fff001fed28 = v3956;

    // 0x1417e54d1: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3977;

    // 0x1417e54e5: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3997;

    // 0x1417e54f3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t162;
    *(uint8_t*)0x7fff001fedde = t163;
    *(uint8_t*)0x7fff001feddd = t164;
    *(uint8_t*)0x7fff001feddc = t165;
    *(uint8_t*)0x7fff001feddb = t166;
    *(uint8_t*)0x7fff001fedda = t167;
    *(uint8_t*)0x7fff001fedd9 = t168;
    *(uint64_t*)0x7fff001fedd8 = v4018;

    // 0x1417e5534: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e553b: mov dword ptr [rbp - 0x2b4], esi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x1;
    *(uint32_t*)0x7fff001feb7c = 0x1;

    // 0x1417e5570: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v3815;

    // 0x1417e5584: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e558b: mov dword ptr [rbp - 0x2b8], r9d
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x1;
    *(uint32_t*)0x7fff001feb78 = 0x1;

    // 0x1417e559f: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4064;

    // 0x1417e55d7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e55e4: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x6b;
    *(uint8_t*)0x7fff001febbe = 0x85;
    *(uint8_t*)0x7fff001febbd = 0x2b;
    *(uint8_t*)0x7fff001febbc = 0x70;
    *(uint8_t*)0x7fff001febbb = 0x87;
    *(uint8_t*)0x7fff001febba = 0x86;
    *(uint8_t*)0x7fff001febb9 = 0xd8;
    *(uint64_t*)0x7fff001febb8 = v4294;

    // 0x1417e55ef: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t169;
    *(uint8_t*)0x7fff001fecee = t170;
    *(uint8_t*)0x7fff001feced = t171;
    *(uint8_t*)0x7fff001fecec = t172;
    *(uint8_t*)0x7fff001feceb = t173;
    *(uint8_t*)0x7fff001fecea = t174;
    *(uint8_t*)0x7fff001fece9 = t175;
    *(uint64_t*)0x7fff001fece8 = v4307;

    // 0x1417e55fa: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x60;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x4;
    *(uint64_t*)0x7fff001febe0 = v4320;

    // 0x1417e5605: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t176;
    *(uint8_t*)0x7fff001fece6 = t177;
    *(uint8_t*)0x7fff001fece5 = t178;
    *(uint8_t*)0x7fff001fece4 = t179;
    *(uint8_t*)0x7fff001fece3 = t180;
    *(uint8_t*)0x7fff001fece2 = t181;
    *(uint8_t*)0x7fff001fece1 = t182;
    *(uint64_t*)0x7fff001fece0 = v4333;

    // 0x1417e5613: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t183;
    *(uint8_t*)0x7fff001fedb6 = t184;
    *(uint8_t*)0x7fff001fedb5 = t185;
    *(uint8_t*)0x7fff001fedb4 = t186;
    *(uint8_t*)0x7fff001fedb3 = t187;
    *(uint8_t*)0x7fff001fedb2 = t188;
    *(uint8_t*)0x7fff001fedb1 = t189;
    *(uint64_t*)0x7fff001fedb0 = v4346;

    // 0x1417e561e: mov qword ptr [rbp - 0x280], r9
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint8_t*)0x7fff001febb3 = 0x40;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x3d;
    *(uint64_t*)0x7fff001febb0 = v4359;

    // 0x1417e562c: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4372;

    // 0x1417e563a: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t190;
    *(uint8_t*)0x7fff001feb76 = t191;
    *(uint8_t*)0x7fff001feb75 = t192;
    *(uint8_t*)0x7fff001feb74 = t193;
    *(uint8_t*)0x7fff001feb73 = t194;
    *(uint8_t*)0x7fff001feb72 = t195;
    *(uint8_t*)0x7fff001feb71 = t196;
    *(uint64_t*)0x7fff001feb70 = v4385;

    // 0x1417e5648: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t197;
    *(uint8_t*)0x7fff001fed3e = t198;
    *(uint8_t*)0x7fff001fed3d = t199;
    *(uint8_t*)0x7fff001fed3c = t200;
    *(uint8_t*)0x7fff001fed3b = t201;
    *(uint8_t*)0x7fff001fed3a = t202;
    *(uint8_t*)0x7fff001fed39 = t203;
    *(uint64_t*)0x7fff001fed38 = v4398;

    // 0x1417e5656: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t204;
    *(uint8_t*)0x7fff001febc6 = t205;
    *(uint8_t*)0x7fff001febc5 = t206;
    *(uint8_t*)0x7fff001febc4 = t207;
    *(uint8_t*)0x7fff001febc3 = t208;
    *(uint8_t*)0x7fff001febc2 = t209;
    *(uint8_t*)0x7fff001febc1 = t210;
    *(uint64_t*)0x7fff001febc0 = v4411;

    // 0x1417e566e: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4428;

    // 0x1417e5686: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4445;

    // 0x1417e5698: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4460;

    // 0x1417e56ac: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4475;

    // 0x1417e56b8: mov dword ptr [rbp - 0x2b0], eax
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x1;
    *(uint32_t*)0x7fff001feb80 = 0x1;

    // 0x1417e56c0: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4499;

    // 0x1417e56ef: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xbed42c9c662f054c;

    // 0x1417e56f5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4570;

    // 0x1417e5716: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v4629;

    // 0x1417e5795: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4736;

    // 0x1417e57a5: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x190;

    // 0x1417e57c3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4787;

    // 0x1417e57dd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4825;

    // 0x1417e57e1: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e57e5: mov dword ptr [rbp - 0x118], esi
    *(uint32_t*)0x7fff001fed18 = 0x3d5c21b3;

    // 0x1417e5804: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v4874;

    // 0x1417e5842: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4975;

    // 0x1417e586a: mov qword ptr [rbp - 0x240], rdx
    *(uint64_t*)0x7fff001febf0 = v4998;

    // 0x1417e58b8: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v5104;

    // 0x1417e58d0: mov qword ptr [rbp - 0x248], rax
    *(uint64_t*)0x7fff001febe8 = v5129;

    // 0x1417e58da: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5148;

    // 0x1417e58ea: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x4ff74701;

    // 0x1417e5902: cmp r15d, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x198;

    // 0x1417e5927: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e5976: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5191;

    // 0x1417e5985: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xc65d000;

    // 0x1417e599c: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3d5c21b3;

    // 0x1417e59d1: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xc65d000;

    // 0x1417e59e5: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3d5c21b3;

    // 0x1417e5a69: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5607;

    // 0x1417e5b26: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v5875;

    // 0x1417e5b2d: mov qword ptr [rbp - 0x230], rdi
    *(uint64_t*)0x7fff001fec00 = v5705;

    // 0x1417e5b4f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb7ff82e558f15dac;

    // 0x1417e5b56: mov qword ptr [rbp - 0x220], r8
    *(uint64_t*)0x7fff001fec10 = v5953;

    // 0x1417e5b64: mov dword ptr [rbp - 0x2a8], esi
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x1;
    *(uint32_t*)0x7fff001feb88 = 0x1;

    // 0x1417e5b79: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e5b80: mov qword ptr [rbp - 0x238], r8
    *(uint64_t*)0x7fff001febf8 = v6001;

    // 0x1417e5b8e: mov dword ptr [rbp - 0x13c], esi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint32_t*)0x7fff001fecf4 = 0x1;

    // 0x1417e5ba2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e5ba9: mov qword ptr [rbp - 0x228], rsi
    *(uint64_t*)0x7fff001fec08 = v6049;

    // 0x1417e5bc1: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e5bc7: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v6088;

    // 0x1417e5c12: mov qword ptr [rcx + r14], r13
    *(uint64_t*)0x7fff001fecf8 = v6149;

    // 0x1417e5c37: mov qword ptr [rbp - 0x210], rdx
    *(uint64_t*)0x7fff001fec20 = v6205;

    // 0x1417e5c44: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x1;
    *(uint32_t*)0x7fff001feb84 = 0x1;

    // 0x1417e5c87: mov dword ptr [rcx + rdi], r13d
    *(uint32_t*)0x7fff001fecf8 = 0x4ff74701;

    // 0x1417e5ca8: mov qword ptr [rbp - 0x200], rdx
    *(uint64_t*)0x7fff001fec30 = v6316;

    // 0x1417e5cba: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v6336;

    // 0x1417e5cc9: mov dword ptr [rbp - 0x2a4], edx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint32_t*)0x7fff001feb8c = 0x1;

    // 0x1417e5ce2: mov dword ptr [rbp - 0x2a0], ebx
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x1;
    *(uint32_t*)0x7fff001feb90 = 0x1;

    // 0x1417e5ce8: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6383;

    // 0x1417e5cf8: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6412;

    // 0x1417e5d02: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v6430;

    // 0x1417e5d12: mov qword ptr [rbp - 0x208], rax
    *(uint64_t*)0x7fff001fec28 = v6455;

    // 0x1417e5d1f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6475;

    // 0x1417e5d2e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t211;
    *(uint8_t*)0x7fff001fedde = t212;
    *(uint8_t*)0x7fff001feddd = t213;
    *(uint8_t*)0x7fff001feddc = t214;
    *(uint8_t*)0x7fff001feddb = t215;
    *(uint8_t*)0x7fff001fedda = t216;
    *(uint8_t*)0x7fff001fedd9 = t217;
    *(uint64_t*)0x7fff001fedd8 = v6495;

    // 0x1417e5d3d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t218;
    *(uint8_t*)0x7fff001fedfe = t219;
    *(uint8_t*)0x7fff001fedfd = t220;
    *(uint8_t*)0x7fff001fedfc = t221;
    *(uint8_t*)0x7fff001fedfb = t222;
    *(uint8_t*)0x7fff001fedfa = t223;
    *(uint8_t*)0x7fff001fedf9 = t224;
    *(uint64_t*)0x7fff001fedf8 = v6520;

    // 0x1417e5d58: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xc65d000;

    // 0x1417e5d72: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3d5c21b3;

    // 0x1417e5db2: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xc65d000;

    // 0x1417e5dc5: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3d5c21b3;

    // 0x1417e5df6: cmp eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x1c0;

    // 0x1417e5e0d: cmp ecx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e5e5c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6907;

    // 0x1417e5e90: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6971;

    // 0x1417e5eab: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xc65d000;

    // 0x1417e5ec0: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3d5c21b3;

    // 0x1417e5f66: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v7230;

    // 0x1417e5f9d: mov qword ptr [rbp - 0x1f0], r15
    *(uint64_t*)0x7fff001fec40 = v7219;

    // 0x1417e5fb7: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v7328;

    // 0x1417e5ffd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x39b8d698702f4f3b;

    // 0x1417e6004: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v7428;

    // 0x1417e601e: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v7459;

    // 0x1417e6055: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7499;

    // 0x1417e6065: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v7516;

    // 0x1417e6077: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t225;
    *(uint8_t*)0x7fff001fed1e = t226;
    *(uint8_t*)0x7fff001fed1d = t227;
    *(uint8_t*)0x7fff001fed1c = t228;
    *(uint8_t*)0x7fff001fed1b = t229;
    *(uint8_t*)0x7fff001fed1a = t230;
    *(uint8_t*)0x7fff001fed19 = t231;
    *(uint64_t*)0x7fff001fed18 = v7538;

    // 0x1417e6097: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t232;
    *(uint8_t*)0x7fff001fec86 = t233;
    *(uint8_t*)0x7fff001fec85 = t234;
    *(uint8_t*)0x7fff001fec84 = t235;
    *(uint8_t*)0x7fff001fec83 = t236;
    *(uint8_t*)0x7fff001fec82 = t237;
    *(uint8_t*)0x7fff001fec81 = t238;
    *(uint64_t*)0x7fff001fec80 = v7568;

    // 0x1417e60a8: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t239;
    *(uint8_t*)0x7fff001fec8e = t240;
    *(uint8_t*)0x7fff001fec8d = t241;
    *(uint8_t*)0x7fff001fec8c = t242;
    *(uint8_t*)0x7fff001fec8b = t243;
    *(uint8_t*)0x7fff001fec8a = t244;
    *(uint8_t*)0x7fff001fec89 = t245;
    *(uint64_t*)0x7fff001fec88 = v7599;

    // 0x1417e60b9: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t246;
    *(uint8_t*)0x7fff001fec7e = t247;
    *(uint8_t*)0x7fff001fec7d = t248;
    *(uint8_t*)0x7fff001fec7c = t249;
    *(uint8_t*)0x7fff001fec7b = t250;
    *(uint8_t*)0x7fff001fec7a = t251;
    *(uint8_t*)0x7fff001fec79 = t252;
    *(uint64_t*)0x7fff001fec78 = v7624;

    // 0x1417e60d9: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v7651;

    // 0x1417e60ef: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t253;
    *(uint8_t*)0x7fff001fed9e = t254;
    *(uint8_t*)0x7fff001fed9d = t255;
    *(uint8_t*)0x7fff001fed9c = t256;
    *(uint8_t*)0x7fff001fed9b = t257;
    *(uint8_t*)0x7fff001fed9a = t258;
    *(uint8_t*)0x7fff001fed99 = t259;
    *(uint64_t*)0x7fff001fed98 = v7672;

    // 0x1417e6101: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t260;
    *(uint8_t*)0x7fff001fee06 = t261;
    *(uint8_t*)0x7fff001fee05 = t262;
    *(uint8_t*)0x7fff001fee04 = t263;
    *(uint8_t*)0x7fff001fee03 = t264;
    *(uint8_t*)0x7fff001fee02 = t265;
    *(uint8_t*)0x7fff001fee01 = t266;
    *(uint64_t*)0x7fff001fee00 = v7697;

    // 0x1417e61df: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e61e6: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e6205: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e620c: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x1ce21;

    // 0x1417e6244: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v8086;

    // 0x1417e639d: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e63a5: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x34701;

    // 0x1417e63f0: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e63fa: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfb4d;

    // 0x1417e640f: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v8738;

    // 0x1417e64b6: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v8936;

    // 0x1417e6527: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e652e: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e6550: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e6557: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x25f46;

    // 0x1417e6584: mov dword ptr [rbp - 0x198], eax
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1417e660f: mov qword ptr [rbp - 0x1d0], r9
    *(uint64_t*)0x7fff001fec60 = v9394;

    // 0x1417e6650: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9475;

    // 0x1417e665a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9493;

    // 0x1417e669a: mov qword ptr [rbp - 0x190], r8
    *(uint64_t*)0x7fff001feca0 = v9512;

    // 0x1417e66cc: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e6708: cmp dword ptr [rbp - 0x10], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e6718: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v9594;

    // 0x1417e671f: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e6728: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v9811;

    // 0x1417e6754: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e675e: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e6788: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x1ac35;

    // 0x1417e6824: cmp esi, edx
    *(bytes<0>*)<sym> = 0xc65d000;

    // 0x1417e683c: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3d5c21b3;

    // 0x1417e686a: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v10232;

    // 0x1417e68c3: mov qword ptr [rbp - 0x1d8], r10
    *(uint64_t*)0x7fff001fec58 = v10341;

    // 0x1417e6938: mov qword ptr [rbp - 0x1c8], r10
    *(uint64_t*)0x7fff001fec68 = v10460;

    // 0x1417e694d: mov qword ptr [rbp - 0x1f0], r9
    *(uint64_t*)0x7fff001fec40 = v10490;

    // 0x1417e69bf: mov dword ptr [rcx + r14], edi
    *(uint8_t*)0x7fff001feb63 = 0x37;
    *(uint8_t*)0x7fff001feb62 = 0x30;
    *(uint8_t*)0x7fff001feb61 = 0xfb;
    *(uint8_t*)0x7fff001feb60 = 0x4d;
    *(uint32_t*)0x7fff001feb60 = 0x3730fb4d;

    // 0x1417e69cc: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v10597;

    // 0x1417e6a33: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec50 = v10718;

    // 0x1417e6a98: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0xa9;
    *(uint8_t*)0x7fff001fec06 = 0xf7;
    *(uint8_t*)0x7fff001fec05 = 0xdd;
    *(uint8_t*)0x7fff001fec04 = 0xfc;
    *(uint8_t*)0x7fff001fec03 = 0x80;
    *(uint8_t*)0x7fff001fec02 = 0xc9;
    *(uint8_t*)0x7fff001fec01 = 0xd6;
    *(uint64_t*)0x7fff001fec00 = v10829;

    // 0x1417e6ab3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10847;

    // 0x1417e6ad0: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10902;

    // 0x1417e6b52: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11056;

    // 0x1417e6b69: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1addd60b91af44db;

    // 0x1417e6bad: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x610661eacc5f889b;

    // 0x1417e6bf2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf02511ec40331599;

    // 0x1417e6c34: mov qword ptr [rbp - 0x1f8], r11
    *(uint64_t*)0x7fff001fec38 = v11331;

    // 0x1417e6c83: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v11447;

    // 0x1417e6ca6: mov qword ptr [rbp - 0x180], r14
    *(uint64_t*)0x7fff001fecb0 = v11262;

    // 0x1417e6cef: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = t267;
    *(uint8_t*)0x7fff001febce = t268;
    *(uint8_t*)0x7fff001febcd = t269;
    *(uint8_t*)0x7fff001febcc = t270;
    *(uint8_t*)0x7fff001febcb = t271;
    *(uint8_t*)0x7fff001febca = t272;
    *(uint8_t*)0x7fff001febc9 = t273;
    *(uint64_t*)0x7fff001febc8 = v11559;

    // 0x1417e6cf9: mov qword ptr [rbp - 0x198], rdi
    *(uint64_t*)0x7fff001fec98 = v11578;

    // 0x1417e6d14: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v11534;

    // 0x1417e6d2c: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = t274;
    *(uint8_t*)0x7fff001febde = t275;
    *(uint8_t*)0x7fff001febdd = t276;
    *(uint8_t*)0x7fff001febdc = t277;
    *(uint8_t*)0x7fff001febdb = t278;
    *(uint8_t*)0x7fff001febda = t279;
    *(uint8_t*)0x7fff001febd9 = t280;
    *(uint64_t*)0x7fff001febd8 = v11638;

    // 0x1417e6dcc: mov qword ptr [rbp - 0x238], r14
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x60;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x4;
    *(uint64_t*)0x7fff001febf8 = v11789;

    // 0x1417e6e0d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t281;
    *(uint8_t*)0x7fff001fed76 = t282;
    *(uint8_t*)0x7fff001fed75 = t283;
    *(uint8_t*)0x7fff001fed74 = t284;
    *(uint8_t*)0x7fff001fed73 = t285;
    *(uint8_t*)0x7fff001fed72 = t286;
    *(uint8_t*)0x7fff001fed71 = t287;
    *(uint64_t*)0x7fff001fed70 = v11875;

    // 0x1417e6e71: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t288;
    *(uint8_t*)0x7fff001fed1e = t289;
    *(uint8_t*)0x7fff001fed1d = t290;
    *(uint8_t*)0x7fff001fed1c = t291;
    *(uint8_t*)0x7fff001fed1b = t292;
    *(uint8_t*)0x7fff001fed1a = t293;
    *(uint8_t*)0x7fff001fed19 = t294;
    *(uint64_t*)0x7fff001fed18 = v11976;

    // 0x1417e6e91: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xf0;
    *(uint64_t*)0x7fff001fec08 = v12007;

    // 0x1417e6ea6: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t295;
    *(uint8_t*)0x7fff001febd6 = t296;
    *(uint8_t*)0x7fff001febd5 = t297;
    *(uint8_t*)0x7fff001febd4 = t298;
    *(uint8_t*)0x7fff001febd3 = t299;
    *(uint8_t*)0x7fff001febd2 = t300;
    *(uint8_t*)0x7fff001febd1 = t301;
    *(uint64_t*)0x7fff001febd0 = v12032;

    // 0x1417e6ed3: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t302;
    *(uint8_t*)0x7fff001fed9e = t303;
    *(uint8_t*)0x7fff001fed9d = t304;
    *(uint8_t*)0x7fff001fed9c = t305;
    *(uint8_t*)0x7fff001fed9b = t306;
    *(uint8_t*)0x7fff001fed9a = t307;
    *(uint8_t*)0x7fff001fed99 = t308;
    *(uint64_t*)0x7fff001fed98 = v12077;

    // 0x1417e6f00: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v12120;

    // 0x1417e6f27: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v11787;

    // 0x1417e6f2e: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = t309;
    *(uint8_t*)0x7fff001febf6 = t310;
    *(uint8_t*)0x7fff001febf5 = t311;
    *(uint8_t*)0x7fff001febf4 = t312;
    *(uint8_t*)0x7fff001febf3 = t313;
    *(uint8_t*)0x7fff001febf2 = t314;
    *(uint8_t*)0x7fff001febf1 = t315;
    *(uint64_t*)0x7fff001febf0 = v12176;

    // 0x1417e6fae: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = t316;
    *(uint8_t*)0x7fff001fec16 = t317;
    *(uint8_t*)0x7fff001fec15 = t318;
    *(uint8_t*)0x7fff001fec14 = t319;
    *(uint8_t*)0x7fff001fec13 = t320;
    *(uint8_t*)0x7fff001fec12 = t321;
    *(uint8_t*)0x7fff001fec11 = t322;
    *(uint64_t*)0x7fff001fec10 = v12335;

    // 0x1417e6fec: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12382;

    // 0x1417e6ff0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v12364;

    // 0x1417e7047: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v12559;

    // 0x1417e706d: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v12646;

    // 0x1417e708a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v12713;

    // 0x1417e70a7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12774;

    // 0x1417e7105: mov qword ptr [rbp - 0x218], rsi
    *(uint64_t*)0x7fff001fec18 = v12914;

    // 0x1417e7124: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t323;
    *(uint8_t*)0x7fff001fed06 = t324;
    *(uint8_t*)0x7fff001fed05 = t325;
    *(uint8_t*)0x7fff001fed04 = t326;
    *(uint8_t*)0x7fff001fed03 = t327;
    *(uint8_t*)0x7fff001fed02 = t328;
    *(uint8_t*)0x7fff001fed01 = t329;
    *(uint64_t*)0x7fff001fed00 = v12949;

    // 0x1417e7157: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v13010;

    // 0x1417e7164: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13042;

    // 0x1417e7179: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13078;

    // 0x1417e717d: and dword ptr [rbp - 0x80], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1417e7186: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v13110;

    // 0x1417e7193: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13142;

    // 0x1417e71af: mov qword ptr [rbp - 0x158], r10
    *(uint64_t*)0x7fff001fecd8 = v13190;

    // 0x1417e71b8: mov qword ptr [rbp - 0x190], rdx
    *(uint64_t*)0x7fff001feca0 = v13208;

    // 0x1417e71ca: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v13240;

    // 0x1417e71d7: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v13258;

    // 0x1417e71eb: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13282;

    // 0x1417e71fc: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v13302;

    // 0x1417e721c: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v13340;

    // 0x1417e7223: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v13358;

    // 0x1417e724d: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e725e: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v13429;

    // 0x1417e726b: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7270: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v13466;

    // 0x1417e7276: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e727f: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v13494;

    // 0x1417e7289: cmp dword ptr [rbp - 0xb8], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7297: mov dword ptr [rbp - 0xb8], r8d
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1417e72a4: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e72aa: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13552;

    // 0x1417e72b8: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13579;

    // 0x1417e72cf: mov qword ptr [rbp - 0x1c0], rsi
    *(uint64_t*)0x7fff001fec70 = v13602;

    // 0x1417e72d9: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v13625;

    // 0x1417e72e3: mov dword ptr [rbp - 0x1a8], edx
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1417e72f3: mov dword ptr [rbp - 0x188], edx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1417e7311: mov dword ptr [rbp - 0x1b8], eax
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1417e732f: mov qword ptr [rbp - 0x210], rax
    *(uint64_t*)0x7fff001fec20 = v13745;

    // 0x1417e733c: cmp edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7342: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v13780;

    // 0x1417e7350: cmp edi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7356: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v13824;

    // 0x1417e739b: mov dword ptr [rbp - 0x1a0], esi
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1417e73a3: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v13918;

    // 0x1417e73c2: mov dword ptr [rbp - 0x29c], ebx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x1417e73cd: mov dword ptr [rbp - 0xe4], ebx
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1417e73d8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v13939;

    // 0x1417e73e2: cmp esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e73e8: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v14026;

    // 0x1417e73f1: cmp esi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e743f: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v14062;

    // 0x1417e744e: mov dword ptr [rbp - 0x298], r12d
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x1417e745c: mov qword ptr [rbp - 0x2d8], rbx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v14171;

    // 0x1417e7469: cmp edi, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7472: mov dword ptr [rbp - 0x28c], ecx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x1417e747d: cmp edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7484: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v14297;

    // 0x1417e749d: mov qword ptr [rbp - 0x2e0], r8
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v14080;

    // 0x1417e74f9: mov dword ptr [rbp - 0x294], edi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x1417e7511: cmp dword ptr [rbp - 0x178], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e751a: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1417e752c: cmp esi, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e759b: mov dword ptr [rbp - 0x110], edx
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1417e75aa: mov dword ptr [rbp - 0xf0], r14d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1417e75bc: mov dword ptr [rbp - 0x290], r8d
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x1417e75c9: mov dword ptr [rbp - 0x50], r8d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1417e75d5: mov dword ptr [rbp - 0x58], r8d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1417e75e2: cmp r12d, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e75f5: cmp dword ptr [rbp - 0x100], 0xb7a1f3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7645: mov dword ptr [rbp - 0x108], edx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1417e766a: mov dword ptr [rbp - 0xf8], edx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1417e7688: mov dword ptr [rbp - 0x178], ecx
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1417e7691: mov qword ptr [rbp - 0x188], r9
    *(uint64_t*)0x7fff001feca8 = v14834;

    // 0x1417e76a6: cmp ecx, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e76c0: mov dword ptr [rbp - 0x100], edx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x29;

    // 0x1417e76d6: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v15122;

    // 0x1417e76e6: cmp dword ptr [rbp - 0xa0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7727: cmp dword ptr [rbp - 0x1b8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7735: cmp dword ptr [rbp - 0x1c0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7740: cmp dword ptr [rbp - 0x1a8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e775a: cmp dword ptr [rbp - 0xe4], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7765: cmp dword ptr [rbp - 0x1a0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e777d: cmp dword ptr [rbp - 0x1e8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7796: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e77a9: mov dword ptr [rbp - 8], ebx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1417e77b5: add dword ptr [rbp - 0x200], ecx
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1417e77cc: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e77d5: mov dword ptr [rbp - 0x30], r9d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1417e77db: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e77e2: cmp dword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e77f1: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1417e7814: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e781d: mov dword ptr [rbp - 0x60], r9d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1417e7823: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e782b: cmp dword ptr [rbp - 0x38], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e783c: add dword ptr [rbp - 0x208], r8d
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1417e784e: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7856: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1417e785b: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7862: cmp dword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e7879: cmp dword ptr [rbp - 0x210], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e788e: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e78a1: cmp dword ptr [rbp - 0xf8], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e78ae: cmp dword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e78c5: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e78df: cmp r10d, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e78ec: cmp dword ptr [rbp - 0x178], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e78fa: add dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1417e7911: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e792f: mov qword ptr [r13 + r12], r15
    *(uint8_t*)0x7fff001fecff = 0xe;
    *(uint8_t*)0x7fff001fecfe = 0xaf;
    *(uint8_t*)0x7fff001fecfd = 0xc1;
    *(uint8_t*)0x7fff001fecfc = 0xbc;
    *(uint8_t*)0x7fff001fecfb = 0x31;
    *(uint8_t*)0x7fff001fecfa = 0x9c;
    *(uint8_t*)0x7fff001fecf9 = 0xa3;
    *(uint64_t*)0x7fff001fecf8 = v16014;

    // 0x1417e79e7: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t330;
    *(uint8_t*)0x7fff001febc6 = t331;
    *(uint8_t*)0x7fff001febc5 = t332;
    *(uint8_t*)0x7fff001febc4 = t333;
    *(uint8_t*)0x7fff001febc3 = t334;
    *(uint8_t*)0x7fff001febc2 = t335;
    *(uint8_t*)0x7fff001febc1 = t336;
    *(uint64_t*)0x7fff001febc0 = v16276;

    // 0x1417e7ab4: sub r10d, edx
    *(bytes<0>*)<sym> = t337;

    // 0x1417e7ab7: sub r10d, edi
    *(bytes<0>*)<sym> = t338;

    // 0x1417e7ad0: sub r10d, r11d
    *(bytes<0>*)<sym> = t339;

    // 0x1417e7ad3: add edi, r11d
    *(bytes<0>*)<sym> = t340;

    // 0x1417e7bdb: cmp r9, r10
    *(bytes<0>*)<sym> = 0x140003dc3;

    // 0x1417e7bec: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v16923;

    // 0x1417e7bf7: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
    *(uint64_t*)0x7fff001fee48 = v16936;

    // 0x1417e7c03: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
    *(uint64_t*)0x7fff001fee70 = v16949;

    // 0x1417e7c0f: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v16962;

    // 0x1417e7c1b: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t355;
    *(uint8_t*)0x7fff001fee96 = t356;
    *(uint8_t*)0x7fff001fee95 = t357;
    *(uint8_t*)0x7fff001fee94 = t358;
    *(uint8_t*)0x7fff001fee93 = t359;
    *(uint8_t*)0x7fff001fee92 = t360;
    *(uint8_t*)0x7fff001fee91 = t361;
    *(uint64_t*)0x7fff001fee90 = v16975;

    // 0x1417e7c27: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t362;
    *(uint8_t*)0x7fff001feece = t363;
    *(uint8_t*)0x7fff001feecd = t364;
    *(uint8_t*)0x7fff001feecc = t365;
    *(uint8_t*)0x7fff001feecb = t366;
    *(uint8_t*)0x7fff001feeca = t367;
    *(uint8_t*)0x7fff001feec9 = t368;
    *(uint64_t*)0x7fff001feec8 = v16988;

    // 0x1417e7c36: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v17001;

    // 0x1417e7c45: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v17014;

    // 0x1417e7c54: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17027;

    // 0x1417e7c63: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v17040;

    // 0x1417e7c72: mov qword ptr [r12 + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v17053;

    // 0x1417e7c81: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
    *(uint64_t*)0x7fff001fef60 = v17066;

    // 0x1417e7c90: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t390;
    *(uint8_t*)0x7fff001fef96 = t391;
    *(uint8_t*)0x7fff001fef95 = t392;
    *(uint8_t*)0x7fff001fef94 = t393;
    *(uint8_t*)0x7fff001fef93 = t394;
    *(uint8_t*)0x7fff001fef92 = t395;
    *(uint8_t*)0x7fff001fef91 = t396;
    *(uint64_t*)0x7fff001fef90 = v17079;

    // 0x1417e7c9f: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
    *(uint64_t*)0x7fff001fef98 = v17092;

    // 0x1417e7cae: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
    *(uint64_t*)0x7fff001fefb0 = v17105;

    // 0x1417e7cb6: mov dword ptr [r12 + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = t411;
    *(uint8_t*)0x7fff001fefda = t412;
    *(uint8_t*)0x7fff001fefd9 = t413;
    *(uint32_t*)0x7fff001fefd8 = v16563;

    // 0x1417e7cbe: mov dword ptr [r12 + 0x19c], r8d
    *(uint32_t*)0x7fff001fefdc = 0x40328e3c;

    // 0x1417e7cf2: mov dword ptr [r12 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x1417e7d26: mov dword ptr [r12 + 0x1a4], edi
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x46;
    *(uint8_t*)0x7fff001fefe5 = 0xdb;
    *(uint8_t*)0x7fff001fefe4 = 0xf9;
    *(uint32_t*)0x7fff001fefe4 = 0x4046dbf9;

    // 0x1417e7d6c: mov dword ptr [r12 + 0x1a8], esi
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x1417e7d83: mov dword ptr [r12 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint32_t*)0x7fff001fefec = 0x1;

    // 0x1403ae5d0: xchg dword ptr [rbx], eax
    *(uint8_t*)0x140328e3f = t411;
    *(uint8_t*)0x140328e3e = t412;
    *(uint8_t*)0x140328e3d = t413;
    *(uint8_t*)0x140328e3c = t414;
    *(uint32_t*)0x140328e3c = v16563;

    // 0x1403ae5d2: mov dword ptr [r12 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint32_t*)0x7fff001fefd8 = 0x1;

    // 0x1424e7424: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xcc;
    *(uint8_t*)0x7fff001fee46 = 0xf4;
    *(uint8_t*)0x7fff001fee45 = 0x8b;
    *(uint8_t*)0x7fff001fee44 = 0xec;
    *(uint8_t*)0x7fff001fee43 = 0xd2;
    *(uint8_t*)0x7fff001fee42 = 0x6a;
    *(uint8_t*)0x7fff001fee41 = 0xba;
    *(uint64_t*)0x7fff001fee40 = v17624;

    // 0x1424e7435: mov qword ptr [r12 + 0x19c], rdx
    *(uint8_t*)0x7fff001fefe3 = 0xb6;
    *(uint8_t*)0x7fff001fefe2 = 0x6c;
    *(uint8_t*)0x7fff001fefe1 = 0xd7;
    *(uint8_t*)0x7fff001fefe0 = 0x4a;
    *(uint8_t*)0x7fff001fefdf = 0xd4;
    *(uint8_t*)0x7fff001fefde = 0xe2;
    *(uint8_t*)0x7fff001fefdd = 0x7c;
    *(uint64_t*)0x7fff001fefdc = v17645;

    // 0x140cf1acd: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x46;
    *(uint8_t*)0x7fff001fee31 = 0xdb;
    *(uint64_t*)0x7fff001fee30 = v17597;

    // 0x140cf1ae0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v17706;

    // 0x140cf1b0e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5eab2efc3b0b2459;

    // 0x140cf1b15: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v17749;

    // 0x140cf1b25: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5eab2efc3b0b245a;

    // 0x140cf1b2c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v17779;

    // 0x140cf1b3d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v17794;

    // 0x140cf1be2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf20d665bb28f607a;

    // 0x140cf1be9: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v18005;

    // 0x140cf1bf3: mov dword ptr [rbp - 0x158], ebx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x140cf1c06: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17719;

    // 0x140cf1c2f: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v17960;

    // 0x140cf1c45: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1e5b69b6c47603ca;

    // 0x140cf1c4c: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18131;

    // 0x140cf1c5a: mov dword ptr [rbp - 0x15c], edi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x140cf1c9e: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5be03ce547664c57;

    // 0x140cf1ca5: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xcc;
    *(uint8_t*)0x7fff001fec96 = 0xf4;
    *(uint8_t*)0x7fff001fec95 = 0x8b;
    *(uint8_t*)0x7fff001fec94 = 0xec;
    *(uint8_t*)0x7fff001fec93 = 0xd2;
    *(uint8_t*)0x7fff001fec92 = 0x6a;
    *(uint8_t*)0x7fff001fec91 = 0xba;
    *(uint64_t*)0x7fff001fec90 = v18237;

    // 0x140cf1cb1: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t415;
    *(uint8_t*)0x7fff001fed16 = t416;
    *(uint8_t*)0x7fff001fed15 = t417;
    *(uint8_t*)0x7fff001fed14 = t418;
    *(uint8_t*)0x7fff001fed13 = t419;
    *(uint8_t*)0x7fff001fed12 = t420;
    *(uint8_t*)0x7fff001fed11 = t421;
    *(uint64_t*)0x7fff001fed10 = v18250;

    // 0x140cf1cbd: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v18263;

    // 0x140cf1ccc: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3d;
    *(uint64_t*)0x7fff001feca0 = v18276;

    // 0x140cf1cdb: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18289;

    // 0x140cf1cea: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = t422;
    *(uint8_t*)0x7fff001fec1e = t423;
    *(uint8_t*)0x7fff001fec1d = t424;
    *(uint8_t*)0x7fff001fec1c = t425;
    *(uint8_t*)0x7fff001fec1b = t426;
    *(uint8_t*)0x7fff001fec1a = t427;
    *(uint8_t*)0x7fff001fec19 = t428;
    *(uint64_t*)0x7fff001fec18 = v18302;

    // 0x140cf1cf9: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = t429;
    *(uint8_t*)0x7fff001fec16 = t430;
    *(uint8_t*)0x7fff001fec15 = t431;
    *(uint8_t*)0x7fff001fec14 = t432;
    *(uint8_t*)0x7fff001fec13 = t433;
    *(uint8_t*)0x7fff001fec12 = t434;
    *(uint8_t*)0x7fff001fec11 = t435;
    *(uint64_t*)0x7fff001fec10 = v18315;

    // 0x140cf1d0e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v18330;

    // 0x140cf1d19: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v18343;

    // 0x140cf1d25: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x140cf1d4e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdf292be7c19697a0;

    // 0x140cf1d55: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v18403;

    // 0x140cf1d83: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v18463;

    // 0x140cf1dcf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v18543;

    // 0x140cf1e5e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v18690;

    // 0x140cf1ea1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18766;

    // 0x140cf1ee7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18844;

    // 0x140cf1f1c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v18888;

    // 0x140cf1f56: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff077 = 0x82;
    *(uint8_t*)0x7fff001ff076 = 0x67;
    *(uint8_t*)0x7fff001ff075 = 0x4e;
    *(uint8_t*)0x7fff001ff074 = 0x5a;
    *(uint8_t*)0x7fff001ff073 = 0xdd;
    *(uint8_t*)0x7fff001ff072 = 0x99;
    *(uint8_t*)0x7fff001ff071 = 0x9d;
    *(uint64_t*)0x7fff001ff070 = v18920;

    // 0x140cf1f78: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v18928;

    // 0x140cf1f7f: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v18583;

    // 0x140cf1f96: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v18678;

    // 0x140cf1fea: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19171;

    // 0x140cf2013: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19158;

    // 0x140cf202f: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v16921;

    // 0x140cf2054: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf205b: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2083: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2094: mov dword ptr [rcx + r8], esi
    *(uint8_t*)0x7fff001ff07b = 0xc;
    *(uint8_t*)0x7fff001ff07a = 0x8b;
    *(uint8_t*)0x7fff001ff079 = 0xc6;
    *(uint8_t*)0x7fff001ff078 = 0xf7;
    *(uint32_t*)0x7fff001ff078 = 0xc8bc6f7;

    // 0x140cf2098: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xc3ec3;

    // 0x140cf20ba: mov dword ptr [rcx + rdi], eax
    *(uint8_t*)0x7fff001ff07f = 0x4f;
    *(uint8_t*)0x7fff001ff07e = 0x8c;
    *(uint8_t*)0x7fff001ff07d = 0x3e;
    *(uint8_t*)0x7fff001ff07c = 0xc3;
    *(uint32_t*)0x7fff001ff07c = 0x4f8c3ec3;

    // 0x140cf2103: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0xb6;
    *(uint8_t*)0x7fff001fecc6 = 0x6c;
    *(uint8_t*)0x7fff001fecc5 = 0xd7;
    *(uint8_t*)0x7fff001fecc4 = 0x4a;
    *(uint8_t*)0x7fff001fecc3 = 0xd4;
    *(uint8_t*)0x7fff001fecc2 = 0xe2;
    *(uint8_t*)0x7fff001fecc1 = 0x7c;
    *(uint64_t*)0x7fff001fecc0 = v18478;

    // 0x140cf2130: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xaf;
    *(uint8_t*)0x7fff001fedda = 0x34;
    *(uint8_t*)0x7fff001fedd9 = 0xab;
    *(uint64_t*)0x7fff001fedd8 = v19587;

    // 0x140cf2174: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf217b: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x4ab44;

    // 0x140cf2198: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffee9f8;

    // 0x140cf219e: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x2df17;

    // 0x140cf21bf: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff083 = 0x91;
    *(uint8_t*)0x7fff001ff082 = 0x96;
    *(uint8_t*)0x7fff001ff081 = 0x74;
    *(uint8_t*)0x7fff001ff080 = 0x53;
    *(uint32_t*)0x7fff001ff080 = 0x91967453;

    // 0x140cf225e: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2265: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2287: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2292: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf22b3: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff087 = 0x94;
    *(uint8_t*)0x7fff001ff086 = 0x5d;
    *(uint8_t*)0x7fff001ff085 = 0x2f;
    *(uint8_t*)0x7fff001ff084 = 0xa7;
    *(uint32_t*)0x7fff001ff084 = 0x945d2fa7;

    // 0x140cf22fa: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xbb;
    *(uint8_t*)0x7fff001fee26 = 0x3e;
    *(uint8_t*)0x7fff001fee25 = 0xba;
    *(uint8_t*)0x7fff001fee24 = 0x55;
    *(uint64_t*)0x7fff001fee20 = v20270;

    // 0x140cf2330: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v20356;

    // 0x140cf234c: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2353: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x2b067;

    // 0x140cf23e6: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20584;

    // 0x140cf23fc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf11e5cb21ebdfe7;

    // 0x140cf2431: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x10;
    *(uint8_t*)0x7fff001fedce = 0x5b;
    *(uint8_t*)0x7fff001fedcd = 0xc5;
    *(uint8_t*)0x7fff001fedcc = 0x7;
    *(uint64_t*)0x7fff001fedc8 = v20580;

    // 0x140cf2441: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc5faee4c566a8812;

    // 0x140cf244a: mov dword ptr [rbp - 0x150], ebx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140cf248b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc7c26e43f405d0f1;

    // 0x140cf2495: mov dword ptr [rbp - 0x14c], esi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x140cf24c7: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v20850;

    // 0x140cf2572: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x92;
    *(uint8_t*)0x7fff001fec36 = 0x75;
    *(uint8_t*)0x7fff001fec35 = 0x24;
    *(uint8_t*)0x7fff001fec34 = 0x95;
    *(uint8_t*)0x7fff001fec33 = 0x9c;
    *(uint8_t*)0x7fff001fec32 = 0x95;
    *(uint8_t*)0x7fff001fec31 = 0x11;
    *(uint64_t*)0x7fff001fec30 = v21047;

    // 0x140cf261a: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x52;
    *(uint8_t*)0x7fff001fec3e = 0x2f;
    *(uint8_t*)0x7fff001fec3d = 0xf;
    *(uint8_t*)0x7fff001fec3c = 0xc6;
    *(uint8_t*)0x7fff001fec3b = 0x12;
    *(uint8_t*)0x7fff001fec3a = 0x5a;
    *(uint8_t*)0x7fff001fec39 = 0xbe;
    *(uint64_t*)0x7fff001fec38 = v21225;

    // 0x140cf26d0: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v21440;

    // 0x140cf26da: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x4c;
    *(uint8_t*)0x7fff001fec26 = 0x28;
    *(uint8_t*)0x7fff001fec25 = 0x4c;
    *(uint8_t*)0x7fff001fec24 = 0xd4;
    *(uint8_t*)0x7fff001fec23 = 0xf4;
    *(uint8_t*)0x7fff001fec22 = 0x55;
    *(uint8_t*)0x7fff001fec21 = 0x7f;
    *(uint64_t*)0x7fff001fec20 = v21455;

    // 0x140cf272f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d5b1beb76a8a65d;

    // 0x140cf273f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v21571;

    // 0x140cf27bd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21720;

    // 0x140cf27d4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x34437aab90b7fa99;

    // 0x140cf2818: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7722f6207e9d53c5;

    // 0x140cf2858: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x893ceb3e00502ade;

    // 0x140cf286b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v21926;

    // 0x140cf28eb: mov qword ptr [rbp - 0x208], r11
    *(uint8_t*)0x7fff001fec2f = 0x2;
    *(uint8_t*)0x7fff001fec2e = 0x36;
    *(uint8_t*)0x7fff001fec2d = 0x25;
    *(uint8_t*)0x7fff001fec2c = 0x57;
    *(uint8_t*)0x7fff001fec2b = 0x9c;
    *(uint8_t*)0x7fff001fec2a = 0x41;
    *(uint8_t*)0x7fff001fec29 = 0x69;
    *(uint64_t*)0x7fff001fec28 = v22081;

    // 0x140cf2971: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22237;

    // 0x140cf2992: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22280;

    // 0x140cf29aa: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x518fbdb6188641e4;

    // 0x140cf29f9: mov dword ptr [rcx + rdx], edi
    *(uint8_t*)0x7fff001ff08b = 0xa8;
    *(uint8_t*)0x7fff001ff08a = 0xa2;
    *(uint8_t*)0x7fff001ff089 = 0xb0;
    *(uint8_t*)0x7fff001ff088 = 0x67;
    *(uint32_t*)0x7fff001ff088 = 0xa8a2b067;

    // 0x140cf2a12: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x58fcd95ac20131ef;

    // 0x140cf2a55: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa42dc406f5e01ffc;

    // 0x140cf2aa6: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0x7f;
    *(uint8_t*)0x7fff001fec46 = 0xcc;
    *(uint8_t*)0x7fff001fec45 = 0x13;
    *(uint8_t*)0x7fff001fec44 = 0x24;
    *(uint8_t*)0x7fff001fec43 = 0x4c;
    *(uint8_t*)0x7fff001fec42 = 0xde;
    *(uint8_t*)0x7fff001fec41 = 0x3c;
    *(uint64_t*)0x7fff001fec40 = v22567;

    // 0x140cf2afa: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0x2a;
    *(uint8_t*)0x7fff001fec4e = 0xbc;
    *(uint8_t*)0x7fff001fec4d = 0x8;
    *(uint8_t*)0x7fff001fec4c = 0x4d;
    *(uint8_t*)0x7fff001fec4b = 0x68;
    *(uint8_t*)0x7fff001fec4a = 0x8b;
    *(uint8_t*)0x7fff001fec49 = 0xc4;
    *(uint64_t*)0x7fff001fec48 = v22672;

    // 0x140cf2b0a: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v22516;

    // 0x140cf2b53: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22785;

    // 0x140cf2b5d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x5d;
    *(uint8_t*)0x7fff001fed4e = 0xdb;
    *(uint8_t*)0x7fff001fed4d = 0x68;
    *(uint8_t*)0x7fff001fed4c = 0x79;
    *(uint8_t*)0x7fff001fed4b = 0xe4;
    *(uint8_t*)0x7fff001fed4a = 0x9e;
    *(uint8_t*)0x7fff001fed49 = 0x99;
    *(uint64_t*)0x7fff001fed48 = v22809;

    // 0x140cf2bb3: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v22923;

    // 0x140cf2bbd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t436;
    *(uint8_t*)0x7fff001fed16 = t437;
    *(uint8_t*)0x7fff001fed15 = t438;
    *(uint8_t*)0x7fff001fed14 = t439;
    *(uint8_t*)0x7fff001fed13 = t440;
    *(uint8_t*)0x7fff001fed12 = t441;
    *(uint8_t*)0x7fff001fed11 = t442;
    *(uint64_t*)0x7fff001fed10 = v22945;

    // 0x140cf2be0: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v22989;

    // 0x140cf2c0d: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xf0;
    *(uint64_t*)0x7fff001fec68 = v23032;

    // 0x140cf2c23: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v23053;

    // 0x140cf2c6f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v23165;

    // 0x140cf2c96: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v23240;

    // 0x140cf2cab: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v23291;

    // 0x140cf2d14: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23461;

    // 0x140cf2d18: and dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140cf2d22: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23493;

    // 0x140cf2d26: and dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140cf2d33: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v23525;

    // 0x140cf2d3a: mov dword ptr [rbp - 0x68], r12d
    *(uint8_t*)0x7fff001fedcb = 0x2f;
    *(uint8_t*)0x7fff001fedca = 0x34;
    *(uint8_t*)0x7fff001fedc9 = 0xab;
    *(uint32_t*)0x7fff001fedc8 = 0x2f34ab44;

    // 0x140cf2d40: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x140cf2d45: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v23571;

    // 0x140cf2d4e: mov dword ptr [rbp - 0x24], edi
    *(uint8_t*)0x7fff001fee0f = 0x2f;
    *(uint8_t*)0x7fff001fee0e = 0x34;
    *(uint8_t*)0x7fff001fee0d = 0xab;
    *(uint8_t*)0x7fff001fee0c = 0x44;
    *(uint32_t*)0x7fff001fee0c = 0x2f34ab44;

    // 0x140cf2d54: mov dword ptr [rbp - 0x148], r8d
    *(uint8_t*)0x7fff001feceb = 0x53;
    *(uint8_t*)0x7fff001fecea = 0x5b;
    *(uint8_t*)0x7fff001fece9 = 0x22;
    *(uint32_t*)0x7fff001fece8 = 0x535b22b3;

    // 0x140cf2d5d: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0xb;
    *(uint8_t*)0x7fff001fec8a = 0x12;
    *(uint8_t*)0x7fff001fec89 = 0xdc;
    *(uint64_t*)0x7fff001fec88 = v23617;

    // 0x140cf2d6c: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v23637;

    // 0x140cf2d7a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23657;

    // 0x140cf2d82: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v23675;

    // 0x140cf2d8f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v23695;

    // 0x140cf2da0: mov dword ptr [rbp - 0xc8], edi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140cf2dbd: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v23759;

    // 0x140cf2dd5: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2ddf: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2de5: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140cf2ded: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140cf2df6: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23779;

    // 0x140cf2e09: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x140cf2e11: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e1d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e31: mov dword ptr [rbp - 0x144], r9d
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x140cf2e40: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140cf2e45: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v23977;

    // 0x140cf2e60: mov dword ptr [rbp - 0x140], edx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140cf2e6d: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e81: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e87: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140cf2e8c: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e92: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v24085;

    // 0x140cf2eb2: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v24005;
```
