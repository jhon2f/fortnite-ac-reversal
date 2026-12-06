# Devirtualized pseudocode — chain driver_1403af339

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403af339` |
| seed | `0x125f0eead371ff05` |
| insns_emulated | `4000` |
| expected_insns | `1106` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd9684` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1033 |
| raw mem_writes | 6878 |
| stmts after lifting | 7911 |
| constant-only writes before fold | 7191 |
| constant-only writes after fold  | 7191 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 6428 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd9686
```

## CSE common sub-expressions

```
    t1 = (v5554 ^ v5550)
    t2 = (v5556 * v5550)
    t3 = (v5567 >> 0x3c)
    t4 = (v5576 >> 0x20)
    t5 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
    t6 = (v5585 ^ v5563)
    t7 = (v5600 * v5550)
    t8 = (v5613 ^ v5611)
    t9 = (v5617 * v5611)
   t10 = (v5628 >> 0x3c)
   t11 = (v5637 >> 0x20)
   t12 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
   t13 = (v5646 ^ v5624)
   t14 = (v5653 * v5611)
   t15 = (v5660 ^ v5607)
   t16 = concat(0x0, ((v5747 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v5751)
   t18 = (v5763 ^ v5761)
   t19 = (v5765 * v5761)
   t20 = (v5776 >> 0x3c)
   t21 = (v5785 >> 0x20)
   t22 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
   t23 = (v5794 ^ v5772)
   t24 = (v5801 * v5761)
   t25 = (v5808 ^ v5607)
   t26 = concat(0x0, ((v5834 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v5838)
   t28 = (v5850 ^ v5848)
   t29 = (v5854 * v5848)
   t30 = (v5865 >> 0x3c)
   t31 = (v5874 >> 0x20)
   t32 = (v5876 >> (zext<64>(extract<7:0>(v5867)) & 0x3f))
   t33 = (v5883 ^ v5861)
   t34 = (v5890 * v5848)
   t35 = (v5897 ^ v5607)
   t36 = concat(0x0, ((v5923 == 1) ? 0x1 : 0x0))
   t37 = (v5936 ^ v5934)
   t38 = (v5938 * v5934)
   t39 = (v5949 >> 0x3c)
   t40 = (v5958 >> 0x20)
   t41 = (v5960 >> (zext<64>(extract<7:0>(v5951)) & 0x3f))
   t42 = concat(extract<63:8>(v5974), (((v5834 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)))
   t43 = zext<?>(v5983)
   t44 = zext<?>(v5994)
   t45 = (v5967 ^ v5945)
   t46 = (v6017 * v5934)
   t47 = (v6024 ^ v5607)
   t48 = (v6106 + v6056)
   t49 = (v6780 & v6704)
   t50 = (v6782 + v6782)
   t51 = (v6797 + v6704)
   t52 = (v6799 - v6789)
   t53 = (v6817 - v6819)
   t54 = (v6835 & v6837)
   t55 = (v6807 & v6837)
   t56 = (v6853 >> 0x29)
   t57 = (v6862 >> 0x28)
   t58 = zext<?>(v6871)
   t59 = zext<?>(v6887)
   t60 = (v6809 & v6837)
   t61 = zext<?>(v6911)
   t62 = zext<?>(v6937)
   t63 = (v6938 << 0x29)
   t64 = (v6896 - v6819)
   t65 = (v6953 + v6946)
   t66 = (v7034 - v6704)
   t67 = concat(extract<63:8>(v6993), 0x1)
   t68 = concat(extract<63:8>(v6993), 0x9)
   t69 = (v7071 + v6704)
   t70 = (v7500 - v7496)
   t71 = (v7516 + v7508)
   t72 = (v7346 - v7496)
   t73 = zext<?>(v7738)
   t74 = zext<?>(v7741)
   t75 = zext<?>(v7758)
   t76 = (v7797 + v6028)
   t77 = zext<?>(v7909)
   t78 = zext<?>(v7912)
   t79 = (v7805 >> 0x20)
   t80 = zext<?>(v7959)
   t81 = extract<63:56>(v2048)
   t82 = extract<55:48>(v2048)
   t83 = extract<47:40>(v2048)
   t84 = extract<39:32>(v2048)
   t85 = extract<31:24>(v2048)
   t86 = extract<23:16>(v2048)
   t87 = extract<15:8>(v2048)
   t88 = extract<63:56>(v2050)
   t89 = extract<55:48>(v2050)
   t90 = extract<47:40>(v2050)
   t91 = extract<39:32>(v2050)
   t92 = extract<31:24>(v2050)
   t93 = extract<23:16>(v2050)
   t94 = extract<15:8>(v2050)
   t95 = extract<63:56>(v2054)
   t96 = extract<55:48>(v2054)
   t97 = extract<47:40>(v2054)
   t98 = extract<39:32>(v2054)
   t99 = extract<31:24>(v2054)
  t100 = extract<23:16>(v2054)
  t101 = extract<15:8>(v2054)
  t102 = extract<63:56>(v2058)
  t103 = extract<55:48>(v2058)
  t104 = extract<47:40>(v2058)
  t105 = extract<39:32>(v2058)
  t106 = extract<31:24>(v2058)
  t107 = extract<23:16>(v2058)
  t108 = extract<15:8>(v2058)
  t109 = extract<63:56>(v2056)
  t110 = extract<55:48>(v2056)
  t111 = extract<47:40>(v2056)
  t112 = extract<39:32>(v2056)
  t113 = extract<31:24>(v2056)
  t114 = extract<23:16>(v2056)
  t115 = extract<15:8>(v2056)
  t116 = extract<63:56>(v2051)
  t117 = extract<55:48>(v2051)
  t118 = extract<47:40>(v2051)
  t119 = extract<39:32>(v2051)
  t120 = extract<31:24>(v2051)
  t121 = extract<23:16>(v2051)
  t122 = extract<15:8>(v2051)
  t123 = extract<63:56>(v2053)
  t124 = extract<55:48>(v2053)
  t125 = extract<47:40>(v2053)
  t126 = extract<39:32>(v2053)
  t127 = extract<31:24>(v2053)
  t128 = extract<23:16>(v2053)
  t129 = extract<15:8>(v2053)
  t130 = extract<63:56>(v2055)
  t131 = extract<55:48>(v2055)
  t132 = extract<47:40>(v2055)
  t133 = extract<39:32>(v2055)
  t134 = extract<31:24>(v2055)
  t135 = extract<23:16>(v2055)
  t136 = extract<15:8>(v2055)
  t137 = extract<63:56>(v2057)
  t138 = extract<55:48>(v2057)
  t139 = extract<47:40>(v2057)
  t140 = extract<39:32>(v2057)
  t141 = extract<31:24>(v2057)
  t142 = extract<23:16>(v2057)
  t143 = extract<15:8>(v2057)
  t144 = extract<63:56>(v2403)
  t145 = extract<55:48>(v2403)
  t146 = extract<47:40>(v2403)
  t147 = extract<39:32>(v2403)
  t148 = extract<31:24>(v2403)
  t149 = extract<23:16>(v2403)
  t150 = extract<15:8>(v2403)
  t151 = extract<63:56>(v2059)
  t152 = extract<55:48>(v2059)
  t153 = extract<47:40>(v2059)
  t154 = extract<39:32>(v2059)
  t155 = extract<31:24>(v2059)
  t156 = extract<23:16>(v2059)
  t157 = extract<15:8>(v2059)
  t158 = extract<63:56>(v2049)
  t159 = extract<55:48>(v2049)
  t160 = extract<47:40>(v2049)
  t161 = extract<39:32>(v2049)
  t162 = extract<31:24>(v2049)
  t163 = extract<23:16>(v2049)
  t164 = extract<15:8>(v2049)
  t165 = extract<63:56>(v2948)
  t166 = extract<55:48>(v2948)
  t167 = extract<47:40>(v2948)
  t168 = extract<39:32>(v2948)
  t169 = extract<31:24>(v2948)
  t170 = extract<23:16>(v2948)
  t171 = extract<15:8>(v2948)
  t172 = extract<63:56>(v3180)
  t173 = extract<55:48>(v3180)
  t174 = extract<47:40>(v3180)
  t175 = extract<39:32>(v3180)
  t176 = extract<31:24>(v3180)
  t177 = extract<23:16>(v3180)
  t178 = extract<15:8>(v3180)
  t179 = extract<63:56>(v3193)
  t180 = extract<55:48>(v3193)
  t181 = extract<47:40>(v3193)
  t182 = extract<39:32>(v3193)
  t183 = extract<31:24>(v3193)
  t184 = extract<23:16>(v3193)
  t185 = extract<15:8>(v3193)
  t186 = extract<63:56>(v3206)
  t187 = extract<55:48>(v3206)
  t188 = extract<47:40>(v3206)
  t189 = extract<39:32>(v3206)
  t190 = extract<31:24>(v3206)
  t191 = extract<23:16>(v3206)
  t192 = extract<15:8>(v3206)
  t193 = extract<63:56>(v3219)
  t194 = extract<55:48>(v3219)
  t195 = extract<47:40>(v3219)
  t196 = extract<39:32>(v3219)
  t197 = extract<31:24>(v3219)
  t198 = extract<23:16>(v3219)
  t199 = extract<15:8>(v3219)
  t200 = extract<63:56>(v3245)
  t201 = extract<55:48>(v3245)
  t202 = extract<47:40>(v3245)
  t203 = extract<39:32>(v3245)
  t204 = extract<31:24>(v3245)
  t205 = extract<23:16>(v3245)
  t206 = extract<15:8>(v3245)
  t207 = (v5725 - v5732)
  t208 = extract<31:0>(v5749)
  t209 = ((v5747 == 1) ? 0x1 : 0x0)
  t210 = (v5812 - v5819)
  t211 = extract<31:0>(v5836)
  t212 = ((v5834 == 1) ? 0x1 : 0x0)
  t213 = (v5901 - v5908)
  t214 = ((v5923 == 1) ? 0x1 : 0x0)
  t215 = extract<31:0>(v5925)
  t216 = (((v5834 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v5993)
  t218 = extract<63:56>(v6028)
  t219 = extract<55:48>(v6028)
  t220 = extract<47:40>(v6028)
  t221 = extract<39:32>(v6028)
  t222 = extract<31:24>(v6028)
  t223 = extract<23:16>(v6028)
  t224 = extract<15:8>(v6028)
  t225 = (extract<31:0>(v6864) & 0x545f21)
  t226 = (v6846 - v6839)
  t227 = (extract<31:0>(v6855) + zext<?>(v6881))
  t228 = (v6846 - v6896)
  t229 = (v6887 - (v6871 + zext<?>(v6905)))
  t230 = (v6911 + 0x2a2f90)
  t231 = extract<63:56>(v7015)
  t232 = extract<55:48>(v7015)
  t233 = extract<47:40>(v7015)
  t234 = extract<39:32>(v7015)
  t235 = extract<31:24>(v7015)
  t236 = extract<23:16>(v7015)
  t237 = extract<15:8>(v7015)
  t238 = extract<63:56>(v7075)
  t239 = extract<55:48>(v7075)
  t240 = extract<47:40>(v7075)
  t241 = extract<39:32>(v7075)
  t242 = extract<31:24>(v7075)
  t243 = extract<23:16>(v7075)
  t244 = extract<15:8>(v7075)
  t245 = extract<63:56>(v7411)
  t246 = extract<55:48>(v7411)
  t247 = extract<47:40>(v7411)
  t248 = extract<39:32>(v7411)
  t249 = extract<31:24>(v7411)
  t250 = extract<23:16>(v7411)
  t251 = extract<15:8>(v7411)
  t252 = extract<63:56>(v7424)
  t253 = extract<55:48>(v7424)
  t254 = extract<47:40>(v7424)
  t255 = extract<39:32>(v7424)
  t256 = extract<31:24>(v7424)
  t257 = extract<23:16>(v7424)
  t258 = extract<15:8>(v7424)
  t259 = extract<63:56>(v7177)
  t260 = extract<55:48>(v7177)
  t261 = extract<47:40>(v7177)
  t262 = extract<39:32>(v7177)
  t263 = extract<31:24>(v7177)
  t264 = extract<23:16>(v7177)
  t265 = extract<15:8>(v7177)
  t266 = extract<63:56>(v7573)
  t267 = extract<55:48>(v7573)
  t268 = extract<47:40>(v7573)
  t269 = extract<39:32>(v7573)
  t270 = extract<31:24>(v7573)
  t271 = extract<23:16>(v7573)
  t272 = extract<15:8>(v7573)
  t273 = (v7738 & extract<31:0>(v5925))
  t274 = extract<31:0>(v7805)
  t275 = (v7909 - 0xaa0e7935)
  t276 = (extract<31:0>(v7952) - 0x17ca5aac)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e913b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420fd890: mov rbp, rsp
    rbp = v2777;

    // 0x1420fd89a: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1420fd8a9: mov r9, qword ptr [r12 + 0x19c]
    r9 = v2738;

    // 0x1420fd8d4: mov rdx, rcx
    rdx = v2845;

    // 0x1420fd8f2: mov rcx, r8
    rcx = v2799;

    // 0x1420fd8f8: mov r8, rsi
    r8 = v2869;

    // 0x1420fd934: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1420fd93c: add rcx, rdx
    rcx = v2946;

    // 0x1420fd9ac: mov r10, r9
    r10 = v2812;

    // 0x1420fd9bb: add rdi, rcx
    rdi = v2969;

    // 0x1420fd9be: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1420fd9c6: mov rsi, r8
    rsi = v2881;

    // 0x1420fd9d4: mov rcx, r8
    rcx = v3106;

    // 0x1420fd9ee: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1420fd9f9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1420fda05: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1420fda0e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1420fda1a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1420fda29: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1420fda35: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1420fda6b: mov r10, r12
    r10 = v3282;

    // 0x1420fda89: mov rbx, rcx
    rbx = v3271;

    // 0x1420fda8c: mov rdx, rcx
    rdx = v3271;

    // 0x1420fda8f: xor rbx, r11
    rbx = v3324;

    // 0x1420fda96: mov rcx, rbx
    rcx = v3337;

    // 0x1420fda9d: mov rax, rbx
    rax = v3337;

    // 0x1420fdac5: mov r11, rdx
    r11 = v3328;

    // 0x1420fdac8: xor r11, r10
    r11 = v3387;

    // 0x1420fdacf: mov rcx, r11
    rcx = v3398;

    // 0x1420fdad6: mov rsi, r11
    rsi = v3398;

    // 0x1420fdb0e: mov r10, rdx
    r10 = v3328;

    // 0x1420fdb11: xor r10, rax
    r10 = v3468;

    // 0x1420fdb18: mov rcx, r10
    rcx = v3490;

    // 0x1420fdb1f: mov r11, r10
    r11 = v3490;

    // 0x1420fdb55: mov r10, rdx
    r10 = v3328;

    // 0x1420fdb58: xor r10, rax
    r10 = v3574;

    // 0x1420fdb5f: mov rcx, r10
    rcx = v3585;

    // 0x1420fdb66: mov r11, r10
    r11 = v3585;

    // 0x1420fdb98: sub r15, r8
    r15 = v3664;

    // 0x1420fdba8: imul r9, rax
    r9 = v3368;

    // 0x1420fdbb3: add rdi, r8
    rdi = v3702;

    // 0x1420fdbb6: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2845;

    // 0x1420fdbc1: add rdi, rcx
    rdi = v3710;

    // 0x1420fdbc9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3232;

    // 0x1420fdbcd: mov r14, rcx
    r14 = v3734;

    // 0x1420fdbd3: mov r13, rcx
    r13 = v3734;

    // 0x1420fdbd6: mov rsi, rcx
    rsi = v3734;

    // 0x1420fdbe7: mov r15, r9
    r15 = v3763;

    // 0x1420fdbf5: add r15, r11
    r15 = v3776;

    // 0x1420fdbff: mov rcx, rdx
    rcx = v3788;

    // 0x1420fdc06: add rcx, r15
    rcx = v3780;

    // 0x1420fdc26: add rax, rax
    rax = v3827;

    // 0x1420fdc33: add rcx, r10
    rcx = v3842;

    // 0x1420fdc36: mov r10, rcx
    r10 = v3844;

    // 0x1420fdc39: sub rcx, rax
    rcx = v3844;

    // 0x1420fdc51: mov rax, rsi
    rax = v3747;

    // 0x1420fdc77: mov r14, r8
    r14 = v3818;

    // 0x1420fdcd3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2812;

    // 0x1420fdd06: sub rax, rcx
    rax = v4133;

    // 0x1420fdd16: add rcx, r14
    rcx = v4073;

    // 0x1420fdd19: mov r11, rbx
    r11 = v3718;

    // 0x1420fdd20: add rdx, rcx
    rdx = v4159;

    // 0x1420fdd3e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3106;

    // 0x1420fdd42: mov rax, rsi
    rax = v4203;

    // 0x1420fdd62: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2799;

    // 0x1420fdd6c: mov rax, r12
    rax = v4236;

    // 0x1420fdd88: imul r8, rax
    r8 = v4217;

    // 0x1420fdd8c: mov rcx, r10
    rcx = v4234;

    // 0x1420fdd8f: mov r15, r10
    r15 = v4234;

    // 0x1420fdd92: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3102;

    // 0x1420fddaf: mov r14, qword ptr [rbp - 0x80]
    r14 = v3646;

    // 0x1420fddb3: imul r9, r14
    r9 = v4256;

    // 0x1420fddc4: add rdi, r10
    rdi = v4349;

    // 0x1420fddd4: mov rdx, rsi
    rdx = v4203;

    // 0x1420fdde7: imul r9, rax
    r9 = v4390;

    // 0x1420fde1e: imul rdx, r14
    rdx = v4421;

    // 0x1420fde25: mov rdx, rbx
    rdx = v4283;

    // 0x1420fde32: mov r12, r11
    r12 = v4167;

    // 0x1420fde35: add r8, rcx
    r8 = v4485;

    // 0x1420fde45: mov r9, qword ptr [rbp - 0x18]
    r9 = v3286;

    // 0x1420fde73: imul rcx, r14
    rcx = v4528;

    // 0x1420fdea8: mov r10, qword ptr [rbp - 0x20]
    r10 = v3232;

    // 0x1420fdeac: mov rsi, r10
    rsi = v4616;

    // 0x1420fdeaf: xor rsi, rax
    rsi = v4614;

    // 0x1420fdeb6: mov rcx, rsi
    rcx = v4627;

    // 0x1420fdebd: mov rdx, rsi
    rdx = v4627;

    // 0x1420fded4: mov r9, r10
    r9 = v4616;

    // 0x1420fded7: mov rbx, r10
    rbx = v4616;

    // 0x1420fdeda: xor r9, rsi
    r9 = v4663;

    // 0x1420fdee1: mov rcx, r9
    rcx = v4676;

    // 0x1420fdee8: mov r10, r9
    r10 = v4676;

    // 0x1420fdefd: mov r15, r10
    r15 = v4716;

    // 0x1420fdf0a: mov rsi, rbx
    rsi = v4667;

    // 0x1420fdf0d: xor rsi, rax
    rsi = v4722;

    // 0x1420fdf14: mov rcx, rsi
    rcx = v4733;

    // 0x1420fdf1b: mov r10, rsi
    r10 = v4733;

    // 0x1420fdf46: mov rsi, rbx
    rsi = v4667;

    // 0x1420fdf49: xor rsi, rax
    rsi = v4789;

    // 0x1420fdf50: mov rcx, rsi
    rcx = v4800;

    // 0x1420fdf57: mov r10, rsi
    r10 = v4800;

    // 0x1420fdf83: mov r11, r15
    r11 = v4720;

    // 0x1420fdfb0: mov r10, rbx
    r10 = v4667;

    // 0x1420fdfb3: xor r10, r9
    r10 = v4917;

    // 0x1420fdfba: mov rcx, r10
    rcx = v4928;

    // 0x1420fdfc1: mov r11, r10
    r11 = v4928;

    // 0x1420fe00f: mov r9, rcx
    r9 = v5008;

    // 0x1420fe023: mov rdi, r11
    rdi = v5002;

    // 0x1420fe026: xor rdi, rdx
    rdi = v5028;

    // 0x1420fe02d: mov rcx, rdi
    rcx = v5039;

    // 0x1420fe034: mov rsi, rdi
    rsi = v5039;

    // 0x1420fe03b: shr rsi, cl
    rsi = v5054;

    // 0x1420fe048: mov r10, r11
    r10 = v5002;

    // 0x1420fe04b: xor r10, r8
    r10 = v5068;

    // 0x1420fe052: mov rcx, r10
    rcx = v5079;

    // 0x1420fe059: mov rbx, r10
    rbx = v5079;

    // 0x1420fe060: shr rbx, cl
    rbx = v5094;

    // 0x1420fe078: mov r9, qword ptr [rbp - 0x68]
    r9 = v3007;

    // 0x1420fe08d: sub rdx, rax
    rdx = v5156;

    // 0x1420fe0c2: mov r8, r11
    r8 = v5002;

    // 0x1420fe0c5: xor r8, rdi
    r8 = v5215;

    // 0x1420fe0cc: mov rcx, r8
    rcx = v5226;

    // 0x1420fe0d3: mov r10, r8
    r10 = v5226;

    // 0x1420fe118: mov r10, r11
    r10 = v5002;

    // 0x1420fe122: xor r10, r8
    r10 = v5320;

    // 0x1420fe129: mov rcx, r10
    rcx = v5342;

    // 0x1420fe130: mov rbx, r10
    rbx = v5342;

    // 0x1420fe16d: mov r9, rcx
    r9 = v5429;

    // 0x1420fe17e: mov r8, r11
    r8 = v5002;

    // 0x1420fe181: xor r8, rdi
    r8 = v5449;

    // 0x1420fe188: mov rcx, r8
    rcx = v5460;

    // 0x1420fe18f: mov r10, r8
    r10 = v5460;

    // 0x1420fe1aa: add rdx, rax
    rdx = v5130;

    // 0x1420fe1ad: mov rax, r10
    rax = v5500;

    // 0x1420fe1b0: sub rax, rdx
    rax = v5526;

    // 0x1420fe1ce: mov r11, qword ptr [rbp - 0x28]
    r11 = v3206;

    // 0x1420fe1d2: mov r8, r11
    r8 = v5552;

    // 0x1420fe1d5: xor r8, rdi
    r8 = t1;

    // 0x1420fe1d8: imul r8, rdi
    r8 = t2;

    // 0x1420fe1dc: mov rcx, r8
    rcx = v5563;

    // 0x1420fe1df: shr rcx, 0x3c
    rcx = t3;

    // 0x1420fe1e3: mov rsi, r8
    rsi = v5563;

    // 0x1420fe1e6: shr rsi, 0x20
    rsi = t4;

    // 0x1420fe1ea: shr rsi, cl
    rsi = t5;

    // 0x1420fe1ed: add r14, rdx
    r14 = v5518;

    // 0x1420fe1f0: xor rsi, r8
    rsi = t6;

    // 0x1420fe1f3: imul rsi, rdi
    rsi = t7;

    // 0x1420fe201: mov rdi, r11
    rdi = v5552;

    // 0x1420fe204: mov r9, r11
    r9 = v5552;

    // 0x1420fe207: xor rdi, rdx
    rdi = t8;

    // 0x1420fe20a: imul rdi, rdx
    rdi = t9;

    // 0x1420fe20e: mov rcx, rdi
    rcx = v5624;

    // 0x1420fe211: shr rcx, 0x3c
    rcx = t10;

    // 0x1420fe215: mov r8, rdi
    r8 = v5624;

    // 0x1420fe218: shr r8, 0x20
    r8 = t11;

    // 0x1420fe21c: shr r8, cl
    r8 = t12;

    // 0x1420fe21f: xor r8, rdi
    r8 = t13;

    // 0x1420fe222: imul r8, rdx
    r8 = t14;

    // 0x1420fe226: mov rdx, r13
    rdx = v4082;

    // 0x1420fe232: mov r11, qword ptr [rbp - 0x60]
    r11 = v3081;

    // 0x1420fe243: sub r15, r14
    r15 = v5690;

    // 0x1420fe25b: xor r8, rsi
    r8 = t15;

    // 0x1420fe26d: sete dl
    rdx = t16;

    // 0x1420fe270: mov ebx, edx
    rbx = t17;

    // 0x1420fe282: mov rdi, r9
    rdi = v5615;

    // 0x1420fe285: xor rdi, rdx
    rdi = t18;

    // 0x1420fe288: imul rdi, rdx
    rdi = t19;

    // 0x1420fe28c: mov rcx, rdi
    rcx = v5772;

    // 0x1420fe28f: shr rcx, 0x3c
    rcx = t20;

    // 0x1420fe293: mov r8, rdi
    r8 = v5772;

    // 0x1420fe296: shr r8, 0x20
    r8 = t21;

    // 0x1420fe29a: shr r8, cl
    r8 = t22;

    // 0x1420fe29d: xor r8, rdi
    r8 = t23;

    // 0x1420fe2a0: imul r8, rdx
    r8 = t24;

    // 0x1420fe2a4: xor r8, rsi
    r8 = t25;

    // 0x1420fe2b6: sete dl
    rdx = t26;

    // 0x1420fe2b9: mov r10d, edx
    r10 = t27;

    // 0x1420fe2cc: mov rdi, r9
    rdi = v5615;

    // 0x1420fe2cf: mov rax, r9
    rax = v5615;

    // 0x1420fe2d2: xor rdi, rdx
    rdi = t28;

    // 0x1420fe2d5: imul rdi, rdx
    rdi = t29;

    // 0x1420fe2d9: mov rcx, rdi
    rcx = v5861;

    // 0x1420fe2dc: shr rcx, 0x3c
    rcx = t30;

    // 0x1420fe2e0: mov r8, rdi
    r8 = v5861;

    // 0x1420fe2e3: shr r8, 0x20
    r8 = t31;

    // 0x1420fe2e7: shr r8, cl
    r8 = t32;

    // 0x1420fe2ea: xor r8, rdi
    r8 = t33;

    // 0x1420fe2ed: imul r8, rdx
    r8 = t34;

    // 0x1420fe2f1: xor r8, rsi
    r8 = t35;

    // 0x1420fe303: sete dl
    rdx = t36;

    // 0x1420fe316: mov rdi, rax
    rdi = v5852;

    // 0x1420fe319: xor rdi, r9
    rdi = t37;

    // 0x1420fe31c: imul rdi, r9
    rdi = t38;

    // 0x1420fe320: mov rcx, rdi
    rcx = v5945;

    // 0x1420fe323: shr rcx, 0x3c
    rcx = t39;

    // 0x1420fe327: mov rax, rdi
    rax = v5945;

    // 0x1420fe32a: shr rax, 0x20
    rax = t40;

    // 0x1420fe32e: shr rax, cl
    rax = t41;

    // 0x1420fe331: mov ecx, r10d
    rcx = t27;

    // 0x1420fe334: and cl, bl
    rcx = t42;

    // 0x1420fe336: mov r8d, edx
    r8 = t43;

    // 0x1420fe33c: movzx ecx, cl
    rcx = t44;

    // 0x1420fe342: mov r10, r8
    r10 = v5997;

    // 0x1420fe349: xor rax, rdi
    rax = t45;

    // 0x1420fe34c: imul rax, r9
    rax = t46;

    // 0x1420fe350: xor rax, rsi
    rax = t47;

    // 0x1420fe35a: mov rdx, rax
    rdx = v6028;

    // 0x1420fe35d: sub rdx, r14
    rdx = v6046;

    // 0x1420fe360: sub rdx, r15
    rdx = v6048;

    // 0x1420fe36d: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3258;

    // 0x1420fe374: mov rbx, r9
    rbx = v6066;

    // 0x1420fe37e: mov rcx, rbx
    rcx = v6077;

    // 0x1420fe385: mov r8, rbx
    r8 = v6077;

    // 0x1420fe399: add rax, rdx
    rax = t48;

    // 0x1420fe3ad: mov rbx, r9
    rbx = v6066;

    // 0x1420fe3b7: mov rcx, rbx
    rcx = v6138;

    // 0x1420fe3be: mov rdi, rbx
    rdi = v6138;

    // 0x1420fe3d3: mov r10, r12
    r10 = v4497;

    // 0x1420fe3e0: add rdx, r14
    rdx = v5592;

    // 0x1420fe3ed: sub r13, rdx
    r13 = v6203;

    // 0x1420fe424: mov rbx, r9
    rbx = v6066;

    // 0x1420fe42e: mov rcx, rbx
    rcx = v6276;

    // 0x1420fe435: mov r12, rbx
    r12 = v6276;

    // 0x1420fe473: mov rcx, r9
    rcx = v6358;

    // 0x1420fe47a: mov r12, r9
    r12 = v6358;

    // 0x1420fe4b9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3328;

    // 0x1420fe4bd: xor rdi, r12
    rdi = v6442;

    // 0x1420fe4c4: mov rcx, rdi
    rcx = v6453;

    // 0x1420fe4cb: mov rsi, rdi
    rsi = v6453;

    // 0x1420fe4e4: mov rcx, rsi
    rcx = v6493;

    // 0x1420fe4e7: sub rcx, r14
    rcx = v6511;

    // 0x1420fe4ea: sub rcx, r15
    rcx = v6513;

    // 0x1420fe4ed: sub rcx, rax
    rcx = v6521;

    // 0x1420fe4f0: sub rcx, r13
    rcx = v6529;

    // 0x1420fe500: add rdx, qword ptr [rbp - 0xd8]
    rdx = v3167;

    // 0x1420fe507: add rdx, r13
    rdx = v6555;

    // 0x1420fe50a: mov r14, r8
    r14 = v6407;

    // 0x1420fe51b: add rdx, rax
    rdx = v6563;

    // 0x1420fe525: mov r15, qword ptr [rbp - 0x10]
    r15 = v5997;

    // 0x1420fe529: or r15, qword ptr [rbp - 0xf0]
    r15 = v5708;

    // 0x1420fe542: mov rdx, rax
    rdx = v6639;

    // 0x1420fe549: or r15, qword ptr [rbp - 0x18]
    r15 = v5138;

    // 0x1420fe54d: or r15, qword ptr [rbp - 0x58]
    r15 = v5429;

    // 0x1420fe551: mov rax, qword ptr [rbp - 0x50]
    rax = v2812;

    // 0x1420fe55d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4987;

    // 0x1420fe567: mov rax, qword ptr [rbp - 0xc8]
    rax = v2927;

    // 0x1420fe56e: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3180;

    // 0x1420fe575: lea r12, [rax + rdi]
    r12 = v6704;

    // 0x1420fe579: mov r8, r15
    r8 = v6667;

    // 0x1420fe580: add rsi, rax
    rsi = v6702;

    // 0x1420fe583: sub rsi, r8
    rsi = v6714;

    // 0x1420fe586: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6213;

    // 0x1420fe58e: sub r12, r8
    r12 = v6706;

    // 0x1420fe591: sub r12, rsi
    r12 = v6736;

    // 0x1420fe594: add r8, rdx
    r8 = v6647;

    // 0x1420fe597: add r8, rsi
    r8 = v6732;

    // 0x1420fe59e: add r8, r12
    r8 = v6768;

    // 0x1420fe5ab: and r12, rdi
    r12 = t49;

    // 0x1420fe5ae: add r12, r12
    r12 = t50;

    // 0x1420fe5bb: add rsi, rdi
    rsi = t51;

    // 0x1420fe5be: mov r13, rsi
    r13 = v6799;

    // 0x1420fe5c1: sub rsi, r12
    rsi = t52;

    // 0x1420fe5c4: mov r9, qword ptr [rbp - 0x78]
    r9 = v3193;

    // 0x1420fe5c8: mov r10, qword ptr [rbp - 0x158]
    r10 = v3245;

    // 0x1420fe5cf: sub r9, r10
    r9 = t53;

    // 0x1420fe5d2: mov r12, r15
    r12 = v6667;

    // 0x1420fe5d9: mov rdx, rdi
    rdx = v6704;

    // 0x1420fe5e6: and rdx, r11
    rdx = t54;

    // 0x1420fe5e9: and r13, r11
    r13 = t55;

    // 0x1420fe5ec: mov rax, rdi
    rax = v6704;

    // 0x1420fe5ef: shr rax, 0x29
    rax = t56;

    // 0x1420fe5f3: mov rcx, rdi
    rcx = v6704;

    // 0x1420fe5f6: shr rcx, 0x28
    rcx = t57;

    // 0x1420fe5fa: and ecx, 0x545f21
    rcx = t58;

    // 0x1420fe603: adc eax, 0
    rax = t59;

    // 0x1420fe606: and rsi, r11
    rsi = t60;

    // 0x1420fe60c: sbb eax, ecx
    rax = t61;

    // 0x1420fe615: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4595;

    // 0x1420fe61c: mov r11, qword ptr [rbp - 0x110]
    r11 = v4856;

    // 0x1420fe627: add eax, 0x2a2f90
    rax = t62;

    // 0x1420fe62c: shl rax, 0x29
    rax = t63;

    // 0x1420fe630: sub rsi, r10
    rsi = t64;

    // 0x1420fe633: add rsi, rax
    rsi = t65;

    // 0x1420fe636: sub rsi, r12
    rsi = v6961;

    // 0x1420fe639: sub r9, r12
    r9 = v6821;

    // 0x1420fe63c: lea rax, [r12 + r10]
    rax = v6819;

    // 0x1420fe640: mov r12, r10
    r12 = v6819;

    // 0x1420fe647: add rax, rsi
    rax = v6985;

    // 0x1420fe64a: sub r9, rsi
    r9 = v6977;

    // 0x1420fe64d: mov rdx, r14
    rdx = v6587;

    // 0x1420fe654: add r9, rax
    r9 = v6993;

    // 0x1420fe65b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3206;

    // 0x1420fe65f: sub rcx, rdi
    rcx = t66;

    // 0x1420fe662: mov al, byte ptr [rbp - 3]
    rax = t67;

    // 0x1420fe668: or al, bl
    rax = t68;

    // 0x1420fe670: or rsi, r14
    rsi = v7057;

    // 0x1420fe673: imul rcx, rsi
    rcx = v7036;

    // 0x1420fe677: add rcx, rdi
    rcx = t69;

    // 0x1420fe67e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4987;

    // 0x1420fe685: mov rax, rdi
    rax = v7094;

    // 0x1420fe6a9: mov r9, rdi
    r9 = v7094;

    // 0x1420fe6ac: or rcx, rax
    rcx = v7138;

    // 0x1420fe6af: mov r11, qword ptr [rbp - 0x168]
    r11 = v3219;

    // 0x1420fe6b6: sub r11, rcx
    r11 = v7163;

    // 0x1420fe6b9: imul r11, rsi
    r11 = v7165;

    // 0x1420fe6bd: add r11, rcx
    r11 = v7173;

    // 0x1420fe6c0: mov rax, qword ptr [rbp - 0x18]
    rax = v5138;

    // 0x1420fe6c4: or rax, qword ptr [rbp - 0x58]
    rax = v5429;

    // 0x1420fe6d6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3232;

    // 0x1420fe6de: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4073;

    // 0x1420fe6ec: add rsi, rcx
    rsi = v7213;

    // 0x1420fe6fd: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3258;

    // 0x1420fe704: mov rcx, r14
    rcx = v7241;

    // 0x1420fe70e: mov r10, qword ptr [rbp - 0x10]
    r10 = v6619;

    // 0x1420fe71c: lea rax, [rsi + rdi]
    rax = v7227;

    // 0x1420fe720: sub rcx, rdi
    rcx = v7263;

    // 0x1420fe723: mov rsi, r14
    rsi = v7271;

    // 0x1420fe726: sub rsi, rdi
    rsi = v7289;

    // 0x1420fe729: mov r14, qword ptr [rbp - 0x48]
    r14 = v6213;

    // 0x1420fe731: add rax, rcx
    rax = v7279;

    // 0x1420fe734: sub rsi, rcx
    rsi = v7291;

    // 0x1420fe73b: mov r13, rdx
    r13 = v7009;

    // 0x1420fe73e: add rsi, rax
    rsi = v7305;

    // 0x1420fe741: mov rax, rsi
    rax = v7327;

    // 0x1420fe744: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5291;

    // 0x1420fe752: sub r12, r9
    r12 = v6987;

    // 0x1420fe76b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6598;

    // 0x1420fe77e: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2673;

    // 0x1420fe78c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7015;

    // 0x1420fe794: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7075;

    // 0x1420fe7ad: mov r11, rsi
    r11 = v7387;

    // 0x1420fe7b3: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3275;

    // 0x1420fe7c5: or rax, r10
    rax = v7487;

    // 0x1420fe7c8: imul rax, r12
    rax = v7346;

    // 0x1420fe7cc: sub rdx, r9
    rdx = v7465;

    // 0x1420fe7cf: sub rdx, rax
    rdx = t70;

    // 0x1420fe7dc: add rcx, rdx
    rcx = t71;

    // 0x1420fe7df: lea rdx, [rax + r9]
    rdx = v7496;

    // 0x1420fe7e3: sub r12, rax
    r12 = t72;

    // 0x1420fe7ea: add rdx, rcx
    rdx = v7526;

    // 0x1420fe7ed: mov rax, r12
    rax = v7528;

    // 0x1420fe7f0: sub rax, rcx
    rax = v7548;

    // 0x1420fe7fb: add rax, rdx
    rax = v7540;

    // 0x1420fe805: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2948;

    // 0x1420fe810: mov rax, qword ptr [rbp - 0xc8]
    rax = v2927;

    // 0x1420fe817: mov r8, qword ptr [rbp - 0x120]
    r8 = v5002;

    // 0x1420fe81e: add rax, r8
    rax = v7600;

    // 0x1420fe821: sub rax, r15
    rax = v7602;

    // 0x1420fe824: sub rcx, r15
    rcx = v7592;

    // 0x1420fe827: add r15, qword ptr [rbp - 0x40]
    r15 = v6639;

    // 0x1420fe82f: sub rcx, rax
    rcx = v7618;

    // 0x1420fe832: add r15, rax
    r15 = v7634;

    // 0x1420fe839: add r15, rcx
    r15 = v7654;

    // 0x1420fe851: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3007;

    // 0x1420fe86a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2812;

    // 0x1420fe87e: mov edx, dword ptr [rbp - 0x94]
    rdx = t73;

    // 0x1420fe884: and edx, dword ptr [rbp - 0x90]
    rdx = t74;

    // 0x1420fe88a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3081;

    // 0x1420fe891: mov ebx, dword ptr [rbp - 0x98]
    rbx = t75;

    // 0x1420fe8a5: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3167;

    // 0x1420fe8c3: add rcx, qword ptr [rbp - 0x100]
    rcx = t76;

    // 0x1420fe918: mov eax, ecx
    rax = t77;

    // 0x1420fe91a: sub eax, r8d
    rax = t78;

    // 0x1420fe91d: sub eax, r13d
    rax = t78;

    // 0x1420fe92e: shr rcx, 0x20
    rcx = t79;

    // 0x1420fe932: sub ecx, r10d
    rcx = t80;

    // 0x1420fe935: sub ecx, r14d
    rcx = t80;

    // 0x1420fe9ec: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2799;

    // 0x1420fea03: add rcx, rax
    rcx = v8242;

    // 0x1420fea0d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5008;

    // 0x1420fea14: mov rax, rsi
    rax = v8269;

    // 0x1420fea2f: add rcx, rsi
    rcx = v8279;

    // 0x1420fea37: sub rsi, rcx
    rsi = v8275;

    // 0x1420fea44: lea rdx, [rsi + r8]
    rdx = v8301;

    // 0x1420fea4d: sub rsi, rdx
    rsi = v8293;

    // 0x1420fea5a: add rdi, rsi
    rdi = v8317;

    // 0x1420fea66: sub rsi, rdi
    rsi = v8309;

    // 0x1420fea69: add rsi, r8
    rsi = v8301;

    // 0x1420fea71: add rax, r9
    rax = v8230;

    // 0x1420fea74: add rax, rcx
    rax = v8355;

    // 0x1420fea77: add rax, rdx
    rax = v8363;

    // 0x1420fea7a: add rax, rdi
    rax = v8371;

    // 0x1420fea7d: add rax, rsi
    rax = v8379;

    // 0x1420fea91: mov r12, r11
    r12 = v7459;

    // 0x1420fea9b: pop rbp
    rbp = v2057;

    // 0x1403d4fd1: mov rsp, r12
    rsp = v8413;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6772;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7411;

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
    rsi = v7424;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7177;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7335;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7573;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7658;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d4fe1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t81;
    *(uint8_t*)0x7fff001fee4e = t82;
    *(uint8_t*)0x7fff001fee4d = t83;
    *(uint8_t*)0x7fff001fee4c = t84;
    *(uint8_t*)0x7fff001fee4b = t85;
    *(uint8_t*)0x7fff001fee4a = t86;
    *(uint8_t*)0x7fff001fee49 = t87;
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
    *(uint8_t*)0x7fff001fee77 = t88;
    *(uint8_t*)0x7fff001fee76 = t89;
    *(uint8_t*)0x7fff001fee75 = t90;
    *(uint8_t*)0x7fff001fee74 = t91;
    *(uint8_t*)0x7fff001fee73 = t92;
    *(uint8_t*)0x7fff001fee72 = t93;
    *(uint8_t*)0x7fff001fee71 = t94;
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
    *(uint8_t*)0x7fff001fee97 = t95;
    *(uint8_t*)0x7fff001fee96 = t96;
    *(uint8_t*)0x7fff001fee95 = t97;
    *(uint8_t*)0x7fff001fee94 = t98;
    *(uint8_t*)0x7fff001fee93 = t99;
    *(uint8_t*)0x7fff001fee92 = t100;
    *(uint8_t*)0x7fff001fee91 = t101;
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
    *(uint8_t*)0x7fff001feecf = t102;
    *(uint8_t*)0x7fff001feece = t103;
    *(uint8_t*)0x7fff001feecd = t104;
    *(uint8_t*)0x7fff001feecc = t105;
    *(uint8_t*)0x7fff001feecb = t106;
    *(uint8_t*)0x7fff001feeca = t107;
    *(uint8_t*)0x7fff001feec9 = t108;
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
    *(uint8_t*)0x7fff001fee27 = t109;
    *(uint8_t*)0x7fff001fee26 = t110;
    *(uint8_t*)0x7fff001fee25 = t111;
    *(uint8_t*)0x7fff001fee24 = t112;
    *(uint8_t*)0x7fff001fee23 = t113;
    *(uint8_t*)0x7fff001fee22 = t114;
    *(uint8_t*)0x7fff001fee21 = t115;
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
    *(uint8_t*)0x7fff001fef2f = t116;
    *(uint8_t*)0x7fff001fef2e = t117;
    *(uint8_t*)0x7fff001fef2d = t118;
    *(uint8_t*)0x7fff001fef2c = t119;
    *(uint8_t*)0x7fff001fef2b = t120;
    *(uint8_t*)0x7fff001fef2a = t121;
    *(uint8_t*)0x7fff001fef29 = t122;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t123;
    *(uint8_t*)0x7fff001fef3e = t124;
    *(uint8_t*)0x7fff001fef3d = t125;
    *(uint8_t*)0x7fff001fef3c = t126;
    *(uint8_t*)0x7fff001fef3b = t127;
    *(uint8_t*)0x7fff001fef3a = t128;
    *(uint8_t*)0x7fff001fef39 = t129;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t130;
    *(uint8_t*)0x7fff001fef46 = t131;
    *(uint8_t*)0x7fff001fef45 = t132;
    *(uint8_t*)0x7fff001fef44 = t133;
    *(uint8_t*)0x7fff001fef43 = t134;
    *(uint8_t*)0x7fff001fef42 = t135;
    *(uint8_t*)0x7fff001fef41 = t136;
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
    *(uint8_t*)0x7fff001fef67 = t137;
    *(uint8_t*)0x7fff001fef66 = t138;
    *(uint8_t*)0x7fff001fef65 = t139;
    *(uint8_t*)0x7fff001fef64 = t140;
    *(uint8_t*)0x7fff001fef63 = t141;
    *(uint8_t*)0x7fff001fef62 = t142;
    *(uint8_t*)0x7fff001fef61 = t143;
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
    *(uint8_t*)0x7fff001fef97 = t144;
    *(uint8_t*)0x7fff001fef96 = t145;
    *(uint8_t*)0x7fff001fef95 = t146;
    *(uint8_t*)0x7fff001fef94 = t147;
    *(uint8_t*)0x7fff001fef93 = t148;
    *(uint8_t*)0x7fff001fef92 = t149;
    *(uint8_t*)0x7fff001fef91 = t150;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t151;
    *(uint8_t*)0x7fff001fef9e = t152;
    *(uint8_t*)0x7fff001fef9d = t153;
    *(uint8_t*)0x7fff001fef9c = t154;
    *(uint8_t*)0x7fff001fef9b = t155;
    *(uint8_t*)0x7fff001fef9a = t156;
    *(uint8_t*)0x7fff001fef99 = t157;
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
    *(uint8_t*)0x7fff001fefb7 = t158;
    *(uint8_t*)0x7fff001fefb6 = t159;
    *(uint8_t*)0x7fff001fefb5 = t160;
    *(uint8_t*)0x7fff001fefb4 = t161;
    *(uint8_t*)0x7fff001fefb3 = t162;
    *(uint8_t*)0x7fff001fefb2 = t163;
    *(uint8_t*)0x7fff001fefb1 = t164;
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

    // 0x1403af350: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e913c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e913e1: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2738;

    // 0x1420fd88f: push rbp
    *(uint8_t*)0x7fff001fee37 = t137;
    *(uint8_t*)0x7fff001fee36 = t138;
    *(uint8_t*)0x7fff001fee35 = t139;
    *(uint8_t*)0x7fff001fee34 = t140;
    *(uint8_t*)0x7fff001fee33 = t141;
    *(uint8_t*)0x7fff001fee32 = t142;
    *(uint8_t*)0x7fff001fee31 = t143;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420fd8a2: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2799;

    // 0x1420fd8bb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9325575934723835;

    // 0x1420fd8be: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1420fd8ce: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9325575934723836;

    // 0x1420fd8d7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2845;

    // 0x1420fd91c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2907;

    // 0x1420fd92d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2927;

    // 0x1420fd93f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t165;
    *(uint8_t*)0x7fff001fecbe = t166;
    *(uint8_t*)0x7fff001fecbd = t167;
    *(uint8_t*)0x7fff001fecbc = t168;
    *(uint8_t*)0x7fff001fecbb = t169;
    *(uint8_t*)0x7fff001fecba = t170;
    *(uint8_t*)0x7fff001fecb9 = t171;
    *(uint64_t*)0x7fff001fecb8 = v2948;

    // 0x1420fd95d: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe4bd6b39a4e47f2b;

    // 0x1420fd960: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1420fd970: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe4bd6b39a4e47f2c;

    // 0x1420fd977: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3007;

    // 0x1420fd9a9: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xa3e7aba7d6fe478e;

    // 0x1420fd9af: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x3;
    *(uint8_t*)0x7fff001fede6 = 0xfe;
    *(uint8_t*)0x7fff001fede5 = 0x56;
    *(uint8_t*)0x7fff001fede4 = 0xcd;
    *(uint8_t*)0x7fff001fede3 = 0x60;
    *(uint8_t*)0x7fff001fede2 = 0x46;
    *(uint8_t*)0x7fff001fede1 = 0x37;
    *(uint64_t*)0x7fff001fede0 = v2812;

    // 0x1420fd9b7: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3081;

    // 0x1420fd9cc: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3106;

    // 0x1420fd9d0: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3102;

    // 0x1420fd9e7: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1420fd9f2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x61;
    *(uint8_t*)0x7fff001fed5e = 0x20;
    *(uint8_t*)0x7fff001fed5d = 0x61;
    *(uint8_t*)0x7fff001fed5c = 0x70;
    *(uint8_t*)0x7fff001fed5b = 0x25;
    *(uint8_t*)0x7fff001fed5a = 0x5b;
    *(uint8_t*)0x7fff001fed59 = 0x28;
    *(uint64_t*)0x7fff001fed58 = v3167;

    // 0x1420fd9fe: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t172;
    *(uint8_t*)0x7fff001fece6 = t173;
    *(uint8_t*)0x7fff001fece5 = t174;
    *(uint8_t*)0x7fff001fece4 = t175;
    *(uint8_t*)0x7fff001fece3 = t176;
    *(uint8_t*)0x7fff001fece2 = t177;
    *(uint8_t*)0x7fff001fece1 = t178;
    *(uint64_t*)0x7fff001fece0 = v3180;

    // 0x1420fda0a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t179;
    *(uint8_t*)0x7fff001fedbe = t180;
    *(uint8_t*)0x7fff001fedbd = t181;
    *(uint8_t*)0x7fff001fedbc = t182;
    *(uint8_t*)0x7fff001fedbb = t183;
    *(uint8_t*)0x7fff001fedba = t184;
    *(uint8_t*)0x7fff001fedb9 = t185;
    *(uint64_t*)0x7fff001fedb8 = v3193;

    // 0x1420fda16: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t186;
    *(uint8_t*)0x7fff001fee0e = t187;
    *(uint8_t*)0x7fff001fee0d = t188;
    *(uint8_t*)0x7fff001fee0c = t189;
    *(uint8_t*)0x7fff001fee0b = t190;
    *(uint8_t*)0x7fff001fee0a = t191;
    *(uint8_t*)0x7fff001fee09 = t192;
    *(uint64_t*)0x7fff001fee08 = v3206;

    // 0x1420fda22: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t193;
    *(uint8_t*)0x7fff001fecce = t194;
    *(uint8_t*)0x7fff001feccd = t195;
    *(uint8_t*)0x7fff001feccc = t196;
    *(uint8_t*)0x7fff001feccb = t197;
    *(uint8_t*)0x7fff001fecca = t198;
    *(uint8_t*)0x7fff001fecc9 = t199;
    *(uint64_t*)0x7fff001fecc8 = v3219;

    // 0x1420fda31: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3232;

    // 0x1420fda3d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t200;
    *(uint8_t*)0x7fff001fecde = t201;
    *(uint8_t*)0x7fff001fecdd = t202;
    *(uint8_t*)0x7fff001fecdc = t203;
    *(uint8_t*)0x7fff001fecdb = t204;
    *(uint8_t*)0x7fff001fecda = t205;
    *(uint8_t*)0x7fff001fecd9 = t206;
    *(uint64_t*)0x7fff001fecd8 = v3245;

    // 0x1420fda4c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x49;
    *(uint8_t*)0x7fff001fed72 = 0x35;
    *(uint8_t*)0x7fff001fed71 = 0x70;
    *(uint64_t*)0x7fff001fed70 = v3258;

    // 0x1420fda71: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3286;

    // 0x1420fda78: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x8a;
    *(uint8_t*)0x7fff001fecd6 = 0x7;
    *(uint8_t*)0x7fff001fecd5 = 0xcc;
    *(uint8_t*)0x7fff001fecd4 = 0xfb;
    *(uint8_t*)0x7fff001fecd3 = 0xd;
    *(uint8_t*)0x7fff001fecd2 = 0xb1;
    *(uint8_t*)0x7fff001fecd1 = 0x28;
    *(uint64_t*)0x7fff001fecd0 = v3275;

    // 0x1420fdafa: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420fdb0a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3328;

    // 0x1420fdb33: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3434;

    // 0x1420fdb43: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420fdb84: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420fdb91: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3646;

    // 0x1420fdc80: cmp r11, r15
    *(bytes<0>*)<sym> = v3776;

    // 0x1420fdc86: cmp r8, r15
    *(bytes<0>*)<sym> = v3818;

    // 0x1420fdcac: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420fdcb5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420fdcfc: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x84;
    *(uint8_t*)0x7fff001fed1e = 0x3e;
    *(uint8_t*)0x7fff001fed1d = 0x5;
    *(uint8_t*)0x7fff001fed1c = 0x99;
    *(uint8_t*)0x7fff001fed1b = 0x25;
    *(uint8_t*)0x7fff001fed1a = 0xcd;
    *(uint8_t*)0x7fff001fed19 = 0x80;
    *(uint64_t*)0x7fff001fed18 = v4073;

    // 0x1420fdd2d: mov qword ptr [rax + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v4173;

    // 0x1420fde97: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x30;
    *(uint8_t*)0x7fff001fed06 = 0x1d;
    *(uint8_t*)0x7fff001fed05 = 0x86;
    *(uint8_t*)0x7fff001fed04 = 0x3a;
    *(uint8_t*)0x7fff001fed03 = 0x31;
    *(uint8_t*)0x7fff001fed02 = 0x2d;
    *(uint8_t*)0x7fff001fed01 = 0x21;
    *(uint64_t*)0x7fff001fed00 = v4595;

    // 0x1420fdf7c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4856;

    // 0x1420fdf89: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x10;
    *(uint8_t*)0x7fff001fecf6 = 0xf6;
    *(uint8_t*)0x7fff001fecf5 = 0xf2;
    *(uint8_t*)0x7fff001fecf4 = 0x32;
    *(uint8_t*)0x7fff001fecf3 = 0xf7;
    *(uint8_t*)0x7fff001fecf2 = 0x8b;
    *(uint8_t*)0x7fff001fecf1 = 0x9;
    *(uint64_t*)0x7fff001fecf0 = v4873;

    // 0x1420fdfdf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x404bd69ae3209ff4;

    // 0x1420fdff0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4987;

    // 0x1420fe012: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5008;

    // 0x1420fe07f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5138;

    // 0x1420fe0a6: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x9d;
    *(uint8_t*)0x7fff001fed0e = 0x8a;
    *(uint8_t*)0x7fff001fed0d = 0xbb;
    *(uint8_t*)0x7fff001fed0c = 0xe8;
    *(uint8_t*)0x7fff001fed0b = 0x6e;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0xbe;
    *(uint64_t*)0x7fff001fed08 = v5186;

    // 0x1420fe0b2: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1420fe0fb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x2e;
    *(uint8_t*)0x7fff001fed2e = 0x74;
    *(uint8_t*)0x7fff001fed2d = 0x49;
    *(uint8_t*)0x7fff001fed2c = 0x4f;
    *(uint8_t*)0x7fff001fed2b = 0x2f;
    *(uint8_t*)0x7fff001fed2a = 0xed;
    *(uint8_t*)0x7fff001fed29 = 0xf6;
    *(uint64_t*)0x7fff001fed28 = v5291;

    // 0x1420fe108: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1420fe11b: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5002;

    // 0x1420fe151: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xd8;
    *(uint8_t*)0x7fff001fed3e = 0x96;
    *(uint8_t*)0x7fff001fed3d = 0xb0;
    *(uint8_t*)0x7fff001fed3c = 0xd0;
    *(uint8_t*)0x7fff001fed3b = 0xef;
    *(uint8_t*)0x7fff001fed3a = 0xaf;
    *(uint8_t*)0x7fff001fed39 = 0xd4;
    *(uint64_t*)0x7fff001fed38 = v5391;

    // 0x1420fe160: mov dword ptr [rbp - 0x9c], ebx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1420fe170: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5429;

    // 0x1420fe1a3: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0xcf;
    *(uint8_t*)0x7fff001fecfe = 0x5b;
    *(uint8_t*)0x7fff001fecfd = 0x68;
    *(uint8_t*)0x7fff001fecfc = 0xc7;
    *(uint8_t*)0x7fff001fecfb = 0x8a;
    *(uint8_t*)0x7fff001fecfa = 0x77;
    *(uint8_t*)0x7fff001fecf9 = 0xab;
    *(uint64_t*)0x7fff001fecf8 = v5500;

    // 0x1420fe22d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x8;

    // 0x1420fe250: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5708;

    // 0x1420fe26a: cmp r8, rcx
    *(bytes<0>*)<sym> = t207;

    // 0x1420fe270: mov ebx, edx
    *(bytes<0>*)<sym> = t208;

    // 0x1420fe272: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t209;
    *(uint32_t*)0x7fff001fed9c = t208;

    // 0x1420fe2b3: cmp r8, rcx
    *(bytes<0>*)<sym> = t210;

    // 0x1420fe2b9: mov r10d, edx
    *(bytes<0>*)<sym> = t211;

    // 0x1420fe2bc: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t212;
    *(uint32_t*)0x7fff001fed98 = t211;

    // 0x1420fe300: cmp r8, rcx
    *(bytes<0>*)<sym> = t213;

    // 0x1420fe306: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t214;
    *(uint32_t*)0x7fff001feda0 = t215;

    // 0x1420fe336: mov r8d, edx
    *(bytes<0>*)<sym> = t215;

    // 0x1420fe33c: movzx ecx, cl
    *(bytes<0>*)<sym> = t216;
    *(bytes<0>*)<sym> = t217;

    // 0x1420fe345: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5997;

    // 0x1420fe353: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t218;
    *(uint8_t*)0x7fff001fed36 = t219;
    *(uint8_t*)0x7fff001fed35 = t220;
    *(uint8_t*)0x7fff001fed34 = t221;
    *(uint8_t*)0x7fff001fed33 = t222;
    *(uint8_t*)0x7fff001fed32 = t223;
    *(uint8_t*)0x7fff001fed31 = t224;
    *(uint64_t*)0x7fff001fed30 = v6028;

    // 0x1420fe3f3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6213;

    // 0x1420fe40a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6405b4369d14a80a;

    // 0x1420fe414: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1420fe455: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc60318411eba3a1b;

    // 0x1420fe45c: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1420fe4a0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x61100b0185acb651;

    // 0x1420fe4a9: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1420fe4e0: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x41;
    *(uint8_t*)0x7fff001fedfe = 0xb2;
    *(uint8_t*)0x7fff001fedfd = 0xff;
    *(uint8_t*)0x7fff001fedfc = 0x43;
    *(uint8_t*)0x7fff001fedfb = 0xaf;
    *(uint8_t*)0x7fff001fedfa = 0x3c;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v6493;

    // 0x1420fe51e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x61;
    *(uint8_t*)0x7fff001fed4e = 0x20;
    *(uint8_t*)0x7fff001fed4d = 0x61;
    *(uint8_t*)0x7fff001fed4c = 0x70;
    *(uint8_t*)0x7fff001fed4b = 0x25;
    *(uint8_t*)0x7fff001fed4a = 0x5b;
    *(uint8_t*)0x7fff001fed49 = 0x28;
    *(uint64_t*)0x7fff001fed48 = v6598;

    // 0x1420fe530: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6619;

    // 0x1420fe545: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6639;

    // 0x1420fe5fa: and ecx, 0x545f21
    *(bytes<0>*)<sym> = t225;

    // 0x1420fe600: cmp r13, rdx
    *(bytes<0>*)<sym> = t226;

    // 0x1420fe603: adc eax, 0
    *(bytes<0>*)<sym> = t227;

    // 0x1420fe609: cmp r13, rsi
    *(bytes<0>*)<sym> = t228;

    // 0x1420fe60c: sbb eax, ecx
    *(bytes<0>*)<sym> = t229;

    // 0x1420fe623: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001fed57 = 0x30;
    *(uint8_t*)0x7fff001fed56 = 0x1d;
    *(uint8_t*)0x7fff001fed55 = 0x86;
    *(uint8_t*)0x7fff001fed54 = 0x3a;
    *(uint8_t*)0x7fff001fed53 = 0x31;
    *(uint8_t*)0x7fff001fed52 = 0x2d;
    *(uint8_t*)0x7fff001fed51 = 0x21;
    *(uint64_t*)0x7fff001fed50 = v6922;

    // 0x1420fe627: add eax, 0x2a2f90
    *(bytes<0>*)<sym> = t230;

    // 0x1420fe657: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t231;
    *(uint8_t*)0x7fff001fedbe = t232;
    *(uint8_t*)0x7fff001fedbd = t233;
    *(uint8_t*)0x7fff001fedbc = t234;
    *(uint8_t*)0x7fff001fedbb = t235;
    *(uint8_t*)0x7fff001fedba = t236;
    *(uint8_t*)0x7fff001fedb9 = t237;
    *(uint64_t*)0x7fff001fedb8 = v7015;

    // 0x1420fe67a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t238;
    *(uint8_t*)0x7fff001fee0e = t239;
    *(uint8_t*)0x7fff001fee0d = t240;
    *(uint8_t*)0x7fff001fee0c = t241;
    *(uint8_t*)0x7fff001fee0b = t242;
    *(uint8_t*)0x7fff001fee0a = t243;
    *(uint8_t*)0x7fff001fee09 = t244;
    *(uint64_t*)0x7fff001fee08 = v7075;

    // 0x1420fe6c8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7187;

    // 0x1420fe77a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xb1;
    *(uint8_t*)0x7fff001fee16 = 0xa5;
    *(uint8_t*)0x7fff001fee15 = 0x1d;
    *(uint8_t*)0x7fff001fee14 = 0x9a;
    *(uint8_t*)0x7fff001fee13 = 0x9b;
    *(uint8_t*)0x7fff001fee12 = 0xd;
    *(uint8_t*)0x7fff001fee11 = 0x95;
    *(uint64_t*)0x7fff001fee10 = v7374;

    // 0x1420fe785: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0xb1;
    *(uint8_t*)0x7fff001fee46 = 0xa5;
    *(uint8_t*)0x7fff001fee45 = 0x1d;
    *(uint8_t*)0x7fff001fee44 = 0x9a;
    *(uint8_t*)0x7fff001fee43 = 0x9b;
    *(uint8_t*)0x7fff001fee42 = 0xd;
    *(uint8_t*)0x7fff001fee41 = 0x95;
    *(uint64_t*)0x7fff001fee40 = v7374;

    // 0x1420fe788: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6772;

    // 0x1420fe790: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
    *(uint64_t*)0x7fff001fee70 = v7411;

    // 0x1420fe798: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t252;
    *(uint8_t*)0x7fff001feece = t253;
    *(uint8_t*)0x7fff001feecd = t254;
    *(uint8_t*)0x7fff001feecc = t255;
    *(uint8_t*)0x7fff001feecb = t256;
    *(uint8_t*)0x7fff001feeca = t257;
    *(uint8_t*)0x7fff001feec9 = t258;
    *(uint64_t*)0x7fff001feec8 = v7424;

    // 0x1420fe79f: mov qword ptr [rsi + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t259;
    *(uint8_t*)0x7fff001fef2e = t260;
    *(uint8_t*)0x7fff001fef2d = t261;
    *(uint8_t*)0x7fff001fef2c = t262;
    *(uint8_t*)0x7fff001fef2b = t263;
    *(uint8_t*)0x7fff001fef2a = t264;
    *(uint8_t*)0x7fff001fef29 = t265;
    *(uint64_t*)0x7fff001fef28 = v7177;

    // 0x1420fe7a6: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x84;
    *(uint8_t*)0x7fff001fef36 = 0x3e;
    *(uint8_t*)0x7fff001fef35 = 0x5;
    *(uint8_t*)0x7fff001fef34 = 0x99;
    *(uint8_t*)0x7fff001fef33 = 0x25;
    *(uint8_t*)0x7fff001fef32 = 0xcd;
    *(uint8_t*)0x7fff001fef31 = 0x80;
    *(uint64_t*)0x7fff001fef30 = v7335;

    // 0x1420fe7f3: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7325;

    // 0x1420fe7fe: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v7573;

    // 0x1420fe83c: mov qword ptr [rsi + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7658;

    // 0x1420fe87e: mov edx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t208;

    // 0x1420fe884: and edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t273;

    // 0x1420fe891: mov ebx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t211;

    // 0x1420fe918: mov eax, ecx
    *(bytes<0>*)<sym> = t274;

    // 0x1420fe91a: sub eax, r8d
    *(bytes<0>*)<sym> = t275;

    // 0x1420fe932: sub ecx, r10d
    *(bytes<0>*)<sym> = t276;

    // 0x1420fe974: mov dword ptr [r11 + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = 0x7b;
    *(uint8_t*)0x7fff001fefda = 0x91;
    *(uint8_t*)0x7fff001fefd9 = 0xae;
    *(uint8_t*)0x7fff001fefd8 = 0x88;
    *(uint32_t*)0x7fff001fefd8 = 0x7b91ae88;

    // 0x1420fe9a5: mov dword ptr [r11 + 0x19c], r13d
    *(uint8_t*)0x7fff001fefdf = 0xaa;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0x79;
    *(uint32_t*)0x7fff001fefdc = 0xaa0e7935;

    // 0x1420fe9c4: mov dword ptr [r11 + 0x1a0], r14d
    *(uint8_t*)0x7fff001fefe3 = 0x17;
    *(uint8_t*)0x7fff001fefe2 = 0xca;
    *(uint8_t*)0x7fff001fefe1 = 0x5a;
    *(uint8_t*)0x7fff001fefe0 = 0xac;
    *(uint32_t*)0x7fff001fefe0 = 0x17ca5aac;

    // 0x1420fe9cf: mov dword ptr [r11 + 0x1a4], edx
    *(uint8_t*)0x7fff001fefe7 = 0xeb;
    *(uint8_t*)0x7fff001fefe6 = 0x6;
    *(uint8_t*)0x7fff001fefe5 = 0xa8;
    *(uint8_t*)0x7fff001fefe4 = 0x29;
    *(uint32_t*)0x7fff001fefe4 = 0xeb06a829;

    // 0x1420fea06: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x50;
    *(uint64_t*)0x7fff001fefe8 = v8250;

    // 0x1403d4fd4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d4fd9;

    // 0x1403d4fe1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x1403d4fe5;

    // 0x843e059925cd9684: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = 0xa4;
```
