# Devirtualized pseudocode — chain driver_140442ea3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140442ea3` |
| seed | `0x8210dea526b1801a` |
| insns_emulated | `4000` |
| expected_insns | `6408` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141b93b20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3592 |
| raw mem_writes | 2570 |
| stmts after lifting | 6162 |
| constant-only writes before fold | 4786 |
| constant-only writes after fold  | 4786 |
| byte-stores coalesced | 260 |
| stmts killed by DCE | 3191 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xffff8000ffe00f80
   rcx = 0x0
   rdx = 0xffff8000ffe00f80
   r12 = 0xa25aaf07dd7e15df
   r13 = 0x2b7d83
   rsp = 0x7fff001fe980
   rip = 0x141b93b24
```

## CSE common sub-expressions

```
    t1 = (v2879 - v2831)
    t2 = (v2891 - v2837)
    t3 = (v2901 + v2893)
    t4 = (v2837 + v2831)
    t5 = (v2940 + v2831)
    t6 = (v2942 + v2933)
    t7 = (v3183 + v2883)
    t8 = (v2883 - v3221)
    t9 = (v3236 + v3228)
   t10 = (v3221 + v2831)
   t11 = (v3155 + v3616)
   t12 = (v4304 - v4306)
   t13 = (v4335 + v4308)
   t14 = (v4350 + v4342)
   t15 = (v16089 * v16115)
   t16 = (v16139 - v16159)
   t17 = (v16141 - v16159)
   t18 = (v16378 - v16137)
   t19 = (v16390 + v16380)
   t20 = (v16392 + v16380)
   t21 = (v16396 - v16466)
   t22 = (v16404 - v16466)
   t23 = (v16496 - v16481)
   t24 = (v16466 + v16137)
   t25 = (v16512 + v16481)
   t26 = (v16528 + v16520)
   t27 = (v16565 * v16563)
   t28 = (v16569 - v2933)
   t29 = (v16581 + v16573)
   t30 = (v16658 & v16654)
   t31 = (v16646 + v16567)
   t32 = (v16667 & v16654)
   t33 = (v16656 >> 0x24)
   t34 = zext<?>(v16758)
   t35 = (v16759 << 0x24)
   t36 = (v17055 | v16669)
   t37 = (v17069 * v17062)
   t38 = (v3183 - v16567)
   t39 = (v17076 + v17080)
   t40 = (v17080 + v2997)
   t41 = (v17082 - v16600)
   t42 = (v17090 - v16600)
   t43 = (v16600 + v2982)
   t44 = (v17106 - v17122)
   t45 = (v17114 + v17122)
   t46 = (v17194 - v17187)
   t47 = (v17204 + v17196)
   t48 = (v17220 + v17214)
   t49 = (v23277 + v23275)
   t50 = (v23285 * v23275)
   t51 = extract<63:56>(v2048)
   t52 = extract<55:48>(v2048)
   t53 = extract<47:40>(v2048)
   t54 = extract<39:32>(v2048)
   t55 = extract<31:24>(v2048)
   t56 = extract<23:16>(v2048)
   t57 = extract<15:8>(v2048)
   t58 = extract<63:56>(v2050)
   t59 = extract<55:48>(v2050)
   t60 = extract<47:40>(v2050)
   t61 = extract<39:32>(v2050)
   t62 = extract<31:24>(v2050)
   t63 = extract<23:16>(v2050)
   t64 = extract<15:8>(v2050)
   t65 = extract<63:56>(v2054)
   t66 = extract<55:48>(v2054)
   t67 = extract<47:40>(v2054)
   t68 = extract<39:32>(v2054)
   t69 = extract<31:24>(v2054)
   t70 = extract<23:16>(v2054)
   t71 = extract<15:8>(v2054)
   t72 = extract<63:56>(v2058)
   t73 = extract<55:48>(v2058)
   t74 = extract<47:40>(v2058)
   t75 = extract<39:32>(v2058)
   t76 = extract<31:24>(v2058)
   t77 = extract<23:16>(v2058)
   t78 = extract<15:8>(v2058)
   t79 = extract<63:56>(v2056)
   t80 = extract<55:48>(v2056)
   t81 = extract<47:40>(v2056)
   t82 = extract<39:32>(v2056)
   t83 = extract<31:24>(v2056)
   t84 = extract<23:16>(v2056)
   t85 = extract<15:8>(v2056)
   t86 = extract<63:56>(v2051)
   t87 = extract<55:48>(v2051)
   t88 = extract<47:40>(v2051)
   t89 = extract<39:32>(v2051)
   t90 = extract<31:24>(v2051)
   t91 = extract<23:16>(v2051)
   t92 = extract<15:8>(v2051)
   t93 = extract<63:56>(v2053)
   t94 = extract<55:48>(v2053)
   t95 = extract<47:40>(v2053)
   t96 = extract<39:32>(v2053)
   t97 = extract<31:24>(v2053)
   t98 = extract<23:16>(v2053)
   t99 = extract<15:8>(v2053)
  t100 = extract<63:56>(v2055)
  t101 = extract<55:48>(v2055)
  t102 = extract<47:40>(v2055)
  t103 = extract<39:32>(v2055)
  t104 = extract<31:24>(v2055)
  t105 = extract<23:16>(v2055)
  t106 = extract<15:8>(v2055)
  t107 = extract<63:56>(v2057)
  t108 = extract<55:48>(v2057)
  t109 = extract<47:40>(v2057)
  t110 = extract<39:32>(v2057)
  t111 = extract<31:24>(v2057)
  t112 = extract<23:16>(v2057)
  t113 = extract<15:8>(v2057)
  t114 = extract<63:56>(v2403)
  t115 = extract<55:48>(v2403)
  t116 = extract<47:40>(v2403)
  t117 = extract<39:32>(v2403)
  t118 = extract<31:24>(v2403)
  t119 = extract<23:16>(v2403)
  t120 = extract<15:8>(v2403)
  t121 = extract<63:56>(v2059)
  t122 = extract<55:48>(v2059)
  t123 = extract<47:40>(v2059)
  t124 = extract<39:32>(v2059)
  t125 = extract<31:24>(v2059)
  t126 = extract<23:16>(v2059)
  t127 = extract<15:8>(v2059)
  t128 = extract<63:56>(v2049)
  t129 = extract<55:48>(v2049)
  t130 = extract<47:40>(v2049)
  t131 = extract<39:32>(v2049)
  t132 = extract<31:24>(v2049)
  t133 = extract<23:16>(v2049)
  t134 = extract<15:8>(v2049)
  t135 = extract<63:56>(v2805)
  t136 = extract<55:48>(v2805)
  t137 = extract<47:40>(v2805)
  t138 = extract<39:32>(v2805)
  t139 = extract<31:24>(v2805)
  t140 = extract<23:16>(v2805)
  t141 = extract<15:8>(v2805)
  t142 = extract<63:56>(v2818)
  t143 = extract<55:48>(v2818)
  t144 = extract<47:40>(v2818)
  t145 = extract<39:32>(v2818)
  t146 = extract<31:24>(v2818)
  t147 = extract<23:16>(v2818)
  t148 = extract<15:8>(v2818)
  t149 = extract<63:56>(v2831)
  t150 = extract<55:48>(v2831)
  t151 = extract<47:40>(v2831)
  t152 = extract<39:32>(v2831)
  t153 = extract<31:24>(v2831)
  t154 = extract<23:16>(v2831)
  t155 = extract<15:8>(v2831)
  t156 = extract<63:56>(v2997)
  t157 = extract<55:48>(v2997)
  t158 = extract<47:40>(v2997)
  t159 = extract<39:32>(v2997)
  t160 = extract<31:24>(v2997)
  t161 = extract<23:16>(v2997)
  t162 = extract<15:8>(v2997)
  t163 = extract<63:56>(v3025)
  t164 = extract<55:48>(v3025)
  t165 = extract<47:40>(v3025)
  t166 = extract<39:32>(v3025)
  t167 = extract<31:24>(v3025)
  t168 = extract<23:16>(v3025)
  t169 = extract<15:8>(v3025)
  t170 = extract<63:56>(v3051)
  t171 = extract<55:48>(v3051)
  t172 = extract<47:40>(v3051)
  t173 = extract<39:32>(v3051)
  t174 = extract<31:24>(v3051)
  t175 = extract<23:16>(v3051)
  t176 = extract<15:8>(v3051)
  t177 = extract<63:56>(v3064)
  t178 = extract<55:48>(v3064)
  t179 = extract<47:40>(v3064)
  t180 = extract<39:32>(v3064)
  t181 = extract<31:24>(v3064)
  t182 = extract<23:16>(v3064)
  t183 = extract<15:8>(v3064)
  t184 = extract<63:56>(v3077)
  t185 = extract<55:48>(v3077)
  t186 = extract<47:40>(v3077)
  t187 = extract<39:32>(v3077)
  t188 = extract<31:24>(v3077)
  t189 = extract<23:16>(v3077)
  t190 = extract<15:8>(v3077)
  t191 = extract<63:56>(v3090)
  t192 = extract<55:48>(v3090)
  t193 = extract<47:40>(v3090)
  t194 = extract<39:32>(v3090)
  t195 = extract<31:24>(v3090)
  t196 = extract<23:16>(v3090)
  t197 = extract<15:8>(v3090)
  t198 = extract<63:56>(v2982)
  t199 = extract<55:48>(v2982)
  t200 = extract<47:40>(v2982)
  t201 = extract<39:32>(v2982)
  t202 = extract<31:24>(v2982)
  t203 = extract<23:16>(v2982)
  t204 = extract<15:8>(v2982)
  t205 = extract<63:56>(v3635)
  t206 = extract<55:48>(v3635)
  t207 = extract<47:40>(v3635)
  t208 = extract<39:32>(v3635)
  t209 = extract<31:24>(v3635)
  t210 = extract<23:16>(v3635)
  t211 = extract<15:8>(v3635)
  t212 = extract<63:56>(v16233)
  t213 = extract<55:48>(v16233)
  t214 = extract<47:40>(v16233)
  t215 = extract<39:32>(v16233)
  t216 = extract<31:24>(v16233)
  t217 = extract<23:16>(v16233)
  t218 = extract<15:8>(v16233)
  t219 = extract<63:56>(v16544)
  t220 = extract<55:48>(v16544)
  t221 = extract<47:40>(v16544)
  t222 = extract<39:32>(v16544)
  t223 = extract<31:24>(v16544)
  t224 = extract<23:16>(v16544)
  t225 = extract<15:8>(v16544)
  t226 = extract<63:56>(v16700)
  t227 = extract<55:48>(v16700)
  t228 = extract<47:40>(v16700)
  t229 = extract<39:32>(v16700)
  t230 = extract<31:24>(v16700)
  t231 = extract<23:16>(v16700)
  t232 = extract<15:8>(v16700)
  t233 = extract<63:56>((v3183 - v16567))
  t234 = extract<55:48>((v3183 - v16567))
  t235 = extract<47:40>((v3183 - v16567))
  t236 = extract<39:32>((v3183 - v16567))
  t237 = extract<31:24>((v3183 - v16567))
  t238 = extract<23:16>((v3183 - v16567))
  t239 = extract<15:8>((v3183 - v16567))
  t240 = (v16669 - v16660)
  t241 = (extract<31:0>(v16736) + zext<?>(v16752))
  t242 = extract<63:56>(v17166)
  t243 = extract<55:48>(v17166)
  t244 = extract<47:40>(v17166)
  t245 = extract<39:32>(v17166)
  t246 = extract<31:24>(v17166)
  t247 = extract<23:16>(v17166)
  t248 = extract<15:8>(v17166)
  t249 = extract<63:56>(v17228)
  t250 = extract<55:48>(v17228)
  t251 = extract<47:40>(v17228)
  t252 = extract<39:32>(v17228)
  t253 = extract<31:24>(v17228)
  t254 = extract<23:16>(v17228)
  t255 = extract<15:8>(v17228)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142677607: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b8fc50: mov rbp, rsp
    rbp = v2770;

    // 0x141b8fc53: sub rsp, 0x4b0
    rsp = 0x7fff001fe980;

    // 0x141b8fc5a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b8fc65: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b8fc71: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b8fc7d: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x141b8fc85: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141b8fcc6: mov rcx, rax
    rcx = v2877;

    // 0x141b8fcc9: mov r14, rax
    r14 = v2877;

    // 0x141b8fccc: sub rcx, r10
    rcx = t1;

    // 0x141b8fccf: mov rsi, rcx
    rsi = v2883;

    // 0x141b8fcd2: sub rsi, rdx
    rsi = t2;

    // 0x141b8fcdf: add rdi, rsi
    rdi = t3;

    // 0x141b8fce6: add rdx, r10
    rdx = t4;

    // 0x141b8fce9: add rdx, rdi
    rdx = v2915;

    // 0x141b8fd03: add rax, r10
    rax = t5;

    // 0x141b8fd0d: add rax, rsi
    rax = t6;

    // 0x141b8fd10: mov r9, rsi
    r9 = v2933;

    // 0x141b8fd1a: mov r8, rax
    r8 = v2961;

    // 0x141b8fd29: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141b8fd35: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141b8fd3d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141b8fd4c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141b8fd5b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b8fd6a: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141b8fd79: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141b8fd88: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141b8fd97: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141b8fde2: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x141b8fe13: lea rdx, [rax + rcx]
    rdx = t7;

    // 0x141b8fe2c: sub rcx, rdx
    rcx = t8;

    // 0x141b8fe39: add rsi, rcx
    rsi = t9;

    // 0x141b8fe40: add rdx, r10
    rdx = t10;

    // 0x141b8fe43: add rdx, rsi
    rdx = v3250;

    // 0x141b8fe61: mov rsi, r14
    rsi = v2881;

    // 0x141b8fe67: mov rdx, rsi
    rdx = v3290;

    // 0x141b8fe81: add rcx, rdi
    rcx = v3322;

    // 0x141b8fe9c: mov r8, r14
    r8 = v3340;

    // 0x141b8fe9f: xor r8, rdi
    r8 = v3342;

    // 0x141b8fea6: mov rcx, r8
    rcx = v3353;

    // 0x141b8fead: mov rdx, r8
    rdx = v3353;

    // 0x141b8feb4: shr rdx, cl
    rdx = v3368;

    // 0x141b8fec1: mov r10, r14
    r10 = v3340;

    // 0x141b8fec4: xor r10, r9
    r10 = v3382;

    // 0x141b8fecb: mov rcx, r10
    rcx = v3393;

    // 0x141b8fed2: mov rax, r10
    rax = v3393;

    // 0x141b8fefa: mov r9, rcx
    r9 = v3453;

    // 0x141b8ff0e: mov rdi, r14
    rdi = v3340;

    // 0x141b8ff15: xor rdi, rdx
    rdi = v3473;

    // 0x141b8ff1c: mov rcx, rdi
    rcx = v3495;

    // 0x141b8ff23: mov r8, rdi
    r8 = v3495;

    // 0x141b8ff2a: shr r8, cl
    r8 = v3510;

    // 0x141b8ff4b: mov r10, rcx
    r10 = v3555;

    // 0x141b8ff84: add r11, rdx
    r11 = t11;

    // 0x141b8ffb8: mov rcx, r10
    rcx = v3562;

    // 0x141b8ffbb: or rcx, r9
    rcx = v3460;

    // 0x141b8ffcb: xor r14, r9
    r14 = v3712;

    // 0x141b8ffd2: mov rcx, r14
    rcx = v3721;

    // 0x141b8ffd9: mov r11, r14
    r11 = v3721;

    // 0x141b90016: imul rcx, rax
    rcx = v3810;

    // 0x141b90031: add rdi, r8
    rdi = v3851;

    // 0x141b9004c: mov r8, rax
    r8 = v3873;

    // 0x141b9004f: xor r8, rdi
    r8 = v3875;

    // 0x141b90056: mov rcx, r8
    rcx = v3886;

    // 0x141b9005d: mov rdx, r8
    rdx = v3886;

    // 0x141b90078: mov r8, rax
    r8 = v3873;

    // 0x141b9007b: xor r8, rdi
    r8 = v3926;

    // 0x141b90082: mov rcx, r8
    rcx = v3937;

    // 0x141b90089: mov r10, r8
    r10 = v3937;

    // 0x141b900b4: mov r8, rax
    r8 = v3873;

    // 0x141b900be: xor r8, rdi
    r8 = v3993;

    // 0x141b900c5: mov rcx, r8
    rcx = v4015;

    // 0x141b900cc: mov r10, r8
    r10 = v4015;

    // 0x141b900fe: mov r14, qword ptr [rbp - 0x50]
    r14 = v2833;

    // 0x141b90114: or rcx, r9
    rcx = v3986;

    // 0x141b9012b: mov r10, rax
    r10 = v3873;

    // 0x141b9012e: xor r10, r9
    r10 = v4130;

    // 0x141b90135: mov rcx, r10
    rcx = v4141;

    // 0x141b9013c: mov r11, r10
    r11 = v4141;

    // 0x141b90175: mov r11, qword ptr [rbp - 0x18]
    r11 = v3665;

    // 0x141b90180: or rax, qword ptr [rbp - 0xb8]
    rax = v4212;

    // 0x141b9018e: imul rcx, rax
    rcx = v4232;

    // 0x141b9019f: add rdi, r8
    rdi = v4280;

    // 0x141b901b0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2997;

    // 0x141b901be: sub rcx, rdx
    rcx = t12;

    // 0x141b901c1: mov rax, r13
    rax = v2875;

    // 0x141b901d9: add rsi, rcx
    rsi = t13;

    // 0x141b901e6: add r8, rsi
    r8 = t14;

    // 0x141b901e9: mov rcx, qword ptr [rbp - 0x258]
    rcx = v3012;

    // 0x141b90241: mov rsi, r14
    rsi = v4084;

    // 0x141b90244: mov rcx, r11
    rcx = v4230;

    // 0x141b90261: mov rbx, rdi
    rbx = v4302;

    // 0x141b90264: xor rbx, r11
    rbx = v4466;

    // 0x141b9026b: mov rcx, rbx
    rcx = v4477;

    // 0x141b90272: mov rdx, rbx
    rdx = v4477;

    // 0x141b90286: mov r15, rdi
    r15 = v4302;

    // 0x141b90289: xor r15, r14
    r15 = v4506;

    // 0x141b90290: mov rcx, r15
    rcx = v4517;

    // 0x141b9029e: mov r12, r15
    r12 = v4517;

    // 0x141b902fa: mov r14, rdi
    r14 = v4302;

    // 0x141b902fd: xor r14, rbx
    r14 = v4649;

    // 0x141b90304: mov rcx, r14
    rcx = v4671;

    // 0x141b9030b: mov r15, r14
    r15 = v4671;

    // 0x141b9033e: or rcx, r11
    rcx = v4629;

    // 0x141b9034e: xor rdi, r11
    rdi = v4774;

    // 0x141b90355: mov rcx, rdi
    rcx = v4783;

    // 0x141b9035c: mov r15, rdi
    r15 = v4783;

    // 0x141b90386: mov rcx, qword ptr [rbp - 8]
    rcx = v4318;

    // 0x141b9038a: movdqu xmm0, xmmword ptr [rcx + r14]
    zmm0 = 0x0;

    // 0x141b903b8: mov rax, qword ptr [rbp - 0x240]
    rax = v4242;

    // 0x141b903c2: imul rax, r10
    rax = v4458;

    // 0x141b903e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3665;

    // 0x141b90406: mov rdi, rax
    rdi = v4976;

    // 0x141b90414: mov rcx, rax
    rcx = v4976;

    // 0x141b90417: mov r12, rax
    r12 = v4976;

    // 0x141b90439: mov rdx, r12
    rdx = v5000;

    // 0x141b90453: mov rcx, r12
    rcx = v5000;

    // 0x141b90473: mov rcx, r11
    rcx = v5088;

    // 0x141b90485: or rax, rcx
    rax = v5155;

    // 0x141b90488: mov rcx, r12
    rcx = v5000;

    // 0x141b904a7: or rax, rcx
    rax = v5189;

    // 0x141b904aa: mov rcx, r11
    rcx = v5088;

    // 0x141b904c9: or rax, rcx
    rax = v5232;

    // 0x141b904cc: mov rcx, r12
    rcx = v5000;

    // 0x141b904e0: or rax, rcx
    rax = v5257;

    // 0x141b904ed: mov rdx, rax
    rdx = v5273;

    // 0x141b904f0: mov rsi, rax
    rsi = v5273;

    // 0x141b904f3: xor rdx, r15
    rdx = v5280;

    // 0x141b904fa: mov rcx, rdx
    rcx = v5293;

    // 0x141b90501: mov r13, rdx
    r13 = v5293;

    // 0x141b90515: mov r8, rax
    r8 = v5273;

    // 0x141b90518: xor r8, rdi
    r8 = v5322;

    // 0x141b9051f: mov rcx, r8
    rcx = v5333;

    // 0x141b90526: mov r9, r8
    r9 = v5333;

    // 0x141b9053a: mov rax, r11
    rax = v5088;

    // 0x141b90548: mov rcx, r12
    rcx = v5000;

    // 0x141b9054f: mov r10, rcx
    r10 = v5402;

    // 0x141b9055e: mov rdx, r12
    rdx = v5000;

    // 0x141b9059b: mov rdi, rsi
    rdi = v5284;

    // 0x141b9059e: xor rdi, rdx
    rdi = v5483;

    // 0x141b905a5: mov rcx, rdi
    rcx = v5505;

    // 0x141b905ac: mov r8, rdi
    r8 = v5505;

    // 0x141b905b6: mov rax, qword ptr [rbp - 0x10]
    rax = v4598;

    // 0x141b905ba: movdqu xmm1, xmmword ptr [rax + r14]
    zmm1 = 0x0;

    // 0x141b905f0: mov rdx, rsi
    rdx = v5284;

    // 0x141b905f3: xor rdx, rax
    rdx = v5583;

    // 0x141b905fa: mov rcx, rdx
    rcx = v5594;

    // 0x141b90601: mov rsi, rdx
    rsi = v5594;

    // 0x141b9062f: mov rcx, r12
    rcx = v5000;

    // 0x141b9063d: mov rax, r12
    rax = v5000;

    // 0x141b90677: mov rax, r12
    rax = v5000;

    // 0x141b90691: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x141b90696: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x141b906a0: mov rax, rcx
    rax = v5835;

    // 0x141b906a3: mov r12, rcx
    r12 = v5835;

    // 0x141b906af: mov r14, r15
    r14 = v5848;

    // 0x141b906be: mov rax, rcx
    rax = v5869;

    // 0x141b906c1: mov r10, rcx
    r10 = v5869;

    // 0x141b906cf: or rdi, rax
    rdi = v5886;

    // 0x141b906ee: mov rdx, r12
    rdx = v5839;

    // 0x141b906fb: mov rcx, r15
    rcx = v5848;

    // 0x141b9073c: or rdi, r9
    rdi = v6051;

    // 0x141b90744: mov r9, r12
    r9 = v5839;

    // 0x141b9074b: mov r10, r15
    r10 = v5848;

    // 0x141b90796: or rdi, rcx
    rdi = v6202;

    // 0x141b907a0: mov r10, rax
    r10 = v6225;

    // 0x141b907ad: mov r13, rax
    r13 = v6238;

    // 0x141b907bc: mov rcx, rax
    rcx = v6261;

    // 0x141b907d0: or rdi, rcx
    rdi = v6265;

    // 0x141b90801: mov rdx, r10
    rdx = v6229;

    // 0x141b90820: mov rcx, r13
    rcx = v6242;

    // 0x141b9086d: or rdi, rsi
    rdi = v6504;

    // 0x141b90876: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5848;

    // 0x141b90889: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5839;

    // 0x141b908e7: or rdi, rax
    rdi = v6691;

    // 0x141b908ea: mov rax, rsi
    rax = v6542;

    // 0x141b908f1: mov rbx, rdx
    rbx = v6569;

    // 0x141b90901: mov rax, r9
    rax = v6742;

    // 0x141b90904: mov r12, r9
    r12 = v6742;

    // 0x141b9091f: or rdi, rax
    rdi = v6759;

    // 0x141b90928: mov r10, rsi
    r10 = v6542;

    // 0x141b90936: mov r9, rdx
    r9 = v6569;

    // 0x141b9097a: or rdi, r12
    rdi = v6895;

    // 0x141b90988: mov r13, rdx
    r13 = v6569;

    // 0x141b909d8: or rdi, rax
    rdi = v7044;

    // 0x141b909e8: mov rax, r9
    rax = v7077;

    // 0x141b90a03: or rdi, rax
    rdi = v7092;

    // 0x141b90a4d: or rdi, rax
    rdi = v7203;

    // 0x141b90aa3: or rdi, rax
    rdi = v7353;

    // 0x141b90ab0: mov rdx, rdi
    rdx = v7369;

    // 0x141b90ab3: mov r8, rdi
    r8 = v7369;

    // 0x141b90ab6: xor rdx, rax
    rdx = v7376;

    // 0x141b90abd: mov rcx, rdx
    rcx = v7389;

    // 0x141b90ac4: mov rsi, rdx
    rsi = v7389;

    // 0x141b90ad5: mov rdi, rsi
    rdi = v7425;

    // 0x141b90ae2: mov rdx, r8
    rdx = v7380;

    // 0x141b90ae5: mov r9, r8
    r9 = v7380;

    // 0x141b90ae8: xor rdx, rax
    rdx = v7431;

    // 0x141b90aef: mov rcx, rdx
    rcx = v7444;

    // 0x141b90af6: mov rsi, rdx
    rsi = v7444;

    // 0x141b90b0a: mov r8, rdi
    r8 = v7429;

    // 0x141b90b31: mov rdx, r9
    rdx = v7435;

    // 0x141b90b38: xor rdx, rax
    rdx = v7521;

    // 0x141b90b3f: mov rcx, rdx
    rcx = v7543;

    // 0x141b90b46: mov rsi, rdx
    rsi = v7543;

    // 0x141b90b8b: mov rdx, r9
    rdx = v7435;

    // 0x141b90b8e: xor rdx, rax
    rdx = v7638;

    // 0x141b90b95: mov rcx, rdx
    rcx = v7649;

    // 0x141b90b9c: mov rsi, rdx
    rsi = v7649;

    // 0x141b90bd4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5088;

    // 0x141b90bfa: mov r9, rsi
    r9 = v7737;

    // 0x141b90c8a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5839;

    // 0x141b90c94: mov r12, qword ptr [rbp - 0x18]
    r12 = v5848;

    // 0x141b90cb0: mov r9, rcx
    r9 = v8093;

    // 0x141b90cba: mov rdx, r15
    rdx = v8044;

    // 0x141b90cc1: mov rcx, r12
    rcx = v8055;

    // 0x141b90d1b: mov rdi, r15
    rdi = v8044;

    // 0x141b90d22: mov r8, r12
    r8 = v8055;

    // 0x141b90d71: mov r8, qword ptr [rbp - 0x98]
    r8 = v6242;

    // 0x141b90d78: mov rax, r8
    rax = v8413;

    // 0x141b90d7f: mov r11, qword ptr [rbp - 0x100]
    r11 = v6229;

    // 0x141b90d86: mov rsi, r11
    rsi = v8424;

    // 0x141b90dab: mov rax, r15
    rax = v8044;

    // 0x141b90db9: mov rax, r12
    rax = v8055;

    // 0x141b90dce: mov rax, r15
    rax = v8044;

    // 0x141b90dd1: mov r10, r15
    r10 = v8044;

    // 0x141b90ddf: mov rdx, r8
    rdx = v8413;

    // 0x141b90de2: mov r15, r8
    r15 = v8413;

    // 0x141b90de9: mov rax, r12
    rax = v8055;

    // 0x141b90df7: mov rax, r11
    rax = v8424;

    // 0x141b90e39: mov rsi, r10
    rsi = v8536;

    // 0x141b90e47: mov rsi, r15
    rsi = v8558;

    // 0x141b90e59: mov r8, r11
    r8 = v8424;

    // 0x141b90ea3: mov r12, qword ptr [rbp - 0x38]
    r12 = v5088;

    // 0x141b90f79: mov rax, r8
    rax = v9247;

    // 0x141b90f80: or r14, rax
    r14 = v9251;

    // 0x141b90fd4: or r14, rdi
    r14 = v9381;

    // 0x141b91032: or r14, rax
    r14 = v9542;

    // 0x141b91035: mov rdx, r15
    rdx = v8558;

    // 0x141b9103a: mov r13, r11
    r13 = v8424;

    // 0x141b91043: mov rax, rcx
    rax = v9579;

    // 0x141b91046: mov r8, rcx
    r8 = v9579;

    // 0x141b91061: or r14, rax
    r14 = v9596;

    // 0x141b9106f: mov r15, qword ptr [rbp - 0x10]
    r15 = v5839;

    // 0x141b9107f: mov r11, rdx
    r11 = v9565;

    // 0x141b9108a: mov r12, qword ptr [rbp - 0x18]
    r12 = v5848;

    // 0x141b910d9: or r14, r9
    r14 = v9776;

    // 0x141b91147: or r14, rax
    r14 = v9959;

    // 0x141b9114a: mov rdx, r11
    rdx = v9662;

    // 0x141b9114d: mov rax, r11
    rax = v9662;

    // 0x141b91154: mov rdi, r13
    rdi = v9569;

    // 0x141b91163: mov rax, rsi
    rax = v10012;

    // 0x141b91166: mov r8, rsi
    r8 = v10012;

    // 0x141b91181: or r14, rax
    r14 = v10029;

    // 0x141b9118a: mov rax, r11
    rax = v9662;

    // 0x141b91196: mov rsi, r13
    rsi = v9569;

    // 0x141b911da: or r14, r9
    r14 = v10163;

    // 0x141b911e2: mov r9, r11
    r9 = v9662;

    // 0x141b911e9: mov r10, r13
    r10 = v9569;

    // 0x141b91236: or r14, rax
    r14 = v10314;

    // 0x141b91239: mov rax, rdx
    rax = v9982;

    // 0x141b91240: mov rsi, r13
    rsi = v9569;

    // 0x141b9124f: mov rax, rcx
    rax = v10365;

    // 0x141b91252: mov r8, rcx
    r8 = v10365;

    // 0x141b9126d: or r14, rax
    r14 = v10382;

    // 0x141b91270: mov rax, r13
    rax = v9569;

    // 0x141b91277: mov r11, r12
    r11 = v9680;

    // 0x141b91282: mov rax, r15
    rax = v9638;

    // 0x141b91293: mov rax, r12
    rax = v9680;

    // 0x141b912a1: mov rax, r15
    rax = v9638;

    // 0x141b912ac: mov r9, r15
    r9 = v9638;

    // 0x141b912c0: mov r9, r12
    r9 = v9680;

    // 0x141b9130c: or r14, r10
    r14 = v10614;

    // 0x141b91317: mov r9, r15
    r9 = v9638;

    // 0x141b91325: mov r12, r13
    r12 = v9569;

    // 0x141b9132c: mov r9, r11
    r9 = v10414;

    // 0x141b91388: or r14, rax
    r14 = v10807;

    // 0x141b91395: mov rsi, r14
    rsi = v10823;

    // 0x141b9139c: xor rsi, rax
    rsi = v10830;

    // 0x141b913a3: mov rcx, rsi
    rcx = v10852;

    // 0x141b913aa: mov rdi, rsi
    rdi = v10852;

    // 0x141b913bb: mov r8, rdi
    r8 = v10888;

    // 0x141b913cf: xor r14, rax
    r14 = v10905;

    // 0x141b913d6: mov rcx, r14
    rcx = v10914;

    // 0x141b913dd: mov rdi, r14
    rdi = v10914;

    // 0x141b9140f: mov r14, r15
    r14 = v9638;

    // 0x141b9141a: mov rsi, r11
    rsi = v10414;

    // 0x141b91428: mov r15, qword ptr [rbp - 0x60]
    r15 = v9642;

    // 0x141b914a3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5088;

    // 0x141b914d2: mov rcx, rdi
    rcx = v11241;

    // 0x141b914d5: mov r9, rdi
    r9 = v11241;

    // 0x141b9156f: mov r8, qword ptr [rbp - 0x98]
    r8 = v6242;

    // 0x141b91585: mov rsi, rdx
    rsi = v11618;

    // 0x141b9159d: mov r9, r11
    r9 = v10414;

    // 0x141b9162a: mov r9, r8
    r9 = v11597;

    // 0x141b9166d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10461;

    // 0x141b91676: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10434;

    // 0x141b9169f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10527;

    // 0x141b916c6: mov rdi, qword ptr [rbp - 0x140]
    rdi = v10498;

    // 0x141b916e8: mov rsi, r8
    rsi = v12167;

    // 0x141b91713: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10690;

    // 0x141b91735: mov rax, r13
    rax = v9569;

    // 0x141b9173c: mov r8, r9
    r8 = v11907;

    // 0x141b9173f: mov rsi, r9
    rsi = v11907;

    // 0x141b9174e: mov rax, rcx
    rax = v12361;

    // 0x141b91751: mov rdi, rcx
    rdi = v12361;

    // 0x141b9175f: or r15, rax
    r15 = v12378;

    // 0x141b91768: mov rax, r13
    rax = v9569;

    // 0x141b917b2: or r15, rsi
    r15 = v12512;

    // 0x141b917ba: mov rsi, r13
    rsi = v9569;

    // 0x141b917c1: mov r14, r8
    r14 = v12340;

    // 0x141b9180f: or r15, rax
    r15 = v12663;

    // 0x141b91818: mov r9, r8
    r9 = v12340;

    // 0x141b91829: mov rax, rcx
    rax = v12707;

    // 0x141b9182c: mov r8, rcx
    r8 = v12707;

    // 0x141b91847: or r15, rax
    r15 = v12724;

    // 0x141b91851: mov rcx, r13
    rcx = v9569;

    // 0x141b9185d: mov rdx, r9
    rdx = v12686;

    // 0x141b91860: mov r14, r9
    r14 = v12686;

    // 0x141b918a2: or r15, rsi
    r15 = v12869;

    // 0x141b918fb: or r15, rax
    r15 = v13028;

    // 0x141b9190d: mov rax, rcx
    rax = v13054;

    // 0x141b91910: mov rdx, rcx
    rdx = v13054;

    // 0x141b9192b: or r15, rax
    r15 = v13071;

    // 0x141b91973: or r15, rsi
    r15 = v13197;

    // 0x141b919c4: or r15, rax
    r15 = v13345;

    // 0x141b919c7: mov rsi, qword ptr [rbp - 0x128]
    rsi = v8481;

    // 0x141b919ce: mov rax, qword ptr [rbp - 0x220]
    rax = v8501;

    // 0x141b919db: mov rax, rcx
    rax = v13371;

    // 0x141b919de: mov rdx, rcx
    rdx = v13371;

    // 0x141b919f9: or r15, rax
    r15 = v13388;

    // 0x141b919fc: mov rcx, rsi
    rcx = v13359;

    // 0x141b91a10: mov rax, rcx
    rax = v13421;

    // 0x141b91a28: mov rdi, qword ptr [rbp - 0x130]
    rdi = v8538;

    // 0x141b91a32: mov r8, qword ptr [rbp - 0x230]
    r8 = v8569;

    // 0x141b91a4f: or r15, rsi
    r15 = v13514;

    // 0x141b91a62: mov rsi, r8
    rsi = v13481;

    // 0x141b91aa9: or r15, rax
    r15 = v13664;

    // 0x141b91ab6: mov rsi, r15
    rsi = v13671;

    // 0x141b91ab9: xor rsi, rdx
    rsi = v13678;

    // 0x141b91ac0: mov rcx, rsi
    rcx = v13689;

    // 0x141b91ac7: mov rax, rsi
    rax = v13689;

    // 0x141b91adb: mov r9, r15
    r9 = v13671;

    // 0x141b91ade: xor r9, rdi
    r9 = v13718;

    // 0x141b91ae5: mov rcx, r9
    rcx = v13729;

    // 0x141b91aec: mov r8, r9
    r8 = v13729;

    // 0x141b91b07: mov r10, r8
    r10 = v13776;

    // 0x141b91b31: mov r9, qword ptr [rbp - 8]
    r9 = v10823;

    // 0x141b91b35: mov rax, r9
    rax = v13832;

    // 0x141b91b38: xor rax, rsi
    rax = v13830;

    // 0x141b91b3f: mov rcx, rax
    rcx = v13843;

    // 0x141b91b46: mov rdx, rax
    rdx = v13843;

    // 0x141b91b57: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10888;

    // 0x141b91b86: mov rdx, r15
    rdx = v13671;

    // 0x141b91b89: xor rdx, rax
    rdx = v13920;

    // 0x141b91b90: mov rcx, rdx
    rcx = v13931;

    // 0x141b91b97: mov rsi, rdx
    rsi = v13931;

    // 0x141b91bcd: mov rdx, r15
    rdx = v13671;

    // 0x141b91bd0: xor rdx, rax
    rdx = v14004;

    // 0x141b91bd7: mov rcx, rdx
    rcx = v14015;

    // 0x141b91bde: mov rsi, rdx
    rsi = v14015;

    // 0x141b91c11: mov rdx, r9
    rdx = v13832;

    // 0x141b91c14: xor rdx, rax
    rdx = v14088;

    // 0x141b91c1b: mov rcx, rdx
    rcx = v14099;

    // 0x141b91c22: mov rsi, rdx
    rsi = v14099;

    // 0x141b91c5a: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4302;

    // 0x141b91c61: xor rbx, rcx
    rbx = v14174;

    // 0x141b91c68: mov rcx, rbx
    rcx = v14185;

    // 0x141b91c6f: mov rdi, rbx
    rdi = v14185;

    // 0x141b91c83: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3340;

    // 0x141b91c87: mov r9, rsi
    r9 = v14216;

    // 0x141b91c8a: xor r9, rcx
    r9 = v14214;

    // 0x141b91c91: mov rcx, r9
    rcx = v14227;

    // 0x141b91c98: mov r10, r9
    r10 = v14227;

    // 0x141b91cac: mov r14, rsi
    r14 = v14216;

    // 0x141b91caf: xor r14, rcx
    r14 = v14256;

    // 0x141b91cb6: mov rcx, r14
    rcx = v14267;

    // 0x141b91cbd: mov r11, r14
    r11 = v14267;

    // 0x141b91cd1: xor rsi, rcx
    rsi = v14296;

    // 0x141b91cd8: mov rcx, rsi
    rcx = v14305;

    // 0x141b91cdf: mov r13, rsi
    r13 = v14305;

    // 0x141b91cf1: mov rax, qword ptr [rbp - 0x98]
    rax = v13817;

    // 0x141b91d14: imul rcx, qword ptr [rbp - 0x1f8]
    rcx = v4955;

    // 0x141b91d29: mov rax, qword ptr [rbp - 0xb0]
    rax = v4426;

    // 0x141b91d30: mov rdx, qword ptr [rbp - 0x200]
    rdx = v4925;

    // 0x141b91d3a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4908;

    // 0x141b91d51: mov rdx, qword ptr [rbp - 0x190]
    rdx = v2875;

    // 0x141b91d5c: add rax, r12
    rax = v14438;

    // 0x141b91d70: mov rax, qword ptr [rbp - 0x50]
    rax = v2833;

    // 0x141b91dac: add r8, rax
    r8 = v14519;

    // 0x141b91e07: mov rcx, rax
    rcx = v14616;

    // 0x141b91e4d: imul rdx, qword ptr [rbp - 0x250]
    rdx = v14689;

    // 0x141b91e6e: mov r8, qword ptr [rbp - 0x78]
    r8 = v3340;

    // 0x141b91e72: mov rdx, r8
    rdx = v14737;

    // 0x141b91e75: xor rdx, rax
    rdx = v14735;

    // 0x141b91e7c: mov rcx, rdx
    rcx = v14748;

    // 0x141b91e83: mov rsi, rdx
    rsi = v14748;

    // 0x141b91eba: mov rbx, r8
    rbx = v14737;

    // 0x141b91ebd: xor rbx, rax
    rbx = v14824;

    // 0x141b91ec4: mov rcx, rbx
    rcx = v14835;

    // 0x141b91ecb: mov r9, rbx
    r9 = v14835;

    // 0x141b91edf: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3873;

    // 0x141b91ee6: xor rdi, rax
    rdi = v14864;

    // 0x141b91eed: mov rcx, rdi
    rcx = v14875;

    // 0x141b91ef4: mov r14, rdi
    r14 = v14875;

    // 0x141b91f08: xor r8, rax
    r8 = v14904;

    // 0x141b91f0f: mov rcx, r8
    rcx = v14913;

    // 0x141b91f16: mov r10, r8
    r10 = v14913;

    // 0x141b91f2a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3038;

    // 0x141b91f31: mov r11, rsi
    r11 = v14944;

    // 0x141b91f34: xor r11, rcx
    r11 = v14942;

    // 0x141b91f3b: mov rcx, r11
    rcx = v14955;

    // 0x141b91f42: mov r13, r11
    r13 = v14955;

    // 0x141b91f56: xor rsi, rax
    rsi = v14984;

    // 0x141b91f5d: mov rcx, rsi
    rcx = v14993;

    // 0x141b91f64: mov rax, rsi
    rax = v14993;

    // 0x141b91f6e: mov rcx, qword ptr [rbp - 0x190]
    rcx = v2875;

    // 0x141b91fa2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14697;

    // 0x141b91fd9: add rcx, rbx
    rcx = v15082;

    // 0x141b92013: add r9, rcx
    r9 = v15137;

    // 0x141b9202e: add r14, r9
    r14 = v15198;

    // 0x141b9207e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3038;

    // 0x141b92085: mov rdx, r8
    rdx = v15295;

    // 0x141b92093: xor rdx, rax
    rdx = v15293;

    // 0x141b9209a: mov rcx, rdx
    rcx = v15312;

    // 0x141b920a1: mov rdi, rdx
    rdi = v15312;

    // 0x141b920cc: mov rdx, r8
    rdx = v15295;

    // 0x141b920da: xor rdx, rax
    rdx = v15369;

    // 0x141b920e1: mov rcx, rdx
    rcx = v15386;

    // 0x141b920e8: mov rdi, rdx
    rdi = v15386;

    // 0x141b92113: mov rax, r8
    rax = v15295;

    // 0x141b92121: xor rax, rcx
    rax = v15443;

    // 0x141b92128: mov rcx, rax
    rcx = v15460;

    // 0x141b9212f: mov rdx, rax
    rdx = v15460;

    // 0x141b92143: mov r8, qword ptr [rbp - 0x70]
    r8 = v5284;

    // 0x141b92147: xor r8, rcx
    r8 = v15489;

    // 0x141b92152: mov rcx, r8
    rcx = v15500;

    // 0x141b9216a: mov r9, qword ptr [rbp - 0x48]
    r9 = v7435;

    // 0x141b9216e: xor r9, rcx
    r9 = v15538;

    // 0x141b92179: mov rcx, r9
    rcx = v15549;

    // 0x141b92191: mov rdi, qword ptr [rbp - 8]
    rdi = v10823;

    // 0x141b92195: xor rdi, rcx
    rdi = v15587;

    // 0x141b921a0: mov rcx, rdi
    rcx = v15598;

    // 0x141b921c8: xor r15, r11
    r15 = v15665;

    // 0x141b921cf: mov rcx, r15
    rcx = v15674;

    // 0x141b921d6: mov rsi, r15
    rsi = v15674;

    // 0x141b921e0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2833;

    // 0x141b921ea: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3873;

    // 0x141b9220b: add rbx, r14
    rbx = v15228;

    // 0x141b92269: mov rcx, rsi
    rcx = v15696;

    // 0x141b9228a: mov rsi, qword ptr [rbp - 0x190]
    rsi = v2875;

    // 0x141b92291: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15652;

    // 0x141b9229a: mov rdi, rcx
    rdi = v15903;

    // 0x141b922a8: mov r9, rdx
    r9 = v15896;

    // 0x141b922af: mov rcx, r8
    rcx = v15790;

    // 0x141b922b5: sub rcx, rax
    rcx = v15939;

    // 0x141b922cf: add rbx, rax
    rbx = v15973;

    // 0x141b922f2: mov r8, rcx
    r8 = v16010;

    // 0x141b922f9: add rax, rdx
    rax = v15991;

    // 0x141b92300: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4745;

    // 0x141b92304: or rdi, qword ptr [rbp - 0x1d8]
    rdi = v4864;

    // 0x141b9230b: mov rax, qword ptr [rbp - 0x1e0]
    rax = v4636;

    // 0x141b92312: or rax, qword ptr [rbp - 0x58]
    rax = v15044;

    // 0x141b92316: or rdi, rax
    rdi = v16064;

    // 0x141b92327: mov rdx, r12
    rdx = v15720;

    // 0x141b9233c: add r10, rax
    r10 = v16099;

    // 0x141b92343: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v2805;

    // 0x141b9234a: imul rcx, rdi
    rcx = t15;

    // 0x141b9234e: sub rax, r10
    rax = v16099;

    // 0x141b92351: add rcx, rax
    rcx = v16117;

    // 0x141b92354: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v2831;

    // 0x141b9235b: lea rsi, [rax + rbx]
    rsi = v16137;

    // 0x141b9235f: add rax, rdi
    rax = v16115;

    // 0x141b92362: add r10, rdx
    r10 = v16093;

    // 0x141b92365: mov r12, qword ptr [rbp - 0x240]
    r12 = v4242;

    // 0x141b9236c: imul rcx, r12
    rcx = v16129;

    // 0x141b92370: sub rsi, rcx
    rsi = t16;

    // 0x141b92373: sub rax, rcx
    rax = t17;

    // 0x141b92376: add r10, rcx
    r10 = v16159;

    // 0x141b92379: mov r15, qword ptr [rbp - 0x118]
    r15 = v15031;

    // 0x141b92384: sub rax, rsi
    rax = v16171;

    // 0x141b92387: add r10, rsi
    r10 = v16179;

    // 0x141b9238a: mov rcx, r8
    rcx = v16021;

    // 0x141b9238d: or rcx, r9
    rcx = v15924;

    // 0x141b9239b: add r10, rax
    r10 = v16201;

    // 0x141b923a5: mov rcx, qword ptr [rbp - 0x318]
    rcx = v14804;

    // 0x141b923b3: mov r13, qword ptr [rbp - 0x78]
    r13 = v3340;

    // 0x141b923ca: mov r14, rax
    r14 = v16294;

    // 0x141b923d7: mov rdi, r13
    rdi = v16261;

    // 0x141b923da: xor rdi, rax
    rdi = v16298;

    // 0x141b923e1: mov rcx, rdi
    rcx = v16309;

    // 0x141b923e8: mov rdx, rdi
    rdx = v16309;

    // 0x141b923fc: mov r10, r13
    r10 = v16261;

    // 0x141b923ff: xor r10, rax
    r10 = v16338;

    // 0x141b92406: mov rcx, r10
    rcx = v16349;

    // 0x141b9240d: mov r9, r10
    r9 = v16349;

    // 0x141b92421: sub rcx, rbx
    rcx = t18;

    // 0x141b9242e: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v2984;

    // 0x141b92439: add r11, rcx
    r11 = t19;

    // 0x141b9243c: add rsi, rcx
    rsi = t20;

    // 0x141b92446: or r15, qword ptr [rbp - 0x10]
    r15 = v15896;

    // 0x141b9244e: mov r8, r12
    r8 = v16157;

    // 0x141b92451: or r8, r15
    r8 = v16437;

    // 0x141b9246c: sub r11, rcx
    r11 = t21;

    // 0x141b9246f: imul r11, r8
    r11 = v16473;

    // 0x141b9247a: sub rsi, rcx
    rsi = t22;

    // 0x141b9247d: sub rsi, r11
    rsi = t23;

    // 0x141b92480: add rcx, rbx
    rcx = t24;

    // 0x141b92483: add rcx, r11
    rcx = t25;

    // 0x141b92490: add r11, rcx
    r11 = t26;

    // 0x141b92493: mov r12, qword ptr [rbp - 0x18]
    r12 = v16010;

    // 0x141b9249b: add r11, rsi
    r11 = v16530;

    // 0x141b924af: mov rcx, rbx
    rcx = v16137;

    // 0x141b924b2: mov r15, rbx
    r15 = v16137;

    // 0x141b924b5: imul rcx, rsi
    rcx = t27;

    // 0x141b924b9: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = t28;

    // 0x141b924ca: add r11, rcx
    r11 = t29;

    // 0x141b924cd: mov rbx, r14
    rbx = v16412;

    // 0x141b924d7: imul rbx, r11
    rbx = v16583;

    // 0x141b9251a: mov rdx, r15
    rdx = v16567;

    // 0x141b9251d: mov rcx, r15
    rcx = v16567;

    // 0x141b92520: and rcx, rax
    rcx = t30;

    // 0x141b92523: lea r10, [rdi + r15]
    r10 = t31;

    // 0x141b92527: and r10, rax
    r10 = t32;

    // 0x141b9252a: or r12, r8
    r12 = v16446;

    // 0x141b92531: mov rax, qword ptr [rbp - 0x188]
    rax = v2818;

    // 0x141b92538: imul rax, r12
    rax = v16694;

    // 0x141b9253c: add rax, r13
    rax = v16696;

    // 0x141b9254d: shr rdx, 0x24
    rdx = t33;

    // 0x141b92558: adc edi, edx
    rdi = t34;

    // 0x141b92576: mov r12, qword ptr [rbp - 0x340]
    r12 = v9579;

    // 0x141b9258e: mov rax, qword ptr [rbp - 0x2c0]
    rax = v9763;

    // 0x141b925a3: mov rax, qword ptr [rbp - 0x2b8]
    rax = v9946;

    // 0x141b925ca: mov r11, r12
    r11 = v16888;

    // 0x141b925cd: xor r11, rax
    r11 = v16895;

    // 0x141b925d4: mov rcx, r11
    rcx = v16906;

    // 0x141b925db: mov r9, r11
    r9 = v16906;

    // 0x141b925ef: mov r14, r12
    r14 = v16888;

    // 0x141b925f2: xor r14, rax
    r14 = v16935;

    // 0x141b925f9: mov rcx, r14
    rcx = v16946;

    // 0x141b92600: mov r15, r14
    r15 = v16946;

    // 0x141b92614: mov r8, r12
    r8 = v16888;

    // 0x141b92617: xor r8, rax
    r8 = v16975;

    // 0x141b9261e: mov rcx, r8
    rcx = v16986;

    // 0x141b92625: mov rdx, r8
    rdx = v16986;

    // 0x141b92639: xor r12, rax
    r12 = v17015;

    // 0x141b92640: mov rcx, r12
    rcx = v17024;

    // 0x141b92647: mov rax, r12
    rax = v17024;

    // 0x141b92656: shl rdi, 0x24
    rdi = t35;

    // 0x141b9265a: or rdi, r10
    rdi = t36;

    // 0x141b92660: imul rsi, rdi
    rsi = t37;

    // 0x141b92664: mov rcx, qword ptr [rbp - 0x90]
    rcx = t38;

    // 0x141b9266b: add rsi, rcx
    rsi = t39;

    // 0x141b9266e: add rcx, qword ptr [rbp - 0xd0]
    rcx = t40;

    // 0x141b92675: sub rsi, rbx
    rsi = t41;

    // 0x141b92678: sub rcx, rbx
    rcx = t42;

    // 0x141b9267b: add rbx, qword ptr [rbp - 0x1c0]
    rbx = t43;

    // 0x141b92682: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v17098;

    // 0x141b9268a: sub rcx, rsi
    rcx = t44;

    // 0x141b9268d: add rbx, rsi
    rbx = t45;

    // 0x141b92690: mov rsi, qword ptr [rbp - 0x18]
    rsi = v16010;

    // 0x141b92694: or rsi, qword ptr [rbp - 0x48]
    rsi = v16419;

    // 0x141b926a3: add rbx, rcx
    rbx = v17134;

    // 0x141b926bb: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v3025;

    // 0x141b926c2: sub rdi, rcx
    rdi = t46;

    // 0x141b926cf: add rsi, rdi
    rsi = t47;

    // 0x141b926d2: imul rsi, qword ptr [rbp - 8]
    rsi = v17206;

    // 0x141b926e4: add rdi, rsi
    rdi = t48;

    // 0x141b92741: or rsi, rcx
    rsi = v17282;

    // 0x141b92765: or rcx, rsi
    rcx = v17318;

    // 0x141b9276c: mov rax, qword ptr [rbp - 0x358]
    rax = v9368;

    // 0x141b9277c: mov rcx, qword ptr [rbp - 0x350]
    rcx = v9529;

    // 0x141b9278a: mov rsi, qword ptr [rbp - 0x338]
    rsi = v11618;

    // 0x141b927cf: mov rdi, rsi
    rdi = v17486;

    // 0x141b927d2: xor rdi, r12
    rdi = v17493;

    // 0x141b927d9: mov rcx, rdi
    rcx = v17504;

    // 0x141b927e0: mov rdx, rdi
    rdx = v17504;

    // 0x141b927f4: mov r9, rsi
    r9 = v17486;

    // 0x141b927f7: xor r9, r8
    r9 = v17533;

    // 0x141b927fe: mov rcx, r9
    rcx = v17544;

    // 0x141b92805: mov r10, r9
    r10 = v17544;

    // 0x141b92819: mov r11, rsi
    r11 = v17486;

    // 0x141b9281c: xor r11, rax
    r11 = v17573;

    // 0x141b92823: mov rcx, r11
    rcx = v17584;

    // 0x141b9282a: mov rbx, r11
    rbx = v17584;

    // 0x141b9283e: xor rsi, r14
    rsi = v17613;

    // 0x141b92845: mov rcx, rsi
    rcx = v17622;

    // 0x141b9284c: mov r15, rsi
    r15 = v17622;

    // 0x141b9288b: or rax, rcx
    rax = v17682;

    // 0x141b928a5: or rcx, rax
    rcx = v17716;

    // 0x141b928ab: mov rax, qword ptr [rbp - 0x398]
    rax = v6491;

    // 0x141b928bb: mov rcx, qword ptr [rbp - 0x390]
    rcx = v6678;

    // 0x141b928c9: mov rcx, rax
    rcx = v17792;

    // 0x141b9291b: mov rax, r10
    rax = v17880;

    // 0x141b9291e: xor rax, r9
    rax = v17887;

    // 0x141b92925: mov rcx, rax
    rcx = v17898;

    // 0x141b9292c: mov r11, rax
    r11 = v17898;

    // 0x141b92940: mov rbx, r10
    rbx = v17880;

    // 0x141b92943: xor rbx, rdi
    rbx = v17927;

    // 0x141b9294a: mov rcx, rbx
    rcx = v17938;

    // 0x141b92951: mov rsi, rbx
    rsi = v17938;

    // 0x141b92958: shr rsi, cl
    rsi = v17953;

    // 0x141b92965: mov r15, r10
    r15 = v17880;

    // 0x141b92968: xor r15, r14
    r15 = v17967;

    // 0x141b9296f: mov rcx, r15
    rcx = v17978;

    // 0x141b92976: mov r12, r15
    r12 = v17978;

    // 0x141b9298a: xor r10, r13
    r10 = v18007;

    // 0x141b92991: mov rcx, r10
    rcx = v18016;

    // 0x141b92998: mov r8, r10
    r8 = v18016;

    // 0x141b929dc: or rcx, rax
    rcx = v18092;

    // 0x141b929f6: or rax, rcx
    rax = v18126;

    // 0x141b92a1d: mov rsi, qword ptr [rbp - 0x330]
    rsi = v12707;

    // 0x141b92a33: mov rax, qword ptr [rbp - 0xe0]
    rax = v12856;

    // 0x141b92a46: mov rax, qword ptr [rbp - 0xd8]
    rax = v13006;

    // 0x141b92a6a: mov rax, rsi
    rax = v18304;

    // 0x141b92a6d: xor rax, r13
    rax = v18311;

    // 0x141b92a74: mov rcx, rax
    rcx = v18322;

    // 0x141b92a7b: mov rdx, rax
    rdx = v18322;

    // 0x141b92a8f: mov rdi, rsi
    rdi = v18304;

    // 0x141b92a92: xor rdi, r8
    rdi = v18351;

    // 0x141b92a99: mov rcx, rdi
    rcx = v18362;

    // 0x141b92aa0: mov r9, rdi
    r9 = v18362;

    // 0x141b92aa7: shr r9, cl
    r9 = v18377;

    // 0x141b92ab4: mov r11, rsi
    r11 = v18304;

    // 0x141b92ab7: xor r11, r10
    r11 = v18391;

    // 0x141b92abe: mov rcx, r11
    rcx = v18402;

    // 0x141b92ac5: mov r14, r11
    r14 = v18402;

    // 0x141b92ad9: xor rsi, r15
    rsi = v18431;

    // 0x141b92ae0: mov rcx, rsi
    rcx = v18440;

    // 0x141b92ae7: mov r12, rsi
    r12 = v18440;

    // 0x141b92b26: or rcx, rax
    rcx = v18500;

    // 0x141b92b40: or rax, rcx
    rax = v18534;

    // 0x141b92b46: mov rcx, qword ptr [rbp - 0x370]
    rcx = v10012;

    // 0x141b92b50: mov r11, qword ptr [rbp - 0x138]
    r11 = v5214;

    // 0x141b92b62: mov rax, qword ptr [rbp - 0x2d0]
    rax = v10150;

    // 0x141b92b77: mov rax, qword ptr [rbp - 0x2c8]
    rax = v10301;

    // 0x141b92b9e: mov rax, r11
    rax = v18656;

    // 0x141b92ba1: xor rax, rcx
    rax = v18663;

    // 0x141b92ba8: mov rcx, rax
    rcx = v18674;

    // 0x141b92baf: mov r9, rax
    r9 = v18674;

    // 0x141b92bc3: mov rsi, r11
    rsi = v18656;

    // 0x141b92bc6: xor rsi, r10
    rsi = v18703;

    // 0x141b92bcd: mov rcx, rsi
    rcx = v18714;

    // 0x141b92bd4: mov rdi, rsi
    rdi = v18714;

    // 0x141b92be8: mov r15, r11
    r15 = v18656;

    // 0x141b92beb: xor r15, r14
    r15 = v18743;

    // 0x141b92bf2: mov rcx, r15
    rcx = v18754;

    // 0x141b92bf9: mov r12, r15
    r12 = v18754;

    // 0x141b92c00: shr r12, cl
    r12 = v18769;

    // 0x141b92c0d: xor r11, r13
    r11 = v18783;

    // 0x141b92c14: mov rcx, r11
    rcx = v18792;

    // 0x141b92c1b: mov r8, r11
    r8 = v18792;

    // 0x141b92c69: or rcx, rax
    rcx = v18868;

    // 0x141b92c83: or rax, rcx
    rax = v18902;

    // 0x141b92c8a: mov rax, qword ptr [rbp - 0x348]
    rax = v12361;

    // 0x141b92c94: mov r9, qword ptr [rbp - 0x148]
    r9 = v5137;

    // 0x141b92ca6: mov rax, qword ptr [rbp - 0xf0]
    rax = v12499;

    // 0x141b92cbb: mov rax, qword ptr [rbp - 0xe8]
    rax = v12650;

    // 0x141b92ce2: mov r11, r9
    r11 = v19024;

    // 0x141b92ce5: xor r11, r10
    r11 = v19031;

    // 0x141b92cec: mov rcx, r11
    rcx = v19042;

    // 0x141b92cf3: mov rbx, r11
    rbx = v19042;

    // 0x141b92d07: mov rdi, r9
    rdi = v19024;

    // 0x141b92d0a: xor rdi, rsi
    rdi = v19071;

    // 0x141b92d11: mov rcx, rdi
    rcx = v19082;

    // 0x141b92d18: mov rax, rdi
    rax = v19082;

    // 0x141b92d2c: mov r15, r9
    r15 = v19024;

    // 0x141b92d2f: xor r15, r14
    r15 = v19111;

    // 0x141b92d36: mov rcx, r15
    rcx = v19122;

    // 0x141b92d3d: mov r12, r15
    r12 = v19122;

    // 0x141b92d58: xor r9, rdx
    r9 = v19165;

    // 0x141b92d5f: mov rcx, r9
    rcx = v19174;

    // 0x141b92d66: mov r13, r9
    r13 = v19174;

    // 0x141b92da5: or rsi, rcx
    rsi = v19234;

    // 0x141b92dbf: or rax, rsi
    rax = v19268;

    // 0x141b92dcf: mov rbx, qword ptr [rbp - 0x3a8]
    rbx = v5920;

    // 0x141b92e14: mov r9, rbx
    r9 = v19392;

    // 0x141b92e17: xor r9, rdx
    r9 = v19399;

    // 0x141b92e1e: mov rcx, r9
    rcx = v19410;

    // 0x141b92e25: mov r10, r9
    r10 = v19410;

    // 0x141b92e39: mov rdi, rbx
    rdi = v19392;

    // 0x141b92e3c: xor rdi, rsi
    rdi = v19439;

    // 0x141b92e43: mov rcx, rdi
    rcx = v19450;

    // 0x141b92e4a: mov rax, rdi
    rax = v19450;

    // 0x141b92e5e: mov r14, rbx
    r14 = v19392;

    // 0x141b92e61: xor r14, r11
    r14 = v19479;

    // 0x141b92e68: mov rcx, r14
    rcx = v19490;

    // 0x141b92e6f: mov r15, r14
    r15 = v19490;

    // 0x141b92e83: xor rbx, r12
    rbx = v19519;

    // 0x141b92e8a: mov rcx, rbx
    rcx = v19528;

    // 0x141b92e91: mov r13, rbx
    r13 = v19528;

    // 0x141b92edc: or rdx, rcx
    rdx = v19608;

    // 0x141b92ef6: or rax, rdx
    rax = v19642;

    // 0x141b92efc: mov rax, qword ptr [rbp - 0x378]
    rax = v10365;

    // 0x141b92f06: mov r15, qword ptr [rbp - 0x3c0]
    r15 = v5382;

    // 0x141b92f10: mov rax, qword ptr [rbp - 0x2e0]
    rax = v10601;

    // 0x141b92f25: mov rax, qword ptr [rbp - 0x2d8]
    rax = v10794;

    // 0x141b92f4c: mov r11, r15
    r11 = v19755;

    // 0x141b92f4f: xor r11, rax
    r11 = v19762;

    // 0x141b92f56: mov rcx, r11
    rcx = v19773;

    // 0x141b92f5d: mov rdx, r11
    rdx = v19773;

    // 0x141b92f71: mov r8, r15
    r8 = v19755;

    // 0x141b92f74: xor r8, r10
    r8 = v19802;

    // 0x141b92f7b: mov rcx, r8
    rcx = v19813;

    // 0x141b92f82: mov r12, r8
    r12 = v19813;

    // 0x141b92f96: mov rsi, r15
    rsi = v19755;

    // 0x141b92f99: xor rsi, r13
    rsi = v19842;

    // 0x141b92fa0: mov rcx, rsi
    rcx = v19853;

    // 0x141b92fa7: mov rax, rsi
    rax = v19853;

    // 0x141b92fbb: xor r15, r14
    r15 = v19882;

    // 0x141b92fc2: mov rcx, r15
    rcx = v19891;

    // 0x141b92fc9: mov rdi, r15
    rdi = v19891;

    // 0x141b9301b: or rsi, r10
    rsi = v19957;

    // 0x141b93038: or rax, rsi
    rax = v19991;

    // 0x141b93046: mov r13, qword ptr [rbp - 0x3c8]
    r13 = v5000;

    // 0x141b9308b: mov rax, r13
    rax = v20130;

    // 0x141b9308e: xor rax, r10
    rax = v20137;

    // 0x141b93095: mov rcx, rax
    rcx = v20148;

    // 0x141b9309c: mov r8, rax
    r8 = v20148;

    // 0x141b930b0: mov rdi, r13
    rdi = v20130;

    // 0x141b930b3: xor rdi, rsi
    rdi = v20177;

    // 0x141b930ba: mov rcx, rdi
    rcx = v20188;

    // 0x141b930c1: mov r11, rdi
    r11 = v20188;

    // 0x141b930d5: mov r14, r13
    r14 = v20130;

    // 0x141b930d8: xor r14, r9
    r14 = v20217;

    // 0x141b930df: mov rcx, r14
    rcx = v20228;

    // 0x141b930e6: mov r15, r14
    r15 = v20228;

    // 0x141b930fd: xor r13, rbx
    r13 = v20264;

    // 0x141b93104: mov rcx, r13
    rcx = v20273;

    // 0x141b9310b: mov r12, r13
    r12 = v20273;

    // 0x141b9314a: or rcx, rax
    rcx = v20333;

    // 0x141b93167: or rax, rcx
    rax = v20367;

    // 0x141b9316e: mov rsi, qword ptr [rbp - 0x360]
    rsi = v13054;

    // 0x141b9317e: mov rax, qword ptr [rbp - 0x100]
    rax = v13184;

    // 0x141b93191: mov rax, qword ptr [rbp - 0xf8]
    rax = v13323;

    // 0x141b931b5: mov r11, rsi
    r11 = v20486;

    // 0x141b931b8: xor r11, rax
    r11 = v20493;

    // 0x141b931bf: mov rcx, r11
    rcx = v20504;

    // 0x141b931c6: mov r14, r11
    r14 = v20504;

    // 0x141b931da: mov rdi, rsi
    rdi = v20486;

    // 0x141b931dd: xor rdi, r10
    rdi = v20533;

    // 0x141b931e4: mov rcx, rdi
    rcx = v20544;

    // 0x141b931eb: mov rax, rdi
    rax = v20544;

    // 0x141b931ff: mov r15, rsi
    r15 = v20486;

    // 0x141b93202: xor r15, rbx
    r15 = v20573;

    // 0x141b93209: mov rcx, r15
    rcx = v20584;

    // 0x141b93210: mov r12, r15
    r12 = v20584;

    // 0x141b93224: xor rsi, r13
    rsi = v20613;

    // 0x141b9322b: mov rcx, rsi
    rcx = v20622;

    // 0x141b93232: mov r9, rsi
    r9 = v20622;

    // 0x141b93288: or rdx, rcx
    rdx = v20707;

    // 0x141b932a5: or rax, rdx
    rax = v20741;

    // 0x141b932ac: mov rdx, qword ptr [rbp - 0x3b8]
    rdx = v7077;

    // 0x141b932bc: mov rax, qword ptr [rbp - 0x160]
    rax = v7190;

    // 0x141b932cf: mov rax, qword ptr [rbp - 0x158]
    rax = v7340;

    // 0x141b932f3: mov rsi, rdx
    rsi = v20860;

    // 0x141b932f6: xor rsi, r13
    rsi = v20867;

    // 0x141b932fd: mov rcx, rsi
    rcx = v20878;

    // 0x141b93304: mov r8, rsi
    r8 = v20878;

    // 0x141b93318: mov r10, rdx
    r10 = v20860;

    // 0x141b9331b: xor r10, rax
    r10 = v20907;

    // 0x141b93322: mov rcx, r10
    rcx = v20918;

    // 0x141b93329: mov r11, r10
    r11 = v20918;

    // 0x141b9333d: mov r14, rdx
    r14 = v20860;

    // 0x141b93340: xor r14, rbx
    r14 = v20947;

    // 0x141b93347: mov rcx, r14
    rcx = v20958;

    // 0x141b9334e: mov r15, r14
    r15 = v20958;

    // 0x141b93362: xor rdx, rdi
    rdx = v20987;

    // 0x141b93369: mov rcx, rdx
    rcx = v20996;

    // 0x141b93370: mov r12, rdx
    r12 = v20996;

    // 0x141b933af: or rcx, rax
    rcx = v21056;

    // 0x141b933d0: or rax, rcx
    rax = v21090;

    // 0x141b933d7: mov rax, qword ptr [rbp - 0x150]
    rax = v5171;

    // 0x141b93416: mov rdx, rax
    rdx = v21202;

    // 0x141b93419: xor rdx, rcx
    rdx = v21209;

    // 0x141b93420: mov rcx, rdx
    rcx = v21220;

    // 0x141b93427: mov r11, rdx
    r11 = v21220;

    // 0x141b9343b: mov rdi, rax
    rdi = v21202;

    // 0x141b9343e: xor rdi, r14
    rdi = v21249;

    // 0x141b93445: mov rcx, rdi
    rcx = v21260;

    // 0x141b9344c: mov r15, rdi
    r15 = v21260;

    // 0x141b93460: mov r12, rax
    r12 = v21202;

    // 0x141b93463: xor r12, rbx
    r12 = v21289;

    // 0x141b9346a: mov rcx, r12
    rcx = v21300;

    // 0x141b93471: mov r13, r12
    r13 = v21300;

    // 0x141b93485: xor rax, rsi
    rax = v21329;

    // 0x141b9348c: mov rcx, rax
    rcx = v21338;

    // 0x141b93493: mov r8, rax
    r8 = v21338;

    // 0x141b934e3: or rdx, rcx
    rdx = v21414;

    // 0x141b93500: or rax, rdx
    rax = v21448;

    // 0x141b93507: mov rcx, qword ptr [rbp - 0x3d0]
    rcx = v6742;

    // 0x141b93511: mov rax, qword ptr [rbp - 0x170]
    rax = v5054;

    // 0x141b93521: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v6882;

    // 0x141b93534: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v7031;

    // 0x141b93558: mov rsi, rax
    rsi = v21577;

    // 0x141b9355b: xor rsi, rcx
    rsi = v21584;

    // 0x141b93562: mov rcx, rsi
    rcx = v21595;

    // 0x141b93569: mov r11, rsi
    r11 = v21595;

    // 0x141b9357d: mov rdi, rax
    rdi = v21577;

    // 0x141b93580: xor rdi, r14
    rdi = v21624;

    // 0x141b93587: mov rcx, rdi
    rcx = v21635;

    // 0x141b9358e: mov r15, rdi
    r15 = v21635;

    // 0x141b935a2: mov r12, rax
    r12 = v21577;

    // 0x141b935a5: xor r12, rbx
    r12 = v21664;

    // 0x141b935ac: mov rcx, r12
    rcx = v21675;

    // 0x141b935b3: mov r13, r12
    r13 = v21675;

    // 0x141b935c7: xor rax, r9
    rax = v21704;

    // 0x141b935ce: mov rcx, rax
    rcx = v21713;

    // 0x141b935d5: mov rdx, rax
    rdx = v21713;

    // 0x141b93625: or rsi, rcx
    rsi = v21789;

    // 0x141b93642: or rax, rsi
    rax = v21823;

    // 0x141b93649: mov rcx, qword ptr [rbp - 0x3d8]
    rcx = v5869;

    // 0x141b93653: mov rax, qword ptr [rbp - 0x168]
    rax = v5402;

    // 0x141b93663: mov rcx, qword ptr [rbp - 0x300]
    rcx = v6038;

    // 0x141b93676: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v6189;

    // 0x141b9369a: mov rdi, rax
    rdi = v21952;

    // 0x141b9369d: xor rdi, rcx
    rdi = v21959;

    // 0x141b936a4: mov rcx, rdi
    rcx = v21970;

    // 0x141b936ab: mov r14, rdi
    r14 = v21970;

    // 0x141b936bf: mov r15, rax
    r15 = v21952;

    // 0x141b936c2: xor r15, r11
    r15 = v21999;

    // 0x141b936c9: mov rcx, r15
    rcx = v22010;

    // 0x141b936d0: mov rsi, r15
    rsi = v22010;

    // 0x141b936e4: mov r12, rax
    r12 = v21952;

    // 0x141b936e7: xor r12, rbx
    r12 = v22039;

    // 0x141b936ee: mov rcx, r12
    rcx = v22050;

    // 0x141b936f5: mov r13, r12
    r13 = v22050;

    // 0x141b93709: xor rax, r9
    rax = v22079;

    // 0x141b93710: mov rcx, rax
    rcx = v22088;

    // 0x141b93717: mov rdx, rax
    rdx = v22088;

    // 0x141b93767: or rdi, rcx
    rdi = v22164;

    // 0x141b93784: or rax, rdi
    rax = v22198;

    // 0x141b9378b: mov rax, qword ptr [rbp - 0x388]
    rax = v13371;

    // 0x141b93795: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5702;

    // 0x141b937a5: mov rax, qword ptr [rbp - 0x128]
    rax = v13501;

    // 0x141b937b8: mov rax, qword ptr [rbp - 0x120]
    rax = v13642;

    // 0x141b937dc: mov rax, rdx
    rax = v22327;

    // 0x141b937df: xor rax, rcx
    rax = v22334;

    // 0x141b937e6: mov rcx, rax
    rcx = v22345;

    // 0x141b937ed: mov r14, rax
    r14 = v22345;

    // 0x141b93801: mov r15, rdx
    r15 = v22327;

    // 0x141b93804: xor r15, rdi
    r15 = v22374;

    // 0x141b9380b: mov rcx, r15
    rcx = v22385;

    // 0x141b93812: mov rsi, r15
    rsi = v22385;

    // 0x141b93826: mov rbx, rdx
    rbx = v22327;

    // 0x141b93829: xor rbx, r8
    rbx = v22414;

    // 0x141b93830: mov rcx, rbx
    rcx = v22425;

    // 0x141b93837: mov r12, rbx
    r12 = v22425;

    // 0x141b9384b: xor rdx, r9
    rdx = v22454;

    // 0x141b93852: mov rcx, rdx
    rcx = v22463;

    // 0x141b93859: mov r13, rdx
    r13 = v22463;

    // 0x141b938a9: or rcx, rax
    rcx = v22539;

    // 0x141b938c6: or rax, rcx
    rax = v22573;

    // 0x141b938cd: mov rsi, qword ptr [rbp - 0x3a0]
    rsi = v12044;

    // 0x141b9390f: mov rax, rsi
    rax = v22692;

    // 0x141b93912: xor rax, rcx
    rax = v22699;

    // 0x141b93919: mov rcx, rax
    rcx = v22710;

    // 0x141b93920: mov rdx, rax
    rdx = v22710;

    // 0x141b93934: mov rdi, rsi
    rdi = v22692;

    // 0x141b93937: xor rdi, r14
    rdi = v22739;

    // 0x141b9393e: mov rcx, rdi
    rcx = v22750;

    // 0x141b93945: mov r15, rdi
    r15 = v22750;

    // 0x141b93959: mov rbx, rsi
    rbx = v22692;

    // 0x141b9395c: xor rbx, r8
    rbx = v22779;

    // 0x141b93963: mov rcx, rbx
    rcx = v22790;

    // 0x141b9396a: mov r12, rbx
    r12 = v22790;

    // 0x141b9397e: xor rsi, r9
    rsi = v22819;

    // 0x141b93985: mov rcx, rsi
    rcx = v22828;

    // 0x141b9398c: mov r13, rsi
    r13 = v22828;

    // 0x141b939dc: or rcx, rax
    rcx = v22904;

    // 0x141b939f8: or rax, rcx
    rax = v22938;

    // 0x141b93a08: mov r9, qword ptr [rbp - 0x110]
    r9 = v4302;

    // 0x141b93a0f: mov r14, r9
    r14 = v22990;

    // 0x141b93a12: xor r14, rax
    r14 = v22988;

    // 0x141b93a15: imul r14, rax
    r14 = 0x2c52414e1d1f4f21;

    // 0x141b93a19: mov rcx, r14
    rcx = v23001;

    // 0x141b93a20: mov r15, r14
    r15 = v23001;

    // 0x141b93a27: shr r15, cl
    r15 = 0xb149053;

    // 0x141b93a2a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2833;

    // 0x141b93a40: xor r9, rcx
    r9 = v23043;

    // 0x141b93a43: imul r9, rcx
    r9 = 0xadf60e5cfd93c1a9;

    // 0x141b93a47: mov rcx, r9
    rcx = v23052;

    // 0x141b93a4e: mov r13, r9
    r13 = v23052;

    // 0x141b93a55: shr r13, cl
    r13 = 0x2b7d83;

    // 0x141b93a62: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3873;

    // 0x141b93a69: mov r8, r11
    r8 = v23083;

    // 0x141b93a6c: xor r8, rcx
    r8 = v23081;

    // 0x141b93a6f: imul r8, rcx
    r8 = 0x21da92b914bd2e29;

    // 0x141b93a73: mov rcx, r8
    rcx = v23094;

    // 0x141b93a7a: mov rsi, r8
    rsi = v23094;

    // 0x141b93a81: shr rsi, cl
    rsi = 0x876a4ae;

    // 0x141b93a91: xor r11, rax
    r11 = v23125;

    // 0x141b93a94: imul r11, rax
    r11 = 0xe1720fb82e5d5c11;

    // 0x141b93a98: mov rcx, r11
    rcx = v23134;

    // 0x141b93a9f: mov rdi, r11
    rdi = v23134;

    // 0x141b93aa6: shr rdi, cl
    rdi = 0x385c8;

    // 0x141b93ac0: mov rax, qword ptr [rbp - 0x10]
    rax = v15896;

    // 0x141b93ac4: or rax, rdx
    rax = v23193;

    // 0x141b93ac7: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3038;

    // 0x141b93ad1: imul r10, rax
    r10 = v23222;

    // 0x141b93aea: mov rbx, qword ptr [rbp - 0x18]
    rbx = v16010;

    // 0x141b93af2: add rax, rcx
    rax = v23240;

    // 0x141b93afc: mov r10, qword ptr [rbp - 0x418]
    r10 = v3051;

    // 0x141b93b03: mov rdx, qword ptr [rbp - 0x3f8]
    rdx = v3616;

    // 0x141b93b0a: lea rax, [rdx + r10]
    rax = t49;

    // 0x141b93b0e: imul rax, qword ptr [rbp - 0x1a0]
    rax = v23279;

    // 0x141b93b20: imul rcx, r10
    rcx = t50;

    // 0x140442eab: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x140442eb0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t51;
    *(uint8_t*)0x7fff001fee4e = t52;
    *(uint8_t*)0x7fff001fee4d = t53;
    *(uint8_t*)0x7fff001fee4c = t54;
    *(uint8_t*)0x7fff001fee4b = t55;
    *(uint8_t*)0x7fff001fee4a = t56;
    *(uint8_t*)0x7fff001fee49 = t57;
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
    *(uint8_t*)0x7fff001fee77 = t58;
    *(uint8_t*)0x7fff001fee76 = t59;
    *(uint8_t*)0x7fff001fee75 = t60;
    *(uint8_t*)0x7fff001fee74 = t61;
    *(uint8_t*)0x7fff001fee73 = t62;
    *(uint8_t*)0x7fff001fee72 = t63;
    *(uint8_t*)0x7fff001fee71 = t64;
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
    *(uint8_t*)0x7fff001fee97 = t65;
    *(uint8_t*)0x7fff001fee96 = t66;
    *(uint8_t*)0x7fff001fee95 = t67;
    *(uint8_t*)0x7fff001fee94 = t68;
    *(uint8_t*)0x7fff001fee93 = t69;
    *(uint8_t*)0x7fff001fee92 = t70;
    *(uint8_t*)0x7fff001fee91 = t71;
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
    *(uint8_t*)0x7fff001feecf = t72;
    *(uint8_t*)0x7fff001feece = t73;
    *(uint8_t*)0x7fff001feecd = t74;
    *(uint8_t*)0x7fff001feecc = t75;
    *(uint8_t*)0x7fff001feecb = t76;
    *(uint8_t*)0x7fff001feeca = t77;
    *(uint8_t*)0x7fff001feec9 = t78;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t79;
    *(uint8_t*)0x7fff001fee26 = t80;
    *(uint8_t*)0x7fff001fee25 = t81;
    *(uint8_t*)0x7fff001fee24 = t82;
    *(uint8_t*)0x7fff001fee23 = t83;
    *(uint8_t*)0x7fff001fee22 = t84;
    *(uint8_t*)0x7fff001fee21 = t85;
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
    *(uint8_t*)0x7fff001fef2f = t86;
    *(uint8_t*)0x7fff001fef2e = t87;
    *(uint8_t*)0x7fff001fef2d = t88;
    *(uint8_t*)0x7fff001fef2c = t89;
    *(uint8_t*)0x7fff001fef2b = t90;
    *(uint8_t*)0x7fff001fef2a = t91;
    *(uint8_t*)0x7fff001fef29 = t92;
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
    *(uint8_t*)0x7fff001fef3f = t93;
    *(uint8_t*)0x7fff001fef3e = t94;
    *(uint8_t*)0x7fff001fef3d = t95;
    *(uint8_t*)0x7fff001fef3c = t96;
    *(uint8_t*)0x7fff001fef3b = t97;
    *(uint8_t*)0x7fff001fef3a = t98;
    *(uint8_t*)0x7fff001fef39 = t99;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t100;
    *(uint8_t*)0x7fff001fef46 = t101;
    *(uint8_t*)0x7fff001fef45 = t102;
    *(uint8_t*)0x7fff001fef44 = t103;
    *(uint8_t*)0x7fff001fef43 = t104;
    *(uint8_t*)0x7fff001fef42 = t105;
    *(uint8_t*)0x7fff001fef41 = t106;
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
    *(uint8_t*)0x7fff001fef67 = t107;
    *(uint8_t*)0x7fff001fef66 = t108;
    *(uint8_t*)0x7fff001fef65 = t109;
    *(uint8_t*)0x7fff001fef64 = t110;
    *(uint8_t*)0x7fff001fef63 = t111;
    *(uint8_t*)0x7fff001fef62 = t112;
    *(uint8_t*)0x7fff001fef61 = t113;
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
    *(uint8_t*)0x7fff001fef97 = t114;
    *(uint8_t*)0x7fff001fef96 = t115;
    *(uint8_t*)0x7fff001fef95 = t116;
    *(uint8_t*)0x7fff001fef94 = t117;
    *(uint8_t*)0x7fff001fef93 = t118;
    *(uint8_t*)0x7fff001fef92 = t119;
    *(uint8_t*)0x7fff001fef91 = t120;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t121;
    *(uint8_t*)0x7fff001fef9e = t122;
    *(uint8_t*)0x7fff001fef9d = t123;
    *(uint8_t*)0x7fff001fef9c = t124;
    *(uint8_t*)0x7fff001fef9b = t125;
    *(uint8_t*)0x7fff001fef9a = t126;
    *(uint8_t*)0x7fff001fef99 = t127;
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
    *(uint8_t*)0x7fff001fefb7 = t128;
    *(uint8_t*)0x7fff001fefb6 = t129;
    *(uint8_t*)0x7fff001fefb5 = t130;
    *(uint8_t*)0x7fff001fefb4 = t131;
    *(uint8_t*)0x7fff001fefb3 = t132;
    *(uint8_t*)0x7fff001fefb2 = t133;
    *(uint8_t*)0x7fff001fefb1 = t134;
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

    // 0x140442eba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142677618: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb;
    *(uint8_t*)0x7fff001fee46 = 0xad;
    *(uint8_t*)0x7fff001fee45 = 0x4b;
    *(uint8_t*)0x7fff001fee44 = 0x2c;
    *(uint8_t*)0x7fff001fee43 = 0x2f;
    *(uint8_t*)0x7fff001fee42 = 0xd6;
    *(uint8_t*)0x7fff001fee41 = 0x88;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142677629: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa2;
    *(uint8_t*)0x7fff001fefde = 0x5a;
    *(uint8_t*)0x7fff001fefdd = 0xaf;
    *(uint8_t*)0x7fff001fefdc = 0x7;
    *(uint8_t*)0x7fff001fefdb = 0xdd;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0x15;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b8fc4f: push rbp
    *(uint8_t*)0x7fff001fee37 = t107;
    *(uint8_t*)0x7fff001fee36 = t108;
    *(uint8_t*)0x7fff001fee35 = t109;
    *(uint8_t*)0x7fff001fee34 = t110;
    *(uint8_t*)0x7fff001fee33 = t111;
    *(uint8_t*)0x7fff001fee32 = t112;
    *(uint8_t*)0x7fff001fee31 = t113;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b8fc5e: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0xb;
    *(uint8_t*)0x7fff001feb26 = 0xad;
    *(uint8_t*)0x7fff001feb25 = 0x4b;
    *(uint8_t*)0x7fff001feb24 = 0x2c;
    *(uint8_t*)0x7fff001feb23 = 0x2f;
    *(uint8_t*)0x7fff001feb22 = 0xd6;
    *(uint8_t*)0x7fff001feb21 = 0x88;
    *(uint64_t*)0x7fff001feb20 = v2792;

    // 0x141b8fc6a: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t135;
    *(uint8_t*)0x7fff001fec46 = t136;
    *(uint8_t*)0x7fff001fec45 = t137;
    *(uint8_t*)0x7fff001fec44 = t138;
    *(uint8_t*)0x7fff001fec43 = t139;
    *(uint8_t*)0x7fff001fec42 = t140;
    *(uint8_t*)0x7fff001fec41 = t141;
    *(uint64_t*)0x7fff001fec40 = v2805;

    // 0x141b8fc76: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t142;
    *(uint8_t*)0x7fff001fecae = t143;
    *(uint8_t*)0x7fff001fecad = t144;
    *(uint8_t*)0x7fff001fecac = t145;
    *(uint8_t*)0x7fff001fecab = t146;
    *(uint8_t*)0x7fff001fecaa = t147;
    *(uint8_t*)0x7fff001feca9 = t148;
    *(uint64_t*)0x7fff001feca8 = v2818;

    // 0x141b8fca4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xcbffb83c2cd6fd2d;

    // 0x141b8fca7: setb byte ptr [rbp - 0x23]
    *(uint8_t*)0x7fff001fee0d = 0x1;

    // 0x141b8fcb8: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xcbffb83c2cd6fd2e;

    // 0x141b8fd06: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t149;
    *(uint8_t*)0x7fff001fec86 = t150;
    *(uint8_t*)0x7fff001fec85 = t151;
    *(uint8_t*)0x7fff001fec84 = t152;
    *(uint8_t*)0x7fff001fec83 = t153;
    *(uint8_t*)0x7fff001fec82 = t154;
    *(uint8_t*)0x7fff001fec81 = t155;
    *(uint64_t*)0x7fff001fec80 = v2831;

    // 0x141b8fd13: mov qword ptr [rbp - 0x1b8], rsi
    *(uint64_t*)0x7fff001fec78 = v2933;

    // 0x141b8fd22: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v2984;

    // 0x141b8fd2e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t156;
    *(uint8_t*)0x7fff001fed66 = t157;
    *(uint8_t*)0x7fff001fed65 = t158;
    *(uint8_t*)0x7fff001fed64 = t159;
    *(uint8_t*)0x7fff001fed63 = t160;
    *(uint8_t*)0x7fff001fed62 = t161;
    *(uint8_t*)0x7fff001fed61 = t162;
    *(uint64_t*)0x7fff001fed60 = v2997;

    // 0x141b8fd45: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint8_t*)0x7fff001febdb = 0x40;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x3d;
    *(uint64_t*)0x7fff001febd8 = v3012;

    // 0x141b8fd54: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t163;
    *(uint8_t*)0x7fff001fec66 = t164;
    *(uint8_t*)0x7fff001fec65 = t165;
    *(uint8_t*)0x7fff001fec64 = t166;
    *(uint8_t*)0x7fff001fec63 = t167;
    *(uint8_t*)0x7fff001fec62 = t168;
    *(uint8_t*)0x7fff001fec61 = t169;
    *(uint64_t*)0x7fff001fec60 = v3025;

    // 0x141b8fd63: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3038;

    // 0x141b8fd72: mov qword ptr [rbp - 0x418], rsi
    *(uint8_t*)0x7fff001fea1f = t170;
    *(uint8_t*)0x7fff001fea1e = t171;
    *(uint8_t*)0x7fff001fea1d = t172;
    *(uint8_t*)0x7fff001fea1c = t173;
    *(uint8_t*)0x7fff001fea1b = t174;
    *(uint8_t*)0x7fff001fea1a = t175;
    *(uint8_t*)0x7fff001fea19 = t176;
    *(uint64_t*)0x7fff001fea18 = v3051;

    // 0x141b8fd81: mov qword ptr [rbp - 0x420], rsi
    *(uint8_t*)0x7fff001fea17 = t177;
    *(uint8_t*)0x7fff001fea16 = t178;
    *(uint8_t*)0x7fff001fea15 = t179;
    *(uint8_t*)0x7fff001fea14 = t180;
    *(uint8_t*)0x7fff001fea13 = t181;
    *(uint8_t*)0x7fff001fea12 = t182;
    *(uint8_t*)0x7fff001fea11 = t183;
    *(uint64_t*)0x7fff001fea10 = v3064;

    // 0x141b8fd90: mov qword ptr [rbp - 0x430], rsi
    *(uint8_t*)0x7fff001fea07 = t184;
    *(uint8_t*)0x7fff001fea06 = t185;
    *(uint8_t*)0x7fff001fea05 = t186;
    *(uint8_t*)0x7fff001fea04 = t187;
    *(uint8_t*)0x7fff001fea03 = t188;
    *(uint8_t*)0x7fff001fea02 = t189;
    *(uint8_t*)0x7fff001fea01 = t190;
    *(uint64_t*)0x7fff001fea00 = v3077;

    // 0x141b8fd9f: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = t191;
    *(uint8_t*)0x7fff001febee = t192;
    *(uint8_t*)0x7fff001febed = t193;
    *(uint8_t*)0x7fff001febec = t194;
    *(uint8_t*)0x7fff001febeb = t195;
    *(uint8_t*)0x7fff001febea = t196;
    *(uint8_t*)0x7fff001febe9 = t197;
    *(uint64_t*)0x7fff001febe8 = v3090;

    // 0x141b8fdae: mov qword ptr [rbp - 0x478], rsi
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v3103;

    // 0x141b8fdbd: mov qword ptr [rbp - 0x470], rsi
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v3116;

    // 0x141b8fdcc: mov qword ptr [rbp - 0x488], rsi
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v3129;

    // 0x141b8fddb: mov qword ptr [rbp - 0x480], rsi
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v3142;

    // 0x141b8fdf4: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t198;
    *(uint8_t*)0x7fff001fec76 = t199;
    *(uint8_t*)0x7fff001fec75 = t200;
    *(uint8_t*)0x7fff001fec74 = t201;
    *(uint8_t*)0x7fff001fec73 = t202;
    *(uint8_t*)0x7fff001fec72 = t203;
    *(uint8_t*)0x7fff001fec71 = t204;
    *(uint64_t*)0x7fff001fec70 = v2982;

    // 0x141b8fdfb: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x12f = t198;
    *(uint8_t*)0x12e = t199;
    *(uint8_t*)0x12d = t200;
    *(uint8_t*)0x12c = t201;
    *(uint8_t*)0x12b = t202;
    *(uint8_t*)0x12a = t203;
    *(uint8_t*)0x129 = t204;
    *(uint64_t*)0x128 = v2982;

    // 0x141b8fe0c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3183;

    // 0x141b8fe1b: mov qword ptr [rdx + r8], r8
    *(uint8_t*)0x127 = t198;
    *(uint8_t*)0x126 = t199;
    *(uint8_t*)0x125 = t200;
    *(uint8_t*)0x124 = t201;
    *(uint8_t*)0x123 = t202;
    *(uint8_t*)0x122 = t203;
    *(uint8_t*)0x121 = t204;
    *(uint64_t*)0x120 = v2982;

    // 0x141b8fe50: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x11f = t191;
    *(uint8_t*)0x11e = t192;
    *(uint8_t*)0x11d = t193;
    *(uint8_t*)0x11c = t194;
    *(uint8_t*)0x11b = t195;
    *(uint8_t*)0x11a = t196;
    *(uint8_t*)0x119 = t197;
    *(uint64_t*)0x118 = v3090;

    // 0x141b8fefd: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v3453;

    // 0x141b8ff11: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3340;

    // 0x141b8ff37: mov qword ptr [rbp - 0x210], rax
    *(uint64_t*)0x7fff001fec20 = v3440;

    // 0x141b8ff4e: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v3555;

    // 0x141b8ff5f: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xa2;
    *(uint8_t*)0x7fff001fede6 = 0x5a;
    *(uint8_t*)0x7fff001fede5 = 0xaf;
    *(uint8_t*)0x7fff001fede4 = 0x7;
    *(uint8_t*)0x7fff001fede3 = 0xdd;
    *(uint8_t*)0x7fff001fede2 = 0x7e;
    *(uint8_t*)0x7fff001fede1 = 0x15;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x141b8ff69: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0xf1;
    *(uint8_t*)0x7fff001feb2e = 0x4a;
    *(uint8_t*)0x7fff001feb2d = 0x52;
    *(uint8_t*)0x7fff001feb2c = 0xcc;
    *(uint8_t*)0x7fff001feb2b = 0xcc;
    *(uint8_t*)0x7fff001feb2a = 0x26;
    *(uint8_t*)0x7fff001feb29 = 0x11;
    *(uint64_t*)0x7fff001feb28 = v3595;

    // 0x141b8ff7d: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = 0xff;
    *(uint8_t*)0x7fff001fea3e = 0xff;
    *(uint8_t*)0x7fff001fea3d = 0x80;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0xff;
    *(uint8_t*)0x7fff001fea3a = 0xe0;
    *(uint8_t*)0x7fff001fea39 = 0xf;
    *(uint64_t*)0x7fff001fea38 = v3616;

    // 0x141b8ff87: mov qword ptr [rbp - 0x468], r11
    *(uint8_t*)0x7fff001fe9cf = t205;
    *(uint8_t*)0x7fff001fe9ce = t206;
    *(uint8_t*)0x7fff001fe9cd = t207;
    *(uint8_t*)0x7fff001fe9cc = t208;
    *(uint8_t*)0x7fff001fe9cb = t209;
    *(uint8_t*)0x7fff001fe9ca = t210;
    *(uint8_t*)0x7fff001fe9c9 = t211;
    *(uint64_t*)0x7fff001fe9c8 = v3635;

    // 0x141b8ffa5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3665;

    // 0x141b8fffa: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v3770;

    // 0x141b9000b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3792;

    // 0x141b90023: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v3010;

    // 0x141b900b7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3873;

    // 0x141b900e0: mov qword ptr [rbp - 0x218], rdx
    *(uint64_t*)0x7fff001fec18 = v3922;

    // 0x141b90117: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v4110;

    // 0x141b9015d: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v4190;

    // 0x141b9016e: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4212;

    // 0x141b90187: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v4242;

    // 0x141b901c8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4318;

    // 0x141b9023a: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4426;

    // 0x141b90297: mov qword ptr [rbp - 0x460], r12
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x7f;
    *(uint8_t*)0x7fff001fe9d4 = 0xff;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x1f;
    *(uint8_t*)0x7fff001fe9d1 = 0xee;
    *(uint64_t*)0x7fff001fe9d0 = v2673;

    // 0x141b902b6: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2875;

    // 0x141b902c9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4598;

    // 0x141b902e2: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v4636;

    // 0x141b902f3: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4302;

    // 0x141b9031c: mov qword ptr [rbp - 0x238], rdx
    *(uint64_t*)0x7fff001febf8 = v4564;

    // 0x141b90338: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4745;

    // 0x141b9037c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b903a0: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v4864;

    // 0x141b903b1: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4881;

    // 0x141b903c6: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4908;

    // 0x141b903da: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x7c;
    *(uint8_t*)0x7fff001fec36 = 0xf6;
    *(uint8_t*)0x7fff001fec35 = 0xb;
    *(uint8_t*)0x7fff001fec34 = 0xe2;
    *(uint8_t*)0x7fff001fec33 = 0x72;
    *(uint8_t*)0x7fff001fec32 = 0xbe;
    *(uint8_t*)0x7fff001fec31 = 0x6b;
    *(uint64_t*)0x7fff001fec30 = v4925;

    // 0x141b903f5: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0xb4;
    *(uint8_t*)0x7fff001fec3e = 0xc2;
    *(uint8_t*)0x7fff001fec3d = 0x32;
    *(uint8_t*)0x7fff001fec3c = 0x86;
    *(uint8_t*)0x7fff001fec3b = 0xd4;
    *(uint8_t*)0x7fff001fec3a = 0x89;
    *(uint8_t*)0x7fff001fec39 = 0xa2;
    *(uint64_t*)0x7fff001fec38 = v4955;

    // 0x141b9040d: mov qword ptr [rbp - 0x458], rdi
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v4980;

    // 0x141b9041e: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5002;

    // 0x141b90431: mov dword ptr [rbp - 0x28c], eax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x141b90440: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5054;

    // 0x141b9045b: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v5092;

    // 0x141b9047a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5137;

    // 0x141b9048f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5171;

    // 0x141b904b1: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5214;

    // 0x141b90541: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v5382;

    // 0x141b90552: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5402;

    // 0x141b90564: mov qword ptr [rbp - 0x448], rdx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v5426;

    // 0x141b9057e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90587: mov dword ptr [rbp - 0x2b0], edx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x1;
    *(uint32_t*)0x7fff001feb80 = 0x1;

    // 0x141b90597: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5284;

    // 0x141b905c7: mov qword ptr [rbp - 0x208], r13
    *(uint64_t*)0x7fff001fec28 = v5444;

    // 0x141b905db: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b905e2: mov byte ptr [rbp - 0x27], r8b
    *(uint8_t*)0x7fff001fee09 = 0x1;

    // 0x141b90621: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90629: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x1;
    *(uint32_t*)0x7fff001feb84 = 0x1;

    // 0x141b90636: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v5671;

    // 0x141b90640: mov qword ptr [rbp - 0x3c8], r12
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v5000;

    // 0x141b9064b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5702;

    // 0x141b90660: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x141b9067a: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5088;

    // 0x141b90683: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v5792;

    // 0x141b906c4: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v5869;

    // 0x141b906e1: mov qword ptr [rbp - 0x3a8], r11
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v5920;

    // 0x141b90707: mov byte ptr [rbp - 0x26], al
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x141b9070a: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90710: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90724: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v6038;

    // 0x141b90752: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90758: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90764: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9077e: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v6189;

    // 0x141b907d3: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5848;

    // 0x141b907dd: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x141b907e7: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5839;

    // 0x141b907fb: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141b90804: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v6229;

    // 0x141b90823: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v6242;

    // 0x141b9082f: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v6428;

    // 0x141b90836: cmp r14b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9083d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90855: mov qword ptr [rbp - 0x398], rsi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v6491;

    // 0x141b9087f: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141b90892: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141b9089d: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b908a4: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b908b2: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b908cf: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v6678;

    // 0x141b90907: mov qword ptr [rbp - 0x3d0], r9
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v6742;

    // 0x141b90942: mov byte ptr [rbp - 0x25], al
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x141b90945: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9094c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90962: mov qword ptr [rbp - 0x2f0], r12
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v6882;

    // 0x141b9098f: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90996: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b909a1: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b909c0: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v7031;

    // 0x141b909eb: mov qword ptr [rbp - 0x3b8], r9
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v7077;

    // 0x141b90a12: mov byte ptr [rbp - 0x24], al
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x141b90a15: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90a1c: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90a35: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7190;

    // 0x141b90a60: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90a68: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90a70: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90a8b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7340;

    // 0x141b90b19: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90b21: mov dword ptr [rbp - 0x2a8], ecx
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x1;
    *(uint32_t*)0x7fff001feb88 = 0x1;

    // 0x141b90b34: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7435;

    // 0x141b90b60: mov qword ptr [rbp - 0x1a0], r8
    *(uint64_t*)0x7fff001fec90 = v7491;

    // 0x141b90b73: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90b7b: mov dword ptr [rbp - 0x2a4], ecx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint32_t*)0x7fff001feb8c = 0x1;

    // 0x141b90bba: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90bc5: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x1;
    *(uint32_t*)0x7fff001feb90 = 0x1;

    // 0x141b90bef: mov dword ptr [rbp - 0x278], edx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x141b90c0d: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c18: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c27: mov qword ptr [rbp - 0x380], r8
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v7864;

    // 0x141b90c4d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c5f: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c6a: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c7e: mov byte ptr [rbp - 0x19], dl
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x141b90cb3: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v8093;

    // 0x141b90ccc: mov dword ptr [rbp - 0x29c], esi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x141b90cd2: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90cd9: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90ce0: mov qword ptr [rbp - 0x428], r8
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v8162;

    // 0x141b90cf7: mov dword ptr [rbp - 0x298], r10d
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x141b90d05: mov dword ptr [rbp - 0x284], r10d
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x141b90d29: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90d39: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90d40: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90d57: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x141b90d60: mov dword ptr [rbp - 0x280], ecx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x141b90d97: mov dword ptr [rbp - 0x27c], ecx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x141b90db2: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v8481;

    // 0x141b90dc0: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v8501;

    // 0x141b90dd8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8538;

    // 0x141b90df0: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v8569;

    // 0x141b90dfe: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90e09: mov byte ptr [rbp - 0x22], bl
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x141b90e0c: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90e20: mov dword ptr [rbp - 0x108], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x141b90e40: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v8695;

    // 0x141b90e52: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8722;

    // 0x141b90e66: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90e6d: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90e78: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90e8f: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x141b90edb: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90ee4: mov dword ptr [rbp - 0x274], esi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x141b90eea: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90efe: mov dword ptr [rbp - 0x270], edi
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x141b90f2a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90f32: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90f3a: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90f51: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x141b90f9a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90fa5: mov qword ptr [rbp - 0x368], r8
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v9316;

    // 0x141b90fac: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90fbc: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v9368;

    // 0x141b90fe9: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90ffb: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91004: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9101a: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v9529;

    // 0x141b91049: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v9579;

    // 0x141b91079: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v9642;

    // 0x141b9109d: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b910a7: mov byte ptr [rbp - 0x1f], r8b
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x141b910ab: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b910c1: mov qword ptr [rbp - 0x2c0], r9
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v9763;

    // 0x141b910f8: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141b91102: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91108: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91116: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9112f: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v9946;

    // 0x141b91169: mov qword ptr [rbp - 0x370], rsi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v10012;

    // 0x141b911a1: mov byte ptr [rbp - 0x20], r8b
    *(uint8_t*)0x7fff001fee10 = 0x0;

    // 0x141b911a5: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b911ab: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b911c2: mov qword ptr [rbp - 0x2d0], r9
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10150;

    // 0x141b911f0: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91202: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91207: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9121e: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v10301;

    // 0x141b91255: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v10365;

    // 0x141b91289: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v10434;

    // 0x141b9129a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v10461;

    // 0x141b912b3: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10498;

    // 0x141b912c7: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v10527;

    // 0x141b912ce: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b912da: mov byte ptr [rbp - 0x21], r8b
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x141b912de: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b912f4: mov qword ptr [rbp - 0x2e0], r10
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v10601;

    // 0x141b9131e: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v10661;

    // 0x141b91333: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v10690;

    // 0x141b9133a: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91340: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9134e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91370: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v10794;

    // 0x141b91398: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v10823;

    // 0x141b913be: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v10888;

    // 0x141b913fb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91406: mov dword ptr [rbp - 0x294], eax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint32_t*)0x7fff001feb9c = 0x1;

    // 0x141b91420: mov byte ptr [rbp - 0x1b], dil
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x141b91432: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9143d: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91454: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11087;

    // 0x141b9146c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9147c: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91482: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91497: mov byte ptr [rbp - 0x1a], bl
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x141b914c8: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v11297;

    // 0x141b914e8: mov dword ptr [rbp - 0x268], esi
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x141b914ee: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b914f4: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91507: mov dword ptr [rbp - 0x264], edi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x141b9152e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91536: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9153e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91555: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x141b91588: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v11618;

    // 0x141b915a6: mov dword ptr [rbp - 0x1c8], edx
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x141b915b4: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141b915dc: mov byte ptr [rbp - 0x1d], sil
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x141b915e0: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b915e7: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91603: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141b91615: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v11860;

    // 0x141b91623: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v11887;

    // 0x141b91630: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91636: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91644: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91664: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x141b91685: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v12044;

    // 0x141b916af: mov byte ptr [rbp - 0x68], dl
    *(uint8_t*)0x7fff001fedc8 = 0x0;

    // 0x141b916b2: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b916b7: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b916dc: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x141b916ef: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b916f5: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b916ff: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91729: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x141b91754: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v12361;

    // 0x141b9177d: mov byte ptr [rbp - 0x1e], bl
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x141b91780: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91785: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b917a7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12499;

    // 0x141b917c8: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b917da: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b917df: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91804: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12650;

    // 0x141b9182f: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v12707;

    // 0x141b91867: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91875: mov byte ptr [rbp - 0x1c], dil
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x141b91879: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91897: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12856;

    // 0x141b918b5: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b918bf: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b918ca: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b918e3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13006;

    // 0x141b91913: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v13054;

    // 0x141b91934: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91940: mov byte ptr [rbp - 0x64], cl
    *(uint8_t*)0x7fff001fedcc = 0x0;

    // 0x141b91943: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91968: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13184;

    // 0x141b91979: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9198c: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91994: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b919ac: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13323;

    // 0x141b919e1: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v13371;

    // 0x141b91a0e: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91a16: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91a44: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13501;

    // 0x141b91a5c: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91a68: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91a73: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91a91: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13642;

    // 0x141b91b0a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v13776;

    // 0x141b91b1a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91b20: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13817;

    // 0x141b91b6d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91b76: mov dword ptr [rbp - 0x228], ecx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x141b91bb7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91bbd: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x141b91bfe: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91c04: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141b91c42: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91c4a: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x1;

    // 0x141b91d09: mov dword ptr [rbp - 0x25c], eax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint32_t*)0x7fff001febd4 = 0x1;

    // 0x141b91d5f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x2e;
    *(uint8_t*)0x7fff001fed86 = 0x90;
    *(uint8_t*)0x7fff001fed85 = 0xde;
    *(uint8_t*)0x7fff001fed84 = 0x8f;
    *(uint8_t*)0x7fff001fed83 = 0x75;
    *(uint8_t*)0x7fff001fed82 = 0x27;
    *(uint8_t*)0x7fff001fed81 = 0xa1;
    *(uint64_t*)0x7fff001fed80 = v14452;

    // 0x141b91daf: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x40;
    *(uint8_t*)0x7fff001fec6a = 0x3;
    *(uint8_t*)0x7fff001fec69 = 0xc5;
    *(uint64_t*)0x7fff001fec68 = v14531;

    // 0x141b91dce: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x6b;
    *(uint8_t*)0x7fff001febfe = 0x79;
    *(uint8_t*)0x7fff001febfd = 0x20;
    *(uint8_t*)0x7fff001febfc = 0x87;
    *(uint8_t*)0x7fff001febfb = 0x21;
    *(uint8_t*)0x7fff001febfa = 0x42;
    *(uint8_t*)0x7fff001febf9 = 0x77;
    *(uint64_t*)0x7fff001febf8 = v14563;

    // 0x141b91e0a: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x30;
    *(uint8_t*)0x7fff001feb16 = 0x67;
    *(uint8_t*)0x7fff001feb15 = 0x66;
    *(uint8_t*)0x7fff001feb14 = 0xd9;
    *(uint8_t*)0x7fff001feb13 = 0xa4;
    *(uint8_t*)0x7fff001feb12 = 0xcd;
    *(uint8_t*)0x7fff001feb11 = 0xbc;
    *(uint64_t*)0x7fff001feb10 = v14616;

    // 0x141b91e25: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x5f;
    *(uint8_t*)0x7fff001fedae = 0x65;
    *(uint8_t*)0x7fff001fedad = 0xfb;
    *(uint8_t*)0x7fff001fedac = 0xeb;
    *(uint8_t*)0x7fff001fedab = 0x9;
    *(uint8_t*)0x7fff001fedaa = 0x66;
    *(uint8_t*)0x7fff001feda9 = 0x6a;
    *(uint64_t*)0x7fff001feda8 = v14603;

    // 0x141b91e39: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x3e;
    *(uint8_t*)0x7fff001feb0e = 0x7f;
    *(uint8_t*)0x7fff001feb0d = 0xb3;
    *(uint8_t*)0x7fff001feb0c = 0xe;
    *(uint8_t*)0x7fff001feb0b = 0xc5;
    *(uint8_t*)0x7fff001feb0a = 0x95;
    *(uint8_t*)0x7fff001feb09 = 0xe1;
    *(uint64_t*)0x7fff001feb08 = v14669;

    // 0x141b91e55: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14697;

    // 0x141b91e61: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141b91ea6: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0xfe;
    *(uint8_t*)0x7fff001feb1e = 0xb7;
    *(uint8_t*)0x7fff001feb1d = 0xcf;
    *(uint8_t*)0x7fff001feb1c = 0xf8;
    *(uint8_t*)0x7fff001feb1b = 0x6e;
    *(uint8_t*)0x7fff001feb1a = 0x5a;
    *(uint8_t*)0x7fff001feb19 = 0xe7;
    *(uint64_t*)0x7fff001feb18 = v14804;

    // 0x141b91f7c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15031;

    // 0x141b91f86: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v15044;

    // 0x141b91fce: mov qword ptr [rbp - 0x218], r14
    *(uint8_t*)0x7fff001fec1f = 0x45;
    *(uint8_t*)0x7fff001fec1e = 0xa;
    *(uint8_t*)0x7fff001fec1d = 0x54;
    *(uint8_t*)0x7fff001fec1c = 0xbf;
    *(uint8_t*)0x7fff001fec1b = 0x11;
    *(uint8_t*)0x7fff001fec1a = 0xb9;
    *(uint8_t*)0x7fff001fec19 = 0x4e;
    *(uint64_t*)0x7fff001fec18 = v15115;

    // 0x141b92004: mov qword ptr [rbp - 0x210], r10
    *(uint8_t*)0x7fff001fec27 = 0x4;
    *(uint8_t*)0x7fff001fec26 = 0xc6;
    *(uint8_t*)0x7fff001fec25 = 0x5b;
    *(uint8_t*)0x7fff001fec24 = 0xbc;
    *(uint8_t*)0x7fff001fec23 = 0x8f;
    *(uint8_t*)0x7fff001fec22 = 0x28;
    *(uint8_t*)0x7fff001fec21 = 0x74;
    *(uint64_t*)0x7fff001fec20 = v15176;

    // 0x141b92071: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xde797a1e7eb8f9d;

    // 0x141b920bf: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xad4ee58f02144380;

    // 0x141b92106: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xca11b085d6117583;

    // 0x141b9214e: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v15500;

    // 0x141b92175: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v15549;

    // 0x141b9219c: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v15598;

    // 0x141b921ba: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15652;

    // 0x141b92237: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0xba;
    *(uint8_t*)0x7fff001fec2e = 0xaa;
    *(uint8_t*)0x7fff001fec2d = 0x80;
    *(uint8_t*)0x7fff001fec2c = 0x3a;
    *(uint8_t*)0x7fff001fec2b = 0xc3;
    *(uint8_t*)0x7fff001fec2a = 0x35;
    *(uint8_t*)0x7fff001fec29 = 0x2;
    *(uint64_t*)0x7fff001fec28 = v15790;

    // 0x141b9229d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x13;
    *(uint8_t*)0x7fff001fed6e = 0x14;
    *(uint8_t*)0x7fff001fed6d = 0x58;
    *(uint8_t*)0x7fff001fed6c = 0x86;
    *(uint8_t*)0x7fff001fed6b = 0x6;
    *(uint8_t*)0x7fff001fed6a = 0xa6;
    *(uint8_t*)0x7fff001fed69 = 0x35;
    *(uint64_t*)0x7fff001fed68 = v15903;

    // 0x141b922ab: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15896;

    // 0x141b922f5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16010;

    // 0x141b922fc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xd3;
    *(uint8_t*)0x7fff001fedc6 = 0xc5;
    *(uint8_t*)0x7fff001fedc5 = 0xcb;
    *(uint8_t*)0x7fff001fedc4 = 0xdd;
    *(uint8_t*)0x7fff001fedc3 = 0xe;
    *(uint8_t*)0x7fff001fedc2 = 0xcc;
    *(uint8_t*)0x7fff001fedc1 = 0x53;
    *(uint64_t*)0x7fff001fedc0 = v16034;

    // 0x141b92319: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16071;

    // 0x141b92390: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v16211;

    // 0x141b9239e: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = t212;
    *(uint8_t*)0x7fff001fec56 = t213;
    *(uint8_t*)0x7fff001fec55 = t214;
    *(uint8_t*)0x7fff001fec54 = t215;
    *(uint8_t*)0x7fff001fec53 = t216;
    *(uint8_t*)0x7fff001fec52 = t217;
    *(uint8_t*)0x7fff001fec51 = t218;
    *(uint64_t*)0x7fff001fec50 = v16233;

    // 0x141b923b7: sub qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = t142;
    *(uint8_t*)0x7fff001fecae = t143;
    *(uint8_t*)0x7fff001fecad = t144;
    *(uint8_t*)0x7fff001fecac = t145;
    *(uint8_t*)0x7fff001fecab = t146;
    *(uint8_t*)0x7fff001fecaa = t147;
    *(uint8_t*)0x7fff001feca9 = t148;
    *(uint64_t*)0x7fff001feca8 = v2818;

    // 0x141b9244a: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16419;

    // 0x141b92457: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v16412;

    // 0x141b92473: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16446;

    // 0x141b9249e: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = t219;
    *(uint8_t*)0x7fff001fec5e = t220;
    *(uint8_t*)0x7fff001fec5d = t221;
    *(uint8_t*)0x7fff001fec5c = t222;
    *(uint8_t*)0x7fff001fec5b = t223;
    *(uint8_t*)0x7fff001fec5a = t224;
    *(uint8_t*)0x7fff001fec59 = t225;
    *(uint64_t*)0x7fff001fec58 = v16544;

    // 0x141b9252d: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v16676;

    // 0x141b9253f: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t226;
    *(uint8_t*)0x7fff001fecae = t227;
    *(uint8_t*)0x7fff001fecad = t228;
    *(uint8_t*)0x7fff001fecac = t229;
    *(uint8_t*)0x7fff001fecab = t230;
    *(uint8_t*)0x7fff001fecaa = t231;
    *(uint8_t*)0x7fff001feca9 = t232;
    *(uint64_t*)0x7fff001feca8 = v16700;

    // 0x141b92546: sub qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t233;
    *(uint8_t*)0x7fff001feda6 = t234;
    *(uint8_t*)0x7fff001feda5 = t235;
    *(uint8_t*)0x7fff001feda4 = t236;
    *(uint8_t*)0x7fff001feda3 = t237;
    *(uint8_t*)0x7fff001feda2 = t238;
    *(uint8_t*)0x7fff001feda1 = t239;
    *(uint64_t*)0x7fff001feda0 = t38;

    // 0x141b92555: cmp r10, rcx
    *(bytes<0>*)<sym> = t240;

    // 0x141b92558: adc edi, edx
    *(bytes<0>*)<sym> = t241;

    // 0x141b92584: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v16816;

    // 0x141b92698: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17144;

    // 0x141b926a6: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t242;
    *(uint8_t*)0x7fff001fed66 = t243;
    *(uint8_t*)0x7fff001fed65 = t244;
    *(uint8_t*)0x7fff001fed64 = t245;
    *(uint8_t*)0x7fff001fed63 = t246;
    *(uint8_t*)0x7fff001fed62 = t247;
    *(uint8_t*)0x7fff001fed61 = t248;
    *(uint64_t*)0x7fff001fed60 = v17166;

    // 0x141b926e7: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t249;
    *(uint8_t*)0x7fff001fec66 = t250;
    *(uint8_t*)0x7fff001fec65 = t251;
    *(uint8_t*)0x7fff001fec64 = t252;
    *(uint8_t*)0x7fff001fec63 = t253;
    *(uint8_t*)0x7fff001fec62 = t254;
    *(uint8_t*)0x7fff001fec61 = t255;
    *(uint64_t*)0x7fff001fec60 = v17228;

    // 0x141b92797: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v17414;

    // 0x141b928e2: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v17812;

    // 0x141b92a2a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v18232;

    // 0x141b93246: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x1ff;

    // 0x141b93abc: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23193;

    // 0x141b93af5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23256;
```
