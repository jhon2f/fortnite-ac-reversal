# Devirtualized pseudocode — chain driver_1403a32e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a32e2` |
| seed | `0xb082e9c07ee686bd` |
| insns_emulated | `10000` |
| expected_insns | `824` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbb7ba0adc37bf154` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 793 |
| raw mem_writes | 19224 |
| stmts after lifting | 20017 |
| constant-only writes before fold | 19335 |
| constant-only writes after fold  | 19335 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 18765 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0xbb7ba0adc37baa20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbb7ba0adc37bf156
```

## CSE common sub-expressions

```
    t1 = (v3194 + v3202)
    t2 = (v3183 + v3217)
    t3 = (v3574 - v3581)
    t4 = (v3194 - v3217)
    t5 = (v3597 + v3552)
    t6 = (v3589 - v3615)
    t7 = (v3627 + v3619)
    t8 = (v3217 + v3190)
    t9 = (v3637 + v3615)
   t10 = (v3653 + v3645)
   t11 = (v4995 * v4997)
   t12 = (v5005 ^ v5003)
   t13 = (v5007 * v5003)
   t14 = (v5018 >> 0x3c)
   t15 = (v5027 >> 0x20)
   t16 = (v5029 >> (zext<64>(extract<7:0>(v5020)) & 0x3f))
   t17 = (v5045 ^ v5043)
   t18 = (v5047 * v5043)
   t19 = (v5058 >> 0x3c)
   t20 = (v5067 >> 0x20)
   t21 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
   t22 = (v5036 ^ v5014)
   t23 = (v5083 * v5003)
   t24 = (v5076 ^ v5054)
   t25 = (v5094 * v5043)
   t26 = (v5101 ^ v5090)
   t27 = (v5112 ^ v5105)
   t28 = (v5123 ^ v5121)
   t29 = (v5125 * v5121)
   t30 = (v5136 >> 0x3c)
   t31 = (v5145 >> 0x20)
   t32 = (v5147 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
   t33 = (v5154 ^ v5132)
   t34 = (v5161 * v5121)
   t35 = (v5168 ^ v5090)
   t36 = (v5179 ^ v5172)
   t37 = (v5190 ^ v5188)
   t38 = (v5192 * v5188)
   t39 = (v5203 >> 0x3c)
   t40 = (v5212 >> 0x20)
   t41 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t42 = (v5181 | v5114)
   t43 = (v5221 ^ v5199)
   t44 = (v5235 * v5188)
   t45 = (v5242 ^ v5090)
   t46 = (v5253 ^ v5246)
   t47 = (v5255 | v5228)
   t48 = concat(0x0, ((v5326 == 1) ? 0x1 : 0x0))
   t49 = (v5337 - v5339)
   t50 = (v5357 - v5355)
   t51 = (v5341 - v5382)
   t52 = -(v5382)
   t53 = (v5406 - v5339)
   t54 = (v5408 + v5416)
   t55 = (v5408 + v4999)
   t56 = (v5428 ^ v5430)
   t57 = (v5432 * v5430)
   t58 = (v5443 >> 0x3c)
   t59 = (v5452 >> 0x20)
   t60 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t61 = (v5461 ^ v5439)
   t62 = (v5468 * v5430)
   t63 = (v5475 ^ v5090)
   t64 = (v5479 - v4532)
   t65 = (v5497 - v4755)
   t66 = (v5529 + v5521)
   t67 = (v5610 - v5606)
   t68 = (v5618 - v5606)
   t69 = (v5650 + v5355)
   t70 = (v5390 - v5626)
   t71 = (v5652 + v5626)
   t72 = (v5771 * v5773)
   t73 = (v6089 * v6091)
   t74 = (v6101 * v6103)
   t75 = (v6345 - v6338)
   t76 = (v6382 + v6338)
   t77 = (v6405 - v6091)
   t78 = (v6338 - v6435)
   t79 = (v6407 - v6457)
   t80 = (v5837 - v6435)
   t81 = (v6435 + v6453)
   t82 = (v6473 - v6453)
   t83 = (v6481 + v6500)
   t84 = (v6483 - v6500)
   t85 = (v6465 - v6500)
   t86 = (v6599 - v6571)
   t87 = (v6619 + v6617)
   t88 = extract<63:56>(v2048)
   t89 = extract<55:48>(v2048)
   t90 = extract<47:40>(v2048)
   t91 = extract<39:32>(v2048)
   t92 = extract<31:24>(v2048)
   t93 = extract<23:16>(v2048)
   t94 = extract<15:8>(v2048)
   t95 = extract<63:56>(v2050)
   t96 = extract<55:48>(v2050)
   t97 = extract<47:40>(v2050)
   t98 = extract<39:32>(v2050)
   t99 = extract<31:24>(v2050)
  t100 = extract<23:16>(v2050)
  t101 = extract<15:8>(v2050)
  t102 = extract<63:56>(v2054)
  t103 = extract<55:48>(v2054)
  t104 = extract<47:40>(v2054)
  t105 = extract<39:32>(v2054)
  t106 = extract<31:24>(v2054)
  t107 = extract<23:16>(v2054)
  t108 = extract<15:8>(v2054)
  t109 = extract<63:56>(v2058)
  t110 = extract<55:48>(v2058)
  t111 = extract<47:40>(v2058)
  t112 = extract<39:32>(v2058)
  t113 = extract<31:24>(v2058)
  t114 = extract<23:16>(v2058)
  t115 = extract<15:8>(v2058)
  t116 = extract<63:56>(v2056)
  t117 = extract<55:48>(v2056)
  t118 = extract<47:40>(v2056)
  t119 = extract<39:32>(v2056)
  t120 = extract<31:24>(v2056)
  t121 = extract<23:16>(v2056)
  t122 = extract<15:8>(v2056)
  t123 = extract<63:56>(v2051)
  t124 = extract<55:48>(v2051)
  t125 = extract<47:40>(v2051)
  t126 = extract<39:32>(v2051)
  t127 = extract<31:24>(v2051)
  t128 = extract<23:16>(v2051)
  t129 = extract<15:8>(v2051)
  t130 = extract<63:56>(v2053)
  t131 = extract<55:48>(v2053)
  t132 = extract<47:40>(v2053)
  t133 = extract<39:32>(v2053)
  t134 = extract<31:24>(v2053)
  t135 = extract<23:16>(v2053)
  t136 = extract<15:8>(v2053)
  t137 = extract<63:56>(v2055)
  t138 = extract<55:48>(v2055)
  t139 = extract<47:40>(v2055)
  t140 = extract<39:32>(v2055)
  t141 = extract<31:24>(v2055)
  t142 = extract<23:16>(v2055)
  t143 = extract<15:8>(v2055)
  t144 = extract<63:56>(v2057)
  t145 = extract<55:48>(v2057)
  t146 = extract<47:40>(v2057)
  t147 = extract<39:32>(v2057)
  t148 = extract<31:24>(v2057)
  t149 = extract<23:16>(v2057)
  t150 = extract<15:8>(v2057)
  t151 = extract<63:56>(v2403)
  t152 = extract<55:48>(v2403)
  t153 = extract<47:40>(v2403)
  t154 = extract<39:32>(v2403)
  t155 = extract<31:24>(v2403)
  t156 = extract<23:16>(v2403)
  t157 = extract<15:8>(v2403)
  t158 = extract<63:56>(v2059)
  t159 = extract<55:48>(v2059)
  t160 = extract<47:40>(v2059)
  t161 = extract<39:32>(v2059)
  t162 = extract<31:24>(v2059)
  t163 = extract<23:16>(v2059)
  t164 = extract<15:8>(v2059)
  t165 = extract<63:56>(v2049)
  t166 = extract<55:48>(v2049)
  t167 = extract<47:40>(v2049)
  t168 = extract<39:32>(v2049)
  t169 = extract<31:24>(v2049)
  t170 = extract<23:16>(v2049)
  t171 = extract<15:8>(v2049)
  t172 = extract<63:56>(v3202)
  t173 = extract<55:48>(v3202)
  t174 = extract<47:40>(v3202)
  t175 = extract<39:32>(v3202)
  t176 = extract<31:24>(v3202)
  t177 = extract<23:16>(v3202)
  t178 = extract<15:8>(v3202)
  t179 = extract<63:56>(v3413)
  t180 = extract<55:48>(v3413)
  t181 = extract<47:40>(v3413)
  t182 = extract<39:32>(v3413)
  t183 = extract<31:24>(v3413)
  t184 = extract<23:16>(v3413)
  t185 = extract<15:8>(v3413)
  t186 = extract<63:56>(v3426)
  t187 = extract<55:48>(v3426)
  t188 = extract<47:40>(v3426)
  t189 = extract<39:32>(v3426)
  t190 = extract<31:24>(v3426)
  t191 = extract<23:16>(v3426)
  t192 = extract<15:8>(v3426)
  t193 = extract<63:56>(v3452)
  t194 = extract<55:48>(v3452)
  t195 = extract<47:40>(v3452)
  t196 = extract<39:32>(v3452)
  t197 = extract<31:24>(v3452)
  t198 = extract<23:16>(v3452)
  t199 = extract<15:8>(v3452)
  t200 = extract<63:56>(v3465)
  t201 = extract<55:48>(v3465)
  t202 = extract<47:40>(v3465)
  t203 = extract<39:32>(v3465)
  t204 = extract<31:24>(v3465)
  t205 = extract<23:16>(v3465)
  t206 = extract<15:8>(v3465)
  t207 = extract<63:56>(v3478)
  t208 = extract<55:48>(v3478)
  t209 = extract<47:40>(v3478)
  t210 = extract<39:32>(v3478)
  t211 = extract<31:24>(v3478)
  t212 = extract<23:16>(v3478)
  t213 = extract<15:8>(v3478)
  t214 = extract<63:56>(v3491)
  t215 = extract<55:48>(v3491)
  t216 = extract<47:40>(v3491)
  t217 = extract<39:32>(v3491)
  t218 = extract<31:24>(v3491)
  t219 = extract<23:16>(v3491)
  t220 = extract<15:8>(v3491)
  t221 = extract<63:56>(v3504)
  t222 = extract<55:48>(v3504)
  t223 = extract<47:40>(v3504)
  t224 = extract<39:32>(v3504)
  t225 = extract<31:24>(v3504)
  t226 = extract<23:16>(v3504)
  t227 = extract<15:8>(v3504)
  t228 = extract<63:56>(v3667)
  t229 = extract<55:48>(v3667)
  t230 = extract<47:40>(v3667)
  t231 = extract<39:32>(v3667)
  t232 = extract<31:24>(v3667)
  t233 = extract<23:16>(v3667)
  t234 = extract<15:8>(v3667)
  t235 = extract<63:56>(v5367)
  t236 = extract<55:48>(v5367)
  t237 = extract<47:40>(v5367)
  t238 = extract<39:32>(v5367)
  t239 = extract<31:24>(v5367)
  t240 = extract<23:16>(v5367)
  t241 = extract<15:8>(v5367)
  t242 = extract<63:56>(v5479)
  t243 = extract<55:48>(v5479)
  t244 = extract<47:40>(v5479)
  t245 = extract<39:32>(v5479)
  t246 = extract<31:24>(v5479)
  t247 = extract<23:16>(v5479)
  t248 = extract<15:8>(v5479)
  t249 = extract<63:56>(v5743)
  t250 = extract<55:48>(v5743)
  t251 = extract<47:40>(v5743)
  t252 = extract<39:32>(v5743)
  t253 = extract<31:24>(v5743)
  t254 = extract<23:16>(v5743)
  t255 = extract<15:8>(v5743)
  t256 = extract<63:56>(v5783)
  t257 = extract<55:48>(v5783)
  t258 = extract<47:40>(v5783)
  t259 = extract<39:32>(v5783)
  t260 = extract<31:24>(v5783)
  t261 = extract<23:16>(v5783)
  t262 = extract<15:8>(v5783)
  t263 = extract<63:56>(v6236)
  t264 = extract<55:48>(v6236)
  t265 = extract<47:40>(v6236)
  t266 = extract<39:32>(v6236)
  t267 = extract<31:24>(v6236)
  t268 = extract<23:16>(v6236)
  t269 = extract<15:8>(v6236)
  t270 = extract<63:56>(v6249)
  t271 = extract<55:48>(v6249)
  t272 = extract<47:40>(v6249)
  t273 = extract<39:32>(v6249)
  t274 = extract<31:24>(v6249)
  t275 = extract<23:16>(v6249)
  t276 = extract<15:8>(v6249)
  t277 = extract<63:56>(v6121)
  t278 = extract<55:48>(v6121)
  t279 = extract<47:40>(v6121)
  t280 = extract<39:32>(v6121)
  t281 = extract<31:24>(v6121)
  t282 = extract<23:16>(v6121)
  t283 = extract<15:8>(v6121)
  t284 = extract<63:56>(v6113)
  t285 = extract<55:48>(v6113)
  t286 = extract<47:40>(v6113)
  t287 = extract<39:32>(v6113)
  t288 = extract<31:24>(v6113)
  t289 = extract<23:16>(v6113)
  t290 = extract<15:8>(v6113)
  t291 = extract<63:56>(v6386)
  t292 = extract<55:48>(v6386)
  t293 = extract<47:40>(v6386)
  t294 = extract<39:32>(v6386)
  t295 = extract<31:24>(v6386)
  t296 = extract<23:16>(v6386)
  t297 = extract<15:8>(v6386)
  t298 = extract<63:56>(v6552)
  t299 = extract<55:48>(v6552)
  t300 = extract<47:40>(v6552)
  t301 = extract<39:32>(v6552)
  t302 = extract<31:24>(v6552)
  t303 = extract<23:16>(v6552)
  t304 = extract<15:8>(v6552)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141050b67: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417ee450: mov rbp, rsp
    rbp = v2770;

    // 0x1417ee45a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1417ee462: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1417ee48a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1417ee4ad: mov r11, r8
    r11 = v2854;

    // 0x1417ee4bd: mov r8, rsi
    r8 = v2794;

    // 0x1417ee4cf: or rdx, rdi
    rdx = v2822;

    // 0x1417ee4f0: imul r10, rdx
    r10 = v2923;

    // 0x1417ee511: mov rsi, r8
    rsi = v2868;

    // 0x1417ee524: imul r8, r11
    r8 = v2973;

    // 0x1417ee528: mov r14, r11
    r14 = v2856;

    // 0x1417ee54f: imul rcx, rdi
    rcx = v3025;

    // 0x1417ee577: mov r11, rsi
    r11 = v2961;

    // 0x1417ee591: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1417ee5a3: add r8, rsi
    r8 = v3129;

    // 0x1417ee5a6: mov rdi, rdx
    rdi = v3115;

    // 0x1417ee5a9: mov rsi, rdx
    rsi = v3115;

    // 0x1417ee5ba: mov rax, rsi
    rax = v3149;

    // 0x1417ee5c0: mov rcx, rax
    rcx = v3160;

    // 0x1417ee5cb: mov r13, r12
    r13 = v2673;

    // 0x1417ee5ec: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x1417ee5fa: lea rbx, [r11 + rax]
    rbx = t1;

    // 0x1417ee5fe: imul rbx, r14
    rbx = v3215;

    // 0x1417ee60f: mov r14, rdi
    r14 = v3145;

    // 0x1417ee623: add rax, rcx
    rax = v3165;

    // 0x1417ee632: lea rcx, [rax + rsi]
    rcx = v3266;

    // 0x1417ee639: add rsi, rsi
    rsi = v3270;

    // 0x1417ee63c: mov rdi, rcx
    rdi = v3268;

    // 0x1417ee63f: sub rcx, rsi
    rcx = v3268;

    // 0x1417ee642: mov rsi, rax
    rsi = v3250;

    // 0x1417ee658: mov r9, rax
    r9 = v3250;

    // 0x1417ee682: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1417ee68a: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x1417ee695: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x1417ee6a8: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1417ee6b3: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x1417ee6be: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x1417ee6cc: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x1417ee6d7: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x1417ee716: mov r13, qword ptr [rbp - 0x40]
    r13 = v2961;

    // 0x1417ee71d: add r12, rbx
    r12 = t2;

    // 0x1417ee720: sub rax, r12
    rax = t3;

    // 0x1417ee723: sub r11, rbx
    r11 = t4;

    // 0x1417ee726: add r11, rdx
    r11 = t5;

    // 0x1417ee729: mov r12, qword ptr [rbp - 0x18]
    r12 = v2822;

    // 0x1417ee72d: imul r11, r12
    r11 = v3605;

    // 0x1417ee731: sub rax, r11
    rax = t6;

    // 0x1417ee73e: add rcx, rax
    rcx = t7;

    // 0x1417ee741: add rbx, r15
    rbx = t8;

    // 0x1417ee744: add rbx, r11
    rbx = t9;

    // 0x1417ee751: add rax, rbx
    rax = t10;

    // 0x1417ee759: add rax, rcx
    rax = v3655;

    // 0x1417ee782: mov rax, rcx
    rax = v3690;

    // 0x1417ee785: mov r9, rcx
    r9 = v3690;

    // 0x1417ee788: xor rax, rsi
    rax = v3694;

    // 0x1417ee78f: mov rcx, rax
    rcx = v3707;

    // 0x1417ee796: mov rdx, rax
    rdx = v3707;

    // 0x1417ee7ad: mov r8, r9
    r8 = v3698;

    // 0x1417ee7b0: xor r8, rdi
    r8 = v3743;

    // 0x1417ee7b7: mov rcx, r8
    rcx = v3754;

    // 0x1417ee7be: mov rax, r8
    rax = v3754;

    // 0x1417ee7e0: mov rdi, r9
    rdi = v3698;

    // 0x1417ee7e3: mov r11, r9
    r11 = v3698;

    // 0x1417ee7e6: xor rdi, rsi
    rdi = v3805;

    // 0x1417ee7ed: mov rcx, rdi
    rcx = v3818;

    // 0x1417ee7f4: mov r9, rdi
    r9 = v3818;

    // 0x1417ee82c: mov rdi, r11
    rdi = v3809;

    // 0x1417ee836: xor rdi, rdx
    rdi = v3884;

    // 0x1417ee83d: mov rcx, rdi
    rcx = v3906;

    // 0x1417ee844: mov r9, rdi
    r9 = v3906;

    // 0x1417ee877: mov rdi, r11
    rdi = v3809;

    // 0x1417ee87a: xor rdi, rsi
    rdi = v3978;

    // 0x1417ee881: mov rcx, rdi
    rcx = v3989;

    // 0x1417ee888: mov r9, rdi
    r9 = v3989;

    // 0x1417ee88f: shr r9, cl
    r9 = v4004;

    // 0x1417ee8b3: mov r11, rax
    r11 = v4050;

    // 0x1417ee8c4: mov rdx, r10
    rdx = v3519;

    // 0x1417ee8c7: xor rdx, rax
    rdx = v4070;

    // 0x1417ee8ce: mov rcx, rdx
    rcx = v4081;

    // 0x1417ee8d5: mov rdi, rdx
    rdi = v4081;

    // 0x1417ee8ec: mov r9, r10
    r9 = v3519;

    // 0x1417ee8ef: xor r9, rsi
    r9 = v4117;

    // 0x1417ee8f6: mov rcx, r9
    rcx = v4128;

    // 0x1417ee8fd: mov rdx, r9
    rdx = v4128;

    // 0x1417ee91f: mov rsi, r10
    rsi = v3519;

    // 0x1417ee922: xor rsi, rax
    rsi = v4179;

    // 0x1417ee929: mov rcx, rsi
    rcx = v4190;

    // 0x1417ee930: mov r9, rsi
    r9 = v4190;

    // 0x1417ee962: mov r14, qword ptr [rbp - 8]
    r14 = v2856;

    // 0x1417ee976: sub rax, r8
    rax = v4270;

    // 0x1417ee980: imul rax, rsi
    rax = v4272;

    // 0x1417ee99b: mov r9, r10
    r9 = v3519;

    // 0x1417ee99e: xor r9, rsi
    r9 = v4306;

    // 0x1417ee9a5: mov rcx, r9
    rcx = v4328;

    // 0x1417ee9ac: mov r11, r9
    r11 = v4328;

    // 0x1417ee9d6: mov r11, rsi
    r11 = v4399;

    // 0x1417ee9e3: mov r9, r10
    r9 = v3519;

    // 0x1417ee9e6: xor r9, rsi
    r9 = v4403;

    // 0x1417ee9ed: mov rcx, r9
    rcx = v4414;

    // 0x1417ee9f4: mov rbx, r9
    rbx = v4414;

    // 0x1417eea19: add rax, r8
    rax = v4293;

    // 0x1417eea1c: mov rcx, rbx
    rcx = v4474;

    // 0x1417eea33: add rdx, rax
    rdx = v4492;

    // 0x1417eea36: mov rbx, rdx
    rbx = v4524;

    // 0x1417eea43: mov r9, qword ptr [rbp - 0x50]
    r9 = v3145;

    // 0x1417eea47: mov rdx, r9
    rdx = v4536;

    // 0x1417eea4a: xor rdx, rax
    rdx = v4534;

    // 0x1417eea51: mov rcx, rdx
    rcx = v4547;

    // 0x1417eea58: mov rdi, rdx
    rdi = v4547;

    // 0x1417eea6c: mov r8, r9
    r8 = v4536;

    // 0x1417eea6f: mov r11, r9
    r11 = v4536;

    // 0x1417eea72: xor r8, rsi
    r8 = v4576;

    // 0x1417eea79: mov rcx, r8
    rcx = v4589;

    // 0x1417eea80: mov r9, r8
    r9 = v4589;

    // 0x1417eeab2: mov rsi, r11
    rsi = v4580;

    // 0x1417eeab5: xor rsi, rdx
    rsi = v4656;

    // 0x1417eeabc: mov rcx, rsi
    rcx = v4667;

    // 0x1417eeac3: mov r8, rsi
    r8 = v4667;

    // 0x1417eeafe: imul r14, rdx
    r14 = v4734;

    // 0x1417eeb12: mov rsi, r11
    rsi = v4580;

    // 0x1417eeb15: xor rsi, rdx
    rsi = v4768;

    // 0x1417eeb1c: mov rcx, rsi
    rcx = v4779;

    // 0x1417eeb23: mov r8, rsi
    r8 = v4779;

    // 0x1417eeb4c: mov r8, rdx
    r8 = v4850;

    // 0x1417eeb59: mov rsi, r11
    rsi = v4580;

    // 0x1417eeb5c: xor rsi, rdx
    rsi = v4854;

    // 0x1417eeb63: mov rcx, rsi
    rcx = v4865;

    // 0x1417eeb6a: mov r9, rsi
    r9 = v4865;

    // 0x1417eeb7a: mov r11, r8
    r11 = v4896;

    // 0x1417eeb92: mov rax, r9
    rax = v4927;

    // 0x1417eebba: mov r9, qword ptr [rbp - 0x90]
    r9 = v3413;

    // 0x1417eebc1: imul r10, r9
    r10 = t11;

    // 0x1417eebcf: mov rdx, r10
    rdx = v4999;

    // 0x1417eebd2: xor rdx, rax
    rdx = t12;

    // 0x1417eebd5: imul rdx, rax
    rdx = t13;

    // 0x1417eebd9: mov rcx, rdx
    rcx = v5014;

    // 0x1417eebdc: shr rcx, 0x3c
    rcx = t14;

    // 0x1417eebe0: mov rdi, rdx
    rdi = v5014;

    // 0x1417eebe3: shr rdi, 0x20
    rdi = t15;

    // 0x1417eebe7: shr rdi, cl
    rdi = t16;

    // 0x1417eebf4: mov r8, r10
    r8 = v4999;

    // 0x1417eebf7: xor r8, rsi
    r8 = t17;

    // 0x1417eebfa: imul r8, rsi
    r8 = t18;

    // 0x1417eebfe: mov rcx, r8
    rcx = v5054;

    // 0x1417eec01: shr rcx, 0x3c
    rcx = t19;

    // 0x1417eec05: mov r15, r8
    r15 = v5054;

    // 0x1417eec08: shr r15, 0x20
    r15 = t20;

    // 0x1417eec0c: shr r15, cl
    r15 = t21;

    // 0x1417eec0f: xor rdi, rdx
    rdi = t22;

    // 0x1417eec12: imul rdi, rax
    rdi = t23;

    // 0x1417eec16: xor r15, r8
    r15 = t24;

    // 0x1417eec19: imul r15, rsi
    r15 = t25;

    // 0x1417eec1d: xor r15, rdi
    r15 = t26;

    // 0x1417eec2a: xor rax, r15
    rax = t27;

    // 0x1417eec37: mov rsi, r10
    rsi = v4999;

    // 0x1417eec3a: xor rsi, rdx
    rsi = t28;

    // 0x1417eec3d: imul rsi, rdx
    rsi = t29;

    // 0x1417eec41: mov rcx, rsi
    rcx = v5132;

    // 0x1417eec44: shr rcx, 0x3c
    rcx = t30;

    // 0x1417eec48: mov r8, rsi
    r8 = v5132;

    // 0x1417eec4b: shr r8, 0x20
    r8 = t31;

    // 0x1417eec4f: shr r8, cl
    r8 = t32;

    // 0x1417eec52: xor r8, rsi
    r8 = t33;

    // 0x1417eec55: imul r8, rdx
    r8 = t34;

    // 0x1417eec59: xor r8, rdi
    r8 = t35;

    // 0x1417eec66: xor rdx, r8
    rdx = t36;

    // 0x1417eec73: mov r8, r10
    r8 = v4999;

    // 0x1417eec76: xor r8, rsi
    r8 = t37;

    // 0x1417eec79: imul r8, rsi
    r8 = t38;

    // 0x1417eec7d: mov rcx, r8
    rcx = v5199;

    // 0x1417eec80: shr rcx, 0x3c
    rcx = t39;

    // 0x1417eec84: mov r15, r8
    r15 = v5199;

    // 0x1417eec87: shr r15, 0x20
    r15 = t40;

    // 0x1417eec8b: shr r15, cl
    r15 = t41;

    // 0x1417eec8e: or rdx, rax
    rdx = t42;

    // 0x1417eec91: xor r15, r8
    r15 = t43;

    // 0x1417eec94: imul r15, rsi
    r15 = t44;

    // 0x1417eec98: xor r15, rdi
    r15 = t45;

    // 0x1417eeca5: xor rax, r15
    rax = t46;

    // 0x1417eecac: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3054;

    // 0x1417eecb5: lea r13, [r14 + r12]
    r13 = v4755;

    // 0x1417eecd6: or rax, rdx
    rax = t47;

    // 0x1417eecd9: sete bl
    rbx = t48;

    // 0x1417eecde: mov r11, r9
    r11 = v4997;

    // 0x1417eece1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3465;

    // 0x1417eece5: sub r11, rsi
    r11 = t49;

    // 0x1417eece8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4050;

    // 0x1417eecf0: lea r14, [rsi + rdx]
    r14 = v5339;

    // 0x1417eecf4: mov rax, qword ptr [rbp - 0x10]
    rax = v3452;

    // 0x1417eecf8: sub rax, r14
    rax = t50;

    // 0x1417eecfb: imul rax, qword ptr [rbp - 0x38]
    rax = v5359;

    // 0x1417eed04: add rdx, rax
    rdx = v5367;

    // 0x1417eed07: sub r11, rdx
    r11 = t51;

    // 0x1417eed0a: neg rdx
    rdx = t52;

    // 0x1417eed0d: mov r8, rdx
    r8 = v5398;

    // 0x1417eed10: sub r8, rsi
    r8 = t53;

    // 0x1417eed13: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3491;

    // 0x1417eed17: lea rsi, [r8 + rcx]
    rsi = t54;

    // 0x1417eed1b: add r8, r10
    r8 = t55;

    // 0x1417eed1e: mov rax, r10
    rax = v4999;

    // 0x1417eed2b: xor rax, r9
    rax = t56;

    // 0x1417eed2e: imul rax, r9
    rax = t57;

    // 0x1417eed32: mov rcx, rax
    rcx = v5439;

    // 0x1417eed35: shr rcx, 0x3c
    rcx = t58;

    // 0x1417eed39: mov r10, rax
    r10 = v5439;

    // 0x1417eed3c: shr r10, 0x20
    r10 = t59;

    // 0x1417eed40: shr r10, cl
    r10 = t60;

    // 0x1417eed43: xor r10, rax
    r10 = t61;

    // 0x1417eed46: imul r10, r9
    r10 = t62;

    // 0x1417eed4a: xor r10, rdi
    r10 = t63;

    // 0x1417eed51: sub r10, qword ptr [rbp - 0x78]
    r10 = t64;

    // 0x1417eed55: sub r10, qword ptr [rbp - 0x80]
    r10 = t65;

    // 0x1417eed59: sub r10, r12
    r10 = v5505;

    // 0x1417eed5c: sub r10, r15
    r10 = v5513;

    // 0x1417eed69: add rdi, r10
    rdi = t66;

    // 0x1417eed70: add r13, r15
    r13 = v5539;

    // 0x1417eed84: add rax, rdi
    rax = v5557;

    // 0x1417eed8b: mov r12, qword ptr [rbp - 0x58]
    r12 = v4445;

    // 0x1417eed8f: mov rdi, r12
    rdi = v5588;

    // 0x1417eed96: sub rsi, rdi
    rsi = v5418;

    // 0x1417eed99: mov r15, qword ptr [rbp - 0x48]
    r15 = v4742;

    // 0x1417eed9d: imul rsi, r15
    rsi = v5596;

    // 0x1417eeda1: sub rdx, rdi
    rdx = v5398;

    // 0x1417eeda4: sub r8, rdi
    r8 = v5420;

    // 0x1417eeda7: add rdi, rsi
    rdi = v5606;

    // 0x1417eedaa: sub rdx, rsi
    rdx = t67;

    // 0x1417eedad: sub r8, rsi
    r8 = t68;

    // 0x1417eedb0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5367;

    // 0x1417eedb4: add rcx, r14
    rcx = t69;

    // 0x1417eedb7: sub r11, rdi
    r11 = t70;

    // 0x1417eedba: add rcx, rdi
    rcx = t71;

    // 0x1417eedbd: mov r10, qword ptr [rbp - 8]
    r10 = v4896;

    // 0x1417eedc5: sub rdx, r11
    rdx = v5634;

    // 0x1417eedc8: sub r8, r11
    r8 = v5642;

    // 0x1417eedcb: add rcx, r11
    rcx = v5668;

    // 0x1417eedce: mov rax, qword ptr [rbp - 0x18]
    rax = v5297;

    // 0x1417eedd6: sub r8, rdx
    r8 = v5690;

    // 0x1417eedd9: add rcx, rdx
    rcx = v5698;

    // 0x1417eede7: add rcx, r8
    rcx = v5720;

    // 0x1417eedee: mov r11, rbx
    r11 = v5330;

    // 0x1417eedf1: or r11, rax
    r11 = v5706;

    // 0x1417eedfe: mov rax, qword ptr [rbp - 0x30]
    rax = v3426;

    // 0x1417eee02: imul rcx, rax
    rcx = t72;

    // 0x1417eee0a: add rcx, rax
    rcx = v5773;

    // 0x1417eee1b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2961;

    // 0x1417eee2e: or r8, qword ptr [rbp - 0xe8]
    r8 = v2872;

    // 0x1417eee3f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3439;

    // 0x1417eee4a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3145;

    // 0x1417eee4e: sub rdx, rcx
    rdx = v5835;

    // 0x1417eee51: or r10, r15
    r10 = v5604;

    // 0x1417eee54: mov rdi, r15
    rdi = v5604;

    // 0x1417eee57: or r8, r10
    r8 = v5851;

    // 0x1417eee5a: mov r14, r8
    r14 = v5860;

    // 0x1417eee5d: or r14, r12
    r14 = v5867;

    // 0x1417eee60: imul r14, rdx
    r14 = v5843;

    // 0x1417eee64: mov rbx, r9
    rbx = v5837;

    // 0x1417eee67: sub rbx, rcx
    rbx = v5880;

    // 0x1417eee6d: add r14, rcx
    r14 = v5876;

    // 0x1417eee74: add rbx, r14
    rbx = v5898;

    // 0x1417eee8e: mov r13, rcx
    r13 = v5841;

    // 0x1417eee95: add r15, r13
    r15 = v5920;

    // 0x1417eee98: imul r15, qword ptr [rbp - 0x38]
    r15 = v5936;

    // 0x1417eee9d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3809;

    // 0x1417eeea4: add rsi, r15
    rsi = v5944;

    // 0x1417eeeb5: add r15, r12
    r15 = v5944;

    // 0x1417eeec2: imul r13, rdi
    r13 = v5997;

    // 0x1417eeec6: add r12, r13
    r12 = v6005;

    // 0x1417eeee8: mov rcx, rsi
    rcx = v6017;

    // 0x1417eeeeb: add rcx, rdx
    rcx = v6059;

    // 0x1417eeeee: sub rax, rdx
    rax = v6047;

    // 0x1417eeef5: add rax, rcx
    rax = v6061;

    // 0x1417eef02: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3478;

    // 0x1417eef09: imul rdx, rdi
    rdx = t73;

    // 0x1417eef1b: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3202;

    // 0x1417eef22: imul r15, r14
    r15 = t74;

    // 0x1417eef2a: add r15, r14
    r15 = v6103;

    // 0x1417eef2d: add rdx, rdi
    rdx = v6091;

    // 0x1417eef36: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3519;

    // 0x1417eef4d: mov r13, rcx
    r13 = v6131;

    // 0x1417eef75: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3179;

    // 0x1417eef7c: mov r14, qword ptr [rbp - 0x28]
    r14 = v5569;

    // 0x1417eef84: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5743;

    // 0x1417eef8d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5783;

    // 0x1417eefd1: mov rax, qword ptr [rbp - 0x68]
    rax = v3491;

    // 0x1417eefd5: sub rax, rdx
    rax = t75;

    // 0x1417eefd8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5297;

    // 0x1417eefdc: or r8, rbx
    r8 = v5860;

    // 0x1417eefdf: mov r13, qword ptr [rbp - 0x88]
    r13 = v5330;

    // 0x1417eefe6: or r8, r13
    r8 = v6357;

    // 0x1417eefe9: mov r15, qword ptr [rbp - 0x58]
    r15 = v4445;

    // 0x1417eefed: or r8, r15
    r8 = v6366;

    // 0x1417eeff0: imul r8, rax
    r8 = v6347;

    // 0x1417eeff4: add r8, rdx
    r8 = t76;

    // 0x1417eefff: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3504;

    // 0x1417ef006: sub r8, rdi
    r8 = t77;

    // 0x1417ef009: mov r11, rdi
    r11 = v6091;

    // 0x1417ef016: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4050;

    // 0x1417ef030: add r11, rcx
    r11 = v6415;

    // 0x1417ef033: sub rdx, r11
    rdx = t78;

    // 0x1417ef036: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4280;

    // 0x1417ef03a: imul rdx, rsi
    rdx = v6443;

    // 0x1417ef03e: add rcx, rdx
    rcx = v6453;

    // 0x1417ef041: sub r8, rcx
    r8 = t79;

    // 0x1417ef044: sub r9, r11
    r9 = t80;

    // 0x1417ef047: lea rcx, [r11 + rdx]
    rcx = t81;

    // 0x1417ef04b: sub r9, rdx
    r9 = t82;

    // 0x1417ef04e: mov r11, r15
    r11 = v6373;

    // 0x1417ef051: or r10, r15
    r10 = v5851;

    // 0x1417ef054: imul r10, r8
    r10 = v6465;

    // 0x1417ef058: add rcx, r10
    rcx = t83;

    // 0x1417ef05b: sub r9, r10
    r9 = t84;

    // 0x1417ef05e: sub r8, r10
    r8 = t85;

    // 0x1417ef065: add rcx, r9
    rcx = v6504;

    // 0x1417ef068: sub r8, r9
    r8 = v6520;

    // 0x1417ef06f: add r8, rcx
    r8 = v6532;

    // 0x1417ef07a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4474;

    // 0x1417ef081: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4927;

    // 0x1417ef098: mov r9, qword ptr [rbp - 8]
    r9 = v4896;

    // 0x1417ef0a0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5479;

    // 0x1417ef0a4: sub rdx, r8
    rdx = t86;

    // 0x1417ef0a7: sub rdx, rcx
    rdx = v6601;

    // 0x1417ef0aa: mov r10, rdx
    r10 = v6609;

    // 0x1417ef0b7: add rdx, r10
    rdx = t87;

    // 0x1417ef0be: add r8, rcx
    r8 = v6629;

    // 0x1417ef0d2: add rcx, rdx
    rcx = v6647;

    // 0x1417ef0e7: add rdx, rax
    rdx = v6678;

    // 0x1417ef0ea: imul rdx, rsi
    rdx = v6680;

    // 0x1417ef102: sub rax, rsi
    rax = v6692;

    // 0x1417ef112: imul r8, qword ptr [rbp - 0x48]
    r8 = v6724;

    // 0x1417ef12b: sub rax, rcx
    rax = v6736;

    // 0x1417ef13f: sub rax, r9
    rax = v6758;

    // 0x1417ef153: add rdi, qword ptr [rbp - 0xf0]
    rdi = v2824;

    // 0x1417ef15d: add rdi, rsi
    rdi = v6810;

    // 0x1417ef163: add rdi, rcx
    rdi = v6826;

    // 0x1417ef166: add rdi, r9
    rdi = v6834;

    // 0x1417ef169: add rdi, r10
    rdi = v6842;

    // 0x1417ef183: pop rbp
    rbp = v2057;

    // 0x1403ce368: mov rsp, r12
    rsp = v6221;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6236;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6249;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5910;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6081;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6121;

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
    rbx = v6113;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6386;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6552;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ce378: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t88;
    *(uint8_t*)0x7fff001fee4e = t89;
    *(uint8_t*)0x7fff001fee4d = t90;
    *(uint8_t*)0x7fff001fee4c = t91;
    *(uint8_t*)0x7fff001fee4b = t92;
    *(uint8_t*)0x7fff001fee4a = t93;
    *(uint8_t*)0x7fff001fee49 = t94;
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
    *(uint8_t*)0x7fff001fee77 = t95;
    *(uint8_t*)0x7fff001fee76 = t96;
    *(uint8_t*)0x7fff001fee75 = t97;
    *(uint8_t*)0x7fff001fee74 = t98;
    *(uint8_t*)0x7fff001fee73 = t99;
    *(uint8_t*)0x7fff001fee72 = t100;
    *(uint8_t*)0x7fff001fee71 = t101;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t102;
    *(uint8_t*)0x7fff001fee96 = t103;
    *(uint8_t*)0x7fff001fee95 = t104;
    *(uint8_t*)0x7fff001fee94 = t105;
    *(uint8_t*)0x7fff001fee93 = t106;
    *(uint8_t*)0x7fff001fee92 = t107;
    *(uint8_t*)0x7fff001fee91 = t108;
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
    *(uint8_t*)0x7fff001feecf = t109;
    *(uint8_t*)0x7fff001feece = t110;
    *(uint8_t*)0x7fff001feecd = t111;
    *(uint8_t*)0x7fff001feecc = t112;
    *(uint8_t*)0x7fff001feecb = t113;
    *(uint8_t*)0x7fff001feeca = t114;
    *(uint8_t*)0x7fff001feec9 = t115;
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
    *(uint8_t*)0x7fff001fee27 = t116;
    *(uint8_t*)0x7fff001fee26 = t117;
    *(uint8_t*)0x7fff001fee25 = t118;
    *(uint8_t*)0x7fff001fee24 = t119;
    *(uint8_t*)0x7fff001fee23 = t120;
    *(uint8_t*)0x7fff001fee22 = t121;
    *(uint8_t*)0x7fff001fee21 = t122;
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
    *(uint8_t*)0x7fff001fef2f = t123;
    *(uint8_t*)0x7fff001fef2e = t124;
    *(uint8_t*)0x7fff001fef2d = t125;
    *(uint8_t*)0x7fff001fef2c = t126;
    *(uint8_t*)0x7fff001fef2b = t127;
    *(uint8_t*)0x7fff001fef2a = t128;
    *(uint8_t*)0x7fff001fef29 = t129;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t130;
    *(uint8_t*)0x7fff001fef3e = t131;
    *(uint8_t*)0x7fff001fef3d = t132;
    *(uint8_t*)0x7fff001fef3c = t133;
    *(uint8_t*)0x7fff001fef3b = t134;
    *(uint8_t*)0x7fff001fef3a = t135;
    *(uint8_t*)0x7fff001fef39 = t136;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t137;
    *(uint8_t*)0x7fff001fef46 = t138;
    *(uint8_t*)0x7fff001fef45 = t139;
    *(uint8_t*)0x7fff001fef44 = t140;
    *(uint8_t*)0x7fff001fef43 = t141;
    *(uint8_t*)0x7fff001fef42 = t142;
    *(uint8_t*)0x7fff001fef41 = t143;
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
    *(uint8_t*)0x7fff001fef67 = t144;
    *(uint8_t*)0x7fff001fef66 = t145;
    *(uint8_t*)0x7fff001fef65 = t146;
    *(uint8_t*)0x7fff001fef64 = t147;
    *(uint8_t*)0x7fff001fef63 = t148;
    *(uint8_t*)0x7fff001fef62 = t149;
    *(uint8_t*)0x7fff001fef61 = t150;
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
    *(uint8_t*)0x7fff001fef97 = t151;
    *(uint8_t*)0x7fff001fef96 = t152;
    *(uint8_t*)0x7fff001fef95 = t153;
    *(uint8_t*)0x7fff001fef94 = t154;
    *(uint8_t*)0x7fff001fef93 = t155;
    *(uint8_t*)0x7fff001fef92 = t156;
    *(uint8_t*)0x7fff001fef91 = t157;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t158;
    *(uint8_t*)0x7fff001fef9e = t159;
    *(uint8_t*)0x7fff001fef9d = t160;
    *(uint8_t*)0x7fff001fef9c = t161;
    *(uint8_t*)0x7fff001fef9b = t162;
    *(uint8_t*)0x7fff001fef9a = t163;
    *(uint8_t*)0x7fff001fef99 = t164;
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
    *(uint8_t*)0x7fff001fefb7 = t165;
    *(uint8_t*)0x7fff001fefb6 = t166;
    *(uint8_t*)0x7fff001fefb5 = t167;
    *(uint8_t*)0x7fff001fefb4 = t168;
    *(uint8_t*)0x7fff001fefb3 = t169;
    *(uint8_t*)0x7fff001fefb2 = t170;
    *(uint8_t*)0x7fff001fefb1 = t171;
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

    // 0x1403a32f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141050b78: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141050b89: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417ee44f: push rbp
    *(uint8_t*)0x7fff001fee37 = t144;
    *(uint8_t*)0x7fff001fee36 = t145;
    *(uint8_t*)0x7fff001fee35 = t146;
    *(uint8_t*)0x7fff001fee34 = t147;
    *(uint8_t*)0x7fff001fee33 = t148;
    *(uint8_t*)0x7fff001fee32 = t149;
    *(uint8_t*)0x7fff001fee31 = t150;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417ee483: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x67a4824728e246f0;

    // 0x1417ee492: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v2824;

    // 0x1417ee4a6: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xb354899f3648143a;

    // 0x1417ee4ba: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xb354899f36481439;

    // 0x1417ee4c8: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2872;

    // 0x1417ee4d2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x1417ee52b: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2856;

    // 0x1417ee55f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xfb5548c1bff3f5f2;

    // 0x1417ee566: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3054;

    // 0x1417ee57a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xec;
    *(uint8_t*)0x7fff001fedf6 = 0x3a;
    *(uint8_t*)0x7fff001fedf5 = 0xfc;
    *(uint8_t*)0x7fff001fedf4 = 0x25;
    *(uint8_t*)0x7fff001fedf3 = 0x20;
    *(uint8_t*)0x7fff001fedf2 = 0xe2;
    *(uint8_t*)0x7fff001fedf1 = 0xa;
    *(uint64_t*)0x7fff001fedf0 = v2961;

    // 0x1417ee5f3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t172;
    *(uint8_t*)0x7fff001fed5e = t173;
    *(uint8_t*)0x7fff001fed5d = t174;
    *(uint8_t*)0x7fff001fed5c = t175;
    *(uint8_t*)0x7fff001fed5b = t176;
    *(uint8_t*)0x7fff001fed5a = t177;
    *(uint8_t*)0x7fff001fed59 = t178;
    *(uint64_t*)0x7fff001fed58 = v3202;

    // 0x1417ee612: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3145;

    // 0x1417ee66f: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417ee678: cmp rdi, r9
    *(bytes<0>*)<sym> = v3329;

    // 0x1417ee67b: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3179;

    // 0x1417ee686: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x44;
    *(uint8_t*)0x7fff001fedc6 = 0xe0;
    *(uint8_t*)0x7fff001fedc5 = 0xa4;
    *(uint8_t*)0x7fff001fedc4 = 0x53;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0xfc;
    *(uint8_t*)0x7fff001fedc1 = 0x35;
    *(uint64_t*)0x7fff001fedc0 = v3400;

    // 0x1417ee68e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t179;
    *(uint8_t*)0x7fff001feda6 = t180;
    *(uint8_t*)0x7fff001feda5 = t181;
    *(uint8_t*)0x7fff001feda4 = t182;
    *(uint8_t*)0x7fff001feda3 = t183;
    *(uint8_t*)0x7fff001feda2 = t184;
    *(uint8_t*)0x7fff001feda1 = t185;
    *(uint64_t*)0x7fff001feda0 = v3413;

    // 0x1417ee699: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t186;
    *(uint8_t*)0x7fff001fee06 = t187;
    *(uint8_t*)0x7fff001fee05 = t188;
    *(uint8_t*)0x7fff001fee04 = t189;
    *(uint8_t*)0x7fff001fee03 = t190;
    *(uint8_t*)0x7fff001fee02 = t191;
    *(uint8_t*)0x7fff001fee01 = t192;
    *(uint64_t*)0x7fff001fee00 = v3426;

    // 0x1417ee6a1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3439;

    // 0x1417ee6af: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
    *(uint64_t*)0x7fff001fee20 = v3452;

    // 0x1417ee6ba: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t200;
    *(uint8_t*)0x7fff001fee0e = t201;
    *(uint8_t*)0x7fff001fee0d = t202;
    *(uint8_t*)0x7fff001fee0c = t203;
    *(uint8_t*)0x7fff001fee0b = t204;
    *(uint8_t*)0x7fff001fee0a = t205;
    *(uint8_t*)0x7fff001fee09 = t206;
    *(uint64_t*)0x7fff001fee08 = v3465;

    // 0x1417ee6c5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t207;
    *(uint8_t*)0x7fff001fed6e = t208;
    *(uint8_t*)0x7fff001fed6d = t209;
    *(uint8_t*)0x7fff001fed6c = t210;
    *(uint8_t*)0x7fff001fed6b = t211;
    *(uint8_t*)0x7fff001fed6a = t212;
    *(uint8_t*)0x7fff001fed69 = t213;
    *(uint64_t*)0x7fff001fed68 = v3478;

    // 0x1417ee6d3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t214;
    *(uint8_t*)0x7fff001fedce = t215;
    *(uint8_t*)0x7fff001fedcd = t216;
    *(uint8_t*)0x7fff001fedcc = t217;
    *(uint8_t*)0x7fff001fedcb = t218;
    *(uint8_t*)0x7fff001fedca = t219;
    *(uint8_t*)0x7fff001fedc9 = t220;
    *(uint64_t*)0x7fff001fedc8 = v3491;

    // 0x1417ee6de: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t221;
    *(uint8_t*)0x7fff001fed56 = t222;
    *(uint8_t*)0x7fff001fed55 = t223;
    *(uint8_t*)0x7fff001fed54 = t224;
    *(uint8_t*)0x7fff001fed53 = t225;
    *(uint8_t*)0x7fff001fed52 = t226;
    *(uint8_t*)0x7fff001fed51 = t227;
    *(uint64_t*)0x7fff001fed50 = v3504;

    // 0x1417ee705: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xbb;
    *(uint8_t*)0x7fff001fed76 = 0x7b;
    *(uint8_t*)0x7fff001fed75 = 0xa0;
    *(uint8_t*)0x7fff001fed74 = 0xad;
    *(uint8_t*)0x7fff001fed73 = 0xc3;
    *(uint8_t*)0x7fff001fed72 = 0x7b;
    *(uint8_t*)0x7fff001fed71 = 0xaa;
    *(uint64_t*)0x7fff001fed70 = v3552;

    // 0x1417ee766: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = t228;
    *(uint8_t*)0x7fff001ff00e = t229;
    *(uint8_t*)0x7fff001ff00d = t230;
    *(uint8_t*)0x7fff001ff00c = t231;
    *(uint8_t*)0x7fff001ff00b = t232;
    *(uint8_t*)0x7fff001ff00a = t233;
    *(uint8_t*)0x7fff001ff009 = t234;
    *(uint64_t*)0x7fff001ff008 = v3667;

    // 0x1417ee82f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3809;

    // 0x1417ee8a6: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa865a3e6e1e51f9a;

    // 0x1417ee8b6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4050;

    // 0x1417ee97c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4280;

    // 0x1417ee994: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3519;

    // 0x1417ee9cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc7b834f60881ee76;

    // 0x1417eea04: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4445;

    // 0x1417eea12: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x4;
    *(uint8_t*)0x7fff001fed86 = 0x3b;
    *(uint8_t*)0x7fff001fed85 = 0xc2;
    *(uint8_t*)0x7fff001fed84 = 0x2b;
    *(uint8_t*)0x7fff001fed83 = 0x38;
    *(uint8_t*)0x7fff001fed82 = 0x61;
    *(uint8_t*)0x7fff001fed81 = 0x68;
    *(uint64_t*)0x7fff001fed80 = v4474;

    // 0x1417eeafa: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4742;

    // 0x1417eeb46: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x71c034d3191e2aa9;

    // 0x1417eeb7d: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4896;

    // 0x1417eeb8b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x24;
    *(uint8_t*)0x7fff001fed9e = 0x23;
    *(uint8_t*)0x7fff001fed9d = 0x13;
    *(uint8_t*)0x7fff001fed9c = 0xfb;
    *(uint8_t*)0x7fff001fed9b = 0xe6;
    *(uint8_t*)0x7fff001fed9a = 0x7f;
    *(uint8_t*)0x7fff001fed99 = 0xa2;
    *(uint64_t*)0x7fff001fed98 = v4927;

    // 0x1417eeb98: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0xbc;
    *(uint8_t*)0x7fff001fedbe = 0xa9;
    *(uint8_t*)0x7fff001fedbd = 0x28;
    *(uint8_t*)0x7fff001fedbc = 0xad;
    *(uint8_t*)0x7fff001fedbb = 0xf0;
    *(uint8_t*)0x7fff001fedba = 0x62;
    *(uint8_t*)0x7fff001fedb9 = 0xec;
    *(uint64_t*)0x7fff001fedb8 = v4532;

    // 0x1417eeb9f: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x78;
    *(uint8_t*)0x7fff001fedb6 = 0xf3;
    *(uint8_t*)0x7fff001fedb5 = 0x2d;
    *(uint8_t*)0x7fff001fedb4 = 0x2d;
    *(uint8_t*)0x7fff001fedb3 = 0xca;
    *(uint8_t*)0x7fff001fedb2 = 0xdd;
    *(uint8_t*)0x7fff001fedb1 = 0xac;
    *(uint64_t*)0x7fff001fedb0 = v4755;

    // 0x1417eeccc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5297;

    // 0x1417eed00: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t235;
    *(uint8_t*)0x7fff001fee26 = t236;
    *(uint8_t*)0x7fff001fee25 = t237;
    *(uint8_t*)0x7fff001fee24 = t238;
    *(uint8_t*)0x7fff001fee23 = t239;
    *(uint8_t*)0x7fff001fee22 = t240;
    *(uint8_t*)0x7fff001fee21 = t241;
    *(uint64_t*)0x7fff001fee20 = v5367;

    // 0x1417eed4d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t242;
    *(uint8_t*)0x7fff001fee16 = t243;
    *(uint8_t*)0x7fff001fee15 = t244;
    *(uint8_t*)0x7fff001fee14 = t245;
    *(uint8_t*)0x7fff001fee13 = t246;
    *(uint8_t*)0x7fff001fee12 = t247;
    *(uint8_t*)0x7fff001fee11 = t248;
    *(uint64_t*)0x7fff001fee10 = v5479;

    // 0x1417eed87: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x58;
    *(uint8_t*)0x7fff001fee0e = 0x31;
    *(uint8_t*)0x7fff001fee0d = 0x22;
    *(uint8_t*)0x7fff001fee0c = 0x8a;
    *(uint8_t*)0x7fff001fee0b = 0xee;
    *(uint8_t*)0x7fff001fee0a = 0x59;
    *(uint8_t*)0x7fff001fee09 = 0xf3;
    *(uint64_t*)0x7fff001fee08 = v5569;

    // 0x1417eeddc: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5330;

    // 0x1417eedea: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t249;
    *(uint8_t*)0x7fff001fee26 = t250;
    *(uint8_t*)0x7fff001fee25 = t251;
    *(uint8_t*)0x7fff001fee24 = t252;
    *(uint8_t*)0x7fff001fee23 = t253;
    *(uint8_t*)0x7fff001fee22 = t254;
    *(uint8_t*)0x7fff001fee21 = t255;
    *(uint64_t*)0x7fff001fee20 = v5743;

    // 0x1417eee0d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t256;
    *(uint8_t*)0x7fff001fee06 = t257;
    *(uint8_t*)0x7fff001fee05 = t258;
    *(uint8_t*)0x7fff001fee04 = t259;
    *(uint8_t*)0x7fff001fee03 = t260;
    *(uint8_t*)0x7fff001fee02 = t261;
    *(uint8_t*)0x7fff001fee01 = t262;
    *(uint64_t*)0x7fff001fee00 = v5783;

    // 0x1417eef5a: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x710999;

    // 0x1417eef72: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x290f3ec;

    // 0x1417eef80: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x58;
    *(uint8_t*)0x7fff001fee46 = 0x31;
    *(uint8_t*)0x7fff001fee45 = 0x22;
    *(uint8_t*)0x7fff001fee44 = 0x8a;
    *(uint8_t*)0x7fff001fee43 = 0xee;
    *(uint8_t*)0x7fff001fee42 = 0x59;
    *(uint8_t*)0x7fff001fee41 = 0xf3;
    *(uint64_t*)0x7fff001fee40 = v6223;

    // 0x1417eef88: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
    *(uint64_t*)0x7fff001fee48 = v6236;

    // 0x1417eef91: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t270;
    *(uint8_t*)0x7fff001fee76 = t271;
    *(uint8_t*)0x7fff001fee75 = t272;
    *(uint8_t*)0x7fff001fee74 = t273;
    *(uint8_t*)0x7fff001fee73 = t274;
    *(uint8_t*)0x7fff001fee72 = t275;
    *(uint8_t*)0x7fff001fee71 = t276;
    *(uint64_t*)0x7fff001fee70 = v6249;

    // 0x1417eef96: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5910;

    // 0x1417eef9b: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xbb;
    *(uint8_t*)0x7fff001fef36 = 0x7b;
    *(uint8_t*)0x7fff001fef35 = 0xa0;
    *(uint8_t*)0x7fff001fef34 = 0xad;
    *(uint8_t*)0x7fff001fef33 = 0xc3;
    *(uint8_t*)0x7fff001fef32 = 0x7b;
    *(uint8_t*)0x7fff001fef31 = 0xaa;
    *(uint64_t*)0x7fff001fef30 = v6081;

    // 0x1417eefa3: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t277;
    *(uint8_t*)0x7fff001fef46 = t278;
    *(uint8_t*)0x7fff001fef45 = t279;
    *(uint8_t*)0x7fff001fef44 = t280;
    *(uint8_t*)0x7fff001fef43 = t281;
    *(uint8_t*)0x7fff001fef42 = t282;
    *(uint8_t*)0x7fff001fef41 = t283;
    *(uint64_t*)0x7fff001fef40 = v6121;

    // 0x1417eefaf: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t284;
    *(uint8_t*)0x7fff001fef96 = t285;
    *(uint8_t*)0x7fff001fef95 = t286;
    *(uint8_t*)0x7fff001fef94 = t287;
    *(uint8_t*)0x7fff001fef93 = t288;
    *(uint8_t*)0x7fff001fef92 = t289;
    *(uint8_t*)0x7fff001fef91 = t290;
    *(uint64_t*)0x7fff001fef90 = v6113;

    // 0x1417eeff7: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t291;
    *(uint8_t*)0x7fff001fef9e = t292;
    *(uint8_t*)0x7fff001fef9d = t293;
    *(uint8_t*)0x7fff001fef9c = t294;
    *(uint8_t*)0x7fff001fef9b = t295;
    *(uint8_t*)0x7fff001fef9a = t296;
    *(uint8_t*)0x7fff001fef99 = t297;
    *(uint64_t*)0x7fff001fef98 = v6386;

    // 0x1417ef072: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t298;
    *(uint8_t*)0x7fff001fefb6 = t299;
    *(uint8_t*)0x7fff001fefb5 = t300;
    *(uint8_t*)0x7fff001fefb4 = t301;
    *(uint8_t*)0x7fff001fefb3 = t302;
    *(uint8_t*)0x7fff001fefb2 = t303;
    *(uint8_t*)0x7fff001fefb1 = t304;
    *(uint64_t*)0x7fff001fefb0 = v6552;

    // 0x1417ef0d5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x2b;
    *(uint8_t*)0x7fff001fefde = 0x73;
    *(uint8_t*)0x7fff001fefdd = 0xc2;
    *(uint8_t*)0x7fff001fefdc = 0x31;
    *(uint8_t*)0x7fff001fefdb = 0x47;
    *(uint8_t*)0x7fff001fefda = 0x89;
    *(uint8_t*)0x7fff001fefd9 = 0xd;
    *(uint64_t*)0x7fff001fefd8 = v6659;

    // 0x1403ce36b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x1403ce370;

    // 0x1403ce378: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe3;
    *(uint64_t*)0x7fff001feff8 = 0x1403ce37c;

    // 0xbb7ba0adc37bf154: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = 0x60;
```
