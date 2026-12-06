# Devirtualized pseudocode — chain bdll_1803c4233

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4233` |
| seed | `0xdb0742a05d4c5c9f` |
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
| constant-only writes before fold | 1924 |
| constant-only writes after fold  | 1924 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 1232 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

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
    t6 = (v8271 + v8337)
    t7 = (v8382 - v8384)
    t8 = (v8483 - v8476)
    t9 = (v8485 + v8493)
   t10 = (v8476 + v8497)
   t11 = (v8503 - v8510)
   t12 = (v8520 + v8512)
   t13 = (v8493 - v8530)
   t14 = (v8485 + v8534)
   t15 = (v8534 - v8476)
   t16 = (v8562 + v8550)
   t17 = (v8568 + v8550)
   t18 = (v8588 - v8497)
   t19 = (v8572 - v8497)
   t20 = (v8580 - v8497)
   t21 = (v8530 + v8510)
   t22 = (v8670 + v8662)
   t23 = (v8703 - v8696)
   t24 = (v8713 + v8705)
   t25 = (v8729 + v8723)
   t26 = (v9226 + v3980)
   t27 = (v9243 - v9233)
   t28 = (v9253 + v9245)
   t29 = (v9255 + v7611)
   t30 = (v9285 + v9277)
   t31 = (v9277 + v8127)
   t32 = (v9317 + v9309)
   t33 = (v9343 + v9335)
   t34 = (v9811 * v9809)
   t35 = (v9817 >> 0x20)
   t36 = (v9826 >> 0x3c)
   t37 = (v9819 >> (zext<64>(extract<7:0>(v9828)) & 0x3f))
   t38 = (v9835 ^ v9813)
   t39 = (v9842 * v9809)
   t40 = (v9849 ^ v9807)
   t41 = (v9860 * v9853)
   t42 = -(v9862)
   t43 = (v9878 * v9853)
   t44 = -(v9880)
   t45 = (v9896 * v9853)
   t46 = -(v9898)
   t47 = (v9914 * v9853)
   t48 = -(v9916)
   t49 = (v9932 * v9853)
   t50 = (v9938 ^ v9807)
   t51 = (v9940 ^ v9934)
   t52 = (v9954 * v9853)
   t53 = (v9960 - v9956)
   t54 = extract<63:56>(v2059)
   t55 = extract<55:48>(v2059)
   t56 = extract<47:40>(v2059)
   t57 = extract<39:32>(v2059)
   t58 = extract<31:24>(v2059)
   t59 = extract<23:16>(v2059)
   t60 = extract<15:8>(v2059)
   t61 = extract<63:56>(v2050)
   t62 = extract<55:48>(v2050)
   t63 = extract<47:40>(v2050)
   t64 = extract<39:32>(v2050)
   t65 = extract<31:24>(v2050)
   t66 = extract<23:16>(v2050)
   t67 = extract<15:8>(v2050)
   t68 = extract<63:56>(v2056)
   t69 = extract<55:48>(v2056)
   t70 = extract<47:40>(v2056)
   t71 = extract<39:32>(v2056)
   t72 = extract<31:24>(v2056)
   t73 = extract<23:16>(v2056)
   t74 = extract<15:8>(v2056)
   t75 = extract<63:56>(v2048)
   t76 = extract<55:48>(v2048)
   t77 = extract<47:40>(v2048)
   t78 = extract<39:32>(v2048)
   t79 = extract<31:24>(v2048)
   t80 = extract<23:16>(v2048)
   t81 = extract<15:8>(v2048)
   t82 = extract<63:56>(v2049)
   t83 = extract<55:48>(v2049)
   t84 = extract<47:40>(v2049)
   t85 = extract<39:32>(v2049)
   t86 = extract<31:24>(v2049)
   t87 = extract<23:16>(v2049)
   t88 = extract<15:8>(v2049)
   t89 = extract<63:56>(v2055)
   t90 = extract<55:48>(v2055)
   t91 = extract<47:40>(v2055)
   t92 = extract<39:32>(v2055)
   t93 = extract<31:24>(v2055)
   t94 = extract<23:16>(v2055)
   t95 = extract<15:8>(v2055)
   t96 = extract<63:56>(v2054)
   t97 = extract<55:48>(v2054)
   t98 = extract<47:40>(v2054)
   t99 = extract<39:32>(v2054)
  t100 = extract<31:24>(v2054)
  t101 = extract<23:16>(v2054)
  t102 = extract<15:8>(v2054)
  t103 = extract<63:56>(v2051)
  t104 = extract<55:48>(v2051)
  t105 = extract<47:40>(v2051)
  t106 = extract<39:32>(v2051)
  t107 = extract<31:24>(v2051)
  t108 = extract<23:16>(v2051)
  t109 = extract<15:8>(v2051)
  t110 = extract<63:56>(v2247)
  t111 = extract<55:48>(v2247)
  t112 = extract<47:40>(v2247)
  t113 = extract<39:32>(v2247)
  t114 = extract<31:24>(v2247)
  t115 = extract<23:16>(v2247)
  t116 = extract<15:8>(v2247)
  t117 = extract<63:56>(v2058)
  t118 = extract<55:48>(v2058)
  t119 = extract<47:40>(v2058)
  t120 = extract<39:32>(v2058)
  t121 = extract<31:24>(v2058)
  t122 = extract<23:16>(v2058)
  t123 = extract<15:8>(v2058)
  t124 = extract<63:56>(v2053)
  t125 = extract<55:48>(v2053)
  t126 = extract<47:40>(v2053)
  t127 = extract<39:32>(v2053)
  t128 = extract<31:24>(v2053)
  t129 = extract<23:16>(v2053)
  t130 = extract<15:8>(v2053)
  t131 = extract<63:56>(v2057)
  t132 = extract<55:48>(v2057)
  t133 = extract<47:40>(v2057)
  t134 = extract<39:32>(v2057)
  t135 = extract<31:24>(v2057)
  t136 = extract<23:16>(v2057)
  t137 = extract<15:8>(v2057)
  t138 = extract<63:56>(v3915)
  t139 = extract<55:48>(v3915)
  t140 = extract<47:40>(v3915)
  t141 = extract<39:32>(v3915)
  t142 = extract<31:24>(v3915)
  t143 = extract<23:16>(v3915)
  t144 = extract<15:8>(v3915)
  t145 = extract<63:56>(v3941)
  t146 = extract<55:48>(v3941)
  t147 = extract<47:40>(v3941)
  t148 = extract<39:32>(v3941)
  t149 = extract<31:24>(v3941)
  t150 = extract<23:16>(v3941)
  t151 = extract<15:8>(v3941)
  t152 = extract<63:56>(v3954)
  t153 = extract<55:48>(v3954)
  t154 = extract<47:40>(v3954)
  t155 = extract<39:32>(v3954)
  t156 = extract<31:24>(v3954)
  t157 = extract<23:16>(v3954)
  t158 = extract<15:8>(v3954)
  t159 = extract<63:56>(v3980)
  t160 = extract<55:48>(v3980)
  t161 = extract<47:40>(v3980)
  t162 = extract<39:32>(v3980)
  t163 = extract<31:24>(v3980)
  t164 = extract<23:16>(v3980)
  t165 = extract<15:8>(v3980)
  t166 = extract<63:56>(v3993)
  t167 = extract<55:48>(v3993)
  t168 = extract<47:40>(v3993)
  t169 = extract<39:32>(v3993)
  t170 = extract<31:24>(v3993)
  t171 = extract<23:16>(v3993)
  t172 = extract<15:8>(v3993)
  t173 = extract<63:56>(v4032)
  t174 = extract<55:48>(v4032)
  t175 = extract<47:40>(v4032)
  t176 = extract<39:32>(v4032)
  t177 = extract<31:24>(v4032)
  t178 = extract<23:16>(v4032)
  t179 = extract<15:8>(v4032)
  t180 = extract<63:56>(v8341)
  t181 = extract<55:48>(v8341)
  t182 = extract<47:40>(v8341)
  t183 = extract<39:32>(v8341)
  t184 = extract<31:24>(v8341)
  t185 = extract<23:16>(v8341)
  t186 = extract<15:8>(v8341)
  t187 = extract<63:56>(v8455)
  t188 = extract<55:48>(v8455)
  t189 = extract<47:40>(v8455)
  t190 = extract<39:32>(v8455)
  t191 = extract<31:24>(v8455)
  t192 = extract<23:16>(v8455)
  t193 = extract<15:8>(v8455)
  t194 = extract<63:56>(v8684)
  t195 = extract<55:48>(v8684)
  t196 = extract<47:40>(v8684)
  t197 = extract<39:32>(v8684)
  t198 = extract<31:24>(v8684)
  t199 = extract<23:16>(v8684)
  t200 = extract<15:8>(v8684)
  t201 = extract<63:56>(v8737)
  t202 = extract<55:48>(v8737)
  t203 = extract<47:40>(v8737)
  t204 = extract<39:32>(v8737)
  t205 = extract<31:24>(v8737)
  t206 = extract<23:16>(v8737)
  t207 = extract<15:8>(v8737)
  t208 = extract<63:56>(v9357)
  t209 = extract<55:48>(v9357)
  t210 = extract<47:40>(v9357)
  t211 = extract<39:32>(v9357)
  t212 = extract<31:24>(v9357)
  t213 = extract<23:16>(v9357)
  t214 = extract<15:8>(v9357)
  t215 = extract<63:56>(v9669)
  t216 = extract<55:48>(v9669)
  t217 = extract<47:40>(v9669)
  t218 = extract<39:32>(v9669)
  t219 = extract<31:24>(v9669)
  t220 = extract<23:16>(v9669)
  t221 = extract<15:8>(v9669)
  t222 = extract<63:56>(v9673)
  t223 = extract<55:48>(v9673)
  t224 = extract<47:40>(v9673)
  t225 = extract<39:32>(v9673)
  t226 = extract<31:24>(v9673)
  t227 = extract<23:16>(v9673)
  t228 = extract<15:8>(v9673)
  t229 = extract<63:56>(v9689)
  t230 = extract<55:48>(v9689)
  t231 = extract<47:40>(v9689)
  t232 = extract<39:32>(v9689)
  t233 = extract<31:24>(v9689)
  t234 = extract<23:16>(v9689)
  t235 = extract<15:8>(v9689)
  t236 = extract<63:56>(v9647)
  t237 = extract<55:48>(v9647)
  t238 = extract<47:40>(v9647)
  t239 = extract<39:32>(v9647)
  t240 = extract<31:24>(v9647)
  t241 = extract<23:16>(v9647)
  t242 = extract<15:8>(v9647)
  t243 = extract<63:56>(v9681)
  t244 = extract<55:48>(v9681)
  t245 = extract<47:40>(v9681)
  t246 = extract<39:32>(v9681)
  t247 = extract<31:24>(v9681)
  t248 = extract<23:16>(v9681)
  t249 = extract<15:8>(v9681)
  t250 = extract<7:0>(v9956)
  t251 = (0x2 * extract<7:0>(v9956))
  t252 = (0x3 * extract<7:0>(v9956))
  t253 = (0x4 * extract<7:0>(v9956))
  t254 = (0x5 * extract<7:0>(v9956))
  t255 = (0x6 * extract<7:0>(v9956))
  t256 = (0x7 * extract<7:0>(v9956))
  t257 = (0x8 * extract<7:0>(v9956))
  t258 = (0x9 * extract<7:0>(v9956))
  t259 = (0xa * extract<7:0>(v9956))
  t260 = (0xb * extract<7:0>(v9956))
  t261 = (0xc * extract<7:0>(v9956))
  t262 = (0xd * extract<7:0>(v9956))
  t263 = (0xe * extract<7:0>(v9956))
  t264 = (0xf * extract<7:0>(v9956))
  t265 = (0x10 * extract<7:0>(v9956))
  t266 = (0x11 * extract<7:0>(v9956))
  t267 = (0x12 * extract<7:0>(v9956))
  t268 = (0x13 * extract<7:0>(v9956))
  t269 = (0x14 * extract<7:0>(v9956))
  t270 = (0x15 * extract<7:0>(v9956))
  t271 = (0x16 * extract<7:0>(v9956))
  t272 = (0x17 * extract<7:0>(v9956))
  t273 = (0x18 * extract<7:0>(v9956))
  t274 = (0x19 * extract<7:0>(v9956))
  t275 = (0x1a * extract<7:0>(v9956))
  t276 = (0x1b * extract<7:0>(v9956))
  t277 = (0x1c * extract<7:0>(v9956))
  t278 = (0x1d * extract<7:0>(v9956))
  t279 = (0x1e * extract<7:0>(v9956))
  t280 = (0x1f * extract<7:0>(v9956))
  t281 = (0x20 * extract<7:0>(v9956))
  t282 = (0x21 * extract<7:0>(v9956))
  t283 = (0x22 * extract<7:0>(v9956))
  t284 = (0x23 * extract<7:0>(v9956))
  t285 = (0x24 * extract<7:0>(v9956))
  t286 = (0x25 * extract<7:0>(v9956))
  t287 = (0x26 * extract<7:0>(v9956))
  t288 = (0x27 * extract<7:0>(v9956))
  t289 = (0x28 * extract<7:0>(v9956))
  t290 = (0x29 * extract<7:0>(v9956))
  t291 = (0x2a * extract<7:0>(v9956))
  t292 = (0x2b * extract<7:0>(v9956))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812141a5: mov rax, qword ptr [r12]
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

    // 0x181687496: xor r10, r9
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

    // 0x181687518: mov r9, r11
    r9 = v2864;

    // 0x18168751b: xor r9, r8
    r9 = v3164;

    // 0x181687522: mov rax, r9
    rax = v3175;

    // 0x181687529: mov rbx, r9
    rbx = v3175;

    // 0x18168756c: mov rdi, r13
    rdi = v2929;

    // 0x181687579: add r14, rdx
    r14 = v2898;

    // 0x181687586: mov rsi, r13
    rsi = v3304;

    // 0x181687589: imul rsi, rcx
    rsi = v3312;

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

    // 0x1816876be: or rax, rdx
    rax = v3592;

    // 0x1816876cf: mov rax, r15
    rax = v3377;

    // 0x1816876d2: xor rax, rbx
    rax = v3700;

    // 0x1816876d9: mov rdx, rax
    rdx = v3711;

    // 0x1816876e0: mov r10, rax
    r10 = v3711;

    // 0x181687710: imul r8, rax
    r8 = v3676;

    // 0x181687714: mov r10, rax
    r10 = v3776;

    // 0x181687724: mov r11, qword ptr [rbp - 0x60]
    r11 = v3362;

    // 0x181687728: imul r9, r11
    r9 = v3816;

    // 0x181687738: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3271;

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

    // 0x18168782b: mov rax, r14
    rax = v4102;

    // 0x18168782e: sub rax, r15
    rax = v4104;

    // 0x181687831: sub rax, rdx
    rax = v4106;

    // 0x181687834: imul rdi, r10
    rdi = v4086;

    // 0x181687838: sub rdi, rdx
    rdi = v4122;

    // 0x18168783b: add rdx, r15
    rdx = v3377;

    // 0x181687842: mov rsi, rax
    rsi = v4114;

    // 0x181687845: mov r10, qword ptr [rbp - 0x30]
    r10 = v3281;

    // 0x181687849: imul rsi, r10
    rsi = v4153;

    // 0x18168784d: add rdx, rsi
    rdx = v4157;

    // 0x181687856: imul rdi, r11
    rdi = v4169;

    // 0x18168789a: imul r8, r11
    r8 = v4233;

    // 0x1816878ad: mov rax, rsi
    rax = v4286;

    // 0x1816878c1: mov r15, qword ptr [rbp - 0x28]
    r15 = v2831;

    // 0x1816878cf: or rdx, rax
    rdx = v4292;

    // 0x1816878d9: mov rax, r12
    rax = v4333;

    // 0x1816878e3: add rax, rdx
    rax = v4326;

    // 0x1816878e6: mov rdx, r14
    rdx = v4102;

    // 0x1816878ec: mov rdi, rdx
    rdi = v4359;

    // 0x1816878ef: imul rdi, r10
    rdi = v4367;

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

    // 0x181687923: imul rsi, r9
    rsi = v4420;

    // 0x181687936: imul r8, r11
    r8 = v4450;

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

    // 0x181687994: add rdx, rdi
    rdx = v4598;

    // 0x1816879a1: mov rdi, rax
    rdi = v4631;

    // 0x1816879a4: imul rdi, qword ptr [rbp - 0x30]
    rdi = v4639;

    // 0x1816879c5: or r8, rsi
    r8 = v4647;

    // 0x1816879cb: imul rcx, r9
    rcx = v4686;

    // 0x1816879de: mov rbx, r11
    rbx = v3824;

    // 0x1816879e1: imul r8, r11
    r8 = v4714;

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

    // 0x181687a8e: mov rdi, r15
    rdi = v4934;

    // 0x181687a94: sub rdi, rax
    rdi = v4938;

    // 0x181687a97: add rax, r14
    rax = v4869;

    // 0x181687a9a: mov r14, qword ptr [rbp - 0x30]
    r14 = v3281;

    // 0x181687a9e: imul rdi, r14
    rdi = v4946;

    // 0x181687aaa: mov rsi, rax
    rsi = v4979;

    // 0x181687abe: or rdi, rsi
    rdi = v4983;

    // 0x181687ac1: mov r13, r12
    r13 = v4905;

    // 0x181687ac4: mov r9, r12
    r9 = v4905;

    // 0x181687ace: add r9, rdi
    r9 = v5015;

    // 0x181687ad1: mov rdi, r15
    rdi = v4934;

    // 0x181687ad7: mov r8, rdi
    r8 = v5048;

    // 0x181687ada: imul r8, r14
    r8 = v5056;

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

    // 0x181687b11: imul rdx, r15
    rdx = v5120;

    // 0x181687b24: mov r14, qword ptr [rbp - 0x60]
    r14 = v3362;

    // 0x181687b28: imul rsi, r14
    rsi = v5150;

    // 0x181687b4c: mov r12, r11
    r12 = v4760;

    // 0x181687b6f: imul r9, r14
    r9 = v5234;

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

    // 0x181687bbb: mov rsi, r8
    rsi = v5340;

    // 0x181687bc1: add rdi, rdx
    rdi = v5319;

    // 0x181687bc4: sub rsi, rdx
    rsi = v5344;

    // 0x181687bc7: imul rsi, rbx
    rsi = v5360;

    // 0x181687bed: mov rbx, qword ptr [rbp - 8]
    rbx = v3408;

    // 0x181687bfa: or rsi, rax
    rsi = v5398;

    // 0x181687bfd: mov rax, r13
    rax = v5022;

    // 0x181687c03: mov rcx, r15
    rcx = v5128;

    // 0x181687c06: imul rax, r15
    rax = v5441;

    // 0x181687c0a: mov rdx, r8
    rdx = v5340;

    // 0x181687c0d: mov r13, r8
    r13 = v5340;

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

    // 0x181687c8a: imul rdx, rcx
    rdx = v5608;

    // 0x181687c8e: mov r11, rcx
    r11 = v5449;

    // 0x181687c91: mov rsi, r13
    rsi = v5457;

    // 0x181687ca7: mov rbx, r15
    rbx = v5538;

    // 0x181687cbf: or rdi, rdx
    rdi = v5669;

    // 0x181687cc2: mov rdx, r12
    rdx = v5604;

    // 0x181687cc8: imul rdx, rcx
    rdx = v5710;

    // 0x181687ccc: mov rsi, r13
    rsi = v5457;

    // 0x181687ccf: mov r12, r13
    r12 = v5457;

    // 0x181687ce7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3381;

    // 0x181687cf9: or r15, rdx
    r15 = v5750;

    // 0x181687d0a: mov r13, rdi
    r13 = v5800;

    // 0x181687d10: imul r13, r11
    r13 = v5804;

    // 0x181687d14: mov rdx, r12
    rdx = v5724;

    // 0x181687d28: mov rcx, r9
    rcx = v5559;

    // 0x181687d38: or rcx, r8
    rcx = v5793;

    // 0x181687d42: imul rdi, r11
    rdi = v5911;

    // 0x181687d4a: mov rax, r12
    rax = v5724;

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

    // 0x181687d8c: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6010;

    // 0x181687dba: mov r11, qword ptr [rbp - 0x60]
    r11 = v3362;

    // 0x181687dbe: imul rdi, r11
    rdi = v6043;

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

    // 0x181687e6d: xor rdi, r10
    rdi = v6252;

    // 0x181687e7e: mov r9, r11
    r9 = v6212;

    // 0x181687e81: xor r9, r8
    r9 = v6318;

    // 0x181687e88: mov rax, r9
    rax = v6329;

    // 0x181687e8f: mov rsi, r9
    rsi = v6329;

    // 0x181687e9c: xor rsi, r9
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

    // 0x181687f90: shr rdi, cl
    rdi = v6645;

    // 0x181687fa5: mov r12, r11
    r12 = v6212;

    // 0x181687fa8: xor r12, r10
    r12 = v6672;

    // 0x181687faf: mov rsi, r12
    rsi = v6683;

    // 0x181687fb6: mov r9, r12
    r9 = v6683;

    // 0x181687fbb: shr r9, cl
    r9 = v6696;

    // 0x181687fdb: mov r10, r11
    r10 = v6212;

    // 0x181687fde: xor r10, r8
    r10 = v6738;

    // 0x181687fe5: mov rsi, r10
    rsi = v6749;

    // 0x181687fec: mov r12, r10
    r12 = v6749;

    // 0x181687ff1: shr r12, cl
    r12 = v6762;

    // 0x18168802c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3281;

    // 0x181688041: sub r12, r14
    r12 = v6857;

    // 0x181688044: imul r12, r8
    r12 = v6859;

    // 0x18168805e: mov r15, r11
    r15 = v6212;

    // 0x181688061: xor r15, r10
    r15 = v6882;

    // 0x181688068: mov rsi, r15
    rsi = v6893;

    // 0x18168806f: mov r13, r15
    r13 = v6893;

    // 0x181688074: shr r13, cl
    r13 = v6906;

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

    // 0x1816880ca: shr r8, cl
    r8 = v7019;

    // 0x1816880dc: add r12, r14
    r12 = v6867;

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

    // 0x181688187: imul rcx, rax
    rcx = v7242;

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

    // 0x1816882af: mov r9, qword ptr [rbp - 0x18]
    r9 = v7263;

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

    // 0x18168838e: lea r12, [r9 + r10]
    r12 = v7639;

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

    // 0x181688469: mov rax, r15
    rax = v8127;

    // 0x181688473: sub rax, r10
    rax = v8144;

    // 0x181688476: sub rax, r11
    rax = v8152;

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
    rdx = v8290;

    // 0x1816884ff: or rdx, r13
    rdx = v8294;

    // 0x181688502: mov r9, r13
    r9 = v8180;

    // 0x18168850c: mov r12, qword ptr [rbp - 0x20]
    r12 = v7582;

    // 0x181688510: or rdx, r12
    rdx = v8321;

    // 0x181688513: imul rcx, rdx
    rcx = v8261;

    // 0x181688517: add rsi, rcx
    rsi = t6;

    // 0x18168851a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x18168852f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3941;

    // 0x181688533: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3993;

    // 0x18168853a: sub rcx, rsi
    rcx = t7;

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
    r9 = t8;

    // 0x181688585: lea rdi, [r9 + r8]
    rdi = t9;

    // 0x181688589: imul rdi, r10
    rdi = v8495;

    // 0x18168859a: lea rsi, [rbx + rdi]
    rsi = t10;

    // 0x18168859e: sub rax, rsi
    rax = t11;

    // 0x1816885ab: add rcx, rax
    rcx = t12;

    // 0x1816885ae: imul rcx, r11
    rcx = v8522;

    // 0x1816885b2: sub r8, rcx
    r8 = t13;

    // 0x1816885b5: add r9, r8
    r9 = t14;

    // 0x1816885b8: sub r8, rbx
    r8 = t15;

    // 0x1816885c5: mov r11, qword ptr [rbp - 0x58]
    r11 = v8057;

    // 0x1816885db: add rbx, r8
    rbx = t16;

    // 0x1816885de: add rax, r8
    rax = t17;

    // 0x1816885e1: mov r8, r9
    r8 = v8542;

    // 0x1816885e4: sub r8, rdi
    r8 = t18;

    // 0x1816885e7: sub rbx, rdi
    rbx = t19;

    // 0x1816885ea: sub rax, rdi
    rax = t20;

    // 0x1816885ed: add rcx, rsi
    rcx = t21;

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

    // 0x181688612: add rbx, rcx
    rbx = t22;

    // 0x18168861a: add rbx, rax
    rbx = v8672;

    // 0x181688627: mov r12, r14
    r12 = v8240;

    // 0x18168862d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3980;

    // 0x181688634: sub rcx, rax
    rcx = t23;

    // 0x181688641: add rsi, rcx
    rsi = t24;

    // 0x181688644: imul rsi, rdx
    rsi = v8715;

    // 0x181688655: add rcx, rsi
    rcx = t25;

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

    // 0x181688688: imul r11, rdx
    r11 = v8772;

    // 0x18168868c: mov rdx, r10
    rdx = v8281;

    // 0x18168868f: imul rdx, rsi
    rdx = v8749;

    // 0x181688693: mov rdi, rdx
    rdi = v8799;

    // 0x181688699: mov r8, r11
    r8 = v8793;

    // 0x1816886a6: mov r9, qword ptr [rbp - 0x60]
    r9 = v3362;

    // 0x1816886b0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6124;

    // 0x1816886b7: mov r14, qword ptr [rbp - 0x118]
    r14 = v6145;

    // 0x1816886be: sbb r14, r11
    r14 = v8855;

    // 0x1816886c5: imul rbx, rsi
    rbx = v8847;

    // 0x1816886c9: add rdi, rbx
    rdi = v8869;

    // 0x1816886ed: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3849;

    // 0x1816886f4: mov r13, r12
    r13 = v8694;

    // 0x1816886f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v8180;

    // 0x181688700: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8749;

    // 0x18168870a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8772;

    // 0x181688717: mov rax, rsi
    rax = v8974;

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

    // 0x181688758: imul r10, rax
    r10 = v9056;

    // 0x18168875f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6124;

    // 0x181688769: mov r14, qword ptr [rbp - 0x28]
    r14 = v7250;

    // 0x18168876d: imul rsi, r14
    rsi = v9078;

    // 0x181688771: add rdx, rsi
    rdx = v9096;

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
    rax = t26;

    // 0x1816887da: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3902;

    // 0x1816887e1: mov rdx, r8
    rdx = v9241;

    // 0x1816887e4: sub rdx, rax
    rdx = t27;

    // 0x1816887f1: add rcx, rdx
    rcx = t28;

    // 0x1816887f4: add rcx, qword ptr [rbp - 0x88]
    rcx = t29;

    // 0x1816887fb: mov r10, qword ptr [rbp - 0x20]
    r10 = v7582;

    // 0x181688803: sub rdx, rcx
    rdx = v9245;

    // 0x181688810: add rsi, rdx
    rsi = t30;

    // 0x181688813: add rdx, r15
    rdx = t31;

    // 0x181688816: mov r11, qword ptr [rbp - 8]
    r11 = v7912;

    // 0x18168881e: sub rdx, rsi
    rdx = v9295;

    // 0x18168882b: add rdi, rdx
    rdi = t32;

    // 0x18168882e: add rcx, rax
    rcx = v9233;

    // 0x181688831: add rcx, rsi
    rcx = v9327;

    // 0x18168883e: add rax, rcx
    rax = t33;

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

    // 0x1816888a2: imul rcx, qword ptr [rbp - 0x38]
    rcx = v9425;

    // 0x1816888bc: sub rdx, rdi
    rdx = v9437;

    // 0x1816888cc: imul r8, r14
    r8 = v9469;

    // 0x1816888e4: sub rdx, rsi
    rdx = v9481;

    // 0x1816888f8: sub rdx, r10
    rdx = v9503;

    // 0x18168890c: add rax, rbx
    rax = v9376;

    // 0x181688912: add rax, rdi
    rax = v9555;

    // 0x181688918: add rax, rsi
    rax = v9571;

    // 0x18168891b: add rax, r10
    rax = v9579;

    // 0x18168891e: add rax, r11
    rax = v9587;

    // 0x18168893c: pop rbp
    rbp = v2057;

    // 0x1803e5ed0: mov rsp, r12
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
    rdx = t34;

    // 0x180185ab4: mov r15, rdx
    r15 = v9813;

    // 0x180185ab7: shr r15, 0x20
    r15 = t35;

    // 0x180185abb: mov rcx, rdx
    rcx = v9813;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t36;

    // 0x180185ac2: shr r15, cl
    r15 = t37;

    // 0x180185ac5: xor r15, rdx
    r15 = t38;

    // 0x180185ac8: imul r15, rax
    r15 = t39;

    // 0x180185acc: xor r15, rbx
    r15 = t40;

    // 0x180185ad9: imul rax, r15
    rax = t41;

    // 0x180185ae4: neg rax
    rax = t42;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t43;

    // 0x180185b00: neg rax
    rax = t44;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t45;

    // 0x180185b1c: neg rax
    rax = t46;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t47;

    // 0x180185b38: neg rax
    rax = t48;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t49;

    // 0x180185b57: xor r8, rbx
    r8 = t50;

    // 0x180185b5a: xor r8, rax
    r8 = t51;

    // 0x180185b67: imul rax, r15
    rax = t52;

    // 0x180185b72: sub r9, rax
    r9 = t53;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t54;
    *(uint8_t*)0x7fff001fee4e = t55;
    *(uint8_t*)0x7fff001fee4d = t56;
    *(uint8_t*)0x7fff001fee4c = t57;
    *(uint8_t*)0x7fff001fee4b = t58;
    *(uint8_t*)0x7fff001fee4a = t59;
    *(uint8_t*)0x7fff001fee49 = t60;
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
    *(uint8_t*)0x7fff001fee7f = t61;
    *(uint8_t*)0x7fff001fee7e = t62;
    *(uint8_t*)0x7fff001fee7d = t63;
    *(uint8_t*)0x7fff001fee7c = t64;
    *(uint8_t*)0x7fff001fee7b = t65;
    *(uint8_t*)0x7fff001fee7a = t66;
    *(uint8_t*)0x7fff001fee79 = t67;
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
    *(uint8_t*)0x7fff001fee27 = t68;
    *(uint8_t*)0x7fff001fee26 = t69;
    *(uint8_t*)0x7fff001fee25 = t70;
    *(uint8_t*)0x7fff001fee24 = t71;
    *(uint8_t*)0x7fff001fee23 = t72;
    *(uint8_t*)0x7fff001fee22 = t73;
    *(uint8_t*)0x7fff001fee21 = t74;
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
    *(uint8_t*)0x7fff001feebf = t75;
    *(uint8_t*)0x7fff001feebe = t76;
    *(uint8_t*)0x7fff001feebd = t77;
    *(uint8_t*)0x7fff001feebc = t78;
    *(uint8_t*)0x7fff001feebb = t79;
    *(uint8_t*)0x7fff001feeba = t80;
    *(uint8_t*)0x7fff001feeb9 = t81;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t82;
    *(uint8_t*)0x7fff001feec6 = t83;
    *(uint8_t*)0x7fff001feec5 = t84;
    *(uint8_t*)0x7fff001feec4 = t85;
    *(uint8_t*)0x7fff001feec3 = t86;
    *(uint8_t*)0x7fff001feec2 = t87;
    *(uint8_t*)0x7fff001feec1 = t88;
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
    *(uint8_t*)0x7fff001feee7 = t89;
    *(uint8_t*)0x7fff001feee6 = t90;
    *(uint8_t*)0x7fff001feee5 = t91;
    *(uint8_t*)0x7fff001feee4 = t92;
    *(uint8_t*)0x7fff001feee3 = t93;
    *(uint8_t*)0x7fff001feee2 = t94;
    *(uint8_t*)0x7fff001feee1 = t95;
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
    *(uint8_t*)0x7fff001feeff = t96;
    *(uint8_t*)0x7fff001feefe = t97;
    *(uint8_t*)0x7fff001feefd = t98;
    *(uint8_t*)0x7fff001feefc = t99;
    *(uint8_t*)0x7fff001feefb = t100;
    *(uint8_t*)0x7fff001feefa = t101;
    *(uint8_t*)0x7fff001feef9 = t102;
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
    *(uint8_t*)0x7fff001fef0f = t103;
    *(uint8_t*)0x7fff001fef0e = t104;
    *(uint8_t*)0x7fff001fef0d = t105;
    *(uint8_t*)0x7fff001fef0c = t106;
    *(uint8_t*)0x7fff001fef0b = t107;
    *(uint8_t*)0x7fff001fef0a = t108;
    *(uint8_t*)0x7fff001fef09 = t109;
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
    *(uint8_t*)0x7fff001fef37 = t110;
    *(uint8_t*)0x7fff001fef36 = t111;
    *(uint8_t*)0x7fff001fef35 = t112;
    *(uint8_t*)0x7fff001fef34 = t113;
    *(uint8_t*)0x7fff001fef33 = t114;
    *(uint8_t*)0x7fff001fef32 = t115;
    *(uint8_t*)0x7fff001fef31 = t116;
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
    *(uint8_t*)0x7fff001fef67 = t117;
    *(uint8_t*)0x7fff001fef66 = t118;
    *(uint8_t*)0x7fff001fef65 = t119;
    *(uint8_t*)0x7fff001fef64 = t120;
    *(uint8_t*)0x7fff001fef63 = t121;
    *(uint8_t*)0x7fff001fef62 = t122;
    *(uint8_t*)0x7fff001fef61 = t123;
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
    *(uint8_t*)0x7fff001fef7f = t124;
    *(uint8_t*)0x7fff001fef7e = t125;
    *(uint8_t*)0x7fff001fef7d = t126;
    *(uint8_t*)0x7fff001fef7c = t127;
    *(uint8_t*)0x7fff001fef7b = t128;
    *(uint8_t*)0x7fff001fef7a = t129;
    *(uint8_t*)0x7fff001fef79 = t130;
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
    *(uint8_t*)0x7fff001fefbf = t131;
    *(uint8_t*)0x7fff001fefbe = t132;
    *(uint8_t*)0x7fff001fefbd = t133;
    *(uint8_t*)0x7fff001fefbc = t134;
    *(uint8_t*)0x7fff001fefbb = t135;
    *(uint8_t*)0x7fff001fefba = t136;
    *(uint8_t*)0x7fff001fefb9 = t137;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c424a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812141b6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812141c4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1812141d9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1816873d4: push rbp
    *(uint8_t*)0x7fff001fee37 = t131;
    *(uint8_t*)0x7fff001fee36 = t132;
    *(uint8_t*)0x7fff001fee35 = t133;
    *(uint8_t*)0x7fff001fee34 = t134;
    *(uint8_t*)0x7fff001fee33 = t135;
    *(uint8_t*)0x7fff001fee32 = t136;
    *(uint8_t*)0x7fff001fee31 = t137;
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
    *(bytes<0>*)<sym> = 0x446af6d4637beb1a;

    // 0x181687558: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3240;

    // 0x18168756f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc840912bbb73345e;

    // 0x181687575: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3281;

    // 0x181687597: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x597d79a8981a4037;

    // 0x1816875aa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x597d79a8981a4038;

    // 0x1816875b0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xe1;
    *(uint8_t*)0x7fff001fedee = 0xf6;
    *(uint8_t*)0x7fff001feded = 0xe;
    *(uint8_t*)0x7fff001fedec = 0xe;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0xcf;
    *(uint8_t*)0x7fff001fede9 = 0xb2;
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
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687717: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3776;

    // 0x18168773c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xee3d602b47de7b62;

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
    *(uint8_t*)0x7fff001fed17 = t138;
    *(uint8_t*)0x7fff001fed16 = t139;
    *(uint8_t*)0x7fff001fed15 = t140;
    *(uint8_t*)0x7fff001fed14 = t141;
    *(uint8_t*)0x7fff001fed13 = t142;
    *(uint8_t*)0x7fff001fed12 = t143;
    *(uint8_t*)0x7fff001fed11 = t144;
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
    *(uint8_t*)0x7fff001fedcf = t145;
    *(uint8_t*)0x7fff001fedce = t146;
    *(uint8_t*)0x7fff001fedcd = t147;
    *(uint8_t*)0x7fff001fedcc = t148;
    *(uint8_t*)0x7fff001fedcb = t149;
    *(uint8_t*)0x7fff001fedca = t150;
    *(uint8_t*)0x7fff001fedc9 = t151;
    *(uint64_t*)0x7fff001fedc8 = v3941;

    // 0x18168778f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t152;
    *(uint8_t*)0x7fff001fed06 = t153;
    *(uint8_t*)0x7fff001fed05 = t154;
    *(uint8_t*)0x7fff001fed04 = t155;
    *(uint8_t*)0x7fff001fed03 = t156;
    *(uint8_t*)0x7fff001fed02 = t157;
    *(uint8_t*)0x7fff001fed01 = t158;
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
    *(uint8_t*)0x7fff001fed47 = t159;
    *(uint8_t*)0x7fff001fed46 = t160;
    *(uint8_t*)0x7fff001fed45 = t161;
    *(uint8_t*)0x7fff001fed44 = t162;
    *(uint8_t*)0x7fff001fed43 = t163;
    *(uint8_t*)0x7fff001fed42 = t164;
    *(uint8_t*)0x7fff001fed41 = t165;
    *(uint64_t*)0x7fff001fed40 = v3980;

    // 0x1816877b6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t166;
    *(uint8_t*)0x7fff001fed0e = t167;
    *(uint8_t*)0x7fff001fed0d = t168;
    *(uint8_t*)0x7fff001fed0c = t169;
    *(uint8_t*)0x7fff001fed0b = t170;
    *(uint8_t*)0x7fff001fed0a = t171;
    *(uint8_t*)0x7fff001fed09 = t172;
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
    *(uint8_t*)0x7fff001fed67 = t173;
    *(uint8_t*)0x7fff001fed66 = t174;
    *(uint8_t*)0x7fff001fed65 = t175;
    *(uint8_t*)0x7fff001fed64 = t176;
    *(uint8_t*)0x7fff001fed63 = t177;
    *(uint8_t*)0x7fff001fed62 = t178;
    *(uint8_t*)0x7fff001fed61 = t179;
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

    // 0x181687a3e: mov dword ptr [rax + rdi], esi
    *(uint32_t*)0x7fff001fed60 = 0xd;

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
    *(uint8_t*)0x7fff001fed57 = 0xb4;
    *(uint8_t*)0x7fff001fed56 = 0xef;
    *(uint8_t*)0x7fff001fed55 = 0x2c;
    *(uint8_t*)0x7fff001fed54 = 0x82;
    *(uint64_t*)0x7fff001fed50 = v4897;

    // 0x181687ab0: cmp rsi, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687af2: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5066;

    // 0x181687b03: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5100;

    // 0x181687b7e: mov qword ptr [rdi + r8], rsi
    *(uint64_t*)0x7fff001fed60 = v5256;

    // 0x181687b97: cmp rdx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x181687bda: mov dword ptr [rsi + rdi], edx
    *(uint8_t*)0x7fff001fed53 = 0xbd;
    *(uint8_t*)0x7fff001fed52 = 0xf9;
    *(uint8_t*)0x7fff001fed51 = 0xa4;
    *(uint32_t*)0x7fff001fed50 = 0xbdf9a4d6;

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
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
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
    *(uint8_t*)0x7fff001fed21 = 0x38;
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
    *(bytes<0>*)<sym> = 0xb4dabf6a9cca7649;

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
    *(bytes<0>*)<sym> = 0x8120258cd9db7a78;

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
    *(bytes<0>*)<sym> = 0xc366035d0c591d4c;

    // 0x1816881a7: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1816881f2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x269bcf9f68d8c548;

    // 0x181688208: mov dword ptr [rbp - 0xbc], r8d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18168823b: movdqu xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x181688257: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc7175aecfc98b93c;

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
    *(uint8_t*)0x7fff001fedaf = 0x16;
    *(uint8_t*)0x7fff001fedae = 0xeb;
    *(uint8_t*)0x7fff001fedad = 0x94;
    *(uint8_t*)0x7fff001fedac = 0x2;
    *(uint8_t*)0x7fff001fedab = 0xfc;
    *(uint8_t*)0x7fff001fedaa = 0x80;
    *(uint8_t*)0x7fff001feda9 = 0xad;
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
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x10;

    // 0x18168841d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x36b294be1f394941;

    // 0x18168842f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xb4;
    *(uint8_t*)0x7fff001fedde = 0xef;
    *(uint8_t*)0x7fff001feddd = 0x2c;
    *(uint8_t*)0x7fff001feddc = 0x82;
    *(uint8_t*)0x7fff001feddb = 0xbd;
    *(uint8_t*)0x7fff001fedda = 0xf9;
    *(uint8_t*)0x7fff001fedd9 = 0xa4;
    *(uint64_t*)0x7fff001fedd8 = v8057;

    // 0x1816884ad: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x2;
    *(uint8_t*)0x7fff001fed9e = 0x1e;
    *(uint8_t*)0x7fff001fed9d = 0x40;
    *(uint8_t*)0x7fff001fed9c = 0x1d;
    *(uint8_t*)0x7fff001fed9b = 0x2b;
    *(uint8_t*)0x7fff001fed9a = 0x98;
    *(uint8_t*)0x7fff001fed99 = 0x22;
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
    *(uint8_t*)0x7fff001fee47 = 0x2;
    *(uint8_t*)0x7fff001fee46 = 0x1e;
    *(uint8_t*)0x7fff001fee45 = 0x40;
    *(uint8_t*)0x7fff001fee44 = 0x1d;
    *(uint8_t*)0x7fff001fee43 = 0x2b;
    *(uint8_t*)0x7fff001fee42 = 0x98;
    *(uint8_t*)0x7fff001fee41 = 0x22;
    *(uint64_t*)0x7fff001fee40 = v8225;

    // 0x181688525: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001feebf = t187;
    *(uint8_t*)0x7fff001feebe = t188;
    *(uint8_t*)0x7fff001feebd = t189;
    *(uint8_t*)0x7fff001feebc = t190;
    *(uint8_t*)0x7fff001feebb = t191;
    *(uint8_t*)0x7fff001feeba = t192;
    *(uint8_t*)0x7fff001feeb9 = t193;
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
    *(uint8_t*)0x7fff001feec7 = t194;
    *(uint8_t*)0x7fff001feec6 = t195;
    *(uint8_t*)0x7fff001feec5 = t196;
    *(uint8_t*)0x7fff001feec4 = t197;
    *(uint8_t*)0x7fff001feec3 = t198;
    *(uint8_t*)0x7fff001feec2 = t199;
    *(uint8_t*)0x7fff001feec1 = t200;
    *(uint64_t*)0x7fff001feec0 = v8684;

    // 0x1816886cf: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t201;
    *(uint8_t*)0x7fff001fef36 = t202;
    *(uint8_t*)0x7fff001fef35 = t203;
    *(uint8_t*)0x7fff001fef34 = t204;
    *(uint8_t*)0x7fff001fef33 = t205;
    *(uint8_t*)0x7fff001fef32 = t206;
    *(uint8_t*)0x7fff001fef31 = t207;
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
    *(uint8_t*)0x7fff001fefdf = t208;
    *(uint8_t*)0x7fff001fefde = t209;
    *(uint8_t*)0x7fff001fefdd = t210;
    *(uint8_t*)0x7fff001fefdc = t211;
    *(uint8_t*)0x7fff001fefdb = t212;
    *(uint8_t*)0x7fff001fefda = t213;
    *(uint8_t*)0x7fff001fefd9 = t214;
    *(uint64_t*)0x7fff001fefd8 = v9357;

    // 0x18168886a: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9390;

    // 0x1803e5ed3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x1803e5ed8;

    // 0x1803e5ee0: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x1803e5ee5;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t215;
    *(uint8_t*)0x7fff001feff6 = t216;
    *(uint8_t*)0x7fff001feff5 = t217;
    *(uint8_t*)0x7fff001feff4 = t218;
    *(uint8_t*)0x7fff001feff3 = t219;
    *(uint8_t*)0x7fff001feff2 = t220;
    *(uint8_t*)0x7fff001feff1 = t221;
    *(uint64_t*)0x7fff001feff0 = v9669;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t222;
    *(uint8_t*)0x7fff001fefee = t223;
    *(uint8_t*)0x7fff001fefed = t224;
    *(uint8_t*)0x7fff001fefec = t225;
    *(uint8_t*)0x7fff001fefeb = t226;
    *(uint8_t*)0x7fff001fefea = t227;
    *(uint8_t*)0x7fff001fefe9 = t228;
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
    *(uint8_t*)0x7fff001fefdf = t229;
    *(uint8_t*)0x7fff001fefde = t230;
    *(uint8_t*)0x7fff001fefdd = t231;
    *(uint8_t*)0x7fff001fefdc = t232;
    *(uint8_t*)0x7fff001fefdb = t233;
    *(uint8_t*)0x7fff001fefda = t234;
    *(uint8_t*)0x7fff001fefd9 = t235;
    *(uint64_t*)0x7fff001fefd8 = v9689;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t236;
    *(uint8_t*)0x7fff001fefd6 = t237;
    *(uint8_t*)0x7fff001fefd5 = t238;
    *(uint8_t*)0x7fff001fefd4 = t239;
    *(uint8_t*)0x7fff001fefd3 = t240;
    *(uint8_t*)0x7fff001fefd2 = t241;
    *(uint8_t*)0x7fff001fefd1 = t242;
    *(uint64_t*)0x7fff001fefd0 = v9647;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t243;
    *(uint8_t*)0x7fff001fefce = t244;
    *(uint8_t*)0x7fff001fefcd = t245;
    *(uint8_t*)0x7fff001fefcc = t246;
    *(uint8_t*)0x7fff001fefcb = t247;
    *(uint8_t*)0x7fff001fefca = t248;
    *(uint8_t*)0x7fff001fefc9 = t249;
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
    *(uint8_t*)0x0 = t250;
    *(uint8_t*)0x0 = t250;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t251;
    *(uint8_t*)0x0 = t251;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t252;
    *(uint8_t*)0x0 = t252;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t253;
    *(uint8_t*)0x0 = t253;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;
```
