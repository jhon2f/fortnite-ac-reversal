# Devirtualized pseudocode — chain driver_14046eb28

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046eb28` |
| seed | `0xb72809a27026dcf5` |
| insns_emulated | `4000` |
| expected_insns | `810` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe55e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 769 |
| raw mem_writes | 7283 |
| stmts after lifting | 8052 |
| constant-only writes before fold | 7427 |
| constant-only writes after fold  | 7427 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 6836 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe560
```

## CSE common sub-expressions

```
    t1 = (v4644 ^ v4642)
    t2 = (v4646 * v4642)
    t3 = (v4657 >> 0x3c)
    t4 = (v4666 >> 0x20)
    t5 = (v4668 >> (zext<64>(extract<7:0>(v4659)) & 0x3f))
    t6 = (v4675 ^ v4653)
    t7 = (v4691 ^ v4689)
    t8 = (v4693 * v4689)
    t9 = (v4704 >> 0x3c)
   t10 = (v4713 >> 0x20)
   t11 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t12 = (v4682 * v4642)
   t13 = (v4722 ^ v4700)
   t14 = (v4733 * v4689)
   t15 = (v4729 ^ v4740)
   t16 = (v4753 ^ v4751)
   t17 = (v4755 * v4751)
   t18 = (v4766 >> 0x3c)
   t19 = (v4775 >> 0x20)
   t20 = (v4777 >> (zext<64>(extract<7:0>(v4768)) & 0x3f))
   t21 = (v4791 ^ v4744)
   t22 = (v4784 ^ v4762)
   t23 = (v4800 * v4751)
   t24 = (v4807 ^ v4740)
   t25 = (v4818 ^ v4811)
   t26 = (v4820 | v4793)
   t27 = (v4836 ^ v4834)
   t28 = (v4838 * v4834)
   t29 = (v4849 >> 0x3c)
   t30 = (v4858 >> 0x20)
   t31 = (v4860 >> (zext<64>(extract<7:0>(v4851)) & 0x3f))
   t32 = (v4867 ^ v4845)
   t33 = (v4874 * v4834)
   t34 = (v4881 ^ v4740)
   t35 = (v4892 ^ v4885)
   t36 = (v4894 | v4827)
   t37 = concat(0x0, ((v4937 == 1) ? 0x1 : 0x0))
   t38 = (v4965 ^ v4963)
   t39 = (v4967 * v4963)
   t40 = (v4978 >> 0x3c)
   t41 = (v4987 >> 0x20)
   t42 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
   t43 = (v4996 ^ v4974)
   t44 = (v5003 * v4963)
   t45 = (v5010 ^ v4740)
   t46 = (v5050 + v5042)
   t47 = (v5717 & v5719)
   t48 = (v5721 + v5721)
   t49 = (v5719 + v4199)
   t50 = (v5736 - v5728)
   t51 = (v5719 >> 0x23)
   t52 = (v5759 >> 0x23)
   t53 = zext<?>(v5768)
   t54 = (v5778 - v5776)
   t55 = (v5829 - v5810)
   t56 = (v5867 & v5854)
   t57 = (v5738 & v5854)
   t58 = (v5748 >> 0x24)
   t59 = (v4199 >> 0x24)
   t60 = zext<?>(v5905)
   t61 = (v5740 & v5854)
   t62 = zext<?>(v5929)
   t63 = (v5930 << 0x24)
   t64 = (v5938 | v5914)
   t65 = (v6149 * v5945)
   t66 = (v6151 - v6155)
   t67 = (v6175 - v6155)
   t68 = (v6259 * v5945)
   t69 = (v6265 * v5945)
   t70 = (v6267 + v4199)
   t71 = (v6313 + v6261)
   t72 = (v6455 - v6457)
   t73 = (v6447 - v6490)
   t74 = (v6525 - v6532)
   t75 = (v6542 + v6534)
   t76 = (v6556 - v6532)
   t77 = (v6627 + v5014)
   t78 = extract<63:56>(v2048)
   t79 = extract<55:48>(v2048)
   t80 = extract<47:40>(v2048)
   t81 = extract<39:32>(v2048)
   t82 = extract<31:24>(v2048)
   t83 = extract<23:16>(v2048)
   t84 = extract<15:8>(v2048)
   t85 = extract<63:56>(v2050)
   t86 = extract<55:48>(v2050)
   t87 = extract<47:40>(v2050)
   t88 = extract<39:32>(v2050)
   t89 = extract<31:24>(v2050)
   t90 = extract<23:16>(v2050)
   t91 = extract<15:8>(v2050)
   t92 = extract<63:56>(v2054)
   t93 = extract<55:48>(v2054)
   t94 = extract<47:40>(v2054)
   t95 = extract<39:32>(v2054)
   t96 = extract<31:24>(v2054)
   t97 = extract<23:16>(v2054)
   t98 = extract<15:8>(v2054)
   t99 = extract<63:56>(v2058)
  t100 = extract<55:48>(v2058)
  t101 = extract<47:40>(v2058)
  t102 = extract<39:32>(v2058)
  t103 = extract<31:24>(v2058)
  t104 = extract<23:16>(v2058)
  t105 = extract<15:8>(v2058)
  t106 = extract<63:56>(v2056)
  t107 = extract<55:48>(v2056)
  t108 = extract<47:40>(v2056)
  t109 = extract<39:32>(v2056)
  t110 = extract<31:24>(v2056)
  t111 = extract<23:16>(v2056)
  t112 = extract<15:8>(v2056)
  t113 = extract<63:56>(v2051)
  t114 = extract<55:48>(v2051)
  t115 = extract<47:40>(v2051)
  t116 = extract<39:32>(v2051)
  t117 = extract<31:24>(v2051)
  t118 = extract<23:16>(v2051)
  t119 = extract<15:8>(v2051)
  t120 = extract<63:56>(v2053)
  t121 = extract<55:48>(v2053)
  t122 = extract<47:40>(v2053)
  t123 = extract<39:32>(v2053)
  t124 = extract<31:24>(v2053)
  t125 = extract<23:16>(v2053)
  t126 = extract<15:8>(v2053)
  t127 = extract<63:56>(v2055)
  t128 = extract<55:48>(v2055)
  t129 = extract<47:40>(v2055)
  t130 = extract<39:32>(v2055)
  t131 = extract<31:24>(v2055)
  t132 = extract<23:16>(v2055)
  t133 = extract<15:8>(v2055)
  t134 = extract<63:56>(v2057)
  t135 = extract<55:48>(v2057)
  t136 = extract<47:40>(v2057)
  t137 = extract<39:32>(v2057)
  t138 = extract<31:24>(v2057)
  t139 = extract<23:16>(v2057)
  t140 = extract<15:8>(v2057)
  t141 = extract<63:56>(v2403)
  t142 = extract<55:48>(v2403)
  t143 = extract<47:40>(v2403)
  t144 = extract<39:32>(v2403)
  t145 = extract<31:24>(v2403)
  t146 = extract<23:16>(v2403)
  t147 = extract<15:8>(v2403)
  t148 = extract<63:56>(v2059)
  t149 = extract<55:48>(v2059)
  t150 = extract<47:40>(v2059)
  t151 = extract<39:32>(v2059)
  t152 = extract<31:24>(v2059)
  t153 = extract<23:16>(v2059)
  t154 = extract<15:8>(v2059)
  t155 = extract<63:56>(v2049)
  t156 = extract<55:48>(v2049)
  t157 = extract<47:40>(v2049)
  t158 = extract<39:32>(v2049)
  t159 = extract<31:24>(v2049)
  t160 = extract<23:16>(v2049)
  t161 = extract<15:8>(v2049)
  t162 = extract<63:56>(v4173)
  t163 = extract<55:48>(v4173)
  t164 = extract<47:40>(v4173)
  t165 = extract<39:32>(v4173)
  t166 = extract<31:24>(v4173)
  t167 = extract<23:16>(v4173)
  t168 = extract<15:8>(v4173)
  t169 = extract<63:56>(v4186)
  t170 = extract<55:48>(v4186)
  t171 = extract<47:40>(v4186)
  t172 = extract<39:32>(v4186)
  t173 = extract<31:24>(v4186)
  t174 = extract<23:16>(v4186)
  t175 = extract<15:8>(v4186)
  t176 = extract<63:56>(v4201)
  t177 = extract<55:48>(v4201)
  t178 = extract<47:40>(v4201)
  t179 = extract<39:32>(v4201)
  t180 = extract<31:24>(v4201)
  t181 = extract<23:16>(v4201)
  t182 = extract<15:8>(v4201)
  t183 = extract<63:56>(v4214)
  t184 = extract<55:48>(v4214)
  t185 = extract<47:40>(v4214)
  t186 = extract<39:32>(v4214)
  t187 = extract<31:24>(v4214)
  t188 = extract<23:16>(v4214)
  t189 = extract<15:8>(v4214)
  t190 = extract<63:56>(v4229)
  t191 = extract<55:48>(v4229)
  t192 = extract<47:40>(v4229)
  t193 = extract<39:32>(v4229)
  t194 = extract<31:24>(v4229)
  t195 = extract<23:16>(v4229)
  t196 = extract<15:8>(v4229)
  t197 = extract<63:56>(v4242)
  t198 = extract<55:48>(v4242)
  t199 = extract<47:40>(v4242)
  t200 = extract<39:32>(v4242)
  t201 = extract<31:24>(v4242)
  t202 = extract<23:16>(v4242)
  t203 = extract<15:8>(v4242)
  t204 = extract<63:56>(v4255)
  t205 = extract<55:48>(v4255)
  t206 = extract<47:40>(v4255)
  t207 = extract<39:32>(v4255)
  t208 = extract<31:24>(v4255)
  t209 = extract<23:16>(v4255)
  t210 = extract<15:8>(v4255)
  t211 = extract<63:56>(v5014)
  t212 = extract<55:48>(v5014)
  t213 = extract<47:40>(v5014)
  t214 = extract<39:32>(v5014)
  t215 = extract<31:24>(v5014)
  t216 = extract<23:16>(v5014)
  t217 = extract<15:8>(v5014)
  t218 = (extract<31:0>(v5761) & extract<31:0>(v5757))
  t219 = extract<63:56>(v5810)
  t220 = extract<55:48>(v5810)
  t221 = extract<47:40>(v5810)
  t222 = extract<39:32>(v5810)
  t223 = extract<31:24>(v5810)
  t224 = extract<23:16>(v5810)
  t225 = extract<15:8>(v5810)
  t226 = extract<63:56>(v4199)
  t227 = extract<55:48>(v4199)
  t228 = extract<47:40>(v4199)
  t229 = extract<39:32>(v4199)
  t230 = extract<31:24>(v4199)
  t231 = extract<23:16>(v4199)
  t232 = extract<15:8>(v4199)
  t233 = (v5876 - v5869)
  t234 = ((extract<31:0>(v5890) + extract<31:0>(v5883)) + zext<?>(v5899))
  t235 = (v5876 - v5914)
  t236 = (v5905 - (v5768 + zext<?>(v5923)))
  t237 = extract<63:56>(v6225)
  t238 = extract<55:48>(v6225)
  t239 = extract<47:40>(v6225)
  t240 = extract<39:32>(v6225)
  t241 = extract<31:24>(v6225)
  t242 = extract<23:16>(v6225)
  t243 = extract<15:8>(v6225)
  t244 = extract<63:56>(v6317)
  t245 = extract<55:48>(v6317)
  t246 = extract<47:40>(v6317)
  t247 = extract<39:32>(v6317)
  t248 = extract<31:24>(v6317)
  t249 = extract<23:16>(v6317)
  t250 = extract<15:8>(v6317)
  t251 = extract<63:56>(v6471)
  t252 = extract<55:48>(v6471)
  t253 = extract<47:40>(v6471)
  t254 = extract<39:32>(v6471)
  t255 = extract<31:24>(v6471)
  t256 = extract<23:16>(v6471)
  t257 = extract<15:8>(v6471)
  t258 = extract<63:56>(v6504)
  t259 = extract<55:48>(v6504)
  t260 = extract<47:40>(v6504)
  t261 = extract<39:32>(v6504)
  t262 = extract<31:24>(v6504)
  t263 = extract<23:16>(v6504)
  t264 = extract<15:8>(v6504)
  t265 = extract<63:56>(v6608)
  t266 = extract<55:48>(v6608)
  t267 = extract<47:40>(v6608)
  t268 = extract<39:32>(v6608)
  t269 = extract<31:24>(v6608)
  t270 = extract<23:16>(v6608)
  t271 = extract<15:8>(v6608)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141af5763: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413a7958: mov rbp, rsp
    rbp = v2770;

    // 0x1413a7962: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1413a796a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1413a7976: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1413a79c3: mov r15, r8
    r15 = v2890;

    // 0x1413a79f5: mov r13, rdx
    r13 = v2951;

    // 0x1413a7a31: mov rdx, rsi
    rdx = v3003;

    // 0x1413a7a34: xor rdx, r9
    rdx = v3005;

    // 0x1413a7a3b: mov rcx, rdx
    rcx = v3016;

    // 0x1413a7a42: mov rax, rdx
    rax = v3016;

    // 0x1413a7a59: mov r11, rsi
    r11 = v3003;

    // 0x1413a7a5c: xor r11, rdx
    r11 = v3052;

    // 0x1413a7a63: mov rcx, r11
    rcx = v3063;

    // 0x1413a7a6a: mov rbx, r11
    rbx = v3063;

    // 0x1413a7a82: mov r9, rax
    r9 = v3092;

    // 0x1413a7aa8: mov r11, rsi
    r11 = v3003;

    // 0x1413a7aaf: xor r11, rax
    r11 = v3145;

    // 0x1413a7ab6: mov rcx, r11
    rcx = v3167;

    // 0x1413a7abd: mov rbx, r11
    rbx = v3167;

    // 0x1413a7af0: or rcx, rdx
    rcx = v3125;

    // 0x1413a7b00: xor rsi, rdx
    rsi = v3270;

    // 0x1413a7b07: mov rcx, rsi
    rcx = v3279;

    // 0x1413a7b0e: mov rbx, rsi
    rbx = v3279;

    // 0x1413a7b4c: sub rdi, r15
    rdi = v3378;

    // 0x1413a7b5c: imul r10, rcx
    r10 = v2995;

    // 0x1413a7b82: sub r8, r15
    r8 = v2890;

    // 0x1413a7b85: add r14, r15
    r14 = v3450;

    // 0x1413a7b88: sub r8, rax
    r8 = v3458;

    // 0x1413a7b8b: add r14, rax
    r14 = v3466;

    // 0x1413a7b92: add r14, r8
    r14 = v3482;

    // 0x1413a7b9a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2794;

    // 0x1413a7b9e: mov r10, rdx
    r10 = v3504;

    // 0x1413a7bb2: mov r15, r13
    r15 = v3529;

    // 0x1413a7bc4: add r15, rax
    r15 = v3542;

    // 0x1413a7bce: mov rsi, rdi
    rsi = v3565;

    // 0x1413a7bd5: add rsi, r15
    rsi = v3557;

    // 0x1413a7c1a: mov r8, rsi
    r8 = v3578;

    // 0x1413a7c75: mov r10, qword ptr [rbp - 0x58]
    r10 = v2794;

    // 0x1413a7c79: mov rax, r10
    rax = v3837;

    // 0x1413a7c8b: mov rax, rcx
    rax = v3595;

    // 0x1413a7d0c: mov r11, qword ptr [rbp - 0x48]
    r11 = v2807;

    // 0x1413a7d13: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x1413a7d17: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x1413a7d38: mov r12, qword ptr [rbp - 0x30]
    r12 = v2951;

    // 0x1413a7d40: add rcx, rdx
    rcx = v4076;

    // 0x1413a7d43: mov rdx, qword ptr [rsi]
    rdx = v2710;

    // 0x1413a7d4a: mov rdx, qword ptr [rsi + 8]
    rdx = v2048;

    // 0x1413a7d52: mov rdx, qword ptr [rsi + 0x50]
    rdx = v2054;

    // 0x1413a7d5a: mov r13, qword ptr [rsi + 0x88]
    r13 = v2058;

    // 0x1413a7d61: mov rdx, qword ptr [rsi + 0xf8]
    rdx = v2053;

    // 0x1413a7d6f: mov rdx, qword ptr [rsi + 0x100]
    rdx = v2055;

    // 0x1413a7d81: mov rdx, qword ptr [rsi + 0x150]
    rdx = v2403;

    // 0x1413a7d8f: mov rdx, qword ptr [rsi + 0x158]
    rdx = v2059;

    // 0x1413a7d9a: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x1413a7dbd: mov rax, r10
    rax = v3837;

    // 0x1413a7dc0: xor rax, rdx
    rax = v4281;

    // 0x1413a7dc7: mov rcx, rax
    rcx = v4292;

    // 0x1413a7dce: mov rsi, rax
    rsi = v4292;

    // 0x1413a7de5: mov r8, r10
    r8 = v3837;

    // 0x1413a7de8: xor r8, rdi
    r8 = v4328;

    // 0x1413a7def: mov rcx, r8
    rcx = v4339;

    // 0x1413a7df6: mov rax, r8
    rax = v4339;

    // 0x1413a7e18: mov r8, r10
    r8 = v3837;

    // 0x1413a7e1b: xor r8, rdi
    r8 = v4390;

    // 0x1413a7e22: mov rcx, r8
    rcx = v4401;

    // 0x1413a7e29: mov r9, r8
    r9 = v4401;

    // 0x1413a7e61: mov r8, r10
    r8 = v3837;

    // 0x1413a7e64: xor r8, rsi
    r8 = v4467;

    // 0x1413a7e6b: mov rcx, r8
    rcx = v4478;

    // 0x1413a7e72: mov r9, r8
    r9 = v4478;

    // 0x1413a7ea6: mov r8, r10
    r8 = v3837;

    // 0x1413a7ea9: xor r8, rdi
    r8 = v4550;

    // 0x1413a7eb0: mov rcx, r8
    rcx = v4561;

    // 0x1413a7eb7: mov r9, r8
    r9 = v4561;

    // 0x1413a7ee2: mov r10, rax
    r10 = v4622;

    // 0x1413a7ef3: mov rsi, r13
    rsi = v4199;

    // 0x1413a7ef6: xor rsi, rdi
    rsi = t1;

    // 0x1413a7ef9: imul rsi, rdi
    rsi = t2;

    // 0x1413a7efd: mov rcx, rsi
    rcx = v4653;

    // 0x1413a7f00: shr rcx, 0x3c
    rcx = t3;

    // 0x1413a7f04: mov rax, rsi
    rax = v4653;

    // 0x1413a7f07: shr rax, 0x20
    rax = t4;

    // 0x1413a7f0b: shr rax, cl
    rax = t5;

    // 0x1413a7f0e: xor rax, rsi
    rax = t6;

    // 0x1413a7f1b: mov r9, r13
    r9 = v4199;

    // 0x1413a7f1e: xor r9, r8
    r9 = t7;

    // 0x1413a7f21: imul r9, r8
    r9 = t8;

    // 0x1413a7f25: mov rcx, r9
    rcx = v4700;

    // 0x1413a7f28: shr rcx, 0x3c
    rcx = t9;

    // 0x1413a7f2c: mov rsi, r9
    rsi = v4700;

    // 0x1413a7f2f: shr rsi, 0x20
    rsi = t10;

    // 0x1413a7f33: shr rsi, cl
    rsi = t11;

    // 0x1413a7f36: imul rax, rdi
    rax = t12;

    // 0x1413a7f3a: xor rsi, r9
    rsi = t13;

    // 0x1413a7f3d: imul rsi, r8
    rsi = t14;

    // 0x1413a7f41: xor rax, rsi
    rax = t15;

    // 0x1413a7f4e: mov r8, r13
    r8 = v4199;

    // 0x1413a7f51: xor r8, rdi
    r8 = t16;

    // 0x1413a7f54: imul r8, rdi
    r8 = t17;

    // 0x1413a7f58: mov rcx, r8
    rcx = v4762;

    // 0x1413a7f5b: shr rcx, 0x3c
    rcx = t18;

    // 0x1413a7f5f: mov r9, r8
    r9 = v4762;

    // 0x1413a7f62: shr r9, 0x20
    r9 = t19;

    // 0x1413a7f66: shr r9, cl
    r9 = t20;

    // 0x1413a7f73: xor rcx, rax
    rcx = t21;

    // 0x1413a7f76: xor r9, r8
    r9 = t22;

    // 0x1413a7f79: imul r9, rdi
    r9 = t23;

    // 0x1413a7f7d: xor r9, rsi
    r9 = t24;

    // 0x1413a7f8a: xor rdi, r9
    rdi = t25;

    // 0x1413a7f8d: or rdi, rcx
    rdi = t26;

    // 0x1413a7f9a: mov r8, r13
    r8 = v4199;

    // 0x1413a7f9d: xor r8, rax
    r8 = t27;

    // 0x1413a7fa0: imul r8, rax
    r8 = t28;

    // 0x1413a7fa4: mov rcx, r8
    rcx = v4845;

    // 0x1413a7fa7: shr rcx, 0x3c
    rcx = t29;

    // 0x1413a7fab: mov r9, r8
    r9 = v4845;

    // 0x1413a7fae: shr r9, 0x20
    r9 = t30;

    // 0x1413a7fb2: shr r9, cl
    r9 = t31;

    // 0x1413a7fb5: xor r9, r8
    r9 = t32;

    // 0x1413a7fb8: imul r9, rax
    r9 = t33;

    // 0x1413a7fbc: xor r9, rsi
    r9 = t34;

    // 0x1413a7fc9: xor rcx, r9
    rcx = t35;

    // 0x1413a7fd0: mov r9, r11
    r9 = v4096;

    // 0x1413a7fd6: mov r8, qword ptr [rbp - 0x28]
    r8 = v2846;

    // 0x1413a7fe7: sub rax, rdx
    rax = v4918;

    // 0x1413a7fee: or rcx, rdi
    rcx = t36;

    // 0x1413a7ff6: sete cl
    rcx = t37;

    // 0x1413a7ffc: mov r10, rcx
    r10 = v4943;

    // 0x1413a800d: mov r8, r13
    r8 = v4199;

    // 0x1413a8010: xor r8, rdi
    r8 = t38;

    // 0x1413a8013: imul r8, rdi
    r8 = t39;

    // 0x1413a8017: mov rcx, r8
    rcx = v4974;

    // 0x1413a801a: shr rcx, 0x3c
    rcx = t40;

    // 0x1413a801e: mov r11, r8
    r11 = v4974;

    // 0x1413a8021: shr r11, 0x20
    r11 = t41;

    // 0x1413a8025: shr r11, cl
    r11 = t42;

    // 0x1413a8028: xor r11, r8
    r11 = t43;

    // 0x1413a802b: imul r11, rdi
    r11 = t44;

    // 0x1413a802f: xor r11, rsi
    r11 = t45;

    // 0x1413a8039: add rax, rdx
    rax = v4901;

    // 0x1413a803c: mov rcx, r11
    rcx = v5014;

    // 0x1413a803f: sub rcx, rax
    rcx = v5040;

    // 0x1413a804c: add rdx, rcx
    rdx = t46;

    // 0x1413a8053: add rdx, rax
    rdx = v5032;

    // 0x1413a8060: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3003;

    // 0x1413a8064: xor rsi, rax
    rsi = v5072;

    // 0x1413a806b: mov rcx, rsi
    rcx = v5083;

    // 0x1413a8072: mov rdi, rsi
    rdi = v5083;

    // 0x1413a808b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3360;

    // 0x1413a808f: mov rax, r12
    rax = v4146;

    // 0x1413a809b: mov r12, r9
    r12 = v4905;

    // 0x1413a80a8: sub r11, rdx
    r11 = v5172;

    // 0x1413a80b6: mov rax, rdi
    rax = v5123;

    // 0x1413a80b9: sub rax, rdx
    rax = v5199;

    // 0x1413a80bc: sub rax, r11
    rax = v5201;

    // 0x1413a80d6: mov rdi, r15
    rdi = v4227;

    // 0x1413a80d9: xor rdi, rax
    rdi = v5227;

    // 0x1413a80e0: mov rcx, rdi
    rcx = v5238;

    // 0x1413a80e7: mov r8, rdi
    r8 = v5238;

    // 0x1413a80ee: shr r8, cl
    r8 = v5253;

    // 0x1413a80fe: mov r10, r15
    r10 = v4227;

    // 0x1413a8101: xor r10, r9
    r10 = v5274;

    // 0x1413a8108: mov rcx, r10
    rcx = v5285;

    // 0x1413a810f: mov rdi, r10
    rdi = v5285;

    // 0x1413a8131: mov r9, r15
    r9 = v4227;

    // 0x1413a8134: xor r9, rax
    r9 = v5336;

    // 0x1413a813b: mov rcx, r9
    rcx = v5347;

    // 0x1413a8142: mov r10, r9
    r10 = v5347;

    // 0x1413a8177: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3437;

    // 0x1413a8182: add r9, rdx
    r9 = v5064;

    // 0x1413a818f: sub rax, r9
    rax = v5437;

    // 0x1413a81b2: mov rbx, r15
    rbx = v4227;

    // 0x1413a81b5: xor rbx, r10
    rbx = v5480;

    // 0x1413a81bc: mov rcx, rbx
    rcx = v5491;

    // 0x1413a81c3: mov r12, rbx
    r12 = v5491;

    // 0x1413a81fc: xor r15, rbx
    r15 = v5566;

    // 0x1413a8203: mov rcx, r15
    rcx = v5575;

    // 0x1413a820a: mov rdi, r15
    rdi = v5575;

    // 0x1413a821e: mov rcx, rdi
    rcx = v5615;

    // 0x1413a8221: sub rcx, rdx
    rcx = v5622;

    // 0x1413a8224: sub rcx, r11
    rcx = v5624;

    // 0x1413a8227: sub rcx, rsi
    rcx = v5632;

    // 0x1413a822a: sub rcx, rax
    rcx = v5640;

    // 0x1413a823a: mov r11, qword ptr [rbp - 0x68]
    r11 = v4160;

    // 0x1413a823e: add r9, r11
    r9 = v5666;

    // 0x1413a8241: add r9, rax
    r9 = v5668;

    // 0x1413a8255: add rax, rdx
    rax = v5686;

    // 0x1413a825c: mov rdx, r13
    rdx = v4199;

    // 0x1413a825f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4186;

    // 0x1413a8263: and rdx, rsi
    rdx = t47;

    // 0x1413a8266: add rdx, rdx
    rdx = t48;

    // 0x1413a8269: lea rax, [rsi + r13]
    rax = t49;

    // 0x1413a826d: mov rcx, rax
    rcx = v5736;

    // 0x1413a8270: sub rax, rdx
    rax = t50;

    // 0x1413a8273: mov rdx, rsi
    rdx = v5719;

    // 0x1413a8276: shr rsi, 0x23
    rsi = t51;

    // 0x1413a827a: mov r8, rsi
    r8 = v5750;

    // 0x1413a827d: mov rsi, r13
    rsi = v4199;

    // 0x1413a8280: shr rsi, 0x23
    rsi = t52;

    // 0x1413a8284: and esi, r8d
    rsi = t53;

    // 0x1413a8287: mov r9, qword ptr [rbp - 0x70]
    r9 = v4214;

    // 0x1413a828b: mov rbx, qword ptr [rbp - 8]
    rbx = v4173;

    // 0x1413a828f: sub rbx, r9
    rbx = t54;

    // 0x1413a8292: or r14, qword ptr [rbp - 0x28]
    r14 = v4943;

    // 0x1413a8296: mov r8, r14
    r8 = v5788;

    // 0x1413a8299: mov r15, qword ptr [rbp - 0x60]
    r15 = v4622;

    // 0x1413a829d: or r8, r15
    r8 = v5797;

    // 0x1413a82a4: add rbx, r9
    rbx = v5776;

    // 0x1413a82ab: mov r9, qword ptr [rbp - 0x10]
    r9 = v4242;

    // 0x1413a82af: sub r9, rbx
    r9 = t55;

    // 0x1413a82cc: mov rbx, r13
    rbx = v4199;

    // 0x1413a82cf: and rbx, r9
    rbx = t56;

    // 0x1413a82d2: and rcx, r9
    rcx = t57;

    // 0x1413a82d5: shr rdx, 0x24
    rdx = t58;

    // 0x1413a82d9: shr r13, 0x24
    r13 = t59;

    // 0x1413a82e0: adc r13d, edx
    r13 = t60;

    // 0x1413a82e3: and rax, r9
    rax = t61;

    // 0x1413a82e9: sbb r13d, esi
    r13 = t62;

    // 0x1413a82ec: shl r13, 0x24
    r13 = t63;

    // 0x1413a82f0: or r13, rax
    r13 = t64;

    // 0x1413a82f3: mov rax, qword ptr [rbp - 0x88]
    rax = v4107;

    // 0x1413a830d: mov rax, qword ptr [rbp - 0x30]
    rax = v5447;

    // 0x1413a8319: sub rdi, rcx
    rdi = v5972;

    // 0x1413a8341: add r11, r12
    r11 = v6021;

    // 0x1413a8348: sub r12, r11
    r12 = v6017;

    // 0x1413a8355: add rdi, r12
    rdi = v6043;

    // 0x1413a8358: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5182;

    // 0x1413a8360: sub r12, rdi
    r12 = v6035;

    // 0x1413a836d: add r15, r12
    r15 = v6067;

    // 0x1413a8370: mov r9, qword ptr [rbp - 0x50]
    r9 = v5145;

    // 0x1413a8378: sub r12, r15
    r12 = v6059;

    // 0x1413a8385: add rsi, r12
    rsi = v6091;

    // 0x1413a838c: sub r12, rsi
    r12 = v6083;

    // 0x1413a8399: add r14, r12
    r14 = v6113;

    // 0x1413a83ab: or r10, rax
    r10 = v5980;

    // 0x1413a83b8: imul rbx, r13
    rbx = t65;

    // 0x1413a83bc: mov rcx, qword ptr [rbp - 8]
    rcx = v5810;

    // 0x1413a83c0: sub rbx, rcx
    rbx = t66;

    // 0x1413a83c3: mov rax, qword ptr [rbp - 0x10]
    rax = v5839;

    // 0x1413a83c7: sub rbx, rax
    rbx = v6157;

    // 0x1413a83ca: mov r12, qword ptr [rbp - 0x78]
    r12 = v4255;

    // 0x1413a83ce: sub r12, rcx
    r12 = t67;

    // 0x1413a83d1: sub r12, rax
    r12 = v6177;

    // 0x1413a83d4: add rax, rcx
    rax = v6155;

    // 0x1413a83db: sub r12, rbx
    r12 = v6185;

    // 0x1413a83de: add rax, rbx
    rax = v6193;

    // 0x1413a83e5: add rax, r12
    rax = v6213;

    // 0x1413a83e8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1413a83ec: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5698;

    // 0x1413a8401: imul rbx, r13
    rbx = t68;

    // 0x1413a840f: imul r12, r13
    r12 = t69;

    // 0x1413a8413: add r12, qword ptr [rbp - 0x98]
    r12 = t70;

    // 0x1413a841a: mov rax, qword ptr [rbp - 0xd0]
    rax = v3132;

    // 0x1413a8421: or rax, qword ptr [rbp - 0xd8]
    rax = v2921;

    // 0x1413a8428: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3241;

    // 0x1413a842f: or r13, rax
    r13 = v6281;

    // 0x1413a8432: mov rax, qword ptr [rbp - 0xc0]
    rax = v3343;

    // 0x1413a8439: or rax, r13
    rax = v6290;

    // 0x1413a843c: or rax, r10
    rax = v6299;

    // 0x1413a843f: imul rax, r12
    rax = v6271;

    // 0x1413a8443: add rax, rbx
    rax = t71;

    // 0x1413a844d: or r8, rdx
    r8 = v6053;

    // 0x1413a845a: mov r12, qword ptr [rbp - 0x58]
    r12 = v2794;

    // 0x1413a8462: mov rax, qword ptr [rbp - 0xa8]
    rax = v4076;

    // 0x1413a8473: lea r13, [r8 + rax]
    r13 = v6351;

    // 0x1413a8477: sub rbx, r8
    rbx = v6365;

    // 0x1413a847a: sub r12, r8
    r12 = v6353;

    // 0x1413a8481: add r13, rbx
    r13 = v6373;

    // 0x1413a8484: sub r12, rbx
    r12 = v6383;

    // 0x1413a848b: add r12, r13
    r12 = v6395;

    // 0x1413a849f: mov rax, qword ptr [rbp - 0x48]
    rax = v2807;

    // 0x1413a84b3: mov r8, rbx
    r8 = v6447;

    // 0x1413a84b6: mov r12, qword ptr [rbp - 0x70]
    r12 = v4214;

    // 0x1413a84ba: sub r8, r12
    r8 = t72;

    // 0x1413a84c1: add r8, r12
    r8 = v6457;

    // 0x1413a84cb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4229;

    // 0x1413a84d2: sub rbx, r8
    rbx = t73;

    // 0x1413a84d9: add rbx, r8
    rbx = v6490;

    // 0x1413a84f0: mov r13, qword ptr [rbp - 0x78]
    r13 = v4255;

    // 0x1413a84f4: sub r8, r13
    r8 = t74;

    // 0x1413a8501: add rbx, r8
    rbx = t75;

    // 0x1413a8508: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4201;

    // 0x1413a850f: sub r12, r13
    r12 = t76;

    // 0x1413a8512: sub r12, rbx
    r12 = v6558;

    // 0x1413a8515: mov r8, r9
    r8 = v6077;

    // 0x1413a851c: add r12, rbx
    r12 = v6552;

    // 0x1413a851f: add r13, r12
    r13 = v6532;

    // 0x1413a8529: add r12, r13
    r12 = v6588;

    // 0x1413a853d: add rbx, qword ptr [rbp - 0xa0]
    rbx = t77;

    // 0x1413a8549: mov r9, qword ptr [rbp - 0x68]
    r9 = v4160;

    // 0x1413a854d: add rbx, r9
    rbx = v6641;

    // 0x1413a857d: mov rax, qword ptr [rbp - 0x88]
    rax = v4107;

    // 0x1413a8584: add r8, rax
    r8 = v6680;

    // 0x1413a858d: sub rax, r12
    rax = v6698;

    // 0x1413a85a1: add r12, rbx
    r12 = v6643;

    // 0x1413a85b1: add rax, r13
    rax = v6738;

    // 0x1413a85c5: add rax, qword ptr [rbp - 0x38]
    rax = v6765;

    // 0x1413a85c9: add rax, qword ptr [rbp - 0x90]
    rax = v6767;

    // 0x1413a8600: add r8, r11
    r8 = v6682;

    // 0x1413a8603: add r8, rdi
    r8 = v6836;

    // 0x1413a8606: add r8, r15
    r8 = v6844;

    // 0x1413a8609: add r8, rsi
    r8 = v6852;

    // 0x1413a860c: add r8, r14
    r8 = v6860;

    // 0x1413a8620: mov r12, rcx
    r12 = v6233;

    // 0x1413a862a: pop rbp
    rbp = v2057;

    // 0x140461a31: mov rsp, r12
    rsp = v6894;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6225;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v6317;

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
    rax = v6415;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6471;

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
    rbx = v6504;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6608;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140461a41: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t78;
    *(uint8_t*)0x7fff001fee4e = t79;
    *(uint8_t*)0x7fff001fee4d = t80;
    *(uint8_t*)0x7fff001fee4c = t81;
    *(uint8_t*)0x7fff001fee4b = t82;
    *(uint8_t*)0x7fff001fee4a = t83;
    *(uint8_t*)0x7fff001fee49 = t84;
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
    *(uint8_t*)0x7fff001fee77 = t85;
    *(uint8_t*)0x7fff001fee76 = t86;
    *(uint8_t*)0x7fff001fee75 = t87;
    *(uint8_t*)0x7fff001fee74 = t88;
    *(uint8_t*)0x7fff001fee73 = t89;
    *(uint8_t*)0x7fff001fee72 = t90;
    *(uint8_t*)0x7fff001fee71 = t91;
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
    *(uint8_t*)0x7fff001fee97 = t92;
    *(uint8_t*)0x7fff001fee96 = t93;
    *(uint8_t*)0x7fff001fee95 = t94;
    *(uint8_t*)0x7fff001fee94 = t95;
    *(uint8_t*)0x7fff001fee93 = t96;
    *(uint8_t*)0x7fff001fee92 = t97;
    *(uint8_t*)0x7fff001fee91 = t98;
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
    *(uint8_t*)0x7fff001feecf = t99;
    *(uint8_t*)0x7fff001feece = t100;
    *(uint8_t*)0x7fff001feecd = t101;
    *(uint8_t*)0x7fff001feecc = t102;
    *(uint8_t*)0x7fff001feecb = t103;
    *(uint8_t*)0x7fff001feeca = t104;
    *(uint8_t*)0x7fff001feec9 = t105;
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
    *(uint8_t*)0x7fff001fee27 = t106;
    *(uint8_t*)0x7fff001fee26 = t107;
    *(uint8_t*)0x7fff001fee25 = t108;
    *(uint8_t*)0x7fff001fee24 = t109;
    *(uint8_t*)0x7fff001fee23 = t110;
    *(uint8_t*)0x7fff001fee22 = t111;
    *(uint8_t*)0x7fff001fee21 = t112;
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
    *(uint8_t*)0x7fff001fef2f = t113;
    *(uint8_t*)0x7fff001fef2e = t114;
    *(uint8_t*)0x7fff001fef2d = t115;
    *(uint8_t*)0x7fff001fef2c = t116;
    *(uint8_t*)0x7fff001fef2b = t117;
    *(uint8_t*)0x7fff001fef2a = t118;
    *(uint8_t*)0x7fff001fef29 = t119;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t120;
    *(uint8_t*)0x7fff001fef3e = t121;
    *(uint8_t*)0x7fff001fef3d = t122;
    *(uint8_t*)0x7fff001fef3c = t123;
    *(uint8_t*)0x7fff001fef3b = t124;
    *(uint8_t*)0x7fff001fef3a = t125;
    *(uint8_t*)0x7fff001fef39 = t126;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t127;
    *(uint8_t*)0x7fff001fef46 = t128;
    *(uint8_t*)0x7fff001fef45 = t129;
    *(uint8_t*)0x7fff001fef44 = t130;
    *(uint8_t*)0x7fff001fef43 = t131;
    *(uint8_t*)0x7fff001fef42 = t132;
    *(uint8_t*)0x7fff001fef41 = t133;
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
    *(uint8_t*)0x7fff001fef67 = t134;
    *(uint8_t*)0x7fff001fef66 = t135;
    *(uint8_t*)0x7fff001fef65 = t136;
    *(uint8_t*)0x7fff001fef64 = t137;
    *(uint8_t*)0x7fff001fef63 = t138;
    *(uint8_t*)0x7fff001fef62 = t139;
    *(uint8_t*)0x7fff001fef61 = t140;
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
    *(uint8_t*)0x7fff001fef97 = t141;
    *(uint8_t*)0x7fff001fef96 = t142;
    *(uint8_t*)0x7fff001fef95 = t143;
    *(uint8_t*)0x7fff001fef94 = t144;
    *(uint8_t*)0x7fff001fef93 = t145;
    *(uint8_t*)0x7fff001fef92 = t146;
    *(uint8_t*)0x7fff001fef91 = t147;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t148;
    *(uint8_t*)0x7fff001fef9e = t149;
    *(uint8_t*)0x7fff001fef9d = t150;
    *(uint8_t*)0x7fff001fef9c = t151;
    *(uint8_t*)0x7fff001fef9b = t152;
    *(uint8_t*)0x7fff001fef9a = t153;
    *(uint8_t*)0x7fff001fef99 = t154;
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
    *(uint8_t*)0x7fff001fefb7 = t155;
    *(uint8_t*)0x7fff001fefb6 = t156;
    *(uint8_t*)0x7fff001fefb5 = t157;
    *(uint8_t*)0x7fff001fefb4 = t158;
    *(uint8_t*)0x7fff001fefb3 = t159;
    *(uint8_t*)0x7fff001fefb2 = t160;
    *(uint8_t*)0x7fff001fefb1 = t161;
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

    // 0x14046eb3f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141af5774: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141af5785: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413a7957: push rbp
    *(uint8_t*)0x7fff001fee37 = t134;
    *(uint8_t*)0x7fff001fee36 = t135;
    *(uint8_t*)0x7fff001fee35 = t136;
    *(uint8_t*)0x7fff001fee34 = t137;
    *(uint8_t*)0x7fff001fee33 = t138;
    *(uint8_t*)0x7fff001fee32 = t139;
    *(uint8_t*)0x7fff001fee31 = t140;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413a7972: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x1413a7997: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe5376e9c94ee05e6;

    // 0x1413a799a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x2a;
    *(uint8_t*)0x7fff001fedee = 0x1c;
    *(uint8_t*)0x7fff001feded = 0xd;
    *(uint8_t*)0x7fff001fedec = 0x80;
    *(uint8_t*)0x7fff001fedeb = 0x95;
    *(uint8_t*)0x7fff001fedea = 0xda;
    *(uint8_t*)0x7fff001fede9 = 0xd2;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1413a79a1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x1413a79af: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1413a79d6: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb2eb2f0887f08481;

    // 0x1413a79dc: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2921;

    // 0x1413a79ef: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb2eb2f0887f08482;

    // 0x1413a79f8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2951;

    // 0x1413a7a97: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3132;

    // 0x1413a7aab: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3003;

    // 0x1413a7ace: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3114;

    // 0x1413a7ae7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3241;

    // 0x1413a7b2e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413a7b34: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3343;

    // 0x1413a7b45: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3360;

    // 0x1413a7b73: cmp qword ptr [rbp - 0x48], rcx
    *(bytes<0>*)<sym> = 0x649c0cb89d9364d8;

    // 0x1413a7b7a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3437;

    // 0x1413a7bc0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3542;

    // 0x1413a7bed: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1413a7c27: mov dword ptr [rbp - 8], r9d
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1413a7c38: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413a7c3f: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x63fccee;

    // 0x1413a7c94: cmp qword ptr [rbp - 0x10], r15
    *(bytes<0>*)<sym> = v3542;

    // 0x1413a7ca0: cmp r15, rcx
    *(bytes<0>*)<sym> = v3588;

    // 0x1413a7cb9: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413a7cc4: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413a7cd9: cmp r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0xcea6923;

    // 0x1413a7cfb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xe1;
    *(uint8_t*)0x7fff001fed8e = 0x9d;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0x24;
    *(uint8_t*)0x7fff001fed8b = 0x66;
    *(uint8_t*)0x7fff001fed8a = 0x3f;
    *(uint8_t*)0x7fff001fed89 = 0xcc;
    *(uint64_t*)0x7fff001fed88 = v4076;

    // 0x1413a7d1e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v4107;

    // 0x1413a7d46: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x7;
    *(uint8_t*)0x7fff001fedce = 0x38;
    *(uint8_t*)0x7fff001fedcd = 0xe7;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0xd8;
    *(uint8_t*)0x7fff001fedca = 0x64;
    *(uint8_t*)0x7fff001fedc9 = 0xe3;
    *(uint64_t*)0x7fff001fedc8 = v4160;

    // 0x1413a7d4e: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t162;
    *(uint8_t*)0x7fff001fee2e = t163;
    *(uint8_t*)0x7fff001fee2d = t164;
    *(uint8_t*)0x7fff001fee2c = t165;
    *(uint8_t*)0x7fff001fee2b = t166;
    *(uint8_t*)0x7fff001fee2a = t167;
    *(uint8_t*)0x7fff001fee29 = t168;
    *(uint64_t*)0x7fff001fee28 = v4173;

    // 0x1413a7d56: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t169;
    *(uint8_t*)0x7fff001fedfe = t170;
    *(uint8_t*)0x7fff001fedfd = t171;
    *(uint8_t*)0x7fff001fedfc = t172;
    *(uint8_t*)0x7fff001fedfb = t173;
    *(uint8_t*)0x7fff001fedfa = t174;
    *(uint8_t*)0x7fff001fedf9 = t175;
    *(uint64_t*)0x7fff001fedf8 = v4186;

    // 0x1413a7d68: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t176;
    *(uint8_t*)0x7fff001fed7e = t177;
    *(uint8_t*)0x7fff001fed7d = t178;
    *(uint8_t*)0x7fff001fed7c = t179;
    *(uint8_t*)0x7fff001fed7b = t180;
    *(uint8_t*)0x7fff001fed7a = t181;
    *(uint8_t*)0x7fff001fed79 = t182;
    *(uint64_t*)0x7fff001fed78 = v4201;

    // 0x1413a7d76: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t183;
    *(uint8_t*)0x7fff001fedc6 = t184;
    *(uint8_t*)0x7fff001fedc5 = t185;
    *(uint8_t*)0x7fff001fedc4 = t186;
    *(uint8_t*)0x7fff001fedc3 = t187;
    *(uint8_t*)0x7fff001fedc2 = t188;
    *(uint8_t*)0x7fff001fedc1 = t189;
    *(uint64_t*)0x7fff001fedc0 = v4214;

    // 0x1413a7d88: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t190;
    *(uint8_t*)0x7fff001fed86 = t191;
    *(uint8_t*)0x7fff001fed85 = t192;
    *(uint8_t*)0x7fff001fed84 = t193;
    *(uint8_t*)0x7fff001fed83 = t194;
    *(uint8_t*)0x7fff001fed82 = t195;
    *(uint8_t*)0x7fff001fed81 = t196;
    *(uint64_t*)0x7fff001fed80 = v4229;

    // 0x1413a7d96: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
    *(uint64_t*)0x7fff001fee20 = v4242;

    // 0x1413a7da1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t204;
    *(uint8_t*)0x7fff001fedbe = t205;
    *(uint8_t*)0x7fff001fedbd = t206;
    *(uint8_t*)0x7fff001fedbc = t207;
    *(uint8_t*)0x7fff001fedbb = t208;
    *(uint8_t*)0x7fff001fedba = t209;
    *(uint8_t*)0x7fff001fedb9 = t210;
    *(uint64_t*)0x7fff001fedb8 = v4255;

    // 0x1413a7daf: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v4152;

    // 0x1413a7ed5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xed21c49199f3783d;

    // 0x1413a7ee5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4622;

    // 0x1413a7fff: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4943;

    // 0x1413a8032: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t211;
    *(uint8_t*)0x7fff001fed96 = t212;
    *(uint8_t*)0x7fff001fed95 = t213;
    *(uint8_t*)0x7fff001fed94 = t214;
    *(uint8_t*)0x7fff001fed93 = t215;
    *(uint8_t*)0x7fff001fed92 = t216;
    *(uint8_t*)0x7fff001fed91 = t217;
    *(uint64_t*)0x7fff001fed90 = v5014;

    // 0x1413a8087: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x7d;
    *(uint8_t*)0x7fff001fedf6 = 0xe;
    *(uint8_t*)0x7fff001fedf5 = 0xfb;
    *(uint8_t*)0x7fff001fedf4 = 0xeb;
    *(uint8_t*)0x7fff001fedf3 = 0x34;
    *(uint8_t*)0x7fff001fedf2 = 0x85;
    *(uint8_t*)0x7fff001fedf1 = 0x5c;
    *(uint64_t*)0x7fff001fedf0 = v5123;

    // 0x1413a8094: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5145;

    // 0x1413a80ae: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5182;

    // 0x1413a8196: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5447;

    // 0x1413a81e4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4cca6f795411df98;

    // 0x1413a8258: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x5a;
    *(uint8_t*)0x7fff001fee1e = 0x45;
    *(uint8_t*)0x7fff001fee1d = 0xee;
    *(uint8_t*)0x7fff001fee1c = 0x3c;
    *(uint8_t*)0x7fff001fee1b = 0xde;
    *(uint8_t*)0x7fff001fee1a = 0x36;
    *(uint8_t*)0x7fff001fee19 = 0x6b;
    *(uint64_t*)0x7fff001fee18 = v5698;

    // 0x1413a8284: and esi, r8d
    *(bytes<0>*)<sym> = t218;

    // 0x1413a82a7: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t219;
    *(uint8_t*)0x7fff001fee2e = t220;
    *(uint8_t*)0x7fff001fee2d = t221;
    *(uint8_t*)0x7fff001fee2c = t222;
    *(uint8_t*)0x7fff001fee2b = t223;
    *(uint8_t*)0x7fff001fee2a = t224;
    *(uint8_t*)0x7fff001fee29 = t225;
    *(uint64_t*)0x7fff001fee28 = v5810;

    // 0x1413a82b7: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5839;

    // 0x1413a82c5: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t226;
    *(uint8_t*)0x7fff001fed9e = t227;
    *(uint8_t*)0x7fff001fed9d = t228;
    *(uint8_t*)0x7fff001fed9c = t229;
    *(uint8_t*)0x7fff001fed9b = t230;
    *(uint8_t*)0x7fff001fed9a = t231;
    *(uint8_t*)0x7fff001fed99 = t232;
    *(uint64_t*)0x7fff001fed98 = v4199;

    // 0x1413a82dd: cmp rcx, rbx
    *(bytes<0>*)<sym> = t233;

    // 0x1413a82e0: adc r13d, edx
    *(bytes<0>*)<sym> = t234;

    // 0x1413a82e6: cmp rcx, rax
    *(bytes<0>*)<sym> = t235;

    // 0x1413a82e9: sbb r13d, esi
    *(bytes<0>*)<sym> = t236;

    // 0x1413a8315: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5982;

    // 0x1413a83a0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6123;

    // 0x1413a83f0: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = 0x5a;
    *(uint8_t*)0x7fff001fee46 = 0x45;
    *(uint8_t*)0x7fff001fee45 = 0xee;
    *(uint8_t*)0x7fff001fee44 = 0x3c;
    *(uint8_t*)0x7fff001fee43 = 0xde;
    *(uint8_t*)0x7fff001fee42 = 0x36;
    *(uint8_t*)0x7fff001fee41 = 0x6b;
    *(uint64_t*)0x7fff001fee40 = v6235;

    // 0x1413a83f3: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
    *(uint64_t*)0x7fff001fee48 = v6225;

    // 0x1413a8446: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
    *(uint64_t*)0x7fff001feec8 = v6317;

    // 0x1413a848e: mov qword ptr [rcx + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0xe1;
    *(uint8_t*)0x7fff001fef36 = 0x9d;
    *(uint8_t*)0x7fff001fef35 = 0x4d;
    *(uint8_t*)0x7fff001fef34 = 0x24;
    *(uint8_t*)0x7fff001fef33 = 0x66;
    *(uint8_t*)0x7fff001fef32 = 0x3f;
    *(uint8_t*)0x7fff001fef31 = 0xcc;
    *(uint64_t*)0x7fff001fef30 = v6415;

    // 0x1413a84c4: mov qword ptr [rcx + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t251;
    *(uint8_t*)0x7fff001fef46 = t252;
    *(uint8_t*)0x7fff001fef45 = t253;
    *(uint8_t*)0x7fff001fef44 = t254;
    *(uint8_t*)0x7fff001fef43 = t255;
    *(uint8_t*)0x7fff001fef42 = t256;
    *(uint8_t*)0x7fff001fef41 = t257;
    *(uint64_t*)0x7fff001fef40 = v6471;

    // 0x1413a84dc: mov qword ptr [rcx + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v6504;

    // 0x1413a852c: mov qword ptr [rcx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
    *(uint64_t*)0x7fff001fefb0 = v6608;

    // 0x1413a85b4: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xde;
    *(uint8_t*)0x7fff001fefde = 0xd3;
    *(uint8_t*)0x7fff001fefdd = 0x32;
    *(uint8_t*)0x7fff001fefdc = 0x81;
    *(uint8_t*)0x7fff001fefdb = 0xae;
    *(uint8_t*)0x7fff001fefda = 0x97;
    *(uint8_t*)0x7fff001fefd9 = 0xa8;
    *(uint64_t*)0x7fff001fefd8 = v6746;

    // 0x1413a85d0: mov qword ptr [rcx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8;
    *(uint8_t*)0x7fff001fefe6 = 0x71;
    *(uint8_t*)0x7fff001fefe5 = 0xb1;
    *(uint8_t*)0x7fff001fefe4 = 0xe8;
    *(uint8_t*)0x7fff001fefe3 = 0xf4;
    *(uint8_t*)0x7fff001fefe2 = 0x76;
    *(uint8_t*)0x7fff001fefe1 = 0x7c;
    *(uint64_t*)0x7fff001fefe0 = v6775;

    // 0x1413a85e1: mov qword ptr [rcx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xab;
    *(uint8_t*)0x7fff001fefee = 0xc9;
    *(uint8_t*)0x7fff001fefed = 0x66;
    *(uint8_t*)0x7fff001fefec = 0x39;
    *(uint8_t*)0x7fff001fefeb = 0x6;
    *(uint8_t*)0x7fff001fefea = 0xa4;
    *(uint8_t*)0x7fff001fefe9 = 0xaa;
    *(uint64_t*)0x7fff001fefe8 = v6794;

    // 0x1413a85f9: mov qword ptr [rcx + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x89;
    *(uint8_t*)0x7fff001feff6 = 0x33;
    *(uint8_t*)0x7fff001feff5 = 0xec;
    *(uint8_t*)0x7fff001feff4 = 0xf8;
    *(uint8_t*)0x7fff001feff3 = 0xa7;
    *(uint8_t*)0x7fff001feff2 = 0x35;
    *(uint8_t*)0x7fff001feff1 = 0xf6;
    *(uint64_t*)0x7fff001feff0 = v6817;

    // 0x140461a34: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x140461a39;

    // 0x140461a41: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x140461a45;

    // 0xe19d4d24663fe55e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = 0xfe;
```
