# Devirtualized pseudocode — chain bdll_1803ed751

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ed751` |
| seed | `0xfbbb7492203f44e1` |
| insns_emulated | `4000` |
| expected_insns | `1319` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4fc99ef1a99dcfb3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1285 |
| raw mem_writes | 6624 |
| stmts after lifting | 7909 |
| constant-only writes before fold | 6934 |
| constant-only writes after fold  | 6934 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 6200 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x605fef6331ca4b10
   rcx = 0x415a8340085fbdde
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0x4fc99ef1a99dcfb5
```

## CSE common sub-expressions

```
    t1 = -(v3338)
    t2 = (v3372 - v3322)
    t3 = (v3382 + v3374)
    t4 = (v3398 + v3390)
    t5 = (v3416 + v3374)
    t6 = (v3442 + v3425)
    t7 = (v3466 + v3458)
    t8 = (v3175 + v2996)
    t9 = (v3374 + v3531)
   t10 = (v3557 + v3549)
   t11 = (v3322 + v3340)
   t12 = (v5746 - v5739)
   t13 = (v5756 + v5748)
   t14 = (v5787 * v5789)
   t15 = (v5795 * v5789)
   t16 = (v5789 - v5801)
   t17 = (v5791 + v5821)
   t18 = (v5797 + v5837)
   t19 = (v5877 - v5801)
   t20 = (v6058 * v6060)
   t21 = (v6107 * v6109)
   t22 = zext<?>(v6126)
   t23 = (v6262 * v6264)
   t24 = (v6270 * v6264)
   t25 = (v6264 - v6109)
   t26 = (v6266 - v6288)
   t27 = (v6382 + v5779)
   t28 = (v5779 - v6288)
   t29 = (v6272 - v6288)
   t30 = concat(extract<63:8>(v6561), 0x1)
   t31 = (v6696 - v3804)
   t32 = (v6715 + v4158)
   t33 = (v6824 - v6826)
   t34 = (v6947 * v3108)
   t35 = (v6953 + v6111)
   t36 = concat(extract<63:8>(v9144), 0x1)
   t37 = concat(extract<63:8>(v9144), 0x0)
   t38 = extract<63:56>(v2059)
   t39 = extract<55:48>(v2059)
   t40 = extract<47:40>(v2059)
   t41 = extract<39:32>(v2059)
   t42 = extract<31:24>(v2059)
   t43 = extract<23:16>(v2059)
   t44 = extract<15:8>(v2059)
   t45 = extract<63:56>(v2050)
   t46 = extract<55:48>(v2050)
   t47 = extract<47:40>(v2050)
   t48 = extract<39:32>(v2050)
   t49 = extract<31:24>(v2050)
   t50 = extract<23:16>(v2050)
   t51 = extract<15:8>(v2050)
   t52 = extract<63:56>(v2056)
   t53 = extract<55:48>(v2056)
   t54 = extract<47:40>(v2056)
   t55 = extract<39:32>(v2056)
   t56 = extract<31:24>(v2056)
   t57 = extract<23:16>(v2056)
   t58 = extract<15:8>(v2056)
   t59 = extract<63:56>(v2048)
   t60 = extract<55:48>(v2048)
   t61 = extract<47:40>(v2048)
   t62 = extract<39:32>(v2048)
   t63 = extract<31:24>(v2048)
   t64 = extract<23:16>(v2048)
   t65 = extract<15:8>(v2048)
   t66 = extract<63:56>(v2049)
   t67 = extract<55:48>(v2049)
   t68 = extract<47:40>(v2049)
   t69 = extract<39:32>(v2049)
   t70 = extract<31:24>(v2049)
   t71 = extract<23:16>(v2049)
   t72 = extract<15:8>(v2049)
   t73 = extract<63:56>(v2055)
   t74 = extract<55:48>(v2055)
   t75 = extract<47:40>(v2055)
   t76 = extract<39:32>(v2055)
   t77 = extract<31:24>(v2055)
   t78 = extract<23:16>(v2055)
   t79 = extract<15:8>(v2055)
   t80 = extract<63:56>(v2054)
   t81 = extract<55:48>(v2054)
   t82 = extract<47:40>(v2054)
   t83 = extract<39:32>(v2054)
   t84 = extract<31:24>(v2054)
   t85 = extract<23:16>(v2054)
   t86 = extract<15:8>(v2054)
   t87 = extract<63:56>(v2051)
   t88 = extract<55:48>(v2051)
   t89 = extract<47:40>(v2051)
   t90 = extract<39:32>(v2051)
   t91 = extract<31:24>(v2051)
   t92 = extract<23:16>(v2051)
   t93 = extract<15:8>(v2051)
   t94 = extract<63:56>(v2247)
   t95 = extract<55:48>(v2247)
   t96 = extract<47:40>(v2247)
   t97 = extract<39:32>(v2247)
   t98 = extract<31:24>(v2247)
   t99 = extract<23:16>(v2247)
  t100 = extract<15:8>(v2247)
  t101 = extract<63:56>(v2058)
  t102 = extract<55:48>(v2058)
  t103 = extract<47:40>(v2058)
  t104 = extract<39:32>(v2058)
  t105 = extract<31:24>(v2058)
  t106 = extract<23:16>(v2058)
  t107 = extract<15:8>(v2058)
  t108 = extract<63:56>(v2053)
  t109 = extract<55:48>(v2053)
  t110 = extract<47:40>(v2053)
  t111 = extract<39:32>(v2053)
  t112 = extract<31:24>(v2053)
  t113 = extract<23:16>(v2053)
  t114 = extract<15:8>(v2053)
  t115 = extract<63:56>(v2057)
  t116 = extract<55:48>(v2057)
  t117 = extract<47:40>(v2057)
  t118 = extract<39:32>(v2057)
  t119 = extract<31:24>(v2057)
  t120 = extract<23:16>(v2057)
  t121 = extract<15:8>(v2057)
  t122 = extract<63:56>(v3017)
  t123 = extract<55:48>(v3017)
  t124 = extract<47:40>(v3017)
  t125 = extract<39:32>(v3017)
  t126 = extract<31:24>(v3017)
  t127 = extract<23:16>(v3017)
  t128 = extract<15:8>(v3017)
  t129 = extract<63:56>(v3030)
  t130 = extract<55:48>(v3030)
  t131 = extract<47:40>(v3030)
  t132 = extract<39:32>(v3030)
  t133 = extract<31:24>(v3030)
  t134 = extract<23:16>(v3030)
  t135 = extract<15:8>(v3030)
  t136 = extract<63:56>(v3056)
  t137 = extract<55:48>(v3056)
  t138 = extract<47:40>(v3056)
  t139 = extract<39:32>(v3056)
  t140 = extract<31:24>(v3056)
  t141 = extract<23:16>(v3056)
  t142 = extract<15:8>(v3056)
  t143 = extract<63:56>(v3069)
  t144 = extract<55:48>(v3069)
  t145 = extract<47:40>(v3069)
  t146 = extract<39:32>(v3069)
  t147 = extract<31:24>(v3069)
  t148 = extract<23:16>(v3069)
  t149 = extract<15:8>(v3069)
  t150 = extract<63:56>(v3095)
  t151 = extract<55:48>(v3095)
  t152 = extract<47:40>(v3095)
  t153 = extract<39:32>(v3095)
  t154 = extract<31:24>(v3095)
  t155 = extract<23:16>(v3095)
  t156 = extract<15:8>(v3095)
  t157 = extract<63:56>(v3108)
  t158 = extract<55:48>(v3108)
  t159 = extract<47:40>(v3108)
  t160 = extract<39:32>(v3108)
  t161 = extract<31:24>(v3108)
  t162 = extract<23:16>(v3108)
  t163 = extract<15:8>(v3108)
  t164 = extract<63:56>(v3136)
  t165 = extract<55:48>(v3136)
  t166 = extract<47:40>(v3136)
  t167 = extract<39:32>(v3136)
  t168 = extract<31:24>(v3136)
  t169 = extract<23:16>(v3136)
  t170 = extract<15:8>(v3136)
  t171 = extract<63:56>(v3134)
  t172 = extract<55:48>(v3134)
  t173 = extract<47:40>(v3134)
  t174 = extract<39:32>(v3134)
  t175 = extract<31:24>(v3134)
  t176 = extract<23:16>(v3134)
  t177 = extract<15:8>(v3134)
  t178 = extract<63:56>(v3353)
  t179 = extract<55:48>(v3353)
  t180 = extract<47:40>(v3353)
  t181 = extract<39:32>(v3353)
  t182 = extract<31:24>(v3353)
  t183 = extract<23:16>(v3353)
  t184 = extract<15:8>(v3353)
  t185 = extract<63:56>(v3476)
  t186 = extract<55:48>(v3476)
  t187 = extract<47:40>(v3476)
  t188 = extract<39:32>(v3476)
  t189 = extract<31:24>(v3476)
  t190 = extract<23:16>(v3476)
  t191 = extract<15:8>(v3476)
  t192 = extract<63:56>(v5758)
  t193 = extract<55:48>(v5758)
  t194 = extract<47:40>(v5758)
  t195 = extract<39:32>(v5758)
  t196 = extract<31:24>(v5758)
  t197 = extract<23:16>(v5758)
  t198 = extract<15:8>(v5758)
  t199 = extract<63:56>(v6039)
  t200 = extract<55:48>(v6039)
  t201 = extract<47:40>(v6039)
  t202 = extract<39:32>(v6039)
  t203 = extract<31:24>(v6039)
  t204 = extract<23:16>(v6039)
  t205 = extract<15:8>(v6039)
  t206 = extract<63:56>(v6111)
  t207 = extract<55:48>(v6111)
  t208 = extract<47:40>(v6111)
  t209 = extract<39:32>(v6111)
  t210 = extract<31:24>(v6111)
  t211 = extract<23:16>(v6111)
  t212 = extract<15:8>(v6111)
  t213 = extract<31:0>(v6111)
  t214 = extract<63:56>(v6386)
  t215 = extract<55:48>(v6386)
  t216 = extract<47:40>(v6386)
  t217 = extract<39:32>(v6386)
  t218 = extract<31:24>(v6386)
  t219 = extract<23:16>(v6386)
  t220 = extract<15:8>(v6386)
  t221 = extract<63:56>(v6561)
  t222 = extract<55:48>(v6561)
  t223 = extract<47:40>(v6561)
  t224 = extract<39:32>(v6561)
  t225 = extract<31:24>(v6561)
  t226 = extract<23:16>(v6561)
  t227 = extract<15:8>(v6561)
  t228 = extract<63:56>(v6719)
  t229 = extract<55:48>(v6719)
  t230 = extract<47:40>(v6719)
  t231 = extract<39:32>(v6719)
  t232 = extract<31:24>(v6719)
  t233 = extract<23:16>(v6719)
  t234 = extract<15:8>(v6719)
  t235 = extract<63:56>(v6842)
  t236 = extract<55:48>(v6842)
  t237 = extract<47:40>(v6842)
  t238 = extract<39:32>(v6842)
  t239 = extract<31:24>(v6842)
  t240 = extract<23:16>(v6842)
  t241 = extract<15:8>(v6842)
  t242 = extract<63:56>(v6957)
  t243 = extract<55:48>(v6957)
  t244 = extract<47:40>(v6957)
  t245 = extract<39:32>(v6957)
  t246 = extract<31:24>(v6957)
  t247 = extract<23:16>(v6957)
  t248 = extract<15:8>(v6957)
  t249 = extract<63:56>(v7024)
  t250 = extract<55:48>(v7024)
  t251 = extract<47:40>(v7024)
  t252 = extract<39:32>(v7024)
  t253 = extract<31:24>(v7024)
  t254 = extract<23:16>(v7024)
  t255 = extract<15:8>(v7024)
  t256 = extract<63:56>(v9001)
  t257 = extract<55:48>(v9001)
  t258 = extract<47:40>(v9001)
  t259 = extract<39:32>(v9001)
  t260 = extract<31:24>(v9001)
  t261 = extract<23:16>(v9001)
  t262 = extract<15:8>(v9001)
  t263 = extract<63:56>(v9014)
  t264 = extract<55:48>(v9014)
  t265 = extract<47:40>(v9014)
  t266 = extract<39:32>(v9014)
  t267 = extract<31:24>(v9014)
  t268 = extract<23:16>(v9014)
  t269 = extract<15:8>(v9014)
  t270 = extract<63:56>(v9040)
  t271 = extract<55:48>(v9040)
  t272 = extract<47:40>(v9040)
  t273 = extract<39:32>(v9040)
  t274 = extract<31:24>(v9040)
  t275 = extract<23:16>(v9040)
  t276 = extract<15:8>(v9040)
  t277 = extract<63:56>(v9066)
  t278 = extract<55:48>(v9066)
  t279 = extract<47:40>(v9066)
  t280 = extract<39:32>(v9066)
  t281 = extract<31:24>(v9066)
  t282 = extract<23:16>(v9066)
  t283 = extract<15:8>(v9066)
  t284 = extract<63:56>(v9105)
  t285 = extract<55:48>(v9105)
  t286 = extract<47:40>(v9105)
  t287 = extract<39:32>(v9105)
  t288 = extract<31:24>(v9105)
  t289 = extract<23:16>(v9105)
  t290 = extract<15:8>(v9105)
  t291 = extract<63:56>(v9131)
  t292 = extract<55:48>(v9131)
  t293 = extract<47:40>(v9131)
  t294 = extract<39:32>(v9131)
  t295 = extract<31:24>(v9131)
  t296 = extract<23:16>(v9131)
  t297 = extract<15:8>(v9131)
  t298 = extract<63:56>(v9144)
  t299 = extract<55:48>(v9144)
  t300 = extract<47:40>(v9144)
  t301 = extract<39:32>(v9144)
  t302 = extract<31:24>(v9144)
  t303 = extract<23:16>(v9144)
  t304 = extract<15:8>(v9144)
  t305 = extract<63:56>(v9635)
  t306 = extract<55:48>(v9635)
  t307 = extract<47:40>(v9635)
  t308 = extract<39:32>(v9635)
  t309 = extract<31:24>(v9635)
  t310 = extract<23:16>(v9635)
  t311 = extract<15:8>(v9635)
  t312 = extract<63:56>(v9639)
  t313 = extract<55:48>(v9639)
  t314 = extract<47:40>(v9639)
  t315 = extract<39:32>(v9639)
  t316 = extract<31:24>(v9639)
  t317 = extract<23:16>(v9639)
  t318 = extract<15:8>(v9639)
  t319 = extract<63:56>(v9659)
  t320 = extract<55:48>(v9659)
  t321 = extract<47:40>(v9659)
  t322 = extract<39:32>(v9659)
  t323 = extract<31:24>(v9659)
  t324 = extract<23:16>(v9659)
  t325 = extract<15:8>(v9659)
  t326 = extract<63:56>(v9655)
  t327 = extract<55:48>(v9655)
  t328 = extract<47:40>(v9655)
  t329 = extract<39:32>(v9655)
  t330 = extract<31:24>(v9655)
  t331 = extract<23:16>(v9655)
  t332 = extract<15:8>(v9655)
  t333 = extract<63:56>(v9613)
  t334 = extract<55:48>(v9613)
  t335 = extract<47:40>(v9613)
  t336 = extract<39:32>(v9613)
  t337 = extract<31:24>(v9613)
  t338 = extract<23:16>(v9613)
  t339 = extract<15:8>(v9613)
  t340 = extract<63:56>(v9669)
  t341 = extract<55:48>(v9669)
  t342 = extract<47:40>(v9669)
  t343 = extract<39:32>(v9669)
  t344 = extract<31:24>(v9669)
  t345 = extract<23:16>(v9669)
  t346 = extract<15:8>(v9669)
  t347 = extract<63:56>(v9647)
  t348 = extract<55:48>(v9647)
  t349 = extract<47:40>(v9647)
  t350 = extract<39:32>(v9647)
  t351 = extract<31:24>(v9647)
  t352 = extract<23:16>(v9647)
  t353 = extract<15:8>(v9647)
  t354 = extract<63:56>(v9795)
  t355 = extract<55:48>(v9795)
  t356 = extract<47:40>(v9795)
  t357 = extract<39:32>(v9795)
  t358 = extract<31:24>(v9795)
  t359 = extract<23:16>(v9795)
  t360 = extract<15:8>(v9795)
  t361 = extract<63:56>(v9797)
  t362 = extract<55:48>(v9797)
  t363 = extract<47:40>(v9797)
  t364 = extract<39:32>(v9797)
  t365 = extract<31:24>(v9797)
  t366 = extract<23:16>(v9797)
  t367 = extract<15:8>(v9797)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181724afb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18084b972: mov rbp, rsp
    rbp = v2770;

    // 0x18084b97c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x18084b984: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18084b9f7: or r9, rcx
    r9 = v2912;

    // 0x18084ba04: mov rcx, rdx
    rcx = v2934;

    // 0x18084ba17: imul r11, r9
    r11 = v2954;

    // 0x18084ba1b: mov rcx, rsi
    rcx = v2792;

    // 0x18084ba2e: mov r11, rcx
    r11 = v2966;

    // 0x18084ba31: mov r15, rcx
    r15 = v2966;

    // 0x18084ba45: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x18084ba50: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18084ba59: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18084ba62: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18084ba6e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18084ba77: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18084ba95: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18084baa4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18084babc: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x18084bac4: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x18084bad3: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18084baf1: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18084bb1b: mov r11, rdx
    r11 = v2934;

    // 0x18084bb2e: imul rbx, r9
    rbx = v3213;

    // 0x18084bb5a: mov r11, rdx
    r11 = v2934;

    // 0x18084bb6d: imul rbx, r9
    rbx = v3277;

    // 0x18084bba6: mov rsi, r14
    rsi = v3134;

    // 0x18084bba9: mov rdi, r14
    rdi = v3134;

    // 0x18084bbb0: neg rsi
    rsi = t1;

    // 0x18084bbb7: mov r14, rsi
    r14 = v3353;

    // 0x18084bbba: sub r14, r9
    r14 = t2;

    // 0x18084bbc0: add r11, r14
    r11 = t3;

    // 0x18084bbcd: add rbx, r11
    rbx = t4;

    // 0x18084bbd0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2882;

    // 0x18084bbf7: mov r10, r15
    r10 = v2988;

    // 0x18084bbfa: add r11, r14
    r11 = t5;

    // 0x18084bbfd: add r11, rsi
    r11 = t6;

    // 0x18084bc00: sub r11, rbx
    r11 = v3450;

    // 0x18084bc0d: add r15, r11
    r15 = t7;

    // 0x18084bc10: add rax, r13
    rax = t8;

    // 0x18084bc38: mov rsi, rax
    rsi = v3527;

    // 0x18084bc42: add r14, rax
    r14 = t9;

    // 0x18084bc45: sub r14, rbx
    r14 = v3533;

    // 0x18084bc48: sub r14, r15
    r14 = v3541;

    // 0x18084bc55: add rax, r14
    rax = t10;

    // 0x18084bc58: add r9, rdi
    r9 = t11;

    // 0x18084bc5b: add r9, rbx
    r9 = v3567;

    // 0x18084bc5e: add r9, r15
    r9 = v3575;

    // 0x18084bc65: mov r11, rsi
    r11 = v3529;

    // 0x18084bc6f: add r9, rax
    r9 = v3583;

    // 0x18084bc8d: mov r9, rdx
    r9 = v2934;

    // 0x18084bcae: add rdi, rbx
    rdi = v3664;

    // 0x18084bcf4: mov r9, rcx
    r9 = v3408;

    // 0x18084bcfa: add rax, rbx
    rax = v3754;

    // 0x18084bd1e: mov r10, rax
    r10 = v3792;

    // 0x18084bd2e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2822;

    // 0x18084bd32: or rdx, r11
    rdx = v3811;

    // 0x18084bd43: mov r8, rbx
    r8 = v3804;

    // 0x18084bd4a: imul rax, rdx
    rax = v3830;

    // 0x18084bd5f: mov r14, rsi
    r14 = v3618;

    // 0x18084bd62: xor r14, rdx
    r14 = v3866;

    // 0x18084bd69: mov rcx, r14
    rcx = v3877;

    // 0x18084bd70: mov rbx, r14
    rbx = v3877;

    // 0x18084bd84: mov rax, rsi
    rax = v3618;

    // 0x18084bd87: xor rax, r15
    rax = v3906;

    // 0x18084bd8e: mov rcx, rax
    rcx = v3917;

    // 0x18084bd95: mov r12, rax
    r12 = v3917;

    // 0x18084bdc7: mov r14, rsi
    r14 = v3618;

    // 0x18084bdca: xor r14, rax
    r14 = v3985;

    // 0x18084bdd1: mov rcx, r14
    rcx = v3996;

    // 0x18084bdd8: mov r15, r14
    r15 = v3996;

    // 0x18084be03: mov r15, rsi
    r15 = v3618;

    // 0x18084be0a: xor r15, rax
    r15 = v4052;

    // 0x18084be11: mov rcx, r15
    rcx = v4074;

    // 0x18084be18: mov r12, r15
    r12 = v4074;

    // 0x18084be5c: mov r8, qword ptr [rbp - 0x20]
    r8 = v2794;

    // 0x18084be89: xor rsi, rax
    rsi = v4219;

    // 0x18084be90: mov rcx, rsi
    rcx = v4228;

    // 0x18084be97: mov r12, rsi
    r12 = v4228;

    // 0x18084be9e: shr r12, cl
    r12 = v4243;

    // 0x18084bec3: mov rsi, rax
    rsi = v4289;

    // 0x18084bed7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3179;

    // 0x18084bede: mov rax, rdx
    rax = v4311;

    // 0x18084bee1: xor rax, r15
    rax = v4309;

    // 0x18084bee8: mov rcx, rax
    rcx = v4322;

    // 0x18084beef: mov rbx, rax
    rbx = v4322;

    // 0x18084bf06: mov r12, rdx
    r12 = v4311;

    // 0x18084bf09: xor r12, rax
    r12 = v4358;

    // 0x18084bf10: mov rcx, r12
    rcx = v4369;

    // 0x18084bf17: mov r14, r12
    r14 = v4369;

    // 0x18084bf39: mov r15, rdx
    r15 = v4311;

    // 0x18084bf3c: mov r10, rdx
    r10 = v4311;

    // 0x18084bf3f: xor r15, rax
    r15 = v4420;

    // 0x18084bf46: mov rcx, r15
    rcx = v4433;

    // 0x18084bf4d: mov r12, r15
    r12 = v4433;

    // 0x18084bf8d: mov r13, r8
    r13 = v4177;

    // 0x18084bfa4: sub r15, r11
    r15 = v4546;

    // 0x18084bfab: mov rax, rcx
    rax = v4464;

    // 0x18084bfbe: mov rax, r10
    rax = v4424;

    // 0x18084bfc1: xor rax, rbx
    rax = v4571;

    // 0x18084bfc8: mov rcx, rax
    rcx = v4582;

    // 0x18084bfcf: mov r12, rax
    r12 = v4582;

    // 0x18084bfd6: shr r12, cl
    r12 = v4597;

    // 0x18084bfe3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3691;

    // 0x18084c01a: mov rdi, rcx
    rdi = v4677;

    // 0x18084c02b: mov rdx, r10
    rdx = v4424;

    // 0x18084c02e: xor rdx, rax
    rdx = v4697;

    // 0x18084c035: mov rcx, rdx
    rcx = v4708;

    // 0x18084c03c: mov r8, rdx
    r8 = v4708;

    // 0x18084c050: add r15, r11
    r15 = v4520;

    // 0x18084c053: sub r8, r15
    r8 = v4748;

    // 0x18084c071: mov r9, qword ptr [rbp - 0x28]
    r9 = v3121;

    // 0x18084c075: mov rdi, r9
    rdi = v4787;

    // 0x18084c07f: mov rcx, rdi
    rcx = v4798;

    // 0x18084c086: mov rdx, rdi
    rdx = v4798;

    // 0x18084c090: add rsi, r15
    rsi = v4755;

    // 0x18084c0a4: mov r8, r9
    r8 = v4787;

    // 0x18084c0ae: mov rcx, r8
    rcx = v4857;

    // 0x18084c0b5: mov rax, r8
    rax = v4857;

    // 0x18084c0d6: mov rbx, rcx
    rbx = v4906;

    // 0x18084c0ea: mov rdi, r9
    rdi = v4787;

    // 0x18084c0ed: mov r11, r9
    r11 = v4787;

    // 0x18084c0f7: mov rcx, rdi
    rcx = v4939;

    // 0x18084c0fe: mov r8, rdi
    r8 = v4939;

    // 0x18084c129: mov rdx, qword ptr [rbp - 8]
    rdx = v2852;

    // 0x18084c139: sub r10, rsi
    r10 = v5017;

    // 0x18084c147: mov rcx, rbx
    rcx = v4913;

    // 0x18084c165: mov rcx, r9
    rcx = v5071;

    // 0x18084c16c: mov r14, r9
    r14 = v5071;

    // 0x18084c173: shr r14, cl
    r14 = v5086;

    // 0x18084c1a2: mov rdi, rdx
    rdi = v5144;

    // 0x18084c1b3: mov r9, r11
    r9 = v4930;

    // 0x18084c1bd: mov rcx, r9
    rcx = v5175;

    // 0x18084c1c4: mov r14, r9
    r14 = v5175;

    // 0x18084c1d8: sub r14, rsi
    r14 = v5215;

    // 0x18084c1db: sub r14, r10
    r14 = v5222;

    // 0x18084c1f5: mov rax, qword ptr [rbp - 0xc0]
    rax = v3149;

    // 0x18084c1fc: mov r8, rax
    r8 = v5250;

    // 0x18084c1ff: xor r8, r14
    r8 = v5248;

    // 0x18084c206: mov rcx, r8
    rcx = v5261;

    // 0x18084c20d: mov r9, r8
    r9 = v5261;

    // 0x18084c214: shr r9, cl
    r9 = v5276;

    // 0x18084c224: mov r12, rax
    r12 = v5250;

    // 0x18084c227: mov rbx, rax
    rbx = v5250;

    // 0x18084c22a: xor r12, r8
    r12 = v5297;

    // 0x18084c231: mov rcx, r12
    rcx = v5310;

    // 0x18084c238: mov r15, r12
    r15 = v5310;

    // 0x18084c25a: mov r14, rax
    r14 = v5250;

    // 0x18084c25d: xor r14, r8
    r14 = v5361;

    // 0x18084c264: mov rcx, r14
    rcx = v5372;

    // 0x18084c26b: mov r12, r14
    r12 = v5372;

    // 0x18084c2a0: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3529;

    // 0x18084c2ae: add r14, rsi
    r14 = v4827;

    // 0x18084c2bb: sub r15, r14
    r15 = v5462;

    // 0x18084c2e1: mov rax, rbx
    rax = v5301;

    // 0x18084c2e4: xor rax, r11
    rax = v5505;

    // 0x18084c2eb: mov rcx, rax
    rcx = v5516;

    // 0x18084c2f2: mov r12, rax
    r12 = v5516;

    // 0x18084c321: mov r12, rcx
    r12 = v5579;

    // 0x18084c32e: mov r8, rbx
    r8 = v5301;

    // 0x18084c331: xor r8, rax
    r8 = v5588;

    // 0x18084c338: mov rcx, r8
    rcx = v5599;

    // 0x18084c33f: mov r11, r8
    r11 = v5599;

    // 0x18084c353: sub r11, rsi
    r11 = v5639;

    // 0x18084c356: sub r11, r10
    r11 = v5646;

    // 0x18084c359: sub r11, rdx
    r11 = v5654;

    // 0x18084c35c: sub r11, r15
    r11 = v5662;

    // 0x18084c36c: add r14, qword ptr [rbp - 0x110]
    r14 = v3004;

    // 0x18084c373: add r14, r15
    r14 = v5688;

    // 0x18084c387: add rcx, rax
    rcx = v5706;

    // 0x18084c39e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3017;

    // 0x18084c3a2: sub rcx, rax
    rcx = t12;

    // 0x18084c3af: add rdx, rcx
    rdx = t13;

    // 0x18084c3cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3030;

    // 0x18084c3d1: imul rax, rcx
    rax = t14;

    // 0x18084c3df: imul rdx, rcx
    rdx = t15;

    // 0x18084c3e3: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3134;

    // 0x18084c3e7: sub rcx, rbx
    rcx = t16;

    // 0x18084c3ea: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4289;

    // 0x18084c3f1: mov r9, rdi
    r9 = v5811;

    // 0x18084c3f8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3353;

    // 0x18084c3fc: sub rsi, r9
    rsi = v5819;

    // 0x18084c3ff: add rax, rsi
    rax = t17;

    // 0x18084c402: mov r8, rsi
    r8 = v5821;

    // 0x18084c405: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4528;

    // 0x18084c410: sub rcx, r9
    rcx = v5803;

    // 0x18084c413: sub rcx, rax
    rcx = v5845;

    // 0x18084c416: add rdx, r8
    rdx = t18;

    // 0x18084c419: mov rsi, rcx
    rsi = v5853;

    // 0x18084c41c: mov r14, qword ptr [rbp - 0x18]
    r14 = v4677;

    // 0x18084c424: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4158;

    // 0x18084c42b: sub r8, rbx
    r8 = t19;

    // 0x18084c42e: sub r8, rax
    r8 = v5879;

    // 0x18084c431: sub r8, r9
    r8 = v5887;

    // 0x18084c434: sub r8, rsi
    r8 = v5895;

    // 0x18084c437: mov r15, qword ptr [rbp - 0x38]
    r15 = v5027;

    // 0x18084c43f: sub rdx, rax
    rdx = v5861;

    // 0x18084c442: sub rdx, rsi
    rdx = v5917;

    // 0x18084c445: add rsi, r8
    rsi = v5913;

    // 0x18084c448: sub rdx, r8
    rdx = v5925;

    // 0x18084c44b: add r9, rbx
    r9 = v5801;

    // 0x18084c44e: add r9, rax
    r9 = v5949;

    // 0x18084c451: sub rcx, rsi
    rcx = v5853;

    // 0x18084c454: add r9, rsi
    r9 = v5957;

    // 0x18084c457: mov rax, rcx
    rax = v5965;

    // 0x18084c45a: mov r13, qword ptr [rbp - 8]
    r13 = v5144;

    // 0x18084c462: sub rdx, rax
    rdx = v5941;

    // 0x18084c465: sub rcx, rax
    rcx = v5965;

    // 0x18084c468: add r9, rax
    r9 = v5973;

    // 0x18084c46b: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5472;

    // 0x18084c476: sub rcx, rdx
    rcx = v5997;

    // 0x18084c479: add r9, rdx
    r9 = v6005;

    // 0x18084c480: add r9, rcx
    r9 = v6027;

    // 0x18084c491: mov rax, qword ptr [rbp - 0x80]
    rax = v3056;

    // 0x18084c495: imul rdx, rax
    rdx = t20;

    // 0x18084c499: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3618;

    // 0x18084c49d: sub rax, rcx
    rax = v6060;

    // 0x18084c4a0: mov r8, r14
    r8 = v5871;

    // 0x18084c4a3: or r8, r10
    r8 = v5839;

    // 0x18084c4ad: or r8, rdi
    r8 = v5811;

    // 0x18084c4be: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3108;

    // 0x18084c4c2: imul r9, rsi
    r9 = t21;

    // 0x18084c4cd: mov r10d, r9d
    r10 = t22;

    // 0x18084c4d4: sub r10, r9
    r10 = v6127;

    // 0x18084c4db: add r8, r10
    r8 = v6139;

    // 0x18084c4de: sub rax, r8
    rax = v6068;

    // 0x18084c4e1: sub rdx, r9
    rdx = v6062;

    // 0x18084c4e4: sub rdx, r10
    rdx = v6159;

    // 0x18084c4e7: add r10, r9
    r10 = v6129;

    // 0x18084c4ea: mov r8, rax
    r8 = v6151;

    // 0x18084c4f1: mov rcx, r13
    rcx = v5983;

    // 0x18084c4f4: sub rdx, r8
    rdx = v6167;

    // 0x18084c4f7: sub rax, r8
    rax = v6151;

    // 0x18084c4fa: add r10, r8
    r10 = v6185;

    // 0x18084c4fd: mov r8, rbx
    r8 = v6013;

    // 0x18084c504: sub rax, rdx
    rax = v6199;

    // 0x18084c507: add r10, rdx
    r10 = v6217;

    // 0x18084c50a: mov r13, r12
    r13 = v5586;

    // 0x18084c511: add r10, rax
    r10 = v6239;

    // 0x18084c522: mov r10, qword ptr [rbp - 0x88]
    r10 = v3069;

    // 0x18084c529: imul r9, r10
    r9 = t23;

    // 0x18084c537: imul r15, r10
    r15 = t24;

    // 0x18084c53b: sub r10, rsi
    r10 = t25;

    // 0x18084c542: lea r12, [rsi + rdi]
    r12 = v6109;

    // 0x18084c546: sub r9, r12
    r9 = t26;

    // 0x18084c551: add rdi, r9
    rdi = v6298;

    // 0x18084c554: mov rbx, r9
    rbx = v6298;

    // 0x18084c557: sub r10, rdi
    r10 = v6276;

    // 0x18084c55a: mov rax, qword ptr [rbp - 0x20]
    rax = v2794;

    // 0x18084c566: mov rax, rdx
    rax = v6326;

    // 0x18084c569: or rax, qword ptr [rbp - 0x10]
    rax = v2822;

    // 0x18084c56d: mov r9, r13
    r9 = v6237;

    // 0x18084c577: or r9, r8
    r9 = v6215;

    // 0x18084c57a: mov rsi, r8
    rsi = v6215;

    // 0x18084c57d: mov r14, rax
    r14 = v6335;

    // 0x18084c580: or r14, rcx
    r14 = v6364;

    // 0x18084c583: or r14, r9
    r14 = v6366;

    // 0x18084c586: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5758;

    // 0x18084c58a: imul rdi, r14
    rdi = v6380;

    // 0x18084c58e: add rdi, r11
    rdi = t27;

    // 0x18084c595: mov r8, r10
    r8 = v6312;

    // 0x18084c59d: sub r11, r12
    r11 = t28;

    // 0x18084c5a0: sub r11, rbx
    r11 = v6411;

    // 0x18084c5a3: sub r11, r8
    r11 = v6419;

    // 0x18084c5a6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5027;

    // 0x18084c5ae: sub r15, r12
    r15 = t29;

    // 0x18084c5b1: sub r15, rbx
    r15 = v6441;

    // 0x18084c5b4: sub r15, r8
    r15 = v6449;

    // 0x18084c5b7: add r8, r11
    r8 = v6437;

    // 0x18084c5ba: sub r15, r11
    r15 = v6457;

    // 0x18084c5bd: add rbx, r12
    rbx = v6288;

    // 0x18084c5c0: sub r10, r8
    r10 = v6312;

    // 0x18084c5c3: add rbx, r8
    rbx = v6481;

    // 0x18084c5c6: mov r8, r10
    r8 = v6489;

    // 0x18084c5c9: mov rdi, qword ptr [rbp - 8]
    rdi = v5144;

    // 0x18084c5d1: sub r15, r8
    r15 = v6473;

    // 0x18084c5d4: sub r10, r8
    r10 = v6489;

    // 0x18084c5d7: add rbx, r8
    rbx = v6497;

    // 0x18084c5de: sub r10, r15
    r10 = v6521;

    // 0x18084c5e1: add rbx, r15
    rbx = v6529;

    // 0x18084c5e8: add rbx, r10
    rbx = v6549;

    // 0x18084c5f2: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4653;

    // 0x18084c600: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3082;

    // 0x18084c607: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3243;

    // 0x18084c60e: sub r10, r11
    r10 = v6589;

    // 0x18084c611: or rcx, rdi
    rcx = v6507;

    // 0x18084c614: or rcx, r9
    rcx = v6355;

    // 0x18084c617: mov r15, rcx
    r15 = v6608;

    // 0x18084c61a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2912;

    // 0x18084c621: or rdx, r8
    rdx = v6617;

    // 0x18084c628: setne bl
    rbx = t30;

    // 0x18084c636: or rcx, r15
    rcx = v6646;

    // 0x18084c640: mov rsi, r10
    rsi = v6593;

    // 0x18084c647: add rsi, r11
    rsi = v6591;

    // 0x18084c651: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3476;

    // 0x18084c658: sub rsi, qword ptr [rbp - 0x70]
    rsi = t31;

    // 0x18084c65c: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5120;

    // 0x18084c66a: imul rsi, r14
    rsi = v6698;

    // 0x18084c66e: add rsi, qword ptr [rbp - 0xb8]
    rsi = t32;

    // 0x18084c686: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2822;

    // 0x18084c693: or rax, r9
    rax = v6758;

    // 0x18084c6ab: imul rcx, rax
    rcx = v6781;

    // 0x18084c6b7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3134;

    // 0x18084c6bb: mov r8, qword ptr [rbp - 0x40]
    r8 = v3618;

    // 0x18084c6bf: sub rcx, r8
    rcx = v6808;

    // 0x18084c6c2: imul rcx, r14
    rcx = v6812;

    // 0x18084c6c6: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3095;

    // 0x18084c6cd: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4130;

    // 0x18084c6d4: sub r9, rsi
    r9 = t33;

    // 0x18084c6d7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4289;

    // 0x18084c6e2: add rcx, r8
    rcx = v6820;

    // 0x18084c6ec: sub r8, rdi
    r8 = v6861;

    // 0x18084c6f7: sub r9, rdi
    r9 = v6828;

    // 0x18084c6fa: add rsi, rdi
    rsi = v6826;

    // 0x18084c6fd: add rsi, r8
    rsi = v6889;

    // 0x18084c700: sub r9, r8
    r9 = v6881;

    // 0x18084c70b: add r9, rsi
    r9 = v6897;

    // 0x18084c71f: imul rcx, qword ptr [rbp - 0x48]
    rcx = t34;

    // 0x18084c724: imul rcx, rax
    rcx = v6949;

    // 0x18084c728: add rcx, qword ptr [rbp - 0x128]
    rcx = t35;

    // 0x18084c733: or rdx, r15
    rdx = v6619;

    // 0x18084c736: or rdx, qword ptr [rbp - 0x18]
    rdx = v6976;

    // 0x18084c744: imul rax, rdx
    rax = v6990;

    // 0x18084c755: mov rsi, rcx
    rsi = v6998;

    // 0x18084c762: imul rax, rdx
    rax = v7008;

    // 0x18084c773: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v3136;

    // 0x18084c789: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2794;

    // 0x18084c79d: mov rax, qword ptr [rbp - 0x28]
    rax = v3121;

    // 0x18084c7a1: imul rsi, rax
    rsi = v7060;

    // 0x18084c7bc: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3149;

    // 0x18084c7cf: mov rax, rdi
    rax = v7098;

    // 0x18084c7d2: mov r14, rdi
    r14 = v7098;

    // 0x18084c7de: mov r8, rdx
    r8 = v7077;

    // 0x18084c802: mov rsi, r14
    rsi = v7120;

    // 0x18084c854: mov r8, r14
    r8 = v7120;

    // 0x18084c857: xor r8, rdi
    r8 = v7308;

    // 0x18084c85e: mov rcx, r8
    rcx = v7319;

    // 0x18084c865: mov rdx, r8
    rdx = v7319;

    // 0x18084c87c: mov r10, r14
    r10 = v7120;

    // 0x18084c87f: xor r10, r9
    r10 = v7355;

    // 0x18084c886: mov rcx, r10
    rcx = v7366;

    // 0x18084c88d: mov r8, r10
    r8 = v7366;

    // 0x18084c8af: mov r9, r14
    r9 = v7120;

    // 0x18084c8b2: xor r9, rdi
    r9 = v7417;

    // 0x18084c8b9: mov rcx, r9
    rcx = v7428;

    // 0x18084c8c0: mov r10, r9
    r10 = v7428;

    // 0x18084c8fb: mov r9, r14
    r9 = v7120;

    // 0x18084c8fe: xor r9, rdi
    r9 = v7500;

    // 0x18084c905: mov rcx, r9
    rcx = v7511;

    // 0x18084c90c: mov r10, r9
    r10 = v7511;

    // 0x18084c997: mov rax, r14
    rax = v7120;

    // 0x18084c9d4: mov r14, r8
    r14 = v7907;

    // 0x18084c9db: mov r15, r11
    r15 = v7301;

    // 0x18084ca8d: mov r12, qword ptr [rbp - 0x60]
    r12 = v7907;

    // 0x18084caae: mov r11, qword ptr [rbp - 0x108]
    r11 = v3179;

    // 0x18084cab5: mov rax, r11
    rax = v8286;

    // 0x18084cabf: mov rax, r11
    rax = v8286;

    // 0x18084caca: mov rcx, r11
    rcx = v8286;

    // 0x18084cb23: mov r12, qword ptr [rbp - 0x160]
    r12 = v3762;

    // 0x18084cb2a: mov r13, qword ptr [rbp - 0x100]
    r13 = v4130;

    // 0x18084cb6c: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3851;

    // 0x18084cb7a: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4158;

    // 0x18084cbcb: mov r15, r11
    r15 = v8690;

    // 0x18084cbd8: mov r9, rdx
    r9 = v8662;

    // 0x18084cbe2: mov rcx, r9
    rcx = v8726;

    // 0x18084cbe9: mov rdi, r9
    rdi = v8726;

    // 0x18084cc06: mov r9, rdx
    r9 = v8662;

    // 0x18084cc10: mov rcx, r9
    rcx = v8784;

    // 0x18084cc17: mov r10, r9
    r10 = v8784;

    // 0x18084cc42: mov r10, rdx
    r10 = v8662;

    // 0x18084cc4c: mov rcx, r10
    rcx = v8851;

    // 0x18084cc53: mov r11, r10
    r11 = v8851;

    // 0x18084cc85: mov rcx, rdx
    rcx = v8916;

    // 0x18084cc8c: mov r11, rdx
    r11 = v8916;

    // 0x18084ccb3: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x18084ccba: mov r11, qword ptr [rbp - 0x98]
    r11 = v5718;

    // 0x18084ccc5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6386;

    // 0x18084ccce: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6039;

    // 0x18084ccd7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6243;

    // 0x18084cce0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6561;

    // 0x18084ccef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6677;

    // 0x18084ccfe: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6719;

    // 0x18084cd0d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6789;

    // 0x18084cd19: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6928;

    // 0x18084cd28: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6957;

    // 0x18084cd34: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7062;

    // 0x18084cd43: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6842;

    // 0x18084cd4f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7024;

    // 0x18084cd5d: setne cl
    rcx = t36;

    // 0x18084cd60: and cl, al
    rcx = t37;

    // 0x18084cd72: imul rax, qword ptr [rbp - 0x20]
    rax = v8290;

    // 0x18084cd89: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3149;

    // 0x18084cd90: sub rsi, rcx
    rsi = v8279;

    // 0x18084cd96: sub rdx, rcx
    rdx = v9206;

    // 0x18084cd99: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4528;

    // 0x18084cda4: sub rsi, rdx
    rsi = v9220;

    // 0x18084cda7: mov r8, qword ptr [rbp - 0x18]
    r8 = v4677;

    // 0x18084cdaf: add rsi, rdx
    rsi = v9238;

    // 0x18084cdb2: add rcx, rsi
    rcx = v9256;

    // 0x18084cdbd: add rsi, rcx
    rsi = v9264;

    // 0x18084cdc8: mov rax, qword ptr [rbp - 0x180]
    rax = v3162;

    // 0x18084cdcf: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3307;

    // 0x18084cdd6: sub rax, rcx
    rax = v9303;

    // 0x18084cde1: add rax, rcx
    rax = v9305;

    // 0x18084ce07: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5472;

    // 0x18084ce12: add rax, rcx
    rax = v9340;

    // 0x18084ce27: mov rax, qword ptr [rbp - 0xd0]
    rax = v4289;

    // 0x18084ce32: add rcx, qword ptr [rbp - 0x188]
    rcx = v3043;

    // 0x18084ce51: add rax, rdx
    rax = v9397;

    // 0x18084ce58: sub rdx, rax
    rdx = v9393;

    // 0x18084ce65: add rsi, rdx
    rsi = v9419;

    // 0x18084ce6c: sub rdx, rsi
    rdx = v9411;

    // 0x18084ce79: add rdi, rdx
    rdi = v9441;

    // 0x18084ce81: sub rdx, rdi
    rdx = v9433;

    // 0x18084ce8e: add r8, rdx
    r8 = v9463;

    // 0x18084ce96: sub rdx, r8
    rdx = v9455;

    // 0x18084cea3: add r9, rdx
    r9 = v9485;

    // 0x18084ceaa: sub rdx, r9
    rdx = v9477;

    // 0x18084ceb7: add r10, rdx
    r10 = v9507;

    // 0x18084cec2: add rax, rcx
    rax = v9383;

    // 0x18084cec5: add rax, rsi
    rax = v9521;

    // 0x18084cec8: add rax, rdi
    rax = v9529;

    // 0x18084cecb: add rax, r8
    rax = v9537;

    // 0x18084cece: add rax, r9
    rax = v9545;

    // 0x18084ced1: add rax, r10
    rax = v9553;

    // 0x18084ceeb: pop rbp
    rbp = v2057;

    // 0x1803eb149: mov rsp, r12
    rsp = v8986;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9001;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9014;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9027;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9040;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9053;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9066;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9092;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9105;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9118;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9131;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9144;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9284;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9319;

    // 0x180019c50: mov r15, r8
    r15 = v9619;

    // 0x180019c53: mov rbp, rdx
    rbp = v9629;

    // 0x180019c56: mov rsi, rcx
    rsi = v9627;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4613;

    // 0x180019c6b: mov rdi, r9
    rdi = v9641;

    // 0x180019c72: mov r8, rdi
    r8 = v9807;

    // 0x180019c79: mov rcx, rdi
    rcx = v9807;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v9846;

    // 0x180019c97: sub rcx, r12
    rcx = v9848;

    // 0x180019caa: xor rdi, r9
    rdi = 0x9dcf9c030bd18c65;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v9844;

    // 0x180019cb8: sub rcx, r13
    rcx = v9898;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v9801;

    // 0x180019cc4: sub rax, r13
    rax = v9846;

    // 0x180019cdf: xor r15, rcx
    r15 = 0x58f35a1e4aa01661;

    // 0x180019ce7: mov rbp, rax
    rbp = v9921;

    // 0x180019d0b: mov rcx, rdx
    rcx = v9974;

    // 0x180019d0e: xor rcx, rbp
    rcx = v9981;

    // 0x180019d11: add rbp, rax
    rbp = v9921;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v9919;

    // 0x180019d23: cmova rbp, rdx
    rbp = v10017;

    // 0x180019d47: xor rcx, rax
    rcx = 0x415a8340085fbdde;

    // 0x180019d54: imul rax, rdi
    rax = 0x605fef6331ca4b10;

    // 0x180019d5f: sub r8, rax
    r8 = 0x4fc99ef1a99dbbcb;

    // 0x180019d62: mov rdx, rbp
    rdx = v10027;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t38;
    *(uint8_t*)0x7fff001fee4e = t39;
    *(uint8_t*)0x7fff001fee4d = t40;
    *(uint8_t*)0x7fff001fee4c = t41;
    *(uint8_t*)0x7fff001fee4b = t42;
    *(uint8_t*)0x7fff001fee4a = t43;
    *(uint8_t*)0x7fff001fee49 = t44;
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
    *(uint8_t*)0x7fff001fee7f = t45;
    *(uint8_t*)0x7fff001fee7e = t46;
    *(uint8_t*)0x7fff001fee7d = t47;
    *(uint8_t*)0x7fff001fee7c = t48;
    *(uint8_t*)0x7fff001fee7b = t49;
    *(uint8_t*)0x7fff001fee7a = t50;
    *(uint8_t*)0x7fff001fee79 = t51;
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
    *(uint8_t*)0x7fff001fee27 = t52;
    *(uint8_t*)0x7fff001fee26 = t53;
    *(uint8_t*)0x7fff001fee25 = t54;
    *(uint8_t*)0x7fff001fee24 = t55;
    *(uint8_t*)0x7fff001fee23 = t56;
    *(uint8_t*)0x7fff001fee22 = t57;
    *(uint8_t*)0x7fff001fee21 = t58;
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
    *(uint8_t*)0x7fff001feebf = t59;
    *(uint8_t*)0x7fff001feebe = t60;
    *(uint8_t*)0x7fff001feebd = t61;
    *(uint8_t*)0x7fff001feebc = t62;
    *(uint8_t*)0x7fff001feebb = t63;
    *(uint8_t*)0x7fff001feeba = t64;
    *(uint8_t*)0x7fff001feeb9 = t65;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t66;
    *(uint8_t*)0x7fff001feec6 = t67;
    *(uint8_t*)0x7fff001feec5 = t68;
    *(uint8_t*)0x7fff001feec4 = t69;
    *(uint8_t*)0x7fff001feec3 = t70;
    *(uint8_t*)0x7fff001feec2 = t71;
    *(uint8_t*)0x7fff001feec1 = t72;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t73;
    *(uint8_t*)0x7fff001feee6 = t74;
    *(uint8_t*)0x7fff001feee5 = t75;
    *(uint8_t*)0x7fff001feee4 = t76;
    *(uint8_t*)0x7fff001feee3 = t77;
    *(uint8_t*)0x7fff001feee2 = t78;
    *(uint8_t*)0x7fff001feee1 = t79;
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
    *(uint8_t*)0x7fff001feeff = t80;
    *(uint8_t*)0x7fff001feefe = t81;
    *(uint8_t*)0x7fff001feefd = t82;
    *(uint8_t*)0x7fff001feefc = t83;
    *(uint8_t*)0x7fff001feefb = t84;
    *(uint8_t*)0x7fff001feefa = t85;
    *(uint8_t*)0x7fff001feef9 = t86;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t87;
    *(uint8_t*)0x7fff001fef0e = t88;
    *(uint8_t*)0x7fff001fef0d = t89;
    *(uint8_t*)0x7fff001fef0c = t90;
    *(uint8_t*)0x7fff001fef0b = t91;
    *(uint8_t*)0x7fff001fef0a = t92;
    *(uint8_t*)0x7fff001fef09 = t93;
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
    *(uint8_t*)0x7fff001fef37 = t94;
    *(uint8_t*)0x7fff001fef36 = t95;
    *(uint8_t*)0x7fff001fef35 = t96;
    *(uint8_t*)0x7fff001fef34 = t97;
    *(uint8_t*)0x7fff001fef33 = t98;
    *(uint8_t*)0x7fff001fef32 = t99;
    *(uint8_t*)0x7fff001fef31 = t100;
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
    *(uint8_t*)0x7fff001fef67 = t101;
    *(uint8_t*)0x7fff001fef66 = t102;
    *(uint8_t*)0x7fff001fef65 = t103;
    *(uint8_t*)0x7fff001fef64 = t104;
    *(uint8_t*)0x7fff001fef63 = t105;
    *(uint8_t*)0x7fff001fef62 = t106;
    *(uint8_t*)0x7fff001fef61 = t107;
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
    *(uint8_t*)0x7fff001fef7f = t108;
    *(uint8_t*)0x7fff001fef7e = t109;
    *(uint8_t*)0x7fff001fef7d = t110;
    *(uint8_t*)0x7fff001fef7c = t111;
    *(uint8_t*)0x7fff001fef7b = t112;
    *(uint8_t*)0x7fff001fef7a = t113;
    *(uint8_t*)0x7fff001fef79 = t114;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t115;
    *(uint8_t*)0x7fff001fefbe = t116;
    *(uint8_t*)0x7fff001fefbd = t117;
    *(uint8_t*)0x7fff001fefbc = t118;
    *(uint8_t*)0x7fff001fefbb = t119;
    *(uint8_t*)0x7fff001fefba = t120;
    *(uint8_t*)0x7fff001fefb9 = t121;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ed768: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181724b0c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181724b1d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18084b971: push rbp
    *(uint8_t*)0x7fff001fee37 = t115;
    *(uint8_t*)0x7fff001fee36 = t116;
    *(uint8_t*)0x7fff001fee35 = t117;
    *(uint8_t*)0x7fff001fee34 = t118;
    *(uint8_t*)0x7fff001fee33 = t119;
    *(uint8_t*)0x7fff001fee32 = t120;
    *(uint8_t*)0x7fff001fee31 = t121;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18084b9a5: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb265277b77224aad;

    // 0x18084b9ab: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2822;

    // 0x18084b9bb: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb265277b77224aae;

    // 0x18084b9c1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x18084b9d1: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf6209fde06a9bd38;

    // 0x18084b9d8: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2882;

    // 0x18084b9e9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf6209fde06a9bd37;

    // 0x18084b9f0: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v2912;

    // 0x18084ba49: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x7a;
    *(uint8_t*)0x7fff001fed26 = 0x17;
    *(uint8_t*)0x7fff001fed25 = 0x24;
    *(uint8_t*)0x7fff001fed24 = 0x3d;
    *(uint8_t*)0x7fff001fed23 = 0x9e;
    *(uint8_t*)0x7fff001fed22 = 0xe;
    *(uint8_t*)0x7fff001fed21 = 0x57;
    *(uint64_t*)0x7fff001fed20 = v3004;

    // 0x18084ba55: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t122;
    *(uint8_t*)0x7fff001fee06 = t123;
    *(uint8_t*)0x7fff001fee05 = t124;
    *(uint8_t*)0x7fff001fee04 = t125;
    *(uint8_t*)0x7fff001fee03 = t126;
    *(uint8_t*)0x7fff001fee02 = t127;
    *(uint8_t*)0x7fff001fee01 = t128;
    *(uint64_t*)0x7fff001fee00 = v3017;

    // 0x18084ba5e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t129;
    *(uint8_t*)0x7fff001fedbe = t130;
    *(uint8_t*)0x7fff001fedbd = t131;
    *(uint8_t*)0x7fff001fedbc = t132;
    *(uint8_t*)0x7fff001fedbb = t133;
    *(uint8_t*)0x7fff001fedba = t134;
    *(uint8_t*)0x7fff001fedb9 = t135;
    *(uint64_t*)0x7fff001fedb8 = v3030;

    // 0x18084ba67: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3043;

    // 0x18084ba73: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t136;
    *(uint8_t*)0x7fff001fedb6 = t137;
    *(uint8_t*)0x7fff001fedb5 = t138;
    *(uint8_t*)0x7fff001fedb4 = t139;
    *(uint8_t*)0x7fff001fedb3 = t140;
    *(uint8_t*)0x7fff001fedb2 = t141;
    *(uint8_t*)0x7fff001fedb1 = t142;
    *(uint64_t*)0x7fff001fedb0 = v3056;

    // 0x18084ba7f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t143;
    *(uint8_t*)0x7fff001fedae = t144;
    *(uint8_t*)0x7fff001fedad = t145;
    *(uint8_t*)0x7fff001fedac = t146;
    *(uint8_t*)0x7fff001fedab = t147;
    *(uint8_t*)0x7fff001fedaa = t148;
    *(uint8_t*)0x7fff001feda9 = t149;
    *(uint64_t*)0x7fff001feda8 = v3069;

    // 0x18084ba8e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3082;

    // 0x18084ba9d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t150;
    *(uint8_t*)0x7fff001fed4e = t151;
    *(uint8_t*)0x7fff001fed4d = t152;
    *(uint8_t*)0x7fff001fed4c = t153;
    *(uint8_t*)0x7fff001fed4b = t154;
    *(uint8_t*)0x7fff001fed4a = t155;
    *(uint8_t*)0x7fff001fed49 = t156;
    *(uint64_t*)0x7fff001fed48 = v3095;

    // 0x18084baac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t157;
    *(uint8_t*)0x7fff001fedee = t158;
    *(uint8_t*)0x7fff001feded = t159;
    *(uint8_t*)0x7fff001fedec = t160;
    *(uint8_t*)0x7fff001fedeb = t161;
    *(uint8_t*)0x7fff001fedea = t162;
    *(uint8_t*)0x7fff001fede9 = t163;
    *(uint64_t*)0x7fff001fede8 = v3108;

    // 0x18084bab8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3121;

    // 0x18084bacc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t164;
    *(uint8_t*)0x7fff001fed86 = t165;
    *(uint8_t*)0x7fff001fed85 = t166;
    *(uint8_t*)0x7fff001fed84 = t167;
    *(uint8_t*)0x7fff001fed83 = t168;
    *(uint8_t*)0x7fff001fed82 = t169;
    *(uint8_t*)0x7fff001fed81 = t170;
    *(uint64_t*)0x7fff001fed80 = v3136;

    // 0x18084badb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3149;

    // 0x18084baea: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3162;

    // 0x18084bb07: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3179;

    // 0x18084bb46: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3243;

    // 0x18084bb85: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3307;

    // 0x18084bbac: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t171;
    *(uint8_t*)0x7fff001fedde = t172;
    *(uint8_t*)0x7fff001feddd = t173;
    *(uint8_t*)0x7fff001feddc = t174;
    *(uint8_t*)0x7fff001feddb = t175;
    *(uint8_t*)0x7fff001fedda = t176;
    *(uint8_t*)0x7fff001fedd9 = t177;
    *(uint64_t*)0x7fff001fedd8 = v3134;

    // 0x18084bbb3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t178;
    *(uint8_t*)0x7fff001fedce = t179;
    *(uint8_t*)0x7fff001fedcd = t180;
    *(uint8_t*)0x7fff001fedcc = t181;
    *(uint8_t*)0x7fff001fedcb = t182;
    *(uint8_t*)0x7fff001fedca = t183;
    *(uint8_t*)0x7fff001fedc9 = t184;
    *(uint64_t*)0x7fff001fedc8 = v3353;

    // 0x18084bbf3: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3425;

    // 0x18084bc13: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t185;
    *(uint8_t*)0x7fff001fed5e = t186;
    *(uint8_t*)0x7fff001fed5d = t187;
    *(uint8_t*)0x7fff001fed5c = t188;
    *(uint8_t*)0x7fff001fed5b = t189;
    *(uint8_t*)0x7fff001fed5a = t190;
    *(uint8_t*)0x7fff001fed59 = t191;
    *(uint64_t*)0x7fff001fed58 = v3476;

    // 0x18084bc1f: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x18084bc32: cmp r8, r12
    *(bytes<0>*)<sym> = 0x4b96e5205e66eeb2;

    // 0x18084bc68: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3529;

    // 0x18084bca4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint64_t*)0x7fff001feda0 = v3440;

    // 0x18084bccb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3691;

    // 0x18084bcdc: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x18084bcfd: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xf7;
    *(uint8_t*)0x7fff001fecd6 = 0xa;
    *(uint8_t*)0x7fff001fecd5 = 0xc4;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x92;
    *(uint8_t*)0x7fff001fecd2 = 0x6b;
    *(uint8_t*)0x7fff001fecd1 = 0x6d;
    *(uint64_t*)0x7fff001fecd0 = v3762;

    // 0x18084bd46: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3804;

    // 0x18084bd4e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x18;
    *(uint8_t*)0x7fff001fecce = 0x1f;
    *(uint8_t*)0x7fff001feccd = 0x13;
    *(uint8_t*)0x7fff001feccc = 0x68;
    *(uint8_t*)0x7fff001feccb = 0xca;
    *(uint8_t*)0x7fff001fecca = 0xac;
    *(uint8_t*)0x7fff001fecc9 = 0x99;
    *(uint64_t*)0x7fff001fecc8 = v3851;

    // 0x18084be06: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3618;

    // 0x18084be3d: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x1a;
    *(uint8_t*)0x7fff001fed36 = 0xd;
    *(uint8_t*)0x7fff001fed35 = 0x2;
    *(uint8_t*)0x7fff001fed34 = 0xad;
    *(uint8_t*)0x7fff001fed33 = 0x77;
    *(uint8_t*)0x7fff001fed32 = 0xce;
    *(uint8_t*)0x7fff001fed31 = 0x6f;
    *(uint64_t*)0x7fff001fed30 = v4130;

    // 0x18084be55: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xe7;
    *(uint8_t*)0x7fff001fed7e = 0xe1;
    *(uint8_t*)0x7fff001fed7d = 0x6c;
    *(uint8_t*)0x7fff001fed7c = 0x96;
    *(uint8_t*)0x7fff001fed7b = 0x35;
    *(uint8_t*)0x7fff001fed7a = 0x73;
    *(uint8_t*)0x7fff001fed79 = 0x53;
    *(uint64_t*)0x7fff001fed78 = v4158;

    // 0x18084be6f: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0xa5;
    *(uint8_t*)0x7fff001fed46 = 0x98;
    *(uint8_t*)0x7fff001fed45 = 0xdb;
    *(uint8_t*)0x7fff001fed44 = 0x6;
    *(uint32_t*)0x7fff001fed44 = 0xa598db06;

    // 0x18084beb5: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd6931aa07ad96ed7;

    // 0x18084bec6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4289;

    // 0x18084bf64: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4464;

    // 0x18084bf7f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x5e;
    *(uint8_t*)0x7fff001fece6 = 0x78;
    *(uint8_t*)0x7fff001fece5 = 0x12;
    *(uint8_t*)0x7fff001fece4 = 0xc2;
    *(uint8_t*)0x7fff001fece3 = 0x80;
    *(uint8_t*)0x7fff001fece2 = 0x6f;
    *(uint8_t*)0x7fff001fece1 = 0xc3;
    *(uint64_t*)0x7fff001fece0 = v4502;

    // 0x18084bf93: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4528;

    // 0x18084bfe7: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4613;

    // 0x18084c005: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x78;
    *(uint8_t*)0x7fff001fecee = 0xb2;
    *(uint8_t*)0x7fff001feced = 0xbb;
    *(uint8_t*)0x7fff001fecec = 0x4c;
    *(uint8_t*)0x7fff001feceb = 0x1;
    *(uint8_t*)0x7fff001fecea = 0xaa;
    *(uint8_t*)0x7fff001fece9 = 0x52;
    *(uint64_t*)0x7fff001fece8 = v4653;

    // 0x18084c01d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4677;

    // 0x18084c0d9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xfd;
    *(uint8_t*)0x7fff001fecfe = 0x79;
    *(uint8_t*)0x7fff001fecfd = 0x99;
    *(uint8_t*)0x7fff001fecfc = 0x94;
    *(uint8_t*)0x7fff001fecfb = 0x85;
    *(uint8_t*)0x7fff001fecfa = 0x67;
    *(uint8_t*)0x7fff001fecf9 = 0xa4;
    *(uint64_t*)0x7fff001fecf8 = v4906;

    // 0x18084c11f: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xff;
    *(uint8_t*)0x7fff001fecf6 = 0x66;
    *(uint8_t*)0x7fff001fecf5 = 0x16;
    *(uint8_t*)0x7fff001fecf4 = 0x8f;
    *(uint8_t*)0x7fff001fecf3 = 0x97;
    *(uint8_t*)0x7fff001fecf2 = 0xf6;
    *(uint8_t*)0x7fff001fecf1 = 0xf4;
    *(uint64_t*)0x7fff001fecf0 = v4988;

    // 0x18084c13f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5027;

    // 0x18084c18d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x81;
    *(uint8_t*)0x7fff001fed06 = 0x73;
    *(uint8_t*)0x7fff001fed05 = 0xfa;
    *(uint8_t*)0x7fff001fed04 = 0xaf;
    *(uint8_t*)0x7fff001fed03 = 0x2a;
    *(uint8_t*)0x7fff001fed02 = 0xc1;
    *(uint8_t*)0x7fff001fed01 = 0x26;
    *(uint64_t*)0x7fff001fed00 = v5120;

    // 0x18084c1a5: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5144;

    // 0x18084c2c2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5472;

    // 0x18084c310: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe421fb93663aba2d;

    // 0x18084c38a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x53;
    *(uint8_t*)0x7fff001fed9e = 0x4d;
    *(uint8_t*)0x7fff001fed9d = 0x51;
    *(uint8_t*)0x7fff001fed9c = 0xb4;
    *(uint8_t*)0x7fff001fed9b = 0x74;
    *(uint8_t*)0x7fff001fed9a = 0x19;
    *(uint8_t*)0x7fff001fed99 = 0xe4;
    *(uint64_t*)0x7fff001fed98 = v5718;

    // 0x18084c3b2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t192;
    *(uint8_t*)0x7fff001fee06 = t193;
    *(uint8_t*)0x7fff001fee05 = t194;
    *(uint8_t*)0x7fff001fee04 = t195;
    *(uint8_t*)0x7fff001fee03 = t196;
    *(uint8_t*)0x7fff001fee02 = t197;
    *(uint8_t*)0x7fff001fee01 = t198;
    *(uint64_t*)0x7fff001fee00 = v5758;

    // 0x18084c483: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t199;
    *(uint8_t*)0x7fff001fedbe = t200;
    *(uint8_t*)0x7fff001fedbd = t201;
    *(uint8_t*)0x7fff001fedbc = t202;
    *(uint8_t*)0x7fff001fedbb = t203;
    *(uint8_t*)0x7fff001fedba = t204;
    *(uint8_t*)0x7fff001fedb9 = t205;
    *(uint64_t*)0x7fff001fedb8 = v6039;

    // 0x18084c4a6: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6078;

    // 0x18084c4c6: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t206;
    *(uint8_t*)0x7fff001fed0e = t207;
    *(uint8_t*)0x7fff001fed0d = t208;
    *(uint8_t*)0x7fff001fed0c = t209;
    *(uint8_t*)0x7fff001fed0b = t210;
    *(uint8_t*)0x7fff001fed0a = t211;
    *(uint8_t*)0x7fff001fed09 = t212;
    *(uint64_t*)0x7fff001fed08 = v6111;

    // 0x18084c4cd: mov r10d, r9d
    *(bytes<0>*)<sym> = t213;

    // 0x18084c514: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6243;

    // 0x18084c570: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6237;

    // 0x18084c591: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t214;
    *(uint8_t*)0x7fff001fee06 = t215;
    *(uint8_t*)0x7fff001fee05 = t216;
    *(uint8_t*)0x7fff001fee04 = t217;
    *(uint8_t*)0x7fff001fee03 = t218;
    *(uint8_t*)0x7fff001fee02 = t219;
    *(uint8_t*)0x7fff001fee01 = t220;
    *(uint64_t*)0x7fff001fee00 = v6386;

    // 0x18084c5eb: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t221;
    *(uint8_t*)0x7fff001fedae = t222;
    *(uint8_t*)0x7fff001fedad = t223;
    *(uint8_t*)0x7fff001fedac = t224;
    *(uint8_t*)0x7fff001fedab = t225;
    *(uint8_t*)0x7fff001fedaa = t226;
    *(uint8_t*)0x7fff001feda9 = t227;
    *(uint64_t*)0x7fff001feda8 = v6561;

    // 0x18084c639: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6653;

    // 0x18084c64a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6677;

    // 0x18084c675: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t228;
    *(uint8_t*)0x7fff001fed5e = t229;
    *(uint8_t*)0x7fff001fed5d = t230;
    *(uint8_t*)0x7fff001fed5c = t231;
    *(uint8_t*)0x7fff001fed5b = t232;
    *(uint8_t*)0x7fff001fed5a = t233;
    *(uint8_t*)0x7fff001fed59 = t234;
    *(uint64_t*)0x7fff001fed58 = v6719;

    // 0x18084c6b3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v6789;

    // 0x18084c6e5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t235;
    *(uint8_t*)0x7fff001fedde = t236;
    *(uint8_t*)0x7fff001feddd = t237;
    *(uint8_t*)0x7fff001feddc = t238;
    *(uint8_t*)0x7fff001feddb = t239;
    *(uint8_t*)0x7fff001fedda = t240;
    *(uint8_t*)0x7fff001fedd9 = t241;
    *(uint64_t*)0x7fff001fedd8 = v6842;

    // 0x18084c703: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6615;

    // 0x18084c70e: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x1a;
    *(uint8_t*)0x7fff001fed4e = 0xd;
    *(uint8_t*)0x7fff001fed4d = 0x2;
    *(uint8_t*)0x7fff001fed4c = 0xad;
    *(uint8_t*)0x7fff001fed4b = 0x77;
    *(uint8_t*)0x7fff001fed4a = 0xce;
    *(uint8_t*)0x7fff001fed49 = 0x6f;
    *(uint64_t*)0x7fff001fed48 = v6928;

    // 0x18084c72f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t242;
    *(uint8_t*)0x7fff001fedee = t243;
    *(uint8_t*)0x7fff001feded = t244;
    *(uint8_t*)0x7fff001fedec = t245;
    *(uint8_t*)0x7fff001fedeb = t246;
    *(uint8_t*)0x7fff001fedea = t247;
    *(uint8_t*)0x7fff001fede9 = t248;
    *(uint64_t*)0x7fff001fede8 = v6957;

    // 0x18084c77b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t249;
    *(uint8_t*)0x7fff001fedf6 = t250;
    *(uint8_t*)0x7fff001fedf5 = t251;
    *(uint8_t*)0x7fff001fedf4 = t252;
    *(uint8_t*)0x7fff001fedf3 = t253;
    *(uint8_t*)0x7fff001fedf2 = t254;
    *(uint8_t*)0x7fff001fedf1 = t255;
    *(uint64_t*)0x7fff001fedf0 = v7024;

    // 0x18084c7a5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v7062;

    // 0x18084c7e7: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xfe04d400;

    // 0x18084c812: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xff8d00f8;

    // 0x18084c81c: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x72ff08;

    // 0x18084c933: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18084c958: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084c96a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x18084c978: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084c988: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084c9c5: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x2f;
    *(uint8_t*)0x7fff001fed92 = 0xf0;
    *(uint8_t*)0x7fff001fed91 = 0x8f;
    *(uint32_t*)0x7fff001fed90 = 0x2ff08fd9;

    // 0x18084c9d7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x1;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v7907;

    // 0x18084c9eb: test eax, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18084c9f8: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x18084ca18: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xf7027;

    // 0x18084ca1e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8033;

    // 0x18084ca35: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x1;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xff;
    *(uint32_t*)0x7fff001feda0 = 0x1ffffff;

    // 0x18084ca46: test eax, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18084ca57: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084ca62: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084ca77: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x1006c68;

    // 0x18084ca7f: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1006c68;

    // 0x18084cabb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8290;

    // 0x18084cac6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8311;

    // 0x18084cad9: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084caee: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084cb13: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084cb31: mov qword ptr [r10 + r12], r13
    *(uint8_t*)0x7fff001ff0d7 = 0x1a;
    *(uint8_t*)0x7fff001ff0d6 = 0xd;
    *(uint8_t*)0x7fff001ff0d5 = 0x2;
    *(uint8_t*)0x7fff001ff0d4 = 0xad;
    *(uint8_t*)0x7fff001ff0d3 = 0x77;
    *(uint8_t*)0x7fff001ff0d2 = 0xce;
    *(uint8_t*)0x7fff001ff0d1 = 0x6f;
    *(uint64_t*)0x7fff001ff0d0 = v8467;

    // 0x18084cb3e: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084cb63: cmp dword ptr [rbp - 0x90], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084cb81: mov dword ptr [rcx + r15], r10d
    *(uint8_t*)0x7fff001fed1b = 0xa5;
    *(uint8_t*)0x7fff001fed1a = 0x98;
    *(uint8_t*)0x7fff001fed19 = 0xdb;
    *(uint8_t*)0x7fff001fed18 = 0x6;
    *(uint32_t*)0x7fff001fed18 = 0xa598db06;

    // 0x18084ccc1: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x53;
    *(uint8_t*)0x7fff001fee46 = 0x4d;
    *(uint8_t*)0x7fff001fee45 = 0x51;
    *(uint8_t*)0x7fff001fee44 = 0xb4;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v8988;

    // 0x18084ccc9: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
    *(uint64_t*)0x7fff001fee48 = v9001;

    // 0x18084ccd2: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t263;
    *(uint8_t*)0x7fff001fee7e = t264;
    *(uint8_t*)0x7fff001fee7d = t265;
    *(uint8_t*)0x7fff001fee7c = t266;
    *(uint8_t*)0x7fff001fee7b = t267;
    *(uint8_t*)0x7fff001fee7a = t268;
    *(uint8_t*)0x7fff001fee79 = t269;
    *(uint64_t*)0x7fff001fee78 = v9014;

    // 0x18084ccdb: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9027;

    // 0x18084cce7: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t270;
    *(uint8_t*)0x7fff001feec6 = t271;
    *(uint8_t*)0x7fff001feec5 = t272;
    *(uint8_t*)0x7fff001feec4 = t273;
    *(uint8_t*)0x7fff001feec3 = t274;
    *(uint8_t*)0x7fff001feec2 = t275;
    *(uint8_t*)0x7fff001feec1 = t276;
    *(uint64_t*)0x7fff001feec0 = v9040;

    // 0x18084ccf6: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9053;

    // 0x18084cd05: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t277;
    *(uint8_t*)0x7fff001feefe = t278;
    *(uint8_t*)0x7fff001feefd = t279;
    *(uint8_t*)0x7fff001feefc = t280;
    *(uint8_t*)0x7fff001feefb = t281;
    *(uint8_t*)0x7fff001feefa = t282;
    *(uint8_t*)0x7fff001feef9 = t283;
    *(uint64_t*)0x7fff001feef8 = v9066;

    // 0x18084cd11: mov qword ptr [r12 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9079;

    // 0x18084cd20: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x1a;
    *(uint8_t*)0x7fff001fef0e = 0xd;
    *(uint8_t*)0x7fff001fef0d = 0x2;
    *(uint8_t*)0x7fff001fef0c = 0xad;
    *(uint8_t*)0x7fff001fef0b = 0x77;
    *(uint8_t*)0x7fff001fef0a = 0xce;
    *(uint8_t*)0x7fff001fef09 = 0x6f;
    *(uint64_t*)0x7fff001fef08 = v9092;

    // 0x18084cd2c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t284;
    *(uint8_t*)0x7fff001fef36 = t285;
    *(uint8_t*)0x7fff001fef35 = t286;
    *(uint8_t*)0x7fff001fef34 = t287;
    *(uint8_t*)0x7fff001fef33 = t288;
    *(uint8_t*)0x7fff001fef32 = t289;
    *(uint8_t*)0x7fff001fef31 = t290;
    *(uint64_t*)0x7fff001fef30 = v9105;

    // 0x18084cd3b: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9118;

    // 0x18084cd47: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
    *(uint64_t*)0x7fff001fef60 = v9131;

    // 0x18084cd53: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t298;
    *(uint8_t*)0x7fff001fef7e = t299;
    *(uint8_t*)0x7fff001fef7d = t300;
    *(uint8_t*)0x7fff001fef7c = t301;
    *(uint8_t*)0x7fff001fef7b = t302;
    *(uint8_t*)0x7fff001fef7a = t303;
    *(uint8_t*)0x7fff001fef79 = t304;
    *(uint64_t*)0x7fff001fef78 = v9144;

    // 0x18084cdc0: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v9284;

    // 0x18084cde4: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v9319;

    // 0x18084ce15: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9356;

    // 0x1803eb14c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x1803eb151;

    // 0x1803eb159: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1803eb15e;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t305;
    *(uint8_t*)0x7fff001feff6 = t306;
    *(uint8_t*)0x7fff001feff5 = t307;
    *(uint8_t*)0x7fff001feff4 = t308;
    *(uint8_t*)0x7fff001feff3 = t309;
    *(uint8_t*)0x7fff001feff2 = t310;
    *(uint8_t*)0x7fff001feff1 = t311;
    *(uint64_t*)0x7fff001feff0 = v9635;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t312;
    *(uint8_t*)0x7fff001fefee = t313;
    *(uint8_t*)0x7fff001fefed = t314;
    *(uint8_t*)0x7fff001fefec = t315;
    *(uint8_t*)0x7fff001fefeb = t316;
    *(uint8_t*)0x7fff001fefea = t317;
    *(uint8_t*)0x7fff001fefe9 = t318;
    *(uint64_t*)0x7fff001fefe8 = v9639;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t319;
    *(uint8_t*)0x7fff001fefe6 = t320;
    *(uint8_t*)0x7fff001fefe5 = t321;
    *(uint8_t*)0x7fff001fefe4 = t322;
    *(uint8_t*)0x7fff001fefe3 = t323;
    *(uint8_t*)0x7fff001fefe2 = t324;
    *(uint8_t*)0x7fff001fefe1 = t325;
    *(uint64_t*)0x7fff001fefe0 = v9659;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9649;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t326;
    *(uint8_t*)0x7fff001fefd6 = t327;
    *(uint8_t*)0x7fff001fefd5 = t328;
    *(uint8_t*)0x7fff001fefd4 = t329;
    *(uint8_t*)0x7fff001fefd3 = t330;
    *(uint8_t*)0x7fff001fefd2 = t331;
    *(uint8_t*)0x7fff001fefd1 = t332;
    *(uint64_t*)0x7fff001fefd0 = v9655;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t333;
    *(uint8_t*)0x7fff001fefce = t334;
    *(uint8_t*)0x7fff001fefcd = t335;
    *(uint8_t*)0x7fff001fefcc = t336;
    *(uint8_t*)0x7fff001fefcb = t337;
    *(uint8_t*)0x7fff001fefca = t338;
    *(uint8_t*)0x7fff001fefc9 = t339;
    *(uint64_t*)0x7fff001fefc8 = v9613;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t340;
    *(uint8_t*)0x7fff001fefc6 = t341;
    *(uint8_t*)0x7fff001fefc5 = t342;
    *(uint8_t*)0x7fff001fefc4 = t343;
    *(uint8_t*)0x7fff001fefc3 = t344;
    *(uint8_t*)0x7fff001fefc2 = t345;
    *(uint8_t*)0x7fff001fefc1 = t346;
    *(uint64_t*)0x7fff001fefc0 = v9669;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t347;
    *(uint8_t*)0x7fff001fefbe = t348;
    *(uint8_t*)0x7fff001fefbd = t349;
    *(uint8_t*)0x7fff001fefbc = t350;
    *(uint8_t*)0x7fff001fefbb = t351;
    *(uint8_t*)0x7fff001fefba = t352;
    *(uint8_t*)0x7fff001fefb9 = t353;
    *(uint64_t*)0x7fff001fefb8 = v9647;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v9801;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v9801;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
    *(uint64_t*)0x7fff001fefb0 = v9795;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9900;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t361;
    *(uint8_t*)0x7fff001fef86 = t362;
    *(uint8_t*)0x7fff001fef85 = t363;
    *(uint8_t*)0x7fff001fef84 = t364;
    *(uint8_t*)0x7fff001fef83 = t365;
    *(uint8_t*)0x7fff001fef82 = t366;
    *(uint8_t*)0x7fff001fef81 = t367;
    *(uint64_t*)0x7fff001fef80 = v9797;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9919;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x940addc85d338679;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = 0x1a;
    *(uint8_t*)0x7fff001fefa6 = 0xd;
    *(uint8_t*)0x7fff001fefa5 = 0x2;
    *(uint8_t*)0x7fff001fefa4 = 0xad;
    *(uint8_t*)0x7fff001fefa3 = 0x77;
    *(uint8_t*)0x7fff001fefa2 = 0xce;
    *(uint8_t*)0x7fff001fefa1 = 0x6f;
    *(uint64_t*)0x7fff001fefa0 = v9641;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0x4fc99ef1a99dcfb3: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = 0x50;
```
