# Devirtualized pseudocode — chain driver_14047810a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047810a` |
| seed | `0x6d669845f0a7bb34` |
| insns_emulated | `4000` |
| expected_insns | `1198` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1568` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1143 |
| raw mem_writes | 6661 |
| stmts after lifting | 7804 |
| constant-only writes before fold | 6963 |
| constant-only writes after fold  | 6963 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6235 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff0e0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x156a
```

## CSE common sub-expressions

```
    t1 = (v3957 - v3959)
    t2 = (v3961 + v3948)
    t3 = (v3977 + v3969)
    t4 = (v4859 ^ v4855)
    t5 = (v4861 * v4855)
    t6 = (v4872 >> 0x3c)
    t7 = (v4881 >> 0x20)
    t8 = (v4883 >> (zext<64>(extract<7:0>(v4874)) & 0x3f))
    t9 = (v4899 ^ v4897)
   t10 = (v4901 * v4897)
   t11 = (v4912 >> 0x3c)
   t12 = (v4921 >> 0x20)
   t13 = (v4923 >> (zext<64>(extract<7:0>(v4914)) & 0x3f))
   t14 = (v4890 ^ v4868)
   t15 = (v4937 * v4855)
   t16 = (v4930 ^ v4908)
   t17 = (v4948 * v4897)
   t18 = (v4955 ^ v4944)
   t19 = concat(0x0, ((v5021 == 1) ? 0x1 : 0x0))
   t20 = (v5031 ^ v5029)
   t21 = (v5033 * v5029)
   t22 = (v5044 >> 0x3c)
   t23 = (v5053 >> 0x20)
   t24 = (v5055 >> (zext<64>(extract<7:0>(v5046)) & 0x3f))
   t25 = (v5062 ^ v5040)
   t26 = (v5084 * v5029)
   t27 = (v5091 ^ v4944)
   t28 = concat(0x0, ((v5124 == 1) ? 0x1 : 0x0))
   t29 = (v5134 ^ v5132)
   t30 = (v5136 * v5132)
   t31 = (v5147 >> 0x3c)
   t32 = (v5156 >> 0x20)
   t33 = (v5158 >> (zext<64>(extract<7:0>(v5149)) & 0x3f))
   t34 = (v5165 ^ v5143)
   t35 = (v5172 * v5132)
   t36 = (v5179 ^ v4944)
   t37 = concat(0x0, ((v5198 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5208)
   t39 = (v4857 ^ v5218)
   t40 = (v5220 * v5218)
   t41 = (v5231 >> 0x3c)
   t42 = (v5240 >> 0x20)
   t43 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
   t44 = (v5249 ^ v5227)
   t45 = (v5274 * v5218)
   t46 = (v5281 ^ v4944)
   t47 = (v5321 + v5313)
   t48 = (v5621 + v5285)
   t49 = (v5697 + v5647)
   t50 = (v6340 * v6342)
   t51 = (v6344 + v6352)
   t52 = (v6362 + v6360)
   t53 = (v6352 + v6342)
   t54 = (v6394 + v6360)
   t55 = (v6572 - v6576)
   t56 = (v6586 + v6578)
   t57 = (v6614 - v6600)
   t58 = (v6626 + v6618)
   t59 = (v6680 - v6600)
   t60 = (v6700 + v6692)
   t61 = -(v6600)
   t62 = (v6740 - v6600)
   t63 = (v6957 * v6959)
   t64 = (v7007 * v7005)
   t65 = (v7009 + v6961)
   t66 = (v7001 * v6955)
   t67 = (v7025 * v6959)
   t68 = (v6959 * v7005)
   t69 = (v7027 + v7021)
   t70 = (v7031 + v7049)
   t71 = (v7166 * v7168)
   t72 = (v7156 + v7168)
   t73 = (v7170 + v7156)
   t74 = (v7192 + v7200)
   t75 = (v7224 + v7200)
   t76 = concat(extract<63:8>(v7846), 0x1)
   t77 = concat(0x0, ((v5124 == 0) ? 0x1 : 0x0))
   t78 = concat(0x0, (((v5124 == 0) ? 0x1 : 0x0) | ((v5021 == 0) ? 0x1 : 0x0)))
   t79 = concat(0x0, ((((v5124 == 0) ? 0x1 : 0x0) | ((v5021 == 0) ? 0x1 : 0x0)) | ((v5198 == 0) ? 0x1 : 0x0)))
   t80 = concat(0x0, (((((v5124 == 0) ? 0x1 : 0x0) | ((v5021 == 0) ? 0x1 : 0x0)) | ((v5198 == 0) ? 0x1 : 0x0)) | 0x1))
   t81 = concat(0x0, (0x1 & (((((v5124 == 0) ? 0x1 : 0x0) | ((v5021 == 0) ? 0x1 : 0x0)) | ((v5198 == 0) ? 0x1 : 0x0)) | 0x1)))
   t82 = zext<?>(v7950)
   t83 = (v8063 * v8065)
   t84 = (v8067 - v8056)
   t85 = (v8071 + v8079)
   t86 = (v8095 * v8065)
   t87 = (v8065 - v8087)
   t88 = (v8101 + v8079)
   t89 = (v8097 - v8087)
   t90 = (v8125 + v8079)
   t91 = (v8071 + v8139)
   t92 = (v8101 + v8139)
   t93 = (v8139 + v8125)
   t94 = (v8310 - v8296)
   t95 = (v8332 + v8324)
   t96 = (v8322 + v8366)
   t97 = (v8474 + v8466)
   t98 = extract<63:56>(v2048)
   t99 = extract<55:48>(v2048)
  t100 = extract<47:40>(v2048)
  t101 = extract<39:32>(v2048)
  t102 = extract<31:24>(v2048)
  t103 = extract<23:16>(v2048)
  t104 = extract<15:8>(v2048)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2054)
  t113 = extract<55:48>(v2054)
  t114 = extract<47:40>(v2054)
  t115 = extract<39:32>(v2054)
  t116 = extract<31:24>(v2054)
  t117 = extract<23:16>(v2054)
  t118 = extract<15:8>(v2054)
  t119 = extract<63:56>(v2058)
  t120 = extract<55:48>(v2058)
  t121 = extract<47:40>(v2058)
  t122 = extract<39:32>(v2058)
  t123 = extract<31:24>(v2058)
  t124 = extract<23:16>(v2058)
  t125 = extract<15:8>(v2058)
  t126 = extract<63:56>(v2056)
  t127 = extract<55:48>(v2056)
  t128 = extract<47:40>(v2056)
  t129 = extract<39:32>(v2056)
  t130 = extract<31:24>(v2056)
  t131 = extract<23:16>(v2056)
  t132 = extract<15:8>(v2056)
  t133 = extract<63:56>(v2051)
  t134 = extract<55:48>(v2051)
  t135 = extract<47:40>(v2051)
  t136 = extract<39:32>(v2051)
  t137 = extract<31:24>(v2051)
  t138 = extract<23:16>(v2051)
  t139 = extract<15:8>(v2051)
  t140 = extract<63:56>(v2053)
  t141 = extract<55:48>(v2053)
  t142 = extract<47:40>(v2053)
  t143 = extract<39:32>(v2053)
  t144 = extract<31:24>(v2053)
  t145 = extract<23:16>(v2053)
  t146 = extract<15:8>(v2053)
  t147 = extract<63:56>(v2055)
  t148 = extract<55:48>(v2055)
  t149 = extract<47:40>(v2055)
  t150 = extract<39:32>(v2055)
  t151 = extract<31:24>(v2055)
  t152 = extract<23:16>(v2055)
  t153 = extract<15:8>(v2055)
  t154 = extract<63:56>(v2057)
  t155 = extract<55:48>(v2057)
  t156 = extract<47:40>(v2057)
  t157 = extract<39:32>(v2057)
  t158 = extract<31:24>(v2057)
  t159 = extract<23:16>(v2057)
  t160 = extract<15:8>(v2057)
  t161 = extract<63:56>(v2403)
  t162 = extract<55:48>(v2403)
  t163 = extract<47:40>(v2403)
  t164 = extract<39:32>(v2403)
  t165 = extract<31:24>(v2403)
  t166 = extract<23:16>(v2403)
  t167 = extract<15:8>(v2403)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2049)
  t176 = extract<55:48>(v2049)
  t177 = extract<47:40>(v2049)
  t178 = extract<39:32>(v2049)
  t179 = extract<31:24>(v2049)
  t180 = extract<23:16>(v2049)
  t181 = extract<15:8>(v2049)
  t182 = extract<63:56>(v2805)
  t183 = extract<55:48>(v2805)
  t184 = extract<47:40>(v2805)
  t185 = extract<39:32>(v2805)
  t186 = extract<31:24>(v2805)
  t187 = extract<23:16>(v2805)
  t188 = extract<15:8>(v2805)
  t189 = extract<63:56>(v2818)
  t190 = extract<55:48>(v2818)
  t191 = extract<47:40>(v2818)
  t192 = extract<39:32>(v2818)
  t193 = extract<31:24>(v2818)
  t194 = extract<23:16>(v2818)
  t195 = extract<15:8>(v2818)
  t196 = extract<63:56>(v2933)
  t197 = extract<55:48>(v2933)
  t198 = extract<47:40>(v2933)
  t199 = extract<39:32>(v2933)
  t200 = extract<31:24>(v2933)
  t201 = extract<23:16>(v2933)
  t202 = extract<15:8>(v2933)
  t203 = extract<63:56>(v2959)
  t204 = extract<55:48>(v2959)
  t205 = extract<47:40>(v2959)
  t206 = extract<39:32>(v2959)
  t207 = extract<31:24>(v2959)
  t208 = extract<23:16>(v2959)
  t209 = extract<15:8>(v2959)
  t210 = extract<63:56>(v3011)
  t211 = extract<55:48>(v3011)
  t212 = extract<47:40>(v3011)
  t213 = extract<39:32>(v3011)
  t214 = extract<31:24>(v3011)
  t215 = extract<23:16>(v3011)
  t216 = extract<15:8>(v3011)
  t217 = extract<63:56>(v3024)
  t218 = extract<55:48>(v3024)
  t219 = extract<47:40>(v3024)
  t220 = extract<39:32>(v3024)
  t221 = extract<31:24>(v3024)
  t222 = extract<23:16>(v3024)
  t223 = extract<15:8>(v3024)
  t224 = (v4999 - v5006)
  t225 = ((v5021 == 0) ? 0x1 : 0x0)
  t226 = (v5102 - v5109)
  t227 = ((v5124 == 0) ? 0x1 : 0x0)
  t228 = (v5183 - v5190)
  t229 = ((v5198 == 0) ? 0x1 : 0x0)
  t230 = (extract<31:0>(v5202) & extract<31:0>(v5126))
  t231 = extract<63:56>(v5285)
  t232 = extract<55:48>(v5285)
  t233 = extract<47:40>(v5285)
  t234 = extract<39:32>(v5285)
  t235 = extract<31:24>(v5285)
  t236 = extract<23:16>(v5285)
  t237 = extract<15:8>(v5285)
  t238 = extract<63:56>(v6930)
  t239 = extract<55:48>(v6930)
  t240 = extract<47:40>(v6930)
  t241 = extract<39:32>(v6930)
  t242 = extract<31:24>(v6930)
  t243 = extract<23:16>(v6930)
  t244 = extract<15:8>(v6930)
  t245 = extract<63:56>(v7846)
  t246 = extract<55:48>(v7846)
  t247 = extract<47:40>(v7846)
  t248 = extract<39:32>(v7846)
  t249 = extract<31:24>(v7846)
  t250 = extract<23:16>(v7846)
  t251 = extract<15:8>(v7846)
  t252 = extract<63:56>(v7129)
  t253 = extract<55:48>(v7129)
  t254 = extract<47:40>(v7129)
  t255 = extract<39:32>(v7129)
  t256 = extract<31:24>(v7129)
  t257 = extract<23:16>(v7129)
  t258 = extract<15:8>(v7129)
  t259 = (0x1 & (((((v5124 == 0) ? 0x1 : 0x0) | ((v5021 == 0) ? 0x1 : 0x0)) | ((v5198 == 0) ? 0x1 : 0x0)) | 0x1))
  t260 = zext<?>(v7949)
  t261 = extract<63:56>(v8039)
  t262 = extract<55:48>(v8039)
  t263 = extract<47:40>(v8039)
  t264 = extract<39:32>(v8039)
  t265 = extract<31:24>(v8039)
  t266 = extract<23:16>(v8039)
  t267 = extract<15:8>(v8039)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b2a429: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d10995: mov rbp, rsp
    rbp = v2770;

    // 0x140d1099f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d109aa: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140d109b3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140d109bc: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140d109c4: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140d109fd: mov rax, rsi
    rax = v2875;

    // 0x140d10a07: mov rdx, rsi
    rdx = v2881;

    // 0x140d10a0a: mov rbx, rsi
    rbx = v2881;

    // 0x140d10a29: add rcx, rsi
    rcx = v2917;

    // 0x140d10a2c: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140d10a3b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140d10a4a: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140d10a59: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140d10a83: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140d10a92: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140d10abc: mov rsi, rbx
    rsi = v2891;

    // 0x140d10ad6: add rcx, rdi
    rcx = v3083;

    // 0x140d10af4: mov rdx, rbx
    rdx = v2891;

    // 0x140d10b0e: add rcx, rsi
    rcx = v3145;

    // 0x140d10b3a: mov rdx, rbx
    rdx = v2891;

    // 0x140d10b54: add rcx, rsi
    rcx = v3220;

    // 0x140d10b80: mov rdx, rbx
    rdx = v2891;

    // 0x140d10b9a: add rcx, rsi
    rcx = v3295;

    // 0x140d10bc6: mov r10, r8
    r10 = v2833;

    // 0x140d10bcd: mov rdx, rbx
    rdx = v2891;

    // 0x140d10beb: add rcx, rsi
    rcx = v3394;

    // 0x140d10c17: mov rcx, rbx
    rcx = v2891;

    // 0x140d10c31: add rdi, rdx
    rdi = v3469;

    // 0x140d10c48: mov r8, r15
    r8 = v2831;

    // 0x140d10c5f: mov rbx, rcx
    rbx = v3514;

    // 0x140d10c62: mov r14, rcx
    r14 = v3514;

    // 0x140d10c65: xor rbx, r9
    rbx = v3516;

    // 0x140d10c6c: mov rcx, rbx
    rcx = v3529;

    // 0x140d10c73: mov rax, rbx
    rax = v3529;

    // 0x140d10c9b: mov rbx, r14
    rbx = v3520;

    // 0x140d10c9e: xor rbx, r9
    rbx = v3579;

    // 0x140d10ca5: mov rcx, rbx
    rcx = v3590;

    // 0x140d10cac: mov r8, rbx
    r8 = v3590;

    // 0x140d10cca: mov rbx, r14
    rbx = v3520;

    // 0x140d10ccd: mov r13, r14
    r13 = v3520;

    // 0x140d10cd4: xor rbx, r9
    rbx = v3637;

    // 0x140d10cdb: mov rcx, rbx
    rcx = v3661;

    // 0x140d10ce2: mov r14, rbx
    r14 = v3661;

    // 0x140d10d14: mov r8, r15
    r8 = v2831;

    // 0x140d10d2f: mov r8, rdx
    r8 = v3494;

    // 0x140d10d59: mov r12, r13
    r12 = v3641;

    // 0x140d10d5c: xor r12, r14
    r12 = v3814;

    // 0x140d10d63: mov rcx, r12
    rcx = v3836;

    // 0x140d10d6a: mov r13, r12
    r13 = v3836;

    // 0x140d10db2: add rsi, r8
    rsi = v3779;

    // 0x140d10dc2: mov r11, r15
    r11 = v2831;

    // 0x140d10dc5: mov rdi, r15
    rdi = v2831;

    // 0x140d10dc8: mov r15, qword ptr [rbp - 0x98]
    r15 = v2933;

    // 0x140d10dcf: sub rdi, r15
    rdi = t1;

    // 0x140d10dd2: add rdi, rcx
    rdi = t2;

    // 0x140d10ddf: add rcx, rdi
    rcx = t3;

    // 0x140d10def: mov r8, r10
    r8 = v3346;

    // 0x140d10df6: mov r9, qword ptr [rbp - 0x18]
    r9 = v2891;

    // 0x140d10e0a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2877;

    // 0x140d10e15: add rax, rdi
    rax = v4035;

    // 0x140d10e58: mov r14, r10
    r14 = v4085;

    // 0x140d10e5b: xor r14, r9
    r14 = v4123;

    // 0x140d10e62: mov rcx, r14
    rcx = v4134;

    // 0x140d10e69: mov rsi, r14
    rsi = v4134;

    // 0x140d10e91: mov r14, r10
    r14 = v4085;

    // 0x140d10e94: xor r14, r9
    r14 = v4184;

    // 0x140d10e9b: mov rcx, r14
    rcx = v4195;

    // 0x140d10ea2: mov r13, r14
    r13 = v4195;

    // 0x140d10ecd: mov r14, r10
    r14 = v4085;

    // 0x140d10ed0: xor r14, rsi
    r14 = v4251;

    // 0x140d10ed7: mov rcx, r14
    rcx = v4262;

    // 0x140d10ede: mov r12, r14
    r12 = v4262;

    // 0x140d10ee5: shr r12, cl
    r12 = v4277;

    // 0x140d10f01: or rcx, r9
    rcx = v4244;

    // 0x140d10f12: mov r14, r10
    r14 = v4085;

    // 0x140d10f15: xor r14, r9
    r14 = v4334;

    // 0x140d10f1c: mov rcx, r14
    rcx = v4345;

    // 0x140d10f23: mov r12, r14
    r12 = v4345;

    // 0x140d10f4e: mov rdx, rcx
    rdx = v4406;

    // 0x140d10f55: mov rcx, r11
    rcx = v3955;

    // 0x140d10f6b: imul r8, rdx
    r8 = v4165;

    // 0x140d10f72: mov rdi, rax
    rdi = v4458;

    // 0x140d10f7f: mov r8, r10
    r8 = v4085;

    // 0x140d10f82: xor r8, rsi
    r8 = v4468;

    // 0x140d10f89: mov rcx, r8
    rcx = v4479;

    // 0x140d10f90: mov rax, r8
    rax = v4479;

    // 0x140d10fa7: mov r9, r10
    r9 = v4085;

    // 0x140d10faa: xor r9, r8
    r9 = v4515;

    // 0x140d10fb1: mov rcx, r9
    rcx = v4526;

    // 0x140d10fb8: mov rdx, r9
    rdx = v4526;

    // 0x140d10fd7: mov r8, r10
    r8 = v4085;

    // 0x140d10fda: xor r8, rsi
    r8 = v4570;

    // 0x140d10fe1: mov rcx, r8
    rcx = v4581;

    // 0x140d10fe8: mov r14, r8
    r14 = v4581;

    // 0x140d10fef: shr r14, cl
    r14 = v4596;

    // 0x140d11013: mov r8, r10
    r8 = v4085;

    // 0x140d11016: xor r8, rsi
    r8 = v4637;

    // 0x140d1101d: mov rcx, r8
    rcx = v4648;

    // 0x140d11024: mov r14, r8
    r14 = v4648;

    // 0x140d11077: mov r14, r10
    r14 = v4085;

    // 0x140d1107a: xor r14, r9
    r14 = v4763;

    // 0x140d11081: mov rcx, r14
    rcx = v4774;

    // 0x140d11088: mov r12, r14
    r12 = v4774;

    // 0x140d110b3: mov r15, rax
    r15 = v4835;

    // 0x140d110c7: mov r11, qword ptr [rbp - 0x88]
    r11 = v3024;

    // 0x140d110ce: mov rsi, r11
    rsi = v4857;

    // 0x140d110d1: xor rsi, rdx
    rsi = t4;

    // 0x140d110d4: imul rsi, rdx
    rsi = t5;

    // 0x140d110d8: mov rcx, rsi
    rcx = v4868;

    // 0x140d110db: shr rcx, 0x3c
    rcx = t6;

    // 0x140d110df: mov r14, rsi
    r14 = v4868;

    // 0x140d110e2: shr r14, 0x20
    r14 = t7;

    // 0x140d110e6: shr r14, cl
    r14 = t8;

    // 0x140d110f3: mov rax, r11
    rax = v4857;

    // 0x140d110f6: xor rax, r9
    rax = t9;

    // 0x140d110f9: imul rax, r9
    rax = t10;

    // 0x140d110fd: mov rcx, rax
    rcx = v4908;

    // 0x140d11100: shr rcx, 0x3c
    rcx = t11;

    // 0x140d11104: mov r12, rax
    r12 = v4908;

    // 0x140d11107: shr r12, 0x20
    r12 = t12;

    // 0x140d1110b: shr r12, cl
    r12 = t13;

    // 0x140d1110e: xor r14, rsi
    r14 = t14;

    // 0x140d11111: imul r14, rdx
    r14 = t15;

    // 0x140d11115: xor r12, rax
    r12 = t16;

    // 0x140d11118: imul r12, r9
    r12 = t17;

    // 0x140d11120: mov rax, qword ptr [rbp - 0x50]
    rax = v3346;

    // 0x140d11124: mov rsi, rbx
    rsi = v4029;

    // 0x140d11137: sub rdi, r8
    rdi = v4985;

    // 0x140d1113e: xor r12, r14
    r12 = t18;

    // 0x140d11150: sete al
    rax = t19;

    // 0x140d11161: mov r9, r11
    r9 = v4857;

    // 0x140d11164: xor r9, rdx
    r9 = t20;

    // 0x140d11167: imul r9, rdx
    r9 = t21;

    // 0x140d1116b: mov rcx, r9
    rcx = v5040;

    // 0x140d1116e: shr rcx, 0x3c
    rcx = t22;

    // 0x140d11172: mov r12, r9
    r12 = v5040;

    // 0x140d11175: shr r12, 0x20
    r12 = t23;

    // 0x140d11179: shr r12, cl
    r12 = t24;

    // 0x140d11186: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4043;

    // 0x140d1118e: xor r12, r9
    r12 = t25;

    // 0x140d11191: imul r12, rdx
    r12 = t26;

    // 0x140d11197: xor r12, r14
    r12 = t27;

    // 0x140d111a9: sete bl
    rbx = t28;

    // 0x140d111ba: mov r9, r11
    r9 = v4857;

    // 0x140d111bd: xor r9, rdx
    r9 = t29;

    // 0x140d111c0: imul r9, rdx
    r9 = t30;

    // 0x140d111c4: mov rcx, r9
    rcx = v5143;

    // 0x140d111c7: shr rcx, 0x3c
    rcx = t31;

    // 0x140d111cb: mov r12, r9
    r12 = v5143;

    // 0x140d111ce: shr r12, 0x20
    r12 = t32;

    // 0x140d111d2: shr r12, cl
    r12 = t33;

    // 0x140d111d5: xor r12, r9
    r12 = t34;

    // 0x140d111d8: imul r12, rdx
    r12 = t35;

    // 0x140d111dc: xor r12, r14
    r12 = t36;

    // 0x140d111f1: sete cl
    rcx = t37;

    // 0x140d111f8: and ecx, ebx
    rcx = t38;

    // 0x140d111fa: mov rsi, rcx
    rsi = v5209;

    // 0x140d11207: xor r11, rdx
    r11 = t39;

    // 0x140d1120a: imul r11, rdx
    r11 = t40;

    // 0x140d1120e: mov rcx, r11
    rcx = v5227;

    // 0x140d11211: shr rcx, 0x3c
    rcx = t41;

    // 0x140d11215: mov rbx, r11
    rbx = v5227;

    // 0x140d11218: shr rbx, 0x20
    rbx = t42;

    // 0x140d1121c: shr rbx, cl
    rbx = t43;

    // 0x140d11225: xor rbx, r11
    rbx = t44;

    // 0x140d11228: imul rbx, rdx
    rbx = t45;

    // 0x140d1122c: xor rbx, r14
    rbx = t46;

    // 0x140d1122f: add rdi, r8
    rdi = v4959;

    // 0x140d11232: mov rax, rbx
    rax = v5285;

    // 0x140d1123c: sub rax, rdi
    rax = v5300;

    // 0x140d11249: add r12, rax
    r12 = t47;

    // 0x140d11256: xor r10, rax
    r10 = v5331;

    // 0x140d1125d: mov rcx, r10
    rcx = v5340;

    // 0x140d11264: mov rdx, r10
    rdx = v5340;

    // 0x140d11283: mov rax, rdx
    rax = v5380;

    // 0x140d11286: sub rax, rdi
    rax = v5402;

    // 0x140d11289: sub rax, r12
    rax = v5404;

    // 0x140d112a3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3520;

    // 0x140d112a7: xor rdx, rax
    rdx = v5430;

    // 0x140d112ae: mov rcx, rdx
    rcx = v5441;

    // 0x140d112b5: mov r10, rdx
    r10 = v5441;

    // 0x140d112ca: mov rax, qword ptr [rbp - 0x18]
    rax = v4406;

    // 0x140d112ce: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2877;

    // 0x140d112dc: mov rax, r10
    rax = v5481;

    // 0x140d112e6: sub rax, rdi
    rax = v5514;

    // 0x140d112e9: sub rax, r12
    rax = v5527;

    // 0x140d112ec: sub rax, r15
    rax = v5535;

    // 0x140d112fc: mov rax, qword ptr [rbp - 0x50]
    rax = v3346;

    // 0x140d11315: mov r13, qword ptr [rbp - 0x40]
    r13 = v3916;

    // 0x140d11326: sub r10, rdi
    r10 = v5580;

    // 0x140d11329: lea rsi, [r10 + rbx]
    rsi = t48;

    // 0x140d1132d: sub rsi, r12
    rsi = v5629;

    // 0x140d11330: sub rsi, r15
    rsi = v5631;

    // 0x140d11333: sub rsi, r14
    rsi = v5639;

    // 0x140d11340: mov r8, qword ptr [rbp - 0x80]
    r8 = v2972;

    // 0x140d11344: mov rax, r8
    rax = v5657;

    // 0x140d11347: xor rax, rbx
    rax = v5655;

    // 0x140d1134e: mov rcx, rax
    rcx = v5668;

    // 0x140d11355: mov rdx, rax
    rdx = v5668;

    // 0x140d11369: add r11, rsi
    r11 = t49;

    // 0x140d1137d: mov rbx, r8
    rbx = v5657;

    // 0x140d11380: xor rbx, rax
    rbx = v5718;

    // 0x140d11387: mov rcx, rbx
    rcx = v5729;

    // 0x140d1138e: mov rsi, rbx
    rsi = v5729;

    // 0x140d11395: shr rsi, cl
    rsi = v5744;

    // 0x140d113ac: mov rax, r8
    rax = v5657;

    // 0x140d113af: xor rax, r9
    rax = v5776;

    // 0x140d113b6: mov rcx, rax
    rcx = v5787;

    // 0x140d113bd: mov rbx, rax
    rbx = v5787;

    // 0x140d113f9: mov rax, qword ptr [rbp - 0x30]
    rax = v5256;

    // 0x140d11408: mov rax, rcx
    rax = v5818;

    // 0x140d1141b: mov r9, r8
    r9 = v5657;

    // 0x140d1141e: xor r8, rdx
    r8 = v5909;

    // 0x140d11425: mov rcx, r8
    rcx = v5920;

    // 0x140d1142c: mov rbx, r8
    rbx = v5920;

    // 0x140d1143a: mov r13, qword ptr [rbp - 0x48]
    r13 = v4704;

    // 0x140d11451: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2877;

    // 0x140d1147b: mov r8, rcx
    r8 = v6019;

    // 0x140d11488: mov rdx, r9
    rdx = v5911;

    // 0x140d1148b: xor rdx, rax
    rdx = v6028;

    // 0x140d11492: mov rcx, rdx
    rcx = v6039;

    // 0x140d11499: mov rbx, rdx
    rbx = v6039;

    // 0x140d114b4: mov rcx, rbx
    rcx = v6079;

    // 0x140d114b7: sub rcx, rdi
    rcx = v6097;

    // 0x140d114ba: sub rcx, r12
    rcx = v6099;

    // 0x140d114bd: sub rcx, r15
    rcx = v6107;

    // 0x140d114c0: sub rcx, r14
    rcx = v6115;

    // 0x140d114c3: sub rcx, r11
    rcx = v6123;

    // 0x140d114d7: mov r13, r8
    r13 = v6026;

    // 0x140d114e5: sub r10, r12
    r10 = v6166;

    // 0x140d114e8: sub r10, r15
    r10 = v6174;

    // 0x140d114eb: sub r10, r14
    r10 = v6182;

    // 0x140d114ee: sub r10, r11
    r10 = v6190;

    // 0x140d114f1: sub r10, rax
    r10 = v6198;

    // 0x140d11501: add rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x140d11508: add rdi, r12
    rdi = v6224;

    // 0x140d1150b: add rdi, r15
    rdi = v6232;

    // 0x140d1150e: add rdi, r14
    rdi = v6240;

    // 0x140d11511: add rdi, r11
    rdi = v6248;

    // 0x140d11514: add rdi, rax
    rdi = v6256;

    // 0x140d11524: mov rax, qword ptr [rbp - 0x40]
    rax = v3916;

    // 0x140d11528: mov r10, qword ptr [rbp - 0x18]
    r10 = v5492;

    // 0x140d11533: mov r11, rax
    r11 = v6286;

    // 0x140d1153a: add rdx, rcx
    rdx = v6274;

    // 0x140d1154b: mov r12, qword ptr [rbp - 0x50]
    r12 = v3346;

    // 0x140d1155c: mov r8, qword ptr [rbp - 0x28]
    r8 = v2805;

    // 0x140d11560: imul rdx, r8
    rdx = t50;

    // 0x140d11564: mov r9, qword ptr [rbp - 0x68]
    r9 = v3739;

    // 0x140d11568: mov rax, r9
    rax = v6348;

    // 0x140d11578: add rdx, rax
    rdx = t51;

    // 0x140d1157b: add rdx, rdi
    rdx = t52;

    // 0x140d1157e: add rax, r8
    rax = t53;

    // 0x140d11581: mov r8, qword ptr [rbp - 0x60]
    r8 = v4967;

    // 0x140d11585: mov rsi, r8
    rsi = v6386;

    // 0x140d1158c: sub rax, rsi
    rax = v6378;

    // 0x140d1158f: add rax, rdi
    rax = t54;

    // 0x140d11592: sub rdx, rsi
    rdx = v6370;

    // 0x140d11595: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3955;

    // 0x140d1159f: add rcx, rsi
    rcx = v6420;

    // 0x140d115a2: mov rsi, r10
    rsi = v6284;

    // 0x140d115a5: mov r14, qword ptr [rbp - 0x30]
    r14 = v5256;

    // 0x140d115a9: or rsi, r14
    rsi = v6438;

    // 0x140d115b0: sub rdx, rsi
    rdx = v6410;

    // 0x140d115b3: sub rax, rsi
    rax = v6402;

    // 0x140d115b6: add rcx, rsi
    rcx = v6428;

    // 0x140d115be: sub rax, rdx
    rax = v6459;

    // 0x140d115c1: add rcx, rdx
    rcx = v6467;

    // 0x140d115d1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5876;

    // 0x140d115d5: or rcx, r13
    rcx = v6153;

    // 0x140d115dc: mov rdx, r11
    rdx = v6297;

    // 0x140d115df: or rdx, rcx
    rdx = v6507;

    // 0x140d115ed: add rsi, rax
    rsi = v6497;

    // 0x140d11601: mov rax, rdi
    rax = v6418;

    // 0x140d11608: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3011;

    // 0x140d1160f: sub rax, rcx
    rax = t55;

    // 0x140d1161c: add r11, rax
    r11 = t56;

    // 0x140d11623: add r11, rcx
    r11 = v6576;

    // 0x140d11626: mov rax, rdi
    rax = v6418;

    // 0x140d11629: mov rcx, rdi
    rcx = v6418;

    // 0x140d1163a: sub rax, r11
    rax = t57;

    // 0x140d11647: add r15, rax
    r15 = t58;

    // 0x140d11661: mov rbx, r14
    rbx = v6438;

    // 0x140d11676: sub rcx, r11
    rcx = t59;

    // 0x140d11679: sub rcx, r15
    rcx = v6684;

    // 0x140d11686: add r8, rcx
    r8 = t60;

    // 0x140d11689: mov r9, qword ptr [rbp - 0x70]
    r9 = v4068;

    // 0x140d11699: sub r10, r11
    r10 = t61;

    // 0x140d1169c: sub rsi, r11
    rsi = t61;

    // 0x140d1169f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2818;

    // 0x140d116a3: sub rdi, r11
    rdi = t62;

    // 0x140d116a6: sub r9, r11
    r9 = t61;

    // 0x140d116a9: lea rcx, [r11 + r15]
    rcx = v6600;

    // 0x140d116ad: sub r10, r15
    r10 = v6724;

    // 0x140d116b0: sub rsi, r15
    rsi = v6732;

    // 0x140d116b3: sub rdi, r15
    rdi = v6742;

    // 0x140d116b6: sub r9, r15
    r9 = v6750;

    // 0x140d116b9: mov r14, qword ptr [rbp - 0x18]
    r14 = v5492;

    // 0x140d116c1: add rcx, r8
    rcx = v6758;

    // 0x140d116c4: sub r10, r8
    r10 = v6760;

    // 0x140d116c7: sub rsi, r8
    rsi = v6768;

    // 0x140d116ca: sub rdi, r8
    rdi = v6776;

    // 0x140d116cd: sub r9, r8
    r9 = v6784;

    // 0x140d116d0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5599;

    // 0x140d116d8: add rcx, r10
    rcx = v6798;

    // 0x140d116db: sub rsi, r10
    rsi = v6814;

    // 0x140d116de: sub rdi, r10
    rdi = v6822;

    // 0x140d116e1: sub r9, r10
    r9 = v6830;

    // 0x140d116e9: add rcx, rsi
    rcx = v6844;

    // 0x140d116ec: sub rdi, rsi
    rdi = v6860;

    // 0x140d116ef: sub r9, rsi
    r9 = v6868;

    // 0x140d116f7: add rcx, rdi
    rcx = v6880;

    // 0x140d116fa: sub r9, rdi
    r9 = v6896;

    // 0x140d116fd: mov r13, qword ptr [rbp - 0x40]
    r13 = v6286;

    // 0x140d11705: add r9, rcx
    r9 = v6908;

    // 0x140d1170c: mov r11, r12
    r11 = v6331;

    // 0x140d11722: mov r10, qword ptr [rbp - 0x98]
    r10 = v2933;

    // 0x140d11729: imul rdi, r10
    rdi = t63;

    // 0x140d11736: mov r15, rbx
    r15 = v6672;

    // 0x140d11739: or rcx, rbx
    rcx = v6974;

    // 0x140d11740: imul rcx, r10
    rcx = v6959;

    // 0x140d1174e: mov r9, rcx
    r9 = v7001;

    // 0x140d11751: imul r9, rbx
    r9 = t64;

    // 0x140d11755: add r9, rdi
    r9 = t65;

    // 0x140d11758: imul rcx, rsi
    rcx = t66;

    // 0x140d11766: imul rsi, r10
    rsi = t67;

    // 0x140d1176a: imul r10, rbx
    r10 = t68;

    // 0x140d1176e: add rsi, rcx
    rsi = t69;

    // 0x140d11771: mov rdi, r14
    rdi = v6792;

    // 0x140d11778: sub rcx, rdi
    rcx = v7021;

    // 0x140d1177b: add r10, rcx
    r10 = t70;

    // 0x140d11782: mov r12, rdx
    r12 = v6838;

    // 0x140d11785: add rdi, rcx
    rdi = v7065;

    // 0x140d11788: sub r10, rcx
    r10 = v7057;

    // 0x140d1178b: add r9, rdi
    r9 = v7013;

    // 0x140d1178e: sub rsi, rdi
    rsi = v7035;

    // 0x140d11791: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6507;

    // 0x140d11799: add r9, r10
    r9 = v7087;

    // 0x140d1179c: sub rsi, r10
    rsi = v7095;

    // 0x140d117a3: add rsi, r9
    rsi = v7109;

    // 0x140d117c0: mov r10, qword ptr [rbp - 0x68]
    r10 = v6645;

    // 0x140d117d1: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2959;

    // 0x140d117d8: imul rdi, rcx
    rdi = t71;

    // 0x140d117dc: lea r9, [r10 + rcx]
    r9 = t72;

    // 0x140d117e0: add rdi, r10
    rdi = t73;

    // 0x140d117e3: mov rcx, r8
    rcx = v7158;

    // 0x140d117e6: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4967;

    // 0x140d117ee: sub r9, rcx
    r9 = v7174;

    // 0x140d117fb: add r9, r10
    r9 = t74;

    // 0x140d117fe: mov r11, r15
    r11 = v6981;

    // 0x140d11805: sub rdi, rcx
    rdi = v7176;

    // 0x140d11808: sub rdi, r11
    rdi = v7216;

    // 0x140d1180b: add rdi, r10
    rdi = t75;

    // 0x140d1180e: sub r8, rcx
    r8 = v7158;

    // 0x140d11811: add rax, rcx
    rax = v6664;

    // 0x140d11814: sub r8, r11
    r8 = v7240;

    // 0x140d11817: sub r9, r11
    r9 = v7202;

    // 0x140d1181a: add rax, r11
    rax = v7248;

    // 0x140d1181d: mov rcx, r14
    rcx = v6792;

    // 0x140d11824: sub r8, rcx
    r8 = v7256;

    // 0x140d11827: sub r9, rcx
    r9 = v7264;

    // 0x140d1182a: sub rdi, rcx
    rdi = v7232;

    // 0x140d1182d: add rax, rcx
    rax = v7272;

    // 0x140d11834: sub r9, r8
    r9 = v7294;

    // 0x140d11837: sub rdi, r8
    rdi = v7302;

    // 0x140d1183a: add rax, r8
    rax = v7310;

    // 0x140d11841: sub rdi, r9
    rdi = v7330;

    // 0x140d11844: add rax, r9
    rax = v7338;

    // 0x140d11858: add r10, rdi
    r10 = v7368;

    // 0x140d11865: mov rax, qword ptr [rbp - 0xb8]
    rax = v5953;

    // 0x140d1187e: mov r11, qword ptr [rbp - 0x80]
    r11 = v2972;

    // 0x140d11882: sub r8, r11
    r8 = v7392;

    // 0x140d11885: sub rdi, r11
    rdi = v7398;

    // 0x140d11896: mov r9, r8
    r9 = v7404;

    // 0x140d1189d: sub rdi, r9
    rdi = v7412;

    // 0x140d118a0: mov rax, rdi
    rax = v7432;

    // 0x140d118a7: add r9, rax
    r9 = v7442;

    // 0x140d118aa: sub rcx, r9
    rcx = v7422;

    // 0x140d118ad: mov rdx, r14
    rdx = v6792;

    // 0x140d118b0: mov r15, r14
    r15 = v6792;

    // 0x140d118b7: add rax, r15
    rax = v7466;

    // 0x140d118ba: sub rdi, rax
    rdi = v7432;

    // 0x140d118cb: add r11, r9
    r11 = v7446;

    // 0x140d118ce: sub r8, r9
    r8 = v7404;

    // 0x140d118d1: sub rax, r9
    rax = v7488;

    // 0x140d118d4: sub r8, r15
    r8 = v7500;

    // 0x140d118d7: mov r14, r12
    r14 = v7069;

    // 0x140d118de: sub rax, r15
    rax = v7508;

    // 0x140d118e5: sub rdi, r8
    rdi = v7478;

    // 0x140d118e8: sub rax, r8
    rax = v7530;

    // 0x140d118eb: add r11, r9
    r11 = v7538;

    // 0x140d118ee: sub rcx, r9
    rcx = v7454;

    // 0x140d118f6: add r11, rdi
    r11 = v7572;

    // 0x140d118f9: sub rax, rdi
    rax = v7548;

    // 0x140d118fc: sub rcx, rdi
    rcx = v7564;

    // 0x140d11904: add r11, rax
    r11 = v7600;

    // 0x140d11907: sub rcx, rax
    rcx = v7592;

    // 0x140d1190e: add rcx, r11
    rcx = v7604;

    // 0x140d1191f: mov r15, qword ptr [rbp - 0x138]
    r15 = v2985;

    // 0x140d1192a: mov r12, qword ptr [rbp - 0x58]
    r12 = v6983;

    // 0x140d1192e: mov r9, r12
    r9 = v7642;

    // 0x140d1193f: mov r8, r9
    r8 = v7646;

    // 0x140d11946: add r8, rdi
    r8 = v7638;

    // 0x140d1195f: add rdi, r9
    rdi = v7666;

    // 0x140d11962: mov r11, rdx
    r11 = v7462;

    // 0x140d11965: mov rax, rdx
    rax = v7462;

    // 0x140d1196c: sub r9, rax
    r9 = v7666;

    // 0x140d1196f: add r15, r9
    r15 = v7696;

    // 0x140d11976: add rax, r9
    rax = v7712;

    // 0x140d11979: sub r15, r9
    r15 = v7704;

    // 0x140d1197c: add r8, rax
    r8 = v7716;

    // 0x140d1197f: sub rdi, rax
    rdi = v7680;

    // 0x140d11982: mov rax, r15
    rax = v7724;

    // 0x140d1198a: add r8, rax
    r8 = v7750;

    // 0x140d1198d: sub rdi, rax
    rdi = v7740;

    // 0x140d11994: add rdi, r8
    rdi = v7754;

    // 0x140d11997: mov rax, qword ptr [rbp - 0xd8]
    rax = v5995;

    // 0x140d119b7: mov rax, qword ptr [rbp - 0x118]
    rax = v3894;

    // 0x140d119c5: mov r14, qword ptr [rbp - 0x120]
    r14 = v2673;

    // 0x140d119cc: mov rax, qword ptr [rbp - 0x48]
    rax = v6310;

    // 0x140d119d3: mov rax, qword ptr [rbp - 0xb0]
    rax = v6549;

    // 0x140d119de: mov rax, qword ptr [rbp - 0x70]
    rax = v6930;

    // 0x140d11a02: setne al
    rax = t76;

    // 0x140d11a05: or al, r9b
    rax = t76;

    // 0x140d11a08: mov cl, byte ptr [rbp - 3]
    rcx = t77;

    // 0x140d11a0b: or cl, byte ptr [rbp - 4]
    rcx = t78;

    // 0x140d11a0e: or cl, byte ptr [rbp - 2]
    rcx = t79;

    // 0x140d11a11: or cl, al
    rcx = t80;

    // 0x140d11a16: and r8b, cl
    r8 = t81;

    // 0x140d11a19: movzx ecx, r8b
    rcx = t82;

    // 0x140d11a2d: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2998;

    // 0x140d11a3c: add rdx, rdi
    rdx = v7969;

    // 0x140d11a46: mov rcx, r12
    rcx = v7642;

    // 0x140d11a51: or rax, qword ptr [rbp - 0xc0]
    rax = v8009;

    // 0x140d11a62: imul rcx, rax
    rcx = v8023;

    // 0x140d11a73: imul rax, qword ptr [rbp - 0xa0]
    rax = v3011;

    // 0x140d11a9a: mov r8, qword ptr [rbp - 0x88]
    r8 = v3024;

    // 0x140d11aa1: imul rdx, r8
    rdx = t83;

    // 0x140d11aa5: sub rdx, rsi
    rdx = t84;

    // 0x140d11ab2: lea r10, [rdx + rax]
    r10 = t85;

    // 0x140d11aba: add rsi, r10
    rsi = v8056;

    // 0x140d11ac7: imul r9, r8
    r9 = t86;

    // 0x140d11acb: sub r8, rsi
    r8 = t87;

    // 0x140d11ace: lea rdi, [r8 + rax]
    rdi = t88;

    // 0x140d11ad2: mov r12, qword ptr [rbp - 0x30]
    r12 = v5256;

    // 0x140d11ada: sub r9, rsi
    r9 = t89;

    // 0x140d11add: sub r9, rdi
    r9 = v8117;

    // 0x140d11ae0: lea rcx, [r9 + rax]
    rcx = t90;

    // 0x140d11ae8: sub rax, rcx
    rax = v8079;

    // 0x140d11aeb: add rdx, rax
    rdx = t91;

    // 0x140d11aee: sub rdx, r10
    rdx = v8147;

    // 0x140d11af1: sub rdx, rdi
    rdx = v8155;

    // 0x140d11af4: mov r15, qword ptr [rbp - 0x38]
    r15 = v5599;

    // 0x140d11afc: add r8, rax
    r8 = t92;

    // 0x140d11aff: sub r8, rdi
    r8 = v8177;

    // 0x140d11b02: sub r8, rdx
    r8 = v8185;

    // 0x140d11b0a: add rax, r9
    rax = t93;

    // 0x140d11b0d: add rdi, rsi
    rdi = v8087;

    // 0x140d11b10: add rdi, rcx
    rdi = v8213;

    // 0x140d11b13: sub rax, rdx
    rax = v8205;

    // 0x140d11b16: add rdi, rdx
    rdi = v8221;

    // 0x140d11b19: sub rax, r8
    rax = v8229;

    // 0x140d11b1c: add rdi, r8
    rdi = v8237;

    // 0x140d11b30: add rcx, rax
    rcx = v8263;

    // 0x140d11b44: mov r9, qword ptr [rbp - 0x108]
    r9 = v4719;

    // 0x140d11b52: mov rax, qword ptr [rbp - 0xf8]
    rax = v5285;

    // 0x140d11b59: sub rax, r9
    rax = t94;

    // 0x140d11b5c: mov rdx, rax
    rdx = v8312;

    // 0x140d11b5f: mov rdi, rax
    rdi = v8312;

    // 0x140d11b62: sub rdx, rcx
    rdx = v8320;

    // 0x140d11b6f: add rax, rdx
    rax = t95;

    // 0x140d11b76: add rax, rcx
    rax = v8306;

    // 0x140d11b79: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5380;

    // 0x140d11b83: mov r10, qword ptr [rbp - 0x100]
    r10 = v5580;

    // 0x140d11b8a: sub r10, rax
    r10 = v8364;

    // 0x140d11b8d: add rdi, r10
    rdi = t96;

    // 0x140d11b93: sub rdx, rax
    rdx = v8356;

    // 0x140d11ba3: mov r13, r11
    r13 = v7688;

    // 0x140d11baa: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5481;

    // 0x140d11bb1: sub rdx, rax
    rdx = v8414;

    // 0x140d11bb7: sub rdx, rcx
    rdx = v8424;

    // 0x140d11bba: mov rsi, rdx
    rsi = v8432;

    // 0x140d11bce: mov r11, r15
    r11 = v8171;

    // 0x140d11bd1: sub rdi, rcx
    rdi = v8374;

    // 0x140d11bd4: sub rdi, rdx
    rdi = v8458;

    // 0x140d11be1: add rsi, rdi
    rsi = t97;

    // 0x140d11be4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5876;

    // 0x140d11bec: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6079;

    // 0x140d11bf3: sub rdi, rax
    rdi = v8490;

    // 0x140d11bf9: sub rdi, rcx
    rdi = v8500;

    // 0x140d11bfc: sub rdi, rdx
    rdi = v8508;

    // 0x140d11bff: sub rdi, rsi
    rdi = v8516;

    // 0x140d11c02: mov r8, rdi
    r8 = v8524;

    // 0x140d11c12: mov r15, qword ptr [rbp - 0x10]
    r15 = v6026;

    // 0x140d11c1a: sub r10, rcx
    r10 = v8382;

    // 0x140d11c1d: sub r10, rdx
    r10 = v8550;

    // 0x140d11c20: sub r10, rsi
    r10 = v8558;

    // 0x140d11c23: sub r10, rdi
    r10 = v8566;

    // 0x140d11c3a: add r9, rax
    r9 = v8592;

    // 0x140d11c3d: add r9, rcx
    r9 = v8600;

    // 0x140d11c40: mov rax, r9
    rax = v8608;

    // 0x140d11c43: add rax, rdx
    rax = v8616;

    // 0x140d11c46: add rax, rsi
    rax = v8618;

    // 0x140d11c49: add rax, rdi
    rax = v8626;

    // 0x140d11c4c: mov rcx, rax
    rcx = v8634;

    // 0x140d11c5c: mov r10, qword ptr [rbp - 0x40]
    r10 = v6286;

    // 0x140d11c64: add rax, r8
    rax = v8646;

    // 0x140d11c78: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4835;

    // 0x140d11c83: add rdx, qword ptr [rbp - 0x148]
    rdx = v2946;

    // 0x140d11ca2: lea rcx, [rax + rsi]
    rcx = v8701;

    // 0x140d11cab: sub rax, rcx
    rax = v8697;

    // 0x140d11cb8: lea r8, [rax + rdi]
    r8 = v8717;

    // 0x140d11cc0: sub rax, r8
    rax = v8709;

    // 0x140d11ccd: lea r9, [rax + r12]
    r9 = v8733;

    // 0x140d11cd5: sub rax, r9
    rax = v8725;

    // 0x140d11cd8: add rsi, rax
    rsi = v8701;

    // 0x140d11cdf: sub rax, rsi
    rax = v8741;

    // 0x140d11ce2: add rdi, rax
    rdi = v8717;

    // 0x140d11ce9: sub rax, rdi
    rax = v8761;

    // 0x140d11cf6: add r11, rax
    r11 = v8789;

    // 0x140d11cfd: sub rax, r11
    rax = v8781;

    // 0x140d11d00: add rax, r12
    rax = v8733;

    // 0x140d11d07: add rcx, rdx
    rcx = v8687;

    // 0x140d11d0a: add rcx, r8
    rcx = v8823;

    // 0x140d11d0d: add rcx, r9
    rcx = v8831;

    // 0x140d11d10: add rcx, rsi
    rcx = v8839;

    // 0x140d11d13: add rcx, rdi
    rcx = v8847;

    // 0x140d11d16: add rcx, r11
    rcx = v8855;

    // 0x140d11d19: add rcx, rax
    rcx = v8863;

    // 0x140d11d2d: mov r12, r14
    r12 = v7818;

    // 0x140d11d37: pop rbp
    rbp = v2057;

    // 0x1404355bd: mov rsp, r12
    rsp = v8897;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7833;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7846;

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
    rsi = v7129;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7380;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7624;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7774;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7979;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8039;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8275;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404355cd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t98;
    *(uint8_t*)0x7fff001fee4e = t99;
    *(uint8_t*)0x7fff001fee4d = t100;
    *(uint8_t*)0x7fff001fee4c = t101;
    *(uint8_t*)0x7fff001fee4b = t102;
    *(uint8_t*)0x7fff001fee4a = t103;
    *(uint8_t*)0x7fff001fee49 = t104;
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
    *(uint8_t*)0x7fff001fee77 = t105;
    *(uint8_t*)0x7fff001fee76 = t106;
    *(uint8_t*)0x7fff001fee75 = t107;
    *(uint8_t*)0x7fff001fee74 = t108;
    *(uint8_t*)0x7fff001fee73 = t109;
    *(uint8_t*)0x7fff001fee72 = t110;
    *(uint8_t*)0x7fff001fee71 = t111;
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
    *(uint8_t*)0x7fff001fee97 = t112;
    *(uint8_t*)0x7fff001fee96 = t113;
    *(uint8_t*)0x7fff001fee95 = t114;
    *(uint8_t*)0x7fff001fee94 = t115;
    *(uint8_t*)0x7fff001fee93 = t116;
    *(uint8_t*)0x7fff001fee92 = t117;
    *(uint8_t*)0x7fff001fee91 = t118;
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
    *(uint8_t*)0x7fff001feecf = t119;
    *(uint8_t*)0x7fff001feece = t120;
    *(uint8_t*)0x7fff001feecd = t121;
    *(uint8_t*)0x7fff001feecc = t122;
    *(uint8_t*)0x7fff001feecb = t123;
    *(uint8_t*)0x7fff001feeca = t124;
    *(uint8_t*)0x7fff001feec9 = t125;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t126;
    *(uint8_t*)0x7fff001fee26 = t127;
    *(uint8_t*)0x7fff001fee25 = t128;
    *(uint8_t*)0x7fff001fee24 = t129;
    *(uint8_t*)0x7fff001fee23 = t130;
    *(uint8_t*)0x7fff001fee22 = t131;
    *(uint8_t*)0x7fff001fee21 = t132;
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
    *(uint8_t*)0x7fff001fef2f = t133;
    *(uint8_t*)0x7fff001fef2e = t134;
    *(uint8_t*)0x7fff001fef2d = t135;
    *(uint8_t*)0x7fff001fef2c = t136;
    *(uint8_t*)0x7fff001fef2b = t137;
    *(uint8_t*)0x7fff001fef2a = t138;
    *(uint8_t*)0x7fff001fef29 = t139;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t140;
    *(uint8_t*)0x7fff001fef3e = t141;
    *(uint8_t*)0x7fff001fef3d = t142;
    *(uint8_t*)0x7fff001fef3c = t143;
    *(uint8_t*)0x7fff001fef3b = t144;
    *(uint8_t*)0x7fff001fef3a = t145;
    *(uint8_t*)0x7fff001fef39 = t146;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t147;
    *(uint8_t*)0x7fff001fef46 = t148;
    *(uint8_t*)0x7fff001fef45 = t149;
    *(uint8_t*)0x7fff001fef44 = t150;
    *(uint8_t*)0x7fff001fef43 = t151;
    *(uint8_t*)0x7fff001fef42 = t152;
    *(uint8_t*)0x7fff001fef41 = t153;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t154;
    *(uint8_t*)0x7fff001fef66 = t155;
    *(uint8_t*)0x7fff001fef65 = t156;
    *(uint8_t*)0x7fff001fef64 = t157;
    *(uint8_t*)0x7fff001fef63 = t158;
    *(uint8_t*)0x7fff001fef62 = t159;
    *(uint8_t*)0x7fff001fef61 = t160;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t161;
    *(uint8_t*)0x7fff001fef96 = t162;
    *(uint8_t*)0x7fff001fef95 = t163;
    *(uint8_t*)0x7fff001fef94 = t164;
    *(uint8_t*)0x7fff001fef93 = t165;
    *(uint8_t*)0x7fff001fef92 = t166;
    *(uint8_t*)0x7fff001fef91 = t167;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t168;
    *(uint8_t*)0x7fff001fef9e = t169;
    *(uint8_t*)0x7fff001fef9d = t170;
    *(uint8_t*)0x7fff001fef9c = t171;
    *(uint8_t*)0x7fff001fef9b = t172;
    *(uint8_t*)0x7fff001fef9a = t173;
    *(uint8_t*)0x7fff001fef99 = t174;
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
    *(uint8_t*)0x7fff001fefb7 = t175;
    *(uint8_t*)0x7fff001fefb6 = t176;
    *(uint8_t*)0x7fff001fefb5 = t177;
    *(uint8_t*)0x7fff001fefb4 = t178;
    *(uint8_t*)0x7fff001fefb3 = t179;
    *(uint8_t*)0x7fff001fefb2 = t180;
    *(uint8_t*)0x7fff001fefb1 = t181;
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

    // 0x140478121: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b2a43a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b2a44b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d10994: push rbp
    *(uint8_t*)0x7fff001fee37 = t154;
    *(uint8_t*)0x7fff001fee36 = t155;
    *(uint8_t*)0x7fff001fee35 = t156;
    *(uint8_t*)0x7fff001fee34 = t157;
    *(uint8_t*)0x7fff001fee33 = t158;
    *(uint8_t*)0x7fff001fee32 = t159;
    *(uint8_t*)0x7fff001fee31 = t160;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d109a3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x79;
    *(uint8_t*)0x7fff001fed8e = 0xa;
    *(uint8_t*)0x7fff001fed8d = 0xd3;
    *(uint8_t*)0x7fff001fed8c = 0xd6;
    *(uint8_t*)0x7fff001fed8b = 0x55;
    *(uint8_t*)0x7fff001fed8a = 0x37;
    *(uint8_t*)0x7fff001fed89 = 0xe6;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x140d109af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t182;
    *(uint8_t*)0x7fff001fee0e = t183;
    *(uint8_t*)0x7fff001fee0d = t184;
    *(uint8_t*)0x7fff001fee0c = t185;
    *(uint8_t*)0x7fff001fee0b = t186;
    *(uint8_t*)0x7fff001fee0a = t187;
    *(uint8_t*)0x7fff001fee09 = t188;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x140d109b8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t189;
    *(uint8_t*)0x7fff001fedde = t190;
    *(uint8_t*)0x7fff001feddd = t191;
    *(uint8_t*)0x7fff001feddc = t192;
    *(uint8_t*)0x7fff001feddb = t193;
    *(uint8_t*)0x7fff001fedda = t194;
    *(uint8_t*)0x7fff001fedd9 = t195;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x140d109e3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe756e8c41897d1af;

    // 0x140d109e6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140d109f6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe756e8c41897d1b0;

    // 0x140d10a34: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t196;
    *(uint8_t*)0x7fff001fed9e = t197;
    *(uint8_t*)0x7fff001fed9d = t198;
    *(uint8_t*)0x7fff001fed9c = t199;
    *(uint8_t*)0x7fff001fed9b = t200;
    *(uint8_t*)0x7fff001fed9a = t201;
    *(uint8_t*)0x7fff001fed99 = t202;
    *(uint64_t*)0x7fff001fed98 = v2933;

    // 0x140d10a43: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v2946;

    // 0x140d10a52: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t203;
    *(uint8_t*)0x7fff001fed06 = t204;
    *(uint8_t*)0x7fff001fed05 = t205;
    *(uint8_t*)0x7fff001fed04 = t206;
    *(uint8_t*)0x7fff001fed03 = t207;
    *(uint8_t*)0x7fff001fed02 = t208;
    *(uint8_t*)0x7fff001fed01 = t209;
    *(uint64_t*)0x7fff001fed00 = v2959;

    // 0x140d10a61: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2972;

    // 0x140d10a6d: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2985;

    // 0x140d10a7c: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2998;

    // 0x140d10a8b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t210;
    *(uint8_t*)0x7fff001fed96 = t211;
    *(uint8_t*)0x7fff001fed95 = t212;
    *(uint8_t*)0x7fff001fed94 = t213;
    *(uint8_t*)0x7fff001fed93 = t214;
    *(uint8_t*)0x7fff001fed92 = t215;
    *(uint8_t*)0x7fff001fed91 = t216;
    *(uint64_t*)0x7fff001fed90 = v3011;

    // 0x140d10a9a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t217;
    *(uint8_t*)0x7fff001fedae = t218;
    *(uint8_t*)0x7fff001fedad = t219;
    *(uint8_t*)0x7fff001fedac = t220;
    *(uint8_t*)0x7fff001fedab = t221;
    *(uint8_t*)0x7fff001fedaa = t222;
    *(uint8_t*)0x7fff001feda9 = t223;
    *(uint64_t*)0x7fff001feda8 = v3024;

    // 0x140d10aab: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x60;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x4;
    *(uint64_t*)0x7fff001ff048 = v2911;

    // 0x140d10ae3: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v2911;

    // 0x140d10b2a: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint32_t*)0x7fff001ff050 = 0x0;

    // 0x140d10b70: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x21;
    *(uint32_t*)0x7fff001ff040 = 0x21;

    // 0x140d10bb6: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x140d10bc9: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x140d10be0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x140d10c07: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x7;
    *(uint32_t*)0x7fff001ff030 = 0x7;

    // 0x140d10cd0: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3520;

    // 0x140d10d03: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3575;

    // 0x140d10d1a: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3739;

    // 0x140d10d3e: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x97;
    *(uint8_t*)0x7fff001fed0e = 0x8f;
    *(uint8_t*)0x7fff001fed0d = 0xf4;
    *(uint8_t*)0x7fff001fed0c = 0xef;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xbe;
    *(uint8_t*)0x7fff001fed09 = 0xf7;
    *(uint64_t*)0x7fff001fed08 = v3794;

    // 0x140d10d52: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140d10d7e: mov dword ptr [rcx + rdi], r9d
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x80;
    *(uint32_t*)0x7fff001ff028 = 0x80;

    // 0x140d10d99: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xee;
    *(uint8_t*)0x7fff001fed1e = 0xc4;
    *(uint8_t*)0x7fff001fed1d = 0x95;
    *(uint8_t*)0x7fff001fed1c = 0xbf;
    *(uint8_t*)0x7fff001fed1b = 0xf2;
    *(uint8_t*)0x7fff001fed1a = 0xe1;
    *(uint8_t*)0x7fff001fed19 = 0xb7;
    *(uint64_t*)0x7fff001fed18 = v3894;

    // 0x140d10daa: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3916;

    // 0x140d10df2: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x25;
    *(uint8_t*)0x7fff001fede6 = 0x20;
    *(uint8_t*)0x7fff001fede5 = 0x34;
    *(uint8_t*)0x7fff001fede4 = 0x2f;
    *(uint8_t*)0x7fff001fede3 = 0x6;
    *(uint8_t*)0x7fff001fede2 = 0x98;
    *(uint8_t*)0x7fff001fede1 = 0x81;
    *(uint64_t*)0x7fff001fede0 = v3346;

    // 0x140d10e18: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4043;

    // 0x140d10e28: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4068;

    // 0x140d10e44: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3955;

    // 0x140d10f41: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d10f51: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4406;

    // 0x140d11049: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4704;

    // 0x140d11050: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xb3;
    *(uint8_t*)0x7fff001fed2e = 0xcf;
    *(uint8_t*)0x7fff001fed2d = 0x17;
    *(uint8_t*)0x7fff001fed2c = 0xef;
    *(uint8_t*)0x7fff001fed2b = 0x1d;
    *(uint8_t*)0x7fff001fed2a = 0x4d;
    *(uint8_t*)0x7fff001fed29 = 0x75;
    *(uint64_t*)0x7fff001fed28 = v4719;

    // 0x140d110a6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x897cf750848abbff;

    // 0x140d110b6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4835;

    // 0x140d11129: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4967;

    // 0x140d1114d: cmp r12, rcx
    *(bytes<0>*)<sym> = t224;

    // 0x140d11153: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t225;
    *(uint8_t*)0x7fff001fee2c = t225;

    // 0x140d1118a: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4085;

    // 0x140d111a6: cmp r12, rcx
    *(bytes<0>*)<sym> = t226;

    // 0x140d111ac: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t227;
    *(uint8_t*)0x7fff001fee2d = t227;

    // 0x140d111e9: cmp r12, rcx
    *(bytes<0>*)<sym> = t228;

    // 0x140d111f4: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t229;
    *(uint8_t*)0x7fff001fee2e = t229;

    // 0x140d111f8: and ecx, ebx
    *(bytes<0>*)<sym> = t230;

    // 0x140d11221: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5256;

    // 0x140d11235: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t231;
    *(uint8_t*)0x7fff001fed3e = t232;
    *(uint8_t*)0x7fff001fed3d = t233;
    *(uint8_t*)0x7fff001fed3c = t234;
    *(uint8_t*)0x7fff001fed3b = t235;
    *(uint8_t*)0x7fff001fed3a = t236;
    *(uint8_t*)0x7fff001fed39 = t237;
    *(uint64_t*)0x7fff001fed38 = v5285;

    // 0x140d11278: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xcb;
    *(uint8_t*)0x7fff001feda6 = 0xf7;
    *(uint8_t*)0x7fff001feda5 = 0x64;
    *(uint8_t*)0x7fff001feda4 = 0x29;
    *(uint8_t*)0x7fff001feda3 = 0x25;
    *(uint8_t*)0x7fff001feda2 = 0x7c;
    *(uint8_t*)0x7fff001feda1 = 0x21;
    *(uint64_t*)0x7fff001feda0 = v5380;

    // 0x140d112d4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5492;

    // 0x140d112df: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x42;
    *(uint8_t*)0x7fff001fed46 = 0x8c;
    *(uint8_t*)0x7fff001fed45 = 0x6f;
    *(uint8_t*)0x7fff001fed44 = 0x5d;
    *(uint8_t*)0x7fff001fed43 = 0x90;
    *(uint8_t*)0x7fff001fed42 = 0x7a;
    *(uint8_t*)0x7fff001fed41 = 0xa3;
    *(uint64_t*)0x7fff001fed40 = v5481;

    // 0x140d1130e: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xae;
    *(uint8_t*)0x7fff001fed36 = 0xc8;
    *(uint8_t*)0x7fff001fed35 = 0x3d;
    *(uint8_t*)0x7fff001fed34 = 0x51;
    *(uint8_t*)0x7fff001fed33 = 0xda;
    *(uint8_t*)0x7fff001fed32 = 0x21;
    *(uint8_t*)0x7fff001fed31 = 0x46;
    *(uint64_t*)0x7fff001fed30 = v5580;

    // 0x140d1131e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5599;

    // 0x140d113d4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x60;
    *(uint8_t*)0x7fff001fed4e = 0x56;
    *(uint8_t*)0x7fff001fed4d = 0xeb;
    *(uint8_t*)0x7fff001fed4c = 0xa6;
    *(uint8_t*)0x7fff001fed4b = 0x1;
    *(uint8_t*)0x7fff001fed4a = 0x49;
    *(uint8_t*)0x7fff001fed49 = 0x7e;
    *(uint64_t*)0x7fff001fed48 = v5818;

    // 0x140d113f2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x3a;
    *(uint8_t*)0x7fff001fed56 = 0x99;
    *(uint8_t*)0x7fff001fed55 = 0x8a;
    *(uint8_t*)0x7fff001fed54 = 0x51;
    *(uint8_t*)0x7fff001fed53 = 0x1;
    *(uint8_t*)0x7fff001fed52 = 0x4b;
    *(uint8_t*)0x7fff001fed51 = 0x10;
    *(uint64_t*)0x7fff001fed50 = v5856;

    // 0x140d11400: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5876;

    // 0x140d11443: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5953;

    // 0x140d11467: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x69;
    *(uint8_t*)0x7fff001fed5e = 0x46;
    *(uint8_t*)0x7fff001fed5d = 0x77;
    *(uint8_t*)0x7fff001fed5c = 0x87;
    *(uint8_t*)0x7fff001fed5b = 0xe5;
    *(uint8_t*)0x7fff001fed5a = 0x62;
    *(uint8_t*)0x7fff001fed59 = 0x66;
    *(uint64_t*)0x7fff001fed58 = v5995;

    // 0x140d114ad: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x61;
    *(uint8_t*)0x7fff001fed6e = 0x95;
    *(uint8_t*)0x7fff001fed6d = 0x6a;
    *(uint8_t*)0x7fff001fed6c = 0xc0;
    *(uint8_t*)0x7fff001fed6b = 0xd0;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0x3;
    *(uint64_t*)0x7fff001fed68 = v6079;

    // 0x140d114da: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6026;

    // 0x140d11536: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6286;

    // 0x140d1153d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x3a;
    *(uint8_t*)0x7fff001fedee = 0xf7;
    *(uint8_t*)0x7fff001feded = 0x78;
    *(uint8_t*)0x7fff001fedec = 0x87;
    *(uint8_t*)0x7fff001fedeb = 0x20;
    *(uint8_t*)0x7fff001fedea = 0x92;
    *(uint8_t*)0x7fff001fede9 = 0x9;
    *(uint64_t*)0x7fff001fede8 = v6310;

    // 0x140d115d8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6507;

    // 0x140d115e2: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6527;

    // 0x140d115f0: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v6549;

    // 0x140d1165a: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xbd;
    *(uint8_t*)0x7fff001fedce = 0x36;
    *(uint8_t*)0x7fff001fedcd = 0x32;
    *(uint8_t*)0x7fff001fedcc = 0xf1;
    *(uint8_t*)0x7fff001fedcb = 0xcd;
    *(uint8_t*)0x7fff001fedca = 0x5e;
    *(uint8_t*)0x7fff001fedc9 = 0x3e;
    *(uint64_t*)0x7fff001fedc8 = v6645;

    // 0x140d11708: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t238;
    *(uint8_t*)0x7fff001fedc6 = t239;
    *(uint8_t*)0x7fff001fedc5 = t240;
    *(uint8_t*)0x7fff001fedc4 = t241;
    *(uint8_t*)0x7fff001fedc3 = t242;
    *(uint8_t*)0x7fff001fedc2 = t243;
    *(uint8_t*)0x7fff001fedc1 = t244;
    *(uint64_t*)0x7fff001fedc0 = v6930;

    // 0x140d1173c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6983;

    // 0x140d119d0: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = 0x3a;
    *(uint8_t*)0x7fff001fee46 = 0xf7;
    *(uint8_t*)0x7fff001fee45 = 0x78;
    *(uint8_t*)0x7fff001fee44 = 0x87;
    *(uint8_t*)0x7fff001fee43 = 0x20;
    *(uint8_t*)0x7fff001fee42 = 0x92;
    *(uint8_t*)0x7fff001fee41 = 0x9;
    *(uint64_t*)0x7fff001fee40 = v7820;

    // 0x140d119da: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7833;

    // 0x140d119e2: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
    *(uint64_t*)0x7fff001fee70 = v7846;

    // 0x140d119e6: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t252;
    *(uint8_t*)0x7fff001feece = t253;
    *(uint8_t*)0x7fff001feecd = t254;
    *(uint8_t*)0x7fff001feecc = t255;
    *(uint8_t*)0x7fff001feecb = t256;
    *(uint8_t*)0x7fff001feeca = t257;
    *(uint8_t*)0x7fff001feec9 = t258;
    *(uint64_t*)0x7fff001feec8 = v7129;

    // 0x140d119ed: mov qword ptr [r14 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v7380;

    // 0x140d119f4: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7624;

    // 0x140d119fb: mov qword ptr [r14 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7774;

    // 0x140d11a19: movzx ecx, r8b
    *(bytes<0>*)<sym> = t259;
    *(bytes<0>*)<sym> = t260;

    // 0x140d11a3f: mov qword ptr [r14 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7979;

    // 0x140d11a7b: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t261;
    *(uint8_t*)0x7fff001fef9e = t262;
    *(uint8_t*)0x7fff001fef9d = t263;
    *(uint8_t*)0x7fff001fef9c = t264;
    *(uint8_t*)0x7fff001fef9b = t265;
    *(uint8_t*)0x7fff001fef9a = t266;
    *(uint8_t*)0x7fff001fef99 = t267;
    *(uint64_t*)0x7fff001fef98 = v8039;

    // 0x140d11b33: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8275;

    // 0x140d11c67: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x9;
    *(uint8_t*)0x7fff001fefde = 0x2e;
    *(uint8_t*)0x7fff001fefdd = 0x54;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x4d;
    *(uint8_t*)0x7fff001fefda = 0xe1;
    *(uint8_t*)0x7fff001fefd9 = 0xdf;
    *(uint64_t*)0x7fff001fefd8 = v8660;

    // 0x1404355c0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1404355c5;

    // 0x1404355cd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1404355d1;

    // 0x1568: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
