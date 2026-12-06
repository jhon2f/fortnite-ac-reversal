# Devirtualized pseudocode — chain driver_1404096ee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404096ee` |
| seed | `0x74e2bbd545eb7054` |
| insns_emulated | `3765` |
| expected_insns | `1099` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1069 |
| raw mem_writes | 6468 |
| stmts after lifting | 2487 |
| constant-only writes before fold | 1580 |
| constant-only writes after fold  | 1580 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 839 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a22
```

## CSE common sub-expressions

```
    t1 = (v5343 ^ v5339)
    t2 = (v5345 * v5339)
    t3 = (v5356 >> 0x3c)
    t4 = (v5387 >> 0x12)
    t5 = zext<?>(v5398)
    t6 = (v5391 >> (zext<64>(extract<7:0>(v5358)) & 0x3f))
    t7 = (v5420 ^ v5418)
    t8 = (v5424 * v5418)
    t9 = (v5435 >> 0x3c)
   t10 = (v5444 >> 0x12)
   t11 = zext<?>(v5455)
   t12 = (v5448 >> (zext<64>(extract<7:0>(v5437)) & 0x3f))
   t13 = (v5401 ^ v5352)
   t14 = (v5465 * v5339)
   t15 = (v5458 ^ v5431)
   t16 = (v5476 * v5418)
   t17 = (v5483 ^ v5472)
   t18 = (v5496 ^ v5494)
   t19 = (v5500 * v5494)
   t20 = (v5511 >> 0x3c)
   t21 = (v5520 >> 0x12)
   t22 = zext<?>(v5531)
   t23 = (v5524 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t24 = (v5541 ^ v5487)
   t25 = (v5534 ^ v5507)
   t26 = (v5550 * v5494)
   t27 = (v5557 ^ v5472)
   t28 = (v5568 ^ v5561)
   t29 = (v5570 | v5543)
   t30 = concat(extract<63:8>(v5487), ((v5656 == 1) ? 0x1 : 0x0))
   t31 = (v5662 ^ v5660)
   t32 = (v5666 * v5660)
   t33 = (v5677 >> 0x3c)
   t34 = (v5686 >> 0x12)
   t35 = zext<?>(v5697)
   t36 = (v5690 >> (zext<64>(extract<7:0>(v5679)) & 0x3f))
   t37 = (v5700 ^ v5673)
   t38 = (v5707 * v5660)
   t39 = concat(extract<63:8>(v5487), 0x0)
   t40 = (v5714 ^ v5472)
   t41 = concat(0x0, ((v5740 == 1) ? 0x1 : 0x0))
   t42 = (v5759 ^ v5757)
   t43 = (v5761 * v5757)
   t44 = (v5772 >> 0x3c)
   t45 = (v5781 >> 0x12)
   t46 = zext<?>(v5792)
   t47 = (v5785 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
   t48 = (v5795 ^ v5768)
   t49 = (v5802 * v5757)
   t50 = (v5809 ^ v5472)
   t51 = (v5831 - v4784)
   t52 = (v5865 + v5857)
   t53 = (v5928 * v5930)
   t54 = (v5991 * v5930)
   t55 = (v5997 * v5930)
   t56 = (v5930 * v5942)
   t57 = -(v6051)
   t58 = (v5999 + v6055)
   t59 = (v5993 + v6055)
   t60 = (v6003 + v6055)
   t61 = (v6051 + v5950)
   t62 = (v6114 + v6071)
   t63 = (v6129 + v6071)
   t64 = (v6555 - v6553)
   t65 = (v6626 - v6628)
   t66 = (v6622 - v6628)
   t67 = -(v7163)
   t68 = (v7187 * v7163)
   t69 = (v7189 - v7183)
   t70 = (v7163 + v7207)
   t71 = -(v7207)
   t72 = -(v7537)
   t73 = (v7557 * v7537)
   t74 = (v7559 - v7553)
   t75 = (v7541 - v7577)
   t76 = (v7615 - v7577)
   t77 = (v7577 + v7563)
   t78 = (v7617 - v7563)
   t79 = (v7633 + v7608)
   t80 = (v7665 + v7657)
   t81 = (v7892 + v7890)
   t82 = (v8331 * v8329)
   t83 = (v8337 >> 0x20)
   t84 = (v8346 >> 0x3c)
   t85 = (v8339 >> (zext<64>(extract<7:0>(v8348)) & 0x3f))
   t86 = (v8355 ^ v8333)
   t87 = (v8364 * v8329)
   t88 = (v8371 ^ v8325)
   t89 = (v8327 << 0x30)
   t90 = (v8382 | v8221)
   t91 = (v8396 * v8375)
   t92 = -(v8398)
   t93 = (v8414 * v8375)
   t94 = (v8420 ^ v8325)
   t95 = (v8422 ^ v8416)
   t96 = (v8436 * v8375)
   t97 = (v8442 - v8438)
   t98 = extract<63:56>(v2048)
   t99 = extract<55:48>(v2048)
  t100 = extract<47:40>(v2048)
  t101 = extract<39:32>(v2048)
  t102 = extract<31:24>(v2048)
  t103 = extract<23:16>(v2048)
  t104 = extract<15:8>(v2048)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2054)
  t113 = extract<55:48>(v2054)
  t114 = extract<47:40>(v2054)
  t115 = extract<39:32>(v2054)
  t116 = extract<31:24>(v2054)
  t117 = extract<23:16>(v2054)
  t118 = extract<15:8>(v2054)
  t119 = extract<63:56>(v2058)
  t120 = extract<55:48>(v2058)
  t121 = extract<47:40>(v2058)
  t122 = extract<39:32>(v2058)
  t123 = extract<31:24>(v2058)
  t124 = extract<23:16>(v2058)
  t125 = extract<15:8>(v2058)
  t126 = extract<63:56>(v2056)
  t127 = extract<55:48>(v2056)
  t128 = extract<47:40>(v2056)
  t129 = extract<39:32>(v2056)
  t130 = extract<31:24>(v2056)
  t131 = extract<23:16>(v2056)
  t132 = extract<15:8>(v2056)
  t133 = extract<63:56>(v2051)
  t134 = extract<55:48>(v2051)
  t135 = extract<47:40>(v2051)
  t136 = extract<39:32>(v2051)
  t137 = extract<31:24>(v2051)
  t138 = extract<23:16>(v2051)
  t139 = extract<15:8>(v2051)
  t140 = extract<63:56>(v2053)
  t141 = extract<55:48>(v2053)
  t142 = extract<47:40>(v2053)
  t143 = extract<39:32>(v2053)
  t144 = extract<31:24>(v2053)
  t145 = extract<23:16>(v2053)
  t146 = extract<15:8>(v2053)
  t147 = extract<63:56>(v2055)
  t148 = extract<55:48>(v2055)
  t149 = extract<47:40>(v2055)
  t150 = extract<39:32>(v2055)
  t151 = extract<31:24>(v2055)
  t152 = extract<23:16>(v2055)
  t153 = extract<15:8>(v2055)
  t154 = extract<63:56>(v2057)
  t155 = extract<55:48>(v2057)
  t156 = extract<47:40>(v2057)
  t157 = extract<39:32>(v2057)
  t158 = extract<31:24>(v2057)
  t159 = extract<23:16>(v2057)
  t160 = extract<15:8>(v2057)
  t161 = extract<63:56>(v2403)
  t162 = extract<55:48>(v2403)
  t163 = extract<47:40>(v2403)
  t164 = extract<39:32>(v2403)
  t165 = extract<31:24>(v2403)
  t166 = extract<23:16>(v2403)
  t167 = extract<15:8>(v2403)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2049)
  t176 = extract<55:48>(v2049)
  t177 = extract<47:40>(v2049)
  t178 = extract<39:32>(v2049)
  t179 = extract<31:24>(v2049)
  t180 = extract<23:16>(v2049)
  t181 = extract<15:8>(v2049)
  t182 = extract<63:56>(v3022)
  t183 = extract<55:48>(v3022)
  t184 = extract<47:40>(v3022)
  t185 = extract<39:32>(v3022)
  t186 = extract<31:24>(v3022)
  t187 = extract<23:16>(v3022)
  t188 = extract<15:8>(v3022)
  t189 = extract<63:56>(v3977)
  t190 = extract<55:48>(v3977)
  t191 = extract<47:40>(v3977)
  t192 = extract<39:32>(v3977)
  t193 = extract<31:24>(v3977)
  t194 = extract<23:16>(v3977)
  t195 = extract<15:8>(v3977)
  t196 = extract<63:56>(v4016)
  t197 = extract<55:48>(v4016)
  t198 = extract<47:40>(v4016)
  t199 = extract<39:32>(v4016)
  t200 = extract<31:24>(v4016)
  t201 = extract<23:16>(v4016)
  t202 = extract<15:8>(v4016)
  t203 = extract<63:56>(v4029)
  t204 = extract<55:48>(v4029)
  t205 = extract<47:40>(v4029)
  t206 = extract<39:32>(v4029)
  t207 = extract<31:24>(v4029)
  t208 = extract<23:16>(v4029)
  t209 = extract<15:8>(v4029)
  t210 = extract<63:56>(v4042)
  t211 = extract<55:48>(v4042)
  t212 = extract<47:40>(v4042)
  t213 = extract<39:32>(v4042)
  t214 = extract<31:24>(v4042)
  t215 = extract<23:16>(v4042)
  t216 = extract<15:8>(v4042)
  t217 = extract<63:56>(v4055)
  t218 = extract<55:48>(v4055)
  t219 = extract<47:40>(v4055)
  t220 = extract<39:32>(v4055)
  t221 = extract<31:24>(v4055)
  t222 = extract<23:16>(v4055)
  t223 = extract<15:8>(v4055)
  t224 = extract<63:56>(v4068)
  t225 = extract<55:48>(v4068)
  t226 = extract<47:40>(v4068)
  t227 = extract<39:32>(v4068)
  t228 = extract<31:24>(v4068)
  t229 = extract<23:16>(v4068)
  t230 = extract<15:8>(v4068)
  t231 = extract<63:56>(v4107)
  t232 = extract<55:48>(v4107)
  t233 = extract<47:40>(v4107)
  t234 = extract<39:32>(v4107)
  t235 = extract<31:24>(v4107)
  t236 = extract<23:16>(v4107)
  t237 = extract<15:8>(v4107)
  t238 = extract<31:0>(v5358)
  t239 = extract<31:0>(v5437)
  t240 = extract<31:0>(v5513)
  t241 = extract<31:0>(v5679)
  t242 = (v5725 - v5732)
  t243 = extract<31:0>(v5774)
  t244 = extract<63:56>(v5813)
  t245 = extract<55:48>(v5813)
  t246 = extract<47:40>(v5813)
  t247 = extract<39:32>(v5813)
  t248 = extract<31:24>(v5813)
  t249 = extract<23:16>(v5813)
  t250 = extract<15:8>(v5813)
  t251 = extract<63:56>(v6291)
  t252 = extract<55:48>(v6291)
  t253 = extract<47:40>(v6291)
  t254 = extract<39:32>(v6291)
  t255 = extract<31:24>(v6291)
  t256 = extract<23:16>(v6291)
  t257 = extract<15:8>(v6291)
  t258 = extract<63:56>(v6743)
  t259 = extract<55:48>(v6743)
  t260 = extract<47:40>(v6743)
  t261 = extract<39:32>(v6743)
  t262 = extract<31:24>(v6743)
  t263 = extract<23:16>(v6743)
  t264 = extract<15:8>(v6743)
  t265 = extract<63:56>(v6873)
  t266 = extract<55:48>(v6873)
  t267 = extract<47:40>(v6873)
  t268 = extract<39:32>(v6873)
  t269 = extract<31:24>(v6873)
  t270 = extract<23:16>(v6873)
  t271 = extract<15:8>(v6873)
  t272 = extract<63:56>(v7038)
  t273 = extract<55:48>(v7038)
  t274 = extract<47:40>(v7038)
  t275 = extract<39:32>(v7038)
  t276 = extract<31:24>(v7038)
  t277 = extract<23:16>(v7038)
  t278 = extract<15:8>(v7038)
  t279 = extract<63:56>(v7235)
  t280 = extract<55:48>(v7235)
  t281 = extract<47:40>(v7235)
  t282 = extract<39:32>(v7235)
  t283 = extract<31:24>(v7235)
  t284 = extract<23:16>(v7235)
  t285 = extract<15:8>(v7235)
  t286 = extract<63:56>(v7393)
  t287 = extract<55:48>(v7393)
  t288 = extract<47:40>(v7393)
  t289 = extract<39:32>(v7393)
  t290 = extract<31:24>(v7393)
  t291 = extract<23:16>(v7393)
  t292 = extract<15:8>(v7393)
  t293 = extract<63:56>(v7418)
  t294 = extract<55:48>(v7418)
  t295 = extract<47:40>(v7418)
  t296 = extract<39:32>(v7418)
  t297 = extract<31:24>(v7418)
  t298 = extract<23:16>(v7418)
  t299 = extract<15:8>(v7418)
  t300 = extract<63:56>(v7679)
  t301 = extract<55:48>(v7679)
  t302 = extract<47:40>(v7679)
  t303 = extract<39:32>(v7679)
  t304 = extract<31:24>(v7679)
  t305 = extract<23:16>(v7679)
  t306 = extract<15:8>(v7679)
  t307 = extract<63:56>(v8203)
  t308 = extract<55:48>(v8203)
  t309 = extract<47:40>(v8203)
  t310 = extract<39:32>(v8203)
  t311 = extract<31:24>(v8203)
  t312 = extract<23:16>(v8203)
  t313 = extract<15:8>(v8203)
  t314 = extract<63:56>(v8211)
  t315 = extract<55:48>(v8211)
  t316 = extract<47:40>(v8211)
  t317 = extract<39:32>(v8211)
  t318 = extract<31:24>(v8211)
  t319 = extract<23:16>(v8211)
  t320 = extract<15:8>(v8211)
  t321 = extract<63:56>(v8243)
  t322 = extract<55:48>(v8243)
  t323 = extract<47:40>(v8243)
  t324 = extract<39:32>(v8243)
  t325 = extract<31:24>(v8243)
  t326 = extract<23:16>(v8243)
  t327 = extract<15:8>(v8243)
  t328 = extract<63:56>(v8241)
  t329 = extract<55:48>(v8241)
  t330 = extract<47:40>(v8241)
  t331 = extract<39:32>(v8241)
  t332 = extract<31:24>(v8241)
  t333 = extract<23:16>(v8241)
  t334 = extract<15:8>(v8241)
  t335 = extract<7:0>(v8389)
  t336 = (0x2 * extract<7:0>(v8389))
  t337 = (0x3 * extract<7:0>(v8389))
  t338 = (0x4 * extract<7:0>(v8389))
  t339 = (0x5 * extract<7:0>(v8389))
  t340 = (0x6 * extract<7:0>(v8389))
  t341 = (0x7 * extract<7:0>(v8389))
  t342 = (0x8 * extract<7:0>(v8389))
  t343 = (0x9 * extract<7:0>(v8389))
  t344 = (0xa * extract<7:0>(v8389))
  t345 = (0xb * extract<7:0>(v8389))
  t346 = (0xc * extract<7:0>(v8389))
  t347 = (0xd * extract<7:0>(v8389))
  t348 = (0xe * extract<7:0>(v8389))
  t349 = (0xf * extract<7:0>(v8389))
  t350 = (0x10 * extract<7:0>(v8389))
  t351 = (0x11 * extract<7:0>(v8389))
  t352 = (0x12 * extract<7:0>(v8389))
  t353 = (0x13 * extract<7:0>(v8389))
  t354 = (0x14 * extract<7:0>(v8389))
  t355 = (0x15 * extract<7:0>(v8389))
  t356 = (0x16 * extract<7:0>(v8389))
  t357 = (0x17 * extract<7:0>(v8389))
  t358 = (0x18 * extract<7:0>(v8389))
  t359 = (0x19 * extract<7:0>(v8389))
  t360 = (0x1a * extract<7:0>(v8389))
  t361 = (0x1b * extract<7:0>(v8389))
  t362 = (0x1c * extract<7:0>(v8389))
  t363 = (0x1d * extract<7:0>(v8389))
  t364 = (0x1e * extract<7:0>(v8389))
  t365 = (0x1f * extract<7:0>(v8389))
  t366 = (0x20 * extract<7:0>(v8389))
  t367 = (0x21 * extract<7:0>(v8389))
  t368 = (0x22 * extract<7:0>(v8389))
  t369 = (0x23 * extract<7:0>(v8389))
  t370 = (0x24 * extract<7:0>(v8389))
  t371 = (0x25 * extract<7:0>(v8389))
  t372 = (0x26 * extract<7:0>(v8389))
  t373 = (0x27 * extract<7:0>(v8389))
  t374 = (0x28 * extract<7:0>(v8389))
  t375 = (0x29 * extract<7:0>(v8389))
  t376 = (0x2a * extract<7:0>(v8389))
  t377 = (0x2b * extract<7:0>(v8389))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14147c224: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd0032: mov rbp, rsp
    rbp = v2770;

    // 0x140fd003c: mov r15, r12
    r15 = v2673;

    // 0x140fd003f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140fd0047: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140fd0056: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140fd008f: mov r9, rdi
    r9 = v2851;

    // 0x140fd00a5: mov r14, rdi
    r14 = v2872;

    // 0x140fd00c4: or rcx, r9
    rcx = v2853;

    // 0x140fd00ca: mov rdi, rdx
    rdi = v2794;

    // 0x140fd00d4: mov rdx, rsi
    rdx = v2918;

    // 0x140fd00eb: add r10, rax
    r10 = v2908;

    // 0x140fd0109: mov rcx, rdi
    rcx = v2916;

    // 0x140fd010c: mov r8, rdi
    r8 = v2916;

    // 0x140fd012a: add rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140fd0164: imul r10, r14
    r10 = v3043;

    // 0x140fd0168: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140fd017a: mov rdx, rax
    rdx = v3098;

    // 0x140fd018a: add r10, rcx
    r10 = v3116;

    // 0x140fd01b1: sub rdi, rcx
    rdi = v3172;

    // 0x140fd01c1: mov r12, rcx
    r12 = v3190;

    // 0x140fd01e1: imul rdx, r14
    rdx = v3219;

    // 0x140fd0223: add rsi, rdi
    rsi = v3283;

    // 0x140fd022a: sub rcx, rdi
    rcx = v3291;

    // 0x140fd0280: sub rcx, rdx
    rcx = v3422;

    // 0x140fd0293: add rax, rdx
    rax = v3448;

    // 0x140fd02a7: add rcx, rdi
    rcx = v3466;

    // 0x140fd02bc: mov r8, r9
    r8 = v3497;

    // 0x140fd02c6: mov rdx, r8
    rdx = v3510;

    // 0x140fd02d3: mov rsi, r8
    rsi = v3510;

    // 0x140fd02f1: mov rbx, r9
    rbx = v3497;

    // 0x140fd02fb: mov rdx, rbx
    rdx = v3582;

    // 0x140fd0302: mov rdi, rbx
    rdi = v3582;

    // 0x140fd031c: mov r14, r9
    r14 = v3497;

    // 0x140fd0326: mov rdx, r14
    rdx = v3633;

    // 0x140fd032d: mov r13, r14
    r13 = v3633;

    // 0x140fd0349: mov r8, r12
    r8 = v3198;

    // 0x140fd0350: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3343;

    // 0x140fd039e: mov r14, r9
    r14 = v3497;

    // 0x140fd03a8: mov rdx, r14
    rdx = v3800;

    // 0x140fd03af: mov r13, r14
    r13 = v3800;

    // 0x140fd03ec: mov rdx, r9
    rdx = v3876;

    // 0x140fd03f3: mov r13, r9
    r13 = v3876;

    // 0x140fd041f: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x140fd0430: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x140fd0451: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x140fd045c: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x140fd0467: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x140fd0472: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x140fd0480: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2057;

    // 0x140fd04aa: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x140fd04de: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2944;

    // 0x140fd0504: mov r9, rax
    r9 = v4163;

    // 0x140fd0507: mov rdi, rax
    rdi = v4163;

    // 0x140fd050a: xor r9, rsi
    r9 = v4176;

    // 0x140fd0511: mov rdx, r9
    rdx = v4189;

    // 0x140fd0518: mov r8, qword ptr [rbp - 0x30]
    r8 = v2809;

    // 0x140fd0523: mov r10, r9
    r10 = v4189;

    // 0x140fd0541: mov r14, rdi
    r14 = v4180;

    // 0x140fd0544: xor r14, r9
    r14 = v4252;

    // 0x140fd054b: mov rdx, r14
    rdx = v4263;

    // 0x140fd0552: mov rsi, r14
    rsi = v4263;

    // 0x140fd0577: mov r11, qword ptr [rbp - 0x50]
    r11 = v2874;

    // 0x140fd058f: sub r9, r12
    r9 = v4353;

    // 0x140fd0592: mov r8, r12
    r8 = v4327;

    // 0x140fd0595: imul r9, rcx
    r9 = v4355;

    // 0x140fd05ca: mov rbx, rdi
    rbx = v4180;

    // 0x140fd05cd: xor rbx, r10
    rbx = v4424;

    // 0x140fd05d4: mov rdx, rbx
    rdx = v4435;

    // 0x140fd05db: mov r14, rbx
    r14 = v4435;

    // 0x140fd061d: mov rbx, rdi
    rbx = v4180;

    // 0x140fd0627: xor rbx, r10
    rbx = v4522;

    // 0x140fd062e: mov rdx, rbx
    rdx = v4544;

    // 0x140fd0635: mov r14, rbx
    r14 = v4544;

    // 0x140fd0686: mov r14, rdi
    r14 = v4180;

    // 0x140fd0689: xor r14, r10
    r14 = v4659;

    // 0x140fd0690: mov rdx, r14
    rdx = v4670;

    // 0x140fd0697: mov rdi, r14
    rdi = v4670;

    // 0x140fd06b5: add r9, r8
    r9 = v4365;

    // 0x140fd06b8: mov rax, rdi
    rax = v4714;

    // 0x140fd06dc: add r13, r9
    r13 = v4732;

    // 0x140fd06ff: mov rbx, r9
    rbx = v4796;

    // 0x140fd0702: xor rbx, r10
    rbx = v4800;

    // 0x140fd0709: mov rdx, rbx
    rdx = v4811;

    // 0x140fd0710: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2809;

    // 0x140fd071a: mov r8, rbx
    r8 = v4811;

    // 0x140fd0738: mov r14, r9
    r14 = v4796;

    // 0x140fd073b: xor r14, r10
    r14 = v4874;

    // 0x140fd0742: mov rdx, r14
    rdx = v4885;

    // 0x140fd0749: mov rbx, r14
    rbx = v4885;

    // 0x140fd075f: mov r12, rsi
    r12 = v4824;

    // 0x140fd0762: mov r14, qword ptr [rbp - 0x70]
    r14 = v2853;

    // 0x140fd07a1: mov rdi, rdx
    rdi = v5014;

    // 0x140fd07b2: mov rdx, r9
    rdx = v4796;

    // 0x140fd07b5: xor rdx, rsi
    rdx = v5029;

    // 0x140fd07bc: mov r10, rdx
    r10 = v5040;

    // 0x140fd07c3: mov rbx, rdx
    rbx = v5040;

    // 0x140fd07d1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3314;

    // 0x140fd07d5: mov r10, qword ptr [rbp - 0x10]
    r10 = v3700;

    // 0x140fd07d9: mov r11, qword ptr [rbp - 0x48]
    r11 = v3478;

    // 0x140fd080f: mov r10, r9
    r10 = v4796;

    // 0x140fd0812: xor r10, rsi
    r10 = v5134;

    // 0x140fd0819: mov rdx, r10
    rdx = v5145;

    // 0x140fd0820: mov r11, r10
    r11 = v5145;

    // 0x140fd0866: xor r9, rsi
    r9 = v5248;

    // 0x140fd086d: mov rdx, r9
    rdx = v5257;

    // 0x140fd0874: mov r10, r9
    r10 = v5257;

    // 0x140fd0892: mov r9, r10
    r9 = v5301;

    // 0x140fd0898: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4965;

    // 0x140fd089c: sub r9, rdi
    r9 = v5321;

    // 0x140fd08a9: mov r11, qword ptr [rbp - 0x80]
    r11 = v4042;

    // 0x140fd08ad: mov rbx, r11
    rbx = v5341;

    // 0x140fd08b0: xor rbx, r14
    rbx = t1;

    // 0x140fd08b3: imul rbx, r14
    rbx = t2;

    // 0x140fd08b7: mov rdx, rbx
    rdx = v5352;

    // 0x140fd08ba: shr rdx, 0x3c
    rdx = t3;

    // 0x140fd08cb: mov r8, rbx
    r8 = v5352;

    // 0x140fd08d1: shr r8, cl
    r8 = t4;

    // 0x140fd08d4: mov ecx, edx
    rcx = t5;

    // 0x140fd08d6: shr r8, cl
    r8 = t6;

    // 0x140fd08f0: mov rdx, r11
    rdx = v5341;

    // 0x140fd08f3: mov rax, r11
    rax = v5341;

    // 0x140fd08f6: xor rdx, rsi
    rdx = t7;

    // 0x140fd08f9: imul rdx, rsi
    rdx = t8;

    // 0x140fd08fd: mov r11, rdx
    r11 = v5431;

    // 0x140fd0900: shr r11, 0x3c
    r11 = t9;

    // 0x140fd0904: mov r9, rdx
    r9 = v5431;

    // 0x140fd090a: shr r9, cl
    r9 = t10;

    // 0x140fd090d: mov ecx, r11d
    rcx = t11;

    // 0x140fd0910: shr r9, cl
    r9 = t12;

    // 0x140fd0913: xor r8, rbx
    r8 = t13;

    // 0x140fd0916: imul r8, r14
    r8 = t14;

    // 0x140fd091a: xor r9, rdx
    r9 = t15;

    // 0x140fd091d: imul r9, rsi
    r9 = t16;

    // 0x140fd0921: xor r9, r8
    r9 = t17;

    // 0x140fd092e: mov r11, rax
    r11 = v5422;

    // 0x140fd0931: mov r14, rax
    r14 = v5422;

    // 0x140fd0934: xor r11, rsi
    r11 = t18;

    // 0x140fd0937: imul r11, rsi
    r11 = t19;

    // 0x140fd093b: mov rdx, r11
    rdx = v5507;

    // 0x140fd093e: shr rdx, 0x3c
    rdx = t20;

    // 0x140fd0942: mov rbx, r11
    rbx = v5507;

    // 0x140fd0948: shr rbx, cl
    rbx = t21;

    // 0x140fd094b: mov ecx, edx
    rcx = t22;

    // 0x140fd094d: shr rbx, cl
    rbx = t23;

    // 0x140fd095a: xor rcx, r9
    rcx = t24;

    // 0x140fd095d: xor rbx, r11
    rbx = t25;

    // 0x140fd0960: imul rbx, rsi
    rbx = t26;

    // 0x140fd0964: xor rbx, r8
    rbx = t27;

    // 0x140fd0971: xor rdx, rbx
    rdx = t28;

    // 0x140fd0983: mov rax, qword ptr [rbp - 0x30]
    rax = v2809;

    // 0x140fd0989: mov rax, qword ptr [rbp - 0x40]
    rax = v3161;

    // 0x140fd0994: add r11, r13
    r11 = v4784;

    // 0x140fd09b0: or rdx, rcx
    rdx = t29;

    // 0x140fd09b3: sete r9b
    r9 = t30;

    // 0x140fd09c1: mov r15, r14
    r15 = v5498;

    // 0x140fd09c4: mov rsi, r14
    rsi = v5498;

    // 0x140fd09c7: xor r15, rdi
    r15 = t31;

    // 0x140fd09ca: imul r15, rdi
    r15 = t32;

    // 0x140fd09ce: mov rdx, r15
    rdx = v5673;

    // 0x140fd09d1: shr rdx, 0x3c
    rdx = t33;

    // 0x140fd09d5: mov r14, r15
    r14 = v5673;

    // 0x140fd09db: shr r14, cl
    r14 = t34;

    // 0x140fd09de: mov ecx, edx
    rcx = t35;

    // 0x140fd09e0: shr r14, cl
    r14 = t36;

    // 0x140fd09e3: xor r14, r15
    r14 = t37;

    // 0x140fd09e6: imul r14, rdi
    r14 = t38;

    // 0x140fd09ea: and r9b, al
    r9 = t39;

    // 0x140fd09ed: xor r14, r8
    r14 = t40;

    // 0x140fd0a02: sete al
    rax = t41;

    // 0x140fd0a0b: mov rdi, rax
    rdi = v5748;

    // 0x140fd0a18: mov r14, rsi
    r14 = v5664;

    // 0x140fd0a1b: xor r14, rax
    r14 = t42;

    // 0x140fd0a1e: imul r14, rax
    r14 = t43;

    // 0x140fd0a22: mov rdx, r14
    rdx = v5768;

    // 0x140fd0a25: shr rdx, 0x3c
    rdx = t44;

    // 0x140fd0a29: mov rsi, r14
    rsi = v5768;

    // 0x140fd0a2f: shr rsi, cl
    rsi = t45;

    // 0x140fd0a32: mov ecx, edx
    rcx = t46;

    // 0x140fd0a34: shr rsi, cl
    rsi = t47;

    // 0x140fd0a37: xor rsi, r14
    rsi = t48;

    // 0x140fd0a3a: imul rsi, rax
    rsi = t49;

    // 0x140fd0a3e: xor rsi, r8
    rsi = t50;

    // 0x140fd0a48: mov rax, rsi
    rax = v5813;

    // 0x140fd0a4b: sub rax, r13
    rax = t51;

    // 0x140fd0a4e: sub rax, qword ptr [rbp - 0x18]
    rax = v5833;

    // 0x140fd0a52: sub rax, r10
    rax = v5841;

    // 0x140fd0a55: sub rax, rbx
    rax = v5849;

    // 0x140fd0a62: add rcx, rax
    rcx = t52;

    // 0x140fd0a6c: add r11, rbx
    r11 = v5875;

    // 0x140fd0a80: mov r12, rdi
    r12 = v5755;

    // 0x140fd0a83: add rax, rcx
    rax = v5893;

    // 0x140fd0a98: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3977;

    // 0x140fd0a9f: imul rdi, r9
    rdi = t53;

    // 0x140fd0aa3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4309;

    // 0x140fd0ab5: mov rax, rdx
    rax = v5938;

    // 0x140fd0abc: add rax, rdi
    rax = v5932;

    // 0x140fd0acd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2809;

    // 0x140fd0aec: imul r10, r9
    r10 = t54;

    // 0x140fd0afa: imul r11, r9
    r11 = t55;

    // 0x140fd0afe: imul r9, rcx
    r9 = t56;

    // 0x140fd0b0a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4150;

    // 0x140fd0b14: add rsi, r10
    rsi = v5993;

    // 0x140fd0b17: add rsi, rdx
    rsi = v6033;

    // 0x140fd0b1a: mov r15, qword ptr [rbp - 0x90]
    r15 = v4335;

    // 0x140fd0b21: imul rsi, r15
    rsi = v6041;

    // 0x140fd0b25: sub rdx, rsi
    rdx = t57;

    // 0x140fd0b28: add r11, rdx
    r11 = t58;

    // 0x140fd0b2b: add r10, rdx
    r10 = t59;

    // 0x140fd0b2e: add r9, rdx
    r9 = t60;

    // 0x140fd0b31: add rsi, rax
    rsi = t61;

    // 0x140fd0b3c: mov rax, r8
    rax = v5983;

    // 0x140fd0b42: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4762;

    // 0x140fd0b5b: add rax, r10
    rax = t62;

    // 0x140fd0b5e: sub rax, r11
    rax = v6133;

    // 0x140fd0b61: add rcx, r10
    rcx = t63;

    // 0x140fd0b64: sub rcx, r11
    rcx = v6149;

    // 0x140fd0b67: add r10, qword ptr [rbp - 0xa8]
    r10 = v6071;

    // 0x140fd0b6e: sub r10, r11
    r10 = v6165;

    // 0x140fd0b71: mov rdx, r9
    rdx = v6079;

    // 0x140fd0b74: sub rdx, r11
    rdx = v6181;

    // 0x140fd0b77: add rsi, r11
    rsi = v6087;

    // 0x140fd0b7a: mov r14, qword ptr [rbp - 0x78]
    r14 = v4952;

    // 0x140fd0b82: sub rcx, rax
    rcx = v6157;

    // 0x140fd0b85: sub r10, rax
    r10 = v6173;

    // 0x140fd0b88: sub rdx, rax
    rdx = v6183;

    // 0x140fd0b8b: add rsi, rax
    rsi = v6191;

    // 0x140fd0b93: sub r10, rcx
    r10 = v6213;

    // 0x140fd0b96: sub rdx, rcx
    rdx = v6221;

    // 0x140fd0b99: add rsi, rcx
    rsi = v6229;

    // 0x140fd0ba1: sub rdx, r10
    rdx = v6249;

    // 0x140fd0ba4: add rsi, r10
    rsi = v6257;

    // 0x140fd0ba7: mov r11, r12
    r11 = v5905;

    // 0x140fd0bae: add rsi, rdx
    rsi = v6277;

    // 0x140fd0bb9: mov r10, rdi
    r10 = v5964;

    // 0x140fd0bc2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3161;

    // 0x140fd0bc8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2853;

    // 0x140fd0bd3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2874;

    // 0x140fd0bff: mov rax, qword ptr [rbp - 0x58]
    rax = v5014;

    // 0x140fd0c0a: mov r13, r12
    r13 = v5905;

    // 0x140fd0c1d: imul rcx, rax
    rcx = v6466;

    // 0x140fd0c2b: mul rdx
    rax = v6472;

    // 0x140fd0c2e: add rdx, rcx
    rdx = v6468;

    // 0x140fd0c4b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4003;

    // 0x140fd0c56: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3990;

    // 0x140fd0c68: mov rax, rdx
    rax = v6520;

    // 0x140fd0c6b: add rax, rdi
    rax = v6515;

    // 0x140fd0c6e: add rax, rcx
    rax = v6509;

    // 0x140fd0c71: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4068;

    // 0x140fd0c78: mov r9, qword ptr [rbp - 0x118]
    r9 = v4016;

    // 0x140fd0c7f: sub r9, rdx
    r9 = t64;

    // 0x140fd0c82: mov r12, qword ptr [rbp - 0x170]
    r12 = v2888;

    // 0x140fd0c95: or rdi, rbx
    rdi = v6121;

    // 0x140fd0cbc: mov r10, r8
    r10 = v6613;

    // 0x140fd0cbf: lea r8, [rdx + rdi]
    r8 = v6553;

    // 0x140fd0cc3: sub r10, r8
    r10 = t65;

    // 0x140fd0cc6: mov r9, r14
    r9 = v6199;

    // 0x140fd0ccd: sub rcx, r8
    rcx = t66;

    // 0x140fd0cd0: sub rcx, r10
    rcx = v6644;

    // 0x140fd0cd3: add rdi, r10
    rdi = v6640;

    // 0x140fd0cd6: add r10, r8
    r10 = v6628;

    // 0x140fd0cd9: mov r8, qword ptr [rbp - 0x10]
    r8 = v5579;

    // 0x140fd0ce1: add rdi, rcx
    rdi = v6678;

    // 0x140fd0ce4: add r10, rcx
    r10 = v6668;

    // 0x140fd0cee: mov rcx, r13
    rcx = v6446;

    // 0x140fd0cf1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5634;

    // 0x140fd0cf5: or rcx, rdx
    rcx = v6711;

    // 0x140fd0d03: add r10, rdi
    r10 = v6690;

    // 0x140fd0d06: mov rcx, r14
    rcx = v6199;

    // 0x140fd0d09: or r9, rdx
    r9 = v6711;

    // 0x140fd0d0c: or r8, r13
    r8 = v6446;

    // 0x140fd0d0f: or r9, r8
    r9 = v6760;

    // 0x140fd0d12: mov rdi, r15
    rdi = v6049;

    // 0x140fd0d15: or rdi, qword ptr [rbp - 0x28]
    rdi = v6774;

    // 0x140fd0d19: or rdi, r9
    rdi = v6776;

    // 0x140fd0d1c: or rdi, rbx
    rdi = v6783;

    // 0x140fd0d29: imul r14, rdi
    r14 = v6797;

    // 0x140fd0d3a: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4503;

    // 0x140fd0d48: or r12, rdx
    r12 = v6711;

    // 0x140fd0d4b: or r12, rcx
    r12 = v6751;

    // 0x140fd0d4e: or r12, r8
    r12 = v6760;

    // 0x140fd0d51: or r12, qword ptr [rbp - 0xf8]
    r12 = v4635;

    // 0x140fd0d65: imul rbx, r12
    rbx = v6857;

    // 0x140fd0d76: imul r14, qword ptr [rbp - 0x130]
    r14 = v4029;

    // 0x140fd0d7e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5221;

    // 0x140fd0d8c: mov r8, qword ptr [rbp - 0x140]
    r8 = v3497;

    // 0x140fd0d93: imul r11, r8
    r11 = v6886;

    // 0x140fd0d9a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5367;

    // 0x140fd0da7: mov rbx, qword ptr [rbp - 0x138]
    rbx = v2792;

    // 0x140fd0dae: mov r13, qword ptr [rbp - 0x18]
    r13 = v5907;

    // 0x140fd0db9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6519;

    // 0x140fd0dd1: mov r11, rbx
    r11 = v6910;

    // 0x140fd0dde: mov r15, qword ptr [rbp - 0x40]
    r15 = v6713;

    // 0x140fd0de2: or rax, r15
    rax = v7011;

    // 0x140fd0def: imul rdx, rax
    rdx = v7022;

    // 0x140fd0e00: imul rax, qword ptr [rbp - 0x80]
    rax = v4042;

    // 0x140fd0e0c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4150;

    // 0x140fd0e13: mov rdx, r14
    rdx = v7053;

    // 0x140fd0e16: or rdx, r8
    rdx = v6886;

    // 0x140fd0e19: lea rax, [r14 + r8]
    rax = v6886;

    // 0x140fd0e1d: mov rsi, rax
    rsi = v7064;

    // 0x140fd0e2d: mov r10, r8
    r10 = v6886;

    // 0x140fd0e57: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4055;

    // 0x140fd0e5e: sub rax, rsi
    rax = t67;

    // 0x140fd0e61: add rax, r14
    rax = v7165;

    // 0x140fd0e64: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4335;

    // 0x140fd0e6b: imul rax, rcx
    rax = v7173;

    // 0x140fd0e79: imul rdx, rsi
    rdx = t68;

    // 0x140fd0e7d: sub rdx, rax
    rdx = t69;

    // 0x140fd0e80: mov r10, qword ptr [rbp - 0x88]
    r10 = v4762;

    // 0x140fd0e8b: add rdx, rax
    rdx = v7183;

    // 0x140fd0e8e: add rsi, rdx
    rsi = t70;

    // 0x140fd0e91: neg rdx
    rdx = t71;

    // 0x140fd0e98: add rdx, rsi
    rdx = v7215;

    // 0x140fd0ea2: mov rsi, r10
    rsi = v7201;

    // 0x140fd0ea5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2796;

    // 0x140fd0ecc: add rax, r8
    rax = v7256;

    // 0x140fd0eeb: add r9, rdx
    r9 = v7270;

    // 0x140fd0eee: mov r14, qword ptr [rbp - 0x78]
    r14 = v4952;

    // 0x140fd0ef6: add rax, r9
    rax = v7304;

    // 0x140fd0ef9: sub rdx, r9
    rdx = v7270;

    // 0x140fd0efc: add rsi, rdx
    rsi = v7316;

    // 0x140fd0eff: mov r9, qword ptr [rbp - 0x10]
    r9 = v5579;

    // 0x140fd0f07: add rax, rsi
    rax = v7334;

    // 0x140fd0f0a: sub rdx, rsi
    rdx = v7316;

    // 0x140fd0f11: add rdx, rax
    rdx = v7338;

    // 0x140fd0f25: imul rax, r12
    rax = v7377;

    // 0x140fd0f36: imul rdx, qword ptr [rbp - 0x98]
    rdx = v4068;

    // 0x140fd0f57: imul rdi, qword ptr [rbp - 0x198]
    rdi = v3022;

    // 0x140fd0f5f: add rdi, rax
    rdi = v7414;

    // 0x140fd0f73: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6448;

    // 0x140fd0f77: imul rsi, rbx
    rsi = v7437;

    // 0x140fd0f85: mov rax, rbx
    rax = v7439;

    // 0x140fd0f88: mul rdx
    rax = v7445;

    // 0x140fd0f8b: add rdx, rsi
    rdx = v7441;

    // 0x140fd0fa8: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4094;

    // 0x140fd0fb3: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4081;

    // 0x140fd0fc1: add rdx, rdi
    rdx = v7490;

    // 0x140fd0fc4: add rdx, rsi
    rdx = v7484;

    // 0x140fd0fd5: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4107;

    // 0x140fd0fdc: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4180;

    // 0x140fd0fe3: sub rdi, rsi
    rdi = t72;

    // 0x140fd0fe6: mov rax, rcx
    rax = v7181;

    // 0x140fd0fe9: mov r8, rcx
    r8 = v7181;

    // 0x140fd0fec: imul rax, rdi
    rax = v7541;

    // 0x140fd0ffa: imul rdx, rsi
    rdx = t73;

    // 0x140fd0ffe: mov rcx, rsi
    rcx = v7537;

    // 0x140fd1001: sub rdx, rax
    rdx = t74;

    // 0x140fd1008: add rdx, rax
    rdx = v7553;

    // 0x140fd100b: mov rax, r9
    rax = v7332;

    // 0x140fd100e: or rax, r14
    rax = v7302;

    // 0x140fd1011: sub rdi, rdx
    rdi = t75;

    // 0x140fd1026: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3085;

    // 0x140fd102d: sub rsi, rdx
    rsi = t76;

    // 0x140fd1030: add rdx, rcx
    rdx = t77;

    // 0x140fd1033: sub rsi, rcx
    rsi = t78;

    // 0x140fd1036: add rsi, rax
    rsi = t79;

    // 0x140fd1039: add rdx, rdi
    rdx = v7625;

    // 0x140fd103c: sub rsi, rdi
    rsi = v7641;

    // 0x140fd1049: add rax, rsi
    rax = t80;

    // 0x140fd1050: add rax, rdx
    rax = v7649;

    // 0x140fd1064: imul rsi, rbx
    rsi = v7698;

    // 0x140fd1072: mov rax, rbx
    rax = v7439;

    // 0x140fd1075: mul rcx
    rax = v7704;

    // 0x140fd1078: mov rcx, rax
    rcx = v7708;

    // 0x140fd107b: add rdx, rsi
    rdx = v7700;

    // 0x140fd1098: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4133;

    // 0x140fd10a3: mov rax, rcx
    rax = v7725;

    // 0x140fd10a9: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4120;

    // 0x140fd10b4: add rdx, rdi
    rdx = v7758;

    // 0x140fd10b7: add rdx, rsi
    rdx = v7745;

    // 0x140fd10d9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4309;

    // 0x140fd10e1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4714;

    // 0x140fd10e8: sub rdx, rcx
    rdx = v7816;

    // 0x140fd10fc: add rax, rcx
    rax = v7812;

    // 0x140fd10ff: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5301;

    // 0x140fd1106: sub rdx, rax
    rdx = v7848;

    // 0x140fd111a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5813;

    // 0x140fd1121: sub rdx, rax
    rdx = v7872;

    // 0x140fd1124: sub rdx, rcx
    rdx = v7874;

    // 0x140fd1127: mov rdi, rdx
    rdi = v7882;

    // 0x140fd1134: add rdx, rdi
    rdx = t81;

    // 0x140fd1137: add rax, qword ptr [rbp - 0xb8]
    rax = v3953;

    // 0x140fd113e: add rax, rcx
    rax = v7902;

    // 0x140fd114e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6446;

    // 0x140fd1159: add rcx, rdx
    rcx = v7920;

    // 0x140fd1189: add rcx, rdx
    rcx = v7965;

    // 0x140fd118c: imul rcx, r8
    rcx = v7967;

    // 0x140fd11a4: sub rdx, rsi
    rdx = v7979;

    // 0x140fd11b8: sub rdx, rdi
    rdx = v8001;

    // 0x140fd11cc: sub rdx, r8
    rdx = v8023;

    // 0x140fd11e1: sub rdx, r9
    rdx = v8045;

    // 0x140fd11f5: add rax, qword ptr [rbp - 0x1a0]
    rax = v2916;

    // 0x140fd11ff: add rax, rsi
    rax = v8097;

    // 0x140fd1202: add rax, rdi
    rax = v8105;

    // 0x140fd1205: add rax, r8
    rax = v8113;

    // 0x140fd1208: add rax, r9
    rax = v8121;

    // 0x140fd120b: add rax, r10
    rax = v8129;

    // 0x140fd121f: mov r12, r11
    r12 = v6993;

    // 0x140fd1229: pop rbp
    rbp = v2057;

    // 0x1403f2673: mov rsp, r12
    rsp = v8163;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6291;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6743;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6888;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6873;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7038;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7235;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7358;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7393;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7418;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7679;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8197;

    // 0x14014ff7b: mov rax, rcx
    rax = v8191;

    // 0x14014ff88: mov r10, rsi
    r10 = v8325;

    // 0x14014ff8b: imul r10, r8
    r10 = t82;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8333;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t83;

    // 0x14014ff96: mov rcx, r10
    rcx = v8333;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t84;

    // 0x14014ff9d: shr rbx, cl
    rbx = t85;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8247;

    // 0x14014ffa3: xor rbx, r10
    rbx = t86;

    // 0x14014ffa6: imul rbx, r8
    rbx = t87;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t88;

    // 0x14014ffad: shl rax, 0x30
    rax = t89;

    // 0x14014ffb1: or rax, r9
    rax = t90;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t91;

    // 0x14014ffc9: neg rcx
    rcx = t92;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t93;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t94;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t95;

    // 0x14014fff8: imul rdx, rbx
    rdx = t96;

    // 0x140150003: sub r9, rdx
    r9 = t97;

    // 0x140150006: mov rdx, rax
    rdx = v8389;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t98;
    *(uint8_t*)0x7fff001fee4e = t99;
    *(uint8_t*)0x7fff001fee4d = t100;
    *(uint8_t*)0x7fff001fee4c = t101;
    *(uint8_t*)0x7fff001fee4b = t102;
    *(uint8_t*)0x7fff001fee4a = t103;
    *(uint8_t*)0x7fff001fee49 = t104;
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
    *(uint8_t*)0x7fff001fee77 = t105;
    *(uint8_t*)0x7fff001fee76 = t106;
    *(uint8_t*)0x7fff001fee75 = t107;
    *(uint8_t*)0x7fff001fee74 = t108;
    *(uint8_t*)0x7fff001fee73 = t109;
    *(uint8_t*)0x7fff001fee72 = t110;
    *(uint8_t*)0x7fff001fee71 = t111;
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
    *(uint8_t*)0x7fff001fee97 = t112;
    *(uint8_t*)0x7fff001fee96 = t113;
    *(uint8_t*)0x7fff001fee95 = t114;
    *(uint8_t*)0x7fff001fee94 = t115;
    *(uint8_t*)0x7fff001fee93 = t116;
    *(uint8_t*)0x7fff001fee92 = t117;
    *(uint8_t*)0x7fff001fee91 = t118;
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
    *(uint8_t*)0x7fff001feecf = t119;
    *(uint8_t*)0x7fff001feece = t120;
    *(uint8_t*)0x7fff001feecd = t121;
    *(uint8_t*)0x7fff001feecc = t122;
    *(uint8_t*)0x7fff001feecb = t123;
    *(uint8_t*)0x7fff001feeca = t124;
    *(uint8_t*)0x7fff001feec9 = t125;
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
    *(uint8_t*)0x7fff001fee27 = t126;
    *(uint8_t*)0x7fff001fee26 = t127;
    *(uint8_t*)0x7fff001fee25 = t128;
    *(uint8_t*)0x7fff001fee24 = t129;
    *(uint8_t*)0x7fff001fee23 = t130;
    *(uint8_t*)0x7fff001fee22 = t131;
    *(uint8_t*)0x7fff001fee21 = t132;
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
    *(uint8_t*)0x7fff001fef2f = t133;
    *(uint8_t*)0x7fff001fef2e = t134;
    *(uint8_t*)0x7fff001fef2d = t135;
    *(uint8_t*)0x7fff001fef2c = t136;
    *(uint8_t*)0x7fff001fef2b = t137;
    *(uint8_t*)0x7fff001fef2a = t138;
    *(uint8_t*)0x7fff001fef29 = t139;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t140;
    *(uint8_t*)0x7fff001fef3e = t141;
    *(uint8_t*)0x7fff001fef3d = t142;
    *(uint8_t*)0x7fff001fef3c = t143;
    *(uint8_t*)0x7fff001fef3b = t144;
    *(uint8_t*)0x7fff001fef3a = t145;
    *(uint8_t*)0x7fff001fef39 = t146;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t147;
    *(uint8_t*)0x7fff001fef46 = t148;
    *(uint8_t*)0x7fff001fef45 = t149;
    *(uint8_t*)0x7fff001fef44 = t150;
    *(uint8_t*)0x7fff001fef43 = t151;
    *(uint8_t*)0x7fff001fef42 = t152;
    *(uint8_t*)0x7fff001fef41 = t153;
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
    *(uint8_t*)0x7fff001fef67 = t154;
    *(uint8_t*)0x7fff001fef66 = t155;
    *(uint8_t*)0x7fff001fef65 = t156;
    *(uint8_t*)0x7fff001fef64 = t157;
    *(uint8_t*)0x7fff001fef63 = t158;
    *(uint8_t*)0x7fff001fef62 = t159;
    *(uint8_t*)0x7fff001fef61 = t160;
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
    *(uint8_t*)0x7fff001fef97 = t161;
    *(uint8_t*)0x7fff001fef96 = t162;
    *(uint8_t*)0x7fff001fef95 = t163;
    *(uint8_t*)0x7fff001fef94 = t164;
    *(uint8_t*)0x7fff001fef93 = t165;
    *(uint8_t*)0x7fff001fef92 = t166;
    *(uint8_t*)0x7fff001fef91 = t167;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t168;
    *(uint8_t*)0x7fff001fef9e = t169;
    *(uint8_t*)0x7fff001fef9d = t170;
    *(uint8_t*)0x7fff001fef9c = t171;
    *(uint8_t*)0x7fff001fef9b = t172;
    *(uint8_t*)0x7fff001fef9a = t173;
    *(uint8_t*)0x7fff001fef99 = t174;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t175;
    *(uint8_t*)0x7fff001fefb6 = t176;
    *(uint8_t*)0x7fff001fefb5 = t177;
    *(uint8_t*)0x7fff001fefb4 = t178;
    *(uint8_t*)0x7fff001fefb3 = t179;
    *(uint8_t*)0x7fff001fefb2 = t180;
    *(uint8_t*)0x7fff001fefb1 = t181;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140409705: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14147c235: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14147c246: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd0031: push rbp
    *(uint8_t*)0x7fff001fee37 = t154;
    *(uint8_t*)0x7fff001fee36 = t155;
    *(uint8_t*)0x7fff001fee35 = t156;
    *(uint8_t*)0x7fff001fee34 = t157;
    *(uint8_t*)0x7fff001fee33 = t158;
    *(uint8_t*)0x7fff001fee32 = t159;
    *(uint8_t*)0x7fff001fee31 = t160;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd004f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2796;

    // 0x140fd0075: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf6d695dba77bc893;

    // 0x140fd0078: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140fd0088: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf6d695dba77bc894;

    // 0x140fd009e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf54884b6ccc84a6;

    // 0x140fd00b2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf54884b6ccc84a5;

    // 0x140fd00bd: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2888;

    // 0x140fd00ee: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2944;

    // 0x140fd00f5: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2963;

    // 0x140fd010f: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v2916;

    // 0x140fd0132: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t182;
    *(uint8_t*)0x7fff001fec9e = t183;
    *(uint8_t*)0x7fff001fec9d = t184;
    *(uint8_t*)0x7fff001fec9c = t185;
    *(uint8_t*)0x7fff001fec9b = t186;
    *(uint8_t*)0x7fff001fec9a = t187;
    *(uint8_t*)0x7fff001fec99 = t188;
    *(uint64_t*)0x7fff001fec98 = v3022;

    // 0x140fd0160: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2874;

    // 0x140fd0170: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3085;

    // 0x140fd019a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x9f72073d621e87d2;

    // 0x140fd021b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2853;

    // 0x140fd0226: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3314;

    // 0x140fd023a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3343;

    // 0x140fd0279: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x29;
    *(uint8_t*)0x7fff001fee06 = 0x4e;
    *(uint8_t*)0x7fff001fee05 = 0xb4;
    *(uint8_t*)0x7fff001fee04 = 0xb1;
    *(uint8_t*)0x7fff001fee03 = 0xb3;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x7b;
    *(uint64_t*)0x7fff001fee00 = v2809;

    // 0x140fd02aa: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3478;

    // 0x140fd0345: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3161;

    // 0x140fd0358: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3700;

    // 0x140fd035f: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x8c;
    *(uint8_t*)0x7fff001fecae = 0xde;
    *(uint8_t*)0x7fff001fecad = 0x4a;
    *(uint8_t*)0x7fff001fecac = 0xbb;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0x6;
    *(uint8_t*)0x7fff001feca9 = 0x3a;
    *(uint64_t*)0x7fff001feca8 = v3715;

    // 0x140fd0382: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x23e3cfce5b810b60;

    // 0x140fd038a: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140fd0397: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3497;

    // 0x140fd03d0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5a10e67a45ced556;

    // 0x140fd03d7: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140fd041c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x473125c8e77dac;

    // 0x140fd0422: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xa7;
    *(uint8_t*)0x7fff001fed7e = 0xaa;
    *(uint8_t*)0x7fff001fed7d = 0xdc;
    *(uint8_t*)0x7fff001fed7c = 0x4a;
    *(uint8_t*)0x7fff001fed7b = 0xe9;
    *(uint8_t*)0x7fff001fed7a = 0xdc;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v3953;

    // 0x140fd0429: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x140fd0434: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t189;
    *(uint8_t*)0x7fff001fed5e = t190;
    *(uint8_t*)0x7fff001fed5d = t191;
    *(uint8_t*)0x7fff001fed5c = t192;
    *(uint8_t*)0x7fff001fed5b = t193;
    *(uint8_t*)0x7fff001fed5a = t194;
    *(uint8_t*)0x7fff001fed59 = t195;
    *(uint64_t*)0x7fff001fed58 = v3977;

    // 0x140fd043f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3990;

    // 0x140fd044a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4003;

    // 0x140fd0455: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t196;
    *(uint8_t*)0x7fff001fed1e = t197;
    *(uint8_t*)0x7fff001fed1d = t198;
    *(uint8_t*)0x7fff001fed1c = t199;
    *(uint8_t*)0x7fff001fed1b = t200;
    *(uint8_t*)0x7fff001fed1a = t201;
    *(uint8_t*)0x7fff001fed19 = t202;
    *(uint64_t*)0x7fff001fed18 = v4016;

    // 0x140fd0460: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t203;
    *(uint8_t*)0x7fff001fed06 = t204;
    *(uint8_t*)0x7fff001fed05 = t205;
    *(uint8_t*)0x7fff001fed04 = t206;
    *(uint8_t*)0x7fff001fed03 = t207;
    *(uint8_t*)0x7fff001fed02 = t208;
    *(uint8_t*)0x7fff001fed01 = t209;
    *(uint64_t*)0x7fff001fed00 = v4029;

    // 0x140fd046e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t210;
    *(uint8_t*)0x7fff001fedb6 = t211;
    *(uint8_t*)0x7fff001fedb5 = t212;
    *(uint8_t*)0x7fff001fedb4 = t213;
    *(uint8_t*)0x7fff001fedb3 = t214;
    *(uint8_t*)0x7fff001fedb2 = t215;
    *(uint8_t*)0x7fff001fedb1 = t216;
    *(uint64_t*)0x7fff001fedb0 = v4042;

    // 0x140fd0479: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t217;
    *(uint8_t*)0x7fff001fecee = t218;
    *(uint8_t*)0x7fff001feced = t219;
    *(uint8_t*)0x7fff001fecec = t220;
    *(uint8_t*)0x7fff001feceb = t221;
    *(uint8_t*)0x7fff001fecea = t222;
    *(uint8_t*)0x7fff001fece9 = t223;
    *(uint64_t*)0x7fff001fece8 = v4055;

    // 0x140fd0487: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t224;
    *(uint8_t*)0x7fff001fed9e = t225;
    *(uint8_t*)0x7fff001fed9d = t226;
    *(uint8_t*)0x7fff001fed9c = t227;
    *(uint8_t*)0x7fff001fed9b = t228;
    *(uint8_t*)0x7fff001fed9a = t229;
    *(uint8_t*)0x7fff001fed99 = t230;
    *(uint64_t*)0x7fff001fed98 = v4068;

    // 0x140fd0495: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4081;

    // 0x140fd04a3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4094;

    // 0x140fd04b1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t231;
    *(uint8_t*)0x7fff001fecce = t232;
    *(uint8_t*)0x7fff001feccd = t233;
    *(uint8_t*)0x7fff001feccc = t234;
    *(uint8_t*)0x7fff001feccb = t235;
    *(uint8_t*)0x7fff001fecca = t236;
    *(uint8_t*)0x7fff001fecc9 = t237;
    *(uint64_t*)0x7fff001fecc8 = v4107;

    // 0x140fd04bf: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4120;

    // 0x140fd04cd: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4133;

    // 0x140fd04e6: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4150;

    // 0x140fd04f7: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140fd056c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4309;

    // 0x140fd057e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4335;

    // 0x140fd05aa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x45583d4a1f807f2a;

    // 0x140fd05b0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4400;

    // 0x140fd05bd: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140fd05fe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x90561eb396af7b38;

    // 0x140fd0604: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4503;

    // 0x140fd060f: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140fd0620: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4180;

    // 0x140fd0664: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7b78305f0f95f9e7;

    // 0x140fd066a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4635;

    // 0x140fd0678: mov dword ptr [rbp - 0x5c], r10d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x140fd06ae: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xfb;
    *(uint8_t*)0x7fff001fece6 = 0x2;
    *(uint8_t*)0x7fff001fece5 = 0x78;
    *(uint8_t*)0x7fff001fece4 = 0x79;
    *(uint8_t*)0x7fff001fece3 = 0x69;
    *(uint8_t*)0x7fff001fece2 = 0x54;
    *(uint8_t*)0x7fff001fece1 = 0x42;
    *(uint64_t*)0x7fff001fece0 = v4714;

    // 0x140fd06d1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4762;

    // 0x140fd0779: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4952;

    // 0x140fd0781: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4965;

    // 0x140fd0797: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xb8;
    *(uint8_t*)0x7fff001fed46 = 0xda;
    *(uint8_t*)0x7fff001fed45 = 0xda;
    *(uint8_t*)0x7fff001fed44 = 0x6a;
    *(uint8_t*)0x7fff001fed43 = 0x61;
    *(uint8_t*)0x7fff001fed42 = 0xaa;
    *(uint8_t*)0x7fff001fed41 = 0x5f;
    *(uint64_t*)0x7fff001fed40 = v4996;

    // 0x140fd07a4: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5014;

    // 0x140fd07dd: mov qword ptr [r10 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5077;

    // 0x140fd07f8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x64;
    *(uint8_t*)0x7fff001fed4e = 0x81;
    *(uint8_t*)0x7fff001fed4d = 0xe7;
    *(uint8_t*)0x7fff001fed4c = 0xd0;
    *(uint8_t*)0x7fff001fed4b = 0x9b;
    *(uint8_t*)0x7fff001fed4a = 0x3;
    *(uint8_t*)0x7fff001fed49 = 0xc4;
    *(uint64_t*)0x7fff001fed48 = v5110;

    // 0x140fd0802: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140fd084f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x9f;
    *(uint8_t*)0x7fff001fed56 = 0x58;
    *(uint8_t*)0x7fff001fed55 = 0x69;
    *(uint8_t*)0x7fff001fed54 = 0x49;
    *(uint8_t*)0x7fff001fed53 = 0xa8;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3;
    *(uint64_t*)0x7fff001fed50 = v5221;

    // 0x140fd0859: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x140fd088b: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x53;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0x9d;
    *(uint8_t*)0x7fff001fed0c = 0x8e;
    *(uint8_t*)0x7fff001fed0b = 0x41;
    *(uint8_t*)0x7fff001fed0a = 0x49;
    *(uint8_t*)0x7fff001fed09 = 0x33;
    *(uint64_t*)0x7fff001fed08 = v5301;

    // 0x140fd08c3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0xb3;
    *(uint8_t*)0x7fff001fedea = 0x3;
    *(uint8_t*)0x7fff001fede9 = 0x7b;
    *(uint64_t*)0x7fff001fede8 = v5367;

    // 0x140fd08d4: mov ecx, edx
    *(bytes<0>*)<sym> = t238;

    // 0x140fd090d: mov ecx, r11d
    *(bytes<0>*)<sym> = t239;

    // 0x140fd094b: mov ecx, edx
    *(bytes<0>*)<sym> = t240;

    // 0x140fd097b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5579;

    // 0x140fd09a8: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5634;

    // 0x140fd09de: mov ecx, edx
    *(bytes<0>*)<sym> = t241;

    // 0x140fd09fa: cmp r14, rcx
    *(bytes<0>*)<sym> = t242;

    // 0x140fd0a32: mov ecx, edx
    *(bytes<0>*)<sym> = t243;

    // 0x140fd0a41: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t244;
    *(uint8_t*)0x7fff001fed6e = t245;
    *(uint8_t*)0x7fff001fed6d = t246;
    *(uint8_t*)0x7fff001fed6c = t247;
    *(uint8_t*)0x7fff001fed6b = t248;
    *(uint8_t*)0x7fff001fed6a = t249;
    *(uint8_t*)0x7fff001fed69 = t250;
    *(uint64_t*)0x7fff001fed68 = v5813;

    // 0x140fd0a86: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x1b;
    *(uint8_t*)0x7fff001fee1e = 0xe;
    *(uint8_t*)0x7fff001fee1d = 0x77;
    *(uint8_t*)0x7fff001fee1c = 0xda;
    *(uint8_t*)0x7fff001fee1b = 0x8f;
    *(uint8_t*)0x7fff001fee1a = 0xc8;
    *(uint8_t*)0x7fff001fee19 = 0x9;
    *(uint64_t*)0x7fff001fee18 = v5907;

    // 0x140fd0c0f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6448;

    // 0x140fd0c64: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6519;

    // 0x140fd0ce7: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6446;

    // 0x140fd0cf8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6713;

    // 0x140fd0db2: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = 0x1b;
    *(uint8_t*)0x7fff001fee46 = 0xe;
    *(uint8_t*)0x7fff001fee45 = 0x77;
    *(uint8_t*)0x7fff001fee44 = 0xda;
    *(uint8_t*)0x7fff001fee43 = 0x8f;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0x9;
    *(uint64_t*)0x7fff001fee40 = v6912;

    // 0x140fd0db5: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
    *(uint64_t*)0x7fff001fee48 = v6291;

    // 0x140fd0dbd: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6936;

    // 0x140fd0dc1: mov qword ptr [rbx + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6545;

    // 0x140fd0dc5: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t258;
    *(uint8_t*)0x7fff001fee76 = t259;
    *(uint8_t*)0x7fff001fee75 = t260;
    *(uint8_t*)0x7fff001fee74 = t261;
    *(uint8_t*)0x7fff001fee73 = t262;
    *(uint8_t*)0x7fff001fee72 = t263;
    *(uint8_t*)0x7fff001fee71 = t264;
    *(uint64_t*)0x7fff001fee70 = v6743;

    // 0x140fd0dc9: mov qword ptr [rbx + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6888;

    // 0x140fd0dcd: mov qword ptr [rbx + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t265;
    *(uint8_t*)0x7fff001fee96 = t266;
    *(uint8_t*)0x7fff001fee95 = t267;
    *(uint8_t*)0x7fff001fee94 = t268;
    *(uint8_t*)0x7fff001fee93 = t269;
    *(uint8_t*)0x7fff001fee92 = t270;
    *(uint8_t*)0x7fff001fee91 = t271;
    *(uint64_t*)0x7fff001fee90 = v6873;

    // 0x140fd0e05: mov qword ptr [rbx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t272;
    *(uint8_t*)0x7fff001feece = t273;
    *(uint8_t*)0x7fff001feecd = t274;
    *(uint8_t*)0x7fff001feecc = t275;
    *(uint8_t*)0x7fff001feecb = t276;
    *(uint8_t*)0x7fff001feeca = t277;
    *(uint8_t*)0x7fff001feec9 = t278;
    *(uint64_t*)0x7fff001feec8 = v7038;

    // 0x140fd0e44: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd0e4d: cmp rsi, rax
    *(bytes<0>*)<sym> = v7087;

    // 0x140fd0e9b: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v7235;

    // 0x140fd0f14: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7358;

    // 0x140fd0f3e: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
    *(uint64_t*)0x7fff001fef60 = v7393;

    // 0x140fd0f62: mov qword ptr [r11 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
    *(uint64_t*)0x7fff001fef98 = v7418;

    // 0x140fd0fc7: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7494;

    // 0x140fd0fce: mov qword ptr [r11 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7507;

    // 0x140fd1053: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
    *(uint64_t*)0x7fff001fefb0 = v7679;

    // 0x140fd10ba: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7751;

    // 0x140fd10c1: mov qword ptr [r11 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7770;

    // 0x140fd115c: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7934;

    // 0x1403f2676: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x26;
    *(uint64_t*)0x7fff001fee38 = 0x1403f267b;

    // 0x1403f2683: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x26;
    *(uint64_t*)0x7fff001feff8 = 0x1403f2687;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t307;
    *(uint8_t*)0x7fff001feff6 = t308;
    *(uint8_t*)0x7fff001feff5 = t309;
    *(uint8_t*)0x7fff001feff4 = t310;
    *(uint8_t*)0x7fff001feff3 = t311;
    *(uint8_t*)0x7fff001feff2 = t312;
    *(uint8_t*)0x7fff001feff1 = t313;
    *(uint64_t*)0x7fff001feff0 = v8203;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t314;
    *(uint8_t*)0x7fff001fefee = t315;
    *(uint8_t*)0x7fff001fefed = t316;
    *(uint8_t*)0x7fff001fefec = t317;
    *(uint8_t*)0x7fff001fefeb = t318;
    *(uint8_t*)0x7fff001fefea = t319;
    *(uint8_t*)0x7fff001fefe9 = t320;
    *(uint64_t*)0x7fff001fefe8 = v8211;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t321;
    *(uint8_t*)0x7fff001fefe6 = t322;
    *(uint8_t*)0x7fff001fefe5 = t323;
    *(uint8_t*)0x7fff001fefe4 = t324;
    *(uint8_t*)0x7fff001fefe3 = t325;
    *(uint8_t*)0x7fff001fefe2 = t326;
    *(uint8_t*)0x7fff001fefe1 = t327;
    *(uint64_t*)0x7fff001fefe0 = v8243;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t328;
    *(uint8_t*)0x7fff001fefde = t329;
    *(uint8_t*)0x7fff001fefdd = t330;
    *(uint8_t*)0x7fff001fefdc = t331;
    *(uint8_t*)0x7fff001fefdb = t332;
    *(uint8_t*)0x7fff001fefda = t333;
    *(uint8_t*)0x7fff001fefd9 = t334;
    *(uint64_t*)0x7fff001fefd8 = v8241;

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
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;
```
