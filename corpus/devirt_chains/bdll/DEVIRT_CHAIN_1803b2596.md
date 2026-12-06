# Devirtualized pseudocode — chain bdll_1803b2596

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b2596` |
| seed | `0x94ca117b4c68c3fc` |
| insns_emulated | `3599` |
| expected_insns | `1055` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6819b1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1042 |
| raw mem_writes | 6273 |
| stmts after lifting | 2577 |
| constant-only writes before fold | 1592 |
| constant-only writes after fold  | 1592 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 845 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6819b3
```

## CSE common sub-expressions

```
    t1 = (v2994 - v2833)
    t2 = (v3634 + v3625)
    t3 = (v3642 - v3530)
    t4 = (v3650 - v3559)
    t5 = (v3666 + v3658)
    t6 = -(v3676)
    t7 = (v3726 + v3676)
    t8 = (v3780 + v2807)
    t9 = (v4111 - v2833)
   t10 = (v4119 - v4107)
   t11 = (v6285 * v6287)
   t12 = (v6277 ^ v6287)
   t13 = (v6338 - v6334)
   t14 = (v6302 - v6334)
   t15 = (v6468 - v6466)
   t16 = (v6530 ^ v3085)
   t17 = (v6538 - v6545)
   t18 = (v6561 * v6545)
   t19 = (v6563 - v6555)
   t20 = (v6579 + v6545)
   t21 = -(v6579)
   t22 = (v6599 - v6589)
   t23 = (v6611 + v6601)
   t24 = (v6587 + v6636)
   t25 = (v6591 - v6636)
   t26 = (v6618 - v6636)
   t27 = (v6688 + v6680)
   t28 = (v6741 - v6751)
   t29 = (v6753 + v6725)
   t30 = (v6769 + v6761)
   t31 = (v6783 * v6751)
   t32 = (v6789 - v6751)
   t33 = (v6751 + v6779)
   t34 = (v6785 - v6779)
   t35 = (v6791 - v6779)
   t36 = (v6919 - v6917)
   t37 = (v6952 * v6954)
   t38 = (v6976 - v6972)
   t39 = (v6962 - v6972)
   t40 = (v7040 + v7008)
   t41 = (v7130 - v7122)
   t42 = (v7132 - v7180)
   t43 = (v6293 - v7122)
   t44 = (v7206 - v7176)
   t45 = zext<?>(v7489)
   t46 = (v7492 - v7490)
   t47 = (v7502 + v7490)
   t48 = -(v7506)
   t49 = (v7146 - v7506)
   t50 = (v7544 + v7552)
   t51 = (v7584 + v7606)
   t52 = (v7586 - v7606)
   t53 = (v7602 - v7606)
   t54 = (v8349 * v8347)
   t55 = (v8355 >> 0x20)
   t56 = (v8364 >> 0x3c)
   t57 = (v8357 >> (zext<64>(extract<7:0>(v8366)) & 0x3f))
   t58 = (v8351 ^ v8373)
   t59 = (v8411 * v8347)
   t60 = (v8418 ^ v8185)
   t61 = (v8473 * v8422)
   t62 = (v8479 ^ v8475)
   t63 = zext<?>(v8501)
   t64 = (v8511 * v8422)
   t65 = (v8517 ^ v8513)
   t66 = (((~(v8566) & ~(v8570)) == 1) ? v8519 : v8562)
   t67 = (v8574 * v8422)
   t68 = (v8580 ^ v8185)
   t69 = (v8593 ^ v8576)
   t70 = (v8607 * v8422)
   t71 = (v8613 - v8609)
   t72 = extract<63:56>(v2059)
   t73 = extract<55:48>(v2059)
   t74 = extract<47:40>(v2059)
   t75 = extract<39:32>(v2059)
   t76 = extract<31:24>(v2059)
   t77 = extract<23:16>(v2059)
   t78 = extract<15:8>(v2059)
   t79 = extract<63:56>(v2050)
   t80 = extract<55:48>(v2050)
   t81 = extract<47:40>(v2050)
   t82 = extract<39:32>(v2050)
   t83 = extract<31:24>(v2050)
   t84 = extract<23:16>(v2050)
   t85 = extract<15:8>(v2050)
   t86 = extract<63:56>(v2056)
   t87 = extract<55:48>(v2056)
   t88 = extract<47:40>(v2056)
   t89 = extract<39:32>(v2056)
   t90 = extract<31:24>(v2056)
   t91 = extract<23:16>(v2056)
   t92 = extract<15:8>(v2056)
   t93 = extract<63:56>(v2048)
   t94 = extract<55:48>(v2048)
   t95 = extract<47:40>(v2048)
   t96 = extract<39:32>(v2048)
   t97 = extract<31:24>(v2048)
   t98 = extract<23:16>(v2048)
   t99 = extract<15:8>(v2048)
  t100 = extract<63:56>(v2049)
  t101 = extract<55:48>(v2049)
  t102 = extract<47:40>(v2049)
  t103 = extract<39:32>(v2049)
  t104 = extract<31:24>(v2049)
  t105 = extract<23:16>(v2049)
  t106 = extract<15:8>(v2049)
  t107 = extract<63:56>(v2055)
  t108 = extract<55:48>(v2055)
  t109 = extract<47:40>(v2055)
  t110 = extract<39:32>(v2055)
  t111 = extract<31:24>(v2055)
  t112 = extract<23:16>(v2055)
  t113 = extract<15:8>(v2055)
  t114 = extract<63:56>(v2054)
  t115 = extract<55:48>(v2054)
  t116 = extract<47:40>(v2054)
  t117 = extract<39:32>(v2054)
  t118 = extract<31:24>(v2054)
  t119 = extract<23:16>(v2054)
  t120 = extract<15:8>(v2054)
  t121 = extract<63:56>(v2051)
  t122 = extract<55:48>(v2051)
  t123 = extract<47:40>(v2051)
  t124 = extract<39:32>(v2051)
  t125 = extract<31:24>(v2051)
  t126 = extract<23:16>(v2051)
  t127 = extract<15:8>(v2051)
  t128 = extract<63:56>(v2247)
  t129 = extract<55:48>(v2247)
  t130 = extract<47:40>(v2247)
  t131 = extract<39:32>(v2247)
  t132 = extract<31:24>(v2247)
  t133 = extract<23:16>(v2247)
  t134 = extract<15:8>(v2247)
  t135 = extract<63:56>(v2058)
  t136 = extract<55:48>(v2058)
  t137 = extract<47:40>(v2058)
  t138 = extract<39:32>(v2058)
  t139 = extract<31:24>(v2058)
  t140 = extract<23:16>(v2058)
  t141 = extract<15:8>(v2058)
  t142 = extract<63:56>(v2053)
  t143 = extract<55:48>(v2053)
  t144 = extract<47:40>(v2053)
  t145 = extract<39:32>(v2053)
  t146 = extract<31:24>(v2053)
  t147 = extract<23:16>(v2053)
  t148 = extract<15:8>(v2053)
  t149 = extract<63:56>(v2057)
  t150 = extract<55:48>(v2057)
  t151 = extract<47:40>(v2057)
  t152 = extract<39:32>(v2057)
  t153 = extract<31:24>(v2057)
  t154 = extract<23:16>(v2057)
  t155 = extract<15:8>(v2057)
  t156 = extract<63:56>(v2807)
  t157 = extract<55:48>(v2807)
  t158 = extract<47:40>(v2807)
  t159 = extract<39:32>(v2807)
  t160 = extract<31:24>(v2807)
  t161 = extract<23:16>(v2807)
  t162 = extract<15:8>(v2807)
  t163 = extract<63:56>(v2820)
  t164 = extract<55:48>(v2820)
  t165 = extract<47:40>(v2820)
  t166 = extract<39:32>(v2820)
  t167 = extract<31:24>(v2820)
  t168 = extract<23:16>(v2820)
  t169 = extract<15:8>(v2820)
  t170 = extract<63:56>(v2942)
  t171 = extract<55:48>(v2942)
  t172 = extract<47:40>(v2942)
  t173 = extract<39:32>(v2942)
  t174 = extract<31:24>(v2942)
  t175 = extract<23:16>(v2942)
  t176 = extract<15:8>(v2942)
  t177 = extract<63:56>(v2955)
  t178 = extract<55:48>(v2955)
  t179 = extract<47:40>(v2955)
  t180 = extract<39:32>(v2955)
  t181 = extract<31:24>(v2955)
  t182 = extract<23:16>(v2955)
  t183 = extract<15:8>(v2955)
  t184 = extract<63:56>(v2968)
  t185 = extract<55:48>(v2968)
  t186 = extract<47:40>(v2968)
  t187 = extract<39:32>(v2968)
  t188 = extract<31:24>(v2968)
  t189 = extract<23:16>(v2968)
  t190 = extract<15:8>(v2968)
  t191 = extract<63:56>(v2981)
  t192 = extract<55:48>(v2981)
  t193 = extract<47:40>(v2981)
  t194 = extract<39:32>(v2981)
  t195 = extract<31:24>(v2981)
  t196 = extract<23:16>(v2981)
  t197 = extract<15:8>(v2981)
  t198 = extract<63:56>(v2994)
  t199 = extract<55:48>(v2994)
  t200 = extract<47:40>(v2994)
  t201 = extract<39:32>(v2994)
  t202 = extract<31:24>(v2994)
  t203 = extract<23:16>(v2994)
  t204 = extract<15:8>(v2994)
  t205 = extract<63:56>(v3020)
  t206 = extract<55:48>(v3020)
  t207 = extract<47:40>(v3020)
  t208 = extract<39:32>(v3020)
  t209 = extract<31:24>(v3020)
  t210 = extract<23:16>(v3020)
  t211 = extract<15:8>(v3020)
  t212 = extract<63:56>(v3033)
  t213 = extract<55:48>(v3033)
  t214 = extract<47:40>(v3033)
  t215 = extract<39:32>(v3033)
  t216 = extract<31:24>(v3033)
  t217 = extract<23:16>(v3033)
  t218 = extract<15:8>(v3033)
  t219 = extract<63:56>(v3085)
  t220 = extract<55:48>(v3085)
  t221 = extract<47:40>(v3085)
  t222 = extract<39:32>(v3085)
  t223 = extract<31:24>(v3085)
  t224 = extract<23:16>(v3085)
  t225 = extract<15:8>(v3085)
  t226 = extract<63:56>(v6414)
  t227 = extract<55:48>(v6414)
  t228 = extract<47:40>(v6414)
  t229 = extract<39:32>(v6414)
  t230 = extract<31:24>(v6414)
  t231 = extract<23:16>(v6414)
  t232 = extract<15:8>(v6414)
  t233 = extract<63:56>(v6498)
  t234 = extract<55:48>(v6498)
  t235 = extract<47:40>(v6498)
  t236 = extract<39:32>(v6498)
  t237 = extract<31:24>(v6498)
  t238 = extract<23:16>(v6498)
  t239 = extract<15:8>(v6498)
  t240 = extract<63:56>(v6704)
  t241 = extract<55:48>(v6704)
  t242 = extract<47:40>(v6704)
  t243 = extract<39:32>(v6704)
  t244 = extract<31:24>(v6704)
  t245 = extract<23:16>(v6704)
  t246 = extract<15:8>(v6704)
  t247 = extract<63:56>(v6847)
  t248 = extract<55:48>(v6847)
  t249 = extract<47:40>(v6847)
  t250 = extract<39:32>(v6847)
  t251 = extract<31:24>(v6847)
  t252 = extract<23:16>(v6847)
  t253 = extract<15:8>(v6847)
  t254 = extract<63:56>(v6898)
  t255 = extract<55:48>(v6898)
  t256 = extract<47:40>(v6898)
  t257 = extract<39:32>(v6898)
  t258 = extract<31:24>(v6898)
  t259 = extract<23:16>(v6898)
  t260 = extract<15:8>(v6898)
  t261 = extract<63:56>(v6933)
  t262 = extract<55:48>(v6933)
  t263 = extract<47:40>(v6933)
  t264 = extract<39:32>(v6933)
  t265 = extract<31:24>(v6933)
  t266 = extract<23:16>(v6933)
  t267 = extract<15:8>(v6933)
  t268 = extract<63:56>(v7044)
  t269 = extract<55:48>(v7044)
  t270 = extract<47:40>(v7044)
  t271 = extract<39:32>(v7044)
  t272 = extract<31:24>(v7044)
  t273 = extract<23:16>(v7044)
  t274 = extract<15:8>(v7044)
  t275 = extract<63:56>(v7281)
  t276 = extract<55:48>(v7281)
  t277 = extract<47:40>(v7281)
  t278 = extract<39:32>(v7281)
  t279 = extract<31:24>(v7281)
  t280 = extract<23:16>(v7281)
  t281 = extract<15:8>(v7281)
  t282 = extract<31:0>(v2994)
  t283 = extract<63:56>(v7660)
  t284 = extract<55:48>(v7660)
  t285 = extract<47:40>(v7660)
  t286 = extract<39:32>(v7660)
  t287 = extract<31:24>(v7660)
  t288 = extract<23:16>(v7660)
  t289 = extract<15:8>(v7660)
  t290 = extract<63:56>(v7695)
  t291 = extract<55:48>(v7695)
  t292 = extract<47:40>(v7695)
  t293 = extract<39:32>(v7695)
  t294 = extract<31:24>(v7695)
  t295 = extract<23:16>(v7695)
  t296 = extract<15:8>(v7695)
  t297 = extract<63:56>(v8179)
  t298 = extract<55:48>(v8179)
  t299 = extract<47:40>(v8179)
  t300 = extract<39:32>(v8179)
  t301 = extract<31:24>(v8179)
  t302 = extract<23:16>(v8179)
  t303 = extract<15:8>(v8179)
  t304 = extract<63:56>(v8183)
  t305 = extract<55:48>(v8183)
  t306 = extract<47:40>(v8183)
  t307 = extract<39:32>(v8183)
  t308 = extract<31:24>(v8183)
  t309 = extract<23:16>(v8183)
  t310 = extract<15:8>(v8183)
  t311 = extract<63:56>(v8203)
  t312 = extract<55:48>(v8203)
  t313 = extract<47:40>(v8203)
  t314 = extract<39:32>(v8203)
  t315 = extract<31:24>(v8203)
  t316 = extract<23:16>(v8203)
  t317 = extract<15:8>(v8203)
  t318 = extract<63:56>(v8157)
  t319 = extract<55:48>(v8157)
  t320 = extract<47:40>(v8157)
  t321 = extract<39:32>(v8157)
  t322 = extract<31:24>(v8157)
  t323 = extract<23:16>(v8157)
  t324 = extract<15:8>(v8157)
  t325 = extract<63:56>(v8213)
  t326 = extract<55:48>(v8213)
  t327 = extract<47:40>(v8213)
  t328 = extract<39:32>(v8213)
  t329 = extract<31:24>(v8213)
  t330 = extract<23:16>(v8213)
  t331 = extract<15:8>(v8213)
  t332 = extract<63:56>(v8191)
  t333 = extract<55:48>(v8191)
  t334 = extract<47:40>(v8191)
  t335 = extract<39:32>(v8191)
  t336 = extract<31:24>(v8191)
  t337 = extract<23:16>(v8191)
  t338 = extract<15:8>(v8191)
  t339 = extract<63:56>(v8339)
  t340 = extract<55:48>(v8339)
  t341 = extract<47:40>(v8339)
  t342 = extract<39:32>(v8339)
  t343 = extract<31:24>(v8339)
  t344 = extract<23:16>(v8339)
  t345 = extract<15:8>(v8339)
  t346 = extract<63:56>(v8341)
  t347 = extract<55:48>(v8341)
  t348 = extract<47:40>(v8341)
  t349 = extract<39:32>(v8341)
  t350 = extract<31:24>(v8341)
  t351 = extract<23:16>(v8341)
  t352 = extract<15:8>(v8341)
  t353 = extract<31:0>(v8481)
  t354 = -(v8528)
  t355 = extract<63:56>(v8185)
  t356 = extract<55:48>(v8185)
  t357 = extract<47:40>(v8185)
  t358 = extract<39:32>(v8185)
  t359 = extract<31:24>(v8185)
  t360 = extract<23:16>(v8185)
  t361 = extract<15:8>(v8185)
  t362 = extract<7:0>(v8609)
  t363 = (0x2 * extract<7:0>(v8609))
  t364 = (0x3 * extract<7:0>(v8609))
  t365 = (0x4 * extract<7:0>(v8609))
  t366 = (0x5 * extract<7:0>(v8609))
  t367 = (0x6 * extract<7:0>(v8609))
  t368 = (0x7 * extract<7:0>(v8609))
  t369 = (0x8 * extract<7:0>(v8609))
  t370 = (0x9 * extract<7:0>(v8609))
  t371 = (0xa * extract<7:0>(v8609))
  t372 = (0xb * extract<7:0>(v8609))
  t373 = (0xc * extract<7:0>(v8609))
  t374 = (0xd * extract<7:0>(v8609))
  t375 = (0xe * extract<7:0>(v8609))
  t376 = (0xf * extract<7:0>(v8609))
  t377 = (0x10 * extract<7:0>(v8609))
  t378 = (0x11 * extract<7:0>(v8609))
  t379 = (0x12 * extract<7:0>(v8609))
  t380 = (0x13 * extract<7:0>(v8609))
  t381 = (0x14 * extract<7:0>(v8609))
  t382 = (0x15 * extract<7:0>(v8609))
  t383 = (0x16 * extract<7:0>(v8609))
  t384 = (0x17 * extract<7:0>(v8609))
  t385 = (0x18 * extract<7:0>(v8609))
  t386 = (0x19 * extract<7:0>(v8609))
  t387 = (0x1a * extract<7:0>(v8609))
  t388 = (0x1b * extract<7:0>(v8609))
  t389 = (0x1c * extract<7:0>(v8609))
  t390 = (0x1d * extract<7:0>(v8609))
  t391 = (0x1e * extract<7:0>(v8609))
  t392 = (0x1f * extract<7:0>(v8609))
  t393 = (0x20 * extract<7:0>(v8609))
  t394 = (0x21 * extract<7:0>(v8609))
  t395 = (0x22 * extract<7:0>(v8609))
  t396 = (0x23 * extract<7:0>(v8609))
  t397 = (0x24 * extract<7:0>(v8609))
  t398 = (0x25 * extract<7:0>(v8609))
  t399 = (0x26 * extract<7:0>(v8609))
  t400 = (0x27 * extract<7:0>(v8609))
  t401 = (0x28 * extract<7:0>(v8609))
  t402 = (0x29 * extract<7:0>(v8609))
  t403 = (0x2a * extract<7:0>(v8609))
  t404 = (0x2b * extract<7:0>(v8609))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812e7b39: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c9aab5: mov rbp, rsp
    rbp = v2770;

    // 0x180c9aabf: mov r15, r12
    r15 = v2673;

    // 0x180c9aac2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c9aacd: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c9aad6: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c9aae2: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180c9aaea: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180c9ab2d: mov rsi, rax
    rsi = v2879;

    // 0x180c9ab30: mov r12, rax
    r12 = v2879;

    // 0x180c9ab43: mov r14, qword ptr [r15 + 0x50]
    r14 = v2234;

    // 0x180c9ab4e: imul rdi, r9
    rdi = v2901;

    // 0x180c9ab58: mov rsi, qword ptr [r15 + 0x78]
    rsi = v2048;

    // 0x180c9ab63: mov rsi, qword ptr [r15 + 0x80]
    rsi = v2049;

    // 0x180c9ab71: mov rsi, qword ptr [r15 + 0xb8]
    rsi = v2054;

    // 0x180c9ab7f: mov rsi, qword ptr [r15 + 0xc8]
    rsi = v2051;

    // 0x180c9ab8d: mov r13, qword ptr [r15 + 0xf0]
    r13 = v2247;

    // 0x180c9aba6: mov rsi, qword ptr [r15 + 0x120]
    rsi = v2058;

    // 0x180c9abb4: mov rsi, qword ptr [r15 + 0x138]
    rsi = v2053;

    // 0x180c9abde: mov rax, qword ptr [r15 + 0x170]
    rax = v2411;

    // 0x180c9abe9: mov rsi, qword ptr [r15 + 0x178]
    rsi = v2057;

    // 0x180c9ac13: mov rsi, r12
    rsi = v2889;

    // 0x180c9ac26: imul rdi, r9
    rdi = v3123;

    // 0x180c9ac52: mov rdx, r12
    rdx = v2889;

    // 0x180c9ac65: imul rsi, r9
    rsi = v3187;

    // 0x180c9ac80: mov rdx, r12
    rdx = v2889;

    // 0x180c9ac93: imul rsi, r9
    rsi = v3247;

    // 0x180c9acae: mov rdx, r12
    rdx = v2889;

    // 0x180c9acc1: imul rsi, r9
    rsi = v3307;

    // 0x180c9acdc: mov rdx, r12
    rdx = v2889;

    // 0x180c9acef: imul rsi, r9
    rsi = v3367;

    // 0x180c9ad0a: mov rdx, r12
    rdx = v2889;

    // 0x180c9ad1d: imul rsi, r9
    rsi = v3427;

    // 0x180c9ad35: mov rsi, r8
    rsi = v2835;

    // 0x180c9ad3b: mov rdx, r12
    rdx = v2889;

    // 0x180c9ad4e: imul r8, r9
    r8 = v3489;

    // 0x180c9ad69: mov r10, r12
    r10 = v2889;

    // 0x180c9ad7c: mov r10, rdx
    r10 = v3549;

    // 0x180c9ad7f: imul r10, r9
    r10 = v3557;

    // 0x180c9adc4: mov rax, rsi
    rax = v3468;

    // 0x180c9adc7: sub r13, rbx
    r13 = t1;

    // 0x180c9adca: add r13, r11
    r13 = t2;

    // 0x180c9adcd: sub r13, r8
    r13 = t3;

    // 0x180c9add0: sub r13, r10
    r13 = t4;

    // 0x180c9addd: add r11, r13
    r11 = t5;

    // 0x180c9ade0: imul r11, rdi
    r11 = v3668;

    // 0x180c9ae04: sub rdx, r11
    rdx = t6;

    // 0x180c9ae07: add r8, r11
    r8 = t7;

    // 0x180c9ae0e: add r8, rdx
    r8 = v3742;

    // 0x180c9ae34: imul r12, rcx
    r12 = v3788;

    // 0x180c9ae67: mov rsi, rax
    rsi = v3632;

    // 0x180c9ae84: imul rcx, r9
    rcx = v3874;

    // 0x180c9ae88: mov r11, rbx
    r11 = v2833;

    // 0x180c9ae8e: mov r9, rax
    r9 = v3854;

    // 0x180c9aebe: mov r14, rsi
    r14 = v3852;

    // 0x180c9aed2: imul rax, rdi
    rax = v3925;

    // 0x180c9aef0: mov r12, rax
    r12 = v4006;

    // 0x180c9af0a: mov rsi, rax
    rsi = v4037;

    // 0x180c9af3c: imul rcx, rdi
    rcx = v4099;

    // 0x180c9af40: add rdx, qword ptr [rbp - 0x38]
    rdx = t8;

    // 0x180c9af44: sub rdx, rbx
    rdx = t9;

    // 0x180c9af47: sub rdx, rcx
    rdx = t10;

    // 0x180c9af4a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3697;

    // 0x180c9af55: add rcx, rdx
    rcx = v4141;

    // 0x180c9af69: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3153;

    // 0x180c9af70: mov rdx, rsi
    rdx = v4170;

    // 0x180c9af73: xor rdx, rax
    rdx = v4168;

    // 0x180c9af7a: mov rcx, rdx
    rcx = v4181;

    // 0x180c9af81: mov r10, rdx
    r10 = v4181;

    // 0x180c9af98: mov r13, rsi
    r13 = v4170;

    // 0x180c9af9b: xor r13, r11
    r13 = v4217;

    // 0x180c9afa2: mov rcx, r13
    rcx = v4228;

    // 0x180c9afa9: mov rdx, r13
    rdx = v4228;

    // 0x180c9afcb: mov rax, rsi
    rax = v4170;

    // 0x180c9afce: mov rdi, rsi
    rdi = v4170;

    // 0x180c9afd1: xor rax, r11
    rax = v4279;

    // 0x180c9afd8: mov rcx, rax
    rcx = v4292;

    // 0x180c9afdf: mov r13, rax
    r13 = v4292;

    // 0x180c9b017: mov r11, rdi
    r11 = v4283;

    // 0x180c9b01a: xor r11, r10
    r11 = v4358;

    // 0x180c9b021: mov rcx, r11
    rcx = v4369;

    // 0x180c9b028: mov r13, r11
    r13 = v4369;

    // 0x180c9b068: mov r11, rdi
    r11 = v4283;

    // 0x180c9b06b: xor r11, rax
    r11 = v4456;

    // 0x180c9b072: mov rcx, r11
    rcx = v4467;

    // 0x180c9b079: mov r13, r11
    r13 = v4467;

    // 0x180c9b0ac: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3072;

    // 0x180c9b0b0: mov r10, rdi
    r10 = v4542;

    // 0x180c9b0b3: xor r10, rax
    r10 = v4540;

    // 0x180c9b0ba: mov rcx, r10
    rcx = v4553;

    // 0x180c9b0c1: mov rdx, r10
    rdx = v4553;

    // 0x180c9b0e0: mov r10, rdi
    r10 = v4542;

    // 0x180c9b0e3: mov rax, rdi
    rax = v4542;

    // 0x180c9b0e6: xor r10, rsi
    r10 = v4597;

    // 0x180c9b0ed: mov rcx, r10
    rcx = v4610;

    // 0x180c9b0f4: mov rdi, r10
    rdi = v4610;

    // 0x180c9b11f: mov rsi, rax
    rsi = v4601;

    // 0x180c9b122: mov r9, rax
    r9 = v4601;

    // 0x180c9b125: xor rsi, rdx
    rsi = v4666;

    // 0x180c9b12c: mov rcx, rsi
    rcx = v4679;

    // 0x180c9b133: mov r10, rsi
    r10 = v4679;

    // 0x180c9b157: mov r14, qword ptr [rbp - 0x98]
    r14 = v2875;

    // 0x180c9b16f: sub r12, rbx
    r12 = v4757;

    // 0x180c9b172: mov rax, qword ptr [rbp - 0xb8]
    rax = v2794;

    // 0x180c9b179: add rax, rbx
    rax = v4767;

    // 0x180c9b186: mov r11, rbx
    r11 = v4788;

    // 0x180c9b197: imul r12, rdx
    r12 = v4809;

    // 0x180c9b1ac: mov rax, r9
    rax = v4670;

    // 0x180c9b1af: xor rax, rsi
    rax = v4830;

    // 0x180c9b1b6: mov rcx, rax
    rcx = v4841;

    // 0x180c9b1bd: mov r10, rax
    r10 = v4841;

    // 0x180c9b1eb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3207;

    // 0x180c9b204: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3267;

    // 0x180c9b21d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3327;

    // 0x180c9b236: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3387;

    // 0x180c9b24f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3447;

    // 0x180c9b268: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3509;

    // 0x180c9b293: mov r14, rcx
    r14 = v5017;

    // 0x180c9b2a4: mov rsi, r9
    rsi = v4670;

    // 0x180c9b2a7: xor rsi, rax
    rsi = v5037;

    // 0x180c9b2ae: mov rcx, rsi
    rcx = v5048;

    // 0x180c9b2b5: mov r8, rsi
    r8 = v5048;

    // 0x180c9b2c9: mov r10, r8
    r10 = v5088;

    // 0x180c9b2da: mov rax, rbx
    rax = v5009;

    // 0x180c9b2dd: xor rax, rdi
    rax = v5108;

    // 0x180c9b2e4: mov rcx, rax
    rcx = v5119;

    // 0x180c9b2eb: mov rsi, rax
    rsi = v5119;

    // 0x180c9b302: mov r9, rbx
    r9 = v5009;

    // 0x180c9b305: xor r9, r8
    r9 = v5155;

    // 0x180c9b30c: mov rcx, r9
    rcx = v5166;

    // 0x180c9b313: mov rax, r9
    rax = v5166;

    // 0x180c9b346: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3942;

    // 0x180c9b34a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3621;

    // 0x180c9b353: sub r11, rdi
    r11 = v5210;

    // 0x180c9b36a: mov r14, r11
    r14 = v5262;

    // 0x180c9b374: imul rdi, rcx
    rdi = v5283;

    // 0x180c9b378: mov r11, rdi
    r11 = v5306;

    // 0x180c9b39d: mov rdi, rbx
    rdi = v5009;

    // 0x180c9b3a0: xor rdi, rsi
    rdi = v5335;

    // 0x180c9b3a7: mov rcx, rdi
    rcx = v5346;

    // 0x180c9b3ae: mov r9, rdi
    r9 = v5346;

    // 0x180c9b3e8: mov rdi, rbx
    rdi = v5009;

    // 0x180c9b3ef: xor rdi, rsi
    rdi = v5421;

    // 0x180c9b3f6: mov rcx, rdi
    rcx = v5443;

    // 0x180c9b3fd: mov r9, rdi
    r9 = v5443;

    // 0x180c9b43f: xor rbx, rdi
    rbx = v5534;

    // 0x180c9b446: mov rcx, rbx
    rcx = v5543;

    // 0x180c9b44d: mov rdx, rbx
    rdx = v5543;

    // 0x180c9b499: lea rcx, [r11 + r13]
    rcx = v5310;

    // 0x180c9b4a4: mov rax, r14
    rax = v5291;

    // 0x180c9b4c1: mov r9, qword ptr [rbp - 0x68]
    r9 = v3072;

    // 0x180c9b4c5: mov rax, r9
    rax = v5702;

    // 0x180c9b4c8: xor rax, rbx
    rax = v5700;

    // 0x180c9b4cf: mov rcx, rax
    rcx = v5713;

    // 0x180c9b4d6: mov r8, rax
    r8 = v5713;

    // 0x180c9b4ed: mov rdx, r9
    rdx = v5702;

    // 0x180c9b4f0: xor rdx, rdi
    rdx = v5749;

    // 0x180c9b4f7: mov rcx, rdx
    rcx = v5760;

    // 0x180c9b4fe: mov rax, rdx
    rax = v5760;

    // 0x180c9b505: shr rax, cl
    rax = v5775;

    // 0x180c9b513: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3942;

    // 0x180c9b517: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3697;

    // 0x180c9b54d: mov rdx, r9
    rdx = v5702;

    // 0x180c9b550: xor rdx, rax
    rdx = v5865;

    // 0x180c9b557: mov rcx, rdx
    rcx = v5876;

    // 0x180c9b55e: mov rdi, rdx
    rdi = v5876;

    // 0x180c9b58f: mov rdx, r9
    rdx = v5702;

    // 0x180c9b592: xor rdx, r10
    rdx = v5939;

    // 0x180c9b599: mov rcx, rdx
    rcx = v5950;

    // 0x180c9b5a0: mov rdi, rdx
    rdi = v5950;

    // 0x180c9b5aa: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4037;

    // 0x180c9b5b1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3798;

    // 0x180c9b5b5: mov r15, qword ptr [rbp - 0x48]
    r15 = v3824;

    // 0x180c9b5f1: mov rdx, r9
    rdx = v5702;

    // 0x180c9b5f4: xor rdx, rax
    rdx = v6058;

    // 0x180c9b5fb: mov rcx, rdx
    rcx = v6069;

    // 0x180c9b602: mov rdi, rdx
    rdi = v6069;

    // 0x180c9b60c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3977;

    // 0x180c9b613: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4149;

    // 0x180c9b61a: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4425;

    // 0x180c9b63d: sub rdi, r13
    rdi = v6141;

    // 0x180c9b640: sub rdi, r14
    rdi = v6149;

    // 0x180c9b657: add r12, qword ptr [rbp - 0xe0]
    r12 = v6175;

    // 0x180c9b665: add r12, r14
    r12 = v6191;

    // 0x180c9b67f: mov r9, rdx
    r9 = v6219;

    // 0x180c9b686: add rcx, rax
    rcx = v6209;

    // 0x180c9b689: mov rax, rcx
    rax = v6243;

    // 0x180c9b69a: mov r12, qword ptr [rbp - 0x40]
    r12 = v3942;

    // 0x180c9b6b8: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2807;

    // 0x180c9b6bc: imul rdx, rsi
    rdx = t11;

    // 0x180c9b6c0: xor rcx, rsi
    rcx = t12;

    // 0x180c9b6c3: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4926;

    // 0x180c9b6ca: sub rsi, r8
    rsi = v6287;

    // 0x180c9b6cd: mov r11, qword ptr [rbp - 0x20]
    r11 = v5293;

    // 0x180c9b6d1: mov rbx, r11
    rbx = v6310;

    // 0x180c9b6d4: mov r14, qword ptr [rbp - 0x70]
    r14 = v4739;

    // 0x180c9b6db: mov r10, qword ptr [rbp - 0x10]
    r10 = v5017;

    // 0x180c9b6df: or rbx, r10
    rbx = v6316;

    // 0x180c9b6e2: mov rdi, rbx
    rdi = v6325;

    // 0x180c9b6e5: imul rdi, rsi
    rdi = v6302;

    // 0x180c9b6e9: sub rdx, r8
    rdx = v6289;

    // 0x180c9b6ec: add r8, rdi
    r8 = v6334;

    // 0x180c9b6ef: sub rdx, rdi
    rdx = t13;

    // 0x180c9b6f2: sub rsi, rdi
    rsi = t14;

    // 0x180c9b6f5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5645;

    // 0x180c9b6fd: add r8, rdx
    r8 = v6346;

    // 0x180c9b700: sub rsi, rdx
    rsi = v6362;

    // 0x180c9b703: or r9, qword ptr [rbp - 0x30]
    r9 = v5815;

    // 0x180c9b70f: add rsi, r8
    rsi = v6376;

    // 0x180c9b712: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2792;

    // 0x180c9b72c: or rdx, qword ptr [rbp - 0x150]
    rdx = v3591;

    // 0x180c9b733: mov rax, qword ptr [rbp - 0x78]
    rax = v2994;

    // 0x180c9b737: mov rsi, qword ptr [rbp - 0x168]
    rsi = v2820;

    // 0x180c9b73e: sub rsi, rax
    rsi = t15;

    // 0x180c9b741: or rdx, r9
    rdx = v6392;

    // 0x180c9b744: or rdx, rdi
    rdx = v6370;

    // 0x180c9b747: mov r9, rdi
    r9 = v6370;

    // 0x180c9b74e: add rsi, rax
    rsi = v6466;

    // 0x180c9b762: mov r15, r12
    r15 = v6266;

    // 0x180c9b772: xor rdi, qword ptr [rbp - 0xc0]
    rdi = t16;

    // 0x180c9b779: mov r8, qword ptr [rbp - 0x160]
    r8 = v2942;

    // 0x180c9b780: sub rdi, r8
    rdi = t17;

    // 0x180c9b783: imul rdi, r14
    rdi = v6547;

    // 0x180c9b787: mov r12, r14
    r12 = v6314;

    // 0x180c9b794: imul rsi, r8
    rsi = t18;

    // 0x180c9b798: sub rsi, rdi
    rsi = t19;

    // 0x180c9b79f: add rsi, rdi
    rsi = v6555;

    // 0x180c9b7a2: lea rdi, [rsi + r8]
    rdi = t20;

    // 0x180c9b7a6: mov r10, r8
    r10 = v6545;

    // 0x180c9b7a9: neg rsi
    rsi = t21;

    // 0x180c9b7ac: mov r8, rsi
    r8 = v6591;

    // 0x180c9b7af: sub r8, r10
    r8 = t22;

    // 0x180c9b7bf: add r10, r8
    r10 = t23;

    // 0x180c9b7c2: mov r14, qword ptr [rbp - 0x28]
    r14 = v5009;

    // 0x180c9b7c6: add r8, r14
    r8 = v6601;

    // 0x180c9b7c9: imul r8, r11
    r8 = v6628;

    // 0x180c9b7cd: mov r14, r11
    r14 = v6310;

    // 0x180c9b7d0: add rdi, r8
    rdi = t24;

    // 0x180c9b7d3: sub rsi, r8
    rsi = t25;

    // 0x180c9b7d6: sub r10, r8
    r10 = t26;

    // 0x180c9b7dd: mov rax, r9
    rax = v6492;

    // 0x180c9b7e0: add rdi, rsi
    rdi = v6642;

    // 0x180c9b7e3: sub r10, rsi
    r10 = v6658;

    // 0x180c9b7f0: add rsi, r10
    rsi = t27;

    // 0x180c9b7f3: mov r9, qword ptr [rbp - 0x38]
    r9 = v6392;

    // 0x180c9b7fb: add rsi, rdi
    rsi = v6672;

    // 0x180c9b81c: mov r8, qword ptr [rbp - 0x148]
    r8 = v2833;

    // 0x180c9b826: mov r11, qword ptr [rbp - 0x170]
    r11 = v2955;

    // 0x180c9b82d: sub r8, r11
    r8 = t28;

    // 0x180c9b830: add r8, rsi
    r8 = t29;

    // 0x180c9b83d: add rsi, r8
    rsi = t30;

    // 0x180c9b840: imul rsi, r14
    rsi = v6771;

    // 0x180c9b84e: imul r8, r11
    r8 = t31;

    // 0x180c9b852: mov r10, rcx
    r10 = v6293;

    // 0x180c9b855: sub r10, r11
    r10 = t32;

    // 0x180c9b858: add r11, rsi
    r11 = t33;

    // 0x180c9b85b: sub r8, rsi
    r8 = t34;

    // 0x180c9b85e: sub r10, rsi
    r10 = t35;

    // 0x180c9b865: add r11, r8
    r11 = v6799;

    // 0x180c9b868: sub r10, r8
    r10 = v6815;

    // 0x180c9b86f: add r10, r11
    r10 = v6827;

    // 0x180c9b879: mov rsi, qword ptr [rbp - 0x178]
    rsi = v2968;

    // 0x180c9b880: mov r8, qword ptr [rbp - 0x110]
    r8 = v4994;

    // 0x180c9b887: sub rsi, r8
    rsi = v6866;

    // 0x180c9b88a: or rbx, r9
    rbx = v6325;

    // 0x180c9b88d: mov r11, rax
    r11 = v6670;

    // 0x180c9b890: or rbx, rax
    rbx = v6878;

    // 0x180c9b893: imul rsi, rbx
    rsi = v6870;

    // 0x180c9b897: add rsi, r8
    rsi = v6894;

    // 0x180c9b8a1: mov r15, qword ptr [rbp - 0x180]
    r15 = v3033;

    // 0x180c9b8a8: mov rsi, qword ptr [rbp - 0x188]
    rsi = v2981;

    // 0x180c9b8af: sub rsi, r15
    rsi = t36;

    // 0x180c9b8b6: add rsi, r15
    rsi = v6917;

    // 0x180c9b8ca: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2994;

    // 0x180c9b8ce: imul rdx, rsi
    rdx = t37;

    // 0x180c9b8d2: mov rax, qword ptr [rbp - 0xa0]
    rax = v3153;

    // 0x180c9b8d9: sub rsi, rax
    rsi = v6954;

    // 0x180c9b8dc: mov r8, rsi
    r8 = v6962;

    // 0x180c9b8df: imul r8, r12
    r8 = v6970;

    // 0x180c9b8e3: sub rdx, rax
    rdx = v6956;

    // 0x180c9b8e6: lea r10, [r8 + rax]
    r10 = v6972;

    // 0x180c9b8ea: sub rdx, r8
    rdx = t38;

    // 0x180c9b8ed: sub rsi, r8
    rsi = t39;

    // 0x180c9b8f0: mov r8, qword ptr [rbp - 0x10]
    r8 = v5017;

    // 0x180c9b8f8: add r10, rdx
    r10 = v6984;

    // 0x180c9b8fb: sub rsi, rdx
    rsi = v6994;

    // 0x180c9b8fe: mov rdx, r9
    rdx = v6698;

    // 0x180c9b901: or rdx, r14
    rdx = v6640;

    // 0x180c9b904: or rdx, r11
    rdx = v7026;

    // 0x180c9b907: imul rsi, rdx
    rsi = v7016;

    // 0x180c9b90b: add rsi, r10
    rsi = t40;

    // 0x180c9b915: mov rax, qword ptr [rbp - 0x190]
    rax = v3007;

    // 0x180c9b91c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4960;

    // 0x180c9b923: sub rax, rdx
    rax = v7063;

    // 0x180c9b926: imul rax, rbx
    rax = v7067;

    // 0x180c9b92a: add rax, rdx
    rax = v7075;

    // 0x180c9b934: mov rax, qword ptr [rbp - 0x120]
    rax = v4943;

    // 0x180c9b93b: sub rdi, rax
    rdi = v6743;

    // 0x180c9b94b: imul rdx, r12
    rdx = v7110;

    // 0x180c9b94f: add rdx, rax
    rdx = v7118;

    // 0x180c9b952: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3020;

    // 0x180c9b959: sub rax, rdx
    rax = t41;

    // 0x180c9b95c: mov rdi, r8
    rdi = v7002;

    // 0x180c9b963: mov r12, qword ptr [rbp - 0x158]
    r12 = v4060;

    // 0x180c9b96a: mov r8, r12
    r8 = v7146;

    // 0x180c9b970: sub r8, rdi
    r8 = v7150;

    // 0x180c9b980: imul r8, r14
    r8 = v7168;

    // 0x180c9b984: lea r10, [rdi + r8]
    r10 = v7176;

    // 0x180c9b988: sub rax, r10
    rax = t42;

    // 0x180c9b98e: sub rcx, rdx
    rcx = t43;

    // 0x180c9b991: sub rcx, rdi
    rcx = v7198;

    // 0x180c9b994: sub rcx, r8
    rcx = t44;

    // 0x180c9b99b: add r10, rax
    r10 = v7190;

    // 0x180c9b99e: sub rcx, rax
    rcx = v7214;

    // 0x180c9b9a5: add rcx, r10
    rcx = v7226;

    // 0x180c9b9af: mov rax, r15
    rax = v6917;

    // 0x180c9b9b2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4977;

    // 0x180c9b9b9: sub rax, rcx
    rax = v7265;

    // 0x180c9b9bc: imul rax, rbx
    rax = v7269;

    // 0x180c9b9c0: add rax, rcx
    rax = v7277;

    // 0x180c9b9d4: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v3059;

    // 0x180c9b9db: sub r15, rdi
    r15 = v7304;

    // 0x180c9b9e3: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v3046;

    // 0x180c9b9ea: sbb r10, r8
    r10 = v7316;

    // 0x180c9b9f6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2875;

    // 0x180c9b9fd: mov rax, qword ptr [rbp - 0x90]
    rax = v3621;

    // 0x180c9ba19: mov rax, qword ptr [rbp - 0x60]
    rax = v3697;

    // 0x180c9ba2c: mov r14, qword ptr [rbp - 0x40]
    r14 = v3942;

    // 0x180c9ba33: mov r11, qword ptr [rbp - 0x10]
    r11 = v5017;

    // 0x180c9ba45: add rdx, r10
    rdx = v7434;

    // 0x180c9ba48: add rax, rdi
    rax = v7302;

    // 0x180c9ba5c: mov eax, dword ptr [rbp - 0x78]
    rax = t45;

    // 0x180c9ba5f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4037;

    // 0x180c9ba66: sub rcx, rax
    rcx = t46;

    // 0x180c9ba69: imul rcx, qword ptr [rbp - 0x70]
    rcx = v7494;

    // 0x180c9ba6e: add rcx, rax
    rcx = t47;

    // 0x180c9ba7b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3072;

    // 0x180c9ba83: sub rax, rcx
    rax = t48;

    // 0x180c9ba8a: mov r15, r11
    r15 = v7411;

    // 0x180c9ba8d: sub r12, rcx
    r12 = t49;

    // 0x180c9ba90: sub r12, rax
    r12 = v7536;

    // 0x180c9ba9d: add r12, rdx
    r12 = t50;

    // 0x180c9baae: sub rdx, rcx
    rdx = t48;

    // 0x180c9bab1: sub rdi, rcx
    rdi = t48;

    // 0x180c9bab4: lea rsi, [rcx + rax]
    rsi = v7506;

    // 0x180c9bab8: sub rdx, rax
    rdx = v7568;

    // 0x180c9babb: sub rdi, rax
    rdi = v7576;

    // 0x180c9babe: mov rax, rdi
    rax = v7594;

    // 0x180c9bac1: mov r11, qword ptr [rbp - 0x20]
    r11 = v5293;

    // 0x180c9bac5: imul r12, r11
    r12 = v7554;

    // 0x180c9bac9: add rsi, r12
    rsi = t51;

    // 0x180c9bacc: sub rdx, r12
    rdx = t52;

    // 0x180c9bacf: sub rax, r12
    rax = t53;

    // 0x180c9bad2: mov r8, qword ptr [rbp - 0x18]
    r8 = v5645;

    // 0x180c9bada: add rsi, rdx
    rsi = v7610;

    // 0x180c9badd: sub rax, rdx
    rax = v7626;

    // 0x180c9bae4: add rax, rsi
    rax = v7640;

    // 0x180c9baee: mov rax, qword ptr [rbp - 0xc0]
    rax = v3085;

    // 0x180c9baf5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4909;

    // 0x180c9bafc: sub rax, rcx
    rax = v7679;

    // 0x180c9baff: imul rax, rbx
    rax = v7683;

    // 0x180c9bb03: add rax, rcx
    rax = v7691;

    // 0x180c9bb0d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2794;

    // 0x180c9bb14: mov rax, qword ptr [rbp - 0x58]
    rax = v5088;

    // 0x180c9bb1b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5009;

    // 0x180c9bb1f: sub rax, rdx
    rax = v7718;

    // 0x180c9bb22: mov rcx, rax
    rcx = v7728;

    // 0x180c9bb36: add rax, rdx
    rax = v7726;

    // 0x180c9bb43: sub rdx, rax
    rdx = v7760;

    // 0x180c9bb4a: add rdx, rax
    rdx = v7752;

    // 0x180c9bb7f: add rsi, rdx
    rsi = v7814;

    // 0x180c9bb89: mov r10, qword ptr [rbp - 0x198]
    r10 = v2909;

    // 0x180c9bb90: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4788;

    // 0x180c9bbaa: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4769;

    // 0x180c9bbc5: add rdx, rax
    rdx = v7887;

    // 0x180c9bbf4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4739;

    // 0x180c9bbf8: imul rax, rcx
    rax = v7947;

    // 0x180c9bc06: imul rcx, rdx
    rcx = v7955;

    // 0x180c9bc1b: sub rcx, rdx
    rcx = v7957;

    // 0x180c9bc2b: imul rsi, r11
    rsi = v7985;

    // 0x180c9bc43: sub rcx, rdi
    rcx = v7997;

    // 0x180c9bc58: sub rcx, r8
    rcx = v8019;

    // 0x180c9bc70: add rax, rdx
    rax = v8063;

    // 0x180c9bc76: add rax, rdi
    rax = v8079;

    // 0x180c9bc79: add rax, r8
    rax = v8087;

    // 0x180c9bc7c: add rax, r9
    rax = v8095;

    // 0x180c9bc90: mov r12, r13
    r12 = v6422;

    // 0x180c9bc9a: pop rbp
    rbp = v2057;

    // 0x1803ed9ef: mov rsp, r12
    rsp = v8129;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6414;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6498;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6704;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6847;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6898;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6933;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7044;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7079;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7246;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7281;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7660;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7695;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v8163;

    // 0x180019c53: mov rbp, rdx
    rbp = v8173;

    // 0x180019c56: mov rsi, rcx
    rsi = v8171;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6100;

    // 0x180019c6b: mov rdi, r9
    rdi = v8185;

    // 0x180019c6e: imul rdi, rdx
    rdi = t54;

    // 0x180019c72: mov r8, rdi
    r8 = v8351;

    // 0x180019c75: shr r8, 0x20
    r8 = t55;

    // 0x180019c79: mov rcx, rdi
    rcx = v8351;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t56;

    // 0x180019c80: shr r8, cl
    r8 = t57;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8390;

    // 0x180019c97: sub rcx, r12
    rcx = v8392;

    // 0x180019ca3: xor rdi, r8
    rdi = t58;

    // 0x180019ca6: imul rdi, rdx
    rdi = t59;

    // 0x180019caa: xor rdi, r9
    rdi = t60;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8388;

    // 0x180019cb8: sub rcx, r13
    rcx = v8442;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8345;

    // 0x180019cc4: sub rax, r13
    rax = v8390;

    // 0x180019cd1: imul rcx, rdi
    rcx = t61;

    // 0x180019cdf: xor r15, rcx
    r15 = t62;

    // 0x180019ce7: mov rbp, rax
    rbp = v8465;

    // 0x180019cea: mov ecx, r15d
    rcx = t63;

    // 0x180019cfa: imul rcx, rdi
    rcx = t64;

    // 0x180019d08: xor rdx, rcx
    rdx = t65;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8519;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8526;

    // 0x180019d11: add rbp, rax
    rbp = v8465;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8463;

    // 0x180019d23: cmova rbp, rdx
    rbp = t66;

    // 0x180019d31: imul rax, rdi
    rax = t67;

    // 0x180019d44: xor rcx, r9
    rcx = t68;

    // 0x180019d47: xor rcx, rax
    rcx = t69;

    // 0x180019d54: imul rax, rdi
    rax = t70;

    // 0x180019d5f: sub r8, rax
    r8 = t71;

    // 0x180019d62: mov rdx, rbp
    rdx = v8572;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t72;
    *(uint8_t*)0x7fff001fee4e = t73;
    *(uint8_t*)0x7fff001fee4d = t74;
    *(uint8_t*)0x7fff001fee4c = t75;
    *(uint8_t*)0x7fff001fee4b = t76;
    *(uint8_t*)0x7fff001fee4a = t77;
    *(uint8_t*)0x7fff001fee49 = t78;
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
    *(uint8_t*)0x7fff001fee7f = t79;
    *(uint8_t*)0x7fff001fee7e = t80;
    *(uint8_t*)0x7fff001fee7d = t81;
    *(uint8_t*)0x7fff001fee7c = t82;
    *(uint8_t*)0x7fff001fee7b = t83;
    *(uint8_t*)0x7fff001fee7a = t84;
    *(uint8_t*)0x7fff001fee79 = t85;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t86;
    *(uint8_t*)0x7fff001fee26 = t87;
    *(uint8_t*)0x7fff001fee25 = t88;
    *(uint8_t*)0x7fff001fee24 = t89;
    *(uint8_t*)0x7fff001fee23 = t90;
    *(uint8_t*)0x7fff001fee22 = t91;
    *(uint8_t*)0x7fff001fee21 = t92;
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
    *(uint8_t*)0x7fff001feebf = t93;
    *(uint8_t*)0x7fff001feebe = t94;
    *(uint8_t*)0x7fff001feebd = t95;
    *(uint8_t*)0x7fff001feebc = t96;
    *(uint8_t*)0x7fff001feebb = t97;
    *(uint8_t*)0x7fff001feeba = t98;
    *(uint8_t*)0x7fff001feeb9 = t99;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t100;
    *(uint8_t*)0x7fff001feec6 = t101;
    *(uint8_t*)0x7fff001feec5 = t102;
    *(uint8_t*)0x7fff001feec4 = t103;
    *(uint8_t*)0x7fff001feec3 = t104;
    *(uint8_t*)0x7fff001feec2 = t105;
    *(uint8_t*)0x7fff001feec1 = t106;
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
    *(uint8_t*)0x7fff001feee7 = t107;
    *(uint8_t*)0x7fff001feee6 = t108;
    *(uint8_t*)0x7fff001feee5 = t109;
    *(uint8_t*)0x7fff001feee4 = t110;
    *(uint8_t*)0x7fff001feee3 = t111;
    *(uint8_t*)0x7fff001feee2 = t112;
    *(uint8_t*)0x7fff001feee1 = t113;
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
    *(uint8_t*)0x7fff001feeff = t114;
    *(uint8_t*)0x7fff001feefe = t115;
    *(uint8_t*)0x7fff001feefd = t116;
    *(uint8_t*)0x7fff001feefc = t117;
    *(uint8_t*)0x7fff001feefb = t118;
    *(uint8_t*)0x7fff001feefa = t119;
    *(uint8_t*)0x7fff001feef9 = t120;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t121;
    *(uint8_t*)0x7fff001fef0e = t122;
    *(uint8_t*)0x7fff001fef0d = t123;
    *(uint8_t*)0x7fff001fef0c = t124;
    *(uint8_t*)0x7fff001fef0b = t125;
    *(uint8_t*)0x7fff001fef0a = t126;
    *(uint8_t*)0x7fff001fef09 = t127;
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
    *(uint8_t*)0x7fff001fef37 = t128;
    *(uint8_t*)0x7fff001fef36 = t129;
    *(uint8_t*)0x7fff001fef35 = t130;
    *(uint8_t*)0x7fff001fef34 = t131;
    *(uint8_t*)0x7fff001fef33 = t132;
    *(uint8_t*)0x7fff001fef32 = t133;
    *(uint8_t*)0x7fff001fef31 = t134;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t135;
    *(uint8_t*)0x7fff001fef66 = t136;
    *(uint8_t*)0x7fff001fef65 = t137;
    *(uint8_t*)0x7fff001fef64 = t138;
    *(uint8_t*)0x7fff001fef63 = t139;
    *(uint8_t*)0x7fff001fef62 = t140;
    *(uint8_t*)0x7fff001fef61 = t141;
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
    *(uint8_t*)0x7fff001fef7f = t142;
    *(uint8_t*)0x7fff001fef7e = t143;
    *(uint8_t*)0x7fff001fef7d = t144;
    *(uint8_t*)0x7fff001fef7c = t145;
    *(uint8_t*)0x7fff001fef7b = t146;
    *(uint8_t*)0x7fff001fef7a = t147;
    *(uint8_t*)0x7fff001fef79 = t148;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t149;
    *(uint8_t*)0x7fff001fefbe = t150;
    *(uint8_t*)0x7fff001fefbd = t151;
    *(uint8_t*)0x7fff001fefbc = t152;
    *(uint8_t*)0x7fff001fefbb = t153;
    *(uint8_t*)0x7fff001fefba = t154;
    *(uint8_t*)0x7fff001fefb9 = t155;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b25ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812e7b4a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812e7b5b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c9aab4: push rbp
    *(uint8_t*)0x7fff001fee37 = t149;
    *(uint8_t*)0x7fff001fee36 = t150;
    *(uint8_t*)0x7fff001fee35 = t151;
    *(uint8_t*)0x7fff001fee34 = t152;
    *(uint8_t*)0x7fff001fee33 = t153;
    *(uint8_t*)0x7fff001fee32 = t154;
    *(uint8_t*)0x7fff001fee31 = t155;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c9aac6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x1b;
    *(uint8_t*)0x7fff001fed7e = 0x98;
    *(uint8_t*)0x7fff001fed7d = 0x2;
    *(uint8_t*)0x7fff001fed7c = 0x73;
    *(uint8_t*)0x7fff001fed7b = 0xa0;
    *(uint8_t*)0x7fff001fed7a = 0x3d;
    *(uint8_t*)0x7fff001fed79 = 0x5;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x180c9aad2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t156;
    *(uint8_t*)0x7fff001fedfe = t157;
    *(uint8_t*)0x7fff001fedfd = t158;
    *(uint8_t*)0x7fff001fedfc = t159;
    *(uint8_t*)0x7fff001fedfb = t160;
    *(uint8_t*)0x7fff001fedfa = t161;
    *(uint8_t*)0x7fff001fedf9 = t162;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x180c9aadb: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t163;
    *(uint8_t*)0x7fff001fecce = t164;
    *(uint8_t*)0x7fff001feccd = t165;
    *(uint8_t*)0x7fff001feccc = t166;
    *(uint8_t*)0x7fff001feccb = t167;
    *(uint8_t*)0x7fff001fecca = t168;
    *(uint8_t*)0x7fff001fecc9 = t169;
    *(uint64_t*)0x7fff001fecc8 = v2820;

    // 0x180c9ab09: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5f355b2fbad32c8f;

    // 0x180c9ab1c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5f355b2fbad32c90;

    // 0x180c9ab47: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v2909;

    // 0x180c9ab5c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t170;
    *(uint8_t*)0x7fff001fecd6 = t171;
    *(uint8_t*)0x7fff001fecd5 = t172;
    *(uint8_t*)0x7fff001fecd4 = t173;
    *(uint8_t*)0x7fff001fecd3 = t174;
    *(uint8_t*)0x7fff001fecd2 = t175;
    *(uint8_t*)0x7fff001fecd1 = t176;
    *(uint64_t*)0x7fff001fecd0 = v2942;

    // 0x180c9ab6a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t177;
    *(uint8_t*)0x7fff001fecc6 = t178;
    *(uint8_t*)0x7fff001fecc5 = t179;
    *(uint8_t*)0x7fff001fecc4 = t180;
    *(uint8_t*)0x7fff001fecc3 = t181;
    *(uint8_t*)0x7fff001fecc2 = t182;
    *(uint8_t*)0x7fff001fecc1 = t183;
    *(uint64_t*)0x7fff001fecc0 = v2955;

    // 0x180c9ab78: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t184;
    *(uint8_t*)0x7fff001fecbe = t185;
    *(uint8_t*)0x7fff001fecbd = t186;
    *(uint8_t*)0x7fff001fecbc = t187;
    *(uint8_t*)0x7fff001fecbb = t188;
    *(uint8_t*)0x7fff001fecba = t189;
    *(uint8_t*)0x7fff001fecb9 = t190;
    *(uint64_t*)0x7fff001fecb8 = v2968;

    // 0x180c9ab86: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t191;
    *(uint8_t*)0x7fff001fecae = t192;
    *(uint8_t*)0x7fff001fecad = t193;
    *(uint8_t*)0x7fff001fecac = t194;
    *(uint8_t*)0x7fff001fecab = t195;
    *(uint8_t*)0x7fff001fecaa = t196;
    *(uint8_t*)0x7fff001feca9 = t197;
    *(uint64_t*)0x7fff001feca8 = v2981;

    // 0x180c9ab94: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t198;
    *(uint8_t*)0x7fff001fedbe = t199;
    *(uint8_t*)0x7fff001fedbd = t200;
    *(uint8_t*)0x7fff001fedbc = t201;
    *(uint8_t*)0x7fff001fedbb = t202;
    *(uint8_t*)0x7fff001fedba = t203;
    *(uint8_t*)0x7fff001fedb9 = t204;
    *(uint64_t*)0x7fff001fedb8 = v2994;

    // 0x180c9ab9f: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v3007;

    // 0x180c9abad: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t205;
    *(uint8_t*)0x7fff001fec96 = t206;
    *(uint8_t*)0x7fff001fec95 = t207;
    *(uint8_t*)0x7fff001fec94 = t208;
    *(uint8_t*)0x7fff001fec93 = t209;
    *(uint8_t*)0x7fff001fec92 = t210;
    *(uint8_t*)0x7fff001fec91 = t211;
    *(uint64_t*)0x7fff001fec90 = v3020;

    // 0x180c9abbb: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t212;
    *(uint8_t*)0x7fff001fecb6 = t213;
    *(uint8_t*)0x7fff001fecb5 = t214;
    *(uint8_t*)0x7fff001fecb4 = t215;
    *(uint8_t*)0x7fff001fecb3 = t216;
    *(uint8_t*)0x7fff001fecb2 = t217;
    *(uint8_t*)0x7fff001fecb1 = t218;
    *(uint64_t*)0x7fff001fecb0 = v3033;

    // 0x180c9abc9: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3046;

    // 0x180c9abd7: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3059;

    // 0x180c9abe5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3072;

    // 0x180c9abf0: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t219;
    *(uint8_t*)0x7fff001fed76 = t220;
    *(uint8_t*)0x7fff001fed75 = t221;
    *(uint8_t*)0x7fff001fed74 = t222;
    *(uint8_t*)0x7fff001fed73 = t223;
    *(uint8_t*)0x7fff001fed72 = t224;
    *(uint8_t*)0x7fff001fed71 = t225;
    *(uint64_t*)0x7fff001fed70 = v3085;

    // 0x180c9ac3e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3153;

    // 0x180c9ac6f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3207;

    // 0x180c9ac9d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3267;

    // 0x180c9accb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3327;

    // 0x180c9acf9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3387;

    // 0x180c9ad27: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3447;

    // 0x180c9ad58: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3509;

    // 0x180c9ad83: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2875;

    // 0x180c9ad96: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x3c52a2f3fa989395;

    // 0x180c9ad9d: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3591;

    // 0x180c9adb0: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x3c52a2f3fa989396;

    // 0x180c9adf0: cmp rax, r13
    *(bytes<0>*)<sym> = 0xf04232847d37c56e;

    // 0x180c9adf7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3697;

    // 0x180c9ae38: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3798;

    // 0x180c9ae56: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3824;

    // 0x180c9aecb: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3621;

    // 0x180c9aed9: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3977;

    // 0x180c9aef3: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2833;

    // 0x180c9af0d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x67;
    *(uint8_t*)0x7fff001fed86 = 0x5e;
    *(uint8_t*)0x7fff001fed85 = 0xbb;
    *(uint8_t*)0x7fff001fed84 = 0xa7;
    *(uint8_t*)0x7fff001fed83 = 0x5d;
    *(uint8_t*)0x7fff001fed82 = 0x8a;
    *(uint8_t*)0x7fff001fed81 = 0xfb;
    *(uint64_t*)0x7fff001fed80 = v4037;

    // 0x180c9af21: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x80;
    *(uint8_t*)0x7fff001fedf6 = 0x72;
    *(uint8_t*)0x7fff001fedf5 = 0x1d;
    *(uint8_t*)0x7fff001fedf4 = 0xab;
    *(uint8_t*)0x7fff001fedf3 = 0xce;
    *(uint8_t*)0x7fff001fedf2 = 0xb2;
    *(uint8_t*)0x7fff001fedf1 = 0x44;
    *(uint64_t*)0x7fff001fedf0 = v3942;

    // 0x180c9af25: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x9b;
    *(uint8_t*)0x7fff001fecde = 0xfa;
    *(uint8_t*)0x7fff001fecdd = 0x7e;
    *(uint8_t*)0x7fff001fecdc = 0x6f;
    *(uint8_t*)0x7fff001fecdb = 0x90;
    *(uint8_t*)0x7fff001fecda = 0x8d;
    *(uint8_t*)0x7fff001fecd9 = 0xd5;
    *(uint64_t*)0x7fff001fecd8 = v4060;

    // 0x180c9af58: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4149;

    // 0x180c9b04d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4425;

    // 0x180c9b099: cmp r13, rax
    *(bytes<0>*)<sym> = 0x14a997c11f908cc8;

    // 0x180c9b161: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4739;

    // 0x180c9b17c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x1b;
    *(uint8_t*)0x7fff001fed8e = 0x98;
    *(uint8_t*)0x7fff001fed8d = 0x2;
    *(uint8_t*)0x7fff001fed8c = 0x73;
    *(uint8_t*)0x7fff001fed8b = 0xa0;
    *(uint8_t*)0x7fff001fed8a = 0x3d;
    *(uint8_t*)0x7fff001fed89 = 0x5;
    *(uint64_t*)0x7fff001fed88 = v4769;

    // 0x180c9b189: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4788;

    // 0x180c9b1de: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc0899d629f8a4b51;

    // 0x180c9b1f3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4909;

    // 0x180c9b20c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4926;

    // 0x180c9b225: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4943;

    // 0x180c9b23e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4960;

    // 0x180c9b257: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4977;

    // 0x180c9b270: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4994;

    // 0x180c9b296: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5017;

    // 0x180c9b2cc: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x5b;
    *(uint8_t*)0x7fff001fedde = 0x51;
    *(uint8_t*)0x7fff001feddd = 0x3a;
    *(uint8_t*)0x7fff001feddc = 0x25;
    *(uint8_t*)0x7fff001feddb = 0x8e;
    *(uint8_t*)0x7fff001fedda = 0xfc;
    *(uint8_t*)0x7fff001fedd9 = 0x9c;
    *(uint64_t*)0x7fff001fedd8 = v5088;

    // 0x180c9b33f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5236;

    // 0x180c9b356: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x180c9b370: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5293;

    // 0x180c9b388: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3194f620988b356c;

    // 0x180c9b38f: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180c9b3ce: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x91b9f5a40894395e;

    // 0x180c9b3d8: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180c9b3eb: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5009;

    // 0x180c9b426: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe4041972a2749de5;

    // 0x180c9b42f: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180c9b461: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xd1;
    *(uint8_t*)0x7fff001fed06 = 0xf7;
    *(uint8_t*)0x7fff001fed05 = 0xdf;
    *(uint8_t*)0x7fff001fed04 = 0x3b;
    *(uint8_t*)0x7fff001fed03 = 0x7a;
    *(uint8_t*)0x7fff001fed02 = 0xa0;
    *(uint8_t*)0x7fff001fed01 = 0x8c;
    *(uint64_t*)0x7fff001fed00 = v5583;

    // 0x180c9b468: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x20;
    *(uint8_t*)0x7fff001fed6e = 0x1c;
    *(uint8_t*)0x7fff001fed6d = 0xa9;
    *(uint8_t*)0x7fff001fed6c = 0xcd;
    *(uint8_t*)0x7fff001fed6b = 0xa3;
    *(uint8_t*)0x7fff001fed6a = 0xb6;
    *(uint8_t*)0x7fff001fed69 = 0xa;
    *(uint64_t*)0x7fff001fed68 = v5291;

    // 0x180c9b473: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xb1;
    *(uint8_t*)0x7fff001fed66 = 0x2;
    *(uint8_t*)0x7fff001fed65 = 0xf6;
    *(uint8_t*)0x7fff001fed64 = 0xaf;
    *(uint8_t*)0x7fff001fed63 = 0x22;
    *(uint8_t*)0x7fff001fed62 = 0xa7;
    *(uint8_t*)0x7fff001fed61 = 0xd4;
    *(uint64_t*)0x7fff001fed60 = v5310;

    // 0x180c9b491: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5645;

    // 0x180c9b49d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb1;
    *(uint8_t*)0x7fff001fed5e = 0x2;
    *(uint8_t*)0x7fff001fed5d = 0xf6;
    *(uint8_t*)0x7fff001fed5c = 0xaf;
    *(uint8_t*)0x7fff001fed5b = 0x22;
    *(uint8_t*)0x7fff001fed5a = 0xa7;
    *(uint8_t*)0x7fff001fed59 = 0xd4;
    *(uint64_t*)0x7fff001fed58 = v5667;

    // 0x180c9b520: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5815;

    // 0x180c9b538: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8be5c485eefc9442;

    // 0x180c9b53f: mov dword ptr [rbp - 0x80], r11d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180c9b57c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf61495b6295e68fa;

    // 0x180c9b582: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180c9b5b9: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fec77 = 0xa8;
    *(uint8_t*)0x7fff001fec76 = 0xa6;
    *(uint8_t*)0x7fff001fec75 = 0x3b;
    *(uint8_t*)0x7fff001fec74 = 0xe8;
    *(uint8_t*)0x7fff001fec73 = 0x71;
    *(uint8_t*)0x7fff001fec72 = 0x39;
    *(uint8_t*)0x7fff001fec71 = 0x9e;
    *(uint64_t*)0x7fff001fec70 = v5983;

    // 0x180c9b5dc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x161a1f5b55cb466d;

    // 0x180c9b5e4: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180c9b621: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6100;

    // 0x180c9b682: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6219;

    // 0x180c9b68c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xfa;
    *(uint8_t*)0x7fff001fede6 = 0xd1;
    *(uint8_t*)0x7fff001fede5 = 0xf5;
    *(uint8_t*)0x7fff001fede4 = 0x4;
    *(uint8_t*)0x7fff001fede3 = 0xed;
    *(uint8_t*)0x7fff001fede2 = 0xa0;
    *(uint8_t*)0x7fff001fede1 = 0xbf;
    *(uint64_t*)0x7fff001fede0 = v6243;

    // 0x180c9b70b: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6392;

    // 0x180c9b719: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0xfa;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0xf5;
    *(uint8_t*)0x7fff001fee44 = 0x4;
    *(uint8_t*)0x7fff001fee43 = 0xed;
    *(uint8_t*)0x7fff001fee42 = 0xa0;
    *(uint8_t*)0x7fff001fee41 = 0xbf;
    *(uint64_t*)0x7fff001fee40 = v6251;

    // 0x180c9b71d: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
    *(uint64_t*)0x7fff001fee48 = v6414;

    // 0x180c9b751: mov qword ptr [r13 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t233;
    *(uint8_t*)0x7fff001fee7e = t234;
    *(uint8_t*)0x7fff001fee7d = t235;
    *(uint8_t*)0x7fff001fee7c = t236;
    *(uint8_t*)0x7fff001fee7b = t237;
    *(uint8_t*)0x7fff001fee7a = t238;
    *(uint8_t*)0x7fff001fee79 = t239;
    *(uint64_t*)0x7fff001fee78 = v6498;

    // 0x180c9b7fe: mov qword ptr [r13 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t240;
    *(uint8_t*)0x7fff001feebe = t241;
    *(uint8_t*)0x7fff001feebd = t242;
    *(uint8_t*)0x7fff001feebc = t243;
    *(uint8_t*)0x7fff001feebb = t244;
    *(uint8_t*)0x7fff001feeba = t245;
    *(uint8_t*)0x7fff001feeb9 = t246;
    *(uint64_t*)0x7fff001feeb8 = v6704;

    // 0x180c9b872: mov qword ptr [r13 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t247;
    *(uint8_t*)0x7fff001feec6 = t248;
    *(uint8_t*)0x7fff001feec5 = t249;
    *(uint8_t*)0x7fff001feec4 = t250;
    *(uint8_t*)0x7fff001feec3 = t251;
    *(uint8_t*)0x7fff001feec2 = t252;
    *(uint8_t*)0x7fff001feec1 = t253;
    *(uint64_t*)0x7fff001feec0 = v6847;

    // 0x180c9b89a: mov qword ptr [r13 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t254;
    *(uint8_t*)0x7fff001feefe = t255;
    *(uint8_t*)0x7fff001feefd = t256;
    *(uint8_t*)0x7fff001feefc = t257;
    *(uint8_t*)0x7fff001feefb = t258;
    *(uint8_t*)0x7fff001feefa = t259;
    *(uint8_t*)0x7fff001feef9 = t260;
    *(uint64_t*)0x7fff001feef8 = v6898;

    // 0x180c9b8b9: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t261;
    *(uint8_t*)0x7fff001fef0e = t262;
    *(uint8_t*)0x7fff001fef0d = t263;
    *(uint8_t*)0x7fff001fef0c = t264;
    *(uint8_t*)0x7fff001fef0b = t265;
    *(uint8_t*)0x7fff001fef0a = t266;
    *(uint8_t*)0x7fff001fef09 = t267;
    *(uint64_t*)0x7fff001fef08 = v6933;

    // 0x180c9b90e: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t268;
    *(uint8_t*)0x7fff001fef36 = t269;
    *(uint8_t*)0x7fff001fef35 = t270;
    *(uint8_t*)0x7fff001fef34 = t271;
    *(uint8_t*)0x7fff001fef33 = t272;
    *(uint8_t*)0x7fff001fef32 = t273;
    *(uint8_t*)0x7fff001fef31 = t274;
    *(uint64_t*)0x7fff001fef30 = v7044;

    // 0x180c9b92d: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7079;

    // 0x180c9b9a8: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7246;

    // 0x180c9b9c3: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t275;
    *(uint8_t*)0x7fff001fef7e = t276;
    *(uint8_t*)0x7fff001fef7d = t277;
    *(uint8_t*)0x7fff001fef7c = t278;
    *(uint8_t*)0x7fff001fef7b = t279;
    *(uint8_t*)0x7fff001fef7a = t280;
    *(uint8_t*)0x7fff001fef79 = t281;
    *(uint64_t*)0x7fff001fef78 = v7281;

    // 0x180c9ba4e: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7451;

    // 0x180c9ba55: mov qword ptr [r13 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v7459;

    // 0x180c9ba5c: mov eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t282;

    // 0x180c9bae7: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
    *(uint64_t*)0x7fff001fefb0 = v7660;

    // 0x180c9bb06: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t290;
    *(uint8_t*)0x7fff001fefbe = t291;
    *(uint8_t*)0x7fff001fefbd = t292;
    *(uint8_t*)0x7fff001fefbc = t293;
    *(uint8_t*)0x7fff001fefbb = t294;
    *(uint8_t*)0x7fff001fefba = t295;
    *(uint8_t*)0x7fff001fefb9 = t296;
    *(uint64_t*)0x7fff001fefb8 = v7695;

    // 0x180c9bb4d: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7774;

    // 0x180c9bb82: mov qword ptr [r13 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7826;

    // 0x180c9bbc8: mov qword ptr [r13 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7899;

    // 0x180c9bbe3: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7928;

    // 0x1803ed9f2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ed9f7;

    // 0x1803ed9ff: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1803eda04;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t297;
    *(uint8_t*)0x7fff001feff6 = t298;
    *(uint8_t*)0x7fff001feff5 = t299;
    *(uint8_t*)0x7fff001feff4 = t300;
    *(uint8_t*)0x7fff001feff3 = t301;
    *(uint8_t*)0x7fff001feff2 = t302;
    *(uint8_t*)0x7fff001feff1 = t303;
    *(uint64_t*)0x7fff001feff0 = v8179;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t304;
    *(uint8_t*)0x7fff001fefee = t305;
    *(uint8_t*)0x7fff001fefed = t306;
    *(uint8_t*)0x7fff001fefec = t307;
    *(uint8_t*)0x7fff001fefeb = t308;
    *(uint8_t*)0x7fff001fefea = t309;
    *(uint8_t*)0x7fff001fefe9 = t310;
    *(uint64_t*)0x7fff001fefe8 = v8183;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t311;
    *(uint8_t*)0x7fff001fefe6 = t312;
    *(uint8_t*)0x7fff001fefe5 = t313;
    *(uint8_t*)0x7fff001fefe4 = t314;
    *(uint8_t*)0x7fff001fefe3 = t315;
    *(uint8_t*)0x7fff001fefe2 = t316;
    *(uint8_t*)0x7fff001fefe1 = t317;
    *(uint64_t*)0x7fff001fefe0 = v8203;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8193;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8199;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t318;
    *(uint8_t*)0x7fff001fefce = t319;
    *(uint8_t*)0x7fff001fefcd = t320;
    *(uint8_t*)0x7fff001fefcc = t321;
    *(uint8_t*)0x7fff001fefcb = t322;
    *(uint8_t*)0x7fff001fefca = t323;
    *(uint8_t*)0x7fff001fefc9 = t324;
    *(uint64_t*)0x7fff001fefc8 = v8157;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t325;
    *(uint8_t*)0x7fff001fefc6 = t326;
    *(uint8_t*)0x7fff001fefc5 = t327;
    *(uint8_t*)0x7fff001fefc4 = t328;
    *(uint8_t*)0x7fff001fefc3 = t329;
    *(uint8_t*)0x7fff001fefc2 = t330;
    *(uint8_t*)0x7fff001fefc1 = t331;
    *(uint64_t*)0x7fff001fefc0 = v8213;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t332;
    *(uint8_t*)0x7fff001fefbe = t333;
    *(uint8_t*)0x7fff001fefbd = t334;
    *(uint8_t*)0x7fff001fefbc = t335;
    *(uint8_t*)0x7fff001fefbb = t336;
    *(uint8_t*)0x7fff001fefba = t337;
    *(uint8_t*)0x7fff001fefb9 = t338;
    *(uint64_t*)0x7fff001fefb8 = v8191;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8345;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8345;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t339;
    *(uint8_t*)0x7fff001fefb6 = t340;
    *(uint8_t*)0x7fff001fefb5 = t341;
    *(uint8_t*)0x7fff001fefb4 = t342;
    *(uint8_t*)0x7fff001fefb3 = t343;
    *(uint8_t*)0x7fff001fefb2 = t344;
    *(uint8_t*)0x7fff001fefb1 = t345;
    *(uint64_t*)0x7fff001fefb0 = v8339;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8444;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t346;
    *(uint8_t*)0x7fff001fef86 = t347;
    *(uint8_t*)0x7fff001fef85 = t348;
    *(uint8_t*)0x7fff001fef84 = t349;
    *(uint8_t*)0x7fff001fef83 = t350;
    *(uint8_t*)0x7fff001fef82 = t351;
    *(uint8_t*)0x7fff001fef81 = t352;
    *(uint64_t*)0x7fff001fef80 = v8341;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t353;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8463;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t354;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t355;
    *(uint8_t*)0x7fff001fefa6 = t356;
    *(uint8_t*)0x7fff001fefa5 = t357;
    *(uint8_t*)0x7fff001fefa4 = t358;
    *(uint8_t*)0x7fff001fefa3 = t359;
    *(uint8_t*)0x7fff001fefa2 = t360;
    *(uint8_t*)0x7fff001fefa1 = t361;
    *(uint64_t*)0x7fff001fefa0 = v8185;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;
```
