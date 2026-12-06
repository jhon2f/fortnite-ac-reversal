# Devirtualized pseudocode — chain driver_1403dc12c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dc12c` |
| seed | `0x924018435a2fe8a1` |
| insns_emulated | `4000` |
| expected_insns | `2033` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd254aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1931 |
| raw mem_writes | 5465 |
| stmts after lifting | 7396 |
| constant-only writes before fold | 6195 |
| constant-only writes after fold  | 6195 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 5507 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd254ac
```

## CSE common sub-expressions

```
    t1 = (v3282 + v3317)
    t2 = (v5622 ^ v5618)
    t3 = (v5624 * v5618)
    t4 = (v5635 >> 0x3c)
    t5 = (v5644 >> 0x20)
    t6 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
    t7 = (v5653 ^ v5631)
    t8 = (v5670 * v5618)
    t9 = (v5683 ^ v5681)
   t10 = (v5685 * v5681)
   t11 = (v5696 >> 0x3c)
   t12 = (v5705 >> 0x20)
   t13 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t14 = (v5714 ^ v5692)
   t15 = (v5721 * v5681)
   t16 = (v5728 ^ v5677)
   t17 = (v5739 ^ v5732)
   t18 = (v5750 ^ v5748)
   t19 = (v5752 * v5748)
   t20 = (v5763 >> 0x3c)
   t21 = (v5772 >> 0x20)
   t22 = (v5774 >> (zext<64>(extract<7:0>(v5765)) & 0x3f))
   t23 = (v5781 ^ v5759)
   t24 = (v5788 * v5748)
   t25 = (v5795 ^ v5677)
   t26 = (v5806 ^ v5799)
   t27 = (v5808 | v5741)
   t28 = concat(extract<63:8>(v5741), ((v5872 == 1) ? 0x1 : 0x0))
   t29 = (v5878 ^ v5876)
   t30 = (v5880 * v5876)
   t31 = (v5891 >> 0x3c)
   t32 = (v5900 >> 0x20)
   t33 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
   t34 = concat(extract<63:8>(v5741), 0x0)
   t35 = (v5909 ^ v5887)
   t36 = (v5923 * v5876)
   t37 = (v5930 ^ v5677)
   t38 = concat(0x0, ((v5956 == 1) ? 0x1 : 0x0))
   t39 = (v5620 ^ v5960)
   t40 = (v5962 * v5960)
   t41 = (v5973 >> 0x3c)
   t42 = (v5982 >> 0x20)
   t43 = (v5984 >> (zext<64>(extract<7:0>(v5975)) & 0x3f))
   t44 = (v5991 ^ v5969)
   t45 = (v6007 * v5960)
   t46 = (v6014 ^ v5677)
   t47 = (v6059 + v6051)
   t48 = (v6275 + v6267)
   t49 = (v6488 * v3230)
   t50 = (v6498 * v6500)
   t51 = (v6510 * v3256)
   t52 = (v6548 + v6500)
   t53 = (v6550 - v6558)
   t54 = (v6558 + v3297)
   t55 = (v6580 + v6572)
   t56 = (v11703 * v11705)
   t57 = (v11705 + v11711)
   t58 = (v11713 + v11695)
   t59 = (v11695 - v11727)
   t60 = (v11731 + v11711)
   t61 = (v11707 + v11739)
   t62 = (v11715 - v11727)
   t63 = (v11775 - v11777)
   t64 = (v11727 + v11911)
   t65 = (v11971 + v11963)
   t66 = concat(extract<63:8>(v12319), 0x0)
   t67 = (v13467 * v13465)
   t68 = (v13473 >> 0x20)
   t69 = (v13482 >> 0x3c)
   t70 = (v13475 >> (zext<64>(extract<7:0>(v13484)) & 0x3f))
   t71 = (v13491 ^ v13469)
   t72 = (v13500 * v13465)
   t73 = (v13507 ^ v13461)
   t74 = (v13532 * v13511)
   t75 = -(v13534)
   t76 = (v13550 * v13511)
   t77 = (v13556 ^ v13461)
   t78 = (v13558 ^ v13552)
   t79 = (v13572 * v13511)
   t80 = (v13578 - v13574)
   t81 = extract<63:56>(v2048)
   t82 = extract<55:48>(v2048)
   t83 = extract<47:40>(v2048)
   t84 = extract<39:32>(v2048)
   t85 = extract<31:24>(v2048)
   t86 = extract<23:16>(v2048)
   t87 = extract<15:8>(v2048)
   t88 = extract<63:56>(v2050)
   t89 = extract<55:48>(v2050)
   t90 = extract<47:40>(v2050)
   t91 = extract<39:32>(v2050)
   t92 = extract<31:24>(v2050)
   t93 = extract<23:16>(v2050)
   t94 = extract<15:8>(v2050)
   t95 = extract<63:56>(v2054)
   t96 = extract<55:48>(v2054)
   t97 = extract<47:40>(v2054)
   t98 = extract<39:32>(v2054)
   t99 = extract<31:24>(v2054)
  t100 = extract<23:16>(v2054)
  t101 = extract<15:8>(v2054)
  t102 = extract<63:56>(v2058)
  t103 = extract<55:48>(v2058)
  t104 = extract<47:40>(v2058)
  t105 = extract<39:32>(v2058)
  t106 = extract<31:24>(v2058)
  t107 = extract<23:16>(v2058)
  t108 = extract<15:8>(v2058)
  t109 = extract<63:56>(v2056)
  t110 = extract<55:48>(v2056)
  t111 = extract<47:40>(v2056)
  t112 = extract<39:32>(v2056)
  t113 = extract<31:24>(v2056)
  t114 = extract<23:16>(v2056)
  t115 = extract<15:8>(v2056)
  t116 = extract<63:56>(v2051)
  t117 = extract<55:48>(v2051)
  t118 = extract<47:40>(v2051)
  t119 = extract<39:32>(v2051)
  t120 = extract<31:24>(v2051)
  t121 = extract<23:16>(v2051)
  t122 = extract<15:8>(v2051)
  t123 = extract<63:56>(v2053)
  t124 = extract<55:48>(v2053)
  t125 = extract<47:40>(v2053)
  t126 = extract<39:32>(v2053)
  t127 = extract<31:24>(v2053)
  t128 = extract<23:16>(v2053)
  t129 = extract<15:8>(v2053)
  t130 = extract<63:56>(v2055)
  t131 = extract<55:48>(v2055)
  t132 = extract<47:40>(v2055)
  t133 = extract<39:32>(v2055)
  t134 = extract<31:24>(v2055)
  t135 = extract<23:16>(v2055)
  t136 = extract<15:8>(v2055)
  t137 = extract<63:56>(v2057)
  t138 = extract<55:48>(v2057)
  t139 = extract<47:40>(v2057)
  t140 = extract<39:32>(v2057)
  t141 = extract<31:24>(v2057)
  t142 = extract<23:16>(v2057)
  t143 = extract<15:8>(v2057)
  t144 = extract<63:56>(v2403)
  t145 = extract<55:48>(v2403)
  t146 = extract<47:40>(v2403)
  t147 = extract<39:32>(v2403)
  t148 = extract<31:24>(v2403)
  t149 = extract<23:16>(v2403)
  t150 = extract<15:8>(v2403)
  t151 = extract<63:56>(v2059)
  t152 = extract<55:48>(v2059)
  t153 = extract<47:40>(v2059)
  t154 = extract<39:32>(v2059)
  t155 = extract<31:24>(v2059)
  t156 = extract<23:16>(v2059)
  t157 = extract<15:8>(v2059)
  t158 = extract<63:56>(v2049)
  t159 = extract<55:48>(v2049)
  t160 = extract<47:40>(v2049)
  t161 = extract<39:32>(v2049)
  t162 = extract<31:24>(v2049)
  t163 = extract<23:16>(v2049)
  t164 = extract<15:8>(v2049)
  t165 = extract<63:56>(v3230)
  t166 = extract<55:48>(v3230)
  t167 = extract<47:40>(v3230)
  t168 = extract<39:32>(v3230)
  t169 = extract<31:24>(v3230)
  t170 = extract<23:16>(v3230)
  t171 = extract<15:8>(v3230)
  t172 = extract<63:56>(v3243)
  t173 = extract<55:48>(v3243)
  t174 = extract<47:40>(v3243)
  t175 = extract<39:32>(v3243)
  t176 = extract<31:24>(v3243)
  t177 = extract<23:16>(v3243)
  t178 = extract<15:8>(v3243)
  t179 = extract<63:56>(v3256)
  t180 = extract<55:48>(v3256)
  t181 = extract<47:40>(v3256)
  t182 = extract<39:32>(v3256)
  t183 = extract<31:24>(v3256)
  t184 = extract<23:16>(v3256)
  t185 = extract<15:8>(v3256)
  t186 = extract<63:56>(v3269)
  t187 = extract<55:48>(v3269)
  t188 = extract<47:40>(v3269)
  t189 = extract<39:32>(v3269)
  t190 = extract<31:24>(v3269)
  t191 = extract<23:16>(v3269)
  t192 = extract<15:8>(v3269)
  t193 = extract<63:56>(v3336)
  t194 = extract<55:48>(v3336)
  t195 = extract<47:40>(v3336)
  t196 = extract<39:32>(v3336)
  t197 = extract<31:24>(v3336)
  t198 = extract<23:16>(v3336)
  t199 = extract<15:8>(v3336)
  t200 = (v5934 - v5941)
  t201 = extract<63:56>(v6147)
  t202 = extract<55:48>(v6147)
  t203 = extract<47:40>(v6147)
  t204 = extract<39:32>(v6147)
  t205 = extract<31:24>(v6147)
  t206 = extract<23:16>(v6147)
  t207 = extract<15:8>(v6147)
  t208 = extract<63:56>(v6277)
  t209 = extract<55:48>(v6277)
  t210 = extract<47:40>(v6277)
  t211 = extract<39:32>(v6277)
  t212 = extract<31:24>(v6277)
  t213 = extract<23:16>(v6277)
  t214 = extract<15:8>(v6277)
  t215 = extract<63:56>(v6590)
  t216 = extract<55:48>(v6590)
  t217 = extract<47:40>(v6590)
  t218 = extract<39:32>(v6590)
  t219 = extract<31:24>(v6590)
  t220 = extract<23:16>(v6590)
  t221 = extract<15:8>(v6590)
  t222 = extract<63:56>(v6663)
  t223 = extract<55:48>(v6663)
  t224 = extract<47:40>(v6663)
  t225 = extract<39:32>(v6663)
  t226 = extract<31:24>(v6663)
  t227 = extract<23:16>(v6663)
  t228 = extract<15:8>(v6663)
  t229 = extract<63:56>(v6682)
  t230 = extract<55:48>(v6682)
  t231 = extract<47:40>(v6682)
  t232 = extract<39:32>(v6682)
  t233 = extract<31:24>(v6682)
  t234 = extract<23:16>(v6682)
  t235 = extract<15:8>(v6682)
  t236 = extract<63:56>(v6701)
  t237 = extract<55:48>(v6701)
  t238 = extract<47:40>(v6701)
  t239 = extract<39:32>(v6701)
  t240 = extract<31:24>(v6701)
  t241 = extract<23:16>(v6701)
  t242 = extract<15:8>(v6701)
  t243 = extract<63:56>(v6841)
  t244 = extract<55:48>(v6841)
  t245 = extract<47:40>(v6841)
  t246 = extract<39:32>(v6841)
  t247 = extract<31:24>(v6841)
  t248 = extract<23:16>(v6841)
  t249 = extract<15:8>(v6841)
  t250 = extract<63:56>(v6881)
  t251 = extract<55:48>(v6881)
  t252 = extract<47:40>(v6881)
  t253 = extract<39:32>(v6881)
  t254 = extract<31:24>(v6881)
  t255 = extract<23:16>(v6881)
  t256 = extract<15:8>(v6881)
  t257 = extract<63:56>(v6894)
  t258 = extract<55:48>(v6894)
  t259 = extract<47:40>(v6894)
  t260 = extract<39:32>(v6894)
  t261 = extract<31:24>(v6894)
  t262 = extract<23:16>(v6894)
  t263 = extract<15:8>(v6894)
  t264 = extract<63:56>(v7005)
  t265 = extract<55:48>(v7005)
  t266 = extract<47:40>(v7005)
  t267 = extract<39:32>(v7005)
  t268 = extract<31:24>(v7005)
  t269 = extract<23:16>(v7005)
  t270 = extract<15:8>(v7005)
  t271 = extract<63:56>(v7033)
  t272 = extract<55:48>(v7033)
  t273 = extract<47:40>(v7033)
  t274 = extract<39:32>(v7033)
  t275 = extract<31:24>(v7033)
  t276 = extract<23:16>(v7033)
  t277 = extract<15:8>(v7033)
  t278 = extract<63:56>(v7063)
  t279 = extract<55:48>(v7063)
  t280 = extract<47:40>(v7063)
  t281 = extract<39:32>(v7063)
  t282 = extract<31:24>(v7063)
  t283 = extract<23:16>(v7063)
  t284 = extract<15:8>(v7063)
  t285 = extract<63:56>(v7076)
  t286 = extract<55:48>(v7076)
  t287 = extract<47:40>(v7076)
  t288 = extract<39:32>(v7076)
  t289 = extract<31:24>(v7076)
  t290 = extract<23:16>(v7076)
  t291 = extract<15:8>(v7076)
  t292 = extract<63:56>(v7089)
  t293 = extract<55:48>(v7089)
  t294 = extract<47:40>(v7089)
  t295 = extract<39:32>(v7089)
  t296 = extract<31:24>(v7089)
  t297 = extract<23:16>(v7089)
  t298 = extract<15:8>(v7089)
  t299 = extract<63:56>(v7102)
  t300 = extract<55:48>(v7102)
  t301 = extract<47:40>(v7102)
  t302 = extract<39:32>(v7102)
  t303 = extract<31:24>(v7102)
  t304 = extract<23:16>(v7102)
  t305 = extract<15:8>(v7102)
  t306 = extract<63:56>(v7061)
  t307 = extract<55:48>(v7061)
  t308 = extract<47:40>(v7061)
  t309 = extract<39:32>(v7061)
  t310 = extract<31:24>(v7061)
  t311 = extract<23:16>(v7061)
  t312 = extract<15:8>(v7061)
  t313 = extract<63:56>(v7059)
  t314 = extract<55:48>(v7059)
  t315 = extract<47:40>(v7059)
  t316 = extract<39:32>(v7059)
  t317 = extract<31:24>(v7059)
  t318 = extract<23:16>(v7059)
  t319 = extract<15:8>(v7059)
  t320 = extract<63:56>(v7018)
  t321 = extract<55:48>(v7018)
  t322 = extract<47:40>(v7018)
  t323 = extract<39:32>(v7018)
  t324 = extract<31:24>(v7018)
  t325 = extract<23:16>(v7018)
  t326 = extract<15:8>(v7018)
  t327 = extract<63:56>(v7429)
  t328 = extract<55:48>(v7429)
  t329 = extract<47:40>(v7429)
  t330 = extract<39:32>(v7429)
  t331 = extract<31:24>(v7429)
  t332 = extract<23:16>(v7429)
  t333 = extract<15:8>(v7429)
  t334 = extract<63:56>(v7495)
  t335 = extract<55:48>(v7495)
  t336 = extract<47:40>(v7495)
  t337 = extract<39:32>(v7495)
  t338 = extract<31:24>(v7495)
  t339 = extract<23:16>(v7495)
  t340 = extract<15:8>(v7495)
  t341 = extract<63:56>(v7634)
  t342 = extract<55:48>(v7634)
  t343 = extract<47:40>(v7634)
  t344 = extract<39:32>(v7634)
  t345 = extract<31:24>(v7634)
  t346 = extract<23:16>(v7634)
  t347 = extract<15:8>(v7634)
  t348 = extract<63:56>(v11890)
  t349 = extract<55:48>(v11890)
  t350 = extract<47:40>(v11890)
  t351 = extract<39:32>(v11890)
  t352 = extract<31:24>(v11890)
  t353 = extract<23:16>(v11890)
  t354 = extract<15:8>(v11890)
  t355 = extract<63:56>(v12319)
  t356 = extract<55:48>(v12319)
  t357 = extract<47:40>(v12319)
  t358 = extract<39:32>(v12319)
  t359 = extract<31:24>(v12319)
  t360 = extract<23:16>(v12319)
  t361 = extract<15:8>(v12319)
  t362 = extract<63:56>(v11985)
  t363 = extract<55:48>(v11985)
  t364 = extract<47:40>(v11985)
  t365 = extract<39:32>(v11985)
  t366 = extract<31:24>(v11985)
  t367 = extract<23:16>(v11985)
  t368 = extract<15:8>(v11985)
  t369 = extract<63:56>(v13339)
  t370 = extract<55:48>(v13339)
  t371 = extract<47:40>(v13339)
  t372 = extract<39:32>(v13339)
  t373 = extract<31:24>(v13339)
  t374 = extract<23:16>(v13339)
  t375 = extract<15:8>(v13339)
  t376 = extract<63:56>(v13347)
  t377 = extract<55:48>(v13347)
  t378 = extract<47:40>(v13347)
  t379 = extract<39:32>(v13347)
  t380 = extract<31:24>(v13347)
  t381 = extract<23:16>(v13347)
  t382 = extract<15:8>(v13347)
  t383 = extract<63:56>(v13379)
  t384 = extract<55:48>(v13379)
  t385 = extract<47:40>(v13379)
  t386 = extract<39:32>(v13379)
  t387 = extract<31:24>(v13379)
  t388 = extract<23:16>(v13379)
  t389 = extract<15:8>(v13379)
  t390 = extract<63:56>(v13377)
  t391 = extract<55:48>(v13377)
  t392 = extract<47:40>(v13377)
  t393 = extract<39:32>(v13377)
  t394 = extract<31:24>(v13377)
  t395 = extract<23:16>(v13377)
  t396 = extract<15:8>(v13377)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420df70f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142980b5c: mov rbp, rsp
    rbp = v2770;

    // 0x142980b66: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142980b6e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142980b88: mov r8, rdx
    r8 = v2813;

    // 0x142980b8b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142980bc4: mov rdi, r15
    rdi = v2817;

    // 0x142980bc7: xor rdi, rsi
    rdi = v2856;

    // 0x142980bce: mov rcx, rdi
    rcx = v2867;

    // 0x142980bd5: mov r9, rdi
    r9 = v2867;

    // 0x142980be3: mov r11, r8
    r11 = v2815;

    // 0x142980bfb: mov rdi, r15
    rdi = v2817;

    // 0x142980bfe: xor rdi, rsi
    rdi = v2924;

    // 0x142980c05: mov rcx, rdi
    rcx = v2935;

    // 0x142980c0c: mov r8, rdi
    r8 = v2935;

    // 0x142980c20: mov r14, r9
    r14 = v2920;

    // 0x142980c3a: mov r8, r15
    r8 = v2817;

    // 0x142980c3d: xor r8, rsi
    r8 = v2993;

    // 0x142980c44: mov rcx, r8
    rcx = v3004;

    // 0x142980c4b: mov r9, r8
    r9 = v3004;

    // 0x142980c83: mov r8, r15
    r8 = v2817;

    // 0x142980c86: xor r8, rdi
    r8 = v3087;

    // 0x142980c8d: mov rcx, r8
    rcx = v3098;

    // 0x142980c94: mov r9, r8
    r9 = v3098;

    // 0x142980ca9: mov rcx, r9
    rcx = v3134;

    // 0x142980cbc: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142980cce: mov rsi, rcx
    rsi = v3185;

    // 0x142980ce3: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142980cf2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142980cfe: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142980d0a: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142980d16: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142980d22: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142980d53: add rsi, rcx
    rsi = t1;

    // 0x142980d7d: mov rsi, rdx
    rsi = v3386;

    // 0x142980dbc: add rbx, rdx
    rbx = v2828;

    // 0x142980dc3: sub rcx, rdx
    rcx = v3448;

    // 0x142980dd3: mov rcx, rax
    rcx = v3489;

    // 0x142980ddb: mov rsi, r15
    rsi = v2817;

    // 0x142980de1: mov rdx, rsi
    rdx = v3501;

    // 0x142980de4: mov r9, rsi
    r9 = v3501;

    // 0x142980e01: mov r8, r11
    r8 = v3554;

    // 0x142980e13: add r8, rax
    r8 = v3567;

    // 0x142980e24: mov rcx, r12
    rcx = v3601;

    // 0x142980e2b: add rcx, r8
    rcx = v3582;

    // 0x142980e74: mov rdi, rax
    rdi = v3631;

    // 0x142980f68: mov r13, qword ptr [rbp - 0x30]
    r13 = v3501;

    // 0x142980f6c: mov r14, r13
    r14 = v4132;

    // 0x142980f72: mov r12, r13
    r12 = v4132;

    // 0x142980f83: mov rcx, rdx
    rcx = v4159;

    // 0x142980f91: mov rax, r15
    rax = v4172;

    // 0x142980f9f: add rax, r8
    rax = v4185;

    // 0x142980fa2: mov rsi, rax
    rsi = v4189;

    // 0x142980fa5: add rax, rcx
    rax = v4165;

    // 0x142980ffe: mov r14, r13
    r14 = v4132;

    // 0x142981012: mov rdx, r9
    rdx = v4214;

    // 0x1429810a3: mov r8, rdx
    r8 = v4639;

    // 0x1429810b7: mov r11, r13
    r11 = v4132;

    // 0x1429810ba: mov rdx, r13
    rdx = v4132;

    // 0x1429810bd: xor rdx, rax
    rdx = v4659;

    // 0x1429810c4: mov rcx, rdx
    rcx = v4672;

    // 0x1429810cb: mov rsi, rdx
    rsi = v4672;

    // 0x1429810e7: mov r13, qword ptr [rbp - 0x10]
    r13 = v4112;

    // 0x1429810f7: add r8, r13
    r8 = v4730;

    // 0x142981118: mov r12, qword ptr [rbp - 0x90]
    r12 = v2794;

    // 0x142981130: mov r9, r11
    r9 = v4661;

    // 0x142981133: xor r9, rsi
    r9 = v4798;

    // 0x14298113a: mov rcx, r9
    rcx = v4809;

    // 0x142981141: mov rdx, r9
    rdx = v4809;

    // 0x14298115c: mov r10, r11
    r10 = v4661;

    // 0x14298115f: mov r13, r11
    r13 = v4661;

    // 0x142981162: xor r10, rsi
    r10 = v4849;

    // 0x142981169: mov rcx, r10
    rcx = v4862;

    // 0x142981170: mov r9, r10
    r9 = v4862;

    // 0x14298119b: mov r10, r11
    r10 = v4661;

    // 0x14298119e: xor r10, rdx
    r10 = v4918;

    // 0x1429811a5: mov rcx, r10
    rcx = v4929;

    // 0x1429811ac: mov r11, r10
    r11 = v4929;

    // 0x1429811e3: sub rbx, rax
    rbx = v5005;

    // 0x1429811fa: mov r10, r13
    r10 = v4853;

    // 0x1429811fd: xor r10, rsi
    r10 = v5028;

    // 0x142981204: mov rcx, r10
    rcx = v5039;

    // 0x14298120b: mov r11, r10
    r11 = v5039;

    // 0x142981215: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3460;

    // 0x142981219: mov r15, qword ptr [rbp - 0x38]
    r15 = v3539;

    // 0x142981249: mov r8, rdx
    r8 = v5124;

    // 0x14298125a: mov rsi, r13
    rsi = v4853;

    // 0x14298125d: xor rsi, rdx
    rsi = v5144;

    // 0x142981264: mov rcx, rsi
    rcx = v5155;

    // 0x14298126b: mov rdi, rsi
    rdi = v5155;

    // 0x14298127f: add rbx, rax
    rbx = v4773;

    // 0x142981282: sub rdi, rbx
    rdi = v5195;

    // 0x1429812a0: mov rsi, r13
    rsi = v4853;

    // 0x1429812a3: xor rsi, rax
    rsi = v5232;

    // 0x1429812aa: mov rcx, rsi
    rcx = v5243;

    // 0x1429812b1: mov rdx, rsi
    rdx = v5243;

    // 0x1429812b8: shr rdx, cl
    rdx = v5258;

    // 0x1429812bb: add r11, rbx
    r11 = v5202;

    // 0x1429812cf: mov rdi, r13
    rdi = v4853;

    // 0x1429812d2: xor rdi, rsi
    rdi = v5291;

    // 0x1429812d9: mov rcx, rdi
    rcx = v5302;

    // 0x1429812e0: mov rax, rdi
    rax = v5302;

    // 0x14298130b: mov rdi, r13
    rdi = v4853;

    // 0x14298130e: xor rdi, rdx
    rdi = v5358;

    // 0x142981315: mov rcx, rdi
    rcx = v5369;

    // 0x14298131c: mov r8, rdi
    r8 = v5369;

    // 0x142981340: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3386;

    // 0x142981351: sub r14, r11
    r14 = v5436;

    // 0x142981368: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3134;

    // 0x142981382: mov r8, rdi
    r8 = v5505;

    // 0x14298138f: mov rdi, r13
    rdi = v4853;

    // 0x142981392: xor rdi, rsi
    rdi = v5509;

    // 0x142981399: mov rcx, rdi
    rcx = v5520;

    // 0x1429813a0: mov r9, rdi
    r9 = v5520;

    // 0x1429813b0: mov r13, r8
    r13 = v5551;

    // 0x1429813c1: mov rdx, r9
    rdx = v5582;

    // 0x1429813c4: sub rdx, r11
    rdx = v5589;

    // 0x1429813c7: sub rdx, r14
    rdx = v5591;

    // 0x1429813db: mov r15, qword ptr [rbp - 0x20]
    r15 = v3269;

    // 0x1429813df: mov rdi, r15
    rdi = v5620;

    // 0x1429813e2: xor rdi, rsi
    rdi = t2;

    // 0x1429813e5: imul rdi, rsi
    rdi = t3;

    // 0x1429813e9: mov rcx, rdi
    rcx = v5631;

    // 0x1429813ec: shr rcx, 0x3c
    rcx = t4;

    // 0x1429813f0: mov r8, rdi
    r8 = v5631;

    // 0x1429813f3: shr r8, 0x20
    r8 = t5;

    // 0x1429813f7: shr r8, cl
    r8 = t6;

    // 0x142981407: xor r8, rdi
    r8 = t7;

    // 0x14298140a: imul r8, rsi
    r8 = t8;

    // 0x142981418: mov rsi, r15
    rsi = v5620;

    // 0x14298141b: xor rsi, rdx
    rsi = t9;

    // 0x14298141e: imul rsi, rdx
    rsi = t10;

    // 0x142981422: mov rcx, rsi
    rcx = v5692;

    // 0x142981425: shr rcx, 0x3c
    rcx = t11;

    // 0x142981429: mov rdi, rsi
    rdi = v5692;

    // 0x14298142c: shr rdi, 0x20
    rdi = t12;

    // 0x142981430: shr rdi, cl
    rdi = t13;

    // 0x142981433: xor rdi, rsi
    rdi = t14;

    // 0x142981436: imul rdi, rdx
    rdi = t15;

    // 0x14298143a: xor rdi, r8
    rdi = t16;

    // 0x142981447: xor rbx, rdi
    rbx = t17;

    // 0x142981454: mov rsi, r15
    rsi = v5620;

    // 0x142981457: xor rsi, rdx
    rsi = t18;

    // 0x14298145a: imul rsi, rdx
    rsi = t19;

    // 0x14298145e: mov rcx, rsi
    rcx = v5759;

    // 0x142981461: shr rcx, 0x3c
    rcx = t20;

    // 0x142981465: mov rdi, rsi
    rdi = v5759;

    // 0x142981468: shr rdi, 0x20
    rdi = t21;

    // 0x14298146c: shr rdi, cl
    rdi = t22;

    // 0x14298146f: xor rdi, rsi
    rdi = t23;

    // 0x142981472: imul rdi, rdx
    rdi = t24;

    // 0x142981476: xor rdi, r8
    rdi = t25;

    // 0x142981483: xor rcx, rdi
    rcx = t26;

    // 0x14298148d: mov r13, qword ptr [rbp - 8]
    r13 = v2815;

    // 0x1429814a0: add rdx, r11
    rdx = v5272;

    // 0x1429814ad: sub rsi, rdx
    rsi = v5853;

    // 0x1429814b4: or rcx, rbx
    rcx = t27;

    // 0x1429814b7: sete bl
    rbx = t28;

    // 0x1429814c4: mov rax, r15
    rax = v5620;

    // 0x1429814c7: xor rax, r14
    rax = t29;

    // 0x1429814ca: imul rax, r14
    rax = t30;

    // 0x1429814ce: mov rcx, rax
    rcx = v5887;

    // 0x1429814d1: shr rcx, 0x3c
    rcx = t31;

    // 0x1429814d5: mov r12, rax
    r12 = v5887;

    // 0x1429814d8: shr r12, 0x20
    r12 = t32;

    // 0x1429814dc: shr r12, cl
    r12 = t33;

    // 0x1429814df: and bl, r13b
    rbx = t34;

    // 0x1429814e2: xor r12, rax
    r12 = t35;

    // 0x1429814e5: imul r12, r14
    r12 = t36;

    // 0x1429814e9: xor r12, r8
    r12 = t37;

    // 0x1429814fc: sete r13b
    r13 = t38;

    // 0x14298150a: xor r15, rax
    r15 = t39;

    // 0x14298150d: imul r15, rax
    r15 = t40;

    // 0x142981511: mov rcx, r15
    rcx = v5969;

    // 0x142981514: shr rcx, 0x3c
    rcx = t41;

    // 0x142981518: mov r14, r15
    r14 = v5969;

    // 0x14298151b: shr r14, 0x20
    r14 = t42;

    // 0x14298151f: shr r14, cl
    r14 = t43;

    // 0x142981528: xor r14, r15
    r14 = t44;

    // 0x14298152b: imul r14, rax
    r14 = t45;

    // 0x14298152f: xor r14, r8
    r14 = t46;

    // 0x142981532: mov rax, r14
    rax = v6018;

    // 0x142981535: sub rax, r11
    rax = v6025;

    // 0x142981538: sub rax, qword ptr [rbp - 0x88]
    rax = v6027;

    // 0x14298153f: sub rax, r10
    rax = v6035;

    // 0x142981542: sub rax, rsi
    rax = v6043;

    // 0x14298154f: add r8, rax
    r8 = t47;

    // 0x142981552: add rdx, qword ptr [rbp - 0x80]
    rdx = v3168;

    // 0x142981556: add rdx, rsi
    rdx = v6069;

    // 0x14298156a: add rax, r8
    rax = v6087;

    // 0x14298157f: mov r15, qword ptr [rbp - 0x48]
    r15 = v5551;

    // 0x142981583: or rax, r15
    rax = v6129;

    // 0x142981586: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3336;

    // 0x14298158a: imul rcx, rax
    rcx = v6145;

    // 0x142981592: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3501;

    // 0x142981596: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4112;

    // 0x14298159d: imul rcx, rax
    rcx = v6166;

    // 0x1429815a1: mov r12, rcx
    r12 = v6174;

    // 0x1429815c7: mov rax, qword ptr [rbp - 0x60]
    rax = v3185;

    // 0x1429815d9: sub r8, rsi
    r8 = v6202;

    // 0x1429815dc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4987;

    // 0x1429815e7: add r8, rsi
    r8 = v6198;

    // 0x1429815ea: sub r9, r8
    r9 = v5582;

    // 0x142981602: sub r14, r8
    r14 = v6018;

    // 0x142981605: sub r14, rsi
    r14 = v6259;

    // 0x142981612: add rsi, r14
    rsi = t48;

    // 0x142981631: add r9, rdi
    r9 = v6302;

    // 0x142981638: sub rdi, r9
    rdi = v6298;

    // 0x142981645: add rsi, rdi
    rsi = v6324;

    // 0x14298164d: sub rdi, rsi
    rdi = v6316;

    // 0x14298165a: add r11, rdi
    r11 = v6346;

    // 0x142981662: sub rdi, r11
    rdi = v6338;

    // 0x14298166f: add rbx, rdi
    rbx = v6368;

    // 0x142981676: sub rdi, rbx
    rdi = v6360;

    // 0x142981683: add r14, rdi
    r14 = v6390;

    // 0x142981686: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5830;

    // 0x14298168e: sub rdi, r14
    rdi = v6382;

    // 0x14298169b: add r15, rdi
    r15 = v6414;

    // 0x14298169e: mov rax, qword ptr [rbp - 0x18]
    rax = v4732;

    // 0x1429816b7: sub r10, rax
    r10 = v6468;

    // 0x1429816c8: imul rdi, qword ptr [rbp - 0x78]
    rdi = t49;

    // 0x1429816db: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3243;

    // 0x1429816df: imul r12, rcx
    r12 = t50;

    // 0x1429816f1: imul rdx, qword ptr [rbp - 0x70]
    rdx = t51;

    // 0x1429816fa: mov rax, qword ptr [rbp - 8]
    rax = v6277;

    // 0x14298170a: or r13, qword ptr [rbp - 0x28]
    r13 = v5830;

    // 0x14298170e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3317;

    // 0x142981715: add rax, rcx
    rax = t52;

    // 0x142981718: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6147;

    // 0x14298171c: sub rax, rcx
    rax = t53;

    // 0x142981723: add rcx, qword ptr [rbp - 0xc0]
    rcx = t54;

    // 0x142981734: add r13, rcx
    r13 = t55;

    // 0x142981737: add r13, rax
    r13 = v6582;

    // 0x14298173a: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x142981741: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6099;

    // 0x14298174c: mov r13, qword ptr [rbp - 0x10]
    r13 = v4112;

    // 0x142981750: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6178;

    // 0x142981757: add r13, qword ptr [rbp - 0x18]
    r13 = v6445;

    // 0x14298175b: add r10, r13
    r10 = v6636;

    // 0x142981765: add rdi, qword ptr [rbp - 0x78]
    rdi = v3230;

    // 0x142981770: add r12, qword ptr [rbp - 0x68]
    r12 = v3243;

    // 0x14298177b: add rdx, qword ptr [rbp - 0x70]
    rdx = v3256;

    // 0x142981786: mov r12, rax
    r12 = v6598;

    // 0x142981789: add r8, qword ptr [rbp - 0x80]
    r8 = v3168;

    // 0x14298178d: add r8, qword ptr [rbp - 0x50]
    r8 = v6722;

    // 0x14298179e: add rax, qword ptr [rbp - 8]
    rax = v6740;

    // 0x1429817aa: add r9, qword ptr [rbp - 0xc8]
    r9 = v3211;

    // 0x1429817b1: add r9, rsi
    r9 = v6767;

    // 0x1429817b4: add r9, r11
    r9 = v6775;

    // 0x1429817b7: add r9, rbx
    r9 = v6783;

    // 0x1429817ba: add r9, r14
    r9 = v6791;

    // 0x1429817bd: add r9, r15
    r9 = v6799;

    // 0x1429817d8: pop rbp
    rbp = v2057;

    // 0x1426a4904: mov rbp, rsp
    rbp = v6846;

    // 0x1426a490e: mov rax, qword ptr [r12]
    rax = v6600;

    // 0x1426a4919: mov rax, qword ptr [r12 + 8]
    rax = v6590;

    // 0x1426a4922: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1426a492b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6748;

    // 0x1426a4965: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1426a4977: mov rax, r15
    rax = v6955;

    // 0x1426a498f: imul rcx, r10
    rcx = v6975;

    // 0x1426a4999: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1426a49a5: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1426a49ad: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1426a49b9: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1426a49c8: mov rax, qword ptr [r12 + 0xf0]
    rax = v6644;

    // 0x1426a49d7: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1426a49df: mov rax, qword ptr [r12 + 0x100]
    rax = v6663;

    // 0x1426a49e7: mov rsi, qword ptr [r12 + 0x120]
    rsi = v6682;

    // 0x1426a49f3: mov r13, qword ptr [r12 + 0x150]
    r13 = v6701;

    // 0x1426a4a02: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1426a4a0e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1426a4a38: mov r11, r15
    r11 = v6955;

    // 0x1426a4a4b: imul r14, r10
    r14 = v7149;

    // 0x1426a4a70: mov r11, r15
    r11 = v6955;

    // 0x1426a4a83: imul r14, r10
    r14 = v7211;

    // 0x1426a4aa8: mov r11, r15
    r11 = v6955;

    // 0x1426a4abb: imul rbx, r10
    rbx = v7273;

    // 0x1426a4ae0: mov r9, r15
    r9 = v6955;

    // 0x1426a4af3: imul r11, r10
    r11 = v7335;

    // 0x1426a4afa: mov rcx, rdi
    rcx = v6951;

    // 0x1426a4b1b: mov r8, r15
    r8 = v6955;

    // 0x1426a4b2e: imul r9, r10
    r9 = v7399;

    // 0x1426a4b42: mov rsi, qword ptr [rbp - 8]
    rsi = v7089;

    // 0x1426a4b57: mov rdi, r15
    rdi = v6955;

    // 0x1426a4b6a: imul r8, r10
    r8 = v7463;

    // 0x1426a4b6e: mov rsi, rcx
    rsi = v7355;

    // 0x1426a4b81: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7063;

    // 0x1426a4b96: mov rcx, r15
    rcx = v6955;

    // 0x1426a4ba9: imul rdi, r10
    rdi = v7529;

    // 0x1426a4bce: mov rcx, r15
    rcx = v6955;

    // 0x1426a4be1: imul rdi, r10
    rdi = v7591;

    // 0x1426a4be8: mov r8, rsi
    r8 = v7475;

    // 0x1426a4bff: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6881;

    // 0x1426a4c14: mov rax, r15
    rax = v6955;

    // 0x1426a4c55: imul rdi, r10
    rdi = v7668;

    // 0x1426a4c71: mov r9, qword ptr [rbp - 0x50]
    r9 = v7020;

    // 0x1426a4c78: mov rdi, rsi
    rdi = v7752;

    // 0x1426a4c8f: imul r8, r10
    r8 = v7783;

    // 0x1426a4cb4: mov rcx, rsi
    rcx = v7752;

    // 0x1426a4cef: add rax, rdi
    rax = v7898;

    // 0x1426a4d32: mov rax, r9
    rax = v7750;

    // 0x1426a4d5b: mov rdx, rsi
    rdx = v7916;

    // 0x1426a4d68: mov rax, rdi
    rax = v7990;

    // 0x1426a4dc2: mov rcx, r8
    rcx = v8083;

    // 0x1426a4dd5: mov rdx, rcx
    rdx = v8180;

    // 0x1426a4dd8: mov rsi, rcx
    rsi = v8180;

    // 0x1426a4de2: mov rcx, rdx
    rcx = v8200;

    // 0x1426a4de9: mov r8, rdx
    r8 = v8200;

    // 0x1426a4e04: mov rdx, rsi
    rdx = v8191;

    // 0x1426a4e07: mov rdi, rsi
    rdi = v8191;

    // 0x1426a4e11: mov rcx, rdx
    rcx = v8253;

    // 0x1426a4e18: mov rsi, rdx
    rsi = v8253;

    // 0x1426a4e43: mov rsi, rdi
    rsi = v8244;

    // 0x1426a4e54: mov rcx, rsi
    rcx = v8331;

    // 0x1426a4e5b: mov r12, rsi
    r12 = v8331;

    // 0x1426a4e62: shr r12, cl
    r12 = v8346;

    // 0x1426a4e90: mov rdx, rdi
    rdx = v8244;

    // 0x1426a4e9a: mov rcx, rdx
    rcx = v8414;

    // 0x1426a4ea1: mov rsi, rdx
    rsi = v8414;

    // 0x1426a4ed9: mov r9, rcx
    r9 = v8475;

    // 0x1426a4edc: sub r14, rax
    r14 = v8484;

    // 0x1426a4ee3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7020;

    // 0x1426a4eea: add rbx, rax
    rbx = v8512;

    // 0x1426a4eed: add rbx, r14
    rbx = v8520;

    // 0x1426a4f0f: mov r10, qword ptr [rbp - 0x38]
    r10 = v6907;

    // 0x1426a4f47: mov r14, r9
    r14 = v8496;

    // 0x1426a4f4e: add rsi, rdx
    rsi = v8599;

    // 0x1426a4f51: mov r13, qword ptr [rbp - 0x18]
    r13 = v6949;

    // 0x1426a4f55: imul rsi, r13
    rsi = v8624;

    // 0x1426a4f83: mov r9, rdi
    r9 = v8510;

    // 0x1426a4f8e: add rax, rdx
    rax = v8694;

    // 0x1426a4fac: mov rcx, r15
    rcx = v6955;

    // 0x1426a4fbf: imul rdx, r13
    rdx = v8739;

    // 0x1426a4fc3: mov r11, qword ptr [rbp - 0x90]
    r11 = v7475;

    // 0x1426a4fda: mov rdx, rax
    rdx = v8716;

    // 0x1426a4fe7: mov rbx, rax
    rbx = v8716;

    // 0x1426a4fea: mov r12, rax
    r12 = v8716;

    // 0x1426a4ffb: or rbx, rsi
    rbx = v8782;

    // 0x1426a500b: mov rcx, r15
    rcx = v6955;

    // 0x1426a501e: imul rdx, r13
    rdx = v8851;

    // 0x1426a5074: add rax, rsi
    rax = v8946;

    // 0x1426a5077: imul rax, r13
    rax = v8958;

    // 0x1426a507f: mov rdx, r15
    rdx = v6955;

    // 0x1426a50a6: mov rsi, r9
    rsi = v8692;

    // 0x1426a50ec: imul rcx, r13
    rcx = v9102;

    // 0x1426a5145: mov r15, r12
    r15 = v8791;

    // 0x1426a5148: xor r15, r11
    r15 = v9218;

    // 0x1426a514f: mov rcx, r15
    rcx = v9229;

    // 0x1426a5156: mov rax, r15
    rax = v9229;

    // 0x1426a516a: mov r13, r12
    r13 = v8791;

    // 0x1426a516d: xor r13, rsi
    r13 = v9258;

    // 0x1426a5174: mov rcx, r13
    rcx = v9269;

    // 0x1426a517b: mov rdx, r13
    rdx = v9269;

    // 0x1426a519d: mov r15, r12
    r15 = v8791;

    // 0x1426a51a0: xor r15, rsi
    r15 = v9320;

    // 0x1426a51a7: mov rcx, r15
    rcx = v9331;

    // 0x1426a51ae: mov r11, r15
    r11 = v9331;

    // 0x1426a51cc: mov r15, r12
    r15 = v8791;

    // 0x1426a51d3: xor r15, rsi
    r15 = v9378;

    // 0x1426a51da: mov rcx, r15
    rcx = v9400;

    // 0x1426a51e1: mov r13, r15
    r13 = v9400;

    // 0x1426a520f: mov r10, qword ptr [rbp - 0x20]
    r10 = v9001;

    // 0x1426a5220: mov r10, qword ptr [rbp - 0x18]
    r10 = v6949;

    // 0x1426a5224: imul r9, r10
    r9 = v9075;

    // 0x1426a525d: mov rax, r12
    rax = v8791;

    // 0x1426a5260: xor rax, rsi
    rax = v9568;

    // 0x1426a5267: mov rcx, rax
    rcx = v9579;

    // 0x1426a526e: mov r15, rax
    r15 = v9579;

    // 0x1426a52b3: mov rax, qword ptr [rbp - 0x38]
    rax = v6907;

    // 0x1426a52ba: mov r9, r10
    r9 = v9499;

    // 0x1426a52cb: sub r12, r11
    r12 = v9697;

    // 0x1426a52ce: imul r12, rax
    r12 = v9699;

    // 0x1426a52dc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8244;

    // 0x1426a52ea: mov rcx, rsi
    rcx = v9722;

    // 0x1426a52f1: mov rdi, rsi
    rdi = v9722;

    // 0x1426a52fb: add r12, r11
    r12 = v9707;

    // 0x1426a530f: mov rcx, rdi
    rcx = v9770;

    // 0x1426a532c: mov r15, qword ptr [rbp - 0x98]
    r15 = v7046;

    // 0x1426a5333: mov rbx, r15
    rbx = v9810;

    // 0x1426a5336: xor rbx, r11
    rbx = v9808;

    // 0x1426a533d: mov rcx, rbx
    rcx = v9821;

    // 0x1426a5344: mov rdx, rbx
    rdx = v9821;

    // 0x1426a5358: mov r8, r15
    r8 = v9810;

    // 0x1426a535b: mov r10, r15
    r10 = v9810;

    // 0x1426a535e: xor r8, rsi
    r8 = v9850;

    // 0x1426a5365: mov rcx, r8
    rcx = v9863;

    // 0x1426a536c: mov r15, r8
    r15 = v9863;

    // 0x1426a5373: shr r15, cl
    r15 = v9878;

    // 0x1426a539e: mov r11, r10
    r11 = v9854;

    // 0x1426a53a1: xor r11, r8
    r11 = v9930;

    // 0x1426a53a8: mov rcx, r11
    rcx = v9941;

    // 0x1426a53af: mov rbx, r11
    rbx = v9941;

    // 0x1426a53d0: mov rax, qword ptr [rbp - 0x10]
    rax = v8496;

    // 0x1426a53ef: mov r8, r10
    r8 = v9854;

    // 0x1426a53f2: xor r8, rsi
    r8 = v10030;

    // 0x1426a53f9: mov rcx, r8
    rcx = v10041;

    // 0x1426a5400: mov r11, r8
    r11 = v10041;

    // 0x1426a5414: mov rax, qword ptr [rbp - 0x40]
    rax = v8871;

    // 0x1426a5423: mov r8, r9
    r8 = v9684;

    // 0x1426a5448: mov rax, rsi
    rax = v10128;

    // 0x1426a5459: mov rbx, r10
    rbx = v9854;

    // 0x1426a545c: mov r8, r10
    r8 = v9854;

    // 0x1426a545f: xor r8, rsi
    r8 = v10148;

    // 0x1426a5466: mov rcx, r8
    rcx = v10161;

    // 0x1426a546d: mov r9, r8
    r9 = v10161;

    // 0x1426a5474: shr r9, cl
    r9 = v10176;

    // 0x1426a5488: mov rcx, r9
    rcx = v10201;

    // 0x1426a548e: sub rcx, rdi
    rcx = v10221;

    // 0x1426a54a8: mov r11, r10
    r11 = v9854;

    // 0x1426a54ab: xor r11, r8
    r11 = v10247;

    // 0x1426a54b2: mov rcx, r11
    rcx = v10258;

    // 0x1426a54b9: mov rsi, r11
    rsi = v10258;

    // 0x1426a54cd: xor r10, r9
    r10 = v10287;

    // 0x1426a54d4: mov rcx, r10
    rcx = v10296;

    // 0x1426a54db: mov r13, r10
    r13 = v10296;

    // 0x1426a550d: mov r8, rbx
    r8 = v10150;

    // 0x1426a5510: mov r15, rbx
    r15 = v10150;

    // 0x1426a5513: xor r8, rsi
    r8 = v10363;

    // 0x1426a551a: mov rcx, r8
    rcx = v10376;

    // 0x1426a5521: mov r9, r8
    r9 = v10376;

    // 0x1426a5528: shr r9, cl
    r9 = v10391;

    // 0x1426a5546: mov rax, qword ptr [rbp - 0x38]
    rax = v6907;

    // 0x1426a554c: mov r14, qword ptr [rbp - 8]
    r14 = v7870;

    // 0x1426a5557: add r8, r12
    r8 = v9751;

    // 0x1426a5583: mov r10, r15
    r10 = v10367;

    // 0x1426a5586: xor r10, r9
    r10 = v10495;

    // 0x1426a558d: mov rcx, r10
    rcx = v10506;

    // 0x1426a5594: mov r11, r10
    r11 = v10506;

    // 0x1426a55bf: mov r11, r9
    r11 = v10577;

    // 0x1426a55cc: mov r10, r15
    r10 = v10367;

    // 0x1426a55cf: xor r10, r9
    r10 = v10581;

    // 0x1426a55d6: mov rcx, r10
    rcx = v10592;

    // 0x1426a55dd: mov r15, r10
    r15 = v10592;

    // 0x1426a5602: mov rcx, r15
    rcx = v10652;

    // 0x1426a5608: sub rcx, rdi
    rcx = v10672;

    // 0x1426a560b: sub rcx, rdx
    rcx = v10680;

    // 0x1426a560e: sub rcx, rsi
    rcx = v10688;

    // 0x1426a563c: mov r14, qword ptr [rbp - 0x50]
    r14 = v7020;

    // 0x1426a564f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8791;

    // 0x1426a5658: mov r13, rdi
    r13 = v10754;

    // 0x1426a565b: mov r11, rdi
    r11 = v10754;

    // 0x1426a5662: mov r10, rax
    r10 = v10739;

    // 0x1426a5688: mov r9, r11
    r9 = v10767;

    // 0x1426a56a0: mov r10, qword ptr [rbp - 0x20]
    r10 = v9467;

    // 0x1426a56a4: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9505;

    // 0x1426a56d8: or r9, rax
    r9 = v10932;

    // 0x1426a56e5: mov r10, r9
    r10 = v10948;

    // 0x1426a56ef: mov rcx, r10
    rcx = v10966;

    // 0x1426a56f6: mov rax, r10
    rax = v10966;

    // 0x1426a570a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9203;

    // 0x1426a5711: mov rbx, qword ptr [rbp - 0x60]
    rbx = v9122;

    // 0x1426a572a: mov r10, r9
    r10 = v10948;

    // 0x1426a5734: mov rcx, r10
    rcx = v11030;

    // 0x1426a573b: mov r12, r10
    r12 = v11030;

    // 0x1426a5766: mov r10, r9
    r10 = v10948;

    // 0x1426a5770: mov rcx, r10
    rcx = v11097;

    // 0x1426a5777: mov rbx, r10
    rbx = v11097;

    // 0x1426a57ab: mov r10, r9
    r10 = v10948;

    // 0x1426a57b5: mov rcx, r10
    rcx = v11180;

    // 0x1426a57bc: mov r15, r10
    r15 = v11180;

    // 0x1426a57ea: mov r10, rcx
    r10 = v11243;

    // 0x1426a57fe: mov rcx, r9
    rcx = v11261;

    // 0x1426a5805: mov rdi, r9
    rdi = v11261;

    // 0x1426a581d: mov rax, rdi
    rax = v11301;

    // 0x1426a5823: sub rax, rsi
    rax = v11321;

    // 0x1426a5826: sub rax, rdx
    rax = v11329;

    // 0x1426a583d: add r8, rsi
    r8 = v11355;

    // 0x1426a5840: add r8, rdx
    r8 = v11363;

    // 0x1426a5854: mov r9, r10
    r9 = v11250;

    // 0x1426a585b: add rax, rcx
    rax = v11381;

    // 0x1426a5862: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6907;

    // 0x1426a5873: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8538;

    // 0x1426a587d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6881;

    // 0x1426a5881: sub rdi, rdx
    rdi = v11462;

    // 0x1426a588e: mov rax, qword ptr [rbp - 0x18]
    rax = v10128;

    // 0x1426a5892: or rax, rcx
    rax = v11474;

    // 0x1426a5895: mov r10, qword ptr [rbp - 0x10]
    r10 = v9999;

    // 0x1426a5899: or rax, r10
    rax = v11501;

    // 0x1426a58a0: add rdx, rax
    rdx = v11510;

    // 0x1426a58b1: sub rcx, rdx
    rcx = v11524;

    // 0x1426a58c1: mov rcx, r14
    rcx = v10737;

    // 0x1426a58c4: sub rcx, rdx
    rcx = v11546;

    // 0x1426a58ce: mov r14, qword ptr [rbp - 0x80]
    r14 = v10469;

    // 0x1426a58d6: sub rcx, rsi
    rcx = v11556;

    // 0x1426a58e6: add rdx, rsi
    rdx = v11566;

    // 0x1426a58e9: add rsi, rax
    rsi = v11510;

    // 0x1426a58ec: mov rax, rdi
    rax = v11464;

    // 0x1426a58ef: sub rax, rsi
    rax = v11604;

    // 0x1426a58f2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10623;

    // 0x1426a58fa: add rdx, r8
    rdx = v11616;

    // 0x1426a58fd: sub rax, r8
    rax = v11606;

    // 0x1426a5904: add rax, rdx
    rax = v11620;

    // 0x1426a592a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7475;

    // 0x1426a5944: sub rcx, r9
    rcx = v11691;

    // 0x1426a5951: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7005;

    // 0x1426a5958: imul r13, rdx
    r13 = t56;

    // 0x1426a5966: lea r8, [rdx + rax]
    r8 = t57;

    // 0x1426a596a: add r8, rcx
    r8 = t58;

    // 0x1426a596d: mov r15, qword ptr [rbp - 0x68]
    r15 = v9677;

    // 0x1426a5971: mov r12, r15
    r12 = v11723;

    // 0x1426a5974: imul r12, r8
    r12 = v11715;

    // 0x1426a5978: sub rcx, r12
    rcx = t59;

    // 0x1426a597b: add rcx, rax
    rcx = t60;

    // 0x1426a597e: add r13, rcx
    r13 = t61;

    // 0x1426a5985: sub r8, r12
    r8 = t62;

    // 0x1426a5988: sub r8, r13
    r8 = v11759;

    // 0x1426a598b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6894;

    // 0x1426a598f: mov r11, qword ptr [rbp - 0xf8]
    r11 = v7076;

    // 0x1426a5996: sub rdi, r11
    rdi = t63;

    // 0x1426a5999: mov rdx, rsi
    rdx = v11614;

    // 0x1426a599c: or rdx, r14
    rdx = v11564;

    // 0x1426a599f: mov rsi, r8
    rsi = v11767;

    // 0x1426a59a2: mov rax, qword ptr [rbp - 0x18]
    rax = v10128;

    // 0x1426a59aa: sub rcx, rsi
    rcx = v11739;

    // 0x1426a59ad: add rcx, qword ptr [rbp - 0x30]
    rcx = v11804;

    // 0x1426a59b1: sub rcx, r13
    rcx = v11812;

    // 0x1426a59b8: or rdx, rax
    rdx = v11798;

    // 0x1426a59bb: mov rax, qword ptr [rbp - 8]
    rax = v11474;

    // 0x1426a59bf: or rax, rdx
    rax = v11832;

    // 0x1426a59c6: or rax, r10
    rax = v11501;

    // 0x1426a59c9: mov r14, qword ptr [rbp - 0x28]
    r14 = v11250;

    // 0x1426a59cd: or rax, r14
    rax = v11866;

    // 0x1426a59d8: add rdi, r11
    rdi = v11777;

    // 0x1426a59ed: add r12, r10
    r12 = t64;

    // 0x1426a59f0: add r12, r9
    r12 = v11915;

    // 0x1426a59f3: add r12, r13
    r12 = v11923;

    // 0x1426a59f6: sub r8, rsi
    r8 = v11767;

    // 0x1426a59f9: add r12, rsi
    r12 = v11931;

    // 0x1426a59fc: sub r8, rcx
    r8 = v11939;

    // 0x1426a59ff: add r12, rcx
    r12 = v11947;

    // 0x1426a5a0c: add rdi, r12
    rdi = t65;

    // 0x1426a5a13: add rdi, r8
    rdi = v11973;

    // 0x1426a5a3c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6907;

    // 0x1426a5a53: mov r9, qword ptr [rbp - 0x88]
    r9 = v9653;

    // 0x1426a5a5e: sub rsi, r10
    rsi = v12001;

    // 0x1426a5a6e: mov rsi, rdx
    rsi = v11832;

    // 0x1426a5a71: or rsi, r15
    rsi = v11723;

    // 0x1426a5a74: or rsi, qword ptr [rbp - 0x10]
    rsi = v12060;

    // 0x1426a5a78: or rsi, r14
    rsi = v12067;

    // 0x1426a5a7b: imul rsi, r8
    rsi = v12050;

    // 0x1426a5a7f: add r10, rax
    r10 = v11995;

    // 0x1426a5a92: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8538;

    // 0x1426a5aa5: mov rcx, rdx
    rcx = v12111;

    // 0x1426a5af0: or rdx, rax
    rdx = v12229;

    // 0x1426a5b0b: mov rax, qword ptr [rbp - 0x70]
    rax = v6720;

    // 0x1426a5b0f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11406;

    // 0x1426a5b16: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11640;

    // 0x1426a5b1e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11890;

    // 0x1426a5b31: mov rdi, rax
    rdi = v12291;

    // 0x1426a5b44: sete cl
    rcx = t66;

    // 0x1426a5b65: or rdx, rax
    rdx = v12416;

    // 0x1426a5b68: mov rax, qword ptr [rbp - 0x108]
    rax = v7033;

    // 0x1426a5b6f: sub rax, rdx
    rax = v12430;

    // 0x1426a5b72: mov r14, qword ptr [rbp - 8]
    r14 = v11868;

    // 0x1426a5b7a: add rax, rdx
    rax = v12423;

    // 0x1426a5b9e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9203;

    // 0x1426a5bcb: mov r13, r9
    r13 = v12034;

    // 0x1426a5c04: add r8, r12
    r8 = v12507;

    // 0x1426a5c1c: add r13, rdx
    r13 = v12558;

    // 0x1426a5c36: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8244;

    // 0x1426a5c3d: mov rax, rdx
    rax = v12586;

    // 0x1426a5c47: mov rcx, rax
    rcx = v12597;

    // 0x1426a5c4e: mov r12, rax
    r12 = v12597;

    // 0x1426a5c70: mov rcx, rdx
    rcx = v12646;

    // 0x1426a5c77: mov rdi, rdx
    rdi = v12646;

    // 0x1426a5cb6: imul r10, qword ptr [rbp - 0x68]
    r10 = v12718;

    // 0x1426a5cbb: mov rcx, r13
    rcx = v12566;

    // 0x1426a5cc4: add r13, qword ptr [rbp - 0x98]
    r13 = v12566;

    // 0x1426a5ccb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9999;

    // 0x1426a5cd3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11832;

    // 0x1426a5cd7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v11250;

    // 0x1426a5cdb: or rcx, rbx
    rcx = v12764;

    // 0x1426a5ce1: sub r13, rax
    r13 = v12773;

    // 0x1426a5ceb: add r10, rax
    r10 = v12793;

    // 0x1426a5cee: add r10, r13
    r10 = v12801;

    // 0x1426a5cf1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6720;

    // 0x1426a5cfc: mov rax, qword ptr [rbp - 0x110]
    rax = v7102;

    // 0x1426a5d03: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8791;

    // 0x1426a5d07: sub rax, rcx
    rax = v12830;

    // 0x1426a5d0e: add rax, rcx
    rax = v12832;

    // 0x1426a5d18: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6868;

    // 0x1426a5d1f: lea rax, [r10 + r11]
    rax = v12865;

    // 0x1426a5d34: add r11, rcx
    r11 = v12879;

    // 0x1426a5d37: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10201;

    // 0x1426a5d3e: sub rdi, r11
    rdi = v12891;

    // 0x1426a5d4e: mov r14, qword ptr [rbp - 0x18]
    r14 = v10128;

    // 0x1426a5d56: add r11, rdx
    r11 = v12913;

    // 0x1426a5d63: sub rdi, r11
    rdi = v12925;

    // 0x1426a5d66: mov r12, qword ptr [rbp - 0x80]
    r12 = v10469;

    // 0x1426a5d6e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v10652;

    // 0x1426a5d75: sub r8, r11
    r8 = v12941;

    // 0x1426a5d78: sub r8, rdi
    r8 = v12943;

    // 0x1426a5d88: mov r8, qword ptr [rbp - 0x60]
    r8 = v11301;

    // 0x1426a5d8c: sub r8, r11
    r8 = v12969;

    // 0x1426a5d8f: mov r11, qword ptr [rbp - 0x40]
    r11 = v10623;

    // 0x1426a5d97: sub r8, rdi
    r8 = v12971;

    // 0x1426a5d9a: sub r8, r9
    r8 = v12985;

    // 0x1426a5d9d: mov r13, r8
    r13 = v12993;

    // 0x1426a5dad: add rcx, rax
    rcx = v12867;

    // 0x1426a5db0: add rcx, rdx
    rcx = v13013;

    // 0x1426a5db3: add rcx, rdi
    rcx = v13021;

    // 0x1426a5db6: add rcx, r9
    rcx = v13029;

    // 0x1426a5dca: add rax, r8
    rax = v13047;

    // 0x1426a5dcd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6720;

    // 0x1426a5df3: mov r10, rcx
    r10 = v13067;

    // 0x1426a5e00: add rax, r15
    rax = v13111;

    // 0x1426a5e03: imul rax, qword ptr [rbp - 0x68]
    rax = v13113;

    // 0x1426a5e1d: sub r15, rcx
    r15 = v13125;

    // 0x1426a5e24: sub r15, r14
    r15 = v13147;

    // 0x1426a5e38: sub r15, rdx
    r15 = v13159;

    // 0x1426a5e4c: sub r15, rdi
    r15 = v13181;

    // 0x1426a5e60: add rsi, qword ptr [rbp - 0x50]
    rsi = v7020;

    // 0x1426a5e67: add rsi, rcx
    rsi = v13233;

    // 0x1426a5e6a: add rsi, r14
    rsi = v13241;

    // 0x1426a5e6d: add rsi, rdx
    rsi = v13249;

    // 0x1426a5e70: add rsi, rdi
    rsi = v13257;

    // 0x1426a5e73: add rsi, r8
    rsi = v13265;

    // 0x1426a5e87: mov r12, r10
    r12 = v13109;

    // 0x1426a5e91: pop rbp
    rbp = v6841;

    // 0x1403fef66: mov rsp, r12
    rsp = v13299;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12306;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12319;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11985;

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
    r9 = v12446;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12809;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6663;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6682;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6701;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12846;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13333;

    // 0x14014ff7b: mov rax, rcx
    rax = v13327;

    // 0x14014ff88: mov r10, rsi
    r10 = v13461;

    // 0x14014ff8b: imul r10, r8
    r10 = t67;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13469;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t68;

    // 0x14014ff96: mov rcx, r10
    rcx = v13469;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t69;

    // 0x14014ff9d: shr rbx, cl
    rbx = t70;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13383;

    // 0x14014ffa3: xor rbx, r10
    rbx = t71;

    // 0x14014ffa6: imul rbx, r8
    rbx = t72;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t73;

    // 0x14014ffb1: or rax, r9
    rax = v13357;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t74;

    // 0x14014ffc9: neg rcx
    rcx = t75;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t76;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t77;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t78;

    // 0x14014fff8: imul rdx, rbx
    rdx = t79;

    // 0x140150003: sub r9, rdx
    r9 = t80;

    // 0x140150006: mov rdx, rax
    rdx = v13525;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t81;
    *(uint8_t*)0x7fff001fee4e = t82;
    *(uint8_t*)0x7fff001fee4d = t83;
    *(uint8_t*)0x7fff001fee4c = t84;
    *(uint8_t*)0x7fff001fee4b = t85;
    *(uint8_t*)0x7fff001fee4a = t86;
    *(uint8_t*)0x7fff001fee49 = t87;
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
    *(uint8_t*)0x7fff001fee77 = t88;
    *(uint8_t*)0x7fff001fee76 = t89;
    *(uint8_t*)0x7fff001fee75 = t90;
    *(uint8_t*)0x7fff001fee74 = t91;
    *(uint8_t*)0x7fff001fee73 = t92;
    *(uint8_t*)0x7fff001fee72 = t93;
    *(uint8_t*)0x7fff001fee71 = t94;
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
    *(uint8_t*)0x7fff001fee97 = t95;
    *(uint8_t*)0x7fff001fee96 = t96;
    *(uint8_t*)0x7fff001fee95 = t97;
    *(uint8_t*)0x7fff001fee94 = t98;
    *(uint8_t*)0x7fff001fee93 = t99;
    *(uint8_t*)0x7fff001fee92 = t100;
    *(uint8_t*)0x7fff001fee91 = t101;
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
    *(uint8_t*)0x7fff001feecf = t102;
    *(uint8_t*)0x7fff001feece = t103;
    *(uint8_t*)0x7fff001feecd = t104;
    *(uint8_t*)0x7fff001feecc = t105;
    *(uint8_t*)0x7fff001feecb = t106;
    *(uint8_t*)0x7fff001feeca = t107;
    *(uint8_t*)0x7fff001feec9 = t108;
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
    *(uint8_t*)0x7fff001fee27 = t109;
    *(uint8_t*)0x7fff001fee26 = t110;
    *(uint8_t*)0x7fff001fee25 = t111;
    *(uint8_t*)0x7fff001fee24 = t112;
    *(uint8_t*)0x7fff001fee23 = t113;
    *(uint8_t*)0x7fff001fee22 = t114;
    *(uint8_t*)0x7fff001fee21 = t115;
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
    *(uint8_t*)0x7fff001fef2f = t116;
    *(uint8_t*)0x7fff001fef2e = t117;
    *(uint8_t*)0x7fff001fef2d = t118;
    *(uint8_t*)0x7fff001fef2c = t119;
    *(uint8_t*)0x7fff001fef2b = t120;
    *(uint8_t*)0x7fff001fef2a = t121;
    *(uint8_t*)0x7fff001fef29 = t122;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t123;
    *(uint8_t*)0x7fff001fef3e = t124;
    *(uint8_t*)0x7fff001fef3d = t125;
    *(uint8_t*)0x7fff001fef3c = t126;
    *(uint8_t*)0x7fff001fef3b = t127;
    *(uint8_t*)0x7fff001fef3a = t128;
    *(uint8_t*)0x7fff001fef39 = t129;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t130;
    *(uint8_t*)0x7fff001fef46 = t131;
    *(uint8_t*)0x7fff001fef45 = t132;
    *(uint8_t*)0x7fff001fef44 = t133;
    *(uint8_t*)0x7fff001fef43 = t134;
    *(uint8_t*)0x7fff001fef42 = t135;
    *(uint8_t*)0x7fff001fef41 = t136;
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
    *(uint8_t*)0x7fff001fef67 = t137;
    *(uint8_t*)0x7fff001fef66 = t138;
    *(uint8_t*)0x7fff001fef65 = t139;
    *(uint8_t*)0x7fff001fef64 = t140;
    *(uint8_t*)0x7fff001fef63 = t141;
    *(uint8_t*)0x7fff001fef62 = t142;
    *(uint8_t*)0x7fff001fef61 = t143;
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
    *(uint8_t*)0x7fff001fef97 = t144;
    *(uint8_t*)0x7fff001fef96 = t145;
    *(uint8_t*)0x7fff001fef95 = t146;
    *(uint8_t*)0x7fff001fef94 = t147;
    *(uint8_t*)0x7fff001fef93 = t148;
    *(uint8_t*)0x7fff001fef92 = t149;
    *(uint8_t*)0x7fff001fef91 = t150;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t151;
    *(uint8_t*)0x7fff001fef9e = t152;
    *(uint8_t*)0x7fff001fef9d = t153;
    *(uint8_t*)0x7fff001fef9c = t154;
    *(uint8_t*)0x7fff001fef9b = t155;
    *(uint8_t*)0x7fff001fef9a = t156;
    *(uint8_t*)0x7fff001fef99 = t157;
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
    *(uint8_t*)0x7fff001fefb7 = t158;
    *(uint8_t*)0x7fff001fefb6 = t159;
    *(uint8_t*)0x7fff001fefb5 = t160;
    *(uint8_t*)0x7fff001fefb4 = t161;
    *(uint8_t*)0x7fff001fefb3 = t162;
    *(uint8_t*)0x7fff001fefb2 = t163;
    *(uint8_t*)0x7fff001fefb1 = t164;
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

    // 0x1403dc143: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420df720: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420df731: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142980b5b: push rbp
    *(uint8_t*)0x7fff001fee37 = t137;
    *(uint8_t*)0x7fff001fee36 = t138;
    *(uint8_t*)0x7fff001fee35 = t139;
    *(uint8_t*)0x7fff001fee34 = t140;
    *(uint8_t*)0x7fff001fee33 = t141;
    *(uint8_t*)0x7fff001fee32 = t142;
    *(uint8_t*)0x7fff001fee31 = t143;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142980b82: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8d2d2d2647814008;

    // 0x142980be6: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x142980c5f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2982;

    // 0x142980ca5: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3134;

    // 0x142980cb9: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x3c50cd4ae41e70bb;

    // 0x142980cc0: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3168;

    // 0x142980cd1: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3185;

    // 0x142980ceb: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3211;

    // 0x142980cfa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t165;
    *(uint8_t*)0x7fff001fedbe = t166;
    *(uint8_t*)0x7fff001fedbd = t167;
    *(uint8_t*)0x7fff001fedbc = t168;
    *(uint8_t*)0x7fff001fedbb = t169;
    *(uint8_t*)0x7fff001fedba = t170;
    *(uint8_t*)0x7fff001fedb9 = t171;
    *(uint64_t*)0x7fff001fedb8 = v3230;

    // 0x142980d06: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t172;
    *(uint8_t*)0x7fff001fedce = t173;
    *(uint8_t*)0x7fff001fedcd = t174;
    *(uint8_t*)0x7fff001fedcc = t175;
    *(uint8_t*)0x7fff001fedcb = t176;
    *(uint8_t*)0x7fff001fedca = t177;
    *(uint8_t*)0x7fff001fedc9 = t178;
    *(uint64_t*)0x7fff001fedc8 = v3243;

    // 0x142980d12: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t179;
    *(uint8_t*)0x7fff001fedc6 = t180;
    *(uint8_t*)0x7fff001fedc5 = t181;
    *(uint8_t*)0x7fff001fedc4 = t182;
    *(uint8_t*)0x7fff001fedc3 = t183;
    *(uint8_t*)0x7fff001fedc2 = t184;
    *(uint8_t*)0x7fff001fedc1 = t185;
    *(uint64_t*)0x7fff001fedc0 = v3256;

    // 0x142980d1e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t186;
    *(uint8_t*)0x7fff001fee16 = t187;
    *(uint8_t*)0x7fff001fee15 = t188;
    *(uint8_t*)0x7fff001fee14 = t189;
    *(uint8_t*)0x7fff001fee13 = t190;
    *(uint8_t*)0x7fff001fee12 = t191;
    *(uint8_t*)0x7fff001fee11 = t192;
    *(uint64_t*)0x7fff001fee10 = v3269;

    // 0x142980d27: mov qword ptr [rdx + rbx], rcx
    *(uint8_t*)0x7fff001fed67 = t172;
    *(uint8_t*)0x7fff001fed66 = t173;
    *(uint8_t*)0x7fff001fed65 = t174;
    *(uint8_t*)0x7fff001fed64 = t175;
    *(uint8_t*)0x7fff001fed63 = t176;
    *(uint8_t*)0x7fff001fed62 = t177;
    *(uint8_t*)0x7fff001fed61 = t178;
    *(uint64_t*)0x7fff001fed60 = v3243;

    // 0x142980d38: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3297;

    // 0x142980d4c: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3317;

    // 0x142980d56: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t193;
    *(uint8_t*)0x7fff001fedde = t194;
    *(uint8_t*)0x7fff001feddd = t195;
    *(uint8_t*)0x7fff001feddc = t196;
    *(uint8_t*)0x7fff001feddb = t197;
    *(uint8_t*)0x7fff001fedda = t198;
    *(uint8_t*)0x7fff001fedd9 = t199;
    *(uint64_t*)0x7fff001fedd8 = v3336;

    // 0x142980d64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9de55f8571f4ba1f;

    // 0x142980d77: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9de55f8571f4ba20;

    // 0x142980d80: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3386;

    // 0x142980d91: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x142980dbf: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3460;

    // 0x142980de7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3501;

    // 0x142980df6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3539;

    // 0x142980e0f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3567;

    // 0x142980e16: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x142980e6e: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142980e9e: cmp qword ptr [rbp - 0x10], r8
    *(bytes<0>*)<sym> = v3567;

    // 0x142980ec8: cmp rax, r8
    *(bytes<0>*)<sym> = v3631;

    // 0x142980ef2: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0xed0d8f1;

    // 0x142980f22: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142980f2b: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142980f3a: cmp edi, edx
    *(bytes<0>*)<sym> = 0x1f0516c4;

    // 0x142980f5f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4112;

    // 0x142980fdb: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14298101c: cmp r8, rsi
    *(bytes<0>*)<sym> = v4185;

    // 0x142981023: cmp r9, rsi
    *(bytes<0>*)<sym> = v4214;

    // 0x14298103e: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x32af304b;

    // 0x14298106c: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142981081: cmp edx, esi
    *(bytes<0>*)<sym> = 0x250b27ae;

    // 0x1429810a6: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4639;

    // 0x1429810e0: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4712;

    // 0x1429810ee: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4732;

    // 0x14298111f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xeb5a584224266ac6;

    // 0x1429811d2: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4987;

    // 0x14298121d: mov qword ptr [r15 + rcx], r8
    *(uint64_t*)0x7fff001fed60 = v4755;

    // 0x142981238: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe97279c7554e84e8;

    // 0x14298124c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5124;

    // 0x142981357: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5446;

    // 0x14298137b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc9a5d0b0c92f8889;

    // 0x1429813b3: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5551;

    // 0x1429813ca: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5459;

    // 0x142981498: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5830;

    // 0x1429814f9: cmp r12, rax
    *(bytes<0>*)<sym> = t200;

    // 0x14298156d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6099;

    // 0x14298158e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t201;
    *(uint8_t*)0x7fff001fedde = t202;
    *(uint8_t*)0x7fff001feddd = t203;
    *(uint8_t*)0x7fff001feddc = t204;
    *(uint8_t*)0x7fff001feddb = t205;
    *(uint8_t*)0x7fff001fedda = t206;
    *(uint8_t*)0x7fff001fedd9 = t207;
    *(uint64_t*)0x7fff001fedd8 = v6147;

    // 0x1429815fe: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6244;

    // 0x142981615: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t208;
    *(uint8_t*)0x7fff001fee2e = t209;
    *(uint8_t*)0x7fff001fee2d = t210;
    *(uint8_t*)0x7fff001fee2c = t211;
    *(uint8_t*)0x7fff001fee2b = t212;
    *(uint8_t*)0x7fff001fee2a = t213;
    *(uint8_t*)0x7fff001fee29 = t214;
    *(uint64_t*)0x7fff001fee28 = v6277;

    // 0x1429816a2: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v6178;

    // 0x1429816ad: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6445;

    // 0x142981702: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6522;

    // 0x142981745: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v6600;

    // 0x142981748: mov qword ptr [rax + 8], r13
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v6590;

    // 0x14298175e: mov qword ptr [rax + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v6644;

    // 0x142981769: mov qword ptr [rax + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t222;
    *(uint8_t*)0x7fff001fef46 = t223;
    *(uint8_t*)0x7fff001fef45 = t224;
    *(uint8_t*)0x7fff001fef44 = t225;
    *(uint8_t*)0x7fff001fef43 = t226;
    *(uint8_t*)0x7fff001fef42 = t227;
    *(uint8_t*)0x7fff001fef41 = t228;
    *(uint64_t*)0x7fff001fef40 = v6663;

    // 0x142981774: mov qword ptr [rax + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
    *(uint64_t*)0x7fff001fef60 = v6682;

    // 0x14298177f: mov qword ptr [rax + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t236;
    *(uint8_t*)0x7fff001fef96 = t237;
    *(uint8_t*)0x7fff001fef95 = t238;
    *(uint8_t*)0x7fff001fef94 = t239;
    *(uint8_t*)0x7fff001fef93 = t240;
    *(uint8_t*)0x7fff001fef92 = t241;
    *(uint8_t*)0x7fff001fef91 = t242;
    *(uint64_t*)0x7fff001fef90 = v6701;

    // 0x1429817a2: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6748;

    // 0x1426a4903: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v6841;

    // 0x1426a4912: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x39;
    *(uint8_t*)0x7fff001fed7e = 0xbd;
    *(uint8_t*)0x7fff001fed7d = 0x2d;
    *(uint8_t*)0x7fff001fed7c = 0x79;
    *(uint8_t*)0x7fff001fed7b = 0x24;
    *(uint8_t*)0x7fff001fed7a = 0xc5;
    *(uint8_t*)0x7fff001fed79 = 0xad;
    *(uint64_t*)0x7fff001fed78 = v6868;

    // 0x1426a491e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t250;
    *(uint8_t*)0x7fff001fedde = t251;
    *(uint8_t*)0x7fff001feddd = t252;
    *(uint8_t*)0x7fff001feddc = t253;
    *(uint8_t*)0x7fff001feddb = t254;
    *(uint8_t*)0x7fff001fedda = t255;
    *(uint8_t*)0x7fff001fedd9 = t256;
    *(uint64_t*)0x7fff001fedd8 = v6881;

    // 0x1426a4927: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t257;
    *(uint8_t*)0x7fff001fedbe = t258;
    *(uint8_t*)0x7fff001fedbd = t259;
    *(uint8_t*)0x7fff001fedbc = t260;
    *(uint8_t*)0x7fff001fedbb = t261;
    *(uint8_t*)0x7fff001fedba = t262;
    *(uint8_t*)0x7fff001fedb9 = t263;
    *(uint64_t*)0x7fff001fedb8 = v6894;

    // 0x1426a494a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x20084d1af7eb9cd;

    // 0x1426a495e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x20084d1af7eb9ce;

    // 0x1426a499e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t264;
    *(uint8_t*)0x7fff001fed36 = t265;
    *(uint8_t*)0x7fff001fed35 = t266;
    *(uint8_t*)0x7fff001fed34 = t267;
    *(uint8_t*)0x7fff001fed33 = t268;
    *(uint8_t*)0x7fff001fed32 = t269;
    *(uint8_t*)0x7fff001fed31 = t270;
    *(uint64_t*)0x7fff001fed30 = v7005;

    // 0x1426a49b5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v7020;

    // 0x1426a49c1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t271;
    *(uint8_t*)0x7fff001fed2e = t272;
    *(uint8_t*)0x7fff001fed2d = t273;
    *(uint8_t*)0x7fff001fed2c = t274;
    *(uint8_t*)0x7fff001fed2b = t275;
    *(uint8_t*)0x7fff001fed2a = t276;
    *(uint8_t*)0x7fff001fed29 = t277;
    *(uint64_t*)0x7fff001fed28 = v7033;

    // 0x1426a49d0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7046;

    // 0x1426a49ef: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
    *(uint64_t*)0x7fff001fee20 = v7063;

    // 0x1426a49fb: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t285;
    *(uint8_t*)0x7fff001fed3e = t286;
    *(uint8_t*)0x7fff001fed3d = t287;
    *(uint8_t*)0x7fff001fed3c = t288;
    *(uint8_t*)0x7fff001fed3b = t289;
    *(uint8_t*)0x7fff001fed3a = t290;
    *(uint8_t*)0x7fff001fed39 = t291;
    *(uint64_t*)0x7fff001fed38 = v7076;

    // 0x1426a4a0a: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t292;
    *(uint8_t*)0x7fff001fee2e = t293;
    *(uint8_t*)0x7fff001fee2d = t294;
    *(uint8_t*)0x7fff001fee2c = t295;
    *(uint8_t*)0x7fff001fee2b = t296;
    *(uint8_t*)0x7fff001fee2a = t297;
    *(uint8_t*)0x7fff001fee29 = t298;
    *(uint64_t*)0x7fff001fee28 = v7089;

    // 0x1426a4a16: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t299;
    *(uint8_t*)0x7fff001fed26 = t300;
    *(uint8_t*)0x7fff001fed25 = t301;
    *(uint8_t*)0x7fff001fed24 = t302;
    *(uint8_t*)0x7fff001fed23 = t303;
    *(uint8_t*)0x7fff001fed22 = t304;
    *(uint8_t*)0x7fff001fed21 = t305;
    *(uint64_t*)0x7fff001fed20 = v7102;

    // 0x1426a4a27: mov qword ptr [r14 + r11], rax
    *(uint8_t*)0x7fff001fed17 = t306;
    *(uint8_t*)0x7fff001fed16 = t307;
    *(uint8_t*)0x7fff001fed15 = t308;
    *(uint8_t*)0x7fff001fed14 = t309;
    *(uint8_t*)0x7fff001fed13 = t310;
    *(uint8_t*)0x7fff001fed12 = t311;
    *(uint8_t*)0x7fff001fed11 = t312;
    *(uint64_t*)0x7fff001fed10 = v7061;

    // 0x1426a4a5f: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001fed17 = t264;
    *(uint8_t*)0x7fff001fed16 = t265;
    *(uint8_t*)0x7fff001fed15 = t266;
    *(uint8_t*)0x7fff001fed14 = t267;
    *(uint8_t*)0x7fff001fed13 = t268;
    *(uint8_t*)0x7fff001fed12 = t269;
    *(uint8_t*)0x7fff001fed11 = t270;
    *(uint64_t*)0x7fff001fed10 = v7005;

    // 0x1426a4a97: mov qword ptr [r11 + rax], rbx
    *(uint8_t*)0x7fff001fed17 = t313;
    *(uint8_t*)0x7fff001fed16 = t314;
    *(uint8_t*)0x7fff001fed15 = t315;
    *(uint8_t*)0x7fff001fed14 = t316;
    *(uint8_t*)0x7fff001fed13 = t317;
    *(uint8_t*)0x7fff001fed12 = t318;
    *(uint8_t*)0x7fff001fed11 = t319;
    *(uint64_t*)0x7fff001fed10 = v7059;

    // 0x1426a4acf: mov qword ptr [r11 + rax], r9
    *(uint64_t*)0x7fff001fed10 = v6983;

    // 0x1426a4b0a: mov qword ptr [r9 + rax], r8
    *(uint8_t*)0x7fff001fed17 = t320;
    *(uint8_t*)0x7fff001fed16 = t321;
    *(uint8_t*)0x7fff001fed15 = t322;
    *(uint8_t*)0x7fff001fed14 = t323;
    *(uint8_t*)0x7fff001fed13 = t324;
    *(uint8_t*)0x7fff001fed12 = t325;
    *(uint8_t*)0x7fff001fed11 = t326;
    *(uint64_t*)0x7fff001fed10 = v7018;

    // 0x1426a4b46: mov qword ptr [r8 + rax], rsi
    *(uint8_t*)0x7fff001fed17 = t327;
    *(uint8_t*)0x7fff001fed16 = t328;
    *(uint8_t*)0x7fff001fed15 = t329;
    *(uint8_t*)0x7fff001fed14 = t330;
    *(uint8_t*)0x7fff001fed13 = t331;
    *(uint8_t*)0x7fff001fed12 = t332;
    *(uint8_t*)0x7fff001fed11 = t333;
    *(uint64_t*)0x7fff001fed10 = v7429;

    // 0x1426a4b85: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fed17 = t334;
    *(uint8_t*)0x7fff001fed16 = t335;
    *(uint8_t*)0x7fff001fed15 = t336;
    *(uint8_t*)0x7fff001fed14 = t337;
    *(uint8_t*)0x7fff001fed13 = t338;
    *(uint8_t*)0x7fff001fed12 = t339;
    *(uint8_t*)0x7fff001fed11 = t340;
    *(uint64_t*)0x7fff001fed10 = v7495;

    // 0x1426a4bbd: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fed17 = t285;
    *(uint8_t*)0x7fff001fed16 = t286;
    *(uint8_t*)0x7fff001fed15 = t287;
    *(uint8_t*)0x7fff001fed14 = t288;
    *(uint8_t*)0x7fff001fed13 = t289;
    *(uint8_t*)0x7fff001fed12 = t290;
    *(uint8_t*)0x7fff001fed11 = t291;
    *(uint64_t*)0x7fff001fed10 = v7076;

    // 0x1426a4beb: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v7475;

    // 0x1426a4c03: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed17 = t341;
    *(uint8_t*)0x7fff001fed16 = t342;
    *(uint8_t*)0x7fff001fed15 = t343;
    *(uint8_t*)0x7fff001fed14 = t344;
    *(uint8_t*)0x7fff001fed13 = t345;
    *(uint8_t*)0x7fff001fed12 = t346;
    *(uint8_t*)0x7fff001fed11 = t347;
    *(uint64_t*)0x7fff001fed10 = v7634;

    // 0x1426a4c51: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6949;

    // 0x1426a4c59: mov qword ptr [rdi + rax], r8
    *(uint64_t*)0x7fff001fed10 = v7705;

    // 0x1426a4c7b: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7752;

    // 0x1426a4ca3: mov qword ptr [rdi + rcx], rax
    *(uint64_t*)0x7fff001fed10 = v7686;

    // 0x1426a4cd3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb2cd5a5cfc1a045c;

    // 0x1426a4cda: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7870;

    // 0x1426a4d0a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x99;
    *(uint8_t*)0x7fff001fedfe = 0x2d;
    *(uint8_t*)0x7fff001fedfd = 0xaa;
    *(uint8_t*)0x7fff001fedfc = 0x52;
    *(uint8_t*)0x7fff001fedfb = 0x98;
    *(uint8_t*)0x7fff001fedfa = 0x19;
    *(uint8_t*)0x7fff001fedf9 = 0xd6;
    *(uint64_t*)0x7fff001fedf8 = v6907;

    // 0x1426a4d6f: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v6720;

    // 0x1426a4d76: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xf0003dc3;

    // 0x1426a4d99: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xf0000015;

    // 0x1426a4d9f: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0xfffffeb;

    // 0x1426a4e46: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0xff;
    *(uint8_t*)0x7fff001fed84 = 0xfe;
    *(uint8_t*)0x7fff001fed83 = 0xbf;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xc2;
    *(uint64_t*)0x7fff001fed80 = v8244;

    // 0x1426a4ebf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa4a4f8a400932d64;

    // 0x1426a4efe: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8538;

    // 0x1426a4f4a: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8496;

    // 0x1426a4f66: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xc1;
    *(uint8_t*)0x7fff001fed5e = 0x6a;
    *(uint8_t*)0x7fff001fed5d = 0xa4;
    *(uint8_t*)0x7fff001fed5c = 0x19;
    *(uint8_t*)0x7fff001fed5b = 0xda;
    *(uint8_t*)0x7fff001fed5a = 0xf0;
    *(uint8_t*)0x7fff001fed59 = 0x1b;
    *(uint64_t*)0x7fff001fed58 = v8640;

    // 0x1426a4ff1: cmp rsi, rdx
    *(bytes<0>*)<sym> = v8782;

    // 0x1426a5028: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8871;

    // 0x1426a507b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8966;

    // 0x1426a5095: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9001;

    // 0x1426a50f6: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v9122;

    // 0x1426a5116: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xde;
    *(uint8_t*)0x7fff001fed6e = 0xf;
    *(uint8_t*)0x7fff001fed6d = 0xc9;
    *(uint8_t*)0x7fff001fed6c = 0xfb;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0x4d;
    *(uint8_t*)0x7fff001fed69 = 0xe2;
    *(uint64_t*)0x7fff001fed68 = v9160;

    // 0x1426a5134: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0xd5;
    *(uint8_t*)0x7fff001fed92 = 0xdd;
    *(uint8_t*)0x7fff001fed91 = 0xd5;
    *(uint64_t*)0x7fff001fed90 = v9203;

    // 0x1426a51cf: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8791;

    // 0x1426a5218: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9467;

    // 0x1426a522b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x14;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v9505;

    // 0x1426a5235: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd4;
    *(uint8_t*)0x7fff001fed4e = 0x36;
    *(uint8_t*)0x7fff001fed4d = 0x80;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x6;
    *(uint8_t*)0x7fff001fed4a = 0xa;
    *(uint8_t*)0x7fff001fed49 = 0xe0;
    *(uint64_t*)0x7fff001fed48 = v9524;

    // 0x1426a5282: mov qword ptr [rcx + rdi], rbx
    *(uint64_t*)0x7fff001fed10 = v8823;

    // 0x1426a529a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdf10ef6e854197d1;

    // 0x1426a52a8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9653;

    // 0x1426a52bd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9677;

    // 0x1426a5308: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x90;
    *(uint8_t*)0x7fff001fed46 = 0xb;
    *(uint8_t*)0x7fff001fed45 = 0x9a;
    *(uint8_t*)0x7fff001fed44 = 0x78;
    *(uint8_t*)0x7fff001fed43 = 0x4c;
    *(uint8_t*)0x7fff001fed42 = 0x7a;
    *(uint8_t*)0x7fff001fed41 = 0x55;
    *(uint64_t*)0x7fff001fed40 = v9770;

    // 0x1426a53d7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9999;

    // 0x1426a5418: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fed17 = 0x58;
    *(uint8_t*)0x7fff001fed16 = 0xa7;
    *(uint8_t*)0x7fff001fed15 = 0x2;
    *(uint8_t*)0x7fff001fed14 = 0xb7;
    *(uint64_t*)0x7fff001fed10 = v9057;

    // 0x1426a5436: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x426efeede8e7d802;

    // 0x1426a544b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10128;

    // 0x1426a5481: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x17;
    *(uint8_t*)0x7fff001fed56 = 0xaa;
    *(uint8_t*)0x7fff001fed55 = 0x42;
    *(uint8_t*)0x7fff001fed54 = 0x10;
    *(uint8_t*)0x7fff001fed53 = 0x4a;
    *(uint8_t*)0x7fff001fed52 = 0x1a;
    *(uint8_t*)0x7fff001fed51 = 0x6a;
    *(uint64_t*)0x7fff001fed50 = v10201;

    // 0x1426a556b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10469;

    // 0x1426a55b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xea969d98fa50840f;

    // 0x1426a55ed: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10623;

    // 0x1426a55fb: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x55;
    *(uint8_t*)0x7fff001fed66 = 0x9b;
    *(uint8_t*)0x7fff001fed65 = 0x8a;
    *(uint8_t*)0x7fff001fed64 = 0x22;
    *(uint8_t*)0x7fff001fed63 = 0xa7;
    *(uint8_t*)0x7fff001fed62 = 0xa9;
    *(uint8_t*)0x7fff001fed61 = 0x88;
    *(uint64_t*)0x7fff001fed60 = v10652;

    // 0x1426a5671: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a5696: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a56ab: mov qword ptr [r10 + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10886;

    // 0x1426a56af: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a5715: mov dword ptr [rcx + rbx], r11d
    *(uint8_t*)0x7fff001fed13 = 0xd5;
    *(uint8_t*)0x7fff001fed12 = 0xdd;
    *(uint8_t*)0x7fff001fed11 = 0xd5;
    *(uint32_t*)0x7fff001fed10 = 0xd5ddd5ca;

    // 0x1426a57da: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7dcde5f42c0fe3ae;

    // 0x1426a5819: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x28;
    *(uint8_t*)0x7fff001fedd6 = 0x80;
    *(uint8_t*)0x7fff001fedd5 = 0x30;
    *(uint8_t*)0x7fff001fedd4 = 0xe4;
    *(uint8_t*)0x7fff001fedd3 = 0x45;
    *(uint8_t*)0x7fff001fedd2 = 0x60;
    *(uint8_t*)0x7fff001fedd1 = 0xea;
    *(uint64_t*)0x7fff001fedd0 = v11301;

    // 0x1426a5857: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11250;

    // 0x1426a585e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xd8;
    *(uint8_t*)0x7fff001fee16 = 0x4d;
    *(uint8_t*)0x7fff001fee15 = 0xcf;
    *(uint8_t*)0x7fff001fee14 = 0x81;
    *(uint8_t*)0x7fff001fee13 = 0xe1;
    *(uint8_t*)0x7fff001fee12 = 0x20;
    *(uint8_t*)0x7fff001fee11 = 0x46;
    *(uint64_t*)0x7fff001fee10 = v11406;

    // 0x1426a588a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v11474;

    // 0x1426a5907: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11640;

    // 0x1426a59c2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11832;

    // 0x1426a59d0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11868;

    // 0x1426a59db: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t348;
    *(uint8_t*)0x7fff001fedbe = t349;
    *(uint8_t*)0x7fff001fedbd = t350;
    *(uint8_t*)0x7fff001fedbc = t351;
    *(uint8_t*)0x7fff001fedbb = t352;
    *(uint8_t*)0x7fff001fedba = t353;
    *(uint8_t*)0x7fff001fedb9 = t354;
    *(uint64_t*)0x7fff001fedb8 = v11890;

    // 0x1426a5ac0: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a5aca: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1426a5af3: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a5af9: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a5b08: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1426a5b13: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd8;
    *(uint8_t*)0x7fff001fee46 = 0x4d;
    *(uint8_t*)0x7fff001fee45 = 0xcf;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0xe1;
    *(uint8_t*)0x7fff001fee42 = 0x20;
    *(uint8_t*)0x7fff001fee41 = 0x46;
    *(uint64_t*)0x7fff001fee40 = v12293;

    // 0x1426a5b1a: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12306;

    // 0x1426a5b22: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t355;
    *(uint8_t*)0x7fff001fee76 = t356;
    *(uint8_t*)0x7fff001fee75 = t357;
    *(uint8_t*)0x7fff001fee74 = t358;
    *(uint8_t*)0x7fff001fee73 = t359;
    *(uint8_t*)0x7fff001fee72 = t360;
    *(uint8_t*)0x7fff001fee71 = t361;
    *(uint64_t*)0x7fff001fee70 = v12319;

    // 0x1426a5b26: mov qword ptr [rax + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t362;
    *(uint8_t*)0x7fff001fee96 = t363;
    *(uint8_t*)0x7fff001fee95 = t364;
    *(uint8_t*)0x7fff001fee94 = t365;
    *(uint8_t*)0x7fff001fee93 = t366;
    *(uint8_t*)0x7fff001fee92 = t367;
    *(uint8_t*)0x7fff001fee91 = t368;
    *(uint64_t*)0x7fff001fee90 = v11985;

    // 0x1426a5b2a: mov qword ptr [rax + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v12103;

    // 0x1426a5b3d: test r15d, 0xff00001
    *(bytes<0>*)<sym> = 0xff00001;

    // 0x1426a5b7d: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12446;

    // 0x1426a5cf5: mov qword ptr [rdx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v12809;

    // 0x1426a5d11: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12846;

    // 0x1426a5dd1: mov qword ptr [rcx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13059;

    // 0x1426a5dec: mov qword ptr [rcx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13090;

    // 0x1403fef69: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x1403fef6e;

    // 0x1403fef76: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x1403fef7a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t369;
    *(uint8_t*)0x7fff001feff6 = t370;
    *(uint8_t*)0x7fff001feff5 = t371;
    *(uint8_t*)0x7fff001feff4 = t372;
    *(uint8_t*)0x7fff001feff3 = t373;
    *(uint8_t*)0x7fff001feff2 = t374;
    *(uint8_t*)0x7fff001feff1 = t375;
    *(uint64_t*)0x7fff001feff0 = v13339;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t376;
    *(uint8_t*)0x7fff001fefee = t377;
    *(uint8_t*)0x7fff001fefed = t378;
    *(uint8_t*)0x7fff001fefec = t379;
    *(uint8_t*)0x7fff001fefeb = t380;
    *(uint8_t*)0x7fff001fefea = t381;
    *(uint8_t*)0x7fff001fefe9 = t382;
    *(uint64_t*)0x7fff001fefe8 = v13347;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t383;
    *(uint8_t*)0x7fff001fefe6 = t384;
    *(uint8_t*)0x7fff001fefe5 = t385;
    *(uint8_t*)0x7fff001fefe4 = t386;
    *(uint8_t*)0x7fff001fefe3 = t387;
    *(uint8_t*)0x7fff001fefe2 = t388;
    *(uint8_t*)0x7fff001fefe1 = t389;
    *(uint64_t*)0x7fff001fefe0 = v13379;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t390;
    *(uint8_t*)0x7fff001fefde = t391;
    *(uint8_t*)0x7fff001fefdd = t392;
    *(uint8_t*)0x7fff001fefdc = t393;
    *(uint8_t*)0x7fff001fefdb = t394;
    *(uint8_t*)0x7fff001fefda = t395;
    *(uint8_t*)0x7fff001fefd9 = t396;
    *(uint64_t*)0x7fff001fefd8 = v13377;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd254aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
