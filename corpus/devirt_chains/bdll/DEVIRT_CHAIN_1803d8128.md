# Devirtualized pseudocode — chain bdll_1803d8128

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d8128` |
| seed | `0xea26b15e529a36c3` |
| insns_emulated | `4000` |
| expected_insns | `1611` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1528 |
| raw mem_writes | 6199 |
| stmts after lifting | 3253 |
| constant-only writes before fold | 2328 |
| constant-only writes after fold  | 2328 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 1377 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd4a6
```

## CSE common sub-expressions

```
    t1 = (v9288 - v9290)
    t2 = (v9446 - v9438)
    t3 = (v9456 + v9448)
    t4 = concat(extract<63:8>(v9388), 0x1)
    t5 = (v11009 * v11007)
    t6 = (v11015 >> 0x20)
    t7 = (v11024 >> 0x3c)
    t8 = (v11017 >> (zext<64>(extract<7:0>(v11026)) & 0x3f))
    t9 = (v11033 ^ v11011)
   t10 = (v11040 * v11007)
   t11 = (v11047 ^ v11005)
   t12 = (v11058 * v11051)
   t13 = -(v11060)
   t14 = (v11076 * v11051)
   t15 = -(v11078)
   t16 = (v11094 * v11051)
   t17 = -(v11096)
   t18 = (v11112 * v11051)
   t19 = -(v11114)
   t20 = (v11130 * v11051)
   t21 = (v11136 ^ v11005)
   t22 = (v11138 ^ v11132)
   t23 = (v11152 * v11051)
   t24 = (v11158 - v11154)
   t25 = extract<63:56>(v2059)
   t26 = extract<55:48>(v2059)
   t27 = extract<47:40>(v2059)
   t28 = extract<39:32>(v2059)
   t29 = extract<31:24>(v2059)
   t30 = extract<23:16>(v2059)
   t31 = extract<15:8>(v2059)
   t32 = extract<63:56>(v2050)
   t33 = extract<55:48>(v2050)
   t34 = extract<47:40>(v2050)
   t35 = extract<39:32>(v2050)
   t36 = extract<31:24>(v2050)
   t37 = extract<23:16>(v2050)
   t38 = extract<15:8>(v2050)
   t39 = extract<63:56>(v2056)
   t40 = extract<55:48>(v2056)
   t41 = extract<47:40>(v2056)
   t42 = extract<39:32>(v2056)
   t43 = extract<31:24>(v2056)
   t44 = extract<23:16>(v2056)
   t45 = extract<15:8>(v2056)
   t46 = extract<63:56>(v2048)
   t47 = extract<55:48>(v2048)
   t48 = extract<47:40>(v2048)
   t49 = extract<39:32>(v2048)
   t50 = extract<31:24>(v2048)
   t51 = extract<23:16>(v2048)
   t52 = extract<15:8>(v2048)
   t53 = extract<63:56>(v2049)
   t54 = extract<55:48>(v2049)
   t55 = extract<47:40>(v2049)
   t56 = extract<39:32>(v2049)
   t57 = extract<31:24>(v2049)
   t58 = extract<23:16>(v2049)
   t59 = extract<15:8>(v2049)
   t60 = extract<63:56>(v2055)
   t61 = extract<55:48>(v2055)
   t62 = extract<47:40>(v2055)
   t63 = extract<39:32>(v2055)
   t64 = extract<31:24>(v2055)
   t65 = extract<23:16>(v2055)
   t66 = extract<15:8>(v2055)
   t67 = extract<63:56>(v2054)
   t68 = extract<55:48>(v2054)
   t69 = extract<47:40>(v2054)
   t70 = extract<39:32>(v2054)
   t71 = extract<31:24>(v2054)
   t72 = extract<23:16>(v2054)
   t73 = extract<15:8>(v2054)
   t74 = extract<63:56>(v2051)
   t75 = extract<55:48>(v2051)
   t76 = extract<47:40>(v2051)
   t77 = extract<39:32>(v2051)
   t78 = extract<31:24>(v2051)
   t79 = extract<23:16>(v2051)
   t80 = extract<15:8>(v2051)
   t81 = extract<63:56>(v2247)
   t82 = extract<55:48>(v2247)
   t83 = extract<47:40>(v2247)
   t84 = extract<39:32>(v2247)
   t85 = extract<31:24>(v2247)
   t86 = extract<23:16>(v2247)
   t87 = extract<15:8>(v2247)
   t88 = extract<63:56>(v2058)
   t89 = extract<55:48>(v2058)
   t90 = extract<47:40>(v2058)
   t91 = extract<39:32>(v2058)
   t92 = extract<31:24>(v2058)
   t93 = extract<23:16>(v2058)
   t94 = extract<15:8>(v2058)
   t95 = extract<63:56>(v2053)
   t96 = extract<55:48>(v2053)
   t97 = extract<47:40>(v2053)
   t98 = extract<39:32>(v2053)
   t99 = extract<31:24>(v2053)
  t100 = extract<23:16>(v2053)
  t101 = extract<15:8>(v2053)
  t102 = extract<63:56>(v2057)
  t103 = extract<55:48>(v2057)
  t104 = extract<47:40>(v2057)
  t105 = extract<39:32>(v2057)
  t106 = extract<31:24>(v2057)
  t107 = extract<23:16>(v2057)
  t108 = extract<15:8>(v2057)
  t109 = extract<63:56>(v6812)
  t110 = extract<55:48>(v6812)
  t111 = extract<47:40>(v6812)
  t112 = extract<39:32>(v6812)
  t113 = extract<31:24>(v6812)
  t114 = extract<23:16>(v6812)
  t115 = extract<15:8>(v6812)
  t116 = extract<63:56>(v6825)
  t117 = extract<55:48>(v6825)
  t118 = extract<47:40>(v6825)
  t119 = extract<39:32>(v6825)
  t120 = extract<31:24>(v6825)
  t121 = extract<23:16>(v6825)
  t122 = extract<15:8>(v6825)
  t123 = extract<63:56>(v6838)
  t124 = extract<55:48>(v6838)
  t125 = extract<47:40>(v6838)
  t126 = extract<39:32>(v6838)
  t127 = extract<31:24>(v6838)
  t128 = extract<23:16>(v6838)
  t129 = extract<15:8>(v6838)
  t130 = extract<63:56>(v6851)
  t131 = extract<55:48>(v6851)
  t132 = extract<47:40>(v6851)
  t133 = extract<39:32>(v6851)
  t134 = extract<31:24>(v6851)
  t135 = extract<23:16>(v6851)
  t136 = extract<15:8>(v6851)
  t137 = extract<63:56>(v6916)
  t138 = extract<55:48>(v6916)
  t139 = extract<47:40>(v6916)
  t140 = extract<39:32>(v6916)
  t141 = extract<31:24>(v6916)
  t142 = extract<23:16>(v6916)
  t143 = extract<15:8>(v6916)
  t144 = extract<63:56>(v9388)
  t145 = extract<55:48>(v9388)
  t146 = extract<47:40>(v9388)
  t147 = extract<39:32>(v9388)
  t148 = extract<31:24>(v9388)
  t149 = extract<23:16>(v9388)
  t150 = extract<15:8>(v9388)
  t151 = extract<63:56>(v9718)
  t152 = extract<55:48>(v9718)
  t153 = extract<47:40>(v9718)
  t154 = extract<39:32>(v9718)
  t155 = extract<31:24>(v9718)
  t156 = extract<23:16>(v9718)
  t157 = extract<15:8>(v9718)
  t158 = extract<63:56>(v10867)
  t159 = extract<55:48>(v10867)
  t160 = extract<47:40>(v10867)
  t161 = extract<39:32>(v10867)
  t162 = extract<31:24>(v10867)
  t163 = extract<23:16>(v10867)
  t164 = extract<15:8>(v10867)
  t165 = extract<63:56>(v10871)
  t166 = extract<55:48>(v10871)
  t167 = extract<47:40>(v10871)
  t168 = extract<39:32>(v10871)
  t169 = extract<31:24>(v10871)
  t170 = extract<23:16>(v10871)
  t171 = extract<15:8>(v10871)
  t172 = extract<63:56>(v10887)
  t173 = extract<55:48>(v10887)
  t174 = extract<47:40>(v10887)
  t175 = extract<39:32>(v10887)
  t176 = extract<31:24>(v10887)
  t177 = extract<23:16>(v10887)
  t178 = extract<15:8>(v10887)
  t179 = extract<63:56>(v10845)
  t180 = extract<55:48>(v10845)
  t181 = extract<47:40>(v10845)
  t182 = extract<39:32>(v10845)
  t183 = extract<31:24>(v10845)
  t184 = extract<23:16>(v10845)
  t185 = extract<15:8>(v10845)
  t186 = extract<63:56>(v10879)
  t187 = extract<55:48>(v10879)
  t188 = extract<47:40>(v10879)
  t189 = extract<39:32>(v10879)
  t190 = extract<31:24>(v10879)
  t191 = extract<23:16>(v10879)
  t192 = extract<15:8>(v10879)
  t193 = extract<7:0>(v11154)
  t194 = (0x2 * extract<7:0>(v11154))
  t195 = (0x3 * extract<7:0>(v11154))
  t196 = (0x4 * extract<7:0>(v11154))
  t197 = (0x5 * extract<7:0>(v11154))
  t198 = (0x6 * extract<7:0>(v11154))
  t199 = (0x7 * extract<7:0>(v11154))
  t200 = (0x8 * extract<7:0>(v11154))
  t201 = (0x9 * extract<7:0>(v11154))
  t202 = (0xa * extract<7:0>(v11154))
  t203 = (0xb * extract<7:0>(v11154))
  t204 = (0xc * extract<7:0>(v11154))
  t205 = (0xd * extract<7:0>(v11154))
  t206 = (0xe * extract<7:0>(v11154))
  t207 = (0xf * extract<7:0>(v11154))
  t208 = (0x10 * extract<7:0>(v11154))
  t209 = (0x11 * extract<7:0>(v11154))
  t210 = (0x12 * extract<7:0>(v11154))
  t211 = (0x13 * extract<7:0>(v11154))
  t212 = (0x14 * extract<7:0>(v11154))
  t213 = (0x15 * extract<7:0>(v11154))
  t214 = (0x16 * extract<7:0>(v11154))
  t215 = (0x17 * extract<7:0>(v11154))
  t216 = (0x18 * extract<7:0>(v11154))
  t217 = (0x19 * extract<7:0>(v11154))
  t218 = (0x1a * extract<7:0>(v11154))
  t219 = (0x1b * extract<7:0>(v11154))
  t220 = (0x1c * extract<7:0>(v11154))
  t221 = (0x1d * extract<7:0>(v11154))
  t222 = (0x1e * extract<7:0>(v11154))
  t223 = (0x1f * extract<7:0>(v11154))
  t224 = (0x20 * extract<7:0>(v11154))
  t225 = (0x21 * extract<7:0>(v11154))
  t226 = (0x22 * extract<7:0>(v11154))
  t227 = (0x23 * extract<7:0>(v11154))
  t228 = (0x24 * extract<7:0>(v11154))
  t229 = (0x25 * extract<7:0>(v11154))
  t230 = (0x26 * extract<7:0>(v11154))
  t231 = (0x27 * extract<7:0>(v11154))
  t232 = (0x28 * extract<7:0>(v11154))
  t233 = (0x29 * extract<7:0>(v11154))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d1828e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180707c63: mov rbp, rsp
    rbp = v2770;

    // 0x180707c6d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180707c81: mov r8, r12
    r8 = v2673;

    // 0x180707c94: mov rdi, rax
    rdi = v2792;

    // 0x180707c97: mov rsi, rax
    rsi = v2792;

    // 0x180707cb7: mov rdi, rcx
    rdi = v2891;

    // 0x180707cbe: or rdx, rdi
    rdx = v2829;

    // 0x180707cc1: mov rdi, rsi
    rdi = v2838;

    // 0x180707cee: or rdx, rax
    rdx = v2964;

    // 0x180707cfb: mov rdi, rsi
    rdi = v2838;

    // 0x180707cfe: xor rdi, r9
    rdi = v2978;

    // 0x180707d05: mov rax, rdi
    rax = v2989;

    // 0x180707d0c: mov r14, qword ptr [r8 + 0x198]
    r14 = v2731;

    // 0x180707d1e: mov r8, rdi
    r8 = v2989;

    // 0x180707d39: mov r11, rsi
    r11 = v2838;

    // 0x180707d3c: xor r11, r10
    r11 = v3048;

    // 0x180707d43: mov rax, r11
    rax = v3059;

    // 0x180707d4a: mov rdi, r11
    rdi = v3059;

    // 0x180707d70: mov r10, rsi
    r10 = v2838;

    // 0x180707d73: xor r10, r9
    r10 = v3114;

    // 0x180707d7a: mov rax, r10
    rax = v3125;

    // 0x180707d81: mov r11, r10
    r11 = v3125;

    // 0x180707dbc: or rcx, rax
    rcx = v3164;

    // 0x180707dcc: mov r9, rsi
    r9 = v2838;

    // 0x180707dcf: xor r9, r8
    r9 = v3214;

    // 0x180707dd6: mov rax, r9
    rax = v3225;

    // 0x180707ddd: mov r10, r9
    r10 = v3225;

    // 0x180707e18: mov rcx, rax
    rcx = v3308;

    // 0x180707e1b: mov r11, rax
    r11 = v3308;

    // 0x180707e21: imul rcx, rdi
    rcx = v3314;

    // 0x180707e70: mov rcx, rsi
    rcx = v2838;

    // 0x180707e9a: or r15, rax
    r15 = v3425;

    // 0x180707e9f: mov rax, rsi
    rax = v2838;

    // 0x180707ec2: or r15, rax
    r15 = v3560;

    // 0x180707ecf: mov rdi, rsi
    rdi = v2838;

    // 0x180707ed2: xor rdi, rdx
    rdi = v3574;

    // 0x180707ed9: mov rax, rdi
    rax = v3585;

    // 0x180707eeb: mov r8, rdi
    r8 = v3585;

    // 0x180707f00: mov r9, r8
    r9 = v3642;

    // 0x180707f0d: mov rdi, rsi
    rdi = v2838;

    // 0x180707f10: xor rdi, rdx
    rdi = v3648;

    // 0x180707f17: mov rax, rdi
    rax = v3659;

    // 0x180707f1e: mov r8, rdi
    r8 = v3659;

    // 0x180707f33: mov rdx, r11
    rdx = v3312;

    // 0x180707f3c: mov r11, r9
    r11 = v3646;

    // 0x180707f6a: mov r8, rsi
    r8 = v2838;

    // 0x180707f6d: xor r8, rdi
    r8 = v3760;

    // 0x180707f74: mov rax, r8
    rax = v3771;

    // 0x180707f7b: mov r9, r8
    r9 = v3771;

    // 0x180707fb7: mov r10, rax
    r10 = v3864;

    // 0x180707fcb: mov r8, rsi
    r8 = v2838;

    // 0x180707fce: xor r8, rdi
    r8 = v3879;

    // 0x180707fd5: mov rax, r8
    rax = v3890;

    // 0x180707fdc: mov r9, r8
    r9 = v3890;

    // 0x180708028: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3326;

    // 0x18070802f: add r15, rdx
    r15 = v4007;

    // 0x18070806d: mov rax, rsi
    rax = v2838;

    // 0x18070807a: mov rdx, rsi
    rdx = v2838;

    // 0x180708098: mov rdx, rcx
    rdx = v4162;

    // 0x18070809f: or r12, rdx
    r12 = v4102;

    // 0x1807080a2: mov rdx, rsi
    rdx = v2838;

    // 0x1807080d9: mov rdi, rsi
    rdi = v2838;

    // 0x1807080dc: xor rdi, r9
    rdi = v4242;

    // 0x1807080e3: mov rax, rdi
    rax = v4253;

    // 0x1807080f5: mov r8, rdi
    r8 = v4253;

    // 0x180708103: or r12, r10
    r12 = v4235;

    // 0x180708110: mov rax, rsi
    rax = v2838;

    // 0x180708113: xor rax, r10
    rax = v4310;

    // 0x18070811a: mov rdx, rax
    rdx = v4321;

    // 0x180708121: mov r11, rax
    r11 = v4321;

    // 0x18070816c: mov rdi, rsi
    rdi = v2838;

    // 0x18070816f: xor rdi, rdx
    rdi = v4421;

    // 0x180708176: mov rax, rdi
    rax = v4432;

    // 0x18070817d: mov r8, rdi
    r8 = v4432;

    // 0x18070819c: mov r9, r11
    r9 = v4372;

    // 0x1807081bf: mov r11, rax
    r11 = v4527;

    // 0x1807081d3: mov rdi, rsi
    rdi = v2838;

    // 0x1807081d6: xor rdi, rdx
    rdi = v4542;

    // 0x1807081dd: mov rax, rdi
    rax = v4553;

    // 0x1807081e4: mov r8, rdi
    r8 = v4553;

    // 0x180708230: mov rax, rcx
    rax = v4653;

    // 0x180708241: add r12, rax
    r12 = v4680;

    // 0x180708244: mov r8, rcx
    r8 = v4653;

    // 0x180708247: mov rdi, rsi
    rdi = v2838;

    // 0x18070824a: sub r8, rsi
    r8 = v4696;

    // 0x18070824d: mov r9, qword ptr [rbp - 0x40]
    r9 = v3290;

    // 0x180708251: mov rax, r9
    rax = v4708;

    // 0x180708254: imul rax, r8
    rax = v4700;

    // 0x180708258: mov r10, qword ptr [rbp - 0x60]
    r10 = v3983;

    // 0x18070825c: mov rcx, r10
    rcx = v4716;

    // 0x18070826d: add rax, rsi
    rax = v4712;

    // 0x180708277: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3392;

    // 0x18070827f: add rax, rcx
    rax = v4744;

    // 0x180708289: sub r8, rcx
    r8 = v4736;

    // 0x18070828c: mov r11, r8
    r11 = v4788;

    // 0x1807082cd: sub rcx, rdx
    rcx = v4847;

    // 0x1807082dd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x1807082e4: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x1807082f2: add rax, rdx
    rax = v4888;

    // 0x180708302: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4069;

    // 0x18070830d: add rcx, r8
    rcx = v4906;

    // 0x180708317: sub r12, r15
    r12 = v4688;

    // 0x18070834b: mov r11, rbx
    r11 = v4914;

    // 0x18070835f: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2840;

    // 0x180708371: or rax, rcx
    rax = v5013;

    // 0x180708379: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2911;

    // 0x180708394: or rax, rcx
    rax = v5092;

    // 0x18070839e: mov rcx, r8
    rcx = v5106;

    // 0x1807083a4: imul rcx, r9
    rcx = v5110;

    // 0x1807083ab: mov rdi, rcx
    rdi = v5122;

    // 0x1807083c0: mov r12, qword ptr [rbp - 0x48]
    r12 = v3434;

    // 0x1807083c8: mov rdx, rcx
    rdx = v5162;

    // 0x1807083cf: or rsi, rdx
    rsi = v5136;

    // 0x1807083dd: mov r15, qword ptr [rbp - 0x70]
    r15 = v3515;

    // 0x1807083f5: mov rcx, rsi
    rcx = v5173;

    // 0x1807083fb: or rcx, rax
    rcx = v5219;

    // 0x1807083fe: mov rdx, r8
    rdx = v5106;

    // 0x180708401: mov rax, r8
    rax = v5106;

    // 0x180708415: add rcx, rax
    rcx = v5260;

    // 0x180708418: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3392;

    // 0x180708420: mov r8, rcx
    r8 = v5278;

    // 0x180708437: mov rax, qword ptr [rbp - 0x18]
    rax = v4111;

    // 0x180708444: or r13, rax
    r13 = v5297;

    // 0x18070844d: mov rax, qword ptr [rbp - 0x10]
    rax = v4182;

    // 0x180708467: or r13, rax
    r13 = v5374;

    // 0x18070846a: mov rax, rdx
    rax = v5233;

    // 0x180708478: add r13, rax
    r13 = v5402;

    // 0x180708484: mov r9, r14
    r9 = v3002;

    // 0x1807084a3: sub r13, r8
    r13 = v5410;

    // 0x1807084aa: mov r14, r11
    r14 = v5005;

    // 0x1807084b3: mov rax, qword ptr [rbp - 0xa0]
    rax = v2838;

    // 0x1807084d2: mov rbx, r11
    rbx = v5569;

    // 0x1807084d9: or rcx, rbx
    rcx = v5545;

    // 0x1807084e8: mov r11, qword ptr [rbp - 0x80]
    r11 = v2911;

    // 0x180708503: or rcx, rdx
    rcx = v5624;

    // 0x18070850d: mov rdi, r8
    rdi = v5638;

    // 0x180708513: imul rdi, qword ptr [rbp - 0x40]
    rdi = v5642;

    // 0x180708536: or rcx, rdx
    rcx = v5666;

    // 0x18070855b: or rcx, rdx
    rcx = v5743;

    // 0x18070855e: mov rdx, r8
    rdx = v5638;

    // 0x180708561: mov r15, r8
    r15 = v5638;

    // 0x18070856e: add rcx, rdx
    rcx = v5773;

    // 0x180708571: mov r8, qword ptr [rbp - 0x38]
    r8 = v3392;

    // 0x180708580: mov r10, rdx
    r10 = v5795;

    // 0x180708583: mov rsi, rdx
    rsi = v5795;

    // 0x180708589: add rdi, rcx
    rdi = v5654;

    // 0x180708593: sub r10, rcx
    r10 = v5801;

    // 0x180708596: mov rbx, r14
    rbx = v5517;

    // 0x1807085de: mov r8, qword ptr [rbp - 0x18]
    r8 = v4111;

    // 0x1807085ee: or rax, rcx
    rax = v5926;

    // 0x1807085f6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4182;

    // 0x180708611: or rax, rcx
    rax = v6005;

    // 0x180708614: mov rdi, r15
    rdi = v5759;

    // 0x180708617: mov rcx, r15
    rcx = v5759;

    // 0x180708620: mov r14, qword ptr [rbp - 0x58]
    r14 = v4646;

    // 0x180708628: add rcx, rax
    rcx = v6031;

    // 0x180708657: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2838;

    // 0x18070866f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2840;

    // 0x18070867f: or rsi, rcx
    rsi = v6106;

    // 0x180708685: mov rcx, r11
    rcx = v5603;

    // 0x18070869f: or rsi, rcx
    rsi = v6172;

    // 0x1807086a2: mov rdx, r15
    rdx = v5759;

    // 0x1807086a8: imul rdx, qword ptr [rbp - 0x40]
    rdx = v6197;

    // 0x1807086ad: mov rcx, rsi
    rcx = v6188;

    // 0x1807086b0: mov r10, rsi
    r10 = v6188;

    // 0x1807086ba: mov r9, rcx
    r9 = v6224;

    // 0x1807086d8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3434;

    // 0x1807086de: mov rbx, rsi
    rbx = v6275;

    // 0x1807086e5: or r11, rbx
    r11 = v6249;

    // 0x1807086f3: mov r15, qword ptr [rbp - 0x70]
    r15 = v3515;

    // 0x18070870e: or r11, rcx
    r11 = v6336;

    // 0x180708711: mov rcx, rdi
    rcx = v6019;

    // 0x180708714: mov rbx, rdi
    rbx = v6019;

    // 0x18070871a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3983;

    // 0x180708722: add rcx, r11
    rcx = v6343;

    // 0x180708725: mov r11, r9
    r11 = v6232;

    // 0x180708731: mov r10, qword ptr [rbp - 0x38]
    r10 = v3392;

    // 0x180708739: add rdx, rcx
    rdx = v6386;

    // 0x18070875b: or rax, rdx
    rax = v6429;

    // 0x180708764: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4182;

    // 0x18070877f: or rax, rdx
    rax = v6506;

    // 0x180708782: mov rdx, rbx
    rdx = v6352;

    // 0x18070878c: add rdx, rax
    rdx = v6513;

    // 0x180708792: sub rdx, rcx
    rdx = v6542;

    // 0x180708795: mov r9, rdx
    r9 = v6550;

    // 0x1807087a2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5429;

    // 0x1807087e5: sub rcx, rdx
    rcx = v6633;

    // 0x1807087fc: add rax, rdx
    rax = v6659;

    // 0x18070880c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4069;

    // 0x180708817: add rcx, rsi
    rcx = v6677;

    // 0x18070883e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3434;

    // 0x18070884b: or rdx, rcx
    rdx = v6729;

    // 0x180708854: mov rax, qword ptr [rbp - 0x78]
    rax = v3326;

    // 0x180708858: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4023;

    // 0x18070885f: lea rax, [rax + rcx]
    rax = v6783;

    // 0x180708867: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x18070886e: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x180708875: mov rcx, qword ptr [r11 + 0x78]
    rcx = v2048;

    // 0x180708880: mov rcx, qword ptr [r11 + 0x80]
    rcx = v2049;

    // 0x18070888e: mov rcx, qword ptr [r11 + 0xb8]
    rcx = v2054;

    // 0x18070889c: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2058;

    // 0x1807088dc: mov rcx, qword ptr [r11 + 0x178]
    rcx = v2057;

    // 0x1807088ff: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4947;

    // 0x18070891f: or rdx, rax
    rdx = v6959;

    // 0x180708922: mov rax, rbx
    rax = v6352;

    // 0x180708936: mov r9, qword ptr [rbp - 0x100]
    r9 = v4971;

    // 0x180708943: add rdx, rax
    rdx = v7008;

    // 0x180708959: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4111;

    // 0x180708966: or rax, rsi
    rax = v7032;

    // 0x18070896c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4182;

    // 0x180708989: or rax, rsi
    rax = v7098;

    // 0x180708996: add rax, rbx
    rax = v7129;

    // 0x180708999: sub rax, rdx
    rax = v7141;

    // 0x18070899c: add rdx, r9
    rdx = v6998;

    // 0x1807089a3: add rdx, rax
    rdx = v7157;

    // 0x1807089b4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5429;

    // 0x1807089e3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6188;

    // 0x1807089ea: mov rcx, rsi
    rcx = v7238;

    // 0x1807089ed: sbb rcx, r12
    rcx = v7267;

    // 0x1807089f8: mov rsi, rax
    rsi = v7281;

    // 0x1807089fb: add rsi, rdi
    rsi = v7257;

    // 0x1807089fe: mov r9, rcx
    r9 = v7277;

    // 0x180708a25: sbb rbx, r12
    rbx = v7333;

    // 0x180708a28: sub r11, rax
    r11 = v7325;

    // 0x180708a2b: sbb rbx, rcx
    rbx = v7335;

    // 0x180708a50: add rcx, rsi
    rcx = v7287;

    // 0x180708a61: mov rax, qword ptr [rbp - 0xd0]
    rax = v4769;

    // 0x180708a68: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4920;

    // 0x180708a6f: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4990;

    // 0x180708a84: mov rsi, r12
    rsi = v6098;

    // 0x180708a87: xor rsi, rdi
    rsi = v7442;

    // 0x180708a8e: mov rax, rsi
    rax = v7453;

    // 0x180708a95: mov r9, rsi
    r9 = v7453;

    // 0x180708ab7: mov rbx, r12
    rbx = v6098;

    // 0x180708aba: xor rbx, r11
    rbx = v7495;

    // 0x180708ac1: mov rax, rbx
    rax = v7506;

    // 0x180708ac8: mov rsi, rbx
    rsi = v7506;

    // 0x180708aee: mov r15, r12
    r15 = v6098;

    // 0x180708af1: xor r15, rbx
    r15 = v7561;

    // 0x180708af8: mov rax, r15
    rax = v7572;

    // 0x180708aff: mov r11, r15
    r11 = v7572;

    // 0x180708b2e: mov rbx, r12
    rbx = v6098;

    // 0x180708b31: xor rbx, r9
    rbx = v7633;

    // 0x180708b38: mov rax, rbx
    rax = v7644;

    // 0x180708b3f: mov r15, rbx
    r15 = v7644;

    // 0x180708b85: mov rbx, r12
    rbx = v6098;

    // 0x180708b88: xor rbx, r11
    rbx = v7729;

    // 0x180708b8f: mov rax, rbx
    rax = v7740;

    // 0x180708b96: mov r15, rbx
    r15 = v7740;

    // 0x180708ba4: mov rax, qword ptr [rbp - 0xb8]
    rax = v5130;

    // 0x180708bab: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5278;

    // 0x180708bb2: add rax, rcx
    rax = v7773;

    // 0x180708be5: mov r8, r12
    r8 = v6098;

    // 0x180708be8: xor r8, rsi
    r8 = v7828;

    // 0x180708bef: mov rax, r8
    rax = v7839;

    // 0x180708bf6: mov r14, r8
    r14 = v7839;

    // 0x180708c03: shr r14, cl
    r14 = v7858;

    // 0x180708c1e: mov r8, r14
    r8 = v7903;

    // 0x180708c2c: mov rax, qword ptr [rbp - 0x28]
    rax = v5429;

    // 0x180708c30: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3392;

    // 0x180708c44: sub rsi, rdi
    rsi = v7949;

    // 0x180708c4b: add rsi, rdi
    rsi = v7923;

    // 0x180708c4e: sub r8, rsi
    r8 = v7910;

    // 0x180708c5b: mov r10, r12
    r10 = v6098;

    // 0x180708c5e: xor r10, r9
    r10 = v7979;

    // 0x180708c65: mov rax, r10
    rax = v7990;

    // 0x180708c6c: mov rdi, r10
    rdi = v7990;

    // 0x180708c76: shr rdi, cl
    rdi = v8007;

    // 0x180708c97: mov r9, r12
    r9 = v6098;

    // 0x180708c9a: xor r9, r8
    r9 = v8044;

    // 0x180708ca1: mov rax, r9
    rax = v8055;

    // 0x180708ca8: mov r10, r9
    r10 = v8055;

    // 0x180708cbc: mov rax, qword ptr [rbp - 0x60]
    rax = v3983;

    // 0x180708cc0: mov r11, rdx
    r11 = v7929;

    // 0x180708cf5: mov r9, r12
    r9 = v6098;

    // 0x180708cf8: xor r9, r8
    r9 = v8160;

    // 0x180708cff: mov rax, r9
    rax = v8171;

    // 0x180708d06: mov r10, r9
    r10 = v8171;

    // 0x180708d32: mov rax, qword ptr [rbp - 0xc8]
    rax = v5855;

    // 0x180708d39: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5909;

    // 0x180708d5e: mov r11, r12
    r11 = v6098;

    // 0x180708d61: xor r11, r10
    r11 = v8265;

    // 0x180708d68: mov rax, r11
    rax = v8276;

    // 0x180708d6f: mov r15, r11
    r15 = v8276;

    // 0x180708d7c: mov rax, qword ptr [rbp - 0xe0]
    rax = v5809;

    // 0x180708d83: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5838;

    // 0x180708d95: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6064;

    // 0x180708d9c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6083;

    // 0x180708dd4: mov rdx, rax
    rdx = v8385;

    // 0x180708de5: mov r11, r12
    r11 = v6098;

    // 0x180708de8: mov r10, r12
    r10 = v6098;

    // 0x180708deb: xor r10, r9
    r10 = v8405;

    // 0x180708df2: mov rax, r10
    rax = v8418;

    // 0x180708df9: mov r8, r10
    r8 = v8418;

    // 0x180708e10: add r13, rsi
    r13 = v7963;

    // 0x180708e13: sub r8, r13
    r8 = v8462;

    // 0x180708e16: mov rdi, r13
    rdi = v8469;

    // 0x180708e23: mov r9, r12
    r9 = v6098;

    // 0x180708e26: xor r9, rsi
    r9 = v8487;

    // 0x180708e2d: mov rax, r9
    rax = v8498;

    // 0x180708e34: mov r10, r9
    r10 = v8498;

    // 0x180708e56: xor r10, r9
    r10 = v8498;

    // 0x180708e6f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5429;

    // 0x180708e75: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4069;

    // 0x180708e7f: mov rcx, rdi
    rcx = v8485;

    // 0x180708e86: add rdi, r12
    rdi = v8572;

    // 0x180708e93: sub rsi, rdi
    rsi = v8610;

    // 0x180708ea8: sub r10, rcx
    r10 = v8554;

    // 0x180708eab: sub r10, r12
    r10 = v8648;

    // 0x180708eae: sub r10, rsi
    r10 = v8656;

    // 0x180708ebb: mov rax, r11
    rax = v8407;

    // 0x180708ebe: xor rax, rsi
    rax = v8672;

    // 0x180708ec5: mov r9, rax
    r9 = v8683;

    // 0x180708ecc: mov r8, rax
    r8 = v8683;

    // 0x180708ef2: xor r11, rbx
    r11 = v8726;

    // 0x180708ef9: mov r14, r11
    r14 = v8735;

    // 0x180708f00: mov r10, r11
    r10 = v8735;

    // 0x180708f0f: xor r8, rax
    r8 = v8683;

    // 0x180708f24: mov rax, qword ptr [rbp - 0x58]
    rax = v4646;

    // 0x180708f28: mov rdx, r15
    rdx = v8580;

    // 0x180708f5b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2838;

    // 0x180708f62: mov r11, r14
    r11 = v8864;

    // 0x180708f65: xor r11, r8
    r11 = v8862;

    // 0x180708f6c: mov rax, r11
    rax = v8875;

    // 0x180708f73: mov rbx, r11
    rbx = v8875;

    // 0x180708f81: mov rax, qword ptr [rbp - 0xe8]
    rax = v6408;

    // 0x180708f88: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6691;

    // 0x180708f8f: mov r15, qword ptr [rbp - 0x188]
    r15 = v6710;

    // 0x180708f9a: xor rbx, r11
    rbx = v8875;

    // 0x180708fde: mov rbx, r14
    rbx = v8864;

    // 0x180708fe1: mov rsi, r14
    rsi = v8864;

    // 0x180708fe4: xor rbx, r11
    rbx = v8986;

    // 0x180708feb: mov rax, rbx
    rax = v8999;

    // 0x180708ff2: mov r14, rbx
    r14 = v8999;

    // 0x18070900a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7169;

    // 0x18070903e: mov r14, rax
    r14 = v9103;

    // 0x18070904b: mov rbx, rsi
    rbx = v8990;

    // 0x18070904e: xor rbx, r11
    rbx = v9112;

    // 0x180709055: mov rax, rbx
    rax = v9123;

    // 0x18070905c: mov r15, rbx
    r15 = v9123;

    // 0x18070906a: xor r15, rbx
    r15 = v9123;

    // 0x180709074: mov rax, r15
    rax = v9167;

    // 0x180709077: sub rax, qword ptr [rbp - 0x68]
    rax = v9174;

    // 0x18070907b: sub rax, r12
    rax = v9176;

    // 0x18070907e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8633;

    // 0x180709085: sub rax, rdx
    rax = v9184;

    // 0x180709088: sub rax, r9
    rax = v9194;

    // 0x180709098: add rdi, qword ptr [rbp - 0x48]
    rdi = v6799;

    // 0x18070909c: add rdi, rdx
    rdi = v9220;

    // 0x18070909f: add rdi, r9
    rdi = v9228;

    // 0x1807090b7: add rax, rcx
    rax = v9246;

    // 0x1807090be: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v6812;

    // 0x1807090c5: mov rdi, qword ptr [rbp - 0x198]
    rdi = v6851;

    // 0x1807090cc: sub rsi, rdi
    rsi = t1;

    // 0x1807090cf: or r14, qword ptr [rbp - 0x58]
    r14 = v8807;

    // 0x1807090d3: mov r9, r14
    r9 = v9300;

    // 0x1807090e4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8103;

    // 0x1807090e8: mov r12, qword ptr [rbp - 0x40]
    r12 = v8385;

    // 0x1807090ec: or rdx, r12
    rdx = v9324;

    // 0x1807090f6: mov r11, rdx
    r11 = v9326;

    // 0x180709103: or rcx, r9
    rcx = v9307;

    // 0x180709106: mov rdx, r9
    rdx = v9307;

    // 0x180709111: add rcx, rdi
    rcx = v9290;

    // 0x18070911e: mov r13, qword ptr [rbp - 0x28]
    r13 = v5429;

    // 0x180709147: add r9, rdi
    r9 = v9400;

    // 0x18070914a: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v6825;

    // 0x180709151: sub rsi, r9
    rsi = t2;

    // 0x18070915e: add rdi, rsi
    rdi = t3;

    // 0x180709161: mov r10, r11
    r10 = v9344;

    // 0x180709178: sub r11, r10
    r11 = v9481;

    // 0x180709188: sub rdi, r10
    rdi = v9458;

    // 0x18070918b: add r10, r9
    r10 = v9438;

    // 0x180709193: sub rdi, rbx
    rdi = v9507;

    // 0x180709196: add r10, rbx
    r10 = v9515;

    // 0x1807091aa: add r9, rdi
    r9 = v9545;

    // 0x1807091ad: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4615;

    // 0x1807091bb: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v6838;

    // 0x1807091c2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2838;

    // 0x1807091c9: sub rsi, rdx
    rsi = v9574;

    // 0x1807091d6: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3846;

    // 0x1807091ec: mov r8, qword ptr [rbp - 0x140]
    r8 = v3362;

    // 0x1807091fd: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x180709204: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9269;

    // 0x180709217: setne cl
    rcx = t4;

    // 0x18070921a: or cl, r8b
    rcx = t4;

    // 0x18070921d: and cl, bl
    rcx = t4;

    // 0x18070922d: imul rcx, rsi
    rcx = v9578;

    // 0x180709231: add rcx, rdx
    rcx = v9714;

    // 0x18070923b: mov r10, qword ptr [rbp - 0x50]
    r10 = v6188;

    // 0x18070923f: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v6877;

    // 0x180709249: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v6864;

    // 0x180709253: mov r13, rdx
    r13 = v9576;

    // 0x180709262: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4069;

    // 0x180709281: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3392;

    // 0x180709297: mov r11, qword ptr [rbp - 0x210]
    r11 = v3864;

    // 0x1807092a8: mov rcx, rsi
    rcx = v9770;

    // 0x1807092ab: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5429;

    // 0x1807092bd: mov r12, qword ptr [rbp - 0x1f0]
    r12 = v4527;

    // 0x1807092de: mov rax, rcx
    rax = v9919;

    // 0x1807092e4: mov rdi, rax
    rdi = v9928;

    // 0x1807092e7: mov r8, rdx
    r8 = v9929;

    // 0x1807092ea: mov rax, r9
    rax = v9751;

    // 0x1807092f1: add r8, rax
    r8 = v9939;

    // 0x1807092f4: add rdi, r10
    rdi = v9737;

    // 0x1807092fa: mov rax, qword ptr [rbp - 0x70]
    rax = v6903;

    // 0x1807092fe: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v7192;

    // 0x180709312: mov r14, qword ptr [rbp - 0x78]
    r14 = v6890;

    // 0x180709330: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3362;

    // 0x180709337: or rdx, rax
    rdx = v10018;

    // 0x18070933a: mov rax, r11
    rax = v9835;

    // 0x18070933f: or rax, rdx
    rax = v10020;

    // 0x180709342: mov r11, rax
    r11 = v10036;

    // 0x180709345: mul r9
    rax = v9993;

    // 0x18070934c: add rdx, r11
    rdx = v10050;

    // 0x18070934f: mov r11, qword ptr [rbp - 0xf0]
    r11 = v7307;

    // 0x180709369: sbb rsi, rdx
    rsi = v10074;

    // 0x180709386: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9846;

    // 0x180709395: sbb r14, rdx
    r14 = v10001;

    // 0x180709398: sub r9, r10
    r9 = v10128;

    // 0x18070939b: sbb r14, r11
    r14 = v10136;

    // 0x1807093a6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7219;

    // 0x1807093b7: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1807093c6: add rsi, r10
    rsi = v10124;

    // 0x1807093d4: add rsi, r9
    rsi = v10164;

    // 0x1807093fb: mov r11, qword ptr [rbp - 0x138]
    r11 = v4875;

    // 0x180709402: mov rax, r11
    rax = v10274;

    // 0x180709405: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6188;

    // 0x180709413: mov r8, qword ptr [rbp - 0x20]
    r8 = v7931;

    // 0x18070941b: add rsi, rdx
    rsi = v10278;

    // 0x18070941e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6224;

    // 0x180709425: sub rdi, rdx
    rdi = v10318;

    // 0x180709428: sub rax, rdx
    rax = v10296;

    // 0x18070942b: add rdi, r13
    rdi = v10320;

    // 0x18070942e: mov r9, qword ptr [rbp - 0x110]
    r9 = v9326;

    // 0x180709439: sub rax, r9
    rax = v10328;

    // 0x180709449: mov rax, rsi
    rax = v10310;

    // 0x18070944c: add rax, r9
    rax = v10368;

    // 0x18070944f: sub rdi, r9
    rdi = v10336;

    // 0x180709452: mov r9, qword ptr [rbp - 0x30]
    r9 = v8620;

    // 0x18070945a: add rax, rdx
    rax = v10370;

    // 0x18070945d: sub rdi, rdx
    rdi = v10378;

    // 0x180709465: add rdi, rax
    rdi = v10392;

    // 0x180709468: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6931;

    // 0x18070946f: sub rdx, r13
    rdx = v10420;

    // 0x180709472: mov rax, qword ptr [rbp - 0x98]
    rax = v6918;

    // 0x180709479: sbb rax, 0
    rax = v10430;

    // 0x180709481: mov rsi, rax
    rsi = v10440;

    // 0x180709484: mov rax, rcx
    rax = v9919;

    // 0x18070948a: add rax, r13
    rax = v9759;

    // 0x1807094a8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7903;

    // 0x1807094af: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8554;

    // 0x1807094c6: mov r10, qword ptr [rbp - 0x58]
    r10 = v8807;

    // 0x1807094d1: sub r15, rax
    r15 = v10530;

    // 0x1807094e5: add rdx, rax
    rdx = v10556;

    // 0x1807094f5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9110;

    // 0x1807094fd: add rax, rcx
    rax = v10574;

    // 0x180709512: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7874;

    // 0x180709535: add rcx, rdx
    rcx = v10621;

    // 0x18070953c: sub rdx, rcx
    rdx = v10617;

    // 0x180709549: add rsi, rdx
    rsi = v10643;

    // 0x180709551: sub rdx, rsi
    rdx = v10635;

    // 0x18070955e: add rdi, rdx
    rdi = v10665;

    // 0x180709566: sub rdx, rdi
    rdx = v10657;

    // 0x180709573: add r8, rdx
    r8 = v10687;

    // 0x18070957a: sub rdx, r8
    rdx = v10679;

    // 0x180709587: add r9, rdx
    r9 = v10709;

    // 0x18070958e: sub rdx, r9
    rdx = v10701;

    // 0x18070959b: add r10, rdx
    r10 = v10731;

    // 0x1807095a2: add rax, r11
    rax = v10274;

    // 0x1807095a5: add rax, rcx
    rax = v10745;

    // 0x1807095a8: add rax, rsi
    rax = v10753;

    // 0x1807095ab: add rax, rdi
    rax = v10761;

    // 0x1807095ae: add rax, r8
    rax = v10769;

    // 0x1807095b1: add rax, r9
    rax = v10777;

    // 0x1807095b4: add rax, r10
    rax = v10785;

    // 0x1807095cf: pop rbp
    rbp = v2057;

    // 0x1803ec76c: mov rsp, r12
    rsp = v10186;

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
    rcx = v9388;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9557;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9718;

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
    rax = v10412;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10861;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10859;

    // 0x180185aad: mov rdx, rcx
    rdx = v10859;

    // 0x180185ab0: imul rdx, rax
    rdx = t5;

    // 0x180185ab4: mov r15, rdx
    r15 = v11011;

    // 0x180185ab7: shr r15, 0x20
    r15 = t6;

    // 0x180185abb: mov rcx, rdx
    rcx = v11011;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t7;

    // 0x180185ac2: shr r15, cl
    r15 = t8;

    // 0x180185ac5: xor r15, rdx
    r15 = t9;

    // 0x180185ac8: imul r15, rax
    r15 = t10;

    // 0x180185acc: xor r15, rbx
    r15 = t11;

    // 0x180185ad9: imul rax, r15
    rax = t12;

    // 0x180185ae4: neg rax
    rax = t13;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t14;

    // 0x180185b00: neg rax
    rax = t15;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t16;

    // 0x180185b1c: neg rax
    rax = t17;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t18;

    // 0x180185b38: neg rax
    rax = t19;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t20;

    // 0x180185b57: xor r8, rbx
    r8 = t21;

    // 0x180185b5a: xor r8, rax
    r8 = t22;

    // 0x180185b67: imul rax, r15
    rax = t23;

    // 0x180185b72: sub r9, rax
    r9 = t24;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t25;
    *(uint8_t*)0x7fff001fee4e = t26;
    *(uint8_t*)0x7fff001fee4d = t27;
    *(uint8_t*)0x7fff001fee4c = t28;
    *(uint8_t*)0x7fff001fee4b = t29;
    *(uint8_t*)0x7fff001fee4a = t30;
    *(uint8_t*)0x7fff001fee49 = t31;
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
    *(uint8_t*)0x7fff001fee7f = t32;
    *(uint8_t*)0x7fff001fee7e = t33;
    *(uint8_t*)0x7fff001fee7d = t34;
    *(uint8_t*)0x7fff001fee7c = t35;
    *(uint8_t*)0x7fff001fee7b = t36;
    *(uint8_t*)0x7fff001fee7a = t37;
    *(uint8_t*)0x7fff001fee79 = t38;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t39;
    *(uint8_t*)0x7fff001fee26 = t40;
    *(uint8_t*)0x7fff001fee25 = t41;
    *(uint8_t*)0x7fff001fee24 = t42;
    *(uint8_t*)0x7fff001fee23 = t43;
    *(uint8_t*)0x7fff001fee22 = t44;
    *(uint8_t*)0x7fff001fee21 = t45;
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
    *(uint8_t*)0x7fff001feebf = t46;
    *(uint8_t*)0x7fff001feebe = t47;
    *(uint8_t*)0x7fff001feebd = t48;
    *(uint8_t*)0x7fff001feebc = t49;
    *(uint8_t*)0x7fff001feebb = t50;
    *(uint8_t*)0x7fff001feeba = t51;
    *(uint8_t*)0x7fff001feeb9 = t52;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t53;
    *(uint8_t*)0x7fff001feec6 = t54;
    *(uint8_t*)0x7fff001feec5 = t55;
    *(uint8_t*)0x7fff001feec4 = t56;
    *(uint8_t*)0x7fff001feec3 = t57;
    *(uint8_t*)0x7fff001feec2 = t58;
    *(uint8_t*)0x7fff001feec1 = t59;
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
    *(uint8_t*)0x7fff001feee7 = t60;
    *(uint8_t*)0x7fff001feee6 = t61;
    *(uint8_t*)0x7fff001feee5 = t62;
    *(uint8_t*)0x7fff001feee4 = t63;
    *(uint8_t*)0x7fff001feee3 = t64;
    *(uint8_t*)0x7fff001feee2 = t65;
    *(uint8_t*)0x7fff001feee1 = t66;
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
    *(uint8_t*)0x7fff001feeff = t67;
    *(uint8_t*)0x7fff001feefe = t68;
    *(uint8_t*)0x7fff001feefd = t69;
    *(uint8_t*)0x7fff001feefc = t70;
    *(uint8_t*)0x7fff001feefb = t71;
    *(uint8_t*)0x7fff001feefa = t72;
    *(uint8_t*)0x7fff001feef9 = t73;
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
    *(uint8_t*)0x7fff001fef0f = t74;
    *(uint8_t*)0x7fff001fef0e = t75;
    *(uint8_t*)0x7fff001fef0d = t76;
    *(uint8_t*)0x7fff001fef0c = t77;
    *(uint8_t*)0x7fff001fef0b = t78;
    *(uint8_t*)0x7fff001fef0a = t79;
    *(uint8_t*)0x7fff001fef09 = t80;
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
    *(uint8_t*)0x7fff001fef37 = t81;
    *(uint8_t*)0x7fff001fef36 = t82;
    *(uint8_t*)0x7fff001fef35 = t83;
    *(uint8_t*)0x7fff001fef34 = t84;
    *(uint8_t*)0x7fff001fef33 = t85;
    *(uint8_t*)0x7fff001fef32 = t86;
    *(uint8_t*)0x7fff001fef31 = t87;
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
    *(uint8_t*)0x7fff001fef67 = t88;
    *(uint8_t*)0x7fff001fef66 = t89;
    *(uint8_t*)0x7fff001fef65 = t90;
    *(uint8_t*)0x7fff001fef64 = t91;
    *(uint8_t*)0x7fff001fef63 = t92;
    *(uint8_t*)0x7fff001fef62 = t93;
    *(uint8_t*)0x7fff001fef61 = t94;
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
    *(uint8_t*)0x7fff001fef7f = t95;
    *(uint8_t*)0x7fff001fef7e = t96;
    *(uint8_t*)0x7fff001fef7d = t97;
    *(uint8_t*)0x7fff001fef7c = t98;
    *(uint8_t*)0x7fff001fef7b = t99;
    *(uint8_t*)0x7fff001fef7a = t100;
    *(uint8_t*)0x7fff001fef79 = t101;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t102;
    *(uint8_t*)0x7fff001fefbe = t103;
    *(uint8_t*)0x7fff001fefbd = t104;
    *(uint8_t*)0x7fff001fefbc = t105;
    *(uint8_t*)0x7fff001fefbb = t106;
    *(uint8_t*)0x7fff001fefba = t107;
    *(uint8_t*)0x7fff001fefb9 = t108;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d813f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d1829f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d182b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180707c62: push rbp
    *(uint8_t*)0x7fff001fee37 = t102;
    *(uint8_t*)0x7fff001fee36 = t103;
    *(uint8_t*)0x7fff001fee35 = t104;
    *(uint8_t*)0x7fff001fee34 = t105;
    *(uint8_t*)0x7fff001fee33 = t106;
    *(uint8_t*)0x7fff001fee32 = t107;
    *(uint8_t*)0x7fff001fee31 = t108;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180707c7e: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180707c84: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180707ca0: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2840;

    // 0x180707ca9: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180707cae: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707cc8: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2911;

    // 0x180707ccc: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707dff: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707e0d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3290;

    // 0x180707e28: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3326;

    // 0x180707e38: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbfa9326a0f08fb75;

    // 0x180707e3e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3362;

    // 0x180707e51: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbfa9326a0f08fb76;

    // 0x180707e57: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3392;

    // 0x180707e64: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180707e77: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3434;

    // 0x180707e81: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180707e8c: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180707ea6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3515;

    // 0x180707eaa: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707f4e: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0xf0;
    *(uint8_t*)0x7fff001fec2e = 0xdf;
    *(uint8_t*)0x7fff001fec2d = 0xf2;
    *(uint8_t*)0x7fff001fec2c = 0x94;
    *(uint8_t*)0x7fff001fec2b = 0x2b;
    *(uint8_t*)0x7fff001fec2a = 0x8a;
    *(uint8_t*)0x7fff001fec29 = 0x6c;
    *(uint64_t*)0x7fff001fec28 = v3731;

    // 0x180707f5a: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x180707f97: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v3720;

    // 0x180707fad: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x8;
    *(uint8_t*)0x7fff001fec36 = 0x78;
    *(uint8_t*)0x7fff001fec35 = 0x17;
    *(uint8_t*)0x7fff001fec34 = 0x5a;
    *(uint8_t*)0x7fff001fec33 = 0xeb;
    *(uint8_t*)0x7fff001fec32 = 0xc6;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v3846;

    // 0x180707fba: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3864;

    // 0x180708006: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x4f;
    *(uint8_t*)0x7fff001fec3e = 0x3a;
    *(uint8_t*)0x7fff001fec3d = 0xd7;
    *(uint8_t*)0x7fff001fec3c = 0x23;
    *(uint8_t*)0x7fff001fec3b = 0x56;
    *(uint8_t*)0x7fff001fec3a = 0x8;
    *(uint8_t*)0x7fff001fec39 = 0x82;
    *(uint64_t*)0x7fff001fec38 = v3952;

    // 0x180708015: mov dword ptr [rbp - 0x12c], ecx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x180708020: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3983;

    // 0x180708037: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v4023;

    // 0x180708048: cmp r14, rax
    *(bytes<0>*)<sym> = 0x42f45a398d372463;

    // 0x18070804b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18070805b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x42f45a398d372464;

    // 0x180708061: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4069;

    // 0x180708074: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180708083: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4111;

    // 0x180708089: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18070808e: cmp r12d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807080a9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4182;

    // 0x1807080ad: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070814f: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x38;
    *(uint8_t*)0x7fff001fec4e = 0x19;
    *(uint8_t*)0x7fff001fec4d = 0x69;
    *(uint8_t*)0x7fff001fec4c = 0x58;
    *(uint8_t*)0x7fff001fec4b = 0x63;
    *(uint8_t*)0x7fff001fec4a = 0xd9;
    *(uint8_t*)0x7fff001fec49 = 0xf2;
    *(uint64_t*)0x7fff001fec48 = v4392;

    // 0x18070815c: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x18070819f: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v4372;

    // 0x1807081b5: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0xd;
    *(uint8_t*)0x7fff001fec56 = 0x5d;
    *(uint8_t*)0x7fff001fec55 = 0x44;
    *(uint8_t*)0x7fff001fec54 = 0xea;
    *(uint8_t*)0x7fff001fec53 = 0x7e;
    *(uint8_t*)0x7fff001fec52 = 0xd0;
    *(uint8_t*)0x7fff001fec51 = 0x78;
    *(uint64_t*)0x7fff001fec50 = v4509;

    // 0x1807081c2: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4527;

    // 0x18070820f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0xe5;
    *(uint8_t*)0x7fff001fec5e = 0x34;
    *(uint8_t*)0x7fff001fec5d = 0x5f;
    *(uint8_t*)0x7fff001fec5c = 0xd7;
    *(uint8_t*)0x7fff001fec5b = 0xdd;
    *(uint8_t*)0x7fff001fec5a = 0x4c;
    *(uint8_t*)0x7fff001fec59 = 0xe6;
    *(uint64_t*)0x7fff001fec58 = v4615;

    // 0x18070821e: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x18070823a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4646;

    // 0x180708270: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2838;

    // 0x180708282: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v4769;

    // 0x1807082e8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v4875;

    // 0x180708310: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x80;
    *(uint8_t*)0x7fff001fecb2 = 0x2e;
    *(uint8_t*)0x7fff001fecb1 = 0xb3;
    *(uint64_t*)0x7fff001fecb0 = v4920;

    // 0x18070831e: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v4947;

    // 0x180708339: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4971;

    // 0x180708344: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4990;

    // 0x18070835c: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x18;

    // 0x180708376: cmp edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807083ba: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807083d2: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070840b: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5130;

    // 0x180708423: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5278;

    // 0x180708433: cmp r13d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18070844a: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807084b0: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1807084c8: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807084dc: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180708524: cmp ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18070853b: cmp ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070858c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v5809;

    // 0x18070859d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5838;

    // 0x1807085ad: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5855;

    // 0x1807085b7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5429;

    // 0x1807085cd: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5909;

    // 0x1807085db: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1807085f3: cmp edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180708645: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x40;
    *(uint8_t*)0x7fff001fecc6 = 0x7a;
    *(uint8_t*)0x7fff001fecc5 = 0xff;
    *(uint8_t*)0x7fff001fecc4 = 0x85;
    *(uint8_t*)0x7fff001fecc3 = 0xd4;
    *(uint8_t*)0x7fff001fecc2 = 0x84;
    *(uint8_t*)0x7fff001fecc1 = 0x31;
    *(uint64_t*)0x7fff001fecc0 = v6064;

    // 0x180708650: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6083;

    // 0x18070866c: cmp esi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180708682: cmp edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807086b3: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6188;

    // 0x1807086bd: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v6224;

    // 0x1807086d1: cmp r11d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807086e8: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070873c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint64_t*)0x7fff001fed48 = v6408;

    // 0x18070874c: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180708761: cmp esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807087b6: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x48;
    *(uint8_t*)0x7fff001fec66 = 0x84;
    *(uint8_t*)0x7fff001fec65 = 0x56;
    *(uint8_t*)0x7fff001fec64 = 0x50;
    *(uint8_t*)0x7fff001fec63 = 0xf3;
    *(uint8_t*)0x7fff001fec62 = 0xd2;
    *(uint8_t*)0x7fff001fec61 = 0x57;
    *(uint64_t*)0x7fff001fec60 = v6573;

    // 0x1807087de: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x30;
    *(uint8_t*)0x7fff001fedb6 = 0xdf;
    *(uint8_t*)0x7fff001fedb5 = 0x6;
    *(uint8_t*)0x7fff001fedb4 = 0xb1;
    *(uint8_t*)0x7fff001fedb3 = 0x55;
    *(uint8_t*)0x7fff001fedb2 = 0x9f;
    *(uint8_t*)0x7fff001fedb1 = 0x4b;
    *(uint64_t*)0x7fff001fedb0 = v6615;

    // 0x18070881a: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x80;
    *(uint8_t*)0x7fff001feca2 = 0x2e;
    *(uint8_t*)0x7fff001feca1 = 0xb3;
    *(uint64_t*)0x7fff001feca0 = v6691;

    // 0x180708825: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6710;

    // 0x180708838: cmp edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x20;

    // 0x18070884e: cmp eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180708871: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xb1;
    *(uint8_t*)0x7fff001fedee = 0x58;
    *(uint8_t*)0x7fff001feded = 0xcc;
    *(uint8_t*)0x7fff001fedec = 0xc;
    *(uint8_t*)0x7fff001fedeb = 0x66;
    *(uint8_t*)0x7fff001fedea = 0x1c;
    *(uint8_t*)0x7fff001fede9 = 0xc5;
    *(uint64_t*)0x7fff001fede8 = v6799;

    // 0x180708879: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t109;
    *(uint8_t*)0x7fff001fec96 = t110;
    *(uint8_t*)0x7fff001fec95 = t111;
    *(uint8_t*)0x7fff001fec94 = t112;
    *(uint8_t*)0x7fff001fec93 = t113;
    *(uint8_t*)0x7fff001fec92 = t114;
    *(uint8_t*)0x7fff001fec91 = t115;
    *(uint64_t*)0x7fff001fec90 = v6812;

    // 0x180708887: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t116;
    *(uint8_t*)0x7fff001fec8e = t117;
    *(uint8_t*)0x7fff001fec8d = t118;
    *(uint8_t*)0x7fff001fec8c = t119;
    *(uint8_t*)0x7fff001fec8b = t120;
    *(uint8_t*)0x7fff001fec8a = t121;
    *(uint8_t*)0x7fff001fec89 = t122;
    *(uint64_t*)0x7fff001fec88 = v6825;

    // 0x180708895: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t123;
    *(uint8_t*)0x7fff001fec86 = t124;
    *(uint8_t*)0x7fff001fec85 = t125;
    *(uint8_t*)0x7fff001fec84 = t126;
    *(uint8_t*)0x7fff001fec83 = t127;
    *(uint8_t*)0x7fff001fec82 = t128;
    *(uint8_t*)0x7fff001fec81 = t129;
    *(uint64_t*)0x7fff001fec80 = v6838;

    // 0x1807088a3: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t130;
    *(uint8_t*)0x7fff001fec9e = t131;
    *(uint8_t*)0x7fff001fec9d = t132;
    *(uint8_t*)0x7fff001fec9c = t133;
    *(uint8_t*)0x7fff001fec9b = t134;
    *(uint8_t*)0x7fff001fec9a = t135;
    *(uint8_t*)0x7fff001fec99 = t136;
    *(uint64_t*)0x7fff001fec98 = v6851;

    // 0x1807088b1: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6864;

    // 0x1807088bf: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6877;

    // 0x1807088cd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6890;

    // 0x1807088d8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6903;

    // 0x1807088ea: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6918;

    // 0x1807088f8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6931;

    // 0x180708906: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t137;
    *(uint8_t*)0x7fff001fece6 = t138;
    *(uint8_t*)0x7fff001fece5 = t139;
    *(uint8_t*)0x7fff001fece4 = t140;
    *(uint8_t*)0x7fff001fece3 = t141;
    *(uint8_t*)0x7fff001fece2 = t142;
    *(uint8_t*)0x7fff001fece1 = t143;
    *(uint64_t*)0x7fff001fece0 = v6916;

    // 0x180708956: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180708969: cmp edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807089a6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7169;

    // 0x1807089bb: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x77;
    *(uint8_t*)0x7fff001fec7e = 0xf5;
    *(uint8_t*)0x7fff001fec7d = 0x7a;
    *(uint8_t*)0x7fff001fec7c = 0x97;
    *(uint8_t*)0x7fff001fec7b = 0x6a;
    *(uint8_t*)0x7fff001fec7a = 0x20;
    *(uint8_t*)0x7fff001fec79 = 0xb9;
    *(uint64_t*)0x7fff001fec78 = v7192;

    // 0x1807089d1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x90;
    *(uint8_t*)0x7fff001fed3e = 0x65;
    *(uint8_t*)0x7fff001fed3d = 0xa1;
    *(uint8_t*)0x7fff001fed3c = 0x25;
    *(uint8_t*)0x7fff001fed3b = 0x9b;
    *(uint8_t*)0x7fff001fed3a = 0x38;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v7219;

    // 0x1807089dc: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v7238;

    // 0x180708a11: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x57;
    *(uint8_t*)0x7fff001fed46 = 0x4f;
    *(uint8_t*)0x7fff001fed45 = 0xc0;
    *(uint8_t*)0x7fff001fed44 = 0x10;
    *(uint8_t*)0x7fff001fed43 = 0x6c;
    *(uint8_t*)0x7fff001fed42 = 0xfa;
    *(uint8_t*)0x7fff001fed41 = 0x14;
    *(uint64_t*)0x7fff001fed40 = v7307;

    // 0x180708a53: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7387;

    // 0x180708a5a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7406;

    // 0x180708a76: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v7427;

    // 0x180708bd4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb14ff24371115e50;

    // 0x180708c09: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7874;

    // 0x180708c21: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0xdb;
    *(uint8_t*)0x7fff001fed2e = 0xb8;
    *(uint8_t*)0x7fff001fed2d = 0x13;
    *(uint8_t*)0x7fff001fed2c = 0x9f;
    *(uint8_t*)0x7fff001fed2b = 0x2;
    *(uint8_t*)0x7fff001fed2a = 0x1c;
    *(uint8_t*)0x7fff001fed29 = 0x75;
    *(uint64_t*)0x7fff001fed28 = v7903;

    // 0x180708c36: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7931;

    // 0x180708cc6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8103;

    // 0x180708cdd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaa66039ea94b8621;

    // 0x180708ce5: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180708d2f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb5c4c1f1ef31320d;

    // 0x180708d4e: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180708d8a: mov dword ptr [rcx + rax], r9d
    *(uint32_t*)0x7fff001fece0 = 0x36;

    // 0x180708da3: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fec1f = 0x40;
    *(uint8_t*)0x7fff001fec1e = 0x7a;
    *(uint8_t*)0x7fff001fec1d = 0xff;
    *(uint8_t*)0x7fff001fec1c = 0x85;
    *(uint8_t*)0x7fff001fec1b = 0xd4;
    *(uint8_t*)0x7fff001fec1a = 0x84;
    *(uint8_t*)0x7fff001fec19 = 0x31;
    *(uint64_t*)0x7fff001fec18 = v8322;

    // 0x180708dbb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6a1696a6d59898c1;

    // 0x180708dc6: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180708dd7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8385;

    // 0x180708e64: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0xdd;
    *(uint8_t*)0x7fff001fed1e = 0x35;
    *(uint8_t*)0x7fff001fed1d = 0x30;
    *(uint8_t*)0x7fff001fed1c = 0xcd;
    *(uint8_t*)0x7fff001fed1b = 0x57;
    *(uint8_t*)0x7fff001fed1a = 0x5c;
    *(uint8_t*)0x7fff001fed19 = 0xbd;
    *(uint64_t*)0x7fff001fed18 = v8554;

    // 0x180708e82: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v8485;

    // 0x180708e99: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8620;

    // 0x180708ea1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8633;

    // 0x180708f2d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8807;

    // 0x180708f44: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3f17b3491ec3114d;

    // 0x180708f4b: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180708f96: mov qword ptr [r15 + rax], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x80;
    *(uint8_t*)0x7fff001fece2 = 0x2e;
    *(uint8_t*)0x7fff001fece1 = 0xb3;
    *(uint64_t*)0x7fff001fece0 = v8910;

    // 0x180708fb6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf490df52aefa81ee;

    // 0x180708fce: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18070900e: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint128_t*)0x7fff001ff110 = 0x10;

    // 0x180709026: cmp r14, rax
    *(bytes<0>*)<sym> = 0xedcc1380abb1d27f;

    // 0x180709031: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1807090af: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9110;

    // 0x1807090ba: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xec;
    *(uint8_t*)0x7fff001fee26 = 0x9e;
    *(uint8_t*)0x7fff001fee25 = 0x71;
    *(uint8_t*)0x7fff001fee24 = 0x7c;
    *(uint8_t*)0x7fff001fee23 = 0xb9;
    *(uint8_t*)0x7fff001fee22 = 0xda;
    *(uint8_t*)0x7fff001fee21 = 0x51;
    *(uint64_t*)0x7fff001fee20 = v9269;

    // 0x1807090f9: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9326;

    // 0x180709109: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9307;

    // 0x180709208: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = 0xec;
    *(uint8_t*)0x7fff001fee46 = 0x9e;
    *(uint8_t*)0x7fff001fee45 = 0x71;
    *(uint8_t*)0x7fff001fee44 = 0x7c;
    *(uint8_t*)0x7fff001fee43 = 0xb9;
    *(uint8_t*)0x7fff001fee42 = 0xda;
    *(uint8_t*)0x7fff001fee41 = 0x51;
    *(uint64_t*)0x7fff001fee40 = v9638;

    // 0x18070920c: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t144;
    *(uint8_t*)0x7fff001feebe = t145;
    *(uint8_t*)0x7fff001feebd = t146;
    *(uint8_t*)0x7fff001feebc = t147;
    *(uint8_t*)0x7fff001feebb = t148;
    *(uint8_t*)0x7fff001feeba = t149;
    *(uint8_t*)0x7fff001feeb9 = t150;
    *(uint64_t*)0x7fff001feeb8 = v9388;

    // 0x180709210: mov qword ptr [r13 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9557;

    // 0x180709234: mov qword ptr [r13 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t151;
    *(uint8_t*)0x7fff001feefe = t152;
    *(uint8_t*)0x7fff001feefd = t153;
    *(uint8_t*)0x7fff001feefc = t154;
    *(uint8_t*)0x7fff001feefb = t155;
    *(uint8_t*)0x7fff001feefa = t156;
    *(uint8_t*)0x7fff001feef9 = t157;
    *(uint64_t*)0x7fff001feef8 = v9718;

    // 0x1807092b1: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9846;

    // 0x1807093be: mov qword ptr [r12 + 0x148], r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9959;

    // 0x1807093cc: mov qword ptr [r12 + 0x140], rdi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9951;

    // 0x1807093da: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10234;

    // 0x1807093e2: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10226;

    // 0x180709490: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10412;

    // 0x180709498: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10461;

    // 0x1807094a0: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10453;

    // 0x180709500: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10588;

    // 0x1803ec76f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec774;

    // 0x1803ec77c: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc7;
    *(uint64_t*)0x7fff001feff8 = 0x1803ec781;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t158;
    *(uint8_t*)0x7fff001feff6 = t159;
    *(uint8_t*)0x7fff001feff5 = t160;
    *(uint8_t*)0x7fff001feff4 = t161;
    *(uint8_t*)0x7fff001feff3 = t162;
    *(uint8_t*)0x7fff001feff2 = t163;
    *(uint8_t*)0x7fff001feff1 = t164;
    *(uint64_t*)0x7fff001feff0 = v10867;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t165;
    *(uint8_t*)0x7fff001fefee = t166;
    *(uint8_t*)0x7fff001fefed = t167;
    *(uint8_t*)0x7fff001fefec = t168;
    *(uint8_t*)0x7fff001fefeb = t169;
    *(uint8_t*)0x7fff001fefea = t170;
    *(uint8_t*)0x7fff001fefe9 = t171;
    *(uint64_t*)0x7fff001fefe8 = v10871;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10881;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t172;
    *(uint8_t*)0x7fff001fefde = t173;
    *(uint8_t*)0x7fff001fefdd = t174;
    *(uint8_t*)0x7fff001fefdc = t175;
    *(uint8_t*)0x7fff001fefdb = t176;
    *(uint8_t*)0x7fff001fefda = t177;
    *(uint8_t*)0x7fff001fefd9 = t178;
    *(uint64_t*)0x7fff001fefd8 = v10887;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t179;
    *(uint8_t*)0x7fff001fefd6 = t180;
    *(uint8_t*)0x7fff001fefd5 = t181;
    *(uint8_t*)0x7fff001fefd4 = t182;
    *(uint8_t*)0x7fff001fefd3 = t183;
    *(uint8_t*)0x7fff001fefd2 = t184;
    *(uint8_t*)0x7fff001fefd1 = t185;
    *(uint64_t*)0x7fff001fefd0 = v10845;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t186;
    *(uint8_t*)0x7fff001fefce = t187;
    *(uint8_t*)0x7fff001fefcd = t188;
    *(uint8_t*)0x7fff001fefcc = t189;
    *(uint8_t*)0x7fff001fefcb = t190;
    *(uint8_t*)0x7fff001fefca = t191;
    *(uint8_t*)0x7fff001fefc9 = t192;
    *(uint64_t*)0x7fff001fefc8 = v10879;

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
    *(uint8_t*)0x0 = t193;
    *(uint8_t*)0x0 = t193;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t194;
    *(uint8_t*)0x0 = t194;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t195;
    *(uint8_t*)0x0 = t195;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t196;
    *(uint8_t*)0x0 = t196;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t197;
    *(uint8_t*)0x0 = t197;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t198;
    *(uint8_t*)0x0 = t198;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t199;
    *(uint8_t*)0x0 = t199;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t200;
    *(uint8_t*)0x0 = t200;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t201;
    *(uint8_t*)0x0 = t201;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t202;
    *(uint8_t*)0x0 = t202;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t203;
    *(uint8_t*)0x0 = t203;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t204;
    *(uint8_t*)0x0 = t204;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t205;
    *(uint8_t*)0x0 = t205;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t206;
    *(uint8_t*)0x0 = t206;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t207;
    *(uint8_t*)0x0 = t207;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t208;
    *(uint8_t*)0x0 = t208;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t209;
    *(uint8_t*)0x0 = t209;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t210;
    *(uint8_t*)0x0 = t210;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t211;
    *(uint8_t*)0x0 = t211;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t212;
    *(uint8_t*)0x0 = t212;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t213;
    *(uint8_t*)0x0 = t213;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t214;
    *(uint8_t*)0x0 = t214;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t215;
    *(uint8_t*)0x0 = t215;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t216;
    *(uint8_t*)0x0 = t216;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t217;
    *(uint8_t*)0x0 = t217;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t218;
    *(uint8_t*)0x0 = t218;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t219;
    *(uint8_t*)0x0 = t219;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t220;
    *(uint8_t*)0x0 = t220;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t221;
    *(uint8_t*)0x0 = t221;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t222;
    *(uint8_t*)0x0 = t222;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t223;
    *(uint8_t*)0x0 = t223;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t224;
    *(uint8_t*)0x0 = t224;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t225;
    *(uint8_t*)0x0 = t225;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t226;
    *(uint8_t*)0x0 = t226;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t227;
    *(uint8_t*)0x0 = t227;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t228;
    *(uint8_t*)0x0 = t228;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t229;
    *(uint8_t*)0x0 = t229;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t230;
    *(uint8_t*)0x0 = t230;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;
```
