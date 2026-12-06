# Devirtualized pseudocode — chain driver_1403cb5c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cb5c1` |
| seed | `0x353d3de1c4d6497f` |
| insns_emulated | `4000` |
| expected_insns | `7398` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1416876df` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3628 |
| raw mem_writes | 2434 |
| stmts after lifting | 6062 |
| constant-only writes before fold | 4723 |
| constant-only writes after fold  | 4723 |
| byte-stores coalesced | 227 |
| stmts killed by DCE | 3037 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x35a62237292911b7
   rcx = 0x5
   rdx = 0xff
   r12 = 0xffff
   r13 = 0xffffffff00000000
   rsp = 0x7fff001fe950
   rip = 0x1416876e2
```

## CSE common sub-expressions

```
    t1 = (v3110 + v3179)
    t2 = (v16535 ^ v16531)
    t3 = (v16537 * v16531)
    t4 = (v16548 >> 0x3c)
    t5 = (v16557 >> 0x20)
    t6 = (v16559 >> (zext<64>(extract<7:0>(v16550)) & 0x3f))
    t7 = (v16566 ^ v16544)
    t8 = (v16583 * v16531)
    t9 = (v16596 ^ v16594)
   t10 = (v16598 * v16594)
   t11 = (v16609 >> 0x3c)
   t12 = (v16618 >> 0x20)
   t13 = (v16620 >> (zext<64>(extract<7:0>(v16611)) & 0x3f))
   t14 = (v16627 ^ v16605)
   t15 = (v16634 * v16594)
   t16 = (v16641 ^ v16590)
   t17 = concat(0x0, ((v16688 == 1) ? 0x1 : 0x0))
   t18 = (v16698 ^ v16696)
   t19 = (v16700 * v16696)
   t20 = (v16711 >> 0x3c)
   t21 = (v16720 >> 0x20)
   t22 = (v16722 >> (zext<64>(extract<7:0>(v16713)) & 0x3f))
   t23 = (v16729 ^ v16707)
   t24 = (v16736 * v16696)
   t25 = (v16743 ^ v16590)
   t26 = concat(0x0, ((v16762 == 1) ? 0x1 : 0x0))
   t27 = (v16772 ^ v16770)
   t28 = (v16774 * v16770)
   t29 = (v16785 >> 0x3c)
   t30 = (v16794 >> 0x20)
   t31 = (v16796 >> (zext<64>(extract<7:0>(v16787)) & 0x3f))
   t32 = (v16803 ^ v16781)
   t33 = (v16810 * v16770)
   t34 = (v16817 ^ v16590)
   t35 = concat(0x0, ((v16836 == 1) ? 0x1 : 0x0))
   t36 = (v16846 ^ v16844)
   t37 = (v16848 * v16844)
   t38 = (v16859 >> 0x3c)
   t39 = (v16868 >> 0x20)
   t40 = (v16870 >> (zext<64>(extract<7:0>(v16861)) & 0x3f))
   t41 = (v16877 ^ v16855)
   t42 = (v16884 * v16844)
   t43 = (v16891 ^ v16590)
   t44 = (v16939 + v16931)
   t45 = concat(0x0, (((v16762 == 1) ? 0x1 : 0x0) & ((v16688 == 1) ? 0x1 : 0x0)))
   t46 = concat(0x0, ((((v16762 == 1) ? 0x1 : 0x0) & ((v16688 == 1) ? 0x1 : 0x0)) & ((v16836 == 1) ? 0x1 : 0x0)))
   t47 = zext<?>(v17010)
   t48 = zext<?>(v17060)
   t49 = zext<?>(v17063)
   t50 = zext<?>(v17071)
   t51 = zext<?>(v17074)
   t52 = zext<?>(v17082)
   t53 = zext<?>(v17091)
   t54 = zext<?>(v17094)
   t55 = zext<?>(v17102)
   t56 = zext<?>(v17111)
   t57 = zext<?>(v17114)
   t58 = zext<?>(v17123)
   t59 = (v17131 >> 0x1c)
   t60 = zext<?>(v17140)
   t61 = zext<?>(v17143)
   t62 = (v17151 >> 0x1b)
   t63 = zext<?>(v17160)
   t64 = concat(0x0, (((~(v17177) & ~(v17181)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v17193)
   t66 = zext<?>(v17204)
   t67 = zext<?>(v17213)
   t68 = (v17214 << 0x1c)
   t69 = (v17124 | v17224)
   t70 = zext<?>(v17238)
   t71 = zext<?>(v17246)
   t72 = (v17256 >> 0x38)
   t73 = (v17254 >> 0x37)
   t74 = concat(extract<63:8>(v17265), (extract<7:0>(v17265) & 0xf6))
   t75 = concat(extract<63:8>(v17239), (((~(v17298) & ~(v17302)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v17306)
   t77 = zext<?>(v17315)
   t78 = concat(extract<63:8>(v17316), ((v17329 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, ((((~(v17177) & ~(v17181)) == 1) ? 0x1 : 0x0) & ((v17329 == 1) ? 0x1 : 0x0)))
   t80 = concat(0x0, (((((~(v17177) & ~(v17181)) == 1) ? 0x1 : 0x0) & ((v17329 == 1) ? 0x1 : 0x0)) | (((~(v17298) & ~(v17302)) == 1) ? 0x1 : 0x0)))
   t81 = concat(0x0, ((((((~(v17177) & ~(v17181)) == 1) ? 0x1 : 0x0) & ((v17329 == 1) ? 0x1 : 0x0)) | (((~(v17298) & ~(v17302)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v17265) & 0xf6)))
   t82 = concat(0x0, (zext<16>(((((((~(v17177) & ~(v17181)) == 1) ? 0x1 : 0x0) & ((v17329 == 1) ? 0x1 : 0x0)) | (((~(v17298) & ~(v17302)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v17265) & 0xf6))) * 0xff))
   t83 = concat(extract<63:8>(v17354), ((extract<7:0>((zext<16>(((((((~(v17177) & ~(v17181)) == 1) ? 0x1 : 0x0) & ((v17329 == 1) ? 0x1 : 0x0)) | (((~(v17298) & ~(v17302)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v17265) & 0xf6))) * 0xff)) + extract<7:0>(v17258)) + zext<?>(v17360)))
   t84 = concat(extract<63:8>(v17354), (((extract<7:0>((zext<16>(((((((~(v17177) & ~(v17181)) == 1) ? 0x1 : 0x0) & ((v17329 == 1) ? 0x1 : 0x0)) | (((~(v17298) & ~(v17302)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v17265) & 0xf6))) * 0xff)) + extract<7:0>(v17258)) + zext<?>(v17360)) + 0x7b))
   t85 = zext<?>(v17383)
   t86 = (v17384 << 0x38)
   t87 = (v17231 & v17393)
   t88 = (v17395 | v17386)
   t89 = (v16533 - v17402)
   t90 = extract<63:56>(v2048)
   t91 = extract<55:48>(v2048)
   t92 = extract<47:40>(v2048)
   t93 = extract<39:32>(v2048)
   t94 = extract<31:24>(v2048)
   t95 = extract<23:16>(v2048)
   t96 = extract<15:8>(v2048)
   t97 = extract<63:56>(v2050)
   t98 = extract<55:48>(v2050)
   t99 = extract<47:40>(v2050)
  t100 = extract<39:32>(v2050)
  t101 = extract<31:24>(v2050)
  t102 = extract<23:16>(v2050)
  t103 = extract<15:8>(v2050)
  t104 = extract<63:56>(v2054)
  t105 = extract<55:48>(v2054)
  t106 = extract<47:40>(v2054)
  t107 = extract<39:32>(v2054)
  t108 = extract<31:24>(v2054)
  t109 = extract<23:16>(v2054)
  t110 = extract<15:8>(v2054)
  t111 = extract<63:56>(v2058)
  t112 = extract<55:48>(v2058)
  t113 = extract<47:40>(v2058)
  t114 = extract<39:32>(v2058)
  t115 = extract<31:24>(v2058)
  t116 = extract<23:16>(v2058)
  t117 = extract<15:8>(v2058)
  t118 = extract<63:56>(v2056)
  t119 = extract<55:48>(v2056)
  t120 = extract<47:40>(v2056)
  t121 = extract<39:32>(v2056)
  t122 = extract<31:24>(v2056)
  t123 = extract<23:16>(v2056)
  t124 = extract<15:8>(v2056)
  t125 = extract<63:56>(v2051)
  t126 = extract<55:48>(v2051)
  t127 = extract<47:40>(v2051)
  t128 = extract<39:32>(v2051)
  t129 = extract<31:24>(v2051)
  t130 = extract<23:16>(v2051)
  t131 = extract<15:8>(v2051)
  t132 = extract<63:56>(v2053)
  t133 = extract<55:48>(v2053)
  t134 = extract<47:40>(v2053)
  t135 = extract<39:32>(v2053)
  t136 = extract<31:24>(v2053)
  t137 = extract<23:16>(v2053)
  t138 = extract<15:8>(v2053)
  t139 = extract<63:56>(v2055)
  t140 = extract<55:48>(v2055)
  t141 = extract<47:40>(v2055)
  t142 = extract<39:32>(v2055)
  t143 = extract<31:24>(v2055)
  t144 = extract<23:16>(v2055)
  t145 = extract<15:8>(v2055)
  t146 = extract<63:56>(v2057)
  t147 = extract<55:48>(v2057)
  t148 = extract<47:40>(v2057)
  t149 = extract<39:32>(v2057)
  t150 = extract<31:24>(v2057)
  t151 = extract<23:16>(v2057)
  t152 = extract<15:8>(v2057)
  t153 = extract<63:56>(v2403)
  t154 = extract<55:48>(v2403)
  t155 = extract<47:40>(v2403)
  t156 = extract<39:32>(v2403)
  t157 = extract<31:24>(v2403)
  t158 = extract<23:16>(v2403)
  t159 = extract<15:8>(v2403)
  t160 = extract<63:56>(v2059)
  t161 = extract<55:48>(v2059)
  t162 = extract<47:40>(v2059)
  t163 = extract<39:32>(v2059)
  t164 = extract<31:24>(v2059)
  t165 = extract<23:16>(v2059)
  t166 = extract<15:8>(v2059)
  t167 = extract<63:56>(v2049)
  t168 = extract<55:48>(v2049)
  t169 = extract<47:40>(v2049)
  t170 = extract<39:32>(v2049)
  t171 = extract<31:24>(v2049)
  t172 = extract<23:16>(v2049)
  t173 = extract<15:8>(v2049)
  t174 = extract<63:56>(v2805)
  t175 = extract<55:48>(v2805)
  t176 = extract<47:40>(v2805)
  t177 = extract<39:32>(v2805)
  t178 = extract<31:24>(v2805)
  t179 = extract<23:16>(v2805)
  t180 = extract<15:8>(v2805)
  t181 = extract<63:56>(v2982)
  t182 = extract<55:48>(v2982)
  t183 = extract<47:40>(v2982)
  t184 = extract<39:32>(v2982)
  t185 = extract<31:24>(v2982)
  t186 = extract<23:16>(v2982)
  t187 = extract<15:8>(v2982)
  t188 = extract<63:56>(v2995)
  t189 = extract<55:48>(v2995)
  t190 = extract<47:40>(v2995)
  t191 = extract<39:32>(v2995)
  t192 = extract<31:24>(v2995)
  t193 = extract<23:16>(v2995)
  t194 = extract<15:8>(v2995)
  t195 = extract<63:56>(v3021)
  t196 = extract<55:48>(v3021)
  t197 = extract<47:40>(v3021)
  t198 = extract<39:32>(v3021)
  t199 = extract<31:24>(v3021)
  t200 = extract<23:16>(v3021)
  t201 = extract<15:8>(v3021)
  t202 = extract<63:56>(v3034)
  t203 = extract<55:48>(v3034)
  t204 = extract<47:40>(v3034)
  t205 = extract<39:32>(v3034)
  t206 = extract<31:24>(v3034)
  t207 = extract<23:16>(v3034)
  t208 = extract<15:8>(v3034)
  t209 = extract<63:56>(v3198)
  t210 = extract<55:48>(v3198)
  t211 = extract<47:40>(v3198)
  t212 = extract<39:32>(v3198)
  t213 = extract<31:24>(v3198)
  t214 = extract<23:16>(v3198)
  t215 = extract<15:8>(v3198)
  t216 = (v16673 - v16680)
  t217 = (v16747 - v16754)
  t218 = (v16821 - v16828)
  t219 = extract<63:56>(v16895)
  t220 = extract<55:48>(v16895)
  t221 = extract<47:40>(v16895)
  t222 = extract<39:32>(v16895)
  t223 = extract<31:24>(v16895)
  t224 = extract<23:16>(v16895)
  t225 = extract<15:8>(v16895)
  t226 = ((((v16762 == 1) ? 0x1 : 0x0) & ((v16688 == 1) ? 0x1 : 0x0)) & ((v16836 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v17009)
  t228 = extract<31:0>(v17058)
  t229 = (v17060 & 0xfffffff)
  t230 = (v17071 & 0x453916f)
  t231 = (v17074 + v17074)
  t232 = extract<31:0>((0xc53916f + v17058))
  t233 = (v17091 & 0xfffffff)
  t234 = -(v17082)
  t235 = extract<31:0>((v17058 + v17103))
  t236 = (v17111 + 0xc53916f)
  t237 = (v17114 & 0xfffffff)
  t238 = extract<31:0>(v17133)
  t239 = (v17140 & 0xfffffff)
  t240 = (extract<31:0>(v17153) & 0xc2865ed)
  t241 = (v17123 - v17094)
  t242 = (v17094 - v17063)
  t243 = ((extract<31:0>(v17133) + 0x61432f6) + zext<?>(v17187))
  t244 = (v17193 - v17160)
  t245 = (v17204 - extract<31:0>(v17183))
  t246 = (v17213 & 0xfffffff)
  t247 = (v17193 & 0xfffffff)
  t248 = (v17238 - v17246)
  t249 = (v17160 + extract<31:0>(v17183))
  t250 = -(v17306)
  t251 = (v17315 & 0xfffffff)
  t252 = (v17246 - v17143)
  t253 = (((extract<7:0>((zext<16>(((((((~(v17177) & ~(v17181)) == 1) ? 0x1 : 0x0) & ((v17329 == 1) ? 0x1 : 0x0)) | (((~(v17298) & ~(v17302)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v17265) & 0xf6))) * 0xff)) + extract<7:0>(v17258)) + zext<?>(v17360)) + 0x7b)
  t254 = zext<?>(v17382)
  t255 = extract<63:56>(v17518)
  t256 = extract<55:48>(v17518)
  t257 = extract<47:40>(v17518)
  t258 = extract<39:32>(v17518)
  t259 = extract<31:24>(v17518)
  t260 = extract<23:16>(v17518)
  t261 = extract<15:8>(v17518)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411c9734: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416838fe: mov rbp, rsp
    rbp = v2770;

    // 0x141683901: sub rsp, 0x4e0
    rsp = 0x7fff001fe950;

    // 0x141683908: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141683913: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14168391f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141683927: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14168392f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141683973: mov rsi, r10
    rsi = v2875;

    // 0x141683979: mov rdx, rsi
    rdx = v2879;

    // 0x14168397c: mov r11, rsi
    r11 = v2879;

    // 0x141683996: add rcx, rsi
    rcx = v2913;

    // 0x1416839ce: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1416839da: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1416839e9: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1416839f5: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141683a04: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141683a56: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141683a79: mov rsi, r10
    rsi = v2875;

    // 0x141683a7f: mov rdx, rsi
    rdx = v3136;

    // 0x141683a82: mov r10, rsi
    r10 = v3136;

    // 0x141683aad: add r9, rdx
    r9 = t1;

    // 0x141683ad4: imul rsi, rax
    rsi = v3169;

    // 0x141683ad8: mov r9, rax
    r9 = v3250;

    // 0x141683afd: mov rcx, r11
    rcx = v2889;

    // 0x141683b10: imul rdx, r9
    rdx = v3299;

    // 0x141683b36: mov rcx, r11
    rcx = v2889;

    // 0x141683b49: imul rdx, r9
    rdx = v3369;

    // 0x141683b7c: mov rcx, r11
    rcx = v2889;

    // 0x141683b89: mov rdx, rax
    rdx = v3425;

    // 0x141683ba1: mov rax, rcx
    rax = v3468;

    // 0x141683ba4: imul rax, r9
    rax = v3487;

    // 0x141683bd5: mov rcx, r10
    rcx = v3146;

    // 0x141683bef: imul rdx, r9
    rdx = v3556;

    // 0x141683c0d: mov rbx, r8
    rbx = v2822;

    // 0x141683c1e: mov rcx, r11
    rcx = v2889;

    // 0x141683c35: imul rcx, r9
    rcx = v3651;

    // 0x141683c6f: mov rax, r9
    rax = v3718;

    // 0x141683c76: mov rcx, rax
    rcx = v3722;

    // 0x141683c85: mov rax, r14
    rax = v3742;

    // 0x141683ca4: mov rax, r9
    rax = v3718;

    // 0x141683cc4: mov rax, r9
    rax = v3718;

    // 0x141683ce4: or rax, rcx
    rax = v3870;

    // 0x141683ce7: mov r10, r9
    r10 = v3718;

    // 0x141683cee: or r10, rax
    r10 = v3877;

    // 0x141683cf1: mov rax, r9
    rax = v3718;

    // 0x141683d10: or r10, rax
    r10 = v3920;

    // 0x141683d13: mov rax, r9
    rax = v3718;

    // 0x141683d1a: mov r8, rax
    r8 = v3945;

    // 0x141683d2e: or r10, rax
    r10 = v3954;

    // 0x141683d3b: mov rsi, r10
    rsi = v3970;

    // 0x141683d3e: xor rsi, rdx
    rsi = v3977;

    // 0x141683d45: mov rcx, rsi
    rcx = v3988;

    // 0x141683d4c: mov rax, rsi
    rax = v3988;

    // 0x141683d53: shr rax, cl
    rax = v4003;

    // 0x141683d67: mov rsi, r10
    rsi = v3970;

    // 0x141683d6a: mov r11, r10
    r11 = v3970;

    // 0x141683d6d: xor rsi, rdx
    rsi = v4028;

    // 0x141683d74: mov rcx, rsi
    rcx = v4041;

    // 0x141683d7b: mov r10, rsi
    r10 = v4041;

    // 0x141683dc5: mov rcx, r14
    rcx = v3742;

    // 0x141683e09: mov rdx, r11
    rdx = v4032;

    // 0x141683e0c: xor rdx, rax
    rdx = v4206;

    // 0x141683e13: mov rcx, rdx
    rcx = v4228;

    // 0x141683e1a: mov rsi, rdx
    rsi = v4228;

    // 0x141683e5a: mov rdx, r11
    rdx = v4032;

    // 0x141683e5d: xor rdx, rax
    rdx = v4314;

    // 0x141683e64: mov rcx, rdx
    rcx = v4325;

    // 0x141683e6b: mov rsi, rdx
    rsi = v4325;

    // 0x141683e99: mov rcx, r9
    rcx = v3718;

    // 0x141683ea8: mov rax, r9
    rax = v3718;

    // 0x141683ec6: mov rax, r9
    rax = v3718;

    // 0x141683ef7: mov r9, rsi
    r9 = v4551;

    // 0x141683f17: mov rax, rdi
    rax = v4578;

    // 0x141683f1e: or r9, rax
    r9 = v4582;

    // 0x141683f71: or r9, rcx
    r9 = v4718;

    // 0x141683f85: mov rdx, rdi
    rdx = v4767;

    // 0x141683f99: or r9, rdx
    r9 = v4771;

    // 0x141683fa1: mov rdx, r15
    rdx = v4568;

    // 0x141683fa8: mov rsi, r13
    rsi = v4564;

    // 0x141683fe4: or r9, rcx
    r9 = v4898;

    // 0x141683ffa: mov rdx, rdi
    rdx = v4949;

    // 0x141684004: or r9, rdx
    r9 = v4953;

    // 0x141684050: or r9, rcx
    r9 = v5085;

    // 0x141684065: mov rcx, rdx
    rcx = v5131;

    // 0x141684068: mov r8, rdx
    r8 = v5131;

    // 0x14168407c: or r9, rcx
    r9 = v5137;

    // 0x1416840cd: or r9, rcx
    r9 = v5273;

    // 0x1416840da: mov rsi, r9
    rsi = v5289;

    // 0x1416840dd: mov r10, r9
    r10 = v5289;

    // 0x1416840e0: xor rsi, rdx
    rsi = v5296;

    // 0x1416840e7: mov rcx, rsi
    rcx = v5309;

    // 0x1416840ee: mov rdi, rsi
    rdi = v5309;

    // 0x1416840fb: mov r9, rdi
    r9 = v5338;

    // 0x141684108: mov rdi, r10
    rdi = v5300;

    // 0x14168410b: xor rdi, rsi
    rdi = v5347;

    // 0x141684112: mov rcx, rdi
    rcx = v5358;

    // 0x141684119: mov r8, rdi
    r8 = v5358;

    // 0x14168415c: mov rsi, r10
    rsi = v5300;

    // 0x14168415f: xor rsi, rdx
    rsi = v5437;

    // 0x141684166: mov rcx, rsi
    rcx = v5459;

    // 0x14168416d: mov rdi, rsi
    rdi = v5459;

    // 0x1416841ae: mov rsi, r10
    rsi = v5300;

    // 0x1416841b1: xor rsi, rdx
    rsi = v5552;

    // 0x1416841b8: mov rcx, rsi
    rcx = v5563;

    // 0x1416841bf: mov rdi, rsi
    rdi = v5563;

    // 0x141684234: mov rdx, r13
    rdx = v4564;

    // 0x141684240: mov rsi, r15
    rsi = v4568;

    // 0x141684268: mov rax, r13
    rax = v4564;

    // 0x14168426f: mov rdx, r15
    rdx = v4568;

    // 0x1416842a4: mov rcx, r14
    rcx = v5651;

    // 0x1416842ab: mov rax, r9
    rax = v5662;

    // 0x1416842cb: mov rcx, r14
    rcx = v5651;

    // 0x1416842d2: mov rdx, r9
    rdx = v5662;

    // 0x141684307: mov rcx, r13
    rcx = v4564;

    // 0x14168430e: mov rax, r15
    rax = v4568;

    // 0x14168432e: mov rcx, r13
    rcx = v4564;

    // 0x141684335: mov rdx, r15
    rdx = v4568;

    // 0x14168436a: mov rdx, r9
    rdx = v5662;

    // 0x141684371: mov rax, r14
    rax = v5651;

    // 0x14168437f: mov rdx, rsi
    rdx = v6332;

    // 0x141684382: mov rdi, rsi
    rdi = v6332;

    // 0x141684389: or r12, rdx
    r12 = v6297;

    // 0x14168438c: mov rdx, r15
    rdx = v4568;

    // 0x14168439a: mov rdx, r13
    rdx = v4564;

    // 0x1416843ac: mov rdx, r15
    rdx = v4568;

    // 0x1416843ba: mov rdx, r9
    rdx = v5662;

    // 0x1416843c1: mov rsi, r13
    rsi = v4564;

    // 0x1416843cc: mov rsi, r14
    rsi = v5651;

    // 0x1416843fd: or r12, rax
    r12 = v6550;

    // 0x141684400: mov rcx, r14
    rcx = v5651;

    // 0x141684407: mov rax, r9
    rax = v5662;

    // 0x141684416: mov rcx, r8
    rcx = v6592;

    // 0x14168442a: or r12, rcx
    r12 = v6605;

    // 0x14168442d: mov rsi, r13
    rsi = v4564;

    // 0x141684437: mov rdx, r15
    rdx = v4568;

    // 0x141684442: mov rdi, r14
    rdi = v5651;

    // 0x141684449: mov r11, r13
    r11 = v4564;

    // 0x141684457: mov rcx, r9
    rcx = v5662;

    // 0x14168445e: mov r10, r15
    r10 = v4568;

    // 0x14168449e: or r12, rax
    r12 = v6790;

    // 0x1416844aa: mov rcx, rsi
    rcx = v6814;

    // 0x1416844be: or r12, rcx
    r12 = v6827;

    // 0x141684500: or r12, rax
    r12 = v6943;

    // 0x14168450c: mov rax, rsi
    rax = v6967;

    // 0x141684576: mov rdx, r12
    rdx = v7116;

    // 0x141684580: mov rcx, rdx
    rcx = v7134;

    // 0x141684587: mov rsi, rdx
    rsi = v7134;

    // 0x141684598: mov rdi, rsi
    rdi = v7170;

    // 0x1416845a5: mov rdx, r12
    rdx = v7116;

    // 0x1416845b3: mov rcx, rdx
    rcx = v7198;

    // 0x1416845ba: mov rsi, rdx
    rsi = v7198;

    // 0x1416845ce: mov r8, rdi
    r8 = v7174;

    // 0x141684600: mov rcx, r12
    rcx = v7295;

    // 0x141684607: mov rdx, r12
    rdx = v7295;

    // 0x141684634: mov r13, qword ptr [rbp - 0x180]
    r13 = v3742;

    // 0x14168467b: mov rcx, r9
    rcx = v5662;

    // 0x141684682: mov rdx, r14
    rdx = v5651;

    // 0x1416846a7: mov rax, r9
    rax = v5662;

    // 0x1416846ae: mov rcx, r14
    rcx = v5651;

    // 0x141684778: mov rbx, qword ptr [rbp - 0x178]
    rbx = v4564;

    // 0x141684798: mov r15, rbx
    r15 = v7984;

    // 0x1416847f1: mov rdi, r8
    rdi = v8127;

    // 0x141684859: mov rdi, r8
    rdi = v8301;

    // 0x14168486d: or r12, rdi
    r12 = v8314;

    // 0x1416848b5: or r12, rdx
    r12 = v8437;

    // 0x1416848bf: mov rax, rdi
    rax = v8461;

    // 0x1416848d3: or r12, rax
    r12 = v8474;

    // 0x1416848e1: mov rax, r15
    rax = v7991;

    // 0x141684914: or r12, rax
    r12 = v8592;

    // 0x141684917: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6354;

    // 0x14168491d: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v6381;

    // 0x14168492a: mov rcx, rdx
    rcx = v8620;

    // 0x14168493e: or r12, rcx
    r12 = v8633;

    // 0x141684943: mov rcx, rdi
    rcx = v8610;

    // 0x141684957: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6416;

    // 0x141684983: or r12, rax
    r12 = v8753;

    // 0x141684990: mov rdx, r12
    rdx = v8760;

    // 0x14168499a: mov rcx, rdx
    rcx = v8778;

    // 0x1416849a1: mov rsi, rdx
    rsi = v8778;

    // 0x1416849ae: mov r8, rsi
    r8 = v8807;

    // 0x1416849bb: mov rsi, r12
    rsi = v8760;

    // 0x1416849c5: mov rcx, rsi
    rcx = v8827;

    // 0x1416849cc: mov rdi, rsi
    rdi = v8827;

    // 0x141684a08: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7116;

    // 0x141684a13: mov rcx, rdx
    rcx = v8917;

    // 0x141684a1a: mov rsi, rdx
    rsi = v8917;

    // 0x141684a53: mov rdx, r12
    rdx = v8760;

    // 0x141684a5d: mov rcx, rdx
    rcx = v9003;

    // 0x141684a64: mov rsi, rdx
    rsi = v9003;

    // 0x141684a75: mov r9, r8
    r9 = v8856;

    // 0x141684a94: mov r8, rcx
    r8 = v9080;

    // 0x141684aa5: mov rdx, r12
    rdx = v8760;

    // 0x141684aaf: mov rcx, rdx
    rcx = v9106;

    // 0x141684ab6: mov rsi, rdx
    rsi = v9106;

    // 0x141684afb: mov r14, qword ptr [rbp - 0x190]
    r14 = v4103;

    // 0x141684b02: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4124;

    // 0x141684b11: mov r11, qword ptr [rbp - 0x48]
    r11 = v3136;

    // 0x141684b18: sub rsi, rcx
    rsi = v9241;

    // 0x141684b1b: mov rdi, qword ptr [rbp - 0x2d8]
    rdi = v2820;

    // 0x141684b22: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4083;

    // 0x141684b2c: add rdx, rcx
    rdx = v9261;

    // 0x141684b2f: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v3256;

    // 0x141684b36: imul rsi, r10
    rsi = v9249;

    // 0x141684b47: movdqu xmm0, xmmword ptr [rcx + rdx]
    zmm0 = 0xc0262156;

    // 0x141684b56: mov r8, qword ptr [rbp - 0x88]
    r8 = v2822;

    // 0x141684b60: mov r9, qword ptr [rbp - 0x2d0]
    r9 = v2818;

    // 0x141684b86: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2889;

    // 0x141684b90: sub rdx, rsi
    rdx = v9336;

    // 0x141684b96: add rcx, rsi
    rcx = v9352;

    // 0x141684b99: imul rdx, r10
    rdx = v9344;

    // 0x141684bd4: sub rdx, rsi
    rdx = v9422;

    // 0x141684bda: add rcx, rsi
    rcx = v9442;

    // 0x141684bdd: imul rdx, r10
    rdx = v9434;

    // 0x141684c00: mov rcx, r15
    rcx = v9310;

    // 0x141684c18: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3468;

    // 0x141684c1c: sub rsi, rcx
    rsi = v9520;

    // 0x141684c1f: add rcx, qword ptr [rbp - 0x80]
    rcx = v3514;

    // 0x141684c23: imul rsi, r10
    rsi = v9522;

    // 0x141684c27: movdqu xmm1, xmmword ptr [rsi + rcx]
    zmm1 = 0x9ee8e5f8;

    // 0x141684c2c: mov rsi, r15
    rsi = v9310;

    // 0x141684c47: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3651;

    // 0x141684c4b: sub rcx, rsi
    rcx = v9568;

    // 0x141684c4e: add rsi, qword ptr [rbp - 0xb8]
    rsi = v3684;

    // 0x141684c55: imul rcx, r10
    rcx = v9570;

    // 0x141684c79: mov r8, r14
    r8 = v9229;

    // 0x141684c86: sub rcx, r8
    rcx = v9632;

    // 0x141684c89: imul rcx, r10
    rcx = v9640;

    // 0x141684c90: add rdx, r8
    rdx = v9652;

    // 0x141684ca0: mov r11, qword ptr [rbp - 0x30]
    r11 = v3008;

    // 0x141684ca4: mov rsi, r11
    rsi = v9678;

    // 0x141684ca7: xor rsi, r10
    rsi = v9676;

    // 0x141684cae: mov rcx, rsi
    rcx = v9689;

    // 0x141684cb5: mov rax, rsi
    rax = v9689;

    // 0x141684cbc: shr rax, cl
    rax = v9704;

    // 0x141684cdb: mov rsi, r11
    rsi = v9678;

    // 0x141684cde: xor rsi, rdx
    rsi = v9729;

    // 0x141684ce5: mov rcx, rsi
    rcx = v9740;

    // 0x141684cec: mov rdi, rsi
    rdi = v9740;

    // 0x141684cf9: mov r9, rdi
    r9 = v9769;

    // 0x141684d06: mov rdi, r11
    rdi = v9678;

    // 0x141684d09: xor rdi, rsi
    rdi = v9778;

    // 0x141684d10: mov rcx, rdi
    rcx = v9789;

    // 0x141684d17: mov r8, rdi
    r8 = v9789;

    // 0x141684d40: mov r8, rcx
    r8 = v9846;

    // 0x141684d54: mov rsi, r11
    rsi = v9678;

    // 0x141684d57: xor rsi, rdx
    rsi = v9866;

    // 0x141684d5e: mov rcx, rsi
    rcx = v9877;

    // 0x141684d65: mov rdi, rsi
    rdi = v9877;

    // 0x141684db6: mov rdi, r11
    rdi = v9678;

    // 0x141684db9: xor rdi, rsi
    rdi = v9988;

    // 0x141684dc0: mov rcx, rdi
    rcx = v9999;

    // 0x141684dc7: mov r8, rdi
    r8 = v9999;

    // 0x141684df9: mov r9, rax
    r9 = v10070;

    // 0x141684e0a: mov rax, r11
    rax = v9678;

    // 0x141684e0d: xor rax, rsi
    rax = v10090;

    // 0x141684e14: mov rcx, rax
    rcx = v10101;

    // 0x141684e1b: mov rdx, rax
    rdx = v10101;

    // 0x141684e32: mov r8, r11
    r8 = v9678;

    // 0x141684e35: xor r8, rdi
    r8 = v10137;

    // 0x141684e3c: mov rcx, r8
    rcx = v10148;

    // 0x141684e43: mov rax, r8
    rax = v10148;

    // 0x141684e65: mov rdi, r11
    rdi = v9678;

    // 0x141684e68: xor rdi, rsi
    rdi = v10199;

    // 0x141684e6f: mov rcx, rdi
    rcx = v10210;

    // 0x141684e76: mov r8, rdi
    r8 = v10210;

    // 0x141684eb1: mov r8, r11
    r8 = v9678;

    // 0x141684eb4: xor r8, rsi
    r8 = v10282;

    // 0x141684ebb: mov rcx, r8
    rcx = v10293;

    // 0x141684ec2: mov rdi, r8
    rdi = v10293;

    // 0x141684f02: mov rax, rdi
    rax = v10382;

    // 0x141684f09: mov r15, rax
    r15 = v10386;

    // 0x141684f18: mov rax, rdi
    rax = v10382;

    // 0x141684f35: mov rax, r9
    rax = v10406;

    // 0x141684f52: mov rax, rdi
    rax = v10382;

    // 0x141684f6e: mov rax, rdi
    rax = v10382;

    // 0x141684f80: or r15, rax
    r15 = v10557;

    // 0x141684f83: mov rax, rdi
    rax = v10382;

    // 0x141684f97: or r15, rax
    r15 = v10573;

    // 0x141684f9a: mov rax, rdi
    rax = v10382;

    // 0x141684fb9: or r15, rax
    r15 = v10616;

    // 0x141684fd6: or r15, rax
    r15 = v10641;

    // 0x141684fe3: mov rax, r15
    rax = v10657;

    // 0x141684fe6: xor rax, r13
    rax = v10664;

    // 0x141684fed: mov rcx, rax
    rcx = v10675;

    // 0x141684ff4: mov rdx, rax
    rdx = v10675;

    // 0x141684ffb: shr rdx, cl
    rdx = v10690;

    // 0x141685008: mov rsi, r15
    rsi = v10657;

    // 0x14168500b: xor rsi, r8
    rsi = v10704;

    // 0x141685012: mov rcx, rsi
    rcx = v10715;

    // 0x141685019: mov r10, rsi
    r10 = v10715;

    // 0x14168502d: mov r8, r10
    r8 = v10758;

    // 0x141685030: mov r10, rdi
    r10 = v10382;

    // 0x141685042: mov rax, r9
    rax = v10406;

    // 0x141685075: mov rax, rdi
    rax = v10382;

    // 0x141685078: mov r11, rdi
    r11 = v10382;

    // 0x14168509b: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1416850a0: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1416850aa: mov rcx, rdi
    rcx = v10939;

    // 0x1416850b6: mov rax, rsi
    rax = v10950;

    // 0x1416850b9: mov r9, rsi
    r9 = v10950;

    // 0x1416850c5: mov rcx, rsi
    rcx = v10971;

    // 0x1416850cc: or r10, rcx
    r10 = v10975;

    // 0x1416850e1: sub rcx, rbx
    rcx = v11007;

    // 0x1416850ec: mov rcx, r11
    rcx = v10881;

    // 0x14168510f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2822;

    // 0x141685129: mov rcx, rdi
    rcx = v10939;

    // 0x141685130: mov rdx, r9
    rdx = v10954;

    // 0x14168516a: or r10, rax
    r10 = v11213;

    // 0x141685170: mov r8, r9
    r8 = v10954;

    // 0x141685180: mov rcx, rsi
    rcx = v11264;

    // 0x141685194: or r10, rcx
    r10 = v11268;

    // 0x1416851d9: or r10, rax
    r10 = v11395;

    // 0x1416851dc: mov rcx, r9
    rcx = v10954;

    // 0x1416851e3: mov rax, rdi
    rax = v10939;

    // 0x1416851f2: mov rcx, r9
    rcx = v11446;

    // 0x141685206: or r10, rcx
    r10 = v11450;

    // 0x141685210: mov rcx, r8
    rcx = v11238;

    // 0x141685217: mov rsi, rdi
    rsi = v10939;

    // 0x141685252: or r10, rax
    r10 = v11584;

    // 0x141685259: mov rcx, rdi
    rcx = v10939;

    // 0x141685260: mov rax, r8
    rax = v11238;

    // 0x14168526c: mov rcx, rsi
    rcx = v11644;

    // 0x141685280: or r10, rcx
    r10 = v11648;

    // 0x141685287: mov rcx, rdi
    rcx = v10939;

    // 0x14168528e: mov rdx, r8
    rdx = v11238;

    // 0x141685291: mov rdi, r8
    rdi = v11238;

    // 0x1416852c8: or r10, rax
    r10 = v11777;

    // 0x1416852d5: mov rdx, r10
    rdx = v11793;

    // 0x1416852d8: xor rdx, rax
    rdx = v11800;

    // 0x1416852df: mov rcx, rdx
    rcx = v11811;

    // 0x1416852e6: mov rsi, rdx
    rsi = v11811;

    // 0x1416852f7: mov r8, rsi
    r8 = v11847;

    // 0x141685304: mov rdx, r10
    rdx = v11793;

    // 0x141685307: xor rdx, rax
    rdx = v11853;

    // 0x14168530e: mov rcx, rdx
    rcx = v11864;

    // 0x141685315: mov rsi, rdx
    rsi = v11864;

    // 0x141685343: mov r9, qword ptr [rbp - 0x30]
    r9 = v10406;

    // 0x141685450: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10939;

    // 0x1416854bf: mov rcx, r13
    rcx = v12617;

    // 0x1416854c6: or r8, rcx
    r8 = v12582;

    // 0x1416854d0: mov rcx, rdi
    rcx = v11697;

    // 0x1416854d7: mov r9, rsi
    r9 = v12429;

    // 0x141685512: or r8, rax
    r8 = v12755;

    // 0x14168552c: mov rcx, r9
    rcx = v12806;

    // 0x141685540: or r8, rcx
    r8 = v12819;

    // 0x141685584: or r8, rax
    r8 = v12946;

    // 0x141685587: mov rcx, r11
    rcx = v12255;

    // 0x14168558e: mov rax, rbx
    rax = v12244;

    // 0x14168559a: mov rcx, rdi
    rcx = v12986;

    // 0x1416855ae: or r8, rcx
    r8 = v12999;

    // 0x1416855b5: mov rcx, r11
    rcx = v12255;

    // 0x1416855bc: mov rdx, rbx
    rdx = v12244;

    // 0x1416855f6: or r8, rax
    r8 = v13126;

    // 0x1416855f9: mov rsi, rbx
    rsi = v12244;

    // 0x141685604: mov rax, rbx
    rax = v13152;

    // 0x141685629: mov rdi, rsi
    rdi = v13140;

    // 0x14168566c: mov rdx, r8
    rdx = v13310;

    // 0x141685676: mov rcx, rdx
    rcx = v13328;

    // 0x14168567d: mov r14, rdx
    r14 = v13328;

    // 0x141685691: mov rsi, r8
    rsi = v13310;

    // 0x14168569b: mov rcx, rsi
    rcx = v13368;

    // 0x1416856a2: mov r9, rsi
    r9 = v13368;

    // 0x1416856c4: mov rax, r11
    rax = v12255;

    // 0x1416856cb: mov rdx, rdi
    rdx = v13207;

    // 0x1416856d9: mov rcx, r11
    rcx = v12255;

    // 0x1416856e0: mov rsi, rdi
    rsi = v13207;

    // 0x1416856fc: mov rbx, rdi
    rbx = v13207;

    // 0x141685727: mov rcx, rbx
    rcx = v13557;

    // 0x14168572e: mov rsi, r11
    rsi = v12255;

    // 0x141685764: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10406;

    // 0x14168582b: mov rax, r11
    rax = v12255;

    // 0x141685839: mov rcx, rbx
    rcx = v13557;

    // 0x141685845: mov rax, rsi
    rax = v14129;

    // 0x14168584c: or rdi, rax
    rdi = v14085;

    // 0x141685854: mov rax, r11
    rax = v12255;

    // 0x141685891: or rdi, rax
    rdi = v14238;

    // 0x141685894: mov r13, qword ptr [rbp - 0xa8]
    r13 = v11697;

    // 0x14168589b: mov rax, r13
    rax = v14272;

    // 0x1416858a2: mov r14, qword ptr [rbp - 0x20]
    r14 = v10939;

    // 0x1416858a6: mov rcx, r14
    rcx = v14283;

    // 0x1416858b2: mov rax, rsi
    rax = v14302;

    // 0x1416858c6: or rdi, rax
    rdi = v14315;

    // 0x1416858ce: mov rax, r13
    rax = v14272;

    // 0x1416858d5: mov rdx, r14
    rdx = v14283;

    // 0x14168590e: or rdi, rax
    rdi = v14422;

    // 0x141685916: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10406;

    // 0x14168591f: mov rax, rsi
    rax = v14470;

    // 0x141685933: or rdi, rax
    rdi = v14483;

    // 0x141685975: or rdi, rax
    rdi = v14588;

    // 0x141685978: mov rax, r11
    rax = v12255;

    // 0x14168597f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13557;

    // 0x141685986: mov rcx, rdx
    rcx = v14631;

    // 0x141685992: mov rax, rsi
    rax = v14650;

    // 0x1416859a6: or rdi, rax
    rdi = v14663;

    // 0x1416859f0: or rdi, rax
    rdi = v14770;

    // 0x1416859fd: mov rdx, rdi
    rdx = v14797;

    // 0x141685a07: mov rcx, rdx
    rcx = v14815;

    // 0x141685a0e: mov rbx, rdx
    rbx = v14815;

    // 0x141685a15: shr rbx, cl
    rbx = v14830;

    // 0x141685a25: mov r11, rdi
    r11 = v14797;

    // 0x141685a2f: mov rcx, r11
    rcx = v14862;

    // 0x141685a36: mov rdx, r11
    rdx = v14862;

    // 0x141685a65: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11017;

    // 0x141685a69: add rcx, qword ptr [rbp - 0x140]
    rcx = v10349;

    // 0x141685a74: mov rax, qword ptr [rbp - 0xb8]
    rax = v11067;

    // 0x141685a7b: sub rax, rcx
    rax = v14975;

    // 0x141685a88: mov r9, r15
    r9 = v10657;

    // 0x141685a8b: xor r9, r14
    r9 = v14985;

    // 0x141685a92: mov rcx, r9
    rcx = v14996;

    // 0x141685a99: mov r11, r9
    r11 = v14996;

    // 0x141685abe: mov rsi, qword ptr [rbp - 0x148]
    rsi = v11052;

    // 0x141685ae2: mov r9, r15
    r9 = v10657;

    // 0x141685ae5: xor r9, rax
    r9 = v15086;

    // 0x141685aec: mov rcx, r9
    rcx = v15097;

    // 0x141685af3: mov r11, r9
    r11 = v15097;

    // 0x141685b2c: xor r15, rax
    r15 = v15172;

    // 0x141685b33: mov rcx, r15
    rcx = v15181;

    // 0x141685b3a: mov r9, r15
    r9 = v15181;

    // 0x141685b7c: mov r9, r10
    r9 = v11793;

    // 0x141685b7f: xor r9, r15
    r9 = v15269;

    // 0x141685b86: mov rcx, r9
    rcx = v15280;

    // 0x141685b8d: mov rbx, r9
    rbx = v15280;

    // 0x141685ba7: mov rsi, qword ptr [rbp - 0x138]
    rsi = v11900;

    // 0x141685bd6: mov r9, r10
    r9 = v11793;

    // 0x141685bd9: xor r9, rax
    r9 = v15373;

    // 0x141685be0: mov rcx, r9
    rcx = v15384;

    // 0x141685be7: mov rbx, r9
    rbx = v15384;

    // 0x141685c23: xor r10, rax
    r10 = v15466;

    // 0x141685c2a: mov rcx, r10
    rcx = v15475;

    // 0x141685c31: mov rbx, r10
    rbx = v15475;

    // 0x141685c69: mov rbx, rdi
    rbx = v14797;

    // 0x141685c73: mov rcx, rbx
    rcx = v15561;

    // 0x141685c7a: mov r10, rbx
    r10 = v15561;

    // 0x141685cbb: mov r10, r8
    r10 = v13310;

    // 0x141685cc5: mov rcx, r10
    rcx = v15663;

    // 0x141685ccc: mov r15, r10
    r15 = v15663;

    // 0x141685ce0: mov r9, qword ptr [rbp - 0xc0]
    r9 = v13404;

    // 0x141685d0a: mov rax, r8
    rax = v13310;

    // 0x141685d14: mov rcx, rax
    rcx = v15760;

    // 0x141685d1b: mov r10, rax
    r10 = v15760;

    // 0x141685d2f: mov rsi, r9
    rsi = v15710;

    // 0x141685d57: mov rax, rdi
    rax = v14797;

    // 0x141685d61: mov rcx, rax
    rcx = v15846;

    // 0x141685d68: mov r10, rax
    r10 = v15846;

    // 0x141685da8: mov rcx, rdi
    rcx = v15928;

    // 0x141685daf: mov r10, rdi
    r10 = v15928;

    // 0x141685def: mov rcx, r8
    rcx = v16010;

    // 0x141685df6: mov rdi, r8
    rdi = v16010;

    // 0x141685dfd: shr rdi, cl
    rdi = v16025;

    // 0x141685e2f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4032;

    // 0x141685e36: xor rsi, rax
    rsi = v16083;

    // 0x141685e3d: mov rcx, rsi
    rcx = v16094;

    // 0x141685e44: mov rdx, rsi
    rdx = v16094;

    // 0x141685e6d: mov rdi, qword ptr [rbp - 0x160]
    rdi = v5300;

    // 0x141685e74: xor rdi, rsi
    rdi = v16152;

    // 0x141685e7b: mov rcx, rdi
    rcx = v16163;

    // 0x141685e82: mov rax, rdi
    rax = v16163;

    // 0x141685ea4: mov rcx, r12
    rcx = v16212;

    // 0x141685eab: mov r14, r12
    r14 = v16212;

    // 0x141685ec6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7116;

    // 0x141685ed1: mov rcx, rsi
    rcx = v16259;

    // 0x141685ed8: mov r10, rsi
    r10 = v16259;

    // 0x141685f14: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15736;

    // 0x141685f33: mov rax, qword ptr [rbp - 0x20]
    rax = v15042;

    // 0x141685f3b: mov rcx, rdx
    rcx = v16134;

    // 0x141685f3e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14956;

    // 0x141685f42: sub rcx, rdx
    rcx = v16427;

    // 0x141685f48: sub rcx, rax
    rcx = v16439;

    // 0x141685f4b: mov rsi, rax
    rsi = v16423;

    // 0x141685f7a: mov r8, rdi
    r8 = v16511;

    // 0x141685f80: sub r8, rax
    r8 = v16515;

    // 0x141685f8d: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2805;

    // 0x141685f94: mov r12, r15
    r12 = v16533;

    // 0x141685f97: xor r12, r14
    r12 = t2;

    // 0x141685f9a: imul r12, r14
    r12 = t3;

    // 0x141685f9e: mov rcx, r12
    rcx = v16544;

    // 0x141685fa1: shr rcx, 0x3c
    rcx = t4;

    // 0x141685fa5: mov rbx, r12
    rbx = v16544;

    // 0x141685fa8: shr rbx, 0x20
    rbx = t5;

    // 0x141685fac: shr rbx, cl
    rbx = t6;

    // 0x141685fb9: add r10, r8
    r10 = v16573;

    // 0x141685fbc: xor rbx, r12
    rbx = t7;

    // 0x141685fbf: imul rbx, r14
    rbx = t8;

    // 0x141685fcd: mov r14, r15
    r14 = v16533;

    // 0x141685fd0: xor r14, r8
    r14 = t9;

    // 0x141685fd3: imul r14, r8
    r14 = t10;

    // 0x141685fd7: mov rcx, r14
    rcx = v16605;

    // 0x141685fda: shr rcx, 0x3c
    rcx = t11;

    // 0x141685fde: mov r12, r14
    r12 = v16605;

    // 0x141685fe1: shr r12, 0x20
    r12 = t12;

    // 0x141685fe5: shr r12, cl
    r12 = t13;

    // 0x141685fe8: xor r12, r14
    r12 = t14;

    // 0x141685feb: imul r12, r8
    r12 = t15;

    // 0x141685fef: mov r11, qword ptr [rbp - 0x88]
    r11 = v2822;

    // 0x14168600b: xor r12, rbx
    r12 = t16;

    // 0x14168601b: sete r9b
    r9 = t17;

    // 0x141686030: mov r14, r15
    r14 = v16533;

    // 0x141686033: xor r14, r8
    r14 = t18;

    // 0x141686036: imul r14, r8
    r14 = t19;

    // 0x14168603a: mov rcx, r14
    rcx = v16707;

    // 0x14168603d: shr rcx, 0x3c
    rcx = t20;

    // 0x141686041: mov r12, r14
    r12 = v16707;

    // 0x141686044: shr r12, 0x20
    r12 = t21;

    // 0x141686048: shr r12, cl
    r12 = t22;

    // 0x14168604b: xor r12, r14
    r12 = t23;

    // 0x14168604e: imul r12, r8
    r12 = t24;

    // 0x141686052: xor r12, rbx
    r12 = t25;

    // 0x141686062: sete sil
    rsi = t26;

    // 0x141686077: mov r14, r15
    r14 = v16533;

    // 0x14168607a: xor r14, r8
    r14 = t27;

    // 0x14168607d: imul r14, r8
    r14 = t28;

    // 0x141686081: mov rcx, r14
    rcx = v16781;

    // 0x141686084: shr rcx, 0x3c
    rcx = t29;

    // 0x141686088: mov r12, r14
    r12 = v16781;

    // 0x14168608b: shr r12, 0x20
    r12 = t30;

    // 0x14168608f: shr r12, cl
    r12 = t31;

    // 0x141686092: xor r12, r14
    r12 = t32;

    // 0x141686095: imul r12, r8
    r12 = t33;

    // 0x141686099: xor r12, rbx
    r12 = t34;

    // 0x1416860a9: sete dl
    rdx = t35;

    // 0x1416860bc: mov r14, r15
    r14 = v16533;

    // 0x1416860bf: xor r14, r8
    r14 = t36;

    // 0x1416860c2: imul r14, r8
    r14 = t37;

    // 0x1416860c6: mov rcx, r14
    rcx = v16855;

    // 0x1416860c9: shr rcx, 0x3c
    rcx = t38;

    // 0x1416860cd: mov r12, r14
    r12 = v16855;

    // 0x1416860d0: shr r12, 0x20
    r12 = t39;

    // 0x1416860d4: shr r12, cl
    r12 = t40;

    // 0x1416860d7: xor r12, r14
    r12 = t41;

    // 0x1416860da: imul r12, r8
    r12 = t42;

    // 0x1416860de: xor r12, rbx
    r12 = t43;

    // 0x1416860e8: mov rcx, r12
    rcx = v16895;

    // 0x1416860eb: sub rcx, rdi
    rcx = v16913;

    // 0x1416860ee: sub rcx, rax
    rcx = v16915;

    // 0x1416860f1: sub rcx, r10
    rcx = v16923;

    // 0x1416860fe: add rdi, rcx
    rdi = t44;

    // 0x141686101: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14956;

    // 0x141686105: add rcx, qword ptr [rbp - 0x2e0]
    rcx = v2792;

    // 0x14168610c: add rcx, qword ptr [rbp - 0x20]
    rcx = v16951;

    // 0x141686110: add rcx, rax
    rcx = v16959;

    // 0x141686113: add rcx, r10
    rcx = v16967;

    // 0x141686116: mov rax, rcx
    rax = v16975;

    // 0x141686126: and sil, r9b
    rsi = t45;

    // 0x141686129: and sil, dl
    rsi = t46;

    // 0x14168612c: movzx eax, sil
    rax = t47;

    // 0x141686137: mov r13, rax
    r13 = v17013;

    // 0x141686141: add rcx, rdi
    rcx = v16987;

    // 0x14168614e: mov r12, qword ptr [rbp - 0x2b8]
    r12 = v3034;

    // 0x141686155: mov r14d, r12d
    r14 = t48;

    // 0x141686158: and r14d, r8d
    r14 = t49;

    // 0x14168615b: mov eax, r12d
    rax = t50;

    // 0x14168615e: and eax, 0x453916f
    rax = t51;

    // 0x141686163: add eax, eax
    rax = t52;

    // 0x141686165: lea esi, [r12 + 0xc53916f]
    rsi = t53;

    // 0x14168616d: and esi, r8d
    rsi = t54;

    // 0x141686170: neg eax
    rax = t55;

    // 0x141686172: lea ecx, [r12 + rax]
    rcx = t56;

    // 0x141686176: add ecx, 0xc53916f
    rcx = t57;

    // 0x14168617c: and ecx, r8d
    rcx = t58;

    // 0x14168617f: mov rdi, r12
    rdi = v17058;

    // 0x141686182: shr rdi, 0x1c
    rdi = t59;

    // 0x141686186: mov ebx, edi
    rbx = t60;

    // 0x141686188: and ebx, r8d
    rbx = t61;

    // 0x14168618b: mov r10, r12
    r10 = v17058;

    // 0x14168618e: shr r10, 0x1b
    r10 = t62;

    // 0x141686192: and r10d, 0xc2865ed
    r10 = t63;

    // 0x14168619d: seta al
    rax = t64;

    // 0x1416861a3: adc edi, 0x61432f6
    rdi = t65;

    // 0x1416861a9: mov esi, edi
    rsi = t65;

    // 0x1416861ab: sub esi, r10d
    rsi = t66;

    // 0x1416861ae: sub esi, eax
    rsi = t67;

    // 0x1416861b0: mov r14d, esi
    r14 = t67;

    // 0x1416861b3: shl rsi, 0x1c
    rsi = t68;

    // 0x1416861b7: or rcx, rsi
    rcx = t69;

    // 0x1416861ba: and r14d, r8d
    r14 = t70;

    // 0x1416861bd: and edi, r8d
    rdi = t71;

    // 0x1416861c0: mov rsi, r12
    rsi = v17058;

    // 0x1416861c3: mov r8, r12
    r8 = v17058;

    // 0x1416861c6: shr r8, 0x38
    r8 = t72;

    // 0x1416861ca: shr rsi, 0x37
    rsi = t73;

    // 0x1416861ce: and sil, 0xf6
    rsi = t74;

    // 0x1416861e0: seta r14b
    r14 = t75;

    // 0x1416861e4: add r10d, eax
    r10 = t76;

    // 0x1416861e7: neg r10d
    r10 = t77;

    // 0x1416861f1: sete r10b
    r10 = t78;

    // 0x1416861f5: and al, r10b
    rax = t79;

    // 0x1416861f8: or al, r14b
    rax = t80;

    // 0x1416861fb: or al, sil
    rax = t81;

    // 0x1416861fe: mul r12b
    rax = t82;

    // 0x141686203: adc al, r8b
    rax = t83;

    // 0x141686206: add al, 0x7b
    rax = t84;

    // 0x141686208: movzx eax, al
    rax = t85;

    // 0x14168620b: shl rax, 0x38
    rax = t86;

    // 0x141686219: and rcx, rdx
    rcx = t87;

    // 0x14168621c: or rcx, rax
    rcx = t88;

    // 0x14168621f: mov rax, rcx
    rax = v17402;

    // 0x141686235: add rsi, rcx
    rsi = v17402;

    // 0x141686238: sub r15, rcx
    r15 = t89;

    // 0x141686249: add rdx, r15
    rdx = v17429;

    // 0x14168624c: or r13, qword ptr [rbp - 0x70]
    r13 = v16651;

    // 0x141686254: mov rax, qword ptr [rbp - 0x30]
    rax = v16386;

    // 0x141686258: or rax, qword ptr [rbp - 0x68]
    rax = v16489;

    // 0x141686260: or r13, qword ptr [rbp - 0x80]
    r13 = v10989;

    // 0x141686264: or r13, rax
    r13 = v17471;

    // 0x141686272: add rdx, rsi
    rdx = v17421;

    // 0x1416862c8: mov rax, qword ptr [rbp - 0x10]
    rax = v15736;

    // 0x1416862d4: mov rax, qword ptr [rbp - 0x2e8]
    rax = v14595;

    // 0x1416862f1: mov rdi, rax
    rdi = v17660;

    // 0x1416862f4: xor rdi, rsi
    rdi = v17662;

    // 0x1416862fb: mov rcx, rdi
    rcx = v17673;

    // 0x141686302: mov rdx, rdi
    rdx = v17673;

    // 0x141686319: mov r9, rax
    r9 = v17660;

    // 0x14168631c: xor r9, r8
    r9 = v17709;

    // 0x141686323: mov rcx, r9
    rcx = v17720;

    // 0x14168632a: mov rdi, r9
    rdi = v17720;

    // 0x141686342: mov r8, rax
    r8 = v17660;

    // 0x14168634f: xor r8, r10
    r8 = v17773;

    // 0x141686356: mov rcx, r8
    rcx = v17782;

    // 0x14168635d: mov rsi, r8
    rsi = v17782;

    // 0x141686388: xor rax, r8
    rax = v17838;

    // 0x14168638f: mov rcx, rax
    rcx = v17847;

    // 0x141686396: mov rdi, rax
    rdi = v17847;

    // 0x1416863ad: or rcx, r9
    rcx = v17813;

    // 0x1416863c7: or rax, rcx
    rax = v17885;

    // 0x1416863e9: mov r8, rdx
    r8 = v17945;

    // 0x1416863ec: xor r8, rdi
    r8 = v17947;

    // 0x1416863f3: mov rcx, r8
    rcx = v17958;

    // 0x1416863fa: mov rsi, r8
    rsi = v17958;

    // 0x141686401: shr rsi, cl
    rsi = v17973;

    // 0x141686415: mov r8, rdx
    r8 = v17945;

    // 0x141686418: xor r8, rdi
    r8 = v17998;

    // 0x14168641f: mov rcx, r8
    rcx = v18009;

    // 0x141686426: mov r9, r8
    r9 = v18009;

    // 0x141686451: mov r9, rdx
    r9 = v17945;

    // 0x141686454: xor r9, r8
    r9 = v18065;

    // 0x14168645b: mov rcx, r9
    rcx = v18076;

    // 0x141686462: mov r10, r9
    r10 = v18076;

    // 0x14168648d: xor rdx, r9
    rdx = v18132;

    // 0x141686494: mov rcx, rdx
    rcx = v18141;

    // 0x14168649b: mov r10, rdx
    r10 = v18141;

    // 0x1416864a5: or r8, rdi
    r8 = v18058;

    // 0x1416864c3: or rcx, r8
    rcx = v18170;

    // 0x1416864ee: mov r9, rax
    r9 = v18262;

    // 0x1416864f1: xor r9, r8
    r9 = v18264;

    // 0x1416864f8: mov rcx, r9
    rcx = v18275;

    // 0x1416864ff: mov rdi, r9
    rdi = v18275;

    // 0x141686513: mov r11, rax
    r11 = v18262;

    // 0x141686516: xor r11, r10
    r11 = v18304;

    // 0x14168651d: mov rcx, r11
    rcx = v18315;

    // 0x141686524: mov rsi, r11
    rsi = v18315;

    // 0x141686556: mov r9, rax
    r9 = v18262;

    // 0x141686559: xor r9, rdi
    r9 = v18382;

    // 0x141686560: mov rcx, r9
    rcx = v18393;

    // 0x141686567: mov r10, r9
    r10 = v18393;

    // 0x141686588: or rdi, r8
    rdi = v18375;

    // 0x141686595: xor rax, r8
    rax = v18456;

    // 0x14168659c: mov rcx, rax
    rcx = v18465;

    // 0x1416865a3: mov r9, rax
    r9 = v18465;

    // 0x1416865c6: or rax, rdi
    rax = v18449;

    // 0x1416865cc: mov r12d, 0xffff
    r12 = 0xffff;

    // 0x1416865d5: mov r11, qword ptr [rbp - 0x2f8]
    r11 = v12120;

    // 0x1416865dc: mov rax, r11
    rax = v18546;

    // 0x1416865e9: xor rax, rdi
    rax = v18550;

    // 0x1416865f0: mov rcx, rax
    rcx = v18559;

    // 0x1416865f7: mov rsi, rax
    rsi = v18559;

    // 0x1416865fe: shr rsi, cl
    rsi = v18574;

    // 0x141686617: mov rdi, r11
    rdi = v18546;

    // 0x14168661a: xor rdi, r8
    rdi = v18614;

    // 0x141686621: mov rcx, rdi
    rcx = v18625;

    // 0x141686628: mov rax, rdi
    rax = v18625;

    // 0x141686646: mov r9, r11
    r9 = v18546;

    // 0x141686649: xor r9, r8
    r9 = v18672;

    // 0x141686650: mov rcx, r9
    rcx = v18683;

    // 0x141686657: mov rdi, r9
    rdi = v18683;

    // 0x141686682: mov r9, r11
    r9 = v18546;

    // 0x141686685: xor r9, rsi
    r9 = v18739;

    // 0x14168668c: mov rcx, r9
    rcx = v18750;

    // 0x141686693: mov r8, r9
    r8 = v18750;

    // 0x14168669a: shr r8, cl
    r8 = v18765;

    // 0x1416866aa: or rcx, r10
    rcx = v18714;

    // 0x1416866c6: or rax, rcx
    rax = v18788;

    // 0x1416866da: mov rbx, qword ptr [rbp - 0x320]
    rbx = v10838;

    // 0x1416866ee: mov r8, rbx
    r8 = v18851;

    // 0x1416866f1: xor r8, rdi
    r8 = v18858;

    // 0x1416866f8: mov rcx, r8
    rcx = v18869;

    // 0x1416866ff: mov rax, r8
    rax = v18869;

    // 0x14168671f: mov r8, rbx
    r8 = v18851;

    // 0x141686722: xor r8, rsi
    r8 = v18924;

    // 0x141686729: mov rcx, r8
    rcx = v18935;

    // 0x141686730: mov rdi, r8
    rdi = v18935;

    // 0x14168674e: mov r9, rbx
    r9 = v18851;

    // 0x141686751: xor r9, r8
    r9 = v18982;

    // 0x141686758: mov rcx, r9
    rcx = v18993;

    // 0x14168675f: mov rsi, r9
    rsi = v18993;

    // 0x14168678a: mov r9, rbx
    r9 = v18851;

    // 0x14168678d: xor r9, rdi
    r9 = v19049;

    // 0x141686794: mov rcx, r9
    rcx = v19060;

    // 0x14168679b: mov r8, r9
    r8 = v19060;

    // 0x1416867b2: or rcx, r10
    rcx = v19024;

    // 0x1416867ce: or rsi, rcx
    rsi = v19098;

    // 0x1416867d6: mov rcx, qword ptr [rbp - 0x328]
    rcx = v10453;

    // 0x1416867ef: mov r8, rcx
    r8 = v19158;

    // 0x1416867f2: mov r11, rcx
    r11 = v19158;

    // 0x1416867f5: xor r8, rdi
    r8 = v19167;

    // 0x1416867fc: mov rcx, r8
    rcx = v19180;

    // 0x141686803: mov rsi, r8
    rsi = v19180;

    // 0x141686825: mov r8, r11
    r8 = v19171;

    // 0x141686828: xor r8, rdi
    r8 = v19234;

    // 0x14168682f: mov rcx, r8
    rcx = v19245;

    // 0x141686836: mov rax, r8
    rax = v19245;

    // 0x141686854: mov r9, r11
    r9 = v19171;

    // 0x141686857: xor r9, r8
    r9 = v19292;

    // 0x14168685e: mov rcx, r9
    rcx = v19303;

    // 0x141686865: mov rdi, r9
    rdi = v19303;

    // 0x14168686c: shr rdi, cl
    rdi = v19318;

    // 0x141686890: mov r9, r11
    r9 = v19171;

    // 0x141686893: xor r9, rsi
    r9 = v19359;

    // 0x14168689a: mov rcx, r9
    rcx = v19370;

    // 0x1416868a1: mov r8, r9
    r8 = v19370;

    // 0x1416868b8: or rcx, r10
    rcx = v19334;

    // 0x1416868d4: or rax, rcx
    rax = v19408;

    // 0x1416868eb: and rdx, r13
    rdx = v19473;

    // 0x1416868f1: mov r10, qword ptr [rbp - 0x330]
    r10 = v10797;

    // 0x141686905: mov rdi, r10
    rdi = v19491;

    // 0x141686908: xor rdi, rsi
    rdi = v19498;

    // 0x14168690f: mov rcx, rdi
    rcx = v19509;

    // 0x141686916: mov rax, rdi
    rax = v19509;

    // 0x14168692d: mov r8, r10
    r8 = v19491;

    // 0x141686930: xor r8, r11
    r8 = v19545;

    // 0x141686937: mov rcx, r8
    rcx = v19556;

    // 0x14168693e: mov rdi, r8
    rdi = v19556;

    // 0x141686960: mov r8, r10
    r8 = v19491;

    // 0x141686963: xor r8, rsi
    r8 = v19607;

    // 0x14168696a: mov rcx, r8
    rcx = v19618;

    // 0x141686971: mov r9, r8
    r9 = v19618;

    // 0x14168699f: or rsi, rcx
    rsi = v19649;

    // 0x1416869ac: mov r9, r10
    r9 = v19491;

    // 0x1416869af: xor r9, rdi
    r9 = v19690;

    // 0x1416869b6: mov rcx, r9
    rcx = v19701;

    // 0x1416869bd: mov r8, r9
    r8 = v19701;

    // 0x1416869e0: or rax, rsi
    rax = v19683;

    // 0x1416869ee: movabs r15, 0xffffffffffff
    r15 = 0xffffffffffff;

    // 0x1416869f8: and rdx, r15
    rdx = v19790;

    // 0x1416869fe: mov rax, qword ptr [rbp - 0x300]
    rax = v13283;

    // 0x141686a1b: mov rsi, rax
    rsi = v19823;

    // 0x141686a25: mov rcx, rsi
    rcx = v19836;

    // 0x141686a2c: mov rdi, rsi
    rdi = v19836;

    // 0x141686a43: mov r10, rax
    r10 = v19823;

    // 0x141686a4d: mov rcx, r10
    rcx = v19883;

    // 0x141686a54: mov rsi, r10
    rsi = v19883;

    // 0x141686a6c: mov r9, rax
    r9 = v19823;

    // 0x141686a76: mov rcx, r9
    rcx = v19943;

    // 0x141686a7d: mov r8, r9
    r8 = v19943;

    // 0x141686aaf: mov rcx, rax
    rcx = v20008;

    // 0x141686ab6: mov r9, rax
    r9 = v20008;

    // 0x141686b09: mov r9, rsi
    r9 = v20106;

    // 0x141686b13: mov rcx, r9
    rcx = v20119;

    // 0x141686b1a: mov rdi, r9
    rdi = v20119;

    // 0x141686b21: shr rdi, cl
    rdi = v20134;

    // 0x141686b2e: mov r11, rsi
    r11 = v20106;

    // 0x141686b38: mov rcx, r11
    rcx = v20159;

    // 0x141686b3f: mov r14, r11
    r14 = v20159;

    // 0x141686b46: shr r14, cl
    r14 = v20174;

    // 0x141686b71: mov r10, rsi
    r10 = v20106;

    // 0x141686b7b: mov rcx, r10
    rcx = v20237;

    // 0x141686b82: mov r11, r10
    r11 = v20237;

    // 0x141686bb7: mov rcx, rsi
    rcx = v20309;

    // 0x141686bbe: mov r10, rsi
    r10 = v20309;

    // 0x141686c01: mov r9, rsi
    r9 = v20413;

    // 0x141686c15: mov rcx, r9
    rcx = v20426;

    // 0x141686c1c: mov rdi, r9
    rdi = v20426;

    // 0x141686c3e: mov r9, rsi
    r9 = v20413;

    // 0x141686c48: mov rcx, r9
    rcx = v20487;

    // 0x141686c4f: mov rax, r9
    rax = v20487;

    // 0x141686c6d: mov r10, rsi
    r10 = v20413;

    // 0x141686c77: mov rcx, r10
    rcx = v20545;

    // 0x141686c7e: mov r8, r10
    r8 = v20545;

    // 0x141686cb0: mov rcx, rsi
    rcx = v20610;

    // 0x141686cb7: mov r9, rsi
    r9 = v20610;

    // 0x141686d16: mov r9, rax
    r9 = v20737;

    // 0x141686d20: mov rcx, r9
    rcx = v20750;

    // 0x141686d27: mov rdi, r9
    rdi = v20750;

    // 0x141686d3b: mov r11, rax
    r11 = v20737;

    // 0x141686d45: mov rcx, r11
    rcx = v20790;

    // 0x141686d4c: mov rsi, r11
    rsi = v20790;

    // 0x141686d7e: mov rdi, rax
    rdi = v20737;

    // 0x141686d88: mov rcx, rdi
    rcx = v20868;

    // 0x141686d8f: mov r9, rdi
    r9 = v20868;

    // 0x141686dc4: mov rcx, rax
    rcx = v20940;

    // 0x141686dcb: mov r9, rax
    r9 = v20940;

    // 0x141686df5: mov rax, qword ptr [rbp - 0x310]
    rax = v14245;

    // 0x141686e05: mov rcx, rax
    rcx = v21021;

    // 0x141686e1d: mov r9, rax
    r9 = v21040;

    // 0x141686e20: xor r9, r8
    r9 = v21042;

    // 0x141686e27: mov rcx, r9
    rcx = v21053;

    // 0x141686e2e: mov rdi, r9
    rdi = v21053;

    // 0x141686e4f: mov r9, rax
    r9 = v21040;

    // 0x141686e52: xor r9, r8
    r9 = v21108;

    // 0x141686e59: mov rcx, r9
    rcx = v21119;

    // 0x141686e60: mov rsi, r9
    rsi = v21119;

    // 0x141686e7e: mov r10, rax
    r10 = v21040;

    // 0x141686e81: xor r10, r9
    r10 = v21166;

    // 0x141686e88: mov rcx, r10
    rcx = v21177;

    // 0x141686e8f: mov r8, r10
    r8 = v21177;

    // 0x141686eba: xor rax, rdi
    rax = v21233;

    // 0x141686ec1: mov rcx, rax
    rcx = v21242;

    // 0x141686ec8: mov r9, rax
    r9 = v21242;

    // 0x141686edf: or rcx, r11
    rcx = v21208;

    // 0x141686efb: or rax, rcx
    rax = v21280;

    // 0x141686f08: or r14, rsi
    r14 = v21338;

    // 0x141686f0b: mov rax, qword ptr [rbp - 0x340]
    rax = v13104;

    // 0x141686f28: mov r9, rax
    r9 = v21369;

    // 0x141686f2b: xor r9, r8
    r9 = v21371;

    // 0x141686f32: mov rcx, r9
    rcx = v21382;

    // 0x141686f39: mov rdi, r9
    rdi = v21382;

    // 0x141686f4d: mov r11, rax
    r11 = v21369;

    // 0x141686f50: xor r11, r10
    r11 = v21411;

    // 0x141686f57: mov rcx, r11
    rcx = v21422;

    // 0x141686f5e: mov rsi, r11
    rsi = v21422;

    // 0x141686f90: mov rdi, rax
    rdi = v21369;

    // 0x141686f93: xor rdi, r10
    rdi = v21489;

    // 0x141686f9a: mov rcx, rdi
    rcx = v21500;

    // 0x141686fa1: mov r9, rdi
    r9 = v21500;

    // 0x141686fc2: or rdi, r8
    rdi = v21482;

    // 0x141686fcf: xor rax, r8
    rax = v21563;

    // 0x141686fd6: mov rcx, rax
    rcx = v21572;

    // 0x141686fdd: mov r9, rax
    r9 = v21572;

    // 0x141687000: or rax, rdi
    rax = v21556;

    // 0x14168701c: mov r11, qword ptr [rbp - 0x338]
    r11 = v13611;

    // 0x141687023: mov rdi, r11
    rdi = v21675;

    // 0x141687026: xor rdi, rsi
    rdi = v21673;

    // 0x14168702d: mov rcx, rdi
    rcx = v21686;

    // 0x141687034: mov rax, rdi
    rax = v21686;

    // 0x141687048: mov r9, r11
    r9 = v21675;

    // 0x14168704b: xor r9, r8
    r9 = v21715;

    // 0x141687052: mov rcx, r9
    rcx = v21726;

    // 0x141687059: mov r10, r9
    r10 = v21726;

    // 0x14168708b: mov r8, r11
    r8 = v21675;

    // 0x14168708e: xor r8, rdi
    r8 = v21793;

    // 0x141687095: mov rcx, r8
    rcx = v21804;

    // 0x14168709c: mov r9, r8
    r9 = v21804;

    // 0x1416870bd: or rdi, rsi
    rdi = v21786;

    // 0x1416870ca: mov r9, r11
    r9 = v21675;

    // 0x1416870cd: xor r9, rsi
    r9 = v21867;

    // 0x1416870d4: mov rcx, r9
    rcx = v21878;

    // 0x1416870db: mov r8, r9
    r8 = v21878;

    // 0x1416870fe: or rax, rdi
    rax = v21860;

    // 0x141687101: sete sil
    rsi = 0x1;

    // 0x141687125: mov rdi, qword ptr [rbp - 0x368]
    rdi = v10410;

    // 0x14168713e: mov r9, rdi
    r9 = v22016;

    // 0x141687141: xor r9, rax
    r9 = v22023;

    // 0x141687148: mov rcx, r9
    rcx = v22034;

    // 0x14168714f: mov r8, r9
    r8 = v22034;

    // 0x141687159: sub r13, rdx
    r13 = 0xffffffff00000000;

    // 0x14168716d: mov r9, rdi
    r9 = v22016;

    // 0x141687170: xor r9, rax
    r9 = v22082;

    // 0x141687177: mov rcx, r9
    rcx = v22093;

    // 0x14168717e: mov rdx, r9
    rdx = v22093;

    // 0x14168719c: mov r10, rdi
    r10 = v22016;

    // 0x14168719f: xor r10, rax
    r10 = v22140;

    // 0x1416871a6: mov rcx, r10
    rcx = v22151;

    // 0x1416871ad: mov r9, r10
    r9 = v22151;

    // 0x1416871d8: xor rdi, rax
    rdi = v22207;

    // 0x1416871df: mov rcx, rdi
    rcx = v22216;

    // 0x1416871e6: mov r8, rdi
    r8 = v22216;

    // 0x1416871fd: or rcx, r11
    rcx = v22182;

    // 0x14168721c: or rax, rcx
    rax = v22254;

    // 0x141687232: mov edx, 0xff
    rdx = 0xff;

    // 0x141687237: mov rdi, qword ptr [rbp - 0x360]
    rdi = v10382;

    // 0x14168724b: mov rax, rdi
    rax = v22340;

    // 0x14168724e: xor rax, r9
    rax = v22347;

    // 0x141687255: mov rcx, rax
    rcx = v22358;

    // 0x14168725c: mov r8, rax
    r8 = v22358;

    // 0x141687270: mov r11, rdi
    r11 = v22340;

    // 0x141687273: xor r11, r10
    r11 = v22387;

    // 0x14168727a: mov rcx, r11
    rcx = v22398;

    // 0x141687281: mov rbx, r11
    rbx = v22398;

    // 0x1416872b3: mov r10, rdi
    r10 = v22340;

    // 0x1416872b6: xor r10, rax
    r10 = v22465;

    // 0x1416872bd: mov rcx, r10
    rcx = v22476;

    // 0x1416872c4: mov r11, r10
    r11 = v22476;

    // 0x1416872e5: or rax, r9
    rax = v22458;

    // 0x1416872f2: xor rdi, r9
    rdi = v22539;

    // 0x1416872f9: mov rcx, rdi
    rcx = v22548;

    // 0x141687300: mov r10, rdi
    r10 = v22548;

    // 0x141687323: or rcx, rax
    rcx = v22532;

    // 0x141687334: mov rdi, qword ptr [rbp - 0x370]
    rdi = v10894;

    // 0x141687348: mov r8, rdi
    r8 = v22638;

    // 0x14168734b: xor r8, rax
    r8 = v22645;

    // 0x141687352: mov rcx, r8
    rcx = v22656;

    // 0x141687359: mov r10, r8
    r10 = v22656;

    // 0x141687377: mov r9, rdi
    r9 = v22638;

    // 0x14168737a: xor r9, rax
    r9 = v22704;

    // 0x141687381: mov rcx, r9
    rcx = v22715;

    // 0x141687388: mov r8, r9
    r8 = v22715;

    // 0x1416873b3: mov r10, rdi
    r10 = v22638;

    // 0x1416873b6: xor r10, rax
    r10 = v22771;

    // 0x1416873bd: mov rcx, r10
    rcx = v22782;

    // 0x1416873c4: mov r11, r10
    r11 = v22782;

    // 0x1416873ef: xor rdi, rax
    rdi = v22838;

    // 0x1416873f6: mov rcx, rdi
    rcx = v22847;

    // 0x1416873fd: mov r11, rdi
    r11 = v22847;

    // 0x141687407: or r10, r9
    r10 = v22764;

    // 0x141687423: or rcx, r10
    rcx = v22876;

    // 0x141687431: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10539;

    // 0x141687445: mov r10, rdi
    r10 = v22937;

    // 0x141687448: xor r10, r8
    r10 = v22944;

    // 0x14168744f: mov rcx, r10
    rcx = v22955;

    // 0x141687456: mov r9, r10
    r9 = v22955;

    // 0x141687477: mov r10, rdi
    r10 = v22937;

    // 0x14168747a: xor r10, rax
    r10 = v23010;

    // 0x141687481: mov rcx, r10
    rcx = v23021;

    // 0x141687488: mov r8, r10
    r8 = v23021;

    // 0x1416874a6: mov r10, rdi
    r10 = v22937;

    // 0x1416874a9: xor r10, rax
    r10 = v23068;

    // 0x1416874b0: mov rcx, r10
    rcx = v23079;

    // 0x1416874b7: mov r11, r10
    r11 = v23079;

    // 0x1416874cb: xor rbx, r9
    rbx = 0x0;

    // 0x1416874ef: xor rdi, r10
    rdi = v23144;

    // 0x1416874f6: mov rcx, rdi
    rcx = v23153;

    // 0x1416874fd: mov r9, rdi
    r9 = v23153;

    // 0x141687504: shr r9, cl
    r9 = v23168;

    // 0x141687507: or rax, rbx
    rax = v23110;

    // 0x141687524: or rcx, rax
    rcx = v23182;

    // 0x14168753d: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10598;

    // 0x141687551: mov rax, rdi
    rax = v23265;

    // 0x141687554: xor rax, r10
    rax = v23272;

    // 0x14168755b: mov rcx, rax
    rcx = v23283;

    // 0x141687562: mov r9, rax
    r9 = v23283;

    // 0x141687579: mov r11, rdi
    r11 = v23265;

    // 0x14168757c: xor r11, rax
    r11 = v23319;

    // 0x141687583: mov rcx, r11
    rcx = v23330;

    // 0x14168758a: mov r8, r11
    r8 = v23330;

    // 0x1416875ac: mov r10, rdi
    r10 = v23265;

    // 0x1416875af: xor r10, rax
    r10 = v23381;

    // 0x1416875b6: mov rcx, r10
    rcx = v23392;

    // 0x1416875bd: mov r11, r10
    r11 = v23392;

    // 0x1416875eb: or rax, rcx
    rax = v23423;

    // 0x1416875f8: xor rdi, r9
    rdi = v23464;

    // 0x1416875ff: mov rcx, rdi
    rcx = v23473;

    // 0x141687606: mov r10, rdi
    r10 = v23473;

    // 0x14168762a: or rcx, rax
    rcx = v23457;

    // 0x141687645: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10386;

    // 0x14168764c: and rdi, rdx
    rdi = 0x0;

    // 0x141687659: mov r10, rdi
    r10 = v23571;

    // 0x14168765c: xor r10, rax
    r10 = v23578;

    // 0x141687663: mov rcx, r10
    rcx = v23589;

    // 0x14168766a: mov r8, r10
    r8 = v23589;

    // 0x141687674: or r14, r9
    r14 = 0xffffffffffffffff;

    // 0x14168767a: imul r8, rax
    r8 = 0xd4ac4bf3f0b330a4;

    // 0x141687688: mov r9, rdi
    r9 = v23571;

    // 0x14168768b: xor r9, rax
    r9 = v23636;

    // 0x141687692: mov rcx, r9
    rcx = v23647;

    // 0x141687699: mov r10, r9
    r10 = v23647;

    // 0x1416876b7: xor r9, r10
    r9 = 0x0;

    // 0x1416876ba: movabs rax, 0x35a62237292911b7
    rax = 0x35a62237292911b7;

    // 0x1416876c4: mov r10, rdi
    r10 = v23571;

    // 0x1416876c7: xor r10, rax
    r10 = v23703;

    // 0x1416876ca: imul r10, rax
    r10 = 0x5e4c66e54bd7d0d1;

    // 0x1416876ce: mov rcx, r10
    rcx = v23714;

    // 0x1416876d1: shr rcx, 0x3c
    rcx = 0x5;

    // 0x1416876d5: mov r11, r10
    r11 = v23714;

    // 0x1416876df: xor r11, r10
    r11 = 0x5e4c66e54925b3e6;

    // 0x1403cb5c9: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x1403cb5ce;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t90;
    *(uint8_t*)0x7fff001fee4e = t91;
    *(uint8_t*)0x7fff001fee4d = t92;
    *(uint8_t*)0x7fff001fee4c = t93;
    *(uint8_t*)0x7fff001fee4b = t94;
    *(uint8_t*)0x7fff001fee4a = t95;
    *(uint8_t*)0x7fff001fee49 = t96;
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
    *(uint8_t*)0x7fff001fee77 = t97;
    *(uint8_t*)0x7fff001fee76 = t98;
    *(uint8_t*)0x7fff001fee75 = t99;
    *(uint8_t*)0x7fff001fee74 = t100;
    *(uint8_t*)0x7fff001fee73 = t101;
    *(uint8_t*)0x7fff001fee72 = t102;
    *(uint8_t*)0x7fff001fee71 = t103;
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
    *(uint8_t*)0x7fff001fee97 = t104;
    *(uint8_t*)0x7fff001fee96 = t105;
    *(uint8_t*)0x7fff001fee95 = t106;
    *(uint8_t*)0x7fff001fee94 = t107;
    *(uint8_t*)0x7fff001fee93 = t108;
    *(uint8_t*)0x7fff001fee92 = t109;
    *(uint8_t*)0x7fff001fee91 = t110;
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
    *(uint8_t*)0x7fff001feecf = t111;
    *(uint8_t*)0x7fff001feece = t112;
    *(uint8_t*)0x7fff001feecd = t113;
    *(uint8_t*)0x7fff001feecc = t114;
    *(uint8_t*)0x7fff001feecb = t115;
    *(uint8_t*)0x7fff001feeca = t116;
    *(uint8_t*)0x7fff001feec9 = t117;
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
    *(uint8_t*)0x7fff001fee27 = t118;
    *(uint8_t*)0x7fff001fee26 = t119;
    *(uint8_t*)0x7fff001fee25 = t120;
    *(uint8_t*)0x7fff001fee24 = t121;
    *(uint8_t*)0x7fff001fee23 = t122;
    *(uint8_t*)0x7fff001fee22 = t123;
    *(uint8_t*)0x7fff001fee21 = t124;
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
    *(uint8_t*)0x7fff001fef2f = t125;
    *(uint8_t*)0x7fff001fef2e = t126;
    *(uint8_t*)0x7fff001fef2d = t127;
    *(uint8_t*)0x7fff001fef2c = t128;
    *(uint8_t*)0x7fff001fef2b = t129;
    *(uint8_t*)0x7fff001fef2a = t130;
    *(uint8_t*)0x7fff001fef29 = t131;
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
    *(uint8_t*)0x7fff001fef3f = t132;
    *(uint8_t*)0x7fff001fef3e = t133;
    *(uint8_t*)0x7fff001fef3d = t134;
    *(uint8_t*)0x7fff001fef3c = t135;
    *(uint8_t*)0x7fff001fef3b = t136;
    *(uint8_t*)0x7fff001fef3a = t137;
    *(uint8_t*)0x7fff001fef39 = t138;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t139;
    *(uint8_t*)0x7fff001fef46 = t140;
    *(uint8_t*)0x7fff001fef45 = t141;
    *(uint8_t*)0x7fff001fef44 = t142;
    *(uint8_t*)0x7fff001fef43 = t143;
    *(uint8_t*)0x7fff001fef42 = t144;
    *(uint8_t*)0x7fff001fef41 = t145;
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
    *(uint8_t*)0x7fff001fef67 = t146;
    *(uint8_t*)0x7fff001fef66 = t147;
    *(uint8_t*)0x7fff001fef65 = t148;
    *(uint8_t*)0x7fff001fef64 = t149;
    *(uint8_t*)0x7fff001fef63 = t150;
    *(uint8_t*)0x7fff001fef62 = t151;
    *(uint8_t*)0x7fff001fef61 = t152;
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
    *(uint8_t*)0x7fff001fef97 = t153;
    *(uint8_t*)0x7fff001fef96 = t154;
    *(uint8_t*)0x7fff001fef95 = t155;
    *(uint8_t*)0x7fff001fef94 = t156;
    *(uint8_t*)0x7fff001fef93 = t157;
    *(uint8_t*)0x7fff001fef92 = t158;
    *(uint8_t*)0x7fff001fef91 = t159;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t160;
    *(uint8_t*)0x7fff001fef9e = t161;
    *(uint8_t*)0x7fff001fef9d = t162;
    *(uint8_t*)0x7fff001fef9c = t163;
    *(uint8_t*)0x7fff001fef9b = t164;
    *(uint8_t*)0x7fff001fef9a = t165;
    *(uint8_t*)0x7fff001fef99 = t166;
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
    *(uint8_t*)0x7fff001fefb7 = t167;
    *(uint8_t*)0x7fff001fefb6 = t168;
    *(uint8_t*)0x7fff001fefb5 = t169;
    *(uint8_t*)0x7fff001fefb4 = t170;
    *(uint8_t*)0x7fff001fefb3 = t171;
    *(uint8_t*)0x7fff001fefb2 = t172;
    *(uint8_t*)0x7fff001fefb1 = t173;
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

    // 0x1403cb5d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411c9745: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2;
    *(uint8_t*)0x7fff001fee46 = 0xd3;
    *(uint8_t*)0x7fff001fee45 = 0x17;
    *(uint8_t*)0x7fff001fee44 = 0x36;
    *(uint8_t*)0x7fff001fee43 = 0xe0;
    *(uint8_t*)0x7fff001fee42 = 0xcf;
    *(uint8_t*)0x7fff001fee41 = 0x9b;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411c9756: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x5e;
    *(uint8_t*)0x7fff001fefde = 0x77;
    *(uint8_t*)0x7fff001fefdd = 0xfa;
    *(uint8_t*)0x7fff001fefdc = 0xd7;
    *(uint8_t*)0x7fff001fefdb = 0xd3;
    *(uint8_t*)0x7fff001fefda = 0x16;
    *(uint8_t*)0x7fff001fefd9 = 0x8d;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416838fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t146;
    *(uint8_t*)0x7fff001fee36 = t147;
    *(uint8_t*)0x7fff001fee35 = t148;
    *(uint8_t*)0x7fff001fee34 = t149;
    *(uint8_t*)0x7fff001fee33 = t150;
    *(uint8_t*)0x7fff001fee32 = t151;
    *(uint8_t*)0x7fff001fee31 = t152;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14168390c: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x2;
    *(uint8_t*)0x7fff001feb56 = 0xd3;
    *(uint8_t*)0x7fff001feb55 = 0x17;
    *(uint8_t*)0x7fff001feb54 = 0x36;
    *(uint8_t*)0x7fff001feb53 = 0xe0;
    *(uint8_t*)0x7fff001feb52 = 0xcf;
    *(uint8_t*)0x7fff001feb51 = 0x9b;
    *(uint64_t*)0x7fff001feb50 = v2792;

    // 0x141683918: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t174;
    *(uint8_t*)0x7fff001fed96 = t175;
    *(uint8_t*)0x7fff001fed95 = t176;
    *(uint8_t*)0x7fff001fed94 = t177;
    *(uint8_t*)0x7fff001fed93 = t178;
    *(uint8_t*)0x7fff001fed92 = t179;
    *(uint8_t*)0x7fff001fed91 = t180;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x14168394e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdc1343538c5a654d;

    // 0x141683961: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xdc1343538c5a654e;

    // 0x141683968: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2862;

    // 0x1416839bb: mov qword ptr [rbp - 0x2c8], rdx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v2956;

    // 0x1416839c7: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v2969;

    // 0x1416839d3: mov qword ptr [rbp - 0x488], rdx
    *(uint8_t*)0x7fff001fe9af = t181;
    *(uint8_t*)0x7fff001fe9ae = t182;
    *(uint8_t*)0x7fff001fe9ad = t183;
    *(uint8_t*)0x7fff001fe9ac = t184;
    *(uint8_t*)0x7fff001fe9ab = t185;
    *(uint8_t*)0x7fff001fe9aa = t186;
    *(uint8_t*)0x7fff001fe9a9 = t187;
    *(uint64_t*)0x7fff001fe9a8 = v2982;

    // 0x1416839e2: mov qword ptr [rbp - 0x490], rdx
    *(uint8_t*)0x7fff001fe9a7 = t188;
    *(uint8_t*)0x7fff001fe9a6 = t189;
    *(uint8_t*)0x7fff001fe9a5 = t190;
    *(uint8_t*)0x7fff001fe9a4 = t191;
    *(uint8_t*)0x7fff001fe9a3 = t192;
    *(uint8_t*)0x7fff001fe9a2 = t193;
    *(uint8_t*)0x7fff001fe9a1 = t194;
    *(uint64_t*)0x7fff001fe9a0 = v2995;

    // 0x1416839f1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3008;

    // 0x1416839fd: mov qword ptr [rbp - 0x480], rdx
    *(uint8_t*)0x7fff001fe9b7 = t195;
    *(uint8_t*)0x7fff001fe9b6 = t196;
    *(uint8_t*)0x7fff001fe9b5 = t197;
    *(uint8_t*)0x7fff001fe9b4 = t198;
    *(uint8_t*)0x7fff001fe9b3 = t199;
    *(uint8_t*)0x7fff001fe9b2 = t200;
    *(uint8_t*)0x7fff001fe9b1 = t201;
    *(uint64_t*)0x7fff001fe9b0 = v3021;

    // 0x141683a0c: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = t202;
    *(uint8_t*)0x7fff001feb7e = t203;
    *(uint8_t*)0x7fff001feb7d = t204;
    *(uint8_t*)0x7fff001feb7c = t205;
    *(uint8_t*)0x7fff001feb7b = t206;
    *(uint8_t*)0x7fff001feb7a = t207;
    *(uint8_t*)0x7fff001feb79 = t208;
    *(uint64_t*)0x7fff001feb78 = v3034;

    // 0x141683a1b: mov qword ptr [rbp - 0x4a8], rdx
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v3047;

    // 0x141683a2a: mov qword ptr [rbp - 0x4a0], rdx
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v3060;

    // 0x141683a39: mov qword ptr [rbp - 0x4c0], rdx
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v3073;

    // 0x141683a48: mov qword ptr [rbp - 0x470], r12
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x7f;
    *(uint8_t*)0x7fff001fe9c4 = 0xff;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x1f;
    *(uint8_t*)0x7fff001fe9c1 = 0xee;
    *(uint64_t*)0x7fff001fe9c0 = v2673;

    // 0x141683a4f: mov qword ptr [rbp - 0x4b8], rdx
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v3086;

    // 0x141683a68: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v2948;

    // 0x141683a85: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3136;

    // 0x141683aa6: mov qword ptr [rbp - 0x498], rdx
    *(uint8_t*)0x7fff001fe99f = 0xe9;
    *(uint8_t*)0x7fff001fe99e = 0x8c;
    *(uint8_t*)0x7fff001fe99d = 0x94;
    *(uint8_t*)0x7fff001fe99c = 0x16;
    *(uint8_t*)0x7fff001fe99b = 0x5b;
    *(uint8_t*)0x7fff001fe99a = 0xcc;
    *(uint8_t*)0x7fff001fe999 = 0x8f;
    *(uint64_t*)0x7fff001fe998 = v3179;

    // 0x141683ab0: mov qword ptr [rbp - 0x4b0], r9
    *(uint8_t*)0x7fff001fe987 = t209;
    *(uint8_t*)0x7fff001fe986 = t210;
    *(uint8_t*)0x7fff001fe985 = t211;
    *(uint8_t*)0x7fff001fe984 = t212;
    *(uint8_t*)0x7fff001fe983 = t213;
    *(uint8_t*)0x7fff001fe982 = t214;
    *(uint8_t*)0x7fff001fe981 = t215;
    *(uint64_t*)0x7fff001fe980 = v3198;

    // 0x141683ac3: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc95478f2ea2b160c;

    // 0x141683ac9: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141683b7f: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v2889;

    // 0x141683b8c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3425;

    // 0x141683b9d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3468;

    // 0x141683bb5: mov qword ptr [rbp - 0x2d0], r14
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x7f;
    *(uint8_t*)0x7fff001feb64 = 0xff;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x1f;
    *(uint8_t*)0x7fff001feb61 = 0xf0;
    *(uint64_t*)0x7fff001feb60 = v2818;

    // 0x141683bbf: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3514;

    // 0x141683be8: mov qword ptr [rbp - 0x1f0], r9
    *(uint64_t*)0x7fff001fec40 = v3256;

    // 0x141683bf6: mov qword ptr [rbp - 0x2d8], r15
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x40;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x3d;
    *(uint64_t*)0x7fff001feb58 = v2820;

    // 0x141683c10: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x5e;
    *(uint8_t*)0x7fff001fedae = 0x77;
    *(uint8_t*)0x7fff001fedad = 0xfa;
    *(uint8_t*)0x7fff001fedac = 0xd7;
    *(uint8_t*)0x7fff001fedab = 0xd3;
    *(uint8_t*)0x7fff001fedaa = 0x16;
    *(uint8_t*)0x7fff001feda9 = 0x8d;
    *(uint64_t*)0x7fff001feda8 = v2822;

    // 0x141683c17: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3608;

    // 0x141683c31: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3651;

    // 0x141683c49: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3684;

    // 0x141683c53: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0xc0262156;

    // 0x141683c79: mov qword ptr [rbp - 0x450], rax
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v3722;

    // 0x141683c8c: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v3746;

    // 0x141683cab: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3791;

    // 0x141683ccb: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v3836;

    // 0x141683cf8: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v3902;

    // 0x141683d99: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v4083;

    // 0x141683daa: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v4103;

    // 0x141683dbe: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v4124;

    // 0x141683dcc: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v4145;

    // 0x141683ddb: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4165;

    // 0x141683def: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141683df5: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141683e02: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4032;

    // 0x141683e2e: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v4077;

    // 0x141683e41: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141683e4a: mov dword ptr [rbp - 0x29c], ecx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x1;
    *(uint32_t*)0x7fff001feb94 = 0x1;

    // 0x141683e8b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141683e93: mov dword ptr [rbp - 0x298], ecx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x1;
    *(uint32_t*)0x7fff001feb98 = 0x1;

    // 0x141683ea1: mov qword ptr [rbp - 0x418], rcx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v4402;

    // 0x141683eab: mov qword ptr [rbp - 0x420], r9
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v3718;

    // 0x141683eb6: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v4433;

    // 0x141683ecd: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v4476;

    // 0x141683ee1: mov qword ptr [rbp - 0x408], r9
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v4515;

    // 0x141683f3c: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141683f49: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4671;

    // 0x141683f50: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141683f59: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4705;

    // 0x141683fb3: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v4827;

    // 0x141683fba: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141683fc0: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141683fcc: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4885;

    // 0x14168401f: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5014;

    // 0x141684026: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168402c: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141684038: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5072;

    // 0x141684058: mov qword ptr [rbp - 0x180], r14
    *(uint64_t*)0x7fff001fecb0 = v3742;

    // 0x141684099: mov qword ptr [rbp - 0x3f8], r8
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v5202;

    // 0x1416840a0: cmp r8b, cl
    *(bytes<0>*)<sym> = 0xea;

    // 0x1416840a7: cmp dl, 1
    *(bytes<0>*)<sym> = 0x9;

    // 0x1416840b5: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v5260;

    // 0x14168413d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141684145: mov dword ptr [rbp - 0x294], edx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint32_t*)0x7fff001feb9c = 0x1;

    // 0x141684155: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v5300;

    // 0x141684180: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v5387;

    // 0x141684196: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168419e: mov dword ptr [rbp - 0x290], edx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x1;
    *(uint32_t*)0x7fff001feba0 = 0x1;

    // 0x1416841dd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416841e8: mov dword ptr [rbp - 0x28c], ecx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x1;
    *(uint32_t*)0x7fff001feba4 = 0x1;

    // 0x141684220: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14168422b: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14168425e: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v5836;

    // 0x141684276: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141684282: mov dword ptr [rbp - 0x1f8], edi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x141684288: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141684290: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1416842d9: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416842e4: mov dword ptr [rbp - 0x2ac], esi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x1416842ea: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416842f3: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x14168433c: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141684347: mov dword ptr [rbp - 0x1e0], esi
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x14168434d: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141684356: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x141684393: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6354;

    // 0x1416843a1: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v6381;

    // 0x1416843b3: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v6416;

    // 0x1416843c8: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6445;

    // 0x1416843d7: mov qword ptr [rbp - 0x3e8], rdi
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v6472;

    // 0x1416843de: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416843e4: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416843ef: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v6530;

    // 0x14168444c: mov qword ptr [rbp - 0x178], r13
    *(uint64_t*)0x7fff001fecb8 = v4564;

    // 0x141684465: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141684477: mov qword ptr [rbp - 0x430], r8
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v6734;

    // 0x14168447e: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141684486: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v6768;

    // 0x1416844c8: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416844d6: mov qword ptr [rbp - 0x460], rsi
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v6887;

    // 0x1416844dd: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416844e8: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v6921;

    // 0x141684536: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141684541: mov qword ptr [rbp - 0x3a8], rsi
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v7053;

    // 0x141684548: cmp sil, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x141684551: mov qword ptr [rbp - 0x3a0], rax
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v7087;

    // 0x1416845a8: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v7116;

    // 0x1416845d1: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v7174;

    // 0x1416845e1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x61ab3c3354cc47f6;

    // 0x1416845e9: mov dword ptr [rbp - 0x278], ecx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x14168462b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf28b55f62ba3db69;

    // 0x141684631: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141684669: cmp cl, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x14168466d: cmp sil, 1
    *(bytes<0>*)<sym> = 0x1e;

    // 0x14168469d: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v7562;

    // 0x1416846b9: mov dword ptr [rbp - 0x288], esi
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x1416846bf: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416846c4: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416846ce: mov dword ptr [rbp - 0x284], eax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x141684717: mov dword ptr [rbp - 0x2a4], esi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x14168471d: cmp sil, al
    *(bytes<0>*)<sym> = 0xe6;

    // 0x141684723: cmp al, 1
    *(bytes<0>*)<sym> = 0x19;

    // 0x14168472d: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x141684767: mov qword ptr [rbp - 0x478], r15
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v4568;

    // 0x1416847a5: mov dword ptr [rbp - 0x280], r8d
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x1a;
    *(uint32_t*)0x7fff001febb0 = 0x1a;

    // 0x1416847ac: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1416847b3: cmp dl, 1
    *(bytes<0>*)<sym> = 0x19;

    // 0x1416847c1: mov dword ptr [rbp - 0x27c], edx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0xfe;
    *(uint32_t*)0x7fff001febb4 = 0xfe;

    // 0x1416847db: mov qword ptr [rbp - 0x468], r9
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v5662;

    // 0x14168480b: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141684819: mov qword ptr [rbp - 0x3b8], r8
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v8205;

    // 0x141684820: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168482b: mov qword ptr [rbp - 0x3b0], rdx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v8239;

    // 0x141684881: mov qword ptr [rbp - 0x3d8], r8
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v8357;

    // 0x141684888: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168488f: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14168489d: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v8415;

    // 0x1416848de: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416848ed: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8536;

    // 0x1416848f4: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416848fc: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8570;

    // 0x14168494e: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8671;

    // 0x141684955: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141684960: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14168496b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8731;

    // 0x1416849f0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x25e718ee7475231e;

    // 0x1416849f8: mov dword ptr [rbp - 0x274], ecx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x141684a3b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc8b6502914f3353c;

    // 0x141684a43: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x141684a78: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x7a;
    *(uint8_t*)0x7fff001fece6 = 0x4e;
    *(uint8_t*)0x7fff001fece5 = 0xd6;
    *(uint8_t*)0x7fff001fece4 = 0x25;
    *(uint8_t*)0x7fff001fece3 = 0x66;
    *(uint8_t*)0x7fff001fece2 = 0x63;
    *(uint8_t*)0x7fff001fece1 = 0x45;
    *(uint64_t*)0x7fff001fece0 = v8856;

    // 0x141684a8e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5d3c38629ccf482a;

    // 0x141684a97: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9080;

    // 0x141684ad6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4a199f8c34d0d5e6;

    // 0x141684ade: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141684af3: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141684baa: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint8_t*)0x7fff001fe958 = 0x0;
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint128_t*)0x7fff001fe950 = 0xc0262156;

    // 0x141684bfd: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001fe953 = 0x9e;
    *(uint8_t*)0x7fff001fe952 = 0xe8;
    *(uint8_t*)0x7fff001fe951 = 0xe5;
    *(uint32_t*)0x7fff001fe950 = 0x9ee8e5f8;

    // 0x141684c5c: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x9ee8e5f8;

    // 0x141684d43: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xf8;
    *(uint8_t*)0x7fff001feca6 = 0xe7;
    *(uint8_t*)0x7fff001feca5 = 0x1;
    *(uint8_t*)0x7fff001feca4 = 0x11;
    *(uint8_t*)0x7fff001feca3 = 0xc2;
    *(uint8_t*)0x7fff001feca2 = 0x6c;
    *(uint8_t*)0x7fff001feca1 = 0x45;
    *(uint64_t*)0x7fff001feca0 = v9846;

    // 0x141684d86: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x90;
    *(uint8_t*)0x7fff001fec9e = 0x2d;
    *(uint8_t*)0x7fff001fec9d = 0x5f;
    *(uint8_t*)0x7fff001fec9c = 0xa0;
    *(uint8_t*)0x7fff001fec9b = 0xbc;
    *(uint8_t*)0x7fff001fec9a = 0xc7;
    *(uint8_t*)0x7fff001fec99 = 0x8d;
    *(uint64_t*)0x7fff001fec98 = v9926;

    // 0x141684d90: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0xcc;
    *(uint8_t*)0x7fff001fec46 = 0xdd;
    *(uint8_t*)0x7fff001fec45 = 0x32;
    *(uint8_t*)0x7fff001fec44 = 0xc5;
    *(uint8_t*)0x7fff001fec43 = 0x31;
    *(uint8_t*)0x7fff001fec42 = 0xd0;
    *(uint8_t*)0x7fff001fec41 = 0x5b;
    *(uint64_t*)0x7fff001fec40 = v9944;

    // 0x141684de8: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x9c;
    *(uint8_t*)0x7fff001fecae = 0x28;
    *(uint8_t*)0x7fff001fecad = 0xe8;
    *(uint8_t*)0x7fff001fecac = 0xb7;
    *(uint8_t*)0x7fff001fecab = 0x78;
    *(uint8_t*)0x7fff001fecaa = 0x20;
    *(uint8_t*)0x7fff001feca9 = 0x15;
    *(uint64_t*)0x7fff001feca8 = v10048;

    // 0x141684dfc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10070;

    // 0x141684ee7: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10349;

    // 0x141684f0c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10386;

    // 0x141684f20: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v10410;

    // 0x141684f3c: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v10453;

    // 0x141684f59: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10496;

    // 0x141684f75: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10539;

    // 0x141684fa1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10598;

    // 0x141685037: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10766;

    // 0x14168503e: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v10406;

    // 0x141685049: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v10797;

    // 0x141685062: mov qword ptr [rbp - 0x320], r9
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v10838;

    // 0x14168507b: mov qword ptr [rbp - 0x360], rdi
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v10382;

    // 0x141685086: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v10894;

    // 0x1416850d3: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10989;

    // 0x1416850e8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11017;

    // 0x1416850f3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11034;

    // 0x1416850fe: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x80;
    *(uint8_t*)0x7fff001fecee = 0x3b;
    *(uint8_t*)0x7fff001feced = 0x8e;
    *(uint8_t*)0x7fff001fecec = 0x6b;
    *(uint8_t*)0x7fff001feceb = 0xbb;
    *(uint8_t*)0x7fff001fecea = 0xb;
    *(uint8_t*)0x7fff001fece9 = 0x94;
    *(uint64_t*)0x7fff001fece8 = v11052;

    // 0x141685108: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xcb;
    *(uint8_t*)0x7fff001fed7e = 0x6b;
    *(uint8_t*)0x7fff001fed7d = 0x2f;
    *(uint8_t*)0x7fff001fed7c = 0xa1;
    *(uint8_t*)0x7fff001fed7b = 0x51;
    *(uint8_t*)0x7fff001fed7a = 0x58;
    *(uint8_t*)0x7fff001fed79 = 0x2;
    *(uint64_t*)0x7fff001fed78 = v11067;

    // 0x141685122: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x9bd17435;

    // 0x141685137: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141685142: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11166;

    // 0x141685149: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685152: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11200;

    // 0x1416851aa: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11324;

    // 0x1416851b1: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416851b7: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416851c1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11382;

    // 0x141685222: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11513;

    // 0x141685229: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168522f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14168523a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11571;

    // 0x141685255: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v10939;

    // 0x141685298: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416852a3: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11730;

    // 0x1416852aa: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416852b3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11764;

    // 0x141685326: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v11900;

    // 0x141685330: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v11915;

    // 0x14168536a: cmp cl, dl
    *(bytes<0>*)<sym> = 0xe2;

    // 0x14168536e: cmp sil, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x14168539c: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v12120;

    // 0x1416853b6: mov dword ptr [rbp - 0x24c], esi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x1416853bc: cmp sil, dl
    *(bytes<0>*)<sym> = 0xe5;

    // 0x1416853c1: cmp dl, 1
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1416853cb: mov dword ptr [rbp - 0x248], eax
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x141685424: mov dword ptr [rbp - 0x264], r13d
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1e;
    *(uint32_t*)0x7fff001febcc = 0x1e;

    // 0x14168542b: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x18;

    // 0x141685431: cmp al, 1
    *(bytes<0>*)<sym> = 0x17;

    // 0x14168543c: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x9;
    *(uint32_t*)0x7fff001febd0 = 0x9;

    // 0x14168547e: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141685489: mov dword ptr [rbp - 0x26c], r9d
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x141685490: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685499: mov dword ptr [rbp - 0x268], eax
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x1416854e2: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12675;

    // 0x1416854e9: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416854ef: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416854fa: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v12733;

    // 0x14168551a: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11697;

    // 0x141685551: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14168555c: mov qword ptr [rbp - 0x380], r9
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v12890;

    // 0x141685563: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168556c: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v12924;

    // 0x1416855c3: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416855ce: mov qword ptr [rbp - 0x348], rdi
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v13070;

    // 0x1416855d5: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416855de: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v13104;

    // 0x141685639: mov qword ptr [rbp - 0x308], rbx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v13225;

    // 0x141685640: cmp bl, al
    *(bytes<0>*)<sym> = 0x8;

    // 0x141685645: cmp cl, 1
    *(bytes<0>*)<sym> = 0x7;

    // 0x141685651: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v13283;

    // 0x1416856b3: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x56;
    *(uint8_t*)0x7fff001fed76 = 0x68;
    *(uint8_t*)0x7fff001fed75 = 0x2b;
    *(uint8_t*)0x7fff001fed74 = 0x15;
    *(uint64_t*)0x7fff001fed70 = v13404;

    // 0x1416856e7: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416856f2: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168571e: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v13611;

    // 0x141685739: mov dword ptr [rbp - 0x25c], r14d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x2;
    *(uint32_t*)0x7fff001febd4 = 0x2;

    // 0x141685740: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685746: cmp dl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x141685759: mov dword ptr [rbp - 0x258], ecx
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x1;
    *(uint32_t*)0x7fff001febd8 = 0x1;

    // 0x14168579e: mov dword ptr [rbp - 0x244], eax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x1416857a4: cmp al, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1416857a9: cmp cl, 1
    *(bytes<0>*)<sym> = 0x17;

    // 0x1416857bc: mov dword ptr [rbp - 0x240], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x141685801: mov dword ptr [rbp - 0x254], r14d
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1c;
    *(uint32_t*)0x7fff001febdc = 0x1c;

    // 0x141685808: cmp r14b, sil
    *(bytes<0>*)<sym> = 0x1b;

    // 0x14168580e: cmp cl, 1
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141685820: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0xe9;
    *(uint32_t*)0x7fff001febe0 = 0xe9;

    // 0x141685832: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0xc0;
    *(uint8_t*)0x7fff001fed82 = 0x26;
    *(uint8_t*)0x7fff001fed81 = 0x21;
    *(uint64_t*)0x7fff001fed80 = v13557;

    // 0x14168585f: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14168586a: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v14202;

    // 0x141685871: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685886: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v14245;

    // 0x1416858e0: mov qword ptr [rbp - 0x398], rsi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v14362;

    // 0x1416858e7: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416858ec: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141685903: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v14429;

    // 0x141685946: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v14528;

    // 0x14168594d: cmp sil, al
    *(bytes<0>*)<sym> = 0xf8;

    // 0x141685953: cmp al, 1
    *(bytes<0>*)<sym> = 0x7;

    // 0x14168596a: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v14595;

    // 0x1416859ba: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416859c9: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v14734;

    // 0x1416859d0: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416859e5: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v14777;

    // 0x141685a61: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xb5;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0x21;
    *(uint8_t*)0x7fff001feddc = 0x72;
    *(uint8_t*)0x7fff001feddb = 0x83;
    *(uint8_t*)0x7fff001fedda = 0x81;
    *(uint8_t*)0x7fff001fedd9 = 0xc9;
    *(uint64_t*)0x7fff001fedd8 = v14939;

    // 0x141685a70: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14956;

    // 0x141685ab6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15042;

    // 0x141685ad2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685b13: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685b1c: mov dword ptr [rbp - 0x23c], ecx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1;
    *(uint32_t*)0x7fff001febf4 = 0x1;

    // 0x141685b54: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141685b64: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685b6c: mov dword ptr [rbp - 0x238], ecx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x141685bbd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685bc6: mov dword ptr [rbp - 0x234], ecx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint32_t*)0x7fff001febfc = 0x1;

    // 0x141685c0a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685c13: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x1;
    *(uint32_t*)0x7fff001fec00 = 0x1;

    // 0x141685c51: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141685c59: mov dword ptr [rbp - 0x22c], ecx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint32_t*)0x7fff001fec04 = 0x1;

    // 0x141685ca3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5e2e9634f546a1fa;

    // 0x141685cab: mov dword ptr [rbp - 0x228], ecx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x141685cf6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd1fc248f26e193fe;

    // 0x141685cfc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15736;

    // 0x141685d3f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7bc2fde29746376b;

    // 0x141685d46: mov dword ptr [rbp - 0x224], r13d
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x141685d89: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe354706ac141add5;

    // 0x141685d90: mov dword ptr [rbp - 0x220], r15d
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x141685dd0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd332a7b33938f41;

    // 0x141685dd7: mov dword ptr [rbp - 0x21c], r11d
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x141685e17: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x44c6e14a94c8f342;

    // 0x141685e1e: mov dword ptr [rbp - 0xc0], r9d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141685e5c: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x67;
    *(uint8_t*)0x7fff001fecc6 = 0xb8;
    *(uint8_t*)0x7fff001fecc5 = 0x9e;
    *(uint8_t*)0x7fff001fecc4 = 0x34;
    *(uint8_t*)0x7fff001fecc3 = 0xac;
    *(uint8_t*)0x7fff001fecc2 = 0x57;
    *(uint8_t*)0x7fff001fecc1 = 0xb8;
    *(uint64_t*)0x7fff001fecc0 = v16134;

    // 0x141685f23: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v16386;

    // 0x141685f2c: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x9c;
    *(uint8_t*)0x7fff001fecce = 0x37;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0x71;
    *(uint8_t*)0x7fff001feccb = 0x45;
    *(uint8_t*)0x7fff001fecca = 0x8;
    *(uint8_t*)0x7fff001fecc9 = 0x12;
    *(uint64_t*)0x7fff001fecc8 = v16406;

    // 0x141685f4e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16423;

    // 0x141685f6e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16489;

    // 0x141686003: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16651;

    // 0x141686018: cmp r12, rcx
    *(bytes<0>*)<sym> = t216;

    // 0x14168605f: cmp r12, rcx
    *(bytes<0>*)<sym> = t217;

    // 0x1416860a6: cmp r12, rcx
    *(bytes<0>*)<sym> = t218;

    // 0x1416860e1: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = t219;
    *(uint8_t*)0x7fff001fecd6 = t220;
    *(uint8_t*)0x7fff001fecd5 = t221;
    *(uint8_t*)0x7fff001fecd4 = t222;
    *(uint8_t*)0x7fff001fecd3 = t223;
    *(uint8_t*)0x7fff001fecd2 = t224;
    *(uint8_t*)0x7fff001fecd1 = t225;
    *(uint64_t*)0x7fff001fecd0 = v16895;

    // 0x14168612c: movzx eax, sil
    *(bytes<0>*)<sym> = t226;
    *(bytes<0>*)<sym> = t227;

    // 0x14168613a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17013;

    // 0x141686144: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xbe;
    *(uint8_t*)0x7fff001fee16 = 0xc;
    *(uint8_t*)0x7fff001fee15 = 0x9e;
    *(uint8_t*)0x7fff001fee14 = 0x12;
    *(uint8_t*)0x7fff001fee13 = 0x72;
    *(uint8_t*)0x7fff001fee12 = 0x67;
    *(uint8_t*)0x7fff001fee11 = 0x8b;
    *(uint64_t*)0x7fff001fee10 = v17037;

    // 0x141686155: mov r14d, r12d
    *(bytes<0>*)<sym> = t228;

    // 0x141686158: and r14d, r8d
    *(bytes<0>*)<sym> = t229;

    // 0x14168615b: mov eax, r12d
    *(bytes<0>*)<sym> = t228;

    // 0x14168615e: and eax, 0x453916f
    *(bytes<0>*)<sym> = t230;

    // 0x141686163: add eax, eax
    *(bytes<0>*)<sym> = t231;

    // 0x141686165: lea esi, [r12 + 0xc53916f]
    *(bytes<0>*)<sym> = t232;

    // 0x14168616d: and esi, r8d
    *(bytes<0>*)<sym> = t233;

    // 0x141686170: neg eax
    *(bytes<0>*)<sym> = t234;

    // 0x141686172: lea ecx, [r12 + rax]
    *(bytes<0>*)<sym> = t235;

    // 0x141686176: add ecx, 0xc53916f
    *(bytes<0>*)<sym> = t236;

    // 0x14168617c: and ecx, r8d
    *(bytes<0>*)<sym> = t237;

    // 0x141686186: mov ebx, edi
    *(bytes<0>*)<sym> = t238;

    // 0x141686188: and ebx, r8d
    *(bytes<0>*)<sym> = t239;

    // 0x141686192: and r10d, 0xc2865ed
    *(bytes<0>*)<sym> = t240;

    // 0x14168619b: cmp ecx, esi
    *(bytes<0>*)<sym> = t241;

    // 0x1416861a0: cmp esi, r14d
    *(bytes<0>*)<sym> = t242;

    // 0x1416861a3: adc edi, 0x61432f6
    *(bytes<0>*)<sym> = t243;

    // 0x1416861ab: sub esi, r10d
    *(bytes<0>*)<sym> = t244;

    // 0x1416861ae: sub esi, eax
    *(bytes<0>*)<sym> = t245;

    // 0x1416861ba: and r14d, r8d
    *(bytes<0>*)<sym> = t246;

    // 0x1416861bd: and edi, r8d
    *(bytes<0>*)<sym> = t247;

    // 0x1416861dd: cmp r14d, edi
    *(bytes<0>*)<sym> = t248;

    // 0x1416861e4: add r10d, eax
    *(bytes<0>*)<sym> = t249;

    // 0x1416861e7: neg r10d
    *(bytes<0>*)<sym> = t250;

    // 0x1416861ea: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t251;

    // 0x141686201: cmp edi, ebx
    *(bytes<0>*)<sym> = t252;

    // 0x141686208: movzx eax, al
    *(bytes<0>*)<sym> = t253;
    *(bytes<0>*)<sym> = t254;

    // 0x141686250: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17451;

    // 0x14168625c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17471;

    // 0x141686267: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17496;

    // 0x141686275: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t255;
    *(uint8_t*)0x7fff001fecfe = t256;
    *(uint8_t*)0x7fff001fecfd = t257;
    *(uint8_t*)0x7fff001fecfc = t258;
    *(uint8_t*)0x7fff001fecfb = t259;
    *(uint8_t*)0x7fff001fecfa = t260;
    *(uint8_t*)0x7fff001fecf9 = t261;
    *(uint64_t*)0x7fff001fecf8 = v17518;

    // 0x1416862d0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17625;

    // 0x141687113: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21974;

    // 0x14168711e: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xfe;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v21992;
```
