# Devirtualized pseudocode — chain driver_1403f9e94

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f9e94` |
| seed | `0x9e56551cd7fe95e7` |
| insns_emulated | `3461` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x52085ed025522adb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 836 |
| raw mem_writes | 6118 |
| stmts after lifting | 1990 |
| constant-only writes before fold | 1144 |
| constant-only writes after fold  | 1144 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 550 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x6cba517e2bc6e586
   rcx = 0xcfa848e99902477a
   rdx = 0x52085ed025521723
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x52085ed025522add
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3788)
    t2 = (v3770 * v3789)
    t3 = (v3807 + v3741)
    t4 = (v3811 + v3872)
    t5 = (v3880 - v3700)
    t6 = (v3896 + v3888)
    t7 = (v5001 ^ v4997)
    t8 = (v5003 * v4997)
    t9 = (v5014 >> 0x3c)
   t10 = (v5023 >> 0x20)
   t11 = (v5025 >> (zext<64>(extract<7:0>(v5016)) & 0x3f))
   t12 = (v5041 ^ v5039)
   t13 = (v5045 * v5039)
   t14 = (v5056 >> 0x3c)
   t15 = (v5065 >> 0x20)
   t16 = (v5067 >> (zext<64>(extract<7:0>(v5058)) & 0x3f))
   t17 = (v5032 ^ v5010)
   t18 = (v5081 * v4997)
   t19 = (v5074 ^ v5052)
   t20 = (v5092 * v5039)
   t21 = (v5088 ^ v5099)
   t22 = (v5110 ^ v5103)
   t23 = (v5121 ^ v5119)
   t24 = (v5123 * v5119)
   t25 = (v5134 >> 0x3c)
   t26 = (v5143 >> 0x20)
   t27 = (v5145 >> (zext<64>(extract<7:0>(v5136)) & 0x3f))
   t28 = (v5152 ^ v5130)
   t29 = (v5159 * v5119)
   t30 = (v5166 ^ v5099)
   t31 = (v5177 ^ v5170)
   t32 = (v5188 ^ v5186)
   t33 = (v5192 * v5186)
   t34 = (v5203 >> 0x3c)
   t35 = (v5212 >> 0x20)
   t36 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t37 = (v5179 | v5112)
   t38 = (v5221 ^ v5199)
   t39 = (v5235 * v5186)
   t40 = (v5242 ^ v5099)
   t41 = (v5253 ^ v5246)
   t42 = (v5255 | v5228)
   t43 = concat(0x0, ((v5341 == 1) ? 0x1 : 0x0))
   t44 = (v5347 ^ v5345)
   t45 = (v5349 * v5345)
   t46 = (v5360 >> 0x3c)
   t47 = (v5369 >> 0x20)
   t48 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
   t49 = (v5378 ^ v5356)
   t50 = (v5402 * v5345)
   t51 = (v5409 ^ v5099)
   t52 = (v5420 - v4792)
   t53 = (v5452 + v5444)
   t54 = concat(extract<63:8>(v5469), 0x0)
   t55 = (v5700 - v5710)
   t56 = (v5804 - v5806)
   t57 = (v5839 + v5806)
   t58 = (v5922 & v5924)
   t59 = (v5912 & v5924)
   t60 = (v5901 >> 0x24)
   t61 = zext<?>(v5956)
   t62 = zext<?>(v5972)
   t63 = zext<?>(v5998)
   t64 = (v5999 << 0x24)
   t65 = (v6032 - v6014)
   t66 = (v6042 + v6014)
   t67 = concat(0x0, ((v6267 == 0) ? 0x1 : 0x0))
   t68 = (v6272 & 0xffffffffffffff00)
   t69 = (v6270 | v6274)
   t70 = (v6290 * v6281)
   t71 = (v6322 * v6316)
   t72 = (v6324 + v6292)
   t73 = (v6281 * v6320)
   t74 = (v6316 * v6288)
   t75 = (v6340 + v6336)
   t76 = (v6261 + v6344)
   t77 = (v6368 - v6364)
   t78 = (v6392 + v6344)
   t79 = (v6399 - v6364)
   t80 = (v6423 + v6415)
   t81 = (v6364 + v6328)
   t82 = (v6474 - v6476)
   t83 = (v6486 + v6476)
   t84 = (v6509 & v6511)
   t85 = (v6513 + v6513)
   t86 = (v6511 + v6528)
   t87 = (v6530 - v6520)
   t88 = (v6532 & v6556)
   t89 = (v6565 >> 0x2a)
   t90 = (v6511 >> 0x29)
   t91 = zext<?>(v6581)
   t92 = zext<?>(v6597)
   t93 = (v6534 & v6556)
   t94 = zext<?>(v6621)
   t95 = zext<?>(v6630)
   t96 = (v6631 << 0x2a)
   t97 = (v6639 | v6606)
   t98 = (v6673 - v6683)
   t99 = (v7123 * v7121)
  t100 = (v7129 >> 0x20)
  t101 = (v7138 >> 0x3c)
  t102 = (v7131 >> (zext<64>(extract<7:0>(v7140)) & 0x3f))
  t103 = (v7147 ^ v7125)
  t104 = (v7154 * v7121)
  t105 = (v7161 ^ v7065)
  t106 = concat(extract<63:8>(v7059), vip_ctx_208)
  t107 = (v7176 * v7165)
  t108 = (v7182 ^ v7065)
  t109 = (v7184 ^ v7178)
  t110 = (v7198 * v7165)
  t111 = (v7204 - v7200)
  t112 = extract<63:56>(v2048)
  t113 = extract<55:48>(v2048)
  t114 = extract<47:40>(v2048)
  t115 = extract<39:32>(v2048)
  t116 = extract<31:24>(v2048)
  t117 = extract<23:16>(v2048)
  t118 = extract<15:8>(v2048)
  t119 = extract<63:56>(v2050)
  t120 = extract<55:48>(v2050)
  t121 = extract<47:40>(v2050)
  t122 = extract<39:32>(v2050)
  t123 = extract<31:24>(v2050)
  t124 = extract<23:16>(v2050)
  t125 = extract<15:8>(v2050)
  t126 = extract<63:56>(v2054)
  t127 = extract<55:48>(v2054)
  t128 = extract<47:40>(v2054)
  t129 = extract<39:32>(v2054)
  t130 = extract<31:24>(v2054)
  t131 = extract<23:16>(v2054)
  t132 = extract<15:8>(v2054)
  t133 = extract<63:56>(v2058)
  t134 = extract<55:48>(v2058)
  t135 = extract<47:40>(v2058)
  t136 = extract<39:32>(v2058)
  t137 = extract<31:24>(v2058)
  t138 = extract<23:16>(v2058)
  t139 = extract<15:8>(v2058)
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2053)
  t155 = extract<55:48>(v2053)
  t156 = extract<47:40>(v2053)
  t157 = extract<39:32>(v2053)
  t158 = extract<31:24>(v2053)
  t159 = extract<23:16>(v2053)
  t160 = extract<15:8>(v2053)
  t161 = extract<63:56>(v2055)
  t162 = extract<55:48>(v2055)
  t163 = extract<47:40>(v2055)
  t164 = extract<39:32>(v2055)
  t165 = extract<31:24>(v2055)
  t166 = extract<23:16>(v2055)
  t167 = extract<15:8>(v2055)
  t168 = extract<63:56>(v2057)
  t169 = extract<55:48>(v2057)
  t170 = extract<47:40>(v2057)
  t171 = extract<39:32>(v2057)
  t172 = extract<31:24>(v2057)
  t173 = extract<23:16>(v2057)
  t174 = extract<15:8>(v2057)
  t175 = extract<63:56>(v2403)
  t176 = extract<55:48>(v2403)
  t177 = extract<47:40>(v2403)
  t178 = extract<39:32>(v2403)
  t179 = extract<31:24>(v2403)
  t180 = extract<23:16>(v2403)
  t181 = extract<15:8>(v2403)
  t182 = extract<63:56>(v2059)
  t183 = extract<55:48>(v2059)
  t184 = extract<47:40>(v2059)
  t185 = extract<39:32>(v2059)
  t186 = extract<31:24>(v2059)
  t187 = extract<23:16>(v2059)
  t188 = extract<15:8>(v2059)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v2805)
  t197 = extract<55:48>(v2805)
  t198 = extract<47:40>(v2805)
  t199 = extract<39:32>(v2805)
  t200 = extract<31:24>(v2805)
  t201 = extract<23:16>(v2805)
  t202 = extract<15:8>(v2805)
  t203 = extract<63:56>(v2818)
  t204 = extract<55:48>(v2818)
  t205 = extract<47:40>(v2818)
  t206 = extract<39:32>(v2818)
  t207 = extract<31:24>(v2818)
  t208 = extract<23:16>(v2818)
  t209 = extract<15:8>(v2818)
  t210 = extract<63:56>(v2937)
  t211 = extract<55:48>(v2937)
  t212 = extract<47:40>(v2937)
  t213 = extract<39:32>(v2937)
  t214 = extract<31:24>(v2937)
  t215 = extract<23:16>(v2937)
  t216 = extract<15:8>(v2937)
  t217 = extract<63:56>(v2970)
  t218 = extract<55:48>(v2970)
  t219 = extract<47:40>(v2970)
  t220 = extract<39:32>(v2970)
  t221 = extract<31:24>(v2970)
  t222 = extract<23:16>(v2970)
  t223 = extract<15:8>(v2970)
  t224 = extract<63:56>(v2996)
  t225 = extract<55:48>(v2996)
  t226 = extract<47:40>(v2996)
  t227 = extract<39:32>(v2996)
  t228 = extract<31:24>(v2996)
  t229 = extract<23:16>(v2996)
  t230 = extract<15:8>(v2996)
  t231 = extract<63:56>(v3022)
  t232 = extract<55:48>(v3022)
  t233 = extract<47:40>(v3022)
  t234 = extract<39:32>(v3022)
  t235 = extract<31:24>(v3022)
  t236 = extract<23:16>(v3022)
  t237 = extract<15:8>(v3022)
  t238 = extract<63:56>(v3035)
  t239 = extract<55:48>(v3035)
  t240 = extract<47:40>(v3035)
  t241 = extract<39:32>(v3035)
  t242 = extract<31:24>(v3035)
  t243 = extract<23:16>(v3035)
  t244 = extract<15:8>(v3035)
  t245 = extract<63:56>(v3048)
  t246 = extract<55:48>(v3048)
  t247 = extract<47:40>(v3048)
  t248 = extract<39:32>(v3048)
  t249 = extract<31:24>(v3048)
  t250 = extract<23:16>(v3048)
  t251 = extract<15:8>(v3048)
  t252 = extract<63:56>(v3061)
  t253 = extract<55:48>(v3061)
  t254 = extract<47:40>(v3061)
  t255 = extract<39:32>(v3061)
  t256 = extract<31:24>(v3061)
  t257 = extract<23:16>(v3061)
  t258 = extract<15:8>(v3061)
  t259 = extract<63:56>(v3074)
  t260 = extract<55:48>(v3074)
  t261 = extract<47:40>(v3074)
  t262 = extract<39:32>(v3074)
  t263 = extract<31:24>(v3074)
  t264 = extract<23:16>(v3074)
  t265 = extract<15:8>(v3074)
  t266 = (extract<31:0>(v3786) >> 0x1f)
  t267 = extract<63:56>(v3789)
  t268 = extract<55:48>(v3789)
  t269 = extract<47:40>(v3789)
  t270 = extract<39:32>(v3789)
  t271 = extract<31:24>(v3788)
  t272 = extract<23:16>(v3788)
  t273 = extract<15:8>(v3788)
  t274 = extract<63:56>(v5843)
  t275 = extract<55:48>(v5843)
  t276 = extract<47:40>(v5843)
  t277 = extract<39:32>(v5843)
  t278 = extract<31:24>(v5843)
  t279 = extract<23:16>(v5843)
  t280 = extract<15:8>(v5843)
  t281 = extract<63:56>(v5878)
  t282 = extract<55:48>(v5878)
  t283 = extract<47:40>(v5878)
  t284 = extract<39:32>(v5878)
  t285 = extract<31:24>(v5878)
  t286 = extract<23:16>(v5878)
  t287 = extract<15:8>(v5878)
  t288 = extract<31:0>(v5947)
  t289 = (v5933 - v5926)
  t290 = (extract<31:0>(v5947) + zext<?>(v5966))
  t291 = (v5972 - (v5956 + zext<?>(v5990)))
  t292 = extract<63:56>(v6014)
  t293 = extract<55:48>(v6014)
  t294 = extract<47:40>(v6014)
  t295 = extract<39:32>(v6014)
  t296 = extract<31:24>(v6014)
  t297 = extract<23:16>(v6014)
  t298 = extract<15:8>(v6014)
  t299 = extract<63:56>(v6046)
  t300 = extract<55:48>(v6046)
  t301 = extract<47:40>(v6046)
  t302 = extract<39:32>(v6046)
  t303 = extract<31:24>(v6046)
  t304 = extract<23:16>(v6046)
  t305 = extract<15:8>(v6046)
  t306 = extract<63:56>(v6235)
  t307 = extract<55:48>(v6235)
  t308 = extract<47:40>(v6235)
  t309 = extract<39:32>(v6235)
  t310 = extract<31:24>(v6235)
  t311 = extract<23:16>(v6235)
  t312 = extract<15:8>(v6235)
  t313 = extract<31:0>(v6261)
  t314 = extract<63:56>(v6455)
  t315 = extract<55:48>(v6455)
  t316 = extract<47:40>(v6455)
  t317 = extract<39:32>(v6455)
  t318 = extract<31:24>(v6455)
  t319 = extract<23:16>(v6455)
  t320 = extract<15:8>(v6455)
  t321 = extract<63:56>(v6490)
  t322 = extract<55:48>(v6490)
  t323 = extract<47:40>(v6490)
  t324 = extract<39:32>(v6490)
  t325 = extract<31:24>(v6490)
  t326 = extract<23:16>(v6490)
  t327 = extract<15:8>(v6490)
  t328 = (extract<31:0>(v6574) & 0x33eaa7)
  t329 = (v6558 - v6528)
  t330 = (extract<31:0>(v6567) + zext<?>(v6591))
  t331 = (v6558 - v6606)
  t332 = (v6597 - (v6581 + zext<?>(v6615)))
  t333 = (v6621 + 0x39f553)
  t334 = extract<63:56>(v6707)
  t335 = extract<55:48>(v6707)
  t336 = extract<47:40>(v6707)
  t337 = extract<39:32>(v6707)
  t338 = extract<31:24>(v6707)
  t339 = extract<23:16>(v6707)
  t340 = extract<15:8>(v6707)
  t341 = extract<63:56>(v7029)
  t342 = extract<55:48>(v7029)
  t343 = extract<47:40>(v7029)
  t344 = extract<39:32>(v7029)
  t345 = extract<31:24>(v7029)
  t346 = extract<23:16>(v7029)
  t347 = extract<15:8>(v7029)
  t348 = extract<63:56>(v7059)
  t349 = extract<55:48>(v7059)
  t350 = extract<47:40>(v7059)
  t351 = extract<39:32>(v7059)
  t352 = extract<31:24>(v7059)
  t353 = extract<23:16>(v7059)
  t354 = extract<15:8>(v7059)
  t355 = extract<7:0>(v7200)
  t356 = (0x2 * extract<7:0>(v7200))
  t357 = (0x3 * extract<7:0>(v7200))
  t358 = (0x4 * extract<7:0>(v7200))
  t359 = (0x5 * extract<7:0>(v7200))
  t360 = (0x6 * extract<7:0>(v7200))
  t361 = (0x7 * extract<7:0>(v7200))
  t362 = (0x8 * extract<7:0>(v7200))
  t363 = (0x9 * extract<7:0>(v7200))
  t364 = (0xa * extract<7:0>(v7200))
  t365 = (0xb * extract<7:0>(v7200))
  t366 = (0xc * extract<7:0>(v7200))
  t367 = (0xd * extract<7:0>(v7200))
  t368 = (0xe * extract<7:0>(v7200))
  t369 = (0xf * extract<7:0>(v7200))
  t370 = (0x10 * extract<7:0>(v7200))
  t371 = (0x11 * extract<7:0>(v7200))
  t372 = (0x12 * extract<7:0>(v7200))
  t373 = (0x13 * extract<7:0>(v7200))
  t374 = (0x14 * extract<7:0>(v7200))
  t375 = (0x15 * extract<7:0>(v7200))
  t376 = (0x16 * extract<7:0>(v7200))
  t377 = (0x17 * extract<7:0>(v7200))
  t378 = (0x18 * extract<7:0>(v7200))
  t379 = (0x19 * extract<7:0>(v7200))
  t380 = (0x1a * extract<7:0>(v7200))
  t381 = (0x1b * extract<7:0>(v7200))
  t382 = (0x1c * extract<7:0>(v7200))
  t383 = (0x1d * extract<7:0>(v7200))
  t384 = (0x1e * extract<7:0>(v7200))
  t385 = (0x1f * extract<7:0>(v7200))
  t386 = (0x20 * extract<7:0>(v7200))
  t387 = (0x21 * extract<7:0>(v7200))
  t388 = (0x22 * extract<7:0>(v7200))
  t389 = (0x23 * extract<7:0>(v7200))
  t390 = (0x24 * extract<7:0>(v7200))
  t391 = (0x25 * extract<7:0>(v7200))
  t392 = (0x26 * extract<7:0>(v7200))
  t393 = (0x27 * extract<7:0>(v7200))
  t394 = (0x28 * extract<7:0>(v7200))
  t395 = (0x29 * extract<7:0>(v7200))
  t396 = (0x2a * extract<7:0>(v7200))
  t397 = (0x2b * extract<7:0>(v7200))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140094cab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c2ed1d: mov rbp, rsp
    rbp = v2770;

    // 0x141c2ed27: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c2ed32: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c2ed3b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141c2ed53: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141c2ed5b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141c2eda8: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141c2edb4: imul rsi, rdx
    rsi = v2929;

    // 0x141c2edbe: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141c2edca: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141c2edd6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141c2ede5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141c2edf1: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c2ee00: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141c2ee0f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141c2ee1e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141c2ee2a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c2ee51: mov rsi, r10
    rsi = v2846;

    // 0x141c2ee62: mov rdi, r13
    rdi = v3113;

    // 0x141c2ee75: mov r14, rcx
    r14 = v3089;

    // 0x141c2ee80: mov rdx, rcx
    rdx = v3089;

    // 0x141c2eea0: mov r11, rdx
    r11 = v3146;

    // 0x141c2eec4: mov rax, rdx
    rax = v3146;

    // 0x141c2eec7: mov rsi, rdx
    rsi = v3146;

    // 0x141c2eeca: xor rax, r12
    rax = v3225;

    // 0x141c2eed1: mov rcx, rax
    rcx = v3238;

    // 0x141c2eed8: mov rdx, rax
    rdx = v3238;

    // 0x141c2eef9: mov r12, rsi
    r12 = v3229;

    // 0x141c2eefc: xor r12, rax
    r12 = v3292;

    // 0x141c2ef03: mov rcx, r12
    rcx = v3303;

    // 0x141c2ef0a: mov r14, r12
    r14 = v3303;

    // 0x141c2ef28: mov rax, rsi
    rax = v3229;

    // 0x141c2ef32: xor rax, r15
    rax = v3350;

    // 0x141c2ef39: mov rcx, rax
    rcx = v3372;

    // 0x141c2ef40: mov r12, rax
    r12 = v3372;

    // 0x141c2ef7b: xor rsi, rdx
    rsi = v3444;

    // 0x141c2ef82: mov rcx, rsi
    rcx = v3453;

    // 0x141c2ef89: mov r12, rsi
    r12 = v3453;

    // 0x141c2efca: mov rdx, rcx
    rdx = v3553;

    // 0x141c2efcd: mov r8, qword ptr [rbp - 0x60]
    r8 = v2983;

    // 0x141c2efde: mov rsi, rcx
    rsi = v3567;

    // 0x141c2efe1: sub r10, rax
    r10 = v3575;

    // 0x141c2efe7: add r9, rax
    r9 = v3593;

    // 0x141c2efea: mov r15, qword ptr [rbp - 0x28]
    r15 = v2874;

    // 0x141c2efee: imul r10, r15
    r10 = v3585;

    // 0x141c2f011: mov r14, qword ptr [rbp - 0x50]
    r14 = v2846;

    // 0x141c2f02f: mov r10, rdx
    r10 = v3561;

    // 0x141c2f036: sub rcx, rdi
    rcx = v3667;

    // 0x141c2f039: imul rcx, r15
    rcx = v3692;

    // 0x141c2f061: mov r11, rsi
    r11 = v3735;

    // 0x141c2f071: mov r12, qword ptr [rbp - 0x30]
    r12 = v2844;

    // 0x141c2f078: mov rsi, r13
    rsi = v3750;

    // 0x141c2f08b: add rdi, rax
    rdi = v3642;

    // 0x141c2f08e: mov rax, qword ptr [rbp - 0x88]
    rax = v3022;

    // 0x141c2f095: shr eax, 0x1f
    rax = t1;

    // 0x141c2f09c: imul r8, rax
    r8 = t2;

    // 0x141c2f0a0: add r8, rdx
    r8 = t3;

    // 0x141c2f0c4: lea rax, [rbx + r13]
    rax = v3821;

    // 0x141c2f0c8: mov rdx, r12
    rdx = v3748;

    // 0x141c2f0d1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2983;

    // 0x141c2f0d8: add r8, rdx
    r8 = t4;

    // 0x141c2f0db: sub r8, rcx
    r8 = t5;

    // 0x141c2f0e8: add rdx, r8
    rdx = t6;

    // 0x141c2f0fc: add rdi, rdx
    rdi = v3914;

    // 0x141c2f12e: imul rax, r15
    rax = v3968;

    // 0x141c2f135: sub r9, r13
    r9 = v3988;

    // 0x141c2f138: add rbx, r13
    rbx = v3854;

    // 0x141c2f142: add rbx, r9
    rbx = v4012;

    // 0x141c2f153: mov r11, r14
    r11 = v3640;

    // 0x141c2f186: mov r9, rdx
    r9 = v4091;

    // 0x141c2f193: mov rdi, r8
    rdi = v3947;

    // 0x141c2f196: xor rdi, rdx
    rdi = v4101;

    // 0x141c2f19d: mov rcx, rdi
    rcx = v4112;

    // 0x141c2f1a4: mov rsi, rdi
    rsi = v4112;

    // 0x141c2f1ae: imul rax, r15
    rax = v4073;

    // 0x141c2f1ca: mov rdi, r8
    rdi = v3947;

    // 0x141c2f1cd: xor rdi, rdx
    rdi = v4175;

    // 0x141c2f1d4: mov rcx, rdi
    rcx = v4186;

    // 0x141c2f1db: mov rax, rdi
    rax = v4186;

    // 0x141c2f1f9: mov rdi, r8
    rdi = v3947;

    // 0x141c2f1fc: mov r9, r8
    r9 = v3947;

    // 0x141c2f1ff: xor rdi, rdx
    rdi = v4233;

    // 0x141c2f206: mov rcx, rdi
    rcx = v4246;

    // 0x141c2f20d: mov r8, rdi
    r8 = v4246;

    // 0x141c2f245: mov r10, qword ptr [rbp - 0x38]
    r10 = v3561;

    // 0x141c2f249: mov rdi, r10
    rdi = v4313;

    // 0x141c2f26a: mov rdi, r9
    rdi = v4237;

    // 0x141c2f274: xor rdi, rdx
    rdi = v4348;

    // 0x141c2f27b: mov rcx, rdi
    rcx = v4370;

    // 0x141c2f282: mov r8, rdi
    r8 = v4370;

    // 0x141c2f2ad: mov rbx, rcx
    rbx = v4431;

    // 0x141c2f2be: mov rdi, r9
    rdi = v4237;

    // 0x141c2f2c1: xor rdi, rdx
    rdi = v4451;

    // 0x141c2f2c8: mov rcx, rdi
    rcx = v4462;

    // 0x141c2f2cf: mov rsi, rdi
    rsi = v4462;

    // 0x141c2f304: mov r8, qword ptr [rbp - 0x70]
    r8 = v3009;

    // 0x141c2f308: mov rdx, r8
    rdx = v4521;

    // 0x141c2f30b: xor rdx, rax
    rdx = v4519;

    // 0x141c2f312: mov rcx, rdx
    rcx = v4532;

    // 0x141c2f319: mov rdi, rdx
    rdi = v4532;

    // 0x141c2f32d: add rcx, r13
    rcx = v4561;

    // 0x141c2f333: mov r10, rcx
    r10 = v4571;

    // 0x141c2f347: mov rsi, r8
    rsi = v4521;

    // 0x141c2f34a: xor rsi, rdx
    rsi = v4592;

    // 0x141c2f351: mov rcx, rsi
    rcx = v4603;

    // 0x141c2f358: mov rax, rsi
    rax = v4603;

    // 0x141c2f376: mov rsi, r8
    rsi = v4521;

    // 0x141c2f379: mov r9, r8
    r9 = v4521;

    // 0x141c2f37c: xor rsi, rdx
    rsi = v4650;

    // 0x141c2f383: mov rcx, rsi
    rcx = v4663;

    // 0x141c2f38a: mov r8, rsi
    r8 = v4663;

    // 0x141c2f3cd: sub r13, r10
    r13 = v4515;

    // 0x141c2f3da: add r14, r13
    r14 = v4771;

    // 0x141c2f3e4: imul r14, rsi
    r14 = v4773;

    // 0x141c2f3f8: mov rdi, r9
    rdi = v4654;

    // 0x141c2f3fb: mov r10, r9
    r10 = v4654;

    // 0x141c2f3fe: xor rdi, rsi
    rdi = v4805;

    // 0x141c2f405: mov rcx, rdi
    rcx = v4818;

    // 0x141c2f40c: mov r9, rdi
    r9 = v4818;

    // 0x141c2f435: mov r8, rdx
    r8 = v4889;

    // 0x141c2f446: mov rdi, r10
    rdi = v4809;

    // 0x141c2f449: xor rdi, rsi
    rdi = v4895;

    // 0x141c2f450: mov rcx, rdi
    rcx = v4906;

    // 0x141c2f457: mov r9, rdi
    r9 = v4906;

    // 0x141c2f472: add r9, r13
    r9 = v4964;

    // 0x141c2f48f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2970;

    // 0x141c2f493: mov r9, rsi
    r9 = v4999;

    // 0x141c2f496: xor r9, rdi
    r9 = t7;

    // 0x141c2f499: imul r9, rdi
    r9 = t8;

    // 0x141c2f49d: mov rcx, r9
    rcx = v5010;

    // 0x141c2f4a0: shr rcx, 0x3c
    rcx = t9;

    // 0x141c2f4a4: mov rdx, r9
    rdx = v5010;

    // 0x141c2f4a7: shr rdx, 0x20
    rdx = t10;

    // 0x141c2f4ab: shr rdx, cl
    rdx = t11;

    // 0x141c2f4b8: mov rax, rsi
    rax = v4999;

    // 0x141c2f4bb: mov r10, rsi
    r10 = v4999;

    // 0x141c2f4be: xor rax, r15
    rax = t12;

    // 0x141c2f4c1: imul rax, r15
    rax = t13;

    // 0x141c2f4c5: mov rcx, rax
    rcx = v5052;

    // 0x141c2f4c8: shr rcx, 0x3c
    rcx = t14;

    // 0x141c2f4cc: mov rsi, rax
    rsi = v5052;

    // 0x141c2f4cf: shr rsi, 0x20
    rsi = t15;

    // 0x141c2f4d3: shr rsi, cl
    rsi = t16;

    // 0x141c2f4d6: xor rdx, r9
    rdx = t17;

    // 0x141c2f4d9: imul rdx, rdi
    rdx = t18;

    // 0x141c2f4dd: xor rsi, rax
    rsi = t19;

    // 0x141c2f4e0: imul rsi, r15
    rsi = t20;

    // 0x141c2f4e4: xor rdx, rsi
    rdx = t21;

    // 0x141c2f4f1: xor rax, rdx
    rax = t22;

    // 0x141c2f4fe: mov rdi, r10
    rdi = v5043;

    // 0x141c2f501: xor rdi, rdx
    rdi = t23;

    // 0x141c2f504: imul rdi, rdx
    rdi = t24;

    // 0x141c2f508: mov rcx, rdi
    rcx = v5130;

    // 0x141c2f50b: shr rcx, 0x3c
    rcx = t25;

    // 0x141c2f50f: mov r9, rdi
    r9 = v5130;

    // 0x141c2f512: shr r9, 0x20
    r9 = t26;

    // 0x141c2f516: shr r9, cl
    r9 = t27;

    // 0x141c2f519: xor r9, rdi
    r9 = t28;

    // 0x141c2f51c: imul r9, rdx
    r9 = t29;

    // 0x141c2f520: xor r9, rsi
    r9 = t30;

    // 0x141c2f52d: xor rdx, r9
    rdx = t31;

    // 0x141c2f53a: mov r9, r10
    r9 = v5043;

    // 0x141c2f53d: mov r13, r10
    r13 = v5043;

    // 0x141c2f540: xor r9, rdi
    r9 = t32;

    // 0x141c2f543: imul r9, rdi
    r9 = t33;

    // 0x141c2f547: mov rcx, r9
    rcx = v5199;

    // 0x141c2f54a: shr rcx, 0x3c
    rcx = t34;

    // 0x141c2f54e: mov r15, r9
    r15 = v5199;

    // 0x141c2f551: shr r15, 0x20
    r15 = t35;

    // 0x141c2f555: shr r15, cl
    r15 = t36;

    // 0x141c2f558: or rdx, rax
    rdx = t37;

    // 0x141c2f55b: xor r15, r9
    r15 = t38;

    // 0x141c2f55e: imul r15, rdi
    r15 = t39;

    // 0x141c2f562: xor r15, rsi
    r15 = t40;

    // 0x141c2f56f: xor rax, r15
    rax = t41;

    // 0x141c2f579: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3737;

    // 0x141c2f583: lea rdi, [r14 + rbx]
    rdi = v4792;

    // 0x141c2f58e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4763;

    // 0x141c2f595: mov r9, r8
    r9 = v5290;

    // 0x141c2f5b6: or rax, rdx
    rax = t42;

    // 0x141c2f5b9: sete r15b
    r15 = t43;

    // 0x141c2f5c7: mov rax, r13
    rax = v5190;

    // 0x141c2f5ca: xor rax, r10
    rax = t44;

    // 0x141c2f5cd: imul rax, r10
    rax = t45;

    // 0x141c2f5d1: mov rcx, rax
    rcx = v5356;

    // 0x141c2f5d4: shr rcx, 0x3c
    rcx = t46;

    // 0x141c2f5d8: mov rdx, rax
    rdx = v5356;

    // 0x141c2f5db: shr rdx, 0x20
    rdx = t47;

    // 0x141c2f5df: shr rdx, cl
    rdx = t48;

    // 0x141c2f5ec: mov r13, qword ptr [rbp - 0x20]
    r13 = v4024;

    // 0x141c2f5f0: mov r12, qword ptr [rbp - 0x40]
    r12 = v4145;

    // 0x141c2f5f8: xor rdx, rax
    rdx = t49;

    // 0x141c2f5fb: imul rdx, r10
    rdx = t50;

    // 0x141c2f5ff: xor rdx, rsi
    rdx = t51;

    // 0x141c2f602: add rdx, r8
    rdx = v5413;

    // 0x141c2f605: sub rdx, r14
    rdx = t52;

    // 0x141c2f608: sub rdx, rbx
    rdx = v5428;

    // 0x141c2f60b: sub rdx, rdi
    rdx = v5436;

    // 0x141c2f618: add rax, rdx
    rax = t53;

    // 0x141c2f61e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3789;

    // 0x141c2f622: and cl, r11b
    rcx = t54;

    // 0x141c2f625: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4317;

    // 0x141c2f62c: add rdx, qword ptr [rbp - 0x90]
    rdx = v2792;

    // 0x141c2f633: add rdx, qword ptr [rbp - 0xb0]
    rdx = v5480;

    // 0x141c2f641: sub r9, rdi
    r9 = v5294;

    // 0x141c2f644: add rdx, rdi
    rdx = v5496;

    // 0x141c2f64f: sub r9, rax
    r9 = v5504;

    // 0x141c2f652: add rdx, rax
    rdx = v5512;

    // 0x141c2f662: mov rsi, rax
    rsi = v5553;

    // 0x141c2f675: mov r13, qword ptr [rbp - 0x50]
    r13 = v2846;

    // 0x141c2f682: mov r11, qword ptr [rbp - 0x58]
    r11 = v3625;

    // 0x141c2f686: mov rdx, r11
    rdx = v5594;

    // 0x141c2f690: mov r10, rdi
    r10 = v5563;

    // 0x141c2f697: add rsi, r9
    rsi = v5561;

    // 0x141c2f69a: mov rcx, rsi
    rcx = v5622;

    // 0x141c2f6a1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2805;

    // 0x141c2f6a5: sub rdi, rdx
    rdi = v5643;

    // 0x141c2f6a8: mov rax, qword ptr [rbp - 0x38]
    rax = v3561;

    // 0x141c2f6ac: mov r14, rax
    r14 = v5653;

    // 0x141c2f6af: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4431;

    // 0x141c2f6b3: or r14, rbx
    r14 = v5657;

    // 0x141c2f6b6: mov rsi, r14
    rsi = v5659;

    // 0x141c2f6bd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2831;

    // 0x141c2f6c4: mov r8, r12
    r8 = v5672;

    // 0x141c2f6c7: sub r8, rdx
    r8 = v5674;

    // 0x141c2f6ca: add rdx, rsi
    rdx = v5668;

    // 0x141c2f6cd: sub r8, rsi
    r8 = v5676;

    // 0x141c2f6d0: sub rdi, rsi
    rdi = v5645;

    // 0x141c2f6d3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4745;

    // 0x141c2f6d7: imul r8, rsi
    r8 = v5692;

    // 0x141c2f6db: add rdx, r8
    rdx = v5710;

    // 0x141c2f6de: sub rdi, r8
    rdi = t55;

    // 0x141c2f6e1: mov r9, r15
    r9 = v5462;

    // 0x141c2f6e4: or r9, qword ptr [rbp - 0x30]
    r9 = v5312;

    // 0x141c2f6e8: or r9, qword ptr [rbp - 0x28]
    r9 = v4935;

    // 0x141c2f6ec: mov r15, r9
    r15 = v5739;

    // 0x141c2f6ef: or r15, r10
    r15 = v5609;

    // 0x141c2f6fa: add rdi, rdx
    rdi = v5714;

    // 0x141c2f6fd: mov rdx, rdi
    rdx = v5770;

    // 0x141c2f700: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2673;

    // 0x141c2f70e: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2818;

    // 0x141c2f715: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3035;

    // 0x141c2f71c: sub r8, r10
    r8 = t56;

    // 0x141c2f71f: mov rdx, r15
    rdx = v5748;

    // 0x141c2f722: or rdx, rsi
    rdx = v5708;

    // 0x141c2f725: or rdx, rax
    rdx = v5818;

    // 0x141c2f728: or rdx, rbx
    rdx = v5825;

    // 0x141c2f72b: imul r8, rdx
    r8 = v5808;

    // 0x141c2f72f: add r8, r10
    r8 = t57;

    // 0x141c2f736: mov rax, qword ptr [rbp - 0xe8]
    rax = v2937;

    // 0x141c2f73d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3229;

    // 0x141c2f744: sub rax, r8
    rax = v5862;

    // 0x141c2f747: imul rax, rdx
    rax = v5866;

    // 0x141c2f74b: add rax, r8
    rax = v5874;

    // 0x141c2f752: mov rsi, r11
    rsi = v5594;

    // 0x141c2f755: mov r8, r11
    r8 = v5594;

    // 0x141c2f758: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3061;

    // 0x141c2f75c: or r8, rbx
    r8 = v5901;

    // 0x141c2f75f: lea r10, [r11 + rbx]
    r10 = v5901;

    // 0x141c2f763: mov r11, r10
    r11 = v5910;

    // 0x141c2f769: mov r8, rbx
    r8 = v5901;

    // 0x141c2f776: and r8, rax
    r8 = t58;

    // 0x141c2f779: and r11, rax
    r11 = t59;

    // 0x141c2f780: shr rbx, 0x24
    rbx = t60;

    // 0x141c2f787: or r15d, ebx
    r15 = t61;

    // 0x141c2f78d: adc esi, ebx
    rsi = t62;

    // 0x141c2f795: mov rcx, rsi
    rcx = v5973;

    // 0x141c2f798: sbb ecx, r15d
    rcx = t63;

    // 0x141c2f79b: shl rcx, 0x24
    rcx = t64;

    // 0x141c2f79f: or rcx, r10
    rcx = v6007;

    // 0x141c2f7a6: mov rax, qword ptr [rbp - 0xf8]
    rax = v2996;

    // 0x141c2f7ad: sub rax, rcx
    rax = t65;

    // 0x141c2f7b0: imul rax, rdx
    rax = v6034;

    // 0x141c2f7b4: add rax, rcx
    rax = t66;

    // 0x141c2f7c8: mov rax, r12
    rax = v5672;

    // 0x141c2f7cb: mov r10, r12
    r10 = v5672;

    // 0x141c2f818: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5563;

    // 0x141c2f820: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3009;

    // 0x141c2f824: add r10, rcx
    r10 = v6140;

    // 0x141c2f82f: mov r11, qword ptr [rbp - 0x20]
    r11 = v5462;

    // 0x141c2f833: or r11, r15
    r11 = v6180;

    // 0x141c2f836: imul r10, r11
    r10 = v6170;

    // 0x141c2f844: mov rax, qword ptr [rbp - 0x88]
    rax = v3022;

    // 0x141c2f84b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4237;

    // 0x141c2f852: sub rax, rsi
    rax = v6219;

    // 0x141c2f855: imul rax, r11
    rax = v6223;

    // 0x141c2f859: add rax, rsi
    rax = v6231;

    // 0x141c2f866: mov r11, qword ptr [rbp - 0x100]
    r11 = v3048;

    // 0x141c2f870: setns r10b
    r10 = t67;

    // 0x141c2f874: mov r8, r11
    r8 = v6261;

    // 0x141c2f877: and r8, 0xffffffffffffff00
    r8 = t68;

    // 0x141c2f87e: or r10, r8
    r10 = t69;

    // 0x141c2f88f: imul r12, r10
    r12 = t70;

    // 0x141c2f893: mov r8, qword ptr [rbp - 0x38]
    r8 = v3561;

    // 0x141c2f8a0: or rbx, qword ptr [rbp - 0x10]
    rbx = v6307;

    // 0x141c2f8a4: imul rbx, r10
    rbx = v6281;

    // 0x141c2f8b6: imul r8, rbx
    r8 = t71;

    // 0x141c2f8ba: add r8, r12
    r8 = t72;

    // 0x141c2f8bd: imul r10, r13
    r10 = t73;

    // 0x141c2f8c1: imul rbx, rax
    rbx = t74;

    // 0x141c2f8c5: add rbx, r10
    rbx = t75;

    // 0x141c2f8cb: add r10, rbx
    r10 = v6344;

    // 0x141c2f8ce: mov rax, qword ptr [rbp - 0x68]
    rax = v4745;

    // 0x141c2f8d2: imul r10, rax
    r10 = v6354;

    // 0x141c2f8d6: add r11, rbx
    r11 = t76;

    // 0x141c2f8d9: sub r11, r10
    r11 = t77;

    // 0x141c2f8e0: mov r12, r11
    r12 = v6384;

    // 0x141c2f8f1: add r9, rbx
    r9 = t78;

    // 0x141c2f8f4: sub r9, r10
    r9 = t79;

    // 0x141c2f8f7: sub r9, r11
    r9 = v6407;

    // 0x141c2f904: add r11, r9
    r11 = t80;

    // 0x141c2f907: add r10, r8
    r10 = t81;

    // 0x141c2f90a: add r10, r12
    r10 = v6433;

    // 0x141c2f90d: mov r13, qword ptr [rbp - 0x18]
    r13 = v5563;

    // 0x141c2f915: add r10, r11
    r10 = v6441;

    // 0x141c2f91f: mov r8, qword ptr [rbp - 0x80]
    r8 = v3061;

    // 0x141c2f923: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6014;

    // 0x141c2f927: sub r8, rcx
    r8 = t82;

    // 0x141c2f92a: imul r8, rdx
    r8 = v6478;

    // 0x141c2f92e: add r8, rcx
    r8 = t83;

    // 0x141c2f942: mov r12, qword ptr [rbp - 0x78]
    r12 = v2970;

    // 0x141c2f946: and rdx, r12
    rdx = t84;

    // 0x141c2f949: add rdx, rdx
    rdx = t85;

    // 0x141c2f956: lea r8, [r12 + r9]
    r8 = t86;

    // 0x141c2f95a: mov r10, r8
    r10 = v6530;

    // 0x141c2f95d: sub r8, rdx
    r8 = t87;

    // 0x141c2f960: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3074;

    // 0x141c2f967: sub rbx, rsi
    rbx = v6542;

    // 0x141c2f978: and r10, r11
    r10 = t88;

    // 0x141c2f97b: mov rdx, r12
    rdx = v6511;

    // 0x141c2f97e: shr rdx, 0x2a
    rdx = t89;

    // 0x141c2f982: shr r12, 0x29
    r12 = t90;

    // 0x141c2f986: and r12d, 0x33eaa7
    r12 = t91;

    // 0x141c2f990: adc edx, 0
    rdx = t92;

    // 0x141c2f993: and r8, r11
    r8 = t93;

    // 0x141c2f999: sbb edx, r12d
    rdx = t94;

    // 0x141c2f99c: add edx, 0x39f553
    rdx = t95;

    // 0x141c2f9a2: shl rdx, 0x2a
    rdx = t96;

    // 0x141c2f9a6: or rdx, r8
    rdx = t97;

    // 0x141c2f9a9: sub rdx, rsi
    rdx = v6646;

    // 0x141c2f9b0: sub rdx, r14
    rdx = v6653;

    // 0x141c2f9b3: mov r9, rbx
    r9 = v6544;

    // 0x141c2f9b6: sub r9, r14
    r9 = v6671;

    // 0x141c2f9b9: mov rsi, rax
    rsi = v6362;

    // 0x141c2f9bc: imul rdx, rax
    rdx = v6663;

    // 0x141c2f9c0: add r8, rdx
    r8 = v6683;

    // 0x141c2f9c3: sub r9, rdx
    r9 = t98;

    // 0x141c2f9cb: add r9, r8
    r9 = v6687;

    // 0x141c2f9df: imul rcx, r15
    rcx = v6726;

    // 0x141c2fa10: mov r10, qword ptr [rbp - 0x38]
    r10 = v3561;

    // 0x141c2fa22: add rcx, r11
    rcx = v6779;

    // 0x141c2fa2a: sub r11, rcx
    r11 = v6775;

    // 0x141c2fa37: add rdx, r11
    rdx = v6801;

    // 0x141c2fa3a: imul rdx, rsi
    rdx = v6803;

    // 0x141c2fa53: sub r11, rsi
    r11 = v6815;

    // 0x141c2fa68: sub r11, r8
    r11 = v6837;

    // 0x141c2fa8b: sub r11, r9
    r11 = v6859;

    // 0x141c2fa95: add r10, qword ptr [rbp - 0x60]
    r10 = v2983;

    // 0x141c2fa99: add r10, rcx
    r10 = v6907;

    // 0x141c2fa9f: add r10, rsi
    r10 = v6923;

    // 0x141c2faa2: add r10, r8
    r10 = v6931;

    // 0x141c2faa5: add r10, r9
    r10 = v6939;

    // 0x141c2faa8: add r10, r11
    r10 = v6947;

    // 0x141c2fabc: mov r12, rdi
    r12 = v5780;

    // 0x141c2fac6: pop rbp
    rbp = v2057;

    // 0x14042c890: mov rsp, r12
    rsp = v6981;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5778;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5843;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5878;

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
    r9 = v6046;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6200;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6235;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6455;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6490;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6707;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401de73e: mov rax, rcx
    rax = v7009;

    // 0x1401de741: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1401de74b: mov r9, rdx
    r9 = v7065;

    // 0x1401de74e: imul r9, r8
    r9 = t99;

    // 0x1401de752: mov r10, r9
    r10 = v7125;

    // 0x1401de755: shr r10, 0x20
    r10 = t100;

    // 0x1401de759: mov rcx, r9
    rcx = v7125;

    // 0x1401de75c: shr rcx, 0x3c
    rcx = t101;

    // 0x1401de760: shr r10, cl
    r10 = t102;

    // 0x1401de763: xor r10, r9
    r10 = t103;

    // 0x1401de766: imul r10, r8
    r10 = t104;

    // 0x1401de76a: xor r10, rdx
    r10 = t105;

    // 0x1401de76d: mov bl, byte ptr [rax + 8]
    rbx = t106;

    // 0x1401de770: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1401de783: imul rax, r10
    rax = t107;

    // 0x1401de791: xor rcx, rdx
    rcx = t108;

    // 0x1401de794: xor rcx, rax
    rcx = t109;

    // 0x1401de7a1: imul rax, r10
    rax = t110;

    // 0x1401de7ac: sub rdx, rax
    rdx = t111;

    // 0x1401de7af: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t112;
    *(uint8_t*)0x7fff001fee4e = t113;
    *(uint8_t*)0x7fff001fee4d = t114;
    *(uint8_t*)0x7fff001fee4c = t115;
    *(uint8_t*)0x7fff001fee4b = t116;
    *(uint8_t*)0x7fff001fee4a = t117;
    *(uint8_t*)0x7fff001fee49 = t118;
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
    *(uint8_t*)0x7fff001fee77 = t119;
    *(uint8_t*)0x7fff001fee76 = t120;
    *(uint8_t*)0x7fff001fee75 = t121;
    *(uint8_t*)0x7fff001fee74 = t122;
    *(uint8_t*)0x7fff001fee73 = t123;
    *(uint8_t*)0x7fff001fee72 = t124;
    *(uint8_t*)0x7fff001fee71 = t125;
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
    *(uint8_t*)0x7fff001fee97 = t126;
    *(uint8_t*)0x7fff001fee96 = t127;
    *(uint8_t*)0x7fff001fee95 = t128;
    *(uint8_t*)0x7fff001fee94 = t129;
    *(uint8_t*)0x7fff001fee93 = t130;
    *(uint8_t*)0x7fff001fee92 = t131;
    *(uint8_t*)0x7fff001fee91 = t132;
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
    *(uint8_t*)0x7fff001feecf = t133;
    *(uint8_t*)0x7fff001feece = t134;
    *(uint8_t*)0x7fff001feecd = t135;
    *(uint8_t*)0x7fff001feecc = t136;
    *(uint8_t*)0x7fff001feecb = t137;
    *(uint8_t*)0x7fff001feeca = t138;
    *(uint8_t*)0x7fff001feec9 = t139;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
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
    *(uint8_t*)0x7fff001fef2f = t147;
    *(uint8_t*)0x7fff001fef2e = t148;
    *(uint8_t*)0x7fff001fef2d = t149;
    *(uint8_t*)0x7fff001fef2c = t150;
    *(uint8_t*)0x7fff001fef2b = t151;
    *(uint8_t*)0x7fff001fef2a = t152;
    *(uint8_t*)0x7fff001fef29 = t153;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t154;
    *(uint8_t*)0x7fff001fef3e = t155;
    *(uint8_t*)0x7fff001fef3d = t156;
    *(uint8_t*)0x7fff001fef3c = t157;
    *(uint8_t*)0x7fff001fef3b = t158;
    *(uint8_t*)0x7fff001fef3a = t159;
    *(uint8_t*)0x7fff001fef39 = t160;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t161;
    *(uint8_t*)0x7fff001fef46 = t162;
    *(uint8_t*)0x7fff001fef45 = t163;
    *(uint8_t*)0x7fff001fef44 = t164;
    *(uint8_t*)0x7fff001fef43 = t165;
    *(uint8_t*)0x7fff001fef42 = t166;
    *(uint8_t*)0x7fff001fef41 = t167;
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
    *(uint8_t*)0x7fff001fef67 = t168;
    *(uint8_t*)0x7fff001fef66 = t169;
    *(uint8_t*)0x7fff001fef65 = t170;
    *(uint8_t*)0x7fff001fef64 = t171;
    *(uint8_t*)0x7fff001fef63 = t172;
    *(uint8_t*)0x7fff001fef62 = t173;
    *(uint8_t*)0x7fff001fef61 = t174;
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
    *(uint8_t*)0x7fff001fef97 = t175;
    *(uint8_t*)0x7fff001fef96 = t176;
    *(uint8_t*)0x7fff001fef95 = t177;
    *(uint8_t*)0x7fff001fef94 = t178;
    *(uint8_t*)0x7fff001fef93 = t179;
    *(uint8_t*)0x7fff001fef92 = t180;
    *(uint8_t*)0x7fff001fef91 = t181;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t182;
    *(uint8_t*)0x7fff001fef9e = t183;
    *(uint8_t*)0x7fff001fef9d = t184;
    *(uint8_t*)0x7fff001fef9c = t185;
    *(uint8_t*)0x7fff001fef9b = t186;
    *(uint8_t*)0x7fff001fef9a = t187;
    *(uint8_t*)0x7fff001fef99 = t188;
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
    *(uint8_t*)0x7fff001fefb7 = t189;
    *(uint8_t*)0x7fff001fefb6 = t190;
    *(uint8_t*)0x7fff001fefb5 = t191;
    *(uint8_t*)0x7fff001fefb4 = t192;
    *(uint8_t*)0x7fff001fefb3 = t193;
    *(uint8_t*)0x7fff001fefb2 = t194;
    *(uint8_t*)0x7fff001fefb1 = t195;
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

    // 0x1403f9eab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140094cbc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140094ccd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c2ed1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t168;
    *(uint8_t*)0x7fff001fee36 = t169;
    *(uint8_t*)0x7fff001fee35 = t170;
    *(uint8_t*)0x7fff001fee34 = t171;
    *(uint8_t*)0x7fff001fee33 = t172;
    *(uint8_t*)0x7fff001fee32 = t173;
    *(uint8_t*)0x7fff001fee31 = t174;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c2ed2b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x73;
    *(uint8_t*)0x7fff001feda6 = 0x14;
    *(uint8_t*)0x7fff001feda5 = 0x62;
    *(uint8_t*)0x7fff001feda4 = 0xea;
    *(uint8_t*)0x7fff001feda3 = 0xa8;
    *(uint8_t*)0x7fff001feda2 = 0xcb;
    *(uint8_t*)0x7fff001feda1 = 0x5f;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x141c2ed37: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t196;
    *(uint8_t*)0x7fff001fedee = t197;
    *(uint8_t*)0x7fff001feded = t198;
    *(uint8_t*)0x7fff001fedec = t199;
    *(uint8_t*)0x7fff001fedeb = t200;
    *(uint8_t*)0x7fff001fedea = t201;
    *(uint8_t*)0x7fff001fede9 = t202;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x141c2ed40: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t203;
    *(uint8_t*)0x7fff001fed46 = t204;
    *(uint8_t*)0x7fff001fed45 = t205;
    *(uint8_t*)0x7fff001fed44 = t206;
    *(uint8_t*)0x7fff001fed43 = t207;
    *(uint8_t*)0x7fff001fed42 = t208;
    *(uint8_t*)0x7fff001fed41 = t209;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x141c2ed4c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x141c2ed7c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x205f3902faf8686a;

    // 0x141c2ed82: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2874;

    // 0x141c2ed8d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2844;

    // 0x141c2ed94: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x141c2edad: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t210;
    *(uint8_t*)0x7fff001fed4e = t211;
    *(uint8_t*)0x7fff001fed4d = t212;
    *(uint8_t*)0x7fff001fed4c = t213;
    *(uint8_t*)0x7fff001fed4b = t214;
    *(uint8_t*)0x7fff001fed4a = t215;
    *(uint8_t*)0x7fff001fed49 = t216;
    *(uint64_t*)0x7fff001fed48 = v2937;

    // 0x141c2edc6: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t217;
    *(uint8_t*)0x7fff001fedbe = t218;
    *(uint8_t*)0x7fff001fedbd = t219;
    *(uint8_t*)0x7fff001fedbc = t220;
    *(uint8_t*)0x7fff001fedbb = t221;
    *(uint8_t*)0x7fff001fedba = t222;
    *(uint8_t*)0x7fff001fedb9 = t223;
    *(uint64_t*)0x7fff001fedb8 = v2970;

    // 0x141c2edd2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2983;

    // 0x141c2edde: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t224;
    *(uint8_t*)0x7fff001fed3e = t225;
    *(uint8_t*)0x7fff001fed3d = t226;
    *(uint8_t*)0x7fff001fed3c = t227;
    *(uint8_t*)0x7fff001fed3b = t228;
    *(uint8_t*)0x7fff001fed3a = t229;
    *(uint8_t*)0x7fff001fed39 = t230;
    *(uint64_t*)0x7fff001fed38 = v2996;

    // 0x141c2eded: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3009;

    // 0x141c2edf9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t231;
    *(uint8_t*)0x7fff001fedae = t232;
    *(uint8_t*)0x7fff001fedad = t233;
    *(uint8_t*)0x7fff001fedac = t234;
    *(uint8_t*)0x7fff001fedab = t235;
    *(uint8_t*)0x7fff001fedaa = t236;
    *(uint8_t*)0x7fff001feda9 = t237;
    *(uint64_t*)0x7fff001feda8 = v3022;

    // 0x141c2ee08: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t238;
    *(uint8_t*)0x7fff001fed5e = t239;
    *(uint8_t*)0x7fff001fed5d = t240;
    *(uint8_t*)0x7fff001fed5c = t241;
    *(uint8_t*)0x7fff001fed5b = t242;
    *(uint8_t*)0x7fff001fed5a = t243;
    *(uint8_t*)0x7fff001fed59 = t244;
    *(uint64_t*)0x7fff001fed58 = v3035;

    // 0x141c2ee17: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t245;
    *(uint8_t*)0x7fff001fed36 = t246;
    *(uint8_t*)0x7fff001fed35 = t247;
    *(uint8_t*)0x7fff001fed34 = t248;
    *(uint8_t*)0x7fff001fed33 = t249;
    *(uint8_t*)0x7fff001fed32 = t250;
    *(uint8_t*)0x7fff001fed31 = t251;
    *(uint64_t*)0x7fff001fed30 = v3048;

    // 0x141c2ee26: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t252;
    *(uint8_t*)0x7fff001fedb6 = t253;
    *(uint8_t*)0x7fff001fedb5 = t254;
    *(uint8_t*)0x7fff001fedb4 = t255;
    *(uint8_t*)0x7fff001fedb3 = t256;
    *(uint8_t*)0x7fff001fedb2 = t257;
    *(uint8_t*)0x7fff001fedb1 = t258;
    *(uint64_t*)0x7fff001fedb0 = v3061;

    // 0x141c2ee32: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t259;
    *(uint8_t*)0x7fff001fed2e = t260;
    *(uint8_t*)0x7fff001fed2d = t261;
    *(uint8_t*)0x7fff001fed2c = t262;
    *(uint8_t*)0x7fff001fed2b = t263;
    *(uint8_t*)0x7fff001fed2a = t264;
    *(uint8_t*)0x7fff001fed29 = t265;
    *(uint64_t*)0x7fff001fed28 = v3074;

    // 0x141c2ee54: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x8b;
    *(uint8_t*)0x7fff001fede6 = 0xae;
    *(uint8_t*)0x7fff001fede5 = 0xd4;
    *(uint8_t*)0x7fff001fede4 = 0x65;
    *(uint8_t*)0x7fff001fede3 = 0xd0;
    *(uint8_t*)0x7fff001fede2 = 0xd5;
    *(uint8_t*)0x7fff001fede1 = 0x97;
    *(uint64_t*)0x7fff001fede0 = v2846;

    // 0x141c2ee90: cmp rax, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c2eeb3: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x141c2ef2b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3229;

    // 0x141c2f003: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3625;

    // 0x141c2f032: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3561;

    // 0x141c2f047: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xdf1027c3fc55573b;

    // 0x141c2f04a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141c2f05a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xdf1027c3fc55573c;

    // 0x141c2f095: shr eax, 0x1f
    *(bytes<0>*)<sym> = t266;

    // 0x141c2f098: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t267;
    *(uint8_t*)0x7fff001fee1e = t268;
    *(uint8_t*)0x7fff001fee1d = t269;
    *(uint8_t*)0x7fff001fee1c = t270;
    *(uint8_t*)0x7fff001fee1b = t271;
    *(uint8_t*)0x7fff001fee1a = t272;
    *(uint8_t*)0x7fff001fee19 = t273;
    *(uint64_t*)0x7fff001fee18 = v3789;

    // 0x141c2f0f1: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3737;

    // 0x141c2f145: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4024;

    // 0x141c2f1b5: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4145;

    // 0x141c2f250: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4317;

    // 0x141c2f26d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4237;

    // 0x141c2f2a0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd7eb559582aeaa54;

    // 0x141c2f2b0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4431;

    // 0x141c2f3bc: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4728;

    // 0x141c2f3c9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4745;

    // 0x141c2f3dd: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4763;

    // 0x141c2f42f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5a85e07a2760e5d4;

    // 0x141c2f464: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4935;

    // 0x141c2f587: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x93;
    *(uint8_t*)0x7fff001fed9e = 0x14;
    *(uint8_t*)0x7fff001fed9d = 0x16;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x48;
    *(uint8_t*)0x7fff001fed9a = 0x32;
    *(uint8_t*)0x7fff001fed99 = 0x40;
    *(uint64_t*)0x7fff001fed98 = v5277;

    // 0x141c2f5ab: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5312;

    // 0x141c2f5f4: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xe7;
    *(uint64_t*)0x7fff001ff008 = v5389;

    // 0x141c2f64b: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5462;

    // 0x141c2f693: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5563;

    // 0x141c2f69d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xb;
    *(uint8_t*)0x7fff001fedf6 = 0x70;
    *(uint8_t*)0x7fff001fedf5 = 0xc4;
    *(uint8_t*)0x7fff001fedf4 = 0xc;
    *(uint8_t*)0x7fff001fedf3 = 0x6b;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xe8;
    *(uint64_t*)0x7fff001fedf0 = v5622;

    // 0x141c2f6f2: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5748;

    // 0x141c2f707: mov qword ptr [rdi], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb;
    *(uint8_t*)0x7fff001fee46 = 0x70;
    *(uint8_t*)0x7fff001fee45 = 0xc4;
    *(uint8_t*)0x7fff001fee44 = 0xc;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xe8;
    *(uint64_t*)0x7fff001fee40 = v5630;

    // 0x141c2f70a: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v5778;

    // 0x141c2f732: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
    *(uint64_t*)0x7fff001fee70 = v5843;

    // 0x141c2f74e: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t281;
    *(uint8_t*)0x7fff001fee96 = t282;
    *(uint8_t*)0x7fff001fee95 = t283;
    *(uint8_t*)0x7fff001fee94 = t284;
    *(uint8_t*)0x7fff001fee93 = t285;
    *(uint8_t*)0x7fff001fee92 = t286;
    *(uint8_t*)0x7fff001fee91 = t287;
    *(uint64_t*)0x7fff001fee90 = v5878;

    // 0x141c2f787: or r15d, ebx
    *(bytes<0>*)<sym> = t288;

    // 0x141c2f78a: cmp r11, r8
    *(bytes<0>*)<sym> = t289;

    // 0x141c2f78d: adc esi, ebx
    *(bytes<0>*)<sym> = t290;

    // 0x141c2f792: cmp r11, r10
    *(bytes<0>*)<sym> = v5933;

    // 0x141c2f798: sbb ecx, r15d
    *(bytes<0>*)<sym> = t291;

    // 0x141c2f7a2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t292;
    *(uint8_t*)0x7fff001fedde = t293;
    *(uint8_t*)0x7fff001feddd = t294;
    *(uint8_t*)0x7fff001feddc = t295;
    *(uint8_t*)0x7fff001feddb = t296;
    *(uint8_t*)0x7fff001fedda = t297;
    *(uint8_t*)0x7fff001fedd9 = t298;
    *(uint64_t*)0x7fff001fedd8 = v6014;

    // 0x141c2f7b7: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v6046;

    // 0x141c2f7e5: cmp r11, r10
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x141c2f83d: mov qword ptr [rdi + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6200;

    // 0x141c2f85c: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v6235;

    // 0x141c2f86d: test r11d, r11d
    *(bytes<0>*)<sym> = t313;

    // 0x141c2f918: mov qword ptr [rdi + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t314;
    *(uint8_t*)0x7fff001fef96 = t315;
    *(uint8_t*)0x7fff001fef95 = t316;
    *(uint8_t*)0x7fff001fef94 = t317;
    *(uint8_t*)0x7fff001fef93 = t318;
    *(uint8_t*)0x7fff001fef92 = t319;
    *(uint8_t*)0x7fff001fef91 = t320;
    *(uint64_t*)0x7fff001fef90 = v6455;

    // 0x141c2f931: mov qword ptr [rdi + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t321;
    *(uint8_t*)0x7fff001fef9e = t322;
    *(uint8_t*)0x7fff001fef9d = t323;
    *(uint8_t*)0x7fff001fef9c = t324;
    *(uint8_t*)0x7fff001fef9b = t325;
    *(uint8_t*)0x7fff001fef9a = t326;
    *(uint8_t*)0x7fff001fef99 = t327;
    *(uint64_t*)0x7fff001fef98 = v6490;

    // 0x141c2f986: and r12d, 0x33eaa7
    *(bytes<0>*)<sym> = t328;

    // 0x141c2f98d: cmp r10, r9
    *(bytes<0>*)<sym> = t329;

    // 0x141c2f990: adc edx, 0
    *(bytes<0>*)<sym> = t330;

    // 0x141c2f996: cmp r10, r8
    *(bytes<0>*)<sym> = t331;

    // 0x141c2f999: sbb edx, r12d
    *(bytes<0>*)<sym> = t332;

    // 0x141c2f99c: add edx, 0x39f553
    *(bytes<0>*)<sym> = t333;

    // 0x141c2f9ce: mov qword ptr [rdi + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v6707;

    // 0x141c2f9f7: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0xe3;
    *(uint8_t*)0x7fff001fefdd = 0x22;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0xed;
    *(uint8_t*)0x7fff001fefda = 0xda;
    *(uint8_t*)0x7fff001fefd9 = 0xf1;
    *(uint64_t*)0x7fff001fefd8 = v6742;

    // 0x14042c893: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14042c898;

    // 0x14042c8a0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14042c8a4;

    // 0x1401de738: push rsi
    *(uint8_t*)0x7fff001feff7 = t341;
    *(uint8_t*)0x7fff001feff6 = t342;
    *(uint8_t*)0x7fff001feff5 = t343;
    *(uint8_t*)0x7fff001feff4 = t344;
    *(uint8_t*)0x7fff001feff3 = t345;
    *(uint8_t*)0x7fff001feff2 = t346;
    *(uint8_t*)0x7fff001feff1 = t347;
    *(uint64_t*)0x7fff001feff0 = v7029;

    // 0x1401de739: push rbx
    *(uint8_t*)0x7fff001fefef = t348;
    *(uint8_t*)0x7fff001fefee = t349;
    *(uint8_t*)0x7fff001fefed = t350;
    *(uint8_t*)0x7fff001fefec = t351;
    *(uint8_t*)0x7fff001fefeb = t352;
    *(uint8_t*)0x7fff001fefea = t353;
    *(uint8_t*)0x7fff001fefe9 = t354;
    *(uint64_t*)0x7fff001fefe8 = v7059;

    // 0x1401de7af: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1d;
    *(uint8_t*)0x7fff001fefb9 = 0xe7;
    *(uint64_t*)0x7fff001fefb8 = 0x1401de7b1;

    // 0x52085ed025521723: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t355;
    *(uint8_t*)0x6cba517e2bc6e586 = t355;

    // 0x52085ed025521725: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t356;
    *(uint8_t*)0x6cba517e2bc6e586 = t356;

    // 0x52085ed025521727: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t357;
    *(uint8_t*)0x6cba517e2bc6e586 = t357;

    // 0x52085ed025521729: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t358;
    *(uint8_t*)0x6cba517e2bc6e586 = t358;

    // 0x52085ed02552172b: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t359;
    *(uint8_t*)0x6cba517e2bc6e586 = t359;

    // 0x52085ed02552172d: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t360;
    *(uint8_t*)0x6cba517e2bc6e586 = t360;

    // 0x52085ed02552172f: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t361;
    *(uint8_t*)0x6cba517e2bc6e586 = t361;

    // 0x52085ed025521731: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t362;
    *(uint8_t*)0x6cba517e2bc6e586 = t362;

    // 0x52085ed025521733: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t363;
    *(uint8_t*)0x6cba517e2bc6e586 = t363;

    // 0x52085ed025521735: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t364;
    *(uint8_t*)0x6cba517e2bc6e586 = t364;

    // 0x52085ed025521737: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t365;
    *(uint8_t*)0x6cba517e2bc6e586 = t365;

    // 0x52085ed025521739: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t366;
    *(uint8_t*)0x6cba517e2bc6e586 = t366;

    // 0x52085ed02552173b: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t367;
    *(uint8_t*)0x6cba517e2bc6e586 = t367;

    // 0x52085ed02552173d: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t368;
    *(uint8_t*)0x6cba517e2bc6e586 = t368;

    // 0x52085ed02552173f: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t369;
    *(uint8_t*)0x6cba517e2bc6e586 = t369;

    // 0x52085ed025521741: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t370;
    *(uint8_t*)0x6cba517e2bc6e586 = t370;

    // 0x52085ed025521743: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t371;
    *(uint8_t*)0x6cba517e2bc6e586 = t371;

    // 0x52085ed025521745: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t372;
    *(uint8_t*)0x6cba517e2bc6e586 = t372;

    // 0x52085ed025521747: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t373;
    *(uint8_t*)0x6cba517e2bc6e586 = t373;

    // 0x52085ed025521749: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t374;
    *(uint8_t*)0x6cba517e2bc6e586 = t374;

    // 0x52085ed02552174b: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t375;
    *(uint8_t*)0x6cba517e2bc6e586 = t375;

    // 0x52085ed02552174d: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t376;
    *(uint8_t*)0x6cba517e2bc6e586 = t376;

    // 0x52085ed02552174f: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t377;
    *(uint8_t*)0x6cba517e2bc6e586 = t377;

    // 0x52085ed025521751: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t378;
    *(uint8_t*)0x6cba517e2bc6e586 = t378;

    // 0x52085ed025521753: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t379;
    *(uint8_t*)0x6cba517e2bc6e586 = t379;

    // 0x52085ed025521755: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t380;
    *(uint8_t*)0x6cba517e2bc6e586 = t380;

    // 0x52085ed025521757: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t381;
    *(uint8_t*)0x6cba517e2bc6e586 = t381;

    // 0x52085ed025521759: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t382;
    *(uint8_t*)0x6cba517e2bc6e586 = t382;

    // 0x52085ed02552175b: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t383;
    *(uint8_t*)0x6cba517e2bc6e586 = t383;

    // 0x52085ed02552175d: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t384;
    *(uint8_t*)0x6cba517e2bc6e586 = t384;

    // 0x52085ed02552175f: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t385;
    *(uint8_t*)0x6cba517e2bc6e586 = t385;

    // 0x52085ed025521761: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t386;
    *(uint8_t*)0x6cba517e2bc6e586 = t386;

    // 0x52085ed025521763: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t387;
    *(uint8_t*)0x6cba517e2bc6e586 = t387;

    // 0x52085ed025521765: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t388;
    *(uint8_t*)0x6cba517e2bc6e586 = t388;

    // 0x52085ed025521767: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t389;
    *(uint8_t*)0x6cba517e2bc6e586 = t389;

    // 0x52085ed025521769: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t390;
    *(uint8_t*)0x6cba517e2bc6e586 = t390;

    // 0x52085ed02552176b: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t391;
    *(uint8_t*)0x6cba517e2bc6e586 = t391;

    // 0x52085ed02552176d: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t392;
    *(uint8_t*)0x6cba517e2bc6e586 = t392;

    // 0x52085ed02552176f: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t393;
    *(uint8_t*)0x6cba517e2bc6e586 = t393;

    // 0x52085ed025521771: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t394;
    *(uint8_t*)0x6cba517e2bc6e586 = t394;

    // 0x52085ed025521773: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t395;
    *(uint8_t*)0x6cba517e2bc6e586 = t395;

    // 0x52085ed025521775: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t396;
    *(uint8_t*)0x6cba517e2bc6e586 = t396;

    // 0x52085ed025521777: add byte ptr [rax], al
    *(uint8_t*)0x6cba517e2bc6e586 = t397;
    *(uint8_t*)0x6cba517e2bc6e586 = t397;
```
