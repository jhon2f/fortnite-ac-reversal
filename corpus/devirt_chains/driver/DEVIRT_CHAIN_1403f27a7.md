# Devirtualized pseudocode — chain driver_1403f27a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f27a7` |
| seed | `0xf9f69fb14fbe667d` |
| insns_emulated | `3726` |
| expected_insns | `1150` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048b5d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1152 |
| raw mem_writes | 6212 |
| stmts after lifting | 2532 |
| constant-only writes before fold | 1539 |
| constant-only writes after fold  | 1539 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 882 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048b5f
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3351 * v3137)
    t3 = (v3368 * v3137)
    t4 = zext<?>(v3385)
    t5 = concat(extract<63:8>(v3386), 0x1)
    t6 = (v3397 + v3353)
    t7 = zext<?>(v4216)
    t8 = zext<?>(v4225)
    t9 = zext<?>(v4240)
   t10 = zext<?>(v4257)
   t11 = (v6277 ^ v6279)
   t12 = (v6281 * v6279)
   t13 = (v6292 >> 0x3c)
   t14 = (v6301 >> 0x20)
   t15 = (v6303 >> (zext<64>(extract<7:0>(v6294)) & 0x3f))
   t16 = (v6310 ^ v6288)
   t17 = (v6327 * v6279)
   t18 = (v6340 ^ v6338)
   t19 = (v6342 * v6338)
   t20 = (v6353 >> 0x3c)
   t21 = (v6362 >> 0x20)
   t22 = (v6364 >> (zext<64>(extract<7:0>(v6355)) & 0x3f))
   t23 = (v6371 ^ v6349)
   t24 = (v6378 * v6338)
   t25 = (v6385 ^ v6334)
   t26 = (v6398 ^ v6396)
   t27 = (v6400 * v6396)
   t28 = (v6411 >> 0x3c)
   t29 = (v6420 >> 0x20)
   t30 = (v6422 >> (zext<64>(extract<7:0>(v6413)) & 0x3f))
   t31 = (v6436 ^ v6389)
   t32 = (v6429 ^ v6407)
   t33 = (v6445 * v6396)
   t34 = (v6452 ^ v6334)
   t35 = (v6463 ^ v6456)
   t36 = (v6465 | v6438)
   t37 = (v6481 ^ v6479)
   t38 = (v6483 * v6479)
   t39 = (v6494 >> 0x3c)
   t40 = (v6503 >> 0x20)
   t41 = (v6505 >> (zext<64>(extract<7:0>(v6496)) & 0x3f))
   t42 = (v6512 ^ v6490)
   t43 = (v6519 * v6479)
   t44 = (v6526 ^ v6334)
   t45 = (v6537 ^ v6530)
   t46 = (v6539 | v6472)
   t47 = concat(0x0, ((v6610 == 1) ? 0x1 : 0x0))
   t48 = (v6275 ^ v6614)
   t49 = (v6616 * v6614)
   t50 = (v6627 >> 0x3c)
   t51 = (v6636 >> 0x20)
   t52 = (v6638 >> (zext<64>(extract<7:0>(v6629)) & 0x3f))
   t53 = (v6645 ^ v6623)
   t54 = (v6676 * v6614)
   t55 = (v6683 ^ v6334)
   t56 = (v6737 + v6729)
   t57 = (v7024 * v7026)
   t58 = (v7026 - v7034)
   t59 = (v7036 + v7051)
   t60 = (v7028 - v7059)
   t61 = (v7067 - v7032)
   t62 = (v7075 + v7051)
   t63 = (v7152 + v7051)
   t64 = (v7504 - v7497)
   t65 = (v7514 + v7506)
   t66 = (v7861 + v3353)
   t67 = (v7884 - v7886)
   t68 = (v7888 + v7896)
   t69 = (v8253 - v8251)
   t70 = (v8263 + v8255)
   t71 = (v8518 + v6687)
   t72 = (v8898 * v8896)
   t73 = (v8904 >> 0x20)
   t74 = (v8913 >> 0x3c)
   t75 = (v8906 >> (zext<64>(extract<7:0>(v8915)) & 0x3f))
   t76 = (v8922 ^ v8900)
   t77 = (v8929 * v8896)
   t78 = (v8936 ^ v8890)
   t79 = (v8947 * v8940)
   t80 = (v8953 ^ v8949)
   t81 = (v8955 * v8888)
   t82 = (v8966 * v8940)
   t83 = -(v8968)
   t84 = (v8984 * v8940)
   t85 = -(v8986)
   t86 = (v9002 * v8940)
   t87 = (v9008 ^ v8890)
   t88 = (v9010 ^ v9004)
   t89 = (v8892 * v8940)
   t90 = (v9044 - v9040)
   t91 = extract<63:56>(v2048)
   t92 = extract<55:48>(v2048)
   t93 = extract<47:40>(v2048)
   t94 = extract<39:32>(v2048)
   t95 = extract<31:24>(v2048)
   t96 = extract<23:16>(v2048)
   t97 = extract<15:8>(v2048)
   t98 = extract<63:56>(v2050)
   t99 = extract<55:48>(v2050)
  t100 = extract<47:40>(v2050)
  t101 = extract<39:32>(v2050)
  t102 = extract<31:24>(v2050)
  t103 = extract<23:16>(v2050)
  t104 = extract<15:8>(v2050)
  t105 = extract<63:56>(v2054)
  t106 = extract<55:48>(v2054)
  t107 = extract<47:40>(v2054)
  t108 = extract<39:32>(v2054)
  t109 = extract<31:24>(v2054)
  t110 = extract<23:16>(v2054)
  t111 = extract<15:8>(v2054)
  t112 = extract<63:56>(v2058)
  t113 = extract<55:48>(v2058)
  t114 = extract<47:40>(v2058)
  t115 = extract<39:32>(v2058)
  t116 = extract<31:24>(v2058)
  t117 = extract<23:16>(v2058)
  t118 = extract<15:8>(v2058)
  t119 = extract<63:56>(v2056)
  t120 = extract<55:48>(v2056)
  t121 = extract<47:40>(v2056)
  t122 = extract<39:32>(v2056)
  t123 = extract<31:24>(v2056)
  t124 = extract<23:16>(v2056)
  t125 = extract<15:8>(v2056)
  t126 = extract<63:56>(v2051)
  t127 = extract<55:48>(v2051)
  t128 = extract<47:40>(v2051)
  t129 = extract<39:32>(v2051)
  t130 = extract<31:24>(v2051)
  t131 = extract<23:16>(v2051)
  t132 = extract<15:8>(v2051)
  t133 = extract<63:56>(v2053)
  t134 = extract<55:48>(v2053)
  t135 = extract<47:40>(v2053)
  t136 = extract<39:32>(v2053)
  t137 = extract<31:24>(v2053)
  t138 = extract<23:16>(v2053)
  t139 = extract<15:8>(v2053)
  t140 = extract<63:56>(v2055)
  t141 = extract<55:48>(v2055)
  t142 = extract<47:40>(v2055)
  t143 = extract<39:32>(v2055)
  t144 = extract<31:24>(v2055)
  t145 = extract<23:16>(v2055)
  t146 = extract<15:8>(v2055)
  t147 = extract<63:56>(v2057)
  t148 = extract<55:48>(v2057)
  t149 = extract<47:40>(v2057)
  t150 = extract<39:32>(v2057)
  t151 = extract<31:24>(v2057)
  t152 = extract<23:16>(v2057)
  t153 = extract<15:8>(v2057)
  t154 = extract<63:56>(v2403)
  t155 = extract<55:48>(v2403)
  t156 = extract<47:40>(v2403)
  t157 = extract<39:32>(v2403)
  t158 = extract<31:24>(v2403)
  t159 = extract<23:16>(v2403)
  t160 = extract<15:8>(v2403)
  t161 = extract<63:56>(v2059)
  t162 = extract<55:48>(v2059)
  t163 = extract<47:40>(v2059)
  t164 = extract<39:32>(v2059)
  t165 = extract<31:24>(v2059)
  t166 = extract<23:16>(v2059)
  t167 = extract<15:8>(v2059)
  t168 = extract<63:56>(v2049)
  t169 = extract<55:48>(v2049)
  t170 = extract<47:40>(v2049)
  t171 = extract<39:32>(v2049)
  t172 = extract<31:24>(v2049)
  t173 = extract<23:16>(v2049)
  t174 = extract<15:8>(v2049)
  t175 = extract<63:56>(v3018)
  t176 = extract<55:48>(v3018)
  t177 = extract<47:40>(v3018)
  t178 = extract<39:32>(v3018)
  t179 = extract<31:24>(v3018)
  t180 = extract<23:16>(v3018)
  t181 = extract<15:8>(v3018)
  t182 = extract<63:56>(v3047)
  t183 = extract<55:48>(v3047)
  t184 = extract<47:40>(v3047)
  t185 = extract<39:32>(v3047)
  t186 = extract<31:24>(v3047)
  t187 = extract<23:16>(v3047)
  t188 = extract<15:8>(v3047)
  t189 = extract<63:56>(v3085)
  t190 = extract<55:48>(v3085)
  t191 = extract<47:40>(v3085)
  t192 = extract<39:32>(v3085)
  t193 = extract<31:24>(v3085)
  t194 = extract<23:16>(v3085)
  t195 = extract<15:8>(v3085)
  t196 = extract<63:56>(v3100)
  t197 = extract<55:48>(v3100)
  t198 = extract<47:40>(v3100)
  t199 = extract<39:32>(v3100)
  t200 = extract<31:24>(v3100)
  t201 = extract<23:16>(v3100)
  t202 = extract<15:8>(v3100)
  t203 = extract<63:56>(v3139)
  t204 = extract<55:48>(v3139)
  t205 = extract<47:40>(v3139)
  t206 = extract<39:32>(v3139)
  t207 = extract<31:24>(v3139)
  t208 = extract<23:16>(v3139)
  t209 = extract<15:8>(v3139)
  t210 = extract<63:56>(v3152)
  t211 = extract<55:48>(v3152)
  t212 = extract<47:40>(v3152)
  t213 = extract<39:32>(v3152)
  t214 = extract<31:24>(v3152)
  t215 = extract<23:16>(v3152)
  t216 = extract<15:8>(v3152)
  t217 = extract<63:56>(v3165)
  t218 = extract<55:48>(v3165)
  t219 = extract<47:40>(v3165)
  t220 = extract<39:32>(v3165)
  t221 = extract<31:24>(v3165)
  t222 = extract<23:16>(v3165)
  t223 = extract<15:8>(v3165)
  t224 = extract<63:56>(v3353)
  t225 = extract<55:48>(v3353)
  t226 = extract<47:40>(v3353)
  t227 = extract<39:32>(v3353)
  t228 = extract<31:24>(v3353)
  t229 = extract<23:16>(v3353)
  t230 = extract<15:8>(v3353)
  t231 = extract<63:56>(v3370)
  t232 = extract<55:48>(v3370)
  t233 = extract<47:40>(v3370)
  t234 = extract<39:32>(v3370)
  t235 = extract<31:24>(v3370)
  t236 = extract<23:16>(v3370)
  t237 = extract<15:8>(v3370)
  t238 = extract<31:0>(v2896)
  t239 = extract<63:56>(v3401)
  t240 = extract<55:48>(v3401)
  t241 = extract<47:40>(v3401)
  t242 = extract<39:32>(v3401)
  t243 = extract<31:24>(v3401)
  t244 = extract<23:16>(v3401)
  t245 = extract<15:8>(v3401)
  t246 = (0xb771cd00 - extract<31:0>(v4214))
  t247 = (v4216 + 0x1cbdb2ec)
  t248 = (extract<31:0>(v4238) - extract<31:0>(v4214))
  t249 = extract<31:0>(v4214)
  t250 = extract<31:24>(v4214)
  t251 = extract<23:16>(v4214)
  t252 = extract<15:8>(v4214)
  t253 = extract<7:0>(v4214)
  t254 = extract<63:56>(v6687)
  t255 = extract<55:48>(v6687)
  t256 = extract<47:40>(v6687)
  t257 = extract<39:32>(v6687)
  t258 = extract<31:24>(v6687)
  t259 = extract<23:16>(v6687)
  t260 = extract<15:8>(v6687)
  t261 = extract<63:56>(v7865)
  t262 = extract<55:48>(v7865)
  t263 = extract<47:40>(v7865)
  t264 = extract<39:32>(v7865)
  t265 = extract<31:24>(v7865)
  t266 = extract<23:16>(v7865)
  t267 = extract<15:8>(v7865)
  t268 = extract<63:56>(v8099)
  t269 = extract<55:48>(v8099)
  t270 = extract<47:40>(v8099)
  t271 = extract<39:32>(v8099)
  t272 = extract<31:24>(v8099)
  t273 = extract<23:16>(v8099)
  t274 = extract<15:8>(v8099)
  t275 = extract<63:56>(v8305)
  t276 = extract<55:48>(v8305)
  t277 = extract<47:40>(v8305)
  t278 = extract<39:32>(v8305)
  t279 = extract<31:24>(v8305)
  t280 = extract<23:16>(v8305)
  t281 = extract<15:8>(v8305)
  t282 = extract<63:56>(v8526)
  t283 = extract<55:48>(v8526)
  t284 = extract<47:40>(v8526)
  t285 = extract<39:32>(v8526)
  t286 = extract<31:24>(v8526)
  t287 = extract<23:16>(v8526)
  t288 = extract<15:8>(v8526)
  t289 = extract<63:56>(v8725)
  t290 = extract<55:48>(v8725)
  t291 = extract<47:40>(v8725)
  t292 = extract<39:32>(v8725)
  t293 = extract<31:24>(v8725)
  t294 = extract<23:16>(v8725)
  t295 = extract<15:8>(v8725)
  t296 = extract<63:56>(v8701)
  t297 = extract<55:48>(v8701)
  t298 = extract<47:40>(v8701)
  t299 = extract<39:32>(v8701)
  t300 = extract<31:24>(v8701)
  t301 = extract<23:16>(v8701)
  t302 = extract<15:8>(v8701)
  t303 = extract<63:56>(v8723)
  t304 = extract<55:48>(v8723)
  t305 = extract<47:40>(v8723)
  t306 = extract<39:32>(v8723)
  t307 = extract<31:24>(v8723)
  t308 = extract<23:16>(v8723)
  t309 = extract<15:8>(v8723)
  t310 = extract<63:56>(v8709)
  t311 = extract<55:48>(v8709)
  t312 = extract<47:40>(v8709)
  t313 = extract<39:32>(v8709)
  t314 = extract<31:24>(v8709)
  t315 = extract<23:16>(v8709)
  t316 = extract<15:8>(v8709)
  t317 = extract<63:56>(v8741)
  t318 = extract<55:48>(v8741)
  t319 = extract<47:40>(v8741)
  t320 = extract<39:32>(v8741)
  t321 = extract<31:24>(v8741)
  t322 = extract<23:16>(v8741)
  t323 = extract<15:8>(v8741)
  t324 = extract<63:56>(v8731)
  t325 = extract<55:48>(v8731)
  t326 = extract<47:40>(v8731)
  t327 = extract<39:32>(v8731)
  t328 = extract<31:24>(v8731)
  t329 = extract<23:16>(v8731)
  t330 = extract<15:8>(v8731)
  t331 = extract<63:56>(v8739)
  t332 = extract<55:48>(v8739)
  t333 = extract<47:40>(v8739)
  t334 = extract<39:32>(v8739)
  t335 = extract<31:24>(v8739)
  t336 = extract<23:16>(v8739)
  t337 = extract<15:8>(v8739)
  t338 = extract<7:0>(v9046)
  t339 = (0x2 * extract<7:0>(v9046))
  t340 = (0x3 * extract<7:0>(v9046))
  t341 = (0x4 * extract<7:0>(v9046))
  t342 = (0x5 * extract<7:0>(v9046))
  t343 = (0x6 * extract<7:0>(v9046))
  t344 = (0x7 * extract<7:0>(v9046))
  t345 = (0x8 * extract<7:0>(v9046))
  t346 = (0x9 * extract<7:0>(v9046))
  t347 = (0xa * extract<7:0>(v9046))
  t348 = (0xb * extract<7:0>(v9046))
  t349 = (0xc * extract<7:0>(v9046))
  t350 = (0xd * extract<7:0>(v9046))
  t351 = (0xe * extract<7:0>(v9046))
  t352 = (0xf * extract<7:0>(v9046))
  t353 = (0x10 * extract<7:0>(v9046))
  t354 = (0x11 * extract<7:0>(v9046))
  t355 = (0x12 * extract<7:0>(v9046))
  t356 = (0x13 * extract<7:0>(v9046))
  t357 = (0x14 * extract<7:0>(v9046))
  t358 = (0x15 * extract<7:0>(v9046))
  t359 = (0x16 * extract<7:0>(v9046))
  t360 = (0x17 * extract<7:0>(v9046))
  t361 = (0x18 * extract<7:0>(v9046))
  t362 = (0x19 * extract<7:0>(v9046))
  t363 = (0x1a * extract<7:0>(v9046))
  t364 = (0x1b * extract<7:0>(v9046))
  t365 = (0x1c * extract<7:0>(v9046))
  t366 = (0x1d * extract<7:0>(v9046))
  t367 = (0x1e * extract<7:0>(v9046))
  t368 = (0x1f * extract<7:0>(v9046))
  t369 = (0x20 * extract<7:0>(v9046))
  t370 = (0x21 * extract<7:0>(v9046))
  t371 = (0x22 * extract<7:0>(v9046))
  t372 = (0x23 * extract<7:0>(v9046))
  t373 = (0x24 * extract<7:0>(v9046))
  t374 = (0x25 * extract<7:0>(v9046))
  t375 = (0x26 * extract<7:0>(v9046))
  t376 = (0x27 * extract<7:0>(v9046))
  t377 = (0x28 * extract<7:0>(v9046))
  t378 = (0x29 * extract<7:0>(v9046))
  t379 = (0x2a * extract<7:0>(v9046))
  t380 = (0x2b * extract<7:0>(v9046))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416c6c25: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14217adb3: mov rbp, rsp
    rbp = v2770;

    // 0x14217adbd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14217adc8: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14217adef: mov rdi, rcx
    rdi = v2833;

    // 0x14217adf2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14217ae01: mov rsi, rcx
    rsi = v2839;

    // 0x14217ae1f: mov r10, rdi
    r10 = v2835;

    // 0x14217ae2f: setb bl
    rbx = t1;

    // 0x14217ae55: add rax, rdx
    rax = v2809;

    // 0x14217ae6c: mov r13, rdi
    r13 = v2919;

    // 0x14217ae82: mov r9, rdi
    r9 = v2979;

    // 0x14217ae95: sub rsi, rdx
    rsi = v2992;

    // 0x14217aea5: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14217aeb1: add rax, rdx
    rax = v3031;

    // 0x14217aeb4: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14217aec4: add rax, rdi
    rax = v3039;

    // 0x14217aed3: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14217aedf: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14217aee7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14217aefd: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14217af09: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14217af11: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14217af1d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14217af2c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14217af5d: mov rdi, rcx
    rdi = v3202;

    // 0x14217af74: mov r12, r10
    r12 = v2884;

    // 0x14217af7b: add rax, rsi
    rax = v3195;

    // 0x14217afaf: sub rsi, rdi
    rsi = v3295;

    // 0x14217afc2: mov r10, r15
    r10 = v3098;

    // 0x14217afc5: add rax, rdi
    rax = v3321;

    // 0x14217afcc: add rax, r8
    rax = v3331;

    // 0x14217afd9: imul rsi, rdx
    rsi = t2;

    // 0x14217afee: imul rdi, rdx
    rdi = t3;

    // 0x14217aff9: mov edx, ebx
    rdx = t4;

    // 0x14217affb: or dl, r9b
    rdx = t5;

    // 0x14217b001: imul rdx, rdi
    rdx = v3370;

    // 0x14217b005: add rdx, rsi
    rdx = t6;

    // 0x14217b023: mov rdx, rcx
    rdx = v3202;

    // 0x14217b03a: add rbx, rax
    rbx = v3424;

    // 0x14217b05a: mov rcx, r13
    rcx = v2960;

    // 0x14217b071: sub rax, rdx
    rax = v3505;

    // 0x14217b084: add rbx, rdx
    rbx = v3531;

    // 0x14217b08b: mov r8, r9
    r8 = v2981;

    // 0x14217b092: add rbx, rsi
    rbx = v3539;

    // 0x14217b0b9: mov r9, rdx
    r9 = v3574;

    // 0x14217b0c9: mov rsi, rdx
    rsi = v3613;

    // 0x14217b0e9: mov r14, rsi
    r14 = v3621;

    // 0x14217b0ec: mov r15, rsi
    r15 = v3621;

    // 0x14217b0fa: mov rax, rdx
    rax = v3642;

    // 0x14217b0fd: mov rdi, rdx
    rdi = v3642;

    // 0x14217b107: sub rax, r14
    rax = v3669;

    // 0x14217b11b: mov r13, r9
    r13 = v3609;

    // 0x14217b125: add r14, rdx
    r14 = v3698;

    // 0x14217b128: mov r8, rdx
    r8 = v3698;

    // 0x14217b132: add r14, rax
    r14 = v3692;

    // 0x14217b142: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2837;

    // 0x14217b171: add r9, rax
    r9 = v3788;

    // 0x14217b1a5: sub rax, rdx
    rax = v3865;

    // 0x14217b1b8: add r9, rdx
    r9 = v3891;

    // 0x14217b1bb: mov r10, qword ptr [rbp - 0x28]
    r10 = v2981;

    // 0x14217b1c3: add r9, rsi
    r9 = v3899;

    // 0x14217b1c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3124;

    // 0x14217b1e1: mov r13, rdx
    r13 = v3933;

    // 0x14217b1ec: mov rax, r15
    rax = v3652;

    // 0x14217b1ef: sub rax, r13
    rax = v3969;

    // 0x14217b1f2: mov rsi, rcx
    rsi = v3490;

    // 0x14217b1f9: mov rdx, rdi
    rdx = v3671;

    // 0x14217b1fc: sub rdx, r13
    rdx = v3985;

    // 0x14217b1ff: sub rdx, rax
    rdx = v3987;

    // 0x14217b202: add r13, r8
    r13 = v3727;

    // 0x14217b205: add r13, rax
    r13 = v3981;

    // 0x14217b20c: add r13, rdx
    r13 = v4019;

    // 0x14217b220: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3202;

    // 0x14217b238: add rdi, rax
    rdi = v4044;

    // 0x14217b25c: mov r8, rsi
    r8 = v3979;

    // 0x14217b273: sub rax, rcx
    rax = v4136;

    // 0x14217b283: mov r15, qword ptr [rbp - 0x20]
    r15 = v3329;

    // 0x14217b28a: add rdi, rcx
    rdi = v4164;

    // 0x14217b291: mov rsi, r10
    rsi = v3907;

    // 0x14217b294: add rdi, rdx
    rdi = v4172;

    // 0x14217b2a3: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3152;

    // 0x14217b2aa: sub eax, r10d
    rax = t7;

    // 0x14217b2ad: add eax, 0x1cbdb2ec
    rax = t8;

    // 0x14217b2b6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3139;

    // 0x14217b2ba: sub ecx, r10d
    rcx = t9;

    // 0x14217b2bd: sub ecx, eax
    rcx = t9;

    // 0x14217b2bf: add eax, r10d
    rax = t10;

    // 0x14217b2c5: add ecx, eax
    rcx = t10;

    // 0x14217b2ee: mov r12, qword ptr [rbp - 0x10]
    r12 = v3124;

    // 0x14217b2f2: mov rax, r12
    rax = v4314;

    // 0x14217b2f5: xor rax, rdi
    rax = v4312;

    // 0x14217b2fc: mov rcx, rax
    rcx = v4325;

    // 0x14217b303: mov rdx, rax
    rdx = v4325;

    // 0x14217b327: mov r10, r12
    r10 = v4314;

    // 0x14217b32a: xor r10, rax
    r10 = v4371;

    // 0x14217b331: mov rcx, r10
    rcx = v4382;

    // 0x14217b338: mov r13, r10
    r13 = v4382;

    // 0x14217b35a: mov r15, r12
    r15 = v4314;

    // 0x14217b35d: xor r15, rax
    r15 = v4433;

    // 0x14217b364: mov rcx, r15
    rcx = v4444;

    // 0x14217b36b: mov r10, r15
    r10 = v4444;

    // 0x14217b3a8: or rdx, rcx
    rdx = v4475;

    // 0x14217b3b8: mov r10, r12
    r10 = v4314;

    // 0x14217b3bb: xor r10, rdx
    r10 = v4534;

    // 0x14217b3c2: mov rcx, r10
    rcx = v4545;

    // 0x14217b3c9: mov r15, r10
    r15 = v4545;

    // 0x14217b416: imul rsi, rcx
    rsi = v4356;

    // 0x14217b41d: mov r15, qword ptr [rbp - 0x60]
    r15 = v3241;

    // 0x14217b432: lea rdx, [rdi + rax]
    rdx = v4511;

    // 0x14217b456: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3979;

    // 0x14217b45e: sub rcx, rsi
    rcx = v4711;

    // 0x14217b46e: mov rcx, rdi
    rcx = v4511;

    // 0x14217b475: add rcx, rax
    rcx = v4745;

    // 0x14217b478: add rcx, rsi
    rcx = v4753;

    // 0x14217b47b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2981;

    // 0x14217b483: add rcx, rdx
    rcx = v4761;

    // 0x14217b4bb: add rax, rcx
    rax = v4796;

    // 0x14217b4ec: mov r14, r11
    r14 = v2805;

    // 0x14217b4f2: sub rcx, rdx
    rcx = v4884;

    // 0x14217b506: add rax, rdx
    rax = v4910;

    // 0x14217b51a: add rcx, rsi
    rcx = v4928;

    // 0x14217b52e: mov rsi, r12
    rsi = v4314;

    // 0x14217b531: xor rsi, rax
    rsi = v4959;

    // 0x14217b538: mov rcx, rsi
    rcx = v4970;

    // 0x14217b53f: mov rdx, rsi
    rdx = v4970;

    // 0x14217b553: mov r8, r12
    r8 = v4314;

    // 0x14217b556: mov r11, r12
    r11 = v4314;

    // 0x14217b559: xor r8, rdi
    r8 = v4999;

    // 0x14217b560: mov rcx, r8
    rcx = v5012;

    // 0x14217b567: mov r10, r8
    r10 = v5012;

    // 0x14217b599: mov rdi, r12
    rdi = v4314;

    // 0x14217b59c: xor rdi, rsi
    rdi = v5080;

    // 0x14217b5a3: mov rcx, rdi
    rcx = v5091;

    // 0x14217b5aa: mov r8, rdi
    r8 = v5091;

    // 0x14217b5d5: mov r8, r12
    r8 = v4314;

    // 0x14217b5d8: xor r8, rsi
    r8 = v5147;

    // 0x14217b5df: mov rcx, r8
    rcx = v5158;

    // 0x14217b5e6: mov r10, r8
    r10 = v5158;

    // 0x14217b61a: mov r8, r12
    r8 = v4314;

    // 0x14217b61d: xor r8, rdi
    r8 = v5230;

    // 0x14217b624: mov rcx, r8
    rcx = v5241;

    // 0x14217b62b: mov r10, r8
    r10 = v5241;

    // 0x14217b651: mov r10, rdx
    r10 = v5305;

    // 0x14217b65e: mov r8, r12
    r8 = v4314;

    // 0x14217b661: xor r8, rdi
    r8 = v5309;

    // 0x14217b668: mov rcx, r8
    rcx = v5320;

    // 0x14217b66f: mov rdx, r8
    rdx = v5320;

    // 0x14217b676: shr rdx, cl
    rdx = v5335;

    // 0x14217b683: mov r12, qword ptr [rbp - 0x18]
    r12 = v4023;

    // 0x14217b6a3: mov r8, r11
    r8 = v5003;

    // 0x14217b6a6: xor r8, rdi
    r8 = v5393;

    // 0x14217b6ad: mov rcx, r8
    rcx = v5404;

    // 0x14217b6b4: mov rsi, r8
    rsi = v5404;

    // 0x14217b6bb: shr rsi, cl
    rsi = v5419;

    // 0x14217b6d2: mov r8, r11
    r8 = v5003;

    // 0x14217b6d5: xor r8, rdi
    r8 = v5451;

    // 0x14217b6dc: mov rcx, r8
    rcx = v5462;

    // 0x14217b6e3: mov r9, r8
    r9 = v5462;

    // 0x14217b71e: mov r8, r11
    r8 = v5003;

    // 0x14217b721: xor r8, rdi
    r8 = v5534;

    // 0x14217b728: mov rcx, r8
    rcx = v5545;

    // 0x14217b72f: mov r9, r8
    r9 = v5545;

    // 0x14217b75f: mov r8, r15
    r8 = v4667;

    // 0x14217b765: mov rdi, rcx
    rdi = v5618;

    // 0x14217b776: mov r9, r11
    r9 = v5003;

    // 0x14217b779: xor r9, rdx
    r9 = v5638;

    // 0x14217b780: mov rcx, r9
    rcx = v5649;

    // 0x14217b787: mov rsi, r9
    rsi = v5649;

    // 0x14217b791: mov r10, qword ptr [rbp - 0x30]
    r10 = v4619;

    // 0x14217b7b4: sub rdx, rax
    rdx = v5727;

    // 0x14217b7bb: add rdx, rax
    rdx = v5601;

    // 0x14217b7be: mov rax, rsi
    rax = v5709;

    // 0x14217b7c1: sub rax, rdx
    rax = v5749;

    // 0x14217b7db: mov r15, qword ptr [rbp - 0x58]
    r15 = v3180;

    // 0x14217b7df: mov rsi, r15
    rsi = v5771;

    // 0x14217b7e2: xor rsi, rax
    rsi = v5769;

    // 0x14217b7e9: mov rcx, rsi
    rcx = v5782;

    // 0x14217b7f0: mov rdi, rsi
    rdi = v5782;

    // 0x14217b7fe: add r13, rdx
    r13 = v5741;

    // 0x14217b812: mov rsi, r15
    rsi = v5771;

    // 0x14217b815: mov r8, r15
    r8 = v5771;

    // 0x14217b818: xor rsi, rdx
    rsi = v5834;

    // 0x14217b81f: mov rcx, rsi
    rcx = v5847;

    // 0x14217b826: mov rax, rsi
    rax = v5847;

    // 0x14217b83a: mov r15, r14
    r15 = v4882;

    // 0x14217b854: sub r14, r13
    r14 = v5920;

    // 0x14217b882: mov rdx, r8
    rdx = v5838;

    // 0x14217b885: xor r8, rdi
    r8 = v5970;

    // 0x14217b88c: mov rcx, r8
    rcx = v5981;

    // 0x14217b893: mov r9, r8
    r9 = v5981;

    // 0x14217b8ca: mov r9, rdx
    r9 = v5972;

    // 0x14217b8cd: mov rbx, rdx
    rbx = v5972;

    // 0x14217b8d0: xor r9, r8
    r9 = v6064;

    // 0x14217b8d7: mov rcx, r9
    rcx = v6077;

    // 0x14217b8de: mov r10, r9
    r10 = v6077;

    // 0x14217b8f2: mov r11, qword ptr [rbp - 0x40]
    r11 = v4186;

    // 0x14217b8f6: mov edx, dword ptr [rbp - 0x80]
    rdx = t10;

    // 0x14217b927: mov r10, rcx
    r10 = v6168;

    // 0x14217b938: mov rdi, rbx
    rdi = v6068;

    // 0x14217b93b: xor rdi, rsi
    rdi = v6188;

    // 0x14217b942: mov rcx, rdi
    rcx = v6199;

    // 0x14217b949: mov rdx, rdi
    rdx = v6199;

    // 0x14217b961: mov rsi, rdx
    rsi = v6239;

    // 0x14217b964: sub rsi, r13
    rsi = v6257;

    // 0x14217b967: sub rsi, r14
    rsi = v6259;

    // 0x14217b96a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3085;

    // 0x14217b96e: mov rdi, r8
    rdi = v6275;

    // 0x14217b97b: xor rdi, r9
    rdi = t11;

    // 0x14217b97e: imul rdi, r9
    rdi = t12;

    // 0x14217b982: mov rcx, rdi
    rcx = v6288;

    // 0x14217b985: shr rcx, 0x3c
    rcx = t13;

    // 0x14217b989: mov rdx, rdi
    rdx = v6288;

    // 0x14217b98c: shr rdx, 0x20
    rdx = t14;

    // 0x14217b990: shr rdx, cl
    rdx = t15;

    // 0x14217b9a0: xor rdx, rdi
    rdx = t16;

    // 0x14217b9a3: imul rdx, r9
    rdx = t17;

    // 0x14217b9b1: mov r9, r8
    r9 = v6275;

    // 0x14217b9b4: xor r9, rdi
    r9 = t18;

    // 0x14217b9b7: imul r9, rdi
    r9 = t19;

    // 0x14217b9bb: mov rcx, r9
    rcx = v6349;

    // 0x14217b9be: shr rcx, 0x3c
    rcx = t20;

    // 0x14217b9c2: mov rsi, r9
    rsi = v6349;

    // 0x14217b9c5: shr rsi, 0x20
    rsi = t21;

    // 0x14217b9c9: shr rsi, cl
    rsi = t22;

    // 0x14217b9cc: xor rsi, r9
    rsi = t23;

    // 0x14217b9cf: imul rsi, rdi
    rsi = t24;

    // 0x14217b9d3: xor rsi, rdx
    rsi = t25;

    // 0x14217b9e0: mov r9, r8
    r9 = v6275;

    // 0x14217b9e3: xor r9, rdi
    r9 = t26;

    // 0x14217b9e6: imul r9, rdi
    r9 = t27;

    // 0x14217b9ea: mov rcx, r9
    rcx = v6407;

    // 0x14217b9ed: shr rcx, 0x3c
    rcx = t28;

    // 0x14217b9f1: mov rbx, r9
    rbx = v6407;

    // 0x14217b9f4: shr rbx, 0x20
    rbx = t29;

    // 0x14217b9f8: shr rbx, cl
    rbx = t30;

    // 0x14217ba05: xor rcx, rsi
    rcx = t31;

    // 0x14217ba08: xor rbx, r9
    rbx = t32;

    // 0x14217ba0b: imul rbx, rdi
    rbx = t33;

    // 0x14217ba0f: xor rbx, rdx
    rbx = t34;

    // 0x14217ba1c: xor rdi, rbx
    rdi = t35;

    // 0x14217ba1f: or rdi, rcx
    rdi = t36;

    // 0x14217ba2c: mov r9, r8
    r9 = v6275;

    // 0x14217ba2f: xor r9, rsi
    r9 = t37;

    // 0x14217ba32: imul r9, rsi
    r9 = t38;

    // 0x14217ba36: mov rcx, r9
    rcx = v6490;

    // 0x14217ba39: shr rcx, 0x3c
    rcx = t39;

    // 0x14217ba3d: mov rbx, r9
    rbx = v6490;

    // 0x14217ba40: shr rbx, 0x20
    rbx = t40;

    // 0x14217ba44: shr rbx, cl
    rbx = t41;

    // 0x14217ba47: xor rbx, r9
    rbx = t42;

    // 0x14217ba4a: imul rbx, rsi
    rbx = t43;

    // 0x14217ba4e: xor rbx, rdx
    rbx = t44;

    // 0x14217ba5b: xor rcx, rbx
    rcx = t45;

    // 0x14217ba65: mov r10, qword ptr [rbp - 0x28]
    r10 = v2981;

    // 0x14217ba70: add r9, r13
    r9 = v5815;

    // 0x14217ba7d: sub rsi, r9
    rsi = v6571;

    // 0x14217ba8e: or rcx, rdi
    rcx = t46;

    // 0x14217ba91: sete r12b
    r12 = t47;

    // 0x14217ba9f: xor r8, rdi
    r8 = t48;

    // 0x14217baa2: imul r8, rdi
    r8 = t49;

    // 0x14217baa6: mov rcx, r8
    rcx = v6623;

    // 0x14217baa9: shr rcx, 0x3c
    rcx = t50;

    // 0x14217baad: mov rax, r8
    rax = v6623;

    // 0x14217bab0: shr rax, 0x20
    rax = t51;

    // 0x14217bab4: shr rax, cl
    rax = t52;

    // 0x14217bac1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4775;

    // 0x14217bac8: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4940;

    // 0x14217bad6: xor rax, r8
    rax = t53;

    // 0x14217bad9: imul rax, rdi
    rax = t54;

    // 0x14217badd: xor rax, rdx
    rax = t55;

    // 0x14217bae7: sub rax, r13
    rax = v6687;

    // 0x14217baea: sub rax, r14
    rax = v6705;

    // 0x14217baed: sub rax, r11
    rax = v6713;

    // 0x14217baf0: sub rax, rsi
    rax = v6721;

    // 0x14217bafd: add rcx, rax
    rcx = t56;

    // 0x14217bb00: add r9, qword ptr [rbp - 0xc8]
    r9 = v2792;

    // 0x14217bb07: add r9, rsi
    r9 = v6747;

    // 0x14217bb1b: add rax, rcx
    rax = v6765;

    // 0x14217bb22: mov r13, qword ptr [rbp - 0x38]
    r13 = v3018;

    // 0x14217bb26: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3180;

    // 0x14217bb2a: sub r13, rdx
    r13 = v6796;

    // 0x14217bb2d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5364;

    // 0x14217bb31: mov rax, rdi
    rax = v6808;

    // 0x14217bb38: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3139;

    // 0x14217bb3c: sub rcx, rdx
    rcx = v6816;

    // 0x14217bb3f: sub rcx, rax
    rcx = v6818;

    // 0x14217bb42: mov r10, qword ptr [rbp - 0x18]
    r10 = v5618;

    // 0x14217bb4a: add rcx, rax
    rcx = v6812;

    // 0x14217bb4d: add rdx, rcx
    rdx = v6840;

    // 0x14217bb50: sub r13, rcx
    r13 = v6800;

    // 0x14217bb53: mov rax, r13
    rax = v6856;

    // 0x14217bb56: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5680;

    // 0x14217bb5e: add rdx, rax
    rdx = v6868;

    // 0x14217bb61: add rcx, rax
    rcx = v6868;

    // 0x14217bb64: sub r13, rax
    r13 = v6856;

    // 0x14217bb6a: mov rax, rcx
    rax = v6896;

    // 0x14217bb6d: mov r11, qword ptr [rbp - 0x20]
    r11 = v5902;

    // 0x14217bb75: add rdx, rax
    rdx = v6908;

    // 0x14217bb78: sub r13, rax
    r13 = v6888;

    // 0x14217bb7b: sub rcx, rax
    rcx = v6896;

    // 0x14217bb7e: mov rax, r13
    rax = v6920;

    // 0x14217bb81: mov r8, qword ptr [rbp - 0x40]
    r8 = v6168;

    // 0x14217bb89: add rdx, rax
    rdx = v6940;

    // 0x14217bb8c: sub rcx, rax
    rcx = v6928;

    // 0x14217bb8f: sub r13, rax
    r13 = v6920;

    // 0x14217bb97: add rdx, rcx
    rdx = v6968;

    // 0x14217bb9a: mov rax, r13
    rax = v6960;

    // 0x14217bb9d: sub rax, rcx
    rax = v6980;

    // 0x14217bba4: add rax, rdx
    rax = v6972;

    // 0x14217bbb5: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4882;

    // 0x14217bbc9: mov rax, qword ptr [rbp - 0xf8]
    rax = v3047;

    // 0x14217bbd0: imul r9, rax
    r9 = t57;

    // 0x14217bbd4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2837;

    // 0x14217bbdc: sub rax, rcx
    rax = t58;

    // 0x14217bbdf: or r10, rdi
    r10 = v6808;

    // 0x14217bbec: lea rdx, [rax + rdi]
    rdx = t59;

    // 0x14217bbf4: add r15, rdx
    r15 = v7017;

    // 0x14217bbf7: sub r9, r15
    r9 = t60;

    // 0x14217bbfa: sub r9, rsi
    r9 = t61;

    // 0x14217bbfd: add r9, rdi
    r9 = t62;

    // 0x14217bc04: mov r13, rbx
    r13 = v6866;

    // 0x14217bc17: sub rbx, r9
    rbx = v7106;

    // 0x14217bc27: sub rax, rdx
    rax = v7036;

    // 0x14217bc2a: sub rax, r9
    rax = v7132;

    // 0x14217bc31: sub rax, rsi
    rax = v7140;

    // 0x14217bc34: add rax, rdi
    rax = t63;

    // 0x14217bc47: mov rbx, rax
    rbx = v7160;

    // 0x14217bc4e: sub rdi, r9
    rdi = v7177;

    // 0x14217bc51: sub rdi, rsi
    rdi = v7191;

    // 0x14217bc54: sub rdi, rbx
    rdi = v7199;

    // 0x14217bc64: add rdx, rcx
    rdx = v7034;

    // 0x14217bc67: add rdx, r9
    rdx = v7225;

    // 0x14217bc6a: add rdx, rsi
    rdx = v7233;

    // 0x14217bc6d: sub rax, rbx
    rax = v7160;

    // 0x14217bc70: add rdx, rbx
    rdx = v7241;

    // 0x14217bc73: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6581;

    // 0x14217bc7b: sub rax, r15
    rax = v7249;

    // 0x14217bc7e: add rdx, r15
    rdx = v7257;

    // 0x14217bc96: add rsi, rax
    rsi = v7289;

    // 0x14217bca6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3072;

    // 0x14217bcbd: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6139;

    // 0x14217bccb: or r12, rdi
    r12 = v7265;

    // 0x14217bcce: mov r11, r12
    r11 = v7358;

    // 0x14217bce5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14217bcec: mov r9, qword ptr [rbp - 0x28]
    r9 = v6777;

    // 0x14217bcf4: mov r9, qword ptr [rbp - 0x38]
    r9 = v6994;

    // 0x14217bd1a: or rdx, r11
    rdx = v7463;

    // 0x14217bd1d: imul rax, rdx
    rax = v7341;

    // 0x14217bd36: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3100;

    // 0x14217bd3d: sub rsi, rcx
    rsi = t64;

    // 0x14217bd4a: add rax, rsi
    rax = t65;

    // 0x14217bd4d: or r10, r13
    r10 = v7095;

    // 0x14217bd50: mov rdi, r10
    rdi = v7524;

    // 0x14217bd64: add rcx, rdi
    rcx = v7497;

    // 0x14217bd77: mov r15, qword ptr [rbp - 0x20]
    r15 = v5902;

    // 0x14217bd7f: add rdi, rsi
    rdi = v7574;

    // 0x14217bd82: sub rax, rdi
    rax = v7516;

    // 0x14217bd85: mov rdi, rax
    rdi = v7586;

    // 0x14217bd88: mov r8, qword ptr [rbp - 0x40]
    r8 = v6168;

    // 0x14217bda0: sub r9, rsi
    r9 = v7611;

    // 0x14217bda3: sub r9, rdi
    r9 = v7619;

    // 0x14217bdb3: add rsi, rcx
    rsi = v7546;

    // 0x14217bdb6: sub rax, rdi
    rax = v7586;

    // 0x14217bdb9: add rsi, rdi
    rsi = v7645;

    // 0x14217bdbc: mov r13, qword ptr [rbp - 0x10]
    r13 = v6581;

    // 0x14217bdc4: sub rax, r11
    rax = v7653;

    // 0x14217bdc7: add rsi, r11
    rsi = v7661;

    // 0x14217bdd7: mov r9, qword ptr [rbp - 0x48]
    r9 = v6669;

    // 0x14217bddf: add rcx, rax
    rcx = v7693;

    // 0x14217bdea: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3933;

    // 0x14217bdf5: mov r11, qword ptr [rbp - 0x98]
    r11 = v3621;

    // 0x14217bdfc: mov rax, r11
    rax = v7732;

    // 0x14217bdff: sub rax, r10
    rax = v7734;

    // 0x14217be06: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3642;

    // 0x14217be0d: sub rcx, r10
    rcx = v7748;

    // 0x14217be14: sub rcx, rax
    rcx = v7750;

    // 0x14217be17: sub rdi, rsi
    rdi = v7726;

    // 0x14217be1a: mov rax, rdi
    rax = v7768;

    // 0x14217be21: mov r15, r8
    r15 = v7596;

    // 0x14217be24: sub rcx, rax
    rcx = v7760;

    // 0x14217be27: sub rdi, rax
    rdi = v7768;

    // 0x14217be2a: add rsi, qword ptr [rbp - 0xb8]
    rsi = v3698;

    // 0x14217be31: add rsi, rax
    rsi = v7778;

    // 0x14217be38: mov rax, rdi
    rax = v7792;

    // 0x14217be3b: sub rax, rcx
    rax = v7820;

    // 0x14217be3e: add rsi, rcx
    rsi = v7816;

    // 0x14217be45: add rsi, rax
    rsi = v7838;

    // 0x14217be50: imul rdx, qword ptr [rbp - 0x118]
    rdx = v3370;

    // 0x14217be58: add rdx, qword ptr [rbp - 0x90]
    rdx = t66;

    // 0x14217be67: mov rax, qword ptr [rbp - 0xa0]
    rax = v3165;

    // 0x14217be6e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3609;

    // 0x14217be75: sub rax, rcx
    rax = t67;

    // 0x14217be82: add rax, rdx
    rax = t68;

    // 0x14217be85: mov rsi, rax
    rsi = v7898;

    // 0x14217bea2: mov r13, qword ptr [rbp - 0x50]
    r13 = v5364;

    // 0x14217bebc: sub rax, r13
    rax = v7917;

    // 0x14217becc: mov rax, qword ptr [rbp - 0x80]
    rax = v6239;

    // 0x14217bee1: mov rax, qword ptr [rbp - 0x18]
    rax = v5618;

    // 0x14217bef3: add rcx, r9
    rcx = v7987;

    // 0x14217befa: mov r14, rcx
    r14 = v7997;

    // 0x14217bf09: sub rsi, rax
    rsi = v7906;

    // 0x14217bf0c: mov rbx, rsi
    rbx = v8027;

    // 0x14217bf0f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5680;

    // 0x14217bf17: mov rax, r11
    rax = v7732;

    // 0x14217bf1a: sub rax, r13
    rax = v8043;

    // 0x14217bf1d: sub rax, r10
    rax = v8045;

    // 0x14217bf20: sub rax, rbx
    rax = v8053;

    // 0x14217bf23: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5902;

    // 0x14217bf3d: sub rsi, r11
    rsi = v8027;

    // 0x14217bf47: mov r11, rsi
    r11 = v8099;

    // 0x14217bf56: mov r12, r15
    r12 = v7782;

    // 0x14217bf59: sub r9, r14
    r9 = v7935;

    // 0x14217bf66: add rax, r9
    rax = v8149;

    // 0x14217bf71: sub r9, rax
    r9 = v8141;

    // 0x14217bf7e: add r14, r9
    r14 = v8182;

    // 0x14217bf85: sub r9, r14
    r9 = v8174;

    // 0x14217bf92: add r15, r9
    r15 = v8204;

    // 0x14217bf99: or r12, rcx
    r12 = v8069;

    // 0x14217bf9c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3152;

    // 0x14217bfc3: add rcx, rsi
    rcx = v8225;

    // 0x14217bfc6: mov rdx, rsi
    rdx = v8225;

    // 0x14217bfc9: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3583;

    // 0x14217bfd0: sub rsi, rdx
    rsi = t69;

    // 0x14217bfdd: add rdx, rsi
    rdx = t70;

    // 0x14217bfe0: add rdx, rax
    rdx = v8265;

    // 0x14217bfe7: add rcx, rdx
    rcx = v8243;

    // 0x14217bfea: sub rax, rdx
    rax = v8239;

    // 0x14217bff2: add rax, rcx
    rax = v8285;

    // 0x14217bff5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14217c004: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3642;

    // 0x14217c00b: sub rcx, r13
    rcx = v8326;

    // 0x14217c00e: sub rcx, r10
    rcx = v8328;

    // 0x14217c011: sub rcx, rbx
    rcx = v8336;

    // 0x14217c014: sub rcx, qword ptr [rbp - 0x98]
    rcx = v8344;

    // 0x14217c01b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3698;

    // 0x14217c022: add rdx, qword ptr [rbp - 0x50]
    rdx = v8014;

    // 0x14217c026: add rdx, qword ptr [rbp - 0x90]
    rdx = v8086;

    // 0x14217c02d: sub rcx, r11
    rcx = v8352;

    // 0x14217c030: mov rax, qword ptr [rbp - 0xa0]
    rax = v8099;

    // 0x14217c037: sub rax, r11
    rax = v8386;

    // 0x14217c03a: add rdx, r11
    rdx = v8120;

    // 0x14217c03d: mov r10, qword ptr [rbp - 0x10]
    r10 = v6581;

    // 0x14217c045: sub rax, rcx
    rax = v8388;

    // 0x14217c048: add rdx, rcx
    rdx = v8406;

    // 0x14217c04b: mov r8, qword ptr [rbp - 0x48]
    r8 = v6669;

    // 0x14217c053: add rdx, rax
    rdx = v8428;

    // 0x14217c05e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2792;

    // 0x14217c065: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5709;

    // 0x14217c06c: add rcx, qword ptr [rbp - 0x18]
    rcx = v8455;

    // 0x14217c07d: mov rsi, rcx
    rsi = v8463;

    // 0x14217c091: add rcx, rax
    rcx = v8485;

    // 0x14217c0a9: add rax, qword ptr [rbp - 0x88]
    rax = t71;

    // 0x14217c0b8: sub r9, r15
    r9 = v8196;

    // 0x14217c0c5: add rax, r9
    rax = v8553;

    // 0x14217c0cc: sub r9, rax
    r9 = v8545;

    // 0x14217c0d9: add rcx, r9
    rcx = v8575;

    // 0x14217c0e0: add rdi, qword ptr [rbp - 0x70]
    rdi = v2837;

    // 0x14217c0e4: add rdi, qword ptr [rbp - 0x38]
    rdi = v8589;

    // 0x14217c0e8: add rdi, qword ptr [rbp - 0x58]
    rdi = v8597;

    // 0x14217c0ec: add rdi, r14
    rdi = v8605;

    // 0x14217c0ef: add rdi, r15
    rdi = v8613;

    // 0x14217c0f2: add rdi, rax
    rdi = v8621;

    // 0x14217c0f5: add rdi, rcx
    rdi = v8629;

    // 0x14217c110: pop rbp
    rbp = v2057;

    // 0x1403f3549: mov rsp, r12
    rsp = v8313;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7413;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7312;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7476;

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
    r9 = v7707;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7842;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7865;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8305;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8432;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8719;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8695;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8689;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t10;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3401;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8890;

    // 0x1401c0827: imul r8, rdx
    r8 = t72;

    // 0x1401c082b: mov r13, r8
    r13 = v8900;

    // 0x1401c082e: shr r13, 0x20
    r13 = t73;

    // 0x1401c0832: mov rcx, r8
    rcx = v8900;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t74;

    // 0x1401c0839: shr r13, cl
    r13 = t75;

    // 0x1401c083c: xor r13, r8
    r13 = t76;

    // 0x1401c083f: imul r13, rdx
    r13 = t77;

    // 0x1401c0843: xor r13, rbx
    r13 = t78;

    // 0x1401c0850: imul rcx, r13
    rcx = t79;

    // 0x1401c085e: xor r14, rcx
    r14 = t80;

    // 0x1401c0861: imul r14, rax
    r14 = t81;

    // 0x1401c086f: imul rax, r13
    rax = t82;

    // 0x1401c087a: neg rax
    rax = t83;

    // 0x1401c088b: imul rax, r13
    rax = t84;

    // 0x1401c0896: neg rax
    rax = t85;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t86;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t87;

    // 0x1401c08b8: xor rbp, rax
    rbp = t88;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8982;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t89;

    // 0x1401c08d0: sub rax, r12
    rax = t90;

    // 0x1401c08d3: mov r8, rbp
    r8 = v9017;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t91;
    *(uint8_t*)0x7fff001fee4e = t92;
    *(uint8_t*)0x7fff001fee4d = t93;
    *(uint8_t*)0x7fff001fee4c = t94;
    *(uint8_t*)0x7fff001fee4b = t95;
    *(uint8_t*)0x7fff001fee4a = t96;
    *(uint8_t*)0x7fff001fee49 = t97;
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
    *(uint8_t*)0x7fff001fee77 = t98;
    *(uint8_t*)0x7fff001fee76 = t99;
    *(uint8_t*)0x7fff001fee75 = t100;
    *(uint8_t*)0x7fff001fee74 = t101;
    *(uint8_t*)0x7fff001fee73 = t102;
    *(uint8_t*)0x7fff001fee72 = t103;
    *(uint8_t*)0x7fff001fee71 = t104;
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
    *(uint8_t*)0x7fff001fee97 = t105;
    *(uint8_t*)0x7fff001fee96 = t106;
    *(uint8_t*)0x7fff001fee95 = t107;
    *(uint8_t*)0x7fff001fee94 = t108;
    *(uint8_t*)0x7fff001fee93 = t109;
    *(uint8_t*)0x7fff001fee92 = t110;
    *(uint8_t*)0x7fff001fee91 = t111;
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
    *(uint8_t*)0x7fff001feecf = t112;
    *(uint8_t*)0x7fff001feece = t113;
    *(uint8_t*)0x7fff001feecd = t114;
    *(uint8_t*)0x7fff001feecc = t115;
    *(uint8_t*)0x7fff001feecb = t116;
    *(uint8_t*)0x7fff001feeca = t117;
    *(uint8_t*)0x7fff001feec9 = t118;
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
    *(uint8_t*)0x7fff001fee27 = t119;
    *(uint8_t*)0x7fff001fee26 = t120;
    *(uint8_t*)0x7fff001fee25 = t121;
    *(uint8_t*)0x7fff001fee24 = t122;
    *(uint8_t*)0x7fff001fee23 = t123;
    *(uint8_t*)0x7fff001fee22 = t124;
    *(uint8_t*)0x7fff001fee21 = t125;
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
    *(uint8_t*)0x7fff001fef2f = t126;
    *(uint8_t*)0x7fff001fef2e = t127;
    *(uint8_t*)0x7fff001fef2d = t128;
    *(uint8_t*)0x7fff001fef2c = t129;
    *(uint8_t*)0x7fff001fef2b = t130;
    *(uint8_t*)0x7fff001fef2a = t131;
    *(uint8_t*)0x7fff001fef29 = t132;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t133;
    *(uint8_t*)0x7fff001fef3e = t134;
    *(uint8_t*)0x7fff001fef3d = t135;
    *(uint8_t*)0x7fff001fef3c = t136;
    *(uint8_t*)0x7fff001fef3b = t137;
    *(uint8_t*)0x7fff001fef3a = t138;
    *(uint8_t*)0x7fff001fef39 = t139;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t140;
    *(uint8_t*)0x7fff001fef46 = t141;
    *(uint8_t*)0x7fff001fef45 = t142;
    *(uint8_t*)0x7fff001fef44 = t143;
    *(uint8_t*)0x7fff001fef43 = t144;
    *(uint8_t*)0x7fff001fef42 = t145;
    *(uint8_t*)0x7fff001fef41 = t146;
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
    *(uint8_t*)0x7fff001fef67 = t147;
    *(uint8_t*)0x7fff001fef66 = t148;
    *(uint8_t*)0x7fff001fef65 = t149;
    *(uint8_t*)0x7fff001fef64 = t150;
    *(uint8_t*)0x7fff001fef63 = t151;
    *(uint8_t*)0x7fff001fef62 = t152;
    *(uint8_t*)0x7fff001fef61 = t153;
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
    *(uint8_t*)0x7fff001fef97 = t154;
    *(uint8_t*)0x7fff001fef96 = t155;
    *(uint8_t*)0x7fff001fef95 = t156;
    *(uint8_t*)0x7fff001fef94 = t157;
    *(uint8_t*)0x7fff001fef93 = t158;
    *(uint8_t*)0x7fff001fef92 = t159;
    *(uint8_t*)0x7fff001fef91 = t160;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t161;
    *(uint8_t*)0x7fff001fef9e = t162;
    *(uint8_t*)0x7fff001fef9d = t163;
    *(uint8_t*)0x7fff001fef9c = t164;
    *(uint8_t*)0x7fff001fef9b = t165;
    *(uint8_t*)0x7fff001fef9a = t166;
    *(uint8_t*)0x7fff001fef99 = t167;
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
    *(uint8_t*)0x7fff001fefb7 = t168;
    *(uint8_t*)0x7fff001fefb6 = t169;
    *(uint8_t*)0x7fff001fefb5 = t170;
    *(uint8_t*)0x7fff001fefb4 = t171;
    *(uint8_t*)0x7fff001fefb3 = t172;
    *(uint8_t*)0x7fff001fefb2 = t173;
    *(uint8_t*)0x7fff001fefb1 = t174;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f27be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416c6c36: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416c6c47: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14217adb2: push rbp
    *(uint8_t*)0x7fff001fee37 = t147;
    *(uint8_t*)0x7fff001fee36 = t148;
    *(uint8_t*)0x7fff001fee35 = t149;
    *(uint8_t*)0x7fff001fee34 = t150;
    *(uint8_t*)0x7fff001fee33 = t151;
    *(uint8_t*)0x7fff001fee32 = t152;
    *(uint8_t*)0x7fff001fee31 = t153;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14217adc1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xfc;
    *(uint8_t*)0x7fff001fed6e = 0x82;
    *(uint8_t*)0x7fff001fed6d = 0xa9;
    *(uint8_t*)0x7fff001fed6c = 0xac;
    *(uint8_t*)0x7fff001fed6b = 0x4b;
    *(uint8_t*)0x7fff001fed6a = 0x4c;
    *(uint8_t*)0x7fff001fed69 = 0x1b;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x14217ade9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdf52fc50ccc8c2d4;

    // 0x14217ae07: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2837;

    // 0x14217ae2c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc2f157a4dc9e71af;

    // 0x14217ae32: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14217ae41: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc2f157a4dc9e71b0;

    // 0x14217ae7b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x9bc97d33ed86f004;

    // 0x14217aeaa: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t175;
    *(uint8_t*)0x7fff001fedfe = t176;
    *(uint8_t*)0x7fff001fedfd = t177;
    *(uint8_t*)0x7fff001fedfc = t178;
    *(uint8_t*)0x7fff001fedfb = t179;
    *(uint8_t*)0x7fff001fedfa = t180;
    *(uint8_t*)0x7fff001fedf9 = t181;
    *(uint64_t*)0x7fff001fedf8 = v3018;

    // 0x14217aeb9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t182;
    *(uint8_t*)0x7fff001fed3e = t183;
    *(uint8_t*)0x7fff001fed3d = t184;
    *(uint8_t*)0x7fff001fed3c = t185;
    *(uint8_t*)0x7fff001fed3b = t186;
    *(uint8_t*)0x7fff001fed3a = t187;
    *(uint8_t*)0x7fff001fed39 = t188;
    *(uint64_t*)0x7fff001fed38 = v3047;

    // 0x14217aecc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3072;

    // 0x14217aedb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t189;
    *(uint8_t*)0x7fff001fedee = t190;
    *(uint8_t*)0x7fff001feded = t191;
    *(uint8_t*)0x7fff001fedec = t192;
    *(uint8_t*)0x7fff001fedeb = t193;
    *(uint8_t*)0x7fff001fedea = t194;
    *(uint8_t*)0x7fff001fede9 = t195;
    *(uint64_t*)0x7fff001fede8 = v3085;

    // 0x14217aeef: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t196;
    *(uint8_t*)0x7fff001fed26 = t197;
    *(uint8_t*)0x7fff001fed25 = t198;
    *(uint8_t*)0x7fff001fed24 = t199;
    *(uint8_t*)0x7fff001fed23 = t200;
    *(uint8_t*)0x7fff001fed22 = t201;
    *(uint8_t*)0x7fff001fed21 = t202;
    *(uint64_t*)0x7fff001fed20 = v3100;

    // 0x14217aef6: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14217af05: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3124;

    // 0x14217af19: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t203;
    *(uint8_t*)0x7fff001fedce = t204;
    *(uint8_t*)0x7fff001fedcd = t205;
    *(uint8_t*)0x7fff001fedcc = t206;
    *(uint8_t*)0x7fff001fedcb = t207;
    *(uint8_t*)0x7fff001fedca = t208;
    *(uint8_t*)0x7fff001fedc9 = t209;
    *(uint64_t*)0x7fff001fedc8 = v3139;

    // 0x14217af25: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t210;
    *(uint8_t*)0x7fff001fed86 = t211;
    *(uint8_t*)0x7fff001fed85 = t212;
    *(uint8_t*)0x7fff001fed84 = t213;
    *(uint8_t*)0x7fff001fed83 = t214;
    *(uint8_t*)0x7fff001fed82 = t215;
    *(uint8_t*)0x7fff001fed81 = t216;
    *(uint64_t*)0x7fff001fed80 = v3152;

    // 0x14217af34: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t217;
    *(uint8_t*)0x7fff001fed96 = t218;
    *(uint8_t*)0x7fff001fed95 = t219;
    *(uint8_t*)0x7fff001fed94 = t220;
    *(uint8_t*)0x7fff001fed93 = t221;
    *(uint8_t*)0x7fff001fed92 = t222;
    *(uint8_t*)0x7fff001fed91 = t223;
    *(uint64_t*)0x7fff001fed90 = v3165;

    // 0x14217af49: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3180;

    // 0x14217af60: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3202;

    // 0x14217afdd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t224;
    *(uint8_t*)0x7fff001feda6 = t225;
    *(uint8_t*)0x7fff001feda5 = t226;
    *(uint8_t*)0x7fff001feda4 = t227;
    *(uint8_t*)0x7fff001feda3 = t228;
    *(uint8_t*)0x7fff001feda2 = t229;
    *(uint8_t*)0x7fff001feda1 = t230;
    *(uint64_t*)0x7fff001feda0 = v3353;

    // 0x14217aff2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t231;
    *(uint8_t*)0x7fff001fed1e = t232;
    *(uint8_t*)0x7fff001fed1d = t233;
    *(uint8_t*)0x7fff001fed1c = t234;
    *(uint8_t*)0x7fff001fed1b = t235;
    *(uint8_t*)0x7fff001fed1a = t236;
    *(uint8_t*)0x7fff001fed19 = t237;
    *(uint64_t*)0x7fff001fed18 = v3370;

    // 0x14217aff9: mov edx, ebx
    *(bytes<0>*)<sym> = t238;

    // 0x14217b012: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff03f = t239;
    *(uint8_t*)0x7fff001ff03e = t240;
    *(uint8_t*)0x7fff001ff03d = t241;
    *(uint8_t*)0x7fff001ff03c = t242;
    *(uint8_t*)0x7fff001ff03b = t243;
    *(uint8_t*)0x7fff001ff03a = t244;
    *(uint8_t*)0x7fff001ff039 = t245;
    *(uint64_t*)0x7fff001ff038 = v3401;

    // 0x14217b08e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2981;

    // 0x14217b0af: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xed;
    *(uint8_t*)0x7fff001fed16 = 0x16;
    *(uint8_t*)0x7fff001fed15 = 0x15;
    *(uint8_t*)0x7fff001fed14 = 0xbc;
    *(uint8_t*)0x7fff001fed13 = 0x7e;
    *(uint8_t*)0x7fff001fed12 = 0x37;
    *(uint8_t*)0x7fff001fed11 = 0xd8;
    *(uint64_t*)0x7fff001fed10 = v3583;

    // 0x14217b0ef: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3621;

    // 0x14217b100: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x68;
    *(uint8_t*)0x7fff001fed76 = 0x48;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0x1f;
    *(uint8_t*)0x7fff001fed73 = 0x35;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0xd2;
    *(uint64_t*)0x7fff001fed70 = v3642;

    // 0x14217b11e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x77;
    *(uint8_t*)0x7fff001fed36 = 0x87;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x1f;
    *(uint8_t*)0x7fff001fed33 = 0x56;
    *(uint8_t*)0x7fff001fed32 = 0xd0;
    *(uint8_t*)0x7fff001fed31 = 0xac;
    *(uint64_t*)0x7fff001fed30 = v3609;

    // 0x14217b12b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3698;

    // 0x14217b146: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3329;

    // 0x14217b1da: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3933;

    // 0x14217b1e8: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v3241;

    // 0x14217b20f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4023;

    // 0x14217b25f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3979;

    // 0x14217b297: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4186;

    // 0x14217b2aa: sub eax, r10d
    *(bytes<0>*)<sym> = t246;

    // 0x14217b2ad: add eax, 0x1cbdb2ec
    *(bytes<0>*)<sym> = t247;

    // 0x14217b2ba: sub ecx, r10d
    *(bytes<0>*)<sym> = t248;

    // 0x14217b2bf: add eax, r10d
    *(bytes<0>*)<sym> = t249;

    // 0x14217b2c7: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t250;
    *(uint8_t*)0x7fff001fedb2 = t251;
    *(uint8_t*)0x7fff001fedb1 = t252;
    *(uint32_t*)0x7fff001fedb0 = v4257;

    // 0x14217b3dd: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3740;

    // 0x14217b3f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217b402: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4619;

    // 0x14217b486: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4775;

    // 0x14217b51d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x1c;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v4940;

    // 0x14217b64b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x67f1ed626f7e935c;

    // 0x14217b687: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v5351;

    // 0x14217b68e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5364;

    // 0x14217b768: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5618;

    // 0x14217b798: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5680;

    // 0x14217b7a6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x1b;
    *(uint8_t*)0x7fff001fedd6 = 0xec;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0x3c;
    *(uint8_t*)0x7fff001fedd3 = 0x81;
    *(uint8_t*)0x7fff001fedd2 = 0x53;
    *(uint8_t*)0x7fff001fedd1 = 0x5f;
    *(uint64_t*)0x7fff001fedd0 = v5709;

    // 0x14217b83d: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x75;
    *(uint8_t*)0x7fff001fed66 = 0x2d;
    *(uint8_t*)0x7fff001fed65 = 0x17;
    *(uint8_t*)0x7fff001fed64 = 0x7d;
    *(uint8_t*)0x7fff001fed63 = 0x36;
    *(uint8_t*)0x7fff001fed62 = 0x72;
    *(uint8_t*)0x7fff001fed61 = 0x51;
    *(uint64_t*)0x7fff001fed60 = v4882;

    // 0x14217b846: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5902;

    // 0x14217b86d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xcd;
    *(uint8_t*)0x7fff001fed56 = 0xa1;
    *(uint8_t*)0x7fff001fed55 = 0x3;
    *(uint8_t*)0x7fff001fed54 = 0x31;
    *(uint8_t*)0x7fff001fed53 = 0x77;
    *(uint8_t*)0x7fff001fed52 = 0x88;
    *(uint8_t*)0x7fff001fed51 = 0x81;
    *(uint64_t*)0x7fff001fed50 = v5950;

    // 0x14217b8b8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xa9;
    *(uint8_t*)0x7fff001fedbe = 0x64;
    *(uint8_t*)0x7fff001fedbd = 0x13;
    *(uint8_t*)0x7fff001fedbc = 0xaa;
    *(uint8_t*)0x7fff001fedbb = 0xdd;
    *(uint8_t*)0x7fff001fedba = 0xc9;
    *(uint8_t*)0x7fff001fedb9 = 0xf;
    *(uint64_t*)0x7fff001fedb8 = v6044;

    // 0x14217b8f9: mov dword ptr [rcx + r11], edx
    *(uint8_t*)0x7fff001ff023 = t250;
    *(uint8_t*)0x7fff001ff022 = t251;
    *(uint8_t*)0x7fff001ff021 = t252;
    *(uint8_t*)0x7fff001ff020 = t253;
    *(uint32_t*)0x7fff001ff020 = v4257;

    // 0x14217b914: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x6f;
    *(uint8_t*)0x7fff001fed5e = 0x46;
    *(uint8_t*)0x7fff001fed5d = 0x1c;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0xe5;
    *(uint8_t*)0x7fff001fed5a = 0xc0;
    *(uint8_t*)0x7fff001fed59 = 0x6c;
    *(uint64_t*)0x7fff001fed58 = v6139;

    // 0x14217b92a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6168;

    // 0x14217b95d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x72;
    *(uint8_t*)0x7fff001fedb6 = 0x22;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x5;
    *(uint8_t*)0x7fff001fedb3 = 0x92;
    *(uint8_t*)0x7fff001fedb2 = 0x11;
    *(uint8_t*)0x7fff001fedb1 = 0xf2;
    *(uint64_t*)0x7fff001fedb0 = v6239;

    // 0x14217ba83: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6581;

    // 0x14217bacf: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6656;

    // 0x14217bae0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t254;
    *(uint8_t*)0x7fff001fedae = t255;
    *(uint8_t*)0x7fff001fedad = t256;
    *(uint8_t*)0x7fff001fedac = t257;
    *(uint8_t*)0x7fff001fedab = t258;
    *(uint8_t*)0x7fff001fedaa = t259;
    *(uint8_t*)0x7fff001feda9 = t260;
    *(uint64_t*)0x7fff001feda8 = v6687;

    // 0x14217bb1e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xa1;
    *(uint8_t*)0x7fff001fee0e = 0x41;
    *(uint8_t*)0x7fff001fee0d = 0xf3;
    *(uint8_t*)0x7fff001fee0c = 0xe7;
    *(uint8_t*)0x7fff001fee0b = 0x6a;
    *(uint8_t*)0x7fff001fee0a = 0x4e;
    *(uint8_t*)0x7fff001fee09 = 0x93;
    *(uint64_t*)0x7fff001fee08 = v6777;

    // 0x14217bba7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6994;

    // 0x14217bc8e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6669;

    // 0x14217bcd1: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7358;

    // 0x14217bcf0: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0xa1;
    *(uint8_t*)0x7fff001fee46 = 0x41;
    *(uint8_t*)0x7fff001fee45 = 0xf3;
    *(uint8_t*)0x7fff001fee44 = 0xe7;
    *(uint8_t*)0x7fff001fee43 = 0x6a;
    *(uint8_t*)0x7fff001fee42 = 0x4e;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v7400;

    // 0x14217bcf8: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7413;

    // 0x14217bcfd: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0x74;
    *(uint64_t*)0x7fff001fee70 = v7312;

    // 0x14217bd24: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7476;

    // 0x14217bde2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0xa5;
    *(uint8_t*)0x7fff001fef2e = 0xc7;
    *(uint8_t*)0x7fff001fef2d = 0xcf;
    *(uint8_t*)0x7fff001fef2c = 0xcf;
    *(uint8_t*)0x7fff001fef2b = 0x46;
    *(uint8_t*)0x7fff001fef2a = 0x8;
    *(uint8_t*)0x7fff001fef29 = 0x7c;
    *(uint64_t*)0x7fff001fef28 = v7707;

    // 0x14217be48: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7842;

    // 0x14217be5f: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
    *(uint64_t*)0x7fff001fef40 = v7865;

    // 0x14217befd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7997;

    // 0x14217bf05: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8014;

    // 0x14217bf2b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8071;

    // 0x14217bf36: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8086;

    // 0x14217bf40: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t268;
    *(uint8_t*)0x7fff001fed96 = t269;
    *(uint8_t*)0x7fff001fed95 = t270;
    *(uint8_t*)0x7fff001fed94 = t271;
    *(uint8_t*)0x7fff001fed93 = t272;
    *(uint8_t*)0x7fff001fed92 = t273;
    *(uint8_t*)0x7fff001fed91 = t274;
    *(uint64_t*)0x7fff001fed90 = v8099;

    // 0x14217bf52: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8124;

    // 0x14217bf6d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8159;

    // 0x14217bffc: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
    *(uint64_t*)0x7fff001fef98 = v8305;

    // 0x14217c056: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8432;

    // 0x14217c094: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8497;

    // 0x14217c0b0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t282;
    *(uint8_t*)0x7fff001fefe6 = t283;
    *(uint8_t*)0x7fff001fefe5 = t284;
    *(uint8_t*)0x7fff001fefe4 = t285;
    *(uint8_t*)0x7fff001fefe3 = t286;
    *(uint8_t*)0x7fff001fefe2 = t287;
    *(uint8_t*)0x7fff001fefe1 = t288;
    *(uint64_t*)0x7fff001fefe0 = v8526;

    // 0x1403f354c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1403f3551;

    // 0x1403f3559: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1403f355d;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t289;
    *(uint8_t*)0x7fff001feff6 = t290;
    *(uint8_t*)0x7fff001feff5 = t291;
    *(uint8_t*)0x7fff001feff4 = t292;
    *(uint8_t*)0x7fff001feff3 = t293;
    *(uint8_t*)0x7fff001feff2 = t294;
    *(uint8_t*)0x7fff001feff1 = t295;
    *(uint64_t*)0x7fff001feff0 = v8725;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t296;
    *(uint8_t*)0x7fff001fefee = t297;
    *(uint8_t*)0x7fff001fefed = t298;
    *(uint8_t*)0x7fff001fefec = t299;
    *(uint8_t*)0x7fff001fefeb = t300;
    *(uint8_t*)0x7fff001fefea = t301;
    *(uint8_t*)0x7fff001fefe9 = t302;
    *(uint64_t*)0x7fff001fefe8 = v8701;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t303;
    *(uint8_t*)0x7fff001fefe6 = t304;
    *(uint8_t*)0x7fff001fefe5 = t305;
    *(uint8_t*)0x7fff001fefe4 = t306;
    *(uint8_t*)0x7fff001fefe3 = t307;
    *(uint8_t*)0x7fff001fefe2 = t308;
    *(uint8_t*)0x7fff001fefe1 = t309;
    *(uint64_t*)0x7fff001fefe0 = v8723;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8699;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t310;
    *(uint8_t*)0x7fff001fefd6 = t311;
    *(uint8_t*)0x7fff001fefd5 = t312;
    *(uint8_t*)0x7fff001fefd4 = t313;
    *(uint8_t*)0x7fff001fefd3 = t314;
    *(uint8_t*)0x7fff001fefd2 = t315;
    *(uint8_t*)0x7fff001fefd1 = t316;
    *(uint64_t*)0x7fff001fefd0 = v8709;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t317;
    *(uint8_t*)0x7fff001fefce = t318;
    *(uint8_t*)0x7fff001fefcd = t319;
    *(uint8_t*)0x7fff001fefcc = t320;
    *(uint8_t*)0x7fff001fefcb = t321;
    *(uint8_t*)0x7fff001fefca = t322;
    *(uint8_t*)0x7fff001fefc9 = t323;
    *(uint64_t*)0x7fff001fefc8 = v8741;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t324;
    *(uint8_t*)0x7fff001fefc6 = t325;
    *(uint8_t*)0x7fff001fefc5 = t326;
    *(uint8_t*)0x7fff001fefc4 = t327;
    *(uint8_t*)0x7fff001fefc3 = t328;
    *(uint8_t*)0x7fff001fefc2 = t329;
    *(uint8_t*)0x7fff001fefc1 = t330;
    *(uint64_t*)0x7fff001fefc0 = v8731;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t331;
    *(uint8_t*)0x7fff001fefbe = t332;
    *(uint8_t*)0x7fff001fefbd = t333;
    *(uint8_t*)0x7fff001fefbc = t334;
    *(uint8_t*)0x7fff001fefbb = t335;
    *(uint8_t*)0x7fff001fefba = t336;
    *(uint8_t*)0x7fff001fefb9 = t337;
    *(uint64_t*)0x7fff001fefb8 = v8739;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v8745;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t338;
    *(uint8_t*)0xc7ac146427047829 = t338;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t339;
    *(uint8_t*)0xc7ac146427047829 = t339;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t340;
    *(uint8_t*)0xc7ac146427047829 = t340;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t341;
    *(uint8_t*)0xc7ac146427047829 = t341;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t342;
    *(uint8_t*)0xc7ac146427047829 = t342;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t343;
    *(uint8_t*)0xc7ac146427047829 = t343;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t344;
    *(uint8_t*)0xc7ac146427047829 = t344;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t345;
    *(uint8_t*)0xc7ac146427047829 = t345;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t346;
    *(uint8_t*)0xc7ac146427047829 = t346;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t347;
    *(uint8_t*)0xc7ac146427047829 = t347;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t348;
    *(uint8_t*)0xc7ac146427047829 = t348;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t349;
    *(uint8_t*)0xc7ac146427047829 = t349;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t350;
    *(uint8_t*)0xc7ac146427047829 = t350;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t351;
    *(uint8_t*)0xc7ac146427047829 = t351;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t352;
    *(uint8_t*)0xc7ac146427047829 = t352;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t353;
    *(uint8_t*)0xc7ac146427047829 = t353;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t354;
    *(uint8_t*)0xc7ac146427047829 = t354;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t355;
    *(uint8_t*)0xc7ac146427047829 = t355;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t356;
    *(uint8_t*)0xc7ac146427047829 = t356;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t357;
    *(uint8_t*)0xc7ac146427047829 = t357;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t358;
    *(uint8_t*)0xc7ac146427047829 = t358;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t359;
    *(uint8_t*)0xc7ac146427047829 = t359;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t360;
    *(uint8_t*)0xc7ac146427047829 = t360;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t361;
    *(uint8_t*)0xc7ac146427047829 = t361;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t362;
    *(uint8_t*)0xc7ac146427047829 = t362;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t363;
    *(uint8_t*)0xc7ac146427047829 = t363;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t364;
    *(uint8_t*)0xc7ac146427047829 = t364;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t365;
    *(uint8_t*)0xc7ac146427047829 = t365;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t366;
    *(uint8_t*)0xc7ac146427047829 = t366;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t367;
    *(uint8_t*)0xc7ac146427047829 = t367;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t368;
    *(uint8_t*)0xc7ac146427047829 = t368;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t369;
    *(uint8_t*)0xc7ac146427047829 = t369;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t370;
    *(uint8_t*)0xc7ac146427047829 = t370;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t371;
    *(uint8_t*)0xc7ac146427047829 = t371;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t372;
    *(uint8_t*)0xc7ac146427047829 = t372;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t373;
    *(uint8_t*)0xc7ac146427047829 = t373;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t374;
    *(uint8_t*)0xc7ac146427047829 = t374;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t375;
    *(uint8_t*)0xc7ac146427047829 = t375;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t376;
    *(uint8_t*)0xc7ac146427047829 = t376;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t377;
    *(uint8_t*)0xc7ac146427047829 = t377;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t378;
    *(uint8_t*)0xc7ac146427047829 = t378;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t379;
    *(uint8_t*)0xc7ac146427047829 = t379;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t380;
    *(uint8_t*)0xc7ac146427047829 = t380;
```
