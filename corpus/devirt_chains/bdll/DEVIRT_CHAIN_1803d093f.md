# Devirtualized pseudocode — chain bdll_1803d093f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d093f` |
| seed | `0xb4e3a6beb0bafdc1` |
| insns_emulated | `4000` |
| expected_insns | `898` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1800dc8dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2587 |
| raw mem_writes | 2084 |
| stmts after lifting | 4671 |
| constant-only writes before fold | 3127 |
| constant-only writes after fold  | 3127 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 1520 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xbed31c75f11f07d8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff0
   rip = 0x1800dc8e0
```

## CSE common sub-expressions

```
    t1 = (v3255 & v3240)
    t2 = (0x50 + v2805)
    t3 = (v3264 & v3240)
    t4 = (v3242 >> 0x27)
    t5 = zext<?>(v3288)
    t6 = (v3289 << 0x27)
    t7 = (v3297 | v3266)
    t8 = (v2820 - v3304)
    t9 = (v3774 - v3304)
   t10 = (v3776 + v3325)
   t11 = (v3802 + v3794)
   t12 = (v3804 + v3853)
   t13 = (v4909 ^ v4905)
   t14 = (v4911 * v4905)
   t15 = (v4922 >> 0x3c)
   t16 = (v4931 >> 0x20)
   t17 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t18 = (v4949 ^ v4947)
   t19 = (v4951 * v4947)
   t20 = (v4962 >> 0x3c)
   t21 = (v4971 >> 0x20)
   t22 = (v4973 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
   t23 = (v4940 ^ v4918)
   t24 = (v4987 * v4905)
   t25 = (v4980 ^ v4958)
   t26 = (v4998 * v4947)
   t27 = (v5005 ^ v4994)
   t28 = (v5016 ^ v5009)
   t29 = (v5027 ^ v5025)
   t30 = (v5029 * v5025)
   t31 = (v5040 >> 0x3c)
   t32 = (v5049 >> 0x20)
   t33 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
   t34 = (v5058 ^ v5036)
   t35 = (v5065 * v5025)
   t36 = (v5072 ^ v4994)
   t37 = (v5083 ^ v5076)
   t38 = (v5094 ^ v5092)
   t39 = (v5096 * v5092)
   t40 = (v5107 >> 0x3c)
   t41 = (v5116 >> 0x20)
   t42 = (v5118 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
   t43 = (v5085 | v5018)
   t44 = (v5125 ^ v5103)
   t45 = (v5139 * v5092)
   t46 = (v5146 ^ v4994)
   t47 = (v5157 ^ v5150)
   t48 = (v5159 | v5132)
   t49 = concat(0x0, ((v5233 == 1) ? 0x1 : 0x0))
   t50 = (v5261 ^ v5259)
   t51 = (v5263 * v5259)
   t52 = (v5274 >> 0x3c)
   t53 = (v5283 >> 0x20)
   t54 = (v5285 >> (zext<64>(extract<7:0>(v5276)) & 0x3f))
   t55 = (v5292 ^ v5270)
   t56 = (v5299 * v5259)
   t57 = (v5306 ^ v4994)
   t58 = (v5330 - v5317)
   t59 = (v5340 + v5332)
   t60 = (v5310 - v5722)
   t61 = (v5784 + v5776)
   t62 = (v5805 - v5690)
   t63 = (v5807 + v5815)
   t64 = (v5807 + v5837)
   t65 = (v5894 * v5896)
   t66 = (v5896 - v5690)
   t67 = (v5837 + v5902)
   t68 = (v5902 + v5815)
   t69 = (v5963 - v6010)
   t70 = (v5898 - v5690)
   t71 = (v6043 + v5977)
   t72 = (v6051 - v5995)
   t73 = (v6387 - v6370)
   t74 = (v5955 - v6500)
   t75 = (v6702 - v6704)
   t76 = (v6748 - v6756)
   t77 = extract<63:56>(v2059)
   t78 = extract<55:48>(v2059)
   t79 = extract<47:40>(v2059)
   t80 = extract<39:32>(v2059)
   t81 = extract<31:24>(v2059)
   t82 = extract<23:16>(v2059)
   t83 = extract<15:8>(v2059)
   t84 = extract<63:56>(v2050)
   t85 = extract<55:48>(v2050)
   t86 = extract<47:40>(v2050)
   t87 = extract<39:32>(v2050)
   t88 = extract<31:24>(v2050)
   t89 = extract<23:16>(v2050)
   t90 = extract<15:8>(v2050)
   t91 = extract<63:56>(v2056)
   t92 = extract<55:48>(v2056)
   t93 = extract<47:40>(v2056)
   t94 = extract<39:32>(v2056)
   t95 = extract<31:24>(v2056)
   t96 = extract<23:16>(v2056)
   t97 = extract<15:8>(v2056)
   t98 = extract<63:56>(v2048)
   t99 = extract<55:48>(v2048)
  t100 = extract<47:40>(v2048)
  t101 = extract<39:32>(v2048)
  t102 = extract<31:24>(v2048)
  t103 = extract<23:16>(v2048)
  t104 = extract<15:8>(v2048)
  t105 = extract<63:56>(v2049)
  t106 = extract<55:48>(v2049)
  t107 = extract<47:40>(v2049)
  t108 = extract<39:32>(v2049)
  t109 = extract<31:24>(v2049)
  t110 = extract<23:16>(v2049)
  t111 = extract<15:8>(v2049)
  t112 = extract<63:56>(v2055)
  t113 = extract<55:48>(v2055)
  t114 = extract<47:40>(v2055)
  t115 = extract<39:32>(v2055)
  t116 = extract<31:24>(v2055)
  t117 = extract<23:16>(v2055)
  t118 = extract<15:8>(v2055)
  t119 = extract<63:56>(v2054)
  t120 = extract<55:48>(v2054)
  t121 = extract<47:40>(v2054)
  t122 = extract<39:32>(v2054)
  t123 = extract<31:24>(v2054)
  t124 = extract<23:16>(v2054)
  t125 = extract<15:8>(v2054)
  t126 = extract<63:56>(v2051)
  t127 = extract<55:48>(v2051)
  t128 = extract<47:40>(v2051)
  t129 = extract<39:32>(v2051)
  t130 = extract<31:24>(v2051)
  t131 = extract<23:16>(v2051)
  t132 = extract<15:8>(v2051)
  t133 = extract<63:56>(v2247)
  t134 = extract<55:48>(v2247)
  t135 = extract<47:40>(v2247)
  t136 = extract<39:32>(v2247)
  t137 = extract<31:24>(v2247)
  t138 = extract<23:16>(v2247)
  t139 = extract<15:8>(v2247)
  t140 = extract<63:56>(v2058)
  t141 = extract<55:48>(v2058)
  t142 = extract<47:40>(v2058)
  t143 = extract<39:32>(v2058)
  t144 = extract<31:24>(v2058)
  t145 = extract<23:16>(v2058)
  t146 = extract<15:8>(v2058)
  t147 = extract<63:56>(v2053)
  t148 = extract<55:48>(v2053)
  t149 = extract<47:40>(v2053)
  t150 = extract<39:32>(v2053)
  t151 = extract<31:24>(v2053)
  t152 = extract<23:16>(v2053)
  t153 = extract<15:8>(v2053)
  t154 = extract<63:56>(v2057)
  t155 = extract<55:48>(v2057)
  t156 = extract<47:40>(v2057)
  t157 = extract<39:32>(v2057)
  t158 = extract<31:24>(v2057)
  t159 = extract<23:16>(v2057)
  t160 = extract<15:8>(v2057)
  t161 = extract<63:56>(v2884)
  t162 = extract<55:48>(v2884)
  t163 = extract<47:40>(v2884)
  t164 = extract<39:32>(v2884)
  t165 = extract<31:24>(v2884)
  t166 = extract<23:16>(v2884)
  t167 = extract<15:8>(v2884)
  t168 = extract<63:56>(v2981)
  t169 = extract<55:48>(v2981)
  t170 = extract<47:40>(v2981)
  t171 = extract<39:32>(v2981)
  t172 = extract<31:24>(v2981)
  t173 = extract<23:16>(v2981)
  t174 = extract<15:8>(v2981)
  t175 = extract<63:56>(v2994)
  t176 = extract<55:48>(v2994)
  t177 = extract<47:40>(v2994)
  t178 = extract<39:32>(v2994)
  t179 = extract<31:24>(v2994)
  t180 = extract<23:16>(v2994)
  t181 = extract<15:8>(v2994)
  t182 = extract<63:56>(v3020)
  t183 = extract<55:48>(v3020)
  t184 = extract<47:40>(v3020)
  t185 = extract<39:32>(v3020)
  t186 = extract<31:24>(v3020)
  t187 = extract<23:16>(v3020)
  t188 = extract<15:8>(v3020)
  t189 = extract<63:56>(v3033)
  t190 = extract<55:48>(v3033)
  t191 = extract<47:40>(v3033)
  t192 = extract<39:32>(v3033)
  t193 = extract<31:24>(v3033)
  t194 = extract<23:16>(v3033)
  t195 = extract<15:8>(v3033)
  t196 = extract<63:56>(v3046)
  t197 = extract<55:48>(v3046)
  t198 = extract<47:40>(v3046)
  t199 = extract<39:32>(v3046)
  t200 = extract<31:24>(v3046)
  t201 = extract<23:16>(v3046)
  t202 = extract<15:8>(v3046)
  t203 = extract<63:56>(v2805)
  t204 = extract<55:48>(v2805)
  t205 = extract<47:40>(v2805)
  t206 = extract<39:32>(v2805)
  t207 = extract<31:24>(v2805)
  t208 = extract<23:16>(v2805)
  t209 = extract<15:8>(v2805)
  t210 = (v3266 - v3257)
  t211 = (extract<31:0>(v3273) + zext<?>(v3282))
  t212 = extract<63:56>(v5786)
  t213 = extract<55:48>(v5786)
  t214 = extract<47:40>(v5786)
  t215 = extract<39:32>(v5786)
  t216 = extract<31:24>(v5786)
  t217 = extract<23:16>(v5786)
  t218 = extract<15:8>(v5786)
  t219 = extract<63:56>(v5845)
  t220 = extract<55:48>(v5845)
  t221 = extract<47:40>(v5845)
  t222 = extract<39:32>(v5845)
  t223 = extract<31:24>(v5845)
  t224 = extract<23:16>(v5845)
  t225 = extract<15:8>(v5845)
  t226 = extract<63:56>(v6981)
  t227 = extract<55:48>(v6981)
  t228 = extract<47:40>(v6981)
  t229 = extract<39:32>(v6981)
  t230 = extract<31:24>(v6981)
  t231 = extract<23:16>(v6981)
  t232 = extract<15:8>(v6981)
  t233 = extract<63:56>(v7012)
  t234 = extract<55:48>(v7012)
  t235 = extract<47:40>(v7012)
  t236 = extract<39:32>(v7012)
  t237 = extract<31:24>(v7012)
  t238 = extract<23:16>(v7012)
  t239 = extract<15:8>(v7012)
  t240 = extract<63:56>(v7413)
  t241 = extract<55:48>(v7413)
  t242 = extract<47:40>(v7413)
  t243 = extract<39:32>(v7413)
  t244 = extract<31:24>(v7413)
  t245 = extract<23:16>(v7413)
  t246 = extract<15:8>(v7413)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e87329: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181226401: mov rbp, rsp
    rbp = v2770;

    // 0x18122640b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181226416: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x18122641b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181226423: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18122643f: mov r11, r8
    r11 = v2820;

    // 0x181226445: mov rax, r11
    rax = v2824;

    // 0x18122646a: mov r10, rcx
    r10 = v2869;

    // 0x181226471: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1812264b0: add rdi, r9
    rdi = v2952;

    // 0x1812264b3: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1812264bf: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1812264c8: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1812264e3: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1812264f2: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x181226501: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18122651c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181226545: mov rdi, r8
    rdi = v2820;

    // 0x181226548: sub rdi, rax
    rdi = v3102;

    // 0x181226579: mov r15, rbx
    r15 = v2809;

    // 0x181226583: mov r13, rsi
    r13 = v2807;

    // 0x18122658a: sub r9, rax
    r9 = v3179;

    // 0x18122658d: sub r9, rdi
    r9 = v3200;

    // 0x18122659d: add rdi, rax
    rdi = v3100;

    // 0x1812265b2: mov rdi, r14
    rdi = v2805;

    // 0x1812265b9: mov r9, r14
    r9 = v2805;

    // 0x1812265bc: and r9, rbx
    r9 = t1;

    // 0x1812265bf: lea r10, [r14 + 0x50]
    r10 = t2;

    // 0x1812265c3: and r10, rbx
    r10 = t3;

    // 0x1812265c6: shr rdi, 0x27
    rdi = t4;

    // 0x1812265cd: adc edi, 0
    rdi = t5;

    // 0x1812265d0: shl rdi, 0x27
    rdi = t6;

    // 0x1812265d4: or rdi, r10
    rdi = t7;

    // 0x1812265d7: sub r8, rdi
    r8 = t8;

    // 0x181226602: mov r13, rsi
    r13 = v3238;

    // 0x181226605: xor r13, r15
    r13 = v3350;

    // 0x18122660c: mov rcx, r13
    rcx = v3361;

    // 0x18122661a: mov r12, r13
    r12 = v3361;

    // 0x181226642: mov r13, rsi
    r13 = v3238;

    // 0x181226645: xor r13, r15
    r13 = v3422;

    // 0x18122664c: mov rcx, r13
    rcx = v3433;

    // 0x181226653: mov r14, r13
    r14 = v3433;

    // 0x18122667e: mov rax, rsi
    rax = v3238;

    // 0x181226681: xor rax, r13
    rax = v3489;

    // 0x181226688: mov rcx, rax
    rcx = v3500;

    // 0x18122668f: mov r12, rax
    r12 = v3500;

    // 0x1812266ad: mov rax, rsi
    rax = v3238;

    // 0x1812266b0: xor rax, rdx
    rax = v3547;

    // 0x1812266b7: mov rcx, rax
    rcx = v3558;

    // 0x1812266be: mov r13, rax
    r13 = v3558;

    // 0x1812266f5: mov rax, rsi
    rax = v3238;

    // 0x181226703: sub rdx, rsi
    rdx = v3656;

    // 0x181226709: mov r15, rsi
    r15 = v3238;

    // 0x18122672f: mov rbx, rsi
    rbx = v3238;

    // 0x18122673f: mov r13, qword ptr [rbp - 0x20]
    r13 = v2807;

    // 0x181226743: mov rax, r13
    rax = v3772;

    // 0x181226746: sub rax, rdi
    rax = t9;

    // 0x181226749: add rax, r9
    rax = t10;

    // 0x18122674c: lea rdx, [r8 + rdi]
    rdx = v3304;

    // 0x181226750: sub rax, r8
    rax = v3784;

    // 0x18122675d: add rsi, rax
    rsi = t11;

    // 0x181226774: imul r10, rax
    r10 = v3403;

    // 0x181226778: add rsi, r10
    rsi = t12;

    // 0x18122677b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3144;

    // 0x181226795: mov r14, qword ptr [rbp - 0x60]
    r14 = v2809;

    // 0x1812267b9: mov r12, qword ptr [rbp - 0x50]
    r12 = v2914;

    // 0x1812267bd: imul rcx, r12
    rcx = v3914;

    // 0x1812267e9: sub rdx, rax
    rdx = v3967;

    // 0x1812267fc: add rcx, rax
    rcx = v3993;

    // 0x181226803: add rcx, rsi
    rcx = v4001;

    // 0x18122681e: mov rdx, rcx
    rdx = v4023;

    // 0x181226821: mov r8, rcx
    r8 = v4023;

    // 0x181226824: xor rdx, rax
    rdx = v4025;

    // 0x18122682b: mov rcx, rdx
    rcx = v4038;

    // 0x181226832: mov r15, rdx
    r15 = v4038;

    // 0x18122684d: mov r9, r8
    r9 = v4029;

    // 0x181226850: xor r9, rsi
    r9 = v4078;

    // 0x181226857: mov rcx, r9
    rcx = v4089;

    // 0x18122685e: mov rdx, r9
    rdx = v4089;

    // 0x181226872: mov r11, r8
    r11 = v4029;

    // 0x181226875: xor r8, rax
    r8 = v4118;

    // 0x18122687c: mov rcx, r8
    rcx = v4129;

    // 0x181226883: mov r10, r8
    r10 = v4129;

    // 0x1812268d1: mov r8, r11
    r8 = v4120;

    // 0x1812268db: xor r8, rax
    r8 = v4233;

    // 0x1812268e2: mov rcx, r8
    rcx = v4255;

    // 0x1812268e9: mov r10, r8
    r10 = v4255;

    // 0x181226928: mov r8, r11
    r8 = v4120;

    // 0x18122692b: xor r8, rax
    r8 = v4347;

    // 0x181226932: mov rcx, r8
    rcx = v4358;

    // 0x181226939: mov r9, r8
    r9 = v4358;

    // 0x181226970: mov rdi, rax
    rdi = v4439;

    // 0x181226981: mov r10, qword ptr [rbp - 0x80]
    r10 = v3072;

    // 0x181226985: mov rax, r10
    rax = v4461;

    // 0x181226988: xor rax, rdx
    rax = v4459;

    // 0x18122698f: mov rcx, rax
    rcx = v4472;

    // 0x181226996: mov r9, rax
    r9 = v4472;

    // 0x1812269ad: mov r8, r10
    r8 = v4461;

    // 0x1812269b0: mov r11, r10
    r11 = v4461;

    // 0x1812269b3: xor r8, rax
    r8 = v4508;

    // 0x1812269ba: mov rcx, r8
    rcx = v4521;

    // 0x1812269c1: mov r10, r8
    r10 = v4521;

    // 0x1812269e3: mov rdx, r11
    rdx = v4512;

    // 0x1812269e6: xor rdx, rax
    rdx = v4572;

    // 0x1812269ed: mov rcx, rdx
    rcx = v4583;

    // 0x1812269f4: mov r8, rdx
    r8 = v4583;

    // 0x181226a26: mov rdi, r12
    rdi = v3922;

    // 0x181226a2b: mov r12, r14
    r12 = v3886;

    // 0x181226a3b: sub r10, rsi
    r10 = v4665;

    // 0x181226a45: imul r10, rdx
    r10 = v4667;

    // 0x181226a59: mov rdx, r11
    rdx = v4512;

    // 0x181226a5c: xor rdx, rax
    rdx = v4701;

    // 0x181226a63: mov rcx, rdx
    rcx = v4712;

    // 0x181226a6a: mov r8, rdx
    r8 = v4712;

    // 0x181226a9d: mov r8, r11
    r8 = v4512;

    // 0x181226aa0: xor r8, rax
    r8 = v4785;

    // 0x181226aa7: mov rcx, r8
    rcx = v4796;

    // 0x181226aae: mov rdi, r8
    rdi = v4796;

    // 0x181226acb: add r10, rsi
    r10 = v4688;

    // 0x181226ace: mov rax, rdi
    rax = v4856;

    // 0x181226ae5: add rcx, r10
    rcx = v4863;

    // 0x181226ae8: mov r11, rcx
    r11 = v4895;

    // 0x181226af5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2805;

    // 0x181226af9: mov r9, rdx
    r9 = v4907;

    // 0x181226afc: xor r9, rsi
    r9 = t13;

    // 0x181226aff: imul r9, rsi
    r9 = t14;

    // 0x181226b03: mov rcx, r9
    rcx = v4918;

    // 0x181226b06: shr rcx, 0x3c
    rcx = t15;

    // 0x181226b0a: mov rax, r9
    rax = v4918;

    // 0x181226b0d: shr rax, 0x20
    rax = t16;

    // 0x181226b11: shr rax, cl
    rax = t17;

    // 0x181226b1e: mov r10, rdx
    r10 = v4907;

    // 0x181226b21: xor r10, r8
    r10 = t18;

    // 0x181226b24: imul r10, r8
    r10 = t19;

    // 0x181226b28: mov rcx, r10
    rcx = v4958;

    // 0x181226b2b: shr rcx, 0x3c
    rcx = t20;

    // 0x181226b2f: mov rbx, r10
    rbx = v4958;

    // 0x181226b32: shr rbx, 0x20
    rbx = t21;

    // 0x181226b36: shr rbx, cl
    rbx = t22;

    // 0x181226b39: xor rax, r9
    rax = t23;

    // 0x181226b3c: imul rax, rsi
    rax = t24;

    // 0x181226b40: xor rbx, r10
    rbx = t25;

    // 0x181226b43: imul rbx, r8
    rbx = t26;

    // 0x181226b47: xor rbx, rax
    rbx = t27;

    // 0x181226b54: xor rsi, rbx
    rsi = t28;

    // 0x181226b61: mov r9, rdx
    r9 = v4907;

    // 0x181226b64: xor r9, r8
    r9 = t29;

    // 0x181226b67: imul r9, r8
    r9 = t30;

    // 0x181226b6b: mov rcx, r9
    rcx = v5036;

    // 0x181226b6e: shr rcx, 0x3c
    rcx = t31;

    // 0x181226b72: mov r10, r9
    r10 = v5036;

    // 0x181226b75: shr r10, 0x20
    r10 = t32;

    // 0x181226b79: shr r10, cl
    r10 = t33;

    // 0x181226b7c: xor r10, r9
    r10 = t34;

    // 0x181226b7f: imul r10, r8
    r10 = t35;

    // 0x181226b83: xor r10, rax
    r10 = t36;

    // 0x181226b90: xor r9, r10
    r9 = t37;

    // 0x181226b9d: mov r10, rdx
    r10 = v4907;

    // 0x181226ba0: xor r10, r8
    r10 = t38;

    // 0x181226ba3: imul r10, r8
    r10 = t39;

    // 0x181226ba7: mov rcx, r10
    rcx = v5103;

    // 0x181226baa: shr rcx, 0x3c
    rcx = t40;

    // 0x181226bae: mov rbx, r10
    rbx = v5103;

    // 0x181226bb1: shr rbx, 0x20
    rbx = t41;

    // 0x181226bb5: shr rbx, cl
    rbx = t42;

    // 0x181226bb8: or r9, rsi
    r9 = t43;

    // 0x181226bbb: xor rbx, r10
    rbx = t44;

    // 0x181226bbe: imul rbx, r8
    rbx = t45;

    // 0x181226bc2: xor rbx, rax
    rbx = t46;

    // 0x181226bcf: xor rcx, rbx
    rcx = t47;

    // 0x181226bd2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2869;

    // 0x181226bfe: mov r10, r8
    r10 = v5211;

    // 0x181226c08: or rcx, r9
    rcx = t48;

    // 0x181226c10: sete cl
    rcx = t49;

    // 0x181226c15: mov rsi, rcx
    rsi = v5239;

    // 0x181226c29: mov r9, rdx
    r9 = v4907;

    // 0x181226c2c: xor r9, r8
    r9 = t50;

    // 0x181226c2f: imul r9, r8
    r9 = t51;

    // 0x181226c33: mov rcx, r9
    rcx = v5270;

    // 0x181226c36: shr rcx, 0x3c
    rcx = t52;

    // 0x181226c3a: mov r14, r9
    r14 = v5270;

    // 0x181226c3d: shr r14, 0x20
    r14 = t53;

    // 0x181226c41: shr r14, cl
    r14 = t54;

    // 0x181226c44: xor r14, r9
    r14 = t55;

    // 0x181226c47: imul r14, r8
    r14 = t56;

    // 0x181226c4b: xor r14, rax
    r14 = t57;

    // 0x181226c4e: lea rcx, [r11 + r10]
    rcx = v4903;

    // 0x181226c56: mov rax, r14
    rax = v5310;

    // 0x181226c59: sub rax, rcx
    rax = t58;

    // 0x181226c66: add rcx, rax
    rcx = t59;

    // 0x181226c69: mov rdx, rcx
    rdx = v5342;

    // 0x181226c76: mov r13, qword ptr [rbp - 0x28]
    r13 = v3871;

    // 0x181226c7a: mov rax, r13
    rax = v5354;

    // 0x181226c7d: xor rax, r9
    rax = v5352;

    // 0x181226c84: mov rcx, rax
    rcx = v5365;

    // 0x181226c8b: mov r8, rax
    r8 = v5365;

    // 0x181226ca2: mov r11, r13
    r11 = v5354;

    // 0x181226ca5: xor r11, r10
    r11 = v5401;

    // 0x181226cac: mov rcx, r11
    rcx = v5412;

    // 0x181226cb3: mov rax, r11
    rax = v5412;

    // 0x181226cd5: mov r10, r13
    r10 = v5354;

    // 0x181226cd8: xor r10, r9
    r10 = v5463;

    // 0x181226cdf: mov rcx, r10
    rcx = v5474;

    // 0x181226ce6: mov r11, r10
    r11 = v5474;

    // 0x181226ced: shr r11, cl
    r11 = v5489;

    // 0x181226d21: mov r10, r13
    r10 = v5354;

    // 0x181226d24: xor r10, r9
    r10 = v5546;

    // 0x181226d2b: mov rcx, r10
    rcx = v5557;

    // 0x181226d32: mov r11, r10
    r11 = v5557;

    // 0x181226d5e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3144;

    // 0x181226d70: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3840;

    // 0x181226da3: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4827;

    // 0x181226dab: add rax, r15
    rax = v4180;

    // 0x181226dbf: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5198;

    // 0x181226dd1: sub r14, rax
    r14 = t60;

    // 0x181226dd4: sub r14, rdx
    r14 = v5768;

    // 0x181226de1: add rax, r14
    rax = t61;

    // 0x181226de8: mov rax, qword ptr [rbp - 0x38]
    rax = v2994;

    // 0x181226dec: sub rax, r10
    rax = t62;

    // 0x181226df9: lea r12, [rax + r11]
    r12 = t63;

    // 0x181226dfd: mov r9, qword ptr [rbp - 0x70]
    r9 = v4439;

    // 0x181226e05: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3238;

    // 0x181226e0c: mov rdi, r11
    rdi = v5815;

    // 0x181226e0f: sub rdi, r12
    rdi = v5835;

    // 0x181226e12: add rax, rdi
    rax = t64;

    // 0x181226e2e: mov r15, qword ptr [rbp - 0x48]
    r15 = v3046;

    // 0x181226e32: imul r14, r15
    r14 = t65;

    // 0x181226e36: sub r15, r10
    r15 = t66;

    // 0x181226e40: mov rax, rdx
    rax = v5827;

    // 0x181226e52: add rdi, r15
    rdi = t67;

    // 0x181226e55: add r15, r11
    r15 = t68;

    // 0x181226e58: mov r8, r9
    r8 = v5819;

    // 0x181226e5f: sub r11, r8
    r11 = v5815;

    // 0x181226e65: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4675;

    // 0x181226e69: imul rax, rcx
    rax = v5985;

    // 0x181226e71: add r8, rax
    r8 = v5995;

    // 0x181226e74: sub r15, r8
    r15 = t69;

    // 0x181226e77: mov r13, r15
    r13 = v6018;

    // 0x181226e85: sub r14, r10
    r14 = t70;

    // 0x181226e88: add r14, r11
    r14 = t71;

    // 0x181226e8b: sub r14, rax
    r14 = t72;

    // 0x181226e8e: sub r14, r13
    r14 = v6059;

    // 0x181226ea0: sub r15, rax
    r15 = v6018;

    // 0x181226ea3: mov r10, r15
    r10 = v6092;

    // 0x181226ea6: mov rax, qword ptr [rbp - 0xd8]
    rax = v5239;

    // 0x181226eb5: mov r10, qword ptr [rbp - 0x20]
    r10 = v5786;

    // 0x181226ecf: mov rbx, r9
    rbx = v5819;

    // 0x181226edc: add r10, r13
    r10 = v6144;

    // 0x181226edf: imul r10, rcx
    r10 = v6146;

    // 0x181226efb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4827;

    // 0x181226f0a: sub r13, r9
    r13 = v6158;

    // 0x181226f25: sub r13, r9
    r13 = v6195;

    // 0x181226f40: or rax, rsi
    rax = v5751;

    // 0x181226f43: or rax, rcx
    rax = v6178;

    // 0x181226f46: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2981;

    // 0x181226f4a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4120;

    // 0x181226f51: sub rdx, rsi
    rdx = v6275;

    // 0x181226f54: mov rcx, rbx
    rcx = v6142;

    // 0x181226f5b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5354;

    // 0x181226f5f: sub rbx, rsi
    rbx = v6293;

    // 0x181226f62: sub rbx, rcx
    rbx = v6295;

    // 0x181226f65: mov r9, qword ptr [rbp - 0x58]
    r9 = v4675;

    // 0x181226f6d: add rbx, rcx
    rbx = v6289;

    // 0x181226f74: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4422;

    // 0x181226f82: sub rdx, rbx
    rdx = v6279;

    // 0x181226f8d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5923;

    // 0x181226f91: imul rcx, r9
    rcx = v6368;

    // 0x181226f99: mov rbx, r9
    rbx = v6311;

    // 0x181226f9c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5845;

    // 0x181226fa0: sub rdx, rcx
    rdx = t73;

    // 0x181226fab: mov r9, rax
    r9 = v6268;

    // 0x181226fb2: or r9, rax
    r9 = v6414;

    // 0x181226fb5: mov rcx, r9
    rcx = v6416;

    // 0x181226fb8: or r9, rbx
    r9 = v6385;

    // 0x181226fc2: or r9, rsi
    r9 = v6432;

    // 0x181226fcd: sub r11, qword ptr [rbp - 0x98]
    r11 = v6454;

    // 0x181226fd4: sub r11, r14
    r11 = v6462;

    // 0x181226fd7: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5663;

    // 0x181226fde: or rcx, r14
    rcx = v6478;

    // 0x181226fe5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5942;

    // 0x181226fe9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6370;

    // 0x181226ff0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6397;

    // 0x181226ff4: sub rcx, rsi
    rcx = v6502;

    // 0x181226fff: sub rdi, rdx
    rdi = t74;

    // 0x181227002: sub rdi, rsi
    rdi = v6535;

    // 0x181227005: sub rdi, rcx
    rdi = v6543;

    // 0x18122700c: or r9, r14
    r9 = v6439;

    // 0x18122700f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6104;

    // 0x181227013: sub r11, rcx
    r11 = v6470;

    // 0x18122701a: sub r15, rcx
    r15 = v6092;

    // 0x18122701d: sub r15, r11
    r15 = v6584;

    // 0x181227024: or r14, rax
    r14 = v6414;

    // 0x18122702b: mov rax, qword ptr [rbp - 0x68]
    rax = v5317;

    // 0x181227032: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5613;

    // 0x181227039: sub rax, rdx
    rax = v6624;

    // 0x181227049: mov rax, qword ptr [rbp - 0xf0]
    rax = v4903;

    // 0x181227057: add rax, qword ptr [rbp - 0xf8]
    rax = v6654;

    // 0x18122705e: add rax, rdx
    rax = v6662;

    // 0x181227072: add rax, rcx
    rax = v6680;

    // 0x181227075: mov r14, rax
    r14 = v6692;

    // 0x181227078: mov rax, qword ptr [rbp - 0x128]
    rax = v2884;

    // 0x18122707f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3059;

    // 0x181227086: sub rax, rdx
    rax = t75;

    // 0x181227089: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4439;

    // 0x181227091: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4120;

    // 0x181227098: mov rbx, rsi
    rbx = v6720;

    // 0x18122709e: add rdx, rcx
    rdx = v6704;

    // 0x1812270a1: sub rbx, rcx
    rbx = v6724;

    // 0x1812270a4: sub rax, rcx
    rax = v6706;

    // 0x1812270a7: imul rbx, qword ptr [rbp - 0x58]
    rbx = v6740;

    // 0x1812270af: sub rax, rbx
    rax = t76;

    // 0x1812270b7: add rax, rdx
    rax = v6760;

    // 0x1812270ba: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2673;

    // 0x1812270c8: mov rcx, rsi
    rcx = v6720;

    // 0x1812270cb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6317;

    // 0x1812270cf: add rcx, rsi
    rcx = v6814;

    // 0x1812270d2: mov rax, qword ptr [rbp - 0x78]
    rax = v6353;

    // 0x1812270d6: add rcx, rax
    rcx = v6824;

    // 0x1812270d9: add rax, rsi
    rax = v6814;

    // 0x1812270e4: add rax, rcx
    rax = v6826;

    // 0x1812270fc: add r12, rax
    r12 = v6875;

    // 0x181227103: add r12, qword ptr [rbp - 0x38]
    r12 = v6397;

    // 0x181227107: add r12, qword ptr [rbp - 0x18]
    r12 = v6520;

    // 0x18122710b: add r12, rdi
    r12 = v6559;

    // 0x18122711f: imul rcx, r9
    rcx = v6934;

    // 0x181227149: imul rcx, r9
    rcx = v6965;

    // 0x18122715a: imul rdi, qword ptr [rbp - 0x140]
    rdi = v3020;

    // 0x181227173: imul rcx, r9
    rcx = v6996;

    // 0x181227184: imul rdi, qword ptr [rbp - 0x148]
    rdi = v3033;

    // 0x181227196: add r8, qword ptr [rbp - 0xb8]
    r8 = v6079;

    // 0x18122719d: add r8, qword ptr [rbp - 0x48]
    r8 = v6104;

    // 0x1812271a1: add r8, r11
    r8 = v6580;

    // 0x1812271a4: add r8, r15
    r8 = v6600;

    // 0x1812271ae: mov r12, rdx
    r12 = v6788;

    // 0x1812271bb: mov rax, qword ptr [rbp - 0x70]
    rax = v4439;

    // 0x1812271c3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3072;

    // 0x1812271d9: add rsi, rdi
    rsi = v7088;

    // 0x1812271dc: mov r8, qword ptr [rbp - 0x130]
    r8 = v3100;

    // 0x1812271e3: sub r8, rdi
    r8 = v7108;

    // 0x1812271f4: add r8, rdi
    r8 = v7120;

    // 0x1812271fc: add rsi, r8
    rsi = v7132;

    // 0x1812271ff: sub rdi, r8
    rdi = v7120;

    // 0x181227207: add rdi, rsi
    rdi = v7136;

    // 0x18122721b: imul rax, r9
    rax = v7175;

    // 0x18122723c: mov rax, qword ptr [rbp - 0x60]
    rax = v5722;

    // 0x181227247: add rax, qword ptr [rbp - 0xd0]
    rax = v7208;

    // 0x18122724e: mov rdx, rax
    rdx = v7216;

    // 0x18122725e: add rax, qword ptr [rbp - 0x20]
    rax = v7228;

    // 0x18122726a: add rcx, qword ptr [rbp - 0x158]
    rcx = v2968;

    // 0x181227271: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6246;

    // 0x181227278: sub r13, rdx
    r13 = v6228;

    // 0x181227290: add r10, qword ptr [rbp - 0xc8]
    r10 = v7287;

    // 0x181227297: add r10, qword ptr [rbp - 0xc0]
    r10 = v7295;

    // 0x18122729e: add r10, rdx
    r10 = v7303;

    // 0x1812272a1: add r10, rax
    r10 = v7311;

    // 0x1812272bb: pop rbp
    rbp = v2057;

    // 0x1803a4fef: mov rsp, r12
    rsp = v7078;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6780;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6854;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6915;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6950;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6981;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7012;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7059;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7156;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7191;

    // 0x1800dc87c: push rsi
    rsp = 0x7fff001feff0;

    // 0x1800dc87d: mov r9, rcx
    r9 = v7385;

    // 0x1800dc889: mov rax, rdx
    rax = v7387;

    // 0x1800dc898: mov r11, r8
    r11 = v7377;

    // 0x1800dc89b: imul r11, rax
    r11 = 0x0;

    // 0x1800dc89f: mov rsi, r11
    rsi = v7480;

    // 0x1800dc8a6: mov rcx, r11
    rcx = v7480;

    // 0x1800dc8b0: xor rsi, r11
    rsi = v7502;

    // 0x1800dc8b7: xor rsi, r8
    rsi = v7516;

    // 0x1800dc8d2: xor rcx, rax
    rcx = v7533;

    // 0x1800dc8d5: mov rax, rdx
    rax = v7387;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7463;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v7979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v7983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v8979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v8983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v9979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v9983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v10979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v10983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v11979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v11983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v12979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v12983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v13979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v13983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v14979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v14983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v15979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v15983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v16979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v16983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17304;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17308;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17329;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17333;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17354;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17358;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17379;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17383;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17404;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17408;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17429;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17433;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17454;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17458;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17479;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17483;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17504;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17508;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17529;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17533;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17554;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17558;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17579;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17583;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17604;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17608;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17629;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17633;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17654;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17658;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17679;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17683;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17704;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17708;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17729;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17733;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17754;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17758;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17779;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17783;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17804;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17808;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17829;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17833;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17854;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17858;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17879;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17883;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17904;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17908;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17929;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17933;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17954;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17958;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v17979;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v17983;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18004;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18008;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18029;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18033;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18054;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18058;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18079;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18083;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18104;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18108;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18129;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18133;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18154;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18158;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18179;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18183;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18204;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18208;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18229;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18233;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18254;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18258;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18279;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18283;

    // 0x1800dc8e6: cmovb r8, rcx
    r8 = v18304;

    // 0x1800dc8ea: mov r10, qword ptr [r10 + r8]
    r10 = 0x0;

    // 0x1800dc8dc: cmovae rax, r10
    rax = v18308;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t77;
    *(uint8_t*)0x7fff001fee4e = t78;
    *(uint8_t*)0x7fff001fee4d = t79;
    *(uint8_t*)0x7fff001fee4c = t80;
    *(uint8_t*)0x7fff001fee4b = t81;
    *(uint8_t*)0x7fff001fee4a = t82;
    *(uint8_t*)0x7fff001fee49 = t83;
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
    *(uint8_t*)0x7fff001fee7f = t84;
    *(uint8_t*)0x7fff001fee7e = t85;
    *(uint8_t*)0x7fff001fee7d = t86;
    *(uint8_t*)0x7fff001fee7c = t87;
    *(uint8_t*)0x7fff001fee7b = t88;
    *(uint8_t*)0x7fff001fee7a = t89;
    *(uint8_t*)0x7fff001fee79 = t90;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t91;
    *(uint8_t*)0x7fff001fee26 = t92;
    *(uint8_t*)0x7fff001fee25 = t93;
    *(uint8_t*)0x7fff001fee24 = t94;
    *(uint8_t*)0x7fff001fee23 = t95;
    *(uint8_t*)0x7fff001fee22 = t96;
    *(uint8_t*)0x7fff001fee21 = t97;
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
    *(uint8_t*)0x7fff001feebf = t98;
    *(uint8_t*)0x7fff001feebe = t99;
    *(uint8_t*)0x7fff001feebd = t100;
    *(uint8_t*)0x7fff001feebc = t101;
    *(uint8_t*)0x7fff001feebb = t102;
    *(uint8_t*)0x7fff001feeba = t103;
    *(uint8_t*)0x7fff001feeb9 = t104;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t105;
    *(uint8_t*)0x7fff001feec6 = t106;
    *(uint8_t*)0x7fff001feec5 = t107;
    *(uint8_t*)0x7fff001feec4 = t108;
    *(uint8_t*)0x7fff001feec3 = t109;
    *(uint8_t*)0x7fff001feec2 = t110;
    *(uint8_t*)0x7fff001feec1 = t111;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t112;
    *(uint8_t*)0x7fff001feee6 = t113;
    *(uint8_t*)0x7fff001feee5 = t114;
    *(uint8_t*)0x7fff001feee4 = t115;
    *(uint8_t*)0x7fff001feee3 = t116;
    *(uint8_t*)0x7fff001feee2 = t117;
    *(uint8_t*)0x7fff001feee1 = t118;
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
    *(uint8_t*)0x7fff001feeff = t119;
    *(uint8_t*)0x7fff001feefe = t120;
    *(uint8_t*)0x7fff001feefd = t121;
    *(uint8_t*)0x7fff001feefc = t122;
    *(uint8_t*)0x7fff001feefb = t123;
    *(uint8_t*)0x7fff001feefa = t124;
    *(uint8_t*)0x7fff001feef9 = t125;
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
    *(uint8_t*)0x7fff001fef0f = t126;
    *(uint8_t*)0x7fff001fef0e = t127;
    *(uint8_t*)0x7fff001fef0d = t128;
    *(uint8_t*)0x7fff001fef0c = t129;
    *(uint8_t*)0x7fff001fef0b = t130;
    *(uint8_t*)0x7fff001fef0a = t131;
    *(uint8_t*)0x7fff001fef09 = t132;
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
    *(uint8_t*)0x7fff001fef37 = t133;
    *(uint8_t*)0x7fff001fef36 = t134;
    *(uint8_t*)0x7fff001fef35 = t135;
    *(uint8_t*)0x7fff001fef34 = t136;
    *(uint8_t*)0x7fff001fef33 = t137;
    *(uint8_t*)0x7fff001fef32 = t138;
    *(uint8_t*)0x7fff001fef31 = t139;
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
    *(uint8_t*)0x7fff001fef67 = t140;
    *(uint8_t*)0x7fff001fef66 = t141;
    *(uint8_t*)0x7fff001fef65 = t142;
    *(uint8_t*)0x7fff001fef64 = t143;
    *(uint8_t*)0x7fff001fef63 = t144;
    *(uint8_t*)0x7fff001fef62 = t145;
    *(uint8_t*)0x7fff001fef61 = t146;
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
    *(uint8_t*)0x7fff001fef7f = t147;
    *(uint8_t*)0x7fff001fef7e = t148;
    *(uint8_t*)0x7fff001fef7d = t149;
    *(uint8_t*)0x7fff001fef7c = t150;
    *(uint8_t*)0x7fff001fef7b = t151;
    *(uint8_t*)0x7fff001fef7a = t152;
    *(uint8_t*)0x7fff001fef79 = t153;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t154;
    *(uint8_t*)0x7fff001fefbe = t155;
    *(uint8_t*)0x7fff001fefbd = t156;
    *(uint8_t*)0x7fff001fefbc = t157;
    *(uint8_t*)0x7fff001fefbb = t158;
    *(uint8_t*)0x7fff001fefba = t159;
    *(uint8_t*)0x7fff001fefb9 = t160;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d0956: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e8733a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e8734b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181226400: push rbp
    *(uint8_t*)0x7fff001fee37 = t154;
    *(uint8_t*)0x7fff001fee36 = t155;
    *(uint8_t*)0x7fff001fee35 = t156;
    *(uint8_t*)0x7fff001fee34 = t157;
    *(uint8_t*)0x7fff001fee33 = t158;
    *(uint8_t*)0x7fff001fee32 = t159;
    *(uint8_t*)0x7fff001fee31 = t160;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18122640f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x9c;
    *(uint8_t*)0x7fff001feda6 = 0x91;
    *(uint8_t*)0x7fff001feda5 = 0xbc;
    *(uint8_t*)0x7fff001feda4 = 0x8;
    *(uint8_t*)0x7fff001feda3 = 0x8f;
    *(uint8_t*)0x7fff001feda2 = 0x95;
    *(uint8_t*)0x7fff001feda1 = 0xa8;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x181226464: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe542720bec02157a;

    // 0x18122646d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x181226476: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t161;
    *(uint8_t*)0x7fff001fed0e = t162;
    *(uint8_t*)0x7fff001fed0d = t163;
    *(uint8_t*)0x7fff001fed0c = t164;
    *(uint8_t*)0x7fff001fed0b = t165;
    *(uint8_t*)0x7fff001fed0a = t166;
    *(uint8_t*)0x7fff001fed09 = t167;
    *(uint64_t*)0x7fff001fed08 = v2884;

    // 0x181226489: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4510f2746f482362;

    // 0x18122648f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2914;

    // 0x18122649d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4510f2746f482361;

    // 0x1812264b8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v2968;

    // 0x1812264c4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t168;
    *(uint8_t*)0x7fff001fedbe = t169;
    *(uint8_t*)0x7fff001fedbd = t170;
    *(uint8_t*)0x7fff001fedbc = t171;
    *(uint8_t*)0x7fff001fedbb = t172;
    *(uint8_t*)0x7fff001fedba = t173;
    *(uint8_t*)0x7fff001fedb9 = t174;
    *(uint64_t*)0x7fff001fedb8 = v2981;

    // 0x1812264d0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t175;
    *(uint8_t*)0x7fff001fedfe = t176;
    *(uint8_t*)0x7fff001fedfd = t177;
    *(uint8_t*)0x7fff001fedfc = t178;
    *(uint8_t*)0x7fff001fedfb = t179;
    *(uint8_t*)0x7fff001fedfa = t180;
    *(uint8_t*)0x7fff001fedf9 = t181;
    *(uint64_t*)0x7fff001fedf8 = v2994;

    // 0x1812264dc: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3007;

    // 0x1812264eb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t182;
    *(uint8_t*)0x7fff001fecf6 = t183;
    *(uint8_t*)0x7fff001fecf5 = t184;
    *(uint8_t*)0x7fff001fecf4 = t185;
    *(uint8_t*)0x7fff001fecf3 = t186;
    *(uint8_t*)0x7fff001fecf2 = t187;
    *(uint8_t*)0x7fff001fecf1 = t188;
    *(uint64_t*)0x7fff001fecf0 = v3020;

    // 0x1812264fa: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t189;
    *(uint8_t*)0x7fff001fecee = t190;
    *(uint8_t*)0x7fff001feced = t191;
    *(uint8_t*)0x7fff001fecec = t192;
    *(uint8_t*)0x7fff001feceb = t193;
    *(uint8_t*)0x7fff001fecea = t194;
    *(uint8_t*)0x7fff001fece9 = t195;
    *(uint64_t*)0x7fff001fece8 = v3033;

    // 0x181226509: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t196;
    *(uint8_t*)0x7fff001fedee = t197;
    *(uint8_t*)0x7fff001feded = t198;
    *(uint8_t*)0x7fff001fedec = t199;
    *(uint8_t*)0x7fff001fedeb = t200;
    *(uint8_t*)0x7fff001fedea = t201;
    *(uint8_t*)0x7fff001fede9 = t202;
    *(uint64_t*)0x7fff001fede8 = v3046;

    // 0x181226515: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3059;

    // 0x181226524: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3072;

    // 0x181226530: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3085;

    // 0x18122654b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3100;

    // 0x181226562: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x95d4f6149d384808;

    // 0x181226568: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3144;

    // 0x18122657c: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x181226586: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1812265b5: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t203;
    *(uint8_t*)0x7fff001fedce = t204;
    *(uint8_t*)0x7fff001fedcd = t205;
    *(uint8_t*)0x7fff001fedcc = t206;
    *(uint8_t*)0x7fff001fedcb = t207;
    *(uint8_t*)0x7fff001fedca = t208;
    *(uint8_t*)0x7fff001fedc9 = t209;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1812265ca: cmp r10, r9
    *(bytes<0>*)<sym> = t210;

    // 0x1812265cd: adc edi, 0
    *(bytes<0>*)<sym> = t211;

    // 0x181226613: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x18122670c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3238;

    // 0x181226714: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18122671c: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181226770: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3840;

    // 0x181226787: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3871;

    // 0x1812268c0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4220;

    // 0x1812268d4: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4120;

    // 0x18122690f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4318;

    // 0x181226959: cmp r9, rax
    *(bytes<0>*)<sym> = 0x77b128d3753041a6;

    // 0x18122695f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4422;

    // 0x181226973: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4439;

    // 0x181226a41: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4675;

    // 0x181226a8d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4529280373f44c77;

    // 0x181226abd: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4827;

    // 0x181226be5: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x9c;
    *(uint8_t*)0x7fff001fed46 = 0x10;
    *(uint8_t*)0x7fff001fed45 = 0xae;
    *(uint8_t*)0x7fff001fed44 = 0xc6;
    *(uint8_t*)0x7fff001fed43 = 0xb4;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0xf4;
    *(uint64_t*)0x7fff001fed40 = v4903;

    // 0x181226bf3: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5198;

    // 0x181226c01: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5211;

    // 0x181226c18: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5239;

    // 0x181226c52: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x9c;
    *(uint8_t*)0x7fff001fedce = 0x10;
    *(uint8_t*)0x7fff001fedcd = 0xae;
    *(uint8_t*)0x7fff001fedcc = 0xc6;
    *(uint8_t*)0x7fff001fedcb = 0xb4;
    *(uint8_t*)0x7fff001fedca = 0x1b;
    *(uint8_t*)0x7fff001fedc9 = 0xf4;
    *(uint64_t*)0x7fff001fedc8 = v5317;

    // 0x181226d57: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5613;

    // 0x181226d67: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181226d7b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5663;

    // 0x181226dae: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x60;
    *(uint8_t*)0x7fff001fedd6 = 0xfb;
    *(uint8_t*)0x7fff001fedd5 = 0x94;
    *(uint8_t*)0x7fff001fedd4 = 0xf;
    *(uint8_t*)0x7fff001fedd3 = 0x57;
    *(uint8_t*)0x7fff001fedd2 = 0xdf;
    *(uint8_t*)0x7fff001fedd1 = 0x98;
    *(uint64_t*)0x7fff001fedd0 = v5722;

    // 0x181226dca: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5753;

    // 0x181226de4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t212;
    *(uint8_t*)0x7fff001fee16 = t213;
    *(uint8_t*)0x7fff001fee15 = t214;
    *(uint8_t*)0x7fff001fee14 = t215;
    *(uint8_t*)0x7fff001fee13 = t216;
    *(uint8_t*)0x7fff001fee12 = t217;
    *(uint8_t*)0x7fff001fee11 = t218;
    *(uint64_t*)0x7fff001fee10 = v5786;

    // 0x181226e15: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t219;
    *(uint8_t*)0x7fff001fedfe = t220;
    *(uint8_t*)0x7fff001fedfd = t221;
    *(uint8_t*)0x7fff001fedfc = t222;
    *(uint8_t*)0x7fff001fedfb = t223;
    *(uint8_t*)0x7fff001fedfa = t224;
    *(uint8_t*)0x7fff001fedf9 = t225;
    *(uint64_t*)0x7fff001fedf8 = v5845;

    // 0x181226e19: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v5354;

    // 0x181226e20: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5875;

    // 0x181226e39: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x3f;
    *(uint8_t*)0x7fff001fed96 = 0x78;
    *(uint8_t*)0x7fff001fed95 = 0xa;
    *(uint8_t*)0x7fff001fed94 = 0xd9;
    *(uint8_t*)0x7fff001fed93 = 0xac;
    *(uint8_t*)0x7fff001fed92 = 0x8e;
    *(uint8_t*)0x7fff001fed91 = 0x3e;
    *(uint64_t*)0x7fff001fed90 = v5690;

    // 0x181226e46: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5923;

    // 0x181226e4e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5942;

    // 0x181226e6d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5995;

    // 0x181226e7e: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6028;

    // 0x181226e99: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6079;

    // 0x181226eb1: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6104;

    // 0x181226ebd: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6121;

    // 0x181226f03: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6180;

    // 0x181226f1e: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6213;

    // 0x181226f39: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6246;

    // 0x181226f70: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6317;

    // 0x181226f89: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6353;

    // 0x181226f95: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x35;
    *(uint8_t*)0x7fff001fee26 = 0x38;
    *(uint8_t*)0x7fff001fee25 = 0x15;
    *(uint8_t*)0x7fff001fee24 = 0xc6;
    *(uint8_t*)0x7fff001fee23 = 0xae;
    *(uint8_t*)0x7fff001fee22 = 0x9e;
    *(uint8_t*)0x7fff001fee21 = 0x1c;
    *(uint64_t*)0x7fff001fee20 = v6370;

    // 0x181226fa7: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6397;

    // 0x181226fe1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6480;

    // 0x181226ffb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6520;

    // 0x181227027: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6604;

    // 0x1812270c1: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = 0x6b;
    *(uint8_t*)0x7fff001fee46 = 0x57;
    *(uint8_t*)0x7fff001fee45 = 0x47;
    *(uint8_t*)0x7fff001fee44 = 0xc9;
    *(uint8_t*)0x7fff001fee43 = 0x91;
    *(uint8_t*)0x7fff001fee42 = 0xbb;
    *(uint8_t*)0x7fff001fee41 = 0xc0;
    *(uint64_t*)0x7fff001fee40 = v6700;

    // 0x1812270c4: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6780;

    // 0x1812270e7: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6854;

    // 0x18122710e: mov qword ptr [rdx + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6915;

    // 0x181227138: mov qword ptr [rdx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6950;

    // 0x181227162: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t226;
    *(uint8_t*)0x7fff001feee6 = t227;
    *(uint8_t*)0x7fff001feee5 = t228;
    *(uint8_t*)0x7fff001feee4 = t229;
    *(uint8_t*)0x7fff001feee3 = t230;
    *(uint8_t*)0x7fff001feee2 = t231;
    *(uint8_t*)0x7fff001feee1 = t232;
    *(uint64_t*)0x7fff001feee0 = v6981;

    // 0x18122718c: mov qword ptr [rdx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t233;
    *(uint8_t*)0x7fff001fef0e = t234;
    *(uint8_t*)0x7fff001fef0d = t235;
    *(uint8_t*)0x7fff001fef0c = t236;
    *(uint8_t*)0x7fff001fef0b = t237;
    *(uint8_t*)0x7fff001fef0a = t238;
    *(uint8_t*)0x7fff001fef09 = t239;
    *(uint64_t*)0x7fff001fef08 = v7012;

    // 0x1812271a7: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7059;

    // 0x18122720a: mov qword ptr [rdx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7156;

    // 0x181227234: mov qword ptr [r12 + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7191;

    // 0x181227262: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0xfe;
    *(uint8_t*)0x7fff001fefdd = 0x21;
    *(uint8_t*)0x7fff001fefdc = 0x66;
    *(uint8_t*)0x7fff001fefdb = 0xfd;
    *(uint8_t*)0x7fff001fefda = 0xe3;
    *(uint8_t*)0x7fff001fefd9 = 0x2d;
    *(uint64_t*)0x7fff001fefd8 = v7236;

    // 0x1803a4ff2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x1803a4ff7;

    // 0x1803a4fff: call 0x1800dc87c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1803a5004;

    // 0x1800dc87c: push rsi
    *(uint8_t*)0x7fff001feff7 = t240;
    *(uint8_t*)0x7fff001feff6 = t241;
    *(uint8_t*)0x7fff001feff5 = t242;
    *(uint8_t*)0x7fff001feff4 = t243;
    *(uint8_t*)0x7fff001feff3 = t244;
    *(uint8_t*)0x7fff001feff2 = t245;
    *(uint8_t*)0x7fff001feff1 = t246;
    *(uint64_t*)0x7fff001feff0 = v7413;

    // 0x1800dc884: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8ee: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800dc8d8: cmp qword ptr [r10 + 0x20], r9
    *(bytes<0>*)<sym> = 0x0;
```
