# Devirtualized pseudocode — chain driver_14043ded5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043ded5` |
| seed | `0x42221cfe8ab1fa79` |
| insns_emulated | `3808` |
| expected_insns | `1121` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x20d7105defd886a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1099 |
| raw mem_writes | 6467 |
| stmts after lifting | 2506 |
| constant-only writes before fold | 1602 |
| constant-only writes after fold  | 1602 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 870 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0xd7355124ea276e2d
   rcx = 0xd7355124ea276e2d
   rdx = 0x728ce4e92bac4756
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x20d7105defd886c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3315)
    t2 = (v3289 * v3316)
    t3 = (v3307 + v3334)
    t4 = (v4518 * v4552)
    t5 = (v4544 + v4554)
    t6 = (v4996 * v4552)
    t7 = (v5018 - v5004)
    t8 = concat(extract<63:8>(v6087), 0x0)
    t9 = (v6134 * v6136)
   t10 = (v6136 * v6148)
   t11 = (v6180 + v6172)
   t12 = (v6156 + v6190)
   t13 = (v6172 - v6190)
   t14 = -(v6190)
   t15 = (v6229 + v6202)
   t16 = (v6605 + v6202)
   t17 = (v6620 + v6636)
   t18 = (v6686 * v6688)
   t19 = (v6722 * v6688)
   t20 = (v6724 * v6702)
   t21 = (v6726 + v6734)
   t22 = (v6710 + v6754)
   t23 = -(v6754)
   t24 = (v6730 + v6766)
   t25 = (v6946 * v6942)
   t26 = (v6967 * v6961)
   t27 = (v6961 * v6973)
   t28 = (v6975 + v6948)
   t29 = (v6999 * v6965)
   t30 = (v7001 + v6969)
   t31 = (v6991 + v7005)
   t32 = (v6995 + v7005)
   t33 = (v6965 * v6973)
   t34 = (v7055 + v7031)
   t35 = (v7360 - v7272)
   t36 = (v7370 + v7362)
   t37 = (v7484 + v7480)
   t38 = (v7584 & 0xffffffffffffff00)
   t39 = (v7593 | v7586)
   t40 = (v7602 * v7595)
   t41 = (v7608 * v7595)
   t42 = (v7738 + v7586)
   t43 = (v7582 + v7610)
   t44 = (v7740 + v7764)
   t45 = (v7604 + v7786)
   t46 = (v7762 - v7786)
   t47 = (v7812 + v7764)
   t48 = (v7819 - v7782)
   t49 = (v7849 + v7841)
   t50 = (v8029 - v8031)
   t51 = (v8033 + v8020)
   t52 = (v8049 + v8041)
   t53 = (v8031 + v8059)
   t54 = (v8071 - v8063)
   t55 = (v8085 - v8063)
   t56 = -(v8103)
   t57 = (v8645 * v8643)
   t58 = (v8651 >> 0x20)
   t59 = (v8660 >> 0x3c)
   t60 = (v8653 >> (zext<64>(extract<7:0>(v8662)) & 0x3f))
   t61 = concat(extract<63:8>(v8662), ((v8681 == 1) ? 0x1 : 0x0))
   t62 = concat(extract<63:8>(v8533), ((v8690 == 1) ? 0x1 : 0x0))
   t63 = concat(extract<63:8>(v8533), (((v8690 == 1) ? 0x1 : 0x0) | ((v8681 == 1) ? 0x1 : 0x0)))
   t64 = (v8647 ^ v8669)
   t65 = (v8702 * v8643)
   t66 = (v8709 ^ v8641)
   t67 = (0xfffffffffffffffe + v8639)
   t68 = (0x2 + v8720)
   t69 = (v8730 - v8639)
   t70 = (v8741 * v8713)
   t71 = (v8747 ^ v8743)
   t72 = (v8749 + v8733)
   t73 = (v8764 * v8713)
   t74 = (v8770 ^ v8766)
   t75 = (v8788 * v8713)
   t76 = (v8641 ^ v8794)
   t77 = (v8796 ^ v8790)
   t78 = (v8810 * v8713)
   t79 = (v8816 - v8812)
   t80 = extract<63:56>(v2048)
   t81 = extract<55:48>(v2048)
   t82 = extract<47:40>(v2048)
   t83 = extract<39:32>(v2048)
   t84 = extract<31:24>(v2048)
   t85 = extract<23:16>(v2048)
   t86 = extract<15:8>(v2048)
   t87 = extract<63:56>(v2050)
   t88 = extract<55:48>(v2050)
   t89 = extract<47:40>(v2050)
   t90 = extract<39:32>(v2050)
   t91 = extract<31:24>(v2050)
   t92 = extract<23:16>(v2050)
   t93 = extract<15:8>(v2050)
   t94 = extract<63:56>(v2054)
   t95 = extract<55:48>(v2054)
   t96 = extract<47:40>(v2054)
   t97 = extract<39:32>(v2054)
   t98 = extract<31:24>(v2054)
   t99 = extract<23:16>(v2054)
  t100 = extract<15:8>(v2054)
  t101 = extract<63:56>(v2058)
  t102 = extract<55:48>(v2058)
  t103 = extract<47:40>(v2058)
  t104 = extract<39:32>(v2058)
  t105 = extract<31:24>(v2058)
  t106 = extract<23:16>(v2058)
  t107 = extract<15:8>(v2058)
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2051)
  t116 = extract<55:48>(v2051)
  t117 = extract<47:40>(v2051)
  t118 = extract<39:32>(v2051)
  t119 = extract<31:24>(v2051)
  t120 = extract<23:16>(v2051)
  t121 = extract<15:8>(v2051)
  t122 = extract<63:56>(v2053)
  t123 = extract<55:48>(v2053)
  t124 = extract<47:40>(v2053)
  t125 = extract<39:32>(v2053)
  t126 = extract<31:24>(v2053)
  t127 = extract<23:16>(v2053)
  t128 = extract<15:8>(v2053)
  t129 = extract<63:56>(v2055)
  t130 = extract<55:48>(v2055)
  t131 = extract<47:40>(v2055)
  t132 = extract<39:32>(v2055)
  t133 = extract<31:24>(v2055)
  t134 = extract<23:16>(v2055)
  t135 = extract<15:8>(v2055)
  t136 = extract<63:56>(v2057)
  t137 = extract<55:48>(v2057)
  t138 = extract<47:40>(v2057)
  t139 = extract<39:32>(v2057)
  t140 = extract<31:24>(v2057)
  t141 = extract<23:16>(v2057)
  t142 = extract<15:8>(v2057)
  t143 = extract<63:56>(v2403)
  t144 = extract<55:48>(v2403)
  t145 = extract<47:40>(v2403)
  t146 = extract<39:32>(v2403)
  t147 = extract<31:24>(v2403)
  t148 = extract<23:16>(v2403)
  t149 = extract<15:8>(v2403)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2049)
  t158 = extract<55:48>(v2049)
  t159 = extract<47:40>(v2049)
  t160 = extract<39:32>(v2049)
  t161 = extract<31:24>(v2049)
  t162 = extract<23:16>(v2049)
  t163 = extract<15:8>(v2049)
  t164 = extract<63:56>(v2805)
  t165 = extract<55:48>(v2805)
  t166 = extract<47:40>(v2805)
  t167 = extract<39:32>(v2805)
  t168 = extract<31:24>(v2805)
  t169 = extract<23:16>(v2805)
  t170 = extract<15:8>(v2805)
  t171 = extract<63:56>(v2961)
  t172 = extract<55:48>(v2961)
  t173 = extract<47:40>(v2961)
  t174 = extract<39:32>(v2961)
  t175 = extract<31:24>(v2961)
  t176 = extract<23:16>(v2961)
  t177 = extract<15:8>(v2961)
  t178 = extract<63:56>(v3014)
  t179 = extract<55:48>(v3014)
  t180 = extract<47:40>(v3014)
  t181 = extract<39:32>(v3014)
  t182 = extract<31:24>(v3014)
  t183 = extract<23:16>(v3014)
  t184 = extract<15:8>(v3014)
  t185 = extract<63:56>(v3027)
  t186 = extract<55:48>(v3027)
  t187 = extract<47:40>(v3027)
  t188 = extract<39:32>(v3027)
  t189 = extract<31:24>(v3027)
  t190 = extract<23:16>(v3027)
  t191 = extract<15:8>(v3027)
  t192 = extract<63:56>(v3066)
  t193 = extract<55:48>(v3066)
  t194 = extract<47:40>(v3066)
  t195 = extract<39:32>(v3066)
  t196 = extract<31:24>(v3066)
  t197 = extract<23:16>(v3066)
  t198 = extract<15:8>(v3066)
  t199 = extract<63:56>(v3079)
  t200 = extract<55:48>(v3079)
  t201 = extract<47:40>(v3079)
  t202 = extract<39:32>(v3079)
  t203 = extract<31:24>(v3079)
  t204 = extract<23:16>(v3079)
  t205 = extract<15:8>(v3079)
  t206 = extract<63:56>(v3092)
  t207 = extract<55:48>(v3092)
  t208 = extract<47:40>(v3092)
  t209 = extract<39:32>(v3092)
  t210 = extract<31:24>(v3092)
  t211 = extract<23:16>(v3092)
  t212 = extract<15:8>(v3092)
  t213 = extract<63:56>(v3105)
  t214 = extract<55:48>(v3105)
  t215 = extract<47:40>(v3105)
  t216 = extract<39:32>(v3105)
  t217 = extract<31:24>(v3105)
  t218 = extract<23:16>(v3105)
  t219 = extract<15:8>(v3105)
  t220 = extract<63:56>(v3144)
  t221 = extract<55:48>(v3144)
  t222 = extract<47:40>(v3144)
  t223 = extract<39:32>(v3144)
  t224 = extract<31:24>(v3144)
  t225 = extract<23:16>(v3144)
  t226 = extract<15:8>(v3144)
  t227 = (extract<31:0>(v3092) >> 0x1f)
  t228 = extract<63:56>(v3316)
  t229 = extract<55:48>(v3316)
  t230 = extract<47:40>(v3316)
  t231 = extract<39:32>(v3316)
  t232 = extract<31:24>(v3315)
  t233 = extract<23:16>(v3315)
  t234 = extract<15:8>(v3315)
  t235 = extract<63:56>(v6202)
  t236 = extract<55:48>(v6202)
  t237 = extract<47:40>(v6202)
  t238 = extract<39:32>(v6202)
  t239 = extract<31:24>(v6202)
  t240 = extract<23:16>(v6202)
  t241 = extract<15:8>(v6202)
  t242 = extract<63:56>(v6665)
  t243 = extract<55:48>(v6665)
  t244 = extract<47:40>(v6665)
  t245 = extract<39:32>(v6665)
  t246 = extract<31:24>(v6665)
  t247 = extract<23:16>(v6665)
  t248 = extract<15:8>(v6665)
  t249 = extract<63:56>(v6840)
  t250 = extract<55:48>(v6840)
  t251 = extract<47:40>(v6840)
  t252 = extract<39:32>(v6840)
  t253 = extract<31:24>(v6840)
  t254 = extract<23:16>(v6840)
  t255 = extract<15:8>(v6840)
  t256 = extract<63:56>(v7492)
  t257 = extract<55:48>(v7492)
  t258 = extract<47:40>(v7492)
  t259 = extract<39:32>(v7492)
  t260 = extract<31:24>(v7492)
  t261 = extract<23:16>(v7492)
  t262 = extract<15:8>(v7492)
  t263 = extract<63:56>(v7548)
  t264 = extract<55:48>(v7548)
  t265 = extract<47:40>(v7548)
  t266 = extract<39:32>(v7548)
  t267 = extract<31:24>(v7548)
  t268 = extract<23:16>(v7548)
  t269 = extract<15:8>(v7548)
  t270 = extract<63:56>(v8255)
  t271 = extract<55:48>(v8255)
  t272 = extract<47:40>(v8255)
  t273 = extract<39:32>(v8255)
  t274 = extract<31:24>(v8255)
  t275 = extract<23:16>(v8255)
  t276 = extract<15:8>(v8255)
  t277 = extract<63:56>(v8268)
  t278 = extract<55:48>(v8268)
  t279 = extract<47:40>(v8268)
  t280 = extract<39:32>(v8268)
  t281 = extract<31:24>(v8268)
  t282 = extract<23:16>(v8268)
  t283 = extract<15:8>(v8268)
  t284 = extract<63:56>(v7095)
  t285 = extract<55:48>(v7095)
  t286 = extract<47:40>(v7095)
  t287 = extract<39:32>(v7095)
  t288 = extract<31:24>(v7095)
  t289 = extract<23:16>(v7095)
  t290 = extract<15:8>(v7095)
  t291 = extract<63:56>(v8318)
  t292 = extract<55:48>(v8318)
  t293 = extract<47:40>(v8318)
  t294 = extract<39:32>(v8318)
  t295 = extract<31:24>(v8318)
  t296 = extract<23:16>(v8318)
  t297 = extract<15:8>(v8318)
  t298 = extract<63:56>(v8331)
  t299 = extract<55:48>(v8331)
  t300 = extract<47:40>(v8331)
  t301 = extract<39:32>(v8331)
  t302 = extract<31:24>(v8331)
  t303 = extract<23:16>(v8331)
  t304 = extract<15:8>(v8331)
  t305 = extract<63:56>(v7903)
  t306 = extract<55:48>(v7903)
  t307 = extract<47:40>(v7903)
  t308 = extract<39:32>(v7903)
  t309 = extract<31:24>(v7903)
  t310 = extract<23:16>(v7903)
  t311 = extract<15:8>(v7903)
  t312 = extract<63:56>(v8151)
  t313 = extract<55:48>(v8151)
  t314 = extract<47:40>(v8151)
  t315 = extract<39:32>(v8151)
  t316 = extract<31:24>(v8151)
  t317 = extract<23:16>(v8151)
  t318 = extract<15:8>(v8151)
  t319 = extract<63:56>(v8515)
  t320 = extract<55:48>(v8515)
  t321 = extract<47:40>(v8515)
  t322 = extract<39:32>(v8515)
  t323 = extract<31:24>(v8515)
  t324 = extract<23:16>(v8515)
  t325 = extract<15:8>(v8515)
  t326 = extract<63:56>(v8523)
  t327 = extract<55:48>(v8523)
  t328 = extract<47:40>(v8523)
  t329 = extract<39:32>(v8523)
  t330 = extract<31:24>(v8523)
  t331 = extract<23:16>(v8523)
  t332 = extract<15:8>(v8523)
  t333 = extract<63:56>(v8555)
  t334 = extract<55:48>(v8555)
  t335 = extract<47:40>(v8555)
  t336 = extract<39:32>(v8555)
  t337 = extract<31:24>(v8555)
  t338 = extract<23:16>(v8555)
  t339 = extract<15:8>(v8555)
  t340 = extract<63:56>(v8553)
  t341 = extract<55:48>(v8553)
  t342 = extract<47:40>(v8553)
  t343 = extract<39:32>(v8553)
  t344 = extract<31:24>(v8553)
  t345 = extract<23:16>(v8553)
  t346 = extract<15:8>(v8553)
  t347 = (v8756 - v8772)
  t348 = extract<7:0>(v8803)
  t349 = (0x2 * extract<7:0>(v8803))
  t350 = (0x3 * extract<7:0>(v8803))
  t351 = (0x4 * extract<7:0>(v8803))
  t352 = (0x5 * extract<7:0>(v8803))
  t353 = (0x6 * extract<7:0>(v8803))
  t354 = (0x7 * extract<7:0>(v8803))
  t355 = (0x8 * extract<7:0>(v8803))
  t356 = (0x9 * extract<7:0>(v8803))
  t357 = (0xa * extract<7:0>(v8803))
  t358 = (0xb * extract<7:0>(v8803))
  t359 = (0xc * extract<7:0>(v8803))
  t360 = (0xd * extract<7:0>(v8803))
  t361 = (0xe * extract<7:0>(v8803))
  t362 = (0xf * extract<7:0>(v8803))
  t363 = (0x10 * extract<7:0>(v8803))
  t364 = (0x11 * extract<7:0>(v8803))
  t365 = (0x12 * extract<7:0>(v8803))
  t366 = (0x13 * extract<7:0>(v8803))
  t367 = (0x14 * extract<7:0>(v8803))
  t368 = (0x15 * extract<7:0>(v8803))
  t369 = (0x16 * extract<7:0>(v8803))
  t370 = (0x17 * extract<7:0>(v8803))
  t371 = (0x18 * extract<7:0>(v8803))
  t372 = (0x19 * extract<7:0>(v8803))
  t373 = (0x1a * extract<7:0>(v8803))
  t374 = (0x1b * extract<7:0>(v8803))
  t375 = (0x1c * extract<7:0>(v8803))
  t376 = (0x1d * extract<7:0>(v8803))
  t377 = (0x1e * extract<7:0>(v8803))
  t378 = (0x1f * extract<7:0>(v8803))
  t379 = (0x20 * extract<7:0>(v8803))
  t380 = (0x21 * extract<7:0>(v8803))
  t381 = (0x22 * extract<7:0>(v8803))
  t382 = (0x23 * extract<7:0>(v8803))
  t383 = (0x24 * extract<7:0>(v8803))
  t384 = (0x25 * extract<7:0>(v8803))
  t385 = (0x26 * extract<7:0>(v8803))
  t386 = (0x27 * extract<7:0>(v8803))
  t387 = (0x28 * extract<7:0>(v8803))
  t388 = (0x29 * extract<7:0>(v8803))
  t389 = (0x2a * extract<7:0>(v8803))
  t390 = (0x2b * extract<7:0>(v8803))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14214bc4a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14234544f: mov rbp, rsp
    rbp = v2770;

    // 0x142345459: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142345464: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14234546d: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142345475: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1423454af: mov rdi, rsi
    rdi = v2818;

    // 0x1423454b2: mov r9, rsi
    r9 = v2818;

    // 0x1423454cc: mov r10, rdi
    r10 = v2888;

    // 0x1423454e0: mov rdi, rdx
    rdi = v2869;

    // 0x142345504: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142345534: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142345540: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14234554f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14234555e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14234556a: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142345579: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142345585: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142345594: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1423455c1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423455d0: mov rdx, r8
    rdx = v2871;

    // 0x1423455e9: mov rbx, r10
    rbx = v2913;

    // 0x142345601: mov r8, rdi
    r8 = v2929;

    // 0x142345612: mov r10, rdx
    r10 = v3157;

    // 0x14234562c: mov rcx, rdx
    rcx = v3269;

    // 0x14234564f: shr esi, 0x1f
    rsi = t1;

    // 0x142345656: imul rdi, rsi
    rdi = t2;

    // 0x14234565a: add rcx, rdi
    rcx = t3;

    // 0x14234567f: mov r8, rsi
    r8 = v3350;

    // 0x142345689: mov rcx, r8
    rcx = v3380;

    // 0x142345690: mov rax, r8
    rax = v3380;

    // 0x1423456bc: mov rdi, rsi
    rdi = v3350;

    // 0x1423456c6: mov rcx, rdi
    rcx = v3452;

    // 0x1423456cd: mov rbx, rdi
    rbx = v3452;

    // 0x1423456f8: mov rbx, rsi
    rbx = v3350;

    // 0x142345702: mov rcx, rbx
    rcx = v3519;

    // 0x142345709: mov rdx, rbx
    rdx = v3519;

    // 0x142345727: mov rbx, rsi
    rbx = v3350;

    // 0x142345731: mov rcx, rbx
    rcx = v3577;

    // 0x142345738: mov r14, rbx
    r14 = v3577;

    // 0x14234574f: mov r13, rcx
    r13 = v3608;

    // 0x142345771: mov r8, rsi
    r8 = v3350;

    // 0x1423457cb: mov rdx, r13
    rdx = v3615;

    // 0x142345806: mov r15, r8
    r15 = v3660;

    // 0x142345810: mov rcx, r15
    rcx = v3909;

    // 0x142345817: mov rdx, r15
    rdx = v3909;

    // 0x142345832: mov r12, r8
    r12 = v3660;

    // 0x14234583c: mov rcx, r12
    rcx = v3960;

    // 0x142345843: mov r15, r12
    r15 = v3960;

    // 0x142345861: mov rax, r8
    rax = v3660;

    // 0x14234586b: mov rcx, rax
    rcx = v4018;

    // 0x142345872: mov r12, rax
    r12 = v4018;

    // 0x1423458ad: mov rdi, r8
    rdi = v3660;

    // 0x1423458b7: mov rcx, rdi
    rcx = v4101;

    // 0x1423458be: mov r12, rdi
    r12 = v4101;

    // 0x1423458e9: mov rdi, rdx
    rdi = v4166;

    // 0x14234598e: or rax, rdi
    rax = v4173;

    // 0x1423459a6: sub rcx, rax
    rcx = v4500;

    // 0x1423459ba: add r10, rax
    r10 = v4526;

    // 0x1423459ca: mov r15, qword ptr [rbp - 0x28]
    r15 = v3316;

    // 0x1423459ce: imul rdx, r15
    rdx = t4;

    // 0x1423459d2: add rax, rdx
    rax = t5;

    // 0x1423459d5: mov r13, qword ptr [rbp - 0x78]
    r13 = v2929;

    // 0x1423459fc: mov r14, qword ptr [rbp - 0x10]
    r14 = v2818;

    // 0x142345a28: mov rsi, rbx
    rsi = v4626;

    // 0x142345a2b: xor rsi, rdx
    rsi = v4628;

    // 0x142345a32: mov rcx, rsi
    rcx = v4639;

    // 0x142345a39: mov r9, rsi
    r9 = v4639;

    // 0x142345a50: mov rdi, rbx
    rdi = v4626;

    // 0x142345a53: xor rdi, rsi
    rdi = v4675;

    // 0x142345a5a: mov rcx, rdi
    rcx = v4686;

    // 0x142345a61: mov r8, rdi
    r8 = v4686;

    // 0x142345a83: mov rsi, rbx
    rsi = v4626;

    // 0x142345a86: xor rsi, rdx
    rsi = v4737;

    // 0x142345a8d: mov rcx, rsi
    rcx = v4748;

    // 0x142345a94: mov rdi, rsi
    rdi = v4748;

    // 0x142345aab: mov r9, rcx
    r9 = v4779;

    // 0x142345ad5: or rcx, r9
    rcx = v4786;

    // 0x142345ae5: mov rdi, rbx
    rdi = v4626;

    // 0x142345aef: xor rdi, rsi
    rdi = v4853;

    // 0x142345af6: mov rcx, rdi
    rcx = v4875;

    // 0x142345afd: mov r9, rdi
    r9 = v4875;

    // 0x142345b2f: mov rdx, rcx
    rdx = v4946;

    // 0x142345b57: imul rax, rdx
    rax = v4618;

    // 0x142345b5b: mov r14, r12
    r14 = v4598;

    // 0x142345b61: imul rsi, r15
    rsi = t6;

    // 0x142345b65: mov r12, r15
    r12 = v4552;

    // 0x142345b68: sub rsi, rax
    rsi = t7;

    // 0x142345bad: add rdi, rdx
    rdi = v5078;

    // 0x142345bba: mov r10, qword ptr [rbp - 0x38]
    r10 = v3001;

    // 0x142345bbe: mov rdx, r10
    rdx = v5100;

    // 0x142345bc8: mov rcx, rdx
    rcx = v5111;

    // 0x142345bcf: mov r9, rdx
    r9 = v5111;

    // 0x142345bf2: mov rdx, r10
    rdx = v5100;

    // 0x142345bf5: mov r11, r10
    r11 = v5100;

    // 0x142345bff: mov rcx, rdx
    rcx = v5179;

    // 0x142345c06: mov rsi, rdx
    rsi = v5179;

    // 0x142345c2b: mov rcx, r10
    rcx = v5235;

    // 0x142345c32: mov rdx, r10
    rdx = v5235;

    // 0x142345c5d: mov r9, r11
    r9 = v5170;

    // 0x142345c60: mov r14, r11
    r14 = v5170;

    // 0x142345c6a: mov rcx, r9
    rcx = v5305;

    // 0x142345c71: mov r10, r9
    r10 = v5305;

    // 0x142345c88: mov r11, rcx
    r11 = v5336;

    // 0x142345cc2: mov r9, r14
    r9 = v5296;

    // 0x142345ccc: mov rcx, r9
    rcx = v5421;

    // 0x142345cd3: mov r10, r9
    r10 = v5421;

    // 0x142345d05: mov r9, rcx
    r9 = v5492;

    // 0x142345d12: xor rbx, rdx
    rbx = v5501;

    // 0x142345d19: mov rcx, rbx
    rcx = v5510;

    // 0x142345d20: mov rdi, rbx
    rdi = v5510;

    // 0x142345d38: mov r15, r9
    r15 = v5499;

    // 0x142345d3f: sub rdi, rax
    rdi = v5550;

    // 0x142345d4f: mov rbx, qword ptr [rbp - 8]
    rbx = v4946;

    // 0x142345d53: imul rsi, rbx
    rsi = v5584;

    // 0x142345d57: add rsi, rax
    rsi = v5594;

    // 0x142345d64: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4574;

    // 0x142345d6b: mov rdi, r14
    rdi = v5608;

    // 0x142345d75: mov rcx, rdi
    rcx = v5619;

    // 0x142345d7c: mov rdx, rdi
    rdx = v5619;

    // 0x142345d90: mov r10, r14
    r10 = v5608;

    // 0x142345d9a: mov rcx, r10
    rcx = v5659;

    // 0x142345da1: mov r8, r10
    r8 = v5659;

    // 0x142345db9: mov rax, rsi
    rax = v5598;

    // 0x142345de2: mov rdi, r14
    rdi = v5608;

    // 0x142345dec: mov rcx, rdi
    rcx = v5767;

    // 0x142345df3: mov r10, rdi
    r10 = v5767;

    // 0x142345e14: mov r11, rcx
    r11 = v5816;

    // 0x142345e28: mov rdi, r14
    rdi = v5608;

    // 0x142345e32: mov rcx, rdi
    rcx = v5847;

    // 0x142345e39: mov r10, rdi
    r10 = v5847;

    // 0x142345e6e: mov rdx, r13
    rdx = v4566;

    // 0x142345e71: mov r9, qword ptr [rbp - 0x18]
    r9 = v4166;

    // 0x142345e7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4467;

    // 0x142345e8c: or rdi, r9
    rdi = v5941;

    // 0x142345e92: mov r9, r13
    r9 = v4566;

    // 0x142345e95: mov rcx, rdi
    rcx = v5981;

    // 0x142345e9c: or rcx, r8
    rcx = v5988;

    // 0x142345eb1: sub rax, rcx
    rax = v5712;

    // 0x142345ec8: add rsi, rcx
    rsi = v6061;

    // 0x142345ed8: mov rax, r12
    rax = v5022;

    // 0x142345edb: and al, r9b
    rax = t8;

    // 0x142345ee9: add rcx, rdx
    rcx = v6079;

    // 0x142345f01: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2805;

    // 0x142345f05: imul rcx, rsi
    rcx = t9;

    // 0x142345f09: mov r11, r15
    r11 = v5561;

    // 0x142345f22: add r9, rcx
    r9 = v6138;

    // 0x142345f25: imul rsi, rdx
    rsi = t10;

    // 0x142345f2d: add rsi, r11
    rsi = v6164;

    // 0x142345f30: mov rax, qword ptr [rbp - 0xf0]
    rax = v3092;

    // 0x142345f37: add rax, rsi
    rax = t11;

    // 0x142345f3a: imul rax, rbx
    rax = v6182;

    // 0x142345f3e: add r9, rax
    r9 = t12;

    // 0x142345f41: sub rsi, rax
    rsi = t13;

    // 0x142345f48: sub r11, rax
    r11 = t14;

    // 0x142345f55: add r15, rsi
    r15 = t15;

    // 0x142345f5c: add r9, r15
    r9 = v6194;

    // 0x142345f5f: sub r11, r15
    r11 = v6221;

    // 0x142345f66: add r9, r11
    r9 = v6243;

    // 0x142345f94: mov r12, r14
    r12 = v5608;

    // 0x142345f9b: mov r10, r14
    r10 = v5608;

    // 0x142345fde: mov r12, r14
    r12 = v5608;

    // 0x142345fe5: mov r13, r14
    r13 = v5608;

    // 0x142346040: add rdi, qword ptr [rbp - 0x20]
    rdi = t16;

    // 0x142346044: sub rdi, r15
    rdi = v6612;

    // 0x142346050: add rdi, rax
    rdi = t17;

    // 0x142346053: sub rdi, r11
    rdi = v6643;

    // 0x142346056: mov r13, qword ptr [rbp - 0x28]
    r13 = v6096;

    // 0x14234605e: add rdi, r9
    rdi = v6263;

    // 0x142346073: mov r8, qword ptr [rbp - 0x58]
    r8 = v2961;

    // 0x142346077: imul rsi, r8
    rsi = t18;

    // 0x14234607b: mov r10, qword ptr [rbp - 0x30]
    r10 = v5499;

    // 0x14234607f: mov rcx, r10
    rcx = v6694;

    // 0x142346090: mov rax, rcx
    rax = v6698;

    // 0x142346097: add rax, rsi
    rax = v6690;

    // 0x1423460a2: mov rsi, r8
    rsi = v6688;

    // 0x1423460a5: imul rdx, r8
    rdx = t19;

    // 0x1423460a9: imul rsi, rdi
    rsi = t20;

    // 0x1423460ad: mov r8, qword ptr [rbp - 0x38]
    r8 = v3001;

    // 0x1423460b1: add rdx, r8
    rdx = t21;

    // 0x1423460b4: add rdx, rcx
    rdx = v6736;

    // 0x1423460b7: mov r9, qword ptr [rbp - 8]
    r9 = v4946;

    // 0x1423460bb: imul rdx, r9
    rdx = v6744;

    // 0x1423460bf: add rax, rdx
    rax = t22;

    // 0x1423460c2: sub rcx, rdx
    rcx = t23;

    // 0x1423460c5: add rsi, rcx
    rsi = t24;

    // 0x1423460c8: mov r15, qword ptr [rbp - 0x98]
    r15 = v5988;

    // 0x1423460cf: mov rdx, r15
    rdx = v6782;

    // 0x1423460d6: add rax, rdx
    rax = v6758;

    // 0x1423460d9: sub rcx, rdx
    rcx = v6766;

    // 0x1423460dc: sub rsi, rdx
    rsi = v6774;

    // 0x1423460df: mov r11, qword ptr [rbp - 0x70]
    r11 = v5981;

    // 0x1423460e7: add rax, rcx
    rax = v6790;

    // 0x1423460ea: sub rsi, rcx
    rsi = v6806;

    // 0x1423460f1: add rsi, rax
    rsi = v6820;

    // 0x1423460fd: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5896;

    // 0x14234610e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5743;

    // 0x142346114: mov r12, qword ptr [rbp - 0x140]
    r12 = v2839;

    // 0x14234611b: mov rax, r12
    rax = v6894;

    // 0x14234611e: or rax, r13
    rax = v6896;

    // 0x142346121: or rax, r11
    rax = v6898;

    // 0x142346124: or rax, rbx
    rax = v6905;

    // 0x142346127: imul rax, r8
    rax = v6859;

    // 0x14234613c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3027;

    // 0x142346143: mov rdx, rsi
    rdx = v6944;

    // 0x142346146: imul rdx, rcx
    rdx = t25;

    // 0x14234614a: or r9, r10
    r9 = v6752;

    // 0x14234614d: mov rax, r9
    rax = v6952;

    // 0x142346150: imul rax, rsi
    rax = v6944;

    // 0x142346154: mov rdi, rsi
    rdi = v6944;

    // 0x14234615b: imul r10, rax
    r10 = t26;

    // 0x142346169: imul rax, rsi
    rax = t27;

    // 0x14234616d: add rax, rdx
    rax = t28;

    // 0x14234617a: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3660;

    // 0x14234618d: imul rcx, rdi
    rcx = t29;

    // 0x142346191: add rcx, r10
    rcx = t30;

    // 0x142346194: add rdx, rcx
    rdx = t31;

    // 0x142346197: add r8, rcx
    r8 = t32;

    // 0x14234619a: mov rcx, r8
    rcx = v7021;

    // 0x14234619d: imul rdi, rsi
    rdi = t33;

    // 0x1423461a5: add rax, rdx
    rax = v6979;

    // 0x1423461a8: sub rcx, rdx
    rcx = v7029;

    // 0x1423461ab: sub r10, rdx
    r10 = v6969;

    // 0x1423461ae: add r10, rdi
    r10 = t34;

    // 0x1423461b5: add rax, rcx
    rax = v7039;

    // 0x1423461b8: sub r10, rcx
    r10 = v7063;

    // 0x1423461bf: add r10, rax
    r10 = v7075;

    // 0x1423461cc: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3053;

    // 0x1423461d0: mov rcx, rdi
    rcx = v7105;

    // 0x1423461d7: mov rsi, r9
    rsi = v6952;

    // 0x1423461f0: add rax, rcx
    rax = v7109;

    // 0x1423461f7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4361;

    // 0x142346202: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4292;

    // 0x142346219: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4403;

    // 0x142346224: or r8, rcx
    r8 = v7159;

    // 0x142346241: mov rdx, rdi
    rdx = v7135;

    // 0x142346244: add rdx, rcx
    rdx = v7184;

    // 0x142346247: add r11, rdx
    r11 = v7190;

    // 0x14234624e: add r8, rdx
    r8 = v7194;

    // 0x142346251: sub r8, r11
    r8 = v7220;

    // 0x14234625c: sub rcx, r11
    rcx = v7184;

    // 0x14234625f: sub rcx, r8
    rcx = v7240;

    // 0x142346267: add rax, r11
    rax = v7216;

    // 0x142346274: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2820;

    // 0x14234627b: add rdx, r14
    rdx = v7272;

    // 0x14234627e: sub rdx, r11
    rdx = v7279;

    // 0x142346281: add rax, r8
    rax = v7236;

    // 0x142346284: sub rdx, r8
    rdx = v7287;

    // 0x142346287: add rax, rcx
    rax = v7256;

    // 0x14234628a: sub rdx, rcx
    rdx = v7303;

    // 0x14234629e: add rdx, rax
    rdx = v7311;

    // 0x1423462a5: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3066;

    // 0x1423462ac: sub rdx, r14
    rdx = t35;

    // 0x1423462b9: add rax, rdx
    rax = t36;

    // 0x1423462bc: mov rsi, r12
    rsi = v6894;

    // 0x1423462bf: or rbx, r12
    rbx = v6894;

    // 0x1423462e5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4467;

    // 0x1423462fb: or r8, r13
    r8 = v7466;

    // 0x1423462fe: imul r8, rax
    r8 = v7372;

    // 0x142346305: add r14, r8
    r14 = t37;

    // 0x142346312: or r9, r13
    r9 = v7518;

    // 0x14234631f: imul rax, r9
    rax = v7532;

    // 0x142346330: imul rcx, qword ptr [rbp - 0x48]
    rcx = v3079;

    // 0x14234633b: mov r9, rdi
    r9 = v7270;

    // 0x142346342: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3105;

    // 0x142346349: mov r11, rdi
    r11 = v7582;

    // 0x14234634c: and r11, 0xffffffffffffff00
    r11 = t38;

    // 0x142346356: or rcx, r11
    rcx = t39;

    // 0x142346363: imul rsi, rcx
    rsi = t40;

    // 0x142346371: imul rdx, rcx
    rdx = t41;

    // 0x14234637f: mov rax, qword ptr [rbp - 0xc0]
    rax = v4626;

    // 0x142346386: mov r12, rax
    r12 = v7616;

    // 0x142346389: xor r12, r14
    r12 = v7614;

    // 0x142346390: mov rcx, r12
    rcx = v7627;

    // 0x142346397: mov r8, r12
    r8 = v7627;

    // 0x1423463ae: xor rax, r8
    rax = v7663;

    // 0x1423463b5: mov rcx, rax
    rcx = v7672;

    // 0x1423463bc: mov r13, rax
    r13 = v7672;

    // 0x1423463e0: add rcx, r11
    rcx = t42;

    // 0x1423463e3: add rdi, rdx
    rdi = t43;

    // 0x1423463e6: mov rax, qword ptr [rbp - 0x30]
    rax = v5499;

    // 0x1423463ee: mov r12, rdi
    r12 = v7748;

    // 0x1423463f1: sub rdx, rax
    rdx = v7610;

    // 0x1423463f4: add rcx, rdx
    rcx = t44;

    // 0x1423463f7: mov r13, qword ptr [rbp - 8]
    r13 = v4946;

    // 0x1423463fb: imul rcx, r13
    rcx = v7772;

    // 0x1423463ff: add rax, rcx
    rax = v7782;

    // 0x142346402: add rsi, rax
    rsi = t45;

    // 0x142346405: sub r12, rax
    r12 = t46;

    // 0x142346415: add r8, rdx
    r8 = t47;

    // 0x142346418: sub r8, rcx
    r8 = t48;

    // 0x14234641b: mov rcx, r15
    rcx = v6782;

    // 0x142346422: sub r8, rcx
    r8 = v7827;

    // 0x14234642f: add rdx, r8
    rdx = t49;

    // 0x142346432: add rsi, rcx
    rsi = v7794;

    // 0x142346435: sub r12, rcx
    r12 = v7802;

    // 0x142346438: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5981;

    // 0x142346440: add rsi, rdx
    rsi = v7859;

    // 0x142346443: sub r12, rdx
    r12 = v7867;

    // 0x142346446: mov r9, qword ptr [rbp - 0x28]
    r9 = v6096;

    // 0x14234644e: add r12, rsi
    r12 = v7881;

    // 0x142346451: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2942;

    // 0x142346458: mov r11, qword ptr [rbp - 0x160]
    r11 = v3131;

    // 0x14234645f: sub rdx, r11
    rdx = v7911;

    // 0x142346462: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2976;

    // 0x142346469: mov r8, qword ptr [rbp - 0x168]
    r8 = v3118;

    // 0x142346470: sbb rcx, r8
    rcx = v7923;

    // 0x142346476: mov r14, qword ptr [rbp - 0x78]
    r14 = v2929;

    // 0x142346483: mov rax, qword ptr [rbp - 0x50]
    rax = v4467;

    // 0x14234648a: or rsi, r9
    rsi = v7897;

    // 0x14234648d: or rax, rsi
    rax = v7964;

    // 0x142346490: or rax, r15
    rax = v6782;

    // 0x14234649a: add rdx, rcx
    rdx = v7985;

    // 0x14234649d: add rax, r11
    rax = v7913;

    // 0x1423464b1: mov r14, qword ptr [rbp - 0x88]
    r14 = v3040;

    // 0x1423464b8: mov r8, r14
    r8 = v8027;

    // 0x1423464bb: mov r11, qword ptr [rbp - 0x180]
    r11 = v3144;

    // 0x1423464c2: sub r8, r11
    r8 = t50;

    // 0x1423464c5: add r8, rcx
    r8 = t51;

    // 0x1423464d2: add rcx, r8
    rcx = t52;

    // 0x1423464d5: imul rcx, r13
    rcx = v8051;

    // 0x1423464d9: add r11, rcx
    r11 = t53;

    // 0x1423464e6: sub r8, r11
    r8 = t54;

    // 0x1423464ed: mov r15, qword ptr [rbp - 0x188]
    r15 = v3014;

    // 0x1423464f4: sub r15, r11
    r15 = t55;

    // 0x1423464f7: add r11, r8
    r11 = v8063;

    // 0x1423464fa: add rcx, r8
    rcx = v8059;

    // 0x1423464fd: sub r15, r8
    r15 = v8087;

    // 0x142346500: neg rcx
    rcx = t56;

    // 0x142346507: add r11, rcx
    r11 = v8095;

    // 0x14234650a: sub r15, rcx
    r15 = v8111;

    // 0x142346511: add r15, r11
    r15 = v8131;

    // 0x142346514: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7382;

    // 0x142346518: or rdi, rbx
    rdi = v8159;

    // 0x142346525: imul rcx, rdi
    rcx = v8168;

    // 0x14234653d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5470;

    // 0x142346559: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4924;

    // 0x142346560: or rsi, qword ptr [rbp - 0x120]
    rsi = v4779;

    // 0x142346569: or rsi, qword ptr [rbp - 0x128]
    rsi = v4819;

    // 0x142346570: mov r13, qword ptr [rbp - 0x158]
    r13 = v2673;

    // 0x142346577: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6113;

    // 0x142346582: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6665;

    // 0x14234658a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6840;

    // 0x142346592: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6923;

    // 0x1423465a1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7341;

    // 0x1423465ac: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7492;

    // 0x1423465b7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7548;

    // 0x1423465e5: mov r12, r13
    r12 = v8240;

    // 0x1423465ee: or rcx, qword ptr [rbp - 0xd8]
    rcx = v6010;

    // 0x14234661b: add rcx, rdx
    rcx = v8429;

    // 0x142346622: add rax, r14
    rax = v8027;

    // 0x142346625: add rax, rcx
    rax = v8443;

    // 0x14234663f: pop rbp
    rbp = v2057;

    // 0x140498c7e: mov rsp, r12
    rsp = v8399;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8255;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8268;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8281;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7095;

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
    rax = v8305;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8318;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8331;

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
    rdi = v7903;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8151;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140066cf5: mov rdi, r8
    rdi = v8509;

    // 0x140066cf8: mov rsi, rdx
    rsi = v8559;

    // 0x140066cfb: mov rax, rcx
    rax = v8503;

    // 0x140066d08: mov r14, rcx
    r14 = v8503;

    // 0x140066d0b: imul r14, rdx
    r14 = t57;

    // 0x140066d0f: mov r8, r14
    r8 = v8647;

    // 0x140066d12: shr r8, 0x20
    r8 = t58;

    // 0x140066d16: mov rcx, r14
    rcx = v8647;

    // 0x140066d19: shr rcx, 0x3c
    rcx = t59;

    // 0x140066d1d: shr r8, cl
    r8 = t60;

    // 0x140066d23: sete cl
    rcx = t61;

    // 0x140066d29: sete r9b
    r9 = t62;

    // 0x140066d2d: or r9b, cl
    r9 = t63;

    // 0x140066d36: xor r14, r8
    r14 = t64;

    // 0x140066d39: imul r14, rdx
    r14 = t65;

    // 0x140066d3d: xor r14, rax
    r14 = t66;

    // 0x140066d40: lea rcx, [rsi - 2]
    rcx = t67;

    // 0x140066d49: lea rcx, [rcx + 2]
    rcx = t68;

    // 0x140066d4f: sub rcx, rsi
    rcx = t69;

    // 0x140066d5c: imul rdx, r14
    rdx = t70;

    // 0x140066d6a: xor rbx, rdx
    rbx = t71;

    // 0x140066d6d: add rbx, rcx
    rbx = t72;

    // 0x140066d7a: imul rcx, r14
    rcx = t73;

    // 0x140066d88: xor rdx, rcx
    rdx = t74;

    // 0x140066d9e: imul rcx, r14
    rcx = t75;

    // 0x140066dac: xor rax, rdx
    rax = t76;

    // 0x140066daf: xor rax, rcx
    rax = t77;

    // 0x140066dbc: imul rcx, r14
    rcx = t78;

    // 0x140066dc7: sub r8, rcx
    r8 = t79;

    // 0x140066dca: mov rcx, rax
    rcx = v8803;

    // 0x140066dcd: mov rdx, rbx
    rdx = v8756;

    // 0x140066dd0: call r8
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t80;
    *(uint8_t*)0x7fff001fee4e = t81;
    *(uint8_t*)0x7fff001fee4d = t82;
    *(uint8_t*)0x7fff001fee4c = t83;
    *(uint8_t*)0x7fff001fee4b = t84;
    *(uint8_t*)0x7fff001fee4a = t85;
    *(uint8_t*)0x7fff001fee49 = t86;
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
    *(uint8_t*)0x7fff001fee77 = t87;
    *(uint8_t*)0x7fff001fee76 = t88;
    *(uint8_t*)0x7fff001fee75 = t89;
    *(uint8_t*)0x7fff001fee74 = t90;
    *(uint8_t*)0x7fff001fee73 = t91;
    *(uint8_t*)0x7fff001fee72 = t92;
    *(uint8_t*)0x7fff001fee71 = t93;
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
    *(uint8_t*)0x7fff001fee97 = t94;
    *(uint8_t*)0x7fff001fee96 = t95;
    *(uint8_t*)0x7fff001fee95 = t96;
    *(uint8_t*)0x7fff001fee94 = t97;
    *(uint8_t*)0x7fff001fee93 = t98;
    *(uint8_t*)0x7fff001fee92 = t99;
    *(uint8_t*)0x7fff001fee91 = t100;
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
    *(uint8_t*)0x7fff001feecf = t101;
    *(uint8_t*)0x7fff001feece = t102;
    *(uint8_t*)0x7fff001feecd = t103;
    *(uint8_t*)0x7fff001feecc = t104;
    *(uint8_t*)0x7fff001feecb = t105;
    *(uint8_t*)0x7fff001feeca = t106;
    *(uint8_t*)0x7fff001feec9 = t107;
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
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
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
    *(uint8_t*)0x7fff001fef2f = t115;
    *(uint8_t*)0x7fff001fef2e = t116;
    *(uint8_t*)0x7fff001fef2d = t117;
    *(uint8_t*)0x7fff001fef2c = t118;
    *(uint8_t*)0x7fff001fef2b = t119;
    *(uint8_t*)0x7fff001fef2a = t120;
    *(uint8_t*)0x7fff001fef29 = t121;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t122;
    *(uint8_t*)0x7fff001fef3e = t123;
    *(uint8_t*)0x7fff001fef3d = t124;
    *(uint8_t*)0x7fff001fef3c = t125;
    *(uint8_t*)0x7fff001fef3b = t126;
    *(uint8_t*)0x7fff001fef3a = t127;
    *(uint8_t*)0x7fff001fef39 = t128;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t129;
    *(uint8_t*)0x7fff001fef46 = t130;
    *(uint8_t*)0x7fff001fef45 = t131;
    *(uint8_t*)0x7fff001fef44 = t132;
    *(uint8_t*)0x7fff001fef43 = t133;
    *(uint8_t*)0x7fff001fef42 = t134;
    *(uint8_t*)0x7fff001fef41 = t135;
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
    *(uint8_t*)0x7fff001fef67 = t136;
    *(uint8_t*)0x7fff001fef66 = t137;
    *(uint8_t*)0x7fff001fef65 = t138;
    *(uint8_t*)0x7fff001fef64 = t139;
    *(uint8_t*)0x7fff001fef63 = t140;
    *(uint8_t*)0x7fff001fef62 = t141;
    *(uint8_t*)0x7fff001fef61 = t142;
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
    *(uint8_t*)0x7fff001fef97 = t143;
    *(uint8_t*)0x7fff001fef96 = t144;
    *(uint8_t*)0x7fff001fef95 = t145;
    *(uint8_t*)0x7fff001fef94 = t146;
    *(uint8_t*)0x7fff001fef93 = t147;
    *(uint8_t*)0x7fff001fef92 = t148;
    *(uint8_t*)0x7fff001fef91 = t149;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t150;
    *(uint8_t*)0x7fff001fef9e = t151;
    *(uint8_t*)0x7fff001fef9d = t152;
    *(uint8_t*)0x7fff001fef9c = t153;
    *(uint8_t*)0x7fff001fef9b = t154;
    *(uint8_t*)0x7fff001fef9a = t155;
    *(uint8_t*)0x7fff001fef99 = t156;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t157;
    *(uint8_t*)0x7fff001fefb6 = t158;
    *(uint8_t*)0x7fff001fefb5 = t159;
    *(uint8_t*)0x7fff001fefb4 = t160;
    *(uint8_t*)0x7fff001fefb3 = t161;
    *(uint8_t*)0x7fff001fefb2 = t162;
    *(uint8_t*)0x7fff001fefb1 = t163;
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

    // 0x14043deec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14214bc5b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14214bc6c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14234544e: push rbp
    *(uint8_t*)0x7fff001fee37 = t136;
    *(uint8_t*)0x7fff001fee36 = t137;
    *(uint8_t*)0x7fff001fee35 = t138;
    *(uint8_t*)0x7fff001fee34 = t139;
    *(uint8_t*)0x7fff001fee33 = t140;
    *(uint8_t*)0x7fff001fee32 = t141;
    *(uint8_t*)0x7fff001fee31 = t142;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14234545d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xf6;
    *(uint8_t*)0x7fff001feda6 = 0x8a;
    *(uint8_t*)0x7fff001feda5 = 0x68;
    *(uint8_t*)0x7fff001feda4 = 0xf9;
    *(uint8_t*)0x7fff001feda3 = 0x91;
    *(uint8_t*)0x7fff001feda2 = 0xf8;
    *(uint8_t*)0x7fff001feda1 = 0x78;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x142345469: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t164;
    *(uint8_t*)0x7fff001fee16 = t165;
    *(uint8_t*)0x7fff001fee15 = t166;
    *(uint8_t*)0x7fff001fee14 = t167;
    *(uint8_t*)0x7fff001fee13 = t168;
    *(uint8_t*)0x7fff001fee12 = t169;
    *(uint8_t*)0x7fff001fee11 = t170;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x142345489: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa0ffb9ff60c42c0b;

    // 0x14234548f: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2839;

    // 0x1423454a2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa0ffb9ff60c42c0c;

    // 0x1423454b5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1423454fd: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x5e;
    *(uint8_t*)0x7fff001fecc6 = 0xcd;
    *(uint8_t*)0x7fff001fecc5 = 0x61;
    *(uint8_t*)0x7fff001fecc4 = 0x33;
    *(uint8_t*)0x7fff001fecc3 = 0xb9;
    *(uint8_t*)0x7fff001fecc2 = 0xc4;
    *(uint8_t*)0x7fff001fecc1 = 0xa8;
    *(uint64_t*)0x7fff001fecc0 = v2942;

    // 0x142345509: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t171;
    *(uint8_t*)0x7fff001fedde = t172;
    *(uint8_t*)0x7fff001feddd = t173;
    *(uint8_t*)0x7fff001feddc = t174;
    *(uint8_t*)0x7fff001feddb = t175;
    *(uint8_t*)0x7fff001fedda = t176;
    *(uint8_t*)0x7fff001fedd9 = t177;
    *(uint64_t*)0x7fff001fedd8 = v2961;

    // 0x142345516: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2976;

    // 0x142345530: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3001;

    // 0x142345539: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t178;
    *(uint8_t*)0x7fff001fecae = t179;
    *(uint8_t*)0x7fff001fecad = t180;
    *(uint8_t*)0x7fff001fecac = t181;
    *(uint8_t*)0x7fff001fecab = t182;
    *(uint8_t*)0x7fff001fecaa = t183;
    *(uint8_t*)0x7fff001feca9 = t184;
    *(uint64_t*)0x7fff001feca8 = v3014;

    // 0x142345548: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t185;
    *(uint8_t*)0x7fff001fecfe = t186;
    *(uint8_t*)0x7fff001fecfd = t187;
    *(uint8_t*)0x7fff001fecfc = t188;
    *(uint8_t*)0x7fff001fecfb = t189;
    *(uint8_t*)0x7fff001fecfa = t190;
    *(uint8_t*)0x7fff001fecf9 = t191;
    *(uint64_t*)0x7fff001fecf8 = v3027;

    // 0x142345557: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3040;

    // 0x142345566: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3053;

    // 0x142345572: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t192;
    *(uint8_t*)0x7fff001fecee = t193;
    *(uint8_t*)0x7fff001feced = t194;
    *(uint8_t*)0x7fff001fecec = t195;
    *(uint8_t*)0x7fff001feceb = t196;
    *(uint8_t*)0x7fff001fecea = t197;
    *(uint8_t*)0x7fff001fece9 = t198;
    *(uint64_t*)0x7fff001fece8 = v3066;

    // 0x142345581: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t199;
    *(uint8_t*)0x7fff001fedee = t200;
    *(uint8_t*)0x7fff001feded = t201;
    *(uint8_t*)0x7fff001fedec = t202;
    *(uint8_t*)0x7fff001fedeb = t203;
    *(uint8_t*)0x7fff001fedea = t204;
    *(uint8_t*)0x7fff001fede9 = t205;
    *(uint64_t*)0x7fff001fede8 = v3079;

    // 0x14234558d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t206;
    *(uint8_t*)0x7fff001fed46 = t207;
    *(uint8_t*)0x7fff001fed45 = t208;
    *(uint8_t*)0x7fff001fed44 = t209;
    *(uint8_t*)0x7fff001fed43 = t210;
    *(uint8_t*)0x7fff001fed42 = t211;
    *(uint8_t*)0x7fff001fed41 = t212;
    *(uint64_t*)0x7fff001fed40 = v3092;

    // 0x14234559c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t213;
    *(uint8_t*)0x7fff001fece6 = t214;
    *(uint8_t*)0x7fff001fece5 = t215;
    *(uint8_t*)0x7fff001fece4 = t216;
    *(uint8_t*)0x7fff001fece3 = t217;
    *(uint8_t*)0x7fff001fece2 = t218;
    *(uint8_t*)0x7fff001fece1 = t219;
    *(uint64_t*)0x7fff001fece0 = v3105;

    // 0x1423455ab: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3118;

    // 0x1423455ba: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3131;

    // 0x1423455c9: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t220;
    *(uint8_t*)0x7fff001fecb6 = t221;
    *(uint8_t*)0x7fff001fecb5 = t222;
    *(uint8_t*)0x7fff001fecb4 = t223;
    *(uint8_t*)0x7fff001fecb3 = t224;
    *(uint8_t*)0x7fff001fecb2 = t225;
    *(uint8_t*)0x7fff001fecb1 = t226;
    *(uint64_t*)0x7fff001fecb0 = v3144;

    // 0x1423455d3: movdqu xmmword ptr [rax + r8], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x5e;
    *(uint8_t*)0x7fff001fec96 = 0xcd;
    *(uint8_t*)0x7fff001fec95 = 0x61;
    *(uint8_t*)0x7fff001fec94 = 0x33;
    *(uint8_t*)0x7fff001fec93 = 0xb9;
    *(uint8_t*)0x7fff001fec92 = 0xc4;
    *(uint8_t*)0x7fff001fec91 = 0xa8;
    *(uint128_t*)0x7fff001fec90 = 0x5ecd6133b9c4a8d4;

    // 0x1423455ec: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2913;

    // 0x142345604: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2929;

    // 0x14234564f: shr esi, 0x1f
    *(bytes<0>*)<sym> = t227;

    // 0x142345652: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t228;
    *(uint8_t*)0x7fff001fee0e = t229;
    *(uint8_t*)0x7fff001fee0d = t230;
    *(uint8_t*)0x7fff001fee0c = t231;
    *(uint8_t*)0x7fff001fee0b = t232;
    *(uint8_t*)0x7fff001fee0a = t233;
    *(uint8_t*)0x7fff001fee09 = t234;
    *(uint64_t*)0x7fff001fee08 = v3316;

    // 0x1423456a7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3411;

    // 0x14234576e: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142345795: cmp edi, edx
    *(bytes<0>*)<sym> = 0x7;

    // 0x1423457a8: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1423457c2: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423457d1: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xef;
    *(uint8_t*)0x7fff001fed06 = 0x96;
    *(uint8_t*)0x7fff001fed05 = 0x94;
    *(uint8_t*)0x7fff001fed04 = 0xfa;
    *(uint8_t*)0x7fff001fed03 = 0xbf;
    *(uint8_t*)0x7fff001fed02 = 0xfd;
    *(uint8_t*)0x7fff001fed01 = 0xef;
    *(uint64_t*)0x7fff001fed00 = v3817;

    // 0x1423457e4: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x1423457f8: mov dword ptr [rbp - 0x64], r9d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x1423458e3: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1423458ec: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4166;

    // 0x1423458fb: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xb9;
    *(uint8_t*)0x7fff001fed52 = 0xc4;
    *(uint8_t*)0x7fff001fed51 = 0xa8;
    *(uint64_t*)0x7fff001fed50 = v3660;

    // 0x142345910: cmp eax, 8
    *(bytes<0>*)<sym> = 0x3b57d4;

    // 0x142345919: cmp edx, r14d
    *(bytes<0>*)<sym> = 0xffffff46;

    // 0x142345939: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0xc4;
    *(uint8_t*)0x7fff001fed61 = 0xa8;
    *(uint64_t*)0x7fff001fed60 = v4292;

    // 0x142345942: cmp edx, 0xfffffe
    *(bytes<0>*)<sym> = 0xffc4a82c;

    // 0x14234595a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4361;

    // 0x142345963: cmp eax, -1
    *(bytes<0>*)<sym> = 0xba;

    // 0x142345970: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4403;

    // 0x14234598a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4467;

    // 0x1423459e8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x5e;
    *(uint8_t*)0x7fff001fed86 = 0xcd;
    *(uint8_t*)0x7fff001fed85 = 0x61;
    *(uint8_t*)0x7fff001fed84 = 0x33;
    *(uint8_t*)0x7fff001fed83 = 0xb9;
    *(uint8_t*)0x7fff001fed82 = 0xc4;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v4574;

    // 0x142345aae: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4779;

    // 0x142345acc: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4819;

    // 0x142345ae8: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4626;

    // 0x142345b1e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4924;

    // 0x142345b32: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4946;

    // 0x142345b40: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x89;
    *(uint8_t*)0x7fff001fedb6 = 0xde;
    *(uint8_t*)0x7fff001fedb5 = 0x5e;
    *(uint8_t*)0x7fff001fedb4 = 0x34;
    *(uint8_t*)0x7fff001fedb3 = 0xbd;
    *(uint8_t*)0x7fff001fedb2 = 0xc6;
    *(uint8_t*)0x7fff001fedb1 = 0x7a;
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x142345bdd: mov qword ptr [rsi + r14], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x6;
    *(uint8_t*)0x7fff001ff009 = 0x6c;
    *(uint64_t*)0x7fff001ff008 = v5090;

    // 0x142345c8b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xf4;
    *(uint8_t*)0x7fff001fed2e = 0xd4;
    *(uint8_t*)0x7fff001fed2d = 0x53;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0xcc;
    *(uint8_t*)0x7fff001fed2a = 0xf0;
    *(uint8_t*)0x7fff001fed29 = 0x4c;
    *(uint64_t*)0x7fff001fed28 = v5336;

    // 0x142345ca9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xc3;
    *(uint8_t*)0x7fff001fed26 = 0x75;
    *(uint8_t*)0x7fff001fed25 = 0xba;
    *(uint8_t*)0x7fff001fed24 = 0x6e;
    *(uint8_t*)0x7fff001fed23 = 0x8a;
    *(uint8_t*)0x7fff001fed22 = 0x60;
    *(uint8_t*)0x7fff001fed21 = 0x91;
    *(uint64_t*)0x7fff001fed20 = v5376;

    // 0x142345cf4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x61;
    *(uint8_t*)0x7fff001fed36 = 0xd6;
    *(uint8_t*)0x7fff001fed35 = 0x6e;
    *(uint8_t*)0x7fff001fed34 = 0x37;
    *(uint8_t*)0x7fff001fed33 = 0x6;
    *(uint8_t*)0x7fff001fed32 = 0x35;
    *(uint8_t*)0x7fff001fed31 = 0xad;
    *(uint64_t*)0x7fff001fed30 = v5470;

    // 0x142345d3b: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5499;

    // 0x142345dd4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5743;

    // 0x142345e17: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xcf;
    *(uint8_t*)0x7fff001fed8e = 0xcc;
    *(uint8_t*)0x7fff001fed8d = 0x13;
    *(uint8_t*)0x7fff001fed8c = 0xb5;
    *(uint8_t*)0x7fff001fed8b = 0xae;
    *(uint8_t*)0x7fff001fed8a = 0xe5;
    *(uint8_t*)0x7fff001fed89 = 0x78;
    *(uint64_t*)0x7fff001fed88 = v5816;

    // 0x142345e5a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x7d;
    *(uint8_t*)0x7fff001fed96 = 0x37;
    *(uint8_t*)0x7fff001fed95 = 0xb1;
    *(uint8_t*)0x7fff001fed94 = 0xd;
    *(uint8_t*)0x7fff001fed93 = 0xdd;
    *(uint8_t*)0x7fff001fed92 = 0x3;
    *(uint8_t*)0x7fff001fed91 = 0x54;
    *(uint64_t*)0x7fff001fed90 = v5896;

    // 0x142345e78: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5941;

    // 0x142345e85: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5968;

    // 0x142345e98: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5981;

    // 0x142345e9f: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5988;

    // 0x142345ea6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6010;

    // 0x142345ee1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6096;

    // 0x142345eec: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x9c;
    *(uint8_t*)0x7fff001fed6e = 0x28;
    *(uint8_t*)0x7fff001fed6d = 0x96;
    *(uint8_t*)0x7fff001fed6c = 0xf1;
    *(uint8_t*)0x7fff001fed6b = 0x92;
    *(uint8_t*)0x7fff001fed6a = 0x69;
    *(uint8_t*)0x7fff001fed69 = 0xe8;
    *(uint64_t*)0x7fff001fed68 = v6113;

    // 0x142345f44: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t235;
    *(uint8_t*)0x7fff001fee16 = t236;
    *(uint8_t*)0x7fff001fee15 = t237;
    *(uint8_t*)0x7fff001fee14 = t238;
    *(uint8_t*)0x7fff001fee13 = t239;
    *(uint8_t*)0x7fff001fee12 = t240;
    *(uint8_t*)0x7fff001fee11 = t241;
    *(uint64_t*)0x7fff001fee10 = v6202;

    // 0x142345fab: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xffc4a82c;

    // 0x142345fb3: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x7ebfc0;

    // 0x142345ff5: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x6133ba;

    // 0x142346003: cmp edx, 0xd6c013
    *(bytes<0>*)<sym> = 0xff6133ba;

    // 0x142346010: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x7fffdd;

    // 0x14234601d: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x7fffdd;

    // 0x142346061: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t242;
    *(uint8_t*)0x7fff001fee16 = t243;
    *(uint8_t*)0x7fff001fee15 = t244;
    *(uint8_t*)0x7fff001fee14 = t245;
    *(uint8_t*)0x7fff001fee13 = t246;
    *(uint8_t*)0x7fff001fee12 = t247;
    *(uint8_t*)0x7fff001fee11 = t248;
    *(uint64_t*)0x7fff001fee10 = v6665;

    // 0x1423460f4: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t249;
    *(uint8_t*)0x7fff001fedde = t250;
    *(uint8_t*)0x7fff001feddd = t251;
    *(uint8_t*)0x7fff001feddc = t252;
    *(uint8_t*)0x7fff001feddb = t253;
    *(uint8_t*)0x7fff001fedda = t254;
    *(uint8_t*)0x7fff001fedd9 = t255;
    *(uint64_t*)0x7fff001fedd8 = v6840;

    // 0x14234612e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v6923;

    // 0x1423462a1: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7341;

    // 0x1423462c2: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7382;

    // 0x1423462c8: cmp qword ptr [rbp - 0x130], 0
    *(bytes<0>*)<sym> = v3817;

    // 0x142346308: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t256;
    *(uint8_t*)0x7fff001fee1e = t257;
    *(uint8_t*)0x7fff001fee1d = t258;
    *(uint8_t*)0x7fff001fee1c = t259;
    *(uint8_t*)0x7fff001fee1b = t260;
    *(uint8_t*)0x7fff001fee1a = t261;
    *(uint8_t*)0x7fff001fee19 = t262;
    *(uint64_t*)0x7fff001fee18 = v7492;

    // 0x142346335: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t263;
    *(uint8_t*)0x7fff001fedee = t264;
    *(uint8_t*)0x7fff001feded = t265;
    *(uint8_t*)0x7fff001fedec = t266;
    *(uint8_t*)0x7fff001fedeb = t267;
    *(uint8_t*)0x7fff001fedea = t268;
    *(uint8_t*)0x7fff001fede9 = t269;
    *(uint64_t*)0x7fff001fede8 = v7548;

    // 0x14234657e: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = 0x9c;
    *(uint8_t*)0x7fff001fee46 = 0x28;
    *(uint8_t*)0x7fff001fee45 = 0x96;
    *(uint8_t*)0x7fff001fee44 = 0xf1;
    *(uint8_t*)0x7fff001fee43 = 0x92;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0xe8;
    *(uint64_t*)0x7fff001fee40 = v8242;

    // 0x142346586: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
    *(uint64_t*)0x7fff001fee48 = v8255;

    // 0x14234658e: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
    *(uint64_t*)0x7fff001fee70 = v8268;

    // 0x142346596: mov qword ptr [r13 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8281;

    // 0x14234659a: mov qword ptr [r13 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t284;
    *(uint8_t*)0x7fff001feece = t285;
    *(uint8_t*)0x7fff001feecd = t286;
    *(uint8_t*)0x7fff001feecc = t287;
    *(uint8_t*)0x7fff001feecb = t288;
    *(uint8_t*)0x7fff001feeca = t289;
    *(uint8_t*)0x7fff001feec9 = t290;
    *(uint64_t*)0x7fff001feec8 = v7095;

    // 0x1423465a5: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8305;

    // 0x1423465b0: mov qword ptr [r13 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t291;
    *(uint8_t*)0x7fff001fef3e = t292;
    *(uint8_t*)0x7fff001fef3d = t293;
    *(uint8_t*)0x7fff001fef3c = t294;
    *(uint8_t*)0x7fff001fef3b = t295;
    *(uint8_t*)0x7fff001fef3a = t296;
    *(uint8_t*)0x7fff001fef39 = t297;
    *(uint64_t*)0x7fff001fef38 = v8318;

    // 0x1423465bb: mov qword ptr [r13 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t298;
    *(uint8_t*)0x7fff001fef46 = t299;
    *(uint8_t*)0x7fff001fef45 = t300;
    *(uint8_t*)0x7fff001fef44 = t301;
    *(uint8_t*)0x7fff001fef43 = t302;
    *(uint8_t*)0x7fff001fef42 = t303;
    *(uint8_t*)0x7fff001fef41 = t304;
    *(uint64_t*)0x7fff001fef40 = v8331;

    // 0x1423465c2: mov qword ptr [r13 + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
    *(uint64_t*)0x7fff001fef98 = v7903;

    // 0x1423465c9: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8002;

    // 0x1423465d0: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8010;

    // 0x1423465d7: mov qword ptr [r13 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
    *(uint64_t*)0x7fff001fefb0 = v8151;

    // 0x1423465de: mov qword ptr [r13 + 0x198], r11
    *(uint64_t*)0x7fff001fefd8 = v8184;

    // 0x140498c81: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x8c;
    *(uint64_t*)0x7fff001fee38 = 0x140498c86;

    // 0x140498c8e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x8c;
    *(uint64_t*)0x7fff001feff8 = 0x140498c92;

    // 0x140066cec: push r14
    *(uint8_t*)0x7fff001feff7 = t319;
    *(uint8_t*)0x7fff001feff6 = t320;
    *(uint8_t*)0x7fff001feff5 = t321;
    *(uint8_t*)0x7fff001feff4 = t322;
    *(uint8_t*)0x7fff001feff3 = t323;
    *(uint8_t*)0x7fff001feff2 = t324;
    *(uint8_t*)0x7fff001feff1 = t325;
    *(uint64_t*)0x7fff001feff0 = v8515;

    // 0x140066cee: push rsi
    *(uint8_t*)0x7fff001fefef = t326;
    *(uint8_t*)0x7fff001fefee = t327;
    *(uint8_t*)0x7fff001fefed = t328;
    *(uint8_t*)0x7fff001fefec = t329;
    *(uint8_t*)0x7fff001fefeb = t330;
    *(uint8_t*)0x7fff001fefea = t331;
    *(uint8_t*)0x7fff001fefe9 = t332;
    *(uint64_t*)0x7fff001fefe8 = v8523;

    // 0x140066cef: push rdi
    *(uint8_t*)0x7fff001fefe7 = t333;
    *(uint8_t*)0x7fff001fefe6 = t334;
    *(uint8_t*)0x7fff001fefe5 = t335;
    *(uint8_t*)0x7fff001fefe4 = t336;
    *(uint8_t*)0x7fff001fefe3 = t337;
    *(uint8_t*)0x7fff001fefe2 = t338;
    *(uint8_t*)0x7fff001fefe1 = t339;
    *(uint64_t*)0x7fff001fefe0 = v8555;

    // 0x140066cf0: push rbx
    *(uint8_t*)0x7fff001fefdf = t340;
    *(uint8_t*)0x7fff001fefde = t341;
    *(uint8_t*)0x7fff001fefdd = t342;
    *(uint8_t*)0x7fff001fefdc = t343;
    *(uint8_t*)0x7fff001fefdb = t344;
    *(uint8_t*)0x7fff001fefda = t345;
    *(uint8_t*)0x7fff001fefd9 = t346;
    *(uint64_t*)0x7fff001fefd8 = v8553;

    // 0x140066d20: test rdi, rdi
    *(bytes<0>*)<sym> = v8637;

    // 0x140066d26: test rsi, rsi
    *(bytes<0>*)<sym> = v8639;

    // 0x140066d44: cmp word ptr [rcx + 2], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140066d8b: cmp rbx, rdx
    *(bytes<0>*)<sym> = t347;

    // 0x140066dd0: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x6;
    *(uint8_t*)0x7fff001fefa9 = 0x6d;
    *(uint64_t*)0x7fff001fefa8 = 0x140066dd3;

    // 0x20d7105defd7452: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t348;
    *(uint8_t*)0xd7355124ea276e2d = t348;

    // 0x20d7105defd7454: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t349;
    *(uint8_t*)0xd7355124ea276e2d = t349;

    // 0x20d7105defd7456: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t350;
    *(uint8_t*)0xd7355124ea276e2d = t350;

    // 0x20d7105defd7458: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t351;
    *(uint8_t*)0xd7355124ea276e2d = t351;

    // 0x20d7105defd745a: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t352;
    *(uint8_t*)0xd7355124ea276e2d = t352;

    // 0x20d7105defd745c: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t353;
    *(uint8_t*)0xd7355124ea276e2d = t353;

    // 0x20d7105defd745e: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t354;
    *(uint8_t*)0xd7355124ea276e2d = t354;

    // 0x20d7105defd7460: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t355;
    *(uint8_t*)0xd7355124ea276e2d = t355;

    // 0x20d7105defd7462: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t356;
    *(uint8_t*)0xd7355124ea276e2d = t356;

    // 0x20d7105defd7464: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t357;
    *(uint8_t*)0xd7355124ea276e2d = t357;

    // 0x20d7105defd7466: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t358;
    *(uint8_t*)0xd7355124ea276e2d = t358;

    // 0x20d7105defd7468: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t359;
    *(uint8_t*)0xd7355124ea276e2d = t359;

    // 0x20d7105defd746a: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t360;
    *(uint8_t*)0xd7355124ea276e2d = t360;

    // 0x20d7105defd746c: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t361;
    *(uint8_t*)0xd7355124ea276e2d = t361;

    // 0x20d7105defd746e: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t362;
    *(uint8_t*)0xd7355124ea276e2d = t362;

    // 0x20d7105defd7470: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t363;
    *(uint8_t*)0xd7355124ea276e2d = t363;

    // 0x20d7105defd7472: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t364;
    *(uint8_t*)0xd7355124ea276e2d = t364;

    // 0x20d7105defd7474: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t365;
    *(uint8_t*)0xd7355124ea276e2d = t365;

    // 0x20d7105defd7476: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t366;
    *(uint8_t*)0xd7355124ea276e2d = t366;

    // 0x20d7105defd7478: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t367;
    *(uint8_t*)0xd7355124ea276e2d = t367;

    // 0x20d7105defd747a: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t368;
    *(uint8_t*)0xd7355124ea276e2d = t368;

    // 0x20d7105defd747c: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t369;
    *(uint8_t*)0xd7355124ea276e2d = t369;

    // 0x20d7105defd747e: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t370;
    *(uint8_t*)0xd7355124ea276e2d = t370;

    // 0x20d7105defd7480: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t371;
    *(uint8_t*)0xd7355124ea276e2d = t371;

    // 0x20d7105defd7482: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t372;
    *(uint8_t*)0xd7355124ea276e2d = t372;

    // 0x20d7105defd7484: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t373;
    *(uint8_t*)0xd7355124ea276e2d = t373;

    // 0x20d7105defd7486: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t374;
    *(uint8_t*)0xd7355124ea276e2d = t374;

    // 0x20d7105defd7488: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t375;
    *(uint8_t*)0xd7355124ea276e2d = t375;

    // 0x20d7105defd748a: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t376;
    *(uint8_t*)0xd7355124ea276e2d = t376;

    // 0x20d7105defd748c: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t377;
    *(uint8_t*)0xd7355124ea276e2d = t377;

    // 0x20d7105defd748e: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t378;
    *(uint8_t*)0xd7355124ea276e2d = t378;

    // 0x20d7105defd7490: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t379;
    *(uint8_t*)0xd7355124ea276e2d = t379;

    // 0x20d7105defd7492: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t380;
    *(uint8_t*)0xd7355124ea276e2d = t380;

    // 0x20d7105defd7494: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t381;
    *(uint8_t*)0xd7355124ea276e2d = t381;

    // 0x20d7105defd7496: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t382;
    *(uint8_t*)0xd7355124ea276e2d = t382;

    // 0x20d7105defd7498: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t383;
    *(uint8_t*)0xd7355124ea276e2d = t383;

    // 0x20d7105defd749a: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t384;
    *(uint8_t*)0xd7355124ea276e2d = t384;

    // 0x20d7105defd749c: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t385;
    *(uint8_t*)0xd7355124ea276e2d = t385;

    // 0x20d7105defd749e: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t386;
    *(uint8_t*)0xd7355124ea276e2d = t386;

    // 0x20d7105defd74a0: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t387;
    *(uint8_t*)0xd7355124ea276e2d = t387;

    // 0x20d7105defd74a2: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t388;
    *(uint8_t*)0xd7355124ea276e2d = t388;

    // 0x20d7105defd74a4: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t389;
    *(uint8_t*)0xd7355124ea276e2d = t389;

    // 0x20d7105defd74a6: add byte ptr [rax], al
    *(uint8_t*)0xd7355124ea276e2d = t390;
    *(uint8_t*)0xd7355124ea276e2d = t390;
```
