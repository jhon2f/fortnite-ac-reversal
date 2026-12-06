# Devirtualized pseudocode — chain driver_140401ddd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140401ddd` |
| seed | `0x682f5bc23b0306f6` |
| insns_emulated | `4000` |
| expected_insns | `1197` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd95ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1131 |
| raw mem_writes | 6634 |
| stmts after lifting | 7765 |
| constant-only writes before fold | 6901 |
| constant-only writes after fold  | 6901 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 6276 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd95d0
```

## CSE common sub-expressions

```
    t1 = concat(v3432, v3433, v3434, v3435, v3509, v3510, v3511, v3512)
    t2 = (v5987 ^ v5983)
    t3 = (v5989 * v5983)
    t4 = (v6000 >> 0x3c)
    t5 = (v6009 >> 0x20)
    t6 = (v6011 >> (zext<64>(extract<7:0>(v6002)) & 0x3f))
    t7 = (v6018 ^ v5996)
    t8 = (v6034 ^ v6032)
    t9 = (v6038 * v6032)
   t10 = (v6049 >> 0x3c)
   t11 = (v6058 >> 0x20)
   t12 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
   t13 = (v6025 * v5983)
   t14 = (v6067 ^ v6045)
   t15 = (v6078 * v6032)
   t16 = (v6074 ^ v6085)
   t17 = (v6098 ^ v6096)
   t18 = (v6100 * v6096)
   t19 = (v6111 >> 0x3c)
   t20 = (v6120 >> 0x20)
   t21 = (v6122 >> (zext<64>(extract<7:0>(v6113)) & 0x3f))
   t22 = (v6136 ^ v6089)
   t23 = (v6129 ^ v6107)
   t24 = (v6145 * v6096)
   t25 = (v6152 ^ v6085)
   t26 = (v6163 ^ v6156)
   t27 = (v6165 | v6138)
   t28 = concat(0xa43409, ((v6215 == 1) ? 0x1 : 0x0))
   t29 = (v6223 ^ v6219)
   t30 = (v6225 * v6219)
   t31 = (v6236 >> 0x3c)
   t32 = (v6245 >> 0x20)
   t33 = (v6247 >> (zext<64>(extract<7:0>(v6238)) & 0x3f))
   t34 = (v6254 ^ v6232)
   t35 = (v6283 * v6219)
   t36 = (v6290 ^ v6085)
   t37 = concat(0x0, ((v6309 == 1) ? 0x1 : 0x0))
   t38 = (v6339 ^ v6337)
   t39 = (v6341 * v6337)
   t40 = (v6352 >> 0x3c)
   t41 = (v6361 >> 0x20)
   t42 = (v6363 >> (zext<64>(extract<7:0>(v6354)) & 0x3f))
   t43 = (v6370 ^ v6348)
   t44 = (v6377 * v6337)
   t45 = (v6384 ^ v6085)
   t46 = (v6424 + v6416)
   t47 = (v6438 ^ v6434)
   t48 = (v6440 * v6434)
   t49 = (v6451 >> 0x3c)
   t50 = (v6460 >> 0x20)
   t51 = (v6462 >> (zext<64>(extract<7:0>(v6453)) & 0x3f))
   t52 = (v6469 ^ v6447)
   t53 = (v6485 ^ v6483)
   t54 = (v6487 * v6483)
   t55 = (v6498 >> 0x3c)
   t56 = (v6507 >> 0x20)
   t57 = (v6509 >> (zext<64>(extract<7:0>(v6500)) & 0x3f))
   t58 = (v6476 * v6434)
   t59 = (v6516 ^ v6494)
   t60 = (v6527 * v6483)
   t61 = (v6534 ^ v6523)
   t62 = (v6547 ^ v6545)
   t63 = (v6549 * v6545)
   t64 = (v6560 >> 0x3c)
   t65 = (v6569 >> 0x20)
   t66 = (v6571 >> (zext<64>(extract<7:0>(v6562)) & 0x3f))
   t67 = (v6585 ^ v6538)
   t68 = (v6578 ^ v6556)
   t69 = (v6594 * v6545)
   t70 = (v6601 ^ v6523)
   t71 = (v6612 ^ v6605)
   t72 = (v6614 | v6587)
   t73 = (v6630 ^ v6628)
   t74 = (v6632 * v6628)
   t75 = (v6643 >> 0x3c)
   t76 = (v6652 >> 0x20)
   t77 = (v6654 >> (zext<64>(extract<7:0>(v6645)) & 0x3f))
   t78 = (v6661 ^ v6639)
   t79 = (v6668 * v6628)
   t80 = (v6675 ^ v6523)
   t81 = (v6686 ^ v6679)
   t82 = (v6688 | v6621)
   t83 = concat(0x0, ((v6761 == 0) ? 0x1 : 0x0))
   t84 = (v7064 * v7034)
   t85 = (v7306 & v7308)
   t86 = (v7310 + v7310)
   t87 = (v7325 + v7308)
   t88 = (v7327 - v7317)
   t89 = (v7364 - v7356)
   t90 = (v7366 + v7374)
   t91 = (v7424 & v7422)
   t92 = (v7335 & v7422)
   t93 = (v7440 >> 0x25)
   t94 = (v7449 >> 0x24)
   t95 = zext<?>(v7458)
   t96 = zext<?>(v7474)
   t97 = (v7337 & v7422)
   t98 = zext<?>(v7498)
   t99 = zext<?>(v7507)
  t100 = (v7508 << 0x25)
  t101 = (v7516 | v7483)
  t102 = concat(extract<63:8>(v7459), 0x12)
  t103 = concat(extract<63:8>(v7459), 0x13)
  t104 = (v7557 - v7523)
  t105 = (v7567 + v7523)
  t106 = (v7523 - v7356)
  t107 = (v7589 + v7597)
  t108 = (v7946 - v7937)
  t109 = (v7956 + v7948)
  t110 = (v7968 + v7976)
  t111 = (v8032 >> 0x25)
  t112 = zext<?>(v8043)
  t113 = zext<?>(v8046)
  t114 = (0xffffffffffffffff + v8030)
  t115 = (v8054 & v8058)
  t116 = concat(0x0, ((v8080 == 0) ? 0x1 : 0x0))
  t117 = zext<?>(v8084)
  t118 = (v8093 & v8058)
  t119 = zext<?>(v8110)
  t120 = zext<?>(v8119)
  t121 = (v8120 << 0x25)
  t122 = (v8128 | v8095)
  t123 = (v8142 - v8135)
  t124 = (v8152 + v8135)
  t125 = (v7944 - v8221)
  t126 = (v8382 - v8375)
  t127 = (v8392 + v8384)
  t128 = (v8404 + v8412)
  t129 = concat(0xbbcbdd1a43409, (0x80 | extract<7:0>(v8461)))
  t130 = (v8470 & 0xffffffffffffff00)
  t131 = zext<?>(v8480)
  t132 = (v8481 | v8472)
  t133 = (v8461 - v8483)
  t134 = (v8498 + v8483)
  t135 = (v8677 + v6388)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2051)
  t172 = extract<55:48>(v2051)
  t173 = extract<47:40>(v2051)
  t174 = extract<39:32>(v2051)
  t175 = extract<31:24>(v2051)
  t176 = extract<23:16>(v2051)
  t177 = extract<15:8>(v2051)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
  t199 = extract<63:56>(v2403)
  t200 = extract<55:48>(v2403)
  t201 = extract<47:40>(v2403)
  t202 = extract<39:32>(v2403)
  t203 = extract<31:24>(v2403)
  t204 = extract<23:16>(v2403)
  t205 = extract<15:8>(v2403)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v3299)
  t221 = extract<55:48>(v3299)
  t222 = extract<47:40>(v3299)
  t223 = extract<39:32>(v3299)
  t224 = extract<31:24>(v3299)
  t225 = extract<23:16>(v3299)
  t226 = extract<15:8>(v3299)
  t227 = extract<63:56>(v3312)
  t228 = extract<55:48>(v3312)
  t229 = extract<47:40>(v3312)
  t230 = extract<39:32>(v3312)
  t231 = extract<31:24>(v3312)
  t232 = extract<23:16>(v3312)
  t233 = extract<15:8>(v3312)
  t234 = extract<63:56>(v3338)
  t235 = extract<55:48>(v3338)
  t236 = extract<47:40>(v3338)
  t237 = extract<39:32>(v3338)
  t238 = extract<31:24>(v3338)
  t239 = extract<23:16>(v3338)
  t240 = extract<15:8>(v3338)
  t241 = extract<63:56>(v3351)
  t242 = extract<55:48>(v3351)
  t243 = extract<47:40>(v3351)
  t244 = extract<39:32>(v3351)
  t245 = extract<31:24>(v3351)
  t246 = extract<23:16>(v3351)
  t247 = extract<15:8>(v3351)
  t248 = extract<63:56>(v3366)
  t249 = extract<55:48>(v3366)
  t250 = extract<47:40>(v3366)
  t251 = extract<39:32>(v3366)
  t252 = extract<31:24>(v3366)
  t253 = extract<23:16>(v3366)
  t254 = extract<15:8>(v3366)
  t255 = extract<63:56>(v3379)
  t256 = extract<55:48>(v3379)
  t257 = extract<47:40>(v3379)
  t258 = extract<39:32>(v3379)
  t259 = extract<31:24>(v3379)
  t260 = extract<23:16>(v3379)
  t261 = extract<15:8>(v3379)
  t262 = extract<63:56>(v3392)
  t263 = extract<55:48>(v3392)
  t264 = extract<47:40>(v3392)
  t265 = extract<39:32>(v3392)
  t266 = extract<31:24>(v3392)
  t267 = extract<23:16>(v3392)
  t268 = extract<15:8>(v3392)
  t269 = extract<63:56>(v3405)
  t270 = extract<55:48>(v3405)
  t271 = extract<47:40>(v3405)
  t272 = extract<39:32>(v3405)
  t273 = extract<31:24>(v3405)
  t274 = extract<23:16>(v3405)
  t275 = extract<15:8>(v3405)
  t276 = extract<63:56>(v3418)
  t277 = extract<55:48>(v3418)
  t278 = extract<47:40>(v3418)
  t279 = extract<39:32>(v3418)
  t280 = extract<31:24>(v3418)
  t281 = extract<23:16>(v3418)
  t282 = extract<15:8>(v3418)
  t283 = (v6294 - v6301)
  t284 = extract<63:56>(v6388)
  t285 = extract<55:48>(v6388)
  t286 = extract<47:40>(v6388)
  t287 = extract<39:32>(v6388)
  t288 = extract<31:24>(v6388)
  t289 = extract<23:16>(v6388)
  t290 = extract<15:8>(v6388)
  t291 = (extract<31:0>(v7451) & 0x1bcfcc1)
  t292 = (v7433 - v7426)
  t293 = (extract<31:0>(v7442) + zext<?>(v7468))
  t294 = (v7433 - v7483)
  t295 = (v7474 - (v7458 + zext<?>(v7492)))
  t296 = (v7498 + 0x4de7e60)
  t297 = extract<63:56>(v7579)
  t298 = extract<55:48>(v7579)
  t299 = extract<47:40>(v7579)
  t300 = extract<39:32>(v7579)
  t301 = extract<31:24>(v7579)
  t302 = extract<23:16>(v7579)
  t303 = extract<15:8>(v7579)
  t304 = extract<63:56>(v7980)
  t305 = extract<55:48>(v7980)
  t306 = extract<47:40>(v7980)
  t307 = extract<39:32>(v7980)
  t308 = extract<31:24>(v7980)
  t309 = extract<23:16>(v7980)
  t310 = extract<15:8>(v7980)
  t311 = extract<31:0>(v8034)
  t312 = (v8043 | 0x7ff)
  t313 = (v8060 - v8058)
  t314 = (extract<31:0>(v8082) + extract<31:0>(v8034))
  t315 = (v8060 - v8095)
  t316 = (v8084 - (v8046 + zext<?>(v8104)))
  t317 = (v8110 + 0x7ff)
  t318 = extract<63:56>(v8156)
  t319 = extract<55:48>(v8156)
  t320 = extract<47:40>(v8156)
  t321 = extract<39:32>(v8156)
  t322 = extract<31:24>(v8156)
  t323 = extract<23:16>(v8156)
  t324 = extract<15:8>(v8156)
  t325 = extract<63:56>(v8199)
  t326 = extract<55:48>(v8199)
  t327 = extract<47:40>(v8199)
  t328 = extract<39:32>(v8199)
  t329 = extract<31:24>(v8199)
  t330 = extract<23:16>(v8199)
  t331 = extract<15:8>(v8199)
  t332 = extract<63:56>(v8416)
  t333 = extract<55:48>(v8416)
  t334 = extract<47:40>(v8416)
  t335 = extract<39:32>(v8416)
  t336 = extract<31:24>(v8416)
  t337 = extract<23:16>(v8416)
  t338 = extract<15:8>(v8416)
  t339 = (0x80 | extract<7:0>(v8461))
  t340 = zext<?>(v8479)
  t341 = extract<63:56>(v8502)
  t342 = extract<55:48>(v8502)
  t343 = extract<47:40>(v8502)
  t344 = extract<39:32>(v8502)
  t345 = extract<31:24>(v8502)
  t346 = extract<23:16>(v8502)
  t347 = extract<15:8>(v8502)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423d43f8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424df7e8: mov rbp, rsp
    rbp = v2770;

    // 0x1424df7f2: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1424df7fa: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1424df802: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1424df84a: mov rax, r15
    rax = v2862;

    // 0x1424df854: mov rsi, rcx
    rsi = v2792;

    // 0x1424df85b: mov rcx, rax
    rcx = v2866;

    // 0x1424df878: mov rdi, r13
    rdi = v2794;

    // 0x1424df87b: xor rdi, rdx
    rdi = v2918;

    // 0x1424df882: mov rcx, rdi
    rcx = v2929;

    // 0x1424df889: mov rax, rdi
    rax = v2929;

    // 0x1424df89d: mov r11, r13
    r11 = v2794;

    // 0x1424df8a0: xor r11, r10
    r11 = v2958;

    // 0x1424df8a7: mov rcx, r11
    rcx = v2969;

    // 0x1424df8ae: mov r14, r11
    r14 = v2969;

    // 0x1424df8cd: mov rdi, rsi
    rdi = v2885;

    // 0x1424df8f2: mov r11, r13
    r11 = v2794;

    // 0x1424df8f5: xor r11, r10
    r11 = v3058;

    // 0x1424df8fc: mov rcx, r11
    rcx = v3069;

    // 0x1424df903: mov r14, r11
    r14 = v3069;

    // 0x1424df942: mov r11, r13
    r11 = v2794;

    // 0x1424df945: xor r11, r10
    r11 = v3157;

    // 0x1424df94c: mov rcx, r11
    rcx = v3168;

    // 0x1424df953: mov rbx, r11
    rbx = v3168;

    // 0x1424df991: imul r9, rcx
    r9 = v2910;

    // 0x1424df998: mov r14, qword ptr [rbp - 0x20]
    r14 = v2840;

    // 0x1424df9a0: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1424df9ab: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1424df9b4: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1424df9cc: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1424df9d8: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1424df9e7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1424df9ef: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1424df9fe: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1424dfa0d: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1424dfa1c: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1424dfa2b: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1424dfa42: mov r8, r13
    r8 = v2794;

    // 0x1424dfa48: mov r9, r15
    r9 = v2862;

    // 0x1424dfa4b: sub r9, r13
    r9 = v3463;

    // 0x1424dfa4e: imul r9, rcx
    r9 = v3465;

    // 0x1424dfa59: mov r13, qword ptr [rbp - 0x48]
    r13 = v2796;

    // 0x1424dfa87: mov r8, r15
    r8 = v3535;

    // 0x1424dfaad: imul r10, rcx
    r10 = v3555;

    // 0x1424dfae1: imul r10, rcx
    r10 = v3620;

    // 0x1424dfaf5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2866;

    // 0x1424dfaf9: mov r10, rbx
    r10 = v3667;

    // 0x1424dfb1c: imul r11, rcx
    r11 = v3681;

    // 0x1424dfb27: mov r8, qword ptr [r8 + rdx]
    r8 = t1;

    // 0x1424dfb36: mov rsi, qword ptr [rsi + rdx]
    rsi = t1;

    // 0x1424dfb68: mov r8, rax
    r8 = v3794;

    // 0x1424dfba8: add rax, rsi
    rax = v3770;

    // 0x1424dfbae: mov r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x1424dfbcf: mov r11, rbx
    r11 = v3667;

    // 0x1424dfbe2: imul rdi, rcx
    rdi = v3927;

    // 0x1424dfbed: sub rdx, rsi
    rdx = v3943;

    // 0x1424dfc03: add rax, rsi
    rax = v3977;

    // 0x1424dfc06: mov rdi, rax
    rdi = v3985;

    // 0x1424dfc0d: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x1424dfc11: mov rsi, r13
    rsi = v3999;

    // 0x1424dfc22: mov rax, rsi
    rax = v4003;

    // 0x1424dfc28: mov rcx, rax
    rcx = v4014;

    // 0x1424dfc2b: add rdi, r8
    rdi = v3993;

    // 0x1424dfc5c: add rax, rcx
    rax = v4019;

    // 0x1424dfc73: add rcx, rax
    rcx = v4118;

    // 0x1424dfc76: add rsi, rsi
    rsi = v4111;

    // 0x1424dfc79: mov rdi, rcx
    rdi = v4120;

    // 0x1424dfc7c: sub rcx, rsi
    rcx = v4120;

    // 0x1424dfc82: mov r8, rax
    r8 = v4093;

    // 0x1424dfc96: mov rsi, rax
    rsi = v4093;

    // 0x1424dfcd2: mov rcx, r13
    rcx = v3999;

    // 0x1424dfcd5: mov rdi, r13
    rdi = v3999;

    // 0x1424dfce9: mov rax, rdx
    rax = v4300;

    // 0x1424dfcf7: mov r8, r14
    r8 = v4313;

    // 0x1424dfd09: add r8, rsi
    r8 = v4326;

    // 0x1424dfd13: mov r12, r8
    r12 = v4341;

    // 0x1424dfd16: add r8, rax
    r8 = v4306;

    // 0x1424dfd54: mov rax, rsi
    rax = v4379;

    // 0x1424dfdd6: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x1424dfdf2: mov rdx, rsi
    rdx = v4379;

    // 0x1424dfe74: mov r12, qword ptr [rbp - 0x48]
    r12 = v2796;

    // 0x1424dfed1: mov rcx, r14
    rcx = v4902;

    // 0x1424dfed4: btr rcx, 0x3f
    rcx = v5072;

    // 0x1424dfee3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4255;

    // 0x1424dfeed: mov r15, qword ptr [rbp - 0x38]
    r15 = v3794;

    // 0x1424dff0c: sub rdx, rcx
    rdx = v5128;

    // 0x1424dff1c: add rcx, rsi
    rcx = v5095;

    // 0x1424dff24: add rax, rcx
    rax = v5154;

    // 0x1424dff31: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x1424dff35: mov r8, rsi
    r8 = v5176;

    // 0x1424dff38: xor r8, rdx
    r8 = v5174;

    // 0x1424dff3f: mov rcx, r8
    rcx = v5187;

    // 0x1424dff46: mov rdi, r8
    rdi = v5187;

    // 0x1424dff5a: mov r10, rsi
    r10 = v5176;

    // 0x1424dff5d: mov r11, rsi
    r11 = v5176;

    // 0x1424dff60: xor r10, r9
    r10 = v5216;

    // 0x1424dff67: mov rcx, r10
    rcx = v5229;

    // 0x1424dff6e: mov rsi, r10
    rsi = v5229;

    // 0x1424dffa0: mov r8, r11
    r8 = v5220;

    // 0x1424dffa3: xor r8, rdi
    r8 = v5297;

    // 0x1424dffaa: mov rcx, r8
    rcx = v5308;

    // 0x1424dffb1: mov r9, r8
    r9 = v5308;

    // 0x1424dffdc: mov r9, r11
    r9 = v5220;

    // 0x1424dffdf: mov r14, r11
    r14 = v5220;

    // 0x1424dffe2: xor r9, rdi
    r9 = v5364;

    // 0x1424dffe9: mov rcx, r9
    rcx = v5377;

    // 0x1424dfff0: mov r10, r9
    r10 = v5377;

    // 0x1424dfff7: shr r10, cl
    r10 = v5392;

    // 0x1424e0024: mov r9, r11
    r9 = v5220;

    // 0x1424e0027: xor r9, r8
    r9 = v5449;

    // 0x1424e002e: mov rcx, r9
    rcx = v5460;

    // 0x1424e0035: mov r10, r9
    r10 = v5460;

    // 0x1424e0060: mov rbx, rcx
    rbx = v5521;

    // 0x1424e0071: mov r8, r11
    r8 = v5220;

    // 0x1424e0074: xor r8, rdi
    r8 = v5541;

    // 0x1424e007b: mov rcx, r8
    rcx = v5552;

    // 0x1424e0082: mov rsi, r8
    rsi = v5552;

    // 0x1424e0096: mov r10, r11
    r10 = v5220;

    // 0x1424e0099: xor r10, r9
    r10 = v5581;

    // 0x1424e00a0: mov rcx, r10
    rcx = v5592;

    // 0x1424e00a7: mov r11, r10
    r11 = v5592;

    // 0x1424e00d9: mov r8, r14
    r8 = v5368;

    // 0x1424e00dc: xor r8, rdi
    r8 = v5659;

    // 0x1424e00e3: mov rcx, r8
    rcx = v5670;

    // 0x1424e00ea: mov r10, r8
    r10 = v5670;

    // 0x1424e0112: mov r13, r12
    r13 = v4909;

    // 0x1424e0115: mov r11, r15
    r11 = v5105;

    // 0x1424e0129: sub rdi, rdx
    rdi = v5754;

    // 0x1424e0140: mov r9, r14
    r9 = v5368;

    // 0x1424e0143: mov r12, r14
    r12 = v5368;

    // 0x1424e0146: xor r9, r8
    r9 = v5777;

    // 0x1424e014d: mov rcx, r9
    rcx = v5790;

    // 0x1424e0154: mov r10, r9
    r10 = v5790;

    // 0x1424e0168: mov rbx, r11
    rbx = v5830;

    // 0x1424e0182: mov r11, r8
    r11 = v5863;

    // 0x1424e018f: mov r9, r14
    r9 = v5368;

    // 0x1424e0192: xor r9, r8
    r9 = v5867;

    // 0x1424e0199: mov rcx, r9
    rcx = v5878;

    // 0x1424e01a0: mov r10, r9
    r10 = v5878;

    // 0x1424e01a7: shr r10, cl
    r10 = v5893;

    // 0x1424e01be: add rdi, rdx
    rdi = v5726;

    // 0x1424e01c1: sub r10, rdi
    r10 = v5938;

    // 0x1424e01d5: add rdx, rdi
    rdx = v5945;

    // 0x1424e01e2: mov r9, qword ptr [rbp - 0x88]
    r9 = v3418;

    // 0x1424e01e9: mov r8, r9
    r8 = v5985;

    // 0x1424e01ec: xor r8, rdi
    r8 = t2;

    // 0x1424e01ef: imul r8, rdi
    r8 = t3;

    // 0x1424e01f3: mov rcx, r8
    rcx = v5996;

    // 0x1424e01f6: shr rcx, 0x3c
    rcx = t4;

    // 0x1424e01fa: mov rsi, r8
    rsi = v5996;

    // 0x1424e01fd: shr rsi, 0x20
    rsi = t5;

    // 0x1424e0201: shr rsi, cl
    rsi = t6;

    // 0x1424e0204: xor rsi, r8
    rsi = t7;

    // 0x1424e0211: mov r10, r9
    r10 = v5985;

    // 0x1424e0214: mov r11, r9
    r11 = v5985;

    // 0x1424e0217: xor r10, r8
    r10 = t8;

    // 0x1424e021a: imul r10, r8
    r10 = t9;

    // 0x1424e021e: mov rcx, r10
    rcx = v6045;

    // 0x1424e0221: shr rcx, 0x3c
    rcx = t10;

    // 0x1424e0225: mov r9, r10
    r9 = v6045;

    // 0x1424e0228: shr r9, 0x20
    r9 = t11;

    // 0x1424e022c: shr r9, cl
    r9 = t12;

    // 0x1424e022f: imul rsi, rdi
    rsi = t13;

    // 0x1424e0233: xor r9, r10
    r9 = t14;

    // 0x1424e0236: imul r9, r8
    r9 = t15;

    // 0x1424e023a: xor rsi, r9
    rsi = t16;

    // 0x1424e0247: mov r8, r11
    r8 = v6036;

    // 0x1424e024a: xor r8, rdi
    r8 = t17;

    // 0x1424e024d: imul r8, rdi
    r8 = t18;

    // 0x1424e0251: mov rcx, r8
    rcx = v6107;

    // 0x1424e0254: shr rcx, 0x3c
    rcx = t19;

    // 0x1424e0258: mov r10, r8
    r10 = v6107;

    // 0x1424e025b: shr r10, 0x20
    r10 = t20;

    // 0x1424e025f: shr r10, cl
    r10 = t21;

    // 0x1424e026c: xor rcx, rsi
    rcx = t22;

    // 0x1424e026f: xor r10, r8
    r10 = t23;

    // 0x1424e0272: imul r10, rdi
    r10 = t24;

    // 0x1424e0276: xor r10, r9
    r10 = t25;

    // 0x1424e0283: xor rdi, r10
    rdi = t26;

    // 0x1424e0289: mov r14, qword ptr [rbp - 0x30]
    r14 = v3857;

    // 0x1424e029a: sub rsi, rdx
    rsi = v6183;

    // 0x1424e02a9: or rdi, rcx
    rdi = t27;

    // 0x1424e02ac: sete bl
    rbx = t28;

    // 0x1424e02b9: mov r8, r11
    r8 = v6036;

    // 0x1424e02bc: mov r10, r11
    r10 = v6036;

    // 0x1424e02bf: xor r10, rdi
    r10 = t29;

    // 0x1424e02c2: imul r10, rdi
    r10 = t30;

    // 0x1424e02c6: mov rcx, r10
    rcx = v6232;

    // 0x1424e02c9: shr rcx, 0x3c
    rcx = t31;

    // 0x1424e02cd: mov r11, r10
    r11 = v6232;

    // 0x1424e02d0: shr r11, 0x20
    r11 = t32;

    // 0x1424e02d4: shr r11, cl
    r11 = t33;

    // 0x1424e02e1: mov r15, qword ptr [rbp - 0x50]
    r15 = v4021;

    // 0x1424e02ec: xor r11, r10
    r11 = t34;

    // 0x1424e02ef: imul r11, rdi
    r11 = t35;

    // 0x1424e02f3: xor r11, r9
    r11 = t36;

    // 0x1424e0308: sete cl
    rcx = t37;

    // 0x1424e0310: mov rbx, rcx
    rbx = v6317;

    // 0x1424e0321: mov rdi, r8
    rdi = v6221;

    // 0x1424e0324: xor rdi, rax
    rdi = t38;

    // 0x1424e0327: imul rdi, rax
    rdi = t39;

    // 0x1424e032b: mov rcx, rdi
    rcx = v6348;

    // 0x1424e032e: shr rcx, 0x3c
    rcx = t40;

    // 0x1424e0332: mov r8, rdi
    r8 = v6348;

    // 0x1424e0335: shr r8, 0x20
    r8 = t41;

    // 0x1424e0339: shr r8, cl
    r8 = t42;

    // 0x1424e033c: xor r8, rdi
    r8 = t43;

    // 0x1424e033f: imul r8, rax
    r8 = t44;

    // 0x1424e0343: xor r8, r9
    r8 = t45;

    // 0x1424e034a: mov rcx, r8
    rcx = v6388;

    // 0x1424e034d: sub rcx, rdx
    rcx = v6406;

    // 0x1424e0350: sub rcx, rsi
    rcx = v6408;

    // 0x1424e035d: add rax, rcx
    rax = t46;

    // 0x1424e036a: mov r8, qword ptr [rbp - 0x90]
    r8 = v3740;

    // 0x1424e0371: mov r10, r8
    r10 = v6436;

    // 0x1424e0374: xor r10, rdi
    r10 = t47;

    // 0x1424e0377: imul r10, rdi
    r10 = t48;

    // 0x1424e037b: mov rcx, r10
    rcx = v6447;

    // 0x1424e037e: shr rcx, 0x3c
    rcx = t49;

    // 0x1424e0382: mov r9, r10
    r9 = v6447;

    // 0x1424e0385: shr r9, 0x20
    r9 = t50;

    // 0x1424e0389: shr r9, cl
    r9 = t51;

    // 0x1424e038c: xor r9, r10
    r9 = t52;

    // 0x1424e0399: mov r14, r8
    r14 = v6436;

    // 0x1424e039c: xor r14, r11
    r14 = t53;

    // 0x1424e039f: imul r14, r11
    r14 = t54;

    // 0x1424e03a3: mov rcx, r14
    rcx = v6494;

    // 0x1424e03a6: shr rcx, 0x3c
    rcx = t55;

    // 0x1424e03aa: mov r10, r14
    r10 = v6494;

    // 0x1424e03ad: shr r10, 0x20
    r10 = t56;

    // 0x1424e03b1: shr r10, cl
    r10 = t57;

    // 0x1424e03b4: imul r9, rdi
    r9 = t58;

    // 0x1424e03b8: xor r10, r14
    r10 = t59;

    // 0x1424e03bb: imul r10, r11
    r10 = t60;

    // 0x1424e03bf: xor r10, r9
    r10 = t61;

    // 0x1424e03cc: mov r11, r8
    r11 = v6436;

    // 0x1424e03cf: xor r11, rdi
    r11 = t62;

    // 0x1424e03d2: imul r11, rdi
    r11 = t63;

    // 0x1424e03d6: mov rcx, r11
    rcx = v6556;

    // 0x1424e03d9: shr rcx, 0x3c
    rcx = t64;

    // 0x1424e03dd: mov r14, r11
    r14 = v6556;

    // 0x1424e03e0: shr r14, 0x20
    r14 = t65;

    // 0x1424e03e4: shr r14, cl
    r14 = t66;

    // 0x1424e03f1: xor rcx, r10
    rcx = t67;

    // 0x1424e03f4: xor r14, r11
    r14 = t68;

    // 0x1424e03f7: imul r14, rdi
    r14 = t69;

    // 0x1424e03fb: xor r14, r9
    r14 = t70;

    // 0x1424e0408: xor r11, r14
    r11 = t71;

    // 0x1424e040b: or r11, rcx
    r11 = t72;

    // 0x1424e0418: mov r10, r8
    r10 = v6436;

    // 0x1424e041b: xor r10, rdi
    r10 = t73;

    // 0x1424e041e: imul r10, rdi
    r10 = t74;

    // 0x1424e0422: mov rcx, r10
    rcx = v6639;

    // 0x1424e0425: shr rcx, 0x3c
    rcx = t75;

    // 0x1424e0429: mov r14, r10
    r14 = v6639;

    // 0x1424e042c: shr r14, 0x20
    r14 = t76;

    // 0x1424e0430: shr r14, cl
    r14 = t77;

    // 0x1424e0433: xor r14, r10
    r14 = t78;

    // 0x1424e0436: imul r14, rdi
    r14 = t79;

    // 0x1424e043a: xor r14, r9
    r14 = t80;

    // 0x1424e0447: xor rcx, r14
    rcx = t81;

    // 0x1424e044e: mov r8, qword ptr [rbp - 0x20]
    r8 = v2840;

    // 0x1424e0455: mov r9, r13
    r9 = v5732;

    // 0x1424e045f: add r10, rdx
    r10 = v5975;

    // 0x1424e046c: sub r14, r10
    r14 = v6722;

    // 0x1424e047d: or rcx, r11
    rcx = t82;

    // 0x1424e0480: setne dil
    rdi = t83;

    // 0x1424e0484: mov rcx, r8
    rcx = v6699;

    // 0x1424e048f: mov r11, rdi
    r11 = v6781;

    // 0x1424e049c: xor r12, rdi
    r12 = v6790;

    // 0x1424e04a3: mov rcx, r12
    rcx = v6799;

    // 0x1424e04aa: mov r8, r12
    r8 = v6799;

    // 0x1424e04c3: mov rcx, r8
    rcx = v6839;

    // 0x1424e04c6: sub rcx, rdx
    rcx = v6857;

    // 0x1424e04c9: sub rcx, rsi
    rcx = v6859;

    // 0x1424e04cc: sub rcx, rax
    rcx = v6867;

    // 0x1424e04cf: sub rcx, r14
    rcx = v6875;

    // 0x1424e04df: add r10, qword ptr [rbp - 0xc0]
    r10 = v3286;

    // 0x1424e04e6: add r10, r14
    r10 = v6901;

    // 0x1424e0501: add rcx, rax
    rcx = v6919;

    // 0x1424e0504: mov rdi, rcx
    rdi = v6942;

    // 0x1424e0532: mov r8, r13
    r8 = v5732;

    // 0x1424e054f: mov rsi, rcx
    rsi = v7005;

    // 0x1424e0559: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3299;

    // 0x1424e055d: lea r12, [rdx + r13]
    r12 = v7034;

    // 0x1424e0561: mov r9, qword ptr [rbp - 0x80]
    r9 = v5521;

    // 0x1424e0565: mov r10, r9
    r10 = v7038;

    // 0x1424e056c: mov rcx, r15
    rcx = v7026;

    // 0x1424e056f: sub rcx, r10
    rcx = v7046;

    // 0x1424e057f: imul r14, rdx
    r14 = t84;

    // 0x1424e0583: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5909;

    // 0x1424e0587: or rbx, qword ptr [rbp - 0x40]
    rbx = v5736;

    // 0x1424e0593: sub r12, r10
    r12 = v7036;

    // 0x1424e059f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3723;

    // 0x1424e05a6: shr rdx, cl
    rdx = v7119;

    // 0x1424e05a9: sub r12, rax
    r12 = v7094;

    // 0x1424e05ac: add rdx, r13
    rdx = v7121;

    // 0x1424e05af: sub rdx, r10
    rdx = v7136;

    // 0x1424e05b2: sub rdx, rax
    rdx = v7144;

    // 0x1424e05b5: add r14, r13
    r14 = v7066;

    // 0x1424e05b8: sub r14, r10
    r14 = v7160;

    // 0x1424e05bb: sub r14, rax
    r14 = v7168;

    // 0x1424e05be: add r10, rsi
    r10 = v7013;

    // 0x1424e05c1: add r10, rax
    r10 = v7079;

    // 0x1424e05c4: mov rax, qword ptr [rbp - 0x30]
    rax = v6317;

    // 0x1424e05c8: mov rcx, rax
    rcx = v7200;

    // 0x1424e05cb: or rcx, qword ptr [rbp - 0x10]
    rcx = v6193;

    // 0x1424e05d7: sub rdx, r12
    rdx = v7152;

    // 0x1424e05da: sub r14, r12
    r14 = v7176;

    // 0x1424e05dd: add r10, r12
    r10 = v7222;

    // 0x1424e05e5: sub r14, rdx
    r14 = v7234;

    // 0x1424e05e8: add r10, rdx
    r10 = v7250;

    // 0x1424e05ef: add r10, r14
    r10 = v7270;

    // 0x1424e05f2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x1424e060a: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3351;

    // 0x1424e0611: and rdx, r14
    rdx = t85;

    // 0x1424e0614: add rdx, rdx
    rdx = t86;

    // 0x1424e0621: add rsi, r14
    rsi = t87;

    // 0x1424e0624: mov rdi, rsi
    rdi = v7327;

    // 0x1424e0627: sub rsi, rdx
    rsi = t88;

    // 0x1424e0634: mov r11, qword ptr [rbp - 0x48]
    r11 = v2796;

    // 0x1424e063f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3312;

    // 0x1424e0646: sub rdx, r8
    rdx = t89;

    // 0x1424e0653: add rdx, rcx
    rdx = t90;

    // 0x1424e0656: mov r10, qword ptr [rbp - 0x10]
    r10 = v6193;

    // 0x1424e065a: or r10, r9
    r10 = v7038;

    // 0x1424e065d: or r10, rax
    r10 = v7200;

    // 0x1424e0660: or r10, rbx
    r10 = v7072;

    // 0x1424e0675: mov rcx, r14
    rcx = v7308;

    // 0x1424e0678: and rcx, r9
    rcx = t91;

    // 0x1424e067b: and rdi, r9
    rdi = t92;

    // 0x1424e067e: mov r12, r14
    r12 = v7308;

    // 0x1424e0681: shr r12, 0x25
    r12 = t93;

    // 0x1424e0685: mov rax, r14
    rax = v7308;

    // 0x1424e0688: shr rax, 0x24
    rax = t94;

    // 0x1424e068c: and eax, 0x1bcfcc1
    rax = t95;

    // 0x1424e0694: adc r12d, 0
    r12 = t96;

    // 0x1424e0698: and rsi, r9
    rsi = t97;

    // 0x1424e069e: sbb r12d, eax
    r12 = t98;

    // 0x1424e06a1: add r12d, 0x4de7e60
    r12 = t99;

    // 0x1424e06a8: shl r12, 0x25
    r12 = t100;

    // 0x1424e06ac: or r12, rsi
    r12 = t101;

    // 0x1424e06af: mov al, byte ptr [rbp - 1]
    rax = t102;

    // 0x1424e06b2: or al, byte ptr [rbp - 2]
    rax = t103;

    // 0x1424e06bb: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6788;

    // 0x1424e06c2: or rax, r14
    rax = v7541;

    // 0x1424e06c5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3325;

    // 0x1424e06cc: sub rcx, r12
    rcx = t104;

    // 0x1424e06cf: imul rcx, rax
    rcx = v7559;

    // 0x1424e06d3: add rcx, r12
    rcx = t105;

    // 0x1424e06d6: mov rsi, rcx
    rsi = v7571;

    // 0x1424e06d9: sub r12, r8
    r12 = t106;

    // 0x1424e06dc: sub r12, r10
    r12 = v7581;

    // 0x1424e06e9: add r12, rcx
    r12 = t107;

    // 0x1424e06ec: sub rdx, r10
    rdx = v7376;

    // 0x1424e06ef: add r10, r8
    r10 = v7356;

    // 0x1424e06f2: mov r9, qword ptr [rbp - 0x18]
    r9 = v6732;

    // 0x1424e06fa: sub rdx, r12
    rdx = v7607;

    // 0x1424e06fd: add r10, r12
    r10 = v7615;

    // 0x1424e0711: add rcx, rdx
    rcx = v7647;

    // 0x1424e0714: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x1424e073a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2794;

    // 0x1424e073e: mov r12, r8
    r12 = v7702;

    // 0x1424e0741: xor r12, rdi
    r12 = v7700;

    // 0x1424e0748: mov rcx, r12
    rcx = v7713;

    // 0x1424e074f: mov rdx, r12
    rdx = v7713;

    // 0x1424e0777: mov rdi, r8
    rdi = v7702;

    // 0x1424e077a: xor rdi, rsi
    rdi = v7763;

    // 0x1424e0781: mov rcx, rdi
    rcx = v7774;

    // 0x1424e0788: mov r12, rdi
    r12 = v7774;

    // 0x1424e07b7: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3338;

    // 0x1424e07be: add rsi, r13
    rsi = v7836;

    // 0x1424e07c6: sub r15, rsi
    r15 = v7026;

    // 0x1424e07d3: sub rdx, r10
    rdx = v7866;

    // 0x1424e07e3: add rsi, qword ptr [rbp - 0x20]
    rsi = v7005;

    // 0x1424e07e7: add rsi, r10
    rsi = v7874;

    // 0x1424e07ee: add rsi, rcx
    rsi = v7912;

    // 0x1424e0802: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3351;

    // 0x1424e0809: mov rdx, r11
    rdx = v7944;

    // 0x1424e080c: sub rdx, rcx
    rdx = t108;

    // 0x1424e0819: add rsi, rdx
    rsi = t109;

    // 0x1424e0829: imul rsi, rax
    rsi = v7958;

    // 0x1424e082d: add rdx, rsi
    rdx = t110;

    // 0x1424e0841: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x1424e084d: add rcx, rdx
    rcx = v8001;

    // 0x1424e0857: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3723;

    // 0x1424e085e: mov rcx, r8
    rcx = v8030;

    // 0x1424e0861: shr rcx, 0x25
    rcx = t111;

    // 0x1424e086a: mov esi, ecx
    rsi = t112;

    // 0x1424e086c: or esi, edx
    rsi = t113;

    // 0x1424e086e: lea rdi, [r8 - 1]
    rdi = t114;

    // 0x1424e0872: mov r10, r8
    r10 = v8030;

    // 0x1424e087f: and rdi, r9
    rdi = t115;

    // 0x1424e0888: setne r8b
    r8 = t116;

    // 0x1424e088c: add r8d, ecx
    r8 = t117;

    // 0x1424e088f: mov rcx, r10
    rcx = v8056;

    // 0x1424e0892: and rcx, r9
    rcx = t118;

    // 0x1424e0898: sbb r8d, esi
    r8 = t119;

    // 0x1424e089b: add r8d, edx
    r8 = t120;

    // 0x1424e089e: shl r8, 0x25
    r8 = t121;

    // 0x1424e08a2: or r8, rcx
    r8 = t122;

    // 0x1424e08a5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3366;

    // 0x1424e08ac: sub rcx, r8
    rcx = t123;

    // 0x1424e08af: imul rcx, rax
    rcx = v8144;

    // 0x1424e08b3: add rcx, r8
    rcx = t124;

    // 0x1424e08bd: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3379;

    // 0x1424e08c4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x1424e08c8: sub rcx, rdx
    rcx = v8175;

    // 0x1424e08cb: imul rcx, rax
    rcx = v8179;

    // 0x1424e08cf: add rcx, rdx
    rcx = v8187;

    // 0x1424e08d2: mov rsi, rcx
    rsi = v8191;

    // 0x1424e08d5: mov rcx, rdx
    rcx = v8177;

    // 0x1424e08d8: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4255;

    // 0x1424e08e2: mov rdx, rcx
    rdx = v8205;

    // 0x1424e08e5: mov r15, qword ptr [rbp - 0x80]
    r15 = v5521;

    // 0x1424e08ed: add r8, rdx
    r8 = v8203;

    // 0x1424e08f0: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5077;

    // 0x1424e08ff: add rdx, r9
    rdx = v8239;

    // 0x1424e0902: sub rcx, rdx
    rcx = v8205;

    // 0x1424e0905: mov rdx, rcx
    rdx = v8251;

    // 0x1424e0908: mov r12, qword ptr [rbp - 0x70]
    r12 = v7204;

    // 0x1424e0910: sub r11, r8
    r11 = t125;

    // 0x1424e0913: sub r11, rdx
    r11 = v8267;

    // 0x1424e0916: sub r11, r9
    r11 = v8275;

    // 0x1424e0919: add r9, r8
    r9 = v8221;

    // 0x1424e091c: sub rcx, rdx
    rcx = v8251;

    // 0x1424e091f: add r9, rdx
    r9 = v8291;

    // 0x1424e0922: mov r8, qword ptr [rbp - 0x18]
    r8 = v6732;

    // 0x1424e092a: sub rcx, r11
    rcx = v8299;

    // 0x1424e092d: add r9, r11
    r9 = v8307;

    // 0x1424e0934: add r9, rcx
    r9 = v8329;

    // 0x1424e094f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2796;

    // 0x1424e0956: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3392;

    // 0x1424e095d: sub rsi, rcx
    rsi = t126;

    // 0x1424e096a: add rdx, rsi
    rdx = t127;

    // 0x1424e097a: imul rdx, rax
    rdx = v8394;

    // 0x1424e097e: add rsi, rdx
    rsi = t128;

    // 0x1424e0992: mov rdx, rdi
    rdx = v8373;

    // 0x1424e099e: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3405;

    // 0x1424e09a5: or dl, dil
    rdx = t129;

    // 0x1424e09a8: mov rsi, rdi
    rsi = v8461;

    // 0x1424e09ab: and rsi, 0xffffffffffffff00
    rsi = t130;

    // 0x1424e09b2: movzx edx, dl
    rdx = t131;

    // 0x1424e09b5: or rdx, rsi
    rdx = t132;

    // 0x1424e09b8: sub rdi, rdx
    rdi = t133;

    // 0x1424e09bb: imul rdi, rax
    rdi = v8490;

    // 0x1424e09bf: add rdi, rdx
    rdi = t134;

    // 0x1424e09c9: mov rax, qword ptr [rbp - 0x88]
    rax = v3418;

    // 0x1424e09d0: add rax, r13
    rax = v8521;

    // 0x1424e09d3: add r13, qword ptr [rbp - 0x90]
    r13 = v3740;

    // 0x1424e09da: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7400;

    // 0x1424e09e2: sub r13, rdx
    r13 = v8531;

    // 0x1424e09e5: sub rax, rdx
    rax = v8523;

    // 0x1424e09e8: add rdx, qword ptr [rbp - 0x20]
    rdx = v7005;

    // 0x1424e09f0: mov r9, r8
    r9 = v8315;

    // 0x1424e09f3: sub rax, r13
    rax = v8553;

    // 0x1424e09f6: add rdx, r13
    rdx = v8569;

    // 0x1424e09fd: add rdx, rax
    rdx = v8591;

    // 0x1424e0a07: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3286;

    // 0x1424e0a0e: mov rax, rsi
    rax = v8614;

    // 0x1424e0a36: add rax, rdx
    rax = v8646;

    // 0x1424e0a4a: add rax, qword ptr [rbp - 0x50]
    rax = t135;

    // 0x1424e0a53: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3364;

    // 0x1424e0a5a: mov rdx, rsi
    rdx = v8614;

    // 0x1424e0a6d: add rcx, rax
    rcx = v8705;

    // 0x1424e0a9d: add rcx, rdx
    rcx = v8744;

    // 0x1424e0aa5: sub rdx, rcx
    rdx = v8740;

    // 0x1424e0ab2: add rsi, rdx
    rsi = v8766;

    // 0x1424e0aba: sub rdx, rsi
    rdx = v8758;

    // 0x1424e0ac7: add rdi, rdx
    rdi = v8788;

    // 0x1424e0ace: sub rdx, rdi
    rdx = v8780;

    // 0x1424e0adb: add r8, rdx
    r8 = v8810;

    // 0x1424e0ae2: sub rdx, r8
    rdx = v8802;

    // 0x1424e0aef: add r9, rdx
    r9 = v8832;

    // 0x1424e0af6: add rax, r10
    rax = v8691;

    // 0x1424e0af9: add rax, rcx
    rax = v8846;

    // 0x1424e0afc: add rax, rsi
    rax = v8854;

    // 0x1424e0aff: add rax, rdi
    rax = v8862;

    // 0x1424e0b02: add rax, r8
    rax = v8870;

    // 0x1424e0b05: add rax, r9
    rax = v8878;

    // 0x1424e0b19: mov r12, rbx
    r12 = v7667;

    // 0x1424e0b23: pop rbp
    rbp = v2057;

    // 0x140434dc5: mov rsp, r12
    rsp = v8912;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7274;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7659;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7579;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7916;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7980;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8156;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8341;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8199;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8416;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8502;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8595;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140434dd5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t136;
    *(uint8_t*)0x7fff001fee4e = t137;
    *(uint8_t*)0x7fff001fee4d = t138;
    *(uint8_t*)0x7fff001fee4c = t139;
    *(uint8_t*)0x7fff001fee4b = t140;
    *(uint8_t*)0x7fff001fee4a = t141;
    *(uint8_t*)0x7fff001fee49 = t142;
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
    *(uint8_t*)0x7fff001fee77 = t143;
    *(uint8_t*)0x7fff001fee76 = t144;
    *(uint8_t*)0x7fff001fee75 = t145;
    *(uint8_t*)0x7fff001fee74 = t146;
    *(uint8_t*)0x7fff001fee73 = t147;
    *(uint8_t*)0x7fff001fee72 = t148;
    *(uint8_t*)0x7fff001fee71 = t149;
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
    *(uint8_t*)0x7fff001fee97 = t150;
    *(uint8_t*)0x7fff001fee96 = t151;
    *(uint8_t*)0x7fff001fee95 = t152;
    *(uint8_t*)0x7fff001fee94 = t153;
    *(uint8_t*)0x7fff001fee93 = t154;
    *(uint8_t*)0x7fff001fee92 = t155;
    *(uint8_t*)0x7fff001fee91 = t156;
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
    *(uint8_t*)0x7fff001feecf = t157;
    *(uint8_t*)0x7fff001feece = t158;
    *(uint8_t*)0x7fff001feecd = t159;
    *(uint8_t*)0x7fff001feecc = t160;
    *(uint8_t*)0x7fff001feecb = t161;
    *(uint8_t*)0x7fff001feeca = t162;
    *(uint8_t*)0x7fff001feec9 = t163;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001fef2f = t171;
    *(uint8_t*)0x7fff001fef2e = t172;
    *(uint8_t*)0x7fff001fef2d = t173;
    *(uint8_t*)0x7fff001fef2c = t174;
    *(uint8_t*)0x7fff001fef2b = t175;
    *(uint8_t*)0x7fff001fef2a = t176;
    *(uint8_t*)0x7fff001fef29 = t177;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t178;
    *(uint8_t*)0x7fff001fef3e = t179;
    *(uint8_t*)0x7fff001fef3d = t180;
    *(uint8_t*)0x7fff001fef3c = t181;
    *(uint8_t*)0x7fff001fef3b = t182;
    *(uint8_t*)0x7fff001fef3a = t183;
    *(uint8_t*)0x7fff001fef39 = t184;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t185;
    *(uint8_t*)0x7fff001fef46 = t186;
    *(uint8_t*)0x7fff001fef45 = t187;
    *(uint8_t*)0x7fff001fef44 = t188;
    *(uint8_t*)0x7fff001fef43 = t189;
    *(uint8_t*)0x7fff001fef42 = t190;
    *(uint8_t*)0x7fff001fef41 = t191;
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
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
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
    *(uint8_t*)0x7fff001fef97 = t199;
    *(uint8_t*)0x7fff001fef96 = t200;
    *(uint8_t*)0x7fff001fef95 = t201;
    *(uint8_t*)0x7fff001fef94 = t202;
    *(uint8_t*)0x7fff001fef93 = t203;
    *(uint8_t*)0x7fff001fef92 = t204;
    *(uint8_t*)0x7fff001fef91 = t205;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t206;
    *(uint8_t*)0x7fff001fef9e = t207;
    *(uint8_t*)0x7fff001fef9d = t208;
    *(uint8_t*)0x7fff001fef9c = t209;
    *(uint8_t*)0x7fff001fef9b = t210;
    *(uint8_t*)0x7fff001fef9a = t211;
    *(uint8_t*)0x7fff001fef99 = t212;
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
    *(uint8_t*)0x7fff001fefb7 = t213;
    *(uint8_t*)0x7fff001fefb6 = t214;
    *(uint8_t*)0x7fff001fefb5 = t215;
    *(uint8_t*)0x7fff001fefb4 = t216;
    *(uint8_t*)0x7fff001fefb3 = t217;
    *(uint8_t*)0x7fff001fefb2 = t218;
    *(uint8_t*)0x7fff001fefb1 = t219;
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

    // 0x140401df4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423d4409: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423d441a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424df7e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424df814: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x767e4bd097d9480f;

    // 0x1424df817: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1424df827: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x767e4bd097d94810;

    // 0x1424df82a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xb;
    *(uint8_t*)0x7fff001fedee = 0xbc;
    *(uint8_t*)0x7fff001feded = 0xbd;
    *(uint8_t*)0x7fff001fedec = 0xd1;
    *(uint8_t*)0x7fff001fedeb = 0xa4;
    *(uint8_t*)0x7fff001fedea = 0x34;
    *(uint8_t*)0x7fff001fede9 = 0x9;
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x1424df832: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x1424df850: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x1424df857: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1424df8e2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424df917: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3005;

    // 0x1424df925: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424df935: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1424df973: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424df979: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x1424df9a4: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x57;
    *(uint8_t*)0x7fff001fed76 = 0xbb;
    *(uint8_t*)0x7fff001fed75 = 0x67;
    *(uint8_t*)0x7fff001fed74 = 0xce;
    *(uint8_t*)0x7fff001fed73 = 0xbd;
    *(uint8_t*)0x7fff001fed72 = 0x2a;
    *(uint8_t*)0x7fff001fed71 = 0x16;
    *(uint64_t*)0x7fff001fed70 = v3286;

    // 0x1424df9b0: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t220;
    *(uint8_t*)0x7fff001fedc6 = t221;
    *(uint8_t*)0x7fff001fedc5 = t222;
    *(uint8_t*)0x7fff001fedc4 = t223;
    *(uint8_t*)0x7fff001fedc3 = t224;
    *(uint8_t*)0x7fff001fedc2 = t225;
    *(uint8_t*)0x7fff001fedc1 = t226;
    *(uint64_t*)0x7fff001fedc0 = v3299;

    // 0x1424df9b9: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t227;
    *(uint8_t*)0x7fff001fed5e = t228;
    *(uint8_t*)0x7fff001fed5d = t229;
    *(uint8_t*)0x7fff001fed5c = t230;
    *(uint8_t*)0x7fff001fed5b = t231;
    *(uint8_t*)0x7fff001fed5a = t232;
    *(uint8_t*)0x7fff001fed59 = t233;
    *(uint64_t*)0x7fff001fed58 = v3312;

    // 0x1424df9c5: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3325;

    // 0x1424df9d1: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t234;
    *(uint8_t*)0x7fff001fed4e = t235;
    *(uint8_t*)0x7fff001fed4d = t236;
    *(uint8_t*)0x7fff001fed4c = t237;
    *(uint8_t*)0x7fff001fed4b = t238;
    *(uint8_t*)0x7fff001fed4a = t239;
    *(uint8_t*)0x7fff001fed49 = t240;
    *(uint64_t*)0x7fff001fed48 = v3338;

    // 0x1424df9e0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t241;
    *(uint8_t*)0x7fff001fed8e = t242;
    *(uint8_t*)0x7fff001fed8d = t243;
    *(uint8_t*)0x7fff001fed8c = t244;
    *(uint8_t*)0x7fff001fed8b = t245;
    *(uint8_t*)0x7fff001fed8a = t246;
    *(uint8_t*)0x7fff001fed89 = t247;
    *(uint64_t*)0x7fff001fed88 = v3351;

    // 0x1424df9f7: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t248;
    *(uint8_t*)0x7fff001fed46 = t249;
    *(uint8_t*)0x7fff001fed45 = t250;
    *(uint8_t*)0x7fff001fed44 = t251;
    *(uint8_t*)0x7fff001fed43 = t252;
    *(uint8_t*)0x7fff001fed42 = t253;
    *(uint8_t*)0x7fff001fed41 = t254;
    *(uint64_t*)0x7fff001fed40 = v3366;

    // 0x1424dfa06: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t255;
    *(uint8_t*)0x7fff001fed3e = t256;
    *(uint8_t*)0x7fff001fed3d = t257;
    *(uint8_t*)0x7fff001fed3c = t258;
    *(uint8_t*)0x7fff001fed3b = t259;
    *(uint8_t*)0x7fff001fed3a = t260;
    *(uint8_t*)0x7fff001fed39 = t261;
    *(uint64_t*)0x7fff001fed38 = v3379;

    // 0x1424dfa15: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t262;
    *(uint8_t*)0x7fff001fed36 = t263;
    *(uint8_t*)0x7fff001fed35 = t264;
    *(uint8_t*)0x7fff001fed34 = t265;
    *(uint8_t*)0x7fff001fed33 = t266;
    *(uint8_t*)0x7fff001fed32 = t267;
    *(uint8_t*)0x7fff001fed31 = t268;
    *(uint64_t*)0x7fff001fed30 = v3392;

    // 0x1424dfa24: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t269;
    *(uint8_t*)0x7fff001fed2e = t270;
    *(uint8_t*)0x7fff001fed2d = t271;
    *(uint8_t*)0x7fff001fed2c = t272;
    *(uint8_t*)0x7fff001fed2b = t273;
    *(uint8_t*)0x7fff001fed2a = t274;
    *(uint8_t*)0x7fff001fed29 = t275;
    *(uint64_t*)0x7fff001fed28 = v3405;

    // 0x1424dfa33: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t276;
    *(uint8_t*)0x7fff001fedae = t277;
    *(uint8_t*)0x7fff001fedad = t278;
    *(uint8_t*)0x7fff001fedac = t279;
    *(uint8_t*)0x7fff001fedab = t280;
    *(uint8_t*)0x7fff001fedaa = t281;
    *(uint8_t*)0x7fff001feda9 = t282;
    *(uint64_t*)0x7fff001feda8 = v3418;

    // 0x1424dfa3a: mov qword ptr [r10 + rdx], r9
    *(uint8_t*)0x7fff001fed1f = t234;
    *(uint8_t*)0x7fff001fed1e = t235;
    *(uint8_t*)0x7fff001fed1d = t236;
    *(uint8_t*)0x7fff001fed1c = t237;
    *(uint8_t*)0x7fff001fed1b = t238;
    *(uint8_t*)0x7fff001fed1a = t239;
    *(uint8_t*)0x7fff001fed19 = t240;
    *(uint64_t*)0x7fff001fed18 = v3338;

    // 0x1424dfa3e: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1424dfa6c: mov dword ptr [r9 + rdx], ebx
    *(uint32_t*)0x7fff001fed18 = 0x671420f0;

    // 0x1424dfa7d: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3364;

    // 0x1424dfb2b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = v3432;
    *(uint8_t*)0x7fff001fed86 = v3433;
    *(uint8_t*)0x7fff001fed85 = v3434;
    *(uint8_t*)0x7fff001fed84 = v3435;
    *(uint8_t*)0x7fff001fed83 = v3509;
    *(uint8_t*)0x7fff001fed82 = v3510;
    *(uint8_t*)0x7fff001fed81 = v3511;
    *(uint64_t*)0x7fff001fed80 = v3723;

    // 0x1424dfb3a: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = v3432;
    *(uint8_t*)0x7fff001feda6 = v3433;
    *(uint8_t*)0x7fff001feda5 = v3434;
    *(uint8_t*)0x7fff001feda4 = v3435;
    *(uint8_t*)0x7fff001feda3 = v3509;
    *(uint8_t*)0x7fff001feda2 = v3510;
    *(uint8_t*)0x7fff001feda1 = v3511;
    *(uint64_t*)0x7fff001feda0 = v3740;

    // 0x1424dfb45: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fed1f = t241;
    *(uint8_t*)0x7fff001fed1e = t242;
    *(uint8_t*)0x7fff001fed1d = t243;
    *(uint8_t*)0x7fff001fed1c = t244;
    *(uint8_t*)0x7fff001fed1b = t245;
    *(uint8_t*)0x7fff001fed1a = t246;
    *(uint8_t*)0x7fff001fed19 = t247;
    *(uint64_t*)0x7fff001fed18 = v3351;

    // 0x1424dfb62: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xec002bab9e2c2250;

    // 0x1424dfb6b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3794;

    // 0x1424dfb9d: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x9b4eeda86f3364b4;

    // 0x1424dfba4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3857;

    // 0x1424dfc2e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4021;

    // 0x1424dfca8: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4180;

    // 0x1424dfcb2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfcc6: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x84;
    *(uint8_t*)0x7fff001fed96 = 0x3e;
    *(uint8_t*)0x7fff001fed95 = 0x5;
    *(uint8_t*)0x7fff001fed94 = 0x99;
    *(uint8_t*)0x7fff001fed93 = 0x25;
    *(uint8_t*)0x7fff001fed92 = 0xcd;
    *(uint8_t*)0x7fff001fed91 = 0x80;
    *(uint64_t*)0x7fff001fed90 = v4255;

    // 0x1424dfd05: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4326;

    // 0x1424dfd0c: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1424dfd69: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfd70: mov dword ptr [rbp - 0x10], r15d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1424dfd77: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfd7e: mov dword ptr [rbp - 0x18], r10d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1424dfdab: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfdb5: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfdfb: cmp qword ptr [rbp - 0x40], r12
    *(bytes<0>*)<sym> = v4326;

    // 0x1424dfe02: cmp rsi, r12
    *(bytes<0>*)<sym> = v4379;

    // 0x1424dfe23: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfe35: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfe7f: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x1424dfe89: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfe97: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfeb3: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfebe: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424dfedc: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xaf;
    *(uint8_t*)0x7fff001fed66 = 0x80;
    *(uint8_t*)0x7fff001fed65 = 0x68;
    *(uint8_t*)0x7fff001fed64 = 0x9b;
    *(uint8_t*)0x7fff001fed63 = 0x3e;
    *(uint8_t*)0x7fff001fed62 = 0xaf;
    *(uint8_t*)0x7fff001fed61 = 0xcd;
    *(uint64_t*)0x7fff001fed60 = v5077;

    // 0x1424e0053: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x60ab8445e0d05a80;

    // 0x1424e0063: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5521;

    // 0x1424e011b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5736;

    // 0x1424e017b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc17d140eedcb078a;

    // 0x1424e01b0: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5909;

    // 0x1424e02a1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6193;

    // 0x1424e02e5: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v5166;

    // 0x1424e0300: cmp r11, rax
    *(bytes<0>*)<sym> = t283;

    // 0x1424e0313: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6317;

    // 0x1424e0346: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t284;
    *(uint8_t*)0x7fff001fede6 = t285;
    *(uint8_t*)0x7fff001fede5 = t286;
    *(uint8_t*)0x7fff001fede4 = t287;
    *(uint8_t*)0x7fff001fede3 = t288;
    *(uint8_t*)0x7fff001fede2 = t289;
    *(uint8_t*)0x7fff001fede1 = t290;
    *(uint64_t*)0x7fff001fede0 = v6388;

    // 0x1424e0473: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6732;

    // 0x1424e04bf: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xf6;
    *(uint8_t*)0x7fff001fedce = 0x4c;
    *(uint8_t*)0x7fff001fedcd = 0xed;
    *(uint8_t*)0x7fff001fedcc = 0x9c;
    *(uint8_t*)0x7fff001fedcb = 0xd7;
    *(uint8_t*)0x7fff001fedca = 0x18;
    *(uint8_t*)0x7fff001fedc9 = 0x3b;
    *(uint64_t*)0x7fff001fedc8 = v6839;

    // 0x1424e04fa: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6788;

    // 0x1424e0507: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xe6;
    *(uint8_t*)0x7fff001fedd6 = 0x91;
    *(uint8_t*)0x7fff001fedd5 = 0x44;
    *(uint8_t*)0x7fff001fedd4 = 0x56;
    *(uint8_t*)0x7fff001fedd3 = 0xf1;
    *(uint8_t*)0x7fff001fedd2 = 0x44;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v6942;

    // 0x1424e0552: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7005;

    // 0x1424e058f: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7072;

    // 0x1424e05cf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7204;

    // 0x1424e05f9: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xe6;
    *(uint8_t*)0x7fff001fee46 = 0x91;
    *(uint8_t*)0x7fff001fee45 = 0x44;
    *(uint8_t*)0x7fff001fee44 = 0x56;
    *(uint8_t*)0x7fff001fee43 = 0xf1;
    *(uint8_t*)0x7fff001fee42 = 0x44;
    *(uint8_t*)0x7fff001fee41 = 0x3d;
    *(uint64_t*)0x7fff001fee40 = v6950;

    // 0x1424e05fc: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7274;

    // 0x1424e0663: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7400;

    // 0x1424e068c: and eax, 0x1bcfcc1
    *(bytes<0>*)<sym> = t291;

    // 0x1424e0691: cmp rdi, rcx
    *(bytes<0>*)<sym> = t292;

    // 0x1424e0694: adc r12d, 0
    *(bytes<0>*)<sym> = t293;

    // 0x1424e069b: cmp rdi, rsi
    *(bytes<0>*)<sym> = t294;

    // 0x1424e069e: sbb r12d, eax
    *(bytes<0>*)<sym> = t295;

    // 0x1424e06a1: add r12d, 0x4de7e60
    *(bytes<0>*)<sym> = t296;

    // 0x1424e071b: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v7659;

    // 0x1424e071f: mov qword ptr [rbx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t297;
    *(uint8_t*)0x7fff001fee8e = t298;
    *(uint8_t*)0x7fff001fee8d = t299;
    *(uint8_t*)0x7fff001fee8c = t300;
    *(uint8_t*)0x7fff001fee8b = t301;
    *(uint8_t*)0x7fff001fee8a = t302;
    *(uint8_t*)0x7fff001fee89 = t303;
    *(uint64_t*)0x7fff001fee88 = v7579;

    // 0x1424e07f1: mov qword ptr [rbx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7916;

    // 0x1424e0830: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t304;
    *(uint8_t*)0x7fff001feece = t305;
    *(uint8_t*)0x7fff001feecd = t306;
    *(uint8_t*)0x7fff001feecc = t307;
    *(uint8_t*)0x7fff001feecb = t308;
    *(uint8_t*)0x7fff001feeca = t309;
    *(uint8_t*)0x7fff001feec9 = t310;
    *(uint64_t*)0x7fff001feec8 = v7980;

    // 0x1424e0850: mov qword ptr [rbx + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8011;

    // 0x1424e086a: mov esi, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x1424e086c: or esi, edx
    *(bytes<0>*)<sym> = t312;

    // 0x1424e0885: cmp rdi, r9
    *(bytes<0>*)<sym> = t313;

    // 0x1424e088c: add r8d, ecx
    *(bytes<0>*)<sym> = t314;

    // 0x1424e0895: cmp rdi, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x1424e0898: sbb r8d, esi
    *(bytes<0>*)<sym> = t316;

    // 0x1424e089b: add r8d, edx
    *(bytes<0>*)<sym> = t317;

    // 0x1424e08b6: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t318;
    *(uint8_t*)0x7fff001fef2e = t319;
    *(uint8_t*)0x7fff001fef2d = t320;
    *(uint8_t*)0x7fff001fef2c = t321;
    *(uint8_t*)0x7fff001fef2b = t322;
    *(uint8_t*)0x7fff001fef2a = t323;
    *(uint8_t*)0x7fff001fef29 = t324;
    *(uint64_t*)0x7fff001fef28 = v8156;

    // 0x1424e0937: mov qword ptr [rbx + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x84;
    *(uint8_t*)0x7fff001fef36 = 0x3e;
    *(uint8_t*)0x7fff001fef35 = 0x5;
    *(uint8_t*)0x7fff001fef34 = 0x99;
    *(uint8_t*)0x7fff001fef33 = 0x25;
    *(uint8_t*)0x7fff001fef32 = 0xcd;
    *(uint8_t*)0x7fff001fef31 = 0x80;
    *(uint64_t*)0x7fff001fef30 = v8341;

    // 0x1424e093e: mov qword ptr [rbx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t325;
    *(uint8_t*)0x7fff001fef3e = t326;
    *(uint8_t*)0x7fff001fef3d = t327;
    *(uint8_t*)0x7fff001fef3c = t328;
    *(uint8_t*)0x7fff001fef3b = t329;
    *(uint8_t*)0x7fff001fef3a = t330;
    *(uint8_t*)0x7fff001fef39 = t331;
    *(uint64_t*)0x7fff001fef38 = v8199;

    // 0x1424e0981: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t332;
    *(uint8_t*)0x7fff001fef66 = t333;
    *(uint8_t*)0x7fff001fef65 = t334;
    *(uint8_t*)0x7fff001fef64 = t335;
    *(uint8_t*)0x7fff001fef63 = t336;
    *(uint8_t*)0x7fff001fef62 = t337;
    *(uint8_t*)0x7fff001fef61 = t338;
    *(uint64_t*)0x7fff001fef60 = v8416;

    // 0x1424e09b2: movzx edx, dl
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x1424e09c2: mov qword ptr [rbx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v8502;

    // 0x1424e0a00: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8595;

    // 0x1424e0a39: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x81;
    *(uint8_t*)0x7fff001fefde = 0xc4;
    *(uint8_t*)0x7fff001fefdd = 0x6a;
    *(uint8_t*)0x7fff001fefdc = 0xc;
    *(uint8_t*)0x7fff001fefdb = 0xd8;
    *(uint8_t*)0x7fff001fefda = 0x62;
    *(uint8_t*)0x7fff001fefd9 = 0x22;
    *(uint64_t*)0x7fff001fefd8 = v8658;

    // 0x1424e0a70: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0x98;
    *(uint64_t*)0x7fff001fefe0 = v8713;

    // 0x140434dc8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x140434dcd;

    // 0x140434dd5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x140434dd9;

    // 0x843e059925cd95ce: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = 0x18;
```
