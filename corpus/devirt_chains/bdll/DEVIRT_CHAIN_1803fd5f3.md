# Devirtualized pseudocode — chain bdll_1803fd5f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fd5f3` |
| seed | `0x428e23e3e45bd0e4` |
| insns_emulated | `1031` |
| expected_insns | `939` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 924 |
| raw mem_writes | 1147 |
| stmts after lifting | 2071 |
| constant-only writes before fold | 1289 |
| constant-only writes after fold  | 1289 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x6bad7255c455a5c0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2865 - v2859)
    t2 = (v3178 - v2903)
    t3 = (v3342 + v2963)
    t4 = (v3373 + v3360)
    t5 = (v3654 - v3002)
    t6 = (v3656 - v3672)
    t7 = (v3689 + v3681)
    t8 = (v3672 + v3002)
    t9 = (v5603 * v5605)
   t10 = (v5842 - v5844)
   t11 = (v5870 - v5860)
   t12 = (v5882 + v5874)
   t13 = (v5896 - v5860)
   t14 = (v5906 - v5860)
   t15 = (v5898 + v5926)
   t16 = (v5952 + v5976)
   t17 = (v5607 - v3342)
   t18 = (v6107 + v6099)
   t19 = (v6132 - v6134)
   t20 = (v6136 + v6123)
   t21 = (v6160 + v6152)
   t22 = (v6176 - v6134)
   t23 = (v6204 + v6196)
   t24 = (v6237 - v6134)
   t25 = (v6271 + v6263)
   t26 = (v6281 - v6134)
   t27 = -(v6134)
   t28 = (v6327 + v6335)
   t29 = (v6383 + v6335)
   t30 = (v6490 - v6498)
   t31 = (v6508 + v6500)
   t32 = (v6534 - v6524)
   t33 = (v6548 + v6540)
   t34 = (v6229 - v6524)
   t35 = (v6578 + v6570)
   t36 = (v6637 * v6639)
   t37 = (v6639 - v6645)
   t38 = (v6641 - v6665)
   t39 = (v6720 - v6718)
   t40 = (v6736 - v6740)
   t41 = (v6772 + v6764)
   t42 = (v6782 - v6718)
   t43 = (v6784 + v5926)
   t44 = (v6812 + v6820)
   t45 = (v7035 - v6681)
   t46 = (v7749 * v7747)
   t47 = (v7755 >> 0x20)
   t48 = (v7764 >> 0x3c)
   t49 = (v7757 >> (zext<64>(extract<7:0>(v7766)) & 0x3f))
   t50 = (v7773 ^ v7751)
   t51 = (v7780 * v7747)
   t52 = (v7787 ^ v7745)
   t53 = (v7798 * v7791)
   t54 = (v7804 ^ v7800)
   t55 = (v7791 * v7821)
   t56 = (v7827 ^ v7823)
   t57 = (v7846 * v7743)
   t58 = extract<127:64>((zext<?>(v7846) * zext<?>(v7743)))
   t59 = extract<63:0>(bvudiv(concat(v7849, v7848), 0x0))
   t60 = extract<63:0>(bvurem(concat(v7849, v7848), 0x0))
   t61 = extract<63:56>(v2059)
   t62 = extract<55:48>(v2059)
   t63 = extract<47:40>(v2059)
   t64 = extract<39:32>(v2059)
   t65 = extract<31:24>(v2059)
   t66 = extract<23:16>(v2059)
   t67 = extract<15:8>(v2059)
   t68 = extract<63:56>(v2050)
   t69 = extract<55:48>(v2050)
   t70 = extract<47:40>(v2050)
   t71 = extract<39:32>(v2050)
   t72 = extract<31:24>(v2050)
   t73 = extract<23:16>(v2050)
   t74 = extract<15:8>(v2050)
   t75 = extract<63:56>(v2056)
   t76 = extract<55:48>(v2056)
   t77 = extract<47:40>(v2056)
   t78 = extract<39:32>(v2056)
   t79 = extract<31:24>(v2056)
   t80 = extract<23:16>(v2056)
   t81 = extract<15:8>(v2056)
   t82 = extract<63:56>(v2048)
   t83 = extract<55:48>(v2048)
   t84 = extract<47:40>(v2048)
   t85 = extract<39:32>(v2048)
   t86 = extract<31:24>(v2048)
   t87 = extract<23:16>(v2048)
   t88 = extract<15:8>(v2048)
   t89 = extract<63:56>(v2049)
   t90 = extract<55:48>(v2049)
   t91 = extract<47:40>(v2049)
   t92 = extract<39:32>(v2049)
   t93 = extract<31:24>(v2049)
   t94 = extract<23:16>(v2049)
   t95 = extract<15:8>(v2049)
   t96 = extract<63:56>(v2055)
   t97 = extract<55:48>(v2055)
   t98 = extract<47:40>(v2055)
   t99 = extract<39:32>(v2055)
  t100 = extract<31:24>(v2055)
  t101 = extract<23:16>(v2055)
  t102 = extract<15:8>(v2055)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2051)
  t111 = extract<55:48>(v2051)
  t112 = extract<47:40>(v2051)
  t113 = extract<39:32>(v2051)
  t114 = extract<31:24>(v2051)
  t115 = extract<23:16>(v2051)
  t116 = extract<15:8>(v2051)
  t117 = extract<63:56>(v2247)
  t118 = extract<55:48>(v2247)
  t119 = extract<47:40>(v2247)
  t120 = extract<39:32>(v2247)
  t121 = extract<31:24>(v2247)
  t122 = extract<23:16>(v2247)
  t123 = extract<15:8>(v2247)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2053)
  t132 = extract<55:48>(v2053)
  t133 = extract<47:40>(v2053)
  t134 = extract<39:32>(v2053)
  t135 = extract<31:24>(v2053)
  t136 = extract<23:16>(v2053)
  t137 = extract<15:8>(v2053)
  t138 = extract<63:56>(v2057)
  t139 = extract<55:48>(v2057)
  t140 = extract<47:40>(v2057)
  t141 = extract<39:32>(v2057)
  t142 = extract<31:24>(v2057)
  t143 = extract<23:16>(v2057)
  t144 = extract<15:8>(v2057)
  t145 = extract<63:56>(v2805)
  t146 = extract<55:48>(v2805)
  t147 = extract<47:40>(v2805)
  t148 = extract<39:32>(v2805)
  t149 = extract<31:24>(v2805)
  t150 = extract<23:16>(v2805)
  t151 = extract<15:8>(v2805)
  t152 = extract<63:56>(v2818)
  t153 = extract<55:48>(v2818)
  t154 = extract<47:40>(v2818)
  t155 = extract<39:32>(v2818)
  t156 = extract<31:24>(v2818)
  t157 = extract<23:16>(v2818)
  t158 = extract<15:8>(v2818)
  t159 = extract<63:56>(v2833)
  t160 = extract<55:48>(v2833)
  t161 = extract<47:40>(v2833)
  t162 = extract<39:32>(v2833)
  t163 = extract<31:24>(v2833)
  t164 = extract<23:16>(v2833)
  t165 = extract<15:8>(v2833)
  t166 = extract<63:56>(v2846)
  t167 = extract<55:48>(v2846)
  t168 = extract<47:40>(v2846)
  t169 = extract<39:32>(v2846)
  t170 = extract<31:24>(v2846)
  t171 = extract<23:16>(v2846)
  t172 = extract<15:8>(v2846)
  t173 = extract<63:56>(v2859)
  t174 = extract<55:48>(v2859)
  t175 = extract<47:40>(v2859)
  t176 = extract<39:32>(v2859)
  t177 = extract<31:24>(v2859)
  t178 = extract<23:16>(v2859)
  t179 = extract<15:8>(v2859)
  t180 = extract<63:56>(v2911)
  t181 = extract<55:48>(v2911)
  t182 = extract<47:40>(v2911)
  t183 = extract<39:32>(v2911)
  t184 = extract<31:24>(v2911)
  t185 = extract<23:16>(v2911)
  t186 = extract<15:8>(v2911)
  t187 = extract<63:56>(v2937)
  t188 = extract<55:48>(v2937)
  t189 = extract<47:40>(v2937)
  t190 = extract<39:32>(v2937)
  t191 = extract<31:24>(v2937)
  t192 = extract<23:16>(v2937)
  t193 = extract<15:8>(v2937)
  t194 = extract<63:56>(v2963)
  t195 = extract<55:48>(v2963)
  t196 = extract<47:40>(v2963)
  t197 = extract<39:32>(v2963)
  t198 = extract<31:24>(v2963)
  t199 = extract<23:16>(v2963)
  t200 = extract<15:8>(v2963)
  t201 = extract<63:56>(v2976)
  t202 = extract<55:48>(v2976)
  t203 = extract<47:40>(v2976)
  t204 = extract<39:32>(v2976)
  t205 = extract<31:24>(v2976)
  t206 = extract<23:16>(v2976)
  t207 = extract<15:8>(v2976)
  t208 = extract<63:56>(v2903)
  t209 = extract<55:48>(v2903)
  t210 = extract<47:40>(v2903)
  t211 = extract<39:32>(v2903)
  t212 = extract<31:24>(v2903)
  t213 = extract<23:16>(v2903)
  t214 = extract<15:8>(v2903)
  t215 = extract<63:56>(v3360)
  t216 = extract<55:48>(v3360)
  t217 = extract<47:40>(v3360)
  t218 = extract<39:32>(v3360)
  t219 = extract<31:24>(v3360)
  t220 = extract<23:16>(v3360)
  t221 = extract<15:8>(v3360)
  t222 = extract<63:56>(v3375)
  t223 = extract<55:48>(v3375)
  t224 = extract<47:40>(v3375)
  t225 = extract<39:32>(v3375)
  t226 = extract<31:24>(v3375)
  t227 = extract<23:16>(v3375)
  t228 = extract<15:8>(v3375)
  t229 = extract<63:56>(v3383)
  t230 = extract<55:48>(v3383)
  t231 = extract<47:40>(v3383)
  t232 = extract<39:32>(v3383)
  t233 = extract<31:24>(v3383)
  t234 = extract<23:16>(v3383)
  t235 = extract<15:8>(v3383)
  t236 = extract<63:56>(v6078)
  t237 = extract<55:48>(v6078)
  t238 = extract<47:40>(v6078)
  t239 = extract<39:32>(v6078)
  t240 = extract<31:24>(v6078)
  t241 = extract<23:16>(v6078)
  t242 = extract<15:8>(v6078)
  t243 = extract<63:56>(v6471)
  t244 = extract<55:48>(v6471)
  t245 = extract<47:40>(v6471)
  t246 = extract<39:32>(v6471)
  t247 = extract<31:24>(v6471)
  t248 = extract<23:16>(v6471)
  t249 = extract<15:8>(v6471)
  t250 = extract<63:56>(v6610)
  t251 = extract<55:48>(v6610)
  t252 = extract<47:40>(v6610)
  t253 = extract<39:32>(v6610)
  t254 = extract<31:24>(v6610)
  t255 = extract<23:16>(v6610)
  t256 = extract<15:8>(v6610)
  t257 = extract<63:56>(v6740)
  t258 = extract<55:48>(v6740)
  t259 = extract<47:40>(v6740)
  t260 = extract<39:32>(v6740)
  t261 = extract<31:24>(v6740)
  t262 = extract<23:16>(v6740)
  t263 = extract<15:8>(v6740)
  t264 = extract<63:56>(v7147)
  t265 = extract<55:48>(v7147)
  t266 = extract<47:40>(v7147)
  t267 = extract<39:32>(v7147)
  t268 = extract<31:24>(v7147)
  t269 = extract<23:16>(v7147)
  t270 = extract<15:8>(v7147)
  t271 = extract<63:56>(v7329)
  t272 = extract<55:48>(v7329)
  t273 = extract<47:40>(v7329)
  t274 = extract<39:32>(v7329)
  t275 = extract<31:24>(v7329)
  t276 = extract<23:16>(v7329)
  t277 = extract<15:8>(v7329)
  t278 = extract<63:56>(v7671)
  t279 = extract<55:48>(v7671)
  t280 = extract<47:40>(v7671)
  t281 = extract<39:32>(v7671)
  t282 = extract<31:24>(v7671)
  t283 = extract<23:16>(v7671)
  t284 = extract<15:8>(v7671)
  t285 = extract<63:56>(v7629)
  t286 = extract<55:48>(v7629)
  t287 = extract<47:40>(v7629)
  t288 = extract<39:32>(v7629)
  t289 = extract<31:24>(v7629)
  t290 = extract<23:16>(v7629)
  t291 = extract<15:8>(v7629)
  t292 = extract<63:56>(v7663)
  t293 = extract<55:48>(v7663)
  t294 = extract<47:40>(v7663)
  t295 = extract<39:32>(v7663)
  t296 = extract<31:24>(v7663)
  t297 = extract<23:16>(v7663)
  t298 = extract<15:8>(v7663)
  t299 = (v7657 & v7806)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18146d512: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809765fc: mov rbp, rsp
    rbp = v2770;

    // 0x180976606: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180976611: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18097661a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180976623: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180976628: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180976631: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18097663d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180976645: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180976654: mov rax, r14
    rax = v2863;

    // 0x180976657: sub rax, rdx
    rax = t1;

    // 0x18097666d: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x18097667d: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18097668c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180976698: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1809766b6: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1809766c5: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1809766d1: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1809766e0: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1809766f4: mov rdi, rdx
    rdi = v3004;

    // 0x180976705: mov r8, rdi
    r8 = v3041;

    // 0x18097670c: or rax, r8
    rax = v3008;

    // 0x180976737: or rdx, r8
    rdx = v3105;

    // 0x180976757: mov rax, r14
    rax = v2863;

    // 0x180976765: mov rax, r14
    rax = v2863;

    // 0x18097676c: sub rax, r9
    rax = t2;

    // 0x1809767af: mov rdi, r14
    rdi = v2863;

    // 0x1809767c6: add rdx, rax
    rdx = v3264;

    // 0x180976807: lea r9, [r8 + r11]
    r9 = t3;

    // 0x18097681c: add r8, r9
    r8 = t4;

    // 0x18097681f: mov r9, r8
    r9 = v3375;

    // 0x180976845: add rax, rdi
    rax = v3306;

    // 0x180976898: mov r9, r15
    r9 = v2861;

    // 0x18097689e: sub rdx, rdi
    rdx = v3512;

    // 0x1809768b8: add rax, rdi
    rax = v3538;

    // 0x1809768bf: mov r15, r11
    r15 = v3486;

    // 0x1809768c6: add rax, r8
    rax = v3557;

    // 0x1809768d6: mov rdi, r13
    rdi = v2989;

    // 0x1809768fa: add rdi, r8
    rdi = v3621;

    // 0x18097690b: mov rdx, r14
    rdx = v2863;

    // 0x18097690e: sub rdx, rcx
    rdx = t5;

    // 0x180976911: mov rdi, rsi
    rdi = v2905;

    // 0x180976925: mov r13, r9
    r13 = v3510;

    // 0x180976928: sub rdx, rbx
    rdx = t6;

    // 0x180976935: add r8, rdx
    r8 = t7;

    // 0x180976938: mov rax, qword ptr [rdi + rcx]
    rax = v3225;

    // 0x18097693c: add rbx, rcx
    rbx = t8;

    // 0x180976943: add rbx, r8
    rbx = v3701;

    // 0x180976953: mov rdx, r10
    rdx = v2831;

    // 0x180976973: mov r8, rax
    r8 = v3699;

    // 0x18097697d: mov rcx, r8
    rcx = v3769;

    // 0x180976984: mov rdi, r8
    rdi = v3769;

    // 0x18097699b: mov r10, rax
    r10 = v3699;

    // 0x18097699e: mov r9, rax
    r9 = v3699;

    // 0x1809769a8: mov rcx, r10
    rcx = v3818;

    // 0x1809769af: mov rax, r10
    rax = v3818;

    // 0x1809769ce: mov r8, r9
    r8 = v3809;

    // 0x1809769d8: mov rcx, r8
    rcx = v3873;

    // 0x1809769df: mov r11, r8
    r11 = v3873;

    // 0x180976a0a: mov r8, r9
    r8 = v3809;

    // 0x180976a18: mov rcx, r8
    rcx = v3951;

    // 0x180976a1f: mov r11, r8
    r11 = v3951;

    // 0x180976a6f: mov r11, r9
    r11 = v3809;

    // 0x180976a79: mov rcx, r11
    rcx = v4066;

    // 0x180976a80: mov r15, r11
    r15 = v4066;

    // 0x180976abc: mov rax, qword ptr [rbp - 0x88]
    rax = v2989;

    // 0x180976ac3: mov r8, rax
    r8 = v4147;

    // 0x180976ac6: xor r8, rdi
    r8 = v4145;

    // 0x180976acd: mov rcx, r8
    rcx = v4158;

    // 0x180976ad4: mov r10, r8
    r10 = v4158;

    // 0x180976ae8: mov r15, rax
    r15 = v4147;

    // 0x180976aeb: xor r15, r11
    r15 = v4187;

    // 0x180976af2: mov rcx, r15
    rcx = v4198;

    // 0x180976afd: mov r12, r15
    r12 = v4198;

    // 0x180976b2f: mov r11, rax
    r11 = v4147;

    // 0x180976b32: xor r11, r8
    r11 = v4276;

    // 0x180976b39: mov rcx, r11
    rcx = v4287;

    // 0x180976b40: mov r15, r11
    r15 = v4287;

    // 0x180976b79: sub r8, rdx
    r8 = v4367;

    // 0x180976b91: mov r15, rax
    r15 = v4147;

    // 0x180976b94: xor r15, r11
    r15 = v4390;

    // 0x180976b9b: mov rcx, r15
    rcx = v4401;

    // 0x180976ba2: mov r12, r15
    r12 = v4401;

    // 0x180976bcc: mov r15, rdi
    r15 = v4472;

    // 0x180976bd9: mov r11, rax
    r11 = v4147;

    // 0x180976bdc: xor r11, rdi
    r11 = v4476;

    // 0x180976be3: mov rcx, r11
    rcx = v4487;

    // 0x180976bea: mov r12, r11
    r12 = v4487;

    // 0x180976c10: add r8, rdx
    r8 = v4343;

    // 0x180976c13: mov rcx, r12
    rcx = v4547;

    // 0x180976c16: sub rcx, r8
    rcx = v4573;

    // 0x180976c2a: add r9, r8
    r9 = v4565;

    // 0x180976c37: mov rsi, rax
    rsi = v4147;

    // 0x180976c3a: xor rsi, rdx
    rsi = v4605;

    // 0x180976c41: mov rcx, rsi
    rcx = v4616;

    // 0x180976c48: mov r10, rsi
    r10 = v4616;

    // 0x180976c5c: mov r11, rax
    r11 = v4147;

    // 0x180976c5f: xor r11, r8
    r11 = v4645;

    // 0x180976c66: mov rcx, r11
    rcx = v4656;

    // 0x180976c6d: mov r15, r11
    r15 = v4656;

    // 0x180976c9f: mov r8, rax
    r8 = v4147;

    // 0x180976ca2: xor r8, rsi
    r8 = v4723;

    // 0x180976ca9: mov rcx, r8
    rcx = v4734;

    // 0x180976cb0: mov r11, r8
    r11 = v4734;

    // 0x180976cb7: shr r11, cl
    r11 = v4749;

    // 0x180976cd1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3417;

    // 0x180976ce4: sub r8, r9
    r8 = v4801;

    // 0x180976d06: mov r11, rax
    r11 = v4147;

    // 0x180976d09: mov r12, rax
    r12 = v4147;

    // 0x180976d0c: xor r11, rsi
    r11 = v4837;

    // 0x180976d13: mov rcx, r11
    rcx = v4850;

    // 0x180976d1a: mov r15, r11
    r15 = v4850;

    // 0x180976d21: shr r15, cl
    r15 = v4865;

    // 0x180976d63: mov r11, rax
    r11 = v4940;

    // 0x180976d70: mov rsi, r12
    rsi = v4841;

    // 0x180976d73: xor rsi, rax
    rsi = v4944;

    // 0x180976d7a: mov rcx, rsi
    rcx = v4955;

    // 0x180976d81: mov rbx, rsi
    rbx = v4955;

    // 0x180976da6: mov rdx, rbx
    rdx = v5015;

    // 0x180976da9: sub rdx, r9
    rdx = v5033;

    // 0x180976dac: sub rdx, r8
    rdx = v5035;

    // 0x180976db9: mov rbx, r14
    rbx = v4938;

    // 0x180976dbc: xor rbx, r10
    rbx = v5051;

    // 0x180976dc3: mov rcx, rbx
    rcx = v5062;

    // 0x180976dca: mov rax, rbx
    rax = v5062;

    // 0x180976df2: mov r10, r14
    r10 = v4938;

    // 0x180976df5: xor r10, rdx
    r10 = v5112;

    // 0x180976dfc: mov rcx, r10
    rcx = v5123;

    // 0x180976e03: mov r15, r10
    r15 = v5123;

    // 0x180976e2e: mov r10, r14
    r10 = v4938;

    // 0x180976e31: xor r10, rdx
    r10 = v5179;

    // 0x180976e38: mov rcx, r10
    rcx = v5190;

    // 0x180976e3f: mov r15, r10
    r15 = v5190;

    // 0x180976e67: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3486;

    // 0x180976e72: add r10, r9
    r10 = v4597;

    // 0x180976e7f: sub rdx, r10
    rdx = v5271;

    // 0x180976e9e: mov r11, r14
    r11 = v4938;

    // 0x180976ea1: xor r11, r15
    r11 = v5307;

    // 0x180976ea8: mov rcx, r11
    rcx = v5318;

    // 0x180976eaf: mov r12, r11
    r12 = v5318;

    // 0x180976eed: mov rbx, r14
    rbx = v4938;

    // 0x180976ef0: xor rbx, r11
    rbx = v5395;

    // 0x180976ef7: mov rcx, rbx
    rcx = v5406;

    // 0x180976efe: mov r15, rbx
    r15 = v5406;

    // 0x180976f19: mov rax, r15
    rax = v5446;

    // 0x180976f1c: sub rax, r9
    rax = v5464;

    // 0x180976f1f: sub rax, r8
    rax = v5466;

    // 0x180976f22: sub rax, rdi
    rax = v5474;

    // 0x180976f25: sub rax, rdx
    rax = v5482;

    // 0x180976f35: add r10, qword ptr [rbp - 0x98]
    r10 = v2792;

    // 0x180976f3c: add r10, rdx
    r10 = v5508;

    // 0x180976f50: add rax, rcx
    rax = v5526;

    // 0x180976f53: mov r11, rax
    r11 = v5538;

    // 0x180976f5d: mov rax, qword ptr [rbp - 0x90]
    rax = v2950;

    // 0x180976f64: mov rcx, rax
    rcx = v5559;

    // 0x180976f67: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4923;

    // 0x180976f6e: sub rcx, rdx
    rcx = v5561;

    // 0x180976f76: add rcx, rdx
    rcx = v5563;

    // 0x180976f87: sub rdx, rcx
    rdx = v5587;

    // 0x180976f99: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2963;

    // 0x180976fa0: imul rax, rsi
    rax = t9;

    // 0x180976fa4: sub rsi, rcx
    rsi = v5605;

    // 0x180976fa7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2818;

    // 0x180976fab: sub rdi, rcx
    rdi = v5619;

    // 0x180976fae: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2911;

    // 0x180976fb5: sub r8, rcx
    r8 = v5629;

    // 0x180976fb8: add rcx, rdx
    rcx = v5599;

    // 0x180976fbb: sub rsi, rdx
    rsi = v5611;

    // 0x180976fbe: sub rdi, rdx
    rdi = v5621;

    // 0x180976fc1: sub r8, rdx
    r8 = v5631;

    // 0x180976fc4: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4811;

    // 0x180976fcf: add rcx, rsi
    rcx = v5673;

    // 0x180976fd2: sub rdi, rsi
    rdi = v5655;

    // 0x180976fd5: sub r8, rsi
    r8 = v5663;

    // 0x180976fd8: mov rdx, rdi
    rdx = v5685;

    // 0x180976fdb: mov r9, qword ptr [rbp - 0x10]
    r9 = v4986;

    // 0x180976fe3: add rcx, rdx
    rcx = v5705;

    // 0x180976fe6: sub r8, rdx
    r8 = v5693;

    // 0x180976fe9: sub rdi, rdx
    rdi = v5685;

    // 0x180976fec: mov r10, qword ptr [rbp - 0x58]
    r10 = v5281;

    // 0x180976ff4: add rcx, r8
    rcx = v5735;

    // 0x180976ff7: sub rdi, r8
    rdi = v5725;

    // 0x180977002: add rdi, rcx
    rdi = v5739;

    // 0x180977005: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x180977027: mov r8, qword ptr [rbp - 0x30]
    r8 = v2924;

    // 0x180977035: mov rcx, rdx
    rcx = v5823;

    // 0x180977038: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2976;

    // 0x18097703c: sub rcx, rdi
    rcx = t10;

    // 0x18097703f: mov r11, qword ptr [rbp - 0x20]
    r11 = v4349;

    // 0x180977047: add rdi, rcx
    rdi = v5844;

    // 0x180977058: sub rdx, rdi
    rdx = t11;

    // 0x180977065: add rsi, rdx
    rsi = t12;

    // 0x18097706d: mov rdx, r8
    rdx = v5813;

    // 0x180977070: sub rdx, rdi
    rdx = t13;

    // 0x180977073: mov r8, qword ptr [rbp - 8]
    r8 = v2833;

    // 0x180977077: sub r8, rdi
    r8 = t14;

    // 0x18097707a: add rdi, rsi
    rdi = v5860;

    // 0x18097708e: add rdx, rbx
    rdx = t15;

    // 0x180977091: sub rdx, rsi
    rdx = v5944;

    // 0x180977094: sub r8, rsi
    r8 = v5908;

    // 0x180977097: add rsi, rcx
    rsi = v5856;

    // 0x1809770a4: add rdx, rcx
    rdx = t16;

    // 0x1809770ab: mov rbx, r15
    rbx = v5671;

    // 0x1809770ae: add rdi, rdx
    rdi = v5916;

    // 0x1809770b1: sub r8, rdx
    r8 = v5960;

    // 0x1809770b4: add rsi, rdx
    rsi = v5986;

    // 0x1809770b7: mov rcx, r8
    rcx = v6000;

    // 0x1809770be: add rdi, rcx
    rdi = v5992;

    // 0x1809770c1: add rsi, rcx
    rsi = v6018;

    // 0x1809770c4: sub r8, rcx
    r8 = v6000;

    // 0x1809770ce: add rdi, rsi
    rdi = v6022;

    // 0x1809770d1: sub r8, rsi
    r8 = v6038;

    // 0x1809770d8: add r8, rdi
    r8 = v6058;

    // 0x1809770db: mov r15, qword ptr [rbp - 0x68]
    r15 = v2673;

    // 0x1809770e3: sub rax, qword ptr [rbp - 0xd8]
    rax = t17;

    // 0x1809770f4: add rcx, rax
    rcx = t18;

    // 0x180977109: mov r12, qword ptr [rbp - 0x30]
    r12 = v2924;

    // 0x18097710d: mov rdx, r12
    rdx = v6130;

    // 0x180977110: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3360;

    // 0x180977117: sub rdx, r10
    rdx = t19;

    // 0x18097711a: add rdx, rax
    rdx = t20;

    // 0x18097711d: sub rdx, rcx
    rdx = v6144;

    // 0x18097712a: add r8, rdx
    r8 = t21;

    // 0x18097713f: sub rdx, r10
    rdx = t22;

    // 0x180977142: sub rdx, rcx
    rdx = v6180;

    // 0x180977145: sub rdx, r8
    rdx = v6188;

    // 0x180977152: add r9, rdx
    r9 = t23;

    // 0x180977162: mov r13, qword ptr [rbp - 0x60]
    r13 = v4518;

    // 0x18097716d: mov rsi, rdi
    rsi = v6229;

    // 0x180977170: sub rsi, r10
    rsi = t24;

    // 0x180977173: sub rsi, rcx
    rsi = v6239;

    // 0x180977176: sub rsi, r8
    rsi = v6247;

    // 0x180977179: sub rsi, r9
    rsi = v6255;

    // 0x180977186: add rdx, rsi
    rdx = t25;

    // 0x180977189: mov r11, qword ptr [rbp - 0x40]
    r11 = v2846;

    // 0x18097718d: sub r11, r10
    r11 = t26;

    // 0x180977190: sub r14, r10
    r14 = t27;

    // 0x180977197: sub r11, rcx
    r11 = v6283;

    // 0x18097719a: sub r11, r8
    r11 = v6303;

    // 0x18097719d: sub r11, r9
    r11 = v6311;

    // 0x1809771a0: sub r11, rdx
    r11 = v6319;

    // 0x1809771ad: add r11, r10
    r11 = t28;

    // 0x1809771b0: mov rsi, r11
    rsi = v6337;

    // 0x1809771b8: sub r14, rcx
    r14 = v6291;

    // 0x1809771bb: sub r14, r8
    r14 = v6351;

    // 0x1809771be: sub r14, r9
    r14 = v6359;

    // 0x1809771c1: sub r14, rdx
    r14 = v6367;

    // 0x1809771c4: sub r14, rsi
    r14 = v6375;

    // 0x1809771c7: add r14, r10
    r14 = t29;

    // 0x1809771ca: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3375;

    // 0x1809771d1: add rcx, r8
    rcx = v6399;

    // 0x1809771d4: add rcx, r9
    rcx = v6407;

    // 0x1809771d7: add rcx, rdx
    rcx = v6415;

    // 0x1809771da: sub r11, rsi
    r11 = v6337;

    // 0x1809771dd: add rcx, rsi
    rcx = v6423;

    // 0x1809771e5: sub r11, r14
    r11 = v6431;

    // 0x1809771e8: add rcx, r14
    rcx = v6439;

    // 0x1809771f0: add rcx, r11
    rcx = v6459;

    // 0x1809771fd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2903;

    // 0x180977201: sub rax, rdx
    rax = t30;

    // 0x18097720e: add rcx, rax
    rcx = t31;

    // 0x180977211: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4349;

    // 0x180977219: add rdx, rcx
    rdx = v6498;

    // 0x18097722a: mov r11, r12
    r11 = v6130;

    // 0x18097722d: sub rax, rdx
    rax = t32;

    // 0x18097723a: add r10, rax
    r10 = t33;

    // 0x180977241: sub rdi, rdx
    rdi = t34;

    // 0x180977244: sub rdi, r10
    rdi = v6562;

    // 0x180977251: add rax, rdi
    rax = t35;

    // 0x180977254: add rdx, r10
    rdx = v6524;

    // 0x180977257: add r10, rcx
    r10 = v6520;

    // 0x18097725a: mov rdi, rbx
    rdi = v5990;

    // 0x180977261: add rdx, rax
    rdx = v6588;

    // 0x180977268: add r10, rax
    r10 = v6606;

    // 0x180977275: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x180977279: imul rbx, rdx
    rbx = t36;

    // 0x18097727d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3809;

    // 0x180977281: sub rdx, rcx
    rdx = t37;

    // 0x180977284: mov rax, rdx
    rax = v6647;

    // 0x180977287: mov r14, rdx
    r14 = v6647;

    // 0x18097728a: mov rdx, rsi
    rdx = v6518;

    // 0x180977291: add rcx, rax
    rcx = v6645;

    // 0x180977294: sub rbx, rcx
    rbx = t38;

    // 0x180977297: mov r12, rcx
    r12 = v6665;

    // 0x1809772a2: mov r8, r13
    r8 = v6223;

    // 0x1809772a5: add rax, rbx
    rax = v6694;

    // 0x1809772a8: sub r14, rax
    r14 = v6657;

    // 0x1809772ab: mov r9, r14
    r9 = v6708;

    // 0x1809772ae: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2859;

    // 0x1809772b2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5823;

    // 0x1809772b6: sub rsi, rcx
    rsi = t39;

    // 0x1809772cb: lea r14, [rsi + rcx]
    r14 = v6718;

    // 0x1809772d7: sub rax, r14
    rax = t40;

    // 0x1809772e4: add r14, rax
    r14 = t41;

    // 0x1809772e7: mov rax, r11
    rax = v6538;

    // 0x1809772ea: sub rax, rcx
    rax = t42;

    // 0x1809772ed: add rax, qword ptr [rbp - 8]
    rax = t43;

    // 0x1809772f5: sub rax, rsi
    rax = v6792;

    // 0x1809772f8: sub rax, r14
    rax = v6804;

    // 0x180977305: add rax, rcx
    rax = t44;

    // 0x180977308: mov rcx, rdi
    rcx = v6604;

    // 0x18097730f: mov r11, r9
    r11 = v6832;

    // 0x180977337: add rsi, rdi
    rsi = v6870;

    // 0x18097733a: mov rax, rdx
    rax = v6659;

    // 0x180977345: sub rdi, rsi
    rdi = v6866;

    // 0x180977352: add rdx, rdi
    rdx = v6905;

    // 0x18097735d: sub rdi, rdx
    rdi = v6897;

    // 0x18097736a: add rdx, rdi
    rdx = v6938;

    // 0x180977371: mov r13, rdx
    r13 = v6948;

    // 0x180977378: mov rdx, rcx
    rdx = v6830;

    // 0x18097737b: or rdx, rax
    rdx = v6880;

    // 0x18097737e: mov rax, qword ptr [rbp - 0xf8]
    rax = v4011;

    // 0x180977385: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4547;

    // 0x18097739c: or rdx, r8
    rdx = v6698;

    // 0x1809773a3: add rsi, rax
    rsi = v6974;

    // 0x1809773a6: mov rax, qword ptr [rbp - 0xc0]
    rax = v5015;

    // 0x1809773bd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2937;

    // 0x1809773c4: sub rcx, r12
    rcx = t45;

    // 0x1809773c7: sub rcx, rbx
    rcx = v7037;

    // 0x1809773ca: mov r9, rbx
    r9 = v6694;

    // 0x1809773cd: sub rcx, r11
    rcx = v7045;

    // 0x1809773d0: mov r8, rcx
    r8 = v7055;

    // 0x1809773d3: mov rax, qword ptr [rbp - 0x10]
    rax = v4986;

    // 0x1809773df: sub rdi, r13
    rdi = v6930;

    // 0x1809773ec: add r11, rdi
    r11 = v7083;

    // 0x1809773f7: mov r11, rax
    r11 = v7065;

    // 0x1809773fa: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5281;

    // 0x1809773fe: or r11, rbx
    r11 = v7110;

    // 0x180977401: or rdx, r11
    rdx = v7112;

    // 0x180977404: mov r13, qword ptr [rbp - 0x28]
    r13 = v5388;

    // 0x180977408: or r11, r13
    r11 = v7126;

    // 0x180977412: add r10, qword ptr [rbp - 0x80]
    r10 = v6610;

    // 0x180977416: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x180977422: mov rax, qword ptr [rbp - 0x90]
    rax = v2950;

    // 0x180977429: mov r10, qword ptr [rbp - 0x78]
    r10 = v6665;

    // 0x180977430: add r10, r9
    r10 = v7170;

    // 0x180977433: sub rax, r9
    rax = v7172;

    // 0x180977436: mov r9, qword ptr [rbp - 0x38]
    r9 = v6832;

    // 0x18097743a: add r10, r9
    r10 = v7180;

    // 0x18097743d: sub rax, r9
    rax = v7188;

    // 0x180977440: add r10, r8
    r10 = v7198;

    // 0x180977443: sub rax, r8
    rax = v7206;

    // 0x180977446: sub rcx, r8
    rcx = v7055;

    // 0x18097744d: add r10, rax
    r10 = v7214;

    // 0x180977450: sub rcx, rax
    rcx = v7230;

    // 0x180977457: add rcx, r10
    rcx = v7242;

    // 0x180977462: mov rax, qword ptr [rbp - 0x48]
    rax = v6740;

    // 0x180977466: add rax, r14
    rax = v7281;

    // 0x180977469: add r14, qword ptr [rbp - 0x18]
    r14 = v6730;

    // 0x18097746d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6849;

    // 0x180977471: add rax, rcx
    rax = v7283;

    // 0x180977474: add r14, rcx
    r14 = v7299;

    // 0x18097747e: add r14, rax
    r14 = v7301;

    // 0x180977489: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2989;

    // 0x1809774a4: or rdx, r13
    rdx = v7126;

    // 0x1809774ab: add rdx, qword ptr [rbp - 0x110]
    rdx = v3225;

    // 0x1809774ba: mov rax, qword ptr [rbp - 0xb8]
    rax = v5446;

    // 0x1809774c4: sub rax, r15
    rax = v7400;

    // 0x1809774c7: mov rcx, rax
    rcx = v7408;

    // 0x1809774de: add rsi, r15
    rsi = v7428;

    // 0x1809774f2: add rcx, rax
    rcx = v7446;

    // 0x18097750c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7093;

    // 0x180977510: sub rdi, rsi
    rdi = v7075;

    // 0x18097751d: add rcx, rdi
    rcx = v7493;

    // 0x180977524: sub rdi, rcx
    rdi = v7485;

    // 0x180977531: add rdx, rdi
    rdx = v7515;

    // 0x180977538: add rax, qword ptr [rbp - 0x100]
    rax = v2831;

    // 0x18097753f: add rax, qword ptr [rbp - 0x50]
    rax = v7529;

    // 0x180977543: add rax, qword ptr [rbp - 0x40]
    rax = v7537;

    // 0x180977547: add rax, qword ptr [rbp - 8]
    rax = v7545;

    // 0x18097754b: add rax, rsi
    rax = v7553;

    // 0x18097754e: add rax, rcx
    rax = v7561;

    // 0x180977551: add rax, rdx
    rax = v7569;

    // 0x18097756f: pop rbp
    rbp = v2057;

    // 0x1803e7976: mov rsp, r12
    rsp = v7155;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5770;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6078;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6471;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7147;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7262;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7329;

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
    rax = v7379;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7645;

    // 0x18014a178: mov rax, rcx
    rax = v7643;

    // 0x18014a185: mov rsi, rcx
    rsi = v7643;

    // 0x18014a188: imul rsi, r11
    rsi = t46;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7751;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t47;

    // 0x18014a193: mov rcx, rsi
    rcx = v7751;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t48;

    // 0x18014a19a: shr rdx, cl
    rdx = t49;

    // 0x18014a19d: xor rdx, rsi
    rdx = t50;

    // 0x18014a1a0: imul rdx, r11
    rdx = t51;

    // 0x18014a1a4: xor rdx, rax
    rdx = t52;

    // 0x18014a1b1: imul rax, rdx
    rax = t53;

    // 0x18014a1bf: xor rcx, rax
    rcx = t54;

    // 0x18014a1d1: imul rdx, rax
    rdx = t55;

    // 0x18014a1df: xor rsi, rdx
    rsi = t56;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7806;

    // 0x18014a1ea: mov rax, r11
    rax = v7836;

    // 0x18014a1ed: mul r10
    rax = t57;
    rdx = t58;

    // 0x18014a1f0: div r8
    rax = t59;
    rdx = t60;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t61;
    *(uint8_t*)0x7fff001fee4e = t62;
    *(uint8_t*)0x7fff001fee4d = t63;
    *(uint8_t*)0x7fff001fee4c = t64;
    *(uint8_t*)0x7fff001fee4b = t65;
    *(uint8_t*)0x7fff001fee4a = t66;
    *(uint8_t*)0x7fff001fee49 = t67;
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
    *(uint8_t*)0x7fff001fee7f = t68;
    *(uint8_t*)0x7fff001fee7e = t69;
    *(uint8_t*)0x7fff001fee7d = t70;
    *(uint8_t*)0x7fff001fee7c = t71;
    *(uint8_t*)0x7fff001fee7b = t72;
    *(uint8_t*)0x7fff001fee7a = t73;
    *(uint8_t*)0x7fff001fee79 = t74;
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
    *(uint8_t*)0x7fff001fee27 = t75;
    *(uint8_t*)0x7fff001fee26 = t76;
    *(uint8_t*)0x7fff001fee25 = t77;
    *(uint8_t*)0x7fff001fee24 = t78;
    *(uint8_t*)0x7fff001fee23 = t79;
    *(uint8_t*)0x7fff001fee22 = t80;
    *(uint8_t*)0x7fff001fee21 = t81;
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
    *(uint8_t*)0x7fff001feebf = t82;
    *(uint8_t*)0x7fff001feebe = t83;
    *(uint8_t*)0x7fff001feebd = t84;
    *(uint8_t*)0x7fff001feebc = t85;
    *(uint8_t*)0x7fff001feebb = t86;
    *(uint8_t*)0x7fff001feeba = t87;
    *(uint8_t*)0x7fff001feeb9 = t88;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t89;
    *(uint8_t*)0x7fff001feec6 = t90;
    *(uint8_t*)0x7fff001feec5 = t91;
    *(uint8_t*)0x7fff001feec4 = t92;
    *(uint8_t*)0x7fff001feec3 = t93;
    *(uint8_t*)0x7fff001feec2 = t94;
    *(uint8_t*)0x7fff001feec1 = t95;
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
    *(uint8_t*)0x7fff001feee7 = t96;
    *(uint8_t*)0x7fff001feee6 = t97;
    *(uint8_t*)0x7fff001feee5 = t98;
    *(uint8_t*)0x7fff001feee4 = t99;
    *(uint8_t*)0x7fff001feee3 = t100;
    *(uint8_t*)0x7fff001feee2 = t101;
    *(uint8_t*)0x7fff001feee1 = t102;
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
    *(uint8_t*)0x7fff001feeff = t103;
    *(uint8_t*)0x7fff001feefe = t104;
    *(uint8_t*)0x7fff001feefd = t105;
    *(uint8_t*)0x7fff001feefc = t106;
    *(uint8_t*)0x7fff001feefb = t107;
    *(uint8_t*)0x7fff001feefa = t108;
    *(uint8_t*)0x7fff001feef9 = t109;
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
    *(uint8_t*)0x7fff001fef0f = t110;
    *(uint8_t*)0x7fff001fef0e = t111;
    *(uint8_t*)0x7fff001fef0d = t112;
    *(uint8_t*)0x7fff001fef0c = t113;
    *(uint8_t*)0x7fff001fef0b = t114;
    *(uint8_t*)0x7fff001fef0a = t115;
    *(uint8_t*)0x7fff001fef09 = t116;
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
    *(uint8_t*)0x7fff001fef37 = t117;
    *(uint8_t*)0x7fff001fef36 = t118;
    *(uint8_t*)0x7fff001fef35 = t119;
    *(uint8_t*)0x7fff001fef34 = t120;
    *(uint8_t*)0x7fff001fef33 = t121;
    *(uint8_t*)0x7fff001fef32 = t122;
    *(uint8_t*)0x7fff001fef31 = t123;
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
    *(uint8_t*)0x7fff001fef67 = t124;
    *(uint8_t*)0x7fff001fef66 = t125;
    *(uint8_t*)0x7fff001fef65 = t126;
    *(uint8_t*)0x7fff001fef64 = t127;
    *(uint8_t*)0x7fff001fef63 = t128;
    *(uint8_t*)0x7fff001fef62 = t129;
    *(uint8_t*)0x7fff001fef61 = t130;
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
    *(uint8_t*)0x7fff001fef7f = t131;
    *(uint8_t*)0x7fff001fef7e = t132;
    *(uint8_t*)0x7fff001fef7d = t133;
    *(uint8_t*)0x7fff001fef7c = t134;
    *(uint8_t*)0x7fff001fef7b = t135;
    *(uint8_t*)0x7fff001fef7a = t136;
    *(uint8_t*)0x7fff001fef79 = t137;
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
    *(uint8_t*)0x7fff001fefbf = t138;
    *(uint8_t*)0x7fff001fefbe = t139;
    *(uint8_t*)0x7fff001fefbd = t140;
    *(uint8_t*)0x7fff001fefbc = t141;
    *(uint8_t*)0x7fff001fefbb = t142;
    *(uint8_t*)0x7fff001fefba = t143;
    *(uint8_t*)0x7fff001fefb9 = t144;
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

    // 0x1803fd60a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18146d523: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18146d534: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809765fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t138;
    *(uint8_t*)0x7fff001fee36 = t139;
    *(uint8_t*)0x7fff001fee35 = t140;
    *(uint8_t*)0x7fff001fee34 = t141;
    *(uint8_t*)0x7fff001fee33 = t142;
    *(uint8_t*)0x7fff001fee32 = t143;
    *(uint8_t*)0x7fff001fee31 = t144;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18097660a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xb7;
    *(uint8_t*)0x7fff001fed9e = 0x79;
    *(uint8_t*)0x7fff001fed9d = 0xf3;
    *(uint8_t*)0x7fff001fed9c = 0x7b;
    *(uint8_t*)0x7fff001fed9b = 0x2b;
    *(uint8_t*)0x7fff001fed9a = 0xaa;
    *(uint8_t*)0x7fff001fed99 = 0xdc;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x180976616: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t145;
    *(uint8_t*)0x7fff001fedee = t146;
    *(uint8_t*)0x7fff001feded = t147;
    *(uint8_t*)0x7fff001fedec = t148;
    *(uint8_t*)0x7fff001fedeb = t149;
    *(uint8_t*)0x7fff001fedea = t150;
    *(uint8_t*)0x7fff001fede9 = t151;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x18097661f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t152;
    *(uint8_t*)0x7fff001fee1e = t153;
    *(uint8_t*)0x7fff001fee1d = t154;
    *(uint8_t*)0x7fff001fee1c = t155;
    *(uint8_t*)0x7fff001fee1b = t156;
    *(uint8_t*)0x7fff001fee1a = t157;
    *(uint8_t*)0x7fff001fee19 = t158;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x18097662d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t159;
    *(uint8_t*)0x7fff001fee2e = t160;
    *(uint8_t*)0x7fff001fee2d = t161;
    *(uint8_t*)0x7fff001fee2c = t162;
    *(uint8_t*)0x7fff001fee2b = t163;
    *(uint8_t*)0x7fff001fee2a = t164;
    *(uint8_t*)0x7fff001fee29 = t165;
    *(uint64_t*)0x7fff001fee28 = v2833;

    // 0x180976639: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t166;
    *(uint8_t*)0x7fff001fedf6 = t167;
    *(uint8_t*)0x7fff001fedf5 = t168;
    *(uint8_t*)0x7fff001fedf4 = t169;
    *(uint8_t*)0x7fff001fedf3 = t170;
    *(uint8_t*)0x7fff001fedf2 = t171;
    *(uint8_t*)0x7fff001fedf1 = t172;
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x18097665a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t173;
    *(uint8_t*)0x7fff001fede6 = t174;
    *(uint8_t*)0x7fff001fede5 = t175;
    *(uint8_t*)0x7fff001fede4 = t176;
    *(uint8_t*)0x7fff001fede3 = t177;
    *(uint8_t*)0x7fff001fede2 = t178;
    *(uint8_t*)0x7fff001fede1 = t179;
    *(uint64_t*)0x7fff001fede0 = v2859;

    // 0x18097666a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeccc4be5d01f7144;

    // 0x180976685: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t180;
    *(uint8_t*)0x7fff001fed4e = t181;
    *(uint8_t*)0x7fff001fed4d = t182;
    *(uint8_t*)0x7fff001fed4c = t183;
    *(uint8_t*)0x7fff001fed4b = t184;
    *(uint8_t*)0x7fff001fed4a = t185;
    *(uint8_t*)0x7fff001fed49 = t186;
    *(uint64_t*)0x7fff001fed48 = v2911;

    // 0x180976694: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2924;

    // 0x1809766a0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t187;
    *(uint8_t*)0x7fff001fed1e = t188;
    *(uint8_t*)0x7fff001fed1d = t189;
    *(uint8_t*)0x7fff001fed1c = t190;
    *(uint8_t*)0x7fff001fed1b = t191;
    *(uint8_t*)0x7fff001fed1a = t192;
    *(uint8_t*)0x7fff001fed19 = t193;
    *(uint64_t*)0x7fff001fed18 = v2937;

    // 0x1809766af: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v2950;

    // 0x1809766be: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t194;
    *(uint8_t*)0x7fff001fed6e = t195;
    *(uint8_t*)0x7fff001fed6d = t196;
    *(uint8_t*)0x7fff001fed6c = t197;
    *(uint8_t*)0x7fff001fed6b = t198;
    *(uint8_t*)0x7fff001fed6a = t199;
    *(uint8_t*)0x7fff001fed69 = t200;
    *(uint64_t*)0x7fff001fed68 = v2963;

    // 0x1809766cd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t201;
    *(uint8_t*)0x7fff001fedfe = t202;
    *(uint8_t*)0x7fff001fedfd = t203;
    *(uint8_t*)0x7fff001fedfc = t204;
    *(uint8_t*)0x7fff001fedfb = t205;
    *(uint8_t*)0x7fff001fedfa = t206;
    *(uint8_t*)0x7fff001fedf9 = t207;
    *(uint64_t*)0x7fff001fedf8 = v2976;

    // 0x1809766d9: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2989;

    // 0x1809766fd: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180976716: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180976761: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfd;
    *(uint64_t*)0x18 = v3145;

    // 0x180976768: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t208;
    *(uint8_t*)0x7fff001fedb6 = t209;
    *(uint8_t*)0x7fff001fedb5 = t210;
    *(uint8_t*)0x7fff001fedb4 = t211;
    *(uint8_t*)0x7fff001fedb3 = t212;
    *(uint8_t*)0x7fff001fedb2 = t213;
    *(uint8_t*)0x7fff001fedb1 = t214;
    *(uint64_t*)0x7fff001fedb0 = v2903;

    // 0x180976780: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x63;
    *(uint8_t*)0x7fff001fed2e = 0x35;
    *(uint8_t*)0x7fff001fed2d = 0x7;
    *(uint8_t*)0x7fff001fed2c = 0x55;
    *(uint8_t*)0x7fff001fed2b = 0x9c;
    *(uint8_t*)0x7fff001fed2a = 0x5e;
    *(uint8_t*)0x7fff001fed29 = 0x8a;
    *(uint64_t*)0x7fff001fed28 = v3205;

    // 0x180976794: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xee;
    *(uint8_t*)0x7fff001fed26 = 0x91;
    *(uint8_t*)0x7fff001fed25 = 0xe1;
    *(uint8_t*)0x7fff001fed24 = 0x40;
    *(uint8_t*)0x7fff001fed23 = 0x1f;
    *(uint8_t*)0x7fff001fed22 = 0x4b;
    *(uint8_t*)0x7fff001fed21 = 0xfe;
    *(uint64_t*)0x7fff001fed20 = v3225;

    // 0x18097679b: mov qword ptr [rax + r9], rdx
    *(uint8_t*)0x7 = 0xee;
    *(uint8_t*)0x6 = 0x91;
    *(uint8_t*)0x5 = 0xe1;
    *(uint8_t*)0x4 = 0x40;
    *(uint8_t*)0x3 = 0x1f;
    *(uint8_t*)0x2 = 0x4b;
    *(uint8_t*)0x1 = 0xfe;
    *(uint64_t*)0x0 = v3225;

    // 0x180976800: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x7d;
    *(uint8_t*)0x7fff001fed5e = 0x2;
    *(uint8_t*)0x7fff001fed5d = 0xe1;
    *(uint8_t*)0x7fff001fed5c = 0x60;
    *(uint8_t*)0x7fff001fed5b = 0x85;
    *(uint8_t*)0x7fff001fed5a = 0x9a;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v3342;

    // 0x18097680b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t215;
    *(uint8_t*)0x7fff001fed56 = t216;
    *(uint8_t*)0x7fff001fed55 = t217;
    *(uint8_t*)0x7fff001fed54 = t218;
    *(uint8_t*)0x7fff001fed53 = t219;
    *(uint8_t*)0x7fff001fed52 = t220;
    *(uint8_t*)0x7fff001fed51 = t221;
    *(uint64_t*)0x7fff001fed50 = v3360;

    // 0x180976822: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t222;
    *(uint8_t*)0x7fff001fed46 = t223;
    *(uint8_t*)0x7fff001fed45 = t224;
    *(uint8_t*)0x7fff001fed44 = t225;
    *(uint8_t*)0x7fff001fed43 = t226;
    *(uint8_t*)0x7fff001fed42 = t227;
    *(uint8_t*)0x7fff001fed41 = t228;
    *(uint64_t*)0x7fff001fed40 = v3375;

    // 0x18097683a: cmp r15, r8
    *(bytes<0>*)<sym> = 0x9cd6aceaa6ebf4c2;

    // 0x180976841: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3417;

    // 0x180976876: cmp r15, r8
    *(bytes<0>*)<sym> = 0x475d3c5aef68859c;

    // 0x180976887: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x18031fd3f = t229;
    *(uint8_t*)0x18031fd3e = t230;
    *(uint8_t*)0x18031fd3d = t231;
    *(uint8_t*)0x18031fd3c = t232;
    *(uint8_t*)0x18031fd3b = t233;
    *(uint8_t*)0x18031fd3a = t234;
    *(uint8_t*)0x18031fd39 = t235;
    *(uint64_t*)0x18031fd38 = v3383;

    // 0x1809768b1: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2831;

    // 0x1809768c2: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3486;

    // 0x180976907: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x18031fd47 = 0x0;
    *(uint8_t*)0x18031fd46 = 0x0;
    *(uint8_t*)0x18031fd45 = 0x0;
    *(uint8_t*)0x18031fd44 = 0x0;
    *(uint8_t*)0x18031fd43 = 0x1b;
    *(uint8_t*)0x18031fd42 = 0x5c;
    *(uint8_t*)0x18031fd41 = 0x5d;
    *(uint64_t*)0x18031fd40 = v3633;

    // 0x180976a0d: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3809;

    // 0x180976a47: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xda;
    *(uint8_t*)0x7fff001fed3e = 0x1c;
    *(uint8_t*)0x7fff001fed3d = 0x56;
    *(uint8_t*)0x7fff001fed3c = 0x3f;
    *(uint8_t*)0x7fff001fed3b = 0x8a;
    *(uint8_t*)0x7fff001fed3a = 0x52;
    *(uint8_t*)0x7fff001fed39 = 0x79;
    *(uint64_t*)0x7fff001fed38 = v4011;

    // 0x180976a9e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd0118a9950b76af4;

    // 0x180976aae: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4127;

    // 0x180976af9: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180976b6b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4349;

    // 0x180976bc5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb3fe3e7b81f8b022;

    // 0x180976bfb: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4518;

    // 0x180976c09: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x4;
    *(uint8_t*)0x7fff001fed66 = 0x9e;
    *(uint8_t*)0x7fff001fed65 = 0x55;
    *(uint8_t*)0x7fff001fed64 = 0x32;
    *(uint8_t*)0x7fff001fed63 = 0x61;
    *(uint8_t*)0x7fff001fed62 = 0x9;
    *(uint8_t*)0x7fff001fed61 = 0x18;
    *(uint64_t*)0x7fff001fed60 = v4547;

    // 0x180976ceb: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4811;

    // 0x180976d3d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb034a16938fc65d0;

    // 0x180976d4e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4923;

    // 0x180976d91: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4986;

    // 0x180976d9f: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0xee;
    *(uint8_t*)0x7fff001fed76 = 0xbc;
    *(uint8_t*)0x7fff001fed75 = 0xa4;
    *(uint8_t*)0x7fff001fed74 = 0x9c;
    *(uint8_t*)0x7fff001fed73 = 0x78;
    *(uint8_t*)0x7fff001fed72 = 0xd1;
    *(uint8_t*)0x7fff001fed71 = 0xf4;
    *(uint64_t*)0x7fff001fed70 = v5015;

    // 0x180976e86: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5281;

    // 0x180976ed0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x79177e0d2bede162;

    // 0x180976f12: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x46;
    *(uint8_t*)0x7fff001fed7e = 0xf3;
    *(uint8_t*)0x7fff001fed7d = 0x80;
    *(uint8_t*)0x7fff001fed7c = 0x6a;
    *(uint8_t*)0x7fff001fed7b = 0x8f;
    *(uint8_t*)0x7fff001fed7a = 0x39;
    *(uint8_t*)0x7fff001fed79 = 0x68;
    *(uint64_t*)0x7fff001fed78 = v5446;

    // 0x180976f56: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x16;
    *(uint8_t*)0x7fff001fed86 = 0xb9;
    *(uint8_t*)0x7fff001fed85 = 0x6a;
    *(uint8_t*)0x7fff001fed84 = 0x1f;
    *(uint8_t*)0x7fff001fed83 = 0x7;
    *(uint8_t*)0x7fff001fed82 = 0x6f;
    *(uint8_t*)0x7fff001fed81 = 0xea;
    *(uint64_t*)0x7fff001fed80 = v5538;

    // 0x180976ffa: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5388;

    // 0x180977009: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = 0x16;
    *(uint8_t*)0x7fff001fee46 = 0xb9;
    *(uint8_t*)0x7fff001fee45 = 0x6a;
    *(uint8_t*)0x7fff001fee44 = 0x1f;
    *(uint8_t*)0x7fff001fee43 = 0x7;
    *(uint8_t*)0x7fff001fee42 = 0x6f;
    *(uint8_t*)0x7fff001fee41 = 0xea;
    *(uint64_t*)0x7fff001fee40 = v5546;

    // 0x18097700c: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5770;

    // 0x180977031: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5823;

    // 0x18097708a: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v5926;

    // 0x1809770df: mov qword ptr [r15 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t236;
    *(uint8_t*)0x7fff001feebe = t237;
    *(uint8_t*)0x7fff001feebd = t238;
    *(uint8_t*)0x7fff001feebc = t239;
    *(uint8_t*)0x7fff001feebb = t240;
    *(uint8_t*)0x7fff001feeba = t241;
    *(uint8_t*)0x7fff001feeb9 = t242;
    *(uint64_t*)0x7fff001feeb8 = v6078;

    // 0x1809771f3: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t243;
    *(uint8_t*)0x7fff001feec6 = t244;
    *(uint8_t*)0x7fff001feec5 = t245;
    *(uint8_t*)0x7fff001feec4 = t246;
    *(uint8_t*)0x7fff001feec3 = t247;
    *(uint8_t*)0x7fff001feec2 = t248;
    *(uint8_t*)0x7fff001feec1 = t249;
    *(uint64_t*)0x7fff001feec0 = v6471;

    // 0x180977264: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t250;
    *(uint8_t*)0x7fff001fedb6 = t251;
    *(uint8_t*)0x7fff001fedb5 = t252;
    *(uint8_t*)0x7fff001fedb4 = t253;
    *(uint8_t*)0x7fff001fedb3 = t254;
    *(uint8_t*)0x7fff001fedb2 = t255;
    *(uint8_t*)0x7fff001fedb1 = t256;
    *(uint64_t*)0x7fff001fedb0 = v6610;

    // 0x18097729a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xee;
    *(uint8_t*)0x7fff001fedbe = 0x91;
    *(uint8_t*)0x7fff001fedbd = 0xe1;
    *(uint8_t*)0x7fff001fedbc = 0x40;
    *(uint8_t*)0x7fff001fedbb = 0x1f;
    *(uint8_t*)0x7fff001fedba = 0x4b;
    *(uint8_t*)0x7fff001fedb9 = 0xfe;
    *(uint64_t*)0x7fff001fedb8 = v6665;

    // 0x1809772cf: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t257;
    *(uint8_t*)0x7fff001fedee = t258;
    *(uint8_t*)0x7fff001feded = t259;
    *(uint8_t*)0x7fff001fedec = t260;
    *(uint8_t*)0x7fff001fedeb = t261;
    *(uint8_t*)0x7fff001fedea = t262;
    *(uint8_t*)0x7fff001fede9 = t263;
    *(uint64_t*)0x7fff001fede8 = v6740;

    // 0x1809772d3: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6730;

    // 0x180977312: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6832;

    // 0x18097731a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6849;

    // 0x180977341: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6882;

    // 0x180977359: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6915;

    // 0x180977374: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6948;

    // 0x1809773f3: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7093;

    // 0x18097741a: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t264;
    *(uint8_t*)0x7fff001feee6 = t265;
    *(uint8_t*)0x7fff001feee5 = t266;
    *(uint8_t*)0x7fff001feee4 = t267;
    *(uint8_t*)0x7fff001feee3 = t268;
    *(uint8_t*)0x7fff001feee2 = t269;
    *(uint8_t*)0x7fff001feee1 = t270;
    *(uint64_t*)0x7fff001feee0 = v7147;

    // 0x18097745a: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0xee;
    *(uint8_t*)0x7fff001fef0e = 0x91;
    *(uint8_t*)0x7fff001fef0d = 0xe1;
    *(uint8_t*)0x7fff001fef0c = 0x40;
    *(uint8_t*)0x7fff001fef0b = 0x1f;
    *(uint8_t*)0x7fff001fef0a = 0x4b;
    *(uint8_t*)0x7fff001fef09 = 0xfe;
    *(uint64_t*)0x7fff001fef08 = v7262;

    // 0x180977481: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t271;
    *(uint8_t*)0x7fff001fef36 = t272;
    *(uint8_t*)0x7fff001fef35 = t273;
    *(uint8_t*)0x7fff001fef34 = t274;
    *(uint8_t*)0x7fff001fef33 = t275;
    *(uint8_t*)0x7fff001fef32 = t276;
    *(uint8_t*)0x7fff001fef31 = t277;
    *(uint64_t*)0x7fff001fef30 = v7329;

    // 0x1809774b2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0xee;
    *(uint8_t*)0x7fff001fefb6 = 0x91;
    *(uint8_t*)0x7fff001fefb5 = 0xe1;
    *(uint8_t*)0x7fff001fefb4 = 0x40;
    *(uint8_t*)0x7fff001fefb3 = 0x1f;
    *(uint8_t*)0x7fff001fefb2 = 0x4b;
    *(uint8_t*)0x7fff001fefb1 = 0xfe;
    *(uint64_t*)0x7fff001fefb0 = v7379;

    // 0x1809774f5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x77;
    *(uint8_t*)0x7fff001fefde = 0x43;
    *(uint8_t*)0x7fff001fefdd = 0x6a;
    *(uint8_t*)0x7fff001fefdc = 0xcf;
    *(uint8_t*)0x7fff001fefdb = 0x93;
    *(uint8_t*)0x7fff001fefda = 0x1;
    *(uint8_t*)0x7fff001fefd9 = 0x49;
    *(uint64_t*)0x7fff001fefd8 = v7458;

    // 0x1803e7979: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1803e797e;

    // 0x1803e7986: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1803e798b;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t278;
    *(uint8_t*)0x7fff001feff6 = t279;
    *(uint8_t*)0x7fff001feff5 = t280;
    *(uint8_t*)0x7fff001feff4 = t281;
    *(uint8_t*)0x7fff001feff3 = t282;
    *(uint8_t*)0x7fff001feff2 = t283;
    *(uint8_t*)0x7fff001feff1 = t284;
    *(uint64_t*)0x7fff001feff0 = v7671;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t285;
    *(uint8_t*)0x7fff001fefee = t286;
    *(uint8_t*)0x7fff001fefed = t287;
    *(uint8_t*)0x7fff001fefec = t288;
    *(uint8_t*)0x7fff001fefeb = t289;
    *(uint8_t*)0x7fff001fefea = t290;
    *(uint8_t*)0x7fff001fefe9 = t291;
    *(uint64_t*)0x7fff001fefe8 = v7629;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t292;
    *(uint8_t*)0x7fff001fefe6 = t293;
    *(uint8_t*)0x7fff001fefe5 = t294;
    *(uint8_t*)0x7fff001fefe4 = t295;
    *(uint8_t*)0x7fff001fefe3 = t296;
    *(uint8_t*)0x7fff001fefe2 = t297;
    *(uint8_t*)0x7fff001fefe1 = t298;
    *(uint64_t*)0x7fff001fefe0 = v7663;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7657;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t299;
```
