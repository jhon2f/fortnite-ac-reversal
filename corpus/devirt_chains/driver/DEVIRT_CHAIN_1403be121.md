# Devirtualized pseudocode — chain driver_1403be121

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403be121` |
| seed | `0xd6b35bce89ec9c50` |
| insns_emulated | `2864` |
| expected_insns | `705` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc23adf5e4977860c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 703 |
| raw mem_writes | 5126 |
| stmts after lifting | 1773 |
| constant-only writes before fold | 1014 |
| constant-only writes after fold  | 1014 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 444 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x157bc917de89a709
   rdx = 0xc23adf5e497775e0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc23adf5e4977860e
```

## CSE common sub-expressions

```
    t1 = (v3662 ^ v3660)
    t2 = (v3664 * v3660)
    t3 = (v3675 >> 0x3c)
    t4 = (v3684 >> 0x20)
    t5 = (v3686 >> (zext<64>(extract<7:0>(v3677)) & 0x3f))
    t6 = (v3693 ^ v3671)
    t7 = (v3822 * v3660)
    t8 = (v3835 ^ v3833)
    t9 = (v3837 * v3833)
   t10 = (v3848 >> 0x3c)
   t11 = (v3857 >> 0x20)
   t12 = (v3859 >> (zext<64>(extract<7:0>(v3850)) & 0x3f))
   t13 = (v3866 ^ v3844)
   t14 = (v3873 * v3833)
   t15 = (v3880 ^ v3829)
   t16 = (v3944 ^ v3937)
   t17 = concat(0x0, ((v3958 == 0) ? 0x1 : 0x0))
   t18 = (v3975 ^ v3973)
   t19 = (v3977 * v3973)
   t20 = (v3988 >> 0x3c)
   t21 = (v3997 >> 0x20)
   t22 = (v3999 >> (zext<64>(extract<7:0>(v3990)) & 0x3f))
   t23 = (v4006 ^ v3984)
   t24 = (v4013 * v3973)
   t25 = (v4020 ^ v3829)
   t26 = (v4031 ^ v4024)
   t27 = concat(0x0, ((v4045 == 0) ? 0x1 : 0x0))
   t28 = (v4040 | v3953)
   t29 = concat(extract<63:8>(v3953), ((v4065 == 1) ? 0x1 : 0x0))
   t30 = (v4071 ^ v4069)
   t31 = (v4073 * v4069)
   t32 = (v4084 >> 0x3c)
   t33 = (v4093 >> 0x20)
   t34 = (v4095 >> (zext<64>(extract<7:0>(v4086)) & 0x3f))
   t35 = (v4102 ^ v4080)
   t36 = (v4115 * v4069)
   t37 = (v4122 ^ v3829)
   t38 = concat(0x0, ((v4164 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v4164 == 1) ? 0x1 : 0x0))
   t40 = (v4185 ^ v4183)
   t41 = (v4187 * v4183)
   t42 = (v4198 >> 0x3c)
   t43 = (v4207 >> 0x20)
   t44 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t45 = (v4216 ^ v4194)
   t46 = (v4243 * v4183)
   t47 = (v4250 ^ v3829)
   t48 = (v4279 + v4271)
   t49 = (v4303 ^ v4301)
   t50 = (v4305 * v4301)
   t51 = (v4316 >> 0x3c)
   t52 = (v4325 >> 0x20)
   t53 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
   t54 = (v4343 ^ v4341)
   t55 = (v4345 * v4341)
   t56 = (v4356 >> 0x3c)
   t57 = (v4365 >> 0x20)
   t58 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t59 = (v4334 ^ v4312)
   t60 = (v4381 * v4301)
   t61 = (v4374 ^ v4352)
   t62 = (v4392 * v4341)
   t63 = (v4399 ^ v4388)
   t64 = (v4410 ^ v4403)
   t65 = (v4421 ^ v4419)
   t66 = (v4423 * v4419)
   t67 = (v4434 >> 0x3c)
   t68 = (v4443 >> 0x20)
   t69 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t70 = (v4452 ^ v4430)
   t71 = (v4459 * v4419)
   t72 = (v4466 ^ v4388)
   t73 = (v4477 ^ v4470)
   t74 = (v4479 | v4412)
   t75 = concat(extract<63:8>(v4412), ((v4529 == 1) ? 0x1 : 0x0))
   t76 = (v4535 ^ v4533)
   t77 = (v4537 * v4533)
   t78 = (v4548 >> 0x3c)
   t79 = (v4557 >> 0x20)
   t80 = (v4559 >> (zext<64>(extract<7:0>(v4550)) & 0x3f))
   t81 = concat(extract<63:8>(v4412), 0x0)
   t82 = (v4566 ^ v4544)
   t83 = (v4580 * v4533)
   t84 = (v4587 ^ v4388)
   t85 = concat(0x0, ((v4613 == 1) ? 0x1 : 0x0))
   t86 = (v4621 ^ v4619)
   t87 = (v4623 * v4619)
   t88 = (v4634 >> 0x3c)
   t89 = (v4643 >> 0x20)
   t90 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
   t91 = (v4652 ^ v4630)
   t92 = (v4681 * v4619)
   t93 = (v4688 ^ v4388)
   t94 = (v4715 + v4707)
   t95 = (v4738 ^ v4736)
   t96 = (v4740 * v4736)
   t97 = (v4751 >> 0x3c)
   t98 = (v4760 >> 0x20)
   t99 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
  t100 = (v4769 ^ v4747)
  t101 = (v4785 ^ v4783)
  t102 = (v4787 * v4783)
  t103 = (v4798 >> 0x3c)
  t104 = (v4807 >> 0x20)
  t105 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
  t106 = (v4776 * v4736)
  t107 = (v4816 ^ v4794)
  t108 = (v4827 * v4783)
  t109 = (v4823 ^ v4834)
  t110 = (v4847 ^ v4845)
  t111 = (v4849 * v4845)
  t112 = (v4860 >> 0x3c)
  t113 = (v4869 >> 0x20)
  t114 = (v4871 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
  t115 = (v4885 ^ v4838)
  t116 = (v4878 ^ v4856)
  t117 = (v4894 * v4845)
  t118 = (v4901 ^ v4834)
  t119 = (v4912 ^ v4905)
  t120 = (v4914 | v4887)
  t121 = concat(0x0, ((v4967 == 1) ? 0x1 : 0x0))
  t122 = (v4973 ^ v4971)
  t123 = (v4975 * v4971)
  t124 = (v4986 >> 0x3c)
  t125 = (v4995 >> 0x20)
  t126 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
  t127 = (v5004 ^ v4982)
  t128 = (v5018 * v4971)
  t129 = (v5025 ^ v4834)
  t130 = concat(0x0, ((v5051 == 1) ? 0x1 : 0x0))
  t131 = (v3658 ^ v5074)
  t132 = (v5076 * v5074)
  t133 = (v5087 >> 0x3c)
  t134 = (v5096 >> 0x20)
  t135 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
  t136 = (v5105 ^ v5083)
  t137 = (v5132 * v5074)
  t138 = (v5139 ^ v4834)
  t139 = (v5195 + v5187)
  t140 = zext<?>(v5267)
  t141 = concat(extract<63:8>(v5268), (((v4164 == 0) ? 0x1 : 0x0) | ((v4045 == 0) ? 0x1 : 0x0)))
  t142 = (v5265 | v5279)
  t143 = (v5281 | v5270)
  t144 = (v5288 | v5295)
  t145 = zext<?>(v5306)
  t146 = concat(extract<63:8>(v5307), (((v3958 == 0) ? 0x1 : 0x0) | 0x1))
  t147 = (v5329 + v4254)
  t148 = concat(extract<63:8>(v5307), ((((v3958 == 0) ? 0x1 : 0x0) | 0x1) | (((v4164 == 0) ? 0x1 : 0x0) | ((v4045 == 0) ? 0x1 : 0x0))))
  t149 = concat(extract<63:8>(v5307), (((((v3958 == 0) ? 0x1 : 0x0) | 0x1) | (((v4164 == 0) ? 0x1 : 0x0) | ((v4045 == 0) ? 0x1 : 0x0))) & 0x1))
  t150 = zext<?>(v5362)
  t151 = (v5654 - v5652)
  t152 = (v5787 * v5785)
  t153 = (v5793 + v5789)
  t154 = (v5795 * v3750)
  t155 = concat(extract<63:8>(v5789), 0x0)
  t156 = concat(extract<63:8>(v5789), 0x1)
  t157 = (v5827 - v5829)
  t158 = (v5855 + v5829)
  t159 = (v5882 - v5880)
  t160 = (v5968 + v5966)
  t161 = (v5990 + v5988)
  t162 = (v6290 * v6288)
  t163 = (v6296 >> 0x20)
  t164 = (v6305 >> 0x3c)
  t165 = (v6298 >> (zext<64>(extract<7:0>(v6307)) & 0x3f))
  t166 = (v6314 ^ v6292)
  t167 = (v6321 * v6288)
  t168 = (v6328 ^ v6286)
  t169 = concat(extract<63:8>(v6226), vip_ctx_208)
  t170 = (v6343 * v6332)
  t171 = (v6349 ^ v6286)
  t172 = (v6351 ^ v6345)
  t173 = (v6365 * v6332)
  t174 = (v6371 - v6367)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2050)
  t183 = extract<55:48>(v2050)
  t184 = extract<47:40>(v2050)
  t185 = extract<39:32>(v2050)
  t186 = extract<31:24>(v2050)
  t187 = extract<23:16>(v2050)
  t188 = extract<15:8>(v2050)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2058)
  t197 = extract<55:48>(v2058)
  t198 = extract<47:40>(v2058)
  t199 = extract<39:32>(v2058)
  t200 = extract<31:24>(v2058)
  t201 = extract<23:16>(v2058)
  t202 = extract<15:8>(v2058)
  t203 = extract<63:56>(v2056)
  t204 = extract<55:48>(v2056)
  t205 = extract<47:40>(v2056)
  t206 = extract<39:32>(v2056)
  t207 = extract<31:24>(v2056)
  t208 = extract<23:16>(v2056)
  t209 = extract<15:8>(v2056)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2053)
  t218 = extract<55:48>(v2053)
  t219 = extract<47:40>(v2053)
  t220 = extract<39:32>(v2053)
  t221 = extract<31:24>(v2053)
  t222 = extract<23:16>(v2053)
  t223 = extract<15:8>(v2053)
  t224 = extract<63:56>(v2055)
  t225 = extract<55:48>(v2055)
  t226 = extract<47:40>(v2055)
  t227 = extract<39:32>(v2055)
  t228 = extract<31:24>(v2055)
  t229 = extract<23:16>(v2055)
  t230 = extract<15:8>(v2055)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2403)
  t239 = extract<55:48>(v2403)
  t240 = extract<47:40>(v2403)
  t241 = extract<39:32>(v2403)
  t242 = extract<31:24>(v2403)
  t243 = extract<23:16>(v2403)
  t244 = extract<15:8>(v2403)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v3724)
  t260 = extract<55:48>(v3724)
  t261 = extract<47:40>(v3724)
  t262 = extract<39:32>(v3724)
  t263 = extract<31:24>(v3724)
  t264 = extract<23:16>(v3724)
  t265 = extract<15:8>(v3724)
  t266 = extract<63:56>(v3750)
  t267 = extract<55:48>(v3750)
  t268 = extract<47:40>(v3750)
  t269 = extract<39:32>(v3750)
  t270 = extract<31:24>(v3750)
  t271 = extract<23:16>(v3750)
  t272 = extract<15:8>(v3750)
  t273 = extract<63:56>(v3763)
  t274 = extract<55:48>(v3763)
  t275 = extract<47:40>(v3763)
  t276 = extract<39:32>(v3763)
  t277 = extract<31:24>(v3763)
  t278 = extract<23:16>(v3763)
  t279 = extract<15:8>(v3763)
  t280 = extract<63:56>(v3776)
  t281 = extract<55:48>(v3776)
  t282 = extract<47:40>(v3776)
  t283 = extract<39:32>(v3776)
  t284 = extract<31:24>(v3776)
  t285 = extract<23:16>(v3776)
  t286 = extract<15:8>(v3776)
  t287 = (v4135 - v4142)
  t288 = (v4591 - v4598)
  t289 = (v5029 - v5036)
  t290 = extract<63:56>(v5143)
  t291 = extract<55:48>(v5143)
  t292 = extract<47:40>(v5143)
  t293 = extract<39:32>(v5143)
  t294 = extract<31:24>(v5143)
  t295 = extract<23:16>(v5143)
  t296 = extract<15:8>(v5143)
  t297 = extract<31:0>(v5265)
  t298 = extract<31:0>(v5295)
  t299 = (((((v3958 == 0) ? 0x1 : 0x0) | 0x1) | (((v4164 == 0) ? 0x1 : 0x0) | ((v4045 == 0) ? 0x1 : 0x0))) & 0x1)
  t300 = zext<?>(v5361)
  t301 = extract<63:56>(v5408)
  t302 = extract<55:48>(v5408)
  t303 = extract<47:40>(v5408)
  t304 = extract<39:32>(v5408)
  t305 = extract<31:24>(v5408)
  t306 = extract<23:16>(v5408)
  t307 = extract<15:8>(v5408)
  t308 = extract<63:56>(v5668)
  t309 = extract<55:48>(v5668)
  t310 = extract<47:40>(v5668)
  t311 = extract<39:32>(v5668)
  t312 = extract<31:24>(v5668)
  t313 = extract<23:16>(v5668)
  t314 = extract<15:8>(v5668)
  t315 = extract<63:56>(v5803)
  t316 = extract<55:48>(v5803)
  t317 = extract<47:40>(v5803)
  t318 = extract<39:32>(v5803)
  t319 = extract<31:24>(v5803)
  t320 = extract<23:16>(v5803)
  t321 = extract<15:8>(v5803)
  t322 = extract<63:56>(v5859)
  t323 = extract<55:48>(v5859)
  t324 = extract<47:40>(v5859)
  t325 = extract<39:32>(v5859)
  t326 = extract<31:24>(v5859)
  t327 = extract<23:16>(v5859)
  t328 = extract<15:8>(v5859)
  t329 = extract<63:56>(v6196)
  t330 = extract<55:48>(v6196)
  t331 = extract<47:40>(v6196)
  t332 = extract<39:32>(v6196)
  t333 = extract<31:24>(v6196)
  t334 = extract<23:16>(v6196)
  t335 = extract<15:8>(v6196)
  t336 = extract<63:56>(v6226)
  t337 = extract<55:48>(v6226)
  t338 = extract<47:40>(v6226)
  t339 = extract<39:32>(v6226)
  t340 = extract<31:24>(v6226)
  t341 = extract<23:16>(v6226)
  t342 = extract<15:8>(v6226)
  t343 = extract<7:0>(v6367)
  t344 = (0x2 * extract<7:0>(v6367))
  t345 = (0x3 * extract<7:0>(v6367))
  t346 = (0x4 * extract<7:0>(v6367))
  t347 = (0x5 * extract<7:0>(v6367))
  t348 = (0x6 * extract<7:0>(v6367))
  t349 = (0x7 * extract<7:0>(v6367))
  t350 = (0x8 * extract<7:0>(v6367))
  t351 = (0x9 * extract<7:0>(v6367))
  t352 = (0xa * extract<7:0>(v6367))
  t353 = (0xb * extract<7:0>(v6367))
  t354 = (0xc * extract<7:0>(v6367))
  t355 = (0xd * extract<7:0>(v6367))
  t356 = (0xe * extract<7:0>(v6367))
  t357 = (0xf * extract<7:0>(v6367))
  t358 = (0x10 * extract<7:0>(v6367))
  t359 = (0x11 * extract<7:0>(v6367))
  t360 = (0x12 * extract<7:0>(v6367))
  t361 = (0x13 * extract<7:0>(v6367))
  t362 = (0x14 * extract<7:0>(v6367))
  t363 = (0x15 * extract<7:0>(v6367))
  t364 = (0x16 * extract<7:0>(v6367))
  t365 = (0x17 * extract<7:0>(v6367))
  t366 = (0x18 * extract<7:0>(v6367))
  t367 = (0x19 * extract<7:0>(v6367))
  t368 = (0x1a * extract<7:0>(v6367))
  t369 = (0x1b * extract<7:0>(v6367))
  t370 = (0x1c * extract<7:0>(v6367))
  t371 = (0x1d * extract<7:0>(v6367))
  t372 = (0x1e * extract<7:0>(v6367))
  t373 = (0x1f * extract<7:0>(v6367))
  t374 = (0x20 * extract<7:0>(v6367))
  t375 = (0x21 * extract<7:0>(v6367))
  t376 = (0x22 * extract<7:0>(v6367))
  t377 = (0x23 * extract<7:0>(v6367))
  t378 = (0x24 * extract<7:0>(v6367))
  t379 = (0x25 * extract<7:0>(v6367))
  t380 = (0x26 * extract<7:0>(v6367))
  t381 = (0x27 * extract<7:0>(v6367))
  t382 = (0x28 * extract<7:0>(v6367))
  t383 = (0x29 * extract<7:0>(v6367))
  t384 = (0x2a * extract<7:0>(v6367))
  t385 = (0x2b * extract<7:0>(v6367))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417f1032: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416526ed: mov rbp, rsp
    rbp = v2770;

    // 0x1416526f7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1416526ff: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141652727: mov r10, rsi
    r10 = v2822;

    // 0x141652741: mov rdi, rsi
    rdi = v2854;

    // 0x14165274f: mov rsi, rcx
    rsi = v2869;

    // 0x141652752: mov r11, rcx
    r11 = v2869;

    // 0x141652768: mov rsi, rcx
    rsi = v2893;

    // 0x141652783: mov rbx, r8
    rbx = v2924;

    // 0x141652796: sub r8, rsi
    r8 = v2937;

    // 0x1416527aa: mov r14, rbx
    r14 = v2926;

    // 0x1416527d7: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1416527df: sub rcx, rsi
    rcx = v2893;

    // 0x1416527e2: sub rcx, rdi
    rcx = v3023;

    // 0x1416527e9: add rdx, rsi
    rdx = v3013;

    // 0x1416527ec: add rdx, rdi
    rdx = v3043;

    // 0x1416527ef: add rdx, rcx
    rdx = v3051;

    // 0x141652834: add rdi, rsi
    rdi = v3128;

    // 0x141652852: mov rdi, r11
    rdi = v2873;

    // 0x141652855: mov rcx, r11
    rcx = v2873;

    // 0x141652868: mov rcx, r10
    rcx = v2824;

    // 0x14165286b: or rcx, r14
    rcx = v3205;

    // 0x14165286e: imul r11, rcx
    r11 = v3197;

    // 0x141652882: mov rcx, r8
    rcx = v3021;

    // 0x141652898: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1416528aa: mov rbx, rcx
    rbx = v3263;

    // 0x1416528ad: mov r13, rcx
    r13 = v3263;

    // 0x1416528b0: xor rbx, rax
    rbx = v3265;

    // 0x1416528b7: mov rcx, rbx
    rcx = v3278;

    // 0x1416528be: mov rdi, rbx
    rdi = v3278;

    // 0x1416528d2: mov r10, r12
    r10 = v2673;

    // 0x1416528d5: mov r12, r13
    r12 = v3269;

    // 0x1416528d8: xor r12, r15
    r12 = v3307;

    // 0x1416528df: mov rcx, r12
    rcx = v3320;

    // 0x1416528e6: mov rsi, r12
    rsi = v3320;

    // 0x1416528ed: shr rsi, cl
    rsi = v3335;

    // 0x141652918: mov rbx, r13
    rbx = v3269;

    // 0x14165291b: xor rbx, rdi
    rbx = v3388;

    // 0x141652922: mov rcx, rbx
    rcx = v3399;

    // 0x141652929: mov r15, rbx
    r15 = v3399;

    // 0x141652954: mov r15, r13
    r15 = v3269;

    // 0x14165295b: xor r15, rbx
    r15 = v3455;

    // 0x141652962: mov rcx, r15
    rcx = v3477;

    // 0x141652969: mov r12, r15
    r12 = v3477;

    // 0x141652970: shr r12, cl
    r12 = v3492;

    // 0x1416529b0: mov r12, r13
    r12 = v3269;

    // 0x1416529b3: xor r12, rdi
    r12 = v3581;

    // 0x1416529ba: mov rcx, r12
    rcx = v3592;

    // 0x1416529c1: mov r13, r12
    r13 = v3592;

    // 0x1416529e7: mov rdi, qword ptr [r10 + 0x50]
    rdi = v2054;

    // 0x1416529f5: mov r13, rdi
    r13 = v3658;

    // 0x1416529f8: xor r13, r12
    r13 = t1;

    // 0x1416529fb: imul r13, r12
    r13 = t2;

    // 0x1416529ff: mov rcx, r13
    rcx = v3671;

    // 0x141652a02: shr rcx, 0x3c
    rcx = t3;

    // 0x141652a06: mov rsi, r13
    rsi = v3671;

    // 0x141652a09: shr rsi, 0x20
    rsi = t4;

    // 0x141652a0d: shr rsi, cl
    rsi = t5;

    // 0x141652a17: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x141652a1e: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x141652a34: mov rcx, qword ptr [r10 + 0xf8]
    rcx = v2053;

    // 0x141652a3f: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2057;

    // 0x141652a4d: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x141652a65: mov r8, qword ptr [rbp - 0x28]
    r8 = v3136;

    // 0x141652a74: xor rsi, r13
    rsi = t6;

    // 0x141652a77: imul rsi, r12
    rsi = t7;

    // 0x141652a85: mov r8, rdi
    r8 = v3658;

    // 0x141652a88: xor r8, rdx
    r8 = t8;

    // 0x141652a8b: imul r8, rdx
    r8 = t9;

    // 0x141652a8f: mov rcx, r8
    rcx = v3844;

    // 0x141652a92: shr rcx, 0x3c
    rcx = t10;

    // 0x141652a96: mov r15, r8
    r15 = v3844;

    // 0x141652a99: shr r15, 0x20
    r15 = t11;

    // 0x141652a9d: shr r15, cl
    r15 = t12;

    // 0x141652aa0: xor r15, r8
    r15 = t13;

    // 0x141652aa3: imul r15, rdx
    r15 = t14;

    // 0x141652ab6: mov r10, qword ptr [rbp - 0x20]
    r10 = v2854;

    // 0x141652ace: sub rdx, r14
    rdx = v3923;

    // 0x141652ad5: xor r15, rsi
    r15 = t15;

    // 0x141652ae4: xor r8, r15
    r8 = t16;

    // 0x141652ae7: setne al
    rax = t17;

    // 0x141652af8: mov r12, rdi
    r12 = v3658;

    // 0x141652afb: xor r12, r15
    r12 = t18;

    // 0x141652afe: imul r12, r15
    r12 = t19;

    // 0x141652b02: mov rcx, r12
    rcx = v3984;

    // 0x141652b05: shr rcx, 0x3c
    rcx = t20;

    // 0x141652b09: mov r13, r12
    r13 = v3984;

    // 0x141652b0c: shr r13, 0x20
    r13 = t21;

    // 0x141652b10: shr r13, cl
    r13 = t22;

    // 0x141652b13: xor r13, r12
    r13 = t23;

    // 0x141652b16: imul r13, r15
    r13 = t24;

    // 0x141652b1a: xor r13, rsi
    r13 = t25;

    // 0x141652b29: xor rcx, r13
    rcx = t26;

    // 0x141652b2c: setne al
    rax = t27;

    // 0x141652b33: or rcx, r8
    rcx = t28;

    // 0x141652b36: sete r8b
    r8 = t29;

    // 0x141652b44: mov r12, rdi
    r12 = v3658;

    // 0x141652b47: xor r12, r15
    r12 = t30;

    // 0x141652b4a: imul r12, r15
    r12 = t31;

    // 0x141652b4e: mov rcx, r12
    rcx = v4080;

    // 0x141652b51: shr rcx, 0x3c
    rcx = t32;

    // 0x141652b55: mov r13, r12
    r13 = v4080;

    // 0x141652b58: shr r13, 0x20
    r13 = t33;

    // 0x141652b5c: shr r13, cl
    r13 = t34;

    // 0x141652b6d: xor r13, r12
    r13 = t35;

    // 0x141652b70: imul r13, r15
    r13 = t36;

    // 0x141652b74: mov r15, r10
    r15 = v3903;

    // 0x141652b7a: xor r13, rsi
    r13 = t37;

    // 0x141652b8f: setne al
    rax = t38;

    // 0x141652b96: sete r8b
    r8 = t39;

    // 0x141652b9a: mov r10, r8
    r10 = v4179;

    // 0x141652ba7: mov rbx, rdi
    rbx = v3658;

    // 0x141652baa: xor rbx, r8
    rbx = t40;

    // 0x141652bad: imul rbx, r8
    rbx = t41;

    // 0x141652bb1: mov rcx, rbx
    rcx = v4194;

    // 0x141652bb4: shr rcx, 0x3c
    rcx = t42;

    // 0x141652bb8: mov r11, rbx
    r11 = v4194;

    // 0x141652bbb: shr r11, 0x20
    r11 = t43;

    // 0x141652bbf: shr r11, cl
    r11 = t44;

    // 0x141652bd0: xor r11, rbx
    r11 = t45;

    // 0x141652bd3: imul r11, r8
    r11 = t46;

    // 0x141652bd7: xor r11, rsi
    r11 = t47;

    // 0x141652bda: add rdx, r14
    rdx = v3884;

    // 0x141652bdd: mov rax, r11
    rax = v4254;

    // 0x141652be0: sub rax, rdx
    rax = v4269;

    // 0x141652bed: add rsi, rax
    rsi = t48;

    // 0x141652bf4: add rsi, rdx
    rsi = v4261;

    // 0x141652c01: mov r8, rdi
    r8 = v3658;

    // 0x141652c04: xor r8, rax
    r8 = t49;

    // 0x141652c07: imul r8, rax
    r8 = t50;

    // 0x141652c0b: mov rcx, r8
    rcx = v4312;

    // 0x141652c0e: shr rcx, 0x3c
    rcx = t51;

    // 0x141652c12: mov rdx, r8
    rdx = v4312;

    // 0x141652c15: shr rdx, 0x20
    rdx = t52;

    // 0x141652c19: shr rdx, cl
    rdx = t53;

    // 0x141652c26: mov r14, rdi
    r14 = v3658;

    // 0x141652c29: xor r14, rbx
    r14 = t54;

    // 0x141652c2c: imul r14, rbx
    r14 = t55;

    // 0x141652c30: mov rcx, r14
    rcx = v4352;

    // 0x141652c33: shr rcx, 0x3c
    rcx = t56;

    // 0x141652c37: mov r15, r14
    r15 = v4352;

    // 0x141652c3a: shr r15, 0x20
    r15 = t57;

    // 0x141652c3e: shr r15, cl
    r15 = t58;

    // 0x141652c41: xor rdx, r8
    rdx = t59;

    // 0x141652c44: imul rdx, rax
    rdx = t60;

    // 0x141652c48: xor r15, r14
    r15 = t61;

    // 0x141652c4b: imul r15, rbx
    r15 = t62;

    // 0x141652c4f: xor r15, rdx
    r15 = t63;

    // 0x141652c5c: xor rax, r15
    rax = t64;

    // 0x141652c69: mov rbx, rdi
    rbx = v3658;

    // 0x141652c6c: xor rbx, r8
    rbx = t65;

    // 0x141652c6f: imul rbx, r8
    rbx = t66;

    // 0x141652c73: mov rcx, rbx
    rcx = v4430;

    // 0x141652c76: shr rcx, 0x3c
    rcx = t67;

    // 0x141652c7a: mov r14, rbx
    r14 = v4430;

    // 0x141652c7d: shr r14, 0x20
    r14 = t68;

    // 0x141652c81: shr r14, cl
    r14 = t69;

    // 0x141652c84: xor r14, rbx
    r14 = t70;

    // 0x141652c87: imul r14, r8
    r14 = t71;

    // 0x141652c8b: xor r14, rdx
    r14 = t72;

    // 0x141652c98: xor rcx, r14
    rcx = t73;

    // 0x141652c9e: mov r10, qword ptr [rbp - 0x18]
    r10 = v2967;

    // 0x141652caf: sub r8, rsi
    r8 = v4497;

    // 0x141652cbd: or rcx, rax
    rcx = t74;

    // 0x141652cc0: sete al
    rax = t75;

    // 0x141652ccd: mov r14, rdi
    r14 = v3658;

    // 0x141652cd0: xor r14, rbx
    r14 = t76;

    // 0x141652cd3: imul r14, rbx
    r14 = t77;

    // 0x141652cd7: mov rcx, r14
    rcx = v4544;

    // 0x141652cda: shr rcx, 0x3c
    rcx = t78;

    // 0x141652cde: mov r15, r14
    r15 = v4544;

    // 0x141652ce1: shr r15, 0x20
    r15 = t79;

    // 0x141652ce5: shr r15, cl
    r15 = t80;

    // 0x141652ce8: and al, r10b
    rax = t81;

    // 0x141652ceb: xor r15, r14
    r15 = t82;

    // 0x141652cee: imul r15, rbx
    r15 = t83;

    // 0x141652cf2: xor r15, rdx
    r15 = t84;

    // 0x141652d05: sete r10b
    r10 = t85;

    // 0x141652d09: mov r15, r10
    r15 = v4615;

    // 0x141652d16: mov rbx, rdi
    rbx = v3658;

    // 0x141652d19: xor rbx, r10
    rbx = t86;

    // 0x141652d1c: imul rbx, r10
    rbx = t87;

    // 0x141652d20: mov rcx, rbx
    rcx = v4630;

    // 0x141652d23: shr rcx, 0x3c
    rcx = t88;

    // 0x141652d27: mov r14, rbx
    r14 = v4630;

    // 0x141652d2a: shr r14, 0x20
    r14 = t89;

    // 0x141652d2e: shr r14, cl
    r14 = t90;

    // 0x141652d37: mov r13, r15
    r13 = v4661;

    // 0x141652d3e: xor r14, rbx
    r14 = t91;

    // 0x141652d41: imul r14, r10
    r14 = t92;

    // 0x141652d45: xor r14, rdx
    r14 = t93;

    // 0x141652d48: sub r14, rsi
    r14 = v4692;

    // 0x141652d4b: sub r14, r8
    r14 = v4699;

    // 0x141652d58: add rdx, r14
    rdx = t94;

    // 0x141652d5b: mov r12, qword ptr [rbp - 0x10]
    r12 = v3000;

    // 0x141652d6f: mov rax, rdi
    rax = v3658;

    // 0x141652d72: xor rax, r10
    rax = t95;

    // 0x141652d75: imul rax, r10
    rax = t96;

    // 0x141652d79: mov rcx, rax
    rcx = v4747;

    // 0x141652d7c: shr rcx, 0x3c
    rcx = t97;

    // 0x141652d80: mov r9, rax
    r9 = v4747;

    // 0x141652d83: shr r9, 0x20
    r9 = t98;

    // 0x141652d87: shr r9, cl
    r9 = t99;

    // 0x141652d8a: xor r9, rax
    r9 = t100;

    // 0x141652d97: mov r15, rdi
    r15 = v3658;

    // 0x141652d9a: xor r15, r14
    r15 = t101;

    // 0x141652d9d: imul r15, r14
    r15 = t102;

    // 0x141652da1: mov rcx, r15
    rcx = v4794;

    // 0x141652da4: shr rcx, 0x3c
    rcx = t103;

    // 0x141652da8: mov rax, r15
    rax = v4794;

    // 0x141652dab: shr rax, 0x20
    rax = t104;

    // 0x141652daf: shr rax, cl
    rax = t105;

    // 0x141652db2: imul r9, r10
    r9 = t106;

    // 0x141652db6: xor rax, r15
    rax = t107;

    // 0x141652db9: imul rax, r14
    rax = t108;

    // 0x141652dbd: xor r9, rax
    r9 = t109;

    // 0x141652dca: mov r14, rdi
    r14 = v3658;

    // 0x141652dcd: xor r14, r10
    r14 = t110;

    // 0x141652dd0: imul r14, r10
    r14 = t111;

    // 0x141652dd4: mov rcx, r14
    rcx = v4856;

    // 0x141652dd7: shr rcx, 0x3c
    rcx = t112;

    // 0x141652ddb: mov r15, r14
    r15 = v4856;

    // 0x141652dde: shr r15, 0x20
    r15 = t113;

    // 0x141652de2: shr r15, cl
    r15 = t114;

    // 0x141652def: xor rcx, r9
    rcx = t115;

    // 0x141652df2: xor r15, r14
    r15 = t116;

    // 0x141652df5: imul r15, r10
    r15 = t117;

    // 0x141652df9: xor r15, rax
    r15 = t118;

    // 0x141652e06: xor r14, r15
    r14 = t119;

    // 0x141652e11: add r9, rsi
    r9 = v4293;

    // 0x141652e1e: sub r10, r9
    r10 = v4935;

    // 0x141652e2c: or r14, rcx
    r14 = t120;

    // 0x141652e2f: sete bl
    rbx = t121;

    // 0x141652e3c: mov r15, rdi
    r15 = v3658;

    // 0x141652e3f: xor r15, r14
    r15 = t122;

    // 0x141652e42: imul r15, r14
    r15 = t123;

    // 0x141652e46: mov rcx, r15
    rcx = v4982;

    // 0x141652e49: shr rcx, 0x3c
    rcx = t124;

    // 0x141652e4d: mov r13, r15
    r13 = v4982;

    // 0x141652e50: shr r13, 0x20
    r13 = t125;

    // 0x141652e54: shr r13, cl
    r13 = t126;

    // 0x141652e5a: xor r13, r15
    r13 = t127;

    // 0x141652e5d: imul r13, r14
    r13 = t128;

    // 0x141652e61: xor r13, rax
    r13 = t129;

    // 0x141652e7b: mov r14, qword ptr [rbp - 0x38]
    r14 = v3550;

    // 0x141652e87: sete r15b
    r15 = t130;

    // 0x141652e8b: mov r12, r15
    r12 = v5070;

    // 0x141652e98: xor rdi, r14
    rdi = t131;

    // 0x141652e9b: imul rdi, r14
    rdi = t132;

    // 0x141652e9f: mov rcx, rdi
    rcx = v5083;

    // 0x141652ea2: shr rcx, 0x3c
    rcx = t133;

    // 0x141652ea6: mov r15, rdi
    r15 = v5083;

    // 0x141652ea9: shr r15, 0x20
    r15 = t134;

    // 0x141652ead: shr r15, cl
    r15 = t135;

    // 0x141652eba: xor r15, rdi
    r15 = t136;

    // 0x141652ebd: imul r15, r14
    r15 = t137;

    // 0x141652ec1: xor r15, rax
    r15 = t138;

    // 0x141652ecb: mov rax, r15
    rax = v5143;

    // 0x141652ece: sub rax, rsi
    rax = v5161;

    // 0x141652ed1: sub rax, r8
    rax = v5163;

    // 0x141652ed4: sub rax, rdx
    rax = v5171;

    // 0x141652ed7: sub rax, r10
    rax = v5179;

    // 0x141652ee4: add rcx, rax
    rcx = t139;

    // 0x141652ee7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3711;

    // 0x141652eeb: add r9, rdi
    r9 = v5205;

    // 0x141652eee: add r9, r10
    r9 = v5207;

    // 0x141652f02: add rax, rcx
    rax = v5225;

    // 0x141652f09: mov r8, qword ptr [rbp - 0x18]
    r8 = v4661;

    // 0x141652f0d: or r8, qword ptr [rbp - 0x80]
    r8 = v4507;

    // 0x141652f11: mov rax, qword ptr [rbp - 0x20]
    rax = v4166;

    // 0x141652f15: mov edx, eax
    rdx = t140;

    // 0x141652f17: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4047;

    // 0x141652f1b: or dl, cl
    rdx = t141;

    // 0x141652f1d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2822;

    // 0x141652f21: or rax, rsi
    rax = t142;

    // 0x141652f24: or rax, rcx
    rax = t143;

    // 0x141652f27: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3960;

    // 0x141652f2b: or rax, rcx
    rax = t144;

    // 0x141652f2e: mov r10, rax
    r10 = v5297;

    // 0x141652f31: mov eax, ecx
    rax = t145;

    // 0x141652f39: or al, sil
    rax = t146;

    // 0x141652f46: mov rsi, rdi
    rsi = v5205;

    // 0x141652f4c: add r9, r11
    r9 = t147;

    // 0x141652f4f: mov r14, r9
    r14 = v5337;

    // 0x141652f52: or al, dl
    rax = t148;

    // 0x141652f54: and al, cl
    rax = t149;

    // 0x141652f56: movzx edi, al
    rdi = t150;

    // 0x141652f59: mov rcx, r8
    rcx = v5258;

    // 0x141652f5c: or rdi, r8
    rdi = v5363;

    // 0x141652f5f: mov rax, qword ptr [rbp - 0x60]
    rax = v3269;

    // 0x141652f7f: mov r9, rdi
    r9 = v5376;

    // 0x141652f86: add r11, rdi
    r11 = v5390;

    // 0x141652f89: mov r8, qword ptr [rbp - 0x70]
    r8 = v4945;

    // 0x141652f91: or r10, r8
    r10 = v5304;

    // 0x141652f98: mov rax, qword ptr [rbp - 0x90]
    rax = v4225;

    // 0x141652fb1: sub rbx, r14
    rbx = v5443;

    // 0x141652fd7: mov r15, qword ptr [rbp - 0x58]
    r15 = v3804;

    // 0x141652fe9: add rsi, r13
    rsi = v5490;

    // 0x141652fec: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3905;

    // 0x141652ffb: sub r13, rsi
    r13 = v5486;

    // 0x141653008: add r12, r13
    r12 = v5525;

    // 0x14165300f: mov rsi, rax
    rsi = v5426;

    // 0x141653012: sub r13, r12
    r13 = v5517;

    // 0x14165301f: add r14, r13
    r14 = v5549;

    // 0x14165302a: sub r13, r14
    r13 = v5541;

    // 0x141653037: add r10, r13
    r10 = v5582;

    // 0x14165303e: mov rax, r8
    rax = v5402;

    // 0x141653041: or rax, rdx
    rax = v5500;

    // 0x141653044: mov r8, qword ptr [rbp - 0x78]
    r8 = v5114;

    // 0x141653048: or rax, r8
    rax = v5605;

    // 0x14165304b: or rax, rcx
    rax = v5365;

    // 0x14165304e: mov rcx, rsi
    rcx = v5539;

    // 0x141653051: or rcx, r15
    rcx = v5484;

    // 0x141653054: or rcx, rax
    rcx = v5614;

    // 0x141653057: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3309;

    // 0x14165305e: mov rax, qword ptr [rbp - 0x10]
    rax = v5237;

    // 0x141653065: mov rax, qword ptr [rbp - 0x68]
    rax = v3750;

    // 0x141653069: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3724;

    // 0x141653070: sub r15, rax
    r15 = t151;

    // 0x141653077: add r15, rax
    r15 = v5652;

    // 0x14165308b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3269;

    // 0x1416530a1: add r9, rax
    r9 = v5698;

    // 0x1416530a8: add rdx, rdi
    rdx = v5390;

    // 0x1416530ab: add r9, r11
    r9 = v5404;

    // 0x1416530ae: sub rdx, r11
    rdx = v5720;

    // 0x1416530b5: add rdx, r9
    rdx = v5728;

    // 0x1416530bf: mov rax, qword ptr [rbp - 0x20]
    rax = v5408;

    // 0x1416530c3: or rax, qword ptr [rbp - 0x18]
    rax = v5767;

    // 0x1416530c7: or rax, r8
    rax = v5769;

    // 0x1416530ca: mov r11, r8
    r11 = v5605;

    // 0x1416530cd: mov rdi, rax
    rdi = v5776;

    // 0x1416530da: imul rax, rdi
    rax = t152;

    // 0x1416530e8: add rdi, rax
    rdi = t153;

    // 0x1416530eb: imul rdi, qword ptr [rbp - 0x68]
    rdi = t154;

    // 0x1416530f7: mov al, byte ptr [rbp - 0x28]
    rax = t155;

    // 0x1416530fa: or al, byte ptr [rbp - 1]
    rax = t156;

    // 0x1416530fd: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3763;

    // 0x141653104: mov r8, qword ptr [rbp - 0x38]
    r8 = v5057;

    // 0x141653108: sub rdi, r8
    rdi = t157;

    // 0x141653111: or rax, r11
    rax = v5841;

    // 0x141653114: imul rax, rdi
    rax = v5831;

    // 0x141653118: add rax, r8
    rax = t158;

    // 0x14165311b: mov rdi, rsi
    rdi = v5637;

    // 0x141653125: mov rax, qword ptr [rbp - 0xc0]
    rax = v3737;

    // 0x14165312c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3776;

    // 0x141653133: sub r8, rax
    r8 = t159;

    // 0x14165313a: add r8, rax
    r8 = v5880;

    // 0x141653144: add rbx, qword ptr [rbp - 0x40]
    rbx = v5428;

    // 0x141653152: sub rax, rbx
    rax = v5923;

    // 0x14165315f: add rcx, rbx
    rcx = v5933;

    // 0x141653166: add rcx, rax
    rcx = v5935;

    // 0x141653170: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3711;

    // 0x141653174: mov rax, qword ptr [rbp - 0x88]
    rax = v5143;

    // 0x14165317b: add rax, rsi
    rax = t160;

    // 0x14165317e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5467;

    // 0x141653182: sub rax, rdx
    rax = v5970;

    // 0x141653185: mov rcx, rax
    rcx = v5980;

    // 0x141653192: add rax, rcx
    rax = t161;

    // 0x14165319f: add rcx, rdx
    rcx = v6000;

    // 0x1416531a6: add rcx, rax
    rcx = v6002;

    // 0x1416531d3: sub r13, r10
    r13 = v5574;

    // 0x1416531e0: add rcx, r13
    rcx = v6068;

    // 0x1416531e7: add rax, qword ptr [rbp - 0xc8]
    rax = v3021;

    // 0x1416531ee: add rax, qword ptr [rbp - 0x30]
    rax = v6082;

    // 0x1416531f2: add rax, r12
    rax = v6090;

    // 0x1416531f5: add rax, r14
    rax = v6098;

    // 0x1416531f8: add rax, r10
    rax = v6106;

    // 0x1416531fb: add rax, rcx
    rax = v6114;

    // 0x14165320f: mov r12, rdi
    r12 = v5867;

    // 0x141653219: pop rbp
    rbp = v2057;

    // 0x1403b486c: mov rsp, r12
    rsp = v6148;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5668;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5748;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5803;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5859;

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
    rdx = v5896;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6176;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6176;

    // 0x140016112: imul r9, r8
    r9 = t162;

    // 0x140016116: mov r10, r9
    r10 = v6292;

    // 0x140016119: shr r10, 0x20
    r10 = t163;

    // 0x14001611d: mov rcx, r9
    rcx = v6292;

    // 0x140016120: shr rcx, 0x3c
    rcx = t164;

    // 0x140016124: shr r10, cl
    r10 = t165;

    // 0x140016127: xor r10, r9
    r10 = t166;

    // 0x14001612a: imul r10, r8
    r10 = t167;

    // 0x14001612e: xor r10, rax
    r10 = t168;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t169;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t170;

    // 0x140016155: xor rcx, rax
    rcx = t171;

    // 0x140016158: xor rcx, rdx
    rcx = t172;

    // 0x140016165: imul rax, r10
    rax = t173;

    // 0x140016170: sub rdx, rax
    rdx = t174;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t175;
    *(uint8_t*)0x7fff001fee4e = t176;
    *(uint8_t*)0x7fff001fee4d = t177;
    *(uint8_t*)0x7fff001fee4c = t178;
    *(uint8_t*)0x7fff001fee4b = t179;
    *(uint8_t*)0x7fff001fee4a = t180;
    *(uint8_t*)0x7fff001fee49 = t181;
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
    *(uint8_t*)0x7fff001fee77 = t182;
    *(uint8_t*)0x7fff001fee76 = t183;
    *(uint8_t*)0x7fff001fee75 = t184;
    *(uint8_t*)0x7fff001fee74 = t185;
    *(uint8_t*)0x7fff001fee73 = t186;
    *(uint8_t*)0x7fff001fee72 = t187;
    *(uint8_t*)0x7fff001fee71 = t188;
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
    *(uint8_t*)0x7fff001fee97 = t189;
    *(uint8_t*)0x7fff001fee96 = t190;
    *(uint8_t*)0x7fff001fee95 = t191;
    *(uint8_t*)0x7fff001fee94 = t192;
    *(uint8_t*)0x7fff001fee93 = t193;
    *(uint8_t*)0x7fff001fee92 = t194;
    *(uint8_t*)0x7fff001fee91 = t195;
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
    *(uint8_t*)0x7fff001feecf = t196;
    *(uint8_t*)0x7fff001feece = t197;
    *(uint8_t*)0x7fff001feecd = t198;
    *(uint8_t*)0x7fff001feecc = t199;
    *(uint8_t*)0x7fff001feecb = t200;
    *(uint8_t*)0x7fff001feeca = t201;
    *(uint8_t*)0x7fff001feec9 = t202;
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
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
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
    *(uint8_t*)0x7fff001fef2f = t210;
    *(uint8_t*)0x7fff001fef2e = t211;
    *(uint8_t*)0x7fff001fef2d = t212;
    *(uint8_t*)0x7fff001fef2c = t213;
    *(uint8_t*)0x7fff001fef2b = t214;
    *(uint8_t*)0x7fff001fef2a = t215;
    *(uint8_t*)0x7fff001fef29 = t216;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t217;
    *(uint8_t*)0x7fff001fef3e = t218;
    *(uint8_t*)0x7fff001fef3d = t219;
    *(uint8_t*)0x7fff001fef3c = t220;
    *(uint8_t*)0x7fff001fef3b = t221;
    *(uint8_t*)0x7fff001fef3a = t222;
    *(uint8_t*)0x7fff001fef39 = t223;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t224;
    *(uint8_t*)0x7fff001fef46 = t225;
    *(uint8_t*)0x7fff001fef45 = t226;
    *(uint8_t*)0x7fff001fef44 = t227;
    *(uint8_t*)0x7fff001fef43 = t228;
    *(uint8_t*)0x7fff001fef42 = t229;
    *(uint8_t*)0x7fff001fef41 = t230;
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
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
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
    *(uint8_t*)0x7fff001fef97 = t238;
    *(uint8_t*)0x7fff001fef96 = t239;
    *(uint8_t*)0x7fff001fef95 = t240;
    *(uint8_t*)0x7fff001fef94 = t241;
    *(uint8_t*)0x7fff001fef93 = t242;
    *(uint8_t*)0x7fff001fef92 = t243;
    *(uint8_t*)0x7fff001fef91 = t244;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t245;
    *(uint8_t*)0x7fff001fef9e = t246;
    *(uint8_t*)0x7fff001fef9d = t247;
    *(uint8_t*)0x7fff001fef9c = t248;
    *(uint8_t*)0x7fff001fef9b = t249;
    *(uint8_t*)0x7fff001fef9a = t250;
    *(uint8_t*)0x7fff001fef99 = t251;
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
    *(uint8_t*)0x7fff001fefb7 = t252;
    *(uint8_t*)0x7fff001fefb6 = t253;
    *(uint8_t*)0x7fff001fefb5 = t254;
    *(uint8_t*)0x7fff001fefb4 = t255;
    *(uint8_t*)0x7fff001fefb3 = t256;
    *(uint8_t*)0x7fff001fefb2 = t257;
    *(uint8_t*)0x7fff001fefb1 = t258;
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

    // 0x1403be138: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417f1043: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417f1054: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416526ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141652720: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbe73b9051bc80131;

    // 0x14165272a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2822;

    // 0x14165273a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbe73b9051bc80132;

    // 0x141652744: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x14165277c: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x9ffb6dfa47ffaab4;

    // 0x1416527b7: cmp r9, r8
    *(bytes<0>*)<sym> = 0x8199390f4fa8a345;

    // 0x1416527ba: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1416527ca: cmp r9, r8
    *(bytes<0>*)<sym> = 0x8199390f4fa8a346;

    // 0x1416527d0: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3000;

    // 0x14165281c: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2967;

    // 0x141652837: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x1;
    *(uint8_t*)0x7fff001fee09 = 0x60;
    *(uint64_t*)0x7fff001fee08 = v3136;

    // 0x14165284b: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3021;

    // 0x141652957: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3269;

    // 0x141652998: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3550;

    // 0x1416529e1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbb872dc1f7074f58;

    // 0x141652a10: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v3309;

    // 0x141652a1a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x7a;
    *(uint8_t*)0x7fff001fede5 = 0x61;
    *(uint8_t*)0x7fff001fede4 = 0xd4;
    *(uint8_t*)0x7fff001fede3 = 0x8;
    *(uint8_t*)0x7fff001fede2 = 0xae;
    *(uint8_t*)0x7fff001fede1 = 0xd1;
    *(uint64_t*)0x7fff001fede0 = v3711;

    // 0x141652a22: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t259;
    *(uint8_t*)0x7fff001fed8e = t260;
    *(uint8_t*)0x7fff001fed8d = t261;
    *(uint8_t*)0x7fff001fed8c = t262;
    *(uint8_t*)0x7fff001fed8b = t263;
    *(uint8_t*)0x7fff001fed8a = t264;
    *(uint8_t*)0x7fff001fed89 = t265;
    *(uint64_t*)0x7fff001fed88 = v3724;

    // 0x141652a2d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3737;

    // 0x141652a3b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t266;
    *(uint8_t*)0x7fff001fedce = t267;
    *(uint8_t*)0x7fff001fedcd = t268;
    *(uint8_t*)0x7fff001fedcc = t269;
    *(uint8_t*)0x7fff001fedcb = t270;
    *(uint8_t*)0x7fff001fedca = t271;
    *(uint8_t*)0x7fff001fedc9 = t272;
    *(uint64_t*)0x7fff001fedc8 = v3750;

    // 0x141652a46: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t273;
    *(uint8_t*)0x7fff001fed86 = t274;
    *(uint8_t*)0x7fff001fed85 = t275;
    *(uint8_t*)0x7fff001fed84 = t276;
    *(uint8_t*)0x7fff001fed83 = t277;
    *(uint8_t*)0x7fff001fed82 = t278;
    *(uint8_t*)0x7fff001fed81 = t279;
    *(uint64_t*)0x7fff001fed80 = v3763;

    // 0x141652a54: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t280;
    *(uint8_t*)0x7fff001fed7e = t281;
    *(uint8_t*)0x7fff001fed7d = t282;
    *(uint8_t*)0x7fff001fed7c = t283;
    *(uint8_t*)0x7fff001fed7b = t284;
    *(uint8_t*)0x7fff001fed7a = t285;
    *(uint8_t*)0x7fff001fed79 = t286;
    *(uint64_t*)0x7fff001fed78 = v3776;

    // 0x141652a69: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3791;

    // 0x141652a70: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3804;

    // 0x141652abd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3905;

    // 0x141652aea: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3960;

    // 0x141652b2f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4047;

    // 0x141652b69: mov byte ptr [rcx + r11], bl
    *(uint8_t*)0x7fff001fed60 = 0x84;

    // 0x141652b8c: cmp r13, rcx
    *(bytes<0>*)<sym> = t287;

    // 0x141652b92: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4166;

    // 0x141652bc9: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4225;

    // 0x141652cb5: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4507;

    // 0x141652d02: cmp r15, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x141652d3a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4661;

    // 0x141652e24: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4945;

    // 0x141652e71: cmp r13, rcx
    *(bytes<0>*)<sym> = t289;

    // 0x141652e83: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5057;

    // 0x141652eb6: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5114;

    // 0x141652ec4: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t290;
    *(uint8_t*)0x7fff001fedae = t291;
    *(uint8_t*)0x7fff001fedad = t292;
    *(uint8_t*)0x7fff001fedac = t293;
    *(uint8_t*)0x7fff001fedab = t294;
    *(uint8_t*)0x7fff001fedaa = t295;
    *(uint8_t*)0x7fff001feda9 = t296;
    *(uint64_t*)0x7fff001feda8 = v5143;

    // 0x141652f05: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x24;
    *(uint8_t*)0x7fff001fee26 = 0x1a;
    *(uint8_t*)0x7fff001fee25 = 0xea;
    *(uint8_t*)0x7fff001fee24 = 0x48;
    *(uint8_t*)0x7fff001fee23 = 0x1;
    *(uint8_t*)0x7fff001fee22 = 0xa3;
    *(uint8_t*)0x7fff001fee21 = 0x8d;
    *(uint64_t*)0x7fff001fee20 = v5237;

    // 0x141652f15: mov edx, eax
    *(bytes<0>*)<sym> = t297;

    // 0x141652f31: mov eax, ecx
    *(bytes<0>*)<sym> = t298;

    // 0x141652f56: movzx edi, al
    *(bytes<0>*)<sym> = t299;
    *(bytes<0>*)<sym> = t300;

    // 0x141652f94: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t301;
    *(uint8_t*)0x7fff001fee16 = t302;
    *(uint8_t*)0x7fff001fee15 = t303;
    *(uint8_t*)0x7fff001fee14 = t304;
    *(uint8_t*)0x7fff001fee13 = t305;
    *(uint8_t*)0x7fff001fee12 = t306;
    *(uint8_t*)0x7fff001fee11 = t307;
    *(uint64_t*)0x7fff001fee10 = v5408;

    // 0x141652fa3: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5428;

    // 0x141652fc9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5467;

    // 0x141652ff7: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5502;

    // 0x141653022: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5365;

    // 0x141653062: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = 0x24;
    *(uint8_t*)0x7fff001fee46 = 0x1a;
    *(uint8_t*)0x7fff001fee45 = 0xea;
    *(uint8_t*)0x7fff001fee44 = 0x48;
    *(uint8_t*)0x7fff001fee43 = 0x1;
    *(uint8_t*)0x7fff001fee42 = 0xa3;
    *(uint8_t*)0x7fff001fee41 = 0x8d;
    *(uint64_t*)0x7fff001fee40 = v5639;

    // 0x14165307a: mov qword ptr [rsi + 8], r15
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v5668;

    // 0x1416530b8: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5748;

    // 0x1416530f0: mov qword ptr [rsi + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v5803;

    // 0x14165311e: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
    *(uint64_t*)0x7fff001fef60 = v5859;

    // 0x14165313d: mov qword ptr [rsi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v5896;

    // 0x141653169: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x21;
    *(uint8_t*)0x7fff001fefde = 0x2b;
    *(uint8_t*)0x7fff001fefdd = 0x2e;
    *(uint8_t*)0x7fff001fefdc = 0xa;
    *(uint8_t*)0x7fff001fefdb = 0xd5;
    *(uint8_t*)0x7fff001fefda = 0xb5;
    *(uint8_t*)0x7fff001fefd9 = 0xdf;
    *(uint64_t*)0x7fff001fefd8 = v5947;

    // 0x1416531a9: mov qword ptr [rdi + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x8e;
    *(uint8_t*)0x7fff001fefe6 = 0x50;
    *(uint8_t*)0x7fff001fefe5 = 0x4c;
    *(uint8_t*)0x7fff001fefe4 = 0xed;
    *(uint8_t*)0x7fff001fefe3 = 0x81;
    *(uint8_t*)0x7fff001fefe2 = 0xcd;
    *(uint8_t*)0x7fff001fefe1 = 0xbf;
    *(uint64_t*)0x7fff001fefe0 = v6014;

    // 0x1416531bd: mov qword ptr [rdi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6035;

    // 0x1403b486f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4874;

    // 0x1403b487c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x48;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4880;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t329;
    *(uint8_t*)0x7fff001feff6 = t330;
    *(uint8_t*)0x7fff001feff5 = t331;
    *(uint8_t*)0x7fff001feff4 = t332;
    *(uint8_t*)0x7fff001feff3 = t333;
    *(uint8_t*)0x7fff001feff2 = t334;
    *(uint8_t*)0x7fff001feff1 = t335;
    *(uint64_t*)0x7fff001feff0 = v6196;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t336;
    *(uint8_t*)0x7fff001fefee = t337;
    *(uint8_t*)0x7fff001fefed = t338;
    *(uint8_t*)0x7fff001fefec = t339;
    *(uint8_t*)0x7fff001fefeb = t340;
    *(uint8_t*)0x7fff001fefea = t341;
    *(uint8_t*)0x7fff001fefe9 = t342;
    *(uint64_t*)0x7fff001fefe8 = v6226;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xc23adf5e497775e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0xc23adf5e497775e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0xc23adf5e497775e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0xc23adf5e497775e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xc23adf5e497775e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xc23adf5e497775ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xc23adf5e497775ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0xc23adf5e497775ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0xc23adf5e497775f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0xc23adf5e497775f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xc23adf5e497775f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xc23adf5e497775f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xc23adf5e497775f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xc23adf5e497775fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xc23adf5e497775fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xc23adf5e497775fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xc23adf5e49777600: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xc23adf5e49777602: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xc23adf5e49777604: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xc23adf5e49777606: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xc23adf5e49777608: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xc23adf5e4977760a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xc23adf5e4977760c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xc23adf5e4977760e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xc23adf5e49777610: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xc23adf5e49777612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xc23adf5e49777614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xc23adf5e49777616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xc23adf5e49777618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xc23adf5e4977761a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xc23adf5e4977761c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xc23adf5e4977761e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xc23adf5e49777620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xc23adf5e49777622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xc23adf5e49777624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xc23adf5e49777626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xc23adf5e49777628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xc23adf5e4977762a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xc23adf5e4977762c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xc23adf5e4977762e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xc23adf5e49777630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xc23adf5e49777632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xc23adf5e49777634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;
```
