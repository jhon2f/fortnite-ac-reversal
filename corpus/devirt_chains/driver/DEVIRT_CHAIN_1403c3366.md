# Devirtualized pseudocode — chain driver_1403c3366

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c3366` |
| seed | `0xa2a989bc1f7343c0` |
| insns_emulated | `4000` |
| expected_insns | `922` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef746` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 884 |
| raw mem_writes | 7073 |
| stmts after lifting | 7957 |
| constant-only writes before fold | 7222 |
| constant-only writes after fold  | 7222 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 6622 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x600000000400
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef748
```

## CSE common sub-expressions

```
    t1 = (v3562 + v3405)
    t2 = (v3673 - v3665)
    t3 = (v3683 + v3675)
    t4 = (v3713 + v3665)
    t5 = concat(extract<63:8>(v3717), 0x0)
    t6 = (v5240 ^ v5236)
    t7 = (v5242 * v5236)
    t8 = (v5253 >> 0x3c)
    t9 = (v5262 >> 0x20)
   t10 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
   t11 = (v5271 ^ v5249)
   t12 = (v5288 * v5236)
   t13 = (v5301 ^ v5299)
   t14 = (v5303 * v5299)
   t15 = (v5314 >> 0x3c)
   t16 = (v5323 >> 0x20)
   t17 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t18 = (v5332 ^ v5310)
   t19 = (v5339 * v5299)
   t20 = (v5295 ^ v5346)
   t21 = (v5357 ^ v5350)
   t22 = (v5368 ^ v5366)
   t23 = (v5370 * v5366)
   t24 = (v5381 >> 0x3c)
   t25 = (v5390 >> 0x20)
   t26 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t27 = (v5399 ^ v5377)
   t28 = (v5406 * v5366)
   t29 = (v5413 ^ v5346)
   t30 = (v5426 ^ v5424)
   t31 = (v5428 * v5424)
   t32 = (v5439 >> 0x3c)
   t33 = (v5448 >> 0x20)
   t34 = (v5450 >> (zext<64>(extract<7:0>(v5441)) & 0x3f))
   t35 = (v5464 ^ v5417)
   t36 = (v5466 | v5359)
   t37 = (v5457 ^ v5435)
   t38 = (v5480 * v5424)
   t39 = (v5487 ^ v5346)
   t40 = (v5498 ^ v5491)
   t41 = (v5500 | v5473)
   t42 = concat(0x0, ((v5584 == 1) ? 0x1 : 0x0))
   t43 = (v5238 ^ v5590)
   t44 = (v5592 * v5590)
   t45 = (v5603 >> 0x3c)
   t46 = (v5612 >> 0x20)
   t47 = (v5614 >> (zext<64>(extract<7:0>(v5605)) & 0x3f))
   t48 = (v5621 ^ v5599)
   t49 = (v5635 * v5590)
   t50 = (v5642 ^ v5346)
   t51 = (v5646 - v4793)
   t52 = (v5685 + v5677)
   t53 = (v5773 * v5775)
   t54 = (v5781 * v5775)
   t55 = (v5809 - v5801)
   t56 = (v5797 + v5821)
   t57 = (v5787 - v5825)
   t58 = (v5849 - v5801)
   t59 = (v5856 - v5821)
   t60 = (v5880 + v5872)
   t61 = (v5777 - v5801)
   t62 = (v5783 - v5801)
   t63 = (v5801 + v5821)
   t64 = (v5890 - v5821)
   t65 = (v5898 - v5821)
   t66 = (v6227 & 0xffffffffffffff00)
   t67 = (v6236 | v6229)
   t68 = (v6260 | v6229)
   t69 = (v6269 * v6262)
   t70 = (v6293 - v6295)
   t71 = (v6271 - v6238)
   t72 = (v6382 - v6238)
   t73 = (v6384 - v6378)
   t74 = (v6415 + v6295)
   t75 = (v6404 + v6378)
   t76 = (v6473 + v6238)
   t77 = (v6578 & v6576)
   t78 = (v6566 & v6576)
   t79 = (v6555 >> 0x25)
   t80 = zext<?>(v6610)
   t81 = zext<?>(v6626)
   t82 = zext<?>(v6650)
   t83 = (v6651 << 0x25)
   t84 = (v6673 - v6666)
   t85 = (v6683 + v6666)
   t86 = (v6708 - v6745)
   t87 = (v6772 + v6764)
   t88 = (v6741 + v6782)
   t89 = (v6719 - v6786)
   t90 = concat(extract<63:8>(v7063), 0x0)
   t91 = (v7061 - v7067)
   t92 = (v7095 + v7067)
   t93 = (v7118 - v7120)
   t94 = (v7120 + v6782)
   t95 = (v7122 - v6782)
   t96 = extract<63:56>(v2048)
   t97 = extract<55:48>(v2048)
   t98 = extract<47:40>(v2048)
   t99 = extract<39:32>(v2048)
  t100 = extract<31:24>(v2048)
  t101 = extract<23:16>(v2048)
  t102 = extract<15:8>(v2048)
  t103 = extract<63:56>(v2050)
  t104 = extract<55:48>(v2050)
  t105 = extract<47:40>(v2050)
  t106 = extract<39:32>(v2050)
  t107 = extract<31:24>(v2050)
  t108 = extract<23:16>(v2050)
  t109 = extract<15:8>(v2050)
  t110 = extract<63:56>(v2054)
  t111 = extract<55:48>(v2054)
  t112 = extract<47:40>(v2054)
  t113 = extract<39:32>(v2054)
  t114 = extract<31:24>(v2054)
  t115 = extract<23:16>(v2054)
  t116 = extract<15:8>(v2054)
  t117 = extract<63:56>(v2058)
  t118 = extract<55:48>(v2058)
  t119 = extract<47:40>(v2058)
  t120 = extract<39:32>(v2058)
  t121 = extract<31:24>(v2058)
  t122 = extract<23:16>(v2058)
  t123 = extract<15:8>(v2058)
  t124 = extract<63:56>(v2056)
  t125 = extract<55:48>(v2056)
  t126 = extract<47:40>(v2056)
  t127 = extract<39:32>(v2056)
  t128 = extract<31:24>(v2056)
  t129 = extract<23:16>(v2056)
  t130 = extract<15:8>(v2056)
  t131 = extract<63:56>(v2051)
  t132 = extract<55:48>(v2051)
  t133 = extract<47:40>(v2051)
  t134 = extract<39:32>(v2051)
  t135 = extract<31:24>(v2051)
  t136 = extract<23:16>(v2051)
  t137 = extract<15:8>(v2051)
  t138 = extract<63:56>(v2053)
  t139 = extract<55:48>(v2053)
  t140 = extract<47:40>(v2053)
  t141 = extract<39:32>(v2053)
  t142 = extract<31:24>(v2053)
  t143 = extract<23:16>(v2053)
  t144 = extract<15:8>(v2053)
  t145 = extract<63:56>(v2055)
  t146 = extract<55:48>(v2055)
  t147 = extract<47:40>(v2055)
  t148 = extract<39:32>(v2055)
  t149 = extract<31:24>(v2055)
  t150 = extract<23:16>(v2055)
  t151 = extract<15:8>(v2055)
  t152 = extract<63:56>(v2057)
  t153 = extract<55:48>(v2057)
  t154 = extract<47:40>(v2057)
  t155 = extract<39:32>(v2057)
  t156 = extract<31:24>(v2057)
  t157 = extract<23:16>(v2057)
  t158 = extract<15:8>(v2057)
  t159 = extract<63:56>(v2403)
  t160 = extract<55:48>(v2403)
  t161 = extract<47:40>(v2403)
  t162 = extract<39:32>(v2403)
  t163 = extract<31:24>(v2403)
  t164 = extract<23:16>(v2403)
  t165 = extract<15:8>(v2403)
  t166 = extract<63:56>(v2059)
  t167 = extract<55:48>(v2059)
  t168 = extract<47:40>(v2059)
  t169 = extract<39:32>(v2059)
  t170 = extract<31:24>(v2059)
  t171 = extract<23:16>(v2059)
  t172 = extract<15:8>(v2059)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v3301)
  t181 = extract<55:48>(v3301)
  t182 = extract<47:40>(v3301)
  t183 = extract<39:32>(v3301)
  t184 = extract<31:24>(v3301)
  t185 = extract<23:16>(v3301)
  t186 = extract<15:8>(v3301)
  t187 = extract<63:56>(v3314)
  t188 = extract<55:48>(v3314)
  t189 = extract<47:40>(v3314)
  t190 = extract<39:32>(v3314)
  t191 = extract<31:24>(v3314)
  t192 = extract<23:16>(v3314)
  t193 = extract<15:8>(v3314)
  t194 = extract<63:56>(v3340)
  t195 = extract<55:48>(v3340)
  t196 = extract<47:40>(v3340)
  t197 = extract<39:32>(v3340)
  t198 = extract<31:24>(v3340)
  t199 = extract<23:16>(v3340)
  t200 = extract<15:8>(v3340)
  t201 = extract<63:56>(v3353)
  t202 = extract<55:48>(v3353)
  t203 = extract<47:40>(v3353)
  t204 = extract<39:32>(v3353)
  t205 = extract<31:24>(v3353)
  t206 = extract<23:16>(v3353)
  t207 = extract<15:8>(v3353)
  t208 = extract<63:56>(v3379)
  t209 = extract<55:48>(v3379)
  t210 = extract<47:40>(v3379)
  t211 = extract<39:32>(v3379)
  t212 = extract<31:24>(v3379)
  t213 = extract<23:16>(v3379)
  t214 = extract<15:8>(v3379)
  t215 = extract<63:56>(v3392)
  t216 = extract<55:48>(v3392)
  t217 = extract<47:40>(v3392)
  t218 = extract<39:32>(v3392)
  t219 = extract<31:24>(v3392)
  t220 = extract<23:16>(v3392)
  t221 = extract<15:8>(v3392)
  t222 = extract<63:56>(v3405)
  t223 = extract<55:48>(v3405)
  t224 = extract<47:40>(v3405)
  t225 = extract<39:32>(v3405)
  t226 = extract<31:24>(v3405)
  t227 = extract<23:16>(v3405)
  t228 = extract<15:8>(v3405)
  t229 = extract<63:56>(v3418)
  t230 = extract<55:48>(v3418)
  t231 = extract<47:40>(v3418)
  t232 = extract<39:32>(v3418)
  t233 = extract<31:24>(v3418)
  t234 = extract<23:16>(v3418)
  t235 = extract<15:8>(v3418)
  t236 = extract<63:56>(v3431)
  t237 = extract<55:48>(v3431)
  t238 = extract<47:40>(v3431)
  t239 = extract<39:32>(v3431)
  t240 = extract<31:24>(v3431)
  t241 = extract<23:16>(v3431)
  t242 = extract<15:8>(v3431)
  t243 = extract<63:56>(v3444)
  t244 = extract<55:48>(v3444)
  t245 = extract<47:40>(v3444)
  t246 = extract<39:32>(v3444)
  t247 = extract<31:24>(v3444)
  t248 = extract<23:16>(v3444)
  t249 = extract<15:8>(v3444)
  t250 = extract<63:56>(v6036)
  t251 = extract<55:48>(v6036)
  t252 = extract<47:40>(v6036)
  t253 = extract<39:32>(v6036)
  t254 = extract<31:24>(v6036)
  t255 = extract<23:16>(v6036)
  t256 = extract<15:8>(v6036)
  t257 = extract<63:56>(v6419)
  t258 = extract<55:48>(v6419)
  t259 = extract<47:40>(v6419)
  t260 = extract<39:32>(v6419)
  t261 = extract<31:24>(v6419)
  t262 = extract<23:16>(v6419)
  t263 = extract<15:8>(v6419)
  t264 = extract<63:56>(v6481)
  t265 = extract<55:48>(v6481)
  t266 = extract<47:40>(v6481)
  t267 = extract<39:32>(v6481)
  t268 = extract<31:24>(v6481)
  t269 = extract<23:16>(v6481)
  t270 = extract<15:8>(v6481)
  t271 = extract<31:0>(v6601)
  t272 = (v6587 - v6580)
  t273 = (extract<31:0>(v6601) + zext<?>(v6620))
  t274 = (v6626 - (v6610 + zext<?>(v6644)))
  t275 = extract<63:56>(v6687)
  t276 = extract<55:48>(v6687)
  t277 = extract<47:40>(v6687)
  t278 = extract<39:32>(v6687)
  t279 = extract<31:24>(v6687)
  t280 = extract<23:16>(v6687)
  t281 = extract<15:8>(v6687)
  t282 = extract<63:56>(v6745)
  t283 = extract<55:48>(v6745)
  t284 = extract<47:40>(v6745)
  t285 = extract<39:32>(v6745)
  t286 = extract<31:24>(v6745)
  t287 = extract<23:16>(v6745)
  t288 = extract<15:8>(v6745)
  t289 = extract<63:56>(v6794)
  t290 = extract<55:48>(v6794)
  t291 = extract<47:40>(v6794)
  t292 = extract<39:32>(v6794)
  t293 = extract<31:24>(v6794)
  t294 = extract<23:16>(v6794)
  t295 = extract<15:8>(v6794)
  t296 = extract<63:56>(v7099)
  t297 = extract<55:48>(v7099)
  t298 = extract<47:40>(v7099)
  t299 = extract<39:32>(v7099)
  t300 = extract<31:24>(v7099)
  t301 = extract<23:16>(v7099)
  t302 = extract<15:8>(v7099)
  t303 = extract<63:56>(v7205)
  t304 = extract<55:48>(v7205)
  t305 = extract<47:40>(v7205)
  t306 = extract<39:32>(v7205)
  t307 = extract<31:24>(v7205)
  t308 = extract<23:16>(v7205)
  t309 = extract<15:8>(v7205)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f71bce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14174f5dd: mov rbp, rsp
    rbp = v2770;

    // 0x14174f5e7: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14174f5ef: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14174f5f7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14174f613: mov rax, r14
    rax = v2807;

    // 0x14174f630: mov r9, r13
    r9 = v2794;

    // 0x14174f633: xor r9, rdi
    r9 = v2829;

    // 0x14174f63a: mov rcx, r9
    rcx = v2840;

    // 0x14174f641: mov r8, r9
    r8 = v2840;

    // 0x14174f658: mov r11, r13
    r11 = v2794;

    // 0x14174f65b: xor r11, r9
    r11 = v2876;

    // 0x14174f662: mov rcx, r11
    rcx = v2887;

    // 0x14174f669: mov rbx, r11
    rbx = v2887;

    // 0x14174f6a1: mov r11, r13
    r11 = v2794;

    // 0x14174f6a4: xor r11, rdi
    r11 = v2967;

    // 0x14174f6ab: mov rcx, r11
    rcx = v2978;

    // 0x14174f6b2: mov rbx, r11
    rbx = v2978;

    // 0x14174f6e6: or rcx, r9
    rcx = v2947;

    // 0x14174f6f7: mov r11, r13
    r11 = v2794;

    // 0x14174f6fa: xor r11, r9
    r11 = v3081;

    // 0x14174f701: mov rcx, r11
    rcx = v3092;

    // 0x14174f708: mov rbx, r11
    rbx = v3092;

    // 0x14174f745: imul r11, rcx
    r11 = v3180;

    // 0x14174f749: mov rbx, rcx
    rbx = v3173;

    // 0x14174f778: mov rcx, r8
    rcx = v3221;

    // 0x14174f78a: imul rsi, r9
    rsi = v3241;

    // 0x14174f795: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14174f7a0: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14174f7a9: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14174f7be: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14174f7ca: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14174f7d9: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14174f7e5: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14174f7f4: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14174f803: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x14174f812: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14174f821: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14174f830: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14174f86e: imul rax, rbx
    rax = v3491;

    // 0x14174f878: mov r12, r15
    r12 = v2792;

    // 0x14174f885: imul rsi, r9
    rsi = v3511;

    // 0x14174f8e6: mov rsi, rdx
    rsi = v3650;

    // 0x14174f8f0: add rcx, r11
    rcx = t1;

    // 0x14174f8f3: mov rdx, r8
    rdx = v3221;

    // 0x14174f8f6: sub rdx, rcx
    rdx = t2;

    // 0x14174f903: add rax, rdx
    rax = t3;

    // 0x14174f906: mov rdx, rsi
    rdx = v3652;

    // 0x14174f909: or rdx, rdi
    rdx = v3693;

    // 0x14174f913: imul rax, rdx
    rax = v3685;

    // 0x14174f917: add rax, rcx
    rax = t4;

    // 0x14174f924: mov al, byte ptr [rcx + rax]
    rax = t5;

    // 0x14174f941: mov r11, qword ptr [rbp - 0x80]
    r11 = v3366;

    // 0x14174f94e: imul r14, rbx
    r14 = v3762;

    // 0x14174f952: mov r15, rbx
    r15 = v3186;

    // 0x14174f979: imul rdx, r9
    rdx = v3814;

    // 0x14174f98a: mov rbx, r10
    rbx = v2796;

    // 0x14174f9af: mov r10, qword ptr [rbp - 0x10]
    r10 = v3620;

    // 0x14174f9b7: sub r8, rsi
    r8 = v3879;

    // 0x14174f9ba: add r14, rsi
    r14 = v3895;

    // 0x14174f9c1: mov rcx, r13
    rcx = v2794;

    // 0x14174f9d2: mov rax, rcx
    rax = v3931;

    // 0x14174f9d8: mov rsi, rax
    rsi = v3942;

    // 0x14174f9db: add r14, r8
    r14 = v3917;

    // 0x14174fa0a: mov r8, rbx
    r8 = v3835;

    // 0x14174fa10: add rax, rsi
    rax = v3947;

    // 0x14174fa1f: lea rbx, [rax + rsi]
    rbx = v4012;

    // 0x14174fa30: add rsi, rsi
    rsi = v4018;

    // 0x14174fa33: mov rdi, rbx
    rdi = v4014;

    // 0x14174fa36: sub rbx, rsi
    rbx = v4014;

    // 0x14174fa39: mov rsi, rax
    rsi = v3996;

    // 0x14174fa4f: mov r11, rax
    r11 = v3996;

    // 0x14174fa87: mov rdi, rdx
    rdi = v4152;

    // 0x14174faa7: mov r12, r8
    r12 = v3987;

    // 0x14174faad: imul rsi, r9
    rsi = v4184;

    // 0x14174fad5: add rax, rcx
    rax = v4243;

    // 0x14174faf0: mov rdx, r13
    rdx = v2794;

    // 0x14174fafa: xor rdx, rax
    rdx = v4276;

    // 0x14174fb01: mov rcx, rdx
    rcx = v4298;

    // 0x14174fb08: mov rsi, rdx
    rsi = v4298;

    // 0x14174fb0f: shr rsi, cl
    rsi = v4313;

    // 0x14174fb1d: mov rbx, rsi
    rbx = v4338;

    // 0x14174fb31: mov r11, qword ptr [rbp - 0x30]
    r11 = v3327;

    // 0x14174fb35: mov rsi, r11
    rsi = v4360;

    // 0x14174fb3f: mov rcx, rsi
    rcx = v4371;

    // 0x14174fb46: mov rax, rsi
    rax = v4371;

    // 0x14174fb5d: mov r8, r11
    r8 = v4360;

    // 0x14174fb67: mov rcx, r8
    rcx = v4418;

    // 0x14174fb6e: mov rsi, r8
    rsi = v4418;

    // 0x14174fb90: mov rdi, r11
    rdi = v4360;

    // 0x14174fb93: mov r10, r11
    r10 = v4360;

    // 0x14174fb9d: mov rcx, rdi
    rcx = v4482;

    // 0x14174fba4: mov r8, rdi
    r8 = v4482;

    // 0x14174fbdf: mov rsi, r10
    rsi = v4473;

    // 0x14174fbe9: mov rcx, rsi
    rcx = v4565;

    // 0x14174fbf0: mov rdi, rsi
    rdi = v4565;

    // 0x14174fbf7: shr rdi, cl
    rdi = v4580;

    // 0x14174fc1e: imul rsi, r15
    rsi = v4623;

    // 0x14174fc3c: imul rdi, rdx
    rdi = v4657;

    // 0x14174fc48: mov r8, rdx
    r8 = v4683;

    // 0x14174fc55: mov r11, r10
    r11 = v4473;

    // 0x14174fc5f: mov rcx, r11
    rcx = v4698;

    // 0x14174fc66: mov rbx, r11
    rbx = v4698;

    // 0x14174fc98: add r10, rdi
    r10 = v4763;

    // 0x14174fcb3: mov rdi, rax
    rdi = v4803;

    // 0x14174fcb6: mov rbx, rax
    rbx = v4803;

    // 0x14174fcb9: xor rdi, rdx
    rdi = v4807;

    // 0x14174fcc0: mov rcx, rdi
    rcx = v4820;

    // 0x14174fcc7: mov rax, rdi
    rax = v4820;

    // 0x14174fcce: shr rax, cl
    rax = v4835;

    // 0x14174fcdb: mov r11, rbx
    r11 = v4811;

    // 0x14174fcde: mov r15, rbx
    r15 = v4811;

    // 0x14174fce1: xor r11, r9
    r11 = v4849;

    // 0x14174fce8: mov rcx, r11
    rcx = v4862;

    // 0x14174fcef: mov rbx, r11
    rbx = v4862;

    // 0x14174fd21: mov r9, r15
    r9 = v4853;

    // 0x14174fd24: xor r9, rdi
    r9 = v4929;

    // 0x14174fd2b: mov rcx, r9
    rcx = v4940;

    // 0x14174fd32: mov r11, r9
    r11 = v4940;

    // 0x14174fd56: mov r14, r12
    r14 = v4201;

    // 0x14174fd59: mov r8, qword ptr [rbp - 0x10]
    r8 = v3620;

    // 0x14174fd8f: mov rdi, r15
    rdi = v4853;

    // 0x14174fd92: xor rdi, rdx
    rdi = v5045;

    // 0x14174fd99: mov rcx, rdi
    rcx = v5067;

    // 0x14174fda0: mov r9, rdi
    r9 = v5067;

    // 0x14174fdc9: mov rsi, rdx
    rsi = v5138;

    // 0x14174fdd6: mov rdi, r15
    rdi = v4853;

    // 0x14174fdd9: xor rdi, rdx
    rdi = v5142;

    // 0x14174fde0: mov rcx, rdi
    rcx = v5153;

    // 0x14174fde7: mov r9, rdi
    r9 = v5153;

    // 0x14174fe07: sub r9, r12
    r9 = v5220;

    // 0x14174fe14: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3340;

    // 0x14174fe1b: mov rdi, r8
    rdi = v5238;

    // 0x14174fe1e: xor rdi, rax
    rdi = t6;

    // 0x14174fe21: imul rdi, rax
    rdi = t7;

    // 0x14174fe25: mov rcx, rdi
    rcx = v5249;

    // 0x14174fe28: shr rcx, 0x3c
    rcx = t8;

    // 0x14174fe2c: mov rdx, rdi
    rdx = v5249;

    // 0x14174fe2f: shr rdx, 0x20
    rdx = t9;

    // 0x14174fe33: shr rdx, cl
    rdx = t10;

    // 0x14174fe43: xor rdx, rdi
    rdx = t11;

    // 0x14174fe46: imul rdx, rax
    rdx = t12;

    // 0x14174fe54: mov rdi, r8
    rdi = v5238;

    // 0x14174fe57: xor rdi, rax
    rdi = t13;

    // 0x14174fe5a: imul rdi, rax
    rdi = t14;

    // 0x14174fe5e: mov rcx, rdi
    rcx = v5310;

    // 0x14174fe61: shr rcx, 0x3c
    rcx = t15;

    // 0x14174fe65: mov r15, rdi
    r15 = v5310;

    // 0x14174fe68: shr r15, 0x20
    r15 = t16;

    // 0x14174fe6c: shr r15, cl
    r15 = t17;

    // 0x14174fe6f: xor r15, rdi
    r15 = t18;

    // 0x14174fe72: imul r15, rax
    r15 = t19;

    // 0x14174fe76: xor rdx, r15
    rdx = t20;

    // 0x14174fe83: xor rax, rdx
    rax = t21;

    // 0x14174fe90: mov r9, r8
    r9 = v5238;

    // 0x14174fe93: xor r9, rdi
    r9 = t22;

    // 0x14174fe96: imul r9, rdi
    r9 = t23;

    // 0x14174fe9a: mov rcx, r9
    rcx = v5377;

    // 0x14174fe9d: shr rcx, 0x3c
    rcx = t24;

    // 0x14174fea1: mov rdx, r9
    rdx = v5377;

    // 0x14174fea4: shr rdx, 0x20
    rdx = t25;

    // 0x14174fea8: shr rdx, cl
    rdx = t26;

    // 0x14174feab: xor rdx, r9
    rdx = t27;

    // 0x14174feae: imul rdx, rdi
    rdx = t28;

    // 0x14174feb2: xor rdx, r15
    rdx = t29;

    // 0x14174febf: mov r9, r8
    r9 = v5238;

    // 0x14174fec2: xor r9, rdi
    r9 = t30;

    // 0x14174fec5: imul r9, rdi
    r9 = t31;

    // 0x14174fec9: mov rcx, r9
    rcx = v5435;

    // 0x14174fecc: shr rcx, 0x3c
    rcx = t32;

    // 0x14174fed0: mov r11, r9
    r11 = v5435;

    // 0x14174fed3: shr r11, 0x20
    r11 = t33;

    // 0x14174fed7: shr r11, cl
    r11 = t34;

    // 0x14174fee4: xor rcx, rdx
    rcx = t35;

    // 0x14174fee7: or rcx, rax
    rcx = t36;

    // 0x14174feea: xor r11, r9
    r11 = t37;

    // 0x14174feed: imul r11, rdi
    r11 = t38;

    // 0x14174fef1: xor r11, r15
    r11 = t39;

    // 0x14174fefe: xor rdx, r11
    rdx = t40;

    // 0x14174ff0e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3586;

    // 0x14174ff1e: add rax, r10
    rax = v4793;

    // 0x14174ff3b: or rdx, rcx
    rdx = t41;

    // 0x14174ff3e: sete dil
    rdi = t42;

    // 0x14174ff42: mov rbx, rdi
    rbx = v5586;

    // 0x14174ff4f: xor r8, rdx
    r8 = t43;

    // 0x14174ff52: imul r8, rdx
    r8 = t44;

    // 0x14174ff56: mov rcx, r8
    rcx = v5599;

    // 0x14174ff59: shr rcx, 0x3c
    rcx = t45;

    // 0x14174ff5d: mov rdi, r8
    rdi = v5599;

    // 0x14174ff60: shr rdi, 0x20
    rdi = t46;

    // 0x14174ff64: shr rdi, cl
    rdi = t47;

    // 0x14174ff69: xor rdi, r8
    rdi = t48;

    // 0x14174ff6c: imul rdi, rdx
    rdi = t49;

    // 0x14174ff70: xor rdi, r15
    rdi = t50;

    // 0x14174ff73: sub rdi, r10
    rdi = t51;

    // 0x14174ff76: sub rdi, r12
    rdi = v5653;

    // 0x14174ff79: sub rdi, r13
    rdi = v5661;

    // 0x14174ff7c: sub rdi, r9
    rdi = v5669;

    // 0x14174ff89: add rdx, rdi
    rdx = t52;

    // 0x14174ff93: add rax, r9
    rax = v5695;

    // 0x14174ffa3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3459;

    // 0x14174ffae: mov r13, rbx
    r13 = v5628;

    // 0x14174ffb5: add rax, rdx
    rax = v5703;

    // 0x14174ffc2: mov r9, qword ptr [rbp - 0x20]
    r9 = v3301;

    // 0x14174ffc6: imul rcx, r9
    rcx = t53;

    // 0x14174ffd4: imul r11, r9
    r11 = t54;

    // 0x14174ffd8: sub r9, rsi
    r9 = v5775;

    // 0x14174ffdb: mov rdx, r9
    rdx = v5787;

    // 0x14174ffde: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5795;

    // 0x14174ffe3: add rsi, rdx
    rsi = v5797;

    // 0x14174ffe6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3327;

    // 0x14174ffea: sub rdi, rsi
    rdi = t55;

    // 0x14174ffed: mov r12, qword ptr [rbp - 0x90]
    r12 = v4637;

    // 0x14174fff4: imul rdi, r12
    rdi = v5811;

    // 0x14174fff8: add rdx, rdi
    rdx = t56;

    // 0x14174fffb: sub r9, rdx
    r9 = t57;

    // 0x14174fffe: mov rbx, r9
    rbx = v5833;

    // 0x141750013: sub rdx, rsi
    rdx = t58;

    // 0x141750016: sub rdx, rdi
    rdx = t59;

    // 0x141750019: sub rdx, rbx
    rdx = v5864;

    // 0x141750026: add r15, rdx
    r15 = t60;

    // 0x141750029: sub rcx, rsi
    rcx = t61;

    // 0x14175002c: sub r11, rsi
    r11 = t62;

    // 0x14175002f: lea rdx, [rsi + rdi]
    rdx = t63;

    // 0x141750033: sub rcx, rdi
    rcx = t64;

    // 0x141750036: sub r11, rdi
    r11 = t65;

    // 0x141750039: mov r14, qword ptr [rbp - 0x18]
    r14 = v5019;

    // 0x141750041: sub rcx, rbx
    rcx = v5908;

    // 0x141750044: sub r11, rbx
    r11 = v5916;

    // 0x14175004b: sub rcx, r15
    rcx = v5930;

    // 0x14175004e: sub r11, r15
    r11 = v5938;

    // 0x141750051: add rdx, rsi
    rdx = v5906;

    // 0x141750054: sub r9, rsi
    r9 = v5833;

    // 0x141750057: mov r10, qword ptr [rbp - 0x50]
    r10 = v5184;

    // 0x14175005f: add rdx, rcx
    rdx = v5964;

    // 0x141750062: sub r11, rcx
    r11 = v5956;

    // 0x141750065: sub r9, rcx
    r9 = v5972;

    // 0x141750068: mov r8, qword ptr [rbp - 0x58]
    r8 = v5555;

    // 0x141750070: add rdx, r11
    rdx = v5986;

    // 0x141750073: sub r9, r11
    r9 = v6002;

    // 0x14175007a: add r9, rdx
    r9 = v6016;

    // 0x141750095: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x1417500aa: mov r13, qword ptr [rbp - 0x98]
    r13 = v2794;

    // 0x1417500b1: mov r9, r13
    r9 = v6099;

    // 0x1417500b4: xor r9, rax
    r9 = v6097;

    // 0x1417500bb: mov rcx, r9
    rcx = v6110;

    // 0x1417500c2: mov rdx, r9
    rdx = v6110;

    // 0x1417500d9: mov rsi, r13
    rsi = v6099;

    // 0x1417500dc: xor rsi, rdx
    rsi = v6146;

    // 0x1417500e3: mov rcx, rsi
    rcx = v6157;

    // 0x1417500ea: mov rdi, rsi
    rdi = v6157;

    // 0x1417500ff: mov rax, qword ptr [rbp - 0x60]
    rax = v4998;

    // 0x141750107: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3353;

    // 0x14175010e: mov rcx, rsi
    rcx = v6225;

    // 0x141750111: and rcx, 0xffffffffffffff00
    rcx = t66;

    // 0x14175011c: or r15, rcx
    r15 = t67;

    // 0x141750128: or rax, rcx
    rax = t68;

    // 0x141750135: imul r9, rax
    r9 = t69;

    // 0x141750139: mov rax, qword ptr [rbp - 0xe8]
    rax = v3156;

    // 0x141750140: or rax, qword ptr [rbp - 0xf8]
    rax = v3052;

    // 0x141750147: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2954;

    // 0x14175014b: or rdx, rax
    rdx = v6277;

    // 0x14175014e: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3314;

    // 0x141750155: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3431;

    // 0x14175015c: sub r11, rbx
    r11 = t70;

    // 0x14175015f: mov rax, r14
    rax = v5924;

    // 0x141750162: or rax, r12
    rax = v5819;

    // 0x141750165: mov r14, r12
    r14 = v5819;

    // 0x141750168: or rax, r8
    rax = v6307;

    // 0x14175016b: mov rcx, r10
    rcx = v5980;

    // 0x14175016e: or rcx, qword ptr [rbp - 0x10]
    rcx = v5628;

    // 0x141750172: or rdx, rax
    rdx = v6316;

    // 0x141750175: mov r8, qword ptr [rbp - 0x70]
    r8 = v4727;

    // 0x141750179: or rax, r8
    rax = v6316;

    // 0x14175017c: or rax, rcx
    rax = v6341;

    // 0x14175017f: mov r10, rcx
    r10 = v6325;

    // 0x141750186: sub r9, r15
    r9 = t71;

    // 0x141750189: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3186;

    // 0x14175018d: imul r9, rdi
    r9 = v6368;

    // 0x141750191: mov rcx, rsi
    rcx = v6225;

    // 0x141750194: sub rcx, r15
    rcx = t72;

    // 0x141750197: sub rcx, r9
    rcx = t73;

    // 0x14175019a: imul rcx, rax
    rcx = v6392;

    // 0x14175019e: mov rsi, rcx
    rsi = v6400;

    // 0x1417501a4: mov rcx, r11
    rcx = v6297;

    // 0x1417501a7: imul rcx, rax
    rcx = v6413;

    // 0x1417501ab: add rcx, rbx
    rcx = t74;

    // 0x1417501ae: mov r11, qword ptr [rbp - 0x38]
    r11 = v2673;

    // 0x1417501b6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3327;

    // 0x1417501ba: sub rcx, r13
    rcx = v6440;

    // 0x1417501bd: imul rcx, rax
    rcx = v6442;

    // 0x1417501c1: add rcx, r13
    rcx = v6450;

    // 0x1417501c8: add rsi, r9
    rsi = t75;

    // 0x1417501cb: add rsi, r15
    rsi = t76;

    // 0x1417501d5: mov rcx, rdx
    rcx = v6332;

    // 0x1417501d8: or rcx, r8
    rcx = v6500;

    // 0x1417501db: or rcx, r10
    rcx = v6502;

    // 0x1417501de: mov rdx, rcx
    rdx = v6509;

    // 0x1417501eb: imul rcx, rdx
    rcx = v6518;

    // 0x1417501fc: imul rdx, qword ptr [rbp - 0x80]
    rdx = v3366;

    // 0x141750208: mov r10, r11
    r10 = v6427;

    // 0x14175020b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3459;

    // 0x14175020f: mov rcx, r11
    rcx = v6551;

    // 0x141750212: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3418;

    // 0x141750219: or rcx, r15
    rcx = v6555;

    // 0x14175021c: lea rdx, [r11 + r15]
    rdx = v6555;

    // 0x141750220: mov rsi, rdx
    rsi = v6564;

    // 0x141750230: mov r9, r15
    r9 = v6555;

    // 0x141750233: and r9, rcx
    r9 = t77;

    // 0x141750236: and rsi, rcx
    rsi = t78;

    // 0x14175023d: shr r15, 0x25
    r15 = t79;

    // 0x141750244: or ebx, r15d
    rbx = t80;

    // 0x14175024a: adc r11d, r15d
    r11 = t81;

    // 0x141750253: sbb r11d, ebx
    r11 = t82;

    // 0x141750256: shl r11, 0x25
    r11 = t83;

    // 0x14175025a: or r11, rdx
    r11 = v6659;

    // 0x14175025d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3379;

    // 0x141750264: sub rcx, r11
    rcx = t84;

    // 0x141750267: imul rcx, rax
    rcx = v6675;

    // 0x14175026b: add rcx, r11
    rcx = t85;

    // 0x141750283: mov r11, qword ptr [rbp - 0x48]
    r11 = v3444;

    // 0x141750287: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3590;

    // 0x14175028b: sub r11, rdx
    r11 = v6715;

    // 0x141750298: mov rax, rdi
    rax = v6376;

    // 0x14175029b: imul r10, rdi
    r10 = v6727;

    // 0x1417502a9: imul r12, rdi
    r12 = v6735;

    // 0x1417502ad: imul rax, r11
    rax = v6719;

    // 0x1417502b1: add rdx, rax
    rdx = v6741;

    // 0x1417502b8: sub r15, rdx
    r15 = t86;

    // 0x1417502c5: add r9, r15
    r9 = t87;

    // 0x1417502c8: imul r9, r14
    r9 = v6774;

    // 0x1417502cc: add rax, r9
    rax = t88;

    // 0x1417502cf: sub r11, rax
    r11 = t89;

    // 0x1417502e5: mov rax, r8
    rax = v6339;

    // 0x1417502e8: or rdi, r8
    rdi = v6339;

    // 0x1417502ef: or rax, r14
    rax = v6314;

    // 0x1417502ff: imul r15, rax
    r15 = v6855;

    // 0x141750311: mov rcx, r13
    rcx = v6099;

    // 0x141750314: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4152;

    // 0x141750322: add r8, rdi
    r8 = v6875;

    // 0x141750336: mov rax, qword ptr [rbp - 0x18]
    rax = v5019;

    // 0x14175033e: sub r12, r14
    r12 = v6897;

    // 0x14175034e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5184;

    // 0x141750356: or rsi, rax
    rsi = v6909;

    // 0x141750359: mov rax, qword ptr [rbp - 0xb0]
    rax = v4853;

    // 0x14175036a: add r8, rax
    r8 = v6889;

    // 0x14175036d: sub rdx, rax
    rdx = v6960;

    // 0x141750370: add rax, rdi
    rax = v6885;

    // 0x141750373: sub rcx, rax
    rcx = v6877;

    // 0x141750376: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5555;

    // 0x14175037e: add r8, rdx
    r8 = v6968;

    // 0x141750381: sub rcx, rdx
    rcx = v6992;

    // 0x141750389: add rcx, r8
    rcx = v7006;

    // 0x14175038c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2673;

    // 0x14175039a: or rbx, qword ptr [rbp - 0x108]
    rbx = v3650;

    // 0x1417503a1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3392;

    // 0x1417503a8: mov rax, rcx
    rax = v7061;

    // 0x1417503ae: mov al, dl
    rax = t90;

    // 0x1417503b0: sub rcx, rax
    rcx = t91;

    // 0x1417503b3: or rbx, rdi
    rbx = v7054;

    // 0x1417503b6: mov r8, rdi
    r8 = v7000;

    // 0x1417503b9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6325;

    // 0x1417503bd: or rbx, rdi
    rbx = v7077;

    // 0x1417503c0: imul rbx, rcx
    rbx = v7069;

    // 0x1417503c4: add rbx, rax
    rbx = t92;

    // 0x1417503ce: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3405;

    // 0x1417503d5: mov rax, qword ptr [rbp - 0x40]
    rax = v6745;

    // 0x1417503d9: sub rdx, rax
    rdx = t93;

    // 0x1417503dc: add rax, r9
    rax = t94;

    // 0x1417503df: sub rdx, r9
    rdx = t95;

    // 0x1417503e2: sub rdx, r11
    rdx = v7138;

    // 0x1417503ea: add rax, r11
    rax = v7130;

    // 0x1417503ed: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6794;

    // 0x1417503f1: sub rcx, r11
    rcx = v7166;

    // 0x1417503f4: add rax, rdx
    rax = v7158;

    // 0x1417503f7: sub rcx, rdx
    rcx = v7168;

    // 0x1417503fa: mov rdx, rdi
    rdx = v7086;

    // 0x1417503fd: or rdx, r8
    rdx = v7084;

    // 0x141750404: add rcx, rax
    rcx = v7176;

    // 0x141750418: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4338;

    // 0x141750429: mov rdx, rcx
    rdx = v7236;

    // 0x14175043d: add rcx, rax
    rcx = v7248;

    // 0x141750447: sub r12, r13
    r12 = v6915;

    // 0x14175045b: sub r12, rax
    r12 = v7279;

    // 0x14175047a: add r10, r14
    r10 = v7331;

    // 0x14175047d: add r10, r13
    r10 = v7339;

    // 0x141750480: add r10, rax
    r10 = v7347;

    // 0x141750483: add r10, r12
    r10 = v7355;

    // 0x141750497: mov r12, rsi
    r12 = v7034;

    // 0x1417504a1: pop rbp
    rbp = v2057;

    // 0x1403d1e5b: mov rsp, r12
    rsp = v7389;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6036;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6419;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6454;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6481;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6687;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7026;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7099;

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
    rdx = v7205;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d1e6b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t96;
    *(uint8_t*)0x7fff001fee4e = t97;
    *(uint8_t*)0x7fff001fee4d = t98;
    *(uint8_t*)0x7fff001fee4c = t99;
    *(uint8_t*)0x7fff001fee4b = t100;
    *(uint8_t*)0x7fff001fee4a = t101;
    *(uint8_t*)0x7fff001fee49 = t102;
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
    *(uint8_t*)0x7fff001fee77 = t103;
    *(uint8_t*)0x7fff001fee76 = t104;
    *(uint8_t*)0x7fff001fee75 = t105;
    *(uint8_t*)0x7fff001fee74 = t106;
    *(uint8_t*)0x7fff001fee73 = t107;
    *(uint8_t*)0x7fff001fee72 = t108;
    *(uint8_t*)0x7fff001fee71 = t109;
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
    *(uint8_t*)0x7fff001fee97 = t110;
    *(uint8_t*)0x7fff001fee96 = t111;
    *(uint8_t*)0x7fff001fee95 = t112;
    *(uint8_t*)0x7fff001fee94 = t113;
    *(uint8_t*)0x7fff001fee93 = t114;
    *(uint8_t*)0x7fff001fee92 = t115;
    *(uint8_t*)0x7fff001fee91 = t116;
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
    *(uint8_t*)0x7fff001feecf = t117;
    *(uint8_t*)0x7fff001feece = t118;
    *(uint8_t*)0x7fff001feecd = t119;
    *(uint8_t*)0x7fff001feecc = t120;
    *(uint8_t*)0x7fff001feecb = t121;
    *(uint8_t*)0x7fff001feeca = t122;
    *(uint8_t*)0x7fff001feec9 = t123;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t124;
    *(uint8_t*)0x7fff001fee26 = t125;
    *(uint8_t*)0x7fff001fee25 = t126;
    *(uint8_t*)0x7fff001fee24 = t127;
    *(uint8_t*)0x7fff001fee23 = t128;
    *(uint8_t*)0x7fff001fee22 = t129;
    *(uint8_t*)0x7fff001fee21 = t130;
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
    *(uint8_t*)0x7fff001fef2f = t131;
    *(uint8_t*)0x7fff001fef2e = t132;
    *(uint8_t*)0x7fff001fef2d = t133;
    *(uint8_t*)0x7fff001fef2c = t134;
    *(uint8_t*)0x7fff001fef2b = t135;
    *(uint8_t*)0x7fff001fef2a = t136;
    *(uint8_t*)0x7fff001fef29 = t137;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t138;
    *(uint8_t*)0x7fff001fef3e = t139;
    *(uint8_t*)0x7fff001fef3d = t140;
    *(uint8_t*)0x7fff001fef3c = t141;
    *(uint8_t*)0x7fff001fef3b = t142;
    *(uint8_t*)0x7fff001fef3a = t143;
    *(uint8_t*)0x7fff001fef39 = t144;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t145;
    *(uint8_t*)0x7fff001fef46 = t146;
    *(uint8_t*)0x7fff001fef45 = t147;
    *(uint8_t*)0x7fff001fef44 = t148;
    *(uint8_t*)0x7fff001fef43 = t149;
    *(uint8_t*)0x7fff001fef42 = t150;
    *(uint8_t*)0x7fff001fef41 = t151;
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
    *(uint8_t*)0x7fff001fef67 = t152;
    *(uint8_t*)0x7fff001fef66 = t153;
    *(uint8_t*)0x7fff001fef65 = t154;
    *(uint8_t*)0x7fff001fef64 = t155;
    *(uint8_t*)0x7fff001fef63 = t156;
    *(uint8_t*)0x7fff001fef62 = t157;
    *(uint8_t*)0x7fff001fef61 = t158;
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
    *(uint8_t*)0x7fff001fef97 = t159;
    *(uint8_t*)0x7fff001fef96 = t160;
    *(uint8_t*)0x7fff001fef95 = t161;
    *(uint8_t*)0x7fff001fef94 = t162;
    *(uint8_t*)0x7fff001fef93 = t163;
    *(uint8_t*)0x7fff001fef92 = t164;
    *(uint8_t*)0x7fff001fef91 = t165;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t166;
    *(uint8_t*)0x7fff001fef9e = t167;
    *(uint8_t*)0x7fff001fef9d = t168;
    *(uint8_t*)0x7fff001fef9c = t169;
    *(uint8_t*)0x7fff001fef9b = t170;
    *(uint8_t*)0x7fff001fef9a = t171;
    *(uint8_t*)0x7fff001fef99 = t172;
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
    *(uint8_t*)0x7fff001fefb7 = t173;
    *(uint8_t*)0x7fff001fefb6 = t174;
    *(uint8_t*)0x7fff001fefb5 = t175;
    *(uint8_t*)0x7fff001fefb4 = t176;
    *(uint8_t*)0x7fff001fefb3 = t177;
    *(uint8_t*)0x7fff001fefb2 = t178;
    *(uint8_t*)0x7fff001fefb1 = t179;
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

    // 0x1403c337d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f71bdf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f71bf0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14174f5dc: push rbp
    *(uint8_t*)0x7fff001fee37 = t152;
    *(uint8_t*)0x7fff001fee36 = t153;
    *(uint8_t*)0x7fff001fee35 = t154;
    *(uint8_t*)0x7fff001fee34 = t155;
    *(uint8_t*)0x7fff001fee33 = t156;
    *(uint8_t*)0x7fff001fee32 = t157;
    *(uint8_t*)0x7fff001fee31 = t158;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14174f693: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2954;

    // 0x14174f6c6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x14174f6dd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3052;

    // 0x14174f729: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14174f730: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3156;

    // 0x14174f756: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x85c144791a9ddcf;

    // 0x14174f759: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14174f76a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x85c144791a9ddd0;

    // 0x14174f791: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x14174f799: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x9d;
    *(uint8_t*)0x7fff001fedae = 0x87;
    *(uint8_t*)0x7fff001fedad = 0xbf;
    *(uint8_t*)0x7fff001fedac = 0xd0;
    *(uint8_t*)0x7fff001fedab = 0x31;
    *(uint8_t*)0x7fff001fedaa = 0x8e;
    *(uint8_t*)0x7fff001feda9 = 0x62;
    *(uint64_t*)0x7fff001feda8 = v3288;

    // 0x14174f7a5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t180;
    *(uint8_t*)0x7fff001fee16 = t181;
    *(uint8_t*)0x7fff001fee15 = t182;
    *(uint8_t*)0x7fff001fee14 = t183;
    *(uint8_t*)0x7fff001fee13 = t184;
    *(uint8_t*)0x7fff001fee12 = t185;
    *(uint8_t*)0x7fff001fee11 = t186;
    *(uint64_t*)0x7fff001fee10 = v3301;

    // 0x14174f7ae: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t187;
    *(uint8_t*)0x7fff001fed5e = t188;
    *(uint8_t*)0x7fff001fed5d = t189;
    *(uint8_t*)0x7fff001fed5c = t190;
    *(uint8_t*)0x7fff001fed5b = t191;
    *(uint8_t*)0x7fff001fed5a = t192;
    *(uint8_t*)0x7fff001fed59 = t193;
    *(uint64_t*)0x7fff001fed58 = v3314;

    // 0x14174f7ba: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v3327;

    // 0x14174f7c3: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t194;
    *(uint8_t*)0x7fff001fed8e = t195;
    *(uint8_t*)0x7fff001fed8d = t196;
    *(uint8_t*)0x7fff001fed8c = t197;
    *(uint8_t*)0x7fff001fed8b = t198;
    *(uint8_t*)0x7fff001fed8a = t199;
    *(uint8_t*)0x7fff001fed89 = t200;
    *(uint64_t*)0x7fff001fed88 = v3340;

    // 0x14174f7d2: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t201;
    *(uint8_t*)0x7fff001fed6e = t202;
    *(uint8_t*)0x7fff001fed6d = t203;
    *(uint8_t*)0x7fff001fed6c = t204;
    *(uint8_t*)0x7fff001fed6b = t205;
    *(uint8_t*)0x7fff001fed6a = t206;
    *(uint8_t*)0x7fff001fed69 = t207;
    *(uint64_t*)0x7fff001fed68 = v3353;

    // 0x14174f7e1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3366;

    // 0x14174f7ed: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t208;
    *(uint8_t*)0x7fff001fed36 = t209;
    *(uint8_t*)0x7fff001fed35 = t210;
    *(uint8_t*)0x7fff001fed34 = t211;
    *(uint8_t*)0x7fff001fed33 = t212;
    *(uint8_t*)0x7fff001fed32 = t213;
    *(uint8_t*)0x7fff001fed31 = t214;
    *(uint64_t*)0x7fff001fed30 = v3379;

    // 0x14174f7fc: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t215;
    *(uint8_t*)0x7fff001fed1e = t216;
    *(uint8_t*)0x7fff001fed1d = t217;
    *(uint8_t*)0x7fff001fed1c = t218;
    *(uint8_t*)0x7fff001fed1b = t219;
    *(uint8_t*)0x7fff001fed1a = t220;
    *(uint8_t*)0x7fff001fed19 = t221;
    *(uint64_t*)0x7fff001fed18 = v3392;

    // 0x14174f80b: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t222;
    *(uint8_t*)0x7fff001fed26 = t223;
    *(uint8_t*)0x7fff001fed25 = t224;
    *(uint8_t*)0x7fff001fed24 = t225;
    *(uint8_t*)0x7fff001fed23 = t226;
    *(uint8_t*)0x7fff001fed22 = t227;
    *(uint8_t*)0x7fff001fed21 = t228;
    *(uint64_t*)0x7fff001fed20 = v3405;

    // 0x14174f81a: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t229;
    *(uint8_t*)0x7fff001fed46 = t230;
    *(uint8_t*)0x7fff001fed45 = t231;
    *(uint8_t*)0x7fff001fed44 = t232;
    *(uint8_t*)0x7fff001fed43 = t233;
    *(uint8_t*)0x7fff001fed42 = t234;
    *(uint8_t*)0x7fff001fed41 = t235;
    *(uint64_t*)0x7fff001fed40 = v3418;

    // 0x14174f829: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t236;
    *(uint8_t*)0x7fff001fed66 = t237;
    *(uint8_t*)0x7fff001fed65 = t238;
    *(uint8_t*)0x7fff001fed64 = t239;
    *(uint8_t*)0x7fff001fed63 = t240;
    *(uint8_t*)0x7fff001fed62 = t241;
    *(uint8_t*)0x7fff001fed61 = t242;
    *(uint64_t*)0x7fff001fed60 = v3431;

    // 0x14174f838: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t243;
    *(uint8_t*)0x7fff001fedee = t244;
    *(uint8_t*)0x7fff001feded = t245;
    *(uint8_t*)0x7fff001fedec = t246;
    *(uint8_t*)0x7fff001fedeb = t247;
    *(uint8_t*)0x7fff001fedea = t248;
    *(uint8_t*)0x7fff001fede9 = t249;
    *(uint64_t*)0x7fff001fede8 = v3444;

    // 0x14174f84a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3459;

    // 0x14174f87b: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x14174f8a5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb9c0188389c55702;

    // 0x14174f8ba: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3590;

    // 0x14174f8ca: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdc176badeeb9b4d4;

    // 0x14174f8d0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3620;

    // 0x14174f8e0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdc176badeeb9b4d3;

    // 0x14174f8e9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3650;

    // 0x14174f90c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3586;

    // 0x14174f927: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14174f955: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3186;

    // 0x14174fa61: cmp rdi, r11
    *(bytes<0>*)<sym> = v4077;

    // 0x14174fa6a: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14174fa7c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x45;
    *(uint8_t*)0x7fff001fed76 = 0x8b;
    *(uint8_t*)0x7fff001fed75 = 0x65;
    *(uint8_t*)0x7fff001fed74 = 0xc3;
    *(uint8_t*)0x7fff001fed73 = 0x4;
    *(uint8_t*)0x7fff001fed72 = 0x6e;
    *(uint8_t*)0x7fff001fed71 = 0xdf;
    *(uint64_t*)0x7fff001fed70 = v4152;

    // 0x14174fae2: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v4255;

    // 0x14174faf3: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x14174fb20: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xa4;
    *(uint8_t*)0x7fff001fed7e = 0x90;
    *(uint8_t*)0x7fff001fed7d = 0x4a;
    *(uint8_t*)0x7fff001fed7c = 0x3c;
    *(uint8_t*)0x7fff001fed7b = 0xb7;
    *(uint8_t*)0x7fff001fed7a = 0xb9;
    *(uint8_t*)0x7fff001fed79 = 0x3c;
    *(uint64_t*)0x7fff001fed78 = v4338;

    // 0x14174fc28: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4637;

    // 0x14174fc73: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4727;

    // 0x14174fd70: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5019;

    // 0x14174fd88: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4853;

    // 0x14174fdc3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3387a91593a65190;

    // 0x14174fdf6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5184;

    // 0x14174ff0b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xf8;

    // 0x14174ff31: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5555;

    // 0x14174ff96: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x42;
    *(uint8_t*)0x7fff001fedd6 = 0xf6;
    *(uint8_t*)0x7fff001fedd5 = 0x28;
    *(uint8_t*)0x7fff001fedd4 = 0xe7;
    *(uint8_t*)0x7fff001fedd3 = 0x50;
    *(uint8_t*)0x7fff001fedd2 = 0x41;
    *(uint8_t*)0x7fff001fedd1 = 0x1e;
    *(uint64_t*)0x7fff001fedd0 = v4998;

    // 0x14174ffb1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5628;

    // 0x141750091: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x11;
    *(uint8_t*)0x7fff001fee16 = 0xcb;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0xd7;
    *(uint8_t*)0x7fff001fee13 = 0x5;
    *(uint8_t*)0x7fff001fee12 = 0xdd;
    *(uint8_t*)0x7fff001fee11 = 0x91;
    *(uint64_t*)0x7fff001fee10 = v6054;

    // 0x141750099: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x11;
    *(uint8_t*)0x7fff001fee46 = 0xcb;
    *(uint8_t*)0x7fff001fee45 = 0x60;
    *(uint8_t*)0x7fff001fee44 = 0xd7;
    *(uint8_t*)0x7fff001fee43 = 0x5;
    *(uint8_t*)0x7fff001fee42 = 0xdd;
    *(uint8_t*)0x7fff001fee41 = 0x91;
    *(uint64_t*)0x7fff001fee40 = v6054;

    // 0x14175009c: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
    *(uint64_t*)0x7fff001fee48 = v6036;

    // 0x141750182: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6325;

    // 0x1417501b2: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
    *(uint64_t*)0x7fff001fee70 = v6419;

    // 0x1417501c4: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6454;

    // 0x1417501ce: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
    *(uint64_t*)0x7fff001feec8 = v6481;

    // 0x141750201: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6534;

    // 0x141750244: or ebx, r15d
    *(bytes<0>*)<sym> = t271;

    // 0x141750247: cmp rsi, r9
    *(bytes<0>*)<sym> = t272;

    // 0x14175024a: adc r11d, r15d
    *(bytes<0>*)<sym> = t273;

    // 0x141750250: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6587;

    // 0x141750253: sbb r11d, ebx
    *(bytes<0>*)<sym> = t274;

    // 0x14175026e: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v6687;

    // 0x1417502b4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t282;
    *(uint8_t*)0x7fff001fedf6 = t283;
    *(uint8_t*)0x7fff001fedf5 = t284;
    *(uint8_t*)0x7fff001fedf4 = t285;
    *(uint8_t*)0x7fff001fedf3 = t286;
    *(uint8_t*)0x7fff001fedf2 = t287;
    *(uint8_t*)0x7fff001fedf1 = t288;
    *(uint64_t*)0x7fff001fedf0 = v6745;

    // 0x1417502d2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t289;
    *(uint8_t*)0x7fff001fedee = t290;
    *(uint8_t*)0x7fff001feded = t291;
    *(uint8_t*)0x7fff001fedec = t292;
    *(uint8_t*)0x7fff001fedeb = t293;
    *(uint8_t*)0x7fff001fedea = t294;
    *(uint8_t*)0x7fff001fede9 = t295;
    *(uint64_t*)0x7fff001fede8 = v6794;

    // 0x141750390: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v7026;

    // 0x1417503c7: mov qword ptr [rsi + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
    *(uint64_t*)0x7fff001fef40 = v7099;

    // 0x141750407: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t303;
    *(uint8_t*)0x7fff001fefb6 = t304;
    *(uint8_t*)0x7fff001fefb5 = t305;
    *(uint8_t*)0x7fff001fefb4 = t306;
    *(uint8_t*)0x7fff001fefb3 = t307;
    *(uint8_t*)0x7fff001fefb2 = t308;
    *(uint8_t*)0x7fff001fefb1 = t309;
    *(uint64_t*)0x7fff001fefb0 = v7205;

    // 0x141750440: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x63;
    *(uint8_t*)0x7fff001fefde = 0x48;
    *(uint8_t*)0x7fff001fefdd = 0x18;
    *(uint8_t*)0x7fff001fefdc = 0xe9;
    *(uint8_t*)0x7fff001fefdb = 0x62;
    *(uint8_t*)0x7fff001fefda = 0xfe;
    *(uint8_t*)0x7fff001fefd9 = 0xcb;
    *(uint64_t*)0x7fff001fefd8 = v7260;

    // 0x1403d1e5e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x1403d1e63;

    // 0x1403d1e6b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x1403d1e6f;

    // 0x458b65c3046ef746: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0xe6;
```
