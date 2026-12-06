# Devirtualized pseudocode — chain driver_140491049

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140491049` |
| seed | `0xb1189fb1fcf6bfa8` |
| insns_emulated | `4000` |
| expected_insns | `1191` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xacb141101a6bcecc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1162 |
| raw mem_writes | 6874 |
| stmts after lifting | 8036 |
| constant-only writes before fold | 7185 |
| constant-only writes after fold  | 7185 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 6416 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff110
   rdx = 0xb8bf5c6d055c350d
   r12 = 0x0
   r13 = 0x7fff001ff110
   rsp = 0x7fff001fef88
   rip = 0xacb141101a6bcece
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3096)
    t2 = (v3300 - v2889)
    t3 = (v3312 + v3302)
    t4 = (v3327 + v3319)
    t5 = (v3353 + v3302)
    t6 = (v3368 + v3360)
    t7 = (v3386 + v3302)
    t8 = (v3401 + v3393)
    t9 = (v3634 + v3302)
   t10 = (v3649 + v3641)
   t11 = zext<?>(v4736)
   t12 = (v5906 ^ v5902)
   t13 = (v5908 * v5902)
   t14 = (v5919 >> 0x3c)
   t15 = (v5928 >> 0x20)
   t16 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
   t17 = (v5946 ^ v5944)
   t18 = (v5948 * v5944)
   t19 = (v5959 >> 0x3c)
   t20 = (v5968 >> 0x20)
   t21 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
   t22 = (v5937 ^ v5915)
   t23 = (v5984 * v5902)
   t24 = (v5977 ^ v5955)
   t25 = (v5995 * v5944)
   t26 = (v6002 ^ v5991)
   t27 = (v6013 ^ v6006)
   t28 = (v6024 ^ v6022)
   t29 = (v6026 * v6022)
   t30 = (v6037 >> 0x3c)
   t31 = (v6046 >> 0x20)
   t32 = (v6048 >> (zext<64>(extract<7:0>(v6039)) & 0x3f))
   t33 = (v6055 ^ v6033)
   t34 = (v6062 * v6022)
   t35 = (v6069 ^ v5991)
   t36 = (v6080 ^ v6073)
   t37 = (v6091 ^ v6089)
   t38 = (v6093 * v6089)
   t39 = (v6104 >> 0x3c)
   t40 = (v6113 >> 0x20)
   t41 = (v6115 >> (zext<64>(extract<7:0>(v6106)) & 0x3f))
   t42 = (v6082 | v6015)
   t43 = (v6122 ^ v6100)
   t44 = (v6136 * v6089)
   t45 = (v6143 ^ v5991)
   t46 = (v6154 ^ v6147)
   t47 = (v6156 | v6129)
   t48 = concat(0x0, ((v6210 == 1) ? 0x1 : 0x0))
   t49 = (v6238 ^ v6236)
   t50 = (v6240 * v6236)
   t51 = (v6251 >> 0x3c)
   t52 = (v6260 >> 0x20)
   t53 = (v6262 >> (zext<64>(extract<7:0>(v6253)) & 0x3f))
   t54 = (v6269 ^ v6247)
   t55 = (v6276 * v6236)
   t56 = (v6283 ^ v5991)
   t57 = (v6310 + v6302)
   t58 = (v6326 ^ v6324)
   t59 = (v6328 * v6324)
   t60 = (v6339 >> 0x3c)
   t61 = (v6348 >> 0x20)
   t62 = (v6350 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
   t63 = (v6357 ^ v6335)
   t64 = (v6372 * v6324)
   t65 = (v6385 ^ v6383)
   t66 = (v6387 * v6383)
   t67 = (v6398 >> 0x3c)
   t68 = (v6407 >> 0x20)
   t69 = (v6409 >> (zext<64>(extract<7:0>(v6400)) & 0x3f))
   t70 = (v6416 ^ v6394)
   t71 = (v6423 * v6383)
   t72 = (v6379 ^ v6430)
   t73 = (v6441 ^ v6434)
   t74 = (v6452 ^ v6450)
   t75 = (v6454 * v6450)
   t76 = (v6465 >> 0x3c)
   t77 = (v6474 >> 0x20)
   t78 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
   t79 = (v6483 ^ v6461)
   t80 = (v6490 * v6450)
   t81 = (v6497 ^ v6430)
   t82 = (v6510 ^ v6508)
   t83 = (v6512 * v6508)
   t84 = (v6523 >> 0x3c)
   t85 = (v6532 >> 0x20)
   t86 = (v6534 >> (zext<64>(extract<7:0>(v6525)) & 0x3f))
   t87 = (v6548 ^ v6501)
   t88 = (v6550 | v6443)
   t89 = (v6541 ^ v6519)
   t90 = (v6564 * v6508)
   t91 = (v6571 ^ v6430)
   t92 = (v6582 ^ v6575)
   t93 = (v6584 | v6557)
   t94 = concat(0x0, ((v6641 == 1) ? 0x1 : 0x0))
   t95 = (v6649 ^ v6647)
   t96 = (v6651 * v6647)
   t97 = (v6662 >> 0x3c)
   t98 = (v6671 >> 0x20)
   t99 = (v6673 >> (zext<64>(extract<7:0>(v6664)) & 0x3f))
  t100 = (v6680 ^ v6658)
  t101 = (v6722 * v6647)
  t102 = (v6729 ^ v6430)
  t103 = (v6809 + v6761)
  t104 = (v7298 * v7300)
  t105 = (v7620 - v7612)
  t106 = (v7622 + v7630)
  t107 = (v8319 * v8301)
  t108 = (v8443 - v8301)
  t109 = (v8436 - v8301)
  t110 = (v8477 + v8469)
  t111 = (v8616 - v8614)
  t112 = (v8626 + v8618)
  t113 = extract<63:56>(v2048)
  t114 = extract<55:48>(v2048)
  t115 = extract<47:40>(v2048)
  t116 = extract<39:32>(v2048)
  t117 = extract<31:24>(v2048)
  t118 = extract<23:16>(v2048)
  t119 = extract<15:8>(v2048)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2054)
  t128 = extract<55:48>(v2054)
  t129 = extract<47:40>(v2054)
  t130 = extract<39:32>(v2054)
  t131 = extract<31:24>(v2054)
  t132 = extract<23:16>(v2054)
  t133 = extract<15:8>(v2054)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2051)
  t149 = extract<55:48>(v2051)
  t150 = extract<47:40>(v2051)
  t151 = extract<39:32>(v2051)
  t152 = extract<31:24>(v2051)
  t153 = extract<23:16>(v2051)
  t154 = extract<15:8>(v2051)
  t155 = extract<63:56>(v2053)
  t156 = extract<55:48>(v2053)
  t157 = extract<47:40>(v2053)
  t158 = extract<39:32>(v2053)
  t159 = extract<31:24>(v2053)
  t160 = extract<23:16>(v2053)
  t161 = extract<15:8>(v2053)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2057)
  t170 = extract<55:48>(v2057)
  t171 = extract<47:40>(v2057)
  t172 = extract<39:32>(v2057)
  t173 = extract<31:24>(v2057)
  t174 = extract<23:16>(v2057)
  t175 = extract<15:8>(v2057)
  t176 = extract<63:56>(v2403)
  t177 = extract<55:48>(v2403)
  t178 = extract<47:40>(v2403)
  t179 = extract<39:32>(v2403)
  t180 = extract<31:24>(v2403)
  t181 = extract<23:16>(v2403)
  t182 = extract<15:8>(v2403)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2921)
  t198 = extract<55:48>(v2921)
  t199 = extract<47:40>(v2921)
  t200 = extract<39:32>(v2921)
  t201 = extract<31:24>(v2921)
  t202 = extract<23:16>(v2921)
  t203 = extract<15:8>(v2921)
  t204 = extract<63:56>(v2991)
  t205 = extract<55:48>(v2991)
  t206 = extract<47:40>(v2991)
  t207 = extract<39:32>(v2991)
  t208 = extract<31:24>(v2991)
  t209 = extract<23:16>(v2991)
  t210 = extract<15:8>(v2991)
  t211 = extract<63:56>(v3043)
  t212 = extract<55:48>(v3043)
  t213 = extract<47:40>(v3043)
  t214 = extract<39:32>(v3043)
  t215 = extract<31:24>(v3043)
  t216 = extract<23:16>(v3043)
  t217 = extract<15:8>(v3043)
  t218 = extract<63:56>(v3069)
  t219 = extract<55:48>(v3069)
  t220 = extract<47:40>(v3069)
  t221 = extract<39:32>(v3069)
  t222 = extract<31:24>(v3069)
  t223 = extract<23:16>(v3069)
  t224 = extract<15:8>(v3069)
  t225 = extract<15:0>(v2053)
  t226 = zext<?>(v3095)
  t227 = extract<63:56>(v3104)
  t228 = extract<55:48>(v3104)
  t229 = extract<47:40>(v3104)
  t230 = extract<39:32>(v3104)
  t231 = extract<31:24>(v3104)
  t232 = extract<23:16>(v3104)
  t233 = extract<15:8>(v3104)
  t234 = extract<63:56>(v3117)
  t235 = extract<55:48>(v3117)
  t236 = extract<47:40>(v3117)
  t237 = extract<39:32>(v3117)
  t238 = extract<31:24>(v3117)
  t239 = extract<23:16>(v3117)
  t240 = extract<15:8>(v3117)
  t241 = extract<63:56>(v3130)
  t242 = extract<55:48>(v3130)
  t243 = extract<47:40>(v3130)
  t244 = extract<39:32>(v3130)
  t245 = extract<31:24>(v3130)
  t246 = extract<23:16>(v3130)
  t247 = extract<15:8>(v3130)
  t248 = extract<63:56>(v3143)
  t249 = extract<55:48>(v3143)
  t250 = extract<47:40>(v3143)
  t251 = extract<39:32>(v3143)
  t252 = extract<31:24>(v3143)
  t253 = extract<23:16>(v3143)
  t254 = extract<15:8>(v3143)
  t255 = extract<63:56>(v3182)
  t256 = extract<55:48>(v3182)
  t257 = extract<47:40>(v3182)
  t258 = extract<39:32>(v3182)
  t259 = extract<31:24>(v3182)
  t260 = extract<23:16>(v3182)
  t261 = extract<15:8>(v3182)
  t262 = extract<15:0>(v3143)
  t263 = extract<63:56>(v6733)
  t264 = extract<55:48>(v6733)
  t265 = extract<47:40>(v6733)
  t266 = extract<39:32>(v6733)
  t267 = extract<31:24>(v6733)
  t268 = extract<23:16>(v6733)
  t269 = extract<15:8>(v6733)
  t270 = extract<63:56>(v8345)
  t271 = extract<55:48>(v8345)
  t272 = extract<47:40>(v8345)
  t273 = extract<39:32>(v8345)
  t274 = extract<31:24>(v8345)
  t275 = extract<23:16>(v8345)
  t276 = extract<15:8>(v8345)
  t277 = extract<63:56>(v8521)
  t278 = extract<55:48>(v8521)
  t279 = extract<47:40>(v8521)
  t280 = extract<39:32>(v8521)
  t281 = extract<31:24>(v8521)
  t282 = extract<23:16>(v8521)
  t283 = extract<15:8>(v8521)
  t284 = extract<63:56>(v9013)
  t285 = extract<55:48>(v9013)
  t286 = extract<47:40>(v9013)
  t287 = extract<39:32>(v9013)
  t288 = extract<31:24>(v9013)
  t289 = extract<23:16>(v9013)
  t290 = extract<15:8>(v9013)
  t291 = extract<63:56>(v8989)
  t292 = extract<55:48>(v8989)
  t293 = extract<47:40>(v8989)
  t294 = extract<39:32>(v8989)
  t295 = extract<31:24>(v8989)
  t296 = extract<23:16>(v8989)
  t297 = extract<15:8>(v8989)
  t298 = extract<63:56>(v9011)
  t299 = extract<55:48>(v9011)
  t300 = extract<47:40>(v9011)
  t301 = extract<39:32>(v9011)
  t302 = extract<31:24>(v9011)
  t303 = extract<23:16>(v9011)
  t304 = extract<15:8>(v9011)
  t305 = extract<63:56>(v8997)
  t306 = extract<55:48>(v8997)
  t307 = extract<47:40>(v8997)
  t308 = extract<39:32>(v8997)
  t309 = extract<31:24>(v8997)
  t310 = extract<23:16>(v8997)
  t311 = extract<15:8>(v8997)
  t312 = extract<63:56>(v9029)
  t313 = extract<55:48>(v9029)
  t314 = extract<47:40>(v9029)
  t315 = extract<39:32>(v9029)
  t316 = extract<31:24>(v9029)
  t317 = extract<23:16>(v9029)
  t318 = extract<15:8>(v9029)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14230c0f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a1747f: mov rbp, rsp
    rbp = v2770;

    // 0x141a17489: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a17494: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141a1749c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141a174ef: mov r9, rdx
    r9 = v2876;

    // 0x141a17506: mov rcx, rax
    rcx = v2889;

    // 0x141a1750c: mov rsi, rcx
    rsi = v2893;

    // 0x141a1751f: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141a17533: add rdx, rdi
    rdx = v2949;

    // 0x141a1754e: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141a1757b: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141a17587: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141a17596: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141a175a5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141a175b4: movzx esi, word ptr [r12 + 0xf8]
    rsi = t1;

    // 0x141a175c1: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141a175d0: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141a175df: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141a175ee: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x141a1761b: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141a1766a: mov rsi, rcx
    rsi = v2893;

    // 0x141a17684: add rdx, rdi
    rdx = v3269;

    // 0x141a1769c: mov rdx, r8
    rdx = v3104;

    // 0x141a1769f: sub rdx, rax
    rdx = t2;

    // 0x141a176af: add rsi, rdx
    rsi = t3;

    // 0x141a176bc: add rdi, rsi
    rdi = t4;

    // 0x141a176bf: mov rsi, r13
    rsi = v2857;

    // 0x141a176e0: add rdi, rdx
    rdi = t5;

    // 0x141a176ed: add r8, rdi
    r8 = t6;

    // 0x141a17707: add rdi, rdx
    rdi = t7;

    // 0x141a17714: add r8, rdi
    r8 = t8;

    // 0x141a17721: mov rdi, r15
    rdi = v2805;

    // 0x141a177d3: add rsi, rdx
    rsi = t9;

    // 0x141a177e0: add rdx, rsi
    rdx = t10;

    // 0x141a177e3: mov r8, rdx
    r8 = v3651;

    // 0x141a17865: mov rbx, rax
    rbx = v3812;

    // 0x141a17893: imul rax, rdx
    rax = v3841;

    // 0x141a178c8: add rsi, rdx
    rsi = v3927;

    // 0x141a178f3: mov r9, rcx
    r9 = v3960;

    // 0x141a17939: add rsi, rax
    rsi = v4017;

    // 0x141a17971: sub rax, rcx
    rax = v4114;

    // 0x141a17984: add rsi, rcx
    rsi = v4140;

    // 0x141a1798b: add rsi, rdx
    rsi = v4148;

    // 0x141a17997: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3082;

    // 0x141a1799e: mov rcx, rsi
    rcx = v4181;

    // 0x141a179a4: mov rdx, rsi
    rdx = v4181;

    // 0x141a179a7: mov r14, rsi
    r14 = v4181;

    // 0x141a179b8: mov r8, rsi
    r8 = v4210;

    // 0x141a179d1: mov rax, rdi
    rax = v4238;

    // 0x141a179d8: add rax, r15
    rax = v4223;

    // 0x141a179db: mov r15, rax
    r15 = v4251;

    // 0x141a179de: add rax, r8
    rax = v4216;

    // 0x141a17a05: add r10, rcx
    r10 = v4301;

    // 0x141a17a5e: mov rcx, rax
    rcx = v4261;

    // 0x141a17af3: mov rcx, r14
    rcx = v4194;

    // 0x141a17b10: mov r10, r8
    r10 = v4379;

    // 0x141a17b19: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4361;

    // 0x141a17b27: movzx r15d, word ptr [rbp - 0x30]
    r15 = t11;

    // 0x141a17b33: mov r14, qword ptr [rbp - 0x68]
    r14 = v3688;

    // 0x141a17b5f: mov r12, r8
    r12 = v4811;

    // 0x141a17b9d: mov r14, qword ptr [rbp - 0x28]
    r14 = v3703;

    // 0x141a17ba9: mov r9, qword ptr [rbp - 0x58]
    r9 = v4280;

    // 0x141a17c40: btr r13, 0x3f
    r13 = v4990;

    // 0x141a17c4c: mov r8, qword ptr [rbp - 0x88]
    r8 = v3082;

    // 0x141a17c53: mov rcx, r8
    rcx = v5168;

    // 0x141a17c64: mov rax, rcx
    rax = v5172;

    // 0x141a17c6a: mov rsi, rax
    rsi = v5183;

    // 0x141a17c70: mov r14, qword ptr [rbp - 0x60]
    r14 = v4341;

    // 0x141a17c95: mov r11, r8
    r11 = v5168;

    // 0x141a17ca9: mov rbx, qword ptr [rbp - 8]
    rbx = v2878;

    // 0x141a17cb1: add rax, rsi
    rax = v5188;

    // 0x141a17cc0: mov rdi, rax
    rdi = v5238;

    // 0x141a17cc6: add rdi, rdi
    rdi = v5258;

    // 0x141a17cc9: lea rsi, [rax + r9]
    rsi = v5254;

    // 0x141a17ccd: mov r10, rsi
    r10 = v5273;

    // 0x141a17cd0: sub rsi, rdi
    rsi = v5273;

    // 0x141a17cd6: mov rdi, rax
    rdi = v5238;

    // 0x141a17d1e: sub rcx, r8
    rcx = v5419;

    // 0x141a17d21: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2838;

    // 0x141a17d2c: mov rax, qword ptr [rbp - 0x38]
    rax = v3783;

    // 0x141a17d33: sub rax, r8
    rax = v5443;

    // 0x141a17d36: sub rax, rcx
    rax = v5451;

    // 0x141a17d39: mov rdx, rax
    rdx = v5459;

    // 0x141a17d49: add r8, r14
    r8 = v5194;

    // 0x141a17d4c: add r8, rcx
    r8 = v5479;

    // 0x141a17d61: add rcx, rax
    rcx = v5497;

    // 0x141a17d72: mov rsi, r11
    rsi = v5221;

    // 0x141a17d75: xor rsi, rax
    rsi = v5528;

    // 0x141a17d7c: mov rcx, rsi
    rcx = v5539;

    // 0x141a17d83: mov rdx, rsi
    rdx = v5539;

    // 0x141a17d97: mov r9, r11
    r9 = v5221;

    // 0x141a17d9a: mov r12, r11
    r12 = v5221;

    // 0x141a17d9d: xor r9, r8
    r9 = v5568;

    // 0x141a17da4: mov rcx, r9
    rcx = v5581;

    // 0x141a17dab: mov rdi, r9
    rdi = v5581;

    // 0x141a17dcd: mov r8, r11
    r8 = v5221;

    // 0x141a17dd0: xor r8, rsi
    r8 = v5632;

    // 0x141a17dd7: mov rcx, r8
    rcx = v5643;

    // 0x141a17dde: mov rax, r8
    rax = v5643;

    // 0x141a17dfc: mov r8, r11
    r8 = v5221;

    // 0x141a17dff: xor r8, rsi
    r8 = v5690;

    // 0x141a17e06: mov rcx, r8
    rcx = v5701;

    // 0x141a17e0d: mov r9, r8
    r9 = v5701;

    // 0x141a17e62: mov r9, r11
    r9 = v5221;

    // 0x141a17e65: xor r9, r8
    r9 = v5810;

    // 0x141a17e6c: mov rcx, r9
    rcx = v5821;

    // 0x141a17e73: mov r10, r9
    r10 = v5821;

    // 0x141a17e9e: mov rdi, rcx
    rdi = v5882;

    // 0x141a17eaf: mov r14, qword ptr [rbp - 0x18]
    r14 = v3043;

    // 0x141a17eb3: mov r8, r14
    r8 = v5904;

    // 0x141a17eb6: xor r8, rsi
    r8 = t12;

    // 0x141a17eb9: imul r8, rsi
    r8 = t13;

    // 0x141a17ebd: mov rcx, r8
    rcx = v5915;

    // 0x141a17ec0: shr rcx, 0x3c
    rcx = t14;

    // 0x141a17ec4: mov rdx, r8
    rdx = v5915;

    // 0x141a17ec7: shr rdx, 0x20
    rdx = t15;

    // 0x141a17ecb: shr rdx, cl
    rdx = t16;

    // 0x141a17ed8: mov r10, r14
    r10 = v5904;

    // 0x141a17edb: xor r10, r9
    r10 = t17;

    // 0x141a17ede: imul r10, r9
    r10 = t18;

    // 0x141a17ee2: mov rcx, r10
    rcx = v5955;

    // 0x141a17ee5: shr rcx, 0x3c
    rcx = t19;

    // 0x141a17ee9: mov r11, r10
    r11 = v5955;

    // 0x141a17eec: shr r11, 0x20
    r11 = t20;

    // 0x141a17ef0: shr r11, cl
    r11 = t21;

    // 0x141a17ef3: xor rdx, r8
    rdx = t22;

    // 0x141a17ef6: imul rdx, rsi
    rdx = t23;

    // 0x141a17efa: xor r11, r10
    r11 = t24;

    // 0x141a17efd: imul r11, r9
    r11 = t25;

    // 0x141a17f01: xor r11, rdx
    r11 = t26;

    // 0x141a17f0e: xor rsi, r11
    rsi = t27;

    // 0x141a17f1b: mov r9, r14
    r9 = v5904;

    // 0x141a17f1e: xor r9, r8
    r9 = t28;

    // 0x141a17f21: imul r9, r8
    r9 = t29;

    // 0x141a17f25: mov rcx, r9
    rcx = v6033;

    // 0x141a17f28: shr rcx, 0x3c
    rcx = t30;

    // 0x141a17f2c: mov r10, r9
    r10 = v6033;

    // 0x141a17f2f: shr r10, 0x20
    r10 = t31;

    // 0x141a17f33: shr r10, cl
    r10 = t32;

    // 0x141a17f36: xor r10, r9
    r10 = t33;

    // 0x141a17f39: imul r10, r8
    r10 = t34;

    // 0x141a17f3d: xor r10, rdx
    r10 = t35;

    // 0x141a17f4a: xor r9, r10
    r9 = t36;

    // 0x141a17f57: mov r10, r14
    r10 = v5904;

    // 0x141a17f5a: xor r10, r8
    r10 = t37;

    // 0x141a17f5d: imul r10, r8
    r10 = t38;

    // 0x141a17f61: mov rcx, r10
    rcx = v6100;

    // 0x141a17f64: shr rcx, 0x3c
    rcx = t39;

    // 0x141a17f68: mov r11, r10
    r11 = v6100;

    // 0x141a17f6b: shr r11, 0x20
    r11 = t40;

    // 0x141a17f6f: shr r11, cl
    r11 = t41;

    // 0x141a17f72: or r9, rsi
    r9 = t42;

    // 0x141a17f75: xor r11, r10
    r11 = t43;

    // 0x141a17f78: imul r11, r8
    r11 = t44;

    // 0x141a17f7c: xor r11, rdx
    r11 = t45;

    // 0x141a17f89: xor rcx, r11
    rcx = t46;

    // 0x141a17f90: mov r15, qword ptr [rbp - 0x48]
    r15 = v2807;

    // 0x141a17f97: mov rsi, rbx
    rsi = v5232;

    // 0x141a17fab: sub r8, rax
    r8 = v6191;

    // 0x141a17fb2: or rcx, r9
    rcx = t47;

    // 0x141a17fba: sete cl
    rcx = t48;

    // 0x141a17fbf: mov r11, rcx
    r11 = v6216;

    // 0x141a17fd0: mov r9, r14
    r9 = v5904;

    // 0x141a17fd3: xor r9, rsi
    r9 = t49;

    // 0x141a17fd6: imul r9, rsi
    r9 = t50;

    // 0x141a17fda: mov rcx, r9
    rcx = v6247;

    // 0x141a17fdd: shr rcx, 0x3c
    rcx = t51;

    // 0x141a17fe1: mov r10, r9
    r10 = v6247;

    // 0x141a17fe4: shr r10, 0x20
    r10 = t52;

    // 0x141a17fe8: shr r10, cl
    r10 = t53;

    // 0x141a17feb: xor r10, r9
    r10 = t54;

    // 0x141a17fee: imul r10, rsi
    r10 = t55;

    // 0x141a17ff2: xor r10, rdx
    r10 = t56;

    // 0x141a17ff5: add r8, rax
    r8 = v6163;

    // 0x141a17ff8: sub r10, r8
    r10 = v6287;

    // 0x141a18005: add rsi, r10
    rsi = t57;

    // 0x141a18016: mov rdx, r14
    rdx = v5904;

    // 0x141a18019: xor rdx, rax
    rdx = t58;

    // 0x141a1801c: imul rdx, rax
    rdx = t59;

    // 0x141a18020: mov rcx, rdx
    rcx = v6335;

    // 0x141a18023: shr rcx, 0x3c
    rcx = t60;

    // 0x141a18027: mov r9, rdx
    r9 = v6335;

    // 0x141a1802a: shr r9, 0x20
    r9 = t61;

    // 0x141a1802e: shr r9, cl
    r9 = t62;

    // 0x141a18031: add rsi, r8
    rsi = v6294;

    // 0x141a18034: xor r9, rdx
    r9 = t63;

    // 0x141a18037: imul r9, rax
    r9 = t64;

    // 0x141a18045: mov r8, r14
    r8 = v5904;

    // 0x141a18048: xor r8, rdx
    r8 = t65;

    // 0x141a1804b: imul r8, rdx
    r8 = t66;

    // 0x141a1804f: mov rcx, r8
    rcx = v6394;

    // 0x141a18052: shr rcx, 0x3c
    rcx = t67;

    // 0x141a18056: mov rax, r8
    rax = v6394;

    // 0x141a18059: shr rax, 0x20
    rax = t68;

    // 0x141a1805d: shr rax, cl
    rax = t69;

    // 0x141a18060: xor rax, r8
    rax = t70;

    // 0x141a18063: imul rax, rdx
    rax = t71;

    // 0x141a18067: xor r9, rax
    r9 = t72;

    // 0x141a18074: xor rdx, r9
    rdx = t73;

    // 0x141a18081: mov r10, r14
    r10 = v5904;

    // 0x141a18084: xor r10, r9
    r10 = t74;

    // 0x141a18087: imul r10, r9
    r10 = t75;

    // 0x141a1808b: mov rcx, r10
    rcx = v6461;

    // 0x141a1808e: shr rcx, 0x3c
    rcx = t76;

    // 0x141a18092: mov r8, r10
    r8 = v6461;

    // 0x141a18095: shr r8, 0x20
    r8 = t77;

    // 0x141a18099: shr r8, cl
    r8 = t78;

    // 0x141a1809c: xor r8, r10
    r8 = t79;

    // 0x141a1809f: imul r8, r9
    r8 = t80;

    // 0x141a180a3: xor r8, rax
    r8 = t81;

    // 0x141a180b0: mov r10, r14
    r10 = v5904;

    // 0x141a180b3: xor r10, r9
    r10 = t82;

    // 0x141a180b6: imul r10, r9
    r10 = t83;

    // 0x141a180ba: mov rcx, r10
    rcx = v6519;

    // 0x141a180bd: shr rcx, 0x3c
    rcx = t84;

    // 0x141a180c1: mov r11, r10
    r11 = v6519;

    // 0x141a180c4: shr r11, 0x20
    r11 = t85;

    // 0x141a180c8: shr r11, cl
    r11 = t86;

    // 0x141a180d5: xor rcx, r8
    rcx = t87;

    // 0x141a180d8: or rcx, rdx
    rcx = t88;

    // 0x141a180db: xor r11, r10
    r11 = t89;

    // 0x141a180de: imul r11, r9
    r11 = t90;

    // 0x141a180e2: xor r11, rax
    r11 = t91;

    // 0x141a180ef: xor rdx, r11
    rdx = t92;

    // 0x141a180f5: mov rdi, r13
    rdi = v5435;

    // 0x141a18105: sub r13, rsi
    r13 = v6602;

    // 0x141a18117: or rdx, rcx
    rdx = t93;

    // 0x141a1811a: sete r8b
    r8 = t94;

    // 0x141a1811e: mov r10, r8
    r10 = v6643;

    // 0x141a1812b: mov r8, r14
    r8 = v5904;

    // 0x141a1812e: xor r8, rdx
    r8 = t95;

    // 0x141a18131: imul r8, rdx
    r8 = t96;

    // 0x141a18135: mov rcx, r8
    rcx = v6658;

    // 0x141a18138: shr rcx, 0x3c
    rcx = t97;

    // 0x141a1813c: mov rbx, r8
    rbx = v6658;

    // 0x141a1813f: shr rbx, 0x20
    rbx = t98;

    // 0x141a18143: shr rbx, cl
    rbx = t99;

    // 0x141a18150: mov r9, qword ptr [rbp - 0x20]
    r9 = v3939;

    // 0x141a18154: mov r11, qword ptr [rbp - 0x50]
    r11 = v4320;

    // 0x141a18163: xor rbx, r8
    rbx = t100;

    // 0x141a18166: imul rbx, rdx
    rbx = t101;

    // 0x141a1816a: xor rbx, rax
    rbx = t102;

    // 0x141a18171: mov rax, rbx
    rax = v6733;

    // 0x141a18174: sub rax, rsi
    rax = v6751;

    // 0x141a18177: sub rax, r13
    rax = v6753;

    // 0x141a18184: mov r8, r12
    r8 = v5572;

    // 0x141a18187: xor r8, rdx
    r8 = v6769;

    // 0x141a1818e: mov rcx, r8
    rcx = v6780;

    // 0x141a18195: mov r14, r8
    r14 = v6780;

    // 0x141a181a9: add rbx, rax
    rbx = t103;

    // 0x141a181bd: mov r8, r12
    r8 = v5572;

    // 0x141a181c0: xor r8, rdx
    r8 = v6830;

    // 0x141a181c7: mov rcx, r8
    rcx = v6841;

    // 0x141a181ce: mov rax, r8
    rax = v6841;

    // 0x141a181ec: mov r8, r12
    r8 = v5572;

    // 0x141a181ef: xor r8, rdx
    r8 = v6888;

    // 0x141a181f6: mov rcx, r8
    rcx = v6899;

    // 0x141a181fd: mov r11, r8
    r11 = v6899;

    // 0x141a18238: mov r8, r12
    r8 = v5572;

    // 0x141a1823b: mov rdi, r12
    rdi = v5572;

    // 0x141a1823e: xor r8, rdx
    r8 = v6971;

    // 0x141a18245: mov rcx, r8
    rcx = v6984;

    // 0x141a1824c: mov r11, r8
    r11 = v6984;

    // 0x141a18271: mov r9, qword ptr [rbp - 0x40]
    r9 = v2857;

    // 0x141a1827f: add r15, rsi
    r15 = v6364;

    // 0x141a1828c: sub r12, r15
    r12 = v7065;

    // 0x141a182ae: mov rdx, rdi
    rdx = v6975;

    // 0x141a182b1: xor rdx, rax
    rdx = v7108;

    // 0x141a182b8: mov rcx, rdx
    rcx = v7119;

    // 0x141a182bf: mov r10, rdx
    r10 = v7119;

    // 0x141a182c6: shr r10, cl
    r10 = v7134;

    // 0x141a182d3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4160;

    // 0x141a182d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v5509;

    // 0x141a182ed: mov rax, r10
    rax = v7176;

    // 0x141a182f0: sub rax, rsi
    rax = v7194;

    // 0x141a182f3: sub rax, r13
    rax = v7196;

    // 0x141a182f6: sub rax, rbx
    rax = v7204;

    // 0x141a182f9: sub rax, r12
    rax = v7212;

    // 0x141a1830c: add r15, qword ptr [rbp - 0xd0]
    r15 = v2792;

    // 0x141a18313: add r15, r12
    r15 = v7245;

    // 0x141a18327: mov rdi, r11
    rdi = v7238;

    // 0x141a1832a: add rax, rcx
    rax = v7263;

    // 0x141a1832d: mov r15, rax
    r15 = v7277;

    // 0x141a1833e: mov rax, qword ptr [rbp - 0x78]
    rax = v2921;

    // 0x141a18342: imul rsi, rax
    rsi = t104;

    // 0x141a18346: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3223;

    // 0x141a1834d: sub rax, r9
    rax = v7300;

    // 0x141a18350: mov rdx, rax
    rdx = v7308;

    // 0x141a18353: mov r8, qword ptr [rbp - 0x38]
    r8 = v5882;

    // 0x141a1835b: mov r11, qword ptr [rbp - 8]
    r11 = v6216;

    // 0x141a1835f: mov r12, qword ptr [rbp - 0x30]
    r12 = v6173;

    // 0x141a18363: or r11, r12
    r11 = v7326;

    // 0x141a1836a: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3004;

    // 0x141a18371: sub r14, rbx
    r14 = v7337;

    // 0x141a18378: add rdx, r14
    rdx = v7347;

    // 0x141a1837b: sub rax, rdx
    rax = v7308;

    // 0x141a1837e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3104;

    // 0x141a18385: sub rcx, rbx
    rcx = v7367;

    // 0x141a18388: sub rcx, r14
    rcx = v7369;

    // 0x141a18390: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6704;

    // 0x141a18394: mov r9, qword ptr [rbp - 0x18]
    r9 = v7075;

    // 0x141a18398: or rdx, r9
    rdx = v7391;

    // 0x141a1839b: sub rax, rcx
    rax = v7359;

    // 0x141a183a2: sub rsi, rbx
    rsi = v7302;

    // 0x141a183a9: sub rsi, r14
    rsi = v7412;

    // 0x141a183ac: add rdx, rcx
    rdx = v7385;

    // 0x141a183af: sub rsi, rcx
    rsi = v7422;

    // 0x141a183b2: add rdx, rax
    rdx = v7408;

    // 0x141a183b5: sub rsi, rax
    rsi = v7438;

    // 0x141a183bc: add rsi, rdx
    rsi = v7446;

    // 0x141a183c4: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2673;

    // 0x141a183d3: mov r14, qword ptr [rbp - 0x108]
    r14 = v2978;

    // 0x141a183da: sub rax, r14
    rax = v7489;

    // 0x141a183e2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2965;

    // 0x141a183e9: sbb rdx, rcx
    rdx = v7501;

    // 0x141a183f0: mov rsi, rdi
    rsi = v7275;

    // 0x141a183f3: mov r15, rdi
    r15 = v7275;

    // 0x141a183fa: or rsi, r9
    rsi = v7391;

    // 0x141a18409: add rax, r14
    rax = v7491;

    // 0x141a1842c: mov rax, qword ptr [rbp - 0x80]
    rax = v2991;

    // 0x141a18430: sub rax, r14
    rax = t105;

    // 0x141a1843d: add rax, rcx
    rax = t106;

    // 0x141a18440: mov r13, r8
    r13 = v7318;

    // 0x141a18443: mov rbx, r8
    rbx = v7318;

    // 0x141a1844a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3960;

    // 0x141a18454: sub rcx, r13
    rcx = v7650;

    // 0x141a18468: sub rax, r13
    rax = v7632;

    // 0x141a1846b: sub rax, rdx
    rax = v7680;

    // 0x141a1847b: add r13, rsi
    r13 = v7698;

    // 0x141a1847e: add r13, rdx
    r13 = v7706;

    // 0x141a18481: mov r8, qword ptr [rbp - 0x28]
    r8 = v6612;

    // 0x141a18485: mov rdi, r8
    rdi = v7722;

    // 0x141a18488: or rdi, r9
    rdi = v7391;

    // 0x141a1848b: mov r9, qword ptr [rbp - 0x20]
    r9 = v6704;

    // 0x141a1848f: mov rcx, r9
    rcx = v7733;

    // 0x141a18492: or rcx, r15
    rcx = v7526;

    // 0x141a18495: mov rdx, rcx
    rdx = v7737;

    // 0x141a18498: or rdx, rdi
    rdx = v7726;

    // 0x141a184a3: add r13, rax
    r13 = v7714;

    // 0x141a184aa: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3004;

    // 0x141a184c1: or rdi, r12
    rdi = v7326;

    // 0x141a184c4: or rdi, qword ptr [rbp - 8]
    rdi = v6216;

    // 0x141a184c8: or rdi, rcx
    rdi = v7737;

    // 0x141a184cb: mov rdx, rdi
    rdx = v7821;

    // 0x141a184ce: or rdx, rbx
    rdx = v7642;

    // 0x141a184d5: add rdx, rsi
    rdx = v7698;

    // 0x141a184e6: mov r12, qword ptr [rbp - 0x128]
    r12 = v3030;

    // 0x141a184ed: sub rax, r12
    rax = v7862;

    // 0x141a184f5: mov r14, qword ptr [rbp - 0x130]
    r14 = v3017;

    // 0x141a184fc: sbb rdx, r14
    rdx = v7874;

    // 0x141a184ff: mov r15, qword ptr [rbp - 0x78]
    r15 = v7539;

    // 0x141a1850b: add rax, r12
    rax = v7864;

    // 0x141a18519: mov r12, qword ptr [rbp - 0x120]
    r12 = v3287;

    // 0x141a18520: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4301;

    // 0x141a18527: sub rcx, r12
    rcx = v7936;

    // 0x141a1852e: mov rbx, r11
    rbx = v7328;

    // 0x141a18531: add rcx, r12
    rcx = v7934;

    // 0x141a18534: mov rax, r9
    rax = v7733;

    // 0x141a18537: or rax, r8
    rax = v7722;

    // 0x141a1853a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3069;

    // 0x141a18541: sub rdx, rcx
    rdx = v7969;

    // 0x141a18548: mov r13, rdx
    r13 = v7979;

    // 0x141a18555: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2805;

    // 0x141a18560: sub rax, rcx
    rax = v7989;

    // 0x141a18563: sub rax, rdx
    rax = v7993;

    // 0x141a18581: sub rax, rcx
    rax = v8021;

    // 0x141a18588: sub rax, r13
    rax = v8025;

    // 0x141a1858b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7075;

    // 0x141a18593: add r14, rdx
    r14 = v8045;

    // 0x141a18596: sub rax, rdx
    rax = v8035;

    // 0x141a185a6: mov r11, qword ptr [rbp - 0x10]
    r11 = v7275;

    // 0x141a185ae: add rdx, r14
    rdx = v8049;

    // 0x141a185b8: mov rax, qword ptr [rbp - 0x88]
    rax = v3082;

    // 0x141a185bf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5150;

    // 0x141a185c3: sub rcx, rax
    rcx = v8102;

    // 0x141a185ca: add rax, rcx
    rax = v8112;

    // 0x141a185cd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5401;

    // 0x141a185d1: sub rdx, rax
    rdx = v8124;

    // 0x141a185d8: add rcx, rdx
    rcx = v8134;

    // 0x141a185db: add rdx, rax
    rdx = v8116;

    // 0x141a185e5: add rdx, rcx
    rdx = v8162;

    // 0x141a185f2: sub rax, rdx
    rax = v8174;

    // 0x141a185f9: add rax, rdx
    rax = v8166;

    // 0x141a18606: sub rdx, rax
    rdx = v8196;

    // 0x141a1860d: add rdx, rax
    rdx = v8188;

    // 0x141a18617: mov rax, qword ptr [rbp - 0x140]
    rax = v3117;

    // 0x141a1861e: sub rax, r12
    rax = v8229;

    // 0x141a18625: add rax, r12
    rax = v7934;

    // 0x141a1862f: mov rax, qword ptr [rbp - 0x148]
    rax = v3130;

    // 0x141a18636: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3223;

    // 0x141a1863d: sub rax, rdx
    rax = v8262;

    // 0x141a18644: add rax, rdx
    rax = v8264;

    // 0x141a1864e: mov rax, rsi
    rax = v8043;

    // 0x141a18651: mov r13, rsi
    r13 = v8043;

    // 0x141a18654: mov r12, qword ptr [rbp - 0x118]
    r12 = v3143;

    // 0x141a18685: imul rax, r12
    rax = t107;

    // 0x141a18689: add rsi, rax
    rsi = v8321;

    // 0x141a1868c: add rdx, r12
    rdx = v8301;

    // 0x141a18693: add rsi, rdx
    rsi = v8333;

    // 0x141a1869d: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3169;

    // 0x141a186a4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3736;

    // 0x141a186ab: sub rsi, rdx
    rsi = v8366;

    // 0x141a186ae: mov rax, qword ptr [rbp - 0x158]
    rax = v3156;

    // 0x141a186b5: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3755;

    // 0x141a186bc: sbb r14, rax
    r14 = v8378;

    // 0x141a186c7: add rsi, rdx
    rsi = v8364;

    // 0x141a186e9: mov r14, qword ptr [rbp - 0x160]
    r14 = v3182;

    // 0x141a186f0: sub r14, r12
    r14 = t108;

    // 0x141a186f3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5882;

    // 0x141a186f7: mov rdx, rdi
    rdx = v8453;

    // 0x141a186fe: sub rax, r12
    rax = t109;

    // 0x141a18701: sub rax, rdx
    rax = v8461;

    // 0x141a1870e: add rsi, rax
    rsi = t110;

    // 0x141a18715: lea rax, [rdx + r12]
    rax = v8301;

    // 0x141a18719: sub r14, rdx
    r14 = v8445;

    // 0x141a1871c: add rax, rsi
    rax = v8491;

    // 0x141a1871f: sub r14, rsi
    r14 = v8493;

    // 0x141a18727: add r14, rax
    r14 = v8501;

    // 0x141a18734: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3208;

    // 0x141a1873b: sub rax, rsi
    rax = v8531;

    // 0x141a18743: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3195;

    // 0x141a1874a: sbb rcx, rdx
    rcx = v8543;

    // 0x141a18755: add rax, rsi
    rax = v8533;

    // 0x141a18770: mov r12, r10
    r12 = v7476;

    // 0x141a18773: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5766;

    // 0x141a18777: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6733;

    // 0x141a1877b: sub rdx, rcx
    rdx = t111;

    // 0x141a18788: add rax, rdx
    rax = t112;

    // 0x141a1878f: add rax, rcx
    rax = v8614;

    // 0x141a187a3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7176;

    // 0x141a187aa: sub rdx, rcx
    rdx = v8664;

    // 0x141a187ad: mov rsi, rdx
    rsi = v8672;

    // 0x141a187c4: add rax, rcx
    rax = v8692;

    // 0x141a187d8: add rcx, rdx
    rcx = v8710;

    // 0x141a18808: add rdx, rsi
    rdx = v8753;

    // 0x141a18810: sub rsi, rdx
    rsi = v8749;

    // 0x141a1881d: add rdi, rsi
    rdi = v8775;

    // 0x141a18825: sub rsi, rdi
    rsi = v8767;

    // 0x141a18832: add r10, rsi
    r10 = v8797;

    // 0x141a18839: sub rsi, r10
    rsi = v8789;

    // 0x141a18846: add rcx, rsi
    rcx = v8819;

    // 0x141a1884d: sub rsi, rcx
    rsi = v8811;

    // 0x141a1885a: add r9, rsi
    r9 = v8841;

    // 0x141a18861: sub rsi, r9
    rsi = v8833;

    // 0x141a1886e: add r8, rsi
    r8 = v8863;

    // 0x141a18875: add rax, qword ptr [rbp - 0x90]
    rax = v3056;

    // 0x141a1887c: add rax, rdx
    rax = v8877;

    // 0x141a1887f: add rax, rdi
    rax = v8885;

    // 0x141a18882: add rax, r10
    rax = v8893;

    // 0x141a18885: add rax, rcx
    rax = v8901;

    // 0x141a18888: add rax, r9
    rax = v8909;

    // 0x141a1888b: add rax, r8
    rax = v8917;

    // 0x141a188a6: pop rbp
    rbp = v2057;

    // 0x14039a5f3: mov rsp, r12
    rsp = v8612;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7466;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7768;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7841;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v8081;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8210;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8243;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8278;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8345;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8521;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146684: mov rsi, r8
    rsi = v8983;

    // 0x140146687: mov rdi, rdx
    rdi = v9033;

    // 0x14014668e: or r9, rcx
    r9 = v8977;

    // 0x14014669b: mov rdx, r9
    rdx = v9170;

    // 0x1401466a2: mov r15, rdx
    r15 = v9181;

    // 0x1401466a9: mov rcx, rdx
    rcx = v9181;

    // 0x1401466b3: xor r15, rdx
    r15 = v9203;

    // 0x1401466ba: xor r15, r9
    r15 = v9217;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    rbx = 0x0;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    rbp = 0x0;

    // 0x140146779: mov r12, rax
    r12 = v9278;

    // 0x140146783: mov r13, rsi
    r13 = v9159;

    // 0x140146791: lea r14, [rbx + r12]
    r14 = 0x0;

    // 0x1401467ad: xor r9, rcx
    r9 = v9330;

    // 0x1401467b0: xor r9, rax
    r9 = v9332;

    // 0x1401467bd: imul rax, r15
    rax = 0x0;

    // 0x1401467c8: sub r10, rax
    r10 = v9352;

    // 0x1401467cb: mov rcx, rsi
    rcx = v9159;

    // 0x1401467ce: mov rdx, r9
    rdx = v9339;

    // 0x1401467d1: mov r8, r14
    r8 = v9322;

    // 0x1401467d4: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t120;
    *(uint8_t*)0x7fff001fee76 = t121;
    *(uint8_t*)0x7fff001fee75 = t122;
    *(uint8_t*)0x7fff001fee74 = t123;
    *(uint8_t*)0x7fff001fee73 = t124;
    *(uint8_t*)0x7fff001fee72 = t125;
    *(uint8_t*)0x7fff001fee71 = t126;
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
    *(uint8_t*)0x7fff001fee97 = t127;
    *(uint8_t*)0x7fff001fee96 = t128;
    *(uint8_t*)0x7fff001fee95 = t129;
    *(uint8_t*)0x7fff001fee94 = t130;
    *(uint8_t*)0x7fff001fee93 = t131;
    *(uint8_t*)0x7fff001fee92 = t132;
    *(uint8_t*)0x7fff001fee91 = t133;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t134;
    *(uint8_t*)0x7fff001feece = t135;
    *(uint8_t*)0x7fff001feecd = t136;
    *(uint8_t*)0x7fff001feecc = t137;
    *(uint8_t*)0x7fff001feecb = t138;
    *(uint8_t*)0x7fff001feeca = t139;
    *(uint8_t*)0x7fff001feec9 = t140;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint8_t*)0x7fff001fef2f = t148;
    *(uint8_t*)0x7fff001fef2e = t149;
    *(uint8_t*)0x7fff001fef2d = t150;
    *(uint8_t*)0x7fff001fef2c = t151;
    *(uint8_t*)0x7fff001fef2b = t152;
    *(uint8_t*)0x7fff001fef2a = t153;
    *(uint8_t*)0x7fff001fef29 = t154;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t155;
    *(uint8_t*)0x7fff001fef3e = t156;
    *(uint8_t*)0x7fff001fef3d = t157;
    *(uint8_t*)0x7fff001fef3c = t158;
    *(uint8_t*)0x7fff001fef3b = t159;
    *(uint8_t*)0x7fff001fef3a = t160;
    *(uint8_t*)0x7fff001fef39 = t161;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t162;
    *(uint8_t*)0x7fff001fef46 = t163;
    *(uint8_t*)0x7fff001fef45 = t164;
    *(uint8_t*)0x7fff001fef44 = t165;
    *(uint8_t*)0x7fff001fef43 = t166;
    *(uint8_t*)0x7fff001fef42 = t167;
    *(uint8_t*)0x7fff001fef41 = t168;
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
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t176;
    *(uint8_t*)0x7fff001fef96 = t177;
    *(uint8_t*)0x7fff001fef95 = t178;
    *(uint8_t*)0x7fff001fef94 = t179;
    *(uint8_t*)0x7fff001fef93 = t180;
    *(uint8_t*)0x7fff001fef92 = t181;
    *(uint8_t*)0x7fff001fef91 = t182;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t183;
    *(uint8_t*)0x7fff001fef9e = t184;
    *(uint8_t*)0x7fff001fef9d = t185;
    *(uint8_t*)0x7fff001fef9c = t186;
    *(uint8_t*)0x7fff001fef9b = t187;
    *(uint8_t*)0x7fff001fef9a = t188;
    *(uint8_t*)0x7fff001fef99 = t189;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140491060: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14230c104: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14230c115: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a1747e: push rbp
    *(uint8_t*)0x7fff001fee37 = t169;
    *(uint8_t*)0x7fff001fee36 = t170;
    *(uint8_t*)0x7fff001fee35 = t171;
    *(uint8_t*)0x7fff001fee34 = t172;
    *(uint8_t*)0x7fff001fee33 = t173;
    *(uint8_t*)0x7fff001fee32 = t174;
    *(uint8_t*)0x7fff001fee31 = t175;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a1748d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc8;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0x32;
    *(uint8_t*)0x7fff001fed64 = 0xa7;
    *(uint8_t*)0x7fff001fed63 = 0xd2;
    *(uint8_t*)0x7fff001fed62 = 0xca;
    *(uint8_t*)0x7fff001fed61 = 0x45;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141a174ae: cmp r11, rax
    *(bytes<0>*)<sym> = 0xffa5de7f686aa297;

    // 0x141a174c2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xec16a737b1bdc876;

    // 0x141a174d6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4ad0027269335b3c;

    // 0x141a174e9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xffa5de7f686aa298;

    // 0x141a17524: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t197;
    *(uint8_t*)0x7fff001fedbe = t198;
    *(uint8_t*)0x7fff001fedbd = t199;
    *(uint8_t*)0x7fff001fedbc = t200;
    *(uint8_t*)0x7fff001fedbb = t201;
    *(uint8_t*)0x7fff001fedba = t202;
    *(uint8_t*)0x7fff001fedb9 = t203;
    *(uint64_t*)0x7fff001fedb8 = v2921;

    // 0x141a1752c: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2878;

    // 0x141a1753b: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2965;

    // 0x141a17547: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2978;

    // 0x141a17553: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t204;
    *(uint8_t*)0x7fff001fedb6 = t205;
    *(uint8_t*)0x7fff001fedb5 = t206;
    *(uint8_t*)0x7fff001fedb4 = t207;
    *(uint8_t*)0x7fff001fedb3 = t208;
    *(uint8_t*)0x7fff001fedb2 = t209;
    *(uint8_t*)0x7fff001fedb1 = t210;
    *(uint64_t*)0x7fff001fedb0 = v2991;

    // 0x141a1755c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3004;

    // 0x141a17568: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3017;

    // 0x141a17574: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3030;

    // 0x141a17583: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t211;
    *(uint8_t*)0x7fff001fee1e = t212;
    *(uint8_t*)0x7fff001fee1d = t213;
    *(uint8_t*)0x7fff001fee1c = t214;
    *(uint8_t*)0x7fff001fee1b = t215;
    *(uint8_t*)0x7fff001fee1a = t216;
    *(uint8_t*)0x7fff001fee19 = t217;
    *(uint64_t*)0x7fff001fee18 = v3043;

    // 0x141a1758f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3056;

    // 0x141a1759e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t218;
    *(uint8_t*)0x7fff001fecfe = t219;
    *(uint8_t*)0x7fff001fecfd = t220;
    *(uint8_t*)0x7fff001fecfc = t221;
    *(uint8_t*)0x7fff001fecfb = t222;
    *(uint8_t*)0x7fff001fecfa = t223;
    *(uint8_t*)0x7fff001fecf9 = t224;
    *(uint64_t*)0x7fff001fecf8 = v3069;

    // 0x141a175ad: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3082;

    // 0x141a175b4: movzx esi, word ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t225;
    *(bytes<0>*)<sym> = t226;

    // 0x141a175bd: mov word ptr [rbp - 0x30], si
    *(uint8_t*)0x7fff001fee01 = t161;
    *(uint16_t*)0x7fff001fee00 = v3095;

    // 0x141a175c9: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t227;
    *(uint8_t*)0x7fff001fed36 = t228;
    *(uint8_t*)0x7fff001fed35 = t229;
    *(uint8_t*)0x7fff001fed34 = t230;
    *(uint8_t*)0x7fff001fed33 = t231;
    *(uint8_t*)0x7fff001fed32 = t232;
    *(uint8_t*)0x7fff001fed31 = t233;
    *(uint64_t*)0x7fff001fed30 = v3104;

    // 0x141a175d8: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t234;
    *(uint8_t*)0x7fff001fecf6 = t235;
    *(uint8_t*)0x7fff001fecf5 = t236;
    *(uint8_t*)0x7fff001fecf4 = t237;
    *(uint8_t*)0x7fff001fecf3 = t238;
    *(uint8_t*)0x7fff001fecf2 = t239;
    *(uint8_t*)0x7fff001fecf1 = t240;
    *(uint64_t*)0x7fff001fecf0 = v3117;

    // 0x141a175e7: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t241;
    *(uint8_t*)0x7fff001fecee = t242;
    *(uint8_t*)0x7fff001feced = t243;
    *(uint8_t*)0x7fff001fecec = t244;
    *(uint8_t*)0x7fff001feceb = t245;
    *(uint8_t*)0x7fff001fecea = t246;
    *(uint8_t*)0x7fff001fece9 = t247;
    *(uint64_t*)0x7fff001fece8 = v3130;

    // 0x141a175f6: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t248;
    *(uint8_t*)0x7fff001fed1e = t249;
    *(uint8_t*)0x7fff001fed1d = t250;
    *(uint8_t*)0x7fff001fed1c = t251;
    *(uint8_t*)0x7fff001fed1b = t252;
    *(uint8_t*)0x7fff001fed1a = t253;
    *(uint8_t*)0x7fff001fed19 = t254;
    *(uint64_t*)0x7fff001fed18 = v3143;

    // 0x141a17605: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3156;

    // 0x141a17614: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3169;

    // 0x141a17623: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t255;
    *(uint8_t*)0x7fff001fecd6 = t256;
    *(uint8_t*)0x7fff001fecd5 = t257;
    *(uint8_t*)0x7fff001fecd4 = t258;
    *(uint8_t*)0x7fff001fecd3 = t259;
    *(uint8_t*)0x7fff001fecd2 = t260;
    *(uint8_t*)0x7fff001fecd1 = t261;
    *(uint64_t*)0x7fff001fecd0 = v3182;

    // 0x141a17632: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3195;

    // 0x141a17641: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3208;

    // 0x141a17656: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3223;

    // 0x141a17695: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3287;

    // 0x141a177c2: mov word ptr [rsi + rax], bx
    *(uint8_t*)0x7fff001fecb1 = t254;
    *(uint16_t*)0x7fff001fecb0 = t262;

    // 0x141a17807: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3688;

    // 0x141a1780f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3703;

    // 0x141a1782f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x31;
    *(uint8_t*)0x7fff001fed6d = 0x57;
    *(uint8_t*)0x7fff001fed6c = 0x19;
    *(uint8_t*)0x7fff001fed6b = 0x82;
    *(uint8_t*)0x7fff001fed6a = 0xab;
    *(uint8_t*)0x7fff001fed69 = 0xd7;
    *(uint64_t*)0x7fff001fed68 = v3736;

    // 0x141a1783a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v3755;

    // 0x141a17851: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3783;

    // 0x141a17885: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2838;

    // 0x141a178ba: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x141a178cb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3939;

    // 0x141a178f6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x54;
    *(uint8_t*)0x7fff001fed46 = 0xda;
    *(uint8_t*)0x7fff001fed45 = 0x90;
    *(uint8_t*)0x7fff001fed44 = 0x2e;
    *(uint8_t*)0x7fff001fed43 = 0xc3;
    *(uint8_t*)0x7fff001fed42 = 0xf9;
    *(uint8_t*)0x7fff001fed41 = 0xfc;
    *(uint64_t*)0x7fff001fed40 = v3960;

    // 0x141a1796a: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xc;
    *(uint8_t*)0x7fff001fedee = 0x5c;
    *(uint8_t*)0x7fff001feded = 0x3f;
    *(uint8_t*)0x7fff001fedec = 0x22;
    *(uint8_t*)0x7fff001fedeb = 0x5;
    *(uint8_t*)0x7fff001fedea = 0x6e;
    *(uint8_t*)0x7fff001fede9 = 0x5d;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x141a1798e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4160;

    // 0x141a179c6: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4223;

    // 0x141a179e1: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2857;

    // 0x141a179e9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4280;

    // 0x141a179fe: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xa;
    *(uint8_t*)0x7fff001fed3e = 0x4;
    *(uint8_t*)0x7fff001fed3d = 0xd9;
    *(uint8_t*)0x7fff001fed3c = 0xa4;
    *(uint8_t*)0x7fff001fed3b = 0x21;
    *(uint8_t*)0x7fff001fed3a = 0x4d;
    *(uint8_t*)0x7fff001fed39 = 0x67;
    *(uint64_t*)0x7fff001fed38 = v4301;

    // 0x141a17a08: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4320;

    // 0x141a17a19: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4341;

    // 0x141a17a2a: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4361;

    // 0x141a17a71: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17a78: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141a17a82: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17a8c: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141a17abb: mov dword ptr [rbp - 0x94], r12d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x14;
    *(uint8_t*)0x7fff001fed9d = 0xa9;
    *(uint8_t*)0x7fff001fed9c = 0x9e;
    *(uint32_t*)0x7fff001fed9c = 0x14a99e;

    // 0x141a17ac5: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17acc: mov dword ptr [rbp - 0x9c], r10d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x141a17ad5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17b20: cmp qword ptr [rbp - 0x10], rsi
    *(bytes<0>*)<sym> = v4223;

    // 0x141a17b27: movzx r15d, word ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t226;

    // 0x141a17b37: mov word ptr [r14 + r12], r15w
    *(uint8_t*)0x7fff001fecb1 = t161;
    *(uint16_t*)0x7fff001fecb0 = v3095;

    // 0x141a17b3c: cmp r8, rsi
    *(bytes<0>*)<sym> = v4379;

    // 0x141a17b69: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17b7c: cmp dword ptr [rbp - 0x94], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17bad: movups xmmword ptr [r9 + rdi], xmm3
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffffb431571982abd728;

    // 0x141a17c07: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17c14: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17c2e: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17c48: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xc7;
    *(uint8_t*)0x7fff001fedce = 0x76;
    *(uint8_t*)0x7fff001fedcd = 0xea;
    *(uint8_t*)0x7fff001fedcc = 0x95;
    *(uint8_t*)0x7fff001fedcb = 0x33;
    *(uint8_t*)0x7fff001fedca = 0xc5;
    *(uint8_t*)0x7fff001fedc9 = 0xc3;
    *(uint64_t*)0x7fff001fedc8 = v5150;

    // 0x141a17cfa: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17d02: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17d17: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xb4;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0xee;
    *(uint8_t*)0x7fff001feddc = 0x7a;
    *(uint8_t*)0x7fff001feddb = 0xc7;
    *(uint8_t*)0x7fff001fedda = 0xc8;
    *(uint8_t*)0x7fff001fedd9 = 0xba;
    *(uint64_t*)0x7fff001fedd8 = v5401;

    // 0x141a17d64: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5509;

    // 0x141a17e3e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x40;
    *(uint8_t*)0x7fff001fedd6 = 0x83;
    *(uint8_t*)0x7fff001fedd5 = 0xac;
    *(uint8_t*)0x7fff001fedd4 = 0xe7;
    *(uint8_t*)0x7fff001fedd3 = 0xb0;
    *(uint8_t*)0x7fff001fedd2 = 0xca;
    *(uint8_t*)0x7fff001fedd1 = 0x29;
    *(uint64_t*)0x7fff001fedd0 = v5766;

    // 0x141a17e91: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcd1434eb944ff902;

    // 0x141a17ea1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5882;

    // 0x141a17f9d: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6173;

    // 0x141a17fc2: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6216;

    // 0x141a1810c: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6612;

    // 0x141a18158: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001fecb7 = 0xa;
    *(uint8_t*)0x7fff001fecb6 = 0x4;
    *(uint8_t*)0x7fff001fecb5 = 0xd9;
    *(uint8_t*)0x7fff001fecb4 = 0xa4;
    *(uint8_t*)0x7fff001fecb3 = 0x21;
    *(uint8_t*)0x7fff001fecb2 = 0x4d;
    *(uint8_t*)0x7fff001fecb1 = 0x67;
    *(uint64_t*)0x7fff001fecb0 = v6691;

    // 0x141a1815f: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6704;

    // 0x141a1816d: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t263;
    *(uint8_t*)0x7fff001fede6 = t264;
    *(uint8_t*)0x7fff001fede5 = t265;
    *(uint8_t*)0x7fff001fede4 = t266;
    *(uint8_t*)0x7fff001fede3 = t267;
    *(uint8_t*)0x7fff001fede2 = t268;
    *(uint8_t*)0x7fff001fede1 = t269;
    *(uint64_t*)0x7fff001fede0 = v6733;

    // 0x141a18292: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7075;

    // 0x141a182db: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x66;
    *(uint64_t*)0x7fff001ff008 = v7152;

    // 0x141a182e9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x2c;
    *(uint8_t*)0x7fff001fedc6 = 0xdb;
    *(uint8_t*)0x7fff001fedc5 = 0x53;
    *(uint8_t*)0x7fff001fedc4 = 0x3d;
    *(uint8_t*)0x7fff001fedc3 = 0x1b;
    *(uint8_t*)0x7fff001fedc2 = 0xa5;
    *(uint8_t*)0x7fff001fedc1 = 0xdc;
    *(uint64_t*)0x7fff001fedc0 = v7176;

    // 0x141a18330: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x34;
    *(uint8_t*)0x7fff001fedf6 = 0x78;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0x41;
    *(uint8_t*)0x7fff001fedf3 = 0xad;
    *(uint8_t*)0x7fff001fedf2 = 0x47;
    *(uint8_t*)0x7fff001fedf1 = 0xab;
    *(uint64_t*)0x7fff001fedf0 = v7277;

    // 0x141a183cb: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = 0x34;
    *(uint8_t*)0x7fff001fee46 = 0x78;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0x41;
    *(uint8_t*)0x7fff001fee43 = 0xad;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0xab;
    *(uint64_t*)0x7fff001fee40 = v7285;

    // 0x141a183ec: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7466;

    // 0x141a183f6: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7275;

    // 0x141a183fd: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7539;

    // 0x141a1840f: mov qword ptr [r10 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7573;

    // 0x141a18413: mov qword ptr [r10 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7565;

    // 0x141a1849b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7746;

    // 0x141a184a6: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf1;
    *(uint64_t*)0x7fff001fee70 = v7768;

    // 0x141a184d8: mov qword ptr [r10 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf1;
    *(uint64_t*)0x7fff001fee88 = v7841;

    // 0x141a18511: mov qword ptr [r10 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7904;

    // 0x141a18515: mov qword ptr [r10 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v7896;

    // 0x141a185b1: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8081;

    // 0x141a18610: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8210;

    // 0x141a18628: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v8243;

    // 0x141a18647: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8278;

    // 0x141a18696: mov qword ptr [r10 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
    *(uint64_t*)0x7fff001fef98 = v8345;

    // 0x141a186cd: mov qword ptr [r10 + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8404;

    // 0x141a186d4: mov qword ptr [r10 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8396;

    // 0x141a1875b: mov qword ptr [r10 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
    *(uint64_t*)0x7fff001fefb0 = v8521;

    // 0x141a18762: mov qword ptr [r10 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v8571;

    // 0x141a18769: mov qword ptr [r10 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8563;

    // 0x141a187db: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8722;

    // 0x14039a5f6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14039a5fb;

    // 0x14039a603: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x14039a607;

    // 0x140146674: push r15
    *(uint8_t*)0x7fff001feff7 = t284;
    *(uint8_t*)0x7fff001feff6 = t285;
    *(uint8_t*)0x7fff001feff5 = t286;
    *(uint8_t*)0x7fff001feff4 = t287;
    *(uint8_t*)0x7fff001feff3 = t288;
    *(uint8_t*)0x7fff001feff2 = t289;
    *(uint8_t*)0x7fff001feff1 = t290;
    *(uint64_t*)0x7fff001feff0 = v9013;

    // 0x140146676: push r14
    *(uint8_t*)0x7fff001fefef = t291;
    *(uint8_t*)0x7fff001fefee = t292;
    *(uint8_t*)0x7fff001fefed = t293;
    *(uint8_t*)0x7fff001fefec = t294;
    *(uint8_t*)0x7fff001fefeb = t295;
    *(uint8_t*)0x7fff001fefea = t296;
    *(uint8_t*)0x7fff001fefe9 = t297;
    *(uint64_t*)0x7fff001fefe8 = v8989;

    // 0x140146678: push r13
    *(uint8_t*)0x7fff001fefe7 = t298;
    *(uint8_t*)0x7fff001fefe6 = t299;
    *(uint8_t*)0x7fff001fefe5 = t300;
    *(uint8_t*)0x7fff001fefe4 = t301;
    *(uint8_t*)0x7fff001fefe3 = t302;
    *(uint8_t*)0x7fff001fefe2 = t303;
    *(uint8_t*)0x7fff001fefe1 = t304;
    *(uint64_t*)0x7fff001fefe0 = v9011;

    // 0x14014667a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf1;
    *(uint64_t*)0x7fff001fefd8 = v8987;

    // 0x14014667c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t305;
    *(uint8_t*)0x7fff001fefd6 = t306;
    *(uint8_t*)0x7fff001fefd5 = t307;
    *(uint8_t*)0x7fff001fefd4 = t308;
    *(uint8_t*)0x7fff001fefd3 = t309;
    *(uint8_t*)0x7fff001fefd2 = t310;
    *(uint8_t*)0x7fff001fefd1 = t311;
    *(uint64_t*)0x7fff001fefd0 = v8997;

    // 0x14014667d: push rdi
    *(uint8_t*)0x7fff001fefcf = t312;
    *(uint8_t*)0x7fff001fefce = t313;
    *(uint8_t*)0x7fff001fefcd = t314;
    *(uint8_t*)0x7fff001fefcc = t315;
    *(uint8_t*)0x7fff001fefcb = t316;
    *(uint8_t*)0x7fff001fefca = t317;
    *(uint8_t*)0x7fff001fefc9 = t318;
    *(uint64_t*)0x7fff001fefc8 = v9029;

    // 0x14014667e: push rbp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9019;

    // 0x14014667f: push rbx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9027;

    // 0x1401466cf: cmp eax, 0x9f12
    *(bytes<0>*)<sym> = 0xffff60ee;

    // 0x14014674d: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = 0xffff1c83;

    // 0x140146760: cmp eax, 0xfffe
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140146767: cmp eax, 0xffff
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x140146786: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = 0xffff1c83;

    // 0x1401467d4: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x67;
    *(uint64_t*)0x7fff001fef88 = 0x1401467d7;

    // 0xacb141101a6bcecc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
