# Devirtualized pseudocode — chain bdll_1803b5a76

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b5a76` |
| seed | `0xd3b46c540a256e69` |
| insns_emulated | `3522` |
| expected_insns | `950` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6819e9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 956 |
| raw mem_writes | 6178 |
| stmts after lifting | 2340 |
| constant-only writes before fold | 1472 |
| constant-only writes after fold  | 1472 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 780 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.24 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6819eb
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v2851 - v2794)
    t3 = (v2909 - v2902)
    t4 = (v2938 + v2930)
    t5 = (v3012 + v2993)
    t6 = (v3215 + v2917)
    t7 = (v3844 + v3846)
    t8 = -(v5991)
    t9 = (v6260 + v3193)
   t10 = (v6495 - v5991)
   t11 = (v6711 - v6713)
   t12 = (v6715 - v6704)
   t13 = (v6731 + v6723)
   t14 = (v6944 - v6946)
   t15 = (v7329 - v7327)
   t16 = (v7331 - v7320)
   t17 = (v7349 + v7347)
   t18 = (v7396 + v7382)
   t19 = (v7770 * v7768)
   t20 = (v7776 >> 0x20)
   t21 = (v7785 >> 0x3c)
   t22 = (v7778 >> (zext<64>(extract<7:0>(v7787)) & 0x3f))
   t23 = (v7772 ^ v7794)
   t24 = (v7832 * v7768)
   t25 = (v7839 ^ v7606)
   t26 = (v7894 * v7843)
   t27 = (v7900 ^ v7896)
   t28 = zext<?>(v7922)
   t29 = (v7932 * v7843)
   t30 = (v7938 ^ v7934)
   t31 = (((~(v7987) & ~(v7991)) == 1) ? v7940 : v7983)
   t32 = (v7995 * v7843)
   t33 = (v8001 ^ v7606)
   t34 = (v8014 ^ v7997)
   t35 = (v8028 * v7843)
   t36 = (v8034 - v8030)
   t37 = extract<63:56>(v2059)
   t38 = extract<55:48>(v2059)
   t39 = extract<47:40>(v2059)
   t40 = extract<39:32>(v2059)
   t41 = extract<31:24>(v2059)
   t42 = extract<23:16>(v2059)
   t43 = extract<15:8>(v2059)
   t44 = extract<63:56>(v2050)
   t45 = extract<55:48>(v2050)
   t46 = extract<47:40>(v2050)
   t47 = extract<39:32>(v2050)
   t48 = extract<31:24>(v2050)
   t49 = extract<23:16>(v2050)
   t50 = extract<15:8>(v2050)
   t51 = extract<63:56>(v2056)
   t52 = extract<55:48>(v2056)
   t53 = extract<47:40>(v2056)
   t54 = extract<39:32>(v2056)
   t55 = extract<31:24>(v2056)
   t56 = extract<23:16>(v2056)
   t57 = extract<15:8>(v2056)
   t58 = extract<63:56>(v2048)
   t59 = extract<55:48>(v2048)
   t60 = extract<47:40>(v2048)
   t61 = extract<39:32>(v2048)
   t62 = extract<31:24>(v2048)
   t63 = extract<23:16>(v2048)
   t64 = extract<15:8>(v2048)
   t65 = extract<63:56>(v2049)
   t66 = extract<55:48>(v2049)
   t67 = extract<47:40>(v2049)
   t68 = extract<39:32>(v2049)
   t69 = extract<31:24>(v2049)
   t70 = extract<23:16>(v2049)
   t71 = extract<15:8>(v2049)
   t72 = extract<63:56>(v2055)
   t73 = extract<55:48>(v2055)
   t74 = extract<47:40>(v2055)
   t75 = extract<39:32>(v2055)
   t76 = extract<31:24>(v2055)
   t77 = extract<23:16>(v2055)
   t78 = extract<15:8>(v2055)
   t79 = extract<63:56>(v2054)
   t80 = extract<55:48>(v2054)
   t81 = extract<47:40>(v2054)
   t82 = extract<39:32>(v2054)
   t83 = extract<31:24>(v2054)
   t84 = extract<23:16>(v2054)
   t85 = extract<15:8>(v2054)
   t86 = extract<63:56>(v2051)
   t87 = extract<55:48>(v2051)
   t88 = extract<47:40>(v2051)
   t89 = extract<39:32>(v2051)
   t90 = extract<31:24>(v2051)
   t91 = extract<23:16>(v2051)
   t92 = extract<15:8>(v2051)
   t93 = extract<63:56>(v2247)
   t94 = extract<55:48>(v2247)
   t95 = extract<47:40>(v2247)
   t96 = extract<39:32>(v2247)
   t97 = extract<31:24>(v2247)
   t98 = extract<23:16>(v2247)
   t99 = extract<15:8>(v2247)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2053)
  t108 = extract<55:48>(v2053)
  t109 = extract<47:40>(v2053)
  t110 = extract<39:32>(v2053)
  t111 = extract<31:24>(v2053)
  t112 = extract<23:16>(v2053)
  t113 = extract<15:8>(v2053)
  t114 = extract<63:56>(v2057)
  t115 = extract<55:48>(v2057)
  t116 = extract<47:40>(v2057)
  t117 = extract<39:32>(v2057)
  t118 = extract<31:24>(v2057)
  t119 = extract<23:16>(v2057)
  t120 = extract<15:8>(v2057)
  t121 = extract<63:56>(v2794)
  t122 = extract<55:48>(v2794)
  t123 = extract<47:40>(v2794)
  t124 = extract<39:32>(v2794)
  t125 = extract<31:24>(v2794)
  t126 = extract<23:16>(v2794)
  t127 = extract<15:8>(v2794)
  t128 = extract<63:56>(v3014)
  t129 = extract<55:48>(v3014)
  t130 = extract<47:40>(v3014)
  t131 = extract<39:32>(v3014)
  t132 = extract<31:24>(v3014)
  t133 = extract<23:16>(v3014)
  t134 = extract<15:8>(v3014)
  t135 = extract<63:56>(v3100)
  t136 = extract<55:48>(v3100)
  t137 = extract<47:40>(v3100)
  t138 = extract<39:32>(v3100)
  t139 = extract<31:24>(v3100)
  t140 = extract<23:16>(v3100)
  t141 = extract<15:8>(v3100)
  t142 = extract<63:56>(v3126)
  t143 = extract<55:48>(v3126)
  t144 = extract<47:40>(v3126)
  t145 = extract<39:32>(v3126)
  t146 = extract<31:24>(v3126)
  t147 = extract<23:16>(v3126)
  t148 = extract<15:8>(v3126)
  t149 = extract<63:56>(v3139)
  t150 = extract<55:48>(v3139)
  t151 = extract<47:40>(v3139)
  t152 = extract<39:32>(v3139)
  t153 = extract<31:24>(v3139)
  t154 = extract<23:16>(v3139)
  t155 = extract<15:8>(v3139)
  t156 = extract<63:56>(v3152)
  t157 = extract<55:48>(v3152)
  t158 = extract<47:40>(v3152)
  t159 = extract<39:32>(v3152)
  t160 = extract<31:24>(v3152)
  t161 = extract<23:16>(v3152)
  t162 = extract<15:8>(v3152)
  t163 = extract<63:56>(v3165)
  t164 = extract<55:48>(v3165)
  t165 = extract<47:40>(v3165)
  t166 = extract<39:32>(v3165)
  t167 = extract<31:24>(v3165)
  t168 = extract<23:16>(v3165)
  t169 = extract<15:8>(v3165)
  t170 = extract<63:56>(v3178)
  t171 = extract<55:48>(v3178)
  t172 = extract<47:40>(v3178)
  t173 = extract<39:32>(v3178)
  t174 = extract<31:24>(v3178)
  t175 = extract<23:16>(v3178)
  t176 = extract<15:8>(v3178)
  t177 = extract<63:56>(v3193)
  t178 = extract<55:48>(v3193)
  t179 = extract<47:40>(v3193)
  t180 = extract<39:32>(v3193)
  t181 = extract<31:24>(v3193)
  t182 = extract<23:16>(v3193)
  t183 = extract<15:8>(v3193)
  t184 = extract<63:56>(v6149)
  t185 = extract<55:48>(v6149)
  t186 = extract<47:40>(v6149)
  t187 = extract<39:32>(v6149)
  t188 = extract<31:24>(v6149)
  t189 = extract<23:16>(v6149)
  t190 = extract<15:8>(v6149)
  t191 = extract<63:56>(v6536)
  t192 = extract<55:48>(v6536)
  t193 = extract<47:40>(v6536)
  t194 = extract<39:32>(v6536)
  t195 = extract<31:24>(v6536)
  t196 = extract<23:16>(v6536)
  t197 = extract<15:8>(v6536)
  t198 = extract<63:56>(v6960)
  t199 = extract<55:48>(v6960)
  t200 = extract<47:40>(v6960)
  t201 = extract<39:32>(v6960)
  t202 = extract<31:24>(v6960)
  t203 = extract<23:16>(v6960)
  t204 = extract<15:8>(v6960)
  t205 = extract<63:56>(v7176)
  t206 = extract<55:48>(v7176)
  t207 = extract<47:40>(v7176)
  t208 = extract<39:32>(v7176)
  t209 = extract<31:24>(v7176)
  t210 = extract<23:16>(v7176)
  t211 = extract<15:8>(v7176)
  t212 = extract<63:56>(v7404)
  t213 = extract<55:48>(v7404)
  t214 = extract<47:40>(v7404)
  t215 = extract<39:32>(v7404)
  t216 = extract<31:24>(v7404)
  t217 = extract<23:16>(v7404)
  t218 = extract<15:8>(v7404)
  t219 = extract<63:56>(v7600)
  t220 = extract<55:48>(v7600)
  t221 = extract<47:40>(v7600)
  t222 = extract<39:32>(v7600)
  t223 = extract<31:24>(v7600)
  t224 = extract<23:16>(v7600)
  t225 = extract<15:8>(v7600)
  t226 = extract<63:56>(v7604)
  t227 = extract<55:48>(v7604)
  t228 = extract<47:40>(v7604)
  t229 = extract<39:32>(v7604)
  t230 = extract<31:24>(v7604)
  t231 = extract<23:16>(v7604)
  t232 = extract<15:8>(v7604)
  t233 = extract<63:56>(v7624)
  t234 = extract<55:48>(v7624)
  t235 = extract<47:40>(v7624)
  t236 = extract<39:32>(v7624)
  t237 = extract<31:24>(v7624)
  t238 = extract<23:16>(v7624)
  t239 = extract<15:8>(v7624)
  t240 = extract<63:56>(v7634)
  t241 = extract<55:48>(v7634)
  t242 = extract<47:40>(v7634)
  t243 = extract<39:32>(v7634)
  t244 = extract<31:24>(v7634)
  t245 = extract<23:16>(v7634)
  t246 = extract<15:8>(v7634)
  t247 = extract<63:56>(v7612)
  t248 = extract<55:48>(v7612)
  t249 = extract<47:40>(v7612)
  t250 = extract<39:32>(v7612)
  t251 = extract<31:24>(v7612)
  t252 = extract<23:16>(v7612)
  t253 = extract<15:8>(v7612)
  t254 = extract<63:56>(v7760)
  t255 = extract<55:48>(v7760)
  t256 = extract<47:40>(v7760)
  t257 = extract<39:32>(v7760)
  t258 = extract<31:24>(v7760)
  t259 = extract<23:16>(v7760)
  t260 = extract<15:8>(v7760)
  t261 = extract<31:0>(v7902)
  t262 = -(v7949)
  t263 = extract<63:56>(v7606)
  t264 = extract<55:48>(v7606)
  t265 = extract<47:40>(v7606)
  t266 = extract<39:32>(v7606)
  t267 = extract<31:24>(v7606)
  t268 = extract<23:16>(v7606)
  t269 = extract<15:8>(v7606)
  t270 = extract<7:0>(v8030)
  t271 = (0x2 * extract<7:0>(v8030))
  t272 = (0x3 * extract<7:0>(v8030))
  t273 = (0x4 * extract<7:0>(v8030))
  t274 = (0x5 * extract<7:0>(v8030))
  t275 = (0x6 * extract<7:0>(v8030))
  t276 = (0x7 * extract<7:0>(v8030))
  t277 = (0x8 * extract<7:0>(v8030))
  t278 = (0x9 * extract<7:0>(v8030))
  t279 = (0xa * extract<7:0>(v8030))
  t280 = (0xb * extract<7:0>(v8030))
  t281 = (0xc * extract<7:0>(v8030))
  t282 = (0xd * extract<7:0>(v8030))
  t283 = (0xe * extract<7:0>(v8030))
  t284 = (0xf * extract<7:0>(v8030))
  t285 = (0x10 * extract<7:0>(v8030))
  t286 = (0x11 * extract<7:0>(v8030))
  t287 = (0x12 * extract<7:0>(v8030))
  t288 = (0x13 * extract<7:0>(v8030))
  t289 = (0x14 * extract<7:0>(v8030))
  t290 = (0x15 * extract<7:0>(v8030))
  t291 = (0x16 * extract<7:0>(v8030))
  t292 = (0x17 * extract<7:0>(v8030))
  t293 = (0x18 * extract<7:0>(v8030))
  t294 = (0x19 * extract<7:0>(v8030))
  t295 = (0x1a * extract<7:0>(v8030))
  t296 = (0x1b * extract<7:0>(v8030))
  t297 = (0x1c * extract<7:0>(v8030))
  t298 = (0x1d * extract<7:0>(v8030))
  t299 = (0x1e * extract<7:0>(v8030))
  t300 = (0x1f * extract<7:0>(v8030))
  t301 = (0x20 * extract<7:0>(v8030))
  t302 = (0x21 * extract<7:0>(v8030))
  t303 = (0x22 * extract<7:0>(v8030))
  t304 = (0x23 * extract<7:0>(v8030))
  t305 = (0x24 * extract<7:0>(v8030))
  t306 = (0x25 * extract<7:0>(v8030))
  t307 = (0x26 * extract<7:0>(v8030))
  t308 = (0x27 * extract<7:0>(v8030))
  t309 = (0x28 * extract<7:0>(v8030))
  t310 = (0x29 * extract<7:0>(v8030))
  t311 = (0x2a * extract<7:0>(v8030))
  t312 = (0x2b * extract<7:0>(v8030))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e76211: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805ba1ed: mov rbp, rsp
    rbp = v2770;

    // 0x1805ba1f7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1805ba1ff: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x1805ba207: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1805ba231: setb bl
    rbx = t1;

    // 0x1805ba24d: mov rcx, rax
    rcx = v2851;

    // 0x1805ba253: mov rdi, rcx
    rdi = v2855;

    // 0x1805ba26a: mov r14, rdx
    r14 = v2849;

    // 0x1805ba27e: sub rax, r9
    rax = t2;

    // 0x1805ba281: mov rdx, r9
    rdx = v2794;

    // 0x1805ba28b: sub rax, r8
    rax = t3;

    // 0x1805ba298: add rsi, rax
    rsi = t4;

    // 0x1805ba2a8: mov r11, rax
    r11 = v2950;

    // 0x1805ba2d7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805ba2dc: add rax, r9
    rax = t5;

    // 0x1805ba30a: mov r15, r12
    r15 = v2673;

    // 0x1805ba320: mov r12, rax
    r12 = v3083;

    // 0x1805ba323: mov r9, qword ptr [r15]
    r9 = v2710;

    // 0x1805ba32d: mov r9, qword ptr [r15 + 0x38]
    r9 = v2050;

    // 0x1805ba338: mov r14, qword ptr [r15 + 0x50]
    r14 = v2234;

    // 0x1805ba340: mov r9, qword ptr [r15 + 0x78]
    r9 = v2048;

    // 0x1805ba348: mov r9, qword ptr [r15 + 0x80]
    r9 = v2049;

    // 0x1805ba356: mov r9, qword ptr [r15 + 0xc8]
    r9 = v2051;

    // 0x1805ba364: mov rax, qword ptr [r15 + 0x120]
    rax = v2058;

    // 0x1805ba372: mov r9, qword ptr [r15 + 0x138]
    r9 = v2053;

    // 0x1805ba380: mov rax, qword ptr [r15 + 0x170]
    rax = v2411;

    // 0x1805ba387: mov r9, qword ptr [r15 + 0x178]
    r9 = v2057;

    // 0x1805ba399: mov r15, rax
    r15 = v3191;

    // 0x1805ba39c: add rsi, r8
    rsi = v2902;

    // 0x1805ba3f5: sub r8, rdi
    r8 = v3296;

    // 0x1805ba405: add rsi, rdx
    rsi = t6;

    // 0x1805ba408: add rsi, rdi
    rsi = v3322;

    // 0x1805ba40f: add rsi, r9
    rsi = v3330;

    // 0x1805ba431: mov rsi, rcx
    rsi = v2855;

    // 0x1805ba444: or bl, r12b
    rbx = t1;

    // 0x1805ba44a: imul r8, rsi
    r8 = v3386;

    // 0x1805ba46f: mov r8, rcx
    r8 = v2855;

    // 0x1805ba482: imul r9, rsi
    r9 = v3450;

    // 0x1805ba4a8: mov r8, rcx
    r8 = v2855;

    // 0x1805ba4bb: imul r9, rsi
    r9 = v3520;

    // 0x1805ba50e: imul r8, rsi
    r8 = v3610;

    // 0x1805ba571: mov r14, qword ptr [rbp - 0x10]
    r14 = v2849;

    // 0x1805ba579: add rdi, rcx
    rdi = v3691;

    // 0x1805ba5ad: sub rcx, rsi
    rcx = v3779;

    // 0x1805ba5c0: add rdi, rsi
    rdi = v3805;

    // 0x1805ba5cb: add rdi, r8
    rdi = v3813;

    // 0x1805ba5ce: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2993;

    // 0x1805ba5d5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3165;

    // 0x1805ba5dc: lea r8, [rcx + rdx]
    r8 = t7;

    // 0x1805ba5e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3014;

    // 0x1805ba5eb: sub rcx, r8
    rcx = v3854;

    // 0x1805ba607: add r8, rdx
    r8 = v3870;

    // 0x1805ba60a: add r8, rcx
    r8 = v3889;

    // 0x1805ba617: mov rax, r15
    rax = v3213;

    // 0x1805ba61a: mov r10, r15
    r10 = v3213;

    // 0x1805ba61d: xor r10, rsi
    r10 = v3905;

    // 0x1805ba624: mov rcx, r10
    rcx = v3918;

    // 0x1805ba62b: mov r9, r10
    r9 = v3918;

    // 0x1805ba63f: mov rbx, r15
    rbx = v3213;

    // 0x1805ba642: xor rbx, r11
    rbx = v3947;

    // 0x1805ba649: mov rcx, rbx
    rcx = v3958;

    // 0x1805ba650: mov rdx, rbx
    rdx = v3958;

    // 0x1805ba672: mov r11, r15
    r11 = v3213;

    // 0x1805ba675: xor r11, r10
    r11 = v4009;

    // 0x1805ba67c: mov rcx, r11
    rcx = v4020;

    // 0x1805ba683: mov rsi, r11
    rsi = v4020;

    // 0x1805ba6a1: mov r11, r15
    r11 = v3213;

    // 0x1805ba6a4: xor r11, r10
    r11 = v4067;

    // 0x1805ba6ab: mov rcx, r11
    rcx = v4078;

    // 0x1805ba6b2: mov rbx, r11
    rbx = v4078;

    // 0x1805ba706: mov r11, r15
    r11 = v3213;

    // 0x1805ba709: xor r11, r10
    r11 = v4187;

    // 0x1805ba710: mov rcx, r11
    rcx = v4198;

    // 0x1805ba717: mov r15, r11
    r15 = v4198;

    // 0x1805ba747: mov r11, rax
    r11 = v3907;

    // 0x1805ba74a: xor r11, r10
    r11 = v4264;

    // 0x1805ba751: mov rcx, r11
    rcx = v4275;

    // 0x1805ba758: mov r9, r11
    r9 = v4275;

    // 0x1805ba78a: mov r10, rax
    r10 = v3907;

    // 0x1805ba78d: xor r10, r8
    r10 = v4346;

    // 0x1805ba794: mov rcx, r10
    rcx = v4357;

    // 0x1805ba79b: mov rdi, r10
    rdi = v4357;

    // 0x1805ba7b9: mov r10, rax
    r10 = v3907;

    // 0x1805ba7bc: xor r10, r8
    r10 = v4404;

    // 0x1805ba7c3: mov rcx, r10
    rcx = v4415;

    // 0x1805ba7ca: mov r11, r10
    r11 = v4415;

    // 0x1805ba7fc: mov r10, r14
    r10 = v3725;

    // 0x1805ba80f: sub r8, rsi
    r8 = v4495;

    // 0x1805ba833: mov r9, rax
    r9 = v3907;

    // 0x1805ba83a: xor r9, rdx
    r9 = v4538;

    // 0x1805ba841: mov rcx, r9
    rcx = v4560;

    // 0x1805ba848: mov r10, r9
    r10 = v4560;

    // 0x1805ba84f: shr r10, cl
    r10 = v4575;

    // 0x1805ba86e: mov r11, rdx
    r11 = v4624;

    // 0x1805ba87b: xor rax, rdx
    rax = v4628;

    // 0x1805ba882: mov rcx, rax
    rcx = v4637;

    // 0x1805ba889: mov r15, rax
    r15 = v4637;

    // 0x1805ba8aa: add r8, rsi
    r8 = v4480;

    // 0x1805ba8ad: mov rcx, r15
    rcx = v4697;

    // 0x1805ba8b0: sub rcx, r8
    rcx = v4712;

    // 0x1805ba8c4: add r14, r8
    r14 = v4704;

    // 0x1805ba8d1: mov rax, qword ptr [rbp - 0x58]
    rax = v3352;

    // 0x1805ba8d5: mov rdi, rax
    rdi = v4746;

    // 0x1805ba8d8: xor rdi, rsi
    rdi = v4744;

    // 0x1805ba8df: mov rcx, rdi
    rcx = v4757;

    // 0x1805ba8e6: mov rdx, rdi
    rdx = v4757;

    // 0x1805ba8fd: mov r10, rax
    r10 = v4746;

    // 0x1805ba900: mov r11, rax
    r11 = v4746;

    // 0x1805ba903: xor r10, r8
    r10 = v4793;

    // 0x1805ba90a: mov rcx, r10
    rcx = v4806;

    // 0x1805ba911: mov rdi, r10
    rdi = v4806;

    // 0x1805ba918: shr rdi, cl
    rdi = v4821;

    // 0x1805ba933: mov r8, rax
    r8 = v4746;

    // 0x1805ba936: xor r8, rsi
    r8 = v4857;

    // 0x1805ba93d: mov rcx, r8
    rcx = v4868;

    // 0x1805ba944: mov r10, r8
    r10 = v4868;

    // 0x1805ba982: sub rdi, r14
    rdi = v4942;

    // 0x1805ba990: mov r9, rdi
    r9 = v4965;

    // 0x1805ba9a6: mov rsi, r11
    rsi = v4797;

    // 0x1805ba9a9: xor rsi, rax
    rsi = v4987;

    // 0x1805ba9b0: mov rcx, rsi
    rcx = v4998;

    // 0x1805ba9b7: mov rdi, rsi
    rdi = v4998;

    // 0x1805ba9dd: mov rdi, rcx
    rdi = v5062;

    // 0x1805ba9ea: mov rsi, r11
    rsi = v4797;

    // 0x1805ba9ed: xor rsi, rax
    rsi = v5066;

    // 0x1805ba9f4: mov rcx, rsi
    rcx = v5077;

    // 0x1805ba9fb: mov r8, rsi
    r8 = v5077;

    // 0x1805baa0a: mov r10, rdi
    r10 = v5108;

    // 0x1805baa1f: mov rax, r8
    rax = v5139;

    // 0x1805baa22: mov r12, r14
    r12 = v4736;

    // 0x1805baa25: sub rax, r14
    rax = v5157;

    // 0x1805baa28: sub rax, r9
    rax = v5161;

    // 0x1805baa35: mov r14, qword ptr [rbp - 0x40]
    r14 = v3907;

    // 0x1805baa39: mov rdi, r14
    rdi = v5179;

    // 0x1805baa3c: xor rdi, rdx
    rdi = v5177;

    // 0x1805baa43: mov rcx, rdi
    rcx = v5190;

    // 0x1805baa4a: mov rsi, rdi
    rsi = v5190;

    // 0x1805baa72: mov rdi, r14
    rdi = v5179;

    // 0x1805baa75: mov r11, r14
    r11 = v5179;

    // 0x1805baa78: xor rdi, rax
    rdi = v5240;

    // 0x1805baa7f: mov rcx, rdi
    rcx = v5253;

    // 0x1805baa86: mov rdx, rdi
    rdx = v5253;

    // 0x1805baab1: mov rdi, r14
    rdi = v5179;

    // 0x1805baab4: xor rdi, rsi
    rdi = v5309;

    // 0x1805baabb: mov rcx, rdi
    rcx = v5320;

    // 0x1805baac2: mov r8, rdi
    r8 = v5320;

    // 0x1805baae3: mov rdi, rbx
    rdi = v5221;

    // 0x1805baafa: mov r8, qword ptr [rbp - 0x38]
    r8 = v3285;

    // 0x1805bab05: mov r13, rdi
    r13 = v5378;

    // 0x1805bab08: add rsi, r12
    rsi = v5159;

    // 0x1805bab15: sub r10, rsi
    r10 = v5429;

    // 0x1805bab23: mov rbx, r10
    rbx = v5452;

    // 0x1805bab39: mov r8, r14
    r8 = v5179;

    // 0x1805bab3c: xor r8, rdi
    r8 = v5474;

    // 0x1805bab43: mov rcx, r8
    rcx = v5485;

    // 0x1805bab4a: mov r10, r8
    r10 = v5485;

    // 0x1805bab85: mov r8, r11
    r8 = v5244;

    // 0x1805bab88: xor r8, rdi
    r8 = v5555;

    // 0x1805bab8f: mov rcx, r8
    rcx = v5566;

    // 0x1805bab96: mov rax, r8
    rax = v5566;

    // 0x1805babb4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4143;

    // 0x1805babbb: mov r8, qword ptr [rbp - 0x108]
    r8 = v4505;

    // 0x1805babc6: add rdx, rcx
    rdx = v5615;

    // 0x1805babc9: mov r10, rdx
    r10 = v5631;

    // 0x1805babdd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4317;

    // 0x1805babe8: mov rdi, rcx
    rdi = v5656;

    // 0x1805babeb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3113;

    // 0x1805babef: add rdi, rcx
    rdi = v5662;

    // 0x1805bac07: sub rax, r12
    rax = v5606;

    // 0x1805bac0a: sub rax, r9
    rax = v5727;

    // 0x1805bac0d: sub rax, r13
    rax = v5735;

    // 0x1805bac10: sub rax, rbx
    rax = v5743;

    // 0x1805bac20: add rsi, qword ptr [rbp - 0xb8]
    rsi = v3087;

    // 0x1805bac27: add rsi, rbx
    rsi = v5769;

    // 0x1805bac3b: add rax, rcx
    rax = v5787;

    // 0x1805bac42: mov rsi, r11
    rsi = v5244;

    // 0x1805bac48: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x1805bac60: mov r11, rdx
    r11 = v5654;

    // 0x1805bac7b: sub rsi, r11
    rsi = v5872;

    // 0x1805bac88: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2796;

    // 0x1805bac92: mov rcx, r8
    rcx = v5625;

    // 0x1805baca0: sub rax, r11
    rax = v5899;

    // 0x1805baca3: sub rax, rsi
    rax = v5924;

    // 0x1805bacb3: mov rbx, rsi
    rbx = v5942;

    // 0x1805bacc6: mov r8, rax
    r8 = v5962;

    // 0x1805bacd3: mov r11, r9
    r11 = v5820;

    // 0x1805bace1: mov r13, qword ptr [rbp - 0x88]
    r13 = v2794;

    // 0x1805bace8: sub r10, r13
    r10 = t8;

    // 0x1805bacf6: mov rsi, rcx
    rsi = v5907;

    // 0x1805bacf9: sub r11, r13
    r11 = t8;

    // 0x1805bacfc: sub r11, r10
    r11 = v6018;

    // 0x1805bacff: mov rax, qword ptr [rbp - 0x118]
    rax = v4668;

    // 0x1805bad27: mov rcx, rdx
    rcx = v5654;

    // 0x1805bad38: add rdx, r9
    rdx = v6078;

    // 0x1805bad46: sub r9, rdx
    r9 = v6074;

    // 0x1805bad53: add rdx, r9
    rdx = v6111;

    // 0x1805bad5e: mov rdx, rax
    rdx = v6034;

    // 0x1805bad61: or rdx, rsi
    rdx = v6016;

    // 0x1805bad64: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3126;

    // 0x1805bad68: mov rax, qword ptr [rbp - 0x58]
    rax = v3352;

    // 0x1805bad6c: sub rsi, rax
    rsi = v6145;

    // 0x1805bad73: mov r12, rcx
    r12 = v6072;

    // 0x1805bad7a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3559;

    // 0x1805bad7e: sub rsi, rax
    rsi = v6174;

    // 0x1805bad81: sub rsi, r12
    rsi = v6176;

    // 0x1805bad8c: mov r8, qword ptr [rbp - 0x10]
    r8 = v4952;

    // 0x1805bad90: mov r10, r8
    r10 = v6207;

    // 0x1805bad93: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5439;

    // 0x1805bad97: or r10, rbx
    r10 = v6211;

    // 0x1805bad9a: or r10, rcx
    r10 = v6072;

    // 0x1805bad9d: mov r15, r14
    r15 = v5548;

    // 0x1805bada0: or r10, r14
    r10 = v5548;

    // 0x1805bada3: or r10, rdx
    r10 = v6138;

    // 0x1805bada6: mov r14, rdx
    r14 = v6138;

    // 0x1805bada9: or r14, rcx
    r14 = v6072;

    // 0x1805badac: mov rdx, r14
    rdx = v6245;

    // 0x1805badaf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3014;

    // 0x1805badba: mov rax, qword ptr [rbp - 0xa8]
    rax = v2993;

    // 0x1805badc1: add rax, qword ptr [rbp - 0xb0]
    rax = t9;

    // 0x1805badc8: sub rax, rdx
    rax = v6262;

    // 0x1805badd3: mov rcx, rax
    rcx = v6278;

    // 0x1805badd6: add rdx, qword ptr [rbp - 0x30]
    rdx = v2973;

    // 0x1805badea: sub rax, rcx
    rax = v6303;

    // 0x1805baded: sub rsi, r8
    rsi = v6254;

    // 0x1805badf0: mov rdx, rsi
    rdx = v6319;

    // 0x1805badf3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5108;

    // 0x1805badfb: sub rax, rdx
    rax = v6311;

    // 0x1805bae0b: mov rax, qword ptr [rbp - 0x120]
    rax = v3870;

    // 0x1805bae12: add rax, r8
    rax = v6353;

    // 0x1805bae15: sub rsi, rdx
    rsi = v6319;

    // 0x1805bae18: add rax, rdx
    rax = v6355;

    // 0x1805bae1f: sub rsi, rcx
    rsi = v6363;

    // 0x1805bae22: add rax, rcx
    rax = v6371;

    // 0x1805bae29: add rax, rsi
    rax = v6391;

    // 0x1805bae2c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5799;

    // 0x1805bae30: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x1805bae57: mov rbx, rdi
    rbx = v6329;

    // 0x1805bae5f: mov rax, qword ptr [rbp - 0x128]
    rax = v3100;

    // 0x1805bae66: sub rax, r13
    rax = t10;

    // 0x1805bae6f: mov rdi, r15
    rdi = v6227;

    // 0x1805bae7d: add rax, r13
    rax = v5991;

    // 0x1805bae84: mov r15, r8
    r15 = v6413;

    // 0x1805bae87: mov r8, qword ptr [rbp - 0x60]
    r8 = v6192;

    // 0x1805bae8b: add r8, r12
    r8 = v6170;

    // 0x1805bae8e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3352;

    // 0x1805bae92: add rdx, r8
    rdx = v6559;

    // 0x1805bae95: mov rax, qword ptr [rbp - 0x68]
    rax = v6149;

    // 0x1805bae99: sub rax, r8
    rax = v6577;

    // 0x1805bae9f: mov rcx, r8
    rcx = v6587;

    // 0x1805baea2: mov r13, qword ptr [rbp - 0x10]
    r13 = v4952;

    // 0x1805baeaa: add rdx, rcx
    rdx = v6599;

    // 0x1805baead: sub rax, rcx
    rax = v6579;

    // 0x1805baeb0: sub r8, rcx
    r8 = v6587;

    // 0x1805baeb3: mov rcx, rax
    rcx = v6611;

    // 0x1805baeba: add rdx, rcx
    rdx = v6629;

    // 0x1805baebd: sub r8, rcx
    r8 = v6619;

    // 0x1805baec0: sub rax, rcx
    rax = v6611;

    // 0x1805baec8: add rdx, r8
    rdx = v6657;

    // 0x1805baecb: sub rax, r8
    rax = v6649;

    // 0x1805baed2: add rax, rdx
    rax = v6661;

    // 0x1805baee3: mov r12, qword ptr [rbp - 0x48]
    r12 = v2796;

    // 0x1805baeea: mov rax, qword ptr [rbp - 0x130]
    rax = v3139;

    // 0x1805baef1: mov r15, qword ptr [rbp - 0x80]
    r15 = v2792;

    // 0x1805baef5: sub rax, r15
    rax = t11;

    // 0x1805baef8: sub rax, rdi
    rax = t12;

    // 0x1805baf05: add r8, rax
    r8 = t13;

    // 0x1805baf19: lea rbx, [rdi + r14]
    rbx = v6704;

    // 0x1805baf31: sub r8, r14
    r8 = v6733;

    // 0x1805baf34: sub r8, rdx
    r8 = v6778;

    // 0x1805baf47: mov rbx, r8
    rbx = v6786;

    // 0x1805baf4a: mov r12, qword ptr [rbp - 0x70]
    r12 = v5108;

    // 0x1805baf52: sub rcx, rdx
    rcx = v6803;

    // 0x1805baf55: sub rcx, rbx
    rcx = v6819;

    // 0x1805baf68: add rdi, r14
    rdi = v6845;

    // 0x1805baf6b: add rdi, rdx
    rdi = v6853;

    // 0x1805baf6e: sub r8, rbx
    r8 = v6786;

    // 0x1805baf71: add rdi, rbx
    rdi = v6861;

    // 0x1805baf74: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5439;

    // 0x1805baf7c: sub r8, rax
    r8 = v6869;

    // 0x1805baf7f: add rdi, rax
    rdi = v6877;

    // 0x1805baf8f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6227;

    // 0x1805baf9a: add rax, r8
    rax = v6909;

    // 0x1805baf9d: mov r15, qword ptr [rbp - 0x98]
    r15 = v2673;

    // 0x1805bafab: mov rax, qword ptr [rbp - 0x140]
    rax = v3152;

    // 0x1805bafb2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3178;

    // 0x1805bafb9: sub rax, rcx
    rax = t14;

    // 0x1805bafc0: add rax, rcx
    rax = v6946;

    // 0x1805bafca: add r11, qword ptr [rbp - 0xd0]
    r11 = v6001;

    // 0x1805bafd5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6055;

    // 0x1805bafd9: sub rax, rcx
    rax = v6987;

    // 0x1805bafe9: mov r14, r12
    r14 = v6813;

    // 0x1805baff0: mov rax, qword ptr [rbp - 0xe8]
    rax = v5708;

    // 0x1805baff7: sub rax, rcx
    rax = v7015;

    // 0x1805baffa: sub rax, rsi
    rax = v7017;

    // 0x1805bb00a: sub r9, qword ptr [rbp - 0x20]
    r9 = v6103;

    // 0x1805bb018: add rdi, r9
    rdi = v7051;

    // 0x1805bb01b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4952;

    // 0x1805bb023: sub r9, rdi
    r9 = v7043;

    // 0x1805bb030: lea r12, [r9 + rax]
    r12 = v7075;

    // 0x1805bb038: sub r9, r12
    r9 = v7067;

    // 0x1805bb045: add rdx, r9
    rdx = v7091;

    // 0x1805bb04c: sub r9, rdx
    r9 = v7083;

    // 0x1805bb04f: add r9, rax
    r9 = v7075;

    // 0x1805bb05a: mov rax, r13
    rax = v6917;

    // 0x1805bb05d: or rax, rbx
    rax = v6885;

    // 0x1805bb060: mov rbx, rax
    rbx = v7131;

    // 0x1805bb063: or rbx, rcx
    rbx = v7061;

    // 0x1805bb066: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2794;

    // 0x1805bb06d: add rcx, r11
    rcx = v7147;

    // 0x1805bb070: or rbx, r14
    rbx = v7009;

    // 0x1805bb07a: add r11, rcx
    r11 = v7149;

    // 0x1805bb084: mov r11, qword ptr [rbp - 0x90]
    r11 = v3165;

    // 0x1805bb08b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5820;

    // 0x1805bb092: sub r11, rcx
    r11 = v7195;

    // 0x1805bb095: or r10, r14
    r10 = v7009;

    // 0x1805bb098: mov r13, r14
    r13 = v7009;

    // 0x1805bb09f: add r10, rcx
    r10 = v7197;

    // 0x1805bb0a9: mov r10, qword ptr [rbp - 0x40]
    r10 = v5834;

    // 0x1805bb0ad: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5855;

    // 0x1805bb0b4: sub r10, rcx
    r10 = v7239;

    // 0x1805bb0b7: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5909;

    // 0x1805bb0be: sub r10, r11
    r10 = v7243;

    // 0x1805bb0c1: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6040;

    // 0x1805bb0c8: sub r10, r14
    r10 = v7253;

    // 0x1805bb0cf: add rcx, qword ptr [rbp - 0x148]
    rcx = v2950;

    // 0x1805bb0d6: add rcx, r11
    rcx = v7275;

    // 0x1805bb0d9: add rcx, r14
    rcx = v7283;

    // 0x1805bb0dc: add rcx, r10
    rcx = v7291;

    // 0x1805bb0f4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2792;

    // 0x1805bb0f8: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3193;

    // 0x1805bb0ff: sub r11, rbx
    r11 = t15;

    // 0x1805bb102: sub r11, r10
    r11 = t16;

    // 0x1805bb105: mov r14, r11
    r14 = v7339;

    // 0x1805bb112: add r11, r14
    r11 = t17;

    // 0x1805bb115: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6457;

    // 0x1805bb11c: or rax, rcx
    rax = v7361;

    // 0x1805bb11f: or rax, r13
    rax = v7368;

    // 0x1805bb122: imul rax, r11
    rax = v7351;

    // 0x1805bb136: add r11, rax
    r11 = t18;

    // 0x1805bb140: mov rax, qword ptr [rbp - 0x100]
    rax = v5631;

    // 0x1805bb14e: add rax, qword ptr [rbp - 0x18]
    rax = v7425;

    // 0x1805bb152: add rax, rsi
    rax = v7433;

    // 0x1805bb155: mov rcx, rax
    rcx = v7441;

    // 0x1805bb165: add rax, r8
    rax = v7453;

    // 0x1805bb16f: mov rax, qword ptr [rbp - 0x38]
    rax = v5664;

    // 0x1805bb173: add rax, qword ptr [rbp - 0xf8]
    rax = v7480;

    // 0x1805bb17a: add rax, qword ptr [rbp - 0x20]
    rax = v7482;

    // 0x1805bb17e: add rax, rdi
    rax = v7490;

    // 0x1805bb181: add rax, r12
    rax = v7498;

    // 0x1805bb184: add rax, rdx
    rax = v7506;

    // 0x1805bb187: add rax, r9
    rax = v7514;

    // 0x1805bb18a: mov rcx, rax
    rcx = v7522;

    // 0x1805bb19e: mov r12, r15
    r12 = v6931;

    // 0x1805bb1a8: pop rbp
    rbp = v2057;

    // 0x180393aa9: mov rsp, r12
    rsp = v7550;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6403;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6536;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6681;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6923;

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
    r9 = v6960;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7176;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7220;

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
    rax = v7299;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7404;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7584;

    // 0x180019c53: mov rbp, rdx
    rbp = v7594;

    // 0x180019c56: mov rsi, rcx
    rsi = v7592;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v3897;

    // 0x180019c6b: mov rdi, r9
    rdi = v7606;

    // 0x180019c6e: imul rdi, rdx
    rdi = t19;

    // 0x180019c72: mov r8, rdi
    r8 = v7772;

    // 0x180019c75: shr r8, 0x20
    r8 = t20;

    // 0x180019c79: mov rcx, rdi
    rcx = v7772;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t21;

    // 0x180019c80: shr r8, cl
    r8 = t22;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7811;

    // 0x180019c97: sub rcx, r12
    rcx = v7813;

    // 0x180019ca3: xor rdi, r8
    rdi = t23;

    // 0x180019ca6: imul rdi, rdx
    rdi = t24;

    // 0x180019caa: xor rdi, r9
    rdi = t25;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7809;

    // 0x180019cb8: sub rcx, r13
    rcx = v7863;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7766;

    // 0x180019cc4: sub rax, r13
    rax = v7811;

    // 0x180019cd1: imul rcx, rdi
    rcx = t26;

    // 0x180019cdf: xor r15, rcx
    r15 = t27;

    // 0x180019ce7: mov rbp, rax
    rbp = v7886;

    // 0x180019cea: mov ecx, r15d
    rcx = t28;

    // 0x180019cfa: imul rcx, rdi
    rcx = t29;

    // 0x180019d08: xor rdx, rcx
    rdx = t30;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7940;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7947;

    // 0x180019d11: add rbp, rax
    rbp = v7886;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7884;

    // 0x180019d23: cmova rbp, rdx
    rbp = t31;

    // 0x180019d31: imul rax, rdi
    rax = t32;

    // 0x180019d44: xor rcx, r9
    rcx = t33;

    // 0x180019d47: xor rcx, rax
    rcx = t34;

    // 0x180019d54: imul rax, rdi
    rax = t35;

    // 0x180019d5f: sub r8, rax
    r8 = t36;

    // 0x180019d62: mov rdx, rbp
    rdx = v7993;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t37;
    *(uint8_t*)0x7fff001fee4e = t38;
    *(uint8_t*)0x7fff001fee4d = t39;
    *(uint8_t*)0x7fff001fee4c = t40;
    *(uint8_t*)0x7fff001fee4b = t41;
    *(uint8_t*)0x7fff001fee4a = t42;
    *(uint8_t*)0x7fff001fee49 = t43;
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
    *(uint8_t*)0x7fff001fee7f = t44;
    *(uint8_t*)0x7fff001fee7e = t45;
    *(uint8_t*)0x7fff001fee7d = t46;
    *(uint8_t*)0x7fff001fee7c = t47;
    *(uint8_t*)0x7fff001fee7b = t48;
    *(uint8_t*)0x7fff001fee7a = t49;
    *(uint8_t*)0x7fff001fee79 = t50;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t51;
    *(uint8_t*)0x7fff001fee26 = t52;
    *(uint8_t*)0x7fff001fee25 = t53;
    *(uint8_t*)0x7fff001fee24 = t54;
    *(uint8_t*)0x7fff001fee23 = t55;
    *(uint8_t*)0x7fff001fee22 = t56;
    *(uint8_t*)0x7fff001fee21 = t57;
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
    *(uint8_t*)0x7fff001feebf = t58;
    *(uint8_t*)0x7fff001feebe = t59;
    *(uint8_t*)0x7fff001feebd = t60;
    *(uint8_t*)0x7fff001feebc = t61;
    *(uint8_t*)0x7fff001feebb = t62;
    *(uint8_t*)0x7fff001feeba = t63;
    *(uint8_t*)0x7fff001feeb9 = t64;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t65;
    *(uint8_t*)0x7fff001feec6 = t66;
    *(uint8_t*)0x7fff001feec5 = t67;
    *(uint8_t*)0x7fff001feec4 = t68;
    *(uint8_t*)0x7fff001feec3 = t69;
    *(uint8_t*)0x7fff001feec2 = t70;
    *(uint8_t*)0x7fff001feec1 = t71;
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
    *(uint8_t*)0x7fff001feee7 = t72;
    *(uint8_t*)0x7fff001feee6 = t73;
    *(uint8_t*)0x7fff001feee5 = t74;
    *(uint8_t*)0x7fff001feee4 = t75;
    *(uint8_t*)0x7fff001feee3 = t76;
    *(uint8_t*)0x7fff001feee2 = t77;
    *(uint8_t*)0x7fff001feee1 = t78;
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
    *(uint8_t*)0x7fff001feeff = t79;
    *(uint8_t*)0x7fff001feefe = t80;
    *(uint8_t*)0x7fff001feefd = t81;
    *(uint8_t*)0x7fff001feefc = t82;
    *(uint8_t*)0x7fff001feefb = t83;
    *(uint8_t*)0x7fff001feefa = t84;
    *(uint8_t*)0x7fff001feef9 = t85;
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
    *(uint8_t*)0x7fff001fef0f = t86;
    *(uint8_t*)0x7fff001fef0e = t87;
    *(uint8_t*)0x7fff001fef0d = t88;
    *(uint8_t*)0x7fff001fef0c = t89;
    *(uint8_t*)0x7fff001fef0b = t90;
    *(uint8_t*)0x7fff001fef0a = t91;
    *(uint8_t*)0x7fff001fef09 = t92;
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
    *(uint8_t*)0x7fff001fef37 = t93;
    *(uint8_t*)0x7fff001fef36 = t94;
    *(uint8_t*)0x7fff001fef35 = t95;
    *(uint8_t*)0x7fff001fef34 = t96;
    *(uint8_t*)0x7fff001fef33 = t97;
    *(uint8_t*)0x7fff001fef32 = t98;
    *(uint8_t*)0x7fff001fef31 = t99;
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
    *(uint8_t*)0x7fff001fef67 = t100;
    *(uint8_t*)0x7fff001fef66 = t101;
    *(uint8_t*)0x7fff001fef65 = t102;
    *(uint8_t*)0x7fff001fef64 = t103;
    *(uint8_t*)0x7fff001fef63 = t104;
    *(uint8_t*)0x7fff001fef62 = t105;
    *(uint8_t*)0x7fff001fef61 = t106;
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
    *(uint8_t*)0x7fff001fef7f = t107;
    *(uint8_t*)0x7fff001fef7e = t108;
    *(uint8_t*)0x7fff001fef7d = t109;
    *(uint8_t*)0x7fff001fef7c = t110;
    *(uint8_t*)0x7fff001fef7b = t111;
    *(uint8_t*)0x7fff001fef7a = t112;
    *(uint8_t*)0x7fff001fef79 = t113;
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
    *(uint8_t*)0x7fff001fefbf = t114;
    *(uint8_t*)0x7fff001fefbe = t115;
    *(uint8_t*)0x7fff001fefbd = t116;
    *(uint8_t*)0x7fff001fefbc = t117;
    *(uint8_t*)0x7fff001fefbb = t118;
    *(uint8_t*)0x7fff001fefba = t119;
    *(uint8_t*)0x7fff001fefb9 = t120;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b5a8d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e76222: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e76233: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805ba1ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t114;
    *(uint8_t*)0x7fff001fee36 = t115;
    *(uint8_t*)0x7fff001fee35 = t116;
    *(uint8_t*)0x7fff001fee34 = t117;
    *(uint8_t*)0x7fff001fee33 = t118;
    *(uint8_t*)0x7fff001fee32 = t119;
    *(uint8_t*)0x7fff001fee31 = t120;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ba220: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1805ba22e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5fc3f710b26009f;

    // 0x1805ba240: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5fc3f710b2600a0;

    // 0x1805ba26d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x1805ba284: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t121;
    *(uint8_t*)0x7fff001fedae = t122;
    *(uint8_t*)0x7fff001fedad = t123;
    *(uint8_t*)0x7fff001fedac = t124;
    *(uint8_t*)0x7fff001fedab = t125;
    *(uint8_t*)0x7fff001fedaa = t126;
    *(uint8_t*)0x7fff001feda9 = t127;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1805ba2ab: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2950;

    // 0x1805ba2bf: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2973;

    // 0x1805ba2d0: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v2993;

    // 0x1805ba2df: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t128;
    *(uint8_t*)0x7fff001fed96 = t129;
    *(uint8_t*)0x7fff001fed95 = t130;
    *(uint8_t*)0x7fff001fed94 = t131;
    *(uint8_t*)0x7fff001fed93 = t132;
    *(uint8_t*)0x7fff001fed92 = t133;
    *(uint8_t*)0x7fff001fed91 = t134;
    *(uint64_t*)0x7fff001fed90 = v3014;

    // 0x1805ba2f4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd0b33a37535d57cd;

    // 0x1805ba2f7: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1805ba307: cmp r13, r9
    *(bytes<0>*)<sym> = 0xd0b33a37535d57ce;

    // 0x1805ba30d: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1805ba326: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x4f;
    *(uint8_t*)0x7fff001fed7e = 0x3b;
    *(uint8_t*)0x7fff001fed7d = 0x66;
    *(uint8_t*)0x7fff001fed7c = 0x29;
    *(uint8_t*)0x7fff001fed7b = 0x3a;
    *(uint8_t*)0x7fff001fed7a = 0x11;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3087;

    // 0x1805ba331: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t135;
    *(uint8_t*)0x7fff001fed0e = t136;
    *(uint8_t*)0x7fff001fed0d = t137;
    *(uint8_t*)0x7fff001fed0c = t138;
    *(uint8_t*)0x7fff001fed0b = t139;
    *(uint8_t*)0x7fff001fed0a = t140;
    *(uint8_t*)0x7fff001fed09 = t141;
    *(uint64_t*)0x7fff001fed08 = v3100;

    // 0x1805ba33c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3113;

    // 0x1805ba344: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t142;
    *(uint8_t*)0x7fff001fedce = t143;
    *(uint8_t*)0x7fff001fedcd = t144;
    *(uint8_t*)0x7fff001fedcc = t145;
    *(uint8_t*)0x7fff001fedcb = t146;
    *(uint8_t*)0x7fff001fedca = t147;
    *(uint8_t*)0x7fff001fedc9 = t148;
    *(uint64_t*)0x7fff001fedc8 = v3126;

    // 0x1805ba34f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t149;
    *(uint8_t*)0x7fff001fed06 = t150;
    *(uint8_t*)0x7fff001fed05 = t151;
    *(uint8_t*)0x7fff001fed04 = t152;
    *(uint8_t*)0x7fff001fed03 = t153;
    *(uint8_t*)0x7fff001fed02 = t154;
    *(uint8_t*)0x7fff001fed01 = t155;
    *(uint64_t*)0x7fff001fed00 = v3139;

    // 0x1805ba35d: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t156;
    *(uint8_t*)0x7fff001fecf6 = t157;
    *(uint8_t*)0x7fff001fecf5 = t158;
    *(uint8_t*)0x7fff001fecf4 = t159;
    *(uint8_t*)0x7fff001fecf3 = t160;
    *(uint8_t*)0x7fff001fecf2 = t161;
    *(uint8_t*)0x7fff001fecf1 = t162;
    *(uint64_t*)0x7fff001fecf0 = v3152;

    // 0x1805ba36b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t163;
    *(uint8_t*)0x7fff001feda6 = t164;
    *(uint8_t*)0x7fff001feda5 = t165;
    *(uint8_t*)0x7fff001feda4 = t166;
    *(uint8_t*)0x7fff001feda3 = t167;
    *(uint8_t*)0x7fff001feda2 = t168;
    *(uint8_t*)0x7fff001feda1 = t169;
    *(uint64_t*)0x7fff001feda0 = v3165;

    // 0x1805ba379: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t170;
    *(uint8_t*)0x7fff001fecfe = t171;
    *(uint8_t*)0x7fff001fecfd = t172;
    *(uint8_t*)0x7fff001fecfc = t173;
    *(uint8_t*)0x7fff001fecfb = t174;
    *(uint8_t*)0x7fff001fecfa = t175;
    *(uint8_t*)0x7fff001fecf9 = t176;
    *(uint64_t*)0x7fff001fecf8 = v3178;

    // 0x1805ba38e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t177;
    *(uint8_t*)0x7fff001fed86 = t178;
    *(uint8_t*)0x7fff001fed85 = t179;
    *(uint8_t*)0x7fff001fed84 = t180;
    *(uint8_t*)0x7fff001fed83 = t181;
    *(uint8_t*)0x7fff001fed82 = t182;
    *(uint8_t*)0x7fff001fed81 = t183;
    *(uint64_t*)0x7fff001fed80 = v3193;

    // 0x1805ba395: mov dword ptr [rdi + r11], eax
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint32_t*)0x7fff001ff050 = 0x0;

    // 0x1805ba3ca: cmp r13, r8
    *(bytes<0>*)<sym> = 0x8bec50db5f9136dd;

    // 0x1805ba3cd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1805ba3de: cmp r13, r8
    *(bytes<0>*)<sym> = 0x8bec50db5f9136de;

    // 0x1805ba420: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3352;

    // 0x1805ba496: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x1805ba4df: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3559;

    // 0x1805ba4ed: mov qword ptr [r8 + rdi], rdx
    *(uint64_t*)0x7fff001fecd0 = v3559;

    // 0x1805ba515: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1805ba543: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xf;
    *(uint8_t*)0x7fff001fecd6 = 0xfc;
    *(uint8_t*)0x7fff001fecd5 = 0xea;
    *(uint8_t*)0x7fff001fecd4 = 0x4f;
    *(uint8_t*)0x7fff001fecd3 = 0xad;
    *(uint8_t*)0x7fff001fecd2 = 0x45;
    *(uint8_t*)0x7fff001fecd1 = 0xd;
    *(uint64_t*)0x7fff001fecd0 = v3668;

    // 0x1805ba5c3: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3285;

    // 0x1805ba600: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3870;

    // 0x1805ba6e3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4143;

    // 0x1805ba737: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x561cb0187a925610;

    // 0x1805ba76c: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3897;

    // 0x1805ba772: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4317;

    // 0x1805ba815: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4505;

    // 0x1805ba836: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3907;

    // 0x1805ba868: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x38b1c7bd1a48fe45;

    // 0x1805ba899: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4668;

    // 0x1805ba988: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4952;

    // 0x1805ba9d7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x17861009639ad39c;

    // 0x1805baa0d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5108;

    // 0x1805baa1b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5139;

    // 0x1805baaea: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x6e;
    *(uint8_t*)0x7fff001fedee = 0xf6;
    *(uint8_t*)0x7fff001feded = 0x13;
    *(uint8_t*)0x7fff001fedec = 0xf9;
    *(uint8_t*)0x7fff001fedeb = 0x3e;
    *(uint8_t*)0x7fff001fedea = 0x32;
    *(uint8_t*)0x7fff001fede9 = 0xfa;
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x1805baaf4: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xbc;

    // 0x1805bab1b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5439;

    // 0x1805bab68: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xffe5edea973ed8c5;

    // 0x1805babcc: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x3a;
    *(uint8_t*)0x7fff001fed36 = 0x35;
    *(uint8_t*)0x7fff001fed35 = 0x5;
    *(uint8_t*)0x7fff001fed34 = 0xa5;
    *(uint8_t*)0x7fff001fed33 = 0x86;
    *(uint8_t*)0x7fff001fed32 = 0xe2;
    *(uint8_t*)0x7fff001fed31 = 0x1e;
    *(uint64_t*)0x7fff001fed30 = v5631;

    // 0x1805babf2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v5664;

    // 0x1805babf9: add qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x4a;
    *(uint8_t*)0x7fff001fedbe = 0x5b;
    *(uint8_t*)0x7fff001fedbd = 0x6c;
    *(uint8_t*)0x7fff001fedbc = 0xe5;
    *(uint8_t*)0x7fff001fedbb = 0x7;
    *(uint8_t*)0x7fff001fedba = 0x80;
    *(uint8_t*)0x7fff001fedb9 = 0xb4;
    *(uint64_t*)0x7fff001fedb8 = 0x4a5b6ce50780b4f7;

    // 0x1805bac00: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x16;
    *(uint8_t*)0x7fff001fed4e = 0x74;
    *(uint8_t*)0x7fff001fed4d = 0x98;
    *(uint8_t*)0x7fff001fed4c = 0x1f;
    *(uint8_t*)0x7fff001fed4b = 0x78;
    *(uint8_t*)0x7fff001fed4a = 0x1;
    *(uint8_t*)0x7fff001fed49 = 0x6d;
    *(uint64_t*)0x7fff001fed48 = v5708;

    // 0x1805bac3e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x81;
    *(uint8_t*)0x7fff001fee0e = 0xc;
    *(uint8_t*)0x7fff001fee0d = 0xbc;
    *(uint8_t*)0x7fff001fee0c = 0xc3;
    *(uint8_t*)0x7fff001fee0b = 0x3c;
    *(uint8_t*)0x7fff001fee0a = 0x2d;
    *(uint8_t*)0x7fff001fee09 = 0xf;
    *(uint64_t*)0x7fff001fee08 = v5799;

    // 0x1805bac5c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0x80;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0xe0;
    *(uint8_t*)0x7fff001fedf1 = 0xf;
    *(uint64_t*)0x7fff001fedf0 = v5834;

    // 0x1805bac67: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5855;

    // 0x1805bac99: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5909;

    // 0x1805bacd6: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5820;

    // 0x1805bacef: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6001;

    // 0x1805bad0e: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6040;

    // 0x1805bad19: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6055;

    // 0x1805bad3f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6088;

    // 0x1805bad5a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6121;

    // 0x1805bad6f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t184;
    *(uint8_t*)0x7fff001fedce = t185;
    *(uint8_t*)0x7fff001fedcd = t186;
    *(uint8_t*)0x7fff001fedcc = t187;
    *(uint8_t*)0x7fff001fedcb = t188;
    *(uint8_t*)0x7fff001fedca = t189;
    *(uint8_t*)0x7fff001fedc9 = t190;
    *(uint64_t*)0x7fff001fedc8 = v6149;

    // 0x1805bad88: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6192;

    // 0x1805bae37: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = 0x81;
    *(uint8_t*)0x7fff001fee46 = 0xc;
    *(uint8_t*)0x7fff001fee45 = 0xbc;
    *(uint8_t*)0x7fff001fee44 = 0xc3;
    *(uint8_t*)0x7fff001fee43 = 0x3c;
    *(uint8_t*)0x7fff001fee42 = 0x2d;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v6411;

    // 0x1805bae3a: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6403;

    // 0x1805bae4e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6457;

    // 0x1805bae72: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6227;

    // 0x1805bae80: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t191;
    *(uint8_t*)0x7fff001fee7e = t192;
    *(uint8_t*)0x7fff001fee7d = t193;
    *(uint8_t*)0x7fff001fee7c = t194;
    *(uint8_t*)0x7fff001fee7b = t195;
    *(uint8_t*)0x7fff001fee7a = t196;
    *(uint8_t*)0x7fff001fee79 = t197;
    *(uint64_t*)0x7fff001fee78 = v6536;

    // 0x1805baed5: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6681;

    // 0x1805bafa4: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v6923;

    // 0x1805bafc3: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t198;
    *(uint8_t*)0x7fff001fef0e = t199;
    *(uint8_t*)0x7fff001fef0d = t200;
    *(uint8_t*)0x7fff001fef0c = t201;
    *(uint8_t*)0x7fff001fef0b = t202;
    *(uint8_t*)0x7fff001fef0a = t203;
    *(uint8_t*)0x7fff001fef09 = t204;
    *(uint64_t*)0x7fff001fef08 = v6960;

    // 0x1805bb07d: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t205;
    *(uint8_t*)0x7fff001fef36 = t206;
    *(uint8_t*)0x7fff001fef35 = t207;
    *(uint8_t*)0x7fff001fef34 = t208;
    *(uint8_t*)0x7fff001fef33 = t209;
    *(uint8_t*)0x7fff001fef32 = t210;
    *(uint8_t*)0x7fff001fef31 = t211;
    *(uint64_t*)0x7fff001fef30 = v7176;

    // 0x1805bb0a2: mov qword ptr [r15 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7220;

    // 0x1805bb0df: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7299;

    // 0x1805bb139: mov qword ptr [r15 + 0x178], r11
    *(uint8_t*)0x7fff001fefbf = t212;
    *(uint8_t*)0x7fff001fefbe = t213;
    *(uint8_t*)0x7fff001fefbd = t214;
    *(uint8_t*)0x7fff001fefbc = t215;
    *(uint8_t*)0x7fff001fefbb = t216;
    *(uint8_t*)0x7fff001fefba = t217;
    *(uint8_t*)0x7fff001fefb9 = t218;
    *(uint64_t*)0x7fff001fefb8 = v7404;

    // 0x1805bb168: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7461;

    // 0x180393aac: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x180393ab1;

    // 0x180393ab9: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x180393abe;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t219;
    *(uint8_t*)0x7fff001feff6 = t220;
    *(uint8_t*)0x7fff001feff5 = t221;
    *(uint8_t*)0x7fff001feff4 = t222;
    *(uint8_t*)0x7fff001feff3 = t223;
    *(uint8_t*)0x7fff001feff2 = t224;
    *(uint8_t*)0x7fff001feff1 = t225;
    *(uint64_t*)0x7fff001feff0 = v7600;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t226;
    *(uint8_t*)0x7fff001fefee = t227;
    *(uint8_t*)0x7fff001fefed = t228;
    *(uint8_t*)0x7fff001fefec = t229;
    *(uint8_t*)0x7fff001fefeb = t230;
    *(uint8_t*)0x7fff001fefea = t231;
    *(uint8_t*)0x7fff001fefe9 = t232;
    *(uint64_t*)0x7fff001fefe8 = v7604;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t233;
    *(uint8_t*)0x7fff001fefe6 = t234;
    *(uint8_t*)0x7fff001fefe5 = t235;
    *(uint8_t*)0x7fff001fefe4 = t236;
    *(uint8_t*)0x7fff001fefe3 = t237;
    *(uint8_t*)0x7fff001fefe2 = t238;
    *(uint8_t*)0x7fff001fefe1 = t239;
    *(uint64_t*)0x7fff001fefe0 = v7624;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7614;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7620;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7578;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t240;
    *(uint8_t*)0x7fff001fefc6 = t241;
    *(uint8_t*)0x7fff001fefc5 = t242;
    *(uint8_t*)0x7fff001fefc4 = t243;
    *(uint8_t*)0x7fff001fefc3 = t244;
    *(uint8_t*)0x7fff001fefc2 = t245;
    *(uint8_t*)0x7fff001fefc1 = t246;
    *(uint64_t*)0x7fff001fefc0 = v7634;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t247;
    *(uint8_t*)0x7fff001fefbe = t248;
    *(uint8_t*)0x7fff001fefbd = t249;
    *(uint8_t*)0x7fff001fefbc = t250;
    *(uint8_t*)0x7fff001fefbb = t251;
    *(uint8_t*)0x7fff001fefba = t252;
    *(uint8_t*)0x7fff001fefb9 = t253;
    *(uint64_t*)0x7fff001fefb8 = v7612;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7766;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7766;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t254;
    *(uint8_t*)0x7fff001fefb6 = t255;
    *(uint8_t*)0x7fff001fefb5 = t256;
    *(uint8_t*)0x7fff001fefb4 = t257;
    *(uint8_t*)0x7fff001fefb3 = t258;
    *(uint8_t*)0x7fff001fefb2 = t259;
    *(uint8_t*)0x7fff001fefb1 = t260;
    *(uint64_t*)0x7fff001fefb0 = v7760;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7865;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v7762;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t261;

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
    *(uint64_t*)0x7fff001fefa8 = v7884;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t262;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t263;
    *(uint8_t*)0x7fff001fefa6 = t264;
    *(uint8_t*)0x7fff001fefa5 = t265;
    *(uint8_t*)0x7fff001fefa4 = t266;
    *(uint8_t*)0x7fff001fefa3 = t267;
    *(uint8_t*)0x7fff001fefa2 = t268;
    *(uint8_t*)0x7fff001fefa1 = t269;
    *(uint64_t*)0x7fff001fefa0 = v7606;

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
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;
```
