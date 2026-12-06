# Devirtualized pseudocode — chain driver_1403bb14a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bb14a` |
| seed | `0x8226a9195cc282a2` |
| insns_emulated | `4000` |
| expected_insns | `891` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf7b5cc74763fa49` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 845 |
| raw mem_writes | 7189 |
| stmts after lifting | 8034 |
| constant-only writes before fold | 7360 |
| constant-only writes after fold  | 7360 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 6744 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xf7b5cc74763e27b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf7b5cc74763fa4b
```

## CSE common sub-expressions

```
    t1 = (v2963 * v2805)
    t2 = (v2965 - v2875)
    t3 = (v2980 + v2956)
    t4 = (v3004 + v2996)
    t5 = zext<?>(v5832)
    t6 = zext<?>(v5835)
    t7 = zext<?>(v5843)
    t8 = zext<?>(v5852)
    t9 = zext<?>(v5857)
   t10 = (v5875 >> 0x19)
   t11 = zext<?>(v5884)
   t12 = (v5894 - v5892)
   t13 = zext<?>(v5949)
   t14 = zext<?>(v5952)
   t15 = zext<?>(v5960)
   t16 = zext<?>(v5968)
   t17 = (v5985 >> 0x1a)
   t18 = zext<?>(v5994)
   t19 = zext<?>(v5997)
   t20 = zext<?>(v6005)
   t21 = concat(0x0, (((~(v6023) & ~(v6027)) == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, (((~(v6040) & ~(v6044)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v6048)
   t24 = zext<?>(v6059)
   t25 = zext<?>(v6067)
   t26 = zext<?>(v6076)
   t27 = zext<?>(v6085)
   t28 = (v6077 << 0x1a)
   t29 = (v5969 | v6093)
   t30 = (v5830 >> 0x33)
   t31 = (v6116 >> 0x34)
   t32 = concat(0x0, (((~(v6155) & ~(v6159)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v6163)
   t34 = concat(0x0, ((v6184 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v6188)
   t36 = zext<?>(v6196)
   t37 = concat(0x0, (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6221)
   t39 = zext<?>(v6230)
   t40 = concat(0x0, ((v6251 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v6255)
   t42 = zext<?>(v6263)
   t43 = zext<?>(v6279)
   t44 = zext<?>(v6288)
   t45 = zext<?>(v6297)
   t46 = (v6306 & v6100)
   t47 = (v6298 << 0x34)
   t48 = (v6308 - v5921)
   t49 = (v6322 + v6315)
   t50 = (v6368 + v6360)
   t51 = (v6391 * v6399)
   t52 = (v6401 + v2965)
   t53 = (v6533 + v6405)
   t54 = (v6552 & v6541)
   t55 = (v6405 >> 0x2a)
   t56 = zext<?>(v6608)
   t57 = (v6609 << 0x2a)
   t58 = (v6617 | v6554)
   t59 = (v6624 >>a 0x25)
   t60 = (v6631 - v6352)
   t61 = -(v6674)
   t62 = (v6399 - v6696)
   t63 = (v6821 - v6823)
   t64 = concat(extract<63:8>(v6688), 0x1)
   t65 = (v7003 - v6999)
   t66 = extract<63:56>(v2048)
   t67 = extract<55:48>(v2048)
   t68 = extract<47:40>(v2048)
   t69 = extract<39:32>(v2048)
   t70 = extract<31:24>(v2048)
   t71 = extract<23:16>(v2048)
   t72 = extract<15:8>(v2048)
   t73 = extract<63:56>(v2050)
   t74 = extract<55:48>(v2050)
   t75 = extract<47:40>(v2050)
   t76 = extract<39:32>(v2050)
   t77 = extract<31:24>(v2050)
   t78 = extract<23:16>(v2050)
   t79 = extract<15:8>(v2050)
   t80 = extract<63:56>(v2054)
   t81 = extract<55:48>(v2054)
   t82 = extract<47:40>(v2054)
   t83 = extract<39:32>(v2054)
   t84 = extract<31:24>(v2054)
   t85 = extract<23:16>(v2054)
   t86 = extract<15:8>(v2054)
   t87 = extract<63:56>(v2058)
   t88 = extract<55:48>(v2058)
   t89 = extract<47:40>(v2058)
   t90 = extract<39:32>(v2058)
   t91 = extract<31:24>(v2058)
   t92 = extract<23:16>(v2058)
   t93 = extract<15:8>(v2058)
   t94 = extract<63:56>(v2056)
   t95 = extract<55:48>(v2056)
   t96 = extract<47:40>(v2056)
   t97 = extract<39:32>(v2056)
   t98 = extract<31:24>(v2056)
   t99 = extract<23:16>(v2056)
  t100 = extract<15:8>(v2056)
  t101 = extract<63:56>(v2051)
  t102 = extract<55:48>(v2051)
  t103 = extract<47:40>(v2051)
  t104 = extract<39:32>(v2051)
  t105 = extract<31:24>(v2051)
  t106 = extract<23:16>(v2051)
  t107 = extract<15:8>(v2051)
  t108 = extract<63:56>(v2053)
  t109 = extract<55:48>(v2053)
  t110 = extract<47:40>(v2053)
  t111 = extract<39:32>(v2053)
  t112 = extract<31:24>(v2053)
  t113 = extract<23:16>(v2053)
  t114 = extract<15:8>(v2053)
  t115 = extract<63:56>(v2055)
  t116 = extract<55:48>(v2055)
  t117 = extract<47:40>(v2055)
  t118 = extract<39:32>(v2055)
  t119 = extract<31:24>(v2055)
  t120 = extract<23:16>(v2055)
  t121 = extract<15:8>(v2055)
  t122 = extract<63:56>(v2057)
  t123 = extract<55:48>(v2057)
  t124 = extract<47:40>(v2057)
  t125 = extract<39:32>(v2057)
  t126 = extract<31:24>(v2057)
  t127 = extract<23:16>(v2057)
  t128 = extract<15:8>(v2057)
  t129 = extract<63:56>(v2403)
  t130 = extract<55:48>(v2403)
  t131 = extract<47:40>(v2403)
  t132 = extract<39:32>(v2403)
  t133 = extract<31:24>(v2403)
  t134 = extract<23:16>(v2403)
  t135 = extract<15:8>(v2403)
  t136 = extract<63:56>(v2059)
  t137 = extract<55:48>(v2059)
  t138 = extract<47:40>(v2059)
  t139 = extract<39:32>(v2059)
  t140 = extract<31:24>(v2059)
  t141 = extract<23:16>(v2059)
  t142 = extract<15:8>(v2059)
  t143 = extract<63:56>(v2049)
  t144 = extract<55:48>(v2049)
  t145 = extract<47:40>(v2049)
  t146 = extract<39:32>(v2049)
  t147 = extract<31:24>(v2049)
  t148 = extract<23:16>(v2049)
  t149 = extract<15:8>(v2049)
  t150 = extract<63:56>(v2805)
  t151 = extract<55:48>(v2805)
  t152 = extract<47:40>(v2805)
  t153 = extract<39:32>(v2805)
  t154 = extract<31:24>(v2805)
  t155 = extract<23:16>(v2805)
  t156 = extract<15:8>(v2805)
  t157 = extract<63:56>(v2965)
  t158 = extract<55:48>(v2965)
  t159 = extract<47:40>(v2965)
  t160 = extract<39:32>(v2965)
  t161 = extract<31:24>(v2965)
  t162 = extract<23:16>(v2965)
  t163 = extract<15:8>(v2965)
  t164 = extract<63:56>(v3014)
  t165 = extract<55:48>(v3014)
  t166 = extract<47:40>(v3014)
  t167 = extract<39:32>(v3014)
  t168 = extract<31:24>(v3014)
  t169 = extract<23:16>(v3014)
  t170 = extract<15:8>(v3014)
  t171 = extract<63:56>(v3052)
  t172 = extract<55:48>(v3052)
  t173 = extract<47:40>(v3052)
  t174 = extract<39:32>(v3052)
  t175 = extract<31:24>(v3052)
  t176 = extract<23:16>(v3052)
  t177 = extract<15:8>(v3052)
  t178 = extract<63:56>(v3065)
  t179 = extract<55:48>(v3065)
  t180 = extract<47:40>(v3065)
  t181 = extract<39:32>(v3065)
  t182 = extract<31:24>(v3065)
  t183 = extract<23:16>(v3065)
  t184 = extract<15:8>(v3065)
  t185 = extract<63:56>(v3091)
  t186 = extract<55:48>(v3091)
  t187 = extract<47:40>(v3091)
  t188 = extract<39:32>(v3091)
  t189 = extract<31:24>(v3091)
  t190 = extract<23:16>(v3091)
  t191 = extract<15:8>(v3091)
  t192 = extract<63:56>(v3117)
  t193 = extract<55:48>(v3117)
  t194 = extract<47:40>(v3117)
  t195 = extract<39:32>(v3117)
  t196 = extract<31:24>(v3117)
  t197 = extract<23:16>(v3117)
  t198 = extract<15:8>(v3117)
  t199 = extract<63:56>(v3130)
  t200 = extract<55:48>(v3130)
  t201 = extract<47:40>(v3130)
  t202 = extract<39:32>(v3130)
  t203 = extract<31:24>(v3130)
  t204 = extract<23:16>(v3130)
  t205 = extract<15:8>(v3130)
  t206 = extract<63:56>(v3143)
  t207 = extract<55:48>(v3143)
  t208 = extract<47:40>(v3143)
  t209 = extract<39:32>(v3143)
  t210 = extract<31:24>(v3143)
  t211 = extract<23:16>(v3143)
  t212 = extract<15:8>(v3143)
  t213 = extract<31:0>(v5830)
  t214 = (v5832 & 0x400)
  t215 = (v5835 + v5835)
  t216 = extract<31:0>((v5830 + v4641))
  t217 = (v5852 - v5843)
  t218 = (extract<31:0>(v5877) & 0x300000)
  t219 = (v5949 & 0x3ffffff)
  t220 = (v5852 & 0x3ffffff)
  t221 = (v5857 & 0x3ffffff)
  t222 = extract<31:0>(v5987)
  t223 = (v5994 & 0x3ffffff)
  t224 = (extract<31:0>(v5987) + 0x180000)
  t225 = (v5952 - v5960)
  t226 = (v5968 - v5960)
  t227 = (v6005 + extract<31:0>(v6029))
  t228 = (v6048 & 0x3ffffff)
  t229 = (v6048 - v5884)
  t230 = (v6067 - extract<31:0>(v6046))
  t231 = (0x3ffffff & v6076)
  t232 = (v5997 - v6059)
  t233 = (0x180000 + extract<31:0>(v6029))
  t234 = (v6163 & 0x3ffffff)
  t235 = (extract<31:0>(v6186) & extract<31:0>(v6029))
  t236 = (v6188 | extract<31:0>(v6161))
  t237 = (v6085 - v6059)
  t238 = (v5884 + extract<31:0>(v6046))
  t239 = -(v6221)
  t240 = (v6230 & 0x3ffffff)
  t241 = (extract<31:0>(v6253) & extract<31:0>(v6046))
  t242 = (v6255 | extract<31:0>(v6219))
  t243 = extract<31:0>(v6139)
  t244 = (v6279 + v6196)
  t245 = (v6288 - v6263)
  t246 = (v6554 - v6545)
  t247 = (extract<31:0>(v6586) + zext<?>(v6602))
  t248 = extract<63:56>(v6662)
  t249 = extract<55:48>(v6662)
  t250 = extract<47:40>(v6662)
  t251 = extract<39:32>(v6662)
  t252 = extract<31:24>(v6662)
  t253 = extract<23:16>(v6662)
  t254 = extract<15:8>(v6662)
  t255 = extract<63:56>(v6688)
  t256 = extract<55:48>(v6688)
  t257 = extract<47:40>(v6688)
  t258 = extract<39:32>(v6688)
  t259 = extract<31:24>(v6688)
  t260 = extract<23:16>(v6688)
  t261 = extract<15:8>(v6688)
  t262 = extract<63:56>(v6710)
  t263 = extract<55:48>(v6710)
  t264 = extract<47:40>(v6710)
  t265 = extract<39:32>(v6710)
  t266 = extract<31:24>(v6710)
  t267 = extract<23:16>(v6710)
  t268 = extract<15:8>(v6710)
  t269 = extract<63:56>(v6837)
  t270 = extract<55:48>(v6837)
  t271 = extract<47:40>(v6837)
  t272 = extract<39:32>(v6837)
  t273 = extract<31:24>(v6837)
  t274 = extract<23:16>(v6837)
  t275 = extract<15:8>(v6837)
  t276 = extract<63:56>(v7031)
  t277 = extract<55:48>(v7031)
  t278 = extract<47:40>(v7031)
  t279 = extract<39:32>(v7031)
  t280 = extract<31:24>(v7031)
  t281 = extract<23:16>(v7031)
  t282 = extract<15:8>(v7031)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417df434: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419d7fc8: mov rbp, rsp
    rbp = v2770;

    // 0x1419d7fd2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419d7fdd: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1419d7fe6: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1419d7fee: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1419d8032: mov rcx, rdx
    rcx = v2818;

    // 0x1419d8035: mov r8, rdx
    r8 = v2818;

    // 0x1419d8068: mov rdi, rdx
    rdi = v2939;

    // 0x1419d8086: imul rdx, rsi
    rdx = t1;

    // 0x1419d8091: sub rdx, r13
    rdx = t2;

    // 0x1419d8094: add rdx, rcx
    rdx = t3;

    // 0x1419d8097: sub rdx, rax
    rdx = v2988;

    // 0x1419d80a4: add rcx, rdx
    rcx = t4;

    // 0x1419d80a7: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1419d80b3: add rax, r13
    rax = v2875;

    // 0x1419d80c6: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1419d80cf: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1419d80de: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1419d80ed: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1419d80fc: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1419d8108: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1419d8117: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1419d8126: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1419d8166: mov r10, r11
    r10 = v3156;

    // 0x1419d8169: xor r10, r9
    r10 = v3207;

    // 0x1419d8170: mov rcx, r10
    rcx = v3218;

    // 0x1419d8177: mov rdx, r10
    rdx = v3218;

    // 0x1419d819f: mov r10, r11
    r10 = v3156;

    // 0x1419d81a2: mov r9, r11
    r9 = v3156;

    // 0x1419d81a5: xor r9, rdi
    r9 = v3268;

    // 0x1419d81ac: mov rcx, r9
    rcx = v3281;

    // 0x1419d81b3: mov rax, r9
    rax = v3281;

    // 0x1419d81d4: mov r11, rcx
    r11 = v3330;

    // 0x1419d81e8: mov rdi, r10
    rdi = v3270;

    // 0x1419d81eb: mov r15, r10
    r15 = v3270;

    // 0x1419d81ee: xor rdi, rdx
    rdi = v3350;

    // 0x1419d81f5: mov rcx, rdi
    rcx = v3363;

    // 0x1419d81fc: mov r9, rdi
    r9 = v3363;

    // 0x1419d822b: mov r10, r13
    r10 = v2875;

    // 0x1419d8240: mov r9, r15
    r9 = v3354;

    // 0x1419d8243: xor r9, rdi
    r9 = v3467;

    // 0x1419d824a: mov rcx, r9
    rcx = v3478;

    // 0x1419d8251: mov r11, r9
    r11 = v3478;

    // 0x1419d82ad: mov rdi, r15
    rdi = v3354;

    // 0x1419d82b0: xor rdi, rdx
    rdi = v3583;

    // 0x1419d82b7: mov rcx, rdi
    rcx = v3594;

    // 0x1419d82be: mov rax, rdi
    rax = v3594;

    // 0x1419d82d2: mov r11, r15
    r11 = v3354;

    // 0x1419d82d5: xor r11, r9
    r11 = v3623;

    // 0x1419d82dc: mov rcx, r11
    rcx = v3634;

    // 0x1419d82e3: mov rbx, r11
    rbx = v3634;

    // 0x1419d8319: mov r9, r15
    r9 = v3354;

    // 0x1419d831c: xor r9, rdx
    r9 = v3701;

    // 0x1419d8323: mov rcx, r9
    rcx = v3723;

    // 0x1419d832a: mov r11, r9
    r11 = v3723;

    // 0x1419d8331: shr r11, cl
    r11 = v3738;

    // 0x1419d834f: mov rbx, r13
    rbx = v3549;

    // 0x1419d835a: add rsi, r14
    rsi = v3441;

    // 0x1419d835d: mov r13, qword ptr [rbp - 0x20]
    r13 = v2853;

    // 0x1419d8365: add r10, rsi
    r10 = v3449;

    // 0x1419d836e: or rcx, rdi
    rcx = v3694;

    // 0x1419d837e: mov r9, r15
    r9 = v3354;

    // 0x1419d8381: xor r9, rdi
    r9 = v3856;

    // 0x1419d8388: mov rcx, r9
    rcx = v3867;

    // 0x1419d838f: mov r11, r9
    r11 = v3867;

    // 0x1419d83ba: imul r8, rcx
    r8 = v3575;

    // 0x1419d83be: mov rdi, rcx
    rdi = v3928;

    // 0x1419d83c8: sub r8, rsi
    r8 = v3952;

    // 0x1419d83d9: mov r14, qword ptr [rbp - 0x68]
    r14 = v2820;

    // 0x1419d83e0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3180;

    // 0x1419d843c: mov rdx, r8
    rdx = v4002;

    // 0x1419d8443: add rdx, rcx
    rdx = v4039;

    // 0x1419d8446: imul rsi, rdi
    rsi = v4066;

    // 0x1419d8451: sub rsi, rdx
    rsi = v4092;

    // 0x1419d8454: add rdx, rax
    rdx = v4019;

    // 0x1419d8457: mov r8, qword ptr [rbp - 0x10]
    r8 = v2939;

    // 0x1419d845f: add rdx, rsi
    rdx = v4112;

    // 0x1419d846b: mov r15, qword ptr [rbp - 0x80]
    r15 = v3104;

    // 0x1419d846f: mov rbx, r15
    rbx = v4147;

    // 0x1419d8475: mov rdx, r15
    rdx = v4147;

    // 0x1419d8486: mov rcx, rsi
    rcx = v4174;

    // 0x1419d8494: mov rax, r9
    rax = v4187;

    // 0x1419d84a2: add rax, r13
    rax = v4200;

    // 0x1419d84a5: mov r11, rax
    r11 = v4204;

    // 0x1419d84a8: add rax, rcx
    rax = v4180;

    // 0x1419d84b5: mov rdi, rax
    rdi = v4214;

    // 0x1419d84bb: add rdi, rdi
    rdi = v4226;

    // 0x1419d84be: add rcx, rax
    rcx = v4222;

    // 0x1419d84c1: mov r10, rcx
    r10 = v4241;

    // 0x1419d84c4: sub rcx, rdi
    rcx = v4241;

    // 0x1419d84d1: mov r14, rax
    r14 = v4214;

    // 0x1419d84dd: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3960;

    // 0x1419d852e: mov r8, r12
    r8 = v4321;

    // 0x1419d8572: mov r14, qword ptr [rbp - 0x68]
    r14 = v2820;

    // 0x1419d8586: mov rax, qword ptr [rbp - 0x90]
    rax = v3078;

    // 0x1419d8590: mov rdi, r8
    rdi = v4519;

    // 0x1419d85ad: mov r8, qword ptr [rbp - 0x20]
    r8 = v2853;

    // 0x1419d85b5: sub rdx, rcx
    rdx = v4587;

    // 0x1419d85ca: add r15, rdi
    r15 = v4557;

    // 0x1419d85cd: add r15, rcx
    r15 = v4623;

    // 0x1419d85da: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3039;

    // 0x1419d85e1: mov rsi, r12
    rsi = v4641;

    // 0x1419d85eb: mov rcx, rsi
    rcx = v4652;

    // 0x1419d85f2: mov rax, rsi
    rax = v4652;

    // 0x1419d8606: mov r9, r12
    r9 = v4641;

    // 0x1419d8610: mov rcx, r9
    rcx = v4692;

    // 0x1419d8617: mov r10, r9
    r10 = v4692;

    // 0x1419d8639: mov rdi, r12
    rdi = v4641;

    // 0x1419d8643: mov rcx, rdi
    rcx = v4754;

    // 0x1419d864a: mov rdx, rdi
    rdx = v4754;

    // 0x1419d8668: mov rdi, r12
    rdi = v4641;

    // 0x1419d8672: mov rcx, rdi
    rcx = v4812;

    // 0x1419d8679: mov r9, rdi
    r9 = v4812;

    // 0x1419d86d1: mov r9, r12
    r9 = v4641;

    // 0x1419d86db: mov rcx, r9
    rcx = v4932;

    // 0x1419d86e2: mov r10, r9
    r10 = v4932;

    // 0x1419d86e9: shr r10, cl
    r10 = v4947;

    // 0x1419d8714: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3354;

    // 0x1419d8718: mov rdi, rbx
    rdi = v5000;

    // 0x1419d871b: xor rdi, rax
    rdi = v4998;

    // 0x1419d8722: mov rcx, rdi
    rcx = v5011;

    // 0x1419d8729: mov r9, rdi
    r9 = v5011;

    // 0x1419d8733: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3821;

    // 0x1419d8737: mov r10, qword ptr [rbp - 0x18]
    r10 = v4286;

    // 0x1419d875f: mov r13, r14
    r13 = v4528;

    // 0x1419d8762: mov r14, r8
    r14 = v4595;

    // 0x1419d8776: sub rsi, rdx
    rsi = v5121;

    // 0x1419d877d: add rsi, rdx
    rsi = v5093;

    // 0x1419d8780: sub r9, rsi
    r9 = v5086;

    // 0x1419d879a: mov r9, rbx
    r9 = v5000;

    // 0x1419d879d: xor r9, rdx
    r9 = v5161;

    // 0x1419d87a4: mov rcx, r9
    rcx = v5172;

    // 0x1419d87ab: mov rax, r9
    rax = v5172;

    // 0x1419d87c2: mov r11, rbx
    r11 = v5000;

    // 0x1419d87c5: mov r8, rbx
    r8 = v5000;

    // 0x1419d87c8: xor r11, r10
    r11 = v5208;

    // 0x1419d87cf: mov rcx, r11
    rcx = v5221;

    // 0x1419d87d6: mov r9, r11
    r9 = v5221;

    // 0x1419d87f8: mov r10, rbx
    r10 = v5000;

    // 0x1419d87fb: xor r10, rdx
    r10 = v5272;

    // 0x1419d8802: mov rcx, r10
    rcx = v5283;

    // 0x1419d8809: mov r11, r10
    r11 = v5283;

    // 0x1419d8810: shr r11, cl
    r11 = v5298;

    // 0x1419d8820: mov r9, rcx
    r9 = v5314;

    // 0x1419d8845: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3549;

    // 0x1419d8849: mov rbx, r14
    rbx = v5101;

    // 0x1419d8856: mov rcx, r9
    rcx = v5321;

    // 0x1419d8869: mov r10, r8
    r10 = v5212;

    // 0x1419d886c: xor r10, r9
    r10 = v5409;

    // 0x1419d8873: mov rcx, r10
    rcx = v5420;

    // 0x1419d887a: mov r11, r10
    r11 = v5420;

    // 0x1419d888e: mov r14, qword ptr [rbp - 0x30]
    r14 = v4126;

    // 0x1419d889d: mov rcx, rbx
    rcx = v5374;

    // 0x1419d88c3: mov r10, rdx
    r10 = v5517;

    // 0x1419d88d0: mov r11, r8
    r11 = v5212;

    // 0x1419d88d3: xor r8, rdx
    r8 = v5526;

    // 0x1419d88da: mov rcx, r8
    rcx = v5537;

    // 0x1419d88e1: mov r9, r8
    r9 = v5537;

    // 0x1419d88f5: add rdi, rsi
    rdi = v5135;

    // 0x1419d88f8: sub r9, rdi
    r9 = v5577;

    // 0x1419d8912: mov r8, r11
    r8 = v5528;

    // 0x1419d8915: xor r8, rsi
    r8 = v5610;

    // 0x1419d891c: mov rcx, r8
    rcx = v5621;

    // 0x1419d8923: mov rdx, r8
    rdx = v5621;

    // 0x1419d8940: sub rdx, rdi
    rdx = v5661;

    // 0x1419d8943: add rdi, rax
    rdi = v5679;

    // 0x1419d8946: sub rdx, rax
    rdx = v5683;

    // 0x1419d8949: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3928;

    // 0x1419d894d: mov rax, qword ptr [rbp - 0x10]
    rax = v2939;

    // 0x1419d8964: sub rcx, rdi
    rcx = v5736;

    // 0x1419d8972: sub rdx, rcx
    rdx = v5699;

    // 0x1419d8982: add rdi, qword ptr [rbp - 0x98]
    rdi = v2792;

    // 0x1419d8989: add rdi, rcx
    rdi = v5781;

    // 0x1419d899d: add rdi, rax
    rdi = v5803;

    // 0x1419d89a4: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3065;

    // 0x1419d89ab: mov ecx, r8d
    rcx = t5;

    // 0x1419d89ae: and ecx, r12d
    rcx = t6;

    // 0x1419d89b1: add ecx, ecx
    rcx = t7;

    // 0x1419d89b3: lea r13d, [r8 + r12]
    r13 = t8;

    // 0x1419d89b7: mov eax, r13d
    rax = t8;

    // 0x1419d89ba: sub r13d, ecx
    r13 = t9;

    // 0x1419d89bd: mov rcx, r12
    rcx = v4641;

    // 0x1419d89c4: mov r11, r8
    r11 = v5830;

    // 0x1419d89c7: shr r11, 0x19
    r11 = t10;

    // 0x1419d89cb: and r11d, ecx
    r11 = t11;

    // 0x1419d89ce: mov r15, qword ptr [rbp - 0x58]
    r15 = v3052;

    // 0x1419d89d2: mov r14, qword ptr [rbp - 0x60]
    r14 = v2805;

    // 0x1419d89d6: sub r14, r15
    r14 = t12;

    // 0x1419d89d9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5103;

    // 0x1419d89e5: add r15, rcx
    r15 = v5892;

    // 0x1419d89e8: or r10, qword ptr [rbp - 0x28]
    r10 = v5376;

    // 0x1419d89f5: mov edi, r8d
    rdi = t13;

    // 0x1419d89f8: and edi, ecx
    rdi = t14;

    // 0x1419d89fa: and eax, ecx
    rax = t15;

    // 0x1419d89fc: and r13d, ecx
    r13 = t16;

    // 0x1419d89ff: mov rdx, r12
    rdx = v4641;

    // 0x1419d8a06: mov r10, r8
    r10 = v5830;

    // 0x1419d8a09: shr r10, 0x1a
    r10 = t17;

    // 0x1419d8a0d: mov r9d, r10d
    r9 = t18;

    // 0x1419d8a10: and r9d, ecx
    r9 = t19;

    // 0x1419d8a13: add r10d, edx
    r10 = t20;

    // 0x1419d8a1a: seta sil
    rsi = t21;

    // 0x1419d8a23: seta bl
    rbx = t22;

    // 0x1419d8a26: add r10d, esi
    r10 = t23;

    // 0x1419d8a29: mov edi, r10d
    rdi = t23;

    // 0x1419d8a2c: and edi, ecx
    rdi = t24;

    // 0x1419d8a2e: sub r10d, r11d
    r10 = t25;

    // 0x1419d8a31: sub r10d, ebx
    r10 = t26;

    // 0x1419d8a34: and ecx, r10d
    rcx = t27;

    // 0x1419d8a37: shl r10, 0x1a
    r10 = t28;

    // 0x1419d8a3b: or r13, r10
    r13 = t29;

    // 0x1419d8a3e: mov r10, r12
    r10 = v4641;

    // 0x1419d8a45: mov rax, r8
    rax = v5830;

    // 0x1419d8a48: shr r8, 0x33
    r8 = t30;

    // 0x1419d8a53: shr rax, 0x34
    rax = t31;

    // 0x1419d8a5d: seta r12b
    r12 = t32;

    // 0x1419d8a61: add edx, esi
    rdx = t33;

    // 0x1419d8a6c: sete r9b
    r9 = t34;

    // 0x1419d8a70: and r9d, esi
    r9 = t35;

    // 0x1419d8a73: or r9d, r12d
    r9 = t36;

    // 0x1419d8a7a: seta dl
    rdx = t37;

    // 0x1419d8a7d: add r11d, ebx
    r11 = t38;

    // 0x1419d8a80: neg r11d
    r11 = t39;

    // 0x1419d8a8c: sete cl
    rcx = t40;

    // 0x1419d8a8f: and ecx, ebx
    rcx = t41;

    // 0x1419d8a91: or ecx, edx
    rcx = t42;

    // 0x1419d8a93: add ecx, r8d
    rcx = t42;

    // 0x1419d8a96: add eax, r10d
    rax = t43;

    // 0x1419d8a99: add eax, r9d
    rax = t44;

    // 0x1419d8a9c: sub eax, ecx
    rax = t45;

    // 0x1419d8aa8: and rcx, r13
    rcx = t46;

    // 0x1419d8aab: shl rax, 0x34
    rax = t47;

    // 0x1419d8aaf: sub rcx, r15
    rcx = t48;

    // 0x1419d8ab2: add rcx, rax
    rcx = t49;

    // 0x1419d8ab5: sub r14, qword ptr [rbp - 0x60]
    r14 = v5896;

    // 0x1419d8ab9: mov r12, qword ptr [rbp - 0x58]
    r12 = v5929;

    // 0x1419d8ac1: add r15, rcx
    r15 = v5921;

    // 0x1419d8ac4: sub r14, rcx
    r14 = v6338;

    // 0x1419d8ad1: add r11, r14
    r11 = t50;

    // 0x1419d8ade: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2820;

    // 0x1419d8af2: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3130;

    // 0x1419d8af9: imul rax, r10
    rax = t51;

    // 0x1419d8afd: add rax, qword ptr [rbp - 0xd8]
    rax = t52;

    // 0x1419d8b0e: mov r9, qword ptr [rbp - 0x78]
    r9 = v3354;

    // 0x1419d8b12: mov rdi, r9
    rdi = v6415;

    // 0x1419d8b15: xor rdi, rdx
    rdi = v6413;

    // 0x1419d8b1c: mov rcx, rdi
    rcx = v6426;

    // 0x1419d8b23: mov rsi, rdi
    rsi = v6426;

    // 0x1419d8b3a: xor r9, rdi
    r9 = v6462;

    // 0x1419d8b41: mov rcx, r9
    rcx = v6471;

    // 0x1419d8b48: mov r8, r9
    r8 = v6471;

    // 0x1419d8b4f: shr r8, cl
    r8 = v6486;

    // 0x1419d8b84: mov rdx, rsi
    rdx = v6533;

    // 0x1419d8b8a: lea rdi, [rsi + rax]
    rdi = t53;

    // 0x1419d8b8e: and rdi, rcx
    rdi = t54;

    // 0x1419d8b91: mov r8, qword ptr [rbp - 0x10]
    r8 = v5746;

    // 0x1419d8b9b: mov r9, rbx
    r9 = v6380;

    // 0x1419d8ba4: shr rax, 0x2a
    rax = t55;

    // 0x1419d8baf: adc esi, eax
    rsi = t56;

    // 0x1419d8bb1: shl rsi, 0x2a
    rsi = t57;

    // 0x1419d8bb5: or rsi, rdi
    rsi = t58;

    // 0x1419d8bb8: sar rsi, cl
    rsi = t59;

    // 0x1419d8bbb: sub rsi, r15
    rsi = t60;

    // 0x1419d8bbe: lea rax, [r15 + r11]
    rax = v6352;

    // 0x1419d8bc2: sub rsi, r11
    rsi = v6638;

    // 0x1419d8bc5: mov r11, qword ptr [rbp - 0x70]
    r11 = v5711;

    // 0x1419d8bcd: add rsi, rax
    rsi = v6646;

    // 0x1419d8bd0: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5044;

    // 0x1419d8bd7: mov rax, rbx
    rax = v6670;

    // 0x1419d8bda: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3014;

    // 0x1419d8be1: sub rax, rcx
    rax = t61;

    // 0x1419d8be8: add rax, rcx
    rax = v6674;

    // 0x1419d8beb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3091;

    // 0x1419d8bf2: sub r10, rcx
    r10 = t62;

    // 0x1419d8bf9: add r10, rcx
    r10 = v6696;

    // 0x1419d8bfc: mov r15, qword ptr [rbp - 0x18]
    r15 = v5103;

    // 0x1419d8c00: mov rcx, r15
    rcx = v6718;

    // 0x1419d8c03: or rcx, r8
    rcx = v6561;

    // 0x1419d8c06: or rcx, r12
    rcx = v6346;

    // 0x1419d8c13: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3104;

    // 0x1419d8c1b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4519;

    // 0x1419d8c2c: sub rdx, rdi
    rdx = v6758;

    // 0x1419d8c33: add rdx, rdi
    rdx = v6754;

    // 0x1419d8c36: add rdx, r8
    rdx = v6744;

    // 0x1419d8c5a: mov rdi, rcx
    rdi = v6813;

    // 0x1419d8c5d: mov r8, qword ptr [rbp - 0x108]
    r8 = v3117;

    // 0x1419d8c64: sub rdi, r8
    rdi = t63;

    // 0x1419d8c6b: add rdi, r8
    rdi = v6823;

    // 0x1419d8c6e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3527;

    // 0x1419d8c7c: mov r9, qword ptr [rbp - 0x110]
    r9 = v3143;

    // 0x1419d8c83: sub r9, rbx
    r9 = v6854;

    // 0x1419d8c86: mov r14, rbx
    r14 = v6670;

    // 0x1419d8c93: mov r12, qword ptr [rbp - 0x20]
    r12 = v5493;

    // 0x1419d8ca9: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1419d8cad: mov r13, qword ptr [rbp - 0x40]
    r13 = v5811;

    // 0x1419d8cd7: setne al
    rax = t64;

    // 0x1419d8cda: or al, r8b
    rax = t64;

    // 0x1419d8ce5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5746;

    // 0x1419d8ce9: or rax, rdi
    rax = v6983;

    // 0x1419d8cec: imul rax, r9
    rax = v6856;

    // 0x1419d8cf0: sub rcx, r14
    rcx = v6813;

    // 0x1419d8cf3: sub rcx, rax
    rcx = t65;

    // 0x1419d8cfa: add rcx, rax
    rcx = v6999;

    // 0x1419d8cfd: add rcx, r14
    rcx = v7023;

    // 0x1419d8d12: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4877;

    // 0x1419d8d20: add rax, rcx
    rax = v7052;

    // 0x1419d8d48: mov r9, rdi
    r9 = v6990;

    // 0x1419d8d4b: add rdx, rcx
    rdx = v7094;

    // 0x1419d8d60: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5057;

    // 0x1419d8d80: add rcx, rdx
    rcx = v7141;

    // 0x1419d8d87: sub rdx, rcx
    rdx = v7137;

    // 0x1419d8d94: add rsi, rdx
    rsi = v7163;

    // 0x1419d8d9c: sub rdx, rsi
    rdx = v7155;

    // 0x1419d8da9: add rdi, rdx
    rdi = v7185;

    // 0x1419d8db1: sub rdx, rdi
    rdx = v7177;

    // 0x1419d8dbe: add r8, rdx
    r8 = v7207;

    // 0x1419d8dcc: sub rdx, r8
    rdx = v7199;

    // 0x1419d8dd9: add r9, rdx
    r9 = v7237;

    // 0x1419d8de0: add rax, qword ptr [rbp - 0x90]
    rax = v3078;

    // 0x1419d8de7: add rax, rcx
    rax = v7251;

    // 0x1419d8dea: add rax, rsi
    rax = v7259;

    // 0x1419d8ded: add rax, rdi
    rax = v7267;

    // 0x1419d8df0: add rax, r8
    rax = v7275;

    // 0x1419d8df3: add rax, r9
    rax = v7283;

    // 0x1419d8e0d: pop rbp
    rbp = v2057;

    // 0x14039d7aa: mov rsp, r12
    rsp = v6900;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6662;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6688;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6710;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6786;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6837;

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
    rdx = v7031;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039d7ba: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t66;
    *(uint8_t*)0x7fff001fee4e = t67;
    *(uint8_t*)0x7fff001fee4d = t68;
    *(uint8_t*)0x7fff001fee4c = t69;
    *(uint8_t*)0x7fff001fee4b = t70;
    *(uint8_t*)0x7fff001fee4a = t71;
    *(uint8_t*)0x7fff001fee49 = t72;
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
    *(uint8_t*)0x7fff001fee77 = t73;
    *(uint8_t*)0x7fff001fee76 = t74;
    *(uint8_t*)0x7fff001fee75 = t75;
    *(uint8_t*)0x7fff001fee74 = t76;
    *(uint8_t*)0x7fff001fee73 = t77;
    *(uint8_t*)0x7fff001fee72 = t78;
    *(uint8_t*)0x7fff001fee71 = t79;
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
    *(uint8_t*)0x7fff001fee97 = t80;
    *(uint8_t*)0x7fff001fee96 = t81;
    *(uint8_t*)0x7fff001fee95 = t82;
    *(uint8_t*)0x7fff001fee94 = t83;
    *(uint8_t*)0x7fff001fee93 = t84;
    *(uint8_t*)0x7fff001fee92 = t85;
    *(uint8_t*)0x7fff001fee91 = t86;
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
    *(uint8_t*)0x7fff001feecf = t87;
    *(uint8_t*)0x7fff001feece = t88;
    *(uint8_t*)0x7fff001feecd = t89;
    *(uint8_t*)0x7fff001feecc = t90;
    *(uint8_t*)0x7fff001feecb = t91;
    *(uint8_t*)0x7fff001feeca = t92;
    *(uint8_t*)0x7fff001feec9 = t93;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t94;
    *(uint8_t*)0x7fff001fee26 = t95;
    *(uint8_t*)0x7fff001fee25 = t96;
    *(uint8_t*)0x7fff001fee24 = t97;
    *(uint8_t*)0x7fff001fee23 = t98;
    *(uint8_t*)0x7fff001fee22 = t99;
    *(uint8_t*)0x7fff001fee21 = t100;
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
    *(uint8_t*)0x7fff001fef2f = t101;
    *(uint8_t*)0x7fff001fef2e = t102;
    *(uint8_t*)0x7fff001fef2d = t103;
    *(uint8_t*)0x7fff001fef2c = t104;
    *(uint8_t*)0x7fff001fef2b = t105;
    *(uint8_t*)0x7fff001fef2a = t106;
    *(uint8_t*)0x7fff001fef29 = t107;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t108;
    *(uint8_t*)0x7fff001fef3e = t109;
    *(uint8_t*)0x7fff001fef3d = t110;
    *(uint8_t*)0x7fff001fef3c = t111;
    *(uint8_t*)0x7fff001fef3b = t112;
    *(uint8_t*)0x7fff001fef3a = t113;
    *(uint8_t*)0x7fff001fef39 = t114;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t115;
    *(uint8_t*)0x7fff001fef46 = t116;
    *(uint8_t*)0x7fff001fef45 = t117;
    *(uint8_t*)0x7fff001fef44 = t118;
    *(uint8_t*)0x7fff001fef43 = t119;
    *(uint8_t*)0x7fff001fef42 = t120;
    *(uint8_t*)0x7fff001fef41 = t121;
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
    *(uint8_t*)0x7fff001fef67 = t122;
    *(uint8_t*)0x7fff001fef66 = t123;
    *(uint8_t*)0x7fff001fef65 = t124;
    *(uint8_t*)0x7fff001fef64 = t125;
    *(uint8_t*)0x7fff001fef63 = t126;
    *(uint8_t*)0x7fff001fef62 = t127;
    *(uint8_t*)0x7fff001fef61 = t128;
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
    *(uint8_t*)0x7fff001fef97 = t129;
    *(uint8_t*)0x7fff001fef96 = t130;
    *(uint8_t*)0x7fff001fef95 = t131;
    *(uint8_t*)0x7fff001fef94 = t132;
    *(uint8_t*)0x7fff001fef93 = t133;
    *(uint8_t*)0x7fff001fef92 = t134;
    *(uint8_t*)0x7fff001fef91 = t135;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t136;
    *(uint8_t*)0x7fff001fef9e = t137;
    *(uint8_t*)0x7fff001fef9d = t138;
    *(uint8_t*)0x7fff001fef9c = t139;
    *(uint8_t*)0x7fff001fef9b = t140;
    *(uint8_t*)0x7fff001fef9a = t141;
    *(uint8_t*)0x7fff001fef99 = t142;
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
    *(uint8_t*)0x7fff001fefb7 = t143;
    *(uint8_t*)0x7fff001fefb6 = t144;
    *(uint8_t*)0x7fff001fefb5 = t145;
    *(uint8_t*)0x7fff001fefb4 = t146;
    *(uint8_t*)0x7fff001fefb3 = t147;
    *(uint8_t*)0x7fff001fefb2 = t148;
    *(uint8_t*)0x7fff001fefb1 = t149;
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

    // 0x1403bb161: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417df445: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417df456: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419d7fc7: push rbp
    *(uint8_t*)0x7fff001fee37 = t122;
    *(uint8_t*)0x7fff001fee36 = t123;
    *(uint8_t*)0x7fff001fee35 = t124;
    *(uint8_t*)0x7fff001fee34 = t125;
    *(uint8_t*)0x7fff001fee33 = t126;
    *(uint8_t*)0x7fff001fee32 = t127;
    *(uint8_t*)0x7fff001fee31 = t128;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419d7fd6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xce;
    *(uint8_t*)0x7fff001fed9e = 0xb1;
    *(uint8_t*)0x7fff001fed9d = 0x65;
    *(uint8_t*)0x7fff001fed9c = 0x3c;
    *(uint8_t*)0x7fff001fed9b = 0x29;
    *(uint8_t*)0x7fff001fed9a = 0x45;
    *(uint8_t*)0x7fff001fed99 = 0x9d;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1419d7fe2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t150;
    *(uint8_t*)0x7fff001fedd6 = t151;
    *(uint8_t*)0x7fff001fedd5 = t152;
    *(uint8_t*)0x7fff001fedd4 = t153;
    *(uint8_t*)0x7fff001fedd3 = t154;
    *(uint8_t*)0x7fff001fedd2 = t155;
    *(uint8_t*)0x7fff001fedd1 = t156;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1419d8000: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf0d572570d83c5d5;

    // 0x1419d8003: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1419d8013: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf0d572570d83c5d6;

    // 0x1419d801a: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2853;

    // 0x1419d8038: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x1419d8062: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xab448ffb6592cff6;

    // 0x1419d806b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2939;

    // 0x1419d808a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t157;
    *(uint8_t*)0x7fff001fed5e = t158;
    *(uint8_t*)0x7fff001fed5d = t159;
    *(uint8_t*)0x7fff001fed5c = t160;
    *(uint8_t*)0x7fff001fed5b = t161;
    *(uint8_t*)0x7fff001fed5a = t162;
    *(uint8_t*)0x7fff001fed59 = t163;
    *(uint64_t*)0x7fff001fed58 = v2965;

    // 0x1419d80ac: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t164;
    *(uint8_t*)0x7fff001fed36 = t165;
    *(uint8_t*)0x7fff001fed35 = t166;
    *(uint8_t*)0x7fff001fed34 = t167;
    *(uint8_t*)0x7fff001fed33 = t168;
    *(uint8_t*)0x7fff001fed32 = t169;
    *(uint8_t*)0x7fff001fed31 = t170;
    *(uint64_t*)0x7fff001fed30 = v3014;

    // 0x1419d80bf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3039;

    // 0x1419d80cb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t171;
    *(uint8_t*)0x7fff001fedde = t172;
    *(uint8_t*)0x7fff001feddd = t173;
    *(uint8_t*)0x7fff001feddc = t174;
    *(uint8_t*)0x7fff001feddb = t175;
    *(uint8_t*)0x7fff001fedda = t176;
    *(uint8_t*)0x7fff001fedd9 = t177;
    *(uint64_t*)0x7fff001fedd8 = v3052;

    // 0x1419d80d7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t178;
    *(uint8_t*)0x7fff001fed6e = t179;
    *(uint8_t*)0x7fff001fed6d = t180;
    *(uint8_t*)0x7fff001fed6c = t181;
    *(uint8_t*)0x7fff001fed6b = t182;
    *(uint8_t*)0x7fff001fed6a = t183;
    *(uint8_t*)0x7fff001fed69 = t184;
    *(uint64_t*)0x7fff001fed68 = v3065;

    // 0x1419d80e6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3078;

    // 0x1419d80f5: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t185;
    *(uint8_t*)0x7fff001fed3e = t186;
    *(uint8_t*)0x7fff001fed3d = t187;
    *(uint8_t*)0x7fff001fed3c = t188;
    *(uint8_t*)0x7fff001fed3b = t189;
    *(uint8_t*)0x7fff001fed3a = t190;
    *(uint8_t*)0x7fff001fed39 = t191;
    *(uint64_t*)0x7fff001fed38 = v3091;

    // 0x1419d8104: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3104;

    // 0x1419d8110: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t192;
    *(uint8_t*)0x7fff001fed2e = t193;
    *(uint8_t*)0x7fff001fed2d = t194;
    *(uint8_t*)0x7fff001fed2c = t195;
    *(uint8_t*)0x7fff001fed2b = t196;
    *(uint8_t*)0x7fff001fed2a = t197;
    *(uint8_t*)0x7fff001fed29 = t198;
    *(uint64_t*)0x7fff001fed28 = v3117;

    // 0x1419d811f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t199;
    *(uint8_t*)0x7fff001fed66 = t200;
    *(uint8_t*)0x7fff001fed65 = t201;
    *(uint8_t*)0x7fff001fed64 = t202;
    *(uint8_t*)0x7fff001fed63 = t203;
    *(uint8_t*)0x7fff001fed62 = t204;
    *(uint8_t*)0x7fff001fed61 = t205;
    *(uint64_t*)0x7fff001fed60 = v3130;

    // 0x1419d812e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t206;
    *(uint8_t*)0x7fff001fed26 = t207;
    *(uint8_t*)0x7fff001fed25 = t208;
    *(uint8_t*)0x7fff001fed24 = t209;
    *(uint8_t*)0x7fff001fed23 = t210;
    *(uint8_t*)0x7fff001fed22 = t211;
    *(uint8_t*)0x7fff001fed21 = t212;
    *(uint64_t*)0x7fff001fed20 = v3143;

    // 0x1419d8147: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x83;
    *(uint8_t*)0x7fff001fedce = 0x90;
    *(uint8_t*)0x7fff001fedcd = 0xb6;
    *(uint8_t*)0x7fff001fedcc = 0x17;
    *(uint8_t*)0x7fff001fedcb = 0x11;
    *(uint8_t*)0x7fff001fedca = 0xd3;
    *(uint8_t*)0x7fff001fedc9 = 0x33;
    *(uint64_t*)0x7fff001fedc8 = v2820;

    // 0x1419d8158: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3180;

    // 0x1419d81d7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xbf;
    *(uint8_t*)0x7fff001fed4e = 0xa4;
    *(uint8_t*)0x7fff001fed4d = 0xbd;
    *(uint8_t*)0x7fff001fed4c = 0x98;
    *(uint8_t*)0x7fff001fed4b = 0x34;
    *(uint8_t*)0x7fff001fed4a = 0x2a;
    *(uint8_t*)0x7fff001fed49 = 0x7a;
    *(uint64_t*)0x7fff001fed48 = v3330;

    // 0x1419d8210: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3317;

    // 0x1419d8221: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x97;
    *(uint8_t*)0x7fff001fed46 = 0x42;
    *(uint8_t*)0x7fff001fed45 = 0x14;
    *(uint8_t*)0x7fff001fed44 = 0x47;
    *(uint8_t*)0x7fff001fed43 = 0xc4;
    *(uint8_t*)0x7fff001fed42 = 0x45;
    *(uint8_t*)0x7fff001fed41 = 0x42;
    *(uint64_t*)0x7fff001fed40 = v3423;

    // 0x1419d8272: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x21;
    *(uint8_t*)0x7fff001fed56 = 0xfe;
    *(uint8_t*)0x7fff001fed55 = 0x47;
    *(uint8_t*)0x7fff001fed54 = 0xa;
    *(uint8_t*)0x7fff001fed53 = 0x3e;
    *(uint8_t*)0x7fff001fed52 = 0x2b;
    *(uint8_t*)0x7fff001fed51 = 0xa1;
    *(uint64_t*)0x7fff001fed50 = v3527;

    // 0x1419d8315: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3354;

    // 0x1419d833b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3670;

    // 0x1419d8352: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3549;

    // 0x1419d8368: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3821;

    // 0x1419d83ad: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419d83c1: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3928;

    // 0x1419d83cb: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3960;

    // 0x1419d8462: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4126;

    // 0x1419d84e5: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4286;

    // 0x1419d84e9: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1419d84ff: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419d8537: cmp r13, r11
    *(bytes<0>*)<sym> = v4200;

    // 0x1419d853e: cmp r12, r11
    *(bytes<0>*)<sym> = v4321;

    // 0x1419d8551: cmp r10, r14
    *(bytes<0>*)<sym> = v4270;

    // 0x1419d8593: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xf;
    *(uint8_t*)0x7fff001fed76 = 0x7b;
    *(uint8_t*)0x7fff001fed75 = 0x5c;
    *(uint8_t*)0x7fff001fed74 = 0xc7;
    *(uint8_t*)0x7fff001fed73 = 0x47;
    *(uint8_t*)0x7fff001fed72 = 0x63;
    *(uint8_t*)0x7fff001fed71 = 0xe2;
    *(uint64_t*)0x7fff001fed70 = v4519;

    // 0x1419d86aa: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x51;
    *(uint8_t*)0x7fff001fed7e = 0x29;
    *(uint8_t*)0x7fff001fed7d = 0xb6;
    *(uint8_t*)0x7fff001fed7c = 0x47;
    *(uint8_t*)0x7fff001fed7b = 0x37;
    *(uint8_t*)0x7fff001fed7a = 0x72;
    *(uint8_t*)0x7fff001fed79 = 0x2;
    *(uint64_t*)0x7fff001fed78 = v4877;

    // 0x1419d8703: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf48a56d7aefb051d;

    // 0x1419d873f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5044;

    // 0x1419d8749: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5057;

    // 0x1419d8768: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5103;

    // 0x1419d8823: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x45;
    *(uint8_t*)0x7fff001fedfe = 0x95;
    *(uint8_t*)0x7fff001fedfd = 0x6f;
    *(uint8_t*)0x7fff001fedfc = 0x72;
    *(uint8_t*)0x7fff001fedfb = 0xeb;
    *(uint8_t*)0x7fff001fedfa = 0x89;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v5314;

    // 0x1419d883e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xbf;
    *(uint8_t*)0x7fff001fed8e = 0xcd;
    *(uint8_t*)0x7fff001fed8d = 0x39;
    *(uint8_t*)0x7fff001fed8c = 0x1a;
    *(uint8_t*)0x7fff001fed8b = 0x3b;
    *(uint8_t*)0x7fff001fed8a = 0x41;
    *(uint8_t*)0x7fff001fed89 = 0x71;
    *(uint64_t*)0x7fff001fed88 = v5354;

    // 0x1419d884e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5376;

    // 0x1419d8892: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0x5c;
    *(uint8_t*)0x7fff001ff00c = 0xc7;
    *(uint8_t*)0x7fff001ff00b = 0x47;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xe2;
    *(uint64_t*)0x7fff001ff008 = v4631;

    // 0x1419d88b2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xdf;
    *(uint8_t*)0x7fff001fee16 = 0x15;
    *(uint8_t*)0x7fff001fee15 = 0x1d;
    *(uint8_t*)0x7fff001fee14 = 0x1c;
    *(uint8_t*)0x7fff001fee13 = 0x54;
    *(uint8_t*)0x7fff001fee12 = 0xd8;
    *(uint8_t*)0x7fff001fee11 = 0xbc;
    *(uint64_t*)0x7fff001fee10 = v5493;

    // 0x1419d8938: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5524;

    // 0x1419d8953: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5711;

    // 0x1419d896a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5746;

    // 0x1419d89a0: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x84;
    *(uint8_t*)0x7fff001fedf6 = 0xc9;
    *(uint8_t*)0x7fff001fedf5 = 0xcc;
    *(uint8_t*)0x7fff001fedf4 = 0x6e;
    *(uint8_t*)0x7fff001fedf3 = 0x1d;
    *(uint8_t*)0x7fff001fedf2 = 0x64;
    *(uint8_t*)0x7fff001fedf1 = 0xbd;
    *(uint64_t*)0x7fff001fedf0 = v5811;

    // 0x1419d89ab: mov ecx, r8d
    *(bytes<0>*)<sym> = t213;

    // 0x1419d89ae: and ecx, r12d
    *(bytes<0>*)<sym> = t214;

    // 0x1419d89b1: add ecx, ecx
    *(bytes<0>*)<sym> = t215;

    // 0x1419d89b3: lea r13d, [r8 + r12]
    *(bytes<0>*)<sym> = t216;

    // 0x1419d89ba: sub r13d, ecx
    *(bytes<0>*)<sym> = t217;

    // 0x1419d89cb: and r11d, ecx
    *(bytes<0>*)<sym> = t218;

    // 0x1419d89e1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5906;

    // 0x1419d89ec: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5929;

    // 0x1419d89f5: mov edi, r8d
    *(bytes<0>*)<sym> = t213;

    // 0x1419d89f8: and edi, ecx
    *(bytes<0>*)<sym> = t219;

    // 0x1419d89fa: and eax, ecx
    *(bytes<0>*)<sym> = t220;

    // 0x1419d89fc: and r13d, ecx
    *(bytes<0>*)<sym> = t221;

    // 0x1419d8a0d: mov r9d, r10d
    *(bytes<0>*)<sym> = t222;

    // 0x1419d8a10: and r9d, ecx
    *(bytes<0>*)<sym> = t223;

    // 0x1419d8a13: add r10d, edx
    *(bytes<0>*)<sym> = t224;

    // 0x1419d8a18: cmp edi, eax
    *(bytes<0>*)<sym> = t225;

    // 0x1419d8a20: cmp r13d, eax
    *(bytes<0>*)<sym> = t226;

    // 0x1419d8a26: add r10d, esi
    *(bytes<0>*)<sym> = t227;

    // 0x1419d8a2c: and edi, ecx
    *(bytes<0>*)<sym> = t228;

    // 0x1419d8a2e: sub r10d, r11d
    *(bytes<0>*)<sym> = t229;

    // 0x1419d8a31: sub r10d, ebx
    *(bytes<0>*)<sym> = t230;

    // 0x1419d8a34: and ecx, r10d
    *(bytes<0>*)<sym> = t231;

    // 0x1419d8a5a: cmp r9d, edi
    *(bytes<0>*)<sym> = t232;

    // 0x1419d8a61: add edx, esi
    *(bytes<0>*)<sym> = t233;

    // 0x1419d8a66: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t234;

    // 0x1419d8a70: and r9d, esi
    *(bytes<0>*)<sym> = t235;

    // 0x1419d8a73: or r9d, r12d
    *(bytes<0>*)<sym> = t236;

    // 0x1419d8a78: cmp ecx, edi
    *(bytes<0>*)<sym> = t237;

    // 0x1419d8a7d: add r11d, ebx
    *(bytes<0>*)<sym> = t238;

    // 0x1419d8a80: neg r11d
    *(bytes<0>*)<sym> = t239;

    // 0x1419d8a85: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t240;

    // 0x1419d8a8f: and ecx, ebx
    *(bytes<0>*)<sym> = t241;

    // 0x1419d8a91: or ecx, edx
    *(bytes<0>*)<sym> = t242;

    // 0x1419d8a96: add eax, r10d
    *(bytes<0>*)<sym> = t243;

    // 0x1419d8a99: add eax, r9d
    *(bytes<0>*)<sym> = t244;

    // 0x1419d8a9c: sub eax, ecx
    *(bytes<0>*)<sym> = t245;

    // 0x1419d8bac: cmp rdi, rdx
    *(bytes<0>*)<sym> = t246;

    // 0x1419d8baf: adc esi, eax
    *(bytes<0>*)<sym> = t247;

    // 0x1419d8cb1: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x84;
    *(uint8_t*)0x7fff001fee46 = 0xc9;
    *(uint8_t*)0x7fff001fee45 = 0xcc;
    *(uint8_t*)0x7fff001fee44 = 0x6e;
    *(uint8_t*)0x7fff001fee43 = 0x1d;
    *(uint8_t*)0x7fff001fee42 = 0x64;
    *(uint8_t*)0x7fff001fee41 = 0xbd;
    *(uint64_t*)0x7fff001fee40 = v6902;

    // 0x1419d8cb5: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
    *(uint64_t*)0x7fff001fee48 = v6662;

    // 0x1419d8cba: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
    *(uint64_t*)0x7fff001fee70 = v6688;

    // 0x1419d8cbf: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v6710;

    // 0x1419d8cc7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xf;
    *(uint8_t*)0x7fff001fef36 = 0x7b;
    *(uint8_t*)0x7fff001fef35 = 0x5c;
    *(uint8_t*)0x7fff001fef34 = 0xc7;
    *(uint8_t*)0x7fff001fef33 = 0x47;
    *(uint8_t*)0x7fff001fef32 = 0x63;
    *(uint8_t*)0x7fff001fef31 = 0xe2;
    *(uint64_t*)0x7fff001fef30 = v6786;

    // 0x1419d8ccf: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
    *(uint64_t*)0x7fff001fef40 = v6837;

    // 0x1419d8d00: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
    *(uint64_t*)0x7fff001fefb0 = v7031;

    // 0x1419d8d4e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x92;
    *(uint8_t*)0x7fff001fefde = 0xf7;
    *(uint8_t*)0x7fff001fefdd = 0x6d;
    *(uint8_t*)0x7fff001fefdc = 0x19;
    *(uint8_t*)0x7fff001fefdb = 0xbe;
    *(uint8_t*)0x7fff001fefda = 0x98;
    *(uint8_t*)0x7fff001fefd9 = 0xf4;
    *(uint64_t*)0x7fff001fefd8 = v7108;

    // 0x14039d7ad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x14039d7b2;

    // 0x14039d7ba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x14039d7be;

    // 0xf7b5cc74763fa49: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = 0x78;
```
