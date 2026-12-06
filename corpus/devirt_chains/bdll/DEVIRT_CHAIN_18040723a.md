# Devirtualized pseudocode — chain bdll_18040723a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040723a` |
| seed | `0xb0dd2119b2674d30` |
| insns_emulated | `4000` |
| expected_insns | `1381` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd670` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1346 |
| raw mem_writes | 6420 |
| stmts after lifting | 2836 |
| constant-only writes before fold | 1941 |
| constant-only writes after fold  | 1941 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 1210 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd672
```

## CSE common sub-expressions

```
    t1 = (v6214 - v5980)
    t2 = (v6216 + v5982)
    t3 = (v6289 + v6224)
    t4 = (v8249 - v8242)
    t5 = (v8259 + v8251)
    t6 = (v8382 - v8384)
    t7 = (v8483 - v8476)
    t8 = (v8485 + v8493)
    t9 = (v8485 + v8534)
   t10 = (v8703 - v8696)
   t11 = (v8713 + v8705)
   t12 = (v9226 + v3980)
   t13 = (v9243 - v9233)
   t14 = (v9253 + v9245)
   t15 = (v9255 + v7611)
   t16 = (v9285 + v9277)
   t17 = (v9277 + v8127)
   t18 = (v9317 + v9309)
   t19 = (v9343 + v9335)
   t20 = (v9811 * v9809)
   t21 = (v9817 >> 0x20)
   t22 = (v9826 >> 0x3c)
   t23 = (v9819 >> (zext<64>(extract<7:0>(v9828)) & 0x3f))
   t24 = (v9835 ^ v9813)
   t25 = (v9842 * v9809)
   t26 = (v9849 ^ v9807)
   t27 = (v9860 * v9853)
   t28 = -(v9862)
   t29 = (v9878 * v9853)
   t30 = -(v9880)
   t31 = (v9896 * v9853)
   t32 = -(v9898)
   t33 = (v9914 * v9853)
   t34 = -(v9916)
   t35 = (v9932 * v9853)
   t36 = (v9938 ^ v9807)
   t37 = (v9940 ^ v9934)
   t38 = (v9954 * v9853)
   t39 = (v9960 - v9956)
   t40 = extract<63:56>(v2059)
   t41 = extract<55:48>(v2059)
   t42 = extract<47:40>(v2059)
   t43 = extract<39:32>(v2059)
   t44 = extract<31:24>(v2059)
   t45 = extract<23:16>(v2059)
   t46 = extract<15:8>(v2059)
   t47 = extract<63:56>(v2050)
   t48 = extract<55:48>(v2050)
   t49 = extract<47:40>(v2050)
   t50 = extract<39:32>(v2050)
   t51 = extract<31:24>(v2050)
   t52 = extract<23:16>(v2050)
   t53 = extract<15:8>(v2050)
   t54 = extract<63:56>(v2056)
   t55 = extract<55:48>(v2056)
   t56 = extract<47:40>(v2056)
   t57 = extract<39:32>(v2056)
   t58 = extract<31:24>(v2056)
   t59 = extract<23:16>(v2056)
   t60 = extract<15:8>(v2056)
   t61 = extract<63:56>(v2048)
   t62 = extract<55:48>(v2048)
   t63 = extract<47:40>(v2048)
   t64 = extract<39:32>(v2048)
   t65 = extract<31:24>(v2048)
   t66 = extract<23:16>(v2048)
   t67 = extract<15:8>(v2048)
   t68 = extract<63:56>(v2049)
   t69 = extract<55:48>(v2049)
   t70 = extract<47:40>(v2049)
   t71 = extract<39:32>(v2049)
   t72 = extract<31:24>(v2049)
   t73 = extract<23:16>(v2049)
   t74 = extract<15:8>(v2049)
   t75 = extract<63:56>(v2055)
   t76 = extract<55:48>(v2055)
   t77 = extract<47:40>(v2055)
   t78 = extract<39:32>(v2055)
   t79 = extract<31:24>(v2055)
   t80 = extract<23:16>(v2055)
   t81 = extract<15:8>(v2055)
   t82 = extract<63:56>(v2054)
   t83 = extract<55:48>(v2054)
   t84 = extract<47:40>(v2054)
   t85 = extract<39:32>(v2054)
   t86 = extract<31:24>(v2054)
   t87 = extract<23:16>(v2054)
   t88 = extract<15:8>(v2054)
   t89 = extract<63:56>(v2051)
   t90 = extract<55:48>(v2051)
   t91 = extract<47:40>(v2051)
   t92 = extract<39:32>(v2051)
   t93 = extract<31:24>(v2051)
   t94 = extract<23:16>(v2051)
   t95 = extract<15:8>(v2051)
   t96 = extract<63:56>(v2247)
   t97 = extract<55:48>(v2247)
   t98 = extract<47:40>(v2247)
   t99 = extract<39:32>(v2247)
  t100 = extract<31:24>(v2247)
  t101 = extract<23:16>(v2247)
  t102 = extract<15:8>(v2247)
  t103 = extract<63:56>(v2058)
  t104 = extract<55:48>(v2058)
  t105 = extract<47:40>(v2058)
  t106 = extract<39:32>(v2058)
  t107 = extract<31:24>(v2058)
  t108 = extract<23:16>(v2058)
  t109 = extract<15:8>(v2058)
  t110 = extract<63:56>(v2053)
  t111 = extract<55:48>(v2053)
  t112 = extract<47:40>(v2053)
  t113 = extract<39:32>(v2053)
  t114 = extract<31:24>(v2053)
  t115 = extract<23:16>(v2053)
  t116 = extract<15:8>(v2053)
  t117 = extract<63:56>(v2057)
  t118 = extract<55:48>(v2057)
  t119 = extract<47:40>(v2057)
  t120 = extract<39:32>(v2057)
  t121 = extract<31:24>(v2057)
  t122 = extract<23:16>(v2057)
  t123 = extract<15:8>(v2057)
  t124 = extract<63:56>(v3915)
  t125 = extract<55:48>(v3915)
  t126 = extract<47:40>(v3915)
  t127 = extract<39:32>(v3915)
  t128 = extract<31:24>(v3915)
  t129 = extract<23:16>(v3915)
  t130 = extract<15:8>(v3915)
  t131 = extract<63:56>(v3941)
  t132 = extract<55:48>(v3941)
  t133 = extract<47:40>(v3941)
  t134 = extract<39:32>(v3941)
  t135 = extract<31:24>(v3941)
  t136 = extract<23:16>(v3941)
  t137 = extract<15:8>(v3941)
  t138 = extract<63:56>(v3954)
  t139 = extract<55:48>(v3954)
  t140 = extract<47:40>(v3954)
  t141 = extract<39:32>(v3954)
  t142 = extract<31:24>(v3954)
  t143 = extract<23:16>(v3954)
  t144 = extract<15:8>(v3954)
  t145 = extract<63:56>(v3980)
  t146 = extract<55:48>(v3980)
  t147 = extract<47:40>(v3980)
  t148 = extract<39:32>(v3980)
  t149 = extract<31:24>(v3980)
  t150 = extract<23:16>(v3980)
  t151 = extract<15:8>(v3980)
  t152 = extract<63:56>(v3993)
  t153 = extract<55:48>(v3993)
  t154 = extract<47:40>(v3993)
  t155 = extract<39:32>(v3993)
  t156 = extract<31:24>(v3993)
  t157 = extract<23:16>(v3993)
  t158 = extract<15:8>(v3993)
  t159 = extract<63:56>(v4032)
  t160 = extract<55:48>(v4032)
  t161 = extract<47:40>(v4032)
  t162 = extract<39:32>(v4032)
  t163 = extract<31:24>(v4032)
  t164 = extract<23:16>(v4032)
  t165 = extract<15:8>(v4032)
  t166 = extract<63:56>(v8455)
  t167 = extract<55:48>(v8455)
  t168 = extract<47:40>(v8455)
  t169 = extract<39:32>(v8455)
  t170 = extract<31:24>(v8455)
  t171 = extract<23:16>(v8455)
  t172 = extract<15:8>(v8455)
  t173 = extract<63:56>(v9357)
  t174 = extract<55:48>(v9357)
  t175 = extract<47:40>(v9357)
  t176 = extract<39:32>(v9357)
  t177 = extract<31:24>(v9357)
  t178 = extract<23:16>(v9357)
  t179 = extract<15:8>(v9357)
  t180 = extract<63:56>(v9669)
  t181 = extract<55:48>(v9669)
  t182 = extract<47:40>(v9669)
  t183 = extract<39:32>(v9669)
  t184 = extract<31:24>(v9669)
  t185 = extract<23:16>(v9669)
  t186 = extract<15:8>(v9669)
  t187 = extract<63:56>(v9673)
  t188 = extract<55:48>(v9673)
  t189 = extract<47:40>(v9673)
  t190 = extract<39:32>(v9673)
  t191 = extract<31:24>(v9673)
  t192 = extract<23:16>(v9673)
  t193 = extract<15:8>(v9673)
  t194 = extract<63:56>(v9689)
  t195 = extract<55:48>(v9689)
  t196 = extract<47:40>(v9689)
  t197 = extract<39:32>(v9689)
  t198 = extract<31:24>(v9689)
  t199 = extract<23:16>(v9689)
  t200 = extract<15:8>(v9689)
  t201 = extract<7:0>(v9956)
  t202 = (0x2 * extract<7:0>(v9956))
  t203 = (0x3 * extract<7:0>(v9956))
  t204 = (0x4 * extract<7:0>(v9956))
  t205 = (0x5 * extract<7:0>(v9956))
  t206 = (0x6 * extract<7:0>(v9956))
  t207 = (0x7 * extract<7:0>(v9956))
  t208 = (0x8 * extract<7:0>(v9956))
  t209 = (0x9 * extract<7:0>(v9956))
  t210 = (0xa * extract<7:0>(v9956))
  t211 = (0xb * extract<7:0>(v9956))
  t212 = (0xc * extract<7:0>(v9956))
  t213 = (0xd * extract<7:0>(v9956))
  t214 = (0xe * extract<7:0>(v9956))
  t215 = (0xf * extract<7:0>(v9956))
  t216 = (0x10 * extract<7:0>(v9956))
  t217 = (0x11 * extract<7:0>(v9956))
  t218 = (0x12 * extract<7:0>(v9956))
  t219 = (0x13 * extract<7:0>(v9956))
  t220 = (0x14 * extract<7:0>(v9956))
  t221 = (0x15 * extract<7:0>(v9956))
  t222 = (0x16 * extract<7:0>(v9956))
  t223 = (0x17 * extract<7:0>(v9956))
  t224 = (0x18 * extract<7:0>(v9956))
  t225 = (0x19 * extract<7:0>(v9956))
  t226 = (0x1a * extract<7:0>(v9956))
  t227 = (0x1b * extract<7:0>(v9956))
  t228 = (0x1c * extract<7:0>(v9956))
  t229 = (0x1d * extract<7:0>(v9956))
  t230 = (0x1e * extract<7:0>(v9956))
  t231 = (0x1f * extract<7:0>(v9956))
  t232 = (0x20 * extract<7:0>(v9956))
  t233 = (0x21 * extract<7:0>(v9956))
  t234 = (0x22 * extract<7:0>(v9956))
  t235 = (0x23 * extract<7:0>(v9956))
  t236 = (0x24 * extract<7:0>(v9956))
  t237 = (0x25 * extract<7:0>(v9956))
  t238 = (0x26 * extract<7:0>(v9956))
  t239 = (0x27 * extract<7:0>(v9956))
  t240 = (0x28 * extract<7:0>(v9956))
  t241 = (0x29 * extract<7:0>(v9956))
  t242 = (0x2a * extract<7:0>(v9956))
  t243 = (0x2b * extract<7:0>(v9956))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18157e2c3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816873d5: mov rbp, rsp
    rbp = v2783;

    // 0x1816873df: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1816873f1: mov rdx, rax
    rdx = v2805;

    // 0x1816873fb: mov rdx, rax
    rdx = v2805;

    // 0x181687406: mov rsi, r12
    rsi = v2673;

    // 0x181687414: mov r11, rax
    r11 = v2805;

    // 0x181687417: mov rax, r12
    rax = v2862;

    // 0x181687428: or rdx, rax
    rdx = v2868;

    // 0x181687435: mov r8, r11
    r8 = v2864;

    // 0x181687438: xor r8, rdi
    r8 = v2905;

    // 0x18168743f: mov rax, r8
    rax = v2916;

    // 0x181687446: mov r13, qword ptr [rsi + 0x1a0]
    r13 = v2744;

    // 0x181687458: mov rsi, r8
    rsi = v2916;

    // 0x181687473: mov r9, r11
    r9 = v2864;

    // 0x181687476: xor r9, r8
    r9 = v2975;

    // 0x18168747d: mov rax, r9
    rax = v2986;

    // 0x181687484: mov r10, r9
    r10 = v2986;

    // 0x1816874a4: mov rdi, r10
    rdi = v3030;

    // 0x1816874b4: mov r9, r11
    r9 = v2864;

    // 0x1816874b7: xor r9, r8
    r9 = v3054;

    // 0x1816874be: mov rax, r9
    rax = v3065;

    // 0x1816874c5: mov r10, r9
    r10 = v3065;

    // 0x181687507: or rcx, rax
    rcx = v3104;

    // 0x181687518: mov r9, r11
    r9 = v2864;

    // 0x18168751b: xor r9, r8
    r9 = v3164;

    // 0x181687522: mov rax, r9
    rax = v3175;

    // 0x181687529: mov rbx, r9
    rbx = v3175;

    // 0x18168755c: imul r14, rax
    r14 = v3140;

    // 0x18168756c: mov rdi, r13
    rdi = v2929;

    // 0x181687586: mov rsi, r13
    rsi = v3304;

    // 0x1816875ad: mov r8, rdi
    r8 = v3271;

    // 0x1816875c5: mov r15, r11
    r15 = v2864;

    // 0x1816875c8: mov rax, r11
    rax = v2864;

    // 0x1816875d5: mov r9, r11
    r9 = v2864;

    // 0x1816875f1: mov rdi, r11
    rdi = v2864;

    // 0x1816875f4: xor rdi, rdx
    rdi = v3442;

    // 0x1816875fb: mov rax, rdi
    rax = v3453;

    // 0x18168760d: mov r8, rdi
    r8 = v3453;

    // 0x18168761f: or r9, r12
    r9 = v3399;

    // 0x181687633: mov r12, r15
    r12 = v3377;

    // 0x181687636: xor r12, rdx
    r12 = v3528;

    // 0x18168763d: mov rax, r12
    rax = v3539;

    // 0x181687644: mov rdi, r12
    rdi = v3539;

    // 0x181687673: mov rax, r15
    rax = v3377;

    // 0x181687676: xor rax, r10
    rax = v3599;

    // 0x18168767d: mov r8, rax
    r8 = v3610;

    // 0x181687684: mov r12, rax
    r12 = v3610;

    // 0x1816876cf: mov rax, r15
    rax = v3377;

    // 0x1816876d2: xor rax, rbx
    rax = v3700;

    // 0x1816876d9: mov rdx, rax
    rdx = v3711;

    // 0x1816876e0: mov r10, rax
    r10 = v3711;

    // 0x181687714: mov r10, rax
    r10 = v3776;

    // 0x18168771e: sub r9, rsi
    r9 = v3800;

    // 0x181687721: add r9, r8
    r9 = v3808;

    // 0x181687724: mov r11, qword ptr [rbp - 0x60]
    r11 = v3362;

    // 0x181687738: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3271;

    // 0x181687742: sub r13, rsi
    r13 = v3304;

    // 0x181687745: add rsi, r14
    rsi = v3294;

    // 0x181687748: sub r13, r9
    r13 = v3851;

    // 0x18168774b: add rsi, r9
    rsi = v3859;

    // 0x181687752: mov r12, rdx
    r12 = v3849;

    // 0x181687759: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x181687760: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x18168776a: mov rax, qword ptr [rdx + 8]
    rax = v2059;

    // 0x181687775: mov r9, qword ptr [rdx + 0x50]
    r9 = v2234;

    // 0x181687780: mov rax, qword ptr [rdx + 0x78]
    rax = v2048;

    // 0x181687788: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x181687796: mov rax, qword ptr [rdx + 0xc0]
    rax = v2398;

    // 0x1816877a1: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x1816877af: mov rax, qword ptr [rdx + 0x120]
    rax = v2058;

    // 0x1816877d9: mov rax, qword ptr [rdx + 0x178]
    rax = v2057;

    // 0x1816877fc: mov rdx, qword ptr [rdx + 0x198]
    rdx = v2729;

    // 0x181687816: sub rdi, r15
    rdi = v4084;

    // 0x181687819: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3240;

    // 0x18168781d: mov rdx, rcx
    rdx = v4094;

    // 0x181687820: imul rdx, rdi
    rdx = v4086;

    // 0x18168782b: mov rax, r14
    rax = v4102;

    // 0x18168782e: sub rax, r15
    rax = v4104;

    // 0x18168783b: add rdx, r15
    rdx = v4098;

    // 0x181687842: mov rsi, rax
    rsi = v4114;

    // 0x181687845: mov r10, qword ptr [rbp - 0x30]
    r10 = v3281;

    // 0x18168784d: add rdx, rsi
    rdx = v4134;

    // 0x181687850: sub rdi, rsi
    rdi = v4126;

    // 0x181687853: sub rax, rsi
    rax = v4114;

    // 0x18168785a: add rdx, rdi
    rdx = v4161;

    // 0x18168785d: sub rax, rdi
    rax = v4177;

    // 0x18168789e: add rdi, r8
    rdi = v4251;

    // 0x1816878ad: mov rax, rsi
    rax = v4286;

    // 0x1816878c1: mov r15, qword ptr [rbp - 0x28]
    r15 = v2831;

    // 0x1816878cf: or rdx, rax
    rdx = v4292;

    // 0x1816878d9: mov rax, r12
    rax = v4333;

    // 0x1816878df: imul rax, rcx
    rax = v4337;

    // 0x1816878e6: mov rdx, r14
    rdx = v4102;

    // 0x1816878ec: mov rdi, rdx
    rdi = v4359;

    // 0x181687904: mov r14, qword ptr [rbp - 8]
    r14 = v3408;

    // 0x181687913: or r8, rsi
    r8 = v4375;

    // 0x181687916: mov rsi, r12
    rsi = v4333;

    // 0x181687919: mov rcx, r12
    rcx = v4333;

    // 0x18168791f: mov r9, qword ptr [rbp - 0x18]
    r9 = v3776;

    // 0x18168792a: sub r8, rdi
    r8 = v4434;

    // 0x18168792d: add r8, rsi
    r8 = v4442;

    // 0x181687930: sub rdx, rdi
    rdx = v4359;

    // 0x181687933: add rdi, rax
    rdi = v4349;

    // 0x18168793a: sub rdx, r8
    rdx = v4458;

    // 0x18168793d: add rdi, r8
    rdi = v4466;

    // 0x181687940: mov rax, rbx
    rax = v3839;

    // 0x181687956: mov r10, qword ptr [rbp - 0x50]
    r10 = v3849;

    // 0x181687963: mov r12, qword ptr [rbp - 0x70]
    r12 = v3377;

    // 0x18168796c: mov rax, rsi
    rax = v4560;

    // 0x181687972: mov r13, qword ptr [rbp - 0x40]
    r13 = v2811;

    // 0x181687983: or rdi, rax
    rdi = v4564;

    // 0x181687986: mov rdx, rcx
    rdx = v4418;

    // 0x18168798c: mov r15, qword ptr [rbp - 0x20]
    r15 = v3240;

    // 0x181687990: imul rdx, r15
    rdx = v4607;

    // 0x1816879a1: mov rdi, rax
    rdi = v4631;

    // 0x1816879c5: or r8, rsi
    r8 = v4647;

    // 0x1816879d2: sub r8, rdi
    r8 = v4698;

    // 0x1816879d5: add r8, rcx
    r8 = v4706;

    // 0x1816879d8: sub rax, rdi
    rax = v4631;

    // 0x1816879db: add rdi, rdx
    rdi = v4621;

    // 0x1816879de: mov rbx, r11
    rbx = v3824;

    // 0x1816879e5: sub rax, r8
    rax = v4722;

    // 0x1816879e8: add rdi, r8
    rdi = v4730;

    // 0x1816879eb: mov r11, qword ptr [rbp - 0x48]
    r11 = v3271;

    // 0x181687a18: mov rcx, r12
    rcx = v4558;

    // 0x181687a20: mov r8, rdx
    r8 = v4822;

    // 0x181687a33: mov r9, qword ptr [rbp - 0x28]
    r9 = v2831;

    // 0x181687a45: or r14, r8
    r14 = v4828;

    // 0x181687a5f: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3928;

    // 0x181687a73: mov rax, r12
    rax = v4905;

    // 0x181687a80: mov r8, r15
    r8 = v4615;

    // 0x181687a83: imul rax, r15
    rax = v4920;

    // 0x181687a8e: mov rdi, r15
    rdi = v4934;

    // 0x181687a9a: mov r14, qword ptr [rbp - 0x30]
    r14 = v3281;

    // 0x181687aaa: mov rsi, rax
    rsi = v4979;

    // 0x181687abe: or rdi, rsi
    rdi = v4983;

    // 0x181687ac1: mov r13, r12
    r13 = v4905;

    // 0x181687ac4: mov r9, r12
    r9 = v4905;

    // 0x181687aca: imul r9, r8
    r9 = v5026;

    // 0x181687ad1: mov rdi, r15
    rdi = v4934;

    // 0x181687ad7: mov r8, rdi
    r8 = v5048;

    // 0x181687ade: mov rbx, r14
    rbx = v4962;

    // 0x181687aee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3381;

    // 0x181687af5: mov rsi, qword ptr [rbp - 8]
    rsi = v3408;

    // 0x181687b00: or rsi, rdx
    rsi = v5066;

    // 0x181687b07: mov rdx, r12
    rdx = v4905;

    // 0x181687b0d: mov r15, qword ptr [rbp - 0x18]
    r15 = v3776;

    // 0x181687b18: sub rsi, r8
    rsi = v5134;

    // 0x181687b1b: add rsi, rdx
    rsi = v5142;

    // 0x181687b1e: sub rdi, r8
    rdi = v5048;

    // 0x181687b21: add r8, r9
    r8 = v5038;

    // 0x181687b24: mov r14, qword ptr [rbp - 0x60]
    r14 = v3362;

    // 0x181687b2c: sub rdi, rsi
    rdi = v5158;

    // 0x181687b2f: add r8, rsi
    r8 = v5166;

    // 0x181687b4c: mov r12, r11
    r12 = v4760;

    // 0x181687b73: add rsi, r9
    rsi = v5252;

    // 0x181687b76: mov r9, qword ptr [rbp - 0x50]
    r9 = v3849;

    // 0x181687b82: mov r11, qword ptr [rbp - 0x70]
    r11 = v3377;

    // 0x181687b9b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2831;

    // 0x181687ba6: or rdi, rdx
    rdi = v5287;

    // 0x181687ba9: mov rdx, r13
    rdx = v5022;

    // 0x181687baf: imul rdx, qword ptr [rbp - 0x20]
    rdx = v5328;

    // 0x181687bbb: mov rsi, r8
    rsi = v5340;

    // 0x181687bed: mov rbx, qword ptr [rbp - 8]
    rbx = v3408;

    // 0x181687bfa: or rsi, rax
    rsi = v5398;

    // 0x181687bfd: mov rax, r13
    rax = v5022;

    // 0x181687c03: mov rcx, r15
    rcx = v5128;

    // 0x181687c0a: mov rdx, r8
    rdx = v5340;

    // 0x181687c0d: mov r13, r8
    r13 = v5340;

    // 0x181687c13: add rsi, rax
    rsi = v5432;

    // 0x181687c16: sub rdx, rax
    rdx = v5459;

    // 0x181687c23: imul rdx, r10
    rdx = v5475;

    // 0x181687c56: mov r15, r11
    r15 = v5281;

    // 0x181687c5d: mov rax, r14
    rax = v5396;

    // 0x181687c67: mov r9, rbx
    r9 = v5413;

    // 0x181687c7a: or r8, rdi
    r8 = v5544;

    // 0x181687c84: mov rdx, r12
    rdx = v5604;

    // 0x181687c8e: mov r11, rcx
    r11 = v5449;

    // 0x181687c91: mov rsi, r13
    rsi = v5457;

    // 0x181687c97: lea rdi, [rdx + r8]
    rdi = v5597;

    // 0x181687c9b: sub rsi, rdx
    rsi = v5624;

    // 0x181687c9e: imul rsi, r10
    rsi = v5634;

    // 0x181687ca7: mov rbx, r15
    rbx = v5538;

    // 0x181687cbf: or rdi, rdx
    rdi = v5669;

    // 0x181687cc2: mov rdx, r12
    rdx = v5604;

    // 0x181687ccc: mov rsi, r13
    rsi = v5457;

    // 0x181687ccf: mov r12, r13
    r12 = v5457;

    // 0x181687cd5: lea r14, [rdx + rdi]
    r14 = v5701;

    // 0x181687cd9: sub rsi, rdx
    rsi = v5726;

    // 0x181687cdc: imul rsi, r10
    rsi = v5736;

    // 0x181687ce7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3381;

    // 0x181687cf9: or r15, rdx
    r15 = v5750;

    // 0x181687d0a: mov r13, rdi
    r13 = v5800;

    // 0x181687d14: mov rdx, r12
    rdx = v5724;

    // 0x181687d1a: sub rdx, r13
    rdx = v5818;

    // 0x181687d1d: imul rdx, r10
    rdx = v5826;

    // 0x181687d28: mov rcx, r9
    rcx = v5559;

    // 0x181687d38: or rcx, r8
    rcx = v5793;

    // 0x181687d4a: mov rax, r12
    rax = v5724;

    // 0x181687d50: sub rax, rdi
    rax = v5936;

    // 0x181687d53: imul rax, r10
    rax = v5944;

    // 0x181687d65: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3271;

    // 0x181687d6c: mov rcx, r12
    rcx = v5724;

    // 0x181687d6f: mov r8, r12
    r8 = v5724;

    // 0x181687d72: mov r14, qword ptr [rbp - 0x80]
    r14 = v3967;

    // 0x181687d89: mov rcx, rax
    rcx = v6002;

    // 0x181687da1: sub rsi, rcx
    rsi = v6025;

    // 0x181687db1: sub rax, rcx
    rax = v6002;

    // 0x181687db7: add r9, rcx
    r9 = v6059;

    // 0x181687dba: mov r11, qword ptr [rbp - 0x60]
    r11 = v3362;

    // 0x181687dc2: sub rax, rdi
    rax = v6051;

    // 0x181687dc5: add r9, rdi
    r9 = v6067;

    // 0x181687dcd: add r9, rax
    r9 = v6089;

    // 0x181687dd7: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4869;

    // 0x181687dde: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5100;

    // 0x181687de9: mov rax, rbx
    rax = v5665;

    // 0x181687dec: sbb rax, rbx
    rax = v6143;

    // 0x181687df6: mov rsi, rax
    rsi = v6145;

    // 0x181687e01: add rcx, r12
    rcx = v6120;

    // 0x181687e15: mov r11, rbx
    r11 = v5665;

    // 0x181687e18: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3941;

    // 0x181687e1c: sub rsi, r8
    rsi = t1;

    // 0x181687e1f: add rsi, r14
    rsi = t2;

    // 0x181687e39: mov r10, rbx
    r10 = v5665;

    // 0x181687e3c: xor r10, r9
    r10 = v6241;

    // 0x181687e43: mov rax, r10
    rax = v6252;

    // 0x181687e4a: mov rdi, r10
    rdi = v6252;

    // 0x181687e67: add rax, rsi
    rax = t3;

    // 0x181687e6a: mov r12, rax
    r12 = v6297;

    // 0x181687e7e: mov r9, r11
    r9 = v6212;

    // 0x181687e81: xor r9, r8
    r9 = v6318;

    // 0x181687e88: mov rax, r9
    rax = v6329;

    // 0x181687e8f: mov rsi, r9
    rsi = v6329;

    // 0x181687ebd: mov r8, r11
    r8 = v6212;

    // 0x181687ec0: xor r8, rdi
    r8 = v6390;

    // 0x181687ec7: mov rax, r8
    rax = v6401;

    // 0x181687ece: mov r9, r8
    r9 = v6401;

    // 0x181687efc: mov r9, r11
    r9 = v6212;

    // 0x181687eff: xor r9, r8
    r9 = v6461;

    // 0x181687f06: mov rax, r9
    rax = v6472;

    // 0x181687f0d: mov r10, r9
    r10 = v6472;

    // 0x181687f60: mov rbx, rax
    rbx = v6584;

    // 0x181687f74: mov r9, r11
    r9 = v6212;

    // 0x181687f77: xor r9, r8
    r9 = v6604;

    // 0x181687f7e: mov rsi, r9
    rsi = v6615;

    // 0x181687f8b: mov rdi, r9
    rdi = v6615;

    // 0x181687fa5: mov r12, r11
    r12 = v6212;

    // 0x181687fa8: xor r12, r10
    r12 = v6672;

    // 0x181687faf: mov rsi, r12
    rsi = v6683;

    // 0x181687fb6: mov r9, r12
    r9 = v6683;

    // 0x181687fdb: mov r10, r11
    r10 = v6212;

    // 0x181687fde: xor r10, r8
    r10 = v6738;

    // 0x181687fe5: mov rsi, r10
    rsi = v6749;

    // 0x181687fec: mov r12, r10
    r12 = v6749;

    // 0x18168802c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3281;

    // 0x181688041: sub r12, r14
    r12 = v6857;

    // 0x18168804b: lea rdi, [r13 + r15]
    rdi = v5784;

    // 0x18168805e: mov r15, r11
    r15 = v6212;

    // 0x181688061: xor r15, r10
    r15 = v6882;

    // 0x181688068: mov rsi, r15
    rsi = v6893;

    // 0x18168806f: mov r13, r15
    r13 = v6893;

    // 0x18168807c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5834;

    // 0x18168808f: mov r15, rbx
    r15 = v6958;

    // 0x1816880a7: mov r10, rdx
    r10 = v6991;

    // 0x1816880b4: mov rdi, r11
    rdi = v6212;

    // 0x1816880b7: xor rdi, rdx
    rdi = v6995;

    // 0x1816880be: mov rsi, rdi
    rsi = v7006;

    // 0x1816880c5: mov r8, rdi
    r8 = v7006;

    // 0x1816880dc: add r12, r14
    r12 = v6818;

    // 0x1816880df: sub r8, r12
    r8 = v7050;

    // 0x181688104: mov r8, r11
    r8 = v6212;

    // 0x181688107: xor r8, rdi
    r8 = v7103;

    // 0x18168810e: mov rax, r8
    rax = v7114;

    // 0x181688115: mov rsi, r8
    rsi = v7114;

    // 0x18168812c: add rbx, r12
    rbx = v7057;

    // 0x181688140: mov r8, r11
    r8 = v6212;

    // 0x181688143: mov r14, r11
    r14 = v6212;

    // 0x181688146: xor r8, rdi
    r8 = v7172;

    // 0x18168814d: mov rax, r8
    rax = v7185;

    // 0x181688154: mov r9, r8
    r9 = v7185;

    // 0x181688168: mov rax, qword ptr [rbp - 0x48]
    rax = v3271;

    // 0x18168816c: mov r8, qword ptr [rbp - 0x60]
    r8 = v3362;

    // 0x18168817d: sub rcx, rbx
    rcx = v7240;

    // 0x1816881b7: mov r9, r14
    r9 = v7176;

    // 0x1816881ba: xor r9, rdi
    r9 = v7313;

    // 0x1816881c1: mov rax, r9
    rax = v7324;

    // 0x1816881c8: mov r10, r9
    r10 = v7324;

    // 0x1816881f5: mov rax, qword ptr [rbp - 8]
    rax = v5893;

    // 0x1816881f9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5919;

    // 0x1816881fd: lea r9, [rcx + rax]
    r9 = v7401;

    // 0x181688219: mov r11, r14
    r11 = v7176;

    // 0x18168821c: xor r11, r10
    r11 = v7418;

    // 0x181688223: mov rax, r11
    rax = v7429;

    // 0x18168822a: mov r15, r11
    r15 = v7429;

    // 0x181688237: mov rax, qword ptr [rbp - 0x20]
    rax = v5952;

    // 0x18168826d: mov r11, r14
    r11 = v7176;

    // 0x181688270: xor r11, r10
    r11 = v7529;

    // 0x181688277: mov rax, r11
    rax = v7540;

    // 0x18168827e: mov r8, r11
    r8 = v7540;

    // 0x1816882a9: mov rax, r8
    rax = v7611;

    // 0x1816882ac: sub rax, rbx
    rax = v7629;

    // 0x1816882af: mov r9, qword ptr [rbp - 0x18]
    r9 = v7263;

    // 0x1816882b3: sub rax, r9
    rax = v7631;

    // 0x1816882cd: mov r8, qword ptr [rbp - 0x98]
    r8 = v4060;

    // 0x1816882d4: mov r14, r8
    r14 = v7661;

    // 0x1816882de: mov rsi, r14
    rsi = v7672;

    // 0x1816882e5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3271;

    // 0x1816882ef: mov rdi, r14
    rdi = v7672;

    // 0x181688309: mov r12, r8
    r12 = v7661;

    // 0x181688313: mov rsi, r12
    rsi = v7742;

    // 0x18168831a: mov r14, r12
    r14 = v7742;

    // 0x18168833f: mov r15, r8
    r15 = v7661;

    // 0x181688349: mov rsi, r15
    rsi = v7808;

    // 0x181688350: mov r12, r15
    r12 = v7808;

    // 0x181688387: mov r13, qword ptr [rbp - 0x50]
    r13 = v3849;

    // 0x181688392: add r12, rbx
    r12 = v7153;

    // 0x18168839f: sub r11, r12
    r11 = v7902;

    // 0x1816883d1: mov r9, r8
    r9 = v7661;

    // 0x1816883db: mov rdi, r9
    rdi = v7955;

    // 0x1816883e2: mov rsi, r9
    rsi = v7955;

    // 0x1816883f9: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6101;

    // 0x181688427: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6532;

    // 0x181688437: mov r13, rdi
    r13 = v8070;

    // 0x18168844b: mov rsi, r8
    rsi = v8083;

    // 0x181688452: mov r15, r8
    r15 = v8083;

    // 0x18168845c: shr r15, cl
    r15 = v8100;

    // 0x181688469: mov rax, r15
    rax = v8127;

    // 0x18168846c: sub rax, rbx
    rax = v8134;

    // 0x18168846f: sub rax, qword ptr [rbp - 0x18]
    rax = v8136;

    // 0x181688473: sub rax, r10
    rax = v8144;

    // 0x181688476: sub rax, r11
    rax = v8152;

    // 0x18168848c: add r12, qword ptr [rbp - 0xf8]
    r12 = v3902;

    // 0x181688493: add r12, r11
    r12 = v8187;

    // 0x1816884a7: add rax, rcx
    rax = v8205;

    // 0x1816884aa: mov r8, rax
    r8 = v8217;

    // 0x1816884be: mov r14, qword ptr [rbp - 0x48]
    r14 = v3271;

    // 0x1816884c5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3915;

    // 0x1816884cc: sub rdx, rax
    rdx = t4;

    // 0x1816884d9: add rcx, rdx
    rcx = t5;

    // 0x1816884e9: mov r10, qword ptr [rbp - 0x30]
    r10 = v7085;

    // 0x1816884ed: or r10, qword ptr [rbp - 0x38]
    r10 = v6839;

    // 0x1816884f1: mov r11, qword ptr [rbp - 0x28]
    r11 = v7250;

    // 0x1816884f5: mov rdx, r11
    rdx = v8288;

    // 0x1816884f8: mov rdi, qword ptr [rbp - 8]
    rdi = v7912;

    // 0x1816884fc: or rdx, rdi
    rdx = v8292;

    // 0x1816884ff: or rdx, r13
    rdx = v8180;

    // 0x181688502: mov r9, r13
    r9 = v8180;

    // 0x181688509: or rdx, r10
    rdx = v8281;

    // 0x18168850c: mov r12, qword ptr [rbp - 0x20]
    r12 = v7582;

    // 0x181688510: or rdx, r12
    rdx = v8328;

    // 0x181688517: add rsi, rcx
    rsi = v8271;

    // 0x18168851a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x18168852f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3941;

    // 0x181688533: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3993;

    // 0x18168853a: sub rcx, rsi
    rcx = t6;

    // 0x18168853d: mov r8, rdi
    r8 = v8292;

    // 0x181688540: or r8, r12
    r8 = v8328;

    // 0x181688543: or r8, r9
    r8 = v8308;

    // 0x181688556: or rax, r8
    rax = v8403;

    // 0x18168855d: add rax, rsi
    rax = v8384;

    // 0x181688571: mov r9, qword ptr [rbp - 0x130]
    r9 = v3954;

    // 0x181688578: sub r9, rbx
    r9 = t7;

    // 0x181688585: lea rdi, [r9 + r8]
    rdi = t8;

    // 0x18168859a: lea rsi, [rbx + rdi]
    rsi = v8476;

    // 0x1816885b2: sub r8, rcx
    r8 = v8493;

    // 0x1816885b5: add r9, r8
    r9 = t9;

    // 0x1816885c5: mov r11, qword ptr [rbp - 0x58]
    r11 = v8057;

    // 0x1816885e1: mov r8, r9
    r8 = v8542;

    // 0x1816885e4: sub r8, rdi
    r8 = v8588;

    // 0x1816885e7: sub rbx, rdi
    rbx = v8572;

    // 0x1816885ea: sub rax, rdi
    rax = v8580;

    // 0x1816885ed: add rcx, rsi
    rcx = v8510;

    // 0x1816885f4: sub rbx, r8
    rbx = v8598;

    // 0x1816885f7: sub rax, r8
    rax = v8606;

    // 0x1816885fa: add rcx, r8
    rcx = v8614;

    // 0x181688602: sub rax, rbx
    rax = v8634;

    // 0x181688605: add rcx, rbx
    rcx = v8642;

    // 0x18168861a: add rbx, rax
    rbx = v8672;

    // 0x181688627: mov r12, r14
    r12 = v8240;

    // 0x18168862d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3980;

    // 0x181688634: sub rcx, rax
    rcx = t10;

    // 0x181688641: add rsi, rcx
    rsi = t11;

    // 0x181688655: add rcx, rsi
    rcx = v8729;

    // 0x181688658: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4019;

    // 0x18168865f: mov rax, qword ptr [rbp - 0xa0]
    rax = v4869;

    // 0x181688670: mov r9, qword ptr [rbp - 0x70]
    r9 = v3377;

    // 0x181688674: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4006;

    // 0x181688685: mov r11, r10
    r11 = v8281;

    // 0x18168868c: mov rdx, r10
    rdx = v8281;

    // 0x181688693: mov rdi, rdx
    rdi = v8799;

    // 0x181688696: add rdi, rax
    rdi = v8747;

    // 0x181688699: mov r8, r11
    r8 = v8793;

    // 0x1816886a6: mov r9, qword ptr [rbp - 0x60]
    r9 = v3362;

    // 0x1816886b0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6124;

    // 0x1816886b4: sub rbx, rdx
    rbx = v8845;

    // 0x1816886b7: mov r14, qword ptr [rbp - 0x118]
    r14 = v6145;

    // 0x1816886be: sbb r14, r11
    r14 = v8855;

    // 0x1816886c9: add rdi, rbx
    rdi = v8805;

    // 0x1816886ed: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3849;

    // 0x1816886f4: mov r13, r12
    r13 = v8694;

    // 0x1816886f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v8180;

    // 0x181688700: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8749;

    // 0x181688707: sub rsi, rdx
    rsi = v8954;

    // 0x18168870a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8772;

    // 0x181688711: sbb rdx, r11
    rdx = v8964;

    // 0x181688714: sub rsi, rbx
    rsi = v8956;

    // 0x181688717: mov rax, rsi
    rax = v8974;

    // 0x18168871a: sbb rdx, r14
    rdx = v8966;

    // 0x181688721: mov rsi, rdx
    rsi = v8992;

    // 0x181688727: or rdx, rsi
    rdx = v8996;

    // 0x18168872a: add rax, rdi
    rax = v8873;

    // 0x181688730: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x181688747: mov r8, qword ptr [rbp - 0x70]
    r8 = v3377;

    // 0x18168874b: mov rax, r8
    rax = v9050;

    // 0x18168874e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4869;

    // 0x18168875c: add rdx, r10
    rdx = v9054;

    // 0x18168875f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6124;

    // 0x181688763: sub rsi, r10
    rsi = v9076;

    // 0x181688766: sub rax, r10
    rax = v9056;

    // 0x181688769: mov r14, qword ptr [rbp - 0x28]
    r14 = v7250;

    // 0x181688771: add rdx, rsi
    rdx = v9068;

    // 0x181688774: sub rax, rsi
    rax = v9086;

    // 0x18168877c: add rax, rdx
    rax = v9100;

    // 0x18168877f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4047;

    // 0x181688786: sub rdi, r8
    rdi = v9128;

    // 0x181688789: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4034;

    // 0x181688790: sbb rdx, 0
    rdx = v9138;

    // 0x1816887a3: mov rsi, rdx
    rsi = v9166;

    // 0x1816887a6: mov rax, rcx
    rax = v9159;

    // 0x1816887ac: or rdx, rsi
    rdx = v9170;

    // 0x1816887af: add rax, r8
    rax = v9050;

    // 0x1816887d3: add rax, qword ptr [rbp - 0xf0]
    rax = t12;

    // 0x1816887da: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3902;

    // 0x1816887e1: mov rdx, r8
    rdx = v9241;

    // 0x1816887e4: sub rdx, rax
    rdx = t13;

    // 0x1816887f1: add rcx, rdx
    rcx = t14;

    // 0x1816887f4: add rcx, qword ptr [rbp - 0x88]
    rcx = t15;

    // 0x1816887fb: mov r10, qword ptr [rbp - 0x20]
    r10 = v7582;

    // 0x181688803: sub rdx, rcx
    rdx = v9245;

    // 0x181688810: add rsi, rdx
    rsi = t16;

    // 0x181688813: add rdx, r15
    rdx = t17;

    // 0x181688816: mov r11, qword ptr [rbp - 8]
    r11 = v7912;

    // 0x18168881e: sub rdx, rsi
    rdx = v9295;

    // 0x18168882b: add rdi, rdx
    rdi = t18;

    // 0x18168882e: add rcx, rax
    rcx = v9233;

    // 0x181688831: add rcx, rsi
    rcx = v9327;

    // 0x18168883e: add rax, rcx
    rax = t19;

    // 0x181688845: add rax, rdi
    rax = v9345;

    // 0x181688850: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3928;

    // 0x181688857: mov rcx, r8
    rcx = v9241;

    // 0x18168887c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6584;

    // 0x18168889f: add rcx, rdx
    rcx = v9423;

    // 0x1816888a7: sub rdx, rcx
    rdx = v9419;

    // 0x1816888b4: add rdi, rdx
    rdi = v9445;

    // 0x1816888bc: sub rdx, rdi
    rdx = v9437;

    // 0x1816888c9: add r8, rdx
    r8 = v9467;

    // 0x1816888d0: sub rdx, r8
    rdx = v9459;

    // 0x1816888dd: add rsi, rdx
    rsi = v9489;

    // 0x1816888e4: sub rdx, rsi
    rdx = v9481;

    // 0x1816888f1: add r10, rdx
    r10 = v9511;

    // 0x1816888f8: sub rdx, r10
    rdx = v9503;

    // 0x181688905: add r11, rdx
    r11 = v9533;

    // 0x18168890c: add rax, rbx
    rax = v9376;

    // 0x18168890f: add rax, rcx
    rax = v9547;

    // 0x181688912: add rax, rdi
    rax = v9555;

    // 0x181688915: add rax, r8
    rax = v9563;

    // 0x181688918: add rax, rsi
    rax = v9571;

    // 0x18168891b: add rax, r10
    rax = v9579;

    // 0x18168891e: add rax, r11
    rax = v9587;

    // 0x18168893c: pop rbp
    rbp = v2057;

    // 0x180401b6d: mov rsp, r12
    rsp = v9026;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8341;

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
    rcx = v8455;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8684;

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
    rbx = v8737;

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
    rax = v9120;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9663;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9661;

    // 0x180185aad: mov rdx, rcx
    rdx = v9661;

    // 0x180185ab0: imul rdx, rax
    rdx = t20;

    // 0x180185ab4: mov r15, rdx
    r15 = v9813;

    // 0x180185ab7: shr r15, 0x20
    r15 = t21;

    // 0x180185abb: mov rcx, rdx
    rcx = v9813;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t22;

    // 0x180185ac2: shr r15, cl
    r15 = t23;

    // 0x180185ac5: xor r15, rdx
    r15 = t24;

    // 0x180185ac8: imul r15, rax
    r15 = t25;

    // 0x180185acc: xor r15, rbx
    r15 = t26;

    // 0x180185ad9: imul rax, r15
    rax = t27;

    // 0x180185ae4: neg rax
    rax = t28;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t29;

    // 0x180185b00: neg rax
    rax = t30;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t31;

    // 0x180185b1c: neg rax
    rax = t32;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t33;

    // 0x180185b38: neg rax
    rax = t34;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t35;

    // 0x180185b57: xor r8, rbx
    r8 = t36;

    // 0x180185b5a: xor r8, rax
    r8 = t37;

    // 0x180185b67: imul rax, r15
    rax = t38;

    // 0x180185b72: sub r9, rax
    r9 = t39;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t40;
    *(uint8_t*)0x7fff001fee4e = t41;
    *(uint8_t*)0x7fff001fee4d = t42;
    *(uint8_t*)0x7fff001fee4c = t43;
    *(uint8_t*)0x7fff001fee4b = t44;
    *(uint8_t*)0x7fff001fee4a = t45;
    *(uint8_t*)0x7fff001fee49 = t46;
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
    *(uint8_t*)0x7fff001fee7f = t47;
    *(uint8_t*)0x7fff001fee7e = t48;
    *(uint8_t*)0x7fff001fee7d = t49;
    *(uint8_t*)0x7fff001fee7c = t50;
    *(uint8_t*)0x7fff001fee7b = t51;
    *(uint8_t*)0x7fff001fee7a = t52;
    *(uint8_t*)0x7fff001fee79 = t53;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t54;
    *(uint8_t*)0x7fff001fee26 = t55;
    *(uint8_t*)0x7fff001fee25 = t56;
    *(uint8_t*)0x7fff001fee24 = t57;
    *(uint8_t*)0x7fff001fee23 = t58;
    *(uint8_t*)0x7fff001fee22 = t59;
    *(uint8_t*)0x7fff001fee21 = t60;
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
    *(uint8_t*)0x7fff001feebf = t61;
    *(uint8_t*)0x7fff001feebe = t62;
    *(uint8_t*)0x7fff001feebd = t63;
    *(uint8_t*)0x7fff001feebc = t64;
    *(uint8_t*)0x7fff001feebb = t65;
    *(uint8_t*)0x7fff001feeba = t66;
    *(uint8_t*)0x7fff001feeb9 = t67;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t68;
    *(uint8_t*)0x7fff001feec6 = t69;
    *(uint8_t*)0x7fff001feec5 = t70;
    *(uint8_t*)0x7fff001feec4 = t71;
    *(uint8_t*)0x7fff001feec3 = t72;
    *(uint8_t*)0x7fff001feec2 = t73;
    *(uint8_t*)0x7fff001feec1 = t74;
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
    *(uint8_t*)0x7fff001feee7 = t75;
    *(uint8_t*)0x7fff001feee6 = t76;
    *(uint8_t*)0x7fff001feee5 = t77;
    *(uint8_t*)0x7fff001feee4 = t78;
    *(uint8_t*)0x7fff001feee3 = t79;
    *(uint8_t*)0x7fff001feee2 = t80;
    *(uint8_t*)0x7fff001feee1 = t81;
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
    *(uint8_t*)0x7fff001feeff = t82;
    *(uint8_t*)0x7fff001feefe = t83;
    *(uint8_t*)0x7fff001feefd = t84;
    *(uint8_t*)0x7fff001feefc = t85;
    *(uint8_t*)0x7fff001feefb = t86;
    *(uint8_t*)0x7fff001feefa = t87;
    *(uint8_t*)0x7fff001feef9 = t88;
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
    *(uint8_t*)0x7fff001fef0f = t89;
    *(uint8_t*)0x7fff001fef0e = t90;
    *(uint8_t*)0x7fff001fef0d = t91;
    *(uint8_t*)0x7fff001fef0c = t92;
    *(uint8_t*)0x7fff001fef0b = t93;
    *(uint8_t*)0x7fff001fef0a = t94;
    *(uint8_t*)0x7fff001fef09 = t95;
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
    *(uint8_t*)0x7fff001fef37 = t96;
    *(uint8_t*)0x7fff001fef36 = t97;
    *(uint8_t*)0x7fff001fef35 = t98;
    *(uint8_t*)0x7fff001fef34 = t99;
    *(uint8_t*)0x7fff001fef33 = t100;
    *(uint8_t*)0x7fff001fef32 = t101;
    *(uint8_t*)0x7fff001fef31 = t102;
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
    *(uint8_t*)0x7fff001fef67 = t103;
    *(uint8_t*)0x7fff001fef66 = t104;
    *(uint8_t*)0x7fff001fef65 = t105;
    *(uint8_t*)0x7fff001fef64 = t106;
    *(uint8_t*)0x7fff001fef63 = t107;
    *(uint8_t*)0x7fff001fef62 = t108;
    *(uint8_t*)0x7fff001fef61 = t109;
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
    *(uint8_t*)0x7fff001fef7f = t110;
    *(uint8_t*)0x7fff001fef7e = t111;
    *(uint8_t*)0x7fff001fef7d = t112;
    *(uint8_t*)0x7fff001fef7c = t113;
    *(uint8_t*)0x7fff001fef7b = t114;
    *(uint8_t*)0x7fff001fef7a = t115;
    *(uint8_t*)0x7fff001fef79 = t116;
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
    *(uint8_t*)0x7fff001fefbf = t117;
    *(uint8_t*)0x7fff001fefbe = t118;
    *(uint8_t*)0x7fff001fefbd = t119;
    *(uint8_t*)0x7fff001fefbc = t120;
    *(uint8_t*)0x7fff001fefbb = t121;
    *(uint8_t*)0x7fff001fefba = t122;
    *(uint8_t*)0x7fff001fefb9 = t123;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180407251: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18157e2d4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18157e2e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18157e2f7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1816873d4: push rbp
    *(uint8_t*)0x7fff001fee37 = t117;
    *(uint8_t*)0x7fff001fee36 = t118;
    *(uint8_t*)0x7fff001fee35 = t119;
    *(uint8_t*)0x7fff001fee34 = t120;
    *(uint8_t*)0x7fff001fee33 = t121;
    *(uint8_t*)0x7fff001fee32 = t122;
    *(uint8_t*)0x7fff001fee31 = t123;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816873f7: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2811;

    // 0x181687402: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x181687409: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18168741d: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18168749d: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3030;

    // 0x18168754b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687558: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3240;

    // 0x18168756f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfd31fdac856c9ab0;

    // 0x181687575: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3281;

    // 0x181687597: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8e6ee6296213a689;

    // 0x1816875aa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8e6ee6296213a68a;

    // 0x1816875b0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x16;
    *(uint8_t*)0x7fff001fedee = 0xe7;
    *(uint8_t*)0x7fff001feded = 0x7a;
    *(uint8_t*)0x7fff001fedec = 0x8f;
    *(uint8_t*)0x7fff001fedeb = 0x1c;
    *(uint8_t*)0x7fff001fedea = 0xc9;
    *(uint8_t*)0x7fff001fede9 = 0x19;
    *(uint64_t*)0x7fff001fede8 = v3271;

    // 0x1816875b7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3362;

    // 0x1816875ce: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3381;

    // 0x1816875dc: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3408;

    // 0x1816875e0: cmp r12, rax
    *(bytes<0>*)<sym> = v3399;

    // 0x181687702: cmp r10, rax
    *(bytes<0>*)<sym> = 0x868325e3d8558450;

    // 0x181687717: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3776;

    // 0x18168773c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x232eccac11d7e1b4;

    // 0x181687755: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3849;

    // 0x181687763: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x3a;
    *(uint8_t*)0x7fff001fed3e = 0xe9;
    *(uint8_t*)0x7fff001fed3d = 0x56;
    *(uint8_t*)0x7fff001fed3c = 0xe9;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0xd4;
    *(uint8_t*)0x7fff001fed39 = 0xa7;
    *(uint64_t*)0x7fff001fed38 = v3902;

    // 0x18168776e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t124;
    *(uint8_t*)0x7fff001fed16 = t125;
    *(uint8_t*)0x7fff001fed15 = t126;
    *(uint8_t*)0x7fff001fed14 = t127;
    *(uint8_t*)0x7fff001fed13 = t128;
    *(uint8_t*)0x7fff001fed12 = t129;
    *(uint8_t*)0x7fff001fed11 = t130;
    *(uint64_t*)0x7fff001fed10 = v3915;

    // 0x181687779: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v3928;

    // 0x181687784: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t131;
    *(uint8_t*)0x7fff001fedce = t132;
    *(uint8_t*)0x7fff001fedcd = t133;
    *(uint8_t*)0x7fff001fedcc = t134;
    *(uint8_t*)0x7fff001fedcb = t135;
    *(uint8_t*)0x7fff001fedca = t136;
    *(uint8_t*)0x7fff001fedc9 = t137;
    *(uint64_t*)0x7fff001fedc8 = v3941;

    // 0x18168778f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t138;
    *(uint8_t*)0x7fff001fed06 = t139;
    *(uint8_t*)0x7fff001fed05 = t140;
    *(uint8_t*)0x7fff001fed04 = t141;
    *(uint8_t*)0x7fff001fed03 = t142;
    *(uint8_t*)0x7fff001fed02 = t143;
    *(uint8_t*)0x7fff001fed01 = t144;
    *(uint64_t*)0x7fff001fed00 = v3954;

    // 0x18168779d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3967;

    // 0x1816877a8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t145;
    *(uint8_t*)0x7fff001fed46 = t146;
    *(uint8_t*)0x7fff001fed45 = t147;
    *(uint8_t*)0x7fff001fed44 = t148;
    *(uint8_t*)0x7fff001fed43 = t149;
    *(uint8_t*)0x7fff001fed42 = t150;
    *(uint8_t*)0x7fff001fed41 = t151;
    *(uint64_t*)0x7fff001fed40 = v3980;

    // 0x1816877b6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t152;
    *(uint8_t*)0x7fff001fed0e = t153;
    *(uint8_t*)0x7fff001fed0d = t154;
    *(uint8_t*)0x7fff001fed0c = t155;
    *(uint8_t*)0x7fff001fed0b = t156;
    *(uint8_t*)0x7fff001fed0a = t157;
    *(uint8_t*)0x7fff001fed09 = t158;
    *(uint64_t*)0x7fff001fed08 = v3993;

    // 0x1816877c4: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4006;

    // 0x1816877d2: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4019;

    // 0x1816877e7: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4034;

    // 0x1816877f5: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4047;

    // 0x181687803: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4060;

    // 0x18168780a: mov qword ptr [r13 + rsi], rax
    *(uint8_t*)0x7fff001fed67 = t159;
    *(uint8_t*)0x7fff001fed66 = t160;
    *(uint8_t*)0x7fff001fed65 = t161;
    *(uint8_t*)0x7fff001fed64 = t162;
    *(uint8_t*)0x7fff001fed63 = t163;
    *(uint8_t*)0x7fff001fed62 = t164;
    *(uint8_t*)0x7fff001fed61 = t165;
    *(uint64_t*)0x7fff001fed60 = v4032;

    // 0x18168783e: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3377;

    // 0x1816878a5: mov qword ptr [rax + rdx], rdi
    *(uint64_t*)0x7fff001fed60 = v4263;

    // 0x1816878bd: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687900: cmp rsi, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v4375;

    // 0x181687976: cmp rax, r13
    *(bytes<0>*)<sym> = v4564;

    // 0x1816879b6: cmp rsi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687a30: cmp r8, r13
    *(bytes<0>*)<sym> = v4828;

    // 0x181687a76: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4869;

    // 0x181687aa2: mov qword ptr [rdi + rax], rsi
    *(uint64_t*)0x7fff001fed60 = v4897;

    // 0x181687ab0: cmp rsi, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687af2: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5066;

    // 0x181687b03: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5100;

    // 0x181687b7e: mov qword ptr [rdi + r8], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5256;

    // 0x181687b97: cmp rdx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687bda: mov dword ptr [rsi + rdi], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x181687bea: cmp rax, rcx
    *(bytes<0>*)<sym> = v5398;

    // 0x181687c63: cmp rdi, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687cb1: cmp rdx, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687ceb: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5750;

    // 0x181687d21: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5834;

    // 0x181687d25: cmp r8, rcx
    *(bytes<0>*)<sym> = v5793;

    // 0x181687d3b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5893;

    // 0x181687d46: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5919;

    // 0x181687d57: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5952;

    // 0x181687dd0: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xef;
    *(uint8_t*)0x7fff001fed26 = 0x29;
    *(uint8_t*)0x7fff001fed25 = 0x15;
    *(uint8_t*)0x7fff001fed24 = 0xa2;
    *(uint8_t*)0x7fff001fed23 = 0xc4;
    *(uint8_t*)0x7fff001fed22 = 0xfb;
    *(uint8_t*)0x7fff001fed21 = 0x37;
    *(uint64_t*)0x7fff001fed20 = v6101;

    // 0x181687de5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6124;

    // 0x181687def: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6145;

    // 0x181687e04: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6174;

    // 0x181687e0e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6193;

    // 0x181687f36: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v6532;

    // 0x181687f53: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3f0ee5062a4d077c;

    // 0x181687f63: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6584;

    // 0x181688033: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6839;

    // 0x1816880a1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9c26fa777123f842;

    // 0x1816880f6: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7085;

    // 0x181688183: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7250;

    // 0x18168818b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7263;

    // 0x18168819e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd2ca41b160131f13;

    // 0x1816881a7: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1816881f2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x28d544f47f5721b7;

    // 0x181688208: mov dword ptr [rbp - 0xbc], r8d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18168823b: movdqu xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0xb3;
    *(uint8_t*)0x7fff001fed56 = 0xe;
    *(uint8_t*)0x7fff001fed55 = 0x8c;
    *(uint8_t*)0x7fff001fed54 = 0x7f;
    *(uint8_t*)0x7fff001fed53 = 0x45;
    *(uint8_t*)0x7fff001fed52 = 0xfa;
    *(uint8_t*)0x7fff001fed51 = 0x55;
    *(uint128_t*)0x7fff001fed50 = 0xb30e8c7f45fa55d6;

    // 0x181688257: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4b6c47eda6241744;

    // 0x181688260: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x181688294: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7582;

    // 0x1816882a2: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x9;
    *(uint8_t*)0x7fff001fedae = 0x47;
    *(uint8_t*)0x7fff001fedad = 0xcf;
    *(uint8_t*)0x7fff001fedac = 0xd;
    *(uint8_t*)0x7fff001fedab = 0x8c;
    *(uint8_t*)0x7fff001fedaa = 0x45;
    *(uint8_t*)0x7fff001feda9 = 0x92;
    *(uint64_t*)0x7fff001feda8 = v7611;

    // 0x1816883a6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7912;

    // 0x181688400: movups xmmword ptr [rcx + rdi], xmm1
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x10;

    // 0x18168841d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xbbe0f4c2153ae363;

    // 0x18168842f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xb3;
    *(uint8_t*)0x7fff001fedde = 0xe;
    *(uint8_t*)0x7fff001feddd = 0x8c;
    *(uint8_t*)0x7fff001feddc = 0x7f;
    *(uint8_t*)0x7fff001feddb = 0x45;
    *(uint8_t*)0x7fff001fedda = 0xfa;
    *(uint8_t*)0x7fff001fedd9 = 0x55;
    *(uint64_t*)0x7fff001fedd8 = v8057;

    // 0x1816884ad: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x1a;
    *(uint8_t*)0x7fff001fed9e = 0xe8;
    *(uint8_t*)0x7fff001fed9d = 0xa4;
    *(uint8_t*)0x7fff001fed9c = 0xb8;
    *(uint8_t*)0x7fff001fed9b = 0xe3;
    *(uint8_t*)0x7fff001fed9a = 0x80;
    *(uint8_t*)0x7fff001fed99 = 0x4b;
    *(uint64_t*)0x7fff001fed98 = v8217;

    // 0x181688505: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8180;

    // 0x181688521: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = 0x1a;
    *(uint8_t*)0x7fff001fee46 = 0xe8;
    *(uint8_t*)0x7fff001fee45 = 0xa4;
    *(uint8_t*)0x7fff001fee44 = 0xb8;
    *(uint8_t*)0x7fff001fee43 = 0xe3;
    *(uint8_t*)0x7fff001fee42 = 0x80;
    *(uint8_t*)0x7fff001fee41 = 0x4b;
    *(uint64_t*)0x7fff001fee40 = v8225;

    // 0x181688525: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x8;
    *(uint8_t*)0x7fff001fee4e = 0x5a;
    *(uint8_t*)0x7fff001fee4d = 0x13;
    *(uint8_t*)0x7fff001fee4c = 0x8d;
    *(uint8_t*)0x7fff001fee4b = 0xe4;
    *(uint8_t*)0x7fff001fee4a = 0x5f;
    *(uint8_t*)0x7fff001fee49 = 0x63;
    *(uint64_t*)0x7fff001fee48 = v8341;

    // 0x181688546: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8403;

    // 0x181688550: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x181688560: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t166;
    *(uint8_t*)0x7fff001feebe = t167;
    *(uint8_t*)0x7fff001feebd = t168;
    *(uint8_t*)0x7fff001feebc = t169;
    *(uint8_t*)0x7fff001feebb = t170;
    *(uint8_t*)0x7fff001feeba = t171;
    *(uint8_t*)0x7fff001feeb9 = t172;
    *(uint64_t*)0x7fff001feeb8 = v8455;

    // 0x181688669: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0xff;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v8749;

    // 0x18168867e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v8772;

    // 0x18168869f: mov qword ptr [r13 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8684;

    // 0x1816886cf: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xc9;
    *(uint8_t*)0x7fff001fef36 = 0x6b;
    *(uint8_t*)0x7fff001fef35 = 0x29;
    *(uint8_t*)0x7fff001fef34 = 0x5a;
    *(uint8_t*)0x7fff001fef33 = 0x35;
    *(uint8_t*)0x7fff001fef32 = 0xec;
    *(uint8_t*)0x7fff001fef31 = 0x3e;
    *(uint64_t*)0x7fff001fef30 = v8737;

    // 0x181688737: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9018;

    // 0x18168873f: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9010;

    // 0x181688794: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9120;

    // 0x1816887b6: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9194;

    // 0x1816887be: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9186;

    // 0x181688848: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t173;
    *(uint8_t*)0x7fff001fefde = t174;
    *(uint8_t*)0x7fff001fefdd = t175;
    *(uint8_t*)0x7fff001fefdc = t176;
    *(uint8_t*)0x7fff001fefdb = t177;
    *(uint8_t*)0x7fff001fefda = t178;
    *(uint8_t*)0x7fff001fefd9 = t179;
    *(uint64_t*)0x7fff001fefd8 = v9357;

    // 0x18168886a: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9390;

    // 0x180401b70: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x180401b75;

    // 0x180401b7d: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x180401b82;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t180;
    *(uint8_t*)0x7fff001feff6 = t181;
    *(uint8_t*)0x7fff001feff5 = t182;
    *(uint8_t*)0x7fff001feff4 = t183;
    *(uint8_t*)0x7fff001feff3 = t184;
    *(uint8_t*)0x7fff001feff2 = t185;
    *(uint8_t*)0x7fff001feff1 = t186;
    *(uint64_t*)0x7fff001feff0 = v9669;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t187;
    *(uint8_t*)0x7fff001fefee = t188;
    *(uint8_t*)0x7fff001fefed = t189;
    *(uint8_t*)0x7fff001fefec = t190;
    *(uint8_t*)0x7fff001fefeb = t191;
    *(uint8_t*)0x7fff001fefea = t192;
    *(uint8_t*)0x7fff001fefe9 = t193;
    *(uint64_t*)0x7fff001fefe8 = v9673;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9683;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t194;
    *(uint8_t*)0x7fff001fefde = t195;
    *(uint8_t*)0x7fff001fefdd = t196;
    *(uint8_t*)0x7fff001fefdc = t197;
    *(uint8_t*)0x7fff001fefdb = t198;
    *(uint8_t*)0x7fff001fefda = t199;
    *(uint8_t*)0x7fff001fefd9 = t200;
    *(uint64_t*)0x7fff001fefd8 = v9689;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x8;
    *(uint8_t*)0x7fff001fefd6 = 0x5a;
    *(uint8_t*)0x7fff001fefd5 = 0x13;
    *(uint8_t*)0x7fff001fefd4 = 0x8d;
    *(uint8_t*)0x7fff001fefd3 = 0xe4;
    *(uint8_t*)0x7fff001fefd2 = 0x5f;
    *(uint8_t*)0x7fff001fefd1 = 0x63;
    *(uint64_t*)0x7fff001fefd0 = v9647;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = 0xc9;
    *(uint8_t*)0x7fff001fefce = 0x6b;
    *(uint8_t*)0x7fff001fefcd = 0x29;
    *(uint8_t*)0x7fff001fefcc = 0x5a;
    *(uint8_t*)0x7fff001fefcb = 0x35;
    *(uint8_t*)0x7fff001fefca = 0xec;
    *(uint8_t*)0x7fff001fefc9 = 0x3e;
    *(uint64_t*)0x7fff001fefc8 = v9681;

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
    *(uint8_t*)0x0 = t201;
    *(uint8_t*)0x0 = t201;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t202;
    *(uint8_t*)0x0 = t202;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t203;
    *(uint8_t*)0x0 = t203;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t204;
    *(uint8_t*)0x0 = t204;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t205;
    *(uint8_t*)0x0 = t205;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t206;
    *(uint8_t*)0x0 = t206;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t207;
    *(uint8_t*)0x0 = t207;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t208;
    *(uint8_t*)0x0 = t208;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t209;
    *(uint8_t*)0x0 = t209;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t210;
    *(uint8_t*)0x0 = t210;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t211;
    *(uint8_t*)0x0 = t211;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t212;
    *(uint8_t*)0x0 = t212;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t213;
    *(uint8_t*)0x0 = t213;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t214;
    *(uint8_t*)0x0 = t214;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t215;
    *(uint8_t*)0x0 = t215;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t216;
    *(uint8_t*)0x0 = t216;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t217;
    *(uint8_t*)0x0 = t217;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t218;
    *(uint8_t*)0x0 = t218;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t219;
    *(uint8_t*)0x0 = t219;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t220;
    *(uint8_t*)0x0 = t220;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t221;
    *(uint8_t*)0x0 = t221;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t222;
    *(uint8_t*)0x0 = t222;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t223;
    *(uint8_t*)0x0 = t223;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t224;
    *(uint8_t*)0x0 = t224;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t225;
    *(uint8_t*)0x0 = t225;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t226;
    *(uint8_t*)0x0 = t226;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t227;
    *(uint8_t*)0x0 = t227;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t228;
    *(uint8_t*)0x0 = t228;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t229;
    *(uint8_t*)0x0 = t229;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t230;
    *(uint8_t*)0x0 = t230;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t234;
    *(uint8_t*)0x0 = t234;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t235;
    *(uint8_t*)0x0 = t235;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t236;
    *(uint8_t*)0x0 = t236;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t237;
    *(uint8_t*)0x0 = t237;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t238;
    *(uint8_t*)0x0 = t238;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t240;
    *(uint8_t*)0x0 = t240;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t241;
    *(uint8_t*)0x0 = t241;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t242;
    *(uint8_t*)0x0 = t242;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t243;
    *(uint8_t*)0x0 = t243;
```
