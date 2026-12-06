# Devirtualized pseudocode — chain driver_1403ff8b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ff8b0` |
| seed | `0x5b6d10ab8efa1ec1` |
| insns_emulated | `4000` |
| expected_insns | `939` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x84c5642779ae88eb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 947 |
| raw mem_writes | 7059 |
| stmts after lifting | 8006 |
| constant-only writes before fold | 7237 |
| constant-only writes after fold  | 7237 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6624 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x84c5642779ae71ef
   rcx = 0x0
   rdx = 0x0
   r12 = 0xac6d320b093f4960
   r13 = 0x31d37f35acaf3399
   rsp = 0x7fff001fef38
   rip = 0x84c5642779ae88ed
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3241 + v3108)
    t3 = (v3256 - v3248)
    t4 = (v3231 + v3258)
    t5 = (v3278 - v3248)
    t6 = (v3280 - v3274)
    t7 = (v3296 + v3288)
    t8 = (v3274 + v3248)
    t9 = (v5623 ^ v5619)
   t10 = (v5625 * v5619)
   t11 = (v5636 >> 0x3c)
   t12 = (v5645 >> 0x20)
   t13 = (v5647 >> (zext<64>(extract<7:0>(v5638)) & 0x3f))
   t14 = (v5654 ^ v5632)
   t15 = (v5695 * v5619)
   t16 = (v5708 ^ v5706)
   t17 = (v5710 * v5706)
   t18 = (v5721 >> 0x3c)
   t19 = (v5730 >> 0x20)
   t20 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
   t21 = (v5739 ^ v5717)
   t22 = (v5746 * v5706)
   t23 = (v5702 ^ v5753)
   t24 = (v5766 ^ v5764)
   t25 = (v5768 * v5764)
   t26 = (v5779 >> 0x3c)
   t27 = (v5788 >> 0x20)
   t28 = (v5790 >> (zext<64>(extract<7:0>(v5781)) & 0x3f))
   t29 = (v5804 ^ v5757)
   t30 = (v5797 ^ v5775)
   t31 = (v5813 * v5764)
   t32 = (v5820 ^ v5753)
   t33 = (v5831 ^ v5824)
   t34 = (v5833 | v5806)
   t35 = concat(extract<63:8>(v5870), ((v5875 == 1) ? 0x1 : 0x0))
   t36 = (v5881 ^ v5879)
   t37 = (v5883 * v5879)
   t38 = (v5894 >> 0x3c)
   t39 = (v5903 >> 0x20)
   t40 = (v5905 >> (zext<64>(extract<7:0>(v5896)) & 0x3f))
   t41 = concat(extract<63:8>(v5870), 0x0)
   t42 = (v5912 ^ v5890)
   t43 = (v5926 * v5879)
   t44 = (v5933 ^ v5753)
   t45 = concat(0x0, ((v5959 == 1) ? 0x1 : 0x0))
   t46 = (v5621 ^ v5963)
   t47 = (v5965 * v5963)
   t48 = (v5976 >> 0x3c)
   t49 = (v5985 >> 0x20)
   t50 = (v5987 >> (zext<64>(extract<7:0>(v5978)) & 0x3f))
   t51 = (v5994 ^ v5972)
   t52 = (v6010 * v5963)
   t53 = (v6017 ^ v5753)
   t54 = (v6041 - v5492)
   t55 = (v6073 + v6065)
   t56 = (v6157 & v6153)
   t57 = (v6166 | v6159)
   t58 = (v6175 * v6168)
   t59 = (v6181 * v6168)
   t60 = (v6191 & v6187)
   t61 = (v6193 + v6193)
   t62 = (v6187 + v6189)
   t63 = (v6208 - v6200)
   t64 = (v6228 & v6226)
   t65 = (v6216 & v6226)
   t66 = (v6218 & v6226)
   t67 = (v6155 + v6183)
   t68 = (v6189 >> 0x28)
   t69 = (v6230 >> 0x27)
   t70 = zext<?>(v6281)
   t71 = concat(0x0, (((~(v6300) & ~(v6304)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v6308)
   t73 = zext<?>(v6324)
   t74 = zext<?>(v6333)
   t75 = zext<?>(v6342)
   t76 = (v6343 << 0x28)
   t77 = (v6351 + v6246)
   t78 = (v6358 + v6372)
   t79 = (v6388 + v6372)
   t80 = (v6368 + v6372)
   t81 = (v6426 - v6436)
   t82 = (v6448 + v6440)
   t83 = (v6458 + v6436)
   t84 = (v6468 - v6436)
   t85 = (v6563 - v6565)
   t86 = concat(extract<63:8>(v6498), 0x0)
   t87 = (v6692 & v6690)
   t88 = -(v6758)
   t89 = (v6780 - v6768)
   t90 = (v6855 * v6709)
   t91 = (v6861 + v6857)
   t92 = (v7065 + v7057)
   t93 = -(v7057)
   t94 = (v7169 * v6701)
   t95 = (v7175 + v3108)
   t96 = (v7223 + v7219)
   t97 = (v7233 - v7219)
   t98 = (v7354 + v6021)
   t99 = zext<?>(v7788)
  t100 = extract<63:56>(v2048)
  t101 = extract<55:48>(v2048)
  t102 = extract<47:40>(v2048)
  t103 = extract<39:32>(v2048)
  t104 = extract<31:24>(v2048)
  t105 = extract<23:16>(v2048)
  t106 = extract<15:8>(v2048)
  t107 = extract<63:56>(v2050)
  t108 = extract<55:48>(v2050)
  t109 = extract<47:40>(v2050)
  t110 = extract<39:32>(v2050)
  t111 = extract<31:24>(v2050)
  t112 = extract<23:16>(v2050)
  t113 = extract<15:8>(v2050)
  t114 = extract<63:56>(v2054)
  t115 = extract<55:48>(v2054)
  t116 = extract<47:40>(v2054)
  t117 = extract<39:32>(v2054)
  t118 = extract<31:24>(v2054)
  t119 = extract<23:16>(v2054)
  t120 = extract<15:8>(v2054)
  t121 = extract<63:56>(v2058)
  t122 = extract<55:48>(v2058)
  t123 = extract<47:40>(v2058)
  t124 = extract<39:32>(v2058)
  t125 = extract<31:24>(v2058)
  t126 = extract<23:16>(v2058)
  t127 = extract<15:8>(v2058)
  t128 = extract<63:56>(v2056)
  t129 = extract<55:48>(v2056)
  t130 = extract<47:40>(v2056)
  t131 = extract<39:32>(v2056)
  t132 = extract<31:24>(v2056)
  t133 = extract<23:16>(v2056)
  t134 = extract<15:8>(v2056)
  t135 = extract<63:56>(v2051)
  t136 = extract<55:48>(v2051)
  t137 = extract<47:40>(v2051)
  t138 = extract<39:32>(v2051)
  t139 = extract<31:24>(v2051)
  t140 = extract<23:16>(v2051)
  t141 = extract<15:8>(v2051)
  t142 = extract<63:56>(v2053)
  t143 = extract<55:48>(v2053)
  t144 = extract<47:40>(v2053)
  t145 = extract<39:32>(v2053)
  t146 = extract<31:24>(v2053)
  t147 = extract<23:16>(v2053)
  t148 = extract<15:8>(v2053)
  t149 = extract<63:56>(v2055)
  t150 = extract<55:48>(v2055)
  t151 = extract<47:40>(v2055)
  t152 = extract<39:32>(v2055)
  t153 = extract<31:24>(v2055)
  t154 = extract<23:16>(v2055)
  t155 = extract<15:8>(v2055)
  t156 = extract<63:56>(v2057)
  t157 = extract<55:48>(v2057)
  t158 = extract<47:40>(v2057)
  t159 = extract<39:32>(v2057)
  t160 = extract<31:24>(v2057)
  t161 = extract<23:16>(v2057)
  t162 = extract<15:8>(v2057)
  t163 = extract<63:56>(v2403)
  t164 = extract<55:48>(v2403)
  t165 = extract<47:40>(v2403)
  t166 = extract<39:32>(v2403)
  t167 = extract<31:24>(v2403)
  t168 = extract<23:16>(v2403)
  t169 = extract<15:8>(v2403)
  t170 = extract<63:56>(v2059)
  t171 = extract<55:48>(v2059)
  t172 = extract<47:40>(v2059)
  t173 = extract<39:32>(v2059)
  t174 = extract<31:24>(v2059)
  t175 = extract<23:16>(v2059)
  t176 = extract<15:8>(v2059)
  t177 = extract<63:56>(v2049)
  t178 = extract<55:48>(v2049)
  t179 = extract<47:40>(v2049)
  t180 = extract<39:32>(v2049)
  t181 = extract<31:24>(v2049)
  t182 = extract<23:16>(v2049)
  t183 = extract<15:8>(v2049)
  t184 = extract<63:56>(v2991)
  t185 = extract<55:48>(v2991)
  t186 = extract<47:40>(v2991)
  t187 = extract<39:32>(v2991)
  t188 = extract<31:24>(v2991)
  t189 = extract<23:16>(v2991)
  t190 = extract<15:8>(v2991)
  t191 = extract<63:56>(v3004)
  t192 = extract<55:48>(v3004)
  t193 = extract<47:40>(v3004)
  t194 = extract<39:32>(v3004)
  t195 = extract<31:24>(v3004)
  t196 = extract<23:16>(v3004)
  t197 = extract<15:8>(v3004)
  t198 = extract<63:56>(v3030)
  t199 = extract<55:48>(v3030)
  t200 = extract<47:40>(v3030)
  t201 = extract<39:32>(v3030)
  t202 = extract<31:24>(v3030)
  t203 = extract<23:16>(v3030)
  t204 = extract<15:8>(v3030)
  t205 = extract<63:56>(v3043)
  t206 = extract<55:48>(v3043)
  t207 = extract<47:40>(v3043)
  t208 = extract<39:32>(v3043)
  t209 = extract<31:24>(v3043)
  t210 = extract<23:16>(v3043)
  t211 = extract<15:8>(v3043)
  t212 = extract<63:56>(v3069)
  t213 = extract<55:48>(v3069)
  t214 = extract<47:40>(v3069)
  t215 = extract<39:32>(v3069)
  t216 = extract<31:24>(v3069)
  t217 = extract<23:16>(v3069)
  t218 = extract<15:8>(v3069)
  t219 = extract<63:56>(v3095)
  t220 = extract<55:48>(v3095)
  t221 = extract<47:40>(v3095)
  t222 = extract<39:32>(v3095)
  t223 = extract<31:24>(v3095)
  t224 = extract<23:16>(v3095)
  t225 = extract<15:8>(v3095)
  t226 = extract<63:56>(v3108)
  t227 = extract<55:48>(v3108)
  t228 = extract<47:40>(v3108)
  t229 = extract<39:32>(v3108)
  t230 = extract<31:24>(v3108)
  t231 = extract<23:16>(v3108)
  t232 = extract<15:8>(v3108)
  t233 = extract<63:56>(v3121)
  t234 = extract<55:48>(v3121)
  t235 = extract<47:40>(v3121)
  t236 = extract<39:32>(v3121)
  t237 = extract<31:24>(v3121)
  t238 = extract<23:16>(v3121)
  t239 = extract<15:8>(v3121)
  t240 = extract<63:56>(v4110)
  t241 = extract<55:48>(v4110)
  t242 = extract<47:40>(v4110)
  t243 = extract<39:32>(v4110)
  t244 = extract<31:24>(v4110)
  t245 = extract<23:16>(v4110)
  t246 = extract<15:8>(v4110)
  t247 = (v5937 - v5944)
  t248 = extract<63:56>(v6021)
  t249 = extract<55:48>(v6021)
  t250 = extract<47:40>(v6021)
  t251 = extract<39:32>(v6021)
  t252 = extract<31:24>(v6021)
  t253 = extract<23:16>(v6021)
  t254 = extract<15:8>(v6021)
  t255 = (extract<31:0>(v6274) & 0x785f78)
  t256 = (v6246 - v6239)
  t257 = (extract<31:0>(v6306) | v6281)
  t258 = (v6239 - v6232)
  t259 = (extract<31:0>(v6267) + zext<?>(v6318))
  t260 = (v6324 - v6308)
  t261 = (v6333 + 0xffbc2fbc)
  t262 = extract<63:56>(v6548)
  t263 = extract<55:48>(v6548)
  t264 = extract<47:40>(v6548)
  t265 = extract<39:32>(v6548)
  t266 = extract<31:24>(v6548)
  t267 = extract<23:16>(v6548)
  t268 = extract<15:8>(v6548)
  t269 = extract<63:56>(v6701)
  t270 = extract<55:48>(v6701)
  t271 = extract<47:40>(v6701)
  t272 = extract<39:32>(v6701)
  t273 = extract<31:24>(v6701)
  t274 = extract<23:16>(v6701)
  t275 = extract<15:8>(v6701)
  t276 = extract<63:56>(v6863)
  t277 = extract<55:48>(v6863)
  t278 = extract<47:40>(v6863)
  t279 = extract<39:32>(v6863)
  t280 = extract<31:24>(v6863)
  t281 = extract<23:16>(v6863)
  t282 = extract<15:8>(v6863)
  t283 = extract<63:56>(v7040)
  t284 = extract<55:48>(v7040)
  t285 = extract<47:40>(v7040)
  t286 = extract<39:32>(v7040)
  t287 = extract<31:24>(v7040)
  t288 = extract<23:16>(v7040)
  t289 = extract<15:8>(v7040)
  t290 = extract<63:56>(v7089)
  t291 = extract<55:48>(v7089)
  t292 = extract<47:40>(v7089)
  t293 = extract<39:32>(v7089)
  t294 = extract<31:24>(v7089)
  t295 = extract<23:16>(v7089)
  t296 = extract<15:8>(v7089)
  t297 = extract<63:56>(v7261)
  t298 = extract<55:48>(v7261)
  t299 = extract<47:40>(v7261)
  t300 = extract<39:32>(v7261)
  t301 = extract<31:24>(v7261)
  t302 = extract<23:16>(v7261)
  t303 = extract<15:8>(v7261)
  t304 = extract<63:56>(v7551)
  t305 = extract<55:48>(v7551)
  t306 = extract<47:40>(v7551)
  t307 = extract<39:32>(v7551)
  t308 = extract<31:24>(v7551)
  t309 = extract<23:16>(v7551)
  t310 = extract<15:8>(v7551)
  t311 = extract<63:56>(v7527)
  t312 = extract<55:48>(v7527)
  t313 = extract<47:40>(v7527)
  t314 = extract<39:32>(v7527)
  t315 = extract<31:24>(v7527)
  t316 = extract<23:16>(v7527)
  t317 = extract<15:8>(v7527)
  t318 = extract<63:56>(v7549)
  t319 = extract<55:48>(v7549)
  t320 = extract<47:40>(v7549)
  t321 = extract<39:32>(v7549)
  t322 = extract<31:24>(v7549)
  t323 = extract<23:16>(v7549)
  t324 = extract<15:8>(v7549)
  t325 = extract<63:56>(v7535)
  t326 = extract<55:48>(v7535)
  t327 = extract<47:40>(v7535)
  t328 = extract<39:32>(v7535)
  t329 = extract<31:24>(v7535)
  t330 = extract<23:16>(v7535)
  t331 = extract<15:8>(v7535)
  t332 = extract<63:56>(v7567)
  t333 = extract<55:48>(v7567)
  t334 = extract<47:40>(v7567)
  t335 = extract<39:32>(v7567)
  t336 = extract<31:24>(v7567)
  t337 = extract<23:16>(v7567)
  t338 = extract<15:8>(v7567)
  t339 = extract<63:56>(v7557)
  t340 = extract<55:48>(v7557)
  t341 = extract<47:40>(v7557)
  t342 = extract<39:32>(v7557)
  t343 = extract<31:24>(v7557)
  t344 = extract<23:16>(v7557)
  t345 = extract<15:8>(v7557)
  t346 = extract<63:56>(v7565)
  t347 = extract<55:48>(v7565)
  t348 = extract<47:40>(v7565)
  t349 = extract<39:32>(v7565)
  t350 = extract<31:24>(v7565)
  t351 = extract<23:16>(v7565)
  t352 = extract<15:8>(v7565)
  t353 = extract<31:0>(v7545)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c82c74: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415ff991: mov rbp, rsp
    rbp = v2770;

    // 0x1415ff99b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1415ff9a6: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1415ff9ae: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1415ff9ca: mov rcx, rax
    rcx = v2818;

    // 0x1415ff9cd: mov r13, rax
    r13 = v2818;

    // 0x1415ff9d3: mov rsi, rcx
    rsi = v2824;

    // 0x1415ffa1f: setb bl
    rbx = t1;

    // 0x1415ffa25: or bl, r14b
    rbx = t1;

    // 0x1415ffa3c: mov r9, rsi
    r9 = v2945;

    // 0x1415ffa67: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1415ffa73: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1415ffa88: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1415ffa94: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1415ffaa3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1415ffaaf: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1415ffabb: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1415ffac7: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1415ffad3: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1415ffae2: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1415ffaff: mov r8, rcx
    r8 = v2824;

    // 0x1415ffb19: add rax, r9
    rax = v3178;

    // 0x1415ffb5f: add rax, rsi
    rax = t2;

    // 0x1415ffb62: mov r9, r15
    r9 = v2805;

    // 0x1415ffb65: sub r9, rax
    r9 = t3;

    // 0x1415ffb68: add r8, r9
    r8 = t4;

    // 0x1415ffb6b: imul r8, r11
    r8 = v3266;

    // 0x1415ffb6f: mov r9, r13
    r9 = v2822;

    // 0x1415ffb72: sub r9, rax
    r9 = t5;

    // 0x1415ffb75: sub r9, r8
    r9 = t6;

    // 0x1415ffb82: add r10, r9
    r10 = t7;

    // 0x1415ffb85: add r8, rax
    r8 = t8;

    // 0x1415ffb8c: add r8, r10
    r8 = v3306;

    // 0x1415ffbaa: mov rax, rcx
    rax = v2824;

    // 0x1415ffbc4: add r11, r8
    r11 = v3363;

    // 0x1415ffbd4: mov rax, rcx
    rax = v2824;

    // 0x1415ffbee: add r10, r8
    r10 = v3412;

    // 0x1415ffc1c: add r9, rax
    r9 = v3470;

    // 0x1415ffc81: mov rdi, rsi
    rdi = v3328;

    // 0x1415ffccc: mov rax, rdi
    rax = v3618;

    // 0x1415ffccf: xor rax, rsi
    rax = v3739;

    // 0x1415ffcd6: mov rcx, rax
    rcx = v3750;

    // 0x1415ffcdd: mov rdx, rax
    rdx = v3750;

    // 0x1415ffd01: mov rsi, rdi
    rsi = v3618;

    // 0x1415ffd04: xor rsi, rax
    rsi = v3806;

    // 0x1415ffd0b: mov rcx, rsi
    rcx = v3817;

    // 0x1415ffd12: mov r12, rsi
    r12 = v3817;

    // 0x1415ffd30: mov rax, rdi
    rax = v3618;

    // 0x1415ffd37: xor rax, r8
    rax = v3864;

    // 0x1415ffd3e: mov rcx, rax
    rcx = v3886;

    // 0x1415ffd45: mov rsi, rax
    rsi = v3886;

    // 0x1415ffd80: mov rsi, rdi
    rsi = v3618;

    // 0x1415ffd83: xor rsi, rdx
    rsi = v3958;

    // 0x1415ffd8a: mov rcx, rsi
    rcx = v3969;

    // 0x1415ffd91: mov rdi, rsi
    rdi = v3969;

    // 0x1415ffdc8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3605;

    // 0x1415ffde3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3095;

    // 0x1415ffe04: mov rsi, rax
    rsi = v4160;

    // 0x1415ffe07: mov r8, rax
    r8 = v4160;

    // 0x1415ffe0a: xor rsi, rdx
    rsi = v4162;

    // 0x1415ffe11: mov rcx, rsi
    rcx = v4175;

    // 0x1415ffe18: mov rax, rsi
    rax = v4175;

    // 0x1415ffe41: mov rdi, r8
    rdi = v4166;

    // 0x1415ffe44: xor rdi, rdx
    rdi = v4224;

    // 0x1415ffe4b: mov rcx, rdi
    rcx = v4235;

    // 0x1415ffe52: mov rsi, rdi
    rsi = v4235;

    // 0x1415ffe86: mov rdx, r8
    rdx = v4166;

    // 0x1415ffe89: xor rdx, rax
    rdx = v4311;

    // 0x1415ffe90: mov rcx, rdx
    rcx = v4322;

    // 0x1415ffe97: mov rdi, rdx
    rdi = v4322;

    // 0x1415ffe9e: shr rdi, cl
    rdi = v4337;

    // 0x1415ffee4: mov rdi, r8
    rdi = v4166;

    // 0x1415ffee7: mov r14, r8
    r14 = v4166;

    // 0x1415ffef1: xor rdi, rdx
    rdi = v4423;

    // 0x1415ffef8: mov rcx, rdi
    rcx = v4447;

    // 0x1415ffeff: mov r9, rdi
    r9 = v4447;

    // 0x1415fff40: mov r11, qword ptr [rbp - 0x48]
    r11 = v2807;

    // 0x1415fff4b: mov r8, qword ptr [rbp - 0x58]
    r8 = v3526;

    // 0x1415fff53: mov rbx, rcx
    rbx = v4528;

    // 0x1415fff61: add rdi, r8
    rdi = v4573;

    // 0x1415fff64: sub rax, r8
    rax = v4546;

    // 0x1415fff74: mov r15, qword ptr [rbp - 0x20]
    r15 = v2888;

    // 0x1415fff78: imul rcx, r15
    rcx = v4593;

    // 0x1415fff89: mov r8, rdi
    r8 = v4617;

    // 0x1415fff8f: mov rdi, rax
    rdi = v4627;

    // 0x1415fffcd: imul rdx, r15
    rdx = v4665;

    // 0x1415fffe7: mov r13, qword ptr [rbp - 0x30]
    r13 = v3017;

    // 0x1415fffeb: mov rdi, r13
    rdi = v4720;

    // 0x1415ffff5: mov rcx, rdi
    rcx = v4731;

    // 0x1415ffffc: mov rax, rdi
    rax = v4731;

    // 0x141600013: mov r9, r13
    r9 = v4720;

    // 0x14160001d: mov rcx, r9
    rcx = v4778;

    // 0x141600024: mov rdi, r9
    rdi = v4778;

    // 0x141600046: mov r9, r13
    r9 = v4720;

    // 0x141600050: mov rcx, r9
    rcx = v4840;

    // 0x141600057: mov r10, r9
    r10 = v4840;

    // 0x14160005e: shr r10, cl
    r10 = v4855;

    // 0x14160008f: mov r9, r13
    r9 = v4720;

    // 0x141600099: mov rcx, r9
    rcx = v4917;

    // 0x1416000a0: mov r10, r9
    r10 = v4917;

    // 0x1416000a7: shr r10, cl
    r10 = v4932;

    // 0x1416000d4: mov r9, r13
    r9 = v4720;

    // 0x1416000de: mov rcx, r9
    rcx = v5000;

    // 0x1416000e5: mov r10, r9
    r10 = v5000;

    // 0x141600110: mov r9, rax
    r9 = v5061;

    // 0x141600121: mov rdi, r14
    rdi = v4427;

    // 0x141600124: xor rdi, rax
    rdi = v5081;

    // 0x14160012b: mov rcx, rdi
    rcx = v5092;

    // 0x141600132: mov r8, rdi
    r8 = v5092;

    // 0x14160014a: sub r8, rdx
    r8 = v5132;

    // 0x14160015e: add rsi, rdx
    rsi = v5139;

    // 0x14160016b: mov rdi, r13
    rdi = v4720;

    // 0x141600175: mov rcx, rdi
    rcx = v5184;

    // 0x14160017c: mov rdx, rdi
    rdx = v5184;

    // 0x141600190: mov r9, r13
    r9 = v4720;

    // 0x14160019a: mov rcx, r9
    rcx = v5224;

    // 0x1416001a1: mov r10, r9
    r10 = v5224;

    // 0x1416001c9: mov r9, rax
    r9 = v5284;

    // 0x1416001dd: mov rdi, r13
    rdi = v4720;

    // 0x1416001e7: mov rcx, rdi
    rcx = v5315;

    // 0x1416001ee: mov r8, rdi
    r8 = v5315;

    // 0x14160020f: mov rbx, rax
    rbx = v5364;

    // 0x141600223: mov rdi, r13
    rdi = v4720;

    // 0x14160022d: mov rcx, rdi
    rcx = v5395;

    // 0x141600234: mov r8, rdi
    r8 = v5395;

    // 0x141600255: mov rdi, rax
    rdi = v5444;

    // 0x141600273: sub r14, rsi
    r14 = v5482;

    // 0x141600276: imul r14, r11
    r14 = v5484;

    // 0x14160027a: mov rax, rbx
    rax = v5371;

    // 0x141600288: mov r8, rcx
    r8 = v5519;

    // 0x141600295: mov rdi, r13
    rdi = v4720;

    // 0x14160029f: mov rcx, rdi
    rcx = v5534;

    // 0x1416002a6: mov r12, rdi
    r12 = v5534;

    // 0x1416002b3: mov r10, r8
    r10 = v5563;

    // 0x1416002c7: mov rax, r12
    rax = v5594;

    // 0x1416002ca: sub rax, rsi
    rax = v5601;

    // 0x1416002da: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3121;

    // 0x1416002de: mov rbx, rdi
    rbx = v5621;

    // 0x1416002e1: xor rbx, r11
    rbx = t9;

    // 0x1416002e4: imul rbx, r11
    rbx = t10;

    // 0x1416002e8: mov rcx, rbx
    rcx = v5632;

    // 0x1416002eb: shr rcx, 0x3c
    rcx = t11;

    // 0x1416002ef: mov r9, rbx
    r9 = v5632;

    // 0x1416002f2: shr r9, 0x20
    r9 = t12;

    // 0x1416002f6: shr r9, cl
    r9 = t13;

    // 0x14160030a: lea r13, [r14 + r8]
    r13 = v5492;

    // 0x14160031b: sub r10, rsi
    r10 = v5679;

    // 0x14160031e: xor r9, rbx
    r9 = t14;

    // 0x141600321: imul r9, r11
    r9 = t15;

    // 0x14160032f: mov rbx, rdi
    rbx = v5621;

    // 0x141600332: xor rbx, r11
    rbx = t16;

    // 0x141600335: imul rbx, r11
    rbx = t17;

    // 0x141600339: mov rcx, rbx
    rcx = v5717;

    // 0x14160033c: shr rcx, 0x3c
    rcx = t18;

    // 0x141600340: mov rax, rbx
    rax = v5717;

    // 0x141600343: shr rax, 0x20
    rax = t19;

    // 0x141600347: shr rax, cl
    rax = t20;

    // 0x14160034a: xor rax, rbx
    rax = t21;

    // 0x14160034d: imul rax, r11
    rax = t22;

    // 0x141600351: xor r9, rax
    r9 = t23;

    // 0x14160035e: mov rbx, rdi
    rbx = v5621;

    // 0x141600361: xor rbx, r11
    rbx = t24;

    // 0x141600364: imul rbx, r11
    rbx = t25;

    // 0x141600368: mov rcx, rbx
    rcx = v5775;

    // 0x14160036b: shr rcx, 0x3c
    rcx = t26;

    // 0x14160036f: mov r15, rbx
    r15 = v5775;

    // 0x141600372: shr r15, 0x20
    r15 = t27;

    // 0x141600376: shr r15, cl
    r15 = t28;

    // 0x141600383: xor rcx, r9
    rcx = t29;

    // 0x141600386: xor r15, rbx
    r15 = t30;

    // 0x141600389: imul r15, r11
    r15 = t31;

    // 0x14160038d: xor r15, rax
    r15 = t32;

    // 0x14160039a: xor r9, r15
    r9 = t33;

    // 0x14160039d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x1416003a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2869;

    // 0x1416003b5: or r9, rcx
    r9 = t34;

    // 0x1416003b8: sete r9b
    r9 = t35;

    // 0x1416003c6: mov rbx, rdi
    rbx = v5621;

    // 0x1416003c9: xor rbx, r11
    rbx = t36;

    // 0x1416003cc: imul rbx, r11
    rbx = t37;

    // 0x1416003d0: mov rcx, rbx
    rcx = v5890;

    // 0x1416003d3: shr rcx, 0x3c
    rcx = t38;

    // 0x1416003d7: mov r15, rbx
    r15 = v5890;

    // 0x1416003da: shr r15, 0x20
    r15 = t39;

    // 0x1416003de: shr r15, cl
    r15 = t40;

    // 0x1416003e1: and r9b, dl
    r9 = t41;

    // 0x1416003e4: xor r15, rbx
    r15 = t42;

    // 0x1416003e7: imul r15, r11
    r15 = t43;

    // 0x1416003eb: xor r15, rax
    r15 = t44;

    // 0x1416003fd: sete dl
    rdx = t45;

    // 0x14160040a: xor rdi, r11
    rdi = t46;

    // 0x14160040d: imul rdi, r11
    rdi = t47;

    // 0x141600411: mov rcx, rdi
    rcx = v5972;

    // 0x141600414: shr rcx, 0x3c
    rcx = t48;

    // 0x141600418: mov r15, rdi
    r15 = v5972;

    // 0x14160041b: shr r15, 0x20
    r15 = t49;

    // 0x14160041f: shr r15, cl
    r15 = t50;

    // 0x141600428: xor r15, rdi
    r15 = t51;

    // 0x14160042b: imul r15, r11
    r15 = t52;

    // 0x14160042f: xor r15, rax
    r15 = t53;

    // 0x141600436: mov rax, r15
    rax = v6021;

    // 0x141600439: sub rax, rsi
    rax = v6039;

    // 0x14160043c: sub rax, r14
    rax = t54;

    // 0x14160043f: sub rax, r8
    rax = v6049;

    // 0x141600442: sub rax, r10
    rax = v6057;

    // 0x14160044f: add rcx, rax
    rcx = t55;

    // 0x141600452: add rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x14160045c: add rsi, r10
    rsi = v6091;

    // 0x141600470: mov r10, rdx
    r10 = v6003;

    // 0x141600477: add r14, rcx
    r14 = v6109;

    // 0x141600488: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2991;

    // 0x14160048f: mov rax, r11
    rax = v6155;

    // 0x141600492: and rax, rcx
    rax = t56;

    // 0x141600495: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3605;

    // 0x141600499: or rcx, rax
    rcx = t57;

    // 0x1416004a6: imul rdx, rcx
    rdx = t58;

    // 0x1416004b4: imul rax, rcx
    rax = t59;

    // 0x1416004c2: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3043;

    // 0x1416004c9: mov rcx, rsi
    rcx = v6189;

    // 0x1416004cc: and rcx, rdi
    rcx = t60;

    // 0x1416004cf: add rcx, rcx
    rcx = t61;

    // 0x1416004d2: add rdi, rsi
    rdi = t62;

    // 0x1416004d5: mov r8, rdi
    r8 = v6208;

    // 0x1416004d8: sub rdi, rcx
    rdi = t63;

    // 0x1416004e5: mov r9, rsi
    r9 = v6189;

    // 0x1416004e8: mov rbx, rsi
    rbx = v6189;

    // 0x1416004eb: and r9, rcx
    r9 = t64;

    // 0x1416004ee: and r8, rcx
    r8 = t65;

    // 0x1416004f1: and rdi, rcx
    rdi = t66;

    // 0x1416004f4: add r11, rax
    r11 = t67;

    // 0x1416004f7: mov rcx, r11
    rcx = v6253;

    // 0x1416004ff: shr rsi, 0x28
    rsi = t68;

    // 0x141600503: shr rbx, 0x27
    rbx = t69;

    // 0x141600507: and ebx, 0x785f78
    rbx = t70;

    // 0x14160050d: mov r15, rbx
    r15 = v6282;

    // 0x141600515: seta bl
    rbx = t71;

    // 0x141600518: or ebx, r15d
    rbx = t72;

    // 0x14160051e: adc esi, 0
    rsi = t73;

    // 0x141600521: sub esi, ebx
    rsi = t74;

    // 0x141600523: add esi, 0xffbc2fbc
    rsi = t75;

    // 0x141600529: shl rsi, 0x28
    rsi = t76;

    // 0x14160052d: add rsi, rdi
    rsi = t77;

    // 0x141600542: sub rax, rcx
    rax = v6183;

    // 0x141600545: add rsi, rax
    rsi = t78;

    // 0x141600548: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2945;

    // 0x14160054f: add r8, rax
    r8 = t79;

    // 0x141600552: add rdi, rax
    rdi = t80;

    // 0x14160055a: add rcx, rsi
    rcx = v6406;

    // 0x14160055d: sub r8, rsi
    r8 = v6390;

    // 0x141600560: sub rdi, rsi
    rdi = v6398;

    // 0x141600563: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5464;

    // 0x14160056a: imul r8, r15
    r8 = v6418;

    // 0x14160056e: sub rdi, r8
    rdi = t81;

    // 0x14160057b: add rax, rdi
    rax = t82;

    // 0x14160057e: add rdx, rcx
    rdx = v6177;

    // 0x141600581: mov rsi, r11
    rsi = v6253;

    // 0x141600584: sub rsi, rcx
    rsi = v6466;

    // 0x141600587: add rdx, r8
    rdx = t83;

    // 0x14160058a: sub rsi, r8
    rsi = t84;

    // 0x14160058d: mov r9, qword ptr [rbp - 0x90]
    r9 = v5563;

    // 0x141600598: add rdx, rax
    rdx = v6476;

    // 0x14160059b: sub rsi, rax
    rsi = v6484;

    // 0x14160059e: mov r8, qword ptr [rbp - 0x20]
    r8 = v5853;

    // 0x1416005a2: or r10, r8
    r10 = v6514;

    // 0x1416005a9: mov r11, r10
    r11 = v6516;

    // 0x1416005b0: add rsi, rdx
    rsi = v6498;

    // 0x1416005b3: mov rdi, rsi
    rdi = v6540;

    // 0x1416005b6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5444;

    // 0x1416005c4: mov rax, qword ptr [rbp - 0x48]
    rax = v2807;

    // 0x1416005ca: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3004;

    // 0x1416005d1: mov r10, qword ptr [rbp - 0x30]
    r10 = v3017;

    // 0x1416005d5: sub rsi, r10
    rsi = t85;

    // 0x1416005d8: mov dl, byte ptr [rbp - 1]
    rdx = t86;

    // 0x1416005e4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x1416005ef: mov rdi, rcx
    rdi = v6591;

    // 0x1416005fc: or rax, r11
    rax = v6527;

    // 0x141600603: add rax, r10
    rax = v6565;

    // 0x14160060a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4298;

    // 0x141600615: mov rax, qword ptr [rbp - 0xc8]
    rax = v4511;

    // 0x14160061c: or rax, r15
    rax = v6674;

    // 0x141600622: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3121;

    // 0x14160062d: and rax, rsi
    rax = t87;

    // 0x141600630: add rax, qword ptr [rbp - 0xc0]
    rax = v6694;

    // 0x141600637: mov r11, rax
    r11 = v6701;

    // 0x14160064b: mov rbx, rax
    rbx = v6724;

    // 0x14160064e: mov r13, qword ptr [rbp - 0x10]
    r13 = v5061;

    // 0x141600652: or r8, r13
    r8 = v6734;

    // 0x141600659: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3618;

    // 0x14160065d: mov r12, rcx
    r12 = v6754;

    // 0x141600660: mov rax, qword ptr [rbp - 0x78]
    rax = v3069;

    // 0x141600664: sub r12, rax
    r12 = t88;

    // 0x141600667: imul r12, r15
    r12 = v6760;

    // 0x14160066b: mov r8, r15
    r8 = v6434;

    // 0x14160067c: sub rdi, rax
    rdi = t88;

    // 0x14160067f: sub rdi, r12
    rdi = t89;

    // 0x141600682: mov r15, r9
    r15 = v6492;

    // 0x141600693: mov r10, qword ptr [rbp - 0x40]
    r10 = v3082;

    // 0x14160069b: sub r10, rcx
    r10 = v6804;

    // 0x14160069e: mov rax, rdx
    rax = v6683;

    // 0x1416006a9: sub r14, rcx
    r14 = v6806;

    // 0x1416006ac: sub r14, rax
    r14 = v6835;

    // 0x1416006bd: imul rdx, r11
    rdx = t90;

    // 0x1416006c1: mov r11, rsi
    r11 = v6690;

    // 0x1416006c4: add r11, rdx
    r11 = t91;

    // 0x141600704: add rbx, rcx
    rbx = v6921;

    // 0x141600707: mov rax, qword ptr [rbp - 0x60]
    rax = v4528;

    // 0x14160070f: sub rcx, rbx
    rcx = v6911;

    // 0x141600712: add rsi, rcx
    rsi = v6915;

    // 0x141600715: imul rsi, r8
    rsi = v6945;

    // 0x141600731: mov rcx, r15
    rcx = v6796;

    // 0x141600734: or rcx, r8
    rcx = v6772;

    // 0x141600737: mov r15, qword ptr [rbp - 0x20]
    r15 = v6736;

    // 0x14160073b: or r15, qword ptr [rbp - 0x18]
    r15 = v6003;

    // 0x14160073f: or r15, rcx
    r15 = v6992;

    // 0x141600742: or r15, rax
    r15 = v7008;

    // 0x141600745: mov r8, rax
    r8 = v6931;

    // 0x141600752: imul rax, r15
    rax = v7024;

    // 0x141600763: imul r15, qword ptr [rbp - 0x108]
    r15 = v3030;

    // 0x14160076b: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x141600773: add rdi, r12
    rdi = v6768;

    // 0x141600776: mov r12, qword ptr [rbp - 0x78]
    r12 = v3069;

    // 0x14160077a: add r12, rdi
    r12 = t92;

    // 0x14160077d: neg rdi
    rdi = t93;

    // 0x141600780: mov r15, qword ptr [rbp - 0x38]
    r15 = v6516;

    // 0x141600788: add rdi, r12
    rdi = v7067;

    // 0x141600792: mov r12, rax
    r12 = v7044;

    // 0x141600795: mov rax, qword ptr [rbp - 0x28]
    rax = v6820;

    // 0x141600799: sub r10, rax
    r10 = v6810;

    // 0x14160079c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3618;

    // 0x1416007a0: add rax, rdi
    rax = v7120;

    // 0x1416007a3: add rax, r14
    rax = v6851;

    // 0x1416007a6: sub r10, r14
    r10 = v7112;

    // 0x1416007ad: add r10, rax
    r10 = v7130;

    // 0x1416007c2: imul rax, qword ptr [rbp - 0x30]
    rax = t94;

    // 0x1416007c7: sub rdx, r11
    rdx = v6857;

    // 0x1416007ca: add rdi, rdx
    rdi = v7175;

    // 0x1416007d1: add rdx, qword ptr [rbp - 0x100]
    rdx = t95;

    // 0x1416007d8: add r11, rdi
    r11 = v7191;

    // 0x1416007db: sub rdx, rdi
    rdx = v7195;

    // 0x1416007de: imul rdx, rcx
    rdx = v7211;

    // 0x1416007e2: add rax, r11
    rax = v7171;

    // 0x1416007e5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6863;

    // 0x1416007e9: sub rcx, r11
    rcx = v7231;

    // 0x1416007ec: add rax, rdx
    rax = t96;

    // 0x1416007ef: sub rcx, rdx
    rcx = t97;

    // 0x1416007f6: add rcx, rax
    rcx = v7241;

    // 0x14160080f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x141600816: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6886;

    // 0x14160081a: add rcx, rdx
    rcx = v7289;

    // 0x141600820: mov rdi, rcx
    rdi = v7293;

    // 0x141600841: add rax, rcx
    rax = v7323;

    // 0x141600856: add rax, qword ptr [rbp - 0x58]
    rax = t98;

    // 0x14160085f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3056;

    // 0x141600873: add rcx, rax
    rcx = v7380;

    // 0x14160087e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6957;

    // 0x141600882: sub rcx, r9
    rcx = v7407;

    // 0x141600896: add r13, rdi
    r13 = v7368;

    // 0x141600899: add r13, rbx
    r13 = v7431;

    // 0x14160089f: add r13, r9
    r13 = v7447;

    // 0x1416008a2: add r13, rax
    r13 = v7455;

    // 0x1416008c0: pop rbp
    rbp = v2057;

    // 0x1403e3e27: mov rsp, r12
    rsp = v7108;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6548;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6646;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7040;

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
    r9 = v7089;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7150;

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
    rdx = v7261;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140225c7c: mov rsi, r8
    rsi = v7521;

    // 0x140225c7f: mov rbx, rcx
    rbx = v7515;

    // 0x140225c90: mov r13, r8
    r13 = v7703;

    // 0x140225c97: mov rcx, r8
    rcx = v7703;

    // 0x140225ca1: mov r15, rdx
    r15 = v7571;

    // 0x140225cab: xor r13, rsi
    r13 = 0x31d37f35acaf3399;

    // 0x140225cd4: xor r14d, 0xcd6b620a
    r14 = 0xdcadc460;

    // 0x140225ce4: mov ebp, r9d
    rbp = t99;

    // 0x140225cf1: movabs rdi, 0xffffffffffff
    rdi = 0xffffffffffff;

    // 0x140225d2f: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x140225d4e: xor rsi, rax
    rsi = 0xf9d7f33bf6b49a08;

    // 0x140225d51: mov r9, rcx
    r9 = v7811;

    // 0x140225d54: and r9, rdi
    r9 = 0x0;

    // 0x140225d57: shr rcx, 0x30
    rcx = 0x0;

    // 0x140225d5b: imul r12, r13
    r12 = 0xac6d320b093f4960;

    // 0x140225d66: sub rax, r12
    rax = 0x84c5642779ae71ef;

    // 0x140225d69: mov r8, rsi
    r8 = v7846;

    // 0x140225d6c: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t100;
    *(uint8_t*)0x7fff001fee4e = t101;
    *(uint8_t*)0x7fff001fee4d = t102;
    *(uint8_t*)0x7fff001fee4c = t103;
    *(uint8_t*)0x7fff001fee4b = t104;
    *(uint8_t*)0x7fff001fee4a = t105;
    *(uint8_t*)0x7fff001fee49 = t106;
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
    *(uint8_t*)0x7fff001fee77 = t107;
    *(uint8_t*)0x7fff001fee76 = t108;
    *(uint8_t*)0x7fff001fee75 = t109;
    *(uint8_t*)0x7fff001fee74 = t110;
    *(uint8_t*)0x7fff001fee73 = t111;
    *(uint8_t*)0x7fff001fee72 = t112;
    *(uint8_t*)0x7fff001fee71 = t113;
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
    *(uint8_t*)0x7fff001fee97 = t114;
    *(uint8_t*)0x7fff001fee96 = t115;
    *(uint8_t*)0x7fff001fee95 = t116;
    *(uint8_t*)0x7fff001fee94 = t117;
    *(uint8_t*)0x7fff001fee93 = t118;
    *(uint8_t*)0x7fff001fee92 = t119;
    *(uint8_t*)0x7fff001fee91 = t120;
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
    *(uint8_t*)0x7fff001feecf = t121;
    *(uint8_t*)0x7fff001feece = t122;
    *(uint8_t*)0x7fff001feecd = t123;
    *(uint8_t*)0x7fff001feecc = t124;
    *(uint8_t*)0x7fff001feecb = t125;
    *(uint8_t*)0x7fff001feeca = t126;
    *(uint8_t*)0x7fff001feec9 = t127;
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
    *(uint8_t*)0x7fff001fee27 = t128;
    *(uint8_t*)0x7fff001fee26 = t129;
    *(uint8_t*)0x7fff001fee25 = t130;
    *(uint8_t*)0x7fff001fee24 = t131;
    *(uint8_t*)0x7fff001fee23 = t132;
    *(uint8_t*)0x7fff001fee22 = t133;
    *(uint8_t*)0x7fff001fee21 = t134;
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
    *(uint8_t*)0x7fff001fef2f = t135;
    *(uint8_t*)0x7fff001fef2e = t136;
    *(uint8_t*)0x7fff001fef2d = t137;
    *(uint8_t*)0x7fff001fef2c = t138;
    *(uint8_t*)0x7fff001fef2b = t139;
    *(uint8_t*)0x7fff001fef2a = t140;
    *(uint8_t*)0x7fff001fef29 = t141;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t142;
    *(uint8_t*)0x7fff001fef3e = t143;
    *(uint8_t*)0x7fff001fef3d = t144;
    *(uint8_t*)0x7fff001fef3c = t145;
    *(uint8_t*)0x7fff001fef3b = t146;
    *(uint8_t*)0x7fff001fef3a = t147;
    *(uint8_t*)0x7fff001fef39 = t148;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t149;
    *(uint8_t*)0x7fff001fef46 = t150;
    *(uint8_t*)0x7fff001fef45 = t151;
    *(uint8_t*)0x7fff001fef44 = t152;
    *(uint8_t*)0x7fff001fef43 = t153;
    *(uint8_t*)0x7fff001fef42 = t154;
    *(uint8_t*)0x7fff001fef41 = t155;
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
    *(uint8_t*)0x7fff001fef67 = t156;
    *(uint8_t*)0x7fff001fef66 = t157;
    *(uint8_t*)0x7fff001fef65 = t158;
    *(uint8_t*)0x7fff001fef64 = t159;
    *(uint8_t*)0x7fff001fef63 = t160;
    *(uint8_t*)0x7fff001fef62 = t161;
    *(uint8_t*)0x7fff001fef61 = t162;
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
    *(uint8_t*)0x7fff001fef97 = t163;
    *(uint8_t*)0x7fff001fef96 = t164;
    *(uint8_t*)0x7fff001fef95 = t165;
    *(uint8_t*)0x7fff001fef94 = t166;
    *(uint8_t*)0x7fff001fef93 = t167;
    *(uint8_t*)0x7fff001fef92 = t168;
    *(uint8_t*)0x7fff001fef91 = t169;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t170;
    *(uint8_t*)0x7fff001fef9e = t171;
    *(uint8_t*)0x7fff001fef9d = t172;
    *(uint8_t*)0x7fff001fef9c = t173;
    *(uint8_t*)0x7fff001fef9b = t174;
    *(uint8_t*)0x7fff001fef9a = t175;
    *(uint8_t*)0x7fff001fef99 = t176;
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
    *(uint8_t*)0x7fff001fefb7 = t177;
    *(uint8_t*)0x7fff001fefb6 = t178;
    *(uint8_t*)0x7fff001fefb5 = t179;
    *(uint8_t*)0x7fff001fefb4 = t180;
    *(uint8_t*)0x7fff001fefb3 = t181;
    *(uint8_t*)0x7fff001fefb2 = t182;
    *(uint8_t*)0x7fff001fefb1 = t183;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ff8c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c82c85: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c82c96: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415ff990: push rbp
    *(uint8_t*)0x7fff001fee37 = t156;
    *(uint8_t*)0x7fff001fee36 = t157;
    *(uint8_t*)0x7fff001fee35 = t158;
    *(uint8_t*)0x7fff001fee34 = t159;
    *(uint8_t*)0x7fff001fee33 = t160;
    *(uint8_t*)0x7fff001fee32 = t161;
    *(uint8_t*)0x7fff001fee31 = t162;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415ff99f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xac;
    *(uint8_t*)0x7fff001fedae = 0x18;
    *(uint8_t*)0x7fff001fedad = 0x1a;
    *(uint8_t*)0x7fff001fedac = 0xdd;
    *(uint8_t*)0x7fff001fedab = 0xe8;
    *(uint8_t*)0x7fff001fedaa = 0x5d;
    *(uint8_t*)0x7fff001feda9 = 0x9b;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1415ff9f3: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xb603f8858500fbe4;

    // 0x1415ffa07: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x209b31efdd3f472a;

    // 0x1415ffa0e: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2888;

    // 0x1415ffa1c: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x209b31efdd3f4729;

    // 0x1415ffa22: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1415ffa28: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x1415ffa3f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2945;

    // 0x1415ffa6c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t184;
    *(uint8_t*)0x7fff001fed56 = t185;
    *(uint8_t*)0x7fff001fed55 = t186;
    *(uint8_t*)0x7fff001fed54 = t187;
    *(uint8_t*)0x7fff001fed53 = t188;
    *(uint8_t*)0x7fff001fed52 = t189;
    *(uint8_t*)0x7fff001fed51 = t190;
    *(uint64_t*)0x7fff001fed50 = v2991;

    // 0x1415ffa78: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t191;
    *(uint8_t*)0x7fff001fed3e = t192;
    *(uint8_t*)0x7fff001fed3d = t193;
    *(uint8_t*)0x7fff001fed3c = t194;
    *(uint8_t*)0x7fff001fed3b = t195;
    *(uint8_t*)0x7fff001fed3a = t196;
    *(uint8_t*)0x7fff001fed39 = t197;
    *(uint64_t*)0x7fff001fed38 = v3004;

    // 0x1415ffa84: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3017;

    // 0x1415ffa8d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t198;
    *(uint8_t*)0x7fff001fed2e = t199;
    *(uint8_t*)0x7fff001fed2d = t200;
    *(uint8_t*)0x7fff001fed2c = t201;
    *(uint8_t*)0x7fff001fed2b = t202;
    *(uint8_t*)0x7fff001fed2a = t203;
    *(uint8_t*)0x7fff001fed29 = t204;
    *(uint64_t*)0x7fff001fed28 = v3030;

    // 0x1415ffa9c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t205;
    *(uint8_t*)0x7fff001fed4e = t206;
    *(uint8_t*)0x7fff001fed4d = t207;
    *(uint8_t*)0x7fff001fed4c = t208;
    *(uint8_t*)0x7fff001fed4b = t209;
    *(uint8_t*)0x7fff001fed4a = t210;
    *(uint8_t*)0x7fff001fed49 = t211;
    *(uint64_t*)0x7fff001fed48 = v3043;

    // 0x1415ffaab: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3056;

    // 0x1415ffab7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t212;
    *(uint8_t*)0x7fff001fedbe = t213;
    *(uint8_t*)0x7fff001fedbd = t214;
    *(uint8_t*)0x7fff001fedbc = t215;
    *(uint8_t*)0x7fff001fedbb = t216;
    *(uint8_t*)0x7fff001fedba = t217;
    *(uint8_t*)0x7fff001fedb9 = t218;
    *(uint64_t*)0x7fff001fedb8 = v3069;

    // 0x1415ffac3: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3082;

    // 0x1415ffacf: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t219;
    *(uint8_t*)0x7fff001fee0e = t220;
    *(uint8_t*)0x7fff001fee0d = t221;
    *(uint8_t*)0x7fff001fee0c = t222;
    *(uint8_t*)0x7fff001fee0b = t223;
    *(uint8_t*)0x7fff001fee0a = t224;
    *(uint8_t*)0x7fff001fee09 = t225;
    *(uint64_t*)0x7fff001fee08 = v3095;

    // 0x1415ffadb: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t226;
    *(uint8_t*)0x7fff001fed36 = t227;
    *(uint8_t*)0x7fff001fed35 = t228;
    *(uint8_t*)0x7fff001fed34 = t229;
    *(uint8_t*)0x7fff001fed33 = t230;
    *(uint8_t*)0x7fff001fed32 = t231;
    *(uint8_t*)0x7fff001fed31 = t232;
    *(uint64_t*)0x7fff001fed30 = v3108;

    // 0x1415ffaea: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t233;
    *(uint8_t*)0x7fff001fede6 = t234;
    *(uint8_t*)0x7fff001fede5 = t235;
    *(uint8_t*)0x7fff001fede4 = t236;
    *(uint8_t*)0x7fff001fede3 = t237;
    *(uint8_t*)0x7fff001fede2 = t238;
    *(uint8_t*)0x7fff001fede1 = t239;
    *(uint64_t*)0x7fff001fede0 = v3121;

    // 0x1415ffaee: mov qword ptr [rax + r9], r8
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v2977;

    // 0x1415ffb34: mov dword ptr [r8 + rax], ebx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint32_t*)0x7fff001ff048 = 0x0;

    // 0x1415ffc12: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1415ffc36: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3497;

    // 0x1415ffc4a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3526;

    // 0x1415ffc4e: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x97;
    *(uint8_t*)0x7fff001fedee = 0xd6;
    *(uint8_t*)0x7fff001feded = 0x84;
    *(uint8_t*)0x7fff001fedec = 0x68;
    *(uint8_t*)0x7fff001fedeb = 0x82;
    *(uint8_t*)0x7fff001fedea = 0x7b;
    *(uint8_t*)0x7fff001fede9 = 0x82;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1415ffc76: cmp dword ptr [rbp - 0x40], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ffc7d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3605;

    // 0x1415ffc98: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1415ffca3: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1415ffcab: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x29;

    // 0x1415ffd33: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3618;

    // 0x1415ffdd4: cmp bl, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415ffde7: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001ff027 = t240;
    *(uint8_t*)0x7fff001ff026 = t241;
    *(uint8_t*)0x7fff001ff025 = t242;
    *(uint8_t*)0x7fff001ff024 = t243;
    *(uint8_t*)0x7fff001ff023 = t244;
    *(uint8_t*)0x7fff001ff022 = t245;
    *(uint8_t*)0x7fff001ff021 = t246;
    *(uint64_t*)0x7fff001ff020 = v4110;

    // 0x1415ffdeb: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1415ffe2c: mov dword ptr [rcx + r10], r13d
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x2d;
    *(uint8_t*)0x7fff001ff031 = 0x14;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x2d1400;

    // 0x1415ffe78: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4298;

    // 0x1415ffeab: mov dword ptr [rcx + r9], r15d
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0xc;
    *(uint32_t*)0x7fff001ff028 = 0xc;

    // 0x1415ffecb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4394;

    // 0x1415ffeea: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4166;

    // 0x1415fff1f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfe9904870715822b;

    // 0x1415fff25: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4511;

    // 0x1415fff56: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4528;

    // 0x1415fffd9: mov qword ptr [rdi + r8], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x5c;
    *(uint64_t*)0x7fff001ff008 = v4695;

    // 0x141600103: cmp r10, rax
    *(bytes<0>*)<sym> = 0x40851c8a7c580a28;

    // 0x141600113: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5061;

    // 0x1416001cc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xd;
    *(uint8_t*)0x7fff001fed85 = 0x52;
    *(uint8_t*)0x7fff001fed84 = 0x3e;
    *(uint8_t*)0x7fff001fed83 = 0xf2;
    *(uint8_t*)0x7fff001fed82 = 0xac;
    *(uint8_t*)0x7fff001fed81 = 0x2c;
    *(uint64_t*)0x7fff001fed80 = v5284;

    // 0x141600212: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0xab;
    *(uint8_t*)0x7fff001fed7d = 0x9;
    *(uint8_t*)0x7fff001fed7c = 0xbc;
    *(uint8_t*)0x7fff001fed7b = 0x1a;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0xd;
    *(uint64_t*)0x7fff001fed78 = v5364;

    // 0x141600258: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb3;
    *(uint8_t*)0x7fff001fed8e = 0xe7;
    *(uint8_t*)0x7fff001fed8d = 0x9b;
    *(uint8_t*)0x7fff001fed8c = 0x6a;
    *(uint8_t*)0x7fff001fed8b = 0x9d;
    *(uint8_t*)0x7fff001fed8a = 0xb0;
    *(uint8_t*)0x7fff001fed89 = 0xfd;
    *(uint64_t*)0x7fff001fed88 = v5444;

    // 0x141600262: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5464;

    // 0x1416002b6: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5563;

    // 0x1416003ad: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5853;

    // 0x1416003fa: cmp r15, rcx
    *(bytes<0>*)<sym> = t247;

    // 0x141600432: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t248;
    *(uint8_t*)0x7fff001fedde = t249;
    *(uint8_t*)0x7fff001feddd = t250;
    *(uint8_t*)0x7fff001feddc = t251;
    *(uint8_t*)0x7fff001feddb = t252;
    *(uint8_t*)0x7fff001fedda = t253;
    *(uint8_t*)0x7fff001fedd9 = t254;
    *(uint64_t*)0x7fff001fedd8 = v6021;

    // 0x141600473: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6003;

    // 0x14160047a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xc3;
    *(uint8_t*)0x7fff001fed9e = 0xc;
    *(uint8_t*)0x7fff001fed9d = 0xed;
    *(uint8_t*)0x7fff001fed9c = 0x13;
    *(uint8_t*)0x7fff001fed9b = 0x51;
    *(uint8_t*)0x7fff001fed9a = 0x3b;
    *(uint8_t*)0x7fff001fed99 = 0x4d;
    *(uint64_t*)0x7fff001fed98 = v6134;

    // 0x141600507: and ebx, 0x785f78
    *(bytes<0>*)<sym> = t255;

    // 0x141600512: cmp rdi, r8
    *(bytes<0>*)<sym> = t256;

    // 0x141600518: or ebx, r15d
    *(bytes<0>*)<sym> = t257;

    // 0x14160051b: cmp r8, r9
    *(bytes<0>*)<sym> = t258;

    // 0x14160051e: adc esi, 0
    *(bytes<0>*)<sym> = t259;

    // 0x141600521: sub esi, ebx
    *(bytes<0>*)<sym> = t260;

    // 0x141600523: add esi, 0xffbc2fbc
    *(bytes<0>*)<sym> = t261;

    // 0x1416005ac: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6516;

    // 0x1416005e8: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = 0xc3;
    *(uint8_t*)0x7fff001fee46 = 0xc;
    *(uint8_t*)0x7fff001fee45 = 0xed;
    *(uint8_t*)0x7fff001fee44 = 0x13;
    *(uint8_t*)0x7fff001fee43 = 0x51;
    *(uint8_t*)0x7fff001fee42 = 0x3b;
    *(uint8_t*)0x7fff001fee41 = 0x4d;
    *(uint64_t*)0x7fff001fee40 = v6134;

    // 0x1416005eb: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
    *(uint64_t*)0x7fff001fee48 = v6548;

    // 0x141600606: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6646;

    // 0x14160063a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t269;
    *(uint8_t*)0x7fff001fee06 = t270;
    *(uint8_t*)0x7fff001fee05 = t271;
    *(uint8_t*)0x7fff001fee04 = t272;
    *(uint8_t*)0x7fff001fee03 = t273;
    *(uint8_t*)0x7fff001fee02 = t274;
    *(uint8_t*)0x7fff001fee01 = t275;
    *(uint64_t*)0x7fff001fee00 = v6701;

    // 0x141600655: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6736;

    // 0x1416006a5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6820;

    // 0x1416006c7: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t276;
    *(uint8_t*)0x7fff001fede6 = t277;
    *(uint8_t*)0x7fff001fede5 = t278;
    *(uint8_t*)0x7fff001fede4 = t279;
    *(uint8_t*)0x7fff001fede3 = t280;
    *(uint8_t*)0x7fff001fede2 = t281;
    *(uint8_t*)0x7fff001fede1 = t282;
    *(uint64_t*)0x7fff001fede0 = v6863;

    // 0x1416006d3: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6886;

    // 0x14160071c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x7a;
    *(uint8_t*)0x7fff001fee26 = 0x9;
    *(uint8_t*)0x7fff001fee25 = 0x48;
    *(uint8_t*)0x7fff001fee24 = 0x5e;
    *(uint8_t*)0x7fff001fee23 = 0x83;
    *(uint8_t*)0x7fff001fee22 = 0xc3;
    *(uint8_t*)0x7fff001fee21 = 0xbe;
    *(uint64_t*)0x7fff001fee20 = v6957;

    // 0x14160076f: mov qword ptr [rax + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
    *(uint64_t*)0x7fff001fee90 = v7040;

    // 0x14160078b: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t290;
    *(uint8_t*)0x7fff001fef2e = t291;
    *(uint8_t*)0x7fff001fef2d = t292;
    *(uint8_t*)0x7fff001fef2c = t293;
    *(uint8_t*)0x7fff001fef2b = t294;
    *(uint8_t*)0x7fff001fef2a = t295;
    *(uint8_t*)0x7fff001fef29 = t296;
    *(uint64_t*)0x7fff001fef28 = v7089;

    // 0x1416007b0: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7150;

    // 0x1416007f9: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
    *(uint64_t*)0x7fff001fefb0 = v7261;

    // 0x141600844: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7335;

    // 0x141600876: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7388;

    // 0x1403e3e2a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x1403e3e2f;

    // 0x1403e3e37: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x1403e3e3b;

    // 0x140225c6c: push r15
    *(uint8_t*)0x7fff001feff7 = t304;
    *(uint8_t*)0x7fff001feff6 = t305;
    *(uint8_t*)0x7fff001feff5 = t306;
    *(uint8_t*)0x7fff001feff4 = t307;
    *(uint8_t*)0x7fff001feff3 = t308;
    *(uint8_t*)0x7fff001feff2 = t309;
    *(uint8_t*)0x7fff001feff1 = t310;
    *(uint64_t*)0x7fff001feff0 = v7551;

    // 0x140225c6e: push r14
    *(uint8_t*)0x7fff001fefef = t311;
    *(uint8_t*)0x7fff001fefee = t312;
    *(uint8_t*)0x7fff001fefed = t313;
    *(uint8_t*)0x7fff001fefec = t314;
    *(uint8_t*)0x7fff001fefeb = t315;
    *(uint8_t*)0x7fff001fefea = t316;
    *(uint8_t*)0x7fff001fefe9 = t317;
    *(uint64_t*)0x7fff001fefe8 = v7527;

    // 0x140225c70: push r13
    *(uint8_t*)0x7fff001fefe7 = t318;
    *(uint8_t*)0x7fff001fefe6 = t319;
    *(uint8_t*)0x7fff001fefe5 = t320;
    *(uint8_t*)0x7fff001fefe4 = t321;
    *(uint8_t*)0x7fff001fefe3 = t322;
    *(uint8_t*)0x7fff001fefe2 = t323;
    *(uint8_t*)0x7fff001fefe1 = t324;
    *(uint64_t*)0x7fff001fefe0 = v7549;

    // 0x140225c72: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7525;

    // 0x140225c74: push rsi
    *(uint8_t*)0x7fff001fefd7 = t325;
    *(uint8_t*)0x7fff001fefd6 = t326;
    *(uint8_t*)0x7fff001fefd5 = t327;
    *(uint8_t*)0x7fff001fefd4 = t328;
    *(uint8_t*)0x7fff001fefd3 = t329;
    *(uint8_t*)0x7fff001fefd2 = t330;
    *(uint8_t*)0x7fff001fefd1 = t331;
    *(uint64_t*)0x7fff001fefd0 = v7535;

    // 0x140225c75: push rdi
    *(uint8_t*)0x7fff001fefcf = t332;
    *(uint8_t*)0x7fff001fefce = t333;
    *(uint8_t*)0x7fff001fefcd = t334;
    *(uint8_t*)0x7fff001fefcc = t335;
    *(uint8_t*)0x7fff001fefcb = t336;
    *(uint8_t*)0x7fff001fefca = t337;
    *(uint8_t*)0x7fff001fefc9 = t338;
    *(uint64_t*)0x7fff001fefc8 = v7567;

    // 0x140225c76: push rbp
    *(uint8_t*)0x7fff001fefc7 = t339;
    *(uint8_t*)0x7fff001fefc6 = t340;
    *(uint8_t*)0x7fff001fefc5 = t341;
    *(uint8_t*)0x7fff001fefc4 = t342;
    *(uint8_t*)0x7fff001fefc3 = t343;
    *(uint8_t*)0x7fff001fefc2 = t344;
    *(uint8_t*)0x7fff001fefc1 = t345;
    *(uint64_t*)0x7fff001fefc0 = v7557;

    // 0x140225c77: push rbx
    *(uint8_t*)0x7fff001fefbf = t346;
    *(uint8_t*)0x7fff001fefbe = t347;
    *(uint8_t*)0x7fff001fefbd = t348;
    *(uint8_t*)0x7fff001fefbc = t349;
    *(uint8_t*)0x7fff001fefbb = t350;
    *(uint8_t*)0x7fff001fefba = t351;
    *(uint8_t*)0x7fff001fefb9 = t352;
    *(uint64_t*)0x7fff001fefb8 = v7565;

    // 0x140225cdb: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140225ce4: mov ebp, r9d
    *(bytes<0>*)<sym> = t353;

    // 0x140225d6c: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x22;
    *(uint8_t*)0x7fff001fef39 = 0x5d;
    *(uint64_t*)0x7fff001fef38 = 0x140225d6e;

    // 0x84c5642779ae88eb: add byte ptr [rax], al
    *(uint8_t*)0x84c5642779ae71ef = 0x91;
```
