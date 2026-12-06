# Devirtualized pseudocode — chain bdll_1803d1912

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1912` |
| seed | `0xf24b340562ba4793` |
| insns_emulated | `4000` |
| expected_insns | `1227` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a6aeb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1181 |
| raw mem_writes | 6852 |
| stmts after lifting | 8033 |
| constant-only writes before fold | 7054 |
| constant-only writes after fold  | 7054 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 6324 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a6aed
```

## CSE common sub-expressions

```
    t1 = (v4353 - v4305)
    t2 = (v4589 + v4355)
    t3 = (v4635 + v4627)
    t4 = (v6065 ^ v6061)
    t5 = (v6067 * v6061)
    t6 = (v6095 >> 0xa)
    t7 = (v6118 >> 0x20)
    t8 = zext<?>(v6127)
    t9 = (v6120 >> (zext<64>(extract<7:0>(v6099)) & 0x3f))
   t10 = (v6151 ^ v6149)
   t11 = (v6153 * v6149)
   t12 = (v6164 >> 0xa)
   t13 = (v6130 ^ v6074)
   t14 = (v6192 >> 0x20)
   t15 = zext<?>(v6201)
   t16 = (v6194 >> (zext<64>(extract<7:0>(v6168)) & 0x3f))
   t17 = (v6185 * v6211)
   t18 = (v6204 ^ v6160)
   t19 = (v6217 * v6149)
   t20 = (v6230 ^ v6228)
   t21 = (v6232 * v6228)
   t22 = (v6243 >> 0xa)
   t23 = (v6213 ^ v6224)
   t24 = (v6261 >> 0x20)
   t25 = zext<?>(v6270)
   t26 = (v6263 >> (zext<64>(extract<7:0>(v6247)) & 0x3f))
   t27 = (v6280 ^ v6254)
   t28 = (v6273 ^ v6239)
   t29 = (v6289 * v6228)
   t30 = (v6296 ^ v6224)
   t31 = (v6307 ^ v6300)
   t32 = (v6309 | v6282)
   t33 = concat(0x0, ((v6349 == 1) ? 0x1 : 0x0))
   t34 = (v6361 ^ v6359)
   t35 = (v6363 * v6359)
   t36 = (v6374 >> 0xa)
   t37 = (v6408 >> 0x20)
   t38 = zext<?>(v6417)
   t39 = (v6410 >> (zext<64>(extract<7:0>(v6378)) & 0x3f))
   t40 = (v6420 ^ v6370)
   t41 = (v6427 * v6359)
   t42 = (v6434 ^ v6224)
   t43 = concat(0x0, ((v6467 == 1) ? 0x1 : 0x0))
   t44 = (v6475 ^ v6473)
   t45 = (v6477 * v6473)
   t46 = (v6488 >> 0xa)
   t47 = (v6516 >> 0x20)
   t48 = zext<?>(v6525)
   t49 = (v6518 >> (zext<64>(extract<7:0>(v6492)) & 0x3f))
   t50 = (v6528 ^ v6484)
   t51 = (v6561 * v6473)
   t52 = (v6568 ^ v6224)
   t53 = (v6624 + v6616)
   t54 = (v6932 * v6867)
   t55 = (v7035 * v7037)
   t56 = (v7039 + v7055)
   t57 = (v7063 - v7017)
   t58 = (v7055 + v7037)
   t59 = (v7174 - v7188)
   t60 = (v7404 >> 0x27)
   t61 = (v7432 * v7434)
   t62 = (v7434 - v7406)
   t63 = (v7436 - v7454)
   t64 = zext<?>(v7500)
   t65 = zext<?>(v7503)
   t66 = zext<?>(v7520)
   t67 = (v7134 - v7470)
   t68 = zext<?>(v7625)
   t69 = zext<?>(v7630)
   t70 = zext<?>(v7638)
   t71 = zext<?>(v7647)
   t72 = zext<?>(v7650)
   t73 = zext<?>(v7659)
   t74 = (v7667 >> 0x19)
   t75 = (v7676 >> 0x18)
   t76 = zext<?>(v7685)
   t77 = concat(0x0, ((v7702 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, (((~(v7719) & ~(v7723)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v7727)
   t80 = zext<?>(v7738)
   t81 = zext<?>(v7743)
   t82 = zext<?>(v7751)
   t83 = zext<?>(v7760)
   t84 = zext<?>(v7769)
   t85 = (v7761 << 0x19)
   t86 = (v7660 | v7777)
   t87 = (v7791 >> 0x32)
   t88 = (v7498 >> 0x31)
   t89 = zext<?>(v7807)
   t90 = concat(0x0, ((v7824 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, ((v7844 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v7848)
   t93 = zext<?>(v7856)
   t94 = zext<?>(v7864)
   t95 = zext<?>(v7872)
   t96 = concat(0x0, ((v7893 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v7897)
   t98 = concat(0x0, (((~(v7914) & ~(v7918)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v7922)
  t100 = zext<?>(v7930)
  t101 = zext<?>(v7939)
  t102 = zext<?>(v7948)
  t103 = (v7957 & v7784)
  t104 = (v7959 - v7470)
  t105 = zext<?>(v7982)
  t106 = (v7983 << 0x32)
  t107 = (v7974 + v7991)
  t108 = (v8105 & v8097)
  t109 = (v8114 * v8116)
  t110 = (v8116 - v8107)
  t111 = (v8118 - v8138)
  t112 = (v8160 - v8138)
  t113 = (v8727 + v8725)
  t114 = (v9211 << 0x27)
  t115 = (v9231 | v9044)
  t116 = extract<63:56>(v2059)
  t117 = extract<55:48>(v2059)
  t118 = extract<47:40>(v2059)
  t119 = extract<39:32>(v2059)
  t120 = extract<31:24>(v2059)
  t121 = extract<23:16>(v2059)
  t122 = extract<15:8>(v2059)
  t123 = extract<63:56>(v2050)
  t124 = extract<55:48>(v2050)
  t125 = extract<47:40>(v2050)
  t126 = extract<39:32>(v2050)
  t127 = extract<31:24>(v2050)
  t128 = extract<23:16>(v2050)
  t129 = extract<15:8>(v2050)
  t130 = extract<63:56>(v2056)
  t131 = extract<55:48>(v2056)
  t132 = extract<47:40>(v2056)
  t133 = extract<39:32>(v2056)
  t134 = extract<31:24>(v2056)
  t135 = extract<23:16>(v2056)
  t136 = extract<15:8>(v2056)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2049)
  t145 = extract<55:48>(v2049)
  t146 = extract<47:40>(v2049)
  t147 = extract<39:32>(v2049)
  t148 = extract<31:24>(v2049)
  t149 = extract<23:16>(v2049)
  t150 = extract<15:8>(v2049)
  t151 = extract<63:56>(v2055)
  t152 = extract<55:48>(v2055)
  t153 = extract<47:40>(v2055)
  t154 = extract<39:32>(v2055)
  t155 = extract<31:24>(v2055)
  t156 = extract<23:16>(v2055)
  t157 = extract<15:8>(v2055)
  t158 = extract<63:56>(v2054)
  t159 = extract<55:48>(v2054)
  t160 = extract<47:40>(v2054)
  t161 = extract<39:32>(v2054)
  t162 = extract<31:24>(v2054)
  t163 = extract<23:16>(v2054)
  t164 = extract<15:8>(v2054)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2247)
  t173 = extract<55:48>(v2247)
  t174 = extract<47:40>(v2247)
  t175 = extract<39:32>(v2247)
  t176 = extract<31:24>(v2247)
  t177 = extract<23:16>(v2247)
  t178 = extract<15:8>(v2247)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2053)
  t187 = extract<55:48>(v2053)
  t188 = extract<47:40>(v2053)
  t189 = extract<39:32>(v2053)
  t190 = extract<31:24>(v2053)
  t191 = extract<23:16>(v2053)
  t192 = extract<15:8>(v2053)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v3496)
  t201 = extract<55:48>(v3496)
  t202 = extract<47:40>(v3496)
  t203 = extract<39:32>(v3496)
  t204 = extract<31:24>(v3496)
  t205 = extract<23:16>(v3496)
  t206 = extract<15:8>(v3496)
  t207 = extract<63:56>(v3509)
  t208 = extract<55:48>(v3509)
  t209 = extract<47:40>(v3509)
  t210 = extract<39:32>(v3509)
  t211 = extract<31:24>(v3509)
  t212 = extract<23:16>(v3509)
  t213 = extract<15:8>(v3509)
  t214 = extract<63:56>(v3535)
  t215 = extract<55:48>(v3535)
  t216 = extract<47:40>(v3535)
  t217 = extract<39:32>(v3535)
  t218 = extract<31:24>(v3535)
  t219 = extract<23:16>(v3535)
  t220 = extract<15:8>(v3535)
  t221 = extract<63:56>(v3548)
  t222 = extract<55:48>(v3548)
  t223 = extract<47:40>(v3548)
  t224 = extract<39:32>(v3548)
  t225 = extract<31:24>(v3548)
  t226 = extract<23:16>(v3548)
  t227 = extract<15:8>(v3548)
  t228 = extract<63:56>(v3561)
  t229 = extract<55:48>(v3561)
  t230 = extract<47:40>(v3561)
  t231 = extract<39:32>(v3561)
  t232 = extract<31:24>(v3561)
  t233 = extract<23:16>(v3561)
  t234 = extract<15:8>(v3561)
  t235 = extract<63:56>(v3574)
  t236 = extract<55:48>(v3574)
  t237 = extract<47:40>(v3574)
  t238 = extract<39:32>(v3574)
  t239 = extract<31:24>(v3574)
  t240 = extract<23:16>(v3574)
  t241 = extract<15:8>(v3574)
  t242 = extract<63:56>(v3587)
  t243 = extract<55:48>(v3587)
  t244 = extract<47:40>(v3587)
  t245 = extract<39:32>(v3587)
  t246 = extract<31:24>(v3587)
  t247 = extract<23:16>(v3587)
  t248 = extract<15:8>(v3587)
  t249 = extract<63:56>(v3600)
  t250 = extract<55:48>(v3600)
  t251 = extract<47:40>(v3600)
  t252 = extract<39:32>(v3600)
  t253 = extract<31:24>(v3600)
  t254 = extract<23:16>(v3600)
  t255 = extract<15:8>(v3600)
  t256 = extract<63:56>(v3613)
  t257 = extract<55:48>(v3613)
  t258 = extract<47:40>(v3613)
  t259 = extract<39:32>(v3613)
  t260 = extract<31:24>(v3613)
  t261 = extract<23:16>(v3613)
  t262 = extract<15:8>(v3613)
  t263 = extract<63:56>(v4637)
  t264 = extract<55:48>(v4637)
  t265 = extract<47:40>(v4637)
  t266 = extract<39:32>(v4637)
  t267 = extract<31:24>(v4637)
  t268 = extract<23:16>(v4637)
  t269 = extract<15:8>(v4637)
  t270 = extract<31:0>(v6099)
  t271 = extract<31:0>(v6168)
  t272 = extract<31:0>(v6247)
  t273 = extract<31:0>(v6378)
  t274 = (v6445 - v6452)
  t275 = extract<31:0>(v6492)
  t276 = extract<63:56>(v6572)
  t277 = extract<55:48>(v6572)
  t278 = extract<47:40>(v6572)
  t279 = extract<39:32>(v6572)
  t280 = extract<31:24>(v6572)
  t281 = extract<23:16>(v6572)
  t282 = extract<15:8>(v6572)
  t283 = extract<31:0>(v7498)
  t284 = (v7500 & 0xb30ae)
  t285 = extract<31:0>((v7504 * 0x2))
  t286 = extract<63:56>(v7525)
  t287 = extract<55:48>(v7525)
  t288 = extract<47:40>(v7525)
  t289 = extract<39:32>(v7525)
  t290 = extract<31:24>(v7525)
  t291 = extract<23:16>(v7525)
  t292 = extract<15:8>(v7525)
  t293 = extract<63:56>(v7470)
  t294 = extract<55:48>(v7470)
  t295 = extract<47:40>(v7470)
  t296 = extract<39:32>(v7470)
  t297 = extract<31:24>(v7470)
  t298 = extract<23:16>(v7470)
  t299 = extract<15:8>(v7470)
  t300 = extract<63:56>(v7606)
  t301 = extract<55:48>(v7606)
  t302 = extract<47:40>(v7606)
  t303 = extract<39:32>(v7606)
  t304 = extract<31:24>(v7606)
  t305 = extract<23:16>(v7606)
  t306 = extract<15:8>(v7606)
  t307 = extract<31:0>((v7498 + v7496))
  t308 = (v7625 & 0x1ffffff)
  t309 = -(v7520)
  t310 = extract<31:0>((v7498 + v7639))
  t311 = (v7647 + 0xb30ae)
  t312 = (v7650 & 0x1ffffff)
  t313 = (extract<31:0>(v7678) & 0x1b82f6c)
  t314 = (v7630 - 0xb30ae)
  t315 = (v7659 - v7630)
  t316 = (extract<31:0>(v7669) + extract<31:0>(v7708))
  t317 = extract<31:0>((v7728 + v7736))
  t318 = (v7738 & 0x1ffffff)
  t319 = (v7738 - v7685)
  t320 = (v7751 - extract<31:0>(v7725))
  t321 = (0x1ffffff & v7760)
  t322 = (extract<31:0>(v7800) & 0x181d)
  t323 = (v7743 - 0x1dc17b6)
  t324 = (v7727 & 0x1ffffff)
  t325 = (extract<31:0>(v7846) & extract<31:0>(v7708))
  t326 = (v7848 | extract<31:0>(v7830))
  t327 = (v7685 | extract<31:0>(v7725))
  t328 = -(v7864)
  t329 = (v7872 & 0x1ffffff)
  t330 = (extract<31:0>(v7895) & extract<31:0>(v7725))
  t331 = (v7769 - v7743)
  t332 = (extract<31:0>(v7920) | v7897)
  t333 = (v7922 + v7807)
  t334 = (v7856 + extract<31:0>(v7793))
  t335 = (v7939 - v7930)
  t336 = (v7948 + 0xc0e)
  t337 = extract<63:56>(v8298)
  t338 = extract<55:48>(v8298)
  t339 = extract<47:40>(v8298)
  t340 = extract<39:32>(v8298)
  t341 = extract<31:24>(v8298)
  t342 = extract<23:16>(v8298)
  t343 = extract<15:8>(v8298)
  t344 = extract<63:56>(v8058)
  t345 = extract<55:48>(v8058)
  t346 = extract<47:40>(v8058)
  t347 = extract<39:32>(v8058)
  t348 = extract<31:24>(v8058)
  t349 = extract<23:16>(v8058)
  t350 = extract<15:8>(v8058)
  t351 = extract<63:56>(v8241)
  t352 = extract<55:48>(v8241)
  t353 = extract<47:40>(v8241)
  t354 = extract<39:32>(v8241)
  t355 = extract<31:24>(v8241)
  t356 = extract<23:16>(v8241)
  t357 = extract<15:8>(v8241)
  t358 = extract<63:56>(v8409)
  t359 = extract<55:48>(v8409)
  t360 = extract<47:40>(v8409)
  t361 = extract<39:32>(v8409)
  t362 = extract<31:24>(v8409)
  t363 = extract<23:16>(v8409)
  t364 = extract<15:8>(v8409)
  t365 = extract<63:56>(v9038)
  t366 = extract<55:48>(v9038)
  t367 = extract<47:40>(v9038)
  t368 = extract<39:32>(v9038)
  t369 = extract<31:24>(v9038)
  t370 = extract<23:16>(v9038)
  t371 = extract<15:8>(v9038)
  t372 = extract<63:56>(v9042)
  t373 = extract<55:48>(v9042)
  t374 = extract<47:40>(v9042)
  t375 = extract<39:32>(v9042)
  t376 = extract<31:24>(v9042)
  t377 = extract<23:16>(v9042)
  t378 = extract<15:8>(v9042)
  t379 = extract<63:56>(v9058)
  t380 = extract<55:48>(v9058)
  t381 = extract<47:40>(v9058)
  t382 = extract<39:32>(v9058)
  t383 = extract<31:24>(v9058)
  t384 = extract<23:16>(v9058)
  t385 = extract<15:8>(v9058)
  t386 = extract<63:56>(v9016)
  t387 = extract<55:48>(v9016)
  t388 = extract<47:40>(v9016)
  t389 = extract<39:32>(v9016)
  t390 = extract<31:24>(v9016)
  t391 = extract<23:16>(v9016)
  t392 = extract<15:8>(v9016)
  t393 = extract<63:56>(v9072)
  t394 = extract<55:48>(v9072)
  t395 = extract<47:40>(v9072)
  t396 = extract<39:32>(v9072)
  t397 = extract<31:24>(v9072)
  t398 = extract<23:16>(v9072)
  t399 = extract<15:8>(v9072)
  t400 = extract<63:56>(v9050)
  t401 = extract<55:48>(v9050)
  t402 = extract<47:40>(v9050)
  t403 = extract<39:32>(v9050)
  t404 = extract<31:24>(v9050)
  t405 = extract<23:16>(v9050)
  t406 = extract<15:8>(v9050)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815dea4e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180559b7f: mov rbp, rsp
    rbp = v2770;

    // 0x180559b89: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180559c26: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180559c40: mov rcx, rdx
    rcx = v2969;

    // 0x180559c46: sub rcx, rdi
    rcx = v3001;

    // 0x180559c56: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180559c74: mov r10, rsi
    r10 = v3048;

    // 0x180559c77: xor r10, r14
    r10 = v3050;

    // 0x180559c8f: mov rdx, r10
    rdx = v3061;

    // 0x180559c98: add rax, rdi
    rax = v3040;

    // 0x180559c9b: mov rdi, r10
    rdi = v3061;

    // 0x180559cb1: mov rbx, rsi
    rbx = v3048;

    // 0x180559cb4: xor rbx, r11
    rbx = v3119;

    // 0x180559cbb: mov rdx, rbx
    rdx = v3130;

    // 0x180559cc8: add rax, r8
    rax = v3093;

    // 0x180559ccb: mov r8, rbx
    r8 = v3130;

    // 0x180559cd7: xor rdi, r10
    rdi = v3061;

    // 0x180559cde: xor r8, rbx
    r8 = v3130;

    // 0x180559ceb: mov r10, rsi
    r10 = v3048;

    // 0x180559cee: xor r10, r9
    r10 = v3193;

    // 0x180559cf5: mov rdx, r10
    rdx = v3204;

    // 0x180559d09: mov r11, r10
    r11 = v3204;

    // 0x180559d12: shr r11, cl
    r11 = v3239;

    // 0x180559d43: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2792;

    // 0x180559d81: xor rsi, r14
    rsi = v3360;

    // 0x180559d88: mov rdx, rsi
    rdx = v3369;

    // 0x180559d91: mov r11, rsi
    r11 = v3369;

    // 0x180559d9a: shr r11, cl
    r11 = v3386;

    // 0x180559dea: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180559df5: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180559e01: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180559e0d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180559e19: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180559e25: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180559e34: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180559e43: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180559e52: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180559e61: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180559e70: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180559eca: mov r9, qword ptr [rbp - 0x28]
    r9 = v2969;

    // 0x180559ed1: sub r15, rcx
    r15 = v3695;

    // 0x180559ed8: add r10, rcx
    r10 = v3711;

    // 0x180559edb: mov rax, qword ptr [rbp - 0xd8]
    rax = v2911;

    // 0x180559ee2: or rax, r8
    rax = v3727;

    // 0x180559ee9: imul r15, rax
    r15 = v3703;

    // 0x180559f08: mov r11, rax
    r11 = v3761;

    // 0x180559f0b: xor r11, rdi
    r11 = v3763;

    // 0x180559f12: mov rdx, r11
    rdx = v3774;

    // 0x180559f1f: mov r10, r11
    r10 = v3774;

    // 0x180559f3c: mov r12, rax
    r12 = v3761;

    // 0x180559f3f: xor r12, r15
    r12 = v3809;

    // 0x180559f46: mov rdx, r12
    rdx = v3831;

    // 0x180559f4f: xor r10, r11
    r10 = v3774;

    // 0x180559f56: mov rdi, r12
    rdi = v3831;

    // 0x180559f62: xor rdi, r12
    rdi = v3831;

    // 0x180559f76: mov r15, rax
    r15 = v3761;

    // 0x180559f79: xor r15, r11
    r15 = v3893;

    // 0x180559f80: mov rdx, r15
    rdx = v3904;

    // 0x180559f96: mov r10, r15
    r10 = v3904;

    // 0x180559fee: xor rax, rsi
    rax = v4019;

    // 0x180559ff5: mov rdx, rax
    rdx = v4028;

    // 0x180559ffe: mov r12, rax
    r12 = v4028;

    // 0x18055a036: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3304;

    // 0x18055a042: mov rdx, rcx
    rdx = v4110;

    // 0x18055a048: sub r10, rax
    r10 = v4127;

    // 0x18055a04b: mov r14, qword ptr [rbp - 0x38]
    r14 = v2965;

    // 0x18055a052: add r15, rax
    r15 = v4145;

    // 0x18055a055: mov r11, qword ptr [rbp - 0x20]
    r11 = v3729;

    // 0x18055a059: imul r10, r11
    r10 = v4135;

    // 0x18055a06e: mov r15, rbx
    r15 = v3293;

    // 0x18055a081: mov rbx, rdi
    rbx = v4117;

    // 0x18055a088: mov rdi, rdx
    rdi = v4125;

    // 0x18055a092: sub rax, rcx
    rax = v4217;

    // 0x18055a098: add rsi, rcx
    rsi = v4233;

    // 0x18055a09b: imul rax, r11
    rax = v4225;

    // 0x18055a0b3: mov rcx, rbx
    rcx = v4207;

    // 0x18055a0c6: mov rcx, r14
    rcx = v4143;

    // 0x18055a0c9: mov r10, r14
    r10 = v4143;

    // 0x18055a0ea: mov r14, rdi
    r14 = v4211;

    // 0x18055a0ed: add r11, rdx
    r11 = v4325;

    // 0x18055a0f0: mov r9, qword ptr [rbp - 0x18]
    r9 = v2952;

    // 0x18055a0f8: mov rax, qword ptr [rbp - 0xe0]
    rax = v3600;

    // 0x18055a0ff: sub rax, rsi
    rax = t1;

    // 0x18055a102: mov rdi, rax
    rdi = v4355;

    // 0x18055a105: sub rdi, r11
    rdi = v4363;

    // 0x18055a108: add r11, rsi
    r11 = v4305;

    // 0x18055a10f: mov r11, rsi
    r11 = v4305;

    // 0x18055a14b: mov r12, qword ptr [rbp - 0x98]
    r12 = v3626;

    // 0x18055a152: sub rdi, r12
    rdi = v4420;

    // 0x18055a155: mov r13, qword ptr [rbp - 8]
    r13 = v3639;

    // 0x18055a159: sbb rdx, r13
    rdx = v4441;

    // 0x18055a164: add rdi, r12
    rdi = v4460;

    // 0x18055a185: mov rsi, rbx
    rsi = v4207;

    // 0x18055a1a8: mov rsi, r14
    rsi = v4337;

    // 0x18055a1af: add rcx, rdi
    rcx = v4565;

    // 0x18055a1bf: add rdx, rax
    rdx = t2;

    // 0x18055a1c6: add r11, rcx
    r11 = v4392;

    // 0x18055a1d0: sub rdx, rcx
    rdx = v4596;

    // 0x18055a1dd: add rax, rdx
    rax = t3;

    // 0x18055a1ee: mov r14, r15
    r14 = v4188;

    // 0x18055a222: mov r13, r8
    r13 = v3481;

    // 0x18055a22c: add rcx, rdx
    rcx = v4696;

    // 0x18055a258: mov rdi, rsi
    rdi = v4573;

    // 0x18055a25f: mov r8, qword ptr [rbp - 0x28]
    r8 = v2969;

    // 0x18055a266: sub rax, rcx
    rax = v4780;

    // 0x18055a269: mov r11, r10
    r11 = v4303;

    // 0x18055a26f: add rdx, rcx
    rdx = v4798;

    // 0x18055a272: mov r15, qword ptr [rbp - 0x20]
    r15 = v3729;

    // 0x18055a276: imul rax, r15
    rax = v4788;

    // 0x18055a28e: mov rcx, r14
    rcx = v4658;

    // 0x18055a2ae: mov r10, qword ptr [rbp - 0x58]
    r10 = v3680;

    // 0x18055a2b2: mov r12, r10
    r12 = v4870;

    // 0x18055a2b5: xor r12, r9
    r12 = v4868;

    // 0x18055a2c4: mov rsi, r12
    rsi = v4881;

    // 0x18055a2d3: mov rdi, r12
    rdi = v4881;

    // 0x18055a2df: sub r14, rbx
    r14 = v4913;

    // 0x18055a2e2: mov r8, rbx
    r8 = v4921;

    // 0x18055a2e5: imul r14, r15
    r14 = v4943;

    // 0x18055a2fa: mov rsi, r10
    rsi = v4870;

    // 0x18055a2fd: mov rbx, r10
    rbx = v4870;

    // 0x18055a300: xor rsi, r15
    rsi = v4968;

    // 0x18055a307: mov r14, rsi
    r14 = v4981;

    // 0x18055a31f: mov r10, rcx
    r10 = v5006;

    // 0x18055a326: mov rax, rsi
    rax = v4981;

    // 0x18055a347: mov r14, rbx
    r14 = v4972;

    // 0x18055a34a: mov r11, rbx
    r11 = v4972;

    // 0x18055a34d: xor r14, r9
    r14 = v5063;

    // 0x18055a354: mov rsi, r14
    rsi = v5076;

    // 0x18055a363: mov r12, r14
    r12 = v5076;

    // 0x18055a389: mov r14, r11
    r14 = v5067;

    // 0x18055a38c: xor r14, rdi
    r14 = v5137;

    // 0x18055a393: mov rsi, r14
    rsi = v5148;

    // 0x18055a3a2: mov r9, r14
    r9 = v5148;

    // 0x18055a3ab: shr r9, cl
    r9 = v5176;

    // 0x18055a3d2: mov rdi, qword ptr [rbp - 8]
    rdi = v4637;

    // 0x18055a3de: mov r15, qword ptr [rbp - 0x48]
    r15 = v2792;

    // 0x18055a3f7: add r8, r10
    r8 = v5014;

    // 0x18055a411: mov r14, r11
    r14 = v5067;

    // 0x18055a414: xor r14, r9
    r14 = v5306;

    // 0x18055a41b: mov rsi, r14
    rsi = v5317;

    // 0x18055a423: mov rdx, r14
    rdx = v5317;

    // 0x18055a457: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3027;

    // 0x18055a45e: mov r12, r8
    r12 = v5389;

    // 0x18055a461: xor r12, r10
    r12 = v5387;

    // 0x18055a471: mov rsi, r12
    rsi = v5400;

    // 0x18055a479: mov rax, r12
    rax = v5400;

    // 0x18055a48f: mov r9, r8
    r9 = v5389;

    // 0x18055a492: mov r13, r8
    r13 = v5389;

    // 0x18055a495: xor r9, r14
    r9 = v5450;

    // 0x18055a49c: mov r8, r9
    r8 = v5463;

    // 0x18055a4ae: mov rsi, r9
    rsi = v5463;

    // 0x18055a4bb: xor rax, r12
    rax = v5400;

    // 0x18055a4d0: mov r11, qword ptr [rbp - 0x50]
    r11 = v2850;

    // 0x18055a4e5: sub rdi, rbx
    rdi = v5562;

    // 0x18055a512: mov r10, r13
    r10 = v5454;

    // 0x18055a515: xor r10, r8
    r10 = v5612;

    // 0x18055a51c: mov rsi, r10
    rsi = v5623;

    // 0x18055a524: mov r14, r10
    r14 = v5623;

    // 0x18055a52d: shr r14, cl
    r14 = v5640;

    // 0x18055a565: mov r10, r13
    r10 = v5454;

    // 0x18055a568: xor r10, r9
    r10 = v5712;

    // 0x18055a56f: mov rsi, r10
    rsi = v5723;

    // 0x18055a577: mov r14, r10
    r14 = v5723;

    // 0x18055a58d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4167;

    // 0x18055a595: xor r14, r10
    r14 = v5723;

    // 0x18055a5c0: mov r10, rsi
    r10 = v5841;

    // 0x18055a5cd: mov r9, r13
    r9 = v5454;

    // 0x18055a5d0: xor r9, r8
    r9 = v5845;

    // 0x18055a5d7: mov rsi, r9
    rsi = v5856;

    // 0x18055a5e9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4253;

    // 0x18055a5f1: mov rdx, r9
    rdx = v5856;

    // 0x18055a616: add rdi, rbx
    rdi = v5536;

    // 0x18055a619: mov rax, rdx
    rax = v5943;

    // 0x18055a61c: sub rax, rdi
    rax = v5969;

    // 0x18055a630: add r8, rdi
    r8 = v5961;

    // 0x18055a633: mov rax, qword ptr [rbp - 0x18]
    rax = v2952;

    // 0x18055a637: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4573;

    // 0x18055a643: mov r12, r15
    r12 = v5245;

    // 0x18055a653: sub r15, r8
    r15 = v6034;

    // 0x18055a66b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3496;

    // 0x18055a672: mov r13, rdi
    r13 = v6063;

    // 0x18055a675: xor r13, rax
    r13 = t4;

    // 0x18055a678: imul r13, rax
    r13 = t5;

    // 0x18055a685: mov rsi, r13
    rsi = v6074;

    // 0x18055a68a: shr rsi, cl
    rsi = t6;

    // 0x18055a69b: sub r10, r11
    r10 = v6108;

    // 0x18055a69e: mov r9, r13
    r9 = v6074;

    // 0x18055a6a1: shr r9, 0x20
    r9 = t7;

    // 0x18055a6a5: mov ecx, esi
    rcx = t8;

    // 0x18055a6a7: shr r9, cl
    r9 = t9;

    // 0x18055a6ae: add r11, r10
    r11 = v6137;

    // 0x18055a6bb: mov r14, rdi
    r14 = v6063;

    // 0x18055a6be: xor r14, rbx
    r14 = t10;

    // 0x18055a6c1: imul r14, rbx
    r14 = t11;

    // 0x18055a6c5: mov rsi, r14
    rsi = v6160;

    // 0x18055a6ca: shr rsi, cl
    rsi = t12;

    // 0x18055a6d7: sub rax, r11
    rax = v6175;

    // 0x18055a6da: xor r9, r13
    r9 = t13;

    // 0x18055a6dd: mov r13, r14
    r13 = v6160;

    // 0x18055a6e0: shr r13, 0x20
    r13 = t14;

    // 0x18055a6e4: mov ecx, esi
    rcx = t15;

    // 0x18055a6e6: shr r13, cl
    r13 = t16;

    // 0x18055a6f3: imul r9, rcx
    r9 = t17;

    // 0x18055a6f7: xor r13, r14
    r13 = t18;

    // 0x18055a6fa: imul r13, rbx
    r13 = t19;

    // 0x18055a708: mov rbx, rdi
    rbx = v6063;

    // 0x18055a70b: xor rbx, r11
    rbx = t20;

    // 0x18055a70e: imul rbx, r11
    rbx = t21;

    // 0x18055a712: mov rsi, rbx
    rsi = v6239;

    // 0x18055a717: shr rsi, cl
    rsi = t22;

    // 0x18055a71a: xor r9, r13
    r9 = t23;

    // 0x18055a71d: mov r14, rbx
    r14 = v6239;

    // 0x18055a720: shr r14, 0x20
    r14 = t24;

    // 0x18055a724: mov ecx, esi
    rcx = t25;

    // 0x18055a726: shr r14, cl
    r14 = t26;

    // 0x18055a733: xor rcx, r9
    rcx = t27;

    // 0x18055a736: xor r14, rbx
    r14 = t28;

    // 0x18055a739: imul r14, r11
    r14 = t29;

    // 0x18055a73d: xor r14, r13
    r14 = t30;

    // 0x18055a74a: xor rsi, r14
    rsi = t31;

    // 0x18055a750: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3481;

    // 0x18055a766: or rsi, rcx
    rsi = t32;

    // 0x18055a77c: sete r9b
    r9 = t33;

    // 0x18055a78a: mov rbx, rdi
    rbx = v6063;

    // 0x18055a78d: xor rbx, r11
    rbx = t34;

    // 0x18055a790: imul rbx, r11
    rbx = t35;

    // 0x18055a794: mov rsi, rbx
    rsi = v6370;

    // 0x18055a799: shr rsi, cl
    rsi = t36;

    // 0x18055a79c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4373;

    // 0x18055a7a0: mov r14, qword ptr [rbp - 0x68]
    r14 = v4394;

    // 0x18055a7a9: mov r14, rbx
    r14 = v6370;

    // 0x18055a7ac: shr r14, 0x20
    r14 = t37;

    // 0x18055a7b0: mov ecx, esi
    rcx = t38;

    // 0x18055a7b2: shr r14, cl
    r14 = t39;

    // 0x18055a7b5: xor r14, rbx
    r14 = t40;

    // 0x18055a7b8: imul r14, r11
    r14 = t41;

    // 0x18055a7bf: xor r14, r13
    r14 = t42;

    // 0x18055a7d1: sete sil
    rsi = t43;

    // 0x18055a7d5: mov r14, rsi
    r14 = v6469;

    // 0x18055a7e2: mov rbx, rdi
    rbx = v6063;

    // 0x18055a7e5: xor rbx, r11
    rbx = t44;

    // 0x18055a7e8: imul rbx, r11
    rbx = t45;

    // 0x18055a7ec: mov rsi, rbx
    rsi = v6484;

    // 0x18055a7f1: shr rsi, cl
    rsi = t46;

    // 0x18055a7f4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4608;

    // 0x18055a7fb: mov rdx, qword ptr [rbp - 8]
    rdx = v5230;

    // 0x18055a7ff: mov r12, qword ptr [rbp - 0x110]
    r12 = v4721;

    // 0x18055a80a: mov rdx, rbx
    rdx = v6484;

    // 0x18055a80d: shr rdx, 0x20
    rdx = t47;

    // 0x18055a811: mov ecx, esi
    rcx = t48;

    // 0x18055a813: shr rdx, cl
    rdx = t49;

    // 0x18055a820: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4820;

    // 0x18055a833: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4953;

    // 0x18055a83a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5271;

    // 0x18055a841: xor rdx, rbx
    rdx = t50;

    // 0x18055a844: imul rdx, r11
    rdx = t51;

    // 0x18055a848: xor rdx, r13
    rdx = t52;

    // 0x18055a84f: mov rcx, rdx
    rcx = v6572;

    // 0x18055a852: sub rcx, r8
    rcx = v6590;

    // 0x18055a855: sub rcx, r15
    rcx = v6592;

    // 0x18055a858: sub rcx, r10
    rcx = v6600;

    // 0x18055a85b: sub rcx, rax
    rcx = v6608;

    // 0x18055a868: add rdx, rcx
    rdx = t53;

    // 0x18055a872: add r8, qword ptr [rbp - 0xe8]
    r8 = v3483;

    // 0x18055a879: add r8, r15
    r8 = v6643;

    // 0x18055a87c: add r8, r10
    r8 = v6651;

    // 0x18055a87f: add r8, rax
    r8 = v6659;

    // 0x18055a893: add rax, rdx
    rax = v6677;

    // 0x18055a89a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2820;

    // 0x18055a8a1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6044;

    // 0x18055a8a5: or rcx, rdi
    rcx = v6708;

    // 0x18055a8af: or rcx, qword ptr [rbp - 0x60]
    rcx = v6719;

    // 0x18055a8ba: mov rax, r14
    rax = v6636;

    // 0x18055a8bd: mov r12, r14
    r12 = v6636;

    // 0x18055a8c4: mov r14, qword ptr [rbp - 0x18]
    r14 = v6327;

    // 0x18055a8c8: or rax, r14
    rax = v6755;

    // 0x18055a8cf: or rcx, rax
    rcx = v6733;

    // 0x18055a8d2: mov r8, qword ptr [rbp - 0x30]
    r8 = v6005;

    // 0x18055a8d6: or rcx, r8
    rcx = v6775;

    // 0x18055a8ea: imul rax, rcx
    rax = v6802;

    // 0x18055a8ff: mov r11, qword ptr [rbp - 0x28]
    r11 = v5544;

    // 0x18055a903: mov rax, r11
    rax = v6829;

    // 0x18055a906: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3680;

    // 0x18055a92a: add rax, rdx
    rax = v6833;

    // 0x18055a92d: sub rcx, rdx
    rcx = v6841;

    // 0x18055a930: mov r9, qword ptr [rbp - 0x90]
    r9 = v3509;

    // 0x18055a937: lea rdx, [rcx + r9]
    rdx = v6867;

    // 0x18055a93b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5914;

    // 0x18055a93f: mov rsi, rbx
    rsi = v6871;

    // 0x18055a946: mov r10, qword ptr [rbp - 0x88]
    r10 = v3613;

    // 0x18055a94d: add r10, rcx
    r10 = v6879;

    // 0x18055a950: sub r10, rsi
    r10 = v6881;

    // 0x18055a95b: add rax, rdi
    rax = v6901;

    // 0x18055a95e: sub rdx, rdi
    rdx = v6869;

    // 0x18055a961: mov rdi, r8
    rdi = v6782;

    // 0x18055a964: or rdi, r14
    rdi = v6755;

    // 0x18055a96e: imul r13, r9
    r13 = t54;

    // 0x18055a972: add r13, rcx
    r13 = v6939;

    // 0x18055a975: sub r13, rsi
    r13 = v6943;

    // 0x18055a978: sub r13, r10
    r13 = v6951;

    // 0x18055a97b: add rax, rdx
    rax = v6928;

    // 0x18055a97e: sub r13, rdx
    r13 = v6959;

    // 0x18055a985: add r13, rax
    r13 = v6967;

    // 0x18055a996: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x18055a99d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2965;

    // 0x18055a9c0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3535;

    // 0x18055a9c7: imul r11, r10
    r11 = t55;

    // 0x18055a9cb: add r8, rsi
    r8 = v7010;

    // 0x18055a9d8: mov rdx, rax
    rdx = v7051;

    // 0x18055a9de: add r11, rdx
    r11 = t56;

    // 0x18055a9e1: sub r11, rcx
    r11 = t57;

    // 0x18055a9e8: mov r12, rbx
    r12 = v6871;

    // 0x18055aa15: mov r9, qword ptr [rbp - 0x70]
    r9 = v5006;

    // 0x18055aa23: add rcx, r15
    rcx = v7019;

    // 0x18055aa2c: add rdx, r10
    rdx = t58;

    // 0x18055aa2f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6044;

    // 0x18055aa37: mov rax, qword ptr [rbp - 0x38]
    rax = v2965;

    // 0x18055aa3b: sub rdx, rax
    rdx = t59;

    // 0x18055aa3e: sub rdx, r9
    rdx = v7190;

    // 0x18055aa41: sub rdx, r11
    rdx = v7198;

    // 0x18055aa44: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6005;

    // 0x18055aa5c: sub rcx, r9
    rcx = v7229;

    // 0x18055aa5f: sub rcx, r11
    rcx = v7237;

    // 0x18055aa62: sub rcx, rdx
    rcx = v7245;

    // 0x18055aa88: sub rcx, r9
    rcx = v7277;

    // 0x18055aa8b: sub rcx, r11
    rcx = v7289;

    // 0x18055aa8e: sub rcx, rdx
    rcx = v7297;

    // 0x18055aa91: sub rcx, r10
    rcx = v7305;

    // 0x18055aaa1: add rsi, r15
    rsi = v7019;

    // 0x18055aaa4: add rsi, r11
    rsi = v7331;

    // 0x18055aaa7: add rsi, r9
    rsi = v7339;

    // 0x18055aaaa: add rsi, rdx
    rsi = v7347;

    // 0x18055aaad: add rsi, r10
    rsi = v7355;

    // 0x18055aacb: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3496;

    // 0x18055aad2: mov rdx, rsi
    rdx = v7402;

    // 0x18055aad5: shr rdx, cl
    rdx = t60;

    // 0x18055aad8: add rax, r8
    rax = v7373;

    // 0x18055aaec: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3548;

    // 0x18055aaf3: imul r15, r11
    r15 = t61;

    // 0x18055aaf7: sub r11, rdx
    r11 = t62;

    // 0x18055aafa: mov rax, r11
    rax = v7440;

    // 0x18055ab02: add rdx, rax
    rdx = v7406;

    // 0x18055ab05: sub r15, rdx
    r15 = t63;

    // 0x18055ab08: mov r9, rdx
    r9 = v7454;

    // 0x18055ab0f: add rax, r15
    rax = v7472;

    // 0x18055ab12: sub r11, rax
    r11 = v7440;

    // 0x18055ab1f: mov r8, qword ptr [rbp - 0x130]
    r8 = v3561;

    // 0x18055ab26: mov edx, r8d
    rdx = t64;

    // 0x18055ab29: and edx, eax
    rdx = t65;

    // 0x18055ab31: lea ecx, [rcx + rdx*2]
    rcx = t66;

    // 0x18055ab34: mov rdx, qword ptr [rbp - 8]
    rdx = v6810;

    // 0x18055ab38: imul rdx, rsi
    rdx = v7402;

    // 0x18055ab44: sub r13, r9
    r13 = t67;

    // 0x18055ab47: sub r13, r15
    r13 = v7551;

    // 0x18055ab4e: lea rdx, [r9 + r15]
    rdx = v7470;

    // 0x18055ab52: add rdx, r13
    rdx = v7571;

    // 0x18055ab55: sub r11, r13
    r11 = v7484;

    // 0x18055ab58: mov rsi, r11
    rsi = v7581;

    // 0x18055ab66: add rdx, rsi
    rdx = v7573;

    // 0x18055ab70: lea edi, [r8 + rax]
    rdi = t68;

    // 0x18055ab7a: and edi, r14d
    rdi = t69;

    // 0x18055ab7d: neg ecx
    rcx = t70;

    // 0x18055ab7f: lea r12d, [r8 + rcx]
    r12 = t71;

    // 0x18055ab83: add r12d, 0xb30ae
    r12 = t72;

    // 0x18055ab8a: and r12d, r14d
    r12 = t73;

    // 0x18055ab8d: mov rsi, r8
    rsi = v7498;

    // 0x18055ab90: shr rsi, 0x19
    rsi = t74;

    // 0x18055ab94: mov rcx, r8
    rcx = v7498;

    // 0x18055ab97: shr rcx, 0x18
    rcx = t75;

    // 0x18055ab9b: and ecx, 0x1b82f6c
    rcx = t76;

    // 0x18055aba6: setb r9b
    r9 = t77;

    // 0x18055abaf: seta bl
    rbx = t78;

    // 0x18055abb2: add esi, r9d
    rsi = t79;

    // 0x18055abba: lea r10d, [rsi + rax]
    r10 = t80;

    // 0x18055abbe: mov edi, r10d
    rdi = t80;

    // 0x18055abc1: and edi, r14d
    rdi = t81;

    // 0x18055abc4: sub r10d, ecx
    r10 = t82;

    // 0x18055abc7: sub r10d, ebx
    r10 = t83;

    // 0x18055abca: and r14d, r10d
    r14 = t84;

    // 0x18055abcd: shl r10, 0x19
    r10 = t85;

    // 0x18055abd1: or r12, r10
    r12 = t86;

    // 0x18055abd4: mov r10, r8
    r10 = v7498;

    // 0x18055abd7: shr r10, 0x32
    r10 = t87;

    // 0x18055abdb: shr r8, 0x31
    r8 = t88;

    // 0x18055abdf: and r8d, 0x181d
    r8 = t89;

    // 0x18055abea: setb dl
    rdx = t90;

    // 0x18055abf5: sete al
    rax = t91;

    // 0x18055abf8: and eax, r9d
    rax = t92;

    // 0x18055abfb: or eax, edx
    rax = t93;

    // 0x18055abfd: or ecx, ebx
    rcx = t94;

    // 0x18055abff: neg ecx
    rcx = t95;

    // 0x18055ac09: sete dl
    rdx = t96;

    // 0x18055ac0c: and edx, ebx
    rdx = t97;

    // 0x18055ac13: seta cl
    rcx = t98;

    // 0x18055ac16: or ecx, edx
    rcx = t99;

    // 0x18055ac18: add ecx, r8d
    rcx = t100;

    // 0x18055ac1b: add eax, r10d
    rax = t101;

    // 0x18055ac1e: sub eax, ecx
    rax = t102;

    // 0x18055ac2a: and rcx, r12
    rcx = t103;

    // 0x18055ac2d: sub rcx, qword ptr [rbp - 0x70]
    rcx = t104;

    // 0x18055ac31: sub rcx, r15
    rcx = v7966;

    // 0x18055ac34: add eax, 0xc0e
    rax = t105;

    // 0x18055ac39: shl rax, 0x32
    rax = t106;

    // 0x18055ac3d: add rcx, rax
    rcx = t107;

    // 0x18055ac40: sub rcx, r13
    rcx = v7998;

    // 0x18055ac43: mov rax, qword ptr [rbp - 0x88]
    rax = v7591;

    // 0x18055ac4a: sub rcx, rax
    rcx = v8006;

    // 0x18055ac4d: sub r11, rax
    r11 = v7581;

    // 0x18055ac55: mov rax, qword ptr [rbp - 0xa8]
    rax = v7606;

    // 0x18055ac5c: add rax, rcx
    rax = v8036;

    // 0x18055ac5f: sub r11, rcx
    r11 = v8024;

    // 0x18055ac67: add r11, rax
    r11 = v8038;

    // 0x18055ac74: imul rax, qword ptr [rbp - 0xb8]
    rax = v8066;

    // 0x18055ac89: imul rdi, qword ptr [rbp - 0x38]
    rdi = v2965;

    // 0x18055aca9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3496;

    // 0x18055acb0: and r9, r14
    r9 = t108;

    // 0x18055acbd: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3574;

    // 0x18055acc4: imul rsi, rcx
    rsi = t109;

    // 0x18055acc8: sub rcx, r9
    rcx = t110;

    // 0x18055accb: mov r8, rcx
    r8 = v8122;

    // 0x18055acce: mov r15, qword ptr [rbp - 0x28]
    r15 = v5544;

    // 0x18055acd6: add r9, r8
    r9 = v8107;

    // 0x18055acd9: sub rsi, r9
    rsi = t111;

    // 0x18055acdc: mov r13, qword ptr [rbp - 0x50]
    r13 = v5914;

    // 0x18055ace4: mov r10, qword ptr [rbp - 0x168]
    r10 = v3587;

    // 0x18055aceb: sub r10, r9
    r10 = t112;

    // 0x18055acee: add r9, rsi
    r9 = v8138;

    // 0x18055acf1: sub r10, rsi
    r10 = v8162;

    // 0x18055acf4: add rsi, r8
    rsi = v8134;

    // 0x18055acf7: sub rcx, rsi
    rcx = v8122;

    // 0x18055acfa: mov rsi, r10
    rsi = v8178;

    // 0x18055acfd: mov r10, qword ptr [rbp - 0x20]
    r10 = v6044;

    // 0x18055ad05: add r9, rsi
    r9 = v8170;

    // 0x18055ad08: sub rcx, rsi
    rcx = v8194;

    // 0x18055ad0b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6757;

    // 0x18055ad0f: mov rax, rsi
    rax = v8226;

    // 0x18055ad12: or rax, qword ptr [rbp - 0x30]
    rax = v6005;

    // 0x18055ad1a: add rcx, r9
    rcx = v8210;

    // 0x18055ad1f: mov r8, qword ptr [rbp - 0x148]
    r8 = v4081;

    // 0x18055ad33: mov r9, qword ptr [rbp - 0x170]
    r9 = v3429;

    // 0x18055ad41: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x18055ad48: mov r9, qword ptr [rbp - 0x40]
    r9 = v6689;

    // 0x18055ad50: mov r9, qword ptr [rbp - 8]
    r9 = v7525;

    // 0x18055ad59: mov r9, qword ptr [rbp - 0x58]
    r9 = v6987;

    // 0x18055ad62: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7413;

    // 0x18055ad8d: or rsi, qword ptr [rbp - 0xd8]
    rsi = v2911;

    // 0x18055ada1: imul rcx, rsi
    rcx = v8393;

    // 0x18055adb2: imul rdi, qword ptr [rbp - 0xe0]
    rdi = v3600;

    // 0x18055adcc: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3027;

    // 0x18055ade7: mov rcx, rdi
    rcx = v8442;

    // 0x18055adee: add rdx, rcx
    rdx = v8088;

    // 0x18055adf7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7104;

    // 0x18055ae05: sub rsi, r8
    rsi = v8482;

    // 0x18055ae19: sub rdi, rcx
    rdi = v8442;

    // 0x18055ae1c: sub rdi, r8
    rdi = v8516;

    // 0x18055ae1f: sub rdi, rdx
    rdi = v8524;

    // 0x18055ae26: add rcx, r14
    rcx = v8097;

    // 0x18055ae29: add rcx, r8
    rcx = v8544;

    // 0x18055ae2c: add rcx, rdx
    rcx = v8552;

    // 0x18055ae2f: add rcx, rdi
    rcx = v8560;

    // 0x18055ae32: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3665;

    // 0x18055ae39: mov r8, qword ptr [rbp - 0x138]
    r8 = v4420;

    // 0x18055ae40: sub r8, rsi
    r8 = v8578;

    // 0x18055ae43: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3652;

    // 0x18055ae4a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4441;

    // 0x18055ae51: sbb rdi, rdx
    rdi = v8590;

    // 0x18055ae5c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3481;

    // 0x18055ae66: mov r11, qword ptr [rbp - 0x10]
    r11 = v6636;

    // 0x18055ae71: mov rcx, r8
    rcx = v8580;

    // 0x18055ae78: add rcx, rsi
    rcx = v8576;

    // 0x18055aeaa: sub rcx, rax
    rcx = v8691;

    // 0x18055aead: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6005;

    // 0x18055aeb5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6572;

    // 0x18055aeb9: sub rdx, rax
    rdx = v8707;

    // 0x18055aebc: sub rdx, rcx
    rdx = v8709;

    // 0x18055aebf: mov rsi, rdx
    rsi = v8717;

    // 0x18055aecc: add rdx, rsi
    rdx = t113;

    // 0x18055aecf: add rax, qword ptr [rbp - 0xe8]
    rax = v3483;

    // 0x18055aed6: add rax, rcx
    rax = v8737;

    // 0x18055aeea: add rcx, rdx
    rcx = v8755;

    // 0x18055aeff: mov rax, qword ptr [rbp - 0x98]
    rax = v5478;

    // 0x18055af0a: add rdx, qword ptr [rbp - 0x190]
    rdx = v3522;

    // 0x18055af29: lea rax, [rcx + rsi]
    rax = v8808;

    // 0x18055af31: sub rcx, rax
    rcx = v8804;

    // 0x18055af3e: add rdi, rcx
    rdi = v8824;

    // 0x18055af45: sub rcx, rdi
    rcx = v8816;

    // 0x18055af52: add r8, rcx
    r8 = v8846;

    // 0x18055af59: sub rcx, r8
    rcx = v8838;

    // 0x18055af66: add r9, rcx
    r9 = v8868;

    // 0x18055af6d: sub rcx, r9
    rcx = v8860;

    // 0x18055af7a: add r10, rcx
    r10 = v8890;

    // 0x18055af82: sub rcx, r10
    rcx = v8882;

    // 0x18055af85: add rcx, rsi
    rcx = v8808;

    // 0x18055af8c: add rax, rdx
    rax = v8794;

    // 0x18055af8f: add rax, rdi
    rax = v8924;

    // 0x18055af92: add rax, r8
    rax = v8932;

    // 0x18055af95: add rax, r9
    rax = v8940;

    // 0x18055af98: add rax, r10
    rax = v8948;

    // 0x18055af9b: add rax, rcx
    rax = v8956;

    // 0x18055afb6: pop rbp
    rbp = v2057;

    // 0x1803fd9d1: mov rsp, r12
    rsp = v8283;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8298;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8311;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8324;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8058;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8241;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8409;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8568;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18012540a: mov rdi, r8
    rdi = v9022;

    // 0x18012540d: mov rsi, rcx
    rsi = v9030;

    // 0x18012541a: mov r10, r8
    r10 = v9022;

    // 0x18012541d: imul r10, rax
    r10 = 0x0;

    // 0x180125421: mov rbx, r10
    rbx = v9182;

    // 0x180125428: mov rcx, r10
    rcx = v9182;

    // 0x180125432: mov r8, rdx
    r8 = v9032;

    // 0x180125435: xor rbx, r10
    rbx = v9204;

    // 0x18012543c: xor rbx, rdi
    rbx = v9220;

    // 0x18012543f: shl r8, 0x27
    r8 = t114;

    // 0x180125443: or r8, r9
    r8 = t115;

    // 0x18012545e: xor rcx, rdi
    rcx = v9251;

    // 0x180125461: xor rcx, rax
    rcx = v9253;

    // 0x18012546e: imul rax, rbx
    rax = 0x0;

    // 0x180125479: sub r9, rax
    r9 = v9273;

    // 0x18012547c: mov rdx, rsi
    rdx = v9176;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t116;
    *(uint8_t*)0x7fff001fee4e = t117;
    *(uint8_t*)0x7fff001fee4d = t118;
    *(uint8_t*)0x7fff001fee4c = t119;
    *(uint8_t*)0x7fff001fee4b = t120;
    *(uint8_t*)0x7fff001fee4a = t121;
    *(uint8_t*)0x7fff001fee49 = t122;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t123;
    *(uint8_t*)0x7fff001fee7e = t124;
    *(uint8_t*)0x7fff001fee7d = t125;
    *(uint8_t*)0x7fff001fee7c = t126;
    *(uint8_t*)0x7fff001fee7b = t127;
    *(uint8_t*)0x7fff001fee7a = t128;
    *(uint8_t*)0x7fff001fee79 = t129;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t130;
    *(uint8_t*)0x7fff001fee26 = t131;
    *(uint8_t*)0x7fff001fee25 = t132;
    *(uint8_t*)0x7fff001fee24 = t133;
    *(uint8_t*)0x7fff001fee23 = t134;
    *(uint8_t*)0x7fff001fee22 = t135;
    *(uint8_t*)0x7fff001fee21 = t136;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t137;
    *(uint8_t*)0x7fff001feebe = t138;
    *(uint8_t*)0x7fff001feebd = t139;
    *(uint8_t*)0x7fff001feebc = t140;
    *(uint8_t*)0x7fff001feebb = t141;
    *(uint8_t*)0x7fff001feeba = t142;
    *(uint8_t*)0x7fff001feeb9 = t143;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t144;
    *(uint8_t*)0x7fff001feec6 = t145;
    *(uint8_t*)0x7fff001feec5 = t146;
    *(uint8_t*)0x7fff001feec4 = t147;
    *(uint8_t*)0x7fff001feec3 = t148;
    *(uint8_t*)0x7fff001feec2 = t149;
    *(uint8_t*)0x7fff001feec1 = t150;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t151;
    *(uint8_t*)0x7fff001feee6 = t152;
    *(uint8_t*)0x7fff001feee5 = t153;
    *(uint8_t*)0x7fff001feee4 = t154;
    *(uint8_t*)0x7fff001feee3 = t155;
    *(uint8_t*)0x7fff001feee2 = t156;
    *(uint8_t*)0x7fff001feee1 = t157;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t158;
    *(uint8_t*)0x7fff001feefe = t159;
    *(uint8_t*)0x7fff001feefd = t160;
    *(uint8_t*)0x7fff001feefc = t161;
    *(uint8_t*)0x7fff001feefb = t162;
    *(uint8_t*)0x7fff001feefa = t163;
    *(uint8_t*)0x7fff001feef9 = t164;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t165;
    *(uint8_t*)0x7fff001fef0e = t166;
    *(uint8_t*)0x7fff001fef0d = t167;
    *(uint8_t*)0x7fff001fef0c = t168;
    *(uint8_t*)0x7fff001fef0b = t169;
    *(uint8_t*)0x7fff001fef0a = t170;
    *(uint8_t*)0x7fff001fef09 = t171;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t172;
    *(uint8_t*)0x7fff001fef36 = t173;
    *(uint8_t*)0x7fff001fef35 = t174;
    *(uint8_t*)0x7fff001fef34 = t175;
    *(uint8_t*)0x7fff001fef33 = t176;
    *(uint8_t*)0x7fff001fef32 = t177;
    *(uint8_t*)0x7fff001fef31 = t178;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t179;
    *(uint8_t*)0x7fff001fef66 = t180;
    *(uint8_t*)0x7fff001fef65 = t181;
    *(uint8_t*)0x7fff001fef64 = t182;
    *(uint8_t*)0x7fff001fef63 = t183;
    *(uint8_t*)0x7fff001fef62 = t184;
    *(uint8_t*)0x7fff001fef61 = t185;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t186;
    *(uint8_t*)0x7fff001fef7e = t187;
    *(uint8_t*)0x7fff001fef7d = t188;
    *(uint8_t*)0x7fff001fef7c = t189;
    *(uint8_t*)0x7fff001fef7b = t190;
    *(uint8_t*)0x7fff001fef7a = t191;
    *(uint8_t*)0x7fff001fef79 = t192;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t193;
    *(uint8_t*)0x7fff001fefbe = t194;
    *(uint8_t*)0x7fff001fefbd = t195;
    *(uint8_t*)0x7fff001fefbc = t196;
    *(uint8_t*)0x7fff001fefbb = t197;
    *(uint8_t*)0x7fff001fefba = t198;
    *(uint8_t*)0x7fff001fefb9 = t199;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d1929: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815dea5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815dea70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180559b7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180559baa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe06c9ce0c0e22b01;

    // 0x180559bb1: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2820;

    // 0x180559bc4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe06c9ce0c0e22b02;

    // 0x180559bcb: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2850;

    // 0x180559bfc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa5ba80e3e6bf85e7;

    // 0x180559c03: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2911;

    // 0x180559c17: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa5ba80e3e6bf85e8;

    // 0x180559c1a: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x18;
    *(uint8_t*)0x7fff001fedee = 0x6b;
    *(uint8_t*)0x7fff001feded = 0xf8;
    *(uint8_t*)0x7fff001fedec = 0x6c;
    *(uint8_t*)0x7fff001fedeb = 0x37;
    *(uint8_t*)0x7fff001fedea = 0x70;
    *(uint8_t*)0x7fff001fede9 = 0x41;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180559c22: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2952;

    // 0x180559c38: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2969;

    // 0x180559c3c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2965;

    // 0x180559c5e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3027;

    // 0x180559cfb: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = 0x7d599a74;

    // 0x180559d55: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3304;

    // 0x180559d6c: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0x27;
    *(uint8_t*)0x7fff001fecbd = 0x59;
    *(uint8_t*)0x7fff001fecbc = 0x3b;
    *(uint8_t*)0x7fff001fecbb = 0x9e;
    *(uint8_t*)0x7fff001fecba = 0x9f;
    *(uint8_t*)0x7fff001fecb9 = 0xeb;
    *(uint64_t*)0x7fff001fecb8 = v3340;

    // 0x180559db7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x97;
    *(uint8_t*)0x7fff001fecc6 = 0xa6;
    *(uint8_t*)0x7fff001fecc5 = 0xee;
    *(uint8_t*)0x7fff001fecc4 = 0xb4;
    *(uint8_t*)0x7fff001fecc3 = 0xca;
    *(uint8_t*)0x7fff001fecc2 = 0x78;
    *(uint8_t*)0x7fff001fecc1 = 0xa8;
    *(uint64_t*)0x7fff001fecc0 = v3429;

    // 0x180559dda: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x7c8b196756c117d6;

    // 0x180559dee: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xaf;
    *(uint8_t*)0x7fff001fed4e = 0x92;
    *(uint8_t*)0x7fff001fed4d = 0xdc;
    *(uint8_t*)0x7fff001fed4c = 0x7a;
    *(uint8_t*)0x7fff001fed4b = 0xf8;
    *(uint8_t*)0x7fff001fed4a = 0x91;
    *(uint8_t*)0x7fff001fed49 = 0xaf;
    *(uint64_t*)0x7fff001fed48 = v3483;

    // 0x180559dfa: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t200;
    *(uint8_t*)0x7fff001fed86 = t201;
    *(uint8_t*)0x7fff001fed85 = t202;
    *(uint8_t*)0x7fff001fed84 = t203;
    *(uint8_t*)0x7fff001fed83 = t204;
    *(uint8_t*)0x7fff001fed82 = t205;
    *(uint8_t*)0x7fff001fed81 = t206;
    *(uint64_t*)0x7fff001fed80 = v3496;

    // 0x180559e06: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t207;
    *(uint8_t*)0x7fff001feda6 = t208;
    *(uint8_t*)0x7fff001feda5 = t209;
    *(uint8_t*)0x7fff001feda4 = t210;
    *(uint8_t*)0x7fff001feda3 = t211;
    *(uint8_t*)0x7fff001feda2 = t212;
    *(uint8_t*)0x7fff001feda1 = t213;
    *(uint64_t*)0x7fff001feda0 = v3509;

    // 0x180559e12: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v3522;

    // 0x180559e1e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t214;
    *(uint8_t*)0x7fff001fed96 = t215;
    *(uint8_t*)0x7fff001fed95 = t216;
    *(uint8_t*)0x7fff001fed94 = t217;
    *(uint8_t*)0x7fff001fed93 = t218;
    *(uint8_t*)0x7fff001fed92 = t219;
    *(uint8_t*)0x7fff001fed91 = t220;
    *(uint64_t*)0x7fff001fed90 = v3535;

    // 0x180559e2d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t221;
    *(uint8_t*)0x7fff001fed8e = t222;
    *(uint8_t*)0x7fff001fed8d = t223;
    *(uint8_t*)0x7fff001fed8c = t224;
    *(uint8_t*)0x7fff001fed8b = t225;
    *(uint8_t*)0x7fff001fed8a = t226;
    *(uint8_t*)0x7fff001fed89 = t227;
    *(uint64_t*)0x7fff001fed88 = v3548;

    // 0x180559e3c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t228;
    *(uint8_t*)0x7fff001fed06 = t229;
    *(uint8_t*)0x7fff001fed05 = t230;
    *(uint8_t*)0x7fff001fed04 = t231;
    *(uint8_t*)0x7fff001fed03 = t232;
    *(uint8_t*)0x7fff001fed02 = t233;
    *(uint8_t*)0x7fff001fed01 = t234;
    *(uint64_t*)0x7fff001fed00 = v3561;

    // 0x180559e4b: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t235;
    *(uint8_t*)0x7fff001fecd6 = t236;
    *(uint8_t*)0x7fff001fecd5 = t237;
    *(uint8_t*)0x7fff001fecd4 = t238;
    *(uint8_t*)0x7fff001fecd3 = t239;
    *(uint8_t*)0x7fff001fecd2 = t240;
    *(uint8_t*)0x7fff001fecd1 = t241;
    *(uint64_t*)0x7fff001fecd0 = v3574;

    // 0x180559e5a: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t242;
    *(uint8_t*)0x7fff001fecce = t243;
    *(uint8_t*)0x7fff001feccd = t244;
    *(uint8_t*)0x7fff001feccc = t245;
    *(uint8_t*)0x7fff001feccb = t246;
    *(uint8_t*)0x7fff001fecca = t247;
    *(uint8_t*)0x7fff001fecc9 = t248;
    *(uint64_t*)0x7fff001fecc8 = v3587;

    // 0x180559e69: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t249;
    *(uint8_t*)0x7fff001fed56 = t250;
    *(uint8_t*)0x7fff001fed55 = t251;
    *(uint8_t*)0x7fff001fed54 = t252;
    *(uint8_t*)0x7fff001fed53 = t253;
    *(uint8_t*)0x7fff001fed52 = t254;
    *(uint8_t*)0x7fff001fed51 = t255;
    *(uint64_t*)0x7fff001fed50 = v3600;

    // 0x180559e78: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t256;
    *(uint8_t*)0x7fff001fedae = t257;
    *(uint8_t*)0x7fff001fedad = t258;
    *(uint8_t*)0x7fff001fedac = t259;
    *(uint8_t*)0x7fff001fedab = t260;
    *(uint8_t*)0x7fff001fedaa = t261;
    *(uint8_t*)0x7fff001feda9 = t262;
    *(uint64_t*)0x7fff001feda8 = v3613;

    // 0x180559e87: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3626;

    // 0x180559e96: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3639;

    // 0x180559ea2: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3652;

    // 0x180559eb1: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3665;

    // 0x180559ec6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3680;

    // 0x180559ee5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3729;

    // 0x180559f35: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x180559fd9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xe9;
    *(uint8_t*)0x7fff001fece6 = 0x3b;
    *(uint8_t*)0x7fff001fece5 = 0x7b;
    *(uint8_t*)0x7fff001fece4 = 0x7f;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0x6f;
    *(uint64_t*)0x7fff001fece0 = v3999;

    // 0x18055a021: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xc;
    *(uint8_t*)0x7fff001fecee = 0xea;
    *(uint8_t*)0x7fff001feced = 0x86;
    *(uint8_t*)0x7fff001fecec = 0xcc;
    *(uint8_t*)0x7fff001feceb = 0x60;
    *(uint8_t*)0x7fff001fecea = 0x81;
    *(uint8_t*)0x7fff001fece9 = 0xf1;
    *(uint64_t*)0x7fff001fece8 = v4081;

    // 0x18055a060: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4167;

    // 0x18055a0a2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4253;

    // 0x18055a10b: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4373;

    // 0x18055a116: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4394;

    // 0x18055a134: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xc3;
    *(uint8_t*)0x7fff001fecfe = 0xa4;
    *(uint8_t*)0x7fff001fecfd = 0x4e;
    *(uint8_t*)0x7fff001fecfc = 0xd;
    *(uint8_t*)0x7fff001fecfb = 0x2b;
    *(uint8_t*)0x7fff001fecfa = 0x1;
    *(uint8_t*)0x7fff001fecf9 = 0x63;
    *(uint64_t*)0x7fff001fecf8 = v4420;

    // 0x18055a144: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4441;

    // 0x18055a167: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4488;

    // 0x18055a171: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4507;

    // 0x18055a1c9: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xec;
    *(uint64_t*)0x7fff001fed08 = v4608;

    // 0x18055a1e0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t263;
    *(uint8_t*)0x7fff001fee2e = t264;
    *(uint8_t*)0x7fff001fee2d = t265;
    *(uint8_t*)0x7fff001fee2c = t266;
    *(uint8_t*)0x7fff001fee2b = t267;
    *(uint8_t*)0x7fff001fee2a = t268;
    *(uint8_t*)0x7fff001fee29 = t269;
    *(uint64_t*)0x7fff001fee28 = v4637;

    // 0x18055a225: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3481;

    // 0x18055a22f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x77;
    *(uint8_t*)0x7fff001fed26 = 0x34;
    *(uint8_t*)0x7fff001fed25 = 0xeb;
    *(uint8_t*)0x7fff001fed24 = 0xd7;
    *(uint8_t*)0x7fff001fed23 = 0x85;
    *(uint8_t*)0x7fff001fed22 = 0x35;
    *(uint8_t*)0x7fff001fed21 = 0x66;
    *(uint64_t*)0x7fff001fed20 = v4721;

    // 0x18055a25b: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4573;

    // 0x18055a27d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x82;
    *(uint8_t*)0x7fff001fed2e = 0xcb;
    *(uint8_t*)0x7fff001fed2d = 0xf2;
    *(uint8_t*)0x7fff001fed2c = 0xa8;
    *(uint8_t*)0x7fff001fed2b = 0xfe;
    *(uint8_t*)0x7fff001fed2a = 0x7d;
    *(uint8_t*)0x7fff001fed29 = 0xe4;
    *(uint64_t*)0x7fff001fed28 = v4820;

    // 0x18055a2e9: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x76;
    *(uint8_t*)0x7fff001fed36 = 0x44;
    *(uint8_t*)0x7fff001fed35 = 0x98;
    *(uint8_t*)0x7fff001fed34 = 0x3b;
    *(uint8_t*)0x7fff001fed33 = 0x82;
    *(uint8_t*)0x7fff001fed32 = 0xa9;
    *(uint8_t*)0x7fff001fed31 = 0x96;
    *(uint64_t*)0x7fff001fed30 = v4953;

    // 0x18055a322: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5006;

    // 0x18055a3da: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5230;

    // 0x18055a3f1: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x85;
    *(uint8_t*)0x7fff001fed76 = 0x55;
    *(uint8_t*)0x7fff001fed75 = 0x61;
    *(uint8_t*)0x7fff001fed74 = 0xa8;
    *(uint32_t*)0x7fff001fed74 = 0x855561a8;

    // 0x18055a3fa: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5271;

    // 0x18055a446: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1a32fa78a9fad98c;

    // 0x18055a4a7: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5478;

    // 0x18055a4d7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5544;

    // 0x18055a501: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5599;

    // 0x18055a54d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5690;

    // 0x18055a5b1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7911add1b6897fae;

    // 0x18055a5b8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5828;

    // 0x18055a604: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5914;

    // 0x18055a612: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x36;
    *(uint8_t*)0x7fff001fedb6 = 0x93;
    *(uint8_t*)0x7fff001fedb5 = 0xd0;
    *(uint8_t*)0x7fff001fedb4 = 0xe8;
    *(uint8_t*)0x7fff001fedb3 = 0xea;
    *(uint8_t*)0x7fff001fedb2 = 0xf7;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v5943;

    // 0x18055a63d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6005;

    // 0x18055a659: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6044;

    // 0x18055a6a5: mov ecx, esi
    *(bytes<0>*)<sym> = t270;

    // 0x18055a6e4: mov ecx, esi
    *(bytes<0>*)<sym> = t271;

    // 0x18055a724: mov ecx, esi
    *(bytes<0>*)<sym> = t272;

    // 0x18055a75e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6327;

    // 0x18055a7a4: movups xmmword ptr [r14 + rcx], xmm1
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x18055a7b0: mov ecx, esi
    *(bytes<0>*)<sym> = t273;

    // 0x18055a7ce: cmp r14, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x18055a806: mov qword ptr [rdx + rcx], r12
    *(uint8_t*)0x7fff001fec97 = 0x77;
    *(uint8_t*)0x7fff001fec96 = 0x34;
    *(uint8_t*)0x7fff001fec95 = 0xeb;
    *(uint8_t*)0x7fff001fec94 = 0xd7;
    *(uint64_t*)0x7fff001fec90 = v6503;

    // 0x18055a811: mov ecx, esi
    *(bytes<0>*)<sym> = t275;

    // 0x18055a83e: mov dword ptr [rsi + rdi], ecx
    *(uint8_t*)0x7fff001fec93 = 0x7d;
    *(uint8_t*)0x7fff001fec92 = 0x59;
    *(uint8_t*)0x7fff001fec91 = 0x9a;
    *(uint32_t*)0x7fff001fec90 = 0x7d599a74;

    // 0x18055a84b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t276;
    *(uint8_t*)0x7fff001fedbe = t277;
    *(uint8_t*)0x7fff001fedbd = t278;
    *(uint8_t*)0x7fff001fedbc = t279;
    *(uint8_t*)0x7fff001fedbb = t280;
    *(uint8_t*)0x7fff001fedba = t281;
    *(uint8_t*)0x7fff001fedb9 = t282;
    *(uint64_t*)0x7fff001fedb8 = v6572;

    // 0x18055a896: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xcf;
    *(uint8_t*)0x7fff001fedf6 = 0xd5;
    *(uint8_t*)0x7fff001fedf5 = 0x68;
    *(uint8_t*)0x7fff001fedf4 = 0x9f;
    *(uint8_t*)0x7fff001fedf3 = 0x4e;
    *(uint8_t*)0x7fff001fedf2 = 0x69;
    *(uint8_t*)0x7fff001fedf1 = 0x3f;
    *(uint64_t*)0x7fff001fedf0 = v6689;

    // 0x18055a8c0: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6636;

    // 0x18055a8cb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6757;

    // 0x18055a8d9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6784;

    // 0x18055a8fb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6810;

    // 0x18055a988: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6987;

    // 0x18055aa01: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x3c;
    *(uint8_t*)0x7fff001feda6 = 0x64;
    *(uint8_t*)0x7fff001feda5 = 0x2b;
    *(uint8_t*)0x7fff001feda4 = 0x3d;
    *(uint8_t*)0x7fff001feda3 = 0x19;
    *(uint8_t*)0x7fff001feda2 = 0x50;
    *(uint8_t*)0x7fff001feda1 = 0x4d;
    *(uint64_t*)0x7fff001feda0 = v7104;

    // 0x18055aadb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v7413;

    // 0x18055ab26: mov edx, r8d
    *(bytes<0>*)<sym> = t283;

    // 0x18055ab29: and edx, eax
    *(bytes<0>*)<sym> = t284;

    // 0x18055ab31: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t285;

    // 0x18055ab3c: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t286;
    *(uint8_t*)0x7fff001fee2e = t287;
    *(uint8_t*)0x7fff001fee2d = t288;
    *(uint8_t*)0x7fff001fee2c = t289;
    *(uint8_t*)0x7fff001fee2b = t290;
    *(uint8_t*)0x7fff001fee2a = t291;
    *(uint8_t*)0x7fff001fee29 = t292;
    *(uint64_t*)0x7fff001fee28 = v7525;

    // 0x18055ab40: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t293;
    *(uint8_t*)0x7fff001fedc6 = t294;
    *(uint8_t*)0x7fff001fedc5 = t295;
    *(uint8_t*)0x7fff001fedc4 = t296;
    *(uint8_t*)0x7fff001fedc3 = t297;
    *(uint8_t*)0x7fff001fedc2 = t298;
    *(uint8_t*)0x7fff001fedc1 = t299;
    *(uint64_t*)0x7fff001fedc0 = v7470;

    // 0x18055ab5f: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7591;

    // 0x18055ab69: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t300;
    *(uint8_t*)0x7fff001fed8e = t301;
    *(uint8_t*)0x7fff001fed8d = t302;
    *(uint8_t*)0x7fff001fed8c = t303;
    *(uint8_t*)0x7fff001fed8b = t304;
    *(uint8_t*)0x7fff001fed8a = t305;
    *(uint8_t*)0x7fff001fed89 = t306;
    *(uint64_t*)0x7fff001fed88 = v7606;

    // 0x18055ab70: lea edi, [r8 + rax]
    *(bytes<0>*)<sym> = t307;

    // 0x18055ab7a: and edi, r14d
    *(bytes<0>*)<sym> = t308;

    // 0x18055ab7d: neg ecx
    *(bytes<0>*)<sym> = t309;

    // 0x18055ab7f: lea r12d, [r8 + rcx]
    *(bytes<0>*)<sym> = t310;

    // 0x18055ab83: add r12d, 0xb30ae
    *(bytes<0>*)<sym> = t311;

    // 0x18055ab8a: and r12d, r14d
    *(bytes<0>*)<sym> = t312;

    // 0x18055ab9b: and ecx, 0x1b82f6c
    *(bytes<0>*)<sym> = t313;

    // 0x18055aba4: cmp edi, eax
    *(bytes<0>*)<sym> = t314;

    // 0x18055abac: cmp r12d, edi
    *(bytes<0>*)<sym> = t315;

    // 0x18055abb2: add esi, r9d
    *(bytes<0>*)<sym> = t316;

    // 0x18055abba: lea r10d, [rsi + rax]
    *(bytes<0>*)<sym> = t317;

    // 0x18055abc1: and edi, r14d
    *(bytes<0>*)<sym> = t318;

    // 0x18055abc4: sub r10d, ecx
    *(bytes<0>*)<sym> = t319;

    // 0x18055abc7: sub r10d, ebx
    *(bytes<0>*)<sym> = t320;

    // 0x18055abca: and r14d, r10d
    *(bytes<0>*)<sym> = t321;

    // 0x18055abdf: and r8d, 0x181d
    *(bytes<0>*)<sym> = t322;

    // 0x18055abe8: cmp edi, eax
    *(bytes<0>*)<sym> = t323;

    // 0x18055abef: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t324;

    // 0x18055abf8: and eax, r9d
    *(bytes<0>*)<sym> = t325;

    // 0x18055abfb: or eax, edx
    *(bytes<0>*)<sym> = t326;

    // 0x18055abfd: or ecx, ebx
    *(bytes<0>*)<sym> = t327;

    // 0x18055abff: neg ecx
    *(bytes<0>*)<sym> = t328;

    // 0x18055ac03: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t329;

    // 0x18055ac0c: and edx, ebx
    *(bytes<0>*)<sym> = t330;

    // 0x18055ac10: cmp r14d, edi
    *(bytes<0>*)<sym> = t331;

    // 0x18055ac16: or ecx, edx
    *(bytes<0>*)<sym> = t332;

    // 0x18055ac18: add ecx, r8d
    *(bytes<0>*)<sym> = t333;

    // 0x18055ac1b: add eax, r10d
    *(bytes<0>*)<sym> = t334;

    // 0x18055ac1e: sub eax, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x18055ac34: add eax, 0xc0e
    *(bytes<0>*)<sym> = t336;

    // 0x18055ad4c: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0xcf;
    *(uint8_t*)0x7fff001fee46 = 0xd5;
    *(uint8_t*)0x7fff001fee45 = 0x68;
    *(uint8_t*)0x7fff001fee44 = 0x9f;
    *(uint8_t*)0x7fff001fee43 = 0x4e;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0x3f;
    *(uint64_t*)0x7fff001fee40 = v8285;

    // 0x18055ad54: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
    *(uint64_t*)0x7fff001fee48 = v8298;

    // 0x18055ad5d: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8311;

    // 0x18055ad69: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v8324;

    // 0x18055ad6e: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t344;
    *(uint8_t*)0x7fff001feec6 = t345;
    *(uint8_t*)0x7fff001feec5 = t346;
    *(uint8_t*)0x7fff001feec4 = t347;
    *(uint8_t*)0x7fff001feec3 = t348;
    *(uint8_t*)0x7fff001feec2 = t349;
    *(uint8_t*)0x7fff001feec1 = t350;
    *(uint64_t*)0x7fff001feec0 = v8058;

    // 0x18055ad76: mov qword ptr [r12 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8082;

    // 0x18055ad7e: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t351;
    *(uint8_t*)0x7fff001fef0e = t352;
    *(uint8_t*)0x7fff001fef0d = t353;
    *(uint8_t*)0x7fff001fef0c = t354;
    *(uint8_t*)0x7fff001fef0b = t355;
    *(uint8_t*)0x7fff001fef0a = t356;
    *(uint8_t*)0x7fff001fef09 = t357;
    *(uint64_t*)0x7fff001fef08 = v8241;

    // 0x18055adba: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
    *(uint64_t*)0x7fff001fef60 = v8409;

    // 0x18055ae54: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v8568;

    // 0x18055ae7e: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v8647;

    // 0x18055ae86: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8639;

    // 0x18055aeed: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8767;

    // 0x1803fd9d4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1803fd9d9;

    // 0x1803fd9e1: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1803fd9e6;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t365;
    *(uint8_t*)0x7fff001feff6 = t366;
    *(uint8_t*)0x7fff001feff5 = t367;
    *(uint8_t*)0x7fff001feff4 = t368;
    *(uint8_t*)0x7fff001feff3 = t369;
    *(uint8_t*)0x7fff001feff2 = t370;
    *(uint8_t*)0x7fff001feff1 = t371;
    *(uint64_t*)0x7fff001feff0 = v9038;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t372;
    *(uint8_t*)0x7fff001fefee = t373;
    *(uint8_t*)0x7fff001fefed = t374;
    *(uint8_t*)0x7fff001fefec = t375;
    *(uint8_t*)0x7fff001fefeb = t376;
    *(uint8_t*)0x7fff001fefea = t377;
    *(uint8_t*)0x7fff001fefe9 = t378;
    *(uint64_t*)0x7fff001fefe8 = v9042;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t379;
    *(uint8_t*)0x7fff001fefe6 = t380;
    *(uint8_t*)0x7fff001fefe5 = t381;
    *(uint8_t*)0x7fff001fefe4 = t382;
    *(uint8_t*)0x7fff001fefe3 = t383;
    *(uint8_t*)0x7fff001fefe2 = t384;
    *(uint8_t*)0x7fff001fefe1 = t385;
    *(uint64_t*)0x7fff001fefe0 = v9058;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t386;
    *(uint8_t*)0x7fff001fefde = t387;
    *(uint8_t*)0x7fff001fefdd = t388;
    *(uint8_t*)0x7fff001fefdc = t389;
    *(uint8_t*)0x7fff001fefdb = t390;
    *(uint8_t*)0x7fff001fefda = t391;
    *(uint8_t*)0x7fff001fefd9 = t392;
    *(uint64_t*)0x7fff001fefd8 = v9016;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t393;
    *(uint8_t*)0x7fff001fefd6 = t394;
    *(uint8_t*)0x7fff001fefd5 = t395;
    *(uint8_t*)0x7fff001fefd4 = t396;
    *(uint8_t*)0x7fff001fefd3 = t397;
    *(uint8_t*)0x7fff001fefd2 = t398;
    *(uint8_t*)0x7fff001fefd1 = t399;
    *(uint64_t*)0x7fff001fefd0 = v9072;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t400;
    *(uint8_t*)0x7fff001fefce = t401;
    *(uint8_t*)0x7fff001fefcd = t402;
    *(uint8_t*)0x7fff001fefcc = t403;
    *(uint8_t*)0x7fff001fefcb = t404;
    *(uint8_t*)0x7fff001fefca = t405;
    *(uint8_t*)0x7fff001fefc9 = t406;
    *(uint64_t*)0x7fff001fefc8 = v9050;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a6aeb: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
