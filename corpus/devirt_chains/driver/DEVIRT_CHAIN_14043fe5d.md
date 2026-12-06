# Devirtualized pseudocode — chain driver_14043fe5d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043fe5d` |
| seed | `0x85ec47eb9f458023` |
| insns_emulated | `4000` |
| expected_insns | `878` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3277bf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 837 |
| raw mem_writes | 7167 |
| stmts after lifting | 8004 |
| constant-only writes before fold | 7299 |
| constant-only writes after fold  | 7299 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 6707 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3277c1
```

## CSE common sub-expressions

```
    t1 = (v2922 + v2903)
    t2 = (v4099 ^ v4095)
    t3 = (v4101 * v4095)
    t4 = (v4112 >> 0x3c)
    t5 = (v4121 >> 0x20)
    t6 = (v4123 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
    t7 = (v4130 ^ v4108)
    t8 = (v4146 ^ v4144)
    t9 = (v4148 * v4144)
   t10 = (v4159 >> 0x3c)
   t11 = (v4168 >> 0x20)
   t12 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
   t13 = (v4137 * v4095)
   t14 = (v4177 ^ v4155)
   t15 = (v4188 * v4144)
   t16 = (v4184 ^ v4195)
   t17 = (v4208 ^ v4206)
   t18 = (v4212 * v4206)
   t19 = (v4223 >> 0x3c)
   t20 = (v4232 >> 0x20)
   t21 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
   t22 = (v4248 + v4199)
   t23 = (v4241 ^ v4219)
   t24 = (v4258 * v4206)
   t25 = (v4265 ^ v4195)
   t26 = (v4276 ^ v4269)
   t27 = (v4287 ^ v4285)
   t28 = (v4289 * v4285)
   t29 = (v4300 >> 0x3c)
   t30 = (v4309 >> 0x20)
   t31 = (v4311 >> (zext<64>(extract<7:0>(v4302)) & 0x3f))
   t32 = (v4318 ^ v4296)
   t33 = (v4325 * v4285)
   t34 = (v4332 ^ v4195)
   t35 = (v4343 ^ v4336)
   t36 = (v4345 | v4278)
   t37 = concat(0x0, ((v4364 == 1) ? 0x1 : 0x0))
   t38 = (v4370 ^ v4368)
   t39 = (v4372 * v4368)
   t40 = (v4383 >> 0x3c)
   t41 = (v4392 >> 0x20)
   t42 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t43 = (v4401 ^ v4379)
   t44 = (v4408 * v4368)
   t45 = (v4415 ^ v4195)
   t46 = concat(0x0, ((v4434 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4440)
   t48 = (v4250 * v4448)
   t49 = (v4674 - v4648)
   t50 = (v4684 + v4648)
   t51 = (v4882 - v4874)
   t52 = (v4892 + v4884)
   t53 = (v4918 ^ v4914)
   t54 = (v4920 * v4914)
   t55 = (v4931 >> 0x3c)
   t56 = (v4940 >> 0x20)
   t57 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
   t58 = (v4949 ^ v4927)
   t59 = (v4965 ^ v4963)
   t60 = (v4967 * v4963)
   t61 = (v4978 >> 0x3c)
   t62 = (v4987 >> 0x20)
   t63 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
   t64 = (v4956 * v4914)
   t65 = (v4996 ^ v4974)
   t66 = (v5007 * v4963)
   t67 = (v5014 ^ v5003)
   t68 = (v5027 ^ v5025)
   t69 = (v5031 * v5025)
   t70 = (v5042 >> 0x3c)
   t71 = (v5051 >> 0x20)
   t72 = (v5053 >> (zext<64>(extract<7:0>(v5044)) & 0x3f))
   t73 = (v5067 ^ v5018)
   t74 = (v5060 ^ v5038)
   t75 = (v5076 * v5025)
   t76 = (v5083 ^ v5003)
   t77 = (v5094 ^ v5087)
   t78 = (v5114 - v4906)
   t79 = (v5096 | v5069)
   t80 = concat(0xc4122d7b9390e7, ((v5146 == 1) ? 0x1 : 0x0))
   t81 = (v5175 ^ v5173)
   t82 = (v5177 * v5173)
   t83 = (v5188 >> 0x3c)
   t84 = (v5197 >> 0x20)
   t85 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
   t86 = (v5206 ^ v5184)
   t87 = (v5235 * v5173)
   t88 = (v5242 ^ v5003)
   t89 = concat(0x0, ((v5261 == 1) ? 0x1 : 0x0))
   t90 = (v5280 ^ v5278)
   t91 = (v5282 * v5278)
   t92 = (v5293 >> 0x3c)
   t93 = (v5302 >> 0x20)
   t94 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
   t95 = (v5311 ^ v5289)
   t96 = (v5318 * v5278)
   t97 = (v5325 ^ v5003)
   t98 = (v5347 - v4906)
   t99 = (v5365 + v5357)
  t100 = (v5589 - v5581)
  t101 = (v5797 - v4906)
  t102 = (v5831 + v5823)
  t103 = (v5581 + v3015)
  t104 = (v5897 * v5899)
  t105 = (v5905 * v5899)
  t106 = (v5899 - v5878)
  t107 = (v5911 * v5919)
  t108 = (v5921 + v5878)
  t109 = -(v5925)
  t110 = (v5901 - v5925)
  t111 = (v5907 - v5925)
  t112 = (v5925 + v5952)
  t113 = (v5967 - v5952)
  t114 = (v5975 - v5952)
  t115 = (v6120 - v6113)
  t116 = (v6130 + v6122)
  t117 = (v6157 | v5935)
  t118 = (v6132 * v6178)
  t119 = (v6142 + v6185)
  t120 = (v6273 * v6189)
  t121 = (v6275 + v6103)
  t122 = (0x16a50 + (v6424 + v5889))
  t123 = (v6517 - v6510)
  t124 = (v6519 * v6527)
  t125 = (v6529 + v6510)
  t126 = (v6653 - v6651)
  t127 = (v6688 + v6686)
  t128 = (v6690 * v6164)
  t129 = (v6702 - v6698)
  t130 = (v6698 + v6103)
  t131 = (v6749 - v6751)
  t132 = (v6753 * v6527)
  t133 = (v6761 + v6751)
  t134 = (v6814 + v5329)
  t135 = (v7030 * v7032)
  t136 = (v7038 * v7032)
  t137 = (v7044 + v7040)
  t138 = (v7040 - v7054)
  t139 = (v7066 + v7058)
  t140 = (v6424 + v7080)
  t141 = (v7108 + v7100)
  t142 = (v7034 + v6991)
  t143 = (v7122 + v7054)
  t144 = (v7162 + v7154)
  t145 = (v7164 + v6426)
  t146 = extract<63:56>(v2048)
  t147 = extract<55:48>(v2048)
  t148 = extract<47:40>(v2048)
  t149 = extract<39:32>(v2048)
  t150 = extract<31:24>(v2048)
  t151 = extract<23:16>(v2048)
  t152 = extract<15:8>(v2048)
  t153 = extract<63:56>(v2050)
  t154 = extract<55:48>(v2050)
  t155 = extract<47:40>(v2050)
  t156 = extract<39:32>(v2050)
  t157 = extract<31:24>(v2050)
  t158 = extract<23:16>(v2050)
  t159 = extract<15:8>(v2050)
  t160 = extract<63:56>(v2054)
  t161 = extract<55:48>(v2054)
  t162 = extract<47:40>(v2054)
  t163 = extract<39:32>(v2054)
  t164 = extract<31:24>(v2054)
  t165 = extract<23:16>(v2054)
  t166 = extract<15:8>(v2054)
  t167 = extract<63:56>(v2058)
  t168 = extract<55:48>(v2058)
  t169 = extract<47:40>(v2058)
  t170 = extract<39:32>(v2058)
  t171 = extract<31:24>(v2058)
  t172 = extract<23:16>(v2058)
  t173 = extract<15:8>(v2058)
  t174 = extract<63:56>(v2056)
  t175 = extract<55:48>(v2056)
  t176 = extract<47:40>(v2056)
  t177 = extract<39:32>(v2056)
  t178 = extract<31:24>(v2056)
  t179 = extract<23:16>(v2056)
  t180 = extract<15:8>(v2056)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2053)
  t189 = extract<55:48>(v2053)
  t190 = extract<47:40>(v2053)
  t191 = extract<39:32>(v2053)
  t192 = extract<31:24>(v2053)
  t193 = extract<23:16>(v2053)
  t194 = extract<15:8>(v2053)
  t195 = extract<63:56>(v2055)
  t196 = extract<55:48>(v2055)
  t197 = extract<47:40>(v2055)
  t198 = extract<39:32>(v2055)
  t199 = extract<31:24>(v2055)
  t200 = extract<23:16>(v2055)
  t201 = extract<15:8>(v2055)
  t202 = extract<63:56>(v2057)
  t203 = extract<55:48>(v2057)
  t204 = extract<47:40>(v2057)
  t205 = extract<39:32>(v2057)
  t206 = extract<31:24>(v2057)
  t207 = extract<23:16>(v2057)
  t208 = extract<15:8>(v2057)
  t209 = extract<63:56>(v2403)
  t210 = extract<55:48>(v2403)
  t211 = extract<47:40>(v2403)
  t212 = extract<39:32>(v2403)
  t213 = extract<31:24>(v2403)
  t214 = extract<23:16>(v2403)
  t215 = extract<15:8>(v2403)
  t216 = extract<63:56>(v2059)
  t217 = extract<55:48>(v2059)
  t218 = extract<47:40>(v2059)
  t219 = extract<39:32>(v2059)
  t220 = extract<31:24>(v2059)
  t221 = extract<23:16>(v2059)
  t222 = extract<15:8>(v2059)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v2924)
  t231 = extract<55:48>(v2924)
  t232 = extract<47:40>(v2924)
  t233 = extract<39:32>(v2924)
  t234 = extract<31:24>(v2924)
  t235 = extract<23:16>(v2924)
  t236 = extract<15:8>(v2924)
  t237 = extract<63:56>(v3028)
  t238 = extract<55:48>(v3028)
  t239 = extract<47:40>(v3028)
  t240 = extract<39:32>(v3028)
  t241 = extract<31:24>(v3028)
  t242 = extract<23:16>(v3028)
  t243 = extract<15:8>(v3028)
  t244 = extract<63:56>(v3041)
  t245 = extract<55:48>(v3041)
  t246 = extract<47:40>(v3041)
  t247 = extract<39:32>(v3041)
  t248 = extract<31:24>(v3041)
  t249 = extract<23:16>(v3041)
  t250 = extract<15:8>(v3041)
  t251 = extract<63:56>(v3056)
  t252 = extract<55:48>(v3056)
  t253 = extract<47:40>(v3056)
  t254 = extract<39:32>(v3056)
  t255 = extract<31:24>(v3056)
  t256 = extract<23:16>(v3056)
  t257 = extract<15:8>(v3056)
  t258 = extract<63:56>(v3071)
  t259 = extract<55:48>(v3071)
  t260 = extract<47:40>(v3071)
  t261 = extract<39:32>(v3071)
  t262 = extract<31:24>(v3071)
  t263 = extract<23:16>(v3071)
  t264 = extract<15:8>(v3071)
  t265 = extract<63:56>(v3084)
  t266 = extract<55:48>(v3084)
  t267 = extract<47:40>(v3084)
  t268 = extract<39:32>(v3084)
  t269 = extract<31:24>(v3084)
  t270 = extract<23:16>(v3084)
  t271 = extract<15:8>(v3084)
  t272 = extract<63:56>(v3097)
  t273 = extract<55:48>(v3097)
  t274 = extract<47:40>(v3097)
  t275 = extract<39:32>(v3097)
  t276 = extract<31:24>(v3097)
  t277 = extract<23:16>(v3097)
  t278 = extract<15:8>(v3097)
  t279 = (v4419 - v4426)
  t280 = (extract<31:0>(v4438) & extract<31:0>(v4366))
  t281 = extract<63:56>(v4441)
  t282 = extract<55:48>(v4441)
  t283 = extract<47:40>(v4441)
  t284 = extract<39:32>(v4441)
  t285 = extract<31:24>(v4440)
  t286 = extract<23:16>(v4440)
  t287 = extract<15:8>(v4440)
  t288 = (v5246 - v5253)
  t289 = extract<63:56>(v5329)
  t290 = extract<55:48>(v5329)
  t291 = extract<47:40>(v5329)
  t292 = extract<39:32>(v5329)
  t293 = extract<31:24>(v5329)
  t294 = extract<23:16>(v5329)
  t295 = extract<15:8>(v5329)
  t296 = extract<63:56>(v6178)
  t297 = extract<55:48>(v6178)
  t298 = extract<47:40>(v6178)
  t299 = extract<39:32>(v6178)
  t300 = extract<31:24>(v6178)
  t301 = extract<23:16>(v6178)
  t302 = extract<15:8>(v6178)
  t303 = extract<63:56>(v6279)
  t304 = extract<55:48>(v6279)
  t305 = extract<47:40>(v6279)
  t306 = extract<39:32>(v6279)
  t307 = extract<31:24>(v6279)
  t308 = extract<23:16>(v6279)
  t309 = extract<15:8>(v6279)
  t310 = extract<63:56>(v6426)
  t311 = extract<55:48>(v6426)
  t312 = extract<47:40>(v6426)
  t313 = extract<39:32>(v6426)
  t314 = extract<31:24>(v6426)
  t315 = extract<23:16>(v6426)
  t316 = extract<15:8>(v6426)
  t317 = extract<63:56>(v6093)
  t318 = extract<55:48>(v6093)
  t319 = extract<47:40>(v6093)
  t320 = extract<39:32>(v6093)
  t321 = extract<31:24>(v6093)
  t322 = extract<23:16>(v6093)
  t323 = extract<15:8>(v6093)
  t324 = extract<63:56>(v6452)
  t325 = extract<55:48>(v6452)
  t326 = extract<47:40>(v6452)
  t327 = extract<39:32>(v6452)
  t328 = extract<31:24>(v6452)
  t329 = extract<23:16>(v6452)
  t330 = extract<15:8>(v6452)
  t331 = extract<63:56>(v6202)
  t332 = extract<55:48>(v6202)
  t333 = extract<47:40>(v6202)
  t334 = extract<39:32>(v6202)
  t335 = extract<31:24>(v6202)
  t336 = extract<23:16>(v6202)
  t337 = extract<15:8>(v6202)
  t338 = extract<63:56>(v6533)
  t339 = extract<55:48>(v6533)
  t340 = extract<47:40>(v6533)
  t341 = extract<39:32>(v6533)
  t342 = extract<31:24>(v6533)
  t343 = extract<23:16>(v6533)
  t344 = extract<15:8>(v6533)
  t345 = extract<63:56>(v6667)
  t346 = extract<55:48>(v6667)
  t347 = extract<47:40>(v6667)
  t348 = extract<39:32>(v6667)
  t349 = extract<31:24>(v6667)
  t350 = extract<23:16>(v6667)
  t351 = extract<15:8>(v6667)
  t352 = extract<63:56>(v6730)
  t353 = extract<55:48>(v6730)
  t354 = extract<47:40>(v6730)
  t355 = extract<39:32>(v6730)
  t356 = extract<31:24>(v6730)
  t357 = extract<23:16>(v6730)
  t358 = extract<15:8>(v6730)
  t359 = extract<63:56>(v6765)
  t360 = extract<55:48>(v6765)
  t361 = extract<47:40>(v6765)
  t362 = extract<39:32>(v6765)
  t363 = extract<31:24>(v6765)
  t364 = extract<23:16>(v6765)
  t365 = extract<15:8>(v6765)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419933c4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a028ee: mov rbp, rsp
    rbp = v2770;

    // 0x141a028f8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141a02900: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141a0291a: mov r8, rdx
    r8 = v2813;

    // 0x141a02931: mov rdx, rax
    rdx = v2792;

    // 0x141a0294b: mov r15, r8
    r15 = v2815;

    // 0x141a02990: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x141a02995: add r9, r8
    r9 = t1;

    // 0x141a029d4: mov r9, r12
    r9 = v2673;

    // 0x141a029e8: mov r8, qword ptr [r9]
    r8 = v2710;

    // 0x141a029f2: mov r8, qword ptr [r9 + 8]
    r8 = v2048;

    // 0x141a029fa: mov r8, qword ptr [r9 + 0x88]
    r8 = v2058;

    // 0x141a02a08: mov r11, qword ptr [r9 + 0xc0]
    r11 = v2390;

    // 0x141a02a0f: mov r8, qword ptr [r9 + 0xe8]
    r8 = v2051;

    // 0x141a02a1a: mov r14, qword ptr [r9 + 0xf0]
    r14 = v2406;

    // 0x141a02a21: mov r8, qword ptr [r9 + 0x150]
    r8 = v2403;

    // 0x141a02a2f: mov r8, qword ptr [r9 + 0x158]
    r8 = v2059;

    // 0x141a02a3a: mov r8, qword ptr [r9 + 0x170]
    r8 = v2049;

    // 0x141a02a4c: mov rsi, rcx
    rsi = v2826;

    // 0x141a02a52: mov rdi, rsi
    rdi = v3123;

    // 0x141a02a65: imul r8, r12
    r8 = v3143;

    // 0x141a02a76: mov rdi, rax
    rdi = v2792;

    // 0x141a02aa7: add r13, r10
    r13 = v3227;

    // 0x141a02adb: imul r8, r12
    r8 = v3288;

    // 0x141a02afc: add r9, rdi
    r9 = v3351;

    // 0x141a02b2d: imul rdi, r12
    rdi = v3410;

    // 0x141a02b45: mov rdx, qword ptr [rdx + rcx]
    rdx = v2873;

    // 0x141a02b78: add r8, rdx
    r8 = v3518;

    // 0x141a02b7f: mov rsi, r14
    rsi = v3069;

    // 0x141a02b90: mov rax, rsi
    rax = v3551;

    // 0x141a02b96: mov rcx, rax
    rcx = v3562;

    // 0x141a02bd7: mov rdi, rax
    rdi = v3620;

    // 0x141a02bda: add rdi, rcx
    rdi = v3567;

    // 0x141a02c10: mov r9, rdi
    r9 = v3644;

    // 0x141a02c13: mov rcx, rdi
    rcx = v3644;

    // 0x141a02c5d: mov r14, rcx
    r14 = v3724;

    // 0x141a02cea: imul rcx, r12
    rcx = v4065;

    // 0x141a02cfb: mov r9, qword ptr [rbp - 0x80]
    r9 = v3056;

    // 0x141a02cff: mov rax, r9
    rax = v4097;

    // 0x141a02d02: xor rax, rdx
    rax = t2;

    // 0x141a02d05: imul rax, rdx
    rax = t3;

    // 0x141a02d09: mov rcx, rax
    rcx = v4108;

    // 0x141a02d0c: shr rcx, 0x3c
    rcx = t4;

    // 0x141a02d10: mov rsi, rax
    rsi = v4108;

    // 0x141a02d13: shr rsi, 0x20
    rsi = t5;

    // 0x141a02d17: shr rsi, cl
    rsi = t6;

    // 0x141a02d1a: xor rsi, rax
    rsi = t7;

    // 0x141a02d27: mov r8, r9
    r8 = v4097;

    // 0x141a02d2a: xor r8, rdi
    r8 = t8;

    // 0x141a02d2d: imul r8, rdi
    r8 = t9;

    // 0x141a02d31: mov rcx, r8
    rcx = v4155;

    // 0x141a02d34: shr rcx, 0x3c
    rcx = t10;

    // 0x141a02d38: mov rax, r8
    rax = v4155;

    // 0x141a02d3b: shr rax, 0x20
    rax = t11;

    // 0x141a02d3f: shr rax, cl
    rax = t12;

    // 0x141a02d42: imul rsi, rdx
    rsi = t13;

    // 0x141a02d46: xor rax, r8
    rax = t14;

    // 0x141a02d49: imul rax, rdi
    rax = t15;

    // 0x141a02d4d: xor rsi, rax
    rsi = t16;

    // 0x141a02d5a: mov r8, r9
    r8 = v4097;

    // 0x141a02d5d: mov r10, r9
    r10 = v4097;

    // 0x141a02d60: xor r8, rdi
    r8 = t17;

    // 0x141a02d63: imul r8, rdi
    r8 = t18;

    // 0x141a02d67: mov rcx, r8
    rcx = v4219;

    // 0x141a02d6a: shr rcx, 0x3c
    rcx = t19;

    // 0x141a02d6e: mov r9, r8
    r9 = v4219;

    // 0x141a02d71: shr r9, 0x20
    r9 = t20;

    // 0x141a02d75: shr r9, cl
    r9 = t21;

    // 0x141a02d82: add rdx, rsi
    rdx = t22;

    // 0x141a02d85: xor r9, r8
    r9 = t23;

    // 0x141a02d88: imul r9, rdi
    r9 = t24;

    // 0x141a02d8c: xor r9, rax
    r9 = t25;

    // 0x141a02d99: xor rdi, r9
    rdi = t26;

    // 0x141a02da6: mov r8, r10
    r8 = v4210;

    // 0x141a02da9: xor r8, rsi
    r8 = t27;

    // 0x141a02dac: imul r8, rsi
    r8 = t28;

    // 0x141a02db0: mov rcx, r8
    rcx = v4296;

    // 0x141a02db3: shr rcx, 0x3c
    rcx = t29;

    // 0x141a02db7: mov r9, r8
    r9 = v4296;

    // 0x141a02dba: shr r9, 0x20
    r9 = t30;

    // 0x141a02dbe: shr r9, cl
    r9 = t31;

    // 0x141a02dc1: xor r9, r8
    r9 = t32;

    // 0x141a02dc4: imul r9, rsi
    r9 = t33;

    // 0x141a02dc8: xor r9, rax
    r9 = t34;

    // 0x141a02dd5: xor rcx, r9
    rcx = t35;

    // 0x141a02dda: or rcx, rdi
    rcx = t36;

    // 0x141a02ddd: sete sil
    rsi = t37;

    // 0x141a02deb: mov r8, r10
    r8 = v4210;

    // 0x141a02dee: xor r8, rdi
    r8 = t38;

    // 0x141a02df1: imul r8, rdi
    r8 = t39;

    // 0x141a02df5: mov rcx, r8
    rcx = v4379;

    // 0x141a02df8: shr rcx, 0x3c
    rcx = t40;

    // 0x141a02dfc: mov r9, r8
    r9 = v4379;

    // 0x141a02dff: shr r9, 0x20
    r9 = t41;

    // 0x141a02e03: shr r9, cl
    r9 = t42;

    // 0x141a02e06: xor r9, r8
    r9 = t43;

    // 0x141a02e09: imul r9, rdi
    r9 = t44;

    // 0x141a02e0d: xor r9, rax
    r9 = t45;

    // 0x141a02e22: sete al
    rax = t46;

    // 0x141a02e25: and eax, esi
    rax = t47;

    // 0x141a02e27: mov r11, rax
    r11 = v4441;

    // 0x141a02e38: mov r10, qword ptr [rbp - 0x68]
    r10 = v3069;

    // 0x141a02e3c: mov rdi, r10
    rdi = v4463;

    // 0x141a02e3f: xor rdi, rsi
    rdi = v4461;

    // 0x141a02e46: mov rcx, rdi
    rcx = v4474;

    // 0x141a02e4d: mov rax, rdi
    rax = v4474;

    // 0x141a02e64: mov r9, r10
    r9 = v4463;

    // 0x141a02e67: xor r9, r8
    r9 = v4510;

    // 0x141a02e6e: mov rcx, r9
    rcx = v4521;

    // 0x141a02e75: mov rdi, r9
    rdi = v4521;

    // 0x141a02e97: mov r8, r10
    r8 = v4463;

    // 0x141a02e9a: xor r8, rsi
    r8 = v4572;

    // 0x141a02ea1: mov rcx, r8
    rcx = v4583;

    // 0x141a02ea8: mov r9, r8
    r9 = v4583;

    // 0x141a02ed6: imul rdx, r11
    rdx = t48;

    // 0x141a02eda: mov r15, qword ptr [rbp - 0x50]
    r15 = v2794;

    // 0x141a02ef2: sub rsi, rdx
    rsi = t49;

    // 0x141a02ef5: imul rsi, r8
    rsi = v4676;

    // 0x141a02f09: mov r8, r10
    r8 = v4463;

    // 0x141a02f0c: mov r11, r10
    r11 = v4463;

    // 0x141a02f0f: xor r8, rdi
    r8 = v4697;

    // 0x141a02f16: mov rcx, r8
    rcx = v4710;

    // 0x141a02f1d: mov r9, r8
    r9 = v4710;

    // 0x141a02f47: mov r10, rdi
    r10 = v4781;

    // 0x141a02f58: mov r9, r11
    r9 = v4701;

    // 0x141a02f5b: xor r9, r8
    r9 = v4787;

    // 0x141a02f62: mov rcx, r9
    rcx = v4798;

    // 0x141a02f69: mov r11, r9
    r11 = v4798;

    // 0x141a02f8b: add rsi, rdx
    rsi = t50;

    // 0x141a02f8e: mov rax, r11
    rax = v4856;

    // 0x141a02f91: sub rax, rsi
    rax = t51;

    // 0x141a02f9e: add rbx, rax
    rbx = t52;

    // 0x141a02fa5: add rbx, rsi
    rbx = v4874;

    // 0x141a02fb2: mov r9, qword ptr [rbp - 0x70]
    r9 = v3084;

    // 0x141a02fb6: mov rsi, r9
    rsi = v4916;

    // 0x141a02fb9: xor rsi, rdx
    rsi = t53;

    // 0x141a02fbc: imul rsi, rdx
    rsi = t54;

    // 0x141a02fc0: mov rcx, rsi
    rcx = v4927;

    // 0x141a02fc3: shr rcx, 0x3c
    rcx = t55;

    // 0x141a02fc7: mov rax, rsi
    rax = v4927;

    // 0x141a02fca: shr rax, 0x20
    rax = t56;

    // 0x141a02fce: shr rax, cl
    rax = t57;

    // 0x141a02fd1: xor rax, rsi
    rax = t58;

    // 0x141a02fde: mov r8, r9
    r8 = v4916;

    // 0x141a02fe1: xor r8, rdi
    r8 = t59;

    // 0x141a02fe4: imul r8, rdi
    r8 = t60;

    // 0x141a02fe8: mov rcx, r8
    rcx = v4974;

    // 0x141a02feb: shr rcx, 0x3c
    rcx = t61;

    // 0x141a02fef: mov rsi, r8
    rsi = v4974;

    // 0x141a02ff2: shr rsi, 0x20
    rsi = t62;

    // 0x141a02ff6: shr rsi, cl
    rsi = t63;

    // 0x141a02ff9: imul rax, rdx
    rax = t64;

    // 0x141a02ffd: xor rsi, r8
    rsi = t65;

    // 0x141a03000: imul rsi, rdi
    rsi = t66;

    // 0x141a03004: xor rsi, rax
    rsi = t67;

    // 0x141a03011: mov rdi, r9
    rdi = v4916;

    // 0x141a03014: mov r12, r9
    r12 = v4916;

    // 0x141a03017: xor rdi, rdx
    rdi = t68;

    // 0x141a0301a: imul rdi, rdx
    rdi = t69;

    // 0x141a0301e: mov rcx, rdi
    rcx = v5038;

    // 0x141a03021: shr rcx, 0x3c
    rcx = t70;

    // 0x141a03025: mov r8, rdi
    r8 = v5038;

    // 0x141a03028: shr r8, 0x20
    r8 = t71;

    // 0x141a0302c: shr r8, cl
    r8 = t72;

    // 0x141a03039: xor rcx, rsi
    rcx = t73;

    // 0x141a0303c: xor r8, rdi
    r8 = t74;

    // 0x141a0303f: imul r8, rdx
    r8 = t75;

    // 0x141a03043: xor r8, rax
    r8 = t76;

    // 0x141a03050: xor rdx, r8
    rdx = t77;

    // 0x141a03056: mov r10, qword ptr [rbp - 0x18]
    r10 = v3463;

    // 0x141a03067: sub r9, rbx
    r9 = t78;

    // 0x141a03076: or rdx, rcx
    rdx = t79;

    // 0x141a03083: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3250;

    // 0x141a03087: mov rcx, qword ptr [rcx + rdx]
    rcx = v2873;

    // 0x141a03099: mov rdx, qword ptr [rbp - 8]
    rdx = v3363;

    // 0x141a0309d: mov r11, qword ptr [rcx + rdx]
    r11 = v2873;

    // 0x141a030a1: sete dl
    rdx = t80;

    // 0x141a030ae: mov rdi, r12
    rdi = v5029;

    // 0x141a030b1: xor rdi, rsi
    rdi = t81;

    // 0x141a030b4: imul rdi, rsi
    rdi = t82;

    // 0x141a030b8: mov rcx, rdi
    rcx = v5184;

    // 0x141a030bb: shr rcx, 0x3c
    rcx = t83;

    // 0x141a030bf: mov r8, rdi
    r8 = v5184;

    // 0x141a030c2: shr r8, 0x20
    r8 = t84;

    // 0x141a030c6: shr r8, cl
    r8 = t85;

    // 0x141a030d3: mov r14, qword ptr [rbp - 0x20]
    r14 = v3530;

    // 0x141a030de: xor r8, rdi
    r8 = t86;

    // 0x141a030e1: imul r8, rsi
    r8 = t87;

    // 0x141a030e5: xor r8, rax
    r8 = t88;

    // 0x141a030fa: sete sil
    rsi = t89;

    // 0x141a03103: mov r13, rsi
    r13 = v5269;

    // 0x141a03110: mov rsi, r12
    rsi = v5029;

    // 0x141a03113: xor rsi, rdx
    rsi = t90;

    // 0x141a03116: imul rsi, rdx
    rsi = t91;

    // 0x141a0311a: mov rcx, rsi
    rcx = v5289;

    // 0x141a0311d: shr rcx, 0x3c
    rcx = t92;

    // 0x141a03121: mov rdi, rsi
    rdi = v5289;

    // 0x141a03124: shr rdi, 0x20
    rdi = t93;

    // 0x141a03128: shr rdi, cl
    rdi = t94;

    // 0x141a0312b: xor rdi, rsi
    rdi = t95;

    // 0x141a0312e: imul rdi, rdx
    rdi = t96;

    // 0x141a03132: xor rdi, rax
    rdi = t97;

    // 0x141a03139: mov rax, rdi
    rax = v5329;

    // 0x141a0313c: sub rax, rbx
    rax = t98;

    // 0x141a0313f: sub rax, r9
    rax = v5349;

    // 0x141a0314c: add rdi, rax
    rdi = t99;

    // 0x141a03159: mov rsi, r11
    rsi = v5169;

    // 0x141a03163: mov rcx, rsi
    rcx = v5386;

    // 0x141a0316a: mov rax, rsi
    rax = v5386;

    // 0x141a03181: mov r10, r11
    r10 = v5169;

    // 0x141a0318b: mov rcx, r10
    rcx = v5433;

    // 0x141a03192: mov rsi, r10
    rsi = v5433;

    // 0x141a031b4: mov r8, r11
    r8 = v5169;

    // 0x141a031b7: mov r14, r11
    r14 = v5169;

    // 0x141a031c1: mov rcx, r8
    rcx = v5497;

    // 0x141a031c8: mov r10, r8
    r10 = v5497;

    // 0x141a031fa: mov r10, r15
    r10 = v4652;

    // 0x141a03200: mov r11, qword ptr [rbp - 0x30]
    r11 = v2860;

    // 0x141a0320b: add r12, rbx
    r12 = v4906;

    // 0x141a03218: sub rdx, r12
    rdx = t100;

    // 0x141a0323b: mov r11, r14
    r11 = v5488;

    // 0x141a0323e: mov r15, r14
    r15 = v5488;

    // 0x141a0324f: mov rcx, r11
    rcx = v5656;

    // 0x141a03256: mov r14, r11
    r14 = v5656;

    // 0x141a03288: mov r11, r8
    r11 = v5719;

    // 0x141a03295: mov r8, r15
    r8 = v5636;

    // 0x141a0329f: mov rcx, r8
    rcx = v5739;

    // 0x141a032a6: mov r14, r8
    r14 = v5739;

    // 0x141a032c1: mov rax, r14
    rax = v5779;

    // 0x141a032c4: sub rax, rbx
    rax = t101;

    // 0x141a032c7: sub rax, r9
    rax = v5799;

    // 0x141a032ca: sub rax, rdi
    rax = v5807;

    // 0x141a032cd: sub rax, rdx
    rax = v5815;

    // 0x141a032da: add rsi, rax
    rsi = t102;

    // 0x141a032dd: add r12, qword ptr [rbp - 0x90]
    r12 = t103;

    // 0x141a032e4: add r12, rdx
    r12 = v5841;

    // 0x141a032ea: mov r14, r10
    r14 = v5566;

    // 0x141a032f3: mov rax, qword ptr [rbp - 0x10]
    rax = v5152;

    // 0x141a032fe: add r12, rsi
    r12 = v5849;

    // 0x141a0330b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3028;

    // 0x141a0330f: imul rcx, rsi
    rcx = t104;

    // 0x141a0331d: imul rdi, rsi
    rdi = t105;

    // 0x141a03321: sub rsi, rax
    rsi = t106;

    // 0x141a03324: mov r8, qword ptr [rbp - 0x58]
    r8 = v4441;

    // 0x141a03328: imul rsi, r8
    rsi = t107;

    // 0x141a0332c: add rsi, rax
    rsi = t108;

    // 0x141a0332f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4827;

    // 0x141a03333: or rbx, qword ptr [rbp - 0x78]
    rbx = v4656;

    // 0x141a03337: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3724;

    // 0x141a0333b: sub rdx, rsi
    rdx = t109;

    // 0x141a0333e: imul rdx, rbx
    rdx = v5944;

    // 0x141a03349: sub rcx, rsi
    rcx = t110;

    // 0x141a0334c: sub rdi, rsi
    rdi = t111;

    // 0x141a0334f: lea rax, [rsi + rdx]
    rax = t112;

    // 0x141a03353: sub rcx, rdx
    rcx = t113;

    // 0x141a03356: sub rdi, rdx
    rdi = t114;

    // 0x141a03359: mov r9, r13
    r9 = v5276;

    // 0x141a03360: mov rdx, r13
    rdx = v5276;

    // 0x141a03363: mov r15, qword ptr [rbp - 0x48]
    r15 = v5124;

    // 0x141a03367: or rdx, r15
    rdx = v6016;

    // 0x141a03372: add rax, rcx
    rax = v5983;

    // 0x141a03375: sub rdi, rcx
    rdi = v5993;

    // 0x141a03378: mov rcx, r11
    rcx = v5726;

    // 0x141a0337f: mov r10, qword ptr [rbp - 8]
    r10 = v5599;

    // 0x141a03383: or rcx, r10
    rcx = v6069;

    // 0x141a0338e: add rdi, rax
    rdi = v6040;

    // 0x141a033af: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3041;

    // 0x141a033b6: sub rdx, rax
    rdx = t115;

    // 0x141a033c3: add rcx, rdx
    rcx = t116;

    // 0x141a033d3: or r15, r8
    r15 = v5919;

    // 0x141a033d6: or r15, r9
    r15 = v6150;

    // 0x141a033d9: or r15, rbx
    r15 = t117;

    // 0x141a033dc: or r10, r15
    r10 = v6164;

    // 0x141a033df: or r10, r11
    r10 = v6171;

    // 0x141a033e2: imul rcx, r10
    rcx = t118;

    // 0x141a033e6: mov rdx, r10
    rdx = v6178;

    // 0x141a033ed: add r14, rcx
    r14 = t119;

    // 0x141a033f0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5152;

    // 0x141a033f4: mov rsi, rcx
    rsi = v6210;

    // 0x141a0341c: mov rax, qword ptr [rbp - 0x40]
    rax = v2924;

    // 0x141a03420: imul rax, rdx
    rax = t120;

    // 0x141a03424: add rax, r13
    rax = t121;

    // 0x141a03431: mov rax, rcx
    rax = v6210;

    // 0x141a0347c: lea rcx, [rbx + r12 + 0x16a50]
    rcx = t122;

    // 0x141a03484: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x141a03494: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6279;

    // 0x141a034bd: or rdx, rax
    rdx = v6486;

    // 0x141a034c0: mov rax, qword ptr [rbp - 0x80]
    rax = v3056;

    // 0x141a034c4: sub rax, rdx
    rax = t123;

    // 0x141a034c7: mov r9, qword ptr [rbp - 8]
    r9 = v6178;

    // 0x141a034cb: imul rax, r9
    rax = t124;

    // 0x141a034cf: add rax, rdx
    rax = t125;

    // 0x141a034da: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3069;

    // 0x141a034de: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4029;

    // 0x141a034e5: sub rdi, rsi
    rdi = v6554;

    // 0x141a034e8: imul rdi, qword ptr [rbp - 0x98]
    rdi = v6556;

    // 0x141a0350c: add rsi, rdi
    rsi = v6564;

    // 0x141a03515: mov r11, qword ptr [rbp - 0x38]
    r11 = v6018;

    // 0x141a0351d: add rsi, rax
    rsi = v6580;

    // 0x141a03520: sub rdx, rax
    rdx = v6596;

    // 0x141a03523: mov r10, qword ptr [rbp - 0x28]
    r10 = v6071;

    // 0x141a0352b: add rdx, rsi
    rdx = v6610;

    // 0x141a03536: mov rax, qword ptr [rbp - 0xe0]
    rax = v3071;

    // 0x141a0353d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3450;

    // 0x141a03544: sub rdx, rax
    rdx = t126;

    // 0x141a0354b: add rdx, rax
    rdx = v6651;

    // 0x141a03556: mov rax, qword ptr [rbp - 0xf0]
    rax = v2903;

    // 0x141a0355d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3084;

    // 0x141a03561: add rdx, rax
    rdx = t127;

    // 0x141a03564: imul rdx, r15
    rdx = t128;

    // 0x141a0356c: sub rax, rdx
    rax = t129;

    // 0x141a0356f: add rdx, r13
    rdx = t130;

    // 0x141a03576: add rdx, rax
    rdx = v6718;

    // 0x141a03581: mov rax, qword ptr [rbp - 0xe8]
    rax = v3097;

    // 0x141a03588: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5488;

    // 0x141a0358f: sub rax, r8
    rax = t131;

    // 0x141a03592: imul rax, r9
    rax = t132;

    // 0x141a03596: add rax, r8
    rax = t133;

    // 0x141a035ab: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3015;

    // 0x141a035ba: mov rdx, rsi
    rdx = v6786;

    // 0x141a035bd: mov rdi, rsi
    rdi = v6786;

    // 0x141a035c0: sub rdx, rax
    rdx = v6800;

    // 0x141a035d0: add rsi, qword ptr [rbp - 0x20]
    rsi = t134;

    // 0x141a035d9: mov rdx, r8
    rdx = v6751;

    // 0x141a035dc: sub rdx, rax
    rdx = v6834;

    // 0x141a035df: sub rdx, rsi
    rdx = v6836;

    // 0x141a035e2: mov r8, rdx
    r8 = v6844;

    // 0x141a035f2: add rsi, rax
    rsi = v6796;

    // 0x141a035ff: add rax, rsi
    rax = v6872;

    // 0x141a03606: add rax, rdx
    rax = v6874;

    // 0x141a0361f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4856;

    // 0x141a0362c: mov rsi, rdx
    rsi = v6916;

    // 0x141a0364d: add rax, rdx
    rax = v6946;

    // 0x141a0366e: mov r9, qword ptr [rbp - 0x88]
    r9 = v3054;

    // 0x141a03685: add rdx, rax
    rdx = v7003;

    // 0x141a0369a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4441;

    // 0x141a0369e: imul rax, rsi
    rax = t135;

    // 0x141a036ac: imul rdx, rsi
    rdx = t136;

    // 0x141a036ba: add rsi, rdx
    rsi = t137;

    // 0x141a036bd: imul rsi, qword ptr [rbp - 0x78]
    rsi = v7046;

    // 0x141a036c2: sub rdx, rsi
    rdx = t138;

    // 0x141a036cf: add rdi, rdx
    rdi = t139;

    // 0x141a036d7: sub rdx, rdi
    rdx = v7058;

    // 0x141a036da: add rbx, rdx
    rbx = t140;

    // 0x141a036e1: sub rdx, rbx
    rdx = v7080;

    // 0x141a036ee: add r8, rdx
    r8 = t141;

    // 0x141a036f5: add rax, r9
    rax = t142;

    // 0x141a036f8: add rax, rsi
    rax = t143;

    // 0x141a036fb: add rax, rdi
    rax = v7130;

    // 0x141a036fe: add rax, rbx
    rax = v7138;

    // 0x141a03701: add rax, r8
    rax = v7146;

    // 0x141a0370e: add rdx, rax
    rdx = t144;

    // 0x141a03711: add rdx, rcx
    rdx = t145;

    // 0x141a0371b: pop rbp
    rbp = v2057;

    // 0x1403bf3ad: mov rsp, r12
    rsp = v6428;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6093;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6452;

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
    rsi = v6202;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6533;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6632;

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
    rbx = v6667;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6730;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6765;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bf3bd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t146;
    *(uint8_t*)0x7fff001fee4e = t147;
    *(uint8_t*)0x7fff001fee4d = t148;
    *(uint8_t*)0x7fff001fee4c = t149;
    *(uint8_t*)0x7fff001fee4b = t150;
    *(uint8_t*)0x7fff001fee4a = t151;
    *(uint8_t*)0x7fff001fee49 = t152;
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
    *(uint8_t*)0x7fff001fee77 = t153;
    *(uint8_t*)0x7fff001fee76 = t154;
    *(uint8_t*)0x7fff001fee75 = t155;
    *(uint8_t*)0x7fff001fee74 = t156;
    *(uint8_t*)0x7fff001fee73 = t157;
    *(uint8_t*)0x7fff001fee72 = t158;
    *(uint8_t*)0x7fff001fee71 = t159;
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
    *(uint8_t*)0x7fff001fee97 = t160;
    *(uint8_t*)0x7fff001fee96 = t161;
    *(uint8_t*)0x7fff001fee95 = t162;
    *(uint8_t*)0x7fff001fee94 = t163;
    *(uint8_t*)0x7fff001fee93 = t164;
    *(uint8_t*)0x7fff001fee92 = t165;
    *(uint8_t*)0x7fff001fee91 = t166;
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
    *(uint8_t*)0x7fff001feecf = t167;
    *(uint8_t*)0x7fff001feece = t168;
    *(uint8_t*)0x7fff001feecd = t169;
    *(uint8_t*)0x7fff001feecc = t170;
    *(uint8_t*)0x7fff001feecb = t171;
    *(uint8_t*)0x7fff001feeca = t172;
    *(uint8_t*)0x7fff001feec9 = t173;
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
    *(uint8_t*)0x7fff001fee27 = t174;
    *(uint8_t*)0x7fff001fee26 = t175;
    *(uint8_t*)0x7fff001fee25 = t176;
    *(uint8_t*)0x7fff001fee24 = t177;
    *(uint8_t*)0x7fff001fee23 = t178;
    *(uint8_t*)0x7fff001fee22 = t179;
    *(uint8_t*)0x7fff001fee21 = t180;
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
    *(uint8_t*)0x7fff001fef2f = t181;
    *(uint8_t*)0x7fff001fef2e = t182;
    *(uint8_t*)0x7fff001fef2d = t183;
    *(uint8_t*)0x7fff001fef2c = t184;
    *(uint8_t*)0x7fff001fef2b = t185;
    *(uint8_t*)0x7fff001fef2a = t186;
    *(uint8_t*)0x7fff001fef29 = t187;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t188;
    *(uint8_t*)0x7fff001fef3e = t189;
    *(uint8_t*)0x7fff001fef3d = t190;
    *(uint8_t*)0x7fff001fef3c = t191;
    *(uint8_t*)0x7fff001fef3b = t192;
    *(uint8_t*)0x7fff001fef3a = t193;
    *(uint8_t*)0x7fff001fef39 = t194;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t195;
    *(uint8_t*)0x7fff001fef46 = t196;
    *(uint8_t*)0x7fff001fef45 = t197;
    *(uint8_t*)0x7fff001fef44 = t198;
    *(uint8_t*)0x7fff001fef43 = t199;
    *(uint8_t*)0x7fff001fef42 = t200;
    *(uint8_t*)0x7fff001fef41 = t201;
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
    *(uint8_t*)0x7fff001fef67 = t202;
    *(uint8_t*)0x7fff001fef66 = t203;
    *(uint8_t*)0x7fff001fef65 = t204;
    *(uint8_t*)0x7fff001fef64 = t205;
    *(uint8_t*)0x7fff001fef63 = t206;
    *(uint8_t*)0x7fff001fef62 = t207;
    *(uint8_t*)0x7fff001fef61 = t208;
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
    *(uint8_t*)0x7fff001fef97 = t209;
    *(uint8_t*)0x7fff001fef96 = t210;
    *(uint8_t*)0x7fff001fef95 = t211;
    *(uint8_t*)0x7fff001fef94 = t212;
    *(uint8_t*)0x7fff001fef93 = t213;
    *(uint8_t*)0x7fff001fef92 = t214;
    *(uint8_t*)0x7fff001fef91 = t215;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t216;
    *(uint8_t*)0x7fff001fef9e = t217;
    *(uint8_t*)0x7fff001fef9d = t218;
    *(uint8_t*)0x7fff001fef9c = t219;
    *(uint8_t*)0x7fff001fef9b = t220;
    *(uint8_t*)0x7fff001fef9a = t221;
    *(uint8_t*)0x7fff001fef99 = t222;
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
    *(uint8_t*)0x7fff001fefb7 = t223;
    *(uint8_t*)0x7fff001fefb6 = t224;
    *(uint8_t*)0x7fff001fefb5 = t225;
    *(uint8_t*)0x7fff001fefb4 = t226;
    *(uint8_t*)0x7fff001fefb3 = t227;
    *(uint8_t*)0x7fff001fefb2 = t228;
    *(uint8_t*)0x7fff001fefb1 = t229;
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

    // 0x14043fe74: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419933d5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419933e6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a028ed: push rbp
    *(uint8_t*)0x7fff001fee37 = t202;
    *(uint8_t*)0x7fff001fee36 = t203;
    *(uint8_t*)0x7fff001fee35 = t204;
    *(uint8_t*)0x7fff001fee34 = t205;
    *(uint8_t*)0x7fff001fee33 = t206;
    *(uint8_t*)0x7fff001fee32 = t207;
    *(uint8_t*)0x7fff001fee31 = t208;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a02914: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x781eeb01be8abea8;

    // 0x141a02975: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xeb;
    *(uint8_t*)0x7fff001fed6e = 0x3e;
    *(uint8_t*)0x7fff001fed6d = 0xf9;
    *(uint8_t*)0x7fff001fed6c = 0x6;
    *(uint8_t*)0x7fff001fed6b = 0xb4;
    *(uint8_t*)0x7fff001fed6a = 0xe6;
    *(uint8_t*)0x7fff001fed69 = 0x82;
    *(uint64_t*)0x7fff001fed68 = v2883;

    // 0x141a02989: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x4b;
    *(uint8_t*)0x7fff001fed46 = 0x2;
    *(uint8_t*)0x7fff001fed45 = 0xc;
    *(uint8_t*)0x7fff001fed44 = 0x48;
    *(uint8_t*)0x7fff001fed43 = 0x3;
    *(uint8_t*)0x7fff001fed42 = 0x5c;
    *(uint8_t*)0x7fff001fed41 = 0xeb;
    *(uint64_t*)0x7fff001fed40 = v2903;

    // 0x141a02998: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t230;
    *(uint8_t*)0x7fff001fedf6 = t231;
    *(uint8_t*)0x7fff001fedf5 = t232;
    *(uint8_t*)0x7fff001fedf4 = t233;
    *(uint8_t*)0x7fff001fedf3 = t234;
    *(uint8_t*)0x7fff001fedf2 = t235;
    *(uint8_t*)0x7fff001fedf1 = t236;
    *(uint64_t*)0x7fff001fedf0 = v2924;

    // 0x141a029d7: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141a029e1: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x351f97ae592fd352;

    // 0x141a029eb: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x36;
    *(uint8_t*)0x7fff001feda6 = 0x23;
    *(uint8_t*)0x7fff001feda5 = 0xf0;
    *(uint8_t*)0x7fff001feda4 = 0xf3;
    *(uint8_t*)0x7fff001feda3 = 0xd5;
    *(uint8_t*)0x7fff001feda2 = 0xd6;
    *(uint8_t*)0x7fff001feda1 = 0xed;
    *(uint64_t*)0x7fff001feda0 = v3015;

    // 0x141a029f6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t237;
    *(uint8_t*)0x7fff001fedfe = t238;
    *(uint8_t*)0x7fff001fedfd = t239;
    *(uint8_t*)0x7fff001fedfc = t240;
    *(uint8_t*)0x7fff001fedfb = t241;
    *(uint8_t*)0x7fff001fedfa = t242;
    *(uint8_t*)0x7fff001fedf9 = t243;
    *(uint64_t*)0x7fff001fedf8 = v3028;

    // 0x141a02a01: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t244;
    *(uint8_t*)0x7fff001fed76 = t245;
    *(uint8_t*)0x7fff001fed75 = t246;
    *(uint8_t*)0x7fff001fed74 = t247;
    *(uint8_t*)0x7fff001fed73 = t248;
    *(uint8_t*)0x7fff001fed72 = t249;
    *(uint8_t*)0x7fff001fed71 = t250;
    *(uint64_t*)0x7fff001fed70 = v3041;

    // 0x141a02a16: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t251;
    *(uint8_t*)0x7fff001fedb6 = t252;
    *(uint8_t*)0x7fff001fedb5 = t253;
    *(uint8_t*)0x7fff001fedb4 = t254;
    *(uint8_t*)0x7fff001fedb3 = t255;
    *(uint8_t*)0x7fff001fedb2 = t256;
    *(uint8_t*)0x7fff001fedb1 = t257;
    *(uint64_t*)0x7fff001fedb0 = v3056;

    // 0x141a02a28: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t258;
    *(uint8_t*)0x7fff001fed56 = t259;
    *(uint8_t*)0x7fff001fed55 = t260;
    *(uint8_t*)0x7fff001fed54 = t261;
    *(uint8_t*)0x7fff001fed53 = t262;
    *(uint8_t*)0x7fff001fed52 = t263;
    *(uint8_t*)0x7fff001fed51 = t264;
    *(uint64_t*)0x7fff001fed50 = v3071;

    // 0x141a02a36: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t265;
    *(uint8_t*)0x7fff001fedc6 = t266;
    *(uint8_t*)0x7fff001fedc5 = t267;
    *(uint8_t*)0x7fff001fedc4 = t268;
    *(uint8_t*)0x7fff001fedc3 = t269;
    *(uint8_t*)0x7fff001fedc2 = t270;
    *(uint8_t*)0x7fff001fedc1 = t271;
    *(uint64_t*)0x7fff001fedc0 = v3084;

    // 0x141a02a41: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t272;
    *(uint8_t*)0x7fff001fed4e = t273;
    *(uint8_t*)0x7fff001fed4d = t274;
    *(uint8_t*)0x7fff001fed4c = t275;
    *(uint8_t*)0x7fff001fed4b = t276;
    *(uint8_t*)0x7fff001fed4a = t277;
    *(uint8_t*)0x7fff001fed49 = t278;
    *(uint64_t*)0x7fff001fed48 = v3097;

    // 0x141a02a48: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fed3f = 0x4d;
    *(uint8_t*)0x7fff001fed3e = 0x6f;
    *(uint8_t*)0x7fff001fed3d = 0x4;
    *(uint8_t*)0x7fff001fed3c = 0x66;
    *(uint8_t*)0x7fff001fed3b = 0x81;
    *(uint8_t*)0x7fff001fed3a = 0xb;
    *(uint8_t*)0x7fff001fed39 = 0x2;
    *(uint64_t*)0x7fff001fed38 = v2873;

    // 0x141a02a95: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3054;

    // 0x141a02a9f: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2860;

    // 0x141a02aaa: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3250;

    // 0x141a02aff: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3363;

    // 0x141a02b3e: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xc665e6a84f369ee0;

    // 0x141a02b41: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x5e;
    *(uint8_t*)0x7fff001fede6 = 0xf8;
    *(uint8_t*)0x7fff001fede5 = 0x5e;
    *(uint8_t*)0x7fff001fede4 = 0x1d;
    *(uint8_t*)0x7fff001fede3 = 0x7a;
    *(uint8_t*)0x7fff001fede2 = 0x11;
    *(uint8_t*)0x7fff001fede1 = 0xd4;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x141a02b49: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x4d;
    *(uint8_t*)0x7fff001fed66 = 0x6f;
    *(uint8_t*)0x7fff001fed65 = 0x4;
    *(uint8_t*)0x7fff001fed64 = 0x66;
    *(uint8_t*)0x7fff001fed63 = 0x81;
    *(uint8_t*)0x7fff001fed62 = 0xb;
    *(uint8_t*)0x7fff001fed61 = 0x2;
    *(uint64_t*)0x7fff001fed60 = v3450;

    // 0x141a02b54: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3463;

    // 0x141a02b7b: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3530;

    // 0x141a02bab: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3069;

    // 0x141a02c27: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a02c30: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a02c59: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3724;

    // 0x141a02c73: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a02c7b: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a02c95: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a02cbf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xeb;
    *(uint8_t*)0x7fff001fed7e = 0x4b;
    *(uint8_t*)0x7fff001fed7d = 0x40;
    *(uint8_t*)0x7fff001fed7c = 0x64;
    *(uint8_t*)0x7fff001fed7b = 0x2f;
    *(uint8_t*)0x7fff001fed7a = 0x32;
    *(uint8_t*)0x7fff001fed79 = 0x5f;
    *(uint64_t*)0x7fff001fed78 = v4029;

    // 0x141a02e1a: cmp r9, rax
    *(bytes<0>*)<sym> = t279;

    // 0x141a02e25: and eax, esi
    *(bytes<0>*)<sym> = t280;

    // 0x141a02e2a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t281;
    *(uint8_t*)0x7fff001fedde = t282;
    *(uint8_t*)0x7fff001feddd = t283;
    *(uint8_t*)0x7fff001feddc = t284;
    *(uint8_t*)0x7fff001feddb = t285;
    *(uint8_t*)0x7fff001fedda = t286;
    *(uint8_t*)0x7fff001fedd9 = t287;
    *(uint64_t*)0x7fff001fedd8 = v4441;

    // 0x141a02ee4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4656;

    // 0x141a02f40: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1622ba84d6774d85;

    // 0x141a02f76: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4827;

    // 0x141a02f84: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xe2;
    *(uint8_t*)0x7fff001fed86 = 0x24;
    *(uint8_t*)0x7fff001fed85 = 0x9a;
    *(uint8_t*)0x7fff001fed84 = 0x86;
    *(uint8_t*)0x7fff001fed83 = 0xef;
    *(uint8_t*)0x7fff001fed82 = 0x6b;
    *(uint8_t*)0x7fff001fed81 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v4856;

    // 0x141a0306e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5124;

    // 0x141a0308b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x4d;
    *(uint8_t*)0x7fff001fee26 = 0x6f;
    *(uint8_t*)0x7fff001fee25 = 0x4;
    *(uint8_t*)0x7fff001fee24 = 0x66;
    *(uint8_t*)0x7fff001fee23 = 0x81;
    *(uint8_t*)0x7fff001fee22 = 0xb;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v5152;

    // 0x141a030d7: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v4087;

    // 0x141a030f2: cmp r8, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x141a03135: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t289;
    *(uint8_t*)0x7fff001fee16 = t290;
    *(uint8_t*)0x7fff001fee15 = t291;
    *(uint8_t*)0x7fff001fee14 = t292;
    *(uint8_t*)0x7fff001fee13 = t293;
    *(uint8_t*)0x7fff001fee12 = t294;
    *(uint8_t*)0x7fff001fee11 = t295;
    *(uint64_t*)0x7fff001fee10 = v5329;

    // 0x141a0321f: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5599;

    // 0x141a03241: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x4d;
    *(uint8_t*)0x7fff001fed8e = 0x6f;
    *(uint8_t*)0x7fff001fed8d = 0x4;
    *(uint8_t*)0x7fff001fed8c = 0x66;
    *(uint8_t*)0x7fff001fed8b = 0x81;
    *(uint8_t*)0x7fff001fed8a = 0xb;
    *(uint8_t*)0x7fff001fed89 = 0x2;
    *(uint64_t*)0x7fff001fed88 = v5488;

    // 0x141a03274: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x82d3517d38bc8333;

    // 0x141a032ba: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xef;
    *(uint8_t*)0x7fff001fed96 = 0xef;
    *(uint8_t*)0x7fff001fed95 = 0xab;
    *(uint8_t*)0x7fff001fed94 = 0xeb;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0x72;
    *(uint8_t*)0x7fff001fed91 = 0x9;
    *(uint64_t*)0x7fff001fed90 = v5779;

    // 0x141a03342: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5935;

    // 0x141a0335c: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5276;

    // 0x141a0336a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6018;

    // 0x141a0337b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5726;

    // 0x141a03386: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6071;

    // 0x141a033e9: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t296;
    *(uint8_t*)0x7fff001fee2e = t297;
    *(uint8_t*)0x7fff001fee2d = t298;
    *(uint8_t*)0x7fff001fee2c = t299;
    *(uint8_t*)0x7fff001fee2b = t300;
    *(uint8_t*)0x7fff001fee2a = t301;
    *(uint8_t*)0x7fff001fee29 = t302;
    *(uint64_t*)0x7fff001fee28 = v6178;

    // 0x141a03427: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t303;
    *(uint8_t*)0x7fff001fedf6 = t304;
    *(uint8_t*)0x7fff001fedf5 = t305;
    *(uint8_t*)0x7fff001fedf4 = t306;
    *(uint8_t*)0x7fff001fedf3 = t307;
    *(uint8_t*)0x7fff001fedf2 = t308;
    *(uint8_t*)0x7fff001fedf1 = t309;
    *(uint64_t*)0x7fff001fedf0 = v6279;

    // 0x141a03449: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a0345a: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xf4800000;

    // 0x141a03462: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0xb800000;

    // 0x141a0346f: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x80000;

    // 0x141a0348b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t310;
    *(uint8_t*)0x7fff001fee46 = t311;
    *(uint8_t*)0x7fff001fee45 = t312;
    *(uint8_t*)0x7fff001fee44 = t313;
    *(uint8_t*)0x7fff001fee43 = t314;
    *(uint8_t*)0x7fff001fee42 = t315;
    *(uint8_t*)0x7fff001fee41 = t316;
    *(uint64_t*)0x7fff001fee40 = v6426;

    // 0x141a0348f: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
    *(uint64_t*)0x7fff001fee48 = v6093;

    // 0x141a03498: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t324;
    *(uint8_t*)0x7fff001fee76 = t325;
    *(uint8_t*)0x7fff001fee75 = t326;
    *(uint8_t*)0x7fff001fee74 = t327;
    *(uint8_t*)0x7fff001fee73 = t328;
    *(uint8_t*)0x7fff001fee72 = t329;
    *(uint8_t*)0x7fff001fee71 = t330;
    *(uint64_t*)0x7fff001fee70 = v6452;

    // 0x141a0349d: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t331;
    *(uint8_t*)0x7fff001feece = t332;
    *(uint8_t*)0x7fff001feecd = t333;
    *(uint8_t*)0x7fff001feecc = t334;
    *(uint8_t*)0x7fff001feecb = t335;
    *(uint8_t*)0x7fff001feeca = t336;
    *(uint8_t*)0x7fff001feec9 = t337;
    *(uint64_t*)0x7fff001feec8 = v6202;

    // 0x141a034d2: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t338;
    *(uint8_t*)0x7fff001fef2e = t339;
    *(uint8_t*)0x7fff001fef2d = t340;
    *(uint8_t*)0x7fff001fef2c = t341;
    *(uint8_t*)0x7fff001fef2b = t342;
    *(uint8_t*)0x7fff001fef2a = t343;
    *(uint8_t*)0x7fff001fef29 = t344;
    *(uint64_t*)0x7fff001fef28 = v6533;

    // 0x141a0352e: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xeb;
    *(uint8_t*)0x7fff001fef36 = 0x4b;
    *(uint8_t*)0x7fff001fef35 = 0x40;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0x2f;
    *(uint8_t*)0x7fff001fef32 = 0x32;
    *(uint8_t*)0x7fff001fef31 = 0x5f;
    *(uint64_t*)0x7fff001fef30 = v6632;

    // 0x141a0354e: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t345;
    *(uint8_t*)0x7fff001fef96 = t346;
    *(uint8_t*)0x7fff001fef95 = t347;
    *(uint8_t*)0x7fff001fef94 = t348;
    *(uint8_t*)0x7fff001fef93 = t349;
    *(uint8_t*)0x7fff001fef92 = t350;
    *(uint8_t*)0x7fff001fef91 = t351;
    *(uint64_t*)0x7fff001fef90 = v6667;

    // 0x141a03579: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t352;
    *(uint8_t*)0x7fff001fef9e = t353;
    *(uint8_t*)0x7fff001fef9d = t354;
    *(uint8_t*)0x7fff001fef9c = t355;
    *(uint8_t*)0x7fff001fef9b = t356;
    *(uint8_t*)0x7fff001fef9a = t357;
    *(uint8_t*)0x7fff001fef99 = t358;
    *(uint64_t*)0x7fff001fef98 = v6730;

    // 0x141a03599: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
    *(uint64_t*)0x7fff001fefb0 = v6765;

    // 0x141a03609: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa7;
    *(uint8_t*)0x7fff001fefde = 0x3;
    *(uint8_t*)0x7fff001fefdd = 0x31;
    *(uint8_t*)0x7fff001fefdc = 0xa6;
    *(uint8_t*)0x7fff001fefdb = 0x50;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0xb7;
    *(uint64_t*)0x7fff001fefd8 = v6886;

    // 0x141a03650: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x75;
    *(uint8_t*)0x7fff001fefe6 = 0x2d;
    *(uint8_t*)0x7fff001fefe5 = 0x38;
    *(uint8_t*)0x7fff001fefe4 = 0x8d;
    *(uint8_t*)0x7fff001fefe3 = 0xcb;
    *(uint8_t*)0x7fff001fefe2 = 0xe4;
    *(uint8_t*)0x7fff001fefe1 = 0x7e;
    *(uint64_t*)0x7fff001fefe0 = v6958;

    // 0x141a03688: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0x5f;
    *(uint64_t*)0x7fff001fefe8 = v7011;

    // 0x1403bf3b0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1403bf3b5;

    // 0x1403bf3bd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1403bf3c1;

    // 0xeb4b40642f3277bf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = 0xc3;
```
