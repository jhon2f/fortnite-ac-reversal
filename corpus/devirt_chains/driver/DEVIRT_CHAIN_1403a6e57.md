# Devirtualized pseudocode — chain driver_1403a6e57

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a6e57` |
| seed | `0x3cde8ae513c2d236` |
| insns_emulated | `3077` |
| expected_insns | `917` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2562c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 907 |
| raw mem_writes | 5244 |
| stmts after lifting | 2113 |
| constant-only writes before fold | 1378 |
| constant-only writes after fold  | 1378 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 731 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 6.96 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2562e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3003 + v2984)
    t3 = (v3056 - v3054)
    t4 = (v3058 - v3026)
    t5 = (v3079 - v3077)
    t6 = (v3095 + v3087)
    t7 = zext<?>(v3105)
    t8 = concat(extract<63:8>(v3106), 0x1)
    t9 = (v3077 + v3054)
   t10 = (v3121 + v3026)
   t11 = (v3129 + v3117)
   t12 = (v6166 * v6168)
   t13 = (v6170 + v6202)
   t14 = (v6228 * v6168)
   t15 = (v6230 + v6202)
   t16 = (v6202 + v6168)
   t17 = (v6270 - v6304)
   t18 = (v6278 - v6304)
   t19 = (v6288 - v6304)
   t20 = (v6482 - v6480)
   t21 = (v6601 * v6603)
   t22 = (v6611 * v6609)
   t23 = (v6527 & v6617)
   t24 = (v6516 >> 0x28)
   t25 = zext<?>(v6651)
   t26 = zext<?>(v6667)
   t27 = zext<?>(v6691)
   t28 = (v6692 << 0x28)
   t29 = (v6714 * v6707)
   t30 = (v6707 + v6613)
   t31 = (v6716 + v6613)
   t32 = (v6722 - v6730)
   t33 = (v6756 * v6603)
   t34 = (v6762 * v6603)
   t35 = (v6605 + v6748)
   t36 = (v6758 - v6748)
   t37 = (v6769 - v6748)
   t38 = concat(extract<63:8>(v6949), 0x1)
   t39 = (v7578 * v7576)
   t40 = (v7584 >> 0x20)
   t41 = (v7593 >> 0x3c)
   t42 = (v7586 >> (zext<64>(extract<7:0>(v7595)) & 0x3f))
   t43 = (v7602 ^ v7580)
   t44 = (v7611 * v7576)
   t45 = (v7618 ^ v7572)
   t46 = (v7643 * v7622)
   t47 = -(v7645)
   t48 = (v7661 * v7622)
   t49 = (v7667 ^ v7572)
   t50 = (v7669 ^ v7663)
   t51 = (v7683 * v7622)
   t52 = (v7689 - v7685)
   t53 = extract<63:56>(v2048)
   t54 = extract<55:48>(v2048)
   t55 = extract<47:40>(v2048)
   t56 = extract<39:32>(v2048)
   t57 = extract<31:24>(v2048)
   t58 = extract<23:16>(v2048)
   t59 = extract<15:8>(v2048)
   t60 = extract<63:56>(v2050)
   t61 = extract<55:48>(v2050)
   t62 = extract<47:40>(v2050)
   t63 = extract<39:32>(v2050)
   t64 = extract<31:24>(v2050)
   t65 = extract<23:16>(v2050)
   t66 = extract<15:8>(v2050)
   t67 = extract<63:56>(v2054)
   t68 = extract<55:48>(v2054)
   t69 = extract<47:40>(v2054)
   t70 = extract<39:32>(v2054)
   t71 = extract<31:24>(v2054)
   t72 = extract<23:16>(v2054)
   t73 = extract<15:8>(v2054)
   t74 = extract<63:56>(v2058)
   t75 = extract<55:48>(v2058)
   t76 = extract<47:40>(v2058)
   t77 = extract<39:32>(v2058)
   t78 = extract<31:24>(v2058)
   t79 = extract<23:16>(v2058)
   t80 = extract<15:8>(v2058)
   t81 = extract<63:56>(v2056)
   t82 = extract<55:48>(v2056)
   t83 = extract<47:40>(v2056)
   t84 = extract<39:32>(v2056)
   t85 = extract<31:24>(v2056)
   t86 = extract<23:16>(v2056)
   t87 = extract<15:8>(v2056)
   t88 = extract<63:56>(v2051)
   t89 = extract<55:48>(v2051)
   t90 = extract<47:40>(v2051)
   t91 = extract<39:32>(v2051)
   t92 = extract<31:24>(v2051)
   t93 = extract<23:16>(v2051)
   t94 = extract<15:8>(v2051)
   t95 = extract<63:56>(v2053)
   t96 = extract<55:48>(v2053)
   t97 = extract<47:40>(v2053)
   t98 = extract<39:32>(v2053)
   t99 = extract<31:24>(v2053)
  t100 = extract<23:16>(v2053)
  t101 = extract<15:8>(v2053)
  t102 = extract<63:56>(v2055)
  t103 = extract<55:48>(v2055)
  t104 = extract<47:40>(v2055)
  t105 = extract<39:32>(v2055)
  t106 = extract<31:24>(v2055)
  t107 = extract<23:16>(v2055)
  t108 = extract<15:8>(v2055)
  t109 = extract<63:56>(v2057)
  t110 = extract<55:48>(v2057)
  t111 = extract<47:40>(v2057)
  t112 = extract<39:32>(v2057)
  t113 = extract<31:24>(v2057)
  t114 = extract<23:16>(v2057)
  t115 = extract<15:8>(v2057)
  t116 = extract<63:56>(v2403)
  t117 = extract<55:48>(v2403)
  t118 = extract<47:40>(v2403)
  t119 = extract<39:32>(v2403)
  t120 = extract<31:24>(v2403)
  t121 = extract<23:16>(v2403)
  t122 = extract<15:8>(v2403)
  t123 = extract<63:56>(v2059)
  t124 = extract<55:48>(v2059)
  t125 = extract<47:40>(v2059)
  t126 = extract<39:32>(v2059)
  t127 = extract<31:24>(v2059)
  t128 = extract<23:16>(v2059)
  t129 = extract<15:8>(v2059)
  t130 = extract<63:56>(v2049)
  t131 = extract<55:48>(v2049)
  t132 = extract<47:40>(v2049)
  t133 = extract<39:32>(v2049)
  t134 = extract<31:24>(v2049)
  t135 = extract<23:16>(v2049)
  t136 = extract<15:8>(v2049)
  t137 = extract<63:56>(v3005)
  t138 = extract<55:48>(v3005)
  t139 = extract<47:40>(v3005)
  t140 = extract<39:32>(v3005)
  t141 = extract<31:24>(v3005)
  t142 = extract<23:16>(v3005)
  t143 = extract<15:8>(v3005)
  t144 = extract<63:56>(v3054)
  t145 = extract<55:48>(v3054)
  t146 = extract<47:40>(v3054)
  t147 = extract<39:32>(v3054)
  t148 = extract<31:24>(v3054)
  t149 = extract<23:16>(v3054)
  t150 = extract<15:8>(v3054)
  t151 = extract<31:0>(v2845)
  t152 = extract<63:56>(v3137)
  t153 = extract<55:48>(v3137)
  t154 = extract<47:40>(v3137)
  t155 = extract<39:32>(v3137)
  t156 = extract<31:24>(v3137)
  t157 = extract<23:16>(v3137)
  t158 = extract<15:8>(v3137)
  t159 = extract<63:56>(v4088)
  t160 = extract<55:48>(v4088)
  t161 = extract<47:40>(v4088)
  t162 = extract<39:32>(v4088)
  t163 = extract<31:24>(v4088)
  t164 = extract<23:16>(v4088)
  t165 = extract<15:8>(v4088)
  t166 = extract<63:56>(v4101)
  t167 = extract<55:48>(v4101)
  t168 = extract<47:40>(v4101)
  t169 = extract<39:32>(v4101)
  t170 = extract<31:24>(v4101)
  t171 = extract<23:16>(v4101)
  t172 = extract<15:8>(v4101)
  t173 = extract<63:56>(v4116)
  t174 = extract<55:48>(v4116)
  t175 = extract<47:40>(v4116)
  t176 = extract<39:32>(v4116)
  t177 = extract<31:24>(v4116)
  t178 = extract<23:16>(v4116)
  t179 = extract<15:8>(v4116)
  t180 = extract<63:56>(v4129)
  t181 = extract<55:48>(v4129)
  t182 = extract<47:40>(v4129)
  t183 = extract<39:32>(v4129)
  t184 = extract<31:24>(v4129)
  t185 = extract<23:16>(v4129)
  t186 = extract<15:8>(v4129)
  t187 = extract<63:56>(v4142)
  t188 = extract<55:48>(v4142)
  t189 = extract<47:40>(v4142)
  t190 = extract<39:32>(v4142)
  t191 = extract<31:24>(v4142)
  t192 = extract<23:16>(v4142)
  t193 = extract<15:8>(v4142)
  t194 = extract<63:56>(v6582)
  t195 = extract<55:48>(v6582)
  t196 = extract<47:40>(v6582)
  t197 = extract<39:32>(v6582)
  t198 = extract<31:24>(v6582)
  t199 = extract<23:16>(v6582)
  t200 = extract<15:8>(v6582)
  t201 = extract<31:0>(v6635)
  t202 = (extract<31:0>(v6635) + zext<?>(v6661))
  t203 = (v6667 - (v6651 + zext<?>(v6685)))
  t204 = extract<63:56>(v6949)
  t205 = extract<55:48>(v6949)
  t206 = extract<47:40>(v6949)
  t207 = extract<39:32>(v6949)
  t208 = extract<31:24>(v6949)
  t209 = extract<23:16>(v6949)
  t210 = extract<15:8>(v6949)
  t211 = extract<63:56>(v6823)
  t212 = extract<55:48>(v6823)
  t213 = extract<47:40>(v6823)
  t214 = extract<39:32>(v6823)
  t215 = extract<31:24>(v6823)
  t216 = extract<23:16>(v6823)
  t217 = extract<15:8>(v6823)
  t218 = extract<63:56>(v7013)
  t219 = extract<55:48>(v7013)
  t220 = extract<47:40>(v7013)
  t221 = extract<39:32>(v7013)
  t222 = extract<31:24>(v7013)
  t223 = extract<23:16>(v7013)
  t224 = extract<15:8>(v7013)
  t225 = extract<63:56>(v7450)
  t226 = extract<55:48>(v7450)
  t227 = extract<47:40>(v7450)
  t228 = extract<39:32>(v7450)
  t229 = extract<31:24>(v7450)
  t230 = extract<23:16>(v7450)
  t231 = extract<15:8>(v7450)
  t232 = extract<63:56>(v7458)
  t233 = extract<55:48>(v7458)
  t234 = extract<47:40>(v7458)
  t235 = extract<39:32>(v7458)
  t236 = extract<31:24>(v7458)
  t237 = extract<23:16>(v7458)
  t238 = extract<15:8>(v7458)
  t239 = extract<63:56>(v7490)
  t240 = extract<55:48>(v7490)
  t241 = extract<47:40>(v7490)
  t242 = extract<39:32>(v7490)
  t243 = extract<31:24>(v7490)
  t244 = extract<23:16>(v7490)
  t245 = extract<15:8>(v7490)
  t246 = extract<63:56>(v7488)
  t247 = extract<55:48>(v7488)
  t248 = extract<47:40>(v7488)
  t249 = extract<39:32>(v7488)
  t250 = extract<31:24>(v7488)
  t251 = extract<23:16>(v7488)
  t252 = extract<15:8>(v7488)
  t253 = extract<7:0>(v7636)
  t254 = (0x2 * extract<7:0>(v7636))
  t255 = (0x3 * extract<7:0>(v7636))
  t256 = (0x4 * extract<7:0>(v7636))
  t257 = (0x5 * extract<7:0>(v7636))
  t258 = (0x6 * extract<7:0>(v7636))
  t259 = (0x7 * extract<7:0>(v7636))
  t260 = (0x8 * extract<7:0>(v7636))
  t261 = (0x9 * extract<7:0>(v7636))
  t262 = (0xa * extract<7:0>(v7636))
  t263 = (0xb * extract<7:0>(v7636))
  t264 = (0xc * extract<7:0>(v7636))
  t265 = (0xd * extract<7:0>(v7636))
  t266 = (0xe * extract<7:0>(v7636))
  t267 = (0xf * extract<7:0>(v7636))
  t268 = (0x10 * extract<7:0>(v7636))
  t269 = (0x11 * extract<7:0>(v7636))
  t270 = (0x12 * extract<7:0>(v7636))
  t271 = (0x13 * extract<7:0>(v7636))
  t272 = (0x14 * extract<7:0>(v7636))
  t273 = (0x15 * extract<7:0>(v7636))
  t274 = (0x16 * extract<7:0>(v7636))
  t275 = (0x17 * extract<7:0>(v7636))
  t276 = (0x18 * extract<7:0>(v7636))
  t277 = (0x19 * extract<7:0>(v7636))
  t278 = (0x1a * extract<7:0>(v7636))
  t279 = (0x1b * extract<7:0>(v7636))
  t280 = (0x1c * extract<7:0>(v7636))
  t281 = (0x1d * extract<7:0>(v7636))
  t282 = (0x1e * extract<7:0>(v7636))
  t283 = (0x1f * extract<7:0>(v7636))
  t284 = (0x20 * extract<7:0>(v7636))
  t285 = (0x21 * extract<7:0>(v7636))
  t286 = (0x22 * extract<7:0>(v7636))
  t287 = (0x23 * extract<7:0>(v7636))
  t288 = (0x24 * extract<7:0>(v7636))
  t289 = (0x25 * extract<7:0>(v7636))
  t290 = (0x26 * extract<7:0>(v7636))
  t291 = (0x27 * extract<7:0>(v7636))
  t292 = (0x28 * extract<7:0>(v7636))
  t293 = (0x29 * extract<7:0>(v7636))
  t294 = (0x2a * extract<7:0>(v7636))
  t295 = (0x2b * extract<7:0>(v7636))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426ae283: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142993edf: mov rbp, rsp
    rbp = v2770;

    // 0x142993ee9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142993ef1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142993f0d: mov rcx, rax
    rcx = v2805;

    // 0x142993f30: setb bl
    rbx = t1;

    // 0x142993f5d: mov r11, r8
    r11 = v2887;

    // 0x142993f76: mov r10, rdi
    r10 = v2868;

    // 0x142993f83: mov rdi, rsi
    rdi = v2792;

    // 0x142993f8d: add r15, rcx
    r15 = v2922;

    // 0x142993fb9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142993fbe: add rcx, rdx
    rcx = t2;

    // 0x142993fe8: mov r9, rsi
    r9 = v3050;

    // 0x142993feb: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x142993ff3: mov rdx, rax
    rdx = v2805;

    // 0x142993ff6: sub rdx, r8
    rdx = t3;

    // 0x142993ffd: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x142994005: sub rdx, rcx
    rdx = t4;

    // 0x142994008: sub rdx, r15
    rdx = t5;

    // 0x142994015: add rsi, rdx
    rsi = t6;

    // 0x142994018: mov edx, ebx
    rdx = t7;

    // 0x14299401a: or dl, r9b
    rdx = t8;

    // 0x142994020: imul rsi, rdx
    rsi = v3097;

    // 0x142994024: add r15, r8
    r15 = t9;

    // 0x142994027: add r15, rcx
    r15 = t10;

    // 0x14299402a: add r15, rsi
    r15 = t11;

    // 0x142994031: mov rcx, rdi
    rcx = v2930;

    // 0x142994064: imul rsi, r11
    rsi = v3185;

    // 0x142994080: add rbx, rsi
    rbx = v3210;

    // 0x1429940ad: imul rsi, r11
    rsi = v3283;

    // 0x1429940bb: mov rdi, rsi
    rdi = v3306;

    // 0x1429940be: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1429940ea: sub rax, rdx
    rax = v3357;

    // 0x1429940fd: add rdi, rdx
    rdi = v3383;

    // 0x142994108: add rdi, rsi
    rdi = v3391;

    // 0x14299410f: mov rsi, r12
    rsi = v2673;

    // 0x142994147: mov rdx, rcx
    rdx = v3485;

    // 0x14299414a: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x142994156: mov r8, rcx
    r8 = v3495;

    // 0x142994180: imul rdx, r11
    rdx = v3493;

    // 0x14299418f: mov r11, r15
    r11 = v3592;

    // 0x1429941a1: add r11, rax
    r11 = v3605;

    // 0x1429941ab: mov r14, rdx
    r14 = v3628;

    // 0x1429941b2: add r14, r11
    r14 = v3620;

    // 0x1429941f3: mov r13, r14
    r13 = v3641;

    // 0x14299424c: mov rax, qword ptr [rbp - 0x70]
    rax = v3495;

    // 0x142994264: mov rcx, rsi
    rcx = v3658;

    // 0x1429942ad: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x1429942b8: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1429942bf: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1429942ca: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x1429942d6: mov rdi, qword ptr [rsi + 0xe8]
    rdi = v2051;

    // 0x1429942e4: mov rdi, qword ptr [rsi + 0x158]
    rdi = v2059;

    // 0x1429942f2: mov rdi, qword ptr [rsi + 0x170]
    rdi = v2049;

    // 0x14299430a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2943;

    // 0x142994327: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3137;

    // 0x14299435d: mov rcx, rdx
    rcx = v4235;

    // 0x14299438c: mov rdi, rax
    rdi = v4114;

    // 0x142994396: mov rcx, rdi
    rcx = v4314;

    // 0x14299439d: mov r9, rdi
    r9 = v4314;

    // 0x1429943a7: add r8, rdx
    r8 = v4291;

    // 0x1429943b1: mov r11, r9
    r11 = v4358;

    // 0x1429943be: mov rdi, rax
    rdi = v4114;

    // 0x1429943c8: mov rcx, rdi
    rcx = v4375;

    // 0x1429943cf: mov rdx, rdi
    rdx = v4375;

    // 0x1429943e6: mov r10, rax
    r10 = v4114;

    // 0x1429943f0: mov rcx, r10
    rcx = v4422;

    // 0x1429943f7: mov rdi, r10
    rdi = v4422;

    // 0x142994419: mov r9, rax
    r9 = v4114;

    // 0x142994423: mov rcx, r9
    rcx = v4484;

    // 0x14299442a: mov r10, r9
    r10 = v4484;

    // 0x142994486: mov rcx, rax
    rcx = v4602;

    // 0x14299448d: mov r9, rax
    r9 = v4602;

    // 0x1429944b0: mov rax, qword ptr [rbp - 0x50]
    rax = v3535;

    // 0x1429944b4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3562;

    // 0x1429944bf: mov r9, rcx
    r9 = v4672;

    // 0x1429944cc: mov rdx, r11
    rdx = v4670;

    // 0x1429944cf: xor rdx, rax
    rdx = v4676;

    // 0x1429944d6: mov rcx, rdx
    rcx = v4687;

    // 0x1429944dd: mov rdi, rdx
    rdi = v4687;

    // 0x1429944ea: mov r10, r9
    r10 = v4716;

    // 0x142994502: mov rsi, r11
    rsi = v4670;

    // 0x142994505: xor rsi, rdx
    rsi = v4747;

    // 0x14299450c: mov rcx, rsi
    rcx = v4758;

    // 0x142994513: mov rax, rsi
    rax = v4758;

    // 0x14299451a: shr rax, cl
    rax = v4773;

    // 0x14299453e: mov rdi, r11
    rdi = v4670;

    // 0x142994541: mov rbx, r11
    rbx = v4670;

    // 0x142994544: xor rdi, rsi
    rdi = v4814;

    // 0x14299454b: mov rcx, rdi
    rcx = v4827;

    // 0x142994552: mov r9, rdi
    r9 = v4827;

    // 0x142994577: mov r12, qword ptr [rbp - 0x98]
    r12 = v2794;

    // 0x14299458a: mov r11, qword ptr [rbp - 0x40]
    r11 = v2889;

    // 0x14299459f: sub rsi, r15
    rsi = v4924;

    // 0x1429945a2: imul rsi, rcx
    rsi = v4926;

    // 0x1429945bd: mov r9, rbx
    r9 = v4818;

    // 0x1429945c0: xor r9, rdi
    r9 = v4958;

    // 0x1429945c7: mov rcx, r9
    rcx = v4969;

    // 0x1429945ce: mov r10, r9
    r10 = v4969;

    // 0x1429945df: mov rdi, r11
    rdi = v4904;

    // 0x142994601: mov r10, rcx
    r10 = v5052;

    // 0x142994612: mov r9, rbx
    r9 = v4818;

    // 0x142994615: mov r13, rbx
    r13 = v4818;

    // 0x142994618: xor r9, rdi
    r9 = v5058;

    // 0x14299461f: mov rcx, r9
    rcx = v5071;

    // 0x142994626: mov rbx, r9
    rbx = v5071;

    // 0x142994630: mov rcx, r10
    rcx = v5054;

    // 0x14299464a: add rsi, r15
    rsi = v4934;

    // 0x14299464d: mov rax, rbx
    rax = v5131;

    // 0x142994664: add r10, rsi
    r10 = v5149;

    // 0x142994671: mov rax, r13
    rax = v5062;

    // 0x142994674: xor rax, rdi
    rax = v5189;

    // 0x14299467b: mov rcx, rax
    rcx = v5200;

    // 0x142994682: mov rsi, rax
    rsi = v5200;

    // 0x142994699: mov rbx, r13
    rbx = v5062;

    // 0x14299469c: xor rbx, r9
    rbx = v5236;

    // 0x1429946a3: mov rcx, rbx
    rcx = v5247;

    // 0x1429946aa: mov rax, rbx
    rax = v5247;

    // 0x1429946cc: mov r9, r13
    r9 = v5062;

    // 0x1429946cf: xor r9, rdi
    r9 = v5298;

    // 0x1429946d6: mov rcx, r9
    rcx = v5309;

    // 0x1429946dd: mov rbx, r9
    rbx = v5309;

    // 0x14299470e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2914;

    // 0x142994743: mov r9, r13
    r9 = v5062;

    // 0x142994746: mov rsi, r13
    rsi = v5062;

    // 0x142994750: xor r9, rdi
    r9 = v5432;

    // 0x142994757: mov rcx, r9
    rcx = v5456;

    // 0x14299475e: mov r15, r9
    r15 = v5456;

    // 0x142994772: mov r13, qword ptr [rbp - 0x38]
    r13 = v3414;

    // 0x1429947a7: mov rdi, rdx
    rdi = v5551;

    // 0x1429947b8: xor rsi, r8
    rsi = v5571;

    // 0x1429947bf: mov rcx, rsi
    rcx = v5580;

    // 0x1429947c6: mov rdx, rsi
    rdx = v5580;

    // 0x1429947e1: mov rcx, rdx
    rcx = v5620;

    // 0x1429947e7: sub rcx, r11
    rcx = v5640;

    // 0x142994801: mov r14, qword ptr [rbp - 0x70]
    r14 = v3495;

    // 0x142994805: mov rbx, r14
    rbx = v5668;

    // 0x142994808: xor rbx, r9
    rbx = v5666;

    // 0x14299480f: mov rcx, rbx
    rcx = v5679;

    // 0x142994816: mov r8, rbx
    r8 = v5679;

    // 0x14299482d: mov r15, r14
    r15 = v5668;

    // 0x142994830: xor r15, rbx
    r15 = v5715;

    // 0x142994837: mov rcx, r15
    rcx = v5726;

    // 0x14299483e: mov r13, r15
    r13 = v5726;

    // 0x142994860: mov rbx, r14
    rbx = v5668;

    // 0x142994863: xor rbx, r9
    rbx = v5777;

    // 0x14299486a: mov rcx, rbx
    rcx = v5788;

    // 0x142994871: mov r15, rbx
    r15 = v5788;

    // 0x1429948a3: mov r9, r12
    r9 = v4887;

    // 0x1429948a9: mov rax, qword ptr [rbp - 0x30]
    rax = v3052;

    // 0x1429948b4: add rsi, r10
    rsi = v5181;

    // 0x1429948e4: mov rax, r14
    rax = v5668;

    // 0x1429948e7: xor rax, r15
    rax = v5923;

    // 0x1429948ee: mov rcx, rax
    rcx = v5934;

    // 0x1429948f5: mov r12, rax
    r12 = v5934;

    // 0x142994924: mov rdi, rcx
    rdi = v5997;

    // 0x142994931: xor r14, rax
    r14 = v6006;

    // 0x142994938: mov rcx, r14
    rcx = v6015;

    // 0x14299493f: mov r15, r14
    r15 = v6015;

    // 0x142994956: sub r15, r11
    r15 = v6062;

    // 0x142994959: sub r15, rdx
    r15 = v6070;

    // 0x14299495c: sub r15, rbx
    r15 = v6078;

    // 0x142994970: add rsi, rbx
    rsi = v6104;

    // 0x142994977: mov r15, rdi
    r15 = v6004;

    // 0x14299498e: add rsi, rax
    rsi = v6139;

    // 0x14299499f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4088;

    // 0x1429949a6: imul rax, r8
    rax = t12;

    // 0x1429949aa: mov rcx, r9
    rcx = v5857;

    // 0x1429949b3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4159;

    // 0x1429949ba: mov rdx, r14
    rdx = v6191;

    // 0x1429949c0: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2984;

    // 0x1429949c7: add rax, rdi
    rax = t13;

    // 0x1429949d8: lea rsi, [rdi + rdx]
    rsi = v6202;

    // 0x1429949dc: add rcx, rdi
    rcx = v6202;

    // 0x1429949e9: imul rdx, r8
    rdx = t14;

    // 0x1429949ed: add rdx, rdi
    rdx = t15;

    // 0x1429949f0: add rdi, r8
    rdi = t16;

    // 0x1429949f8: sub rsi, rax
    rsi = v6218;

    // 0x1429949fb: sub rcx, rax
    rcx = v6220;

    // 0x1429949fe: sub rdx, rax
    rdx = v6234;

    // 0x142994a01: sub rdi, rax
    rdi = v6242;

    // 0x142994a04: mov r8, qword ptr [rbp - 0x110]
    r8 = v3005;

    // 0x142994a0b: sub r8, rax
    r8 = v6286;

    // 0x142994a0e: add rax, qword ptr [rbp - 0x68]
    rax = v2964;

    // 0x142994a12: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6254;

    // 0x142994a1a: sub rdx, rsi
    rdx = t17;

    // 0x142994a1d: sub rdi, rsi
    rdi = t18;

    // 0x142994a20: sub r8, rsi
    r8 = t19;

    // 0x142994a2b: sub rdx, rcx
    rdx = v6316;

    // 0x142994a2e: sub rdi, rcx
    rdi = v6324;

    // 0x142994a31: sub r8, rcx
    r8 = v6332;

    // 0x142994a34: add rax, rcx
    rax = v6340;

    // 0x142994a37: mov r11, qword ptr [rbp - 0x28]
    r11 = v5395;

    // 0x142994a3f: sub rdi, rdx
    rdi = v6360;

    // 0x142994a42: mov rcx, r8
    rcx = v6368;

    // 0x142994a45: sub rcx, rdx
    rcx = v6398;

    // 0x142994a48: add rax, rdx
    rax = v6376;

    // 0x142994a4b: mov rdx, rdi
    rdx = v6390;

    // 0x142994a4e: mov r9, qword ptr [rbp - 0x20]
    r9 = v5551;

    // 0x142994a56: sub rcx, rdx
    rcx = v6400;

    // 0x142994a59: add rax, rdx
    rax = v6408;

    // 0x142994a69: or r15, qword ptr [rbp - 0x38]
    r15 = v5890;

    // 0x142994a71: add rdx, rcx
    rdx = v6457;

    // 0x142994a78: mov r10, qword ptr [rbp - 0x80]
    r10 = v3054;

    // 0x142994a7c: mov r8, qword ptr [rbp - 0x18]
    r8 = v4101;

    // 0x142994a80: sub r8, r10
    r8 = t20;

    // 0x142994a8b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5034;

    // 0x142994a9d: mov rcx, r14
    rcx = v6191;

    // 0x142994aa0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4129;

    // 0x142994aa7: or rcx, rdx
    rcx = v6516;

    // 0x142994aaa: lea r13, [r14 + rdx]
    r13 = v6516;

    // 0x142994aae: mov rdi, r13
    rdi = v6525;

    // 0x142994aba: mov rbx, r15
    rbx = v6450;

    // 0x142994abd: or rbx, r9
    rbx = v6418;

    // 0x142994ac4: or r9, r11
    r9 = v6384;

    // 0x142994ac7: or r9, rbx
    r9 = v6553;

    // 0x142994aca: mov rax, r8
    rax = v6484;

    // 0x142994ad1: add rax, r10
    rax = v6480;

    // 0x142994ae2: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4116;

    // 0x142994ae9: imul r12, r11
    r12 = t21;

    // 0x142994af7: mov r8, r11
    r8 = v6603;

    // 0x142994afa: imul r8, rsi
    r8 = t22;

    // 0x142994b08: mov rcx, r14
    rcx = v6191;

    // 0x142994b0e: and rdi, r10
    rdi = t23;

    // 0x142994b11: shr rdx, 0x28
    rdx = t24;

    // 0x142994b1c: or eax, edx
    rax = t25;

    // 0x142994b21: adc r14d, edx
    r14 = t26;

    // 0x142994b2a: sbb r14d, eax
    r14 = t27;

    // 0x142994b2d: shl r14, 0x28
    r14 = t28;

    // 0x142994b31: or r14, r13
    r14 = v6700;

    // 0x142994b3e: imul rax, r14
    rax = t29;

    // 0x142994b42: lea rdx, [r14 + r8]
    rdx = t30;

    // 0x142994b46: add rax, r8
    rax = t31;

    // 0x142994b49: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6720;

    // 0x142994b4e: sub rax, rdx
    rax = t32;

    // 0x142994b51: mov r14, qword ptr [rbp - 0x40]
    r14 = v5102;

    // 0x142994b59: add rax, rdx
    rax = v6730;

    // 0x142994b66: imul rcx, r11
    rcx = t33;

    // 0x142994b6d: imul rsi, r11
    rsi = t34;

    // 0x142994b71: add r12, rax
    r12 = t35;

    // 0x142994b74: sub rcx, rax
    rcx = t36;

    // 0x142994b77: sub rsi, rax
    rsi = t37;

    // 0x142994b7a: mov r8, qword ptr [rbp - 0x28]
    r8 = v5395;

    // 0x142994b82: add r12, rcx
    r12 = v6773;

    // 0x142994b85: sub rsi, rcx
    rsi = v6789;

    // 0x142994b8c: add rsi, r12
    rsi = v6803;

    // 0x142994b8f: mov r11, qword ptr [rbp - 0x20]
    r11 = v5551;

    // 0x142994b93: mov rax, r11
    rax = v6831;

    // 0x142994b96: mov r10, qword ptr [rbp - 0x70]
    r10 = v3495;

    // 0x142994bba: add rcx, r10
    rcx = v6835;

    // 0x142994bbd: sub rdx, r10
    rdx = v6849;

    // 0x142994bc0: add rdx, qword ptr [rbp - 0xf8]
    rdx = v4235;

    // 0x142994bcb: add rdx, rcx
    rdx = v6853;

    // 0x142994bce: mov r10, qword ptr [rbp - 0x80]
    r10 = v3054;

    // 0x142994bd2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5062;

    // 0x142994bd9: sub r10, rdi
    r10 = v6889;

    // 0x142994be4: mov rax, qword ptr [rbp - 0xa8]
    rax = v5527;

    // 0x142994bf2: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x142994bf6: mov r13, qword ptr [rbp - 0x30]
    r13 = v6147;

    // 0x142994bfe: mov rax, qword ptr [rbp - 0x68]
    rax = v6461;

    // 0x142994c07: mov rax, qword ptr [rbp - 0x18]
    rax = v6582;

    // 0x142994c20: setne al
    rax = t38;

    // 0x142994c23: or al, cl
    rax = t38;

    // 0x142994c25: and al, bl
    rax = t38;

    // 0x142994c2a: or rax, r15
    rax = v7000;

    // 0x142994c2d: imul rax, r10
    rax = v6893;

    // 0x142994c31: add rax, rdi
    rax = v7009;

    // 0x142994c3c: mov rax, qword ptr [rbp - 0x100]
    rax = v4142;

    // 0x142994c43: sub rax, rdi
    rax = v7032;

    // 0x142994c4a: add rax, rdi
    rax = v6891;

    // 0x142994c55: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4549;

    // 0x142994c59: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5131;

    // 0x142994c74: add rax, rcx
    rax = v7065;

    // 0x142994c88: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5620;

    // 0x142994c92: sub rdx, rcx
    rdx = v7115;

    // 0x142994c95: mov rsi, rdx
    rsi = v7123;

    // 0x142994ca9: add rax, rcx
    rax = v7143;

    // 0x142994cbd: add rcx, rdx
    rcx = v7161;

    // 0x142994cd2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4716;

    // 0x142994cf2: add rcx, rdx
    rcx = v7206;

    // 0x142994cf5: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7208;

    // 0x142994d15: sub rdx, rsi
    rdx = v7220;

    // 0x142994d29: sub rdx, rdi
    rdx = v7250;

    // 0x142994d3d: sub rdx, r8
    rdx = v7272;

    // 0x142994d52: sub rdx, r10
    rdx = v7294;

    // 0x142994d6a: add rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x142994d74: add rax, rsi
    rax = v7346;

    // 0x142994d77: add rax, rdi
    rax = v7354;

    // 0x142994d7a: add rax, r8
    rax = v7362;

    // 0x142994d7d: add rax, r10
    rax = v7370;

    // 0x142994d80: add rax, r11
    rax = v7378;

    // 0x142994d9a: pop rbp
    rbp = v2057;

    // 0x1403c5e5a: mov rsp, r12
    rsp = v6921;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6936;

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
    r9 = v6823;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6881;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7013;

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
    rdx = v7046;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7444;

    // 0x14014ff7b: mov rax, rcx
    rax = v7438;

    // 0x14014ff88: mov r10, rsi
    r10 = v7572;

    // 0x14014ff8b: imul r10, r8
    r10 = t39;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7580;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t40;

    // 0x14014ff96: mov rcx, r10
    rcx = v7580;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t41;

    // 0x14014ff9d: shr rbx, cl
    rbx = t42;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7494;

    // 0x14014ffa3: xor rbx, r10
    rbx = t43;

    // 0x14014ffa6: imul rbx, r8
    rbx = t44;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t45;

    // 0x14014ffb1: or rax, r9
    rax = v7468;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t46;

    // 0x14014ffc9: neg rcx
    rcx = t47;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t48;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t49;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t50;

    // 0x14014fff8: imul rdx, rbx
    rdx = t51;

    // 0x140150003: sub r9, rdx
    r9 = t52;

    // 0x140150006: mov rdx, rax
    rdx = v7636;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t53;
    *(uint8_t*)0x7fff001fee4e = t54;
    *(uint8_t*)0x7fff001fee4d = t55;
    *(uint8_t*)0x7fff001fee4c = t56;
    *(uint8_t*)0x7fff001fee4b = t57;
    *(uint8_t*)0x7fff001fee4a = t58;
    *(uint8_t*)0x7fff001fee49 = t59;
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
    *(uint8_t*)0x7fff001fee77 = t60;
    *(uint8_t*)0x7fff001fee76 = t61;
    *(uint8_t*)0x7fff001fee75 = t62;
    *(uint8_t*)0x7fff001fee74 = t63;
    *(uint8_t*)0x7fff001fee73 = t64;
    *(uint8_t*)0x7fff001fee72 = t65;
    *(uint8_t*)0x7fff001fee71 = t66;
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
    *(uint8_t*)0x7fff001fee97 = t67;
    *(uint8_t*)0x7fff001fee96 = t68;
    *(uint8_t*)0x7fff001fee95 = t69;
    *(uint8_t*)0x7fff001fee94 = t70;
    *(uint8_t*)0x7fff001fee93 = t71;
    *(uint8_t*)0x7fff001fee92 = t72;
    *(uint8_t*)0x7fff001fee91 = t73;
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
    *(uint8_t*)0x7fff001feecf = t74;
    *(uint8_t*)0x7fff001feece = t75;
    *(uint8_t*)0x7fff001feecd = t76;
    *(uint8_t*)0x7fff001feecc = t77;
    *(uint8_t*)0x7fff001feecb = t78;
    *(uint8_t*)0x7fff001feeca = t79;
    *(uint8_t*)0x7fff001feec9 = t80;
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
    *(uint8_t*)0x7fff001fee27 = t81;
    *(uint8_t*)0x7fff001fee26 = t82;
    *(uint8_t*)0x7fff001fee25 = t83;
    *(uint8_t*)0x7fff001fee24 = t84;
    *(uint8_t*)0x7fff001fee23 = t85;
    *(uint8_t*)0x7fff001fee22 = t86;
    *(uint8_t*)0x7fff001fee21 = t87;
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
    *(uint8_t*)0x7fff001fef2f = t88;
    *(uint8_t*)0x7fff001fef2e = t89;
    *(uint8_t*)0x7fff001fef2d = t90;
    *(uint8_t*)0x7fff001fef2c = t91;
    *(uint8_t*)0x7fff001fef2b = t92;
    *(uint8_t*)0x7fff001fef2a = t93;
    *(uint8_t*)0x7fff001fef29 = t94;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t95;
    *(uint8_t*)0x7fff001fef3e = t96;
    *(uint8_t*)0x7fff001fef3d = t97;
    *(uint8_t*)0x7fff001fef3c = t98;
    *(uint8_t*)0x7fff001fef3b = t99;
    *(uint8_t*)0x7fff001fef3a = t100;
    *(uint8_t*)0x7fff001fef39 = t101;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t102;
    *(uint8_t*)0x7fff001fef46 = t103;
    *(uint8_t*)0x7fff001fef45 = t104;
    *(uint8_t*)0x7fff001fef44 = t105;
    *(uint8_t*)0x7fff001fef43 = t106;
    *(uint8_t*)0x7fff001fef42 = t107;
    *(uint8_t*)0x7fff001fef41 = t108;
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
    *(uint8_t*)0x7fff001fef67 = t109;
    *(uint8_t*)0x7fff001fef66 = t110;
    *(uint8_t*)0x7fff001fef65 = t111;
    *(uint8_t*)0x7fff001fef64 = t112;
    *(uint8_t*)0x7fff001fef63 = t113;
    *(uint8_t*)0x7fff001fef62 = t114;
    *(uint8_t*)0x7fff001fef61 = t115;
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
    *(uint8_t*)0x7fff001fef97 = t116;
    *(uint8_t*)0x7fff001fef96 = t117;
    *(uint8_t*)0x7fff001fef95 = t118;
    *(uint8_t*)0x7fff001fef94 = t119;
    *(uint8_t*)0x7fff001fef93 = t120;
    *(uint8_t*)0x7fff001fef92 = t121;
    *(uint8_t*)0x7fff001fef91 = t122;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t123;
    *(uint8_t*)0x7fff001fef9e = t124;
    *(uint8_t*)0x7fff001fef9d = t125;
    *(uint8_t*)0x7fff001fef9c = t126;
    *(uint8_t*)0x7fff001fef9b = t127;
    *(uint8_t*)0x7fff001fef9a = t128;
    *(uint8_t*)0x7fff001fef99 = t129;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t130;
    *(uint8_t*)0x7fff001fefb6 = t131;
    *(uint8_t*)0x7fff001fefb5 = t132;
    *(uint8_t*)0x7fff001fefb4 = t133;
    *(uint8_t*)0x7fff001fefb3 = t134;
    *(uint8_t*)0x7fff001fefb2 = t135;
    *(uint8_t*)0x7fff001fefb1 = t136;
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

    // 0x1403a6e6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426ae294: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426ae2a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142993ede: push rbp
    *(uint8_t*)0x7fff001fee37 = t109;
    *(uint8_t*)0x7fff001fee36 = t110;
    *(uint8_t*)0x7fff001fee35 = t111;
    *(uint8_t*)0x7fff001fee34 = t112;
    *(uint8_t*)0x7fff001fee33 = t113;
    *(uint8_t*)0x7fff001fee32 = t114;
    *(uint8_t*)0x7fff001fee31 = t115;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142993f2d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xece120194c6bcbf1;

    // 0x142993f33: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142993f42: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xece120194c6bcbf2;

    // 0x142993f56: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd875030d9a8fa08;

    // 0x142993f6a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd875030d9a8fa07;

    // 0x142993f70: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142993f86: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x142993f90: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x142993fa1: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2964;

    // 0x142993fb2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xea;
    *(uint8_t*)0x7fff001fed2e = 0x66;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0x26;
    *(uint8_t*)0x7fff001fed2b = 0x37;
    *(uint8_t*)0x7fff001fed2a = 0x56;
    *(uint8_t*)0x7fff001fed29 = 0xd4;
    *(uint64_t*)0x7fff001fed28 = v2984;

    // 0x142993fc1: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t137;
    *(uint8_t*)0x7fff001fed26 = t138;
    *(uint8_t*)0x7fff001fed25 = t139;
    *(uint8_t*)0x7fff001fed24 = t140;
    *(uint8_t*)0x7fff001fed23 = t141;
    *(uint8_t*)0x7fff001fed22 = t142;
    *(uint8_t*)0x7fff001fed21 = t143;
    *(uint64_t*)0x7fff001fed20 = v3005;

    // 0x142993fe1: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xca26714b5b5f6994;

    // 0x142993ff9: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t144;
    *(uint8_t*)0x7fff001fedb6 = t145;
    *(uint8_t*)0x7fff001fedb5 = t146;
    *(uint8_t*)0x7fff001fedb4 = t147;
    *(uint8_t*)0x7fff001fedb3 = t148;
    *(uint8_t*)0x7fff001fedb2 = t149;
    *(uint8_t*)0x7fff001fedb1 = t150;
    *(uint64_t*)0x7fff001fedb0 = v3054;

    // 0x142994018: mov edx, ebx
    *(bytes<0>*)<sym> = t151;

    // 0x14299402d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t152;
    *(uint8_t*)0x7fff001fee0e = t153;
    *(uint8_t*)0x7fff001fee0d = t154;
    *(uint8_t*)0x7fff001fee0c = t155;
    *(uint8_t*)0x7fff001fee0b = t156;
    *(uint8_t*)0x7fff001fee0a = t157;
    *(uint8_t*)0x7fff001fee09 = t158;
    *(uint64_t*)0x7fff001fee08 = v3137;

    // 0x142994078: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2914;

    // 0x1429940b1: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2889;

    // 0x142994100: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3052;

    // 0x14299410b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3414;

    // 0x142994112: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x142994120: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x8a;
    *(uint8_t*)0x7fff001fed9e = 0x95;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0x1c;
    *(uint8_t*)0x7fff001fed9b = 0xe;
    *(uint8_t*)0x7fff001fed9a = 0xe8;
    *(uint8_t*)0x7fff001fed99 = 0xb0;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x142994159: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3495;

    // 0x142994171: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x33;
    *(uint8_t*)0x7fff001fede1 = 0x7b;
    *(uint64_t*)0x7fff001fede0 = v3535;

    // 0x14299417c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3562;

    // 0x142994184: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3577;

    // 0x14299419d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3605;

    // 0x142994200: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x142994210: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142994217: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x14299426d: cmp qword ptr [rbp - 0x58], r11
    *(bytes<0>*)<sym> = v3605;

    // 0x142994274: cmp rsi, r11
    *(bytes<0>*)<sym> = v3658;

    // 0x142994292: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429942a9: cmp r13d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x104684b;

    // 0x1429942bb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xa2;
    *(uint8_t*)0x7fff001fedde = 0xe7;
    *(uint8_t*)0x7fff001feddd = 0x8b;
    *(uint8_t*)0x7fff001feddc = 0x68;
    *(uint8_t*)0x7fff001feddb = 0x65;
    *(uint8_t*)0x7fff001fedda = 0x7a;
    *(uint8_t*)0x7fff001fedd9 = 0x6c;
    *(uint64_t*)0x7fff001fedd8 = v4075;

    // 0x1429942c3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t159;
    *(uint8_t*)0x7fff001fed5e = t160;
    *(uint8_t*)0x7fff001fed5d = t161;
    *(uint8_t*)0x7fff001fed5c = t162;
    *(uint8_t*)0x7fff001fed5b = t163;
    *(uint8_t*)0x7fff001fed5a = t164;
    *(uint8_t*)0x7fff001fed59 = t165;
    *(uint64_t*)0x7fff001fed58 = v4088;

    // 0x1429942ce: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t166;
    *(uint8_t*)0x7fff001fee1e = t167;
    *(uint8_t*)0x7fff001fee1d = t168;
    *(uint8_t*)0x7fff001fee1c = t169;
    *(uint8_t*)0x7fff001fee1b = t170;
    *(uint8_t*)0x7fff001fee1a = t171;
    *(uint8_t*)0x7fff001fee19 = t172;
    *(uint64_t*)0x7fff001fee18 = v4101;

    // 0x1429942dd: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t173;
    *(uint8_t*)0x7fff001fed46 = t174;
    *(uint8_t*)0x7fff001fed45 = t175;
    *(uint8_t*)0x7fff001fed44 = t176;
    *(uint8_t*)0x7fff001fed43 = t177;
    *(uint8_t*)0x7fff001fed42 = t178;
    *(uint8_t*)0x7fff001fed41 = t179;
    *(uint64_t*)0x7fff001fed40 = v4116;

    // 0x1429942eb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t180;
    *(uint8_t*)0x7fff001fed4e = t181;
    *(uint8_t*)0x7fff001fed4d = t182;
    *(uint8_t*)0x7fff001fed4c = t183;
    *(uint8_t*)0x7fff001fed4b = t184;
    *(uint8_t*)0x7fff001fed4a = t185;
    *(uint8_t*)0x7fff001fed49 = t186;
    *(uint64_t*)0x7fff001fed48 = v4129;

    // 0x1429942f9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t187;
    *(uint8_t*)0x7fff001fed36 = t188;
    *(uint8_t*)0x7fff001fed35 = t189;
    *(uint8_t*)0x7fff001fed34 = t190;
    *(uint8_t*)0x7fff001fed33 = t191;
    *(uint8_t*)0x7fff001fed32 = t192;
    *(uint8_t*)0x7fff001fed31 = t193;
    *(uint64_t*)0x7fff001fed30 = v4142;

    // 0x142994312: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4159;

    // 0x14299432b: movups xmmword ptr [rsi + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14299434b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x51;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x8;
    *(uint8_t*)0x7fff001fed3c = 0xd0;
    *(uint8_t*)0x7fff001fed3b = 0x96;
    *(uint8_t*)0x7fff001fed3a = 0x27;
    *(uint8_t*)0x7fff001fed39 = 0xa3;
    *(uint64_t*)0x7fff001fed38 = v4235;

    // 0x14299445b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x58;
    *(uint8_t*)0x7fff001fedd6 = 0x9;
    *(uint8_t*)0x7fff001fedd5 = 0x50;
    *(uint8_t*)0x7fff001fedd4 = 0x42;
    *(uint8_t*)0x7fff001fedd3 = 0x61;
    *(uint8_t*)0x7fff001fedd2 = 0x2f;
    *(uint8_t*)0x7fff001fedd1 = 0x5b;
    *(uint64_t*)0x7fff001fedd0 = v4549;

    // 0x1429944ad: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc0987a8843c71e05;

    // 0x1429944ed: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4716;

    // 0x142994591: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4906;

    // 0x1429945a9: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0x6b;
    *(uint8_t*)0x7fff001fed6d = 0x3a;
    *(uint8_t*)0x7fff001fed6c = 0xdf;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xbe;
    *(uint64_t*)0x7fff001fed68 = v4938;

    // 0x1429945f7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x5a;
    *(uint8_t*)0x7fff001fed86 = 0xdb;
    *(uint8_t*)0x7fff001fed85 = 0x50;
    *(uint8_t*)0x7fff001fed84 = 0xc3;
    *(uint8_t*)0x7fff001fed83 = 0x9e;
    *(uint8_t*)0x7fff001fed82 = 0xcc;
    *(uint8_t*)0x7fff001fed81 = 0xd0;
    *(uint64_t*)0x7fff001fed80 = v5034;

    // 0x142994635: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5102;

    // 0x142994643: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x20;
    *(uint8_t*)0x7fff001fed66 = 0xe1;
    *(uint8_t*)0x7fff001fed65 = 0x52;
    *(uint8_t*)0x7fff001fed64 = 0x61;
    *(uint8_t*)0x7fff001fed63 = 0x54;
    *(uint8_t*)0x7fff001fed62 = 0x2a;
    *(uint8_t*)0x7fff001fed61 = 0x18;
    *(uint64_t*)0x7fff001fed60 = v5131;

    // 0x142994724: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5395;

    // 0x14299472f: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xeb;
    *(uint8_t*)0x7fff001fed76 = 0xfe;
    *(uint8_t*)0x7fff001fed75 = 0xdf;
    *(uint8_t*)0x7fff001fed74 = 0xa7;
    *(uint8_t*)0x7fff001fed73 = 0xc7;
    *(uint8_t*)0x7fff001fed72 = 0x5b;
    *(uint8_t*)0x7fff001fed71 = 0xf9;
    *(uint64_t*)0x7fff001fed70 = v5412;

    // 0x142994749: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5062;

    // 0x142994776: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4343;

    // 0x142994793: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7c;
    *(uint8_t*)0x7fff001fed8e = 0xdb;
    *(uint8_t*)0x7fff001fed8d = 0xda;
    *(uint8_t*)0x7fff001fed8c = 0x16;
    *(uint8_t*)0x7fff001fed8b = 0x68;
    *(uint8_t*)0x7fff001fed8a = 0x75;
    *(uint8_t*)0x7fff001fed89 = 0x2d;
    *(uint64_t*)0x7fff001fed88 = v5527;

    // 0x1429947aa: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5551;

    // 0x1429947da: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x5b;
    *(uint8_t*)0x7fff001fed7e = 0x24;
    *(uint8_t*)0x7fff001fed7d = 0xe1;
    *(uint8_t*)0x7fff001fed7c = 0x24;
    *(uint8_t*)0x7fff001fed7b = 0xa4;
    *(uint8_t*)0x7fff001fed7a = 0xd2;
    *(uint8_t*)0x7fff001fed79 = 0xfb;
    *(uint64_t*)0x7fff001fed78 = v5620;

    // 0x1429948c8: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5890;

    // 0x142994913: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3f1000e8e55e488c;

    // 0x14299497a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6004;

    // 0x142994991: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x66;
    *(uint8_t*)0x7fff001fee06 = 0xf3;
    *(uint8_t*)0x7fff001fee05 = 0xb4;
    *(uint8_t*)0x7fff001fee04 = 0xba;
    *(uint8_t*)0x7fff001fee03 = 0x64;
    *(uint8_t*)0x7fff001fee02 = 0x32;
    *(uint8_t*)0x7fff001fee01 = 0xe5;
    *(uint64_t*)0x7fff001fee00 = v6147;

    // 0x142994a74: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6461;

    // 0x142994ad4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t194;
    *(uint8_t*)0x7fff001fee1e = t195;
    *(uint8_t*)0x7fff001fee1d = t196;
    *(uint8_t*)0x7fff001fee1c = t197;
    *(uint8_t*)0x7fff001fee1b = t198;
    *(uint8_t*)0x7fff001fee1a = t199;
    *(uint8_t*)0x7fff001fee19 = t200;
    *(uint64_t*)0x7fff001fee18 = v6582;

    // 0x142994b1c: or eax, edx
    *(bytes<0>*)<sym> = t201;

    // 0x142994b1e: cmp rdi, rcx
    *(bytes<0>*)<sym> = v6628;

    // 0x142994b21: adc r14d, edx
    *(bytes<0>*)<sym> = t202;

    // 0x142994b27: cmp rdi, r13
    *(bytes<0>*)<sym> = v6628;

    // 0x142994b2a: sbb r14d, eax
    *(bytes<0>*)<sym> = t203;

    // 0x142994bfa: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x66;
    *(uint8_t*)0x7fff001fee46 = 0xf3;
    *(uint8_t*)0x7fff001fee45 = 0xb4;
    *(uint8_t*)0x7fff001fee44 = 0xba;
    *(uint8_t*)0x7fff001fee43 = 0x64;
    *(uint8_t*)0x7fff001fee42 = 0x32;
    *(uint8_t*)0x7fff001fee41 = 0xe5;
    *(uint64_t*)0x7fff001fee40 = v6923;

    // 0x142994c02: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6936;

    // 0x142994c0b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
    *(uint64_t*)0x7fff001fee70 = v6949;

    // 0x142994c10: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v6823;

    // 0x142994c18: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6881;

    // 0x142994c34: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
    *(uint64_t*)0x7fff001fef60 = v7013;

    // 0x142994c4d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7046;

    // 0x142994cc0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7173;

    // 0x1403c5e5d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x1403c5e62;

    // 0x1403c5e6a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x1403c5e6e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t225;
    *(uint8_t*)0x7fff001feff6 = t226;
    *(uint8_t*)0x7fff001feff5 = t227;
    *(uint8_t*)0x7fff001feff4 = t228;
    *(uint8_t*)0x7fff001feff3 = t229;
    *(uint8_t*)0x7fff001feff2 = t230;
    *(uint8_t*)0x7fff001feff1 = t231;
    *(uint64_t*)0x7fff001feff0 = v7450;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t232;
    *(uint8_t*)0x7fff001fefee = t233;
    *(uint8_t*)0x7fff001fefed = t234;
    *(uint8_t*)0x7fff001fefec = t235;
    *(uint8_t*)0x7fff001fefeb = t236;
    *(uint8_t*)0x7fff001fefea = t237;
    *(uint8_t*)0x7fff001fefe9 = t238;
    *(uint64_t*)0x7fff001fefe8 = v7458;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t239;
    *(uint8_t*)0x7fff001fefe6 = t240;
    *(uint8_t*)0x7fff001fefe5 = t241;
    *(uint8_t*)0x7fff001fefe4 = t242;
    *(uint8_t*)0x7fff001fefe3 = t243;
    *(uint8_t*)0x7fff001fefe2 = t244;
    *(uint8_t*)0x7fff001fefe1 = t245;
    *(uint64_t*)0x7fff001fefe0 = v7490;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t246;
    *(uint8_t*)0x7fff001fefde = t247;
    *(uint8_t*)0x7fff001fefdd = t248;
    *(uint8_t*)0x7fff001fefdc = t249;
    *(uint8_t*)0x7fff001fefdb = t250;
    *(uint8_t*)0x7fff001fefda = t251;
    *(uint8_t*)0x7fff001fefd9 = t252;
    *(uint64_t*)0x7fff001fefd8 = v7488;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t253;
    *(uint8_t*)0x0 = t253;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;
```
