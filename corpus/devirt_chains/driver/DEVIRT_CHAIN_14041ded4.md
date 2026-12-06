# Devirtualized pseudocode — chain driver_14041ded4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041ded4` |
| seed | `0xad91ae19c05da3f9` |
| insns_emulated | `3283` |
| expected_insns | `586` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x91dcbf3873a8735e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 572 |
| raw mem_writes | 6423 |
| stmts after lifting | 1873 |
| constant-only writes before fold | 1227 |
| constant-only writes after fold  | 1227 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 605 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xfd93852032647c2a
   rcx = 0x54283604389a9531
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x91dcbf3873a87360
```

## CSE common sub-expressions

```
    t1 = (v3619 ^ v2055)
    t2 = (v4692 * v4694)
    t3 = (v4694 - v4700)
    t4 = (v4696 - v4700)
    t5 = -(v4929)
    t6 = -(v4962)
    t7 = -(v5051)
    t8 = -(v5086)
    t9 = (v5121 - v4700)
   t10 = -(v4700)
   t11 = -(v5186)
   t12 = (v5317 - v5310)
   t13 = (v5327 + v5319)
   t14 = (v5834 * v5832)
   t15 = (v5840 >> 0x20)
   t16 = (v5849 >> 0x3c)
   t17 = (v5842 >> (zext<64>(extract<7:0>(v5851)) & 0x3f))
   t18 = (v5858 ^ v5836)
   t19 = (v5865 * v5832)
   t20 = (v5872 ^ v5830)
   t21 = (v5883 * v5876)
   t22 = (v5889 ^ v5830)
   t23 = (v5891 ^ v5885)
   t24 = (v5905 * v5876)
   t25 = (v5911 ^ v5907)
   t26 = (v5920 * v5876)
   t27 = (v5926 - v5922)
   t28 = extract<63:56>(v2048)
   t29 = extract<55:48>(v2048)
   t30 = extract<47:40>(v2048)
   t31 = extract<39:32>(v2048)
   t32 = extract<31:24>(v2048)
   t33 = extract<23:16>(v2048)
   t34 = extract<15:8>(v2048)
   t35 = extract<63:56>(v2050)
   t36 = extract<55:48>(v2050)
   t37 = extract<47:40>(v2050)
   t38 = extract<39:32>(v2050)
   t39 = extract<31:24>(v2050)
   t40 = extract<23:16>(v2050)
   t41 = extract<15:8>(v2050)
   t42 = extract<63:56>(v2054)
   t43 = extract<55:48>(v2054)
   t44 = extract<47:40>(v2054)
   t45 = extract<39:32>(v2054)
   t46 = extract<31:24>(v2054)
   t47 = extract<23:16>(v2054)
   t48 = extract<15:8>(v2054)
   t49 = extract<63:56>(v2058)
   t50 = extract<55:48>(v2058)
   t51 = extract<47:40>(v2058)
   t52 = extract<39:32>(v2058)
   t53 = extract<31:24>(v2058)
   t54 = extract<23:16>(v2058)
   t55 = extract<15:8>(v2058)
   t56 = extract<63:56>(v2056)
   t57 = extract<55:48>(v2056)
   t58 = extract<47:40>(v2056)
   t59 = extract<39:32>(v2056)
   t60 = extract<31:24>(v2056)
   t61 = extract<23:16>(v2056)
   t62 = extract<15:8>(v2056)
   t63 = extract<63:56>(v2051)
   t64 = extract<55:48>(v2051)
   t65 = extract<47:40>(v2051)
   t66 = extract<39:32>(v2051)
   t67 = extract<31:24>(v2051)
   t68 = extract<23:16>(v2051)
   t69 = extract<15:8>(v2051)
   t70 = extract<63:56>(v2053)
   t71 = extract<55:48>(v2053)
   t72 = extract<47:40>(v2053)
   t73 = extract<39:32>(v2053)
   t74 = extract<31:24>(v2053)
   t75 = extract<23:16>(v2053)
   t76 = extract<15:8>(v2053)
   t77 = extract<63:56>(v2055)
   t78 = extract<55:48>(v2055)
   t79 = extract<47:40>(v2055)
   t80 = extract<39:32>(v2055)
   t81 = extract<31:24>(v2055)
   t82 = extract<23:16>(v2055)
   t83 = extract<15:8>(v2055)
   t84 = extract<63:56>(v2057)
   t85 = extract<55:48>(v2057)
   t86 = extract<47:40>(v2057)
   t87 = extract<39:32>(v2057)
   t88 = extract<31:24>(v2057)
   t89 = extract<23:16>(v2057)
   t90 = extract<15:8>(v2057)
   t91 = extract<63:56>(v2403)
   t92 = extract<55:48>(v2403)
   t93 = extract<47:40>(v2403)
   t94 = extract<39:32>(v2403)
   t95 = extract<31:24>(v2403)
   t96 = extract<23:16>(v2403)
   t97 = extract<15:8>(v2403)
   t98 = extract<63:56>(v2059)
   t99 = extract<55:48>(v2059)
  t100 = extract<47:40>(v2059)
  t101 = extract<39:32>(v2059)
  t102 = extract<31:24>(v2059)
  t103 = extract<23:16>(v2059)
  t104 = extract<15:8>(v2059)
  t105 = extract<63:56>(v2049)
  t106 = extract<55:48>(v2049)
  t107 = extract<47:40>(v2049)
  t108 = extract<39:32>(v2049)
  t109 = extract<31:24>(v2049)
  t110 = extract<23:16>(v2049)
  t111 = extract<15:8>(v2049)
  t112 = extract<63:56>(v3621)
  t113 = extract<55:48>(v3621)
  t114 = extract<47:40>(v3621)
  t115 = extract<39:32>(v3621)
  t116 = extract<31:24>(v3621)
  t117 = extract<23:16>(v3621)
  t118 = extract<15:8>(v3621)
  t119 = extract<63:56>(v3835)
  t120 = extract<55:48>(v3835)
  t121 = extract<47:40>(v3835)
  t122 = extract<39:32>(v3835)
  t123 = extract<31:24>(v3835)
  t124 = extract<23:16>(v3835)
  t125 = extract<15:8>(v3835)
  t126 = extract<63:56>(v3887)
  t127 = extract<55:48>(v3887)
  t128 = extract<47:40>(v3887)
  t129 = extract<39:32>(v3887)
  t130 = extract<31:24>(v3887)
  t131 = extract<23:16>(v3887)
  t132 = extract<15:8>(v3887)
  t133 = extract<63:56>(v3900)
  t134 = extract<55:48>(v3900)
  t135 = extract<47:40>(v3900)
  t136 = extract<39:32>(v3900)
  t137 = extract<31:24>(v3900)
  t138 = extract<23:16>(v3900)
  t139 = extract<15:8>(v3900)
  t140 = extract<63:56>(v3913)
  t141 = extract<55:48>(v3913)
  t142 = extract<47:40>(v3913)
  t143 = extract<39:32>(v3913)
  t144 = extract<31:24>(v3913)
  t145 = extract<23:16>(v3913)
  t146 = extract<15:8>(v3913)
  t147 = extract<63:56>(v3926)
  t148 = extract<55:48>(v3926)
  t149 = extract<47:40>(v3926)
  t150 = extract<39:32>(v3926)
  t151 = extract<31:24>(v3926)
  t152 = extract<23:16>(v3926)
  t153 = extract<15:8>(v3926)
  t154 = extract<63:56>(v3939)
  t155 = extract<55:48>(v3939)
  t156 = extract<47:40>(v3939)
  t157 = extract<39:32>(v3939)
  t158 = extract<31:24>(v3939)
  t159 = extract<23:16>(v3939)
  t160 = extract<15:8>(v3939)
  t161 = extract<63:56>(v3952)
  t162 = extract<55:48>(v3952)
  t163 = extract<47:40>(v3952)
  t164 = extract<39:32>(v3952)
  t165 = extract<31:24>(v3952)
  t166 = extract<23:16>(v3952)
  t167 = extract<15:8>(v3952)
  t168 = extract<63:56>(v3991)
  t169 = extract<55:48>(v3991)
  t170 = extract<47:40>(v3991)
  t171 = extract<39:32>(v3991)
  t172 = extract<31:24>(v3991)
  t173 = extract<23:16>(v3991)
  t174 = extract<15:8>(v3991)
  t175 = extract<63:56>(v4751)
  t176 = extract<55:48>(v4751)
  t177 = extract<47:40>(v4751)
  t178 = extract<39:32>(v4751)
  t179 = extract<31:24>(v4751)
  t180 = extract<23:16>(v4751)
  t181 = extract<15:8>(v4751)
  t182 = extract<63:56>(v4943)
  t183 = extract<55:48>(v4943)
  t184 = extract<47:40>(v4943)
  t185 = extract<39:32>(v4943)
  t186 = extract<31:24>(v4943)
  t187 = extract<23:16>(v4943)
  t188 = extract<15:8>(v4943)
  t189 = extract<63:56>(v4976)
  t190 = extract<55:48>(v4976)
  t191 = extract<47:40>(v4976)
  t192 = extract<39:32>(v4976)
  t193 = extract<31:24>(v4976)
  t194 = extract<23:16>(v4976)
  t195 = extract<15:8>(v4976)
  t196 = extract<63:56>(v5067)
  t197 = extract<55:48>(v5067)
  t198 = extract<47:40>(v5067)
  t199 = extract<39:32>(v5067)
  t200 = extract<31:24>(v5067)
  t201 = extract<23:16>(v5067)
  t202 = extract<15:8>(v5067)
  t203 = extract<63:56>(v5102)
  t204 = extract<55:48>(v5102)
  t205 = extract<47:40>(v5102)
  t206 = extract<39:32>(v5102)
  t207 = extract<31:24>(v5102)
  t208 = extract<23:16>(v5102)
  t209 = extract<15:8>(v5102)
  t210 = extract<63:56>(v5167)
  t211 = extract<55:48>(v5167)
  t212 = extract<47:40>(v5167)
  t213 = extract<39:32>(v5167)
  t214 = extract<31:24>(v5167)
  t215 = extract<23:16>(v5167)
  t216 = extract<15:8>(v5167)
  t217 = extract<63:56>(v5202)
  t218 = extract<55:48>(v5202)
  t219 = extract<47:40>(v5202)
  t220 = extract<39:32>(v5202)
  t221 = extract<31:24>(v5202)
  t222 = extract<23:16>(v5202)
  t223 = extract<15:8>(v5202)
  t224 = extract<63:56>(v5726)
  t225 = extract<55:48>(v5726)
  t226 = extract<47:40>(v5726)
  t227 = extract<39:32>(v5726)
  t228 = extract<31:24>(v5726)
  t229 = extract<23:16>(v5726)
  t230 = extract<15:8>(v5726)
  t231 = extract<63:56>(v5758)
  t232 = extract<55:48>(v5758)
  t233 = extract<47:40>(v5758)
  t234 = extract<39:32>(v5758)
  t235 = extract<31:24>(v5758)
  t236 = extract<23:16>(v5758)
  t237 = extract<15:8>(v5758)
  t238 = extract<63:56>(v5756)
  t239 = extract<55:48>(v5756)
  t240 = extract<47:40>(v5756)
  t241 = extract<39:32>(v5756)
  t242 = extract<31:24>(v5756)
  t243 = extract<23:16>(v5756)
  t244 = extract<15:8>(v5756)
  t245 = extract<7:0>(v5922)
  t246 = (0x2 * extract<7:0>(v5922))
  t247 = (0x3 * extract<7:0>(v5922))
  t248 = (0x4 * extract<7:0>(v5922))
  t249 = (0x5 * extract<7:0>(v5922))
  t250 = (0x6 * extract<7:0>(v5922))
  t251 = (0x7 * extract<7:0>(v5922))
  t252 = (0x8 * extract<7:0>(v5922))
  t253 = (0x9 * extract<7:0>(v5922))
  t254 = (0xa * extract<7:0>(v5922))
  t255 = (0xb * extract<7:0>(v5922))
  t256 = (0xc * extract<7:0>(v5922))
  t257 = (0xd * extract<7:0>(v5922))
  t258 = (0xe * extract<7:0>(v5922))
  t259 = (0xf * extract<7:0>(v5922))
  t260 = (0x10 * extract<7:0>(v5922))
  t261 = (0x11 * extract<7:0>(v5922))
  t262 = (0x12 * extract<7:0>(v5922))
  t263 = (0x13 * extract<7:0>(v5922))
  t264 = (0x14 * extract<7:0>(v5922))
  t265 = (0x15 * extract<7:0>(v5922))
  t266 = (0x16 * extract<7:0>(v5922))
  t267 = (0x17 * extract<7:0>(v5922))
  t268 = (0x18 * extract<7:0>(v5922))
  t269 = (0x19 * extract<7:0>(v5922))
  t270 = (0x1a * extract<7:0>(v5922))
  t271 = (0x1b * extract<7:0>(v5922))
  t272 = (0x1c * extract<7:0>(v5922))
  t273 = (0x1d * extract<7:0>(v5922))
  t274 = (0x1e * extract<7:0>(v5922))
  t275 = (0x1f * extract<7:0>(v5922))
  t276 = (0x20 * extract<7:0>(v5922))
  t277 = (0x21 * extract<7:0>(v5922))
  t278 = (0x22 * extract<7:0>(v5922))
  t279 = (0x23 * extract<7:0>(v5922))
  t280 = (0x24 * extract<7:0>(v5922))
  t281 = (0x25 * extract<7:0>(v5922))
  t282 = (0x26 * extract<7:0>(v5922))
  t283 = (0x27 * extract<7:0>(v5922))
  t284 = (0x28 * extract<7:0>(v5922))
  t285 = (0x29 * extract<7:0>(v5922))
  t286 = (0x2a * extract<7:0>(v5922))
  t287 = (0x2b * extract<7:0>(v5922))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b21cf7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140076066: mov rbp, rsp
    rbp = v2770;

    // 0x140076070: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140076078: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14007609f: mov r10, rdx
    r10 = v2822;

    // 0x1400760a2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1400760bb: mov rcx, r8
    rcx = v2792;

    // 0x1400760ed: mov r11, r10
    r11 = v2824;

    // 0x1400760f7: mov r10, r8
    r10 = v2792;

    // 0x140076101: add rdi, rcx
    rdi = v2910;

    // 0x140076146: add rcx, rdx
    rcx = v3000;

    // 0x140076157: mov rcx, rsi
    rcx = v2794;

    // 0x1400761f4: mov rdi, rsi
    rdi = v3157;

    // 0x140076211: mov r11, rsi
    r11 = v3178;

    // 0x14007622e: mov r13, rsi
    r13 = v3199;

    // 0x14007624b: mov rsi, rcx
    rsi = v3220;

    // 0x14007627d: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14007628f: mov rdx, rdi
    rdx = v3332;

    // 0x140076292: xor rdx, rax
    rdx = v3334;

    // 0x140076299: mov rcx, rdx
    rcx = v3345;

    // 0x1400762a0: mov r10, rdx
    r10 = v3345;

    // 0x1400762c9: mov r11, rdi
    r11 = v3332;

    // 0x1400762cc: xor r11, r9
    r11 = v3423;

    // 0x1400762d3: mov rcx, r11
    rcx = v3434;

    // 0x1400762da: mov rdx, r11
    rdx = v3434;

    // 0x1400762ee: mov rbx, rdi
    rbx = v3332;

    // 0x1400762f1: xor rbx, rsi
    rbx = v3463;

    // 0x1400762f8: mov rcx, rbx
    rcx = v3474;

    // 0x1400762ff: mov r13, rbx
    r13 = v3474;

    // 0x140076331: mov r9, rdi
    r9 = v3332;

    // 0x14007633b: xor r9, rsi
    r9 = v3541;

    // 0x140076342: mov rcx, r9
    rcx = v3563;

    // 0x140076349: mov rbx, r9
    rbx = v3563;

    // 0x14007636a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3051;

    // 0x14007636e: xor rcx, qword ptr [r12 + 0x100]
    rcx = t1;

    // 0x14007637a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2824;

    // 0x14007638a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3275;

    // 0x140076396: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3294;

    // 0x1400763a2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3313;

    // 0x1400763ae: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3374;

    // 0x1400763ba: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3393;

    // 0x1400763f1: mov rax, rdi
    rax = v3332;

    // 0x1400763f4: xor rax, r11
    rax = v3782;

    // 0x1400763fb: mov rcx, rax
    rcx = v3793;

    // 0x140076402: mov rbx, rax
    rbx = v3793;

    // 0x14007640c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140076414: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140076441: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14007644d: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14007645c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14007646b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14007647a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140076489: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1400764b6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1400764ed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2931;

    // 0x1400764f1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3008;

    // 0x140076533: mov rdi, rcx
    rdi = v4112;

    // 0x140076540: mov rdx, r14
    rdx = v4110;

    // 0x140076543: xor rdx, rax
    rdx = v4116;

    // 0x14007654a: mov rcx, rdx
    rcx = v4127;

    // 0x140076551: mov rsi, rdx
    rsi = v4127;

    // 0x14007655e: mov r8, rdi
    r8 = v4156;

    // 0x140076576: mov rdi, r14
    rdi = v4110;

    // 0x140076579: xor rdi, rdx
    rdi = v4187;

    // 0x140076580: mov rcx, rdi
    rcx = v4198;

    // 0x140076587: mov rax, rdi
    rax = v4198;

    // 0x1400765a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2794;

    // 0x1400765a4: mov r9, qword ptr [rbp - 0x40]
    r9 = v2824;

    // 0x1400765b9: sub rdx, r13
    rdx = v4275;

    // 0x1400765e0: mov rdi, r14
    rdi = v4110;

    // 0x1400765e3: xor rdi, rsi
    rdi = v4312;

    // 0x1400765ea: mov rcx, rdi
    rcx = v4323;

    // 0x1400765f1: mov r8, rdi
    r8 = v4323;

    // 0x140076623: mov rdi, r14
    rdi = v4110;

    // 0x14007662a: xor rdi, rsi
    rdi = v4389;

    // 0x140076631: mov rcx, rdi
    rcx = v4411;

    // 0x140076638: mov r8, rdi
    r8 = v4411;

    // 0x140076661: mov rcx, r11
    rcx = v4082;

    // 0x140076664: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3655;

    // 0x14007666c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3672;

    // 0x140076674: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3689;

    // 0x140076680: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3706;

    // 0x140076696: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3723;

    // 0x14007669a: add r9, qword ptr [rdi + rcx]
    r9 = v4520;

    // 0x1400766ac: xor r14, rdi
    r14 = v4543;

    // 0x1400766b3: mov rcx, r14
    rcx = v4552;

    // 0x1400766ba: mov r9, r14
    r9 = v4552;

    // 0x1400766ce: add rdx, qword ptr [rbp - 0x68]
    rdx = v4238;

    // 0x1400766d2: mov rax, r9
    rax = v4592;

    // 0x1400766d5: sub rax, rdx
    rax = v4607;

    // 0x1400766e5: add rdx, qword ptr [rbp - 0x58]
    rdx = v3822;

    // 0x1400766ff: mov r13, rdx
    r13 = v4647;

    // 0x140076706: add rax, rcx
    rax = v4637;

    // 0x140076709: mov rdx, rax
    rdx = v4671;

    // 0x14007671a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3835;

    // 0x14007671e: imul rax, rcx
    rax = t2;

    // 0x140076722: mov r14, qword ptr [rbp - 0x50]
    r14 = v3621;

    // 0x140076726: sub rcx, r14
    rcx = t3;

    // 0x14007672e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4257;

    // 0x140076732: or r13, rbx
    r13 = v4714;

    // 0x140076735: sub rax, r14
    rax = t4;

    // 0x140076738: sub rax, rcx
    rax = v4723;

    // 0x14007673b: add rcx, r14
    rcx = v4700;

    // 0x140076742: add rax, rcx
    rax = v4739;

    // 0x140076760: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3848;

    // 0x140076767: mov rax, rdi
    rax = v4811;

    // 0x140076789: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3861;

    // 0x140076798: add rsi, rdx
    rsi = v4828;

    // 0x14007679b: add rsi, rcx
    rsi = v4821;

    // 0x14007679e: add rax, rdi
    rax = v4811;

    // 0x1400767ae: mov rax, qword ptr [rbp - 0x98]
    rax = v3874;

    // 0x1400767bc: add r8, rax
    r8 = v4896;

    // 0x1400767c4: mov rax, qword ptr [rbp - 0xa0]
    rax = v3887;

    // 0x1400767cb: sub r10, rax
    r10 = t5;

    // 0x1400767d2: add r10, rax
    r10 = v4929;

    // 0x1400767da: mov rax, qword ptr [rbp - 0xa8]
    rax = v3900;

    // 0x1400767e1: sub r11, rax
    r11 = t6;

    // 0x1400767e8: add r11, rax
    r11 = v4962;

    // 0x1400767f3: mov rax, qword ptr [rbp - 0x118]
    rax = v2843;

    // 0x1400767fe: add rax, qword ptr [rbp - 0x108]
    rax = v2792;

    // 0x140076817: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3332;

    // 0x140076826: add rax, rcx
    rax = v5022;

    // 0x140076831: mov rax, qword ptr [rbp - 0xb8]
    rax = v3913;

    // 0x140076838: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4501;

    // 0x14007683c: sub rcx, rax
    rcx = t7;

    // 0x140076843: add rcx, rax
    rcx = v5051;

    // 0x14007684e: mov rax, qword ptr [rbp - 0xc0]
    rax = v3926;

    // 0x140076855: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4097;

    // 0x14007685c: sub rcx, rax
    rcx = t8;

    // 0x140076863: add rcx, rax
    rcx = v5086;

    // 0x14007686e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3939;

    // 0x140076875: sub rcx, r14
    rcx = t9;

    // 0x140076878: mov r11, qword ptr [rbp - 0x30]
    r11 = v4156;

    // 0x140076880: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4084;

    // 0x140076884: sub rdx, r14
    rdx = t10;

    // 0x140076887: sub rdx, rcx
    rdx = v5139;

    // 0x14007688e: add rdx, rcx
    rdx = v5133;

    // 0x140076891: add rdx, r14
    rdx = v4700;

    // 0x14007689c: mov rax, qword ptr [rbp - 0xd8]
    rax = v3952;

    // 0x1400768a3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4110;

    // 0x1400768a7: sub rcx, rax
    rcx = t11;

    // 0x1400768ae: add rcx, rax
    rcx = v5186;

    // 0x1400768b9: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3965;

    // 0x1400768c0: mov rax, r8
    rax = v5221;

    // 0x1400768e2: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3978;

    // 0x1400768f1: add rsi, rdx
    rsi = v5238;

    // 0x1400768f4: add rsi, rcx
    rsi = v5231;

    // 0x1400768f7: add rax, r8
    rax = v5221;

    // 0x140076917: mov r8, qword ptr [rbp - 0x60]
    r8 = v2794;

    // 0x14007691e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3991;

    // 0x140076925: sub rdx, rax
    rdx = t12;

    // 0x140076932: add rcx, rdx
    rcx = t13;

    // 0x140076935: mov rdx, r13
    rdx = v4716;

    // 0x140076938: or rdx, r11
    rdx = v5131;

    // 0x14007694c: add rcx, rdx
    rcx = v5352;

    // 0x140076957: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4004;

    // 0x14007695e: mov rcx, r10
    rcx = v5379;

    // 0x14007696f: mov rax, rcx
    rax = v5383;

    // 0x140076983: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4017;

    // 0x140076992: add rsi, rdx
    rsi = v5392;

    // 0x140076995: add rsi, rdi
    rsi = v5398;

    // 0x140076998: add rax, r10
    rax = v5379;

    // 0x1400769ae: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4524;

    // 0x1400769c0: add rax, rcx
    rax = v5472;

    // 0x1400769d8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3738;

    // 0x1400769df: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3822;

    // 0x1400769e9: mov rdx, rcx
    rdx = v5506;

    // 0x140076a0a: add rax, rcx
    rax = v5536;

    // 0x140076a27: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2826;

    // 0x140076a3e: add rcx, rax
    rcx = v5593;

    // 0x140076a6f: add rdx, rcx
    rdx = v5632;

    // 0x140076a76: add rax, rsi
    rax = v5581;

    // 0x140076a79: add rax, rdx
    rax = v5646;

    // 0x140076a94: pop rbp
    rbp = v2057;

    // 0x14045036e: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4751;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v4910;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v4943;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v4976;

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
    rax = v5032;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5067;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5102;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5167;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5202;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5360;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v5762;

    // 0x1401b0888: mov rdi, rcx
    rdi = v5706;

    // 0x1401b0895: mov rdx, rcx
    rdx = v5706;

    // 0x1401b0898: imul rdx, rax
    rdx = t14;

    // 0x1401b089c: mov rbx, rdx
    rbx = v5836;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t15;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v5836;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t16;

    // 0x1401b08aa: shr rbx, cl
    rbx = t17;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t18;

    // 0x1401b08b0: imul rbx, rax
    rbx = t19;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t20;

    // 0x1401b08c1: imul rax, rbx
    rax = t21;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t22;

    // 0x1401b08d2: xor rcx, rax
    rcx = t23;

    // 0x1401b08df: imul rax, rbx
    rax = t24;

    // 0x1401b08ed: xor r8, rax
    r8 = t25;

    // 0x1401b08fa: imul rax, rbx
    rax = t26;

    // 0x1401b0905: sub r9, rax
    r9 = t27;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t28;
    *(uint8_t*)0x7fff001fee4e = t29;
    *(uint8_t*)0x7fff001fee4d = t30;
    *(uint8_t*)0x7fff001fee4c = t31;
    *(uint8_t*)0x7fff001fee4b = t32;
    *(uint8_t*)0x7fff001fee4a = t33;
    *(uint8_t*)0x7fff001fee49 = t34;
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
    *(uint8_t*)0x7fff001fee77 = t35;
    *(uint8_t*)0x7fff001fee76 = t36;
    *(uint8_t*)0x7fff001fee75 = t37;
    *(uint8_t*)0x7fff001fee74 = t38;
    *(uint8_t*)0x7fff001fee73 = t39;
    *(uint8_t*)0x7fff001fee72 = t40;
    *(uint8_t*)0x7fff001fee71 = t41;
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
    *(uint8_t*)0x7fff001fee97 = t42;
    *(uint8_t*)0x7fff001fee96 = t43;
    *(uint8_t*)0x7fff001fee95 = t44;
    *(uint8_t*)0x7fff001fee94 = t45;
    *(uint8_t*)0x7fff001fee93 = t46;
    *(uint8_t*)0x7fff001fee92 = t47;
    *(uint8_t*)0x7fff001fee91 = t48;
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
    *(uint8_t*)0x7fff001feecf = t49;
    *(uint8_t*)0x7fff001feece = t50;
    *(uint8_t*)0x7fff001feecd = t51;
    *(uint8_t*)0x7fff001feecc = t52;
    *(uint8_t*)0x7fff001feecb = t53;
    *(uint8_t*)0x7fff001feeca = t54;
    *(uint8_t*)0x7fff001feec9 = t55;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t56;
    *(uint8_t*)0x7fff001fee26 = t57;
    *(uint8_t*)0x7fff001fee25 = t58;
    *(uint8_t*)0x7fff001fee24 = t59;
    *(uint8_t*)0x7fff001fee23 = t60;
    *(uint8_t*)0x7fff001fee22 = t61;
    *(uint8_t*)0x7fff001fee21 = t62;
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
    *(uint8_t*)0x7fff001fef2f = t63;
    *(uint8_t*)0x7fff001fef2e = t64;
    *(uint8_t*)0x7fff001fef2d = t65;
    *(uint8_t*)0x7fff001fef2c = t66;
    *(uint8_t*)0x7fff001fef2b = t67;
    *(uint8_t*)0x7fff001fef2a = t68;
    *(uint8_t*)0x7fff001fef29 = t69;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t70;
    *(uint8_t*)0x7fff001fef3e = t71;
    *(uint8_t*)0x7fff001fef3d = t72;
    *(uint8_t*)0x7fff001fef3c = t73;
    *(uint8_t*)0x7fff001fef3b = t74;
    *(uint8_t*)0x7fff001fef3a = t75;
    *(uint8_t*)0x7fff001fef39 = t76;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t77;
    *(uint8_t*)0x7fff001fef46 = t78;
    *(uint8_t*)0x7fff001fef45 = t79;
    *(uint8_t*)0x7fff001fef44 = t80;
    *(uint8_t*)0x7fff001fef43 = t81;
    *(uint8_t*)0x7fff001fef42 = t82;
    *(uint8_t*)0x7fff001fef41 = t83;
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
    *(uint8_t*)0x7fff001fef67 = t84;
    *(uint8_t*)0x7fff001fef66 = t85;
    *(uint8_t*)0x7fff001fef65 = t86;
    *(uint8_t*)0x7fff001fef64 = t87;
    *(uint8_t*)0x7fff001fef63 = t88;
    *(uint8_t*)0x7fff001fef62 = t89;
    *(uint8_t*)0x7fff001fef61 = t90;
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
    *(uint8_t*)0x7fff001fef97 = t91;
    *(uint8_t*)0x7fff001fef96 = t92;
    *(uint8_t*)0x7fff001fef95 = t93;
    *(uint8_t*)0x7fff001fef94 = t94;
    *(uint8_t*)0x7fff001fef93 = t95;
    *(uint8_t*)0x7fff001fef92 = t96;
    *(uint8_t*)0x7fff001fef91 = t97;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t98;
    *(uint8_t*)0x7fff001fef9e = t99;
    *(uint8_t*)0x7fff001fef9d = t100;
    *(uint8_t*)0x7fff001fef9c = t101;
    *(uint8_t*)0x7fff001fef9b = t102;
    *(uint8_t*)0x7fff001fef9a = t103;
    *(uint8_t*)0x7fff001fef99 = t104;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t105;
    *(uint8_t*)0x7fff001fefb6 = t106;
    *(uint8_t*)0x7fff001fefb5 = t107;
    *(uint8_t*)0x7fff001fefb4 = t108;
    *(uint8_t*)0x7fff001fefb3 = t109;
    *(uint8_t*)0x7fff001fefb2 = t110;
    *(uint8_t*)0x7fff001fefb1 = t111;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14041deeb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b21d08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b21d19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140076065: push rbp
    *(uint8_t*)0x7fff001fee37 = t84;
    *(uint8_t*)0x7fff001fee36 = t85;
    *(uint8_t*)0x7fff001fee35 = t86;
    *(uint8_t*)0x7fff001fee34 = t87;
    *(uint8_t*)0x7fff001fee33 = t88;
    *(uint8_t*)0x7fff001fee32 = t89;
    *(uint8_t*)0x7fff001fee31 = t90;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140076099: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf0e6933876e25bfa;

    // 0x1400760aa: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v2826;

    // 0x1400760c2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xda;
    *(uint8_t*)0x7fff001fed1e = 0x47;
    *(uint8_t*)0x7fff001fed1d = 0x57;
    *(uint8_t*)0x7fff001fed1c = 0xdf;
    *(uint8_t*)0x7fff001fed1b = 0x54;
    *(uint8_t*)0x7fff001fed1a = 0x35;
    *(uint8_t*)0x7fff001fed19 = 0xa0;
    *(uint64_t*)0x7fff001fed18 = v2843;

    // 0x1400760f0: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2824;

    // 0x1400760fa: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x140076104: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2931;

    // 0x140076149: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3008;

    // 0x14007615a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x9c;
    *(uint8_t*)0x7fff001fedd6 = 0x33;
    *(uint8_t*)0x7fff001fedd5 = 0x88;
    *(uint8_t*)0x7fff001fedd4 = 0xda;
    *(uint8_t*)0x7fff001fedd3 = 0xdc;
    *(uint8_t*)0x7fff001fedd2 = 0x28;
    *(uint8_t*)0x7fff001fedd1 = 0x31;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14007616e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3051;

    // 0x14007626b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3275;

    // 0x140076272: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3294;

    // 0x140076279: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3313;

    // 0x1400762ad: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3374;

    // 0x1400762b4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3393;

    // 0x140076334: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3332;

    // 0x140076376: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t112;
    *(uint8_t*)0x7fff001fede6 = t113;
    *(uint8_t*)0x7fff001fede5 = t114;
    *(uint8_t*)0x7fff001fede4 = t115;
    *(uint8_t*)0x7fff001fede3 = t116;
    *(uint8_t*)0x7fff001fede2 = t117;
    *(uint8_t*)0x7fff001fede1 = t118;
    *(uint64_t*)0x7fff001fede0 = v3621;

    // 0x140076392: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3655;

    // 0x14007639e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3672;

    // 0x1400763aa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3689;

    // 0x1400763b6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3706;

    // 0x1400763c2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3723;

    // 0x1400763c9: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x6c;
    *(uint8_t*)0x7fff001fed26 = 0xd8;
    *(uint8_t*)0x7fff001fed25 = 0xed;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xdf;
    *(uint8_t*)0x7fff001fed22 = 0x52;
    *(uint8_t*)0x7fff001fed21 = 0x4b;
    *(uint64_t*)0x7fff001fed20 = v3738;

    // 0x140076410: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xf7;
    *(uint8_t*)0x7fff001fedde = 0xa5;
    *(uint8_t*)0x7fff001feddd = 0xb9;
    *(uint8_t*)0x7fff001feddc = 0x7e;
    *(uint8_t*)0x7fff001feddb = 0xdf;
    *(uint8_t*)0x7fff001fedda = 0x39;
    *(uint8_t*)0x7fff001fedd9 = 0x86;
    *(uint64_t*)0x7fff001fedd8 = v3822;

    // 0x140076419: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t119;
    *(uint8_t*)0x7fff001fedb6 = t120;
    *(uint8_t*)0x7fff001fedb5 = t121;
    *(uint8_t*)0x7fff001fedb4 = t122;
    *(uint8_t*)0x7fff001fedb3 = t123;
    *(uint8_t*)0x7fff001fedb2 = t124;
    *(uint8_t*)0x7fff001fedb1 = t125;
    *(uint64_t*)0x7fff001fedb0 = v3835;

    // 0x140076422: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3848;

    // 0x14007642e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3861;

    // 0x14007643a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3874;

    // 0x140076446: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t126;
    *(uint8_t*)0x7fff001fed96 = t127;
    *(uint8_t*)0x7fff001fed95 = t128;
    *(uint8_t*)0x7fff001fed94 = t129;
    *(uint8_t*)0x7fff001fed93 = t130;
    *(uint8_t*)0x7fff001fed92 = t131;
    *(uint8_t*)0x7fff001fed91 = t132;
    *(uint64_t*)0x7fff001fed90 = v3887;

    // 0x140076455: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t133;
    *(uint8_t*)0x7fff001fed8e = t134;
    *(uint8_t*)0x7fff001fed8d = t135;
    *(uint8_t*)0x7fff001fed8c = t136;
    *(uint8_t*)0x7fff001fed8b = t137;
    *(uint8_t*)0x7fff001fed8a = t138;
    *(uint8_t*)0x7fff001fed89 = t139;
    *(uint64_t*)0x7fff001fed88 = v3900;

    // 0x140076464: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t140;
    *(uint8_t*)0x7fff001fed7e = t141;
    *(uint8_t*)0x7fff001fed7d = t142;
    *(uint8_t*)0x7fff001fed7c = t143;
    *(uint8_t*)0x7fff001fed7b = t144;
    *(uint8_t*)0x7fff001fed7a = t145;
    *(uint8_t*)0x7fff001fed79 = t146;
    *(uint64_t*)0x7fff001fed78 = v3913;

    // 0x140076473: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t147;
    *(uint8_t*)0x7fff001fed76 = t148;
    *(uint8_t*)0x7fff001fed75 = t149;
    *(uint8_t*)0x7fff001fed74 = t150;
    *(uint8_t*)0x7fff001fed73 = t151;
    *(uint8_t*)0x7fff001fed72 = t152;
    *(uint8_t*)0x7fff001fed71 = t153;
    *(uint64_t*)0x7fff001fed70 = v3926;

    // 0x140076482: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t154;
    *(uint8_t*)0x7fff001fed66 = t155;
    *(uint8_t*)0x7fff001fed65 = t156;
    *(uint8_t*)0x7fff001fed64 = t157;
    *(uint8_t*)0x7fff001fed63 = t158;
    *(uint8_t*)0x7fff001fed62 = t159;
    *(uint8_t*)0x7fff001fed61 = t160;
    *(uint64_t*)0x7fff001fed60 = v3939;

    // 0x140076491: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t161;
    *(uint8_t*)0x7fff001fed5e = t162;
    *(uint8_t*)0x7fff001fed5d = t163;
    *(uint8_t*)0x7fff001fed5c = t164;
    *(uint8_t*)0x7fff001fed5b = t165;
    *(uint8_t*)0x7fff001fed5a = t166;
    *(uint8_t*)0x7fff001fed59 = t167;
    *(uint64_t*)0x7fff001fed58 = v3952;

    // 0x1400764a0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3965;

    // 0x1400764af: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3978;

    // 0x1400764be: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t168;
    *(uint8_t*)0x7fff001fed46 = t169;
    *(uint8_t*)0x7fff001fed45 = t170;
    *(uint8_t*)0x7fff001fed44 = t171;
    *(uint8_t*)0x7fff001fed43 = t172;
    *(uint8_t*)0x7fff001fed42 = t173;
    *(uint8_t*)0x7fff001fed41 = t174;
    *(uint64_t*)0x7fff001fed40 = v3991;

    // 0x1400764cd: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4004;

    // 0x1400764dc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4017;

    // 0x1400764f5: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v4034;

    // 0x14007650f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x345fe2d1920e63ff;

    // 0x14007651d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4084;

    // 0x140076525: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4097;

    // 0x140076561: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4156;

    // 0x14007659c: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4238;

    // 0x1400765ab: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4257;

    // 0x1400765cd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2400de02d9c5b9e2;

    // 0x1400765d3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140076612: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x975f051a35bb214c;

    // 0x140076626: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4110;

    // 0x14007665e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x550911ae49149192;

    // 0x14007667c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4501;

    // 0x14007669e: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x31;
    *(uint8_t*)0x7fff001fee16 = 0x96;
    *(uint8_t*)0x7fff001fee15 = 0xeb;
    *(uint8_t*)0x7fff001fee14 = 0x79;
    *(uint8_t*)0x7fff001fee13 = 0x7c;
    *(uint8_t*)0x7fff001fee12 = 0x40;
    *(uint8_t*)0x7fff001fee11 = 0x59;
    *(uint64_t*)0x7fff001fee10 = v4524;

    // 0x140076702: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4647;

    // 0x14007670c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x78;
    *(uint8_t*)0x7fff001fee0e = 0xfc;
    *(uint8_t*)0x7fff001fee0d = 0xd3;
    *(uint8_t*)0x7fff001fee0c = 0xc7;
    *(uint8_t*)0x7fff001fee0b = 0x4;
    *(uint8_t*)0x7fff001fee0a = 0x41;
    *(uint8_t*)0x7fff001fee09 = 0x6a;
    *(uint64_t*)0x7fff001fee08 = v4671;

    // 0x140076745: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0xfc;
    *(uint8_t*)0x7fff001fee45 = 0xd3;
    *(uint8_t*)0x7fff001fee44 = 0xc7;
    *(uint8_t*)0x7fff001fee43 = 0x4;
    *(uint8_t*)0x7fff001fee42 = 0x41;
    *(uint8_t*)0x7fff001fee41 = 0x6a;
    *(uint64_t*)0x7fff001fee40 = v4679;

    // 0x140076749: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t175;
    *(uint8_t*)0x7fff001fee4e = t176;
    *(uint8_t*)0x7fff001fee4d = t177;
    *(uint8_t*)0x7fff001fee4c = t178;
    *(uint8_t*)0x7fff001fee4b = t179;
    *(uint8_t*)0x7fff001fee4a = t180;
    *(uint8_t*)0x7fff001fee49 = t181;
    *(uint64_t*)0x7fff001fee48 = v4751;

    // 0x1400767a4: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v4858;

    // 0x1400767a9: mov qword ptr [r12 + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v4866;

    // 0x1400767bf: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v4910;

    // 0x1400767d5: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t182;
    *(uint8_t*)0x7fff001fee96 = t183;
    *(uint8_t*)0x7fff001fee95 = t184;
    *(uint8_t*)0x7fff001fee94 = t185;
    *(uint8_t*)0x7fff001fee93 = t186;
    *(uint8_t*)0x7fff001fee92 = t187;
    *(uint8_t*)0x7fff001fee91 = t188;
    *(uint64_t*)0x7fff001fee90 = v4943;

    // 0x1400767eb: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t189;
    *(uint8_t*)0x7fff001feece = t190;
    *(uint8_t*)0x7fff001feecd = t191;
    *(uint8_t*)0x7fff001feecc = t192;
    *(uint8_t*)0x7fff001feecb = t193;
    *(uint8_t*)0x7fff001feeca = t194;
    *(uint8_t*)0x7fff001feec9 = t195;
    *(uint64_t*)0x7fff001feec8 = v4976;

    // 0x140076805: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5001;

    // 0x140076829: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5032;

    // 0x140076846: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t196;
    *(uint8_t*)0x7fff001fef3e = t197;
    *(uint8_t*)0x7fff001fef3d = t198;
    *(uint8_t*)0x7fff001fef3c = t199;
    *(uint8_t*)0x7fff001fef3b = t200;
    *(uint8_t*)0x7fff001fef3a = t201;
    *(uint8_t*)0x7fff001fef39 = t202;
    *(uint64_t*)0x7fff001fef38 = v5067;

    // 0x140076866: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
    *(uint64_t*)0x7fff001fef60 = v5102;

    // 0x140076894: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t210;
    *(uint8_t*)0x7fff001fef96 = t211;
    *(uint8_t*)0x7fff001fef95 = t212;
    *(uint8_t*)0x7fff001fef94 = t213;
    *(uint8_t*)0x7fff001fef93 = t214;
    *(uint8_t*)0x7fff001fef92 = t215;
    *(uint8_t*)0x7fff001fef91 = t216;
    *(uint64_t*)0x7fff001fef90 = v5167;

    // 0x1400768b1: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t217;
    *(uint8_t*)0x7fff001fef9e = t218;
    *(uint8_t*)0x7fff001fef9d = t219;
    *(uint8_t*)0x7fff001fef9c = t220;
    *(uint8_t*)0x7fff001fef9b = t221;
    *(uint8_t*)0x7fff001fef9a = t222;
    *(uint8_t*)0x7fff001fef99 = t223;
    *(uint64_t*)0x7fff001fef98 = v5202;

    // 0x1400768fd: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v5268;

    // 0x140076905: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v5276;

    // 0x14007694f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x1;
    *(uint64_t*)0x7fff001fefb0 = v5360;

    // 0x14007699e: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v5428;

    // 0x1400769a6: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v5436;

    // 0x1400769c3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0x69;
    *(uint8_t*)0x7fff001fefdd = 0x14;
    *(uint8_t*)0x7fff001fefdc = 0x86;
    *(uint8_t*)0x7fff001fefdb = 0x83;
    *(uint8_t*)0x7fff001fefda = 0xbf;
    *(uint8_t*)0x7fff001fefd9 = 0xa6;
    *(uint64_t*)0x7fff001fefd8 = v5474;

    // 0x140076a0d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5548;

    // 0x140076a41: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v5601;

    // 0x140450371: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x140450376;

    // 0x14045037e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x140450382;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t224;
    *(uint8_t*)0x7fff001feff6 = t225;
    *(uint8_t*)0x7fff001feff5 = t226;
    *(uint8_t*)0x7fff001feff4 = t227;
    *(uint8_t*)0x7fff001feff3 = t228;
    *(uint8_t*)0x7fff001feff2 = t229;
    *(uint8_t*)0x7fff001feff1 = t230;
    *(uint64_t*)0x7fff001feff0 = v5726;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t231;
    *(uint8_t*)0x7fff001fefee = t232;
    *(uint8_t*)0x7fff001fefed = t233;
    *(uint8_t*)0x7fff001fefec = t234;
    *(uint8_t*)0x7fff001fefeb = t235;
    *(uint8_t*)0x7fff001fefea = t236;
    *(uint8_t*)0x7fff001fefe9 = t237;
    *(uint64_t*)0x7fff001fefe8 = v5758;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t238;
    *(uint8_t*)0x7fff001fefe6 = t239;
    *(uint8_t*)0x7fff001fefe5 = t240;
    *(uint8_t*)0x7fff001fefe4 = t241;
    *(uint8_t*)0x7fff001fefe3 = t242;
    *(uint8_t*)0x7fff001fefe2 = t243;
    *(uint8_t*)0x7fff001fefe1 = t244;
    *(uint64_t*)0x7fff001fefe0 = v5756;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x91dcbf3873a85f08: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t245;
    *(uint8_t*)0xfd93852032647c2a = t245;

    // 0x91dcbf3873a85f0a: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t246;
    *(uint8_t*)0xfd93852032647c2a = t246;

    // 0x91dcbf3873a85f0c: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t247;
    *(uint8_t*)0xfd93852032647c2a = t247;

    // 0x91dcbf3873a85f0e: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t248;
    *(uint8_t*)0xfd93852032647c2a = t248;

    // 0x91dcbf3873a85f10: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t249;
    *(uint8_t*)0xfd93852032647c2a = t249;

    // 0x91dcbf3873a85f12: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t250;
    *(uint8_t*)0xfd93852032647c2a = t250;

    // 0x91dcbf3873a85f14: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t251;
    *(uint8_t*)0xfd93852032647c2a = t251;

    // 0x91dcbf3873a85f16: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t252;
    *(uint8_t*)0xfd93852032647c2a = t252;

    // 0x91dcbf3873a85f18: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t253;
    *(uint8_t*)0xfd93852032647c2a = t253;

    // 0x91dcbf3873a85f1a: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t254;
    *(uint8_t*)0xfd93852032647c2a = t254;

    // 0x91dcbf3873a85f1c: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t255;
    *(uint8_t*)0xfd93852032647c2a = t255;

    // 0x91dcbf3873a85f1e: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t256;
    *(uint8_t*)0xfd93852032647c2a = t256;

    // 0x91dcbf3873a85f20: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t257;
    *(uint8_t*)0xfd93852032647c2a = t257;

    // 0x91dcbf3873a85f22: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t258;
    *(uint8_t*)0xfd93852032647c2a = t258;

    // 0x91dcbf3873a85f24: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t259;
    *(uint8_t*)0xfd93852032647c2a = t259;

    // 0x91dcbf3873a85f26: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t260;
    *(uint8_t*)0xfd93852032647c2a = t260;

    // 0x91dcbf3873a85f28: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t261;
    *(uint8_t*)0xfd93852032647c2a = t261;

    // 0x91dcbf3873a85f2a: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t262;
    *(uint8_t*)0xfd93852032647c2a = t262;

    // 0x91dcbf3873a85f2c: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t263;
    *(uint8_t*)0xfd93852032647c2a = t263;

    // 0x91dcbf3873a85f2e: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t264;
    *(uint8_t*)0xfd93852032647c2a = t264;

    // 0x91dcbf3873a85f30: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t265;
    *(uint8_t*)0xfd93852032647c2a = t265;

    // 0x91dcbf3873a85f32: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t266;
    *(uint8_t*)0xfd93852032647c2a = t266;

    // 0x91dcbf3873a85f34: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t267;
    *(uint8_t*)0xfd93852032647c2a = t267;

    // 0x91dcbf3873a85f36: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t268;
    *(uint8_t*)0xfd93852032647c2a = t268;

    // 0x91dcbf3873a85f38: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t269;
    *(uint8_t*)0xfd93852032647c2a = t269;

    // 0x91dcbf3873a85f3a: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t270;
    *(uint8_t*)0xfd93852032647c2a = t270;

    // 0x91dcbf3873a85f3c: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t271;
    *(uint8_t*)0xfd93852032647c2a = t271;

    // 0x91dcbf3873a85f3e: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t272;
    *(uint8_t*)0xfd93852032647c2a = t272;

    // 0x91dcbf3873a85f40: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t273;
    *(uint8_t*)0xfd93852032647c2a = t273;

    // 0x91dcbf3873a85f42: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t274;
    *(uint8_t*)0xfd93852032647c2a = t274;

    // 0x91dcbf3873a85f44: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t275;
    *(uint8_t*)0xfd93852032647c2a = t275;

    // 0x91dcbf3873a85f46: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t276;
    *(uint8_t*)0xfd93852032647c2a = t276;

    // 0x91dcbf3873a85f48: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t277;
    *(uint8_t*)0xfd93852032647c2a = t277;

    // 0x91dcbf3873a85f4a: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t278;
    *(uint8_t*)0xfd93852032647c2a = t278;

    // 0x91dcbf3873a85f4c: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t279;
    *(uint8_t*)0xfd93852032647c2a = t279;

    // 0x91dcbf3873a85f4e: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t280;
    *(uint8_t*)0xfd93852032647c2a = t280;

    // 0x91dcbf3873a85f50: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t281;
    *(uint8_t*)0xfd93852032647c2a = t281;

    // 0x91dcbf3873a85f52: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t282;
    *(uint8_t*)0xfd93852032647c2a = t282;

    // 0x91dcbf3873a85f54: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t283;
    *(uint8_t*)0xfd93852032647c2a = t283;

    // 0x91dcbf3873a85f56: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t284;
    *(uint8_t*)0xfd93852032647c2a = t284;

    // 0x91dcbf3873a85f58: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t285;
    *(uint8_t*)0xfd93852032647c2a = t285;

    // 0x91dcbf3873a85f5a: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t286;
    *(uint8_t*)0xfd93852032647c2a = t286;

    // 0x91dcbf3873a85f5c: add byte ptr [rax], al
    *(uint8_t*)0xfd93852032647c2a = t287;
    *(uint8_t*)0xfd93852032647c2a = t287;
```
