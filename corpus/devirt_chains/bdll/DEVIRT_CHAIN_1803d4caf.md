# Devirtualized pseudocode — chain bdll_1803d4caf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d4caf` |
| seed | `0x44a1795bb4c47115` |
| insns_emulated | `3501` |
| expected_insns | `871` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x256026c44e20e06c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 861 |
| raw mem_writes | 6204 |
| stmts after lifting | 2099 |
| constant-only writes before fold | 1310 |
| constant-only writes after fold  | 1310 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 717 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x256026c44e20e06e
```

## CSE common sub-expressions

```
    t1 = (v2940 - v2807)
    t2 = (v2944 - v2933)
    t3 = (v2960 + v2952)
    t4 = (v2933 + v2807)
    t5 = (v3000 + v2983)
    t6 = (v3217 - v3077)
    t7 = (v3219 + v3210)
    t8 = (v3235 + v3227)
    t9 = (v5448 - v5441)
   t10 = (v5458 + v5450)
   t11 = (v5543 + v5537)
   t12 = (v5621 - v5614)
   t13 = (v5614 + v5646)
   t14 = (v5660 - v5652)
   t15 = (v5646 + v5670)
   t16 = (v5650 - v5674)
   t17 = (v5690 - v5652)
   t18 = (v5692 - v5670)
   t19 = (v5670 + v5652)
   t20 = (v5732 - v5748)
   t21 = (v5740 + v5748)
   t22 = zext<?>(v5808)
   t23 = (v5830 >> 0x15)
   t24 = (v5782 + v2807)
   t25 = (v5865 - v5846)
   t26 = (v5867 + v5875)
   t27 = zext<?>(v5918)
   t28 = zext<?>(v5921)
   t29 = zext<?>(v5929)
   t30 = zext<?>(v5937)
   t31 = (v5945 >> 0x16)
   t32 = zext<?>(v5963)
   t33 = zext<?>(v5966)
   t34 = zext<?>(v6018)
   t35 = zext<?>(v6042)
   t36 = (v6034 << 0x16)
   t37 = (v5938 | v6050)
   t38 = (v5791 >> 0x2b)
   t39 = (v6073 >> 0x2c)
   t40 = concat(0x0, (((~(v6112) & ~(v6116)) == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v6151)
   t42 = zext<?>(v6230)
   t43 = zext<?>(v6239)
   t44 = (v6256 & v6057)
   t45 = (v6258 - v6265)
   t46 = (v6267 - v5912)
   t47 = (v6275 + v6283)
   t48 = (v6248 << 0x2c)
   t49 = (v6285 + v6293)
   t50 = (v5912 + v6265)
   t51 = -(v6328)
   t52 = (v6318 + v6328)
   t53 = (v6348 + v6340)
   t54 = (v6450 - v6392)
   t55 = concat(extract<63:8>(v6364), 0x1)
   t56 = concat(extract<63:8>(v6364), 0x0)
   t57 = (v6569 + v6392)
   t58 = (v7027 * v7161)
   t59 = (v7167 >> 0x20)
   t60 = (v7176 >> 0x3c)
   t61 = (v7169 >> (zext<64>(extract<7:0>(v7178)) & 0x3f))
   t62 = (v7185 ^ v7163)
   t63 = (v7192 * v7161)
   t64 = (v7199 ^ v7157)
   t65 = (v7210 * v7203)
   t66 = -(v7212)
   t67 = (v7228 * v7203)
   t68 = -(v7230)
   t69 = (v7246 * v7203)
   t70 = -(v7248)
   t71 = (v7264 * v7203)
   t72 = (v7270 ^ v7157)
   t73 = (v7272 ^ v7266)
   t74 = (v7286 * v7203)
   t75 = (v7292 - v7288)
   t76 = extract<63:56>(v2059)
   t77 = extract<55:48>(v2059)
   t78 = extract<47:40>(v2059)
   t79 = extract<39:32>(v2059)
   t80 = extract<31:24>(v2059)
   t81 = extract<23:16>(v2059)
   t82 = extract<15:8>(v2059)
   t83 = extract<63:56>(v2050)
   t84 = extract<55:48>(v2050)
   t85 = extract<47:40>(v2050)
   t86 = extract<39:32>(v2050)
   t87 = extract<31:24>(v2050)
   t88 = extract<23:16>(v2050)
   t89 = extract<15:8>(v2050)
   t90 = extract<63:56>(v2056)
   t91 = extract<55:48>(v2056)
   t92 = extract<47:40>(v2056)
   t93 = extract<39:32>(v2056)
   t94 = extract<31:24>(v2056)
   t95 = extract<23:16>(v2056)
   t96 = extract<15:8>(v2056)
   t97 = extract<63:56>(v2048)
   t98 = extract<55:48>(v2048)
   t99 = extract<47:40>(v2048)
  t100 = extract<39:32>(v2048)
  t101 = extract<31:24>(v2048)
  t102 = extract<23:16>(v2048)
  t103 = extract<15:8>(v2048)
  t104 = extract<63:56>(v2049)
  t105 = extract<55:48>(v2049)
  t106 = extract<47:40>(v2049)
  t107 = extract<39:32>(v2049)
  t108 = extract<31:24>(v2049)
  t109 = extract<23:16>(v2049)
  t110 = extract<15:8>(v2049)
  t111 = extract<63:56>(v2055)
  t112 = extract<55:48>(v2055)
  t113 = extract<47:40>(v2055)
  t114 = extract<39:32>(v2055)
  t115 = extract<31:24>(v2055)
  t116 = extract<23:16>(v2055)
  t117 = extract<15:8>(v2055)
  t118 = extract<63:56>(v2054)
  t119 = extract<55:48>(v2054)
  t120 = extract<47:40>(v2054)
  t121 = extract<39:32>(v2054)
  t122 = extract<31:24>(v2054)
  t123 = extract<23:16>(v2054)
  t124 = extract<15:8>(v2054)
  t125 = extract<63:56>(v2051)
  t126 = extract<55:48>(v2051)
  t127 = extract<47:40>(v2051)
  t128 = extract<39:32>(v2051)
  t129 = extract<31:24>(v2051)
  t130 = extract<23:16>(v2051)
  t131 = extract<15:8>(v2051)
  t132 = extract<63:56>(v2247)
  t133 = extract<55:48>(v2247)
  t134 = extract<47:40>(v2247)
  t135 = extract<39:32>(v2247)
  t136 = extract<31:24>(v2247)
  t137 = extract<23:16>(v2247)
  t138 = extract<15:8>(v2247)
  t139 = extract<63:56>(v2058)
  t140 = extract<55:48>(v2058)
  t141 = extract<47:40>(v2058)
  t142 = extract<39:32>(v2058)
  t143 = extract<31:24>(v2058)
  t144 = extract<23:16>(v2058)
  t145 = extract<15:8>(v2058)
  t146 = extract<63:56>(v2053)
  t147 = extract<55:48>(v2053)
  t148 = extract<47:40>(v2053)
  t149 = extract<39:32>(v2053)
  t150 = extract<31:24>(v2053)
  t151 = extract<23:16>(v2053)
  t152 = extract<15:8>(v2053)
  t153 = extract<63:56>(v2057)
  t154 = extract<55:48>(v2057)
  t155 = extract<47:40>(v2057)
  t156 = extract<39:32>(v2057)
  t157 = extract<31:24>(v2057)
  t158 = extract<23:16>(v2057)
  t159 = extract<15:8>(v2057)
  t160 = extract<63:56>(v2807)
  t161 = extract<55:48>(v2807)
  t162 = extract<47:40>(v2807)
  t163 = extract<39:32>(v2807)
  t164 = extract<31:24>(v2807)
  t165 = extract<23:16>(v2807)
  t166 = extract<15:8>(v2807)
  t167 = extract<63:56>(v3019)
  t168 = extract<55:48>(v3019)
  t169 = extract<47:40>(v3019)
  t170 = extract<39:32>(v3019)
  t171 = extract<31:24>(v3019)
  t172 = extract<23:16>(v3019)
  t173 = extract<15:8>(v3019)
  t174 = extract<63:56>(v3550)
  t175 = extract<55:48>(v3550)
  t176 = extract<47:40>(v3550)
  t177 = extract<39:32>(v3550)
  t178 = extract<31:24>(v3550)
  t179 = extract<23:16>(v3550)
  t180 = extract<15:8>(v3550)
  t181 = extract<63:56>(v4064)
  t182 = extract<55:48>(v4064)
  t183 = extract<47:40>(v4064)
  t184 = extract<39:32>(v4064)
  t185 = extract<31:24>(v4064)
  t186 = extract<23:16>(v4064)
  t187 = extract<15:8>(v4064)
  t188 = extract<63:56>(v4077)
  t189 = extract<55:48>(v4077)
  t190 = extract<47:40>(v4077)
  t191 = extract<39:32>(v4077)
  t192 = extract<31:24>(v4077)
  t193 = extract<23:16>(v4077)
  t194 = extract<15:8>(v4077)
  t195 = extract<63:56>(v4090)
  t196 = extract<55:48>(v4090)
  t197 = extract<47:40>(v4090)
  t198 = extract<39:32>(v4090)
  t199 = extract<31:24>(v4090)
  t200 = extract<23:16>(v4090)
  t201 = extract<15:8>(v4090)
  t202 = extract<63:56>(v4103)
  t203 = extract<55:48>(v4103)
  t204 = extract<47:40>(v4103)
  t205 = extract<39:32>(v4103)
  t206 = extract<31:24>(v4103)
  t207 = extract<23:16>(v4103)
  t208 = extract<15:8>(v4103)
  t209 = extract<63:56>(v4116)
  t210 = extract<55:48>(v4116)
  t211 = extract<47:40>(v4116)
  t212 = extract<39:32>(v4116)
  t213 = extract<31:24>(v4116)
  t214 = extract<23:16>(v4116)
  t215 = extract<15:8>(v4116)
  t216 = extract<63:56>(v5551)
  t217 = extract<55:48>(v5551)
  t218 = extract<47:40>(v5551)
  t219 = extract<39:32>(v5551)
  t220 = extract<31:24>(v5551)
  t221 = extract<23:16>(v5551)
  t222 = extract<15:8>(v5551)
  t223 = extract<31:0>(v5791)
  t224 = extract<63:56>(v5846)
  t225 = extract<55:48>(v5846)
  t226 = extract<47:40>(v5846)
  t227 = extract<39:32>(v5846)
  t228 = extract<31:24>(v5846)
  t229 = extract<23:16>(v5846)
  t230 = extract<15:8>(v5846)
  t231 = extract<63:56>(v5877)
  t232 = extract<55:48>(v5877)
  t233 = extract<47:40>(v5877)
  t234 = extract<39:32>(v5877)
  t235 = extract<31:24>(v5877)
  t236 = extract<23:16>(v5877)
  t237 = extract<15:8>(v5877)
  t238 = (v5918 & 0x3fffff)
  t239 = (v5808 & 0x3fffff)
  t240 = extract<31:0>(v5947)
  t241 = (extract<31:0>(v5947) & 0x3fffff)
  t242 = (v5963 & 0x3fffff)
  t243 = (0x3fffff & v5963)
  t244 = (v5966 - v6018)
  t245 = extract<31:0>(v6118)
  t246 = extract<31:0>(v6089)
  t247 = (v6230 + v6151)
  t248 = extract<63:56>(v6491)
  t249 = extract<55:48>(v6491)
  t250 = extract<47:40>(v6491)
  t251 = extract<39:32>(v6491)
  t252 = extract<31:24>(v6491)
  t253 = extract<23:16>(v6491)
  t254 = extract<15:8>(v6491)
  t255 = extract<63:56>(v5772)
  t256 = extract<55:48>(v5772)
  t257 = extract<47:40>(v5772)
  t258 = extract<39:32>(v5772)
  t259 = extract<31:24>(v5772)
  t260 = extract<23:16>(v5772)
  t261 = extract<15:8>(v5772)
  t262 = extract<63:56>(v6364)
  t263 = extract<55:48>(v6364)
  t264 = extract<47:40>(v6364)
  t265 = extract<39:32>(v6364)
  t266 = extract<31:24>(v6364)
  t267 = extract<23:16>(v6364)
  t268 = extract<15:8>(v6364)
  t269 = extract<63:56>(v6575)
  t270 = extract<55:48>(v6575)
  t271 = extract<47:40>(v6575)
  t272 = extract<39:32>(v6575)
  t273 = extract<31:24>(v6575)
  t274 = extract<23:16>(v6575)
  t275 = extract<15:8>(v6575)
  t276 = extract<63:56>(v7033)
  t277 = extract<55:48>(v7033)
  t278 = extract<47:40>(v7033)
  t279 = extract<39:32>(v7033)
  t280 = extract<31:24>(v7033)
  t281 = extract<23:16>(v7033)
  t282 = extract<15:8>(v7033)
  t283 = extract<63:56>(v7037)
  t284 = extract<55:48>(v7037)
  t285 = extract<47:40>(v7037)
  t286 = extract<39:32>(v7037)
  t287 = extract<31:24>(v7037)
  t288 = extract<23:16>(v7037)
  t289 = extract<15:8>(v7037)
  t290 = extract<63:56>(v7053)
  t291 = extract<55:48>(v7053)
  t292 = extract<47:40>(v7053)
  t293 = extract<39:32>(v7053)
  t294 = extract<31:24>(v7053)
  t295 = extract<23:16>(v7053)
  t296 = extract<15:8>(v7053)
  t297 = extract<63:56>(v7011)
  t298 = extract<55:48>(v7011)
  t299 = extract<47:40>(v7011)
  t300 = extract<39:32>(v7011)
  t301 = extract<31:24>(v7011)
  t302 = extract<23:16>(v7011)
  t303 = extract<15:8>(v7011)
  t304 = extract<63:56>(v7045)
  t305 = extract<55:48>(v7045)
  t306 = extract<47:40>(v7045)
  t307 = extract<39:32>(v7045)
  t308 = extract<31:24>(v7045)
  t309 = extract<23:16>(v7045)
  t310 = extract<15:8>(v7045)
  t311 = extract<7:0>(v7288)
  t312 = (0x2 * extract<7:0>(v7288))
  t313 = (0x3 * extract<7:0>(v7288))
  t314 = (0x4 * extract<7:0>(v7288))
  t315 = (0x5 * extract<7:0>(v7288))
  t316 = (0x6 * extract<7:0>(v7288))
  t317 = (0x7 * extract<7:0>(v7288))
  t318 = (0x8 * extract<7:0>(v7288))
  t319 = (0x9 * extract<7:0>(v7288))
  t320 = (0xa * extract<7:0>(v7288))
  t321 = (0xb * extract<7:0>(v7288))
  t322 = (0xc * extract<7:0>(v7288))
  t323 = (0xd * extract<7:0>(v7288))
  t324 = (0xe * extract<7:0>(v7288))
  t325 = (0xf * extract<7:0>(v7288))
  t326 = (0x10 * extract<7:0>(v7288))
  t327 = (0x11 * extract<7:0>(v7288))
  t328 = (0x12 * extract<7:0>(v7288))
  t329 = (0x13 * extract<7:0>(v7288))
  t330 = (0x14 * extract<7:0>(v7288))
  t331 = (0x15 * extract<7:0>(v7288))
  t332 = (0x16 * extract<7:0>(v7288))
  t333 = (0x17 * extract<7:0>(v7288))
  t334 = (0x18 * extract<7:0>(v7288))
  t335 = (0x19 * extract<7:0>(v7288))
  t336 = (0x1a * extract<7:0>(v7288))
  t337 = (0x1b * extract<7:0>(v7288))
  t338 = (0x1c * extract<7:0>(v7288))
  t339 = (0x1d * extract<7:0>(v7288))
  t340 = (0x1e * extract<7:0>(v7288))
  t341 = (0x1f * extract<7:0>(v7288))
  t342 = (0x20 * extract<7:0>(v7288))
  t343 = (0x21 * extract<7:0>(v7288))
  t344 = (0x22 * extract<7:0>(v7288))
  t345 = (0x23 * extract<7:0>(v7288))
  t346 = (0x24 * extract<7:0>(v7288))
  t347 = (0x25 * extract<7:0>(v7288))
  t348 = (0x26 * extract<7:0>(v7288))
  t349 = (0x27 * extract<7:0>(v7288))
  t350 = (0x28 * extract<7:0>(v7288))
  t351 = (0x29 * extract<7:0>(v7288))
  t352 = (0x2a * extract<7:0>(v7288))
  t353 = (0x2b * extract<7:0>(v7288))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b13c6d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815f0142: mov rbp, rsp
    rbp = v2783;

    // 0x1815f014c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1815f0154: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1815f0166: mov rax, rdx
    rax = v2805;

    // 0x1815f0173: mov r8, rdx
    r8 = v2805;

    // 0x1815f0176: mov r9, rdx
    r9 = v2805;

    // 0x1815f018b: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x1815f0197: or r8, rcx
    r8 = v2822;

    // 0x1815f01c1: mov rbx, rcx
    rbx = v2925;

    // 0x1815f01d8: mov rax, rcx
    rax = v2929;

    // 0x1815f01db: mov r10, rcx
    r10 = v2929;

    // 0x1815f01de: sub rax, rsi
    rax = t1;

    // 0x1815f01e1: sub rax, r11
    rax = t2;

    // 0x1815f01ee: add rcx, rax
    rcx = t3;

    // 0x1815f01f1: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1815f01fd: imul rcx, rbx
    rcx = v2962;

    // 0x1815f0201: mov r14, rbx
    r14 = v2927;

    // 0x1815f0208: add r11, rsi
    r11 = t4;

    // 0x1815f020f: add r11, rcx
    r11 = t5;

    // 0x1815f0226: mov rcx, r10
    rcx = v2942;

    // 0x1815f0239: mov rcx, r10
    rcx = v2942;

    // 0x1815f023c: mov rbx, r10
    rbx = v2942;

    // 0x1815f0242: imul rcx, r14
    rcx = v3079;

    // 0x1815f025e: mov r11, r10
    r11 = v3119;

    // 0x1815f0291: or r10, r11
    r10 = v3121;

    // 0x1815f0294: imul r10, rdx
    r10 = v3067;

    // 0x1815f02ac: mov rcx, rsi
    rcx = v2807;

    // 0x1815f02af: sub rcx, rbx
    rcx = t6;

    // 0x1815f02b2: add rcx, rax
    rcx = t7;

    // 0x1815f02bf: add r8, rcx
    r8 = t8;

    // 0x1815f02cc: mov rbx, r9
    rbx = v2831;

    // 0x1815f02cf: mov r10, r9
    r10 = v2831;

    // 0x1815f02d2: xor r10, rsi
    r10 = v3245;

    // 0x1815f02d9: mov rdx, r10
    rdx = v3258;

    // 0x1815f02e6: mov r9, r10
    r9 = v3258;

    // 0x1815f0304: mov r10, rbx
    r10 = v3247;

    // 0x1815f0307: mov r14, rbx
    r14 = v3247;

    // 0x1815f030a: xor r10, rsi
    r10 = v3319;

    // 0x1815f0311: mov rdx, r10
    rdx = v3332;

    // 0x1815f0318: mov rbx, r10
    rbx = v3332;

    // 0x1815f0346: mov rbx, r14
    rbx = v3323;

    // 0x1815f0349: mov r15, r14
    r15 = v3323;

    // 0x1815f034c: xor rbx, r10
    rbx = v3393;

    // 0x1815f0353: mov rdx, rbx
    rdx = v3406;

    // 0x1815f035a: mov r14, rbx
    r14 = v3406;

    // 0x1815f0388: mov r14, r15
    r14 = v3397;

    // 0x1815f038b: mov r13, r15
    r13 = v3397;

    // 0x1815f0392: xor r14, rbx
    r14 = v3466;

    // 0x1815f0399: mov rdx, r14
    rdx = v3490;

    // 0x1815f03a0: mov r15, r14
    r15 = v3490;

    // 0x1815f03c4: imul r8, qword ptr [rbp - 0x40]
    r8 = v3237;

    // 0x1815f03df: mov r14, r13
    r14 = v3470;

    // 0x1815f03e2: xor r14, r10
    r14 = v3581;

    // 0x1815f03e9: mov rdx, r14
    rdx = v3592;

    // 0x1815f03f0: mov r15, r14
    r15 = v3592;

    // 0x1815f041e: mov r13, rax
    r13 = v3657;

    // 0x1815f0428: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1815f043a: mov rbx, rsi
    rbx = v3677;

    // 0x1815f0444: mov rdx, rbx
    rdx = v3690;

    // 0x1815f0451: mov r9, rbx
    r9 = v3690;

    // 0x1815f046b: mov r14, rsi
    r14 = v3677;

    // 0x1815f0475: mov rdx, r14
    rdx = v3758;

    // 0x1815f047c: mov r15, r12
    r15 = v2673;

    // 0x1815f047f: mov r12, r14
    r12 = v3758;

    // 0x1815f04a4: mov rbx, rsi
    rbx = v3677;

    // 0x1815f04ae: mov rdx, rbx
    rdx = v3826;

    // 0x1815f04b5: mov r14, rbx
    r14 = v3826;

    // 0x1815f04cf: mov rdx, rcx
    rdx = v3861;

    // 0x1815f04f0: mov r9, rcx
    r9 = v3901;

    // 0x1815f050c: mov r8, qword ptr [rbp - 0x58]
    r8 = v2927;

    // 0x1815f0521: sub rbx, r11
    rbx = v3971;

    // 0x1815f0524: imul rbx, rcx
    rbx = v3973;

    // 0x1815f0528: mov rcx, rdx
    rcx = v3868;

    // 0x1815f053c: mov r14, rsi
    r14 = v3677;

    // 0x1815f0546: mov rdx, r14
    rdx = v4007;

    // 0x1815f054d: mov r13, r14
    r13 = v4007;

    // 0x1815f0561: mov rdx, qword ptr [r15]
    rdx = v2710;

    // 0x1815f0568: mov rdx, qword ptr [r15 + 0x38]
    rdx = v2050;

    // 0x1815f0570: mov rdx, qword ptr [r15 + 0x78]
    rdx = v2048;

    // 0x1815f057b: mov rdx, qword ptr [r15 + 0x80]
    rdx = v2049;

    // 0x1815f0586: mov rdx, qword ptr [r15 + 0xa0]
    rdx = v2055;

    // 0x1815f0594: mov rdi, qword ptr [r15 + 0xb8]
    rdi = v2054;

    // 0x1815f05b0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2876;

    // 0x1815f05b4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3087;

    // 0x1815f05c3: mov rdi, r8
    rdi = v3951;

    // 0x1815f05eb: mov r10, rdx
    r10 = v4210;

    // 0x1815f05fc: mov r8, rsi
    r8 = v3677;

    // 0x1815f0606: mov rdx, r8
    rdx = v4241;

    // 0x1815f060d: mov r9, r8
    r9 = v4241;

    // 0x1815f0624: add rbx, r11
    rbx = v3981;

    // 0x1815f0641: mov rdi, rsi
    rdi = v3677;

    // 0x1815f0644: mov r9, rsi
    r9 = v3677;

    // 0x1815f064e: mov rdx, r9
    rdx = v4331;

    // 0x1815f0655: mov r11, qword ptr [rbp - 0x10]
    r11 = v2867;

    // 0x1815f0660: mov rsi, r9
    rsi = v4331;

    // 0x1815f066a: shr rsi, cl
    rsi = v4367;

    // 0x1815f0671: add r15, rbx
    r15 = v4292;

    // 0x1815f0685: mov r9, rdi
    r9 = v4320;

    // 0x1815f0688: mov rbx, rdi
    rbx = v4320;

    // 0x1815f0692: mov rdx, r9
    rdx = v4419;

    // 0x1815f0699: mov r10, r9
    r10 = v4419;

    // 0x1815f06cb: imul rdx, rcx
    rdx = v4476;

    // 0x1815f06cf: mov r14, rdx
    r14 = v4497;

    // 0x1815f06ee: mov r11, rdx
    r11 = v4538;

    // 0x1815f0702: mov r9, rbx
    r9 = v4410;

    // 0x1815f070c: mov rdx, r9
    rdx = v4564;

    // 0x1815f0713: mov r10, r9
    r10 = v4564;

    // 0x1815f0749: mov r9, rbx
    r9 = v4410;

    // 0x1815f074c: mov r13, rbx
    r13 = v4410;

    // 0x1815f075a: mov rdx, r9
    rdx = v4655;

    // 0x1815f0761: mov r10, r9
    r10 = v4655;

    // 0x1815f0778: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3397;

    // 0x1815f077c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3019;

    // 0x1815f07b6: mov r9, r13
    r9 = v4635;

    // 0x1815f07c0: mov rdx, r9
    rdx = v4776;

    // 0x1815f07c7: mov rdi, r9
    rdi = v4776;

    // 0x1815f07de: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3189;

    // 0x1815f07f3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3550;

    // 0x1815f080c: mov rax, rdi
    rax = v4843;

    // 0x1815f082c: mov r10, r12
    r10 = v4830;

    // 0x1815f082f: xor r10, r9
    r10 = v4889;

    // 0x1815f0836: mov rdx, r10
    rdx = v4900;

    // 0x1815f083d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2867;

    // 0x1815f0847: mov r8, r10
    r8 = v4900;

    // 0x1815f0861: mov r11, r12
    r11 = v4830;

    // 0x1815f0864: xor r11, r10
    r11 = v4959;

    // 0x1815f086b: mov rdx, r11
    rdx = v4970;

    // 0x1815f0872: mov r13, r11
    r13 = v4970;

    // 0x1815f0897: mov r10, r12
    r10 = v4830;

    // 0x1815f089a: xor r10, r9
    r10 = v5025;

    // 0x1815f08a1: mov rdx, r10
    rdx = v5036;

    // 0x1815f08a8: mov r11, r10
    r11 = v5036;

    // 0x1815f08e7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3119;

    // 0x1815f08f0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4497;

    // 0x1815f08f7: lea r8, [rdi + r14]
    r8 = v5140;

    // 0x1815f0913: imul r9, r10
    r9 = v5154;

    // 0x1815f092a: mov rdx, r12
    rdx = v4830;

    // 0x1815f092d: xor rdx, rsi
    rdx = v5195;

    // 0x1815f0934: mov r10, rdx
    r10 = v5206;

    // 0x1815f093b: mov r11, rdx
    r11 = v5206;

    // 0x1815f096d: mov rbx, rdx
    rbx = v5273;

    // 0x1815f097a: mov r10, r12
    r10 = v4830;

    // 0x1815f097d: xor r10, rsi
    r10 = v5282;

    // 0x1815f0984: mov rdx, r10
    rdx = v5293;

    // 0x1815f098b: mov r11, r10
    r11 = v5293;

    // 0x1815f09a8: sub r11, r14
    r11 = v5352;

    // 0x1815f09cf: mov r10, rbx
    r10 = v5280;

    // 0x1815f09d6: add rcx, rax
    rcx = v5404;

    // 0x1815f09e7: mov r9, qword ptr [rbp - 0x10]
    r9 = v2867;

    // 0x1815f09ee: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4064;

    // 0x1815f09f2: sub rdx, rax
    rdx = t9;

    // 0x1815f09ff: add rcx, rdx
    rcx = t10;

    // 0x1815f0a02: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4210;

    // 0x1815f0a06: or rsi, qword ptr [rbp - 0x50]
    rsi = v3953;

    // 0x1815f0a0a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5162;

    // 0x1815f0a0e: mov rdx, rbx
    rdx = v5477;

    // 0x1815f0a11: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4484;

    // 0x1815f0a1c: mov r8, qword ptr [rbp - 0x20]
    r8 = v5107;

    // 0x1815f0a20: or rdx, r8
    rdx = v5483;

    // 0x1815f0a23: or rdx, rsi
    rdx = v5503;

    // 0x1815f0a26: or rdx, r10
    rdx = v5510;

    // 0x1815f0a29: mov r14, r10
    r14 = v5412;

    // 0x1815f0a33: imul rdx, rcx
    rdx = v5460;

    // 0x1815f0a44: add rcx, rdx
    rcx = t11;

    // 0x1815f0a4b: mov rax, qword ptr [rbp - 0x68]
    rax = v3397;

    // 0x1815f0a64: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2833;

    // 0x1815f0a72: or rcx, rax
    rcx = v5582;

    // 0x1815f0a75: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4077;

    // 0x1815f0a7c: sub rdx, rcx
    rdx = t12;

    // 0x1815f0a7f: mov rax, rsi
    rax = v5470;

    // 0x1815f0a82: mov r11, rsi
    r11 = v5470;

    // 0x1815f0a89: imul rax, rdx
    rax = v5623;

    // 0x1815f0a8d: mov rsi, rdx
    rsi = v5623;

    // 0x1815f0a90: add rcx, rax
    rcx = t13;

    // 0x1815f0a93: mov r10, qword ptr [rbp - 0x70]
    r10 = v4410;

    // 0x1815f0a97: sub r10, rcx
    r10 = t14;

    // 0x1815f0a9a: imul r10, rdi
    r10 = v5662;

    // 0x1815f0a9e: add rax, r10
    rax = t15;

    // 0x1815f0aa1: sub rsi, rax
    rsi = t16;

    // 0x1815f0aa4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4116;

    // 0x1815f0aab: sub rdx, rcx
    rdx = t17;

    // 0x1815f0aae: sub rdx, r10
    rdx = t18;

    // 0x1815f0ab1: add r10, rcx
    r10 = t19;

    // 0x1815f0ab4: mov rax, rsi
    rax = v5682;

    // 0x1815f0abb: mov rcx, r8
    rcx = v5501;

    // 0x1815f0abe: sub rdx, rax
    rdx = v5700;

    // 0x1815f0ac1: sub rsi, rax
    rsi = v5682;

    // 0x1815f0ac4: add r10, rax
    r10 = v5708;

    // 0x1815f0ac7: imul rdx, rbx
    rdx = v5724;

    // 0x1815f0acb: sub rsi, rdx
    rsi = t20;

    // 0x1815f0ace: add r10, rdx
    r10 = t21;

    // 0x1815f0ad5: add r10, rsi
    r10 = v5760;

    // 0x1815f0ae8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4103;

    // 0x1815f0af3: lea r8d, [r12 + rsi]
    r8 = t22;

    // 0x1815f0af7: mov r13d, r8d
    r13 = t22;

    // 0x1815f0afa: sub r8d, eax
    r8 = t22;

    // 0x1815f0afd: mov rax, r12
    rax = v4830;

    // 0x1815f0b04: mov r15, rsi
    r15 = v5791;

    // 0x1815f0b07: shr r15, 0x15
    r15 = t23;

    // 0x1815f0b0e: add rdx, qword ptr [rbp - 0x80]
    rdx = t24;

    // 0x1815f0b16: mov rax, qword ptr [rbp - 0x60]
    rax = v4090;

    // 0x1815f0b1a: sub rax, rdx
    rax = t25;

    // 0x1815f0b27: add rax, rdx
    rax = t26;

    // 0x1815f0b2e: mov r9, rdi
    r9 = v5481;

    // 0x1815f0b31: or r9, rcx
    r9 = v5896;

    // 0x1815f0b37: imul r9, rax
    r9 = v5877;

    // 0x1815f0b41: mov edx, esi
    rdx = t27;

    // 0x1815f0b43: and edx, r14d
    rdx = t28;

    // 0x1815f0b46: and r13d, r14d
    r13 = t29;

    // 0x1815f0b49: and r8d, r14d
    r8 = t30;

    // 0x1815f0b4c: mov rax, rsi
    rax = v5791;

    // 0x1815f0b4f: shr rax, 0x16
    rax = t31;

    // 0x1815f0b53: mov r11, r12
    r11 = v4830;

    // 0x1815f0b5a: lea edi, [r11 + rax]
    rdi = t32;

    // 0x1815f0b5e: and eax, r14d
    rax = t33;

    // 0x1815f0b71: add edi, ecx
    rdi = t32;

    // 0x1815f0b73: mov edx, edi
    rdx = t32;

    // 0x1815f0b75: and edx, r14d
    rdx = t34;

    // 0x1815f0b78: sub edi, r15d
    rdi = t32;

    // 0x1815f0b7b: sub edi, ebx
    rdi = t32;

    // 0x1815f0b7d: and r14d, edi
    r14 = t35;

    // 0x1815f0b80: shl rdi, 0x16
    rdi = t36;

    // 0x1815f0b84: or r8, rdi
    r8 = t37;

    // 0x1815f0b87: mov r13, r12
    r13 = v4830;

    // 0x1815f0b8e: mov rdi, rsi
    rdi = v5791;

    // 0x1815f0b91: shr rsi, 0x2b
    rsi = t38;

    // 0x1815f0b98: shr rdi, 0x2c
    rdi = t39;

    // 0x1815f0ba5: seta r12b
    r12 = t40;

    // 0x1815f0bba: or eax, r12d
    rax = t41;

    // 0x1815f0bdd: add r13d, edi
    r13 = t42;

    // 0x1815f0be0: add r13d, eax
    r13 = t43;

    // 0x1815f0be3: sub r13d, edx
    r13 = t43;

    // 0x1815f0bf0: and rax, r8
    rax = t44;

    // 0x1815f0bf3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5846;

    // 0x1815f0bf7: sub rax, rdx
    rax = t45;

    // 0x1815f0bfa: sub rax, r9
    rax = t46;

    // 0x1815f0c07: add rax, rcx
    rax = t47;

    // 0x1815f0c0a: shl r13, 0x2c
    r13 = t48;

    // 0x1815f0c0e: add rax, r13
    rax = t49;

    // 0x1815f0c11: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5877;

    // 0x1815f0c18: add r9, rdx
    r9 = t50;

    // 0x1815f0c1b: mov r11, qword ptr [rbp - 0x28]
    r11 = v5162;

    // 0x1815f0c1f: imul rax, r11
    rax = v6300;

    // 0x1815f0c23: sub rcx, rax
    rcx = t51;

    // 0x1815f0c26: add r9, rax
    r9 = t52;

    // 0x1815f0c33: add rax, r9
    rax = t53;

    // 0x1815f0c36: mov r9, qword ptr [rbp - 0x90]
    r9 = v5412;

    // 0x1815f0c41: add rax, rcx
    rax = v6350;

    // 0x1815f0c4d: or rsi, qword ptr [rbp - 0xf8]
    rsi = v3165;

    // 0x1815f0c54: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3397;

    // 0x1815f0c58: mov r8, qword ptr [rbp - 0x70]
    r8 = v4410;

    // 0x1815f0c5f: mov rdx, r9
    rdx = v6358;

    // 0x1815f0c62: mov r14, r9
    r14 = v6358;

    // 0x1815f0c65: mov r13, qword ptr [rbp - 0x20]
    r13 = v5107;

    // 0x1815f0c69: or rdx, r13
    rdx = v6406;

    // 0x1815f0c6c: or rsi, r11
    rsi = v6326;

    // 0x1815f0c6f: or rsi, rdx
    rsi = v6415;

    // 0x1815f0c72: imul rsi, rdi
    rsi = v6394;

    // 0x1815f0c76: mov r9, qword ptr [rbp - 0x58]
    r9 = v4186;

    // 0x1815f0c84: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x1815f0c88: sub rdi, r8
    rdi = t54;

    // 0x1815f0c97: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3771;

    // 0x1815f0c9e: mov r15, qword ptr [rbp - 0x40]
    r15 = v5418;

    // 0x1815f0ca6: mov r9, qword ptr [rbp - 0x48]
    r9 = v5551;

    // 0x1815f0cc4: setne al
    rax = t55;

    // 0x1815f0cc7: or al, bl
    rax = t55;

    // 0x1815f0cc9: and al, cl
    rax = t56;

    // 0x1815f0cce: or rax, qword ptr [rbp - 0x50]
    rax = v5483;

    // 0x1815f0cd2: or rax, rdx
    rax = v6555;

    // 0x1815f0cd5: imul rax, rdi
    rax = v6452;

    // 0x1815f0cd9: mov rdx, r8
    rdx = v6392;

    // 0x1815f0cdc: add rax, r8
    rax = t57;

    // 0x1815f0ce1: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4129;

    // 0x1815f0ce8: sub rdx, rsi
    rdx = v6573;

    // 0x1815f0ceb: sbb rcx, rcx
    rcx = v6583;

    // 0x1815f0d00: add rax, rcx
    rax = v6619;

    // 0x1815f0d0f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4538;

    // 0x1815f0d1c: mov rcx, rdx
    rcx = v6592;

    // 0x1815f0d23: add rcx, rsi
    rcx = v6590;

    // 0x1815f0d3a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4051;

    // 0x1815f0d3e: mov rax, rdx
    rax = v6704;

    // 0x1815f0d41: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4813;

    // 0x1815f0d48: sub rax, rsi
    rax = v6706;

    // 0x1815f0d63: add rcx, rsi
    rcx = v6708;

    // 0x1815f0d7a: mov r10, qword ptr [rbp - 0x100]
    r10 = v2970;

    // 0x1815f0d81: mov rcx, rdx
    rcx = v6704;

    // 0x1815f0da6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3657;

    // 0x1815f0dc9: add rcx, rdx
    rcx = v6817;

    // 0x1815f0dcc: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6819;

    // 0x1815f0de1: imul rsi, qword ptr [rbp - 0x30]
    rsi = v6841;

    // 0x1815f0dfa: sub rdx, rdi
    rdx = v6853;

    // 0x1815f0e0a: imul r8, r11
    r8 = v6885;

    // 0x1815f0e22: add rax, r10
    rax = v6770;

    // 0x1815f0e2b: add rax, rdi
    rax = v6935;

    // 0x1815f0e31: add rax, r9
    rax = v6951;

    // 0x1815f0e4b: pop rbp
    rbp = v2057;

    // 0x1803ec455: mov rsp, r12
    rsp = v6476;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6491;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5772;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6364;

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
    rax = v6442;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6575;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800e6589: mov rdi, rdx
    rdi = v7027;

    // 0x1800e658c: mov rsi, rcx
    rsi = v7025;

    // 0x1800e6599: imul rdx, rax
    rdx = t58;

    // 0x1800e659d: mov r14, rdx
    r14 = v7163;

    // 0x1800e65a0: shr r14, 0x20
    r14 = t59;

    // 0x1800e65a4: mov rcx, rdx
    rcx = v7163;

    // 0x1800e65a7: shr rcx, 0x3c
    rcx = t60;

    // 0x1800e65ab: shr r14, cl
    r14 = t61;

    // 0x1800e65ae: xor r14, rdx
    r14 = t62;

    // 0x1800e65b1: imul r14, rax
    r14 = t63;

    // 0x1800e65b5: xor r14, rdi
    r14 = t64;

    // 0x1800e65c2: imul rax, r14
    rax = t65;

    // 0x1800e65cd: neg rax
    rax = t66;

    // 0x1800e65d0: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800e65de: imul rax, r14
    rax = t67;

    // 0x1800e65e9: neg rax
    rax = t68;

    // 0x1800e65ec: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e65fa: imul rax, r14
    rax = t69;

    // 0x1800e6605: neg rax
    rax = t70;

    // 0x1800e6608: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1800e6616: imul rax, r14
    rax = t71;

    // 0x1800e6624: xor r8, rdi
    r8 = t72;

    // 0x1800e6627: xor r8, rax
    r8 = t73;

    // 0x1800e6634: imul rax, r14
    rax = t74;

    // 0x1800e663f: sub r9, rax
    r9 = t75;

    // 0x1800e6642: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t76;
    *(uint8_t*)0x7fff001fee4e = t77;
    *(uint8_t*)0x7fff001fee4d = t78;
    *(uint8_t*)0x7fff001fee4c = t79;
    *(uint8_t*)0x7fff001fee4b = t80;
    *(uint8_t*)0x7fff001fee4a = t81;
    *(uint8_t*)0x7fff001fee49 = t82;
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
    *(uint8_t*)0x7fff001fee7f = t83;
    *(uint8_t*)0x7fff001fee7e = t84;
    *(uint8_t*)0x7fff001fee7d = t85;
    *(uint8_t*)0x7fff001fee7c = t86;
    *(uint8_t*)0x7fff001fee7b = t87;
    *(uint8_t*)0x7fff001fee7a = t88;
    *(uint8_t*)0x7fff001fee79 = t89;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t90;
    *(uint8_t*)0x7fff001fee26 = t91;
    *(uint8_t*)0x7fff001fee25 = t92;
    *(uint8_t*)0x7fff001fee24 = t93;
    *(uint8_t*)0x7fff001fee23 = t94;
    *(uint8_t*)0x7fff001fee22 = t95;
    *(uint8_t*)0x7fff001fee21 = t96;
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
    *(uint8_t*)0x7fff001feebf = t97;
    *(uint8_t*)0x7fff001feebe = t98;
    *(uint8_t*)0x7fff001feebd = t99;
    *(uint8_t*)0x7fff001feebc = t100;
    *(uint8_t*)0x7fff001feebb = t101;
    *(uint8_t*)0x7fff001feeba = t102;
    *(uint8_t*)0x7fff001feeb9 = t103;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t104;
    *(uint8_t*)0x7fff001feec6 = t105;
    *(uint8_t*)0x7fff001feec5 = t106;
    *(uint8_t*)0x7fff001feec4 = t107;
    *(uint8_t*)0x7fff001feec3 = t108;
    *(uint8_t*)0x7fff001feec2 = t109;
    *(uint8_t*)0x7fff001feec1 = t110;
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
    *(uint8_t*)0x7fff001feee7 = t111;
    *(uint8_t*)0x7fff001feee6 = t112;
    *(uint8_t*)0x7fff001feee5 = t113;
    *(uint8_t*)0x7fff001feee4 = t114;
    *(uint8_t*)0x7fff001feee3 = t115;
    *(uint8_t*)0x7fff001feee2 = t116;
    *(uint8_t*)0x7fff001feee1 = t117;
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
    *(uint8_t*)0x7fff001feeff = t118;
    *(uint8_t*)0x7fff001feefe = t119;
    *(uint8_t*)0x7fff001feefd = t120;
    *(uint8_t*)0x7fff001feefc = t121;
    *(uint8_t*)0x7fff001feefb = t122;
    *(uint8_t*)0x7fff001feefa = t123;
    *(uint8_t*)0x7fff001feef9 = t124;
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
    *(uint8_t*)0x7fff001fef0f = t125;
    *(uint8_t*)0x7fff001fef0e = t126;
    *(uint8_t*)0x7fff001fef0d = t127;
    *(uint8_t*)0x7fff001fef0c = t128;
    *(uint8_t*)0x7fff001fef0b = t129;
    *(uint8_t*)0x7fff001fef0a = t130;
    *(uint8_t*)0x7fff001fef09 = t131;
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
    *(uint8_t*)0x7fff001fef37 = t132;
    *(uint8_t*)0x7fff001fef36 = t133;
    *(uint8_t*)0x7fff001fef35 = t134;
    *(uint8_t*)0x7fff001fef34 = t135;
    *(uint8_t*)0x7fff001fef33 = t136;
    *(uint8_t*)0x7fff001fef32 = t137;
    *(uint8_t*)0x7fff001fef31 = t138;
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
    *(uint8_t*)0x7fff001fef67 = t139;
    *(uint8_t*)0x7fff001fef66 = t140;
    *(uint8_t*)0x7fff001fef65 = t141;
    *(uint8_t*)0x7fff001fef64 = t142;
    *(uint8_t*)0x7fff001fef63 = t143;
    *(uint8_t*)0x7fff001fef62 = t144;
    *(uint8_t*)0x7fff001fef61 = t145;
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
    *(uint8_t*)0x7fff001fef7f = t146;
    *(uint8_t*)0x7fff001fef7e = t147;
    *(uint8_t*)0x7fff001fef7d = t148;
    *(uint8_t*)0x7fff001fef7c = t149;
    *(uint8_t*)0x7fff001fef7b = t150;
    *(uint8_t*)0x7fff001fef7a = t151;
    *(uint8_t*)0x7fff001fef79 = t152;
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
    *(uint8_t*)0x7fff001fefbf = t153;
    *(uint8_t*)0x7fff001fefbe = t154;
    *(uint8_t*)0x7fff001fefbd = t155;
    *(uint8_t*)0x7fff001fefbc = t156;
    *(uint8_t*)0x7fff001fefbb = t157;
    *(uint8_t*)0x7fff001fefba = t158;
    *(uint8_t*)0x7fff001fefb9 = t159;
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

    // 0x1803d4cc6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b13c7e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b13c8c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180b13ca1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1815f0141: push rbp
    *(uint8_t*)0x7fff001fee37 = t153;
    *(uint8_t*)0x7fff001fee36 = t154;
    *(uint8_t*)0x7fff001fee35 = t155;
    *(uint8_t*)0x7fff001fee34 = t156;
    *(uint8_t*)0x7fff001fee33 = t157;
    *(uint8_t*)0x7fff001fee32 = t158;
    *(uint8_t*)0x7fff001fee31 = t159;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815f017d: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2833;

    // 0x1815f0184: cmp rcx, rax
    *(bytes<0>*)<sym> = v2822;

    // 0x1815f019a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2876;

    // 0x1815f01a8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9e70ccaf85c8f1f3;

    // 0x1815f01ab: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1815f01bb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9e70ccaf85c8f1f4;

    // 0x1815f01f6: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2970;

    // 0x1815f0204: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2927;

    // 0x1815f020b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t160;
    *(uint8_t*)0x7fff001fedb6 = t161;
    *(uint8_t*)0x7fff001fedb5 = t162;
    *(uint8_t*)0x7fff001fedb4 = t163;
    *(uint8_t*)0x7fff001fedb3 = t164;
    *(uint8_t*)0x7fff001fedb2 = t165;
    *(uint8_t*)0x7fff001fedb1 = t166;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x1815f0212: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t167;
    *(uint8_t*)0x7fff001fedfe = t168;
    *(uint8_t*)0x7fff001fedfd = t169;
    *(uint8_t*)0x7fff001fedfc = t170;
    *(uint8_t*)0x7fff001fedfb = t171;
    *(uint8_t*)0x7fff001fedfa = t172;
    *(uint8_t*)0x7fff001fedf9 = t173;
    *(uint64_t*)0x7fff001fedf8 = v3019;

    // 0x1815f0246: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3087;

    // 0x1815f0257: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc46d9979dd05e0e;

    // 0x1815f0261: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3119;

    // 0x1815f026f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x46156d56c122d2d8;

    // 0x1815f0272: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1815f0283: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x46156d56c122d2d7;

    // 0x1815f028a: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3165;

    // 0x1815f029b: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3189;

    // 0x1815f038e: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3397;

    // 0x1815f03c9: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t174;
    *(uint8_t*)0x7fff001fee16 = t175;
    *(uint8_t*)0x7fff001fee15 = t176;
    *(uint8_t*)0x7fff001fee14 = t177;
    *(uint8_t*)0x7fff001fee13 = t178;
    *(uint8_t*)0x7fff001fee12 = t179;
    *(uint8_t*)0x7fff001fee11 = t180;
    *(uint64_t*)0x7fff001fee10 = v3550;

    // 0x1815f0411: cmp r15, rax
    *(bytes<0>*)<sym> = 0x807a823586f1ce9d;

    // 0x1815f0421: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3657;

    // 0x1815f04d2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x1d;
    *(uint8_t*)0x7fff001fed56 = 0xc1;
    *(uint8_t*)0x7fff001fed55 = 0xa1;
    *(uint8_t*)0x7fff001fed54 = 0x3c;
    *(uint8_t*)0x7fff001fed53 = 0x86;
    *(uint8_t*)0x7fff001fed52 = 0x5f;
    *(uint8_t*)0x7fff001fed51 = 0xc9;
    *(uint64_t*)0x7fff001fed50 = v3861;

    // 0x1815f04f3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x1c;
    *(uint8_t*)0x7fff001fed66 = 0x98;
    *(uint8_t*)0x7fff001fed65 = 0x69;
    *(uint8_t*)0x7fff001fed64 = 0x66;
    *(uint8_t*)0x7fff001fed63 = 0x26;
    *(uint8_t*)0x7fff001fed62 = 0xc3;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3901;

    // 0x1815f04fe: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x1815f0507: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0xba;

    // 0x1815f0513: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3953;

    // 0x1815f055a: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v3771;

    // 0x1815f0564: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xc2;
    *(uint8_t*)0x7fff001fedbe = 0x44;
    *(uint8_t*)0x7fff001fedbd = 0x1b;
    *(uint8_t*)0x7fff001fedbc = 0xce;
    *(uint8_t*)0x7fff001fedbb = 0x9;
    *(uint8_t*)0x7fff001fedba = 0x2d;
    *(uint8_t*)0x7fff001fedb9 = 0x8d;
    *(uint64_t*)0x7fff001fedb8 = v4051;

    // 0x1815f056c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t181;
    *(uint8_t*)0x7fff001fedee = t182;
    *(uint8_t*)0x7fff001feded = t183;
    *(uint8_t*)0x7fff001fedec = t184;
    *(uint8_t*)0x7fff001fedeb = t185;
    *(uint8_t*)0x7fff001fedea = t186;
    *(uint8_t*)0x7fff001fede9 = t187;
    *(uint64_t*)0x7fff001fede8 = v4064;

    // 0x1815f0574: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t188;
    *(uint8_t*)0x7fff001fed9e = t189;
    *(uint8_t*)0x7fff001fed9d = t190;
    *(uint8_t*)0x7fff001fed9c = t191;
    *(uint8_t*)0x7fff001fed9b = t192;
    *(uint8_t*)0x7fff001fed9a = t193;
    *(uint8_t*)0x7fff001fed99 = t194;
    *(uint64_t*)0x7fff001fed98 = v4077;

    // 0x1815f0582: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t195;
    *(uint8_t*)0x7fff001fedd6 = t196;
    *(uint8_t*)0x7fff001fedd5 = t197;
    *(uint8_t*)0x7fff001fedd4 = t198;
    *(uint8_t*)0x7fff001fedd3 = t199;
    *(uint8_t*)0x7fff001fedd2 = t200;
    *(uint8_t*)0x7fff001fedd1 = t201;
    *(uint64_t*)0x7fff001fedd0 = v4090;

    // 0x1815f058d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t202;
    *(uint8_t*)0x7fff001fed8e = t203;
    *(uint8_t*)0x7fff001fed8d = t204;
    *(uint8_t*)0x7fff001fed8c = t205;
    *(uint8_t*)0x7fff001fed8b = t206;
    *(uint8_t*)0x7fff001fed8a = t207;
    *(uint8_t*)0x7fff001fed89 = t208;
    *(uint64_t*)0x7fff001fed88 = v4103;

    // 0x1815f059b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t209;
    *(uint8_t*)0x7fff001fed96 = t210;
    *(uint8_t*)0x7fff001fed95 = t211;
    *(uint8_t*)0x7fff001fed94 = t212;
    *(uint8_t*)0x7fff001fed93 = t213;
    *(uint8_t*)0x7fff001fed92 = t214;
    *(uint8_t*)0x7fff001fed91 = t215;
    *(uint64_t*)0x7fff001fed90 = v4116;

    // 0x1815f05a9: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4129;

    // 0x1815f05b8: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fed2f = t209;
    *(uint8_t*)0x7fff001fed2e = t210;
    *(uint8_t*)0x7fff001fed2d = t211;
    *(uint8_t*)0x7fff001fed2c = t212;
    *(uint8_t*)0x7fff001fed2b = t213;
    *(uint8_t*)0x7fff001fed2a = t214;
    *(uint8_t*)0x7fff001fed29 = t215;
    *(uint64_t*)0x7fff001fed28 = v4116;

    // 0x1815f05d9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xad;
    *(uint8_t*)0x7fff001fedde = 0x82;
    *(uint8_t*)0x7fff001feddd = 0xe8;
    *(uint8_t*)0x7fff001feddc = 0x17;
    *(uint8_t*)0x7fff001feddb = 0x82;
    *(uint8_t*)0x7fff001fedda = 0x8d;
    *(uint8_t*)0x7fff001fedd9 = 0xd6;
    *(uint64_t*)0x7fff001fedd8 = v4186;

    // 0x1815f05ee: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4210;

    // 0x1815f06c7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4484;

    // 0x1815f06d2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x79;
    *(uint8_t*)0x7fff001fedae = 0xcd;
    *(uint8_t*)0x7fff001fedad = 0x44;
    *(uint8_t*)0x7fff001fedac = 0x2c;
    *(uint8_t*)0x7fff001fedab = 0x36;
    *(uint8_t*)0x7fff001fedaa = 0xbe;
    *(uint8_t*)0x7fff001feda9 = 0xc2;
    *(uint64_t*)0x7fff001feda8 = v4497;

    // 0x1815f06e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf1b6b87893e98fe6;

    // 0x1815f06f1: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4538;

    // 0x1815f0734: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x537a9c835550796d;

    // 0x1815f073b: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1815f074f: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x3f;
    *(uint8_t*)0x7fff001fedc6 = 0x63;
    *(uint8_t*)0x7fff001fedc5 = 0xa3;
    *(uint8_t*)0x7fff001fedc4 = 0xc4;
    *(uint8_t*)0x7fff001fedc3 = 0x6a;
    *(uint8_t*)0x7fff001fedc2 = 0x98;
    *(uint8_t*)0x7fff001fedc1 = 0x33;
    *(uint64_t*)0x7fff001fedc0 = v4410;

    // 0x1815f0780: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4690;

    // 0x1815f07a3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb12fc42b433dc284;

    // 0x1815f07a9: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1815f07e5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4813;

    // 0x1815f0805: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xb1;
    *(uint8_t*)0x7fff001fed86 = 0x31;
    *(uint8_t*)0x7fff001fed85 = 0xcc;
    *(uint8_t*)0x7fff001fed84 = 0xda;
    *(uint8_t*)0x7fff001fed83 = 0x5f;
    *(uint8_t*)0x7fff001fed82 = 0xe9;
    *(uint8_t*)0x7fff001fed81 = 0xd6;
    *(uint64_t*)0x7fff001fed80 = v4843;

    // 0x1815f08df: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5107;

    // 0x1815f090f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5162;

    // 0x1815f095d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb2129488e44e3235;

    // 0x1815f09d9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xac;
    *(uint8_t*)0x7fff001fedf6 = 0x34;
    *(uint8_t*)0x7fff001fedf5 = 0xcb;
    *(uint8_t*)0x7fff001fedf4 = 0x2d;
    *(uint8_t*)0x7fff001fedf3 = 0xc8;
    *(uint8_t*)0x7fff001fedf2 = 0x20;
    *(uint8_t*)0x7fff001fedf1 = 0x6c;
    *(uint64_t*)0x7fff001fedf0 = v5418;

    // 0x1815f0a18: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5483;

    // 0x1815f0a2c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5412;

    // 0x1815f0a47: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t216;
    *(uint8_t*)0x7fff001fedee = t217;
    *(uint8_t*)0x7fff001feded = t218;
    *(uint8_t*)0x7fff001fedec = t219;
    *(uint8_t*)0x7fff001fedeb = t220;
    *(uint8_t*)0x7fff001fedea = t221;
    *(uint8_t*)0x7fff001fede9 = t222;
    *(uint64_t*)0x7fff001fede8 = v5551;

    // 0x1815f0a60: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0a85: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5470;

    // 0x1815f0af3: lea r8d, [r12 + rsi]
    *(bytes<0>*)<sym> = t223;

    // 0x1815f0b12: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
    *(uint64_t*)0x7fff001fee20 = v5846;

    // 0x1815f0b2a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t231;
    *(uint8_t*)0x7fff001fedd6 = t232;
    *(uint8_t*)0x7fff001fedd5 = t233;
    *(uint8_t*)0x7fff001fedd4 = t234;
    *(uint8_t*)0x7fff001fedd3 = t235;
    *(uint8_t*)0x7fff001fedd2 = t236;
    *(uint8_t*)0x7fff001fedd1 = t237;
    *(uint64_t*)0x7fff001fedd0 = v5877;

    // 0x1815f0b41: mov edx, esi
    *(bytes<0>*)<sym> = t223;

    // 0x1815f0b43: and edx, r14d
    *(bytes<0>*)<sym> = t238;

    // 0x1815f0b46: and r13d, r14d
    *(bytes<0>*)<sym> = t239;

    // 0x1815f0b49: and r8d, r14d
    *(bytes<0>*)<sym> = t239;

    // 0x1815f0b5a: lea edi, [r11 + rax]
    *(bytes<0>*)<sym> = t240;

    // 0x1815f0b5e: and eax, r14d
    *(bytes<0>*)<sym> = t241;

    // 0x1815f0b63: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0b6b: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0b75: and edx, r14d
    *(bytes<0>*)<sym> = t242;

    // 0x1815f0b7d: and r14d, edi
    *(bytes<0>*)<sym> = t243;

    // 0x1815f0ba3: cmp eax, edx
    *(bytes<0>*)<sym> = t244;

    // 0x1815f0bae: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0bba: or eax, r12d
    *(bytes<0>*)<sym> = t245;

    // 0x1815f0bbf: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0bcd: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0bdd: add r13d, edi
    *(bytes<0>*)<sym> = t246;

    // 0x1815f0be0: add r13d, eax
    *(bytes<0>*)<sym> = t247;

    // 0x1815f0ca2: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0xac;
    *(uint8_t*)0x7fff001fee46 = 0x34;
    *(uint8_t*)0x7fff001fee45 = 0xcb;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0xc8;
    *(uint8_t*)0x7fff001fee42 = 0x20;
    *(uint8_t*)0x7fff001fee41 = 0x6c;
    *(uint64_t*)0x7fff001fee40 = v6478;

    // 0x1815f0caa: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t248;
    *(uint8_t*)0x7fff001fee7e = t249;
    *(uint8_t*)0x7fff001fee7d = t250;
    *(uint8_t*)0x7fff001fee7c = t251;
    *(uint8_t*)0x7fff001fee7b = t252;
    *(uint8_t*)0x7fff001fee7a = t253;
    *(uint8_t*)0x7fff001fee79 = t254;
    *(uint64_t*)0x7fff001fee78 = v6491;

    // 0x1815f0caf: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t255;
    *(uint8_t*)0x7fff001feebe = t256;
    *(uint8_t*)0x7fff001feebd = t257;
    *(uint8_t*)0x7fff001feebc = t258;
    *(uint8_t*)0x7fff001feebb = t259;
    *(uint8_t*)0x7fff001feeba = t260;
    *(uint8_t*)0x7fff001feeb9 = t261;
    *(uint64_t*)0x7fff001feeb8 = v5772;

    // 0x1815f0cb4: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t262;
    *(uint8_t*)0x7fff001feec6 = t263;
    *(uint8_t*)0x7fff001feec5 = t264;
    *(uint8_t*)0x7fff001feec4 = t265;
    *(uint8_t*)0x7fff001feec3 = t266;
    *(uint8_t*)0x7fff001feec2 = t267;
    *(uint8_t*)0x7fff001feec1 = t268;
    *(uint64_t*)0x7fff001feec0 = v6364;

    // 0x1815f0cbc: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6442;

    // 0x1815f0cee: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t269;
    *(uint8_t*)0x7fff001fefbe = t270;
    *(uint8_t*)0x7fff001fefbd = t271;
    *(uint8_t*)0x7fff001fefbc = t272;
    *(uint8_t*)0x7fff001fefbb = t273;
    *(uint8_t*)0x7fff001fefba = t274;
    *(uint8_t*)0x7fff001fefb9 = t275;
    *(uint64_t*)0x7fff001fefb8 = v6575;

    // 0x1815f0d2a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6666;

    // 0x1815f0d32: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6674;

    // 0x1815f0d66: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6740;

    // 0x1815f0d94: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v6784;

    // 0x1803ec458: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec45d;

    // 0x1803ec465: call 0x1800e657e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1803ec46a;

    // 0x1800e657e: push r15
    *(uint8_t*)0x7fff001feff7 = t276;
    *(uint8_t*)0x7fff001feff6 = t277;
    *(uint8_t*)0x7fff001feff5 = t278;
    *(uint8_t*)0x7fff001feff4 = t279;
    *(uint8_t*)0x7fff001feff3 = t280;
    *(uint8_t*)0x7fff001feff2 = t281;
    *(uint8_t*)0x7fff001feff1 = t282;
    *(uint64_t*)0x7fff001feff0 = v7033;

    // 0x1800e6580: push r14
    *(uint8_t*)0x7fff001fefef = t283;
    *(uint8_t*)0x7fff001fefee = t284;
    *(uint8_t*)0x7fff001fefed = t285;
    *(uint8_t*)0x7fff001fefec = t286;
    *(uint8_t*)0x7fff001fefeb = t287;
    *(uint8_t*)0x7fff001fefea = t288;
    *(uint8_t*)0x7fff001fefe9 = t289;
    *(uint64_t*)0x7fff001fefe8 = v7037;

    // 0x1800e6582: push rsi
    *(uint8_t*)0x7fff001fefe7 = t290;
    *(uint8_t*)0x7fff001fefe6 = t291;
    *(uint8_t*)0x7fff001fefe5 = t292;
    *(uint8_t*)0x7fff001fefe4 = t293;
    *(uint8_t*)0x7fff001fefe3 = t294;
    *(uint8_t*)0x7fff001fefe2 = t295;
    *(uint8_t*)0x7fff001fefe1 = t296;
    *(uint64_t*)0x7fff001fefe0 = v7053;

    // 0x1800e6583: push rdi
    *(uint8_t*)0x7fff001fefdf = t297;
    *(uint8_t*)0x7fff001fefde = t298;
    *(uint8_t*)0x7fff001fefdd = t299;
    *(uint8_t*)0x7fff001fefdc = t300;
    *(uint8_t*)0x7fff001fefdb = t301;
    *(uint8_t*)0x7fff001fefda = t302;
    *(uint8_t*)0x7fff001fefd9 = t303;
    *(uint64_t*)0x7fff001fefd8 = v7011;

    // 0x1800e6584: push rbx
    *(uint8_t*)0x7fff001fefd7 = t304;
    *(uint8_t*)0x7fff001fefd6 = t305;
    *(uint8_t*)0x7fff001fefd5 = t306;
    *(uint8_t*)0x7fff001fefd4 = t307;
    *(uint8_t*)0x7fff001fefd3 = t308;
    *(uint8_t*)0x7fff001fefd2 = t309;
    *(uint8_t*)0x7fff001fefd1 = t310;
    *(uint64_t*)0x7fff001fefd0 = v7045;

    // 0x1800e6642: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x66;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e6645;

    // 0x256026c44e20ccb2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x256026c44e20ccb4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x256026c44e20ccb6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x256026c44e20ccb8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x256026c44e20ccba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x256026c44e20ccbc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x256026c44e20ccbe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x256026c44e20ccc0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x256026c44e20ccc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x256026c44e20ccc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x256026c44e20ccc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x256026c44e20ccc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x256026c44e20ccca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x256026c44e20cccc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x256026c44e20ccce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x256026c44e20ccd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x256026c44e20ccd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x256026c44e20ccd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x256026c44e20ccd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x256026c44e20ccd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x256026c44e20ccda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x256026c44e20ccdc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x256026c44e20ccde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x256026c44e20cce0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x256026c44e20cce2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x256026c44e20cce4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x256026c44e20cce6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x256026c44e20cce8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x256026c44e20ccea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x256026c44e20ccec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x256026c44e20ccee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x256026c44e20ccf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x256026c44e20ccf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x256026c44e20ccf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x256026c44e20ccf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x256026c44e20ccf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x256026c44e20ccfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x256026c44e20ccfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x256026c44e20ccfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x256026c44e20cd00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x256026c44e20cd02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x256026c44e20cd04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x256026c44e20cd06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;
```
