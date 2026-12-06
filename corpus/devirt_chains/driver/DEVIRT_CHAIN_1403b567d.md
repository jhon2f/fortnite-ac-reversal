# Devirtualized pseudocode — chain driver_1403b567d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b567d` |
| seed | `0x5e2fc597ad65ec9a` |
| insns_emulated | `3445` |
| expected_insns | `969` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9146189b3631ec3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 923 |
| raw mem_writes | 5825 |
| stmts after lifting | 2004 |
| constant-only writes before fold | 1219 |
| constant-only writes after fold  | 1219 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 669 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.88 |

## Final register state (meta.final_regs)

```
   rax = 0xb9146189b3630be7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9146189b3631ec5
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v5131 ^ v5127)
    t3 = (v5133 * v5127)
    t4 = (v5144 >> 0x3c)
    t5 = (v5153 >> 0x20)
    t6 = (v5155 >> (zext<64>(extract<7:0>(v5146)) & 0x3f))
    t7 = (v5162 ^ v5140)
    t8 = (v5178 ^ v5176)
    t9 = (v5180 * v5176)
   t10 = (v5191 >> 0x3c)
   t11 = (v5200 >> 0x20)
   t12 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
   t13 = (v5169 * v5127)
   t14 = (v5209 ^ v5187)
   t15 = (v5220 * v5176)
   t16 = (v5216 ^ v5227)
   t17 = (v5240 ^ v5238)
   t18 = (v5242 * v5238)
   t19 = (v5253 >> 0x3c)
   t20 = (v5262 >> 0x20)
   t21 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
   t22 = (v5278 ^ v5231)
   t23 = (v5271 ^ v5249)
   t24 = (v5287 * v5238)
   t25 = (v5294 ^ v5227)
   t26 = (v5305 ^ v5298)
   t27 = (v5307 | v5280)
   t28 = concat(extract<63:8>(v5356), ((v5361 == 1) ? 0x1 : 0x0))
   t29 = (v5367 ^ v5365)
   t30 = (v5369 * v5365)
   t31 = (v5380 >> 0x3c)
   t32 = (v5389 >> 0x20)
   t33 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t34 = concat(extract<63:8>(v5356), (((v5361 == 1) ? 0x1 : 0x0) & 0x1))
   t35 = (v5398 ^ v5376)
   t36 = (v5412 * v5365)
   t37 = (v5419 ^ v5227)
   t38 = concat(0x0, ((v5445 == 1) ? 0x1 : 0x0))
   t39 = (v5453 ^ v5451)
   t40 = (v5455 * v5451)
   t41 = (v5466 >> 0x3c)
   t42 = (v5475 >> 0x20)
   t43 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
   t44 = zext<?>(v5492)
   t45 = zext<?>(v5495)
   t46 = (v5484 ^ v5462)
   t47 = (v5514 * v5451)
   t48 = (v5521 ^ v5227)
   t49 = (v5551 - v5543)
   t50 = (v5561 + v5553)
   t51 = (v5563 * v5496)
   t52 = (v5571 + v5543)
   t53 = (v5779 - v5575)
   t54 = (v5977 - v5575)
   t55 = (v5997 ^ v5995)
   t56 = (v5999 * v5995)
   t57 = (v6010 >> 0x3c)
   t58 = (v6019 >> 0x20)
   t59 = (v6021 >> (zext<64>(extract<7:0>(v6012)) & 0x3f))
   t60 = (v6035 + v5987)
   t61 = (v6028 ^ v6006)
   t62 = (v6045 * v5995)
   t63 = (v6058 ^ v6056)
   t64 = (v6060 * v6056)
   t65 = (v6071 >> 0x3c)
   t66 = (v6080 >> 0x20)
   t67 = (v6082 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
   t68 = (v6089 ^ v6067)
   t69 = (v6096 * v6056)
   t70 = (v6103 ^ v6052)
   t71 = (v6129 ^ v6122)
   t72 = concat(0x0, ((v6143 == 1) ? 0x1 : 0x0))
   t73 = (v6149 ^ v6147)
   t74 = (v6151 * v6147)
   t75 = (v6162 >> 0x3c)
   t76 = (v6171 >> 0x20)
   t77 = (v6173 >> (zext<64>(extract<7:0>(v6164)) & 0x3f))
   t78 = (v6180 ^ v6158)
   t79 = (v6204 * v6147)
   t80 = (v6211 ^ v6052)
   t81 = (v6224 ^ v6222)
   t82 = (v6226 * v6222)
   t83 = (v6237 >> 0x3c)
   t84 = (v6233 >> 0x20)
   t85 = (v6248 >> (zext<64>(extract<7:0>(v6241)) & 0x3f))
   t86 = (v6262 ^ v6215)
   t87 = (v6255 ^ v6239)
   t88 = (v6282 * v6222)
   t89 = (v6289 ^ v6052)
   t90 = (v6300 ^ v6293)
   t91 = (v6138 | v6264)
   t92 = (v6320 | v6302)
   t93 = concat(0x0, ((v6339 == 0) ? 0x1 : 0x0))
   t94 = (v6453 - v5575)
   t95 = (v6479 - v6445)
   t96 = (v6501 + v6493)
   t97 = (v6445 + v2792)
   t98 = (v6539 - v6541)
   t99 = (v6551 + v6541)
  t100 = (v6574 - v6555)
  t101 = (v6576 * v6593)
  t102 = (v6915 * v2805)
  t103 = (v6921 - v6923)
  t104 = (v6917 - v6923)
  t105 = (v6923 + v6600)
  t106 = (v6925 - v6600)
  t107 = (v6933 - v6600)
  t108 = (v7008 | v6264)
  t109 = (0x1b093 + (v7017 + v6531))
  t110 = concat(0x0, ((v7015 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7058)
  t112 = (v7059 | v3087)
  t113 = (v7080 * v7073)
  t114 = (v7088 + v6908)
  t115 = (v6593 * v7138)
  t116 = (v7150 - v7146)
  t117 = (v7168 + v7160)
  t118 = (v7158 + v7146)
  t119 = (v7186 - v7146)
  t120 = -(v7247)
  t121 = (v7310 - v7308)
  t122 = (v7320 + v7312)
  t123 = (v7322 * v7330)
  t124 = (v7308 + v7332)
  t125 = -(v7336)
  t126 = (v7346 - v7348)
  t127 = (v7358 + v7350)
  t128 = (v7370 + v7384)
  t129 = (v7384 + v6436)
  t130 = (v7422 + v7414)
  t131 = (v7434 + v7332)
  t132 = (v7466 + v7458)
  t133 = (v7558 * v7330)
  t134 = (v7548 - v7566)
  t135 = (v7578 + v7570)
  t136 = (v7017 + v7592)
  t137 = (v7620 + v7612)
  t138 = (v7642 + v7634)
  t139 = (v7664 + v7566)
  t140 = (v7712 + v7704)
  t141 = (v7714 + v7019)
  t142 = extract<63:56>(v2048)
  t143 = extract<55:48>(v2048)
  t144 = extract<47:40>(v2048)
  t145 = extract<39:32>(v2048)
  t146 = extract<31:24>(v2048)
  t147 = extract<23:16>(v2048)
  t148 = extract<15:8>(v2048)
  t149 = extract<63:56>(v2050)
  t150 = extract<55:48>(v2050)
  t151 = extract<47:40>(v2050)
  t152 = extract<39:32>(v2050)
  t153 = extract<31:24>(v2050)
  t154 = extract<23:16>(v2050)
  t155 = extract<15:8>(v2050)
  t156 = extract<63:56>(v2054)
  t157 = extract<55:48>(v2054)
  t158 = extract<47:40>(v2054)
  t159 = extract<39:32>(v2054)
  t160 = extract<31:24>(v2054)
  t161 = extract<23:16>(v2054)
  t162 = extract<15:8>(v2054)
  t163 = extract<63:56>(v2058)
  t164 = extract<55:48>(v2058)
  t165 = extract<47:40>(v2058)
  t166 = extract<39:32>(v2058)
  t167 = extract<31:24>(v2058)
  t168 = extract<23:16>(v2058)
  t169 = extract<15:8>(v2058)
  t170 = extract<63:56>(v2056)
  t171 = extract<55:48>(v2056)
  t172 = extract<47:40>(v2056)
  t173 = extract<39:32>(v2056)
  t174 = extract<31:24>(v2056)
  t175 = extract<23:16>(v2056)
  t176 = extract<15:8>(v2056)
  t177 = extract<63:56>(v2051)
  t178 = extract<55:48>(v2051)
  t179 = extract<47:40>(v2051)
  t180 = extract<39:32>(v2051)
  t181 = extract<31:24>(v2051)
  t182 = extract<23:16>(v2051)
  t183 = extract<15:8>(v2051)
  t184 = extract<63:56>(v2053)
  t185 = extract<55:48>(v2053)
  t186 = extract<47:40>(v2053)
  t187 = extract<39:32>(v2053)
  t188 = extract<31:24>(v2053)
  t189 = extract<23:16>(v2053)
  t190 = extract<15:8>(v2053)
  t191 = extract<63:56>(v2055)
  t192 = extract<55:48>(v2055)
  t193 = extract<47:40>(v2055)
  t194 = extract<39:32>(v2055)
  t195 = extract<31:24>(v2055)
  t196 = extract<23:16>(v2055)
  t197 = extract<15:8>(v2055)
  t198 = extract<63:56>(v2057)
  t199 = extract<55:48>(v2057)
  t200 = extract<47:40>(v2057)
  t201 = extract<39:32>(v2057)
  t202 = extract<31:24>(v2057)
  t203 = extract<23:16>(v2057)
  t204 = extract<15:8>(v2057)
  t205 = extract<63:56>(v2403)
  t206 = extract<55:48>(v2403)
  t207 = extract<47:40>(v2403)
  t208 = extract<39:32>(v2403)
  t209 = extract<31:24>(v2403)
  t210 = extract<23:16>(v2403)
  t211 = extract<15:8>(v2403)
  t212 = extract<63:56>(v2059)
  t213 = extract<55:48>(v2059)
  t214 = extract<47:40>(v2059)
  t215 = extract<39:32>(v2059)
  t216 = extract<31:24>(v2059)
  t217 = extract<23:16>(v2059)
  t218 = extract<15:8>(v2059)
  t219 = extract<63:56>(v2049)
  t220 = extract<55:48>(v2049)
  t221 = extract<47:40>(v2049)
  t222 = extract<39:32>(v2049)
  t223 = extract<31:24>(v2049)
  t224 = extract<23:16>(v2049)
  t225 = extract<15:8>(v2049)
  t226 = extract<63:56>(v2805)
  t227 = extract<55:48>(v2805)
  t228 = extract<47:40>(v2805)
  t229 = extract<39:32>(v2805)
  t230 = extract<31:24>(v2805)
  t231 = extract<23:16>(v2805)
  t232 = extract<15:8>(v2805)
  t233 = extract<63:56>(v2963)
  t234 = extract<55:48>(v2963)
  t235 = extract<47:40>(v2963)
  t236 = extract<39:32>(v2963)
  t237 = extract<31:24>(v2963)
  t238 = extract<23:16>(v2963)
  t239 = extract<15:8>(v2963)
  t240 = extract<63:56>(v2992)
  t241 = extract<55:48>(v2992)
  t242 = extract<47:40>(v2992)
  t243 = extract<39:32>(v2992)
  t244 = extract<31:24>(v2992)
  t245 = extract<23:16>(v2992)
  t246 = extract<15:8>(v2992)
  t247 = extract<63:56>(v3031)
  t248 = extract<55:48>(v3031)
  t249 = extract<47:40>(v3031)
  t250 = extract<39:32>(v3031)
  t251 = extract<31:24>(v3031)
  t252 = extract<23:16>(v3031)
  t253 = extract<15:8>(v3031)
  t254 = extract<63:56>(v3044)
  t255 = extract<55:48>(v3044)
  t256 = extract<47:40>(v3044)
  t257 = extract<39:32>(v3044)
  t258 = extract<31:24>(v3044)
  t259 = extract<23:16>(v3044)
  t260 = extract<15:8>(v3044)
  t261 = (v5423 - v5430)
  t262 = (((v5361 == 1) ? 0x1 : 0x0) & 0x1)
  t263 = zext<?>(v5491)
  t264 = (extract<31:0>(v5449) & v5492)
  t265 = extract<63:56>(v5496)
  t266 = extract<55:48>(v5496)
  t267 = extract<47:40>(v5496)
  t268 = extract<39:32>(v5496)
  t269 = extract<31:24>(v5495)
  t270 = extract<23:16>(v5495)
  t271 = extract<15:8>(v5495)
  t272 = extract<63:56>(v5525)
  t273 = extract<55:48>(v5525)
  t274 = extract<47:40>(v5525)
  t275 = extract<39:32>(v5525)
  t276 = extract<31:24>(v5525)
  t277 = extract<23:16>(v5525)
  t278 = extract<15:8>(v5525)
  t279 = extract<63:56>(v6264)
  t280 = extract<55:48>(v6264)
  t281 = extract<47:40>(v6264)
  t282 = extract<39:32>(v6264)
  t283 = extract<31:24>(v6264)
  t284 = extract<23:16>(v6264)
  t285 = extract<15:8>(v6264)
  t286 = extract<63:56>(v6302)
  t287 = extract<55:48>(v6302)
  t288 = extract<47:40>(v6302)
  t289 = extract<39:32>(v6302)
  t290 = extract<31:24>(v6302)
  t291 = extract<23:16>(v6302)
  t292 = extract<15:8>(v6302)
  t293 = extract<63:56>(v6555)
  t294 = extract<55:48>(v6555)
  t295 = extract<47:40>(v6555)
  t296 = extract<39:32>(v6555)
  t297 = extract<31:24>(v6555)
  t298 = extract<23:16>(v6555)
  t299 = extract<15:8>(v6555)
  t300 = extract<63:56>(v7019)
  t301 = extract<55:48>(v7019)
  t302 = extract<47:40>(v7019)
  t303 = extract<39:32>(v7019)
  t304 = extract<31:24>(v7019)
  t305 = extract<23:16>(v7019)
  t306 = extract<15:8>(v7019)
  t307 = extract<63:56>(v6993)
  t308 = extract<55:48>(v6993)
  t309 = extract<47:40>(v6993)
  t310 = extract<39:32>(v6993)
  t311 = extract<31:24>(v6993)
  t312 = extract<23:16>(v6993)
  t313 = extract<15:8>(v6993)
  t314 = (extract<31:0>(v6145) & extract<31:0>(v7056))
  t315 = extract<63:56>(v7092)
  t316 = extract<55:48>(v7092)
  t317 = extract<47:40>(v7092)
  t318 = extract<39:32>(v7092)
  t319 = extract<31:24>(v7092)
  t320 = extract<23:16>(v7092)
  t321 = extract<15:8>(v7092)
  t322 = extract<63:56>(v7220)
  t323 = extract<55:48>(v7220)
  t324 = extract<47:40>(v7220)
  t325 = extract<39:32>(v7220)
  t326 = extract<31:24>(v7220)
  t327 = extract<23:16>(v7220)
  t328 = extract<15:8>(v7220)
  t329 = extract<63:56>(v7289)
  t330 = extract<55:48>(v7289)
  t331 = extract<47:40>(v7289)
  t332 = extract<39:32>(v7289)
  t333 = extract<31:24>(v7289)
  t334 = extract<23:16>(v7289)
  t335 = extract<15:8>(v7289)
  t336 = extract<63:56>(v7480)
  t337 = extract<55:48>(v7480)
  t338 = extract<47:40>(v7480)
  t339 = extract<39:32>(v7480)
  t340 = extract<31:24>(v7480)
  t341 = extract<23:16>(v7480)
  t342 = extract<15:8>(v7480)
  t343 = extract<7:0>(v7790)
  t344 = (0x2 * extract<7:0>(v7790))
  t345 = (0x3 * extract<7:0>(v7790))
  t346 = (0x4 * extract<7:0>(v7790))
  t347 = (0x5 * extract<7:0>(v7790))
  t348 = (0x6 * extract<7:0>(v7790))
  t349 = (0x7 * extract<7:0>(v7790))
  t350 = (0x8 * extract<7:0>(v7790))
  t351 = (0x9 * extract<7:0>(v7790))
  t352 = (0xa * extract<7:0>(v7790))
  t353 = (0xb * extract<7:0>(v7790))
  t354 = (0xc * extract<7:0>(v7790))
  t355 = (0xd * extract<7:0>(v7790))
  t356 = (0xe * extract<7:0>(v7790))
  t357 = (0xf * extract<7:0>(v7790))
  t358 = (0x10 * extract<7:0>(v7790))
  t359 = (0x11 * extract<7:0>(v7790))
  t360 = (0x12 * extract<7:0>(v7790))
  t361 = (0x13 * extract<7:0>(v7790))
  t362 = (0x14 * extract<7:0>(v7790))
  t363 = (0x15 * extract<7:0>(v7790))
  t364 = (0x16 * extract<7:0>(v7790))
  t365 = (0x17 * extract<7:0>(v7790))
  t366 = (0x18 * extract<7:0>(v7790))
  t367 = (0x19 * extract<7:0>(v7790))
  t368 = (0x1a * extract<7:0>(v7790))
  t369 = (0x1b * extract<7:0>(v7790))
  t370 = (0x1c * extract<7:0>(v7790))
  t371 = (0x1d * extract<7:0>(v7790))
  t372 = (0x1e * extract<7:0>(v7790))
  t373 = (0x1f * extract<7:0>(v7790))
  t374 = (0x20 * extract<7:0>(v7790))
  t375 = (0x21 * extract<7:0>(v7790))
  t376 = (0x22 * extract<7:0>(v7790))
  t377 = (0x23 * extract<7:0>(v7790))
  t378 = (0x24 * extract<7:0>(v7790))
  t379 = (0x25 * extract<7:0>(v7790))
  t380 = (0x26 * extract<7:0>(v7790))
  t381 = (0x27 * extract<7:0>(v7790))
  t382 = (0x28 * extract<7:0>(v7790))
  t383 = (0x29 * extract<7:0>(v7790))
  t384 = (0x2a * extract<7:0>(v7790))
  t385 = (0x2b * extract<7:0>(v7790))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fe82b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14273997b: mov rbp, rsp
    rbp = v2770;

    // 0x142739985: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142739990: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142739999: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1427399c2: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1427399dd: mov r10, rdi
    r10 = v2867;

    // 0x1427399f1: setb bl
    rbx = t1;

    // 0x1427399fb: mov rcx, rdx
    rcx = v2894;

    // 0x142739a01: mov rdi, rcx
    rdi = v2898;

    // 0x142739a1d: or bl, r13b
    rbx = t1;

    // 0x142739a2b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142739a37: add rsi, r8
    rsi = v2976;

    // 0x142739a3a: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142739a46: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142739a52: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142739a5e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x142739a6d: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142739ab7: mov rax, rdi
    rax = v3117;

    // 0x142739acb: mov rdi, r15
    rdi = v2848;

    // 0x142739b17: imul rax, r10
    rax = v3214;

    // 0x142739b63: mov r9, rbx
    r9 = v3173;

    // 0x142739b66: xor r9, r8
    r9 = v3300;

    // 0x142739b6d: mov rcx, r9
    rcx = v3311;

    // 0x142739b74: mov r14, r9
    r14 = v3311;

    // 0x142739b8b: mov r11, rbx
    r11 = v3173;

    // 0x142739b8e: mov rax, rbx
    rax = v3173;

    // 0x142739b91: xor r11, r10
    r11 = v3347;

    // 0x142739b98: mov rcx, r11
    rcx = v3360;

    // 0x142739b9f: mov r9, r11
    r9 = v3360;

    // 0x142739bc1: mov r10, rbx
    r10 = v3173;

    // 0x142739bc8: xor r10, r8
    r10 = v3411;

    // 0x142739bcf: mov rcx, r10
    rcx = v3433;

    // 0x142739bd6: mov r11, r10
    r11 = v3433;

    // 0x142739c11: or r8, rcx
    r8 = v3464;

    // 0x142739c21: xor rax, r8
    rax = v3529;

    // 0x142739c28: mov rcx, rax
    rcx = v3538;

    // 0x142739c2f: mov r10, rax
    r10 = v3538;

    // 0x142739c5a: mov r8, rcx
    r8 = v3599;

    // 0x142739c61: mov rax, qword ptr [rbp - 8]
    rax = v3226;

    // 0x142739c68: sub rsi, rdx
    rsi = v3621;

    // 0x142739c78: imul rdi, r8
    rdi = v3292;

    // 0x142739c82: add rax, rdx
    rax = v3659;

    // 0x142739c8a: add rax, rcx
    rax = v3667;

    // 0x142739c96: mov r13, qword ptr [rbp - 0x48]
    r13 = v3018;

    // 0x142739c9a: mov r11, r13
    r11 = v3700;

    // 0x142739ca0: mov rbx, r13
    rbx = v3700;

    // 0x142739cb1: mov r10, r9
    r10 = v3727;

    // 0x142739cbf: add r10, r8
    r10 = v3740;

    // 0x142739cc9: mov rdx, rdi
    rdx = v3752;

    // 0x142739cd0: add rdx, r10
    rdx = v3744;

    // 0x142739d22: mov r12, r13
    r12 = v3700;

    // 0x142739d4a: mov r9, rcx
    r9 = v3782;

    // 0x142739df3: mov r11, rcx
    r11 = v4252;

    // 0x142739df6: mov rax, r13
    rax = v3700;

    // 0x142739e18: mov r15, r13
    r15 = v3700;

    // 0x142739e29: add rax, rcx
    rax = v4272;

    // 0x142739e56: mov rdx, rax
    rdx = v4293;

    // 0x142739e61: mov r8, rax
    r8 = v4293;

    // 0x142739e98: mov rdi, rax
    rdi = v4293;

    // 0x142739f03: mov r13, qword ptr [rbp - 0x18]
    r13 = v2867;

    // 0x142739f07: imul rax, r13
    rax = v4650;

    // 0x142739f15: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2818;

    // 0x142739f3b: add rdx, rax
    rdx = v4720;

    // 0x142739f4c: mov r14, qword ptr [rbp - 0x60]
    r14 = v2926;

    // 0x142739f50: mov rdx, r14
    rdx = v4753;

    // 0x142739f5a: mov rcx, rdx
    rcx = v4764;

    // 0x142739f61: mov rsi, rdx
    rsi = v4764;

    // 0x142739f6e: mov r9, rsi
    r9 = v4793;

    // 0x142739f7b: mov rdi, r14
    rdi = v4753;

    // 0x142739f85: mov rcx, rdi
    rcx = v4813;

    // 0x142739f8c: mov rdx, rdi
    rdx = v4813;

    // 0x142739fab: mov rsi, r14
    rsi = v4753;

    // 0x142739fb5: mov rcx, rsi
    rcx = v4868;

    // 0x142739fbc: mov r8, rsi
    r8 = v4868;

    // 0x142739fc3: shr r8, cl
    r8 = v4883;

    // 0x142739fe7: mov rsi, r14
    rsi = v4753;

    // 0x142739ff1: mov rcx, rsi
    rcx = v4935;

    // 0x142739ff8: mov r8, rsi
    r8 = v4935;

    // 0x14273a043: mov r8, r14
    r8 = v4753;

    // 0x14273a04d: mov rcx, r8
    rcx = v5046;

    // 0x14273a054: mov r9, r8
    r9 = v5046;

    // 0x14273a07f: mov r12, rcx
    r12 = v5107;

    // 0x14273a093: mov r11, qword ptr [rbp - 0x28]
    r11 = v2963;

    // 0x14273a097: mov rdx, r11
    rdx = v5129;

    // 0x14273a09a: xor rdx, rdi
    rdx = t2;

    // 0x14273a09d: imul rdx, rdi
    rdx = t3;

    // 0x14273a0a1: mov rcx, rdx
    rcx = v5140;

    // 0x14273a0a4: shr rcx, 0x3c
    rcx = t4;

    // 0x14273a0a8: mov rsi, rdx
    rsi = v5140;

    // 0x14273a0ab: shr rsi, 0x20
    rsi = t5;

    // 0x14273a0af: shr rsi, cl
    rsi = t6;

    // 0x14273a0b2: xor rsi, rdx
    rsi = t7;

    // 0x14273a0bf: mov r9, r11
    r9 = v5129;

    // 0x14273a0c2: xor r9, r8
    r9 = t8;

    // 0x14273a0c5: imul r9, r8
    r9 = t9;

    // 0x14273a0c9: mov rcx, r9
    rcx = v5187;

    // 0x14273a0cc: shr rcx, 0x3c
    rcx = t10;

    // 0x14273a0d0: mov rdx, r9
    rdx = v5187;

    // 0x14273a0d3: shr rdx, 0x20
    rdx = t11;

    // 0x14273a0d7: shr rdx, cl
    rdx = t12;

    // 0x14273a0da: imul rsi, rdi
    rsi = t13;

    // 0x14273a0de: xor rdx, r9
    rdx = t14;

    // 0x14273a0e1: imul rdx, r8
    rdx = t15;

    // 0x14273a0e5: xor rsi, rdx
    rsi = t16;

    // 0x14273a0f2: mov r8, r11
    r8 = v5129;

    // 0x14273a0f5: xor r8, rdi
    r8 = t17;

    // 0x14273a0f8: imul r8, rdi
    r8 = t18;

    // 0x14273a0fc: mov rcx, r8
    rcx = v5249;

    // 0x14273a0ff: shr rcx, 0x3c
    rcx = t19;

    // 0x14273a103: mov r9, r8
    r9 = v5249;

    // 0x14273a106: shr r9, 0x20
    r9 = t20;

    // 0x14273a10a: shr r9, cl
    r9 = t21;

    // 0x14273a117: xor rcx, rsi
    rcx = t22;

    // 0x14273a11a: xor r9, r8
    r9 = t23;

    // 0x14273a11d: imul r9, rdi
    r9 = t24;

    // 0x14273a121: xor r9, rdx
    r9 = t25;

    // 0x14273a12e: xor rdi, r9
    rdi = t26;

    // 0x14273a135: mov r12, r13
    r12 = v4669;

    // 0x14273a148: sub rsi, rax
    rsi = v5329;

    // 0x14273a153: imul rsi, r8
    rsi = v5331;

    // 0x14273a157: or rdi, rcx
    rdi = t27;

    // 0x14273a15a: sete dil
    rdi = t28;

    // 0x14273a168: mov r9, r11
    r9 = v5129;

    // 0x14273a16b: xor r9, r8
    r9 = t29;

    // 0x14273a16e: imul r9, r8
    r9 = t30;

    // 0x14273a172: mov rcx, r9
    rcx = v5376;

    // 0x14273a175: shr rcx, 0x3c
    rcx = t31;

    // 0x14273a179: mov r10, r9
    r10 = v5376;

    // 0x14273a17c: shr r10, 0x20
    r10 = t32;

    // 0x14273a180: shr r10, cl
    r10 = t33;

    // 0x14273a183: and dil, r12b
    rdi = t34;

    // 0x14273a186: xor r10, r9
    r10 = t35;

    // 0x14273a189: imul r10, r8
    r10 = t36;

    // 0x14273a18d: xor r10, rdx
    r10 = t37;

    // 0x14273a1a0: sete r8b
    r8 = t38;

    // 0x14273a1a4: mov r10, r8
    r10 = v5447;

    // 0x14273a1b1: mov r9, r11
    r9 = v5129;

    // 0x14273a1b4: xor r9, r8
    r9 = t39;

    // 0x14273a1b7: imul r9, r8
    r9 = t40;

    // 0x14273a1bb: mov rcx, r9
    rcx = v5462;

    // 0x14273a1be: shr rcx, 0x3c
    rcx = t41;

    // 0x14273a1c2: mov r12, r9
    r12 = v5462;

    // 0x14273a1c5: shr r12, 0x20
    r12 = t42;

    // 0x14273a1c9: shr r12, cl
    r12 = t43;

    // 0x14273a1cc: movzx ecx, dil
    rcx = t44;

    // 0x14273a1d0: and r10d, ecx
    r10 = t45;

    // 0x14273a1d7: xor r12, r9
    r12 = t46;

    // 0x14273a1da: imul r12, r8
    r12 = t47;

    // 0x14273a1de: xor r12, rdx
    r12 = t48;

    // 0x14273a1e8: add rsi, rax
    rsi = v5352;

    // 0x14273a1eb: mov rax, r12
    rax = v5525;

    // 0x14273a1ee: sub rax, rsi
    rax = t49;

    // 0x14273a1fb: add r13, rax
    r13 = t50;

    // 0x14273a1fe: imul r13, r10
    r13 = t51;

    // 0x14273a202: add r13, rsi
    r13 = t52;

    // 0x14273a20f: mov rdi, r15
    rdi = v4285;

    // 0x14273a212: xor rdi, rsi
    rdi = v5583;

    // 0x14273a219: mov rcx, rdi
    rcx = v5594;

    // 0x14273a220: mov rdx, rdi
    rdx = v5594;

    // 0x14273a234: mov r9, r15
    r9 = v4285;

    // 0x14273a237: xor r9, r8
    r9 = v5623;

    // 0x14273a23e: mov rcx, r9
    rcx = v5634;

    // 0x14273a245: mov rax, r9
    rax = v5634;

    // 0x14273a277: mov rsi, r15
    rsi = v4285;

    // 0x14273a27a: xor rsi, rdx
    rsi = v5701;

    // 0x14273a281: mov rcx, rsi
    rcx = v5712;

    // 0x14273a288: mov r8, rsi
    r8 = v5712;

    // 0x14273a2ab: mov r10, qword ptr [rbp - 0x30]
    r10 = v2846;

    // 0x14273a2bc: sub rsi, r13
    rsi = t53;

    // 0x14273a2da: mov r8, r15
    r8 = v4285;

    // 0x14273a2dd: xor r8, rdi
    r8 = v5815;

    // 0x14273a2e4: mov rcx, r8
    rcx = v5826;

    // 0x14273a2eb: mov r9, r8
    r9 = v5826;

    // 0x14273a320: mov r8, r15
    r8 = v4285;

    // 0x14273a323: xor r8, rdi
    r8 = v5899;

    // 0x14273a32a: mov rcx, r8
    rcx = v5910;

    // 0x14273a331: mov rbx, r8
    rbx = v5910;

    // 0x14273a34f: mov rdi, rbx
    rdi = v5959;

    // 0x14273a352: sub rdi, r13
    rdi = t54;

    // 0x14273a355: sub rdi, rsi
    rdi = v5979;

    // 0x14273a362: mov r9, r11
    r9 = v5129;

    // 0x14273a365: xor r9, r8
    r9 = t55;

    // 0x14273a368: imul r9, r8
    r9 = t56;

    // 0x14273a36c: mov rcx, r9
    rcx = v6006;

    // 0x14273a36f: shr rcx, 0x3c
    rcx = t57;

    // 0x14273a373: mov rax, r9
    rax = v6006;

    // 0x14273a376: shr rax, 0x20
    rax = t58;

    // 0x14273a37a: shr rax, cl
    rax = t59;

    // 0x14273a387: add rdx, rdi
    rdx = t60;

    // 0x14273a38a: xor rax, r9
    rax = t61;

    // 0x14273a38d: imul rax, r8
    rax = t62;

    // 0x14273a39b: mov r8, r11
    r8 = v5129;

    // 0x14273a39e: xor r8, rdi
    r8 = t63;

    // 0x14273a3a1: imul r8, rdi
    r8 = t64;

    // 0x14273a3a5: mov rcx, r8
    rcx = v6067;

    // 0x14273a3a8: shr rcx, 0x3c
    rcx = t65;

    // 0x14273a3ac: mov r9, r8
    r9 = v6067;

    // 0x14273a3af: shr r9, 0x20
    r9 = t66;

    // 0x14273a3b3: shr r9, cl
    r9 = t67;

    // 0x14273a3b6: xor r9, r8
    r9 = t68;

    // 0x14273a3b9: imul r9, rdi
    r9 = t69;

    // 0x14273a3c8: xor r9, rax
    r9 = t70;

    // 0x14273a3d8: xor rdi, r9
    rdi = t71;

    // 0x14273a3db: sete r12b
    r12 = t72;

    // 0x14273a3e9: mov r10, r11
    r10 = v5129;

    // 0x14273a3ec: xor r10, r9
    r10 = t73;

    // 0x14273a3ef: imul r10, r9
    r10 = t74;

    // 0x14273a3f3: mov rcx, r10
    rcx = v6158;

    // 0x14273a3f6: shr rcx, 0x3c
    rcx = t75;

    // 0x14273a3fa: mov r8, r10
    r8 = v6158;

    // 0x14273a3fd: shr r8, 0x20
    r8 = t76;

    // 0x14273a401: shr r8, cl
    r8 = t77;

    // 0x14273a40e: mov r15, qword ptr [rbp - 8]
    r15 = v3679;

    // 0x14273a412: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4732;

    // 0x14273a41a: xor r8, r10
    r8 = t78;

    // 0x14273a41d: imul r8, r9
    r8 = t79;

    // 0x14273a421: xor r8, rax
    r8 = t80;

    // 0x14273a42e: mov r10, r11
    r10 = v5129;

    // 0x14273a431: xor r10, r9
    r10 = t81;

    // 0x14273a434: imul r10, r9
    r10 = t82;

    // 0x14273a438: mov rcx, r10
    rcx = v6233;

    // 0x14273a43b: mov r11, r10
    r11 = v6233;

    // 0x14273a43e: shr rcx, 0x3c
    rcx = t83;

    // 0x14273a442: shr r10, 0x20
    r10 = t84;

    // 0x14273a446: shr r10, cl
    r10 = t85;

    // 0x14273a453: xor rcx, r8
    rcx = t86;

    // 0x14273a45a: xor r10, r11
    r10 = t87;

    // 0x14273a45d: imul r10, r9
    r10 = t88;

    // 0x14273a461: xor r10, rax
    r10 = t89;

    // 0x14273a46e: xor r8, r10
    r8 = t90;

    // 0x14273a475: or rdi, rcx
    rdi = t91;

    // 0x14273a47a: or rdi, r8
    rdi = t92;

    // 0x14273a47d: setne al
    rax = t93;

    // 0x14273a480: mov r9, qword ptr [rbp - 0x38]
    r9 = v3117;

    // 0x14273a487: mov r11, rax
    r11 = v6345;

    // 0x14273a498: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3173;

    // 0x14273a49c: xor rdi, rax
    rdi = v6365;

    // 0x14273a4a3: mov rcx, rdi
    rcx = v6376;

    // 0x14273a4aa: mov r15, rdi
    r15 = v6376;

    // 0x14273a4b4: mov r8, qword ptr [rbp - 0x40]
    r8 = v3599;

    // 0x14273a4d1: add r10, r13
    r10 = v5575;

    // 0x14273a4d4: mov rax, r15
    rax = v6436;

    // 0x14273a4d7: sub rax, r13
    rax = t94;

    // 0x14273a4da: sub rax, rsi
    rax = v6455;

    // 0x14273a4dd: sub rax, rdx
    rax = v6463;

    // 0x14273a4ea: sub rcx, r10
    rcx = t95;

    // 0x14273a4f1: sub rax, rcx
    rax = v6471;

    // 0x14273a4fe: add rdx, rax
    rdx = t96;

    // 0x14273a501: add r10, qword ptr [rbp - 0x88]
    r10 = t97;

    // 0x14273a508: add r10, rcx
    r10 = v6511;

    // 0x14273a50f: add r10, rdx
    r10 = v6519;

    // 0x14273a512: mov rax, qword ptr [rbp - 0x10]
    rax = v2992;

    // 0x14273a516: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3031;

    // 0x14273a51d: sub rax, rcx
    rax = t98;

    // 0x14273a520: imul rax, qword ptr [rbp - 0x68]
    rax = v6543;

    // 0x14273a525: add rax, rcx
    rax = t99;

    // 0x14273a52c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2805;

    // 0x14273a530: sub rbx, rax
    rbx = t100;

    // 0x14273a533: mov r13, qword ptr [rbp - 0x18]
    r13 = v5496;

    // 0x14273a537: or r13, qword ptr [rbp - 0x50]
    r13 = v6584;

    // 0x14273a53b: or r13, r14
    r13 = v6586;

    // 0x14273a53e: imul rbx, r13
    rbx = t101;

    // 0x14273a548: mov r8, qword ptr [rbp - 0x60]
    r8 = v2926;

    // 0x14273a576: mov rcx, r8
    rcx = v6606;

    // 0x14273a583: mov rax, r8
    rax = v6606;

    // 0x14273a5b5: mov rdx, r8
    rdx = v6606;

    // 0x14273a5bc: mov r11, r8
    r11 = v6606;

    // 0x14273a610: imul rcx, qword ptr [rbp - 0x78]
    rcx = t102;

    // 0x14273a615: mov rdx, rax
    rdx = v6908;

    // 0x14273a618: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6555;

    // 0x14273a61c: sub rdx, rsi
    rdx = t103;

    // 0x14273a61f: sub rcx, rsi
    rcx = t104;

    // 0x14273a622: add rsi, rbx
    rsi = t105;

    // 0x14273a625: sub rdx, rbx
    rdx = t106;

    // 0x14273a628: sub rcx, rbx
    rcx = t107;

    // 0x14273a62b: mov r9, qword ptr [rbp - 8]
    r9 = v6345;

    // 0x14273a633: add rsi, rdx
    rsi = v6941;

    // 0x14273a636: sub rcx, rdx
    rcx = v6957;

    // 0x14273a639: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6407;

    // 0x14273a641: add rcx, rsi
    rcx = v6971;

    // 0x14273a646: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6302;

    // 0x14273a64a: or rdx, qword ptr [rbp - 0x28]
    rdx = t108;

    // 0x14273a658: lea rdx, [rsi + r10 + 0x1b093]
    rdx = t109;

    // 0x14273a664: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2673;

    // 0x14273a672: sete dil
    rdi = t110;

    // 0x14273a676: and r12d, edi
    r12 = t111;

    // 0x14273a679: or r12, qword ptr [rbp - 0xd8]
    r12 = t112;

    // 0x14273a680: or r12, rbx
    r12 = v7066;

    // 0x14273a686: imul r8, r12
    r8 = t113;

    // 0x14273a68a: add r8, rax
    r8 = t114;

    // 0x14273a691: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4650;

    // 0x14273a698: mov r12, qword ptr [rbp - 0x68]
    r12 = v5339;

    // 0x14273a69c: imul rcx, r12
    rcx = v7111;

    // 0x14273a6b5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3018;

    // 0x14273a6bc: imul r13, rdi
    r13 = t115;

    // 0x14273a6c3: mov r8, rcx
    r8 = v7119;

    // 0x14273a6c6: sub rax, r13
    rax = t116;

    // 0x14273a6d3: add rcx, rax
    rcx = t117;

    // 0x14273a6d6: add r8, r13
    r8 = t118;

    // 0x14273a6d9: mov rax, rdi
    rax = v7138;

    // 0x14273a6dc: sub rax, r13
    rax = t119;

    // 0x14273a6e3: add r8, rcx
    r8 = v7178;

    // 0x14273a6e6: sub rax, rcx
    rax = v7188;

    // 0x14273a6ed: add rax, r8
    rax = v7200;

    // 0x14273a701: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3173;

    // 0x14273a709: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3044;

    // 0x14273a710: sub rcx, rdi
    rcx = t120;

    // 0x14273a717: sub rax, rdi
    rax = t120;

    // 0x14273a71a: add rdi, rcx
    rdi = v7247;

    // 0x14273a71d: sub rax, rcx
    rax = v7261;

    // 0x14273a724: add rax, rdi
    rax = v7269;

    // 0x14273a72e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4991;

    // 0x14273a735: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5525;

    // 0x14273a73c: sub rcx, r11
    rcx = t121;

    // 0x14273a749: add rax, rcx
    rax = t122;

    // 0x14273a74c: mov r13, qword ptr [rbp - 0x18]
    r13 = v5496;

    // 0x14273a750: imul rax, r13
    rax = t123;

    // 0x14273a754: lea rdi, [r11 + rax]
    rdi = t124;

    // 0x14273a758: neg rdi
    rdi = t125;

    // 0x14273a75b: mov r8, rdi
    r8 = v7338;

    // 0x14273a75e: mov r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x14273a765: sub r8, r10
    r8 = t126;

    // 0x14273a772: add rcx, r8
    rcx = t127;

    // 0x14273a783: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5789;

    // 0x14273a78b: sub rdi, rcx
    rdi = v7338;

    // 0x14273a78e: add r8, rdi
    r8 = t128;

    // 0x14273a791: add rdi, r15
    rdi = t129;

    // 0x14273a794: mov r15, qword ptr [rbp - 0x90]
    r15 = v5941;

    // 0x14273a79f: sub rdi, r8
    rdi = v7400;

    // 0x14273a7ac: add r9, rdi
    r9 = t130;

    // 0x14273a7af: mov rdi, r11
    rdi = v7308;

    // 0x14273a7b5: add rdi, rax
    rdi = t131;

    // 0x14273a7b8: add rdi, rcx
    rdi = v7442;

    // 0x14273a7bb: add rdi, r8
    rdi = v7450;

    // 0x14273a7c8: add rax, rdi
    rax = t132;

    // 0x14273a7cf: add rax, r9
    rax = v7468;

    // 0x14273a7f7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5107;

    // 0x14273a81a: add rcx, rdi
    rcx = v7534;

    // 0x14273a81d: imul rcx, r12
    rcx = v7536;

    // 0x14273a831: imul r8, r13
    r8 = t133;

    // 0x14273a835: sub rdi, r8
    rdi = t134;

    // 0x14273a842: add r9, rdi
    r9 = t135;

    // 0x14273a849: sub rdi, r9
    rdi = v7570;

    // 0x14273a84c: add rsi, rdi
    rsi = t136;

    // 0x14273a853: sub rdi, rsi
    rdi = v7592;

    // 0x14273a860: add r10, rdi
    r10 = t137;

    // 0x14273a868: sub rdi, r10
    rdi = v7612;

    // 0x14273a875: add r11, rdi
    r11 = t138;

    // 0x14273a87c: add rax, qword ptr [rbp - 0x80]
    rax = v3005;

    // 0x14273a883: add rax, r8
    rax = t139;

    // 0x14273a886: add rax, r9
    rax = v7672;

    // 0x14273a889: add rax, rsi
    rax = v7680;

    // 0x14273a88c: add rax, r10
    rax = v7688;

    // 0x14273a88f: add rax, r11
    rax = v7696;

    // 0x14273a89c: add rcx, rax
    rcx = t140;

    // 0x14273a89f: add rcx, qword ptr [rbp - 0x10]
    rcx = t141;

    // 0x14273a8a3: mov r12, r14
    r12 = v7032;

    // 0x14273a8ad: pop rbp
    rbp = v2057;

    // 0x1404562de: mov rsp, r12
    rsp = v7730;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6993;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7092;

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
    rax = v7220;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v7289;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404562ee: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee77 = t149;
    *(uint8_t*)0x7fff001fee76 = t150;
    *(uint8_t*)0x7fff001fee75 = t151;
    *(uint8_t*)0x7fff001fee74 = t152;
    *(uint8_t*)0x7fff001fee73 = t153;
    *(uint8_t*)0x7fff001fee72 = t154;
    *(uint8_t*)0x7fff001fee71 = t155;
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
    *(uint8_t*)0x7fff001fee97 = t156;
    *(uint8_t*)0x7fff001fee96 = t157;
    *(uint8_t*)0x7fff001fee95 = t158;
    *(uint8_t*)0x7fff001fee94 = t159;
    *(uint8_t*)0x7fff001fee93 = t160;
    *(uint8_t*)0x7fff001fee92 = t161;
    *(uint8_t*)0x7fff001fee91 = t162;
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
    *(uint8_t*)0x7fff001feecf = t163;
    *(uint8_t*)0x7fff001feece = t164;
    *(uint8_t*)0x7fff001feecd = t165;
    *(uint8_t*)0x7fff001feecc = t166;
    *(uint8_t*)0x7fff001feecb = t167;
    *(uint8_t*)0x7fff001feeca = t168;
    *(uint8_t*)0x7fff001feec9 = t169;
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
    *(uint8_t*)0x7fff001fee27 = t170;
    *(uint8_t*)0x7fff001fee26 = t171;
    *(uint8_t*)0x7fff001fee25 = t172;
    *(uint8_t*)0x7fff001fee24 = t173;
    *(uint8_t*)0x7fff001fee23 = t174;
    *(uint8_t*)0x7fff001fee22 = t175;
    *(uint8_t*)0x7fff001fee21 = t176;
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
    *(uint8_t*)0x7fff001fef2f = t177;
    *(uint8_t*)0x7fff001fef2e = t178;
    *(uint8_t*)0x7fff001fef2d = t179;
    *(uint8_t*)0x7fff001fef2c = t180;
    *(uint8_t*)0x7fff001fef2b = t181;
    *(uint8_t*)0x7fff001fef2a = t182;
    *(uint8_t*)0x7fff001fef29 = t183;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t184;
    *(uint8_t*)0x7fff001fef3e = t185;
    *(uint8_t*)0x7fff001fef3d = t186;
    *(uint8_t*)0x7fff001fef3c = t187;
    *(uint8_t*)0x7fff001fef3b = t188;
    *(uint8_t*)0x7fff001fef3a = t189;
    *(uint8_t*)0x7fff001fef39 = t190;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t191;
    *(uint8_t*)0x7fff001fef46 = t192;
    *(uint8_t*)0x7fff001fef45 = t193;
    *(uint8_t*)0x7fff001fef44 = t194;
    *(uint8_t*)0x7fff001fef43 = t195;
    *(uint8_t*)0x7fff001fef42 = t196;
    *(uint8_t*)0x7fff001fef41 = t197;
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
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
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
    *(uint8_t*)0x7fff001fef97 = t205;
    *(uint8_t*)0x7fff001fef96 = t206;
    *(uint8_t*)0x7fff001fef95 = t207;
    *(uint8_t*)0x7fff001fef94 = t208;
    *(uint8_t*)0x7fff001fef93 = t209;
    *(uint8_t*)0x7fff001fef92 = t210;
    *(uint8_t*)0x7fff001fef91 = t211;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t212;
    *(uint8_t*)0x7fff001fef9e = t213;
    *(uint8_t*)0x7fff001fef9d = t214;
    *(uint8_t*)0x7fff001fef9c = t215;
    *(uint8_t*)0x7fff001fef9b = t216;
    *(uint8_t*)0x7fff001fef9a = t217;
    *(uint8_t*)0x7fff001fef99 = t218;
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
    *(uint8_t*)0x7fff001fefb7 = t219;
    *(uint8_t*)0x7fff001fefb6 = t220;
    *(uint8_t*)0x7fff001fefb5 = t221;
    *(uint8_t*)0x7fff001fefb4 = t222;
    *(uint8_t*)0x7fff001fefb3 = t223;
    *(uint8_t*)0x7fff001fefb2 = t224;
    *(uint8_t*)0x7fff001fefb1 = t225;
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

    // 0x1403b5694: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fe82c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fe82d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14273997a: push rbp
    *(uint8_t*)0x7fff001fee37 = t198;
    *(uint8_t*)0x7fff001fee36 = t199;
    *(uint8_t*)0x7fff001fee35 = t200;
    *(uint8_t*)0x7fff001fee34 = t201;
    *(uint8_t*)0x7fff001fee33 = t202;
    *(uint8_t*)0x7fff001fee32 = t203;
    *(uint8_t*)0x7fff001fee31 = t204;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142739989: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xbc;
    *(uint8_t*)0x7fff001fedae = 0x1c;
    *(uint8_t*)0x7fff001fedad = 0x4a;
    *(uint8_t*)0x7fff001fedac = 0x78;
    *(uint8_t*)0x7fff001fedab = 0xc5;
    *(uint8_t*)0x7fff001fedaa = 0xf5;
    *(uint8_t*)0x7fff001feda9 = 0xf1;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x142739995: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t226;
    *(uint8_t*)0x7fff001fedbe = t227;
    *(uint8_t*)0x7fff001fedbd = t228;
    *(uint8_t*)0x7fff001fedbc = t229;
    *(uint8_t*)0x7fff001fedbb = t230;
    *(uint8_t*)0x7fff001fedba = t231;
    *(uint8_t*)0x7fff001fedb9 = t232;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1427399bb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf819d067180ce23a;

    // 0x1427399d6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2078ec9dd77f8b1a;

    // 0x1427399e0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1427399ee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2078ec9dd77f8b19;

    // 0x142739a19: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v2926;

    // 0x142739a20: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x142739a30: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t233;
    *(uint8_t*)0x7fff001fee0e = t234;
    *(uint8_t*)0x7fff001fee0d = t235;
    *(uint8_t*)0x7fff001fee0c = t236;
    *(uint8_t*)0x7fff001fee0b = t237;
    *(uint8_t*)0x7fff001fee0a = t238;
    *(uint8_t*)0x7fff001fee09 = t239;
    *(uint64_t*)0x7fff001fee08 = v2963;

    // 0x142739a42: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
    *(uint64_t*)0x7fff001fee20 = v2992;

    // 0x142739a4e: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3005;

    // 0x142739a5a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3018;

    // 0x142739a66: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t247;
    *(uint8_t*)0x7fff001fed66 = t248;
    *(uint8_t*)0x7fff001fed65 = t249;
    *(uint8_t*)0x7fff001fed64 = t250;
    *(uint8_t*)0x7fff001fed63 = t251;
    *(uint8_t*)0x7fff001fed62 = t252;
    *(uint8_t*)0x7fff001fed61 = t253;
    *(uint64_t*)0x7fff001fed60 = v3031;

    // 0x142739a75: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t254;
    *(uint8_t*)0x7fff001fed56 = t255;
    *(uint8_t*)0x7fff001fed55 = t256;
    *(uint8_t*)0x7fff001fed54 = t257;
    *(uint8_t*)0x7fff001fed53 = t258;
    *(uint8_t*)0x7fff001fed52 = t259;
    *(uint8_t*)0x7fff001fed51 = t260;
    *(uint64_t*)0x7fff001fed50 = v3044;

    // 0x142739a86: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff03f = t240;
    *(uint8_t*)0x7fff001ff03e = t241;
    *(uint8_t*)0x7fff001ff03d = t242;
    *(uint8_t*)0x7fff001ff03c = t243;
    *(uint8_t*)0x7fff001ff03b = t244;
    *(uint8_t*)0x7fff001ff03a = t245;
    *(uint8_t*)0x7fff001ff039 = t246;
    *(uint64_t*)0x7fff001ff038 = v2992;

    // 0x142739a96: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xe11e2c04f54fc6f7;

    // 0x142739a9d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3087;

    // 0x142739ab0: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xe11e2c04f54fc6f8;

    // 0x142739aba: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3117;

    // 0x142739b03: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xa7;
    *(uint8_t*)0x7fff001fedde = 0x6b;
    *(uint8_t*)0x7fff001feddd = 0x6;
    *(uint8_t*)0x7fff001feddc = 0xdc;
    *(uint8_t*)0x7fff001feddb = 0xf8;
    *(uint8_t*)0x7fff001fedda = 0x7;
    *(uint8_t*)0x7fff001fedd9 = 0x46;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x142739b1e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3226;

    // 0x142739bc4: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3173;

    // 0x142739bf7: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x8b;
    *(uint8_t*)0x7fff001fed76 = 0x4e;
    *(uint8_t*)0x7fff001fed75 = 0xa6;
    *(uint8_t*)0x7fff001fed74 = 0x88;
    *(uint8_t*)0x7fff001fed73 = 0x1a;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0x1c;
    *(uint64_t*)0x7fff001fed70 = v3389;

    // 0x142739c4d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739c5d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3599;

    // 0x142739c8d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3679;

    // 0x142739d0e: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739d1b: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x142739d53: cmp r8, r10
    *(bytes<0>*)<sym> = v3740;

    // 0x142739d59: cmp rcx, r10
    *(bytes<0>*)<sym> = v3782;

    // 0x142739d7c: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x1eab273;

    // 0x142739daf: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739dbc: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739dcd: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xed98bf;

    // 0x142739e71: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739e77: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x630be7;

    // 0x142739eab: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739ebb: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739ecf: cmp edx, esi
    *(bytes<0>*)<sym> = 0x6189b3;

    // 0x142739ef2: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xe9;
    *(uint8_t*)0x7fff001fed86 = 0x5d;
    *(uint8_t*)0x7fff001fed85 = 0xdb;
    *(uint8_t*)0x7fff001fed84 = 0x31;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xea;
    *(uint8_t*)0x7fff001fed81 = 0xb2;
    *(uint64_t*)0x7fff001fed80 = v4259;

    // 0x142739efc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xcf;
    *(uint8_t*)0x7fff001fed7e = 0xb6;
    *(uint8_t*)0x7fff001fed7d = 0x86;
    *(uint8_t*)0x7fff001fed7c = 0x58;
    *(uint8_t*)0x7fff001fed7b = 0x33;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0x59;
    *(uint64_t*)0x7fff001fed78 = v4650;

    // 0x142739f3e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4732;

    // 0x14273a01c: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xd3;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x3;
    *(uint8_t*)0x7fff001fed8c = 0xdd;
    *(uint8_t*)0x7fff001fed8b = 0x86;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0x53;
    *(uint64_t*)0x7fff001fed88 = v4991;

    // 0x14273a072: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc6e4f933bb17d89c;

    // 0x14273a082: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5107;

    // 0x14273a14f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5339;

    // 0x14273a19d: cmp r10, rcx
    *(bytes<0>*)<sym> = t261;

    // 0x14273a1cc: movzx ecx, dil
    *(bytes<0>*)<sym> = t262;
    *(bytes<0>*)<sym> = t263;

    // 0x14273a1d0: and r10d, ecx
    *(bytes<0>*)<sym> = t264;

    // 0x14273a1d3: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t265;
    *(uint8_t*)0x7fff001fee1e = t266;
    *(uint8_t*)0x7fff001fee1d = t267;
    *(uint8_t*)0x7fff001fee1c = t268;
    *(uint8_t*)0x7fff001fee1b = t269;
    *(uint8_t*)0x7fff001fee1a = t270;
    *(uint8_t*)0x7fff001fee19 = t271;
    *(uint64_t*)0x7fff001fee18 = v5496;

    // 0x14273a1e1: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t272;
    *(uint8_t*)0x7fff001fed9e = t273;
    *(uint8_t*)0x7fff001fed9d = t274;
    *(uint8_t*)0x7fff001fed9c = t275;
    *(uint8_t*)0x7fff001fed9b = t276;
    *(uint8_t*)0x7fff001fed9a = t277;
    *(uint8_t*)0x7fff001fed99 = t278;
    *(uint64_t*)0x7fff001fed98 = v5525;

    // 0x14273a2c2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5789;

    // 0x14273a30f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf1bc0c098dc6fa3b;

    // 0x14273a34b: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0xeb;
    *(uint8_t*)0x7fff001fee06 = 0x43;
    *(uint8_t*)0x7fff001fee05 = 0x2;
    *(uint8_t*)0x7fff001fee04 = 0x2e;
    *(uint8_t*)0x7fff001fee03 = 0xd5;
    *(uint8_t*)0x7fff001fee02 = 0xbd;
    *(uint8_t*)0x7fff001fee01 = 0x6b;
    *(uint64_t*)0x7fff001fee00 = v5959;

    // 0x14273a3c1: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5941;

    // 0x14273a416: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0x61;
    *(uint8_t*)0x7fff001ff00c = 0x89;
    *(uint8_t*)0x7fff001ff00b = 0xb3;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v6191;

    // 0x14273a456: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t279;
    *(uint8_t*)0x7fff001fee0e = t280;
    *(uint8_t*)0x7fff001fee0d = t281;
    *(uint8_t*)0x7fff001fee0c = t282;
    *(uint8_t*)0x7fff001fee0b = t283;
    *(uint8_t*)0x7fff001fee0a = t284;
    *(uint8_t*)0x7fff001fee09 = t285;
    *(uint64_t*)0x7fff001fee08 = v6264;

    // 0x14273a471: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t286;
    *(uint8_t*)0x7fff001fee16 = t287;
    *(uint8_t*)0x7fff001fee15 = t288;
    *(uint8_t*)0x7fff001fee14 = t289;
    *(uint8_t*)0x7fff001fee13 = t290;
    *(uint8_t*)0x7fff001fee12 = t291;
    *(uint8_t*)0x7fff001fee11 = t292;
    *(uint64_t*)0x7fff001fee10 = v6302;

    // 0x14273a48a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6345;

    // 0x14273a4bb: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6407;

    // 0x14273a528: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
    *(uint64_t*)0x7fff001fee20 = v6555;

    // 0x14273a591: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273a598: cmp edx, edi
    *(bytes<0>*)<sym> = 0x46b249a3;

    // 0x14273a5c7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x14273a5d1: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7ffe8000;

    // 0x14273a5e2: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x1f89de39;

    // 0x14273a660: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
    *(uint64_t*)0x7fff001fee20 = v7019;

    // 0x14273a66b: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t300;
    *(uint8_t*)0x7fff001fee46 = t301;
    *(uint8_t*)0x7fff001fee45 = t302;
    *(uint8_t*)0x7fff001fee44 = t303;
    *(uint8_t*)0x7fff001fee43 = t304;
    *(uint8_t*)0x7fff001fee42 = t305;
    *(uint8_t*)0x7fff001fee41 = t306;
    *(uint64_t*)0x7fff001fee40 = v7019;

    // 0x14273a66e: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t307;
    *(uint8_t*)0x7fff001fee4e = t308;
    *(uint8_t*)0x7fff001fee4d = t309;
    *(uint8_t*)0x7fff001fee4c = t310;
    *(uint8_t*)0x7fff001fee4b = t311;
    *(uint8_t*)0x7fff001fee4a = t312;
    *(uint8_t*)0x7fff001fee49 = t313;
    *(uint64_t*)0x7fff001fee48 = v6993;

    // 0x14273a676: and r12d, edi
    *(bytes<0>*)<sym> = t314;

    // 0x14273a68d: mov qword ptr [r14 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t315;
    *(uint8_t*)0x7fff001fee8e = t316;
    *(uint8_t*)0x7fff001fee8d = t317;
    *(uint8_t*)0x7fff001fee8c = t318;
    *(uint8_t*)0x7fff001fee8b = t319;
    *(uint8_t*)0x7fff001fee8a = t320;
    *(uint8_t*)0x7fff001fee89 = t321;
    *(uint64_t*)0x7fff001fee88 = v7092;

    // 0x14273a6f0: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t322;
    *(uint8_t*)0x7fff001fef36 = t323;
    *(uint8_t*)0x7fff001fef35 = t324;
    *(uint8_t*)0x7fff001fef34 = t325;
    *(uint8_t*)0x7fff001fef33 = t326;
    *(uint8_t*)0x7fff001fef32 = t327;
    *(uint8_t*)0x7fff001fef31 = t328;
    *(uint64_t*)0x7fff001fef30 = v7220;

    // 0x14273a727: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
    *(uint64_t*)0x7fff001fefb0 = v7289;

    // 0x14273a7d2: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t336;
    *(uint8_t*)0x7fff001fefde = t337;
    *(uint8_t*)0x7fff001fefdd = t338;
    *(uint8_t*)0x7fff001fefdc = t339;
    *(uint8_t*)0x7fff001fefdb = t340;
    *(uint8_t*)0x7fff001fefda = t341;
    *(uint8_t*)0x7fff001fefd9 = t342;
    *(uint64_t*)0x7fff001fefd8 = v7480;

    // 0x14273a7e6: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x5a;
    *(uint8_t*)0x7fff001fefe6 = 0x26;
    *(uint8_t*)0x7fff001fefe5 = 0xfd;
    *(uint8_t*)0x7fff001fefe4 = 0x98;
    *(uint8_t*)0x7fff001fefe3 = 0xfc;
    *(uint8_t*)0x7fff001fefe2 = 0x19;
    *(uint8_t*)0x7fff001fefe1 = 0xcc;
    *(uint64_t*)0x7fff001fefe0 = v7501;

    // 0x1404562e1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x62;
    *(uint64_t*)0x7fff001fee38 = 0x1404562e6;

    // 0x1404562ee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x62;
    *(uint64_t*)0x7fff001feff8 = 0x1404562f2;

    // 0xb9146189b3630be7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t343;
    *(uint8_t*)0xb9146189b3630be7 = t343;

    // 0xb9146189b3630be9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t344;
    *(uint8_t*)0xb9146189b3630be7 = t344;

    // 0xb9146189b3630beb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t345;
    *(uint8_t*)0xb9146189b3630be7 = t345;

    // 0xb9146189b3630bed: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t346;
    *(uint8_t*)0xb9146189b3630be7 = t346;

    // 0xb9146189b3630bef: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t347;
    *(uint8_t*)0xb9146189b3630be7 = t347;

    // 0xb9146189b3630bf1: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t348;
    *(uint8_t*)0xb9146189b3630be7 = t348;

    // 0xb9146189b3630bf3: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t349;
    *(uint8_t*)0xb9146189b3630be7 = t349;

    // 0xb9146189b3630bf5: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t350;
    *(uint8_t*)0xb9146189b3630be7 = t350;

    // 0xb9146189b3630bf7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t351;
    *(uint8_t*)0xb9146189b3630be7 = t351;

    // 0xb9146189b3630bf9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t352;
    *(uint8_t*)0xb9146189b3630be7 = t352;

    // 0xb9146189b3630bfb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t353;
    *(uint8_t*)0xb9146189b3630be7 = t353;

    // 0xb9146189b3630bfd: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t354;
    *(uint8_t*)0xb9146189b3630be7 = t354;

    // 0xb9146189b3630bff: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t355;
    *(uint8_t*)0xb9146189b3630be7 = t355;

    // 0xb9146189b3630c01: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t356;
    *(uint8_t*)0xb9146189b3630be7 = t356;

    // 0xb9146189b3630c03: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t357;
    *(uint8_t*)0xb9146189b3630be7 = t357;

    // 0xb9146189b3630c05: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t358;
    *(uint8_t*)0xb9146189b3630be7 = t358;

    // 0xb9146189b3630c07: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t359;
    *(uint8_t*)0xb9146189b3630be7 = t359;

    // 0xb9146189b3630c09: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t360;
    *(uint8_t*)0xb9146189b3630be7 = t360;

    // 0xb9146189b3630c0b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t361;
    *(uint8_t*)0xb9146189b3630be7 = t361;

    // 0xb9146189b3630c0d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t362;
    *(uint8_t*)0xb9146189b3630be7 = t362;

    // 0xb9146189b3630c0f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t363;
    *(uint8_t*)0xb9146189b3630be7 = t363;

    // 0xb9146189b3630c11: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t364;
    *(uint8_t*)0xb9146189b3630be7 = t364;

    // 0xb9146189b3630c13: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t365;
    *(uint8_t*)0xb9146189b3630be7 = t365;

    // 0xb9146189b3630c15: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t366;
    *(uint8_t*)0xb9146189b3630be7 = t366;

    // 0xb9146189b3630c17: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t367;
    *(uint8_t*)0xb9146189b3630be7 = t367;

    // 0xb9146189b3630c19: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t368;
    *(uint8_t*)0xb9146189b3630be7 = t368;

    // 0xb9146189b3630c1b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t369;
    *(uint8_t*)0xb9146189b3630be7 = t369;

    // 0xb9146189b3630c1d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t370;
    *(uint8_t*)0xb9146189b3630be7 = t370;

    // 0xb9146189b3630c1f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t371;
    *(uint8_t*)0xb9146189b3630be7 = t371;

    // 0xb9146189b3630c21: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t372;
    *(uint8_t*)0xb9146189b3630be7 = t372;

    // 0xb9146189b3630c23: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t373;
    *(uint8_t*)0xb9146189b3630be7 = t373;

    // 0xb9146189b3630c25: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t374;
    *(uint8_t*)0xb9146189b3630be7 = t374;

    // 0xb9146189b3630c27: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t375;
    *(uint8_t*)0xb9146189b3630be7 = t375;

    // 0xb9146189b3630c29: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t376;
    *(uint8_t*)0xb9146189b3630be7 = t376;

    // 0xb9146189b3630c2b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t377;
    *(uint8_t*)0xb9146189b3630be7 = t377;

    // 0xb9146189b3630c2d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t378;
    *(uint8_t*)0xb9146189b3630be7 = t378;

    // 0xb9146189b3630c2f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t379;
    *(uint8_t*)0xb9146189b3630be7 = t379;

    // 0xb9146189b3630c31: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t380;
    *(uint8_t*)0xb9146189b3630be7 = t380;

    // 0xb9146189b3630c33: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t381;
    *(uint8_t*)0xb9146189b3630be7 = t381;

    // 0xb9146189b3630c35: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t382;
    *(uint8_t*)0xb9146189b3630be7 = t382;

    // 0xb9146189b3630c37: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t383;
    *(uint8_t*)0xb9146189b3630be7 = t383;

    // 0xb9146189b3630c39: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t384;
    *(uint8_t*)0xb9146189b3630be7 = t384;

    // 0xb9146189b3630c3b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t385;
    *(uint8_t*)0xb9146189b3630be7 = t385;
```
