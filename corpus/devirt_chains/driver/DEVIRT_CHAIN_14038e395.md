# Devirtualized pseudocode — chain driver_14038e395

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038e395` |
| seed | `0x39443995c241e97e` |
| insns_emulated | `3189` |
| expected_insns | `689` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x51367a0d014b85b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 681 |
| raw mem_writes | 5883 |
| stmts after lifting | 1826 |
| constant-only writes before fold | 1123 |
| constant-only writes after fold  | 1123 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 506 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0xaecf0d5b8c861de0
   rcx = 0x6b2adac29b590970
   rdx = 0x51367a0d014a585
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x51367a0d014b85d
```

## CSE common sub-expressions

```
    t1 = (v2835 - v2850)
    t2 = (v2992 & v2900)
    t3 = (v4784 ^ v4792)
    t4 = (v4792 - v4812)
    t5 = -(v4840)
    t6 = (v4854 + v2996)
    t7 = (v4963 * v4840)
    t8 = -(v5057)
    t9 = (v5098 + v5107)
   t10 = (v5151 * v5158)
   t11 = (v5160 + v5107)
   t12 = (v5158 + v5107)
   t13 = (v2805 - v4828)
   t14 = (v5359 - v4828)
   t15 = (v5390 + v5382)
   t16 = (v5447 - v5440)
   t17 = (v5457 + v5449)
   t18 = (v5534 - v5530)
   t19 = (v5550 + v5542)
   t20 = (v5530 + v5440)
   t21 = (v5568 + v5560)
   t22 = -(v5605)
   t23 = (v5607 + v5478)
   t24 = (v5657 + v5673)
   t25 = concat(extract<63:8>(v5687), 0x1)
   t26 = zext<?>(v5733)
   t27 = (v5478 - v5865)
   t28 = (v5867 + v5875)
   t29 = (v5969 + v5107)
   t30 = (v6037 + v6029)
   t31 = (v6349 * v6347)
   t32 = (v6355 >> 0x20)
   t33 = (v6364 >> 0x3c)
   t34 = (v6357 >> (zext<64>(extract<7:0>(v6366)) & 0x3f))
   t35 = (v6373 ^ v6351)
   t36 = (v6380 * v6347)
   t37 = (v6387 ^ v6291)
   t38 = concat(extract<63:8>(v6285), 0x0)
   t39 = (v6402 * v6391)
   t40 = (v6408 ^ v6291)
   t41 = (v6410 ^ v6404)
   t42 = (v6424 * v6391)
   t43 = (v6430 - v6426)
   t44 = extract<63:56>(v2048)
   t45 = extract<55:48>(v2048)
   t46 = extract<47:40>(v2048)
   t47 = extract<39:32>(v2048)
   t48 = extract<31:24>(v2048)
   t49 = extract<23:16>(v2048)
   t50 = extract<15:8>(v2048)
   t51 = extract<63:56>(v2050)
   t52 = extract<55:48>(v2050)
   t53 = extract<47:40>(v2050)
   t54 = extract<39:32>(v2050)
   t55 = extract<31:24>(v2050)
   t56 = extract<23:16>(v2050)
   t57 = extract<15:8>(v2050)
   t58 = extract<63:56>(v2054)
   t59 = extract<55:48>(v2054)
   t60 = extract<47:40>(v2054)
   t61 = extract<39:32>(v2054)
   t62 = extract<31:24>(v2054)
   t63 = extract<23:16>(v2054)
   t64 = extract<15:8>(v2054)
   t65 = extract<63:56>(v2058)
   t66 = extract<55:48>(v2058)
   t67 = extract<47:40>(v2058)
   t68 = extract<39:32>(v2058)
   t69 = extract<31:24>(v2058)
   t70 = extract<23:16>(v2058)
   t71 = extract<15:8>(v2058)
   t72 = extract<63:56>(v2056)
   t73 = extract<55:48>(v2056)
   t74 = extract<47:40>(v2056)
   t75 = extract<39:32>(v2056)
   t76 = extract<31:24>(v2056)
   t77 = extract<23:16>(v2056)
   t78 = extract<15:8>(v2056)
   t79 = extract<63:56>(v2051)
   t80 = extract<55:48>(v2051)
   t81 = extract<47:40>(v2051)
   t82 = extract<39:32>(v2051)
   t83 = extract<31:24>(v2051)
   t84 = extract<23:16>(v2051)
   t85 = extract<15:8>(v2051)
   t86 = extract<63:56>(v2053)
   t87 = extract<55:48>(v2053)
   t88 = extract<47:40>(v2053)
   t89 = extract<39:32>(v2053)
   t90 = extract<31:24>(v2053)
   t91 = extract<23:16>(v2053)
   t92 = extract<15:8>(v2053)
   t93 = extract<63:56>(v2055)
   t94 = extract<55:48>(v2055)
   t95 = extract<47:40>(v2055)
   t96 = extract<39:32>(v2055)
   t97 = extract<31:24>(v2055)
   t98 = extract<23:16>(v2055)
   t99 = extract<15:8>(v2055)
  t100 = extract<63:56>(v2057)
  t101 = extract<55:48>(v2057)
  t102 = extract<47:40>(v2057)
  t103 = extract<39:32>(v2057)
  t104 = extract<31:24>(v2057)
  t105 = extract<23:16>(v2057)
  t106 = extract<15:8>(v2057)
  t107 = extract<63:56>(v2403)
  t108 = extract<55:48>(v2403)
  t109 = extract<47:40>(v2403)
  t110 = extract<39:32>(v2403)
  t111 = extract<31:24>(v2403)
  t112 = extract<23:16>(v2403)
  t113 = extract<15:8>(v2403)
  t114 = extract<63:56>(v2059)
  t115 = extract<55:48>(v2059)
  t116 = extract<47:40>(v2059)
  t117 = extract<39:32>(v2059)
  t118 = extract<31:24>(v2059)
  t119 = extract<23:16>(v2059)
  t120 = extract<15:8>(v2059)
  t121 = extract<63:56>(v2049)
  t122 = extract<55:48>(v2049)
  t123 = extract<47:40>(v2049)
  t124 = extract<39:32>(v2049)
  t125 = extract<31:24>(v2049)
  t126 = extract<23:16>(v2049)
  t127 = extract<15:8>(v2049)
  t128 = extract<63:56>(v2805)
  t129 = extract<55:48>(v2805)
  t130 = extract<47:40>(v2805)
  t131 = extract<39:32>(v2805)
  t132 = extract<31:24>(v2805)
  t133 = extract<23:16>(v2805)
  t134 = extract<15:8>(v2805)
  t135 = extract<63:56>(v2818)
  t136 = extract<55:48>(v2818)
  t137 = extract<47:40>(v2818)
  t138 = extract<39:32>(v2818)
  t139 = extract<31:24>(v2818)
  t140 = extract<23:16>(v2818)
  t141 = extract<15:8>(v2818)
  t142 = extract<63:56>(v2835)
  t143 = extract<55:48>(v2835)
  t144 = extract<47:40>(v2835)
  t145 = extract<39:32>(v2835)
  t146 = extract<31:24>(v2835)
  t147 = extract<23:16>(v2835)
  t148 = extract<15:8>(v2835)
  t149 = extract<63:56>(v2919)
  t150 = extract<55:48>(v2919)
  t151 = extract<47:40>(v2919)
  t152 = extract<39:32>(v2919)
  t153 = extract<31:24>(v2919)
  t154 = extract<23:16>(v2919)
  t155 = extract<15:8>(v2919)
  t156 = extract<63:56>(v2940)
  t157 = extract<55:48>(v2940)
  t158 = extract<47:40>(v2940)
  t159 = extract<39:32>(v2940)
  t160 = extract<31:24>(v2940)
  t161 = extract<23:16>(v2940)
  t162 = extract<15:8>(v2940)
  t163 = extract<63:56>(v2953)
  t164 = extract<55:48>(v2953)
  t165 = extract<47:40>(v2953)
  t166 = extract<39:32>(v2953)
  t167 = extract<31:24>(v2953)
  t168 = extract<23:16>(v2953)
  t169 = extract<15:8>(v2953)
  t170 = extract<63:56>(v2966)
  t171 = extract<55:48>(v2966)
  t172 = extract<47:40>(v2966)
  t173 = extract<39:32>(v2966)
  t174 = extract<31:24>(v2966)
  t175 = extract<23:16>(v2966)
  t176 = extract<15:8>(v2966)
  t177 = extract<63:56>(v2979)
  t178 = extract<55:48>(v2979)
  t179 = extract<47:40>(v2979)
  t180 = extract<39:32>(v2979)
  t181 = extract<31:24>(v2979)
  t182 = extract<23:16>(v2979)
  t183 = extract<15:8>(v2979)
  t184 = extract<63:56>(v2996)
  t185 = extract<55:48>(v2996)
  t186 = extract<47:40>(v2996)
  t187 = extract<39:32>(v2996)
  t188 = extract<31:24>(v2996)
  t189 = extract<23:16>(v2996)
  t190 = extract<15:8>(v2996)
  t191 = extract<63:56>(v4794)
  t192 = extract<55:48>(v4794)
  t193 = extract<47:40>(v4794)
  t194 = extract<39:32>(v4794)
  t195 = extract<31:24>(v4794)
  t196 = extract<23:16>(v4794)
  t197 = extract<15:8>(v4794)
  t198 = extract<63:56>((v2805 - v4828))
  t199 = extract<55:48>((v2805 - v4828))
  t200 = extract<47:40>((v2805 - v4828))
  t201 = extract<39:32>((v2805 - v4828))
  t202 = extract<31:24>((v2805 - v4828))
  t203 = extract<23:16>((v2805 - v4828))
  t204 = extract<15:8>((v2805 - v4828))
  t205 = extract<63:56>(v5107)
  t206 = extract<55:48>(v5107)
  t207 = extract<47:40>(v5107)
  t208 = extract<39:32>(v5107)
  t209 = extract<31:24>(v5107)
  t210 = extract<23:16>(v5107)
  t211 = extract<15:8>(v5107)
  t212 = extract<63:56>(v5404)
  t213 = extract<55:48>(v5404)
  t214 = extract<47:40>(v5404)
  t215 = extract<39:32>(v5404)
  t216 = extract<31:24>(v5404)
  t217 = extract<23:16>(v5404)
  t218 = extract<15:8>(v5404)
  t219 = extract<63:56>(v5584)
  t220 = extract<55:48>(v5584)
  t221 = extract<47:40>(v5584)
  t222 = extract<39:32>(v5584)
  t223 = extract<31:24>(v5584)
  t224 = extract<23:16>(v5584)
  t225 = extract<15:8>(v5584)
  t226 = extract<63:56>(v5687)
  t227 = extract<55:48>(v5687)
  t228 = extract<47:40>(v5687)
  t229 = extract<39:32>(v5687)
  t230 = extract<31:24>(v5687)
  t231 = extract<23:16>(v5687)
  t232 = extract<15:8>(v5687)
  t233 = extract<31:0>(v5726)
  t234 = extract<63:56>(v5889)
  t235 = extract<55:48>(v5889)
  t236 = extract<47:40>(v5889)
  t237 = extract<39:32>(v5889)
  t238 = extract<31:24>(v5889)
  t239 = extract<23:16>(v5889)
  t240 = extract<15:8>(v5889)
  t241 = extract<63:56>(v6051)
  t242 = extract<55:48>(v6051)
  t243 = extract<47:40>(v6051)
  t244 = extract<39:32>(v6051)
  t245 = extract<31:24>(v6051)
  t246 = extract<23:16>(v6051)
  t247 = extract<15:8>(v6051)
  t248 = extract<63:56>(v6255)
  t249 = extract<55:48>(v6255)
  t250 = extract<47:40>(v6255)
  t251 = extract<39:32>(v6255)
  t252 = extract<31:24>(v6255)
  t253 = extract<23:16>(v6255)
  t254 = extract<15:8>(v6255)
  t255 = extract<63:56>(v6285)
  t256 = extract<55:48>(v6285)
  t257 = extract<47:40>(v6285)
  t258 = extract<39:32>(v6285)
  t259 = extract<31:24>(v6285)
  t260 = extract<23:16>(v6285)
  t261 = extract<15:8>(v6285)
  t262 = extract<7:0>(v6426)
  t263 = (0x2 * extract<7:0>(v6426))
  t264 = (0x3 * extract<7:0>(v6426))
  t265 = (0x4 * extract<7:0>(v6426))
  t266 = (0x5 * extract<7:0>(v6426))
  t267 = (0x6 * extract<7:0>(v6426))
  t268 = (0x7 * extract<7:0>(v6426))
  t269 = (0x8 * extract<7:0>(v6426))
  t270 = (0x9 * extract<7:0>(v6426))
  t271 = (0xa * extract<7:0>(v6426))
  t272 = (0xb * extract<7:0>(v6426))
  t273 = (0xc * extract<7:0>(v6426))
  t274 = (0xd * extract<7:0>(v6426))
  t275 = (0xe * extract<7:0>(v6426))
  t276 = (0xf * extract<7:0>(v6426))
  t277 = (0x10 * extract<7:0>(v6426))
  t278 = (0x11 * extract<7:0>(v6426))
  t279 = (0x12 * extract<7:0>(v6426))
  t280 = (0x13 * extract<7:0>(v6426))
  t281 = (0x14 * extract<7:0>(v6426))
  t282 = (0x15 * extract<7:0>(v6426))
  t283 = (0x16 * extract<7:0>(v6426))
  t284 = (0x17 * extract<7:0>(v6426))
  t285 = (0x18 * extract<7:0>(v6426))
  t286 = (0x19 * extract<7:0>(v6426))
  t287 = (0x1a * extract<7:0>(v6426))
  t288 = (0x1b * extract<7:0>(v6426))
  t289 = (0x1c * extract<7:0>(v6426))
  t290 = (0x1d * extract<7:0>(v6426))
  t291 = (0x1e * extract<7:0>(v6426))
  t292 = (0x1f * extract<7:0>(v6426))
  t293 = (0x20 * extract<7:0>(v6426))
  t294 = (0x21 * extract<7:0>(v6426))
  t295 = (0x22 * extract<7:0>(v6426))
  t296 = (0x23 * extract<7:0>(v6426))
  t297 = (0x24 * extract<7:0>(v6426))
  t298 = (0x25 * extract<7:0>(v6426))
  t299 = (0x26 * extract<7:0>(v6426))
  t300 = (0x27 * extract<7:0>(v6426))
  t301 = (0x28 * extract<7:0>(v6426))
  t302 = (0x29 * extract<7:0>(v6426))
  t303 = (0x2a * extract<7:0>(v6426))
  t304 = (0x2b * extract<7:0>(v6426))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bc4799: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14107763b: mov rbp, rsp
    rbp = v2770;

    // 0x141077645: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141077650: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141077659: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141077665: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14107766d: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141077675: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141077681: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141077690: sub rcx, rax
    rcx = t1;

    // 0x1410776a6: mov r8, rdi
    r8 = v2877;

    // 0x1410776ca: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1410776da: mov r14, r8
    r14 = v2879;

    // 0x1410776dd: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1410776e5: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1410776f4: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141077703: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14107770f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14107771b: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141077727: and rdx, rdi
    rdx = t2;

    // 0x1410777b2: add r9, rdi
    r9 = v3138;

    // 0x1410777c9: sub rcx, r9
    rcx = v3180;

    // 0x1410777dc: add rax, r9
    rax = v3206;

    // 0x1410777e7: add rax, rdi
    rax = v3214;

    // 0x14107781c: mov rdi, r13
    rdi = v2994;

    // 0x141077822: mov r11, r10
    r11 = v2833;

    // 0x14107782c: add r10, r9
    r10 = v2833;

    // 0x141077842: add rcx, r9
    rcx = v3345;

    // 0x141077856: add r9, r10
    r9 = v3363;

    // 0x141077863: mov rdi, r8
    rdi = v2938;

    // 0x141077866: xor rdi, r10
    rdi = v3383;

    // 0x14107786d: mov rcx, rdi
    rcx = v3394;

    // 0x141077874: mov r11, rdi
    r11 = v3394;

    // 0x141077881: mov r14, r11
    r14 = v3423;

    // 0x14107788e: mov rbx, r8
    rbx = v2938;

    // 0x141077891: xor rbx, r11
    rbx = v3432;

    // 0x141077898: mov rcx, rbx
    rcx = v3443;

    // 0x14107789f: mov rdi, rbx
    rdi = v3443;

    // 0x1410778be: mov r11, r8
    r11 = v2938;

    // 0x1410778c1: xor r11, r10
    r11 = v3487;

    // 0x1410778c8: mov rcx, r11
    rcx = v3498;

    // 0x1410778cf: mov rbx, r11
    rbx = v3498;

    // 0x141077915: mov r14, r8
    r14 = v2938;

    // 0x141077918: xor r14, rbx
    r14 = v3586;

    // 0x14107791f: mov rcx, r14
    rcx = v3597;

    // 0x141077926: mov r15, r14
    r15 = v3597;

    // 0x14107796b: mov r11, r8
    r11 = v2938;

    // 0x14107796e: xor r11, r9
    r11 = v3686;

    // 0x141077975: mov rcx, r11
    rcx = v3697;

    // 0x14107797c: mov r14, r11
    r14 = v3697;

    // 0x1410779c2: sub rbx, r10
    rbx = v3793;

    // 0x1410779d0: add rbx, r10
    rbx = v3780;

    // 0x1410779dd: mov r10, r8
    r10 = v2938;

    // 0x1410779e0: xor r10, rdi
    r10 = v3828;

    // 0x1410779e7: mov rcx, r10
    rcx = v3839;

    // 0x1410779ee: mov r9, r10
    r9 = v3839;

    // 0x1410779f5: shr r9, cl
    r9 = v3854;

    // 0x141077a02: mov r14, r8
    r14 = v2938;

    // 0x141077a05: xor r14, r11
    r14 = v3868;

    // 0x141077a0c: mov rcx, r14
    rcx = v3879;

    // 0x141077a13: mov r15, r14
    r15 = v3879;

    // 0x141077a45: mov r11, r8
    r11 = v2938;

    // 0x141077a48: xor r11, rdi
    r11 = v3946;

    // 0x141077a4f: mov rcx, r11
    rcx = v3957;

    // 0x141077a56: mov r14, r11
    r14 = v3957;

    // 0x141077a8c: sub rdi, rbx
    rdi = v4033;

    // 0x141077aa4: mov r11, r8
    r11 = v2938;

    // 0x141077aae: xor r11, r10
    r11 = v4056;

    // 0x141077ab5: mov rcx, r11
    rcx = v4078;

    // 0x141077abc: mov r14, r11
    r14 = v4078;

    // 0x141077ae5: mov r14, rdx
    r14 = v4149;

    // 0x141077af2: xor r8, rdx
    r8 = v4153;

    // 0x141077af9: mov rcx, r8
    rcx = v4162;

    // 0x141077b00: mov r10, r8
    r10 = v4162;

    // 0x141077b11: mov rax, r14
    rax = v4193;

    // 0x141077b25: sub r10, rbx
    r10 = v4224;

    // 0x141077b28: sub r10, rdi
    r10 = v4231;

    // 0x141077b35: mov r11, r13
    r11 = v2994;

    // 0x141077b38: xor r11, r9
    r11 = v4247;

    // 0x141077b3f: mov rcx, r11
    rcx = v4258;

    // 0x141077b46: mov rsi, r11
    rsi = v4258;

    // 0x141077b4d: shr rsi, cl
    rsi = v4273;

    // 0x141077b6e: mov r10, r13
    r10 = v2994;

    // 0x141077b71: xor r10, r9
    r10 = v4308;

    // 0x141077b78: mov rcx, r10
    rcx = v4319;

    // 0x141077b7f: mov r14, r10
    r14 = v4319;

    // 0x141077baa: mov r10, r13
    r10 = v2994;

    // 0x141077bad: xor r10, r9
    r10 = v4375;

    // 0x141077bb4: mov rcx, r10
    rcx = v4386;

    // 0x141077bbb: mov r14, r10
    r14 = v4386;

    // 0x141077bc2: shr r14, cl
    r14 = v4401;

    // 0x141077be0: mov rax, qword ptr [rbp - 0x28]
    rax = v2936;

    // 0x141077be7: mov r8, qword ptr [rbp - 0x60]
    r8 = v2848;

    // 0x141077bf2: add r9, rbx
    r9 = v3820;

    // 0x141077bff: sub r10, r9
    r10 = v4469;

    // 0x141077c1f: mov r15, r13
    r15 = v2994;

    // 0x141077c22: xor r15, r14
    r15 = v4505;

    // 0x141077c29: mov rcx, r15
    rcx = v4516;

    // 0x141077c34: mov r12, r15
    r12 = v4516;

    // 0x141077c5f: mov r12, r14
    r12 = v4598;

    // 0x141077c6c: xor r13, r14
    r13 = v4602;

    // 0x141077c73: mov rcx, r13
    rcx = v4611;

    // 0x141077c7a: mov r15, r13
    r15 = v4611;

    // 0x141077c95: sub r15, rbx
    r15 = v4660;

    // 0x141077c98: sub r15, rdi
    r15 = v4667;

    // 0x141077c9b: sub r15, rdx
    r15 = v4675;

    // 0x141077c9e: sub r15, r10
    r15 = v4683;

    // 0x141077cae: add r9, qword ptr [rbp - 0x88]
    r9 = v2792;

    // 0x141077cb5: add r9, r10
    r9 = v4709;

    // 0x141077cc9: mov rdi, r12
    rdi = v4642;

    // 0x141077cd3: add rcx, rax
    rcx = v4727;

    // 0x141077ce4: mov r13, r8
    r13 = v4450;

    // 0x141077cf7: mov r9, qword ptr [rbp - 0x18]
    r9 = v2966;

    // 0x141077cfb: xor rcx, r9
    rcx = t3;

    // 0x141077d02: mov rax, qword ptr [rbp - 0x10]
    rax = v2835;

    // 0x141077d06: sub r9, rax
    r9 = t4;

    // 0x141077d09: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3803;

    // 0x141077d11: add r9, rax
    r9 = v4812;

    // 0x141077d14: mov r14, qword ptr [rbp - 0x30]
    r14 = v3762;

    // 0x141077d18: mov rax, r14
    rax = v4836;

    // 0x141077d1b: mov r12, qword ptr [rbp - 0x78]
    r12 = v2919;

    // 0x141077d31: mov rsi, r15
    rsi = v4848;

    // 0x141077d34: sub rsi, r12
    rsi = t5;

    // 0x141077d37: add rsi, qword ptr [rbp - 0x20]
    rsi = t6;

    // 0x141077d3b: mov rbx, rsi
    rbx = v4862;

    // 0x141077d3e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4479;

    // 0x141077d42: or rdi, rcx
    rdi = v4872;

    // 0x141077d49: or rcx, rdx
    rcx = v4822;

    // 0x141077d4c: or rcx, r14
    rcx = v4836;

    // 0x141077d6c: mov r10, r14
    r10 = v4836;

    // 0x141077d73: mov rsi, rax
    rsi = v4842;

    // 0x141077d8f: imul r11, r12
    r11 = t7;

    // 0x141077d93: sub r15, rbx
    r15 = v4848;

    // 0x141077d96: add r11, r15
    r11 = v4984;

    // 0x141077d99: mov r12, qword ptr [rbp - 0x70]
    r12 = v4020;

    // 0x141077da1: mov rax, r15
    rax = v4988;

    // 0x141077da4: sub rax, r11
    rax = v5010;

    // 0x141077da7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4193;

    // 0x141077db9: or rdi, rdx
    rdi = v5020;

    // 0x141077dc3: mov rdi, rdx
    rdi = v5020;

    // 0x141077dc6: mov rax, qword ptr [rbp - 0x58]
    rax = v4794;

    // 0x141077ddc: mov rbx, r10
    rbx = v5059;

    // 0x141077ded: mov r10, r13
    r10 = v4773;

    // 0x141077df9: mov r13, qword ptr [rbp - 0x48]
    r13 = v2900;

    // 0x141077e00: mov rcx, rdx
    rcx = v5065;

    // 0x141077e03: sub rcx, rax
    rcx = t8;

    // 0x141077e0d: add r13, rcx
    r13 = t9;

    // 0x141077e10: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3803;

    // 0x141077e1f: mov rax, qword ptr [rbp - 0x50]
    rax = v2979;

    // 0x141077e23: imul r8, rax
    r8 = t10;

    // 0x141077e27: add r8, rcx
    r8 = t11;

    // 0x141077e2a: sub r8, r13
    r8 = v5164;

    // 0x141077e31: add rax, rcx
    rax = t12;

    // 0x141077e34: sub rax, r13
    rax = v5184;

    // 0x141077e37: sub rax, r8
    rax = v5192;

    // 0x141077e5a: mov rax, qword ptr [rbp - 0x10]
    rax = v4927;

    // 0x141077e5e: add rcx, rax
    rcx = v5229;

    // 0x141077e69: sub rax, rcx
    rax = v5231;

    // 0x141077e6c: add r13, rax
    r13 = v5223;

    // 0x141077e7a: sub rax, r13
    rax = v5256;

    // 0x141077e8b: add rdx, rax
    rdx = v5306;

    // 0x141077e99: or rdi, r12
    rdi = v5004;

    // 0x141077ea0: mov rcx, qword ptr [rbp - 0x80]
    rcx = t13;

    // 0x141077eb2: mov r13, r10
    r13 = v5077;

    // 0x141077eb8: sub rax, r9
    rax = t14;

    // 0x141077ebb: add r9, rcx
    r9 = v4828;

    // 0x141077ebe: sub rax, rcx
    rax = v5366;

    // 0x141077ecb: add rcx, rax
    rcx = t15;

    // 0x141077ed3: add rcx, r9
    rcx = v5374;

    // 0x141077ed6: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x141077eda: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4752;

    // 0x141077ef2: mov rax, qword ptr [rbp - 0xf8]
    rax = v2818;

    // 0x141077ef9: sub rax, rdx
    rax = t16;

    // 0x141077f06: add rdi, rax
    rdi = t17;

    // 0x141077f48: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3040;

    // 0x141077f4f: or r12, r13
    r12 = v5514;

    // 0x141077f52: or r12, qword ptr [rbp - 0x20]
    r12 = v5516;

    // 0x141077f56: imul r12, rdi
    r12 = v5459;

    // 0x141077f5d: sub rax, r12
    rax = t18;

    // 0x141077f6a: add rdi, rax
    rdi = t19;

    // 0x141077f6d: add r12, rdx
    r12 = t20;

    // 0x141077f7a: add rax, r12
    rax = t21;

    // 0x141077f7d: mov r13, qword ptr [rbp - 0x18]
    r13 = v4874;

    // 0x141077f85: add rax, rdi
    rax = v5570;

    // 0x141077f88: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x141077f90: mov rax, qword ptr [rbp - 0x78]
    rax = v2919;

    // 0x141077f94: sub r15, rax
    r15 = t22;

    // 0x141077f97: add rsi, rax
    rsi = v5605;

    // 0x141077f9a: add rsi, qword ptr [rbp - 0x98]
    rsi = v5615;

    // 0x141077fa1: add r15, rcx
    r15 = t23;

    // 0x141077fa4: sub r15, r11
    r15 = v5631;

    // 0x141077fa7: add rsi, r11
    rsi = v5623;

    // 0x141077faa: mov rax, qword ptr [rbp - 0x90]
    rax = v5022;

    // 0x141077fb1: sub r15, rax
    r15 = v5639;

    // 0x141077fb4: add rsi, rax
    rsi = v5647;

    // 0x141077fc1: add r15, rax
    r15 = t24;

    // 0x141077fc8: add rsi, r15
    rsi = v5665;

    // 0x141077fd2: mov rax, rdx
    rax = v5592;

    // 0x141077fd5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3803;

    // 0x141077fdc: mov sil, byte ptr [rbp - 1]
    rsi = t25;

    // 0x141077fe0: or sil, byte ptr [rbp - 3]
    rsi = t25;

    // 0x141077fe4: or sil, dl
    rsi = t25;

    // 0x141077fe7: mov edi, esi
    rdi = t26;

    // 0x141077ff7: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2938;

    // 0x141078014: mov r15, rdi
    r15 = v5748;

    // 0x14107801b: add r15, rsi
    r15 = v5742;

    // 0x141078026: add r10, rsi
    r10 = v5487;

    // 0x14107803a: mov rsi, r12
    rsi = v5740;

    // 0x141078041: add rdx, rdi
    rdx = v5788;

    // 0x141078044: add rsi, rdi
    rsi = v5782;

    // 0x141078047: mov r10, qword ptr [rbp - 0x70]
    r10 = v4020;

    // 0x14107804f: add r15, rdx
    r15 = v5820;

    // 0x141078052: sub rsi, rdx
    rsi = v5810;

    // 0x14107805d: add rsi, r15
    rsi = v5824;

    // 0x141078060: mov rdi, rax
    rdi = v5706;

    // 0x14107806a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2940;

    // 0x141078071: sub rcx, rdx
    rcx = t27;

    // 0x14107807e: add rcx, rax
    rcx = t28;

    // 0x141078085: add rcx, rdx
    rcx = v5865;

    // 0x14107808f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4899;

    // 0x141078093: or rdx, qword ptr [rbp - 0x20]
    rdx = v5331;

    // 0x141078097: or rdx, qword ptr [rbp - 0xc0]
    rdx = v4642;

    // 0x1410780a1: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2953;

    // 0x1410780a8: sub rcx, rax
    rcx = v5926;

    // 0x1410780af: add rdx, rax
    rdx = v5924;

    // 0x1410780b9: mov r12, rdi
    r12 = v5852;

    // 0x1410780bc: add rbx, qword ptr [rbp - 0x58]
    rbx = v4794;

    // 0x1410780c7: add r9, qword ptr [rbp - 0xa8]
    r9 = t29;

    // 0x1410780ce: mov rax, qword ptr [rbp - 0x48]
    rax = v5136;

    // 0x1410780d2: add rbx, rax
    rbx = v5961;

    // 0x1410780d5: sub r9, rax
    r9 = v5977;

    // 0x1410780d8: add rbx, r8
    rbx = v5987;

    // 0x1410780db: sub r9, r8
    r9 = v5995;

    // 0x1410780de: mov rax, qword ptr [rbp - 0x50]
    rax = v5208;

    // 0x1410780e2: add rbx, rax
    rbx = v6003;

    // 0x1410780e5: sub r9, rax
    r9 = v6011;

    // 0x1410780f2: add rax, r9
    rax = t30;

    // 0x1410780f9: add rax, rbx
    rax = v6021;

    // 0x14107810d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3538;

    // 0x141078122: mov rdx, rcx
    rdx = v6086;

    // 0x141078132: add rcx, rax
    rcx = v6098;

    // 0x14107813c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5316;

    // 0x141078143: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5287;

    // 0x141078147: sub rdx, rcx
    rdx = v6127;

    // 0x141078154: add rax, rdx
    rax = v6137;

    // 0x14107815b: add r14, qword ptr [rbp - 0xe8]
    r14 = v2833;

    // 0x141078162: add r14, qword ptr [rbp - 0x30]
    r14 = v6151;

    // 0x141078166: add r14, qword ptr [rbp - 0xb8]
    r14 = v6159;

    // 0x14107816d: add r14, rcx
    r14 = v6167;

    // 0x141078170: add r14, rax
    r14 = v6175;

    // 0x14107818b: pop rbp
    rbp = v2057;

    // 0x14040d8db: mov rsp, r12
    rsp = v5959;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5404;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5584;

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
    r9 = v5687;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5844;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5889;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5940;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6051;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v6235;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v6291;

    // 0x14000fc5a: imul r9, r8
    r9 = t31;

    // 0x14000fc5e: mov r10, r9
    r10 = v6351;

    // 0x14000fc61: shr r10, 0x20
    r10 = t32;

    // 0x14000fc65: mov rcx, r9
    rcx = v6351;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t33;

    // 0x14000fc6c: shr r10, cl
    r10 = t34;

    // 0x14000fc6f: xor r10, r9
    r10 = t35;

    // 0x14000fc72: imul r10, r8
    r10 = t36;

    // 0x14000fc76: xor r10, rdx
    r10 = t37;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t38;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t39;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t40;

    // 0x14000fca0: xor rcx, rax
    rcx = t41;

    // 0x14000fcad: imul rax, r10
    rax = t42;

    // 0x14000fcb8: sub rdx, rax
    rdx = t43;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t44;
    *(uint8_t*)0x7fff001fee4e = t45;
    *(uint8_t*)0x7fff001fee4d = t46;
    *(uint8_t*)0x7fff001fee4c = t47;
    *(uint8_t*)0x7fff001fee4b = t48;
    *(uint8_t*)0x7fff001fee4a = t49;
    *(uint8_t*)0x7fff001fee49 = t50;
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
    *(uint8_t*)0x7fff001fee77 = t51;
    *(uint8_t*)0x7fff001fee76 = t52;
    *(uint8_t*)0x7fff001fee75 = t53;
    *(uint8_t*)0x7fff001fee74 = t54;
    *(uint8_t*)0x7fff001fee73 = t55;
    *(uint8_t*)0x7fff001fee72 = t56;
    *(uint8_t*)0x7fff001fee71 = t57;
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
    *(uint8_t*)0x7fff001fee97 = t58;
    *(uint8_t*)0x7fff001fee96 = t59;
    *(uint8_t*)0x7fff001fee95 = t60;
    *(uint8_t*)0x7fff001fee94 = t61;
    *(uint8_t*)0x7fff001fee93 = t62;
    *(uint8_t*)0x7fff001fee92 = t63;
    *(uint8_t*)0x7fff001fee91 = t64;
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
    *(uint8_t*)0x7fff001feecf = t65;
    *(uint8_t*)0x7fff001feece = t66;
    *(uint8_t*)0x7fff001feecd = t67;
    *(uint8_t*)0x7fff001feecc = t68;
    *(uint8_t*)0x7fff001feecb = t69;
    *(uint8_t*)0x7fff001feeca = t70;
    *(uint8_t*)0x7fff001feec9 = t71;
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
    *(uint8_t*)0x7fff001fee27 = t72;
    *(uint8_t*)0x7fff001fee26 = t73;
    *(uint8_t*)0x7fff001fee25 = t74;
    *(uint8_t*)0x7fff001fee24 = t75;
    *(uint8_t*)0x7fff001fee23 = t76;
    *(uint8_t*)0x7fff001fee22 = t77;
    *(uint8_t*)0x7fff001fee21 = t78;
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
    *(uint8_t*)0x7fff001fef2f = t79;
    *(uint8_t*)0x7fff001fef2e = t80;
    *(uint8_t*)0x7fff001fef2d = t81;
    *(uint8_t*)0x7fff001fef2c = t82;
    *(uint8_t*)0x7fff001fef2b = t83;
    *(uint8_t*)0x7fff001fef2a = t84;
    *(uint8_t*)0x7fff001fef29 = t85;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t86;
    *(uint8_t*)0x7fff001fef3e = t87;
    *(uint8_t*)0x7fff001fef3d = t88;
    *(uint8_t*)0x7fff001fef3c = t89;
    *(uint8_t*)0x7fff001fef3b = t90;
    *(uint8_t*)0x7fff001fef3a = t91;
    *(uint8_t*)0x7fff001fef39 = t92;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t93;
    *(uint8_t*)0x7fff001fef46 = t94;
    *(uint8_t*)0x7fff001fef45 = t95;
    *(uint8_t*)0x7fff001fef44 = t96;
    *(uint8_t*)0x7fff001fef43 = t97;
    *(uint8_t*)0x7fff001fef42 = t98;
    *(uint8_t*)0x7fff001fef41 = t99;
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
    *(uint8_t*)0x7fff001fef67 = t100;
    *(uint8_t*)0x7fff001fef66 = t101;
    *(uint8_t*)0x7fff001fef65 = t102;
    *(uint8_t*)0x7fff001fef64 = t103;
    *(uint8_t*)0x7fff001fef63 = t104;
    *(uint8_t*)0x7fff001fef62 = t105;
    *(uint8_t*)0x7fff001fef61 = t106;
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
    *(uint8_t*)0x7fff001fef97 = t107;
    *(uint8_t*)0x7fff001fef96 = t108;
    *(uint8_t*)0x7fff001fef95 = t109;
    *(uint8_t*)0x7fff001fef94 = t110;
    *(uint8_t*)0x7fff001fef93 = t111;
    *(uint8_t*)0x7fff001fef92 = t112;
    *(uint8_t*)0x7fff001fef91 = t113;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t114;
    *(uint8_t*)0x7fff001fef9e = t115;
    *(uint8_t*)0x7fff001fef9d = t116;
    *(uint8_t*)0x7fff001fef9c = t117;
    *(uint8_t*)0x7fff001fef9b = t118;
    *(uint8_t*)0x7fff001fef9a = t119;
    *(uint8_t*)0x7fff001fef99 = t120;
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
    *(uint8_t*)0x7fff001fefb7 = t121;
    *(uint8_t*)0x7fff001fefb6 = t122;
    *(uint8_t*)0x7fff001fefb5 = t123;
    *(uint8_t*)0x7fff001fefb4 = t124;
    *(uint8_t*)0x7fff001fefb3 = t125;
    *(uint8_t*)0x7fff001fefb2 = t126;
    *(uint8_t*)0x7fff001fefb1 = t127;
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

    // 0x14038e3ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bc47aa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bc47bb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14107763a: push rbp
    *(uint8_t*)0x7fff001fee37 = t100;
    *(uint8_t*)0x7fff001fee36 = t101;
    *(uint8_t*)0x7fff001fee35 = t102;
    *(uint8_t*)0x7fff001fee34 = t103;
    *(uint8_t*)0x7fff001fee33 = t104;
    *(uint8_t*)0x7fff001fee32 = t105;
    *(uint8_t*)0x7fff001fee31 = t106;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141077649: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xb6;
    *(uint8_t*)0x7fff001fedae = 0xc1;
    *(uint8_t*)0x7fff001fedad = 0x98;
    *(uint8_t*)0x7fff001fedac = 0xd;
    *(uint8_t*)0x7fff001fedab = 0x53;
    *(uint8_t*)0x7fff001fedaa = 0x76;
    *(uint8_t*)0x7fff001feda9 = 0x51;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141077655: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t128;
    *(uint8_t*)0x7fff001fedb6 = t129;
    *(uint8_t*)0x7fff001fedb5 = t130;
    *(uint8_t*)0x7fff001fedb4 = t131;
    *(uint8_t*)0x7fff001fedb3 = t132;
    *(uint8_t*)0x7fff001fedb2 = t133;
    *(uint8_t*)0x7fff001fedb1 = t134;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x14107765e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t135;
    *(uint8_t*)0x7fff001fed3e = t136;
    *(uint8_t*)0x7fff001fed3d = t137;
    *(uint8_t*)0x7fff001fed3c = t138;
    *(uint8_t*)0x7fff001fed3b = t139;
    *(uint8_t*)0x7fff001fed3a = t140;
    *(uint8_t*)0x7fff001fed39 = t141;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x14107767d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x14107769f: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x78eb186e9cd25144;

    // 0x1410776c6: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2900;

    // 0x1410776d2: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t149;
    *(uint8_t*)0x7fff001fedbe = t150;
    *(uint8_t*)0x7fff001fedbd = t151;
    *(uint8_t*)0x7fff001fedbc = t152;
    *(uint8_t*)0x7fff001fedbb = t153;
    *(uint8_t*)0x7fff001fedba = t154;
    *(uint8_t*)0x7fff001fedb9 = t155;
    *(uint64_t*)0x7fff001fedb8 = v2919;

    // 0x1410776ed: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t156;
    *(uint8_t*)0x7fff001fed36 = t157;
    *(uint8_t*)0x7fff001fed35 = t158;
    *(uint8_t*)0x7fff001fed34 = t159;
    *(uint8_t*)0x7fff001fed33 = t160;
    *(uint8_t*)0x7fff001fed32 = t161;
    *(uint8_t*)0x7fff001fed31 = t162;
    *(uint64_t*)0x7fff001fed30 = v2940;

    // 0x1410776fc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t163;
    *(uint8_t*)0x7fff001fed2e = t164;
    *(uint8_t*)0x7fff001fed2d = t165;
    *(uint8_t*)0x7fff001fed2c = t166;
    *(uint8_t*)0x7fff001fed2b = t167;
    *(uint8_t*)0x7fff001fed2a = t168;
    *(uint8_t*)0x7fff001fed29 = t169;
    *(uint64_t*)0x7fff001fed28 = v2953;

    // 0x14107770b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t170;
    *(uint8_t*)0x7fff001fee1e = t171;
    *(uint8_t*)0x7fff001fee1d = t172;
    *(uint8_t*)0x7fff001fee1c = t173;
    *(uint8_t*)0x7fff001fee1b = t174;
    *(uint8_t*)0x7fff001fee1a = t175;
    *(uint8_t*)0x7fff001fee19 = t176;
    *(uint64_t*)0x7fff001fee18 = v2966;

    // 0x141077717: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t177;
    *(uint8_t*)0x7fff001fede6 = t178;
    *(uint8_t*)0x7fff001fede5 = t179;
    *(uint8_t*)0x7fff001fede4 = t180;
    *(uint8_t*)0x7fff001fede3 = t181;
    *(uint8_t*)0x7fff001fede2 = t182;
    *(uint8_t*)0x7fff001fede1 = t183;
    *(uint64_t*)0x7fff001fede0 = v2979;

    // 0x14107772a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t184;
    *(uint8_t*)0x7fff001fee16 = t185;
    *(uint8_t*)0x7fff001fee15 = t186;
    *(uint8_t*)0x7fff001fee14 = t187;
    *(uint8_t*)0x7fff001fee13 = t188;
    *(uint8_t*)0x7fff001fee12 = t189;
    *(uint8_t*)0x7fff001fee11 = t190;
    *(uint64_t*)0x7fff001fee10 = v2996;

    // 0x141077747: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xab17dc7a9c1df5d7;

    // 0x14107774d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3040;

    // 0x141077760: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xab17dc7a9c1df5d8;

    // 0x141077773: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x1410777df: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2936;

    // 0x1410777f4: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x4d;
    *(uint8_t*)0x7fff001fedd6 = 0xec;
    *(uint8_t*)0x7fff001fedd5 = 0x3;
    *(uint8_t*)0x7fff001fedd4 = 0x66;
    *(uint8_t*)0x7fff001fedd3 = 0x7b;
    *(uint8_t*)0x7fff001fedd2 = 0x3b;
    *(uint8_t*)0x7fff001fedd1 = 0x23;
    *(uint64_t*)0x7fff001fedd0 = v2848;

    // 0x141077825: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2833;

    // 0x1410778e3: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x49;
    *(uint8_t*)0x7fff001fed5e = 0x40;
    *(uint8_t*)0x7fff001fed5d = 0xa1;
    *(uint8_t*)0x7fff001fed5c = 0x80;
    *(uint8_t*)0x7fff001fed5b = 0x6e;
    *(uint8_t*)0x7fff001fed5a = 0xcc;
    *(uint8_t*)0x7fff001fed59 = 0xc8;
    *(uint64_t*)0x7fff001fed58 = v3538;

    // 0x141077907: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14107793a: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v3375;

    // 0x141077955: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14107799a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2f04935a01c83568;

    // 0x1410779a5: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1410779ab: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3762;

    // 0x1410779c8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3803;

    // 0x141077a7e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4020;

    // 0x141077aa7: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2938;

    // 0x141077adf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb916554bf938de91;

    // 0x141077b14: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4193;

    // 0x141077c06: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4479;

    // 0x141077c30: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x141077c58: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc693aecc4b3a2ef1;

    // 0x141077ccc: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4642;

    // 0x141077cd6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xe1;
    *(uint8_t*)0x7fff001fee0e = 0x60;
    *(uint8_t*)0x7fff001fee0d = 0x52;
    *(uint8_t*)0x7fff001fee0c = 0xd7;
    *(uint8_t*)0x7fff001fee0b = 0xfb;
    *(uint8_t*)0x7fff001fee0a = 0xe;
    *(uint8_t*)0x7fff001fee09 = 0x2e;
    *(uint64_t*)0x7fff001fee08 = v4752;

    // 0x141077cfe: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t191;
    *(uint8_t*)0x7fff001fedde = t192;
    *(uint8_t*)0x7fff001feddd = t193;
    *(uint8_t*)0x7fff001feddc = t194;
    *(uint8_t*)0x7fff001feddb = t195;
    *(uint8_t*)0x7fff001fedda = t196;
    *(uint8_t*)0x7fff001fedd9 = t197;
    *(uint64_t*)0x7fff001fedd8 = v4794;

    // 0x141077d45: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4874;

    // 0x141077d4f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4899;

    // 0x141077d68: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4927;

    // 0x141077d6f: sub qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t198;
    *(uint8_t*)0x7fff001fedb6 = t199;
    *(uint8_t*)0x7fff001fedb5 = t200;
    *(uint8_t*)0x7fff001fedb4 = t201;
    *(uint8_t*)0x7fff001fedb3 = t202;
    *(uint8_t*)0x7fff001fedb2 = t203;
    *(uint8_t*)0x7fff001fedb1 = t204;
    *(uint64_t*)0x7fff001fedb0 = t13;

    // 0x141077d88: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4969;

    // 0x141077db2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5022;

    // 0x141077dbc: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5037;

    // 0x141077e06: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t205;
    *(uint8_t*)0x7fff001fed8e = t206;
    *(uint8_t*)0x7fff001fed8d = t207;
    *(uint8_t*)0x7fff001fed8c = t208;
    *(uint8_t*)0x7fff001fed8b = t209;
    *(uint8_t*)0x7fff001fed8a = t210;
    *(uint8_t*)0x7fff001fed89 = t211;
    *(uint64_t*)0x7fff001fed88 = v5107;

    // 0x141077e18: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5136;

    // 0x141077e3e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5208;

    // 0x141077e65: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5241;

    // 0x141077e73: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5272;

    // 0x141077e7d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5287;

    // 0x141077e92: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5316;

    // 0x141077e9c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5331;

    // 0x141077ede: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0xe1;
    *(uint8_t*)0x7fff001fee46 = 0x60;
    *(uint8_t*)0x7fff001fee45 = 0x52;
    *(uint8_t*)0x7fff001fee44 = 0xd7;
    *(uint8_t*)0x7fff001fee43 = 0xfb;
    *(uint8_t*)0x7fff001fee42 = 0xe;
    *(uint8_t*)0x7fff001fee41 = 0x2e;
    *(uint64_t*)0x7fff001fee40 = v5414;

    // 0x141077ee1: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
    *(uint64_t*)0x7fff001fee48 = v5404;

    // 0x141077f8c: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
    *(uint64_t*)0x7fff001fee70 = v5584;

    // 0x141077fcb: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t226;
    *(uint8_t*)0x7fff001fef2e = t227;
    *(uint8_t*)0x7fff001fef2d = t228;
    *(uint8_t*)0x7fff001fef2c = t229;
    *(uint8_t*)0x7fff001fef2b = t230;
    *(uint8_t*)0x7fff001fef2a = t231;
    *(uint8_t*)0x7fff001fef29 = t232;
    *(uint64_t*)0x7fff001fef28 = v5687;

    // 0x141077fe7: mov edi, esi
    *(bytes<0>*)<sym> = t233;

    // 0x141078063: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5844;

    // 0x141078088: mov qword ptr [rdi + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t234;
    *(uint8_t*)0x7fff001fef46 = t235;
    *(uint8_t*)0x7fff001fef45 = t236;
    *(uint8_t*)0x7fff001fef44 = t237;
    *(uint8_t*)0x7fff001fef43 = t238;
    *(uint8_t*)0x7fff001fef42 = t239;
    *(uint8_t*)0x7fff001fef41 = t240;
    *(uint64_t*)0x7fff001fef40 = v5889;

    // 0x1410780b2: mov qword ptr [rdi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v5940;

    // 0x1410780fc: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
    *(uint64_t*)0x7fff001fefb0 = v6051;

    // 0x141078135: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x98;
    *(uint8_t*)0x7fff001fefde = 0x99;
    *(uint8_t*)0x7fff001fefdd = 0x22;
    *(uint8_t*)0x7fff001fefdc = 0xc6;
    *(uint8_t*)0x7fff001fefdb = 0xaf;
    *(uint8_t*)0x7fff001fefda = 0xb4;
    *(uint8_t*)0x7fff001fefd9 = 0xf3;
    *(uint64_t*)0x7fff001fefd8 = v6106;

    // 0x14040d8de: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x14040d8e3;

    // 0x14040d8eb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x14040d8ef;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t248;
    *(uint8_t*)0x7fff001feff6 = t249;
    *(uint8_t*)0x7fff001feff5 = t250;
    *(uint8_t*)0x7fff001feff4 = t251;
    *(uint8_t*)0x7fff001feff3 = t252;
    *(uint8_t*)0x7fff001feff2 = t253;
    *(uint8_t*)0x7fff001feff1 = t254;
    *(uint64_t*)0x7fff001feff0 = v6255;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t255;
    *(uint8_t*)0x7fff001fefee = t256;
    *(uint8_t*)0x7fff001fefed = t257;
    *(uint8_t*)0x7fff001fefec = t258;
    *(uint8_t*)0x7fff001fefeb = t259;
    *(uint8_t*)0x7fff001fefea = t260;
    *(uint8_t*)0x7fff001fefe9 = t261;
    *(uint64_t*)0x7fff001fefe8 = v6285;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0x51367a0d014a585: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t262;
    *(uint8_t*)0xaecf0d5b8c861de0 = t262;

    // 0x51367a0d014a587: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t263;
    *(uint8_t*)0xaecf0d5b8c861de0 = t263;

    // 0x51367a0d014a589: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t264;
    *(uint8_t*)0xaecf0d5b8c861de0 = t264;

    // 0x51367a0d014a58b: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t265;
    *(uint8_t*)0xaecf0d5b8c861de0 = t265;

    // 0x51367a0d014a58d: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t266;
    *(uint8_t*)0xaecf0d5b8c861de0 = t266;

    // 0x51367a0d014a58f: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t267;
    *(uint8_t*)0xaecf0d5b8c861de0 = t267;

    // 0x51367a0d014a591: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t268;
    *(uint8_t*)0xaecf0d5b8c861de0 = t268;

    // 0x51367a0d014a593: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t269;
    *(uint8_t*)0xaecf0d5b8c861de0 = t269;

    // 0x51367a0d014a595: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t270;
    *(uint8_t*)0xaecf0d5b8c861de0 = t270;

    // 0x51367a0d014a597: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t271;
    *(uint8_t*)0xaecf0d5b8c861de0 = t271;

    // 0x51367a0d014a599: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t272;
    *(uint8_t*)0xaecf0d5b8c861de0 = t272;

    // 0x51367a0d014a59b: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t273;
    *(uint8_t*)0xaecf0d5b8c861de0 = t273;

    // 0x51367a0d014a59d: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t274;
    *(uint8_t*)0xaecf0d5b8c861de0 = t274;

    // 0x51367a0d014a59f: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t275;
    *(uint8_t*)0xaecf0d5b8c861de0 = t275;

    // 0x51367a0d014a5a1: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t276;
    *(uint8_t*)0xaecf0d5b8c861de0 = t276;

    // 0x51367a0d014a5a3: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t277;
    *(uint8_t*)0xaecf0d5b8c861de0 = t277;

    // 0x51367a0d014a5a5: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t278;
    *(uint8_t*)0xaecf0d5b8c861de0 = t278;

    // 0x51367a0d014a5a7: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t279;
    *(uint8_t*)0xaecf0d5b8c861de0 = t279;

    // 0x51367a0d014a5a9: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t280;
    *(uint8_t*)0xaecf0d5b8c861de0 = t280;

    // 0x51367a0d014a5ab: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t281;
    *(uint8_t*)0xaecf0d5b8c861de0 = t281;

    // 0x51367a0d014a5ad: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t282;
    *(uint8_t*)0xaecf0d5b8c861de0 = t282;

    // 0x51367a0d014a5af: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t283;
    *(uint8_t*)0xaecf0d5b8c861de0 = t283;

    // 0x51367a0d014a5b1: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t284;
    *(uint8_t*)0xaecf0d5b8c861de0 = t284;

    // 0x51367a0d014a5b3: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t285;
    *(uint8_t*)0xaecf0d5b8c861de0 = t285;

    // 0x51367a0d014a5b5: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t286;
    *(uint8_t*)0xaecf0d5b8c861de0 = t286;

    // 0x51367a0d014a5b7: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t287;
    *(uint8_t*)0xaecf0d5b8c861de0 = t287;

    // 0x51367a0d014a5b9: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t288;
    *(uint8_t*)0xaecf0d5b8c861de0 = t288;

    // 0x51367a0d014a5bb: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t289;
    *(uint8_t*)0xaecf0d5b8c861de0 = t289;

    // 0x51367a0d014a5bd: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t290;
    *(uint8_t*)0xaecf0d5b8c861de0 = t290;

    // 0x51367a0d014a5bf: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t291;
    *(uint8_t*)0xaecf0d5b8c861de0 = t291;

    // 0x51367a0d014a5c1: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t292;
    *(uint8_t*)0xaecf0d5b8c861de0 = t292;

    // 0x51367a0d014a5c3: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t293;
    *(uint8_t*)0xaecf0d5b8c861de0 = t293;

    // 0x51367a0d014a5c5: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t294;
    *(uint8_t*)0xaecf0d5b8c861de0 = t294;

    // 0x51367a0d014a5c7: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t295;
    *(uint8_t*)0xaecf0d5b8c861de0 = t295;

    // 0x51367a0d014a5c9: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t296;
    *(uint8_t*)0xaecf0d5b8c861de0 = t296;

    // 0x51367a0d014a5cb: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t297;
    *(uint8_t*)0xaecf0d5b8c861de0 = t297;

    // 0x51367a0d014a5cd: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t298;
    *(uint8_t*)0xaecf0d5b8c861de0 = t298;

    // 0x51367a0d014a5cf: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t299;
    *(uint8_t*)0xaecf0d5b8c861de0 = t299;

    // 0x51367a0d014a5d1: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t300;
    *(uint8_t*)0xaecf0d5b8c861de0 = t300;

    // 0x51367a0d014a5d3: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t301;
    *(uint8_t*)0xaecf0d5b8c861de0 = t301;

    // 0x51367a0d014a5d5: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t302;
    *(uint8_t*)0xaecf0d5b8c861de0 = t302;

    // 0x51367a0d014a5d7: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t303;
    *(uint8_t*)0xaecf0d5b8c861de0 = t303;

    // 0x51367a0d014a5d9: add byte ptr [rax], al
    *(uint8_t*)0xaecf0d5b8c861de0 = t304;
    *(uint8_t*)0xaecf0d5b8c861de0 = t304;
```
