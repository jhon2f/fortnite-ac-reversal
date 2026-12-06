# Devirtualized pseudocode — chain bdll_1803f4617

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f4617` |
| seed | `0xa0acf982fa77efbd` |
| insns_emulated | `801` |
| expected_insns | `709` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 714 |
| raw mem_writes | 975 |
| stmts after lifting | 1689 |
| constant-only writes before fold | 1058 |
| constant-only writes after fold  | 1058 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 460 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v4199 ^ v4195)
    t2 = (v4201 * v4195)
    t3 = (v4212 >> 0x3c)
    t4 = (v4221 >> 0x20)
    t5 = (v4223 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
    t6 = (v4239 ^ v4237)
    t7 = (v4241 * v4237)
    t8 = (v4252 >> 0x3c)
    t9 = (v4261 >> 0x20)
   t10 = (v4263 >> (zext<64>(extract<7:0>(v4254)) & 0x3f))
   t11 = (v4230 ^ v4208)
   t12 = (v4277 * v4195)
   t13 = (v4270 ^ v4248)
   t14 = (v4288 * v4237)
   t15 = (v4284 ^ v4295)
   t16 = (v4306 ^ v4299)
   t17 = (v4317 ^ v4315)
   t18 = (v4319 * v4315)
   t19 = (v4330 >> 0x3c)
   t20 = (v4339 >> 0x20)
   t21 = (v4341 >> (zext<64>(extract<7:0>(v4332)) & 0x3f))
   t22 = (v4348 ^ v4326)
   t23 = (v4355 * v4315)
   t24 = (v4362 ^ v4295)
   t25 = (v4373 ^ v4366)
   t26 = (v4375 | v4308)
   t27 = concat(0x0, ((v4425 == 1) ? 0x1 : 0x0))
   t28 = (v4431 ^ v4429)
   t29 = (v4433 * v4429)
   t30 = (v4444 >> 0x3c)
   t31 = (v4453 >> 0x20)
   t32 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t33 = (v4462 ^ v4440)
   t34 = (v4476 * v4429)
   t35 = (v4483 ^ v4295)
   t36 = concat(0x0, ((v4509 == 1) ? 0x1 : 0x0))
   t37 = (v4197 ^ v4513)
   t38 = (v4515 * v4513)
   t39 = (v4526 >> 0x3c)
   t40 = (v4535 >> 0x20)
   t41 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t42 = (v4544 ^ v4522)
   t43 = (v4560 * v4513)
   t44 = (v4567 ^ v4295)
   t45 = (v4634 + v4586)
   t46 = (v5126 - v5128)
   t47 = (v5146 - v5148)
   t48 = (v5177 - v5164)
   t49 = (v5238 - v5128)
   t50 = (v5642 - v5624)
   t51 = (v5644 - v5447)
   t52 = (v5662 + v5660)
   t53 = (v5672 - v5674)
   t54 = (v5699 + v5634)
   t55 = (v5634 - v5674)
   t56 = (v5824 - v5624)
   t57 = (v5826 - v5456)
   t58 = (v5852 + v5850)
   t59 = (v5862 + v5834)
   t60 = (v6424 * v6422)
   t61 = (v6430 >> 0x20)
   t62 = (v6439 >> 0x3c)
   t63 = (v6432 >> (zext<64>(extract<7:0>(v6441)) & 0x3f))
   t64 = (v6448 ^ v6426)
   t65 = (v6455 * v6422)
   t66 = (v6462 ^ v6420)
   t67 = (v6473 * v6466)
   t68 = (v6479 ^ v6475)
   t69 = (v6466 * v6496)
   t70 = (v6502 ^ v6498)
   t71 = extract<63:0>(bvudiv(0x0, zext<?>(v6310)))
   t72 = extract<63:0>(bvurem(0x0, zext<?>(v6310)))
   t73 = extract<63:56>(v2059)
   t74 = extract<55:48>(v2059)
   t75 = extract<47:40>(v2059)
   t76 = extract<39:32>(v2059)
   t77 = extract<31:24>(v2059)
   t78 = extract<23:16>(v2059)
   t79 = extract<15:8>(v2059)
   t80 = extract<63:56>(v2050)
   t81 = extract<55:48>(v2050)
   t82 = extract<47:40>(v2050)
   t83 = extract<39:32>(v2050)
   t84 = extract<31:24>(v2050)
   t85 = extract<23:16>(v2050)
   t86 = extract<15:8>(v2050)
   t87 = extract<63:56>(v2056)
   t88 = extract<55:48>(v2056)
   t89 = extract<47:40>(v2056)
   t90 = extract<39:32>(v2056)
   t91 = extract<31:24>(v2056)
   t92 = extract<23:16>(v2056)
   t93 = extract<15:8>(v2056)
   t94 = extract<63:56>(v2048)
   t95 = extract<55:48>(v2048)
   t96 = extract<47:40>(v2048)
   t97 = extract<39:32>(v2048)
   t98 = extract<31:24>(v2048)
   t99 = extract<23:16>(v2048)
  t100 = extract<15:8>(v2048)
  t101 = extract<63:56>(v2049)
  t102 = extract<55:48>(v2049)
  t103 = extract<47:40>(v2049)
  t104 = extract<39:32>(v2049)
  t105 = extract<31:24>(v2049)
  t106 = extract<23:16>(v2049)
  t107 = extract<15:8>(v2049)
  t108 = extract<63:56>(v2055)
  t109 = extract<55:48>(v2055)
  t110 = extract<47:40>(v2055)
  t111 = extract<39:32>(v2055)
  t112 = extract<31:24>(v2055)
  t113 = extract<23:16>(v2055)
  t114 = extract<15:8>(v2055)
  t115 = extract<63:56>(v2054)
  t116 = extract<55:48>(v2054)
  t117 = extract<47:40>(v2054)
  t118 = extract<39:32>(v2054)
  t119 = extract<31:24>(v2054)
  t120 = extract<23:16>(v2054)
  t121 = extract<15:8>(v2054)
  t122 = extract<63:56>(v2051)
  t123 = extract<55:48>(v2051)
  t124 = extract<47:40>(v2051)
  t125 = extract<39:32>(v2051)
  t126 = extract<31:24>(v2051)
  t127 = extract<23:16>(v2051)
  t128 = extract<15:8>(v2051)
  t129 = extract<63:56>(v2247)
  t130 = extract<55:48>(v2247)
  t131 = extract<47:40>(v2247)
  t132 = extract<39:32>(v2247)
  t133 = extract<31:24>(v2247)
  t134 = extract<23:16>(v2247)
  t135 = extract<15:8>(v2247)
  t136 = extract<63:56>(v2058)
  t137 = extract<55:48>(v2058)
  t138 = extract<47:40>(v2058)
  t139 = extract<39:32>(v2058)
  t140 = extract<31:24>(v2058)
  t141 = extract<23:16>(v2058)
  t142 = extract<15:8>(v2058)
  t143 = extract<63:56>(v2053)
  t144 = extract<55:48>(v2053)
  t145 = extract<47:40>(v2053)
  t146 = extract<39:32>(v2053)
  t147 = extract<31:24>(v2053)
  t148 = extract<23:16>(v2053)
  t149 = extract<15:8>(v2053)
  t150 = extract<63:56>(v2057)
  t151 = extract<55:48>(v2057)
  t152 = extract<47:40>(v2057)
  t153 = extract<39:32>(v2057)
  t154 = extract<31:24>(v2057)
  t155 = extract<23:16>(v2057)
  t156 = extract<15:8>(v2057)
  t157 = extract<63:56>(v2805)
  t158 = extract<55:48>(v2805)
  t159 = extract<47:40>(v2805)
  t160 = extract<39:32>(v2805)
  t161 = extract<31:24>(v2805)
  t162 = extract<23:16>(v2805)
  t163 = extract<15:8>(v2805)
  t164 = extract<63:56>(v2818)
  t165 = extract<55:48>(v2818)
  t166 = extract<47:40>(v2818)
  t167 = extract<39:32>(v2818)
  t168 = extract<31:24>(v2818)
  t169 = extract<23:16>(v2818)
  t170 = extract<15:8>(v2818)
  t171 = extract<63:56>(v3054)
  t172 = extract<55:48>(v3054)
  t173 = extract<47:40>(v3054)
  t174 = extract<39:32>(v3054)
  t175 = extract<31:24>(v3054)
  t176 = extract<23:16>(v3054)
  t177 = extract<15:8>(v3054)
  t178 = extract<63:56>(v3101)
  t179 = extract<55:48>(v3101)
  t180 = extract<47:40>(v3101)
  t181 = extract<39:32>(v3101)
  t182 = extract<31:24>(v3101)
  t183 = extract<23:16>(v3101)
  t184 = extract<15:8>(v3101)
  t185 = extract<63:56>(v3114)
  t186 = extract<55:48>(v3114)
  t187 = extract<47:40>(v3114)
  t188 = extract<39:32>(v3114)
  t189 = extract<31:24>(v3114)
  t190 = extract<23:16>(v3114)
  t191 = extract<15:8>(v3114)
  t192 = extract<63:56>(v3127)
  t193 = extract<55:48>(v3127)
  t194 = extract<47:40>(v3127)
  t195 = extract<39:32>(v3127)
  t196 = extract<31:24>(v3127)
  t197 = extract<23:16>(v3127)
  t198 = extract<15:8>(v3127)
  t199 = extract<63:56>(v3153)
  t200 = extract<55:48>(v3153)
  t201 = extract<47:40>(v3153)
  t202 = extract<39:32>(v3153)
  t203 = extract<31:24>(v3153)
  t204 = extract<23:16>(v3153)
  t205 = extract<15:8>(v3153)
  t206 = extract<63:56>(v3166)
  t207 = extract<55:48>(v3166)
  t208 = extract<47:40>(v3166)
  t209 = extract<39:32>(v3166)
  t210 = extract<31:24>(v3166)
  t211 = extract<23:16>(v3166)
  t212 = extract<15:8>(v3166)
  t213 = extract<63:56>(v3192)
  t214 = extract<55:48>(v3192)
  t215 = extract<47:40>(v3192)
  t216 = extract<39:32>(v3192)
  t217 = extract<31:24>(v3192)
  t218 = extract<23:16>(v3192)
  t219 = extract<15:8>(v3192)
  t220 = (v4487 - v4494)
  t221 = extract<63:56>(v5590)
  t222 = extract<55:48>(v5590)
  t223 = extract<47:40>(v5590)
  t224 = extract<39:32>(v5590)
  t225 = extract<31:24>(v5590)
  t226 = extract<23:16>(v5590)
  t227 = extract<15:8>(v5590)
  t228 = extract<63:56>(v5793)
  t229 = extract<55:48>(v5793)
  t230 = extract<47:40>(v5793)
  t231 = extract<39:32>(v5793)
  t232 = extract<31:24>(v5793)
  t233 = extract<23:16>(v5793)
  t234 = extract<15:8>(v5793)
  t235 = extract<63:56>(v5888)
  t236 = extract<55:48>(v5888)
  t237 = extract<47:40>(v5888)
  t238 = extract<39:32>(v5888)
  t239 = extract<31:24>(v5888)
  t240 = extract<23:16>(v5888)
  t241 = extract<15:8>(v5888)
  t242 = extract<63:56>(v5703)
  t243 = extract<55:48>(v5703)
  t244 = extract<47:40>(v5703)
  t245 = extract<39:32>(v5703)
  t246 = extract<31:24>(v5703)
  t247 = extract<23:16>(v5703)
  t248 = extract<15:8>(v5703)
  t249 = extract<63:56>(v6346)
  t250 = extract<55:48>(v6346)
  t251 = extract<47:40>(v6346)
  t252 = extract<39:32>(v6346)
  t253 = extract<31:24>(v6346)
  t254 = extract<23:16>(v6346)
  t255 = extract<15:8>(v6346)
  t256 = extract<63:56>(v6304)
  t257 = extract<55:48>(v6304)
  t258 = extract<47:40>(v6304)
  t259 = extract<39:32>(v6304)
  t260 = extract<31:24>(v6304)
  t261 = extract<23:16>(v6304)
  t262 = extract<15:8>(v6304)
  t263 = extract<63:56>(v6338)
  t264 = extract<55:48>(v6338)
  t265 = extract<47:40>(v6338)
  t266 = extract<39:32>(v6338)
  t267 = extract<31:24>(v6338)
  t268 = extract<23:16>(v6338)
  t269 = extract<15:8>(v6338)
  t270 = (v6332 & v6481)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e126af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ade6b6: mov rbp, rsp
    rbp = v2770;

    // 0x180ade6c0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ade6c8: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ade6d1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ade6da: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180ade75c: add rcx, rsi
    rcx = v2835;

    // 0x180ade787: mov r11, r8
    r11 = v2997;

    // 0x180ade79a: sub rdi, rsi
    rdi = v3010;

    // 0x180ade7aa: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180ade7b2: add rcx, rsi
    rcx = v3038;

    // 0x180ade7b5: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180ade7c9: add rcx, r8
    rcx = v3046;

    // 0x180ade7d0: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180ade7df: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180ade7ee: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ade7fa: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180ade809: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180ade815: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180ade830: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180ade83f: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180ade887: add rcx, rsi
    rcx = v3222;

    // 0x180ade8b8: mov r12, r10
    r12 = v2831;

    // 0x180ade8c2: sub rsi, rdi
    rsi = v3333;

    // 0x180ade8d5: add rcx, rdi
    rcx = v3359;

    // 0x180ade8dc: add rcx, r8
    rcx = v3367;

    // 0x180ade8f7: mov r9, r13
    r9 = v3389;

    // 0x180ade8fa: xor r9, rsi
    r9 = v3391;

    // 0x180ade901: mov rcx, r9
    rcx = v3402;

    // 0x180ade908: mov r8, r9
    r8 = v3402;

    // 0x180ade91c: mov r11, r13
    r11 = v3389;

    // 0x180ade91f: xor r11, r10
    r11 = v3431;

    // 0x180ade926: mov rcx, r11
    rcx = v3442;

    // 0x180ade92d: mov rdi, r11
    rdi = v3442;

    // 0x180ade95f: mov r9, r13
    r9 = v3389;

    // 0x180ade962: xor r9, r8
    r9 = v3510;

    // 0x180ade969: mov rcx, r9
    rcx = v3521;

    // 0x180ade970: mov r10, r9
    r10 = v3521;

    // 0x180ade99b: mov r10, r13
    r10 = v3389;

    // 0x180ade99e: xor r10, r8
    r10 = v3577;

    // 0x180ade9a5: mov rcx, r10
    rcx = v3588;

    // 0x180ade9ac: mov r11, r10
    r11 = v3588;

    // 0x180ade9e1: mov r10, r13
    r10 = v3389;

    // 0x180ade9e4: xor r10, r9
    r10 = v3660;

    // 0x180ade9eb: mov rcx, r10
    rcx = v3671;

    // 0x180ade9f2: mov r11, r10
    r11 = v3671;

    // 0x180adea2c: mov r9, rbx
    r9 = v3205;

    // 0x180adea2f: xor r9, r8
    r9 = v3750;

    // 0x180adea36: mov rcx, r9
    rcx = v3761;

    // 0x180adea3d: mov rdi, r9
    rdi = v3761;

    // 0x180adea51: mov r11, rbx
    r11 = v3205;

    // 0x180adea54: xor r11, r10
    r11 = v3790;

    // 0x180adea5b: mov rcx, r11
    rcx = v3801;

    // 0x180adea62: mov r14, r11
    r14 = v3801;

    // 0x180adea94: mov r10, rbx
    r10 = v3205;

    // 0x180adea97: xor r10, r8
    r10 = v3868;

    // 0x180adea9e: mov rcx, r10
    rcx = v3879;

    // 0x180adeaa5: mov r11, r10
    r11 = v3879;

    // 0x180adeadd: sub r8, rsi
    r8 = v3959;

    // 0x180adeaf5: mov r11, rbx
    r11 = v3205;

    // 0x180adeaf8: xor r11, r10
    r11 = v3982;

    // 0x180adeaff: mov rcx, r11
    rcx = v3993;

    // 0x180adeb06: mov r14, r11
    r14 = v3993;

    // 0x180adeb31: mov rax, r9
    rax = v4064;

    // 0x180adeb3e: xor rbx, r9
    rbx = v4068;

    // 0x180adeb45: mov rcx, rbx
    rcx = v4077;

    // 0x180adeb4c: mov r10, rbx
    r10 = v4077;

    // 0x180adeb70: add r8, rsi
    r8 = v3935;

    // 0x180adeb73: mov rcx, r10
    rcx = v4137;

    // 0x180adeb76: sub rcx, r8
    rcx = v4163;

    // 0x180adeb8a: add r12, r8
    r12 = v4155;

    // 0x180adeb97: mov rax, qword ptr [rbp - 0x40]
    rax = v3127;

    // 0x180adeb9b: mov r9, rax
    r9 = v4197;

    // 0x180adeb9e: xor r9, r8
    r9 = t1;

    // 0x180adeba1: imul r9, r8
    r9 = t2;

    // 0x180adeba5: mov rcx, r9
    rcx = v4208;

    // 0x180adeba8: shr rcx, 0x3c
    rcx = t3;

    // 0x180adebac: mov rsi, r9
    rsi = v4208;

    // 0x180adebaf: shr rsi, 0x20
    rsi = t4;

    // 0x180adebb3: shr rsi, cl
    rsi = t5;

    // 0x180adebc0: mov r11, rax
    r11 = v4197;

    // 0x180adebc3: xor r11, r10
    r11 = t6;

    // 0x180adebc6: imul r11, r10
    r11 = t7;

    // 0x180adebca: mov rcx, r11
    rcx = v4248;

    // 0x180adebcd: shr rcx, 0x3c
    rcx = t8;

    // 0x180adebd1: mov rdi, r11
    rdi = v4248;

    // 0x180adebd4: shr rdi, 0x20
    rdi = t9;

    // 0x180adebd8: shr rdi, cl
    rdi = t10;

    // 0x180adebdb: xor rsi, r9
    rsi = t11;

    // 0x180adebde: imul rsi, r8
    rsi = t12;

    // 0x180adebe2: xor rdi, r11
    rdi = t13;

    // 0x180adebe5: imul rdi, r10
    rdi = t14;

    // 0x180adebe9: xor rsi, rdi
    rsi = t15;

    // 0x180adebf6: xor r8, rsi
    r8 = t16;

    // 0x180adec03: mov r9, rax
    r9 = v4197;

    // 0x180adec06: xor r9, rsi
    r9 = t17;

    // 0x180adec09: imul r9, rsi
    r9 = t18;

    // 0x180adec0d: mov rcx, r9
    rcx = v4326;

    // 0x180adec10: shr rcx, 0x3c
    rcx = t19;

    // 0x180adec14: mov r10, r9
    r10 = v4326;

    // 0x180adec17: shr r10, 0x20
    r10 = t20;

    // 0x180adec1b: shr r10, cl
    r10 = t21;

    // 0x180adec1e: xor r10, r9
    r10 = t22;

    // 0x180adec21: imul r10, rsi
    r10 = t23;

    // 0x180adec25: xor r10, rdi
    r10 = t24;

    // 0x180adec32: xor rcx, r10
    rcx = t25;

    // 0x180adec35: mov r14, qword ptr [rbp - 0x48]
    r14 = v2831;

    // 0x180adec49: sub rsi, r12
    rsi = v4393;

    // 0x180adec5b: or rcx, r8
    rcx = t26;

    // 0x180adec5e: sete r9b
    r9 = t27;

    // 0x180adec6c: mov r10, rax
    r10 = v4197;

    // 0x180adec6f: xor r10, r8
    r10 = t28;

    // 0x180adec72: imul r10, r8
    r10 = t29;

    // 0x180adec76: mov rcx, r10
    rcx = v4440;

    // 0x180adec79: shr rcx, 0x3c
    rcx = t30;

    // 0x180adec7d: mov r11, r10
    r11 = v4440;

    // 0x180adec80: shr r11, 0x20
    r11 = t31;

    // 0x180adec84: shr r11, cl
    r11 = t32;

    // 0x180adec8a: xor r11, r10
    r11 = t33;

    // 0x180adec8d: imul r11, r8
    r11 = t34;

    // 0x180adec91: xor r11, rdi
    r11 = t35;

    // 0x180adeca3: sete bl
    rbx = t36;

    // 0x180adecb0: xor rax, r11
    rax = t37;

    // 0x180adecb3: imul rax, r11
    rax = t38;

    // 0x180adecb7: mov rcx, rax
    rcx = v4522;

    // 0x180adecba: shr rcx, 0x3c
    rcx = t39;

    // 0x180adecbe: mov r8, rax
    r8 = v4522;

    // 0x180adecc1: shr r8, 0x20
    r8 = t40;

    // 0x180adecc5: shr r8, cl
    r8 = t41;

    // 0x180adecce: xor r8, rax
    r8 = t42;

    // 0x180adecd1: imul r8, r11
    r8 = t43;

    // 0x180adecd5: xor r8, rdi
    r8 = t44;

    // 0x180adecd8: sub r8, r12
    r8 = v4571;

    // 0x180adecdb: sub r8, rsi
    r8 = v4578;

    // 0x180adece8: mov r10, r13
    r10 = v3389;

    // 0x180adeceb: xor r10, r9
    r10 = v4594;

    // 0x180adecf2: mov rcx, r10
    rcx = v4605;

    // 0x180adecf9: mov rdi, r10
    rdi = v4605;

    // 0x180aded0d: add rdx, r8
    rdx = t45;

    // 0x180aded21: mov r9, r13
    r9 = v3389;

    // 0x180aded24: xor r9, r8
    r9 = v4655;

    // 0x180aded2b: mov rcx, r9
    rcx = v4666;

    // 0x180aded32: mov r11, r9
    r11 = v4666;

    // 0x180aded5d: mov r9, r13
    r9 = v3389;

    // 0x180aded60: mov r15, r13
    r15 = v3389;

    // 0x180aded63: xor r9, r8
    r9 = v4722;

    // 0x180aded6a: mov rcx, r9
    rcx = v4735;

    // 0x180aded71: mov r11, r9
    r11 = v4735;

    // 0x180aded99: mov r13, qword ptr [rbp - 8]
    r13 = v2999;

    // 0x180adeda4: add r8, r12
    r8 = v4187;

    // 0x180adedb1: sub r9, r8
    r9 = v4816;

    // 0x180adedd1: mov r14, r15
    r14 = v4726;

    // 0x180adedd4: mov rax, r15
    rax = v4726;

    // 0x180adedde: xor r14, r11
    r14 = v4852;

    // 0x180adede5: mov rcx, r14
    rcx = v4876;

    // 0x180adedec: mov r15, r14
    r15 = v4876;

    // 0x180adee2f: mov r14, rax
    r14 = v4856;

    // 0x180adee32: xor r14, r10
    r14 = v4964;

    // 0x180adee39: mov rcx, r14
    rcx = v4975;

    // 0x180adee40: mov rax, r14
    rax = v4975;

    // 0x180adee5b: mov rcx, rax
    rcx = v5015;

    // 0x180adee5e: sub rcx, r12
    rcx = v5033;

    // 0x180adee61: sub rcx, rsi
    rcx = v5035;

    // 0x180adee64: sub rcx, rdx
    rcx = v5043;

    // 0x180adee67: sub rcx, r9
    rcx = v5051;

    // 0x180adee77: add r8, qword ptr [rbp - 0x70]
    r8 = v2792;

    // 0x180adee7b: add r8, r9
    r8 = v5077;

    // 0x180adee8f: add rcx, rax
    rcx = v5095;

    // 0x180adee96: mov r13, qword ptr [rbp - 0x10]
    r13 = v2818;

    // 0x180adee9a: mov r15, qword ptr [rbp - 0x40]
    r15 = v3127;

    // 0x180adee9e: sub r13, r15
    r13 = t46;

    // 0x180adeea1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3732;

    // 0x180adeea5: mov rax, rdi
    rax = v5138;

    // 0x180adeeac: mov r10, qword ptr [rbp - 0x28]
    r10 = v3153;

    // 0x180adeeb0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3179;

    // 0x180adeeb4: sub r10, rdx
    r10 = t47;

    // 0x180adeeb7: mov r14, rdi
    r14 = v5138;

    // 0x180adeebe: lea r8, [rdx + r14]
    r8 = v5148;

    // 0x180adeec6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x180adeeca: sub rcx, r8
    rcx = t48;

    // 0x180adeecd: mov r11, qword ptr [rbp - 0x60]
    r11 = v3941;

    // 0x180adeed9: add r14, rcx
    r14 = v5189;

    // 0x180adeedc: sub r10, r14
    r10 = v5150;

    // 0x180adeee2: mov r8, r14
    r8 = v5220;

    // 0x180adeee8: mov rcx, rdx
    rcx = v5148;

    // 0x180adeeeb: sub rcx, r15
    rcx = t49;

    // 0x180adeeee: sub rcx, rax
    rcx = v5240;

    // 0x180adeef5: add rcx, rax
    rcx = v5142;

    // 0x180adef10: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x180adef14: lea r9, [rdx + rdi]
    r9 = v5274;

    // 0x180adef20: sub rdx, r9
    rdx = v5270;

    // 0x180adef2d: add rax, rdx
    rax = v5303;

    // 0x180adef30: mov r11, qword ptr [rbp - 0x68]
    r11 = v4108;

    // 0x180adef3f: sub rdx, rax
    rdx = v5295;

    // 0x180adef4c: add r9, rdx
    r9 = v5338;

    // 0x180adef4f: mov rax, qword ptr [rbp - 0xa0]
    rax = v4403;

    // 0x180adef5e: sub rdx, r9
    rdx = v5330;

    // 0x180adef61: add rdi, rdx
    rdi = v5274;

    // 0x180adef6c: or rbx, rax
    rbx = v5348;

    // 0x180adef6f: mov rax, r15
    rax = v5128;

    // 0x180adef72: add rax, rcx
    rax = v5403;

    // 0x180adef75: sub r13, rcx
    r13 = v5130;

    // 0x180adef7c: add rax, r13
    rax = v5405;

    // 0x180adef7f: mov rdi, rax
    rdi = v5425;

    // 0x180adef82: add r13, rcx
    r13 = v5260;

    // 0x180adef8f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2831;

    // 0x180adefba: or rsi, qword ptr [rbp - 0xe8]
    rsi = v2859;

    // 0x180adefc4: mov rcx, r10
    rcx = v5212;

    // 0x180adefcf: sub r8, rcx
    r8 = v5490;

    // 0x180adefdf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4826;

    // 0x180adefe3: or rsi, rcx
    rsi = v5483;

    // 0x180adefe6: or rsi, r11
    rsi = v5535;

    // 0x180adefe9: or rsi, rbx
    rsi = v5542;

    // 0x180adeff0: mov r11, rbx
    r11 = v5396;

    // 0x180adeff3: or r11, rcx
    r11 = v5533;

    // 0x180adeff6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4946;

    // 0x180adeffa: or r11, rcx
    r11 = v5569;

    // 0x180adf004: add r13, rdi
    r13 = v5433;

    // 0x180adf007: mov rdi, qword ptr [rbp - 8]
    rdi = v5107;

    // 0x180adf01e: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3140;

    // 0x180adf02b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3166;

    // 0x180adf032: sub rdi, r13
    rdi = t50;

    // 0x180adf035: sub rdi, rax
    rdi = t51;

    // 0x180adf038: mov rax, rdi
    rax = v5652;

    // 0x180adf045: add rdi, rax
    rdi = t52;

    // 0x180adf048: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3054;

    // 0x180adf04f: mov rax, qword ptr [rbp - 0xc0]
    rax = v3192;

    // 0x180adf056: sub r10, rax
    r10 = t53;

    // 0x180adf059: mov r12, qword ptr [rbp - 0x58]
    r12 = v3732;

    // 0x180adf05d: mov rbx, r12
    rbx = v5684;

    // 0x180adf064: or rsi, rcx
    rsi = v5549;

    // 0x180adf067: imul rdi, rsi
    rdi = v5664;

    // 0x180adf06b: add rdi, r8
    rdi = t54;

    // 0x180adf06e: sub r8, rax
    r8 = t55;

    // 0x180adf071: sub r8, rbx
    r8 = v5711;

    // 0x180adf074: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3941;

    // 0x180adf07c: add r8, rbx
    r8 = v5688;

    // 0x180adf07f: add rax, r8
    rax = v5674;

    // 0x180adf082: mov rbx, r10
    rbx = v5676;

    // 0x180adf085: sub rbx, r8
    rbx = v5749;

    // 0x180adf088: mov r10, qword ptr [rbp - 0x68]
    r10 = v4108;

    // 0x180adf090: add rax, rbx
    rax = v5741;

    // 0x180adf093: add rbx, r8
    rbx = v5733;

    // 0x180adf09d: add rbx, rax
    rbx = v5765;

    // 0x180adf0a0: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x180adf0b5: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3114;

    // 0x180adf0bc: sub rbx, r13
    rbx = t56;

    // 0x180adf0c2: sub rbx, r9
    rbx = t57;

    // 0x180adf0c5: mov r9, rbx
    r9 = v5842;

    // 0x180adf0d2: add rbx, r9
    rbx = t58;

    // 0x180adf0d5: imul rbx, rsi
    rbx = v5854;

    // 0x180adf0e7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3101;

    // 0x180adf0ee: mov rax, qword ptr [rbp - 0x98]
    rax = v4726;

    // 0x180adf0f5: sub r9, rax
    r9 = v5872;

    // 0x180adf0fc: add rbx, r8
    rbx = t59;

    // 0x180adf0ff: sub r8, rax
    r8 = v5834;

    // 0x180adf102: sub r8, r12
    r8 = v5896;

    // 0x180adf109: add r8, r12
    r8 = v5884;

    // 0x180adf10c: sub r9, r8
    r9 = v5876;

    // 0x180adf113: add rax, r8
    rax = v5916;

    // 0x180adf116: add rax, r9
    rax = v5932;

    // 0x180adf119: add r9, r8
    r9 = v5916;

    // 0x180adf123: add r9, rax
    r9 = v5944;

    // 0x180adf126: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x180adf13a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4137;

    // 0x180adf141: mov rax, qword ptr [rbp - 0x90]
    rax = v5015;

    // 0x180adf158: mov r10, qword ptr [rbp - 0x78]
    r10 = v5381;

    // 0x180adf15c: sub rdx, r10
    rdx = v5365;

    // 0x180adf169: add rcx, rdx
    rcx = v6036;

    // 0x180adf16c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4826;

    // 0x180adf174: sub rdx, rcx
    rdx = v6028;

    // 0x180adf181: add r11, rdx
    r11 = v6060;

    // 0x180adf184: mov rax, qword ptr [rbp - 0x38]
    rax = v4946;

    // 0x180adf190: or rax, rbx
    rax = v6046;

    // 0x180adf193: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5500;

    // 0x180adf197: sub r14, rdx
    r14 = v5220;

    // 0x180adf19a: sub r14, r15
    r14 = v6089;

    // 0x180adf1a1: mov rax, qword ptr [rbp - 0x30]
    rax = v5189;

    // 0x180adf1a5: add rax, qword ptr [rbp - 0x10]
    rax = v5164;

    // 0x180adf1a9: add rax, rdx
    rax = v6111;

    // 0x180adf1ac: add rax, r15
    rax = v6119;

    // 0x180adf1af: add rax, r14
    rax = v6127;

    // 0x180adf1c2: mov rdx, r9
    rdx = v6004;

    // 0x180adf1d6: add rax, r8
    rax = v6177;

    // 0x180adf1e1: add rsi, qword ptr [rbp - 0xe0]
    rsi = v3036;

    // 0x180adf1e8: add rsi, qword ptr [rbp - 0x18]
    rsi = v6204;

    // 0x180adf1ec: add rsi, qword ptr [rbp - 0x88]
    rsi = v6212;

    // 0x180adf1f3: add rsi, qword ptr [rbp - 0x80]
    rsi = v6220;

    // 0x180adf1f7: add rsi, r10
    rsi = v6228;

    // 0x180adf1fa: add rsi, rcx
    rsi = v6236;

    // 0x180adf1fd: add rsi, r11
    rsi = v6244;

    // 0x180adf218: pop rbp
    rbp = v2057;

    // 0x1803f5992: mov rsp, r12
    rsp = v5980;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5590;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5793;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5972;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5888;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6135;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5703;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6320;

    // 0x18014a178: mov rax, rcx
    rax = v6318;

    // 0x18014a185: mov rsi, rcx
    rsi = v6318;

    // 0x18014a188: imul rsi, r11
    rsi = t60;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6426;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t61;

    // 0x18014a193: mov rcx, rsi
    rcx = v6426;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t62;

    // 0x18014a19a: shr rdx, cl
    rdx = t63;

    // 0x18014a19d: xor rdx, rsi
    rdx = t64;

    // 0x18014a1a0: imul rdx, r11
    rdx = t65;

    // 0x18014a1a4: xor rdx, rax
    rdx = t66;

    // 0x18014a1b1: imul rax, rdx
    rax = t67;

    // 0x18014a1bf: xor rcx, rax
    rcx = t68;

    // 0x18014a1d1: imul rdx, rax
    rdx = t69;

    // 0x18014a1df: xor rsi, rdx
    rsi = t70;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6481;

    // 0x18014a1ea: mov rax, r11
    rax = v6511;

    // 0x18014a1f0: div r8
    rax = t71;
    rdx = t72;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t73;
    *(uint8_t*)0x7fff001fee4e = t74;
    *(uint8_t*)0x7fff001fee4d = t75;
    *(uint8_t*)0x7fff001fee4c = t76;
    *(uint8_t*)0x7fff001fee4b = t77;
    *(uint8_t*)0x7fff001fee4a = t78;
    *(uint8_t*)0x7fff001fee49 = t79;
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
    *(uint8_t*)0x7fff001fee7f = t80;
    *(uint8_t*)0x7fff001fee7e = t81;
    *(uint8_t*)0x7fff001fee7d = t82;
    *(uint8_t*)0x7fff001fee7c = t83;
    *(uint8_t*)0x7fff001fee7b = t84;
    *(uint8_t*)0x7fff001fee7a = t85;
    *(uint8_t*)0x7fff001fee79 = t86;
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
    *(uint8_t*)0x7fff001fee27 = t87;
    *(uint8_t*)0x7fff001fee26 = t88;
    *(uint8_t*)0x7fff001fee25 = t89;
    *(uint8_t*)0x7fff001fee24 = t90;
    *(uint8_t*)0x7fff001fee23 = t91;
    *(uint8_t*)0x7fff001fee22 = t92;
    *(uint8_t*)0x7fff001fee21 = t93;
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
    *(uint8_t*)0x7fff001feebf = t94;
    *(uint8_t*)0x7fff001feebe = t95;
    *(uint8_t*)0x7fff001feebd = t96;
    *(uint8_t*)0x7fff001feebc = t97;
    *(uint8_t*)0x7fff001feebb = t98;
    *(uint8_t*)0x7fff001feeba = t99;
    *(uint8_t*)0x7fff001feeb9 = t100;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t101;
    *(uint8_t*)0x7fff001feec6 = t102;
    *(uint8_t*)0x7fff001feec5 = t103;
    *(uint8_t*)0x7fff001feec4 = t104;
    *(uint8_t*)0x7fff001feec3 = t105;
    *(uint8_t*)0x7fff001feec2 = t106;
    *(uint8_t*)0x7fff001feec1 = t107;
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
    *(uint8_t*)0x7fff001feee7 = t108;
    *(uint8_t*)0x7fff001feee6 = t109;
    *(uint8_t*)0x7fff001feee5 = t110;
    *(uint8_t*)0x7fff001feee4 = t111;
    *(uint8_t*)0x7fff001feee3 = t112;
    *(uint8_t*)0x7fff001feee2 = t113;
    *(uint8_t*)0x7fff001feee1 = t114;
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
    *(uint8_t*)0x7fff001feeff = t115;
    *(uint8_t*)0x7fff001feefe = t116;
    *(uint8_t*)0x7fff001feefd = t117;
    *(uint8_t*)0x7fff001feefc = t118;
    *(uint8_t*)0x7fff001feefb = t119;
    *(uint8_t*)0x7fff001feefa = t120;
    *(uint8_t*)0x7fff001feef9 = t121;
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
    *(uint8_t*)0x7fff001fef0f = t122;
    *(uint8_t*)0x7fff001fef0e = t123;
    *(uint8_t*)0x7fff001fef0d = t124;
    *(uint8_t*)0x7fff001fef0c = t125;
    *(uint8_t*)0x7fff001fef0b = t126;
    *(uint8_t*)0x7fff001fef0a = t127;
    *(uint8_t*)0x7fff001fef09 = t128;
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
    *(uint8_t*)0x7fff001fef37 = t129;
    *(uint8_t*)0x7fff001fef36 = t130;
    *(uint8_t*)0x7fff001fef35 = t131;
    *(uint8_t*)0x7fff001fef34 = t132;
    *(uint8_t*)0x7fff001fef33 = t133;
    *(uint8_t*)0x7fff001fef32 = t134;
    *(uint8_t*)0x7fff001fef31 = t135;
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
    *(uint8_t*)0x7fff001fef67 = t136;
    *(uint8_t*)0x7fff001fef66 = t137;
    *(uint8_t*)0x7fff001fef65 = t138;
    *(uint8_t*)0x7fff001fef64 = t139;
    *(uint8_t*)0x7fff001fef63 = t140;
    *(uint8_t*)0x7fff001fef62 = t141;
    *(uint8_t*)0x7fff001fef61 = t142;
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
    *(uint8_t*)0x7fff001fef7f = t143;
    *(uint8_t*)0x7fff001fef7e = t144;
    *(uint8_t*)0x7fff001fef7d = t145;
    *(uint8_t*)0x7fff001fef7c = t146;
    *(uint8_t*)0x7fff001fef7b = t147;
    *(uint8_t*)0x7fff001fef7a = t148;
    *(uint8_t*)0x7fff001fef79 = t149;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t150;
    *(uint8_t*)0x7fff001fefbe = t151;
    *(uint8_t*)0x7fff001fefbd = t152;
    *(uint8_t*)0x7fff001fefbc = t153;
    *(uint8_t*)0x7fff001fefbb = t154;
    *(uint8_t*)0x7fff001fefba = t155;
    *(uint8_t*)0x7fff001fefb9 = t156;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f462e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e126c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e126d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ade6b5: push rbp
    *(uint8_t*)0x7fff001fee37 = t150;
    *(uint8_t*)0x7fff001fee36 = t151;
    *(uint8_t*)0x7fff001fee35 = t152;
    *(uint8_t*)0x7fff001fee34 = t153;
    *(uint8_t*)0x7fff001fee33 = t154;
    *(uint8_t*)0x7fff001fee32 = t155;
    *(uint8_t*)0x7fff001fee31 = t156;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ade6c4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa7;
    *(uint8_t*)0x7fff001fedc6 = 0x8b;
    *(uint8_t*)0x7fff001fedc5 = 0x41;
    *(uint8_t*)0x7fff001fedc4 = 0xcd;
    *(uint8_t*)0x7fff001fedc3 = 0x73;
    *(uint8_t*)0x7fff001fedc2 = 0xf2;
    *(uint8_t*)0x7fff001fedc1 = 0x33;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x180ade6cd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t157;
    *(uint8_t*)0x7fff001fee06 = t158;
    *(uint8_t*)0x7fff001fee05 = t159;
    *(uint8_t*)0x7fff001fee04 = t160;
    *(uint8_t*)0x7fff001fee03 = t161;
    *(uint8_t*)0x7fff001fee02 = t162;
    *(uint8_t*)0x7fff001fee01 = t163;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x180ade6d6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x180ade6fb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd2362789cf020239;

    // 0x180ade701: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2859;

    // 0x180ade714: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd2362789cf02023a;

    // 0x180ade748: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x7ae545ac03d87cc8;

    // 0x180ade780: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x60620feb411af678;

    // 0x180ade7ba: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t171;
    *(uint8_t*)0x7fff001fed6e = t172;
    *(uint8_t*)0x7fff001fed6d = t173;
    *(uint8_t*)0x7fff001fed6c = t174;
    *(uint8_t*)0x7fff001fed6b = t175;
    *(uint8_t*)0x7fff001fed6a = t176;
    *(uint8_t*)0x7fff001fed69 = t177;
    *(uint64_t*)0x7fff001fed68 = v3054;

    // 0x180ade7c5: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2999;

    // 0x180ade7cc: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x180ade7d8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t178;
    *(uint8_t*)0x7fff001fed5e = t179;
    *(uint8_t*)0x7fff001fed5d = t180;
    *(uint8_t*)0x7fff001fed5c = t181;
    *(uint8_t*)0x7fff001fed5b = t182;
    *(uint8_t*)0x7fff001fed5a = t183;
    *(uint8_t*)0x7fff001fed59 = t184;
    *(uint64_t*)0x7fff001fed58 = v3101;

    // 0x180ade7e7: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t185;
    *(uint8_t*)0x7fff001fed66 = t186;
    *(uint8_t*)0x7fff001fed65 = t187;
    *(uint8_t*)0x7fff001fed64 = t188;
    *(uint8_t*)0x7fff001fed63 = t189;
    *(uint8_t*)0x7fff001fed62 = t190;
    *(uint8_t*)0x7fff001fed61 = t191;
    *(uint64_t*)0x7fff001fed60 = v3114;

    // 0x180ade7f6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t192;
    *(uint8_t*)0x7fff001fedf6 = t193;
    *(uint8_t*)0x7fff001fedf5 = t194;
    *(uint8_t*)0x7fff001fedf4 = t195;
    *(uint8_t*)0x7fff001fedf3 = t196;
    *(uint8_t*)0x7fff001fedf2 = t197;
    *(uint8_t*)0x7fff001fedf1 = t198;
    *(uint64_t*)0x7fff001fedf0 = v3127;

    // 0x180ade802: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3140;

    // 0x180ade811: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t199;
    *(uint8_t*)0x7fff001fee0e = t200;
    *(uint8_t*)0x7fff001fee0d = t201;
    *(uint8_t*)0x7fff001fee0c = t202;
    *(uint8_t*)0x7fff001fee0b = t203;
    *(uint8_t*)0x7fff001fee0a = t204;
    *(uint8_t*)0x7fff001fee09 = t205;
    *(uint64_t*)0x7fff001fee08 = v3153;

    // 0x180ade81d: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t206;
    *(uint8_t*)0x7fff001fed86 = t207;
    *(uint8_t*)0x7fff001fed85 = t208;
    *(uint8_t*)0x7fff001fed84 = t209;
    *(uint8_t*)0x7fff001fed83 = t210;
    *(uint8_t*)0x7fff001fed82 = t211;
    *(uint8_t*)0x7fff001fed81 = t212;
    *(uint64_t*)0x7fff001fed80 = v3166;

    // 0x180ade82c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3179;

    // 0x180ade838: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t213;
    *(uint8_t*)0x7fff001fed76 = t214;
    *(uint8_t*)0x7fff001fed75 = t215;
    *(uint8_t*)0x7fff001fed74 = t216;
    *(uint8_t*)0x7fff001fed73 = t217;
    *(uint8_t*)0x7fff001fed72 = t218;
    *(uint8_t*)0x7fff001fed71 = t219;
    *(uint64_t*)0x7fff001fed70 = v3192;

    // 0x180ade851: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x180320cdf = 0x0;
    *(uint8_t*)0x180320cde = 0x0;
    *(uint8_t*)0x180320cdd = 0x0;
    *(uint8_t*)0x180320cdc = 0x0;
    *(uint8_t*)0x180320cdb = 0x0;
    *(uint8_t*)0x180320cda = 0x0;
    *(uint8_t*)0x180320cd9 = 0x0;
    *(uint64_t*)0x180320cd8 = v3205;

    // 0x180ade86c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v3036;

    // 0x180ade8bb: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x2f;
    *(uint8_t*)0x7fff001fedee = 0x10;
    *(uint8_t*)0x7fff001feded = 0x29;
    *(uint8_t*)0x7fff001fedec = 0xd;
    *(uint8_t*)0x7fff001fedeb = 0xaa;
    *(uint8_t*)0x7fff001fedea = 0xdd;
    *(uint8_t*)0x7fff001fede9 = 0xae;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x180adea10: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbfccdad038774c9;

    // 0x180adea1e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3732;

    // 0x180adeacf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3941;

    // 0x180adeb2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x30b80ed421197c12;

    // 0x180adeb5b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4108;

    // 0x180adeb69: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x3a;
    *(uint8_t*)0x7fff001fed8e = 0xc;
    *(uint8_t*)0x7fff001fed8d = 0xb;
    *(uint8_t*)0x7fff001fed8c = 0x17;
    *(uint8_t*)0x7fff001fed8b = 0x87;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0x9e;
    *(uint64_t*)0x7fff001fed88 = v4137;

    // 0x180adec50: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4403;

    // 0x180adeca0: cmp r11, rcx
    *(bytes<0>*)<sym> = t220;

    // 0x180adedb8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4826;

    // 0x180adedd7: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4726;

    // 0x180adee0d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc06cac08ce24898e;

    // 0x180adee21: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4946;

    // 0x180adee54: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xa4;
    *(uint8_t*)0x7fff001feda6 = 0xa0;
    *(uint8_t*)0x7fff001feda5 = 0x10;
    *(uint8_t*)0x7fff001feda4 = 0xf6;
    *(uint8_t*)0x7fff001feda3 = 0x55;
    *(uint8_t*)0x7fff001feda2 = 0x6a;
    *(uint8_t*)0x7fff001feda1 = 0x3e;
    *(uint64_t*)0x7fff001feda0 = v5015;

    // 0x180adee92: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x55;
    *(uint8_t*)0x7fff001fee2e = 0xa4;
    *(uint8_t*)0x7fff001fee2d = 0x9b;
    *(uint8_t*)0x7fff001fee2c = 0x66;
    *(uint8_t*)0x7fff001fee2b = 0xfc;
    *(uint8_t*)0x7fff001fee2a = 0x8f;
    *(uint8_t*)0x7fff001fee29 = 0x6d;
    *(uint64_t*)0x7fff001fee28 = v5107;

    // 0x180adeec2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v5164;

    // 0x180adeed5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5189;

    // 0x180adef1c: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5280;

    // 0x180adef38: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5315;

    // 0x180adef5a: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5350;

    // 0x180adef68: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5381;

    // 0x180adefcb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5500;

    // 0x180adf00b: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x55;
    *(uint8_t*)0x7fff001fee46 = 0xa4;
    *(uint8_t*)0x7fff001fee45 = 0x9b;
    *(uint8_t*)0x7fff001fee44 = 0x66;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0x8f;
    *(uint8_t*)0x7fff001fee41 = 0x6d;
    *(uint64_t*)0x7fff001fee40 = v5598;

    // 0x180adf00f: mov qword ptr [r12 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t221;
    *(uint8_t*)0x7fff001fee7e = t222;
    *(uint8_t*)0x7fff001fee7d = t223;
    *(uint8_t*)0x7fff001fee7c = t224;
    *(uint8_t*)0x7fff001fee7b = t225;
    *(uint8_t*)0x7fff001fee7a = t226;
    *(uint8_t*)0x7fff001fee79 = t227;
    *(uint64_t*)0x7fff001fee78 = v5590;

    // 0x180adf0a4: mov qword ptr [rax + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t228;
    *(uint8_t*)0x7fff001feebe = t229;
    *(uint8_t*)0x7fff001feebd = t230;
    *(uint8_t*)0x7fff001feebc = t231;
    *(uint8_t*)0x7fff001feebb = t232;
    *(uint8_t*)0x7fff001feeba = t233;
    *(uint8_t*)0x7fff001feeb9 = t234;
    *(uint64_t*)0x7fff001feeb8 = v5793;

    // 0x180adf12a: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5972;

    // 0x180adf132: mov qword ptr [r12 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t235;
    *(uint8_t*)0x7fff001feee6 = t236;
    *(uint8_t*)0x7fff001feee5 = t237;
    *(uint8_t*)0x7fff001feee4 = t238;
    *(uint8_t*)0x7fff001feee3 = t239;
    *(uint8_t*)0x7fff001feee2 = t240;
    *(uint8_t*)0x7fff001feee1 = t241;
    *(uint64_t*)0x7fff001feee0 = v5888;

    // 0x180adf1b2: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6135;

    // 0x180adf1ba: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t242;
    *(uint8_t*)0x7fff001fef36 = t243;
    *(uint8_t*)0x7fff001fef35 = t244;
    *(uint8_t*)0x7fff001fef34 = t245;
    *(uint8_t*)0x7fff001fef33 = t246;
    *(uint8_t*)0x7fff001fef32 = t247;
    *(uint8_t*)0x7fff001fef31 = t248;
    *(uint64_t*)0x7fff001fef30 = v5703;

    // 0x180adf1d9: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0xec;
    *(uint8_t*)0x7fff001fefdd = 0x79;
    *(uint8_t*)0x7fff001fefdc = 0x9;
    *(uint8_t*)0x7fff001fefdb = 0x61;
    *(uint8_t*)0x7fff001fefda = 0xe5;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v6185;

    // 0x1803f5995: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1803f599a;

    // 0x1803f59a2: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1803f59a7;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t249;
    *(uint8_t*)0x7fff001feff6 = t250;
    *(uint8_t*)0x7fff001feff5 = t251;
    *(uint8_t*)0x7fff001feff4 = t252;
    *(uint8_t*)0x7fff001feff3 = t253;
    *(uint8_t*)0x7fff001feff2 = t254;
    *(uint8_t*)0x7fff001feff1 = t255;
    *(uint64_t*)0x7fff001feff0 = v6346;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t256;
    *(uint8_t*)0x7fff001fefee = t257;
    *(uint8_t*)0x7fff001fefed = t258;
    *(uint8_t*)0x7fff001fefec = t259;
    *(uint8_t*)0x7fff001fefeb = t260;
    *(uint8_t*)0x7fff001fefea = t261;
    *(uint8_t*)0x7fff001fefe9 = t262;
    *(uint64_t*)0x7fff001fefe8 = v6304;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t263;
    *(uint8_t*)0x7fff001fefe6 = t264;
    *(uint8_t*)0x7fff001fefe5 = t265;
    *(uint8_t*)0x7fff001fefe4 = t266;
    *(uint8_t*)0x7fff001fefe3 = t267;
    *(uint8_t*)0x7fff001fefe2 = t268;
    *(uint8_t*)0x7fff001fefe1 = t269;
    *(uint64_t*)0x7fff001fefe0 = v6338;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6332;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t270;
```
