# Devirtualized pseudocode — chain driver_1403d8031

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d8031` |
| seed | `0xf62ae3a768d46960` |
| insns_emulated | `3192` |
| expected_insns | `726` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cedba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 731 |
| raw mem_writes | 5750 |
| stmts after lifting | 1821 |
| constant-only writes before fold | 1072 |
| constant-only writes after fold  | 1072 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 542 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.83 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cedbc
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2929)
    t2 = zext<?>(v2932)
    t3 = (v2903 * v2933)
    t4 = (v2921 + v2940)
    t5 = (v2975 * v2933)
    t6 = (v2993 + v3001)
    t7 = (v3036 * v2933)
    t8 = (v3054 + v3062)
    t9 = (v3170 * v2933)
   t10 = (v3188 + v3196)
   t11 = (v3239 * v2933)
   t12 = (v3261 + v3269)
   t13 = (v3273 - v3281)
   t14 = (v3293 + v3285)
   t15 = (v3346 * v2933)
   t16 = (v3373 + v3381)
   t17 = (v3412 * v2933)
   t18 = (v3453 + v3449)
   t19 = (v3461 - v3469)
   t20 = (v3481 + v3473)
   t21 = (v3491 + v3469)
   t22 = (v3542 * v2933)
   t23 = (v3569 + v3588)
   t24 = (v3619 * v2933)
   t25 = (v3631 + v3627)
   t26 = (v3639 - v3647)
   t27 = (v3659 + v3651)
   t28 = (v3671 + v3647)
   t29 = (v3281 + v4309)
   t30 = concat(0x0, (0x1 & v3585))
   t31 = zext<?>(v4639)
   t32 = (v4630 * v4640)
   t33 = (v4847 - v4657)
   t34 = (v4876 + v4855)
   t35 = (v4466 + v5086)
   t36 = (v5101 - v5099)
   t37 = (v5307 - v4657)
   t38 = (v5339 + v5331)
   t39 = (v5391 - v5383)
   t40 = (v5401 + v5086)
   t41 = (v5433 + v5425)
   t42 = (v5491 * v5474)
   t43 = -(v5493)
   t44 = (v5474 - v5493)
   t45 = (v5646 - v5648)
   t46 = (v5665 + v5648)
   t47 = -(v5919)
   t48 = (v5931 + v5919)
   t49 = (v5943 - v5935)
   t50 = (v5484 * v5945)
   t51 = -(v5935)
   t52 = (v5935 + v5953)
   t53 = (v5959 - v5953)
   t54 = (v5945 - v5953)
   t55 = (v6040 * v6042)
   t56 = (v6038 - v6044)
   t57 = (v6066 + v6058)
   t58 = (v6068 + v5298)
   t59 = (v6090 + v6036)
   t60 = (v6114 + v6106)
   t61 = (v6206 * v6042)
   t62 = (v6196 - v6208)
   t63 = (v6220 + v6212)
   t64 = (v6242 + v6234)
   t65 = (v6264 + v6256)
   t66 = (v6278 + v6204)
   t67 = (v6306 + v6208)
   t68 = (v6354 + v6346)
   t69 = (v6356 + v5462)
   t70 = (v6526 * v6524)
   t71 = (v6532 >> 0x20)
   t72 = (v6541 >> 0x3c)
   t73 = (v6534 >> (zext<64>(extract<7:0>(v6543)) & 0x3f))
   t74 = (v6550 ^ v6528)
   t75 = (v6557 * v6524)
   t76 = (v6564 ^ v6522)
   t77 = (v6575 * v6568)
   t78 = (v6581 ^ v6522)
   t79 = (v6583 ^ v6577)
   t80 = (v6597 * v6568)
   t81 = (v6603 ^ v6599)
   t82 = (v6612 * v6568)
   t83 = (v6618 - v6614)
   t84 = extract<63:56>(v2048)
   t85 = extract<55:48>(v2048)
   t86 = extract<47:40>(v2048)
   t87 = extract<39:32>(v2048)
   t88 = extract<31:24>(v2048)
   t89 = extract<23:16>(v2048)
   t90 = extract<15:8>(v2048)
   t91 = extract<63:56>(v2050)
   t92 = extract<55:48>(v2050)
   t93 = extract<47:40>(v2050)
   t94 = extract<39:32>(v2050)
   t95 = extract<31:24>(v2050)
   t96 = extract<23:16>(v2050)
   t97 = extract<15:8>(v2050)
   t98 = extract<63:56>(v2054)
   t99 = extract<55:48>(v2054)
  t100 = extract<47:40>(v2054)
  t101 = extract<39:32>(v2054)
  t102 = extract<31:24>(v2054)
  t103 = extract<23:16>(v2054)
  t104 = extract<15:8>(v2054)
  t105 = extract<63:56>(v2058)
  t106 = extract<55:48>(v2058)
  t107 = extract<47:40>(v2058)
  t108 = extract<39:32>(v2058)
  t109 = extract<31:24>(v2058)
  t110 = extract<23:16>(v2058)
  t111 = extract<15:8>(v2058)
  t112 = extract<63:56>(v2056)
  t113 = extract<55:48>(v2056)
  t114 = extract<47:40>(v2056)
  t115 = extract<39:32>(v2056)
  t116 = extract<31:24>(v2056)
  t117 = extract<23:16>(v2056)
  t118 = extract<15:8>(v2056)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2053)
  t127 = extract<55:48>(v2053)
  t128 = extract<47:40>(v2053)
  t129 = extract<39:32>(v2053)
  t130 = extract<31:24>(v2053)
  t131 = extract<23:16>(v2053)
  t132 = extract<15:8>(v2053)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2057)
  t141 = extract<55:48>(v2057)
  t142 = extract<47:40>(v2057)
  t143 = extract<39:32>(v2057)
  t144 = extract<31:24>(v2057)
  t145 = extract<23:16>(v2057)
  t146 = extract<15:8>(v2057)
  t147 = extract<63:56>(v2403)
  t148 = extract<55:48>(v2403)
  t149 = extract<47:40>(v2403)
  t150 = extract<39:32>(v2403)
  t151 = extract<31:24>(v2403)
  t152 = extract<23:16>(v2403)
  t153 = extract<15:8>(v2403)
  t154 = extract<63:56>(v2059)
  t155 = extract<55:48>(v2059)
  t156 = extract<47:40>(v2059)
  t157 = extract<39:32>(v2059)
  t158 = extract<31:24>(v2059)
  t159 = extract<23:16>(v2059)
  t160 = extract<15:8>(v2059)
  t161 = extract<63:56>(v2049)
  t162 = extract<55:48>(v2049)
  t163 = extract<47:40>(v2049)
  t164 = extract<39:32>(v2049)
  t165 = extract<31:24>(v2049)
  t166 = extract<23:16>(v2049)
  t167 = extract<15:8>(v2049)
  t168 = extract<63:56>(v2794)
  t169 = extract<55:48>(v2794)
  t170 = extract<47:40>(v2794)
  t171 = extract<39:32>(v2794)
  t172 = extract<31:24>(v2794)
  t173 = extract<23:16>(v2794)
  t174 = extract<15:8>(v2794)
  t175 = extract<31:0>(v2794)
  t176 = (v2929 >> 0x1f)
  t177 = extract<63:56>(v3295)
  t178 = extract<55:48>(v3295)
  t179 = extract<47:40>(v3295)
  t180 = extract<39:32>(v3295)
  t181 = extract<31:24>(v3295)
  t182 = extract<23:16>(v3295)
  t183 = extract<15:8>(v3295)
  t184 = extract<63:56>(v2933)
  t185 = extract<55:48>(v2933)
  t186 = extract<47:40>(v2933)
  t187 = extract<39:32>(v2933)
  t188 = extract<31:24>(v2932)
  t189 = extract<23:16>(v2932)
  t190 = extract<15:8>(v2932)
  t191 = extract<63:56>(v3691)
  t192 = extract<55:48>(v3691)
  t193 = extract<47:40>(v3691)
  t194 = extract<39:32>(v3691)
  t195 = extract<31:24>(v3691)
  t196 = extract<23:16>(v3691)
  t197 = extract<15:8>(v3691)
  t198 = extract<63:56>(v4231)
  t199 = extract<55:48>(v4231)
  t200 = extract<47:40>(v4231)
  t201 = extract<39:32>(v4231)
  t202 = extract<31:24>(v4231)
  t203 = extract<23:16>(v4231)
  t204 = extract<15:8>(v4231)
  t205 = extract<63:56>(v4244)
  t206 = extract<55:48>(v4244)
  t207 = extract<47:40>(v4244)
  t208 = extract<39:32>(v4244)
  t209 = extract<31:24>(v4244)
  t210 = extract<23:16>(v4244)
  t211 = extract<15:8>(v4244)
  t212 = extract<63:56>(v4257)
  t213 = extract<55:48>(v4257)
  t214 = extract<47:40>(v4257)
  t215 = extract<39:32>(v4257)
  t216 = extract<31:24>(v4257)
  t217 = extract<23:16>(v4257)
  t218 = extract<15:8>(v4257)
  t219 = extract<63:56>(v4270)
  t220 = extract<55:48>(v4270)
  t221 = extract<47:40>(v4270)
  t222 = extract<39:32>(v4270)
  t223 = extract<31:24>(v4270)
  t224 = extract<23:16>(v4270)
  t225 = extract<15:8>(v4270)
  t226 = extract<63:56>(v4283)
  t227 = extract<55:48>(v4283)
  t228 = extract<47:40>(v4283)
  t229 = extract<39:32>(v4283)
  t230 = extract<31:24>(v4283)
  t231 = extract<23:16>(v4283)
  t232 = extract<15:8>(v4283)
  t233 = extract<63:56>(v4296)
  t234 = extract<55:48>(v4296)
  t235 = extract<47:40>(v4296)
  t236 = extract<39:32>(v4296)
  t237 = extract<31:24>(v4296)
  t238 = extract<23:16>(v4296)
  t239 = extract<15:8>(v4296)
  t240 = (0x1 & v3585)
  t241 = zext<?>(v4638)
  t242 = extract<63:56>(v4640)
  t243 = extract<55:48>(v4640)
  t244 = extract<47:40>(v4640)
  t245 = extract<39:32>(v4640)
  t246 = extract<31:24>(v4639)
  t247 = extract<23:16>(v4639)
  t248 = extract<15:8>(v4639)
  t249 = extract<63:56>(v4657)
  t250 = extract<55:48>(v4657)
  t251 = extract<47:40>(v4657)
  t252 = extract<39:32>(v4657)
  t253 = extract<31:24>(v4657)
  t254 = extract<23:16>(v4657)
  t255 = extract<15:8>(v4657)
  t256 = extract<63:56>(v5086)
  t257 = extract<55:48>(v5086)
  t258 = extract<47:40>(v5086)
  t259 = extract<39:32>(v5086)
  t260 = extract<31:24>(v5086)
  t261 = extract<23:16>(v5086)
  t262 = extract<15:8>(v5086)
  t263 = extract<63:56>(v5462)
  t264 = extract<55:48>(v5462)
  t265 = extract<47:40>(v5462)
  t266 = extract<39:32>(v5462)
  t267 = extract<31:24>(v5462)
  t268 = extract<23:16>(v5462)
  t269 = extract<15:8>(v5462)
  t270 = extract<63:56>(v5594)
  t271 = extract<55:48>(v5594)
  t272 = extract<47:40>(v5594)
  t273 = extract<39:32>(v5594)
  t274 = extract<31:24>(v5594)
  t275 = extract<23:16>(v5594)
  t276 = extract<15:8>(v5594)
  t277 = extract<63:56>(v5669)
  t278 = extract<55:48>(v5669)
  t279 = extract<47:40>(v5669)
  t280 = extract<39:32>(v5669)
  t281 = extract<31:24>(v5669)
  t282 = extract<23:16>(v5669)
  t283 = extract<15:8>(v5669)
  t284 = extract<63:56>(v5803)
  t285 = extract<55:48>(v5803)
  t286 = extract<47:40>(v5803)
  t287 = extract<39:32>(v5803)
  t288 = extract<31:24>(v5803)
  t289 = extract<23:16>(v5803)
  t290 = extract<15:8>(v5803)
  t291 = extract<63:56>(v5900)
  t292 = extract<55:48>(v5900)
  t293 = extract<47:40>(v5900)
  t294 = extract<39:32>(v5900)
  t295 = extract<31:24>(v5900)
  t296 = extract<23:16>(v5900)
  t297 = extract<15:8>(v5900)
  t298 = extract<63:56>(v6017)
  t299 = extract<55:48>(v6017)
  t300 = extract<47:40>(v6017)
  t301 = extract<39:32>(v6017)
  t302 = extract<31:24>(v6017)
  t303 = extract<23:16>(v6017)
  t304 = extract<15:8>(v6017)
  t305 = extract<63:56>(v6130)
  t306 = extract<55:48>(v6130)
  t307 = extract<47:40>(v6130)
  t308 = extract<39:32>(v6130)
  t309 = extract<31:24>(v6130)
  t310 = extract<23:16>(v6130)
  t311 = extract<15:8>(v6130)
  t312 = extract<63:56>(v6418)
  t313 = extract<55:48>(v6418)
  t314 = extract<47:40>(v6418)
  t315 = extract<39:32>(v6418)
  t316 = extract<31:24>(v6418)
  t317 = extract<23:16>(v6418)
  t318 = extract<15:8>(v6418)
  t319 = extract<63:56>(v6450)
  t320 = extract<55:48>(v6450)
  t321 = extract<47:40>(v6450)
  t322 = extract<39:32>(v6450)
  t323 = extract<31:24>(v6450)
  t324 = extract<23:16>(v6450)
  t325 = extract<15:8>(v6450)
  t326 = extract<63:56>(v6448)
  t327 = extract<55:48>(v6448)
  t328 = extract<47:40>(v6448)
  t329 = extract<39:32>(v6448)
  t330 = extract<31:24>(v6448)
  t331 = extract<23:16>(v6448)
  t332 = extract<15:8>(v6448)
  t333 = extract<7:0>(v6614)
  t334 = (0x2 * extract<7:0>(v6614))
  t335 = (0x3 * extract<7:0>(v6614))
  t336 = (0x4 * extract<7:0>(v6614))
  t337 = (0x5 * extract<7:0>(v6614))
  t338 = (0x6 * extract<7:0>(v6614))
  t339 = (0x7 * extract<7:0>(v6614))
  t340 = (0x8 * extract<7:0>(v6614))
  t341 = (0x9 * extract<7:0>(v6614))
  t342 = (0xa * extract<7:0>(v6614))
  t343 = (0xb * extract<7:0>(v6614))
  t344 = (0xc * extract<7:0>(v6614))
  t345 = (0xd * extract<7:0>(v6614))
  t346 = (0xe * extract<7:0>(v6614))
  t347 = (0xf * extract<7:0>(v6614))
  t348 = (0x10 * extract<7:0>(v6614))
  t349 = (0x11 * extract<7:0>(v6614))
  t350 = (0x12 * extract<7:0>(v6614))
  t351 = (0x13 * extract<7:0>(v6614))
  t352 = (0x14 * extract<7:0>(v6614))
  t353 = (0x15 * extract<7:0>(v6614))
  t354 = (0x16 * extract<7:0>(v6614))
  t355 = (0x17 * extract<7:0>(v6614))
  t356 = (0x18 * extract<7:0>(v6614))
  t357 = (0x19 * extract<7:0>(v6614))
  t358 = (0x1a * extract<7:0>(v6614))
  t359 = (0x1b * extract<7:0>(v6614))
  t360 = (0x1c * extract<7:0>(v6614))
  t361 = (0x1d * extract<7:0>(v6614))
  t362 = (0x1e * extract<7:0>(v6614))
  t363 = (0x1f * extract<7:0>(v6614))
  t364 = (0x20 * extract<7:0>(v6614))
  t365 = (0x21 * extract<7:0>(v6614))
  t366 = (0x22 * extract<7:0>(v6614))
  t367 = (0x23 * extract<7:0>(v6614))
  t368 = (0x24 * extract<7:0>(v6614))
  t369 = (0x25 * extract<7:0>(v6614))
  t370 = (0x26 * extract<7:0>(v6614))
  t371 = (0x27 * extract<7:0>(v6614))
  t372 = (0x28 * extract<7:0>(v6614))
  t373 = (0x29 * extract<7:0>(v6614))
  t374 = (0x2a * extract<7:0>(v6614))
  t375 = (0x2b * extract<7:0>(v6614))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413ec5e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406a6593: mov rbp, rsp
    rbp = v2770;

    // 0x1406a659d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1406a65a5: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1406a65b4: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1406a65eb: mov rax, r15
    rax = v2792;

    // 0x1406a6605: mov rsi, r8
    rsi = v2879;

    // 0x1406a660b: mov rdi, rsi
    rdi = v2883;

    // 0x1406a662e: mov ecx, r11d
    rcx = t1;

    // 0x1406a6631: shr ecx, 0x1f
    rcx = t2;

    // 0x1406a6634: imul r9, rcx
    r9 = t3;

    // 0x1406a6638: add rdi, r9
    rdi = t4;

    // 0x1406a663b: mov r14, rdi
    r14 = v2944;

    // 0x1406a664b: mov rdi, rsi
    rdi = v2883;

    // 0x1406a666e: imul r9, rcx
    r9 = t5;

    // 0x1406a6672: add rdi, r9
    rdi = t6;

    // 0x1406a6675: mov r13, rdi
    r13 = v3005;

    // 0x1406a6685: mov rdi, rsi
    rdi = v2883;

    // 0x1406a66a8: imul r11, rcx
    r11 = t7;

    // 0x1406a66ac: add rdi, r11
    rdi = t8;

    // 0x1406a66ea: mov rdx, rsi
    rdx = v2883;

    // 0x1406a670d: imul r14, rcx
    r14 = t9;

    // 0x1406a6711: add r9, r14
    r9 = t10;

    // 0x1406a6721: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1406a672c: mov r11, r8
    r11 = v3219;

    // 0x1406a673f: mov r11, rdx
    r11 = v3217;

    // 0x1406a6742: mov r13, rdx
    r13 = v3217;

    // 0x1406a674f: imul r14, rcx
    r14 = t11;

    // 0x1406a6753: add r11, r14
    r11 = t12;

    // 0x1406a6756: imul r9, rbx
    r9 = v3200;

    // 0x1406a675a: sub r11, r9
    r11 = t13;

    // 0x1406a6767: add rax, r11
    rax = t14;

    // 0x1406a677b: mov rax, rsi
    rax = v2883;

    // 0x1406a67af: imul r12, rcx
    r12 = t15;

    // 0x1406a67b3: add r11, r12
    r11 = t16;

    // 0x1406a67d3: mov r8, r13
    r8 = v3249;

    // 0x1406a67e3: imul r12, rcx
    r12 = t17;

    // 0x1406a67ea: add r8, r12
    r8 = t18;

    // 0x1406a67ed: imul r11, rbx
    r11 = v3385;

    // 0x1406a67f1: sub r8, r11
    r8 = t19;

    // 0x1406a67fe: add r14, r8
    r14 = t20;

    // 0x1406a6804: add rdi, r11
    rdi = t21;

    // 0x1406a6807: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2856;

    // 0x1406a680f: add rdi, r14
    rdi = v3499;

    // 0x1406a681f: mov r8, rsi
    r8 = v2883;

    // 0x1406a6853: imul r12, rcx
    r12 = t22;

    // 0x1406a6857: add r8, r12
    r8 = t23;

    // 0x1406a6877: imul r12, rcx
    r12 = t24;

    // 0x1406a687e: add r11, r12
    r11 = t25;

    // 0x1406a6881: imul r8, rbx
    r8 = v3592;

    // 0x1406a6885: sub r11, r8
    r11 = t26;

    // 0x1406a6892: add rsi, r11
    rsi = t27;

    // 0x1406a6895: mov rcx, rax
    rcx = v3552;

    // 0x1406a689b: add rcx, r8
    rcx = t28;

    // 0x1406a68a2: add rcx, rsi
    rcx = v3679;

    // 0x1406a68d7: imul r8, rbx
    r8 = v3749;

    // 0x1406a6912: mov r14, rdx
    r14 = v3507;

    // 0x1406a6915: add rsi, r11
    rsi = v3814;

    // 0x1406a691c: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x1406a6920: mov rax, qword ptr [r15 + 0xf0]
    rax = v2406;

    // 0x1406a6931: mov r11, rax
    r11 = v3849;

    // 0x1406a6934: xor r11, r8
    r11 = v3851;

    // 0x1406a693b: mov rcx, r11
    rcx = v3862;

    // 0x1406a6942: mov rsi, r11
    rsi = v3862;

    // 0x1406a6959: mov r12, rax
    r12 = v3849;

    // 0x1406a695c: mov r10, rax
    r10 = v3849;

    // 0x1406a695f: xor r12, r11
    r12 = v3898;

    // 0x1406a6966: mov rcx, r12
    rcx = v3911;

    // 0x1406a696d: mov rax, r12
    rax = v3911;

    // 0x1406a698c: mov r11, r10
    r11 = v3902;

    // 0x1406a698f: xor r11, r8
    r11 = v3955;

    // 0x1406a6996: mov rcx, r11
    rcx = v3966;

    // 0x1406a699d: mov r12, r11
    r12 = v3966;

    // 0x1406a69c8: mov r12, r10
    r12 = v3902;

    // 0x1406a69d2: xor r12, r11
    r12 = v4022;

    // 0x1406a69d9: mov rcx, r12
    rcx = v4044;

    // 0x1406a69e0: mov r13, r12
    r13 = v4044;

    // 0x1406a6a01: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3295;

    // 0x1406a6a34: mov rax, r10
    rax = v3902;

    // 0x1406a6a37: xor rax, r8
    rax = v4150;

    // 0x1406a6a3e: mov rcx, rax
    rcx = v4161;

    // 0x1406a6a45: mov r12, rax
    r12 = v4161;

    // 0x1406a6a66: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x1406a6a6d: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x1406a6a75: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x1406a6a80: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x1406a6a8e: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x1406a6a9c: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x1406a6aaa: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x1406a6abc: mov rax, qword ptr [rbp - 0x18]
    rax = v3085;

    // 0x1406a6ac4: mov rax, qword ptr [rbp - 0x10]
    rax = v3100;

    // 0x1406a6acc: mov rax, qword ptr [rbp - 8]
    rax = v3115;

    // 0x1406a6ad0: mov rax, qword ptr [rax + rcx]
    rax = v4313;

    // 0x1406a6adb: lea rax, [r9 + rcx]
    rax = t29;

    // 0x1406a6b0b: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x1406a6b14: mov rdi, rax
    rdi = v4392;

    // 0x1406a6b28: sub r9, r13
    r9 = v4412;

    // 0x1406a6b35: mov rsi, r8
    rsi = v4360;

    // 0x1406a6b38: xor rsi, rdx
    rsi = v4422;

    // 0x1406a6b3f: mov rcx, rsi
    rcx = v4433;

    // 0x1406a6b46: mov rax, rsi
    rax = v4433;

    // 0x1406a6b50: imul r9, rdi
    r9 = v4414;

    // 0x1406a6b54: add r9, r13
    r9 = v4462;

    // 0x1406a6b68: mov rdi, r8
    rdi = v4360;

    // 0x1406a6b6b: xor rdi, rsi
    rdi = v4485;

    // 0x1406a6b72: mov rcx, rdi
    rcx = v4496;

    // 0x1406a6b79: mov rdx, rdi
    rdx = v4496;

    // 0x1406a6b97: mov rdi, r8
    rdi = v4360;

    // 0x1406a6b9a: xor rdi, rsi
    rdi = v4543;

    // 0x1406a6ba1: mov rcx, rdi
    rcx = v4554;

    // 0x1406a6ba8: mov r11, rdi
    r11 = v4554;

    // 0x1406a6baf: shr r11, cl
    r11 = v4569;

    // 0x1406a6bd8: and sil, byte ptr [rbp - 0x20]
    rsi = t30;

    // 0x1406a6be9: movzx esi, sil
    rsi = t31;

    // 0x1406a6bf1: imul rdi, rsi
    rdi = t32;

    // 0x1406a6bf5: mov r11, rdi
    r11 = v4653;

    // 0x1406a6c0a: mov r10, r8
    r10 = v4360;

    // 0x1406a6c11: mov rdi, r8
    rdi = v4360;

    // 0x1406a6c14: xor rdi, rsi
    rdi = v4675;

    // 0x1406a6c1b: mov rcx, rdi
    rcx = v4699;

    // 0x1406a6c22: mov rbx, rdi
    rbx = v4699;

    // 0x1406a6c49: mov r8, rsi
    r8 = v4763;

    // 0x1406a6c56: mov rdi, r10
    rdi = v4677;

    // 0x1406a6c59: xor rdi, rsi
    rdi = v4767;

    // 0x1406a6c60: mov rcx, rdi
    rcx = v4778;

    // 0x1406a6c67: mov rbx, rdi
    rbx = v4778;

    // 0x1406a6c77: mov r10, r8
    r10 = v4809;

    // 0x1406a6c8b: sub rbx, r11
    rbx = t33;

    // 0x1406a6c8e: mov rdi, r11
    rdi = v4657;

    // 0x1406a6c9f: add r11, rbx
    r11 = t34;

    // 0x1406a6cac: mov rbx, r15
    rbx = v4313;

    // 0x1406a6caf: xor rbx, r8
    rbx = v4886;

    // 0x1406a6cb6: mov rcx, rbx
    rcx = v4897;

    // 0x1406a6cbd: mov rdx, rbx
    rdx = v4897;

    // 0x1406a6cd1: mov rax, r15
    rax = v4313;

    // 0x1406a6cd4: xor rax, r13
    rax = v4926;

    // 0x1406a6cdb: mov rcx, rax
    rcx = v4937;

    // 0x1406a6ce2: mov rsi, rax
    rsi = v4937;

    // 0x1406a6d14: mov rdx, r15
    rdx = v4313;

    // 0x1406a6d17: xor rdx, rax
    rdx = v5004;

    // 0x1406a6d1e: mov rcx, rdx
    rcx = v5015;

    // 0x1406a6d25: mov r8, rdx
    r8 = v5015;

    // 0x1406a6d4d: mov rax, r14
    rax = v3826;

    // 0x1406a6d53: lea rdx, [rdi + r11]
    rdx = v4863;

    // 0x1406a6d5b: lea rdi, [r9 + rdx]
    rdi = t35;

    // 0x1406a6d69: sub rdx, rdi
    rdx = t36;

    // 0x1406a6d88: mov r10, r15
    r10 = v4313;

    // 0x1406a6d8b: xor r10, r8
    r10 = v5137;

    // 0x1406a6d92: mov rcx, r10
    rcx = v5148;

    // 0x1406a6d99: mov r13, r10
    r13 = v5148;

    // 0x1406a6dad: mov r14, qword ptr [rbp - 0x30]
    r14 = v3828;

    // 0x1406a6db1: mov r12, qword ptr [rbp - 0x80]
    r12 = v3691;

    // 0x1406a6dc2: mov r8, rax
    r8 = v5077;

    // 0x1406a6de4: xor r15, r10
    r15 = v5240;

    // 0x1406a6deb: mov rcx, r15
    rcx = v5249;

    // 0x1406a6df2: mov r14, r15
    r14 = v5249;

    // 0x1406a6e0b: mov rcx, r14
    rcx = v5298;

    // 0x1406a6e11: sub rcx, qword ptr [rbp - 0x58]
    rcx = t37;

    // 0x1406a6e15: sub rcx, r11
    rcx = v5315;

    // 0x1406a6e18: sub rcx, rdx
    rcx = v5323;

    // 0x1406a6e25: add rsi, rcx
    rsi = t38;

    // 0x1406a6e28: mov rcx, r8
    rcx = v5212;

    // 0x1406a6e32: mov rbx, rax
    rbx = v5280;

    // 0x1406a6e39: add rdi, rdx
    rdi = v5099;

    // 0x1406a6e3c: add rdi, rsi
    rdi = v5375;

    // 0x1406a6e49: sub rax, rdi
    rax = t39;

    // 0x1406a6e50: add r9, qword ptr [rbp - 0x60]
    r9 = t40;

    // 0x1406a6e54: add r9, rdx
    r9 = v5409;

    // 0x1406a6e57: add r9, rsi
    r9 = v5417;

    // 0x1406a6e64: add r10, r9
    r10 = t41;

    // 0x1406a6e6e: mov r11, rcx
    r11 = v5443;

    // 0x1406a6e75: add r10, rax
    r10 = v5435;

    // 0x1406a6e78: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4231;

    // 0x1406a6e7c: mov r12, qword ptr [rbp - 0x40]
    r12 = v4360;

    // 0x1406a6e80: sub rdi, r12
    rdi = v5470;

    // 0x1406a6e83: mov rax, qword ptr [rbp - 0x10]
    rax = v4809;

    // 0x1406a6e87: or rax, qword ptr [rbp - 0x18]
    rax = v4640;

    // 0x1406a6e8b: mov rdx, rax
    rdx = v5484;

    // 0x1406a6e8e: imul rdx, rdi
    rdx = t42;

    // 0x1406a6e92: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x1406a6e9f: mov r8, qword ptr [rbp - 0x78]
    r8 = v4345;

    // 0x1406a6ea3: mov rsi, r8
    rsi = v5516;

    // 0x1406a6ea9: sub rsi, r12
    rsi = v5520;

    // 0x1406a6eac: sub rsi, rdx
    rsi = t43;

    // 0x1406a6eaf: sub rdi, rdx
    rdi = t44;

    // 0x1406a6eb2: add rdx, r12
    rdx = v5493;

    // 0x1406a6eba: add rdx, rsi
    rdx = v5551;

    // 0x1406a6ebd: sub rdi, rsi
    rdi = v5543;

    // 0x1406a6ec0: mov rcx, rbx
    rcx = v5362;

    // 0x1406a6ec3: or rcx, r11
    rcx = v5449;

    // 0x1406a6ec6: mov rsi, rdi
    rsi = v5571;

    // 0x1406a6ecd: add rsi, rdx
    rsi = v5563;

    // 0x1406a6ed0: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1406a6ee8: or rdx, qword ptr [rbp - 0xe0]
    rdx = v2826;

    // 0x1406a6eef: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4244;

    // 0x1406a6ef6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4283;

    // 0x1406a6efd: sub rsi, rdi
    rsi = t45;

    // 0x1406a6f00: or rdx, rcx
    rdx = v5639;

    // 0x1406a6f03: imul rsi, rdx
    rsi = v5650;

    // 0x1406a6f07: add rsi, rdi
    rsi = t46;

    // 0x1406a6f0f: mov rsi, r8
    rsi = v5516;

    // 0x1406a6f2d: and r11, r15
    r11 = v5710;

    // 0x1406a6f4d: or r13, r15
    r13 = v5744;

    // 0x1406a6f50: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4270;

    // 0x1406a6f57: sub rsi, r13
    rsi = v5789;

    // 0x1406a6f5a: imul rsi, rdx
    rsi = v5791;

    // 0x1406a6f5e: add rsi, r13
    rsi = v5799;

    // 0x1406a6f76: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3902;

    // 0x1406a6f9a: imul rdi, rdx
    rdi = v5843;

    // 0x1406a6fa9: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2794;

    // 0x1406a6fb0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4330;

    // 0x1406a6fb7: sub rsi, rdi
    rsi = v5884;

    // 0x1406a6fba: imul rsi, rdx
    rsi = v5888;

    // 0x1406a6fbe: add rsi, rdi
    rsi = v5896;

    // 0x1406a6fc9: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4257;

    // 0x1406a6fd0: sub r8, rdx
    r8 = t47;

    // 0x1406a6fd3: mov r11, qword ptr [rbp - 0x98]
    r11 = v4392;

    // 0x1406a6fda: imul r8, r11
    r8 = v5921;

    // 0x1406a6fde: add r8, rdx
    r8 = t48;

    // 0x1406a6fe1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4296;

    // 0x1406a6fe8: sub rdx, r8
    rdx = t49;

    // 0x1406a6feb: imul rax, rdx
    rax = t50;

    // 0x1406a6fef: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4360;

    // 0x1406a6ff3: sub rdi, r8
    rdi = t51;

    // 0x1406a6ff6: add r8, rax
    r8 = t52;

    // 0x1406a6ff9: sub rdi, rax
    rdi = t53;

    // 0x1406a6ffc: sub rdx, rax
    rdx = t54;

    // 0x1406a6fff: mov r15, qword ptr [rbp - 8]
    r15 = v5111;

    // 0x1406a7007: add r8, rdi
    r8 = v5967;

    // 0x1406a700a: sub rdx, rdi
    rdx = v5983;

    // 0x1406a7011: add rdx, r8
    rdx = v5997;

    // 0x1406a7026: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4218;

    // 0x1406a702e: mov r8, qword ptr [rbp - 0x18]
    r8 = v4640;

    // 0x1406a7032: imul rcx, r8
    rcx = t55;

    // 0x1406a7043: sub rsi, rcx
    rsi = t56;

    // 0x1406a7050: add rdi, rsi
    rdi = t57;

    // 0x1406a7053: add rdi, r14
    rdi = t58;

    // 0x1406a7056: mov r13, qword ptr [rbp - 0x30]
    r13 = v5280;

    // 0x1406a705e: sub rsi, rdi
    rsi = v6058;

    // 0x1406a7061: add rsi, rax
    rsi = t59;

    // 0x1406a7064: add rdi, rcx
    rdi = v6044;

    // 0x1406a7071: add rax, rdi
    rax = t60;

    // 0x1406a7074: mov r9, qword ptr [rbp - 0x20]
    r9 = v5443;

    // 0x1406a707c: add rax, rsi
    rax = v6116;

    // 0x1406a70a0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4366;

    // 0x1406a70c3: add rdx, rcx
    rdx = v6182;

    // 0x1406a70c6: imul rdx, r11
    rdx = v6184;

    // 0x1406a70db: imul rsi, r8
    rsi = t61;

    // 0x1406a70df: sub rcx, rsi
    rcx = t62;

    // 0x1406a70ec: add rdi, rcx
    rdi = t63;

    // 0x1406a70f4: sub rcx, rdi
    rcx = v6212;

    // 0x1406a7101: add rbx, rcx
    rbx = t64;

    // 0x1406a7108: sub rcx, rbx
    rcx = v6234;

    // 0x1406a7115: add r14, rcx
    r14 = t65;

    // 0x1406a711c: sub rcx, r14
    rcx = v6256;

    // 0x1406a711f: add rcx, r11
    rcx = t66;

    // 0x1406a7126: add rax, qword ptr [rbp - 0xd8]
    rax = v3249;

    // 0x1406a7130: add rax, rsi
    rax = t67;

    // 0x1406a7133: add rax, rdi
    rax = v6314;

    // 0x1406a7136: add rax, rbx
    rax = v6322;

    // 0x1406a7139: add rax, r14
    rax = v6330;

    // 0x1406a713c: add rax, rcx
    rax = v6338;

    // 0x1406a7149: add rcx, rax
    rcx = t68;

    // 0x1406a714c: add rcx, r10
    rcx = t69;

    // 0x1406a7156: pop rbp
    rbp = v2057;

    // 0x14039dd2c: mov rsp, r12
    rsp = v5602;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5594;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5669;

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
    r9 = v5803;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5865;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5900;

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
    rdx = v6017;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v6454;

    // 0x1401b0888: mov rdi, rcx
    rdi = v6398;

    // 0x1401b0895: mov rdx, rcx
    rdx = v6398;

    // 0x1401b0898: imul rdx, rax
    rdx = t70;

    // 0x1401b089c: mov rbx, rdx
    rbx = v6528;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t71;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v6528;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t72;

    // 0x1401b08aa: shr rbx, cl
    rbx = t73;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t74;

    // 0x1401b08b0: imul rbx, rax
    rbx = t75;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t76;

    // 0x1401b08c1: imul rax, rbx
    rax = t77;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t78;

    // 0x1401b08d2: xor rcx, rax
    rcx = t79;

    // 0x1401b08df: imul rax, rbx
    rax = t80;

    // 0x1401b08ed: xor r8, rax
    r8 = t81;

    // 0x1401b08fa: imul rax, rbx
    rax = t82;

    // 0x1401b0905: sub r9, rax
    r9 = t83;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t84;
    *(uint8_t*)0x7fff001fee4e = t85;
    *(uint8_t*)0x7fff001fee4d = t86;
    *(uint8_t*)0x7fff001fee4c = t87;
    *(uint8_t*)0x7fff001fee4b = t88;
    *(uint8_t*)0x7fff001fee4a = t89;
    *(uint8_t*)0x7fff001fee49 = t90;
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
    *(uint8_t*)0x7fff001fee77 = t91;
    *(uint8_t*)0x7fff001fee76 = t92;
    *(uint8_t*)0x7fff001fee75 = t93;
    *(uint8_t*)0x7fff001fee74 = t94;
    *(uint8_t*)0x7fff001fee73 = t95;
    *(uint8_t*)0x7fff001fee72 = t96;
    *(uint8_t*)0x7fff001fee71 = t97;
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
    *(uint8_t*)0x7fff001fee97 = t98;
    *(uint8_t*)0x7fff001fee96 = t99;
    *(uint8_t*)0x7fff001fee95 = t100;
    *(uint8_t*)0x7fff001fee94 = t101;
    *(uint8_t*)0x7fff001fee93 = t102;
    *(uint8_t*)0x7fff001fee92 = t103;
    *(uint8_t*)0x7fff001fee91 = t104;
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
    *(uint8_t*)0x7fff001feecf = t105;
    *(uint8_t*)0x7fff001feece = t106;
    *(uint8_t*)0x7fff001feecd = t107;
    *(uint8_t*)0x7fff001feecc = t108;
    *(uint8_t*)0x7fff001feecb = t109;
    *(uint8_t*)0x7fff001feeca = t110;
    *(uint8_t*)0x7fff001feec9 = t111;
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
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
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
    *(uint8_t*)0x7fff001fef2f = t119;
    *(uint8_t*)0x7fff001fef2e = t120;
    *(uint8_t*)0x7fff001fef2d = t121;
    *(uint8_t*)0x7fff001fef2c = t122;
    *(uint8_t*)0x7fff001fef2b = t123;
    *(uint8_t*)0x7fff001fef2a = t124;
    *(uint8_t*)0x7fff001fef29 = t125;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t126;
    *(uint8_t*)0x7fff001fef3e = t127;
    *(uint8_t*)0x7fff001fef3d = t128;
    *(uint8_t*)0x7fff001fef3c = t129;
    *(uint8_t*)0x7fff001fef3b = t130;
    *(uint8_t*)0x7fff001fef3a = t131;
    *(uint8_t*)0x7fff001fef39 = t132;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t133;
    *(uint8_t*)0x7fff001fef46 = t134;
    *(uint8_t*)0x7fff001fef45 = t135;
    *(uint8_t*)0x7fff001fef44 = t136;
    *(uint8_t*)0x7fff001fef43 = t137;
    *(uint8_t*)0x7fff001fef42 = t138;
    *(uint8_t*)0x7fff001fef41 = t139;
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
    *(uint8_t*)0x7fff001fef67 = t140;
    *(uint8_t*)0x7fff001fef66 = t141;
    *(uint8_t*)0x7fff001fef65 = t142;
    *(uint8_t*)0x7fff001fef64 = t143;
    *(uint8_t*)0x7fff001fef63 = t144;
    *(uint8_t*)0x7fff001fef62 = t145;
    *(uint8_t*)0x7fff001fef61 = t146;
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
    *(uint8_t*)0x7fff001fef97 = t147;
    *(uint8_t*)0x7fff001fef96 = t148;
    *(uint8_t*)0x7fff001fef95 = t149;
    *(uint8_t*)0x7fff001fef94 = t150;
    *(uint8_t*)0x7fff001fef93 = t151;
    *(uint8_t*)0x7fff001fef92 = t152;
    *(uint8_t*)0x7fff001fef91 = t153;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t154;
    *(uint8_t*)0x7fff001fef9e = t155;
    *(uint8_t*)0x7fff001fef9d = t156;
    *(uint8_t*)0x7fff001fef9c = t157;
    *(uint8_t*)0x7fff001fef9b = t158;
    *(uint8_t*)0x7fff001fef9a = t159;
    *(uint8_t*)0x7fff001fef99 = t160;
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
    *(uint8_t*)0x7fff001fefb7 = t161;
    *(uint8_t*)0x7fff001fefb6 = t162;
    *(uint8_t*)0x7fff001fefb5 = t163;
    *(uint8_t*)0x7fff001fefb4 = t164;
    *(uint8_t*)0x7fff001fefb3 = t165;
    *(uint8_t*)0x7fff001fefb2 = t166;
    *(uint8_t*)0x7fff001fefb1 = t167;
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

    // 0x1403d8048: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413ec5f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413ec605: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406a6592: push rbp
    *(uint8_t*)0x7fff001fee37 = t140;
    *(uint8_t*)0x7fff001fee36 = t141;
    *(uint8_t*)0x7fff001fee35 = t142;
    *(uint8_t*)0x7fff001fee34 = t143;
    *(uint8_t*)0x7fff001fee33 = t144;
    *(uint8_t*)0x7fff001fee32 = t145;
    *(uint8_t*)0x7fff001fee31 = t146;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406a65ad: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t168;
    *(uint8_t*)0x7fff001fed4e = t169;
    *(uint8_t*)0x7fff001fed4d = t170;
    *(uint8_t*)0x7fff001fed4c = t171;
    *(uint8_t*)0x7fff001fed4b = t172;
    *(uint8_t*)0x7fff001fed4a = t173;
    *(uint8_t*)0x7fff001fed49 = t174;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x1406a65c8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd309d9fb9216c8fd;

    // 0x1406a65ce: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2826;

    // 0x1406a65e1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd309d9fb9216c8fe;

    // 0x1406a662e: mov ecx, r11d
    *(bytes<0>*)<sym> = t175;

    // 0x1406a6631: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t176;

    // 0x1406a66af: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2856;

    // 0x1406a66b7: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3085;

    // 0x1406a66bf: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3100;

    // 0x1406a66c7: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3115;

    // 0x1406a66d7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x504f7ecf8a21996;

    // 0x1406a676a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t177;
    *(uint8_t*)0x7fff001fee0e = t178;
    *(uint8_t*)0x7fff001fee0d = t179;
    *(uint8_t*)0x7fff001fee0c = t180;
    *(uint8_t*)0x7fff001fee0b = t181;
    *(uint8_t*)0x7fff001fee0a = t182;
    *(uint8_t*)0x7fff001fee09 = t183;
    *(uint64_t*)0x7fff001fee08 = v3295;

    // 0x1406a6781: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1406a67d6: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3249;

    // 0x1406a684f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t184;
    *(uint8_t*)0x7fff001fee16 = t185;
    *(uint8_t*)0x7fff001fee15 = t186;
    *(uint8_t*)0x7fff001fee14 = t187;
    *(uint8_t*)0x7fff001fee13 = t188;
    *(uint8_t*)0x7fff001fee12 = t189;
    *(uint8_t*)0x7fff001fee11 = t190;
    *(uint64_t*)0x7fff001fee10 = v2933;

    // 0x1406a68a5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t191;
    *(uint8_t*)0x7fff001fedb6 = t192;
    *(uint8_t*)0x7fff001fedb5 = t193;
    *(uint8_t*)0x7fff001fedb4 = t194;
    *(uint8_t*)0x7fff001fedb3 = t195;
    *(uint8_t*)0x7fff001fedb2 = t196;
    *(uint8_t*)0x7fff001fedb1 = t197;
    *(uint64_t*)0x7fff001fedb0 = v3691;

    // 0x1406a68c3: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x77;
    *(uint8_t*)0x7fff001fedfe = 0x33;
    *(uint8_t*)0x7fff001fedfd = 0xbd;
    *(uint8_t*)0x7fff001fedfc = 0x36;
    *(uint8_t*)0x7fff001fedfb = 0xfd;
    *(uint8_t*)0x7fff001fedfa = 0xd5;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1406a6918: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3828;

    // 0x1406a69cb: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3902;

    // 0x1406a6a0c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xed;
    *(uint8_t*)0x7fff001fed66 = 0x6a;
    *(uint8_t*)0x7fff001fed65 = 0xde;
    *(uint8_t*)0x7fff001fed64 = 0xaa;
    *(uint8_t*)0x7fff001fed63 = 0x6a;
    *(uint8_t*)0x7fff001fed62 = 0x93;
    *(uint8_t*)0x7fff001fed61 = 0x85;
    *(uint64_t*)0x7fff001fed60 = v4106;

    // 0x1406a6a63: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8981139a90831014;

    // 0x1406a6a69: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0x1c;
    *(uint8_t*)0x7fff001fee0d = 0xc3;
    *(uint8_t*)0x7fff001fee0c = 0xbd;
    *(uint8_t*)0x7fff001fee0b = 0xca;
    *(uint8_t*)0x7fff001fee0a = 0x24;
    *(uint8_t*)0x7fff001fee09 = 0xea;
    *(uint64_t*)0x7fff001fee08 = v4218;

    // 0x1406a6a71: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t198;
    *(uint8_t*)0x7fff001fedc6 = t199;
    *(uint8_t*)0x7fff001fedc5 = t200;
    *(uint8_t*)0x7fff001fedc4 = t201;
    *(uint8_t*)0x7fff001fedc3 = t202;
    *(uint8_t*)0x7fff001fedc2 = t203;
    *(uint8_t*)0x7fff001fedc1 = t204;
    *(uint64_t*)0x7fff001fedc0 = v4231;

    // 0x1406a6a79: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t205;
    *(uint8_t*)0x7fff001feda6 = t206;
    *(uint8_t*)0x7fff001feda5 = t207;
    *(uint8_t*)0x7fff001feda4 = t208;
    *(uint8_t*)0x7fff001feda3 = t209;
    *(uint8_t*)0x7fff001feda2 = t210;
    *(uint8_t*)0x7fff001feda1 = t211;
    *(uint64_t*)0x7fff001feda0 = v4244;

    // 0x1406a6a87: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t212;
    *(uint8_t*)0x7fff001fed86 = t213;
    *(uint8_t*)0x7fff001fed85 = t214;
    *(uint8_t*)0x7fff001fed84 = t215;
    *(uint8_t*)0x7fff001fed83 = t216;
    *(uint8_t*)0x7fff001fed82 = t217;
    *(uint8_t*)0x7fff001fed81 = t218;
    *(uint64_t*)0x7fff001fed80 = v4257;

    // 0x1406a6a95: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t219;
    *(uint8_t*)0x7fff001fed96 = t220;
    *(uint8_t*)0x7fff001fed95 = t221;
    *(uint8_t*)0x7fff001fed94 = t222;
    *(uint8_t*)0x7fff001fed93 = t223;
    *(uint8_t*)0x7fff001fed92 = t224;
    *(uint8_t*)0x7fff001fed91 = t225;
    *(uint64_t*)0x7fff001fed90 = v4270;

    // 0x1406a6aa3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t226;
    *(uint8_t*)0x7fff001fedae = t227;
    *(uint8_t*)0x7fff001fedad = t228;
    *(uint8_t*)0x7fff001fedac = t229;
    *(uint8_t*)0x7fff001fedab = t230;
    *(uint8_t*)0x7fff001fedaa = t231;
    *(uint8_t*)0x7fff001feda9 = t232;
    *(uint64_t*)0x7fff001feda8 = v4283;

    // 0x1406a6ab1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t233;
    *(uint8_t*)0x7fff001fed76 = t234;
    *(uint8_t*)0x7fff001fed75 = t235;
    *(uint8_t*)0x7fff001fed74 = t236;
    *(uint8_t*)0x7fff001fed73 = t237;
    *(uint8_t*)0x7fff001fed72 = t238;
    *(uint8_t*)0x7fff001fed71 = t239;
    *(uint64_t*)0x7fff001fed70 = v4296;

    // 0x1406a6ac8: mov qword ptr [rax + rcx], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4313;

    // 0x1406a6ad4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4330;

    // 0x1406a6ae3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4345;

    // 0x1406a6b00: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4366;

    // 0x1406a6b17: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4392;

    // 0x1406a6be9: movzx esi, sil
    *(bytes<0>*)<sym> = t240;
    *(bytes<0>*)<sym> = t241;

    // 0x1406a6bed: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t242;
    *(uint8_t*)0x7fff001fee1e = t243;
    *(uint8_t*)0x7fff001fee1d = t244;
    *(uint8_t*)0x7fff001fee1c = t245;
    *(uint8_t*)0x7fff001fee1b = t246;
    *(uint8_t*)0x7fff001fee1a = t247;
    *(uint8_t*)0x7fff001fee19 = t248;
    *(uint64_t*)0x7fff001fee18 = v4640;

    // 0x1406a6c0d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4360;

    // 0x1406a6c42: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x887732a0f5b04807;

    // 0x1406a6c7a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4809;

    // 0x1406a6c91: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t249;
    *(uint8_t*)0x7fff001fedde = t250;
    *(uint8_t*)0x7fff001feddd = t251;
    *(uint8_t*)0x7fff001feddc = t252;
    *(uint8_t*)0x7fff001feddb = t253;
    *(uint8_t*)0x7fff001fedda = t254;
    *(uint8_t*)0x7fff001fedd9 = t255;
    *(uint64_t*)0x7fff001fedd8 = v4657;

    // 0x1406a6d57: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t256;
    *(uint8_t*)0x7fff001fedd6 = t257;
    *(uint8_t*)0x7fff001fedd5 = t258;
    *(uint8_t*)0x7fff001fedd4 = t259;
    *(uint8_t*)0x7fff001fedd3 = t260;
    *(uint8_t*)0x7fff001fedd2 = t261;
    *(uint8_t*)0x7fff001fedd1 = t262;
    *(uint64_t*)0x7fff001fedd0 = v5086;

    // 0x1406a6d70: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5111;

    // 0x1406a6db5: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5179;

    // 0x1406a6dd4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa2ac7db3f45d6a47;

    // 0x1406a6e35: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5280;

    // 0x1406a6e71: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5443;

    // 0x1406a6ed4: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t263;
    *(uint8_t*)0x7fff001fee46 = t264;
    *(uint8_t*)0x7fff001fee45 = t265;
    *(uint8_t*)0x7fff001fee44 = t266;
    *(uint8_t*)0x7fff001fee43 = t267;
    *(uint8_t*)0x7fff001fee42 = t268;
    *(uint8_t*)0x7fff001fee41 = t269;
    *(uint64_t*)0x7fff001fee40 = v5462;

    // 0x1406a6ed8: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
    *(uint64_t*)0x7fff001fee48 = v5594;

    // 0x1406a6f0a: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
    *(uint64_t*)0x7fff001fee70 = v5669;

    // 0x1406a6f33: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a6f40: cmp r11, r15
    *(bytes<0>*)<sym> = v5712;

    // 0x1406a6f61: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t284;
    *(uint8_t*)0x7fff001fef2e = t285;
    *(uint8_t*)0x7fff001fef2d = t286;
    *(uint8_t*)0x7fff001fef2c = t287;
    *(uint8_t*)0x7fff001fef2b = t288;
    *(uint8_t*)0x7fff001fef2a = t289;
    *(uint8_t*)0x7fff001fef29 = t290;
    *(uint64_t*)0x7fff001fef28 = v5803;

    // 0x1406a6fa1: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5865;

    // 0x1406a6fc1: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t291;
    *(uint8_t*)0x7fff001fef46 = t292;
    *(uint8_t*)0x7fff001fef45 = t293;
    *(uint8_t*)0x7fff001fef44 = t294;
    *(uint8_t*)0x7fff001fef43 = t295;
    *(uint8_t*)0x7fff001fef42 = t296;
    *(uint8_t*)0x7fff001fef41 = t297;
    *(uint64_t*)0x7fff001fef40 = v5900;

    // 0x1406a7014: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t298;
    *(uint8_t*)0x7fff001fefb6 = t299;
    *(uint8_t*)0x7fff001fefb5 = t300;
    *(uint8_t*)0x7fff001fefb4 = t301;
    *(uint8_t*)0x7fff001fefb3 = t302;
    *(uint8_t*)0x7fff001fefb2 = t303;
    *(uint8_t*)0x7fff001fefb1 = t304;
    *(uint64_t*)0x7fff001fefb0 = v6017;

    // 0x1406a707f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t305;
    *(uint8_t*)0x7fff001fefde = t306;
    *(uint8_t*)0x7fff001fefdd = t307;
    *(uint8_t*)0x7fff001fefdc = t308;
    *(uint8_t*)0x7fff001fefdb = t309;
    *(uint8_t*)0x7fff001fefda = t310;
    *(uint8_t*)0x7fff001fefd9 = t311;
    *(uint64_t*)0x7fff001fefd8 = v6130;

    // 0x1406a708e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6149;

    // 0x14039dd2f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14039dd34;

    // 0x14039dd3c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14039dd40;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t312;
    *(uint8_t*)0x7fff001feff6 = t313;
    *(uint8_t*)0x7fff001feff5 = t314;
    *(uint8_t*)0x7fff001feff4 = t315;
    *(uint8_t*)0x7fff001feff3 = t316;
    *(uint8_t*)0x7fff001feff2 = t317;
    *(uint8_t*)0x7fff001feff1 = t318;
    *(uint64_t*)0x7fff001feff0 = v6418;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t319;
    *(uint8_t*)0x7fff001fefee = t320;
    *(uint8_t*)0x7fff001fefed = t321;
    *(uint8_t*)0x7fff001fefec = t322;
    *(uint8_t*)0x7fff001fefeb = t323;
    *(uint8_t*)0x7fff001fefea = t324;
    *(uint8_t*)0x7fff001fefe9 = t325;
    *(uint64_t*)0x7fff001fefe8 = v6450;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t326;
    *(uint8_t*)0x7fff001fefe6 = t327;
    *(uint8_t*)0x7fff001fefe5 = t328;
    *(uint8_t*)0x7fff001fefe4 = t329;
    *(uint8_t*)0x7fff001fefe3 = t330;
    *(uint8_t*)0x7fff001fefe2 = t331;
    *(uint8_t*)0x7fff001fefe1 = t332;
    *(uint64_t*)0x7fff001fefe0 = v6448;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;
```
