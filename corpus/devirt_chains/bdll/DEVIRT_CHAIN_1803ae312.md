# Devirtualized pseudocode — chain bdll_1803ae312

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ae312` |
| seed | `0x484bef7140973073` |
| insns_emulated | `10000` |
| expected_insns | `2531` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x39de` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2278 |
| raw mem_writes | 17012 |
| stmts after lifting | 19290 |
| constant-only writes before fold | 18065 |
| constant-only writes after fold  | 18065 |
| byte-stores coalesced | 223 |
| stmts killed by DCE | 17029 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x39e0
```

## CSE common sub-expressions

```
    t1 = (v10962 ^ v10958)
    t2 = (v10964 * v10958)
    t3 = (v10975 >> 0x3c)
    t4 = (v10984 >> 0x20)
    t5 = (v10986 >> (zext<64>(extract<7:0>(v10977)) & 0x3f))
    t6 = (v11002 ^ v11000)
    t7 = (v11004 * v11000)
    t8 = (v11015 >> 0x3c)
    t9 = (v11024 >> 0x20)
   t10 = (v11026 >> (zext<64>(extract<7:0>(v11017)) & 0x3f))
   t11 = (v10993 ^ v10971)
   t12 = (v11040 * v10958)
   t13 = (v11033 ^ v11011)
   t14 = (v11051 * v11000)
   t15 = (v11047 ^ v11058)
   t16 = concat(0x0, ((v11108 == 1) ? 0x1 : 0x0))
   t17 = (v11121 ^ v11119)
   t18 = (v11123 * v11119)
   t19 = (v11134 >> 0x3c)
   t20 = (v11143 >> 0x20)
   t21 = (v11145 >> (zext<64>(extract<7:0>(v11136)) & 0x3f))
   t22 = (v11152 ^ v11130)
   t23 = (v11159 * v11119)
   t24 = (v11166 ^ v11058)
   t25 = concat(0x0, ((v11192 == 1) ? 0x1 : 0x0))
   t26 = (v11198 ^ v11196)
   t27 = (v11200 * v11196)
   t28 = (v11211 >> 0x3c)
   t29 = (v11220 >> 0x20)
   t30 = (v11222 >> (zext<64>(extract<7:0>(v11213)) & 0x3f))
   t31 = (v11229 ^ v11207)
   t32 = (v11236 * v11196)
   t33 = (v11243 ^ v11058)
   t34 = concat(0x0, ((v11262 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v11268)
   t36 = (v10960 ^ v11285)
   t37 = (v11287 * v11285)
   t38 = (v11298 >> 0x3c)
   t39 = (v11307 >> 0x20)
   t40 = (v11309 >> (zext<64>(extract<7:0>(v11300)) & 0x3f))
   t41 = (v11316 ^ v11294)
   t42 = (v11323 * v11285)
   t43 = (v11330 ^ v11058)
   t44 = (v11378 + v11370)
   t45 = (v11613 * v11615)
   t46 = (v11674 * v11668)
   t47 = (v11676 + v11617)
   t48 = (v11666 * v11672)
   t49 = (v11688 + v3798)
   t50 = (v11668 * v11611)
   t51 = (v11700 + v11692)
   t52 = (v11853 - v11855)
   t53 = (v11892 - v11869)
   t54 = (v11902 + v11894)
   t55 = (v11888 - v11918)
   t56 = (v11976 + v11926)
   t57 = (v12085 - v12127)
   t58 = (v12143 + v12135)
   t59 = (v12208 * v12210)
   t60 = zext<?>(v12218)
   t61 = zext<?>(v12221)
   t62 = (v12229 >> 0x26)
   t63 = zext<?>(v12238)
   t64 = (v12246 & v12212)
   t65 = (v12212 >> 0x23)
   t66 = zext<?>(v12262)
   t67 = zext<?>(v12265)
   t68 = zext<?>(v12273)
   t69 = zext<?>(v12276)
   t70 = zext<?>(v12284)
   t71 = zext<?>(v12292)
   t72 = (v12293 + (v12248 * 0x8))
   t73 = zext<?>(v12310)
   t74 = (v12311 << 0x26)
   t75 = (v12332 | v12300)
   t76 = (v12346 * v12339)
   t77 = -(v12210)
   t78 = (v12625 + v12604)
   t79 = (v12627 + v12618)
   t80 = (v12645 + v12604)
   t81 = (v12671 + v12663)
   t82 = (v12725 * v12612)
   t83 = (v13036 - v13049)
   t84 = (v13045 - v13063)
   t85 = (v13087 - v13063)
   t86 = (v13110 + v13102)
   t87 = (v13385 * v13387)
   t88 = (v13393 * v13387)
   t89 = (v13387 - v13371)
   t90 = (v13399 + v13407)
   t91 = (v13407 - v13411)
   t92 = (v13389 + v13415)
   t93 = (v13395 + v13415)
   t94 = (v13415 + v13399)
   t95 = (v13423 - v13371)
   t96 = (v13431 - v13371)
   t97 = (v13411 + v13371)
   t98 = (v13519 + v13511)
   t99 = (v15733 - v15731)
  t100 = (v15735 + v15743)
  t101 = (v15897 * v15731)
  t102 = (v16134 + v11334)
  t103 = extract<63:56>(v2059)
  t104 = extract<55:48>(v2059)
  t105 = extract<47:40>(v2059)
  t106 = extract<39:32>(v2059)
  t107 = extract<31:24>(v2059)
  t108 = extract<23:16>(v2059)
  t109 = extract<15:8>(v2059)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2049)
  t132 = extract<55:48>(v2049)
  t133 = extract<47:40>(v2049)
  t134 = extract<39:32>(v2049)
  t135 = extract<31:24>(v2049)
  t136 = extract<23:16>(v2049)
  t137 = extract<15:8>(v2049)
  t138 = extract<63:56>(v2055)
  t139 = extract<55:48>(v2055)
  t140 = extract<47:40>(v2055)
  t141 = extract<39:32>(v2055)
  t142 = extract<31:24>(v2055)
  t143 = extract<23:16>(v2055)
  t144 = extract<15:8>(v2055)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2051)
  t153 = extract<55:48>(v2051)
  t154 = extract<47:40>(v2051)
  t155 = extract<39:32>(v2051)
  t156 = extract<31:24>(v2051)
  t157 = extract<23:16>(v2051)
  t158 = extract<15:8>(v2051)
  t159 = extract<63:56>(v2247)
  t160 = extract<55:48>(v2247)
  t161 = extract<47:40>(v2247)
  t162 = extract<39:32>(v2247)
  t163 = extract<31:24>(v2247)
  t164 = extract<23:16>(v2247)
  t165 = extract<15:8>(v2247)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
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
  t201 = extract<63:56>(v2963)
  t202 = extract<55:48>(v2963)
  t203 = extract<47:40>(v2963)
  t204 = extract<39:32>(v2963)
  t205 = extract<31:24>(v2963)
  t206 = extract<23:16>(v2963)
  t207 = extract<15:8>(v2963)
  t208 = extract<63:56>(v2989)
  t209 = extract<55:48>(v2989)
  t210 = extract<47:40>(v2989)
  t211 = extract<39:32>(v2989)
  t212 = extract<31:24>(v2989)
  t213 = extract<23:16>(v2989)
  t214 = extract<15:8>(v2989)
  t215 = extract<63:56>(v3002)
  t216 = extract<55:48>(v3002)
  t217 = extract<47:40>(v3002)
  t218 = extract<39:32>(v3002)
  t219 = extract<31:24>(v3002)
  t220 = extract<23:16>(v3002)
  t221 = extract<15:8>(v3002)
  t222 = extract<63:56>(v3015)
  t223 = extract<55:48>(v3015)
  t224 = extract<47:40>(v3015)
  t225 = extract<39:32>(v3015)
  t226 = extract<31:24>(v3015)
  t227 = extract<23:16>(v3015)
  t228 = extract<15:8>(v3015)
  t229 = extract<63:56>(v3041)
  t230 = extract<55:48>(v3041)
  t231 = extract<47:40>(v3041)
  t232 = extract<39:32>(v3041)
  t233 = extract<31:24>(v3041)
  t234 = extract<23:16>(v3041)
  t235 = extract<15:8>(v3041)
  t236 = extract<63:56>(v3067)
  t237 = extract<55:48>(v3067)
  t238 = extract<47:40>(v3067)
  t239 = extract<39:32>(v3067)
  t240 = extract<31:24>(v3067)
  t241 = extract<23:16>(v3067)
  t242 = extract<15:8>(v3067)
  t243 = (v11086 - v11093)
  t244 = (v11170 - v11177)
  t245 = (v11247 - v11254)
  t246 = (extract<31:0>(v11266) & extract<31:0>(v11194))
  t247 = extract<63:56>(v11334)
  t248 = extract<55:48>(v11334)
  t249 = extract<47:40>(v11334)
  t250 = extract<39:32>(v11334)
  t251 = extract<31:24>(v11334)
  t252 = extract<23:16>(v11334)
  t253 = extract<15:8>(v11334)
  t254 = extract<63:56>(v11528)
  t255 = extract<55:48>(v11528)
  t256 = extract<47:40>(v11528)
  t257 = extract<39:32>(v11528)
  t258 = extract<31:24>(v11528)
  t259 = extract<23:16>(v11528)
  t260 = extract<15:8>(v11528)
  t261 = extract<63:56>(v11716)
  t262 = extract<55:48>(v11716)
  t263 = extract<47:40>(v11716)
  t264 = extract<39:32>(v11716)
  t265 = extract<31:24>(v11716)
  t266 = extract<23:16>(v11716)
  t267 = extract<15:8>(v11716)
  t268 = extract<63:56>(v12187)
  t269 = extract<55:48>(v12187)
  t270 = extract<47:40>(v12187)
  t271 = extract<39:32>(v12187)
  t272 = extract<31:24>(v12187)
  t273 = extract<23:16>(v12187)
  t274 = extract<15:8>(v12187)
  t275 = extract<31:0>(v12212)
  t276 = (v12218 & 0x7ffff)
  t277 = (extract<31:0>(v12231) & 0x7ffff)
  t278 = extract<31:0>(v12255)
  t279 = (v12262 & 0x7)
  t280 = extract<31:0>((v12266 + (v12239 * 0x8)))
  t281 = (extract<31:0>(v12255) & 0x3c00000)
  t282 = (v12276 | v12273)
  t283 = (v12221 << 0x3)
  t284 = (v12300 - v12293)
  t285 = (v12284 + zext<?>(v12304))
  t286 = extract<63:56>(v12571)
  t287 = extract<55:48>(v12571)
  t288 = extract<47:40>(v12571)
  t289 = extract<39:32>(v12571)
  t290 = extract<31:24>(v12571)
  t291 = extract<23:16>(v12571)
  t292 = extract<15:8>(v12571)
  t293 = extract<63:56>(v12793)
  t294 = extract<55:48>(v12793)
  t295 = extract<47:40>(v12793)
  t296 = extract<39:32>(v12793)
  t297 = extract<31:24>(v12793)
  t298 = extract<23:16>(v12793)
  t299 = extract<15:8>(v12793)
  t300 = extract<63:56>(v13204)
  t301 = extract<55:48>(v13204)
  t302 = extract<47:40>(v13204)
  t303 = extract<39:32>(v13204)
  t304 = extract<31:24>(v13204)
  t305 = extract<23:16>(v13204)
  t306 = extract<15:8>(v13204)
  t307 = extract<63:56>(v13533)
  t308 = extract<55:48>(v13533)
  t309 = extract<47:40>(v13533)
  t310 = extract<39:32>(v13533)
  t311 = extract<31:24>(v13533)
  t312 = extract<23:16>(v13533)
  t313 = extract<15:8>(v13533)
  t314 = extract<63:56>(v15322)
  t315 = extract<55:48>(v15322)
  t316 = extract<47:40>(v15322)
  t317 = extract<39:32>(v15322)
  t318 = extract<31:24>(v15322)
  t319 = extract<23:16>(v15322)
  t320 = extract<15:8>(v15322)
  t321 = extract<63:56>(v15335)
  t322 = extract<55:48>(v15335)
  t323 = extract<47:40>(v15335)
  t324 = extract<39:32>(v15335)
  t325 = extract<31:24>(v15335)
  t326 = extract<23:16>(v15335)
  t327 = extract<15:8>(v15335)
  t328 = extract<63:56>(v15348)
  t329 = extract<55:48>(v15348)
  t330 = extract<47:40>(v15348)
  t331 = extract<39:32>(v15348)
  t332 = extract<31:24>(v15348)
  t333 = extract<23:16>(v15348)
  t334 = extract<15:8>(v15348)
  t335 = extract<63:56>(v15374)
  t336 = extract<55:48>(v15374)
  t337 = extract<47:40>(v15374)
  t338 = extract<39:32>(v15374)
  t339 = extract<31:24>(v15374)
  t340 = extract<23:16>(v15374)
  t341 = extract<15:8>(v15374)
  t342 = extract<63:56>(v15387)
  t343 = extract<55:48>(v15387)
  t344 = extract<47:40>(v15387)
  t345 = extract<39:32>(v15387)
  t346 = extract<31:24>(v15387)
  t347 = extract<23:16>(v15387)
  t348 = extract<15:8>(v15387)
  t349 = extract<63:56>(v15400)
  t350 = extract<55:48>(v15400)
  t351 = extract<47:40>(v15400)
  t352 = extract<39:32>(v15400)
  t353 = extract<31:24>(v15400)
  t354 = extract<23:16>(v15400)
  t355 = extract<15:8>(v15400)
  t356 = extract<63:56>(v15426)
  t357 = extract<55:48>(v15426)
  t358 = extract<47:40>(v15426)
  t359 = extract<39:32>(v15426)
  t360 = extract<31:24>(v15426)
  t361 = extract<23:16>(v15426)
  t362 = extract<15:8>(v15426)
  t363 = extract<63:56>(v15953)
  t364 = extract<55:48>(v15953)
  t365 = extract<47:40>(v15953)
  t366 = extract<39:32>(v15953)
  t367 = extract<31:24>(v15953)
  t368 = extract<23:16>(v15953)
  t369 = extract<15:8>(v15953)
  t370 = extract<63:56>(v16142)
  t371 = extract<55:48>(v16142)
  t372 = extract<47:40>(v16142)
  t373 = extract<39:32>(v16142)
  t374 = extract<31:24>(v16142)
  t375 = extract<23:16>(v16142)
  t376 = extract<15:8>(v16142)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bf38c7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809a3c47: mov rbp, rsp
    rbp = v2770;

    // 0x1809a3c51: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809a3c5c: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1809a3c68: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1809a3c74: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1809a3c7c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1809a3caf: mov r11, rcx
    r11 = v2882;

    // 0x1809a3cb9: mov rcx, r10
    rcx = v2831;

    // 0x1809a3ccf: mov r8, rcx
    r8 = v2890;

    // 0x1809a3cf9: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1809a3d09: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1809a3d27: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1809a3d36: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1809a3d45: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1809a3d60: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1809a3d6f: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1809a3d7e: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1809a3ea2: mov rax, qword ptr [rcx + r9]
    rax = v3264;

    // 0x1809a3ec2: mov rcx, rsi
    rcx = v2946;

    // 0x1809a3ec8: mov rsi, r9
    rsi = v2886;

    // 0x1809a3f14: mov r9, rdx
    r9 = v3483;

    // 0x1809a3f1e: mov rcx, rsi
    rcx = v3403;

    // 0x1809a3f49: mov r11, rdi
    r11 = v2833;

    // 0x1809a3f7c: mov rcx, qword ptr [rax + rsi]
    rcx = v3356;

    // 0x1809a3f80: mov rsi, rcx
    rsi = v3631;

    // 0x1809a3f91: mov rax, rcx
    rax = v3635;

    // 0x1809a3f97: mov rdi, rax
    rdi = v3646;

    // 0x1809a3f9a: mov r8, rdx
    r8 = v3647;

    // 0x1809a3fc3: mov rax, rsi
    rax = v3675;

    // 0x1809a3fc9: mov r9, rdx
    r9 = v3687;

    // 0x1809a3fcc: mov r14, rax
    r14 = v3686;

    // 0x1809a3fe1: mov rsi, r14
    rsi = v3695;

    // 0x1809a3ff1: mov rdi, r14
    rdi = v3695;

    // 0x1809a4011: mov r11, rdi
    r11 = v3769;

    // 0x1809a401a: mov rcx, r14
    rcx = v3695;

    // 0x1809a4043: mov r8, r11
    r8 = v3798;

    // 0x1809a4046: mov rdx, r11
    rdx = v3798;

    // 0x1809a40f9: mov rdx, r8
    rdx = v4143;

    // 0x1809a4103: mov rcx, rdx
    rcx = v4161;

    // 0x1809a410a: mov rsi, rdx
    rsi = v4161;

    // 0x1809a4117: mov rbx, rsi
    rbx = v4190;

    // 0x1809a4124: mov rsi, r8
    rsi = v4143;

    // 0x1809a412e: mov rcx, rsi
    rcx = v4210;

    // 0x1809a4135: mov rdi, rsi
    rdi = v4210;

    // 0x1809a416d: mov rsi, r8
    rsi = v4143;

    // 0x1809a417e: mov rcx, rsi
    rcx = v4312;

    // 0x1809a4185: mov rdi, rsi
    rdi = v4312;

    // 0x1809a41cb: mov rsi, r8
    rsi = v4143;

    // 0x1809a41d5: mov rcx, rsi
    rcx = v4426;

    // 0x1809a41dc: mov rdi, rsi
    rdi = v4426;

    // 0x1809a4217: mov r14, qword ptr [rbp - 0x18]
    r14 = v3612;

    // 0x1809a421f: mov r12, qword ptr [rbp - 0x30]
    r12 = v3539;

    // 0x1809a4223: lea rax, [r14 + r12]
    rax = v4531;

    // 0x1809a422a: sub rax, r13
    rax = v4535;

    // 0x1809a423e: add r15, r13
    r15 = v4561;

    // 0x1809a4241: mov r8, qword ptr [rbp - 0x90]
    r8 = v2884;

    // 0x1809a424c: add r15, rcx
    r15 = v4569;

    // 0x1809a4267: mov r13, qword ptr [rbp - 0x28]
    r13 = v2833;

    // 0x1809a4275: mov rdx, r11
    rdx = v4606;

    // 0x1809a4288: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3453;

    // 0x1809a428c: or rdx, r8
    rdx = v4628;

    // 0x1809a428f: imul rax, rdx
    rax = v4620;

    // 0x1809a4293: mov rdi, rdx
    rdi = v4630;

    // 0x1809a42a6: mov rsi, r11
    rsi = v4606;

    // 0x1809a42b9: imul rcx, rdi
    rcx = v4672;

    // 0x1809a42bd: mov r9, rdi
    r9 = v4641;

    // 0x1809a42d0: mov rdi, r13
    rdi = v4597;

    // 0x1809a42d3: mov rsi, r11
    rsi = v4606;

    // 0x1809a42e6: imul r10, r9
    r10 = v4717;

    // 0x1809a42fe: mov rsi, r11
    rsi = v4606;

    // 0x1809a4311: imul r10, r9
    r10 = v4769;

    // 0x1809a4329: mov rsi, r11
    rsi = v4606;

    // 0x1809a433c: imul r10, r9
    r10 = v4821;

    // 0x1809a435b: mov rsi, r11
    rsi = v4606;

    // 0x1809a436e: imul r10, r9
    r10 = v4884;

    // 0x1809a4379: mov r13, qword ptr [rbp - 0x38]
    r13 = v3028;

    // 0x1809a437d: mov rdx, r13
    rdx = v4915;

    // 0x1809a438b: mov rsi, r12
    rsi = v4531;

    // 0x1809a4395: sub rsi, rdx
    rsi = v4933;

    // 0x1809a4398: mov r10, rsi
    r10 = v4941;

    // 0x1809a43a8: add rsi, r14
    rsi = v4953;

    // 0x1809a43ab: add rdx, r11
    rdx = v4606;

    // 0x1809a43b5: mov r15, r8
    r15 = v4577;

    // 0x1809a43fd: mov rdi, rbx
    rdi = v4593;

    // 0x1809a4410: mov r10, rbx
    r10 = v4593;

    // 0x1809a4413: mov r14, rbx
    r14 = v4593;

    // 0x1809a444f: mov r9, r14
    r9 = v5104;

    // 0x1809a44e4: add rcx, rax
    rcx = v5377;

    // 0x1809a44f8: mov r9, r13
    r9 = v4915;

    // 0x1809a4509: mov rsi, r13
    rsi = v4915;

    // 0x1809a450c: mov r10, r13
    r10 = v4915;

    // 0x1809a4534: mov rax, r13
    rax = v5504;

    // 0x1809a453a: mov r11, qword ptr [rbp - 0x10]
    r11 = v4684;

    // 0x1809a453e: imul rax, r11
    rax = v5508;

    // 0x1809a4549: mov rax, qword ptr [rbp - 0x28]
    rax = v2833;

    // 0x1809a4574: mov r10, rcx
    r10 = v5591;

    // 0x1809a4587: mov rbx, r8
    rbx = v5301;

    // 0x1809a4590: mov r9, rsi
    r9 = v5613;

    // 0x1809a459e: mov rdx, r13
    rdx = v5504;

    // 0x1809a45a4: imul rdx, r11
    rdx = v5668;

    // 0x1809a45b6: mov r13, rdi
    r13 = v5305;

    // 0x1809a4676: mov r11, qword ptr [rbp - 0x30]
    r11 = v5301;

    // 0x1809a4681: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5613;

    // 0x1809a470c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4729;

    // 0x1809a4730: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3028;

    // 0x1809a4749: mov rdx, qword ptr [rbp - 8]
    rdx = v5443;

    // 0x1809a4757: mov rdi, rdx
    rdi = v6339;

    // 0x1809a476b: mov rdx, rsi
    rdx = v6301;

    // 0x1809a477a: mov rsi, rdx
    rsi = v6370;

    // 0x1809a47a4: mov rax, rdx
    rax = v6412;

    // 0x1809a47b2: add rdx, rax
    rdx = v6438;

    // 0x1809a47b5: mov rax, rcx
    rax = v6249;

    // 0x1809a47c1: mov r9, rdx
    r9 = v6442;

    // 0x1809a47c4: mov rsi, rcx
    rsi = v6249;

    // 0x1809a47d9: imul rax, qword ptr [rbp - 0x10]
    rax = v6487;

    // 0x1809a47e7: mov r12, rsi
    r12 = v6465;

    // 0x1809a4895: mov rax, r12
    rax = v6512;

    // 0x1809a48a6: mov r12, r9
    r12 = v6463;

    // 0x1809a493d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4781;

    // 0x1809a4965: mov rax, qword ptr [rbp - 0x38]
    rax = v3028;

    // 0x1809a497e: mov rsi, qword ptr [rbp - 8]
    rsi = v5443;

    // 0x1809a498f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4844;

    // 0x1809a49a0: mov rdi, rsi
    rdi = v7190;

    // 0x1809a49aa: mov rax, rcx
    rax = v7181;

    // 0x1809a49b0: mov rcx, rdx
    rcx = v7080;

    // 0x1809a49b8: mov r11, rcx
    r11 = v7214;

    // 0x1809a49bf: mov rsi, rax
    rsi = v7210;

    // 0x1809a49d4: imul rax, qword ptr [rbp - 0x10]
    rax = v7266;

    // 0x1809a49e2: mov r14, rsi
    r14 = v7244;

    // 0x1809a4abf: mov rax, qword ptr [rbp - 0x18]
    rax = v7214;

    // 0x1809a4aca: mov rax, qword ptr [rbp - 0xb8]
    rax = v7244;

    // 0x1809a4b58: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4896;

    // 0x1809a4b99: mov rax, qword ptr [rbp - 0x38]
    rax = v3028;

    // 0x1809a4bb2: mov rcx, qword ptr [rbp - 8]
    rcx = v5443;

    // 0x1809a4bd1: imul rax, qword ptr [rbp - 0x10]
    rax = v8036;

    // 0x1809a4bf2: mov rdx, rax
    rdx = v8068;

    // 0x1809a4c2c: add rcx, rsi
    rcx = v8130;

    // 0x1809a4c2f: mov rsi, rdi
    rsi = v7864;

    // 0x1809a4c3b: mov r10, rcx
    r10 = v8138;

    // 0x1809a4c4f: mov r12, rdi
    r12 = v7864;

    // 0x1809a4d32: mov r9, qword ptr [rbp - 0x48]
    r9 = v7864;

    // 0x1809a4d3c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8138;

    // 0x1809a4d43: mov rdx, rcx
    rdx = v8576;

    // 0x1809a4d53: mov rdi, rcx
    rdi = v8576;

    // 0x1809a4e06: mov rax, qword ptr [rbp - 0x38]
    rax = v3028;

    // 0x1809a4e1f: mov rdi, qword ptr [rbp - 8]
    rdi = v5443;

    // 0x1809a4e26: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4969;

    // 0x1809a4e2d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4990;

    // 0x1809a4e34: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v5389;

    // 0x1809a4e5a: mov r15, qword ptr [rbp - 0x28]
    r15 = v2833;

    // 0x1809a4e61: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3572;

    // 0x1809a4e7f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3483;

    // 0x1809a4e8a: add rsi, rax
    rsi = v8939;

    // 0x1809a4e94: sub rcx, rax
    rcx = v8988;

    // 0x1809a4ea9: add rax, rdx
    rax = v9031;

    // 0x1809a4eac: mov r8, rax
    r8 = v9043;

    // 0x1809a4eaf: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3798;

    // 0x1809a4eb8: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3695;

    // 0x1809a4eca: mov rcx, rdx
    rcx = v9057;

    // 0x1809a4ecd: mov r9, rdx
    r9 = v9057;

    // 0x1809a4ed4: mov r13, rsi
    r13 = v9053;

    // 0x1809a4edd: mov r11, qword ptr [rbp - 0x90]
    r11 = v2884;

    // 0x1809a4f0b: mov r10, qword ptr [rbp - 0x100]
    r10 = v3828;

    // 0x1809a4f12: mov r8, qword ptr [rbp - 0x218]
    r8 = v3889;

    // 0x1809a4f48: mov r8, qword ptr [rbp - 0x108]
    r8 = v3703;

    // 0x1809a4f5a: mov r8, r13
    r8 = v9097;

    // 0x1809a4f85: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v5486;

    // 0x1809a4f8c: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v5518;

    // 0x1809a4fb5: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4013;

    // 0x1809a5032: add rdx, rax
    rdx = v9514;

    // 0x1809a5046: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4593;

    // 0x1809a504d: mov rax, r9
    rax = v9547;

    // 0x1809a5050: xor rax, rsi
    rax = v9545;

    // 0x1809a5057: mov rcx, rax
    rcx = v9558;

    // 0x1809a505e: mov rdx, rax
    rdx = v9558;

    // 0x1809a5075: mov r8, r9
    r8 = v9547;

    // 0x1809a5078: xor r8, rdi
    r8 = v9594;

    // 0x1809a507f: mov rcx, r8
    rcx = v9605;

    // 0x1809a5086: mov rax, r8
    rax = v9605;

    // 0x1809a50a8: mov rdi, r9
    rdi = v9547;

    // 0x1809a50ab: mov r10, r9
    r10 = v9547;

    // 0x1809a50ae: xor rdi, rsi
    rdi = v9656;

    // 0x1809a50b5: mov rcx, rdi
    rcx = v9669;

    // 0x1809a50bc: mov r9, rdi
    r9 = v9669;

    // 0x1809a50f4: mov rdi, r10
    rdi = v9660;

    // 0x1809a50f7: xor rdi, rdx
    rdi = v9735;

    // 0x1809a50fe: mov rcx, rdi
    rcx = v9746;

    // 0x1809a5105: mov r9, rdi
    r9 = v9746;

    // 0x1809a5138: mov rdi, r10
    rdi = v9660;

    // 0x1809a513b: xor rdi, rsi
    rdi = v9818;

    // 0x1809a5142: mov rcx, rdi
    rcx = v9829;

    // 0x1809a5149: mov r9, rdi
    r9 = v9829;

    // 0x1809a5150: shr r9, cl
    r9 = v9844;

    // 0x1809a5174: mov r11, rax
    r11 = v9890;

    // 0x1809a5185: mov r9, qword ptr [rbp - 0x30]
    r9 = v5301;

    // 0x1809a5189: mov rdx, r9
    rdx = v9912;

    // 0x1809a5193: mov rcx, rdx
    rcx = v9923;

    // 0x1809a519a: mov r10, rdx
    r10 = v9923;

    // 0x1809a51b1: mov rdi, r9
    rdi = v9912;

    // 0x1809a51bb: mov rcx, rdi
    rcx = v9970;

    // 0x1809a51c2: mov rdx, rdi
    rdx = v9970;

    // 0x1809a51e4: mov rsi, r9
    rsi = v9912;

    // 0x1809a51e7: mov rbx, r9
    rbx = v9912;

    // 0x1809a51f1: mov rcx, rsi
    rcx = v10034;

    // 0x1809a51f8: mov rdi, rsi
    rdi = v10034;

    // 0x1809a5226: mov rdx, rax
    rdx = v10092;

    // 0x1809a5230: mov r13, r15
    r13 = v8959;

    // 0x1809a5244: sub r9, r8
    r9 = v10127;

    // 0x1809a5262: mov r14, rbx
    r14 = v10025;

    // 0x1809a5265: mov rdi, rbx
    rdi = v10025;

    // 0x1809a526f: mov rcx, rdi
    rcx = v10174;

    // 0x1809a5276: mov r11, rdi
    r11 = v10174;

    // 0x1809a5280: mov rcx, qword ptr [rbp - 0x210]
    rcx = v5591;

    // 0x1809a5287: mov rbx, qword ptr [rbp - 0x208]
    rbx = v5676;

    // 0x1809a5296: mov rcx, qword ptr [rbp - 0x200]
    rcx = v6339;

    // 0x1809a529d: mov rbx, qword ptr [rbp - 0x1f8]
    rbx = v6495;

    // 0x1809a52d1: mov r11, rcx
    r11 = v10283;

    // 0x1809a52de: mov rdi, r14
    rdi = v10163;

    // 0x1809a52e8: mov rcx, rdi
    rcx = v10298;

    // 0x1809a52ef: mov r14, rdi
    r14 = v10298;

    // 0x1809a52ff: mov rax, r11
    rax = v10329;

    // 0x1809a531a: add r9, r8
    r9 = v10101;

    // 0x1809a531d: mov rcx, r14
    rcx = v10360;

    // 0x1809a5320: sub rcx, r9
    rcx = v10386;

    // 0x1809a5350: mov rbx, r8
    rbx = v10410;

    // 0x1809a5353: xor rbx, rdi
    rbx = v10414;

    // 0x1809a535a: mov rcx, rbx
    rcx = v10425;

    // 0x1809a5361: mov r11, rbx
    r11 = v10425;

    // 0x1809a5375: mov r15, r8
    r15 = v10410;

    // 0x1809a5378: xor r15, r14
    r15 = v10454;

    // 0x1809a537f: mov rcx, r15
    rcx = v10465;

    // 0x1809a5386: mov rsi, r15
    rsi = v10465;

    // 0x1809a53b8: mov rbx, r8
    rbx = v10410;

    // 0x1809a53bb: xor rbx, r11
    rbx = v10532;

    // 0x1809a53c2: mov rcx, rbx
    rcx = v10543;

    // 0x1809a53c9: mov r14, rbx
    r14 = v10543;

    // 0x1809a53d0: shr r14, cl
    r14 = v10558;

    // 0x1809a53f4: mov r14, r8
    r14 = v10410;

    // 0x1809a53f7: xor r14, rbx
    r14 = v10599;

    // 0x1809a53fe: mov rcx, r14
    rcx = v10610;

    // 0x1809a5405: mov r15, r14
    r15 = v10610;

    // 0x1809a540f: or r11, rdi
    r11 = v10525;

    // 0x1809a542d: or rcx, r11
    rcx = v10639;

    // 0x1809a543f: mov rax, rcx
    rax = v10692;

    // 0x1809a5453: mov r11, r8
    r11 = v10410;

    // 0x1809a5456: xor r11, rdi
    r11 = v10712;

    // 0x1809a545d: mov rcx, r11
    rcx = v10723;

    // 0x1809a5464: mov r14, r11
    r14 = v10723;

    // 0x1809a547f: add r10, r9
    r10 = v10378;

    // 0x1809a5482: mov rcx, r14
    rcx = v10763;

    // 0x1809a5485: sub rcx, r10
    rcx = v10789;

    // 0x1809a549f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4143;

    // 0x1809a54ad: mov rcx, r9
    rcx = v10820;

    // 0x1809a54b4: mov r11, r9
    r11 = v10820;

    // 0x1809a54c2: add rsi, r10
    rsi = v10781;

    // 0x1809a54d3: mov rdi, r11
    rdi = v10872;

    // 0x1809a54dd: mov rax, qword ptr [rbp - 0x90]
    rax = v2884;

    // 0x1809a54e6: mov rbx, r13
    rbx = v10107;

    // 0x1809a54f5: sub r9, rsi
    r9 = v10905;

    // 0x1809a5503: sub rdi, rsi
    rdi = v10879;

    // 0x1809a5506: sub rdi, r9
    rdi = v10932;

    // 0x1809a5520: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3002;

    // 0x1809a5527: mov r15, rdx
    r15 = v10960;

    // 0x1809a552a: xor r15, r11
    r15 = t1;

    // 0x1809a552d: imul r15, r11
    r15 = t2;

    // 0x1809a5531: mov rcx, r15
    rcx = v10971;

    // 0x1809a5534: shr rcx, 0x3c
    rcx = t3;

    // 0x1809a5538: mov r14, r15
    r14 = v10971;

    // 0x1809a553b: shr r14, 0x20
    r14 = t4;

    // 0x1809a553f: shr r14, cl
    r14 = t5;

    // 0x1809a554c: mov r13, rdx
    r13 = v10960;

    // 0x1809a554f: xor r13, r12
    r13 = t6;

    // 0x1809a5552: imul r13, r12
    r13 = t7;

    // 0x1809a5556: mov rcx, r13
    rcx = v11011;

    // 0x1809a5559: shr rcx, 0x3c
    rcx = t8;

    // 0x1809a555d: mov rdi, r13
    rdi = v11011;

    // 0x1809a5560: shr rdi, 0x20
    rdi = t9;

    // 0x1809a5564: shr rdi, cl
    rdi = t10;

    // 0x1809a5567: xor r14, r15
    r14 = t11;

    // 0x1809a556a: imul r14, r11
    r14 = t12;

    // 0x1809a556e: xor rdi, r13
    rdi = t13;

    // 0x1809a5571: imul rdi, r12
    rdi = t14;

    // 0x1809a5575: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4507;

    // 0x1809a5583: xor r14, rdi
    r14 = t15;

    // 0x1809a5596: sete r11b
    r11 = t16;

    // 0x1809a55a7: mov r15, rdx
    r15 = v10960;

    // 0x1809a55aa: xor r15, r14
    r15 = t17;

    // 0x1809a55ad: imul r15, r14
    r15 = t18;

    // 0x1809a55b1: mov rcx, r15
    rcx = v11130;

    // 0x1809a55b4: shr rcx, 0x3c
    rcx = t19;

    // 0x1809a55b8: mov r12, r15
    r12 = v11130;

    // 0x1809a55bb: shr r12, 0x20
    r12 = t20;

    // 0x1809a55bf: shr r12, cl
    r12 = t21;

    // 0x1809a55c2: xor r12, r15
    r12 = t22;

    // 0x1809a55c5: imul r12, r14
    r12 = t23;

    // 0x1809a55c9: xor r12, rdi
    r12 = t24;

    // 0x1809a55dc: sete r14b
    r14 = t25;

    // 0x1809a55ea: mov r12, rdx
    r12 = v10960;

    // 0x1809a55ed: xor r12, r15
    r12 = t26;

    // 0x1809a55f0: imul r12, r15
    r12 = t27;

    // 0x1809a55f4: mov rcx, r12
    rcx = v11207;

    // 0x1809a55f7: shr rcx, 0x3c
    rcx = t28;

    // 0x1809a55fb: mov r13, r12
    r13 = v11207;

    // 0x1809a55fe: shr r13, 0x20
    r13 = t29;

    // 0x1809a5602: shr r13, cl
    r13 = t30;

    // 0x1809a5605: xor r13, r12
    r13 = t31;

    // 0x1809a5608: imul r13, r15
    r13 = t32;

    // 0x1809a560c: xor r13, rdi
    r13 = t33;

    // 0x1809a5621: sete cl
    rcx = t34;

    // 0x1809a5624: and ecx, r14d
    rcx = t35;

    // 0x1809a562a: mov r15, rcx
    r15 = v11276;

    // 0x1809a5637: xor rdx, r11
    rdx = t36;

    // 0x1809a563a: imul rdx, r11
    rdx = t37;

    // 0x1809a563e: mov rcx, rdx
    rcx = v11294;

    // 0x1809a5641: shr rcx, 0x3c
    rcx = t38;

    // 0x1809a5645: mov r12, rdx
    r12 = v11294;

    // 0x1809a5648: shr r12, 0x20
    r12 = t39;

    // 0x1809a564c: shr r12, cl
    r12 = t40;

    // 0x1809a564f: xor r12, rdx
    r12 = t41;

    // 0x1809a5652: imul r12, r11
    r12 = t42;

    // 0x1809a5656: xor r12, rdi
    r12 = t43;

    // 0x1809a5660: mov rcx, r12
    rcx = v11334;

    // 0x1809a5663: sub rcx, rsi
    rcx = v11352;

    // 0x1809a5666: sub rcx, r9
    rcx = v11354;

    // 0x1809a5669: sub rcx, r10
    rcx = v11362;

    // 0x1809a5676: add rdi, rcx
    rdi = t44;

    // 0x1809a5679: add rsi, qword ptr [rbp - 0x1d0]
    rsi = v2792;

    // 0x1809a5680: add rsi, r9
    rsi = v11388;

    // 0x1809a5683: add rsi, r10
    rsi = v11396;

    // 0x1809a5697: add rcx, rdi
    rcx = v11414;

    // 0x1809a56a1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4386;

    // 0x1809a56ac: mov rax, qword ptr [rbp - 0x98]
    rax = v2852;

    // 0x1809a56b3: or rax, r15
    rax = v11454;

    // 0x1809a56c1: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4490;

    // 0x1809a56cb: or rsi, rcx
    rsi = v11487;

    // 0x1809a56df: imul rcx, rsi
    rcx = v11512;

    // 0x1809a56f0: imul rsi, qword ptr [rbp - 0x160]
    rsi = v2805;

    // 0x1809a5710: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3453;

    // 0x1809a5714: mov rax, rcx
    rax = v11567;

    // 0x1809a5717: or rax, rdx
    rax = v11569;

    // 0x1809a5723: mov r11, rcx
    r11 = v11567;

    // 0x1809a573b: mov r10, qword ptr [rbp - 0x168]
    r10 = v2818;

    // 0x1809a5742: imul r9, r10
    r9 = t45;

    // 0x1809a5746: mov rax, qword ptr [rbp - 0x40]
    rax = v10265;

    // 0x1809a575e: mov r14, qword ptr [rbp - 8]
    r14 = v10915;

    // 0x1809a5762: or r11, r14
    r11 = v11641;

    // 0x1809a5765: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11064;

    // 0x1809a5769: or r11, rsi
    r11 = v11650;

    // 0x1809a576c: mov rdi, r10
    rdi = v11615;

    // 0x1809a576f: imul r11, r10
    r11 = v11615;

    // 0x1809a5781: imul rdx, r11
    rdx = t46;

    // 0x1809a5785: add rdx, r9
    rdx = t47;

    // 0x1809a5788: imul rdi, rax
    rdi = t48;

    // 0x1809a578c: add rdi, qword ptr [rbp - 0xd0]
    rdi = t49;

    // 0x1809a5793: imul r11, rcx
    r11 = t50;

    // 0x1809a5797: add r11, rdi
    r11 = t51;

    // 0x1809a579e: add r11, rdx
    r11 = v11680;

    // 0x1809a57b2: mov rdi, r8
    rdi = v10410;

    // 0x1809a57b5: xor rdi, rax
    rdi = v11735;

    // 0x1809a57bc: mov rcx, rdi
    rcx = v11746;

    // 0x1809a57c3: mov rdx, rdi
    rdx = v11746;

    // 0x1809a57ca: shr rdx, cl
    rdx = v11761;

    // 0x1809a57da: xor r8, rdi
    r8 = v11782;

    // 0x1809a57e1: mov rcx, r8
    rcx = v11791;

    // 0x1809a57e8: mov r9, r8
    r9 = v11791;

    // 0x1809a580e: mov r15, qword ptr [rbp - 0x170]
    r15 = v2963;

    // 0x1809a5815: sub rdi, r15
    rdi = t52;

    // 0x1809a581d: add r15, rdi
    r15 = v11855;

    // 0x1809a583b: mov rcx, rax
    rcx = v11879;

    // 0x1809a583e: sub rcx, r15
    rcx = t53;

    // 0x1809a584b: add rax, rcx
    rax = t54;

    // 0x1809a584e: mov r13, qword ptr [rbp - 0xc0]
    r13 = v10329;

    // 0x1809a5859: add r15, rax
    r15 = v11869;

    // 0x1809a585c: sub r8, r15
    r8 = t55;

    // 0x1809a5869: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4143;

    // 0x1809a5870: mov rbx, r12
    rbx = v11936;

    // 0x1809a587a: mov rcx, rbx
    rcx = v11947;

    // 0x1809a5881: mov r9, rbx
    r9 = v11947;

    // 0x1809a5895: add rdx, r8
    rdx = t56;

    // 0x1809a5898: add rax, rdi
    rax = v11865;

    // 0x1809a58ac: mov r8, r12
    r8 = v11936;

    // 0x1809a58b6: mov rcx, r8
    rcx = v12016;

    // 0x1809a58bd: mov r11, r8
    r11 = v12016;

    // 0x1809a58f0: mov r12, qword ptr [rbp - 0xb0]
    r12 = v10692;

    // 0x1809a58fb: add rax, rdx
    rax = v12091;

    // 0x1809a58fe: add rdx, r15
    rdx = v11918;

    // 0x1809a5904: mov rcx, rax
    rcx = v12111;

    // 0x1809a5907: mov r10, r14
    r10 = v11648;

    // 0x1809a590e: add rdx, rcx
    rdx = v12103;

    // 0x1809a5911: sub rdi, rdx
    rdi = t57;

    // 0x1809a591e: add r8, rdi
    r8 = t58;

    // 0x1809a5921: sub rax, rcx
    rax = v12111;

    // 0x1809a5928: sub rax, r8
    rax = v12153;

    // 0x1809a592b: add r8, rdx
    r8 = v12127;

    // 0x1809a592e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11283;

    // 0x1809a5936: add r8, rax
    r8 = v12173;

    // 0x1809a594e: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3002;

    // 0x1809a5955: imul rcx, r14
    rcx = t59;

    // 0x1809a595e: mov edx, ecx
    rdx = t60;

    // 0x1809a5960: and edx, edi
    rdx = t61;

    // 0x1809a5962: mov r8, rcx
    r8 = v12212;

    // 0x1809a5965: shr r8, 0x26
    r8 = t62;

    // 0x1809a5969: and r8d, edi
    r8 = t63;

    // 0x1809a5976: and rdi, rcx
    rdi = t64;

    // 0x1809a5979: shr rcx, 0x23
    rcx = t65;

    // 0x1809a597d: mov r9d, ecx
    r9 = t66;

    // 0x1809a5980: and r9d, 7
    r9 = t67;

    // 0x1809a5984: lea ebx, [r9 + r8*8]
    rbx = t68;

    // 0x1809a5988: and ecx, 0x3c00000
    rcx = t69;

    // 0x1809a598e: or ecx, ebx
    rcx = t70;

    // 0x1809a5990: shl edx, 3
    rdx = t71;

    // 0x1809a5993: lea rdi, [rdx + rdi*8]
    rdi = t72;

    // 0x1809a599a: adc ecx, 0
    rcx = t73;

    // 0x1809a599d: mov rdx, qword ptr [rbp - 0x228]
    rdx = v7190;

    // 0x1809a59a4: mov r8, qword ptr [rbp - 0x220]
    r8 = v7274;

    // 0x1809a59b2: shl rcx, 0x26
    rcx = t74;

    // 0x1809a59b6: or rcx, rdi
    rcx = t75;

    // 0x1809a59c3: imul rdx, rcx
    rdx = t76;

    // 0x1809a59c7: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2976;

    // 0x1809a59ce: sub rdx, rdi
    rdx = v12348;

    // 0x1809a59d1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10109;

    // 0x1809a59d9: mov r15, r13
    r15 = v11912;

    // 0x1809a59dc: mov rcx, r13
    rcx = v11912;

    // 0x1809a59df: or rcx, r12
    rcx = v12089;

    // 0x1809a59f0: sub r9, rdx
    r9 = v12381;

    // 0x1809a59fb: add rdx, r9
    rdx = v12393;

    // 0x1809a59fe: mov r13, r9
    r13 = v12393;

    // 0x1809a5a04: mov r9, rdx
    r9 = v12409;

    // 0x1809a5a07: sub r9, rdi
    r9 = v12417;

    // 0x1809a5a25: add rdi, r9
    rdi = v12438;

    // 0x1809a5a28: add r13, r8
    r13 = v12397;

    // 0x1809a5a2b: mov r8, rdi
    r8 = v12446;

    // 0x1809a5a32: sub rdx, r8
    rdx = v12409;

    // 0x1809a5a35: sub rdi, r8
    rdi = v12446;

    // 0x1809a5a38: add r13, r8
    r13 = v12464;

    // 0x1809a5a3b: mov r10, qword ptr [rbp - 0x78]
    r10 = v11064;

    // 0x1809a5a43: sub rdi, rdx
    rdi = v12476;

    // 0x1809a5a46: add r13, rdx
    r13 = v12494;

    // 0x1809a5a4d: add r13, rdi
    r13 = v12514;

    // 0x1809a5a57: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11456;

    // 0x1809a5a5e: or rdx, qword ptr [rbp - 0xa8]
    rdx = v12537;

    // 0x1809a5a65: or rdx, r10
    rdx = v12539;

    // 0x1809a5a68: mov rsi, rdx
    rsi = v12546;

    // 0x1809a5a75: imul rdx, rsi
    rdx = v12555;

    // 0x1809a5a86: imul rsi, qword ptr [rbp - 0x178]
    rsi = v2989;

    // 0x1809a5a95: mov rdx, rbx
    rdx = v12362;

    // 0x1809a5aae: mov rdx, r11
    rdx = v12598;

    // 0x1809a5ab1: sub rdx, r14
    rdx = t77;

    // 0x1809a5ab4: mov r9, r14
    r9 = v12210;

    // 0x1809a5ac1: mov r14, qword ptr [rbp - 0x60]
    r14 = v11835;

    // 0x1809a5ad2: add rdi, rdx
    rdi = t78;

    // 0x1809a5ad5: add rdi, rsi
    rdi = t79;

    // 0x1809a5ae6: add r8, rdx
    r8 = t80;

    // 0x1809a5aed: mov r13, r15
    r13 = v12368;

    // 0x1809a5af0: sub r8, rdi
    r8 = v12649;

    // 0x1809a5afd: add rdx, r8
    rdx = t81;

    // 0x1809a5b00: add rax, r9
    rax = v12612;

    // 0x1809a5b03: add rax, rdi
    rax = v12681;

    // 0x1809a5b06: sub r11, rdi
    r11 = v12598;

    // 0x1809a5b0d: add rax, rdx
    rax = v12689;

    // 0x1809a5b10: sub r11, rdx
    r11 = v12697;

    // 0x1809a5b1d: imul rdx, r9
    rdx = t82;

    // 0x1809a5b21: mov rsi, r11
    rsi = v12717;

    // 0x1809a5b29: add rax, rsi
    rax = v12709;

    // 0x1809a5b2c: add rdx, r11
    rdx = v12727;

    // 0x1809a5b2f: sub rdx, rsi
    rdx = v12745;

    // 0x1809a5b32: sub r11, rsi
    r11 = v12717;

    // 0x1809a5b39: add rax, rdx
    rax = v12737;

    // 0x1809a5b3c: sub r11, rdx
    r11 = v12761;

    // 0x1809a5b44: add r11, rax
    r11 = v12773;

    // 0x1809a5b4e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5613;

    // 0x1809a5b58: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v5305;

    // 0x1809a5b5f: mov rax, qword ptr [rbp - 0x30]
    rax = v5301;

    // 0x1809a5b66: mov rdi, rax
    rdi = v12826;

    // 0x1809a5b86: mov r9, rdi
    r9 = v12836;

    // 0x1809a5b8c: add r9, r9
    r9 = v12865;

    // 0x1809a5b8f: lea rdx, [rdi + rsi]
    rdx = v12855;

    // 0x1809a5b93: mov r8, rdx
    r8 = v12880;

    // 0x1809a5b96: sub rdx, r9
    rdx = v12880;

    // 0x1809a5b99: mov r9, rdi
    r9 = v12836;

    // 0x1809a5bbd: mov rdi, rsi
    rdi = v12855;

    // 0x1809a5bc4: mov rbx, r9
    rbx = v12896;

    // 0x1809a5be3: mov rsi, qword ptr [rbp - 0x238]
    rsi = v8016;

    // 0x1809a5bea: mov r8, qword ptr [rbp - 0x230]
    r8 = v8044;

    // 0x1809a5bfc: or rdi, rdx
    rdi = v12993;

    // 0x1809a5c0d: mov r8, qword ptr [rbp - 0x180]
    r8 = v3015;

    // 0x1809a5c14: sub rdi, r8
    rdi = t83;

    // 0x1809a5c1b: add r8, rdi
    r8 = v13049;

    // 0x1809a5c1e: sub rdx, r8
    rdx = t84;

    // 0x1809a5c2f: mov r11, qword ptr [rbp - 0x28]
    r11 = v2833;

    // 0x1809a5c36: sub rsi, r8
    rsi = t85;

    // 0x1809a5c39: sub rsi, rdx
    rsi = v13094;

    // 0x1809a5c46: add r10, rsi
    r10 = t86;

    // 0x1809a5c49: add r8, rdx
    r8 = v13063;

    // 0x1809a5c4c: add rdx, rdi
    rdx = v13059;

    // 0x1809a5c4f: mov rsi, r10
    rsi = v13112;

    // 0x1809a5c52: mov r9, qword ptr [rbp - 8]
    r9 = v10915;

    // 0x1809a5c5a: add r8, rsi
    r8 = v13120;

    // 0x1809a5c5d: add rdx, rsi
    rdx = v13140;

    // 0x1809a5c60: sub r10, rsi
    r10 = v13112;

    // 0x1809a5c66: mov r12, qword ptr [rbp - 0x78]
    r12 = v11064;

    // 0x1809a5c6e: add r8, rdx
    r8 = v13144;

    // 0x1809a5c71: sub r10, rdx
    r10 = v13160;

    // 0x1809a5c74: mov r13, qword ptr [rbp - 0x50]
    r13 = v11283;

    // 0x1809a5c7c: add r10, r8
    r10 = v13182;

    // 0x1809a5cac: mov r8, r11
    r8 = v13085;

    // 0x1809a5cb6: mov r11, rdx
    r11 = v13242;

    // 0x1809a5cb9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3028;

    // 0x1809a5ccd: mov rdx, r9
    rdx = v13138;

    // 0x1809a5cd0: mov r10, r9
    r10 = v13138;

    // 0x1809a5cd7: add rdi, rdx
    rdi = v13262;

    // 0x1809a5cdd: mov r9, rdi
    r9 = v13290;

    // 0x1809a5ced: sub r11, rdx
    r11 = v13274;

    // 0x1809a5cf4: add r9, rdi
    r9 = v13306;

    // 0x1809a5cf7: sub r11, rdi
    r11 = v13318;

    // 0x1809a5cfe: add r11, r9
    r11 = v13330;

    // 0x1809a5d15: or rcx, qword ptr [rbp - 0x58]
    rcx = v11571;

    // 0x1809a5d23: mov r9, qword ptr [rbp - 0x188]
    r9 = v3041;

    // 0x1809a5d2a: imul rsi, r9
    rsi = t87;

    // 0x1809a5d38: imul r8, r9
    r8 = t88;

    // 0x1809a5d3c: sub r9, rdx
    r9 = t89;

    // 0x1809a5d49: lea r11, [r9 + rdi]
    r11 = t90;

    // 0x1809a5d4d: imul rcx, r11
    rcx = v13409;

    // 0x1809a5d51: sub rdi, rcx
    rdi = t91;

    // 0x1809a5d54: add rsi, rdi
    rsi = t92;

    // 0x1809a5d57: add r8, rdi
    r8 = t93;

    // 0x1809a5d5a: add rdi, r9
    rdi = t94;

    // 0x1809a5d5d: sub rsi, rdx
    rsi = t95;

    // 0x1809a5d60: sub r8, rdx
    r8 = t96;

    // 0x1809a5d63: add rcx, rdx
    rcx = t97;

    // 0x1809a5d6a: sub r8, rsi
    r8 = v13455;

    // 0x1809a5d6d: sub rdi, rsi
    rdi = v13439;

    // 0x1809a5d70: add rcx, rsi
    rcx = v13463;

    // 0x1809a5d77: sub rdi, r8
    rdi = v13483;

    // 0x1809a5d7a: add rcx, r8
    rcx = v13491;

    // 0x1809a5d87: add rdx, rcx
    rdx = t98;

    // 0x1809a5d8e: add rdx, rdi
    rdx = v13521;

    // 0x1809a5d9d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4593;

    // 0x1809a5dbf: mov r9, r8
    r9 = v13554;

    // 0x1809a5dd7: mov r8, rdi
    r8 = v13645;

    // 0x1809a5dde: or rcx, r8
    rcx = v13655;

    // 0x1809a5de1: mov r8, r9
    r8 = v13600;

    // 0x1809a5ded: mov r9, r8
    r9 = v13671;

    // 0x1809a5e24: or rsi, rdx
    rsi = v13766;

    // 0x1809a5e2b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7214;

    // 0x1809a5e31: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v6512;

    // 0x1809a5e40: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7864;

    // 0x1809a5e59: mov rcx, rsi
    rcx = v13835;

    // 0x1809a5e6a: add rsi, rsi
    rsi = v13885;

    // 0x1809a5e6d: mov rdi, rcx
    rdi = v13862;

    // 0x1809a5e70: sub rdi, rsi
    rdi = v13900;

    // 0x1809a5e7a: mov r11, qword ptr [rbp - 0x30]
    r11 = v5301;

    // 0x1809a5e87: sub r11, rsi
    r11 = v13938;

    // 0x1809a5e8a: mov rcx, r11
    rcx = v13946;

    // 0x1809a5e8d: mov rbx, r11
    rbx = v13946;

    // 0x1809a5e9d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7244;

    // 0x1809a5ea8: sub rax, rsi
    rax = v13875;

    // 0x1809a5eb9: sub rax, rdx
    rax = v13996;

    // 0x1809a5ec6: lea rcx, [rax + rcx*2]
    rcx = v14043;

    // 0x1809a5eca: mov r9, qword ptr [rbp - 0x88]
    r9 = v8138;

    // 0x1809a5eda: sub r12, rsi
    r12 = v13986;

    // 0x1809a5ee0: mov r10, r12
    r10 = v14081;

    // 0x1809a5ee3: sub r10, rdx
    r10 = v14089;

    // 0x1809a5eea: mov rdx, r10
    rdx = v14091;

    // 0x1809a5ef5: sub r8, rsi
    r8 = v14065;

    // 0x1809a5efb: add rax, rax
    rax = v14122;

    // 0x1809a5efe: sub r8, rax
    r8 = v14137;

    // 0x1809a5f04: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6463;

    // 0x1809a5f0f: add r8, rsi
    r8 = v14172;

    // 0x1809a5f12: add rax, rax
    rax = v14165;

    // 0x1809a5f15: sub r8, rax
    r8 = v14174;

    // 0x1809a5f36: mov r11, qword ptr [rbp - 0x190]
    r11 = v3054;

    // 0x1809a5f4d: or r8, rax
    r8 = v14244;

    // 0x1809a5f68: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11835;

    // 0x1809a5f96: mov rsi, rax
    rsi = v14296;

    // 0x1809a5fa2: mov rdi, rax
    rdi = v14296;

    // 0x1809a5fac: mov r10, qword ptr [rbp - 0x148]
    r10 = v6412;

    // 0x1809a5fb7: mov r8, qword ptr [rbp - 0x158]
    r8 = v6399;

    // 0x1809a5fc2: add r8, r10
    r8 = v14339;

    // 0x1809a5fc5: mov r10, qword ptr [rbp - 0x150]
    r10 = v6381;

    // 0x1809a5fef: add rax, rdi
    rax = v14376;

    // 0x1809a5ff6: add rax, rsi
    rax = v14372;

    // 0x1809a6006: mov r9, rdx
    r9 = v14112;

    // 0x1809a600c: add rdx, rdx
    rdx = v14438;

    // 0x1809a6012: mov rdi, r12
    rdi = v14453;

    // 0x1809a6015: sub rdi, rdx
    rdi = v14461;

    // 0x1809a6025: sub rsi, rdx
    rsi = v14489;

    // 0x1809a6034: lea r13, [rsi + rcx]
    r13 = v14497;

    // 0x1809a603b: mov r8, rsi
    r8 = v14497;

    // 0x1809a6046: add rcx, rcx
    rcx = v14548;

    // 0x1809a6049: mov rdi, r13
    rdi = v14528;

    // 0x1809a604c: sub r13, rcx
    r13 = v14528;

    // 0x1809a604f: mov r10, r11
    r10 = v14233;

    // 0x1809a6052: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13773;

    // 0x1809a6056: sub r10, rcx
    r10 = v14573;

    // 0x1809a6059: mov rax, qword ptr [rbp - 0x70]
    rax = v9890;

    // 0x1809a606d: mov rax, rdx
    rax = v14602;

    // 0x1809a607a: mov r15, rbx
    r15 = v13956;

    // 0x1809a608a: mov r11, qword ptr [rbp - 0x58]
    r11 = v13958;

    // 0x1809a6091: mov rax, qword ptr [rbp - 0xa8]
    rax = v13996;

    // 0x1809a60aa: sub r14, rdx
    r14 = v14260;

    // 0x1809a60b9: mov r14, qword ptr [rbp - 0x20]
    r14 = v14277;

    // 0x1809a60bd: mov rdx, r14
    rdx = v14738;

    // 0x1809a60ed: mov r9, qword ptr [rbp - 0x168]
    r9 = v13835;

    // 0x1809a60fb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13812;

    // 0x1809a6113: mov rdi, r14
    rdi = v14738;

    // 0x1809a611d: mov rcx, qword ptr [rbp - 0x170]
    rcx = v13902;

    // 0x1809a6140: mov rcx, rax
    rcx = v14658;

    // 0x1809a6176: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14697;

    // 0x1809a6197: mov rax, qword ptr [rbp - 0x18]
    rax = v14905;

    // 0x1809a61b1: mov rax, qword ptr [rbp - 0x20]
    rax = v14277;

    // 0x1809a61da: mov r11, qword ptr [rbp - 0x148]
    r11 = v14783;

    // 0x1809a6203: mov rax, qword ptr [rbp - 0x130]
    rax = v9002;

    // 0x1809a620a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v9115;

    // 0x1809a6211: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9526;

    // 0x1809a6226: mov r12, qword ptr [rbp - 0x250]
    r12 = v2673;

    // 0x1809a622d: mov rax, qword ptr [rbp - 0x90]
    rax = v11426;

    // 0x1809a6238: mov rax, qword ptr [rbp - 0x160]
    rax = v11528;

    // 0x1809a6244: mov rax, qword ptr [rbp - 0xd0]
    rax = v11716;

    // 0x1809a6250: mov rax, qword ptr [rbp - 0xe8]
    rax = v12187;

    // 0x1809a625f: mov rax, qword ptr [rbp - 0xf8]
    rax = v12518;

    // 0x1809a626e: mov rax, qword ptr [rbp - 0x178]
    rax = v12571;

    // 0x1809a627d: mov rax, qword ptr [rbp - 0xf0]
    rax = v12793;

    // 0x1809a628c: mov rax, qword ptr [rbp - 0xe0]
    rax = v13204;

    // 0x1809a629b: mov rax, qword ptr [rbp - 0x180]
    rax = v13350;

    // 0x1809a62aa: mov rax, qword ptr [rbp - 0x188]
    rax = v13533;

    // 0x1809a62c2: or rdi, r13
    rdi = v15177;

    // 0x1809a62c5: mov r8, qword ptr [rbp - 0x190]
    r8 = v14617;

    // 0x1809a62cc: mov rax, r8
    rax = v15469;

    // 0x1809a62cf: mov rcx, qword ptr [rbp - 0x158]
    rcx = v14723;

    // 0x1809a62d6: sub rax, rcx
    rax = v15471;

    // 0x1809a62d9: add rax, rdi
    rax = v15462;

    // 0x1809a62dc: mov r9, qword ptr [rbp - 0xc0]
    r9 = v10329;

    // 0x1809a62e7: add rax, rcx
    rax = v15473;

    // 0x1809a6314: mov rcx, r8
    rcx = v15469;

    // 0x1809a6317: sub rcx, rax
    rcx = v15526;

    // 0x1809a631a: add rdx, rcx
    rdx = v15507;

    // 0x1809a631d: add rsi, rcx
    rsi = v15522;

    // 0x1809a6320: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10692;

    // 0x1809a632b: sub r10, rax
    r10 = v14577;

    // 0x1809a632e: mov r11, qword ptr [rbp - 0x70]
    r11 = v14587;

    // 0x1809a6332: sub r10, r11
    r10 = v15558;

    // 0x1809a6335: sub r10, rdx
    r10 = v15568;

    // 0x1809a633d: sub rsi, rdx
    rsi = v15544;

    // 0x1809a6340: sub rsi, r10
    rsi = v15588;

    // 0x1809a6350: mov rbx, qword ptr [rbp - 0x60]
    rbx = v14602;

    // 0x1809a6354: add rbx, rax
    rbx = v15497;

    // 0x1809a6357: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3695;

    // 0x1809a635e: sub rsi, rax
    rsi = v15624;

    // 0x1809a6361: sub rsi, qword ptr [rbp - 0x38]
    rsi = v15626;

    // 0x1809a6365: sub rsi, r11
    rsi = v15634;

    // 0x1809a6368: mov rax, rbx
    rax = v15616;

    // 0x1809a636b: add rax, rdx
    rax = v15554;

    // 0x1809a636e: sub rsi, rdx
    rsi = v15642;

    // 0x1809a6371: add rax, r10
    rax = v15584;

    // 0x1809a6374: sub rsi, r10
    rsi = v15660;

    // 0x1809a6377: mov r14, qword ptr [rbp - 0x78]
    r14 = v11064;

    // 0x1809a637f: add rax, rcx
    rax = v15686;

    // 0x1809a6382: sub rsi, rcx
    rsi = v15676;

    // 0x1809a6385: mov r15, qword ptr [rbp - 0x50]
    r15 = v11283;

    // 0x1809a638d: add rsi, rax
    rsi = v15690;

    // 0x1809a6398: mov r11, qword ptr [rbp - 0x258]
    r11 = v3067;

    // 0x1809a639f: mov r13, qword ptr [rbp - 0x68]
    r13 = v13242;

    // 0x1809a63a3: sub r13, r11
    r13 = t99;

    // 0x1809a63b0: add r13, rax
    r13 = t100;

    // 0x1809a63c8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10763;

    // 0x1809a63cf: sub rdx, rcx
    rdx = v15767;

    // 0x1809a63e3: add rax, rcx
    rax = v15763;

    // 0x1809a63f7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10109;

    // 0x1809a6409: add rcx, rbx
    rcx = v15815;

    // 0x1809a6410: sub rbx, rcx
    rbx = v15811;

    // 0x1809a641d: add rsi, rbx
    rsi = v15837;

    // 0x1809a642e: sub r8, rax
    r8 = v15851;

    // 0x1809a6431: mov r9, qword ptr [rbp - 8]
    r9 = v10915;

    // 0x1809a6447: sub rbx, rsi
    rbx = v15829;

    // 0x1809a644a: add rdi, rbx
    rdi = v15867;

    // 0x1809a645f: imul r10, r11
    r10 = t101;

    // 0x1809a6463: add r11, r9
    r11 = v15731;

    // 0x1809a6466: sub r10, r9
    r10 = v15899;

    // 0x1809a6469: sub r13, r9
    r13 = v15745;

    // 0x1809a6470: add r11, r10
    r11 = v15903;

    // 0x1809a6473: mov r9, r13
    r9 = v15919;

    // 0x1809a6476: sub r9, r10
    r9 = v15939;

    // 0x1809a647d: add r9, r11
    r9 = v15931;

    // 0x1809a6492: imul r9, qword ptr [rbp - 0x198]
    r9 = v15972;

    // 0x1809a64b7: add r8, rax
    r8 = v15791;

    // 0x1809a64ba: mov r9, qword ptr [rbp - 0xd8]
    r9 = v10872;

    // 0x1809a64c1: sub r9, r8
    r9 = v16011;

    // 0x1809a64d5: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v2792;

    // 0x1809a64dc: lea r9, [rax + r11]
    r9 = v16035;

    // 0x1809a64e0: add r9, r8
    r9 = v16037;

    // 0x1809a64f0: add r8, r11
    r8 = v16035;

    // 0x1809a64f3: add r8, rax
    r8 = v16057;

    // 0x1809a6507: add rax, r10
    rax = v16075;

    // 0x1809a6543: add rax, qword ptr [rbp - 0x120]
    rax = t102;

    // 0x1809a6552: sub rbx, rdi
    rbx = v15873;

    // 0x1809a655f: add rax, rbx
    rax = v16169;

    // 0x1809a6566: sub rbx, rax
    rbx = v16161;

    // 0x1809a6573: add r8, rbx
    r8 = v16191;

    // 0x1809a657a: add rdx, qword ptr [rbp - 0x260]
    rdx = v2946;

    // 0x1809a6581: add rdx, rcx
    rdx = v16205;

    // 0x1809a6584: add rdx, rsi
    rdx = v16213;

    // 0x1809a6587: add rdx, rdi
    rdx = v16221;

    // 0x1809a658a: add rdx, rax
    rdx = v16229;

    // 0x1809a658d: add rdx, r8
    rdx = v16237;

    // 0x1809a65ab: pop rbp
    rbp = v2057;

    // 0x18040b94c: mov rsp, r12
    rsp = v15307;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v15322;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15335;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v2048;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15348;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v15361;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15374;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15387;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15400;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15413;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15426;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15712;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v15953;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15988;

    // 0x18040b95c: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee7f = t110;
    *(uint8_t*)0x7fff001fee7e = t111;
    *(uint8_t*)0x7fff001fee7d = t112;
    *(uint8_t*)0x7fff001fee7c = t113;
    *(uint8_t*)0x7fff001fee7b = t114;
    *(uint8_t*)0x7fff001fee7a = t115;
    *(uint8_t*)0x7fff001fee79 = t116;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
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
    *(uint8_t*)0x7fff001feebf = t124;
    *(uint8_t*)0x7fff001feebe = t125;
    *(uint8_t*)0x7fff001feebd = t126;
    *(uint8_t*)0x7fff001feebc = t127;
    *(uint8_t*)0x7fff001feebb = t128;
    *(uint8_t*)0x7fff001feeba = t129;
    *(uint8_t*)0x7fff001feeb9 = t130;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t131;
    *(uint8_t*)0x7fff001feec6 = t132;
    *(uint8_t*)0x7fff001feec5 = t133;
    *(uint8_t*)0x7fff001feec4 = t134;
    *(uint8_t*)0x7fff001feec3 = t135;
    *(uint8_t*)0x7fff001feec2 = t136;
    *(uint8_t*)0x7fff001feec1 = t137;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t138;
    *(uint8_t*)0x7fff001feee6 = t139;
    *(uint8_t*)0x7fff001feee5 = t140;
    *(uint8_t*)0x7fff001feee4 = t141;
    *(uint8_t*)0x7fff001feee3 = t142;
    *(uint8_t*)0x7fff001feee2 = t143;
    *(uint8_t*)0x7fff001feee1 = t144;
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
    *(uint8_t*)0x7fff001feeff = t145;
    *(uint8_t*)0x7fff001feefe = t146;
    *(uint8_t*)0x7fff001feefd = t147;
    *(uint8_t*)0x7fff001feefc = t148;
    *(uint8_t*)0x7fff001feefb = t149;
    *(uint8_t*)0x7fff001feefa = t150;
    *(uint8_t*)0x7fff001feef9 = t151;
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
    *(uint8_t*)0x7fff001fef0f = t152;
    *(uint8_t*)0x7fff001fef0e = t153;
    *(uint8_t*)0x7fff001fef0d = t154;
    *(uint8_t*)0x7fff001fef0c = t155;
    *(uint8_t*)0x7fff001fef0b = t156;
    *(uint8_t*)0x7fff001fef0a = t157;
    *(uint8_t*)0x7fff001fef09 = t158;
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
    *(uint8_t*)0x7fff001fef37 = t159;
    *(uint8_t*)0x7fff001fef36 = t160;
    *(uint8_t*)0x7fff001fef35 = t161;
    *(uint8_t*)0x7fff001fef34 = t162;
    *(uint8_t*)0x7fff001fef33 = t163;
    *(uint8_t*)0x7fff001fef32 = t164;
    *(uint8_t*)0x7fff001fef31 = t165;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t166;
    *(uint8_t*)0x7fff001fef66 = t167;
    *(uint8_t*)0x7fff001fef65 = t168;
    *(uint8_t*)0x7fff001fef64 = t169;
    *(uint8_t*)0x7fff001fef63 = t170;
    *(uint8_t*)0x7fff001fef62 = t171;
    *(uint8_t*)0x7fff001fef61 = t172;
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
    *(uint8_t*)0x7fff001fef7f = t173;
    *(uint8_t*)0x7fff001fef7e = t174;
    *(uint8_t*)0x7fff001fef7d = t175;
    *(uint8_t*)0x7fff001fef7c = t176;
    *(uint8_t*)0x7fff001fef7b = t177;
    *(uint8_t*)0x7fff001fef7a = t178;
    *(uint8_t*)0x7fff001fef79 = t179;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t180;
    *(uint8_t*)0x7fff001fefbe = t181;
    *(uint8_t*)0x7fff001fefbd = t182;
    *(uint8_t*)0x7fff001fefbc = t183;
    *(uint8_t*)0x7fff001fefbb = t184;
    *(uint8_t*)0x7fff001fefba = t185;
    *(uint8_t*)0x7fff001fefb9 = t186;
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

    // 0x1803ae329: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bf38d8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bf38e9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809a3c46: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809a3c55: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x2d;
    *(uint8_t*)0x7fff001fec66 = 0xb0;
    *(uint8_t*)0x7fff001fec65 = 0xf5;
    *(uint8_t*)0x7fff001fec64 = 0x4f;
    *(uint8_t*)0x7fff001fec63 = 0x73;
    *(uint8_t*)0x7fff001fec62 = 0x51;
    *(uint8_t*)0x7fff001fec61 = 0x4c;
    *(uint64_t*)0x7fff001fec60 = v2792;

    // 0x1809a3c61: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t187;
    *(uint8_t*)0x7fff001fecd6 = t188;
    *(uint8_t*)0x7fff001fecd5 = t189;
    *(uint8_t*)0x7fff001fecd4 = t190;
    *(uint8_t*)0x7fff001fecd3 = t191;
    *(uint8_t*)0x7fff001fecd2 = t192;
    *(uint8_t*)0x7fff001fecd1 = t193;
    *(uint64_t*)0x7fff001fecd0 = v2805;

    // 0x1809a3c6d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t194;
    *(uint8_t*)0x7fff001fecce = t195;
    *(uint8_t*)0x7fff001feccd = t196;
    *(uint8_t*)0x7fff001feccc = t197;
    *(uint8_t*)0x7fff001feccb = t198;
    *(uint8_t*)0x7fff001fecca = t199;
    *(uint8_t*)0x7fff001fecc9 = t200;
    *(uint64_t*)0x7fff001fecc8 = v2818;

    // 0x1809a3c90: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9caec89bd1bf1c57;

    // 0x1809a3c96: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2852;

    // 0x1809a3ca9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9caec89bd1bf1c58;

    // 0x1809a3cfe: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint8_t*)0x7fff001febd3 = 0x7f;
    *(uint8_t*)0x7fff001febd2 = 0xff;
    *(uint8_t*)0x7fff001febd1 = 0xb6;
    *(uint64_t*)0x7fff001febd0 = v2946;

    // 0x1809a3d11: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t201;
    *(uint8_t*)0x7fff001fecc6 = t202;
    *(uint8_t*)0x7fff001fecc5 = t203;
    *(uint8_t*)0x7fff001fecc4 = t204;
    *(uint8_t*)0x7fff001fecc3 = t205;
    *(uint8_t*)0x7fff001fecc2 = t206;
    *(uint8_t*)0x7fff001fecc1 = t207;
    *(uint64_t*)0x7fff001fecc0 = v2963;

    // 0x1809a3d20: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2976;

    // 0x1809a3d2f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t208;
    *(uint8_t*)0x7fff001fecbe = t209;
    *(uint8_t*)0x7fff001fecbd = t210;
    *(uint8_t*)0x7fff001fecbc = t211;
    *(uint8_t*)0x7fff001fecbb = t212;
    *(uint8_t*)0x7fff001fecba = t213;
    *(uint8_t*)0x7fff001fecb9 = t214;
    *(uint64_t*)0x7fff001fecb8 = v2989;

    // 0x1809a3d3e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t215;
    *(uint8_t*)0x7fff001fed46 = t216;
    *(uint8_t*)0x7fff001fed45 = t217;
    *(uint8_t*)0x7fff001fed44 = t218;
    *(uint8_t*)0x7fff001fed43 = t219;
    *(uint8_t*)0x7fff001fed42 = t220;
    *(uint8_t*)0x7fff001fed41 = t221;
    *(uint64_t*)0x7fff001fed40 = v3002;

    // 0x1809a3d4d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t222;
    *(uint8_t*)0x7fff001fecb6 = t223;
    *(uint8_t*)0x7fff001fecb5 = t224;
    *(uint8_t*)0x7fff001fecb4 = t225;
    *(uint8_t*)0x7fff001fecb3 = t226;
    *(uint8_t*)0x7fff001fecb2 = t227;
    *(uint8_t*)0x7fff001fecb1 = t228;
    *(uint64_t*)0x7fff001fecb0 = v3015;

    // 0x1809a3d5c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3028;

    // 0x1809a3d68: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t229;
    *(uint8_t*)0x7fff001fecae = t230;
    *(uint8_t*)0x7fff001fecad = t231;
    *(uint8_t*)0x7fff001fecac = t232;
    *(uint8_t*)0x7fff001fecab = t233;
    *(uint8_t*)0x7fff001fecaa = t234;
    *(uint8_t*)0x7fff001feca9 = t235;
    *(uint64_t*)0x7fff001feca8 = v3041;

    // 0x1809a3d77: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v3054;

    // 0x1809a3d86: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = t236;
    *(uint8_t*)0x7fff001febde = t237;
    *(uint8_t*)0x7fff001febdd = t238;
    *(uint8_t*)0x7fff001febdc = t239;
    *(uint8_t*)0x7fff001febdb = t240;
    *(uint8_t*)0x7fff001febda = t241;
    *(uint8_t*)0x7fff001febd9 = t242;
    *(uint64_t*)0x7fff001febd8 = v3067;

    // 0x1809a3d95: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3080;

    // 0x1809a3d9c: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed90 = v2938;

    // 0x1809a3ddb: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed90 = v3142;

    // 0x1809a3e1a: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed90 = v3203;

    // 0x1809a3e59: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed90 = v3264;

    // 0x1809a3e6a: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v2915;

    // 0x1809a3eaa: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v2884;

    // 0x1809a3eb1: mov qword ptr [rdx + r9], rax
    *(uint64_t*)0x7fff001fed90 = v3356;

    // 0x1809a3ef8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf0af5b0d7d07541d;

    // 0x1809a3efe: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3453;

    // 0x1809a3f0e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf0af5b0d7d07541e;

    // 0x1809a3f17: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3483;

    // 0x1809a3f21: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2831;

    // 0x1809a3f45: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3539;

    // 0x1809a3f4c: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1809a3f5a: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3572;

    // 0x1809a3f64: mov qword ptr [rbp - 0x250], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xee;
    *(uint64_t*)0x7fff001febe0 = v2673;

    // 0x1809a3f78: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3612;

    // 0x1809a3fd5: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v3703;

    // 0x1809a4009: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1;
    *(uint8_t*)0x7fff001fec81 = 0x2;
    *(uint8_t*)0x7fff001fec80 = 0x1a;
    *(uint32_t*)0x7fff001fec80 = 0x1021a;

    // 0x1809a401d: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fec7f = 0x40;
    *(uint8_t*)0x7fff001fec7e = 0x86;
    *(uint8_t*)0x7fff001fec7d = 0x8f;
    *(uint8_t*)0x7fff001fec7c = 0x7d;
    *(uint8_t*)0x7fff001fec7b = 0x7b;
    *(uint8_t*)0x7fff001fec7a = 0xc;
    *(uint8_t*)0x7fff001fec79 = 0x9b;
    *(uint64_t*)0x7fff001fec78 = v3695;

    // 0x1809a4028: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3828;

    // 0x1809a4031: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x4f36491;

    // 0x1809a4049: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3798;

    // 0x1809a4054: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3889;

    // 0x1809a4061: mov dword ptr [rbp - 0x7c], r11d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1809a406a: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfb0c9b6f;

    // 0x1809a4089: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v3988;

    // 0x1809a4097: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4013;

    // 0x1809a409e: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1bcb8414;

    // 0x1809a40b2: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0xe4347bec;

    // 0x1809a40bd: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1bcb8414;

    // 0x1809a415f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4277;

    // 0x1809a4170: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v4143;

    // 0x1809a4199: mov qword ptr [rbp - 0x120], rbx
    *(uint64_t*)0x7fff001fed10 = v4239;

    // 0x1809a41b2: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4386;

    // 0x1809a41fc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc681a74ed7eefbca;

    // 0x1809a4202: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v4490;

    // 0x1809a4213: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4507;

    // 0x1809a42ed: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4729;

    // 0x1809a4318: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4781;

    // 0x1809a4340: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4684;

    // 0x1809a4347: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v4844;

    // 0x1809a4375: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4896;

    // 0x1809a43ae: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v4969;

    // 0x1809a43bc: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v4990;

    // 0x1809a4416: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v4593;

    // 0x1809a442a: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4430: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x17829d96;

    // 0x1809a4461: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a446e: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4482: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xb017a1f;

    // 0x1809a44e7: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x9c;
    *(uint8_t*)0x7fff001fec56 = 0x67;
    *(uint8_t*)0x7fff001fec55 = 0x75;
    *(uint8_t*)0x7fff001fec54 = 0x4a;
    *(uint8_t*)0x7fff001fec53 = 0x9a;
    *(uint8_t*)0x7fff001fec52 = 0x3c;
    *(uint8_t*)0x7fff001fec51 = 0xe4;
    *(uint64_t*)0x7fff001fec50 = v5389;

    // 0x1809a44fe: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5412;

    // 0x1809a4513: cmp rax, r9
    *(bytes<0>*)<sym> = 0x8;

    // 0x1809a4518: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5443;

    // 0x1809a4526: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x60;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x4;
    *(uint64_t*)0x7fff001fec40 = v5486;

    // 0x1809a4542: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x1f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xe9;
    *(uint64_t*)0x7fff001fec48 = v5518;

    // 0x1809a4557: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0xe;
    *(uint8_t*)0x7fff001fec86 = 0x1;
    *(uint8_t*)0x7fff001fec85 = 0x8e;
    *(uint8_t*)0x7fff001fec84 = 0xca;
    *(uint32_t*)0x7fff001fec84 = 0xe018eca;

    // 0x1809a4564: cmp rax, 0xc
    *(bytes<0>*)<sym> = 0x400;

    // 0x1809a4577: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x60;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x4;
    *(uint64_t*)0x7fff001fec20 = v5591;

    // 0x1809a458a: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5301;

    // 0x1809a4593: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5613;

    // 0x1809a45a8: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x1f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xe9;
    *(uint64_t*)0x7fff001fec28 = v5676;

    // 0x1809a45f7: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0xc0;
    *(uint8_t*)0x7fff001fec92 = 0x15;
    *(uint8_t*)0x7fff001fec91 = 0x42;
    *(uint64_t*)0x7fff001fec90 = v5305;

    // 0x1809a4611: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfd23;

    // 0x1809a461a: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xfa46;

    // 0x1809a4633: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x236;

    // 0x1809a4649: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a46a1: cmp si, r15w
    *(bytes<0>*)<sym> = 0xff56;

    // 0x1809a46ac: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0xaa;

    // 0x1809a46be: cmp cx, r15w
    *(bytes<0>*)<sym> = 0xfeac;

    // 0x1809a46c9: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x1eac;

    // 0x1809a46ee: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a46fa: cmp r10w, cx
    *(bytes<0>*)<sym> = 0x33a;

    // 0x1809a472d: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x24674236;

    // 0x1809a4745: cmp rax, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x10;

    // 0x1809a475a: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x60;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x4;
    *(uint64_t*)0x7fff001fec30 = v6339;

    // 0x1809a4780: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v6381;

    // 0x1809a4789: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v6399;

    // 0x1809a4793: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v6412;

    // 0x1809a47de: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x1f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xe9;
    *(uint64_t*)0x7fff001fec38 = v6495;

    // 0x1809a4839: cmp dx, cx
    *(bytes<0>*)<sym> = 0xeb00;

    // 0x1809a484d: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a485c: cmp r11w, bx
    *(bytes<0>*)<sym> = 0xf72d;

    // 0x1809a4876: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0xf1e6;

    // 0x1809a4898: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0xc0;
    *(uint8_t*)0x7fff001fec72 = 0x15;
    *(uint8_t*)0x7fff001fec71 = 0x42;
    *(uint64_t*)0x7fff001fec70 = v6512;

    // 0x1809a48a9: mov qword ptr [rbp - 0x140], r9
    *(uint64_t*)0x7fff001fecf0 = v6463;

    // 0x1809a48d3: cmp word ptr [rbp - 0x20], di
    *(bytes<0>*)<sym> = 0xeece;

    // 0x1809a48de: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x1132;

    // 0x1809a48f0: cmp r8w, di
    *(bytes<0>*)<sym> = 0xffbc;

    // 0x1809a48fd: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x1fbc;

    // 0x1809a491a: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0xfedf;

    // 0x1809a492f: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x2f5;

    // 0x1809a4962: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x5a6d80f0;

    // 0x1809a497a: cmp rax, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x14;

    // 0x1809a49a3: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x60;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x4;
    *(uint64_t*)0x7fff001fec08 = v7190;

    // 0x1809a49bb: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7214;

    // 0x1809a49d9: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x1f;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x1f;
    *(uint8_t*)0x7fff001fec11 = 0xe9;
    *(uint64_t*)0x7fff001fec10 = v7274;

    // 0x1809a49e5: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xc0;
    *(uint8_t*)0x7fff001fed7a = 0x15;
    *(uint8_t*)0x7fff001fed79 = 0x42;
    *(uint64_t*)0x7fff001fed78 = v7244;

    // 0x1809a4a42: cmp bx, cx
    *(bytes<0>*)<sym> = 0xfd23;

    // 0x1809a4a57: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4a60: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xfa46;

    // 0x1809a4a73: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v7526;

    // 0x1809a4a86: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4ab9: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x1675;

    // 0x1809a4ad8: cmp word ptr [rbp - 0x68], r15w
    *(bytes<0>*)<sym> = 0xff56;

    // 0x1809a4ae4: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0xaa;

    // 0x1809a4af5: cmp si, r15w
    *(bytes<0>*)<sym> = 0xfeac;

    // 0x1809a4b01: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x1eac;

    // 0x1809a4b20: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b26: test dword ptr [rbp - 0x138], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b46: cmp word ptr [rbp - 0x88], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b68: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b96: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x8acea991;

    // 0x1809a4bae: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x400;

    // 0x1809a4bc0: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x60;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x4;
    *(uint64_t*)0x7fff001febf8 = v8016;

    // 0x1809a4bd6: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x1f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xe9;
    *(uint64_t*)0x7fff001fec00 = v8044;

    // 0x1809a4bfd: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v8079;

    // 0x1809a4c06: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8097;

    // 0x1809a4c10: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v8110;

    // 0x1809a4c3e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8138;

    // 0x1809a4c52: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7864;

    // 0x1809a4c97: mov dword ptr [rbp - 0x10], r11d
    *(uint32_t*)0x7fff001fee20 = 0xaa;

    // 0x1809a4cb1: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4cbb: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4ccc: mov dword ptr [rbp - 0x1a4], ecx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0xaa;
    *(uint32_t*)0x7fff001fec8c = 0xaa;

    // 0x1809a4cde: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0xaa;
    *(uint32_t*)0x7fff001fec88 = 0xaa;

    // 0x1809a4ce7: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0xffffe2dd;

    // 0x1809a4cf8: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x6;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v8450;

    // 0x1809a4d0e: cmp di, r13w
    *(bytes<0>*)<sym> = 0x1ade;

    // 0x1809a4d60: cmp word ptr [rbp - 0x10], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4d6b: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4d7b: cmp word ptr [rbp - 0x1a8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4d8c: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4d9d: test dword ptr [rbp - 0x1d8], 0x1fff
    *(bytes<0>*)<sym> = 0xab;

    // 0x1809a4db3: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xab;

    // 0x1809a4dbd: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0xfebf;

    // 0x1809a4dca: test r12d, 0x1fff
    *(bytes<0>*)<sym> = 0x1ebf;

    // 0x1809a4e03: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x41435c6c;

    // 0x1809a4e1b: cmp rax, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1809a4e3b: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fed90 = v8919;

    // 0x1809a4e8d: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xed;
    *(uint64_t*)0x7fff001fed00 = v9002;

    // 0x1809a4ee8: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9115;

    // 0x1809a4f1e: cmp dword ptr [rbp - 0x1b0], ebx
    *(bytes<0>*)<sym> = 0xe4f36491;

    // 0x1809a4f29: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffbec;

    // 0x1809a4f64: cmp dword ptr [rbp - 0x7c], ebx
    *(bytes<0>*)<sym> = 0xfbcb8415;

    // 0x1809a4f6e: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x4347beb;

    // 0x1809a4f7f: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4fa2: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a5035: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x33;
    *(uint8_t*)0x7fff001fed1e = 0x82;
    *(uint8_t*)0x7fff001fed1d = 0x6c;
    *(uint8_t*)0x7fff001fed1c = 0xcd;
    *(uint8_t*)0x7fff001fed1b = 0x7b;
    *(uint8_t*)0x7fff001fed1a = 0x7f;
    *(uint8_t*)0x7fff001fed19 = 0xf9;
    *(uint64_t*)0x7fff001fed18 = v9526;

    // 0x1809a5167: cmp r9, rax
    *(bytes<0>*)<sym> = 0xaf3de6b301865869;

    // 0x1809a5177: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9890;

    // 0x1809a5236: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10109;

    // 0x1809a524e: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xfe;
    *(uint8_t*)0x7fff001fed35 = 0x66;
    *(uint8_t*)0x7fff001fed34 = 0xf6;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xf1;
    *(uint8_t*)0x7fff001fed31 = 0x5a;
    *(uint64_t*)0x7fff001fed30 = v10141;

    // 0x1809a52ca: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10265;

    // 0x1809a5302: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10329;

    // 0x1809a5313: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x6c;
    *(uint8_t*)0x7fff001fed26 = 0x42;
    *(uint8_t*)0x7fff001fed25 = 0xd3;
    *(uint8_t*)0x7fff001fed24 = 0x41;
    *(uint8_t*)0x7fff001fed23 = 0x6a;
    *(uint8_t*)0x7fff001fed22 = 0x43;
    *(uint8_t*)0x7fff001fed21 = 0x73;
    *(uint64_t*)0x7fff001fed20 = v10360;

    // 0x1809a5438: setne byte ptr [rbp - 0x7c]
    *(uint8_t*)0x7fff001fedb4 = 0x0;

    // 0x1809a5442: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10692;

    // 0x1809a5478: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0x28;
    *(uint8_t*)0x7fff001fed2d = 0x22;
    *(uint8_t*)0x7fff001fed2c = 0x82;
    *(uint8_t*)0x7fff001fed2b = 0x6d;
    *(uint8_t*)0x7fff001fed2a = 0xd7;
    *(uint8_t*)0x7fff001fed29 = 0x8c;
    *(uint64_t*)0x7fff001fed28 = v10763;

    // 0x1809a54d6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xef;
    *(uint8_t*)0x7fff001fed5e = 0x7b;
    *(uint8_t*)0x7fff001fed5d = 0x78;
    *(uint8_t*)0x7fff001fed5c = 0x6d;
    *(uint8_t*)0x7fff001fed5b = 0x9f;
    *(uint8_t*)0x7fff001fed5a = 0xb0;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v10872;

    // 0x1809a54fb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10915;

    // 0x1809a557b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11064;

    // 0x1809a5593: cmp r14, rcx
    *(bytes<0>*)<sym> = t243;

    // 0x1809a55d9: cmp r12, rcx
    *(bytes<0>*)<sym> = t244;

    // 0x1809a5619: cmp r13, rcx
    *(bytes<0>*)<sym> = t245;

    // 0x1809a5624: and ecx, r14d
    *(bytes<0>*)<sym> = t246;

    // 0x1809a5659: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = t247;
    *(uint8_t*)0x7fff001fed16 = t248;
    *(uint8_t*)0x7fff001fed15 = t249;
    *(uint8_t*)0x7fff001fed14 = t250;
    *(uint8_t*)0x7fff001fed13 = t251;
    *(uint8_t*)0x7fff001fed12 = t252;
    *(uint8_t*)0x7fff001fed11 = t253;
    *(uint64_t*)0x7fff001fed10 = v11334;

    // 0x1809a569a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xcb;
    *(uint8_t*)0x7fff001feda6 = 0x7d;
    *(uint8_t*)0x7fff001feda5 = 0x4;
    *(uint8_t*)0x7fff001feda4 = 0xb1;
    *(uint8_t*)0x7fff001feda3 = 0x5d;
    *(uint8_t*)0x7fff001feda2 = 0xef;
    *(uint8_t*)0x7fff001feda1 = 0x91;
    *(uint64_t*)0x7fff001feda0 = v11426;

    // 0x1809a56b6: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v11456;

    // 0x1809a56bd: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11283;

    // 0x1809a56ce: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v11494;

    // 0x1809a56f8: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t254;
    *(uint8_t*)0x7fff001fecd6 = t255;
    *(uint8_t*)0x7fff001fecd5 = t256;
    *(uint8_t*)0x7fff001fecd4 = t257;
    *(uint8_t*)0x7fff001fecd3 = t258;
    *(uint8_t*)0x7fff001fecd2 = t259;
    *(uint8_t*)0x7fff001fecd1 = t260;
    *(uint64_t*)0x7fff001fecd0 = v11528;

    // 0x1809a5709: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v11549;

    // 0x1809a571a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11571;

    // 0x1809a57a1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t261;
    *(uint8_t*)0x7fff001fed66 = t262;
    *(uint8_t*)0x7fff001fed65 = t263;
    *(uint8_t*)0x7fff001fed64 = t264;
    *(uint8_t*)0x7fff001fed63 = t265;
    *(uint8_t*)0x7fff001fed62 = t266;
    *(uint8_t*)0x7fff001fed61 = t267;
    *(uint64_t*)0x7fff001fed60 = v11716;

    // 0x1809a5800: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v11835;

    // 0x1809a58d1: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xdd;
    *(uint8_t*)0x7fff001fedf6 = 0x27;
    *(uint8_t*)0x7fff001fedf5 = 0xad;
    *(uint8_t*)0x7fff001fedf4 = 0xb6;
    *(uint8_t*)0x7fff001fedf3 = 0x51;
    *(uint8_t*)0x7fff001fedf2 = 0xf4;
    *(uint8_t*)0x7fff001fedf1 = 0x54;
    *(uint64_t*)0x7fff001fedf0 = v12056;

    // 0x1809a5939: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t268;
    *(uint8_t*)0x7fff001fed4e = t269;
    *(uint8_t*)0x7fff001fed4d = t270;
    *(uint8_t*)0x7fff001fed4c = t271;
    *(uint8_t*)0x7fff001fed4b = t272;
    *(uint8_t*)0x7fff001fed4a = t273;
    *(uint8_t*)0x7fff001fed49 = t274;
    *(uint64_t*)0x7fff001fed48 = v12187;

    // 0x1809a595e: mov edx, ecx
    *(bytes<0>*)<sym> = t275;

    // 0x1809a5960: and edx, edi
    *(bytes<0>*)<sym> = t276;

    // 0x1809a5969: and r8d, edi
    *(bytes<0>*)<sym> = t277;

    // 0x1809a597d: mov r9d, ecx
    *(bytes<0>*)<sym> = t278;

    // 0x1809a5980: and r9d, 7
    *(bytes<0>*)<sym> = t279;

    // 0x1809a5984: lea ebx, [r9 + r8*8]
    *(bytes<0>*)<sym> = t280;

    // 0x1809a5988: and ecx, 0x3c00000
    *(bytes<0>*)<sym> = t281;

    // 0x1809a598e: or ecx, ebx
    *(bytes<0>*)<sym> = t282;

    // 0x1809a5990: shl edx, 3
    *(bytes<0>*)<sym> = t283;

    // 0x1809a5997: cmp rdi, rdx
    *(bytes<0>*)<sym> = t284;

    // 0x1809a599a: adc ecx, 0
    *(bytes<0>*)<sym> = t285;

    // 0x1809a5a50: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12518;

    // 0x1809a5a8e: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t286;
    *(uint8_t*)0x7fff001fecbe = t287;
    *(uint8_t*)0x7fff001fecbd = t288;
    *(uint8_t*)0x7fff001fecbc = t289;
    *(uint8_t*)0x7fff001fecbb = t290;
    *(uint8_t*)0x7fff001fecba = t291;
    *(uint8_t*)0x7fff001fecb9 = t292;
    *(uint64_t*)0x7fff001fecb8 = v12571;

    // 0x1809a5b47: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t293;
    *(uint8_t*)0x7fff001fed46 = t294;
    *(uint8_t*)0x7fff001fed45 = t295;
    *(uint8_t*)0x7fff001fed44 = t296;
    *(uint8_t*)0x7fff001fed43 = t297;
    *(uint8_t*)0x7fff001fed42 = t298;
    *(uint8_t*)0x7fff001fed41 = t299;
    *(uint64_t*)0x7fff001fed40 = v12793;

    // 0x1809a5baf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xffffffff3feabd23;

    // 0x1809a5bb6: cmp rax, rdi
    *(bytes<0>*)<sym> = v12826;

    // 0x1809a5bd5: cmp r8, r9
    *(bytes<0>*)<sym> = v12903;

    // 0x1809a5bde: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a5bf4: mov dword ptr [r8 + rsi], ebx
    *(uint32_t*)0x7fff001fed90 = 0x41435c6c;

    // 0x1809a5c7f: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t300;
    *(uint8_t*)0x7fff001fed56 = t301;
    *(uint8_t*)0x7fff001fed55 = t302;
    *(uint8_t*)0x7fff001fed54 = t303;
    *(uint8_t*)0x7fff001fed53 = t304;
    *(uint8_t*)0x7fff001fed52 = t305;
    *(uint8_t*)0x7fff001fed51 = t306;
    *(uint64_t*)0x7fff001fed50 = v13204;

    // 0x1809a5cb2: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x71;
    *(uint8_t*)0x7fff001fedce = 0xe6;
    *(uint8_t*)0x7fff001fedcd = 0x17;
    *(uint8_t*)0x7fff001fedcc = 0x42;
    *(uint8_t*)0x7fff001fedcb = 0xa;
    *(uint8_t*)0x7fff001fedca = 0x81;
    *(uint8_t*)0x7fff001fedc9 = 0xb2;
    *(uint64_t*)0x7fff001fedc8 = v13242;

    // 0x1809a5d01: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v13350;

    // 0x1809a5d91: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t307;
    *(uint8_t*)0x7fff001fecae = t308;
    *(uint8_t*)0x7fff001fecad = t309;
    *(uint8_t*)0x7fff001fecac = t310;
    *(uint8_t*)0x7fff001fecab = t311;
    *(uint8_t*)0x7fff001fecaa = t312;
    *(uint8_t*)0x7fff001feca9 = t313;
    *(uint64_t*)0x7fff001feca8 = v13533;

    // 0x1809a5dc6: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a5dcd: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1809a5dfa: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a5e27: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13773;

    // 0x1809a5e48: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v13812;

    // 0x1809a5e52: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13843;

    // 0x1809a5e5c: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0xc0;
    *(uint8_t*)0x7fff001fecca = 0x15;
    *(uint8_t*)0x7fff001fecc9 = 0x42;
    *(uint64_t*)0x7fff001fecc8 = v13835;

    // 0x1809a5e73: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0xc0;
    *(uint8_t*)0x7fff001fecc2 = 0x15;
    *(uint8_t*)0x7fff001fecc1 = 0x42;
    *(uint64_t*)0x7fff001fecc0 = v13902;

    // 0x1809a5e93: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v13958;

    // 0x1809a5eb2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0xc0;
    *(uint8_t*)0x7fff001fed8a = 0x15;
    *(uint8_t*)0x7fff001fed89 = 0x42;
    *(uint64_t*)0x7fff001fed88 = v13996;

    // 0x1809a5ebc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14017;

    // 0x1809a5ee6: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v14091;

    // 0x1809a5ff9: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x26;
    *(uint8_t*)0x7fff001fee12 = 0x31;
    *(uint8_t*)0x7fff001fee11 = 0xd0;
    *(uint64_t*)0x7fff001fee10 = v14277;

    // 0x1809a6018: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v14463;

    // 0x1809a602d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14513;

    // 0x1809a6061: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14587;

    // 0x1809a6069: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14602;

    // 0x1809a6073: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14617;

    // 0x1809a609b: and qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = 0xc01542dd;

    // 0x1809a609f: and qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x80;
    *(uint8_t*)0x7fff001fee02 = 0x2a;
    *(uint8_t*)0x7fff001fee01 = 0x85;
    *(uint64_t*)0x7fff001fee00 = 0x1802a85ba;

    // 0x1809a60a6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14697;

    // 0x1809a60b2: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14723;

    // 0x1809a60c3: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x26;
    *(uint8_t*)0x7fff001fece2 = 0x31;
    *(uint8_t*)0x7fff001fece1 = 0xd0;
    *(uint64_t*)0x7fff001fece0 = v14742;

    // 0x1809a60cd: and qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x26;
    *(uint8_t*)0x7fff001fed9a = 0x31;
    *(uint8_t*)0x7fff001fed99 = 0xd0;
    *(uint64_t*)0x7fff001fed98 = 0x2631d087;

    // 0x1809a60d7: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xdc;
    *(uint8_t*)0x7fff001fecea = 0x17;
    *(uint8_t*)0x7fff001fece9 = 0x85;
    *(uint64_t*)0x7fff001fece8 = v14783;

    // 0x1809a60e4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0xdc;
    *(uint8_t*)0x7fff001fecf2 = 0x17;
    *(uint8_t*)0x7fff001fecf1 = 0x85;
    *(uint64_t*)0x7fff001fecf0 = v14808;

    // 0x1809a60f4: cmp qword ptr [rbp - 0x48], r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a60ff: cmp rcx, qword ptr [rbp - 0x1c0]
    *(bytes<0>*)<sym> = 0xc01542dd;

    // 0x1809a6109: cmp rcx, qword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = v14845;

    // 0x1809a6124: cmp rcx, r15
    *(bytes<0>*)<sym> = 0xffffffff3feabd23;

    // 0x1809a612b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14905;

    // 0x1809a6132: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a6139: mov dword ptr [rbp - 0x48], r8d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1809a6143: cmp qword ptr [rbp - 0x1a0], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a6151: cmp r11, rbx
    *(bytes<0>*)<sym> = 0xfffffffe7fd57a46;

    // 0x1809a615f: cmp qword ptr [rbp - 0xb8], rax
    *(bytes<0>*)<sym> = 0xffffffff3feabd23;

    // 0x1809a616c: cmp qword ptr [rbp - 0x28], rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a617a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffe7fd57a46;

    // 0x1809a618a: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xffffffff05d9ab00;

    // 0x1809a6190: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1809a61bd: cmp qword ptr [rbp - 0x140], rsi
    *(bytes<0>*)<sym> = 0xffffffffbbbf6000;

    // 0x1809a61c7: cmp r12, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a61e1: cmp r11, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a61f9: cmp r12, qword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a6218: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed97 = 0x33;
    *(uint8_t*)0x7fff001fed96 = 0x82;
    *(uint8_t*)0x7fff001fed95 = 0x6c;
    *(uint8_t*)0x7fff001fed94 = 0xcd;
    *(uint8_t*)0x7fff001fed93 = 0x7b;
    *(uint8_t*)0x7fff001fed92 = 0x7f;
    *(uint8_t*)0x7fff001fed91 = 0xf9;
    *(uint64_t*)0x7fff001fed90 = v15278;

    // 0x1809a621f: cmp r11, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = v15184;

    // 0x1809a6234: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xcb;
    *(uint8_t*)0x7fff001fee46 = 0x7d;
    *(uint8_t*)0x7fff001fee45 = 0x4;
    *(uint8_t*)0x7fff001fee44 = 0xb1;
    *(uint8_t*)0x7fff001fee43 = 0x5d;
    *(uint8_t*)0x7fff001fee42 = 0xef;
    *(uint8_t*)0x7fff001fee41 = 0x91;
    *(uint64_t*)0x7fff001fee40 = v15309;

    // 0x1809a623f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
    *(uint64_t*)0x7fff001fee48 = v15322;

    // 0x1809a624b: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t321;
    *(uint8_t*)0x7fff001fee7e = t322;
    *(uint8_t*)0x7fff001fee7d = t323;
    *(uint8_t*)0x7fff001fee7c = t324;
    *(uint8_t*)0x7fff001fee7b = t325;
    *(uint8_t*)0x7fff001fee7a = t326;
    *(uint8_t*)0x7fff001fee79 = t327;
    *(uint64_t*)0x7fff001fee78 = v15335;

    // 0x1809a6257: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t328;
    *(uint8_t*)0x7fff001feec6 = t329;
    *(uint8_t*)0x7fff001feec5 = t330;
    *(uint8_t*)0x7fff001feec4 = t331;
    *(uint8_t*)0x7fff001feec3 = t332;
    *(uint8_t*)0x7fff001feec2 = t333;
    *(uint8_t*)0x7fff001feec1 = t334;
    *(uint64_t*)0x7fff001feec0 = v15348;

    // 0x1809a6266: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v15361;

    // 0x1809a6275: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t335;
    *(uint8_t*)0x7fff001feee6 = t336;
    *(uint8_t*)0x7fff001feee5 = t337;
    *(uint8_t*)0x7fff001feee4 = t338;
    *(uint8_t*)0x7fff001feee3 = t339;
    *(uint8_t*)0x7fff001feee2 = t340;
    *(uint8_t*)0x7fff001feee1 = t341;
    *(uint64_t*)0x7fff001feee0 = v15374;

    // 0x1809a6284: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t342;
    *(uint8_t*)0x7fff001fef0e = t343;
    *(uint8_t*)0x7fff001fef0d = t344;
    *(uint8_t*)0x7fff001fef0c = t345;
    *(uint8_t*)0x7fff001fef0b = t346;
    *(uint8_t*)0x7fff001fef0a = t347;
    *(uint8_t*)0x7fff001fef09 = t348;
    *(uint64_t*)0x7fff001fef08 = v15387;

    // 0x1809a6293: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t349;
    *(uint8_t*)0x7fff001fef36 = t350;
    *(uint8_t*)0x7fff001fef35 = t351;
    *(uint8_t*)0x7fff001fef34 = t352;
    *(uint8_t*)0x7fff001fef33 = t353;
    *(uint8_t*)0x7fff001fef32 = t354;
    *(uint8_t*)0x7fff001fef31 = t355;
    *(uint64_t*)0x7fff001fef30 = v15400;

    // 0x1809a62a2: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v15413;

    // 0x1809a62b1: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
    *(uint64_t*)0x7fff001fef60 = v15426;

    // 0x1809a6390: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15712;

    // 0x1809a6480: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t363;
    *(uint8_t*)0x7fff001fefbe = t364;
    *(uint8_t*)0x7fff001fefbd = t365;
    *(uint8_t*)0x7fff001fefbc = t366;
    *(uint8_t*)0x7fff001fefbb = t367;
    *(uint8_t*)0x7fff001fefba = t368;
    *(uint8_t*)0x7fff001fefb9 = t369;
    *(uint64_t*)0x7fff001fefb8 = v15953;

    // 0x1809a64af: mov qword ptr [r12 + 0x190], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v15988;

    // 0x1809a650a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xcc;
    *(uint8_t*)0x7fff001fefde = 0x2f;
    *(uint8_t*)0x7fff001fefdd = 0x21;
    *(uint8_t*)0x7fff001fefdc = 0x53;
    *(uint8_t*)0x7fff001fefdb = 0xa4;
    *(uint8_t*)0x7fff001fefda = 0x82;
    *(uint8_t*)0x7fff001fefd9 = 0x36;
    *(uint64_t*)0x7fff001fefd8 = v16087;

    // 0x1809a651c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x2f;
    *(uint8_t*)0x7fff001fefe6 = 0x82;
    *(uint8_t*)0x7fff001fefe5 = 0xa1;
    *(uint8_t*)0x7fff001fefe4 = 0x9a;
    *(uint8_t*)0x7fff001fefe3 = 0xaf;
    *(uint8_t*)0x7fff001fefe2 = 0x1a;
    *(uint8_t*)0x7fff001fefe1 = 0x8c;
    *(uint64_t*)0x7fff001fefe0 = v16106;

    // 0x1809a652e: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xf8;
    *(uint8_t*)0x7fff001fefee = 0x4f;
    *(uint8_t*)0x7fff001fefed = 0xc2;
    *(uint8_t*)0x7fff001fefec = 0xa9;
    *(uint8_t*)0x7fff001fefeb = 0xe9;
    *(uint8_t*)0x7fff001fefea = 0xa3;
    *(uint8_t*)0x7fff001fefe9 = 0x83;
    *(uint64_t*)0x7fff001fefe8 = v16119;

    // 0x1809a654a: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t370;
    *(uint8_t*)0x7fff001feff6 = t371;
    *(uint8_t*)0x7fff001feff5 = t372;
    *(uint8_t*)0x7fff001feff4 = t373;
    *(uint8_t*)0x7fff001feff3 = t374;
    *(uint8_t*)0x7fff001feff2 = t375;
    *(uint8_t*)0x7fff001feff1 = t376;
    *(uint64_t*)0x7fff001feff0 = v16142;

    // 0x18040b94f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x18040b954;

    // 0x18040b95c: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x18040b95e;

    // 0x39de: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
