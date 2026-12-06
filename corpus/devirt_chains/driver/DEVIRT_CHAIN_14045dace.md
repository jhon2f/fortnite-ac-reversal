# Devirtualized pseudocode — chain driver_14045dace

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045dace` |
| seed | `0xcab7eecabfd71b09` |
| insns_emulated | `4000` |
| expected_insns | `910` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 868 |
| raw mem_writes | 7147 |
| stmts after lifting | 8015 |
| constant-only writes before fold | 7231 |
| constant-only writes after fold  | 7231 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 6606 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x22
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17aa
```

## CSE common sub-expressions

```
    t1 = (v2819 - v2792)
    t2 = (v2794 + v2892)
    t3 = (v2896 >> 0x21)
    t4 = (v2894 & v2905)
    t5 = zext<?>(v2922)
    t6 = (v2907 - v2792)
    t7 = (v2923 << 0x21)
    t8 = (v2954 + v2947)
    t9 = (v3390 & v2794)
   t10 = (v2794 >> 0x28)
   t11 = (v3168 + v3477)
   t12 = (v3618 >> 0x25)
   t13 = (v3585 & v3643)
   t14 = (v3566 >> 0x26)
   t15 = zext<?>(v3674)
   t16 = (v3587 & v3643)
   t17 = (v3698 << 0x26)
   t18 = (v3706 | v3683)
   t19 = (v4250 ^ v4246)
   t20 = (v4252 * v4246)
   t21 = (v4263 >> 0x3c)
   t22 = (v4291 >> 0x14)
   t23 = zext<?>(v4302)
   t24 = (v4295 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t25 = (v4305 ^ v4259)
   t26 = (v4312 * v4246)
   t27 = (v4325 ^ v4323)
   t28 = (v4327 * v4323)
   t29 = (v4338 >> 0x3c)
   t30 = (v4347 >> 0x14)
   t31 = zext<?>(v4358)
   t32 = (v4351 >> (zext<64>(extract<7:0>(v4340)) & 0x3f))
   t33 = (v4361 ^ v4334)
   t34 = (v4368 * v4323)
   t35 = (v4319 ^ v4375)
   t36 = (v4386 ^ v4379)
   t37 = (v4397 ^ v4395)
   t38 = (v4401 * v4395)
   t39 = (v4412 >> 0x3c)
   t40 = (v4421 >> 0x14)
   t41 = zext<?>(v4432)
   t42 = (v4425 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t43 = (v4435 ^ v4408)
   t44 = (v4442 * v4395)
   t45 = (v4449 ^ v4375)
   t46 = (v4460 ^ v4453)
   t47 = (v4462 | v4388)
   t48 = concat(extract<63:8>(v4453), ((v4516 == 1) ? 0x1 : 0x0))
   t49 = (v4524 ^ v4520)
   t50 = (v4526 * v4520)
   t51 = (v4537 >> 0x3c)
   t52 = (v4546 >> 0x14)
   t53 = zext<?>(v4557)
   t54 = (v4550 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t55 = (v4560 ^ v4533)
   t56 = (v4567 * v4520)
   t57 = (v4574 ^ v4375)
   t58 = concat(0x0, ((v4607 == 1) ? 0x1 : 0x0))
   t59 = (v4617 ^ v4615)
   t60 = (v4619 * v4615)
   t61 = (v4630 >> 0x3c)
   t62 = (v4639 >> 0x14)
   t63 = zext<?>(v4650)
   t64 = (v4643 >> (zext<64>(extract<7:0>(v4632)) & 0x3f))
   t65 = (v4653 ^ v4626)
   t66 = (v4678 * v4615)
   t67 = (v4685 ^ v4375)
   t68 = (v4736 + v4717)
   t69 = (v4756 ^ v4752)
   t70 = (v4758 * v4752)
   t71 = (v4769 >> 0x3c)
   t72 = (v4795 >> 0x32)
   t73 = zext<?>(v4806)
   t74 = (v4799 >> (zext<64>(extract<7:0>(v4771)) & 0x3f))
   t75 = (v4828 ^ v4826)
   t76 = (v4830 * v4826)
   t77 = (v4841 >> 0x3c)
   t78 = (v4850 >> 0x32)
   t79 = zext<?>(v4861)
   t80 = (v4854 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t81 = (v4809 ^ v4765)
   t82 = (v4871 * v4752)
   t83 = (v4864 ^ v4837)
   t84 = (v4882 * v4826)
   t85 = (v4889 ^ v4878)
   t86 = (v4904 ^ v4900)
   t87 = (v4906 * v4900)
   t88 = (v4917 >> 0x3c)
   t89 = (v4926 >> 0x32)
   t90 = zext<?>(v4937)
   t91 = (v4930 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
   t92 = (v4947 ^ v4893)
   t93 = (v4940 ^ v4913)
   t94 = (v4956 * v4900)
   t95 = (v4963 ^ v4878)
   t96 = (v4974 ^ v4967)
   t97 = (v4976 | v4949)
   t98 = concat(extract<63:8>(v5025), ((v5030 == 1) ? 0x1 : 0x0))
   t99 = concat(extract<63:8>(v5025), 0x0)
  t100 = (v5054 ^ v5052)
  t101 = (v5056 * v5052)
  t102 = (v5067 >> 0x3c)
  t103 = (v5076 >> 0x32)
  t104 = zext<?>(v5087)
  t105 = (v5080 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
  t106 = (v5090 ^ v5063)
  t107 = (v5097 * v5052)
  t108 = (v5104 ^ v4878)
  t109 = (v5115 ^ v5108)
  t110 = concat(0x0, ((v5122 == 1) ? 0x1 : 0x0))
  t111 = (v5163 ^ v5161)
  t112 = (v5165 * v5161)
  t113 = (v5176 >> 0x3c)
  t114 = (v5185 >> 0x32)
  t115 = zext<?>(v5196)
  t116 = (v5189 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
  t117 = (v5199 ^ v5172)
  t118 = (v5206 * v5161)
  t119 = (v5213 ^ v4878)
  t120 = (v5253 + v5245)
  t121 = (v5827 * v3088)
  t122 = zext<?>(v5833)
  t123 = zext<?>(v5836)
  t124 = (v5837 + v5837)
  t125 = (v5829 + v5852)
  t126 = (v5854 - v5844)
  t127 = (v5900 + v5892)
  t128 = (v5856 & v5914)
  t129 = (v5923 >> 0x21)
  t130 = (v5932 >> 0x20)
  t131 = zext<?>(v5941)
  t132 = zext<?>(v5957)
  t133 = (v5858 & v5914)
  t134 = zext<?>(v5981)
  t135 = zext<?>(v5990)
  t136 = (v5991 << 0x21)
  t137 = (v5999 + v5966)
  t138 = (v6006 + v5892)
  t139 = (v5892 + v3075)
  t140 = (v6179 & 0xffffffffffffff00)
  t141 = (v6183 - v6190)
  t142 = (v6192 + v6200)
  t143 = (v6181 - v6190)
  t144 = concat(extract<63:8>(v6279), 0x1)
  t145 = (v6335 | v5025)
  t146 = concat(0xffffffffffffff, ((v6342 == 0) ? 0x1 : 0x0))
  t147 = concat(0xffffffffffffff, (((v6342 == 0) ? 0x1 : 0x0) | 0x1))
  t148 = concat(0xffffffffffffff, ((((v6342 == 0) ? 0x1 : 0x0) | 0x1) & 0xd7))
  t149 = zext<?>(v6398)
  t150 = (v6408 * v3088)
  t151 = (v6410 * v6401)
  t152 = (v6414 + v5829)
  t153 = (v6437 * v6401)
  t154 = (v6439 + v6443)
  t155 = (v6445 + 0x1)
  t156 = (v6453 * v3101)
  t157 = (v6484 - v6477)
  t158 = (v6494 + v6486)
  t159 = (v6935 + v6918)
  t160 = (v7081 + v4689)
  t161 = extract<63:56>(v2048)
  t162 = extract<55:48>(v2048)
  t163 = extract<47:40>(v2048)
  t164 = extract<39:32>(v2048)
  t165 = extract<31:24>(v2048)
  t166 = extract<23:16>(v2048)
  t167 = extract<15:8>(v2048)
  t168 = extract<63:56>(v2050)
  t169 = extract<55:48>(v2050)
  t170 = extract<47:40>(v2050)
  t171 = extract<39:32>(v2050)
  t172 = extract<31:24>(v2050)
  t173 = extract<23:16>(v2050)
  t174 = extract<15:8>(v2050)
  t175 = extract<63:56>(v2054)
  t176 = extract<55:48>(v2054)
  t177 = extract<47:40>(v2054)
  t178 = extract<39:32>(v2054)
  t179 = extract<31:24>(v2054)
  t180 = extract<23:16>(v2054)
  t181 = extract<15:8>(v2054)
  t182 = extract<63:56>(v2058)
  t183 = extract<55:48>(v2058)
  t184 = extract<47:40>(v2058)
  t185 = extract<39:32>(v2058)
  t186 = extract<31:24>(v2058)
  t187 = extract<23:16>(v2058)
  t188 = extract<15:8>(v2058)
  t189 = extract<63:56>(v2056)
  t190 = extract<55:48>(v2056)
  t191 = extract<47:40>(v2056)
  t192 = extract<39:32>(v2056)
  t193 = extract<31:24>(v2056)
  t194 = extract<23:16>(v2056)
  t195 = extract<15:8>(v2056)
  t196 = extract<63:56>(v2051)
  t197 = extract<55:48>(v2051)
  t198 = extract<47:40>(v2051)
  t199 = extract<39:32>(v2051)
  t200 = extract<31:24>(v2051)
  t201 = extract<23:16>(v2051)
  t202 = extract<15:8>(v2051)
  t203 = extract<63:56>(v2053)
  t204 = extract<55:48>(v2053)
  t205 = extract<47:40>(v2053)
  t206 = extract<39:32>(v2053)
  t207 = extract<31:24>(v2053)
  t208 = extract<23:16>(v2053)
  t209 = extract<15:8>(v2053)
  t210 = extract<63:56>(v2055)
  t211 = extract<55:48>(v2055)
  t212 = extract<47:40>(v2055)
  t213 = extract<39:32>(v2055)
  t214 = extract<31:24>(v2055)
  t215 = extract<23:16>(v2055)
  t216 = extract<15:8>(v2055)
  t217 = extract<63:56>(v2057)
  t218 = extract<55:48>(v2057)
  t219 = extract<47:40>(v2057)
  t220 = extract<39:32>(v2057)
  t221 = extract<31:24>(v2057)
  t222 = extract<23:16>(v2057)
  t223 = extract<15:8>(v2057)
  t224 = extract<63:56>(v2403)
  t225 = extract<55:48>(v2403)
  t226 = extract<47:40>(v2403)
  t227 = extract<39:32>(v2403)
  t228 = extract<31:24>(v2403)
  t229 = extract<23:16>(v2403)
  t230 = extract<15:8>(v2403)
  t231 = extract<63:56>(v2059)
  t232 = extract<55:48>(v2059)
  t233 = extract<47:40>(v2059)
  t234 = extract<39:32>(v2059)
  t235 = extract<31:24>(v2059)
  t236 = extract<23:16>(v2059)
  t237 = extract<15:8>(v2059)
  t238 = extract<63:56>(v2049)
  t239 = extract<55:48>(v2049)
  t240 = extract<47:40>(v2049)
  t241 = extract<39:32>(v2049)
  t242 = extract<31:24>(v2049)
  t243 = extract<23:16>(v2049)
  t244 = extract<15:8>(v2049)
  t245 = (v2907 - v2892)
  t246 = (extract<31:0>(v2898) + zext<?>(v2916))
  t247 = extract<63:56>(v3032)
  t248 = extract<55:48>(v3032)
  t249 = extract<47:40>(v3032)
  t250 = extract<39:32>(v3032)
  t251 = extract<31:24>(v3032)
  t252 = extract<23:16>(v3032)
  t253 = extract<15:8>(v3032)
  t254 = extract<63:56>(v3049)
  t255 = extract<55:48>(v3049)
  t256 = extract<47:40>(v3049)
  t257 = extract<39:32>(v3049)
  t258 = extract<31:24>(v3049)
  t259 = extract<23:16>(v3049)
  t260 = extract<15:8>(v3049)
  t261 = extract<63:56>(v3075)
  t262 = extract<55:48>(v3075)
  t263 = extract<47:40>(v3075)
  t264 = extract<39:32>(v3075)
  t265 = extract<31:24>(v3075)
  t266 = extract<23:16>(v3075)
  t267 = extract<15:8>(v3075)
  t268 = extract<63:56>(v3088)
  t269 = extract<55:48>(v3088)
  t270 = extract<47:40>(v3088)
  t271 = extract<39:32>(v3088)
  t272 = extract<31:24>(v3088)
  t273 = extract<23:16>(v3088)
  t274 = extract<15:8>(v3088)
  t275 = extract<63:56>(v3116)
  t276 = extract<55:48>(v3116)
  t277 = extract<47:40>(v3116)
  t278 = extract<39:32>(v3116)
  t279 = extract<31:24>(v3116)
  t280 = extract<23:16>(v3116)
  t281 = extract<15:8>(v3116)
  t282 = extract<63:56>(v3142)
  t283 = extract<55:48>(v3142)
  t284 = extract<47:40>(v3142)
  t285 = extract<39:32>(v3142)
  t286 = extract<31:24>(v3142)
  t287 = extract<23:16>(v3142)
  t288 = extract<15:8>(v3142)
  t289 = extract<63:56>(v3155)
  t290 = extract<55:48>(v3155)
  t291 = extract<47:40>(v3155)
  t292 = extract<39:32>(v3155)
  t293 = extract<31:24>(v3155)
  t294 = extract<23:16>(v3155)
  t295 = extract<15:8>(v3155)
  t296 = extract<63:56>(v3496)
  t297 = extract<55:48>(v3496)
  t298 = extract<47:40>(v3496)
  t299 = extract<39:32>(v3496)
  t300 = extract<31:24>(v3496)
  t301 = extract<23:16>(v3496)
  t302 = extract<15:8>(v3496)
  t303 = (extract<31:0>(v3659) + zext<?>(v3668))
  t304 = extract<63:56>(v3713)
  t305 = extract<55:48>(v3713)
  t306 = extract<47:40>(v3713)
  t307 = extract<39:32>(v3713)
  t308 = extract<31:24>(v3713)
  t309 = extract<23:16>(v3713)
  t310 = extract<15:8>(v3713)
  t311 = extract<31:0>(v4265)
  t312 = extract<31:0>(v4340)
  t313 = extract<31:0>(v4414)
  t314 = extract<31:0>(v4539)
  t315 = (v4585 - v4592)
  t316 = extract<31:0>(v4632)
  t317 = extract<63:56>(v4689)
  t318 = extract<55:48>(v4689)
  t319 = extract<47:40>(v4689)
  t320 = extract<39:32>(v4689)
  t321 = extract<31:24>(v4689)
  t322 = extract<23:16>(v4689)
  t323 = extract<15:8>(v4689)
  t324 = extract<31:0>(v4771)
  t325 = extract<31:0>(v4843)
  t326 = extract<31:0>(v4919)
  t327 = extract<63:56>(v5025)
  t328 = extract<55:48>(v5025)
  t329 = extract<47:40>(v5025)
  t330 = extract<39:32>(v5025)
  t331 = extract<31:24>(v5025)
  t332 = extract<23:16>(v5025)
  t333 = extract<15:8>(v5025)
  t334 = extract<31:0>(v5069)
  t335 = extract<63:56>(v5117)
  t336 = extract<55:48>(v5117)
  t337 = extract<47:40>(v5117)
  t338 = extract<39:32>(v5117)
  t339 = extract<31:24>(v5117)
  t340 = extract<23:16>(v5117)
  t341 = extract<15:8>(v5117)
  t342 = extract<31:0>(v5178)
  t343 = extract<31:0>(v5829)
  t344 = (v5833 & 0x252daec1)
  t345 = (extract<31:0>(v5934) & 0x6e58d257)
  t346 = (v5916 - v5852)
  t347 = (extract<31:0>(v5925) + zext<?>(v5951))
  t348 = (v5916 - v5966)
  t349 = (v5957 - (v5941 + zext<?>(v5975)))
  t350 = (v5981 + 0x772c692b)
  t351 = extract<63:56>(v6301)
  t352 = extract<55:48>(v6301)
  t353 = extract<47:40>(v6301)
  t354 = extract<39:32>(v6301)
  t355 = extract<31:24>(v6301)
  t356 = extract<23:16>(v6301)
  t357 = extract<15:8>(v6301)
  t358 = ((((v6342 == 0) ? 0x1 : 0x0) | 0x1) & 0xd7)
  t359 = zext<?>(v6397)
  t360 = extract<63:56>(v6418)
  t361 = extract<55:48>(v6418)
  t362 = extract<47:40>(v6418)
  t363 = extract<39:32>(v6418)
  t364 = extract<31:24>(v6418)
  t365 = extract<23:16>(v6418)
  t366 = extract<15:8>(v6418)
  t367 = extract<63:56>(v6460)
  t368 = extract<55:48>(v6460)
  t369 = extract<47:40>(v6460)
  t370 = extract<39:32>(v6460)
  t371 = extract<31:24>(v6460)
  t372 = extract<23:16>(v6460)
  t373 = extract<15:8>(v6460)
  t374 = extract<63:56>(v6920)
  t375 = extract<55:48>(v6920)
  t376 = extract<47:40>(v6920)
  t377 = extract<39:32>(v6920)
  t378 = extract<31:24>(v6920)
  t379 = extract<23:16>(v6920)
  t380 = extract<15:8>(v6920)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140192fc3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fc5284: mov rbp, rsp
    rbp = v2770;

    // 0x140fc528e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140fc5296: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140fc529e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140fc52c1: mov rdx, rax
    rdx = v2817;

    // 0x140fc52c4: sub rdx, rdi
    rdx = t1;

    // 0x140fc52c7: mov rsi, r13
    rsi = v2815;

    // 0x140fc52f5: mov r14, rcx
    r14 = v2877;

    // 0x140fc5302: lea r9, [r8 + r10]
    r9 = t2;

    // 0x140fc5306: mov r11, r8
    r11 = v2794;

    // 0x140fc5309: shr r11, 0x21
    r11 = t3;

    // 0x140fc5317: and r9, rcx
    r9 = t4;

    // 0x140fc531d: adc r11d, 0
    r11 = t5;

    // 0x140fc5321: sub r9, rdi
    r9 = t6;

    // 0x140fc5324: add rdi, rsi
    rdi = v2792;

    // 0x140fc5327: shl r11, 0x21
    r11 = t7;

    // 0x140fc532b: sub r9, rsi
    r9 = v2931;

    // 0x140fc532e: add r9, r11
    r9 = t8;

    // 0x140fc5335: add rdi, r9
    rdi = v2939;

    // 0x140fc534a: mov r10, rcx
    r10 = v2999;

    // 0x140fc534d: sub rdx, rsi
    rdx = v2821;

    // 0x140fc5350: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140fc5358: sub rdx, r9
    rdx = v3003;

    // 0x140fc535b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140fc5368: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140fc537d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fc5386: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140fc5392: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140fc539a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140fc53a9: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140fc53b8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140fc53c4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140fc53d3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140fc53e2: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x140fc5412: add rsi, rdx
    rsi = v3174;

    // 0x140fc5439: mov rax, r15
    rax = v3101;

    // 0x140fc544d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2877;

    // 0x140fc5465: sub rax, rdx
    rax = v3288;

    // 0x140fc5478: add rsi, rdx
    rsi = v3314;

    // 0x140fc547b: mov r15, r10
    r15 = v3001;

    // 0x140fc5486: add rsi, rdi
    rsi = v3322;

    // 0x140fc5499: sub rax, r14
    rax = v3364;

    // 0x140fc54b3: mov r10, qword ptr [rbp - 0x80]
    r10 = v3129;

    // 0x140fc54b7: mov rdx, r10
    rdx = v3392;

    // 0x140fc54bd: and rax, r8
    rax = t9;

    // 0x140fc54c0: mov r9, r10
    r9 = v3392;

    // 0x140fc54cb: shr r8, 0x28
    r8 = t10;

    // 0x140fc54d3: add r9, r8
    r9 = v3430;

    // 0x140fc54e3: mov r8, rbx
    r8 = v2796;

    // 0x140fc5505: add r11, r10
    r11 = t11;

    // 0x140fc5513: add rdi, r14
    rdi = v3170;

    // 0x140fc5519: mov rcx, r9
    rcx = v3434;

    // 0x140fc5524: add r9, rax
    r9 = v3527;

    // 0x140fc5529: mov r10, r9
    r10 = v3548;

    // 0x140fc552c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3088;

    // 0x140fc5533: add r10, r10
    r10 = v3568;

    // 0x140fc5536: lea rax, [r9 + r11]
    rax = v3566;

    // 0x140fc553a: mov rdx, rax
    rdx = v3583;

    // 0x140fc553d: sub rax, r10
    rax = v3583;

    // 0x140fc5543: mov rbx, r9
    rbx = v3548;

    // 0x140fc554c: mov rcx, r11
    rcx = v3566;

    // 0x140fc554f: shr rcx, 0x25
    rcx = t12;

    // 0x140fc5553: mov r10, r9
    r10 = v3548;

    // 0x140fc556a: and rdx, rcx
    rdx = t13;

    // 0x140fc556d: shr r11, 0x26
    r11 = t14;

    // 0x140fc5574: adc ebx, r11d
    rbx = t15;

    // 0x140fc5577: and rax, rcx
    rax = t16;

    // 0x140fc557d: sbb ebx, r9d
    rbx = t15;

    // 0x140fc5580: shl rbx, 0x26
    rbx = t17;

    // 0x140fc5584: or rbx, rax
    rbx = t18;

    // 0x140fc558e: sub rbx, rdi
    rbx = v3713;

    // 0x140fc559f: mov r11, r14
    r11 = v3170;

    // 0x140fc55a2: xor r11, r10
    r11 = v3743;

    // 0x140fc55a9: mov rdx, r11
    rdx = v3754;

    // 0x140fc55b7: mov r9, r11
    r9 = v3754;

    // 0x140fc55c4: add rbx, rdi
    rbx = v3519;

    // 0x140fc55d1: mov r15, r14
    r15 = v3170;

    // 0x140fc55d4: mov r8, r14
    r8 = v3170;

    // 0x140fc55d7: xor r15, rdi
    r15 = v3812;

    // 0x140fc55de: mov rdx, r15
    rdx = v3825;

    // 0x140fc55e5: mov r14, r15
    r14 = v3825;

    // 0x140fc560a: mov r10, r8
    r10 = v3816;

    // 0x140fc560d: xor r10, rdi
    r10 = v3880;

    // 0x140fc5614: mov rdx, r10
    rdx = v3891;

    // 0x140fc561b: mov r11, r10
    r11 = v3891;

    // 0x140fc5669: mov r15, r8
    r15 = v3816;

    // 0x140fc5670: xor r15, r11
    r15 = v3999;

    // 0x140fc5677: mov rdx, r15
    rdx = v4021;

    // 0x140fc567e: mov r13, r15
    r13 = v4021;

    // 0x140fc56cc: mov r11, r8
    r11 = v3816;

    // 0x140fc56cf: xor r11, r10
    r11 = v4130;

    // 0x140fc56d6: mov rdx, r11
    rdx = v4141;

    // 0x140fc56dd: mov rbx, r11
    rbx = v4141;

    // 0x140fc5717: mov r8, rax
    r8 = v4226;

    // 0x140fc5728: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3032;

    // 0x140fc572c: mov r10, rbx
    r10 = v4248;

    // 0x140fc572f: xor r10, rsi
    r10 = t19;

    // 0x140fc5732: imul r10, rsi
    r10 = t20;

    // 0x140fc5736: mov rdx, r10
    rdx = v4259;

    // 0x140fc5739: shr rdx, 0x3c
    rdx = t21;

    // 0x140fc573d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2796;

    // 0x140fc5748: mov r9, r10
    r9 = v4259;

    // 0x140fc574d: shr r9, cl
    r9 = t22;

    // 0x140fc5750: mov ecx, edx
    rcx = t23;

    // 0x140fc5752: shr r9, cl
    r9 = t24;

    // 0x140fc5755: xor r9, r10
    r9 = t25;

    // 0x140fc5758: imul r9, rsi
    r9 = t26;

    // 0x140fc5766: mov r11, rbx
    r11 = v4248;

    // 0x140fc5769: xor r11, r10
    r11 = t27;

    // 0x140fc576c: imul r11, r10
    r11 = t28;

    // 0x140fc5770: mov rdx, r11
    rdx = v4334;

    // 0x140fc5773: shr rdx, 0x3c
    rdx = t29;

    // 0x140fc5777: mov rsi, r11
    rsi = v4334;

    // 0x140fc577c: shr rsi, cl
    rsi = t30;

    // 0x140fc577f: mov ecx, edx
    rcx = t31;

    // 0x140fc5781: shr rsi, cl
    rsi = t32;

    // 0x140fc5784: xor rsi, r11
    rsi = t33;

    // 0x140fc5787: imul rsi, r10
    rsi = t34;

    // 0x140fc578b: xor r9, rsi
    r9 = t35;

    // 0x140fc5798: xor r10, r9
    r10 = t36;

    // 0x140fc57a5: mov r11, rbx
    r11 = v4248;

    // 0x140fc57a8: mov r15, rbx
    r15 = v4248;

    // 0x140fc57ab: xor r11, r9
    r11 = t37;

    // 0x140fc57ae: imul r11, r9
    r11 = t38;

    // 0x140fc57b2: mov rdx, r11
    rdx = v4408;

    // 0x140fc57b5: shr rdx, 0x3c
    rdx = t39;

    // 0x140fc57b9: mov rbx, r11
    rbx = v4408;

    // 0x140fc57be: shr rbx, cl
    rbx = t40;

    // 0x140fc57c1: mov ecx, edx
    rcx = t41;

    // 0x140fc57c3: shr rbx, cl
    rbx = t42;

    // 0x140fc57c6: xor rbx, r11
    rbx = t43;

    // 0x140fc57c9: imul rbx, r9
    rbx = t44;

    // 0x140fc57cd: xor rbx, rsi
    rbx = t45;

    // 0x140fc57da: xor rcx, rbx
    rcx = t46;

    // 0x140fc57e4: mov r13, r14
    r13 = v4272;

    // 0x140fc57e7: mov r8, qword ptr [rbp - 0x28]
    r8 = v2815;

    // 0x140fc57ff: sub r9, rdi
    r9 = v4497;

    // 0x140fc5806: or rcx, r10
    rcx = t47;

    // 0x140fc5809: sete bl
    rbx = t48;

    // 0x140fc5816: mov r14, r15
    r14 = v4399;

    // 0x140fc5819: mov r11, r15
    r11 = v4399;

    // 0x140fc581c: xor r11, r10
    r11 = t49;

    // 0x140fc581f: imul r11, r10
    r11 = t50;

    // 0x140fc5823: mov rdx, r11
    rdx = v4533;

    // 0x140fc5826: shr rdx, 0x3c
    rdx = t51;

    // 0x140fc582a: mov r15, r11
    r15 = v4533;

    // 0x140fc582f: shr r15, cl
    r15 = t52;

    // 0x140fc5832: mov ecx, edx
    rcx = t53;

    // 0x140fc5834: shr r15, cl
    r15 = t54;

    // 0x140fc5837: xor r15, r11
    r15 = t55;

    // 0x140fc583a: imul r15, r10
    r15 = t56;

    // 0x140fc5841: xor r15, rsi
    r15 = t57;

    // 0x140fc5853: sete dl
    rdx = t58;

    // 0x140fc5856: mov r11, rdx
    r11 = v4609;

    // 0x140fc5867: mov r10, r14
    r10 = v4522;

    // 0x140fc586a: xor r10, r8
    r10 = t59;

    // 0x140fc586d: imul r10, r8
    r10 = t60;

    // 0x140fc5871: mov rdx, r10
    rdx = v4626;

    // 0x140fc5874: shr rdx, 0x3c
    rdx = t61;

    // 0x140fc5878: mov r14, r10
    r14 = v4626;

    // 0x140fc587d: shr r14, cl
    r14 = t62;

    // 0x140fc5880: mov ecx, edx
    rcx = t63;

    // 0x140fc5882: shr r14, cl
    r14 = t64;

    // 0x140fc588c: xor r14, r10
    r14 = t65;

    // 0x140fc588f: imul r14, r8
    r14 = t66;

    // 0x140fc5893: xor r14, rsi
    r14 = t67;

    // 0x140fc589d: add r9, rdi
    r9 = v4469;

    // 0x140fc58a0: mov rax, r14
    rax = v4689;

    // 0x140fc58a3: sub rax, r9
    rax = v4715;

    // 0x140fc58b7: add rcx, rax
    rcx = t68;

    // 0x140fc58be: mov r10, rcx
    r10 = v4746;

    // 0x140fc58cb: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3075;

    // 0x140fc58cf: mov r8, rbx
    r8 = v4754;

    // 0x140fc58d2: xor r8, rdi
    r8 = t69;

    // 0x140fc58d5: imul r8, rdi
    r8 = t70;

    // 0x140fc58d9: mov rdx, r8
    rdx = v4765;

    // 0x140fc58dc: shr rdx, 0x3c
    rdx = t71;

    // 0x140fc58e7: mov rsi, r8
    rsi = v4765;

    // 0x140fc58ec: shr rsi, cl
    rsi = t72;

    // 0x140fc58ef: mov ecx, edx
    rcx = t73;

    // 0x140fc58f1: shr rsi, cl
    rsi = t74;

    // 0x140fc58f4: add r10, r9
    r10 = v4707;

    // 0x140fc58f7: mov r14, r10
    r14 = v4816;

    // 0x140fc5904: mov r11, rbx
    r11 = v4754;

    // 0x140fc5907: xor r11, r10
    r11 = t75;

    // 0x140fc590a: imul r11, r10
    r11 = t76;

    // 0x140fc590e: mov rdx, r11
    rdx = v4837;

    // 0x140fc5911: shr rdx, 0x3c
    rdx = t77;

    // 0x140fc5915: mov r9, r11
    r9 = v4837;

    // 0x140fc591a: shr r9, cl
    r9 = t78;

    // 0x140fc591d: mov ecx, edx
    rcx = t79;

    // 0x140fc591f: shr r9, cl
    r9 = t80;

    // 0x140fc5922: xor rsi, r8
    rsi = t81;

    // 0x140fc5925: imul rsi, rdi
    rsi = t82;

    // 0x140fc5929: xor r9, r11
    r9 = t83;

    // 0x140fc592c: imul r9, r10
    r9 = t84;

    // 0x140fc5930: xor r9, rsi
    r9 = t85;

    // 0x140fc593d: mov r11, rbx
    r11 = v4754;

    // 0x140fc5940: mov r8, rbx
    r8 = v4754;

    // 0x140fc5943: xor r8, rdi
    r8 = t86;

    // 0x140fc5946: imul r8, rdi
    r8 = t87;

    // 0x140fc594a: mov rdx, r8
    rdx = v4913;

    // 0x140fc594d: shr rdx, 0x3c
    rdx = t88;

    // 0x140fc5951: mov r10, r8
    r10 = v4913;

    // 0x140fc5956: shr r10, cl
    r10 = t89;

    // 0x140fc5959: mov ecx, edx
    rcx = t90;

    // 0x140fc595b: shr r10, cl
    r10 = t91;

    // 0x140fc5968: xor rcx, r9
    rcx = t92;

    // 0x140fc596b: xor r10, r8
    r10 = t93;

    // 0x140fc596e: imul r10, rdi
    r10 = t94;

    // 0x140fc5972: xor r10, rsi
    r10 = t95;

    // 0x140fc597f: xor rdi, r10
    rdi = t96;

    // 0x140fc5985: mov rbx, r13
    rbx = v4475;

    // 0x140fc5988: mov r8, qword ptr [rbp - 0x10]
    r8 = v2877;

    // 0x140fc5999: sub r13, r14
    r13 = v4996;

    // 0x140fc599c: mov r15, r14
    r15 = v4824;

    // 0x140fc59ad: or rdi, rcx
    rdi = t97;

    // 0x140fc59b7: sete dil
    rdi = t98;

    // 0x140fc59bb: and dil, r8b
    rdi = t99;

    // 0x140fc59c8: mov r9, r11
    r9 = v4902;

    // 0x140fc59cb: xor r9, r8
    r9 = t100;

    // 0x140fc59ce: imul r9, r8
    r9 = t101;

    // 0x140fc59d2: mov rdx, r9
    rdx = v5063;

    // 0x140fc59d5: shr rdx, 0x3c
    rdx = t102;

    // 0x140fc59d9: mov r10, r9
    r10 = v5063;

    // 0x140fc59de: shr r10, cl
    r10 = t103;

    // 0x140fc59e1: mov ecx, edx
    rcx = t104;

    // 0x140fc59e3: shr r10, cl
    r10 = t105;

    // 0x140fc59e6: xor r10, r9
    r10 = t106;

    // 0x140fc59e9: imul r10, r8
    r10 = t107;

    // 0x140fc59ed: xor r10, rsi
    r10 = t108;

    // 0x140fc59fa: xor rcx, r10
    rcx = t109;

    // 0x140fc5a09: sete dl
    rdx = t110;

    // 0x140fc5a12: mov r14, rdx
    r14 = v5141;

    // 0x140fc5a23: mov r8, r11
    r8 = v4902;

    // 0x140fc5a26: xor r8, rdi
    r8 = t111;

    // 0x140fc5a29: imul r8, rdi
    r8 = t112;

    // 0x140fc5a2d: mov rdx, r8
    rdx = v5172;

    // 0x140fc5a30: shr rdx, 0x3c
    rdx = t113;

    // 0x140fc5a34: mov r9, r8
    r9 = v5172;

    // 0x140fc5a39: shr r9, cl
    r9 = t114;

    // 0x140fc5a3c: mov ecx, edx
    rcx = t115;

    // 0x140fc5a3e: shr r9, cl
    r9 = t116;

    // 0x140fc5a41: xor r9, r8
    r9 = t117;

    // 0x140fc5a44: imul r9, rdi
    r9 = t118;

    // 0x140fc5a48: xor r9, rsi
    r9 = t119;

    // 0x140fc5a4b: sub r9, r15
    r9 = v5217;

    // 0x140fc5a4e: mov rsi, r15
    rsi = v5006;

    // 0x140fc5a58: sub r9, r13
    r9 = v5224;

    // 0x140fc5a65: add r12, r9
    r12 = t120;

    // 0x140fc5a72: mov r15, qword ptr [rbp - 0x30]
    r15 = v3062;

    // 0x140fc5a76: mov r9, r15
    r9 = v5265;

    // 0x140fc5a80: mov rdx, r9
    rdx = v5276;

    // 0x140fc5a8d: mov rdi, r9
    rdi = v5276;

    // 0x140fc5aa7: mov r11, r15
    r11 = v5265;

    // 0x140fc5ab1: mov rdx, r11
    rdx = v5344;

    // 0x140fc5ab8: mov r9, r11
    r9 = v5344;

    // 0x140fc5add: mov r10, r15
    r10 = v5265;

    // 0x140fc5ae7: mov rdx, r10
    rdx = v5410;

    // 0x140fc5aee: mov r11, r10
    r11 = v5410;

    // 0x140fc5b26: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3001;

    // 0x140fc5b31: add r8, rsi
    r8 = v5232;

    // 0x140fc5b3e: sub r10, r8
    r10 = v5504;

    // 0x140fc5b61: mov r9, r15
    r9 = v5265;

    // 0x140fc5b6b: mov rsi, r9
    rsi = v5551;

    // 0x140fc5b72: mov rdx, r9
    rdx = v5551;

    // 0x140fc5ba7: mov rbx, rdx
    rbx = v5625;

    // 0x140fc5bbf: mov rdx, r15
    rdx = v5654;

    // 0x140fc5bc6: mov r11, r15
    r11 = v5654;

    // 0x140fc5bdd: sub r11, qword ptr [rbp - 0x90]
    r11 = v5698;

    // 0x140fc5be4: sub r11, r13
    r11 = v5705;

    // 0x140fc5be7: sub r11, r12
    r11 = v5713;

    // 0x140fc5bea: sub r11, r10
    r11 = v5721;

    // 0x140fc5bfa: add r8, qword ptr [rbp - 0x40]
    r8 = v3011;

    // 0x140fc5bfe: add r8, r10
    r8 = v5747;

    // 0x140fc5c12: add rax, rcx
    rax = v5765;

    // 0x140fc5c39: add rsi, rcx
    rsi = v5798;

    // 0x140fc5c46: imul rdx, qword ptr [rbp - 0x20]
    rdx = t121;

    // 0x140fc5c4b: mov ecx, edx
    rcx = t122;

    // 0x140fc5c4d: and ecx, 0x252daec1
    rcx = t123;

    // 0x140fc5c53: add rcx, rcx
    rcx = t124;

    // 0x140fc5c60: lea r11, [rdx + rbx]
    r11 = t125;

    // 0x140fc5c64: mov r14, r11
    r14 = v5854;

    // 0x140fc5c67: sub r11, rcx
    r11 = t126;

    // 0x140fc5c6a: mov r13, qword ptr [rbp - 0x28]
    r13 = v4660;

    // 0x140fc5c6e: mov r8, r13
    r8 = v5866;

    // 0x140fc5c71: mov rax, qword ptr [rbp - 0xb8]
    rax = v4479;

    // 0x140fc5c78: or r8, rax
    r8 = v5870;

    // 0x140fc5c8c: mov r9, qword ptr [rbp - 0x68]
    r9 = v3032;

    // 0x140fc5c90: add r9, rdi
    r9 = t127;

    // 0x140fc5ca1: and r14, r12
    r14 = t128;

    // 0x140fc5ca4: mov r10, rdx
    r10 = v5829;

    // 0x140fc5ca7: shr r10, 0x21
    r10 = t129;

    // 0x140fc5cab: mov r15, rdx
    r15 = v5829;

    // 0x140fc5cae: shr r15, 0x20
    r15 = t130;

    // 0x140fc5cb2: and r15d, 0x6e58d257
    r15 = t131;

    // 0x140fc5cbc: adc r10d, 0
    r10 = t132;

    // 0x140fc5cc0: and r11, r12
    r11 = t133;

    // 0x140fc5cc6: sbb r10d, r15d
    r10 = t134;

    // 0x140fc5cc9: add r10d, 0x772c692b
    r10 = t135;

    // 0x140fc5cd0: shl r10, 0x21
    r10 = t136;

    // 0x140fc5cd4: add r10, r11
    r10 = t137;

    // 0x140fc5cd7: add r10, rdi
    r10 = t138;

    // 0x140fc5cda: add rdi, qword ptr [rbp - 0x70]
    rdi = t139;

    // 0x140fc5cde: sub r10, r8
    r10 = v6014;

    // 0x140fc5ce1: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5008;

    // 0x140fc5cec: sub rdi, r8
    rdi = v6022;

    // 0x140fc5cef: add r8, r10
    r8 = v6040;

    // 0x140fc5cf2: sub rdi, r10
    rdi = v6044;

    // 0x140fc5cf5: sub r9, r8
    r9 = v5902;

    // 0x140fc5cf8: add rsi, r8
    rsi = v5819;

    // 0x140fc5cfb: mov r8, r9
    r8 = v6068;

    // 0x140fc5cfe: mov r12, qword ptr [rbp - 0x60]
    r12 = v5141;

    // 0x140fc5d06: sub rdi, r8
    rdi = v6060;

    // 0x140fc5d09: sub r9, r8
    r9 = v6068;

    // 0x140fc5d0c: add rsi, r8
    rsi = v6076;

    // 0x140fc5d0f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5514;

    // 0x140fc5d1a: sub r9, rdi
    r9 = v6100;

    // 0x140fc5d1d: add rsi, rdi
    rsi = v6108;

    // 0x140fc5d32: add rdi, r9
    rdi = v6140;

    // 0x140fc5d35: mov r9, qword ptr [rbp - 0x18]
    r9 = v2796;

    // 0x140fc5d42: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3049;

    // 0x140fc5d49: mov r8, r14
    r8 = v6179;

    // 0x140fc5d4c: and r14, 0xffffffffffffff00
    r14 = t140;

    // 0x140fc5d53: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3142;

    // 0x140fc5d5a: sub r14, r11
    r14 = t141;

    // 0x140fc5d60: add r14, rsi
    r14 = t142;

    // 0x140fc5d63: sub r8, r11
    r8 = t143;

    // 0x140fc5d66: mov rsi, r13
    rsi = v5866;

    // 0x140fc5d69: or rsi, r12
    rsi = v6086;

    // 0x140fc5d6c: or rax, r15
    rax = v6038;

    // 0x140fc5d6f: mov r12, r15
    r12 = v6038;

    // 0x140fc5d72: mov r10, rsi
    r10 = v6220;

    // 0x140fc5d75: or r10, rax
    r10 = v6227;

    // 0x140fc5d78: mov r13, rax
    r13 = v6227;

    // 0x140fc5d7f: add r11, r10
    r11 = v6190;

    // 0x140fc5d82: sub r14, r10
    r14 = v6202;

    // 0x140fc5d85: sub r8, r10
    r8 = v6210;

    // 0x140fc5d8c: add r11, r14
    r11 = v6251;

    // 0x140fc5d8f: sub r8, r14
    r8 = v6267;

    // 0x140fc5d92: mov r14, qword ptr [rbp - 0x10]
    r14 = v5625;

    // 0x140fc5d9a: add r8, r11
    r8 = v6279;

    // 0x140fc5da0: mov r15, r9
    r15 = v6160;

    // 0x140fc5da5: mov r10, r14
    r10 = v6295;

    // 0x140fc5da8: mov r9, r14
    r9 = v6295;

    // 0x140fc5dab: or r10, rcx
    r10 = v6116;

    // 0x140fc5dae: mov r11b, byte ptr [rbp - 1]
    r11 = t144;

    // 0x140fc5db5: mov rax, qword ptr [rbp - 0xa8]
    rax = v5117;

    // 0x140fc5dbc: or rax, qword ptr [rbp - 0xb0]
    rax = t145;

    // 0x140fc5dc3: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x140fc5dca: mov rax, qword ptr [rbp - 0x30]
    rax = v5777;

    // 0x140fc5dd9: setne dil
    rdi = t146;

    // 0x140fc5ddd: or dil, r11b
    rdi = t147;

    // 0x140fc5de0: and dil, bl
    rdi = t148;

    // 0x140fc5de3: movzx edi, dil
    rdi = t149;

    // 0x140fc5de7: or rdi, r10
    rdi = v6399;

    // 0x140fc5df4: imul r8, qword ptr [rbp - 0x20]
    r8 = t150;

    // 0x140fc5df9: imul r8, rdi
    r8 = t151;

    // 0x140fc5dfd: add r8, rdx
    r8 = t152;

    // 0x140fc5e11: imul rdx, rdi
    rdx = t153;

    // 0x140fc5e1f: add rdx, rdi
    rdx = t154;

    // 0x140fc5e22: inc rdx
    rdx = t155;

    // 0x140fc5e25: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t156;

    // 0x140fc5e41: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3116;

    // 0x140fc5e48: sub r8, rdx
    r8 = t157;

    // 0x140fc5e55: add rdi, r8
    rdi = t158;

    // 0x140fc5e58: or r13, rcx
    r13 = v6116;

    // 0x140fc5e5b: mov rbx, rcx
    rbx = v6116;

    // 0x140fc5e5e: or r13, rsi
    r13 = v6220;

    // 0x140fc5e65: or r13, r9
    r13 = v6317;

    // 0x140fc5e79: add rsi, r13
    rsi = v6549;

    // 0x140fc5e83: mov rsi, r14
    rsi = v6344;

    // 0x140fc5e93: mov rax, qword ptr [rbp - 0x58]
    rax = v3935;

    // 0x140fc5eaf: mov r10, qword ptr [rbp - 0x38]
    r10 = v5872;

    // 0x140fc5ed4: add r13, rdx
    r13 = v6649;

    // 0x140fc5edb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3496;

    // 0x140fc5ee6: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3816;

    // 0x140fc5eea: add rdi, qword ptr [rbp - 0x88]
    rdi = v3477;

    // 0x140fc5ef1: sub rdi, r10
    rdi = v6671;

    // 0x140fc5efc: add rdi, r10
    rdi = v6665;

    // 0x140fc5f03: sub rcx, rdi
    rcx = v6663;

    // 0x140fc5f06: mov r11, rcx
    r11 = v6721;

    // 0x140fc5f09: mov r14, qword ptr [rbp - 0x60]
    r14 = v5141;

    // 0x140fc5f11: sub rdx, r13
    rdx = v6645;

    // 0x140fc5f1e: add rdi, rdx
    rdi = v6745;

    // 0x140fc5f25: sub rdx, rdi
    rdx = v6737;

    // 0x140fc5f32: add r8, rdx
    r8 = v6767;

    // 0x140fc5f39: or r14, r12
    r14 = v6234;

    // 0x140fc5f3c: mov rax, qword ptr [rbp - 0x80]
    rax = v3129;

    // 0x140fc5f60: add r15, rax
    r15 = v6788;

    // 0x140fc5f63: mov r14, r12
    r14 = v6802;

    // 0x140fc5f66: sub r14, rax
    r14 = v6814;

    // 0x140fc5f69: add r14, qword ptr [rbp - 0x100]
    r14 = v3713;

    // 0x140fc5f74: add r15, r14
    r15 = v6832;

    // 0x140fc5f77: sub r12, r14
    r12 = v6802;

    // 0x140fc5f7a: mov r9, qword ptr [rbp - 0x10]
    r9 = v5625;

    // 0x140fc5f82: add r12, r15
    r12 = v6836;

    // 0x140fc5f8c: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4209;

    // 0x140fc5f9a: mov rax, qword ptr [rbp - 0x78]
    rax = v4101;

    // 0x140fc5fa1: or rax, r9
    rax = v6888;

    // 0x140fc5fae: imul r14, rax
    r14 = v6902;

    // 0x140fc5fbf: mov r14, qword ptr [rbp - 0x120]
    r14 = v3155;

    // 0x140fc5fc6: imul r15, r14
    r15 = v6918;

    // 0x140fc5fd1: mov r15, qword ptr [rbp - 0x88]
    r15 = v3477;

    // 0x140fc5fd8: add r15, r14
    r15 = t159;

    // 0x140fc5fdb: sub r15, r10
    r15 = v6937;

    // 0x140fc5fde: sub r15, qword ptr [rbp - 0x50]
    r15 = v6945;

    // 0x140fc5fe2: mov rax, qword ptr [rbp - 0x110]
    rax = v3444;

    // 0x140fc5fe9: add rax, qword ptr [rbp - 0x18]
    rax = v6961;

    // 0x140fc5fed: sub r15, r11
    r15 = v6953;

    // 0x140fc5ff0: sub rcx, r11
    rcx = v6721;

    // 0x140fc5ff3: add rax, r11
    rax = v6963;

    // 0x140fc5ff6: mov r14, rbx
    r14 = v6511;

    // 0x140fc5ffd: sub rcx, r15
    rcx = v6979;

    // 0x140fc6000: add rax, r15
    rax = v6987;

    // 0x140fc6014: add r10, rcx
    r10 = v7019;

    // 0x140fc6017: mov r12, rsi
    r12 = v6576;

    // 0x140fc602f: add r10, qword ptr [rbp - 0x20]
    r10 = v7054;

    // 0x140fc6044: add rsi, qword ptr [rbp - 0xc8]
    rsi = t160;

    // 0x140fc6050: mov r11, qword ptr [rbp - 0x118]
    r11 = v3103;

    // 0x140fc6057: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3011;

    // 0x140fc606b: add r10, rsi
    r10 = v7109;

    // 0x140fc6085: sub rdx, r8
    rdx = v6759;

    // 0x140fc6092: add r10, rdx
    r10 = v7150;

    // 0x140fc6099: sub rdx, r10
    rdx = v7142;

    // 0x140fc60a0: add rsi, r11
    rsi = v7095;

    // 0x140fc60a3: add rsi, r13
    rsi = v7176;

    // 0x140fc60a6: add rsi, rdi
    rsi = v7184;

    // 0x140fc60a9: add rsi, r8
    rsi = v7192;

    // 0x140fc60ac: add rsi, r10
    rsi = v7200;

    // 0x140fc60af: add rsi, rdx
    rsi = v7208;

    // 0x140fc60ca: pop rbp
    rbp = v2057;

    // 0x14044b63b: mov rsp, r12
    rsp = v7039;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6152;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6301;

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
    rsi = v6418;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6557;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6858;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6920;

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
    rdx = v7031;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044b64b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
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
    *(uint8_t*)0x7fff001fee77 = t168;
    *(uint8_t*)0x7fff001fee76 = t169;
    *(uint8_t*)0x7fff001fee75 = t170;
    *(uint8_t*)0x7fff001fee74 = t171;
    *(uint8_t*)0x7fff001fee73 = t172;
    *(uint8_t*)0x7fff001fee72 = t173;
    *(uint8_t*)0x7fff001fee71 = t174;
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
    *(uint8_t*)0x7fff001fee97 = t175;
    *(uint8_t*)0x7fff001fee96 = t176;
    *(uint8_t*)0x7fff001fee95 = t177;
    *(uint8_t*)0x7fff001fee94 = t178;
    *(uint8_t*)0x7fff001fee93 = t179;
    *(uint8_t*)0x7fff001fee92 = t180;
    *(uint8_t*)0x7fff001fee91 = t181;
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
    *(uint8_t*)0x7fff001feecf = t182;
    *(uint8_t*)0x7fff001feece = t183;
    *(uint8_t*)0x7fff001feecd = t184;
    *(uint8_t*)0x7fff001feecc = t185;
    *(uint8_t*)0x7fff001feecb = t186;
    *(uint8_t*)0x7fff001feeca = t187;
    *(uint8_t*)0x7fff001feec9 = t188;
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
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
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
    *(uint8_t*)0x7fff001fef2f = t196;
    *(uint8_t*)0x7fff001fef2e = t197;
    *(uint8_t*)0x7fff001fef2d = t198;
    *(uint8_t*)0x7fff001fef2c = t199;
    *(uint8_t*)0x7fff001fef2b = t200;
    *(uint8_t*)0x7fff001fef2a = t201;
    *(uint8_t*)0x7fff001fef29 = t202;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t203;
    *(uint8_t*)0x7fff001fef3e = t204;
    *(uint8_t*)0x7fff001fef3d = t205;
    *(uint8_t*)0x7fff001fef3c = t206;
    *(uint8_t*)0x7fff001fef3b = t207;
    *(uint8_t*)0x7fff001fef3a = t208;
    *(uint8_t*)0x7fff001fef39 = t209;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t210;
    *(uint8_t*)0x7fff001fef46 = t211;
    *(uint8_t*)0x7fff001fef45 = t212;
    *(uint8_t*)0x7fff001fef44 = t213;
    *(uint8_t*)0x7fff001fef43 = t214;
    *(uint8_t*)0x7fff001fef42 = t215;
    *(uint8_t*)0x7fff001fef41 = t216;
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
    *(uint8_t*)0x7fff001fef67 = t217;
    *(uint8_t*)0x7fff001fef66 = t218;
    *(uint8_t*)0x7fff001fef65 = t219;
    *(uint8_t*)0x7fff001fef64 = t220;
    *(uint8_t*)0x7fff001fef63 = t221;
    *(uint8_t*)0x7fff001fef62 = t222;
    *(uint8_t*)0x7fff001fef61 = t223;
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
    *(uint8_t*)0x7fff001fef97 = t224;
    *(uint8_t*)0x7fff001fef96 = t225;
    *(uint8_t*)0x7fff001fef95 = t226;
    *(uint8_t*)0x7fff001fef94 = t227;
    *(uint8_t*)0x7fff001fef93 = t228;
    *(uint8_t*)0x7fff001fef92 = t229;
    *(uint8_t*)0x7fff001fef91 = t230;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t231;
    *(uint8_t*)0x7fff001fef9e = t232;
    *(uint8_t*)0x7fff001fef9d = t233;
    *(uint8_t*)0x7fff001fef9c = t234;
    *(uint8_t*)0x7fff001fef9b = t235;
    *(uint8_t*)0x7fff001fef9a = t236;
    *(uint8_t*)0x7fff001fef99 = t237;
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
    *(uint8_t*)0x7fff001fefb7 = t238;
    *(uint8_t*)0x7fff001fefb6 = t239;
    *(uint8_t*)0x7fff001fefb5 = t240;
    *(uint8_t*)0x7fff001fefb4 = t241;
    *(uint8_t*)0x7fff001fefb3 = t242;
    *(uint8_t*)0x7fff001fefb2 = t243;
    *(uint8_t*)0x7fff001fefb1 = t244;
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

    // 0x14045dae5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140192fd4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140192fe5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fc5283: push rbp
    *(uint8_t*)0x7fff001fee37 = t217;
    *(uint8_t*)0x7fff001fee36 = t218;
    *(uint8_t*)0x7fff001fee35 = t219;
    *(uint8_t*)0x7fff001fee34 = t220;
    *(uint8_t*)0x7fff001fee33 = t221;
    *(uint8_t*)0x7fff001fee32 = t222;
    *(uint8_t*)0x7fff001fee31 = t223;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fc52b3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xeeb4b9636862b4a2;

    // 0x140fc52ca: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2815;

    // 0x140fc52dc: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x7d7c5966cd53a881;

    // 0x140fc52df: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140fc52ef: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x7d7c5966cd53a882;

    // 0x140fc52f8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x140fc531a: cmp r9, r10
    *(bytes<0>*)<sym> = t245;

    // 0x140fc531d: adc r11d, 0
    *(bytes<0>*)<sym> = t246;

    // 0x140fc5344: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x44479df052e0b876;

    // 0x140fc5354: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x56;
    *(uint8_t*)0x7fff001fedf6 = 0xe2;
    *(uint8_t*)0x7fff001fedf5 = 0xd6;
    *(uint8_t*)0x7fff001fedf4 = 0x68;
    *(uint8_t*)0x7fff001fedf3 = 0x6b;
    *(uint8_t*)0x7fff001fedf2 = 0xd2;
    *(uint8_t*)0x7fff001fedf1 = 0x22;
    *(uint64_t*)0x7fff001fedf0 = v3011;

    // 0x140fc5360: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t247;
    *(uint8_t*)0x7fff001fedce = t248;
    *(uint8_t*)0x7fff001fedcd = t249;
    *(uint8_t*)0x7fff001fedcc = t250;
    *(uint8_t*)0x7fff001fedcb = t251;
    *(uint8_t*)0x7fff001fedca = t252;
    *(uint8_t*)0x7fff001fedc9 = t253;
    *(uint64_t*)0x7fff001fedc8 = v3032;

    // 0x140fc536d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t254;
    *(uint8_t*)0x7fff001fed4e = t255;
    *(uint8_t*)0x7fff001fed4d = t256;
    *(uint8_t*)0x7fff001fed4c = t257;
    *(uint8_t*)0x7fff001fed4b = t258;
    *(uint8_t*)0x7fff001fed4a = t259;
    *(uint8_t*)0x7fff001fed49 = t260;
    *(uint64_t*)0x7fff001fed48 = v3049;

    // 0x140fc5379: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3062;

    // 0x140fc5382: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t261;
    *(uint8_t*)0x7fff001fedc6 = t262;
    *(uint8_t*)0x7fff001fedc5 = t263;
    *(uint8_t*)0x7fff001fedc4 = t264;
    *(uint8_t*)0x7fff001fedc3 = t265;
    *(uint8_t*)0x7fff001fedc2 = t266;
    *(uint8_t*)0x7fff001fedc1 = t267;
    *(uint64_t*)0x7fff001fedc0 = v3075;

    // 0x140fc538e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t268;
    *(uint8_t*)0x7fff001fee16 = t269;
    *(uint8_t*)0x7fff001fee15 = t270;
    *(uint8_t*)0x7fff001fee14 = t271;
    *(uint8_t*)0x7fff001fee13 = t272;
    *(uint8_t*)0x7fff001fee12 = t273;
    *(uint8_t*)0x7fff001fee11 = t274;
    *(uint64_t*)0x7fff001fee10 = v3088;

    // 0x140fc53a2: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3103;

    // 0x140fc53b1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t275;
    *(uint8_t*)0x7fff001fed3e = t276;
    *(uint8_t*)0x7fff001fed3d = t277;
    *(uint8_t*)0x7fff001fed3c = t278;
    *(uint8_t*)0x7fff001fed3b = t279;
    *(uint8_t*)0x7fff001fed3a = t280;
    *(uint8_t*)0x7fff001fed39 = t281;
    *(uint64_t*)0x7fff001fed38 = v3116;

    // 0x140fc53c0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3129;

    // 0x140fc53cc: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t282;
    *(uint8_t*)0x7fff001fed5e = t283;
    *(uint8_t*)0x7fff001fed5d = t284;
    *(uint8_t*)0x7fff001fed5c = t285;
    *(uint8_t*)0x7fff001fed5b = t286;
    *(uint8_t*)0x7fff001fed5a = t287;
    *(uint8_t*)0x7fff001fed59 = t288;
    *(uint64_t*)0x7fff001fed58 = v3142;

    // 0x140fc53db: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t289;
    *(uint8_t*)0x7fff001fed16 = t290;
    *(uint8_t*)0x7fff001fed15 = t291;
    *(uint8_t*)0x7fff001fed14 = t292;
    *(uint8_t*)0x7fff001fed13 = t293;
    *(uint8_t*)0x7fff001fed12 = t294;
    *(uint8_t*)0x7fff001fed11 = t295;
    *(uint64_t*)0x7fff001fed10 = v3155;

    // 0x140fc543c: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3101;

    // 0x140fc547e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3001;

    // 0x140fc54e6: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x140fc54ea: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x78;
    *(uint8_t*)0x7fff001fed26 = 0xb;
    *(uint8_t*)0x7fff001fed25 = 0x9b;
    *(uint8_t*)0x7fff001fed24 = 0x6b;
    *(uint8_t*)0x7fff001fed23 = 0x81;
    *(uint8_t*)0x7fff001fed22 = 0x55;
    *(uint8_t*)0x7fff001fed21 = 0xad;
    *(uint64_t*)0x7fff001fed20 = v3444;

    // 0x140fc54fe: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v3477;

    // 0x140fc5508: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t296;
    *(uint8_t*)0x7fff001fed2e = t297;
    *(uint8_t*)0x7fff001fed2d = t298;
    *(uint8_t*)0x7fff001fed2c = t299;
    *(uint8_t*)0x7fff001fed2b = t300;
    *(uint8_t*)0x7fff001fed2a = t301;
    *(uint8_t*)0x7fff001fed29 = t302;
    *(uint64_t*)0x7fff001fed28 = v3496;

    // 0x140fc5571: cmp rdx, r10
    *(bytes<0>*)<sym> = v3652;

    // 0x140fc5574: adc ebx, r11d
    *(bytes<0>*)<sym> = t303;

    // 0x140fc557a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc5587: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t304;
    *(uint8_t*)0x7fff001fed36 = t305;
    *(uint8_t*)0x7fff001fed35 = t306;
    *(uint8_t*)0x7fff001fed34 = t307;
    *(uint8_t*)0x7fff001fed33 = t308;
    *(uint8_t*)0x7fff001fed32 = t309;
    *(uint8_t*)0x7fff001fed31 = t310;
    *(uint64_t*)0x7fff001fed30 = v3713;

    // 0x140fc5632: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3935;

    // 0x140fc5658: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3986;

    // 0x140fc566c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3816;

    // 0x140fc5695: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3804;

    // 0x140fc56b5: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4101;

    // 0x140fc5700: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaa056022e1644f05;

    // 0x140fc5706: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4209;

    // 0x140fc571a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4226;

    // 0x140fc5750: mov ecx, edx
    *(bytes<0>*)<sym> = t311;

    // 0x140fc577f: mov ecx, edx
    *(bytes<0>*)<sym> = t312;

    // 0x140fc57c1: mov ecx, edx
    *(bytes<0>*)<sym> = t313;

    // 0x140fc57ee: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4479;

    // 0x140fc5832: mov ecx, edx
    *(bytes<0>*)<sym> = t314;

    // 0x140fc5850: cmp r15, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x140fc5880: mov ecx, edx
    *(bytes<0>*)<sym> = t316;

    // 0x140fc5888: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4660;

    // 0x140fc5896: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t317;
    *(uint8_t*)0x7fff001fed6e = t318;
    *(uint8_t*)0x7fff001fed6d = t319;
    *(uint8_t*)0x7fff001fed6c = t320;
    *(uint8_t*)0x7fff001fed6b = t321;
    *(uint8_t*)0x7fff001fed6a = t322;
    *(uint8_t*)0x7fff001fed69 = t323;
    *(uint64_t*)0x7fff001fed68 = v4689;

    // 0x140fc58a6: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140fc58ef: mov ecx, edx
    *(bytes<0>*)<sym> = t324;

    // 0x140fc591d: mov ecx, edx
    *(bytes<0>*)<sym> = t325;

    // 0x140fc5959: mov ecx, edx
    *(bytes<0>*)<sym> = t326;

    // 0x140fc59a2: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5008;

    // 0x140fc59b0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t327;
    *(uint8_t*)0x7fff001fed86 = t328;
    *(uint8_t*)0x7fff001fed85 = t329;
    *(uint8_t*)0x7fff001fed84 = t330;
    *(uint8_t*)0x7fff001fed83 = t331;
    *(uint8_t*)0x7fff001fed82 = t332;
    *(uint8_t*)0x7fff001fed81 = t333;
    *(uint64_t*)0x7fff001fed80 = v5025;

    // 0x140fc59e1: mov ecx, edx
    *(bytes<0>*)<sym> = t334;

    // 0x140fc59fd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t335;
    *(uint8_t*)0x7fff001fed8e = t336;
    *(uint8_t*)0x7fff001fed8d = t337;
    *(uint8_t*)0x7fff001fed8c = t338;
    *(uint8_t*)0x7fff001fed8b = t339;
    *(uint8_t*)0x7fff001fed8a = t340;
    *(uint8_t*)0x7fff001fed89 = t341;
    *(uint64_t*)0x7fff001fed88 = v5117;

    // 0x140fc5a15: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5141;

    // 0x140fc5a3c: mov ecx, edx
    *(bytes<0>*)<sym> = t342;

    // 0x140fc5a51: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5006;

    // 0x140fc5b45: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5514;

    // 0x140fc5b96: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdb4076e61c5202ba;

    // 0x140fc5baa: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5625;

    // 0x140fc5c15: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xb7;
    *(uint8_t*)0x7fff001fee06 = 0x93;
    *(uint8_t*)0x7fff001fee05 = 0xea;
    *(uint8_t*)0x7fff001fee04 = 0x6e;
    *(uint8_t*)0x7fff001fee03 = 0xc0;
    *(uint8_t*)0x7fff001fee02 = 0x67;
    *(uint8_t*)0x7fff001fee01 = 0xe7;
    *(uint64_t*)0x7fff001fee00 = v5777;

    // 0x140fc5c4b: mov ecx, edx
    *(bytes<0>*)<sym> = t343;

    // 0x140fc5c4d: and ecx, 0x252daec1
    *(bytes<0>*)<sym> = t344;

    // 0x140fc5c7b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5872;

    // 0x140fc5cb2: and r15d, 0x6e58d257
    *(bytes<0>*)<sym> = t345;

    // 0x140fc5cb9: cmp r14, rbx
    *(bytes<0>*)<sym> = t346;

    // 0x140fc5cbc: adc r10d, 0
    *(bytes<0>*)<sym> = t347;

    // 0x140fc5cc3: cmp r14, r11
    *(bytes<0>*)<sym> = t348;

    // 0x140fc5cc6: sbb r10d, r15d
    *(bytes<0>*)<sym> = t349;

    // 0x140fc5cc9: add r10d, 0x772c692b
    *(bytes<0>*)<sym> = t350;

    // 0x140fc5dce: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = 0xb7;
    *(uint8_t*)0x7fff001fee46 = 0x93;
    *(uint8_t*)0x7fff001fee45 = 0xea;
    *(uint8_t*)0x7fff001fee44 = 0x6e;
    *(uint8_t*)0x7fff001fee43 = 0xc0;
    *(uint8_t*)0x7fff001fee42 = 0x67;
    *(uint8_t*)0x7fff001fee41 = 0xe7;
    *(uint64_t*)0x7fff001fee40 = v6346;

    // 0x140fc5dd1: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0xff;
    *(uint8_t*)0x7fff001fee4e = 0xff;
    *(uint8_t*)0x7fff001fee4d = 0xff;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0xff;
    *(uint8_t*)0x7fff001fee4a = 0xff;
    *(uint8_t*)0x7fff001fee49 = 0xff;
    *(uint64_t*)0x7fff001fee48 = v6152;

    // 0x140fc5dd5: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
    *(uint64_t*)0x7fff001fee70 = v6301;

    // 0x140fc5de3: movzx edi, dil
    *(bytes<0>*)<sym> = t358;
    *(bytes<0>*)<sym> = t359;

    // 0x140fc5e00: mov qword ptr [r14 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t360;
    *(uint8_t*)0x7fff001feece = t361;
    *(uint8_t*)0x7fff001feecd = t362;
    *(uint8_t*)0x7fff001feecc = t363;
    *(uint8_t*)0x7fff001feecb = t364;
    *(uint8_t*)0x7fff001feeca = t365;
    *(uint8_t*)0x7fff001feec9 = t366;
    *(uint64_t*)0x7fff001feec8 = v6418;

    // 0x140fc5e2d: mov qword ptr [r14 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t367;
    *(uint8_t*)0x7fff001feeee = t368;
    *(uint8_t*)0x7fff001feeed = t369;
    *(uint8_t*)0x7fff001feeec = t370;
    *(uint8_t*)0x7fff001feeeb = t371;
    *(uint8_t*)0x7fff001feeea = t372;
    *(uint8_t*)0x7fff001feee9 = t373;
    *(uint64_t*)0x7fff001feee8 = v6460;

    // 0x140fc5e61: or qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4101;

    // 0x140fc5e7c: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6557;

    // 0x140fc5e9b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x96;
    *(uint8_t*)0x7fff001fedde = 0x38;
    *(uint8_t*)0x7fff001feddd = 0xe2;
    *(uint8_t*)0x7fff001feddc = 0xe0;
    *(uint8_t*)0x7fff001feddb = 0x4c;
    *(uint8_t*)0x7fff001fedda = 0xb0;
    *(uint8_t*)0x7fff001fedd9 = 0x67;
    *(uint64_t*)0x7fff001fedd8 = v6589;

    // 0x140fc5eb7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6628;

    // 0x140fc5ef8: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6687;

    // 0x140fc5eff: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6702;

    // 0x140fc5f85: mov qword ptr [rsi + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6858;

    // 0x140fc5fca: mov qword ptr [rsi + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t374;
    *(uint8_t*)0x7fff001fef66 = t375;
    *(uint8_t*)0x7fff001fef65 = t376;
    *(uint8_t*)0x7fff001fef64 = t377;
    *(uint8_t*)0x7fff001fef63 = t378;
    *(uint8_t*)0x7fff001fef62 = t379;
    *(uint8_t*)0x7fff001fef61 = t380;
    *(uint64_t*)0x7fff001fef60 = v6920;

    // 0x140fc601a: mov qword ptr [rsi + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7031;

    // 0x140fc6033: mov qword ptr [rsi + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = 0xc3;
    *(uint8_t*)0x7fff001fefde = 0xe3;
    *(uint8_t*)0x7fff001fefdd = 0xc7;
    *(uint8_t*)0x7fff001fefdc = 0x80;
    *(uint8_t*)0x7fff001fefdb = 0x9e;
    *(uint8_t*)0x7fff001fefda = 0x64;
    *(uint8_t*)0x7fff001fefd9 = 0xb;
    *(uint64_t*)0x7fff001fefd8 = v7062;

    // 0x140fc606e: mov qword ptr [r12 + 0x1a0], r10
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x29;
    *(uint64_t*)0x7fff001fefe0 = v7117;

    // 0x14044b63e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x14044b643;

    // 0x14044b64b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x14044b64f;

    // 0x17a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
