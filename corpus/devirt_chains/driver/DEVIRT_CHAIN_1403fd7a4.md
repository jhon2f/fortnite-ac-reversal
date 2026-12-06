# Devirtualized pseudocode — chain driver_1403fd7a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fd7a4` |
| seed | `0x6723445335c77427` |
| insns_emulated | `3646` |
| expected_insns | `1169` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cedd0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1132 |
| raw mem_writes | 6075 |
| stmts after lifting | 2525 |
| constant-only writes before fold | 1660 |
| constant-only writes after fold  | 1660 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 898 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cedd2
```

## CSE common sub-expressions

```
    t1 = (v3080 + v3165)
    t2 = (v3082 + v3223)
    t3 = (v6271 - v6269)
    t4 = (v6291 - v6298)
    t5 = (v6308 + v6300)
    t6 = (v6365 - v6269)
    t7 = (v6938 * v6940)
    t8 = (v6940 - v6883)
    t9 = (v6883 + v6954)
   t10 = (v6960 - v6954)
   t11 = (v6942 - v6968)
   t12 = concat(extract<63:8>(v7020), 0x1)
   t13 = concat(extract<63:8>(v6495), 0x1)
   t14 = (v7293 + v7291)
   t15 = (v7621 - v7614)
   t16 = (v7635 - v7631)
   t17 = (v7651 + v7643)
   t18 = (v7614 + v7631)
   t19 = (v7897 + v7895)
   t20 = (v7887 - v7914)
   t21 = (v7918 + v7895)
   t22 = (v7899 - v7914)
   t23 = (v7914 + v7589)
   t24 = -(v7993)
   t25 = (v6357 - v7993)
   t26 = (v8206 * v8208)
   t27 = (v8208 - v8179)
   t28 = (v8210 - v8250)
   t29 = (v8852 * v8850)
   t30 = (v8858 >> 0x20)
   t31 = (v8867 >> 0x3c)
   t32 = (v8860 >> (zext<64>(extract<7:0>(v8869)) & 0x3f))
   t33 = (v8876 ^ v8854)
   t34 = (v8883 * v8850)
   t35 = (v8890 ^ v8848)
   t36 = (v8901 * v8894)
   t37 = (v8907 ^ v8848)
   t38 = (v8909 ^ v8903)
   t39 = (v8923 * v8894)
   t40 = (v8929 ^ v8925)
   t41 = (v8938 * v8894)
   t42 = (v8944 - v8940)
   t43 = extract<63:56>(v2048)
   t44 = extract<55:48>(v2048)
   t45 = extract<47:40>(v2048)
   t46 = extract<39:32>(v2048)
   t47 = extract<31:24>(v2048)
   t48 = extract<23:16>(v2048)
   t49 = extract<15:8>(v2048)
   t50 = extract<63:56>(v2050)
   t51 = extract<55:48>(v2050)
   t52 = extract<47:40>(v2050)
   t53 = extract<39:32>(v2050)
   t54 = extract<31:24>(v2050)
   t55 = extract<23:16>(v2050)
   t56 = extract<15:8>(v2050)
   t57 = extract<63:56>(v2054)
   t58 = extract<55:48>(v2054)
   t59 = extract<47:40>(v2054)
   t60 = extract<39:32>(v2054)
   t61 = extract<31:24>(v2054)
   t62 = extract<23:16>(v2054)
   t63 = extract<15:8>(v2054)
   t64 = extract<63:56>(v2058)
   t65 = extract<55:48>(v2058)
   t66 = extract<47:40>(v2058)
   t67 = extract<39:32>(v2058)
   t68 = extract<31:24>(v2058)
   t69 = extract<23:16>(v2058)
   t70 = extract<15:8>(v2058)
   t71 = extract<63:56>(v2056)
   t72 = extract<55:48>(v2056)
   t73 = extract<47:40>(v2056)
   t74 = extract<39:32>(v2056)
   t75 = extract<31:24>(v2056)
   t76 = extract<23:16>(v2056)
   t77 = extract<15:8>(v2056)
   t78 = extract<63:56>(v2051)
   t79 = extract<55:48>(v2051)
   t80 = extract<47:40>(v2051)
   t81 = extract<39:32>(v2051)
   t82 = extract<31:24>(v2051)
   t83 = extract<23:16>(v2051)
   t84 = extract<15:8>(v2051)
   t85 = extract<63:56>(v2053)
   t86 = extract<55:48>(v2053)
   t87 = extract<47:40>(v2053)
   t88 = extract<39:32>(v2053)
   t89 = extract<31:24>(v2053)
   t90 = extract<23:16>(v2053)
   t91 = extract<15:8>(v2053)
   t92 = extract<63:56>(v2055)
   t93 = extract<55:48>(v2055)
   t94 = extract<47:40>(v2055)
   t95 = extract<39:32>(v2055)
   t96 = extract<31:24>(v2055)
   t97 = extract<23:16>(v2055)
   t98 = extract<15:8>(v2055)
   t99 = extract<63:56>(v2057)
  t100 = extract<55:48>(v2057)
  t101 = extract<47:40>(v2057)
  t102 = extract<39:32>(v2057)
  t103 = extract<31:24>(v2057)
  t104 = extract<23:16>(v2057)
  t105 = extract<15:8>(v2057)
  t106 = extract<63:56>(v2403)
  t107 = extract<55:48>(v2403)
  t108 = extract<47:40>(v2403)
  t109 = extract<39:32>(v2403)
  t110 = extract<31:24>(v2403)
  t111 = extract<23:16>(v2403)
  t112 = extract<15:8>(v2403)
  t113 = extract<63:56>(v2059)
  t114 = extract<55:48>(v2059)
  t115 = extract<47:40>(v2059)
  t116 = extract<39:32>(v2059)
  t117 = extract<31:24>(v2059)
  t118 = extract<23:16>(v2059)
  t119 = extract<15:8>(v2059)
  t120 = extract<63:56>(v2049)
  t121 = extract<55:48>(v2049)
  t122 = extract<47:40>(v2049)
  t123 = extract<39:32>(v2049)
  t124 = extract<31:24>(v2049)
  t125 = extract<23:16>(v2049)
  t126 = extract<15:8>(v2049)
  t127 = extract<63:56>(v2805)
  t128 = extract<55:48>(v2805)
  t129 = extract<47:40>(v2805)
  t130 = extract<39:32>(v2805)
  t131 = extract<31:24>(v2805)
  t132 = extract<23:16>(v2805)
  t133 = extract<15:8>(v2805)
  t134 = extract<63:56>(v2818)
  t135 = extract<55:48>(v2818)
  t136 = extract<47:40>(v2818)
  t137 = extract<39:32>(v2818)
  t138 = extract<31:24>(v2818)
  t139 = extract<23:16>(v2818)
  t140 = extract<15:8>(v2818)
  t141 = extract<63:56>(v2961)
  t142 = extract<55:48>(v2961)
  t143 = extract<47:40>(v2961)
  t144 = extract<39:32>(v2961)
  t145 = extract<31:24>(v2961)
  t146 = extract<23:16>(v2961)
  t147 = extract<15:8>(v2961)
  t148 = extract<63:56>(v3002)
  t149 = extract<55:48>(v3002)
  t150 = extract<47:40>(v3002)
  t151 = extract<39:32>(v3002)
  t152 = extract<31:24>(v3002)
  t153 = extract<23:16>(v3002)
  t154 = extract<15:8>(v3002)
  t155 = extract<63:56>(v3028)
  t156 = extract<55:48>(v3028)
  t157 = extract<47:40>(v3028)
  t158 = extract<39:32>(v3028)
  t159 = extract<31:24>(v3028)
  t160 = extract<23:16>(v3028)
  t161 = extract<15:8>(v3028)
  t162 = extract<63:56>(v3041)
  t163 = extract<55:48>(v3041)
  t164 = extract<47:40>(v3041)
  t165 = extract<39:32>(v3041)
  t166 = extract<31:24>(v3041)
  t167 = extract<23:16>(v3041)
  t168 = extract<15:8>(v3041)
  t169 = extract<63:56>(v3054)
  t170 = extract<55:48>(v3054)
  t171 = extract<47:40>(v3054)
  t172 = extract<39:32>(v3054)
  t173 = extract<31:24>(v3054)
  t174 = extract<23:16>(v3054)
  t175 = extract<15:8>(v3054)
  t176 = extract<63:56>(v3067)
  t177 = extract<55:48>(v3067)
  t178 = extract<47:40>(v3067)
  t179 = extract<39:32>(v3067)
  t180 = extract<31:24>(v3067)
  t181 = extract<23:16>(v3067)
  t182 = extract<15:8>(v3067)
  t183 = extract<63:56>(v3184)
  t184 = extract<55:48>(v3184)
  t185 = extract<47:40>(v3184)
  t186 = extract<39:32>(v3184)
  t187 = extract<31:24>(v3184)
  t188 = extract<23:16>(v3184)
  t189 = extract<15:8>(v3184)
  t190 = extract<63:56>(v3242)
  t191 = extract<55:48>(v3242)
  t192 = extract<47:40>(v3242)
  t193 = extract<39:32>(v3242)
  t194 = extract<31:24>(v3242)
  t195 = extract<23:16>(v3242)
  t196 = extract<15:8>(v3242)
  t197 = extract<63:56>(v6495)
  t198 = extract<55:48>(v6495)
  t199 = extract<47:40>(v6495)
  t200 = extract<39:32>(v6495)
  t201 = extract<31:24>(v6495)
  t202 = extract<23:16>(v6495)
  t203 = extract<15:8>(v6495)
  t204 = extract<63:56>(v7020)
  t205 = extract<55:48>(v7020)
  t206 = extract<47:40>(v7020)
  t207 = extract<39:32>(v7020)
  t208 = extract<31:24>(v7020)
  t209 = extract<23:16>(v7020)
  t210 = extract<15:8>(v7020)
  t211 = extract<63:56>(v7272)
  t212 = extract<55:48>(v7272)
  t213 = extract<47:40>(v7272)
  t214 = extract<39:32>(v7272)
  t215 = extract<31:24>(v7272)
  t216 = extract<23:16>(v7272)
  t217 = extract<15:8>(v7272)
  t218 = extract<63:56>(v7707)
  t219 = extract<55:48>(v7707)
  t220 = extract<47:40>(v7707)
  t221 = extract<39:32>(v7707)
  t222 = extract<31:24>(v7707)
  t223 = extract<23:16>(v7707)
  t224 = extract<15:8>(v7707)
  t225 = extract<63:56>(v7866)
  t226 = extract<55:48>(v7866)
  t227 = extract<47:40>(v7866)
  t228 = extract<39:32>(v7866)
  t229 = extract<31:24>(v7866)
  t230 = extract<23:16>(v7866)
  t231 = extract<15:8>(v7866)
  t232 = extract<63:56>(v7974)
  t233 = extract<55:48>(v7974)
  t234 = extract<47:40>(v7974)
  t235 = extract<39:32>(v7974)
  t236 = extract<31:24>(v7974)
  t237 = extract<23:16>(v7974)
  t238 = extract<15:8>(v7974)
  t239 = extract<63:56>(v8057)
  t240 = extract<55:48>(v8057)
  t241 = extract<47:40>(v8057)
  t242 = extract<39:32>(v8057)
  t243 = extract<31:24>(v8057)
  t244 = extract<23:16>(v8057)
  t245 = extract<15:8>(v8057)
  t246 = extract<63:56>(v8092)
  t247 = extract<55:48>(v8092)
  t248 = extract<47:40>(v8092)
  t249 = extract<39:32>(v8092)
  t250 = extract<31:24>(v8092)
  t251 = extract<23:16>(v8092)
  t252 = extract<15:8>(v8092)
  t253 = extract<63:56>(v8776)
  t254 = extract<55:48>(v8776)
  t255 = extract<47:40>(v8776)
  t256 = extract<39:32>(v8776)
  t257 = extract<31:24>(v8776)
  t258 = extract<23:16>(v8776)
  t259 = extract<15:8>(v8776)
  t260 = extract<63:56>(v8774)
  t261 = extract<55:48>(v8774)
  t262 = extract<47:40>(v8774)
  t263 = extract<39:32>(v8774)
  t264 = extract<31:24>(v8774)
  t265 = extract<23:16>(v8774)
  t266 = extract<15:8>(v8774)
  t267 = extract<7:0>(v8940)
  t268 = (0x2 * extract<7:0>(v8940))
  t269 = (0x3 * extract<7:0>(v8940))
  t270 = (0x4 * extract<7:0>(v8940))
  t271 = (0x5 * extract<7:0>(v8940))
  t272 = (0x6 * extract<7:0>(v8940))
  t273 = (0x7 * extract<7:0>(v8940))
  t274 = (0x8 * extract<7:0>(v8940))
  t275 = (0x9 * extract<7:0>(v8940))
  t276 = (0xa * extract<7:0>(v8940))
  t277 = (0xb * extract<7:0>(v8940))
  t278 = (0xc * extract<7:0>(v8940))
  t279 = (0xd * extract<7:0>(v8940))
  t280 = (0xe * extract<7:0>(v8940))
  t281 = (0xf * extract<7:0>(v8940))
  t282 = (0x10 * extract<7:0>(v8940))
  t283 = (0x11 * extract<7:0>(v8940))
  t284 = (0x12 * extract<7:0>(v8940))
  t285 = (0x13 * extract<7:0>(v8940))
  t286 = (0x14 * extract<7:0>(v8940))
  t287 = (0x15 * extract<7:0>(v8940))
  t288 = (0x16 * extract<7:0>(v8940))
  t289 = (0x17 * extract<7:0>(v8940))
  t290 = (0x18 * extract<7:0>(v8940))
  t291 = (0x19 * extract<7:0>(v8940))
  t292 = (0x1a * extract<7:0>(v8940))
  t293 = (0x1b * extract<7:0>(v8940))
  t294 = (0x1c * extract<7:0>(v8940))
  t295 = (0x1d * extract<7:0>(v8940))
  t296 = (0x1e * extract<7:0>(v8940))
  t297 = (0x1f * extract<7:0>(v8940))
  t298 = (0x20 * extract<7:0>(v8940))
  t299 = (0x21 * extract<7:0>(v8940))
  t300 = (0x22 * extract<7:0>(v8940))
  t301 = (0x23 * extract<7:0>(v8940))
  t302 = (0x24 * extract<7:0>(v8940))
  t303 = (0x25 * extract<7:0>(v8940))
  t304 = (0x26 * extract<7:0>(v8940))
  t305 = (0x27 * extract<7:0>(v8940))
  t306 = (0x28 * extract<7:0>(v8940))
  t307 = (0x29 * extract<7:0>(v8940))
  t308 = (0x2a * extract<7:0>(v8940))
  t309 = (0x2b * extract<7:0>(v8940))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003a9a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ffa34d: mov rbp, rsp
    rbp = v2770;

    // 0x141ffa357: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ffa362: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ffa36b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141ffa37d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141ffa385: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141ffa3be: mov rdi, rsi
    rdi = v2888;

    // 0x141ffa3cb: mov rdx, rax
    rdx = v2894;

    // 0x141ffa3e5: add rcx, rsi
    rcx = v2926;

    // 0x141ffa402: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141ffa40b: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141ffa431: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141ffa440: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141ffa44c: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141ffa45b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141ffa46a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141ffa479: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141ffa488: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141ffa490: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141ffa4d0: mov rsi, r15
    rsi = v2844;

    // 0x141ffa4ea: mov r9, rsi
    r9 = v3135;

    // 0x141ffa4f7: add r10, r9
    r10 = t1;

    // 0x141ffa51f: add r8, rsi
    r8 = t2;

    // 0x141ffa529: mov r10, rdi
    r10 = v2890;

    // 0x141ffa55c: add rcx, rdx
    rcx = v3099;

    // 0x141ffa598: mov r13, r9
    r13 = v3380;

    // 0x141ffa5ab: sub rdx, r8
    rdx = v3393;

    // 0x141ffa5be: add rcx, r8
    rcx = v3419;

    // 0x141ffa5c5: add rcx, r9
    rcx = v3427;

    // 0x141ffa603: lea r10, [rdx + r8]
    r10 = v3449;

    // 0x141ffa607: mov r14, rbx
    r14 = v2974;

    // 0x141ffa638: sub r9, rbx
    r9 = v3546;

    // 0x141ffa64b: add rdx, r8
    rdx = v3576;

    // 0x141ffa64e: add rdx, rbx
    rdx = v3584;

    // 0x141ffa669: add r8, r10
    r8 = v3602;

    // 0x141ffa687: mov rcx, rax
    rcx = v2894;

    // 0x141ffa6a1: imul r8, rcx
    r8 = v3667;

    // 0x141ffa6c8: mov r8, rax
    r8 = v2894;

    // 0x141ffa6db: imul r9, rcx
    r9 = v3729;

    // 0x141ffa707: mov r8, rax
    r8 = v2894;

    // 0x141ffa71a: imul r9, rcx
    r9 = v3793;

    // 0x141ffa746: mov r8, rax
    r8 = v2894;

    // 0x141ffa759: imul r9, rcx
    r9 = v3857;

    // 0x141ffa785: mov r8, rax
    r8 = v2894;

    // 0x141ffa798: imul r9, rcx
    r9 = v3921;

    // 0x141ffa7ac: mov r9, qword ptr [rbp - 0x90]
    r9 = v3165;

    // 0x141ffa7b3: add r9, qword ptr [r8 + rdx]
    r9 = v3951;

    // 0x141ffa7cb: mov rdx, rax
    rdx = v2894;

    // 0x141ffa7de: imul r8, rcx
    r8 = v3993;

    // 0x141ffa7f9: mov rdx, rax
    rdx = v2894;

    // 0x141ffa80c: imul r8, rcx
    r8 = v4053;

    // 0x141ffa82a: mov rdx, rax
    rdx = v2894;

    // 0x141ffa83d: imul r8, rcx
    r8 = v4113;

    // 0x141ffa86f: imul rdx, rcx
    rdx = v4182;

    // 0x141ffa88a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3015;

    // 0x141ffa88e: mov r10, rdi
    r10 = v4223;

    // 0x141ffa891: xor r10, r8
    r10 = v4221;

    // 0x141ffa898: mov rdx, r10
    rdx = v4234;

    // 0x141ffa8a6: mov r9, r10
    r9 = v4234;

    // 0x141ffa8c4: mov r10, rdi
    r10 = v4223;

    // 0x141ffa8c7: xor r10, r8
    r10 = v4295;

    // 0x141ffa8ce: mov rdx, r10
    rdx = v4306;

    // 0x141ffa8d5: mov rbx, r10
    rbx = v4306;

    // 0x141ffa903: mov rbx, rdi
    rbx = v4223;

    // 0x141ffa906: xor rbx, r10
    rbx = v4367;

    // 0x141ffa90d: mov rdx, rbx
    rdx = v4378;

    // 0x141ffa914: mov r14, rbx
    r14 = v4378;

    // 0x141ffa942: mov r14, rdi
    r14 = v4223;

    // 0x141ffa945: xor r14, rbx
    r14 = v4438;

    // 0x141ffa94c: mov rdx, r14
    rdx = v4449;

    // 0x141ffa953: mov r15, r14
    r15 = v4449;

    // 0x141ffa989: mov r14, rdi
    r14 = v4223;

    // 0x141ffa98c: xor r14, r10
    r14 = v4525;

    // 0x141ffa993: mov rdx, r14
    rdx = v4536;

    // 0x141ffa99a: mov r15, r14
    r15 = v4536;

    // 0x141ffa9a4: shr r15, cl
    r15 = v4553;

    // 0x141ffa9c3: mov rsi, rcx
    rsi = v4604;

    // 0x141ffa9d0: mov r10, rdi
    r10 = v4223;

    // 0x141ffa9d3: xor r10, r9
    r10 = v4608;

    // 0x141ffa9da: mov rdx, r10
    rdx = v4619;

    // 0x141ffa9e8: mov r14, r10
    r14 = v4619;

    // 0x141ffa9f2: shr r14, cl
    r14 = v4653;

    // 0x141ffaa0f: mov rbx, rdi
    rbx = v4223;

    // 0x141ffaa12: xor rbx, r10
    rbx = v4698;

    // 0x141ffaa19: mov rdx, rbx
    rdx = v4709;

    // 0x141ffaa20: mov r9, rbx
    r9 = v4709;

    // 0x141ffaa4e: mov r14, rdi
    r14 = v4223;

    // 0x141ffaa51: xor r14, rbx
    r14 = v4769;

    // 0x141ffaa58: mov rdx, r14
    rdx = v4780;

    // 0x141ffaa5f: mov r15, r14
    r15 = v4780;

    // 0x141ffaa87: mov r13, r11
    r13 = v2846;

    // 0x141ffaa96: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2890;

    // 0x141ffaaaa: sub rbx, r8
    rbx = v4881;

    // 0x141ffaac9: mov r11, rdi
    r11 = v4223;

    // 0x141ffaacc: mov r15, rdi
    r15 = v4223;

    // 0x141ffaacf: xor r15, r14
    r15 = v4912;

    // 0x141ffaad6: mov rdx, r15
    rdx = v4925;

    // 0x141ffaae4: mov r12, r15
    r12 = v4925;

    // 0x141ffab19: mov rsi, rdx
    rsi = v5010;

    // 0x141ffab2a: mov r10, r11
    r10 = v4914;

    // 0x141ffab2d: xor r10, rdi
    r10 = v5030;

    // 0x141ffab34: mov rdx, r10
    rdx = v5041;

    // 0x141ffab3b: mov r14, r10
    r14 = v5041;

    // 0x141ffab45: shr r14, cl
    r14 = v5058;

    // 0x141ffab52: add rbx, r8
    rbx = v4840;

    // 0x141ffab55: sub r14, rbx
    r14 = v5085;

    // 0x141ffab69: add rax, rbx
    rax = v5092;

    // 0x141ffab6c: mov r10, rax
    r10 = v5122;

    // 0x141ffab79: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3823;

    // 0x141ffab80: mov r9, r11
    r9 = v5134;

    // 0x141ffab83: xor r9, rdi
    r9 = v5132;

    // 0x141ffab8a: mov rdx, r9
    rdx = v5145;

    // 0x141ffab98: mov r8, r9
    r8 = v5145;

    // 0x141ffabb6: mov r9, r11
    r9 = v5134;

    // 0x141ffabb9: xor r9, rdi
    r9 = v5206;

    // 0x141ffabc0: mov rdx, r9
    rdx = v5217;

    // 0x141ffabc7: mov rbx, r9
    rbx = v5217;

    // 0x141ffabf5: mov rbx, r11
    rbx = v5134;

    // 0x141ffabf8: xor rbx, rdi
    rbx = v5277;

    // 0x141ffabff: mov rdx, rbx
    rdx = v5288;

    // 0x141ffac06: mov r14, rbx
    r14 = v5288;

    // 0x141ffac2d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3311;

    // 0x141ffac42: sub rdi, r10
    rdi = v5359;

    // 0x141ffac67: mov r14, r11
    r14 = v5134;

    // 0x141ffac6a: mov r12, r11
    r12 = v5134;

    // 0x141ffac6d: xor r14, r9
    r14 = v5417;

    // 0x141ffac74: mov rdx, r14
    rdx = v5430;

    // 0x141ffac7b: mov r15, r14
    r15 = v5430;

    // 0x141ffac85: shr r15, cl
    r15 = v5447;

    // 0x141ffacae: mov r11, rcx
    r11 = v5515;

    // 0x141ffacbb: mov r9, r12
    r9 = v5421;

    // 0x141ffacbe: xor r9, rsi
    r9 = v5519;

    // 0x141ffacc5: mov rdx, r9
    rdx = v5530;

    // 0x141ffaccc: mov r14, r9
    r14 = v5530;

    // 0x141ffacf7: mov rsi, r14
    rsi = v5594;

    // 0x141ffacfa: sub rsi, r10
    rsi = v5612;

    // 0x141ffacfd: mov r10, rdi
    r10 = v5393;

    // 0x141ffad04: sub rsi, rdi
    rsi = v5614;

    // 0x141ffad20: mov r14, r15
    r14 = v5645;

    // 0x141ffad23: xor r14, rbx
    r14 = v5649;

    // 0x141ffad2a: mov rax, r14
    rax = v5660;

    // 0x141ffad31: mov rdi, r13
    rdi = v4844;

    // 0x141ffad40: mov r8, r14
    r8 = v5660;

    // 0x141ffad64: mov r12, r15
    r12 = v5645;

    // 0x141ffad67: xor r12, rsi
    r12 = v5733;

    // 0x141ffad6e: mov rax, r12
    rax = v5744;

    // 0x141ffad75: mov r13, r12
    r13 = v5744;

    // 0x141ffad94: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3382;

    // 0x141ffada5: add r14, qword ptr [rbp - 0x18]
    r14 = v5130;

    // 0x141ffadb3: sub r12, r14
    r12 = v5824;

    // 0x141ffade3: mov rbx, r15
    rbx = v5645;

    // 0x141ffade6: xor rbx, rsi
    rbx = v5874;

    // 0x141ffaded: mov rax, rbx
    rax = v5885;

    // 0x141ffadf4: mov r13, rbx
    r13 = v5885;

    // 0x141ffae1d: mov rax, rcx
    rax = v5953;

    // 0x141ffae31: mov r13, r15
    r13 = v5645;

    // 0x141ffae3b: xor r13, rdi
    r13 = v5968;

    // 0x141ffae42: mov rsi, r13
    rsi = v5990;

    // 0x141ffae49: mov rbx, r13
    rbx = v5990;

    // 0x141ffae8a: xor r15, rax
    r15 = v6083;

    // 0x141ffae91: mov rsi, r15
    rsi = v6092;

    // 0x141ffae98: mov r11, r15
    r11 = v6092;

    // 0x141ffaeb6: mov rax, r11
    rax = v6136;

    // 0x141ffaeb9: sub rax, qword ptr [rbp - 0x18]
    rax = v6154;

    // 0x141ffaebd: sub rax, qword ptr [rbp - 0x28]
    rax = v6156;

    // 0x141ffaec1: sub rax, r9
    rax = v6164;

    // 0x141ffaec4: sub rax, r12
    rax = v6172;

    // 0x141ffaed4: add r14, qword ptr [rbp - 0xc0]
    r14 = v2792;

    // 0x141ffaedb: add r14, r12
    r14 = v6198;

    // 0x141ffaef5: mov r10, rdx
    r10 = v6226;

    // 0x141ffaefc: add rax, rcx
    rax = v6216;

    // 0x141ffaf03: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3054;

    // 0x141ffaf0a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x141ffaf0e: sub rdi, r9
    rdi = t3;

    // 0x141ffaf11: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4669;

    // 0x141ffaf26: mov r8, qword ptr [rbp - 0x70]
    r8 = v4844;

    // 0x141ffaf2d: lea rax, [r9 + rcx]
    rax = v6269;

    // 0x141ffaf31: sub rsi, rax
    rsi = t4;

    // 0x141ffaf3e: add rdx, rsi
    rdx = t5;

    // 0x141ffaf46: sub rdi, rcx
    rdi = v6273;

    // 0x141ffaf49: sub rdi, rdx
    rdi = v6322;

    // 0x141ffaf6a: mov rsi, r11
    rsi = v6357;

    // 0x141ffaf6d: sub rsi, r9
    rsi = t6;

    // 0x141ffaf70: sub rsi, rdx
    rsi = v6367;

    // 0x141ffaf73: sub rsi, rcx
    rsi = v6375;

    // 0x141ffaf76: add rdx, rax
    rdx = v6298;

    // 0x141ffaf79: mov rax, qword ptr [rbp - 0x38]
    rax = v5380;

    // 0x141ffaf7d: or rax, qword ptr [rbp - 0xa0]
    rax = v5565;

    // 0x141ffaf88: mov r8, rax
    r8 = v6401;

    // 0x141ffaf8b: or r8, qword ptr [rbp - 0x10]
    r8 = v5010;

    // 0x141ffaf93: mov rcx, rdi
    rcx = v6330;

    // 0x141ffaf96: mov rax, rdi
    rax = v6330;

    // 0x141ffaf9d: sub rsi, rax
    rsi = v6383;

    // 0x141ffafa0: sub rcx, rax
    rcx = v6439;

    // 0x141ffafa3: add rdx, rax
    rdx = v6391;

    // 0x141ffafab: sub rcx, rsi
    rcx = v6455;

    // 0x141ffafae: add rdx, rsi
    rdx = v6463;

    // 0x141ffafb5: add rdx, rcx
    rdx = v6483;

    // 0x141ffafbd: mov r15, qword ptr [rbp - 0x40]
    r15 = v3015;

    // 0x141ffafc1: mov r8, r15
    r8 = v6505;

    // 0x141ffafc7: mov rax, r15
    rax = v6505;

    // 0x141ffafd8: mov r13, r9
    r13 = v6532;

    // 0x141ffafe6: add r13, r12
    r13 = v6545;

    // 0x141ffaff0: mov rsi, rcx
    rsi = v6557;

    // 0x141ffaff7: add rsi, r13
    rsi = v6549;

    // 0x141ffb014: mov rbx, rsi
    rbx = v6570;

    // 0x141ffb01a: add rbx, rbx
    rbx = v6598;

    // 0x141ffb01d: add rsi, r10
    rsi = v6594;

    // 0x141ffb020: mov r14, rsi
    r14 = v6613;

    // 0x141ffb023: sub rsi, rbx
    rsi = v6613;

    // 0x141ffb06a: mov r8, rdi
    r8 = v6587;

    // 0x141ffb0a4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4013;

    // 0x141ffb0b6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4073;

    // 0x141ffb0cf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4144;

    // 0x141ffb11b: mov r13, qword ptr [rbp - 0x30]
    r13 = v6421;

    // 0x141ffb11f: or r13, r10
    r13 = v6922;

    // 0x141ffb12c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2818;

    // 0x141ffb130: imul rax, rbx
    rax = t7;

    // 0x141ffb134: sub rbx, r8
    rbx = t8;

    // 0x141ffb137: imul rbx, r13
    rbx = v6946;

    // 0x141ffb13b: mov r15, rsi
    r15 = v6901;

    // 0x141ffb141: add r8, rbx
    r8 = t9;

    // 0x141ffb144: sub r15, rbx
    r15 = t10;

    // 0x141ffb147: mov r9, qword ptr [rbp - 0x20]
    r9 = v5834;

    // 0x141ffb14f: sub rax, r8
    rax = t11;

    // 0x141ffb152: add r8, r15
    r8 = v6968;

    // 0x141ffb155: sub rax, r15
    rax = v6990;

    // 0x141ffb158: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6226;

    // 0x141ffb160: add rax, r8
    rax = v6998;

    // 0x141ffb163: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2831;

    // 0x141ffb16a: mov r15, qword ptr [rbp - 0x38]
    r15 = v6401;

    // 0x141ffb175: sub rsi, r14
    rsi = v7044;

    // 0x141ffb178: mov r8, r9
    r8 = v6984;

    // 0x141ffb17f: add rsi, r14
    rsi = v7040;

    // 0x141ffb182: add rdi, rsi
    rdi = v7028;

    // 0x141ffb18c: add rsi, rdi
    rsi = v7074;

    // 0x141ffb18f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2961;

    // 0x141ffb193: sub rdi, rcx
    rdi = v7102;

    // 0x141ffb196: mov r9, rbx
    r9 = v7014;

    // 0x141ffb199: or r9, r8
    r9 = v7060;

    // 0x141ffb19c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5497;

    // 0x141ffb1b4: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4202;

    // 0x141ffb1c3: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2673;

    // 0x141ffb1ca: mov r8, qword ptr [rbp - 0x18]
    r8 = v6250;

    // 0x141ffb1dd: setne al
    rax = t12;

    // 0x141ffb1e0: mov dl, byte ptr [rbp - 3]
    rdx = t13;

    // 0x141ffb1e3: or al, dl
    rax = t12;

    // 0x141ffb1f3: or rax, r9
    rax = v7222;

    // 0x141ffb1fa: mov rsi, r9
    rsi = v7114;

    // 0x141ffb201: mov rdx, rdi
    rdx = v7104;

    // 0x141ffb204: imul rdx, rax
    rdx = v7266;

    // 0x141ffb208: add rdx, rcx
    rdx = v7268;

    // 0x141ffb219: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3184;

    // 0x141ffb220: add rdi, rdx
    rdi = t14;

    // 0x141ffb223: mov r9, qword ptr [rbp - 0x88]
    r9 = v4669;

    // 0x141ffb22a: or r9, qword ptr [rbp - 0x80]
    r9 = v4863;

    // 0x141ffb22e: or r9, qword ptr [rbp - 0x10]
    r9 = v5010;

    // 0x141ffb232: mov rcx, r9
    rcx = v7312;

    // 0x141ffb239: mov r8, qword ptr [rbp - 0x90]
    r8 = v3953;

    // 0x141ffb240: sub r8, rcx
    r8 = v7325;

    // 0x141ffb246: mov rdx, r8
    rdx = v7335;

    // 0x141ffb262: sub rdi, rcx
    rdi = v7295;

    // 0x141ffb265: sub rdi, rdx
    rdi = v7367;

    // 0x141ffb268: add rcx, r8
    rcx = v7355;

    // 0x141ffb26b: add rcx, rdx
    rcx = v7383;

    // 0x141ffb272: add rcx, rdi
    rcx = v7391;

    // 0x141ffb27f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2989;

    // 0x141ffb286: sub rdi, rbx
    rdi = v7415;

    // 0x141ffb28e: mov r15, qword ptr [rbp - 0x140]
    r15 = v2976;

    // 0x141ffb295: sbb r15, r12
    r15 = v7427;

    // 0x141ffb2a1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3382;

    // 0x141ffb2ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v5953;

    // 0x141ffb2b9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4844;

    // 0x141ffb2cb: or rdx, r15
    rdx = v7491;

    // 0x141ffb2ce: add rax, rbx
    rax = v7413;

    // 0x141ffb2f3: mov r12, rsi
    r12 = v7468;

    // 0x141ffb310: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2844;

    // 0x141ffb331: mov r15, qword ptr [rbp - 0x150]
    r15 = v3002;

    // 0x141ffb338: sub r15, rcx
    r15 = t15;

    // 0x141ffb33b: imul r13, r15
    r13 = v7623;

    // 0x141ffb342: sub rdx, r13
    rdx = t16;

    // 0x141ffb34f: add rbx, rdx
    rbx = t17;

    // 0x141ffb352: add rcx, r13
    rcx = t18;

    // 0x141ffb355: mov rdx, r15
    rdx = v7623;

    // 0x141ffb35b: mov r13, qword ptr [rbp - 0x20]
    r13 = v5834;

    // 0x141ffb363: add rcx, rbx
    rcx = v7661;

    // 0x141ffb366: sub rdx, rbx
    rdx = v7671;

    // 0x141ffb369: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6226;

    // 0x141ffb371: add rdx, rcx
    rdx = v7685;

    // 0x141ffb391: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3015;

    // 0x141ffb39c: mov r15, qword ptr [rbp - 0x38]
    r15 = v6401;

    // 0x141ffb3a0: or r9, r15
    r9 = v7766;

    // 0x141ffb3a7: add r9, r8
    r9 = v7743;

    // 0x141ffb3aa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5645;

    // 0x141ffb3bb: sub rcx, rdx
    rcx = v7801;

    // 0x141ffb3be: add rdx, r9
    rdx = v7779;

    // 0x141ffb3c5: add rdx, rcx
    rdx = v7817;

    // 0x141ffb3cf: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3028;

    // 0x141ffb3d6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6833;

    // 0x141ffb3da: sub rcx, rdx
    rcx = v7848;

    // 0x141ffb3dd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7235;

    // 0x141ffb3e1: imul rcx, rdi
    rcx = v7852;

    // 0x141ffb3e5: add rcx, rdx
    rcx = v7862;

    // 0x141ffb3ef: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3223;

    // 0x141ffb3f6: add rsi, qword ptr [rbp - 0xb0]
    rsi = v7885;

    // 0x141ffb407: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3242;

    // 0x141ffb40e: add rdx, rcx
    rdx = t19;

    // 0x141ffb411: or r10, qword ptr [rbp - 0x10]
    r10 = v6922;

    // 0x141ffb415: imul r10, rdx
    r10 = v7899;

    // 0x141ffb419: sub rsi, r10
    rsi = t20;

    // 0x141ffb41c: add rsi, rcx
    rsi = t21;

    // 0x141ffb423: sub rdx, r10
    rdx = t22;

    // 0x141ffb426: sub rdx, rsi
    rdx = v7938;

    // 0x141ffb42e: add r10, rax
    r10 = t23;

    // 0x141ffb431: add r10, rsi
    r10 = v7958;

    // 0x141ffb434: add r10, rdx
    r10 = v7966;

    // 0x141ffb43e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3041;

    // 0x141ffb445: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3759;

    // 0x141ffb44c: sub rdx, rcx
    rdx = t24;

    // 0x141ffb453: sub r11, rcx
    r11 = t25;

    // 0x141ffb456: sub r11, rdx
    r11 = v8009;

    // 0x141ffb45d: add r11, rdx
    r11 = v8005;

    // 0x141ffb460: add rcx, r11
    rcx = v7993;

    // 0x141ffb46a: add r11, rcx
    r11 = v8037;

    // 0x141ffb474: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3054;

    // 0x141ffb47b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3887;

    // 0x141ffb482: sub rcx, rdx
    rcx = v8076;

    // 0x141ffb485: imul rcx, rdi
    rcx = v8080;

    // 0x141ffb489: add rcx, rdx
    rcx = v8088;

    // 0x141ffb49d: mov rdi, r12
    rdi = v7558;

    // 0x141ffb4c4: mov r8, r12
    r8 = v7558;

    // 0x141ffb4ff: mov r9, qword ptr [rbp - 0x180]
    r9 = v3067;

    // 0x141ffb506: imul r8, r9
    r8 = t26;

    // 0x141ffb50a: sub r9, rdx
    r9 = t27;

    // 0x141ffb516: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4669;

    // 0x141ffb521: add rdx, rcx
    rdx = v8179;

    // 0x141ffb527: mov r10, qword ptr [rbp - 0x80]
    r10 = v4863;

    // 0x141ffb52f: add rcx, rax
    rcx = v8268;

    // 0x141ffb532: sub r9, rcx
    r9 = v8214;

    // 0x141ffb53d: sub rsi, rax
    rsi = v8292;

    // 0x141ffb540: sub rsi, r9
    rsi = v8300;

    // 0x141ffb550: sub r8, rdx
    r8 = t28;

    // 0x141ffb553: add rdx, rax
    rdx = v8250;

    // 0x141ffb556: sub r8, rax
    r8 = v8326;

    // 0x141ffb559: add rdx, r9
    rdx = v8334;

    // 0x141ffb55c: sub r8, r9
    r8 = v8342;

    // 0x141ffb563: add rdx, rcx
    rdx = v8350;

    // 0x141ffb566: sub r8, rcx
    r8 = v8358;

    // 0x141ffb56d: add r8, rdx
    r8 = v8370;

    // 0x141ffb577: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x141ffb57e: mov rax, qword ptr [rbp - 0xf0]
    rax = v6136;

    // 0x141ffb588: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7134;

    // 0x141ffb58c: sub rax, rsi
    rax = v8413;

    // 0x141ffb58f: mov rdx, rax
    rdx = v8423;

    // 0x141ffb5a3: add rax, rsi
    rax = v8421;

    // 0x141ffb5da: mov r8, qword ptr [rbp - 0x178]
    r8 = v2974;

    // 0x141ffb5e4: mov rdx, rcx
    rdx = v8503;

    // 0x141ffb5f4: add rcx, rax
    rcx = v8515;

    // 0x141ffb608: mov rdi, r10
    rdi = v8266;

    // 0x141ffb627: add rcx, rdi
    rcx = v8556;

    // 0x141ffb62f: sub rdi, rcx
    rdi = v8552;

    // 0x141ffb63c: add rdx, rdi
    rdx = v8578;

    // 0x141ffb643: sub rdi, rdx
    rdi = v8570;

    // 0x141ffb650: add rsi, rdi
    rsi = v8600;

    // 0x141ffb657: sub rdi, rsi
    rdi = v8592;

    // 0x141ffb65a: mov r9, rdi
    r9 = v8614;

    // 0x141ffb667: add rdi, r9
    rdi = v8624;

    // 0x141ffb66e: add rax, r8
    rax = v8501;

    // 0x141ffb671: add rax, rcx
    rax = v8638;

    // 0x141ffb674: add rax, rdx
    rax = v8646;

    // 0x141ffb677: add rax, rsi
    rax = v8654;

    // 0x141ffb67a: add rax, rdi
    rax = v8662;

    // 0x141ffb68e: mov r12, r14
    r12 = v7147;

    // 0x141ffb698: pop rbp
    rbp = v2057;

    // 0x140412536: mov rsp, r12
    rsp = v8696;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6495;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7020;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7094;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7272;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7403;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7707;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7829;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7866;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7974;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8057;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8092;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8390;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8780;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8724;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8724;

    // 0x1401b0898: imul rdx, rax
    rdx = t29;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8854;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t30;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8854;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t31;

    // 0x1401b08aa: shr rbx, cl
    rbx = t32;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t33;

    // 0x1401b08b0: imul rbx, rax
    rbx = t34;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t35;

    // 0x1401b08c1: imul rax, rbx
    rax = t36;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t37;

    // 0x1401b08d2: xor rcx, rax
    rcx = t38;

    // 0x1401b08df: imul rax, rbx
    rax = t39;

    // 0x1401b08ed: xor r8, rax
    r8 = t40;

    // 0x1401b08fa: imul rax, rbx
    rax = t41;

    // 0x1401b0905: sub r9, rax
    r9 = t42;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t43;
    *(uint8_t*)0x7fff001fee4e = t44;
    *(uint8_t*)0x7fff001fee4d = t45;
    *(uint8_t*)0x7fff001fee4c = t46;
    *(uint8_t*)0x7fff001fee4b = t47;
    *(uint8_t*)0x7fff001fee4a = t48;
    *(uint8_t*)0x7fff001fee49 = t49;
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
    *(uint8_t*)0x7fff001fee77 = t50;
    *(uint8_t*)0x7fff001fee76 = t51;
    *(uint8_t*)0x7fff001fee75 = t52;
    *(uint8_t*)0x7fff001fee74 = t53;
    *(uint8_t*)0x7fff001fee73 = t54;
    *(uint8_t*)0x7fff001fee72 = t55;
    *(uint8_t*)0x7fff001fee71 = t56;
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
    *(uint8_t*)0x7fff001fee97 = t57;
    *(uint8_t*)0x7fff001fee96 = t58;
    *(uint8_t*)0x7fff001fee95 = t59;
    *(uint8_t*)0x7fff001fee94 = t60;
    *(uint8_t*)0x7fff001fee93 = t61;
    *(uint8_t*)0x7fff001fee92 = t62;
    *(uint8_t*)0x7fff001fee91 = t63;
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
    *(uint8_t*)0x7fff001feecf = t64;
    *(uint8_t*)0x7fff001feece = t65;
    *(uint8_t*)0x7fff001feecd = t66;
    *(uint8_t*)0x7fff001feecc = t67;
    *(uint8_t*)0x7fff001feecb = t68;
    *(uint8_t*)0x7fff001feeca = t69;
    *(uint8_t*)0x7fff001feec9 = t70;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t71;
    *(uint8_t*)0x7fff001fee26 = t72;
    *(uint8_t*)0x7fff001fee25 = t73;
    *(uint8_t*)0x7fff001fee24 = t74;
    *(uint8_t*)0x7fff001fee23 = t75;
    *(uint8_t*)0x7fff001fee22 = t76;
    *(uint8_t*)0x7fff001fee21 = t77;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t78;
    *(uint8_t*)0x7fff001fef2e = t79;
    *(uint8_t*)0x7fff001fef2d = t80;
    *(uint8_t*)0x7fff001fef2c = t81;
    *(uint8_t*)0x7fff001fef2b = t82;
    *(uint8_t*)0x7fff001fef2a = t83;
    *(uint8_t*)0x7fff001fef29 = t84;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t85;
    *(uint8_t*)0x7fff001fef3e = t86;
    *(uint8_t*)0x7fff001fef3d = t87;
    *(uint8_t*)0x7fff001fef3c = t88;
    *(uint8_t*)0x7fff001fef3b = t89;
    *(uint8_t*)0x7fff001fef3a = t90;
    *(uint8_t*)0x7fff001fef39 = t91;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t92;
    *(uint8_t*)0x7fff001fef46 = t93;
    *(uint8_t*)0x7fff001fef45 = t94;
    *(uint8_t*)0x7fff001fef44 = t95;
    *(uint8_t*)0x7fff001fef43 = t96;
    *(uint8_t*)0x7fff001fef42 = t97;
    *(uint8_t*)0x7fff001fef41 = t98;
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
    *(uint8_t*)0x7fff001fef67 = t99;
    *(uint8_t*)0x7fff001fef66 = t100;
    *(uint8_t*)0x7fff001fef65 = t101;
    *(uint8_t*)0x7fff001fef64 = t102;
    *(uint8_t*)0x7fff001fef63 = t103;
    *(uint8_t*)0x7fff001fef62 = t104;
    *(uint8_t*)0x7fff001fef61 = t105;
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
    *(uint8_t*)0x7fff001fef97 = t106;
    *(uint8_t*)0x7fff001fef96 = t107;
    *(uint8_t*)0x7fff001fef95 = t108;
    *(uint8_t*)0x7fff001fef94 = t109;
    *(uint8_t*)0x7fff001fef93 = t110;
    *(uint8_t*)0x7fff001fef92 = t111;
    *(uint8_t*)0x7fff001fef91 = t112;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t113;
    *(uint8_t*)0x7fff001fef9e = t114;
    *(uint8_t*)0x7fff001fef9d = t115;
    *(uint8_t*)0x7fff001fef9c = t116;
    *(uint8_t*)0x7fff001fef9b = t117;
    *(uint8_t*)0x7fff001fef9a = t118;
    *(uint8_t*)0x7fff001fef99 = t119;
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
    *(uint8_t*)0x7fff001fefb7 = t120;
    *(uint8_t*)0x7fff001fefb6 = t121;
    *(uint8_t*)0x7fff001fefb5 = t122;
    *(uint8_t*)0x7fff001fefb4 = t123;
    *(uint8_t*)0x7fff001fefb3 = t124;
    *(uint8_t*)0x7fff001fefb2 = t125;
    *(uint8_t*)0x7fff001fefb1 = t126;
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

    // 0x1403fd7bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003a9ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003a9cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ffa34c: push rbp
    *(uint8_t*)0x7fff001fee37 = t99;
    *(uint8_t*)0x7fff001fee36 = t100;
    *(uint8_t*)0x7fff001fee35 = t101;
    *(uint8_t*)0x7fff001fee34 = t102;
    *(uint8_t*)0x7fff001fee33 = t103;
    *(uint8_t*)0x7fff001fee32 = t104;
    *(uint8_t*)0x7fff001fee31 = t105;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ffa35b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xa9;
    *(uint8_t*)0x7fff001fed76 = 0x87;
    *(uint8_t*)0x7fff001fed75 = 0x70;
    *(uint8_t*)0x7fff001fed74 = 0x77;
    *(uint8_t*)0x7fff001fed73 = 0x66;
    *(uint8_t*)0x7fff001fed72 = 0x42;
    *(uint8_t*)0x7fff001fed71 = 0x39;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x141ffa367: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t127;
    *(uint8_t*)0x7fff001fee06 = t128;
    *(uint8_t*)0x7fff001fee05 = t129;
    *(uint8_t*)0x7fff001fee04 = t130;
    *(uint8_t*)0x7fff001fee03 = t131;
    *(uint8_t*)0x7fff001fee02 = t132;
    *(uint8_t*)0x7fff001fee01 = t133;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141ffa370: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t134;
    *(uint8_t*)0x7fff001fedd6 = t135;
    *(uint8_t*)0x7fff001fedd5 = t136;
    *(uint8_t*)0x7fff001fedd4 = t137;
    *(uint8_t*)0x7fff001fedd3 = t138;
    *(uint8_t*)0x7fff001fedd2 = t139;
    *(uint8_t*)0x7fff001fedd1 = t140;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141ffa379: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x141ffa3a4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf61c75b870c4ab49;

    // 0x141ffa3b7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf61c75b870c4ab4a;

    // 0x141ffa407: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t141;
    *(uint8_t*)0x7fff001fedde = t142;
    *(uint8_t*)0x7fff001feddd = t143;
    *(uint8_t*)0x7fff001feddc = t144;
    *(uint8_t*)0x7fff001feddb = t145;
    *(uint8_t*)0x7fff001fedda = t146;
    *(uint8_t*)0x7fff001fedd9 = t147;
    *(uint64_t*)0x7fff001fedd8 = v2961;

    // 0x141ffa41b: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2976;

    // 0x141ffa42a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2989;

    // 0x141ffa439: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t148;
    *(uint8_t*)0x7fff001fece6 = t149;
    *(uint8_t*)0x7fff001fece5 = t150;
    *(uint8_t*)0x7fff001fece4 = t151;
    *(uint8_t*)0x7fff001fece3 = t152;
    *(uint8_t*)0x7fff001fece2 = t153;
    *(uint8_t*)0x7fff001fece1 = t154;
    *(uint64_t*)0x7fff001fece0 = v3002;

    // 0x141ffa448: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3015;

    // 0x141ffa454: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t155;
    *(uint8_t*)0x7fff001fecce = t156;
    *(uint8_t*)0x7fff001feccd = t157;
    *(uint8_t*)0x7fff001feccc = t158;
    *(uint8_t*)0x7fff001feccb = t159;
    *(uint8_t*)0x7fff001fecca = t160;
    *(uint8_t*)0x7fff001fecc9 = t161;
    *(uint64_t*)0x7fff001fecc8 = v3028;

    // 0x141ffa463: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t162;
    *(uint8_t*)0x7fff001fecc6 = t163;
    *(uint8_t*)0x7fff001fecc5 = t164;
    *(uint8_t*)0x7fff001fecc4 = t165;
    *(uint8_t*)0x7fff001fecc3 = t166;
    *(uint8_t*)0x7fff001fecc2 = t167;
    *(uint8_t*)0x7fff001fecc1 = t168;
    *(uint64_t*)0x7fff001fecc0 = v3041;

    // 0x141ffa472: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t169;
    *(uint8_t*)0x7fff001fed7e = t170;
    *(uint8_t*)0x7fff001fed7d = t171;
    *(uint8_t*)0x7fff001fed7c = t172;
    *(uint8_t*)0x7fff001fed7b = t173;
    *(uint8_t*)0x7fff001fed7a = t174;
    *(uint8_t*)0x7fff001fed79 = t175;
    *(uint64_t*)0x7fff001fed78 = v3054;

    // 0x141ffa481: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t176;
    *(uint8_t*)0x7fff001fecb6 = t177;
    *(uint8_t*)0x7fff001fecb5 = t178;
    *(uint8_t*)0x7fff001fecb4 = t179;
    *(uint8_t*)0x7fff001fecb3 = t180;
    *(uint8_t*)0x7fff001fecb2 = t181;
    *(uint8_t*)0x7fff001fecb1 = t182;
    *(uint64_t*)0x7fff001fecb0 = v3067;

    // 0x141ffa4a2: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v2953;

    // 0x141ffa4e3: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xf5;
    *(uint8_t*)0x7fff001fed16 = 0x63;
    *(uint8_t*)0x7fff001fed15 = 0x21;
    *(uint8_t*)0x7fff001fed14 = 0x71;
    *(uint8_t*)0x7fff001fed13 = 0x10;
    *(uint8_t*)0x7fff001fed12 = 0x25;
    *(uint8_t*)0x7fff001fed11 = 0x98;
    *(uint64_t*)0x7fff001fed10 = v3145;

    // 0x141ffa4f0: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3165;

    // 0x141ffa4fa: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t183;
    *(uint8_t*)0x7fff001fed1e = t184;
    *(uint8_t*)0x7fff001fed1d = t185;
    *(uint8_t*)0x7fff001fed1c = t186;
    *(uint8_t*)0x7fff001fed1b = t187;
    *(uint8_t*)0x7fff001fed1a = t188;
    *(uint8_t*)0x7fff001fed19 = t189;
    *(uint64_t*)0x7fff001fed18 = v3184;

    // 0x141ffa50e: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x53;
    *(uint8_t*)0x7fff001fecee = 0x32;
    *(uint8_t*)0x7fff001feced = 0x21;
    *(uint8_t*)0x7fff001fecec = 0x47;
    *(uint8_t*)0x7fff001feceb = 0x96;
    *(uint8_t*)0x7fff001fecea = 0x46;
    *(uint8_t*)0x7fff001fece9 = 0x9c;
    *(uint64_t*)0x7fff001fece8 = v3205;

    // 0x141ffa518: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xac;
    *(uint8_t*)0x7fff001fecde = 0xcd;
    *(uint8_t*)0x7fff001fecdd = 0x5e;
    *(uint8_t*)0x7fff001fecdc = 0xb9;
    *(uint8_t*)0x7fff001fecdb = 0x69;
    *(uint8_t*)0x7fff001fecda = 0x99;
    *(uint8_t*)0x7fff001fecd9 = 0x73;
    *(uint64_t*)0x7fff001fecd8 = v3223;

    // 0x141ffa522: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t190;
    *(uint8_t*)0x7fff001fecd6 = t191;
    *(uint8_t*)0x7fff001fecd5 = t192;
    *(uint8_t*)0x7fff001fecd4 = t193;
    *(uint8_t*)0x7fff001fecd3 = t194;
    *(uint8_t*)0x7fff001fecd2 = t195;
    *(uint8_t*)0x7fff001fecd1 = t196;
    *(uint64_t*)0x7fff001fecd0 = v3242;

    // 0x141ffa52c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2890;

    // 0x141ffa53e: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xd96f7e1cadb4c85d;

    // 0x141ffa545: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141ffa555: cmp r11, r8
    *(bytes<0>*)<sym> = 0xd96f7e1cadb4c85e;

    // 0x141ffa580: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3311;

    // 0x141ffa591: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x5e40fcf3c59b3586;

    // 0x141ffa60a: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v2974;

    // 0x141ffa65e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3382;

    // 0x141ffa676: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v3625;

    // 0x141ffa6f3: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3759;

    // 0x141ffa732: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3823;

    // 0x141ffa771: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3887;

    // 0x141ffa7b7: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xa;
    *(uint8_t*)0x7fff001feda6 = 0x9c;
    *(uint8_t*)0x7fff001feda5 = 0x5e;
    *(uint8_t*)0x7fff001feda4 = 0x8f;
    *(uint8_t*)0x7fff001feda3 = 0xef;
    *(uint8_t*)0x7fff001feda2 = 0xba;
    *(uint8_t*)0x7fff001feda1 = 0x77;
    *(uint64_t*)0x7fff001feda0 = v3953;

    // 0x141ffa7e8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4013;

    // 0x141ffa816: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x44;
    *(uint8_t*)0x7fff001fed36 = 0x7a;
    *(uint8_t*)0x7fff001fed35 = 0x42;
    *(uint8_t*)0x7fff001fed34 = 0x6b;
    *(uint8_t*)0x7fff001fed33 = 0x52;
    *(uint8_t*)0x7fff001fed32 = 0x49;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v4073;

    // 0x141ffa844: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2844;

    // 0x141ffa84b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x25;
    *(uint8_t*)0x7fff001fed3e = 0xc5;
    *(uint8_t*)0x7fff001fed3d = 0x99;
    *(uint8_t*)0x7fff001fed3c = 0x48;
    *(uint8_t*)0x7fff001fed3b = 0x48;
    *(uint8_t*)0x7fff001fed3a = 0xc6;
    *(uint8_t*)0x7fff001fed39 = 0x44;
    *(uint64_t*)0x7fff001fed38 = v4144;

    // 0x141ffa879: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x7f;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0x59;
    *(uint8_t*)0x7fff001fed24 = 0xee;
    *(uint8_t*)0x7fff001fed23 = 0xa0;
    *(uint8_t*)0x7fff001fed22 = 0xbf;
    *(uint8_t*)0x7fff001fed21 = 0xed;
    *(uint64_t*)0x7fff001fed20 = v4202;

    // 0x141ffa9bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x40a279f0ee4e1fe4;

    // 0x141ffa9f7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4669;

    // 0x141ffaa90: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x24;

    // 0x141ffaa9c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4863;

    // 0x141ffaadd: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141ffab08: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7ce52146cfa76b58;

    // 0x141ffab1c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5010;

    // 0x141ffac3e: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5130;

    // 0x141ffac48: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5380;

    // 0x141ffac53: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xbc;
    *(uint8_t*)0x7fff001fed56 = 0x5f;
    *(uint8_t*)0x7fff001fed55 = 0xf6;
    *(uint8_t*)0x7fff001fed54 = 0xfc;
    *(uint8_t*)0x7fff001fed53 = 0xeb;
    *(uint8_t*)0x7fff001fed52 = 0x6e;
    *(uint8_t*)0x7fff001fed51 = 0x8e;
    *(uint64_t*)0x7fff001fed50 = v5397;

    // 0x141ffaca4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x77;
    *(uint8_t*)0x7fff001fed66 = 0x84;
    *(uint8_t*)0x7fff001fed65 = 0xf4;
    *(uint8_t*)0x7fff001fed64 = 0x39;
    *(uint8_t*)0x7fff001fed63 = 0x35;
    *(uint8_t*)0x7fff001fed62 = 0x62;
    *(uint8_t*)0x7fff001fed61 = 0x7;
    *(uint64_t*)0x7fff001fed60 = v5497;

    // 0x141ffacdf: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5565;

    // 0x141ffacf0: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0xfb;
    *(uint8_t*)0x7fff001fed2e = 0xf8;
    *(uint8_t*)0x7fff001fed2d = 0xf1;
    *(uint8_t*)0x7fff001fed2c = 0xc6;
    *(uint8_t*)0x7fff001fed2b = 0x3e;
    *(uint8_t*)0x7fff001fed2a = 0x2a;
    *(uint8_t*)0x7fff001fed29 = 0x17;
    *(uint64_t*)0x7fff001fed28 = v5594;

    // 0x141ffad00: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5393;

    // 0x141ffad34: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x1d;
    *(uint8_t*)0x7fff001fedc6 = 0xe6;
    *(uint8_t*)0x7fff001fedc5 = 0x47;
    *(uint8_t*)0x7fff001fedc4 = 0xfa;
    *(uint8_t*)0x7fff001fedc3 = 0x6c;
    *(uint8_t*)0x7fff001fedc2 = 0x54;
    *(uint8_t*)0x7fff001fedc1 = 0x61;
    *(uint64_t*)0x7fff001fedc0 = v4844;

    // 0x141ffadb9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5834;

    // 0x141ffadce: cmp r13, rax
    *(bytes<0>*)<sym> = 0x784fb28550562937;

    // 0x141ffadd5: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141ffae17: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbe3e2796da05de84;

    // 0x141ffae20: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5953;

    // 0x141ffae34: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5645;

    // 0x141ffae72: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb53758d002d99279;

    // 0x141ffae7a: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141ffaeaf: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x36;
    *(uint8_t*)0x7fff001fed46 = 0xe9;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0xde;
    *(uint8_t*)0x7fff001fed43 = 0x34;
    *(uint8_t*)0x7fff001fed42 = 0x2b;
    *(uint8_t*)0x7fff001fed41 = 0xaa;
    *(uint64_t*)0x7fff001fed40 = v6136;

    // 0x141ffaef8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6226;

    // 0x141ffaeff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x4c;
    *(uint8_t*)0x7fff001fee1e = 0x48;
    *(uint8_t*)0x7fff001fee1d = 0x46;
    *(uint8_t*)0x7fff001fee1c = 0xf7;
    *(uint8_t*)0x7fff001fee1b = 0x46;
    *(uint8_t*)0x7fff001fee1a = 0x94;
    *(uint8_t*)0x7fff001fee19 = 0x7b;
    *(uint64_t*)0x7fff001fee18 = v6250;

    // 0x141ffaf84: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6401;

    // 0x141ffaf8f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6421;

    // 0x141ffb038: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffb073: cmp r12, r13
    *(bytes<0>*)<sym> = v6545;

    // 0x141ffb079: cmp rdi, r13
    *(bytes<0>*)<sym> = v6587;

    // 0x141ffb097: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffb0c1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6833;

    // 0x141ffb1bf: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7134;

    // 0x141ffb1ce: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = 0x4c;
    *(uint8_t*)0x7fff001fee46 = 0x48;
    *(uint8_t*)0x7fff001fee45 = 0x46;
    *(uint8_t*)0x7fff001fee44 = 0xf7;
    *(uint8_t*)0x7fff001fee43 = 0x46;
    *(uint8_t*)0x7fff001fee42 = 0x94;
    *(uint8_t*)0x7fff001fee41 = 0x7b;
    *(uint64_t*)0x7fff001fee40 = v7149;

    // 0x141ffb1d1: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
    *(uint64_t*)0x7fff001fee48 = v6495;

    // 0x141ffb1d5: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
    *(uint64_t*)0x7fff001fee70 = v7020;

    // 0x141ffb1d9: mov qword ptr [r14 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7094;

    // 0x141ffb1ef: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7222;

    // 0x141ffb1f6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7235;

    // 0x141ffb1fd: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7114;

    // 0x141ffb20b: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
    *(uint64_t*)0x7fff001fee90 = v7272;

    // 0x141ffb2d4: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v7403;

    // 0x141ffb2db: mov qword ptr [r14 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7507;

    // 0x141ffb2e2: mov qword ptr [r14 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7515;

    // 0x141ffb374: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v7707;

    // 0x141ffb3c8: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7829;

    // 0x141ffb3e8: mov qword ptr [r14 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v7866;

    // 0x141ffb437: mov qword ptr [r14 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
    *(uint64_t*)0x7fff001fef60 = v7974;

    // 0x141ffb46d: mov qword ptr [r14 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v8057;

    // 0x141ffb48c: mov qword ptr [r14 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
    *(uint64_t*)0x7fff001fef98 = v8092;

    // 0x141ffb570: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x9c;
    *(uint64_t*)0x7fff001fefb0 = v8390;

    // 0x141ffb5a6: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8447;

    // 0x141ffb5ba: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8468;

    // 0x141ffb5f7: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8523;

    // 0x140412539: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x14041253e;

    // 0x140412546: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x14041254a;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v8744;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t253;
    *(uint8_t*)0x7fff001fefee = t254;
    *(uint8_t*)0x7fff001fefed = t255;
    *(uint8_t*)0x7fff001fefec = t256;
    *(uint8_t*)0x7fff001fefeb = t257;
    *(uint8_t*)0x7fff001fefea = t258;
    *(uint8_t*)0x7fff001fefe9 = t259;
    *(uint64_t*)0x7fff001fefe8 = v8776;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t260;
    *(uint8_t*)0x7fff001fefe6 = t261;
    *(uint8_t*)0x7fff001fefe5 = t262;
    *(uint8_t*)0x7fff001fefe4 = t263;
    *(uint8_t*)0x7fff001fefe3 = t264;
    *(uint8_t*)0x7fff001fefe2 = t265;
    *(uint8_t*)0x7fff001fefe1 = t266;
    *(uint64_t*)0x7fff001fefe0 = v8774;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;
```
