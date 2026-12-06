# Devirtualized pseudocode — chain bdll_1803fa325

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fa325` |
| seed | `0xfde2c1e3df89daf7` |
| insns_emulated | `881` |
| expected_insns | `789` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 788 |
| raw mem_writes | 1037 |
| stmts after lifting | 1825 |
| constant-only writes before fold | 1129 |
| constant-only writes after fold  | 1129 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 523 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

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
    t1 = (v3305 - v3303)
    t2 = (v3356 - v3363)
    t3 = (v3384 + v3376)
    t4 = -(v3450)
    t5 = (v3452 - v3303)
    t6 = (v3543 + v3535)
    t7 = (v3471 + 0x600000000400)
    t8 = (v3583 + v3535)
    t9 = (v3535 + v2247)
   t10 = (v3675 + v4082)
   t11 = (v3677 + v4082)
   t12 = (v5485 - v5487)
   t13 = (v5503 - v5487)
   t14 = (v5489 - v5527)
   t15 = (v5513 - v5549)
   t16 = (v5577 + v5527)
   t17 = (v5579 + v5569)
   t18 = (v5527 + v5569)
   t19 = (v5535 - v5569)
   t20 = -(v5595)
   t21 = (v5708 + v5706)
   t22 = (v5726 + v5706)
   t23 = (v5734 - v5744)
   t24 = (v5750 - v5744)
   t25 = (v5710 - v5758)
   t26 = (v5758 + v5792)
   t27 = (v5833 - v5865)
   t28 = (v5841 - v5865)
   t29 = (v5857 + v5865)
   t30 = (v5967 + v5965)
   t31 = (v5969 - v6042)
   t32 = (v6217 + v6219)
   t33 = (v6024 - v6249)
   t34 = (v6221 - v6249)
   t35 = (v6249 + v6076)
   t36 = (v6326 - v3431)
   t37 = (v6384 - v6378)
   t38 = (v6408 + v3363)
   t39 = (v6328 - v6400)
   t40 = (v6410 + v6400)
   t41 = (v6481 + v6483)
   t42 = (v5698 - v6493)
   t43 = (v6485 - v6493)
   t44 = (v6493 + v5792)
   t45 = (v6913 * v6911)
   t46 = (v6919 >> 0x20)
   t47 = (v6928 >> 0x3c)
   t48 = (v6921 >> (zext<64>(extract<7:0>(v6930)) & 0x3f))
   t49 = (v6937 ^ v6915)
   t50 = (v6944 * v6911)
   t51 = (v6951 ^ v6909)
   t52 = (v6962 * v6955)
   t53 = (v6968 ^ v6964)
   t54 = (v6955 * v6985)
   t55 = (v6991 ^ v6987)
   t56 = extract<63:0>(bvudiv(0x0, zext<?>(v6799)))
   t57 = extract<63:0>(bvurem(0x0, zext<?>(v6799)))
   t58 = extract<63:56>(v2059)
   t59 = extract<55:48>(v2059)
   t60 = extract<47:40>(v2059)
   t61 = extract<39:32>(v2059)
   t62 = extract<31:24>(v2059)
   t63 = extract<23:16>(v2059)
   t64 = extract<15:8>(v2059)
   t65 = extract<63:56>(v2050)
   t66 = extract<55:48>(v2050)
   t67 = extract<47:40>(v2050)
   t68 = extract<39:32>(v2050)
   t69 = extract<31:24>(v2050)
   t70 = extract<23:16>(v2050)
   t71 = extract<15:8>(v2050)
   t72 = extract<63:56>(v2056)
   t73 = extract<55:48>(v2056)
   t74 = extract<47:40>(v2056)
   t75 = extract<39:32>(v2056)
   t76 = extract<31:24>(v2056)
   t77 = extract<23:16>(v2056)
   t78 = extract<15:8>(v2056)
   t79 = extract<63:56>(v2048)
   t80 = extract<55:48>(v2048)
   t81 = extract<47:40>(v2048)
   t82 = extract<39:32>(v2048)
   t83 = extract<31:24>(v2048)
   t84 = extract<23:16>(v2048)
   t85 = extract<15:8>(v2048)
   t86 = extract<63:56>(v2049)
   t87 = extract<55:48>(v2049)
   t88 = extract<47:40>(v2049)
   t89 = extract<39:32>(v2049)
   t90 = extract<31:24>(v2049)
   t91 = extract<23:16>(v2049)
   t92 = extract<15:8>(v2049)
   t93 = extract<63:56>(v2055)
   t94 = extract<55:48>(v2055)
   t95 = extract<47:40>(v2055)
   t96 = extract<39:32>(v2055)
   t97 = extract<31:24>(v2055)
   t98 = extract<23:16>(v2055)
   t99 = extract<15:8>(v2055)
  t100 = extract<63:56>(v2054)
  t101 = extract<55:48>(v2054)
  t102 = extract<47:40>(v2054)
  t103 = extract<39:32>(v2054)
  t104 = extract<31:24>(v2054)
  t105 = extract<23:16>(v2054)
  t106 = extract<15:8>(v2054)
  t107 = extract<63:56>(v2051)
  t108 = extract<55:48>(v2051)
  t109 = extract<47:40>(v2051)
  t110 = extract<39:32>(v2051)
  t111 = extract<31:24>(v2051)
  t112 = extract<23:16>(v2051)
  t113 = extract<15:8>(v2051)
  t114 = extract<63:56>(v2247)
  t115 = extract<55:48>(v2247)
  t116 = extract<47:40>(v2247)
  t117 = extract<39:32>(v2247)
  t118 = extract<31:24>(v2247)
  t119 = extract<23:16>(v2247)
  t120 = extract<15:8>(v2247)
  t121 = extract<63:56>(v2058)
  t122 = extract<55:48>(v2058)
  t123 = extract<47:40>(v2058)
  t124 = extract<39:32>(v2058)
  t125 = extract<31:24>(v2058)
  t126 = extract<23:16>(v2058)
  t127 = extract<15:8>(v2058)
  t128 = extract<63:56>(v2053)
  t129 = extract<55:48>(v2053)
  t130 = extract<47:40>(v2053)
  t131 = extract<39:32>(v2053)
  t132 = extract<31:24>(v2053)
  t133 = extract<23:16>(v2053)
  t134 = extract<15:8>(v2053)
  t135 = extract<63:56>(v2057)
  t136 = extract<55:48>(v2057)
  t137 = extract<47:40>(v2057)
  t138 = extract<39:32>(v2057)
  t139 = extract<31:24>(v2057)
  t140 = extract<23:16>(v2057)
  t141 = extract<15:8>(v2057)
  t142 = extract<63:56>(v3331)
  t143 = extract<55:48>(v3331)
  t144 = extract<47:40>(v3331)
  t145 = extract<39:32>(v3331)
  t146 = extract<31:24>(v3331)
  t147 = extract<23:16>(v3331)
  t148 = extract<15:8>(v3331)
  t149 = extract<63:56>(v3363)
  t150 = extract<55:48>(v3363)
  t151 = extract<47:40>(v3363)
  t152 = extract<39:32>(v3363)
  t153 = extract<31:24>(v3363)
  t154 = extract<23:16>(v3363)
  t155 = extract<15:8>(v3363)
  t156 = extract<63:56>(v3416)
  t157 = extract<55:48>(v3416)
  t158 = extract<47:40>(v3416)
  t159 = extract<39:32>(v3416)
  t160 = extract<31:24>(v3416)
  t161 = extract<23:16>(v3416)
  t162 = extract<15:8>(v3416)
  t163 = extract<63:56>(v3431)
  t164 = extract<55:48>(v3431)
  t165 = extract<47:40>(v3431)
  t166 = extract<39:32>(v3431)
  t167 = extract<31:24>(v3431)
  t168 = extract<23:16>(v3431)
  t169 = extract<15:8>(v3431)
  t170 = extract<63:56>(v3452)
  t171 = extract<55:48>(v3452)
  t172 = extract<47:40>(v3452)
  t173 = extract<39:32>(v3452)
  t174 = extract<31:24>(v3452)
  t175 = extract<23:16>(v3452)
  t176 = extract<15:8>(v3452)
  t177 = extract<63:56>(v3545)
  t178 = extract<55:48>(v3545)
  t179 = extract<47:40>(v3545)
  t180 = extract<39:32>(v3545)
  t181 = extract<31:24>(v3545)
  t182 = extract<23:16>(v3545)
  t183 = extract<15:8>(v3545)
  t184 = extract<63:56>(v3564)
  t185 = extract<55:48>(v3564)
  t186 = extract<47:40>(v3564)
  t187 = extract<39:32>(v3564)
  t188 = extract<31:24>(v3564)
  t189 = extract<23:16>(v3564)
  t190 = extract<15:8>(v3564)
  t191 = extract<63:56>(v3585)
  t192 = extract<55:48>(v3585)
  t193 = extract<47:40>(v3585)
  t194 = extract<39:32>(v3585)
  t195 = extract<31:24>(v3585)
  t196 = extract<23:16>(v3585)
  t197 = extract<15:8>(v3585)
  t198 = extract<63:56>(v3604)
  t199 = extract<55:48>(v3604)
  t200 = extract<47:40>(v3604)
  t201 = extract<39:32>(v3604)
  t202 = extract<31:24>(v3604)
  t203 = extract<23:16>(v3604)
  t204 = extract<15:8>(v3604)
  t205 = extract<63:56>(v3636)
  t206 = extract<55:48>(v3636)
  t207 = extract<47:40>(v3636)
  t208 = extract<39:32>(v3636)
  t209 = extract<31:24>(v3636)
  t210 = extract<23:16>(v3636)
  t211 = extract<15:8>(v3636)
  t212 = extract<63:56>(v3649)
  t213 = extract<55:48>(v3649)
  t214 = extract<47:40>(v3649)
  t215 = extract<39:32>(v3649)
  t216 = extract<31:24>(v3649)
  t217 = extract<23:16>(v3649)
  t218 = extract<15:8>(v3649)
  t219 = extract<63:56>(v3662)
  t220 = extract<55:48>(v3662)
  t221 = extract<47:40>(v3662)
  t222 = extract<39:32>(v3662)
  t223 = extract<31:24>(v3662)
  t224 = extract<23:16>(v3662)
  t225 = extract<15:8>(v3662)
  t226 = extract<63:56>(v4101)
  t227 = extract<55:48>(v4101)
  t228 = extract<47:40>(v4101)
  t229 = extract<39:32>(v4101)
  t230 = extract<31:24>(v4101)
  t231 = extract<23:16>(v4101)
  t232 = extract<15:8>(v4101)
  t233 = extract<63:56>(v4120)
  t234 = extract<55:48>(v4120)
  t235 = extract<47:40>(v4120)
  t236 = extract<39:32>(v4120)
  t237 = extract<31:24>(v4120)
  t238 = extract<23:16>(v4120)
  t239 = extract<15:8>(v4120)
  t240 = extract<63:56>(v5645)
  t241 = extract<55:48>(v5645)
  t242 = extract<47:40>(v5645)
  t243 = extract<39:32>(v5645)
  t244 = extract<31:24>(v5645)
  t245 = extract<23:16>(v5645)
  t246 = extract<15:8>(v5645)
  t247 = extract<63:56>(v5919)
  t248 = extract<55:48>(v5919)
  t249 = extract<47:40>(v5919)
  t250 = extract<39:32>(v5919)
  t251 = extract<31:24>(v5919)
  t252 = extract<23:16>(v5919)
  t253 = extract<15:8>(v5919)
  t254 = extract<63:56>(v6305)
  t255 = extract<55:48>(v6305)
  t256 = extract<47:40>(v6305)
  t257 = extract<39:32>(v6305)
  t258 = extract<31:24>(v6305)
  t259 = extract<23:16>(v6305)
  t260 = extract<15:8>(v6305)
  t261 = extract<63:56>(v6460)
  t262 = extract<55:48>(v6460)
  t263 = extract<47:40>(v6460)
  t264 = extract<39:32>(v6460)
  t265 = extract<31:24>(v6460)
  t266 = extract<23:16>(v6460)
  t267 = extract<15:8>(v6460)
  t268 = extract<63:56>(v6547)
  t269 = extract<55:48>(v6547)
  t270 = extract<47:40>(v6547)
  t271 = extract<39:32>(v6547)
  t272 = extract<31:24>(v6547)
  t273 = extract<23:16>(v6547)
  t274 = extract<15:8>(v6547)
  t275 = extract<63:56>(v6835)
  t276 = extract<55:48>(v6835)
  t277 = extract<47:40>(v6835)
  t278 = extract<39:32>(v6835)
  t279 = extract<31:24>(v6835)
  t280 = extract<23:16>(v6835)
  t281 = extract<15:8>(v6835)
  t282 = extract<63:56>(v6793)
  t283 = extract<55:48>(v6793)
  t284 = extract<47:40>(v6793)
  t285 = extract<39:32>(v6793)
  t286 = extract<31:24>(v6793)
  t287 = extract<23:16>(v6793)
  t288 = extract<15:8>(v6793)
  t289 = extract<63:56>(v6827)
  t290 = extract<55:48>(v6827)
  t291 = extract<47:40>(v6827)
  t292 = extract<39:32>(v6827)
  t293 = extract<31:24>(v6827)
  t294 = extract<23:16>(v6827)
  t295 = extract<15:8>(v6827)
  t296 = (v6821 & v6970)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809a8e4e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18168b6ab: mov rbp, rsp
    rbp = v2770;

    // 0x18168b6b5: mov rdx, r12
    rdx = v2673;

    // 0x18168b6b8: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x18168b6bd: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x18168b6c5: mov r14, qword ptr [rdx + 0x198]
    r14 = v2731;

    // 0x18168b6ec: mov rdi, rsi
    rdi = v2826;

    // 0x18168b70c: imul rax, rdi
    rax = v2849;

    // 0x18168b747: imul rcx, rsi
    rcx = v2918;

    // 0x18168b79d: mov r10, r12
    r10 = v2796;

    // 0x18168b7a0: xor r10, r8
    r10 = v3026;

    // 0x18168b7a7: mov rcx, r10
    rcx = v3037;

    // 0x18168b7ae: mov r11, r10
    r11 = v3037;

    // 0x18168b7b8: add rax, r9
    rax = v3018;

    // 0x18168b7cc: mov r9, r12
    r9 = v2796;

    // 0x18168b7cf: xor r9, r8
    r9 = v3085;

    // 0x18168b7d6: mov rcx, r9
    rcx = v3096;

    // 0x18168b7dd: mov r10, r9
    r10 = v3096;

    // 0x18168b808: mov r10, r12
    r10 = v2796;

    // 0x18168b80b: xor r10, r9
    r10 = v3152;

    // 0x18168b812: mov rcx, r10
    rcx = v3163;

    // 0x18168b819: mov rbx, r10
    rbx = v3163;

    // 0x18168b84c: mov r9, r12
    r9 = v2796;

    // 0x18168b84f: xor r9, r8
    r9 = v3235;

    // 0x18168b856: mov rcx, r9
    rcx = v3246;

    // 0x18168b85d: mov r10, r9
    r10 = v3246;

    // 0x18168b864: shr r10, cl
    r10 = v3261;

    // 0x18168b87e: mov rcx, qword ptr [rdx + 8]
    rcx = v2059;

    // 0x18168b882: mov r8, qword ptr [rdx + 0xc8]
    r8 = v2051;

    // 0x18168b896: mov r10, r9
    r10 = v3311;

    // 0x18168b89d: sub r8, rcx
    r8 = t1;

    // 0x18168b8b8: lea r9, [rcx + r10]
    r9 = v3303;

    // 0x18168b8c3: sub r8, r9
    r8 = t2;

    // 0x18168b8d0: add r9, r8
    r9 = t3;

    // 0x18168b8d6: mov rsi, rdi
    rsi = v2828;

    // 0x18168b8e0: imul r9, r8
    r9 = v3386;

    // 0x18168b8eb: add r10, r9
    r10 = v3416;

    // 0x18168b8f5: mov r8, r10
    r8 = v3431;

    // 0x18168b8f8: neg r8
    r8 = t4;

    // 0x18168b902: sub r8, rcx
    r8 = t5;

    // 0x18168b919: mov rdi, rdx
    rdi = v2792;

    // 0x18168b920: mov rbx, qword ptr [rdx + 0xc0]
    rbx = v2398;

    // 0x18168b92e: mov rcx, rbx
    rcx = v3525;

    // 0x18168b934: mov rdx, qword ptr [rdx + 0x78]
    rdx = v2048;

    // 0x18168b938: add rdx, rcx
    rdx = t6;

    // 0x18168b942: add r8, qword ptr [rdi + 0xf8]
    r8 = t7;

    // 0x18168b950: mov rdx, qword ptr [rdi + 0x138]
    rdx = v2053;

    // 0x18168b957: add rdx, rcx
    rdx = t8;

    // 0x18168b95e: add rcx, qword ptr [rdi + 0xf0]
    rcx = t9;

    // 0x18168b96c: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x18168b973: mov rcx, qword ptr [rdi + 0x38]
    rcx = v2050;

    // 0x18168b97e: mov rcx, qword ptr [rdi + 0xb8]
    rcx = v2054;

    // 0x18168b98c: mov rcx, qword ptr [rdi + 0x120]
    rcx = v2058;

    // 0x18168b99a: mov rdx, qword ptr [rdi + 0x80]
    rdx = v2049;

    // 0x18168b9a1: mov r13, qword ptr [rdi + 0xa0]
    r13 = v2055;

    // 0x18168b9ba: mov rcx, r15
    rcx = v2794;

    // 0x18168b9ed: imul r8, rsi
    r8 = v3723;

    // 0x18168ba01: imul rcx, qword ptr [rbp - 8]
    rcx = v3762;

    // 0x18168ba26: mov r8, r12
    r8 = v2796;

    // 0x18168ba29: xor r8, rax
    r8 = v3806;

    // 0x18168ba30: mov rcx, r8
    rcx = v3817;

    // 0x18168ba37: mov r9, r8
    r9 = v3817;

    // 0x18168ba4b: mov r15, r9
    r15 = v3857;

    // 0x18168ba5f: mov r9, rdi
    r9 = v3804;

    // 0x18168ba62: xor r9, r8
    r9 = v3877;

    // 0x18168ba69: mov rcx, r9
    rcx = v3888;

    // 0x18168ba70: mov rax, r9
    rax = v3888;

    // 0x18168ba87: mov r11, rdi
    r11 = v3804;

    // 0x18168ba8a: xor r11, r10
    r11 = v3924;

    // 0x18168ba91: mov rcx, r11
    rcx = v3935;

    // 0x18168ba98: mov r9, r11
    r9 = v3935;

    // 0x18168baba: mov r10, rdi
    r10 = v3804;

    // 0x18168babd: xor r10, r8
    r10 = v3986;

    // 0x18168bac4: mov rcx, r10
    rcx = v3997;

    // 0x18168bacb: mov r11, r10
    r11 = v3997;

    // 0x18168bb17: add rdx, rbx
    rdx = t10;

    // 0x18168bb21: add r13, rbx
    r13 = t11;

    // 0x18168bb47: sub r9, r8
    r9 = v4153;

    // 0x18168bb4a: imul r9, qword ptr [rbp - 0x38]
    r9 = v4155;

    // 0x18168bb5f: mov r11, rdi
    r11 = v3804;

    // 0x18168bb62: xor r11, r10
    r11 = v4176;

    // 0x18168bb69: mov rcx, r11
    rcx = v4187;

    // 0x18168bb70: mov r15, r11
    r15 = v4187;

    // 0x18168bba2: mov r11, rdx
    r11 = v4257;

    // 0x18168bbb3: mov r10, rdi
    r10 = v3804;

    // 0x18168bbb6: xor r10, rdx
    r10 = v4277;

    // 0x18168bbbd: mov rcx, r10
    rcx = v4288;

    // 0x18168bbc4: mov rsi, r10
    rsi = v4288;

    // 0x18168bbdf: add r9, r8
    r9 = v4163;

    // 0x18168bbe2: mov rcx, rsi
    rcx = v4328;

    // 0x18168bbff: mov r10, rdi
    r10 = v3804;

    // 0x18168bc02: xor r10, rdx
    r10 = v4374;

    // 0x18168bc09: mov rcx, r10
    rcx = v4385;

    // 0x18168bc10: mov r8, r10
    r8 = v4385;

    // 0x18168bc1e: add rax, r9
    rax = v4346;

    // 0x18168bc32: mov r10, rdi
    r10 = v3804;

    // 0x18168bc35: xor r10, r9
    r10 = v4437;

    // 0x18168bc3c: mov rcx, r10
    rcx = v4448;

    // 0x18168bc43: mov rdx, r10
    rdx = v4448;

    // 0x18168bc4a: shr rdx, cl
    rdx = v4463;

    // 0x18168bc61: mov r10, rdi
    r10 = v3804;

    // 0x18168bc64: xor r10, r9
    r10 = v4495;

    // 0x18168bc6b: mov rcx, r10
    rcx = v4506;

    // 0x18168bc72: mov r11, r10
    r11 = v4506;

    // 0x18168bca0: mov r10, qword ptr [rbp - 8]
    r10 = v2878;

    // 0x18168bcc5: imul rdx, rsi
    rdx = v4595;

    // 0x18168bce3: mov r9, rdi
    r9 = v3804;

    // 0x18168bce6: xor r9, rsi
    r9 = v4636;

    // 0x18168bced: mov rcx, r9
    rcx = v4658;

    // 0x18168bcf4: mov r10, r9
    r10 = v4658;

    // 0x18168bd23: mov r13, rsi
    r13 = v4721;

    // 0x18168bd37: xor rdi, rsi
    rdi = v4741;

    // 0x18168bd3e: mov rcx, rdi
    rcx = v4750;

    // 0x18168bd45: mov r10, rdi
    r10 = v4750;

    // 0x18168bd76: mov r9, r12
    r9 = v2796;

    // 0x18168bd79: xor r9, r10
    r9 = v4823;

    // 0x18168bd80: mov rcx, r9
    rcx = v4834;

    // 0x18168bd87: mov rsi, r9
    rsi = v4834;

    // 0x18168bd9e: mov rbx, r12
    rbx = v2796;

    // 0x18168bda1: xor rbx, r11
    rbx = v4870;

    // 0x18168bda8: mov rcx, rbx
    rcx = v4881;

    // 0x18168bdaf: mov r9, rbx
    r9 = v4881;

    // 0x18168bdd1: mov r11, r12
    r11 = v2796;

    // 0x18168bdd4: xor r11, r10
    r11 = v4932;

    // 0x18168bddb: mov rcx, r11
    rcx = v4943;

    // 0x18168bde2: mov rbx, r11
    rbx = v4943;

    // 0x18168be17: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2947;

    // 0x18168be1e: lea rsi, [rdx + r8]
    rsi = v4616;

    // 0x18168be50: mov r15, r12
    r15 = v2796;

    // 0x18168be53: xor r15, r10
    r15 = v5076;

    // 0x18168be5a: mov rcx, r15
    rcx = v5087;

    // 0x18168be61: mov r13, r15
    r13 = v5087;

    // 0x18168be90: mov r10, rdi
    r10 = v5150;

    // 0x18168be9d: xor r12, rbx
    r12 = v5159;

    // 0x18168bea4: mov rcx, r12
    rcx = v5168;

    // 0x18168beab: mov rdi, r12
    rdi = v5168;

    // 0x18168bec6: mov rcx, rdi
    rcx = v5208;

    // 0x18168becf: sub rcx, r8
    rcx = v5236;

    // 0x18168bed2: sub rcx, r11
    rcx = v5244;

    // 0x18168bee6: add rsi, r11
    rsi = v5270;

    // 0x18168befa: mov r12, r10
    r12 = v5157;

    // 0x18168befd: add rcx, rax
    rcx = v5288;

    // 0x18168bf00: mov r15, rcx
    r15 = v5302;

    // 0x18168bf11: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3311;

    // 0x18168bf23: add rax, rbx
    rax = v5331;

    // 0x18168bf26: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3398;

    // 0x18168bf2a: imul rax, rsi
    rax = v5333;

    // 0x18168bf42: mov r10, qword ptr [rbp - 0x20]
    r10 = v4257;

    // 0x18168bf4e: sub rbx, rax
    rbx = v5358;

    // 0x18168bf5e: mov rax, qword ptr [rbp - 0xa0]
    rax = v4603;

    // 0x18168bf65: imul rcx, rax
    rcx = v5403;

    // 0x18168bf70: mov r14, qword ptr [rbp - 0x40]
    r14 = v2792;

    // 0x18168bf81: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4721;

    // 0x18168bf90: or rcx, rax
    rcx = v5411;

    // 0x18168bf93: mov r13, rcx
    r13 = v5465;

    // 0x18168bf9a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3636;

    // 0x18168bfa1: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3662;

    // 0x18168bfa8: sub r8, r11
    r8 = t12;

    // 0x18168bfab: mov rax, rdi
    rax = v5325;

    // 0x18168bfb2: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3649;

    // 0x18168bfb9: sub r9, r11
    r9 = t13;

    // 0x18168bfbc: sub r9, rax
    r9 = v5505;

    // 0x18168bfbf: mov rcx, r9
    rcx = v5513;

    // 0x18168bfc2: imul rcx, rsi
    rcx = v5521;

    // 0x18168bfc6: add rax, rcx
    rax = v5523;

    // 0x18168bfc9: sub r8, rax
    r8 = t14;

    // 0x18168bfcc: mov rdx, r10
    rdx = v5376;

    // 0x18168bfd3: add rcx, rdx
    rcx = v5523;

    // 0x18168bfd6: sub r9, rcx
    r9 = t15;

    // 0x18168bfd9: imul r9, r13
    r9 = v5557;

    // 0x18168bfdd: add r9, rdx
    r9 = v5565;

    // 0x18168bfe0: mov rcx, r11
    rcx = v5487;

    // 0x18168bfe3: add rcx, rax
    rcx = t16;

    // 0x18168bfe6: add rcx, r9
    rcx = t17;

    // 0x18168bfe9: add rax, r9
    rax = t18;

    // 0x18168bfec: sub r8, r9
    r8 = t19;

    // 0x18168bfef: neg rax
    rax = t20;

    // 0x18168bff2: mov r10, qword ptr [rbp - 8]
    r10 = v5043;

    // 0x18168bffa: add rcx, rax
    rcx = v5587;

    // 0x18168bffd: sub r8, rax
    r8 = v5603;

    // 0x18168c004: add r8, rcx
    r8 = v5625;

    // 0x18168c007: mov r9, r14
    r9 = v5436;

    // 0x18168c01f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3481;

    // 0x18168c040: mov r14, qword ptr [rbp - 0x88]
    r14 = v3545;

    // 0x18168c047: add r14, rcx
    r14 = t21;

    // 0x18168c04a: mov rax, rdi
    rax = v5325;

    // 0x18168c051: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3585;

    // 0x18168c055: sub rdx, rax
    rdx = v5724;

    // 0x18168c058: add rdx, rcx
    rdx = t22;

    // 0x18168c05b: mov rcx, rdx
    rcx = v5734;

    // 0x18168c05e: imul rcx, rsi
    rcx = v5742;

    // 0x18168c062: mov r13, r15
    r13 = v5698;

    // 0x18168c065: sub r13, rax
    r13 = v5748;

    // 0x18168c068: add rax, rcx
    rax = v5744;

    // 0x18168c06b: sub rdx, rcx
    rdx = t23;

    // 0x18168c06e: sub r13, rcx
    r13 = t24;

    // 0x18168c086: sub r14, rax
    r14 = t25;

    // 0x18168c089: mov rcx, r14
    rcx = v5811;

    // 0x18168c091: sub rdx, rcx
    rdx = v5766;

    // 0x18168c094: sub r13, rcx
    r13 = v5774;

    // 0x18168c097: sub r14, rcx
    r14 = v5811;

    // 0x18168c09a: add rax, r11
    rax = t26;

    // 0x18168c09d: add rax, rcx
    rax = v5849;

    // 0x18168c0a0: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5825;

    // 0x18168c0a5: sub r13, rdx
    r13 = t27;

    // 0x18168c0a8: sub r14, rdx
    r14 = t28;

    // 0x18168c0ab: add rax, rdx
    rax = t29;

    // 0x18168c0b2: sub r14, r13
    r14 = v5877;

    // 0x18168c0b5: add rax, r13
    rax = v5885;

    // 0x18168c0bc: mov r13, r12
    r13 = v5300;

    // 0x18168c0bf: add rax, r14
    rax = v5905;

    // 0x18168c0c6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4082;

    // 0x18168c0cd: add rcx, qword ptr [rbp - 0xa8]
    rcx = v5938;

    // 0x18168c0d4: mov rax, rsi
    rax = v5341;

    // 0x18168c0d7: mov rdx, rsi
    rdx = v5341;

    // 0x18168c0da: or rdx, rdi
    rdx = v5950;

    // 0x18168c0f5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4101;

    // 0x18168c0fc: add r8, rsi
    r8 = t30;

    // 0x18168c103: sub rcx, rdi
    rcx = v5940;

    // 0x18168c109: mov rsi, rcx
    rsi = v5989;

    // 0x18168c10c: imul rsi, rax
    rsi = v5997;

    // 0x18168c11e: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4064;

    // 0x18168c135: mov rax, r9
    rax = v6024;

    // 0x18168c138: sub rax, rdi
    rax = v6032;

    // 0x18168c13b: add rdi, rsi
    rdi = v5999;

    // 0x18168c155: sub r8, rdi
    r8 = t31;

    // 0x18168c158: mov r12, r8
    r12 = v6084;

    // 0x18168c15b: mov r11, qword ptr [rbp - 0x20]
    r11 = v4257;

    // 0x18168c163: sub rcx, r12
    rcx = v6050;

    // 0x18168c166: sub rax, r12
    rax = v6058;

    // 0x18168c169: sub r8, r12
    r8 = v6084;

    // 0x18168c16f: add rdi, r12
    rdi = v6096;

    // 0x18168c172: mov r10, qword ptr [rbp - 0x10]
    r10 = v5465;

    // 0x18168c17a: sub rax, rcx
    rax = v6108;

    // 0x18168c17d: sub r8, rcx
    r8 = v6116;

    // 0x18168c180: add rdi, rcx
    rdi = v6142;

    // 0x18168c183: mov r12, qword ptr [rbp - 8]
    r12 = v5043;

    // 0x18168c18b: sub r8, rax
    r8 = v6154;

    // 0x18168c18e: add rdi, rax
    rdi = v6172;

    // 0x18168c195: add rdi, r8
    rdi = v6192;

    // 0x18168c198: mov r8, qword ptr [rbp - 0x40]
    r8 = v2792;

    // 0x18168c1a3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4120;

    // 0x18168c1b4: add rcx, rax
    rcx = t32;

    // 0x18168c1b7: or rdx, r11
    rdx = v5952;

    // 0x18168c1ba: mov rdi, r11
    rdi = v6094;

    // 0x18168c1c0: mov r11, r10
    r11 = v6140;

    // 0x18168c1c3: mov rax, rdx
    rax = v6238;

    // 0x18168c1c6: imul rax, rcx
    rax = v6221;

    // 0x18168c1ca: sub r9, rax
    r9 = t33;

    // 0x18168c1cd: sub rcx, rax
    rcx = t34;

    // 0x18168c1d0: add rax, rsi
    rax = t35;

    // 0x18168c1d7: mov r10, r12
    r10 = v6170;

    // 0x18168c1da: sub rcx, r9
    rcx = v6261;

    // 0x18168c1dd: add rax, r9
    rax = v6269;

    // 0x18168c1e0: mov r12, r13
    r12 = v5917;

    // 0x18168c1e7: add rax, rcx
    rax = v6291;

    // 0x18168c1f1: mov r13, r8
    r13 = v6204;

    // 0x18168c1f4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3331;

    // 0x18168c1fb: sub rsi, qword ptr [rbp - 0x108]
    rsi = t36;

    // 0x18168c202: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3857;

    // 0x18168c209: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4328;

    // 0x18168c220: mov rcx, rdi
    rcx = v6236;

    // 0x18168c22b: mov r8, qword ptr [rbp - 0x100]
    r8 = v3564;

    // 0x18168c232: sub r8, rcx
    r8 = v6368;

    // 0x18168c235: imul r8, r11
    r8 = v6370;

    // 0x18168c239: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3452;

    // 0x18168c240: sub rdi, rcx
    rdi = v6382;

    // 0x18168c243: sub rdi, r8
    rdi = t37;

    // 0x18168c246: add r8, rcx
    r8 = v6378;

    // 0x18168c249: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3416;

    // 0x18168c250: add rcx, qword ptr [rbp - 0x130]
    rcx = t38;

    // 0x18168c257: sub rsi, r8
    rsi = t39;

    // 0x18168c25a: add rcx, r8
    rcx = t40;

    // 0x18168c261: sub rsi, rdi
    rsi = v6418;

    // 0x18168c264: add rcx, rdi
    rcx = v6426;

    // 0x18168c26b: mov rdi, r12
    rdi = v6299;

    // 0x18168c26e: add rcx, rsi
    rcx = v6446;

    // 0x18168c271: mov r12, r13
    r12 = v6324;

    // 0x18168c27b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3604;

    // 0x18168c28c: add rcx, rsi
    rcx = t41;

    // 0x18168c28f: imul rdx, rcx
    rdx = v6485;

    // 0x18168c293: sub r15, rdx
    r15 = t42;

    // 0x18168c296: sub rcx, rdx
    rcx = t43;

    // 0x18168c299: add rdx, qword ptr [rbp - 0x18]
    rdx = t44;

    // 0x18168c2a1: sub rcx, r15
    rcx = v6505;

    // 0x18168c2a4: add rdx, r15
    rdx = v6513;

    // 0x18168c2a7: mov rsi, rdi
    rsi = v6458;

    // 0x18168c2ae: add rdx, rcx
    rdx = v6533;

    // 0x18168c2b8: mov rdx, r9
    rdx = v6336;

    // 0x18168c2bb: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5208;

    // 0x18168c2c5: sub rcx, rax
    rcx = v6570;

    // 0x18168c2c8: mov rdi, rcx
    rdi = v6578;

    // 0x18168c2dc: add rdx, rax
    rdx = v6598;

    // 0x18168c2f0: add rax, rcx
    rax = v6616;

    // 0x18168c2fa: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5450;

    // 0x18168c2fe: sub rbx, rdx
    rbx = v5428;

    // 0x18168c312: sub rbx, rax
    rbx = v6649;

    // 0x18168c326: add r14, qword ptr [rbp - 0x138]
    r14 = v2794;

    // 0x18168c331: add r14, qword ptr [rbp - 0x78]
    r14 = v6701;

    // 0x18168c339: add r14, rdx
    r14 = v6717;

    // 0x18168c33c: add r14, rax
    r14 = v6725;

    // 0x18168c33f: add r14, rcx
    r14 = v6733;

    // 0x18168c35a: pop rbp
    rbp = v2057;

    // 0x1803c3947: mov rsp, r12
    rsp = v6468;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5645;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5919;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6196;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6305;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6460;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6547;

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
    r10 = v6809;

    // 0x18014a178: mov rax, rcx
    rax = v6807;

    // 0x18014a185: mov rsi, rcx
    rsi = v6807;

    // 0x18014a188: imul rsi, r11
    rsi = t45;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6915;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t46;

    // 0x18014a193: mov rcx, rsi
    rcx = v6915;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t47;

    // 0x18014a19a: shr rdx, cl
    rdx = t48;

    // 0x18014a19d: xor rdx, rsi
    rdx = t49;

    // 0x18014a1a0: imul rdx, r11
    rdx = t50;

    // 0x18014a1a4: xor rdx, rax
    rdx = t51;

    // 0x18014a1b1: imul rax, rdx
    rax = t52;

    // 0x18014a1bf: xor rcx, rax
    rcx = t53;

    // 0x18014a1d1: imul rdx, rax
    rdx = t54;

    // 0x18014a1df: xor rsi, rdx
    rsi = t55;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6970;

    // 0x18014a1ea: mov rax, r11
    rax = v7000;

    // 0x18014a1f0: div r8
    rax = t56;
    rdx = t57;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t58;
    *(uint8_t*)0x7fff001fee4e = t59;
    *(uint8_t*)0x7fff001fee4d = t60;
    *(uint8_t*)0x7fff001fee4c = t61;
    *(uint8_t*)0x7fff001fee4b = t62;
    *(uint8_t*)0x7fff001fee4a = t63;
    *(uint8_t*)0x7fff001fee49 = t64;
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
    *(uint8_t*)0x7fff001fee7f = t65;
    *(uint8_t*)0x7fff001fee7e = t66;
    *(uint8_t*)0x7fff001fee7d = t67;
    *(uint8_t*)0x7fff001fee7c = t68;
    *(uint8_t*)0x7fff001fee7b = t69;
    *(uint8_t*)0x7fff001fee7a = t70;
    *(uint8_t*)0x7fff001fee79 = t71;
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
    *(uint8_t*)0x7fff001fee27 = t72;
    *(uint8_t*)0x7fff001fee26 = t73;
    *(uint8_t*)0x7fff001fee25 = t74;
    *(uint8_t*)0x7fff001fee24 = t75;
    *(uint8_t*)0x7fff001fee23 = t76;
    *(uint8_t*)0x7fff001fee22 = t77;
    *(uint8_t*)0x7fff001fee21 = t78;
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
    *(uint8_t*)0x7fff001feebf = t79;
    *(uint8_t*)0x7fff001feebe = t80;
    *(uint8_t*)0x7fff001feebd = t81;
    *(uint8_t*)0x7fff001feebc = t82;
    *(uint8_t*)0x7fff001feebb = t83;
    *(uint8_t*)0x7fff001feeba = t84;
    *(uint8_t*)0x7fff001feeb9 = t85;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t86;
    *(uint8_t*)0x7fff001feec6 = t87;
    *(uint8_t*)0x7fff001feec5 = t88;
    *(uint8_t*)0x7fff001feec4 = t89;
    *(uint8_t*)0x7fff001feec3 = t90;
    *(uint8_t*)0x7fff001feec2 = t91;
    *(uint8_t*)0x7fff001feec1 = t92;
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
    *(uint8_t*)0x7fff001feee7 = t93;
    *(uint8_t*)0x7fff001feee6 = t94;
    *(uint8_t*)0x7fff001feee5 = t95;
    *(uint8_t*)0x7fff001feee4 = t96;
    *(uint8_t*)0x7fff001feee3 = t97;
    *(uint8_t*)0x7fff001feee2 = t98;
    *(uint8_t*)0x7fff001feee1 = t99;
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
    *(uint8_t*)0x7fff001feeff = t100;
    *(uint8_t*)0x7fff001feefe = t101;
    *(uint8_t*)0x7fff001feefd = t102;
    *(uint8_t*)0x7fff001feefc = t103;
    *(uint8_t*)0x7fff001feefb = t104;
    *(uint8_t*)0x7fff001feefa = t105;
    *(uint8_t*)0x7fff001feef9 = t106;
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
    *(uint8_t*)0x7fff001fef0f = t107;
    *(uint8_t*)0x7fff001fef0e = t108;
    *(uint8_t*)0x7fff001fef0d = t109;
    *(uint8_t*)0x7fff001fef0c = t110;
    *(uint8_t*)0x7fff001fef0b = t111;
    *(uint8_t*)0x7fff001fef0a = t112;
    *(uint8_t*)0x7fff001fef09 = t113;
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
    *(uint8_t*)0x7fff001fef37 = t114;
    *(uint8_t*)0x7fff001fef36 = t115;
    *(uint8_t*)0x7fff001fef35 = t116;
    *(uint8_t*)0x7fff001fef34 = t117;
    *(uint8_t*)0x7fff001fef33 = t118;
    *(uint8_t*)0x7fff001fef32 = t119;
    *(uint8_t*)0x7fff001fef31 = t120;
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
    *(uint8_t*)0x7fff001fef67 = t121;
    *(uint8_t*)0x7fff001fef66 = t122;
    *(uint8_t*)0x7fff001fef65 = t123;
    *(uint8_t*)0x7fff001fef64 = t124;
    *(uint8_t*)0x7fff001fef63 = t125;
    *(uint8_t*)0x7fff001fef62 = t126;
    *(uint8_t*)0x7fff001fef61 = t127;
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
    *(uint8_t*)0x7fff001fef7f = t128;
    *(uint8_t*)0x7fff001fef7e = t129;
    *(uint8_t*)0x7fff001fef7d = t130;
    *(uint8_t*)0x7fff001fef7c = t131;
    *(uint8_t*)0x7fff001fef7b = t132;
    *(uint8_t*)0x7fff001fef7a = t133;
    *(uint8_t*)0x7fff001fef79 = t134;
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
    *(uint8_t*)0x7fff001fefbf = t135;
    *(uint8_t*)0x7fff001fefbe = t136;
    *(uint8_t*)0x7fff001fefbd = t137;
    *(uint8_t*)0x7fff001fefbc = t138;
    *(uint8_t*)0x7fff001fefbb = t139;
    *(uint8_t*)0x7fff001fefba = t140;
    *(uint8_t*)0x7fff001fefb9 = t141;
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

    // 0x1803fa33c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809a8e5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809a8e70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18168b6aa: push rbp
    *(uint8_t*)0x7fff001fee37 = t135;
    *(uint8_t*)0x7fff001fee36 = t136;
    *(uint8_t*)0x7fff001fee35 = t137;
    *(uint8_t*)0x7fff001fee34 = t138;
    *(uint8_t*)0x7fff001fee33 = t139;
    *(uint8_t*)0x7fff001fee32 = t140;
    *(uint8_t*)0x7fff001fee31 = t141;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18168b6e5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x58adb2deab9ac206;

    // 0x18168b71c: cmp r14, r8
    *(bytes<0>*)<sym> = 0x554c71b6b6bcde20;

    // 0x18168b723: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2878;

    // 0x18168b757: cmp r14, r8
    *(bytes<0>*)<sym> = 0xfcd363253fccf010;

    // 0x18168b75e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2947;

    // 0x18168b789: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v2794;

    // 0x18168b87b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x995b663ac7a7080;

    // 0x18168b899: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3311;

    // 0x18168b8a0: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t142;
    *(uint8_t*)0x7fff001fed0e = t143;
    *(uint8_t*)0x7fff001fed0d = t144;
    *(uint8_t*)0x7fff001fed0c = t145;
    *(uint8_t*)0x7fff001fed0b = t146;
    *(uint8_t*)0x7fff001fed0a = t147;
    *(uint8_t*)0x7fff001fed09 = t148;
    *(uint64_t*)0x7fff001fed08 = v3331;

    // 0x18168b8bc: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t149;
    *(uint8_t*)0x7fff001fed06 = t150;
    *(uint8_t*)0x7fff001fed05 = t151;
    *(uint8_t*)0x7fff001fed04 = t152;
    *(uint8_t*)0x7fff001fed03 = t153;
    *(uint8_t*)0x7fff001fed02 = t154;
    *(uint8_t*)0x7fff001fed01 = t155;
    *(uint64_t*)0x7fff001fed00 = v3363;

    // 0x18168b8dc: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3398;

    // 0x18168b8e4: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t156;
    *(uint8_t*)0x7fff001fed16 = t157;
    *(uint8_t*)0x7fff001fed15 = t158;
    *(uint8_t*)0x7fff001fed14 = t159;
    *(uint8_t*)0x7fff001fed13 = t160;
    *(uint8_t*)0x7fff001fed12 = t161;
    *(uint8_t*)0x7fff001fed11 = t162;
    *(uint64_t*)0x7fff001fed10 = v3416;

    // 0x18168b8ee: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t163;
    *(uint8_t*)0x7fff001fed2e = t164;
    *(uint8_t*)0x7fff001fed2d = t165;
    *(uint8_t*)0x7fff001fed2c = t166;
    *(uint8_t*)0x7fff001fed2b = t167;
    *(uint8_t*)0x7fff001fed2a = t168;
    *(uint8_t*)0x7fff001fed29 = t169;
    *(uint64_t*)0x7fff001fed28 = v3431;

    // 0x18168b8fb: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t170;
    *(uint8_t*)0x7fff001fed1e = t171;
    *(uint8_t*)0x7fff001fed1d = t172;
    *(uint8_t*)0x7fff001fed1c = t173;
    *(uint8_t*)0x7fff001fed1b = t174;
    *(uint8_t*)0x7fff001fed1a = t175;
    *(uint8_t*)0x7fff001fed19 = t176;
    *(uint64_t*)0x7fff001fed18 = v3452;

    // 0x18168b912: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x99;
    *(uint8_t*)0x7fff001fed3e = 0x67;
    *(uint8_t*)0x7fff001fed3d = 0xb0;
    *(uint8_t*)0x7fff001fed3c = 0x44;
    *(uint8_t*)0x7fff001fed3b = 0x3d;
    *(uint8_t*)0x7fff001fed3a = 0x78;
    *(uint8_t*)0x7fff001fed39 = 0x2b;
    *(uint64_t*)0x7fff001fed38 = v3481;

    // 0x18168b91c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x18168b927: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v3512;

    // 0x18168b93b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t177;
    *(uint8_t*)0x7fff001fedae = t178;
    *(uint8_t*)0x7fff001fedad = t179;
    *(uint8_t*)0x7fff001fedac = t180;
    *(uint8_t*)0x7fff001fedab = t181;
    *(uint8_t*)0x7fff001fedaa = t182;
    *(uint8_t*)0x7fff001feda9 = t183;
    *(uint64_t*)0x7fff001feda8 = v3545;

    // 0x18168b949: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t184;
    *(uint8_t*)0x7fff001fed36 = t185;
    *(uint8_t*)0x7fff001fed35 = t186;
    *(uint8_t*)0x7fff001fed34 = t187;
    *(uint8_t*)0x7fff001fed33 = t188;
    *(uint8_t*)0x7fff001fed32 = t189;
    *(uint8_t*)0x7fff001fed31 = t190;
    *(uint64_t*)0x7fff001fed30 = v3564;

    // 0x18168b95a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t191;
    *(uint8_t*)0x7fff001fee1e = t192;
    *(uint8_t*)0x7fff001fee1d = t193;
    *(uint8_t*)0x7fff001fee1c = t194;
    *(uint8_t*)0x7fff001fee1b = t195;
    *(uint8_t*)0x7fff001fee1a = t196;
    *(uint8_t*)0x7fff001fee19 = t197;
    *(uint64_t*)0x7fff001fee18 = v3585;

    // 0x18168b965: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t198;
    *(uint8_t*)0x7fff001fed26 = t199;
    *(uint8_t*)0x7fff001fed25 = t200;
    *(uint8_t*)0x7fff001fed24 = t201;
    *(uint8_t*)0x7fff001fed23 = t202;
    *(uint8_t*)0x7fff001fed22 = t203;
    *(uint8_t*)0x7fff001fed21 = t204;
    *(uint64_t*)0x7fff001fed20 = v3604;

    // 0x18168b96f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x1a;
    *(uint8_t*)0x7fff001fedde = 0xde;
    *(uint8_t*)0x7fff001feddd = 0x3c;
    *(uint8_t*)0x7fff001feddc = 0xb1;
    *(uint8_t*)0x7fff001feddb = 0x20;
    *(uint8_t*)0x7fff001fedda = 0xed;
    *(uint8_t*)0x7fff001fedd9 = 0xdd;
    *(uint64_t*)0x7fff001fedd8 = v3623;

    // 0x18168b977: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t205;
    *(uint8_t*)0x7fff001fed4e = t206;
    *(uint8_t*)0x7fff001fed4d = t207;
    *(uint8_t*)0x7fff001fed4c = t208;
    *(uint8_t*)0x7fff001fed4b = t209;
    *(uint8_t*)0x7fff001fed4a = t210;
    *(uint8_t*)0x7fff001fed49 = t211;
    *(uint64_t*)0x7fff001fed48 = v3636;

    // 0x18168b985: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t212;
    *(uint8_t*)0x7fff001fed46 = t213;
    *(uint8_t*)0x7fff001fed45 = t214;
    *(uint8_t*)0x7fff001fed44 = t215;
    *(uint8_t*)0x7fff001fed43 = t216;
    *(uint8_t*)0x7fff001fed42 = t217;
    *(uint8_t*)0x7fff001fed41 = t218;
    *(uint64_t*)0x7fff001fed40 = v3649;

    // 0x18168b993: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t219;
    *(uint8_t*)0x7fff001fed56 = t220;
    *(uint8_t*)0x7fff001fed55 = t221;
    *(uint8_t*)0x7fff001fed54 = t222;
    *(uint8_t*)0x7fff001fed53 = t223;
    *(uint8_t*)0x7fff001fed52 = t224;
    *(uint8_t*)0x7fff001fed51 = t225;
    *(uint64_t*)0x7fff001fed50 = v3662;

    // 0x18168b9b2: mov qword ptr [rcx + rax], r12
    *(uint8_t*)0x180330d7f = 0x0;
    *(uint8_t*)0x180330d7e = 0x0;
    *(uint8_t*)0x180330d7d = 0x0;
    *(uint8_t*)0x180330d7c = 0x0;
    *(uint8_t*)0x180330d7b = 0x0;
    *(uint8_t*)0x180330d7a = 0x0;
    *(uint8_t*)0x180330d79 = 0x0;
    *(uint64_t*)0x180330d78 = v2796;

    // 0x18168ba4e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x81;
    *(uint8_t*)0x7fff001fed5e = 0xe9;
    *(uint8_t*)0x7fff001fed5d = 0xe1;
    *(uint8_t*)0x7fff001fed5c = 0xa4;
    *(uint8_t*)0x7fff001fed5b = 0x7b;
    *(uint8_t*)0x7fff001fed5a = 0xa3;
    *(uint8_t*)0x7fff001fed59 = 0x47;
    *(uint64_t*)0x7fff001fed58 = v3857;

    // 0x18168bb06: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xe7;
    *(uint8_t*)0x7fff001fed6e = 0x80;
    *(uint8_t*)0x7fff001fed6d = 0xd9;
    *(uint8_t*)0x7fff001fed6c = 0xdc;
    *(uint8_t*)0x7fff001fed6b = 0xe4;
    *(uint8_t*)0x7fff001fed6a = 0xa4;
    *(uint8_t*)0x7fff001fed69 = 0x46;
    *(uint64_t*)0x7fff001fed68 = v4064;

    // 0x18168bb10: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x18;
    *(uint8_t*)0x7fff001fed7e = 0x7e;
    *(uint8_t*)0x7fff001fed7d = 0xa6;
    *(uint8_t*)0x7fff001fed7c = 0x24;
    *(uint8_t*)0x7fff001fed7b = 0x1b;
    *(uint8_t*)0x7fff001fed7a = 0x3b;
    *(uint8_t*)0x7fff001fed79 = 0xc9;
    *(uint64_t*)0x7fff001fed78 = v4082;

    // 0x18168bb1a: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t226;
    *(uint8_t*)0x7fff001fed76 = t227;
    *(uint8_t*)0x7fff001fed75 = t228;
    *(uint8_t*)0x7fff001fed74 = t229;
    *(uint8_t*)0x7fff001fed73 = t230;
    *(uint8_t*)0x7fff001fed72 = t231;
    *(uint8_t*)0x7fff001fed71 = t232;
    *(uint64_t*)0x7fff001fed70 = v4101;

    // 0x18168bb24: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t233;
    *(uint8_t*)0x7fff001fed66 = t234;
    *(uint8_t*)0x7fff001fed65 = t235;
    *(uint8_t*)0x7fff001fed64 = t236;
    *(uint8_t*)0x7fff001fed63 = t237;
    *(uint8_t*)0x7fff001fed62 = t238;
    *(uint8_t*)0x7fff001fed61 = t239;
    *(uint64_t*)0x7fff001fed60 = v4120;

    // 0x18168bb91: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5ef8d3af4128da99;

    // 0x18168bba5: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4257;

    // 0x18168bbd8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xbd;
    *(uint8_t*)0x7fff001fed86 = 0x7b;
    *(uint8_t*)0x7fff001fed85 = 0xb7;
    *(uint8_t*)0x7fff001fed84 = 0xa2;
    *(uint8_t*)0x7fff001fed83 = 0x35;
    *(uint8_t*)0x7fff001fed82 = 0xdc;
    *(uint8_t*)0x7fff001fed81 = 0x95;
    *(uint64_t*)0x7fff001fed80 = v4328;

    // 0x18168bca7: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xc0;
    *(uint8_t*)0x7fff001fee06 = 0x32;
    *(uint8_t*)0x7fff001fee05 = 0x50;
    *(uint8_t*)0x7fff001fee04 = 0x2e;
    *(uint8_t*)0x7fff001fee03 = 0x4;
    *(uint8_t*)0x7fff001fee02 = 0x7d;
    *(uint8_t*)0x7fff001fee01 = 0xbd;
    *(uint64_t*)0x7fff001fee00 = v2798;

    // 0x18168bcbe: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4603;

    // 0x18168bcdc: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3804;

    // 0x18168bd12: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4cba72d62956dc35;

    // 0x18168bd26: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4721;

    // 0x18168be35: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5043;

    // 0x18168be7f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x189922903e9a7475;

    // 0x18168bebf: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x93;
    *(uint8_t*)0x7fff001fed9e = 0x59;
    *(uint8_t*)0x7fff001fed9d = 0x86;
    *(uint8_t*)0x7fff001fed9c = 0xc1;
    *(uint8_t*)0x7fff001fed9b = 0x4a;
    *(uint8_t*)0x7fff001fed9a = 0x9b;
    *(uint8_t*)0x7fff001fed99 = 0x29;
    *(uint64_t*)0x7fff001fed98 = v5208;

    // 0x18168bf03: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x9c;
    *(uint8_t*)0x7fff001fedce = 0x5a;
    *(uint8_t*)0x7fff001fedcd = 0x1a;
    *(uint8_t*)0x7fff001fedcc = 0xfd;
    *(uint8_t*)0x7fff001fedcb = 0xe3;
    *(uint8_t*)0x7fff001fedca = 0x6;
    *(uint8_t*)0x7fff001fedc9 = 0x9f;
    *(uint64_t*)0x7fff001fedc8 = v5302;

    // 0x18168bf2e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x5d;
    *(uint8_t*)0x7fff001fedb6 = 0x78;
    *(uint8_t*)0x7fff001fedb5 = 0x6d;
    *(uint8_t*)0x7fff001fedb4 = 0x82;
    *(uint8_t*)0x7fff001fedb3 = 0x74;
    *(uint8_t*)0x7fff001fedb2 = 0x11;
    *(uint8_t*)0x7fff001fedb1 = 0xbf;
    *(uint64_t*)0x7fff001fedb0 = v5343;

    // 0x18168bf4a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5378;

    // 0x18168bf69: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xe1;
    *(uint8_t*)0x7fff001fedc6 = 0xbc;
    *(uint8_t*)0x7fff001fedc5 = 0xb8;
    *(uint8_t*)0x7fff001fedc4 = 0x28;
    *(uint8_t*)0x7fff001fedc3 = 0x1c;
    *(uint8_t*)0x7fff001fedc2 = 0x95;
    *(uint8_t*)0x7fff001fedc1 = 0x3f;
    *(uint64_t*)0x7fff001fedc0 = v5413;

    // 0x18168bf8c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5450;

    // 0x18168bf96: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5465;

    // 0x18168c00a: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = 0x9c;
    *(uint8_t*)0x7fff001fee46 = 0x5a;
    *(uint8_t*)0x7fff001fee45 = 0x1a;
    *(uint8_t*)0x7fff001fee44 = 0xfd;
    *(uint8_t*)0x7fff001fee43 = 0xe3;
    *(uint8_t*)0x7fff001fee42 = 0x6;
    *(uint8_t*)0x7fff001fee41 = 0x9f;
    *(uint64_t*)0x7fff001fee40 = v5310;

    // 0x18168c00d: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t240;
    *(uint8_t*)0x7fff001fee7e = t241;
    *(uint8_t*)0x7fff001fee7d = t242;
    *(uint8_t*)0x7fff001fee7c = t243;
    *(uint8_t*)0x7fff001fee7b = t244;
    *(uint8_t*)0x7fff001fee7a = t245;
    *(uint8_t*)0x7fff001fee79 = t246;
    *(uint64_t*)0x7fff001fee78 = v5645;

    // 0x18168c082: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x54;
    *(uint8_t*)0x7fff001fee1e = 0xae;
    *(uint8_t*)0x7fff001fee1d = 0x18;
    *(uint8_t*)0x7fff001fee1c = 0x93;
    *(uint8_t*)0x7fff001fee1b = 0x18;
    *(uint8_t*)0x7fff001fee1a = 0x84;
    *(uint8_t*)0x7fff001fee19 = 0x20;
    *(uint64_t*)0x7fff001fee18 = v5792;

    // 0x18168c0c2: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t247;
    *(uint8_t*)0x7fff001feebe = t248;
    *(uint8_t*)0x7fff001feebd = t249;
    *(uint8_t*)0x7fff001feebc = t250;
    *(uint8_t*)0x7fff001feebb = t251;
    *(uint8_t*)0x7fff001feeba = t252;
    *(uint8_t*)0x7fff001feeb9 = t253;
    *(uint64_t*)0x7fff001feeb8 = v5919;

    // 0x18168c19c: mov qword ptr [r8 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6196;

    // 0x18168c1ea: mov qword ptr [r8 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t254;
    *(uint8_t*)0x7fff001feee6 = t255;
    *(uint8_t*)0x7fff001feee5 = t256;
    *(uint8_t*)0x7fff001feee4 = t257;
    *(uint8_t*)0x7fff001feee3 = t258;
    *(uint8_t*)0x7fff001feee2 = t259;
    *(uint8_t*)0x7fff001feee1 = t260;
    *(uint64_t*)0x7fff001feee0 = v6305;

    // 0x18168c274: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t261;
    *(uint8_t*)0x7fff001fef0e = t262;
    *(uint8_t*)0x7fff001fef0d = t263;
    *(uint8_t*)0x7fff001fef0c = t264;
    *(uint8_t*)0x7fff001fef0b = t265;
    *(uint8_t*)0x7fff001fef0a = t266;
    *(uint8_t*)0x7fff001fef09 = t267;
    *(uint64_t*)0x7fff001fef08 = v6460;

    // 0x18168c2b1: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t268;
    *(uint8_t*)0x7fff001fef36 = t269;
    *(uint8_t*)0x7fff001fef35 = t270;
    *(uint8_t*)0x7fff001fef34 = t271;
    *(uint8_t*)0x7fff001fef33 = t272;
    *(uint8_t*)0x7fff001fef32 = t273;
    *(uint8_t*)0x7fff001fef31 = t274;
    *(uint64_t*)0x7fff001fef30 = v6547;

    // 0x18168c2f3: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x23;
    *(uint8_t*)0x7fff001fefde = 0xa8;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0xc6;
    *(uint8_t*)0x7fff001fefdb = 0x3b;
    *(uint8_t*)0x7fff001fefda = 0x55;
    *(uint8_t*)0x7fff001fefd9 = 0xc;
    *(uint64_t*)0x7fff001fefd8 = v6628;

    // 0x1803c394a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x1803c394f;

    // 0x1803c3957: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x1803c395c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t275;
    *(uint8_t*)0x7fff001feff6 = t276;
    *(uint8_t*)0x7fff001feff5 = t277;
    *(uint8_t*)0x7fff001feff4 = t278;
    *(uint8_t*)0x7fff001feff3 = t279;
    *(uint8_t*)0x7fff001feff2 = t280;
    *(uint8_t*)0x7fff001feff1 = t281;
    *(uint64_t*)0x7fff001feff0 = v6835;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t282;
    *(uint8_t*)0x7fff001fefee = t283;
    *(uint8_t*)0x7fff001fefed = t284;
    *(uint8_t*)0x7fff001fefec = t285;
    *(uint8_t*)0x7fff001fefeb = t286;
    *(uint8_t*)0x7fff001fefea = t287;
    *(uint8_t*)0x7fff001fefe9 = t288;
    *(uint64_t*)0x7fff001fefe8 = v6793;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t289;
    *(uint8_t*)0x7fff001fefe6 = t290;
    *(uint8_t*)0x7fff001fefe5 = t291;
    *(uint8_t*)0x7fff001fefe4 = t292;
    *(uint8_t*)0x7fff001fefe3 = t293;
    *(uint8_t*)0x7fff001fefe2 = t294;
    *(uint8_t*)0x7fff001fefe1 = t295;
    *(uint64_t*)0x7fff001fefe0 = v6827;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6821;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t296;
```
