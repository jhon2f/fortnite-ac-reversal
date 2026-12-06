# Devirtualized pseudocode — chain bdll_1803bb2e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bb2e8` |
| seed | `0xf6382491f48efd47` |
| insns_emulated | `4000` |
| expected_insns | `13573` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180a879dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3511 |
| raw mem_writes | 2400 |
| stmts after lifting | 5911 |
| constant-only writes before fold | 4820 |
| constant-only writes after fold  | 4820 |
| byte-stores coalesced | 283 |
| stmts killed by DCE | 3438 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xe4f1827337e0afb2
   rcx = 0x0
   rdx = 0x57a5faefebd87e17
   r12 = 0x7b491decef7516c4
   r13 = 0xcf9e20f10f345ee9
   rsp = 0x7fff001fe9b0
   rip = 0x180a879df
```

## CSE common sub-expressions

```
    t1 = (v2870 - v2820)
    t2 = (v2882 - v2826)
    t3 = (v2892 + v2884)
    t4 = (v2826 + v2820)
    t5 = (v3136 - v3129)
    t6 = (v3146 + v3138)
    t7 = (v3129 + v2820)
    t8 = (v3200 - v3193)
    t9 = (v3210 + v3202)
   t10 = (v3193 + v2820)
   t11 = (v3264 - v3257)
   t12 = (v3274 + v3266)
   t13 = (v3257 + v2820)
   t14 = (v3328 - v3321)
   t15 = (v3338 + v3330)
   t16 = (v3321 + v2820)
   t17 = (v3392 - v3385)
   t18 = (v3402 + v3394)
   t19 = (v3385 + v2820)
   t20 = (v2874 - v3449)
   t21 = (v3464 + v3456)
   t22 = (v3449 + v2820)
   t23 = (v3540 * v3030)
   t24 = (v3557 * v2805)
   t25 = (v3570 - v2872)
   t26 = (v3522 + v3542)
   t27 = (v3582 + v3574)
   t28 = (v3598 + v3590)
   t29 = (v3676 * v2805)
   t30 = (v3718 + v2820)
   t31 = (v3720 - v2872)
   t32 = (v3739 + v3700)
   t33 = (v3747 + v3683)
   t34 = (v21834 ^ v21830)
   t35 = (v21836 * v21830)
   t36 = (v21860 >> 0x3c)
   t37 = (v21853 >> (zext<64>(extract<7:0>(v21862)) & 0x3f))
   t38 = (v21878 ^ v21876)
   t39 = (v21882 * v21876)
   t40 = (v21904 >> 0x3c)
   t41 = (v21897 >> (zext<64>(extract<7:0>(v21906)) & 0x3f))
   t42 = (v21944 - v21942)
   t43 = (v21946 + v3700)
   t44 = (v21869 ^ v21843)
   t45 = (v21973 * v21830)
   t46 = (v21913 ^ v21889)
   t47 = (v21984 * v21876)
   t48 = (v22004 - v22006)
   t49 = (v21980 ^ v21991)
   t50 = (v22023 ^ v22016)
   t51 = concat(0x0, ((v22037 == 1) ? 0x1 : 0x0))
   t52 = (v22061 ^ v22059)
   t53 = (v22063 * v22059)
   t54 = (v22085 >> 0x3c)
   t55 = (v22078 >> (zext<64>(extract<7:0>(v22087)) & 0x3f))
   t56 = (v22094 ^ v22070)
   t57 = (v22101 * v22059)
   t58 = (v22108 ^ v21991)
   t59 = (v22130 ^ v22112)
   t60 = concat(0x0, ((v22144 == 1) ? 0x1 : 0x0))
   t61 = (v22157 ^ v22155)
   t62 = (v22159 * v22155)
   t63 = (v22181 >> 0x3c)
   t64 = (v22174 >> (zext<64>(extract<7:0>(v22183)) & 0x3f))
   t65 = (v22190 ^ v22166)
   t66 = (v22208 * v22155)
   t67 = zext<?>(v22219)
   t68 = zext<?>(v22222)
   t69 = (v22215 ^ v21991)
   t70 = (v22237 ^ v22230)
   t71 = concat(0x0, ((v22251 == 1) ? 0x1 : 0x0))
   t72 = (v22262 - v21997)
   t73 = (v22272 + v22264)
   t74 = zext<?>(v22282)
   t75 = (v22290 * v22283)
   t76 = (v22274 + v22292)
   t77 = (v21997 + v22006)
   t78 = (v22366 * v22296)
   t79 = (v22374 + v22358)
   t80 = (v22008 - v22388)
   t81 = (v22414 + v22406)
   t82 = (v22246 | v22032)
   t83 = (v22435 | v22139)
   t84 = (v22457 >> 0x21)
   t85 = (v22472 >> 0x21)
   t86 = (v22483 & v22481)
   t87 = (v22500 & v22481)
   t88 = -(v22509)
   t89 = (v22511 & v22481)
   t90 = (v22492 - v22470)
   t91 = zext<?>(v22544)
   t92 = zext<?>(v22563)
   t93 = zext<?>(v22572)
   t94 = (v22526 & v22481)
   t95 = zext<?>(v22596)
   t96 = (v22597 << 0x21)
   t97 = (v22607 | v22581)
   t98 = (v22623 ^ v22621)
   t99 = (v22625 * v22621)
  t100 = concat(extract<63:8>(v22230), 0xc0)
  t101 = zext<?>(v22640)
  t102 = (v22650 >> 0x3c)
  t103 = (v22643 >> (zext<64>(extract<7:0>(v22652)) & 0x3f))
  t104 = (v22668 ^ v22666)
  t105 = (v22670 * v22666)
  t106 = zext<?>(v22683)
  t107 = (v22693 >> 0x3c)
  t108 = (v22686 >> (zext<64>(extract<7:0>(v22695)) & 0x3f))
  t109 = (v22711 ^ v22709)
  t110 = (v22713 * v22709)
  t111 = zext<?>(v22726)
  t112 = (v22736 >> 0x3c)
  t113 = (v22729 >> (zext<64>(extract<7:0>(v22738)) & 0x3f))
  t114 = (v22614 ^ v22752)
  t115 = (v22754 * v22752)
  t116 = zext<?>(v22767)
  t117 = (v22777 >> 0x3c)
  t118 = (v22770 >> (zext<64>(extract<7:0>(v22779)) & 0x3f))
  t119 = zext<?>(v22793)
  t120 = zext<?>(v22801)
  t121 = (v22534 >> 0x3f)
  t122 = zext<?>(v22816)
  t123 = zext<?>(v22824)
  t124 = concat(extract<63:8>(v22809), (extract<7:0>(v22809) ^ extract<7:0>(v22824)))
  t125 = concat(extract<63:8>(v22839), (extract<7:0>(v22824) ^ extract<7:0>(v22801)))
  t126 = concat(extract<63:8>(v22839), ((extract<7:0>(v22824) ^ extract<7:0>(v22801)) & (extract<7:0>(v22809) ^ extract<7:0>(v22824))))
  t127 = concat(extract<63:8>(v22839), (((extract<7:0>(v22824) ^ extract<7:0>(v22801)) & (extract<7:0>(v22809) ^ extract<7:0>(v22824))) ^ extract<7:0>(v22801)))
  t128 = (v22659 ^ v22632)
  t129 = (v22862 * v22869)
  t130 = (v22702 ^ v22677)
  t131 = (v22875 * v22882)
  t132 = (v22871 ^ v22884)
  t133 = (v22895 ^ v22888)
  t134 = (v22745 ^ v22720)
  t135 = (v22904 * v22911)
  t136 = (v22913 ^ v22884)
  t137 = (v22924 ^ v22917)
  t138 = (v22926 | v22897)
  t139 = extract<63:56>(v2059)
  t140 = extract<55:48>(v2059)
  t141 = extract<47:40>(v2059)
  t142 = extract<39:32>(v2059)
  t143 = extract<31:24>(v2059)
  t144 = extract<23:16>(v2059)
  t145 = extract<15:8>(v2059)
  t146 = extract<63:56>(v2050)
  t147 = extract<55:48>(v2050)
  t148 = extract<47:40>(v2050)
  t149 = extract<39:32>(v2050)
  t150 = extract<31:24>(v2050)
  t151 = extract<23:16>(v2050)
  t152 = extract<15:8>(v2050)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2048)
  t161 = extract<55:48>(v2048)
  t162 = extract<47:40>(v2048)
  t163 = extract<39:32>(v2048)
  t164 = extract<31:24>(v2048)
  t165 = extract<23:16>(v2048)
  t166 = extract<15:8>(v2048)
  t167 = extract<63:56>(v2049)
  t168 = extract<55:48>(v2049)
  t169 = extract<47:40>(v2049)
  t170 = extract<39:32>(v2049)
  t171 = extract<31:24>(v2049)
  t172 = extract<23:16>(v2049)
  t173 = extract<15:8>(v2049)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2054)
  t182 = extract<55:48>(v2054)
  t183 = extract<47:40>(v2054)
  t184 = extract<39:32>(v2054)
  t185 = extract<31:24>(v2054)
  t186 = extract<23:16>(v2054)
  t187 = extract<15:8>(v2054)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2247)
  t196 = extract<55:48>(v2247)
  t197 = extract<47:40>(v2247)
  t198 = extract<39:32>(v2247)
  t199 = extract<31:24>(v2247)
  t200 = extract<23:16>(v2247)
  t201 = extract<15:8>(v2247)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2053)
  t210 = extract<55:48>(v2053)
  t211 = extract<47:40>(v2053)
  t212 = extract<39:32>(v2053)
  t213 = extract<31:24>(v2053)
  t214 = extract<23:16>(v2053)
  t215 = extract<15:8>(v2053)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v2807)
  t224 = extract<55:48>(v2807)
  t225 = extract<47:40>(v2807)
  t226 = extract<39:32>(v2807)
  t227 = extract<31:24>(v2807)
  t228 = extract<23:16>(v2807)
  t229 = extract<15:8>(v2807)
  t230 = extract<63:56>(v2978)
  t231 = extract<55:48>(v2978)
  t232 = extract<47:40>(v2978)
  t233 = extract<39:32>(v2978)
  t234 = extract<31:24>(v2978)
  t235 = extract<23:16>(v2978)
  t236 = extract<15:8>(v2978)
  t237 = extract<63:56>(v2991)
  t238 = extract<55:48>(v2991)
  t239 = extract<47:40>(v2991)
  t240 = extract<39:32>(v2991)
  t241 = extract<31:24>(v2991)
  t242 = extract<23:16>(v2991)
  t243 = extract<15:8>(v2991)
  t244 = extract<63:56>(v3017)
  t245 = extract<55:48>(v3017)
  t246 = extract<47:40>(v3017)
  t247 = extract<39:32>(v3017)
  t248 = extract<31:24>(v3017)
  t249 = extract<23:16>(v3017)
  t250 = extract<15:8>(v3017)
  t251 = extract<63:56>(v3030)
  t252 = extract<55:48>(v3030)
  t253 = extract<47:40>(v3030)
  t254 = extract<39:32>(v3030)
  t255 = extract<31:24>(v3030)
  t256 = extract<23:16>(v3030)
  t257 = extract<15:8>(v3030)
  t258 = extract<63:56>(v3043)
  t259 = extract<55:48>(v3043)
  t260 = extract<47:40>(v3043)
  t261 = extract<39:32>(v3043)
  t262 = extract<31:24>(v3043)
  t263 = extract<23:16>(v3043)
  t264 = extract<15:8>(v3043)
  t265 = extract<63:56>(v2820)
  t266 = extract<55:48>(v2820)
  t267 = extract<47:40>(v2820)
  t268 = extract<39:32>(v2820)
  t269 = extract<31:24>(v2820)
  t270 = extract<23:16>(v2820)
  t271 = extract<15:8>(v2820)
  t272 = extract<63:56>(v3542)
  t273 = extract<55:48>(v3542)
  t274 = extract<47:40>(v3542)
  t275 = extract<39:32>(v3542)
  t276 = extract<31:24>(v3542)
  t277 = extract<23:16>(v3542)
  t278 = extract<15:8>(v3542)
  t279 = extract<63:56>(v2805)
  t280 = extract<55:48>(v2805)
  t281 = extract<47:40>(v2805)
  t282 = extract<39:32>(v2805)
  t283 = extract<31:24>(v2805)
  t284 = extract<23:16>(v2805)
  t285 = extract<15:8>(v2805)
  t286 = extract<63:56>(v3683)
  t287 = extract<55:48>(v3683)
  t288 = extract<47:40>(v3683)
  t289 = extract<39:32>(v3683)
  t290 = extract<31:24>(v3683)
  t291 = extract<23:16>(v3683)
  t292 = extract<15:8>(v3683)
  t293 = extract<63:56>(v3720)
  t294 = extract<55:48>(v3720)
  t295 = extract<47:40>(v3720)
  t296 = extract<39:32>(v3720)
  t297 = extract<31:24>(v3720)
  t298 = extract<23:16>(v3720)
  t299 = extract<15:8>(v3720)
  t300 = extract<63:56>(v21954)
  t301 = extract<55:48>(v21954)
  t302 = extract<47:40>(v21954)
  t303 = extract<39:32>(v21954)
  t304 = extract<31:24>(v21954)
  t305 = extract<23:16>(v21954)
  t306 = extract<15:8>(v21954)
  t307 = extract<63:56>(v22032)
  t308 = extract<55:48>(v22032)
  t309 = extract<47:40>(v22032)
  t310 = extract<39:32>(v22032)
  t311 = extract<31:24>(v22032)
  t312 = extract<23:16>(v22032)
  t313 = extract<15:8>(v22032)
  t314 = extract<31:0>(v22050)
  t315 = extract<63:56>(v21991)
  t316 = extract<55:48>(v21991)
  t317 = extract<47:40>(v21991)
  t318 = extract<39:32>(v21991)
  t319 = extract<31:24>(v21991)
  t320 = extract<23:16>(v21991)
  t321 = extract<15:8>(v21991)
  t322 = ((v22144 == 1) ? 0x1 : 0x0)
  t323 = extract<31:0>(v22146)
  t324 = (v22219 & extract<31:0>(v22050))
  t325 = ((v22251 == 1) ? 0x1 : 0x0)
  t326 = extract<31:0>(v22253)
  t327 = (v22222 & extract<31:0>(v22253))
  t328 = extract<63:56>(v22283)
  t329 = extract<55:48>(v22283)
  t330 = extract<47:40>(v22283)
  t331 = extract<39:32>(v22283)
  t332 = extract<31:24>(v22282)
  t333 = extract<23:16>(v22282)
  t334 = extract<15:8>(v22282)
  t335 = extract<63:56>(v22416)
  t336 = extract<55:48>(v22416)
  t337 = extract<47:40>(v22416)
  t338 = extract<39:32>(v22416)
  t339 = extract<31:24>(v22416)
  t340 = extract<23:16>(v22416)
  t341 = extract<15:8>(v22416)
  t342 = (v22502 - v22485)
  t343 = (extract<31:0>(v22463) + zext<?>(v22538))
  t344 = (v22519 - 0x1)
  t345 = ((v22544 + 0xffffffff) + zext<?>(v22555))
  t346 = (v22563 - extract<31:0>(v22474))
  t347 = (v22581 - v22519)
  t348 = (v22572 + zext<?>(v22590))
  t349 = extract<31:0>(v22638)
  t350 = (v22596 >> 0x1e)
  t351 = (v22793 & 0x1)
  t352 = (v22544 >> 0x1e)
  t353 = (v22816 & 0x1)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801fb1a5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a8414e: mov rbp, rsp
    rbp = v2770;

    // 0x180a84151: sub rsp, 0x480
    rsp = 0x7fff001fe9b0;

    // 0x180a84158: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a84163: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x180a84168: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a84174: mov rbx, qword ptr [r12 + 0x178]
    rbx = v2057;

    // 0x180a8417c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180a841b5: mov rdi, rsi
    rdi = v2864;

    // 0x180a841bf: mov rax, rdx
    rax = v2868;

    // 0x180a841c2: mov r10, rdx
    r10 = v2868;

    // 0x180a841c5: sub rax, rbx
    rax = t1;

    // 0x180a841c8: mov rdx, rax
    rdx = v2874;

    // 0x180a841cb: sub rdx, rcx
    rdx = t2;

    // 0x180a841d8: add rsi, rdx
    rsi = t3;

    // 0x180a841db: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180a841eb: mov r9, rdi
    r9 = v2866;

    // 0x180a841ee: add rcx, rbx
    rcx = t4;

    // 0x180a841f1: add rcx, rsi
    rcx = v2921;

    // 0x180a8421d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180a84229: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180a84247: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180a84256: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180a84265: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180a84274: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180a842d7: mov rdx, rax
    rdx = v2874;

    // 0x180a842da: sub rdx, rcx
    rdx = t5;

    // 0x180a842e7: add rsi, rdx
    rsi = t6;

    // 0x180a842ee: add rcx, rbx
    rcx = t7;

    // 0x180a842f1: add rcx, rsi
    rcx = v3160;

    // 0x180a84315: mov rdx, rax
    rdx = v2874;

    // 0x180a84318: sub rdx, rcx
    rdx = t8;

    // 0x180a84325: add rsi, rdx
    rsi = t9;

    // 0x180a8432c: add rcx, rbx
    rcx = t10;

    // 0x180a8432f: add rcx, rsi
    rcx = v3224;

    // 0x180a84353: mov rdx, rax
    rdx = v2874;

    // 0x180a84356: sub rdx, rcx
    rdx = t11;

    // 0x180a84363: add rsi, rdx
    rsi = t12;

    // 0x180a8436a: add rcx, rbx
    rcx = t13;

    // 0x180a8436d: add rcx, rsi
    rcx = v3288;

    // 0x180a84392: mov rdx, rax
    rdx = v2874;

    // 0x180a84395: sub rdx, rcx
    rdx = t14;

    // 0x180a843a2: add rsi, rdx
    rsi = t15;

    // 0x180a843a9: add rcx, rbx
    rcx = t16;

    // 0x180a843ac: add rcx, rsi
    rcx = v3352;

    // 0x180a843d0: mov rdx, rax
    rdx = v2874;

    // 0x180a843d3: sub rdx, rcx
    rdx = t17;

    // 0x180a843e0: add rsi, rdx
    rsi = t18;

    // 0x180a843e7: add rcx, rbx
    rcx = t19;

    // 0x180a843ea: add rcx, rsi
    rcx = v3416;

    // 0x180a8440e: sub rax, rcx
    rax = t20;

    // 0x180a8441b: add rdx, rax
    rdx = t21;

    // 0x180a84422: add rcx, rbx
    rcx = t22;

    // 0x180a8442c: add rcx, rdx
    rcx = v3478;

    // 0x180a8445f: imul rdx, rdi
    rdx = t23;

    // 0x180a8447b: imul rcx, r8
    rcx = t24;

    // 0x180a8447f: sub rcx, r10
    rcx = t25;

    // 0x180a84482: add rax, rdx
    rax = t26;

    // 0x180a84485: add rax, rcx
    rax = t27;

    // 0x180a84492: add rcx, rax
    rcx = t28;

    // 0x180a844b4: mov rdi, rcx
    rdi = v3625;

    // 0x180a844c0: mov r13, rcx
    r13 = v3651;

    // 0x180a844c7: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x180a844d9: imul rax, r8
    rax = t29;

    // 0x180a84502: add rcx, rbx
    rcx = t30;

    // 0x180a8450c: sub rcx, r10
    rcx = t31;

    // 0x180a8450f: add rcx, rdx
    rcx = t32;

    // 0x180a84512: add rcx, rax
    rcx = t33;

    // 0x180a8454b: mov r11, rdi
    r11 = v3638;

    // 0x180a845fa: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3931;

    // 0x180a8460d: mov r11, qword ptr [rbp - 0x80]
    r11 = v2822;

    // 0x180a84623: mov r10, r14
    r10 = v3814;

    // 0x180a84632: mov r14, qword ptr [rbp - 0x38]
    r14 = v3638;

    // 0x180a84689: mov rdx, r14
    rdx = v4238;

    // 0x180a846aa: mov rax, rdx
    rax = v4376;

    // 0x180a84729: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3651;

    // 0x180a8482b: mov r11, r10
    r11 = v5001;

    // 0x180a8482e: xor r11, rdx
    r11 = v5008;

    // 0x180a84835: mov rax, r11
    rax = v5019;

    // 0x180a8483c: mov r13, qword ptr [rbp - 0x80]
    r13 = v2822;

    // 0x180a84848: mov rdi, r11
    rdi = v5019;

    // 0x180a8484d: shr rdi, cl
    rdi = v5050;

    // 0x180a84871: mov r11, r10
    r11 = v5001;

    // 0x180a84874: xor r11, rdx
    r11 = v5090;

    // 0x180a8487b: mov rax, r11
    rax = v5101;

    // 0x180a84882: mov rsi, r11
    rsi = v5101;

    // 0x180a84887: shr rsi, cl
    rsi = v5114;

    // 0x180a848b0: mov r11, r10
    r11 = v5001;

    // 0x180a848b3: xor r11, rdi
    r11 = v5161;

    // 0x180a848ba: mov rax, r11
    rax = v5172;

    // 0x180a848c1: mov r14, r11
    r14 = v5172;

    // 0x180a848c9: shr r14, cl
    r14 = v5185;

    // 0x180a848f5: xor r10, rdx
    r10 = v5243;

    // 0x180a848fc: mov rax, r10
    rax = v5252;

    // 0x180a84903: mov r11, r10
    r11 = v5252;

    // 0x180a84908: shr r11, cl
    r11 = v5265;

    // 0x180a84945: mov r15, qword ptr [rbp - 0x70]
    r15 = v2976;

    // 0x180a8494f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3638;

    // 0x180a84970: mov r9, r8
    r9 = v5411;

    // 0x180a849b3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4167;

    // 0x180a849e1: mov r13, qword ptr [rbp - 0x40]
    r13 = v4220;

    // 0x180a84a0a: mov r14, r15
    r14 = v5369;

    // 0x180a84a1f: mov r15, rdi
    r15 = v5380;

    // 0x180a84a41: mov r8, r9
    r8 = v5710;

    // 0x180a84add: mov rcx, r15
    rcx = v5692;

    // 0x180a84aeb: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2976;

    // 0x180a84aef: mov rdi, rdx
    rdi = v6033;

    // 0x180a84b15: mov rax, r13
    rax = v5608;

    // 0x180a84b23: mov rax, r13
    rax = v5608;

    // 0x180a84b26: mov r8, r13
    r8 = v5608;

    // 0x180a84b34: mov r9, r15
    r9 = v5692;

    // 0x180a84b42: mov r10, rdx
    r10 = v6033;

    // 0x180a84bd2: mov r12, qword ptr [rbp - 0x98]
    r12 = v5411;

    // 0x180a84cc9: mov rdi, rsi
    rdi = v6766;

    // 0x180a84ccc: xor rdi, rax
    rdi = v6773;

    // 0x180a84cd3: mov r11, rdi
    r11 = v6784;

    // 0x180a84cdb: shr r11, cl
    r11 = v6788;

    // 0x180a84cde: mov rcx, rdi
    rcx = v6784;

    // 0x180a84cf2: mov r8, rsi
    r8 = v6766;

    // 0x180a84cf5: xor r8, rcx
    r8 = v6817;

    // 0x180a84cfc: mov r13, r8
    r13 = v6828;

    // 0x180a84d01: shr r13, cl
    r13 = v6832;

    // 0x180a84d04: mov rcx, r8
    rcx = v6828;

    // 0x180a84d18: mov rdx, rsi
    rdx = v6766;

    // 0x180a84d1b: xor rdx, r15
    rdx = v6859;

    // 0x180a84d22: mov r12, rdx
    r12 = v6870;

    // 0x180a84d27: shr r12, cl
    r12 = v6874;

    // 0x180a84d2d: mov rcx, rdx
    rcx = v6870;

    // 0x180a84d41: xor rsi, r14
    rsi = v6908;

    // 0x180a84d48: mov r9, rsi
    r9 = v6917;

    // 0x180a84d4d: shr r9, cl
    r9 = v6921;

    // 0x180a84d50: mov r10, qword ptr [rbp - 0x60]
    r10 = v6037;

    // 0x180a84d68: mov rcx, rsi
    rcx = v6917;

    // 0x180a84e09: mov rax, qword ptr [rbp - 0x50]
    rax = v5507;

    // 0x180a84e16: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5995;

    // 0x180a84e4b: mov rdx, r8
    rdx = v7256;

    // 0x180a84e4e: xor rdx, rax
    rdx = v7263;

    // 0x180a84e55: mov rsi, rdx
    rsi = v7274;

    // 0x180a84e5e: shr rsi, cl
    rsi = v7278;

    // 0x180a84e61: mov rcx, rdx
    rcx = v7274;

    // 0x180a84e75: mov r10, r8
    r10 = v7256;

    // 0x180a84e78: xor r10, rcx
    r10 = v7307;

    // 0x180a84e7f: mov r14, r10
    r14 = v7318;

    // 0x180a84e84: shr r14, cl
    r14 = v7322;

    // 0x180a84e87: mov rcx, r10
    rcx = v7318;

    // 0x180a84e9b: mov r12, r8
    r12 = v7256;

    // 0x180a84e9e: xor r12, r15
    r12 = v7349;

    // 0x180a84ea5: mov r13, r12
    r13 = v7360;

    // 0x180a84eaa: shr r13, cl
    r13 = v7364;

    // 0x180a84ead: mov rcx, r12
    rcx = v7360;

    // 0x180a84ec1: xor r8, r9
    r8 = v7391;

    // 0x180a84ec8: mov rax, r8
    rax = v7400;

    // 0x180a84ecd: shr rax, cl
    rax = v7404;

    // 0x180a84ed0: mov rcx, r8
    rcx = v7400;

    // 0x180a84f61: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2822;

    // 0x180a84f72: mov r12, qword ptr [rbp - 0x60]
    r12 = v6934;

    // 0x180a84f85: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4130;

    // 0x180a84f92: mov rdx, rax
    rdx = v7652;

    // 0x180a84fc2: mov rdi, qword ptr [rbp - 0x288]
    rdi = v6673;

    // 0x180a84ff2: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3931;

    // 0x180a85038: mov rax, qword ptr [rbp - 0x158]
    rax = v5770;

    // 0x180a85052: mov rdx, rax
    rdx = v7953;

    // 0x180a85087: mov r15, qword ptr [rbp - 0x70]
    r15 = v2976;

    // 0x180a8508e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3638;

    // 0x180a850f2: mov r12, r15
    r12 = v8075;

    // 0x180a850ff: mov r13, qword ptr [rbp - 0x40]
    r13 = v4220;

    // 0x180a85103: mov rax, r13
    rax = v8299;

    // 0x180a85111: mov rax, rdi
    rax = v8079;

    // 0x180a85135: mov r10, rcx
    r10 = v8366;

    // 0x180a8513f: mov rax, r15
    rax = v8075;

    // 0x180a8514b: mov rcx, r13
    rcx = v8299;

    // 0x180a85159: mov rsi, rdi
    rsi = v8079;

    // 0x180a8518c: mov r14, rcx
    r14 = v8490;

    // 0x180a8519d: mov r9, qword ptr [rbp - 0x70]
    r9 = v2976;

    // 0x180a851a5: mov rcx, r13
    rcx = v8299;

    // 0x180a851b3: mov rcx, rdi
    rcx = v8079;

    // 0x180a85223: mov rdx, r13
    rdx = v8299;

    // 0x180a85226: mov rax, r13
    rax = v8299;

    // 0x180a85234: mov rax, rdi
    rax = v8079;

    // 0x180a85242: mov r13, qword ptr [rbp - 0x70]
    r13 = v2976;

    // 0x180a85246: mov r8, r13
    r8 = v8817;

    // 0x180a8526d: mov rax, rdx
    rax = v8775;

    // 0x180a8527b: mov r8, rdi
    r8 = v8079;

    // 0x180a85282: mov r10, r13
    r10 = v8817;

    // 0x180a85290: mov rax, rdx
    rax = v8775;

    // 0x180a8529e: mov r14, rdi
    r14 = v8079;

    // 0x180a85318: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8366;

    // 0x180a85421: mov rdx, r11
    rdx = v9522;

    // 0x180a85424: xor rdx, rax
    rdx = v9529;

    // 0x180a8542b: mov rdi, rdx
    rdi = v9540;

    // 0x180a85433: shr rdi, cl
    rdi = v9544;

    // 0x180a85436: mov rcx, rdx
    rcx = v9540;

    // 0x180a8544a: mov r14, r11
    r14 = v9522;

    // 0x180a8544d: xor r14, rcx
    r14 = v9573;

    // 0x180a85454: mov r15, r14
    r15 = v9584;

    // 0x180a85459: shr r15, cl
    r15 = v9588;

    // 0x180a8545c: mov rcx, r14
    rcx = v9584;

    // 0x180a85470: mov rax, r11
    rax = v9522;

    // 0x180a85473: xor rax, r12
    rax = v9615;

    // 0x180a8547a: mov r13, rax
    r13 = v9626;

    // 0x180a8547f: shr r13, cl
    r13 = v9630;

    // 0x180a8548e: mov rcx, rax
    rcx = v9626;

    // 0x180a854a2: xor r11, r9
    r11 = v9675;

    // 0x180a854a9: mov rsi, r11
    rsi = v9684;

    // 0x180a854ae: shr rsi, cl
    rsi = v9688;

    // 0x180a854b1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v8821;

    // 0x180a854ce: mov rcx, r11
    rcx = v9684;

    // 0x180a8554d: mov r8, rbx
    r8 = v9701;

    // 0x180a8556e: mov rax, qword ptr [rbp - 0x50]
    rax = v5507;

    // 0x180a85572: mov rdi, qword ptr [rbp - 0x280]
    rdi = v8743;

    // 0x180a85588: mov r10, qword ptr [rbp - 0x70]
    r10 = v2976;

    // 0x180a8558c: mov r9, r10
    r9 = v9979;

    // 0x180a85593: mov r13, qword ptr [rbp - 0x38]
    r13 = v3638;

    // 0x180a85597: mov rdx, r13
    rdx = v9990;

    // 0x180a855d2: mov r12, qword ptr [rbp - 0x40]
    r12 = v4220;

    // 0x180a855d6: mov rax, r12
    rax = v10082;

    // 0x180a855f4: mov rax, r12
    rax = v10082;

    // 0x180a85602: mov rax, r13
    rax = v9990;

    // 0x180a8560e: mov rdi, r10
    rdi = v9979;

    // 0x180a85611: mov r15, r10
    r15 = v9979;

    // 0x180a85657: mov r10, r15
    r10 = v10171;

    // 0x180a8565e: mov rdx, r12
    rdx = v10082;

    // 0x180a8566c: mov rdx, r13
    rdx = v9990;

    // 0x180a856d2: mov r8, r12
    r8 = v10082;

    // 0x180a856d5: mov rdx, r13
    rdx = v9990;

    // 0x180a856e6: mov rax, r12
    rax = v10082;

    // 0x180a856e9: mov rdi, r12
    rdi = v10082;

    // 0x180a856f7: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2963;

    // 0x180a856fe: mov rax, r13
    rax = v10549;

    // 0x180a85701: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2976;

    // 0x180a8573b: mov r8, rcx
    r8 = v10553;

    // 0x180a8573e: mov rcx, rdi
    rcx = v10529;

    // 0x180a85746: mov r10, rdx
    r10 = v10504;

    // 0x180a85750: mov rax, rdi
    rax = v10529;

    // 0x180a8575e: mov rdx, r8
    rdx = v10633;

    // 0x180a8576a: mov rax, rdi
    rax = v10529;

    // 0x180a85778: mov rdi, r10
    rdi = v10644;

    // 0x180a8590a: mov r11, r10
    r11 = v11284;

    // 0x180a8590d: xor r11, rax
    r11 = v11291;

    // 0x180a85914: mov rbx, r11
    rbx = v11302;

    // 0x180a8591e: shr rbx, cl
    rbx = v11306;

    // 0x180a85921: mov rcx, r11
    rcx = v11302;

    // 0x180a85935: mov r8, r10
    r8 = v11284;

    // 0x180a85938: xor r8, rax
    r8 = v11335;

    // 0x180a8593f: mov rax, r8
    rax = v11346;

    // 0x180a85945: shr rax, cl
    rax = v11350;

    // 0x180a85948: mov rcx, r8
    rcx = v11346;

    // 0x180a8595c: mov rdi, r10
    rdi = v11284;

    // 0x180a8595f: xor rdi, r13
    rdi = v11377;

    // 0x180a85966: mov rsi, rdi
    rsi = v11388;

    // 0x180a8596c: shr rsi, cl
    rsi = v11392;

    // 0x180a85979: mov rcx, rdi
    rcx = v11388;

    // 0x180a8598d: xor r10, r15
    r10 = v11433;

    // 0x180a85994: mov rdx, r10
    rdx = v11442;

    // 0x180a8599a: shr rdx, cl
    rdx = v11446;

    // 0x180a859a1: mov rcx, r10
    rcx = v11442;

    // 0x180a859ab: mov r12, qword ptr [rbp - 0x140]
    r12 = v10555;

    // 0x180a85a6b: mov rsi, qword ptr [rbp - 0x368]
    rsi = v10471;

    // 0x180a85aa4: mov rsi, r10
    rsi = v11773;

    // 0x180a85aa7: xor rsi, rax
    rsi = v11780;

    // 0x180a85aae: mov r8, rsi
    r8 = v11791;

    // 0x180a85ab7: shr r8, cl
    r8 = v11795;

    // 0x180a85aba: mov rcx, rsi
    rcx = v11791;

    // 0x180a85ace: mov rbx, r10
    rbx = v11773;

    // 0x180a85ad1: xor rbx, r11
    rbx = v11824;

    // 0x180a85ad8: mov r14, rbx
    r14 = v11835;

    // 0x180a85add: shr r14, cl
    r14 = v11839;

    // 0x180a85ae0: mov rcx, rbx
    rcx = v11835;

    // 0x180a85af4: mov rdx, r10
    rdx = v11773;

    // 0x180a85af7: xor rdx, r15
    rdx = v11866;

    // 0x180a85afe: mov r13, rdx
    r13 = v11877;

    // 0x180a85b03: shr r13, cl
    r13 = v11881;

    // 0x180a85b06: mov rcx, rdx
    rcx = v11877;

    // 0x180a85b1a: xor r10, r12
    r10 = v11908;

    // 0x180a85b21: mov rax, r10
    rax = v11917;

    // 0x180a85b26: shr rax, cl
    rax = v11921;

    // 0x180a85b29: mov rcx, r10
    rcx = v11917;

    // 0x180a85b30: shr rax, cl
    rax = v11925;

    // 0x180a85b7c: xor rax, r8
    rax = v11957;

    // 0x180a85bbb: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2822;

    // 0x180a85bcc: mov r13, qword ptr [rbp - 0x140]
    r13 = v11482;

    // 0x180a85bdf: mov rax, qword ptr [rbp - 0x1a8]
    rax = v10238;

    // 0x180a85bea: mov rcx, qword ptr [rbp - 0x370]
    rcx = v10436;

    // 0x180a85bfa: mov rdx, rax
    rdx = v12194;

    // 0x180a85c23: mov rax, qword ptr [rbp - 0x3d0]
    rax = v8615;

    // 0x180a85c2d: mov rdx, qword ptr [rbp - 0x230]
    rdx = v8706;

    // 0x180a85c65: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v11025;

    // 0x180a85c90: mov r9, qword ptr [rbp - 0x150]
    r9 = v8502;

    // 0x180a85ced: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2976;

    // 0x180a85d5b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4220;

    // 0x180a85d61: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2963;

    // 0x180a85d7e: mov rax, rdi
    rax = v12803;

    // 0x180a85dcb: mov r14, rdx
    r14 = v12807;

    // 0x180a85dd5: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4356;

    // 0x180a85de7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4405;

    // 0x180a85e4f: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4405;

    // 0x180a85e80: mov r10, r13
    r10 = v13156;

    // 0x180a85f66: mov r8, r9
    r8 = v13563;

    // 0x180a85f69: xor r8, rax
    r8 = v13570;

    // 0x180a85f70: mov rbx, r8
    rbx = v13581;

    // 0x180a85f7a: shr rbx, cl
    rbx = v13585;

    // 0x180a85f7d: mov rcx, r8
    rcx = v13581;

    // 0x180a85f91: mov r12, r9
    r12 = v13563;

    // 0x180a85f94: xor r12, rcx
    r12 = v13614;

    // 0x180a85f9b: mov r14, r12
    r14 = v13625;

    // 0x180a85fa1: shr r14, cl
    r14 = v13629;

    // 0x180a85fa4: mov rcx, r12
    rcx = v13625;

    // 0x180a85fb8: mov rdx, r9
    rdx = v13563;

    // 0x180a85fbb: xor rdx, r13
    rdx = v13656;

    // 0x180a85fc2: mov rax, rdx
    rax = v13667;

    // 0x180a85fc8: shr rax, cl
    rax = v13671;

    // 0x180a85fcb: mov rcx, rdx
    rcx = v13667;

    // 0x180a85fdf: xor r9, r15
    r9 = v13698;

    // 0x180a85fe6: mov rdi, r9
    rdi = v13707;

    // 0x180a85fec: shr rdi, cl
    rdi = v13711;

    // 0x180a86000: mov rcx, r9
    rcx = v13707;

    // 0x180a860dc: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2963;

    // 0x180a860e9: mov rax, qword ptr [rbp - 0x170]
    rax = v5612;

    // 0x180a860f5: mov rsi, rax
    rsi = v14055;

    // 0x180a86125: mov r15, qword ptr [rbp - 0x190]
    r15 = v5672;

    // 0x180a861df: mov rdi, r13
    rdi = v14040;

    // 0x180a861ec: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v6107;

    // 0x180a86217: mov r8, r13
    r8 = v14040;

    // 0x180a8621a: mov rsi, r13
    rsi = v14040;

    // 0x180a8623b: mov r12, qword ptr [rbp - 0x138]
    r12 = v6183;

    // 0x180a8626c: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v6129;

    // 0x180a862a2: mov rax, qword ptr [rbp - 0x258]
    rax = v14066;

    // 0x180a862dc: mov r9, r11
    r9 = v14606;

    // 0x180a862ec: mov rsi, r12
    rsi = v14669;

    // 0x180a86330: mov rcx, r9
    rcx = v14777;

    // 0x180a863ae: mov r11, r10
    r11 = v15083;

    // 0x180a863b1: xor r11, rax
    r11 = v15090;

    // 0x180a863b8: mov r15, r11
    r15 = v15101;

    // 0x180a863c0: shr r15, cl
    r15 = v15105;

    // 0x180a863c3: mov rcx, r11
    rcx = v15101;

    // 0x180a863ca: shr r15, cl
    r15 = v15111;

    // 0x180a863d7: mov r8, r10
    r8 = v15083;

    // 0x180a863da: xor r8, rcx
    r8 = v15134;

    // 0x180a863e1: mov rsi, r8
    rsi = v15145;

    // 0x180a863e6: shr rsi, cl
    rsi = v15149;

    // 0x180a863e9: mov rcx, r8
    rcx = v15145;

    // 0x180a863fd: mov rdi, r10
    rdi = v15083;

    // 0x180a86400: xor rdi, r13
    rdi = v15176;

    // 0x180a86407: mov rdx, rdi
    rdx = v15187;

    // 0x180a8640c: shr rdx, cl
    rdx = v15191;

    // 0x180a8640f: mov rcx, rdi
    rcx = v15187;

    // 0x180a86416: shr rdx, cl
    rdx = v15195;

    // 0x180a86423: xor r10, r12
    r10 = v15218;

    // 0x180a8642a: mov r9, r10
    r9 = v15227;

    // 0x180a8642f: shr r9, cl
    r9 = v15231;

    // 0x180a86438: mov rcx, r10
    rcx = v15227;

    // 0x180a86442: mov r14, qword ptr [rbp - 0x78]
    r14 = v14418;

    // 0x180a8647c: xor rsi, r15
    rsi = v15326;

    // 0x180a86493: xor rdx, r15
    rdx = v15353;

    // 0x180a864a0: xor rsi, rdx
    rsi = v15364;

    // 0x180a864ad: xor r9, r15
    r9 = v15387;

    // 0x180a864cf: mov rdx, r14
    rdx = v15267;

    // 0x180a86500: mov rdx, qword ptr [rbp - 0x170]
    rdx = v14398;

    // 0x180a86517: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2963;

    // 0x180a8652a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3818;

    // 0x180a86537: mov r14, rdx
    r14 = v15555;

    // 0x180a86563: mov rcx, r8
    rcx = v15617;

    // 0x180a86578: mov r12, qword ptr [rbp - 0x48]
    r12 = v3971;

    // 0x180a865b0: mov rdx, r12
    rdx = v15656;

    // 0x180a86623: mov rdx, rbx
    rdx = v15932;

    // 0x180a86626: xor rdx, rax
    rdx = v15939;

    // 0x180a8662d: mov rdi, rdx
    rdi = v15950;

    // 0x180a86636: shr rdi, cl
    rdi = v15954;

    // 0x180a86639: mov rcx, rdx
    rcx = v15950;

    // 0x180a8664d: mov r10, rbx
    r10 = v15932;

    // 0x180a86650: xor r10, r8
    r10 = v15983;

    // 0x180a86657: mov r14, r10
    r14 = v15994;

    // 0x180a8665c: shr r14, cl
    r14 = v15998;

    // 0x180a8665f: mov rcx, r10
    rcx = v15994;

    // 0x180a86673: mov r15, rbx
    r15 = v15932;

    // 0x180a86676: xor r15, r11
    r15 = v16025;

    // 0x180a8667d: mov r12, r15
    r12 = v16036;

    // 0x180a86682: shr r12, cl
    r12 = v16040;

    // 0x180a86685: mov rcx, r15
    rcx = v16036;

    // 0x180a86699: xor rbx, r13
    rbx = v16067;

    // 0x180a866a0: mov rax, rbx
    rax = v16076;

    // 0x180a866a5: shr rax, cl
    rax = v16080;

    // 0x180a866a8: mov rcx, rbx
    rcx = v16076;

    // 0x180a8670b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v15783;

    // 0x180a86748: mov r11, qword ptr [rbp - 0x80]
    r11 = v2822;

    // 0x180a86759: mov r10, qword ptr [rbp - 0x78]
    r10 = v15267;

    // 0x180a8679c: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v14984;

    // 0x180a867d1: mov r9, qword ptr [rbp - 0x170]
    r9 = v15813;

    // 0x180a8681e: mov rax, qword ptr [rbp - 0xf8]
    rax = v14192;

    // 0x180a86838: mov rdx, rax
    rdx = v16638;

    // 0x180a8686d: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2963;

    // 0x180a868fb: mov r11, qword ptr [rbp - 0x358]
    r11 = v14021;

    // 0x180a8691f: mov rax, r11
    rax = v17047;

    // 0x180a8694f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v15617;

    // 0x180a8695c: mov rax, qword ptr [rbp - 0x48]
    rax = v15783;

    // 0x180a869bf: mov rax, qword ptr [rbp - 0x2c8]
    rax = v2950;

    // 0x180a869cb: mov rsi, rax
    rsi = v17311;

    // 0x180a869eb: mov rdi, r13
    rdi = v16760;

    // 0x180a869ee: mov rax, r13
    rax = v16760;

    // 0x180a869f5: mov r13, qword ptr [rbp - 0x228]
    r13 = v8303;

    // 0x180a86a43: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v8407;

    // 0x180a86a50: mov rdx, rdi
    rdx = v17369;

    // 0x180a86a53: mov r12, rdi
    r12 = v17369;

    // 0x180a86a91: mov r8, r12
    r8 = v17493;

    // 0x180a86a98: mov r15, qword ptr [rbp - 0x1c8]
    r15 = v8538;

    // 0x180a86ad6: mov rsi, r15
    rsi = v17597;

    // 0x180a86b13: mov rdx, r12
    rdx = v17493;

    // 0x180a86b23: mov rax, qword ptr [rbp - 0x110]
    rax = v8779;

    // 0x180a86b2f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v16905;

    // 0x180a86b44: mov r8, r12
    r8 = v17493;

    // 0x180a86b4b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8879;

    // 0x180a86b59: mov rdx, qword ptr [rbp - 0x360]
    rdx = v8926;

    // 0x180a86b64: mov rbx, r12
    rbx = v17493;

    // 0x180a86bd6: mov r12, rcx
    r12 = v18050;

    // 0x180a86c2d: mov rax, r12
    rax = v18079;

    // 0x180a86cd9: mov r9, rdx
    r9 = v18458;

    // 0x180a86cdc: xor r9, rax
    r9 = v18465;

    // 0x180a86ce3: mov r10, r9
    r10 = v18476;

    // 0x180a86cec: shr r10, cl
    r10 = v18480;

    // 0x180a86cef: mov rcx, r9
    rcx = v18476;

    // 0x180a86d03: mov r12, rdx
    r12 = v18458;

    // 0x180a86d06: xor r12, rcx
    r12 = v18509;

    // 0x180a86d0d: mov r11, r12
    r11 = v18520;

    // 0x180a86d12: shr r11, cl
    r11 = v18524;

    // 0x180a86d15: mov rcx, r12
    rcx = v18520;

    // 0x180a86d29: mov rax, rdx
    rax = v18458;

    // 0x180a86d2c: xor rax, r14
    rax = v18551;

    // 0x180a86d33: mov r13, rax
    r13 = v18562;

    // 0x180a86d38: shr r13, cl
    r13 = v18566;

    // 0x180a86d3b: mov rcx, rax
    rcx = v18562;

    // 0x180a86d59: xor rdx, rbx
    rdx = v18607;

    // 0x180a86d60: mov r8, rdx
    r8 = v18616;

    // 0x180a86d65: shr r8, cl
    r8 = v18620;

    // 0x180a86d6b: mov rcx, rdx
    rcx = v18616;

    // 0x180a86d75: mov r15, qword ptr [rbp - 0xe0]
    r15 = v17816;

    // 0x180a86e2e: mov rax, qword ptr [rbp - 0x50]
    rax = v5507;

    // 0x180a86e32: mov rdi, qword ptr [rbp - 0x148]
    rdi = v17782;

    // 0x180a86e48: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2963;

    // 0x180a86e4f: mov r11, r12
    r11 = v18925;

    // 0x180a86e56: mov rax, qword ptr [rbp - 0x160]
    rax = v10086;

    // 0x180a86e99: mov rax, r12
    rax = v18925;

    // 0x180a86ea0: mov r14, qword ptr [rbp - 0x168]
    r14 = v10133;

    // 0x180a86ef2: mov r8, r12
    r8 = v18925;

    // 0x180a86ef9: mov r15, qword ptr [rbp - 0x98]
    r15 = v10286;

    // 0x180a86f31: mov rcx, r15
    rcx = v19172;

    // 0x180a86f3d: mov rdx, rcx
    rdx = v19299;

    // 0x180a86f58: mov r8, r12
    r8 = v18925;

    // 0x180a86f5b: mov rdi, r12
    rdi = v18925;

    // 0x180a86f6b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10531;

    // 0x180a86f88: mov rbx, r12
    rbx = v18925;

    // 0x180a86fad: mov r12, qword ptr [rbp - 0x1f8]
    r12 = v10695;

    // 0x180a86fd8: mov r15, qword ptr [rbp - 0x278]
    r15 = v10657;

    // 0x180a87017: mov r8, qword ptr [rbp - 0x40]
    r8 = v18951;

    // 0x180a8710d: mov r10, r9
    r10 = v20008;

    // 0x180a87110: xor r10, rax
    r10 = v20015;

    // 0x180a87117: mov r11, r10
    r11 = v20026;

    // 0x180a87121: shr r11, cl
    r11 = v20030;

    // 0x180a87124: mov rcx, r10
    rcx = v20026;

    // 0x180a87138: mov r8, r9
    r8 = v20008;

    // 0x180a8713b: xor r8, rax
    r8 = v20059;

    // 0x180a87142: mov rdx, r8
    rdx = v20070;

    // 0x180a87148: shr rdx, cl
    rdx = v20074;

    // 0x180a8714b: mov rcx, r8
    rcx = v20070;

    // 0x180a8715f: mov rdi, r9
    rdi = v20008;

    // 0x180a87162: xor rdi, r15
    rdi = v20101;

    // 0x180a87169: mov rax, rdi
    rax = v20112;

    // 0x180a8716f: shr rax, cl
    rax = v20116;

    // 0x180a87172: mov rcx, rdi
    rcx = v20112;

    // 0x180a87186: xor r9, rbx
    r9 = v20143;

    // 0x180a8718d: mov rsi, r9
    rsi = v20152;

    // 0x180a87193: shr rsi, cl
    rsi = v20156;

    // 0x180a87199: mov rcx, r9
    rcx = v20152;

    // 0x180a871a3: mov r13, qword ptr [rbp - 0xe8]
    r13 = v10531;

    // 0x180a8724f: mov rdx, qword ptr [rbp - 0x168]
    rdx = v19336;

    // 0x180a87287: mov rdx, r9
    rdx = v20459;

    // 0x180a8728a: xor rdx, rax
    rdx = v20466;

    // 0x180a87291: mov rdi, rdx
    rdi = v20477;

    // 0x180a8729a: shr rdi, cl
    rdi = v20481;

    // 0x180a8729d: mov rcx, rdx
    rcx = v20477;

    // 0x180a872b1: mov r11, r9
    r11 = v20459;

    // 0x180a872b4: xor r11, r10
    r11 = v20510;

    // 0x180a872bb: mov rbx, r11
    rbx = v20521;

    // 0x180a872c1: shr rbx, cl
    rbx = v20525;

    // 0x180a872c4: mov rcx, r11
    rcx = v20521;

    // 0x180a872d8: mov r15, r9
    r15 = v20459;

    // 0x180a872db: xor r15, r8
    r15 = v20552;

    // 0x180a872e2: mov r12, r15
    r12 = v20563;

    // 0x180a872e7: shr r12, cl
    r12 = v20567;

    // 0x180a872ea: mov rcx, r15
    rcx = v20563;

    // 0x180a872fe: xor r9, r13
    r9 = v20594;

    // 0x180a87305: mov rax, r9
    rax = v20603;

    // 0x180a8730a: shr rax, cl
    rax = v20607;

    // 0x180a8730d: mov rcx, r9
    rcx = v20603;

    // 0x180a8737f: mov r15, qword ptr [rbp - 0x108]
    r15 = v16905;

    // 0x180a8739d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2822;

    // 0x180a873ae: mov r11, qword ptr [rbp - 0xe8]
    r11 = v20192;

    // 0x180a873c4: mov rax, qword ptr [rbp - 0x1c8]
    rax = v17724;

    // 0x180a873d1: mov rdx, rax
    rdx = v20848;

    // 0x180a87402: mov r10, qword ptr [rbp - 0x278]
    r10 = v19911;

    // 0x180a87476: mov rax, qword ptr [rbp - 0xd8]
    rax = v19126;

    // 0x180a87481: mov rcx, qword ptr [rbp - 0x98]
    rcx = v19299;

    // 0x180a87491: mov rdx, rax
    rdx = v21149;

    // 0x180a874ab: mov r8, r11
    r8 = v20813;

    // 0x180a874c8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2963;

    // 0x180a874e0: mov r9, r15
    r9 = v20753;

    // 0x180a8751e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v18900;

    // 0x180a87530: mov rax, rdx
    rax = v21445;

    // 0x180a8754d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v15617;

    // 0x180a8755b: mov rax, qword ptr [rbp - 0x48]
    rax = v15783;

    // 0x180a8756b: mov rdi, rsi
    rdi = v21519;

    // 0x180a875b1: mov rdi, qword ptr [rbp - 0x148]
    rdi = v17782;

    // 0x180a875fe: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v2950;

    // 0x180a87649: mov r11, qword ptr [rbp - 0x118]
    r11 = v3683;

    // 0x180a87650: mov rdi, r11
    rdi = v21832;

    // 0x180a87653: xor rdi, rsi
    rdi = t34;

    // 0x180a87656: imul rdi, rsi
    rdi = t35;

    // 0x180a8765a: mov rdx, rdi
    rdx = v21843;

    // 0x180a87664: shr rdx, cl
    rdx = v21847;

    // 0x180a87667: mov rcx, rdi
    rcx = v21843;

    // 0x180a8766a: shr rcx, 0x3c
    rcx = t36;

    // 0x180a8766e: shr rdx, cl
    rdx = t37;

    // 0x180a8767b: mov r10, r11
    r10 = v21832;

    // 0x180a8767e: mov r15, r11
    r15 = v21832;

    // 0x180a87681: xor r10, r8
    r10 = t38;

    // 0x180a87684: imul r10, r8
    r10 = t39;

    // 0x180a87688: mov r11, r10
    r11 = v21889;

    // 0x180a8768e: shr r11, cl
    r11 = v21893;

    // 0x180a87691: mov rcx, r10
    rcx = v21889;

    // 0x180a87694: shr rcx, 0x3c
    rcx = t40;

    // 0x180a87698: shr r11, cl
    r11 = t41;

    // 0x180a876ac: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3720;

    // 0x180a876b3: sub rcx, rax
    rcx = t42;

    // 0x180a876b6: add rcx, qword ptr [rbp - 0x298]
    rcx = t43;

    // 0x180a876c4: xor rdx, rdi
    rdx = t44;

    // 0x180a876c7: imul rdx, rsi
    rdx = t45;

    // 0x180a876cb: xor r11, r10
    r11 = t46;

    // 0x180a876ce: imul r11, r8
    r11 = t47;

    // 0x180a876e0: mov rdi, rax
    rdi = v21942;

    // 0x180a876e3: mov r13, qword ptr [rbp - 0x220]
    r13 = v2820;

    // 0x180a876ea: sub rdi, r13
    rdi = t48;

    // 0x180a876ed: xor rdx, r11
    rdx = t49;

    // 0x180a876fd: xor rax, rdx
    rax = t50;

    // 0x180a87704: sete r10b
    r10 = t51;

    // 0x180a87719: mov r8, r15
    r8 = v21880;

    // 0x180a8771c: xor r8, rdx
    r8 = t52;

    // 0x180a8771f: imul r8, rdx
    r8 = t53;

    // 0x180a87723: mov rbx, r8
    rbx = v22070;

    // 0x180a87729: shr rbx, cl
    rbx = v22074;

    // 0x180a8772c: mov rcx, r8
    rcx = v22070;

    // 0x180a8772f: shr rcx, 0x3c
    rcx = t54;

    // 0x180a87733: shr rbx, cl
    rbx = t55;

    // 0x180a87736: xor rbx, r8
    rbx = t56;

    // 0x180a87739: imul rbx, rdx
    rbx = t57;

    // 0x180a8773d: xor rbx, r11
    rbx = t58;

    // 0x180a87753: xor r12, rbx
    r12 = t59;

    // 0x180a87756: sete al
    rax = t60;

    // 0x180a87769: mov r8, r15
    r8 = v21880;

    // 0x180a8776c: xor r8, rdx
    r8 = t61;

    // 0x180a8776f: imul r8, rdx
    r8 = t62;

    // 0x180a87773: mov rbx, r8
    rbx = v22166;

    // 0x180a87779: shr rbx, cl
    rbx = v22170;

    // 0x180a8777c: mov rcx, r8
    rcx = v22166;

    // 0x180a8777f: shr rcx, 0x3c
    rcx = t63;

    // 0x180a87783: shr rbx, cl
    rbx = t64;

    // 0x180a8778d: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v3763;

    // 0x180a87798: xor rbx, r8
    rbx = t65;

    // 0x180a8779b: imul rbx, rdx
    rbx = t66;

    // 0x180a8779f: mov r9d, eax
    r9 = t67;

    // 0x180a877a2: and r9d, r10d
    r9 = t68;

    // 0x180a877a5: xor rbx, r11
    rbx = t69;

    // 0x180a877b4: xor rcx, rbx
    rcx = t70;

    // 0x180a877b7: sete al
    rax = t71;

    // 0x180a877c0: mov rdx, rdi
    rdx = v22008;

    // 0x180a877c3: sub rdx, rsi
    rdx = t72;

    // 0x180a877d0: add r8, rdx
    r8 = t73;

    // 0x180a877d3: and r9d, eax
    r9 = t74;

    // 0x180a877d6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v21954;

    // 0x180a877dd: imul rdx, r9
    rdx = t75;

    // 0x180a877e1: mov rax, r9
    rax = v22283;

    // 0x180a877eb: add r8, rdx
    r8 = t76;

    // 0x180a877ee: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2919;

    // 0x180a877f9: add rsi, r13
    rsi = t77;

    // 0x180a877fc: add rsi, r8
    rsi = v22323;

    // 0x180a87818: mov rdx, r10
    rdx = v22354;

    // 0x180a87821: imul rsi, rax
    rsi = t78;

    // 0x180a87825: add rsi, rdx
    rsi = t79;

    // 0x180a8783a: sub rdi, rax
    rdi = t80;

    // 0x180a87847: add rax, rdi
    rax = t81;

    // 0x180a8784e: or rcx, qword ptr [rbp - 0x48]
    rcx = t82;

    // 0x180a87856: or rcx, r12
    rcx = t83;

    // 0x180a8785d: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v3542;

    // 0x180a87864: mov r11, rsi
    r11 = v22455;

    // 0x180a8786b: shr r11, 0x21
    r11 = t84;

    // 0x180a8786f: mov r8, qword ptr [rbp - 0x208]
    r8 = v3043;

    // 0x180a87876: mov rcx, r8
    rcx = v22470;

    // 0x180a87879: shr rcx, 0x21
    rcx = t85;

    // 0x180a87887: mov rdx, rsi
    rdx = v22455;

    // 0x180a8788a: and rdx, r9
    rdx = t86;

    // 0x180a8788d: add rax, rsi
    rax = v22455;

    // 0x180a87890: mov rsi, rax
    rsi = v22492;

    // 0x180a87893: and rsi, r9
    rsi = t87;

    // 0x180a87896: mov rdi, r8
    rdi = v22470;

    // 0x180a87899: neg rdi
    rdi = t88;

    // 0x180a8789c: and rdi, r9
    rdi = t89;

    // 0x180a8789f: sub rax, r8
    rax = t90;

    // 0x180a878a2: mov r10, r8
    r10 = v22470;

    // 0x180a878a8: adc r11d, 0
    r11 = t91;

    // 0x180a878b0: mov r14d, r11d
    r14 = t91;

    // 0x180a878b3: adc r14d, -1
    r14 = t92;

    // 0x180a878b7: sub r14d, ecx
    r14 = t93;

    // 0x180a878ba: and rax, r9
    rax = t94;

    // 0x180a878c0: adc r14d, 0
    r14 = t95;

    // 0x180a878c4: mov r8d, r14d
    r8 = t95;

    // 0x180a878c7: shl r14, 0x21
    r14 = t96;

    // 0x180a878cb: or r14, rax
    r14 = t97;

    // 0x180a878d8: mov rsi, r14
    rsi = v22614;

    // 0x180a878db: xor rsi, rax
    rsi = t98;

    // 0x180a878de: imul rsi, rax
    rsi = t99;

    // 0x180a878e2: mov r15, rsi
    r15 = v22632;

    // 0x180a878e5: mov bl, byte ptr [rbp - 0x28]
    rbx = t100;

    // 0x180a878e8: mov ecx, ebx
    rcx = t101;

    // 0x180a878ea: shr r15, cl
    r15 = v22636;

    // 0x180a878ed: mov rcx, rsi
    rcx = v22632;

    // 0x180a878f0: shr rcx, 0x3c
    rcx = t102;

    // 0x180a878f4: shr r15, cl
    r15 = t103;

    // 0x180a87901: mov r13, r14
    r13 = v22614;

    // 0x180a87904: xor r13, rcx
    r13 = t104;

    // 0x180a87907: imul r13, rcx
    r13 = t105;

    // 0x180a8790b: mov r12, r13
    r12 = v22677;

    // 0x180a8790e: mov ecx, ebx
    rcx = t106;

    // 0x180a87910: shr r12, cl
    r12 = v22681;

    // 0x180a87913: mov rcx, r13
    rcx = v22677;

    // 0x180a87916: shr rcx, 0x3c
    rcx = t107;

    // 0x180a8791a: shr r12, cl
    r12 = t108;

    // 0x180a87927: mov rdx, r14
    rdx = v22614;

    // 0x180a8792a: xor rdx, rax
    rdx = t109;

    // 0x180a8792d: imul rdx, rax
    rdx = t110;

    // 0x180a87931: mov rax, rdx
    rax = v22720;

    // 0x180a87934: mov ecx, ebx
    rcx = t111;

    // 0x180a87936: shr rax, cl
    rax = v22724;

    // 0x180a87939: mov rcx, rdx
    rcx = v22720;

    // 0x180a8793c: shr rcx, 0x3c
    rcx = t112;

    // 0x180a87940: shr rax, cl
    rax = t113;

    // 0x180a87943: movabs r9, 0x4a494e7374c9ac93
    r9 = 0x4a494e7374c9ac93;

    // 0x180a8794d: xor r14, r9
    r14 = t114;

    // 0x180a87950: imul r14, r9
    r14 = t115;

    // 0x180a87954: mov rdi, r14
    rdi = v22761;

    // 0x180a87957: mov ecx, ebx
    rcx = t116;

    // 0x180a87959: shr rdi, cl
    rdi = v22765;

    // 0x180a8795c: mov rcx, r14
    rcx = v22761;

    // 0x180a8795f: shr rcx, 0x3c
    rcx = t117;

    // 0x180a87963: shr rdi, cl
    rdi = t118;

    // 0x180a87966: shr r8d, 0x1e
    r8 = t119;

    // 0x180a8796a: and r8d, 1
    r8 = t120;

    // 0x180a8796e: shr r10, 0x3f
    r10 = t121;

    // 0x180a87972: shr r11d, 0x1e
    r11 = t122;

    // 0x180a87976: and r11d, 1
    r11 = t123;

    // 0x180a8797a: xor r10b, r11b
    r10 = t124;

    // 0x180a8797d: mov ecx, r11d
    rcx = t123;

    // 0x180a87980: xor cl, r8b
    rcx = t125;

    // 0x180a87983: and cl, r10b
    rcx = t126;

    // 0x180a87986: xor cl, r8b
    rcx = t127;

    // 0x180a87989: xor r15, rsi
    r15 = t128;

    // 0x180a87996: imul r15, rsi
    r15 = t129;

    // 0x180a8799a: xor r12, r13
    r12 = t130;

    // 0x180a879a7: imul r12, rsi
    r12 = t131;

    // 0x180a879ab: xor r15, r12
    r15 = t132;

    // 0x180a879b8: xor rsi, r15
    rsi = t133;

    // 0x180a879bb: xor rax, rdx
    rax = t134;

    // 0x180a879c8: imul rax, rdx
    rax = t135;

    // 0x180a879cc: xor rax, r12
    rax = t136;

    // 0x180a879d9: xor rdx, rax
    rdx = t137;

    // 0x180a879dc: or rdx, rsi
    rdx = t138;

    // 0x1803bb2f0: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x1803bb2f5;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t139;
    *(uint8_t*)0x7fff001fee4e = t140;
    *(uint8_t*)0x7fff001fee4d = t141;
    *(uint8_t*)0x7fff001fee4c = t142;
    *(uint8_t*)0x7fff001fee4b = t143;
    *(uint8_t*)0x7fff001fee4a = t144;
    *(uint8_t*)0x7fff001fee49 = t145;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t146;
    *(uint8_t*)0x7fff001fee7e = t147;
    *(uint8_t*)0x7fff001fee7d = t148;
    *(uint8_t*)0x7fff001fee7c = t149;
    *(uint8_t*)0x7fff001fee7b = t150;
    *(uint8_t*)0x7fff001fee7a = t151;
    *(uint8_t*)0x7fff001fee79 = t152;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t160;
    *(uint8_t*)0x7fff001feebe = t161;
    *(uint8_t*)0x7fff001feebd = t162;
    *(uint8_t*)0x7fff001feebc = t163;
    *(uint8_t*)0x7fff001feebb = t164;
    *(uint8_t*)0x7fff001feeba = t165;
    *(uint8_t*)0x7fff001feeb9 = t166;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t167;
    *(uint8_t*)0x7fff001feec6 = t168;
    *(uint8_t*)0x7fff001feec5 = t169;
    *(uint8_t*)0x7fff001feec4 = t170;
    *(uint8_t*)0x7fff001feec3 = t171;
    *(uint8_t*)0x7fff001feec2 = t172;
    *(uint8_t*)0x7fff001feec1 = t173;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t174;
    *(uint8_t*)0x7fff001feee6 = t175;
    *(uint8_t*)0x7fff001feee5 = t176;
    *(uint8_t*)0x7fff001feee4 = t177;
    *(uint8_t*)0x7fff001feee3 = t178;
    *(uint8_t*)0x7fff001feee2 = t179;
    *(uint8_t*)0x7fff001feee1 = t180;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t181;
    *(uint8_t*)0x7fff001feefe = t182;
    *(uint8_t*)0x7fff001feefd = t183;
    *(uint8_t*)0x7fff001feefc = t184;
    *(uint8_t*)0x7fff001feefb = t185;
    *(uint8_t*)0x7fff001feefa = t186;
    *(uint8_t*)0x7fff001feef9 = t187;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t188;
    *(uint8_t*)0x7fff001fef0e = t189;
    *(uint8_t*)0x7fff001fef0d = t190;
    *(uint8_t*)0x7fff001fef0c = t191;
    *(uint8_t*)0x7fff001fef0b = t192;
    *(uint8_t*)0x7fff001fef0a = t193;
    *(uint8_t*)0x7fff001fef09 = t194;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t195;
    *(uint8_t*)0x7fff001fef36 = t196;
    *(uint8_t*)0x7fff001fef35 = t197;
    *(uint8_t*)0x7fff001fef34 = t198;
    *(uint8_t*)0x7fff001fef33 = t199;
    *(uint8_t*)0x7fff001fef32 = t200;
    *(uint8_t*)0x7fff001fef31 = t201;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t202;
    *(uint8_t*)0x7fff001fef66 = t203;
    *(uint8_t*)0x7fff001fef65 = t204;
    *(uint8_t*)0x7fff001fef64 = t205;
    *(uint8_t*)0x7fff001fef63 = t206;
    *(uint8_t*)0x7fff001fef62 = t207;
    *(uint8_t*)0x7fff001fef61 = t208;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t209;
    *(uint8_t*)0x7fff001fef7e = t210;
    *(uint8_t*)0x7fff001fef7d = t211;
    *(uint8_t*)0x7fff001fef7c = t212;
    *(uint8_t*)0x7fff001fef7b = t213;
    *(uint8_t*)0x7fff001fef7a = t214;
    *(uint8_t*)0x7fff001fef79 = t215;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t216;
    *(uint8_t*)0x7fff001fefbe = t217;
    *(uint8_t*)0x7fff001fefbd = t218;
    *(uint8_t*)0x7fff001fefbc = t219;
    *(uint8_t*)0x7fff001fefbb = t220;
    *(uint8_t*)0x7fff001fefba = t221;
    *(uint8_t*)0x7fff001fefb9 = t222;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803bb2ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801fb1b6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xa2;
    *(uint8_t*)0x7fff001fee46 = 0xe1;
    *(uint8_t*)0x7fff001fee45 = 0xf5;
    *(uint8_t*)0x7fff001fee44 = 0x4c;
    *(uint8_t*)0x7fff001fee43 = 0x29;
    *(uint8_t*)0x7fff001fee42 = 0x5a;
    *(uint8_t*)0x7fff001fee41 = 0x38;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801fb1c7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc4;
    *(uint8_t*)0x7fff001fefde = 0x3d;
    *(uint8_t*)0x7fff001fefdd = 0x71;
    *(uint8_t*)0x7fff001fefdc = 0x29;
    *(uint8_t*)0x7fff001fefdb = 0xbf;
    *(uint8_t*)0x7fff001fefda = 0x13;
    *(uint8_t*)0x7fff001fefd9 = 0xed;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a8414d: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a8415c: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0xa2;
    *(uint8_t*)0x7fff001fea4e = 0xe1;
    *(uint8_t*)0x7fff001fea4d = 0xf5;
    *(uint8_t*)0x7fff001fea4c = 0x4c;
    *(uint8_t*)0x7fff001fea4b = 0x29;
    *(uint8_t*)0x7fff001fea4a = 0x5a;
    *(uint8_t*)0x7fff001fea49 = 0x38;
    *(uint64_t*)0x7fff001fea48 = v2792;

    // 0x180a8416d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t223;
    *(uint8_t*)0x7fff001fed46 = t224;
    *(uint8_t*)0x7fff001fed45 = t225;
    *(uint8_t*)0x7fff001fed44 = t226;
    *(uint8_t*)0x7fff001fed43 = t227;
    *(uint8_t*)0x7fff001fed42 = t228;
    *(uint8_t*)0x7fff001fed41 = t229;
    *(uint64_t*)0x7fff001fed40 = v2807;

    // 0x180a8419b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf14baaef2a0d8c3d;

    // 0x180a8419e: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180a841ae: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf14baaef2a0d8c3e;

    // 0x180a841e0: mov qword ptr [rbp - 0x478], rdx
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x1;
    *(uint8_t*)0x7fff001fe9bb = 0x7f;
    *(uint8_t*)0x7fff001fe9ba = 0xff;
    *(uint8_t*)0x7fff001fe9b9 = 0xb6;
    *(uint64_t*)0x7fff001fe9b8 = v2902;

    // 0x180a841f9: mov qword ptr [rbp - 0x3d8], rdx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v2937;

    // 0x180a84205: mov qword ptr [rbp - 0x2c8], rdx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v2950;

    // 0x180a84211: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v2963;

    // 0x180a84222: mov qword ptr [rbp - 0x388], rdx
    *(uint8_t*)0x7fff001feaaf = t230;
    *(uint8_t*)0x7fff001feaae = t231;
    *(uint8_t*)0x7fff001feaad = t232;
    *(uint8_t*)0x7fff001feaac = t233;
    *(uint8_t*)0x7fff001feaab = t234;
    *(uint8_t*)0x7fff001feaaa = t235;
    *(uint8_t*)0x7fff001feaa9 = t236;
    *(uint64_t*)0x7fff001feaa8 = v2978;

    // 0x180a84231: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = t237;
    *(uint8_t*)0x7fff001feaa6 = t238;
    *(uint8_t*)0x7fff001feaa5 = t239;
    *(uint8_t*)0x7fff001feaa4 = t240;
    *(uint8_t*)0x7fff001feaa3 = t241;
    *(uint8_t*)0x7fff001feaa2 = t242;
    *(uint8_t*)0x7fff001feaa1 = t243;
    *(uint64_t*)0x7fff001feaa0 = v2991;

    // 0x180a84240: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3004;

    // 0x180a8424f: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t244;
    *(uint8_t*)0x7fff001fec46 = t245;
    *(uint8_t*)0x7fff001fec45 = t246;
    *(uint8_t*)0x7fff001fec44 = t247;
    *(uint8_t*)0x7fff001fec43 = t248;
    *(uint8_t*)0x7fff001fec42 = t249;
    *(uint8_t*)0x7fff001fec41 = t250;
    *(uint64_t*)0x7fff001fec40 = v3017;

    // 0x180a8425e: mov qword ptr [rbp - 0x380], rdi
    *(uint8_t*)0x7fff001feab7 = t251;
    *(uint8_t*)0x7fff001feab6 = t252;
    *(uint8_t*)0x7fff001feab5 = t253;
    *(uint8_t*)0x7fff001feab4 = t254;
    *(uint8_t*)0x7fff001feab3 = t255;
    *(uint8_t*)0x7fff001feab2 = t256;
    *(uint8_t*)0x7fff001feab1 = t257;
    *(uint64_t*)0x7fff001feab0 = v3030;

    // 0x180a8426d: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t258;
    *(uint8_t*)0x7fff001fec2e = t259;
    *(uint8_t*)0x7fff001fec2d = t260;
    *(uint8_t*)0x7fff001fec2c = t261;
    *(uint8_t*)0x7fff001fec2b = t262;
    *(uint8_t*)0x7fff001fec2a = t263;
    *(uint8_t*)0x7fff001fec29 = t264;
    *(uint64_t*)0x7fff001fec28 = v3043;

    // 0x180a8427c: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3056;

    // 0x180a8428b: mov qword ptr [rbp - 0x470], rdx
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v3069;

    // 0x180a8429a: mov qword ptr [rbp - 0x468], rdx
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v3082;

    // 0x180a842a9: mov qword ptr [rbp - 0x3e0], rdx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v3095;

    // 0x180a842b5: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3108;

    // 0x180a842c6: mov byte ptr [rdx + rcx], sil
    *(uint8_t*)0x1159 = 0x0;

    // 0x180a84301: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3178;

    // 0x180a8433f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3242;

    // 0x180a8437e: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3306;

    // 0x180a843bc: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v3370;

    // 0x180a843fa: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v3434;

    // 0x180a84425: mov qword ptr [rbp - 0x220], rbx
    *(uint8_t*)0x7fff001fec17 = t265;
    *(uint8_t*)0x7fff001fec16 = t266;
    *(uint8_t*)0x7fff001fec15 = t267;
    *(uint8_t*)0x7fff001fec14 = t268;
    *(uint8_t*)0x7fff001fec13 = t269;
    *(uint8_t*)0x7fff001fec12 = t270;
    *(uint8_t*)0x7fff001fec11 = t271;
    *(uint64_t*)0x7fff001fec10 = v2820;

    // 0x180a8443d: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v3507;

    // 0x180a84451: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xc4;
    *(uint8_t*)0x7fff001fedb6 = 0x3d;
    *(uint8_t*)0x7fff001fedb5 = 0x71;
    *(uint8_t*)0x7fff001fedb4 = 0x29;
    *(uint8_t*)0x7fff001fedb3 = 0xbf;
    *(uint8_t*)0x7fff001fedb2 = 0x13;
    *(uint8_t*)0x7fff001fedb1 = 0xed;
    *(uint64_t*)0x7fff001fedb0 = v2822;

    // 0x180a84463: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = t272;
    *(uint8_t*)0x7fff001feb86 = t273;
    *(uint8_t*)0x7fff001feb85 = t274;
    *(uint8_t*)0x7fff001feb84 = t275;
    *(uint8_t*)0x7fff001feb83 = t276;
    *(uint8_t*)0x7fff001feb82 = t277;
    *(uint8_t*)0x7fff001feb81 = t278;
    *(uint64_t*)0x7fff001feb80 = v3542;

    // 0x180a84474: mov qword ptr [rbp - 0x378], r8
    *(uint8_t*)0x7fff001feabf = t279;
    *(uint8_t*)0x7fff001feabe = t280;
    *(uint8_t*)0x7fff001feabd = t281;
    *(uint8_t*)0x7fff001feabc = t282;
    *(uint8_t*)0x7fff001feabb = t283;
    *(uint8_t*)0x7fff001feaba = t284;
    *(uint8_t*)0x7fff001feab9 = t285;
    *(uint64_t*)0x7fff001feab8 = v2805;

    // 0x180a84499: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2919;

    // 0x180a844bb: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180a844c3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3651;

    // 0x180a844dd: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t286;
    *(uint8_t*)0x7fff001fed1e = t287;
    *(uint8_t*)0x7fff001fed1d = t288;
    *(uint8_t*)0x7fff001fed1c = t289;
    *(uint8_t*)0x7fff001fed1b = t290;
    *(uint8_t*)0x7fff001fed1a = t291;
    *(uint8_t*)0x7fff001fed19 = t292;
    *(uint64_t*)0x7fff001fed18 = v3683;

    // 0x180a844f1: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0xc1;
    *(uint8_t*)0x7fff001feb9e = 0xbe;
    *(uint8_t*)0x7fff001feb9d = 0xcb;
    *(uint8_t*)0x7fff001feb9c = 0x71;
    *(uint8_t*)0x7fff001feb9b = 0xf4;
    *(uint8_t*)0x7fff001feb9a = 0xd0;
    *(uint8_t*)0x7fff001feb99 = 0x52;
    *(uint64_t*)0x7fff001feb98 = v3700;

    // 0x180a84505: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t293;
    *(uint8_t*)0x7fff001feda6 = t294;
    *(uint8_t*)0x7fff001feda5 = t295;
    *(uint8_t*)0x7fff001feda4 = t296;
    *(uint8_t*)0x7fff001feda3 = t297;
    *(uint8_t*)0x7fff001feda2 = t298;
    *(uint8_t*)0x7fff001feda1 = t299;
    *(uint64_t*)0x7fff001feda0 = v3720;

    // 0x180a84519: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v3763;

    // 0x180a84542: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3818;

    // 0x180a8454e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3638;

    // 0x180a8455b: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84569: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84582: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3931;

    // 0x180a845a1: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3971;

    // 0x180a845b8: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a845c1: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a845cf: cmp r13b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a845d9: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a845ee: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v4130;

    // 0x180a84606: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4167;

    // 0x180a8462c: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180a8463c: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180a8466d: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2976;

    // 0x180a84675: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4220;

    // 0x180a8467f: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4356;

    // 0x180a846a3: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4405;

    // 0x180a846c8: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a846dd: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a846e3: mov qword ptr [rbp - 0x460], r12
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x7f;
    *(uint8_t*)0x7fff001fe9d4 = 0xff;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x1f;
    *(uint8_t*)0x7fff001fe9d1 = 0xee;
    *(uint64_t*)0x7fff001fe9d0 = v2673;

    // 0x180a846ee: test r12b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84708: cmp r14b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84712: test r14b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84732: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84735: mov byte ptr [rbp - 0x1e4], bl
    *(uint8_t*)0x7fff001fec4c = 0x0;

    // 0x180a84750: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a8475b: cmp al, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180a8475d: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180a84769: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84776: test r15b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8478c: mov byte ptr [rbp - 0x29], bl
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x180a84797: cmp bl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a847a0: cmp bl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a847ac: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a847b4: mov dword ptr [rbp - 0x1dc], edx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x180a847be: mov dword ptr [rbp - 0x3c4], ebx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint32_t*)0x7fff001fea6c = 0x0;

    // 0x180a847d9: mov dword ptr [rbp - 0x1e0], edx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180a84805: mov dword ptr [rbp - 0x3c0], eax
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint8_t*)0x7fff001fea70 = 0x0;
    *(uint32_t*)0x7fff001fea70 = 0x0;

    // 0x180a84967: mov dword ptr [rbp - 0x230], ebx
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x180a84973: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v5411;

    // 0x180a84980: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180a849a4: mov byte ptr [rbp - 0x9c], bl
    *(uint8_t*)0x7fff001fed94 = 0x0;

    // 0x180a849af: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5507;

    // 0x180a849eb: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v5612;

    // 0x180a84a16: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5672;

    // 0x180a84a30: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84a37: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84a54: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v5770;

    // 0x180a84a8f: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84a98: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84aa3: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84aad: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84ac5: mov dword ptr [rbp - 0x110], r10d
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180a84ad6: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v5995;

    // 0x180a84ae4: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v6015;

    // 0x180a84af6: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v6037;

    // 0x180a84b1c: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v6107;

    // 0x180a84b2d: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v6129;

    // 0x180a84b52: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v6183;

    // 0x180a84b73: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84b87: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84b92: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84bac: cmp r13b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84bb6: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84bdf: mov byte ptr [rbp - 0xa3], dl
    *(uint8_t*)0x7fff001fed8d = 0x0;

    // 0x180a84bed: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84bfd: mov byte ptr [rbp - 0xa4], dil
    *(uint8_t*)0x7fff001fed8c = 0x0;

    // 0x180a84c04: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a84c0e: cmp dil, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180a84c1a: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84c25: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84c3a: mov byte ptr [rbp - 0xa2], cl
    *(uint8_t*)0x7fff001fed8e = 0x0;

    // 0x180a84c48: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a84c51: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84c5d: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a84c71: mov dword ptr [rbp - 0x3b4], edx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint32_t*)0x7fff001fea7c = 0x0;

    // 0x180a84c7b: mov dword ptr [rbp - 0x3b8], eax
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint8_t*)0x7fff001fea78 = 0x0;
    *(uint32_t*)0x7fff001fea78 = 0x0;

    // 0x180a84c85: mov qword ptr [rbp - 0x288], rsi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6673;

    // 0x180a84c98: mov dword ptr [rbp - 0x3bc], eax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint32_t*)0x7fff001fea74 = 0x0;

    // 0x180a84de8: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6934;

    // 0x180a84e03: mov byte ptr [rbp - 0x200], al
    *(uint8_t*)0x7fff001fec30 = 0x0;

    // 0x180a84e10: mov dword ptr [rbp - 0x188], eax
    *(uint32_t*)0x7fff001feca8 = 0xbf13ed60;

    // 0x180a84e30: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180a84f54: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a84f95: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7652;

    // 0x180a85023: cmp al, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a8502c: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180a85055: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7953;

    // 0x180a8507c: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a85097: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x180a8510a: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8303;

    // 0x180a8511c: mov dword ptr [rbp - 0x28c], ecx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x180a8512c: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v8348;

    // 0x180a85138: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v8366;

    // 0x180a85152: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint64_t*)0x7fff001feb88 = v8407;

    // 0x180a85166: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85174: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85192: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8502;

    // 0x180a851ac: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v8538;

    // 0x180a851c0: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a851c9: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a851db: mov qword ptr [rbp - 0x3d0], r14
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v8615;

    // 0x180a851e2: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a851ec: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85200: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v8706;

    // 0x180a85214: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v8743;

    // 0x180a8522d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8779;

    // 0x180a8523b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8799;

    // 0x180a8524d: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v8821;

    // 0x180a85274: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8879;

    // 0x180a85297: mov qword ptr [rbp - 0x360], rax
    *(uint64_t*)0x7fff001fead0 = v8926;

    // 0x180a852be: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a852d3: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a852dd: test r15b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a852f7: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85301: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85323: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85328: mov byte ptr [rbp - 0xa0], al
    *(uint8_t*)0x7fff001fed90 = 0x0;

    // 0x180a8533c: mov byte ptr [rbp - 0xa1], cl
    *(uint8_t*)0x7fff001fed8f = 0x0;

    // 0x180a85347: cmp al, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a85350: cmp cl, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180a8535b: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85367: test r14b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8537e: mov byte ptr [rbp - 0x9f], dl
    *(uint8_t*)0x7fff001fed91 = 0x0;

    // 0x180a8538d: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a85396: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a853a2: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a853be: mov dword ptr [rbp - 0x3a8], edx
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint8_t*)0x7fff001fea88 = 0x0;
    *(uint32_t*)0x7fff001fea88 = 0x0;

    // 0x180a853c8: mov dword ptr [rbp - 0x3ac], eax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint32_t*)0x7fff001fea84 = 0x0;

    // 0x180a853d6: mov qword ptr [rbp - 0x2d8], r11
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v9429;

    // 0x180a853eb: mov dword ptr [rbp - 0x3b0], eax
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint8_t*)0x7fff001fea80 = 0x0;
    *(uint32_t*)0x7fff001fea80 = 0x0;

    // 0x180a85550: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9701;

    // 0x180a8556b: mov byte ptr [rbp - 0x54], dl
    *(uint8_t*)0x7fff001feddc = 0x0;

    // 0x180a855ab: mov dword ptr [rbp - 0x1d8], r11d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x180a855c7: mov dword ptr [rbp - 0x268], ecx
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x180a855dd: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10086;

    // 0x180a855fb: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v10133;

    // 0x180a8561f: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85626: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8563e: mov qword ptr [rbp - 0x1a8], r10
    *(uint64_t*)0x7fff001fec88 = v10238;

    // 0x180a85665: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v10286;

    // 0x180a85679: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85682: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85690: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8569a: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a856ae: mov qword ptr [rbp - 0x370], rdx
    *(uint64_t*)0x7fff001feac0 = v10436;

    // 0x180a856c1: mov qword ptr [rbp - 0x368], rsi
    *(uint64_t*)0x7fff001feac8 = v10471;

    // 0x180a856f0: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v10531;

    // 0x180a8570a: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v10555;

    // 0x180a85713: mov qword ptr [rbp - 0x260], r8
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v10506;

    // 0x180a85757: mov qword ptr [rbp - 0x278], rax
    *(uint64_t*)0x7fff001febb8 = v10657;

    // 0x180a85771: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v10695;

    // 0x180a8578b: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a857a3: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a857ae: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a857c7: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a857d1: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a857fd: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85803: mov byte ptr [rbp - 0x9d], al
    *(uint8_t*)0x7fff001fed93 = 0x0;

    // 0x180a85815: mov byte ptr [rbp - 0x1d8], dl
    *(uint8_t*)0x7fff001fec58 = 0x0;

    // 0x180a8581b: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85827: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8583c: mov byte ptr [rbp - 0x9e], al
    *(uint8_t*)0x7fff001fed92 = 0x0;

    // 0x180a85842: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8584d: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v11025;

    // 0x180a85859: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8586c: cmp r9b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a85877: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85887: cmp dl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85895: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a858b4: mov dword ptr [rbp - 0x3a0], edx
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint8_t*)0x7fff001fea90 = 0x0;
    *(uint32_t*)0x7fff001fea90 = 0x0;

    // 0x180a858be: mov dword ptr [rbp - 0x3a4], eax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint32_t*)0x7fff001fea8c = 0x0;

    // 0x180a858d4: mov dword ptr [rbp - 0x1d4], eax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x180a85a3f: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11482;

    // 0x180a85a62: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180a85a8c: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x180a85bfd: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12194;

    // 0x180a85c3c: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v12278;

    // 0x180a85cb7: cmp dl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85cc9: cmp r15b, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85cd0: test al, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a85cdc: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85cf9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12597;

    // 0x180a85d85: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v12851;

    // 0x180a85dfc: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85e0e: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85e18: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85e32: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85e3e: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85e66: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85e7a: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85e89: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85e9f: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85ea8: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x180a85eb1: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85ec8: cmp r11b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a85ed2: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85ee2: cmp sil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85ef4: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a85f0d: mov dword ptr [rbp - 0x260], edx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x180a85f17: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v13464;

    // 0x180a85f2f: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v13500;

    // 0x180a8609a: mov dword ptr [rbp - 0x68], r10d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180a860aa: mov byte ptr [rbp - 0xd0], al
    *(uint8_t*)0x7fff001fed60 = 0x0;

    // 0x180a860c3: mov byte ptr [rbp - 0xc], cl
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x180a860d5: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint64_t*)0x7fff001fead8 = v14021;

    // 0x180a860fd: mov qword ptr [rbp - 0x258], rax
    *(uint64_t*)0x7fff001febd8 = v14066;

    // 0x180a86133: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8613a: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86157: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v14192;

    // 0x180a86184: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8618e: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8619c: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a861a9: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a861cb: mov dword ptr [rbp - 0x148], edi
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x180a861d8: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v14398;

    // 0x180a861e6: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v14418;

    // 0x180a86239: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86253: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8625e: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86281: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8628c: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a862b0: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a862ca: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a862d6: cmp r10b, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180a862e5: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a862f5: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86318: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a86329: cmp dil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86338: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8634b: mov dword ptr [rbp - 0x39c], edx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint32_t*)0x7fff001fea94 = 0x0;

    // 0x180a86355: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v14971;

    // 0x180a86360: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v14984;

    // 0x180a86377: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v15020;

    // 0x180a864d2: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v15267;

    // 0x180a864f3: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180a86540: cmp byte ptr [rbp - 6], cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8654a: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86566: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v15617;

    // 0x180a86582: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8658c: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8659a: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a865a4: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a865bb: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v15783;

    // 0x180a865ce: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v15813;

    // 0x180a865f3: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v15838;

    // 0x180a86713: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180a8676d: mov qword ptr [rbp - 0x448], rdx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v16335;

    // 0x180a86806: cmp al, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a8680f: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180a8683b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16638;

    // 0x180a86862: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a8687d: mov dword ptr [rbp - 0x1d0], ecx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x180a868b7: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v16905;

    // 0x180a86909: mov byte ptr [rbp - 0x330], al
    *(uint8_t*)0x7fff001feb00 = 0x0;

    // 0x180a86937: mov byte ptr [rbp - 0x328], cl
    *(uint8_t*)0x7fff001feb08 = 0x0;

    // 0x180a8699d: mov byte ptr [rbp - 0x320], al
    *(uint8_t*)0x7fff001feb10 = 0x0;

    // 0x180a869d4: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v17332;

    // 0x180a869e4: mov dword ptr [rbp - 0x240], r8d
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x180a86a06: mov dword ptr [rbp - 0x250], r8d
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x180a86a1f: mov dword ptr [rbp - 0x348], ecx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x180a86a27: mov dword ptr [rbp - 0x338], edx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x180a86a31: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v17444;

    // 0x180a86a60: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86a6d: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86a8b: mov byte ptr [rbp - 0x238], al
    *(uint8_t*)0x7fff001febf8 = 0x0;

    // 0x180a86aa5: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86aaf: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86abb: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86ac6: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86ae2: mov qword ptr [rbp - 0x1c8], rsi
    *(uint64_t*)0x7fff001fec68 = v17724;

    // 0x180a86af0: mov dword ptr [rbp - 0x2a8], r14d
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x180a86b04: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17782;

    // 0x180a86b1a: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v17816;

    // 0x180a86b79: cmp r13b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86b8e: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86b99: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86bb1: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86bbd: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86be7: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86bf8: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86c04: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86c1b: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86c26: mov dword ptr [rbp - 0x1cc], r14d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x180a86c35: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86c43: cmp bl, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a86c53: cmp bl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86c59: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86c6b: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86c87: mov dword ptr [rbp - 0x358], esi
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x180a86c91: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v18359;

    // 0x180a86ca7: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v18395;

    // 0x180a86e08: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18656;

    // 0x180a86e13: mov byte ptr [rbp - 0x318], al
    *(uint8_t*)0x7fff001feb18 = 0x0;

    // 0x180a86e40: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v18900;

    // 0x180a86e6c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18951;

    // 0x180a86e7f: mov dword ptr [rbp - 0x310], ecx
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x180a86eb4: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86eb9: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86ed9: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v19126;

    // 0x180a86f06: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86f0e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86f17: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86f23: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86f40: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19299;

    // 0x180a86f51: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v19336;

    // 0x180a86f62: mov qword ptr [rbp - 0x308], rdi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v19358;

    // 0x180a86fa7: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86fc1: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86fcc: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86feb: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a86ff6: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a87029: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a8703a: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a87047: cmp r13b, sil
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180a87054: cmp r13b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a87061: test r12b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a87081: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a8708b: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a87098: test r15b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a870ad: mov dword ptr [rbp - 0x398], edx
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint8_t*)0x7fff001fea98 = 0x0;
    *(uint32_t*)0x7fff001fea98 = 0x0;

    // 0x180a870b6: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v19898;

    // 0x180a870c2: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v19911;

    // 0x180a870d6: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v19945;

    // 0x180a87237: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20192;

    // 0x180a8726c: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180a873d4: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v20848;

    // 0x180a87460: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a87468: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180a87494: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21149;

    // 0x180a874be: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180a874d9: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21282;

    // 0x180a87627: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a87635: cmp ecx, dword ptr [rbp - 0x348]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a876bd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t300;
    *(uint8_t*)0x7fff001feda6 = t301;
    *(uint8_t*)0x7fff001feda5 = t302;
    *(uint8_t*)0x7fff001feda4 = t303;
    *(uint8_t*)0x7fff001feda3 = t304;
    *(uint8_t*)0x7fff001feda2 = t305;
    *(uint8_t*)0x7fff001feda1 = t306;
    *(uint64_t*)0x7fff001feda0 = v21954;

    // 0x180a87700: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t307;
    *(uint8_t*)0x7fff001fedee = t308;
    *(uint8_t*)0x7fff001feded = t309;
    *(uint8_t*)0x7fff001fedec = t310;
    *(uint8_t*)0x7fff001fedeb = t311;
    *(uint8_t*)0x7fff001fedea = t312;
    *(uint8_t*)0x7fff001fede9 = t313;
    *(uint64_t*)0x7fff001fede8 = v22032;

    // 0x180a87708: mov dword ptr [rbp - 0x98], r10d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = t314;

    // 0x180a87740: mov qword ptr [rbp - 0x1f8], r11
    *(uint8_t*)0x7fff001fec3f = t315;
    *(uint8_t*)0x7fff001fec3e = t316;
    *(uint8_t*)0x7fff001fec3d = t317;
    *(uint8_t*)0x7fff001fec3c = t318;
    *(uint8_t*)0x7fff001fec3b = t319;
    *(uint8_t*)0x7fff001fec3a = t320;
    *(uint8_t*)0x7fff001fec39 = t321;
    *(uint64_t*)0x7fff001fec38 = v21991;

    // 0x180a87759: mov dword ptr [rbp - 0x2f0], eax
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = t322;
    *(uint32_t*)0x7fff001feb40 = t323;

    // 0x180a87794: mov dword ptr [rcx + r15], r9d
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint8_t*)0x7fff001fea30 = 0x0;
    *(uint32_t*)0x7fff001fea30 = 0x0;

    // 0x180a8779f: mov r9d, eax
    *(bytes<0>*)<sym> = t323;

    // 0x180a877a2: and r9d, r10d
    *(bytes<0>*)<sym> = t324;

    // 0x180a877ba: mov dword ptr [rbp - 0x2e8], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = t325;
    *(uint32_t*)0x7fff001feb48 = t326;

    // 0x180a877d3: and r9d, eax
    *(bytes<0>*)<sym> = t327;

    // 0x180a877e4: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t328;
    *(uint8_t*)0x7fff001fecae = t329;
    *(uint8_t*)0x7fff001fecad = t330;
    *(uint8_t*)0x7fff001fecac = t331;
    *(uint8_t*)0x7fff001fecab = t332;
    *(uint8_t*)0x7fff001fecaa = t333;
    *(uint8_t*)0x7fff001feca9 = t334;
    *(uint64_t*)0x7fff001feca8 = v22283;

    // 0x180a8780d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22341;

    // 0x180a87836: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x6b;
    *(uint8_t*)0x7fff001fede6 = 0xa5;
    *(uint8_t*)0x7fff001fede5 = 0xf;
    *(uint8_t*)0x7fff001fede4 = 0xc8;
    *(uint8_t*)0x7fff001fede3 = 0x98;
    *(uint8_t*)0x7fff001fede2 = 0x1a;
    *(uint8_t*)0x7fff001fede1 = 0xd3;
    *(uint64_t*)0x7fff001fede0 = v22388;

    // 0x180a8784a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t335;
    *(uint8_t*)0x7fff001fee16 = t336;
    *(uint8_t*)0x7fff001fee15 = t337;
    *(uint8_t*)0x7fff001fee14 = t338;
    *(uint8_t*)0x7fff001fee13 = t339;
    *(uint8_t*)0x7fff001fee12 = t340;
    *(uint8_t*)0x7fff001fee11 = t341;
    *(uint64_t*)0x7fff001fee10 = v22416;

    // 0x180a878a5: cmp rsi, rdx
    *(bytes<0>*)<sym> = t342;

    // 0x180a878a8: adc r11d, 0
    *(bytes<0>*)<sym> = t343;

    // 0x180a878ac: cmp rdi, 1
    *(bytes<0>*)<sym> = t344;

    // 0x180a878b3: adc r14d, -1
    *(bytes<0>*)<sym> = t345;

    // 0x180a878b7: sub r14d, ecx
    *(bytes<0>*)<sym> = t346;

    // 0x180a878bd: cmp rax, rdi
    *(bytes<0>*)<sym> = t347;

    // 0x180a878c0: adc r14d, 0
    *(bytes<0>*)<sym> = t348;

    // 0x180a878e8: mov ecx, ebx
    *(bytes<0>*)<sym> = t349;

    // 0x180a8790e: mov ecx, ebx
    *(bytes<0>*)<sym> = t349;

    // 0x180a87934: mov ecx, ebx
    *(bytes<0>*)<sym> = t349;

    // 0x180a87957: mov ecx, ebx
    *(bytes<0>*)<sym> = t349;

    // 0x180a87966: shr r8d, 0x1e
    *(bytes<0>*)<sym> = t350;

    // 0x180a8796a: and r8d, 1
    *(bytes<0>*)<sym> = t351;

    // 0x180a87972: shr r11d, 0x1e
    *(bytes<0>*)<sym> = t352;

    // 0x180a87976: and r11d, 1
    *(bytes<0>*)<sym> = t353;
```
