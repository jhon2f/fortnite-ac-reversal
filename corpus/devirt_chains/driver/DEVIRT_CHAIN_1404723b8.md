# Devirtualized pseudocode — chain driver_1404723b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404723b8` |
| seed | `0xc4f4cc773dcc2f40` |
| insns_emulated | `4000` |
| expected_insns | `796` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1eb6efaadbec7778` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 763 |
| raw mem_writes | 7234 |
| stmts after lifting | 7997 |
| constant-only writes before fold | 7401 |
| constant-only writes after fold  | 7401 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 6849 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x1eb6efaadbec5eec
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1eb6efaadbec777a
```

## CSE common sub-expressions

```
    t1 = (v3879 ^ v3877)
    t2 = (v3881 * v3877)
    t3 = (v3892 >> 0x3c)
    t4 = (v3901 >> 0x20)
    t5 = (v3903 >> (zext<64>(extract<7:0>(v3894)) & 0x3f))
    t6 = (v3910 ^ v3888)
    t7 = (v3810 ^ v3924)
    t8 = (v3928 * v3924)
    t9 = (v3939 >> 0x3c)
   t10 = (v3948 >> 0x20)
   t11 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t12 = (v3917 * v3877)
   t13 = (v3957 ^ v3935)
   t14 = (v3968 * v3924)
   t15 = (v3964 ^ v3975)
   t16 = (v3986 ^ v3979)
   t17 = concat(0x0, ((v4000 == 0) ? 0x1 : 0x0))
   t18 = (v4039 ^ v4026)
   t19 = (v4041 * v4026)
   t20 = (v4052 >> 0x3c)
   t21 = (v4061 >> 0x20)
   t22 = (v4063 >> (zext<64>(extract<7:0>(v4054)) & 0x3f))
   t23 = (v4070 ^ v4048)
   t24 = (v4077 * v4026)
   t25 = (v4084 ^ v3975)
   t26 = (v4106 ^ v4099)
   t27 = concat(0x0, ((v4120 == 0) ? 0x1 : 0x0))
   t28 = (v4137 ^ v4135)
   t29 = (v4139 * v4135)
   t30 = (v4150 >> 0x3c)
   t31 = (v4159 >> 0x20)
   t32 = (v4161 >> (zext<64>(extract<7:0>(v4152)) & 0x3f))
   t33 = (v4168 ^ v4146)
   t34 = (v4175 * v4135)
   t35 = (v4182 ^ v3975)
   t36 = (v4193 ^ v4186)
   t37 = concat(0x0, ((v4207 == 0) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v4048), 0x0)
   t39 = (v4133 | v4013)
   t40 = (v4220 | v4877)
   t41 = (v4884 | v2820)
   t42 = (v4954 * v4947)
   t43 = (v4960 + v4956)
   t44 = (v4962 * v2051)
   t45 = concat(extract<63:8>(v4048), 0x1)
   t46 = concat(extract<63:8>(v4985), 0x1)
   t47 = (v5487 | v3995)
   t48 = (v5489 | v4202)
   t49 = concat(0x0, ((v5543 == 1) ? 0x1 : 0x0))
   t50 = (v5098 - v5560)
   t51 = (v5585 + v5577)
   t52 = (v5656 + v5569)
   t53 = (v5569 - v5668)
   t54 = (v5668 ^ v5690)
   t55 = (v5692 * v5690)
   t56 = (v5703 >> 0x3c)
   t57 = (v5712 >> 0x20)
   t58 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
   t59 = (v5721 ^ v5699)
   t60 = (v5728 * v5690)
   t61 = (v5735 ^ v3975)
   t62 = (v5764 + v5756)
   t63 = (v6071 * v5096)
   t64 = (v6073 - v5682)
   t65 = (v6093 - v5682)
   t66 = (v6116 + v6108)
   t67 = (v5096 - v5682)
   t68 = (v6136 - v5682)
   t69 = (v6217 + v6209)
   t70 = (v6546 - v6539)
   t71 = (v6556 + v6548)
   t72 = (v6572 + v6566)
   t73 = (v5937 - v5739)
   t74 = (v6607 + v6599)
   t75 = (v5739 + v5083)
   t76 = (v6625 + v6617)
   t77 = extract<63:56>(v2048)
   t78 = extract<55:48>(v2048)
   t79 = extract<47:40>(v2048)
   t80 = extract<39:32>(v2048)
   t81 = extract<31:24>(v2048)
   t82 = extract<23:16>(v2048)
   t83 = extract<15:8>(v2048)
   t84 = extract<63:56>(v2050)
   t85 = extract<55:48>(v2050)
   t86 = extract<47:40>(v2050)
   t87 = extract<39:32>(v2050)
   t88 = extract<31:24>(v2050)
   t89 = extract<23:16>(v2050)
   t90 = extract<15:8>(v2050)
   t91 = extract<63:56>(v2054)
   t92 = extract<55:48>(v2054)
   t93 = extract<47:40>(v2054)
   t94 = extract<39:32>(v2054)
   t95 = extract<31:24>(v2054)
   t96 = extract<23:16>(v2054)
   t97 = extract<15:8>(v2054)
   t98 = extract<63:56>(v2058)
   t99 = extract<55:48>(v2058)
  t100 = extract<47:40>(v2058)
  t101 = extract<39:32>(v2058)
  t102 = extract<31:24>(v2058)
  t103 = extract<23:16>(v2058)
  t104 = extract<15:8>(v2058)
  t105 = extract<63:56>(v2056)
  t106 = extract<55:48>(v2056)
  t107 = extract<47:40>(v2056)
  t108 = extract<39:32>(v2056)
  t109 = extract<31:24>(v2056)
  t110 = extract<23:16>(v2056)
  t111 = extract<15:8>(v2056)
  t112 = extract<63:56>(v2051)
  t113 = extract<55:48>(v2051)
  t114 = extract<47:40>(v2051)
  t115 = extract<39:32>(v2051)
  t116 = extract<31:24>(v2051)
  t117 = extract<23:16>(v2051)
  t118 = extract<15:8>(v2051)
  t119 = extract<63:56>(v2053)
  t120 = extract<55:48>(v2053)
  t121 = extract<47:40>(v2053)
  t122 = extract<39:32>(v2053)
  t123 = extract<31:24>(v2053)
  t124 = extract<23:16>(v2053)
  t125 = extract<15:8>(v2053)
  t126 = extract<63:56>(v2055)
  t127 = extract<55:48>(v2055)
  t128 = extract<47:40>(v2055)
  t129 = extract<39:32>(v2055)
  t130 = extract<31:24>(v2055)
  t131 = extract<23:16>(v2055)
  t132 = extract<15:8>(v2055)
  t133 = extract<63:56>(v2057)
  t134 = extract<55:48>(v2057)
  t135 = extract<47:40>(v2057)
  t136 = extract<39:32>(v2057)
  t137 = extract<31:24>(v2057)
  t138 = extract<23:16>(v2057)
  t139 = extract<15:8>(v2057)
  t140 = extract<63:56>(v2403)
  t141 = extract<55:48>(v2403)
  t142 = extract<47:40>(v2403)
  t143 = extract<39:32>(v2403)
  t144 = extract<31:24>(v2403)
  t145 = extract<23:16>(v2403)
  t146 = extract<15:8>(v2403)
  t147 = extract<63:56>(v2059)
  t148 = extract<55:48>(v2059)
  t149 = extract<47:40>(v2059)
  t150 = extract<39:32>(v2059)
  t151 = extract<31:24>(v2059)
  t152 = extract<23:16>(v2059)
  t153 = extract<15:8>(v2059)
  t154 = extract<63:56>(v2049)
  t155 = extract<55:48>(v2049)
  t156 = extract<47:40>(v2049)
  t157 = extract<39:32>(v2049)
  t158 = extract<31:24>(v2049)
  t159 = extract<23:16>(v2049)
  t160 = extract<15:8>(v2049)
  t161 = extract<63:56>(v3995)
  t162 = extract<55:48>(v3995)
  t163 = extract<47:40>(v3995)
  t164 = extract<39:32>(v3995)
  t165 = extract<31:24>(v3995)
  t166 = extract<23:16>(v3995)
  t167 = extract<15:8>(v3995)
  t168 = extract<63:56>(v3926)
  t169 = extract<55:48>(v3926)
  t170 = extract<47:40>(v3926)
  t171 = extract<39:32>(v3926)
  t172 = extract<31:24>(v3926)
  t173 = extract<23:16>(v3926)
  t174 = extract<15:8>(v3926)
  t175 = extract<63:56>(v3975)
  t176 = extract<55:48>(v3975)
  t177 = extract<47:40>(v3975)
  t178 = extract<39:32>(v3975)
  t179 = extract<31:24>(v3975)
  t180 = extract<23:16>(v3975)
  t181 = extract<15:8>(v3975)
  t182 = extract<63:56>(v4115)
  t183 = extract<55:48>(v4115)
  t184 = extract<47:40>(v4115)
  t185 = extract<39:32>(v4115)
  t186 = extract<31:24>(v4115)
  t187 = extract<23:16>(v4115)
  t188 = extract<15:8>(v4115)
  t189 = extract<63:56>(v4202)
  t190 = extract<55:48>(v4202)
  t191 = extract<47:40>(v4202)
  t192 = extract<39:32>(v4202)
  t193 = extract<31:24>(v4202)
  t194 = extract<23:16>(v4202)
  t195 = extract<15:8>(v4202)
  t196 = extract<63:56>(v4985)
  t197 = extract<55:48>(v4985)
  t198 = extract<47:40>(v4985)
  t199 = extract<39:32>(v4985)
  t200 = extract<31:24>(v4985)
  t201 = extract<23:16>(v4985)
  t202 = extract<15:8>(v4985)
  t203 = extract<63:56>(v5068)
  t204 = extract<55:48>(v5068)
  t205 = extract<47:40>(v5068)
  t206 = extract<39:32>(v5068)
  t207 = extract<31:24>(v5068)
  t208 = extract<23:16>(v5068)
  t209 = extract<15:8>(v5068)
  t210 = extract<63:56>(v5100)
  t211 = extract<55:48>(v5100)
  t212 = extract<47:40>(v5100)
  t213 = extract<39:32>(v5100)
  t214 = extract<31:24>(v5100)
  t215 = extract<23:16>(v5100)
  t216 = extract<15:8>(v5100)
  t217 = extract<63:56>(v6267)
  t218 = extract<55:48>(v6267)
  t219 = extract<47:40>(v6267)
  t220 = extract<39:32>(v6267)
  t221 = extract<31:24>(v6267)
  t222 = extract<23:16>(v6267)
  t223 = extract<15:8>(v6267)
  t224 = extract<63:56>(v5660)
  t225 = extract<55:48>(v5660)
  t226 = extract<47:40>(v5660)
  t227 = extract<39:32>(v5660)
  t228 = extract<31:24>(v5660)
  t229 = extract<23:16>(v5660)
  t230 = extract<15:8>(v5660)
  t231 = extract<63:56>(v6310)
  t232 = extract<55:48>(v6310)
  t233 = extract<47:40>(v6310)
  t234 = extract<39:32>(v6310)
  t235 = extract<31:24>(v6310)
  t236 = extract<23:16>(v6310)
  t237 = extract<15:8>(v6310)
  t238 = extract<63:56>(v6524)
  t239 = extract<55:48>(v6524)
  t240 = extract<47:40>(v6524)
  t241 = extract<39:32>(v6524)
  t242 = extract<31:24>(v6524)
  t243 = extract<23:16>(v6524)
  t244 = extract<15:8>(v6524)
  t245 = extract<63:56>(v6580)
  t246 = extract<55:48>(v6580)
  t247 = extract<47:40>(v6580)
  t248 = extract<39:32>(v6580)
  t249 = extract<31:24>(v6580)
  t250 = extract<23:16>(v6580)
  t251 = extract<15:8>(v6580)
  t252 = extract<63:56>(v6641)
  t253 = extract<55:48>(v6641)
  t254 = extract<47:40>(v6641)
  t255 = extract<39:32>(v6641)
  t256 = extract<31:24>(v6641)
  t257 = extract<23:16>(v6641)
  t258 = extract<15:8>(v6641)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416c6955: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14068e349: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14068e351: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14068e3f3: add r9, rax
    r9 = v2796;

    // 0x14068e41c: mov rdi, rdx
    rdi = v3005;

    // 0x14068e434: sub rcx, rax
    rcx = v3029;

    // 0x14068e450: add r9, rax
    r9 = v3055;

    // 0x14068e453: add r9, rdx
    r9 = v3067;

    // 0x14068e460: mov rbp, r12
    rbp = v2673;

    // 0x14068e463: mov r8, rsi
    r8 = v2790;

    // 0x14068e466: mov r12, rsi
    r12 = v2790;

    // 0x14068e473: mov rcx, r10
    rcx = v3109;

    // 0x14068e47a: mov rbx, rsi
    rbx = v2790;

    // 0x14068e490: mov rdx, r9
    rdx = v3149;

    // 0x14068e49e: add rdx, r14
    rdx = v3162;

    // 0x14068e4a1: mov r15, rdx
    r15 = v3166;

    // 0x14068e4a4: add rdx, rcx
    rdx = v3115;

    // 0x14068e51d: mov r10, rcx
    r10 = v3193;

    // 0x14068e5ab: mov rsi, qword ptr [rbp + 0xc0]
    rsi = v2390;

    // 0x14068e5e9: mov r11, qword ptr [rsp + 0x30]
    r11 = v2792;

    // 0x14068e5f1: mov rcx, rsi
    rcx = v3623;

    // 0x14068e5f7: mov rdi, rdx
    rdi = v3695;

    // 0x14068e628: sub rax, rdx
    rax = v3767;

    // 0x14068e648: mov r8, qword ptr [rbp + 0x50]
    r8 = v2054;

    // 0x14068e64c: sub rax, rdx
    rax = v3802;

    // 0x14068e64f: lea rcx, [rdi + rdx]
    rcx = v3723;

    // 0x14068e653: mov r13, qword ptr [rsp + 0x20]
    r13 = v2925;

    // 0x14068e65c: add rcx, rsi
    rcx = v3820;

    // 0x14068e65f: sub rax, rsi
    rax = v3812;

    // 0x14068e675: add rdx, rcx
    rdx = v3828;

    // 0x14068e687: mov rdi, r8
    rdi = v3810;

    // 0x14068e68a: xor rdi, rdx
    rdi = t1;

    // 0x14068e68d: imul rdi, rdx
    rdi = t2;

    // 0x14068e691: mov rcx, rdi
    rcx = v3888;

    // 0x14068e694: shr rcx, 0x3c
    rcx = t3;

    // 0x14068e698: mov rax, rdi
    rax = v3888;

    // 0x14068e69b: shr rax, 0x20
    rax = t4;

    // 0x14068e69f: shr rax, cl
    rax = t5;

    // 0x14068e6a2: xor rax, rdi
    rax = t6;

    // 0x14068e6af: mov r9, r8
    r9 = v3810;

    // 0x14068e6b2: xor r8, rdi
    r8 = t7;

    // 0x14068e6b5: imul r8, rdi
    r8 = t8;

    // 0x14068e6b9: mov rcx, r8
    rcx = v3935;

    // 0x14068e6bc: shr rcx, 0x3c
    rcx = t9;

    // 0x14068e6c0: mov rsi, r8
    rsi = v3935;

    // 0x14068e6c3: shr rsi, 0x20
    rsi = t10;

    // 0x14068e6c7: shr rsi, cl
    rsi = t11;

    // 0x14068e6ca: imul rax, rdx
    rax = t12;

    // 0x14068e6ce: xor rsi, r8
    rsi = t13;

    // 0x14068e6d1: imul rsi, rdi
    rsi = t14;

    // 0x14068e6d5: xor rax, rsi
    rax = t15;

    // 0x14068e6e4: xor rcx, rax
    rcx = t16;

    // 0x14068e6ec: setne dl
    rdx = t17;

    // 0x14068e706: mov rdx, r9
    rdx = v3926;

    // 0x14068e709: xor rdx, rax
    rdx = t18;

    // 0x14068e70c: imul rdx, rax
    rdx = t19;

    // 0x14068e710: mov rcx, rdx
    rcx = v4048;

    // 0x14068e713: shr rcx, 0x3c
    rcx = t20;

    // 0x14068e717: mov rdi, rdx
    rdi = v4048;

    // 0x14068e71a: shr rdi, 0x20
    rdi = t21;

    // 0x14068e71e: shr rdi, cl
    rdi = t22;

    // 0x14068e721: xor rdi, rdx
    rdi = t23;

    // 0x14068e724: imul rdi, rax
    rdi = t24;

    // 0x14068e730: xor rdi, rsi
    rdi = t25;

    // 0x14068e740: xor rax, rdi
    rax = t26;

    // 0x14068e74b: setne r12b
    r12 = t27;

    // 0x14068e759: mov rdi, r9
    rdi = v3926;

    // 0x14068e75c: xor rdi, rax
    rdi = t28;

    // 0x14068e75f: imul rdi, rax
    rdi = t29;

    // 0x14068e763: mov rcx, rdi
    rcx = v4146;

    // 0x14068e766: shr rcx, 0x3c
    rcx = t30;

    // 0x14068e76a: mov r8, rdi
    r8 = v4146;

    // 0x14068e76d: shr r8, 0x20
    r8 = t31;

    // 0x14068e771: shr r8, cl
    r8 = t32;

    // 0x14068e774: xor r8, rdi
    r8 = t33;

    // 0x14068e777: imul r8, rax
    r8 = t34;

    // 0x14068e77b: xor r8, rsi
    r8 = t35;

    // 0x14068e78b: xor rax, r8
    rax = t36;

    // 0x14068e796: setne r9b
    r9 = t37;

    // 0x14068e7a4: mov r11, qword ptr [rsp + 0x50]
    r11 = v2790;

    // 0x14068e7b7: mov rdi, r14
    rdi = v4226;

    // 0x14068e7ba: xor rdi, rax
    rdi = v4230;

    // 0x14068e7c1: mov rcx, rdi
    rcx = v4241;

    // 0x14068e7c8: mov rsi, rdi
    rsi = v4241;

    // 0x14068e7dc: mov r10, r14
    r10 = v4226;

    // 0x14068e7df: xor r10, r8
    r10 = v4270;

    // 0x14068e7e6: mov rcx, r10
    rcx = v4281;

    // 0x14068e7ed: mov rbx, r10
    rbx = v4281;

    // 0x14068e81f: mov r8, r14
    r8 = v4226;

    // 0x14068e827: xor r8, rdi
    r8 = v4348;

    // 0x14068e82e: mov rcx, r8
    rcx = v4370;

    // 0x14068e835: mov r10, r8
    r10 = v4370;

    // 0x14068e846: mov rbx, rsi
    rbx = v4317;

    // 0x14068e861: mov rsi, r13
    rsi = v3822;

    // 0x14068e864: mov rdi, qword ptr [rsp + 0x30]
    rdi = v2792;

    // 0x14068e86f: sete dl
    rdx = t38;

    // 0x14068e87c: xor r14, rax
    r14 = v4459;

    // 0x14068e883: mov rcx, r14
    rcx = v4468;

    // 0x14068e88a: mov r8, r14
    r8 = v4468;

    // 0x14068e894: and dl, sil
    rdx = t38;

    // 0x14068e8b3: mov rsi, rax
    rsi = v4538;

    // 0x14068e8c0: mov r8, r11
    r8 = v4224;

    // 0x14068e8c3: xor r8, r14
    r8 = v4542;

    // 0x14068e8ca: mov rcx, r8
    rcx = v4553;

    // 0x14068e8d1: mov rax, r8
    rax = v4553;

    // 0x14068e8f6: mov r14, r11
    r14 = v4224;

    // 0x14068e8f9: mov r10, r11
    r10 = v4224;

    // 0x14068e8fc: xor r14, r8
    r14 = v4613;

    // 0x14068e903: mov rcx, r14
    rcx = v4626;

    // 0x14068e90a: mov rsi, r14
    rsi = v4626;

    // 0x14068e928: xor r11, r8
    r11 = v4673;

    // 0x14068e92f: mov rcx, r11
    rcx = v4682;

    // 0x14068e936: mov r14, r11
    r14 = v4682;

    // 0x14068e96c: mov r11, qword ptr [rsp + 8]
    r11 = v3005;

    // 0x14068e97a: sete dl
    rdx = t38;

    // 0x14068e97d: and dl, r11b
    rdx = t38;

    // 0x14068e98a: mov rax, r10
    rax = v4617;

    // 0x14068e98d: xor rax, r11
    rax = v4785;

    // 0x14068e994: mov rcx, rax
    rcx = v4796;

    // 0x14068e99b: mov r14, rax
    r14 = v4796;

    // 0x14068e9ce: or r12, qword ptr [rsp + 0x18]
    r12 = t39;

    // 0x14068e9d3: or r9, r12
    r9 = t40;

    // 0x14068e9df: or rcx, rax
    rcx = v4891;

    // 0x14068e9e2: or r9, qword ptr [rsp + 0x28]
    r9 = t41;

    // 0x14068e9f0: or r9, rax
    r9 = v4911;

    // 0x14068e9f3: or r9, rcx
    r9 = v4931;

    // 0x14068e9f6: mov r13, rcx
    r13 = v4904;

    // 0x14068e9f9: or r9, qword ptr [rsp + 0x60]
    r9 = v4938;

    // 0x14068ea08: imul rax, r9
    rax = t42;

    // 0x14068ea16: add rcx, rax
    rcx = t43;

    // 0x14068ea21: mov rsi, qword ptr [rsp + 0x68]
    rsi = v3096;

    // 0x14068ea26: imul rcx, qword ptr [rsi + 0xe8]
    rcx = t44;

    // 0x14068ea36: mov dl, byte ptr [rsp + 0x48]
    rdx = t45;

    // 0x14068ea3f: setne cl
    rcx = t46;

    // 0x14068ea42: or cl, dl
    rcx = t46;

    // 0x14068ea44: and cl, al
    rcx = t46;

    // 0x14068ea49: or rax, r13
    rax = v5032;

    // 0x14068ea5e: imul rcx, rax
    rcx = v5052;

    // 0x14068ea6f: imul rdx, qword ptr [rsi + 0x100]
    rdx = v2055;

    // 0x14068ea7c: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x14068ea84: mov rbp, qword ptr [rsi + 8]
    rbp = v2048;

    // 0x14068ea88: mov r15, qword ptr [rsi + 0x88]
    r15 = v2058;

    // 0x14068ea8f: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x14068eaa8: mov rcx, qword ptr [rsp + 0x38]
    rcx = v3858;

    // 0x14068eaad: mov rdx, qword ptr [rsp + 0x78]
    rdx = v3075;

    // 0x14068eac0: mov rsi, r10
    rsi = v4617;

    // 0x14068eac3: xor rsi, rdx
    rsi = v5130;

    // 0x14068eaca: mov rcx, rsi
    rcx = v5141;

    // 0x14068ead1: mov rax, rsi
    rax = v5141;

    // 0x14068eae8: mov r8, r10
    r8 = v4617;

    // 0x14068eaeb: xor r8, rsi
    r8 = v5177;

    // 0x14068eaf2: mov rcx, r8
    rcx = v5188;

    // 0x14068eaf9: mov r11, r8
    r11 = v5188;

    // 0x14068eb1b: mov rsi, r10
    rsi = v4617;

    // 0x14068eb1e: xor rsi, rdx
    rsi = v5239;

    // 0x14068eb25: mov rcx, rsi
    rcx = v5250;

    // 0x14068eb2c: mov r8, rsi
    r8 = v5250;

    // 0x14068eb64: mov r8, r10
    r8 = v4617;

    // 0x14068eb67: xor r8, rdx
    r8 = v5316;

    // 0x14068eb6e: mov rcx, r8
    rcx = v5327;

    // 0x14068eb75: mov r11, r8
    r11 = v5327;

    // 0x14068eba8: xor r10, rsi
    r10 = v5399;

    // 0x14068ebaf: mov rcx, r10
    rcx = v5408;

    // 0x14068ebb6: mov r11, r10
    r11 = v5408;

    // 0x14068ebe6: mov rdx, qword ptr [rsp + 0x90]
    rdx = v4115;

    // 0x14068ebee: or rdx, qword ptr [rsp + 0x40]
    rdx = t47;

    // 0x14068ebf7: mov rcx, qword ptr [rsp + 0x10]
    rcx = v2850;

    // 0x14068ec0b: sub r8, r9
    r8 = v5511;

    // 0x14068ec1b: or rdx, qword ptr [rsp + 0x88]
    rdx = t48;

    // 0x14068ec28: sete al
    rax = t49;

    // 0x14068ec2d: mov rdx, rax
    rdx = v5549;

    // 0x14068ec4a: sub r15, rcx
    r15 = t50;

    // 0x14068ec57: add rbx, r15
    rbx = t51;

    // 0x14068ec64: or r15, qword ptr [rsp + 0x28]
    r15 = v2820;

    // 0x14068ec69: mov rsi, qword ptr [rsp + 0x58]
    rsi = v4918;

    // 0x14068ec6e: or r15, rsi
    r15 = v5604;

    // 0x14068ec71: mov rdi, rdx
    rdi = v5556;

    // 0x14068ec79: or r15, rdx
    r15 = v5613;

    // 0x14068ec7c: or r15, r13
    r15 = v5633;

    // 0x14068ec7f: mov r10, qword ptr [rsp + 0x60]
    r10 = v4584;

    // 0x14068ec84: or r15, r10
    r15 = v5640;

    // 0x14068ec87: imul rbx, r15
    rbx = v5587;

    // 0x14068ec8b: add rbx, rax
    rbx = t52;

    // 0x14068ec8e: mov r11, qword ptr [rsp + 0xc0]
    r11 = v3926;

    // 0x14068ec96: sub rax, r11
    rax = t53;

    // 0x14068ec9d: add rax, r11
    rax = v5668;

    // 0x14068ecaa: xor r11, r14
    r11 = t54;

    // 0x14068ecad: imul r11, r14
    r11 = t55;

    // 0x14068ecb1: mov rcx, r11
    rcx = v5699;

    // 0x14068ecb4: shr rcx, 0x3c
    rcx = t56;

    // 0x14068ecb8: mov rdx, r11
    rdx = v5699;

    // 0x14068ecbb: shr rdx, 0x20
    rdx = t57;

    // 0x14068ecbf: shr rdx, cl
    rdx = t58;

    // 0x14068ecc2: xor rdx, r11
    rdx = t59;

    // 0x14068ecc5: imul rdx, r14
    rdx = t60;

    // 0x14068ecc9: xor rdx, qword ptr [rsp + 0xb8]
    rdx = t61;

    // 0x14068ecd1: add r8, r9
    r8 = v5496;

    // 0x14068ecd4: mov rcx, rdx
    rcx = v5739;

    // 0x14068ecd7: sub rcx, r8
    rcx = v5754;

    // 0x14068ece4: add r9, rcx
    r9 = t62;

    // 0x14068ecf5: mov r14, qword ptr [rsp + 0x70]
    r14 = v4226;

    // 0x14068ecfa: xor r14, r11
    r14 = v5778;

    // 0x14068ed01: mov rcx, r14
    rcx = v5789;

    // 0x14068ed08: mov r12, r14
    r12 = v5789;

    // 0x14068ed12: add r9, r8
    r9 = v5746;

    // 0x14068ed2e: sub r11, r9
    r11 = v5844;

    // 0x14068ed35: mov rdi, rsi
    rdi = v5611;

    // 0x14068ed38: sub r12, r9
    r12 = v5837;

    // 0x14068ed3b: sub r12, r11
    r12 = v5860;

    // 0x14068ed55: mov r13, qword ptr [rsp + 0x50]
    r13 = v2790;

    // 0x14068ed5a: xor r13, r12
    r13 = v5886;

    // 0x14068ed61: mov rcx, r13
    rcx = v5897;

    // 0x14068ed68: mov rsi, r13
    rsi = v5897;

    // 0x14068ed81: mov r13, r10
    r13 = v5647;

    // 0x14068ed8c: add r10, r9
    r10 = v5818;

    // 0x14068ed8f: mov rcx, rsi
    rcx = v5937;

    // 0x14068ed92: sub rcx, r9
    rcx = v5960;

    // 0x14068ed95: sub rcx, r11
    rcx = v5962;

    // 0x14068ed98: sub rcx, r14
    rcx = v5970;

    // 0x14068eda5: sub r9, r10
    r9 = v5986;

    // 0x14068eda8: mov r14, qword ptr [rsp + 0x18]
    r14 = v4891;

    // 0x14068edb1: sub rcx, r9
    rcx = v5978;

    // 0x14068edc1: add r10, qword ptr [rsp + 8]
    r10 = v5083;

    // 0x14068edc6: add r10, r9
    r10 = v6020;

    // 0x14068edd6: mov rcx, qword ptr [rsp + 0x20]
    rcx = v4859;

    // 0x14068eddf: add r8, r11
    r8 = v6038;

    // 0x14068edf1: imul r9, rbp
    r9 = t63;

    // 0x14068edf5: sub r9, rax
    r9 = t64;

    // 0x14068ee08: mov r12, qword ptr [rsp + 0x30]
    r12 = v2792;

    // 0x14068ee10: sub r10, rax
    r10 = t65;

    // 0x14068ee13: sub r10, r9
    r10 = v6100;

    // 0x14068ee20: add r11, r10
    r11 = t66;

    // 0x14068ee23: sub rbp, rax
    rbp = t67;

    // 0x14068ee33: sub r10, rax
    r10 = t68;

    // 0x14068ee36: add rax, r9
    rax = v5682;

    // 0x14068ee39: sub rbp, r9
    rbp = v6126;

    // 0x14068ee3c: sub r10, r9
    r10 = v6143;

    // 0x14068ee43: add rax, r11
    rax = v6151;

    // 0x14068ee46: sub rbp, r11
    rbp = v6159;

    // 0x14068ee49: sub r10, r11
    r10 = v6167;

    // 0x14068ee4c: mov r9, rbp
    r9 = v6187;

    // 0x14068ee53: sub r10, r9
    r10 = v6195;

    // 0x14068ee60: add r11, r10
    r11 = t69;

    // 0x14068ee63: add rax, r9
    rax = v6179;

    // 0x14068ee66: sub rbp, r9
    rbp = v6187;

    // 0x14068ee6d: add rax, r11
    rax = v6227;

    // 0x14068ee70: sub rbp, r11
    rbp = v6235;

    // 0x14068ee77: add rbp, rax
    rbp = v6247;

    // 0x14068ee7a: mov r12, qword ptr [rsp + 0x68]
    r12 = v3096;

    // 0x14068ee90: mov rax, qword ptr [rsp + 0xa0]
    rax = v4985;

    // 0x14068eeaa: mov rbp, qword ptr [rsp + 0x38]
    rbp = v5469;

    // 0x14068eebd: add rcx, rdi
    rcx = v6331;

    // 0x14068eec0: mov r8, qword ptr [rsp + 0x40]
    r8 = v5521;

    // 0x14068eec9: sub rdi, rcx
    rdi = v6327;

    // 0x14068eed6: add r9, rdi
    r9 = v6355;

    // 0x14068eed9: mov r11, qword ptr [rsp + 0x10]
    r11 = v5556;

    // 0x14068eee2: or r11, r8
    r11 = v6341;

    // 0x14068eef3: sub rdi, r9
    rdi = v6347;

    // 0x14068ef00: add r10, rdi
    r10 = v6392;

    // 0x14068ef03: mov rax, qword ptr [rsp + 0x58]
    rax = v4918;

    // 0x14068ef0c: sub rdi, r10
    rdi = v6384;

    // 0x14068ef0f: add r8, rdi
    r8 = v6378;

    // 0x14068ef12: mov rbx, r13
    rbx = v5944;

    // 0x14068ef19: or rbx, rax
    rbx = v6402;

    // 0x14068ef1c: mov r14, qword ptr [rsp + 0x50]
    r14 = v2790;

    // 0x14068ef21: mov r13, qword ptr [rsp + 0xc8]
    r13 = v3695;

    // 0x14068ef30: mov rax, qword ptr [rsp + 0x70]
    rax = v4226;

    // 0x14068ef38: sub rax, r11
    rax = v6455;

    // 0x14068ef3f: lea rbx, [r11 + r13]
    rbx = v6439;

    // 0x14068ef43: sub r14, r11
    r14 = v6441;

    // 0x14068ef46: add rbx, rax
    rbx = v6475;

    // 0x14068ef49: sub r14, rax
    r14 = v6477;

    // 0x14068ef55: add r14, rbx
    r14 = v6485;

    // 0x14068ef60: mov rax, qword ptr [rsp + 0x48]
    rax = v5068;

    // 0x14068ef7c: mov rax, qword ptr [rsp + 0xb0]
    rax = v5100;

    // 0x14068ef84: sub rax, r11
    rax = t70;

    // 0x14068ef91: add rbx, rax
    rbx = t71;

    // 0x14068ef94: imul rbx, r15
    rbx = v6558;

    // 0x14068efa5: add r14, rbx
    r14 = t72;

    // 0x14068efb0: sub rsi, rdx
    rsi = t73;

    // 0x14068efbd: add r11, rsi
    r11 = t74;

    // 0x14068efc0: add rdx, qword ptr [rsp + 8]
    rdx = t75;

    // 0x14068efcf: add rsi, rdx
    rsi = t76;

    // 0x14068efd2: mov rax, qword ptr [rsp + 0x20]
    rax = v4859;

    // 0x14068efdb: add rsi, r11
    rsi = v6627;

    // 0x14068efe6: sub rdi, r8
    rdi = v6408;

    // 0x14068eff3: add rdx, rdi
    rdx = v6668;

    // 0x14068effc: sub rdi, rdx
    rdi = v6660;

    // 0x14068f009: add rsi, rdi
    rsi = v6690;

    // 0x14068f010: add rbp, qword ptr [rsp + 0xd0]
    rbp = v3623;

    // 0x14068f018: add rbp, rcx
    rbp = v6704;

    // 0x14068f01b: add rbp, r9
    rbp = v6712;

    // 0x14068f01e: add rbp, r10
    rbp = v6720;

    // 0x14068f021: add rbp, r8
    rbp = v6728;

    // 0x14068f024: add rbp, rdx
    rbp = v6736;

    // 0x14068f027: add rbp, rsi
    rbp = v6744;

    // 0x14068f043: pop rbp
    rbp = v2057;

    // 0x14044979a: mov rsp, r12
    rsp = v6275;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6267;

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
    rsi = v5660;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6310;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6505;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6524;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6580;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404497aa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t77;
    *(uint8_t*)0x7fff001fee4e = t78;
    *(uint8_t*)0x7fff001fee4d = t79;
    *(uint8_t*)0x7fff001fee4c = t80;
    *(uint8_t*)0x7fff001fee4b = t81;
    *(uint8_t*)0x7fff001fee4a = t82;
    *(uint8_t*)0x7fff001fee49 = t83;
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
    *(uint8_t*)0x7fff001fee77 = t84;
    *(uint8_t*)0x7fff001fee76 = t85;
    *(uint8_t*)0x7fff001fee75 = t86;
    *(uint8_t*)0x7fff001fee74 = t87;
    *(uint8_t*)0x7fff001fee73 = t88;
    *(uint8_t*)0x7fff001fee72 = t89;
    *(uint8_t*)0x7fff001fee71 = t90;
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
    *(uint8_t*)0x7fff001fee97 = t91;
    *(uint8_t*)0x7fff001fee96 = t92;
    *(uint8_t*)0x7fff001fee95 = t93;
    *(uint8_t*)0x7fff001fee94 = t94;
    *(uint8_t*)0x7fff001fee93 = t95;
    *(uint8_t*)0x7fff001fee92 = t96;
    *(uint8_t*)0x7fff001fee91 = t97;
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
    *(uint8_t*)0x7fff001feecf = t98;
    *(uint8_t*)0x7fff001feece = t99;
    *(uint8_t*)0x7fff001feecd = t100;
    *(uint8_t*)0x7fff001feecc = t101;
    *(uint8_t*)0x7fff001feecb = t102;
    *(uint8_t*)0x7fff001feeca = t103;
    *(uint8_t*)0x7fff001feec9 = t104;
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
    *(uint8_t*)0x7fff001fee27 = t105;
    *(uint8_t*)0x7fff001fee26 = t106;
    *(uint8_t*)0x7fff001fee25 = t107;
    *(uint8_t*)0x7fff001fee24 = t108;
    *(uint8_t*)0x7fff001fee23 = t109;
    *(uint8_t*)0x7fff001fee22 = t110;
    *(uint8_t*)0x7fff001fee21 = t111;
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
    *(uint8_t*)0x7fff001fef2f = t112;
    *(uint8_t*)0x7fff001fef2e = t113;
    *(uint8_t*)0x7fff001fef2d = t114;
    *(uint8_t*)0x7fff001fef2c = t115;
    *(uint8_t*)0x7fff001fef2b = t116;
    *(uint8_t*)0x7fff001fef2a = t117;
    *(uint8_t*)0x7fff001fef29 = t118;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t119;
    *(uint8_t*)0x7fff001fef3e = t120;
    *(uint8_t*)0x7fff001fef3d = t121;
    *(uint8_t*)0x7fff001fef3c = t122;
    *(uint8_t*)0x7fff001fef3b = t123;
    *(uint8_t*)0x7fff001fef3a = t124;
    *(uint8_t*)0x7fff001fef39 = t125;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t126;
    *(uint8_t*)0x7fff001fef46 = t127;
    *(uint8_t*)0x7fff001fef45 = t128;
    *(uint8_t*)0x7fff001fef44 = t129;
    *(uint8_t*)0x7fff001fef43 = t130;
    *(uint8_t*)0x7fff001fef42 = t131;
    *(uint8_t*)0x7fff001fef41 = t132;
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
    *(uint8_t*)0x7fff001fef67 = t133;
    *(uint8_t*)0x7fff001fef66 = t134;
    *(uint8_t*)0x7fff001fef65 = t135;
    *(uint8_t*)0x7fff001fef64 = t136;
    *(uint8_t*)0x7fff001fef63 = t137;
    *(uint8_t*)0x7fff001fef62 = t138;
    *(uint8_t*)0x7fff001fef61 = t139;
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
    *(uint8_t*)0x7fff001fef97 = t140;
    *(uint8_t*)0x7fff001fef96 = t141;
    *(uint8_t*)0x7fff001fef95 = t142;
    *(uint8_t*)0x7fff001fef94 = t143;
    *(uint8_t*)0x7fff001fef93 = t144;
    *(uint8_t*)0x7fff001fef92 = t145;
    *(uint8_t*)0x7fff001fef91 = t146;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t147;
    *(uint8_t*)0x7fff001fef9e = t148;
    *(uint8_t*)0x7fff001fef9d = t149;
    *(uint8_t*)0x7fff001fef9c = t150;
    *(uint8_t*)0x7fff001fef9b = t151;
    *(uint8_t*)0x7fff001fef9a = t152;
    *(uint8_t*)0x7fff001fef99 = t153;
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
    *(uint8_t*)0x7fff001fefb7 = t154;
    *(uint8_t*)0x7fff001fefb6 = t155;
    *(uint8_t*)0x7fff001fefb5 = t156;
    *(uint8_t*)0x7fff001fefb4 = t157;
    *(uint8_t*)0x7fff001fefb3 = t158;
    *(uint8_t*)0x7fff001fefb2 = t159;
    *(uint8_t*)0x7fff001fefb1 = t160;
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

    // 0x1404723cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416c6966: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416c6977: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14068e341: push rbp
    *(uint8_t*)0x7fff001fee37 = t133;
    *(uint8_t*)0x7fff001fee36 = t134;
    *(uint8_t*)0x7fff001fee35 = t135;
    *(uint8_t*)0x7fff001fee34 = t136;
    *(uint8_t*)0x7fff001fee33 = t137;
    *(uint8_t*)0x7fff001fee32 = t138;
    *(uint8_t*)0x7fff001fee31 = t139;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14068e372: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf6f267abcaaa4111;

    // 0x14068e379: mov qword ptr [rsp + 0x28], rdi
    *(uint64_t*)0x7fff001fed80 = v2820;

    // 0x14068e38a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf6f267abcaaa4112;

    // 0x14068e391: mov qword ptr [rsp + 0x10], rdi
    *(uint64_t*)0x7fff001fed68 = v2850;

    // 0x14068e3c1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd5aea04b0080751f;

    // 0x14068e3d5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd5aea04b00807520;

    // 0x14068e3dc: mov qword ptr [rsp + 0x20], rdi
    *(uint64_t*)0x7fff001fed78 = v2925;

    // 0x14068e3ee: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed8f = 0x79;
    *(uint8_t*)0x7fff001fed8e = 0x89;
    *(uint8_t*)0x7fff001fed8d = 0x42;
    *(uint8_t*)0x7fff001fed8c = 0xc6;
    *(uint8_t*)0x7fff001fed8b = 0x75;
    *(uint8_t*)0x7fff001fed8a = 0x42;
    *(uint8_t*)0x7fff001fed89 = 0x63;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14068e416: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb9dabaed70c3d10a;

    // 0x14068e41f: mov qword ptr [rsp + 8], rdx
    *(uint64_t*)0x7fff001fed60 = v3005;

    // 0x14068e456: mov qword ptr [rsp + 0x78], r9
    *(uint8_t*)0x7fff001fedd7 = 0x7;
    *(uint8_t*)0x7fff001fedd6 = 0x42;
    *(uint8_t*)0x7fff001fedd5 = 0xee;
    *(uint8_t*)0x7fff001fedd4 = 0xf7;
    *(uint8_t*)0x7fff001fedd3 = 0xa8;
    *(uint8_t*)0x7fff001fedd2 = 0xa0;
    *(uint8_t*)0x7fff001fedd1 = 0xa5;
    *(uint64_t*)0x7fff001fedd0 = v3075;

    // 0x14068e47d: mov qword ptr [rsp + 0x50], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2790;

    // 0x14068e4e3: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068e4ec: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068e526: cmp r14, r15
    *(bytes<0>*)<sym> = v3162;

    // 0x14068e52c: cmp rcx, r15
    *(bytes<0>*)<sym> = v3193;

    // 0x14068e57c: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068e58f: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068e598: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068e5a3: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068e5a6: mov qword ptr [rsp + 0x68], rbp
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v3096;

    // 0x14068e5b2: mov qword ptr [rsp + 0xd0], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v3623;

    // 0x14068e5fa: mov qword ptr [rsp + 0xc8], rdx
    *(uint8_t*)0x7fff001fee27 = 0x1e;
    *(uint8_t*)0x7fff001fee26 = 0xb6;
    *(uint8_t*)0x7fff001fee25 = 0xef;
    *(uint8_t*)0x7fff001fee24 = 0xaa;
    *(uint8_t*)0x7fff001fee23 = 0xdb;
    *(uint8_t*)0x7fff001fee22 = 0xec;
    *(uint8_t*)0x7fff001fee21 = 0x5e;
    *(uint64_t*)0x7fff001fee20 = v3695;

    // 0x14068e678: mov qword ptr [rsp + 0x38], rdx
    *(uint64_t*)0x7fff001fed90 = v3858;

    // 0x14068e6e7: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fed9f = t161;
    *(uint8_t*)0x7fff001fed9e = t162;
    *(uint8_t*)0x7fff001fed9d = t163;
    *(uint8_t*)0x7fff001fed9c = t164;
    *(uint8_t*)0x7fff001fed9b = t165;
    *(uint8_t*)0x7fff001fed9a = t166;
    *(uint8_t*)0x7fff001fed99 = t167;
    *(uint64_t*)0x7fff001fed98 = v3995;

    // 0x14068e6ef: mov qword ptr [rsp + 0x18], rdx
    *(uint64_t*)0x7fff001fed70 = v4013;

    // 0x14068e6fe: mov qword ptr [rsp + 0xc0], r9
    *(uint8_t*)0x7fff001fee1f = t168;
    *(uint8_t*)0x7fff001fee1e = t169;
    *(uint8_t*)0x7fff001fee1d = t170;
    *(uint8_t*)0x7fff001fee1c = t171;
    *(uint8_t*)0x7fff001fee1b = t172;
    *(uint8_t*)0x7fff001fee1a = t173;
    *(uint8_t*)0x7fff001fee19 = t174;
    *(uint64_t*)0x7fff001fee18 = v3926;

    // 0x14068e728: mov qword ptr [rsp + 0xb8], rsi
    *(uint8_t*)0x7fff001fee17 = t175;
    *(uint8_t*)0x7fff001fee16 = t176;
    *(uint8_t*)0x7fff001fee15 = t177;
    *(uint8_t*)0x7fff001fee14 = t178;
    *(uint8_t*)0x7fff001fee13 = t179;
    *(uint8_t*)0x7fff001fee12 = t180;
    *(uint8_t*)0x7fff001fee11 = t181;
    *(uint64_t*)0x7fff001fee10 = v3975;

    // 0x14068e743: mov qword ptr [rsp + 0x90], rax
    *(uint8_t*)0x7fff001fedef = t182;
    *(uint8_t*)0x7fff001fedee = t183;
    *(uint8_t*)0x7fff001feded = t184;
    *(uint8_t*)0x7fff001fedec = t185;
    *(uint8_t*)0x7fff001fedeb = t186;
    *(uint8_t*)0x7fff001fedea = t187;
    *(uint8_t*)0x7fff001fede9 = t188;
    *(uint64_t*)0x7fff001fede8 = v4115;

    // 0x14068e78e: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001fede7 = t189;
    *(uint8_t*)0x7fff001fede6 = t190;
    *(uint8_t*)0x7fff001fede5 = t191;
    *(uint8_t*)0x7fff001fede4 = t192;
    *(uint8_t*)0x7fff001fede3 = t193;
    *(uint8_t*)0x7fff001fede2 = t194;
    *(uint8_t*)0x7fff001fede1 = t195;
    *(uint64_t*)0x7fff001fede0 = v4202;

    // 0x14068e822: mov qword ptr [rsp + 0x70], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4226;

    // 0x14068e849: mov qword ptr [rsp + 0xa8], rsi
    *(uint8_t*)0x7fff001fee07 = 0xfa;
    *(uint8_t*)0x7fff001fee06 = 0xef;
    *(uint8_t*)0x7fff001fee05 = 0xb1;
    *(uint8_t*)0x7fff001fee04 = 0xbf;
    *(uint8_t*)0x7fff001fee03 = 0x8a;
    *(uint8_t*)0x7fff001fee02 = 0xa7;
    *(uint8_t*)0x7fff001fee01 = 0xa1;
    *(uint64_t*)0x7fff001fee00 = v4317;

    // 0x14068e8e0: mov qword ptr [rsp + 0x60], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4584;

    // 0x14068e957: mov qword ptr [rsp + 0x98], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xea;
    *(uint8_t*)0x7fff001fedf6 = 0xd2;
    *(uint8_t*)0x7fff001fedf5 = 0xc2;
    *(uint8_t*)0x7fff001fedf4 = 0x3e;
    *(uint8_t*)0x7fff001fedf3 = 0xe6;
    *(uint8_t*)0x7fff001fedf2 = 0x53;
    *(uint8_t*)0x7fff001fedf1 = 0x28;
    *(uint64_t*)0x7fff001fedf0 = v4662;

    // 0x14068e9b9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5d76d40a6c54e958;

    // 0x14068e9c9: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4859;

    // 0x14068e9da: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4891;

    // 0x14068e9eb: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4918;

    // 0x14068ea1d: mov byte ptr [rsp + 7], al
    *(uint8_t*)0x7fff001fed5f = 0x8a;

    // 0x14068ea2e: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fedff = t196;
    *(uint8_t*)0x7fff001fedfe = t197;
    *(uint8_t*)0x7fff001fedfd = t198;
    *(uint8_t*)0x7fff001fedfc = t199;
    *(uint8_t*)0x7fff001fedfb = t200;
    *(uint8_t*)0x7fff001fedfa = t201;
    *(uint8_t*)0x7fff001fedf9 = t202;
    *(uint64_t*)0x7fff001fedf8 = v4985;

    // 0x14068ea4c: mov qword ptr [rsp + 0x80], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4945;

    // 0x14068ea77: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001feda7 = t203;
    *(uint8_t*)0x7fff001feda6 = t204;
    *(uint8_t*)0x7fff001feda5 = t205;
    *(uint8_t*)0x7fff001feda4 = t206;
    *(uint8_t*)0x7fff001feda3 = t207;
    *(uint8_t*)0x7fff001feda2 = t208;
    *(uint8_t*)0x7fff001feda1 = t209;
    *(uint64_t*)0x7fff001feda0 = v5068;

    // 0x14068ea7f: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed67 = 0x3e;
    *(uint8_t*)0x7fff001fed66 = 0xf8;
    *(uint8_t*)0x7fff001fed65 = 0xa6;
    *(uint8_t*)0x7fff001fed64 = 0xe5;
    *(uint8_t*)0x7fff001fed63 = 0x57;
    *(uint8_t*)0x7fff001fed62 = 0x7;
    *(uint8_t*)0x7fff001fed61 = 0x85;
    *(uint64_t*)0x7fff001fed60 = v5083;

    // 0x14068ea96: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fee0f = t210;
    *(uint8_t*)0x7fff001fee0e = t211;
    *(uint8_t*)0x7fff001fee0d = t212;
    *(uint8_t*)0x7fff001fee0c = t213;
    *(uint8_t*)0x7fff001fee0b = t214;
    *(uint8_t*)0x7fff001fee0a = t215;
    *(uint8_t*)0x7fff001fee09 = t216;
    *(uint64_t*)0x7fff001fee08 = v5100;

    // 0x14068eab2: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x1e;
    *(uint8_t*)0x7fff001ff00e = 0xb6;
    *(uint8_t*)0x7fff001ff00d = 0xef;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0xdb;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x5e;
    *(uint64_t*)0x7fff001ff008 = v5115;

    // 0x14068ebd4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe14c602ae1e3ea1e;

    // 0x14068ebe1: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5469;

    // 0x14068ec16: mov qword ptr [rsp + 0x40], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5521;

    // 0x14068ec74: mov qword ptr [rsp + 0x10], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5556;

    // 0x14068ede2: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fed87 = 0x4;
    *(uint8_t*)0x7fff001fed86 = 0x22;
    *(uint8_t*)0x7fff001fed85 = 0xd4;
    *(uint8_t*)0x7fff001fed84 = 0x64;
    *(uint8_t*)0x7fff001fed83 = 0x81;
    *(uint8_t*)0x7fff001fed82 = 0x8b;
    *(uint8_t*)0x7fff001fed81 = 0x43;
    *(uint64_t*)0x7fff001fed80 = v6052;

    // 0x14068ee7f: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x4;
    *(uint8_t*)0x7fff001fee46 = 0x22;
    *(uint8_t*)0x7fff001fee45 = 0xd4;
    *(uint8_t*)0x7fff001fee44 = 0x64;
    *(uint8_t*)0x7fff001fee43 = 0x81;
    *(uint8_t*)0x7fff001fee42 = 0x8b;
    *(uint8_t*)0x7fff001fee41 = 0x43;
    *(uint64_t*)0x7fff001fee40 = v6052;

    // 0x14068ee83: mov qword ptr [r12 + 8], rbp
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
    *(uint64_t*)0x7fff001fee48 = v6267;

    // 0x14068ee88: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
    *(uint64_t*)0x7fff001feec8 = v5660;

    // 0x14068ee98: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v6310;

    // 0x14068ef58: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x1e;
    *(uint8_t*)0x7fff001fef36 = 0xb6;
    *(uint8_t*)0x7fff001fef35 = 0xef;
    *(uint8_t*)0x7fff001fef34 = 0xaa;
    *(uint8_t*)0x7fff001fef33 = 0xdb;
    *(uint8_t*)0x7fff001fef32 = 0xec;
    *(uint8_t*)0x7fff001fef31 = 0x5e;
    *(uint64_t*)0x7fff001fef30 = v6505;

    // 0x14068ef65: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t238;
    *(uint8_t*)0x7fff001fef46 = t239;
    *(uint8_t*)0x7fff001fef45 = t240;
    *(uint8_t*)0x7fff001fef44 = t241;
    *(uint8_t*)0x7fff001fef43 = t242;
    *(uint8_t*)0x7fff001fef42 = t243;
    *(uint8_t*)0x7fff001fef41 = t244;
    *(uint64_t*)0x7fff001fef40 = v6524;

    // 0x14068efa8: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t245;
    *(uint8_t*)0x7fff001fefb6 = t246;
    *(uint8_t*)0x7fff001fefb5 = t247;
    *(uint8_t*)0x7fff001fefb4 = t248;
    *(uint8_t*)0x7fff001fefb3 = t249;
    *(uint8_t*)0x7fff001fefb2 = t250;
    *(uint8_t*)0x7fff001fefb1 = t251;
    *(uint64_t*)0x7fff001fefb0 = v6580;

    // 0x14068efde: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t252;
    *(uint8_t*)0x7fff001fefde = t253;
    *(uint8_t*)0x7fff001fefdd = t254;
    *(uint8_t*)0x7fff001fefdc = t255;
    *(uint8_t*)0x7fff001fefdb = t256;
    *(uint8_t*)0x7fff001fefda = t257;
    *(uint8_t*)0x7fff001fefd9 = t258;
    *(uint64_t*)0x7fff001fefd8 = v6641;

    // 0x14044979d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1404497a2;

    // 0x1404497aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1404497ae;

    // 0x1eb6efaadbec7778: add byte ptr [rax], al
    *(uint8_t*)0x1eb6efaadbec5eec = 0x74;
```
