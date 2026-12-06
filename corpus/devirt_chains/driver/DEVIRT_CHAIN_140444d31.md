# Devirtualized pseudocode — chain driver_140444d31

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140444d31` |
| seed | `0x624fcaaf73466188` |
| insns_emulated | `4000` |
| expected_insns | `989` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x170a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 929 |
| raw mem_writes | 7113 |
| stmts after lifting | 8042 |
| constant-only writes before fold | 7242 |
| constant-only writes after fold  | 7242 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 6513 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff060
   rcx = 0x0
   rdx = 0xffffffffffffffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x170c
```

## CSE common sub-expressions

```
    t1 = (v5298 ^ v5294)
    t2 = (v5300 * v5294)
    t3 = (v5311 >> 0x3c)
    t4 = (v5320 >> 0x20)
    t5 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
    t6 = (v5329 ^ v5307)
    t7 = (v5348 * v5294)
    t8 = (v5361 ^ v5359)
    t9 = (v5365 * v5359)
   t10 = (v5376 >> 0x3c)
   t11 = (v5385 >> 0x20)
   t12 = (v5387 >> (zext<64>(extract<7:0>(v5378)) & 0x3f))
   t13 = (v5394 ^ v5372)
   t14 = (v5401 * v5359)
   t15 = (v5355 ^ v5408)
   t16 = (v5466 ^ v5459)
   t17 = (v5481 ^ v5479)
   t18 = (v5483 * v5479)
   t19 = (v5494 >> 0x3c)
   t20 = (v5503 >> 0x20)
   t21 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
   t22 = (v5512 ^ v5490)
   t23 = (v5519 * v5479)
   t24 = (v5526 ^ v5408)
   t25 = (v5537 ^ v5530)
   t26 = (v5539 | v5468)
   t27 = concat(0xe1a34357506eb6, ((v5555 == 1) ? 0x1 : 0x0))
   t28 = (v5563 ^ v5559)
   t29 = (v5565 * v5559)
   t30 = (v5576 >> 0x3c)
   t31 = (v5585 >> 0x20)
   t32 = (v5587 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
   t33 = (v5594 ^ v5572)
   t34 = (v5608 * v5559)
   t35 = (v5615 ^ v5408)
   t36 = concat(0x0, ((v5634 == 1) ? 0x1 : 0x0))
   t37 = (v5668 ^ v5666)
   t38 = (v5670 * v5666)
   t39 = (v5681 >> 0x3c)
   t40 = (v5690 >> 0x20)
   t41 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
   t42 = (v5699 ^ v5677)
   t43 = (v5706 * v5666)
   t44 = (v5713 ^ v5408)
   t45 = (v5753 + v5745)
   t46 = (v5767 ^ v5763)
   t47 = (v5769 * v5763)
   t48 = (v5780 >> 0x3c)
   t49 = (v5789 >> 0x20)
   t50 = (v5791 >> (zext<64>(extract<7:0>(v5782)) & 0x3f))
   t51 = (v5798 ^ v5776)
   t52 = (v5814 ^ v5812)
   t53 = (v5818 * v5812)
   t54 = (v5829 >> 0x3c)
   t55 = (v5838 >> 0x20)
   t56 = (v5840 >> (zext<64>(extract<7:0>(v5831)) & 0x3f))
   t57 = (v5805 * v5763)
   t58 = (v5847 ^ v5825)
   t59 = (v5858 * v5812)
   t60 = (v5865 ^ v5854)
   t61 = concat(0x0, ((v5936 == 1) ? 0x1 : 0x0))
   t62 = (v5946 ^ v5944)
   t63 = (v5948 * v5944)
   t64 = (v5959 >> 0x3c)
   t65 = (v5968 >> 0x20)
   t66 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
   t67 = (v5977 ^ v5955)
   t68 = (v5984 * v5944)
   t69 = (v5991 ^ v5854)
   t70 = concat(0x0, ((v6017 == 1) ? 0x1 : 0x0))
   t71 = (v6036 ^ v6034)
   t72 = (v6038 * v6034)
   t73 = (v6049 >> 0x3c)
   t74 = (v6058 >> 0x20)
   t75 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
   t76 = (v6067 ^ v6045)
   t77 = (v6074 * v6034)
   t78 = zext<?>(v6085)
   t79 = concat(extract<63:8>(v6086), (((v5936 == 1) ? 0x1 : 0x0) & ((v6017 == 1) ? 0x1 : 0x0)))
   t80 = concat(extract<63:8>(v6086), 0x0)
   t81 = (v6081 ^ v5854)
   t82 = concat(0x0, ((v6124 == 1) ? 0x1 : 0x0))
   t83 = (v6130 ^ v6128)
   t84 = (v6132 * v6128)
   t85 = (v6143 >> 0x3c)
   t86 = (v6152 >> 0x20)
   t87 = (v6154 >> (zext<64>(extract<7:0>(v6145)) & 0x3f))
   t88 = (v6161 ^ v6139)
   t89 = (v6185 * v6128)
   t90 = (v6192 ^ v5854)
   t91 = (v6235 + v6227)
   t92 = (v6318 * v6320)
   t93 = (v6320 - v6326)
   t94 = (v6322 - v6388)
   t95 = (v6371 ^ v6326)
   t96 = (v6419 - v6388)
   t97 = (v6504 - v6506)
   t98 = (v6508 - v6497)
   t99 = (v6526 + v6524)
  t100 = concat(0x0, ((v5544 == 0) ? 0x1 : 0x0))
  t101 = concat(0x0, (((v5544 == 0) ? 0x1 : 0x0) | ((v5473 == 0) ? 0x1 : 0x0)))
  t102 = concat(0x7fff001ff0, ((v5634 == 0) ? 0x1 : 0x0))
  t103 = concat(0x7fff001ff0, (((v5634 == 0) ? 0x1 : 0x0) | 0x1))
  t104 = concat(0x0, ((((v5544 == 0) ? 0x1 : 0x0) | ((v5473 == 0) ? 0x1 : 0x0)) | (((v5634 == 0) ? 0x1 : 0x0) | 0x1)))
  t105 = zext<?>(v6635)
  t106 = concat(0x0, (0xbf & ((((v5544 == 0) ? 0x1 : 0x0) | ((v5473 == 0) ? 0x1 : 0x0)) | (((v5634 == 0) ? 0x1 : 0x0) | 0x1))))
  t107 = zext<?>(v6667)
  t108 = (v6658 * v6672)
  t109 = (v6706 * v6672)
  t110 = (v6741 * v6672)
  t111 = concat(0x0, (((v6124 == 1) ? 0x1 : 0x0) & ((v5936 == 1) ? 0x1 : 0x0)))
  t112 = (v6919 - v6910)
  t113 = (v6929 + v6921)
  t114 = (v6991 + v6983)
  t115 = zext<?>(v7021)
  t116 = (v7022 - v7011)
  t117 = (v7046 + v7032)
  t118 = (v7129 * v6672)
  t119 = -(v7160)
  t120 = (v7176 * v7160)
  t121 = (v7227 * v6672)
  t122 = (v7262 * v6672)
  t123 = (v7524 + v5717)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2058)
  t146 = extract<55:48>(v2058)
  t147 = extract<47:40>(v2058)
  t148 = extract<39:32>(v2058)
  t149 = extract<31:24>(v2058)
  t150 = extract<23:16>(v2058)
  t151 = extract<15:8>(v2058)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2051)
  t160 = extract<55:48>(v2051)
  t161 = extract<47:40>(v2051)
  t162 = extract<39:32>(v2051)
  t163 = extract<31:24>(v2051)
  t164 = extract<23:16>(v2051)
  t165 = extract<15:8>(v2051)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v2403)
  t188 = extract<55:48>(v2403)
  t189 = extract<47:40>(v2403)
  t190 = extract<39:32>(v2403)
  t191 = extract<31:24>(v2403)
  t192 = extract<23:16>(v2403)
  t193 = extract<15:8>(v2403)
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v3125)
  t209 = extract<55:48>(v3125)
  t210 = extract<47:40>(v3125)
  t211 = extract<39:32>(v3125)
  t212 = extract<31:24>(v3125)
  t213 = extract<23:16>(v3125)
  t214 = extract<15:8>(v3125)
  t215 = extract<63:56>(v3138)
  t216 = extract<55:48>(v3138)
  t217 = extract<47:40>(v3138)
  t218 = extract<39:32>(v3138)
  t219 = extract<31:24>(v3138)
  t220 = extract<23:16>(v3138)
  t221 = extract<15:8>(v3138)
  t222 = extract<63:56>(v3164)
  t223 = extract<55:48>(v3164)
  t224 = extract<47:40>(v3164)
  t225 = extract<39:32>(v3164)
  t226 = extract<31:24>(v3164)
  t227 = extract<23:16>(v3164)
  t228 = extract<15:8>(v3164)
  t229 = extract<63:56>(v3177)
  t230 = extract<55:48>(v3177)
  t231 = extract<47:40>(v3177)
  t232 = extract<39:32>(v3177)
  t233 = extract<31:24>(v3177)
  t234 = extract<23:16>(v3177)
  t235 = extract<15:8>(v3177)
  t236 = extract<63:56>(v3229)
  t237 = extract<55:48>(v3229)
  t238 = extract<47:40>(v3229)
  t239 = extract<39:32>(v3229)
  t240 = extract<31:24>(v3229)
  t241 = extract<23:16>(v3229)
  t242 = extract<15:8>(v3229)
  t243 = extract<63:56>(v3255)
  t244 = extract<55:48>(v3255)
  t245 = extract<47:40>(v3255)
  t246 = extract<39:32>(v3255)
  t247 = extract<31:24>(v3255)
  t248 = extract<23:16>(v3255)
  t249 = extract<15:8>(v3255)
  t250 = extract<63:56>(v3268)
  t251 = extract<55:48>(v3268)
  t252 = extract<47:40>(v3268)
  t253 = extract<39:32>(v3268)
  t254 = extract<31:24>(v3268)
  t255 = extract<23:16>(v3268)
  t256 = extract<15:8>(v3268)
  t257 = extract<63:56>(v3281)
  t258 = extract<55:48>(v3281)
  t259 = extract<47:40>(v3281)
  t260 = extract<39:32>(v3281)
  t261 = extract<31:24>(v3281)
  t262 = extract<23:16>(v3281)
  t263 = extract<15:8>(v3281)
  t264 = extract<63:56>(v3294)
  t265 = extract<55:48>(v3294)
  t266 = extract<47:40>(v3294)
  t267 = extract<39:32>(v3294)
  t268 = extract<31:24>(v3294)
  t269 = extract<23:16>(v3294)
  t270 = extract<15:8>(v3294)
  t271 = extract<63:56>(v3307)
  t272 = extract<55:48>(v3307)
  t273 = extract<47:40>(v3307)
  t274 = extract<39:32>(v3307)
  t275 = extract<31:24>(v3307)
  t276 = extract<23:16>(v3307)
  t277 = extract<15:8>(v3307)
  t278 = extract<63:56>(v3320)
  t279 = extract<55:48>(v3320)
  t280 = extract<47:40>(v3320)
  t281 = extract<39:32>(v3320)
  t282 = extract<31:24>(v3320)
  t283 = extract<23:16>(v3320)
  t284 = extract<15:8>(v3320)
  t285 = ((v5473 == 0) ? 0x1 : 0x0)
  t286 = ((v5544 == 0) ? 0x1 : 0x0)
  t287 = (v5619 - v5626)
  t288 = ((v5634 == 0) ? 0x1 : 0x0)
  t289 = extract<63:56>(v5717)
  t290 = extract<55:48>(v5717)
  t291 = extract<47:40>(v5717)
  t292 = extract<39:32>(v5717)
  t293 = extract<31:24>(v5717)
  t294 = extract<23:16>(v5717)
  t295 = extract<15:8>(v5717)
  t296 = (v5921 - v5928)
  t297 = ((v5936 == 1) ? 0x1 : 0x0)
  t298 = (v5995 - v6002)
  t299 = extract<31:0>(v5938)
  t300 = (v6102 - v6109)
  t301 = extract<63:56>(v6463)
  t302 = extract<55:48>(v6463)
  t303 = extract<47:40>(v6463)
  t304 = extract<39:32>(v6463)
  t305 = extract<31:24>(v6463)
  t306 = extract<23:16>(v6463)
  t307 = extract<15:8>(v6463)
  t308 = extract<31:0>(v6628)
  t309 = (0xbf & ((((v5544 == 0) ? 0x1 : 0x0) | ((v5473 == 0) ? 0x1 : 0x0)) | (((v5634 == 0) ? 0x1 : 0x0) | 0x1)))
  t310 = zext<?>(v6666)
  t311 = extract<63:56>(v6683)
  t312 = extract<55:48>(v6683)
  t313 = extract<47:40>(v6683)
  t314 = extract<39:32>(v6683)
  t315 = extract<31:24>(v6683)
  t316 = extract<23:16>(v6683)
  t317 = extract<15:8>(v6683)
  t318 = extract<63:56>(v6718)
  t319 = extract<55:48>(v6718)
  t320 = extract<47:40>(v6718)
  t321 = extract<39:32>(v6718)
  t322 = extract<31:24>(v6718)
  t323 = extract<23:16>(v6718)
  t324 = extract<15:8>(v6718)
  t325 = extract<63:56>(v6753)
  t326 = extract<55:48>(v6753)
  t327 = extract<47:40>(v6753)
  t328 = extract<39:32>(v6753)
  t329 = extract<31:24>(v6753)
  t330 = extract<23:16>(v6753)
  t331 = extract<15:8>(v6753)
  t332 = extract<31:0>(v3268)
  t333 = extract<63:56>(v7141)
  t334 = extract<55:48>(v7141)
  t335 = extract<47:40>(v7141)
  t336 = extract<39:32>(v7141)
  t337 = extract<31:24>(v7141)
  t338 = extract<23:16>(v7141)
  t339 = extract<15:8>(v7141)
  t340 = extract<63:56>(v7204)
  t341 = extract<55:48>(v7204)
  t342 = extract<47:40>(v7204)
  t343 = extract<39:32>(v7204)
  t344 = extract<31:24>(v7204)
  t345 = extract<23:16>(v7204)
  t346 = extract<15:8>(v7204)
  t347 = extract<63:56>(v7239)
  t348 = extract<55:48>(v7239)
  t349 = extract<47:40>(v7239)
  t350 = extract<39:32>(v7239)
  t351 = extract<31:24>(v7239)
  t352 = extract<23:16>(v7239)
  t353 = extract<15:8>(v7239)
  t354 = extract<63:56>(v7274)
  t355 = extract<55:48>(v7274)
  t356 = extract<47:40>(v7274)
  t357 = extract<39:32>(v7274)
  t358 = extract<31:24>(v7274)
  t359 = extract<23:16>(v7274)
  t360 = extract<15:8>(v7274)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b61b62: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419e424c: mov rbp, rsp
    rbp = v2770;

    // 0x1419e4256: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1419e425e: mov r11, r12
    r11 = v2673;

    // 0x1419e4261: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1419e4293: mov rax, rcx
    rax = v2828;

    // 0x1419e42a6: mov r8, rdi
    r8 = v2848;

    // 0x1419e42e4: sub r9, r8
    r9 = v2906;

    // 0x1419e4307: mov r9, qword ptr [r11]
    r9 = v2710;

    // 0x1419e431c: sub rdi, r8
    rdi = v2848;

    // 0x1419e431f: sub rdi, r10
    rdi = v2970;

    // 0x1419e4329: add rdx, r8
    rdx = v2990;

    // 0x1419e432c: add rdx, r10
    rdx = v2998;

    // 0x1419e432f: add rdx, rdi
    rdx = v3006;

    // 0x1419e4342: mov r10, r14
    r10 = v2792;

    // 0x1419e4355: mov r9, r8
    r9 = v3031;

    // 0x1419e4384: add r8, rdi
    r8 = v3087;

    // 0x1419e438e: mov rdi, qword ptr [r11 + 8]
    rdi = v2048;

    // 0x1419e4396: mov rdi, qword ptr [r11 + 0x30]
    rdi = v2050;

    // 0x1419e43ac: mov rdi, qword ptr [r11 + 0x50]
    rdi = v2054;

    // 0x1419e43b7: mov rdi, qword ptr [r11 + 0x88]
    rdi = v2058;

    // 0x1419e43c5: mov r14, qword ptr [r11 + 0xc0]
    r14 = v2390;

    // 0x1419e43ef: mov rdi, qword ptr [r11 + 0xe8]
    rdi = v2051;

    // 0x1419e43fd: mov rdi, qword ptr [r11 + 0xf0]
    rdi = v2406;

    // 0x1419e4408: mov rdi, qword ptr [r11 + 0xf8]
    rdi = v2053;

    // 0x1419e4416: mov rdi, qword ptr [r11 + 0x100]
    rdi = v2055;

    // 0x1419e4421: mov rdi, qword ptr [r11 + 0x120]
    rdi = v2057;

    // 0x1419e442f: mov rdi, qword ptr [r11 + 0x150]
    rdi = v2403;

    // 0x1419e443d: mov rdi, qword ptr [r11 + 0x158]
    rdi = v2059;

    // 0x1419e4448: mov rdi, qword ptr [r11 + 0x170]
    rdi = v2049;

    // 0x1419e446e: mov rdi, rcx
    rdi = v2828;

    // 0x1419e4488: add rdx, r8
    rdx = v3379;

    // 0x1419e44a6: mov rdi, rcx
    rdi = v2828;

    // 0x1419e44c0: add rdx, r8
    rdx = v3449;

    // 0x1419e44ed: mov rdi, rcx
    rdi = v2828;

    // 0x1419e4507: add rdx, r8
    rdx = v3524;

    // 0x1419e4534: mov rdi, rcx
    rdi = v2828;

    // 0x1419e454e: add rdx, r8
    rdx = v3599;

    // 0x1419e457b: mov rdx, rcx
    rdx = v2828;

    // 0x1419e4593: imul r8, rdx
    r8 = v3662;

    // 0x1419e45ba: mov r8, rcx
    r8 = v2828;

    // 0x1419e45cd: imul r9, rdx
    r9 = v3724;

    // 0x1419e45f9: mov r8, rcx
    r8 = v2828;

    // 0x1419e460c: imul r9, rdx
    r9 = v3788;

    // 0x1419e4638: mov r8, rcx
    r8 = v2828;

    // 0x1419e464b: imul r9, rdx
    r9 = v3852;

    // 0x1419e4677: mov r8, rcx
    r8 = v2828;

    // 0x1419e468a: imul r9, rdx
    r9 = v3916;

    // 0x1419e46b6: mov r8, rcx
    r8 = v2828;

    // 0x1419e46c9: imul r9, rdx
    r9 = v3980;

    // 0x1419e46f5: mov r8, rcx
    r8 = v2828;

    // 0x1419e4708: imul r9, rdx
    r9 = v4044;

    // 0x1419e4734: mov r8, rcx
    r8 = v2828;

    // 0x1419e4747: imul r9, rdx
    r9 = v4108;

    // 0x1419e474e: mov r11, r10
    r11 = v3039;

    // 0x1419e4776: mov r8, rcx
    r8 = v2828;

    // 0x1419e4789: mov r8, rdi
    r8 = v4174;

    // 0x1419e47a0: sub r9, r8
    r9 = v4197;

    // 0x1419e47b0: sub rdi, r8
    rdi = v4174;

    // 0x1419e47bd: add rdx, r8
    rdx = v4242;

    // 0x1419e47c4: sub rdi, r10
    rdi = v4223;

    // 0x1419e47c7: add rdx, r10
    rdx = v4250;

    // 0x1419e47ce: add rdx, rdi
    rdx = v4270;

    // 0x1419e4810: sub rcx, rdx
    rcx = v4334;

    // 0x1419e4823: add r8, rdx
    r8 = v4360;

    // 0x1419e482a: mov r15, rbx
    r15 = v2968;

    // 0x1419e4831: add r8, rdi
    r8 = v4368;

    // 0x1419e4848: sub rdx, rax
    rdx = v4421;

    // 0x1419e4855: mov r8, rax
    r8 = v4292;

    // 0x1419e4858: xor r8, rdi
    r8 = v4437;

    // 0x1419e485f: mov rcx, r8
    rcx = v4448;

    // 0x1419e4866: mov r9, r8
    r9 = v4448;

    // 0x1419e4884: mov r11, r9
    r11 = v4494;

    // 0x1419e4891: mov r8, rax
    r8 = v4292;

    // 0x1419e4894: xor r8, rdx
    r8 = v4500;

    // 0x1419e489b: mov rcx, r8
    rcx = v4511;

    // 0x1419e48a2: mov rdi, r8
    rdi = v4511;

    // 0x1419e48b9: mov r10, rax
    r10 = v4292;

    // 0x1419e48c3: xor r10, r8
    r10 = v4547;

    // 0x1419e48ca: mov rcx, r10
    rcx = v4569;

    // 0x1419e48d1: mov r9, r10
    r9 = v4569;

    // 0x1419e48f3: mov r10, rax
    r10 = v4292;

    // 0x1419e48f6: xor r10, rdx
    r10 = v4620;

    // 0x1419e48fd: mov rcx, r10
    rcx = v4631;

    // 0x1419e4904: mov rbx, r10
    rbx = v4631;

    // 0x1419e4936: add r14, rax
    r14 = v4292;

    // 0x1419e4966: mov r10, rax
    r10 = v4292;

    // 0x1419e4969: xor r10, r9
    r10 = v4763;

    // 0x1419e4970: mov rcx, r10
    rcx = v4774;

    // 0x1419e4977: mov r14, r10
    r14 = v4774;

    // 0x1419e49b0: mov r11, qword ptr [rbp - 0x58]
    r11 = v3242;

    // 0x1419e49b4: mov rdi, r11
    rdi = v4855;

    // 0x1419e49b7: xor rdi, r10
    rdi = v4853;

    // 0x1419e49be: mov rcx, rdi
    rcx = v4866;

    // 0x1419e49c5: mov r9, rdi
    r9 = v4866;

    // 0x1419e49dc: mov r14, r11
    r14 = v4855;

    // 0x1419e49df: xor r14, rbx
    r14 = v4902;

    // 0x1419e49e6: mov rcx, r14
    rcx = v4913;

    // 0x1419e49ed: mov rdi, r14
    rdi = v4913;

    // 0x1419e4a0f: mov rbx, r11
    rbx = v4855;

    // 0x1419e4a12: xor rbx, r10
    rbx = v4964;

    // 0x1419e4a19: mov rcx, rbx
    rcx = v4975;

    // 0x1419e4a20: mov r14, rbx
    r14 = v4975;

    // 0x1419e4a52: mov r15, r12
    r15 = v2796;

    // 0x1419e4a70: sub r9, rdx
    r9 = v5079;

    // 0x1419e4a7d: mov r10, r11
    r10 = v4855;

    // 0x1419e4a80: xor r10, r8
    r10 = v4547;

    // 0x1419e4a87: mov rcx, r10
    rcx = v5111;

    // 0x1419e4a8e: mov r14, r10
    r14 = v5111;

    // 0x1419e4ace: xor r11, rsi
    r11 = v5199;

    // 0x1419e4ad5: mov rcx, r11
    rcx = v5208;

    // 0x1419e4adc: mov r10, r11
    r10 = v5208;

    // 0x1419e4af7: add r9, rdx
    r9 = v5040;

    // 0x1419e4afa: mov rcx, r10
    rcx = v5248;

    // 0x1419e4afd: sub rcx, r9
    rcx = v5274;

    // 0x1419e4b17: mov r10, qword ptr [rbp - 0x50]
    r10 = v3307;

    // 0x1419e4b1b: mov rdi, r10
    rdi = v5296;

    // 0x1419e4b1e: xor rdi, rdx
    rdi = t1;

    // 0x1419e4b21: imul rdi, rdx
    rdi = t2;

    // 0x1419e4b25: mov rcx, rdi
    rcx = v5307;

    // 0x1419e4b28: shr rcx, 0x3c
    rcx = t3;

    // 0x1419e4b2c: mov rsi, rdi
    rsi = v5307;

    // 0x1419e4b2f: shr rsi, 0x20
    rsi = t4;

    // 0x1419e4b33: shr rsi, cl
    rsi = t5;

    // 0x1419e4b3a: add r14, r9
    r14 = v5266;

    // 0x1419e4b3d: xor rsi, rdi
    rsi = t6;

    // 0x1419e4b40: imul rsi, rdx
    rsi = t7;

    // 0x1419e4b4e: mov r8, r10
    r8 = v5296;

    // 0x1419e4b51: mov rax, r10
    rax = v5296;

    // 0x1419e4b54: xor r8, rdi
    r8 = t8;

    // 0x1419e4b57: imul r8, rdi
    r8 = t9;

    // 0x1419e4b5b: mov rcx, r8
    rcx = v5372;

    // 0x1419e4b5e: shr rcx, 0x3c
    rcx = t10;

    // 0x1419e4b62: mov rdx, r8
    rdx = v5372;

    // 0x1419e4b65: shr rdx, 0x20
    rdx = t11;

    // 0x1419e4b69: shr rdx, cl
    rdx = t12;

    // 0x1419e4b6c: xor rdx, r8
    rdx = t13;

    // 0x1419e4b6f: imul rdx, rdi
    rdx = t14;

    // 0x1419e4b87: sub r12, r14
    r12 = v5432;

    // 0x1419e4b95: xor rsi, rdx
    rsi = t15;

    // 0x1419e4ba2: xor rdi, rsi
    rdi = t16;

    // 0x1419e4bb3: mov r8, r10
    r8 = v5296;

    // 0x1419e4bb6: xor r8, rsi
    r8 = t17;

    // 0x1419e4bb9: imul r8, rsi
    r8 = t18;

    // 0x1419e4bbd: mov rcx, r8
    rcx = v5490;

    // 0x1419e4bc0: shr rcx, 0x3c
    rcx = t19;

    // 0x1419e4bc4: mov r10, r8
    r10 = v5490;

    // 0x1419e4bc7: shr r10, 0x20
    r10 = t20;

    // 0x1419e4bcb: shr r10, cl
    r10 = t21;

    // 0x1419e4bce: xor r10, r8
    r10 = t22;

    // 0x1419e4bd1: imul r10, rsi
    r10 = t23;

    // 0x1419e4bd5: xor r10, rdx
    r10 = t24;

    // 0x1419e4be2: xor rcx, r10
    rcx = t25;

    // 0x1419e4be9: or rcx, rdi
    rcx = t26;

    // 0x1419e4bec: sete bl
    rbx = t27;

    // 0x1419e4bf9: mov r10, rax
    r10 = v5363;

    // 0x1419e4bfc: mov rdi, rax
    rdi = v5363;

    // 0x1419e4bff: xor rdi, rsi
    rdi = t28;

    // 0x1419e4c02: imul rdi, rsi
    rdi = t29;

    // 0x1419e4c06: mov rcx, rdi
    rcx = v5572;

    // 0x1419e4c09: shr rcx, 0x3c
    rcx = t30;

    // 0x1419e4c0d: mov r8, rdi
    r8 = v5572;

    // 0x1419e4c10: shr r8, 0x20
    r8 = t31;

    // 0x1419e4c14: shr r8, cl
    r8 = t32;

    // 0x1419e4c1a: xor r8, rdi
    r8 = t33;

    // 0x1419e4c1d: imul r8, rsi
    r8 = t34;

    // 0x1419e4c21: xor r8, rdx
    r8 = t35;

    // 0x1419e4c36: sete cl
    rcx = t36;

    // 0x1419e4c42: mov r9, rcx
    r9 = v5646;

    // 0x1419e4c53: mov rsi, r10
    rsi = v5561;

    // 0x1419e4c56: xor rsi, rax
    rsi = t37;

    // 0x1419e4c59: imul rsi, rax
    rsi = t38;

    // 0x1419e4c5d: mov rcx, rsi
    rcx = v5677;

    // 0x1419e4c60: shr rcx, 0x3c
    rcx = t39;

    // 0x1419e4c64: mov rdi, rsi
    rdi = v5677;

    // 0x1419e4c67: shr rdi, 0x20
    rdi = t40;

    // 0x1419e4c6b: shr rdi, cl
    rdi = t41;

    // 0x1419e4c6e: xor rdi, rsi
    rdi = t42;

    // 0x1419e4c71: imul rdi, rax
    rdi = t43;

    // 0x1419e4c75: xor rdi, rdx
    rdi = t44;

    // 0x1419e4c7f: mov rax, rdi
    rax = v5717;

    // 0x1419e4c82: sub rax, r14
    rax = v5735;

    // 0x1419e4c85: sub rax, r12
    rax = v5737;

    // 0x1419e4c92: add r8, rax
    r8 = t45;

    // 0x1419e4c9f: mov r10, qword ptr [rbp - 0x78]
    r10 = v3320;

    // 0x1419e4ca3: mov rsi, r10
    rsi = v5765;

    // 0x1419e4ca6: xor rsi, rax
    rsi = t46;

    // 0x1419e4ca9: imul rsi, rax
    rsi = t47;

    // 0x1419e4cad: mov rcx, rsi
    rcx = v5776;

    // 0x1419e4cb0: shr rcx, 0x3c
    rcx = t48;

    // 0x1419e4cb4: mov rdx, rsi
    rdx = v5776;

    // 0x1419e4cb7: shr rdx, 0x20
    rdx = t49;

    // 0x1419e4cbb: shr rdx, cl
    rdx = t50;

    // 0x1419e4cbe: xor rdx, rsi
    rdx = t51;

    // 0x1419e4ccb: mov rdi, r10
    rdi = v5765;

    // 0x1419e4cce: mov r11, r10
    r11 = v5765;

    // 0x1419e4cd1: xor rdi, rsi
    rdi = t52;

    // 0x1419e4cd4: imul rdi, rsi
    rdi = t53;

    // 0x1419e4cd8: mov rcx, rdi
    rcx = v5825;

    // 0x1419e4cdb: shr rcx, 0x3c
    rcx = t54;

    // 0x1419e4cdf: mov r10, rdi
    r10 = v5825;

    // 0x1419e4ce2: shr r10, 0x20
    r10 = t55;

    // 0x1419e4ce6: shr r10, cl
    r10 = t56;

    // 0x1419e4ce9: imul rdx, rax
    rdx = t57;

    // 0x1419e4ced: xor r10, rdi
    r10 = t58;

    // 0x1419e4cf0: imul r10, rsi
    r10 = t59;

    // 0x1419e4cfb: mov r15, qword ptr [rbp - 0x38]
    r15 = v2968;

    // 0x1419e4d06: add rsi, r14
    rsi = v5340;

    // 0x1419e4d13: sub rdi, rsi
    rdi = v5894;

    // 0x1419e4d21: xor r10, rdx
    r10 = t60;

    // 0x1419e4d31: sete r9b
    r9 = t61;

    // 0x1419e4d43: mov r10, r11
    r10 = v5816;

    // 0x1419e4d46: xor r10, rax
    r10 = t62;

    // 0x1419e4d49: imul r10, rax
    r10 = t63;

    // 0x1419e4d4d: mov rcx, r10
    rcx = v5955;

    // 0x1419e4d50: shr rcx, 0x3c
    rcx = t64;

    // 0x1419e4d54: mov rbx, r10
    rbx = v5955;

    // 0x1419e4d57: shr rbx, 0x20
    rbx = t65;

    // 0x1419e4d5b: shr rbx, cl
    rbx = t66;

    // 0x1419e4d5e: xor rbx, r10
    rbx = t67;

    // 0x1419e4d61: imul rbx, rax
    rbx = t68;

    // 0x1419e4d65: xor rbx, rdx
    rbx = t69;

    // 0x1419e4d77: sete al
    rax = t70;

    // 0x1419e4d7a: mov r13, rax
    r13 = v6019;

    // 0x1419e4d8e: mov rbx, r11
    rbx = v5816;

    // 0x1419e4d91: xor rbx, rax
    rbx = t71;

    // 0x1419e4d94: imul rbx, rax
    rbx = t72;

    // 0x1419e4d98: mov rcx, rbx
    rcx = v6045;

    // 0x1419e4d9b: shr rcx, 0x3c
    rcx = t73;

    // 0x1419e4d9f: mov r10, rbx
    r10 = v6045;

    // 0x1419e4da2: shr r10, 0x20
    r10 = t74;

    // 0x1419e4da6: shr r10, cl
    r10 = t75;

    // 0x1419e4da9: xor r10, rbx
    r10 = t76;

    // 0x1419e4dac: imul r10, rax
    r10 = t77;

    // 0x1419e4db0: mov ebx, r9d
    rbx = t78;

    // 0x1419e4db3: and bl, r13b
    rbx = t79;

    // 0x1419e4db6: and bl, r15b
    rbx = t80;

    // 0x1419e4db9: xor r10, rdx
    r10 = t81;

    // 0x1419e4dcc: sete r15b
    r15 = t82;

    // 0x1419e4dda: mov rax, r11
    rax = v5816;

    // 0x1419e4ddd: xor rax, r10
    rax = t83;

    // 0x1419e4de0: imul rax, r10
    rax = t84;

    // 0x1419e4de4: mov rcx, rax
    rcx = v6139;

    // 0x1419e4de7: shr rcx, 0x3c
    rcx = t85;

    // 0x1419e4deb: mov r13, rax
    r13 = v6139;

    // 0x1419e4dee: shr r13, 0x20
    r13 = t86;

    // 0x1419e4df2: shr r13, cl
    r13 = t87;

    // 0x1419e4dff: mov r9, qword ptr [rbp - 0x18]
    r9 = v4393;

    // 0x1419e4e03: mov r11, qword ptr [rbp - 0x10]
    r11 = v4700;

    // 0x1419e4e0b: xor r13, rax
    r13 = t88;

    // 0x1419e4e0e: imul r13, r10
    r13 = t89;

    // 0x1419e4e12: xor r13, rdx
    r13 = t90;

    // 0x1419e4e15: sub r13, r14
    r13 = v6196;

    // 0x1419e4e18: sub r13, r12
    r13 = v6203;

    // 0x1419e4e1b: sub r13, r8
    r13 = v6211;

    // 0x1419e4e1e: sub r13, rdi
    r13 = v6219;

    // 0x1419e4e2b: add rax, r13
    rax = t91;

    // 0x1419e4e2e: add rsi, qword ptr [rbp - 0x90]
    rsi = v2953;

    // 0x1419e4e35: add rsi, rdi
    rsi = v6245;

    // 0x1419e4e4f: mov r10, rdx
    r10 = v6273;

    // 0x1419e4e56: add rcx, rax
    rcx = v6263;

    // 0x1419e4e59: mov r8, rcx
    r8 = v6297;

    // 0x1419e4e6a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3125;

    // 0x1419e4e6e: imul rax, rdx
    rax = t92;

    // 0x1419e4e72: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3268;

    // 0x1419e4e76: sub rdx, rsi
    rdx = t93;

    // 0x1419e4e79: mov r9, qword ptr [rbp - 0x60]
    r9 = v5181;

    // 0x1419e4e7d: or r9, qword ptr [rbp - 0x70]
    r9 = v5061;

    // 0x1419e4e81: mov rcx, r9
    rcx = v6338;

    // 0x1419e4e84: or rcx, qword ptr [rbp - 0x68]
    rcx = v4835;

    // 0x1419e4e96: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2796;

    // 0x1419e4eaa: mov r11, qword ptr [rbp - 0x28]
    r11 = v5442;

    // 0x1419e4eae: or r11, qword ptr [rbp - 0x40]
    r11 = v5646;

    // 0x1419e4eb2: add rcx, rsi
    rcx = v6326;

    // 0x1419e4eb5: sub rax, rcx
    rax = t94;

    // 0x1419e4ec0: xor rdi, rsi
    rdi = t95;

    // 0x1419e4ec3: sub rdi, rcx
    rdi = t96;

    // 0x1419e4ec6: sub rdi, rax
    rdi = v6426;

    // 0x1419e4ec9: add rax, rcx
    rax = v6388;

    // 0x1419e4ecc: or r10, qword ptr [rbp - 0x48]
    r10 = v5904;

    // 0x1419e4ed4: mov r13, r10
    r13 = v6450;

    // 0x1419e4ed7: add rax, rdi
    rax = v6442;

    // 0x1419e4eda: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2794;

    // 0x1419e4ef5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3138;

    // 0x1419e4efc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4128;

    // 0x1419e4f03: sub rcx, rsi
    rcx = t97;

    // 0x1419e4f06: sub rcx, rax
    rcx = t98;

    // 0x1419e4f09: mov rdx, rcx
    rdx = v6516;

    // 0x1419e4f16: add rcx, rdx
    rcx = t99;

    // 0x1419e4f29: mov r10, r9
    r10 = v6338;

    // 0x1419e4f2c: or r10, r11
    r10 = v6381;

    // 0x1419e4f2f: mov rbx, r10
    rbx = v6556;

    // 0x1419e4f32: mov rsi, r13
    rsi = v6461;

    // 0x1419e4f39: or rbx, r13
    rbx = v6461;

    // 0x1419e4f40: add rdx, rcx
    rdx = v6546;

    // 0x1419e4f47: mov cl, byte ptr [rbp - 3]
    rcx = t100;

    // 0x1419e4f4a: or cl, byte ptr [rbp - 4]
    rcx = t101;

    // 0x1419e4f50: mov dl, byte ptr [rbp - 2]
    rdx = t102;

    // 0x1419e4f53: or dl, al
    rdx = t103;

    // 0x1419e4f55: or cl, dl
    rcx = t104;

    // 0x1419e4f57: mov edx, ecx
    rdx = t105;

    // 0x1419e4f5e: and cl, dl
    rcx = t106;

    // 0x1419e4f60: mov rax, qword ptr [rbp - 0xf8]
    rax = v3151;

    // 0x1419e4f67: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4010;

    // 0x1419e4f6e: sub rax, rdx
    rax = v6654;

    // 0x1419e4f71: movzx r14d, cl
    r14 = t107;

    // 0x1419e4f75: mov r13, r14
    r13 = v6668;

    // 0x1419e4f78: or r13, rsi
    r13 = v6670;

    // 0x1419e4f7b: imul rax, r13
    rax = t108;

    // 0x1419e4f7f: add rax, rdx
    rax = v6679;

    // 0x1419e4f86: mov rax, qword ptr [rbp - 0x100]
    rax = v3164;

    // 0x1419e4f8d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4140;

    // 0x1419e4f94: sub rax, rdx
    rax = v6702;

    // 0x1419e4f97: imul rax, r13
    rax = t109;

    // 0x1419e4f9b: add rax, rdx
    rax = v6714;

    // 0x1419e4fa2: mov r12, qword ptr [rbp - 0x108]
    r12 = v3177;

    // 0x1419e4fa9: mov rax, qword ptr [rbp - 0xd8]
    rax = v3946;

    // 0x1419e4fb0: sub r12, rax
    r12 = v6737;

    // 0x1419e4fb3: imul r12, r13
    r12 = t110;

    // 0x1419e4fb7: add r12, rax
    r12 = v6749;

    // 0x1419e4fc4: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3203;

    // 0x1419e4fcb: sub rdi, r11
    rdi = v6765;

    // 0x1419e4fd3: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3216;

    // 0x1419e4fda: sbb rsi, r8
    rsi = v6777;

    // 0x1419e4fdd: and r15b, byte ptr [rbp - 1]
    r15 = t111;

    // 0x1419e4fe1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2968;

    // 0x1419e4fec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6019;

    // 0x1419e4ff7: mov r15, qword ptr [rbp - 0x30]
    r15 = v2796;

    // 0x1419e5000: or r14, rcx
    r14 = v6668;

    // 0x1419e5003: mov rax, r14
    rax = v6832;

    // 0x1419e500d: or r14, rdx
    r14 = v6846;

    // 0x1419e5010: add rax, r11
    rax = v6763;

    // 0x1419e5016: mov r11, qword ptr [rbp - 0x88]
    r11 = v2794;

    // 0x1419e503f: mov r12, r15
    r12 = v6816;

    // 0x1419e5042: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3229;

    // 0x1419e5049: sub rdx, rax
    rdx = t112;

    // 0x1419e5056: add rcx, rdx
    rcx = t113;

    // 0x1419e506a: add rdx, rcx
    rdx = v6939;

    // 0x1419e508e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3320;

    // 0x1419e5092: add rbx, rax
    rbx = t114;

    // 0x1419e5095: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3242;

    // 0x1419e5099: add rax, rdx
    rax = v6983;

    // 0x1419e509c: mov r8, qword ptr [rbp - 0x140]
    r8 = v3031;

    // 0x1419e50a6: mov edi, dword ptr [rbp - 0x80]
    rdi = t115;

    // 0x1419e50a9: sub rdi, r8
    rdi = t116;

    // 0x1419e50bd: sub rdi, r9
    rdi = v7024;

    // 0x1419e50c0: add rdi, r8
    rdi = t117;

    // 0x1419e50c3: sub rdx, r9
    rdx = v7034;

    // 0x1419e50c6: add r9, qword ptr [rbp - 0x158]
    r9 = v3087;

    // 0x1419e50cd: mov r15, qword ptr [rbp - 0x28]
    r15 = v6381;

    // 0x1419e50d5: sub rdx, rdi
    rdx = v7062;

    // 0x1419e50d8: add r9, rdi
    r9 = v7070;

    // 0x1419e50db: mov r8, qword ptr [rbp - 0x20]
    r8 = v6461;

    // 0x1419e50e3: add r9, rdx
    r9 = v7092;

    // 0x1419e50ed: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3255;

    // 0x1419e50f4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4074;

    // 0x1419e50fb: sub rdx, rsi
    rdx = v7125;

    // 0x1419e50fe: imul rdx, r13
    rdx = t118;

    // 0x1419e5102: add rdx, rsi
    rdx = v7137;

    // 0x1419e510c: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3281;

    // 0x1419e5113: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3818;

    // 0x1419e511a: sub rdi, rsi
    rdi = t119;

    // 0x1419e512b: imul rdx, rsi
    rdx = t120;

    // 0x1419e512f: add rsi, rdi
    rsi = v7160;

    // 0x1419e5132: sub rdx, rdi
    rdx = v7178;

    // 0x1419e5139: mov rdi, r8
    rdi = v7100;

    // 0x1419e513c: add rdx, rsi
    rdx = v7182;

    // 0x1419e5146: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3294;

    // 0x1419e514d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3754;

    // 0x1419e5154: sub rdx, rsi
    rdx = v7223;

    // 0x1419e5157: imul rdx, r13
    rdx = t121;

    // 0x1419e515b: add rdx, rsi
    rdx = v7235;

    // 0x1419e5165: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3307;

    // 0x1419e5169: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3882;

    // 0x1419e5170: sub rdx, rsi
    rdx = v7258;

    // 0x1419e5173: imul rdx, r13
    rdx = t122;

    // 0x1419e5177: add rdx, rsi
    rdx = v7270;

    // 0x1419e5181: mov r8, qword ptr [rbp - 0x68]
    r8 = v4835;

    // 0x1419e5185: or r10, r8
    r10 = v7293;

    // 0x1419e518c: sub rax, r10
    rax = v7003;

    // 0x1419e5193: add r10, rcx
    r10 = v6974;

    // 0x1419e51a3: add rcx, rax
    rcx = v7328;

    // 0x1419e51b7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4719;

    // 0x1419e51c1: mov r9, qword ptr [rbp - 0x70]
    r9 = v5061;

    // 0x1419e51c9: add rax, rcx
    rax = v7357;

    // 0x1419e51cc: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5248;

    // 0x1419e51e3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5181;

    // 0x1419e51eb: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4292;

    // 0x1419e51f5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2953;

    // 0x1419e51fc: sub rdi, rcx
    rdi = v7409;

    // 0x1419e5212: add rax, rcx
    rax = v7445;

    // 0x1419e5226: add rcx, rdx
    rcx = v7463;

    // 0x1419e525b: add rax, qword ptr [rbp - 0xa0]
    rax = t123;

    // 0x1419e5267: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3190;

    // 0x1419e527e: add rcx, rax
    rcx = v7550;

    // 0x1419e52ae: add rcx, rdx
    rcx = v7589;

    // 0x1419e52b5: sub rdx, rcx
    rdx = v7585;

    // 0x1419e52c2: add rsi, rdx
    rsi = v7611;

    // 0x1419e52c9: sub rdx, rsi
    rdx = v7603;

    // 0x1419e52d6: add rdi, rdx
    rdi = v7633;

    // 0x1419e52dd: sub rdx, rdi
    rdx = v7625;

    // 0x1419e52ea: add r8, rdx
    r8 = v7655;

    // 0x1419e52f2: sub rdx, r8
    rdx = v7647;

    // 0x1419e52ff: add r9, rdx
    r9 = v7677;

    // 0x1419e5307: add rax, r10
    rax = v7538;

    // 0x1419e530a: add rax, rcx
    rax = v7691;

    // 0x1419e530d: add rax, rsi
    rax = v7699;

    // 0x1419e5310: add rax, rdi
    rax = v7707;

    // 0x1419e5313: add rax, r8
    rax = v7715;

    // 0x1419e5316: add rax, r9
    rax = v7723;

    // 0x1419e532a: mov r12, r11
    r12 = v6873;

    // 0x1419e5334: pop rbp
    rbp = v2057;

    // 0x1403c4ee5: mov rsp, r12
    rsp = v7757;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6463;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6589;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6683;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6718;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6753;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6953;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7106;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7141;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7204;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7239;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7274;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7336;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c4ef5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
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
    *(uint8_t*)0x7fff001fee77 = t131;
    *(uint8_t*)0x7fff001fee76 = t132;
    *(uint8_t*)0x7fff001fee75 = t133;
    *(uint8_t*)0x7fff001fee74 = t134;
    *(uint8_t*)0x7fff001fee73 = t135;
    *(uint8_t*)0x7fff001fee72 = t136;
    *(uint8_t*)0x7fff001fee71 = t137;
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
    *(uint8_t*)0x7fff001fee97 = t138;
    *(uint8_t*)0x7fff001fee96 = t139;
    *(uint8_t*)0x7fff001fee95 = t140;
    *(uint8_t*)0x7fff001fee94 = t141;
    *(uint8_t*)0x7fff001fee93 = t142;
    *(uint8_t*)0x7fff001fee92 = t143;
    *(uint8_t*)0x7fff001fee91 = t144;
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
    *(uint8_t*)0x7fff001feecf = t145;
    *(uint8_t*)0x7fff001feece = t146;
    *(uint8_t*)0x7fff001feecd = t147;
    *(uint8_t*)0x7fff001feecc = t148;
    *(uint8_t*)0x7fff001feecb = t149;
    *(uint8_t*)0x7fff001feeca = t150;
    *(uint8_t*)0x7fff001feec9 = t151;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t159;
    *(uint8_t*)0x7fff001fef2e = t160;
    *(uint8_t*)0x7fff001fef2d = t161;
    *(uint8_t*)0x7fff001fef2c = t162;
    *(uint8_t*)0x7fff001fef2b = t163;
    *(uint8_t*)0x7fff001fef2a = t164;
    *(uint8_t*)0x7fff001fef29 = t165;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t166;
    *(uint8_t*)0x7fff001fef3e = t167;
    *(uint8_t*)0x7fff001fef3d = t168;
    *(uint8_t*)0x7fff001fef3c = t169;
    *(uint8_t*)0x7fff001fef3b = t170;
    *(uint8_t*)0x7fff001fef3a = t171;
    *(uint8_t*)0x7fff001fef39 = t172;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t173;
    *(uint8_t*)0x7fff001fef46 = t174;
    *(uint8_t*)0x7fff001fef45 = t175;
    *(uint8_t*)0x7fff001fef44 = t176;
    *(uint8_t*)0x7fff001fef43 = t177;
    *(uint8_t*)0x7fff001fef42 = t178;
    *(uint8_t*)0x7fff001fef41 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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
    *(uint8_t*)0x7fff001fef97 = t187;
    *(uint8_t*)0x7fff001fef96 = t188;
    *(uint8_t*)0x7fff001fef95 = t189;
    *(uint8_t*)0x7fff001fef94 = t190;
    *(uint8_t*)0x7fff001fef93 = t191;
    *(uint8_t*)0x7fff001fef92 = t192;
    *(uint8_t*)0x7fff001fef91 = t193;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t194;
    *(uint8_t*)0x7fff001fef9e = t195;
    *(uint8_t*)0x7fff001fef9d = t196;
    *(uint8_t*)0x7fff001fef9c = t197;
    *(uint8_t*)0x7fff001fef9b = t198;
    *(uint8_t*)0x7fff001fef9a = t199;
    *(uint8_t*)0x7fff001fef99 = t200;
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
    *(uint8_t*)0x7fff001fefb7 = t201;
    *(uint8_t*)0x7fff001fefb6 = t202;
    *(uint8_t*)0x7fff001fefb5 = t203;
    *(uint8_t*)0x7fff001fefb4 = t204;
    *(uint8_t*)0x7fff001fefb3 = t205;
    *(uint8_t*)0x7fff001fefb2 = t206;
    *(uint8_t*)0x7fff001fefb1 = t207;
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

    // 0x140444d48: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b61b73: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b61b84: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419e424b: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419e4282: cmp r12, rax
    *(bytes<0>*)<sym> = 0xffc9e1ea74a3f8be;

    // 0x1419e42b7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdfbf7848972e88a1;

    // 0x1419e42bd: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1419e42cd: cmp r12, r9
    *(bytes<0>*)<sym> = 0xdfbf7848972e88a2;

    // 0x1419e4304: cmp r12, r9
    *(bytes<0>*)<sym> = 0x20d851137912435e;

    // 0x1419e430a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xd1;
    *(uint8_t*)0x7fff001feda6 = 0xd7;
    *(uint8_t*)0x7fff001feda5 = 0xc5;
    *(uint8_t*)0x7fff001feda4 = 0x2f;
    *(uint8_t*)0x7fff001feda3 = 0x79;
    *(uint8_t*)0x7fff001feda2 = 0xa1;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2953;

    // 0x1419e4358: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x90;
    *(uint8_t*)0x7fff001fecf6 = 0xa1;
    *(uint8_t*)0x7fff001fecf5 = 0x66;
    *(uint8_t*)0x7fff001fecf4 = 0x8f;
    *(uint8_t*)0x7fff001fecf3 = 0xb7;
    *(uint8_t*)0x7fff001fecf2 = 0x80;
    *(uint8_t*)0x7fff001fecf1 = 0xb;
    *(uint64_t*)0x7fff001fecf0 = v3031;

    // 0x1419e437d: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v3087;

    // 0x1419e4387: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1419e4392: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t208;
    *(uint8_t*)0x7fff001fee16 = t209;
    *(uint8_t*)0x7fff001fee15 = t210;
    *(uint8_t*)0x7fff001fee14 = t211;
    *(uint8_t*)0x7fff001fee13 = t212;
    *(uint8_t*)0x7fff001fee12 = t213;
    *(uint8_t*)0x7fff001fee11 = t214;
    *(uint64_t*)0x7fff001fee10 = v3125;

    // 0x1419e439a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t215;
    *(uint8_t*)0x7fff001fed4e = t216;
    *(uint8_t*)0x7fff001fed4d = t217;
    *(uint8_t*)0x7fff001fed4c = t218;
    *(uint8_t*)0x7fff001fed4b = t219;
    *(uint8_t*)0x7fff001fed4a = t220;
    *(uint8_t*)0x7fff001fed49 = t221;
    *(uint64_t*)0x7fff001fed48 = v3138;

    // 0x1419e43a5: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3151;

    // 0x1419e43b0: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t222;
    *(uint8_t*)0x7fff001fed36 = t223;
    *(uint8_t*)0x7fff001fed35 = t224;
    *(uint8_t*)0x7fff001fed34 = t225;
    *(uint8_t*)0x7fff001fed33 = t226;
    *(uint8_t*)0x7fff001fed32 = t227;
    *(uint8_t*)0x7fff001fed31 = t228;
    *(uint64_t*)0x7fff001fed30 = v3164;

    // 0x1419e43be: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t229;
    *(uint8_t*)0x7fff001fed2e = t230;
    *(uint8_t*)0x7fff001fed2d = t231;
    *(uint8_t*)0x7fff001fed2c = t232;
    *(uint8_t*)0x7fff001fed2b = t233;
    *(uint8_t*)0x7fff001fed2a = t234;
    *(uint8_t*)0x7fff001fed29 = t235;
    *(uint64_t*)0x7fff001fed28 = v3177;

    // 0x1419e43cc: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3190;

    // 0x1419e43da: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3203;

    // 0x1419e43e8: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3216;

    // 0x1419e43f6: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t236;
    *(uint8_t*)0x7fff001fecfe = t237;
    *(uint8_t*)0x7fff001fecfd = t238;
    *(uint8_t*)0x7fff001fecfc = t239;
    *(uint8_t*)0x7fff001fecfb = t240;
    *(uint8_t*)0x7fff001fecfa = t241;
    *(uint8_t*)0x7fff001fecf9 = t242;
    *(uint64_t*)0x7fff001fecf8 = v3229;

    // 0x1419e4404: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3242;

    // 0x1419e440f: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t243;
    *(uint8_t*)0x7fff001fecee = t244;
    *(uint8_t*)0x7fff001feced = t245;
    *(uint8_t*)0x7fff001fecec = t246;
    *(uint8_t*)0x7fff001feceb = t247;
    *(uint8_t*)0x7fff001fecea = t248;
    *(uint8_t*)0x7fff001fece9 = t249;
    *(uint64_t*)0x7fff001fece8 = v3255;

    // 0x1419e441d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t250;
    *(uint8_t*)0x7fff001fedb6 = t251;
    *(uint8_t*)0x7fff001fedb5 = t252;
    *(uint8_t*)0x7fff001fedb4 = t253;
    *(uint8_t*)0x7fff001fedb3 = t254;
    *(uint8_t*)0x7fff001fedb2 = t255;
    *(uint8_t*)0x7fff001fedb1 = t256;
    *(uint64_t*)0x7fff001fedb0 = v3268;

    // 0x1419e4428: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t257;
    *(uint8_t*)0x7fff001fece6 = t258;
    *(uint8_t*)0x7fff001fece5 = t259;
    *(uint8_t*)0x7fff001fece4 = t260;
    *(uint8_t*)0x7fff001fece3 = t261;
    *(uint8_t*)0x7fff001fece2 = t262;
    *(uint8_t*)0x7fff001fece1 = t263;
    *(uint64_t*)0x7fff001fece0 = v3281;

    // 0x1419e4436: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t264;
    *(uint8_t*)0x7fff001fecd6 = t265;
    *(uint8_t*)0x7fff001fecd5 = t266;
    *(uint8_t*)0x7fff001fecd4 = t267;
    *(uint8_t*)0x7fff001fecd3 = t268;
    *(uint8_t*)0x7fff001fecd2 = t269;
    *(uint8_t*)0x7fff001fecd1 = t270;
    *(uint64_t*)0x7fff001fecd0 = v3294;

    // 0x1419e4444: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t271;
    *(uint8_t*)0x7fff001fede6 = t272;
    *(uint8_t*)0x7fff001fede5 = t273;
    *(uint8_t*)0x7fff001fede4 = t274;
    *(uint8_t*)0x7fff001fede3 = t275;
    *(uint8_t*)0x7fff001fede2 = t276;
    *(uint8_t*)0x7fff001fede1 = t277;
    *(uint64_t*)0x7fff001fede0 = v3307;

    // 0x1419e444f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t278;
    *(uint8_t*)0x7fff001fedbe = t279;
    *(uint8_t*)0x7fff001fedbd = t280;
    *(uint8_t*)0x7fff001fedbc = t281;
    *(uint8_t*)0x7fff001fedbb = t282;
    *(uint8_t*)0x7fff001fedba = t283;
    *(uint8_t*)0x7fff001fedb9 = t284;
    *(uint64_t*)0x7fff001fedb8 = v3320;

    // 0x1419e445d: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3106;

    // 0x1419e4495: movups xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x1419e44dc: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x2;
    *(uint32_t*)0x7fff001ff048 = 0x2;

    // 0x1419e4523: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint32_t*)0x7fff001ff040 = 0x0;

    // 0x1419e456a: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x1419e45e5: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3754;

    // 0x1419e4624: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3818;

    // 0x1419e4663: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3882;

    // 0x1419e46a2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3946;

    // 0x1419e46e1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4010;

    // 0x1419e4720: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4074;

    // 0x1419e4762: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4140;

    // 0x1419e47b3: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v4128;

    // 0x1419e482d: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2968;

    // 0x1419e4834: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4393;

    // 0x1419e48bc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4292;

    // 0x1419e4939: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4700;

    // 0x1419e4940: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xf0;
    *(uint8_t*)0x7fff001fed6e = 0xa5;
    *(uint8_t*)0x7fff001fed6d = 0xcb;
    *(uint8_t*)0x7fff001fed6c = 0x17;
    *(uint8_t*)0x7fff001fed6b = 0xe9;
    *(uint8_t*)0x7fff001fed6a = 0xeb;
    *(uint8_t*)0x7fff001fed69 = 0xa7;
    *(uint64_t*)0x7fff001fed68 = v4719;

    // 0x1419e4995: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x407c221b5c55076;

    // 0x1419e49a2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4835;

    // 0x1419e4a5a: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0xbe;

    // 0x1419e4a62: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5061;

    // 0x1419e4aaf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2a843b9b9f647773;

    // 0x1419e4ac0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5181;

    // 0x1419e4af0: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x1d;
    *(uint8_t*)0x7fff001fed8e = 0xb4;
    *(uint8_t*)0x7fff001fed8d = 0x8c;
    *(uint8_t*)0x7fff001fed8c = 0xc5;
    *(uint8_t*)0x7fff001fed8b = 0x7b;
    *(uint8_t*)0x7fff001fed8a = 0x5;
    *(uint8_t*)0x7fff001fed89 = 0x1c;
    *(uint64_t*)0x7fff001fed88 = v5248;

    // 0x1419e4b76: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x6;
    *(uint8_t*)0x7fff001fee06 = 0xd1;
    *(uint8_t*)0x7fff001fee05 = 0xb8;
    *(uint8_t*)0x7fff001fee04 = 0x7a;
    *(uint8_t*)0x7fff001fee03 = 0x13;
    *(uint8_t*)0x7fff001fee02 = 0xa5;
    *(uint8_t*)0x7fff001fee01 = 0xae;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x1419e4b8d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5442;

    // 0x1419e4ba5: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t285;
    *(uint8_t*)0x7fff001fee2c = t285;

    // 0x1419e4be5: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t286;
    *(uint8_t*)0x7fff001fee2d = t286;

    // 0x1419e4c2e: cmp r8, rax
    *(bytes<0>*)<sym> = t287;

    // 0x1419e4c39: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t288;
    *(uint8_t*)0x7fff001fee2e = t288;

    // 0x1419e4c45: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5646;

    // 0x1419e4c78: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t289;
    *(uint8_t*)0x7fff001fed96 = t290;
    *(uint8_t*)0x7fff001fed95 = t291;
    *(uint8_t*)0x7fff001fed94 = t292;
    *(uint8_t*)0x7fff001fed93 = t293;
    *(uint8_t*)0x7fff001fed92 = t294;
    *(uint8_t*)0x7fff001fed91 = t295;
    *(uint64_t*)0x7fff001fed90 = v5717;

    // 0x1419e4d19: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5904;

    // 0x1419e4d2e: cmp r10, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x1419e4d35: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t297;
    *(uint8_t*)0x7fff001fee2f = t297;

    // 0x1419e4d74: cmp rbx, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x1419e4d7d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6019;

    // 0x1419e4db0: mov ebx, r9d
    *(bytes<0>*)<sym> = t299;

    // 0x1419e4dc9: cmp r10, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x1419e4e07: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6172;

    // 0x1419e4e52: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6273;

    // 0x1419e4e5c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xda;
    *(uint8_t*)0x7fff001fee1e = 0x45;
    *(uint8_t*)0x7fff001fee1d = 0xbc;
    *(uint8_t*)0x7fff001fee1c = 0xda;
    *(uint8_t*)0x7fff001fee1b = 0xb4;
    *(uint8_t*)0x7fff001fee1a = 0x37;
    *(uint8_t*)0x7fff001fee19 = 0x76;
    *(uint64_t*)0x7fff001fee18 = v6297;

    // 0x1419e4ebc: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6381;

    // 0x1419e4ee1: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = 0xda;
    *(uint8_t*)0x7fff001fee46 = 0x45;
    *(uint8_t*)0x7fff001fee45 = 0xbc;
    *(uint8_t*)0x7fff001fee44 = 0xda;
    *(uint8_t*)0x7fff001fee43 = 0xb4;
    *(uint8_t*)0x7fff001fee42 = 0x37;
    *(uint8_t*)0x7fff001fee41 = 0x76;
    *(uint64_t*)0x7fff001fee40 = v6305;

    // 0x1419e4ee4: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
    *(uint64_t*)0x7fff001fee48 = v6463;

    // 0x1419e4f35: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6461;

    // 0x1419e4f43: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v6589;

    // 0x1419e4f57: mov edx, ecx
    *(bytes<0>*)<sym> = t308;

    // 0x1419e4f71: movzx r14d, cl
    *(bytes<0>*)<sym> = t309;
    *(bytes<0>*)<sym> = t310;

    // 0x1419e4f82: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t311;
    *(uint8_t*)0x7fff001fee8e = t312;
    *(uint8_t*)0x7fff001fee8d = t313;
    *(uint8_t*)0x7fff001fee8c = t314;
    *(uint8_t*)0x7fff001fee8b = t315;
    *(uint8_t*)0x7fff001fee8a = t316;
    *(uint8_t*)0x7fff001fee89 = t317;
    *(uint64_t*)0x7fff001fee88 = v6683;

    // 0x1419e4f9e: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
    *(uint64_t*)0x7fff001fee90 = v6718;

    // 0x1419e501d: mov qword ptr [r11 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
    *(uint64_t*)0x7fff001feec8 = v6753;

    // 0x1419e5024: mov qword ptr [r11 + 0xe0], r14
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6865;

    // 0x1419e502b: mov qword ptr [r11 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6857;

    // 0x1419e506d: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6953;

    // 0x1419e50a6: mov edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t332;

    // 0x1419e50e6: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v7106;

    // 0x1419e5105: mov qword ptr [r11 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t333;
    *(uint8_t*)0x7fff001fef3e = t334;
    *(uint8_t*)0x7fff001fef3d = t335;
    *(uint8_t*)0x7fff001fef3c = t336;
    *(uint8_t*)0x7fff001fef3b = t337;
    *(uint8_t*)0x7fff001fef3a = t338;
    *(uint8_t*)0x7fff001fef39 = t339;
    *(uint64_t*)0x7fff001fef38 = v7141;

    // 0x1419e513f: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t340;
    *(uint8_t*)0x7fff001fef66 = t341;
    *(uint8_t*)0x7fff001fef65 = t342;
    *(uint8_t*)0x7fff001fef64 = t343;
    *(uint8_t*)0x7fff001fef63 = t344;
    *(uint8_t*)0x7fff001fef62 = t345;
    *(uint8_t*)0x7fff001fef61 = t346;
    *(uint64_t*)0x7fff001fef60 = v7204;

    // 0x1419e515e: mov qword ptr [r11 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t347;
    *(uint8_t*)0x7fff001fef96 = t348;
    *(uint8_t*)0x7fff001fef95 = t349;
    *(uint8_t*)0x7fff001fef94 = t350;
    *(uint8_t*)0x7fff001fef93 = t351;
    *(uint8_t*)0x7fff001fef92 = t352;
    *(uint8_t*)0x7fff001fef91 = t353;
    *(uint64_t*)0x7fff001fef90 = v7239;

    // 0x1419e517a: mov qword ptr [r11 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t354;
    *(uint8_t*)0x7fff001fef9e = t355;
    *(uint8_t*)0x7fff001fef9d = t356;
    *(uint8_t*)0x7fff001fef9c = t357;
    *(uint8_t*)0x7fff001fef9b = t358;
    *(uint8_t*)0x7fff001fef9a = t359;
    *(uint8_t*)0x7fff001fef99 = t360;
    *(uint64_t*)0x7fff001fef98 = v7274;

    // 0x1419e51a6: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0xff;
    *(uint8_t*)0x7fff001fefb6 = 0xff;
    *(uint8_t*)0x7fff001fefb5 = 0xff;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v7336;

    // 0x1419e5229: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x42;
    *(uint8_t*)0x7fff001fefde = 0xe4;
    *(uint8_t*)0x7fff001fefdd = 0xf;
    *(uint8_t*)0x7fff001fefdc = 0xb5;
    *(uint8_t*)0x7fff001fefdb = 0xfb;
    *(uint8_t*)0x7fff001fefda = 0x12;
    *(uint8_t*)0x7fff001fefd9 = 0x66;
    *(uint64_t*)0x7fff001fefd8 = v7475;

    // 0x1419e524a: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xd0;
    *(uint8_t*)0x7fff001fefe6 = 0x11;
    *(uint8_t*)0x7fff001fefe5 = 0x29;
    *(uint8_t*)0x7fff001fefe4 = 0xcf;
    *(uint8_t*)0x7fff001fefe3 = 0x33;
    *(uint8_t*)0x7fff001fefe2 = 0x4f;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v7505;

    // 0x1419e5281: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0xd7;
    *(uint64_t*)0x7fff001fefe8 = v7558;

    // 0x1403c4ee8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1403c4eed;

    // 0x1403c4ef5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1403c4ef9;

    // 0x170a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff060 = 0x40;
```
