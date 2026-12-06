# Devirtualized pseudocode — chain driver_1403ce24f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ce24f` |
| seed | `0x819139c298f1208b` |
| insns_emulated | `4000` |
| expected_insns | `1119` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d6982` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1051 |
| raw mem_writes | 6828 |
| stmts after lifting | 7879 |
| constant-only writes before fold | 7095 |
| constant-only writes after fold  | 7095 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6460 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0x7fff001ff050
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d6984
```

## CSE common sub-expressions

```
    t1 = (v3378 + v2053)
    t2 = (v3496 - v3634)
    t3 = (v3761 + v3754)
    t4 = (v3789 + v3781)
    t5 = (v6655 ^ v6651)
    t6 = (v6657 * v6651)
    t7 = (v6668 >> 0x3c)
    t8 = (v6677 >> 0x20)
    t9 = (v6679 >> (zext<64>(extract<7:0>(v6670)) & 0x3f))
   t10 = (v6686 ^ v6664)
   t11 = (v6703 * v6651)
   t12 = (v6716 ^ v6714)
   t13 = (v6718 * v6714)
   t14 = (v6729 >> 0x3c)
   t15 = (v6738 >> 0x20)
   t16 = (v6740 >> (zext<64>(extract<7:0>(v6731)) & 0x3f))
   t17 = (v6747 ^ v6725)
   t18 = (v6754 * v6714)
   t19 = (v6710 ^ v6761)
   t20 = (v6772 ^ v6765)
   t21 = (v6783 ^ v6781)
   t22 = (v6785 * v6781)
   t23 = (v6796 >> 0x3c)
   t24 = (v6805 >> 0x20)
   t25 = (v6807 >> (zext<64>(extract<7:0>(v6798)) & 0x3f))
   t26 = (v6814 ^ v6792)
   t27 = (v6821 * v6781)
   t28 = (v6828 ^ v6761)
   t29 = (v6841 ^ v6839)
   t30 = (v6843 * v6839)
   t31 = (v6854 >> 0x3c)
   t32 = (v6863 >> 0x20)
   t33 = (v6865 >> (zext<64>(extract<7:0>(v6856)) & 0x3f))
   t34 = (v6879 ^ v6832)
   t35 = (v6881 | v6774)
   t36 = (v6872 ^ v6850)
   t37 = (v6895 * v6839)
   t38 = (v6902 ^ v6761)
   t39 = (v6913 ^ v6906)
   t40 = (v6915 | v6888)
   t41 = concat(0x0, ((v6968 == 1) ? 0x1 : 0x0))
   t42 = (v6983 ^ v6981)
   t43 = (v6985 * v6981)
   t44 = (v6996 >> 0x3c)
   t45 = (v7005 >> 0x20)
   t46 = (v7007 >> (zext<64>(extract<7:0>(v6998)) & 0x3f))
   t47 = (v7014 ^ v6992)
   t48 = (v7021 * v6981)
   t49 = (v7028 ^ v6761)
   t50 = (v7071 + v7063)
   t51 = (v7167 - v7139)
   t52 = (v7207 + v7147)
   t53 = (v7386 - v7388)
   t54 = (v7404 - v7388)
   t55 = (v7388 + v7400)
   t56 = (v7406 - v7400)
   t57 = (v7390 - v7400)
   t58 = zext<?>(v7487)
   t59 = zext<?>(v7495)
   t60 = zext<?>(v7508)
   t61 = zext<?>(v7519)
   t62 = zext<?>(v7522)
   t63 = zext<?>(v7530)
   t64 = zext<?>(v7538)
   t65 = (v7546 >> 0x18)
   t66 = zext<?>(v7555)
   t67 = zext<?>(v7558)
   t68 = zext<?>(v7575)
   t69 = zext<?>(v7578)
   t70 = concat(0x0, (((~(v7595) & ~(v7599)) == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, (((~(v7612) & ~(v7616)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v7620)
   t73 = zext<?>(v7631)
   t74 = zext<?>(v7639)
   t75 = zext<?>(v7648)
   t76 = zext<?>(v7657)
   t77 = (v7649 << 0x18)
   t78 = (v7539 | v7665)
   t79 = (v7485 >> 0x30)
   t80 = zext<?>(v7695)
   t81 = concat(0x0, (((~(v7712) & ~(v7716)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v7720)
   t83 = concat(0x0, ((v7741 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v7745)
   t85 = zext<?>(v7753)
   t86 = concat(0x0, (((~(v7770) & ~(v7774)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v7778)
   t88 = zext<?>(v7787)
   t89 = concat(0x0, ((v7808 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v7812)
   t91 = zext<?>(v7820)
   t92 = zext<?>(v7828)
   t93 = zext<?>(v7837)
   t94 = zext<?>(v7846)
   t95 = zext<?>(v7855)
   t96 = (v7864 & v7672)
   t97 = (v7856 << 0x30)
   t98 = (v7866 | v7873)
   t99 = concat(extract<63:8>(v7696), 0x1)
  t100 = concat(extract<63:8>(v7788), 0xb0)
  t101 = concat(extract<63:8>(v7788), 0xb1)
  t102 = concat(extract<63:8>(v7933), 0x1)
  t103 = (v7971 - v7880)
  t104 = (v7981 + v7880)
  t105 = (v8193 + v3706)
  t106 = (v8218 - v8216)
  t107 = (v8270 & 0xffffffffffffff00)
  t108 = (v8279 | v8272)
  t109 = (v8268 - v8281)
  t110 = (v8300 - v8281)
  t111 = (v8302 - v8296)
  t112 = (v8281 + v8296)
  t113 = (v8288 - v8296)
  t114 = extract<63:56>(v2048)
  t115 = extract<55:48>(v2048)
  t116 = extract<47:40>(v2048)
  t117 = extract<39:32>(v2048)
  t118 = extract<31:24>(v2048)
  t119 = extract<23:16>(v2048)
  t120 = extract<15:8>(v2048)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2058)
  t136 = extract<55:48>(v2058)
  t137 = extract<47:40>(v2058)
  t138 = extract<39:32>(v2058)
  t139 = extract<31:24>(v2058)
  t140 = extract<23:16>(v2058)
  t141 = extract<15:8>(v2058)
  t142 = extract<63:56>(v2056)
  t143 = extract<55:48>(v2056)
  t144 = extract<47:40>(v2056)
  t145 = extract<39:32>(v2056)
  t146 = extract<31:24>(v2056)
  t147 = extract<23:16>(v2056)
  t148 = extract<15:8>(v2056)
  t149 = extract<63:56>(v2051)
  t150 = extract<55:48>(v2051)
  t151 = extract<47:40>(v2051)
  t152 = extract<39:32>(v2051)
  t153 = extract<31:24>(v2051)
  t154 = extract<23:16>(v2051)
  t155 = extract<15:8>(v2051)
  t156 = extract<63:56>(v2053)
  t157 = extract<55:48>(v2053)
  t158 = extract<47:40>(v2053)
  t159 = extract<39:32>(v2053)
  t160 = extract<31:24>(v2053)
  t161 = extract<23:16>(v2053)
  t162 = extract<15:8>(v2053)
  t163 = extract<63:56>(v2055)
  t164 = extract<55:48>(v2055)
  t165 = extract<47:40>(v2055)
  t166 = extract<39:32>(v2055)
  t167 = extract<31:24>(v2055)
  t168 = extract<23:16>(v2055)
  t169 = extract<15:8>(v2055)
  t170 = extract<63:56>(v2057)
  t171 = extract<55:48>(v2057)
  t172 = extract<47:40>(v2057)
  t173 = extract<39:32>(v2057)
  t174 = extract<31:24>(v2057)
  t175 = extract<23:16>(v2057)
  t176 = extract<15:8>(v2057)
  t177 = extract<63:56>(v2403)
  t178 = extract<55:48>(v2403)
  t179 = extract<47:40>(v2403)
  t180 = extract<39:32>(v2403)
  t181 = extract<31:24>(v2403)
  t182 = extract<23:16>(v2403)
  t183 = extract<15:8>(v2403)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v3386)
  t199 = extract<55:48>(v3386)
  t200 = extract<47:40>(v3386)
  t201 = extract<39:32>(v3386)
  t202 = extract<31:24>(v3386)
  t203 = extract<23:16>(v3386)
  t204 = extract<15:8>(v3386)
  t205 = extract<63:56>(v3418)
  t206 = extract<55:48>(v3418)
  t207 = extract<47:40>(v3418)
  t208 = extract<39:32>(v3418)
  t209 = extract<31:24>(v3418)
  t210 = extract<23:16>(v3418)
  t211 = extract<15:8>(v3418)
  t212 = extract<63:56>(v3431)
  t213 = extract<55:48>(v3431)
  t214 = extract<47:40>(v3431)
  t215 = extract<39:32>(v3431)
  t216 = extract<31:24>(v3431)
  t217 = extract<23:16>(v3431)
  t218 = extract<15:8>(v3431)
  t219 = extract<63:56>(v3444)
  t220 = extract<55:48>(v3444)
  t221 = extract<47:40>(v3444)
  t222 = extract<39:32>(v3444)
  t223 = extract<31:24>(v3444)
  t224 = extract<23:16>(v3444)
  t225 = extract<15:8>(v3444)
  t226 = extract<63:56>(v3457)
  t227 = extract<55:48>(v3457)
  t228 = extract<47:40>(v3457)
  t229 = extract<39:32>(v3457)
  t230 = extract<31:24>(v3457)
  t231 = extract<23:16>(v3457)
  t232 = extract<15:8>(v3457)
  t233 = extract<63:56>(v3470)
  t234 = extract<55:48>(v3470)
  t235 = extract<47:40>(v3470)
  t236 = extract<39:32>(v3470)
  t237 = extract<31:24>(v3470)
  t238 = extract<23:16>(v3470)
  t239 = extract<15:8>(v3470)
  t240 = extract<63:56>(v3483)
  t241 = extract<55:48>(v3483)
  t242 = extract<47:40>(v3483)
  t243 = extract<39:32>(v3483)
  t244 = extract<31:24>(v3483)
  t245 = extract<23:16>(v3483)
  t246 = extract<15:8>(v3483)
  t247 = extract<63:56>(v3498)
  t248 = extract<55:48>(v3498)
  t249 = extract<47:40>(v3498)
  t250 = extract<39:32>(v3498)
  t251 = extract<31:24>(v3498)
  t252 = extract<23:16>(v3498)
  t253 = extract<15:8>(v3498)
  t254 = extract<63:56>(v7462)
  t255 = extract<55:48>(v7462)
  t256 = extract<47:40>(v7462)
  t257 = extract<39:32>(v7462)
  t258 = extract<31:24>(v7462)
  t259 = extract<23:16>(v7462)
  t260 = extract<15:8>(v7462)
  t261 = (0x324b3320 | extract<31:0>(v7485))
  t262 = (0x324b3320 + extract<31:0>(v6653))
  t263 = (v7495 - v7487)
  t264 = extract<31:0>(v7485)
  t265 = (v7519 & 0xffffff)
  t266 = (v7495 & 0xffffff)
  t267 = (v7508 & 0xffffff)
  t268 = extract<31:0>(v7548)
  t269 = (v7555 & 0xffffff)
  t270 = extract<31:0>((v7568 + v7548))
  t271 = (extract<31:0>(v7548) | 0x1a823232)
  t272 = (v7522 - v7530)
  t273 = (v7538 - v7530)
  t274 = (v7575 + extract<31:0>(v7601))
  t275 = (v7620 & 0xffffff)
  t276 = (v7620 - v7578)
  t277 = (v7639 - extract<31:0>(v7618))
  t278 = (0xffffff & v7648)
  t279 = (0x8e1a | extract<31:0>(v7686))
  t280 = (v7558 - v7631)
  t281 = (0x1a823232 + extract<31:0>(v7601))
  t282 = (v7720 & 0xffffff)
  t283 = (extract<31:0>(v7743) & extract<31:0>(v7601))
  t284 = (v7745 | extract<31:0>(v7718))
  t285 = (v7657 - v7631)
  t286 = (v7578 + extract<31:0>(v7618))
  t287 = -(v7778)
  t288 = (v7787 & 0xffffff)
  t289 = (extract<31:0>(v7810) & extract<31:0>(v7618))
  t290 = (v7812 | extract<31:0>(v7776))
  t291 = (v7820 + v7695)
  t292 = (0x8e1a + extract<31:0>(v7686))
  t293 = (v7837 + v7753)
  t294 = (v7846 - v7828)
  t295 = extract<63:56>(v7933)
  t296 = extract<55:48>(v7933)
  t297 = extract<47:40>(v7933)
  t298 = extract<39:32>(v7933)
  t299 = extract<31:24>(v7933)
  t300 = extract<23:16>(v7933)
  t301 = extract<15:8>(v7933)
  t302 = extract<63:56>(v7985)
  t303 = extract<55:48>(v7985)
  t304 = extract<47:40>(v7985)
  t305 = extract<39:32>(v7985)
  t306 = extract<31:24>(v7985)
  t307 = extract<23:16>(v7985)
  t308 = extract<15:8>(v7985)
  t309 = extract<63:56>(v8197)
  t310 = extract<55:48>(v8197)
  t311 = extract<47:40>(v8197)
  t312 = extract<39:32>(v8197)
  t313 = extract<31:24>(v8197)
  t314 = extract<23:16>(v8197)
  t315 = extract<15:8>(v8197)
  t316 = extract<63:56>(v8234)
  t317 = extract<55:48>(v8234)
  t318 = extract<47:40>(v8234)
  t319 = extract<39:32>(v8234)
  t320 = extract<31:24>(v8234)
  t321 = extract<23:16>(v8234)
  t322 = extract<15:8>(v8234)
  t323 = extract<63:56>(v8352)
  t324 = extract<55:48>(v8352)
  t325 = extract<47:40>(v8352)
  t326 = extract<39:32>(v8352)
  t327 = extract<31:24>(v8352)
  t328 = extract<23:16>(v8352)
  t329 = extract<15:8>(v8352)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400edfe0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e060f6: mov rbp, rsp
    rbp = v2783;

    // 0x140e06100: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140e06108: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140e06110: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x140e0612f: mov r15, rcx
    r15 = v2822;

    // 0x140e0614a: mov r8, rbx
    r8 = v2807;

    // 0x140e0614d: xor r8, rdi
    r8 = v2845;

    // 0x140e06154: mov rcx, r8
    rcx = v2856;

    // 0x140e0615b: mov rax, r8
    rax = v2856;

    // 0x140e06179: mov r8, rbx
    r8 = v2807;

    // 0x140e0617c: xor r8, rdi
    r8 = v2904;

    // 0x140e06183: mov rcx, r8
    rcx = v2915;

    // 0x140e0618a: mov r9, r8
    r9 = v2915;

    // 0x140e0619e: mov r14, r9
    r14 = v2951;

    // 0x140e061b8: mov rdi, rbx
    rdi = v2807;

    // 0x140e061bb: xor rdi, rax
    rdi = v2973;

    // 0x140e061c2: mov rcx, rdi
    rcx = v2984;

    // 0x140e061c9: mov r9, rdi
    r9 = v2984;

    // 0x140e061f0: or rax, r8
    rax = v2966;

    // 0x140e06201: mov r8, rbx
    r8 = v2807;

    // 0x140e06204: xor r8, rax
    r8 = v3067;

    // 0x140e0620b: mov rcx, r8
    rcx = v3078;

    // 0x140e06212: mov r9, r8
    r9 = v3078;

    // 0x140e06244: imul rax, r14
    rax = v3135;

    // 0x140e062a3: mov r8, r9
    r8 = v3242;

    // 0x140e062cc: imul rsi, rax
    rsi = v3284;

    // 0x140e062d0: mov rdi, rax
    rdi = v3328;

    // 0x140e062f4: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140e062fc: mov rcx, r15
    rcx = v3366;

    // 0x140e06302: add rcx, qword ptr [r12 + 0xf8]
    rcx = t1;

    // 0x140e06311: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140e0631c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140e06328: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140e06334: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140e06340: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140e0634f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140e0635e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140e0636d: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140e06375: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140e06384: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140e063ae: mov rsi, rbx
    rsi = v2807;

    // 0x140e063bf: mov rdx, rbx
    rdx = v2807;

    // 0x140e063d4: or rdx, rsi
    rdx = v3563;

    // 0x140e063de: sub rsi, rdx
    rsi = v3620;

    // 0x140e063e1: imul rsi, r14
    rsi = v3622;

    // 0x140e063e5: mov r14, r9
    r14 = v3242;

    // 0x140e063e8: mov rcx, r9
    rcx = v3242;

    // 0x140e063eb: sub rcx, rdx
    rcx = v3636;

    // 0x140e063f1: imul rcx, rdi
    rcx = v3646;

    // 0x140e063f5: lea rdi, [rsi + rdx]
    rdi = v3630;

    // 0x140e06410: mov rbx, rdi
    rbx = v3679;

    // 0x140e0641d: mov rdi, r8
    rdi = v3374;

    // 0x140e06448: sub r10, r14
    r10 = t2;

    // 0x140e0644b: add r10, rax
    r10 = t3;

    // 0x140e06453: sub r10, rdx
    r10 = v3769;

    // 0x140e06460: add r8, r10
    r8 = t4;

    // 0x140e06467: add r8, rdx
    r8 = v3777;

    // 0x140e06473: mov r13, r14
    r13 = v3634;

    // 0x140e06483: imul r15, rax
    r15 = v3841;

    // 0x140e06496: lea rax, [r8 + rbp]
    rax = v2795;

    // 0x140e0651f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3706;

    // 0x140e06547: mov rax, qword ptr [rbp - 0x40]
    rax = v3885;

    // 0x140e06559: mov r9, qword ptr [rbp - 0x80]
    r9 = v2809;

    // 0x140e0656d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2822;

    // 0x140e06575: mov r8, qword ptr [rbp - 0x60]
    r8 = v3141;

    // 0x140e06579: imul rdx, r8
    rdx = v4218;

    // 0x140e0657d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3257;

    // 0x140e06587: mov r11, qword ptr [rbp - 0x90]
    r11 = v2805;

    // 0x140e06594: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3328;

    // 0x140e06598: imul rcx, rbx
    rcx = v4236;

    // 0x140e065ac: add rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x140e065c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3572;

    // 0x140e065cc: or rcx, rax
    rcx = v4290;

    // 0x140e065d6: mov rax, r12
    rax = v4329;

    // 0x140e065d9: sub rax, rcx
    rax = v4331;

    // 0x140e065e0: imul rax, r8
    rax = v4333;

    // 0x140e065e4: mov r15, rax
    r15 = v4352;

    // 0x140e065eb: mov rdx, r11
    rdx = v4244;

    // 0x140e065ee: mov rax, r11
    rax = v4244;

    // 0x140e065fb: sub r14, rcx
    r14 = v4373;

    // 0x140e06601: imul r14, rbx
    r14 = v4391;

    // 0x140e06640: imul rcx, qword ptr [rbp - 0x48]
    rcx = v4452;

    // 0x140e06658: mov rdi, r9
    rdi = v4197;

    // 0x140e0667b: imul rdx, r8
    rdx = v4501;

    // 0x140e0667f: mov r15, r8
    r15 = v4220;

    // 0x140e06695: mov r9, qword ptr [rbp - 0x30]
    r9 = v3213;

    // 0x140e0669d: sub rcx, rsi
    rcx = v4550;

    // 0x140e066ad: mov r8, qword ptr [rbp - 0x28]
    r8 = v3194;

    // 0x140e066b5: add r11, rsi
    r11 = v4560;

    // 0x140e066c2: mov rax, rdi
    rax = v4489;

    // 0x140e066c8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3374;

    // 0x140e066cc: mov rdx, r12
    rdx = v4329;

    // 0x140e066d5: mov rsi, rdx
    rsi = v4619;

    // 0x140e066f2: mov rsi, rax
    rsi = v4598;

    // 0x140e06705: imul rdx, r15
    rdx = v4631;

    // 0x140e0671d: lea rdx, [r10 + rax]
    rdx = v4641;

    // 0x140e06738: sub r13, rsi
    r13 = v4713;

    // 0x140e0674b: add r10, rax
    r10 = v4743;

    // 0x140e0674e: add r10, rsi
    r10 = v4751;

    // 0x140e06751: mov rax, qword ptr [rbp - 0x70]
    rax = v3681;

    // 0x140e06759: add r10, rcx
    r10 = v4759;

    // 0x140e06765: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x140e06769: mov rdx, rcx
    rdx = v4794;

    // 0x140e0677d: mov rdi, rsi
    rdi = v4819;

    // 0x140e0678b: mov r10, r15
    r10 = v4832;

    // 0x140e0679d: add r10, r8
    r10 = v4845;

    // 0x140e067a0: mov r8, r10
    r8 = v4860;

    // 0x140e067a3: add r10, rdi
    r10 = v4825;

    // 0x140e067c0: mov rdi, r10
    rdi = v4870;

    // 0x140e067c6: add rdi, rdi
    rdi = v4898;

    // 0x140e067c9: add r10, r12
    r10 = v4894;

    // 0x140e067cc: mov r13, r10
    r13 = v4913;

    // 0x140e067cf: sub r10, rdi
    r10 = v4913;

    // 0x140e067e2: lea rdi, [r11 + rbp]
    rdi = v2795;

    // 0x140e06801: mov rax, qword ptr [rbp - 0x20]
    rax = v4322;

    // 0x140e06805: mov r12, qword ptr [rbp - 0x40]
    r12 = v4352;

    // 0x140e06809: add r12, rax
    r12 = v4999;

    // 0x140e06821: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x140e06839: mov rdx, r9
    rdx = v4887;

    // 0x140e06849: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4414;

    // 0x140e06887: mov r13, qword ptr [rax + rbx]
    r13 = v5115;

    // 0x140e0688d: mov rax, qword ptr [rbp - 0x10]
    rax = v4949;

    // 0x140e06891: mov rcx, qword ptr [r11 + rax]
    rcx = v5115;

    // 0x140e068a5: mov r14, rdx
    r14 = v5237;

    // 0x140e068ad: mov r8, rcx
    r8 = v5212;

    // 0x140e068b3: mov r9, rcx
    r9 = v5212;

    // 0x140e068b6: mov r11, rcx
    r11 = v5212;

    // 0x140e068cb: mov r10, rdi
    r10 = v5286;

    // 0x140e068d9: mov rax, rcx
    rax = v5299;

    // 0x140e068ea: mov rsi, rax
    rsi = v5316;

    // 0x140e06905: mov r9, r11
    r9 = v5259;

    // 0x140e0693b: mov r9, rdi
    r9 = v5410;

    // 0x140e0697a: mov rax, r9
    rax = v5516;

    // 0x140e06984: mov r15, qword ptr [rbp - 0x30]
    r15 = v3213;

    // 0x140e06996: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2809;

    // 0x140e069a7: sub rcx, rax
    rcx = v5580;

    // 0x140e069b7: add rax, r14
    rax = v5244;

    // 0x140e069ba: mov r14, qword ptr [rbp - 0x28]
    r14 = v3194;

    // 0x140e069c2: add rdx, rax
    rdx = v5606;

    // 0x140e069cf: mov r8, qword ptr [rbp - 0x38]
    r8 = v2807;

    // 0x140e069d3: mov rsi, r8
    rsi = v5630;

    // 0x140e069d6: xor rsi, rax
    rsi = v5628;

    // 0x140e069dd: mov rcx, rsi
    rcx = v5641;

    // 0x140e069e4: mov r11, rsi
    r11 = v5641;

    // 0x140e069fb: mov rdi, r8
    rdi = v5630;

    // 0x140e069fe: mov r10, r8
    r10 = v5630;

    // 0x140e06a01: xor rdi, rsi
    rdi = v5677;

    // 0x140e06a08: mov rcx, rdi
    rcx = v5690;

    // 0x140e06a0f: mov r8, rdi
    r8 = v5690;

    // 0x140e06a24: mov r9, r8
    r9 = v5730;

    // 0x140e06a31: mov rsi, r10
    rsi = v5681;

    // 0x140e06a34: xor rsi, rax
    rsi = v5736;

    // 0x140e06a3b: mov rcx, rsi
    rcx = v5747;

    // 0x140e06a42: mov r8, rsi
    r8 = v5747;

    // 0x140e06a6d: mov rsi, r10
    rsi = v5681;

    // 0x140e06a70: xor rsi, rax
    rsi = v5803;

    // 0x140e06a77: mov rcx, rsi
    rcx = v5814;

    // 0x140e06a7e: mov r8, rsi
    r8 = v5814;

    // 0x140e06ac5: mov r8, r10
    r8 = v5681;

    // 0x140e06ac8: mov r9, r10
    r9 = v5681;

    // 0x140e06acb: xor r8, rdi
    r8 = v5914;

    // 0x140e06ad2: mov rcx, r8
    rcx = v5927;

    // 0x140e06ad9: mov r10, r8
    r10 = v5927;

    // 0x140e06aed: mov r12, qword ptr [rbp - 0x18]
    r12 = v4773;

    // 0x140e06b16: mov rdi, rcx
    rdi = v6003;

    // 0x140e06b1f: mov r12, rbx
    r12 = v5563;

    // 0x140e06b22: mov rax, r15
    rax = v5555;

    // 0x140e06b27: mov r8, rcx
    r8 = v6029;

    // 0x140e06b2e: mov r10, qword ptr [rbp - 0x60]
    r10 = v3141;

    // 0x140e06b43: mov rdx, r9
    rdx = v5918;

    // 0x140e06b46: xor rdx, rax
    rdx = v6069;

    // 0x140e06b4d: mov rcx, rdx
    rcx = v6080;

    // 0x140e06b54: mov r9, rdx
    r9 = v6080;

    // 0x140e06b69: mov rax, r9
    rax = v6120;

    // 0x140e06b7e: sub rdx, rsi
    rdx = v6144;

    // 0x140e06b85: add rdx, rsi
    rdx = v6140;

    // 0x140e06b88: sub rax, rdx
    rax = v6127;

    // 0x140e06ba2: mov rdi, r13
    rdi = v5200;

    // 0x140e06bac: mov rcx, rdi
    rcx = v6195;

    // 0x140e06bb3: mov rax, rdi
    rax = v6195;

    // 0x140e06bc1: add r11, rdx
    r11 = v6158;

    // 0x140e06bd5: mov rdi, r13
    rdi = v5200;

    // 0x140e06bdf: mov rcx, rdi
    rcx = v6258;

    // 0x140e06be6: mov rdx, rdi
    rdx = v6258;

    // 0x140e06c04: mov rdi, r13
    rdi = v5200;

    // 0x140e06c0e: mov rcx, rdi
    rcx = v6316;

    // 0x140e06c15: mov r8, rdi
    r8 = v6316;

    // 0x140e06c4e: mov rsi, r14
    rsi = v5614;

    // 0x140e06c5e: sub r9, r11
    r9 = v6405;

    // 0x140e06c83: mov rdi, r13
    rdi = v5200;

    // 0x140e06c94: mov rcx, rdi
    rcx = v6474;

    // 0x140e06c9b: mov r8, rdi
    r8 = v6474;

    // 0x140e06ca2: shr r8, cl
    r8 = v6489;

    // 0x140e06cd7: mov r8, r13
    r8 = v5200;

    // 0x140e06ce1: mov rcx, r8
    rcx = v6568;

    // 0x140e06ce8: mov rax, r8
    rax = v6568;

    // 0x140e06d06: sub rax, r11
    rax = v6628;

    // 0x140e06d09: sub rax, r9
    rax = v6635;

    // 0x140e06d16: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3457;

    // 0x140e06d1d: mov r8, r14
    r8 = v6653;

    // 0x140e06d20: xor r8, rdx
    r8 = t5;

    // 0x140e06d23: imul r8, rdx
    r8 = t6;

    // 0x140e06d27: mov rcx, r8
    rcx = v6664;

    // 0x140e06d2a: shr rcx, 0x3c
    rcx = t7;

    // 0x140e06d2e: mov rdi, r8
    rdi = v6664;

    // 0x140e06d31: shr rdi, 0x20
    rdi = t8;

    // 0x140e06d35: shr rdi, cl
    rdi = t9;

    // 0x140e06d45: xor rdi, r8
    rdi = t10;

    // 0x140e06d48: imul rdi, rdx
    rdi = t11;

    // 0x140e06d56: mov r8, r14
    r8 = v6653;

    // 0x140e06d59: xor r8, rdx
    r8 = t12;

    // 0x140e06d5c: imul r8, rdx
    r8 = t13;

    // 0x140e06d60: mov rcx, r8
    rcx = v6725;

    // 0x140e06d63: shr rcx, 0x3c
    rcx = t14;

    // 0x140e06d67: mov rsi, r8
    rsi = v6725;

    // 0x140e06d6a: shr rsi, 0x20
    rsi = t15;

    // 0x140e06d6e: shr rsi, cl
    rsi = t16;

    // 0x140e06d71: xor rsi, r8
    rsi = t17;

    // 0x140e06d74: imul rsi, rdx
    rsi = t18;

    // 0x140e06d78: xor rdi, rsi
    rdi = t19;

    // 0x140e06d85: xor rdx, rdi
    rdx = t20;

    // 0x140e06d92: mov r10, r14
    r10 = v6653;

    // 0x140e06d95: xor r10, r8
    r10 = t21;

    // 0x140e06d98: imul r10, r8
    r10 = t22;

    // 0x140e06d9c: mov rcx, r10
    rcx = v6792;

    // 0x140e06d9f: shr rcx, 0x3c
    rcx = t23;

    // 0x140e06da3: mov rdi, r10
    rdi = v6792;

    // 0x140e06da6: shr rdi, 0x20
    rdi = t24;

    // 0x140e06daa: shr rdi, cl
    rdi = t25;

    // 0x140e06dad: xor rdi, r10
    rdi = t26;

    // 0x140e06db0: imul rdi, r8
    rdi = t27;

    // 0x140e06db4: xor rdi, rsi
    rdi = t28;

    // 0x140e06dc1: mov r10, r14
    r10 = v6653;

    // 0x140e06dc4: xor r10, r8
    r10 = t29;

    // 0x140e06dc7: imul r10, r8
    r10 = t30;

    // 0x140e06dcb: mov rcx, r10
    rcx = v6850;

    // 0x140e06dce: shr rcx, 0x3c
    rcx = t31;

    // 0x140e06dd2: mov rbx, r10
    rbx = v6850;

    // 0x140e06dd5: shr rbx, 0x20
    rbx = t32;

    // 0x140e06dd9: shr rbx, cl
    rbx = t33;

    // 0x140e06de6: xor rcx, rdi
    rcx = t34;

    // 0x140e06de9: or rcx, rdx
    rcx = t35;

    // 0x140e06dec: xor rbx, r10
    rbx = t36;

    // 0x140e06def: imul rbx, r8
    rbx = t37;

    // 0x140e06df3: xor rbx, rsi
    rbx = t38;

    // 0x140e06e00: xor rdx, rbx
    rdx = t39;

    // 0x140e06e0a: mov rax, qword ptr [rbp - 0x70]
    rax = v3681;

    // 0x140e06e15: add r8, r11
    r8 = v6228;

    // 0x140e06e22: sub rbx, r8
    rbx = v6947;

    // 0x140e06e2d: or rdx, rcx
    rdx = t40;

    // 0x140e06e35: sete dil
    rdi = t41;

    // 0x140e06e45: mov rax, r14
    rax = v6653;

    // 0x140e06e48: xor rax, rdx
    rax = t42;

    // 0x140e06e4b: imul rax, rdx
    rax = t43;

    // 0x140e06e4f: mov rcx, rax
    rcx = v6992;

    // 0x140e06e52: shr rcx, 0x3c
    rcx = t44;

    // 0x140e06e56: mov r10, rax
    r10 = v6992;

    // 0x140e06e59: shr r10, 0x20
    r10 = t45;

    // 0x140e06e5d: shr r10, cl
    r10 = t46;

    // 0x140e06e60: xor r10, rax
    r10 = t47;

    // 0x140e06e63: imul r10, rdx
    r10 = t48;

    // 0x140e06e67: xor r10, rsi
    r10 = t49;

    // 0x140e06e6a: sub r10, r11
    r10 = v7032;

    // 0x140e06e6d: sub r10, r9
    r10 = v7039;

    // 0x140e06e70: sub r10, r13
    r10 = v7047;

    // 0x140e06e73: sub r10, rbx
    r10 = v7055;

    // 0x140e06e80: add rax, r10
    rax = t50;

    // 0x140e06e83: add r8, qword ptr [rbp - 0xa8]
    r8 = v3405;

    // 0x140e06e8a: add r8, rbx
    r8 = v7081;

    // 0x140e06e9e: add rcx, rax
    rcx = v7099;

    // 0x140e06ec0: mov rax, rdx
    rax = v7147;

    // 0x140e06ec6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x140e06eca: lea rsi, [rax + rcx]
    rsi = v7151;

    // 0x140e06ed3: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3418;

    // 0x140e06eda: sub r10, r8
    r10 = t51;

    // 0x140e06ee6: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5200;

    // 0x140e06eed: mov r9, r11
    r9 = v7194;

    // 0x140e06ef3: mov rcx, r10
    rcx = v7169;

    // 0x140e06ef6: sub rcx, rsi
    rcx = v7205;

    // 0x140e06ef9: add rcx, rdx
    rcx = t52;

    // 0x140e06efc: sub rax, rsi
    rax = v7151;

    // 0x140e06f02: mov r9, rdi
    r9 = v6974;

    // 0x140e06f05: or r9, r15
    r9 = v6957;

    // 0x140e06f08: add rsi, r8
    rsi = v7139;

    // 0x140e06f0b: mov rdi, rcx
    rdi = v7215;

    // 0x140e06f0e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6051;

    // 0x140e06f16: sub rax, rcx
    rax = v7231;

    // 0x140e06f19: sub rdi, rcx
    rdi = v7256;

    // 0x140e06f1c: add rsi, rcx
    rsi = v7248;

    // 0x140e06f1f: mov r15, qword ptr [rbp - 0x10]
    r15 = v6599;

    // 0x140e06f23: or r15, qword ptr [rbp - 0x30]
    r15 = v6415;

    // 0x140e06f2f: sub rdi, rax
    rdi = v7272;

    // 0x140e06f32: add rsi, rax
    rsi = v7280;

    // 0x140e06f4a: add r12, rdi
    r12 = v7330;

    // 0x140e06f5b: or r13, rdx
    r13 = v7372;

    // 0x140e06f5e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3431;

    // 0x140e06f65: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5516;

    // 0x140e06f6c: sub rdx, rcx
    rdx = t53;

    // 0x140e06f6f: mov rax, rdx
    rax = v7390;

    // 0x140e06f72: imul rax, r13
    rax = v7398;

    // 0x140e06f76: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3444;

    // 0x140e06f7d: sub rsi, rcx
    rsi = t54;

    // 0x140e06f80: add rcx, rax
    rcx = t55;

    // 0x140e06f83: sub rsi, rax
    rsi = t56;

    // 0x140e06f86: sub rdx, rax
    rdx = t57;

    // 0x140e06f8d: add rcx, rsi
    rcx = v7414;

    // 0x140e06f90: sub rdx, rsi
    rdx = v7430;

    // 0x140e06f97: add rdx, rcx
    rdx = v7442;

    // 0x140e06fa1: mov rcx, r11
    rcx = v7194;

    // 0x140e06fa6: mov r15, r14
    r15 = v6653;

    // 0x140e06fa9: or eax, r15d
    rax = t58;

    // 0x140e06fac: add r11d, r14d
    r11 = t59;

    // 0x140e06faf: mov r14, rcx
    r14 = v7481;

    // 0x140e06fb2: mov ecx, r11d
    rcx = t59;

    // 0x140e06fb5: sub r11d, eax
    r11 = t60;

    // 0x140e06fbe: mov edx, r15d
    rdx = t61;

    // 0x140e06fc1: and edx, r9d
    rdx = t62;

    // 0x140e06fc4: and ecx, r9d
    rcx = t63;

    // 0x140e06fc7: and r11d, r9d
    r11 = t64;

    // 0x140e06fca: mov rsi, r15
    rsi = v7485;

    // 0x140e06fcd: shr rsi, 0x18
    rsi = t65;

    // 0x140e06fd1: mov r10d, esi
    r10 = t66;

    // 0x140e06fd4: and r10d, r9d
    r10 = t67;

    // 0x140e06fd7: mov r8, r14
    r8 = v7504;

    // 0x140e06fde: lea eax, [r8 + rsi]
    rax = t68;

    // 0x140e06fe2: or esi, r8d
    rsi = t69;

    // 0x140e06fe9: seta dil
    rdi = t70;

    // 0x140e06ff2: seta bl
    rbx = t71;

    // 0x140e06ff5: add eax, edi
    rax = t72;

    // 0x140e06ff7: mov ecx, eax
    rcx = t72;

    // 0x140e06ff9: and ecx, r9d
    rcx = t73;

    // 0x140e06ffc: sub eax, esi
    rax = t74;

    // 0x140e06ffe: sub eax, ebx
    rax = t75;

    // 0x140e07000: and r9d, eax
    r9 = t76;

    // 0x140e07003: shl rax, 0x18
    rax = t77;

    // 0x140e07007: or r11, rax
    r11 = t78;

    // 0x140e0700e: shr r15, 0x30
    r15 = t79;

    // 0x140e07015: or edx, r15d
    rdx = t80;

    // 0x140e0701d: seta al
    rax = t81;

    // 0x140e07020: add r8d, edi
    r8 = t82;

    // 0x140e0702d: sete r10b
    r10 = t83;

    // 0x140e07031: and r10d, edi
    r10 = t84;

    // 0x140e07034: or r10d, eax
    r10 = t85;

    // 0x140e0703c: seta al
    rax = t86;

    // 0x140e0703f: add esi, ebx
    rsi = t87;

    // 0x140e07041: neg esi
    rsi = t88;

    // 0x140e0704b: sete cl
    rcx = t89;

    // 0x140e0704e: and ecx, ebx
    rcx = t90;

    // 0x140e07050: or ecx, eax
    rcx = t91;

    // 0x140e07052: add ecx, edx
    rcx = t92;

    // 0x140e07054: add r14d, r15d
    r14 = t93;

    // 0x140e07057: add r14d, r10d
    r14 = t94;

    // 0x140e0705a: sub r14d, ecx
    r14 = t95;

    // 0x140e07067: and rcx, r11
    rcx = t96;

    // 0x140e0706a: shl r14, 0x30
    r14 = t97;

    // 0x140e0706e: or rcx, r14
    rcx = t98;

    // 0x140e07071: mov dl, byte ptr [rbp - 1]
    rdx = t99;

    // 0x140e07074: mov sil, byte ptr [rbp - 0x68]
    rsi = t100;

    // 0x140e07078: or sil, dl
    rsi = t101;

    // 0x140e0707b: mov rax, qword ptr [rbp - 0xc0]
    rax = v6537;

    // 0x140e07089: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2673;

    // 0x140e07090: mov rax, qword ptr [rbp - 0x28]
    rax = v7111;

    // 0x140e0709b: mov rax, qword ptr [rbp - 0x88]
    rax = v7462;

    // 0x140e070a6: setne al
    rax = t102;

    // 0x140e070a9: or al, dl
    rax = t102;

    // 0x140e070ab: and al, sil
    rax = t102;

    // 0x140e070b1: or rax, qword ptr [rbp - 0x58]
    rax = v7962;

    // 0x140e070b5: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3470;

    // 0x140e070bc: sub rdx, rcx
    rdx = t103;

    // 0x140e070bf: imul rdx, rax
    rdx = v7973;

    // 0x140e070c3: add rdx, rcx
    rdx = t104;

    // 0x140e070cd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6120;

    // 0x140e070e2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6051;

    // 0x140e070f4: mov r12, qword ptr [rbp - 0x78]
    r12 = v6003;

    // 0x140e07106: add r9, rdi
    r9 = v8038;

    // 0x140e07109: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6029;

    // 0x140e07111: sub rdi, r9
    rdi = v8034;

    // 0x140e0711e: add r8, rdi
    r8 = v8062;

    // 0x140e07125: or rcx, rdx
    rcx = v8048;

    // 0x140e07128: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x140e0712c: mov r14, qword ptr [rbp - 0x48]
    r14 = v5244;

    // 0x140e07141: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2809;

    // 0x140e0714b: sub rdx, rcx
    rdx = v8110;

    // 0x140e0715b: lea rdx, [rcx + r14]
    rdx = v8085;

    // 0x140e0715f: sub r11, rcx
    r11 = v8087;

    // 0x140e07162: mov r14, qword ptr [rbp - 0x70]
    r14 = v7290;

    // 0x140e0716a: add rdx, r10
    rdx = v8136;

    // 0x140e0716d: sub r11, r10
    r11 = v8138;

    // 0x140e07170: mov r10, qword ptr [rbp - 0x58]
    r10 = v7241;

    // 0x140e07178: add r11, rdx
    r11 = v8152;

    // 0x140e07182: imul rax, qword ptr [rbp - 0x110]
    rax = v3386;

    // 0x140e0718a: add rax, qword ptr [rbp - 0xa0]
    rax = t105;

    // 0x140e07198: mov rax, qword ptr [rbp - 0x108]
    rax = v3483;

    // 0x140e0719f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3511;

    // 0x140e071a6: sub rcx, rax
    rcx = t106;

    // 0x140e071ad: mov r11, r10
    r11 = v8168;

    // 0x140e071b0: add rcx, rax
    rcx = v8216;

    // 0x140e071c2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3498;

    // 0x140e071c9: mov rax, rdx
    rax = v8268;

    // 0x140e071cc: and rax, 0xffffffffffffff00
    rax = t107;

    // 0x140e071d6: or rcx, rax
    rcx = t108;

    // 0x140e071d9: sub rdx, rcx
    rdx = t109;

    // 0x140e071dc: imul r13, rdx
    r13 = v8288;

    // 0x140e071e0: mov r10, qword ptr [rbp - 0x50]
    r10 = v5212;

    // 0x140e071e4: sub r10, rcx
    r10 = t110;

    // 0x140e071e7: sub r10, r13
    r10 = t111;

    // 0x140e071ee: lea rax, [rcx + r13]
    rax = t112;

    // 0x140e071f2: sub rdx, r13
    rdx = t113;

    // 0x140e071f5: add rax, r10
    rax = v8322;

    // 0x140e071f8: sub rdx, r10
    rdx = v8324;

    // 0x140e071ff: add rdx, rax
    rdx = v8332;

    // 0x140e07209: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5870;

    // 0x140e07221: add rax, rbx
    rax = v8383;

    // 0x140e07239: sub rdi, r8
    rdi = v8054;

    // 0x140e07246: add rcx, rdi
    rcx = v8424;

    // 0x140e0724e: sub rdi, rcx
    rdi = v8416;

    // 0x140e07251: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6599;

    // 0x140e07259: sub rdi, rdx
    rdi = v8438;

    // 0x140e0725c: mov rsi, rdx
    rsi = v8448;

    // 0x140e07269: add rdx, rdi
    rdx = v8462;

    // 0x140e07270: add rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x140e07277: add rax, r9
    rax = v8476;

    // 0x140e0727a: add rax, r8
    rax = v8484;

    // 0x140e0727d: add rax, rcx
    rax = v8492;

    // 0x140e07280: add rax, rsi
    rax = v8500;

    // 0x140e07283: add rax, rdx
    rax = v8508;

    // 0x140e07297: mov r12, r15
    r12 = v7907;

    // 0x140e072a1: pop rbp
    rbp = v2057;

    // 0x1403bf726: mov rsp, r12
    rsp = v8542;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7353;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7933;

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
    r9 = v7985;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8174;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8197;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8234;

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
    rdx = v8352;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bf736: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee77 = t121;
    *(uint8_t*)0x7fff001fee76 = t122;
    *(uint8_t*)0x7fff001fee75 = t123;
    *(uint8_t*)0x7fff001fee74 = t124;
    *(uint8_t*)0x7fff001fee73 = t125;
    *(uint8_t*)0x7fff001fee72 = t126;
    *(uint8_t*)0x7fff001fee71 = t127;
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
    *(uint8_t*)0x7fff001fee97 = t128;
    *(uint8_t*)0x7fff001fee96 = t129;
    *(uint8_t*)0x7fff001fee95 = t130;
    *(uint8_t*)0x7fff001fee94 = t131;
    *(uint8_t*)0x7fff001fee93 = t132;
    *(uint8_t*)0x7fff001fee92 = t133;
    *(uint8_t*)0x7fff001fee91 = t134;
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
    *(uint8_t*)0x7fff001feecf = t135;
    *(uint8_t*)0x7fff001feece = t136;
    *(uint8_t*)0x7fff001feecd = t137;
    *(uint8_t*)0x7fff001feecc = t138;
    *(uint8_t*)0x7fff001feecb = t139;
    *(uint8_t*)0x7fff001feeca = t140;
    *(uint8_t*)0x7fff001feec9 = t141;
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
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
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
    *(uint8_t*)0x7fff001fef2f = t149;
    *(uint8_t*)0x7fff001fef2e = t150;
    *(uint8_t*)0x7fff001fef2d = t151;
    *(uint8_t*)0x7fff001fef2c = t152;
    *(uint8_t*)0x7fff001fef2b = t153;
    *(uint8_t*)0x7fff001fef2a = t154;
    *(uint8_t*)0x7fff001fef29 = t155;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t156;
    *(uint8_t*)0x7fff001fef3e = t157;
    *(uint8_t*)0x7fff001fef3d = t158;
    *(uint8_t*)0x7fff001fef3c = t159;
    *(uint8_t*)0x7fff001fef3b = t160;
    *(uint8_t*)0x7fff001fef3a = t161;
    *(uint8_t*)0x7fff001fef39 = t162;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t163;
    *(uint8_t*)0x7fff001fef46 = t164;
    *(uint8_t*)0x7fff001fef45 = t165;
    *(uint8_t*)0x7fff001fef44 = t166;
    *(uint8_t*)0x7fff001fef43 = t167;
    *(uint8_t*)0x7fff001fef42 = t168;
    *(uint8_t*)0x7fff001fef41 = t169;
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
    *(uint8_t*)0x7fff001fef67 = t170;
    *(uint8_t*)0x7fff001fef66 = t171;
    *(uint8_t*)0x7fff001fef65 = t172;
    *(uint8_t*)0x7fff001fef64 = t173;
    *(uint8_t*)0x7fff001fef63 = t174;
    *(uint8_t*)0x7fff001fef62 = t175;
    *(uint8_t*)0x7fff001fef61 = t176;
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
    *(uint8_t*)0x7fff001fef97 = t177;
    *(uint8_t*)0x7fff001fef96 = t178;
    *(uint8_t*)0x7fff001fef95 = t179;
    *(uint8_t*)0x7fff001fef94 = t180;
    *(uint8_t*)0x7fff001fef93 = t181;
    *(uint8_t*)0x7fff001fef92 = t182;
    *(uint8_t*)0x7fff001fef91 = t183;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t184;
    *(uint8_t*)0x7fff001fef9e = t185;
    *(uint8_t*)0x7fff001fef9d = t186;
    *(uint8_t*)0x7fff001fef9c = t187;
    *(uint8_t*)0x7fff001fef9b = t188;
    *(uint8_t*)0x7fff001fef9a = t189;
    *(uint8_t*)0x7fff001fef99 = t190;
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
    *(uint8_t*)0x7fff001fefb7 = t191;
    *(uint8_t*)0x7fff001fefb6 = t192;
    *(uint8_t*)0x7fff001fefb5 = t193;
    *(uint8_t*)0x7fff001fefb4 = t194;
    *(uint8_t*)0x7fff001fefb3 = t195;
    *(uint8_t*)0x7fff001fefb2 = t196;
    *(uint8_t*)0x7fff001fefb1 = t197;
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

    // 0x1403ce266: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400edff1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400edfff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400ee014: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x2b;
    *(uint8_t*)0x7fff001fefe6 = 0x94;
    *(uint8_t*)0x7fff001fefe5 = 0xb8;
    *(uint8_t*)0x7fff001fefe4 = 0x60;
    *(uint8_t*)0x7fff001fefe3 = 0xd9;
    *(uint8_t*)0x7fff001fefe2 = 0xf;
    *(uint8_t*)0x7fff001fefe1 = 0x21;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e060f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t170;
    *(uint8_t*)0x7fff001fee36 = t171;
    *(uint8_t*)0x7fff001fee35 = t172;
    *(uint8_t*)0x7fff001fee34 = t173;
    *(uint8_t*)0x7fff001fee33 = t174;
    *(uint8_t*)0x7fff001fee32 = t175;
    *(uint8_t*)0x7fff001fee31 = t176;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e06132: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x140e061dd: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x16;
    *(uint8_t*)0x7fff001fedce = 0xfd;
    *(uint8_t*)0x7fff001fedcd = 0x2f;
    *(uint8_t*)0x7fff001fedcc = 0x5b;
    *(uint8_t*)0x7fff001fedcb = 0xe2;
    *(uint8_t*)0x7fff001fedca = 0x82;
    *(uint8_t*)0x7fff001fedc9 = 0x18;
    *(uint64_t*)0x7fff001fedc8 = v2962;

    // 0x140e06230: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e06248: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3141;

    // 0x140e06256: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8e392d8a6e755a5f;

    // 0x140e06259: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140e0626a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8e392d8a6e755a60;

    // 0x140e0627e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xded0bfadf7bc4180;

    // 0x140e06285: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3213;

    // 0x140e06293: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xded0bfadf7bc417f;

    // 0x140e06299: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140e062a6: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x140e062b0: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3257;

    // 0x140e062c5: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3194;

    // 0x140e062d3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3328;

    // 0x140e0630a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t198;
    *(uint8_t*)0x7fff001fed26 = t199;
    *(uint8_t*)0x7fff001fed25 = t200;
    *(uint8_t*)0x7fff001fed24 = t201;
    *(uint8_t*)0x7fff001fed23 = t202;
    *(uint8_t*)0x7fff001fed22 = t203;
    *(uint8_t*)0x7fff001fed21 = t204;
    *(uint64_t*)0x7fff001fed20 = v3386;

    // 0x140e06315: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xd0;
    *(uint8_t*)0x7fff001fed8e = 0xed;
    *(uint8_t*)0x7fff001fed8d = 0x7d;
    *(uint8_t*)0x7fff001fed8c = 0x8;
    *(uint8_t*)0x7fff001fed8b = 0x29;
    *(uint8_t*)0x7fff001fed8a = 0x95;
    *(uint8_t*)0x7fff001fed89 = 0x34;
    *(uint64_t*)0x7fff001fed88 = v3405;

    // 0x140e06321: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t205;
    *(uint8_t*)0x7fff001fed56 = t206;
    *(uint8_t*)0x7fff001fed55 = t207;
    *(uint8_t*)0x7fff001fed54 = t208;
    *(uint8_t*)0x7fff001fed53 = t209;
    *(uint8_t*)0x7fff001fed52 = t210;
    *(uint8_t*)0x7fff001fed51 = t211;
    *(uint64_t*)0x7fff001fed50 = v3418;

    // 0x140e0632d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t212;
    *(uint8_t*)0x7fff001fedae = t213;
    *(uint8_t*)0x7fff001fedad = t214;
    *(uint8_t*)0x7fff001fedac = t215;
    *(uint8_t*)0x7fff001fedab = t216;
    *(uint8_t*)0x7fff001fedaa = t217;
    *(uint8_t*)0x7fff001feda9 = t218;
    *(uint64_t*)0x7fff001feda8 = v3431;

    // 0x140e06339: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t219;
    *(uint8_t*)0x7fff001fed4e = t220;
    *(uint8_t*)0x7fff001fed4d = t221;
    *(uint8_t*)0x7fff001fed4c = t222;
    *(uint8_t*)0x7fff001fed4b = t223;
    *(uint8_t*)0x7fff001fed4a = t224;
    *(uint8_t*)0x7fff001fed49 = t225;
    *(uint64_t*)0x7fff001fed48 = v3444;

    // 0x140e06348: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t226;
    *(uint8_t*)0x7fff001fed5e = t227;
    *(uint8_t*)0x7fff001fed5d = t228;
    *(uint8_t*)0x7fff001fed5c = t229;
    *(uint8_t*)0x7fff001fed5b = t230;
    *(uint8_t*)0x7fff001fed5a = t231;
    *(uint8_t*)0x7fff001fed59 = t232;
    *(uint64_t*)0x7fff001fed58 = v3457;

    // 0x140e06357: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t233;
    *(uint8_t*)0x7fff001fed3e = t234;
    *(uint8_t*)0x7fff001fed3d = t235;
    *(uint8_t*)0x7fff001fed3c = t236;
    *(uint8_t*)0x7fff001fed3b = t237;
    *(uint8_t*)0x7fff001fed3a = t238;
    *(uint8_t*)0x7fff001fed39 = t239;
    *(uint64_t*)0x7fff001fed38 = v3470;

    // 0x140e06366: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t240;
    *(uint8_t*)0x7fff001fed2e = t241;
    *(uint8_t*)0x7fff001fed2d = t242;
    *(uint8_t*)0x7fff001fed2c = t243;
    *(uint8_t*)0x7fff001fed2b = t244;
    *(uint8_t*)0x7fff001fed2a = t245;
    *(uint8_t*)0x7fff001fed29 = t246;
    *(uint64_t*)0x7fff001fed28 = v3483;

    // 0x140e0637d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t247;
    *(uint8_t*)0x7fff001fed1e = t248;
    *(uint8_t*)0x7fff001fed1d = t249;
    *(uint8_t*)0x7fff001fed1c = t250;
    *(uint8_t*)0x7fff001fed1b = t251;
    *(uint8_t*)0x7fff001fed1a = t252;
    *(uint8_t*)0x7fff001fed19 = t253;
    *(uint64_t*)0x7fff001fed18 = v3498;

    // 0x140e0638c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x94;
    *(uint8_t*)0x7fff001fed36 = 0x1;
    *(uint8_t*)0x7fff001fed35 = 0x16;
    *(uint8_t*)0x7fff001fed34 = 0x8b;
    *(uint8_t*)0x7fff001fed33 = 0xac;
    *(uint8_t*)0x7fff001fed32 = 0xfc;
    *(uint8_t*)0x7fff001fed31 = 0xd4;
    *(uint64_t*)0x7fff001fed30 = v3511;

    // 0x140e063aa: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140e063b4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3543;

    // 0x140e063c6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3572;

    // 0x140e063ca: cmp rsi, rcx
    *(bytes<0>*)<sym> = v3563;

    // 0x140e06409: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5e5705cf727158ca;

    // 0x140e06420: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3374;

    // 0x140e0642a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6c;
    *(uint8_t*)0x7fff001fed96 = 0x5f;
    *(uint8_t*)0x7fff001fed95 = 0x82;
    *(uint8_t*)0x7fff001fed94 = 0xaa;
    *(uint8_t*)0x7fff001fed93 = 0x57;
    *(uint8_t*)0x7fff001fed92 = 0x56;
    *(uint8_t*)0x7fff001fed91 = 0xc6;
    *(uint64_t*)0x7fff001fed90 = v3706;

    // 0x140e06441: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x2b;
    *(uint8_t*)0x7fff001fedb6 = 0x94;
    *(uint8_t*)0x7fff001fedb5 = 0xb8;
    *(uint8_t*)0x7fff001fedb4 = 0x60;
    *(uint8_t*)0x7fff001fedb3 = 0xd9;
    *(uint8_t*)0x7fff001fedb2 = 0xf;
    *(uint8_t*)0x7fff001fedb1 = 0x21;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x140e0646d: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3681;

    // 0x140e0647f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3849;

    // 0x140e064a0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3885;

    // 0x140e064c8: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140e064f3: cmp bx, r9w
    *(bytes<0>*)<sym> = 0xc001;

    // 0x140e06505: cmp di, r11w
    *(bytes<0>*)<sym> = 0x2fff;

    // 0x140e0650f: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x2fff;

    // 0x140e0651b: cmp r10w, di
    *(bytes<0>*)<sym> = 0xd001;

    // 0x140e0654b: mov dword ptr [r8 + rax], edx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140e065bd: cmp rax, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v4290;

    // 0x140e065dc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4322;

    // 0x140e065e7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4352;

    // 0x140e0661f: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4414;

    // 0x140e0675c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4773;

    // 0x140e06799: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4845;

    // 0x140e067ed: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4949;

    // 0x140e067fa: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e06842: cmp qword ptr [rbp - 0x48], r8
    *(bytes<0>*)<sym> = v4845;

    // 0x140e0684d: mov qword ptr [r14 + r12], rcx
    *(uint8_t*)0x7fff001fed9f = 0x8e;
    *(uint8_t*)0x7fff001fed9e = 0x1a;
    *(uint8_t*)0x7fff001fed9d = 0x82;
    *(uint8_t*)0x7fff001fed9c = 0x32;
    *(uint8_t*)0x7fff001fed9b = 0x32;
    *(uint8_t*)0x7fff001fed9a = 0x4b;
    *(uint8_t*)0x7fff001fed99 = 0x33;
    *(uint64_t*)0x7fff001fed98 = v5115;

    // 0x140e06851: cmp r9, r8
    *(bytes<0>*)<sym> = v4887;

    // 0x140e0687a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e068b9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x8e;
    *(uint8_t*)0x7fff001fede6 = 0x1a;
    *(uint8_t*)0x7fff001fede5 = 0x82;
    *(uint8_t*)0x7fff001fede4 = 0x32;
    *(uint8_t*)0x7fff001fede3 = 0x32;
    *(uint8_t*)0x7fff001fede2 = 0x4b;
    *(uint8_t*)0x7fff001fede1 = 0x33;
    *(uint64_t*)0x7fff001fede0 = v5212;

    // 0x140e06944: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xfffffafb3e400000;

    // 0x140e0694a: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x2f4f0000000;

    // 0x140e0695f: cmp rax, r8
    *(bytes<0>*)<sym> = 0xffffffff9d5a66e0;

    // 0x140e06973: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xf7;
    *(uint8_t*)0x7fff001fed66 = 0x7b;
    *(uint8_t*)0x7fff001fed65 = 0x44;
    *(uint8_t*)0x7fff001fed64 = 0x17;
    *(uint8_t*)0x7fff001fed63 = 0xa;
    *(uint8_t*)0x7fff001fed62 = 0xd5;
    *(uint8_t*)0x7fff001fed61 = 0x86;
    *(uint64_t*)0x7fff001fed60 = v5516;

    // 0x140e0697d: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x2;
    *(uint8_t*)0x7fff001fedee = 0x10;
    *(uint8_t*)0x7fff001feded = 0x1b;
    *(uint8_t*)0x7fff001fedec = 0x73;
    *(uint8_t*)0x7fff001fedeb = 0xc4;
    *(uint8_t*)0x7fff001fedea = 0x9d;
    *(uint8_t*)0x7fff001fede9 = 0x53;
    *(uint64_t*)0x7fff001fede8 = v5244;

    // 0x140e06aa2: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x6c;
    *(uint8_t*)0x7fff001fee16 = 0xc;
    *(uint8_t*)0x7fff001fee15 = 0x1d;
    *(uint8_t*)0x7fff001fee14 = 0x68;
    *(uint8_t*)0x7fff001fee13 = 0xe6;
    *(uint8_t*)0x7fff001fee12 = 0xf5;
    *(uint8_t*)0x7fff001fee11 = 0xd1;
    *(uint64_t*)0x7fff001fee10 = v5870;

    // 0x140e06af1: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7fff001ff00f = 0x2;
    *(uint8_t*)0x7fff001ff00e = 0x10;
    *(uint8_t*)0x7fff001ff00d = 0x1b;
    *(uint8_t*)0x7fff001ff00c = 0x73;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v5620;

    // 0x140e06b09: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4713f7a5cbbf90e6;

    // 0x140e06b19: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6003;

    // 0x140e06b2a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6029;

    // 0x140e06b35: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6051;

    // 0x140e06b6c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x68;
    *(uint8_t*)0x7fff001fedf6 = 0x31;
    *(uint8_t*)0x7fff001fedf5 = 0x5b;
    *(uint8_t*)0x7fff001fedf4 = 0x84;
    *(uint8_t*)0x7fff001fedf3 = 0xb3;
    *(uint8_t*)0x7fff001fedf2 = 0x35;
    *(uint8_t*)0x7fff001fedf1 = 0x44;
    *(uint64_t*)0x7fff001fedf0 = v6120;

    // 0x140e06c64: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6415;

    // 0x140e06c6f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xcc;
    *(uint8_t*)0x7fff001fed6e = 0x7f;
    *(uint8_t*)0x7fff001fed6d = 0xed;
    *(uint8_t*)0x7fff001fed6c = 0x61;
    *(uint8_t*)0x7fff001fed6b = 0xcb;
    *(uint8_t*)0x7fff001fed6a = 0xc6;
    *(uint8_t*)0x7fff001fed69 = 0xeb;
    *(uint64_t*)0x7fff001fed68 = v6432;

    // 0x140e06c86: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x8e;
    *(uint8_t*)0x7fff001fed7e = 0x1a;
    *(uint8_t*)0x7fff001fed7d = 0x82;
    *(uint8_t*)0x7fff001fed7c = 0x32;
    *(uint8_t*)0x7fff001fed7b = 0x32;
    *(uint8_t*)0x7fff001fed7a = 0x4b;
    *(uint8_t*)0x7fff001fed79 = 0x33;
    *(uint64_t*)0x7fff001fed78 = v5200;

    // 0x140e06cc2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x28;
    *(uint8_t*)0x7fff001fed76 = 0x36;
    *(uint8_t*)0x7fff001fed75 = 0x75;
    *(uint8_t*)0x7fff001fed74 = 0x98;
    *(uint8_t*)0x7fff001fed73 = 0x6c;
    *(uint8_t*)0x7fff001fed72 = 0xfa;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v6537;

    // 0x140e06cf8: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6599;

    // 0x140e06ea1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc9;
    *(uint8_t*)0x7fff001fee0e = 0xae;
    *(uint8_t*)0x7fff001fee0d = 0x45;
    *(uint8_t*)0x7fff001fee0c = 0xa3;
    *(uint8_t*)0x7fff001fee0b = 0xe9;
    *(uint8_t*)0x7fff001fee0a = 0x60;
    *(uint8_t*)0x7fff001fee09 = 0xf3;
    *(uint64_t*)0x7fff001fee08 = v7111;

    // 0x140e06f2b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7290;

    // 0x140e06f46: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7241;

    // 0x140e06f9a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t254;
    *(uint8_t*)0x7fff001fedae = t255;
    *(uint8_t*)0x7fff001fedad = t256;
    *(uint8_t*)0x7fff001fedac = t257;
    *(uint8_t*)0x7fff001fedab = t258;
    *(uint8_t*)0x7fff001fedaa = t259;
    *(uint8_t*)0x7fff001feda9 = t260;
    *(uint64_t*)0x7fff001feda8 = v7462;

    // 0x140e06fa9: or eax, r15d
    *(bytes<0>*)<sym> = t261;

    // 0x140e06fac: add r11d, r14d
    *(bytes<0>*)<sym> = t262;

    // 0x140e06fb5: sub r11d, eax
    *(bytes<0>*)<sym> = t263;

    // 0x140e06fbe: mov edx, r15d
    *(bytes<0>*)<sym> = t264;

    // 0x140e06fc1: and edx, r9d
    *(bytes<0>*)<sym> = t265;

    // 0x140e06fc4: and ecx, r9d
    *(bytes<0>*)<sym> = t266;

    // 0x140e06fc7: and r11d, r9d
    *(bytes<0>*)<sym> = t267;

    // 0x140e06fd1: mov r10d, esi
    *(bytes<0>*)<sym> = t268;

    // 0x140e06fd4: and r10d, r9d
    *(bytes<0>*)<sym> = t269;

    // 0x140e06fde: lea eax, [r8 + rsi]
    *(bytes<0>*)<sym> = t270;

    // 0x140e06fe2: or esi, r8d
    *(bytes<0>*)<sym> = t271;

    // 0x140e06fe7: cmp edx, ecx
    *(bytes<0>*)<sym> = t272;

    // 0x140e06fef: cmp r11d, ecx
    *(bytes<0>*)<sym> = t273;

    // 0x140e06ff5: add eax, edi
    *(bytes<0>*)<sym> = t274;

    // 0x140e06ff9: and ecx, r9d
    *(bytes<0>*)<sym> = t275;

    // 0x140e06ffc: sub eax, esi
    *(bytes<0>*)<sym> = t276;

    // 0x140e06ffe: sub eax, ebx
    *(bytes<0>*)<sym> = t277;

    // 0x140e07000: and r9d, eax
    *(bytes<0>*)<sym> = t278;

    // 0x140e07015: or edx, r15d
    *(bytes<0>*)<sym> = t279;

    // 0x140e0701a: cmp r10d, ecx
    *(bytes<0>*)<sym> = t280;

    // 0x140e07020: add r8d, edi
    *(bytes<0>*)<sym> = t281;

    // 0x140e07026: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t282;

    // 0x140e07031: and r10d, edi
    *(bytes<0>*)<sym> = t283;

    // 0x140e07034: or r10d, eax
    *(bytes<0>*)<sym> = t284;

    // 0x140e07039: cmp r9d, ecx
    *(bytes<0>*)<sym> = t285;

    // 0x140e0703f: add esi, ebx
    *(bytes<0>*)<sym> = t286;

    // 0x140e07041: neg esi
    *(bytes<0>*)<sym> = t287;

    // 0x140e07045: test esi, 0xffffff
    *(bytes<0>*)<sym> = t288;

    // 0x140e0704e: and ecx, ebx
    *(bytes<0>*)<sym> = t289;

    // 0x140e07050: or ecx, eax
    *(bytes<0>*)<sym> = t290;

    // 0x140e07052: add ecx, edx
    *(bytes<0>*)<sym> = t291;

    // 0x140e07054: add r14d, r15d
    *(bytes<0>*)<sym> = t292;

    // 0x140e07057: add r14d, r10d
    *(bytes<0>*)<sym> = t293;

    // 0x140e0705a: sub r14d, ecx
    *(bytes<0>*)<sym> = t294;

    // 0x140e07094: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = 0xc9;
    *(uint8_t*)0x7fff001fee46 = 0xae;
    *(uint8_t*)0x7fff001fee45 = 0x45;
    *(uint8_t*)0x7fff001fee44 = 0xa3;
    *(uint8_t*)0x7fff001fee43 = 0xe9;
    *(uint8_t*)0x7fff001fee42 = 0x60;
    *(uint8_t*)0x7fff001fee41 = 0xf3;
    *(uint64_t*)0x7fff001fee40 = v7909;

    // 0x140e07097: mov qword ptr [r15 + 8], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7353;

    // 0x140e070a2: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
    *(uint64_t*)0x7fff001fee70 = v7933;

    // 0x140e070c6: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t302;
    *(uint8_t*)0x7fff001fef2e = t303;
    *(uint8_t*)0x7fff001fef2d = t304;
    *(uint8_t*)0x7fff001fef2c = t305;
    *(uint8_t*)0x7fff001fef2b = t306;
    *(uint8_t*)0x7fff001fef2a = t307;
    *(uint8_t*)0x7fff001fef29 = t308;
    *(uint64_t*)0x7fff001fef28 = v7985;

    // 0x140e0717b: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x2;
    *(uint8_t*)0x7fff001fef36 = 0x10;
    *(uint8_t*)0x7fff001fef35 = 0x1b;
    *(uint8_t*)0x7fff001fef34 = 0x73;
    *(uint8_t*)0x7fff001fef33 = 0xc4;
    *(uint8_t*)0x7fff001fef32 = 0x9d;
    *(uint8_t*)0x7fff001fef31 = 0x53;
    *(uint64_t*)0x7fff001fef30 = v8174;

    // 0x140e07191: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t309;
    *(uint8_t*)0x7fff001fef3e = t310;
    *(uint8_t*)0x7fff001fef3d = t311;
    *(uint8_t*)0x7fff001fef3c = t312;
    *(uint8_t*)0x7fff001fef3b = t313;
    *(uint8_t*)0x7fff001fef3a = t314;
    *(uint8_t*)0x7fff001fef39 = t315;
    *(uint64_t*)0x7fff001fef38 = v8197;

    // 0x140e071b3: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t316;
    *(uint8_t*)0x7fff001fef46 = t317;
    *(uint8_t*)0x7fff001fef45 = t318;
    *(uint8_t*)0x7fff001fef44 = t319;
    *(uint8_t*)0x7fff001fef43 = t320;
    *(uint8_t*)0x7fff001fef42 = t321;
    *(uint8_t*)0x7fff001fef41 = t322;
    *(uint64_t*)0x7fff001fef40 = v8234;

    // 0x140e07202: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
    *(uint64_t*)0x7fff001fefb0 = v8352;

    // 0x140e07224: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x76;
    *(uint8_t*)0x7fff001fefde = 0x1e;
    *(uint8_t*)0x7fff001fefdd = 0x28;
    *(uint8_t*)0x7fff001fefdc = 0x67;
    *(uint8_t*)0x7fff001fefdb = 0xd8;
    *(uint8_t*)0x7fff001fefda = 0xda;
    *(uint8_t*)0x7fff001fefd9 = 0xc4;
    *(uint64_t*)0x7fff001fefd8 = v8391;

    // 0x1403bf729: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1403bf72e;

    // 0x1403bf736: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x1403bf73a;

    // 0x2101b73c49d6982: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = 0xf0;
```
