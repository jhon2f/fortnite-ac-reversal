# Devirtualized pseudocode — chain driver_1403e3798

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e3798` |
| seed | `0xb0933131793f0c8a` |
| insns_emulated | `4000` |
| expected_insns | `4368` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141b85fe3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3360 |
| raw mem_writes | 3446 |
| stmts after lifting | 6806 |
| constant-only writes before fold | 5790 |
| constant-only writes after fold  | 5790 |
| byte-stores coalesced | 394 |
| stmts killed by DCE | 4486 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x3cb10a94
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feb08
   rip = 0x141b85fe9
```

## CSE common sub-expressions

```
    t1 = (v9684 ^ v9680)
    t2 = (v9686 * v9680)
    t3 = (v9697 >> 0x3c)
    t4 = (v9706 >> 0x20)
    t5 = (v9708 >> (zext<64>(extract<7:0>(v9699)) & 0x3f))
    t6 = (v9715 ^ v9693)
    t7 = (v9744 * v9680)
    t8 = (v9757 ^ v9755)
    t9 = (v9759 * v9755)
   t10 = (v9770 >> 0x3c)
   t11 = (v9779 >> 0x20)
   t12 = (v9781 >> (zext<64>(extract<7:0>(v9772)) & 0x3f))
   t13 = (v9788 ^ v9766)
   t14 = (v9795 * v9755)
   t15 = (v9802 ^ v9751)
   t16 = (v9815 ^ v9813)
   t17 = (v9817 * v9813)
   t18 = (v9828 >> 0x3c)
   t19 = (v9837 >> 0x20)
   t20 = (v9839 >> (zext<64>(extract<7:0>(v9830)) & 0x3f))
   t21 = (v9853 ^ v9806)
   t22 = (v9846 ^ v9824)
   t23 = (v9862 * v9813)
   t24 = (v9869 ^ v9751)
   t25 = (v9880 ^ v9873)
   t26 = (v9882 | v9855)
   t27 = concat(0x0, ((v9915 == 1) ? 0x1 : 0x0))
   t28 = (v9921 ^ v9919)
   t29 = (v9923 * v9919)
   t30 = (v9934 >> 0x3c)
   t31 = (v9943 >> 0x20)
   t32 = (v9945 >> (zext<64>(extract<7:0>(v9936)) & 0x3f))
   t33 = (v9952 ^ v9930)
   t34 = (v9959 * v9919)
   t35 = (v9966 ^ v9751)
   t36 = concat(0x0, ((v9992 == 1) ? 0x1 : 0x0))
   t37 = (v10000 ^ v9998)
   t38 = (v10002 * v9998)
   t39 = (v10013 >> 0x3c)
   t40 = (v10022 >> 0x20)
   t41 = (v10024 >> (zext<64>(extract<7:0>(v10015)) & 0x3f))
   t42 = zext<?>(v10038)
   t43 = (v10031 ^ v10009)
   t44 = (v10057 * v9998)
   t45 = (v10064 ^ v9751)
   t46 = (v10086 - v9899)
   t47 = (v10096 + v10088)
   t48 = (v10098 * v10039)
   t49 = (v10106 + v9899)
   t50 = (v10237 - v10110)
   t51 = (v10273 - v10271)
   t52 = (v10585 - v10110)
   t53 = (v10662 + v10614)
   t54 = (v10705 - v10110)
   t55 = (v10779 + v10731)
   t56 = (v11144 - v10110)
   t57 = (v11188 + v11180)
   t58 = (v10271 + v2792)
   t59 = (v11230 + v11222)
   t60 = (v11274 & v11276)
   t61 = (v11278 + v11278)
   t62 = (v11276 + v11293)
   t63 = (v11295 - v11285)
   t64 = (v11297 & v11307)
   t65 = (v11316 >> 0x2a)
   t66 = (v11276 >> 0x29)
   t67 = zext<?>(v11332)
   t68 = zext<?>(v11348)
   t69 = (v11299 & v11307)
   t70 = zext<?>(v11372)
   t71 = zext<?>(v11381)
   t72 = (v11382 << 0x2a)
   t73 = (v11390 | v11357)
   t74 = (v11404 - v11397)
   t75 = (v11459 | v9421)
   t76 = (v11477 * v11406)
   t77 = (v11484 + v11397)
   t78 = -(v11509)
   t79 = (v13194 * v13196)
   t80 = (v13196 * v13202)
   t81 = -(v13315)
   t82 = -(v13333)
   t83 = (v13438 * v13440)
   t84 = -(v13905)
   t85 = (v14136 + v13946)
   t86 = extract<63:56>(v2048)
   t87 = extract<55:48>(v2048)
   t88 = extract<47:40>(v2048)
   t89 = extract<39:32>(v2048)
   t90 = extract<31:24>(v2048)
   t91 = extract<23:16>(v2048)
   t92 = extract<15:8>(v2048)
   t93 = extract<63:56>(v2050)
   t94 = extract<55:48>(v2050)
   t95 = extract<47:40>(v2050)
   t96 = extract<39:32>(v2050)
   t97 = extract<31:24>(v2050)
   t98 = extract<23:16>(v2050)
   t99 = extract<15:8>(v2050)
  t100 = extract<63:56>(v2054)
  t101 = extract<55:48>(v2054)
  t102 = extract<47:40>(v2054)
  t103 = extract<39:32>(v2054)
  t104 = extract<31:24>(v2054)
  t105 = extract<23:16>(v2054)
  t106 = extract<15:8>(v2054)
  t107 = extract<63:56>(v2058)
  t108 = extract<55:48>(v2058)
  t109 = extract<47:40>(v2058)
  t110 = extract<39:32>(v2058)
  t111 = extract<31:24>(v2058)
  t112 = extract<23:16>(v2058)
  t113 = extract<15:8>(v2058)
  t114 = extract<63:56>(v2056)
  t115 = extract<55:48>(v2056)
  t116 = extract<47:40>(v2056)
  t117 = extract<39:32>(v2056)
  t118 = extract<31:24>(v2056)
  t119 = extract<23:16>(v2056)
  t120 = extract<15:8>(v2056)
  t121 = extract<63:56>(v2051)
  t122 = extract<55:48>(v2051)
  t123 = extract<47:40>(v2051)
  t124 = extract<39:32>(v2051)
  t125 = extract<31:24>(v2051)
  t126 = extract<23:16>(v2051)
  t127 = extract<15:8>(v2051)
  t128 = extract<63:56>(v2053)
  t129 = extract<55:48>(v2053)
  t130 = extract<47:40>(v2053)
  t131 = extract<39:32>(v2053)
  t132 = extract<31:24>(v2053)
  t133 = extract<23:16>(v2053)
  t134 = extract<15:8>(v2053)
  t135 = extract<63:56>(v2055)
  t136 = extract<55:48>(v2055)
  t137 = extract<47:40>(v2055)
  t138 = extract<39:32>(v2055)
  t139 = extract<31:24>(v2055)
  t140 = extract<23:16>(v2055)
  t141 = extract<15:8>(v2055)
  t142 = extract<63:56>(v2057)
  t143 = extract<55:48>(v2057)
  t144 = extract<47:40>(v2057)
  t145 = extract<39:32>(v2057)
  t146 = extract<31:24>(v2057)
  t147 = extract<23:16>(v2057)
  t148 = extract<15:8>(v2057)
  t149 = extract<63:56>(v2403)
  t150 = extract<55:48>(v2403)
  t151 = extract<47:40>(v2403)
  t152 = extract<39:32>(v2403)
  t153 = extract<31:24>(v2403)
  t154 = extract<23:16>(v2403)
  t155 = extract<15:8>(v2403)
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2805)
  t171 = extract<55:48>(v2805)
  t172 = extract<47:40>(v2805)
  t173 = extract<39:32>(v2805)
  t174 = extract<31:24>(v2805)
  t175 = extract<23:16>(v2805)
  t176 = extract<15:8>(v2805)
  t177 = extract<63:56>(v2818)
  t178 = extract<55:48>(v2818)
  t179 = extract<47:40>(v2818)
  t180 = extract<39:32>(v2818)
  t181 = extract<31:24>(v2818)
  t182 = extract<23:16>(v2818)
  t183 = extract<15:8>(v2818)
  t184 = extract<63:56>(v2831)
  t185 = extract<55:48>(v2831)
  t186 = extract<47:40>(v2831)
  t187 = extract<39:32>(v2831)
  t188 = extract<31:24>(v2831)
  t189 = extract<23:16>(v2831)
  t190 = extract<15:8>(v2831)
  t191 = extract<63:56>(v3006)
  t192 = extract<55:48>(v3006)
  t193 = extract<47:40>(v3006)
  t194 = extract<39:32>(v3006)
  t195 = extract<31:24>(v3006)
  t196 = extract<23:16>(v3006)
  t197 = extract<15:8>(v3006)
  t198 = extract<63:56>(v3019)
  t199 = extract<55:48>(v3019)
  t200 = extract<47:40>(v3019)
  t201 = extract<39:32>(v3019)
  t202 = extract<31:24>(v3019)
  t203 = extract<23:16>(v3019)
  t204 = extract<15:8>(v3019)
  t205 = extract<63:56>(v3045)
  t206 = extract<55:48>(v3045)
  t207 = extract<47:40>(v3045)
  t208 = extract<39:32>(v3045)
  t209 = extract<31:24>(v3045)
  t210 = extract<23:16>(v3045)
  t211 = extract<15:8>(v3045)
  t212 = extract<63:56>(v3071)
  t213 = extract<55:48>(v3071)
  t214 = extract<47:40>(v3071)
  t215 = extract<39:32>(v3071)
  t216 = extract<31:24>(v3071)
  t217 = extract<23:16>(v3071)
  t218 = extract<15:8>(v3071)
  t219 = extract<63:56>(v3084)
  t220 = extract<55:48>(v3084)
  t221 = extract<47:40>(v3084)
  t222 = extract<39:32>(v3084)
  t223 = extract<31:24>(v3084)
  t224 = extract<23:16>(v3084)
  t225 = extract<15:8>(v3084)
  t226 = (v9970 - v9977)
  t227 = (extract<31:0>(v9996) & extract<31:0>(v9917))
  t228 = extract<63:56>(v10039)
  t229 = extract<55:48>(v10039)
  t230 = extract<47:40>(v10039)
  t231 = extract<39:32>(v10039)
  t232 = extract<31:24>(v10038)
  t233 = extract<23:16>(v10038)
  t234 = extract<15:8>(v10038)
  t235 = extract<63:56>(v10068)
  t236 = extract<55:48>(v10068)
  t237 = extract<47:40>(v10068)
  t238 = extract<39:32>(v10068)
  t239 = extract<31:24>(v10068)
  t240 = extract<23:16>(v10068)
  t241 = extract<15:8>(v10068)
  t242 = extract<63:56>(v11255)
  t243 = extract<55:48>(v11255)
  t244 = extract<47:40>(v11255)
  t245 = extract<39:32>(v11255)
  t246 = extract<31:24>(v11255)
  t247 = extract<23:16>(v11255)
  t248 = extract<15:8>(v11255)
  t249 = (extract<31:0>(v11325) & 0x386431)
  t250 = (v11309 - v11293)
  t251 = (extract<31:0>(v11318) + zext<?>(v11342))
  t252 = (v11309 - v11357)
  t253 = (v11348 - (v11332 + zext<?>(v11366)))
  t254 = (v11372 + 0x3c3218)
  t255 = extract<63:56>(v11459)
  t256 = extract<55:48>(v11459)
  t257 = extract<47:40>(v11459)
  t258 = extract<39:32>(v11459)
  t259 = extract<63:56>(v11488)
  t260 = extract<55:48>(v11488)
  t261 = extract<47:40>(v11488)
  t262 = extract<39:32>(v11488)
  t263 = extract<31:24>(v11488)
  t264 = extract<23:16>(v11488)
  t265 = extract<15:8>(v11488)
  t266 = extract<63:56>(v11540)
  t267 = extract<55:48>(v11540)
  t268 = extract<47:40>(v11540)
  t269 = extract<39:32>(v11540)
  t270 = extract<31:24>(v11540)
  t271 = extract<23:16>(v11540)
  t272 = extract<15:8>(v11540)
  t273 = extract<63:56>(v11559)
  t274 = extract<55:48>(v11559)
  t275 = extract<47:40>(v11559)
  t276 = extract<39:32>(v11559)
  t277 = extract<31:24>(v11559)
  t278 = extract<23:16>(v11559)
  t279 = extract<15:8>(v11559)
  t280 = extract<63:56>(v12291)
  t281 = extract<55:48>(v12291)
  t282 = extract<47:40>(v12291)
  t283 = extract<39:32>(v12291)
  t284 = extract<31:24>(v12291)
  t285 = extract<23:16>(v12291)
  t286 = extract<15:8>(v12291)
  t287 = extract<63:56>(v13282)
  t288 = extract<55:48>(v13282)
  t289 = extract<47:40>(v13282)
  t290 = extract<39:32>(v13282)
  t291 = extract<31:24>(v13282)
  t292 = extract<23:16>(v13282)
  t293 = extract<15:8>(v13282)
  t294 = extract<63:56>(v13419)
  t295 = extract<55:48>(v13419)
  t296 = extract<47:40>(v13419)
  t297 = extract<39:32>(v13419)
  t298 = extract<31:24>(v13419)
  t299 = extract<23:16>(v13419)
  t300 = extract<15:8>(v13419)
  t301 = extract<63:56>(v13452)
  t302 = extract<55:48>(v13452)
  t303 = extract<47:40>(v13452)
  t304 = extract<39:32>(v13452)
  t305 = extract<31:24>(v13452)
  t306 = extract<23:16>(v13452)
  t307 = extract<15:8>(v13452)
  t308 = extract<63:56>(v14218)
  t309 = extract<55:48>(v14218)
  t310 = extract<47:40>(v14218)
  t311 = extract<39:32>(v14218)
  t312 = extract<31:24>(v14218)
  t313 = extract<23:16>(v14218)
  t314 = extract<15:8>(v14218)
  t315 = extract<63:56>(v14237)
  t316 = extract<55:48>(v14237)
  t317 = extract<47:40>(v14237)
  t318 = extract<39:32>(v14237)
  t319 = extract<31:24>(v14237)
  t320 = extract<23:16>(v14237)
  t321 = extract<15:8>(v14237)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bc73af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b8243e: mov rbp, rsp
    rbp = v2770;

    // 0x141b82441: sub rsp, 0x328
    rsp = 0x7fff001feb08;

    // 0x141b82448: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b82453: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b8245c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141b82468: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141b82474: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141b82495: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141b824a4: mov r13, rax
    r13 = v2876;

    // 0x141b824a7: mov rsi, rax
    rsi = v2876;

    // 0x141b824c8: mov rdi, rcx
    rdi = v2844;

    // 0x141b824f0: mov rax, rcx
    rax = v2957;

    // 0x141b824fe: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141b8250d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141b82519: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141b82534: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141b82552: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141b82561: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141b82592: mov rax, rcx
    rax = v3110;

    // 0x141b825a2: mov r8, r9
    r8 = v3097;

    // 0x141b825a5: mov r11, r9
    r11 = v3097;

    // 0x141b825a8: xor r8, rsi
    r8 = v3139;

    // 0x141b825af: mov rcx, r8
    rcx = v3152;

    // 0x141b825b6: mov r9, r8
    r9 = v3152;

    // 0x141b825de: mov rsi, r11
    rsi = v3143;

    // 0x141b825e1: mov rbx, r11
    rbx = v3143;

    // 0x141b825e4: xor rsi, rax
    rsi = v3202;

    // 0x141b825eb: mov rcx, rsi
    rcx = v3215;

    // 0x141b825f2: mov r8, rsi
    r8 = v3215;

    // 0x141b82606: mov r11, r9
    r11 = v3198;

    // 0x141b82620: mov r8, rbx
    r8 = v3206;

    // 0x141b8262a: xor r8, rax
    r8 = v3273;

    // 0x141b82631: mov rcx, r8
    rcx = v3295;

    // 0x141b82638: mov r9, r8
    r9 = v3295;

    // 0x141b82662: or rcx, rsi
    rcx = v3266;

    // 0x141b82672: mov r8, rbx
    r8 = v3206;

    // 0x141b82675: xor r8, rsi
    r8 = v3378;

    // 0x141b8267c: mov rcx, r8
    rcx = v3389;

    // 0x141b82683: mov r9, r8
    r9 = v3389;

    // 0x141b826d2: mov rsi, rax
    rsi = v3474;

    // 0x141b826d5: xor rsi, r9
    rsi = v3476;

    // 0x141b826dc: mov rcx, rsi
    rcx = v3487;

    // 0x141b826e3: mov r8, rsi
    r8 = v3487;

    // 0x141b826fa: mov r11, rax
    r11 = v3474;

    // 0x141b826fd: xor r11, r10
    r11 = v3523;

    // 0x141b82704: mov rcx, r11
    rcx = v3534;

    // 0x141b8270b: mov rsi, r11
    rsi = v3534;

    // 0x141b8272d: mov r10, rax
    r10 = v3474;

    // 0x141b82730: xor r10, r9
    r10 = v3585;

    // 0x141b82737: mov rcx, r10
    rcx = v3596;

    // 0x141b8273e: mov r11, r10
    r11 = v3596;

    // 0x141b82779: xor rax, r9
    rax = v3668;

    // 0x141b82780: mov rcx, rax
    rcx = v3677;

    // 0x141b82787: mov r10, rax
    r10 = v3677;

    // 0x141b827ae: mov r8, rbx
    r8 = v3470;

    // 0x141b827c3: mov r11, r8
    r11 = v3742;

    // 0x141b82848: or rax, r14
    rax = v3450;

    // 0x141b8284b: imul rdi, rax
    rdi = v3183;

    // 0x141b8284f: mov r9, rax
    r9 = v4007;

    // 0x141b8285c: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2863;

    // 0x141b82867: mov r10, r8
    r10 = v4041;

    // 0x141b82876: mov r14, qword ptr [rbp - 0x260]
    r14 = v3058;

    // 0x141b8288e: mov rdx, r14
    rdx = v4060;

    // 0x141b828b0: mov rsi, rdx
    rsi = v4140;

    // 0x141b828b7: or rax, rsi
    rax = v4080;

    // 0x141b828ba: mov r8, r14
    r8 = v4060;

    // 0x141b828f7: or rax, rsi
    rax = v4247;

    // 0x141b8291a: btr rax, 0x3f
    rax = v4254;

    // 0x141b8291f: or rax, rcx
    rax = v4312;

    // 0x141b82936: imul rdx, r9
    rdx = v4323;

    // 0x141b8298a: mov rcx, rax
    rcx = v4484;

    // 0x141b8299a: mov r9, rdx
    r9 = v4368;

    // 0x141b829ae: mov r10, rcx
    r10 = v4491;

    // 0x141b82af8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4368;

    // 0x141b82b07: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4491;

    // 0x141b82b3b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4593;

    // 0x141b82be1: mov r9, qword ptr [rbp - 0x108]
    r9 = v4932;

    // 0x141b82bf0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4968;

    // 0x141b82c92: mov r15, r8
    r15 = v5610;

    // 0x141b82d2d: mov rax, qword ptr [rbp - 0x108]
    rax = v5461;

    // 0x141b82e45: mov rax, qword ptr [rbp - 0x38]
    rax = v5631;

    // 0x141b82e55: mov rcx, rax
    rcx = v6360;

    // 0x141b82ed8: mov rax, qword ptr [rbp - 0x158]
    rax = v6254;

    // 0x141b82fdc: mov r11, qword ptr [rbp - 0x170]
    r11 = v6189;

    // 0x141b82feb: mov rax, qword ptr [rbp - 0x158]
    rax = v6254;

    // 0x141b830e7: mov r11, rsi
    r11 = v7338;

    // 0x141b8311e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6708;

    // 0x141b8314a: mov rax, qword ptr [rbp - 0xd8]
    rax = v3206;

    // 0x141b8315a: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3742;

    // 0x141b83167: mov rsi, rax
    rsi = v7521;

    // 0x141b8316a: mov r10, rax
    r10 = v7521;

    // 0x141b8318d: or rcx, rsi
    rcx = v7609;

    // 0x141b83198: mov r9, r10
    r9 = v7547;

    // 0x141b8319b: mov r15, r10
    r15 = v7547;

    // 0x141b831e4: or rcx, r10
    rcx = v7717;

    // 0x141b831f3: mov rax, r15
    rax = v7634;

    // 0x141b83213: btr rcx, 0x3f
    rcx = v7733;

    // 0x141b83218: or rcx, rax
    rcx = v7819;

    // 0x141b83222: sub rax, rcx
    rax = v7836;

    // 0x141b8322f: imul rax, qword ptr [rbp - 0x198]
    rax = v7838;

    // 0x141b8323a: mov rsi, r12
    rsi = v7534;

    // 0x141b83244: mov rdi, r12
    rdi = v7534;

    // 0x141b8324e: mov rdx, qword ptr [rbp - 0x218]
    rdx = v4353;

    // 0x141b8328e: mov r12, r11
    r12 = v7514;

    // 0x141b83291: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4041;

    // 0x141b832a2: mov rdx, r8
    rdx = v7903;

    // 0x141b832aa: mov r13, rdx
    r13 = v8017;

    // 0x141b8336b: mov r10, qword ptr [rbp - 0x190]
    r10 = v4041;

    // 0x141b833ef: mov r11, qword ptr [rbp - 0x238]
    r11 = v2844;

    // 0x141b833f9: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3110;

    // 0x141b83400: mov rax, r15
    rax = v8590;

    // 0x141b83427: mov r12, qword ptr [rbp - 0x198]
    r12 = v4007;

    // 0x141b8342e: imul rdx, r12
    rdx = v8604;

    // 0x141b83435: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2863;

    // 0x141b8345e: mov r14, rdi
    r14 = v8650;

    // 0x141b834b2: mov rcx, r15
    rcx = v8590;

    // 0x141b834c9: imul rsi, r12
    rsi = v8847;

    // 0x141b834e5: mov rdx, qword ptr [rbp - 0x260]
    rdx = v3058;

    // 0x141b834fc: mov r10, qword ptr [rbp - 0x148]
    r10 = v4089;

    // 0x141b8350e: or rdx, r10
    rdx = v8892;

    // 0x141b83519: mov r10, qword ptr [rbp - 0x178]
    r10 = v4166;

    // 0x141b83538: or rdx, r10
    rdx = v8969;

    // 0x141b8355f: btr rdx, 0x3f
    rdx = v8976;

    // 0x141b83564: or rdx, rax
    rdx = v9037;

    // 0x141b83571: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2876;

    // 0x141b8358b: imul rsi, r12
    rsi = v9048;

    // 0x141b83596: add rax, rcx
    rax = v9058;

    // 0x141b835b4: mov rsi, r15
    rsi = v8590;

    // 0x141b835c4: mov r8, r10
    r8 = v9110;

    // 0x141b835c7: xor r8, rdi
    r8 = v9131;

    // 0x141b835ce: mov rcx, r8
    rcx = v9142;

    // 0x141b835d5: mov rax, r8
    rax = v9142;

    // 0x141b835fd: mov rdi, r10
    rdi = v9110;

    // 0x141b83600: xor rdi, rsi
    rdi = v9192;

    // 0x141b83607: mov rcx, rdi
    rcx = v9203;

    // 0x141b8360e: mov r8, rdi
    r8 = v9203;

    // 0x141b83639: mov r8, r10
    r8 = v9110;

    // 0x141b8363c: xor r8, rsi
    r8 = v9259;

    // 0x141b83643: mov rcx, r8
    rcx = v9270;

    // 0x141b8364a: mov r9, r8
    r9 = v9270;

    // 0x141b8366d: or rcx, rdi
    rcx = v9252;

    // 0x141b8367e: mov r8, r10
    r8 = v9110;

    // 0x141b83681: xor r8, rdi
    r8 = v9342;

    // 0x141b83688: mov rcx, r8
    rcx = v9353;

    // 0x141b8368f: mov r9, r8
    r9 = v9353;

    // 0x141b836ba: mov r8, rcx
    r8 = v9414;

    // 0x141b836c7: mov rdi, r11
    rdi = v8581;

    // 0x141b836cd: mov r9, r15
    r9 = v8590;

    // 0x141b836e0: imul rsi, r12
    rsi = v9446;

    // 0x141b836ea: imul rdx, r8
    rdx = v9173;

    // 0x141b836ee: mov r11, r8
    r11 = v9421;

    // 0x141b83712: add r14, rsi
    r14 = v9517;

    // 0x141b83729: mov r14, rdi
    r14 = v9425;

    // 0x141b8373a: mov rdx, r10
    rdx = v9110;

    // 0x141b8375e: add rdx, rsi
    rdx = v9600;

    // 0x141b83772: mov rdx, r10
    rdx = v9110;

    // 0x141b83775: xor rdx, rsi
    rdx = v9631;

    // 0x141b8377c: mov rcx, rdx
    rcx = v9642;

    // 0x141b83783: mov rdi, rdx
    rdi = v9642;

    // 0x141b83790: mov r9, rdi
    r9 = v9671;

    // 0x141b8379d: mov rbx, qword ptr [rbp - 0x210]
    rbx = v2818;

    // 0x141b837a4: mov r8, rbx
    r8 = v9682;

    // 0x141b837a7: xor r8, rdi
    r8 = t1;

    // 0x141b837aa: imul r8, rdi
    r8 = t2;

    // 0x141b837ae: mov rcx, r8
    rcx = v9693;

    // 0x141b837b1: shr rcx, 0x3c
    rcx = t3;

    // 0x141b837b5: mov rdx, r8
    rdx = v9693;

    // 0x141b837b8: shr rdx, 0x20
    rdx = t4;

    // 0x141b837bc: shr rdx, cl
    rdx = t5;

    // 0x141b837cd: xor rdx, r8
    rdx = t6;

    // 0x141b837d0: imul rdx, rdi
    rdx = t7;

    // 0x141b837de: mov rdi, rbx
    rdi = v9682;

    // 0x141b837e1: xor rdi, rsi
    rdi = t8;

    // 0x141b837e4: imul rdi, rsi
    rdi = t9;

    // 0x141b837e8: mov rcx, rdi
    rcx = v9766;

    // 0x141b837eb: shr rcx, 0x3c
    rcx = t10;

    // 0x141b837ef: mov rax, rdi
    rax = v9766;

    // 0x141b837f2: shr rax, 0x20
    rax = t11;

    // 0x141b837f6: shr rax, cl
    rax = t12;

    // 0x141b837f9: xor rax, rdi
    rax = t13;

    // 0x141b837fc: imul rax, rsi
    rax = t14;

    // 0x141b83800: xor rax, rdx
    rax = t15;

    // 0x141b8380d: mov rdi, rbx
    rdi = v9682;

    // 0x141b83810: xor rdi, rsi
    rdi = t16;

    // 0x141b83813: imul rdi, rsi
    rdi = t17;

    // 0x141b83817: mov rcx, rdi
    rcx = v9824;

    // 0x141b8381a: shr rcx, 0x3c
    rcx = t18;

    // 0x141b8381e: mov r8, rdi
    r8 = v9824;

    // 0x141b83821: shr r8, 0x20
    r8 = t19;

    // 0x141b83825: shr r8, cl
    r8 = t20;

    // 0x141b83832: xor rcx, rax
    rcx = t21;

    // 0x141b83835: xor r8, rdi
    r8 = t22;

    // 0x141b83838: imul r8, rsi
    r8 = t23;

    // 0x141b8383c: xor r8, rdx
    r8 = t24;

    // 0x141b83849: xor rdi, r8
    rdi = t25;

    // 0x141b83859: imul rax, r11
    rax = v9891;

    // 0x141b8385f: or rdi, rcx
    rdi = t26;

    // 0x141b83862: sete sil
    rsi = t27;

    // 0x141b83870: mov r8, rbx
    r8 = v9682;

    // 0x141b83873: xor r8, rdi
    r8 = t28;

    // 0x141b83876: imul r8, rdi
    r8 = t29;

    // 0x141b8387a: mov rcx, r8
    rcx = v9930;

    // 0x141b8387d: shr rcx, 0x3c
    rcx = t30;

    // 0x141b83881: mov r9, r8
    r9 = v9930;

    // 0x141b83884: shr r9, 0x20
    r9 = t31;

    // 0x141b83888: shr r9, cl
    r9 = t32;

    // 0x141b8388b: xor r9, r8
    r9 = t33;

    // 0x141b8388e: imul r9, rdi
    r9 = t34;

    // 0x141b83892: xor r9, rdx
    r9 = t35;

    // 0x141b838a4: sete dil
    rdi = t36;

    // 0x141b838a8: mov r9, rdi
    r9 = v9994;

    // 0x141b838b5: mov r8, rbx
    r8 = v9682;

    // 0x141b838b8: xor r8, rdi
    r8 = t37;

    // 0x141b838bb: imul r8, rdi
    r8 = t38;

    // 0x141b838bf: mov rcx, r8
    rcx = v10009;

    // 0x141b838c2: shr rcx, 0x3c
    rcx = t39;

    // 0x141b838c6: mov r10, r8
    r10 = v10009;

    // 0x141b838c9: shr r10, 0x20
    r10 = t40;

    // 0x141b838cd: shr r10, cl
    r10 = t41;

    // 0x141b838d0: and r9d, esi
    r9 = t42;

    // 0x141b838da: xor r10, r8
    r10 = t43;

    // 0x141b838dd: imul r10, rdi
    r10 = t44;

    // 0x141b838e1: xor r10, rdx
    r10 = t45;

    // 0x141b838eb: mov rcx, r10
    rcx = v10068;

    // 0x141b838ee: sub rcx, rax
    rcx = t46;

    // 0x141b838fb: add rdi, rcx
    rdi = t47;

    // 0x141b838fe: imul rdi, r9
    rdi = t48;

    // 0x141b83902: add rdi, rax
    rdi = t49;

    // 0x141b8390f: mov r10, qword ptr [rbp - 0x10]
    r10 = v9005;

    // 0x141b83913: mov rdx, r10
    rdx = v10120;

    // 0x141b8391d: mov rcx, rdx
    rcx = v10131;

    // 0x141b83924: mov r8, rdx
    r8 = v10131;

    // 0x141b8393b: mov r9, r10
    r9 = v10120;

    // 0x141b8393e: mov r11, r10
    r11 = v10120;

    // 0x141b83948: mov rcx, r9
    rcx = v10180;

    // 0x141b8394f: mov rdx, r9
    rdx = v10180;

    // 0x141b8396b: mov rsi, r13
    rsi = v8644;

    // 0x141b8397d: sub r10, rdi
    r10 = t50;

    // 0x141b83990: lea r9, [rdi + r10]
    r9 = v10110;

    // 0x141b8399e: sub rax, r9
    rax = t51;

    // 0x141b839a5: mov r12, rcx
    r12 = v10264;

    // 0x141b839cf: mov r13, r11
    r13 = v10171;

    // 0x141b839d9: mov rcx, r11
    rcx = v10337;

    // 0x141b839e0: mov r14, r11
    r14 = v10337;

    // 0x141b83a12: mov r14, r13
    r14 = v10328;

    // 0x141b83a1c: mov rcx, r14
    rcx = v10414;

    // 0x141b83a23: mov r15, r14
    r15 = v10414;

    // 0x141b83a4e: mov r14, r11
    r14 = v10480;

    // 0x141b83a5e: mov r11, r13
    r11 = v10328;

    // 0x141b83a68: mov rcx, r11
    rcx = v10507;

    // 0x141b83a6f: mov r15, r11
    r15 = v10507;

    // 0x141b83a7c: mov rbx, r14
    rbx = v10536;

    // 0x141b83a97: mov rsi, r15
    rsi = v10567;

    // 0x141b83a9a: sub rsi, rdi
    rsi = t52;

    // 0x141b83a9d: sub rsi, r10
    rsi = v10587;

    // 0x141b83aa7: sub rsi, rax
    rsi = v10595;

    // 0x141b83ab4: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3206;

    // 0x141b83abb: xor r11, r8
    r11 = v10622;

    // 0x141b83ac2: mov rcx, r11
    rcx = v10633;

    // 0x141b83ac9: mov r14, r11
    r14 = v10633;

    // 0x141b83ad0: shr r14, cl
    r14 = v10648;

    // 0x141b83add: add rdx, rsi
    rdx = t53;

    // 0x141b83af9: mov r11, r14
    r11 = v10683;

    // 0x141b83afc: sub r11, rdi
    r11 = t54;

    // 0x141b83aff: sub r11, r10
    r11 = v10707;

    // 0x141b83b02: sub r11, rax
    r11 = v10715;

    // 0x141b83b05: sub r11, rdx
    r11 = v10723;

    // 0x141b83b12: mov r15, r13
    r15 = v10328;

    // 0x141b83b1c: mov rcx, r15
    rcx = v10750;

    // 0x141b83b23: mov r8, r15
    r8 = v10750;

    // 0x141b83b2a: shr r8, cl
    r8 = v10765;

    // 0x141b83b37: add rsi, r11
    rsi = t55;

    // 0x141b83b4b: mov r15, r13
    r15 = v10328;

    // 0x141b83b4e: mov rax, r13
    rax = v10328;

    // 0x141b83b58: mov rcx, r15
    rcx = v10813;

    // 0x141b83b5f: mov r11, r15
    r11 = v10813;

    // 0x141b83b70: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v3450;

    // 0x141b83b77: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2863;

    // 0x141b83bad: mov r15, rax
    r15 = v10804;

    // 0x141b83bb7: mov rcx, r15
    rcx = v10916;

    // 0x141b83bbe: mov r12, r15
    r12 = v10916;

    // 0x141b83bf3: mov r12, rax
    r12 = v10804;

    // 0x141b83bfd: mov rcx, r12
    rcx = v11000;

    // 0x141b83c04: mov r13, r12
    r13 = v11000;

    // 0x141b83c30: mov r13, rcx
    r13 = v11061;

    // 0x141b83c44: mov rcx, rax
    rcx = v11079;

    // 0x141b83c4b: mov r12, rax
    r12 = v11079;

    // 0x141b83c69: mov rcx, r12
    rcx = v11126;

    // 0x141b83c6c: sub rcx, rdi
    rcx = t56;

    // 0x141b83c6f: sub rcx, r10
    rcx = v11146;

    // 0x141b83c72: mov rax, qword ptr [rbp - 0x158]
    rax = v10283;

    // 0x141b83c79: sub rcx, rax
    rcx = v11154;

    // 0x141b83c7c: sub rcx, rdx
    rcx = v11164;

    // 0x141b83c7f: sub rcx, rsi
    rcx = v11172;

    // 0x141b83c8c: add rdi, rcx
    rdi = t57;

    // 0x141b83c8f: add r9, qword ptr [rbp - 0x290]
    r9 = t58;

    // 0x141b83c96: add r9, rax
    r9 = v11198;

    // 0x141b83c99: add r9, rdx
    r9 = v11206;

    // 0x141b83c9c: add r9, rsi
    r9 = v11214;

    // 0x141b83ca9: add rcx, r9
    rcx = t59;

    // 0x141b83cb7: add rcx, rdi
    rcx = v11232;

    // 0x141b83ccb: mov r8, qword ptr [rbp - 0x80]
    r8 = v3019;

    // 0x141b83ccf: and rax, r8
    rax = t60;

    // 0x141b83cd2: add rax, rax
    rax = t61;

    // 0x141b83cdf: lea rdx, [r8 + rcx]
    rdx = t62;

    // 0x141b83ce3: mov rsi, rdx
    rsi = v11295;

    // 0x141b83ce6: sub rdx, rax
    rdx = t63;

    // 0x141b83cf3: and rsi, rdi
    rsi = t64;

    // 0x141b83cf6: mov rax, r8
    rax = v11276;

    // 0x141b83cf9: shr rax, 0x2a
    rax = t65;

    // 0x141b83cfd: shr r8, 0x29
    r8 = t66;

    // 0x141b83d01: and r8d, 0x386431
    r8 = t67;

    // 0x141b83d0b: adc eax, 0
    rax = t68;

    // 0x141b83d0e: and rdx, rdi
    rdx = t69;

    // 0x141b83d14: sbb eax, r8d
    rax = t70;

    // 0x141b83d17: add eax, 0x3c3218
    rax = t71;

    // 0x141b83d1c: shl rax, 0x2a
    rax = t72;

    // 0x141b83d20: or rax, rdx
    rax = t73;

    // 0x141b83d23: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x141b83d27: sub rdi, rax
    rdi = t74;

    // 0x141b83d2a: mov rcx, qword ptr [rbp - 0x190]
    rcx = v10247;

    // 0x141b83d31: mov rsi, rcx
    rsi = v11414;

    // 0x141b83d34: or rsi, qword ptr [rbp - 0x170]
    rsi = v10039;

    // 0x141b83d3b: mov rdx, qword ptr [rbp - 0x198]
    rdx = v10536;

    // 0x141b83d42: or rdx, rbx
    rdx = v10857;

    // 0x141b83d4c: or rsi, qword ptr [rbp - 0x108]
    rsi = v11418;

    // 0x141b83d53: or rsi, r13
    rsi = v11445;

    // 0x141b83d56: or rsi, rdx
    rsi = v11452;

    // 0x141b83d60: or rsi, qword ptr [rbp - 0x230]
    rsi = t75;

    // 0x141b83d67: imul rsi, rdi
    rsi = t76;

    // 0x141b83d6b: add rsi, rax
    rsi = t77;

    // 0x141b83d75: mov rax, rcx
    rax = v11414;

    // 0x141b83d78: mov rcx, qword ptr [rbp - 0x210]
    rcx = v2818;

    // 0x141b83d98: mov rdx, rax
    rdx = v11511;

    // 0x141b83da9: add rdx, rcx
    rdx = v11509;

    // 0x141b83db0: sub rsi, rcx
    rsi = t78;

    // 0x141b83dba: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4368;

    // 0x141b83dcd: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4491;

    // 0x141b83ddd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4532;

    // 0x141b83e01: mov r8, rsi
    r8 = v11620;

    // 0x141b83e09: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5090;

    // 0x141b83e13: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5110;

    // 0x141b83e24: mov rdx, r11
    rdx = v11711;

    // 0x141b83e2b: or r8, rdx
    r8 = v11721;

    // 0x141b83e7e: mov r13, rsi
    r13 = v11856;

    // 0x141b83e8f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v11728;

    // 0x141b83e99: or r11, r13
    r11 = v11866;

    // 0x141b83ed0: btr r11, 0x3f
    r11 = v11884;

    // 0x141b83ed5: or r11, rax
    r11 = v11991;

    // 0x141b83ee2: mov r8, qword ptr [rbp - 0x10]
    r8 = v9005;

    // 0x141b83ee6: mov rdx, r8
    rdx = v12010;

    // 0x141b83ef0: mov rcx, rdx
    rcx = v12021;

    // 0x141b83ef7: mov rdi, rdx
    rdi = v12021;

    // 0x141b83f27: mov rdx, r8
    rdx = v12010;

    // 0x141b83f31: mov rcx, rdx
    rcx = v12089;

    // 0x141b83f38: mov rsi, rdx
    rsi = v12089;

    // 0x141b83f57: mov rax, qword ptr [rbp - 0x238]
    rax = v2844;

    // 0x141b83f72: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4388;

    // 0x141b83f94: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11559;

    // 0x141b83f9b: add r9, rcx
    r9 = v12249;

    // 0x141b83fb1: sub rcx, r9
    rcx = v12249;

    // 0x141b83fd2: mov r11, rdx
    r11 = v12342;

    // 0x141b83fed: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4432;

    // 0x141b84032: mov r15, qword ptr [rbp - 0xb0]
    r15 = v12209;

    // 0x141b840a2: mov rax, qword ptr [rbp - 0x58]
    rax = v4368;

    // 0x141b840fa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5090;

    // 0x141b84104: mov r10, rdi
    r10 = v12806;

    // 0x141b84118: mov rdx, rdi
    rdx = v12882;

    // 0x141b8411f: or r11, rdx
    r11 = v12892;

    // 0x141b84168: mov rcx, rdi
    rcx = v13020;

    // 0x141b8417c: or r11, rcx
    r11 = v13030;

    // 0x141b841b2: btr r11, 0x3f
    r11 = v13046;

    // 0x141b841b7: or r11, rax
    r11 = v13153;

    // 0x141b841c8: add rax, qword ptr [rbp - 0xb8]
    rax = v12291;

    // 0x141b841cf: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11517;

    // 0x141b841d6: sub rsi, qword ptr [rbp - 0xf0]
    rsi = v13184;

    // 0x141b841e7: mov rdx, qword ptr [rbp - 0x210]
    rdx = v2818;

    // 0x141b841ee: imul rcx, rdx
    rcx = t79;

    // 0x141b841fc: imul rdx, rdi
    rdx = t80;

    // 0x141b84200: add rcx, rsi
    rcx = v13198;

    // 0x141b84203: add rdx, rsi
    rdx = v13204;

    // 0x141b84206: mov r15, qword ptr [rbp - 0x198]
    r15 = v10536;

    // 0x141b84211: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11540;

    // 0x141b84215: add rsi, rax
    rsi = v13230;

    // 0x141b84218: sub rcx, rax
    rcx = v13208;

    // 0x141b8421b: sub rdx, rax
    rdx = v13216;

    // 0x141b84226: add rsi, rcx
    rsi = v13232;

    // 0x141b84229: sub rdx, rcx
    rdx = v13248;

    // 0x141b8422c: mov r8, qword ptr [rbp - 0x220]
    r8 = v11108;

    // 0x141b84237: add rdx, rsi
    rdx = v13260;

    // 0x141b8424b: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3206;

    // 0x141b84264: mov r9, qword ptr [rbp - 0x48]
    r9 = v2831;

    // 0x141b84268: sub r11, r9
    r11 = t81;

    // 0x141b8426b: mov rdi, qword ptr [rbp - 0x190]
    rdi = v10247;

    // 0x141b84272: mov rdx, rdi
    rdx = v13325;

    // 0x141b84279: add r9, rdx
    r9 = v13315;

    // 0x141b8427c: sub rax, r9
    rax = t82;

    // 0x141b8427f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v10264;

    // 0x141b8428a: sub rcx, r9
    rcx = t82;

    // 0x141b8428d: add r9, rax
    r9 = v13333;

    // 0x141b84290: sub rcx, rax
    rcx = v13355;

    // 0x141b84293: add rax, rdx
    rax = v13329;

    // 0x141b84296: sub r11, rax
    r11 = v13317;

    // 0x141b842a1: add r9, rcx
    r9 = v13363;

    // 0x141b842a4: sub r11, rcx
    r11 = v13387;

    // 0x141b842ab: add r11, r9
    r11 = v13399;

    // 0x141b842bf: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3006;

    // 0x141b842c3: imul rdx, rcx
    rdx = t83;

    // 0x141b842cb: mov r13, r8
    r13 = v13276;

    // 0x141b842ce: add rdx, rcx
    rdx = v13440;

    // 0x141b842d8: mov rcx, rdi
    rcx = v13325;

    // 0x141b842db: mov r12, qword ptr [rbp - 0x90]
    r12 = v3032;

    // 0x141b84314: add r8, r12
    r8 = v13473;

    // 0x141b84317: mov r11, r9
    r11 = v13487;

    // 0x141b8431a: sub r11, r12
    r11 = v13505;

    // 0x141b8431d: add r14, r11
    r14 = v13493;

    // 0x141b84324: add r8, r14
    r8 = v13523;

    // 0x141b84332: mov rax, qword ptr [rbp - 0x70]
    rax = v8650;

    // 0x141b84361: mov rax, qword ptr [rbp - 0x38]
    rax = v8696;

    // 0x141b843af: sub r11, r14
    r11 = v13507;

    // 0x141b843b2: add r11, rcx
    r11 = v13737;

    // 0x141b843b5: sub r9, r14
    r9 = v13487;

    // 0x141b843d4: add rcx, r9
    rcx = v13757;

    // 0x141b843d7: add rdx, r9
    rdx = v13757;

    // 0x141b843de: add r8, r11
    r8 = v13793;

    // 0x141b843e1: sub rcx, r11
    rcx = v13777;

    // 0x141b843e4: sub rdx, r11
    rdx = v13785;

    // 0x141b843ef: add r8, rcx
    r8 = v13821;

    // 0x141b843f2: sub rdx, rcx
    rdx = v13813;

    // 0x141b843f9: add rdx, r8
    rdx = v13825;

    // 0x141b84403: mov r11, qword ptr [rbp - 0x40]
    r11 = v8008;

    // 0x141b8440a: mov rax, qword ptr [rbp - 0x218]
    rax = v8034;

    // 0x141b8441c: mov rcx, qword ptr [rbp - 0x190]
    rcx = v10247;

    // 0x141b84423: mov rsi, qword ptr [rbp - 0x288]
    rsi = v3045;

    // 0x141b84451: add rcx, rsi
    rcx = v13905;

    // 0x141b84454: mov r9, rcx
    r9 = v13934;

    // 0x141b84457: mov r10, rdi
    r10 = v13913;

    // 0x141b8445a: sub r10, rsi
    r10 = t84;

    // 0x141b8445d: mov rdi, r11
    rdi = v13864;

    // 0x141b8447e: mov rsi, rdx
    rsi = v14016;

    // 0x141b84497: mov rdx, rcx
    rdx = v14067;

    // 0x141b844ab: or rax, rdx
    rax = v14086;

    // 0x141b844b9: btr rax, 0x3f
    rax = v14093;

    // 0x141b844be: or rax, rdx
    rax = v14125;

    // 0x141b844cf: mov rax, qword ptr [rbp - 0x98]
    rax = v12125;

    // 0x141b844e0: mov r11, rax
    r11 = v14142;

    // 0x141b844f9: mov rax, qword ptr [rbp - 0xb0]
    rax = v12209;

    // 0x141b84507: mov rsi, rax
    rsi = v14176;

    // 0x141b8450f: add rcx, r10
    rcx = t85;

    // 0x141b84521: add r9, rcx
    r9 = v13942;

    // 0x141b8452b: sub r10, rcx
    r10 = v13946;

    // 0x141b84549: mov r12, qword ptr [rbp - 0x168]
    r12 = v12342;

    // 0x141b845f6: mov r8, qword ptr [rbp - 0x80]
    r8 = v12707;

    // 0x141b846da: mov r8, qword ptr [rbp - 0x30]
    r8 = v4593;

    // 0x141b84781: mov rax, qword ptr [rbp - 0x238]
    rax = v2844;

    // 0x141b8487c: mov rcx, r13
    rcx = v15271;

    // 0x141b84889: mov r13, qword ptr [rbp - 0x58]
    r13 = v15212;

    // 0x141b84932: mov rdi, rax
    rdi = v15751;

    // 0x141b84952: mov rax, qword ptr [rbp - 0x78]
    rax = v14520;

    // 0x141b849b4: mov r10, qword ptr [rbp - 0x150]
    r10 = v12806;

    // 0x141b849c9: mov r9, qword ptr [rbp - 0x80]
    r9 = v12707;

    // 0x141b84a94: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15861;

    // 0x141b84a9b: mov rax, qword ptr [rbp - 0x180]
    rax = v15731;

    // 0x141b84ac6: mov rsi, rcx
    rsi = v16290;

    // 0x141b84b06: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v15325;

    // 0x141b84bc4: mov r8, qword ptr [rbp - 0xa0]
    r8 = v15626;

    // 0x141b84c24: mov r8, qword ptr [rbp - 0x140]
    r8 = v15376;

    // 0x141b84c9e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16416;

    // 0x141b84cc8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16375;

    // 0x141b84d34: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v16498;

    // 0x141b84d6b: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v15479;

    // 0x141b84d94: mov r9, r8
    r9 = v17397;

    // 0x141b84d9c: mov r8, rdx
    r8 = v17345;

    // 0x141b84dee: mov rsi, rdx
    rsi = v17549;

    // 0x141b84e54: mov r8, qword ptr [rbp - 0x30]
    r8 = v16593;

    // 0x141b84f19: mov rsi, qword ptr [rbp - 0x50]
    rsi = v16771;

    // 0x141b84f1d: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v16658;

    // 0x141b84f79: mov rcx, qword ptr [rbp - 0x180]
    rcx = v16966;

    // 0x141b84f80: mov r15, qword ptr [rbp - 0x78]
    r15 = v17049;

    // 0x141b84fa1: mov rax, qword ptr [rbp - 0x70]
    rax = v17345;

    // 0x141b84fe5: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v17125;

    // 0x141b84fef: mov rsi, r15
    rsi = v18135;

    // 0x141b8503b: mov r11, qword ptr [rbp - 0x10]
    r11 = v17016;

    // 0x141b850e8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16498;

    // 0x141b850f2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v17345;

    // 0x141b85101: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17966;

    // 0x141b85122: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17767;

    // 0x141b85136: mov rax, qword ptr [rbp - 0xd8]
    rax = v16467;

    // 0x141b851aa: mov r11, rsi
    r11 = v18977;

    // 0x141b851d4: mov r14, rax
    r14 = v19052;

    // 0x141b85291: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17723;

    // 0x141b85299: mov r13, qword ptr [rbp - 0x58]
    r13 = v18796;

    // 0x141b8531a: mov r8, rcx
    r8 = v19497;

    // 0x141b8534f: mov r9, r8
    r9 = v19536;

    // 0x141b8547e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v19164;

    // 0x141b85485: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v19101;

    // 0x141b854f4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v19619;

    // 0x141b85532: mov rcx, r14
    rcx = v20321;

    // 0x141b8554f: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v19636;

    // 0x141b85577: mov r10, qword ptr [rbp - 0x20]
    r10 = v18748;

    // 0x141b8557f: mov r9, qword ptr [rbp - 0x58]
    r9 = v18796;

    // 0x141b8558d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v19507;

    // 0x141b855b4: mov rax, qword ptr [rbp - 0x1c8]
    rax = v19395;

    // 0x141b8564a: mov rdi, rdx
    rdi = v20706;

    // 0x141b8566d: mov rdx, rax
    rdx = v20754;

    // 0x141b856a6: mov r11, rax
    r11 = v20822;

    // 0x141b856c4: mov r10, rax
    r10 = v20859;

    // 0x141b856d5: mov rax, qword ptr [rbp - 0xd0]
    rax = v20147;

    // 0x141b856dc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v20210;

    // 0x141b856f1: mov rax, qword ptr [rbp - 0x28]
    rax = v20239;

    // 0x141b856f5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v20270;

    // 0x141b85757: mov rax, qword ptr [rbp - 0x140]
    rax = v19803;

    // 0x141b857e8: mov rcx, qword ptr [rbp - 0x240]
    rcx = v14650;

    // 0x141b8583d: mov r12, qword ptr [rbp - 0x168]
    r12 = v14501;

    // 0x141b858c3: mov rdi, qword ptr [rbp - 0x140]
    rdi = v19803;

    // 0x141b85958: mov rax, qword ptr [rbp - 0x10]
    rax = v20008;

    // 0x141b8595c: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v19889;

    // 0x141b859c2: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v20270;

    // 0x141b859c9: mov r15, qword ptr [rbp - 0xc0]
    r15 = v20210;

    // 0x141b859e1: mov rcx, qword ptr [rbp - 0x178]
    rcx = v20303;

    // 0x141b859f7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v20617;

    // 0x141b85a39: mov r13, qword ptr [rbp - 0x2a0]
    r13 = v20822;

    // 0x141b85a51: mov r8, qword ptr [rbp - 0x2a8]
    r8 = v20754;

    // 0x141b85b24: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v19507;

    // 0x141b85b2e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v20617;

    // 0x141b85b51: mov rax, qword ptr [rbp - 0x2b0]
    rax = v21521;

    // 0x141b85bd7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v21427;

    // 0x141b85bf3: mov r13, qword ptr [rbp - 0x180]
    r13 = v21292;

    // 0x141b85d46: mov rdi, qword ptr [rbp - 0x30]
    rdi = v22661;

    // 0x141b85dac: mov rax, qword ptr [rbp - 0xb0]
    rax = v22840;

    // 0x141b85dba: mov r11, rax
    r11 = v23385;

    // 0x141b85e99: shr r13d, 5
    r13 = 0x0;

    // 0x141b85ea5: and r12d, eax
    r12 = 0x0;

    // 0x141b85efb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v23308;

    // 0x141b85f01: mov r10d, dword ptr [rbp - 0x48]
    r10 = 0x0;

    // 0x141b85f5c: add r11d, r9d
    r11 = 0x0;

    // 0x141b85f7c: adc r14w, dx
    r14 = 0x0;

    // 0x141b85f80: add ebx, r14d
    rbx = 0x5dc0;

    // 0x141b85f86: mov rcx, qword ptr [rbp - 0x10]
    rcx = v22684;

    // 0x141b85f8d: mov rax, qword ptr [rbp - 0x28]
    rax = v22777;

    // 0x141b85f99: mov edi, ecx
    rdi = 0x12;

    // 0x141b85f9e: mov ecx, dword ptr [rbp - 0xa0]
    rcx = 0x0;

    // 0x141b85fa7: mov esi, edx
    rsi = 0x0;

    // 0x141b85fb9: mov r9, rdx
    r9 = v24112;

    // 0x141b85fd2: imul r15d, ecx
    r15 = 0x0;

    // 0x141b85fd9: shl r8d, 5
    r8 = 0x0;

    // 0x141b85fdf: imul edx, r10d
    rdx = 0x0;

    // 0x1403e37a0: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1403e37a5;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t86;
    *(uint8_t*)0x7fff001fee4e = t87;
    *(uint8_t*)0x7fff001fee4d = t88;
    *(uint8_t*)0x7fff001fee4c = t89;
    *(uint8_t*)0x7fff001fee4b = t90;
    *(uint8_t*)0x7fff001fee4a = t91;
    *(uint8_t*)0x7fff001fee49 = t92;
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
    *(uint8_t*)0x7fff001fee77 = t93;
    *(uint8_t*)0x7fff001fee76 = t94;
    *(uint8_t*)0x7fff001fee75 = t95;
    *(uint8_t*)0x7fff001fee74 = t96;
    *(uint8_t*)0x7fff001fee73 = t97;
    *(uint8_t*)0x7fff001fee72 = t98;
    *(uint8_t*)0x7fff001fee71 = t99;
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
    *(uint8_t*)0x7fff001fee97 = t100;
    *(uint8_t*)0x7fff001fee96 = t101;
    *(uint8_t*)0x7fff001fee95 = t102;
    *(uint8_t*)0x7fff001fee94 = t103;
    *(uint8_t*)0x7fff001fee93 = t104;
    *(uint8_t*)0x7fff001fee92 = t105;
    *(uint8_t*)0x7fff001fee91 = t106;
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
    *(uint8_t*)0x7fff001feecf = t107;
    *(uint8_t*)0x7fff001feece = t108;
    *(uint8_t*)0x7fff001feecd = t109;
    *(uint8_t*)0x7fff001feecc = t110;
    *(uint8_t*)0x7fff001feecb = t111;
    *(uint8_t*)0x7fff001feeca = t112;
    *(uint8_t*)0x7fff001feec9 = t113;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t114;
    *(uint8_t*)0x7fff001fee26 = t115;
    *(uint8_t*)0x7fff001fee25 = t116;
    *(uint8_t*)0x7fff001fee24 = t117;
    *(uint8_t*)0x7fff001fee23 = t118;
    *(uint8_t*)0x7fff001fee22 = t119;
    *(uint8_t*)0x7fff001fee21 = t120;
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
    *(uint8_t*)0x7fff001fef2f = t121;
    *(uint8_t*)0x7fff001fef2e = t122;
    *(uint8_t*)0x7fff001fef2d = t123;
    *(uint8_t*)0x7fff001fef2c = t124;
    *(uint8_t*)0x7fff001fef2b = t125;
    *(uint8_t*)0x7fff001fef2a = t126;
    *(uint8_t*)0x7fff001fef29 = t127;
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
    *(uint8_t*)0x7fff001fef3f = t128;
    *(uint8_t*)0x7fff001fef3e = t129;
    *(uint8_t*)0x7fff001fef3d = t130;
    *(uint8_t*)0x7fff001fef3c = t131;
    *(uint8_t*)0x7fff001fef3b = t132;
    *(uint8_t*)0x7fff001fef3a = t133;
    *(uint8_t*)0x7fff001fef39 = t134;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t135;
    *(uint8_t*)0x7fff001fef46 = t136;
    *(uint8_t*)0x7fff001fef45 = t137;
    *(uint8_t*)0x7fff001fef44 = t138;
    *(uint8_t*)0x7fff001fef43 = t139;
    *(uint8_t*)0x7fff001fef42 = t140;
    *(uint8_t*)0x7fff001fef41 = t141;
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
    *(uint8_t*)0x7fff001fef67 = t142;
    *(uint8_t*)0x7fff001fef66 = t143;
    *(uint8_t*)0x7fff001fef65 = t144;
    *(uint8_t*)0x7fff001fef64 = t145;
    *(uint8_t*)0x7fff001fef63 = t146;
    *(uint8_t*)0x7fff001fef62 = t147;
    *(uint8_t*)0x7fff001fef61 = t148;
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
    *(uint8_t*)0x7fff001fef97 = t149;
    *(uint8_t*)0x7fff001fef96 = t150;
    *(uint8_t*)0x7fff001fef95 = t151;
    *(uint8_t*)0x7fff001fef94 = t152;
    *(uint8_t*)0x7fff001fef93 = t153;
    *(uint8_t*)0x7fff001fef92 = t154;
    *(uint8_t*)0x7fff001fef91 = t155;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t156;
    *(uint8_t*)0x7fff001fef9e = t157;
    *(uint8_t*)0x7fff001fef9d = t158;
    *(uint8_t*)0x7fff001fef9c = t159;
    *(uint8_t*)0x7fff001fef9b = t160;
    *(uint8_t*)0x7fff001fef9a = t161;
    *(uint8_t*)0x7fff001fef99 = t162;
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
    *(uint8_t*)0x7fff001fefb7 = t163;
    *(uint8_t*)0x7fff001fefb6 = t164;
    *(uint8_t*)0x7fff001fefb5 = t165;
    *(uint8_t*)0x7fff001fefb4 = t166;
    *(uint8_t*)0x7fff001fefb3 = t167;
    *(uint8_t*)0x7fff001fefb2 = t168;
    *(uint8_t*)0x7fff001fefb1 = t169;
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

    // 0x1403e37af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bc73c0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf2;
    *(uint8_t*)0x7fff001fee46 = 0xcc;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0x19;
    *(uint8_t*)0x7fff001fee43 = 0x4d;
    *(uint8_t*)0x7fff001fee42 = 0xde;
    *(uint8_t*)0x7fff001fee41 = 0x55;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bc73d1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0xea;
    *(uint8_t*)0x7fff001fefdd = 0x92;
    *(uint8_t*)0x7fff001fefdc = 0xdf;
    *(uint8_t*)0x7fff001fefdb = 0x5c;
    *(uint8_t*)0x7fff001fefda = 0xd9;
    *(uint8_t*)0x7fff001fefd9 = 0xa1;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b8243d: push rbp
    *(uint8_t*)0x7fff001fee37 = t142;
    *(uint8_t*)0x7fff001fee36 = t143;
    *(uint8_t*)0x7fff001fee35 = t144;
    *(uint8_t*)0x7fff001fee34 = t145;
    *(uint8_t*)0x7fff001fee33 = t146;
    *(uint8_t*)0x7fff001fee32 = t147;
    *(uint8_t*)0x7fff001fee31 = t148;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b8244c: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0xf2;
    *(uint8_t*)0x7fff001feba6 = 0xcc;
    *(uint8_t*)0x7fff001feba5 = 0x5d;
    *(uint8_t*)0x7fff001feba4 = 0x19;
    *(uint8_t*)0x7fff001feba3 = 0x4d;
    *(uint8_t*)0x7fff001feba2 = 0xde;
    *(uint8_t*)0x7fff001feba1 = 0x55;
    *(uint64_t*)0x7fff001feba0 = v2792;

    // 0x141b82458: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t170;
    *(uint8_t*)0x7fff001fee16 = t171;
    *(uint8_t*)0x7fff001fee15 = t172;
    *(uint8_t*)0x7fff001fee14 = t173;
    *(uint8_t*)0x7fff001fee13 = t174;
    *(uint8_t*)0x7fff001fee12 = t175;
    *(uint8_t*)0x7fff001fee11 = t176;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x141b82461: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t177;
    *(uint8_t*)0x7fff001fec26 = t178;
    *(uint8_t*)0x7fff001fec25 = t179;
    *(uint8_t*)0x7fff001fec24 = t180;
    *(uint8_t*)0x7fff001fec23 = t181;
    *(uint8_t*)0x7fff001fec22 = t182;
    *(uint8_t*)0x7fff001fec21 = t183;
    *(uint64_t*)0x7fff001fec20 = v2818;

    // 0x141b82470: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t184;
    *(uint8_t*)0x7fff001fedee = t185;
    *(uint8_t*)0x7fff001feded = t186;
    *(uint8_t*)0x7fff001fedec = t187;
    *(uint8_t*)0x7fff001fedeb = t188;
    *(uint8_t*)0x7fff001fedea = t189;
    *(uint8_t*)0x7fff001fede9 = t190;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x141b82488: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xebf51e921102f9ce;

    // 0x141b8248e: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v2863;

    // 0x141b824aa: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2876;

    // 0x141b824c1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x7;
    *(uint8_t*)0x7fff001fedae = 0xef;
    *(uint8_t*)0x7fff001fedad = 0x7a;
    *(uint8_t*)0x7fff001fedac = 0x7b;
    *(uint64_t*)0x7fff001feda8 = v2905;

    // 0x141b824cb: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0xa1;
    *(uint8_t*)0x7fff001febfe = 0xea;
    *(uint8_t*)0x7fff001febfd = 0x92;
    *(uint8_t*)0x7fff001febfc = 0xdf;
    *(uint8_t*)0x7fff001febfb = 0x5c;
    *(uint8_t*)0x7fff001febfa = 0xd9;
    *(uint8_t*)0x7fff001febf9 = 0xa1;
    *(uint64_t*)0x7fff001febf8 = v2844;

    // 0x141b824d5: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2895;

    // 0x141b824e9: mov qword ptr [rbp - 0x230], rcx
    *(uint64_t*)0x7fff001fec00 = v2957;

    // 0x141b824f7: mov qword ptr [rbp - 0x318], r12
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x7f;
    *(uint8_t*)0x7fff001feb1c = 0xff;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x1f;
    *(uint8_t*)0x7fff001feb19 = 0xee;
    *(uint64_t*)0x7fff001feb18 = v2673;

    // 0x141b82506: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x40;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x3d;
    *(uint64_t*)0x7fff001feb98 = v2993;

    // 0x141b82515: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t191;
    *(uint8_t*)0x7fff001fedbe = t192;
    *(uint8_t*)0x7fff001fedbd = t193;
    *(uint8_t*)0x7fff001fedbc = t194;
    *(uint8_t*)0x7fff001fedbb = t195;
    *(uint8_t*)0x7fff001fedba = t196;
    *(uint8_t*)0x7fff001fedb9 = t197;
    *(uint64_t*)0x7fff001fedb8 = v3006;

    // 0x141b82521: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t198;
    *(uint8_t*)0x7fff001fedb6 = t199;
    *(uint8_t*)0x7fff001fedb5 = t200;
    *(uint8_t*)0x7fff001fedb4 = t201;
    *(uint8_t*)0x7fff001fedb3 = t202;
    *(uint8_t*)0x7fff001fedb2 = t203;
    *(uint8_t*)0x7fff001fedb1 = t204;
    *(uint64_t*)0x7fff001fedb0 = v3019;

    // 0x141b8252d: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3032;

    // 0x141b8253c: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = t205;
    *(uint8_t*)0x7fff001febae = t206;
    *(uint8_t*)0x7fff001febad = t207;
    *(uint8_t*)0x7fff001febac = t208;
    *(uint8_t*)0x7fff001febab = t209;
    *(uint8_t*)0x7fff001febaa = t210;
    *(uint8_t*)0x7fff001feba9 = t211;
    *(uint64_t*)0x7fff001feba8 = v3045;

    // 0x141b8254b: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3058;

    // 0x141b8255a: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = t212;
    *(uint8_t*)0x7fff001feb16 = t213;
    *(uint8_t*)0x7fff001feb15 = t214;
    *(uint8_t*)0x7fff001feb14 = t215;
    *(uint8_t*)0x7fff001feb13 = t216;
    *(uint8_t*)0x7fff001feb12 = t217;
    *(uint8_t*)0x7fff001feb11 = t218;
    *(uint64_t*)0x7fff001feb10 = v3071;

    // 0x141b82569: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t219;
    *(uint8_t*)0x7fff001feb0e = t220;
    *(uint8_t*)0x7fff001feb0d = t221;
    *(uint8_t*)0x7fff001feb0c = t222;
    *(uint8_t*)0x7fff001feb0b = t223;
    *(uint8_t*)0x7fff001feb0a = t224;
    *(uint8_t*)0x7fff001feb09 = t225;
    *(uint64_t*)0x7fff001feb08 = v3084;

    // 0x141b8258b: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3110;

    // 0x141b82623: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v3206;

    // 0x141b8264c: mov qword ptr [rbp - 0x228], r11
    *(uint64_t*)0x7fff001fec08 = v3262;

    // 0x141b826a1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b826b1: mov qword ptr [rbp - 0x1a8], r14
    *(uint64_t*)0x7fff001fec88 = v3450;

    // 0x141b827bc: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b827c6: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3742;

    // 0x141b827f3: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82804: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x10;

    // 0x141b8283b: mov dword ptr [rbp - 0x220], esi
    *(uint32_t*)0x7fff001fec10 = 0x1;

    // 0x141b82852: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v4007;

    // 0x141b8286a: mov qword ptr [rbp - 0x190], r8
    *(uint64_t*)0x7fff001feca0 = v4041;

    // 0x141b82897: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v4089;

    // 0x141b828a8: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b828c4: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v4166;

    // 0x141b828d5: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b828fe: mov qword ptr [rbp - 0x140], r14
    *(uint64_t*)0x7fff001fecf0 = v4261;

    // 0x141b82905: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82941: mov qword ptr [rbp - 0x218], rdx
    *(uint64_t*)0x7fff001fec18 = v4353;

    // 0x141b82959: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v4388;

    // 0x141b82973: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4432;

    // 0x141b8297a: cmp al, cl
    *(bytes<0>*)<sym> = 0x3;

    // 0x141b8299d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4368;

    // 0x141b829a5: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4532;

    // 0x141b829b1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4491;

    // 0x141b829ca: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4593;

    // 0x141b829fe: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82a07: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82a9f: mov dword ptr [rbp - 0x158], r11d
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141b82aa6: mov dword ptr [rbp - 0x170], esi
    *(uint32_t*)0x7fff001fecc0 = 0x30d;

    // 0x141b82ab1: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4932;

    // 0x141b82ac8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4968;

    // 0x141b82ae8: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82b13: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5090;

    // 0x141b82b1f: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5110;

    // 0x141b82b33: cmp word ptr [rbp - 0x10], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82b45: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82b55: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82b67: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82bbe: cmp dword ptr [rbp - 0xf8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82be8: cmp r9w, word ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = 0x30d;

    // 0x141b82c17: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v5461;

    // 0x141b82c51: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b82ca8: cmp di, r11w
    *(bytes<0>*)<sym> = 0x133;

    // 0x141b82cc1: cmp bx, r12w
    *(bytes<0>*)<sym> = 0xfffa;

    // 0x141b82ccb: cmp bx, r14w
    *(bytes<0>*)<sym> = 0x300;

    // 0x141b82cf0: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x60;

    // 0x141b82cfb: cmp dx, di
    *(bytes<0>*)<sym> = 0x434;

    // 0x141b82d34: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5631;

    // 0x141b82d8a: cmp r14w, bx
    *(bytes<0>*)<sym> = 0xfcf3;

    // 0x141b82d95: cmp cx, bx
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x141b82de5: mov qword ptr [rbp - 0x170], r13
    *(uint64_t*)0x7fff001fecc0 = v6189;

    // 0x141b82e05: cmp cx, dx
    *(bytes<0>*)<sym> = 0xe0;

    // 0x141b82e0c: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v6254;

    // 0x141b82e15: cmp r11w, dx
    *(bytes<0>*)<sym> = 0xf9c0;

    // 0x141b82e1c: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x141b82e3d: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x1b;

    // 0x141b82e5a: cmp ecx, 0x6cd
    *(bytes<0>*)<sym> = 0xfffffd07;

    // 0x141b82e74: cmp word ptr [rbp - 0x40], r12w
    *(bytes<0>*)<sym> = 0xfaf9;

    // 0x141b82e85: cmp word ptr [rbp - 0x170], r12w
    *(bytes<0>*)<sym> = 0xfffa;

    // 0x141b82eb7: mov dword ptr [rbp - 0x200], r13d
    *(uint32_t*)0x7fff001fec30 = 0x1c0;

    // 0x141b82f3c: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v6708;

    // 0x141b82f50: mov dword ptr [rbp - 0x208], eax
    *(uint32_t*)0x7fff001fec28 = 0x332;

    // 0x141b82f62: mov dword ptr [rbp - 0x258], edi
    *(uint32_t*)0x7fff001febd8 = 0x88459;

    // 0x141b82faa: mov dword ptr [rbp - 0x250], r13d
    *(uint32_t*)0x7fff001febe0 = 0x43;

    // 0x141b82fb5: mov dword ptr [rbp - 0x248], r10d
    *(uint32_t*)0x7fff001febe8 = 0x22c4;

    // 0x141b82fbf: cmp edi, eax
    *(bytes<0>*)<sym> = 0x33800;

    // 0x141b82fc5: mov dword ptr [rbp - 0x1f8], r10d
    *(uint32_t*)0x7fff001fec38 = 0x1;

    // 0x141b82fe3: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0xff62;

    // 0x141b82ff6: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x9e;

    // 0x141b83011: cmp r14w, word ptr [rbp - 0x200]
    *(bytes<0>*)<sym> = 0x10;

    // 0x141b8303a: cmp word ptr [rbp - 0x10], r8w
    *(bytes<0>*)<sym> = 0xfff7;

    // 0x141b83052: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x7f7;

    // 0x141b830a4: cmp dword ptr [rbp - 0x258], r12d
    *(bytes<0>*)<sym> = 0x88400;

    // 0x141b830ce: cmp dx, word ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0xfec3;

    // 0x141b830ef: cmp dx, cx
    *(bytes<0>*)<sym> = 0xb2;

    // 0x141b8317d: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b831af: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b831bc: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b831fa: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83202: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8327a: cmp dl, sil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141b83280: cmp sil, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x141b832c4: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v8008;

    // 0x141b832d9: cmp bl, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141b832e4: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83317: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x141b83321: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141b8332f: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8333c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83378: mov qword ptr [rbp - 0x218], r13
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v8034;

    // 0x141b833a7: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b833b3: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b833c7: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b833ce: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83461: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v8650;

    // 0x141b83469: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8696;

    // 0x141b8347d: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b8349b: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b834ab: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8817;

    // 0x141b834f6: cmp edx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x8;

    // 0x141b83513: cmp edi, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8353d: cmp dword ptr [rbp - 0xe8], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83543: mov dword ptr [rax + r9], r8d
    *(uint8_t*)0x7fff001febc3 = 0x70;
    *(uint8_t*)0x7fff001febc2 = 0x5;
    *(uint8_t*)0x7fff001febc1 = 0x2b;
    *(uint8_t*)0x7fff001febc0 = 0x6d;
    *(uint32_t*)0x7fff001febc0 = 0x70052b6d;

    // 0x141b8354b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9005;

    // 0x141b836ad: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b836f1: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v9421;

    // 0x141b83715: mov qword ptr [rbp - 0x250], r14
    *(uint8_t*)0x7fff001febe7 = 0x9a;
    *(uint8_t*)0x7fff001febe6 = 0x73;
    *(uint8_t*)0x7fff001febe5 = 0x53;
    *(uint8_t*)0x7fff001febe4 = 0x66;
    *(uint8_t*)0x7fff001febe3 = 0xb1;
    *(uint8_t*)0x7fff001febe2 = 0x9c;
    *(uint8_t*)0x7fff001febe1 = 0xfe;
    *(uint64_t*)0x7fff001febe0 = v9529;

    // 0x141b83733: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v9110;

    // 0x141b83761: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x1;
    *(uint8_t*)0x7fff001feb23 = 0x40;
    *(uint8_t*)0x7fff001feb22 = 0x1b;
    *(uint8_t*)0x7fff001feb21 = 0xd;
    *(uint64_t*)0x7fff001feb20 = v9612;

    // 0x141b837c6: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x8b;
    *(uint8_t*)0x7fff001fec36 = 0xa2;
    *(uint8_t*)0x7fff001fec35 = 0x33;
    *(uint8_t*)0x7fff001fec34 = 0x5a;
    *(uint8_t*)0x7fff001fec33 = 0xc1;
    *(uint8_t*)0x7fff001fec32 = 0x8e;
    *(uint8_t*)0x7fff001fec31 = 0xf1;
    *(uint64_t*)0x7fff001fec30 = v9726;

    // 0x141b838a1: cmp r9, rcx
    *(bytes<0>*)<sym> = t226;

    // 0x141b838d0: and r9d, esi
    *(bytes<0>*)<sym> = t227;

    // 0x141b838d3: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t228;
    *(uint8_t*)0x7fff001fecc6 = t229;
    *(uint8_t*)0x7fff001fecc5 = t230;
    *(uint8_t*)0x7fff001fecc4 = t231;
    *(uint8_t*)0x7fff001fecc3 = t232;
    *(uint8_t*)0x7fff001fecc2 = t233;
    *(uint8_t*)0x7fff001fecc1 = t234;
    *(uint64_t*)0x7fff001fecc0 = v10039;

    // 0x141b838e4: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = t235;
    *(uint8_t*)0x7fff001fec3e = t236;
    *(uint8_t*)0x7fff001fec3d = t237;
    *(uint8_t*)0x7fff001fec3c = t238;
    *(uint8_t*)0x7fff001fec3b = t239;
    *(uint8_t*)0x7fff001fec3a = t240;
    *(uint8_t*)0x7fff001fec39 = t241;
    *(uint64_t*)0x7fff001fec38 = v10068;

    // 0x141b83983: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10247;

    // 0x141b839a8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10264;

    // 0x141b839be: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7cabc27a981a5a2e;

    // 0x141b83a01: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa14d9d19ca8140b6;

    // 0x141b83a44: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc6a55d3ed01c5c6d;

    // 0x141b83a7f: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10536;

    // 0x141b83a90: mov qword ptr [rbp - 0x258], r15
    *(uint8_t*)0x7fff001febdf = 0xb6;
    *(uint8_t*)0x7fff001febde = 0xa7;
    *(uint8_t*)0x7fff001febdd = 0x9b;
    *(uint8_t*)0x7fff001febdc = 0x4;
    *(uint8_t*)0x7fff001febdb = 0xe5;
    *(uint8_t*)0x7fff001febda = 0xaf;
    *(uint8_t*)0x7fff001febd9 = 0x9b;
    *(uint64_t*)0x7fff001febd8 = v10567;

    // 0x141b83aa0: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v10283;

    // 0x141b83aee: mov qword ptr [rbp - 0x248], r14
    *(uint8_t*)0x7fff001febef = 0xfc;
    *(uint8_t*)0x7fff001febee = 0x9a;
    *(uint8_t*)0x7fff001febed = 0x9e;
    *(uint8_t*)0x7fff001febec = 0x2d;
    *(uint8_t*)0x7fff001febeb = 0xeb;
    *(uint8_t*)0x7fff001febea = 0xcb;
    *(uint8_t*)0x7fff001febe9 = 0x12;
    *(uint64_t*)0x7fff001febe8 = v10683;

    // 0x141b83b85: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10857;

    // 0x141b83b9c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe411681bb0d5a391;

    // 0x141b83be2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1b5c00f6c914d89b;

    // 0x141b83c22: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8de93def7f3c9b57;

    // 0x141b83c62: mov qword ptr [rbp - 0x308], r12
    *(uint8_t*)0x7fff001feb2f = 0x4;
    *(uint8_t*)0x7fff001feb2e = 0x8f;
    *(uint8_t*)0x7fff001feb2d = 0xbb;
    *(uint8_t*)0x7fff001feb2c = 0x9;
    *(uint8_t*)0x7fff001feb2b = 0x73;
    *(uint8_t*)0x7fff001feb2a = 0xd7;
    *(uint8_t*)0x7fff001feb29 = 0xfd;
    *(uint64_t*)0x7fff001feb28 = v11126;

    // 0x141b83cac: mov qword ptr [rbp - 0x220], r13
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v11108;

    // 0x141b83cba: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t242;
    *(uint8_t*)0x7fff001fec0e = t243;
    *(uint8_t*)0x7fff001fec0d = t244;
    *(uint8_t*)0x7fff001fec0c = t245;
    *(uint8_t*)0x7fff001fec0b = t246;
    *(uint8_t*)0x7fff001fec0a = t247;
    *(uint8_t*)0x7fff001fec09 = t248;
    *(uint64_t*)0x7fff001fec08 = v11255;

    // 0x141b83d01: and r8d, 0x386431
    *(bytes<0>*)<sym> = t249;

    // 0x141b83d08: cmp rsi, rcx
    *(bytes<0>*)<sym> = t250;

    // 0x141b83d0b: adc eax, 0
    *(bytes<0>*)<sym> = t251;

    // 0x141b83d11: cmp rsi, rdx
    *(bytes<0>*)<sym> = t252;

    // 0x141b83d14: sbb eax, r8d
    *(bytes<0>*)<sym> = t253;

    // 0x141b83d17: add eax, 0x3c3218
    *(bytes<0>*)<sym> = t254;

    // 0x141b83d45: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11427;

    // 0x141b83d59: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = t255;
    *(uint8_t*)0x7fff001feb36 = t256;
    *(uint8_t*)0x7fff001feb35 = t257;
    *(uint8_t*)0x7fff001feb34 = t258;
    *(uint8_t*)0x7fff001feb33 = t232;
    *(uint8_t*)0x7fff001feb32 = t233;
    *(uint8_t*)0x7fff001feb31 = t234;
    *(uint64_t*)0x7fff001feb30 = v11459;

    // 0x141b83d6e: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = t259;
    *(uint8_t*)0x7fff001feb3e = t260;
    *(uint8_t*)0x7fff001feb3d = t261;
    *(uint8_t*)0x7fff001feb3c = t262;
    *(uint8_t*)0x7fff001feb3b = t263;
    *(uint8_t*)0x7fff001feb3a = t264;
    *(uint8_t*)0x7fff001feb39 = t265;
    *(uint64_t*)0x7fff001feb38 = v11488;

    // 0x141b83d91: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v11517;

    // 0x141b83dac: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t266;
    *(uint8_t*)0x7fff001fee16 = t267;
    *(uint8_t*)0x7fff001fee15 = t268;
    *(uint8_t*)0x7fff001fee14 = t269;
    *(uint8_t*)0x7fff001fee13 = t270;
    *(uint8_t*)0x7fff001fee12 = t271;
    *(uint8_t*)0x7fff001fee11 = t272;
    *(uint64_t*)0x7fff001fee10 = v11540;

    // 0x141b83db3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t273;
    *(uint8_t*)0x7fff001fed7e = t274;
    *(uint8_t*)0x7fff001fed7d = t275;
    *(uint8_t*)0x7fff001fed7c = t276;
    *(uint8_t*)0x7fff001fed7b = t277;
    *(uint8_t*)0x7fff001fed7a = t278;
    *(uint8_t*)0x7fff001fed79 = t279;
    *(uint64_t*)0x7fff001fed78 = v11559;

    // 0x141b83de8: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83dff: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83e2e: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v11728;

    // 0x141b83e37: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83e44: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83e58: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83e66: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83ea5: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83eb6: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83ebf: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b83f16: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x41;
    *(uint8_t*)0x7fff001fed1e = 0x31;
    *(uint8_t*)0x7fff001fed1d = 0xb4;
    *(uint8_t*)0x7fff001fed1c = 0x1c;
    *(uint64_t*)0x7fff001fed18 = v12063;

    // 0x141b83f49: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xa5;
    *(uint8_t*)0x7fff001fed9e = 0xf7;
    *(uint8_t*)0x7fff001fed9d = 0xb9;
    *(uint8_t*)0x7fff001fed9c = 0x1a;
    *(uint64_t*)0x7fff001fed98 = v12125;

    // 0x141b83f87: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v12209;

    // 0x141b83fa6: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v12259;

    // 0x141b83fad: add qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t266;
    *(uint8_t*)0x7fff001fee16 = t267;
    *(uint8_t*)0x7fff001fee15 = t268;
    *(uint8_t*)0x7fff001fee14 = t269;
    *(uint8_t*)0x7fff001fee13 = t270;
    *(uint8_t*)0x7fff001fee12 = t271;
    *(uint8_t*)0x7fff001fee11 = t272;
    *(uint64_t*)0x7fff001fee10 = v11540;

    // 0x141b83fb4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t280;
    *(uint8_t*)0x7fff001fed7e = t281;
    *(uint8_t*)0x7fff001fed7d = t282;
    *(uint8_t*)0x7fff001fed7c = t283;
    *(uint8_t*)0x7fff001fed7b = t284;
    *(uint8_t*)0x7fff001fed7a = t285;
    *(uint8_t*)0x7fff001fed79 = t286;
    *(uint64_t*)0x7fff001fed78 = v12291;

    // 0x141b83fd5: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v12342;

    // 0x141b83fe0: cmp byte ptr [rbp - 0x64], al
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141b83fe7: cmp cl, bl
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141b84017: cmp r15b, bl
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141b84041: cmp r12b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8404b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84059: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84063: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8407b: cmp bl, dil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141b84081: test dl, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x141b840af: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v12707;

    // 0x141b840e6: cmp dword ptr [rbp - 0x88], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b840f3: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84107: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12806;

    // 0x141b84124: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84148: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84188: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84199: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b841a1: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8423a: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t287;
    *(uint8_t*)0x7fff001fec26 = t288;
    *(uint8_t*)0x7fff001fec25 = t289;
    *(uint8_t*)0x7fff001fec24 = t290;
    *(uint8_t*)0x7fff001fec23 = t291;
    *(uint8_t*)0x7fff001fec22 = t292;
    *(uint8_t*)0x7fff001fec21 = t293;
    *(uint64_t*)0x7fff001fec20 = v13282;

    // 0x141b842ae: mov qword ptr [rbp - 0x2f0], r11
    *(uint8_t*)0x7fff001feb47 = t294;
    *(uint8_t*)0x7fff001feb46 = t295;
    *(uint8_t*)0x7fff001feb45 = t296;
    *(uint8_t*)0x7fff001feb44 = t297;
    *(uint8_t*)0x7fff001feb43 = t298;
    *(uint8_t*)0x7fff001feb42 = t299;
    *(uint8_t*)0x7fff001feb41 = t300;
    *(uint64_t*)0x7fff001feb40 = v13419;

    // 0x141b842d1: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = t301;
    *(uint8_t*)0x7fff001feb4e = t302;
    *(uint8_t*)0x7fff001feb4d = t303;
    *(uint8_t*)0x7fff001feb4c = t304;
    *(uint8_t*)0x7fff001feb4b = t305;
    *(uint8_t*)0x7fff001feb4a = t306;
    *(uint8_t*)0x7fff001feb49 = t307;
    *(uint64_t*)0x7fff001feb48 = v13452;

    // 0x141b84355: cmp word ptr [rbp - 0xf8], di
    *(bytes<0>*)<sym> = 0x1fe;

    // 0x141b84379: cmp word ptr [rbp - 0x110], bx
    *(bytes<0>*)<sym> = 0xfdf5;

    // 0x141b84386: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x20b;

    // 0x141b843fc: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v13845;

    // 0x141b8443c: mov qword ptr [rbp - 0x2d8], rdi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v13913;

    // 0x141b84470: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84477: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8448a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84490: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b844b0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8451a: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v14203;

    // 0x141b84524: mov qword ptr [rbp - 0x2d0], r9
    *(uint8_t*)0x7fff001feb67 = t308;
    *(uint8_t*)0x7fff001feb66 = t309;
    *(uint8_t*)0x7fff001feb65 = t310;
    *(uint8_t*)0x7fff001feb64 = t311;
    *(uint8_t*)0x7fff001feb63 = t312;
    *(uint8_t*)0x7fff001feb62 = t313;
    *(uint8_t*)0x7fff001feb61 = t314;
    *(uint64_t*)0x7fff001feb60 = v14218;

    // 0x141b8452e: mov qword ptr [rbp - 0x2c0], r10
    *(uint8_t*)0x7fff001feb77 = t315;
    *(uint8_t*)0x7fff001feb76 = t316;
    *(uint8_t*)0x7fff001feb75 = t317;
    *(uint8_t*)0x7fff001feb74 = t318;
    *(uint8_t*)0x7fff001feb73 = t319;
    *(uint8_t*)0x7fff001feb72 = t320;
    *(uint8_t*)0x7fff001feb71 = t321;
    *(uint64_t*)0x7fff001feb70 = v14237;

    // 0x141b84557: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84561: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84595: cmp bl, r9b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141b8459e: test r12b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x141b845aa: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141b845b5: test cl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141b84626: mov dword ptr [rbp - 0x280], r14d
    *(uint8_t*)0x7fff001febb3 = 0x59;
    *(uint8_t*)0x7fff001febb2 = 0x8b;
    *(uint8_t*)0x7fff001febb1 = 0x2;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x598b0200;

    // 0x141b84636: mov byte ptr [rbp - 0xdd], al
    *(uint8_t*)0x7fff001fed53 = 0xb9;

    // 0x141b84645: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v14650;

    // 0x141b84661: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x9e;
    *(uint8_t*)0x7fff001fecce = 0x56;
    *(uint8_t*)0x7fff001feccd = 0xf6;
    *(uint8_t*)0x7fff001feccc = 0x1c;
    *(uint64_t*)0x7fff001fecc8 = v14501;

    // 0x141b846a5: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v14520;

    // 0x141b846e4: cmp word ptr [rbp - 0x50], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b846f5: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8471c: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v14952;

    // 0x141b847c7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v15212;

    // 0x141b8480e: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v15325;

    // 0x141b84833: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v15376;

    // 0x141b8484f: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v15407;

    // 0x141b84882: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v15479;

    // 0x141b84891: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v15499;

    // 0x141b848df: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v15626;

    // 0x141b848f4: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84904: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84923: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v15731;

    // 0x141b84938: mov dword ptr [rbp - 0x178], ecx
    *(uint32_t*)0x7fff001fecb8 = 0x328;

    // 0x141b84940: cmp word ptr [rbp - 0x188], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84986: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v15861;

    // 0x141b849ab: cmp dword ptr [rbp - 0x5c], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b849d6: cmp word ptr [rbp - 0x160], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b849f0: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b849ff: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84a18: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84a79: cmp eax, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84ad7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v16375;

    // 0x141b84aef: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16416;

    // 0x141b84b10: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16467;

    // 0x141b84b29: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16498;

    // 0x141b84b57: cmp word ptr [rbp - 0x1d0], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84b6a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v16593;

    // 0x141b84b70: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84b9b: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v16658;

    // 0x141b84bb3: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16679;

    // 0x141b84bcf: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v16719;

    // 0x141b84bf5: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v16771;

    // 0x141b84c3a: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x141b84c42: mov dword ptr [rbp - 0x1e0], r10d
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x141b84c57: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84c7b: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v16966;

    // 0x141b84c96: mov dword ptr [rbp - 0x1f0], edx
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x141b84ca5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v17016;

    // 0x141b84cba: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v17049;

    // 0x141b84ccf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v17092;

    // 0x141b84ce4: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v17125;

    // 0x141b84d05: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84d15: cmp word ptr [rbp - 0x20], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84d43: cmp word ptr [rbp - 0x178], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84d59: test r11d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84d9f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17345;

    // 0x141b84db7: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v17450;

    // 0x141b84dcd: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84dd5: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v17498;

    // 0x141b84de8: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84df1: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v17549;

    // 0x141b84e62: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v17723;

    // 0x141b84e83: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v17767;

    // 0x141b84e8c: cmp word ptr [rbp - 0xa8], di
    *(bytes<0>*)<sym> = 0x2a0;

    // 0x141b84e9f: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x560;

    // 0x141b84eba: cmp r13w, di
    *(bytes<0>*)<sym> = 0x5c0;

    // 0x141b84ec1: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x240;

    // 0x141b84ed2: mov dword ptr [rbp - 0x188], eax
    *(uint32_t*)0x7fff001feca8 = 0x1;

    // 0x141b84f15: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v17966;

    // 0x141b84f32: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b84f41: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v18032;

    // 0x141b84f45: cmp si, ax
    *(bytes<0>*)<sym> = 0x200;

    // 0x141b84f95: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85013: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v18327;

    // 0x141b8501a: cmp r14w, si
    *(bytes<0>*)<sym> = 0xff12;

    // 0x141b85034: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b8509c: cmp word ptr [rbp - 0x78], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b850a8: cmp r14w, word ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b850c2: cmp di, word ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b850ca: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b850d5: cmp ax, word ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xfdee;

    // 0x141b85114: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18748;

    // 0x141b85132: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18796;

    // 0x141b85156: mov dword ptr [rbp - 0x28], r13d
    *(uint32_t*)0x7fff001fee08 = 0x43844efe;

    // 0x141b851d7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19052;

    // 0x141b851f0: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v19101;

    // 0x141b85216: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v19164;

    // 0x141b8522a: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v19200;

    // 0x141b8523f: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v19231;

    // 0x141b85275: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0xfc80;

    // 0x141b852c0: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v19395;

    // 0x141b852ca: cmp r10w, si
    *(bytes<0>*)<sym> = 0xfa0e;

    // 0x141b852db: cmp dx, si
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x141b8530c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19507;

    // 0x141b85317: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x1c37c93;

    // 0x141b85327: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x13;

    // 0x141b8533c: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85346: mov dword ptr [rbp - 0x180], ecx
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x141b85365: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v19619;

    // 0x141b8536f: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v19636;

    // 0x141b853be: cmp dx, ax
    *(bytes<0>*)<sym> = 0x480;

    // 0x141b853c4: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x141b853ca: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v19803;

    // 0x141b853d3: cmp si, ax
    *(bytes<0>*)<sym> = 0x700;

    // 0x141b853f0: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v19852;

    // 0x141b8540a: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v19889;

    // 0x141b85411: mov dword ptr [rbp - 0x1e8], ebx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x8;

    // 0x141b85431: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x38;
    *(uint32_t*)0x7fff001fed00 = 0x38;

    // 0x141b8543a: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x7;
    *(uint64_t*)0x7fff001feca8 = v19956;

    // 0x141b85447: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x1a;

    // 0x141b85450: mov dword ptr [rbp - 0x12c], esi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x3;
    *(uint8_t*)0x7fff001fed04 = 0xc;
    *(uint32_t*)0x7fff001fed04 = 0x30c;

    // 0x141b8545b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v20008;

    // 0x141b85499: cmp cx, dx
    *(bytes<0>*)<sym> = 0x80;

    // 0x141b8549f: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint32_t*)0x7fff001fecfc = 0x1;

    // 0x141b854bd: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20147;

    // 0x141b854c6: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20162;

    // 0x141b854cf: cmp dx, si
    *(bytes<0>*)<sym> = 0x60;

    // 0x141b854e9: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20210;

    // 0x141b854f0: shr dword ptr [rbp - 0x50], 5
    *(uint32_t*)0x7fff001fede0 = 0xa;

    // 0x141b854fb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v20239;

    // 0x141b85505: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x26;
    *(uint32_t*)0x7fff001fed54 = 0x26;

    // 0x141b8550e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20270;

    // 0x141b8551a: mov dword ptr [rbp - 0x1d0], edx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x6c;

    // 0x141b85525: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0xd;
    *(uint64_t*)0x7fff001fecb8 = v20303;

    // 0x141b85535: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v20321;

    // 0x141b85545: cmp r13w, dx
    *(bytes<0>*)<sym> = 0xfd40;

    // 0x141b8555e: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85564: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x141b855a5: cmp r11w, cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141b855c1: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b855d3: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b855ef: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85609: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20617;

    // 0x141b8563e: mov dword ptr [rbp - 0x278], eax
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x1f;
    *(uint32_t*)0x7fff001febb8 = 0x1f;

    // 0x141b8564d: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v20706;

    // 0x141b85670: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v20754;

    // 0x141b85682: cmp bx, r15w
    *(bytes<0>*)<sym> = 0xff72;

    // 0x141b8568b: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x141b85699: mov dword ptr [rbp - 0x274], r10d
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x2;
    *(uint8_t*)0x7fff001febbc = 0x2e;
    *(uint32_t*)0x7fff001febbc = 0x22e;

    // 0x141b856a9: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x45;
    *(uint64_t*)0x7fff001feb90 = v20822;

    // 0x141b856b9: cmp word ptr [rbp - 0x90], r15w
    *(bytes<0>*)<sym> = 0xb2;

    // 0x141b856c7: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v20859;

    // 0x141b856e8: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint8_t*)0x7fff001fed08 = 0x53;
    *(uint32_t*)0x7fff001fed08 = 0x253;

    // 0x141b85704: mov dword ptr [rbp - 0x1c8], eax
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x12;
    *(uint32_t*)0x7fff001fec68 = 0x1240;

    // 0x141b8571f: mov dword ptr [rbp - 0x124], eax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint32_t*)0x7fff001fed0c = 0x1;

    // 0x141b8572c: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x45;
    *(uint8_t*)0x7fff001fed10 = 0xc0;
    *(uint32_t*)0x7fff001fed10 = 0x45c0;

    // 0x141b85798: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x2ff;

    // 0x141b857d8: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x7;
    *(uint8_t*)0x7fff001fece9 = 0x5a;
    *(uint32_t*)0x7fff001fece8 = 0x75afc;

    // 0x141b857e1: mov dword ptr [rbp - 0x1b8], r14d
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1;
    *(uint8_t*)0x7fff001fec79 = 0x62;
    *(uint32_t*)0x7fff001fec78 = 0x162fc;

    // 0x141b8580b: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x7;
    *(uint64_t*)0x7fff001fecb0 = v21292;

    // 0x141b85822: mov dword ptr [rbp - 0x240], r15d
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x2;
    *(uint32_t*)0x7fff001febf0 = 0x2b8;

    // 0x141b8582b: cmp word ptr [rbp - 0x1a0], dx
    *(bytes<0>*)<sym> = 0xfd04;

    // 0x141b85837: mov dword ptr [rbp - 0x1a0], ecx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x141b85871: mov dword ptr [rbp - 0x27c], r15d
    *(uint8_t*)0x7fff001febb7 = 0x85;
    *(uint8_t*)0x7fff001febb6 = 0x7d;
    *(uint8_t*)0x7fff001febb5 = 0x26;
    *(uint8_t*)0x7fff001febb4 = 0x1c;
    *(uint32_t*)0x7fff001febb4 = 0x857d261c;

    // 0x141b8587a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v21427;

    // 0x141b85882: mov dword ptr [rbp - 0x11c], r14d
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x2c;
    *(uint32_t*)0x7fff001fed14 = 0x2c;

    // 0x141b85890: mov dword ptr [rbp - 0x19c], ecx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x3;
    *(uint8_t*)0x7fff001fec95 = 0x1f;
    *(uint8_t*)0x7fff001fec94 = 0xf5;
    *(uint32_t*)0x7fff001fec94 = 0x31ff5;

    // 0x141b858a6: cmp r11d, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = 0xffffa800;

    // 0x141b858b0: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x141b858bc: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v21521;

    // 0x141b858d5: cmp word ptr [rbp - 0xa0], di
    *(bytes<0>*)<sym> = 0x333;

    // 0x141b858e6: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x4cd;

    // 0x141b858f3: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x141b858fb: cmp r9w, di
    *(bytes<0>*)<sym> = 0xff6f;

    // 0x141b85904: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x91;

    // 0x141b85972: cmp di, dx
    *(bytes<0>*)<sym> = 0xfe80;

    // 0x141b85981: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21800;

    // 0x141b85985: cmp ax, dx
    *(bytes<0>*)<sym> = 0xff00;

    // 0x141b859da: cmp r15w, dx
    *(bytes<0>*)<sym> = 0xff40;

    // 0x141b859ef: cmp r15w, dx
    *(bytes<0>*)<sym> = 0xfd80;

    // 0x141b85a62: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85a93: cmp r15w, di
    *(bytes<0>*)<sym> = 0xffe9;

    // 0x141b85af6: cmp di, ax
    *(bytes<0>*)<sym> = 0xfdee;

    // 0x141b85afd: cmp dx, word ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x1c0;

    // 0x141b85b08: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x52;

    // 0x141b85b13: cmp ax, word ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x26a;

    // 0x141b85bab: cmp dword ptr [rbp - 0x1b8], ecx
    *(bytes<0>*)<sym> = 0xfffa0800;

    // 0x141b85bdd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v22661;

    // 0x141b85bea: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22684;

    // 0x141b85bff: cmp word ptr [rbp - 0x240], di
    *(bytes<0>*)<sym> = 0xfdd4;

    // 0x141b85c13: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x22c;

    // 0x141b85c23: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x3c;
    *(uint8_t*)0x7fff001fee0a = 0xb1;
    *(uint8_t*)0x7fff001fee09 = 0xa;
    *(uint64_t*)0x7fff001fee08 = v22777;

    // 0x141b85c44: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x1;
    *(uint8_t*)0x7fff001fed82 = 0x4a;
    *(uint8_t*)0x7fff001fed81 = 0x4e;
    *(uint64_t*)0x7fff001fed80 = v22840;

    // 0x141b85c6b: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141b85c85: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141b85c99: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1d;

    // 0x141b85cbe: mov dword ptr [rbp - 0xb8], ebx
    *(uint8_t*)0x7fff001fed7b = 0x72;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x72000000;

    // 0x141b85cd0: mov dword ptr [rbp - 0xd0], r8d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x1e;

    // 0x141b85cdd: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x141b85d02: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141b85d15: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85d3a: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85d53: mov dword ptr [rbp - 0x168], r14d
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x9;

    // 0x141b85d81: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23308;

    // 0x141b85ddc: mov dword ptr [rbp - 0xe8], r12d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141b85df0: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x6;
    *(uint32_t*)0x7fff001fed18 = 0x64f;

    // 0x141b85dfa: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x29;
    *(uint64_t*)0x7fff001fede0 = v23486;

    // 0x141b85e00: cmp r10w, r13w
    *(bytes<0>*)<sym> = 0xf9b1;

    // 0x141b85e07: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v23519;

    // 0x141b85e10: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85e17: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141b85e22: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x141b85e48: mov dword ptr [rbp - 0xa8], r13d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141b85e5b: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141b85e68: mov dword ptr [rbp - 0x88], r9d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141b85e7c: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x19;
    *(uint32_t*)0x7fff001fee2c = 0x19;

    // 0x141b85e82: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x2;
    *(uint32_t*)0x7fff001fed58 = 0x2ee;

    // 0x141b85eb0: cmp si, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85ec0: mov dword ptr [rbp - 0x20], r10d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x5d;
    *(uint32_t*)0x7fff001fee10 = 0x5dc0;

    // 0x141b85ed2: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x141b85edb: cmp si, word ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85ee3: cmp word ptr [rbp - 0xc8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85ef5: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1c0;

    // 0x141b85f19: mov dword ptr [rbp - 0xc8], r9d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141b85f27: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141b85f30: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x141b85f41: mov dword ptr [rbp - 0x38], r11d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141b85f4f: cmp word ptr [rbp - 0x90], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85f75: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141b85f78: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85f83: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x5d;
    *(uint32_t*)0x7fff001fedb8 = 0x5dc0;

    // 0x141b85f9b: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x12;

    // 0x141b85fa9: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141b85fae: cmp r15w, word ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b85fbc: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v24112;

    // 0x141b85fce: mov dword ptr [rbp - 0x10], r15d
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x12;

    // 0x141b85fe3: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;
```
