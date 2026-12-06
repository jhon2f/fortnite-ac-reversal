# Devirtualized pseudocode — chain bdll_180398c51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180398c51` |
| seed | `0xe8d69d0fc23c71e5` |
| insns_emulated | `787` |
| expected_insns | `695` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 703 |
| raw mem_writes | 948 |
| stmts after lifting | 1651 |
| constant-only writes before fold | 1065 |
| constant-only writes after fold  | 1065 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 490 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x464a1db436ecf0ec
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2886 - v2861)
    t2 = (v2954 + v2969)
    t3 = (v3198 - v2833)
    t4 = (v3611 - v3613)
    t5 = (v3615 - v3631)
    t6 = (v3646 + v3638)
    t7 = (v3631 + v3613)
    t8 = (v5098 ^ v5094)
    t9 = (v5100 * v5094)
   t10 = (v5111 >> 0x3c)
   t11 = (v5120 >> 0x20)
   t12 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t13 = (v5138 ^ v5136)
   t14 = (v5140 * v5136)
   t15 = (v5151 >> 0x3c)
   t16 = (v5160 >> 0x20)
   t17 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t18 = (v5129 ^ v5107)
   t19 = (v5176 * v5094)
   t20 = (v5169 ^ v5147)
   t21 = (v5187 * v5136)
   t22 = (v5183 ^ v5194)
   t23 = (v5205 ^ v5198)
   t24 = (v5216 ^ v5214)
   t25 = (v5218 * v5214)
   t26 = (v5229 >> 0x3c)
   t27 = (v5238 >> 0x20)
   t28 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
   t29 = (v5247 ^ v5225)
   t30 = (v5254 * v5214)
   t31 = (v5261 ^ v5194)
   t32 = (v5272 ^ v5265)
   t33 = (v5283 ^ v5281)
   t34 = (v5285 * v5281)
   t35 = (v5296 >> 0x3c)
   t36 = (v5305 >> 0x20)
   t37 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
   t38 = (v5274 | v5207)
   t39 = (v5314 ^ v5292)
   t40 = (v5328 * v5281)
   t41 = (v5335 ^ v5194)
   t42 = (v5346 ^ v5339)
   t43 = (v5348 | v5321)
   t44 = concat(0x0, ((v5397 == 1) ? 0x1 : 0x0))
   t45 = (v5096 ^ v5401)
   t46 = (v5403 * v5401)
   t47 = (v5414 >> 0x3c)
   t48 = (v5423 >> 0x20)
   t49 = (v5425 >> (zext<64>(extract<7:0>(v5416)) & 0x3f))
   t50 = (v5432 ^ v5410)
   t51 = (v5459 * v5401)
   t52 = (v5466 ^ v5194)
   t53 = (v5481 + v5470)
   t54 = (v5540 + v5532)
   t55 = (v5689 - v5691)
   t56 = (v5890 - v5892)
   t57 = (v5980 - v5714)
   t58 = (v6340 * v6338)
   t59 = (v6346 >> 0x20)
   t60 = (v6355 >> 0x3c)
   t61 = (v6348 >> (zext<64>(extract<7:0>(v6357)) & 0x3f))
   t62 = (v6364 ^ v6342)
   t63 = (v6371 * v6338)
   t64 = (v6378 ^ v6336)
   t65 = (v6389 * v6382)
   t66 = (v6395 ^ v6391)
   t67 = (v6382 * v6412)
   t68 = (v6418 ^ v6414)
   t69 = (v6437 * v6334)
   t70 = extract<127:64>((zext<?>(v6437) * 0x24afbbec))
   t71 = extract<63:0>(bvudiv(concat(v6440, v6439), 0x0))
   t72 = extract<63:0>(bvurem(concat(v6440, v6439), 0x0))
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
  t164 = extract<63:56>(v2820)
  t165 = extract<55:48>(v2820)
  t166 = extract<47:40>(v2820)
  t167 = extract<39:32>(v2820)
  t168 = extract<31:24>(v2820)
  t169 = extract<23:16>(v2820)
  t170 = extract<15:8>(v2820)
  t171 = extract<63:56>(v2835)
  t172 = extract<55:48>(v2835)
  t173 = extract<47:40>(v2835)
  t174 = extract<39:32>(v2835)
  t175 = extract<31:24>(v2835)
  t176 = extract<23:16>(v2835)
  t177 = extract<15:8>(v2835)
  t178 = extract<63:56>(v2848)
  t179 = extract<55:48>(v2848)
  t180 = extract<47:40>(v2848)
  t181 = extract<39:32>(v2848)
  t182 = extract<31:24>(v2848)
  t183 = extract<23:16>(v2848)
  t184 = extract<15:8>(v2848)
  t185 = extract<63:56>(v2913)
  t186 = extract<55:48>(v2913)
  t187 = extract<47:40>(v2913)
  t188 = extract<39:32>(v2913)
  t189 = extract<31:24>(v2913)
  t190 = extract<23:16>(v2913)
  t191 = extract<15:8>(v2913)
  t192 = extract<63:56>(v2926)
  t193 = extract<55:48>(v2926)
  t194 = extract<47:40>(v2926)
  t195 = extract<39:32>(v2926)
  t196 = extract<31:24>(v2926)
  t197 = extract<23:16>(v2926)
  t198 = extract<15:8>(v2926)
  t199 = extract<63:56>(v2941)
  t200 = extract<55:48>(v2941)
  t201 = extract<47:40>(v2941)
  t202 = extract<39:32>(v2941)
  t203 = extract<31:24>(v2941)
  t204 = extract<23:16>(v2941)
  t205 = extract<15:8>(v2941)
  t206 = extract<63:56>(v2988)
  t207 = extract<55:48>(v2988)
  t208 = extract<47:40>(v2988)
  t209 = extract<39:32>(v2988)
  t210 = extract<31:24>(v2988)
  t211 = extract<23:16>(v2988)
  t212 = extract<15:8>(v2988)
  t213 = extract<63:56>(v5489)
  t214 = extract<55:48>(v5489)
  t215 = extract<47:40>(v5489)
  t216 = extract<39:32>(v5489)
  t217 = extract<31:24>(v5489)
  t218 = extract<23:16>(v5489)
  t219 = extract<15:8>(v5489)
  t220 = extract<63:56>(v5906)
  t221 = extract<55:48>(v5906)
  t222 = extract<47:40>(v5906)
  t223 = extract<39:32>(v5906)
  t224 = extract<31:24>(v5906)
  t225 = extract<23:16>(v5906)
  t226 = extract<15:8>(v5906)
  t227 = extract<63:56>(v6079)
  t228 = extract<55:48>(v6079)
  t229 = extract<47:40>(v6079)
  t230 = extract<39:32>(v6079)
  t231 = extract<31:24>(v6079)
  t232 = extract<23:16>(v6079)
  t233 = extract<15:8>(v6079)
  t234 = extract<63:56>(v6262)
  t235 = extract<55:48>(v6262)
  t236 = extract<47:40>(v6262)
  t237 = extract<39:32>(v6262)
  t238 = extract<31:24>(v6262)
  t239 = extract<23:16>(v6262)
  t240 = extract<15:8>(v6262)
  t241 = extract<63:56>(v6220)
  t242 = extract<55:48>(v6220)
  t243 = extract<47:40>(v6220)
  t244 = extract<39:32>(v6220)
  t245 = extract<31:24>(v6220)
  t246 = extract<23:16>(v6220)
  t247 = extract<15:8>(v6220)
  t248 = extract<63:56>(v6254)
  t249 = extract<55:48>(v6254)
  t250 = extract<47:40>(v6254)
  t251 = extract<39:32>(v6254)
  t252 = extract<31:24>(v6254)
  t253 = extract<23:16>(v6254)
  t254 = extract<15:8>(v6254)
  t255 = (v6248 & v6397)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b4d7e1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ffe22b: mov rbp, rsp
    rbp = v2770;

    // 0x180ffe235: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ffe240: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ffe24c: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180ffe251: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ffe25d: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180ffe265: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180ffe271: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180ffe280: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180ffe288: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180ffe2a9: mov rdx, rdi
    rdx = v2884;

    // 0x180ffe2ac: sub rdx, rcx
    rdx = t1;

    // 0x180ffe2bf: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180ffe2ce: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180ffe2dd: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180ffe2e5: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180ffe2f1: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180ffe31e: add rsi, r9
    rsi = t2;

    // 0x180ffe333: mov rsi, rdx
    rsi = v2956;

    // 0x180ffe348: mov r11, rsi
    r11 = v3042;

    // 0x180ffe34f: or r10, r11
    r10 = v3009;

    // 0x180ffe37a: or rdx, r11
    rdx = v3106;

    // 0x180ffe39a: mov rsi, rdi
    rsi = v2884;

    // 0x180ffe3c2: mov rdx, rdi
    rdx = v2884;

    // 0x180ffe3c5: sub rdx, rax
    rdx = t3;

    // 0x180ffe3e0: mov rdx, rdi
    rdx = v2884;

    // 0x180ffe3f7: add rsi, rax
    rsi = v3232;

    // 0x180ffe45d: add rax, rcx
    rax = v3308;

    // 0x180ffe481: mov r14, rsi
    r14 = v3363;

    // 0x180ffe49b: mov r9, rsi
    r9 = v3434;

    // 0x180ffe4b2: sub rcx, rdx
    rcx = v3458;

    // 0x180ffe4c9: add rax, rdx
    rax = v3484;

    // 0x180ffe4d0: add rax, rsi
    rax = v3503;

    // 0x180ffe4e0: mov rdx, r13
    rdx = v2939;

    // 0x180ffe508: mov rcx, rsi
    rcx = v3544;

    // 0x180ffe50f: add rcx, rdx
    rcx = v3565;

    // 0x180ffe520: mov rax, rdi
    rax = v2884;

    // 0x180ffe523: mov rdx, qword ptr [rbp - 8]
    rdx = v2941;

    // 0x180ffe527: sub rax, rdx
    rax = t4;

    // 0x180ffe52a: mov r9, rbx
    r9 = v2882;

    // 0x180ffe53e: sub rax, rsi
    rax = t5;

    // 0x180ffe54b: add rcx, rax
    rcx = t6;

    // 0x180ffe552: add rsi, rdx
    rsi = t7;

    // 0x180ffe555: add rsi, rcx
    rsi = v3660;

    // 0x180ffe565: mov rcx, r8
    rcx = v2818;

    // 0x180ffe58f: sub rax, r10
    rax = v3726;

    // 0x180ffe5af: add rdi, r10
    rdi = v2884;

    // 0x180ffe5b2: sub rdx, r10
    rdx = v3761;

    // 0x180ffe5b9: add rdi, r11
    rdi = v3769;

    // 0x180ffe5bc: sub rdx, r11
    rdx = v3777;

    // 0x180ffe5c9: mov r10, r13
    r10 = v2939;

    // 0x180ffe5cc: xor r10, rax
    r10 = v3805;

    // 0x180ffe5d3: mov rcx, r10
    rcx = v3816;

    // 0x180ffe5da: mov r14, r10
    r14 = v3816;

    // 0x180ffe602: mov r10, r13
    r10 = v2939;

    // 0x180ffe605: xor r10, rdx
    r10 = v3866;

    // 0x180ffe60c: mov rcx, r10
    rcx = v3877;

    // 0x180ffe613: mov rax, r10
    rax = v3877;

    // 0x180ffe635: mov r12, r13
    r12 = v2939;

    // 0x180ffe638: xor r12, rdx
    r12 = v3924;

    // 0x180ffe63f: mov rcx, r12
    rcx = v3946;

    // 0x180ffe646: mov r10, r12
    r10 = v3946;

    // 0x180ffe671: mov rdx, r13
    rdx = v2939;

    // 0x180ffe674: xor rdx, rax
    rdx = v4003;

    // 0x180ffe67b: mov rcx, rdx
    rcx = v4014;

    // 0x180ffe682: mov r12, rdx
    r12 = v4014;

    // 0x180ffe6c9: mov rdx, r13
    rdx = v2939;

    // 0x180ffe6cc: xor rdx, rax
    rdx = v4099;

    // 0x180ffe6d3: mov rcx, rdx
    rcx = v4110;

    // 0x180ffe6da: mov r12, rdx
    r12 = v4110;

    // 0x180ffe6fb: mov rax, qword ptr [rbp - 8]
    rax = v2941;

    // 0x180ffe6ff: mov rax, qword ptr [r9 + rax]
    rax = v3190;

    // 0x180ffe728: mov r10, rax
    r10 = v4203;

    // 0x180ffe739: mov rdx, r9
    rdx = v4197;

    // 0x180ffe73c: xor rdx, rdi
    rdx = v4223;

    // 0x180ffe743: mov rcx, rdx
    rcx = v4234;

    // 0x180ffe74a: mov rax, rdx
    rax = v4234;

    // 0x180ffe761: mov rsi, r9
    rsi = v4197;

    // 0x180ffe764: mov r11, r9
    r11 = v4197;

    // 0x180ffe767: xor rsi, rdx
    rsi = v4270;

    // 0x180ffe76e: mov rcx, rsi
    rcx = v4283;

    // 0x180ffe775: mov r9, rsi
    r9 = v4283;

    // 0x180ffe797: mov rsi, r11
    rsi = v4274;

    // 0x180ffe79a: xor rsi, rdx
    rsi = v4334;

    // 0x180ffe7a1: mov rcx, rsi
    rcx = v4345;

    // 0x180ffe7a8: mov rdi, rsi
    rdi = v4345;

    // 0x180ffe7ed: sub rdi, r8
    rdi = v4434;

    // 0x180ffe804: mov r9, r11
    r9 = v4274;

    // 0x180ffe80b: xor r9, rsi
    r9 = v4457;

    // 0x180ffe812: mov rcx, r9
    rcx = v4479;

    // 0x180ffe819: mov r10, r9
    r10 = v4479;

    // 0x180ffe841: mov r14, rdx
    r14 = v4550;

    // 0x180ffe851: mov r9, r11
    r9 = v4274;

    // 0x180ffe854: xor r9, rsi
    r9 = v4556;

    // 0x180ffe85b: mov rcx, r9
    rcx = v4567;

    // 0x180ffe862: mov r10, r9
    r10 = v4567;

    // 0x180ffe87d: add rdi, r8
    rdi = v4410;

    // 0x180ffe880: sub r10, rdi
    r10 = v4625;

    // 0x180ffe89a: mov rsi, r13
    rsi = v2939;

    // 0x180ffe89d: xor rsi, rdx
    rsi = v4658;

    // 0x180ffe8a4: mov rcx, rsi
    rcx = v4669;

    // 0x180ffe8ab: mov rax, rsi
    rax = v4669;

    // 0x180ffe8b9: add r9, rdi
    r9 = v4632;

    // 0x180ffe8cd: mov rdi, r13
    rdi = v2939;

    // 0x180ffe8d0: xor rdi, rsi
    rdi = v4721;

    // 0x180ffe8d7: mov rcx, rdi
    rcx = v4732;

    // 0x180ffe8de: mov rdx, rdi
    rdx = v4732;

    // 0x180ffe8fc: mov rdi, r13
    rdi = v2939;

    // 0x180ffe8ff: xor rdi, rsi
    rdi = v4779;

    // 0x180ffe906: mov rcx, rdi
    rcx = v4790;

    // 0x180ffe90d: mov r8, rdi
    r8 = v4790;

    // 0x180ffe93e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3363;

    // 0x180ffe94f: sub r11, r9
    r11 = v4866;

    // 0x180ffe970: mov rdi, r13
    rdi = v2939;

    // 0x180ffe973: xor rdi, rsi
    rdi = v4909;

    // 0x180ffe97a: mov rcx, rdi
    rcx = v4920;

    // 0x180ffe981: mov r8, rdi
    r8 = v4920;

    // 0x180ffe9be: xor r13, rdx
    r13 = v5001;

    // 0x180ffe9c5: mov rcx, r13
    rcx = v5010;

    // 0x180ffe9cc: mov rsi, r13
    rsi = v5010;

    // 0x180ffe9e0: sub rsi, r9
    rsi = v5050;

    // 0x180ffe9e3: sub rsi, r11
    rsi = v5057;

    // 0x180ffe9f3: mov r13, qword ptr [rbp - 0x18]
    r13 = v3434;

    // 0x180ffea07: mov r12, qword ptr [rbp - 0x28]
    r12 = v2835;

    // 0x180ffea0b: mov rdi, r12
    rdi = v5096;

    // 0x180ffea0e: xor rdi, rsi
    rdi = t8;

    // 0x180ffea11: imul rdi, rsi
    rdi = t9;

    // 0x180ffea15: mov rcx, rdi
    rcx = v5107;

    // 0x180ffea18: shr rcx, 0x3c
    rcx = t10;

    // 0x180ffea1c: mov rdx, rdi
    rdx = v5107;

    // 0x180ffea1f: shr rdx, 0x20
    rdx = t11;

    // 0x180ffea23: shr rdx, cl
    rdx = t12;

    // 0x180ffea30: mov r15, r12
    r15 = v5096;

    // 0x180ffea33: xor r15, rbx
    r15 = t13;

    // 0x180ffea36: imul r15, rbx
    r15 = t14;

    // 0x180ffea3a: mov rcx, r15
    rcx = v5147;

    // 0x180ffea3d: shr rcx, 0x3c
    rcx = t15;

    // 0x180ffea41: mov rax, r15
    rax = v5147;

    // 0x180ffea44: shr rax, 0x20
    rax = t16;

    // 0x180ffea48: shr rax, cl
    rax = t17;

    // 0x180ffea4b: xor rdx, rdi
    rdx = t18;

    // 0x180ffea4e: imul rdx, rsi
    rdx = t19;

    // 0x180ffea52: xor rax, r15
    rax = t20;

    // 0x180ffea55: imul rax, rbx
    rax = t21;

    // 0x180ffea59: xor rdx, rax
    rdx = t22;

    // 0x180ffea66: xor rsi, rdx
    rsi = t23;

    // 0x180ffea73: mov rdi, r12
    rdi = v5096;

    // 0x180ffea76: xor rdi, rdx
    rdi = t24;

    // 0x180ffea79: imul rdi, rdx
    rdi = t25;

    // 0x180ffea7d: mov rcx, rdi
    rcx = v5225;

    // 0x180ffea80: shr rcx, 0x3c
    rcx = t26;

    // 0x180ffea84: mov rbx, rdi
    rbx = v5225;

    // 0x180ffea87: shr rbx, 0x20
    rbx = t27;

    // 0x180ffea8b: shr rbx, cl
    rbx = t28;

    // 0x180ffea8e: xor rbx, rdi
    rbx = t29;

    // 0x180ffea91: imul rbx, rdx
    rbx = t30;

    // 0x180ffea95: xor rbx, rax
    rbx = t31;

    // 0x180ffeaa2: xor rdx, rbx
    rdx = t32;

    // 0x180ffeaaf: mov rbx, r12
    rbx = v5096;

    // 0x180ffeab2: xor rbx, rdi
    rbx = t33;

    // 0x180ffeab5: imul rbx, rdi
    rbx = t34;

    // 0x180ffeab9: mov rcx, rbx
    rcx = v5292;

    // 0x180ffeabc: shr rcx, 0x3c
    rcx = t35;

    // 0x180ffeac0: mov r15, rbx
    r15 = v5292;

    // 0x180ffeac3: shr r15, 0x20
    r15 = t36;

    // 0x180ffeac7: shr r15, cl
    r15 = t37;

    // 0x180ffeaca: or rdx, rsi
    rdx = t38;

    // 0x180ffeacd: xor r15, rbx
    r15 = t39;

    // 0x180ffead0: imul r15, rdi
    r15 = t40;

    // 0x180ffead4: xor r15, rax
    r15 = t41;

    // 0x180ffeae1: xor rcx, r15
    rcx = t42;

    // 0x180ffeaed: add rbx, r9
    rbx = v4702;

    // 0x180ffeafa: sub rdi, rbx
    rdi = v5369;

    // 0x180ffeb07: or rcx, rdx
    rcx = t43;

    // 0x180ffeb0a: sete sil
    rsi = t44;

    // 0x180ffeb18: xor r12, r15
    r12 = t45;

    // 0x180ffeb1b: imul r12, r15
    r12 = t46;

    // 0x180ffeb1f: mov rcx, r12
    rcx = v5410;

    // 0x180ffeb22: shr rcx, 0x3c
    rcx = t47;

    // 0x180ffeb26: mov rdx, r12
    rdx = v5410;

    // 0x180ffeb29: shr rdx, 0x20
    rdx = t48;

    // 0x180ffeb2d: shr rdx, cl
    rdx = t49;

    // 0x180ffeb33: mov rcx, rsi
    rcx = v5439;

    // 0x180ffeb3a: xor rdx, r12
    rdx = t50;

    // 0x180ffeb3d: imul rdx, r15
    rdx = t51;

    // 0x180ffeb41: xor rdx, rax
    rdx = t52;

    // 0x180ffeb4e: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x180ffeb58: add rsi, rdx
    rsi = t53;

    // 0x180ffeb5f: sub rdx, r9
    rdx = v5470;

    // 0x180ffeb62: sub rdx, r11
    rdx = v5508;

    // 0x180ffeb65: sub rdx, r10
    rdx = v5516;

    // 0x180ffeb68: sub rdx, rdi
    rdx = v5524;

    // 0x180ffeb75: add r8, rdx
    r8 = t54;

    // 0x180ffeb78: add rbx, rax
    rbx = v5479;

    // 0x180ffeb7b: add rbx, rdi
    rbx = v5550;

    // 0x180ffeb8f: add rsi, r8
    rsi = v5568;

    // 0x180ffebab: add rdx, rdi
    rdx = v5594;

    // 0x180ffebae: mov r12, qword ptr [rbp - 0x48]
    r12 = v4416;

    // 0x180ffebb6: sub rdi, rdx
    rdi = v5590;

    // 0x180ffebc3: add r8, rdi
    r8 = v5618;

    // 0x180ffebc6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4596;

    // 0x180ffebce: sub rdi, r8
    rdi = v5610;

    // 0x180ffebdb: add r9, rdi
    r9 = v5642;

    // 0x180ffebde: mov rax, qword ptr [rbp - 0x38]
    rax = v4876;

    // 0x180ffebe6: sub rdi, r9
    rdi = v5634;

    // 0x180ffebf3: add r10, rdi
    r10 = v5666;

    // 0x180ffebf6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4983;

    // 0x180ffebfe: or rbx, rax
    rbx = v5652;

    // 0x180ffec01: mov r13, qword ptr [rbp - 0x98]
    r13 = v2913;

    // 0x180ffec08: mov rax, qword ptr [rbp - 0x58]
    rax = v4169;

    // 0x180ffec0c: sub r13, rax
    r13 = t55;

    // 0x180ffec0f: mov r11, rcx
    r11 = v5628;

    // 0x180ffec12: or r11, r12
    r11 = v5604;

    // 0x180ffec19: add rax, r11
    rax = v5691;

    // 0x180ffec1c: mov r15, qword ptr [rbp - 0x20]
    r15 = v2900;

    // 0x180ffec2b: add r11, r15
    r11 = v5732;

    // 0x180ffec2e: sub r13, r11
    r13 = v5693;

    // 0x180ffec35: sub rdi, r10
    rdi = v5658;

    // 0x180ffec42: add r11, rdi
    r11 = v5775;

    // 0x180ffec49: or r14, r12
    r14 = v5604;

    // 0x180ffec4c: or r14, rbx
    r14 = v5682;

    // 0x180ffec4f: or r14, rcx
    r14 = v5628;

    // 0x180ffec52: mov r12, qword ptr [rbp - 0x28]
    r12 = v2835;

    // 0x180ffec56: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4184;

    // 0x180ffec5a: sub r12, rbx
    r12 = v5810;

    // 0x180ffec61: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x180ffec68: sub r15, rbx
    r15 = v5826;

    // 0x180ffec6b: add rbx, r12
    rbx = v5822;

    // 0x180ffec6e: sub r15, r12
    r15 = v5828;

    // 0x180ffec71: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5439;

    // 0x180ffec79: add r15, rbx
    r15 = v5836;

    // 0x180ffec7c: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x180ffec89: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2820;

    // 0x180ffec90: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2926;

    // 0x180ffec97: sub rbx, r15
    rbx = t56;

    // 0x180ffec9e: add rbx, r15
    rbx = v5892;

    // 0x180ffeca6: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2969;

    // 0x180ffecad: add r15, qword ptr [rbp - 0x50]
    r15 = v5925;

    // 0x180ffecb5: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2988;

    // 0x180ffecbc: sub rbx, r15
    rbx = v5939;

    // 0x180ffecbf: add r15, qword ptr [rbp - 0x88]
    r15 = v3274;

    // 0x180ffecca: add r15, rbx
    r15 = v5949;

    // 0x180ffecd5: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2848;

    // 0x180ffecdc: sub rbx, rax
    rbx = t57;

    // 0x180ffecdf: mov r15, qword ptr [rbp - 0x20]
    r15 = v5732;

    // 0x180ffece3: sub rbx, r15
    rbx = v5982;

    // 0x180ffece6: add r15, rax
    r15 = v5714;

    // 0x180ffece9: sub rbx, r13
    rbx = v5992;

    // 0x180ffecec: add r15, r13
    r15 = v6000;

    // 0x180ffecf3: add r15, rbx
    r15 = v6016;

    // 0x180ffecfe: or r14, rcx
    r14 = v5852;

    // 0x180ffed01: mov rax, rcx
    rax = v5852;

    // 0x180ffed09: add r14, qword ptr [rbp - 0x78]
    r14 = v3565;

    // 0x180ffed15: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5489;

    // 0x180ffed30: sub rdi, r11
    rdi = v5767;

    // 0x180ffed3d: add rbx, rdi
    rbx = v6106;

    // 0x180ffed44: add rcx, qword ptr [rbp - 0x70]
    rcx = v2818;

    // 0x180ffed48: add rcx, rdx
    rcx = v6120;

    // 0x180ffed4b: add rcx, r8
    rcx = v6128;

    // 0x180ffed4e: add rcx, r9
    rcx = v6136;

    // 0x180ffed51: add rcx, r10
    rcx = v6144;

    // 0x180ffed54: add rcx, r11
    rcx = v6152;

    // 0x180ffed57: add rcx, rbx
    rcx = v6160;

    // 0x180ffed71: pop rbp
    rbp = v2057;

    // 0x1803e1096: mov rsp, r12
    rsp = v5866;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5858;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5906;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5961;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6028;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6060;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6236;

    // 0x18014a178: mov rax, rcx
    rax = v6234;

    // 0x18014a185: mov rsi, rcx
    rsi = v6234;

    // 0x18014a188: imul rsi, r11
    rsi = t58;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6342;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t59;

    // 0x18014a193: mov rcx, rsi
    rcx = v6342;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t60;

    // 0x18014a19a: shr rdx, cl
    rdx = t61;

    // 0x18014a19d: xor rdx, rsi
    rdx = t62;

    // 0x18014a1a0: imul rdx, r11
    rdx = t63;

    // 0x18014a1a4: xor rdx, rax
    rdx = t64;

    // 0x18014a1b1: imul rax, rdx
    rax = t65;

    // 0x18014a1bf: xor rcx, rax
    rcx = t66;

    // 0x18014a1d1: imul rdx, rax
    rdx = t67;

    // 0x18014a1df: xor rsi, rdx
    rsi = t68;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6397;

    // 0x18014a1ea: mov rax, r11
    rax = v6427;

    // 0x18014a1ed: mul r10
    rax = t69;
    rdx = t70;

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

    // 0x180398c68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b4d7f2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b4d803: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ffe22a: push rbp
    *(uint8_t*)0x7fff001fee37 = t150;
    *(uint8_t*)0x7fff001fee36 = t151;
    *(uint8_t*)0x7fff001fee35 = t152;
    *(uint8_t*)0x7fff001fee34 = t153;
    *(uint8_t*)0x7fff001fee33 = t154;
    *(uint8_t*)0x7fff001fee32 = t155;
    *(uint8_t*)0x7fff001fee31 = t156;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ffe239: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x6d;
    *(uint8_t*)0x7fff001feda6 = 0xf;
    *(uint8_t*)0x7fff001feda5 = 0x3e;
    *(uint8_t*)0x7fff001feda4 = 0xd;
    *(uint8_t*)0x7fff001feda3 = 0x2b;
    *(uint8_t*)0x7fff001feda2 = 0xda;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x180ffe245: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t157;
    *(uint8_t*)0x7fff001fed7e = t158;
    *(uint8_t*)0x7fff001fed7d = t159;
    *(uint8_t*)0x7fff001fed7c = t160;
    *(uint8_t*)0x7fff001fed7b = t161;
    *(uint8_t*)0x7fff001fed7a = t162;
    *(uint8_t*)0x7fff001fed79 = t163;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x180ffe256: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t164;
    *(uint8_t*)0x7fff001fed76 = t165;
    *(uint8_t*)0x7fff001fed75 = t166;
    *(uint8_t*)0x7fff001fed74 = t167;
    *(uint8_t*)0x7fff001fed73 = t168;
    *(uint8_t*)0x7fff001fed72 = t169;
    *(uint8_t*)0x7fff001fed71 = t170;
    *(uint64_t*)0x7fff001fed70 = v2820;

    // 0x180ffe26d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t171;
    *(uint8_t*)0x7fff001fee0e = t172;
    *(uint8_t*)0x7fff001fee0d = t173;
    *(uint8_t*)0x7fff001fee0c = t174;
    *(uint8_t*)0x7fff001fee0b = t175;
    *(uint8_t*)0x7fff001fee0a = t176;
    *(uint8_t*)0x7fff001fee09 = t177;
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x180ffe279: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t178;
    *(uint8_t*)0x7fff001fed6e = t179;
    *(uint8_t*)0x7fff001fed6d = t180;
    *(uint8_t*)0x7fff001fed6c = t181;
    *(uint8_t*)0x7fff001fed6b = t182;
    *(uint8_t*)0x7fff001fed6a = t183;
    *(uint8_t*)0x7fff001fed69 = t184;
    *(uint64_t*)0x7fff001fed68 = v2848;

    // 0x180ffe29c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf05f8b376781b6aa;

    // 0x180ffe2bb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2900;

    // 0x180ffe2c7: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t185;
    *(uint8_t*)0x7fff001fed9e = t186;
    *(uint8_t*)0x7fff001fed9d = t187;
    *(uint8_t*)0x7fff001fed9c = t188;
    *(uint8_t*)0x7fff001fed9b = t189;
    *(uint8_t*)0x7fff001fed9a = t190;
    *(uint8_t*)0x7fff001fed99 = t191;
    *(uint64_t*)0x7fff001fed98 = v2913;

    // 0x180ffe2d6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t192;
    *(uint8_t*)0x7fff001fed86 = t193;
    *(uint8_t*)0x7fff001fed85 = t194;
    *(uint8_t*)0x7fff001fed84 = t195;
    *(uint8_t*)0x7fff001fed83 = t196;
    *(uint8_t*)0x7fff001fed82 = t197;
    *(uint8_t*)0x7fff001fed81 = t198;
    *(uint64_t*)0x7fff001fed80 = v2926;

    // 0x180ffe2ed: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t199;
    *(uint8_t*)0x7fff001fee2e = t200;
    *(uint8_t*)0x7fff001fee2d = t201;
    *(uint8_t*)0x7fff001fee2c = t202;
    *(uint8_t*)0x7fff001fee2b = t203;
    *(uint8_t*)0x7fff001fee2a = t204;
    *(uint8_t*)0x7fff001fee29 = t205;
    *(uint64_t*)0x7fff001fee28 = v2941;

    // 0x180ffe317: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xff;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xff;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0xdb;
    *(uint8_t*)0x7fff001fed92 = 0x50;
    *(uint8_t*)0x7fff001fed91 = 0x44;
    *(uint64_t*)0x7fff001fed90 = v2969;

    // 0x180ffe321: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t206;
    *(uint8_t*)0x7fff001fed8e = t207;
    *(uint8_t*)0x7fff001fed8d = t208;
    *(uint8_t*)0x7fff001fed8c = t209;
    *(uint8_t*)0x7fff001fed8b = t210;
    *(uint8_t*)0x7fff001fed8a = t211;
    *(uint8_t*)0x7fff001fed89 = t212;
    *(uint64_t*)0x7fff001fed88 = v2988;

    // 0x180ffe33d: cmp r10d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ffe359: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ffe3a4: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3146;

    // 0x180ffe3cc: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7 = 0x63;
    *(uint8_t*)0x6 = 0x12;
    *(uint8_t*)0x5 = 0xd4;
    *(uint8_t*)0x4 = 0x17;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0xbf;
    *(uint8_t*)0x1 = 0xf2;
    *(uint64_t*)0x0 = v3190;

    // 0x180ffe407: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x24;
    *(uint8_t*)0x7fff001fedaa = 0xaf;
    *(uint8_t*)0x7fff001feda9 = 0xbb;
    *(uint64_t*)0x7fff001feda8 = v3274;

    // 0x180ffe418: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x18032087f = 0x0;
    *(uint8_t*)0x18032087e = 0x0;
    *(uint8_t*)0x18032087d = 0x0;
    *(uint8_t*)0x18032087c = 0x0;
    *(uint8_t*)0x18032087b = 0x24;
    *(uint8_t*)0x18032087a = 0xaf;
    *(uint8_t*)0x180320879 = 0xbb;
    *(uint64_t*)0x180320878 = v3274;

    // 0x180ffe456: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xbb0c7dc2239dd398;

    // 0x180ffe484: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3363;

    // 0x180ffe494: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x88d9cc6fe10de82e;

    // 0x180ffe49e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3434;

    // 0x180ffe4c5: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x180ffe4f3: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x5d;
    *(uint8_t*)0x7fff001fedb2 = 0x16;
    *(uint8_t*)0x7fff001fedb1 = 0x19;
    *(uint64_t*)0x7fff001fedb0 = v3544;

    // 0x180ffe504: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0xa2;
    *(uint8_t*)0x7fff001fedba = 0xe9;
    *(uint8_t*)0x7fff001fedb9 = 0xe6;
    *(uint64_t*)0x7fff001fedb8 = v3565;

    // 0x180ffe51c: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x180320887 = 0x0;
    *(uint8_t*)0x180320886 = 0x0;
    *(uint8_t*)0x180320885 = 0x0;
    *(uint8_t*)0x180320884 = 0x0;
    *(uint8_t*)0x180320883 = 0xa2;
    *(uint8_t*)0x180320882 = 0xe9;
    *(uint8_t*)0x180320881 = 0xe6;
    *(uint64_t*)0x180320880 = v3590;

    // 0x180ffe631: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180ffe6f8: cmp r12, rax
    *(bytes<0>*)<sym> = 0x461ca7013f23f761;

    // 0x180ffe703: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x63;
    *(uint8_t*)0x7fff001fedde = 0x12;
    *(uint8_t*)0x7fff001feddd = 0xd4;
    *(uint8_t*)0x7fff001feddc = 0x17;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0xbf;
    *(uint8_t*)0x7fff001fedd9 = 0xf2;
    *(uint64_t*)0x7fff001fedd8 = v4169;

    // 0x180ffe715: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4184;

    // 0x180ffe72b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4203;

    // 0x180ffe7df: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4416;

    // 0x180ffe807: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4274;

    // 0x180ffe83b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa48a3d4e6c622487;

    // 0x180ffe86f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4596;

    // 0x180ffe955: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4876;

    // 0x180ffe99f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc2018adf5f6c54ff;

    // 0x180ffe9b0: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4983;

    // 0x180ffeb36: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5439;

    // 0x180ffeb5b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t213;
    *(uint8_t*)0x7fff001fee1e = t214;
    *(uint8_t*)0x7fff001fee1d = t215;
    *(uint8_t*)0x7fff001fee1c = t216;
    *(uint8_t*)0x7fff001fee1b = t217;
    *(uint8_t*)0x7fff001fee1a = t218;
    *(uint8_t*)0x7fff001fee19 = t219;
    *(uint64_t*)0x7fff001fee18 = v5489;

    // 0x180ffec27: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5732;

    // 0x180ffec80: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xf6;
    *(uint8_t*)0x7fff001fee46 = 0x9c;
    *(uint8_t*)0x7fff001fee45 = 0xc5;
    *(uint8_t*)0x7fff001fee44 = 0xf7;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0xa9;
    *(uint8_t*)0x7fff001fee41 = 0x8f;
    *(uint64_t*)0x7fff001fee40 = v5580;

    // 0x180ffec84: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5858;

    // 0x180ffeca1: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t220;
    *(uint8_t*)0x7fff001feebe = t221;
    *(uint8_t*)0x7fff001feebd = t222;
    *(uint8_t*)0x7fff001feebc = t223;
    *(uint8_t*)0x7fff001feebb = t224;
    *(uint8_t*)0x7fff001feeba = t225;
    *(uint8_t*)0x7fff001feeb9 = t226;
    *(uint64_t*)0x7fff001feeb8 = v5906;

    // 0x180ffeccd: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x24;
    *(uint8_t*)0x7fff001feec2 = 0xaf;
    *(uint8_t*)0x7fff001feec1 = 0xbb;
    *(uint64_t*)0x7fff001feec0 = v5961;

    // 0x180ffecf6: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = 0x63;
    *(uint8_t*)0x7fff001fef0e = 0x12;
    *(uint8_t*)0x7fff001fef0d = 0xd4;
    *(uint8_t*)0x7fff001fef0c = 0x17;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0xbf;
    *(uint8_t*)0x7fff001fef09 = 0xf2;
    *(uint64_t*)0x7fff001fef08 = v6028;

    // 0x180ffed0d: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xa2;
    *(uint8_t*)0x7fff001fefb2 = 0xe9;
    *(uint8_t*)0x7fff001fefb1 = 0xe6;
    *(uint64_t*)0x7fff001fefb0 = v6060;

    // 0x180ffed19: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t227;
    *(uint8_t*)0x7fff001fefde = t228;
    *(uint8_t*)0x7fff001fefdd = t229;
    *(uint8_t*)0x7fff001fefdc = t230;
    *(uint8_t*)0x7fff001fefdb = t231;
    *(uint8_t*)0x7fff001fefda = t232;
    *(uint8_t*)0x7fff001fefd9 = t233;
    *(uint64_t*)0x7fff001fefd8 = v6079;

    // 0x1803e1099: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1803e109e;

    // 0x1803e10a6: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1803e10ab;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t234;
    *(uint8_t*)0x7fff001feff6 = t235;
    *(uint8_t*)0x7fff001feff5 = t236;
    *(uint8_t*)0x7fff001feff4 = t237;
    *(uint8_t*)0x7fff001feff3 = t238;
    *(uint8_t*)0x7fff001feff2 = t239;
    *(uint8_t*)0x7fff001feff1 = t240;
    *(uint64_t*)0x7fff001feff0 = v6262;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t241;
    *(uint8_t*)0x7fff001fefee = t242;
    *(uint8_t*)0x7fff001fefed = t243;
    *(uint8_t*)0x7fff001fefec = t244;
    *(uint8_t*)0x7fff001fefeb = t245;
    *(uint8_t*)0x7fff001fefea = t246;
    *(uint8_t*)0x7fff001fefe9 = t247;
    *(uint64_t*)0x7fff001fefe8 = v6220;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t248;
    *(uint8_t*)0x7fff001fefe6 = t249;
    *(uint8_t*)0x7fff001fefe5 = t250;
    *(uint8_t*)0x7fff001fefe4 = t251;
    *(uint8_t*)0x7fff001fefe3 = t252;
    *(uint8_t*)0x7fff001fefe2 = t253;
    *(uint8_t*)0x7fff001fefe1 = t254;
    *(uint64_t*)0x7fff001fefe0 = v6254;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6248;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t255;
```
