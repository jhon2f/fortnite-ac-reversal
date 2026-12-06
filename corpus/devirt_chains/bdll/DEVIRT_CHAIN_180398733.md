# Devirtualized pseudocode — chain bdll_180398733

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180398733` |
| seed | `0xd4da2e0228e315e2` |
| insns_emulated | `3607` |
| expected_insns | `1192` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4d8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1169 |
| raw mem_writes | 5842 |
| stmts after lifting | 2489 |
| constant-only writes before fold | 1661 |
| constant-only writes after fold  | 1661 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 997 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd4da
```

## CSE common sub-expressions

```
    t1 = (v3889 + v3773)
    t2 = (v3896 - v3880)
    t3 = (v3912 + v3904)
    t4 = (v3922 + v3880)
    t5 = -(v3926)
    t6 = (v3954 + v3948)
    t7 = (v3976 - v3926)
    t8 = (v3926 + v3972)
    t9 = (v3978 - v3972)
   t10 = (v4604 - v4392)
   t11 = (v4606 + v4595)
   t12 = (v4614 - v4624)
   t13 = (v4636 + v4628)
   t14 = zext<?>(v4657)
   t15 = zext<?>(v4666)
   t16 = (v4821 + v4602)
   t17 = (v4828 - v4812)
   t18 = (v4844 + v4836)
   t19 = (v4856 + v4812)
   t20 = (v4968 - v4860)
   t21 = (v4995 + v4991)
   t22 = (v5017 - v4860)
   t23 = (v4860 + v5013)
   t24 = (v5019 - v5013)
   t25 = (v5296 + v3773)
   t26 = (v5456 + v5341)
   t27 = (v5472 - v5464)
   t28 = (v5435 + v5474)
   t29 = (v5482 + v5452)
   t30 = (v5474 + v4569)
   t31 = (v5504 - v5500)
   t32 = (v5500 + v5464)
   t33 = (v5549 - v5569)
   t34 = (v5581 + v5573)
   t35 = (v5599 + v5591)
   t36 = (v7653 + v3773)
   t37 = (v7677 - v7660)
   t38 = (v7679 + v7687)
   t39 = (v7737 - v7660)
   t40 = (v7747 + v7687)
   t41 = (v7763 - v7788)
   t42 = (v7771 + v7788)
   t43 = (v7808 + v7800)
   t44 = (v7841 - v7839)
   t45 = (v7855 * v7839)
   t46 = (v7857 - v7851)
   t47 = (v7873 + v7839)
   t48 = -(v7873)
   t49 = (v7891 - v7839)
   t50 = (v7903 + v7893)
   t51 = (v7881 + v7919)
   t52 = (v7883 - v7919)
   t53 = concat(extract<63:8>(v7831), 0x1)
   t54 = concat(extract<63:8>(v7831), 0x0)
   t55 = (v8850 * v8848)
   t56 = (v8856 >> 0x20)
   t57 = (v8865 >> 0x3c)
   t58 = (v8858 >> (zext<64>(extract<7:0>(v8867)) & 0x3f))
   t59 = (v8874 ^ v8852)
   t60 = (v8881 * v8848)
   t61 = (v8888 ^ v8846)
   t62 = (v8899 * v8892)
   t63 = -(v8901)
   t64 = (v8917 * v8892)
   t65 = -(v8919)
   t66 = (v8935 * v8892)
   t67 = -(v8937)
   t68 = (v8953 * v8892)
   t69 = -(v8955)
   t70 = (v8971 * v8892)
   t71 = (v8977 ^ v8846)
   t72 = (v8979 ^ v8973)
   t73 = (v8993 * v8892)
   t74 = (v8999 - v8995)
   t75 = extract<63:56>(v2059)
   t76 = extract<55:48>(v2059)
   t77 = extract<47:40>(v2059)
   t78 = extract<39:32>(v2059)
   t79 = extract<31:24>(v2059)
   t80 = extract<23:16>(v2059)
   t81 = extract<15:8>(v2059)
   t82 = extract<63:56>(v2050)
   t83 = extract<55:48>(v2050)
   t84 = extract<47:40>(v2050)
   t85 = extract<39:32>(v2050)
   t86 = extract<31:24>(v2050)
   t87 = extract<23:16>(v2050)
   t88 = extract<15:8>(v2050)
   t89 = extract<63:56>(v2056)
   t90 = extract<55:48>(v2056)
   t91 = extract<47:40>(v2056)
   t92 = extract<39:32>(v2056)
   t93 = extract<31:24>(v2056)
   t94 = extract<23:16>(v2056)
   t95 = extract<15:8>(v2056)
   t96 = extract<63:56>(v2048)
   t97 = extract<55:48>(v2048)
   t98 = extract<47:40>(v2048)
   t99 = extract<39:32>(v2048)
  t100 = extract<31:24>(v2048)
  t101 = extract<23:16>(v2048)
  t102 = extract<15:8>(v2048)
  t103 = extract<63:56>(v2049)
  t104 = extract<55:48>(v2049)
  t105 = extract<47:40>(v2049)
  t106 = extract<39:32>(v2049)
  t107 = extract<31:24>(v2049)
  t108 = extract<23:16>(v2049)
  t109 = extract<15:8>(v2049)
  t110 = extract<63:56>(v2055)
  t111 = extract<55:48>(v2055)
  t112 = extract<47:40>(v2055)
  t113 = extract<39:32>(v2055)
  t114 = extract<31:24>(v2055)
  t115 = extract<23:16>(v2055)
  t116 = extract<15:8>(v2055)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2051)
  t125 = extract<55:48>(v2051)
  t126 = extract<47:40>(v2051)
  t127 = extract<39:32>(v2051)
  t128 = extract<31:24>(v2051)
  t129 = extract<23:16>(v2051)
  t130 = extract<15:8>(v2051)
  t131 = extract<63:56>(v2247)
  t132 = extract<55:48>(v2247)
  t133 = extract<47:40>(v2247)
  t134 = extract<39:32>(v2247)
  t135 = extract<31:24>(v2247)
  t136 = extract<23:16>(v2247)
  t137 = extract<15:8>(v2247)
  t138 = extract<63:56>(v2058)
  t139 = extract<55:48>(v2058)
  t140 = extract<47:40>(v2058)
  t141 = extract<39:32>(v2058)
  t142 = extract<31:24>(v2058)
  t143 = extract<23:16>(v2058)
  t144 = extract<15:8>(v2058)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2057)
  t153 = extract<55:48>(v2057)
  t154 = extract<47:40>(v2057)
  t155 = extract<39:32>(v2057)
  t156 = extract<31:24>(v2057)
  t157 = extract<23:16>(v2057)
  t158 = extract<15:8>(v2057)
  t159 = extract<63:56>(v3708)
  t160 = extract<55:48>(v3708)
  t161 = extract<47:40>(v3708)
  t162 = extract<39:32>(v3708)
  t163 = extract<31:24>(v3708)
  t164 = extract<23:16>(v3708)
  t165 = extract<15:8>(v3708)
  t166 = extract<63:56>(v3734)
  t167 = extract<55:48>(v3734)
  t168 = extract<47:40>(v3734)
  t169 = extract<39:32>(v3734)
  t170 = extract<31:24>(v3734)
  t171 = extract<23:16>(v3734)
  t172 = extract<15:8>(v3734)
  t173 = extract<63:56>(v3747)
  t174 = extract<55:48>(v3747)
  t175 = extract<47:40>(v3747)
  t176 = extract<39:32>(v3747)
  t177 = extract<31:24>(v3747)
  t178 = extract<23:16>(v3747)
  t179 = extract<15:8>(v3747)
  t180 = extract<63:56>(v3760)
  t181 = extract<55:48>(v3760)
  t182 = extract<47:40>(v3760)
  t183 = extract<39:32>(v3760)
  t184 = extract<31:24>(v3760)
  t185 = extract<23:16>(v3760)
  t186 = extract<15:8>(v3760)
  t187 = extract<63:56>(v3773)
  t188 = extract<55:48>(v3773)
  t189 = extract<47:40>(v3773)
  t190 = extract<39:32>(v3773)
  t191 = extract<31:24>(v3773)
  t192 = extract<23:16>(v3773)
  t193 = extract<15:8>(v3773)
  t194 = extract<63:56>(v3786)
  t195 = extract<55:48>(v3786)
  t196 = extract<47:40>(v3786)
  t197 = extract<39:32>(v3786)
  t198 = extract<31:24>(v3786)
  t199 = extract<23:16>(v3786)
  t200 = extract<15:8>(v3786)
  t201 = extract<63:56>(v3519)
  t202 = extract<55:48>(v3519)
  t203 = extract<47:40>(v3519)
  t204 = extract<39:32>(v3519)
  t205 = extract<31:24>(v3519)
  t206 = extract<23:16>(v3519)
  t207 = extract<15:8>(v3519)
  t208 = (extract<31:0>(v4655) - 0xe5881527)
  t209 = (v4657 + 0xe5881527)
  t210 = extract<15:8>(v5285)
  t211 = extract<7:0>(v5285)
  t212 = extract<15:0>(v5285)
  t213 = extract<63:56>(v5603)
  t214 = extract<55:48>(v5603)
  t215 = extract<47:40>(v5603)
  t216 = extract<39:32>(v5603)
  t217 = extract<31:24>(v5603)
  t218 = extract<23:16>(v5603)
  t219 = extract<15:8>(v5603)
  t220 = extract<63:56>(v7415)
  t221 = extract<55:48>(v7415)
  t222 = extract<47:40>(v7415)
  t223 = extract<39:32>(v7415)
  t224 = extract<31:24>(v7415)
  t225 = extract<23:16>(v7415)
  t226 = extract<15:8>(v7415)
  t227 = extract<63:56>(v7831)
  t228 = extract<55:48>(v7831)
  t229 = extract<47:40>(v7831)
  t230 = extract<39:32>(v7831)
  t231 = extract<31:24>(v7831)
  t232 = extract<23:16>(v7831)
  t233 = extract<15:8>(v7831)
  t234 = extract<63:56>(v7943)
  t235 = extract<55:48>(v7943)
  t236 = extract<47:40>(v7943)
  t237 = extract<39:32>(v7943)
  t238 = extract<31:24>(v7943)
  t239 = extract<23:16>(v7943)
  t240 = extract<15:8>(v7943)
  t241 = extract<63:56>(v8708)
  t242 = extract<55:48>(v8708)
  t243 = extract<47:40>(v8708)
  t244 = extract<39:32>(v8708)
  t245 = extract<31:24>(v8708)
  t246 = extract<23:16>(v8708)
  t247 = extract<15:8>(v8708)
  t248 = extract<63:56>(v8712)
  t249 = extract<55:48>(v8712)
  t250 = extract<47:40>(v8712)
  t251 = extract<39:32>(v8712)
  t252 = extract<31:24>(v8712)
  t253 = extract<23:16>(v8712)
  t254 = extract<15:8>(v8712)
  t255 = extract<63:56>(v8728)
  t256 = extract<55:48>(v8728)
  t257 = extract<47:40>(v8728)
  t258 = extract<39:32>(v8728)
  t259 = extract<31:24>(v8728)
  t260 = extract<23:16>(v8728)
  t261 = extract<15:8>(v8728)
  t262 = extract<63:56>(v8686)
  t263 = extract<55:48>(v8686)
  t264 = extract<47:40>(v8686)
  t265 = extract<39:32>(v8686)
  t266 = extract<31:24>(v8686)
  t267 = extract<23:16>(v8686)
  t268 = extract<15:8>(v8686)
  t269 = extract<63:56>(v8720)
  t270 = extract<55:48>(v8720)
  t271 = extract<47:40>(v8720)
  t272 = extract<39:32>(v8720)
  t273 = extract<31:24>(v8720)
  t274 = extract<23:16>(v8720)
  t275 = extract<15:8>(v8720)
  t276 = extract<7:0>(v8995)
  t277 = (0x2 * extract<7:0>(v8995))
  t278 = (0x3 * extract<7:0>(v8995))
  t279 = (0x4 * extract<7:0>(v8995))
  t280 = (0x5 * extract<7:0>(v8995))
  t281 = (0x6 * extract<7:0>(v8995))
  t282 = (0x7 * extract<7:0>(v8995))
  t283 = (0x8 * extract<7:0>(v8995))
  t284 = (0x9 * extract<7:0>(v8995))
  t285 = (0xa * extract<7:0>(v8995))
  t286 = (0xb * extract<7:0>(v8995))
  t287 = (0xc * extract<7:0>(v8995))
  t288 = (0xd * extract<7:0>(v8995))
  t289 = (0xe * extract<7:0>(v8995))
  t290 = (0xf * extract<7:0>(v8995))
  t291 = (0x10 * extract<7:0>(v8995))
  t292 = (0x11 * extract<7:0>(v8995))
  t293 = (0x12 * extract<7:0>(v8995))
  t294 = (0x13 * extract<7:0>(v8995))
  t295 = (0x14 * extract<7:0>(v8995))
  t296 = (0x15 * extract<7:0>(v8995))
  t297 = (0x16 * extract<7:0>(v8995))
  t298 = (0x17 * extract<7:0>(v8995))
  t299 = (0x18 * extract<7:0>(v8995))
  t300 = (0x19 * extract<7:0>(v8995))
  t301 = (0x1a * extract<7:0>(v8995))
  t302 = (0x1b * extract<7:0>(v8995))
  t303 = (0x1c * extract<7:0>(v8995))
  t304 = (0x1d * extract<7:0>(v8995))
  t305 = (0x1e * extract<7:0>(v8995))
  t306 = (0x1f * extract<7:0>(v8995))
  t307 = (0x20 * extract<7:0>(v8995))
  t308 = (0x21 * extract<7:0>(v8995))
  t309 = (0x22 * extract<7:0>(v8995))
  t310 = (0x23 * extract<7:0>(v8995))
  t311 = (0x24 * extract<7:0>(v8995))
  t312 = (0x25 * extract<7:0>(v8995))
  t313 = (0x26 * extract<7:0>(v8995))
  t314 = (0x27 * extract<7:0>(v8995))
  t315 = (0x28 * extract<7:0>(v8995))
  t316 = (0x29 * extract<7:0>(v8995))
  t317 = (0x2a * extract<7:0>(v8995))
  t318 = (0x2b * extract<7:0>(v8995))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810f2cd7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d8a1ed: mov rbp, rsp
    rbp = v2770;

    // 0x180d8a1f7: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180d8a1ff: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180d8a20e: sub r14, r11
    r14 = v2796;

    // 0x180d8a238: imul rax, r14
    rax = v2798;

    // 0x180d8a23c: mov rsi, rax
    rsi = v2850;

    // 0x180d8a280: mov rax, r11
    rax = v2792;

    // 0x180d8a297: mov r8, rdx
    r8 = v2972;

    // 0x180d8a29e: or r10, r8
    r10 = v2928;

    // 0x180d8a2a1: mov rax, r11
    rax = v2792;

    // 0x180d8a2d0: or r10, r8
    r10 = v3050;

    // 0x180d8a2dd: mov r15, r11
    r15 = v2792;

    // 0x180d8a2e0: xor r15, r8
    r15 = v3064;

    // 0x180d8a2e7: mov rdx, r15
    rdx = v3075;

    // 0x180d8a2f6: mov rbx, r15
    rbx = v3075;

    // 0x180d8a317: mov r13, r11
    r13 = v2792;

    // 0x180d8a31a: xor r13, r12
    r13 = v3141;

    // 0x180d8a321: mov rdx, r13
    rdx = v3152;

    // 0x180d8a328: mov r15, r13
    r15 = v3152;

    // 0x180d8a332: shr r15, cl
    r15 = v3169;

    // 0x180d8a34d: mov r12, r11
    r12 = v2792;

    // 0x180d8a350: xor r12, r8
    r12 = v3207;

    // 0x180d8a357: mov rdx, r12
    rdx = v3218;

    // 0x180d8a35e: mov r13, r12
    r13 = v3218;

    // 0x180d8a393: lea r8, [rsi + r11]
    r8 = v2854;

    // 0x180d8a397: mov r15, r10
    r15 = v3057;

    // 0x180d8a3a0: or rdx, rcx
    rdx = v3257;

    // 0x180d8a3b1: mov rax, r11
    rax = v2792;

    // 0x180d8a3b4: xor rax, r13
    rax = v3319;

    // 0x180d8a3bb: mov rsi, rax
    rsi = v3330;

    // 0x180d8a3c2: mov rdx, rax
    rdx = v3330;

    // 0x180d8a3ff: imul rax, rcx
    rax = v3415;

    // 0x180d8a406: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2909;

    // 0x180d8a40a: imul rax, rdx
    rax = v3427;

    // 0x180d8a41d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2794;

    // 0x180d8a43a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2673;

    // 0x180d8a441: mov r12, qword ptr [rdi + 0x178]
    r12 = v2057;

    // 0x180d8a448: mov r10, r11
    r10 = v2792;

    // 0x180d8a44b: sub r12, r11
    r12 = v3503;

    // 0x180d8a44e: imul r12, rdx
    r12 = v3507;

    // 0x180d8a452: add r12, r11
    r12 = v3515;

    // 0x180d8a4a6: or r9, rax
    r9 = v3573;

    // 0x180d8a4ab: mov rax, r10
    rax = v3505;

    // 0x180d8a4bc: mov rsi, qword ptr [rdi]
    rsi = v2710;

    // 0x180d8a4c6: mov rsi, qword ptr [rdi + 8]
    rsi = v2059;

    // 0x180d8a4d1: mov r11, qword ptr [rdi + 0x50]
    r11 = v2234;

    // 0x180d8a4dc: mov rsi, qword ptr [rdi + 0x78]
    rsi = v2048;

    // 0x180d8a4e7: mov rsi, qword ptr [rdi + 0x80]
    rsi = v2049;

    // 0x180d8a4f5: mov rcx, qword ptr [rdi + 0xa0]
    rcx = v2055;

    // 0x180d8a500: mov rcx, qword ptr [rdi + 0xb8]
    rcx = v2054;

    // 0x180d8a50b: mov r13, qword ptr [rdi + 0x120]
    r13 = v2058;

    // 0x180d8a569: or r9, rax
    r9 = v3873;

    // 0x180d8a579: add r8, rcx
    r8 = t1;

    // 0x180d8a57c: sub r8, r9
    r8 = t2;

    // 0x180d8a589: add rax, r8
    rax = t3;

    // 0x180d8a58c: imul rax, qword ptr [rbp - 0x40]
    rax = v3914;

    // 0x180d8a591: add rax, r9
    rax = t4;

    // 0x180d8a59b: mov rdx, r10
    rdx = v3505;

    // 0x180d8a59e: sub r8, r10
    r8 = v3934;

    // 0x180d8a5a1: mov r10, qword ptr [rbp - 0x28]
    r10 = v3395;

    // 0x180d8a5a5: imul r8, r10
    r8 = v3938;

    // 0x180d8a5a9: mov r9, rdx
    r9 = v3936;

    // 0x180d8a5ac: sub r9, rax
    r9 = t5;

    // 0x180d8a5af: add r9, r8
    r9 = t6;

    // 0x180d8a5b2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2909;

    // 0x180d8a5b6: imul r9, rsi
    r9 = v3962;

    // 0x180d8a5c1: sub r8, rax
    r8 = t7;

    // 0x180d8a5c4: add rax, r9
    rax = t8;

    // 0x180d8a5c7: sub r8, r9
    r8 = t9;

    // 0x180d8a5d7: mov rcx, rbx
    rcx = v3458;

    // 0x180d8a5da: sub r11, rdx
    r11 = v3721;

    // 0x180d8a5f1: mov r13, qword ptr [rbp - 0x68]
    r13 = v3468;

    // 0x180d8a5f9: imul r11, rsi
    r11 = v4042;

    // 0x180d8a5fd: add r11, rdx
    r11 = v4056;

    // 0x180d8a61d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2937;

    // 0x180d8a625: mov r14, r11
    r14 = v4111;

    // 0x180d8a62c: or r8, r14
    r8 = v4085;

    // 0x180d8a640: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2992;

    // 0x180d8a658: or r8, r14
    r8 = v4171;

    // 0x180d8a662: mov r9, r12
    r9 = v4185;

    // 0x180d8a668: imul r9, r10
    r9 = v4189;

    // 0x180d8a683: mov r15, r13
    r15 = v4050;

    // 0x180d8a68e: mov r13, r9
    r13 = v4238;

    // 0x180d8a6c0: mov r14, r11
    r14 = v4306;

    // 0x180d8a6c7: or r8, r14
    r8 = v4282;

    // 0x180d8a6e5: or r8, r14
    r8 = v4362;

    // 0x180d8a6e8: mov r9, r12
    r9 = v4185;

    // 0x180d8a6ee: imul r9, r10
    r9 = v4378;

    // 0x180d8a6f2: mov r12, r10
    r12 = v3946;

    // 0x180d8a6fc: mov r11, r10
    r11 = v4392;

    // 0x180d8a721: mov r13, rdx
    r13 = v3936;

    // 0x180d8a746: mov r14, r11
    r14 = v4489;

    // 0x180d8a74d: or r9, r14
    r9 = v4465;

    // 0x180d8a76b: or r9, r14
    r9 = v4545;

    // 0x180d8a778: mov rbx, r10
    rbx = v4392;

    // 0x180d8a77e: imul r8, r12
    r8 = v4561;

    // 0x180d8a78f: mov rsi, rcx
    rsi = v4011;

    // 0x180d8a795: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3773;

    // 0x180d8a799: mov r11, rcx
    r11 = v4602;

    // 0x180d8a79c: sub r11, r10
    r11 = t10;

    // 0x180d8a79f: add r11, r9
    r11 = t11;

    // 0x180d8a7a2: mov r12, qword ptr [rbp - 0x10]
    r12 = v2909;

    // 0x180d8a7a6: imul r8, r12
    r8 = v4583;

    // 0x180d8a7aa: sub r11, r8
    r11 = t12;

    // 0x180d8a7b7: add r9, r11
    r9 = t13;

    // 0x180d8a7c4: mov r14, qword ptr [rbp - 0x18]
    r14 = v3760;

    // 0x180d8a7c8: sub r14d, r11d
    r14 = t14;

    // 0x180d8a7cb: add r14d, 0xe5881527
    r14 = t15;

    // 0x180d8a7d2: mov rdx, r15
    rdx = v4236;

    // 0x180d8a804: mov r15, qword ptr [rbp - 0x70]
    r15 = v3580;

    // 0x180d8a816: or r9, r8
    r9 = v4722;

    // 0x180d8a820: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3661;

    // 0x180d8a841: or r9, r8
    r9 = v4805;

    // 0x180d8a851: add r11, rcx
    r11 = t16;

    // 0x180d8a854: sub r11, r9
    r11 = t17;

    // 0x180d8a861: add r8, r11
    r8 = t18;

    // 0x180d8a864: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2837;

    // 0x180d8a868: imul r8, rdi
    r8 = v4846;

    // 0x180d8a86c: add r8, r9
    r8 = t19;

    // 0x180d8a882: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2937;

    // 0x180d8a88a: mov r14, r11
    r14 = v4896;

    // 0x180d8a891: or r10, r14
    r10 = v4870;

    // 0x180d8a8ba: or r10, r14
    r10 = v4954;

    // 0x180d8a8bd: mov r11, r10
    r11 = v4961;

    // 0x180d8a8d1: imul r9, qword ptr [rbp - 0x28]
    r9 = v4983;

    // 0x180d8a8d6: sub r11, r8
    r11 = t20;

    // 0x180d8a8d9: add r11, r9
    r11 = t21;

    // 0x180d8a8dc: mov rdx, r12
    rdx = v4622;

    // 0x180d8a8df: imul r11, r12
    r11 = v5003;

    // 0x180d8a8e3: mov r9, rbx
    r9 = v4569;

    // 0x180d8a8e6: sub r9, r8
    r9 = t22;

    // 0x180d8a8e9: add r8, r11
    r8 = t23;

    // 0x180d8a8ec: sub r9, r11
    r9 = t24;

    // 0x180d8a91e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3936;

    // 0x180d8a925: sub r11, rcx
    r11 = v5073;

    // 0x180d8a928: imul r11, rdi
    r11 = v5094;

    // 0x180d8a94d: add r11, rcx
    r11 = v5102;

    // 0x180d8a950: mov r14, rcx
    r14 = v5092;

    // 0x180d8a953: imul r12, rdx
    r12 = v5133;

    // 0x180d8a95a: mov r10, qword ptr [rbp - 0x68]
    r10 = v3468;

    // 0x180d8a970: mov rdx, r15
    rdx = v4739;

    // 0x180d8a97c: or rax, rdx
    rax = v5182;

    // 0x180d8a982: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3661;

    // 0x180d8a99e: or rax, rcx
    rax = v5248;

    // 0x180d8a9a1: mov rcx, rbx
    rcx = v4569;

    // 0x180d8a9a7: imul rcx, rdi
    rcx = v5273;

    // 0x180d8a9ab: mov r11, qword ptr [rbp - 0x18]
    r11 = v3760;

    // 0x180d8a9be: mov r12, rsi
    r12 = v4593;

    // 0x180d8a9ed: imul rcx, rdi
    rcx = v5322;

    // 0x180d8a9fc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2937;

    // 0x180d8aa03: mov r9, rdx
    r9 = v5364;

    // 0x180d8aa0a: or r15, r9
    r15 = v5334;

    // 0x180d8aa32: or r15, r9
    r15 = v5421;

    // 0x180d8aa3f: imul rdx, qword ptr [rbp - 0x28]
    rdx = v5444;

    // 0x180d8aa44: add rax, qword ptr [rbp - 0x48]
    rax = t25;

    // 0x180d8aa48: add rax, rcx
    rax = t26;

    // 0x180d8aa55: sub rcx, rax
    rcx = t27;

    // 0x180d8aa58: add r15, rcx
    r15 = t28;

    // 0x180d8aa5b: add r15, rdx
    r15 = t29;

    // 0x180d8aa5e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2909;

    // 0x180d8aa62: imul r15, r9
    r15 = v5490;

    // 0x180d8aa66: add rcx, rbx
    rcx = t30;

    // 0x180d8aa69: sub rcx, r15
    rcx = t31;

    // 0x180d8aa6c: add r15, rax
    r15 = t32;

    // 0x180d8aa73: add r15, rcx
    r15 = v5520;

    // 0x180d8aa87: mov r13, r14
    r13 = v5149;

    // 0x180d8aa8a: mov rdx, r11
    rdx = v5285;

    // 0x180d8aa8d: sub rdx, r14
    rdx = v5559;

    // 0x180d8aa90: imul rdx, rdi
    rdx = v5561;

    // 0x180d8aa94: sub rax, rdx
    rax = t33;

    // 0x180d8aaa1: add rcx, rax
    rcx = t34;

    // 0x180d8aaa4: add rdx, r14
    rdx = v5569;

    // 0x180d8aaa7: imul rcx, r9
    rcx = v5583;

    // 0x180d8aaab: add rcx, rdx
    rcx = t35;

    // 0x180d8aab2: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3536;

    // 0x180d8aace: add rax, rcx
    rax = v5622;

    // 0x180d8aadf: mov r9, r14
    r9 = v5149;

    // 0x180d8aae2: xor r9, rax
    r9 = v5665;

    // 0x180d8aae9: mov rsi, r9
    rsi = v5676;

    // 0x180d8aaf9: mov r8, r9
    r8 = v5676;

    // 0x180d8ab17: mov r9, r14
    r9 = v5149;

    // 0x180d8ab1a: xor r9, rax
    r9 = v5737;

    // 0x180d8ab21: mov rsi, r9
    rsi = v5748;

    // 0x180d8ab28: mov r10, r9
    r10 = v5748;

    // 0x180d8ab38: mov rbx, r10
    rbx = v5781;

    // 0x180d8ab45: mov r11, r14
    r11 = v5149;

    // 0x180d8ab48: xor r11, r10
    r11 = v5790;

    // 0x180d8ab4f: mov rsi, r11
    rsi = v5801;

    // 0x180d8ab56: mov r9, r11
    r9 = v5801;

    // 0x180d8ab67: xor r9, r11
    r9 = v5801;

    // 0x180d8ab7b: mov r10, r14
    r10 = v5149;

    // 0x180d8ab7e: xor r10, rax
    r10 = v5856;

    // 0x180d8ab85: mov rsi, r10
    rsi = v5867;

    // 0x180d8ab8c: mov r11, r10
    r11 = v5867;

    // 0x180d8abe3: mov r10, r14
    r10 = v5149;

    // 0x180d8abe6: xor r10, r9
    r10 = v5980;

    // 0x180d8abed: mov rsi, r10
    rsi = v5991;

    // 0x180d8abf4: mov r11, r10
    r11 = v5991;

    // 0x180d8ac1d: mov r11, rdx
    r11 = v6059;

    // 0x180d8ac2a: mov r9, r14
    r9 = v5149;

    // 0x180d8ac2d: xor r9, r8
    r9 = v6063;

    // 0x180d8ac34: mov rsi, r9
    rsi = v6074;

    // 0x180d8ac44: mov r10, r9
    r10 = v6074;

    // 0x180d8ac54: mov r14, r11
    r14 = v6124;

    // 0x180d8ac6c: mov r9, r13
    r9 = v5557;

    // 0x180d8ac6f: xor r9, r8
    r9 = v6155;

    // 0x180d8ac76: mov rsi, r9
    rsi = v6166;

    // 0x180d8ac7d: mov r11, r9
    r11 = v6166;

    // 0x180d8acab: mov r11, r13
    r11 = v5557;

    // 0x180d8acae: xor r11, r8
    r11 = v6226;

    // 0x180d8acb5: mov rsi, r11
    rsi = v6237;

    // 0x180d8acbc: mov rbx, r11
    rbx = v6237;

    // 0x180d8acc6: shr rbx, cl
    rbx = v6254;

    // 0x180d8acf7: sub r8, rax
    r8 = v6321;

    // 0x180d8acfa: imul r8, rsi
    r8 = v6323;

    // 0x180d8ad0e: mov r11, r13
    r11 = v5557;

    // 0x180d8ad11: xor r11, r9
    r11 = v6344;

    // 0x180d8ad18: mov rsi, r11
    rsi = v6355;

    // 0x180d8ad1f: mov r14, r11
    r14 = v6355;

    // 0x180d8ad29: shr r14, cl
    r14 = v6372;

    // 0x180d8ad33: mov rsi, rdi
    rsi = v4854;

    // 0x180d8ad58: mov r11, rdi
    r11 = v6431;

    // 0x180d8ad69: mov rbx, r13
    rbx = v5557;

    // 0x180d8ad6c: xor rbx, r9
    rbx = v6451;

    // 0x180d8ad73: mov rsi, rbx
    rsi = v6462;

    // 0x180d8ad7a: mov rdi, rbx
    rdi = v6462;

    // 0x180d8ad98: add r8, rax
    r8 = v6331;

    // 0x180d8ad9b: mov rax, rdi
    rax = v6506;

    // 0x180d8adb2: mov rax, rcx
    rax = v6552;

    // 0x180d8adbf: mov r10, r13
    r10 = v5557;

    // 0x180d8adc2: xor r10, r9
    r10 = v6558;

    // 0x180d8adc9: mov rdx, r10
    rdx = v6569;

    // 0x180d8add0: mov rsi, r10
    rsi = v6569;

    // 0x180d8ade1: add rax, r8
    rax = v6524;

    // 0x180d8ade4: mov r11, rax
    r11 = v6604;

    // 0x180d8adf1: mov r14, r13
    r14 = v5557;

    // 0x180d8adf4: xor r14, r8
    r14 = v6614;

    // 0x180d8adfb: mov rdx, r14
    rdx = v6625;

    // 0x180d8ae02: mov rax, r14
    rax = v6625;

    // 0x180d8ae2a: mov r9, r13
    r9 = v5557;

    // 0x180d8ae2d: xor r9, r8
    r9 = v6687;

    // 0x180d8ae34: mov rdx, r9
    rdx = v6698;

    // 0x180d8ae3b: mov r10, r9
    r10 = v6698;

    // 0x180d8ae6c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2909;

    // 0x180d8ae8a: imul r9, rdx
    r9 = v6780;

    // 0x180d8aea6: mov r10, r13
    r10 = v5557;

    // 0x180d8aea9: xor r10, r8
    r10 = v6832;

    // 0x180d8aeb0: mov rdx, r10
    rdx = v6843;

    // 0x180d8aeb7: mov r14, r10
    r14 = v6843;

    // 0x180d8aefb: mov r8, r13
    r8 = v5557;

    // 0x180d8aefe: xor r8, rsi
    r8 = v6938;

    // 0x180d8af05: mov rdx, r8
    rdx = v6949;

    // 0x180d8af0c: mov r10, r8
    r10 = v6949;

    // 0x180d8af26: mov rbx, r11
    rbx = v6612;

    // 0x180d8af30: mov r11, r9
    r11 = v6801;

    // 0x180d8af54: mov rsi, r13
    rsi = v5557;

    // 0x180d8af57: mov r8, r13
    r8 = v5557;

    // 0x180d8af5a: xor r8, r9
    r8 = v7052;

    // 0x180d8af61: mov rdx, r8
    rdx = v7065;

    // 0x180d8af68: mov rdi, r12
    rdi = v5294;

    // 0x180d8af71: mov r12, r8
    r12 = v7065;

    // 0x180d8af8b: xor r13, r8
    r13 = v7124;

    // 0x180d8af92: mov rdx, r13
    rdx = v7133;

    // 0x180d8af99: mov r10, r13
    r10 = v7133;

    // 0x180d8afb6: mov r9, qword ptr [rbp - 0x68]
    r9 = v3468;

    // 0x180d8afc0: lea r13, [r11 + r14]
    r13 = v7021;

    // 0x180d8b001: mov rdi, rsi
    rdi = v7054;

    // 0x180d8b004: mov rdx, rsi
    rdx = v7054;

    // 0x180d8b007: xor rdx, r11
    rdx = v7266;

    // 0x180d8b00e: mov rsi, rdx
    rsi = v7279;

    // 0x180d8b015: mov r10, rdx
    r10 = v7279;

    // 0x180d8b055: mov rdx, rdi
    rdx = v7268;

    // 0x180d8b058: mov r11, rdi
    r11 = v7268;

    // 0x180d8b05b: xor rdx, r9
    rdx = v7367;

    // 0x180d8b062: mov rdi, rdx
    rdi = v7380;

    // 0x180d8b069: mov r10, rdx
    r10 = v7380;

    // 0x180d8b080: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5603;

    // 0x180d8b0ab: mov r15, rcx
    r15 = v7474;

    // 0x180d8b0b8: mov r9, r11
    r9 = v7371;

    // 0x180d8b0bb: xor r9, rsi
    r9 = v7483;

    // 0x180d8b0c2: mov rdx, r9
    rdx = v7494;

    // 0x180d8b0c9: mov r10, r9
    r10 = v7494;

    // 0x180d8b0ee: sub r10, r14
    r10 = v7553;

    // 0x180d8b0f1: sub r10, r8
    r10 = v7561;

    // 0x180d8b108: add r13, r8
    r13 = v7587;

    // 0x180d8b11c: mov r14, r15
    r14 = v7481;

    // 0x180d8b123: add rcx, rax
    rcx = v7605;

    // 0x180d8b134: mov rax, qword ptr [rbp - 0xa8]
    rax = v2794;

    // 0x180d8b13e: add rcx, qword ptr [rbp - 0x48]
    rcx = t36;

    // 0x180d8b14f: mov r10, qword ptr [rbp - 0x110]
    r10 = v3734;

    // 0x180d8b156: sub r10, rcx
    r10 = t37;

    // 0x180d8b163: add r10, rdx
    r10 = t38;

    // 0x180d8b176: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6431;

    // 0x180d8b17a: or rsi, rbx
    rsi = v7722;

    // 0x180d8b17d: mov r9, rsi
    r9 = v7724;

    // 0x180d8b184: mov r11, qword ptr [rbp - 0x118]
    r11 = v3786;

    // 0x180d8b18b: sub r11, rcx
    r11 = t39;

    // 0x180d8b18e: sub r11, r9
    r11 = v7739;

    // 0x180d8b191: add r11, rdx
    r11 = t40;

    // 0x180d8b194: sub r10, r9
    r10 = v7689;

    // 0x180d8b197: add r9, rcx
    r9 = v7660;

    // 0x180d8b19a: mov r15, qword ptr [rbp - 0x10]
    r15 = v6920;

    // 0x180d8b19e: or r15, qword ptr [rbp - 0x30]
    r15 = v6788;

    // 0x180d8b1a2: imul r11, r15
    r11 = v7755;

    // 0x180d8b1a6: sub r10, r11
    r10 = t41;

    // 0x180d8b1a9: add r9, r11
    r9 = t42;

    // 0x180d8b1b6: add rcx, r9
    rcx = t43;

    // 0x180d8b1b9: mov r8, qword ptr [rbp - 0x40]
    r8 = v7216;

    // 0x180d8b1bd: or r14, r8
    r14 = v7818;

    // 0x180d8b1c4: add rcx, r10
    rcx = v7810;

    // 0x180d8b1c7: mov r11, qword ptr [rbp - 0x120]
    r11 = v3747;

    // 0x180d8b1ce: mov r9, qword ptr [rbp - 0x128]
    r9 = v3708;

    // 0x180d8b1d5: sub r9, r11
    r9 = t44;

    // 0x180d8b1d8: imul r9, qword ptr [rbp - 0x38]
    r9 = v7843;

    // 0x180d8b1e7: imul rdx, r11
    rdx = t45;

    // 0x180d8b1eb: sub rdx, r9
    rdx = t46;

    // 0x180d8b1f2: add rdx, r9
    rdx = v7851;

    // 0x180d8b1f5: lea r9, [rdx + r11]
    r9 = t47;

    // 0x180d8b1f9: neg rdx
    rdx = t48;

    // 0x180d8b1fc: mov r10, rdx
    r10 = v7883;

    // 0x180d8b1ff: sub r10, r11
    r10 = t49;

    // 0x180d8b20f: add r11, r10
    r11 = t50;

    // 0x180d8b212: imul r11, r15
    r11 = v7911;

    // 0x180d8b216: add r9, r11
    r9 = t51;

    // 0x180d8b219: sub rdx, r11
    rdx = t52;

    // 0x180d8b220: add rdx, r9
    rdx = v7923;

    // 0x180d8b223: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4961;

    // 0x180d8b22f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3936;

    // 0x180d8b23f: mov r10, qword ptr [rbp - 0x130]
    r10 = v3812;

    // 0x180d8b249: mov r11, qword ptr [rbp - 0x138]
    r11 = v3799;

    // 0x180d8b25d: mov r12, qword ptr [rbp - 0x60]
    r12 = v5646;

    // 0x180d8b279: or rdi, r8
    rdi = v7818;

    // 0x180d8b283: mov r12, qword ptr [rbp - 0x78]
    r12 = v6896;

    // 0x180d8b28b: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180d8b292: mov r8, qword ptr [rbp - 0x18]
    r8 = v7630;

    // 0x180d8b2a7: setne cl
    rcx = t53;

    // 0x180d8b2aa: or cl, r9b
    rcx = t53;

    // 0x180d8b2ad: and cl, al
    rcx = t54;

    // 0x180d8b2b2: or rcx, rdi
    rcx = v8027;

    // 0x180d8b2b5: mov rdi, r11
    rdi = v7973;

    // 0x180d8b2bc: mov rax, rcx
    rax = v8107;

    // 0x180d8b2c2: or rdx, rdi
    rdx = v8116;

    // 0x180d8b2c5: add rax, rbx
    rax = v7951;

    // 0x180d8b2db: mov rax, r13
    rax = v7955;

    // 0x180d8b2de: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5052;

    // 0x180d8b2fc: sub rbx, rsi
    rbx = v8184;

    // 0x180d8b302: imul rbx, r15
    rbx = v8214;

    // 0x180d8b306: sub rax, rsi
    rax = v8194;

    // 0x180d8b310: add rsi, qword ptr [rbp - 0x108]
    rsi = v5073;

    // 0x180d8b31a: add rsi, rax
    rsi = v8254;

    // 0x180d8b325: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3838;

    // 0x180d8b32c: sub rdx, r13
    rdx = v8281;

    // 0x180d8b32f: mov rax, qword ptr [rbp - 0x148]
    rax = v3825;

    // 0x180d8b336: sbb rax, 0
    rax = v8291;

    // 0x180d8b342: add rdx, r13
    rdx = v7955;

    // 0x180d8b367: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6124;

    // 0x180d8b36f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6506;

    // 0x180d8b376: sub rdx, rax
    rdx = v8363;

    // 0x180d8b386: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6431;

    // 0x180d8b38e: add rcx, rax
    rcx = v8359;

    // 0x180d8b39b: sub rax, rcx
    rax = v8397;

    // 0x180d8b39e: add rcx, qword ptr [rbp - 0xc8]
    rcx = v3695;

    // 0x180d8b3b2: mov r10, qword ptr [rbp - 0x40]
    r10 = v7216;

    // 0x180d8b3ba: add rdx, rax
    rdx = v8417;

    // 0x180d8b3eb: add rcx, rdx
    rcx = v8462;

    // 0x180d8b3ee: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8464;

    // 0x180d8b407: sub rdx, rsi
    rdx = v8476;

    // 0x180d8b417: imul rdi, qword ptr [rbp - 0x30]
    rdi = v8508;

    // 0x180d8b431: sub rdx, r8
    rdx = v8520;

    // 0x180d8b445: sub rdx, r9
    rdx = v8542;

    // 0x180d8b45a: add rax, qword ptr [rbp - 0xb8]
    rax = v3721;

    // 0x180d8b464: add rax, rsi
    rax = v8594;

    // 0x180d8b46a: add rax, r8
    rax = v8610;

    // 0x180d8b46d: add rax, r9
    rax = v8618;

    // 0x180d8b470: add rax, r10
    rax = v8626;

    // 0x180d8b48b: pop rbp
    rbp = v2057;

    // 0x1803e29c9: mov rsp, r12
    rsp = v8052;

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
    rcx = v7831;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7943;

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
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8262;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8702;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8700;

    // 0x180185aad: mov rdx, rcx
    rdx = v8700;

    // 0x180185ab0: imul rdx, rax
    rdx = t55;

    // 0x180185ab4: mov r15, rdx
    r15 = v8852;

    // 0x180185ab7: shr r15, 0x20
    r15 = t56;

    // 0x180185abb: mov rcx, rdx
    rcx = v8852;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t57;

    // 0x180185ac2: shr r15, cl
    r15 = t58;

    // 0x180185ac5: xor r15, rdx
    r15 = t59;

    // 0x180185ac8: imul r15, rax
    r15 = t60;

    // 0x180185acc: xor r15, rbx
    r15 = t61;

    // 0x180185ad9: imul rax, r15
    rax = t62;

    // 0x180185ae4: neg rax
    rax = t63;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t64;

    // 0x180185b00: neg rax
    rax = t65;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t66;

    // 0x180185b1c: neg rax
    rax = t67;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t68;

    // 0x180185b38: neg rax
    rax = t69;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t70;

    // 0x180185b57: xor r8, rbx
    r8 = t71;

    // 0x180185b5a: xor r8, rax
    r8 = t72;

    // 0x180185b67: imul rax, r15
    rax = t73;

    // 0x180185b72: sub r9, rax
    r9 = t74;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t75;
    *(uint8_t*)0x7fff001fee4e = t76;
    *(uint8_t*)0x7fff001fee4d = t77;
    *(uint8_t*)0x7fff001fee4c = t78;
    *(uint8_t*)0x7fff001fee4b = t79;
    *(uint8_t*)0x7fff001fee4a = t80;
    *(uint8_t*)0x7fff001fee49 = t81;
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
    *(uint8_t*)0x7fff001fee7f = t82;
    *(uint8_t*)0x7fff001fee7e = t83;
    *(uint8_t*)0x7fff001fee7d = t84;
    *(uint8_t*)0x7fff001fee7c = t85;
    *(uint8_t*)0x7fff001fee7b = t86;
    *(uint8_t*)0x7fff001fee7a = t87;
    *(uint8_t*)0x7fff001fee79 = t88;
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
    *(uint8_t*)0x7fff001fee27 = t89;
    *(uint8_t*)0x7fff001fee26 = t90;
    *(uint8_t*)0x7fff001fee25 = t91;
    *(uint8_t*)0x7fff001fee24 = t92;
    *(uint8_t*)0x7fff001fee23 = t93;
    *(uint8_t*)0x7fff001fee22 = t94;
    *(uint8_t*)0x7fff001fee21 = t95;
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
    *(uint8_t*)0x7fff001feebf = t96;
    *(uint8_t*)0x7fff001feebe = t97;
    *(uint8_t*)0x7fff001feebd = t98;
    *(uint8_t*)0x7fff001feebc = t99;
    *(uint8_t*)0x7fff001feebb = t100;
    *(uint8_t*)0x7fff001feeba = t101;
    *(uint8_t*)0x7fff001feeb9 = t102;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t103;
    *(uint8_t*)0x7fff001feec6 = t104;
    *(uint8_t*)0x7fff001feec5 = t105;
    *(uint8_t*)0x7fff001feec4 = t106;
    *(uint8_t*)0x7fff001feec3 = t107;
    *(uint8_t*)0x7fff001feec2 = t108;
    *(uint8_t*)0x7fff001feec1 = t109;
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
    *(uint8_t*)0x7fff001feee7 = t110;
    *(uint8_t*)0x7fff001feee6 = t111;
    *(uint8_t*)0x7fff001feee5 = t112;
    *(uint8_t*)0x7fff001feee4 = t113;
    *(uint8_t*)0x7fff001feee3 = t114;
    *(uint8_t*)0x7fff001feee2 = t115;
    *(uint8_t*)0x7fff001feee1 = t116;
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
    *(uint8_t*)0x7fff001feeff = t117;
    *(uint8_t*)0x7fff001feefe = t118;
    *(uint8_t*)0x7fff001feefd = t119;
    *(uint8_t*)0x7fff001feefc = t120;
    *(uint8_t*)0x7fff001feefb = t121;
    *(uint8_t*)0x7fff001feefa = t122;
    *(uint8_t*)0x7fff001feef9 = t123;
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
    *(uint8_t*)0x7fff001fef0f = t124;
    *(uint8_t*)0x7fff001fef0e = t125;
    *(uint8_t*)0x7fff001fef0d = t126;
    *(uint8_t*)0x7fff001fef0c = t127;
    *(uint8_t*)0x7fff001fef0b = t128;
    *(uint8_t*)0x7fff001fef0a = t129;
    *(uint8_t*)0x7fff001fef09 = t130;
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
    *(uint8_t*)0x7fff001fef37 = t131;
    *(uint8_t*)0x7fff001fef36 = t132;
    *(uint8_t*)0x7fff001fef35 = t133;
    *(uint8_t*)0x7fff001fef34 = t134;
    *(uint8_t*)0x7fff001fef33 = t135;
    *(uint8_t*)0x7fff001fef32 = t136;
    *(uint8_t*)0x7fff001fef31 = t137;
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
    *(uint8_t*)0x7fff001fef67 = t138;
    *(uint8_t*)0x7fff001fef66 = t139;
    *(uint8_t*)0x7fff001fef65 = t140;
    *(uint8_t*)0x7fff001fef64 = t141;
    *(uint8_t*)0x7fff001fef63 = t142;
    *(uint8_t*)0x7fff001fef62 = t143;
    *(uint8_t*)0x7fff001fef61 = t144;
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
    *(uint8_t*)0x7fff001fef7f = t145;
    *(uint8_t*)0x7fff001fef7e = t146;
    *(uint8_t*)0x7fff001fef7d = t147;
    *(uint8_t*)0x7fff001fef7c = t148;
    *(uint8_t*)0x7fff001fef7b = t149;
    *(uint8_t*)0x7fff001fef7a = t150;
    *(uint8_t*)0x7fff001fef79 = t151;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t152;
    *(uint8_t*)0x7fff001fefbe = t153;
    *(uint8_t*)0x7fff001fefbd = t154;
    *(uint8_t*)0x7fff001fefbc = t155;
    *(uint8_t*)0x7fff001fefbb = t156;
    *(uint8_t*)0x7fff001fefba = t157;
    *(uint8_t*)0x7fff001fefb9 = t158;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039874a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810f2ce8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810f2cf9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d8a1ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t152;
    *(uint8_t*)0x7fff001fee36 = t153;
    *(uint8_t*)0x7fff001fee35 = t154;
    *(uint8_t*)0x7fff001fee34 = t155;
    *(uint8_t*)0x7fff001fee33 = t156;
    *(uint8_t*)0x7fff001fee32 = t157;
    *(uint8_t*)0x7fff001fee31 = t158;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d8a21b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3b9a9b0eac9ece7b;

    // 0x180d8a21e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180d8a22e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3b9a9b0eac9ece7c;

    // 0x180d8a234: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2837;

    // 0x180d8a23f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2850;

    // 0x180d8a24d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd4cb635ce0d5345;

    // 0x180d8a250: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d8a260: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd4cb635ce0d5346;

    // 0x180d8a263: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x81;
    *(uint8_t*)0x7fff001fed8e = 0x70;
    *(uint8_t*)0x7fff001fed8d = 0x43;
    *(uint8_t*)0x7fff001fed8c = 0xf7;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0x72;
    *(uint8_t*)0x7fff001fed89 = 0x8c;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x180d8a26d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x180d8a287: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2937;

    // 0x180d8a28d: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a2a8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2992;

    // 0x180d8a2af: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a306: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180d8a3e3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a3f1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3395;

    // 0x180d8a424: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe0edb09e9bc0d87e;

    // 0x180d8a42b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3468;

    // 0x180d8a469: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3536;

    // 0x180d8a47a: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180d8a484: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3580;

    // 0x180d8a494: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180d8a497: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x180d8a4b2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3661;

    // 0x180d8a4b6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a4bf: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x7c;
    *(uint8_t*)0x7fff001fed6e = 0x61;
    *(uint8_t*)0x7fff001fed6d = 0x75;
    *(uint8_t*)0x7fff001fed6c = 0x4a;
    *(uint8_t*)0x7fff001fed6b = 0x20;
    *(uint8_t*)0x7fff001fed6a = 0x28;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v3695;

    // 0x180d8a4ca: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t159;
    *(uint8_t*)0x7fff001fed0e = t160;
    *(uint8_t*)0x7fff001fed0d = t161;
    *(uint8_t*)0x7fff001fed0c = t162;
    *(uint8_t*)0x7fff001fed0b = t163;
    *(uint8_t*)0x7fff001fed0a = t164;
    *(uint8_t*)0x7fff001fed09 = t165;
    *(uint64_t*)0x7fff001fed08 = v3708;

    // 0x180d8a4d5: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v3721;

    // 0x180d8a4e0: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t166;
    *(uint8_t*)0x7fff001fed26 = t167;
    *(uint8_t*)0x7fff001fed25 = t168;
    *(uint8_t*)0x7fff001fed24 = t169;
    *(uint8_t*)0x7fff001fed23 = t170;
    *(uint8_t*)0x7fff001fed22 = t171;
    *(uint8_t*)0x7fff001fed21 = t172;
    *(uint64_t*)0x7fff001fed20 = v3734;

    // 0x180d8a4ee: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t173;
    *(uint8_t*)0x7fff001fed16 = t174;
    *(uint8_t*)0x7fff001fed15 = t175;
    *(uint8_t*)0x7fff001fed14 = t176;
    *(uint8_t*)0x7fff001fed13 = t177;
    *(uint8_t*)0x7fff001fed12 = t178;
    *(uint8_t*)0x7fff001fed11 = t179;
    *(uint64_t*)0x7fff001fed10 = v3747;

    // 0x180d8a4fc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t180;
    *(uint8_t*)0x7fff001fee1e = t181;
    *(uint8_t*)0x7fff001fee1d = t182;
    *(uint8_t*)0x7fff001fee1c = t183;
    *(uint8_t*)0x7fff001fee1b = t184;
    *(uint8_t*)0x7fff001fee1a = t185;
    *(uint8_t*)0x7fff001fee19 = t186;
    *(uint64_t*)0x7fff001fee18 = v3760;

    // 0x180d8a507: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t187;
    *(uint8_t*)0x7fff001fedee = t188;
    *(uint8_t*)0x7fff001feded = t189;
    *(uint8_t*)0x7fff001fedec = t190;
    *(uint8_t*)0x7fff001fedeb = t191;
    *(uint8_t*)0x7fff001fedea = t192;
    *(uint8_t*)0x7fff001fede9 = t193;
    *(uint64_t*)0x7fff001fede8 = v3773;

    // 0x180d8a512: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t194;
    *(uint8_t*)0x7fff001fed1e = t195;
    *(uint8_t*)0x7fff001fed1d = t196;
    *(uint8_t*)0x7fff001fed1c = t197;
    *(uint8_t*)0x7fff001fed1b = t198;
    *(uint8_t*)0x7fff001fed1a = t199;
    *(uint8_t*)0x7fff001fed19 = t200;
    *(uint64_t*)0x7fff001fed18 = v3786;

    // 0x180d8a520: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3799;

    // 0x180d8a52e: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3812;

    // 0x180d8a53c: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3825;

    // 0x180d8a54a: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3838;

    // 0x180d8a551: mov qword ptr [r14 + r8], r12
    *(uint8_t*)0x7fff001fed97 = t201;
    *(uint8_t*)0x7fff001fed96 = t202;
    *(uint8_t*)0x7fff001fed95 = t203;
    *(uint8_t*)0x7fff001fed94 = t204;
    *(uint8_t*)0x7fff001fed93 = t205;
    *(uint8_t*)0x7fff001fed92 = t206;
    *(uint8_t*)0x7fff001fed91 = t207;
    *(uint64_t*)0x7fff001fed90 = v3519;

    // 0x180d8a5dd: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4013;

    // 0x180d8a600: mov qword ptr [r8 + rax], r11
    *(uint64_t*)0x7fff001fed90 = v4060;

    // 0x180d8a615: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a632: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a691: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4238;

    // 0x180d8a6b4: cmp r8d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a6cd: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a724: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3936;

    // 0x180d8a73a: cmp r9d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a753: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a7c8: sub r14d, r11d
    *(bytes<0>*)<sym> = t208;

    // 0x180d8a7cb: add r14d, 0xe5881527
    *(bytes<0>*)<sym> = t209;

    // 0x180d8a7ea: mov dword ptr [r9 + r8], r11d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180d8a801: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x10;

    // 0x180d8a81c: cmp r11d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a87a: cmp r10d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a897: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a8c0: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4961;

    // 0x180d8a903: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x8b;
    *(uint8_t*)0x7fff001fed36 = 0xa5;
    *(uint8_t*)0x7fff001fed35 = 0x92;
    *(uint8_t*)0x7fff001fed34 = 0x69;
    *(uint8_t*)0x7fff001fed33 = 0x70;
    *(uint8_t*)0x7fff001fed32 = 0x9;
    *(uint8_t*)0x7fff001fed31 = 0x5c;
    *(uint64_t*)0x7fff001fed30 = v5052;

    // 0x180d8a917: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x22;
    *(uint8_t*)0x7fff001fed2e = 0x78;
    *(uint8_t*)0x7fff001fed2d = 0xe9;
    *(uint8_t*)0x7fff001fed2c = 0x6e;
    *(uint8_t*)0x7fff001fed2b = 0x78;
    *(uint8_t*)0x7fff001fed2a = 0x38;
    *(uint8_t*)0x7fff001fed29 = 0xef;
    *(uint64_t*)0x7fff001fed28 = v5073;

    // 0x180d8a962: mov qword ptr [r9 + r8], r12
    *(uint64_t*)0x7fff001fed90 = v5155;

    // 0x180d8a96d: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180d8a97f: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a9af: mov word ptr [rcx + rax], r11w
    *(uint8_t*)0x7fff001fed51 = t210;
    *(uint8_t*)0x7fff001fed50 = t211;
    *(uint16_t*)0x7fff001fed50 = t212;

    // 0x180d8a9f4: cmp r15d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8aa10: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8aaae: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t213;
    *(uint8_t*)0x7fff001fee1e = t214;
    *(uint8_t*)0x7fff001fee1d = t215;
    *(uint8_t*)0x7fff001fee1c = t216;
    *(uint8_t*)0x7fff001fee1b = t217;
    *(uint8_t*)0x7fff001fee1a = t218;
    *(uint8_t*)0x7fff001fee19 = t219;
    *(uint64_t*)0x7fff001fee18 = v5603;

    // 0x180d8aad1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x48;
    *(uint8_t*)0x7fff001fedd6 = 0xf1;
    *(uint8_t*)0x7fff001fedd5 = 0x1;
    *(uint8_t*)0x7fff001fedd4 = 0xd2;
    *(uint8_t*)0x7fff001fedd3 = 0x8e;
    *(uint8_t*)0x7fff001fedd2 = 0x42;
    *(uint8_t*)0x7fff001fedd1 = 0xeb;
    *(uint64_t*)0x7fff001fedd0 = v5646;

    // 0x180d8abc0: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x28;
    *(uint8_t*)0x7fff001fedde = 0xb7;
    *(uint8_t*)0x7fff001feddd = 0x62;
    *(uint8_t*)0x7fff001feddc = 0xa2;
    *(uint8_t*)0x7fff001feddb = 0xa4;
    *(uint8_t*)0x7fff001fedda = 0x4e;
    *(uint8_t*)0x7fff001fedd9 = 0xf3;
    *(uint64_t*)0x7fff001fedd8 = v5936;

    // 0x180d8ac17: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbea58ab1389bc732;

    // 0x180d8ac57: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6124;

    // 0x180d8ace9: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6303;

    // 0x180d8ad46: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2b6fb81c3b4c0e4e;

    // 0x180d8ad5b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6431;

    // 0x180d8ad91: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x54;
    *(uint8_t*)0x7fff001fedae = 0x25;
    *(uint8_t*)0x7fff001fedad = 0x15;
    *(uint8_t*)0x7fff001fedac = 0x1c;
    *(uint8_t*)0x7fff001fedab = 0x3c;
    *(uint8_t*)0x7fff001fedaa = 0x27;
    *(uint8_t*)0x7fff001feda9 = 0x1f;
    *(uint64_t*)0x7fff001feda8 = v6506;

    // 0x180d8ae86: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6788;

    // 0x180d8ae91: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xd7;
    *(uint8_t*)0x7fff001fedb6 = 0xfd;
    *(uint8_t*)0x7fff001fedb5 = 0xb7;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x1f;
    *(uint8_t*)0x7fff001fedb2 = 0xa3;
    *(uint8_t*)0x7fff001fedb1 = 0xfe;
    *(uint64_t*)0x7fff001fedb0 = v6805;

    // 0x180d8aedb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xce;
    *(uint8_t*)0x7fff001fedbe = 0x2f;
    *(uint8_t*)0x7fff001fedbd = 0x45;
    *(uint8_t*)0x7fff001fedbc = 0xf8;
    *(uint8_t*)0x7fff001fedbb = 0x3a;
    *(uint8_t*)0x7fff001fedba = 0xa;
    *(uint8_t*)0x7fff001fedb9 = 0x79;
    *(uint64_t*)0x7fff001fedb8 = v6896;

    // 0x180d8aeed: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6920;

    // 0x180d8af29: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x55;
    *(uint8_t*)0x7fff001fed4e = 0xd0;
    *(uint8_t*)0x7fff001fed4d = 0xa6;
    *(uint8_t*)0x7fff001fed4c = 0xc6;
    *(uint8_t*)0x7fff001fed4b = 0x3d;
    *(uint8_t*)0x7fff001fed4a = 0x35;
    *(uint8_t*)0x7fff001fed49 = 0x9f;
    *(uint64_t*)0x7fff001fed48 = v6612;

    // 0x180d8af33: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xd9;
    *(uint8_t*)0x7fff001fed46 = 0x9c;
    *(uint8_t*)0x7fff001fed45 = 0xac;
    *(uint8_t*)0x7fff001fed44 = 0xcd;
    *(uint8_t*)0x7fff001fed43 = 0xad;
    *(uint8_t*)0x7fff001fed42 = 0x50;
    *(uint8_t*)0x7fff001fed41 = 0x1d;
    *(uint64_t*)0x7fff001fed40 = v6801;

    // 0x180d8afd7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7216;

    // 0x180d8afee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x43877ecc364cbee7;

    // 0x180d8aff4: mov dword ptr [rbp - 0x1c], ebx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180d8b03d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7f862bd34c1275ee;

    // 0x180d8b045: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180d8b084: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001fed97 = t220;
    *(uint8_t*)0x7fff001fed96 = t221;
    *(uint8_t*)0x7fff001fed95 = t222;
    *(uint8_t*)0x7fff001fed94 = t223;
    *(uint8_t*)0x7fff001fed93 = t224;
    *(uint8_t*)0x7fff001fed92 = t225;
    *(uint8_t*)0x7fff001fed91 = t226;
    *(uint64_t*)0x7fff001fed90 = v7415;

    // 0x180d8b09e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbfbdc43136d5fc82;

    // 0x180d8b11f: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7481;

    // 0x180d8b126: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x65;
    *(uint8_t*)0x7fff001fee1e = 0x52;
    *(uint8_t*)0x7fff001fee1d = 0x7a;
    *(uint8_t*)0x7fff001fee1c = 0x47;
    *(uint8_t*)0x7fff001fee1b = 0xc2;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0x8f;
    *(uint64_t*)0x7fff001fee18 = v7630;

    // 0x180d8b261: movdqu xmmword ptr [r9 + r12], xmm0
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint8_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint128_t*)0x7fff001ff270 = 0x10;

    // 0x180d8b296: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x65;
    *(uint8_t*)0x7fff001fee46 = 0x52;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0x47;
    *(uint8_t*)0x7fff001fee43 = 0xc2;
    *(uint8_t*)0x7fff001fee42 = 0x27;
    *(uint8_t*)0x7fff001fee41 = 0x8f;
    *(uint64_t*)0x7fff001fee40 = v8054;

    // 0x180d8b29a: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t227;
    *(uint8_t*)0x7fff001feebe = t228;
    *(uint8_t*)0x7fff001feebd = t229;
    *(uint8_t*)0x7fff001feebc = t230;
    *(uint8_t*)0x7fff001feebb = t231;
    *(uint8_t*)0x7fff001feeba = t232;
    *(uint8_t*)0x7fff001feeb9 = t233;
    *(uint64_t*)0x7fff001feeb8 = v7831;

    // 0x180d8b29f: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t234;
    *(uint8_t*)0x7fff001feec6 = t235;
    *(uint8_t*)0x7fff001feec5 = t236;
    *(uint8_t*)0x7fff001feec4 = t237;
    *(uint8_t*)0x7fff001feec3 = t238;
    *(uint8_t*)0x7fff001feec2 = t239;
    *(uint8_t*)0x7fff001feec1 = t240;
    *(uint64_t*)0x7fff001feec0 = v7943;

    // 0x180d8b2cb: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8142;

    // 0x180d8b2d3: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8134;

    // 0x180d8b31d: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8262;

    // 0x180d8b349: mov qword ptr [r12 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v8317;

    // 0x180d8b351: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8309;

    // 0x180d8b3bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8431;

    // 0x1803e29cc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1803e29d1;

    // 0x1803e29d9: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1803e29de;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t241;
    *(uint8_t*)0x7fff001feff6 = t242;
    *(uint8_t*)0x7fff001feff5 = t243;
    *(uint8_t*)0x7fff001feff4 = t244;
    *(uint8_t*)0x7fff001feff3 = t245;
    *(uint8_t*)0x7fff001feff2 = t246;
    *(uint8_t*)0x7fff001feff1 = t247;
    *(uint64_t*)0x7fff001feff0 = v8708;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t248;
    *(uint8_t*)0x7fff001fefee = t249;
    *(uint8_t*)0x7fff001fefed = t250;
    *(uint8_t*)0x7fff001fefec = t251;
    *(uint8_t*)0x7fff001fefeb = t252;
    *(uint8_t*)0x7fff001fefea = t253;
    *(uint8_t*)0x7fff001fefe9 = t254;
    *(uint64_t*)0x7fff001fefe8 = v8712;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8722;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t255;
    *(uint8_t*)0x7fff001fefde = t256;
    *(uint8_t*)0x7fff001fefdd = t257;
    *(uint8_t*)0x7fff001fefdc = t258;
    *(uint8_t*)0x7fff001fefdb = t259;
    *(uint8_t*)0x7fff001fefda = t260;
    *(uint8_t*)0x7fff001fefd9 = t261;
    *(uint64_t*)0x7fff001fefd8 = v8728;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t262;
    *(uint8_t*)0x7fff001fefd6 = t263;
    *(uint8_t*)0x7fff001fefd5 = t264;
    *(uint8_t*)0x7fff001fefd4 = t265;
    *(uint8_t*)0x7fff001fefd3 = t266;
    *(uint8_t*)0x7fff001fefd2 = t267;
    *(uint8_t*)0x7fff001fefd1 = t268;
    *(uint64_t*)0x7fff001fefd0 = v8686;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t269;
    *(uint8_t*)0x7fff001fefce = t270;
    *(uint8_t*)0x7fff001fefcd = t271;
    *(uint8_t*)0x7fff001fefcc = t272;
    *(uint8_t*)0x7fff001fefcb = t273;
    *(uint8_t*)0x7fff001fefca = t274;
    *(uint8_t*)0x7fff001fefc9 = t275;
    *(uint64_t*)0x7fff001fefc8 = v8720;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;
```
