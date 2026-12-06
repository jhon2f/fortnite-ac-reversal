# Devirtualized pseudocode — chain bdll_1803fb19e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fb19e` |
| seed | `0xfbd5a6c636d9879f` |
| insns_emulated | `3586` |
| expected_insns | `868` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4788242c0cec02b9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 862 |
| raw mem_writes | 6506 |
| stmts after lifting | 2240 |
| constant-only writes before fold | 1416 |
| constant-only writes after fold  | 1416 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 706 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x80946503a791d47d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x4788242c0cec02bb
```

## CSE common sub-expressions

```
    t1 = (v2912 + v2057)
    t2 = (v3819 ^ v3104)
    t3 = (v5244 ^ v5240)
    t4 = (v5246 * v5240)
    t5 = (v5257 >> 0x3c)
    t6 = (v5266 >> 0x20)
    t7 = (v5268 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
    t8 = (v5275 ^ v5253)
    t9 = (v5292 * v5240)
   t10 = (v5305 ^ v5303)
   t11 = (v5307 * v5303)
   t12 = (v5318 >> 0x3c)
   t13 = (v5327 >> 0x20)
   t14 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t15 = (v5336 ^ v5314)
   t16 = (v5343 * v5303)
   t17 = (v5350 ^ v5299)
   t18 = (v5363 ^ v5361)
   t19 = (v5365 * v5361)
   t20 = (v5376 >> 0x3c)
   t21 = (v5385 >> 0x20)
   t22 = (v5387 >> (zext<64>(extract<7:0>(v5378)) & 0x3f))
   t23 = (v5401 ^ v5354)
   t24 = (v5394 ^ v5372)
   t25 = (v5410 * v5361)
   t26 = (v5417 ^ v5299)
   t27 = (v5428 ^ v5421)
   t28 = (v5430 | v5403)
   t29 = (v5446 ^ v5444)
   t30 = (v5448 * v5444)
   t31 = (v5459 >> 0x3c)
   t32 = (v5468 >> 0x20)
   t33 = (v5470 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
   t34 = (v5477 ^ v5455)
   t35 = (v5484 * v5444)
   t36 = (v5491 ^ v5299)
   t37 = (v5502 ^ v5495)
   t38 = (v5504 | v5437)
   t39 = concat(0x0, ((v5575 == 1) ? 0x1 : 0x0))
   t40 = (v5581 ^ v5579)
   t41 = (v5583 * v5579)
   t42 = (v5594 >> 0x3c)
   t43 = (v5603 >> 0x20)
   t44 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
   t45 = (v5612 ^ v5590)
   t46 = (v5626 * v5579)
   t47 = (v5633 ^ v5299)
   t48 = (v5644 + v5637)
   t49 = (v5637 - v4804)
   t50 = (v5656 - v5035)
   t51 = (v5688 + v5680)
   t52 = (v5758 - v5760)
   t53 = (v5762 - v5751)
   t54 = (v5780 + v5778)
   t55 = (v6192 * v3078)
   t56 = (v6194 - v6198)
   t57 = (v6273 - v6267)
   t58 = (v6259 - v6267)
   t59 = (v6297 + v6305)
   t60 = (v6289 - v6305)
   t61 = (v6403 - v6395)
   t62 = (v5792 - v6395)
   t63 = (v6417 - v6413)
   t64 = (v6433 + v6425)
   t65 = (v6395 + v6413)
   t66 = (v6405 - v6413)
   t67 = (v6443 + v6459)
   t68 = (v6471 - v6459)
   t69 = (v6586 - v3984)
   t70 = (v6596 + v6588)
   t71 = (v6631 - v6629)
   t72 = (v6641 + v6633)
   t73 = (v6651 + v6629)
   t74 = (v6653 + v6661)
   t75 = (v7374 * v7372)
   t76 = (v7380 >> 0x20)
   t77 = (v7389 >> 0x3c)
   t78 = (v7382 >> (zext<64>(extract<7:0>(v7391)) & 0x3f))
   t79 = (v7398 ^ v7376)
   t80 = (v7405 * v7372)
   t81 = (v7412 ^ v7370)
   t82 = (v7423 * v7416)
   t83 = -(v7425)
   t84 = (v7441 * v7416)
   t85 = -(v7443)
   t86 = (v7459 * v7416)
   t87 = -(v7461)
   t88 = (v7477 * v7416)
   t89 = -(v7479)
   t90 = (v7495 * v7416)
   t91 = (v7501 ^ v7370)
   t92 = (v7503 ^ v7497)
   t93 = (v7517 * v7416)
   t94 = (v7523 - v7519)
   t95 = extract<63:56>(v2059)
   t96 = extract<55:48>(v2059)
   t97 = extract<47:40>(v2059)
   t98 = extract<39:32>(v2059)
   t99 = extract<31:24>(v2059)
  t100 = extract<23:16>(v2059)
  t101 = extract<15:8>(v2059)
  t102 = extract<63:56>(v2050)
  t103 = extract<55:48>(v2050)
  t104 = extract<47:40>(v2050)
  t105 = extract<39:32>(v2050)
  t106 = extract<31:24>(v2050)
  t107 = extract<23:16>(v2050)
  t108 = extract<15:8>(v2050)
  t109 = extract<63:56>(v2056)
  t110 = extract<55:48>(v2056)
  t111 = extract<47:40>(v2056)
  t112 = extract<39:32>(v2056)
  t113 = extract<31:24>(v2056)
  t114 = extract<23:16>(v2056)
  t115 = extract<15:8>(v2056)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2049)
  t124 = extract<55:48>(v2049)
  t125 = extract<47:40>(v2049)
  t126 = extract<39:32>(v2049)
  t127 = extract<31:24>(v2049)
  t128 = extract<23:16>(v2049)
  t129 = extract<15:8>(v2049)
  t130 = extract<63:56>(v2055)
  t131 = extract<55:48>(v2055)
  t132 = extract<47:40>(v2055)
  t133 = extract<39:32>(v2055)
  t134 = extract<31:24>(v2055)
  t135 = extract<23:16>(v2055)
  t136 = extract<15:8>(v2055)
  t137 = extract<63:56>(v2054)
  t138 = extract<55:48>(v2054)
  t139 = extract<47:40>(v2054)
  t140 = extract<39:32>(v2054)
  t141 = extract<31:24>(v2054)
  t142 = extract<23:16>(v2054)
  t143 = extract<15:8>(v2054)
  t144 = extract<63:56>(v2051)
  t145 = extract<55:48>(v2051)
  t146 = extract<47:40>(v2051)
  t147 = extract<39:32>(v2051)
  t148 = extract<31:24>(v2051)
  t149 = extract<23:16>(v2051)
  t150 = extract<15:8>(v2051)
  t151 = extract<63:56>(v2247)
  t152 = extract<55:48>(v2247)
  t153 = extract<47:40>(v2247)
  t154 = extract<39:32>(v2247)
  t155 = extract<31:24>(v2247)
  t156 = extract<23:16>(v2247)
  t157 = extract<15:8>(v2247)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2053)
  t166 = extract<55:48>(v2053)
  t167 = extract<47:40>(v2053)
  t168 = extract<39:32>(v2053)
  t169 = extract<31:24>(v2053)
  t170 = extract<23:16>(v2053)
  t171 = extract<15:8>(v2053)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v2919)
  t180 = extract<55:48>(v2919)
  t181 = extract<47:40>(v2919)
  t182 = extract<39:32>(v2919)
  t183 = extract<31:24>(v2919)
  t184 = extract<23:16>(v2919)
  t185 = extract<15:8>(v2919)
  t186 = extract<63:56>(v3037)
  t187 = extract<55:48>(v3037)
  t188 = extract<47:40>(v3037)
  t189 = extract<39:32>(v3037)
  t190 = extract<31:24>(v3037)
  t191 = extract<23:16>(v3037)
  t192 = extract<15:8>(v3037)
  t193 = extract<63:56>(v3050)
  t194 = extract<55:48>(v3050)
  t195 = extract<47:40>(v3050)
  t196 = extract<39:32>(v3050)
  t197 = extract<31:24>(v3050)
  t198 = extract<23:16>(v3050)
  t199 = extract<15:8>(v3050)
  t200 = extract<63:56>(v3065)
  t201 = extract<55:48>(v3065)
  t202 = extract<47:40>(v3065)
  t203 = extract<39:32>(v3065)
  t204 = extract<31:24>(v3065)
  t205 = extract<23:16>(v3065)
  t206 = extract<15:8>(v3065)
  t207 = extract<63:56>(v3078)
  t208 = extract<55:48>(v3078)
  t209 = extract<47:40>(v3078)
  t210 = extract<39:32>(v3078)
  t211 = extract<31:24>(v3078)
  t212 = extract<23:16>(v3078)
  t213 = extract<15:8>(v3078)
  t214 = extract<63:56>(v3104)
  t215 = extract<55:48>(v3104)
  t216 = extract<47:40>(v3104)
  t217 = extract<39:32>(v3104)
  t218 = extract<31:24>(v3104)
  t219 = extract<23:16>(v3104)
  t220 = extract<15:8>(v3104)
  t221 = extract<63:56>(v3117)
  t222 = extract<55:48>(v3117)
  t223 = extract<47:40>(v3117)
  t224 = extract<39:32>(v3117)
  t225 = extract<31:24>(v3117)
  t226 = extract<23:16>(v3117)
  t227 = extract<15:8>(v3117)
  t228 = extract<63:56>(v3130)
  t229 = extract<55:48>(v3130)
  t230 = extract<47:40>(v3130)
  t231 = extract<39:32>(v3130)
  t232 = extract<31:24>(v3130)
  t233 = extract<23:16>(v3130)
  t234 = extract<15:8>(v3130)
  t235 = extract<63:56>(v3143)
  t236 = extract<55:48>(v3143)
  t237 = extract<47:40>(v3143)
  t238 = extract<39:32>(v3143)
  t239 = extract<31:24>(v3143)
  t240 = extract<23:16>(v3143)
  t241 = extract<15:8>(v3143)
  t242 = extract<63:56>(v3169)
  t243 = extract<55:48>(v3169)
  t244 = extract<47:40>(v3169)
  t245 = extract<39:32>(v3169)
  t246 = extract<31:24>(v3169)
  t247 = extract<23:16>(v3169)
  t248 = extract<15:8>(v3169)
  t249 = extract<63:56>(v4025)
  t250 = extract<55:48>(v4025)
  t251 = extract<47:40>(v4025)
  t252 = extract<39:32>(v4025)
  t253 = extract<31:24>(v4025)
  t254 = extract<23:16>(v4025)
  t255 = extract<15:8>(v4025)
  t256 = extract<63:56>(v5092)
  t257 = extract<55:48>(v5092)
  t258 = extract<47:40>(v5092)
  t259 = extract<39:32>(v5092)
  t260 = extract<31:24>(v5092)
  t261 = extract<23:16>(v5092)
  t262 = extract<15:8>(v5092)
  t263 = extract<63:56>(v6236)
  t264 = extract<55:48>(v6236)
  t265 = extract<47:40>(v6236)
  t266 = extract<39:32>(v6236)
  t267 = extract<31:24>(v6236)
  t268 = extract<23:16>(v6236)
  t269 = extract<15:8>(v6236)
  t270 = extract<63:56>(v6338)
  t271 = extract<55:48>(v6338)
  t272 = extract<47:40>(v6338)
  t273 = extract<39:32>(v6338)
  t274 = extract<31:24>(v6338)
  t275 = extract<23:16>(v6338)
  t276 = extract<15:8>(v6338)
  t277 = extract<63:56>(v6485)
  t278 = extract<55:48>(v6485)
  t279 = extract<47:40>(v6485)
  t280 = extract<39:32>(v6485)
  t281 = extract<31:24>(v6485)
  t282 = extract<23:16>(v6485)
  t283 = extract<15:8>(v6485)
  t284 = extract<63:56>(v6567)
  t285 = extract<55:48>(v6567)
  t286 = extract<47:40>(v6567)
  t287 = extract<39:32>(v6567)
  t288 = extract<31:24>(v6567)
  t289 = extract<23:16>(v6567)
  t290 = extract<15:8>(v6567)
  t291 = extract<63:56>(v6665)
  t292 = extract<55:48>(v6665)
  t293 = extract<47:40>(v6665)
  t294 = extract<39:32>(v6665)
  t295 = extract<31:24>(v6665)
  t296 = extract<23:16>(v6665)
  t297 = extract<15:8>(v6665)
  t298 = extract<63:56>(v6766)
  t299 = extract<55:48>(v6766)
  t300 = extract<47:40>(v6766)
  t301 = extract<39:32>(v6766)
  t302 = extract<31:24>(v6766)
  t303 = extract<23:16>(v6766)
  t304 = extract<15:8>(v6766)
  t305 = extract<63:56>(v7232)
  t306 = extract<55:48>(v7232)
  t307 = extract<47:40>(v7232)
  t308 = extract<39:32>(v7232)
  t309 = extract<31:24>(v7232)
  t310 = extract<23:16>(v7232)
  t311 = extract<15:8>(v7232)
  t312 = extract<63:56>(v7252)
  t313 = extract<55:48>(v7252)
  t314 = extract<47:40>(v7252)
  t315 = extract<39:32>(v7252)
  t316 = extract<31:24>(v7252)
  t317 = extract<23:16>(v7252)
  t318 = extract<15:8>(v7252)
  t319 = extract<7:0>(v7519)
  t320 = (0x2 * extract<7:0>(v7519))
  t321 = (0x3 * extract<7:0>(v7519))
  t322 = (0x4 * extract<7:0>(v7519))
  t323 = (0x5 * extract<7:0>(v7519))
  t324 = (0x6 * extract<7:0>(v7519))
  t325 = (0x7 * extract<7:0>(v7519))
  t326 = (0x8 * extract<7:0>(v7519))
  t327 = (0x9 * extract<7:0>(v7519))
  t328 = (0xa * extract<7:0>(v7519))
  t329 = (0xb * extract<7:0>(v7519))
  t330 = (0xc * extract<7:0>(v7519))
  t331 = (0xd * extract<7:0>(v7519))
  t332 = (0xe * extract<7:0>(v7519))
  t333 = (0xf * extract<7:0>(v7519))
  t334 = (0x10 * extract<7:0>(v7519))
  t335 = (0x11 * extract<7:0>(v7519))
  t336 = (0x12 * extract<7:0>(v7519))
  t337 = (0x13 * extract<7:0>(v7519))
  t338 = (0x14 * extract<7:0>(v7519))
  t339 = (0x15 * extract<7:0>(v7519))
  t340 = (0x16 * extract<7:0>(v7519))
  t341 = (0x17 * extract<7:0>(v7519))
  t342 = (0x18 * extract<7:0>(v7519))
  t343 = (0x19 * extract<7:0>(v7519))
  t344 = (0x1a * extract<7:0>(v7519))
  t345 = (0x1b * extract<7:0>(v7519))
  t346 = (0x1c * extract<7:0>(v7519))
  t347 = (0x1d * extract<7:0>(v7519))
  t348 = (0x1e * extract<7:0>(v7519))
  t349 = (0x1f * extract<7:0>(v7519))
  t350 = (0x20 * extract<7:0>(v7519))
  t351 = (0x21 * extract<7:0>(v7519))
  t352 = (0x22 * extract<7:0>(v7519))
  t353 = (0x23 * extract<7:0>(v7519))
  t354 = (0x24 * extract<7:0>(v7519))
  t355 = (0x25 * extract<7:0>(v7519))
  t356 = (0x26 * extract<7:0>(v7519))
  t357 = (0x27 * extract<7:0>(v7519))
  t358 = (0x28 * extract<7:0>(v7519))
  t359 = (0x29 * extract<7:0>(v7519))
  t360 = (0x2a * extract<7:0>(v7519))
  t361 = (0x2b * extract<7:0>(v7519))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808a6a00: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18153094b: mov rbp, rsp
    rbp = v2791;

    // 0x181530955: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18153095d: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2752;

    // 0x18153098d: mov rcx, rsi
    rcx = v2845;

    // 0x181530993: mov rax, rcx
    rax = v2849;

    // 0x1815309a6: imul r8, r14
    r8 = v2869;

    // 0x1815309be: mov r8, r9
    r8 = v2815;

    // 0x1815309c4: add rax, qword ptr [r12 + 0x178]
    rax = t1;

    // 0x1815309e0: mov r11, r8
    r11 = v2910;

    // 0x1815309e3: mov rax, rcx
    rax = v2849;

    // 0x181530a0a: mov r15, r10
    r15 = v2986;

    // 0x181530a1c: mov rbx, r11
    rbx = v2947;

    // 0x181530a22: mov r13, rax
    r13 = v3009;

    // 0x181530a29: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181530a34: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181530a3d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181530a49: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x181530a4e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181530a5a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181530a75: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x181530a81: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x181530a90: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x181530a9f: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x181530abd: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x181530ac9: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181530b39: or rax, r15
    rax = v2988;

    // 0x181530b5f: mov r9, rsi
    r9 = v2845;

    // 0x181530b76: add r10, r8
    r10 = v3332;

    // 0x181530b94: mov r9, rcx
    r9 = v2849;

    // 0x181530bb4: mov r10, r11
    r10 = v3063;

    // 0x181530bbd: mov r9, r8
    r9 = v3417;

    // 0x181530bc0: imul r9, r14
    r9 = v3452;

    // 0x181530be0: imul r11, r13
    r11 = v3476;

    // 0x181530bee: add rdi, r8
    rdi = v3520;

    // 0x181530c0d: mov r8, r10
    r8 = v3542;

    // 0x181530c1d: mov rdi, r10
    rdi = v3542;

    // 0x181530c2e: or rdi, r9
    rdi = v3568;

    // 0x181530c4c: mov rsi, rcx
    rsi = v2849;

    // 0x181530c66: add r8, rdi
    r8 = v3672;

    // 0x181530c76: mov rsi, rcx
    rsi = v2849;

    // 0x181530c94: add r10, rdi
    r10 = v3721;

    // 0x181530cbb: add r13, rsi
    r13 = v3779;

    // 0x181530ccb: mov r15, rbx
    r15 = v3007;

    // 0x181530ce9: mov r9, qword ptr [rbp - 0x58]
    r9 = v3182;

    // 0x181530ced: mov rdi, r9
    rdi = v3829;

    // 0x181530cf0: xor rdi, rsi
    rdi = v3827;

    // 0x181530cf7: mov rcx, rdi
    rcx = v3840;

    // 0x181530cfe: mov rdx, rdi
    rdx = v3840;

    // 0x181530d12: mov r14, r9
    r14 = v3829;

    // 0x181530d15: xor r14, rbx
    r14 = v3869;

    // 0x181530d1c: mov rcx, r14
    rcx = v3880;

    // 0x181530d23: mov r11, r14
    r11 = v3880;

    // 0x181530d45: mov rdi, r9
    rdi = v3829;

    // 0x181530d48: xor rdi, rsi
    rdi = v3931;

    // 0x181530d4f: mov rcx, rdi
    rcx = v3942;

    // 0x181530d56: mov r14, rdi
    r14 = v3942;

    // 0x181530d88: mov rsi, rcx
    rsi = v4004;

    // 0x181530d92: xor rax, qword ptr [rbp - 0x70]
    rax = t2;

    // 0x181530dd7: mov r14, r9
    r14 = v3829;

    // 0x181530dda: xor r14, rdi
    r14 = v4107;

    // 0x181530de1: mov rcx, r14
    rcx = v4118;

    // 0x181530def: mov r12, r14
    r12 = v4118;

    // 0x181530e03: mov rax, qword ptr [rbp - 0x40]
    rax = v3626;

    // 0x181530e41: mov rbx, r9
    rbx = v3829;

    // 0x181530e44: xor rbx, r8
    rbx = v4232;

    // 0x181530e4b: mov rcx, rbx
    rcx = v4243;

    // 0x181530e52: mov r14, rbx
    r14 = v4243;

    // 0x181530e94: mov rdx, rax
    rdx = v4337;

    // 0x181530ea8: mov r8, r9
    r8 = v3829;

    // 0x181530eab: xor r8, r10
    r8 = v4357;

    // 0x181530eb2: mov rcx, r8
    rcx = v4368;

    // 0x181530eb9: mov rdi, r8
    rdi = v4368;

    // 0x181530ed0: mov rbx, r9
    rbx = v3829;

    // 0x181530ed3: xor rbx, r11
    rbx = v4404;

    // 0x181530eda: mov rcx, rbx
    rcx = v4415;

    // 0x181530ee1: mov r8, rbx
    r8 = v4415;

    // 0x181530f03: mov r11, r9
    r11 = v3829;

    // 0x181530f06: mov rax, r9
    rax = v3829;

    // 0x181530f09: xor r11, r10
    r11 = v4466;

    // 0x181530f10: mov rcx, r11
    rcx = v4479;

    // 0x181530f17: mov rbx, r11
    rbx = v4479;

    // 0x181530f49: mov r9, qword ptr [rbp - 0x20]
    r9 = v3007;

    // 0x181530f50: mov r12, qword ptr [rbp - 0x18]
    r12 = v2843;

    // 0x181530f65: sub r11, r15
    r11 = v4572;

    // 0x181530f68: imul r11, rdx
    r11 = v4574;

    // 0x181530f7c: mov r10, rax
    r10 = v4470;

    // 0x181530f7f: mov rsi, rax
    rsi = v4470;

    // 0x181530f82: xor r10, rdi
    r10 = v4595;

    // 0x181530f89: mov rcx, r10
    rcx = v4608;

    // 0x181530f90: mov r14, r10
    r14 = v4608;

    // 0x181530fa1: mov rdx, r12
    rdx = v4552;

    // 0x181530fc8: mov r10, rsi
    r10 = v4599;

    // 0x181530fcb: xor r10, rdi
    r10 = v4685;

    // 0x181530fd2: mov rcx, r10
    rcx = v4696;

    // 0x181530fd9: mov rsi, r10
    rsi = v4696;

    // 0x181530ffa: add r11, r15
    r11 = v4582;

    // 0x181530ffd: mov rcx, rsi
    rcx = v4754;

    // 0x181531014: add r10, r11
    r10 = v4772;

    // 0x181531021: mov rax, qword ptr [rbp - 0x40]
    rax = v3626;

    // 0x181531025: mov rdx, rax
    rdx = v4814;

    // 0x181531028: xor rdx, rdi
    rdx = v4812;

    // 0x18153102f: mov rcx, rdx
    rcx = v4825;

    // 0x181531036: mov rsi, rdx
    rsi = v4825;

    // 0x18153104d: mov r11, rax
    r11 = v4814;

    // 0x181531050: xor r11, r8
    r11 = v4861;

    // 0x181531057: mov rcx, r11
    rcx = v4872;

    // 0x18153105e: mov rdx, r11
    rdx = v4872;

    // 0x181531080: mov r8, rax
    r8 = v4814;

    // 0x181531083: xor r8, rdi
    r8 = v4923;

    // 0x18153108a: mov rcx, r8
    rcx = v4934;

    // 0x181531091: mov r11, r8
    r11 = v4934;

    // 0x1815310c2: mov rdi, r9
    rdi = v4548;

    // 0x1815310c5: mov r14, qword ptr [rbp - 0x10]
    r14 = v3009;

    // 0x1815310e4: imul r15, r8
    r15 = v5014;

    // 0x1815310f8: mov r9, rax
    r9 = v4814;

    // 0x1815310fb: mov r8, rax
    r8 = v4814;

    // 0x1815310fe: xor r8, rsi
    r8 = v5048;

    // 0x181531105: mov rcx, r8
    rcx = v5061;

    // 0x18153110c: mov r11, r8
    r11 = v5061;

    // 0x181531120: mov rax, qword ptr [rbp - 0x60]
    rax = v4025;

    // 0x18153114f: mov r11, rcx
    r11 = v5146;

    // 0x181531160: mov r8, r9
    r8 = v5050;

    // 0x181531163: xor r8, rsi
    r8 = v5166;

    // 0x18153116a: mov rcx, r8
    rcx = v5177;

    // 0x181531171: mov rax, r8
    rax = v5177;

    // 0x181531195: mov r12, qword ptr [rbp - 0x30]
    r12 = v3037;

    // 0x181531199: mov rsi, r12
    rsi = v5242;

    // 0x18153119c: xor rsi, rdx
    rsi = t3;

    // 0x18153119f: imul rsi, rdx
    rsi = t4;

    // 0x1815311a3: mov rcx, rsi
    rcx = v5253;

    // 0x1815311a6: shr rcx, 0x3c
    rcx = t5;

    // 0x1815311aa: mov r8, rsi
    r8 = v5253;

    // 0x1815311ad: shr r8, 0x20
    r8 = t6;

    // 0x1815311b1: shr r8, cl
    r8 = t7;

    // 0x1815311c1: xor r8, rsi
    r8 = t8;

    // 0x1815311c4: imul r8, rdx
    r8 = t9;

    // 0x1815311d2: mov rsi, r12
    rsi = v5242;

    // 0x1815311d5: xor rsi, rdx
    rsi = t10;

    // 0x1815311d8: imul rsi, rdx
    rsi = t11;

    // 0x1815311dc: mov rcx, rsi
    rcx = v5314;

    // 0x1815311df: shr rcx, 0x3c
    rcx = t12;

    // 0x1815311e3: mov rax, rsi
    rax = v5314;

    // 0x1815311e6: shr rax, 0x20
    rax = t13;

    // 0x1815311ea: shr rax, cl
    rax = t14;

    // 0x1815311ed: xor rax, rsi
    rax = t15;

    // 0x1815311f0: imul rax, rdx
    rax = t16;

    // 0x1815311f4: xor rax, r8
    rax = t17;

    // 0x181531201: mov rsi, r12
    rsi = v5242;

    // 0x181531204: xor rsi, rdx
    rsi = t18;

    // 0x181531207: imul rsi, rdx
    rsi = t19;

    // 0x18153120b: mov rcx, rsi
    rcx = v5372;

    // 0x18153120e: shr rcx, 0x3c
    rcx = t20;

    // 0x181531212: mov r9, rsi
    r9 = v5372;

    // 0x181531215: shr r9, 0x20
    r9 = t21;

    // 0x181531219: shr r9, cl
    r9 = t22;

    // 0x181531226: xor rcx, rax
    rcx = t23;

    // 0x181531229: xor r9, rsi
    r9 = t24;

    // 0x18153122c: imul r9, rdx
    r9 = t25;

    // 0x181531230: xor r9, r8
    r9 = t26;

    // 0x18153123d: xor rax, r9
    rax = t27;

    // 0x181531240: or rax, rcx
    rax = t28;

    // 0x18153124d: mov rsi, r12
    rsi = v5242;

    // 0x181531250: xor rsi, rdx
    rsi = t29;

    // 0x181531253: imul rsi, rdx
    rsi = t30;

    // 0x181531257: mov rcx, rsi
    rcx = v5455;

    // 0x18153125a: shr rcx, 0x3c
    rcx = t31;

    // 0x18153125e: mov r9, rsi
    r9 = v5455;

    // 0x181531261: shr r9, 0x20
    r9 = t32;

    // 0x181531265: shr r9, cl
    r9 = t33;

    // 0x181531268: xor r9, rsi
    r9 = t34;

    // 0x18153126b: imul r9, rdx
    r9 = t35;

    // 0x18153126f: xor r9, r8
    r9 = t36;

    // 0x18153127c: xor rcx, r9
    rcx = t37;

    // 0x181531283: mov r13, qword ptr [rbp - 0x28]
    r13 = v2988;

    // 0x18153128d: lea rdx, [r15 + rbx]
    rdx = v5035;

    // 0x1815312b2: or rcx, rax
    rcx = t38;

    // 0x1815312b5: sete sil
    rsi = t39;

    // 0x1815312c3: mov r14, r12
    r14 = v5242;

    // 0x1815312c6: xor r14, r11
    r14 = t40;

    // 0x1815312c9: imul r14, r11
    r14 = t41;

    // 0x1815312cd: mov rcx, r14
    rcx = v5590;

    // 0x1815312d0: shr rcx, 0x3c
    rcx = t42;

    // 0x1815312d4: mov rax, r14
    rax = v5590;

    // 0x1815312d7: shr rax, 0x20
    rax = t43;

    // 0x1815312db: shr rax, cl
    rax = t44;

    // 0x1815312e1: xor rax, r14
    rax = t45;

    // 0x1815312e4: imul rax, r11
    rax = t46;

    // 0x1815312e8: xor rax, r8
    rax = t47;

    // 0x1815312f5: add rcx, rax
    rcx = t48;

    // 0x1815312f8: mov r13, rcx
    r13 = v5646;

    // 0x1815312fb: sub rax, r10
    rax = t49;

    // 0x1815312fe: sub rax, r15
    rax = t50;

    // 0x181531301: sub rax, rbx
    rax = v5664;

    // 0x181531304: sub rax, r9
    rax = v5672;

    // 0x181531311: add rcx, rax
    rcx = t51;

    // 0x18153131b: add rdx, r9
    rdx = v5698;

    // 0x18153132f: add rax, rcx
    rax = v5716;

    // 0x181531332: mov r9, rax
    r9 = v5728;

    // 0x181531346: mov rcx, r12
    rcx = v5242;

    // 0x181531349: mov r8, qword ptr [rbp - 0x38]
    r8 = v2813;

    // 0x18153134d: sub rcx, r8
    rcx = t52;

    // 0x181531350: sub rcx, rax
    rcx = t53;

    // 0x181531353: mov rdx, rcx
    rdx = v5770;

    // 0x181531360: add rcx, rdx
    rcx = t54;

    // 0x18153137c: or r11, qword ptr [rbp - 8]
    r11 = v3240;

    // 0x181531390: mov r14, qword ptr [rbp - 0x10]
    r14 = v5146;

    // 0x181531394: mov rax, r14
    rax = v5837;

    // 0x181531397: or rax, rsi
    rax = v5619;

    // 0x18153139a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5546;

    // 0x1815313a1: or r11, rdi
    r11 = v5848;

    // 0x1815313a4: or r11, rax
    r11 = v5841;

    // 0x1815313ab: add rdx, rcx
    rdx = v5829;

    // 0x1815313ae: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1815313c8: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4337;

    // 0x1815313dd: add r9, rcx
    r9 = v5908;

    // 0x1815313e0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4554;

    // 0x1815313e4: imul r9, rdx
    r9 = v5910;

    // 0x1815313fc: mov r9, qword ptr [rbp - 0x18]
    r9 = v4725;

    // 0x181531408: sub rcx, r10
    rcx = v5935;

    // 0x181531418: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5022;

    // 0x18153141f: imul rbx, r10
    rbx = v5980;

    // 0x181531442: sub rcx, rbx
    rcx = v6005;

    // 0x18153145d: sub rcx, rbx
    rcx = v6038;

    // 0x181531483: or rsi, rdi
    rsi = v5848;

    // 0x18153148a: or rdi, r10
    rdi = v5988;

    // 0x18153148d: mov r14, r10
    r14 = v5988;

    // 0x181531490: mov rcx, rdx
    rcx = v5918;

    // 0x181531496: or rdi, rax
    rdi = v6148;

    // 0x181531499: mov rax, qword ptr [rbp - 0x100]
    rax = v3050;

    // 0x1815314a0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3542;

    // 0x1815314a4: sub rax, rbx
    rax = v6162;

    // 0x1815314a7: mov rdx, r9
    rdx = v5953;

    // 0x1815314aa: or rdx, rcx
    rdx = v6146;

    // 0x1815314ad: mov r13, rdx
    r13 = v6176;

    // 0x1815314b0: or r13, r8
    r13 = v6183;

    // 0x1815314bd: imul rcx, qword ptr [rbp - 0x80]
    rcx = t55;

    // 0x1815314c2: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3169;

    // 0x1815314c6: sub rcx, rsi
    rcx = t56;

    // 0x1815314db: or r8, r9
    r8 = v5953;

    // 0x1815314de: or r8, rdi
    r8 = v6155;

    // 0x1815314e1: imul rax, r8
    rax = v6166;

    // 0x1815314e5: add rax, rbx
    rax = v6232;

    // 0x1815314ed: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3210;

    // 0x1815314f4: mov rax, qword ptr [rbp - 0x110]
    rax = v3065;

    // 0x1815314fb: sub rax, rbx
    rax = v6257;

    // 0x1815314fe: imul r13, rax
    r13 = v6259;

    // 0x181531502: mov r9, qword ptr [rbp - 0x60]
    r9 = v4025;

    // 0x181531506: sub r9, rbx
    r9 = v6271;

    // 0x181531509: sub r9, r13
    r9 = t57;

    // 0x18153150c: sub rax, r13
    rax = t58;

    // 0x18153150f: add r13, rbx
    r13 = v6267;

    // 0x181531512: imul r9, r14
    r9 = v6281;

    // 0x181531516: add r13, r9
    r13 = t59;

    // 0x181531519: sub rax, r9
    rax = t60;

    // 0x18153151c: mov r9, qword ptr [rbp - 0x10]
    r9 = v5146;

    // 0x181531520: or r9, qword ptr [rbp - 8]
    r9 = v6119;

    // 0x181531528: add rax, r13
    rax = v6309;

    // 0x181531530: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4203;

    // 0x18153153e: mov rax, qword ptr [rbp - 0x48]
    rax = v4320;

    // 0x181531545: mov r13, rax
    r13 = v6368;

    // 0x18153154f: add rcx, rsi
    rcx = v6198;

    // 0x181531552: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3078;

    // 0x181531556: sub rsi, rcx
    rsi = t61;

    // 0x181531559: imul rdx, rsi
    rdx = v6405;

    // 0x18153155d: sub r15, rcx
    r15 = t62;

    // 0x181531560: sub r15, rdx
    r15 = t63;

    // 0x18153156d: add rax, r15
    rax = t64;

    // 0x181531570: add rcx, rdx
    rcx = t65;

    // 0x181531573: sub rsi, rdx
    rsi = t66;

    // 0x181531576: imul rax, r14
    rax = v6435;

    // 0x18153157a: add rcx, rax
    rcx = t67;

    // 0x18153157d: mov rdx, rsi
    rdx = v6451;

    // 0x181531580: sub rdx, rax
    rdx = t68;

    // 0x181531587: add rdx, rcx
    rdx = v6463;

    // 0x181531592: mov r15, qword ptr [rbp - 0x18]
    r15 = v4725;

    // 0x181531596: or r13, r15
    r13 = v6375;

    // 0x1815315a6: imul rax, r13
    rax = v6520;

    // 0x1815315c7: mov rax, qword ptr [rbp - 0x70]
    rax = v3104;

    // 0x1815315cb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3542;

    // 0x1815315cf: sub rax, rsi
    rax = v6551;

    // 0x1815315d2: imul rax, r8
    rax = v6555;

    // 0x1815315d6: add rax, rsi
    rax = v6563;

    // 0x1815315e1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3117;

    // 0x1815315e8: sub rcx, qword ptr [rbp - 0xf0]
    rcx = t69;

    // 0x1815315f9: add rax, rcx
    rax = t70;

    // 0x181531600: add rax, qword ptr [rbp - 0xe0]
    rax = v4004;

    // 0x18153160f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2919;

    // 0x181531616: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3130;

    // 0x18153161d: sub rcx, rdx
    rcx = t71;

    // 0x18153162a: add rax, rcx
    rax = t72;

    // 0x181531637: add rcx, rdx
    rcx = t73;

    // 0x18153163a: imul rax, r8
    rax = v6643;

    // 0x18153163e: add rcx, rax
    rcx = t74;

    // 0x181531649: mov rax, qword ptr [rbp - 0x138]
    rax = v3143;

    // 0x181531650: sub rax, rsi
    rax = v6684;

    // 0x181531657: add rax, rsi
    rax = v6553;

    // 0x181531662: mov rax, qword ptr [rbp - 0x140]
    rax = v3156;

    // 0x181531669: sub rax, rbx
    rax = v6717;

    // 0x18153166c: imul rax, r8
    rax = v6719;

    // 0x181531670: add rax, rbx
    rax = v6727;

    // 0x181531685: imul rax, r13
    rax = v6750;

    // 0x181531696: imul rcx, qword ptr [rbp - 0x78]
    rcx = v3169;

    // 0x1815316b1: mov r8, qword ptr [rbp - 0x58]
    r8 = v3182;

    // 0x1815316b9: mov r11, qword ptr [rbp - 0x48]
    r11 = v6377;

    // 0x1815316cb: mov rsi, r11
    rsi = v6793;

    // 0x1815316d2: add rsi, rcx
    rsi = v6787;

    // 0x1815316e1: add rax, r11
    rax = v6813;

    // 0x1815316e4: add rax, qword ptr [rbp - 0x40]
    rax = v3626;

    // 0x1815316f0: add r8, r11
    r8 = v6813;

    // 0x1815316f3: add rsi, rax
    rsi = v6839;

    // 0x1815316f6: sub r8, rax
    r8 = v6847;

    // 0x1815316fd: add r8, rsi
    r8 = v6855;

    // 0x181531712: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4043;

    // 0x18153171c: imul rax, qword ptr [rbp - 0x50]
    rax = v6898;

    // 0x181531724: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4754;

    // 0x18153173f: mov r9, qword ptr [rbp - 0x150]
    r9 = v3195;

    // 0x181531746: mov rdx, r9
    rdx = v6942;

    // 0x18153174c: mov r8, qword ptr [rbp - 0x88]
    r8 = v3024;

    // 0x181531753: sub rdx, rcx
    rdx = v6946;

    // 0x18153176e: add rax, rcx
    rax = v6986;

    // 0x18153177e: add rcx, rsi
    rcx = v7004;

    // 0x1815317a3: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3063;

    // 0x1815317ba: add rax, qword ptr [rbp - 0x98]
    rax = v7083;

    // 0x1815317c9: add r10, rcx
    r10 = v7071;

    // 0x1815317d0: add r10, qword ptr [rbp - 0x30]
    r10 = v7118;

    // 0x1815317d8: add r10, qword ptr [rbp - 0xa8]
    r10 = v7134;

    // 0x1815317df: add r10, qword ptr [rbp - 0x90]
    r10 = v7142;

    // 0x1815317e6: add r10, qword ptr [rbp - 0xa0]
    r10 = v7150;

    // 0x181531805: pop rbp
    rbp = v2057;

    // 0x1804014c6: mov rsp, r12
    rsp = v5876;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5868;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6236;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6338;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6485;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6536;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6567;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6610;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6665;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6698;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6731;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6766;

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
    rax = v6875;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7226;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7224;

    // 0x180185aad: mov rdx, rcx
    rdx = v7224;

    // 0x180185ab0: imul rdx, rax
    rdx = t75;

    // 0x180185ab4: mov r15, rdx
    r15 = v7376;

    // 0x180185ab7: shr r15, 0x20
    r15 = t76;

    // 0x180185abb: mov rcx, rdx
    rcx = v7376;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t77;

    // 0x180185ac2: shr r15, cl
    r15 = t78;

    // 0x180185ac5: xor r15, rdx
    r15 = t79;

    // 0x180185ac8: imul r15, rax
    r15 = t80;

    // 0x180185acc: xor r15, rbx
    r15 = t81;

    // 0x180185ad9: imul rax, r15
    rax = t82;

    // 0x180185ae4: neg rax
    rax = t83;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t84;

    // 0x180185b00: neg rax
    rax = t85;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t86;

    // 0x180185b1c: neg rax
    rax = t87;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t88;

    // 0x180185b38: neg rax
    rax = t89;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t90;

    // 0x180185b57: xor r8, rbx
    r8 = t91;

    // 0x180185b5a: xor r8, rax
    r8 = t92;

    // 0x180185b67: imul rax, r15
    rax = t93;

    // 0x180185b72: sub r9, rax
    r9 = t94;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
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
    *(uint8_t*)0x7fff001fee7f = t102;
    *(uint8_t*)0x7fff001fee7e = t103;
    *(uint8_t*)0x7fff001fee7d = t104;
    *(uint8_t*)0x7fff001fee7c = t105;
    *(uint8_t*)0x7fff001fee7b = t106;
    *(uint8_t*)0x7fff001fee7a = t107;
    *(uint8_t*)0x7fff001fee79 = t108;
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
    *(uint8_t*)0x7fff001fee27 = t109;
    *(uint8_t*)0x7fff001fee26 = t110;
    *(uint8_t*)0x7fff001fee25 = t111;
    *(uint8_t*)0x7fff001fee24 = t112;
    *(uint8_t*)0x7fff001fee23 = t113;
    *(uint8_t*)0x7fff001fee22 = t114;
    *(uint8_t*)0x7fff001fee21 = t115;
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
    *(uint8_t*)0x7fff001feebf = t116;
    *(uint8_t*)0x7fff001feebe = t117;
    *(uint8_t*)0x7fff001feebd = t118;
    *(uint8_t*)0x7fff001feebc = t119;
    *(uint8_t*)0x7fff001feebb = t120;
    *(uint8_t*)0x7fff001feeba = t121;
    *(uint8_t*)0x7fff001feeb9 = t122;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t123;
    *(uint8_t*)0x7fff001feec6 = t124;
    *(uint8_t*)0x7fff001feec5 = t125;
    *(uint8_t*)0x7fff001feec4 = t126;
    *(uint8_t*)0x7fff001feec3 = t127;
    *(uint8_t*)0x7fff001feec2 = t128;
    *(uint8_t*)0x7fff001feec1 = t129;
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
    *(uint8_t*)0x7fff001feee7 = t130;
    *(uint8_t*)0x7fff001feee6 = t131;
    *(uint8_t*)0x7fff001feee5 = t132;
    *(uint8_t*)0x7fff001feee4 = t133;
    *(uint8_t*)0x7fff001feee3 = t134;
    *(uint8_t*)0x7fff001feee2 = t135;
    *(uint8_t*)0x7fff001feee1 = t136;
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
    *(uint8_t*)0x7fff001feeff = t137;
    *(uint8_t*)0x7fff001feefe = t138;
    *(uint8_t*)0x7fff001feefd = t139;
    *(uint8_t*)0x7fff001feefc = t140;
    *(uint8_t*)0x7fff001feefb = t141;
    *(uint8_t*)0x7fff001feefa = t142;
    *(uint8_t*)0x7fff001feef9 = t143;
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
    *(uint8_t*)0x7fff001fef0f = t144;
    *(uint8_t*)0x7fff001fef0e = t145;
    *(uint8_t*)0x7fff001fef0d = t146;
    *(uint8_t*)0x7fff001fef0c = t147;
    *(uint8_t*)0x7fff001fef0b = t148;
    *(uint8_t*)0x7fff001fef0a = t149;
    *(uint8_t*)0x7fff001fef09 = t150;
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
    *(uint8_t*)0x7fff001fef37 = t151;
    *(uint8_t*)0x7fff001fef36 = t152;
    *(uint8_t*)0x7fff001fef35 = t153;
    *(uint8_t*)0x7fff001fef34 = t154;
    *(uint8_t*)0x7fff001fef33 = t155;
    *(uint8_t*)0x7fff001fef32 = t156;
    *(uint8_t*)0x7fff001fef31 = t157;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t158;
    *(uint8_t*)0x7fff001fef66 = t159;
    *(uint8_t*)0x7fff001fef65 = t160;
    *(uint8_t*)0x7fff001fef64 = t161;
    *(uint8_t*)0x7fff001fef63 = t162;
    *(uint8_t*)0x7fff001fef62 = t163;
    *(uint8_t*)0x7fff001fef61 = t164;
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
    *(uint8_t*)0x7fff001fef7f = t165;
    *(uint8_t*)0x7fff001fef7e = t166;
    *(uint8_t*)0x7fff001fef7d = t167;
    *(uint8_t*)0x7fff001fef7c = t168;
    *(uint8_t*)0x7fff001fef7b = t169;
    *(uint8_t*)0x7fff001fef7a = t170;
    *(uint8_t*)0x7fff001fef79 = t171;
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
    *(uint8_t*)0x7fff001fefbf = t172;
    *(uint8_t*)0x7fff001fefbe = t173;
    *(uint8_t*)0x7fff001fefbd = t174;
    *(uint8_t*)0x7fff001fefbc = t175;
    *(uint8_t*)0x7fff001fefbb = t176;
    *(uint8_t*)0x7fff001fefba = t177;
    *(uint8_t*)0x7fff001fefb9 = t178;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fb1b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808a6a11: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808a6a1c: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x793f100213b5cfb69c22b9c6573ee445;

    // 0x1808a6a32: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x18153094a: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18153097f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x459c8a14cbeeca42;

    // 0x1815309aa: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2843;

    // 0x1815309cc: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t179;
    *(uint8_t*)0x7fff001fecee = t180;
    *(uint8_t*)0x7fff001feced = t181;
    *(uint8_t*)0x7fff001fecec = t182;
    *(uint8_t*)0x7fff001feceb = t183;
    *(uint8_t*)0x7fff001fecea = t184;
    *(uint8_t*)0x7fff001fece9 = t185;
    *(uint64_t*)0x7fff001fece8 = v2919;

    // 0x181530a03: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfe9f5f674833229c;

    // 0x181530a19: cmp r11, r10
    *(bytes<0>*)<sym> = 0xd95a0ec0afd1032;

    // 0x181530a25: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3009;

    // 0x181530a2d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x4c;
    *(uint8_t*)0x7fff001fedae = 0x57;
    *(uint8_t*)0x7fff001fedad = 0xb6;
    *(uint8_t*)0x7fff001fedac = 0x7;
    *(uint8_t*)0x7fff001fedab = 0x82;
    *(uint8_t*)0x7fff001fedaa = 0x9b;
    *(uint8_t*)0x7fff001feda9 = 0x2c;
    *(uint64_t*)0x7fff001feda8 = v3024;

    // 0x181530a39: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t186;
    *(uint8_t*)0x7fff001fee06 = t187;
    *(uint8_t*)0x7fff001fee05 = t188;
    *(uint8_t*)0x7fff001fee04 = t189;
    *(uint8_t*)0x7fff001fee03 = t190;
    *(uint8_t*)0x7fff001fee02 = t191;
    *(uint8_t*)0x7fff001fee01 = t192;
    *(uint64_t*)0x7fff001fee00 = v3037;

    // 0x181530a42: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t193;
    *(uint8_t*)0x7fff001fed36 = t194;
    *(uint8_t*)0x7fff001fed35 = t195;
    *(uint8_t*)0x7fff001fed34 = t196;
    *(uint8_t*)0x7fff001fed33 = t197;
    *(uint8_t*)0x7fff001fed32 = t198;
    *(uint8_t*)0x7fff001fed31 = t199;
    *(uint64_t*)0x7fff001fed30 = v3050;

    // 0x181530a53: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t200;
    *(uint8_t*)0x7fff001fed26 = t201;
    *(uint8_t*)0x7fff001fed25 = t202;
    *(uint8_t*)0x7fff001fed24 = t203;
    *(uint8_t*)0x7fff001fed23 = t204;
    *(uint8_t*)0x7fff001fed22 = t205;
    *(uint8_t*)0x7fff001fed21 = t206;
    *(uint64_t*)0x7fff001fed20 = v3065;

    // 0x181530a62: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t207;
    *(uint8_t*)0x7fff001fedb6 = t208;
    *(uint8_t*)0x7fff001fedb5 = t209;
    *(uint8_t*)0x7fff001fedb4 = t210;
    *(uint8_t*)0x7fff001fedb3 = t211;
    *(uint8_t*)0x7fff001fedb2 = t212;
    *(uint8_t*)0x7fff001fedb1 = t213;
    *(uint64_t*)0x7fff001fedb0 = v3078;

    // 0x181530a6e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3091;

    // 0x181530a7d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t214;
    *(uint8_t*)0x7fff001fedc6 = t215;
    *(uint8_t*)0x7fff001fedc5 = t216;
    *(uint8_t*)0x7fff001fedc4 = t217;
    *(uint8_t*)0x7fff001fedc3 = t218;
    *(uint8_t*)0x7fff001fedc2 = t219;
    *(uint8_t*)0x7fff001fedc1 = t220;
    *(uint64_t*)0x7fff001fedc0 = v3104;

    // 0x181530a89: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t221;
    *(uint8_t*)0x7fff001fed16 = t222;
    *(uint8_t*)0x7fff001fed15 = t223;
    *(uint8_t*)0x7fff001fed14 = t224;
    *(uint8_t*)0x7fff001fed13 = t225;
    *(uint8_t*)0x7fff001fed12 = t226;
    *(uint8_t*)0x7fff001fed11 = t227;
    *(uint64_t*)0x7fff001fed10 = v3117;

    // 0x181530a98: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t228;
    *(uint8_t*)0x7fff001fed0e = t229;
    *(uint8_t*)0x7fff001fed0d = t230;
    *(uint8_t*)0x7fff001fed0c = t231;
    *(uint8_t*)0x7fff001fed0b = t232;
    *(uint8_t*)0x7fff001fed0a = t233;
    *(uint8_t*)0x7fff001fed09 = t234;
    *(uint64_t*)0x7fff001fed08 = v3130;

    // 0x181530aa7: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t235;
    *(uint8_t*)0x7fff001fecfe = t236;
    *(uint8_t*)0x7fff001fecfd = t237;
    *(uint8_t*)0x7fff001fecfc = t238;
    *(uint8_t*)0x7fff001fecfb = t239;
    *(uint8_t*)0x7fff001fecfa = t240;
    *(uint8_t*)0x7fff001fecf9 = t241;
    *(uint64_t*)0x7fff001fecf8 = v3143;

    // 0x181530ab6: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3156;

    // 0x181530ac5: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t242;
    *(uint8_t*)0x7fff001fedbe = t243;
    *(uint8_t*)0x7fff001fedbd = t244;
    *(uint8_t*)0x7fff001fedbc = t245;
    *(uint8_t*)0x7fff001fedbb = t246;
    *(uint8_t*)0x7fff001fedba = t247;
    *(uint8_t*)0x7fff001fedb9 = t248;
    *(uint64_t*)0x7fff001fedb8 = v3169;

    // 0x181530ad1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3182;

    // 0x181530add: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x57;
    *(uint8_t*)0x7fff001fece2 = 0x3e;
    *(uint8_t*)0x7fff001fece1 = 0xe4;
    *(uint64_t*)0x7fff001fece0 = v3195;

    // 0x181530af2: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3210;

    // 0x181530b05: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xd95a0ec0afd1031;

    // 0x181530b0b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3240;

    // 0x181530b3c: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2988;

    // 0x181530b44: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0xe;
    *(uint8_t*)0x7fff001ff12a = 0xac;
    *(uint8_t*)0x7fff001ff129 = 0x6f;
    *(uint64_t*)0x7fff001ff128 = v3282;

    // 0x181530b58: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3063;

    // 0x181530b83: mov qword ptr [r8 + r10], rdi
    *(uint8_t*)0x180340f77 = 0x0;
    *(uint8_t*)0x180340f76 = 0x0;
    *(uint8_t*)0x180340f75 = 0x7f;
    *(uint8_t*)0x180340f74 = 0xff;
    *(uint8_t*)0x180340f73 = 0x0;
    *(uint8_t*)0x180340f72 = 0x1f;
    *(uint8_t*)0x180340f71 = 0xf1;
    *(uint64_t*)0x180340f70 = v3263;

    // 0x181530bff: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3542;

    // 0x181530c24: cmp r9, r8
    *(bytes<0>*)<sym> = v3568;

    // 0x181530c3b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3626;

    // 0x181530c90: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2813;

    // 0x181530cce: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3007;

    // 0x181530d74: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x64;
    *(uint8_t*)0x7fff001fed46 = 0xb1;
    *(uint8_t*)0x7fff001fed45 = 0xdb;
    *(uint8_t*)0x7fff001fed44 = 0xc2;
    *(uint8_t*)0x7fff001fed43 = 0x3a;
    *(uint8_t*)0x7fff001fed42 = 0x4e;
    *(uint8_t*)0x7fff001fed41 = 0x8d;
    *(uint64_t*)0x7fff001fed40 = v3984;

    // 0x181530d8b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4004;

    // 0x181530d96: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t249;
    *(uint8_t*)0x7fff001fedd6 = t250;
    *(uint8_t*)0x7fff001fedd5 = t251;
    *(uint8_t*)0x7fff001fedd4 = t252;
    *(uint8_t*)0x7fff001fedd3 = t253;
    *(uint8_t*)0x7fff001fedd2 = t254;
    *(uint8_t*)0x7fff001fedd1 = t255;
    *(uint64_t*)0x7fff001fedd0 = v4025;

    // 0x181530d9d: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x8f;
    *(uint8_t*)0x7fff001fed3e = 0x76;
    *(uint8_t*)0x7fff001fed3d = 0x4e;
    *(uint8_t*)0x7fff001fed3c = 0xbb;
    *(uint8_t*)0x7fff001fed3b = 0x54;
    *(uint8_t*)0x7fff001fed3a = 0xb2;
    *(uint8_t*)0x7fff001fed39 = 0x53;
    *(uint64_t*)0x7fff001fed38 = v4043;

    // 0x181530dc6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4094;

    // 0x181530de8: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x181530e07: mov dword ptr [rcx + r8], eax
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint32_t*)0x7fff001ff098 = 0x0;

    // 0x181530e27: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4203;

    // 0x181530e66: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v4012;

    // 0x181530e80: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x63ea8423372d5b33;

    // 0x181530e86: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4320;

    // 0x181530e97: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4337;

    // 0x181530f57: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4554;

    // 0x181530fb5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x13699ee78c924407;

    // 0x181530fe5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4725;

    // 0x181530ff3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x51;
    *(uint8_t*)0x7fff001fed6e = 0x17;
    *(uint8_t*)0x7fff001fed6d = 0xbb;
    *(uint8_t*)0x7fff001fed6c = 0xd2;
    *(uint8_t*)0x7fff001fed6b = 0xef;
    *(uint8_t*)0x7fff001fed6a = 0xdf;
    *(uint8_t*)0x7fff001fed69 = 0xa4;
    *(uint64_t*)0x7fff001fed68 = v4754;

    // 0x1815310dd: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5022;

    // 0x181531124: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff05f = t256;
    *(uint8_t*)0x7fff001ff05e = t257;
    *(uint8_t*)0x7fff001ff05d = t258;
    *(uint8_t*)0x7fff001ff05c = t259;
    *(uint8_t*)0x7fff001ff05b = t260;
    *(uint8_t*)0x7fff001ff05a = t261;
    *(uint8_t*)0x7fff001ff059 = t262;
    *(uint64_t*)0x7fff001ff058 = v5092;

    // 0x18153113f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x69bc9fa39ce36256;

    // 0x181531152: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5146;

    // 0x1815312a5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5546;

    // 0x181531335: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x3c;
    *(uint8_t*)0x7fff001fee0e = 0x67;
    *(uint8_t*)0x7fff001fee0d = 0xba;
    *(uint8_t*)0x7fff001fee0c = 0xd3;
    *(uint8_t*)0x7fff001fee0b = 0x88;
    *(uint8_t*)0x7fff001fee0a = 0xdc;
    *(uint8_t*)0x7fff001fee09 = 0xcd;
    *(uint64_t*)0x7fff001fee08 = v5728;

    // 0x1815313b5: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x3c;
    *(uint8_t*)0x7fff001fee46 = 0x67;
    *(uint8_t*)0x7fff001fee45 = 0xba;
    *(uint8_t*)0x7fff001fee44 = 0xd3;
    *(uint8_t*)0x7fff001fee43 = 0x88;
    *(uint8_t*)0x7fff001fee42 = 0xdc;
    *(uint8_t*)0x7fff001fee41 = 0xcd;
    *(uint64_t*)0x7fff001fee40 = v5736;

    // 0x1815313b9: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v5868;

    // 0x1815313e8: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x89;
    *(uint8_t*)0x7fff001fedfe = 0x79;
    *(uint8_t*)0x7fff001fedfd = 0x41;
    *(uint8_t*)0x7fff001fedfc = 0x83;
    *(uint8_t*)0x7fff001fedfb = 0x9c;
    *(uint8_t*)0x7fff001fedfa = 0x8a;
    *(uint8_t*)0x7fff001fedf9 = 0x7c;
    *(uint64_t*)0x7fff001fedf8 = v5920;

    // 0x181531404: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5955;

    // 0x181531423: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x4;
    *(uint8_t*)0x7fff001fee16 = 0xc1;
    *(uint8_t*)0x7fff001fee15 = 0x86;
    *(uint8_t*)0x7fff001fee14 = 0x17;
    *(uint8_t*)0x7fff001fee13 = 0xcc;
    *(uint8_t*)0x7fff001fee12 = 0x55;
    *(uint8_t*)0x7fff001fee11 = 0xc9;
    *(uint64_t*)0x7fff001fee10 = v5990;

    // 0x18153143b: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6023;

    // 0x181531456: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6056;

    // 0x181531471: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6089;

    // 0x18153147c: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6104;

    // 0x181531486: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6119;

    // 0x1815314e8: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t263;
    *(uint8_t*)0x7fff001fee7e = t264;
    *(uint8_t*)0x7fff001fee7d = t265;
    *(uint8_t*)0x7fff001fee7c = t266;
    *(uint8_t*)0x7fff001fee7b = t267;
    *(uint8_t*)0x7fff001fee7a = t268;
    *(uint8_t*)0x7fff001fee79 = t269;
    *(uint64_t*)0x7fff001fee78 = v6236;

    // 0x18153152b: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t270;
    *(uint8_t*)0x7fff001feebe = t271;
    *(uint8_t*)0x7fff001feebd = t272;
    *(uint8_t*)0x7fff001feebc = t273;
    *(uint8_t*)0x7fff001feebb = t274;
    *(uint8_t*)0x7fff001feeba = t275;
    *(uint8_t*)0x7fff001feeb9 = t276;
    *(uint64_t*)0x7fff001feeb8 = v6338;

    // 0x18153154b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6377;

    // 0x18153158a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t277;
    *(uint8_t*)0x7fff001feec6 = t278;
    *(uint8_t*)0x7fff001feec5 = t279;
    *(uint8_t*)0x7fff001feec4 = t280;
    *(uint8_t*)0x7fff001feec3 = t281;
    *(uint8_t*)0x7fff001feec2 = t282;
    *(uint8_t*)0x7fff001feec1 = t283;
    *(uint64_t*)0x7fff001feec0 = v6485;

    // 0x1815315bf: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6536;

    // 0x1815315d9: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t284;
    *(uint8_t*)0x7fff001feee6 = t285;
    *(uint8_t*)0x7fff001feee5 = t286;
    *(uint8_t*)0x7fff001feee4 = t287;
    *(uint8_t*)0x7fff001feee3 = t288;
    *(uint8_t*)0x7fff001feee2 = t289;
    *(uint8_t*)0x7fff001feee1 = t290;
    *(uint64_t*)0x7fff001feee0 = v6567;

    // 0x181531607: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v6610;

    // 0x181531641: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t291;
    *(uint8_t*)0x7fff001fef0e = t292;
    *(uint8_t*)0x7fff001fef0d = t293;
    *(uint8_t*)0x7fff001fef0c = t294;
    *(uint8_t*)0x7fff001fef0b = t295;
    *(uint8_t*)0x7fff001fef0a = t296;
    *(uint8_t*)0x7fff001fef09 = t297;
    *(uint64_t*)0x7fff001fef08 = v6665;

    // 0x18153165a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6698;

    // 0x181531673: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6731;

    // 0x18153169b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
    *(uint64_t*)0x7fff001fef60 = v6766;

    // 0x181531700: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6875;

    // 0x181531781: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7012;

    // 0x18153178b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7031;

    // 0x181531793: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7031;

    // 0x18153179b: mov qword ptr [r12 + 0x1a8], r9
    *(uint64_t*)0x7fff001fefe8 = v6942;

    // 0x1815317c1: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v7091;

    // 0x1804014c9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x1804014ce;

    // 0x1804014d6: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x1804014db;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t305;
    *(uint8_t*)0x7fff001feff6 = t306;
    *(uint8_t*)0x7fff001feff5 = t307;
    *(uint8_t*)0x7fff001feff4 = t308;
    *(uint8_t*)0x7fff001feff3 = t309;
    *(uint8_t*)0x7fff001feff2 = t310;
    *(uint8_t*)0x7fff001feff1 = t311;
    *(uint64_t*)0x7fff001feff0 = v7232;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v7236;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7246;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t312;
    *(uint8_t*)0x7fff001fefde = t313;
    *(uint8_t*)0x7fff001fefdd = t314;
    *(uint8_t*)0x7fff001fefdc = t315;
    *(uint8_t*)0x7fff001fefdb = t316;
    *(uint8_t*)0x7fff001fefda = t317;
    *(uint8_t*)0x7fff001fefd9 = t318;
    *(uint64_t*)0x7fff001fefd8 = v7252;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint64_t*)0x7fff001fefd0 = v7210;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7244;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0x4788242c0cebee5d: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t319;
    *(uint8_t*)0x80946503a791d47d = t319;

    // 0x4788242c0cebee5f: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t320;
    *(uint8_t*)0x80946503a791d47d = t320;

    // 0x4788242c0cebee61: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t321;
    *(uint8_t*)0x80946503a791d47d = t321;

    // 0x4788242c0cebee63: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t322;
    *(uint8_t*)0x80946503a791d47d = t322;

    // 0x4788242c0cebee65: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t323;
    *(uint8_t*)0x80946503a791d47d = t323;

    // 0x4788242c0cebee67: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t324;
    *(uint8_t*)0x80946503a791d47d = t324;

    // 0x4788242c0cebee69: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t325;
    *(uint8_t*)0x80946503a791d47d = t325;

    // 0x4788242c0cebee6b: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t326;
    *(uint8_t*)0x80946503a791d47d = t326;

    // 0x4788242c0cebee6d: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t327;
    *(uint8_t*)0x80946503a791d47d = t327;

    // 0x4788242c0cebee6f: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t328;
    *(uint8_t*)0x80946503a791d47d = t328;

    // 0x4788242c0cebee71: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t329;
    *(uint8_t*)0x80946503a791d47d = t329;

    // 0x4788242c0cebee73: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t330;
    *(uint8_t*)0x80946503a791d47d = t330;

    // 0x4788242c0cebee75: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t331;
    *(uint8_t*)0x80946503a791d47d = t331;

    // 0x4788242c0cebee77: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t332;
    *(uint8_t*)0x80946503a791d47d = t332;

    // 0x4788242c0cebee79: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t333;
    *(uint8_t*)0x80946503a791d47d = t333;

    // 0x4788242c0cebee7b: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t334;
    *(uint8_t*)0x80946503a791d47d = t334;

    // 0x4788242c0cebee7d: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t335;
    *(uint8_t*)0x80946503a791d47d = t335;

    // 0x4788242c0cebee7f: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t336;
    *(uint8_t*)0x80946503a791d47d = t336;

    // 0x4788242c0cebee81: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t337;
    *(uint8_t*)0x80946503a791d47d = t337;

    // 0x4788242c0cebee83: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t338;
    *(uint8_t*)0x80946503a791d47d = t338;

    // 0x4788242c0cebee85: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t339;
    *(uint8_t*)0x80946503a791d47d = t339;

    // 0x4788242c0cebee87: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t340;
    *(uint8_t*)0x80946503a791d47d = t340;

    // 0x4788242c0cebee89: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t341;
    *(uint8_t*)0x80946503a791d47d = t341;

    // 0x4788242c0cebee8b: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t342;
    *(uint8_t*)0x80946503a791d47d = t342;

    // 0x4788242c0cebee8d: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t343;
    *(uint8_t*)0x80946503a791d47d = t343;

    // 0x4788242c0cebee8f: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t344;
    *(uint8_t*)0x80946503a791d47d = t344;

    // 0x4788242c0cebee91: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t345;
    *(uint8_t*)0x80946503a791d47d = t345;

    // 0x4788242c0cebee93: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t346;
    *(uint8_t*)0x80946503a791d47d = t346;

    // 0x4788242c0cebee95: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t347;
    *(uint8_t*)0x80946503a791d47d = t347;

    // 0x4788242c0cebee97: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t348;
    *(uint8_t*)0x80946503a791d47d = t348;

    // 0x4788242c0cebee99: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t349;
    *(uint8_t*)0x80946503a791d47d = t349;

    // 0x4788242c0cebee9b: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t350;
    *(uint8_t*)0x80946503a791d47d = t350;

    // 0x4788242c0cebee9d: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t351;
    *(uint8_t*)0x80946503a791d47d = t351;

    // 0x4788242c0cebee9f: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t352;
    *(uint8_t*)0x80946503a791d47d = t352;

    // 0x4788242c0cebeea1: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t353;
    *(uint8_t*)0x80946503a791d47d = t353;

    // 0x4788242c0cebeea3: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t354;
    *(uint8_t*)0x80946503a791d47d = t354;

    // 0x4788242c0cebeea5: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t355;
    *(uint8_t*)0x80946503a791d47d = t355;

    // 0x4788242c0cebeea7: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t356;
    *(uint8_t*)0x80946503a791d47d = t356;

    // 0x4788242c0cebeea9: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t357;
    *(uint8_t*)0x80946503a791d47d = t357;

    // 0x4788242c0cebeeab: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t358;
    *(uint8_t*)0x80946503a791d47d = t358;

    // 0x4788242c0cebeead: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t359;
    *(uint8_t*)0x80946503a791d47d = t359;

    // 0x4788242c0cebeeaf: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t360;
    *(uint8_t*)0x80946503a791d47d = t360;

    // 0x4788242c0cebeeb1: add byte ptr [rax], al
    *(uint8_t*)0x80946503a791d47d = t361;
    *(uint8_t*)0x80946503a791d47d = t361;
```
