# Devirtualized pseudocode — chain driver_1404011fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404011fa` |
| seed | `0x1960f02aaf045bbf` |
| insns_emulated | `3428` |
| expected_insns | `805` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2d161e81e902127f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 770 |
| raw mem_writes | 6116 |
| stmts after lifting | 1848 |
| constant-only writes before fold | 1106 |
| constant-only writes after fold  | 1106 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 500 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x2d161e81e901fe7d
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2d161e81e9021281
```

## CSE common sub-expressions

```
    t1 = (v2837 - v2820)
    t2 = (v2884 ^ v2882)
    t3 = (v2886 * v2882)
    t4 = (v2897 >> 0x3c)
    t5 = (v2906 >> 0x20)
    t6 = (v2908 >> (zext<64>(extract<7:0>(v2899)) & 0x3f))
    t7 = (v2915 ^ v2893)
    t8 = (v2937 * v2882)
    t9 = (v2950 ^ v2948)
   t10 = (v2952 * v2948)
   t11 = (v2963 >> 0x3c)
   t12 = (v2972 >> 0x20)
   t13 = (v2974 >> (zext<64>(extract<7:0>(v2965)) & 0x3f))
   t14 = (v2981 ^ v2959)
   t15 = (v2988 * v2948)
   t16 = (v2995 ^ v2944)
   t17 = (v3006 ^ v2999)
   t18 = (v3017 ^ v3015)
   t19 = (v3019 * v3015)
   t20 = (v3030 >> 0x3c)
   t21 = (v3039 >> 0x20)
   t22 = (v3041 >> (zext<64>(extract<7:0>(v3032)) & 0x3f))
   t23 = (v3048 ^ v3026)
   t24 = (v3055 * v3015)
   t25 = (v3062 ^ v2944)
   t26 = (v3073 ^ v3066)
   t27 = (v3075 | v3008)
   t28 = concat(0x0, ((v3094 == 1) ? 0x1 : 0x0))
   t29 = (v3100 ^ v3098)
   t30 = (v3102 * v3098)
   t31 = (v3113 >> 0x3c)
   t32 = (v3122 >> 0x20)
   t33 = (v3124 >> (zext<64>(extract<7:0>(v3115)) & 0x3f))
   t34 = (v3131 ^ v3109)
   t35 = (v3138 * v3098)
   t36 = (v3145 ^ v2944)
   t37 = concat(0x0, ((v3164 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3170)
   t39 = (v3261 * v3178)
   t40 = (v3259 - v3269)
   t41 = (v3316 - v3218)
   t42 = (v3337 + v3318)
   t43 = (v2818 ^ v3800)
   t44 = (v3802 * v3800)
   t45 = (v3813 >> 0x3c)
   t46 = (v3822 >> 0x20)
   t47 = (v3824 >> (zext<64>(extract<7:0>(v3815)) & 0x3f))
   t48 = (v3831 ^ v3809)
   t49 = (v3857 * v3800)
   t50 = (v3864 ^ v2944)
   t51 = (v3915 + v3868)
   t52 = (v3917 * v3273)
   t53 = (v4120 - v4094)
   t54 = (v4130 + v4094)
   t55 = (v4307 - v4314)
   t56 = (v4330 + v4322)
   t57 = (v4384 - v4314)
   t58 = (v4753 - v4314)
   t59 = (v4779 + v4771)
   t60 = (v5146 - v4314)
   t61 = (v5180 + v5172)
   t62 = (v4314 + v5192)
   t63 = (v5237 + v5229)
   t64 = (v5285 >> 0x1b)
   t65 = zext<?>(v5296)
   t66 = zext<?>(v5299)
   t67 = zext<?>(v5307)
   t68 = zext<?>(v5316)
   t69 = (v5317 << 0x1b)
   t70 = zext<?>(v5334)
   t71 = zext<?>(v5337)
   t72 = (v5338 | v5327)
   t73 = zext<?>(v5354)
   t74 = zext<?>(v5357)
   t75 = zext<?>(v5365)
   t76 = zext<?>(v5368)
   t77 = zext<?>(v5376)
   t78 = zext<?>(v5384)
   t79 = zext<?>(v5387)
   t80 = concat(0x0, (((~(v5406) & ~(v5410)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5414)
   t82 = zext<?>(v5423)
   t83 = zext<?>(v5432)
   t84 = zext<?>(v5440)
   t85 = concat(0x0, ((v5461 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5465)
   t87 = concat(0x0, (((~(v5482) & ~(v5486)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5490)
   t89 = concat(extract<63:16>(v5491), (extract<15:0>(v5490) - zext<?>(v5500)))
   t90 = zext<?>(v5514)
   t91 = (v5515 << 0x36)
   t92 = (v5345 & v5530)
   t93 = (v5532 | v5523)
   t94 = (v5546 - v5539)
   t95 = (v5556 * v5558)
   t96 = (v5564 - v5539)
   t97 = (v5539 + v5560)
   t98 = (v5566 - v5560)
   t99 = (v5548 - v5560)
  t100 = (v5574 + v5622)
  t101 = (v5590 - v5622)
  t102 = (v5693 >> 0x38)
  t103 = (v5702 - v5695)
  t104 = (v5712 * v5558)
  t105 = (v5720 - v5695)
  t106 = (v5727 - v5714)
  t107 = (v5743 + v5735)
  t108 = (v5704 - v5714)
  t109 = (v5714 + v5695)
  t110 = (v5761 + v5771)
  t111 = (v5753 - v5771)
  t112 = (v5283 - v5695)
  t113 = (v5811 | v5602)
  t114 = (v5834 * v5803)
  t115 = (v5841 + v5695)
  t116 = (v5864 - v5855)
  t117 = (v5874 + v5866)
  t118 = concat(extract<63:8>(v5735), 0x0)
  t119 = concat(extract<63:8>(v5911), 0x1)
  t120 = concat(extract<63:8>(v5911), 0x0)
  t121 = (v5975 + v3318)
  t122 = (v5985 + v3240)
  t123 = (v5987 - v5995)
  t124 = (v6015 + v3218)
  t125 = (v6025 - v6007)
  t126 = (v6017 + v6007)
  t127 = (v6059 + v6051)
  t128 = (v5909 - v6504)
  t129 = (v6528 * v6520)
  t130 = (v6534 - v6530)
  t131 = (v6550 + v6542)
  t132 = (v6530 + v6504)
  t133 = (v6520 - v6530)
  t134 = (v6564 + v6560)
  t135 = (v6566 - v6560)
  t136 = (v6819 + v6390)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v2403)
  t201 = extract<55:48>(v2403)
  t202 = extract<47:40>(v2403)
  t203 = extract<39:32>(v2403)
  t204 = extract<31:24>(v2403)
  t205 = extract<23:16>(v2403)
  t206 = extract<15:8>(v2403)
  t207 = extract<63:56>(v2059)
  t208 = extract<55:48>(v2059)
  t209 = extract<47:40>(v2059)
  t210 = extract<39:32>(v2059)
  t211 = extract<31:24>(v2059)
  t212 = extract<23:16>(v2059)
  t213 = extract<15:8>(v2059)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2820)
  t222 = extract<55:48>(v2820)
  t223 = extract<47:40>(v2820)
  t224 = extract<39:32>(v2820)
  t225 = extract<31:24>(v2820)
  t226 = extract<23:16>(v2820)
  t227 = extract<15:8>(v2820)
  t228 = extract<63:56>(v2922)
  t229 = extract<55:48>(v2922)
  t230 = extract<47:40>(v2922)
  t231 = extract<39:32>(v2922)
  t232 = extract<31:24>(v2922)
  t233 = extract<23:16>(v2922)
  t234 = extract<15:8>(v2922)
  t235 = (v3149 - v3156)
  t236 = (extract<31:0>(v3168) & extract<31:0>(v3096))
  t237 = extract<63:56>(v3178)
  t238 = extract<55:48>(v3178)
  t239 = extract<47:40>(v3178)
  t240 = extract<39:32>(v3178)
  t241 = extract<31:24>(v3170)
  t242 = extract<23:16>(v3170)
  t243 = extract<15:8>(v3170)
  t244 = extract<63:56>(v3269)
  t245 = extract<55:48>(v3269)
  t246 = extract<47:40>(v3269)
  t247 = extract<39:32>(v3269)
  t248 = extract<31:24>(v3269)
  t249 = extract<23:16>(v3269)
  t250 = extract<15:8>(v3269)
  t251 = extract<63:56>(v3297)
  t252 = extract<55:48>(v3297)
  t253 = extract<47:40>(v3297)
  t254 = extract<39:32>(v3297)
  t255 = extract<31:24>(v3297)
  t256 = extract<23:16>(v3297)
  t257 = extract<15:8>(v3297)
  t258 = extract<63:56>(v3318)
  t259 = extract<55:48>(v3318)
  t260 = extract<47:40>(v3318)
  t261 = extract<39:32>(v3318)
  t262 = extract<31:24>(v3318)
  t263 = extract<23:16>(v3318)
  t264 = extract<15:8>(v3318)
  t265 = extract<63:56>(v3339)
  t266 = extract<55:48>(v3339)
  t267 = extract<47:40>(v3339)
  t268 = extract<39:32>(v3339)
  t269 = extract<31:24>(v3339)
  t270 = extract<23:16>(v3339)
  t271 = extract<15:8>(v3339)
  t272 = extract<63:56>(v5264)
  t273 = extract<55:48>(v5264)
  t274 = extract<47:40>(v5264)
  t275 = extract<39:32>(v5264)
  t276 = extract<31:24>(v5264)
  t277 = extract<23:16>(v5264)
  t278 = extract<15:8>(v5264)
  t279 = extract<31:0>(v5287)
  t280 = (v5296 | 0x1ffffff)
  t281 = (0x1ffffff + extract<31:0>(v5287))
  t282 = (v5307 - v5299)
  t283 = extract<31:0>(v5283)
  t284 = (v5334 & 0x7ffffff)
  t285 = (v5354 & 0x7ffffff)
  t286 = (v5365 & 0x7ffffff)
  t287 = (v5316 & 0x7ffffff)
  t288 = extract<31:0>((0xffffffffffffffff + v5283))
  t289 = (v5384 & 0x7ffffff)
  t290 = (v5357 - v5387)
  t291 = (extract<31:0>(v5287) + extract<31:0>(v5412))
  t292 = (v5414 + 0x1ffffff)
  t293 = (v5423 & 0x7ffffff)
  t294 = (v5299 + extract<31:0>(v5412))
  t295 = (v5440 & 0x7ffffff)
  t296 = (extract<31:0>(v5463) & extract<31:0>(v5412))
  t297 = (v5376 - v5432)
  t298 = (extract<31:0>(v5488) | v5465)
  t299 = (v5432 - v5368)
  t300 = -(extract<31:0>(v5506))
  t301 = extract<63:56>(v6390)
  t302 = extract<55:48>(v6390)
  t303 = extract<47:40>(v6390)
  t304 = extract<39:32>(v6390)
  t305 = extract<31:24>(v6390)
  t306 = extract<23:16>(v6390)
  t307 = extract<15:8>(v6390)
  t308 = extract<63:56>(v5677)
  t309 = extract<55:48>(v5677)
  t310 = extract<47:40>(v5677)
  t311 = extract<39:32>(v5677)
  t312 = extract<31:24>(v5677)
  t313 = extract<23:16>(v5677)
  t314 = extract<15:8>(v5677)
  t315 = extract<63:56>(v5795)
  t316 = extract<55:48>(v5795)
  t317 = extract<47:40>(v5795)
  t318 = extract<39:32>(v5795)
  t319 = extract<31:24>(v5795)
  t320 = extract<23:16>(v5795)
  t321 = extract<15:8>(v5795)
  t322 = extract<63:56>(v5845)
  t323 = extract<55:48>(v5845)
  t324 = extract<47:40>(v5845)
  t325 = extract<39:32>(v5845)
  t326 = extract<31:24>(v5845)
  t327 = extract<23:16>(v5845)
  t328 = extract<15:8>(v5845)
  t329 = extract<63:56>(v6073)
  t330 = extract<55:48>(v6073)
  t331 = extract<47:40>(v6073)
  t332 = extract<39:32>(v6073)
  t333 = extract<31:24>(v6073)
  t334 = extract<23:16>(v6073)
  t335 = extract<15:8>(v6073)
  t336 = extract<63:56>(v6594)
  t337 = extract<55:48>(v6594)
  t338 = extract<47:40>(v6594)
  t339 = extract<39:32>(v6594)
  t340 = extract<31:24>(v6594)
  t341 = extract<23:16>(v6594)
  t342 = extract<15:8>(v6594)
  t343 = extract<7:0>(v6893)
  t344 = (0x2 * extract<7:0>(v6893))
  t345 = (0x3 * extract<7:0>(v6893))
  t346 = (0x4 * extract<7:0>(v6893))
  t347 = (0x5 * extract<7:0>(v6893))
  t348 = (0x6 * extract<7:0>(v6893))
  t349 = (0x7 * extract<7:0>(v6893))
  t350 = (0x8 * extract<7:0>(v6893))
  t351 = (0x9 * extract<7:0>(v6893))
  t352 = (0xa * extract<7:0>(v6893))
  t353 = (0xb * extract<7:0>(v6893))
  t354 = (0xc * extract<7:0>(v6893))
  t355 = (0xd * extract<7:0>(v6893))
  t356 = (0xe * extract<7:0>(v6893))
  t357 = (0xf * extract<7:0>(v6893))
  t358 = (0x10 * extract<7:0>(v6893))
  t359 = (0x11 * extract<7:0>(v6893))
  t360 = (0x12 * extract<7:0>(v6893))
  t361 = (0x13 * extract<7:0>(v6893))
  t362 = (0x14 * extract<7:0>(v6893))
  t363 = (0x15 * extract<7:0>(v6893))
  t364 = (0x16 * extract<7:0>(v6893))
  t365 = (0x17 * extract<7:0>(v6893))
  t366 = (0x18 * extract<7:0>(v6893))
  t367 = (0x19 * extract<7:0>(v6893))
  t368 = (0x1a * extract<7:0>(v6893))
  t369 = (0x1b * extract<7:0>(v6893))
  t370 = (0x1c * extract<7:0>(v6893))
  t371 = (0x1d * extract<7:0>(v6893))
  t372 = (0x1e * extract<7:0>(v6893))
  t373 = (0x1f * extract<7:0>(v6893))
  t374 = (0x20 * extract<7:0>(v6893))
  t375 = (0x21 * extract<7:0>(v6893))
  t376 = (0x22 * extract<7:0>(v6893))
  t377 = (0x23 * extract<7:0>(v6893))
  t378 = (0x24 * extract<7:0>(v6893))
  t379 = (0x25 * extract<7:0>(v6893))
  t380 = (0x26 * extract<7:0>(v6893))
  t381 = (0x27 * extract<7:0>(v6893))
  t382 = (0x28 * extract<7:0>(v6893))
  t383 = (0x29 * extract<7:0>(v6893))
  t384 = (0x2a * extract<7:0>(v6893))
  t385 = (0x2b * extract<7:0>(v6893))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425e31f7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b9c0cf: mov rbp, rsp
    rbp = v2796;

    // 0x142b9c0d9: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x142b9c0de: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142b9c0ea: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2757;

    // 0x142b9c0f9: mov rdx, rax
    rdx = v2835;

    // 0x142b9c0fc: sub rdx, rcx
    rdx = t1;

    // 0x142b9c0ff: mov rdi, rdx
    rdi = v2839;

    // 0x142b9c12f: mov rsi, r8
    rsi = v2818;

    // 0x142b9c132: xor rsi, rdx
    rsi = t2;

    // 0x142b9c135: imul rsi, rdx
    rsi = t3;

    // 0x142b9c139: mov rcx, rsi
    rcx = v2893;

    // 0x142b9c13c: shr rcx, 0x3c
    rcx = t4;

    // 0x142b9c140: mov r11, rsi
    r11 = v2893;

    // 0x142b9c143: shr r11, 0x20
    r11 = t5;

    // 0x142b9c147: shr r11, cl
    r11 = t6;

    // 0x142b9c14a: imul rdi, rbx
    rdi = v2847;

    // 0x142b9c155: xor r11, rsi
    r11 = t7;

    // 0x142b9c158: imul r11, rdx
    r11 = t8;

    // 0x142b9c166: mov rsi, r8
    rsi = v2818;

    // 0x142b9c169: xor rsi, rdx
    rsi = t9;

    // 0x142b9c16c: imul rsi, rdx
    rsi = t10;

    // 0x142b9c170: mov rcx, rsi
    rcx = v2959;

    // 0x142b9c173: shr rcx, 0x3c
    rcx = t11;

    // 0x142b9c177: mov rdi, rsi
    rdi = v2959;

    // 0x142b9c17a: shr rdi, 0x20
    rdi = t12;

    // 0x142b9c17e: shr rdi, cl
    rdi = t13;

    // 0x142b9c181: xor rdi, rsi
    rdi = t14;

    // 0x142b9c184: imul rdi, rdx
    rdi = t15;

    // 0x142b9c188: xor rdi, r11
    rdi = t16;

    // 0x142b9c195: xor rsi, rdi
    rsi = t17;

    // 0x142b9c1a2: mov rdi, r8
    rdi = v2818;

    // 0x142b9c1a5: xor rdi, rdx
    rdi = t18;

    // 0x142b9c1a8: imul rdi, rdx
    rdi = t19;

    // 0x142b9c1ac: mov rcx, rdi
    rcx = v3026;

    // 0x142b9c1af: shr rcx, 0x3c
    rcx = t20;

    // 0x142b9c1b3: mov r9, rdi
    r9 = v3026;

    // 0x142b9c1b6: shr r9, 0x20
    r9 = t21;

    // 0x142b9c1ba: shr r9, cl
    r9 = t22;

    // 0x142b9c1bd: xor r9, rdi
    r9 = t23;

    // 0x142b9c1c0: imul r9, rdx
    r9 = t24;

    // 0x142b9c1c4: xor r9, r11
    r9 = t25;

    // 0x142b9c1d1: xor rcx, r9
    rcx = t26;

    // 0x142b9c1d6: or rcx, rsi
    rcx = t27;

    // 0x142b9c1d9: sete dl
    rdx = t28;

    // 0x142b9c1e6: mov rdi, r8
    rdi = v2818;

    // 0x142b9c1e9: xor rdi, rsi
    rdi = t29;

    // 0x142b9c1ec: imul rdi, rsi
    rdi = t30;

    // 0x142b9c1f0: mov rcx, rdi
    rcx = v3109;

    // 0x142b9c1f3: shr rcx, 0x3c
    rcx = t31;

    // 0x142b9c1f7: mov r9, rdi
    r9 = v3109;

    // 0x142b9c1fa: shr r9, 0x20
    r9 = t32;

    // 0x142b9c1fe: shr r9, cl
    r9 = t33;

    // 0x142b9c201: xor r9, rdi
    r9 = t34;

    // 0x142b9c204: imul r9, rsi
    r9 = t35;

    // 0x142b9c208: xor r9, r11
    r9 = t36;

    // 0x142b9c21d: sete cl
    rcx = t37;

    // 0x142b9c220: and ecx, edx
    rcx = t38;

    // 0x142b9c222: mov r14, rcx
    r14 = v3171;

    // 0x142b9c263: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142b9c26b: mov r10, rdi
    r10 = v3236;

    // 0x142b9c285: imul r10, r14
    r10 = t39;

    // 0x142b9c289: mov r13, r14
    r13 = v3178;

    // 0x142b9c297: sub rdx, r10
    rdx = t40;

    // 0x142b9c2a1: mov r10, rdx
    r10 = v3297;

    // 0x142b9c2a4: sub r10, r9
    r10 = t41;

    // 0x142b9c2ae: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x142b9c2b6: add rdx, r10
    rdx = t42;

    // 0x142b9c2c0: imul rcx, rbx
    rcx = v3208;

    // 0x142b9c2dc: mov r9, rsi
    r9 = v3182;

    // 0x142b9c2e2: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142b9c30b: add r9, rsi
    r9 = v3449;

    // 0x142b9c315: mov rsi, rdi
    rsi = v3236;

    // 0x142b9c326: mov rax, rsi
    rax = v3482;

    // 0x142b9c32c: mov rcx, rax
    rcx = v3493;

    // 0x142b9c369: add rax, rcx
    rax = v3498;

    // 0x142b9c379: mov r10, rax
    r10 = v3562;

    // 0x142b9c37f: add r10, r10
    r10 = v3582;

    // 0x142b9c382: lea rcx, [rax + r9]
    rcx = v3578;

    // 0x142b9c386: mov r15, rcx
    r15 = v3597;

    // 0x142b9c389: sub rcx, r10
    rcx = v3597;

    // 0x142b9c38f: mov r10, rax
    r10 = v3562;

    // 0x142b9c3d8: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142b9c3ea: mov rax, r10
    rax = v3725;

    // 0x142b9c40a: mov rsi, rax
    rsi = v3786;

    // 0x142b9c40d: imul r9, rbx
    r9 = v3776;

    // 0x142b9c41b: xor r8, rax
    r8 = t43;

    // 0x142b9c41e: imul r8, rax
    r8 = t44;

    // 0x142b9c422: mov rcx, r8
    rcx = v3809;

    // 0x142b9c425: shr rcx, 0x3c
    rcx = t45;

    // 0x142b9c429: mov rdx, r8
    rdx = v3809;

    // 0x142b9c42c: shr rdx, 0x20
    rdx = t46;

    // 0x142b9c430: shr rdx, cl
    rdx = t47;

    // 0x142b9c43d: xor rdx, r8
    rdx = t48;

    // 0x142b9c440: imul rdx, rax
    rdx = t49;

    // 0x142b9c444: xor rdx, r11
    rdx = t50;

    // 0x142b9c451: mov r9, rdi
    r9 = v3236;

    // 0x142b9c454: xor r9, r8
    r9 = v3875;

    // 0x142b9c45b: mov rcx, r9
    rcx = v3886;

    // 0x142b9c462: mov rsi, r9
    rsi = v3886;

    // 0x142b9c476: add rax, rdx
    rax = t51;

    // 0x142b9c48a: mov r9, rdi
    r9 = v3236;

    // 0x142b9c48d: xor r9, r8
    r9 = v3936;

    // 0x142b9c494: mov rcx, r9
    rcx = v3947;

    // 0x142b9c49b: mov rdx, r9
    rdx = v3947;

    // 0x142b9c4b9: mov r9, rdi
    r9 = v3236;

    // 0x142b9c4bc: xor r9, r8
    r9 = v3994;

    // 0x142b9c4c3: mov rcx, r9
    rcx = v4005;

    // 0x142b9c4ca: mov r11, r9
    r11 = v4005;

    // 0x142b9c4e1: mov rsi, rcx
    rsi = v4036;

    // 0x142b9c509: imul rax, r13
    rax = t52;

    // 0x142b9c50d: mov r15, qword ptr [rbp - 0x10]
    r15 = v2833;

    // 0x142b9c524: sub r13, rax
    r13 = t53;

    // 0x142b9c527: imul r13, rcx
    r13 = v4122;

    // 0x142b9c52b: mov rcx, rsi
    rcx = v4043;

    // 0x142b9c53f: mov r9, rdi
    r9 = v3236;

    // 0x142b9c542: xor r9, r8
    r9 = v4145;

    // 0x142b9c549: mov rcx, r9
    rcx = v4156;

    // 0x142b9c550: mov r11, r9
    r11 = v4156;

    // 0x142b9c589: mov r11, rsi
    r11 = v4236;

    // 0x142b9c59a: mov r8, rdi
    r8 = v3236;

    // 0x142b9c59d: xor r8, rsi
    r8 = v4256;

    // 0x142b9c5a4: mov rcx, r8
    rcx = v4267;

    // 0x142b9c5ab: mov r9, r8
    r9 = v4267;

    // 0x142b9c5bf: add r13, rax
    r13 = t54;

    // 0x142b9c5c2: sub r9, r13
    r9 = t55;

    // 0x142b9c5cf: add rax, r9
    rax = t56;

    // 0x142b9c5e0: mov r9, rdi
    r9 = v3236;

    // 0x142b9c5e3: xor r9, rsi
    r9 = v4344;

    // 0x142b9c5ea: mov rcx, r9
    rcx = v4355;

    // 0x142b9c5f1: mov r8, r9
    r8 = v4355;

    // 0x142b9c605: sub r12, r13
    r12 = t57;

    // 0x142b9c608: sub r12, rax
    r12 = v4386;

    // 0x142b9c61c: mov r11, rdi
    r11 = v3236;

    // 0x142b9c61f: xor r11, r9
    r11 = v4413;

    // 0x142b9c626: mov rcx, r11
    rcx = v4424;

    // 0x142b9c62d: mov rsi, r11
    rsi = v4424;

    // 0x142b9c64b: mov r11, rdi
    r11 = v3236;

    // 0x142b9c64e: xor r11, r9
    r11 = v4471;

    // 0x142b9c655: mov rcx, r11
    rcx = v4482;

    // 0x142b9c65c: mov rbx, r11
    rbx = v4482;

    // 0x142b9c6ac: mov r9, rdi
    r9 = v3236;

    // 0x142b9c6af: xor r9, r8
    r9 = v4582;

    // 0x142b9c6b6: mov rcx, r9
    rcx = v4593;

    // 0x142b9c6bd: mov r11, r9
    r11 = v4593;

    // 0x142b9c6f0: xor rdi, r8
    rdi = v4666;

    // 0x142b9c6f7: mov rcx, rdi
    rcx = v4675;

    // 0x142b9c6fe: mov r11, rdi
    r11 = v4675;

    // 0x142b9c722: mov rcx, r11
    rcx = v4735;

    // 0x142b9c725: sub rcx, r13
    rcx = t58;

    // 0x142b9c728: sub rcx, rax
    rcx = v4755;

    // 0x142b9c72b: sub rcx, r12
    rcx = v4763;

    // 0x142b9c738: add rsi, rcx
    rsi = t59;

    // 0x142b9c73b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2673;

    // 0x142b9c73f: mov rdi, qword ptr [rcx + 0x1a0]
    rdi = v2742;

    // 0x142b9c750: mov r8, rdi
    r8 = v4791;

    // 0x142b9c75a: mov rcx, r8
    rcx = v4804;

    // 0x142b9c761: mov r9, r8
    r9 = v4804;

    // 0x142b9c778: mov r15, rdi
    r15 = v4791;

    // 0x142b9c782: mov rcx, r15
    rcx = v4851;

    // 0x142b9c789: mov r8, r15
    r8 = v4851;

    // 0x142b9c7ab: mov rbx, rdi
    rbx = v4791;

    // 0x142b9c7b5: mov rcx, rbx
    rcx = v4913;

    // 0x142b9c7bc: mov r15, rbx
    r15 = v4913;

    // 0x142b9c801: mov r11, rdi
    r11 = v4791;

    // 0x142b9c80b: mov rcx, r11
    rcx = v5009;

    // 0x142b9c812: mov r14, r11
    r14 = v5009;

    // 0x142b9c851: mov rcx, rdi
    rcx = v5088;

    // 0x142b9c858: mov r11, rdi
    r11 = v5088;

    // 0x142b9c870: mov rcx, r11
    rcx = v5128;

    // 0x142b9c873: sub rcx, r13
    rcx = t60;

    // 0x142b9c876: sub rcx, rax
    rcx = v5148;

    // 0x142b9c879: sub rcx, r12
    rcx = v5156;

    // 0x142b9c87c: sub rcx, rsi
    rcx = v5164;

    // 0x142b9c889: add rdi, rcx
    rdi = t61;

    // 0x142b9c88c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2673;

    // 0x142b9c890: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x142b9c897: add r13, rcx
    r13 = t62;

    // 0x142b9c89a: add r13, rax
    r13 = v5205;

    // 0x142b9c89d: add r13, r12
    r13 = v5213;

    // 0x142b9c8a0: add r13, rsi
    r13 = v5221;

    // 0x142b9c8ad: add rax, r13
    rax = t63;

    // 0x142b9c8b4: mov r13, rdx
    r13 = v5072;

    // 0x142b9c8bb: add rax, rdi
    rax = v5239;

    // 0x142b9c8c2: mov r10, qword ptr [r14 + 0x88]
    r10 = v2058;

    // 0x142b9c8c9: mov rdx, r10
    rdx = v5283;

    // 0x142b9c8cc: shr rdx, 0x1b
    rdx = t64;

    // 0x142b9c8d5: mov esi, edx
    rsi = t65;

    // 0x142b9c8d7: or esi, edi
    rsi = t66;

    // 0x142b9c8d9: add edi, edx
    rdi = t67;

    // 0x142b9c8db: sub edi, esi
    rdi = t68;

    // 0x142b9c8dd: mov ecx, edi
    rcx = t68;

    // 0x142b9c8df: shl rdi, 0x1b
    rdi = t69;

    // 0x142b9c8e3: mov eax, r10d
    rax = t70;

    // 0x142b9c8e6: and eax, 0x7ffffff
    rax = t71;

    // 0x142b9c8eb: or rax, rdi
    rax = t72;

    // 0x142b9c8f4: mov ebx, r10d
    rbx = t73;

    // 0x142b9c8f7: and ebx, r11d
    rbx = t74;

    // 0x142b9c8fa: mov edi, edx
    rdi = t75;

    // 0x142b9c8fc: and edi, r11d
    rdi = t76;

    // 0x142b9c8ff: and ecx, r11d
    rcx = t77;

    // 0x142b9c902: lea r9d, [r10 - 1]
    r9 = t78;

    // 0x142b9c906: and r9d, r11d
    r9 = t79;

    // 0x142b9c915: seta r11b
    r11 = t80;

    // 0x142b9c919: add edx, r11d
    rdx = t81;

    // 0x142b9c91c: add edx, 0x1ffffff
    rdx = t82;

    // 0x142b9c922: and edx, r15d
    rdx = t83;

    // 0x142b9c925: add esi, r11d
    rsi = t84;

    // 0x142b9c930: sete bl
    rbx = t85;

    // 0x142b9c933: and ebx, r11d
    rbx = t86;

    // 0x142b9c93a: seta sil
    rsi = t87;

    // 0x142b9c93e: or esi, ebx
    rsi = t88;

    // 0x142b9c942: sbb si, 0
    rsi = t89;

    // 0x142b9c946: neg esi
    rsi = t90;

    // 0x142b9c948: shl rsi, 0x36
    rsi = t91;

    // 0x142b9c956: and rax, rcx
    rax = t92;

    // 0x142b9c959: or rax, rsi
    rax = t93;

    // 0x142b9c95c: mov r12, qword ptr [r14 + 8]
    r12 = v2048;

    // 0x142b9c960: sub r12, rax
    r12 = t94;

    // 0x142b9c963: mov rcx, r12
    rcx = v5548;

    // 0x142b9c966: mov r8, qword ptr [rbp - 0x48]
    r8 = v3178;

    // 0x142b9c96a: imul rcx, r8
    rcx = t95;

    // 0x142b9c96e: mov rdx, qword ptr [r14 + 0x158]
    rdx = v2059;

    // 0x142b9c975: sub rdx, rax
    rdx = t96;

    // 0x142b9c978: add rax, rcx
    rax = t97;

    // 0x142b9c97b: sub rdx, rcx
    rdx = t98;

    // 0x142b9c97e: sub r12, rcx
    r12 = t99;

    // 0x142b9c981: mov r15, qword ptr [rbp - 0x40]
    r15 = v4236;

    // 0x142b9c985: mov rcx, r15
    rcx = v5598;

    // 0x142b9c988: mov r11, qword ptr [rbp - 0x50]
    r11 = v4102;

    // 0x142b9c98c: or rcx, r11
    rcx = v5602;

    // 0x142b9c993: imul rdx, rcx
    rdx = v5582;

    // 0x142b9c997: add rax, rdx
    rax = t100;

    // 0x142b9c99a: sub r12, rdx
    r12 = t101;

    // 0x142b9c99d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4706;

    // 0x142b9c9a1: or rbx, qword ptr [rbp - 0x60]
    rbx = v4556;

    // 0x142b9c9a5: mov rcx, rbx
    rcx = v5644;

    // 0x142b9c9a8: or rcx, r13
    rcx = v5251;

    // 0x142b9c9af: mov r9, rcx
    r9 = v5653;

    // 0x142b9c9b6: add r12, rax
    r12 = v5626;

    // 0x142b9c9b9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2833;

    // 0x142b9c9c4: mov rax, r10
    rax = v5283;

    // 0x142b9c9c7: shr rax, cl
    rax = t102;

    // 0x142b9c9ca: mov r14, qword ptr [r14 + 0x30]
    r14 = v2050;

    // 0x142b9c9ce: sub r14, rax
    r14 = t103;

    // 0x142b9c9d1: mov rcx, r14
    rcx = v5704;

    // 0x142b9c9d4: imul rcx, r8
    rcx = t104;

    // 0x142b9c9e5: sub rsi, rax
    rsi = t105;

    // 0x142b9c9e8: sub rsi, rcx
    rsi = t106;

    // 0x142b9c9f5: add rdi, rsi
    rdi = t107;

    // 0x142b9c9f8: sub r14, rcx
    r14 = t108;

    // 0x142b9c9fb: add rcx, rax
    rcx = t109;

    // 0x142b9c9fe: mov r13, qword ptr [rbp - 0x30]
    r13 = v5604;

    // 0x142b9ca02: imul rdi, r13
    rdi = v5745;

    // 0x142b9ca06: add rcx, rdi
    rcx = t110;

    // 0x142b9ca09: sub r14, rdi
    r14 = t111;

    // 0x142b9ca10: add r14, rcx
    r14 = v5775;

    // 0x142b9ca13: sub r10, rax
    r10 = t112;

    // 0x142b9ca16: mov r9, r8
    r9 = v5558;

    // 0x142b9ca19: or r9, r11
    r9 = t113;

    // 0x142b9ca1c: or r9, r15
    r9 = v5813;

    // 0x142b9ca1f: or r9, rbx
    r9 = v5820;

    // 0x142b9ca22: or r9, qword ptr [rbp - 0x28]
    r9 = v5827;

    // 0x142b9ca26: imul r9, r10
    r9 = t114;

    // 0x142b9ca2a: add r9, rax
    r9 = t115;

    // 0x142b9ca3b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2673;

    // 0x142b9ca3f: mov rcx, qword ptr [rdi + 0xe8]
    rcx = v2051;

    // 0x142b9ca46: sub rcx, rax
    rcx = t116;

    // 0x142b9ca53: add r8, rcx
    r8 = t117;

    // 0x142b9ca56: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4212;

    // 0x142b9ca64: mov sil, byte ptr [rbp - 4]
    rsi = t118;

    // 0x142b9ca72: mov r11, qword ptr [rdi + 0x170]
    r11 = v2049;

    // 0x142b9ca79: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2820;

    // 0x142b9ca7d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2922;

    // 0x142b9ca88: setne cl
    rcx = t119;

    // 0x142b9ca8b: or cl, sil
    rcx = t119;

    // 0x142b9ca8e: and cl, dl
    rcx = t120;

    // 0x142b9ca93: or rcx, qword ptr [rbp - 0x38]
    rcx = v5653;

    // 0x142b9caa8: add rdx, rcx
    rdx = v5948;

    // 0x142b9caaf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3725;

    // 0x142b9cab3: add rcx, qword ptr [rbp - 0xb0]
    rcx = t121;

    // 0x142b9caba: mov rax, qword ptr [rbp - 0xb8]
    rax = v3297;

    // 0x142b9cac1: add rax, qword ptr [rbp - 0xc0]
    rax = t122;

    // 0x142b9cac8: imul rcx, r13
    rcx = v5977;

    // 0x142b9cacc: sub rax, rcx
    rax = t123;

    // 0x142b9cacf: mov rsi, rcx
    rsi = v5995;

    // 0x142b9cad6: mov rdx, rax
    rdx = v6009;

    // 0x142b9cad9: mov rax, qword ptr [rbp - 0xd8]
    rax = v3269;

    // 0x142b9cae0: add rax, qword ptr [rbp - 0xd0]
    rax = t124;

    // 0x142b9cae7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3339;

    // 0x142b9caee: sub rcx, rsi
    rcx = t125;

    // 0x142b9caf1: add rax, rsi
    rax = t126;

    // 0x142b9caf4: sub rcx, rdx
    rcx = v6027;

    // 0x142b9caf7: add rax, rdx
    rax = v6035;

    // 0x142b9cb04: add r15, rax
    r15 = t127;

    // 0x142b9cb0c: add r15, rcx
    r15 = v6061;

    // 0x142b9cb37: mov r8, rdi
    r8 = v5915;

    // 0x142b9cb46: mov rcx, rdi
    rcx = v5915;

    // 0x142b9cb7a: mov rax, rdi
    rax = v5915;

    // 0x142b9cbae: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3461;

    // 0x142b9cbb5: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3838;

    // 0x142b9cbc8: mov r8, qword ptr [rbp - 0x70]
    r8 = v5264;

    // 0x142b9cbcc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2673;

    // 0x142b9cbe2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5956;

    // 0x142b9cbf4: mov r12, rdx
    r12 = v6392;

    // 0x142b9cc24: sub r11, r10
    r11 = t128;

    // 0x142b9cc27: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3178;

    // 0x142b9cc2b: imul rdx, r11
    rdx = t129;

    // 0x142b9cc32: sub rax, rdx
    rax = t130;

    // 0x142b9cc3f: add rcx, rax
    rcx = t131;

    // 0x142b9cc42: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6552;

    // 0x142b9cc47: lea rax, [rdx + r10]
    rax = t132;

    // 0x142b9cc4b: sub r11, rdx
    r11 = t133;

    // 0x142b9cc4e: add rax, rcx
    rax = t134;

    // 0x142b9cc51: sub r11, rcx
    r11 = t135;

    // 0x142b9cc59: add r11, rax
    r11 = v6574;

    // 0x142b9cc9a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4735;

    // 0x142b9cca1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5128;

    // 0x142b9ccb9: mov rdx, rcx
    rdx = v6674;

    // 0x142b9ccc9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5072;

    // 0x142b9ccd1: add rcx, rax
    rcx = v6686;

    // 0x142b9cce6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4102;

    // 0x142b9ccea: imul rax, rcx
    rax = v6719;

    // 0x142b9ccff: imul rdx, rcx
    rdx = v6729;

    // 0x142b9cd03: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4236;

    // 0x142b9cd07: or rsi, qword ptr [rbp - 0x60]
    rsi = v4556;

    // 0x142b9cd1c: or rdi, qword ptr [rbp - 0x58]
    rdi = v4706;

    // 0x142b9cd20: sub rdx, rsi
    rdx = v6737;

    // 0x142b9cd3b: add rax, rsi
    rax = v6793;

    // 0x142b9cd3e: add rax, rcx
    rax = v6801;

    // 0x142b9cd4e: add rcx, r8
    rcx = t136;

    // 0x142b9cd58: pop rbp
    rbp = v2057;

    // 0x1403a4db0: mov rsp, r12
    rsp = v6462;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5677;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5795;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5845;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6438;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6073;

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
    rdx = v6594;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a4dc0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee77 = t144;
    *(uint8_t*)0x7fff001fee76 = t145;
    *(uint8_t*)0x7fff001fee75 = t146;
    *(uint8_t*)0x7fff001fee74 = t147;
    *(uint8_t*)0x7fff001fee73 = t148;
    *(uint8_t*)0x7fff001fee72 = t149;
    *(uint8_t*)0x7fff001fee71 = t150;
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
    *(uint8_t*)0x7fff001fee97 = t151;
    *(uint8_t*)0x7fff001fee96 = t152;
    *(uint8_t*)0x7fff001fee95 = t153;
    *(uint8_t*)0x7fff001fee94 = t154;
    *(uint8_t*)0x7fff001fee93 = t155;
    *(uint8_t*)0x7fff001fee92 = t156;
    *(uint8_t*)0x7fff001fee91 = t157;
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
    *(uint8_t*)0x7fff001feecf = t158;
    *(uint8_t*)0x7fff001feece = t159;
    *(uint8_t*)0x7fff001feecd = t160;
    *(uint8_t*)0x7fff001feecc = t161;
    *(uint8_t*)0x7fff001feecb = t162;
    *(uint8_t*)0x7fff001feeca = t163;
    *(uint8_t*)0x7fff001feec9 = t164;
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
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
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
    *(uint8_t*)0x7fff001fef2f = t172;
    *(uint8_t*)0x7fff001fef2e = t173;
    *(uint8_t*)0x7fff001fef2d = t174;
    *(uint8_t*)0x7fff001fef2c = t175;
    *(uint8_t*)0x7fff001fef2b = t176;
    *(uint8_t*)0x7fff001fef2a = t177;
    *(uint8_t*)0x7fff001fef29 = t178;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t179;
    *(uint8_t*)0x7fff001fef3e = t180;
    *(uint8_t*)0x7fff001fef3d = t181;
    *(uint8_t*)0x7fff001fef3c = t182;
    *(uint8_t*)0x7fff001fef3b = t183;
    *(uint8_t*)0x7fff001fef3a = t184;
    *(uint8_t*)0x7fff001fef39 = t185;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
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
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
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
    *(uint8_t*)0x7fff001fef97 = t200;
    *(uint8_t*)0x7fff001fef96 = t201;
    *(uint8_t*)0x7fff001fef95 = t202;
    *(uint8_t*)0x7fff001fef94 = t203;
    *(uint8_t*)0x7fff001fef93 = t204;
    *(uint8_t*)0x7fff001fef92 = t205;
    *(uint8_t*)0x7fff001fef91 = t206;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t207;
    *(uint8_t*)0x7fff001fef9e = t208;
    *(uint8_t*)0x7fff001fef9d = t209;
    *(uint8_t*)0x7fff001fef9c = t210;
    *(uint8_t*)0x7fff001fef9b = t211;
    *(uint8_t*)0x7fff001fef9a = t212;
    *(uint8_t*)0x7fff001fef99 = t213;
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
    *(uint8_t*)0x7fff001fefb7 = t214;
    *(uint8_t*)0x7fff001fefb6 = t215;
    *(uint8_t*)0x7fff001fefb5 = t216;
    *(uint8_t*)0x7fff001fefb4 = t217;
    *(uint8_t*)0x7fff001fefb3 = t218;
    *(uint8_t*)0x7fff001fefb2 = t219;
    *(uint8_t*)0x7fff001fefb1 = t220;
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

    // 0x140401211: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425e3208: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425e3216: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1425e3228: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1425e323d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142b9c0ce: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b9c0e6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t221;
    *(uint8_t*)0x7fff001fee16 = t222;
    *(uint8_t*)0x7fff001fee15 = t223;
    *(uint8_t*)0x7fff001fee14 = t224;
    *(uint8_t*)0x7fff001fee13 = t225;
    *(uint8_t*)0x7fff001fee12 = t226;
    *(uint8_t*)0x7fff001fee11 = t227;
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x142b9c10c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3ec24e72bd137a79;

    // 0x142b9c11f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3ec24e72bd137a7a;

    // 0x142b9c14e: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t228;
    *(uint8_t*)0x7fff001fed46 = t229;
    *(uint8_t*)0x7fff001fed45 = t230;
    *(uint8_t*)0x7fff001fed44 = t231;
    *(uint8_t*)0x7fff001fed43 = t232;
    *(uint8_t*)0x7fff001fed42 = t233;
    *(uint8_t*)0x7fff001fed41 = t234;
    *(uint64_t*)0x7fff001fed40 = v2922;

    // 0x142b9c215: cmp r9, rcx
    *(bytes<0>*)<sym> = t235;

    // 0x142b9c220: and ecx, edx
    *(bytes<0>*)<sym> = t236;

    // 0x142b9c25c: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x33;
    *(uint8_t*)0x7fff001fed66 = 0xfd;
    *(uint8_t*)0x7fff001fed65 = 0xc7;
    *(uint8_t*)0x7fff001fed64 = 0xed;
    *(uint8_t*)0x7fff001fed63 = 0xcc;
    *(uint8_t*)0x7fff001fed62 = 0x4a;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3218;

    // 0x142b9c271: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xcc;
    *(uint8_t*)0x7fff001fed76 = 0x2;
    *(uint8_t*)0x7fff001fed75 = 0x38;
    *(uint8_t*)0x7fff001fed74 = 0x12;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0xb5;
    *(uint8_t*)0x7fff001fed71 = 0x11;
    *(uint64_t*)0x7fff001fed70 = v3240;

    // 0x142b9c28c: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t237;
    *(uint8_t*)0x7fff001fedee = t238;
    *(uint8_t*)0x7fff001feded = t239;
    *(uint8_t*)0x7fff001fedec = t240;
    *(uint8_t*)0x7fff001fedeb = t241;
    *(uint8_t*)0x7fff001fedea = t242;
    *(uint8_t*)0x7fff001fede9 = t243;
    *(uint64_t*)0x7fff001fede8 = v3178;

    // 0x142b9c290: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t244;
    *(uint8_t*)0x7fff001fed5e = t245;
    *(uint8_t*)0x7fff001fed5d = t246;
    *(uint8_t*)0x7fff001fed5c = t247;
    *(uint8_t*)0x7fff001fed5b = t248;
    *(uint8_t*)0x7fff001fed5a = t249;
    *(uint8_t*)0x7fff001fed59 = t250;
    *(uint64_t*)0x7fff001fed58 = v3269;

    // 0x142b9c29a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t251;
    *(uint8_t*)0x7fff001fed7e = t252;
    *(uint8_t*)0x7fff001fed7d = t253;
    *(uint8_t*)0x7fff001fed7c = t254;
    *(uint8_t*)0x7fff001fed7b = t255;
    *(uint8_t*)0x7fff001fed7a = t256;
    *(uint8_t*)0x7fff001fed79 = t257;
    *(uint64_t*)0x7fff001fed78 = v3297;

    // 0x142b9c2a7: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v3318;

    // 0x142b9c2b9: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t265;
    *(uint8_t*)0x7fff001fed6e = t266;
    *(uint8_t*)0x7fff001fed6d = t267;
    *(uint8_t*)0x7fff001fed6c = t268;
    *(uint8_t*)0x7fff001fed6b = t269;
    *(uint8_t*)0x7fff001fed6a = t270;
    *(uint8_t*)0x7fff001fed69 = t271;
    *(uint64_t*)0x7fff001fed68 = v3339;

    // 0x142b9c2d1: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe224786a06863f2e;

    // 0x142b9c2d4: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0xa9;
    *(uint8_t*)0x7fff001fee26 = 0xc0;
    *(uint8_t*)0x7fff001fee25 = 0x2f;
    *(uint8_t*)0x7fff001fee24 = 0xd0;
    *(uint8_t*)0x7fff001fee23 = 0x32;
    *(uint8_t*)0x7fff001fee22 = 0xf4;
    *(uint8_t*)0x7fff001fee21 = 0xca;
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x142b9c2ea: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x142b9c30e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x9a;
    *(uint8_t*)0x7fff001fed56 = 0x80;
    *(uint8_t*)0x7fff001fed55 = 0xce;
    *(uint8_t*)0x7fff001fed54 = 0x32;
    *(uint8_t*)0x7fff001fed53 = 0x2;
    *(uint8_t*)0x7fff001fed52 = 0x17;
    *(uint8_t*)0x7fff001fed51 = 0x87;
    *(uint64_t*)0x7fff001fed50 = v3461;

    // 0x142b9c3b4: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9c3bc: cmp r15, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9c3d4: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x2d;
    *(uint8_t*)0x7fff001fedce = 0x16;
    *(uint8_t*)0x7fff001fedcd = 0x1e;
    *(uint8_t*)0x7fff001fedcc = 0x81;
    *(uint8_t*)0x7fff001fedcb = 0xe9;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0xfe;
    *(uint64_t*)0x7fff001fedc8 = v3725;

    // 0x142b9c3e0: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3743;

    // 0x142b9c436: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x2d;
    *(uint8_t*)0x7fff001fed8e = 0x16;
    *(uint8_t*)0x7fff001fed8d = 0x1e;
    *(uint8_t*)0x7fff001fed8c = 0x81;
    *(uint8_t*)0x7fff001fed8b = 0xe9;
    *(uint8_t*)0x7fff001fed8a = 0x1;
    *(uint8_t*)0x7fff001fed89 = 0xfe;
    *(uint64_t*)0x7fff001fed88 = v3838;

    // 0x142b9c4e4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x87;
    *(uint8_t*)0x7fff001fed9e = 0x18;
    *(uint8_t*)0x7fff001fed9d = 0xc8;
    *(uint8_t*)0x7fff001fed9c = 0xc8;
    *(uint8_t*)0x7fff001fed9b = 0x5b;
    *(uint8_t*)0x7fff001fed9a = 0x6a;
    *(uint8_t*)0x7fff001fed99 = 0xe8;
    *(uint64_t*)0x7fff001fed98 = v4036;

    // 0x142b9c502: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xe8;
    *(uint8_t*)0x7fff001fed96 = 0xe2;
    *(uint8_t*)0x7fff001fed95 = 0xef;
    *(uint8_t*)0x7fff001fed94 = 0x57;
    *(uint8_t*)0x7fff001fed93 = 0xe9;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0x93;
    *(uint64_t*)0x7fff001fed90 = v4076;

    // 0x142b9c516: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4102;

    // 0x142b9c574: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xe4;
    *(uint8_t*)0x7fff001fedae = 0xc;
    *(uint8_t*)0x7fff001fedad = 0x98;
    *(uint8_t*)0x7fff001fedac = 0x19;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xa4;
    *(uint8_t*)0x7fff001feda9 = 0x7e;
    *(uint64_t*)0x7fff001feda8 = v4212;

    // 0x142b9c58c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4236;

    // 0x142b9c694: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4556;

    // 0x142b9c6e0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x38b3d0cb04f6b12d;

    // 0x142b9c70d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4706;

    // 0x142b9c71b: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xeb;
    *(uint8_t*)0x7fff001feda6 = 0xe4;
    *(uint8_t*)0x7fff001feda5 = 0xcc;
    *(uint8_t*)0x7fff001feda4 = 0x9c;
    *(uint8_t*)0x7fff001feda3 = 0x7e;
    *(uint8_t*)0x7fff001feda2 = 0xec;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4735;

    // 0x142b9c830: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcc24621b7692a78c;

    // 0x142b9c86c: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x46;
    *(uint8_t*)0x7fff001fedb6 = 0x8;
    *(uint8_t*)0x7fff001fedb5 = 0x8d;
    *(uint8_t*)0x7fff001fedb4 = 0xdc;
    *(uint8_t*)0x7fff001fedb3 = 0x1;
    *(uint8_t*)0x7fff001fedb2 = 0x37;
    *(uint8_t*)0x7fff001fedb1 = 0x11;
    *(uint64_t*)0x7fff001fedb0 = v5128;

    // 0x142b9c893: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xc6;
    *(uint8_t*)0x7fff001fedbe = 0x24;
    *(uint8_t*)0x7fff001fedbd = 0x64;
    *(uint8_t*)0x7fff001fedbc = 0xc1;
    *(uint8_t*)0x7fff001fedbb = 0x41;
    *(uint8_t*)0x7fff001fedba = 0x61;
    *(uint8_t*)0x7fff001fedb9 = 0x31;
    *(uint64_t*)0x7fff001fedb8 = v5192;

    // 0x142b9c8b7: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5072;

    // 0x142b9c8be: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t272;
    *(uint8_t*)0x7fff001fedc6 = t273;
    *(uint8_t*)0x7fff001fedc5 = t274;
    *(uint8_t*)0x7fff001fedc4 = t275;
    *(uint8_t*)0x7fff001fedc3 = t276;
    *(uint8_t*)0x7fff001fedc2 = t277;
    *(uint8_t*)0x7fff001fedc1 = t278;
    *(uint64_t*)0x7fff001fedc0 = v5264;

    // 0x142b9c8d5: mov esi, edx
    *(bytes<0>*)<sym> = t279;

    // 0x142b9c8d7: or esi, edi
    *(bytes<0>*)<sym> = t280;

    // 0x142b9c8d9: add edi, edx
    *(bytes<0>*)<sym> = t281;

    // 0x142b9c8db: sub edi, esi
    *(bytes<0>*)<sym> = t282;

    // 0x142b9c8e3: mov eax, r10d
    *(bytes<0>*)<sym> = t283;

    // 0x142b9c8e6: and eax, 0x7ffffff
    *(bytes<0>*)<sym> = t284;

    // 0x142b9c8f4: mov ebx, r10d
    *(bytes<0>*)<sym> = t283;

    // 0x142b9c8f7: and ebx, r11d
    *(bytes<0>*)<sym> = t285;

    // 0x142b9c8fa: mov edi, edx
    *(bytes<0>*)<sym> = t279;

    // 0x142b9c8fc: and edi, r11d
    *(bytes<0>*)<sym> = t286;

    // 0x142b9c8ff: and ecx, r11d
    *(bytes<0>*)<sym> = t287;

    // 0x142b9c902: lea r9d, [r10 - 1]
    *(bytes<0>*)<sym> = t288;

    // 0x142b9c906: and r9d, r11d
    *(bytes<0>*)<sym> = t289;

    // 0x142b9c912: cmp ebx, r9d
    *(bytes<0>*)<sym> = t290;

    // 0x142b9c919: add edx, r11d
    *(bytes<0>*)<sym> = t291;

    // 0x142b9c91c: add edx, 0x1ffffff
    *(bytes<0>*)<sym> = t292;

    // 0x142b9c922: and edx, r15d
    *(bytes<0>*)<sym> = t293;

    // 0x142b9c925: add esi, r11d
    *(bytes<0>*)<sym> = t294;

    // 0x142b9c92a: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t295;

    // 0x142b9c933: and ebx, r11d
    *(bytes<0>*)<sym> = t296;

    // 0x142b9c938: cmp ecx, edx
    *(bytes<0>*)<sym> = t297;

    // 0x142b9c93e: or esi, ebx
    *(bytes<0>*)<sym> = t298;

    // 0x142b9c940: cmp edx, edi
    *(bytes<0>*)<sym> = t299;

    // 0x142b9c946: neg esi
    *(bytes<0>*)<sym> = t300;

    // 0x142b9c98f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5604;

    // 0x142b9c9b2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5653;

    // 0x142b9caab: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5956;

    // 0x142b9cb43: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x142b9cb55: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9cb5c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x214b2e6;

    // 0x142b9cb91: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9cb9e: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9cbbc: mov qword ptr [rsi + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x2d;
    *(uint8_t*)0x7fff001ff00e = 0x16;
    *(uint8_t*)0x7fff001ff00d = 0x1e;
    *(uint8_t*)0x7fff001ff00c = 0x81;
    *(uint8_t*)0x7fff001ff00b = 0xe9;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xfe;
    *(uint64_t*)0x7fff001ff008 = v6355;

    // 0x142b9cbc4: cmp r8d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x1a5eb31;

    // 0x142b9cbd0: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t301;
    *(uint8_t*)0x7fff001fee46 = t302;
    *(uint8_t*)0x7fff001fee45 = t303;
    *(uint8_t*)0x7fff001fee44 = t304;
    *(uint8_t*)0x7fff001fee43 = t305;
    *(uint8_t*)0x7fff001fee42 = t306;
    *(uint8_t*)0x7fff001fee41 = t307;
    *(uint64_t*)0x7fff001fee40 = v6390;

    // 0x142b9cbd3: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v5677;

    // 0x142b9cbd7: mov qword ptr [rdx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
    *(uint64_t*)0x7fff001fee70 = v5795;

    // 0x142b9cbdb: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t322;
    *(uint8_t*)0x7fff001feece = t323;
    *(uint8_t*)0x7fff001feecd = t324;
    *(uint8_t*)0x7fff001feecc = t325;
    *(uint8_t*)0x7fff001feecb = t326;
    *(uint8_t*)0x7fff001feeca = t327;
    *(uint8_t*)0x7fff001feec9 = t328;
    *(uint64_t*)0x7fff001feec8 = v5845;

    // 0x142b9cbe6: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6438;

    // 0x142b9cbed: mov qword ptr [rdx + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t329;
    *(uint8_t*)0x7fff001fef36 = t330;
    *(uint8_t*)0x7fff001fef35 = t331;
    *(uint8_t*)0x7fff001fef34 = t332;
    *(uint8_t*)0x7fff001fef33 = t333;
    *(uint8_t*)0x7fff001fef32 = t334;
    *(uint8_t*)0x7fff001fef31 = t335;
    *(uint64_t*)0x7fff001fef30 = v6073;

    // 0x142b9cc5c: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t336;
    *(uint8_t*)0x7fff001fefb6 = t337;
    *(uint8_t*)0x7fff001fefb5 = t338;
    *(uint8_t*)0x7fff001fefb4 = t339;
    *(uint8_t*)0x7fff001fefb3 = t340;
    *(uint8_t*)0x7fff001fefb2 = t341;
    *(uint8_t*)0x7fff001fefb1 = t342;
    *(uint64_t*)0x7fff001fefb0 = v6594;

    // 0x142b9cc6e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x73;
    *(uint8_t*)0x7fff001fefde = 0x3b;
    *(uint8_t*)0x7fff001fefdd = 0x2a;
    *(uint8_t*)0x7fff001fefdc = 0xfe;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x85;
    *(uint8_t*)0x7fff001fefd9 = 0xa1;
    *(uint64_t*)0x7fff001fefd8 = v6613;

    // 0x142b9cc80: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf4;
    *(uint8_t*)0x7fff001fefe6 = 0x6d;
    *(uint8_t*)0x7fff001fefe5 = 0x5d;
    *(uint8_t*)0x7fff001fefe4 = 0xfa;
    *(uint8_t*)0x7fff001fefe3 = 0x19;
    *(uint8_t*)0x7fff001fefe2 = 0xd5;
    *(uint8_t*)0x7fff001fefe1 = 0x63;
    *(uint64_t*)0x7fff001fefe0 = v6626;

    // 0x142b9cc92: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x89;
    *(uint8_t*)0x7fff001fefee = 0x76;
    *(uint8_t*)0x7fff001fefed = 0x5c;
    *(uint8_t*)0x7fff001fefec = 0x7b;
    *(uint8_t*)0x7fff001fefeb = 0x55;
    *(uint8_t*)0x7fff001fefea = 0xe3;
    *(uint8_t*)0x7fff001fefe9 = 0x3f;
    *(uint64_t*)0x7fff001fefe8 = v6639;

    // 0x142b9ccd4: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0xdf;
    *(uint8_t*)0x7fff001feff6 = 0xf3;
    *(uint8_t*)0x7fff001feff5 = 0xc7;
    *(uint8_t*)0x7fff001feff4 = 0x35;
    *(uint8_t*)0x7fff001feff3 = 0xd7;
    *(uint8_t*)0x7fff001feff2 = 0xc0;
    *(uint8_t*)0x7fff001feff1 = 0x66;
    *(uint64_t*)0x7fff001feff0 = v6700;

    // 0x1403a4db3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1403a4db8;

    // 0x1403a4dc0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1403a4dc4;

    // 0x2d161e81e901fe7d: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t343;
    *(uint8_t*)0x2d161e81e901fe7d = t343;

    // 0x2d161e81e901fe7f: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t344;
    *(uint8_t*)0x2d161e81e901fe7d = t344;

    // 0x2d161e81e901fe81: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t345;
    *(uint8_t*)0x2d161e81e901fe7d = t345;

    // 0x2d161e81e901fe83: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t346;
    *(uint8_t*)0x2d161e81e901fe7d = t346;

    // 0x2d161e81e901fe85: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t347;
    *(uint8_t*)0x2d161e81e901fe7d = t347;

    // 0x2d161e81e901fe87: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t348;
    *(uint8_t*)0x2d161e81e901fe7d = t348;

    // 0x2d161e81e901fe89: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t349;
    *(uint8_t*)0x2d161e81e901fe7d = t349;

    // 0x2d161e81e901fe8b: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t350;
    *(uint8_t*)0x2d161e81e901fe7d = t350;

    // 0x2d161e81e901fe8d: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t351;
    *(uint8_t*)0x2d161e81e901fe7d = t351;

    // 0x2d161e81e901fe8f: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t352;
    *(uint8_t*)0x2d161e81e901fe7d = t352;

    // 0x2d161e81e901fe91: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t353;
    *(uint8_t*)0x2d161e81e901fe7d = t353;

    // 0x2d161e81e901fe93: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t354;
    *(uint8_t*)0x2d161e81e901fe7d = t354;

    // 0x2d161e81e901fe95: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t355;
    *(uint8_t*)0x2d161e81e901fe7d = t355;

    // 0x2d161e81e901fe97: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t356;
    *(uint8_t*)0x2d161e81e901fe7d = t356;

    // 0x2d161e81e901fe99: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t357;
    *(uint8_t*)0x2d161e81e901fe7d = t357;

    // 0x2d161e81e901fe9b: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t358;
    *(uint8_t*)0x2d161e81e901fe7d = t358;

    // 0x2d161e81e901fe9d: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t359;
    *(uint8_t*)0x2d161e81e901fe7d = t359;

    // 0x2d161e81e901fe9f: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t360;
    *(uint8_t*)0x2d161e81e901fe7d = t360;

    // 0x2d161e81e901fea1: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t361;
    *(uint8_t*)0x2d161e81e901fe7d = t361;

    // 0x2d161e81e901fea3: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t362;
    *(uint8_t*)0x2d161e81e901fe7d = t362;

    // 0x2d161e81e901fea5: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t363;
    *(uint8_t*)0x2d161e81e901fe7d = t363;

    // 0x2d161e81e901fea7: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t364;
    *(uint8_t*)0x2d161e81e901fe7d = t364;

    // 0x2d161e81e901fea9: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t365;
    *(uint8_t*)0x2d161e81e901fe7d = t365;

    // 0x2d161e81e901feab: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t366;
    *(uint8_t*)0x2d161e81e901fe7d = t366;

    // 0x2d161e81e901fead: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t367;
    *(uint8_t*)0x2d161e81e901fe7d = t367;

    // 0x2d161e81e901feaf: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t368;
    *(uint8_t*)0x2d161e81e901fe7d = t368;

    // 0x2d161e81e901feb1: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t369;
    *(uint8_t*)0x2d161e81e901fe7d = t369;

    // 0x2d161e81e901feb3: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t370;
    *(uint8_t*)0x2d161e81e901fe7d = t370;

    // 0x2d161e81e901feb5: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t371;
    *(uint8_t*)0x2d161e81e901fe7d = t371;

    // 0x2d161e81e901feb7: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t372;
    *(uint8_t*)0x2d161e81e901fe7d = t372;

    // 0x2d161e81e901feb9: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t373;
    *(uint8_t*)0x2d161e81e901fe7d = t373;

    // 0x2d161e81e901febb: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t374;
    *(uint8_t*)0x2d161e81e901fe7d = t374;

    // 0x2d161e81e901febd: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t375;
    *(uint8_t*)0x2d161e81e901fe7d = t375;

    // 0x2d161e81e901febf: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t376;
    *(uint8_t*)0x2d161e81e901fe7d = t376;

    // 0x2d161e81e901fec1: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t377;
    *(uint8_t*)0x2d161e81e901fe7d = t377;

    // 0x2d161e81e901fec3: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t378;
    *(uint8_t*)0x2d161e81e901fe7d = t378;

    // 0x2d161e81e901fec5: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t379;
    *(uint8_t*)0x2d161e81e901fe7d = t379;

    // 0x2d161e81e901fec7: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t380;
    *(uint8_t*)0x2d161e81e901fe7d = t380;

    // 0x2d161e81e901fec9: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t381;
    *(uint8_t*)0x2d161e81e901fe7d = t381;

    // 0x2d161e81e901fecb: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t382;
    *(uint8_t*)0x2d161e81e901fe7d = t382;

    // 0x2d161e81e901fecd: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t383;
    *(uint8_t*)0x2d161e81e901fe7d = t383;

    // 0x2d161e81e901fecf: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t384;
    *(uint8_t*)0x2d161e81e901fe7d = t384;

    // 0x2d161e81e901fed1: add byte ptr [rax], al
    *(uint8_t*)0x2d161e81e901fe7d = t385;
    *(uint8_t*)0x2d161e81e901fe7d = t385;
```
