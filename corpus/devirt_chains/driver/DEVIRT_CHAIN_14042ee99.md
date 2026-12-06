# Devirtualized pseudocode — chain driver_14042ee99

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042ee99` |
| seed | `0xa55c628a09d3a21b` |
| insns_emulated | `4000` |
| expected_insns | `5961` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1409e215a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3663 |
| raw mem_writes | 2138 |
| stmts after lifting | 5801 |
| constant-only writes before fold | 4383 |
| constant-only writes after fold  | 4383 |
| byte-stores coalesced | 220 |
| stmts killed by DCE | 2952 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xca0588c770b1a67d
   rcx = 0xf3274f6fdd08c529
   rdx = 0x4dd5c6b9625d4cb3
   r12 = 0xffffffffffffffff
   r13 = 0x1
   rsp = 0x7fff001fea60
   rip = 0x1409e215d
```

## CSE common sub-expressions

```
    t1 = (v3535 + v3516)
    t2 = (v3556 + v3516)
    t3 = (v3577 + v3516)
    t4 = (v3611 + v2051)
    t5 = (v12237 & v12233)
    t6 = (0x10 + v12235)
    t7 = (v12246 & v12233)
    t8 = (v12235 >> 0x29)
    t9 = zext<?>(v12308)
   t10 = (v12309 << 0x29)
   t11 = (v12317 | v12248)
   t12 = (v12373 - v12324)
   t13 = (v12389 + v12381)
   t14 = (v12657 - v12324)
   t15 = (v12659 - v12642)
   t16 = (v13165 ^ v13161)
   t17 = (v13167 * v13161)
   t18 = (v13178 >> 0x3c)
   t19 = (v13187 >> 0x20)
   t20 = (v13189 >> (zext<64>(extract<7:0>(v13180)) & 0x3f))
   t21 = (v13196 ^ v13174)
   t22 = (v13222 * v13161)
   t23 = (v13237 ^ v13235)
   t24 = (v13239 * v13235)
   t25 = (v13250 >> 0x3c)
   t26 = (v13259 >> 0x20)
   t27 = (v13261 >> (zext<64>(extract<7:0>(v13252)) & 0x3f))
   t28 = (v13268 ^ v13246)
   t29 = (v13284 ^ v13282)
   t30 = (v13286 * v13282)
   t31 = (v13297 >> 0x3c)
   t32 = (v13306 >> 0x20)
   t33 = (v13308 >> (zext<64>(extract<7:0>(v13299)) & 0x3f))
   t34 = (v13275 * v13235)
   t35 = (v13315 ^ v13293)
   t36 = (v13326 * v13282)
   t37 = (v13333 ^ v13322)
   t38 = (v13346 ^ v13344)
   t39 = (v13348 * v13344)
   t40 = (v13359 >> 0x3c)
   t41 = (v13368 >> 0x20)
   t42 = (v13370 >> (zext<64>(extract<7:0>(v13361)) & 0x3f))
   t43 = (v13384 ^ v13337)
   t44 = (v13377 ^ v13355)
   t45 = (v13393 * v13344)
   t46 = (v13400 ^ v13322)
   t47 = (v13411 ^ v13404)
   t48 = (v13233 ^ v13322)
   t49 = (v13438 + v13420)
   t50 = (v13413 | v13386)
   t51 = concat(0x0, ((v13460 == 1) ? 0x1 : 0x0))
   t52 = (v13466 ^ v13464)
   t53 = (v13468 * v13464)
   t54 = (v13479 >> 0x3c)
   t55 = (v13488 >> 0x20)
   t56 = (v13490 >> (zext<64>(extract<7:0>(v13481)) & 0x3f))
   t57 = (v13497 ^ v13475)
   t58 = (v13504 * v13464)
   t59 = (v13511 ^ v13322)
   t60 = concat(0x0, ((v13537 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v13587)
   t62 = (v13440 * v13588)
   t63 = (v13639 - v13635)
   t64 = (v13649 + v13641)
   t65 = (v13928 + v13635)
   t66 = (v13750 - v13932)
   t67 = (v13948 + v13940)
   t68 = (v13950 + v13958)
   t69 = (v14096 + v13932)
   t70 = (v14424 - v14416)
   t71 = (v14434 + v14426)
   t72 = (v14498 - v14468)
   t73 = (v14512 - v14468)
   t74 = (v14889 - v14468)
   t75 = (v14920 + v14912)
   t76 = (v14468 + v3796)
   t77 = (v14954 + v14946)
   t78 = (v14994 | v12879)
   t79 = (v15003 * v15018)
   t80 = (v15033 - v15020)
   t81 = (v15064 - v15020)
   t82 = (v15020 + v15060)
   t83 = (v15072 - v15060)
   t84 = (v15018 - v15080)
   t85 = (v15080 + v15128)
   t86 = (v15005 * v15229)
   t87 = (v15221 - v15231)
   t88 = (v15245 + v15243)
   t89 = (v15229 - v15231)
   t90 = (v15231 + v15128)
   t91 = (v15255 - v15271)
   t92 = (v15263 + v15271)
   t93 = concat(extract<63:8>(v15116), 0x0)
   t94 = (v21067 + v21069)
   t95 = (v21385 - v21387)
   t96 = (v21397 * v21389)
   t97 = (v21387 + v21399)
   t98 = (v21411 - v21403)
   t99 = (v21377 + v21413)
  t100 = (v21399 + v21429)
  t101 = (v21389 - v21433)
  t102 = -(v21403)
  t103 = (v21403 + v21429)
  t104 = (v21451 - v21429)
  t105 = extract<63:56>(v2048)
  t106 = extract<55:48>(v2048)
  t107 = extract<47:40>(v2048)
  t108 = extract<39:32>(v2048)
  t109 = extract<31:24>(v2048)
  t110 = extract<23:16>(v2048)
  t111 = extract<15:8>(v2048)
  t112 = extract<63:56>(v2050)
  t113 = extract<55:48>(v2050)
  t114 = extract<47:40>(v2050)
  t115 = extract<39:32>(v2050)
  t116 = extract<31:24>(v2050)
  t117 = extract<23:16>(v2050)
  t118 = extract<15:8>(v2050)
  t119 = extract<63:56>(v2054)
  t120 = extract<55:48>(v2054)
  t121 = extract<47:40>(v2054)
  t122 = extract<39:32>(v2054)
  t123 = extract<31:24>(v2054)
  t124 = extract<23:16>(v2054)
  t125 = extract<15:8>(v2054)
  t126 = extract<63:56>(v2058)
  t127 = extract<55:48>(v2058)
  t128 = extract<47:40>(v2058)
  t129 = extract<39:32>(v2058)
  t130 = extract<31:24>(v2058)
  t131 = extract<23:16>(v2058)
  t132 = extract<15:8>(v2058)
  t133 = extract<63:56>(v2056)
  t134 = extract<55:48>(v2056)
  t135 = extract<47:40>(v2056)
  t136 = extract<39:32>(v2056)
  t137 = extract<31:24>(v2056)
  t138 = extract<23:16>(v2056)
  t139 = extract<15:8>(v2056)
  t140 = extract<63:56>(v2051)
  t141 = extract<55:48>(v2051)
  t142 = extract<47:40>(v2051)
  t143 = extract<39:32>(v2051)
  t144 = extract<31:24>(v2051)
  t145 = extract<23:16>(v2051)
  t146 = extract<15:8>(v2051)
  t147 = extract<63:56>(v2053)
  t148 = extract<55:48>(v2053)
  t149 = extract<47:40>(v2053)
  t150 = extract<39:32>(v2053)
  t151 = extract<31:24>(v2053)
  t152 = extract<23:16>(v2053)
  t153 = extract<15:8>(v2053)
  t154 = extract<63:56>(v2055)
  t155 = extract<55:48>(v2055)
  t156 = extract<47:40>(v2055)
  t157 = extract<39:32>(v2055)
  t158 = extract<31:24>(v2055)
  t159 = extract<23:16>(v2055)
  t160 = extract<15:8>(v2055)
  t161 = extract<63:56>(v2057)
  t162 = extract<55:48>(v2057)
  t163 = extract<47:40>(v2057)
  t164 = extract<39:32>(v2057)
  t165 = extract<31:24>(v2057)
  t166 = extract<23:16>(v2057)
  t167 = extract<15:8>(v2057)
  t168 = extract<63:56>(v2403)
  t169 = extract<55:48>(v2403)
  t170 = extract<47:40>(v2403)
  t171 = extract<39:32>(v2403)
  t172 = extract<31:24>(v2403)
  t173 = extract<23:16>(v2403)
  t174 = extract<15:8>(v2403)
  t175 = extract<63:56>(v2059)
  t176 = extract<55:48>(v2059)
  t177 = extract<47:40>(v2059)
  t178 = extract<39:32>(v2059)
  t179 = extract<31:24>(v2059)
  t180 = extract<23:16>(v2059)
  t181 = extract<15:8>(v2059)
  t182 = extract<63:56>(v2049)
  t183 = extract<55:48>(v2049)
  t184 = extract<47:40>(v2049)
  t185 = extract<39:32>(v2049)
  t186 = extract<31:24>(v2049)
  t187 = extract<23:16>(v2049)
  t188 = extract<15:8>(v2049)
  t189 = extract<63:56>(v3537)
  t190 = extract<55:48>(v3537)
  t191 = extract<47:40>(v3537)
  t192 = extract<39:32>(v3537)
  t193 = extract<31:24>(v3537)
  t194 = extract<23:16>(v3537)
  t195 = extract<15:8>(v3537)
  t196 = extract<63:56>(v3558)
  t197 = extract<55:48>(v3558)
  t198 = extract<47:40>(v3558)
  t199 = extract<39:32>(v3558)
  t200 = extract<31:24>(v3558)
  t201 = extract<23:16>(v3558)
  t202 = extract<15:8>(v3558)
  t203 = extract<63:56>(v3579)
  t204 = extract<55:48>(v3579)
  t205 = extract<47:40>(v3579)
  t206 = extract<39:32>(v3579)
  t207 = extract<31:24>(v3579)
  t208 = extract<23:16>(v3579)
  t209 = extract<15:8>(v3579)
  t210 = extract<63:56>(v3619)
  t211 = extract<55:48>(v3619)
  t212 = extract<47:40>(v3619)
  t213 = extract<39:32>(v3619)
  t214 = extract<31:24>(v3619)
  t215 = extract<23:16>(v3619)
  t216 = extract<15:8>(v3619)
  t217 = extract<63:56>(v3822)
  t218 = extract<55:48>(v3822)
  t219 = extract<47:40>(v3822)
  t220 = extract<39:32>(v3822)
  t221 = extract<31:24>(v3822)
  t222 = extract<23:16>(v3822)
  t223 = extract<15:8>(v3822)
  t224 = extract<63:56>(v3850)
  t225 = extract<55:48>(v3850)
  t226 = extract<47:40>(v3850)
  t227 = extract<39:32>(v3850)
  t228 = extract<31:24>(v3850)
  t229 = extract<23:16>(v3850)
  t230 = extract<15:8>(v3850)
  t231 = extract<63:56>(v3889)
  t232 = extract<55:48>(v3889)
  t233 = extract<47:40>(v3889)
  t234 = extract<39:32>(v3889)
  t235 = extract<31:24>(v3889)
  t236 = extract<23:16>(v3889)
  t237 = extract<15:8>(v3889)
  t238 = extract<63:56>(v3928)
  t239 = extract<55:48>(v3928)
  t240 = extract<47:40>(v3928)
  t241 = extract<39:32>(v3928)
  t242 = extract<31:24>(v3928)
  t243 = extract<23:16>(v3928)
  t244 = extract<15:8>(v3928)
  t245 = (v12248 - v12239)
  t246 = (extract<31:0>(v12293) + zext<?>(v12302))
  t247 = extract<63:56>(v12324)
  t248 = extract<55:48>(v12324)
  t249 = extract<47:40>(v12324)
  t250 = extract<39:32>(v12324)
  t251 = extract<31:24>(v12324)
  t252 = extract<23:16>(v12324)
  t253 = extract<15:8>(v12324)
  t254 = extract<63:56>(v12642)
  t255 = extract<55:48>(v12642)
  t256 = extract<47:40>(v12642)
  t257 = extract<39:32>(v12642)
  t258 = extract<31:24>(v12642)
  t259 = extract<23:16>(v12642)
  t260 = extract<15:8>(v12642)
  t261 = extract<63:56>(v13420)
  t262 = extract<55:48>(v13420)
  t263 = extract<47:40>(v13420)
  t264 = extract<39:32>(v13420)
  t265 = extract<31:24>(v13420)
  t266 = extract<23:16>(v13420)
  t267 = extract<15:8>(v13420)
  t268 = (v13515 - v13522)
  t269 = (extract<31:0>(v13545) & extract<31:0>(v13462))
  t270 = extract<63:56>(v13588)
  t271 = extract<55:48>(v13588)
  t272 = extract<47:40>(v13588)
  t273 = extract<39:32>(v13588)
  t274 = extract<31:24>(v13587)
  t275 = extract<23:16>(v13587)
  t276 = extract<15:8>(v13587)
  t277 = extract<63:56>(v14975)
  t278 = extract<55:48>(v14975)
  t279 = extract<47:40>(v14975)
  t280 = extract<39:32>(v14975)
  t281 = extract<31:24>(v14975)
  t282 = extract<23:16>(v14975)
  t283 = extract<15:8>(v14975)
  t284 = extract<63:56>(v14996)
  t285 = extract<55:48>(v14996)
  t286 = extract<47:40>(v14996)
  t287 = extract<39:32>(v14996)
  t288 = extract<31:24>(v14996)
  t289 = extract<23:16>(v14996)
  t290 = extract<15:8>(v14996)
  t291 = extract<63:56>(v15200)
  t292 = extract<55:48>(v15200)
  t293 = extract<47:40>(v15200)
  t294 = extract<39:32>(v15200)
  t295 = extract<31:24>(v15200)
  t296 = extract<23:16>(v15200)
  t297 = extract<15:8>(v15200)
  t298 = extract<63:56>(v15311)
  t299 = extract<55:48>(v15311)
  t300 = extract<47:40>(v15311)
  t301 = extract<39:32>(v15311)
  t302 = extract<31:24>(v15311)
  t303 = extract<23:16>(v15311)
  t304 = extract<15:8>(v15311)
  t305 = extract<63:56>(v21525)
  t306 = extract<55:48>(v21525)
  t307 = extract<47:40>(v21525)
  t308 = extract<39:32>(v21525)
  t309 = extract<31:24>(v21525)
  t310 = extract<23:16>(v21525)
  t311 = extract<15:8>(v21525)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14270c4cf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409de360: mov rbp, rsp
    rbp = v2770;

    // 0x1409de363: sub rsp, 0x3d0
    rsp = 0x7fff001fea60;

    // 0x1409de36a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1409de3ac: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1409de3da: mov rcx, rdx
    rcx = v2892;

    // 0x1409de3dd: mov rax, rdx
    rax = v2892;

    // 0x1409de3f7: add r9, rdx
    r9 = v2926;

    // 0x1409de40b: mov rcx, rax
    rcx = v2902;

    // 0x1409de422: mov r8, rsi
    r8 = v2888;

    // 0x1409de42c: add rdi, rdx
    rdi = v2999;

    // 0x1409de440: mov rcx, rax
    rcx = v2902;

    // 0x1409de45b: mov rdi, rsi
    rdi = v3055;

    // 0x1409de47c: mov rcx, rsi
    rcx = v3055;

    // 0x1409de4a0: mov rcx, rbx
    rcx = v3147;

    // 0x1409de4b2: or r15, rcx
    r15 = v3169;

    // 0x1409de4b5: mov rcx, rsi
    rcx = v3055;

    // 0x1409de4d4: or r15, rcx
    r15 = v3203;

    // 0x1409de4d7: mov rcx, rsi
    rcx = v3055;

    // 0x1409de4f6: or r15, rcx
    r15 = v3246;

    // 0x1409de4f9: mov rcx, rbx
    rcx = v3147;

    // 0x1409de500: mov r11, rcx
    r11 = v3271;

    // 0x1409de514: or r15, rcx
    r15 = v3280;

    // 0x1409de525: mov r8, r15
    r8 = v3296;

    // 0x1409de528: mov rax, r15
    rax = v3296;

    // 0x1409de52b: xor r8, rdi
    r8 = v3307;

    // 0x1409de532: mov rcx, r8
    rcx = v3320;

    // 0x1409de539: mov r15, r8
    r15 = v3320;

    // 0x1409de546: add r10, rdx
    r10 = v3349;

    // 0x1409de561: mov r8, rax
    r8 = v3311;

    // 0x1409de564: mov r10, rax
    r10 = v3311;

    // 0x1409de567: xor r8, rdi
    r8 = v3387;

    // 0x1409de56e: mov rcx, r8
    rcx = v3400;

    // 0x1409de575: mov rdx, r8
    rdx = v3400;

    // 0x1409de5a7: mov rax, rcx
    rax = v3462;

    // 0x1409de5dd: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1409de5e2: add rcx, rdi
    rcx = t1;

    // 0x1409de5ec: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1409de5f4: add rcx, rdi
    rcx = t2;

    // 0x1409de5fe: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1409de603: add rcx, rdi
    rcx = t3;

    // 0x1409de60d: mov rcx, rax
    rcx = v3470;

    // 0x1409de617: add rcx, qword ptr [r12 + 0xe8]
    rcx = t4;

    // 0x1409de69a: mov rdi, r10
    rdi = v3391;

    // 0x1409de69d: xor rdi, rdx
    rdi = v3743;

    // 0x1409de6a4: mov rcx, rdi
    rcx = v3765;

    // 0x1409de6ab: mov r8, rdi
    r8 = v3765;

    // 0x1409de6b5: movups xmm0, xmmword ptr [r12 + 0xd8]
    zmm0 = 0x0;

    // 0x1409de6be: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1409de6d2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1409de6ef: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1409de6fb: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1409de70a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1409de716: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1409de740: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1409de777: movdqu xmm1, xmmword ptr [rcx + r9]
    zmm1 = 0x0;

    // 0x1409de7ad: xor r10, rax
    r10 = v4016;

    // 0x1409de7b4: mov rcx, r10
    rcx = v4025;

    // 0x1409de7bb: mov rdi, r10
    rdi = v4025;

    // 0x1409de7ef: mov rcx, rsi
    rcx = v3055;

    // 0x1409de7fd: mov rax, rsi
    rax = v3055;

    // 0x1409de800: mov r9, rsi
    r9 = v3055;

    // 0x1409de808: mov r10, rbx
    r10 = v3147;

    // 0x1409de827: mov rax, r9
    rax = v4130;

    // 0x1409de841: mov rax, r9
    rax = v4130;

    // 0x1409de85b: mov r13, rsi
    r13 = v4267;

    // 0x1409de85e: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x1409de863: mov rsi, r14
    rsi = v3848;

    // 0x1409de866: mov rax, r14
    rax = v3848;

    // 0x1409de872: mov r11, rcx
    r11 = v4289;

    // 0x1409de875: mov r9, rcx
    r9 = v4289;

    // 0x1409de885: mov rax, r8
    rax = v4312;

    // 0x1409de88c: or r13, rax
    r13 = v4316;

    // 0x1409de898: mov rcx, r14
    rcx = v3848;

    // 0x1409de8a5: mov rax, r9
    rax = v4293;

    // 0x1409de8ec: or r13, r14
    r13 = v4455;

    // 0x1409de8f8: mov r14, rsi
    r14 = v4278;

    // 0x1409de8ff: mov r15, r9
    r15 = v4293;

    // 0x1409de94b: or r13, rax
    r13 = v4617;

    // 0x1409de953: mov rax, qword ptr [rbp - 0x20]
    rax = v2792;

    // 0x1409de97f: or r13, rcx
    r13 = v4687;

    // 0x1409de98f: mov rcx, r9
    rcx = v4293;

    // 0x1409de9d2: or r13, r8
    r13 = v4808;

    // 0x1409de9d5: mov r8, r9
    r8 = v4293;

    // 0x1409de9f2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3007;

    // 0x1409dea2a: or r13, rax
    r13 = v4922;

    // 0x1409dea3f: mov rax, rdx
    rax = v4971;

    // 0x1409dea53: or r13, rax
    r13 = v4975;

    // 0x1409deaa4: or r13, rdi
    r13 = v5107;

    // 0x1409deb03: or r13, rax
    r13 = v5273;

    // 0x1409deb10: mov rax, r8
    rax = v5306;

    // 0x1409deb24: or r13, rax
    r13 = v5310;

    // 0x1409deb8b: or r13, r14
    r13 = v5466;

    // 0x1409debe6: or r13, rax
    r13 = v5617;

    // 0x1409debf3: mov rdi, r13
    rdi = v5633;

    // 0x1409debf6: xor rdi, rsi
    rdi = v5640;

    // 0x1409debfd: mov rcx, rdi
    rcx = v5651;

    // 0x1409dec04: mov rax, rdi
    rax = v5651;

    // 0x1409dec18: mov r8, r13
    r8 = v5633;

    // 0x1409dec1b: xor r8, rdx
    r8 = v5680;

    // 0x1409dec22: mov rcx, r8
    rcx = v5691;

    // 0x1409dec29: mov rbx, r8
    rbx = v5691;

    // 0x1409dec44: mov rdi, rbx
    rdi = v5738;

    // 0x1409dec6b: mov rdx, r13
    rdx = v5633;

    // 0x1409dec6e: xor rdx, rax
    rdx = v5767;

    // 0x1409dec75: mov rcx, rdx
    rcx = v5789;

    // 0x1409dec7c: mov rsi, rdx
    rsi = v5789;

    // 0x1409decb7: mov rdx, r13
    rdx = v5633;

    // 0x1409decba: xor rdx, rax
    rdx = v5870;

    // 0x1409decc1: mov rcx, rdx
    rcx = v5881;

    // 0x1409decc8: mov rsi, rdx
    rsi = v5881;

    // 0x1409decf7: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3835;

    // 0x1409ded17: mov rsi, r12
    rsi = v5962;

    // 0x1409ded1e: mov rax, r10
    rax = v5973;

    // 0x1409ded91: mov r9, qword ptr [rbp - 0x18]
    r9 = v4278;

    // 0x1409deda4: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4293;

    // 0x1409dee45: mov rcx, r9
    rcx = v6244;

    // 0x1409dee51: mov rdx, r13
    rdx = v6263;

    // 0x1409dee7a: mov rcx, r13
    rcx = v6263;

    // 0x1409deeb0: mov rdi, r13
    rdi = v6263;

    // 0x1409deee9: mov rcx, r9
    rcx = v6244;

    // 0x1409deef5: mov rdx, r13
    rdx = v6263;

    // 0x1409def01: mov rdi, rdx
    rdi = v6810;

    // 0x1409def22: mov rcx, r13
    rcx = v6263;

    // 0x1409def56: mov rdi, r13
    rdi = v6263;

    // 0x1409def8f: mov rax, r9
    rax = v6244;

    // 0x1409def96: mov rsi, r13
    rsi = v6263;

    // 0x1409defa3: mov rax, rdi
    rax = v7087;

    // 0x1409defaa: or r14, rax
    r14 = v7091;

    // 0x1409defb4: mov rdx, r9
    rdx = v6244;

    // 0x1409defbb: mov rax, r13
    rax = v6263;

    // 0x1409defff: or r14, rsi
    r14 = v7214;

    // 0x1409df00a: mov r15, r13
    r15 = v6263;

    // 0x1409df058: or r14, rax
    r14 = v7378;

    // 0x1409df064: mov rax, rcx
    rax = v7411;

    // 0x1409df067: mov rsi, rcx
    rsi = v7411;

    // 0x1409df07b: or r14, rax
    r14 = v7417;

    // 0x1409df07e: mov r9, r10
    r9 = v5973;

    // 0x1409df0da: or r14, rsi
    r14 = v7569;

    // 0x1409df140: or r14, rax
    r14 = v7751;

    // 0x1409df143: mov rax, r12
    rax = v5962;

    // 0x1409df14a: mov rsi, r10
    rsi = v5973;

    // 0x1409df157: mov rax, rdi
    rax = v7800;

    // 0x1409df16b: or r14, rax
    r14 = v7804;

    // 0x1409df175: mov rdx, r12
    rdx = v5962;

    // 0x1409df17c: mov rax, r10
    rax = v5973;

    // 0x1409df1c0: or r14, rsi
    r14 = v7936;

    // 0x1409df1c7: mov rsi, r12
    rsi = v5962;

    // 0x1409df1ce: mov r15, r10
    r15 = v5973;

    // 0x1409df21c: or r14, rax
    r14 = v8102;

    // 0x1409df21f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4139;

    // 0x1409df23a: mov rax, rsi
    rax = v8155;

    // 0x1409df24e: or r14, rax
    r14 = v8159;

    // 0x1409df256: mov rdx, r10
    rdx = v8125;

    // 0x1409df2a2: or r14, rsi
    r14 = v8298;

    // 0x1409df2a8: mov rsi, r10
    rsi = v8125;

    // 0x1409df2f8: or r14, rax
    r14 = v8462;

    // 0x1409df305: mov rsi, r14
    rsi = v8478;

    // 0x1409df308: xor rsi, rdx
    rsi = v8485;

    // 0x1409df30f: mov rcx, rsi
    rcx = v8496;

    // 0x1409df316: mov rax, rsi
    rax = v8496;

    // 0x1409df32a: mov rbx, r14
    rbx = v8478;

    // 0x1409df32d: xor rbx, rdi
    rbx = v8525;

    // 0x1409df334: mov rcx, rbx
    rcx = v8536;

    // 0x1409df33b: mov r10, rbx
    r10 = v8536;

    // 0x1409df370: mov rax, r9
    rax = v7440;

    // 0x1409df382: mov rsi, r12
    rsi = v5962;

    // 0x1409df389: mov rax, r9
    rax = v7440;

    // 0x1409df397: mov r8, qword ptr [rbp - 0x18]
    r8 = v4278;

    // 0x1409df39b: mov rdi, r8
    rdi = v8696;

    // 0x1409df3a3: mov r10, r12
    r10 = v5962;

    // 0x1409df3cb: mov rsi, r12
    rsi = v5962;

    // 0x1409df3d2: mov r12, r9
    r12 = v7440;

    // 0x1409df413: mov rdx, r8
    rdx = v8696;

    // 0x1409df5ac: mov rax, qword ptr [rbp - 0xa0]
    rax = v4139;

    // 0x1409df66a: mov rax, rdx
    rax = v9909;

    // 0x1409df671: or r11, rax
    r11 = v9913;

    // 0x1409df684: mov r15, r9
    r15 = v7440;

    // 0x1409df6c6: or r11, rsi
    r11 = v10047;

    // 0x1409df725: or r11, rax
    r11 = v10213;

    // 0x1409df728: mov r8, qword ptr [rbp - 0x18]
    r8 = v4278;

    // 0x1409df735: mov rax, rdx
    rax = v10239;

    // 0x1409df749: or r11, rax
    r11 = v10243;

    // 0x1409df7a0: or r11, rdi
    r11 = v10388;

    // 0x1409df7f2: or r11, rax
    r11 = v10528;

    // 0x1409df7f5: mov rax, r10
    rax = v8707;

    // 0x1409df7fc: mov rsi, r15
    rsi = v9953;

    // 0x1409df809: mov rax, rdx
    rax = v10568;

    // 0x1409df81d: or r11, rax
    r11 = v10572;

    // 0x1409df827: mov rcx, r10
    rcx = v8707;

    // 0x1409df82e: mov rax, r15
    rax = v9953;

    // 0x1409df873: or r11, rsi
    r11 = v10713;

    // 0x1409df87a: mov rsi, r10
    rsi = v8707;

    // 0x1409df881: mov r8, r15
    r8 = v9953;

    // 0x1409df8d4: or r11, rax
    r11 = v10870;

    // 0x1409df8d7: mov rax, r10
    rax = v8707;

    // 0x1409df8de: mov rsi, r15
    rsi = v9953;

    // 0x1409df8eb: mov rax, rdx
    rax = v10919;

    // 0x1409df8ff: or r11, rax
    r11 = v10923;

    // 0x1409df909: mov rcx, r10
    rcx = v8707;

    // 0x1409df910: mov rax, r15
    rax = v9953;

    // 0x1409df955: or r11, rdi
    r11 = v11064;

    // 0x1409df9b0: or r11, rax
    r11 = v11226;

    // 0x1409df9bd: mov rdi, r11
    rdi = v11233;

    // 0x1409df9c0: xor rdi, rsi
    rdi = v11240;

    // 0x1409df9c7: mov rcx, rdi
    rcx = v11251;

    // 0x1409df9ce: mov rax, rdi
    rax = v11251;

    // 0x1409df9e2: mov r9, r11
    r9 = v11233;

    // 0x1409df9e5: xor r9, r8
    r9 = v11280;

    // 0x1409df9ec: mov rcx, r9
    rcx = v11291;

    // 0x1409df9f3: mov rdx, r9
    rdx = v11291;

    // 0x1409dfa0e: mov r8, rdx
    r8 = v11338;

    // 0x1409dfa2e: mov rsi, r14
    rsi = v8478;

    // 0x1409dfa31: xor rsi, rax
    rsi = v11367;

    // 0x1409dfa38: mov rcx, rsi
    rcx = v11378;

    // 0x1409dfa3f: mov rdi, rsi
    rdi = v11378;

    // 0x1409dfa50: mov r10, qword ptr [rbp - 0x90]
    r10 = v8583;

    // 0x1409dfa77: mov rsi, r11
    rsi = v11233;

    // 0x1409dfa7a: xor rsi, rax
    rsi = v11443;

    // 0x1409dfa81: mov rcx, rsi
    rcx = v11454;

    // 0x1409dfa88: mov rdi, rsi
    rdi = v11454;

    // 0x1409dfaa3: mov r15, r8
    r15 = v11349;

    // 0x1409dfaca: mov rdi, r14
    rdi = v8478;

    // 0x1409dfacd: xor rdi, rsi
    rdi = v11546;

    // 0x1409dfad4: mov rcx, rdi
    rcx = v11557;

    // 0x1409dfadb: mov r8, rdi
    r8 = v11557;

    // 0x1409dfaef: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3357;

    // 0x1409dfb25: mov rdi, r11
    rdi = v11233;

    // 0x1409dfb28: xor rdi, rsi
    rdi = v11643;

    // 0x1409dfb2f: mov rcx, rdi
    rcx = v11654;

    // 0x1409dfb36: mov r8, rdi
    r8 = v11654;

    // 0x1409dfb72: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3660;

    // 0x1409dfb79: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3681;

    // 0x1409dfb88: mov r9, rbx
    r9 = v11753;

    // 0x1409dfb8b: mov r10, qword ptr [rbp - 0x70]
    r10 = v2902;

    // 0x1409dfb92: sub rdi, rax
    rdi = v11774;

    // 0x1409dfb95: mov r12, qword ptr [rbp - 0x40]
    r12 = v2863;

    // 0x1409dfb99: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3640;

    // 0x1409dfba3: add rcx, rax
    rcx = v11794;

    // 0x1409dfba6: mov r8, qword ptr [rbp - 0x30]
    r8 = v2888;

    // 0x1409dfbae: add rcx, rdi
    rcx = v11802;

    // 0x1409dfbb1: mov rdi, rcx
    rdi = v11816;

    // 0x1409dfbbe: mov r15, qword ptr [rbp - 0x20]
    r15 = v2792;

    // 0x1409dfc02: mov rdx, rsi
    rdx = v11760;

    // 0x1409dfc05: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3462;

    // 0x1409dfc17: sub rcx, rax
    rcx = v11910;

    // 0x1409dfc1e: mov rsi, rcx
    rsi = v11926;

    // 0x1409dfc21: add rax, rdi
    rax = v11881;

    // 0x1409dfc24: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3809;

    // 0x1409dfc51: sub rax, rcx
    rax = v11978;

    // 0x1409dfc57: add rbx, rcx
    rbx = v11994;

    // 0x1409dfc5e: add rbx, rax
    rbx = v12002;

    // 0x1409dfc6e: mov rcx, rdx
    rcx = v11900;

    // 0x1409dfc81: mov rcx, r12
    rcx = v11790;

    // 0x1409dfca2: mov rdi, r9
    rdi = v11770;

    // 0x1409dfca5: add r12, rsi
    r12 = v12073;

    // 0x1409dfcb2: mov r10, r15
    r10 = v11828;

    // 0x1409dfcbb: imul r12, qword ptr [rbp - 0x50]
    r12 = v12087;

    // 0x1409dfcd0: mov r13, rcx
    r13 = v12128;

    // 0x1409dfced: mov r9, rdx
    r9 = v11900;

    // 0x1409dfd03: sub rax, rcx
    rax = v12161;

    // 0x1409dfd0b: mov r8, qword ptr [rbp - 0x40]
    r8 = v2863;

    // 0x1409dfd12: add rsi, rcx
    rsi = v12198;

    // 0x1409dfd15: add rsi, rax
    rsi = v12206;

    // 0x1409dfd29: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3889;

    // 0x1409dfd2d: mov rcx, rdx
    rcx = v12235;

    // 0x1409dfd30: and rcx, rax
    rcx = t5;

    // 0x1409dfd33: lea rsi, [rdx + 0x10]
    rsi = t6;

    // 0x1409dfd37: and rsi, rax
    rsi = t7;

    // 0x1409dfd48: mov r15, qword ptr [rbp - 0x78]
    r15 = v2820;

    // 0x1409dfd57: shr rdx, 0x29
    rdx = t8;

    // 0x1409dfd5e: adc edx, 0
    rdx = t9;

    // 0x1409dfd61: shl rdx, 0x29
    rdx = t10;

    // 0x1409dfd65: or rdx, rsi
    rdx = t11;

    // 0x1409dfd79: mov rcx, r9
    rcx = v12157;

    // 0x1409dfd7c: mov r13, r9
    r13 = v12157;

    // 0x1409dfd92: sub rax, rdx
    rax = t12;

    // 0x1409dfd9f: add r9, rax
    r9 = t13;

    // 0x1409dfda6: add r9, rsi
    r9 = v12391;

    // 0x1409dfdb6: mov rax, r13
    rax = v12353;

    // 0x1409dfdd7: mov r10, qword ptr [rbp - 0x38]
    r10 = v3876;

    // 0x1409dfddb: mov rsi, r10
    rsi = v12453;

    // 0x1409dfdde: xor rsi, r8
    rsi = v12451;

    // 0x1409dfde5: mov rcx, rsi
    rcx = v12464;

    // 0x1409dfdec: mov rdi, rsi
    rdi = v12464;

    // 0x1409dfe00: mov rdx, r10
    rdx = v12453;

    // 0x1409dfe03: xor rdx, r13
    rdx = v12493;

    // 0x1409dfe0a: mov rcx, rdx
    rcx = v12504;

    // 0x1409dfe11: mov rax, rdx
    rax = v12504;

    // 0x1409dfe2c: mov r13, rdi
    r13 = v12540;

    // 0x1409dfe46: mov rdx, r10
    rdx = v12453;

    // 0x1409dfe49: xor rdx, rax
    rdx = v12573;

    // 0x1409dfe50: mov rcx, rdx
    rcx = v12584;

    // 0x1409dfe57: mov r8, rdx
    r8 = v12584;

    // 0x1409dfe78: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2850;

    // 0x1409dfe7c: imul r9, rdx
    r9 = v12403;

    // 0x1409dfe8e: sub rax, qword ptr [rbp - 0x80]
    rax = t14;

    // 0x1409dfe92: sub rax, r9
    rax = t15;

    // 0x1409dfeaa: mov r9, qword ptr [rbp - 0x20]
    r9 = v2792;

    // 0x1409dfed3: mov rdi, r10
    rdi = v12453;

    // 0x1409dfed6: sub rax, r10
    rax = v12722;

    // 0x1409dfed9: imul rax, rdx
    rax = v12743;

    // 0x1409dfedd: mov r10, rdx
    r10 = v12640;

    // 0x1409dfee0: add rax, rdi
    rax = v12751;

    // 0x1409dfeec: or rcx, rsi
    rcx = v12566;

    // 0x1409dfefc: mov rsi, rdi
    rsi = v12741;

    // 0x1409dfeff: xor rsi, rdx
    rsi = v12792;

    // 0x1409dff06: mov rcx, rsi
    rcx = v12803;

    // 0x1409dff0d: mov r8, rsi
    r8 = v12803;

    // 0x1409dff21: mov r15, qword ptr [rbp - 0x68]
    r15 = v3809;

    // 0x1409dff4a: mov rdx, rcx
    rdx = v12879;

    // 0x1409dff5e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3660;

    // 0x1409dff7d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12432;

    // 0x1409dff81: imul rbx, rdx
    rbx = v12932;

    // 0x1409dff98: add rdx, rcx
    rdx = v12956;

    // 0x1409dff9b: imul rdx, r10
    rdx = v12964;

    // 0x1409dffc6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2820;

    // 0x1409dffce: add rbx, rcx
    rbx = v13019;

    // 0x1409dffff: imul rdx, r10
    rdx = v13080;

    // 0x1409e0010: mov r15, r9
    r15 = v12692;

    // 0x1409e003d: mov r8, rcx
    r8 = v13147;

    // 0x1409e004e: mov r9, qword ptr [rbp - 0x28]
    r9 = v3850;

    // 0x1409e0052: mov rdx, r9
    rdx = v13163;

    // 0x1409e0055: xor rdx, rax
    rdx = t16;

    // 0x1409e0058: imul rdx, rax
    rdx = t17;

    // 0x1409e005c: mov rcx, rdx
    rcx = v13174;

    // 0x1409e005f: shr rcx, 0x3c
    rcx = t18;

    // 0x1409e0063: mov rdi, rdx
    rdi = v13174;

    // 0x1409e0066: shr rdi, 0x20
    rdi = t19;

    // 0x1409e006a: shr rdi, cl
    rdi = t20;

    // 0x1409e006d: add r8, rsi
    r8 = v13155;

    // 0x1409e0077: xor rdi, rdx
    rdi = t21;

    // 0x1409e007a: imul rdi, rax
    rdi = t22;

    // 0x1409e007e: mov r10, rdi
    r10 = v13229;

    // 0x1409e008b: mov rdx, r9
    rdx = v13163;

    // 0x1409e008e: xor rdx, rax
    rdx = t23;

    // 0x1409e0091: imul rdx, rax
    rdx = t24;

    // 0x1409e0095: mov rcx, rdx
    rcx = v13246;

    // 0x1409e0098: shr rcx, 0x3c
    rcx = t25;

    // 0x1409e009c: mov r8, rdx
    r8 = v13246;

    // 0x1409e009f: shr r8, 0x20
    r8 = t26;

    // 0x1409e00a3: shr r8, cl
    r8 = t27;

    // 0x1409e00a6: xor r8, rdx
    r8 = t28;

    // 0x1409e00b3: mov rdi, r9
    rdi = v13163;

    // 0x1409e00b6: xor rdi, rdx
    rdi = t29;

    // 0x1409e00b9: imul rdi, rdx
    rdi = t30;

    // 0x1409e00bd: mov rcx, rdi
    rcx = v13293;

    // 0x1409e00c0: shr rcx, 0x3c
    rcx = t31;

    // 0x1409e00c4: mov rsi, rdi
    rsi = v13293;

    // 0x1409e00c7: shr rsi, 0x20
    rsi = t32;

    // 0x1409e00cb: shr rsi, cl
    rsi = t33;

    // 0x1409e00ce: imul r8, rax
    r8 = t34;

    // 0x1409e00d2: xor rsi, rdi
    rsi = t35;

    // 0x1409e00d5: imul rsi, rdx
    rsi = t36;

    // 0x1409e00d9: xor rsi, r8
    rsi = t37;

    // 0x1409e00e6: mov rdx, r9
    rdx = v13163;

    // 0x1409e00e9: xor rdx, rax
    rdx = t38;

    // 0x1409e00ec: imul rdx, rax
    rdx = t39;

    // 0x1409e00f0: mov rcx, rdx
    rcx = v13355;

    // 0x1409e00f3: shr rcx, 0x3c
    rcx = t40;

    // 0x1409e00f7: mov rdi, rdx
    rdi = v13355;

    // 0x1409e00fa: shr rdi, 0x20
    rdi = t41;

    // 0x1409e00fe: shr rdi, cl
    rdi = t42;

    // 0x1409e010b: xor rcx, rsi
    rcx = t43;

    // 0x1409e010e: xor rdi, rdx
    rdi = t44;

    // 0x1409e0111: imul rdi, rax
    rdi = t45;

    // 0x1409e0115: xor rdi, r8
    rdi = t46;

    // 0x1409e0122: xor rdx, rdi
    rdx = t47;

    // 0x1409e0125: xor r10, r8
    r10 = t48;

    // 0x1409e0139: add rax, r10
    rax = t49;

    // 0x1409e013f: or rdx, rcx
    rdx = t50;

    // 0x1409e0142: sete r12b
    r12 = t51;

    // 0x1409e0150: mov rdi, r9
    rdi = v13163;

    // 0x1409e0153: xor rdi, rdx
    rdi = t52;

    // 0x1409e0156: imul rdi, rdx
    rdi = t53;

    // 0x1409e015a: mov rcx, rdi
    rcx = v13475;

    // 0x1409e015d: shr rcx, 0x3c
    rcx = t54;

    // 0x1409e0161: mov rsi, rdi
    rsi = v13475;

    // 0x1409e0164: shr rsi, 0x20
    rsi = t55;

    // 0x1409e0168: shr rsi, cl
    rsi = t56;

    // 0x1409e016b: xor rsi, rdi
    rsi = t57;

    // 0x1409e016e: imul rsi, rdx
    rsi = t58;

    // 0x1409e0172: xor rsi, r8
    rsi = t59;

    // 0x1409e0185: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12257;

    // 0x1409e0189: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12278;

    // 0x1409e0194: sete r8b
    r8 = t60;

    // 0x1409e01a2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3876;

    // 0x1409e01a6: xor rsi, rdx
    rsi = v13547;

    // 0x1409e01ad: mov rcx, rsi
    rcx = v13558;

    // 0x1409e01b4: mov rdi, rsi
    rdi = v13558;

    // 0x1409e01be: and r8d, r12d
    r8 = t61;

    // 0x1409e01d6: imul rax, r8
    rax = t62;

    // 0x1409e01da: mov rcx, rdi
    rcx = v13617;

    // 0x1409e01dd: sub rcx, rax
    rcx = t63;

    // 0x1409e01ea: add r9, rcx
    r9 = t64;

    // 0x1409e01f7: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3391;

    // 0x1409e01fe: xor rsi, rdx
    rsi = v13659;

    // 0x1409e0205: mov rcx, rsi
    rcx = v13670;

    // 0x1409e020c: mov rdi, rsi
    rdi = v13670;

    // 0x1409e0223: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5633;

    // 0x1409e022a: xor r10, rsi
    r10 = v13706;

    // 0x1409e0231: mov rcx, r10
    rcx = v13717;

    // 0x1409e0238: mov r8, r10
    r8 = v13717;

    // 0x1409e025e: xor r14, rdx
    r14 = v13768;

    // 0x1409e0265: mov rcx, r14
    rcx = v13777;

    // 0x1409e026c: mov r10, r14
    r10 = v13777;

    // 0x1409e0287: xor r11, rdx
    r11 = v13817;

    // 0x1409e028e: mov rcx, r11
    rcx = v13826;

    // 0x1409e0295: mov rsi, r11
    rsi = v13826;

    // 0x1409e02d3: imul r9, qword ptr [rbp - 0x70]
    r9 = v13651;

    // 0x1409e02d8: add r9, rax
    r9 = t65;

    // 0x1409e02db: sub rdi, r9
    rdi = t66;

    // 0x1409e02e8: add r10, rdi
    r10 = t67;

    // 0x1409e02ee: add r10, rsi
    r10 = t68;

    // 0x1409e02fb: mov rsi, rbx
    rsi = v13543;

    // 0x1409e02fe: xor rsi, rdx
    rsi = v13970;

    // 0x1409e0305: mov rcx, rsi
    rcx = v13981;

    // 0x1409e030c: mov rax, rsi
    rax = v13981;

    // 0x1409e0320: mov r8, rbx
    r8 = v13543;

    // 0x1409e0323: xor r8, rdi
    r8 = v14010;

    // 0x1409e032a: mov rcx, r8
    rcx = v14021;

    // 0x1409e0331: mov r11, r8
    r11 = v14021;

    // 0x1409e0349: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2850;

    // 0x1409e035c: imul r10, rcx
    r10 = v13962;

    // 0x1409e0389: mov rdi, rbx
    rdi = v13543;

    // 0x1409e038c: xor rdi, rsi
    rdi = v14133;

    // 0x1409e0393: mov rcx, rdi
    rcx = v14144;

    // 0x1409e039a: mov r8, rdi
    r8 = v14144;

    // 0x1409e03c7: mov rdi, rcx
    rdi = v14218;

    // 0x1409e03d8: mov r8, rbx
    r8 = v13543;

    // 0x1409e03db: mov r15, rbx
    r15 = v13543;

    // 0x1409e03e2: xor r8, rsi
    r8 = v14233;

    // 0x1409e03e9: mov rcx, r8
    rcx = v14257;

    // 0x1409e03f0: mov r14, r8
    r14 = v14257;

    // 0x1409e0431: xor r15, r14
    r15 = v14349;

    // 0x1409e0438: mov rcx, r15
    rcx = v14358;

    // 0x1409e043f: mov rax, r15
    rax = v14358;

    // 0x1409e045a: add r10, r9
    r10 = t69;

    // 0x1409e045d: mov rcx, rax
    rcx = v14398;

    // 0x1409e0460: sub rcx, r10
    rcx = t70;

    // 0x1409e046d: add r9, rcx
    r9 = t71;

    // 0x1409e0481: add r9, r10
    r9 = v14416;

    // 0x1409e0484: mov rax, qword ptr [rbp - 0x48]
    rax = v11740;

    // 0x1409e049b: sub r10, r9
    r10 = t72;

    // 0x1409e04ac: sub r11, r9
    r11 = t73;

    // 0x1409e04af: sub r11, r10
    r11 = v14514;

    // 0x1409e04bc: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3809;

    // 0x1409e04c0: mov r12, rsi
    r12 = v14532;

    // 0x1409e04ca: mov rcx, r12
    rcx = v14543;

    // 0x1409e04d1: mov r14, r12
    r14 = v14543;

    // 0x1409e04e5: mov rbx, rsi
    rbx = v14532;

    // 0x1409e04ef: mov rcx, rbx
    rcx = v14583;

    // 0x1409e04f6: mov rax, rbx
    rax = v14583;

    // 0x1409e050e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2792;

    // 0x1409e0512: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2820;

    // 0x1409e0520: mov r12, rcx
    r12 = v14645;

    // 0x1409e0548: mov r14, rsi
    r14 = v14532;

    // 0x1409e0552: mov rcx, r14
    rcx = v14687;

    // 0x1409e0559: mov r15, r14
    r15 = v14687;

    // 0x1409e058d: mov r14, rsi
    r14 = v14532;

    // 0x1409e0597: mov rcx, r14
    rcx = v14761;

    // 0x1409e059e: mov r15, r14
    r15 = v14761;

    // 0x1409e05e2: mov rcx, rsi
    rcx = v14849;

    // 0x1409e05e9: mov r14, rsi
    r14 = v14849;

    // 0x1409e05fd: sub r14, r9
    r14 = t74;

    // 0x1409e0600: sub r14, r10
    r14 = v14896;

    // 0x1409e0603: sub r14, r11
    r14 = v14904;

    // 0x1409e0610: add rax, r14
    rax = t75;

    // 0x1409e0613: add r9, qword ptr [rbp - 0x1c0]
    r9 = t76;

    // 0x1409e061a: add r9, r10
    r9 = v14930;

    // 0x1409e061d: add r9, r11
    r9 = v14938;

    // 0x1409e062a: add rcx, r9
    rcx = t77;

    // 0x1409e0634: add rcx, rax
    rcx = v14956;

    // 0x1409e063e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13588;

    // 0x1409e0642: or rcx, qword ptr [rbp - 0x70]
    rcx = t78;

    // 0x1409e0646: mov rax, rcx
    rax = v14996;

    // 0x1409e0649: mov r9, rcx
    r9 = v14996;

    // 0x1409e0650: mov rbx, qword ptr [rbp - 0x2d0]
    rbx = v3537;

    // 0x1409e0657: imul rax, rbx
    rax = t79;

    // 0x1409e065b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14446;

    // 0x1409e0662: or rdx, qword ptr [rbp - 0x98]
    rdx = v14083;

    // 0x1409e0669: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3558;

    // 0x1409e0670: sub rcx, rax
    rcx = t80;

    // 0x1409e0673: imul rcx, rdx
    rcx = v15035;

    // 0x1409e0677: mov rsi, rdx
    rsi = v15026;

    // 0x1409e0681: mov rdx, rcx
    rdx = v15043;

    // 0x1409e0684: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3516;

    // 0x1409e068b: add rcx, qword ptr [rbp - 0x28]
    rcx = v15062;

    // 0x1409e068f: sub rcx, rax
    rcx = t81;

    // 0x1409e0692: lea r10, [rax + rdx]
    r10 = t82;

    // 0x1409e0696: sub rcx, rdx
    rcx = t83;

    // 0x1409e0699: sub rbx, r10
    rbx = t84;

    // 0x1409e069c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14485;

    // 0x1409e06a0: mov rax, rdx
    rax = v15098;

    // 0x1409e06a7: sub rcx, rax
    rcx = v15082;

    // 0x1409e06aa: mov r14, rcx
    r14 = v15106;

    // 0x1409e06ad: sub rbx, rax
    rbx = v15090;

    // 0x1409e06ba: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3485;

    // 0x1409e06c4: add r10, rcx
    r10 = t85;

    // 0x1409e06c7: add r10, rax
    r10 = v15136;

    // 0x1409e06d2: mov rax, rbx
    rax = v15116;

    // 0x1409e06d5: sub rax, r14
    rax = v15167;

    // 0x1409e06d8: add r10, r14
    r10 = v15144;

    // 0x1409e06e3: add r10, rax
    r10 = v15177;

    // 0x1409e06ed: mov rax, qword ptr [rbp - 0x200]
    rax = v11830;

    // 0x1409e06f7: mov r10, qword ptr [rbp - 0x110]
    r10 = v3579;

    // 0x1409e06fe: imul r9, r10
    r9 = t86;

    // 0x1409e0702: sub rax, r9
    rax = t87;

    // 0x1409e0705: mov rdi, rax
    rdi = v15235;

    // 0x1409e0712: add rax, rdi
    rax = t88;

    // 0x1409e0715: sub r10, r9
    r10 = t89;

    // 0x1409e0718: add r9, rcx
    r9 = t90;

    // 0x1409e071b: imul rax, rsi
    rax = v15247;

    // 0x1409e071f: sub r10, rax
    r10 = t91;

    // 0x1409e0722: add r9, rax
    r9 = t92;

    // 0x1409e0725: mov rax, r15
    rax = v14964;

    // 0x1409e0728: or rax, r12
    rax = v14651;

    // 0x1409e072b: or rax, rdx
    rax = v15098;

    // 0x1409e0732: add r9, r10
    r9 = v15283;

    // 0x1409e073c: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v14329;

    // 0x1409e074a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2792;

    // 0x1409e0752: mov bl, byte ptr [rbp - 0x108]
    rbx = t93;

    // 0x1409e076b: or rcx, rax
    rcx = v15300;

    // 0x1409e076e: mov rax, qword ptr [rbp - 0x170]
    rax = v3619;

    // 0x1409e0779: add rax, qword ptr [rbp - 0x208]
    rax = v11881;

    // 0x1409e0787: mov rax, qword ptr [rbp - 0x38]
    rax = v3876;

    // 0x1409e07a3: add rdx, qword ptr [rbp - 0x1f8]
    rdx = v12722;

    // 0x1409e07b5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2850;

    // 0x1409e07c0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14218;

    // 0x1409e07d0: mov rax, qword ptr [rbp - 0x270]
    rax = v7556;

    // 0x1409e07e0: mov rcx, qword ptr [rbp - 0x268]
    rcx = v7738;

    // 0x1409e07fb: mov rdi, rax
    rdi = v15548;

    // 0x1409e07fe: xor rdi, rsi
    rdi = v15550;

    // 0x1409e0805: mov rcx, rdi
    rcx = v15561;

    // 0x1409e080c: mov rdx, rdi
    rdx = v15561;

    // 0x1409e0823: mov r9, rax
    r9 = v15548;

    // 0x1409e0826: xor r9, r8
    r9 = v15597;

    // 0x1409e082d: mov rcx, r9
    rcx = v15608;

    // 0x1409e0834: mov rdi, r9
    rdi = v15608;

    // 0x1409e0856: mov r8, rax
    r8 = v15548;

    // 0x1409e0859: xor r8, rsi
    r8 = v15659;

    // 0x1409e0860: mov rcx, r8
    rcx = v15670;

    // 0x1409e0867: mov r9, r8
    r9 = v15670;

    // 0x1409e0895: or rsi, rcx
    rsi = v15701;

    // 0x1409e08a2: xor rax, rdi
    rax = v15742;

    // 0x1409e08a9: mov rcx, rax
    rcx = v15751;

    // 0x1409e08b0: mov r8, rax
    r8 = v15751;

    // 0x1409e08d1: or rax, rsi
    rax = v15735;

    // 0x1409e0901: mov r8, rdx
    r8 = v15856;

    // 0x1409e0904: xor r8, rdi
    r8 = v15858;

    // 0x1409e090b: mov rcx, r8
    rcx = v15869;

    // 0x1409e0912: mov rsi, r8
    rsi = v15869;

    // 0x1409e0926: mov r10, rdx
    r10 = v15856;

    // 0x1409e0929: xor r10, r9
    r10 = v15898;

    // 0x1409e0930: mov rcx, r10
    rcx = v15909;

    // 0x1409e0937: mov r11, r10
    r11 = v15909;

    // 0x1409e094b: mov r14, rdx
    r14 = v15856;

    // 0x1409e094e: xor r14, rbx
    r14 = v15938;

    // 0x1409e0955: mov rcx, r14
    rcx = v15949;

    // 0x1409e095c: mov r15, r14
    r15 = v15949;

    // 0x1409e0970: xor rdx, r12
    rdx = v15978;

    // 0x1409e0977: mov rcx, rdx
    rcx = v15987;

    // 0x1409e097e: mov r13, rdx
    r13 = v15987;

    // 0x1409e09bd: or rdi, rcx
    rdi = v16047;

    // 0x1409e09db: or rcx, rdi
    rcx = v16081;

    // 0x1409e09e2: mov rcx, qword ptr [rbp - 0x220]
    rcx = v10034;

    // 0x1409e09f2: mov rdx, qword ptr [rbp - 0x210]
    rdx = v10200;

    // 0x1409e0a0e: mov r9, rdx
    r9 = v16179;

    // 0x1409e0a11: xor r9, r8
    r9 = v16181;

    // 0x1409e0a18: mov rcx, r9
    rcx = v16192;

    // 0x1409e0a1f: mov rdi, r9
    rdi = v16192;

    // 0x1409e0a44: mov r8, rdx
    r8 = v16179;

    // 0x1409e0a47: xor r8, rsi
    r8 = v16249;

    // 0x1409e0a4e: mov rcx, r8
    rcx = v16260;

    // 0x1409e0a55: mov rax, r8
    rax = v16260;

    // 0x1409e0a5c: shr rax, cl
    rax = v16275;

    // 0x1409e0a80: mov r8, rdx
    r8 = v16179;

    // 0x1409e0a83: xor r8, rdi
    r8 = v16316;

    // 0x1409e0a8a: mov rcx, r8
    rcx = v16327;

    // 0x1409e0a91: mov r9, r8
    r9 = v16327;

    // 0x1409e0abc: xor rdx, r8
    rdx = v16383;

    // 0x1409e0ac3: mov rcx, rdx
    rcx = v16392;

    // 0x1409e0aca: mov r9, rdx
    r9 = v16392;

    // 0x1409e0ad4: or rdi, rsi
    rdi = v16309;

    // 0x1409e0af0: or rax, rdi
    rax = v16421;

    // 0x1409e0b0f: mov r11, qword ptr [rbp - 0x2c8]
    r11 = v6316;

    // 0x1409e0b16: mov rsi, r11
    rsi = v16497;

    // 0x1409e0b19: xor rsi, rdx
    rsi = v16495;

    // 0x1409e0b20: mov rcx, rsi
    rcx = v16508;

    // 0x1409e0b27: mov rax, rsi
    rax = v16508;

    // 0x1409e0b3b: mov r8, r11
    r8 = v16497;

    // 0x1409e0b3e: xor r8, rdi
    r8 = v16537;

    // 0x1409e0b45: mov rcx, r8
    rcx = v16548;

    // 0x1409e0b4c: mov r9, r8
    r9 = v16548;

    // 0x1409e0b7e: mov rdi, r11
    rdi = v16497;

    // 0x1409e0b81: xor rdi, rdx
    rdi = v16615;

    // 0x1409e0b88: mov rcx, rdi
    rcx = v16626;

    // 0x1409e0b8f: mov r8, rdi
    r8 = v16626;

    // 0x1409e0bb0: or rdx, rsi
    rdx = v16608;

    // 0x1409e0bbd: mov r8, r11
    r8 = v16497;

    // 0x1409e0bc0: xor r8, rsi
    r8 = v16689;

    // 0x1409e0bc7: mov rcx, r8
    rcx = v16700;

    // 0x1409e0bce: mov rdi, r8
    rdi = v16700;

    // 0x1409e0bf1: or rax, rdx
    rax = v16682;

    // 0x1409e0bf8: mov rax, qword ptr [rbp - 0x2a0]
    rax = v7923;

    // 0x1409e0c08: mov rcx, qword ptr [rbp - 0x298]
    rcx = v8089;

    // 0x1409e0c2e: mov r8, rax
    r8 = v16828;

    // 0x1409e0c31: xor r8, rdi
    r8 = v16830;

    // 0x1409e0c38: mov rcx, r8
    rcx = v16841;

    // 0x1409e0c3f: mov rdx, r8
    rdx = v16841;

    // 0x1409e0c5d: mov rdi, rax
    rdi = v16828;

    // 0x1409e0c60: xor rdi, rsi
    rdi = v16889;

    // 0x1409e0c67: mov rcx, rdi
    rcx = v16900;

    // 0x1409e0c6e: mov r8, rdi
    r8 = v16900;

    // 0x1409e0c99: mov r8, rax
    r8 = v16828;

    // 0x1409e0c9c: xor r8, rdi
    r8 = v16956;

    // 0x1409e0ca3: mov rcx, r8
    rcx = v16967;

    // 0x1409e0caa: mov r9, r8
    r9 = v16967;

    // 0x1409e0cd5: xor rax, r8
    rax = v17023;

    // 0x1409e0cdc: mov rcx, rax
    rcx = v17032;

    // 0x1409e0ce3: mov r9, rax
    r9 = v17032;

    // 0x1409e0ced: or rdi, rsi
    rdi = v16949;

    // 0x1409e0d09: or rax, rdi
    rax = v17061;

    // 0x1409e0d0f: mov rax, qword ptr [rbp - 0x230]
    rax = v11051;

    // 0x1409e0d1f: mov rcx, qword ptr [rbp - 0x218]
    rcx = v11213;

    // 0x1409e0d3c: mov r8, rax
    r8 = v17159;

    // 0x1409e0d3f: xor r8, rdi
    r8 = v17161;

    // 0x1409e0d46: mov rcx, r8
    rcx = v17172;

    // 0x1409e0d4d: mov rsi, r8
    rsi = v17172;

    // 0x1409e0d6f: mov r8, rax
    r8 = v17159;

    // 0x1409e0d72: xor r8, rdi
    r8 = v17226;

    // 0x1409e0d79: mov rcx, r8
    rcx = v17237;

    // 0x1409e0d80: mov rdx, r8
    rdx = v17237;

    // 0x1409e0d9e: mov r9, rax
    r9 = v17159;

    // 0x1409e0da1: xor r9, r8
    r9 = v17284;

    // 0x1409e0da8: mov rcx, r9
    rcx = v17295;

    // 0x1409e0daf: mov rdi, r9
    rdi = v17295;

    // 0x1409e0dda: xor rax, rsi
    rax = v17351;

    // 0x1409e0de1: mov rcx, rax
    rcx = v17360;

    // 0x1409e0de8: mov r8, rax
    r8 = v17360;

    // 0x1409e0dff: or rcx, r11
    rcx = v17326;

    // 0x1409e0e1b: or rax, rcx
    rax = v17398;

    // 0x1409e0e31: and r10, r15
    r10 = v17463;

    // 0x1409e0e37: mov rax, qword ptr [rbp - 0x258]
    rax = v10700;

    // 0x1409e0e47: mov rcx, qword ptr [rbp - 0x250]
    rcx = v10857;

    // 0x1409e0e62: mov rdi, rax
    rdi = v17519;

    // 0x1409e0e65: xor rdi, rsi
    rdi = v17521;

    // 0x1409e0e6c: mov rcx, rdi
    rcx = v17532;

    // 0x1409e0e73: mov rdx, rdi
    rdx = v17532;

    // 0x1409e0e87: mov r9, rax
    r9 = v17519;

    // 0x1409e0e8a: xor r9, r8
    r9 = v17561;

    // 0x1409e0e91: mov rcx, r9
    rcx = v17572;

    // 0x1409e0e98: mov r11, r9
    r11 = v17572;

    // 0x1409e0e9f: shr r11, cl
    r11 = v17587;

    // 0x1409e0eca: mov r8, rax
    r8 = v17519;

    // 0x1409e0ecd: xor r8, rsi
    r8 = v17639;

    // 0x1409e0ed4: mov rcx, r8
    rcx = v17650;

    // 0x1409e0edb: mov r9, r8
    r9 = v17650;

    // 0x1409e0efc: or rsi, rdi
    rsi = v17632;

    // 0x1409e0f09: xor rax, rdi
    rax = v17713;

    // 0x1409e0f10: mov rcx, rax
    rcx = v17722;

    // 0x1409e0f17: mov r8, rax
    r8 = v17722;

    // 0x1409e0f3a: or rax, rsi
    rax = v17706;

    // 0x1409e0f52: mov r9, qword ptr [rbp - 0x2b0]
    r9 = v8982;

    // 0x1409e0f59: mov rsi, r9
    rsi = v17805;

    // 0x1409e0f5c: xor rsi, rdx
    rsi = v17803;

    // 0x1409e0f63: mov rcx, rsi
    rcx = v17816;

    // 0x1409e0f6a: mov rax, rsi
    rax = v17816;

    // 0x1409e0f85: mov rsi, r9
    rsi = v17805;

    // 0x1409e0f88: xor rsi, rdx
    rsi = v17856;

    // 0x1409e0f8f: mov rcx, rsi
    rcx = v17867;

    // 0x1409e0f96: mov rdi, rsi
    rdi = v17867;

    // 0x1409e0fc1: mov rdi, r9
    rdi = v17805;

    // 0x1409e0fc4: xor rdi, rsi
    rdi = v17923;

    // 0x1409e0fcb: mov rcx, rdi
    rcx = v17934;

    // 0x1409e0fd2: mov r8, rdi
    r8 = v17934;

    // 0x1409e0ffd: mov r8, r9
    r8 = v17805;

    // 0x1409e1000: xor r8, rdi
    r8 = v17990;

    // 0x1409e1007: mov rcx, r8
    rcx = v18001;

    // 0x1409e100a: mov r9, r8
    r9 = v18001;

    // 0x1409e1018: or rsi, rdx
    rsi = v17916;

    // 0x1409e103c: or rax, rsi
    rax = v18030;

    // 0x1409e1052: and r10, r12
    r10 = v18104;

    // 0x1409e1055: or r10, rcx
    r10 = 0xffffffffffffffff;

    // 0x1409e1058: mov rax, qword ptr [rbp - 0x288]
    rax = v10375;

    // 0x1409e1068: mov rcx, qword ptr [rbp - 0x280]
    rcx = v10515;

    // 0x1409e108b: mov r9, rdx
    r9 = v18177;

    // 0x1409e108e: xor r9, r8
    r9 = v18179;

    // 0x1409e1095: mov rcx, r9
    rcx = v18190;

    // 0x1409e109c: mov rsi, r9
    rsi = v18190;

    // 0x1409e10a6: mov rax, r10
    rax = v18113;

    // 0x1409e10b3: and rax, r13
    rax = v18221;

    // 0x1409e10ca: mov r9, rdx
    r9 = v18177;

    // 0x1409e10cd: xor r9, rdi
    r9 = v18248;

    // 0x1409e10d4: mov rcx, r9
    rcx = v18259;

    // 0x1409e10db: mov r8, r9
    r8 = v18259;

    // 0x1409e10f9: mov r11, rdx
    r11 = v18177;

    // 0x1409e10fc: xor r11, r9
    r11 = v18306;

    // 0x1409e1103: mov rcx, r11
    rcx = v18317;

    // 0x1409e110a: mov rdi, r11
    rdi = v18317;

    // 0x1409e1135: xor rdx, r8
    rdx = v18373;

    // 0x1409e113c: mov rcx, rdx
    rcx = v18382;

    // 0x1409e1143: mov r9, rdx
    r9 = v18382;

    // 0x1409e115a: or rcx, rbx
    rcx = v18348;

    // 0x1409e1177: or rdx, rcx
    rdx = v18420;

    // 0x1409e117a: sete r13b
    r13 = 0x1;

    // 0x1409e11a8: mov r8, rdx
    r8 = v18510;

    // 0x1409e11ab: xor r8, rdi
    r8 = v18512;

    // 0x1409e11b2: mov rcx, r8
    rcx = v18523;

    // 0x1409e11b9: mov rsi, r8
    rsi = v18523;

    // 0x1409e11cd: mov r9, qword ptr [rbp - 0x240]
    r9 = v12214;

    // 0x1409e11d4: mov r11, qword ptr [rbp - 0x28]
    r11 = v13543;

    // 0x1409e11ed: mov r9, rdx
    r9 = v18510;

    // 0x1409e11f0: xor r9, rdi
    r9 = v18580;

    // 0x1409e11f7: mov rcx, r9
    rcx = v18591;

    // 0x1409e11fe: mov r8, r9
    r8 = v18591;

    // 0x1409e121c: mov r11, rdx
    r11 = v18510;

    // 0x1409e121f: xor r11, r9
    r11 = v18638;

    // 0x1409e1226: mov rcx, r11
    rcx = v18649;

    // 0x1409e122d: mov rdi, r11
    rdi = v18649;

    // 0x1409e1258: xor rdx, r8
    rdx = v18705;

    // 0x1409e125f: mov rcx, rdx
    rcx = v18714;

    // 0x1409e1266: mov r9, rdx
    r9 = v18714;

    // 0x1409e127d: or rcx, rbx
    rcx = v18680;

    // 0x1409e129c: or rdx, rcx
    rdx = v18752;

    // 0x1409e12e4: mov r9, rdx
    r9 = v18887;

    // 0x1409e12e7: xor r9, r8
    r9 = v18889;

    // 0x1409e12ee: mov rcx, r9
    rcx = v18900;

    // 0x1409e12f5: mov rdi, r9
    rdi = v18900;

    // 0x1409e130c: mov rbx, rdx
    rbx = v18887;

    // 0x1409e130f: xor rbx, r11
    rbx = v18936;

    // 0x1409e1316: mov rcx, rbx
    rcx = v18947;

    // 0x1409e131d: mov r9, rbx
    r9 = v18947;

    // 0x1409e133f: mov r11, rdx
    r11 = v18887;

    // 0x1409e1342: xor r11, r8
    r11 = v18998;

    // 0x1409e1349: mov rcx, r11
    rcx = v19009;

    // 0x1409e1350: mov rbx, r11
    rbx = v19009;

    // 0x1409e137e: or r8, rcx
    r8 = v19040;

    // 0x1409e138b: xor rdx, r9
    rdx = v19081;

    // 0x1409e1392: mov rcx, rdx
    rcx = v19090;

    // 0x1409e1399: mov r11, rdx
    r11 = v19090;

    // 0x1409e13bc: or rcx, r8
    rcx = v19074;

    // 0x1409e13c2: mov rdi, rdx
    rdi = v19160;

    // 0x1409e13cc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4795;

    // 0x1409e13dc: mov rdx, qword ptr [rbp - 0x2f8]
    rdx = v4909;

    // 0x1409e13fd: mov r11, rdx
    r11 = v19230;

    // 0x1409e1400: xor r11, r9
    r11 = v19232;

    // 0x1409e1407: mov rcx, r11
    rcx = v19243;

    // 0x1409e140e: mov r8, r11
    r8 = v19243;

    // 0x1409e142e: mov r11, rdx
    r11 = v19230;

    // 0x1409e1431: xor r11, r9
    r11 = v19297;

    // 0x1409e1438: mov rcx, r11
    rcx = v19308;

    // 0x1409e143f: mov rdi, r11
    rdi = v19308;

    // 0x1409e145d: mov rbx, rdx
    rbx = v19230;

    // 0x1409e1460: xor rbx, r11
    rbx = v19355;

    // 0x1409e1467: mov rcx, rbx
    rcx = v19366;

    // 0x1409e146e: mov r9, rbx
    r9 = v19366;

    // 0x1409e1499: xor rdx, r8
    rdx = v19422;

    // 0x1409e14a0: mov rcx, rdx
    rcx = v19431;

    // 0x1409e14a7: mov r11, rdx
    r11 = v19431;

    // 0x1409e14be: or rcx, r14
    rcx = v19397;

    // 0x1409e14da: or rdx, rcx
    rdx = v19469;

    // 0x1409e14e8: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4442;

    // 0x1409e14f8: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4604;

    // 0x1409e1522: mov r9, rdx
    r9 = v19596;

    // 0x1409e1525: xor r9, r8
    r9 = v19598;

    // 0x1409e152c: mov rcx, r9
    rcx = v19609;

    // 0x1409e1533: mov rdi, r9
    rdi = v19609;

    // 0x1409e1550: mov r9, rdx
    r9 = v19596;

    // 0x1409e1553: xor r9, r8
    r9 = v19656;

    // 0x1409e155a: mov rcx, r9
    rcx = v19667;

    // 0x1409e1561: mov r11, r9
    r11 = v19667;

    // 0x1409e158c: mov r11, rdx
    r11 = v19596;

    // 0x1409e158f: xor r11, r9
    r11 = v19723;

    // 0x1409e1596: mov rcx, r11
    rcx = v19734;

    // 0x1409e159d: mov rbx, r11
    rbx = v19734;

    // 0x1409e15a4: shr rbx, cl
    rbx = v19749;

    // 0x1409e15c8: xor rdx, r11
    rdx = v19790;

    // 0x1409e15cf: mov rcx, rdx
    rcx = v19799;

    // 0x1409e15d6: mov rbx, rdx
    rbx = v19799;

    // 0x1409e15e0: or r9, r8
    r9 = v19716;

    // 0x1409e15fa: or rcx, r9
    rcx = v19828;

    // 0x1409e1615: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v7201;

    // 0x1409e1625: mov rdx, qword ptr [rbp - 0x2d8]
    rdx = v7365;

    // 0x1409e1637: movabs r14, 0xbb351135db5ca9d1
    r14 = 0xbb351135db5ca9d1;

    // 0x1409e1641: mov r8, rdx
    r8 = v19946;

    // 0x1409e1644: xor r8, r14
    r8 = v19948;

    // 0x1409e164b: mov rcx, r8
    rcx = v19959;

    // 0x1409e1652: mov rdi, r8
    rdi = v19959;

    // 0x1409e1669: mov r11, rdx
    r11 = v19946;

    // 0x1409e166c: xor r11, r9
    r11 = v19995;

    // 0x1409e1673: mov rcx, r11
    rcx = v20006;

    // 0x1409e167a: mov r8, r11
    r8 = v20006;

    // 0x1409e1681: shr r8, cl
    r8 = v20021;

    // 0x1409e169c: mov r11, rdx
    r11 = v19946;

    // 0x1409e169f: xor r11, r9
    r11 = v20057;

    // 0x1409e16a6: mov rcx, r11
    rcx = v20068;

    // 0x1409e16ad: mov rbx, r11
    rbx = v20068;

    // 0x1409e16db: or r8, rcx
    r8 = v20099;

    // 0x1409e16e8: xor rdx, r9
    rdx = v20140;

    // 0x1409e16ef: mov rcx, rdx
    rcx = v20149;

    // 0x1409e16f6: mov r11, rdx
    r11 = v20149;

    // 0x1409e1719: or rcx, r8
    rcx = v20133;

    // 0x1409e171f: mov r8, rdx
    r8 = v20219;

    // 0x1409e175a: mov r11, rdx
    r11 = v20289;

    // 0x1409e175d: xor r11, r9
    r11 = v20291;

    // 0x1409e1764: mov rcx, r11
    rcx = v20302;

    // 0x1409e176b: mov rdi, r11
    rdi = v20302;

    // 0x1409e1775: and rsi, r15
    rsi = v17463;

    // 0x1409e178c: mov r11, rdx
    r11 = v20289;

    // 0x1409e178f: xor r11, r8
    r11 = v20356;

    // 0x1409e1796: mov rcx, r11
    rcx = v20367;

    // 0x1409e179d: mov r9, r11
    r9 = v20367;

    // 0x1409e17bb: mov rbx, rdx
    rbx = v20289;

    // 0x1409e17be: xor rbx, r11
    rbx = v20414;

    // 0x1409e17c5: mov rcx, rbx
    rcx = v20425;

    // 0x1409e17cc: mov r8, rbx
    r8 = v20425;

    // 0x1409e17d3: shr r8, cl
    r8 = v20440;

    // 0x1409e17f7: xor rdx, r9
    rdx = v20481;

    // 0x1409e17fe: mov rcx, rdx
    rcx = v20490;

    // 0x1409e1805: mov r11, rdx
    r11 = v20490;

    // 0x1409e180c: shr r11, cl
    r11 = v20505;

    // 0x1409e181c: or rcx, r15
    rcx = v20456;

    // 0x1409e1838: or rdx, rcx
    rdx = v20528;

    // 0x1409e186c: and rsi, r12
    rsi = v18104;

    // 0x1409e187c: mov r11, rdx
    r11 = v20649;

    // 0x1409e187f: xor r11, r9
    r11 = v20651;

    // 0x1409e1886: mov rcx, r11
    rcx = v20662;

    // 0x1409e188d: mov rdi, r11
    rdi = v20662;

    // 0x1409e18ab: mov r9, rdx
    r9 = v20649;

    // 0x1409e18ae: xor r9, r8
    r9 = v20709;

    // 0x1409e18b5: mov rcx, r9
    rcx = v20720;

    // 0x1409e18bc: mov r11, r9
    r11 = v20720;

    // 0x1409e18e7: mov r11, rdx
    r11 = v20649;

    // 0x1409e18ea: xor r11, r9
    r11 = v20776;

    // 0x1409e18f1: mov rcx, r11
    rcx = v20787;

    // 0x1409e18f8: mov rbx, r11
    rbx = v20787;

    // 0x1409e1923: xor rdx, r11
    rdx = v20843;

    // 0x1409e192a: mov rcx, rdx
    rcx = v20852;

    // 0x1409e1931: mov rbx, rdx
    rbx = v20852;

    // 0x1409e193b: or r9, r8
    r9 = v20769;

    // 0x1409e1955: or rcx, r9
    rcx = v20881;

    // 0x1409e1970: and rsi, rdx
    rsi = v20933;

    // 0x1409e197c: mov r9, rax
    r9 = v18230;

    // 0x1409e197f: mov r12, qword ptr [rbp - 0x348]
    r12 = v3915;

    // 0x1409e1986: sub r9, r12
    r9 = v20964;

    // 0x1409e1989: mov r8, rsi
    r8 = v20957;

    // 0x1409e198c: mov r15, qword ptr [rbp - 0x350]
    r15 = v3902;

    // 0x1409e1993: sbb r8, r15
    r8 = v20976;

    // 0x1409e1996: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15490;

    // 0x1409e199a: imul r8, rcx
    r8 = v20980;

    // 0x1409e199e: imul r9, rcx
    r9 = v20968;

    // 0x1409e19a2: mov rcx, r9
    rcx = v20994;

    // 0x1409e19a5: add rcx, r12
    rcx = v20998;

    // 0x1409e19a8: mov rdi, r8
    rdi = v20990;

    // 0x1409e19ab: adc rdi, r15
    rdi = v21008;

    // 0x1409e19d3: sub rax, r12
    rax = v21026;

    // 0x1409e19d6: sbb rsi, r15
    rsi = v21043;

    // 0x1409e19d9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v12324;

    // 0x1409e19dd: mov r11, qword ptr [rbp - 0x2b8]
    r11 = v12642;

    // 0x1409e19e4: add rdx, r11
    rdx = t94;

    // 0x1409e19e7: mov r15, r9
    r15 = v20994;

    // 0x1409e19f3: sbb r11, r8
    r11 = v21089;

    // 0x1409e19f9: sbb rsi, r8
    rsi = v21059;

    // 0x1409e1a4f: add rcx, rax
    rcx = v21000;

    // 0x1409e1a52: adc rdi, rsi
    rdi = v21010;

    // 0x1409e1a6b: mov r9, qword ptr [rbp - 0x20]
    r9 = v2792;

    // 0x1409e1a7a: sub r15, rax
    r15 = v21081;

    // 0x1409e1a7d: sbb r11, rsi
    r11 = v21091;

    // 0x1409e1a80: mov rax, qword ptr [rbp - 0xc8]
    rax = v12675;

    // 0x1409e1a87: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v12757;

    // 0x1409e1a9a: add r15, rcx
    r15 = v21228;

    // 0x1409e1aa4: adc r11, rdi
    r11 = v21236;

    // 0x1409e1ac5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3928;

    // 0x1409e1acc: mov rdi, qword ptr [rbp - 0x358]
    rdi = v3822;

    // 0x1409e1ad3: sub rsi, rdi
    rsi = t95;

    // 0x1409e1ad6: mov rax, qword ptr [rbp - 0x40]
    rax = v14996;

    // 0x1409e1ada: imul rax, rsi
    rax = t96;

    // 0x1409e1ade: add rdi, rax
    rdi = t97;

    // 0x1409e1ae1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3863;

    // 0x1409e1ae8: sub rdx, rdi
    rdx = t98;

    // 0x1409e1aeb: add rcx, rdx
    rcx = t99;

    // 0x1409e1aee: imul rcx, qword ptr [rbp - 0x248]
    rcx = v21421;

    // 0x1409e1af6: add rax, rcx
    rax = t100;

    // 0x1409e1af9: sub rsi, rax
    rsi = t101;

    // 0x1409e1afc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3876;

    // 0x1409e1b00: sub rdx, rdi
    rdx = t102;

    // 0x1409e1b03: lea rax, [rdi + rcx]
    rax = t103;

    // 0x1409e1b07: sub rdx, rcx
    rdx = t104;

    // 0x1409e1b0a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14485;

    // 0x1409e1b12: add rax, rcx
    rax = v21459;

    // 0x1409e1b15: sub rdx, rcx
    rdx = v21461;

    // 0x1409e1b18: sub rsi, rcx
    rsi = v21441;

    // 0x1409e1b20: add rax, rdx
    rax = v21475;

    // 0x1409e1b23: mov rcx, rsi
    rcx = v21491;

    // 0x1409e1b26: sub rcx, rdx
    rcx = v21511;

    // 0x1409e1b2e: add rcx, rax
    rcx = v21503;

    // 0x1409e1b38: mov rax, qword ptr [rbp - 0x320]
    rax = v5453;

    // 0x1409e1b48: mov rcx, qword ptr [rbp - 0x318]
    rcx = v5604;

    // 0x1409e1b63: mov rdi, rax
    rdi = v21584;

    // 0x1409e1b66: xor rdi, rsi
    rdi = v21586;

    // 0x1409e1b6d: mov rcx, rdi
    rcx = v21597;

    // 0x1409e1b74: mov rdx, rdi
    rdx = v21597;

    // 0x1409e1b8b: mov r9, rax
    r9 = v21584;

    // 0x1409e1b8e: xor r9, r8
    r9 = v21633;

    // 0x1409e1b95: mov rcx, r9
    rcx = v21644;

    // 0x1409e1b9c: mov rdi, r9
    rdi = v21644;

    // 0x1409e1bbe: mov r8, rax
    r8 = v21584;

    // 0x1409e1bc1: xor r8, rsi
    r8 = v21695;

    // 0x1409e1bc8: mov rcx, r8
    rcx = v21706;

    // 0x1409e1bcf: mov r9, r8
    r9 = v21706;

    // 0x1409e1bfd: or rsi, rcx
    rsi = v21737;

    // 0x1409e1c0a: xor rax, rdi
    rax = v21778;

    // 0x1409e1c11: mov rcx, rax
    rcx = v21787;

    // 0x1409e1c18: mov r8, rax
    r8 = v21787;

    // 0x1409e1c39: or rax, rsi
    rax = v21771;

    // 0x1409e1c3f: mov rcx, qword ptr [rbp - 0x338]
    rcx = v5094;

    // 0x1409e1c4f: mov rdx, qword ptr [rbp - 0x330]
    rdx = v5260;

    // 0x1409e1c6b: mov r8, rdx
    r8 = v21892;

    // 0x1409e1c6e: xor r8, rdi
    r8 = v21894;

    // 0x1409e1c75: mov rcx, r8
    rcx = v21905;

    // 0x1409e1c7c: mov rsi, r8
    rsi = v21905;

    // 0x1409e1c90: mov r9, qword ptr [rbp - 0x10]
    r9 = v13033;

    // 0x1409e1c94: mov r11, qword ptr [rbp - 0xd0]
    r11 = v13203;

    // 0x1409e1cb0: mov r9, rdx
    r9 = v21892;

    // 0x1409e1cb3: xor r9, rdi
    r9 = v21962;

    // 0x1409e1cba: mov rcx, r9
    rcx = v21973;

    // 0x1409e1cc1: mov r8, r9
    r8 = v21973;

    // 0x1409e1cdf: mov r11, rdx
    r11 = v21892;

    // 0x1409e1ce2: xor r11, r9
    r11 = v22020;

    // 0x1409e1ce9: mov rcx, r11
    rcx = v22031;

    // 0x1409e1cf0: mov rdi, r11
    rdi = v22031;

    // 0x1409e1cf7: shr rdi, cl
    rdi = v22046;

    // 0x1409e1d1b: xor rdx, r8
    rdx = v22087;

    // 0x1409e1d22: mov rcx, rdx
    rcx = v22096;

    // 0x1409e1d29: mov r9, rdx
    r9 = v22096;

    // 0x1409e1d30: shr r9, cl
    r9 = v22111;

    // 0x1409e1d40: or rcx, rbx
    rcx = v22062;

    // 0x1409e1d5e: or rdx, rcx
    rdx = v22134;

    // 0x1409e1d95: mov rdi, rax
    rdi = v22249;

    // 0x1409e1d98: xor rdi, rsi
    rdi = v22251;

    // 0x1409e1d9f: mov rcx, rdi
    rcx = v22262;

    // 0x1409e1da6: mov rdx, rdi
    rdx = v22262;

    // 0x1409e1dba: mov r9, rax
    r9 = v22249;

    // 0x1409e1dbd: xor r9, r8
    r9 = v22291;

    // 0x1409e1dc4: mov rcx, r9
    rcx = v22302;

    // 0x1409e1dcb: mov r11, r9
    r11 = v22302;

    // 0x1409e1dfd: mov r8, rax
    r8 = v22249;

    // 0x1409e1e00: xor r8, rsi
    r8 = v22369;

    // 0x1409e1e07: mov rcx, r8
    rcx = v22380;

    // 0x1409e1e0e: mov r9, r8
    r9 = v22380;

    // 0x1409e1e2f: or rsi, rdi
    rsi = v22362;

    // 0x1409e1e3c: xor rax, rdi
    rax = v22443;

    // 0x1409e1e43: mov rcx, rax
    rcx = v22452;

    // 0x1409e1e4a: mov r8, rax
    r8 = v22452;

    // 0x1409e1e6d: or rax, rsi
    rax = v22436;

    // 0x1409e1e7b: mov rax, qword ptr [rbp - 0x308]
    rax = v8285;

    // 0x1409e1e8b: mov rcx, qword ptr [rbp - 0x300]
    rcx = v8449;

    // 0x1409e1ea9: mov r8, rax
    r8 = v22580;

    // 0x1409e1eac: xor r8, rsi
    r8 = v22582;

    // 0x1409e1eb3: mov rcx, r8
    rcx = v22593;

    // 0x1409e1eba: mov rdi, r8
    rdi = v22593;

    // 0x1409e1ed8: mov r8, rax
    r8 = v22580;

    // 0x1409e1edb: xor r8, rsi
    r8 = v22641;

    // 0x1409e1ee2: mov rcx, r8
    rcx = v22652;

    // 0x1409e1ee9: mov rdx, r8
    rdx = v22652;

    // 0x1409e1f14: mov r8, rax
    r8 = v22580;

    // 0x1409e1f17: xor r8, rdi
    r8 = v22708;

    // 0x1409e1f1e: mov rcx, r8
    rcx = v22719;

    // 0x1409e1f25: mov r9, r8
    r9 = v22719;

    // 0x1409e1f50: xor rax, r8
    rax = v22775;

    // 0x1409e1f57: mov rcx, rax
    rcx = v22784;

    // 0x1409e1f5e: mov r9, rax
    r9 = v22784;

    // 0x1409e1f68: or rdi, rsi
    rdi = v22701;

    // 0x1409e1f84: or rax, rdi
    rax = v22813;

    // 0x1409e1f9b: mov r11, qword ptr [rbp - 0x360]
    r11 = v3151;

    // 0x1409e1faf: mov rdi, r11
    rdi = v22883;

    // 0x1409e1fb2: xor rdi, rsi
    rdi = v22890;

    // 0x1409e1fb9: mov rcx, rdi
    rcx = v22901;

    // 0x1409e1fc0: mov rax, rdi
    rax = v22901;

    // 0x1409e1fde: mov rsi, r11
    rsi = v22883;

    // 0x1409e1fe1: xor rsi, rdx
    rsi = v22949;

    // 0x1409e1fe8: mov rcx, rsi
    rcx = v22960;

    // 0x1409e1fef: mov rdi, rsi
    rdi = v22960;

    // 0x1409e201a: mov rdi, r11
    rdi = v22883;

    // 0x1409e201d: xor rdi, rsi
    rdi = v23016;

    // 0x1409e2024: mov rcx, rdi
    rcx = v23027;

    // 0x1409e202b: mov r8, rdi
    r8 = v23027;

    // 0x1409e2032: shr r8, cl
    r8 = v23042;

    // 0x1409e2056: mov r8, r11
    r8 = v22883;

    // 0x1409e2059: xor r8, rdi
    r8 = v23083;

    // 0x1409e2060: mov rcx, r8
    rcx = v23094;

    // 0x1409e2063: mov r11, r8
    r11 = v23094;

    // 0x1409e2071: or rsi, rdx
    rsi = v23009;

    // 0x1409e208d: or rcx, rsi
    rcx = v23123;

    // 0x1409e2095: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4139;

    // 0x1409e20a0: and r11, r9
    r11 = 0x0;

    // 0x1409e20a3: mov ebx, 0xff
    rbx = 0xff;

    // 0x1409e20b2: mov rdi, r11
    rdi = v23190;

    // 0x1409e20b5: xor rdi, rsi
    rdi = v23199;

    // 0x1409e20bc: mov rcx, rdi
    rcx = v23210;

    // 0x1409e20c3: mov rdx, rdi
    rdx = v23210;

    // 0x1409e20d1: or r12, rax
    r12 = 0xffffffffffffffff;

    // 0x1409e20e5: mov rdi, r11
    rdi = v23190;

    // 0x1409e20e8: xor rdi, rsi
    rdi = v23264;

    // 0x1409e20ef: mov rcx, rdi
    rcx = v23275;

    // 0x1409e20f6: mov rax, rdi
    rax = v23275;

    // 0x1409e2103: imul rax, rsi
    rax = 0xca0588c770b1a67d;

    // 0x1409e210a: movabs rdi, 0xd74ae23532314b37
    rdi = 0xd74ae23532314b37;

    // 0x1409e2114: mov r8, r11
    r8 = v23190;

    // 0x1409e2117: xor r8, rdi
    r8 = v23322;

    // 0x1409e211e: mov rcx, r8
    rcx = v23333;

    // 0x1409e2125: mov rsi, r8
    rsi = v23333;

    // 0x1409e2139: xor r9, rdx
    r9 = 0x0;

    // 0x1409e2143: xor rsi, rax
    rsi = 0xcf0397396aa1a45d;

    // 0x1409e2146: movabs rdx, 0x4dd5c6b9625d4cb3
    rdx = 0x4dd5c6b9625d4cb3;

    // 0x1409e2150: mov r8, r11
    r8 = v23190;

    // 0x1409e2153: xor r8, rdx
    r8 = v23389;

    // 0x1409e2156: imul r8, rdx
    r8 = 0xf3274f6fdd08c529;

    // 0x1409e215a: mov rcx, r8
    rcx = v23400;

    // 0x14042eea1: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x14042eea6;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t105;
    *(uint8_t*)0x7fff001fee4e = t106;
    *(uint8_t*)0x7fff001fee4d = t107;
    *(uint8_t*)0x7fff001fee4c = t108;
    *(uint8_t*)0x7fff001fee4b = t109;
    *(uint8_t*)0x7fff001fee4a = t110;
    *(uint8_t*)0x7fff001fee49 = t111;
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
    *(uint8_t*)0x7fff001fee77 = t112;
    *(uint8_t*)0x7fff001fee76 = t113;
    *(uint8_t*)0x7fff001fee75 = t114;
    *(uint8_t*)0x7fff001fee74 = t115;
    *(uint8_t*)0x7fff001fee73 = t116;
    *(uint8_t*)0x7fff001fee72 = t117;
    *(uint8_t*)0x7fff001fee71 = t118;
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
    *(uint8_t*)0x7fff001fee97 = t119;
    *(uint8_t*)0x7fff001fee96 = t120;
    *(uint8_t*)0x7fff001fee95 = t121;
    *(uint8_t*)0x7fff001fee94 = t122;
    *(uint8_t*)0x7fff001fee93 = t123;
    *(uint8_t*)0x7fff001fee92 = t124;
    *(uint8_t*)0x7fff001fee91 = t125;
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
    *(uint8_t*)0x7fff001feecf = t126;
    *(uint8_t*)0x7fff001feece = t127;
    *(uint8_t*)0x7fff001feecd = t128;
    *(uint8_t*)0x7fff001feecc = t129;
    *(uint8_t*)0x7fff001feecb = t130;
    *(uint8_t*)0x7fff001feeca = t131;
    *(uint8_t*)0x7fff001feec9 = t132;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t133;
    *(uint8_t*)0x7fff001fee26 = t134;
    *(uint8_t*)0x7fff001fee25 = t135;
    *(uint8_t*)0x7fff001fee24 = t136;
    *(uint8_t*)0x7fff001fee23 = t137;
    *(uint8_t*)0x7fff001fee22 = t138;
    *(uint8_t*)0x7fff001fee21 = t139;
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
    *(uint8_t*)0x7fff001fef2f = t140;
    *(uint8_t*)0x7fff001fef2e = t141;
    *(uint8_t*)0x7fff001fef2d = t142;
    *(uint8_t*)0x7fff001fef2c = t143;
    *(uint8_t*)0x7fff001fef2b = t144;
    *(uint8_t*)0x7fff001fef2a = t145;
    *(uint8_t*)0x7fff001fef29 = t146;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t147;
    *(uint8_t*)0x7fff001fef3e = t148;
    *(uint8_t*)0x7fff001fef3d = t149;
    *(uint8_t*)0x7fff001fef3c = t150;
    *(uint8_t*)0x7fff001fef3b = t151;
    *(uint8_t*)0x7fff001fef3a = t152;
    *(uint8_t*)0x7fff001fef39 = t153;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t154;
    *(uint8_t*)0x7fff001fef46 = t155;
    *(uint8_t*)0x7fff001fef45 = t156;
    *(uint8_t*)0x7fff001fef44 = t157;
    *(uint8_t*)0x7fff001fef43 = t158;
    *(uint8_t*)0x7fff001fef42 = t159;
    *(uint8_t*)0x7fff001fef41 = t160;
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
    *(uint8_t*)0x7fff001fef67 = t161;
    *(uint8_t*)0x7fff001fef66 = t162;
    *(uint8_t*)0x7fff001fef65 = t163;
    *(uint8_t*)0x7fff001fef64 = t164;
    *(uint8_t*)0x7fff001fef63 = t165;
    *(uint8_t*)0x7fff001fef62 = t166;
    *(uint8_t*)0x7fff001fef61 = t167;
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
    *(uint8_t*)0x7fff001fef97 = t168;
    *(uint8_t*)0x7fff001fef96 = t169;
    *(uint8_t*)0x7fff001fef95 = t170;
    *(uint8_t*)0x7fff001fef94 = t171;
    *(uint8_t*)0x7fff001fef93 = t172;
    *(uint8_t*)0x7fff001fef92 = t173;
    *(uint8_t*)0x7fff001fef91 = t174;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t175;
    *(uint8_t*)0x7fff001fef9e = t176;
    *(uint8_t*)0x7fff001fef9d = t177;
    *(uint8_t*)0x7fff001fef9c = t178;
    *(uint8_t*)0x7fff001fef9b = t179;
    *(uint8_t*)0x7fff001fef9a = t180;
    *(uint8_t*)0x7fff001fef99 = t181;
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
    *(uint8_t*)0x7fff001fefb7 = t182;
    *(uint8_t*)0x7fff001fefb6 = t183;
    *(uint8_t*)0x7fff001fefb5 = t184;
    *(uint8_t*)0x7fff001fefb4 = t185;
    *(uint8_t*)0x7fff001fefb3 = t186;
    *(uint8_t*)0x7fff001fefb2 = t187;
    *(uint8_t*)0x7fff001fefb1 = t188;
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

    // 0x14042eeb0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14270c4e0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9e;
    *(uint8_t*)0x7fff001fee46 = 0x56;
    *(uint8_t*)0x7fff001fee45 = 0x87;
    *(uint8_t*)0x7fff001fee44 = 0xa8;
    *(uint8_t*)0x7fff001fee43 = 0xe5;
    *(uint8_t*)0x7fff001fee42 = 0x4b;
    *(uint8_t*)0x7fff001fee41 = 0x39;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14270c4f1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xba;
    *(uint8_t*)0x7fff001fefde = 0x44;
    *(uint8_t*)0x7fff001fefdd = 0xba;
    *(uint8_t*)0x7fff001fefdc = 0x5;
    *(uint8_t*)0x7fff001fefdb = 0x4a;
    *(uint8_t*)0x7fff001fefda = 0xae;
    *(uint8_t*)0x7fff001fefd9 = 0x99;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409de35f: push rbp
    *(uint8_t*)0x7fff001fee37 = t161;
    *(uint8_t*)0x7fff001fee36 = t162;
    *(uint8_t*)0x7fff001fee35 = t163;
    *(uint8_t*)0x7fff001fee34 = t164;
    *(uint8_t*)0x7fff001fee33 = t165;
    *(uint8_t*)0x7fff001fee32 = t166;
    *(uint8_t*)0x7fff001fee31 = t167;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409de38b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd9117329f37fd4da;

    // 0x1409de392: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2820;

    // 0x1409de3a2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9acb33605bb2a616;

    // 0x1409de3a8: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2850;

    // 0x1409de3be: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9acb33605bb2a615;

    // 0x1409de407: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2902;

    // 0x1409de425: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2888;

    // 0x1409de42f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3007;

    // 0x1409de462: mov qword ptr [rbp - 0x390], rdi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v3059;

    // 0x1409de483: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v3106;

    // 0x1409de4a7: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v3151;

    // 0x1409de4bc: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3185;

    // 0x1409de4de: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v3228;

    // 0x1409de549: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x5b;
    *(uint8_t*)0x7fff001fed4e = 0x90;
    *(uint8_t*)0x7fff001fed4d = 0x1a;
    *(uint8_t*)0x7fff001fed4c = 0xb5;
    *(uint8_t*)0x7fff001fed4b = 0xe;
    *(uint8_t*)0x7fff001fed4a = 0x17;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v3357;

    // 0x1409de593: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3442;

    // 0x1409de5aa: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3462;

    // 0x1409de5be: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xba;
    *(uint8_t*)0x7fff001fee16 = 0x44;
    *(uint8_t*)0x7fff001fee15 = 0xba;
    *(uint8_t*)0x7fff001fee14 = 0x5;
    *(uint8_t*)0x7fff001fee13 = 0x4a;
    *(uint8_t*)0x7fff001fee12 = 0xae;
    *(uint8_t*)0x7fff001fee11 = 0x99;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1409de5c2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x40;
    *(uint8_t*)0x7fff001fed3e = 0x5b;
    *(uint8_t*)0x7fff001fed3d = 0x70;
    *(uint8_t*)0x7fff001fed3c = 0x61;
    *(uint64_t*)0x7fff001fed38 = v3485;

    // 0x1409de5d6: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v3516;

    // 0x1409de5e5: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = t189;
    *(uint8_t*)0x7fff001feb66 = t190;
    *(uint8_t*)0x7fff001feb65 = t191;
    *(uint8_t*)0x7fff001feb64 = t192;
    *(uint8_t*)0x7fff001feb63 = t193;
    *(uint8_t*)0x7fff001feb62 = t194;
    *(uint8_t*)0x7fff001feb61 = t195;
    *(uint64_t*)0x7fff001feb60 = v3537;

    // 0x1409de5f7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t196;
    *(uint8_t*)0x7fff001fed46 = t197;
    *(uint8_t*)0x7fff001fed45 = t198;
    *(uint8_t*)0x7fff001fed44 = t199;
    *(uint8_t*)0x7fff001fed43 = t200;
    *(uint8_t*)0x7fff001fed42 = t201;
    *(uint8_t*)0x7fff001fed41 = t202;
    *(uint64_t*)0x7fff001fed40 = v3558;

    // 0x1409de606: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t203;
    *(uint8_t*)0x7fff001fed26 = t204;
    *(uint8_t*)0x7fff001fed25 = t205;
    *(uint8_t*)0x7fff001fed24 = t206;
    *(uint8_t*)0x7fff001fed23 = t207;
    *(uint8_t*)0x7fff001fed22 = t208;
    *(uint8_t*)0x7fff001fed21 = t209;
    *(uint64_t*)0x7fff001fed20 = v3579;

    // 0x1409de610: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2863;

    // 0x1409de61f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t210;
    *(uint8_t*)0x7fff001fecc6 = t211;
    *(uint8_t*)0x7fff001fecc5 = t212;
    *(uint8_t*)0x7fff001fecc4 = t213;
    *(uint8_t*)0x7fff001fecc3 = t214;
    *(uint8_t*)0x7fff001fecc2 = t215;
    *(uint8_t*)0x7fff001fecc1 = t216;
    *(uint64_t*)0x7fff001fecc0 = v3619;

    // 0x1409de633: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3640;

    // 0x1409de644: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3660;

    // 0x1409de658: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3681;

    // 0x1409de667: mov qword ptr [rbp - 0x368], r11
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v3702;

    // 0x1409de67b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de693: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v3391;

    // 0x1409de6c2: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x9e;
    *(uint8_t*)0x7fff001fec76 = 0x56;
    *(uint8_t*)0x7fff001fec75 = 0x87;
    *(uint8_t*)0x7fff001fec74 = 0xa8;
    *(uint8_t*)0x7fff001fec73 = 0xe5;
    *(uint8_t*)0x7fff001fec72 = 0x4b;
    *(uint8_t*)0x7fff001fec71 = 0x39;
    *(uint64_t*)0x7fff001fec70 = v3796;

    // 0x1409de6ce: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3809;

    // 0x1409de6d7: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = t217;
    *(uint8_t*)0x7fff001feade = t218;
    *(uint8_t*)0x7fff001feadd = t219;
    *(uint8_t*)0x7fff001feadc = t220;
    *(uint8_t*)0x7fff001feadb = t221;
    *(uint8_t*)0x7fff001feada = t222;
    *(uint8_t*)0x7fff001fead9 = t223;
    *(uint64_t*)0x7fff001fead8 = v3822;

    // 0x1409de6e3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3835;

    // 0x1409de6f7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t224;
    *(uint8_t*)0x7fff001fee0e = t225;
    *(uint8_t*)0x7fff001fee0d = t226;
    *(uint8_t*)0x7fff001fee0c = t227;
    *(uint8_t*)0x7fff001fee0b = t228;
    *(uint8_t*)0x7fff001fee0a = t229;
    *(uint8_t*)0x7fff001fee09 = t230;
    *(uint64_t*)0x7fff001fee08 = v3850;

    // 0x1409de703: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3863;

    // 0x1409de712: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3876;

    // 0x1409de71e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t231;
    *(uint8_t*)0x7fff001fedb6 = t232;
    *(uint8_t*)0x7fff001fedb5 = t233;
    *(uint8_t*)0x7fff001fedb4 = t234;
    *(uint8_t*)0x7fff001fedb3 = t235;
    *(uint8_t*)0x7fff001fedb2 = t236;
    *(uint8_t*)0x7fff001fedb1 = t237;
    *(uint64_t*)0x7fff001fedb0 = v3889;

    // 0x1409de72a: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v3902;

    // 0x1409de739: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v3915;

    // 0x1409de748: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t238;
    *(uint8_t*)0x7fff001fecbe = t239;
    *(uint8_t*)0x7fff001fecbd = t240;
    *(uint8_t*)0x7fff001fecbc = t241;
    *(uint8_t*)0x7fff001fecbb = t242;
    *(uint8_t*)0x7fff001fecba = t243;
    *(uint8_t*)0x7fff001fecb9 = t244;
    *(uint64_t*)0x7fff001fecb8 = v3928;

    // 0x1409de757: mov qword ptr [rbp - 0x3c0], rcx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v3941;

    // 0x1409de766: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v3954;

    // 0x1409de787: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v3383;

    // 0x1409de798: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de79f: mov byte ptr [rbp - 7], r8b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1409de7cc: mov qword ptr [rbp - 0x3a8], r12
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x7f;
    *(uint8_t*)0x7fff001fea8c = 0xff;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x1f;
    *(uint8_t*)0x7fff001fea89 = 0xee;
    *(uint64_t*)0x7fff001fea88 = v2673;

    // 0x1409de7e6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de7ec: mov byte ptr [rbp - 6], dl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1409de7f6: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v4110;

    // 0x1409de80b: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v4132;

    // 0x1409de820: mov qword ptr [rbp - 0x378], r9
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v4130;

    // 0x1409de82e: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v4190;

    // 0x1409de848: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4233;

    // 0x1409de8b0: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4379;

    // 0x1409de8b7: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de8be: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de8d4: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v4442;

    // 0x1409de8f4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4278;

    // 0x1409de906: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de90c: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de91a: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de933: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4604;

    // 0x1409de989: mov dword ptr [rbp - 0x138], edx
    *(uint32_t*)0x7fff001fecf8 = 0x4aae0000;

    // 0x1409de992: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4293;

    // 0x1409de9aa: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de9ba: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v4795;

    // 0x1409de9e5: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409de9fd: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dea12: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v4909;

    // 0x1409dea69: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dea72: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v5040;

    // 0x1409dea79: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dea8c: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v5094;

    // 0x1409deab7: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409deac8: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dead0: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409deaeb: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v5260;

    // 0x1409deb36: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4139;

    // 0x1409deb4b: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409deb55: mov qword ptr [rbp - 0x328], r8
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v5399;

    // 0x1409deb5c: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409deb73: mov qword ptr [rbp - 0x320], r14
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v5453;

    // 0x1409deba2: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409debb2: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409debb7: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409debce: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v5604;

    // 0x1409dec51: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dec57: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1409dec64: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5633;

    // 0x1409dec93: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xe4;
    *(uint8_t*)0x7fff001fed76 = 0x71;
    *(uint8_t*)0x7fff001fed75 = 0x15;
    *(uint8_t*)0x7fff001fed74 = 0xc9;
    *(uint8_t*)0x7fff001fed73 = 0xc;
    *(uint8_t*)0x7fff001fed72 = 0xca;
    *(uint8_t*)0x7fff001fed71 = 0x7b;
    *(uint64_t*)0x7fff001fed70 = v5749;

    // 0x1409deca4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409decaa: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1409dece6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409decec: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1409ded25: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ded2e: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ded5d: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ded64: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ded72: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dedc3: mov dword ptr [rbp - 0x100], esi
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1409dedd0: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6316;

    // 0x1409dedeb: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dedf8: mov dword ptr [rbp - 0x198], edi
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1409dee1c: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dee22: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dee31: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1409dee74: mov dword ptr [rbp - 0x1b4], edi
    *(uint8_t*)0x7fff001fec7f = 0x38;
    *(uint8_t*)0x7fff001fec7e = 0xfa;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x38fa0000;

    // 0x1409dee8c: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dee9b: mov dword ptr [rbp - 0x1b0], edi
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1409deec0: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409deec5: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409deed5: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x1409def1b: mov qword ptr [rbp - 0x2f0], rdi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v6854;

    // 0x1409def34: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409def41: mov dword ptr [rbp - 0x1a8], edi
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1409def66: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409def6c: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409def7b: mov dword ptr [rbp - 0x1a4], eax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1409defc2: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409defcc: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v7147;

    // 0x1409defd3: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409defe7: mov qword ptr [rbp - 0x2e0], rsi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v7201;

    // 0x1409df017: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df01e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df029: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df040: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v7365;

    // 0x1409df095: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1409df09e: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df0a7: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v7502;

    // 0x1409df0ae: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df0c2: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v7556;

    // 0x1409df0ee: mov dword ptr [rbp - 0x54], r15d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1409df0ff: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df106: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df111: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df128: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v7738;

    // 0x1409df183: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df18d: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v7869;

    // 0x1409df194: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df1a8: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v7923;

    // 0x1409df1db: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df1e2: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df1ed: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df204: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8089;

    // 0x1409df26b: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v8222;

    // 0x1409df272: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df279: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df28a: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v8285;

    // 0x1409df2b3: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df2c2: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df2c9: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df2e0: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v8449;

    // 0x1409df353: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v8583;

    // 0x1409df367: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df36d: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1409df3aa: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df3b0: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df3d9: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df3eb: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df3f4: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df438: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v8982;

    // 0x1409df450: mov dword ptr [rbp - 0x190], ecx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1409df456: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df45d: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df47b: mov dword ptr [rbp - 0x18c], esi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1409df498: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df4a7: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df4b1: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df4d2: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1409df51c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df527: mov dword ptr [rbp - 0x184], ecx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x1409df52d: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df549: mov dword ptr [rbp - 0x180], r12d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1409df56a: cmp dil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df571: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df57f: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df5a0: mov dword ptr [rbp - 0x17c], eax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x1409df5e0: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1409df5f9: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df610: mov dword ptr [rbp - 0x19c], r8d
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1409df62c: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df632: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df64f: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1409df68d: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v9962;

    // 0x1409df694: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df69a: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df6bb: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10034;

    // 0x1409df6e0: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df6e7: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df6f2: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df71a: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10200;

    // 0x1409df763: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v10301;

    // 0x1409df76a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df76f: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df795: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v10375;

    // 0x1409df7ac: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df7b1: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df7bc: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df7e7: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v10515;

    // 0x1409df838: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v10628;

    // 0x1409df83f: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df846: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df868: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10700;

    // 0x1409df88e: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df895: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df8a1: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df8bc: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10857;

    // 0x1409df91a: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v10979;

    // 0x1409df921: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df928: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df94a: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11051;

    // 0x1409df96a: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df971: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df97d: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409df9a5: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v11213;

    // 0x1409dfa1b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dfa21: mov byte ptr [rbp - 0x54], dl
    *(uint8_t*)0x7fff001feddc = 0x0;

    // 0x1409dfa64: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dfa6a: mov byte ptr [rbp - 0x58], bl
    *(uint8_t*)0x7fff001fedd8 = 0x0;

    // 0x1409dfaa6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v11349;

    // 0x1409dfab4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dfaf6: movups xmmword ptr [rcx + r9], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x1409dfb0f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dfb58: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dfb6b: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v11740;

    // 0x1409dfbc5: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x64;
    *(uint8_t*)0x7fff001fec36 = 0xd0;
    *(uint8_t*)0x7fff001fec35 = 0x37;
    *(uint8_t*)0x7fff001fec34 = 0x9a;
    *(uint8_t*)0x7fff001fec33 = 0x77;
    *(uint8_t*)0x7fff001fec32 = 0x29;
    *(uint8_t*)0x7fff001fec31 = 0x6a;
    *(uint64_t*)0x7fff001fec30 = v11830;

    // 0x1409dfbe3: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v11850;

    // 0x1409dfbfb: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xf0;
    *(uint64_t*)0x7fff001fec28 = v11881;

    // 0x1409dfc28: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x60;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x4;
    *(uint64_t*)0x7fff001ff0e0 = v11940;

    // 0x1409dfcfc: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12085;

    // 0x1409dfd18: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0xc0;
    *(uint8_t*)0x7fff001febf6 = 0x14;
    *(uint8_t*)0x7fff001febf5 = 0x85;
    *(uint8_t*)0x7fff001febf4 = 0xc3;
    *(uint8_t*)0x7fff001febf3 = 0xb2;
    *(uint8_t*)0x7fff001febf2 = 0x2a;
    *(uint8_t*)0x7fff001febf1 = 0x22;
    *(uint64_t*)0x7fff001febf0 = v12214;

    // 0x1409dfd44: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v12257;

    // 0x1409dfd50: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v12278;

    // 0x1409dfd5b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t245;

    // 0x1409dfd5e: adc edx, 0
    *(bytes<0>*)<sym> = t246;

    // 0x1409dfd68: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t247;
    *(uint8_t*)0x7fff001fedb6 = t248;
    *(uint8_t*)0x7fff001fedb5 = t249;
    *(uint8_t*)0x7fff001fedb4 = t250;
    *(uint8_t*)0x7fff001fedb3 = t251;
    *(uint8_t*)0x7fff001fedb2 = t252;
    *(uint8_t*)0x7fff001fedb1 = t253;
    *(uint64_t*)0x7fff001fedb0 = v12324;

    // 0x1409dfdc9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12432;

    // 0x1409dfe80: mov qword ptr [rbp - 0x2b8], r9
    *(uint8_t*)0x7fff001feb7f = t254;
    *(uint8_t*)0x7fff001feb7e = t255;
    *(uint8_t*)0x7fff001feb7d = t256;
    *(uint8_t*)0x7fff001feb7c = t257;
    *(uint8_t*)0x7fff001feb7b = t258;
    *(uint8_t*)0x7fff001feb7a = t259;
    *(uint8_t*)0x7fff001feb79 = t260;
    *(uint64_t*)0x7fff001feb78 = v12642;

    // 0x1409dfe99: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12675;

    // 0x1409dfeb8: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x2a;
    *(uint8_t*)0x7fff001fec46 = 0xdf;
    *(uint8_t*)0x7fff001fec45 = 0xeb;
    *(uint8_t*)0x7fff001fec44 = 0xdc;
    *(uint8_t*)0x7fff001fec43 = 0x11;
    *(uint8_t*)0x7fff001fec42 = 0xbc;
    *(uint8_t*)0x7fff001fec41 = 0xf;
    *(uint64_t*)0x7fff001fec40 = v12701;

    // 0x1409dfecc: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x40;
    *(uint8_t*)0x7fff001fec3a = 0x1a;
    *(uint8_t*)0x7fff001fec39 = 0x75;
    *(uint64_t*)0x7fff001fec38 = v12722;

    // 0x1409dfee3: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x1;
    *(uint8_t*)0x7fff001feb73 = 0x40;
    *(uint8_t*)0x7fff001feb72 = 0x1a;
    *(uint8_t*)0x7fff001feb71 = 0x75;
    *(uint64_t*)0x7fff001feb70 = v12757;

    // 0x1409dff25: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x60;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x4;
    *(uint64_t*)0x7fff001ff030 = v12834;

    // 0x1409dff3d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409dff4d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12879;

    // 0x1409dffd1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x49;
    *(uint8_t*)0x7fff001fee26 = 0x16;
    *(uint8_t*)0x7fff001fee25 = 0xeb;
    *(uint8_t*)0x7fff001fee24 = 0x14;
    *(uint8_t*)0x7fff001fee23 = 0x95;
    *(uint8_t*)0x7fff001fee22 = 0x7d;
    *(uint8_t*)0x7fff001fee21 = 0xeb;
    *(uint64_t*)0x7fff001fee20 = v13033;

    // 0x1409e0070: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x10;
    *(uint8_t*)0x7fff001fed61 = 0xaa;
    *(uint64_t*)0x7fff001fed60 = v13203;

    // 0x1409e0128: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t261;
    *(uint8_t*)0x7fff001fecde = t262;
    *(uint8_t*)0x7fff001fecdd = t263;
    *(uint8_t*)0x7fff001fecdc = t264;
    *(uint8_t*)0x7fff001fecdb = t265;
    *(uint8_t*)0x7fff001fecda = t266;
    *(uint8_t*)0x7fff001fecd9 = t267;
    *(uint64_t*)0x7fff001fecd8 = v13420;

    // 0x1409e0182: cmp rsi, rcx
    *(bytes<0>*)<sym> = t268;

    // 0x1409e01be: and r8d, r12d
    *(bytes<0>*)<sym> = t269;

    // 0x1409e01c1: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t270;
    *(uint8_t*)0x7fff001fedf6 = t271;
    *(uint8_t*)0x7fff001fedf5 = t272;
    *(uint8_t*)0x7fff001fedf4 = t273;
    *(uint8_t*)0x7fff001fedf3 = t274;
    *(uint8_t*)0x7fff001fedf2 = t275;
    *(uint8_t*)0x7fff001fedf1 = t276;
    *(uint64_t*)0x7fff001fedf0 = v13588;

    // 0x1409e01cf: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xbf;
    *(uint8_t*)0x7fff001fedae = 0x4;
    *(uint8_t*)0x7fff001fedad = 0x58;
    *(uint8_t*)0x7fff001fedac = 0x49;
    *(uint8_t*)0x7fff001fedab = 0x9d;
    *(uint8_t*)0x7fff001fedaa = 0x66;
    *(uint8_t*)0x7fff001feda9 = 0xe;
    *(uint64_t*)0x7fff001feda8 = v13617;

    // 0x1409e0355: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14083;

    // 0x1409e0370: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x29;
    *(uint8_t*)0x7fff001fec4e = 0x65;
    *(uint8_t*)0x7fff001fec4d = 0x63;
    *(uint8_t*)0x7fff001fec4c = 0x83;
    *(uint8_t*)0x7fff001fec4b = 0x2b;
    *(uint8_t*)0x7fff001fec4a = 0xb6;
    *(uint8_t*)0x7fff001fec49 = 0x44;
    *(uint64_t*)0x7fff001fec48 = v14109;

    // 0x1409e037b: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1409e03bd: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0xe;
    *(uint8_t*)0x7fff001fec56 = 0x38;
    *(uint8_t*)0x7fff001fec55 = 0x2c;
    *(uint8_t*)0x7fff001fec54 = 0x7d;
    *(uint8_t*)0x7fff001fec53 = 0x17;
    *(uint8_t*)0x7fff001fec52 = 0x29;
    *(uint8_t*)0x7fff001fec51 = 0x4a;
    *(uint64_t*)0x7fff001fec50 = v14200;

    // 0x1409e03ca: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14218;

    // 0x1409e03de: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13543;

    // 0x1409e041c: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0xa8;
    *(uint8_t*)0x7fff001fec5e = 0x9b;
    *(uint8_t*)0x7fff001fec5d = 0x32;
    *(uint8_t*)0x7fff001fec5c = 0xde;
    *(uint8_t*)0x7fff001fec5b = 0xfb;
    *(uint8_t*)0x7fff001fec5a = 0xd7;
    *(uint8_t*)0x7fff001fec59 = 0xe2;
    *(uint64_t*)0x7fff001fec58 = v14329;

    // 0x1409e0453: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x39;
    *(uint8_t*)0x7fff001fed0e = 0x54;
    *(uint8_t*)0x7fff001fed0d = 0x3e;
    *(uint8_t*)0x7fff001fed0c = 0xf2;
    *(uint8_t*)0x7fff001fed0b = 0xb3;
    *(uint8_t*)0x7fff001fed0a = 0xc1;
    *(uint8_t*)0x7fff001fed09 = 0xc1;
    *(uint64_t*)0x7fff001fed08 = v14398;

    // 0x1409e0476: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14446;

    // 0x1409e048d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14485;

    // 0x1409e0530: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa463b6199def8bd8;

    // 0x1409e0577: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1bff60dd77a39009;

    // 0x1409e05bc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf2e6949cb1d9da69;

    // 0x1409e0637: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t277;
    *(uint8_t*)0x7fff001fed16 = t278;
    *(uint8_t*)0x7fff001fed15 = t279;
    *(uint8_t*)0x7fff001fed14 = t280;
    *(uint8_t*)0x7fff001fed13 = t281;
    *(uint8_t*)0x7fff001fed12 = t282;
    *(uint8_t*)0x7fff001fed11 = t283;
    *(uint64_t*)0x7fff001fed10 = v14975;

    // 0x1409e064c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t284;
    *(uint8_t*)0x7fff001fedf6 = t285;
    *(uint8_t*)0x7fff001fedf5 = t286;
    *(uint8_t*)0x7fff001fedf4 = t287;
    *(uint8_t*)0x7fff001fedf3 = t288;
    *(uint8_t*)0x7fff001fedf2 = t289;
    *(uint8_t*)0x7fff001fedf1 = t290;
    *(uint64_t*)0x7fff001fedf0 = v14996;

    // 0x1409e067a: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v15026;

    // 0x1409e06ca: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14651;

    // 0x1409e06df: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14964;

    // 0x1409e06e6: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t291;
    *(uint8_t*)0x7fff001fed1e = t292;
    *(uint8_t*)0x7fff001fed1d = t293;
    *(uint8_t*)0x7fff001fed1c = t294;
    *(uint8_t*)0x7fff001fed1b = t295;
    *(uint8_t*)0x7fff001fed1a = t296;
    *(uint8_t*)0x7fff001fed19 = t297;
    *(uint64_t*)0x7fff001fed18 = v15200;

    // 0x1409e0735: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t298;
    *(uint8_t*)0x7fff001fed26 = t299;
    *(uint8_t*)0x7fff001fed25 = t300;
    *(uint8_t*)0x7fff001fed24 = t301;
    *(uint8_t*)0x7fff001fed23 = t302;
    *(uint8_t*)0x7fff001fed22 = t303;
    *(uint8_t*)0x7fff001fed21 = t304;
    *(uint64_t*)0x7fff001fed20 = v15311;

    // 0x1409e0780: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v15392;

    // 0x1409e07aa: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x1a;
    *(uint8_t*)0x7fff001fed29 = 0x75;
    *(uint64_t*)0x7fff001fed28 = v15435;

    // 0x1409e07cc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15490;

    // 0x1409e0f42: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x1409e1042: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1409e11d8: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v18556;

    // 0x1409e12a7: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1409e13c5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19160;

    // 0x1409e14e1: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v19517;

    // 0x1409e1605: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19871;

    // 0x1409e1722: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20219;

    // 0x1409e183f: mov dword ptr [rbp - 0x150], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x1409e1960: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x1409e1a43: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21202;

    // 0x1409e1a76: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21271;

    // 0x1409e1a8e: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x1;
    *(uint8_t*)0x7fff001ff023 = 0x40;
    *(uint8_t*)0x7fff001ff022 = 0x1a;
    *(uint8_t*)0x7fff001ff021 = 0x75;
    *(uint64_t*)0x7fff001ff020 = v21307;

    // 0x1409e1a9d: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0xff;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v21328;

    // 0x1409e1aa7: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v21347;

    // 0x1409e1b31: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t305;
    *(uint8_t*)0x7fff001fecbe = t306;
    *(uint8_t*)0x7fff001fecbd = t307;
    *(uint8_t*)0x7fff001fecbc = t308;
    *(uint8_t*)0x7fff001fecbb = t309;
    *(uint8_t*)0x7fff001fecba = t310;
    *(uint8_t*)0x7fff001fecb9 = t311;
    *(uint64_t*)0x7fff001fecb8 = v21525;

    // 0x1409e1c9b: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
    *(uint64_t*)0x7fff001ff008 = v21938;
```
