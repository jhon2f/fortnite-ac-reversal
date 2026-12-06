# Devirtualized pseudocode — chain driver_14047edef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047edef` |
| seed | `0x9dd0063ffd3b3c78` |
| insns_emulated | `3528` |
| expected_insns | `841` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cf15` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 813 |
| raw mem_writes | 6222 |
| stmts after lifting | 1869 |
| constant-only writes before fold | 1083 |
| constant-only writes after fold  | 1083 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 565 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cf17
```

## CSE common sub-expressions

```
    t1 = (v4890 ^ v4886)
    t2 = (v4892 * v4886)
    t3 = (v4903 >> 0x3c)
    t4 = (v4912 >> 0x20)
    t5 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
    t6 = (v4921 ^ v4899)
    t7 = (v4946 * v4886)
    t8 = (v4959 ^ v4957)
    t9 = (v4963 * v4957)
   t10 = (v4974 >> 0x3c)
   t11 = (v4983 >> 0x20)
   t12 = (v4985 >> (zext<64>(extract<7:0>(v4976)) & 0x3f))
   t13 = (v4992 ^ v4970)
   t14 = (v4999 * v4957)
   t15 = (v5006 ^ v4953)
   t16 = (v5017 ^ v5010)
   t17 = (v5028 ^ v5026)
   t18 = (v5030 * v5026)
   t19 = (v5041 >> 0x3c)
   t20 = (v5050 >> 0x20)
   t21 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
   t22 = (v5059 ^ v5037)
   t23 = (v5066 * v5026)
   t24 = (v5073 ^ v4953)
   t25 = (v5084 ^ v5077)
   t26 = (v5086 | v5019)
   t27 = concat(extract<63:8>(v5019), ((v5146 == 1) ? 0x1 : 0x0))
   t28 = (v5152 ^ v5150)
   t29 = (v5154 * v5150)
   t30 = (v5165 >> 0x3c)
   t31 = (v5174 >> 0x20)
   t32 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
   t33 = (v5183 ^ v5161)
   t34 = (v5190 * v5150)
   t35 = concat(0x0, (0x1 & ((v5146 == 1) ? 0x1 : 0x0)))
   t36 = (v5197 ^ v4953)
   t37 = concat(0x0, ((v5230 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5237)
   t39 = (v5242 ^ v5240)
   t40 = (v5244 * v5240)
   t41 = (v5255 >> 0x3c)
   t42 = (v5264 >> 0x20)
   t43 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
   t44 = zext<?>(v5280)
   t45 = (v5273 ^ v5251)
   t46 = (v5299 * v5240)
   t47 = (v5306 ^ v4953)
   t48 = (v5310 - v5317)
   t49 = (v5333 + v5325)
   t50 = (v5412 * v5281)
   t51 = (v5317 + v5414)
   t52 = (v5442 - v5440)
   t53 = (v5471 - v5414)
   t54 = (v4961 ^ v5495)
   t55 = (v5499 * v5495)
   t56 = (v5510 >> 0x3c)
   t57 = (v5519 >> 0x20)
   t58 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
   t59 = (v5535 + v5487)
   t60 = (v5528 ^ v5506)
   t61 = (v5545 * v5495)
   t62 = (v5558 ^ v5556)
   t63 = (v5562 * v5556)
   t64 = (v5573 >> 0x3c)
   t65 = (v5582 >> 0x20)
   t66 = (v5584 >> (zext<64>(extract<7:0>(v5575)) & 0x3f))
   t67 = (v5591 ^ v5569)
   t68 = (v5598 * v5556)
   t69 = (v5552 ^ v5605)
   t70 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
   t71 = (v5663 ^ v5661)
   t72 = (v5665 * v5661)
   t73 = (v5676 >> 0x3c)
   t74 = (v5685 >> 0x20)
   t75 = (v5687 >> (zext<64>(extract<7:0>(v5678)) & 0x3f))
   t76 = (v5694 ^ v5672)
   t77 = (v5708 * v5661)
   t78 = (v5715 ^ v5605)
   t79 = concat(0x0, ((v5741 == 1) ? 0x1 : 0x0))
   t80 = (v5747 ^ v5745)
   t81 = (v5751 * v5745)
   t82 = (v5762 >> 0x3c)
   t83 = (v5771 >> 0x20)
   t84 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
   t85 = (v5780 ^ v5758)
   t86 = (v5802 * v5745)
   t87 = (v5809 ^ v5605)
   t88 = concat(0x0, ((v5835 == 1) ? 0x1 : 0x0))
   t89 = (v5841 ^ v5839)
   t90 = (v5845 * v5839)
   t91 = (v5856 >> 0x3c)
   t92 = (v5865 >> 0x20)
   t93 = (v5867 >> (zext<64>(extract<7:0>(v5858)) & 0x3f))
   t94 = zext<?>(v5881)
   t95 = (v5874 ^ v5852)
   t96 = (v5896 * v5839)
   t97 = (v5903 ^ v5605)
   t98 = (v5914 - v5317)
   t99 = (v5916 - v5414)
  t100 = (v5948 + v5940)
  t101 = (v5440 + v3253)
  t102 = (v5982 + v5974)
  t103 = (v6049 - v6032)
  t104 = (v6059 + v6051)
  t105 = (v6091 - v6089)
  t106 = (v6101 | v5101)
  t107 = (v6093 * v6103)
  t108 = (v6130 + v6041)
  t109 = (v6041 - v6089)
  t110 = (v6142 - v6110)
  t111 = (v6089 + v6164)
  t112 = -(v6164)
  t113 = (v6207 | v4928)
  t114 = (v6223 * v6216)
  t115 = (v6229 + v6225)
  t116 = (v6231 * v2803)
  t117 = (v6245 & v6247)
  t118 = zext<?>(v6256)
  t119 = zext<?>(v6259)
  t120 = (v6260 + v6260)
  t121 = (0x3cc9a730 + v5843)
  t122 = (v6275 & v6247)
  t123 = -(v6267)
  t124 = (v5843 + v6284)
  t125 = (v6292 + 0x3cc9a730)
  t126 = (v6294 & v6247)
  t127 = (v6309 >> 0x21)
  t128 = (v6243 >> 0x20)
  t129 = zext<?>(v6325)
  t130 = concat(0x0, (((~(v6344) & ~(v6348)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v6352)
  t132 = zext<?>(v6416)
  t133 = zext<?>(v6425)
  t134 = zext<?>(v6434)
  t135 = (v6435 << 0x21)
  t136 = (v6443 | v6302)
  t137 = (v6457 - v6450)
  t138 = (v6467 + v6450)
  t139 = (v6554 * v6103)
  t140 = -(v6562)
  t141 = (v6636 - v6628)
  t142 = (v6646 + v6638)
  t143 = (v6662 + v6656)
  t144 = (v5907 - v6512)
  t145 = (v6731 + v6723)
  t146 = (v6808 * v5281)
  t147 = (v6802 - v6816)
  t148 = (v6828 + v6820)
  t149 = (v6866 + v6864)
  t150 = (v6880 + v6816)
  t151 = (v6920 + v6912)
  t152 = (v6922 + v6009)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v3266)
  t238 = extract<55:48>(v3266)
  t239 = extract<47:40>(v3266)
  t240 = extract<39:32>(v3266)
  t241 = extract<31:24>(v3266)
  t242 = extract<23:16>(v3266)
  t243 = extract<15:8>(v3266)
  t244 = extract<63:56>(v3279)
  t245 = extract<55:48>(v3279)
  t246 = extract<47:40>(v3279)
  t247 = extract<39:32>(v3279)
  t248 = extract<31:24>(v3279)
  t249 = extract<23:16>(v3279)
  t250 = extract<15:8>(v3279)
  t251 = extract<63:56>(v3292)
  t252 = extract<55:48>(v3292)
  t253 = extract<47:40>(v3292)
  t254 = extract<39:32>(v3292)
  t255 = extract<31:24>(v3292)
  t256 = extract<23:16>(v3292)
  t257 = extract<15:8>(v3292)
  t258 = extract<63:56>(v3305)
  t259 = extract<55:48>(v3305)
  t260 = extract<47:40>(v3305)
  t261 = extract<39:32>(v3305)
  t262 = extract<31:24>(v3305)
  t263 = extract<23:16>(v3305)
  t264 = extract<15:8>(v3305)
  t265 = extract<63:56>(v3318)
  t266 = extract<55:48>(v3318)
  t267 = extract<47:40>(v3318)
  t268 = extract<39:32>(v3318)
  t269 = extract<31:24>(v3318)
  t270 = extract<23:16>(v3318)
  t271 = extract<15:8>(v3318)
  t272 = extract<63:56>(v3331)
  t273 = extract<55:48>(v3331)
  t274 = extract<47:40>(v3331)
  t275 = extract<39:32>(v3331)
  t276 = extract<31:24>(v3331)
  t277 = extract<23:16>(v3331)
  t278 = extract<15:8>(v3331)
  t279 = (v5208 - v5215)
  t280 = (0x1 & ((v5146 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v5236)
  t282 = (extract<31:0>(v5234) & v5237)
  t283 = extract<63:56>(v5281)
  t284 = extract<55:48>(v5281)
  t285 = extract<47:40>(v5281)
  t286 = extract<39:32>(v5281)
  t287 = extract<31:24>(v5280)
  t288 = extract<23:16>(v5280)
  t289 = extract<15:8>(v5280)
  t290 = extract<63:56>(v5414)
  t291 = extract<55:48>(v5414)
  t292 = extract<47:40>(v5414)
  t293 = extract<39:32>(v5414)
  t294 = extract<31:24>(v5414)
  t295 = extract<23:16>(v5414)
  t296 = extract<15:8>(v5414)
  t297 = (v5635 - v5642)
  t298 = (v5719 - v5726)
  t299 = (v5813 - v5820)
  t300 = (extract<31:0>(v5837) & extract<31:0>(v5743))
  t301 = extract<63:56>(v6009)
  t302 = extract<55:48>(v6009)
  t303 = extract<47:40>(v6009)
  t304 = extract<39:32>(v6009)
  t305 = extract<31:24>(v6009)
  t306 = extract<23:16>(v6009)
  t307 = extract<15:8>(v6009)
  t308 = extract<31:0>(v6243)
  t309 = (v6256 & 0x3cc9a730)
  t310 = (extract<31:0>(v6318) & 0x202b6ab2)
  t311 = (v6302 - v6277)
  t312 = (extract<31:0>(v6350) | v6325)
  t313 = (v6277 - v6249)
  t314 = extract<63:56>(v6370)
  t315 = extract<55:48>(v6370)
  t316 = extract<47:40>(v6370)
  t317 = extract<39:32>(v6370)
  t318 = extract<31:24>(v6370)
  t319 = extract<23:16>(v6370)
  t320 = extract<15:8>(v6370)
  t321 = extract<63:56>(v6192)
  t322 = extract<55:48>(v6192)
  t323 = extract<47:40>(v6192)
  t324 = extract<39:32>(v6192)
  t325 = extract<31:24>(v6192)
  t326 = extract<23:16>(v6192)
  t327 = extract<15:8>(v6192)
  t328 = extract<63:56>(v6134)
  t329 = extract<55:48>(v6134)
  t330 = extract<47:40>(v6134)
  t331 = extract<39:32>(v6134)
  t332 = extract<31:24>(v6134)
  t333 = extract<23:16>(v6134)
  t334 = extract<15:8>(v6134)
  t335 = extract<63:56>(v6239)
  t336 = extract<55:48>(v6239)
  t337 = extract<47:40>(v6239)
  t338 = extract<39:32>(v6239)
  t339 = extract<31:24>(v6239)
  t340 = extract<23:16>(v6239)
  t341 = extract<15:8>(v6239)
  t342 = (extract<31:0>(v6311) + zext<?>(v6362))
  t343 = (v6416 - v6352)
  t344 = (v6425 + 0x5015b559)
  t345 = extract<63:56>(v6471)
  t346 = extract<55:48>(v6471)
  t347 = extract<47:40>(v6471)
  t348 = extract<39:32>(v6471)
  t349 = extract<31:24>(v6471)
  t350 = extract<23:16>(v6471)
  t351 = extract<15:8>(v6471)
  t352 = extract<63:56>(v6598)
  t353 = extract<55:48>(v6598)
  t354 = extract<47:40>(v6598)
  t355 = extract<39:32>(v6598)
  t356 = extract<31:24>(v6598)
  t357 = extract<23:16>(v6598)
  t358 = extract<15:8>(v6598)
  t359 = extract<63:56>(v6670)
  t360 = extract<55:48>(v6670)
  t361 = extract<47:40>(v6670)
  t362 = extract<39:32>(v6670)
  t363 = extract<31:24>(v6670)
  t364 = extract<23:16>(v6670)
  t365 = extract<15:8>(v6670)
  t366 = extract<7:0>(v6998)
  t367 = (0x2 * extract<7:0>(v6998))
  t368 = (0x3 * extract<7:0>(v6998))
  t369 = (0x4 * extract<7:0>(v6998))
  t370 = (0x5 * extract<7:0>(v6998))
  t371 = (0x6 * extract<7:0>(v6998))
  t372 = (0x7 * extract<7:0>(v6998))
  t373 = (0x8 * extract<7:0>(v6998))
  t374 = (0x9 * extract<7:0>(v6998))
  t375 = (0xa * extract<7:0>(v6998))
  t376 = (0xb * extract<7:0>(v6998))
  t377 = (0xc * extract<7:0>(v6998))
  t378 = (0xd * extract<7:0>(v6998))
  t379 = (0xe * extract<7:0>(v6998))
  t380 = (0xf * extract<7:0>(v6998))
  t381 = (0x10 * extract<7:0>(v6998))
  t382 = (0x11 * extract<7:0>(v6998))
  t383 = (0x12 * extract<7:0>(v6998))
  t384 = (0x13 * extract<7:0>(v6998))
  t385 = (0x14 * extract<7:0>(v6998))
  t386 = (0x15 * extract<7:0>(v6998))
  t387 = (0x16 * extract<7:0>(v6998))
  t388 = (0x17 * extract<7:0>(v6998))
  t389 = (0x18 * extract<7:0>(v6998))
  t390 = (0x19 * extract<7:0>(v6998))
  t391 = (0x1a * extract<7:0>(v6998))
  t392 = (0x1b * extract<7:0>(v6998))
  t393 = (0x1c * extract<7:0>(v6998))
  t394 = (0x1d * extract<7:0>(v6998))
  t395 = (0x1e * extract<7:0>(v6998))
  t396 = (0x1f * extract<7:0>(v6998))
  t397 = (0x20 * extract<7:0>(v6998))
  t398 = (0x21 * extract<7:0>(v6998))
  t399 = (0x22 * extract<7:0>(v6998))
  t400 = (0x23 * extract<7:0>(v6998))
  t401 = (0x24 * extract<7:0>(v6998))
  t402 = (0x25 * extract<7:0>(v6998))
  t403 = (0x26 * extract<7:0>(v6998))
  t404 = (0x27 * extract<7:0>(v6998))
  t405 = (0x28 * extract<7:0>(v6998))
  t406 = (0x29 * extract<7:0>(v6998))
  t407 = (0x2a * extract<7:0>(v6998))
  t408 = (0x2b * extract<7:0>(v6998))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422db9e6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142423997: mov rbp, rsp
    rbp = v2770;

    // 0x1424239a5: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1424239b1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1424239bd: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1424239c5: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142423a56: mov rdi, r9
    rdi = v2829;

    // 0x142423a59: xor r9, r8
    r9 = v2967;

    // 0x142423a60: mov rcx, r9
    rcx = v2978;

    // 0x142423a67: mov r10, r9
    r10 = v2978;

    // 0x142423a7e: mov r11, rdi
    r11 = v2969;

    // 0x142423a81: xor r11, rdx
    r11 = v3014;

    // 0x142423a88: mov rcx, r11
    rcx = v3025;

    // 0x142423a8f: mov r9, r11
    r9 = v3025;

    // 0x142423aa7: mov rax, r10
    rax = v3054;

    // 0x142423ab4: mov r10, rdi
    r10 = v2969;

    // 0x142423ab7: xor r10, r8
    r10 = v3078;

    // 0x142423abe: mov rcx, r10
    rcx = v3089;

    // 0x142423ac5: mov r11, r10
    r11 = v3089;

    // 0x142423afe: or r9, rcx
    r9 = v3120;

    // 0x142423b0f: mov r10, rdi
    r10 = v2969;

    // 0x142423b12: xor r10, r9
    r10 = v3185;

    // 0x142423b19: mov rcx, r10
    rcx = v3196;

    // 0x142423b20: mov r11, r10
    r11 = v3196;

    // 0x142423b41: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142423b49: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142423b55: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142423b61: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142423b6d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142423b7c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142423b8b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142423ba5: mov r12, rdi
    r12 = v2969;

    // 0x142423bb3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2803;

    // 0x142423bca: imul r14, rax
    r14 = v2959;

    // 0x142423be8: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2816;

    // 0x142423c07: mov r14, qword ptr [rbp - 0x10]
    r14 = v2930;

    // 0x142423c0b: mov rsi, r14
    rsi = v3463;

    // 0x142423c4b: imul rdi, rax
    rdi = v3477;

    // 0x142423c58: mov r9, rsi
    r9 = v3522;

    // 0x142423c76: mov rdi, r14
    rdi = v3463;

    // 0x142423c99: imul r8, rax
    r8 = v3604;

    // 0x142423cb5: mov rdi, r14
    rdi = v3463;

    // 0x142423cd8: imul r8, rax
    r8 = v3678;

    // 0x142423cdc: mov r9, rax
    r9 = v3363;

    // 0x142423d41: mov rax, r14
    rax = v3463;

    // 0x142423d57: imul rsi, r11
    rsi = v3806;

    // 0x142423d72: imul rdi, r9
    rdi = v3846;

    // 0x142423d79: mov rdi, rax
    rdi = v3907;

    // 0x142423d7c: mov r14, r12
    r14 = v3357;

    // 0x142423d7f: mov rcx, r12
    rcx = v3357;

    // 0x142423d90: mov rax, rcx
    rax = v3921;

    // 0x142423d96: mov rsi, rax
    rsi = v3932;

    // 0x142423dbf: mov r12, r15
    r12 = v2880;

    // 0x142423dcd: add rax, rsi
    rax = v3937;

    // 0x142423ddf: add rcx, rax
    rcx = v4020;

    // 0x142423de2: add rsi, rsi
    rsi = v4013;

    // 0x142423de5: mov r8, rcx
    r8 = v4022;

    // 0x142423de8: sub rcx, rsi
    rcx = v4022;

    // 0x142423deb: mov rsi, rax
    rsi = v3995;

    // 0x142423e01: mov rsi, rax
    rsi = v3995;

    // 0x142423e49: mov rbx, rdx
    rbx = v4173;

    // 0x142423e6e: mov rdi, rax
    rdi = v4228;

    // 0x142423e71: xor rdi, rsi
    rdi = v4230;

    // 0x142423e78: mov rcx, rdi
    rcx = v4241;

    // 0x142423e7f: mov rdx, rdi
    rdx = v4241;

    // 0x142423e93: mov r9, rax
    r9 = v4228;

    // 0x142423e96: xor r9, r8
    r9 = v4270;

    // 0x142423e9d: mov rcx, r9
    rcx = v4281;

    // 0x142423ea4: mov r10, r9
    r10 = v4281;

    // 0x142423ebc: mov r15, r10
    r15 = v4328;

    // 0x142423ec9: mov r8, rax
    r8 = v4228;

    // 0x142423ecc: xor r8, rsi
    r8 = v4334;

    // 0x142423ed3: mov rcx, r8
    rcx = v4345;

    // 0x142423eda: mov rdi, r8
    rdi = v4345;

    // 0x142423ef8: mov r9, rax
    r9 = v4228;

    // 0x142423efb: xor r9, r8
    r9 = v4392;

    // 0x142423f02: mov rcx, r9
    rcx = v4403;

    // 0x142423f09: mov rsi, r9
    rsi = v4403;

    // 0x142423f34: xor rax, rdi
    rax = v4459;

    // 0x142423f3b: mov rcx, rax
    rcx = v4468;

    // 0x142423f42: mov r8, rax
    r8 = v4468;

    // 0x142423f59: or rcx, r10
    rcx = v4434;

    // 0x142423f81: add r13, rbx
    r13 = v4205;

    // 0x142423f93: or rax, rcx
    rax = v4506;

    // 0x142423f99: mov r9, rdx
    r9 = v4594;

    // 0x142423fa6: mov rsi, r14
    rsi = v3917;

    // 0x142423fa9: xor rsi, rdx
    rsi = v4598;

    // 0x142423fb0: mov rcx, rsi
    rcx = v4609;

    // 0x142423fb7: mov rax, rsi
    rax = v4609;

    // 0x142423fce: mov r8, r14
    r8 = v3917;

    // 0x142423fd1: xor r8, rdi
    r8 = v4645;

    // 0x142423fd8: mov rcx, r8
    rcx = v4656;

    // 0x142423fdf: mov rsi, r8
    rsi = v4656;

    // 0x142424001: mov rdi, r14
    rdi = v3917;

    // 0x142424004: xor rdi, rdx
    rdi = v4707;

    // 0x14242400b: mov rcx, rdi
    rcx = v4718;

    // 0x142424012: mov r8, rdi
    r8 = v4718;

    // 0x14242404d: mov rdi, r14
    rdi = v3917;

    // 0x142424050: mov rbx, r14
    rbx = v3917;

    // 0x142424057: xor rdi, rsi
    rdi = v4790;

    // 0x14242405e: mov rcx, rdi
    rcx = v4814;

    // 0x142424065: mov r8, rdi
    r8 = v4814;

    // 0x142424098: mov r8, qword ptr [rbp - 0x78]
    r8 = v3292;

    // 0x14242409c: mov rdi, r8
    rdi = v4888;

    // 0x14242409f: xor rdi, rsi
    rdi = t1;

    // 0x1424240a2: imul rdi, rsi
    rdi = t2;

    // 0x1424240a6: mov rcx, rdi
    rcx = v4899;

    // 0x1424240a9: shr rcx, 0x3c
    rcx = t3;

    // 0x1424240ad: mov rdx, rdi
    rdx = v4899;

    // 0x1424240b0: shr rdx, 0x20
    rdx = t4;

    // 0x1424240b4: shr rdx, cl
    rdx = t5;

    // 0x1424240be: xor rdx, rdi
    rdx = t6;

    // 0x1424240c1: imul rdx, rsi
    rdx = t7;

    // 0x1424240cf: mov rsi, r8
    rsi = v4888;

    // 0x1424240d2: mov r15, r8
    r15 = v4888;

    // 0x1424240d5: xor rsi, rax
    rsi = t8;

    // 0x1424240d8: imul rsi, rax
    rsi = t9;

    // 0x1424240dc: mov rcx, rsi
    rcx = v4970;

    // 0x1424240df: shr rcx, 0x3c
    rcx = t10;

    // 0x1424240e3: mov rdi, rsi
    rdi = v4970;

    // 0x1424240e6: shr rdi, 0x20
    rdi = t11;

    // 0x1424240ea: shr rdi, cl
    rdi = t12;

    // 0x1424240ed: xor rdi, rsi
    rdi = t13;

    // 0x1424240f0: imul rdi, rax
    rdi = t14;

    // 0x1424240f4: xor rdi, rdx
    rdi = t15;

    // 0x142424101: xor rax, rdi
    rax = t16;

    // 0x14242410e: mov rdi, r8
    rdi = v4888;

    // 0x142424111: xor rdi, rsi
    rdi = t17;

    // 0x142424114: imul rdi, rsi
    rdi = t18;

    // 0x142424118: mov rcx, rdi
    rcx = v5037;

    // 0x14242411b: shr rcx, 0x3c
    rcx = t19;

    // 0x14242411f: mov r8, rdi
    r8 = v5037;

    // 0x142424122: shr r8, 0x20
    r8 = t20;

    // 0x142424126: shr r8, cl
    r8 = t21;

    // 0x142424129: xor r8, rdi
    r8 = t22;

    // 0x14242412c: imul r8, rsi
    r8 = t23;

    // 0x142424130: xor r8, rdx
    r8 = t24;

    // 0x14242413d: xor rcx, r8
    rcx = t25;

    // 0x142424144: mov r14, qword ptr [rbp - 0x28]
    r14 = v2831;

    // 0x14242415c: sub r10, r12
    r10 = v5119;

    // 0x142424166: imul r10, rsi
    r10 = v5129;

    // 0x14242416a: or rcx, rax
    rcx = t26;

    // 0x14242416d: sete al
    rax = t27;

    // 0x14242417a: mov r8, r15
    r8 = v4961;

    // 0x14242417d: xor r8, rsi
    r8 = t28;

    // 0x142424180: imul r8, rsi
    r8 = t29;

    // 0x142424184: mov rcx, r8
    rcx = v5161;

    // 0x142424187: shr rcx, 0x3c
    rcx = t30;

    // 0x14242418b: mov r9, r8
    r9 = v5161;

    // 0x14242418e: shr r9, 0x20
    r9 = t31;

    // 0x142424192: shr r9, cl
    r9 = t32;

    // 0x142424195: xor r9, r8
    r9 = t33;

    // 0x142424198: imul r9, rsi
    r9 = t34;

    // 0x14242419c: and r11b, al
    r11 = t35;

    // 0x14242419f: xor r9, rdx
    r9 = t36;

    // 0x1424241b1: sete cl
    rcx = t37;

    // 0x1424241b4: mov rdi, rcx
    rdi = v5232;

    // 0x1424241b7: movzx eax, r11b
    rax = t38;

    // 0x1424241c5: mov r8, r15
    r8 = v4961;

    // 0x1424241c8: xor r8, rsi
    r8 = t39;

    // 0x1424241cb: imul r8, rsi
    r8 = t40;

    // 0x1424241cf: mov rcx, r8
    rcx = v5251;

    // 0x1424241d2: shr rcx, 0x3c
    rcx = t41;

    // 0x1424241d6: mov r9, r8
    r9 = v5251;

    // 0x1424241d9: shr r9, 0x20
    r9 = t42;

    // 0x1424241dd: shr r9, cl
    r9 = t43;

    // 0x1424241e0: and edi, eax
    rdi = t44;

    // 0x1424241e6: xor r9, r8
    r9 = t45;

    // 0x1424241e9: imul r9, rsi
    r9 = t46;

    // 0x1424241ed: xor r9, rdx
    r9 = t47;

    // 0x1424241f0: add r10, r12
    r10 = v5137;

    // 0x1424241f3: sub r9, r10
    r9 = t48;

    // 0x142424200: add r8, r9
    r8 = t49;

    // 0x14242420d: mov rdx, rbx
    rdx = v4794;

    // 0x142424210: xor rdx, rax
    rdx = v5343;

    // 0x142424217: mov rcx, rdx
    rcx = v5354;

    // 0x14242421e: mov rsi, rdx
    rsi = v5354;

    // 0x142424237: mov rcx, r8
    rcx = v5335;

    // 0x14242423a: imul rcx, rdi
    rcx = t50;

    // 0x142424242: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2880;

    // 0x14242424b: lea r8, [r10 + rcx]
    r8 = t51;

    // 0x142424259: sub r12, r8
    r12 = t52;

    // 0x142424267: mov rax, rsi
    rax = v5394;

    // 0x14242426d: sub rax, rcx
    rax = t53;

    // 0x142424270: sub rax, r12
    rax = v5479;

    // 0x14242427d: mov r9, r15
    r9 = v4961;

    // 0x142424280: xor r15, rdx
    r15 = t54;

    // 0x142424283: imul r15, rdx
    r15 = t55;

    // 0x142424287: mov rcx, r15
    rcx = v5506;

    // 0x14242428a: shr rcx, 0x3c
    rcx = t56;

    // 0x14242428e: mov rsi, r15
    rsi = v5506;

    // 0x142424291: shr rsi, 0x20
    rsi = t57;

    // 0x142424295: shr rsi, cl
    rsi = t58;

    // 0x1424242a2: add r11, rax
    r11 = t59;

    // 0x1424242a5: xor rsi, r15
    rsi = t60;

    // 0x1424242a8: imul rsi, rdx
    rsi = t61;

    // 0x1424242b6: mov r15, r9
    r15 = v5497;

    // 0x1424242b9: mov r14, r9
    r14 = v5497;

    // 0x1424242bc: xor r15, rax
    r15 = t62;

    // 0x1424242bf: imul r15, rax
    r15 = t63;

    // 0x1424242c3: mov rcx, r15
    rcx = v5569;

    // 0x1424242c6: shr rcx, 0x3c
    rcx = t64;

    // 0x1424242ca: mov rdx, r15
    rdx = v5569;

    // 0x1424242cd: shr rdx, 0x20
    rdx = t65;

    // 0x1424242d1: shr rdx, cl
    rdx = t66;

    // 0x1424242d4: xor rdx, r15
    rdx = t67;

    // 0x1424242d7: imul rdx, rax
    rdx = t68;

    // 0x1424242db: mov rax, qword ptr [rbp - 0x18]
    rax = v3363;

    // 0x1424242e5: mov r9, rdi
    r9 = v5429;

    // 0x1424242ec: xor rsi, rdx
    rsi = t69;

    // 0x1424242fe: sete dil
    rdi = t70;

    // 0x14242430c: mov rax, r14
    rax = v5560;

    // 0x14242430f: xor rax, rsi
    rax = t71;

    // 0x142424312: imul rax, rsi
    rax = t72;

    // 0x142424316: mov rcx, rax
    rcx = v5672;

    // 0x142424319: shr rcx, 0x3c
    rcx = t73;

    // 0x14242431d: mov r15, rax
    r15 = v5672;

    // 0x142424320: shr r15, 0x20
    r15 = t74;

    // 0x142424324: shr r15, cl
    r15 = t75;

    // 0x14242432a: xor r15, rax
    r15 = t76;

    // 0x14242432d: imul r15, rsi
    r15 = t77;

    // 0x142424331: xor r15, rdx
    r15 = t78;

    // 0x142424343: sete bl
    rbx = t79;

    // 0x142424350: mov rax, r14
    rax = v5560;

    // 0x142424353: mov rsi, r14
    rsi = v5560;

    // 0x142424356: xor rax, r9
    rax = t80;

    // 0x142424359: imul rax, r9
    rax = t81;

    // 0x14242435d: mov rcx, rax
    rcx = v5758;

    // 0x142424360: shr rcx, 0x3c
    rcx = t82;

    // 0x142424364: mov r15, rax
    r15 = v5758;

    // 0x142424367: shr r15, 0x20
    r15 = t83;

    // 0x14242436b: shr r15, cl
    r15 = t84;

    // 0x14242436e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3866;

    // 0x142424372: mov r14, qword ptr [rbp - 0x88]
    r14 = v3967;

    // 0x14242437d: xor r15, rax
    r15 = t85;

    // 0x142424380: imul r15, r9
    r15 = t86;

    // 0x142424384: xor r15, rdx
    r15 = t87;

    // 0x142424397: sete r14b
    r14 = t88;

    // 0x1424243a5: mov r9, rsi
    r9 = v5749;

    // 0x1424243a8: mov r15, rsi
    r15 = v5749;

    // 0x1424243ab: xor r9, rax
    r9 = t89;

    // 0x1424243ae: imul r9, rax
    r9 = t90;

    // 0x1424243b2: mov rcx, r9
    rcx = v5852;

    // 0x1424243b5: shr rcx, 0x3c
    rcx = t91;

    // 0x1424243b9: mov r13, r9
    r13 = v5852;

    // 0x1424243bc: shr r13, 0x20
    r13 = t92;

    // 0x1424243c0: shr r13, cl
    r13 = t93;

    // 0x1424243c3: and r14d, ebx
    r14 = t94;

    // 0x1424243c9: xor r13, r9
    r13 = t95;

    // 0x1424243cc: imul r13, rax
    r13 = t96;

    // 0x1424243d0: xor r13, rdx
    r13 = t97;

    // 0x1424243d3: mov rax, r13
    rax = v5907;

    // 0x1424243d6: sub rax, r10
    rax = t98;

    // 0x1424243d9: sub rax, qword ptr [rbp - 8]
    rax = t99;

    // 0x1424243dd: sub rax, r12
    rax = v5924;

    // 0x1424243e0: sub rax, r11
    rax = v5932;

    // 0x1424243ed: add rcx, rax
    rcx = t100;

    // 0x1424243f0: add r8, qword ptr [rbp - 0x50]
    r8 = t101;

    // 0x1424243f4: add r8, r12
    r8 = v5958;

    // 0x1424243f7: add r8, r11
    r8 = v5966;

    // 0x142424404: add rax, r8
    rax = t102;

    // 0x14242440b: mov r8, r14
    r8 = v5889;

    // 0x142424412: add rax, rcx
    rax = v5984;

    // 0x142424423: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2831;

    // 0x142424437: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3279;

    // 0x14242443e: sub rsi, rax
    rsi = t103;

    // 0x14242444b: add rdx, rsi
    rdx = t104;

    // 0x14242445a: or r14, qword ptr [rbp - 0xc0]
    r14 = v2850;

    // 0x142424461: mov rax, qword ptr [rbp - 0xb0]
    rax = v3266;

    // 0x142424468: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3318;

    // 0x14242446f: sub rcx, rax
    rcx = t105;

    // 0x142424472: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5281;

    // 0x142424476: or rsi, qword ptr [rbp - 0x10]
    rsi = t106;

    // 0x14242447a: imul rcx, rsi
    rcx = t107;

    // 0x14242447e: mov r12, qword ptr [rbp - 0x18]
    r12 = v5611;

    // 0x142424482: or r12, r8
    r12 = v5996;

    // 0x142424485: or r14, r12
    r14 = v6082;

    // 0x142424488: imul rdx, r14
    rdx = v6061;

    // 0x14242448c: add rdx, rdi
    rdx = t108;

    // 0x14242448f: sub rdi, rax
    rdi = t109;

    // 0x142424492: sub rdi, rcx
    rdi = t110;

    // 0x142424495: mov r8, qword ptr [rbp - 0x30]
    r8 = v5452;

    // 0x14242449d: add rdi, rcx
    rdi = v6110;

    // 0x1424244a0: add rax, rdi
    rax = t111;

    // 0x1424244a3: neg rdi
    rdi = t112;

    // 0x1424244aa: add rdi, rax
    rdi = v6172;

    // 0x1424244ad: or r12, r8
    r12 = v6158;

    // 0x1424244b0: mov rax, rsi
    rax = v6103;

    // 0x1424244b3: or rax, qword ptr [rbp - 0x40]
    rax = t113;

    // 0x1424244b7: or rax, r12
    rax = v6209;

    // 0x1424244c4: imul r9, rax
    r9 = t114;

    // 0x1424244d2: add r8, r9
    r8 = t115;

    // 0x1424244d5: imul r8, qword ptr [rbp - 0x58]
    r8 = t116;

    // 0x1424244da: mov rbx, r15
    rbx = v5843;

    // 0x1424244dd: mov r10, r15
    r10 = v5843;

    // 0x1424244ea: and r10, rcx
    r10 = t117;

    // 0x1424244ed: mov eax, ebx
    rax = t118;

    // 0x1424244ef: and eax, 0x3cc9a730
    rax = t119;

    // 0x1424244f4: add rax, rax
    rax = t120;

    // 0x1424244f7: lea r11, [r15 + 0x3cc9a730]
    r11 = t121;

    // 0x1424244fe: and r11, rcx
    r11 = t122;

    // 0x142424501: neg rax
    rax = t123;

    // 0x142424504: lea r9, [r15 + rax]
    r9 = t124;

    // 0x142424508: add r9, 0x3cc9a730
    r9 = t125;

    // 0x14242450f: and r9, rcx
    r9 = t126;

    // 0x142424512: mov rax, r15
    rax = v5843;

    // 0x142424515: shr rax, 0x21
    rax = t127;

    // 0x142424519: shr rbx, 0x20
    rbx = t128;

    // 0x14242451d: and ebx, 0x202b6ab2
    rbx = t129;

    // 0x142424523: mov rcx, rbx
    rcx = v6326;

    // 0x14242452b: seta bl
    rbx = t130;

    // 0x14242452e: or ebx, ecx
    rbx = t131;

    // 0x142424533: mov r15, qword ptr [rbp - 0x80]
    r15 = v2673;

    // 0x142424537: mov rcx, qword ptr [rbp - 8]
    rcx = v6009;

    // 0x14242454d: adc eax, 0
    rax = t132;

    // 0x142424550: sub eax, ebx
    rax = t133;

    // 0x142424552: add eax, 0x5015b559
    rax = t134;

    // 0x142424557: shl rax, 0x21
    rax = t135;

    // 0x14242455b: or rax, r9
    rax = t136;

    // 0x14242455e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3305;

    // 0x142424565: sub rdx, rax
    rdx = t137;

    // 0x142424568: imul rdx, r14
    rdx = v6459;

    // 0x14242456c: add rdx, rax
    rdx = t138;

    // 0x142424595: mov r11, qword ptr [rbp - 0x68]
    r11 = v3917;

    // 0x14242459d: mov r8, qword ptr [rbp - 0x40]
    r8 = v4928;

    // 0x1424245a1: imul rdx, r8
    rdx = v6492;

    // 0x1424245b3: mov r10, r8
    r10 = v6516;

    // 0x1424245ba: add r10, rdi
    r10 = v6506;

    // 0x1424245c9: add rax, qword ptr [rbp - 0x98]
    rax = v4173;

    // 0x1424245d0: add rax, r8
    rax = v6546;

    // 0x1424245d3: imul rax, rsi
    rax = t139;

    // 0x1424245db: add r11, r8
    r11 = v6536;

    // 0x1424245de: add r10, rax
    r10 = v6562;

    // 0x1424245e1: sub r11, rax
    r11 = t140;

    // 0x1424245e8: add r11, r10
    r11 = v6578;

    // 0x142424600: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2816;

    // 0x142424607: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3331;

    // 0x14242460e: sub r8, rax
    r8 = t141;

    // 0x14242461b: add rsi, r8
    rsi = t142;

    // 0x14242461e: imul rsi, r14
    rsi = v6648;

    // 0x14242462f: add rcx, rsi
    rcx = t143;

    // 0x142424639: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5394;

    // 0x14242464d: mov r8, qword ptr [rbp - 0x18]
    r8 = v5611;

    // 0x142424655: sub r13, rdx
    r13 = t144;

    // 0x142424658: sub r13, rax
    r13 = v6715;

    // 0x142424665: add rcx, r13
    rcx = t145;

    // 0x14242466c: add rdx, rax
    rdx = v6741;

    // 0x14242467c: mov r10, qword ptr [rbp - 0x20]
    r10 = v5889;

    // 0x142424684: add rax, rcx
    rax = v6759;

    // 0x142424698: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5101;

    // 0x14242469c: imul rax, rsi
    rax = v6792;

    // 0x1424246aa: imul rsi, rcx
    rsi = v6800;

    // 0x1424246bb: imul rcx, qword ptr [rbp - 0x38]
    rcx = t146;

    // 0x1424246c0: sub rsi, rcx
    rsi = t147;

    // 0x1424246cd: add rdx, rsi
    rdx = t148;

    // 0x1424246d5: sub rsi, rdx
    rsi = v6820;

    // 0x1424246dc: sub rsi, r8
    rsi = v6842;

    // 0x1424246df: mov r9, r8
    r9 = v6850;

    // 0x1424246e2: mov r8, rsi
    r8 = v6854;

    // 0x1424246ef: add rsi, r8
    rsi = t149;

    // 0x1424246f9: add rax, rcx
    rax = t150;

    // 0x1424246fc: add rax, rdx
    rax = v6888;

    // 0x1424246ff: add rax, r9
    rax = v6896;

    // 0x142424702: add rax, rsi
    rax = v6904;

    // 0x14242470f: add rcx, rax
    rcx = t151;

    // 0x142424712: add rcx, qword ptr [rbp - 8]
    rcx = t152;

    // 0x142424716: mov r12, r15
    r12 = v6368;

    // 0x142424720: pop rbp
    rbp = v2057;

    // 0x1403a677d: mov rsp, r12
    rsp = v6938;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6192;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6134;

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
    r9 = v6471;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6598;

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
    rdx = v6670;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a678d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x14047ee06: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422db9f7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422dba08: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142423996: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424239a1: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1424239ad: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2803;

    // 0x1424239b9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2816;

    // 0x1424239d9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8257bb048f007cb5;

    // 0x1424239df: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2850;

    // 0x1424239f3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8257bb048f007cb6;

    // 0x142423a38: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2930;

    // 0x142423ae6: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3076;

    // 0x142423b3e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142423b45: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x2a;
    *(uint8_t*)0x7fff001fede6 = 0x6c;
    *(uint8_t*)0x7fff001fede5 = 0xc8;
    *(uint8_t*)0x7fff001fede4 = 0xfb;
    *(uint8_t*)0x7fff001fede3 = 0x75;
    *(uint8_t*)0x7fff001fede2 = 0x23;
    *(uint8_t*)0x7fff001fede1 = 0xe2;
    *(uint64_t*)0x7fff001fede0 = v3253;

    // 0x142423b4e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t237;
    *(uint8_t*)0x7fff001fed86 = t238;
    *(uint8_t*)0x7fff001fed85 = t239;
    *(uint8_t*)0x7fff001fed84 = t240;
    *(uint8_t*)0x7fff001fed83 = t241;
    *(uint8_t*)0x7fff001fed82 = t242;
    *(uint8_t*)0x7fff001fed81 = t243;
    *(uint64_t*)0x7fff001fed80 = v3266;

    // 0x142423b5a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t244;
    *(uint8_t*)0x7fff001fed96 = t245;
    *(uint8_t*)0x7fff001fed95 = t246;
    *(uint8_t*)0x7fff001fed94 = t247;
    *(uint8_t*)0x7fff001fed93 = t248;
    *(uint8_t*)0x7fff001fed92 = t249;
    *(uint8_t*)0x7fff001fed91 = t250;
    *(uint64_t*)0x7fff001fed90 = v3279;

    // 0x142423b69: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t251;
    *(uint8_t*)0x7fff001fedbe = t252;
    *(uint8_t*)0x7fff001fedbd = t253;
    *(uint8_t*)0x7fff001fedbc = t254;
    *(uint8_t*)0x7fff001fedbb = t255;
    *(uint8_t*)0x7fff001fedba = t256;
    *(uint8_t*)0x7fff001fedb9 = t257;
    *(uint64_t*)0x7fff001fedb8 = v3292;

    // 0x142423b75: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t258;
    *(uint8_t*)0x7fff001fed7e = t259;
    *(uint8_t*)0x7fff001fed7d = t260;
    *(uint8_t*)0x7fff001fed7c = t261;
    *(uint8_t*)0x7fff001fed7b = t262;
    *(uint8_t*)0x7fff001fed7a = t263;
    *(uint8_t*)0x7fff001fed79 = t264;
    *(uint64_t*)0x7fff001fed78 = v3305;

    // 0x142423b84: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t265;
    *(uint8_t*)0x7fff001fed8e = t266;
    *(uint8_t*)0x7fff001fed8d = t267;
    *(uint8_t*)0x7fff001fed8c = t268;
    *(uint8_t*)0x7fff001fed8b = t269;
    *(uint8_t*)0x7fff001fed8a = t270;
    *(uint8_t*)0x7fff001fed89 = t271;
    *(uint64_t*)0x7fff001fed88 = v3318;

    // 0x142423b93: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t272;
    *(uint8_t*)0x7fff001fed6e = t273;
    *(uint8_t*)0x7fff001fed6d = t274;
    *(uint8_t*)0x7fff001fed6c = t275;
    *(uint8_t*)0x7fff001fed6b = t276;
    *(uint8_t*)0x7fff001fed6a = t277;
    *(uint8_t*)0x7fff001fed69 = t278;
    *(uint64_t*)0x7fff001fed68 = v3331;

    // 0x142423ba1: mov qword ptr [rbx + r10], rdi
    *(uint64_t*)0x7fff001fed60 = v2969;

    // 0x142423bf6: mov qword ptr [rcx + r10], rdi
    *(uint64_t*)0x7fff001fed60 = v3431;

    // 0x142423c65: mov qword ptr [r8 + r10], r9
    *(uint64_t*)0x7fff001fed60 = v3553;

    // 0x142423ca4: mov qword ptr [rdi + r10], r12
    *(uint64_t*)0x7fff001fed60 = v3357;

    // 0x142423cdf: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3363;

    // 0x142423cfb: mov qword ptr [rdi + r10], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xa0;
    *(uint8_t*)0x7fff001fed62 = 0x21;
    *(uint8_t*)0x7fff001fed61 = 0xa;
    *(uint64_t*)0x7fff001fed60 = v3746;

    // 0x142423d0c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x21038c60d0cf1ee6;

    // 0x142423d3d: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x69;
    *(uint8_t*)0x7fff001fee0e = 0x4c;
    *(uint8_t*)0x7fff001fee0d = 0x80;
    *(uint8_t*)0x7fff001fee0c = 0xb4;
    *(uint8_t*)0x7fff001fee0b = 0x88;
    *(uint8_t*)0x7fff001fee0a = 0xea;
    *(uint8_t*)0x7fff001fee09 = 0x17;
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x142423d5e: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3866;

    // 0x142423dc2: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2880;

    // 0x142423dc6: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3967;

    // 0x142423e18: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142423e21: cmp r8, rsi
    *(bytes<0>*)<sym> = v4082;

    // 0x142423e4c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xb4;
    *(uint8_t*)0x7fff001fed9e = 0x73;
    *(uint8_t*)0x7fff001fed9d = 0xee;
    *(uint8_t*)0x7fff001fed9c = 0x7a;
    *(uint8_t*)0x7fff001fed9b = 0xc7;
    *(uint8_t*)0x7fff001fed9a = 0xc8;
    *(uint8_t*)0x7fff001fed99 = 0xba;
    *(uint64_t*)0x7fff001fed98 = v4173;

    // 0x142423f66: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xf6;
    *(uint8_t*)0x7fff001feda6 = 0x38;
    *(uint8_t*)0x7fff001feda5 = 0x50;
    *(uint8_t*)0x7fff001feda4 = 0xf3;
    *(uint8_t*)0x7fff001feda3 = 0x36;
    *(uint8_t*)0x7fff001feda2 = 0x31;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v4524;

    // 0x142424053: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3917;

    // 0x1424240ba: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4928;

    // 0x14242414e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5101;

    // 0x1424241ae: cmp r9, rax
    *(bytes<0>*)<sym> = t279;

    // 0x1424241b7: movzx eax, r11b
    *(bytes<0>*)<sym> = t280;
    *(bytes<0>*)<sym> = t281;

    // 0x1424241e0: and edi, eax
    *(bytes<0>*)<sym> = t282;

    // 0x1424241e2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t283;
    *(uint8_t*)0x7fff001fedfe = t284;
    *(uint8_t*)0x7fff001fedfd = t285;
    *(uint8_t*)0x7fff001fedfc = t286;
    *(uint8_t*)0x7fff001fedfb = t287;
    *(uint8_t*)0x7fff001fedfa = t288;
    *(uint8_t*)0x7fff001fedf9 = t289;
    *(uint64_t*)0x7fff001fedf8 = v5281;

    // 0x142424233: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xb5;
    *(uint8_t*)0x7fff001fedc6 = 0xce;
    *(uint8_t*)0x7fff001fedc5 = 0xb1;
    *(uint8_t*)0x7fff001fedc4 = 0x4d;
    *(uint8_t*)0x7fff001fedc3 = 0xaa;
    *(uint8_t*)0x7fff001fedc2 = 0x2d;
    *(uint8_t*)0x7fff001fedc1 = 0xd8;
    *(uint64_t*)0x7fff001fedc0 = v5394;

    // 0x14242423e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t290;
    *(uint8_t*)0x7fff001fee2e = t291;
    *(uint8_t*)0x7fff001fee2d = t292;
    *(uint8_t*)0x7fff001fee2c = t293;
    *(uint8_t*)0x7fff001fee2b = t294;
    *(uint8_t*)0x7fff001fee2a = t295;
    *(uint8_t*)0x7fff001fee29 = t296;
    *(uint64_t*)0x7fff001fee28 = v5414;

    // 0x14242425f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5452;

    // 0x1424242e1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5611;

    // 0x1424242fb: cmp rsi, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x142424340: cmp r15, rax
    *(bytes<0>*)<sym> = t298;

    // 0x142424379: mov qword ptr [r14 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4562;

    // 0x142424394: cmp r15, rax
    *(bytes<0>*)<sym> = t299;

    // 0x1424243c3: and r14d, ebx
    *(bytes<0>*)<sym> = t300;

    // 0x14242440e: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5889;

    // 0x142424415: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t301;
    *(uint8_t*)0x7fff001fee2e = t302;
    *(uint8_t*)0x7fff001fee2d = t303;
    *(uint8_t*)0x7fff001fee2c = t304;
    *(uint8_t*)0x7fff001fee2b = t305;
    *(uint8_t*)0x7fff001fee2a = t306;
    *(uint8_t*)0x7fff001fee29 = t307;
    *(uint64_t*)0x7fff001fee28 = v6009;

    // 0x1424244ed: mov eax, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x1424244ef: and eax, 0x3cc9a730
    *(bytes<0>*)<sym> = t309;

    // 0x14242451d: and ebx, 0x202b6ab2
    *(bytes<0>*)<sym> = t310;

    // 0x142424528: cmp r9, r11
    *(bytes<0>*)<sym> = t311;

    // 0x14242452e: or ebx, ecx
    *(bytes<0>*)<sym> = t312;

    // 0x142424530: cmp r11, r10
    *(bytes<0>*)<sym> = t313;

    // 0x14242453b: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t314;
    *(uint8_t*)0x7fff001fee46 = t315;
    *(uint8_t*)0x7fff001fee45 = t316;
    *(uint8_t*)0x7fff001fee44 = t317;
    *(uint8_t*)0x7fff001fee43 = t318;
    *(uint8_t*)0x7fff001fee42 = t319;
    *(uint8_t*)0x7fff001fee41 = t320;
    *(uint64_t*)0x7fff001fee40 = v6370;

    // 0x14242453e: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
    *(uint64_t*)0x7fff001fee48 = v6192;

    // 0x142424542: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
    *(uint64_t*)0x7fff001fee70 = v6134;

    // 0x142424546: mov qword ptr [r15 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t335;
    *(uint8_t*)0x7fff001feeee = t336;
    *(uint8_t*)0x7fff001feeed = t337;
    *(uint8_t*)0x7fff001feeec = t338;
    *(uint8_t*)0x7fff001feeeb = t339;
    *(uint8_t*)0x7fff001feeea = t340;
    *(uint8_t*)0x7fff001feee9 = t341;
    *(uint64_t*)0x7fff001feee8 = v6239;

    // 0x14242454d: adc eax, 0
    *(bytes<0>*)<sym> = t342;

    // 0x142424550: sub eax, ebx
    *(bytes<0>*)<sym> = t343;

    // 0x142424552: add eax, 0x5015b559
    *(bytes<0>*)<sym> = t344;

    // 0x14242456f: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t345;
    *(uint8_t*)0x7fff001fef2e = t346;
    *(uint8_t*)0x7fff001fef2d = t347;
    *(uint8_t*)0x7fff001fef2c = t348;
    *(uint8_t*)0x7fff001fef2b = t349;
    *(uint8_t*)0x7fff001fef2a = t350;
    *(uint8_t*)0x7fff001fef29 = t351;
    *(uint64_t*)0x7fff001fef28 = v6471;

    // 0x1424245eb: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t352;
    *(uint8_t*)0x7fff001fef36 = t353;
    *(uint8_t*)0x7fff001fef35 = t354;
    *(uint8_t*)0x7fff001fef34 = t355;
    *(uint8_t*)0x7fff001fef33 = t356;
    *(uint8_t*)0x7fff001fef32 = t357;
    *(uint8_t*)0x7fff001fef31 = t358;
    *(uint64_t*)0x7fff001fef30 = v6598;

    // 0x142424632: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
    *(uint64_t*)0x7fff001fefb0 = v6670;

    // 0x142424687: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0xf3;
    *(uint8_t*)0x7fff001fefdd = 0x1a;
    *(uint8_t*)0x7fff001fefdc = 0x78;
    *(uint8_t*)0x7fff001fefdb = 0x3;
    *(uint8_t*)0x7fff001fefda = 0xe0;
    *(uint8_t*)0x7fff001fefd9 = 0xde;
    *(uint64_t*)0x7fff001fefd8 = v6773;

    // 0x1403a6780: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1403a6785;

    // 0x1403a678d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1403a6791;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t366;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t366;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t367;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t367;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t368;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t368;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t369;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t369;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t370;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t370;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t371;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t371;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t372;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t372;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t373;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t373;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t374;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t374;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t375;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t375;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t376;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t376;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t377;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t377;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t378;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t378;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t379;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t379;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t380;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t380;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t381;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t381;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t382;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t382;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t383;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t383;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t384;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t384;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t385;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t385;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t386;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t386;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t387;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t387;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t388;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t388;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t389;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t389;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t390;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t390;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t391;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t391;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t392;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t392;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t393;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t393;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t394;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t394;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t395;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t395;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t396;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t396;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t397;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t397;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t398;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t398;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t399;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t399;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t400;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t400;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t401;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t401;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t402;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t402;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t403;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t403;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t404;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t404;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t405;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t405;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t406;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t406;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t407;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t407;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t408;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t408;
```
