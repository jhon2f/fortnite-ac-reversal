# Devirtualized pseudocode — chain bdll_1803b2c0e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b2c0e` |
| seed | `0x99b964e45344d772` |
| insns_emulated | `3470` |
| expected_insns | `995` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7a4204bce6f6c5f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 982 |
| raw mem_writes | 5799 |
| stmts after lifting | 2099 |
| constant-only writes before fold | 1323 |
| constant-only writes after fold  | 1323 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 696 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xd7a4204bce6f59c1
   rcx = 0x980
   rdx = 0x3bdfdf372eb94b2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xd7a4204bce6f6c61
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2807)
    t2 = (v2870 & v2807)
    t3 = (v2855 + v2879)
    t4 = (v2889 >> 0x27)
    t5 = zext<?>(v2944)
    t6 = concat(0x0, (((~(v2938) & ~(v2942)) == 1) ? 0x1 : 0x0))
    t7 = (v2881 & v2807)
    t8 = zext<?>(v2964)
    t9 = (v2965 << 0x27)
   t10 = (v2975 | v2949)
   t11 = zext<?>(v3036)
   t12 = zext<?>(v3039)
   t13 = zext<?>(v3047)
   t14 = zext<?>(v3050)
   t15 = zext<?>(v3059)
   t16 = (v3067 >> 0x18)
   t17 = concat(0x0, (((~(v3127) & ~(v3131)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3135)
   t19 = zext<?>(v3146)
   t20 = zext<?>(v3164)
   t21 = (v3165 << 0x18)
   t22 = (v3060 | v3175)
   t23 = zext<?>(v3189)
   t24 = (v3197 >> 0x30)
   t25 = concat(0x0, (extract<15:0>(v3199) + zext<?>(v3226)))
   t26 = concat(0x0, (((~(v3251) & ~(v3255)) == 1) ? 0x1 : 0x0))
   t27 = concat(0x0, ((v3271 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3275)
   t29 = zext<?>(v3283)
   t30 = zext<?>(v3291)
   t31 = (v3292 << 0x30)
   t32 = (v3182 & v3307)
   t33 = (v3309 - v2982)
   t34 = (v3316 + v3300)
   t35 = (v3332 + v2982)
   t36 = (v3374 - v3366)
   t37 = (v3422 & v3409)
   t38 = (v3450 & v3409)
   t39 = (v3437 + v3459)
   t40 = (v2792 >> 0x25)
   t41 = zext<?>(v3494)
   t42 = concat(0x0, (((~(v3512) & ~(v3516)) == 1) ? 0x1 : 0x0))
   t43 = (v3461 & v3409)
   t44 = zext<?>(v3535)
   t45 = (v3536 << 0x25)
   t46 = (v3520 - v3366)
   t47 = (v3551 + v3544)
   t48 = (v3559 - v3388)
   t49 = (v3388 + v3366)
   t50 = (v5974 + v5934)
   t51 = (v5976 & v5965)
   t52 = zext<?>(v6006)
   t53 = (v6007 << 0x27)
   t54 = (v6015 | v5984)
   t55 = zext<?>(v6031)
   t56 = zext<?>(v6034)
   t57 = (v6035 + v6035)
   t58 = (v6050 + v6029)
   t59 = (v6052 - v6042)
   t60 = (v6072 & v6070)
   t61 = (v6060 & v6070)
   t62 = (v6062 & v6070)
   t63 = (v6104 - v6022)
   t64 = (v6140 >> 0x24)
   t65 = (v6149 >> 0x23)
   t66 = zext<?>(v6158)
   t67 = concat(0x0, (((~(v6175) & ~(v6179)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v6183)
   t69 = zext<?>(v6199)
   t70 = zext<?>(v6208)
   t71 = zext<?>(v6217)
   t72 = (v6218 << 0x24)
   t73 = (v6226 | v6088)
   t74 = (v6233 - v6022)
   t75 = (v6116 + v6022)
   t76 = (v6240 - v6116)
   t77 = (v6106 - v6116)
   t78 = (v6248 + v6266)
   t79 = (v6258 - v6266)
   t80 = (v6339 & v6029)
   t81 = (v6341 + v6341)
   t82 = (v6331 + v6029)
   t83 = (v6356 - v6348)
   t84 = (v6029 >> 0x26)
   t85 = zext<?>(v6388)
   t86 = (v6368 & v6396)
   t87 = (v6358 & v6396)
   t88 = (v6370 >> 0x27)
   t89 = zext<?>(v6434)
   t90 = (v6360 & v6396)
   t91 = zext<?>(v6458)
   t92 = concat(extract<63:8>(v6405), 0xb8)
   t93 = (v6459 << 0x27)
   t94 = (v6481 | v6443)
   t95 = (v6497 + v2792)
   t96 = (v6469 - v6488)
   t97 = (v6504 - v6488)
   t98 = (v6526 - v6522)
   t99 = (v6542 + v6534)
  t100 = (v6522 + v6488)
  t101 = (v6512 - v6522)
  t102 = (v6552 + v6562)
  t103 = (v6554 - v6562)
  t104 = (v7957 * v7955)
  t105 = (v7963 >> 0x20)
  t106 = (v7972 >> 0x3c)
  t107 = (v7965 >> (zext<64>(extract<7:0>(v7974)) & 0x3f))
  t108 = (v7981 ^ v7959)
  t109 = (v7988 * v7955)
  t110 = (v7995 ^ v7953)
  t111 = (0xe0 + v7951)
  t112 = (v8008 * v7999)
  t113 = (v8014 ^ v7953)
  t114 = (v8016 ^ v8010)
  t115 = (v8030 * v7999)
  t116 = (v8036 - v8032)
  t117 = extract<63:56>(v2059)
  t118 = extract<55:48>(v2059)
  t119 = extract<47:40>(v2059)
  t120 = extract<39:32>(v2059)
  t121 = extract<31:24>(v2059)
  t122 = extract<23:16>(v2059)
  t123 = extract<15:8>(v2059)
  t124 = extract<63:56>(v2050)
  t125 = extract<55:48>(v2050)
  t126 = extract<47:40>(v2050)
  t127 = extract<39:32>(v2050)
  t128 = extract<31:24>(v2050)
  t129 = extract<23:16>(v2050)
  t130 = extract<15:8>(v2050)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2049)
  t146 = extract<55:48>(v2049)
  t147 = extract<47:40>(v2049)
  t148 = extract<39:32>(v2049)
  t149 = extract<31:24>(v2049)
  t150 = extract<23:16>(v2049)
  t151 = extract<15:8>(v2049)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2054)
  t160 = extract<55:48>(v2054)
  t161 = extract<47:40>(v2054)
  t162 = extract<39:32>(v2054)
  t163 = extract<31:24>(v2054)
  t164 = extract<23:16>(v2054)
  t165 = extract<15:8>(v2054)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2247)
  t174 = extract<55:48>(v2247)
  t175 = extract<47:40>(v2247)
  t176 = extract<39:32>(v2247)
  t177 = extract<31:24>(v2247)
  t178 = extract<23:16>(v2247)
  t179 = extract<15:8>(v2247)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2057)
  t195 = extract<55:48>(v2057)
  t196 = extract<47:40>(v2057)
  t197 = extract<39:32>(v2057)
  t198 = extract<31:24>(v2057)
  t199 = extract<23:16>(v2057)
  t200 = extract<15:8>(v2057)
  t201 = extract<63:56>(v2891)
  t202 = extract<55:48>(v2891)
  t203 = extract<47:40>(v2891)
  t204 = extract<39:32>(v2891)
  t205 = extract<31:24>(v2891)
  t206 = extract<23:16>(v2891)
  t207 = extract<15:8>(v2891)
  t208 = (v2811 - v2872)
  t209 = extract<31:0>(v2898)
  t210 = (v2949 - v2879)
  t211 = ((extract<31:0>(v2947) + v2944) + zext<?>(v2958))
  t212 = extract<31:0>(v2792)
  t213 = (v3036 & 0xffffff)
  t214 = (v3047 + 0x620)
  t215 = (v3050 & 0xffffff)
  t216 = -(v3039)
  t217 = (extract<31:0>(v3069) + extract<31:0>(v3133))
  t218 = (v3135 & 0xffffff)
  t219 = (v3059 - v3039)
  t220 = (v3135 + zext<?>(v3156))
  t221 = (v3164 & 0xffffff)
  t222 = (v3189 - v3146)
  t223 = -(v3146)
  t224 = (extract<31:0>(v3273) & extract<31:0>(v3133))
  t225 = (v3275 | extract<31:0>(v3257))
  t226 = (v3283 + extract<31:0>(v3234))
  t227 = extract<63:56>(v2792)
  t228 = extract<55:48>(v2792)
  t229 = extract<47:40>(v2792)
  t230 = extract<39:32>(v2792)
  t231 = extract<31:24>(v2792)
  t232 = extract<23:16>(v2792)
  t233 = extract<15:8>(v2792)
  t234 = extract<31:0>(v3469)
  t235 = (v3424 - v3452)
  t236 = (v3520 - v3459)
  t237 = ((extract<31:0>(v3518) + v3494) + zext<?>(v3529))
  t238 = extract<63:56>(v3575)
  t239 = extract<55:48>(v3575)
  t240 = extract<47:40>(v3575)
  t241 = extract<39:32>(v3575)
  t242 = extract<31:24>(v3575)
  t243 = extract<23:16>(v3575)
  t244 = extract<15:8>(v3575)
  t245 = (v5984 - v5967)
  t246 = ((0x19a06b3 + extract<31:0>(v2891)) + zext<?>(v6000))
  t247 = extract<31:0>(v6029)
  t248 = (v6031 & 0xb871b242)
  t249 = (extract<31:0>(v6151) & 0xd5796e0)
  t250 = (v6088 - v6081)
  t251 = (extract<31:0>(v6181) | v6158)
  t252 = (v6081 - v6074)
  t253 = (extract<31:0>(v6142) + zext<?>(v6193))
  t254 = (v6199 - v6183)
  t255 = (v6208 + 0xeabcb70)
  t256 = (extract<31:0>(v6372) & 0x3bcf989)
  t257 = (v6405 - v6398)
  t258 = ((0x1de7cc4 + extract<31:0>(v6412)) + zext<?>(v6428))
  t259 = (v6405 - v6443)
  t260 = (v6434 - (v6388 + zext<?>(v6452)))
  t261 = extract<63:56>(v6312)
  t262 = extract<55:48>(v6312)
  t263 = extract<47:40>(v6312)
  t264 = extract<39:32>(v6312)
  t265 = extract<31:24>(v6312)
  t266 = extract<23:16>(v6312)
  t267 = extract<15:8>(v6312)
  t268 = extract<63:56>(v6588)
  t269 = extract<55:48>(v6588)
  t270 = extract<47:40>(v6588)
  t271 = extract<39:32>(v6588)
  t272 = extract<31:24>(v6588)
  t273 = extract<23:16>(v6588)
  t274 = extract<15:8>(v6588)
  t275 = extract<63:56>(v7843)
  t276 = extract<55:48>(v7843)
  t277 = extract<47:40>(v7843)
  t278 = extract<39:32>(v7843)
  t279 = extract<31:24>(v7843)
  t280 = extract<23:16>(v7843)
  t281 = extract<15:8>(v7843)
  t282 = extract<63:56>(v7859)
  t283 = extract<55:48>(v7859)
  t284 = extract<47:40>(v7859)
  t285 = extract<39:32>(v7859)
  t286 = extract<31:24>(v7859)
  t287 = extract<23:16>(v7859)
  t288 = extract<15:8>(v7859)
  t289 = extract<63:56>(v7817)
  t290 = extract<55:48>(v7817)
  t291 = extract<47:40>(v7817)
  t292 = extract<39:32>(v7817)
  t293 = extract<31:24>(v7817)
  t294 = extract<23:16>(v7817)
  t295 = extract<15:8>(v7817)
  t296 = extract<63:56>(v7851)
  t297 = extract<55:48>(v7851)
  t298 = extract<47:40>(v7851)
  t299 = extract<39:32>(v7851)
  t300 = extract<31:24>(v7851)
  t301 = extract<23:16>(v7851)
  t302 = extract<15:8>(v7851)
  t303 = extract<7:0>(v8038)
  t304 = (0x2 * extract<7:0>(v8038))
  t305 = (0x3 * extract<7:0>(v8038))
  t306 = (0x4 * extract<7:0>(v8038))
  t307 = (0x5 * extract<7:0>(v8038))
  t308 = (0x6 * extract<7:0>(v8038))
  t309 = (0x7 * extract<7:0>(v8038))
  t310 = (0x8 * extract<7:0>(v8038))
  t311 = (0x9 * extract<7:0>(v8038))
  t312 = (0xa * extract<7:0>(v8038))
  t313 = (0xb * extract<7:0>(v8038))
  t314 = (0xc * extract<7:0>(v8038))
  t315 = (0xd * extract<7:0>(v8038))
  t316 = (0xe * extract<7:0>(v8038))
  t317 = (0xf * extract<7:0>(v8038))
  t318 = (0x10 * extract<7:0>(v8038))
  t319 = (0x11 * extract<7:0>(v8038))
  t320 = (0x12 * extract<7:0>(v8038))
  t321 = (0x13 * extract<7:0>(v8038))
  t322 = (0x14 * extract<7:0>(v8038))
  t323 = (0x15 * extract<7:0>(v8038))
  t324 = (0x16 * extract<7:0>(v8038))
  t325 = (0x17 * extract<7:0>(v8038))
  t326 = (0x18 * extract<7:0>(v8038))
  t327 = (0x19 * extract<7:0>(v8038))
  t328 = (0x1a * extract<7:0>(v8038))
  t329 = (0x1b * extract<7:0>(v8038))
  t330 = (0x1c * extract<7:0>(v8038))
  t331 = (0x1d * extract<7:0>(v8038))
  t332 = (0x1e * extract<7:0>(v8038))
  t333 = (0x1f * extract<7:0>(v8038))
  t334 = (0x20 * extract<7:0>(v8038))
  t335 = (0x21 * extract<7:0>(v8038))
  t336 = (0x22 * extract<7:0>(v8038))
  t337 = (0x23 * extract<7:0>(v8038))
  t338 = (0x24 * extract<7:0>(v8038))
  t339 = (0x25 * extract<7:0>(v8038))
  t340 = (0x26 * extract<7:0>(v8038))
  t341 = (0x27 * extract<7:0>(v8038))
  t342 = (0x28 * extract<7:0>(v8038))
  t343 = (0x29 * extract<7:0>(v8038))
  t344 = (0x2a * extract<7:0>(v8038))
  t345 = (0x2b * extract<7:0>(v8038))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18123a09a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180847a32: mov rbp, rsp
    rbp = v2770;

    // 0x180847a3c: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x180847a44: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180847a5a: mov rdx, r11
    rdx = v2792;

    // 0x180847a5d: and rdx, rdi
    rdx = t1;

    // 0x180847a72: mov rax, rsi
    rax = v2820;

    // 0x180847a7f: lea rax, [rsi + r11]
    rax = v2792;

    // 0x180847a83: mov r8, rsi
    r8 = v2820;

    // 0x180847a8a: mov rsi, rax
    rsi = v2855;

    // 0x180847a8d: and rsi, rdi
    rsi = t2;

    // 0x180847a96: add rax, r9
    rax = t3;

    // 0x180847a99: mov rcx, r11
    rcx = v2792;

    // 0x180847a9c: shr rcx, 0x27
    rcx = t4;

    // 0x180847aa0: mov r10, rcx
    r10 = v2891;

    // 0x180847ab7: lea edx, [r8 + r10]
    rdx = t5;

    // 0x180847abb: seta cl
    rcx = t6;

    // 0x180847abe: and rax, rdi
    rax = t7;

    // 0x180847ac4: adc ecx, edx
    rcx = t8;

    // 0x180847ac6: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180847ace: shl rcx, 0x27
    rcx = t9;

    // 0x180847ad2: or rcx, rax
    rcx = t10;

    // 0x180847b07: lea r9d, [r11 + rdi]
    r9 = t11;

    // 0x180847b0b: and r9d, r10d
    r9 = t12;

    // 0x180847b0e: lea eax, [rdi + r11]
    rax = t13;

    // 0x180847b12: add eax, 0x620
    rax = t14;

    // 0x180847b17: and eax, r10d
    rax = t15;

    // 0x180847b1a: mov rdx, r11
    rdx = v2792;

    // 0x180847b1d: shr rdx, 0x18
    rdx = t16;

    // 0x180847b21: mov r15, rdi
    r15 = v3021;

    // 0x180847b44: seta sil
    rsi = t17;

    // 0x180847b48: add edx, esi
    rdx = t18;

    // 0x180847b4a: lea r8d, [rdx + r15]
    r8 = t18;

    // 0x180847b4e: and r8d, r13d
    r8 = t19;

    // 0x180847b54: mov r9d, edx
    r9 = t18;

    // 0x180847b57: adc r9d, r15d
    r9 = t20;

    // 0x180847b5a: mov r10d, r9d
    r10 = t20;

    // 0x180847b5d: shl r9, 0x18
    r9 = t21;

    // 0x180847b61: or rax, r9
    rax = t22;

    // 0x180847b64: and r10d, r13d
    r10 = t23;

    // 0x180847b67: mov r9, r11
    r9 = v2792;

    // 0x180847b6a: shr r9, 0x30
    r9 = t24;

    // 0x180847b7f: adc r10w, r9w
    r10 = t25;

    // 0x180847b89: seta r9b
    r9 = t26;

    // 0x180847b96: sete r8b
    r8 = t27;

    // 0x180847b9a: and r8d, esi
    r8 = t28;

    // 0x180847b9d: or r8d, r9d
    r8 = t29;

    // 0x180847ba0: add r8d, r10d
    r8 = t30;

    // 0x180847ba3: shl r8, 0x30
    r8 = t31;

    // 0x180847bb1: and rax, rdx
    rax = t32;

    // 0x180847bb4: sub rax, rcx
    rax = t33;

    // 0x180847bb7: add rax, r8
    rax = t34;

    // 0x180847bba: imul rax, r14
    rax = v3324;

    // 0x180847bd4: add rax, rcx
    rax = t35;

    // 0x180847bdb: sub rcx, rax
    rcx = t36;

    // 0x180847bde: imul rcx, rdx
    rcx = v3376;

    // 0x180847be2: mov r15, rcx
    r15 = v3384;

    // 0x180847c07: mov rcx, r11
    rcx = v2792;

    // 0x180847c0a: and rcx, rbx
    rcx = t37;

    // 0x180847c1c: lea rdi, [r10 + r11]
    rdi = v2792;

    // 0x180847c24: mov rsi, rdi
    rsi = v3437;

    // 0x180847c27: and rsi, rbx
    rsi = t38;

    // 0x180847c30: add rdi, r8
    rdi = t39;

    // 0x180847c33: shr r11, 0x25
    r11 = t40;

    // 0x180847c42: add r11d, r10d
    r11 = t41;

    // 0x180847c4b: seta r10b
    r10 = t42;

    // 0x180847c4f: and rdi, rbx
    rdi = t43;

    // 0x180847c55: adc r10d, r11d
    r10 = t44;

    // 0x180847c58: shl r10, 0x25
    r10 = t45;

    // 0x180847c5c: sub rdi, rax
    rdi = t46;

    // 0x180847c5f: add rdi, r10
    rdi = t47;

    // 0x180847c62: sub rdi, r15
    rdi = t48;

    // 0x180847c65: add r15, rax
    r15 = t49;

    // 0x180847c79: mov r14, qword ptr [rbp - 0x40]
    r14 = v2820;

    // 0x180847c7d: mov rsi, r14
    rsi = v3596;

    // 0x180847c80: xor rsi, rax
    rsi = v3594;

    // 0x180847c87: mov rcx, rsi
    rcx = v3607;

    // 0x180847c8e: mov r15, rsi
    r15 = v3607;

    // 0x180847ca2: mov r10, r14
    r10 = v3596;

    // 0x180847ca5: xor r10, r9
    r10 = v3636;

    // 0x180847cac: mov rcx, r10
    rcx = v3647;

    // 0x180847cb3: mov r8, r10
    r8 = v3647;

    // 0x180847cd5: mov r9, r14
    r9 = v3596;

    // 0x180847cd8: xor r9, rax
    r9 = v3698;

    // 0x180847cdf: mov rcx, r9
    rcx = v3709;

    // 0x180847ce6: mov rsi, r9
    rsi = v3709;

    // 0x180847d12: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3006;

    // 0x180847d50: mov rdi, rcx
    rdi = v3912;

    // 0x180847d89: mov r9, r14
    r9 = v3596;

    // 0x180847d8c: xor r9, rsi
    r9 = v3978;

    // 0x180847d93: mov rcx, r9
    rcx = v3989;

    // 0x180847d9a: mov r10, r9
    r10 = v3989;

    // 0x180847dd5: mov r10, r14
    r10 = v3596;

    // 0x180847dd8: xor r10, r9
    r10 = v4072;

    // 0x180847ddf: mov rcx, r10
    rcx = v4083;

    // 0x180847de6: mov r13, r10
    r13 = v4083;

    // 0x180847e16: or rcx, rsi
    rcx = v4152;

    // 0x180847e1c: mov rdi, rcx
    rdi = v4161;

    // 0x180847e2d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3021;

    // 0x180847e31: mov r8, rbx
    r8 = v4183;

    // 0x180847e34: xor r8, r9
    r8 = v4181;

    // 0x180847e3b: mov rcx, r8
    rcx = v4194;

    // 0x180847e42: mov rsi, r8
    rsi = v4194;

    // 0x180847e59: mov r12, rbx
    r12 = v4183;

    // 0x180847e5c: xor r12, r10
    r12 = v4230;

    // 0x180847e63: mov rcx, r12
    rcx = v4241;

    // 0x180847e6a: mov r8, r12
    r8 = v4241;

    // 0x180847e8c: mov r10, rbx
    r10 = v4183;

    // 0x180847e8f: xor r10, r9
    r10 = v4292;

    // 0x180847e96: mov rcx, r10
    rcx = v4303;

    // 0x180847e9d: mov r12, r10
    r12 = v4303;

    // 0x180847ecb: imul rax, rdi
    rax = v3902;

    // 0x180847ee3: mov r9, rbx
    r9 = v4183;

    // 0x180847ee6: xor r9, rdi
    r9 = v4388;

    // 0x180847eed: mov rcx, r9
    rcx = v4399;

    // 0x180847ef4: mov r10, r9
    r10 = v4399;

    // 0x180847f24: mov r9, rdi
    r9 = v4462;

    // 0x180847f35: mov rdi, rbx
    rdi = v4183;

    // 0x180847f38: xor rdi, rsi
    rdi = v4482;

    // 0x180847f3f: mov rcx, rdi
    rcx = v4493;

    // 0x180847f46: mov r10, rdi
    r10 = v4493;

    // 0x180847f64: mov rcx, r10
    rcx = v4533;

    // 0x180847f81: mov r11, qword ptr [rbp - 0x58]
    r11 = v2794;

    // 0x180847f85: mov r8, r11
    r8 = v4581;

    // 0x180847f88: xor r8, rdi
    r8 = v4579;

    // 0x180847f8f: mov rcx, r8
    rcx = v4592;

    // 0x180847f96: mov rsi, r8
    rsi = v4592;

    // 0x180847fa4: add r15, rax
    r15 = v4551;

    // 0x180847fb8: mov r8, r11
    r8 = v4581;

    // 0x180847fbb: mov rbx, r11
    rbx = v4581;

    // 0x180847fbe: xor r8, rdi
    r8 = v4644;

    // 0x180847fc5: mov rcx, r8
    rcx = v4657;

    // 0x180847fcc: mov rax, r8
    rax = v4657;

    // 0x180847fea: mov r8, r11
    r8 = v4581;

    // 0x180847fed: xor r8, rdi
    r8 = v4704;

    // 0x180847ff4: mov rcx, r8
    rcx = v4715;

    // 0x180847ffb: mov r9, r8
    r9 = v4715;

    // 0x180848029: mov r8, qword ptr [rbp - 0x60]
    r8 = v2973;

    // 0x180848030: mov r11, r8
    r11 = v4780;

    // 0x180848033: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3353;

    // 0x18084804f: imul r13, rdi
    r13 = v4797;

    // 0x180848067: mov rdi, rbx
    rdi = v4648;

    // 0x18084806a: xor rdi, rdx
    rdi = v4838;

    // 0x180848071: mov rcx, rdi
    rcx = v4849;

    // 0x180848078: mov r8, rdi
    r8 = v4849;

    // 0x1808480a7: mov r14, rdx
    r14 = v4912;

    // 0x1808480b8: mov rsi, rbx
    rsi = v4648;

    // 0x1808480bb: xor rsi, rdx
    rsi = v4932;

    // 0x1808480c2: mov rcx, rsi
    rcx = v4943;

    // 0x1808480c9: mov rdi, rsi
    rdi = v4943;

    // 0x1808480e4: mov rax, rdi
    rax = v4983;

    // 0x180848104: mov r10, qword ptr [rbp - 0x68]
    r10 = v3433;

    // 0x180848108: mov rdi, r10
    rdi = v5031;

    // 0x18084810b: xor rdi, rax
    rdi = v5029;

    // 0x180848112: mov rcx, rdi
    rcx = v5042;

    // 0x180848119: mov rsi, rdi
    rsi = v5042;

    // 0x18084812d: mov r12, r10
    r12 = v5031;

    // 0x180848130: xor r12, r9
    r12 = v5071;

    // 0x180848137: mov rcx, r12
    rcx = v5082;

    // 0x18084813e: mov r8, r12
    r8 = v5082;

    // 0x180848170: mov rdi, r10
    rdi = v5031;

    // 0x180848173: xor rdi, rsi
    rdi = v5149;

    // 0x18084817a: mov rcx, rdi
    rcx = v5160;

    // 0x180848181: mov r9, rdi
    r9 = v5160;

    // 0x1808481ac: mov r9, r10
    r9 = v5031;

    // 0x1808481af: xor r9, rdi
    r9 = v5216;

    // 0x1808481b6: mov rcx, r9
    rcx = v5227;

    // 0x1808481bd: mov r12, r9
    r12 = v5227;

    // 0x1808481e5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3407;

    // 0x1808481ec: lea rdi, [rbx + r13]
    rdi = v4818;

    // 0x18084821c: mov rsi, r10
    rsi = v5031;

    // 0x18084821f: xor rsi, rax
    rsi = v5351;

    // 0x180848226: mov rcx, rsi
    rcx = v5362;

    // 0x18084822d: mov r9, rsi
    r9 = v5362;

    // 0x180848234: shr r9, cl
    r9 = v5377;

    // 0x180848248: mov r12, r10
    r12 = v5031;

    // 0x18084824b: xor r12, rsi
    r12 = v5402;

    // 0x180848252: mov rcx, r12
    rcx = v5413;

    // 0x180848259: mov rdx, r12
    rdx = v5413;

    // 0x180848284: mov rax, r10
    rax = v5031;

    // 0x180848287: xor rax, r12
    rax = v5469;

    // 0x18084828e: mov rcx, rax
    rcx = v5480;

    // 0x180848295: mov r9, rax
    r9 = v5480;

    // 0x1808482b3: mov rax, r10
    rax = v5031;

    // 0x1808482b6: xor rax, r11
    rax = v5527;

    // 0x1808482bd: mov rcx, rax
    rcx = v5538;

    // 0x1808482c4: mov r12, rax
    r12 = v5538;

    // 0x180848304: mov rsi, rax
    rsi = v5628;

    // 0x180848315: xor r10, rax
    r10 = v5648;

    // 0x18084831c: mov rcx, r10
    rcx = v5657;

    // 0x180848323: mov r9, r10
    r9 = v5657;

    // 0x18084833e: mov rcx, r9
    rcx = v5697;

    // 0x180848347: sub rcx, rbx
    rcx = v5725;

    // 0x18084834a: sub rcx, r14
    rcx = v5733;

    // 0x18084835a: mov r9, qword ptr [rbp - 0x50]
    r9 = v2673;

    // 0x18084835e: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x18084836b: add rdi, r14
    rdi = v5774;

    // 0x180848389: mov r14, qword ptr [rbp - 0x40]
    r14 = v2820;

    // 0x18084838d: mov rdi, r14
    rdi = v5806;

    // 0x180848390: xor rdi, rsi
    rdi = v5804;

    // 0x180848397: mov rcx, rdi
    rcx = v5817;

    // 0x18084839e: mov rdx, rdi
    rdx = v5817;

    // 0x1808483a8: add r12, rax
    r12 = v5792;

    // 0x1808483bc: mov rsi, r14
    rsi = v5806;

    // 0x1808483bf: xor rsi, rax
    rsi = v5865;

    // 0x1808483c6: mov rcx, rsi
    rcx = v5876;

    // 0x1808483cd: mov r11, rsi
    r11 = v5876;

    // 0x1808483fb: mov rax, qword ptr [r9 + 0x50]
    rax = v2234;

    // 0x180848406: mov rax, r8
    rax = v5934;

    // 0x180848416: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2792;

    // 0x18084841a: add rcx, r8
    rcx = t50;

    // 0x18084841d: and rcx, rdx
    rcx = t51;

    // 0x180848427: adc r8d, dword ptr [rbp - 0x38]
    r8 = t52;

    // 0x18084842b: shl r8, 0x27
    r8 = t53;

    // 0x18084842f: or r8, rcx
    r8 = t54;

    // 0x180848432: mov rdi, qword ptr [r9 + 8]
    rdi = v2059;

    // 0x180848436: mov ecx, edi
    rcx = t55;

    // 0x180848438: and ecx, 0xb871b242
    rcx = t56;

    // 0x18084843e: add rcx, rcx
    rcx = t57;

    // 0x180848446: add rsi, rdi
    rsi = t58;

    // 0x180848449: mov rdx, rsi
    rdx = v6052;

    // 0x18084844c: sub rsi, rcx
    rsi = t59;

    // 0x180848459: mov rcx, rdi
    rcx = v6029;

    // 0x18084845c: and rcx, rax
    rcx = t60;

    // 0x18084845f: and rdx, rax
    rdx = t61;

    // 0x180848462: and rsi, rax
    rsi = t62;

    // 0x180848465: mov r13, qword ptr [rbp - 0x48]
    r13 = v4161;

    // 0x180848469: or r13, qword ptr [rbp - 0x18]
    r13 = v6095;

    // 0x18084846d: mov r9, qword ptr [r9 + 0x78]
    r9 = v2048;

    // 0x180848471: sub r9, r8
    r9 = t63;

    // 0x180848474: mov r10, r9
    r10 = v6106;

    // 0x180848477: imul r10, r13
    r10 = v6114;

    // 0x18084847f: mov r14, qword ptr [rbp - 0x20]
    r14 = v4912;

    // 0x180848483: or r14, qword ptr [rbp - 0x80]
    r14 = v4805;

    // 0x180848487: mov r15, rdi
    r15 = v6029;

    // 0x18084848a: shr r15, 0x24
    r15 = t64;

    // 0x18084848e: mov rbx, rdi
    rbx = v6029;

    // 0x180848491: shr rbx, 0x23
    rbx = t65;

    // 0x180848495: and ebx, 0xd5796e0
    rbx = t66;

    // 0x1808484a0: seta al
    rax = t67;

    // 0x1808484a3: or eax, ebx
    rax = t68;

    // 0x1808484a8: adc r15d, 0
    r15 = t69;

    // 0x1808484ac: sub r15d, eax
    r15 = t70;

    // 0x1808484af: add r15d, 0xeabcb70
    r15 = t71;

    // 0x1808484b6: shl r15, 0x24
    r15 = t72;

    // 0x1808484ba: or r15, rsi
    r15 = t73;

    // 0x1808484bd: sub r15, r8
    r15 = t74;

    // 0x1808484c0: lea rax, [r10 + r8]
    rax = t75;

    // 0x1808484c4: sub r15, r10
    r15 = t76;

    // 0x1808484c7: sub r9, r10
    r9 = t77;

    // 0x1808484ca: imul r15, r14
    r15 = v6250;

    // 0x1808484ce: add rax, r15
    rax = t78;

    // 0x1808484d1: sub r9, r15
    r9 = t79;

    // 0x1808484d4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5628;

    // 0x1808484d8: or rcx, qword ptr [rbp - 0x70]
    rcx = v5323;

    // 0x1808484e0: mov rbx, rcx
    rbx = v6288;

    // 0x1808484e7: add r9, rax
    r9 = v6270;

    // 0x180848504: mov rcx, rax
    rcx = v6331;

    // 0x180848507: and rcx, rdi
    rcx = t80;

    // 0x18084850a: add rcx, rcx
    rcx = t81;

    // 0x18084850d: lea r10, [rax + rdi]
    r10 = t82;

    // 0x180848511: mov rdx, r10
    rdx = v6356;

    // 0x180848514: sub r10, rcx
    r10 = t83;

    // 0x180848517: mov rcx, rdi
    rcx = v6029;

    // 0x18084851a: mov r8, rdi
    r8 = v6029;

    // 0x18084851d: shr rdi, 0x26
    rdi = t84;

    // 0x180848521: mov rsi, rax
    rsi = v6331;

    // 0x180848528: and edi, eax
    rdi = t85;

    // 0x180848534: and rcx, r15
    rcx = t86;

    // 0x180848537: and rdx, r15
    rdx = t87;

    // 0x18084853a: shr r8, 0x27
    r8 = t88;

    // 0x180848545: adc esi, r8d
    rsi = t89;

    // 0x180848548: and r10, r15
    r10 = t90;

    // 0x18084854e: sbb esi, edi
    rsi = t91;

    // 0x180848550: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x180848554: mov r8, qword ptr [rdi + 0x80]
    r8 = v2049;

    // 0x18084855b: mov rax, qword ptr [rbp - 0xc8]
    rax = v3575;

    // 0x180848562: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3866;

    // 0x180848569: mov dl, byte ptr [rbp - 1]
    rdx = t92;

    // 0x18084856f: shl rsi, 0x27
    rsi = t93;

    // 0x180848573: or rsi, r10
    rsi = t94;

    // 0x180848584: add rax, qword ptr [rbp - 0x28]
    rax = t95;

    // 0x180848588: sub r8, rsi
    r8 = t96;

    // 0x18084858b: mov rcx, r8
    rcx = v6512;

    // 0x18084858e: imul rcx, r13
    rcx = v6520;

    // 0x180848592: sub rax, rsi
    rax = t97;

    // 0x180848595: sub rax, rcx
    rax = t98;

    // 0x1808485a2: add rdx, rax
    rdx = t99;

    // 0x1808485a5: lea rax, [rcx + rsi]
    rax = t100;

    // 0x1808485a9: sub r8, rcx
    r8 = t101;

    // 0x1808485ac: imul rdx, r14
    rdx = v6544;

    // 0x1808485b0: mov rsi, r14
    rsi = v6133;

    // 0x1808485b3: add rax, rdx
    rax = t102;

    // 0x1808485b6: sub r8, rdx
    r8 = t103;

    // 0x1808485bd: add r8, rax
    r8 = v6568;

    // 0x1808485c0: mov r14, qword ptr [rbp - 0x40]
    r14 = v2820;

    // 0x1808485d2: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2911;

    // 0x1808485e3: or rcx, rax
    rcx = v6600;

    // 0x1808485f0: mov rax, rcx
    rax = v6634;

    // 0x1808485f3: imul rax, r13
    rax = v6641;

    // 0x1808485fd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4132;

    // 0x18084861c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3963;

    // 0x18084862f: imul rbx, rcx
    rbx = v6720;

    // 0x18084864d: mov rax, rcx
    rax = v6737;

    // 0x180848653: add r14, rcx
    r14 = v6737;

    // 0x180848671: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3021;

    // 0x180848684: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3089;

    // 0x18084868e: mov rdx, r8
    rdx = v6843;

    // 0x180848695: or rax, rdx
    rax = v6832;

    // 0x1808486bd: or rax, rdx
    rax = v6900;

    // 0x1808486ca: mov r9, rdi
    r9 = v6819;

    // 0x1808486cd: mov r11, rdi
    r11 = v6819;

    // 0x1808486d0: xor r9, rdx
    r9 = v6921;

    // 0x1808486d7: mov rcx, r9
    rcx = v6934;

    // 0x1808486de: mov r8, r9
    r8 = v6934;

    // 0x1808486f5: xor r11, r9
    r11 = v6970;

    // 0x1808486fc: mov rcx, r11
    rcx = v6979;

    // 0x180848703: mov r10, r11
    r10 = v6979;

    // 0x180848736: imul rax, r13
    rax = v7043;

    // 0x18084873a: sub rbx, r14
    rbx = v6722;

    // 0x180848740: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3912;

    // 0x180848747: imul rax, r15
    rax = v7057;

    // 0x180848763: mov r12, qword ptr [rbp - 0x58]
    r12 = v2794;

    // 0x180848767: add r12, rbx
    r12 = v7049;

    // 0x18084876d: sub r12, r8
    r12 = v7111;

    // 0x180848770: imul r12, rsi
    r12 = v7119;

    // 0x180848774: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3433;

    // 0x18084878d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3476;

    // 0x18084879b: or rdi, rcx
    rdi = v7137;

    // 0x1808487a8: mov r11, rsi
    r11 = v7131;

    // 0x1808487ab: xor r11, r10
    r11 = v7176;

    // 0x1808487b2: mov rcx, r11
    rcx = v7187;

    // 0x1808487b9: mov r9, r11
    r9 = v7187;

    // 0x1808487cd: imul rdx, rdi
    rdx = v7216;

    // 0x1808487e2: xor rsi, r10
    rsi = v7233;

    // 0x1808487e9: mov rcx, rsi
    rcx = v7242;

    // 0x1808487f0: mov r11, rsi
    r11 = v7242;

    // 0x18084881e: sub rdx, r8
    rdx = v7318;

    // 0x180848824: mov r10, qword ptr [rbp - 0x70]
    r10 = v5323;

    // 0x18084882f: sub rcx, r8
    rcx = v7348;

    // 0x180848835: sub rcx, rdx
    rcx = v7364;

    // 0x180848845: add r14, qword ptr [rbp - 0x28]
    r14 = v6645;

    // 0x18084884c: add r14, r8
    r14 = v7398;

    // 0x180848852: add r14, rdx
    r14 = v7344;

    // 0x180848855: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5628;

    // 0x18084885d: add r14, rsi
    r14 = v7432;

    // 0x180848860: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x180848876: imul rax, r15
    rax = v7457;

    // 0x180848884: imul rdx, r15
    rdx = v7463;

    // 0x1808488a1: sub rdx, rcx
    rdx = v7465;

    // 0x1808488a4: mov rsi, rdx
    rsi = v7491;

    // 0x1808488a7: mov r11, qword ptr [rbp - 0x90]
    r11 = v5761;

    // 0x1808488be: mov r9, qword ptr [rbp - 0x20]
    r9 = v4912;

    // 0x1808488c6: mov rsi, rdx
    rsi = v7491;

    // 0x1808488c9: sub rsi, rdi
    rsi = v7527;

    // 0x1808488e4: sub rdx, rdi
    rdx = v7551;

    // 0x1808488e7: sub rdx, r8
    rdx = v7559;

    // 0x1808488fe: add rax, rcx
    rax = v7589;

    // 0x180848901: add rax, rdi
    rax = v7597;

    // 0x180848904: add rax, r8
    rax = v7605;

    // 0x180848914: add rcx, rsi
    rcx = v7623;

    // 0x180848945: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6097;

    // 0x180848949: imul rcx, rdi
    rcx = v7679;

    // 0x18084895a: imul rax, qword ptr [rbp - 0x80]
    rax = v7689;

    // 0x18084897d: imul rdi, rsi
    rdi = v7723;

    // 0x180848981: sub rcx, rdx
    rcx = v7701;

    // 0x18084898f: add rax, rdx
    rax = v7749;

    // 0x180848992: add rax, rcx
    rax = v7757;

    // 0x1808489ad: pop rbp
    rbp = v2057;

    // 0x1803aa7f7: mov rsp, r12
    rsp = v7444;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6312;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6588;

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
    r9 = v2051;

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
    rsi = v2058;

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
    rax = v7436;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18021a2d1: mov rsi, rdx
    rsi = v7833;

    // 0x18021a2d4: mov rax, rcx
    rax = v7831;

    // 0x18021a2e1: mov r8, rcx
    r8 = v7831;

    // 0x18021a2e4: imul r8, rdx
    r8 = t104;

    // 0x18021a2e8: mov rbx, r8
    rbx = v7959;

    // 0x18021a2eb: shr rbx, 0x20
    rbx = t105;

    // 0x18021a2ef: mov rcx, r8
    rcx = v7959;

    // 0x18021a2f2: shr rcx, 0x3c
    rcx = t106;

    // 0x18021a2f6: shr rbx, cl
    rbx = t107;

    // 0x18021a2f9: xor rbx, r8
    rbx = t108;

    // 0x18021a2fc: imul rbx, rdx
    rbx = t109;

    // 0x18021a300: xor rbx, rax
    rbx = t110;

    // 0x18021a303: lea rcx, [rsi + 0xe0]
    rcx = t111;

    // 0x18021a314: imul rdx, rbx
    rdx = t112;

    // 0x18021a322: xor rdi, rax
    rdi = t113;

    // 0x18021a325: xor rdi, rdx
    rdi = t114;

    // 0x18021a332: imul r14, rbx
    r14 = t115;

    // 0x18021a33d: sub rax, r14
    rax = t116;

    // 0x18021a340: mov rdx, rdi
    rdx = v8023;

    // 0x18021a343: call rax
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t117;
    *(uint8_t*)0x7fff001fee4e = t118;
    *(uint8_t*)0x7fff001fee4d = t119;
    *(uint8_t*)0x7fff001fee4c = t120;
    *(uint8_t*)0x7fff001fee4b = t121;
    *(uint8_t*)0x7fff001fee4a = t122;
    *(uint8_t*)0x7fff001fee49 = t123;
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
    *(uint8_t*)0x7fff001fee7f = t124;
    *(uint8_t*)0x7fff001fee7e = t125;
    *(uint8_t*)0x7fff001fee7d = t126;
    *(uint8_t*)0x7fff001fee7c = t127;
    *(uint8_t*)0x7fff001fee7b = t128;
    *(uint8_t*)0x7fff001fee7a = t129;
    *(uint8_t*)0x7fff001fee79 = t130;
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
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001feebf = t138;
    *(uint8_t*)0x7fff001feebe = t139;
    *(uint8_t*)0x7fff001feebd = t140;
    *(uint8_t*)0x7fff001feebc = t141;
    *(uint8_t*)0x7fff001feebb = t142;
    *(uint8_t*)0x7fff001feeba = t143;
    *(uint8_t*)0x7fff001feeb9 = t144;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t145;
    *(uint8_t*)0x7fff001feec6 = t146;
    *(uint8_t*)0x7fff001feec5 = t147;
    *(uint8_t*)0x7fff001feec4 = t148;
    *(uint8_t*)0x7fff001feec3 = t149;
    *(uint8_t*)0x7fff001feec2 = t150;
    *(uint8_t*)0x7fff001feec1 = t151;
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
    *(uint8_t*)0x7fff001feee7 = t152;
    *(uint8_t*)0x7fff001feee6 = t153;
    *(uint8_t*)0x7fff001feee5 = t154;
    *(uint8_t*)0x7fff001feee4 = t155;
    *(uint8_t*)0x7fff001feee3 = t156;
    *(uint8_t*)0x7fff001feee2 = t157;
    *(uint8_t*)0x7fff001feee1 = t158;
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
    *(uint8_t*)0x7fff001feeff = t159;
    *(uint8_t*)0x7fff001feefe = t160;
    *(uint8_t*)0x7fff001feefd = t161;
    *(uint8_t*)0x7fff001feefc = t162;
    *(uint8_t*)0x7fff001feefb = t163;
    *(uint8_t*)0x7fff001feefa = t164;
    *(uint8_t*)0x7fff001feef9 = t165;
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
    *(uint8_t*)0x7fff001fef0f = t166;
    *(uint8_t*)0x7fff001fef0e = t167;
    *(uint8_t*)0x7fff001fef0d = t168;
    *(uint8_t*)0x7fff001fef0c = t169;
    *(uint8_t*)0x7fff001fef0b = t170;
    *(uint8_t*)0x7fff001fef0a = t171;
    *(uint8_t*)0x7fff001fef09 = t172;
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
    *(uint8_t*)0x7fff001fef37 = t173;
    *(uint8_t*)0x7fff001fef36 = t174;
    *(uint8_t*)0x7fff001fef35 = t175;
    *(uint8_t*)0x7fff001fef34 = t176;
    *(uint8_t*)0x7fff001fef33 = t177;
    *(uint8_t*)0x7fff001fef32 = t178;
    *(uint8_t*)0x7fff001fef31 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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
    *(uint8_t*)0x7fff001fef7f = t187;
    *(uint8_t*)0x7fff001fef7e = t188;
    *(uint8_t*)0x7fff001fef7d = t189;
    *(uint8_t*)0x7fff001fef7c = t190;
    *(uint8_t*)0x7fff001fef7b = t191;
    *(uint8_t*)0x7fff001fef7a = t192;
    *(uint8_t*)0x7fff001fef79 = t193;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t194;
    *(uint8_t*)0x7fff001fefbe = t195;
    *(uint8_t*)0x7fff001fefbd = t196;
    *(uint8_t*)0x7fff001fefbc = t197;
    *(uint8_t*)0x7fff001fefbb = t198;
    *(uint8_t*)0x7fff001fefba = t199;
    *(uint8_t*)0x7fff001fefb9 = t200;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b2c25: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18123a0ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18123a0bc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180847a31: push rbp
    *(uint8_t*)0x7fff001fee37 = t194;
    *(uint8_t*)0x7fff001fee36 = t195;
    *(uint8_t*)0x7fff001fee35 = t196;
    *(uint8_t*)0x7fff001fee34 = t197;
    *(uint8_t*)0x7fff001fee33 = t198;
    *(uint8_t*)0x7fff001fee32 = t199;
    *(uint8_t*)0x7fff001fee31 = t200;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180847a4c: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180847a6e: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x180847a78: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2837;

    // 0x180847a86: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x180847aa3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t201;
    *(uint8_t*)0x7fff001fedfe = t202;
    *(uint8_t*)0x7fff001fedfd = t203;
    *(uint8_t*)0x7fff001fedfc = t204;
    *(uint8_t*)0x7fff001fedfb = t205;
    *(uint8_t*)0x7fff001fedfa = t206;
    *(uint8_t*)0x7fff001fedf9 = t207;
    *(uint64_t*)0x7fff001fedf8 = v2891;

    // 0x180847aab: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2911;

    // 0x180847ab4: cmp rdx, rsi
    *(bytes<0>*)<sym> = t208;

    // 0x180847ab7: lea edx, [r8 + r10]
    *(bytes<0>*)<sym> = t209;

    // 0x180847ac1: cmp rax, r9
    *(bytes<0>*)<sym> = t210;

    // 0x180847ac4: adc ecx, edx
    *(bytes<0>*)<sym> = t211;

    // 0x180847ae2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5056334ea191c57e;

    // 0x180847ae9: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3006;

    // 0x180847b07: lea r9d, [r11 + rdi]
    *(bytes<0>*)<sym> = t212;

    // 0x180847b0b: and r9d, r10d
    *(bytes<0>*)<sym> = t213;

    // 0x180847b0e: lea eax, [rdi + r11]
    *(bytes<0>*)<sym> = t212;

    // 0x180847b12: add eax, 0x620
    *(bytes<0>*)<sym> = t214;

    // 0x180847b17: and eax, r10d
    *(bytes<0>*)<sym> = t215;

    // 0x180847b24: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3021;

    // 0x180847b2f: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3089;

    // 0x180847b41: cmp r8d, r9d
    *(bytes<0>*)<sym> = t216;

    // 0x180847b48: add edx, esi
    *(bytes<0>*)<sym> = t217;

    // 0x180847b4e: and r8d, r13d
    *(bytes<0>*)<sym> = t218;

    // 0x180847b51: cmp eax, r9d
    *(bytes<0>*)<sym> = t219;

    // 0x180847b57: adc r9d, r15d
    *(bytes<0>*)<sym> = t220;

    // 0x180847b64: and r10d, r13d
    *(bytes<0>*)<sym> = t221;

    // 0x180847b72: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3206;

    // 0x180847b79: cmp r10d, r8d
    *(bytes<0>*)<sym> = t222;

    // 0x180847b86: cmp ebx, r8d
    *(bytes<0>*)<sym> = t223;

    // 0x180847b90: test edx, 0xffffff
    *(bytes<0>*)<sym> = t218;

    // 0x180847b9a: and r8d, esi
    *(bytes<0>*)<sym> = t224;

    // 0x180847b9d: or r8d, r9d
    *(bytes<0>*)<sym> = t225;

    // 0x180847ba0: add r8d, r10d
    *(bytes<0>*)<sym> = t226;

    // 0x180847bca: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x2183a5bf28877690;

    // 0x180847bd0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3353;

    // 0x180847bf2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe7d5ff794658c508;

    // 0x180847c03: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t227;
    *(uint8_t*)0x7fff001fee0e = t228;
    *(uint8_t*)0x7fff001fee0d = t229;
    *(uint8_t*)0x7fff001fee0c = t230;
    *(uint8_t*)0x7fff001fee0b = t231;
    *(uint8_t*)0x7fff001fee0a = t232;
    *(uint8_t*)0x7fff001fee09 = t233;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180847c20: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3433;

    // 0x180847c3b: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3476;

    // 0x180847c42: add r11d, r10d
    *(bytes<0>*)<sym> = t234;

    // 0x180847c48: cmp rcx, rsi
    *(bytes<0>*)<sym> = t235;

    // 0x180847c52: cmp rdi, r8
    *(bytes<0>*)<sym> = t236;

    // 0x180847c55: adc r10d, r11d
    *(bytes<0>*)<sym> = t237;

    // 0x180847c68: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t238;
    *(uint8_t*)0x7fff001fed6e = t239;
    *(uint8_t*)0x7fff001fed6d = t240;
    *(uint8_t*)0x7fff001fed6c = t241;
    *(uint8_t*)0x7fff001fed6b = t242;
    *(uint8_t*)0x7fff001fed6a = t243;
    *(uint8_t*)0x7fff001fed69 = t244;
    *(uint64_t*)0x7fff001fed68 = v3575;

    // 0x180847d09: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0xb1;
    *(uint8_t*)0x7fff001fedd6 = 0x8d;
    *(uint8_t*)0x7fff001fedd5 = 0x90;
    *(uint8_t*)0x7fff001fedd4 = 0x25;
    *(uint8_t*)0x7fff001fedd3 = 0xdf;
    *(uint8_t*)0x7fff001fedd2 = 0xa;
    *(uint8_t*)0x7fff001fedd1 = 0x62;
    *(uint64_t*)0x7fff001fedd0 = v2973;

    // 0x180847d21: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3407;

    // 0x180847d2e: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3866;

    // 0x180847d38: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xb8;

    // 0x180847d53: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3912;

    // 0x180847d6d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2d32a709ab9ae7aa;

    // 0x180847d74: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3963;

    // 0x180847dc0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1b;
    *(uint8_t*)0x7fff001fed8e = 0x6e;
    *(uint8_t*)0x7fff001fed8d = 0xf0;
    *(uint8_t*)0x7fff001fed8c = 0x1b;
    *(uint8_t*)0x7fff001fed8b = 0xa3;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xfa;
    *(uint64_t*)0x7fff001fed88 = v4052;

    // 0x180847e07: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x19;
    *(uint8_t*)0x7fff001fed9e = 0x4b;
    *(uint8_t*)0x7fff001fed9d = 0x12;
    *(uint8_t*)0x7fff001fed9c = 0x3;
    *(uint8_t*)0x7fff001fed9b = 0x9c;
    *(uint8_t*)0x7fff001fed9a = 0xfa;
    *(uint8_t*)0x7fff001fed99 = 0x23;
    *(uint64_t*)0x7fff001fed98 = v4132;

    // 0x180847e1f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4161;

    // 0x180847f12: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeaff3aa3d80fa7c1;

    // 0x180847f27: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4462;

    // 0x180847f5a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x98;
    *(uint8_t*)0x7fff001fed76 = 0xb8;
    *(uint8_t*)0x7fff001fed75 = 0x13;
    *(uint8_t*)0x7fff001fed74 = 0xe3;
    *(uint8_t*)0x7fff001fed73 = 0x8d;
    *(uint8_t*)0x7fff001fed72 = 0x7a;
    *(uint8_t*)0x7fff001fed71 = 0xc3;
    *(uint64_t*)0x7fff001fed70 = v4533;

    // 0x18084804b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4805;

    // 0x180848096: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8d40ada3da111333;

    // 0x1808480aa: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4912;

    // 0x1808480dd: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x38;
    *(uint8_t*)0x7fff001fed86 = 0xd1;
    *(uint8_t*)0x7fff001fed85 = 0xec;
    *(uint8_t*)0x7fff001fed84 = 0x9c;
    *(uint8_t*)0x7fff001fed83 = 0x25;
    *(uint8_t*)0x7fff001fed82 = 0x63;
    *(uint8_t*)0x7fff001fed81 = 0x89;
    *(uint64_t*)0x7fff001fed80 = v4983;

    // 0x180848203: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5323;

    // 0x180848307: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5628;

    // 0x180848337: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x33;
    *(uint8_t*)0x7fff001fedae = 0x92;
    *(uint8_t*)0x7fff001fedad = 0xbc;
    *(uint8_t*)0x7fff001fedac = 0xd5;
    *(uint8_t*)0x7fff001fedab = 0x63;
    *(uint8_t*)0x7fff001fedaa = 0x14;
    *(uint8_t*)0x7fff001feda9 = 0xf1;
    *(uint64_t*)0x7fff001feda8 = v5697;

    // 0x180848361: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xe2;
    *(uint8_t*)0x7fff001feda6 = 0x8;
    *(uint8_t*)0x7fff001feda5 = 0x23;
    *(uint8_t*)0x7fff001feda4 = 0x5c;
    *(uint8_t*)0x7fff001feda3 = 0x3a;
    *(uint8_t*)0x7fff001feda2 = 0x2d;
    *(uint8_t*)0x7fff001feda1 = 0xb9;
    *(uint64_t*)0x7fff001feda0 = v5761;

    // 0x180848402: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x37;
    *(uint8_t*)0x7fff001fee06 = 0x1c;
    *(uint8_t*)0x7fff001fee05 = 0x17;
    *(uint8_t*)0x7fff001fee04 = 0xe7;
    *(uint8_t*)0x7fff001fee03 = 0x1b;
    *(uint8_t*)0x7fff001fee02 = 0x1b;
    *(uint8_t*)0x7fff001fee01 = 0xdc;
    *(uint64_t*)0x7fff001fee00 = v5944;

    // 0x180848424: cmp rcx, rax
    *(bytes<0>*)<sym> = t245;

    // 0x180848427: adc r8d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t246;

    // 0x180848436: mov ecx, edi
    *(bytes<0>*)<sym> = t247;

    // 0x180848438: and ecx, 0xb871b242
    *(bytes<0>*)<sym> = t248;

    // 0x18084847b: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6097;

    // 0x180848495: and ebx, 0xd5796e0
    *(bytes<0>*)<sym> = t249;

    // 0x18084849d: cmp rsi, rdx
    *(bytes<0>*)<sym> = t250;

    // 0x1808484a3: or eax, ebx
    *(bytes<0>*)<sym> = t251;

    // 0x1808484a5: cmp rdx, rcx
    *(bytes<0>*)<sym> = t252;

    // 0x1808484a8: adc r15d, 0
    *(bytes<0>*)<sym> = t253;

    // 0x1808484ac: sub r15d, eax
    *(bytes<0>*)<sym> = t254;

    // 0x1808484af: add r15d, 0xeabcb70
    *(bytes<0>*)<sym> = t255;

    // 0x1808484e3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6288;

    // 0x180848528: and edi, eax
    *(bytes<0>*)<sym> = t256;

    // 0x180848542: cmp rdx, rcx
    *(bytes<0>*)<sym> = t257;

    // 0x180848545: adc esi, r8d
    *(bytes<0>*)<sym> = t258;

    // 0x18084854b: cmp rdx, r10
    *(bytes<0>*)<sym> = t259;

    // 0x18084854e: sbb esi, edi
    *(bytes<0>*)<sym> = t260;

    // 0x18084856c: mov byte ptr [rcx + rax], dl
    *(uint8_t*)0x7fff001fee2e = 0xb8;

    // 0x1808485cb: cmp rax, qword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = v6600;

    // 0x1808485f7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x14;
    *(uint8_t*)0x7fff001fee0e = 0xe9;
    *(uint8_t*)0x7fff001fee0d = 0x5e;
    *(uint8_t*)0x7fff001fee0c = 0xa8;
    *(uint8_t*)0x7fff001fee0b = 0xb5;
    *(uint8_t*)0x7fff001fee0a = 0x8c;
    *(uint8_t*)0x7fff001fee09 = 0xbe;
    *(uint64_t*)0x7fff001fee08 = v6645;

    // 0x18084860b: mov qword ptr [rdi], r12
    *(uint8_t*)0x7fff001fee47 = 0x37;
    *(uint8_t*)0x7fff001fee46 = 0x1c;
    *(uint8_t*)0x7fff001fee45 = 0x17;
    *(uint8_t*)0x7fff001fee44 = 0xe5;
    *(uint8_t*)0x7fff001fee43 = 0x9b;
    *(uint8_t*)0x7fff001fee42 = 0x1c;
    *(uint8_t*)0x7fff001fee41 = 0x26;
    *(uint64_t*)0x7fff001fee40 = v5846;

    // 0x18084860e: mov qword ptr [rdi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t261;
    *(uint8_t*)0x7fff001feebe = t262;
    *(uint8_t*)0x7fff001feebd = t263;
    *(uint8_t*)0x7fff001feebc = t264;
    *(uint8_t*)0x7fff001feebb = t265;
    *(uint8_t*)0x7fff001feeba = t266;
    *(uint8_t*)0x7fff001feeb9 = t267;
    *(uint64_t*)0x7fff001feeb8 = v6312;

    // 0x180848612: mov qword ptr [rdi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t268;
    *(uint8_t*)0x7fff001feec6 = t269;
    *(uint8_t*)0x7fff001feec5 = t270;
    *(uint8_t*)0x7fff001feec4 = t271;
    *(uint8_t*)0x7fff001feec3 = t272;
    *(uint8_t*)0x7fff001feec2 = t273;
    *(uint8_t*)0x7fff001feec1 = t274;
    *(uint64_t*)0x7fff001feec0 = v6588;

    // 0x18084865d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084869a: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180848789: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180848864: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7436;

    // 0x180848917: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7631;

    // 0x180848933: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7660;

    // 0x1803aa7fa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1803aa7ff;

    // 0x1803aa807: call 0x18021a2c8
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1803aa80c;

    // 0x18021a2c8: push r14
    *(uint8_t*)0x7fff001feff7 = t275;
    *(uint8_t*)0x7fff001feff6 = t276;
    *(uint8_t*)0x7fff001feff5 = t277;
    *(uint8_t*)0x7fff001feff4 = t278;
    *(uint8_t*)0x7fff001feff3 = t279;
    *(uint8_t*)0x7fff001feff2 = t280;
    *(uint8_t*)0x7fff001feff1 = t281;
    *(uint64_t*)0x7fff001feff0 = v7843;

    // 0x18021a2ca: push rsi
    *(uint8_t*)0x7fff001fefef = t282;
    *(uint8_t*)0x7fff001fefee = t283;
    *(uint8_t*)0x7fff001fefed = t284;
    *(uint8_t*)0x7fff001fefec = t285;
    *(uint8_t*)0x7fff001fefeb = t286;
    *(uint8_t*)0x7fff001fefea = t287;
    *(uint8_t*)0x7fff001fefe9 = t288;
    *(uint64_t*)0x7fff001fefe8 = v7859;

    // 0x18021a2cb: push rdi
    *(uint8_t*)0x7fff001fefe7 = t289;
    *(uint8_t*)0x7fff001fefe6 = t290;
    *(uint8_t*)0x7fff001fefe5 = t291;
    *(uint8_t*)0x7fff001fefe4 = t292;
    *(uint8_t*)0x7fff001fefe3 = t293;
    *(uint8_t*)0x7fff001fefe2 = t294;
    *(uint8_t*)0x7fff001fefe1 = t295;
    *(uint64_t*)0x7fff001fefe0 = v7817;

    // 0x18021a2cc: push rbx
    *(uint8_t*)0x7fff001fefdf = t296;
    *(uint8_t*)0x7fff001fefde = t297;
    *(uint8_t*)0x7fff001fefdd = t298;
    *(uint8_t*)0x7fff001fefdc = t299;
    *(uint8_t*)0x7fff001fefdb = t300;
    *(uint8_t*)0x7fff001fefda = t301;
    *(uint8_t*)0x7fff001fefd9 = t302;
    *(uint64_t*)0x7fff001fefd8 = v7851;

    // 0x18021a343: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x21;
    *(uint8_t*)0x7fff001fefa9 = 0xa3;
    *(uint64_t*)0x7fff001fefa8 = 0x18021a345;

    // 0xd7a4204bce6f59c1: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t303;
    *(uint8_t*)0xd7a4204bce6f59c1 = t303;

    // 0xd7a4204bce6f59c3: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t304;
    *(uint8_t*)0xd7a4204bce6f59c1 = t304;

    // 0xd7a4204bce6f59c5: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t305;
    *(uint8_t*)0xd7a4204bce6f59c1 = t305;

    // 0xd7a4204bce6f59c7: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t306;
    *(uint8_t*)0xd7a4204bce6f59c1 = t306;

    // 0xd7a4204bce6f59c9: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t307;
    *(uint8_t*)0xd7a4204bce6f59c1 = t307;

    // 0xd7a4204bce6f59cb: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t308;
    *(uint8_t*)0xd7a4204bce6f59c1 = t308;

    // 0xd7a4204bce6f59cd: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t309;
    *(uint8_t*)0xd7a4204bce6f59c1 = t309;

    // 0xd7a4204bce6f59cf: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t310;
    *(uint8_t*)0xd7a4204bce6f59c1 = t310;

    // 0xd7a4204bce6f59d1: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t311;
    *(uint8_t*)0xd7a4204bce6f59c1 = t311;

    // 0xd7a4204bce6f59d3: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t312;
    *(uint8_t*)0xd7a4204bce6f59c1 = t312;

    // 0xd7a4204bce6f59d5: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t313;
    *(uint8_t*)0xd7a4204bce6f59c1 = t313;

    // 0xd7a4204bce6f59d7: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t314;
    *(uint8_t*)0xd7a4204bce6f59c1 = t314;

    // 0xd7a4204bce6f59d9: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t315;
    *(uint8_t*)0xd7a4204bce6f59c1 = t315;

    // 0xd7a4204bce6f59db: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t316;
    *(uint8_t*)0xd7a4204bce6f59c1 = t316;

    // 0xd7a4204bce6f59dd: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t317;
    *(uint8_t*)0xd7a4204bce6f59c1 = t317;

    // 0xd7a4204bce6f59df: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t318;
    *(uint8_t*)0xd7a4204bce6f59c1 = t318;

    // 0xd7a4204bce6f59e1: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t319;
    *(uint8_t*)0xd7a4204bce6f59c1 = t319;

    // 0xd7a4204bce6f59e3: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t320;
    *(uint8_t*)0xd7a4204bce6f59c1 = t320;

    // 0xd7a4204bce6f59e5: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t321;
    *(uint8_t*)0xd7a4204bce6f59c1 = t321;

    // 0xd7a4204bce6f59e7: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t322;
    *(uint8_t*)0xd7a4204bce6f59c1 = t322;

    // 0xd7a4204bce6f59e9: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t323;
    *(uint8_t*)0xd7a4204bce6f59c1 = t323;

    // 0xd7a4204bce6f59eb: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t324;
    *(uint8_t*)0xd7a4204bce6f59c1 = t324;

    // 0xd7a4204bce6f59ed: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t325;
    *(uint8_t*)0xd7a4204bce6f59c1 = t325;

    // 0xd7a4204bce6f59ef: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t326;
    *(uint8_t*)0xd7a4204bce6f59c1 = t326;

    // 0xd7a4204bce6f59f1: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t327;
    *(uint8_t*)0xd7a4204bce6f59c1 = t327;

    // 0xd7a4204bce6f59f3: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t328;
    *(uint8_t*)0xd7a4204bce6f59c1 = t328;

    // 0xd7a4204bce6f59f5: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t329;
    *(uint8_t*)0xd7a4204bce6f59c1 = t329;

    // 0xd7a4204bce6f59f7: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t330;
    *(uint8_t*)0xd7a4204bce6f59c1 = t330;

    // 0xd7a4204bce6f59f9: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t331;
    *(uint8_t*)0xd7a4204bce6f59c1 = t331;

    // 0xd7a4204bce6f59fb: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t332;
    *(uint8_t*)0xd7a4204bce6f59c1 = t332;

    // 0xd7a4204bce6f59fd: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t333;
    *(uint8_t*)0xd7a4204bce6f59c1 = t333;

    // 0xd7a4204bce6f59ff: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t334;
    *(uint8_t*)0xd7a4204bce6f59c1 = t334;

    // 0xd7a4204bce6f5a01: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t335;
    *(uint8_t*)0xd7a4204bce6f59c1 = t335;

    // 0xd7a4204bce6f5a03: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t336;
    *(uint8_t*)0xd7a4204bce6f59c1 = t336;

    // 0xd7a4204bce6f5a05: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t337;
    *(uint8_t*)0xd7a4204bce6f59c1 = t337;

    // 0xd7a4204bce6f5a07: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t338;
    *(uint8_t*)0xd7a4204bce6f59c1 = t338;

    // 0xd7a4204bce6f5a09: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t339;
    *(uint8_t*)0xd7a4204bce6f59c1 = t339;

    // 0xd7a4204bce6f5a0b: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t340;
    *(uint8_t*)0xd7a4204bce6f59c1 = t340;

    // 0xd7a4204bce6f5a0d: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t341;
    *(uint8_t*)0xd7a4204bce6f59c1 = t341;

    // 0xd7a4204bce6f5a0f: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t342;
    *(uint8_t*)0xd7a4204bce6f59c1 = t342;

    // 0xd7a4204bce6f5a11: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t343;
    *(uint8_t*)0xd7a4204bce6f59c1 = t343;

    // 0xd7a4204bce6f5a13: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t344;
    *(uint8_t*)0xd7a4204bce6f59c1 = t344;

    // 0xd7a4204bce6f5a15: add byte ptr [rax], al
    *(uint8_t*)0xd7a4204bce6f59c1 = t345;
    *(uint8_t*)0xd7a4204bce6f59c1 = t345;
```
