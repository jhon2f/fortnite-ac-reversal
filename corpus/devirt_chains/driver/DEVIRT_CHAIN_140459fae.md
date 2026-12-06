# Devirtualized pseudocode — chain driver_140459fae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140459fae` |
| seed | `0x8c9a974f07ea4de0` |
| insns_emulated | `4000` |
| expected_insns | `1013` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bfc52` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 967 |
| raw mem_writes | 6925 |
| stmts after lifting | 7892 |
| constant-only writes before fold | 7197 |
| constant-only writes after fold  | 7197 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6557 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bfc54
```

## CSE common sub-expressions

```
    t1 = (v2850 - v2805)
    t2 = (v2852 - v2843)
    t3 = (v2930 + v2882)
    t4 = (v2805 - v3111)
    t5 = (v2843 + v3113)
    t6 = (v3248 + v3227)
    t7 = -(v3595)
    t8 = (v3648 + v3629)
    t9 = (v3714 + v3235)
   t10 = (v3740 + v3732)
   t11 = (v3767 >> 0x25)
   t12 = (v3754 + 0x60)
   t13 = (v3776 & v3784)
   t14 = zext<?>(v3801)
   t15 = (v3802 << 0x25)
   t16 = (v3810 | v3786)
   t17 = (v3824 - v3817)
   t18 = (v3817 - v3838)
   t19 = (v4167 - v4155)
   t20 = (v4285 + v4159)
   t21 = (v6162 >> 0x2a)
   t22 = zext<?>(v6173)
   t23 = zext<?>(v6176)
   t24 = zext<?>(v6184)
   t25 = zext<?>(v6193)
   t26 = (v6194 << 0x2a)
   t27 = (v6211 & v6209)
   t28 = (v6213 + v6202)
   t29 = (v6220 + v6236)
   t30 = (v6428 + v6327)
   t31 = (v6459 + v6452)
   t32 = (v6634 * v6636)
   t33 = (v6661 * v6659)
   t34 = (v6663 + v6638)
   t35 = (v6655 * v6632)
   t36 = (v6679 * v6636)
   t37 = (v6636 * v6659)
   t38 = (v6717 >> 0x38)
   t39 = (v6681 + v6719)
   t40 = (v6726 + v6675)
   t41 = (v6685 + v6675)
   t42 = (v6972 * v6715)
   t43 = (v6990 * v6988)
   t44 = (v6992 + v6976)
   t45 = (v7004 * v6974)
   t46 = (v7006 + v6719)
   t47 = (v6984 * v6970)
   t48 = (v6974 * v6988)
   t49 = (v7010 + v7018)
   t50 = (v7022 + v7018)
   t51 = (v7121 * v7123)
   t52 = (v7135 * v7133)
   t53 = (v7139 + v7125)
   t54 = (v7192 * v7123)
   t55 = (v7137 * v7119)
   t56 = (v7194 + v7291)
   t57 = (v7295 + v7255)
   t58 = (v7305 + v7321)
   t59 = (v7336 * v7338)
   t60 = (v7340 + v7303)
   t61 = (v7397 + v2805)
   t62 = (v7399 - v7407)
   t63 = (v7409 - v7417)
   t64 = (v7429 + v7427)
   t65 = extract<63:56>(v2048)
   t66 = extract<55:48>(v2048)
   t67 = extract<47:40>(v2048)
   t68 = extract<39:32>(v2048)
   t69 = extract<31:24>(v2048)
   t70 = extract<23:16>(v2048)
   t71 = extract<15:8>(v2048)
   t72 = extract<63:56>(v2050)
   t73 = extract<55:48>(v2050)
   t74 = extract<47:40>(v2050)
   t75 = extract<39:32>(v2050)
   t76 = extract<31:24>(v2050)
   t77 = extract<23:16>(v2050)
   t78 = extract<15:8>(v2050)
   t79 = extract<63:56>(v2054)
   t80 = extract<55:48>(v2054)
   t81 = extract<47:40>(v2054)
   t82 = extract<39:32>(v2054)
   t83 = extract<31:24>(v2054)
   t84 = extract<23:16>(v2054)
   t85 = extract<15:8>(v2054)
   t86 = extract<63:56>(v2058)
   t87 = extract<55:48>(v2058)
   t88 = extract<47:40>(v2058)
   t89 = extract<39:32>(v2058)
   t90 = extract<31:24>(v2058)
   t91 = extract<23:16>(v2058)
   t92 = extract<15:8>(v2058)
   t93 = extract<63:56>(v2056)
   t94 = extract<55:48>(v2056)
   t95 = extract<47:40>(v2056)
   t96 = extract<39:32>(v2056)
   t97 = extract<31:24>(v2056)
   t98 = extract<23:16>(v2056)
   t99 = extract<15:8>(v2056)
  t100 = extract<63:56>(v2051)
  t101 = extract<55:48>(v2051)
  t102 = extract<47:40>(v2051)
  t103 = extract<39:32>(v2051)
  t104 = extract<31:24>(v2051)
  t105 = extract<23:16>(v2051)
  t106 = extract<15:8>(v2051)
  t107 = extract<63:56>(v2053)
  t108 = extract<55:48>(v2053)
  t109 = extract<47:40>(v2053)
  t110 = extract<39:32>(v2053)
  t111 = extract<31:24>(v2053)
  t112 = extract<23:16>(v2053)
  t113 = extract<15:8>(v2053)
  t114 = extract<63:56>(v2055)
  t115 = extract<55:48>(v2055)
  t116 = extract<47:40>(v2055)
  t117 = extract<39:32>(v2055)
  t118 = extract<31:24>(v2055)
  t119 = extract<23:16>(v2055)
  t120 = extract<15:8>(v2055)
  t121 = extract<63:56>(v2057)
  t122 = extract<55:48>(v2057)
  t123 = extract<47:40>(v2057)
  t124 = extract<39:32>(v2057)
  t125 = extract<31:24>(v2057)
  t126 = extract<23:16>(v2057)
  t127 = extract<15:8>(v2057)
  t128 = extract<63:56>(v2403)
  t129 = extract<55:48>(v2403)
  t130 = extract<47:40>(v2403)
  t131 = extract<39:32>(v2403)
  t132 = extract<31:24>(v2403)
  t133 = extract<23:16>(v2403)
  t134 = extract<15:8>(v2403)
  t135 = extract<63:56>(v2059)
  t136 = extract<55:48>(v2059)
  t137 = extract<47:40>(v2059)
  t138 = extract<39:32>(v2059)
  t139 = extract<31:24>(v2059)
  t140 = extract<23:16>(v2059)
  t141 = extract<15:8>(v2059)
  t142 = extract<63:56>(v2049)
  t143 = extract<55:48>(v2049)
  t144 = extract<47:40>(v2049)
  t145 = extract<39:32>(v2049)
  t146 = extract<31:24>(v2049)
  t147 = extract<23:16>(v2049)
  t148 = extract<15:8>(v2049)
  t149 = extract<63:56>(v2852)
  t150 = extract<55:48>(v2852)
  t151 = extract<47:40>(v2852)
  t152 = extract<39:32>(v2852)
  t153 = extract<31:24>(v2852)
  t154 = extract<23:16>(v2852)
  t155 = extract<15:8>(v2852)
  t156 = extract<63:56>(v2805)
  t157 = extract<55:48>(v2805)
  t158 = extract<47:40>(v2805)
  t159 = extract<39:32>(v2805)
  t160 = extract<31:24>(v2805)
  t161 = extract<23:16>(v2805)
  t162 = extract<15:8>(v2805)
  t163 = extract<63:56>(v3113)
  t164 = extract<55:48>(v3113)
  t165 = extract<47:40>(v3113)
  t166 = extract<39:32>(v3113)
  t167 = extract<31:24>(v3113)
  t168 = extract<23:16>(v3113)
  t169 = extract<15:8>(v3113)
  t170 = extract<63:56>(v3595)
  t171 = extract<55:48>(v3595)
  t172 = extract<47:40>(v3595)
  t173 = extract<39:32>(v3595)
  t174 = extract<31:24>(v3595)
  t175 = extract<23:16>(v3595)
  t176 = extract<15:8>(v3595)
  t177 = extract<63:56>(v3629)
  t178 = extract<55:48>(v3629)
  t179 = extract<47:40>(v3629)
  t180 = extract<39:32>(v3629)
  t181 = extract<31:24>(v3629)
  t182 = extract<23:16>(v3629)
  t183 = extract<15:8>(v3629)
  t184 = extract<63:56>(v3652)
  t185 = extract<55:48>(v3652)
  t186 = extract<47:40>(v3652)
  t187 = extract<39:32>(v3652)
  t188 = extract<31:24>(v3652)
  t189 = extract<23:16>(v3652)
  t190 = extract<15:8>(v3652)
  t191 = extract<63:56>(v3754)
  t192 = extract<55:48>(v3754)
  t193 = extract<47:40>(v3754)
  t194 = extract<39:32>(v3754)
  t195 = extract<31:24>(v3754)
  t196 = extract<23:16>(v3754)
  t197 = extract<15:8>(v3754)
  t198 = (v3786 - 0x60)
  t199 = (extract<31:0>(v3769) + zext<?>(v3795))
  t200 = extract<63:56>(v4073)
  t201 = extract<55:48>(v4073)
  t202 = extract<47:40>(v4073)
  t203 = extract<39:32>(v4073)
  t204 = extract<31:24>(v4073)
  t205 = extract<23:16>(v4073)
  t206 = extract<15:8>(v4073)
  t207 = extract<63:56>(v4101)
  t208 = extract<55:48>(v4101)
  t209 = extract<47:40>(v4101)
  t210 = extract<39:32>(v4101)
  t211 = extract<31:24>(v4101)
  t212 = extract<23:16>(v4101)
  t213 = extract<15:8>(v4101)
  t214 = extract<31:0>(v6164)
  t215 = (v6173 | 0x3ff)
  t216 = (extract<31:0>(v6164) - v6176)
  t217 = (v6184 + 0x3ff)
  t218 = extract<63:56>(v6571)
  t219 = extract<55:48>(v6571)
  t220 = extract<47:40>(v6571)
  t221 = extract<39:32>(v6571)
  t222 = extract<31:24>(v6571)
  t223 = extract<23:16>(v6571)
  t224 = extract<15:8>(v6571)
  t225 = extract<63:56>(v6949)
  t226 = extract<55:48>(v6949)
  t227 = extract<47:40>(v6949)
  t228 = extract<39:32>(v6949)
  t229 = extract<31:24>(v6949)
  t230 = extract<23:16>(v6949)
  t231 = extract<15:8>(v6949)
  t232 = extract<63:56>(v7066)
  t233 = extract<55:48>(v7066)
  t234 = extract<47:40>(v7066)
  t235 = extract<39:32>(v7066)
  t236 = extract<31:24>(v7066)
  t237 = extract<23:16>(v7066)
  t238 = extract<15:8>(v7066)
  t239 = extract<63:56>(v7378)
  t240 = extract<55:48>(v7378)
  t241 = extract<47:40>(v7378)
  t242 = extract<39:32>(v7378)
  t243 = extract<31:24>(v7378)
  t244 = extract<23:16>(v7378)
  t245 = extract<15:8>(v7378)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141405c6f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14267ca13: mov rbp, rsp
    rbp = v2783;

    // 0x14267ca1d: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x14267ca25: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x14267ca43: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x14267ca5c: sub rdx, r10
    rdx = t1;

    // 0x14267ca6a: sub rdx, rax
    rdx = t2;

    // 0x14267ca77: mov r8, r9
    r8 = v2839;

    // 0x14267ca81: mov rcx, r8
    rcx = v2901;

    // 0x14267ca88: mov rbx, r8
    rbx = v2901;

    // 0x14267ca9c: add rdi, rdx
    rdi = t3;

    // 0x14267cab0: mov r8, r9
    r8 = v2839;

    // 0x14267caba: mov rcx, r8
    rcx = v2962;

    // 0x14267cac1: mov rdx, r8
    rdx = v2962;

    // 0x14267cad5: mov r14, rbx
    r14 = v2947;

    // 0x14267cae2: mov rbx, r9
    rbx = v2839;

    // 0x14267cae9: mov r8, r9
    r8 = v2839;

    // 0x14267caf3: mov rcx, r8
    rcx = v3035;

    // 0x14267cafa: mov r9, r8
    r9 = v3035;

    // 0x14267cb33: sub r10, rdx
    r10 = t4;

    // 0x14267cb48: mov r8, rbx
    r8 = v3013;

    // 0x14267cb52: mov rcx, r8
    rcx = v3148;

    // 0x14267cb59: mov r9, r8
    r9 = v3148;

    // 0x14267cb88: add rax, r10
    rax = t5;

    // 0x14267cb8b: mov r14, r10
    r14 = v3113;

    // 0x14267cb9c: add rsi, rax
    rsi = t6;

    // 0x14267cba3: add rsi, rdi
    rsi = v3250;

    // 0x14267cba6: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x14267cbb8: mov rdi, r15
    rdi = v3270;

    // 0x14267cbbb: xor rdi, rdx
    rdi = v3272;

    // 0x14267cbc2: mov rcx, rdi
    rcx = v3283;

    // 0x14267cbc9: mov r13, rdi
    r13 = v3283;

    // 0x14267cbdd: mov r9, r15
    r9 = v3270;

    // 0x14267cbe0: xor r9, r8
    r9 = v3312;

    // 0x14267cbe7: mov rcx, r9
    rcx = v3323;

    // 0x14267cbee: mov rax, r9
    rax = v3323;

    // 0x14267cc10: mov r8, r15
    r8 = v3270;

    // 0x14267cc13: xor r8, rdx
    r8 = v3374;

    // 0x14267cc1a: mov rcx, r8
    rcx = v3385;

    // 0x14267cc21: mov rdi, r8
    rdi = v3385;

    // 0x14267cc35: mov r10, r15
    r10 = v3270;

    // 0x14267cc38: xor r10, r9
    r10 = v3414;

    // 0x14267cc3f: mov rcx, r10
    rcx = v3425;

    // 0x14267cc46: mov rbx, r10
    rbx = v3425;

    // 0x14267ccb9: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14267ccde: sub rcx, rax
    rcx = t7;

    // 0x14267cce8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14267cced: mov rbx, r12
    rbx = v2673;

    // 0x14267ccf0: add rax, rcx
    rax = t8;

    // 0x14267cd28: add rax, r14
    rax = t9;

    // 0x14267cd35: add r14, rax
    r14 = t10;

    // 0x14267cd3c: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14267cd4b: mov r8, rax
    r8 = v3754;

    // 0x14267cd4e: shr r8, 0x25
    r8 = t11;

    // 0x14267cd52: add rax, 0x60
    rax = t12;

    // 0x14267cd60: and rax, rcx
    rax = t13;

    // 0x14267cd67: adc r8d, 0
    r8 = t14;

    // 0x14267cd6b: shl r8, 0x25
    r8 = t15;

    // 0x14267cd6f: or r8, rax
    r8 = t16;

    // 0x14267cd76: sub rax, r8
    rax = t17;

    // 0x14267cd85: sub r8, rdi
    r8 = t18;

    // 0x14267cd88: sub r8, r14
    r8 = v3840;

    // 0x14267cd95: mov r9, r15
    r9 = v3270;

    // 0x14267cd98: xor r9, rdx
    r9 = v3856;

    // 0x14267cd9f: mov rcx, r9
    rcx = v3867;

    // 0x14267cda6: mov r12, r9
    r12 = v3867;

    // 0x14267cdb0: add r8, rax
    r8 = v3848;

    // 0x14267cdc4: mov rdx, r15
    rdx = v3270;

    // 0x14267cdc7: xor rdx, rax
    rdx = v3915;

    // 0x14267cdce: mov rcx, rdx
    rcx = v3926;

    // 0x14267cdd5: mov r9, rdx
    r9 = v3926;

    // 0x14267ce00: mov rdx, r15
    rdx = v3270;

    // 0x14267ce03: xor rdx, rax
    rdx = v3982;

    // 0x14267ce0a: mov rcx, rdx
    rcx = v3993;

    // 0x14267ce11: mov r9, rdx
    r9 = v3993;

    // 0x14267ce39: mov rdx, qword ptr [rbx]
    rdx = v2710;

    // 0x14267ce43: mov rdx, qword ptr [rbx + 0x30]
    rdx = v2050;

    // 0x14267ce4e: mov r13, qword ptr [rbx + 0xa8]
    r13 = v2315;

    // 0x14267ce55: mov rdx, qword ptr [rbx + 0xc0]
    rdx = v2390;

    // 0x14267ce63: mov rdx, qword ptr [rbx + 0x170]
    rdx = v2049;

    // 0x14267ce71: mov r9, rdi
    r9 = v3838;

    // 0x14267ce7c: mov rax, qword ptr [rbp - 0x10]
    rax = v2826;

    // 0x14267ce84: sub rsi, r15
    rsi = v4116;

    // 0x14267ce8b: add rsi, r15
    rsi = v3270;

    // 0x14267ce92: mov r11, rax
    r11 = v4155;

    // 0x14267ce98: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2805;

    // 0x14267ce9f: sub rdi, rax
    rdi = t19;

    // 0x14267cea4: or rcx, r10
    rcx = v3975;

    // 0x14267cea7: lea r10, [r14 + r9]
    r10 = v4114;

    // 0x14267ceb8: mov rdx, r15
    rdx = v3270;

    // 0x14267cebb: xor rdx, r14
    rdx = v4195;

    // 0x14267cec2: mov rcx, rdx
    rcx = v4206;

    // 0x14267cec9: mov rax, rdx
    rax = v4206;

    // 0x14267cef8: imul rdi, rax
    rdi = v4169;

    // 0x14267cefc: mov rbx, rax
    rbx = v4278;

    // 0x14267cf03: add rdi, r11
    rdi = t20;

    // 0x14267cf06: mov r14, qword ptr [rbp - 0x50]
    r14 = v3699;

    // 0x14267cf0e: add r9, rdi
    r9 = v4114;

    // 0x14267cf11: mov r11, r9
    r11 = v4316;

    // 0x14267cf14: mov r9, qword ptr [rbp - 0x20]
    r9 = v3113;

    // 0x14267cf18: sub r9, rdi
    r9 = v4326;

    // 0x14267cf1b: mov r10, qword ptr [rbp - 0x18]
    r10 = v3209;

    // 0x14267cf1f: mov rax, qword ptr [rbp - 0x30]
    rax = v2852;

    // 0x14267cf27: add r9, rax
    r9 = v4328;

    // 0x14267cf34: mov r8, qword ptr [rbp - 0x80]
    r8 = v2807;

    // 0x14267cf3b: mov rcx, r13
    rcx = v4086;

    // 0x14267cf62: mov rcx, rsi
    rcx = v4365;

    // 0x14267cf68: mov rdx, rcx
    rdx = v4404;

    // 0x14267cf6b: mov rsi, rcx
    rsi = v4404;

    // 0x14267cf7e: imul rax, rbx
    rax = v4385;

    // 0x14267cfb0: add rsi, rdx
    rsi = v4477;

    // 0x14267cfb7: mov rbx, r14
    rbx = v4310;

    // 0x14267cfbd: sub rax, rcx
    rax = v4493;

    // 0x14267cfc6: add rdi, rcx
    rdi = v4517;

    // 0x14267cfc9: mov r14, qword ptr [rbp - 0x10]
    r14 = v2826;

    // 0x14267cfd1: add rdi, rsi
    rdi = v4525;

    // 0x14267cfdb: mov rcx, r15
    rcx = v3270;

    // 0x14267cfec: mov rax, rcx
    rax = v4560;

    // 0x14267cff2: mov rsi, rax
    rsi = v4571;

    // 0x14267d018: add rax, rsi
    rax = v4576;

    // 0x14267d02a: add r10, r10
    r10 = v4628;

    // 0x14267d037: lea rcx, [rax + rsi]
    rcx = v4643;

    // 0x14267d03b: mov rdi, rcx
    rdi = v4645;

    // 0x14267d03e: sub rcx, r10
    rcx = v4645;

    // 0x14267d041: mov r10, rax
    r10 = v4610;

    // 0x14267d072: mov r10, qword ptr [r9 + r11]
    r10 = v4147;

    // 0x14267d09d: mov rax, qword ptr [rbp - 0xa0]
    rax = v4088;

    // 0x14267d0a7: mov rdi, rdx
    rdi = v4759;

    // 0x14267d0c5: sub rdx, rcx
    rdx = v4825;

    // 0x14267d0d5: lea rax, [rdi + rcx]
    rax = v4795;

    // 0x14267d0dd: mov r9, rsi
    r9 = v4857;

    // 0x14267d0f1: mov rsi, r15
    rsi = v3270;

    // 0x14267d0f4: xor rsi, rdx
    rsi = v4863;

    // 0x14267d0fb: mov rcx, rsi
    rcx = v4885;

    // 0x14267d102: mov rdi, rsi
    rdi = v4885;

    // 0x14267d10c: add r9, rax
    r9 = v4855;

    // 0x14267d132: xor r15, rax
    r15 = v4962;

    // 0x14267d139: mov rcx, r15
    rcx = v4971;

    // 0x14267d140: mov rsi, r15
    rsi = v4971;

    // 0x14267d166: mov r15, rbx
    r15 = v4491;

    // 0x14267d16f: mov r14, r8
    r14 = v4354;

    // 0x14267d17c: sub rax, rcx
    rax = v5045;

    // 0x14267d18a: add rax, rcx
    rax = v5028;

    // 0x14267d18d: sub rsi, rax
    rsi = v5011;

    // 0x14267d1a7: mov rdi, r10
    rdi = v4742;

    // 0x14267d1aa: xor rdi, rsi
    rdi = v5098;

    // 0x14267d1b1: mov rcx, rdi
    rcx = v5109;

    // 0x14267d1b8: mov rdx, rdi
    rdx = v5109;

    // 0x14267d1cc: mov r9, r10
    r9 = v4742;

    // 0x14267d1cf: xor r9, r8
    r9 = v5138;

    // 0x14267d1d6: mov rcx, r9
    rcx = v5149;

    // 0x14267d1dd: mov r11, r9
    r11 = v5149;

    // 0x14267d20f: mov r8, r10
    r8 = v4742;

    // 0x14267d212: xor r8, rdi
    r8 = v5216;

    // 0x14267d219: mov rcx, r8
    rcx = v5227;

    // 0x14267d220: mov r9, r8
    r9 = v5227;

    // 0x14267d241: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4278;

    // 0x14267d245: mov r11, r15
    r11 = v5032;

    // 0x14267d264: mov r8, r10
    r8 = v4742;

    // 0x14267d267: xor r8, rdi
    r8 = v5318;

    // 0x14267d26e: mov rcx, r8
    rcx = v5329;

    // 0x14267d275: mov r9, r8
    r9 = v5329;

    // 0x14267d29f: mov r11, rdi
    r11 = v5400;

    // 0x14267d2ac: mov r8, r10
    r8 = v4742;

    // 0x14267d2af: mov r15, r10
    r15 = v4742;

    // 0x14267d2b2: xor r8, rdi
    r8 = v5404;

    // 0x14267d2b9: mov rcx, r8
    rcx = v5417;

    // 0x14267d2c0: mov r9, r8
    r9 = v5417;

    // 0x14267d2df: add r13, rax
    r13 = v5072;

    // 0x14267d2e2: sub r9, r13
    r9 = v5477;

    // 0x14267d2fc: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2839;

    // 0x14267d307: mov rcx, rdx
    rcx = v5521;

    // 0x14267d30e: mov rsi, rdx
    rsi = v5521;

    // 0x14267d323: mov rdx, rsi
    rdx = v5561;

    // 0x14267d32e: mov r10, qword ptr [rbp - 0x10]
    r10 = v2826;

    // 0x14267d346: sub r9, rdi
    r9 = v5598;

    // 0x14267d354: sub rdx, r13
    rdx = v5568;

    // 0x14267d357: sub rdx, rbx
    rdx = v5625;

    // 0x14267d35a: sub rdx, r9
    rdx = v5633;

    // 0x14267d367: mov r11, r15
    r11 = v5408;

    // 0x14267d36a: xor r11, rsi
    r11 = v5649;

    // 0x14267d371: mov rcx, r11
    rcx = v5660;

    // 0x14267d378: mov rax, r11
    rax = v5660;

    // 0x14267d3a0: mov rsi, r15
    rsi = v5408;

    // 0x14267d3a3: mov r12, r15
    r12 = v5408;

    // 0x14267d3a6: xor rsi, rdx
    rsi = v5710;

    // 0x14267d3ad: mov rcx, rsi
    rcx = v5723;

    // 0x14267d3b4: mov r11, rsi
    r11 = v5723;

    // 0x14267d3c5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3209;

    // 0x14267d3f3: xor r15, rsi
    r15 = v5813;

    // 0x14267d3fa: mov rcx, r15
    rcx = v5822;

    // 0x14267d401: mov r11, r15
    r11 = v5822;

    // 0x14267d435: mov r14, r12
    r14 = v5714;

    // 0x14267d438: xor r14, r11
    r14 = v5895;

    // 0x14267d43f: mov rcx, r14
    rcx = v5906;

    // 0x14267d446: mov r15, r14
    r15 = v5906;

    // 0x14267d478: mov r14, r12
    r14 = v5714;

    // 0x14267d47b: xor r14, r11
    r14 = v5972;

    // 0x14267d482: mov rcx, r14
    rcx = v5983;

    // 0x14267d489: mov r15, r14
    r15 = v5983;

    // 0x14267d4a7: sub r15, r13
    r15 = v6048;

    // 0x14267d4aa: sub r15, rbx
    r15 = v6055;

    // 0x14267d4ad: sub r15, r9
    r15 = v6063;

    // 0x14267d4b0: sub r15, r8
    r15 = v6071;

    // 0x14267d4c0: add rdi, qword ptr [rbp - 0x98]
    rdi = v4060;

    // 0x14267d4c7: add rdi, r9
    rdi = v6097;

    // 0x14267d4ca: add rdi, r8
    rdi = v6105;

    // 0x14267d4de: add rcx, rax
    rcx = v6123;

    // 0x14267d4f7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3754;

    // 0x14267d4fe: mov rdx, rdi
    rdx = v6160;

    // 0x14267d501: shr rdx, 0x2a
    rdx = t21;

    // 0x14267d50a: mov esi, edx
    rsi = t22;

    // 0x14267d50c: or esi, eax
    rsi = t23;

    // 0x14267d50e: sub edx, esi
    rdx = t24;

    // 0x14267d510: add edx, eax
    rdx = t25;

    // 0x14267d512: shl rdx, 0x2a
    rdx = t26;

    // 0x14267d520: mov rax, rdi
    rax = v6160;

    // 0x14267d523: and rax, rsi
    rax = t27;

    // 0x14267d526: add rax, rdx
    rax = t28;

    // 0x14267d529: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5055;

    // 0x14267d52d: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3652;

    // 0x14267d538: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3629;

    // 0x14267d53f: add rax, r10
    rax = t29;

    // 0x14267d542: sub rax, rdx
    rax = v6238;

    // 0x14267d54a: sub rbx, rdx
    rbx = v6230;

    // 0x14267d54d: sub rbx, rax
    rbx = v6258;

    // 0x14267d55a: mov rsi, r12
    rsi = v5714;

    // 0x14267d560: add rsi, rsi
    rsi = v6278;

    // 0x14267d563: lea rdi, [r12 + r8]
    rdi = v6274;

    // 0x14267d567: mov r11, r12
    r11 = v5714;

    // 0x14267d571: mov r13, rdi
    r13 = v6293;

    // 0x14267d574: sub rdi, rsi
    rdi = v6293;

    // 0x14267d587: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5448;

    // 0x14267d58f: mov r9, r12
    r9 = v5714;

    // 0x14267d5bf: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4539;

    // 0x14267d5c6: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4914;

    // 0x14267d5d4: sub r10, rdx
    r10 = v6236;

    // 0x14267d5d7: add r10, rdi
    r10 = t30;

    // 0x14267d5e5: sub r10, rax
    r10 = v6436;

    // 0x14267d5e8: add r10, r9
    r10 = t31;

    // 0x14267d5eb: add rcx, qword ptr [rbp - 0x58]
    rcx = v3595;

    // 0x14267d5ef: add rcx, rdx
    rcx = v6475;

    // 0x14267d5f2: add rcx, rax
    rcx = v6483;

    // 0x14267d5f5: sub r10, rsi
    r10 = v6467;

    // 0x14267d5f8: mov rdx, rbx
    rdx = v6266;

    // 0x14267d5fb: sub rdx, rsi
    rdx = v6507;

    // 0x14267d5fe: add rcx, rsi
    rcx = v6491;

    // 0x14267d601: mov r13, qword ptr [rbp - 0x40]
    r13 = v5608;

    // 0x14267d609: sub rdx, r10
    rdx = v6509;

    // 0x14267d60c: add rcx, r10
    rcx = v6517;

    // 0x14267d60f: mov rax, qword ptr [rbp - 0x48]
    rax = v6019;

    // 0x14267d613: or rax, qword ptr [rbp - 0x18]
    rax = v5765;

    // 0x14267d61f: add rcx, rdx
    rcx = v6539;

    // 0x14267d622: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3650;

    // 0x14267d629: mov rax, qword ptr [rbp - 0x10]
    rax = v6135;

    // 0x14267d634: mov r10, qword ptr [rbp - 0x30]
    r10 = v5055;

    // 0x14267d654: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4073;

    // 0x14267d65b: imul r8, rbx
    r8 = t32;

    // 0x14267d666: imul rsi, rbx
    rsi = v6636;

    // 0x14267d674: mov r14, rsi
    r14 = v6655;

    // 0x14267d677: imul r14, rcx
    r14 = t33;

    // 0x14267d67b: add r14, r8
    r14 = t34;

    // 0x14267d67e: imul rsi, rdi
    rsi = t35;

    // 0x14267d686: imul rdi, rbx
    rdi = t36;

    // 0x14267d68a: imul rbx, rcx
    rbx = t37;

    // 0x14267d698: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2807;

    // 0x14267d6a5: mov r15, qword ptr [rbp - 0x88]
    r15 = v3754;

    // 0x14267d6ac: mov r8, r15
    r8 = v6715;

    // 0x14267d6af: shr r8, cl
    r8 = t38;

    // 0x14267d6b2: add rdi, r8
    rdi = t39;

    // 0x14267d6b5: add rdi, rsi
    rdi = t40;

    // 0x14267d6b8: add rbx, rsi
    rbx = t41;

    // 0x14267d6bb: mov r9, qword ptr [rbp - 0x38]
    r9 = v5287;

    // 0x14267d6c3: add r14, rdi
    r14 = v6667;

    // 0x14267d6c6: sub rbx, rdi
    rbx = v6742;

    // 0x14267d6c9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3577;

    // 0x14267d6cd: or rsi, r10
    rsi = v6605;

    // 0x14267d6d0: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3270;

    // 0x14267d6d7: mov r12, qword ptr [rbp - 0x20]
    r12 = v4759;

    // 0x14267d6e2: add r12, rsi
    r12 = v6783;

    // 0x14267d6fd: add rsi, rcx
    rsi = v6834;

    // 0x14267d700: sub rdi, rsi
    rdi = v6785;

    // 0x14267d703: mov rsi, rdi
    rsi = v6846;

    // 0x14267d706: mov r11, qword ptr [rbp - 0x28]
    r11 = v5448;

    // 0x14267d70e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4116;

    // 0x14267d715: sub rdx, rcx
    rdx = v6864;

    // 0x14267d718: sub rdx, rsi
    rdx = v6872;

    // 0x14267d71b: mov rax, r13
    rax = v6525;

    // 0x14267d726: sub rdi, rsi
    rdi = v6846;

    // 0x14267d729: sub rdi, rdx
    rdi = v6905;

    // 0x14267d72c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6549;

    // 0x14267d734: mov r13, rdi
    r13 = v6923;

    // 0x14267d737: or rdx, rax
    rdx = v6888;

    // 0x14267d73a: or rdx, r11
    rdx = v6856;

    // 0x14267d73d: mov rax, rbx
    rax = v6764;

    // 0x14267d744: add rax, r14
    rax = v6756;

    // 0x14267d747: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3650;

    // 0x14267d761: mov rax, r15
    rax = v6715;

    // 0x14267d764: imul rdi, r15
    rdi = t42;

    // 0x14267d768: mov r10, qword ptr [rbp - 0x60]
    r10 = v6642;

    // 0x14267d76c: mov r11, r10
    r11 = v6980;

    // 0x14267d76f: imul r11, r15
    r11 = v6715;

    // 0x14267d77d: mov r15, r11
    r15 = v6984;

    // 0x14267d780: imul r15, r14
    r15 = t43;

    // 0x14267d784: add r15, rdi
    r15 = t44;

    // 0x14267d78b: imul rdi, rax
    rdi = t45;

    // 0x14267d78f: add rdi, r8
    rdi = t46;

    // 0x14267d792: imul r11, r12
    r11 = t47;

    // 0x14267d796: imul rax, r14
    rax = t48;

    // 0x14267d79a: add rdi, r11
    rdi = t49;

    // 0x14267d79d: add rax, r11
    rax = t50;

    // 0x14267d7a4: add r15, rdi
    r15 = v6996;

    // 0x14267d7a7: sub rax, rdi
    rax = v7034;

    // 0x14267d7ae: add rax, r15
    rax = v7046;

    // 0x14267d7b8: mov rax, qword ptr [rbp - 0x20]
    rax = v6797;

    // 0x14267d7bc: add rcx, rax
    rcx = v7085;

    // 0x14267d7bf: add rcx, rsi
    rcx = v7087;

    // 0x14267d7c2: add rcx, qword ptr [rbp - 0x68]
    rcx = v7095;

    // 0x14267d7c6: add r13, rcx
    r13 = v7103;

    // 0x14267d7d7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4101;

    // 0x14267d7de: imul rdi, r9
    rdi = t51;

    // 0x14267d7e2: imul r10, r9
    r10 = v7123;

    // 0x14267d7f0: mov rcx, r10
    rcx = v7129;

    // 0x14267d7f3: mov rax, r10
    rax = v7129;

    // 0x14267d7f6: imul rcx, r8
    rcx = t52;

    // 0x14267d7fa: mov r10, r8
    r10 = v7133;

    // 0x14267d7fd: add rcx, rdi
    rcx = t53;

    // 0x14267d80a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5714;

    // 0x14267d814: add rdi, rdi
    rdi = v7157;

    // 0x14267d821: add r8, r15
    r8 = v7172;

    // 0x14267d824: mov r11, r8
    r11 = v7174;

    // 0x14267d827: sub r8, rdi
    r8 = v7174;

    // 0x14267d82e: imul rdi, r9
    rdi = t54;

    // 0x14267d832: mov r14, r15
    r14 = v7155;

    // 0x14267d845: mov r10, r15
    r10 = v7155;

    // 0x14267d867: mov r12, rbx
    r12 = v6957;

    // 0x14267d871: imul rax, rsi
    rax = t55;

    // 0x14267d875: add rdi, rax
    rdi = t56;

    // 0x14267d878: mov r11, rax
    r11 = v7291;

    // 0x14267d87b: add rdi, r8
    rdi = t57;

    // 0x14267d889: add rdi, r10
    rdi = t58;

    // 0x14267d88c: mov rsi, r9
    rsi = v7123;

    // 0x14267d899: imul rsi, rax
    rsi = t59;

    // 0x14267d89d: add rsi, r11
    rsi = t60;

    // 0x14267d8a0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5287;

    // 0x14267d8a8: add rcx, rdi
    rcx = v7145;

    // 0x14267d8ab: sub rsi, rdi
    rsi = v7344;

    // 0x14267d8b2: add rsi, rcx
    rsi = v7358;

    // 0x14267d8bd: mov rax, qword ptr [rbp - 0x100]
    rax = v3714;

    // 0x14267d8c4: add rax, qword ptr [rbp - 0xa8]
    rax = t61;

    // 0x14267d8cb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4060;

    // 0x14267d8d2: sub rax, rdx
    rax = t62;

    // 0x14267d8d5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4944;

    // 0x14267d8dc: sub rax, r8
    rax = t63;

    // 0x14267d8df: mov rcx, rax
    rcx = v7419;

    // 0x14267d8ec: add rax, rcx
    rax = t64;

    // 0x14267d8ef: mov rcx, rdx
    rcx = v7407;

    // 0x14267d8f2: mov rdi, rdx
    rdi = v7407;

    // 0x14267d8f8: mov r9, qword ptr [rbp - 0x30]
    r9 = v5055;

    // 0x14267d900: mov rdx, rcx
    rdx = v7443;

    // 0x14267d906: sub rdx, rax
    rdx = v7459;

    // 0x14267d916: mov rdx, r8
    rdx = v7417;

    // 0x14267d91c: add rdx, rax
    rdx = v7487;

    // 0x14267d92c: mov r10, qword ptr [rbp - 0x18]
    r10 = v5765;

    // 0x14267d934: add rax, rsi
    rax = v7505;

    // 0x14267d93f: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4088;

    // 0x14267d96a: add rdx, rax
    rdx = v7568;

    // 0x14267d9aa: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3577;

    // 0x14267d9ca: add rcx, rdx
    rcx = v7655;

    // 0x14267d9d1: sub rdx, rcx
    rdx = v7651;

    // 0x14267d9de: add rsi, rdx
    rsi = v7677;

    // 0x14267d9e5: sub rdx, rsi
    rdx = v7669;

    // 0x14267d9f2: add rdi, rdx
    rdi = v7699;

    // 0x14267d9fa: sub rdx, rdi
    rdx = v7691;

    // 0x14267da07: add r8, rdx
    r8 = v7721;

    // 0x14267da0f: sub rdx, r8
    rdx = v7713;

    // 0x14267da1c: add r9, rdx
    r9 = v7743;

    // 0x14267da23: sub rdx, r9
    rdx = v7735;

    // 0x14267da30: add r10, rdx
    r10 = v7765;

    // 0x14267da38: add rax, r11
    rax = v7538;

    // 0x14267da3b: add rax, rcx
    rax = v7779;

    // 0x14267da3e: add rax, rsi
    rax = v7787;

    // 0x14267da41: add rax, rdi
    rax = v7795;

    // 0x14267da44: add rax, r8
    rax = v7803;

    // 0x14267da47: add rax, r9
    rax = v7811;

    // 0x14267da4a: add rax, r10
    rax = v7819;

    // 0x14267da65: pop rbp
    rbp = v2057;

    // 0x14039e962: mov rsp, r12
    rsp = v7278;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6571;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6949;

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
    rsi = v7066;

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
    rax = v7111;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7378;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039e972: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t65;
    *(uint8_t*)0x7fff001fee4e = t66;
    *(uint8_t*)0x7fff001fee4d = t67;
    *(uint8_t*)0x7fff001fee4c = t68;
    *(uint8_t*)0x7fff001fee4b = t69;
    *(uint8_t*)0x7fff001fee4a = t70;
    *(uint8_t*)0x7fff001fee49 = t71;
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
    *(uint8_t*)0x7fff001fee77 = t72;
    *(uint8_t*)0x7fff001fee76 = t73;
    *(uint8_t*)0x7fff001fee75 = t74;
    *(uint8_t*)0x7fff001fee74 = t75;
    *(uint8_t*)0x7fff001fee73 = t76;
    *(uint8_t*)0x7fff001fee72 = t77;
    *(uint8_t*)0x7fff001fee71 = t78;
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
    *(uint8_t*)0x7fff001fee97 = t79;
    *(uint8_t*)0x7fff001fee96 = t80;
    *(uint8_t*)0x7fff001fee95 = t81;
    *(uint8_t*)0x7fff001fee94 = t82;
    *(uint8_t*)0x7fff001fee93 = t83;
    *(uint8_t*)0x7fff001fee92 = t84;
    *(uint8_t*)0x7fff001fee91 = t85;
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
    *(uint8_t*)0x7fff001feecf = t86;
    *(uint8_t*)0x7fff001feece = t87;
    *(uint8_t*)0x7fff001feecd = t88;
    *(uint8_t*)0x7fff001feecc = t89;
    *(uint8_t*)0x7fff001feecb = t90;
    *(uint8_t*)0x7fff001feeca = t91;
    *(uint8_t*)0x7fff001feec9 = t92;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t93;
    *(uint8_t*)0x7fff001fee26 = t94;
    *(uint8_t*)0x7fff001fee25 = t95;
    *(uint8_t*)0x7fff001fee24 = t96;
    *(uint8_t*)0x7fff001fee23 = t97;
    *(uint8_t*)0x7fff001fee22 = t98;
    *(uint8_t*)0x7fff001fee21 = t99;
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
    *(uint8_t*)0x7fff001fef2f = t100;
    *(uint8_t*)0x7fff001fef2e = t101;
    *(uint8_t*)0x7fff001fef2d = t102;
    *(uint8_t*)0x7fff001fef2c = t103;
    *(uint8_t*)0x7fff001fef2b = t104;
    *(uint8_t*)0x7fff001fef2a = t105;
    *(uint8_t*)0x7fff001fef29 = t106;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t107;
    *(uint8_t*)0x7fff001fef3e = t108;
    *(uint8_t*)0x7fff001fef3d = t109;
    *(uint8_t*)0x7fff001fef3c = t110;
    *(uint8_t*)0x7fff001fef3b = t111;
    *(uint8_t*)0x7fff001fef3a = t112;
    *(uint8_t*)0x7fff001fef39 = t113;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t114;
    *(uint8_t*)0x7fff001fef46 = t115;
    *(uint8_t*)0x7fff001fef45 = t116;
    *(uint8_t*)0x7fff001fef44 = t117;
    *(uint8_t*)0x7fff001fef43 = t118;
    *(uint8_t*)0x7fff001fef42 = t119;
    *(uint8_t*)0x7fff001fef41 = t120;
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
    *(uint8_t*)0x7fff001fef67 = t121;
    *(uint8_t*)0x7fff001fef66 = t122;
    *(uint8_t*)0x7fff001fef65 = t123;
    *(uint8_t*)0x7fff001fef64 = t124;
    *(uint8_t*)0x7fff001fef63 = t125;
    *(uint8_t*)0x7fff001fef62 = t126;
    *(uint8_t*)0x7fff001fef61 = t127;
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
    *(uint8_t*)0x7fff001fef97 = t128;
    *(uint8_t*)0x7fff001fef96 = t129;
    *(uint8_t*)0x7fff001fef95 = t130;
    *(uint8_t*)0x7fff001fef94 = t131;
    *(uint8_t*)0x7fff001fef93 = t132;
    *(uint8_t*)0x7fff001fef92 = t133;
    *(uint8_t*)0x7fff001fef91 = t134;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t135;
    *(uint8_t*)0x7fff001fef9e = t136;
    *(uint8_t*)0x7fff001fef9d = t137;
    *(uint8_t*)0x7fff001fef9c = t138;
    *(uint8_t*)0x7fff001fef9b = t139;
    *(uint8_t*)0x7fff001fef9a = t140;
    *(uint8_t*)0x7fff001fef99 = t141;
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
    *(uint8_t*)0x7fff001fefb7 = t142;
    *(uint8_t*)0x7fff001fefb6 = t143;
    *(uint8_t*)0x7fff001fefb5 = t144;
    *(uint8_t*)0x7fff001fefb4 = t145;
    *(uint8_t*)0x7fff001fefb3 = t146;
    *(uint8_t*)0x7fff001fefb2 = t147;
    *(uint8_t*)0x7fff001fefb1 = t148;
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

    // 0x140459fc5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141405c80: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141405c8e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141405ca3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14267ca12: push rbp
    *(uint8_t*)0x7fff001fee37 = t121;
    *(uint8_t*)0x7fff001fee36 = t122;
    *(uint8_t*)0x7fff001fee35 = t123;
    *(uint8_t*)0x7fff001fee34 = t124;
    *(uint8_t*)0x7fff001fee33 = t125;
    *(uint8_t*)0x7fff001fee32 = t126;
    *(uint8_t*)0x7fff001fee31 = t127;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14267ca39: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb3e71abe95001f84;

    // 0x14267ca3f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2826;

    // 0x14267ca5f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t149;
    *(uint8_t*)0x7fff001fee06 = t150;
    *(uint8_t*)0x7fff001fee05 = t151;
    *(uint8_t*)0x7fff001fee04 = t152;
    *(uint8_t*)0x7fff001fee03 = t153;
    *(uint8_t*)0x7fff001fee02 = t154;
    *(uint8_t*)0x7fff001fee01 = t155;
    *(uint64_t*)0x7fff001fee00 = v2852;

    // 0x14267ca63: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t156;
    *(uint8_t*)0x7fff001fed8e = t157;
    *(uint8_t*)0x7fff001fed8d = t158;
    *(uint8_t*)0x7fff001fed8c = t159;
    *(uint8_t*)0x7fff001fed8b = t160;
    *(uint8_t*)0x7fff001fed8a = t161;
    *(uint8_t*)0x7fff001fed89 = t162;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x14267cae5: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2839;

    // 0x14267cb1b: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3009;

    // 0x14267cb77: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa7b9c9067907714;

    // 0x14267cb84: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3209;

    // 0x14267cb8e: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t163;
    *(uint8_t*)0x7fff001fee16 = t164;
    *(uint8_t*)0x7fff001fee15 = t165;
    *(uint8_t*)0x7fff001fee14 = t166;
    *(uint8_t*)0x7fff001fee13 = t167;
    *(uint8_t*)0x7fff001fee12 = t168;
    *(uint8_t*)0x7fff001fee11 = t169;
    *(uint64_t*)0x7fff001fee10 = v3113;

    // 0x14267cc63: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3359;

    // 0x14267cc7d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc43b8826461c73bf;

    // 0x14267cc95: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14267cca6: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14267ccb5: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3577;

    // 0x14267ccc1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t170;
    *(uint8_t*)0x7fff001fedde = t171;
    *(uint8_t*)0x7fff001feddd = t172;
    *(uint8_t*)0x7fff001feddc = t173;
    *(uint8_t*)0x7fff001feddb = t174;
    *(uint8_t*)0x7fff001fedda = t175;
    *(uint8_t*)0x7fff001fedd9 = t176;
    *(uint64_t*)0x7fff001fedd8 = v3595;

    // 0x14267ccc9: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3608;

    // 0x14267cce1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t177;
    *(uint8_t*)0x7fff001fed46 = t178;
    *(uint8_t*)0x7fff001fed45 = t179;
    *(uint8_t*)0x7fff001fed44 = t180;
    *(uint8_t*)0x7fff001fed43 = t181;
    *(uint8_t*)0x7fff001fed42 = t182;
    *(uint8_t*)0x7fff001fed41 = t183;
    *(uint64_t*)0x7fff001fed40 = v3629;

    // 0x14267ccf3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t184;
    *(uint8_t*)0x7fff001fed4e = t185;
    *(uint8_t*)0x7fff001fed4d = t186;
    *(uint8_t*)0x7fff001fed4c = t187;
    *(uint8_t*)0x7fff001fed4b = t188;
    *(uint8_t*)0x7fff001fed4a = t189;
    *(uint8_t*)0x7fff001fed49 = t190;
    *(uint64_t*)0x7fff001fed48 = v3652;

    // 0x14267cd06: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xc;
    *(uint8_t*)0x7fff001fedb6 = 0x5f;
    *(uint8_t*)0x7fff001fedb5 = 0x13;
    *(uint8_t*)0x7fff001fedb4 = 0x27;
    *(uint8_t*)0x7fff001fedb3 = 0xe4;
    *(uint8_t*)0x7fff001fedb2 = 0xe4;
    *(uint8_t*)0x7fff001fedb1 = 0x11;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x14267cd0a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xea0376e0539b8132;

    // 0x14267cd10: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3699;

    // 0x14267cd21: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xcc;
    *(uint8_t*)0x7fff001fed36 = 0xa3;
    *(uint8_t*)0x7fff001fed35 = 0x4;
    *(uint8_t*)0x7fff001fed34 = 0x4c;
    *(uint8_t*)0x7fff001fed33 = 0x5e;
    *(uint8_t*)0x7fff001fed32 = 0x82;
    *(uint8_t*)0x7fff001fed31 = 0x5;
    *(uint64_t*)0x7fff001fed30 = v3714;

    // 0x14267cd44: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t191;
    *(uint8_t*)0x7fff001fedae = t192;
    *(uint8_t*)0x7fff001fedad = t193;
    *(uint8_t*)0x7fff001fedac = t194;
    *(uint8_t*)0x7fff001fedab = t195;
    *(uint8_t*)0x7fff001fedaa = t196;
    *(uint8_t*)0x7fff001feda9 = t197;
    *(uint64_t*)0x7fff001feda8 = v3754;

    // 0x14267cd63: cmp rax, 0x60
    *(bytes<0>*)<sym> = t198;

    // 0x14267cd67: adc r8d, 0
    *(bytes<0>*)<sym> = t199;

    // 0x14267ce32: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v3650;

    // 0x14267ce3c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xa6;
    *(uint8_t*)0x7fff001fed9e = 0x9e;
    *(uint8_t*)0x7fff001fed9d = 0x1f;
    *(uint8_t*)0x7fff001fed9c = 0xcf;
    *(uint8_t*)0x7fff001fed9b = 0x55;
    *(uint8_t*)0x7fff001fed9a = 0x22;
    *(uint8_t*)0x7fff001fed99 = 0x36;
    *(uint64_t*)0x7fff001fed98 = v4060;

    // 0x14267ce47: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t200;
    *(uint8_t*)0x7fff001fed56 = t201;
    *(uint8_t*)0x7fff001fed55 = t202;
    *(uint8_t*)0x7fff001fed54 = t203;
    *(uint8_t*)0x7fff001fed53 = t204;
    *(uint8_t*)0x7fff001fed52 = t205;
    *(uint8_t*)0x7fff001fed51 = t206;
    *(uint64_t*)0x7fff001fed50 = v4073;

    // 0x14267ce5c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v4088;

    // 0x14267ce6a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t207;
    *(uint8_t*)0x7fff001fed3e = t208;
    *(uint8_t*)0x7fff001fed3d = t209;
    *(uint8_t*)0x7fff001fed3c = t210;
    *(uint8_t*)0x7fff001fed3b = t211;
    *(uint8_t*)0x7fff001fed3a = t212;
    *(uint8_t*)0x7fff001fed39 = t213;
    *(uint64_t*)0x7fff001fed38 = v4101;

    // 0x14267ce78: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4116;

    // 0x14267ced3: mov qword ptr [r8 + r10], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4147;

    // 0x14267ceeb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267ceff: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4278;

    // 0x14267cfd4: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x4a;
    *(uint8_t*)0x7fff001fed76 = 0xad;
    *(uint8_t*)0x7fff001fed75 = 0x35;
    *(uint8_t*)0x7fff001fed74 = 0x97;
    *(uint8_t*)0x7fff001fed73 = 0xbd;
    *(uint8_t*)0x7fff001fed72 = 0xe8;
    *(uint8_t*)0x7fff001fed71 = 0x78;
    *(uint64_t*)0x7fff001fed70 = v4539;

    // 0x14267d064: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267d06d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267d0aa: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4759;

    // 0x14267d0ea: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3270;

    // 0x14267d10f: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x8c;
    *(uint8_t*)0x7fff001fed7e = 0x6;
    *(uint8_t*)0x7fff001fed7d = 0x26;
    *(uint8_t*)0x7fff001fed7c = 0xd6;
    *(uint8_t*)0x7fff001fed7b = 0x46;
    *(uint8_t*)0x7fff001fed7a = 0x2b;
    *(uint8_t*)0x7fff001fed79 = 0xe5;
    *(uint64_t*)0x7fff001fed78 = v4914;

    // 0x14267d121: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x1e;
    *(uint8_t*)0x7fff001fed66 = 0xd;
    *(uint8_t*)0x7fff001fed65 = 0x6e;
    *(uint8_t*)0x7fff001fed64 = 0x1b;
    *(uint8_t*)0x7fff001fed63 = 0xda;
    *(uint8_t*)0x7fff001fed62 = 0xe8;
    *(uint8_t*)0x7fff001fed61 = 0x7d;
    *(uint64_t*)0x7fff001fed60 = v4944;

    // 0x14267d182: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5055;

    // 0x14267d24b: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5287;

    // 0x14267d298: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5dc4d5bf412a54bd;

    // 0x14267d2d1: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5448;

    // 0x14267d326: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xb;
    *(uint8_t*)0x7fff001fede6 = 0x9;
    *(uint8_t*)0x7fff001fede5 = 0x96;
    *(uint8_t*)0x7fff001fede4 = 0x7b;
    *(uint8_t*)0x7fff001fede3 = 0x38;
    *(uint8_t*)0x7fff001fede2 = 0x1c;
    *(uint8_t*)0x7fff001fede1 = 0x4b;
    *(uint64_t*)0x7fff001fede0 = v5561;

    // 0x14267d34c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5608;

    // 0x14267d3cc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5765;

    // 0x14267d3e3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6b942334d0658cea;

    // 0x14267d424: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4796ef47a8af46ea;

    // 0x14267d467: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf5b3c2854efd3fb0;

    // 0x14267d499: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6019;

    // 0x14267d4e1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x72;
    *(uint8_t*)0x7fff001fee26 = 0xd9;
    *(uint8_t*)0x7fff001fee25 = 0x27;
    *(uint8_t*)0x7fff001fee24 = 0x51;
    *(uint8_t*)0x7fff001fee23 = 0x6d;
    *(uint8_t*)0x7fff001fee22 = 0xd0;
    *(uint8_t*)0x7fff001fee21 = 0x88;
    *(uint64_t*)0x7fff001fee20 = v6135;

    // 0x14267d50a: mov esi, edx
    *(bytes<0>*)<sym> = t214;

    // 0x14267d50c: or esi, eax
    *(bytes<0>*)<sym> = t215;

    // 0x14267d50e: sub edx, esi
    *(bytes<0>*)<sym> = t216;

    // 0x14267d510: add edx, eax
    *(bytes<0>*)<sym> = t217;

    // 0x14267d56a: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5714;

    // 0x14267d5a4: cmp rdi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267d5ae: cmp r13, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267d5cd: mov qword ptr [r8 + r11], r15
    *(uint8_t*)0x7fff001ff00f = 0x8c;
    *(uint8_t*)0x7fff001ff00e = 0x6;
    *(uint8_t*)0x7fff001ff00d = 0x26;
    *(uint8_t*)0x7fff001ff00c = 0xd6;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x2b;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v6407;

    // 0x14267d617: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6549;

    // 0x14267d62d: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = 0x72;
    *(uint8_t*)0x7fff001fee46 = 0xd9;
    *(uint8_t*)0x7fff001fee45 = 0x27;
    *(uint8_t*)0x7fff001fee44 = 0x51;
    *(uint8_t*)0x7fff001fee43 = 0x6d;
    *(uint8_t*)0x7fff001fee42 = 0xd0;
    *(uint8_t*)0x7fff001fee41 = 0x88;
    *(uint64_t*)0x7fff001fee40 = v6581;

    // 0x14267d630: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
    *(uint64_t*)0x7fff001fee48 = v6571;

    // 0x14267d662: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6642;

    // 0x14267d6e8: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x8c;
    *(uint8_t*)0x7fff001fee16 = 0x6;
    *(uint8_t*)0x7fff001fee15 = 0x26;
    *(uint8_t*)0x7fff001fee14 = 0xd6;
    *(uint8_t*)0x7fff001fee13 = 0x46;
    *(uint8_t*)0x7fff001fee12 = 0x2b;
    *(uint8_t*)0x7fff001fee11 = 0xe5;
    *(uint64_t*)0x7fff001fee10 = v6797;

    // 0x14267d722: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6890;

    // 0x14267d74e: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
    *(uint64_t*)0x7fff001fee70 = v6949;

    // 0x14267d7b1: mov qword ptr [rbx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t232;
    *(uint8_t*)0x7fff001feece = t233;
    *(uint8_t*)0x7fff001feecd = t234;
    *(uint8_t*)0x7fff001feecc = t235;
    *(uint8_t*)0x7fff001feecb = t236;
    *(uint8_t*)0x7fff001feeca = t237;
    *(uint8_t*)0x7fff001feec9 = t238;
    *(uint64_t*)0x7fff001feec8 = v7066;

    // 0x14267d857: cmp r11, r14
    *(bytes<0>*)<sym> = v7209;

    // 0x14267d861: cmp r11, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267d86a: mov qword ptr [rbx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x8c;
    *(uint8_t*)0x7fff001fef36 = 0x6;
    *(uint8_t*)0x7fff001fef35 = 0x26;
    *(uint8_t*)0x7fff001fef34 = 0xd6;
    *(uint8_t*)0x7fff001fef33 = 0x46;
    *(uint8_t*)0x7fff001fef32 = 0x2b;
    *(uint8_t*)0x7fff001fef31 = 0xe5;
    *(uint64_t*)0x7fff001fef30 = v7111;

    // 0x14267d8b5: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t239;
    *(uint8_t*)0x7fff001fefb6 = t240;
    *(uint8_t*)0x7fff001fefb5 = t241;
    *(uint8_t*)0x7fff001fefb4 = t242;
    *(uint8_t*)0x7fff001fefb3 = t243;
    *(uint8_t*)0x7fff001fefb2 = t244;
    *(uint8_t*)0x7fff001fefb1 = t245;
    *(uint64_t*)0x7fff001fefb0 = v7378;

    // 0x14267d937: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x8d;
    *(uint8_t*)0x7fff001fefde = 0xc5;
    *(uint8_t*)0x7fff001fefdd = 0x8d;
    *(uint8_t*)0x7fff001fefdc = 0xbe;
    *(uint8_t*)0x7fff001fefdb = 0xd1;
    *(uint8_t*)0x7fff001fefda = 0x8d;
    *(uint8_t*)0x7fff001fefd9 = 0x2d;
    *(uint64_t*)0x7fff001fefd8 = v7519;

    // 0x14267d96d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x25;
    *(uint64_t*)0x7fff001fefe0 = v7580;

    // 0x14267d97f: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x89;
    *(uint8_t*)0x7fff001fefee = 0x76;
    *(uint8_t*)0x7fff001fefed = 0x5c;
    *(uint8_t*)0x7fff001fefec = 0x7b;
    *(uint8_t*)0x7fff001fefeb = 0x55;
    *(uint8_t*)0x7fff001fefea = 0xe3;
    *(uint8_t*)0x7fff001fefe9 = 0x3f;
    *(uint64_t*)0x7fff001fefe8 = v7599;

    // 0x14267d998: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x88;
    *(uint8_t*)0x7fff001feff6 = 0xcd;
    *(uint8_t*)0x7fff001feff5 = 0xc9;
    *(uint8_t*)0x7fff001feff4 = 0x1c;
    *(uint8_t*)0x7fff001feff3 = 0x97;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xdc;
    *(uint64_t*)0x7fff001feff0 = v7622;

    // 0x14039e965: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x14039e96a;

    // 0x14039e972: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x14039e976;

    // 0x8c0626d6462bfc52: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = 0x90;
```
