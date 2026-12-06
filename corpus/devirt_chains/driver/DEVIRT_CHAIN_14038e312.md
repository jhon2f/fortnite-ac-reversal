# Devirtualized pseudocode — chain driver_14038e312

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038e312` |
| seed | `0x59624c1fc1f3c511` |
| insns_emulated | `726` |
| expected_insns | `657` |
| halt_reason | `cpu_fault=3 (disasm='vmread qword ptr [rdx], rcx' va=0x14025bff6)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14025bff6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 653 |
| raw mem_writes | 837 |
| stmts after lifting | 1490 |
| constant-only writes before fold | 867 |
| constant-only writes after fold  | 867 |
| byte-stores coalesced | 79 |
| stmts killed by DCE | 384 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7fff001fefe0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x14025bff6
```

## CSE common sub-expressions

```
    t1 = (v3026 - v2922)
    t2 = (v3083 - v2807)
    t3 = (v3188 + v3035)
    t4 = (v3596 ^ v3594)
    t5 = (v3598 * v3594)
    t6 = (v3609 >> 0x3c)
    t7 = (v3618 >> 0x20)
    t8 = (v3620 >> (zext<64>(extract<7:0>(v3611)) & 0x3f))
    t9 = (v3636 ^ v3634)
   t10 = (v3638 * v3634)
   t11 = (v3649 >> 0x3c)
   t12 = (v3658 >> 0x20)
   t13 = (v3660 >> (zext<64>(extract<7:0>(v3651)) & 0x3f))
   t14 = (v3627 ^ v3605)
   t15 = (v3674 * v3594)
   t16 = (v3667 ^ v3645)
   t17 = (v3685 * v3634)
   t18 = (v3681 ^ v3692)
   t19 = (v3703 + v3696)
   t20 = (v3715 ^ v3713)
   t21 = (v3717 * v3713)
   t22 = (v3728 >> 0x3c)
   t23 = (v3737 >> 0x20)
   t24 = (v3739 >> (zext<64>(extract<7:0>(v3730)) & 0x3f))
   t25 = (v3746 ^ v3724)
   t26 = (v3753 * v3713)
   t27 = (v3760 ^ v3692)
   t28 = (v3771 ^ v3764)
   t29 = (v3782 ^ v3780)
   t30 = (v3784 * v3780)
   t31 = (v3795 >> 0x3c)
   t32 = (v3804 >> 0x20)
   t33 = (v3806 >> (zext<64>(extract<7:0>(v3797)) & 0x3f))
   t34 = (v3813 ^ v3791)
   t35 = (v3820 * v3780)
   t36 = (v3827 ^ v3692)
   t37 = (v3838 ^ v3831)
   t38 = (v3840 | v3773)
   t39 = concat(0x0, ((v3859 == 1) ? 0x1 : 0x0))
   t40 = (v3474 ^ v3863)
   t41 = (v3865 * v3863)
   t42 = (v3876 >> 0x3c)
   t43 = (v3885 >> 0x20)
   t44 = (v3887 >> (zext<64>(extract<7:0>(v3878)) & 0x3f))
   t45 = (v3894 ^ v3872)
   t46 = (v3901 * v3863)
   t47 = (v3908 ^ v3692)
   t48 = concat(0x0, ((v3934 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3938)
   t50 = (v3939 * v3705)
   t51 = (v3952 * v3461)
   t52 = (v3965 ^ v3963)
   t53 = (v3969 * v3963)
   t54 = (v3980 >> 0x3c)
   t55 = (v3989 >> 0x20)
   t56 = (v3991 >> (zext<64>(extract<7:0>(v3982)) & 0x3f))
   t57 = (v3998 ^ v3976)
   t58 = (v4012 ^ v4014)
   t59 = (v4016 * v4014)
   t60 = (v4027 >> 0x3c)
   t61 = (v4036 >> 0x20)
   t62 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t63 = (v4005 * v3963)
   t64 = (v4045 ^ v4023)
   t65 = (v4056 * v4014)
   t66 = (v4063 ^ v4052)
   t67 = (v4074 ^ v4078)
   t68 = (v4080 * v4078)
   t69 = (v4091 >> 0x3c)
   t70 = (v4100 >> 0x20)
   t71 = (v4102 >> (zext<64>(extract<7:0>(v4093)) & 0x3f))
   t72 = (v4116 ^ v4067)
   t73 = (v4109 ^ v4087)
   t74 = (v4125 * v4078)
   t75 = (v4132 ^ v4052)
   t76 = (v4143 ^ v4136)
   t77 = (v4174 - v3946)
   t78 = (v4145 | v4118)
   t79 = concat(extract<63:8>(v4136), ((v4193 == 1) ? 0x1 : 0x0))
   t80 = (v4197 ^ v4210)
   t81 = (v4212 * v4210)
   t82 = (v4223 >> 0x3c)
   t83 = (v4232 >> 0x20)
   t84 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
   t85 = (v4241 ^ v4219)
   t86 = (v4248 * v4210)
   t87 = concat(0x0, (0x1 & ((v4193 == 1) ? 0x1 : 0x0)))
   t88 = (v4255 ^ v4052)
   t89 = concat(0x0, ((v4288 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4295)
   t91 = (v4298 ^ v4300)
   t92 = (v4302 * v4300)
   t93 = (v4313 >> 0x3c)
   t94 = (v4322 >> 0x20)
   t95 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t96 = zext<?>(v4338)
   t97 = (v4331 ^ v4309)
   t98 = (v4357 * v4300)
   t99 = (v4364 ^ v4052)
  t100 = (v4184 + v3946)
  t101 = (v4394 - v4386)
  t102 = (v4404 + v4396)
  t103 = (v4406 * v4339)
  t104 = (v4418 - v4386)
  t105 = (v4420 - v4414)
  t106 = (v4487 - v4386)
  t107 = (v4522 - v4414)
  t108 = (v4530 - v4518)
  t109 = (v4546 + v4538)
  t110 = (v4167 | v4339)
  t111 = (v4884 * v4886)
  t112 = (v4900 * v4888)
  t113 = (v4906 - v4886)
  t114 = (v4990 - v4386)
  t115 = (v4997 - v4414)
  t116 = (v5005 - v4518)
  t117 = (v5013 - v4765)
  t118 = (v5029 + v5021)
  t119 = (v4386 + v3448)
  t120 = (v5039 + v4414)
  t121 = (v5047 + v4518)
  t122 = (v5055 + v4765)
  t123 = (v5083 * v4888)
  t124 = (v5085 + v3461)
  t125 = (v4902 - v5099)
  t126 = (v4924 - v5099)
  t127 = (v5089 + v5099)
  t128 = (v5111 - v5129)
  t129 = (v5119 + v5129)
  t130 = (v5161 - v5163)
  t131 = (v5177 | v5184)
  t132 = (v5193 * v5165)
  t133 = (v5200 + v5163)
  t134 = zext<?>(v5212)
  t135 = (v5217 ^ v5215)
  t136 = (v5219 * v5215)
  t137 = (v5230 >> 0x3c)
  t138 = (v5239 >> 0x20)
  t139 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
  t140 = (v5248 ^ v5226)
  t141 = (v5264 ^ v5262)
  t142 = (v5266 * v5262)
  t143 = (v5277 >> 0x3c)
  t144 = (v5286 >> 0x20)
  t145 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
  t146 = (v5255 * v5215)
  t147 = (v5295 ^ v5273)
  t148 = (v5306 * v5262)
  t149 = (v5313 ^ v5302)
  t150 = (v5326 ^ v5324)
  t151 = (v5328 * v5324)
  t152 = (v5339 >> 0x3c)
  t153 = (v5348 >> 0x20)
  t154 = (v5350 >> (zext<64>(extract<7:0>(v5341)) & 0x3f))
  t155 = (v5364 ^ v5317)
  t156 = (v5357 ^ v5335)
  t157 = (v5373 * v5324)
  t158 = (v5380 ^ v5302)
  t159 = (v5391 ^ v5384)
  t160 = (v5393 | v5366)
  t161 = (v5213 ^ v5407)
  t162 = (v5409 * v5407)
  t163 = (v5420 >> 0x3c)
  t164 = (v5429 >> 0x20)
  t165 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
  t166 = (v5438 ^ v5416)
  t167 = (v5445 * v5407)
  t168 = (v5452 ^ v5302)
  t169 = (v5463 ^ v5456)
  t170 = (v5465 | v5400)
  t171 = (0x1dfa4 + (v5492 + v5075))
  t172 = concat(0x0, ((v5484 == 0) ? 0x1 : 0x0))
  t173 = (v5556 * v5184)
  t174 = -(v5564)
  t175 = (v5582 + v5564)
  t176 = -(v5586)
  t177 = (v5617 + v5601)
  t178 = (v5737 + v4368)
  t179 = (v5739 * v4339)
  t180 = (v5763 + v5747)
  t181 = (v5790 * v5184)
  t182 = (v5798 * v5184)
  t183 = (v5492 + v5806)
  t184 = (v5806 - v5818)
  t185 = (v5832 + v5830)
  t186 = (v5792 + v5751)
  t187 = (v5846 + v5818)
  t188 = (v5854 + v5842)
  t189 = (v5862 + v5494)
  t190 = (v5878 + v5870)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2050)
  t199 = extract<55:48>(v2050)
  t200 = extract<47:40>(v2050)
  t201 = extract<39:32>(v2050)
  t202 = extract<31:24>(v2050)
  t203 = extract<23:16>(v2050)
  t204 = extract<15:8>(v2050)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2058)
  t213 = extract<55:48>(v2058)
  t214 = extract<47:40>(v2058)
  t215 = extract<39:32>(v2058)
  t216 = extract<31:24>(v2058)
  t217 = extract<23:16>(v2058)
  t218 = extract<15:8>(v2058)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2051)
  t227 = extract<55:48>(v2051)
  t228 = extract<47:40>(v2051)
  t229 = extract<39:32>(v2051)
  t230 = extract<31:24>(v2051)
  t231 = extract<23:16>(v2051)
  t232 = extract<15:8>(v2051)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v2403)
  t255 = extract<55:48>(v2403)
  t256 = extract<47:40>(v2403)
  t257 = extract<39:32>(v2403)
  t258 = extract<31:24>(v2403)
  t259 = extract<23:16>(v2403)
  t260 = extract<15:8>(v2403)
  t261 = extract<63:56>(v2059)
  t262 = extract<55:48>(v2059)
  t263 = extract<47:40>(v2059)
  t264 = extract<39:32>(v2059)
  t265 = extract<31:24>(v2059)
  t266 = extract<23:16>(v2059)
  t267 = extract<15:8>(v2059)
  t268 = extract<63:56>(v2049)
  t269 = extract<55:48>(v2049)
  t270 = extract<47:40>(v2049)
  t271 = extract<39:32>(v2049)
  t272 = extract<31:24>(v2049)
  t273 = extract<23:16>(v2049)
  t274 = extract<15:8>(v2049)
  t275 = extract<63:56>(v2807)
  t276 = extract<55:48>(v2807)
  t277 = extract<47:40>(v2807)
  t278 = extract<39:32>(v2807)
  t279 = extract<31:24>(v2807)
  t280 = extract<23:16>(v2807)
  t281 = extract<15:8>(v2807)
  t282 = extract<63:56>(v3461)
  t283 = extract<55:48>(v3461)
  t284 = extract<47:40>(v3461)
  t285 = extract<39:32>(v3461)
  t286 = extract<31:24>(v3461)
  t287 = extract<23:16>(v3461)
  t288 = extract<15:8>(v3461)
  t289 = (v3912 - v3919)
  t290 = (extract<31:0>(v3936) & extract<31:0>(v3861))
  t291 = extract<63:56>(v4076)
  t292 = extract<55:48>(v4076)
  t293 = extract<47:40>(v4076)
  t294 = extract<39:32>(v4076)
  t295 = extract<31:24>(v4076)
  t296 = extract<23:16>(v4076)
  t297 = extract<15:8>(v4076)
  t298 = (v4266 - v4273)
  t299 = (0x1 & ((v4193 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v4294)
  t301 = (extract<31:0>(v4292) & v4295)
  t302 = extract<63:56>(v4339)
  t303 = extract<55:48>(v4339)
  t304 = extract<47:40>(v4339)
  t305 = extract<39:32>(v4339)
  t306 = extract<31:24>(v4338)
  t307 = extract<23:16>(v4338)
  t308 = extract<15:8>(v4338)
  t309 = extract<63:56>(v4368)
  t310 = extract<55:48>(v4368)
  t311 = extract<47:40>(v4368)
  t312 = extract<39:32>(v4368)
  t313 = extract<31:24>(v4368)
  t314 = extract<23:16>(v4368)
  t315 = extract<15:8>(v4368)
  t316 = extract<63:56>(v4866)
  t317 = extract<55:48>(v4866)
  t318 = extract<47:40>(v4866)
  t319 = extract<39:32>(v4866)
  t320 = extract<31:24>(v4866)
  t321 = extract<23:16>(v4866)
  t322 = extract<15:8>(v4866)
  t323 = extract<31:0>(v4076)
  t324 = extract<63:56>(v5494)
  t325 = extract<55:48>(v5494)
  t326 = extract<47:40>(v5494)
  t327 = extract<39:32>(v5494)
  t328 = extract<31:24>(v5494)
  t329 = extract<23:16>(v5494)
  t330 = extract<15:8>(v5494)
  t331 = extract<63:56>(v5153)
  t332 = extract<55:48>(v5153)
  t333 = extract<47:40>(v5153)
  t334 = extract<39:32>(v5153)
  t335 = extract<31:24>(v5153)
  t336 = extract<23:16>(v5153)
  t337 = extract<15:8>(v5153)
  t338 = extract<63:56>(v5204)
  t339 = extract<55:48>(v5204)
  t340 = extract<47:40>(v5204)
  t341 = extract<39:32>(v5204)
  t342 = extract<31:24>(v5204)
  t343 = extract<23:16>(v5204)
  t344 = extract<15:8>(v5204)
  t345 = extract<63:56>(v5621)
  t346 = extract<55:48>(v5621)
  t347 = extract<47:40>(v5621)
  t348 = extract<39:32>(v5621)
  t349 = extract<31:24>(v5621)
  t350 = extract<23:16>(v5621)
  t351 = extract<15:8>(v5621)
  t352 = extract<63:56>(v5771)
  t353 = extract<55:48>(v5771)
  t354 = extract<47:40>(v5771)
  t355 = extract<39:32>(v5771)
  t356 = extract<31:24>(v5771)
  t357 = extract<23:16>(v5771)
  t358 = extract<15:8>(v5771)
  t359 = extract<63:56>(v5956)
  t360 = extract<55:48>(v5956)
  t361 = extract<47:40>(v5956)
  t362 = extract<39:32>(v5956)
  t363 = extract<31:24>(v5956)
  t364 = extract<23:16>(v5956)
  t365 = extract<15:8>(v5956)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142752a14: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415a618b: mov rbp, rsp
    rbp = v2783;

    // 0x1415a6195: mov rdi, r12
    rdi = v2673;

    // 0x1415a6198: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1415a61a0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1415a61af: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1415a61d8: mov r8, rax
    r8 = v2843;

    // 0x1415a61db: mov rsi, rax
    rsi = v2843;

    // 0x1415a61de: xor r8, rdx
    r8 = v2845;

    // 0x1415a61e5: mov rcx, r8
    rcx = v2858;

    // 0x1415a61ec: mov rax, r8
    rax = v2858;

    // 0x1415a6200: mov r10, rsi
    r10 = v2849;

    // 0x1415a6203: mov r15, rsi
    r15 = v2849;

    // 0x1415a6206: xor r10, r9
    r10 = v2887;

    // 0x1415a620d: mov rcx, r10
    rcx = v2900;

    // 0x1415a6214: mov r14, r10
    r14 = v2900;

    // 0x1415a6236: mov r13, r14
    r13 = v2949;

    // 0x1415a6254: mov rdx, r15
    rdx = v2891;

    // 0x1415a6257: xor rdx, r8
    rdx = v2971;

    // 0x1415a625e: mov rcx, rdx
    rcx = v2993;

    // 0x1415a6265: mov r10, rdx
    r10 = v2993;

    // 0x1415a6270: mov rax, rbx
    rax = v2807;

    // 0x1415a6276: sub rax, rsi
    rax = t1;

    // 0x1415a629b: mov r8, rdx
    r8 = v3050;

    // 0x1415a629e: sub r8, rbx
    r8 = t2;

    // 0x1415a62a3: or rcx, r9
    rcx = v2964;

    // 0x1415a62b3: mov r10, r15
    r10 = v2891;

    // 0x1415a62b6: xor r10, r9
    r10 = v3109;

    // 0x1415a62bd: mov rcx, r10
    rcx = v3120;

    // 0x1415a62c4: mov r14, r10
    r14 = v3120;

    // 0x1415a62ef: imul r8, rcx
    r8 = v3085;

    // 0x1415a62f3: mov r15, rcx
    r15 = v3181;

    // 0x1415a62fa: add r8, rax
    r8 = t3;

    // 0x1415a62fd: imul r8, r12
    r8 = v3205;

    // 0x1415a6330: mov r9, qword ptr [rdi + 0xa8]
    r9 = v2315;

    // 0x1415a6337: mov rbx, r9
    rbx = v3257;

    // 0x1415a634d: mov rbx, r9
    rbx = v3257;

    // 0x1415a6370: imul r10, rax
    r10 = v3279;

    // 0x1415a637a: imul rbx, r15
    rbx = v3316;

    // 0x1415a639b: mov r13, r11
    r13 = v2822;

    // 0x1415a639e: mov r11, qword ptr [rdi + 0xc0]
    r11 = v2390;

    // 0x1415a63c9: imul r15, r12
    r15 = v3407;

    // 0x1415a63d4: mov rdx, qword ptr [rdi]
    rdx = v2710;

    // 0x1415a63db: mov r15, qword ptr [rdi + 8]
    r15 = v2048;

    // 0x1415a63e3: mov rdx, qword ptr [rdi + 0x158]
    rdx = v2059;

    // 0x1415a63ea: mov r11, qword ptr [rdi + 0x198]
    r11 = v2729;

    // 0x1415a6400: imul rbx, r12
    rbx = v3348;

    // 0x1415a6404: mov rdi, r12
    rdi = v2841;

    // 0x1415a6431: imul r9, rcx
    r9 = v3554;

    // 0x1415a6446: mov r10, rdx
    r10 = v3474;

    // 0x1415a6449: xor r10, r8
    r10 = t4;

    // 0x1415a644c: imul r10, r8
    r10 = t5;

    // 0x1415a6450: mov rcx, r10
    rcx = v3605;

    // 0x1415a6453: shr rcx, 0x3c
    rcx = t6;

    // 0x1415a6457: mov r9, r10
    r9 = v3605;

    // 0x1415a645a: shr r9, 0x20
    r9 = t7;

    // 0x1415a645e: shr r9, cl
    r9 = t8;

    // 0x1415a646b: mov r14, rdx
    r14 = v3474;

    // 0x1415a646e: xor r14, rbx
    r14 = t9;

    // 0x1415a6471: imul r14, rbx
    r14 = t10;

    // 0x1415a6475: mov rcx, r14
    rcx = v3645;

    // 0x1415a6478: shr rcx, 0x3c
    rcx = t11;

    // 0x1415a647c: mov rsi, r14
    rsi = v3645;

    // 0x1415a647f: shr rsi, 0x20
    rsi = t12;

    // 0x1415a6483: shr rsi, cl
    rsi = t13;

    // 0x1415a6486: xor r9, r10
    r9 = t14;

    // 0x1415a6489: imul r9, r8
    r9 = t15;

    // 0x1415a648d: xor rsi, r14
    rsi = t16;

    // 0x1415a6490: imul rsi, rbx
    rsi = t17;

    // 0x1415a6494: xor r9, rsi
    r9 = t18;

    // 0x1415a64a1: add r8, r9
    r8 = t19;

    // 0x1415a64ae: mov r10, rdx
    r10 = v3474;

    // 0x1415a64b1: xor r10, r9
    r10 = t20;

    // 0x1415a64b4: imul r10, r9
    r10 = t21;

    // 0x1415a64b8: mov rcx, r10
    rcx = v3724;

    // 0x1415a64bb: shr rcx, 0x3c
    rcx = t22;

    // 0x1415a64bf: mov rbx, r10
    rbx = v3724;

    // 0x1415a64c2: shr rbx, 0x20
    rbx = t23;

    // 0x1415a64c6: shr rbx, cl
    rbx = t24;

    // 0x1415a64c9: xor rbx, r10
    rbx = t25;

    // 0x1415a64cc: imul rbx, r9
    rbx = t26;

    // 0x1415a64d0: xor rbx, rsi
    rbx = t27;

    // 0x1415a64dd: xor r9, rbx
    r9 = t28;

    // 0x1415a64ea: mov rbx, rdx
    rbx = v3474;

    // 0x1415a64ed: xor rbx, r10
    rbx = t29;

    // 0x1415a64f0: imul rbx, r10
    rbx = t30;

    // 0x1415a64f4: mov rcx, rbx
    rcx = v3791;

    // 0x1415a64f7: shr rcx, 0x3c
    rcx = t31;

    // 0x1415a64fb: mov r14, rbx
    r14 = v3791;

    // 0x1415a64fe: shr r14, 0x20
    r14 = t32;

    // 0x1415a6502: shr r14, cl
    r14 = t33;

    // 0x1415a6505: xor r14, rbx
    r14 = t34;

    // 0x1415a6508: imul r14, r10
    r14 = t35;

    // 0x1415a650c: xor r14, rsi
    r14 = t36;

    // 0x1415a6519: xor rcx, r14
    rcx = t37;

    // 0x1415a651e: or rcx, r9
    rcx = t38;

    // 0x1415a6521: sete bl
    rbx = t39;

    // 0x1415a652e: xor rdx, r9
    rdx = t40;

    // 0x1415a6531: imul rdx, r9
    rdx = t41;

    // 0x1415a6535: mov rcx, rdx
    rcx = v3872;

    // 0x1415a6538: shr rcx, 0x3c
    rcx = t42;

    // 0x1415a653c: mov r10, rdx
    r10 = v3872;

    // 0x1415a653f: shr r10, 0x20
    r10 = t43;

    // 0x1415a6543: shr r10, cl
    r10 = t44;

    // 0x1415a6546: xor r10, rdx
    r10 = t45;

    // 0x1415a6549: imul r10, r9
    r10 = t46;

    // 0x1415a654d: xor r10, rsi
    r10 = t47;

    // 0x1415a655f: sete dl
    rdx = t48;

    // 0x1415a6562: and edx, ebx
    rdx = t49;

    // 0x1415a6564: imul rdx, r8
    rdx = t50;

    // 0x1415a6575: imul rcx, r15
    rcx = t51;

    // 0x1415a6583: mov r9, rcx
    r9 = v3959;

    // 0x1415a6586: mov r11, rcx
    r11 = v3959;

    // 0x1415a6589: xor r9, r8
    r9 = t52;

    // 0x1415a658c: imul r9, r8
    r9 = t53;

    // 0x1415a6590: mov rcx, r9
    rcx = v3976;

    // 0x1415a6593: shr rcx, 0x3c
    rcx = t54;

    // 0x1415a6597: mov rsi, r9
    rsi = v3976;

    // 0x1415a659a: shr rsi, 0x20
    rsi = t55;

    // 0x1415a659e: shr rsi, cl
    rsi = t56;

    // 0x1415a65a1: xor rsi, r9
    rsi = t57;

    // 0x1415a65a4: mov r10, r11
    r10 = v3967;

    // 0x1415a65b1: xor r10, rbx
    r10 = t58;

    // 0x1415a65b4: imul r10, rbx
    r10 = t59;

    // 0x1415a65b8: mov rcx, r10
    rcx = v4023;

    // 0x1415a65bb: shr rcx, 0x3c
    rcx = t60;

    // 0x1415a65bf: mov r9, r10
    r9 = v4023;

    // 0x1415a65c2: shr r9, 0x20
    r9 = t61;

    // 0x1415a65c6: shr r9, cl
    r9 = t62;

    // 0x1415a65c9: imul rsi, r8
    rsi = t63;

    // 0x1415a65cd: xor r9, r10
    r9 = t64;

    // 0x1415a65d0: imul r9, rbx
    r9 = t65;

    // 0x1415a65d4: xor r9, rsi
    r9 = t66;

    // 0x1415a65d7: mov r8, r11
    r8 = v3967;

    // 0x1415a65da: mov r14, r11
    r14 = v3967;

    // 0x1415a65e7: xor r8, r10
    r8 = t67;

    // 0x1415a65ea: imul r8, r10
    r8 = t68;

    // 0x1415a65ee: mov rcx, r8
    rcx = v4087;

    // 0x1415a65f1: shr rcx, 0x3c
    rcx = t69;

    // 0x1415a65f5: mov rbx, r8
    rbx = v4087;

    // 0x1415a65f8: shr rbx, 0x20
    rbx = t70;

    // 0x1415a65fc: shr rbx, cl
    rbx = t71;

    // 0x1415a6609: xor rcx, r9
    rcx = t72;

    // 0x1415a660c: xor rbx, r8
    rbx = t73;

    // 0x1415a660f: imul rbx, r10
    rbx = t74;

    // 0x1415a6613: xor rbx, rsi
    rbx = t75;

    // 0x1415a6620: xor r8, rbx
    r8 = t76;

    // 0x1415a6626: mov r12, r13
    r12 = v3374;

    // 0x1415a663a: sub r15, rdx
    r15 = t77;

    // 0x1415a663d: imul r15, r11
    r15 = v4176;

    // 0x1415a6641: or r8, rcx
    r8 = t78;

    // 0x1415a6644: sete bl
    rbx = t79;

    // 0x1415a6647: mov r8, r14
    r8 = v4076;

    // 0x1415a6658: xor r8, r9
    r8 = t80;

    // 0x1415a665b: imul r8, r9
    r8 = t81;

    // 0x1415a665f: mov rcx, r8
    rcx = v4219;

    // 0x1415a6662: shr rcx, 0x3c
    rcx = t82;

    // 0x1415a6666: mov r10, r8
    r10 = v4219;

    // 0x1415a6669: shr r10, 0x20
    r10 = t83;

    // 0x1415a666d: shr r10, cl
    r10 = t84;

    // 0x1415a6670: xor r10, r8
    r10 = t85;

    // 0x1415a6673: imul r10, r9
    r10 = t86;

    // 0x1415a6677: and al, bl
    rax = t87;

    // 0x1415a6679: xor r10, rsi
    r10 = t88;

    // 0x1415a668c: sete r8b
    r8 = t89;

    // 0x1415a6690: mov r10, r8
    r10 = v4290;

    // 0x1415a6693: movzx eax, al
    rax = t90;

    // 0x1415a6696: mov r8, r14
    r8 = v4076;

    // 0x1415a66a3: xor r8, r9
    r8 = t91;

    // 0x1415a66a6: imul r8, r9
    r8 = t92;

    // 0x1415a66aa: mov rcx, r8
    rcx = v4309;

    // 0x1415a66ad: shr rcx, 0x3c
    rcx = t93;

    // 0x1415a66b1: mov rbx, r8
    rbx = v4309;

    // 0x1415a66b4: shr rbx, 0x20
    rbx = t94;

    // 0x1415a66b8: shr rbx, cl
    rbx = t95;

    // 0x1415a66bb: and r10d, eax
    r10 = t96;

    // 0x1415a66c2: xor rbx, r8
    rbx = t97;

    // 0x1415a66c5: imul rbx, r9
    rbx = t98;

    // 0x1415a66c9: xor rbx, rsi
    rbx = t99;

    // 0x1415a66d0: add r15, rdx
    r15 = t100;

    // 0x1415a66d3: mov rax, rbx
    rax = v4368;

    // 0x1415a66d6: sub rax, r15
    rax = t101;

    // 0x1415a66e3: add r14, rax
    r14 = t102;

    // 0x1415a66e6: imul r14, r10
    r14 = t103;

    // 0x1415a66f4: sub r13, r15
    r13 = t104;

    // 0x1415a66f7: sub r13, r14
    r13 = t105;

    // 0x1415a6704: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2891;

    // 0x1415a6708: xor rsi, rax
    rsi = v4436;

    // 0x1415a670f: mov rcx, rsi
    rcx = v4447;

    // 0x1415a6716: mov rdx, rsi
    rdx = v4447;

    // 0x1415a672e: mov rbx, rdi
    rbx = v3514;

    // 0x1415a673a: imul r13, rax
    r13 = v4428;

    // 0x1415a673e: sub rdx, r15
    rdx = t106;

    // 0x1415a6741: sub rdx, r14
    rdx = t107;

    // 0x1415a6744: sub rdx, r13
    rdx = t108;

    // 0x1415a6751: add r12, rdx
    r12 = t109;

    // 0x1415a675e: mov r8, qword ptr [rbp - 0x50]
    r8 = v3489;

    // 0x1415a6762: mov rdx, r8
    rdx = v4558;

    // 0x1415a6765: xor rdx, rax
    rdx = v4556;

    // 0x1415a676c: mov rcx, rdx
    rcx = v4569;

    // 0x1415a6773: mov r10, rdx
    r10 = v4569;

    // 0x1415a6787: mov rdi, r8
    rdi = v4558;

    // 0x1415a678a: xor rdi, rsi
    rdi = v4598;

    // 0x1415a6791: mov rcx, rdi
    rcx = v4609;

    // 0x1415a6798: mov r9, rdi
    r9 = v4609;

    // 0x1415a67ca: mov rsi, r8
    rsi = v4558;

    // 0x1415a67cd: xor rsi, rdx
    rsi = v4676;

    // 0x1415a67d4: mov rcx, rsi
    rcx = v4687;

    // 0x1415a67db: mov rdi, rsi
    rdi = v4687;

    // 0x1415a67fc: mov rdx, qword ptr [rbp - 8]
    rdx = v3181;

    // 0x1415a6800: mov rdi, rbx
    rdi = v4496;

    // 0x1415a6809: imul r12, rdx
    r12 = v4548;

    // 0x1415a681d: mov rdx, r8
    rdx = v4558;

    // 0x1415a6820: xor rdx, rax
    rdx = v4778;

    // 0x1415a6827: mov rcx, rdx
    rcx = v4789;

    // 0x1415a682e: mov rsi, rdx
    rsi = v4789;

    // 0x1415a685a: or r11, qword ptr [rbp - 0x28]
    r11 = t110;

    // 0x1415a6862: mov r9, r11
    r9 = v4866;

    // 0x1415a6865: mov rax, qword ptr [rbp - 0x20]
    rax = v3461;

    // 0x1415a6869: imul r9, rax
    r9 = t111;

    // 0x1415a6877: mov rdx, r8
    rdx = v4558;

    // 0x1415a6888: imul r8, r9
    r8 = t112;

    // 0x1415a688c: mov rsi, r8
    rsi = v4902;

    // 0x1415a688f: sub rsi, rax
    rsi = t113;

    // 0x1415a6892: add rdi, rsi
    rdi = v4908;

    // 0x1415a6895: add rsi, rdx
    rsi = v4908;

    // 0x1415a68a2: xor rdx, r11
    rdx = v4932;

    // 0x1415a68a9: mov rcx, rdx
    rcx = v4941;

    // 0x1415a68b0: mov rax, rdx
    rax = v4941;

    // 0x1415a68ca: sub rax, r15
    rax = t114;

    // 0x1415a68cd: sub rax, r14
    rax = t115;

    // 0x1415a68d0: sub rax, r13
    rax = t116;

    // 0x1415a68d3: sub rax, r12
    rax = t117;

    // 0x1415a68e0: add rcx, rax
    rcx = t118;

    // 0x1415a68e3: add r15, qword ptr [rbp - 0x30]
    r15 = t119;

    // 0x1415a68e7: add r15, r14
    r15 = t120;

    // 0x1415a68ea: add r15, r13
    r15 = t121;

    // 0x1415a68ed: add r15, r12
    r15 = t122;

    // 0x1415a68f4: add r15, rcx
    r15 = v5063;

    // 0x1415a6901: imul r14, r9
    r14 = t123;

    // 0x1415a6905: add r14, qword ptr [rbp - 0x20]
    r14 = t124;

    // 0x1415a6909: mov r9, qword ptr [rbp - 0x18]
    r9 = v4505;

    // 0x1415a690d: imul rdi, r9
    rdi = v4916;

    // 0x1415a6911: sub r8, rdi
    r8 = t125;

    // 0x1415a6914: sub rsi, rdi
    rsi = t126;

    // 0x1415a6917: add r14, rdi
    r14 = t127;

    // 0x1415a691a: mov rdi, qword ptr [rbp - 8]
    rdi = v4747;

    // 0x1415a691e: imul r8, rdi
    r8 = v5103;

    // 0x1415a6922: sub rsi, r8
    rsi = t128;

    // 0x1415a6925: add r14, r8
    r14 = t129;

    // 0x1415a692c: add r14, rsi
    r14 = v5141;

    // 0x1415a692f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2807;

    // 0x1415a6933: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3476;

    // 0x1415a6937: sub rcx, rdx
    rcx = t130;

    // 0x1415a693a: mov rax, r9
    rax = v5097;

    // 0x1415a693d: mov r13, r9
    r13 = v5097;

    // 0x1415a6943: mov r11, qword ptr [rbp - 0x38]
    r11 = v4866;

    // 0x1415a6947: or rax, r11
    rax = t131;

    // 0x1415a694a: or rax, rbx
    rax = v5186;

    // 0x1415a694d: imul rax, rcx
    rax = t132;

    // 0x1415a6951: add rax, rdx
    rax = t133;

    // 0x1415a6954: mov edx, dword ptr [rbp - 0x40]
    rdx = t134;

    // 0x1415a6961: mov r8, rdx
    r8 = v5213;

    // 0x1415a6964: xor r8, rdi
    r8 = t135;

    // 0x1415a6967: imul r8, rdi
    r8 = t136;

    // 0x1415a696b: mov rcx, r8
    rcx = v5226;

    // 0x1415a696e: shr rcx, 0x3c
    rcx = t137;

    // 0x1415a6972: mov rsi, r8
    rsi = v5226;

    // 0x1415a6975: shr rsi, 0x20
    rsi = t138;

    // 0x1415a6979: shr rsi, cl
    rsi = t139;

    // 0x1415a697c: xor rsi, r8
    rsi = t140;

    // 0x1415a6989: mov r10, rdx
    r10 = v5213;

    // 0x1415a698c: xor r10, r9
    r10 = t141;

    // 0x1415a698f: imul r10, r9
    r10 = t142;

    // 0x1415a6993: mov rcx, r10
    rcx = v5273;

    // 0x1415a6996: shr rcx, 0x3c
    rcx = t143;

    // 0x1415a699a: mov r8, r10
    r8 = v5273;

    // 0x1415a699d: shr r8, 0x20
    r8 = t144;

    // 0x1415a69a1: shr r8, cl
    r8 = t145;

    // 0x1415a69a4: imul rsi, rdi
    rsi = t146;

    // 0x1415a69a8: xor r8, r10
    r8 = t147;

    // 0x1415a69ab: imul r8, r9
    r8 = t148;

    // 0x1415a69af: xor r8, rsi
    r8 = t149;

    // 0x1415a69bc: mov r9, rdx
    r9 = v5213;

    // 0x1415a69bf: xor r9, rdi
    r9 = t150;

    // 0x1415a69c2: imul r9, rdi
    r9 = t151;

    // 0x1415a69c6: mov rcx, r9
    rcx = v5335;

    // 0x1415a69c9: shr rcx, 0x3c
    rcx = t152;

    // 0x1415a69cd: mov r10, r9
    r10 = v5335;

    // 0x1415a69d0: shr r10, 0x20
    r10 = t153;

    // 0x1415a69d4: shr r10, cl
    r10 = t154;

    // 0x1415a69e1: xor rcx, r8
    rcx = t155;

    // 0x1415a69e4: xor r10, r9
    r10 = t156;

    // 0x1415a69e7: imul r10, rdi
    r10 = t157;

    // 0x1415a69eb: xor r10, rsi
    r10 = t158;

    // 0x1415a69f8: xor rdi, r10
    rdi = t159;

    // 0x1415a69fb: or rdi, rcx
    rdi = t160;

    // 0x1415a6a08: xor rdx, r8
    rdx = t161;

    // 0x1415a6a0b: imul rdx, r8
    rdx = t162;

    // 0x1415a6a0f: mov rcx, rdx
    rcx = v5416;

    // 0x1415a6a12: shr rcx, 0x3c
    rcx = t163;

    // 0x1415a6a16: mov r9, rdx
    r9 = v5416;

    // 0x1415a6a19: shr r9, 0x20
    r9 = t164;

    // 0x1415a6a1d: shr r9, cl
    r9 = t165;

    // 0x1415a6a20: xor r9, rdx
    r9 = t166;

    // 0x1415a6a23: imul r9, r8
    r9 = t167;

    // 0x1415a6a27: xor r9, rsi
    r9 = t168;

    // 0x1415a6a34: xor rcx, r9
    rcx = t169;

    // 0x1415a6a3a: or rcx, rdi
    rcx = t170;

    // 0x1415a6a47: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3575;

    // 0x1415a6a59: lea rcx, [rdx + r15 + 0x1dfa4]
    rcx = t171;

    // 0x1415a6a61: mov r12, qword ptr [rbp - 0x48]
    r12 = v2805;

    // 0x1415a6a76: setne r8b
    r8 = t172;

    // 0x1415a6a84: mov r9, qword ptr [rbp - 0x88]
    r9 = v2809;

    // 0x1415a6a95: sub rax, r9
    rax = v5541;

    // 0x1415a6a98: add rax, r8
    rax = v5531;

    // 0x1415a6a9b: imul rax, r11
    rax = t173;

    // 0x1415a6aad: sub rdi, rax
    rdi = t174;

    // 0x1415a6ab0: imul rdi, r13
    rdi = v5574;

    // 0x1415a6ab4: add rdi, rax
    rdi = t175;

    // 0x1415a6ab7: or rbx, qword ptr [rbp - 8]
    rbx = v4747;

    // 0x1415a6abb: add r9, rdi
    r9 = v5586;

    // 0x1415a6abe: neg rdi
    rdi = t176;

    // 0x1415a6ac1: imul rdi, rbx
    rdi = v5609;

    // 0x1415a6ac5: add rdi, r9
    rdi = t177;

    // 0x1415a6ada: sub rax, rsi
    rax = v5640;

    // 0x1415a6add: imul rax, r13
    rax = v5642;

    // 0x1415a6ae1: add rax, rsi
    rax = v5650;

    // 0x1415a6afa: mov r8, qword ptr [rbp - 0x30]
    r8 = v3448;

    // 0x1415a6afe: mov rsi, r8
    rsi = v5682;

    // 0x1415a6b1e: imul rdi, r13
    rdi = v5696;

    // 0x1415a6b37: add rax, qword ptr [rbp - 0x60]
    rax = t178;

    // 0x1415a6b3b: imul rax, qword ptr [rbp - 0x28]
    rax = t179;

    // 0x1415a6b40: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3376;

    // 0x1415a6b54: add rsi, rax
    rsi = t180;

    // 0x1415a6b69: imul rax, r11
    rax = t181;

    // 0x1415a6b7e: imul rsi, r11
    rsi = t182;

    // 0x1415a6b82: add rdx, rsi
    rdx = t183;

    // 0x1415a6b85: imul rdx, r13
    rdx = v5810;

    // 0x1415a6b89: sub rsi, rdx
    rsi = t184;

    // 0x1415a6b8c: mov r8, rsi
    r8 = v5822;

    // 0x1415a6b99: add rsi, r8
    rsi = t185;

    // 0x1415a6b9c: imul rsi, rbx
    rsi = v5834;

    // 0x1415a6ba0: add rax, rdi
    rax = t186;

    // 0x1415a6ba3: add rax, rdx
    rax = t187;

    // 0x1415a6ba6: add rax, rsi
    rax = t188;

    // 0x1415a6ba9: add rax, rcx
    rax = t189;

    // 0x1415a6bb6: add rcx, rax
    rcx = t190;

    // 0x1415a6bc0: pop rbp
    rbp = v2057;

    // 0x140463880: mov rsp, r12
    rsp = v5496;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5153;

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
    rsi = v5204;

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
    rax = v5621;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140195a60: lea rbp, [rsp + 0x30]
    rbp = 0x7fff001feff0;

    // 0x140195a69: lea rdx, [rbp - 0x10]
    rdx = 0x7fff001fefe0;

    // 0x140195a6d: xor ecx, ecx
    rcx = 0x0;

    // 0x140195a6f: call 0x14025bff0
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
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
    *(uint8_t*)0x7fff001fee77 = t198;
    *(uint8_t*)0x7fff001fee76 = t199;
    *(uint8_t*)0x7fff001fee75 = t200;
    *(uint8_t*)0x7fff001fee74 = t201;
    *(uint8_t*)0x7fff001fee73 = t202;
    *(uint8_t*)0x7fff001fee72 = t203;
    *(uint8_t*)0x7fff001fee71 = t204;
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
    *(uint8_t*)0x7fff001fee97 = t205;
    *(uint8_t*)0x7fff001fee96 = t206;
    *(uint8_t*)0x7fff001fee95 = t207;
    *(uint8_t*)0x7fff001fee94 = t208;
    *(uint8_t*)0x7fff001fee93 = t209;
    *(uint8_t*)0x7fff001fee92 = t210;
    *(uint8_t*)0x7fff001fee91 = t211;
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
    *(uint8_t*)0x7fff001feecf = t212;
    *(uint8_t*)0x7fff001feece = t213;
    *(uint8_t*)0x7fff001feecd = t214;
    *(uint8_t*)0x7fff001feecc = t215;
    *(uint8_t*)0x7fff001feecb = t216;
    *(uint8_t*)0x7fff001feeca = t217;
    *(uint8_t*)0x7fff001feec9 = t218;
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
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001fef2f = t226;
    *(uint8_t*)0x7fff001fef2e = t227;
    *(uint8_t*)0x7fff001fef2d = t228;
    *(uint8_t*)0x7fff001fef2c = t229;
    *(uint8_t*)0x7fff001fef2b = t230;
    *(uint8_t*)0x7fff001fef2a = t231;
    *(uint8_t*)0x7fff001fef29 = t232;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t233;
    *(uint8_t*)0x7fff001fef3e = t234;
    *(uint8_t*)0x7fff001fef3d = t235;
    *(uint8_t*)0x7fff001fef3c = t236;
    *(uint8_t*)0x7fff001fef3b = t237;
    *(uint8_t*)0x7fff001fef3a = t238;
    *(uint8_t*)0x7fff001fef39 = t239;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t240;
    *(uint8_t*)0x7fff001fef46 = t241;
    *(uint8_t*)0x7fff001fef45 = t242;
    *(uint8_t*)0x7fff001fef44 = t243;
    *(uint8_t*)0x7fff001fef43 = t244;
    *(uint8_t*)0x7fff001fef42 = t245;
    *(uint8_t*)0x7fff001fef41 = t246;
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
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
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
    *(uint8_t*)0x7fff001fef97 = t254;
    *(uint8_t*)0x7fff001fef96 = t255;
    *(uint8_t*)0x7fff001fef95 = t256;
    *(uint8_t*)0x7fff001fef94 = t257;
    *(uint8_t*)0x7fff001fef93 = t258;
    *(uint8_t*)0x7fff001fef92 = t259;
    *(uint8_t*)0x7fff001fef91 = t260;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t261;
    *(uint8_t*)0x7fff001fef9e = t262;
    *(uint8_t*)0x7fff001fef9d = t263;
    *(uint8_t*)0x7fff001fef9c = t264;
    *(uint8_t*)0x7fff001fef9b = t265;
    *(uint8_t*)0x7fff001fef9a = t266;
    *(uint8_t*)0x7fff001fef99 = t267;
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
    *(uint8_t*)0x7fff001fefb7 = t268;
    *(uint8_t*)0x7fff001fefb6 = t269;
    *(uint8_t*)0x7fff001fefb5 = t270;
    *(uint8_t*)0x7fff001fefb4 = t271;
    *(uint8_t*)0x7fff001fefb3 = t272;
    *(uint8_t*)0x7fff001fefb2 = t273;
    *(uint8_t*)0x7fff001fefb1 = t274;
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

    // 0x14038e329: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142752a25: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142752a33: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142752a48: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1415a618a: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415a61a8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2809;

    // 0x1415a61c4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x14feff9e4902c9b0;

    // 0x1415a6250: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x1415a626c: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t275;
    *(uint8_t*)0x7fff001fedbe = t276;
    *(uint8_t*)0x7fff001fedbd = t277;
    *(uint8_t*)0x7fff001fedbc = t278;
    *(uint8_t*)0x7fff001fedbb = t279;
    *(uint8_t*)0x7fff001fedba = t280;
    *(uint8_t*)0x7fff001fedb9 = t281;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x1415a628a: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x8e;
    *(uint8_t*)0x7fff001fee26 = 0xd5;
    *(uint8_t*)0x7fff001fee25 = 0x33;
    *(uint8_t*)0x7fff001fee24 = 0x2d;
    *(uint8_t*)0x7fff001fee23 = 0x80;
    *(uint8_t*)0x7fff001fee22 = 0xbd;
    *(uint8_t*)0x7fff001fee21 = 0x33;
    *(uint64_t*)0x7fff001fee20 = v2949;

    // 0x1415a62e2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415a62f6: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3181;

    // 0x1415a630b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4b81d7f73a587c43;

    // 0x1415a631d: cmp r11, r9
    *(bytes<0>*)<sym> = 0x4b81d7f73a587c44;

    // 0x1415a63a5: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3376;

    // 0x1415a63d0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1415a63d7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xb6;
    *(uint8_t*)0x7fff001fee06 = 0xd1;
    *(uint8_t*)0x7fff001fee05 = 0x5c;
    *(uint8_t*)0x7fff001fee04 = 0x4e;
    *(uint8_t*)0x7fff001fee03 = 0xea;
    *(uint8_t*)0x7fff001fee02 = 0x40;
    *(uint8_t*)0x7fff001fee01 = 0xdc;
    *(uint64_t*)0x7fff001fee00 = v3448;

    // 0x1415a63df: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t282;
    *(uint8_t*)0x7fff001fee16 = t283;
    *(uint8_t*)0x7fff001fee15 = t284;
    *(uint8_t*)0x7fff001fee14 = t285;
    *(uint8_t*)0x7fff001fee13 = t286;
    *(uint8_t*)0x7fff001fee12 = t287;
    *(uint8_t*)0x7fff001fee11 = t288;
    *(uint64_t*)0x7fff001fee10 = v3461;

    // 0x1415a63f1: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0xaf;
    *(uint8_t*)0x7fff001fedcd = 0x45;
    *(uint8_t*)0x7fff001fedcc = 0xd0;
    *(uint8_t*)0x7fff001fedcb = 0x7;
    *(uint8_t*)0x7fff001fedca = 0x4a;
    *(uint8_t*)0x7fff001fedc9 = 0xea;
    *(uint64_t*)0x7fff001fedc8 = v3476;

    // 0x1415a63f9: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3489;

    // 0x1415a6407: mov qword ptr [rbx + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x19;
    *(uint8_t*)0x7fff001ff009 = 0x5a;
    *(uint64_t*)0x7fff001ff008 = v3429;

    // 0x1415a6438: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x69;
    *(uint8_t*)0x7fff001fedc6 = 0x18;
    *(uint8_t*)0x7fff001fedc5 = 0x8a;
    *(uint8_t*)0x7fff001fedc4 = 0x1a;
    *(uint8_t*)0x7fff001fedc3 = 0x99;
    *(uint8_t*)0x7fff001fedc2 = 0xb;
    *(uint8_t*)0x7fff001fedc1 = 0x49;
    *(uint64_t*)0x7fff001fedc0 = v3575;

    // 0x1415a655c: cmp r10, rcx
    *(bytes<0>*)<sym> = t289;

    // 0x1415a6562: and edx, ebx
    *(bytes<0>*)<sym> = t290;

    // 0x1415a6629: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xfa;
    *(uint8_t*)0x7fff001fedde = 0x8;
    *(uint8_t*)0x7fff001feddd = 0x4;
    *(uint8_t*)0x7fff001feddc = 0x9f;
    *(uint8_t*)0x7fff001feddb = 0x1;
    *(uint8_t*)0x7fff001fedda = 0xb1;
    *(uint8_t*)0x7fff001fedd9 = 0x5d;
    *(uint64_t*)0x7fff001fedd8 = v3374;

    // 0x1415a664a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t291;
    *(uint8_t*)0x7fff001fedf6 = t292;
    *(uint8_t*)0x7fff001fedf5 = t293;
    *(uint8_t*)0x7fff001fedf4 = t294;
    *(uint8_t*)0x7fff001fedf3 = t295;
    *(uint8_t*)0x7fff001fedf2 = t296;
    *(uint8_t*)0x7fff001fedf1 = t297;
    *(uint64_t*)0x7fff001fedf0 = v4076;

    // 0x1415a6689: cmp r10, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x1415a6693: movzx eax, al
    *(bytes<0>*)<sym> = t299;
    *(bytes<0>*)<sym> = t300;

    // 0x1415a66bb: and r10d, eax
    *(bytes<0>*)<sym> = t301;

    // 0x1415a66be: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t302;
    *(uint8_t*)0x7fff001fee0e = t303;
    *(uint8_t*)0x7fff001fee0d = t304;
    *(uint8_t*)0x7fff001fee0c = t305;
    *(uint8_t*)0x7fff001fee0b = t306;
    *(uint8_t*)0x7fff001fee0a = t307;
    *(uint8_t*)0x7fff001fee09 = t308;
    *(uint64_t*)0x7fff001fee08 = v4339;

    // 0x1415a66cc: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t309;
    *(uint8_t*)0x7fff001fedd6 = t310;
    *(uint8_t*)0x7fff001fedd5 = t311;
    *(uint8_t*)0x7fff001fedd4 = t312;
    *(uint8_t*)0x7fff001fedd3 = t313;
    *(uint8_t*)0x7fff001fedd2 = t314;
    *(uint8_t*)0x7fff001fedd1 = t315;
    *(uint64_t*)0x7fff001fedd0 = v4368;

    // 0x1415a6736: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4505;

    // 0x1415a6805: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4747;

    // 0x1415a6854: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1bdc948e068fc39f;

    // 0x1415a685e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t316;
    *(uint8_t*)0x7fff001fedfe = t317;
    *(uint8_t*)0x7fff001fedfd = t318;
    *(uint8_t*)0x7fff001fedfc = t319;
    *(uint8_t*)0x7fff001fedfb = t320;
    *(uint8_t*)0x7fff001fedfa = t321;
    *(uint8_t*)0x7fff001fedf9 = t322;
    *(uint64_t*)0x7fff001fedf8 = v4866;

    // 0x1415a6954: mov edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t323;

    // 0x1415a6a65: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t324;
    *(uint8_t*)0x7fff001fee46 = t325;
    *(uint8_t*)0x7fff001fee45 = t326;
    *(uint8_t*)0x7fff001fee44 = t327;
    *(uint8_t*)0x7fff001fee43 = t328;
    *(uint8_t*)0x7fff001fee42 = t329;
    *(uint8_t*)0x7fff001fee41 = t330;
    *(uint64_t*)0x7fff001fee40 = v5494;

    // 0x1415a6a69: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t331;
    *(uint8_t*)0x7fff001fee4e = t332;
    *(uint8_t*)0x7fff001fee4d = t333;
    *(uint8_t*)0x7fff001fee4c = t334;
    *(uint8_t*)0x7fff001fee4b = t335;
    *(uint8_t*)0x7fff001fee4a = t336;
    *(uint8_t*)0x7fff001fee49 = t337;
    *(uint64_t*)0x7fff001fee48 = v5153;

    // 0x1415a6a6e: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t338;
    *(uint8_t*)0x7fff001feece = t339;
    *(uint8_t*)0x7fff001feecd = t340;
    *(uint8_t*)0x7fff001feecc = t341;
    *(uint8_t*)0x7fff001feecb = t342;
    *(uint8_t*)0x7fff001feeca = t343;
    *(uint8_t*)0x7fff001feec9 = t344;
    *(uint64_t*)0x7fff001feec8 = v5204;

    // 0x1415a6ac8: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t345;
    *(uint8_t*)0x7fff001fef36 = t346;
    *(uint8_t*)0x7fff001fef35 = t347;
    *(uint8_t*)0x7fff001fef34 = t348;
    *(uint8_t*)0x7fff001fef33 = t349;
    *(uint8_t*)0x7fff001fef32 = t350;
    *(uint8_t*)0x7fff001fef31 = t351;
    *(uint64_t*)0x7fff001fef30 = v5621;

    // 0x1415a6ae4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfd;
    *(uint8_t*)0x7fff001fefde = 0x60;
    *(uint8_t*)0x7fff001fefdd = 0x33;
    *(uint8_t*)0x7fff001fefdc = 0xf4;
    *(uint8_t*)0x7fff001fefdb = 0xde;
    *(uint8_t*)0x7fff001fefda = 0x51;
    *(uint8_t*)0x7fff001fefd9 = 0xcc;
    *(uint64_t*)0x7fff001fefd8 = v5654;

    // 0x1415a6b25: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xbf;
    *(uint8_t*)0x7fff001fefe6 = 0x96;
    *(uint8_t*)0x7fff001fefe5 = 0x2d;
    *(uint8_t*)0x7fff001fefe4 = 0x32;
    *(uint8_t*)0x7fff001fefe3 = 0xf6;
    *(uint8_t*)0x7fff001fefe2 = 0x9b;
    *(uint8_t*)0x7fff001fefe1 = 0xb2;
    *(uint64_t*)0x7fff001fefe0 = v5718;

    // 0x1415a6b57: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t352;
    *(uint8_t*)0x7fff001fefee = t353;
    *(uint8_t*)0x7fff001fefed = t354;
    *(uint8_t*)0x7fff001fefec = t355;
    *(uint8_t*)0x7fff001fefeb = t356;
    *(uint8_t*)0x7fff001fefea = t357;
    *(uint8_t*)0x7fff001fefe9 = t358;
    *(uint64_t*)0x7fff001fefe8 = v5771;

    // 0x140463883: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x140463888;

    // 0x140463890: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x140463894;

    // 0x140195a5b: push rbp
    *(uint8_t*)0x7fff001feff7 = t359;
    *(uint8_t*)0x7fff001feff6 = t360;
    *(uint8_t*)0x7fff001feff5 = t361;
    *(uint8_t*)0x7fff001feff4 = t362;
    *(uint8_t*)0x7fff001feff3 = t363;
    *(uint8_t*)0x7fff001feff2 = t364;
    *(uint8_t*)0x7fff001feff1 = t365;
    *(uint64_t*)0x7fff001feff0 = v5956;

    // 0x140195a65: mov byte ptr [rbp - 1], 0
    *(uint8_t*)0x7fff001fefef = 0x0;

    // 0x140195a6f: call 0x14025bff0
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x19;
    *(uint8_t*)0x7fff001fefb9 = 0x5a;
    *(uint64_t*)0x7fff001fefb8 = 0x140195a74;
```
