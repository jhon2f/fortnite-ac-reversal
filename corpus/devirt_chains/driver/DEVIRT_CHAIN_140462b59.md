# Devirtualized pseudocode — chain driver_140462b59

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462b59` |
| seed | `0x40582431d21516ca` |
| insns_emulated | `4000` |
| expected_insns | `659` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x199e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 629 |
| raw mem_writes | 7532 |
| stmts after lifting | 8161 |
| constant-only writes before fold | 7525 |
| constant-only writes after fold  | 7525 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6965 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x19a0
```

## CSE common sub-expressions

```
    t1 = (v2842 - v2840)
    t2 = (v2854 + v2844)
    t3 = (v2869 + v2861)
    t4 = (v2932 + v2844)
    t5 = (v2939 - v2883)
    t6 = (v2955 + v2947)
    t7 = (v2969 ^ v2967)
    t8 = (v2973 * v2967)
    t9 = (v2984 >> 0x3c)
   t10 = (v2993 >> 0x20)
   t11 = (v2995 >> (zext<64>(extract<7:0>(v2986)) & 0x3f))
   t12 = (v3002 ^ v2980)
   t13 = (v3020 ^ v3018)
   t14 = (v3022 * v3018)
   t15 = (v3033 >> 0x3c)
   t16 = (v3042 >> 0x20)
   t17 = (v3044 >> (zext<64>(extract<7:0>(v3035)) & 0x3f))
   t18 = (v3016 * v2967)
   t19 = (v3051 ^ v3029)
   t20 = (v3062 * v3018)
   t21 = (v3069 ^ v3058)
   t22 = (v3082 ^ v3080)
   t23 = (v3095 * v3080)
   t24 = (v3106 >> 0x3c)
   t25 = (v3115 >> 0x20)
   t26 = (v3117 >> (zext<64>(extract<7:0>(v3108)) & 0x3f))
   t27 = (v3131 ^ v3073)
   t28 = (v3124 ^ v3102)
   t29 = (v3140 * v3080)
   t30 = (v3147 ^ v3058)
   t31 = (v3169 ^ v3151)
   t32 = (v3171 | v3133)
   t33 = concat(0x0, ((v3205 == 1) ? 0x1 : 0x0))
   t34 = (v3211 ^ v3209)
   t35 = (v3213 * v3209)
   t36 = (v3224 >> 0x3c)
   t37 = (v3233 >> 0x20)
   t38 = (v3235 >> (zext<64>(extract<7:0>(v3226)) & 0x3f))
   t39 = (v3242 ^ v3220)
   t40 = (v3249 * v3209)
   t41 = (v3256 ^ v3058)
   t42 = concat(0x0, ((v3275 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3281)
   t44 = (v4375 | v4377)
   t45 = (v4404 | v4368)
   t46 = (v4418 * v4411)
   t47 = (v4424 + v4420)
   t48 = (v4426 * v2050)
   t49 = concat(extract<63:8>(v4420), 0xb6)
   t50 = concat(extract<63:8>(v4436), 0x0)
   t51 = (v4530 * v4411)
   t52 = (v4536 + v4532)
   t53 = (v4548 + v4546)
   t54 = (v4538 * v2049)
   t55 = (v4590 * v4377)
   t56 = (v4592 + v2390)
   t57 = (v4757 * v4411)
   t58 = (v4767 ^ v4763)
   t59 = (v4769 * v4763)
   t60 = (v4780 >> 0x3c)
   t61 = (v4789 >> 0x20)
   t62 = (v4791 >> (zext<64>(extract<7:0>(v4782)) & 0x3f))
   t63 = (v4805 + v4759)
   t64 = (v4807 * v4765)
   t65 = (v4798 ^ v4776)
   t66 = (v4830 * v4763)
   t67 = (v4837 ^ v3058)
   t68 = (v4908 + v4883)
   t69 = (v4910 * v4596)
   t70 = (v4922 - v4918)
   t71 = (v4932 + v4918)
   t72 = (v4965 - v4936)
   t73 = (v4975 + v4967)
   t74 = concat(extract<63:8>(v4967), 0xb6)
   t75 = (v5026 - v5024)
   t76 = (v5115 - v4989)
   t77 = (v5129 - v4989)
   t78 = (v5131 - v5125)
   t79 = (v5189 + v5139)
   t80 = (v5223 + v4989)
   t81 = (v5233 - v4989)
   t82 = (v5235 - v5125)
   t83 = (v5259 - v5225)
   t84 = (v5281 + v5273)
   t85 = (v5225 + v5291)
   t86 = (v5309 + v5301)
   t87 = -(v5456)
   t88 = (v5517 + v4883)
   t89 = (v5519 * v5527)
   t90 = (v5291 + v5529)
   t91 = (v5546 - v5544)
   t92 = (v5529 + v5556)
   t93 = (v5108 - v5560)
   t94 = (v5576 + v5568)
   t95 = (v5590 - v5560)
   t96 = (v5210 - v5560)
   t97 = (v5638 + v5630)
   t98 = (v5556 + v5544)
   t99 = (v5672 + v5664)
  t100 = (v5753 * v5527)
  t101 = (v5759 + v5755)
  t102 = (v5755 - v5769)
  t103 = (v5781 + v5773)
  t104 = (v5773 - v5791)
  t105 = (v5803 + v5795)
  t106 = (v5825 + v5817)
  t107 = (v5847 + v5839)
  t108 = (v5769 + v4598)
  t109 = (v5861 + v5791)
  t110 = (v5901 + v5893)
  t111 = (v5903 + v5325)
  t112 = extract<63:56>(v2048)
  t113 = extract<55:48>(v2048)
  t114 = extract<47:40>(v2048)
  t115 = extract<39:32>(v2048)
  t116 = extract<31:24>(v2048)
  t117 = extract<23:16>(v2048)
  t118 = extract<15:8>(v2048)
  t119 = extract<63:56>(v2050)
  t120 = extract<55:48>(v2050)
  t121 = extract<47:40>(v2050)
  t122 = extract<39:32>(v2050)
  t123 = extract<31:24>(v2050)
  t124 = extract<23:16>(v2050)
  t125 = extract<15:8>(v2050)
  t126 = extract<63:56>(v2054)
  t127 = extract<55:48>(v2054)
  t128 = extract<47:40>(v2054)
  t129 = extract<39:32>(v2054)
  t130 = extract<31:24>(v2054)
  t131 = extract<23:16>(v2054)
  t132 = extract<15:8>(v2054)
  t133 = extract<63:56>(v2058)
  t134 = extract<55:48>(v2058)
  t135 = extract<47:40>(v2058)
  t136 = extract<39:32>(v2058)
  t137 = extract<31:24>(v2058)
  t138 = extract<23:16>(v2058)
  t139 = extract<15:8>(v2058)
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2053)
  t155 = extract<55:48>(v2053)
  t156 = extract<47:40>(v2053)
  t157 = extract<39:32>(v2053)
  t158 = extract<31:24>(v2053)
  t159 = extract<23:16>(v2053)
  t160 = extract<15:8>(v2053)
  t161 = extract<63:56>(v2055)
  t162 = extract<55:48>(v2055)
  t163 = extract<47:40>(v2055)
  t164 = extract<39:32>(v2055)
  t165 = extract<31:24>(v2055)
  t166 = extract<23:16>(v2055)
  t167 = extract<15:8>(v2055)
  t168 = extract<63:56>(v2057)
  t169 = extract<55:48>(v2057)
  t170 = extract<47:40>(v2057)
  t171 = extract<39:32>(v2057)
  t172 = extract<31:24>(v2057)
  t173 = extract<23:16>(v2057)
  t174 = extract<15:8>(v2057)
  t175 = extract<63:56>(v2403)
  t176 = extract<55:48>(v2403)
  t177 = extract<47:40>(v2403)
  t178 = extract<39:32>(v2403)
  t179 = extract<31:24>(v2403)
  t180 = extract<23:16>(v2403)
  t181 = extract<15:8>(v2403)
  t182 = extract<63:56>(v2059)
  t183 = extract<55:48>(v2059)
  t184 = extract<47:40>(v2059)
  t185 = extract<39:32>(v2059)
  t186 = extract<31:24>(v2059)
  t187 = extract<23:16>(v2059)
  t188 = extract<15:8>(v2059)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v2792)
  t197 = extract<55:48>(v2792)
  t198 = extract<47:40>(v2792)
  t199 = extract<39:32>(v2792)
  t200 = extract<31:24>(v2792)
  t201 = extract<23:16>(v2792)
  t202 = extract<15:8>(v2792)
  t203 = extract<63:56>(v2879)
  t204 = extract<55:48>(v2879)
  t205 = extract<47:40>(v2879)
  t206 = extract<39:32>(v2879)
  t207 = extract<31:24>(v2879)
  t208 = extract<23:16>(v2879)
  t209 = extract<15:8>(v2879)
  t210 = extract<63:56>(v2971)
  t211 = extract<55:48>(v2971)
  t212 = extract<47:40>(v2971)
  t213 = extract<39:32>(v2971)
  t214 = extract<31:24>(v2971)
  t215 = extract<23:16>(v2971)
  t216 = extract<15:8>(v2971)
  t217 = extract<63:56>(v3058)
  t218 = extract<55:48>(v3058)
  t219 = extract<47:40>(v3058)
  t220 = extract<39:32>(v3058)
  t221 = extract<31:24>(v3058)
  t222 = extract<23:16>(v3058)
  t223 = extract<15:8>(v3058)
  t224 = (v3260 - v3267)
  t225 = (extract<31:0>(v3279) & extract<31:0>(v3207))
  t226 = extract<63:56>(v3282)
  t227 = extract<55:48>(v3282)
  t228 = extract<47:40>(v3282)
  t229 = extract<39:32>(v3282)
  t230 = extract<31:24>(v3281)
  t231 = extract<23:16>(v3281)
  t232 = extract<15:8>(v3281)
  t233 = extract<63:56>(v4436)
  t234 = extract<55:48>(v4436)
  t235 = extract<47:40>(v4436)
  t236 = extract<39:32>(v4436)
  t237 = extract<31:24>(v4436)
  t238 = extract<23:16>(v4436)
  t239 = extract<15:8>(v4436)
  t240 = extract<63:56>(v4560)
  t241 = extract<55:48>(v4560)
  t242 = extract<47:40>(v4560)
  t243 = extract<39:32>(v4560)
  t244 = extract<31:24>(v4560)
  t245 = extract<23:16>(v4560)
  t246 = extract<15:8>(v4560)
  t247 = extract<63:56>(v4575)
  t248 = extract<55:48>(v4575)
  t249 = extract<47:40>(v4575)
  t250 = extract<39:32>(v4575)
  t251 = extract<31:24>(v4575)
  t252 = extract<23:16>(v4575)
  t253 = extract<15:8>(v4575)
  t254 = extract<63:56>(v4598)
  t255 = extract<55:48>(v4598)
  t256 = extract<47:40>(v4598)
  t257 = extract<39:32>(v4598)
  t258 = extract<31:24>(v4598)
  t259 = extract<23:16>(v4598)
  t260 = extract<15:8>(v4598)
  t261 = extract<63:56>(v4630)
  t262 = extract<55:48>(v4630)
  t263 = extract<47:40>(v4630)
  t264 = extract<39:32>(v4630)
  t265 = extract<31:24>(v4630)
  t266 = extract<23:16>(v4630)
  t267 = extract<15:8>(v4630)
  t268 = extract<63:56>(v4656)
  t269 = extract<55:48>(v4656)
  t270 = extract<47:40>(v4656)
  t271 = extract<39:32>(v4656)
  t272 = extract<31:24>(v4656)
  t273 = extract<23:16>(v4656)
  t274 = extract<15:8>(v4656)
  t275 = extract<63:56>(v4815)
  t276 = extract<55:48>(v4815)
  t277 = extract<47:40>(v4815)
  t278 = extract<39:32>(v4815)
  t279 = extract<31:24>(v4815)
  t280 = extract<23:16>(v4815)
  t281 = extract<15:8>(v4815)
  t282 = extract<63:56>(v5325)
  t283 = extract<55:48>(v5325)
  t284 = extract<47:40>(v5325)
  t285 = extract<39:32>(v5325)
  t286 = extract<31:24>(v5325)
  t287 = extract<23:16>(v5325)
  t288 = extract<15:8>(v5325)
  t289 = extract<63:56>(v5366)
  t290 = extract<55:48>(v5366)
  t291 = extract<47:40>(v5366)
  t292 = extract<39:32>(v5366)
  t293 = extract<31:24>(v5366)
  t294 = extract<23:16>(v5366)
  t295 = extract<15:8>(v5366)
  t296 = extract<63:56>(v5379)
  t297 = extract<55:48>(v5379)
  t298 = extract<47:40>(v5379)
  t299 = extract<39:32>(v5379)
  t300 = extract<31:24>(v5379)
  t301 = extract<23:16>(v5379)
  t302 = extract<15:8>(v5379)
  t303 = extract<63:56>(v5441)
  t304 = extract<55:48>(v5441)
  t305 = extract<47:40>(v5441)
  t306 = extract<39:32>(v5441)
  t307 = extract<31:24>(v5441)
  t308 = extract<23:16>(v5441)
  t309 = extract<15:8>(v5441)
  t310 = extract<63:56>(v5472)
  t311 = extract<55:48>(v5472)
  t312 = extract<47:40>(v5472)
  t313 = extract<39:32>(v5472)
  t314 = extract<31:24>(v5472)
  t315 = extract<23:16>(v5472)
  t316 = extract<15:8>(v5472)
  t317 = extract<63:56>(v5491)
  t318 = extract<55:48>(v5491)
  t319 = extract<47:40>(v5491)
  t320 = extract<39:32>(v5491)
  t321 = extract<31:24>(v5491)
  t322 = extract<23:16>(v5491)
  t323 = extract<15:8>(v5491)
  t324 = extract<63:56>(v5504)
  t325 = extract<55:48>(v5504)
  t326 = extract<47:40>(v5504)
  t327 = extract<39:32>(v5504)
  t328 = extract<31:24>(v5504)
  t329 = extract<23:16>(v5504)
  t330 = extract<15:8>(v5504)
  t331 = extract<63:56>(v5686)
  t332 = extract<55:48>(v5686)
  t333 = extract<47:40>(v5686)
  t334 = extract<39:32>(v5686)
  t335 = extract<31:24>(v5686)
  t336 = extract<23:16>(v5686)
  t337 = extract<15:8>(v5686)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410fbec5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ecd9a9: mov rbp, rsp
    rbp = v2770;

    // 0x141ecd9b3: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141ecd9c2: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141ecd9f4: mov rax, rcx
    rax = v2792;

    // 0x141ecd9f7: sub rax, rdx
    rax = t1;

    // 0x141ecda07: add rcx, rax
    rcx = t2;

    // 0x141ecda14: add rdx, rcx
    rdx = t3;

    // 0x141ecda17: imul rdx, rbx
    rdx = v2871;

    // 0x141ecda1b: mov rdi, rdx
    rdi = v2879;

    // 0x141ecda34: mov r11, rdx
    r11 = v2913;

    // 0x141ecda3b: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141ecda50: add rcx, rax
    rcx = t4;

    // 0x141ecda53: sub rcx, rdi
    rcx = t5;

    // 0x141ecda60: add rax, rcx
    rax = t6;

    // 0x141ecda63: mov r10, rax
    r10 = v2957;

    // 0x141ecda70: mov rdx, rsi
    rdx = v2928;

    // 0x141ecda73: mov r9, rsi
    r9 = v2928;

    // 0x141ecda76: xor rdx, rax
    rdx = t7;

    // 0x141ecda79: imul rdx, rax
    rdx = t8;

    // 0x141ecda7d: mov rcx, rdx
    rcx = v2980;

    // 0x141ecda80: shr rcx, 0x3c
    rcx = t9;

    // 0x141ecda84: mov rsi, rdx
    rsi = v2980;

    // 0x141ecda87: shr rsi, 0x20
    rsi = t10;

    // 0x141ecda8b: shr rsi, cl
    rsi = t11;

    // 0x141ecda8e: xor rsi, rdx
    rsi = t12;

    // 0x141ecda91: mov rdi, rsi
    rdi = v3009;

    // 0x141ecda9e: mov r8, r9
    r8 = v2971;

    // 0x141ecdaa1: xor r8, rsi
    r8 = t13;

    // 0x141ecdaa4: imul r8, rsi
    r8 = t14;

    // 0x141ecdaa8: mov rcx, r8
    rcx = v3029;

    // 0x141ecdaab: shr rcx, 0x3c
    rcx = t15;

    // 0x141ecdaaf: mov rdx, r8
    rdx = v3029;

    // 0x141ecdab2: shr rdx, 0x20
    rdx = t16;

    // 0x141ecdab6: shr rdx, cl
    rdx = t17;

    // 0x141ecdab9: imul rdi, rax
    rdi = t18;

    // 0x141ecdabd: xor rdx, r8
    rdx = t19;

    // 0x141ecdac0: imul rdx, rsi
    rdx = t20;

    // 0x141ecdac4: xor rdx, rdi
    rdx = t21;

    // 0x141ecdad1: mov rsi, r9
    rsi = v2971;

    // 0x141ecdad8: xor rsi, rax
    rsi = t22;

    // 0x141ecdadb: imul rsi, rax
    rsi = t23;

    // 0x141ecdadf: mov rcx, rsi
    rcx = v3102;

    // 0x141ecdae2: shr rcx, 0x3c
    rcx = t24;

    // 0x141ecdae6: mov r8, rsi
    r8 = v3102;

    // 0x141ecdae9: shr r8, 0x20
    r8 = t25;

    // 0x141ecdaed: shr r8, cl
    r8 = t26;

    // 0x141ecdafa: xor rcx, rdx
    rcx = t27;

    // 0x141ecdafd: xor r8, rsi
    r8 = t28;

    // 0x141ecdb00: imul r8, rax
    r8 = t29;

    // 0x141ecdb04: xor r8, rdi
    r8 = t30;

    // 0x141ecdb15: xor rdx, r8
    rdx = t31;

    // 0x141ecdb22: or rdx, rcx
    rdx = t32;

    // 0x141ecdb25: sete al
    rax = t33;

    // 0x141ecdb32: mov rsi, r9
    rsi = v2971;

    // 0x141ecdb35: xor rsi, rdx
    rsi = t34;

    // 0x141ecdb38: imul rsi, rdx
    rsi = t35;

    // 0x141ecdb3c: mov rcx, rsi
    rcx = v3220;

    // 0x141ecdb3f: shr rcx, 0x3c
    rcx = t36;

    // 0x141ecdb43: mov r8, rsi
    r8 = v3220;

    // 0x141ecdb46: shr r8, 0x20
    r8 = t37;

    // 0x141ecdb4a: shr r8, cl
    r8 = t38;

    // 0x141ecdb4d: xor r8, rsi
    r8 = t39;

    // 0x141ecdb50: imul r8, rdx
    r8 = t40;

    // 0x141ecdb54: xor r8, rdi
    r8 = t41;

    // 0x141ecdb69: sete cl
    rcx = t42;

    // 0x141ecdb6c: and ecx, eax
    rcx = t43;

    // 0x141ecdb96: mov rdx, r12
    rdx = v2673;

    // 0x141ecdb9d: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141ecdbaf: mov rsi, r14
    rsi = v3346;

    // 0x141ecdbb2: xor rsi, rax
    rsi = v3348;

    // 0x141ecdbb9: mov rcx, rsi
    rcx = v3359;

    // 0x141ecdbc0: mov r8, rsi
    r8 = v3359;

    // 0x141ecdbd1: mov r9, r8
    r9 = v3395;

    // 0x141ecdbde: mov rsi, r14
    rsi = v3346;

    // 0x141ecdbe1: xor rsi, rax
    rsi = v3401;

    // 0x141ecdbe8: mov rcx, rsi
    rcx = v3412;

    // 0x141ecdbef: mov r8, rsi
    r8 = v3412;

    // 0x141ecdc1a: mov r8, r14
    r8 = v3346;

    // 0x141ecdc1d: xor r8, rsi
    r8 = v3468;

    // 0x141ecdc24: mov rcx, r8
    rcx = v3479;

    // 0x141ecdc2b: mov r15, r8
    r15 = v3479;

    // 0x141ecdc75: mov r15, r14
    r15 = v3346;

    // 0x141ecdc78: xor r15, rsi
    r15 = v3588;

    // 0x141ecdc7f: mov rcx, r15
    rcx = v3599;

    // 0x141ecdc86: mov r8, r15
    r8 = v3599;

    // 0x141ecdcbd: mov r8, rcx
    r8 = v3671;

    // 0x141ecdcc0: mov r15, rcx
    r15 = v3671;

    // 0x141ecdcca: mov rcx, r8
    rcx = v3686;

    // 0x141ecdcd1: mov rdx, r8
    rdx = v3686;

    // 0x141ecdcd8: shr rdx, cl
    rdx = v3701;

    // 0x141ecdcf6: mov r8, r15
    r8 = v3677;

    // 0x141ecdd00: mov rcx, r8
    rcx = v3757;

    // 0x141ecdd07: mov r11, r8
    r11 = v3757;

    // 0x141ecdd25: mov rax, r15
    rax = v3677;

    // 0x141ecdd36: mov rcx, rax
    rcx = v3826;

    // 0x141ecdd3d: mov r8, rax
    r8 = v3826;

    // 0x141ecdd78: mov rdi, r15
    rdi = v3677;

    // 0x141ecdd82: mov rcx, rdi
    rcx = v3909;

    // 0x141ecdd89: mov r8, rdi
    r8 = v3909;

    // 0x141ecddce: mov rdi, r14
    rdi = v3346;

    // 0x141ecddd1: xor rdi, rbx
    rdi = v3996;

    // 0x141ecddd8: mov rcx, rdi
    rcx = v4007;

    // 0x141ecdddf: mov rdx, rdi
    rdx = v4007;

    // 0x141ecddf6: mov r8, r14
    r8 = v3346;

    // 0x141ecddf9: xor r8, rdi
    r8 = v4043;

    // 0x141ecde00: mov rcx, r8
    rcx = v4054;

    // 0x141ecde07: mov rsi, r8
    rsi = v4054;

    // 0x141ecde29: mov r8, r14
    r8 = v3346;

    // 0x141ecde30: xor r8, rdi
    r8 = v4105;

    // 0x141ecde37: mov rcx, r8
    rcx = v4127;

    // 0x141ecde3e: mov rbx, r8
    rbx = v4127;

    // 0x141ecde45: shr rbx, cl
    rbx = v4142;

    // 0x141ecde76: mov rax, qword ptr [rbp - 0x80]
    rax = v2913;

    // 0x141ecde8c: xor r14, rdi
    r14 = v4223;

    // 0x141ecde93: mov rcx, r14
    rcx = v4232;

    // 0x141ecde9a: mov r8, r14
    r8 = v4232;

    // 0x141ecdead: mov r14, rax
    r14 = v4205;

    // 0x141ecdedc: or rsi, rax
    rsi = v4322;

    // 0x141ecdeee: mov rax, rsi
    rax = v4335;

    // 0x141ecdef1: or rax, rcx
    rax = v4353;

    // 0x141ecdef4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3561;

    // 0x141ecdef8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3282;

    // 0x141ecdefc: or rcx, rdi
    rcx = t44;

    // 0x141ecdf06: or rcx, r15
    rcx = v4379;

    // 0x141ecdf09: or rcx, qword ptr [rbp - 0x40]
    rcx = v4397;

    // 0x141ecdf0d: or rcx, rax
    rcx = t45;

    // 0x141ecdf1a: imul rdx, rcx
    rdx = t46;

    // 0x141ecdf28: add r8, rdx
    r8 = t47;

    // 0x141ecdf2b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2673;

    // 0x141ecdf2f: imul r8, qword ptr [rsi + 0x30]
    r8 = t48;

    // 0x141ecdf3b: mov dl, byte ptr [rbp - 0x18]
    rdx = t49;

    // 0x141ecdf3e: mov r8b, byte ptr [rbp - 0x28]
    r8 = t50;

    // 0x141ecdf42: or dl, r8b
    rdx = t49;

    // 0x141ecdf53: or rdx, r15
    rdx = v3989;

    // 0x141ecdf56: or rdx, rax
    rdx = v4368;

    // 0x141ecdf6a: imul rax, rdx
    rax = v4512;

    // 0x141ecdf7b: mov r8, rdx
    r8 = v4520;

    // 0x141ecdf88: imul rax, rcx
    rax = t51;

    // 0x141ecdf96: add r10, rax
    r10 = t52;

    // 0x141ecdfa0: mov rax, qword ptr [rbp - 0x10]
    rax = v2879;

    // 0x141ecdfa4: add rax, rdx
    rax = t53;

    // 0x141ecdfa7: mov r12, rsi
    r12 = v4434;

    // 0x141ecdfaa: imul r8, qword ptr [rsi + 0x158]
    r8 = v2059;

    // 0x141ecdfb9: imul r10, qword ptr [rsi + 0x170]
    r10 = t54;

    // 0x141ecdfd2: imul rsi, rdi
    rsi = t55;

    // 0x141ecdfd6: mov r9, rdi
    r9 = v4377;

    // 0x141ecdfd9: add rsi, qword ptr [r12 + 0xc0]
    rsi = t56;

    // 0x141ecdfe5: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141ecdfed: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141ecdff6: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141ece005: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141ece014: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3178;

    // 0x141ece033: mov rdi, rdx
    rdi = v4701;

    // 0x141ece052: add rdi, rax
    rdi = v4693;

    // 0x141ece06d: imul rax, rcx
    rax = t57;

    // 0x141ece07b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2971;

    // 0x141ece07f: mov r8, rdi
    r8 = v4765;

    // 0x141ece082: xor r8, rdx
    r8 = t58;

    // 0x141ece085: imul r8, rdx
    r8 = t59;

    // 0x141ece089: mov rcx, r8
    rcx = v4776;

    // 0x141ece08c: shr rcx, 0x3c
    rcx = t60;

    // 0x141ece090: mov r10, r8
    r10 = v4776;

    // 0x141ece093: shr r10, 0x20
    r10 = t61;

    // 0x141ece097: shr r10, cl
    r10 = t62;

    // 0x141ece0a4: add rcx, rax
    rcx = t63;

    // 0x141ece0a7: imul rcx, rdi
    rcx = t64;

    // 0x141ece0af: xor r10, r8
    r10 = t65;

    // 0x141ece0b2: imul r10, rdx
    r10 = t66;

    // 0x141ece0c0: mov r15, qword ptr [rbp - 0x70]
    r15 = v3346;

    // 0x141ece0c4: mov r8, r15
    r8 = v4843;

    // 0x141ece0c7: xor r8, rdx
    r8 = v4841;

    // 0x141ece0ce: mov rcx, r8
    rcx = v4854;

    // 0x141ece0d5: mov rax, r8
    rax = v4854;

    // 0x141ece0df: xor r10, qword ptr [rbp - 0x38]
    r10 = t67;

    // 0x141ece0fb: add rdx, r10
    rdx = t68;

    // 0x141ece0fe: imul rdx, r9
    rdx = t69;

    // 0x141ece10c: sub rcx, rdx
    rcx = t70;

    // 0x141ece10f: imul rcx, qword ptr [rbp - 0x48]
    rcx = v4924;

    // 0x141ece114: add rcx, rdx
    rcx = t71;

    // 0x141ece128: mov rdx, rax
    rdx = v4901;

    // 0x141ece12b: sub rdx, rcx
    rdx = t72;

    // 0x141ece138: add rax, rdx
    rax = t73;

    // 0x141ece140: add rax, rcx
    rax = v4936;

    // 0x141ece145: mov dl, byte ptr [rbp - 0x18]
    rdx = t74;

    // 0x141ece148: or dl, sil
    rdx = t74;

    // 0x141ece155: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3677;

    // 0x141ece15c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4630;

    // 0x141ece160: sub rcx, r8
    rcx = t75;

    // 0x141ece167: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4335;

    // 0x141ece16e: or r13, rbx
    r13 = v5038;

    // 0x141ece175: add r13, r8
    r13 = v5024;

    // 0x141ece189: mov rcx, r8
    rcx = v5068;

    // 0x141ece190: mov rdx, r8
    rdx = v5068;

    // 0x141ece1ae: sub r8, rax
    r8 = t76;

    // 0x141ece1b1: imul r8, qword ptr [rbp - 0x60]
    r8 = v5117;

    // 0x141ece1b6: mov r14, rdx
    r14 = v5108;

    // 0x141ece1b9: sub r14, rax
    r14 = t77;

    // 0x141ece1bc: sub r14, r8
    r14 = t78;

    // 0x141ece1c9: mov r9, r15
    r9 = v4843;

    // 0x141ece1cc: xor r9, r11
    r9 = v5147;

    // 0x141ece1d3: mov rdi, r9
    rdi = v5158;

    // 0x141ece1da: mov rsi, r9
    rsi = v5158;

    // 0x141ece1f0: add rcx, r14
    rcx = t79;

    // 0x141ece201: mov r15, qword ptr [rbp - 0x98]
    r15 = v3989;

    // 0x141ece20c: lea r9, [r8 + rcx]
    r9 = v5125;

    // 0x141ece210: add r9, rax
    r9 = t80;

    // 0x141ece213: mov r14, rsi
    r14 = v5210;

    // 0x141ece216: sub r14, rax
    r14 = t81;

    // 0x141ece219: sub r14, r8
    r14 = t82;

    // 0x141ece21c: sub r14, rcx
    r14 = v5243;

    // 0x141ece229: sub rax, r9
    rax = t83;

    // 0x141ece231: sub r14, rax
    r14 = v5251;

    // 0x141ece23e: add r8, r14
    r8 = t84;

    // 0x141ece241: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4617;

    // 0x141ece245: add r9, rcx
    r9 = t85;

    // 0x141ece248: add r9, rax
    r9 = v5293;

    // 0x141ece255: add rax, r9
    rax = t86;

    // 0x141ece258: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4304;

    // 0x141ece263: add rax, r8
    rax = v5311;

    // 0x141ece273: mov rax, qword ptr [rbp - 0xc0]
    rax = v4436;

    // 0x141ece27f: mov rax, qword ptr [rbp - 0x30]
    rax = v4815;

    // 0x141ece295: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4494;

    // 0x141ece29c: imul rax, rdi
    rax = v5392;

    // 0x141ece2ad: imul r8, qword ptr [rbp - 0x88]
    r8 = v4643;

    // 0x141ece2c7: imul rax, rdi
    rax = v5425;

    // 0x141ece2d8: imul r8, qword ptr [rbp - 0xe8]
    r8 = v2792;

    // 0x141ece2e8: mov rax, qword ptr [rbp - 0xa0]
    rax = v4656;

    // 0x141ece2ef: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4671;

    // 0x141ece2f3: sub rdi, rax
    rdi = t87;

    // 0x141ece2fa: add rdi, rax
    rdi = v5456;

    // 0x141ece305: mov rax, qword ptr [rbp - 0xb8]
    rax = v4560;

    // 0x141ece314: mov rax, qword ptr [rbp - 0xb0]
    rax = v4575;

    // 0x141ece32d: add rax, r10
    rax = t88;

    // 0x141ece330: mov r13, qword ptr [rbp - 0x50]
    r13 = v3282;

    // 0x141ece334: imul rax, r13
    rax = t89;

    // 0x141ece338: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3561;

    // 0x141ece33c: mov r11, qword ptr [rbp - 0x40]
    r11 = v3717;

    // 0x141ece340: or rbx, r11
    rbx = v5533;

    // 0x141ece343: lea rdi, [rcx + rax]
    rdi = t90;

    // 0x141ece351: sub r8, rdi
    r8 = t91;

    // 0x141ece354: imul r8, rbx
    r8 = v5548;

    // 0x141ece358: add rax, r8
    rax = t92;

    // 0x141ece35b: sub rdx, rax
    rdx = t93;

    // 0x141ece368: add r9, rdx
    r9 = t94;

    // 0x141ece379: sub r10, rax
    r10 = t95;

    // 0x141ece37c: sub r10, r9
    r10 = v5592;

    // 0x141ece37f: sub rsi, rax
    rsi = t96;

    // 0x141ece382: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4322;

    // 0x141ece38a: sub rsi, r9
    rsi = v5608;

    // 0x141ece38d: sub rsi, r10
    rsi = v5622;

    // 0x141ece39a: add rax, rsi
    rax = t97;

    // 0x141ece39d: add r8, rdi
    r8 = t98;

    // 0x141ece3a0: add r8, r9
    r8 = v5648;

    // 0x141ece3a3: add r8, r10
    r8 = v5656;

    // 0x141ece3b0: add rdx, r8
    rdx = t99;

    // 0x141ece3b7: add rdx, rax
    rdx = v5674;

    // 0x141ece3d4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4946;

    // 0x141ece3ea: add rax, rdx
    rax = v5726;

    // 0x141ece3ff: imul rdx, r13
    rdx = t100;

    // 0x141ece40d: add rax, rdx
    rax = t101;

    // 0x141ece410: imul rax, rbx
    rax = v5761;

    // 0x141ece414: sub rdx, rax
    rdx = t102;

    // 0x141ece421: add rsi, rdx
    rsi = t103;

    // 0x141ece424: imul rsi, qword ptr [rbp - 0x60]
    rsi = v5783;

    // 0x141ece429: sub rdx, rsi
    rdx = t104;

    // 0x141ece436: add rdi, rdx
    rdi = t105;

    // 0x141ece43d: sub rdx, rdi
    rdx = v5795;

    // 0x141ece44a: add r8, rdx
    r8 = t106;

    // 0x141ece451: sub rdx, r8
    rdx = v5817;

    // 0x141ece45e: add r9, rdx
    r9 = t107;

    // 0x141ece465: add rax, qword ptr [rbp - 0x28]
    rax = t108;

    // 0x141ece469: add rax, rsi
    rax = t109;

    // 0x141ece46c: add rax, rdi
    rax = v5869;

    // 0x141ece46f: add rax, r8
    rax = v5877;

    // 0x141ece472: add rax, r9
    rax = v5885;

    // 0x141ece47f: add rdx, rax
    rdx = t110;

    // 0x141ece482: add rdx, qword ptr [rbp - 0x18]
    rdx = t111;

    // 0x141ece48d: pop rbp
    rbp = v2057;

    // 0x1403da91c: mov rsp, r12
    rsp = v4558;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5051;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5366;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5379;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5441;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5472;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5491;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5504;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403da92c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t112;
    *(uint8_t*)0x7fff001fee4e = t113;
    *(uint8_t*)0x7fff001fee4d = t114;
    *(uint8_t*)0x7fff001fee4c = t115;
    *(uint8_t*)0x7fff001fee4b = t116;
    *(uint8_t*)0x7fff001fee4a = t117;
    *(uint8_t*)0x7fff001fee49 = t118;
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
    *(uint8_t*)0x7fff001fee77 = t119;
    *(uint8_t*)0x7fff001fee76 = t120;
    *(uint8_t*)0x7fff001fee75 = t121;
    *(uint8_t*)0x7fff001fee74 = t122;
    *(uint8_t*)0x7fff001fee73 = t123;
    *(uint8_t*)0x7fff001fee72 = t124;
    *(uint8_t*)0x7fff001fee71 = t125;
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
    *(uint8_t*)0x7fff001fee97 = t126;
    *(uint8_t*)0x7fff001fee96 = t127;
    *(uint8_t*)0x7fff001fee95 = t128;
    *(uint8_t*)0x7fff001fee94 = t129;
    *(uint8_t*)0x7fff001fee93 = t130;
    *(uint8_t*)0x7fff001fee92 = t131;
    *(uint8_t*)0x7fff001fee91 = t132;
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
    *(uint8_t*)0x7fff001feecf = t133;
    *(uint8_t*)0x7fff001feece = t134;
    *(uint8_t*)0x7fff001feecd = t135;
    *(uint8_t*)0x7fff001feecc = t136;
    *(uint8_t*)0x7fff001feecb = t137;
    *(uint8_t*)0x7fff001feeca = t138;
    *(uint8_t*)0x7fff001feec9 = t139;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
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
    *(uint8_t*)0x7fff001fef2f = t147;
    *(uint8_t*)0x7fff001fef2e = t148;
    *(uint8_t*)0x7fff001fef2d = t149;
    *(uint8_t*)0x7fff001fef2c = t150;
    *(uint8_t*)0x7fff001fef2b = t151;
    *(uint8_t*)0x7fff001fef2a = t152;
    *(uint8_t*)0x7fff001fef29 = t153;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t154;
    *(uint8_t*)0x7fff001fef3e = t155;
    *(uint8_t*)0x7fff001fef3d = t156;
    *(uint8_t*)0x7fff001fef3c = t157;
    *(uint8_t*)0x7fff001fef3b = t158;
    *(uint8_t*)0x7fff001fef3a = t159;
    *(uint8_t*)0x7fff001fef39 = t160;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t161;
    *(uint8_t*)0x7fff001fef46 = t162;
    *(uint8_t*)0x7fff001fef45 = t163;
    *(uint8_t*)0x7fff001fef44 = t164;
    *(uint8_t*)0x7fff001fef43 = t165;
    *(uint8_t*)0x7fff001fef42 = t166;
    *(uint8_t*)0x7fff001fef41 = t167;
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
    *(uint8_t*)0x7fff001fef67 = t168;
    *(uint8_t*)0x7fff001fef66 = t169;
    *(uint8_t*)0x7fff001fef65 = t170;
    *(uint8_t*)0x7fff001fef64 = t171;
    *(uint8_t*)0x7fff001fef63 = t172;
    *(uint8_t*)0x7fff001fef62 = t173;
    *(uint8_t*)0x7fff001fef61 = t174;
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
    *(uint8_t*)0x7fff001fef97 = t175;
    *(uint8_t*)0x7fff001fef96 = t176;
    *(uint8_t*)0x7fff001fef95 = t177;
    *(uint8_t*)0x7fff001fef94 = t178;
    *(uint8_t*)0x7fff001fef93 = t179;
    *(uint8_t*)0x7fff001fef92 = t180;
    *(uint8_t*)0x7fff001fef91 = t181;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t182;
    *(uint8_t*)0x7fff001fef9e = t183;
    *(uint8_t*)0x7fff001fef9d = t184;
    *(uint8_t*)0x7fff001fef9c = t185;
    *(uint8_t*)0x7fff001fef9b = t186;
    *(uint8_t*)0x7fff001fef9a = t187;
    *(uint8_t*)0x7fff001fef99 = t188;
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
    *(uint8_t*)0x7fff001fefb7 = t189;
    *(uint8_t*)0x7fff001fefb6 = t190;
    *(uint8_t*)0x7fff001fefb5 = t191;
    *(uint8_t*)0x7fff001fefb4 = t192;
    *(uint8_t*)0x7fff001fefb3 = t193;
    *(uint8_t*)0x7fff001fefb2 = t194;
    *(uint8_t*)0x7fff001fefb1 = t195;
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

    // 0x140462b70: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410fbed6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410fbee7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ecd9a8: push rbp
    *(uint8_t*)0x7fff001fee37 = t168;
    *(uint8_t*)0x7fff001fee36 = t169;
    *(uint8_t*)0x7fff001fee35 = t170;
    *(uint8_t*)0x7fff001fee34 = t171;
    *(uint8_t*)0x7fff001fee33 = t172;
    *(uint8_t*)0x7fff001fee32 = t173;
    *(uint8_t*)0x7fff001fee31 = t174;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ecd9bb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t196;
    *(uint8_t*)0x7fff001fed4e = t197;
    *(uint8_t*)0x7fff001fed4d = t198;
    *(uint8_t*)0x7fff001fed4c = t199;
    *(uint8_t*)0x7fff001fed4b = t200;
    *(uint8_t*)0x7fff001fed4a = t201;
    *(uint8_t*)0x7fff001fed49 = t202;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141ecd9d4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1c58d3a465604379;

    // 0x141ecd9d7: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141ecd9e7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1c58d3a46560437a;

    // 0x141ecda1e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x141ecda2e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeed10cf4a3e4bc10;

    // 0x141ecda37: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2913;

    // 0x141ecdad4: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t210;
    *(uint8_t*)0x7fff001fee06 = t211;
    *(uint8_t*)0x7fff001fee05 = t212;
    *(uint8_t*)0x7fff001fee04 = t213;
    *(uint8_t*)0x7fff001fee03 = t214;
    *(uint8_t*)0x7fff001fee02 = t215;
    *(uint8_t*)0x7fff001fee01 = t216;
    *(uint64_t*)0x7fff001fee00 = v2971;

    // 0x141ecdb07: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t217;
    *(uint8_t*)0x7fff001fedfe = t218;
    *(uint8_t*)0x7fff001fedfd = t219;
    *(uint8_t*)0x7fff001fedfc = t220;
    *(uint8_t*)0x7fff001fedfb = t221;
    *(uint8_t*)0x7fff001fedfa = t222;
    *(uint8_t*)0x7fff001fedf9 = t223;
    *(uint64_t*)0x7fff001fedf8 = v3058;

    // 0x141ecdb1c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3178;

    // 0x141ecdb61: cmp r8, rcx
    *(bytes<0>*)<sym> = t224;

    // 0x141ecdb6c: and ecx, eax
    *(bytes<0>*)<sym> = t225;

    // 0x141ecdb6e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t226;
    *(uint8_t*)0x7fff001fede6 = t227;
    *(uint8_t*)0x7fff001fede5 = t228;
    *(uint8_t*)0x7fff001fede4 = t229;
    *(uint8_t*)0x7fff001fede3 = t230;
    *(uint8_t*)0x7fff001fede2 = t231;
    *(uint8_t*)0x7fff001fede1 = t232;
    *(uint64_t*)0x7fff001fede0 = v3282;

    // 0x141ecdb7c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x72c01e77ddfb5529;

    // 0x141ecdb8f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x72c01e77ddfb552a;

    // 0x141ecdb99: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x141ecdc3f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xdf;
    *(uint8_t*)0x7fff001fed5e = 0xc3;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x65;
    *(uint8_t*)0x7fff001fed5b = 0xa3;
    *(uint8_t*)0x7fff001fed5a = 0x61;
    *(uint8_t*)0x7fff001fed59 = 0xe0;
    *(uint64_t*)0x7fff001fed58 = v3399;

    // 0x141ecdc61: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3561;

    // 0x141ecdce1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3717;

    // 0x141ecdd28: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3677;

    // 0x141ecddbd: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141ecde2c: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3346;

    // 0x141ecde5f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x7e;
    *(uint8_t*)0x7fff001fed6e = 0x1a;
    *(uint8_t*)0x7fff001fed6d = 0x92;
    *(uint8_t*)0x7fff001fed6c = 0xc8;
    *(uint8_t*)0x7fff001fed6b = 0x83;
    *(uint8_t*)0x7fff001fed6a = 0x26;
    *(uint8_t*)0x7fff001fed69 = 0xd3;
    *(uint64_t*)0x7fff001fed68 = v4094;

    // 0x141ecdebd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1218bb262da8aa65;

    // 0x141ecdece: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4304;

    // 0x141ecded8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4322;

    // 0x141ecdedf: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4335;

    // 0x141ecdeea: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4353;

    // 0x141ecdeff: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3989;

    // 0x141ecdf34: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t233;
    *(uint8_t*)0x7fff001fed76 = t234;
    *(uint8_t*)0x7fff001fed75 = t235;
    *(uint8_t*)0x7fff001fed74 = t236;
    *(uint8_t*)0x7fff001fed73 = t237;
    *(uint8_t*)0x7fff001fed72 = t238;
    *(uint8_t*)0x7fff001fed71 = t239;
    *(uint64_t*)0x7fff001fed70 = v4436;

    // 0x141ecdf59: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4494;

    // 0x141ecdfb2: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t240;
    *(uint8_t*)0x7fff001fed7e = t241;
    *(uint8_t*)0x7fff001fed7d = t242;
    *(uint8_t*)0x7fff001fed7c = t243;
    *(uint8_t*)0x7fff001fed7b = t244;
    *(uint8_t*)0x7fff001fed7a = t245;
    *(uint8_t*)0x7fff001fed79 = t246;
    *(uint64_t*)0x7fff001fed78 = v4560;

    // 0x141ecdfc1: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t247;
    *(uint8_t*)0x7fff001fed86 = t248;
    *(uint8_t*)0x7fff001fed85 = t249;
    *(uint8_t*)0x7fff001fed84 = t250;
    *(uint8_t*)0x7fff001fed83 = t251;
    *(uint8_t*)0x7fff001fed82 = t252;
    *(uint8_t*)0x7fff001fed81 = t253;
    *(uint64_t*)0x7fff001fed80 = v4575;

    // 0x141ecdfe1: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t254;
    *(uint8_t*)0x7fff001fee0e = t255;
    *(uint8_t*)0x7fff001fee0d = t256;
    *(uint8_t*)0x7fff001fee0c = t257;
    *(uint8_t*)0x7fff001fee0b = t258;
    *(uint8_t*)0x7fff001fee0a = t259;
    *(uint8_t*)0x7fff001fee09 = t260;
    *(uint64_t*)0x7fff001fee08 = v4598;

    // 0x141ecdfe9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x7f;
    *(uint8_t*)0x7fff001fee26 = 0x36;
    *(uint8_t*)0x7fff001fee25 = 0x95;
    *(uint8_t*)0x7fff001fee24 = 0x87;
    *(uint8_t*)0x7fff001fee23 = 0x3f;
    *(uint8_t*)0x7fff001fee22 = 0x9e;
    *(uint8_t*)0x7fff001fee21 = 0xba;
    *(uint64_t*)0x7fff001fee20 = v4617;

    // 0x141ecdff2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t261;
    *(uint8_t*)0x7fff001fedbe = t262;
    *(uint8_t*)0x7fff001fedbd = t263;
    *(uint8_t*)0x7fff001fedbc = t264;
    *(uint8_t*)0x7fff001fedbb = t265;
    *(uint8_t*)0x7fff001fedba = t266;
    *(uint8_t*)0x7fff001fedb9 = t267;
    *(uint64_t*)0x7fff001fedb8 = v4630;

    // 0x141ecdffe: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v4643;

    // 0x141ece00d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t268;
    *(uint8_t*)0x7fff001fed96 = t269;
    *(uint8_t*)0x7fff001fed95 = t270;
    *(uint8_t*)0x7fff001fed94 = t271;
    *(uint8_t*)0x7fff001fed93 = t272;
    *(uint8_t*)0x7fff001fed92 = t273;
    *(uint8_t*)0x7fff001fed91 = t274;
    *(uint64_t*)0x7fff001fed90 = v4656;

    // 0x141ece01c: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4671;

    // 0x141ece05f: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4671;

    // 0x141ece0ab: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t275;
    *(uint8_t*)0x7fff001fee06 = t276;
    *(uint8_t*)0x7fff001fee05 = t277;
    *(uint8_t*)0x7fff001fee04 = t278;
    *(uint8_t*)0x7fff001fee03 = t279;
    *(uint8_t*)0x7fff001fee02 = t280;
    *(uint8_t*)0x7fff001fee01 = t281;
    *(uint64_t*)0x7fff001fee00 = v4815;

    // 0x141ece124: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xf9;
    *(uint8_t*)0x7fff001fedfe = 0x92;
    *(uint8_t*)0x7fff001fedfd = 0x13;
    *(uint8_t*)0x7fff001fedfc = 0xad;
    *(uint8_t*)0x7fff001fedfb = 0xa1;
    *(uint8_t*)0x7fff001fedfa = 0xb2;
    *(uint8_t*)0x7fff001fedf9 = 0x80;
    *(uint64_t*)0x7fff001fedf8 = v4946;

    // 0x141ece266: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t282;
    *(uint8_t*)0x7fff001fee1e = t283;
    *(uint8_t*)0x7fff001fee1d = t284;
    *(uint8_t*)0x7fff001fee1c = t285;
    *(uint8_t*)0x7fff001fee1b = t286;
    *(uint8_t*)0x7fff001fee1a = t287;
    *(uint8_t*)0x7fff001fee19 = t288;
    *(uint64_t*)0x7fff001fee18 = v5325;

    // 0x141ece26a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t282;
    *(uint8_t*)0x7fff001fee46 = t283;
    *(uint8_t*)0x7fff001fee45 = t284;
    *(uint8_t*)0x7fff001fee44 = t285;
    *(uint8_t*)0x7fff001fee43 = t286;
    *(uint8_t*)0x7fff001fee42 = t287;
    *(uint8_t*)0x7fff001fee41 = t288;
    *(uint64_t*)0x7fff001fee40 = v5325;

    // 0x141ece26e: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v5051;

    // 0x141ece27a: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t289;
    *(uint8_t*)0x7fff001fee76 = t290;
    *(uint8_t*)0x7fff001fee75 = t291;
    *(uint8_t*)0x7fff001fee74 = t292;
    *(uint8_t*)0x7fff001fee73 = t293;
    *(uint8_t*)0x7fff001fee72 = t294;
    *(uint8_t*)0x7fff001fee71 = t295;
    *(uint64_t*)0x7fff001fee70 = v5366;

    // 0x141ece283: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
    *(uint64_t*)0x7fff001feec8 = v5379;

    // 0x141ece2b5: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5410;

    // 0x141ece2e0: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
    *(uint64_t*)0x7fff001fef60 = v5441;

    // 0x141ece2fd: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v5472;

    // 0x141ece30c: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
    *(uint64_t*)0x7fff001fef98 = v5491;

    // 0x141ece31b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
    *(uint64_t*)0x7fff001fefb0 = v5504;

    // 0x141ece3ba: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t331;
    *(uint8_t*)0x7fff001fefde = t332;
    *(uint8_t*)0x7fff001fefdd = t333;
    *(uint8_t*)0x7fff001fefdc = t334;
    *(uint8_t*)0x7fff001fefdb = t335;
    *(uint8_t*)0x7fff001fefda = t336;
    *(uint8_t*)0x7fff001fefd9 = t337;
    *(uint64_t*)0x7fff001fefd8 = v5686;

    // 0x141ece3cc: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8b;
    *(uint8_t*)0x7fff001fefe6 = 0x1d;
    *(uint8_t*)0x7fff001fefe5 = 0x88;
    *(uint8_t*)0x7fff001fefe4 = 0xe3;
    *(uint8_t*)0x7fff001fefe3 = 0x16;
    *(uint8_t*)0x7fff001fefe2 = 0xbb;
    *(uint8_t*)0x7fff001fefe1 = 0xbb;
    *(uint64_t*)0x7fff001fefe0 = v5705;

    // 0x141ece3ed: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xf3;
    *(uint8_t*)0x7fff001fefee = 0x6;
    *(uint8_t*)0x7fff001fefed = 0x7a;
    *(uint8_t*)0x7fff001fefec = 0x7;
    *(uint8_t*)0x7fff001fefeb = 0xce;
    *(uint8_t*)0x7fff001fefea = 0x21;
    *(uint8_t*)0x7fff001fefe9 = 0x75;
    *(uint64_t*)0x7fff001fefe8 = v5734;

    // 0x1403da91f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa9;
    *(uint64_t*)0x7fff001fee38 = 0x1403da924;

    // 0x1403da92c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa9;
    *(uint64_t*)0x7fff001feff8 = 0x1403da930;

    // 0x199e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
