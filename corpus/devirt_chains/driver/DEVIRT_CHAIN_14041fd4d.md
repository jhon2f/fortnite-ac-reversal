# Devirtualized pseudocode — chain driver_14041fd4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041fd4d` |
| seed | `0xd8ec3f59d715776d` |
| insns_emulated | `976` |
| expected_insns | `789` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 881 |
| raw mem_writes | 1160 |
| stmts after lifting | 2041 |
| constant-only writes before fold | 1263 |
| constant-only writes after fold  | 1263 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 693 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v4901 ^ v4897)
    t2 = (v4903 * v4897)
    t3 = (v4914 >> 0x3c)
    t4 = (v4923 >> 0x20)
    t5 = (v4925 >> (zext<64>(extract<7:0>(v4916)) & 0x3f))
    t6 = (v4941 ^ v4939)
    t7 = (v4945 * v4939)
    t8 = (v4956 >> 0x3c)
    t9 = (v4965 >> 0x20)
   t10 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t11 = (v4932 ^ v4910)
   t12 = (v4981 * v4897)
   t13 = (v4974 ^ v4952)
   t14 = (v4992 * v4939)
   t15 = (v4988 ^ v4999)
   t16 = (v5010 ^ v5003)
   t17 = (v5021 ^ v5019)
   t18 = (v5023 * v5019)
   t19 = (v5034 >> 0x3c)
   t20 = (v5043 >> 0x20)
   t21 = (v5045 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
   t22 = (v5052 ^ v5030)
   t23 = (v5059 * v5019)
   t24 = (v5066 ^ v4999)
   t25 = (v5077 ^ v5070)
   t26 = (v5079 | v5012)
   t27 = concat(0x0, ((v5129 == 1) ? 0x1 : 0x0))
   t28 = (v5135 ^ v5133)
   t29 = (v5137 * v5133)
   t30 = (v5148 >> 0x3c)
   t31 = (v5157 >> 0x20)
   t32 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t33 = (v5166 ^ v5144)
   t34 = (v5173 * v5133)
   t35 = concat(0x0, (((v5129 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v5180 ^ v4999)
   t37 = concat(0x0, ((v5206 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5213)
   t39 = zext<?>(v5216)
   t40 = (v5239 ^ v5237)
   t41 = (v5241 * v5237)
   t42 = (v5252 >> 0x3c)
   t43 = (v5261 >> 0x20)
   t44 = (v5263 >> (zext<64>(extract<7:0>(v5254)) & 0x3f))
   t45 = (v5270 ^ v5248)
   t46 = (v5277 * v5237)
   t47 = (v5284 ^ v4999)
   t48 = (v4889 + v5288)
   t49 = (v5295 - v5120)
   t50 = (v5305 + v5297)
   t51 = (v5307 * v5224)
   t52 = (v5120 + v5315)
   t53 = (v4887 + v5319)
   t54 = (v5329 - v5319)
   t55 = (v5343 ^ v5339)
   t56 = (v5345 * v5339)
   t57 = (v5356 >> 0x3c)
   t58 = (v5365 >> 0x20)
   t59 = (v5367 >> (zext<64>(extract<7:0>(v5358)) & 0x3f))
   t60 = (v5383 ^ v5381)
   t61 = (v5387 * v5381)
   t62 = (v5398 >> 0x3c)
   t63 = (v5407 >> 0x20)
   t64 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
   t65 = (v5374 ^ v5352)
   t66 = (v5423 * v5339)
   t67 = (v5416 ^ v5394)
   t68 = (v5434 * v5381)
   t69 = (v5441 ^ v5430)
   t70 = (v5452 ^ v5445)
   t71 = (v5463 ^ v5461)
   t72 = (v5465 * v5461)
   t73 = (v5476 >> 0x3c)
   t74 = (v5485 >> 0x20)
   t75 = (v5487 >> (zext<64>(extract<7:0>(v5478)) & 0x3f))
   t76 = (v5494 ^ v5472)
   t77 = (v5501 * v5461)
   t78 = (v5508 ^ v5430)
   t79 = (v5519 ^ v5512)
   t80 = (v5530 ^ v5528)
   t81 = (v5532 * v5528)
   t82 = (v5543 >> 0x3c)
   t83 = (v5552 >> 0x20)
   t84 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
   t85 = (v5521 | v5454)
   t86 = (v5561 ^ v5539)
   t87 = (v5575 * v5528)
   t88 = (v5582 ^ v5430)
   t89 = (v5593 ^ v5586)
   t90 = (v5632 + v5628)
   t91 = (v5595 | v5568)
   t92 = concat(0x0, ((v5654 == 0) ? 0x1 : 0x0))
   t93 = zext<?>(v5674)
   t94 = (v5748 - v5315)
   t95 = (v5756 - v5628)
   t96 = (v5772 + v5764)
   t97 = (v5774 * v5675)
   t98 = (v5782 + v5634)
   t99 = (v5813 - v5815)
  t100 = (v5817 * v5675)
  t101 = (v5825 + v5815)
  t102 = (v5846 - v5848)
  t103 = (v5850 + v5839)
  t104 = (v5866 + v5858)
  t105 = (v5868 * v5675)
  t106 = (v5876 + v5848)
  t107 = (v5890 - v5897)
  t108 = (v5907 + v5899)
  t109 = (v5909 * v5675)
  t110 = (v5917 + v5897)
  t111 = (v6110 + v5288)
  t112 = (v6128 - v6138)
  t113 = (v6150 + v6142)
  t114 = (v6152 * v6160)
  t115 = (v6160 | v6136)
  t116 = (v6223 * v6166)
  t117 = (v6265 * v6166)
  t118 = (v6166 | v6277)
  t119 = (v6279 | v5675)
  t120 = (v6295 * v5988)
  t121 = (v6325 - v6327)
  t122 = (v6329 * v5675)
  t123 = (v6337 + v6327)
  t124 = (v6362 - v6245)
  t125 = (v6370 + v6245)
  t126 = (v6394 + v6386)
  t127 = (v6396 + v6404)
  t128 = (v6437 + v6162)
  t129 = (v6515 - v6273)
  t130 = (v6517 - v6525)
  t131 = (v6539 + v6537)
  t132 = (v6541 * v5675)
  t133 = (v6553 + v6273)
  t134 = (v6561 + v6525)
  t135 = (v6569 + v6549)
  t136 = (v6577 + v5786)
  t137 = (v6585 + v6478)
  t138 = (v6593 + 0x1a1e9)
  t139 = extract<63:56>(v2048)
  t140 = extract<55:48>(v2048)
  t141 = extract<47:40>(v2048)
  t142 = extract<39:32>(v2048)
  t143 = extract<31:24>(v2048)
  t144 = extract<23:16>(v2048)
  t145 = extract<15:8>(v2048)
  t146 = extract<63:56>(v2050)
  t147 = extract<55:48>(v2050)
  t148 = extract<47:40>(v2050)
  t149 = extract<39:32>(v2050)
  t150 = extract<31:24>(v2050)
  t151 = extract<23:16>(v2050)
  t152 = extract<15:8>(v2050)
  t153 = extract<63:56>(v2054)
  t154 = extract<55:48>(v2054)
  t155 = extract<47:40>(v2054)
  t156 = extract<39:32>(v2054)
  t157 = extract<31:24>(v2054)
  t158 = extract<23:16>(v2054)
  t159 = extract<15:8>(v2054)
  t160 = extract<63:56>(v2058)
  t161 = extract<55:48>(v2058)
  t162 = extract<47:40>(v2058)
  t163 = extract<39:32>(v2058)
  t164 = extract<31:24>(v2058)
  t165 = extract<23:16>(v2058)
  t166 = extract<15:8>(v2058)
  t167 = extract<63:56>(v2056)
  t168 = extract<55:48>(v2056)
  t169 = extract<47:40>(v2056)
  t170 = extract<39:32>(v2056)
  t171 = extract<31:24>(v2056)
  t172 = extract<23:16>(v2056)
  t173 = extract<15:8>(v2056)
  t174 = extract<63:56>(v2051)
  t175 = extract<55:48>(v2051)
  t176 = extract<47:40>(v2051)
  t177 = extract<39:32>(v2051)
  t178 = extract<31:24>(v2051)
  t179 = extract<23:16>(v2051)
  t180 = extract<15:8>(v2051)
  t181 = extract<63:56>(v2053)
  t182 = extract<55:48>(v2053)
  t183 = extract<47:40>(v2053)
  t184 = extract<39:32>(v2053)
  t185 = extract<31:24>(v2053)
  t186 = extract<23:16>(v2053)
  t187 = extract<15:8>(v2053)
  t188 = extract<63:56>(v2055)
  t189 = extract<55:48>(v2055)
  t190 = extract<47:40>(v2055)
  t191 = extract<39:32>(v2055)
  t192 = extract<31:24>(v2055)
  t193 = extract<23:16>(v2055)
  t194 = extract<15:8>(v2055)
  t195 = extract<63:56>(v2057)
  t196 = extract<55:48>(v2057)
  t197 = extract<47:40>(v2057)
  t198 = extract<39:32>(v2057)
  t199 = extract<31:24>(v2057)
  t200 = extract<23:16>(v2057)
  t201 = extract<15:8>(v2057)
  t202 = extract<63:56>(v2403)
  t203 = extract<55:48>(v2403)
  t204 = extract<47:40>(v2403)
  t205 = extract<39:32>(v2403)
  t206 = extract<31:24>(v2403)
  t207 = extract<23:16>(v2403)
  t208 = extract<15:8>(v2403)
  t209 = extract<63:56>(v2059)
  t210 = extract<55:48>(v2059)
  t211 = extract<47:40>(v2059)
  t212 = extract<39:32>(v2059)
  t213 = extract<31:24>(v2059)
  t214 = extract<23:16>(v2059)
  t215 = extract<15:8>(v2059)
  t216 = extract<63:56>(v2049)
  t217 = extract<55:48>(v2049)
  t218 = extract<47:40>(v2049)
  t219 = extract<39:32>(v2049)
  t220 = extract<31:24>(v2049)
  t221 = extract<23:16>(v2049)
  t222 = extract<15:8>(v2049)
  t223 = extract<63:56>(v3299)
  t224 = extract<55:48>(v3299)
  t225 = extract<47:40>(v3299)
  t226 = extract<39:32>(v3299)
  t227 = extract<31:24>(v3299)
  t228 = extract<23:16>(v3299)
  t229 = extract<15:8>(v3299)
  t230 = extract<63:56>(v3312)
  t231 = extract<55:48>(v3312)
  t232 = extract<47:40>(v3312)
  t233 = extract<39:32>(v3312)
  t234 = extract<31:24>(v3312)
  t235 = extract<23:16>(v3312)
  t236 = extract<15:8>(v3312)
  t237 = extract<63:56>(v3325)
  t238 = extract<55:48>(v3325)
  t239 = extract<47:40>(v3325)
  t240 = extract<39:32>(v3325)
  t241 = extract<31:24>(v3325)
  t242 = extract<23:16>(v3325)
  t243 = extract<15:8>(v3325)
  t244 = extract<63:56>(v3351)
  t245 = extract<55:48>(v3351)
  t246 = extract<47:40>(v3351)
  t247 = extract<39:32>(v3351)
  t248 = extract<31:24>(v3351)
  t249 = extract<23:16>(v3351)
  t250 = extract<15:8>(v3351)
  t251 = extract<63:56>(v3364)
  t252 = extract<55:48>(v3364)
  t253 = extract<47:40>(v3364)
  t254 = extract<39:32>(v3364)
  t255 = extract<31:24>(v3364)
  t256 = extract<23:16>(v3364)
  t257 = extract<15:8>(v3364)
  t258 = extract<63:56>(v3377)
  t259 = extract<55:48>(v3377)
  t260 = extract<47:40>(v3377)
  t261 = extract<39:32>(v3377)
  t262 = extract<31:24>(v3377)
  t263 = extract<23:16>(v3377)
  t264 = extract<15:8>(v3377)
  t265 = (v5191 - v5198)
  t266 = (((v5129 == 1) ? 0x1 : 0x0) & 0x1)
  t267 = zext<?>(v5212)
  t268 = (extract<31:0>(v5210) & v5213)
  t269 = extract<63:56>(v5217)
  t270 = extract<55:48>(v5217)
  t271 = extract<47:40>(v5217)
  t272 = extract<39:32>(v5217)
  t273 = extract<31:24>(v5216)
  t274 = extract<23:16>(v5216)
  t275 = extract<15:8>(v5216)
  t276 = (extract<31:0>(v5656) & 0x1)
  t277 = extract<63:56>(v5786)
  t278 = extract<55:48>(v5786)
  t279 = extract<47:40>(v5786)
  t280 = extract<39:32>(v5786)
  t281 = extract<31:24>(v5786)
  t282 = extract<23:16>(v5786)
  t283 = extract<15:8>(v5786)
  t284 = extract<63:56>(v5988)
  t285 = extract<55:48>(v5988)
  t286 = extract<47:40>(v5988)
  t287 = extract<39:32>(v5988)
  t288 = extract<31:24>(v5988)
  t289 = extract<23:16>(v5988)
  t290 = extract<15:8>(v5988)
  t291 = extract<63:56>(v5829)
  t292 = extract<55:48>(v5829)
  t293 = extract<47:40>(v5829)
  t294 = extract<39:32>(v5829)
  t295 = extract<31:24>(v5829)
  t296 = extract<23:16>(v5829)
  t297 = extract<15:8>(v5829)
  t298 = extract<63:56>(v5880)
  t299 = extract<55:48>(v5880)
  t300 = extract<47:40>(v5880)
  t301 = extract<39:32>(v5880)
  t302 = extract<31:24>(v5880)
  t303 = extract<23:16>(v5880)
  t304 = extract<15:8>(v5880)
  t305 = extract<63:56>(v5921)
  t306 = extract<55:48>(v5921)
  t307 = extract<47:40>(v5921)
  t308 = extract<39:32>(v5921)
  t309 = extract<31:24>(v5921)
  t310 = extract<23:16>(v5921)
  t311 = extract<15:8>(v5921)
  t312 = extract<63:56>(v6306)
  t313 = extract<55:48>(v6306)
  t314 = extract<47:40>(v6306)
  t315 = extract<39:32>(v6306)
  t316 = extract<31:24>(v6306)
  t317 = extract<23:16>(v6306)
  t318 = extract<15:8>(v6306)
  t319 = extract<63:56>(v6341)
  t320 = extract<55:48>(v6341)
  t321 = extract<47:40>(v6341)
  t322 = extract<39:32>(v6341)
  t323 = extract<31:24>(v6341)
  t324 = extract<23:16>(v6341)
  t325 = extract<15:8>(v6341)
  t326 = extract<63:56>(v6408)
  t327 = extract<55:48>(v6408)
  t328 = extract<47:40>(v6408)
  t329 = extract<39:32>(v6408)
  t330 = extract<31:24>(v6408)
  t331 = extract<23:16>(v6408)
  t332 = extract<15:8>(v6408)
  t333 = extract<63:56>(v6445)
  t334 = extract<55:48>(v6445)
  t335 = extract<47:40>(v6445)
  t336 = extract<39:32>(v6445)
  t337 = extract<31:24>(v6445)
  t338 = extract<23:16>(v6445)
  t339 = extract<15:8>(v6445)
  t340 = extract<63:56>(v6673)
  t341 = extract<55:48>(v6673)
  t342 = extract<47:40>(v6673)
  t343 = extract<39:32>(v6673)
  t344 = extract<31:24>(v6673)
  t345 = extract<23:16>(v6673)
  t346 = extract<15:8>(v6673)
  t347 = extract<63:56>(v6649)
  t348 = extract<55:48>(v6649)
  t349 = extract<47:40>(v6649)
  t350 = extract<39:32>(v6649)
  t351 = extract<31:24>(v6649)
  t352 = extract<23:16>(v6649)
  t353 = extract<15:8>(v6649)
  t354 = extract<63:56>(v6671)
  t355 = extract<55:48>(v6671)
  t356 = extract<47:40>(v6671)
  t357 = extract<39:32>(v6671)
  t358 = extract<31:24>(v6671)
  t359 = extract<23:16>(v6671)
  t360 = extract<15:8>(v6671)
  t361 = extract<63:56>(v6657)
  t362 = extract<55:48>(v6657)
  t363 = extract<47:40>(v6657)
  t364 = extract<39:32>(v6657)
  t365 = extract<31:24>(v6657)
  t366 = extract<23:16>(v6657)
  t367 = extract<15:8>(v6657)
  t368 = extract<63:56>(v6689)
  t369 = extract<55:48>(v6689)
  t370 = extract<47:40>(v6689)
  t371 = extract<39:32>(v6689)
  t372 = extract<31:24>(v6689)
  t373 = extract<23:16>(v6689)
  t374 = extract<15:8>(v6689)
  t375 = extract<63:56>(v6679)
  t376 = extract<55:48>(v6679)
  t377 = extract<47:40>(v6679)
  t378 = extract<39:32>(v6679)
  t379 = extract<31:24>(v6679)
  t380 = extract<23:16>(v6679)
  t381 = extract<15:8>(v6679)
  t382 = extract<63:56>(v6687)
  t383 = extract<55:48>(v6687)
  t384 = extract<47:40>(v6687)
  t385 = extract<39:32>(v6687)
  t386 = extract<31:24>(v6687)
  t387 = extract<23:16>(v6687)
  t388 = extract<15:8>(v6687)
  t389 = extract<63:56>(v6693)
  t390 = extract<55:48>(v6693)
  t391 = extract<47:40>(v6693)
  t392 = extract<39:32>(v6693)
  t393 = extract<31:24>(v6693)
  t394 = extract<23:16>(v6693)
  t395 = extract<15:8>(v6693)
  t396 = extract<63:56>(v6821)
  t397 = extract<55:48>(v6821)
  t398 = extract<47:40>(v6821)
  t399 = extract<39:32>(v6821)
  t400 = extract<31:24>(v6821)
  t401 = extract<23:16>(v6821)
  t402 = extract<15:8>(v6821)
  t403 = extract<63:56>(v6819)
  t404 = extract<55:48>(v6819)
  t405 = extract<47:40>(v6819)
  t406 = extract<39:32>(v6819)
  t407 = extract<31:24>(v6819)
  t408 = extract<23:16>(v6819)
  t409 = extract<15:8>(v6819)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414aa091: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14103fa7d: mov rbp, rsp
    rbp = v2770;

    // 0x14103fa87: mov rdi, r12
    rdi = v2673;

    // 0x14103fa8a: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14103fa96: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14103faa2: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14103faf1: mov rsi, rcx
    rsi = v2889;

    // 0x14103faf4: mov rbx, rcx
    rbx = v2889;

    // 0x14103faf7: xor rsi, rdx
    rsi = v2891;

    // 0x14103fafe: mov rcx, rsi
    rcx = v2904;

    // 0x14103fb05: mov r10, rsi
    r10 = v2904;

    // 0x14103fb1c: mov rsi, rbx
    rsi = v2895;

    // 0x14103fb1f: mov r14, rbx
    r14 = v2895;

    // 0x14103fb22: xor rsi, r11
    rsi = v2940;

    // 0x14103fb29: mov rcx, rsi
    rcx = v2953;

    // 0x14103fb30: mov rax, rsi
    rax = v2953;

    // 0x14103fb72: mov r11, r14
    r11 = v2944;

    // 0x14103fb75: mov rdx, r14
    rdx = v2944;

    // 0x14103fb7f: xor r11, r10
    r11 = v3035;

    // 0x14103fb86: mov rcx, r11
    rcx = v3059;

    // 0x14103fb8d: mov r14, r11
    r14 = v3059;

    // 0x14103fbcf: xor rdx, r10
    rdx = v3147;

    // 0x14103fbd6: mov rcx, rdx
    rcx = v3156;

    // 0x14103fbdd: mov rbx, rdx
    rbx = v3156;

    // 0x14103fc25: imul r9, rcx
    r9 = v2881;

    // 0x14103fc2c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2839;

    // 0x14103fc30: imul r9, rdx
    r9 = v3261;

    // 0x14103fc3b: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x14103fc42: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x14103fc4d: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x14103fc58: mov r11, qword ptr [rdi + 0x88]
    r11 = v2058;

    // 0x14103fc66: mov rbx, qword ptr [rdi + 0xc0]
    rbx = v2390;

    // 0x14103fc71: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x14103fc7c: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x14103fc87: mov r11, qword ptr [rdi + 0x170]
    r11 = v2049;

    // 0x14103fcd0: imul r10, rcx
    r10 = v3420;

    // 0x14103fcd7: mov rdi, rdx
    rdi = v3269;

    // 0x14103fcda: imul r10, rdx
    r10 = v3451;

    // 0x14103fd06: imul r10, rcx
    r10 = v3506;

    // 0x14103fd0d: imul r10, rdx
    r10 = v3518;

    // 0x14103fd32: imul r10, rcx
    r10 = v3560;

    // 0x14103fd39: imul r10, rdx
    r10 = v3572;

    // 0x14103fd5d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2794;

    // 0x14103fdc8: imul r8, rcx
    r8 = v3707;

    // 0x14103fddf: imul r11, rcx
    r11 = v3719;

    // 0x14103fdf2: mov rax, rdi
    rax = v3459;

    // 0x14103fdf5: imul r10, rdi
    r10 = v3762;

    // 0x14103fe36: imul r10, rax
    r10 = v3836;

    // 0x14103fe4a: mov r10, r12
    r10 = v3619;

    // 0x14103fe5d: imul r11, rcx
    r11 = v3887;

    // 0x14103fe84: imul r10, rcx
    r10 = v3934;

    // 0x14103fe9f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2807;

    // 0x14103fea3: mov r11, rsi
    r11 = v3975;

    // 0x14103fea6: xor r11, rax
    r11 = v3973;

    // 0x14103fead: mov rcx, r11
    rcx = v3986;

    // 0x14103feb4: mov r10, r11
    r10 = v3986;

    // 0x14103fec8: mov r14, rsi
    r14 = v3975;

    // 0x14103fecb: mov r13, rsi
    r13 = v3975;

    // 0x14103fece: xor r14, rbx
    r14 = v4015;

    // 0x14103fed5: mov rcx, r14
    rcx = v4028;

    // 0x14103fedc: mov rsi, r14
    rsi = v4028;

    // 0x14103ff0e: mov r11, r13
    r11 = v4019;

    // 0x14103ff11: xor r11, r10
    r11 = v4096;

    // 0x14103ff18: mov rcx, r11
    rcx = v4107;

    // 0x14103ff1f: mov rbx, r11
    rbx = v4107;

    // 0x14103ff4a: mov rbx, r13
    rbx = v4019;

    // 0x14103ff4d: xor rbx, r11
    rbx = v4163;

    // 0x14103ff54: mov rcx, rbx
    rcx = v4174;

    // 0x14103ff5b: mov r14, rbx
    r14 = v4174;

    // 0x14103ff8e: mov r11, r13
    r11 = v4019;

    // 0x14103ff91: xor r11, r10
    r11 = v4246;

    // 0x14103ff98: mov rcx, r11
    rcx = v4257;

    // 0x14103ff9f: mov r12, r11
    r12 = v4257;

    // 0x14103fff0: mov r8, r10
    r8 = v4336;

    // 0x14103fff3: xor r8, rdi
    r8 = v4347;

    // 0x14103fffa: mov rcx, r8
    rcx = v4358;

    // 0x141040001: mov rsi, r8
    rsi = v4358;

    // 0x141040020: mov r8, r10
    r8 = v4336;

    // 0x141040023: xor r8, rdi
    r8 = v4402;

    // 0x14104002a: mov rcx, r8
    rcx = v4413;

    // 0x141040031: mov rax, r8
    rax = v4413;

    // 0x141040052: mov rbx, rcx
    rbx = v4462;

    // 0x141040066: mov rdi, r10
    rdi = v4336;

    // 0x141040069: xor rdi, rsi
    rdi = v4482;

    // 0x141040070: mov rcx, rdi
    rcx = v4493;

    // 0x141040077: mov r8, rdi
    r8 = v4493;

    // 0x141040098: mov r8, rcx
    r8 = v4542;

    // 0x1410400a5: mov r14, r15
    r14 = v2820;

    // 0x1410400bf: mov r15, r9
    r15 = v4387;

    // 0x1410400c2: sub rsi, r9
    rsi = v4595;

    // 0x1410400c5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3286;

    // 0x1410400c9: lea r11, [r9 + rcx]
    r11 = v4607;

    // 0x1410400db: imul rsi, rdi
    rsi = v4599;

    // 0x1410400df: mov rcx, rbx
    rcx = v4469;

    // 0x1410400f2: mov r8, r10
    r8 = v4336;

    // 0x1410400f9: xor r8, rdi
    r8 = v4656;

    // 0x141040100: mov rcx, r8
    rcx = v4678;

    // 0x141040107: mov r9, r8
    r9 = v4678;

    // 0x14104013c: mov r8, rdi
    r8 = v4758;

    // 0x14104014d: mov rdi, r10
    rdi = v4336;

    // 0x141040150: xor rdi, rdx
    rdi = v4778;

    // 0x141040157: mov rcx, rdi
    rcx = v4789;

    // 0x14104015e: mov r9, rdi
    r9 = v4789;

    // 0x141040194: add rcx, rax
    rcx = v4855;

    // 0x141040197: mov r13, rcx
    r13 = v4879;

    // 0x14104019a: sub r15, rax
    r15 = v4847;

    // 0x1410401a7: mov rax, qword ptr [rbp - 0x50]
    rax = v3351;

    // 0x1410401ab: mov rdi, rax
    rdi = v4899;

    // 0x1410401ae: xor rdi, rsi
    rdi = t1;

    // 0x1410401b1: imul rdi, rsi
    rdi = t2;

    // 0x1410401b5: mov rcx, rdi
    rcx = v4910;

    // 0x1410401b8: shr rcx, 0x3c
    rcx = t3;

    // 0x1410401bc: mov rdx, rdi
    rdx = v4910;

    // 0x1410401bf: shr rdx, 0x20
    rdx = t4;

    // 0x1410401c3: shr rdx, cl
    rdx = t5;

    // 0x1410401d0: mov r9, rax
    r9 = v4899;

    // 0x1410401d3: mov r10, rax
    r10 = v4899;

    // 0x1410401d6: xor r9, r8
    r9 = t6;

    // 0x1410401d9: imul r9, r8
    r9 = t7;

    // 0x1410401dd: mov rcx, r9
    rcx = v4952;

    // 0x1410401e0: shr rcx, 0x3c
    rcx = t8;

    // 0x1410401e4: mov rax, r9
    rax = v4952;

    // 0x1410401e7: shr rax, 0x20
    rax = t9;

    // 0x1410401eb: shr rax, cl
    rax = t10;

    // 0x1410401ee: xor rdx, rdi
    rdx = t11;

    // 0x1410401f1: imul rdx, rsi
    rdx = t12;

    // 0x1410401f5: xor rax, r9
    rax = t13;

    // 0x1410401f8: imul rax, r8
    rax = t14;

    // 0x1410401fc: xor rdx, rax
    rdx = t15;

    // 0x141040209: xor rsi, rdx
    rsi = t16;

    // 0x141040216: mov rdi, r10
    rdi = v4943;

    // 0x141040219: xor rdi, rdx
    rdi = t17;

    // 0x14104021c: imul rdi, rdx
    rdi = t18;

    // 0x141040220: mov rcx, rdi
    rcx = v5030;

    // 0x141040223: shr rcx, 0x3c
    rcx = t19;

    // 0x141040227: mov r8, rdi
    r8 = v5030;

    // 0x14104022a: shr r8, 0x20
    r8 = t20;

    // 0x14104022e: shr r8, cl
    r8 = t21;

    // 0x141040231: xor r8, rdi
    r8 = t22;

    // 0x141040234: imul r8, rdx
    r8 = t23;

    // 0x141040238: xor r8, rax
    r8 = t24;

    // 0x141040245: xor rcx, r8
    rcx = t25;

    // 0x141040267: imul r11, rdx
    r11 = v5099;

    // 0x14104026b: or rcx, rsi
    rcx = t26;

    // 0x14104026e: sete dl
    rdx = t27;

    // 0x14104027b: mov rdi, r10
    rdi = v4943;

    // 0x14104027e: xor rdi, rsi
    rdi = t28;

    // 0x141040281: imul rdi, rsi
    rdi = t29;

    // 0x141040285: mov rcx, rdi
    rcx = v5144;

    // 0x141040288: shr rcx, 0x3c
    rcx = t30;

    // 0x14104028c: mov r8, rdi
    r8 = v5144;

    // 0x14104028f: shr r8, 0x20
    r8 = t31;

    // 0x141040293: shr r8, cl
    r8 = t32;

    // 0x141040296: xor r8, rdi
    r8 = t33;

    // 0x141040299: imul r8, rsi
    r8 = t34;

    // 0x14104029d: and dl, bl
    rdx = t35;

    // 0x14104029f: xor r8, rax
    r8 = t36;

    // 0x1410402b4: sete sil
    rsi = t37;

    // 0x1410402b8: movzx ecx, dl
    rcx = t38;

    // 0x1410402bb: and esi, ecx
    rsi = t39;

    // 0x1410402bd: mov r8, rsi
    r8 = v5217;

    // 0x1410402ce: mov rsi, r10
    rsi = v4943;

    // 0x1410402d1: xor rsi, rdx
    rsi = t40;

    // 0x1410402d4: imul rsi, rdx
    rsi = t41;

    // 0x1410402d8: mov rcx, rsi
    rcx = v5248;

    // 0x1410402db: shr rcx, 0x3c
    rcx = t42;

    // 0x1410402df: mov r14, rsi
    r14 = v5248;

    // 0x1410402e2: shr r14, 0x20
    r14 = t43;

    // 0x1410402e6: shr r14, cl
    r14 = t44;

    // 0x1410402e9: xor r14, rsi
    r14 = t45;

    // 0x1410402ec: imul r14, rdx
    r14 = t46;

    // 0x1410402f0: xor r14, rax
    r14 = t47;

    // 0x1410402f3: lea rax, [r15 + r14]
    rax = t48;

    // 0x1410402f7: sub rax, r11
    rax = t49;

    // 0x141040304: add rdi, rax
    rdi = t50;

    // 0x141040307: imul rdi, r8
    rdi = t51;

    // 0x14104030b: lea rax, [r11 + rdi]
    rax = t52;

    // 0x14104030f: add r13, rax
    r13 = t53;

    // 0x141040312: mov r8, r15
    r8 = v4889;

    // 0x141040315: sub r8, rax
    r8 = t54;

    // 0x141040322: mov rax, qword ptr [rbp - 0x20]
    rax = v3364;

    // 0x141040326: mov r10, rax
    r10 = v5341;

    // 0x141040329: xor r10, r9
    r10 = t55;

    // 0x14104032c: imul r10, r9
    r10 = t56;

    // 0x141040330: mov rcx, r10
    rcx = v5352;

    // 0x141040333: shr rcx, 0x3c
    rcx = t57;

    // 0x141040337: mov rsi, r10
    rsi = v5352;

    // 0x14104033a: shr rsi, 0x20
    rsi = t58;

    // 0x14104033e: shr rsi, cl
    rsi = t59;

    // 0x14104034b: mov rdx, rax
    rdx = v5341;

    // 0x14104034e: mov r12, rax
    r12 = v5341;

    // 0x141040351: xor rdx, rbx
    rdx = t60;

    // 0x141040354: imul rdx, rbx
    rdx = t61;

    // 0x141040358: mov rcx, rdx
    rcx = v5394;

    // 0x14104035b: shr rcx, 0x3c
    rcx = t62;

    // 0x14104035f: mov rax, rdx
    rax = v5394;

    // 0x141040362: shr rax, 0x20
    rax = t63;

    // 0x141040366: shr rax, cl
    rax = t64;

    // 0x141040369: xor rsi, r10
    rsi = t65;

    // 0x14104036c: imul rsi, r9
    rsi = t66;

    // 0x141040370: xor rax, rdx
    rax = t67;

    // 0x141040373: imul rax, rbx
    rax = t68;

    // 0x141040377: xor rax, rsi
    rax = t69;

    // 0x141040384: xor r10, rax
    r10 = t70;

    // 0x141040391: mov rdx, r12
    rdx = v5385;

    // 0x141040394: xor rdx, rax
    rdx = t71;

    // 0x141040397: imul rdx, rax
    rdx = t72;

    // 0x14104039b: mov rcx, rdx
    rcx = v5472;

    // 0x14104039e: shr rcx, 0x3c
    rcx = t73;

    // 0x1410403a2: mov r9, rdx
    r9 = v5472;

    // 0x1410403a5: shr r9, 0x20
    r9 = t74;

    // 0x1410403a9: shr r9, cl
    r9 = t75;

    // 0x1410403ac: xor r9, rdx
    r9 = t76;

    // 0x1410403af: imul r9, rax
    r9 = t77;

    // 0x1410403b3: xor r9, rsi
    r9 = t78;

    // 0x1410403c0: xor rax, r9
    rax = t79;

    // 0x1410403cd: mov r9, r12
    r9 = v5385;

    // 0x1410403d0: xor r9, rdx
    r9 = t80;

    // 0x1410403d3: imul r9, rdx
    r9 = t81;

    // 0x1410403d7: mov rcx, r9
    rcx = v5539;

    // 0x1410403da: shr rcx, 0x3c
    rcx = t82;

    // 0x1410403de: mov rbx, r9
    rbx = v5539;

    // 0x1410403e1: shr rbx, 0x20
    rbx = t83;

    // 0x1410403e5: shr rbx, cl
    rbx = t84;

    // 0x1410403e8: or rax, r10
    rax = t85;

    // 0x1410403eb: xor rbx, r9
    rbx = t86;

    // 0x1410403ee: imul rbx, rdx
    rbx = t87;

    // 0x1410403f2: xor rbx, rsi
    rbx = t88;

    // 0x1410403ff: xor rcx, rbx
    rcx = t89;

    // 0x141040402: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2839;

    // 0x141040408: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2820;

    // 0x141040415: imul r8, rdx
    r8 = v5331;

    // 0x141040419: mov rdx, r13
    rdx = v5321;

    // 0x14104041c: add rdx, r8
    rdx = t90;

    // 0x141040422: or rcx, rax
    rcx = t91;

    // 0x141040425: setne r13b
    r13 = t92;

    // 0x141040429: mov rax, rsi
    rax = v5602;

    // 0x141040432: and r13d, eax
    r13 = t93;

    // 0x14104043f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2944;

    // 0x141040446: xor r9, rax
    r9 = v5682;

    // 0x14104044d: mov rcx, r9
    rcx = v5693;

    // 0x141040454: mov rsi, r9
    rsi = v5693;

    // 0x141040472: sub rsi, rdi
    rsi = t94;

    // 0x141040475: sub rsi, r8
    rsi = t95;

    // 0x141040482: add r12, rsi
    r12 = t96;

    // 0x141040485: imul r12, r13
    r12 = t97;

    // 0x141040489: add r12, rdx
    r12 = t98;

    // 0x14104049a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3954;

    // 0x1410404a5: mov r15, qword ptr [rbp - 0x20]
    r15 = v3364;

    // 0x1410404a9: mov rax, r15
    rax = v5811;

    // 0x1410404ac: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3299;

    // 0x1410404b3: sub rax, rcx
    rax = t99;

    // 0x1410404b6: imul rax, r13
    rax = t100;

    // 0x1410404ba: add rax, rcx
    rax = t101;

    // 0x1410404ca: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3338;

    // 0x1410404ce: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3312;

    // 0x1410404d5: sub rsi, rdi
    rsi = t102;

    // 0x1410404d8: add rsi, rcx
    rsi = t103;

    // 0x1410404e5: add rcx, rsi
    rcx = t104;

    // 0x1410404e8: imul rcx, r13
    rcx = t105;

    // 0x1410404ec: add rcx, rdi
    rcx = t106;

    // 0x1410404fc: mov r8, qword ptr [rbp - 0x50]
    r8 = v3351;

    // 0x141040500: sub rdi, r8
    rdi = t107;

    // 0x14104050d: add rsi, rdi
    rsi = t108;

    // 0x141040510: imul rsi, r13
    rsi = t109;

    // 0x141040514: add rsi, r8
    rsi = t110;

    // 0x141040517: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2807;

    // 0x14104051b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3439;

    // 0x141040522: sub r8, rdi
    r8 = v5931;

    // 0x141040529: add r8, rdi
    r8 = v5929;

    // 0x14104052c: mov r11, r8
    r11 = v5945;

    // 0x14104052f: mov r10, qword ptr [rbp - 0x80]
    r10 = v4734;

    // 0x141040540: mov r9, qword ptr [rbp - 0x58]
    r9 = v4622;

    // 0x141040544: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3286;

    // 0x14104054b: add rdx, r9
    rdx = v5972;

    // 0x14104054e: sub r15, qword ptr [rbp - 0x10]
    r15 = v5811;

    // 0x141040561: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2792;

    // 0x141040592: mov rax, rdi
    rax = v5970;

    // 0x1410405ad: add rax, r14
    rax = t111;

    // 0x1410405b0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5107;

    // 0x1410405b7: imul rcx, rdi
    rcx = v6120;

    // 0x1410405bb: sub rax, rcx
    rax = t112;

    // 0x1410405c8: add rsi, rax
    rsi = t113;

    // 0x1410405cb: mov rax, qword ptr [rbp - 0x30]
    rax = v5217;

    // 0x1410405cf: imul rsi, rax
    rsi = t114;

    // 0x1410405d3: or rax, rdi
    rax = t115;

    // 0x1410405f3: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4577;

    // 0x1410405fa: or rbx, qword ptr [rbp - 0x48]
    rbx = v6200;

    // 0x1410405fe: imul r12, rbx
    r12 = v6175;

    // 0x141040619: imul r9, rax
    r9 = t116;

    // 0x14104062e: imul r14, rbx
    r14 = v6251;

    // 0x14104063f: imul r8, rax
    r8 = t117;

    // 0x141040643: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5615;

    // 0x141040647: or rax, rdx
    rax = t118;

    // 0x14104064a: or rax, r13
    rax = t119;

    // 0x141040651: or rax, rdi
    rax = v6286;

    // 0x141040654: imul rax, qword ptr [rbp - 0x20]
    rax = t120;

    // 0x141040659: add rax, qword ptr [rbp - 0x10]
    rax = v6302;

    // 0x141040664: mov rax, qword ptr [rbp - 0xf8]
    rax = v3325;

    // 0x14104066b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3377;

    // 0x141040672: sub rax, rdi
    rax = t121;

    // 0x141040675: imul rax, r13
    rax = t122;

    // 0x141040679: add rax, rdi
    rax = t123;

    // 0x141040683: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4622;

    // 0x141040691: sub rdi, r9
    rdi = t124;

    // 0x141040694: add r12, r9
    r12 = t125;

    // 0x1410406a1: add rax, r12
    rax = t126;

    // 0x1410406a4: imul rdi, rdx
    rdi = v6378;

    // 0x1410406a8: add rax, rdi
    rax = t127;

    // 0x1410406c2: add rax, rsi
    rax = t128;

    // 0x1410406ec: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6091;

    // 0x1410406f3: add rsi, rax
    rsi = v6482;

    // 0x141040707: imul rax, rbx
    rax = v6509;

    // 0x14104070b: mov rsi, r14
    rsi = v6259;

    // 0x14104070e: sub rsi, r8
    rsi = t129;

    // 0x141040711: imul rdx, rsi
    rdx = v6517;

    // 0x141040715: sub rsi, rdx
    rsi = t130;

    // 0x141040718: mov rdi, rsi
    rdi = v6529;

    // 0x141040725: add rsi, rdi
    rsi = t131;

    // 0x141040728: imul rsi, r13
    rsi = t132;

    // 0x141040730: add rax, r8
    rax = t133;

    // 0x141040733: add rax, rdx
    rax = t134;

    // 0x141040736: add rax, rsi
    rax = t135;

    // 0x141040739: add rax, qword ptr [rbp - 0x18]
    rax = t136;

    // 0x14104073d: add rax, rcx
    rax = t137;

    // 0x141040740: add rax, 0x1a1e9
    rax = t138;

    // 0x141040746: mov r12, r15
    r12 = v6021;

    // 0x141040750: pop rbp
    rbp = v2057;

    // 0x1403d6f53: mov rsp, r12
    rsp = v6609;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5829;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5880;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v5921;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5953;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6306;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6341;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v6667;

    // 0x1401c07ec: mov rsi, r8
    rsi = v6643;

    // 0x1401c07f4: mov r15, rcx
    r15 = v6637;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3240;

    // 0x1401c0824: mov r8, rbx
    r8 = v6838;

    // 0x1401c082b: mov r13, r8
    r13 = v6848;

    // 0x1401c0832: mov rcx, r8
    rcx = v6848;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0xb2d05e00;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v6930;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v6965;

    // 0x14014ff78: mov rsi, r8
    rsi = v7002;

    // 0x14014ff7b: mov rax, rcx
    rax = v6981;

    // 0x14014ff88: mov r10, rsi
    r10 = v7072;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7080;

    // 0x14014ff96: mov rcx, r10
    rcx = v7080;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6948;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v6974;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v7136;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v7199;

    // 0x140097d94: mov rax, rcx
    rax = v7176;

    // 0x140097da1: mov r10, rcx
    r10 = v7176;

    // 0x140097da8: mov rsi, r10
    rsi = v7257;

    // 0x140097daf: mov rcx, r10
    rcx = v7257;

    // 0x140097db6: shr rsi, cl
    rsi = v7263;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v7312;

    // 0x140097e1c: mov rax, r10
    rax = v7349;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t139;
    *(uint8_t*)0x7fff001fee4e = t140;
    *(uint8_t*)0x7fff001fee4d = t141;
    *(uint8_t*)0x7fff001fee4c = t142;
    *(uint8_t*)0x7fff001fee4b = t143;
    *(uint8_t*)0x7fff001fee4a = t144;
    *(uint8_t*)0x7fff001fee49 = t145;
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
    *(uint8_t*)0x7fff001fee77 = t146;
    *(uint8_t*)0x7fff001fee76 = t147;
    *(uint8_t*)0x7fff001fee75 = t148;
    *(uint8_t*)0x7fff001fee74 = t149;
    *(uint8_t*)0x7fff001fee73 = t150;
    *(uint8_t*)0x7fff001fee72 = t151;
    *(uint8_t*)0x7fff001fee71 = t152;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t153;
    *(uint8_t*)0x7fff001fee96 = t154;
    *(uint8_t*)0x7fff001fee95 = t155;
    *(uint8_t*)0x7fff001fee94 = t156;
    *(uint8_t*)0x7fff001fee93 = t157;
    *(uint8_t*)0x7fff001fee92 = t158;
    *(uint8_t*)0x7fff001fee91 = t159;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t160;
    *(uint8_t*)0x7fff001feece = t161;
    *(uint8_t*)0x7fff001feecd = t162;
    *(uint8_t*)0x7fff001feecc = t163;
    *(uint8_t*)0x7fff001feecb = t164;
    *(uint8_t*)0x7fff001feeca = t165;
    *(uint8_t*)0x7fff001feec9 = t166;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t167;
    *(uint8_t*)0x7fff001fee26 = t168;
    *(uint8_t*)0x7fff001fee25 = t169;
    *(uint8_t*)0x7fff001fee24 = t170;
    *(uint8_t*)0x7fff001fee23 = t171;
    *(uint8_t*)0x7fff001fee22 = t172;
    *(uint8_t*)0x7fff001fee21 = t173;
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
    *(uint8_t*)0x7fff001fef2f = t174;
    *(uint8_t*)0x7fff001fef2e = t175;
    *(uint8_t*)0x7fff001fef2d = t176;
    *(uint8_t*)0x7fff001fef2c = t177;
    *(uint8_t*)0x7fff001fef2b = t178;
    *(uint8_t*)0x7fff001fef2a = t179;
    *(uint8_t*)0x7fff001fef29 = t180;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t181;
    *(uint8_t*)0x7fff001fef3e = t182;
    *(uint8_t*)0x7fff001fef3d = t183;
    *(uint8_t*)0x7fff001fef3c = t184;
    *(uint8_t*)0x7fff001fef3b = t185;
    *(uint8_t*)0x7fff001fef3a = t186;
    *(uint8_t*)0x7fff001fef39 = t187;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t188;
    *(uint8_t*)0x7fff001fef46 = t189;
    *(uint8_t*)0x7fff001fef45 = t190;
    *(uint8_t*)0x7fff001fef44 = t191;
    *(uint8_t*)0x7fff001fef43 = t192;
    *(uint8_t*)0x7fff001fef42 = t193;
    *(uint8_t*)0x7fff001fef41 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef97 = t202;
    *(uint8_t*)0x7fff001fef96 = t203;
    *(uint8_t*)0x7fff001fef95 = t204;
    *(uint8_t*)0x7fff001fef94 = t205;
    *(uint8_t*)0x7fff001fef93 = t206;
    *(uint8_t*)0x7fff001fef92 = t207;
    *(uint8_t*)0x7fff001fef91 = t208;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t209;
    *(uint8_t*)0x7fff001fef9e = t210;
    *(uint8_t*)0x7fff001fef9d = t211;
    *(uint8_t*)0x7fff001fef9c = t212;
    *(uint8_t*)0x7fff001fef9b = t213;
    *(uint8_t*)0x7fff001fef9a = t214;
    *(uint8_t*)0x7fff001fef99 = t215;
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
    *(uint8_t*)0x7fff001fefb7 = t216;
    *(uint8_t*)0x7fff001fefb6 = t217;
    *(uint8_t*)0x7fff001fefb5 = t218;
    *(uint8_t*)0x7fff001fefb4 = t219;
    *(uint8_t*)0x7fff001fefb3 = t220;
    *(uint8_t*)0x7fff001fefb2 = t221;
    *(uint8_t*)0x7fff001fefb1 = t222;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041fd64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414aa0a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414aa0b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14103fa7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t195;
    *(uint8_t*)0x7fff001fee36 = t196;
    *(uint8_t*)0x7fff001fee35 = t197;
    *(uint8_t*)0x7fff001fee34 = t198;
    *(uint8_t*)0x7fff001fee33 = t199;
    *(uint8_t*)0x7fff001fee32 = t200;
    *(uint8_t*)0x7fff001fee31 = t201;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14103fa92: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x14103fa9e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x14103fab6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3f0bb7ff73a9500e;

    // 0x14103fabc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2839;

    // 0x14103fb62: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103fb78: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2944;

    // 0x14103fba1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc4;
    *(uint8_t*)0x7fff001fed5e = 0xa;
    *(uint8_t*)0x7fff001fed5d = 0x4d;
    *(uint8_t*)0x7fff001fed5c = 0xc6;
    *(uint8_t*)0x7fff001fed5b = 0x54;
    *(uint8_t*)0x7fff001fed5a = 0xd3;
    *(uint8_t*)0x7fff001fed59 = 0xbe;
    *(uint64_t*)0x7fff001fed58 = v2995;

    // 0x14103fbb2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103fbc2: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14103fbfd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103fc03: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x14103fc34: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14103fc3e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3286;

    // 0x14103fc46: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t223;
    *(uint8_t*)0x7fff001fed66 = t224;
    *(uint8_t*)0x7fff001fed65 = t225;
    *(uint8_t*)0x7fff001fed64 = t226;
    *(uint8_t*)0x7fff001fed63 = t227;
    *(uint8_t*)0x7fff001fed62 = t228;
    *(uint8_t*)0x7fff001fed61 = t229;
    *(uint64_t*)0x7fff001fed60 = v3299;

    // 0x14103fc51: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t230;
    *(uint8_t*)0x7fff001fed4e = t231;
    *(uint8_t*)0x7fff001fed4d = t232;
    *(uint8_t*)0x7fff001fed4c = t233;
    *(uint8_t*)0x7fff001fed4b = t234;
    *(uint8_t*)0x7fff001fed4a = t235;
    *(uint8_t*)0x7fff001fed49 = t236;
    *(uint64_t*)0x7fff001fed48 = v3312;

    // 0x14103fc5f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t237;
    *(uint8_t*)0x7fff001fed3e = t238;
    *(uint8_t*)0x7fff001fed3d = t239;
    *(uint8_t*)0x7fff001fed3c = t240;
    *(uint8_t*)0x7fff001fed3b = t241;
    *(uint8_t*)0x7fff001fed3a = t242;
    *(uint8_t*)0x7fff001fed39 = t243;
    *(uint64_t*)0x7fff001fed38 = v3325;

    // 0x14103fc6d: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v3338;

    // 0x14103fc78: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t244;
    *(uint8_t*)0x7fff001fede6 = t245;
    *(uint8_t*)0x7fff001fede5 = t246;
    *(uint8_t*)0x7fff001fede4 = t247;
    *(uint8_t*)0x7fff001fede3 = t248;
    *(uint8_t*)0x7fff001fede2 = t249;
    *(uint8_t*)0x7fff001fede1 = t250;
    *(uint64_t*)0x7fff001fede0 = v3351;

    // 0x14103fc83: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t251;
    *(uint8_t*)0x7fff001fee16 = t252;
    *(uint8_t*)0x7fff001fee15 = t253;
    *(uint8_t*)0x7fff001fee14 = t254;
    *(uint8_t*)0x7fff001fee13 = t255;
    *(uint8_t*)0x7fff001fee12 = t256;
    *(uint8_t*)0x7fff001fee11 = t257;
    *(uint64_t*)0x7fff001fee10 = v3364;

    // 0x14103fc8e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t258;
    *(uint8_t*)0x7fff001fed46 = t259;
    *(uint8_t*)0x7fff001fed45 = t260;
    *(uint8_t*)0x7fff001fed44 = t261;
    *(uint8_t*)0x7fff001fed43 = t262;
    *(uint8_t*)0x7fff001fed42 = t263;
    *(uint8_t*)0x7fff001fed41 = t264;
    *(uint64_t*)0x7fff001fed40 = v3377;

    // 0x14103fc95: mov qword ptr [r9 + r12], r10
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v3240;

    // 0x14103fcde: mov qword ptr [r10 + r12], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3439;

    // 0x14103fce2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3439;

    // 0x14103fd11: mov qword ptr [r10 + r12], rax
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3439;

    // 0x14103fd4c: mov dword ptr [r10 + r12], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x4;
    *(uint8_t*)0x7fff001ff021 = 0x93;
    *(uint8_t*)0x7fff001ff020 = 0xe0;
    *(uint32_t*)0x7fff001ff020 = 0x493e0;

    // 0x14103fd7b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x64802eb83d0c19b8;

    // 0x14103fd92: cmp r15, r11
    *(bytes<0>*)<sym> = 0xa8353bed1ae5a68e;

    // 0x14103fda2: cmp r15, r11
    *(bytes<0>*)<sym> = 0xa8353bed1ae5a68d;

    // 0x14103fda8: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14103fe8e: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xb5;
    *(uint8_t*)0x7fff001fed76 = 0x56;
    *(uint8_t*)0x7fff001fed75 = 0x6b;
    *(uint8_t*)0x7fff001fed74 = 0x50;
    *(uint8_t*)0x7fff001fed73 = 0xcc;
    *(uint8_t*)0x7fff001fed72 = 0x34;
    *(uint8_t*)0x7fff001fed71 = 0xdb;
    *(uint64_t*)0x7fff001fed70 = v3954;

    // 0x14103ffb3: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v3858;

    // 0x14103ffce: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x66563f65d5401c39;

    // 0x141040055: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x9a;
    *(uint8_t*)0x7fff001fed9e = 0x99;
    *(uint8_t*)0x7fff001fed9d = 0xc6;
    *(uint8_t*)0x7fff001fed9c = 0x53;
    *(uint8_t*)0x7fff001fed9b = 0x1c;
    *(uint8_t*)0x7fff001fed9a = 0x26;
    *(uint8_t*)0x7fff001fed99 = 0x2;
    *(uint64_t*)0x7fff001fed98 = v4462;

    // 0x14104009b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x82;
    *(uint8_t*)0x7fff001feda6 = 0x42;
    *(uint8_t*)0x7fff001feda5 = 0x5b;
    *(uint8_t*)0x7fff001feda4 = 0x60;
    *(uint8_t*)0x7fff001feda3 = 0x89;
    *(uint8_t*)0x7fff001feda2 = 0xf6;
    *(uint8_t*)0x7fff001feda1 = 0xb8;
    *(uint64_t*)0x7fff001feda0 = v4542;

    // 0x1410400a8: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xd1;
    *(uint8_t*)0x7fff001fedc6 = 0xac;
    *(uint8_t*)0x7fff001fedc5 = 0xf;
    *(uint8_t*)0x7fff001fedc4 = 0x85;
    *(uint8_t*)0x7fff001fedc3 = 0x1e;
    *(uint8_t*)0x7fff001fedc2 = 0xfa;
    *(uint8_t*)0x7fff001fedc1 = 0xb7;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x1410400ae: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4577;

    // 0x1410400cd: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x8c;
    *(uint8_t*)0x7fff001fed96 = 0x50;
    *(uint8_t*)0x7fff001fed95 = 0x93;
    *(uint8_t*)0x7fff001fed94 = 0x64;
    *(uint8_t*)0x7fff001fed93 = 0x93;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0x29;
    *(uint64_t*)0x7fff001fed90 = v4609;

    // 0x1410400d7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4622;

    // 0x1410400f5: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4336;

    // 0x14104012a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb5;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0x72;
    *(uint8_t*)0x7fff001fedb4 = 0xf8;
    *(uint8_t*)0x7fff001fedb3 = 0x39;
    *(uint8_t*)0x7fff001fedb2 = 0x6b;
    *(uint8_t*)0x7fff001fedb1 = 0x69;
    *(uint64_t*)0x7fff001fedb0 = v4734;

    // 0x14104013f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4758;

    // 0x141040172: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xa9;
    *(uint8_t*)0x7fff001fed86 = 0x4f;
    *(uint8_t*)0x7fff001fed85 = 0xec;
    *(uint8_t*)0x7fff001fed84 = 0x4f;
    *(uint8_t*)0x7fff001fed83 = 0x89;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0xe8;
    *(uint64_t*)0x7fff001fed80 = v4829;

    // 0x141040260: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5107;

    // 0x1410402ac: cmp r8, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x1410402b8: movzx ecx, dl
    *(bytes<0>*)<sym> = t266;
    *(bytes<0>*)<sym> = t267;

    // 0x1410402bb: and esi, ecx
    *(bytes<0>*)<sym> = t268;

    // 0x1410402c0: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t269;
    *(uint8_t*)0x7fff001fee06 = t270;
    *(uint8_t*)0x7fff001fee05 = t271;
    *(uint8_t*)0x7fff001fee04 = t272;
    *(uint8_t*)0x7fff001fee03 = t273;
    *(uint8_t*)0x7fff001fee02 = t274;
    *(uint8_t*)0x7fff001fee01 = t275;
    *(uint64_t*)0x7fff001fee00 = v5217;

    // 0x141040411: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5615;

    // 0x141040432: and r13d, eax
    *(bytes<0>*)<sym> = t276;

    // 0x14104048c: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t277;
    *(uint8_t*)0x7fff001fee1e = t278;
    *(uint8_t*)0x7fff001fee1d = t279;
    *(uint8_t*)0x7fff001fee1c = t280;
    *(uint8_t*)0x7fff001fee1b = t281;
    *(uint8_t*)0x7fff001fee1a = t282;
    *(uint8_t*)0x7fff001fee19 = t283;
    *(uint64_t*)0x7fff001fee18 = v5786;

    // 0x141040552: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t284;
    *(uint8_t*)0x7fff001fee16 = t285;
    *(uint8_t*)0x7fff001fee15 = t286;
    *(uint8_t*)0x7fff001fee14 = t287;
    *(uint8_t*)0x7fff001fee13 = t288;
    *(uint8_t*)0x7fff001fee12 = t289;
    *(uint8_t*)0x7fff001fee11 = t290;
    *(uint64_t*)0x7fff001fee10 = v5988;

    // 0x141040568: mov qword ptr [r15], r12
    *(uint8_t*)0x7fff001fee47 = t277;
    *(uint8_t*)0x7fff001fee46 = t278;
    *(uint8_t*)0x7fff001fee45 = t279;
    *(uint8_t*)0x7fff001fee44 = t280;
    *(uint8_t*)0x7fff001fee43 = t281;
    *(uint8_t*)0x7fff001fee42 = t282;
    *(uint8_t*)0x7fff001fee41 = t283;
    *(uint64_t*)0x7fff001fee40 = v5786;

    // 0x14104056b: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
    *(uint64_t*)0x7fff001fee48 = v5829;

    // 0x14104056f: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t298;
    *(uint8_t*)0x7fff001fee76 = t299;
    *(uint8_t*)0x7fff001fee75 = t300;
    *(uint8_t*)0x7fff001fee74 = t301;
    *(uint8_t*)0x7fff001fee73 = t302;
    *(uint8_t*)0x7fff001fee72 = t303;
    *(uint8_t*)0x7fff001fee71 = t304;
    *(uint64_t*)0x7fff001fee70 = v5880;

    // 0x141040573: mov qword ptr [r15 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t305;
    *(uint8_t*)0x7fff001fef2e = t306;
    *(uint8_t*)0x7fff001fef2d = t307;
    *(uint8_t*)0x7fff001fef2c = t308;
    *(uint8_t*)0x7fff001fef2b = t309;
    *(uint8_t*)0x7fff001fef2a = t310;
    *(uint8_t*)0x7fff001fef29 = t311;
    *(uint64_t*)0x7fff001fef28 = v5921;

    // 0x14104057a: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5953;

    // 0x141040599: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x8c;
    *(uint8_t*)0x7fff001fee0e = 0x50;
    *(uint8_t*)0x7fff001fee0d = 0x93;
    *(uint8_t*)0x7fff001fee0c = 0x65;
    *(uint8_t*)0x7fff001fee0b = 0xd3;
    *(uint8_t*)0x7fff001fee0a = 0x7b;
    *(uint8_t*)0x7fff001fee09 = 0x66;
    *(uint64_t*)0x7fff001fee08 = v6091;

    // 0x14104065d: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t312;
    *(uint8_t*)0x7fff001fef9e = t313;
    *(uint8_t*)0x7fff001fef9d = t314;
    *(uint8_t*)0x7fff001fef9c = t315;
    *(uint8_t*)0x7fff001fef9b = t316;
    *(uint8_t*)0x7fff001fef9a = t317;
    *(uint8_t*)0x7fff001fef99 = t318;
    *(uint64_t*)0x7fff001fef98 = v6306;

    // 0x14104067c: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t319;
    *(uint8_t*)0x7fff001fefb6 = t320;
    *(uint8_t*)0x7fff001fefb5 = t321;
    *(uint8_t*)0x7fff001fefb4 = t322;
    *(uint8_t*)0x7fff001fefb3 = t323;
    *(uint8_t*)0x7fff001fefb2 = t324;
    *(uint8_t*)0x7fff001fefb1 = t325;
    *(uint64_t*)0x7fff001fefb0 = v6341;

    // 0x1410406ab: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t326;
    *(uint8_t*)0x7fff001fefde = t327;
    *(uint8_t*)0x7fff001fefdd = t328;
    *(uint8_t*)0x7fff001fefdc = t329;
    *(uint8_t*)0x7fff001fefdb = t330;
    *(uint8_t*)0x7fff001fefda = t331;
    *(uint8_t*)0x7fff001fefd9 = t332;
    *(uint64_t*)0x7fff001fefd8 = v6408;

    // 0x1410406c5: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t333;
    *(uint8_t*)0x7fff001fefe6 = t334;
    *(uint8_t*)0x7fff001fefe5 = t335;
    *(uint8_t*)0x7fff001fefe4 = t336;
    *(uint8_t*)0x7fff001fefe3 = t337;
    *(uint8_t*)0x7fff001fefe2 = t338;
    *(uint8_t*)0x7fff001fefe1 = t339;
    *(uint64_t*)0x7fff001fefe0 = v6445;

    // 0x1410406f6: mov qword ptr [r15 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6490;

    // 0x1403d6f56: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d6f5b;

    // 0x1403d6f63: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x1403d6f67;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t340;
    *(uint8_t*)0x7fff001feff6 = t341;
    *(uint8_t*)0x7fff001feff5 = t342;
    *(uint8_t*)0x7fff001feff4 = t343;
    *(uint8_t*)0x7fff001feff3 = t344;
    *(uint8_t*)0x7fff001feff2 = t345;
    *(uint8_t*)0x7fff001feff1 = t346;
    *(uint64_t*)0x7fff001feff0 = v6673;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t347;
    *(uint8_t*)0x7fff001fefee = t348;
    *(uint8_t*)0x7fff001fefed = t349;
    *(uint8_t*)0x7fff001fefec = t350;
    *(uint8_t*)0x7fff001fefeb = t351;
    *(uint8_t*)0x7fff001fefea = t352;
    *(uint8_t*)0x7fff001fefe9 = t353;
    *(uint64_t*)0x7fff001fefe8 = v6649;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t354;
    *(uint8_t*)0x7fff001fefe6 = t355;
    *(uint8_t*)0x7fff001fefe5 = t356;
    *(uint8_t*)0x7fff001fefe4 = t357;
    *(uint8_t*)0x7fff001fefe3 = t358;
    *(uint8_t*)0x7fff001fefe2 = t359;
    *(uint8_t*)0x7fff001fefe1 = t360;
    *(uint64_t*)0x7fff001fefe0 = v6671;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6647;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t361;
    *(uint8_t*)0x7fff001fefd6 = t362;
    *(uint8_t*)0x7fff001fefd5 = t363;
    *(uint8_t*)0x7fff001fefd4 = t364;
    *(uint8_t*)0x7fff001fefd3 = t365;
    *(uint8_t*)0x7fff001fefd2 = t366;
    *(uint8_t*)0x7fff001fefd1 = t367;
    *(uint64_t*)0x7fff001fefd0 = v6657;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t368;
    *(uint8_t*)0x7fff001fefce = t369;
    *(uint8_t*)0x7fff001fefcd = t370;
    *(uint8_t*)0x7fff001fefcc = t371;
    *(uint8_t*)0x7fff001fefcb = t372;
    *(uint8_t*)0x7fff001fefca = t373;
    *(uint8_t*)0x7fff001fefc9 = t374;
    *(uint64_t*)0x7fff001fefc8 = v6689;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t375;
    *(uint8_t*)0x7fff001fefc6 = t376;
    *(uint8_t*)0x7fff001fefc5 = t377;
    *(uint8_t*)0x7fff001fefc4 = t378;
    *(uint8_t*)0x7fff001fefc3 = t379;
    *(uint8_t*)0x7fff001fefc2 = t380;
    *(uint8_t*)0x7fff001fefc1 = t381;
    *(uint64_t*)0x7fff001fefc0 = v6679;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t382;
    *(uint8_t*)0x7fff001fefbe = t383;
    *(uint8_t*)0x7fff001fefbd = t384;
    *(uint8_t*)0x7fff001fefbc = t385;
    *(uint8_t*)0x7fff001fefbb = t386;
    *(uint8_t*)0x7fff001fefba = t387;
    *(uint8_t*)0x7fff001fefb9 = t388;
    *(uint64_t*)0x7fff001fefb8 = v6687;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t389;
    *(uint8_t*)0x7fff001fef16 = t390;
    *(uint8_t*)0x7fff001fef15 = t391;
    *(uint8_t*)0x7fff001fef14 = t392;
    *(uint8_t*)0x7fff001fef13 = t393;
    *(uint8_t*)0x7fff001fef12 = t394;
    *(uint8_t*)0x7fff001fef11 = t395;
    *(uint64_t*)0x7fff001fef10 = v6693;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0xb2;
    *(uint8_t*)0x7fff001feed2 = 0xd0;
    *(uint8_t*)0x7fff001feed1 = 0x5e;
    *(uint64_t*)0x7fff001feed0 = v6910;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t396;
    *(uint8_t*)0x7fff001feece = t397;
    *(uint8_t*)0x7fff001feecd = t398;
    *(uint8_t*)0x7fff001feecc = t399;
    *(uint8_t*)0x7fff001feecb = t400;
    *(uint8_t*)0x7fff001feeca = t401;
    *(uint8_t*)0x7fff001feec9 = t402;
    *(uint64_t*)0x7fff001feec8 = v6821;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t403;
    *(uint8_t*)0x7fff001feec6 = t404;
    *(uint8_t*)0x7fff001feec5 = t405;
    *(uint8_t*)0x7fff001feec4 = t406;
    *(uint8_t*)0x7fff001feec3 = t407;
    *(uint8_t*)0x7fff001feec2 = t408;
    *(uint8_t*)0x7fff001feec1 = t409;
    *(uint64_t*)0x7fff001feec0 = v6819;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v6838;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v7072;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7109;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v7122;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
