# Devirtualized pseudocode — chain driver_14047f3f6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047f3f6` |
| seed | `0xbf1b4eaa4630d7dc` |
| insns_emulated | `4000` |
| expected_insns | `1061` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x22676c7969751577` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1028 |
| raw mem_writes | 7149 |
| stmts after lifting | 8177 |
| constant-only writes before fold | 7234 |
| constant-only writes after fold  | 7234 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 6459 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff370
   rcx = 0x190a52d9d45ee249
   rdx = 0x93fe3c40ac019c61
   r12 = 0x600000000400
   r13 = 0xfffe
   rsp = 0x7fff001fef88
   rip = 0x22676c7969751579
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3506)
    t2 = zext<?>(v3511)
    t3 = zext<?>(v3565)
    t4 = zext<?>(v3619)
    t5 = (v4448 - v4148)
    t6 = (v4353 + v4450)
    t7 = (v5749 ^ v5745)
    t8 = (v5751 * v5745)
    t9 = (v5762 >> 0x3c)
   t10 = (v5771 >> 0x20)
   t11 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
   t12 = (v5780 ^ v5758)
   t13 = (v5797 * v5745)
   t14 = (v5810 ^ v5808)
   t15 = (v5814 * v5808)
   t16 = (v5825 >> 0x3c)
   t17 = (v5834 >> 0x20)
   t18 = (v5836 >> (zext<64>(extract<7:0>(v5827)) & 0x3f))
   t19 = (v5843 ^ v5821)
   t20 = (v5850 * v5808)
   t21 = concat(extract<63:8>(v5827), 0x0)
   t22 = (v5857 ^ v5804)
   t23 = concat(0x0, ((v5973 == 1) ? 0x1 : 0x0))
   t24 = (v5992 ^ v5990)
   t25 = (v5994 * v5990)
   t26 = (v6005 >> 0x3c)
   t27 = (v6014 >> 0x20)
   t28 = (v6016 >> (zext<64>(extract<7:0>(v6007)) & 0x3f))
   t29 = (v6023 ^ v6001)
   t30 = (v6030 * v5990)
   t31 = (v6037 ^ v5804)
   t32 = concat(0x18a450f3fbbc84, ((v6056 == 1) ? 0x1 : 0x0))
   t33 = (v6066 ^ v6064)
   t34 = (v6068 * v6064)
   t35 = (v6079 >> 0x3c)
   t36 = (v6088 >> 0x20)
   t37 = (v6090 >> (zext<64>(extract<7:0>(v6081)) & 0x3f))
   t38 = (v6097 ^ v6075)
   t39 = (v6104 * v6064)
   t40 = zext<?>(v6115)
   t41 = concat(extract<63:8>(v6116), (((v5973 == 1) ? 0x1 : 0x0) & ((v6056 == 1) ? 0x1 : 0x0)))
   t42 = concat(extract<63:8>(v6116), 0x0)
   t43 = (v6111 ^ v5804)
   t44 = concat(0x0, ((v6154 == 1) ? 0x1 : 0x0))
   t45 = (v6160 ^ v6158)
   t46 = (v6162 * v6158)
   t47 = (v6173 >> 0x3c)
   t48 = (v6184 >> 0x20)
   t49 = (v6186 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
   t50 = (v6193 ^ v6169)
   t51 = (v6217 * v6158)
   t52 = (v6224 ^ v5804)
   t53 = (v6280 + v6272)
   t54 = (v3493 + v4240)
   t55 = zext<?>(v6586)
   t56 = extract<63:0>(v3565)
   t57 = -(v6589)
   t58 = extract<63:0>(v6586)
   t59 = -((v6601 + zext<?>(v6595)))
   t60 = concat(0x0, (((v6154 == 1) ? 0x1 : 0x0) & ((v6056 == 1) ? 0x1 : 0x0)))
   t61 = (v6601 + zext<?>(v6781))
   t62 = (v6878 - v6849)
   t63 = zext<?>(v7003)
   t64 = extract<63:0>(v3619)
   t65 = -(v7010)
   t66 = extract<63:0>(v7003)
   t67 = -((v7022 + zext<?>(v7016)))
   t68 = (v7022 + zext<?>(v7090))
   t69 = (v7183 & 0xffffffffffff0000)
   t70 = (v7192 | v7185)
   t71 = (v7181 - v7194)
   t72 = (v7255 + v3866)
   t73 = (v7291 - v7231)
   t74 = (v7293 - v7271)
   t75 = (v7321 + v7313)
   t76 = (v7340 - v7333)
   t77 = (v7350 + v7342)
   t78 = zext<?>(v7525)
   t79 = extract<63:0>(v3506)
   t80 = -(v7528)
   t81 = extract<63:0>(v7525)
   t82 = -((v7540 + zext<?>(v7534)))
   t83 = (v7540 + zext<?>(v7586))
   t84 = zext<?>(v7793)
   t85 = extract<63:0>(v3511)
   t86 = -(v7796)
   t87 = extract<63:0>(v7793)
   t88 = -((v7808 + zext<?>(v7802)))
   t89 = (v7808 + zext<?>(v7841))
   t90 = (v7929 - v7905)
   t91 = (v7949 + v7947)
   t92 = zext<?>(v8238)
   t93 = zext<?>(v8251)
   t94 = zext<?>(v8292)
   t95 = zext<?>(v8297)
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
  t180 = extract<63:56>(v3296)
  t181 = extract<55:48>(v3296)
  t182 = extract<47:40>(v3296)
  t183 = extract<39:32>(v3296)
  t184 = extract<31:24>(v3296)
  t185 = extract<23:16>(v3296)
  t186 = extract<15:8>(v3296)
  t187 = extract<63:56>(v3309)
  t188 = extract<55:48>(v3309)
  t189 = extract<47:40>(v3309)
  t190 = extract<39:32>(v3309)
  t191 = extract<31:24>(v3309)
  t192 = extract<23:16>(v3309)
  t193 = extract<15:8>(v3309)
  t194 = extract<63:56>(v3363)
  t195 = extract<55:48>(v3363)
  t196 = extract<47:40>(v3363)
  t197 = extract<39:32>(v3363)
  t198 = extract<31:24>(v3363)
  t199 = extract<23:16>(v3363)
  t200 = extract<15:8>(v3363)
  t201 = extract<63:56>(v3376)
  t202 = extract<55:48>(v3376)
  t203 = extract<47:40>(v3376)
  t204 = extract<39:32>(v3376)
  t205 = extract<31:24>(v3376)
  t206 = extract<23:16>(v3376)
  t207 = extract<15:8>(v3376)
  t208 = extract<63:56>(v3389)
  t209 = extract<55:48>(v3389)
  t210 = extract<47:40>(v3389)
  t211 = extract<39:32>(v3389)
  t212 = extract<31:24>(v3389)
  t213 = extract<23:16>(v3389)
  t214 = extract<15:8>(v3389)
  t215 = extract<63:56>(v3402)
  t216 = extract<55:48>(v3402)
  t217 = extract<47:40>(v3402)
  t218 = extract<39:32>(v3402)
  t219 = extract<31:24>(v3402)
  t220 = extract<23:16>(v3402)
  t221 = extract<15:8>(v3402)
  t222 = extract<63:56>(v3415)
  t223 = extract<55:48>(v3415)
  t224 = extract<47:40>(v3415)
  t225 = extract<39:32>(v3415)
  t226 = extract<31:24>(v3415)
  t227 = extract<23:16>(v3415)
  t228 = extract<15:8>(v3415)
  t229 = extract<63:56>(v3454)
  t230 = extract<55:48>(v3454)
  t231 = extract<47:40>(v3454)
  t232 = extract<39:32>(v3454)
  t233 = extract<31:24>(v3454)
  t234 = extract<23:16>(v3454)
  t235 = extract<15:8>(v3454)
  t236 = extract<63:56>(v3493)
  t237 = extract<55:48>(v3493)
  t238 = extract<47:40>(v3493)
  t239 = extract<39:32>(v3493)
  t240 = extract<31:24>(v3493)
  t241 = extract<23:16>(v3493)
  t242 = extract<15:8>(v3493)
  t243 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041, v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t244 = concat(v1087, v1085, v1083, v1081, v1079, v1077, v1075, v1073, v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t245 = concat(v1119, v1117, v1115, v1113, v1111, v1109, v1107, v1105, v1103, v1101, v1099, v1097, v1095, v1093, v1091, v1089)
  t246 = concat(v1151, v1149, v1147, v1145, v1143, v1141, v1139, v1137, v1135, v1133, v1131, v1129, v1127, v1125, v1123, v1121)
  t247 = extract<63:56>((v3493 + v4240))
  t248 = extract<55:48>((v3493 + v4240))
  t249 = extract<47:40>((v3493 + v4240))
  t250 = extract<39:32>((v3493 + v4240))
  t251 = extract<31:24>((v3493 + v4240))
  t252 = extract<23:16>((v3493 + v4240))
  t253 = extract<15:8>((v3493 + v4240))
  t254 = extract<63:56>(v4450)
  t255 = extract<55:48>(v4450)
  t256 = extract<47:40>(v4450)
  t257 = extract<39:32>(v4450)
  t258 = extract<31:24>(v4450)
  t259 = extract<23:16>(v4450)
  t260 = extract<15:8>(v4450)
  t261 = (v5951 - v5958)
  t262 = (v6041 - v6048)
  t263 = ((v6056 == 1) ? 0x1 : 0x0)
  t264 = extract<31:0>(v5977)
  t265 = (v6132 - v6139)
  t266 = extract<63:56>(v6228)
  t267 = extract<55:48>(v6228)
  t268 = extract<47:40>(v6228)
  t269 = extract<39:32>(v6228)
  t270 = extract<31:24>(v6228)
  t271 = extract<23:16>(v6228)
  t272 = extract<15:8>(v6228)
  t273 = concat(extract<31:0>((v3565 >> 0x60)), extract<31:0>((v3565 >> 0x40)), extract<31:0>((v3565 >> 0x60)), extract<31:0>((v3565 >> 0x40)))
  t274 = extract<63:56>(v6787)
  t275 = extract<55:48>(v6787)
  t276 = extract<47:40>(v6787)
  t277 = extract<39:32>(v6787)
  t278 = extract<31:24>(v6787)
  t279 = extract<23:16>(v6787)
  t280 = extract<15:8>(v6787)
  t281 = concat(extract<31:0>((v3619 >> 0x60)), extract<31:0>((v3619 >> 0x40)), extract<31:0>((v3619 >> 0x60)), extract<31:0>((v3619 >> 0x40)))
  t282 = extract<63:56>(v7006)
  t283 = extract<55:48>(v7006)
  t284 = extract<47:40>(v7006)
  t285 = extract<39:32>(v7006)
  t286 = extract<31:24>(v7006)
  t287 = extract<23:16>(v7006)
  t288 = extract<15:8>(v7006)
  t289 = extract<63:56>(v7096)
  t290 = extract<55:48>(v7096)
  t291 = extract<47:40>(v7096)
  t292 = extract<39:32>(v7096)
  t293 = extract<31:24>(v7096)
  t294 = extract<23:16>(v7096)
  t295 = extract<15:8>(v7096)
  t296 = extract<63:56>(v7434)
  t297 = extract<55:48>(v7434)
  t298 = extract<47:40>(v7434)
  t299 = extract<39:32>(v7434)
  t300 = extract<31:24>(v7434)
  t301 = extract<23:16>(v7434)
  t302 = extract<15:8>(v7434)
  t303 = concat(extract<31:0>((v3506 >> 0x60)), extract<31:0>((v3506 >> 0x40)), extract<31:0>((v3506 >> 0x60)), extract<31:0>((v3506 >> 0x40)))
  t304 = extract<63:56>(v7592)
  t305 = extract<55:48>(v7592)
  t306 = extract<47:40>(v7592)
  t307 = extract<39:32>(v7592)
  t308 = extract<31:24>(v7592)
  t309 = extract<23:16>(v7592)
  t310 = extract<15:8>(v7592)
  t311 = concat(extract<31:0>((v3511 >> 0x60)), extract<31:0>((v3511 >> 0x40)), extract<31:0>((v3511 >> 0x60)), extract<31:0>((v3511 >> 0x40)))
  t312 = extract<63:56>(v7847)
  t313 = extract<55:48>(v7847)
  t314 = extract<47:40>(v7847)
  t315 = extract<39:32>(v7847)
  t316 = extract<31:24>(v7847)
  t317 = extract<23:16>(v7847)
  t318 = extract<15:8>(v7847)
  t319 = concat(v6796, v6797, v6798, v6799, v6800, v6801, v6802, v6803, v6807, v6808, v6809, v6810, v6811, v6812, v6813, v6814)
  t320 = concat(v7105, v7106, v7107, v7108, v7109, v7110, v7111, v7112, v7116, v7117, v7118, v7119, v7120, v7121, v7122, v7123)
  t321 = concat(v7601, v7602, v7603, v7604, v7605, v7606, v7607, v7608, v7612, v7613, v7614, v7615, v7616, v7617, v7618, v7619)
  t322 = concat(v7856, v7857, v7858, v7859, v7860, v7861, v7862, v7863, v7867, v7868, v7869, v7870, v7871, v7872, v7873, v7874)
  t323 = extract<63:56>(v8249)
  t324 = extract<55:48>(v8249)
  t325 = extract<47:40>(v8249)
  t326 = extract<39:32>(v8249)
  t327 = extract<31:24>(v8249)
  t328 = extract<23:16>(v8249)
  t329 = extract<15:8>(v8249)
  t330 = extract<63:56>(v8258)
  t331 = extract<55:48>(v8258)
  t332 = extract<47:40>(v8258)
  t333 = extract<39:32>(v8258)
  t334 = extract<31:24>(v8258)
  t335 = extract<23:16>(v8258)
  t336 = extract<15:8>(v8258)
  t337 = extract<63:56>(v8280)
  t338 = extract<55:48>(v8280)
  t339 = extract<47:40>(v8280)
  t340 = extract<39:32>(v8280)
  t341 = extract<31:24>(v8280)
  t342 = extract<23:16>(v8280)
  t343 = extract<15:8>(v8280)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b7aa06: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bb3d14: mov rbp, rsp
    rbp = v2770;

    // 0x140bb3d1e: mov r13, r12
    r13 = v2673;

    // 0x140bb3d26: mov rax, qword ptr [r13 + 0xf0]
    rax = v2406;

    // 0x140bb3d37: mov r15, qword ptr [r13 + 0x198]
    r15 = v2731;

    // 0x140bb3d5b: mov rdx, rax
    rdx = v2796;

    // 0x140bb3d5e: xor rdx, r9
    rdx = v2829;

    // 0x140bb3d65: mov rcx, rdx
    rcx = v2840;

    // 0x140bb3d6c: mov rsi, rdx
    rsi = v2840;

    // 0x140bb3d83: mov r11, rax
    r11 = v2796;

    // 0x140bb3d86: xor r11, r10
    r11 = v2876;

    // 0x140bb3d8d: mov rcx, r11
    rcx = v2887;

    // 0x140bb3d94: mov rdx, r11
    rdx = v2887;

    // 0x140bb3db3: mov r11, rax
    r11 = v2796;

    // 0x140bb3db6: mov rbx, rax
    rbx = v2796;

    // 0x140bb3dbd: xor r11, r10
    r11 = v2931;

    // 0x140bb3dc4: mov rcx, r11
    rcx = v2955;

    // 0x140bb3dcb: mov r9, r11
    r9 = v2955;

    // 0x140bb3de2: xor rbx, r11
    rbx = v2991;

    // 0x140bb3de9: mov rcx, rbx
    rcx = v3000;

    // 0x140bb3df0: mov r14, rbx
    r14 = v3000;

    // 0x140bb3e01: mov rcx, rdi
    rcx = v2827;

    // 0x140bb3e39: mov r14, r11
    r14 = v3119;

    // 0x140bb3e85: mov r10, r8
    r10 = v2800;

    // 0x140bb3e9f: add rdx, r11
    rdx = v3230;

    // 0x140bb3eb4: mov r10, qword ptr [r13]
    r10 = v2710;

    // 0x140bb3eca: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x140bb3ed5: mov r10, qword ptr [r13 + 0x50]
    r10 = v2054;

    // 0x140bb3ef6: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x140bb3efd: mov r10, qword ptr [r13 + 0xc0]
    r10 = v2390;

    // 0x140bb3f0b: mov r10, qword ptr [r13 + 0xe8]
    r10 = v2051;

    // 0x140bb3f19: mov r10, qword ptr [r13 + 0xf8]
    r10 = v2053;

    // 0x140bb3f27: mov r10, qword ptr [r13 + 0x100]
    r10 = v2055;

    // 0x140bb3f35: mov r10, qword ptr [r13 + 0x150]
    r10 = v2403;

    // 0x140bb3f43: mov r10, qword ptr [r13 + 0x158]
    r10 = v2059;

    // 0x140bb3f6a: mov r10, qword ptr [r13 + 0x170]
    r10 = v2049;

    // 0x140bb3f94: mov r10, qword ptr [r13 + 8]
    r10 = v2048;

    // 0x140bb3f9c: movdqu xmm1, xmmword ptr [rcx + r12]
    zmm1 = t1;

    // 0x140bb3fac: movdqu xmm0, xmmword ptr [r10 + rdx]
    zmm0 = t2;

    // 0x140bb3fbf: mov r10, r8
    r10 = v2800;

    // 0x140bb3fd9: add rdx, r11
    rdx = v3547;

    // 0x140bb3fe6: movdqu xmm3, xmmword ptr [r10 + rdx]
    zmm3 = t3;

    // 0x140bb3ff9: mov r10, r8
    r10 = v2800;

    // 0x140bb4013: add rdx, r11
    rdx = v3601;

    // 0x140bb4020: movdqu xmm2, xmmword ptr [r10 + rdx]
    zmm2 = t4;

    // 0x140bb403a: mov rsi, r13
    rsi = v3631;

    // 0x140bb4040: mov r11, rsi
    r11 = v3635;

    // 0x140bb405a: add r10, rbx
    r10 = v3667;

    // 0x140bb407a: mov r11, rsi
    r11 = v3635;

    // 0x140bb4094: add r10, rbx
    r10 = v3737;

    // 0x140bb40b4: mov r11, rsi
    r11 = v3635;

    // 0x140bb40ce: add r10, rbx
    r10 = v3807;

    // 0x140bb4165: add rcx, r10
    rcx = v3998;

    // 0x140bb4199: mov rcx, rsi
    rcx = v3635;

    // 0x140bb41b3: add r8, r9
    r8 = v4085;

    // 0x140bb41e0: mov r11, rax
    r11 = v3348;

    // 0x140bb4204: lea r9, [rcx + r8]
    r9 = v4180;

    // 0x140bb421c: mov r9, rdx
    r9 = v4169;

    // 0x140bb422a: mov rbx, r14
    rbx = v4045;

    // 0x140bb425e: or rcx, r10
    rcx = v4186;

    // 0x140bb4261: mov rdx, r13
    rdx = v3631;

    // 0x140bb4267: mov rax, rdi
    rax = v2827;

    // 0x140bb429c: mov r10, rax
    r10 = v4323;

    // 0x140bb42b5: sub r8, r12
    r8 = v4402;

    // 0x140bb42d2: mov r14, rax
    r14 = v4444;

    // 0x140bb42d5: mov rax, qword ptr [rbp - 0xa8]
    rax = v3389;

    // 0x140bb42dc: sub rax, r11
    rax = t5;

    // 0x140bb42e6: add rdi, rax
    rdi = t6;

    // 0x140bb42e9: sub rdi, r12
    rdi = v4469;

    // 0x140bb42f6: add rcx, r12
    rcx = v4485;

    // 0x140bb42f9: sub rdi, r8
    rdi = v4477;

    // 0x140bb42fc: add rcx, r8
    rcx = v4504;

    // 0x140bb4307: add rcx, rdi
    rcx = v4520;

    // 0x140bb434d: add r9, rax
    r9 = v4568;

    // 0x140bb4374: sub rcx, rax
    rcx = v4645;

    // 0x140bb4387: add r9, rax
    r9 = v4671;

    // 0x140bb438e: add r9, rdx
    r9 = v4679;

    // 0x140bb43a2: mov r11, r15
    r11 = v2808;

    // 0x140bb43ac: mov rcx, rdi
    rcx = v4553;

    // 0x140bb43d0: add rcx, rdx
    rcx = v4751;

    // 0x140bb43e1: mov r15, qword ptr [rbp - 0x70]
    r15 = v2796;

    // 0x140bb43e5: mov rdx, r15
    rdx = v4784;

    // 0x140bb43e8: xor rdx, rax
    rdx = v4782;

    // 0x140bb43ef: mov rcx, rdx
    rcx = v4795;

    // 0x140bb43f6: mov rsi, rdx
    rsi = v4795;

    // 0x140bb440b: mov r9, rsi
    r9 = v4835;

    // 0x140bb441f: mov rdx, r15
    rdx = v4784;

    // 0x140bb4422: xor rdx, rax
    rdx = v4855;

    // 0x140bb4429: mov rcx, rdx
    rcx = v4866;

    // 0x140bb4430: mov rdi, rdx
    rdi = v4866;

    // 0x140bb4447: mov r8, r15
    r8 = v4784;

    // 0x140bb444a: xor r8, rsi
    r8 = v4902;

    // 0x140bb4451: mov rcx, r8
    rcx = v4913;

    // 0x140bb4458: mov rdx, r8
    rdx = v4913;

    // 0x140bb4495: sub rax, rsi
    rax = v4991;

    // 0x140bb44c3: mov r8, r15
    r8 = v4784;

    // 0x140bb44c6: xor r8, rdi
    r8 = v5041;

    // 0x140bb44cd: mov rcx, r8
    rcx = v5052;

    // 0x140bb44d4: mov r9, r8
    r9 = v5052;

    // 0x140bb4507: mov r8, r15
    r8 = v4784;

    // 0x140bb450a: xor r8, rdi
    r8 = v5115;

    // 0x140bb4511: mov rcx, r8
    rcx = v5126;

    // 0x140bb4518: mov r9, r8
    r9 = v5126;

    // 0x140bb454b: mov r8, r15
    r8 = v4784;

    // 0x140bb454e: xor r8, rdi
    r8 = v5189;

    // 0x140bb4555: mov rcx, r8
    rcx = v5200;

    // 0x140bb455c: mov r9, r8
    r9 = v5200;

    // 0x140bb4577: add rax, rsi
    rax = v4967;

    // 0x140bb457a: mov rcx, r9
    rcx = v5240;

    // 0x140bb457d: sub rcx, rax
    rcx = v5266;

    // 0x140bb459b: mov r8, rcx
    r8 = v5304;

    // 0x140bb45af: mov rdi, r15
    rdi = v4784;

    // 0x140bb45b2: xor rdi, rsi
    rdi = v5324;

    // 0x140bb45b9: mov rcx, rdi
    rcx = v5335;

    // 0x140bb45c0: mov rdx, rdi
    rdx = v5335;

    // 0x140bb45ce: add r9, rax
    r9 = v5258;

    // 0x140bb45e2: mov rsi, r15
    rsi = v4784;

    // 0x140bb45e5: mov r8, r15
    r8 = v4784;

    // 0x140bb45e8: xor rsi, rax
    rsi = v5387;

    // 0x140bb45ef: mov rcx, rsi
    rcx = v5400;

    // 0x140bb45f6: mov rdi, rsi
    rdi = v5400;

    // 0x140bb4607: mov r15, qword ptr [rbp - 0x68]
    r15 = v4400;

    // 0x140bb460e: mov r13, r11
    r13 = v4719;

    // 0x140bb4622: sub r11, r9
    r11 = v5464;

    // 0x140bb464e: mov rsi, r8
    rsi = v5391;

    // 0x140bb4651: xor rsi, rax
    rsi = v5512;

    // 0x140bb4658: mov rcx, rsi
    rcx = v5523;

    // 0x140bb465f: mov rdi, rsi
    rdi = v5523;

    // 0x140bb468e: mov rsi, r8
    rsi = v5391;

    // 0x140bb4691: xor rsi, rax
    rsi = v5584;

    // 0x140bb4698: mov rcx, rsi
    rcx = v5595;

    // 0x140bb469f: mov rdi, rsi
    rdi = v5595;

    // 0x140bb46d0: mov rdi, r8
    rdi = v5391;

    // 0x140bb46d3: xor rdi, rax
    rdi = v5658;

    // 0x140bb46da: mov rcx, rdi
    rcx = v5669;

    // 0x140bb46e1: mov rsi, rdi
    rsi = v5669;

    // 0x140bb46e8: shr rsi, cl
    rsi = v5684;

    // 0x140bb46f5: sub rsi, r9
    rsi = v5709;

    // 0x140bb46f8: mov r14, r9
    r14 = v5368;

    // 0x140bb46fb: sub rsi, r11
    rsi = v5716;

    // 0x140bb470c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3415;

    // 0x140bb4710: mov rdi, r8
    rdi = v5747;

    // 0x140bb4713: xor rdi, rdx
    rdi = t7;

    // 0x140bb4716: imul rdi, rdx
    rdi = t8;

    // 0x140bb471a: mov rcx, rdi
    rcx = v5758;

    // 0x140bb471d: shr rcx, 0x3c
    rcx = t9;

    // 0x140bb4721: mov rax, rdi
    rax = v5758;

    // 0x140bb4724: shr rax, 0x20
    rax = t10;

    // 0x140bb4728: shr rax, cl
    rax = t11;

    // 0x140bb4738: xor rax, rdi
    rax = t12;

    // 0x140bb473b: imul rax, rdx
    rax = t13;

    // 0x140bb4749: mov rsi, r8
    rsi = v5747;

    // 0x140bb474c: mov r12, r8
    r12 = v5747;

    // 0x140bb474f: xor rsi, rdx
    rsi = t14;

    // 0x140bb4752: imul rsi, rdx
    rsi = t15;

    // 0x140bb4756: mov rcx, rsi
    rcx = v5821;

    // 0x140bb4759: shr rcx, 0x3c
    rcx = t16;

    // 0x140bb475d: mov r9, rsi
    r9 = v5821;

    // 0x140bb4760: shr r9, 0x20
    r9 = t17;

    // 0x140bb4764: shr r9, cl
    r9 = t18;

    // 0x140bb4767: xor r9, rsi
    r9 = t19;

    // 0x140bb476a: imul r9, rdx
    r9 = t20;

    // 0x140bb476e: mov cl, byte ptr [rbp - 1]
    rcx = t21;

    // 0x140bb4771: and cl, byte ptr [rbp - 2]
    rcx = t21;

    // 0x140bb4774: and cl, bl
    rcx = t21;

    // 0x140bb4784: mov r8, qword ptr [rbp - 0x20]
    r8 = v4446;

    // 0x140bb4792: add rsi, r14
    rsi = v5724;

    // 0x140bb4795: mov r11, r14
    r11 = v5724;

    // 0x140bb47a2: sub rdi, rsi
    rdi = v5924;

    // 0x140bb47b0: xor r9, rax
    r9 = t22;

    // 0x140bb47c2: sete dl
    rdx = t23;

    // 0x140bb47c5: mov r15, rdx
    r15 = v5975;

    // 0x140bb47d6: mov r9, r12
    r9 = v5812;

    // 0x140bb47d9: xor r9, rdx
    r9 = t24;

    // 0x140bb47dc: imul r9, rdx
    r9 = t25;

    // 0x140bb47e0: mov rcx, r9
    rcx = v6001;

    // 0x140bb47e3: shr rcx, 0x3c
    rcx = t26;

    // 0x140bb47e7: mov rbx, r9
    rbx = v6001;

    // 0x140bb47ea: shr rbx, 0x20
    rbx = t27;

    // 0x140bb47ee: shr rbx, cl
    rbx = t28;

    // 0x140bb47f1: xor rbx, r9
    rbx = t29;

    // 0x140bb47f4: imul rbx, rdx
    rbx = t30;

    // 0x140bb47f8: xor rbx, rax
    rbx = t31;

    // 0x140bb4808: sete r13b
    r13 = t32;

    // 0x140bb481a: mov rbx, r12
    rbx = v5812;

    // 0x140bb481d: xor rbx, rdx
    rbx = t33;

    // 0x140bb4820: imul rbx, rdx
    rbx = t34;

    // 0x140bb4824: mov rcx, rbx
    rcx = v6075;

    // 0x140bb4827: shr rcx, 0x3c
    rcx = t35;

    // 0x140bb482b: mov r9, rbx
    r9 = v6075;

    // 0x140bb482e: shr r9, 0x20
    r9 = t36;

    // 0x140bb4832: shr r9, cl
    r9 = t37;

    // 0x140bb4835: xor r9, rbx
    r9 = t38;

    // 0x140bb4838: imul r9, rdx
    r9 = t39;

    // 0x140bb483c: mov edx, r15d
    rdx = t40;

    // 0x140bb483f: and dl, r13b
    rdx = t41;

    // 0x140bb4842: and dl, r8b
    rdx = t42;

    // 0x140bb4845: xor r9, rax
    r9 = t43;

    // 0x140bb4857: sete bl
    rbx = t44;

    // 0x140bb4864: mov r9, r12
    r9 = v5812;

    // 0x140bb4867: xor r9, r8
    r9 = t45;

    // 0x140bb486a: imul r9, r8
    r9 = t46;

    // 0x140bb486e: mov rcx, r9
    rcx = v6169;

    // 0x140bb4871: shr rcx, 0x3c
    rcx = t47;

    // 0x140bb4875: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2792;

    // 0x140bb487c: mov r13, r9
    r13 = v6169;

    // 0x140bb487f: shr r13, 0x20
    r13 = t48;

    // 0x140bb4883: shr r13, cl
    r13 = t49;

    // 0x140bb4890: mov r15, qword ptr [rbp - 0x18]
    r15 = v4763;

    // 0x140bb4894: mov r14, qword ptr [rbp - 0x38]
    r14 = v4691;

    // 0x140bb489c: xor r13, r9
    r13 = t50;

    // 0x140bb489f: imul r13, r8
    r13 = t51;

    // 0x140bb48a3: xor r13, rax
    r13 = t52;

    // 0x140bb48aa: mov rax, r13
    rax = v6228;

    // 0x140bb48ad: sub rax, r11
    rax = v6246;

    // 0x140bb48b0: sub rax, qword ptr [rbp - 0x30]
    rax = v6248;

    // 0x140bb48b4: sub rax, r10
    rax = v6256;

    // 0x140bb48b7: sub rax, rdi
    rax = v6264;

    // 0x140bb48c4: add rcx, rax
    rcx = t53;

    // 0x140bb48c7: add rsi, qword ptr [rbp - 0xa0]
    rsi = v3270;

    // 0x140bb48ce: add rsi, rdi
    rsi = v6290;

    // 0x140bb48e7: mov r11, rdx
    r11 = v6318;

    // 0x140bb48ee: add rax, rcx
    rax = v6308;

    // 0x140bb48f1: mov r9, rax
    r9 = v6342;

    // 0x140bb490a: add rax, qword ptr [rbp - 0xd8]
    rax = v4169;

    // 0x140bb491b: mov r15, qword ptr [rbp - 0x58]
    r15 = v4719;

    // 0x140bb492f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4240;

    // 0x140bb494e: add rax, rdx
    rax = v6369;

    // 0x140bb4951: mov rsi, qword ptr [rbp - 0x28]
    rsi = t54;

    // 0x140bb4955: sub rsi, rdx
    rsi = v6437;

    // 0x140bb4958: sub rcx, rdx
    rcx = v6417;

    // 0x140bb495b: mov r8, qword ptr [rbp - 0x88]
    r8 = v5304;

    // 0x140bb4962: or r8, qword ptr [rbp - 0x80]
    r8 = v5879;

    // 0x140bb4966: mov r10, r8
    r10 = v6457;

    // 0x140bb4969: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5474;

    // 0x140bb496d: or r10, rdx
    r10 = v6466;

    // 0x140bb4974: mov rdx, rsi
    rdx = v6439;

    // 0x140bb4977: mov rdi, rsi
    rdi = v6439;

    // 0x140bb497e: sub rcx, rdx
    rcx = v6447;

    // 0x140bb498e: add rax, rdx
    rax = v6429;

    // 0x140bb4991: mov rcx, rdi
    rcx = v6488;

    // 0x140bb4994: sub rcx, rdx
    rcx = v6520;

    // 0x140bb4997: mov r13, qword ptr [rbp - 0x60]
    r13 = v5934;

    // 0x140bb499f: add rax, rsi
    rax = v6512;

    // 0x140bb49a2: sub rcx, rsi
    rcx = v6522;

    // 0x140bb49a9: add rcx, rax
    rcx = v6536;

    // 0x140bb49b5: pshufd xmm4, xmm3, 0xee
    zmm4 = t55;

    // 0x140bb49ba: movq r14, xmm3
    r14 = t56;

    // 0x140bb49bf: mov r10, qword ptr [rbp - 0x108]
    r10 = v3283;

    // 0x140bb49c6: sub r10, r14
    r10 = t57;

    // 0x140bb49c9: movq r11, xmm4
    r11 = t58;

    // 0x140bb49ce: mov r9, qword ptr [rbp - 0x110]
    r9 = v3257;

    // 0x140bb49d5: sbb r9, r11
    r9 = t59;

    // 0x140bb49e4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4381;

    // 0x140bb49f0: mov rdi, r15
    rdi = v6379;

    // 0x140bb49f6: mov r15, qword ptr [rbp - 0x20]
    r15 = v4446;

    // 0x140bb4a02: mov rax, qword ptr [rbp - 0x68]
    rax = v4400;

    // 0x140bb4a1a: and bl, byte ptr [rbp - 3]
    rbx = t60;

    // 0x140bb4a23: mov rax, qword ptr [rbp - 0x40]
    rax = v5975;

    // 0x140bb4a2d: mov rsi, rax
    rsi = v6749;

    // 0x140bb4a33: mov rcx, r9
    rcx = v6605;

    // 0x140bb4a3a: mov r15, rsi
    r15 = v6756;

    // 0x140bb4a3d: add rcx, rdx
    rcx = v6759;

    // 0x140bb4a40: add rax, r14
    rax = v6589;

    // 0x140bb4a43: adc rcx, r11
    rcx = t61;

    // 0x140bb4a6e: mov rax, qword ptr [rbp - 0x90]
    rax = v4150;

    // 0x140bb4a78: mov rcx, rax
    rcx = v6849;

    // 0x140bb4a7b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4045;

    // 0x140bb4a94: add rdx, rax
    rdx = v6849;

    // 0x140bb4a97: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3296;

    // 0x140bb4a9e: sub rsi, rax
    rsi = t62;

    // 0x140bb4aaf: add rax, rsi
    rax = v6880;

    // 0x140bb4ab2: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3168;

    // 0x140bb4ac0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3106;

    // 0x140bb4aca: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5001;

    // 0x140bb4ace: or rbx, r13
    rbx = v6530;

    // 0x140bb4ad1: or rbx, qword ptr [rbp - 0x48]
    rbx = v5474;

    // 0x140bb4ad5: or rcx, rbx
    rcx = v6913;

    // 0x140bb4ad8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6318;

    // 0x140bb4adc: or rbx, rsi
    rbx = v6943;

    // 0x140bb4adf: or rbx, r8
    rbx = v6457;

    // 0x140bb4ae6: add rax, rdx
    rax = v6870;

    // 0x140bb4ae9: or rcx, rsi
    rcx = v6936;

    // 0x140bb4aec: or rcx, r8
    rcx = v6971;

    // 0x140bb4aef: mov rdx, rcx
    rdx = v6978;

    // 0x140bb4afc: imul rcx, rdx
    rcx = v6987;

    // 0x140bb4b0d: pshufd xmm3, xmm2, 0xee
    zmm3 = t63;

    // 0x140bb4b12: imul rsi, qword ptr [rbp - 0x98]
    rsi = v3309;

    // 0x140bb4b1a: movq rcx, xmm2
    rcx = t64;

    // 0x140bb4b1f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3335;

    // 0x140bb4b26: sub rdx, rcx
    rdx = t65;

    // 0x140bb4b29: movq r8, xmm3
    r8 = t66;

    // 0x140bb4b2e: mov r9, qword ptr [rbp - 0x150]
    r9 = v3322;

    // 0x140bb4b35: sbb r9, r8
    r9 = t67;

    // 0x140bb4b41: mov rax, r15
    rax = v6769;

    // 0x140bb4b4c: mov rsi, r9
    rsi = v7026;

    // 0x140bb4b53: add rsi, rdx
    rsi = v7059;

    // 0x140bb4b56: add rax, rcx
    rax = v7010;

    // 0x140bb4b59: adc rsi, r8
    rsi = t68;

    // 0x140bb4b66: mov rax, qword ptr [rbp - 0x160]
    rax = v3363;

    // 0x140bb4b6d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4553;

    // 0x140bb4b74: sub rax, rcx
    rax = v7126;

    // 0x140bb4b7b: add rax, rcx
    rax = v7128;

    // 0x140bb4b86: mov rax, qword ptr [rbp - 0x70]
    rax = v2796;

    // 0x140bb4b9a: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3376;

    // 0x140bb4ba1: mov rax, rcx
    rax = v7181;

    // 0x140bb4ba4: and rax, 0xffffffffffff0000
    rax = t69;

    // 0x140bb4bae: or rdi, rax
    rdi = t70;

    // 0x140bb4bb1: mov r9, rdi
    r9 = v7194;

    // 0x140bb4bb8: sub rcx, rdi
    rcx = t71;

    // 0x140bb4bc9: add r8, rcx
    r8 = v7207;

    // 0x140bb4bd6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4148;

    // 0x140bb4bf5: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4450;

    // 0x140bb4bfc: add rsi, qword ptr [rbp - 0x138]
    rsi = t72;

    // 0x140bb4c11: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4120;

    // 0x140bb4c28: mov rax, qword ptr [rbp - 0x188]
    rax = v3402;

    // 0x140bb4c2f: sub rax, rdx
    rax = t73;

    // 0x140bb4c32: sub rax, rcx
    rax = t74;

    // 0x140bb4c39: sub rax, r15
    rax = v7301;

    // 0x140bb4c46: add rcx, rax
    rcx = t75;

    // 0x140bb4c57: mov rax, qword ptr [rbp - 0x78]
    rax = v3415;

    // 0x140bb4c5b: sub rax, rdx
    rax = t76;

    // 0x140bb4c68: add r13, rax
    r13 = t77;

    // 0x140bb4c73: sub rsi, r14
    rsi = v7257;

    // 0x140bb4c7a: mov rax, rsi
    rax = v7376;

    // 0x140bb4c85: or rbx, r10
    rbx = v6858;

    // 0x140bb4c8c: add rbx, qword ptr [rbp - 0x20]
    rbx = v6828;

    // 0x140bb4ca6: add rsi, rdi
    rsi = v7194;

    // 0x140bb4ca9: add r8, rsi
    r8 = v7426;

    // 0x140bb4cb4: add r14, qword ptr [rbp - 0x158]
    r14 = v3907;

    // 0x140bb4cbb: add r14, rax
    r14 = v7453;

    // 0x140bb4cc6: add r15, qword ptr [rbp - 0x90]
    r15 = v4150;

    // 0x140bb4ccd: add r15, rcx
    r15 = v7480;

    // 0x140bb4ce5: add rax, r13
    rax = v7386;

    // 0x140bb4ce8: pshufd xmm2, xmm1, 0xee
    zmm2 = t78;

    // 0x140bb4ced: movq rcx, xmm1
    rcx = t79;

    // 0x140bb4cf2: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3441;

    // 0x140bb4cf9: sub rdx, rcx
    rdx = t80;

    // 0x140bb4cfc: movq rsi, xmm2
    rsi = t81;

    // 0x140bb4d01: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3428;

    // 0x140bb4d08: sbb rdi, rsi
    rdi = t82;

    // 0x140bb4d13: mov r9, qword ptr [rbp - 0x40]
    r9 = v6769;

    // 0x140bb4d17: mov rax, r9
    rax = v7563;

    // 0x140bb4d21: add rdi, rdx
    rdi = v7568;

    // 0x140bb4d24: add rax, rcx
    rax = v7528;

    // 0x140bb4d27: adc rdi, rsi
    rdi = t83;

    // 0x140bb4d3a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4329;

    // 0x140bb4d41: mov rcx, rsi
    rcx = v7622;

    // 0x140bb4d64: add rax, rsi
    rax = v7622;

    // 0x140bb4d67: sub rdx, rsi
    rdx = v7638;

    // 0x140bb4d6a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3389;

    // 0x140bb4d71: add rsi, rdx
    rsi = v7658;

    // 0x140bb4d74: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3454;

    // 0x140bb4d7b: add rcx, rdx
    rcx = v7668;

    // 0x140bb4d7e: add rdx, qword ptr [rbp - 0x98]
    rdx = v3309;

    // 0x140bb4d85: mov r8, qword ptr [rbp - 0x10]
    r8 = v5001;

    // 0x140bb4d8d: add rax, rsi
    rax = v7688;

    // 0x140bb4d90: sub rcx, rsi
    rcx = v7670;

    // 0x140bb4d93: sub rdx, rsi
    rdx = v7678;

    // 0x140bb4d96: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6468;

    // 0x140bb4d9e: add rax, rsi
    rax = v7718;

    // 0x140bb4da1: sub rdx, rsi
    rdx = v7708;

    // 0x140bb4da4: sub rcx, rsi
    rcx = v7700;

    // 0x140bb4da7: mov r11, qword ptr [rbp - 0x60]
    r11 = v5934;

    // 0x140bb4daf: add rax, rdx
    rax = v7748;

    // 0x140bb4db2: sub rcx, rdx
    rcx = v7738;

    // 0x140bb4db5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6318;

    // 0x140bb4dbd: add rcx, rax
    rcx = v7752;

    // 0x140bb4dc8: pshufd xmm1, xmm0, 0xee
    zmm1 = t84;

    // 0x140bb4dcd: movq rcx, xmm0
    rcx = t85;

    // 0x140bb4dd2: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3480;

    // 0x140bb4dd9: sub rdx, rcx
    rdx = t86;

    // 0x140bb4ddc: movq rsi, xmm1
    rsi = t87;

    // 0x140bb4de1: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3467;

    // 0x140bb4de8: sbb rdi, rsi
    rdi = t88;

    // 0x140bb4def: mov rax, r9
    rax = v7563;

    // 0x140bb4df5: add rdi, rdx
    rdi = v7827;

    // 0x140bb4df8: add rax, rcx
    rax = v7796;

    // 0x140bb4dfb: adc rdi, rsi
    rdi = t89;

    // 0x140bb4e0e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4835;

    // 0x140bb4e15: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5240;

    // 0x140bb4e2c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5304;

    // 0x140bb4e37: add rax, rcx
    rax = v7877;

    // 0x140bb4e47: mov r9, qword ptr [rbp - 0x48]
    r9 = v5474;

    // 0x140bb4e4f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6228;

    // 0x140bb4e53: sub rdx, rax
    rdx = t90;

    // 0x140bb4e56: sub rdx, rcx
    rdx = v7931;

    // 0x140bb4e59: mov rsi, rdx
    rsi = v7939;

    // 0x140bb4e66: add rdx, rsi
    rdx = t91;

    // 0x140bb4e74: add rax, rcx
    rax = v7959;

    // 0x140bb4e84: add rcx, rdx
    rcx = v7981;

    // 0x140bb4eb5: add rdx, rcx
    rdx = v8020;

    // 0x140bb4ebc: sub rcx, rdx
    rcx = v8016;

    // 0x140bb4ec9: lea rsi, [rcx + r8]
    rsi = v8042;

    // 0x140bb4ed1: sub rcx, rsi
    rcx = v8034;

    // 0x140bb4ede: add rdi, rcx
    rdi = v8058;

    // 0x140bb4ee5: sub rcx, rdi
    rcx = v8050;

    // 0x140bb4ef2: add r9, rcx
    r9 = v8080;

    // 0x140bb4efa: sub rcx, r9
    rcx = v8072;

    // 0x140bb4f07: add r10, rcx
    r10 = v8102;

    // 0x140bb4f0e: sub rcx, r10
    rcx = v8094;

    // 0x140bb4f11: add rcx, r8
    rcx = v8042;

    // 0x140bb4f18: add rax, qword ptr [rbp - 0xb0]
    rax = v3350;

    // 0x140bb4f1f: add rax, rdx
    rax = v8136;

    // 0x140bb4f22: add rax, rsi
    rax = v8144;

    // 0x140bb4f25: add rax, rdi
    rax = v8152;

    // 0x140bb4f28: add rax, r9
    rax = v8160;

    // 0x140bb4f2b: add rax, r10
    rax = v8168;

    // 0x140bb4f2e: add rax, rcx
    rax = v8176;

    // 0x140bb4f49: pop rbp
    rbp = v2057;

    // 0x1404277e1: mov rsp, r12
    rsp = v6182;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6556;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = t92;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6963;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7006;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = t93;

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
    r9 = v7142;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7401;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7434;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7461;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7488;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7517;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t94;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7774;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = t95;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146888: mov rdi, r9
    rdi = v8268;

    // 0x14014688b: mov ebx, edx
    rbx = 0x0;

    // 0x14014688d: mov rsi, rcx
    rsi = v8236;

    // 0x14014689e: mov r14, r9
    r14 = v8418;

    // 0x1401468a5: mov rcx, r9
    rcx = v8418;

    // 0x1401468c3: xor r14, r9
    r14 = v8440;

    // 0x1401468ca: xor r14, rdi
    r14 = v8458;

    // 0x1401468f5: xor rcx, rdi
    rcx = v8506;

    // 0x1401468f8: xor rcx, rdx
    rcx = v8508;

    // 0x140146983: xor rdx, r8
    rdx = v8536;

    // 0x14014698d: xor r9d, 0xec73
    r9 = 0xec73;

    // 0x140146994: and rax, rsi
    rax = 0x7fff001ff370;

    // 0x140146997: shr rsi, 0x3a
    rsi = 0x0;

    // 0x14014699e: and r8d, 3
    r8 = 0x3;

    // 0x1401469a2: shr rcx, 2
    rcx = 0x190a52d9d45ee249;

    // 0x1401469a6: imul r10, r14
    r10 = 0x0;

    // 0x1401469b1: sub r11, r10
    r11 = v8590;

    // 0x1401469be: call r11
    rsp = 0x7fff001fef88;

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
    *(uint8_t*)0x7fff001fee97 = t110;
    *(uint8_t*)0x7fff001fee96 = t111;
    *(uint8_t*)0x7fff001fee95 = t112;
    *(uint8_t*)0x7fff001fee94 = t113;
    *(uint8_t*)0x7fff001fee93 = t114;
    *(uint8_t*)0x7fff001fee92 = t115;
    *(uint8_t*)0x7fff001fee91 = t116;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047f40d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b7aa17: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b7aa28: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bb3d13: push rbp
    *(uint8_t*)0x7fff001fee37 = t152;
    *(uint8_t*)0x7fff001fee36 = t153;
    *(uint8_t*)0x7fff001fee35 = t154;
    *(uint8_t*)0x7fff001fee34 = t155;
    *(uint8_t*)0x7fff001fee33 = t156;
    *(uint8_t*)0x7fff001fee32 = t157;
    *(uint8_t*)0x7fff001fee31 = t158;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bb3d4a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfa251f40325f3092;

    // 0x140bb3db9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x140bb3e08: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x140bb3e28: cmp r14, r10
    *(bytes<0>*)<sym> = 0xb9c58cf1134df52c;

    // 0x140bb3e2e: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3106;

    // 0x140bb3e4e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3139;

    // 0x140bb3e67: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3168;

    // 0x140bb3ea2: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140bb3ead: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3257;

    // 0x140bb3eb8: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x17;
    *(uint8_t*)0x7fff001fed96 = 0xd2;
    *(uint8_t*)0x7fff001fed95 = 0x48;
    *(uint8_t*)0x7fff001fed94 = 0xae;
    *(uint8_t*)0x7fff001fed93 = 0x51;
    *(uint8_t*)0x7fff001fed92 = 0xcb;
    *(uint8_t*)0x7fff001fed91 = 0x63;
    *(uint64_t*)0x7fff001fed90 = v3270;

    // 0x140bb3ec3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3283;

    // 0x140bb3ece: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t180;
    *(uint8_t*)0x7fff001fed0e = t181;
    *(uint8_t*)0x7fff001fed0d = t182;
    *(uint8_t*)0x7fff001fed0c = t183;
    *(uint8_t*)0x7fff001fed0b = t184;
    *(uint8_t*)0x7fff001fed0a = t185;
    *(uint8_t*)0x7fff001fed09 = t186;
    *(uint64_t*)0x7fff001fed08 = v3296;

    // 0x140bb3ed9: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t187;
    *(uint8_t*)0x7fff001fed9e = t188;
    *(uint8_t*)0x7fff001fed9d = t189;
    *(uint8_t*)0x7fff001fed9c = t190;
    *(uint8_t*)0x7fff001fed9b = t191;
    *(uint8_t*)0x7fff001fed9a = t192;
    *(uint8_t*)0x7fff001fed99 = t193;
    *(uint64_t*)0x7fff001fed98 = v3309;

    // 0x140bb3ee4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3322;

    // 0x140bb3eef: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3335;

    // 0x140bb3f04: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3350;

    // 0x140bb3f12: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t194;
    *(uint8_t*)0x7fff001fecd6 = t195;
    *(uint8_t*)0x7fff001fecd5 = t196;
    *(uint8_t*)0x7fff001fecd4 = t197;
    *(uint8_t*)0x7fff001fecd3 = t198;
    *(uint8_t*)0x7fff001fecd2 = t199;
    *(uint8_t*)0x7fff001fecd1 = t200;
    *(uint64_t*)0x7fff001fecd0 = v3363;

    // 0x140bb3f20: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t201;
    *(uint8_t*)0x7fff001fecbe = t202;
    *(uint8_t*)0x7fff001fecbd = t203;
    *(uint8_t*)0x7fff001fecbc = t204;
    *(uint8_t*)0x7fff001fecbb = t205;
    *(uint8_t*)0x7fff001fecba = t206;
    *(uint8_t*)0x7fff001fecb9 = t207;
    *(uint64_t*)0x7fff001fecb8 = v3376;

    // 0x140bb3f2e: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t208;
    *(uint8_t*)0x7fff001fed8e = t209;
    *(uint8_t*)0x7fff001fed8d = t210;
    *(uint8_t*)0x7fff001fed8c = t211;
    *(uint8_t*)0x7fff001fed8b = t212;
    *(uint8_t*)0x7fff001fed8a = t213;
    *(uint8_t*)0x7fff001fed89 = t214;
    *(uint64_t*)0x7fff001fed88 = v3389;

    // 0x140bb3f3c: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = t215;
    *(uint8_t*)0x7fff001fecae = t216;
    *(uint8_t*)0x7fff001fecad = t217;
    *(uint8_t*)0x7fff001fecac = t218;
    *(uint8_t*)0x7fff001fecab = t219;
    *(uint8_t*)0x7fff001fecaa = t220;
    *(uint8_t*)0x7fff001feca9 = t221;
    *(uint64_t*)0x7fff001feca8 = v3402;

    // 0x140bb3f4a: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t222;
    *(uint8_t*)0x7fff001fedbe = t223;
    *(uint8_t*)0x7fff001fedbd = t224;
    *(uint8_t*)0x7fff001fedbc = t225;
    *(uint8_t*)0x7fff001fedbb = t226;
    *(uint8_t*)0x7fff001fedba = t227;
    *(uint8_t*)0x7fff001fedb9 = t228;
    *(uint64_t*)0x7fff001fedb8 = v3415;

    // 0x140bb3f55: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3428;

    // 0x140bb3f63: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3441;

    // 0x140bb3f71: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t229;
    *(uint8_t*)0x7fff001fec96 = t230;
    *(uint8_t*)0x7fff001fec95 = t231;
    *(uint8_t*)0x7fff001fec94 = t232;
    *(uint8_t*)0x7fff001fec93 = t233;
    *(uint8_t*)0x7fff001fec92 = t234;
    *(uint8_t*)0x7fff001fec91 = t235;
    *(uint64_t*)0x7fff001fec90 = v3454;

    // 0x140bb3f7f: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3467;

    // 0x140bb3f8d: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3480;

    // 0x140bb3f98: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t236;
    *(uint8_t*)0x7fff001fee0e = t237;
    *(uint8_t*)0x7fff001fee0d = t238;
    *(uint8_t*)0x7fff001fee0c = t239;
    *(uint8_t*)0x7fff001fee0b = t240;
    *(uint8_t*)0x7fff001fee0a = t241;
    *(uint8_t*)0x7fff001fee09 = t242;
    *(uint64_t*)0x7fff001fee08 = v3493;

    // 0x140bb3f9c: movdqu xmm1, xmmword ptr [rcx + r12]
    *(bytes<0>*)<sym> = t243;

    // 0x140bb3fac: movdqu xmm0, xmmword ptr [r10 + rdx]
    *(bytes<0>*)<sym> = t244;

    // 0x140bb3fe6: movdqu xmm3, xmmword ptr [r10 + rdx]
    *(bytes<0>*)<sym> = t245;

    // 0x140bb4020: movdqu xmm2, xmmword ptr [r10 + rdx]
    *(bytes<0>*)<sym> = t246;

    // 0x140bb4067: movdqu xmmword ptr [r11 + r10], xmm2
    *(uint8_t*)0x7fff001ff14f = v1151;
    *(uint8_t*)0x7fff001ff14e = v1149;
    *(uint8_t*)0x7fff001ff14d = v1147;
    *(uint8_t*)0x7fff001ff14c = v1145;
    *(uint8_t*)0x7fff001ff14b = v1143;
    *(uint8_t*)0x7fff001ff14a = v1141;
    *(uint8_t*)0x7fff001ff149 = v1139;
    *(uint8_t*)0x7fff001ff148 = v1137;
    *(uint8_t*)0x7fff001ff147 = v1135;
    *(uint8_t*)0x7fff001ff146 = v1133;
    *(uint8_t*)0x7fff001ff145 = v1131;
    *(uint8_t*)0x7fff001ff144 = v1129;
    *(uint8_t*)0x7fff001ff143 = v1127;
    *(uint8_t*)0x7fff001ff142 = v1125;
    *(uint8_t*)0x7fff001ff141 = v1123;
    *(uint128_t*)0x7fff001ff140 = v3619;

    // 0x140bb40a1: movdqu xmmword ptr [r11 + r10], xmm3
    *(uint8_t*)0x7fff001ff13f = v1119;
    *(uint8_t*)0x7fff001ff13e = v1117;
    *(uint8_t*)0x7fff001ff13d = v1115;
    *(uint8_t*)0x7fff001ff13c = v1113;
    *(uint8_t*)0x7fff001ff13b = v1111;
    *(uint8_t*)0x7fff001ff13a = v1109;
    *(uint8_t*)0x7fff001ff139 = v1107;
    *(uint8_t*)0x7fff001ff138 = v1105;
    *(uint8_t*)0x7fff001ff137 = v1103;
    *(uint8_t*)0x7fff001ff136 = v1101;
    *(uint8_t*)0x7fff001ff135 = v1099;
    *(uint8_t*)0x7fff001ff134 = v1097;
    *(uint8_t*)0x7fff001ff133 = v1095;
    *(uint8_t*)0x7fff001ff132 = v1093;
    *(uint8_t*)0x7fff001ff131 = v1091;
    *(uint128_t*)0x7fff001ff130 = v3565;

    // 0x140bb40db: movdqu xmmword ptr [r11 + r10], xmm0
    *(uint8_t*)0x7fff001ff12f = v1087;
    *(uint8_t*)0x7fff001ff12e = v1085;
    *(uint8_t*)0x7fff001ff12d = v1083;
    *(uint8_t*)0x7fff001ff12c = v1081;
    *(uint8_t*)0x7fff001ff12b = v1079;
    *(uint8_t*)0x7fff001ff12a = v1077;
    *(uint8_t*)0x7fff001ff129 = v1075;
    *(uint8_t*)0x7fff001ff128 = v1073;
    *(uint8_t*)0x7fff001ff127 = v1071;
    *(uint8_t*)0x7fff001ff126 = v1069;
    *(uint8_t*)0x7fff001ff125 = v1067;
    *(uint8_t*)0x7fff001ff124 = v1065;
    *(uint8_t*)0x7fff001ff123 = v1063;
    *(uint8_t*)0x7fff001ff122 = v1061;
    *(uint8_t*)0x7fff001ff121 = v1059;
    *(uint128_t*)0x7fff001ff120 = v3511;

    // 0x140bb40ee: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x76;
    *(uint8_t*)0x7fff001fed06 = 0x2d;
    *(uint8_t*)0x7fff001fed05 = 0x54;
    *(uint8_t*)0x7fff001fed04 = 0xc8;
    *(uint8_t*)0x7fff001fed03 = 0x3f;
    *(uint8_t*)0x7fff001fed02 = 0xce;
    *(uint8_t*)0x7fff001fed01 = 0xd5;
    *(uint64_t*)0x7fff001fed00 = v3846;

    // 0x140bb4102: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xfe;
    *(uint64_t*)0x7fff001fecf8 = v3866;

    // 0x140bb4120: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf1;
    *(uint64_t*)0x7fff001fecd8 = v3907;

    // 0x140bb4127: movdqu xmmword ptr [r10 + r11], xmm1
    *(uint8_t*)0x7fff001ff11f = v1055;
    *(uint8_t*)0x7fff001ff11e = v1053;
    *(uint8_t*)0x7fff001ff11d = v1051;
    *(uint8_t*)0x7fff001ff11c = v1049;
    *(uint8_t*)0x7fff001ff11b = v1047;
    *(uint8_t*)0x7fff001ff11a = v1045;
    *(uint8_t*)0x7fff001ff119 = v1043;
    *(uint8_t*)0x7fff001ff118 = v1041;
    *(uint8_t*)0x7fff001ff117 = v1039;
    *(uint8_t*)0x7fff001ff116 = v1037;
    *(uint8_t*)0x7fff001ff115 = v1035;
    *(uint8_t*)0x7fff001ff114 = v1033;
    *(uint8_t*)0x7fff001ff113 = v1031;
    *(uint8_t*)0x7fff001ff112 = v1029;
    *(uint8_t*)0x7fff001ff111 = v1027;
    *(uint128_t*)0x7fff001ff110 = v3506;

    // 0x140bb413c: mov word ptr [rcx + r12], bx
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint8_t*)0x600000000400 = 0x0;
    *(uint16_t*)0x600000000400 = 0x0;

    // 0x140bb4177: mov dword ptr [rbp - 0x4c], ebx
    *(uint8_t*)0x7fff001fede7 = 0x4;
    *(uint8_t*)0x7fff001fede6 = 0x42;
    *(uint8_t*)0x7fff001fede5 = 0xff;
    *(uint8_t*)0x7fff001fede4 = 0xfe;
    *(uint32_t*)0x7fff001fede4 = 0x442fffe;

    // 0x140bb4184: mov word ptr [r8 + rcx], bx
    *(uint8_t*)0x60000000043f = 0xff;
    *(uint8_t*)0x60000000043e = 0xfe;
    *(uint16_t*)0x60000000043e = 0xfffe;

    // 0x140bb41cc: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xfc;
    *(uint8_t*)0x7fff001fed16 = 0xe3;
    *(uint8_t*)0x7fff001fed15 = 0x18;
    *(uint8_t*)0x7fff001fed14 = 0x8f;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xc3;
    *(uint8_t*)0x7fff001fed11 = 0xb4;
    *(uint64_t*)0x7fff001fed10 = v4120;

    // 0x140bb41e6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf3;
    *(uint64_t*)0x7fff001feda0 = v4150;

    // 0x140bb4215: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4169;

    // 0x140bb4223: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4206;

    // 0x140bb422d: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4045;

    // 0x140bb4245: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v4240;

    // 0x140bb424c: add qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t247;
    *(uint8_t*)0x7fff001fee0e = t248;
    *(uint8_t*)0x7fff001fee0d = t249;
    *(uint8_t*)0x7fff001fee0c = t250;
    *(uint8_t*)0x7fff001fee0b = t251;
    *(uint8_t*)0x7fff001fee0a = t252;
    *(uint8_t*)0x7fff001fee09 = t253;
    *(uint64_t*)0x7fff001fee08 = t54;

    // 0x140bb4254: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb4271: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4329;

    // 0x140bb42ab: cmp r15, r8
    *(bytes<0>*)<sym> = 0x72c876889ed2e8fa;

    // 0x140bb42bc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4400;

    // 0x140bb42cc: cmp r15, r14
    *(bytes<0>*)<sym> = 0x4deac616cd63fcc8;

    // 0x140bb42df: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t254;
    *(uint8_t*)0x7fff001fed36 = t255;
    *(uint8_t*)0x7fff001fed35 = t256;
    *(uint8_t*)0x7fff001fed34 = t257;
    *(uint8_t*)0x7fff001fed33 = t258;
    *(uint8_t*)0x7fff001fed32 = t259;
    *(uint8_t*)0x7fff001fed31 = t260;
    *(uint64_t*)0x7fff001fed30 = v4450;

    // 0x140bb42ef: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v4148;

    // 0x140bb4303: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4446;

    // 0x140bb4318: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4553;

    // 0x140bb4391: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4691;

    // 0x140bb43d3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4763;

    // 0x140bb440e: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x41;
    *(uint8_t*)0x7fff001fed1e = 0xba;
    *(uint8_t*)0x7fff001fed1d = 0xba;
    *(uint8_t*)0x7fff001fed1c = 0xc6;
    *(uint8_t*)0x7fff001fed1b = 0x25;
    *(uint8_t*)0x7fff001fed1a = 0x2b;
    *(uint8_t*)0x7fff001fed19 = 0xbb;
    *(uint64_t*)0x7fff001fed18 = v4835;

    // 0x140bb4481: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4381;

    // 0x140bb449b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5001;

    // 0x140bb44b0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x935d68bee3b40841;

    // 0x140bb44b6: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140bb44f2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc9cc522c98cf5b6c;

    // 0x140bb44f9: mov byte ptr [rbp - 7], r12b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140bb4536: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffa7182aad81c2cd;

    // 0x140bb453d: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140bb4570: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xf1;
    *(uint8_t*)0x7fff001fed3e = 0xd7;
    *(uint8_t*)0x7fff001fed3d = 0xc8;
    *(uint8_t*)0x7fff001fed3c = 0x33;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0xb9;
    *(uint8_t*)0x7fff001fed39 = 0xf9;
    *(uint64_t*)0x7fff001fed38 = v5240;

    // 0x140bb459e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5304;

    // 0x140bb4611: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x18;
    *(uint8_t*)0x7fff001fedde = 0xa4;
    *(uint8_t*)0x7fff001feddd = 0x50;
    *(uint8_t*)0x7fff001feddc = 0xf3;
    *(uint8_t*)0x7fff001feddb = 0xfb;
    *(uint8_t*)0x7fff001fedda = 0xbc;
    *(uint8_t*)0x7fff001fedd9 = 0x84;
    *(uint64_t*)0x7fff001fedd8 = v4719;

    // 0x140bb4628: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5474;

    // 0x140bb463d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xba5cb914381e40c9;

    // 0x140bb4640: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140bb467d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1b831614edbb194d;

    // 0x140bb4680: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140bb46bd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6daf52272c148816;

    // 0x140bb46c3: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140bb46fe: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5487;

    // 0x140bb477c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5879;

    // 0x140bb47a8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5934;

    // 0x140bb47bf: cmp r9, rcx
    *(bytes<0>*)<sym> = t261;

    // 0x140bb47c8: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5975;

    // 0x140bb4805: cmp rbx, rcx
    *(bytes<0>*)<sym> = t262;

    // 0x140bb480c: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t263;
    *(uint8_t*)0x7fff001fee2d = t263;

    // 0x140bb483c: mov edx, r15d
    *(bytes<0>*)<sym> = t264;

    // 0x140bb4854: cmp r9, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x140bb4898: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x68;
    *(uint64_t*)0x7fff001ff008 = v6202;

    // 0x140bb48a6: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t266;
    *(uint8_t*)0x7fff001fedfe = t267;
    *(uint8_t*)0x7fff001fedfd = t268;
    *(uint8_t*)0x7fff001fedfc = t269;
    *(uint8_t*)0x7fff001fedfb = t270;
    *(uint8_t*)0x7fff001fedfa = t271;
    *(uint8_t*)0x7fff001fedf9 = t272;
    *(uint64_t*)0x7fff001fedf8 = v6228;

    // 0x140bb48ea: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6318;

    // 0x140bb48f4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x44;
    *(uint8_t*)0x7fff001fee06 = 0x4e;
    *(uint8_t*)0x7fff001fee05 = 0x9e;
    *(uint8_t*)0x7fff001fee04 = 0x12;
    *(uint8_t*)0x7fff001fee03 = 0x1e;
    *(uint8_t*)0x7fff001fee02 = 0x59;
    *(uint8_t*)0x7fff001fee01 = 0x95;
    *(uint64_t*)0x7fff001fee00 = v6342;

    // 0x140bb4970: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6468;

    // 0x140bb49ac: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x44;
    *(uint8_t*)0x7fff001fee46 = 0x4e;
    *(uint8_t*)0x7fff001fee45 = 0x9e;
    *(uint8_t*)0x7fff001fee44 = 0x12;
    *(uint8_t*)0x7fff001fee43 = 0x1e;
    *(uint8_t*)0x7fff001fee42 = 0x59;
    *(uint8_t*)0x7fff001fee41 = 0x95;
    *(uint64_t*)0x7fff001fee40 = v6350;

    // 0x140bb49b0: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6556;

    // 0x140bb49b5: pshufd xmm4, xmm3, 0xee
    *(bytes<0>*)<sym> = t273;

    // 0x140bb4a46: mov qword ptr [r12 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = t274;
    *(uint8_t*)0x7fff001fee5e = t275;
    *(uint8_t*)0x7fff001fee5d = t276;
    *(uint8_t*)0x7fff001fee5c = t277;
    *(uint8_t*)0x7fff001fee5b = t278;
    *(uint8_t*)0x7fff001fee5a = t279;
    *(uint8_t*)0x7fff001fee59 = t280;
    *(uint64_t*)0x7fff001fee58 = v6787;

    // 0x140bb4a4b: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = v1103;
    *(uint8_t*)0x7fff001fee56 = v1101;
    *(uint8_t*)0x7fff001fee55 = v1099;
    *(uint8_t*)0x7fff001fee54 = v1097;
    *(uint8_t*)0x7fff001fee53 = v1095;
    *(uint8_t*)0x7fff001fee52 = v1093;
    *(uint8_t*)0x7fff001fee51 = v1091;
    *(uint64_t*)0x7fff001fee50 = v6779;

    // 0x140bb4a6a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x3f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xff;
    *(uint64_t*)0x7fff001fee10 = v6828;

    // 0x140bb4b0d: pshufd xmm3, xmm2, 0xee
    *(bytes<0>*)<sym> = t281;

    // 0x140bb4b38: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x3f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf3;
    *(uint64_t*)0x7fff001fee70 = v6963;

    // 0x140bb4b3d: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6769;

    // 0x140bb4b47: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t282;
    *(uint8_t*)0x7fff001fee96 = t283;
    *(uint8_t*)0x7fff001fee95 = t284;
    *(uint8_t*)0x7fff001fee94 = t285;
    *(uint8_t*)0x7fff001fee93 = t286;
    *(uint8_t*)0x7fff001fee92 = t287;
    *(uint8_t*)0x7fff001fee91 = t288;
    *(uint64_t*)0x7fff001fee90 = v7006;

    // 0x140bb4b5c: mov qword ptr [r12 + 0x60], rsi
    *(uint8_t*)0x7fff001feea7 = t289;
    *(uint8_t*)0x7fff001feea6 = t290;
    *(uint8_t*)0x7fff001feea5 = t291;
    *(uint8_t*)0x7fff001feea4 = t292;
    *(uint8_t*)0x7fff001feea3 = t293;
    *(uint8_t*)0x7fff001feea2 = t294;
    *(uint8_t*)0x7fff001feea1 = t295;
    *(uint64_t*)0x7fff001feea0 = v7096;

    // 0x140bb4b61: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = v1135;
    *(uint8_t*)0x7fff001fee9e = v1133;
    *(uint8_t*)0x7fff001fee9d = v1131;
    *(uint8_t*)0x7fff001fee9c = v1129;
    *(uint8_t*)0x7fff001fee9b = v1127;
    *(uint8_t*)0x7fff001fee9a = v1125;
    *(uint8_t*)0x7fff001fee99 = v1123;
    *(uint64_t*)0x7fff001fee98 = v7088;

    // 0x140bb4b7e: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7142;

    // 0x140bb4c90: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x3f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7401;

    // 0x140bb4cac: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v7434;

    // 0x140bb4cbe: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf1;
    *(uint64_t*)0x7fff001fef40 = v7461;

    // 0x140bb4cd0: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf3;
    *(uint64_t*)0x7fff001fef90 = v7488;

    // 0x140bb4ce8: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t303;

    // 0x140bb4d0b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7517;

    // 0x140bb4d2a: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = t304;
    *(uint8_t*)0x7fff001fefae = t305;
    *(uint8_t*)0x7fff001fefad = t306;
    *(uint8_t*)0x7fff001fefac = t307;
    *(uint8_t*)0x7fff001fefab = t308;
    *(uint8_t*)0x7fff001fefaa = t309;
    *(uint8_t*)0x7fff001fefa9 = t310;
    *(uint64_t*)0x7fff001fefa8 = v7592;

    // 0x140bb4d32: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = v1039;
    *(uint8_t*)0x7fff001fefa6 = v1037;
    *(uint8_t*)0x7fff001fefa5 = v1035;
    *(uint8_t*)0x7fff001fefa4 = v1033;
    *(uint8_t*)0x7fff001fefa3 = v1031;
    *(uint8_t*)0x7fff001fefa2 = v1029;
    *(uint8_t*)0x7fff001fefa1 = v1027;
    *(uint64_t*)0x7fff001fefa0 = v7584;

    // 0x140bb4dc0: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7774;

    // 0x140bb4dc8: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t311;

    // 0x140bb4dfe: mov qword ptr [r12 + 0x180], rdi
    *(uint8_t*)0x7fff001fefc7 = t312;
    *(uint8_t*)0x7fff001fefc6 = t313;
    *(uint8_t*)0x7fff001fefc5 = t314;
    *(uint8_t*)0x7fff001fefc4 = t315;
    *(uint8_t*)0x7fff001fefc3 = t316;
    *(uint8_t*)0x7fff001fefc2 = t317;
    *(uint8_t*)0x7fff001fefc1 = t318;
    *(uint64_t*)0x7fff001fefc0 = v7847;

    // 0x140bb4e06: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = v1071;
    *(uint8_t*)0x7fff001fefbe = v1069;
    *(uint8_t*)0x7fff001fefbd = v1067;
    *(uint8_t*)0x7fff001fefbc = v1065;
    *(uint8_t*)0x7fff001fefbb = v1063;
    *(uint8_t*)0x7fff001fefba = v1061;
    *(uint8_t*)0x7fff001fefb9 = v1059;
    *(uint64_t*)0x7fff001fefb8 = v7839;

    // 0x140bb4e87: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7989;

    // 0x1404277e4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x1404277e9;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    *(bytes<0>*)<sym> = t319;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    *(bytes<0>*)<sym> = t320;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t321;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    *(bytes<0>*)<sym> = t322;

    // 0x1404277f1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x1404277f5;

    // 0x14014687a: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf1;
    *(uint64_t*)0x7fff001feff0 = v8274;

    // 0x14014687c: push r14
    *(uint8_t*)0x7fff001fefef = t323;
    *(uint8_t*)0x7fff001fefee = t324;
    *(uint8_t*)0x7fff001fefed = t325;
    *(uint8_t*)0x7fff001fefec = t326;
    *(uint8_t*)0x7fff001fefeb = t327;
    *(uint8_t*)0x7fff001fefea = t328;
    *(uint8_t*)0x7fff001fefe9 = t329;
    *(uint64_t*)0x7fff001fefe8 = v8249;

    // 0x14014687e: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8247;

    // 0x140146880: push rsi
    *(uint8_t*)0x7fff001fefdf = t330;
    *(uint8_t*)0x7fff001fefde = t331;
    *(uint8_t*)0x7fff001fefdd = t332;
    *(uint8_t*)0x7fff001fefdc = t333;
    *(uint8_t*)0x7fff001fefdb = t334;
    *(uint8_t*)0x7fff001fefda = t335;
    *(uint8_t*)0x7fff001fefd9 = t336;
    *(uint64_t*)0x7fff001fefd8 = v8258;

    // 0x140146881: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8290;

    // 0x140146882: push rbp
    *(uint8_t*)0x7fff001fefcf = t337;
    *(uint8_t*)0x7fff001fefce = t338;
    *(uint8_t*)0x7fff001fefcd = t339;
    *(uint8_t*)0x7fff001fefcc = t340;
    *(uint8_t*)0x7fff001fefcb = t341;
    *(uint8_t*)0x7fff001fefca = t342;
    *(uint8_t*)0x7fff001fefc9 = t343;
    *(uint64_t*)0x7fff001fefc8 = v8280;

    // 0x140146883: push rbx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf3;
    *(uint64_t*)0x7fff001fefc0 = v8288;

    // 0x1401468d6: mov word ptr [rsi], cx
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint16_t*)0x7fff001ff370 = 0x0;

    // 0x1401468d9: mov word ptr [rsi + 0x3e], cx
    *(uint8_t*)0x7fff001ff3af = 0x0;
    *(uint8_t*)0x7fff001ff3ae = 0x0;
    *(uint16_t*)0x7fff001ff3ae = 0x0;

    // 0x1401468fb: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401469b4: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x7f;
    *(uint8_t*)0x7fff001fefbc = 0xff;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x1f;
    *(uint8_t*)0x7fff001fefb9 = 0xf3;
    *(uint64_t*)0x7fff001fefb8 = v8556;

    // 0x1401469b9: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8563;

    // 0x1401469be: call r11
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x69;
    *(uint64_t*)0x7fff001fef88 = 0x1401469c1;

    // 0x22676c7969751577: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = 0x60;
```
