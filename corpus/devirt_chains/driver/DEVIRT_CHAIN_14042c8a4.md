# Devirtualized pseudocode — chain driver_14042c8a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042c8a4` |
| seed | `0xb70c40c6b1fe825` |
| insns_emulated | `3550` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a68` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 846 |
| raw mem_writes | 6294 |
| stmts after lifting | 2018 |
| constant-only writes before fold | 1171 |
| constant-only writes after fold  | 1171 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 562 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3788)
    t2 = (v3770 * v3789)
    t3 = (v3807 + v3741)
    t4 = (v3811 + v3872)
    t5 = (v3896 + v3888)
    t6 = (v5001 ^ v4997)
    t7 = (v5003 * v4997)
    t8 = (v5014 >> 0x3c)
    t9 = (v5023 >> 0x20)
   t10 = (v5025 >> (zext<64>(extract<7:0>(v5016)) & 0x3f))
   t11 = (v5041 ^ v5039)
   t12 = (v5045 * v5039)
   t13 = (v5056 >> 0x3c)
   t14 = (v5065 >> 0x20)
   t15 = (v5067 >> (zext<64>(extract<7:0>(v5058)) & 0x3f))
   t16 = (v5032 ^ v5010)
   t17 = (v5081 * v4997)
   t18 = (v5074 ^ v5052)
   t19 = (v5092 * v5039)
   t20 = (v5088 ^ v5099)
   t21 = (v5110 ^ v5103)
   t22 = (v5121 ^ v5119)
   t23 = (v5123 * v5119)
   t24 = (v5134 >> 0x3c)
   t25 = (v5143 >> 0x20)
   t26 = (v5145 >> (zext<64>(extract<7:0>(v5136)) & 0x3f))
   t27 = (v5152 ^ v5130)
   t28 = (v5159 * v5119)
   t29 = (v5166 ^ v5099)
   t30 = (v5177 ^ v5170)
   t31 = (v5188 ^ v5186)
   t32 = (v5192 * v5186)
   t33 = (v5203 >> 0x3c)
   t34 = (v5212 >> 0x20)
   t35 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t36 = (v5179 | v5112)
   t37 = (v5221 ^ v5199)
   t38 = (v5235 * v5186)
   t39 = (v5242 ^ v5099)
   t40 = (v5253 ^ v5246)
   t41 = (v5255 | v5228)
   t42 = concat(0x0, ((v5341 == 1) ? 0x1 : 0x0))
   t43 = (v5347 ^ v5345)
   t44 = (v5349 * v5345)
   t45 = (v5360 >> 0x3c)
   t46 = (v5369 >> 0x20)
   t47 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
   t48 = (v5378 ^ v5356)
   t49 = (v5402 * v5345)
   t50 = (v5409 ^ v5099)
   t51 = (v5452 + v5444)
   t52 = concat(extract<63:8>(v5469), 0x0)
   t53 = (v5804 - v5806)
   t54 = (v5922 & v5924)
   t55 = (v5912 & v5924)
   t56 = (v5901 >> 0x24)
   t57 = zext<?>(v5956)
   t58 = zext<?>(v5972)
   t59 = zext<?>(v5998)
   t60 = (v5999 << 0x24)
   t61 = (v6032 - v6014)
   t62 = concat(0x0, ((v6267 == 0) ? 0x1 : 0x0))
   t63 = (v6272 & 0xffffffffffffff00)
   t64 = (v6270 | v6274)
   t65 = (v6290 * v6281)
   t66 = (v6322 * v6316)
   t67 = (v6324 + v6292)
   t68 = (v6281 * v6320)
   t69 = (v6316 * v6288)
   t70 = (v6340 + v6336)
   t71 = (v6261 + v6344)
   t72 = (v6392 + v6344)
   t73 = (v6423 + v6415)
   t74 = (v6474 - v6476)
   t75 = (v6509 & v6511)
   t76 = (v6513 + v6513)
   t77 = (v6511 + v6528)
   t78 = (v6530 - v6520)
   t79 = (v6532 & v6556)
   t80 = (v6565 >> 0x2a)
   t81 = (v6511 >> 0x29)
   t82 = zext<?>(v6581)
   t83 = zext<?>(v6597)
   t84 = (v6534 & v6556)
   t85 = zext<?>(v6621)
   t86 = zext<?>(v6630)
   t87 = (v6631 << 0x2a)
   t88 = (v6639 | v6606)
   t89 = (v7149 * v7147)
   t90 = (v7155 >> 0x20)
   t91 = (v7164 >> 0x3c)
   t92 = (v7157 >> (zext<64>(extract<7:0>(v7166)) & 0x3f))
   t93 = (v7173 ^ v7151)
   t94 = (v7182 * v7147)
   t95 = (v7189 ^ v7143)
   t96 = (v7214 * v7193)
   t97 = -(v7216)
   t98 = (v7232 * v7193)
   t99 = (v7238 ^ v7143)
  t100 = (v7240 ^ v7234)
  t101 = (v7254 * v7193)
  t102 = (v7260 - v7256)
  t103 = extract<63:56>(v2048)
  t104 = extract<55:48>(v2048)
  t105 = extract<47:40>(v2048)
  t106 = extract<39:32>(v2048)
  t107 = extract<31:24>(v2048)
  t108 = extract<23:16>(v2048)
  t109 = extract<15:8>(v2048)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2057)
  t160 = extract<55:48>(v2057)
  t161 = extract<47:40>(v2057)
  t162 = extract<39:32>(v2057)
  t163 = extract<31:24>(v2057)
  t164 = extract<23:16>(v2057)
  t165 = extract<15:8>(v2057)
  t166 = extract<63:56>(v2403)
  t167 = extract<55:48>(v2403)
  t168 = extract<47:40>(v2403)
  t169 = extract<39:32>(v2403)
  t170 = extract<31:24>(v2403)
  t171 = extract<23:16>(v2403)
  t172 = extract<15:8>(v2403)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = extract<63:56>(v2805)
  t188 = extract<55:48>(v2805)
  t189 = extract<47:40>(v2805)
  t190 = extract<39:32>(v2805)
  t191 = extract<31:24>(v2805)
  t192 = extract<23:16>(v2805)
  t193 = extract<15:8>(v2805)
  t194 = extract<63:56>(v2818)
  t195 = extract<55:48>(v2818)
  t196 = extract<47:40>(v2818)
  t197 = extract<39:32>(v2818)
  t198 = extract<31:24>(v2818)
  t199 = extract<23:16>(v2818)
  t200 = extract<15:8>(v2818)
  t201 = extract<63:56>(v2937)
  t202 = extract<55:48>(v2937)
  t203 = extract<47:40>(v2937)
  t204 = extract<39:32>(v2937)
  t205 = extract<31:24>(v2937)
  t206 = extract<23:16>(v2937)
  t207 = extract<15:8>(v2937)
  t208 = extract<63:56>(v2970)
  t209 = extract<55:48>(v2970)
  t210 = extract<47:40>(v2970)
  t211 = extract<39:32>(v2970)
  t212 = extract<31:24>(v2970)
  t213 = extract<23:16>(v2970)
  t214 = extract<15:8>(v2970)
  t215 = extract<63:56>(v2996)
  t216 = extract<55:48>(v2996)
  t217 = extract<47:40>(v2996)
  t218 = extract<39:32>(v2996)
  t219 = extract<31:24>(v2996)
  t220 = extract<23:16>(v2996)
  t221 = extract<15:8>(v2996)
  t222 = extract<63:56>(v3022)
  t223 = extract<55:48>(v3022)
  t224 = extract<47:40>(v3022)
  t225 = extract<39:32>(v3022)
  t226 = extract<31:24>(v3022)
  t227 = extract<23:16>(v3022)
  t228 = extract<15:8>(v3022)
  t229 = extract<63:56>(v3035)
  t230 = extract<55:48>(v3035)
  t231 = extract<47:40>(v3035)
  t232 = extract<39:32>(v3035)
  t233 = extract<31:24>(v3035)
  t234 = extract<23:16>(v3035)
  t235 = extract<15:8>(v3035)
  t236 = extract<63:56>(v3048)
  t237 = extract<55:48>(v3048)
  t238 = extract<47:40>(v3048)
  t239 = extract<39:32>(v3048)
  t240 = extract<31:24>(v3048)
  t241 = extract<23:16>(v3048)
  t242 = extract<15:8>(v3048)
  t243 = extract<63:56>(v3061)
  t244 = extract<55:48>(v3061)
  t245 = extract<47:40>(v3061)
  t246 = extract<39:32>(v3061)
  t247 = extract<31:24>(v3061)
  t248 = extract<23:16>(v3061)
  t249 = extract<15:8>(v3061)
  t250 = extract<63:56>(v3074)
  t251 = extract<55:48>(v3074)
  t252 = extract<47:40>(v3074)
  t253 = extract<39:32>(v3074)
  t254 = extract<31:24>(v3074)
  t255 = extract<23:16>(v3074)
  t256 = extract<15:8>(v3074)
  t257 = (extract<31:0>(v3786) >> 0x1f)
  t258 = extract<63:56>(v3789)
  t259 = extract<55:48>(v3789)
  t260 = extract<47:40>(v3789)
  t261 = extract<39:32>(v3789)
  t262 = extract<31:24>(v3788)
  t263 = extract<23:16>(v3788)
  t264 = extract<15:8>(v3788)
  t265 = extract<63:56>(v5843)
  t266 = extract<55:48>(v5843)
  t267 = extract<47:40>(v5843)
  t268 = extract<39:32>(v5843)
  t269 = extract<31:24>(v5843)
  t270 = extract<23:16>(v5843)
  t271 = extract<15:8>(v5843)
  t272 = extract<31:0>(v5947)
  t273 = (v5933 - v5926)
  t274 = (extract<31:0>(v5947) + zext<?>(v5966))
  t275 = (v5972 - (v5956 + zext<?>(v5990)))
  t276 = extract<63:56>(v6014)
  t277 = extract<55:48>(v6014)
  t278 = extract<47:40>(v6014)
  t279 = extract<39:32>(v6014)
  t280 = extract<31:24>(v6014)
  t281 = extract<23:16>(v6014)
  t282 = extract<15:8>(v6014)
  t283 = extract<63:56>(v6046)
  t284 = extract<55:48>(v6046)
  t285 = extract<47:40>(v6046)
  t286 = extract<39:32>(v6046)
  t287 = extract<31:24>(v6046)
  t288 = extract<23:16>(v6046)
  t289 = extract<15:8>(v6046)
  t290 = extract<63:56>(v6235)
  t291 = extract<55:48>(v6235)
  t292 = extract<47:40>(v6235)
  t293 = extract<39:32>(v6235)
  t294 = extract<31:24>(v6235)
  t295 = extract<23:16>(v6235)
  t296 = extract<15:8>(v6235)
  t297 = extract<31:0>(v6261)
  t298 = extract<63:56>(v6455)
  t299 = extract<55:48>(v6455)
  t300 = extract<47:40>(v6455)
  t301 = extract<39:32>(v6455)
  t302 = extract<31:24>(v6455)
  t303 = extract<23:16>(v6455)
  t304 = extract<15:8>(v6455)
  t305 = extract<63:56>(v6490)
  t306 = extract<55:48>(v6490)
  t307 = extract<47:40>(v6490)
  t308 = extract<39:32>(v6490)
  t309 = extract<31:24>(v6490)
  t310 = extract<23:16>(v6490)
  t311 = extract<15:8>(v6490)
  t312 = (extract<31:0>(v6574) & 0x33eaa7)
  t313 = (v6558 - v6528)
  t314 = (extract<31:0>(v6567) + zext<?>(v6591))
  t315 = (v6558 - v6606)
  t316 = (v6597 - (v6581 + zext<?>(v6615)))
  t317 = (v6621 + 0x39f553)
  t318 = extract<63:56>(v7029)
  t319 = extract<55:48>(v7029)
  t320 = extract<47:40>(v7029)
  t321 = extract<39:32>(v7029)
  t322 = extract<31:24>(v7029)
  t323 = extract<23:16>(v7029)
  t324 = extract<15:8>(v7029)
  t325 = extract<63:56>(v7061)
  t326 = extract<55:48>(v7061)
  t327 = extract<47:40>(v7061)
  t328 = extract<39:32>(v7061)
  t329 = extract<31:24>(v7061)
  t330 = extract<23:16>(v7061)
  t331 = extract<15:8>(v7061)
  t332 = extract<63:56>(v7059)
  t333 = extract<55:48>(v7059)
  t334 = extract<47:40>(v7059)
  t335 = extract<39:32>(v7059)
  t336 = extract<31:24>(v7059)
  t337 = extract<23:16>(v7059)
  t338 = extract<15:8>(v7059)
  t339 = extract<7:0>(v7207)
  t340 = (0x2 * extract<7:0>(v7207))
  t341 = (0x3 * extract<7:0>(v7207))
  t342 = (0x4 * extract<7:0>(v7207))
  t343 = (0x5 * extract<7:0>(v7207))
  t344 = (0x6 * extract<7:0>(v7207))
  t345 = (0x7 * extract<7:0>(v7207))
  t346 = (0x8 * extract<7:0>(v7207))
  t347 = (0x9 * extract<7:0>(v7207))
  t348 = (0xa * extract<7:0>(v7207))
  t349 = (0xb * extract<7:0>(v7207))
  t350 = (0xc * extract<7:0>(v7207))
  t351 = (0xd * extract<7:0>(v7207))
  t352 = (0xe * extract<7:0>(v7207))
  t353 = (0xf * extract<7:0>(v7207))
  t354 = (0x10 * extract<7:0>(v7207))
  t355 = (0x11 * extract<7:0>(v7207))
  t356 = (0x12 * extract<7:0>(v7207))
  t357 = (0x13 * extract<7:0>(v7207))
  t358 = (0x14 * extract<7:0>(v7207))
  t359 = (0x15 * extract<7:0>(v7207))
  t360 = (0x16 * extract<7:0>(v7207))
  t361 = (0x17 * extract<7:0>(v7207))
  t362 = (0x18 * extract<7:0>(v7207))
  t363 = (0x19 * extract<7:0>(v7207))
  t364 = (0x1a * extract<7:0>(v7207))
  t365 = (0x1b * extract<7:0>(v7207))
  t366 = (0x1c * extract<7:0>(v7207))
  t367 = (0x1d * extract<7:0>(v7207))
  t368 = (0x1e * extract<7:0>(v7207))
  t369 = (0x1f * extract<7:0>(v7207))
  t370 = (0x20 * extract<7:0>(v7207))
  t371 = (0x21 * extract<7:0>(v7207))
  t372 = (0x22 * extract<7:0>(v7207))
  t373 = (0x23 * extract<7:0>(v7207))
  t374 = (0x24 * extract<7:0>(v7207))
  t375 = (0x25 * extract<7:0>(v7207))
  t376 = (0x26 * extract<7:0>(v7207))
  t377 = (0x27 * extract<7:0>(v7207))
  t378 = (0x28 * extract<7:0>(v7207))
  t379 = (0x29 * extract<7:0>(v7207))
  t380 = (0x2a * extract<7:0>(v7207))
  t381 = (0x2b * extract<7:0>(v7207))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142775414: mov rax, qword ptr [r12]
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

    // 0x141c2edbb: add rax, rsi
    rax = v2954;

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

    // 0x141c2eff2: add r9, r10
    r9 = v3601;

    // 0x141c2f011: mov r14, qword ptr [rbp - 0x50]
    r14 = v2846;

    // 0x141c2f02f: mov r10, rdx
    r10 = v3561;

    // 0x141c2f036: sub rcx, rdi
    rcx = v3667;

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
    r8 = v3880;

    // 0x141c2f0e8: add rdx, r8
    rdx = t5;

    // 0x141c2f0ee: add rdi, rcx
    rdi = v3906;

    // 0x141c2f0fc: add rdi, rdx
    rdi = v3914;

    // 0x141c2f132: sub r9, rax
    r9 = v3976;

    // 0x141c2f135: sub r9, r13
    r9 = v3988;

    // 0x141c2f138: add rbx, r13
    rbx = v3854;

    // 0x141c2f13b: add rbx, rax
    rbx = v4004;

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

    // 0x141c2f1b2: add r9, rax
    r9 = v4099;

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

    // 0x141c2f475: sub r9, r14
    r9 = v4971;

    // 0x141c2f48f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2970;

    // 0x141c2f493: mov r9, rsi
    r9 = v4999;

    // 0x141c2f496: xor r9, rdi
    r9 = t6;

    // 0x141c2f499: imul r9, rdi
    r9 = t7;

    // 0x141c2f49d: mov rcx, r9
    rcx = v5010;

    // 0x141c2f4a0: shr rcx, 0x3c
    rcx = t8;

    // 0x141c2f4a4: mov rdx, r9
    rdx = v5010;

    // 0x141c2f4a7: shr rdx, 0x20
    rdx = t9;

    // 0x141c2f4ab: shr rdx, cl
    rdx = t10;

    // 0x141c2f4b8: mov rax, rsi
    rax = v4999;

    // 0x141c2f4bb: mov r10, rsi
    r10 = v4999;

    // 0x141c2f4be: xor rax, r15
    rax = t11;

    // 0x141c2f4c1: imul rax, r15
    rax = t12;

    // 0x141c2f4c5: mov rcx, rax
    rcx = v5052;

    // 0x141c2f4c8: shr rcx, 0x3c
    rcx = t13;

    // 0x141c2f4cc: mov rsi, rax
    rsi = v5052;

    // 0x141c2f4cf: shr rsi, 0x20
    rsi = t14;

    // 0x141c2f4d3: shr rsi, cl
    rsi = t15;

    // 0x141c2f4d6: xor rdx, r9
    rdx = t16;

    // 0x141c2f4d9: imul rdx, rdi
    rdx = t17;

    // 0x141c2f4dd: xor rsi, rax
    rsi = t18;

    // 0x141c2f4e0: imul rsi, r15
    rsi = t19;

    // 0x141c2f4e4: xor rdx, rsi
    rdx = t20;

    // 0x141c2f4f1: xor rax, rdx
    rax = t21;

    // 0x141c2f4fe: mov rdi, r10
    rdi = v5043;

    // 0x141c2f501: xor rdi, rdx
    rdi = t22;

    // 0x141c2f504: imul rdi, rdx
    rdi = t23;

    // 0x141c2f508: mov rcx, rdi
    rcx = v5130;

    // 0x141c2f50b: shr rcx, 0x3c
    rcx = t24;

    // 0x141c2f50f: mov r9, rdi
    r9 = v5130;

    // 0x141c2f512: shr r9, 0x20
    r9 = t25;

    // 0x141c2f516: shr r9, cl
    r9 = t26;

    // 0x141c2f519: xor r9, rdi
    r9 = t27;

    // 0x141c2f51c: imul r9, rdx
    r9 = t28;

    // 0x141c2f520: xor r9, rsi
    r9 = t29;

    // 0x141c2f52d: xor rdx, r9
    rdx = t30;

    // 0x141c2f53a: mov r9, r10
    r9 = v5043;

    // 0x141c2f53d: mov r13, r10
    r13 = v5043;

    // 0x141c2f540: xor r9, rdi
    r9 = t31;

    // 0x141c2f543: imul r9, rdi
    r9 = t32;

    // 0x141c2f547: mov rcx, r9
    rcx = v5199;

    // 0x141c2f54a: shr rcx, 0x3c
    rcx = t33;

    // 0x141c2f54e: mov r15, r9
    r15 = v5199;

    // 0x141c2f551: shr r15, 0x20
    r15 = t34;

    // 0x141c2f555: shr r15, cl
    r15 = t35;

    // 0x141c2f558: or rdx, rax
    rdx = t36;

    // 0x141c2f55b: xor r15, r9
    r15 = t37;

    // 0x141c2f55e: imul r15, rdi
    r15 = t38;

    // 0x141c2f562: xor r15, rsi
    r15 = t39;

    // 0x141c2f56f: xor rax, r15
    rax = t40;

    // 0x141c2f579: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3737;

    // 0x141c2f58e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4763;

    // 0x141c2f595: mov r9, r8
    r9 = v5290;

    // 0x141c2f598: sub r9, rdi
    r9 = v5292;

    // 0x141c2f5a5: add rdi, r9
    rdi = v5302;

    // 0x141c2f5b6: or rax, rdx
    rax = t41;

    // 0x141c2f5b9: sete r15b
    r15 = t42;

    // 0x141c2f5c7: mov rax, r13
    rax = v5190;

    // 0x141c2f5ca: xor rax, r10
    rax = t43;

    // 0x141c2f5cd: imul rax, r10
    rax = t44;

    // 0x141c2f5d1: mov rcx, rax
    rcx = v5356;

    // 0x141c2f5d4: shr rcx, 0x3c
    rcx = t45;

    // 0x141c2f5d8: mov rdx, rax
    rdx = v5356;

    // 0x141c2f5db: shr rdx, 0x20
    rdx = t46;

    // 0x141c2f5df: shr rdx, cl
    rdx = t47;

    // 0x141c2f5ec: mov r13, qword ptr [rbp - 0x20]
    r13 = v4024;

    // 0x141c2f5f0: mov r12, qword ptr [rbp - 0x40]
    r12 = v4145;

    // 0x141c2f5f8: xor rdx, rax
    rdx = t48;

    // 0x141c2f5fb: imul rdx, r10
    rdx = t49;

    // 0x141c2f5ff: xor rdx, rsi
    rdx = t50;

    // 0x141c2f602: add rdx, r8
    rdx = v5413;

    // 0x141c2f605: sub rdx, r14
    rdx = v5420;

    // 0x141c2f608: sub rdx, rbx
    rdx = v5428;

    // 0x141c2f60b: sub rdx, rdi
    rdx = v5436;

    // 0x141c2f618: add rax, rdx
    rax = t51;

    // 0x141c2f61e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3789;

    // 0x141c2f622: and cl, r11b
    rcx = t52;

    // 0x141c2f625: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4317;

    // 0x141c2f62c: add rdx, qword ptr [rbp - 0x90]
    rdx = v2792;

    // 0x141c2f633: add rdx, qword ptr [rbp - 0xb0]
    rdx = v5480;

    // 0x141c2f63a: add rdx, qword ptr [rbp - 0x98]
    rdx = v5488;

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

    // 0x141c2f672: add r9, rax
    r9 = v5565;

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

    // 0x141c2f6db: add rdx, r8
    rdx = v5710;

    // 0x141c2f6de: sub rdi, r8
    rdi = v5700;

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
    r8 = t53;

    // 0x141c2f71f: mov rdx, r15
    rdx = v5748;

    // 0x141c2f722: or rdx, rsi
    rdx = v5708;

    // 0x141c2f725: or rdx, rax
    rdx = v5653;

    // 0x141c2f728: or rdx, rbx
    rdx = v5657;

    // 0x141c2f72f: add r8, r10
    r8 = v5806;

    // 0x141c2f736: mov rax, qword ptr [rbp - 0xe8]
    rax = v2937;

    // 0x141c2f73d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3229;

    // 0x141c2f744: sub rax, r8
    rax = v5862;

    // 0x141c2f74b: add rax, r8
    rax = v5864;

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
    r8 = t54;

    // 0x141c2f779: and r11, rax
    r11 = t55;

    // 0x141c2f780: shr rbx, 0x24
    rbx = t56;

    // 0x141c2f787: or r15d, ebx
    r15 = t57;

    // 0x141c2f78d: adc esi, ebx
    rsi = t58;

    // 0x141c2f795: mov rcx, rsi
    rcx = v5973;

    // 0x141c2f798: sbb ecx, r15d
    rcx = t59;

    // 0x141c2f79b: shl rcx, 0x24
    rcx = t60;

    // 0x141c2f79f: or rcx, r10
    rcx = v6007;

    // 0x141c2f7a6: mov rax, qword ptr [rbp - 0xf8]
    rax = v2996;

    // 0x141c2f7ad: sub rax, rcx
    rax = t61;

    // 0x141c2f7b4: add rax, rcx
    rax = v6014;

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
    r10 = t62;

    // 0x141c2f874: mov r8, r11
    r8 = v6261;

    // 0x141c2f877: and r8, 0xffffffffffffff00
    r8 = t63;

    // 0x141c2f87e: or r10, r8
    r10 = t64;

    // 0x141c2f88f: imul r12, r10
    r12 = t65;

    // 0x141c2f893: mov r8, qword ptr [rbp - 0x38]
    r8 = v3561;

    // 0x141c2f8a0: or rbx, qword ptr [rbp - 0x10]
    rbx = v6307;

    // 0x141c2f8a4: imul rbx, r10
    rbx = v6281;

    // 0x141c2f8b6: imul r8, rbx
    r8 = t66;

    // 0x141c2f8ba: add r8, r12
    r8 = t67;

    // 0x141c2f8bd: imul r10, r13
    r10 = t68;

    // 0x141c2f8c1: imul rbx, rax
    rbx = t69;

    // 0x141c2f8c5: add rbx, r10
    rbx = t70;

    // 0x141c2f8cb: add r10, rbx
    r10 = v6344;

    // 0x141c2f8ce: mov rax, qword ptr [rbp - 0x68]
    rax = v4745;

    // 0x141c2f8d6: add r11, rbx
    r11 = t71;

    // 0x141c2f8d9: sub r11, r10
    r11 = v6368;

    // 0x141c2f8e0: mov r12, r11
    r12 = v6384;

    // 0x141c2f8f1: add r9, rbx
    r9 = t72;

    // 0x141c2f8f4: sub r9, r10
    r9 = v6399;

    // 0x141c2f8f7: sub r9, r11
    r9 = v6407;

    // 0x141c2f904: add r11, r9
    r11 = t73;

    // 0x141c2f907: add r10, r8
    r10 = v6328;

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
    r8 = t74;

    // 0x141c2f92e: add r8, rcx
    r8 = v6476;

    // 0x141c2f942: mov r12, qword ptr [rbp - 0x78]
    r12 = v2970;

    // 0x141c2f946: and rdx, r12
    rdx = t75;

    // 0x141c2f949: add rdx, rdx
    rdx = t76;

    // 0x141c2f956: lea r8, [r12 + r9]
    r8 = t77;

    // 0x141c2f95a: mov r10, r8
    r10 = v6530;

    // 0x141c2f95d: sub r8, rdx
    r8 = t78;

    // 0x141c2f960: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3074;

    // 0x141c2f967: sub rbx, rsi
    rbx = v6542;

    // 0x141c2f978: and r10, r11
    r10 = t79;

    // 0x141c2f97b: mov rdx, r12
    rdx = v6511;

    // 0x141c2f97e: shr rdx, 0x2a
    rdx = t80;

    // 0x141c2f982: shr r12, 0x29
    r12 = t81;

    // 0x141c2f986: and r12d, 0x33eaa7
    r12 = t82;

    // 0x141c2f990: adc edx, 0
    rdx = t83;

    // 0x141c2f993: and r8, r11
    r8 = t84;

    // 0x141c2f999: sbb edx, r12d
    rdx = t85;

    // 0x141c2f99c: add edx, 0x39f553
    rdx = t86;

    // 0x141c2f9a2: shl rdx, 0x2a
    rdx = t87;

    // 0x141c2f9a6: or rdx, r8
    rdx = t88;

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

    // 0x141c2f9c0: add r8, rdx
    r8 = v6683;

    // 0x141c2f9c3: sub r9, rdx
    r9 = v6673;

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

    // 0x141c2fa3e: sub r11, rdx
    r11 = v6793;

    // 0x141c2fa4b: add rsi, r11
    rsi = v6823;

    // 0x141c2fa53: sub r11, rsi
    r11 = v6815;

    // 0x141c2fa60: add r8, r11
    r8 = v6845;

    // 0x141c2fa68: sub r11, r8
    r11 = v6837;

    // 0x141c2fa75: add r9, r11
    r9 = v6867;

    // 0x141c2fa8b: sub r11, r9
    r11 = v6859;

    // 0x141c2fa8e: add r11, rax
    r11 = v6881;

    // 0x141c2fa95: add r10, qword ptr [rbp - 0x60]
    r10 = v2983;

    // 0x141c2fa99: add r10, rcx
    r10 = v6907;

    // 0x141c2fa9c: add r10, rdx
    r10 = v6915;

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

    // 0x140463076: mov rsp, r12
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

    // 0x14014ff78: mov rsi, r8
    rsi = v7015;

    // 0x14014ff7b: mov rax, rcx
    rax = v7009;

    // 0x14014ff88: mov r10, rsi
    r10 = v7143;

    // 0x14014ff8b: imul r10, r8
    r10 = t89;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7151;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t90;

    // 0x14014ff96: mov rcx, r10
    rcx = v7151;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t91;

    // 0x14014ff9d: shr rbx, cl
    rbx = t92;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7065;

    // 0x14014ffa3: xor rbx, r10
    rbx = t93;

    // 0x14014ffa6: imul rbx, r8
    rbx = t94;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t95;

    // 0x14014ffb1: or rax, r9
    rax = v7039;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t96;

    // 0x14014ffc9: neg rcx
    rcx = t97;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t98;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t99;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t100;

    // 0x14014fff8: imul rdx, rbx
    rdx = t101;

    // 0x140150003: sub r9, rdx
    r9 = t102;

    // 0x140150006: mov rdx, rax
    rdx = v7207;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee77 = t110;
    *(uint8_t*)0x7fff001fee76 = t111;
    *(uint8_t*)0x7fff001fee75 = t112;
    *(uint8_t*)0x7fff001fee74 = t113;
    *(uint8_t*)0x7fff001fee73 = t114;
    *(uint8_t*)0x7fff001fee72 = t115;
    *(uint8_t*)0x7fff001fee71 = t116;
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
    *(uint8_t*)0x7fff001fee97 = t117;
    *(uint8_t*)0x7fff001fee96 = t118;
    *(uint8_t*)0x7fff001fee95 = t119;
    *(uint8_t*)0x7fff001fee94 = t120;
    *(uint8_t*)0x7fff001fee93 = t121;
    *(uint8_t*)0x7fff001fee92 = t122;
    *(uint8_t*)0x7fff001fee91 = t123;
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
    *(uint8_t*)0x7fff001feecf = t124;
    *(uint8_t*)0x7fff001feece = t125;
    *(uint8_t*)0x7fff001feecd = t126;
    *(uint8_t*)0x7fff001feecc = t127;
    *(uint8_t*)0x7fff001feecb = t128;
    *(uint8_t*)0x7fff001feeca = t129;
    *(uint8_t*)0x7fff001feec9 = t130;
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
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001fef2f = t138;
    *(uint8_t*)0x7fff001fef2e = t139;
    *(uint8_t*)0x7fff001fef2d = t140;
    *(uint8_t*)0x7fff001fef2c = t141;
    *(uint8_t*)0x7fff001fef2b = t142;
    *(uint8_t*)0x7fff001fef2a = t143;
    *(uint8_t*)0x7fff001fef29 = t144;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t145;
    *(uint8_t*)0x7fff001fef3e = t146;
    *(uint8_t*)0x7fff001fef3d = t147;
    *(uint8_t*)0x7fff001fef3c = t148;
    *(uint8_t*)0x7fff001fef3b = t149;
    *(uint8_t*)0x7fff001fef3a = t150;
    *(uint8_t*)0x7fff001fef39 = t151;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t152;
    *(uint8_t*)0x7fff001fef46 = t153;
    *(uint8_t*)0x7fff001fef45 = t154;
    *(uint8_t*)0x7fff001fef44 = t155;
    *(uint8_t*)0x7fff001fef43 = t156;
    *(uint8_t*)0x7fff001fef42 = t157;
    *(uint8_t*)0x7fff001fef41 = t158;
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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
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
    *(uint8_t*)0x7fff001fef97 = t166;
    *(uint8_t*)0x7fff001fef96 = t167;
    *(uint8_t*)0x7fff001fef95 = t168;
    *(uint8_t*)0x7fff001fef94 = t169;
    *(uint8_t*)0x7fff001fef93 = t170;
    *(uint8_t*)0x7fff001fef92 = t171;
    *(uint8_t*)0x7fff001fef91 = t172;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t173;
    *(uint8_t*)0x7fff001fef9e = t174;
    *(uint8_t*)0x7fff001fef9d = t175;
    *(uint8_t*)0x7fff001fef9c = t176;
    *(uint8_t*)0x7fff001fef9b = t177;
    *(uint8_t*)0x7fff001fef9a = t178;
    *(uint8_t*)0x7fff001fef99 = t179;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t180;
    *(uint8_t*)0x7fff001fefb6 = t181;
    *(uint8_t*)0x7fff001fefb5 = t182;
    *(uint8_t*)0x7fff001fefb4 = t183;
    *(uint8_t*)0x7fff001fefb3 = t184;
    *(uint8_t*)0x7fff001fefb2 = t185;
    *(uint8_t*)0x7fff001fefb1 = t186;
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

    // 0x14042c8bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142775425: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142775436: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c2ed1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t159;
    *(uint8_t*)0x7fff001fee36 = t160;
    *(uint8_t*)0x7fff001fee35 = t161;
    *(uint8_t*)0x7fff001fee34 = t162;
    *(uint8_t*)0x7fff001fee33 = t163;
    *(uint8_t*)0x7fff001fee32 = t164;
    *(uint8_t*)0x7fff001fee31 = t165;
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
    *(uint8_t*)0x7fff001fedef = t187;
    *(uint8_t*)0x7fff001fedee = t188;
    *(uint8_t*)0x7fff001feded = t189;
    *(uint8_t*)0x7fff001fedec = t190;
    *(uint8_t*)0x7fff001fedeb = t191;
    *(uint8_t*)0x7fff001fedea = t192;
    *(uint8_t*)0x7fff001fede9 = t193;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x141c2ed40: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t194;
    *(uint8_t*)0x7fff001fed46 = t195;
    *(uint8_t*)0x7fff001fed45 = t196;
    *(uint8_t*)0x7fff001fed44 = t197;
    *(uint8_t*)0x7fff001fed43 = t198;
    *(uint8_t*)0x7fff001fed42 = t199;
    *(uint8_t*)0x7fff001fed41 = t200;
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
    *(bytes<0>*)<sym> = 0xd8a769b229567f4a;

    // 0x141c2ed82: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2874;

    // 0x141c2ed8d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2844;

    // 0x141c2ed94: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x141c2edad: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t201;
    *(uint8_t*)0x7fff001fed4e = t202;
    *(uint8_t*)0x7fff001fed4d = t203;
    *(uint8_t*)0x7fff001fed4c = t204;
    *(uint8_t*)0x7fff001fed4b = t205;
    *(uint8_t*)0x7fff001fed4a = t206;
    *(uint8_t*)0x7fff001fed49 = t207;
    *(uint64_t*)0x7fff001fed48 = v2937;

    // 0x141c2edc6: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t208;
    *(uint8_t*)0x7fff001fedbe = t209;
    *(uint8_t*)0x7fff001fedbd = t210;
    *(uint8_t*)0x7fff001fedbc = t211;
    *(uint8_t*)0x7fff001fedbb = t212;
    *(uint8_t*)0x7fff001fedba = t213;
    *(uint8_t*)0x7fff001fedb9 = t214;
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
    *(uint8_t*)0x7fff001fed3f = t215;
    *(uint8_t*)0x7fff001fed3e = t216;
    *(uint8_t*)0x7fff001fed3d = t217;
    *(uint8_t*)0x7fff001fed3c = t218;
    *(uint8_t*)0x7fff001fed3b = t219;
    *(uint8_t*)0x7fff001fed3a = t220;
    *(uint8_t*)0x7fff001fed39 = t221;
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
    *(uint8_t*)0x7fff001fedaf = t222;
    *(uint8_t*)0x7fff001fedae = t223;
    *(uint8_t*)0x7fff001fedad = t224;
    *(uint8_t*)0x7fff001fedac = t225;
    *(uint8_t*)0x7fff001fedab = t226;
    *(uint8_t*)0x7fff001fedaa = t227;
    *(uint8_t*)0x7fff001feda9 = t228;
    *(uint64_t*)0x7fff001feda8 = v3022;

    // 0x141c2ee08: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t229;
    *(uint8_t*)0x7fff001fed5e = t230;
    *(uint8_t*)0x7fff001fed5d = t231;
    *(uint8_t*)0x7fff001fed5c = t232;
    *(uint8_t*)0x7fff001fed5b = t233;
    *(uint8_t*)0x7fff001fed5a = t234;
    *(uint8_t*)0x7fff001fed59 = t235;
    *(uint64_t*)0x7fff001fed58 = v3035;

    // 0x141c2ee17: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t236;
    *(uint8_t*)0x7fff001fed36 = t237;
    *(uint8_t*)0x7fff001fed35 = t238;
    *(uint8_t*)0x7fff001fed34 = t239;
    *(uint8_t*)0x7fff001fed33 = t240;
    *(uint8_t*)0x7fff001fed32 = t241;
    *(uint8_t*)0x7fff001fed31 = t242;
    *(uint64_t*)0x7fff001fed30 = v3048;

    // 0x141c2ee26: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t243;
    *(uint8_t*)0x7fff001fedb6 = t244;
    *(uint8_t*)0x7fff001fedb5 = t245;
    *(uint8_t*)0x7fff001fedb4 = t246;
    *(uint8_t*)0x7fff001fedb3 = t247;
    *(uint8_t*)0x7fff001fedb2 = t248;
    *(uint8_t*)0x7fff001fedb1 = t249;
    *(uint64_t*)0x7fff001fedb0 = v3061;

    // 0x141c2ee32: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t250;
    *(uint8_t*)0x7fff001fed2e = t251;
    *(uint8_t*)0x7fff001fed2d = t252;
    *(uint8_t*)0x7fff001fed2c = t253;
    *(uint8_t*)0x7fff001fed2b = t254;
    *(uint8_t*)0x7fff001fed2a = t255;
    *(uint8_t*)0x7fff001fed29 = t256;
    *(uint64_t*)0x7fff001fed28 = v3074;

    // 0x141c2ee54: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x43;
    *(uint8_t*)0x7fff001fede6 = 0xf7;
    *(uint8_t*)0x7fff001fede5 = 0x5;
    *(uint8_t*)0x7fff001fede4 = 0x14;
    *(uint8_t*)0x7fff001fede3 = 0xff;
    *(uint8_t*)0x7fff001fede2 = 0x33;
    *(uint8_t*)0x7fff001fede1 = 0xae;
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
    *(bytes<0>*)<sym> = 0x975858732ab36e1b;

    // 0x141c2f04a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141c2f05a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x975858732ab36e1c;

    // 0x141c2f095: shr eax, 0x1f
    *(bytes<0>*)<sym> = t257;

    // 0x141c2f098: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t258;
    *(uint8_t*)0x7fff001fee1e = t259;
    *(uint8_t*)0x7fff001fee1d = t260;
    *(uint8_t*)0x7fff001fee1c = t261;
    *(uint8_t*)0x7fff001fee1b = t262;
    *(uint8_t*)0x7fff001fee1a = t263;
    *(uint8_t*)0x7fff001fee19 = t264;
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
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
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
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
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
    *(uint8_t*)0x7fff001fedf7 = 0x78;
    *(uint8_t*)0x7fff001fedf6 = 0x5c;
    *(uint8_t*)0x7fff001fedf5 = 0xae;
    *(uint8_t*)0x7fff001fedf4 = 0xc;
    *(uint8_t*)0x7fff001fedf3 = 0x22;
    *(uint8_t*)0x7fff001fedf2 = 0xed;
    *(uint8_t*)0x7fff001fedf1 = 0xa7;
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
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0x5c;
    *(uint8_t*)0x7fff001fee45 = 0xae;
    *(uint8_t*)0x7fff001fee44 = 0xc;
    *(uint8_t*)0x7fff001fee43 = 0x22;
    *(uint8_t*)0x7fff001fee42 = 0xed;
    *(uint8_t*)0x7fff001fee41 = 0xa7;
    *(uint64_t*)0x7fff001fee40 = v5630;

    // 0x141c2f70a: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5778;

    // 0x141c2f732: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t265;
    *(uint8_t*)0x7fff001fee76 = t266;
    *(uint8_t*)0x7fff001fee75 = t267;
    *(uint8_t*)0x7fff001fee74 = t268;
    *(uint8_t*)0x7fff001fee73 = t269;
    *(uint8_t*)0x7fff001fee72 = t270;
    *(uint8_t*)0x7fff001fee71 = t271;
    *(uint64_t*)0x7fff001fee70 = v5843;

    // 0x141c2f74e: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v5878;

    // 0x141c2f787: or r15d, ebx
    *(bytes<0>*)<sym> = t272;

    // 0x141c2f78a: cmp r11, r8
    *(bytes<0>*)<sym> = t273;

    // 0x141c2f78d: adc esi, ebx
    *(bytes<0>*)<sym> = t274;

    // 0x141c2f792: cmp r11, r10
    *(bytes<0>*)<sym> = v5933;

    // 0x141c2f798: sbb ecx, r15d
    *(bytes<0>*)<sym> = t275;

    // 0x141c2f7a2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t276;
    *(uint8_t*)0x7fff001fedde = t277;
    *(uint8_t*)0x7fff001feddd = t278;
    *(uint8_t*)0x7fff001feddc = t279;
    *(uint8_t*)0x7fff001feddb = t280;
    *(uint8_t*)0x7fff001fedda = t281;
    *(uint8_t*)0x7fff001fedd9 = t282;
    *(uint64_t*)0x7fff001fedd8 = v6014;

    // 0x141c2f7b7: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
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
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v6235;

    // 0x141c2f86d: test r11d, r11d
    *(bytes<0>*)<sym> = t297;

    // 0x141c2f918: mov qword ptr [rdi + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v6455;

    // 0x141c2f931: mov qword ptr [rdi + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
    *(uint64_t*)0x7fff001fef98 = v6490;

    // 0x141c2f986: and r12d, 0x33eaa7
    *(bytes<0>*)<sym> = t312;

    // 0x141c2f98d: cmp r10, r9
    *(bytes<0>*)<sym> = t313;

    // 0x141c2f990: adc edx, 0
    *(bytes<0>*)<sym> = t314;

    // 0x141c2f996: cmp r10, r8
    *(bytes<0>*)<sym> = t315;

    // 0x141c2f999: sbb edx, r12d
    *(bytes<0>*)<sym> = t316;

    // 0x141c2f99c: add edx, 0x39f553
    *(bytes<0>*)<sym> = t317;

    // 0x141c2f9ce: mov qword ptr [rdi + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6707;

    // 0x141c2f9f7: mov qword ptr [rdi + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6742;

    // 0x140463079: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x14046307e;

    // 0x140463086: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x14046308a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v7021;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t318;
    *(uint8_t*)0x7fff001fefee = t319;
    *(uint8_t*)0x7fff001fefed = t320;
    *(uint8_t*)0x7fff001fefec = t321;
    *(uint8_t*)0x7fff001fefeb = t322;
    *(uint8_t*)0x7fff001fefea = t323;
    *(uint8_t*)0x7fff001fefe9 = t324;
    *(uint64_t*)0x7fff001fefe8 = v7029;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t325;
    *(uint8_t*)0x7fff001fefe6 = t326;
    *(uint8_t*)0x7fff001fefe5 = t327;
    *(uint8_t*)0x7fff001fefe4 = t328;
    *(uint8_t*)0x7fff001fefe3 = t329;
    *(uint8_t*)0x7fff001fefe2 = t330;
    *(uint8_t*)0x7fff001fefe1 = t331;
    *(uint64_t*)0x7fff001fefe0 = v7061;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t332;
    *(uint8_t*)0x7fff001fefde = t333;
    *(uint8_t*)0x7fff001fefdd = t334;
    *(uint8_t*)0x7fff001fefdc = t335;
    *(uint8_t*)0x7fff001fefdb = t336;
    *(uint8_t*)0x7fff001fefda = t337;
    *(uint8_t*)0x7fff001fefd9 = t338;
    *(uint64_t*)0x7fff001fefd8 = v7059;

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
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;
```
