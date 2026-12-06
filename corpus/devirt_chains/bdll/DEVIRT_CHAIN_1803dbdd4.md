# Devirtualized pseudocode — chain bdll_1803dbdd4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dbdd4` |
| seed | `0x172c336f0060f59e` |
| insns_emulated | `3184` |
| expected_insns | `484` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe509c0d618e5e362` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 517 |
| raw mem_writes | 6082 |
| stmts after lifting | 1495 |
| constant-only writes before fold | 803 |
| constant-only writes after fold  | 803 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 342 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x6e9b2f1cb4753f08
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xe509c0d618e5e364
```

## CSE common sub-expressions

```
    t1 = (v2807 ^ v2805)
    t2 = (v2811 * v2805)
    t3 = (v2822 >> 0x3c)
    t4 = (v2831 >> 0x20)
    t5 = (v2833 >> (zext<64>(extract<7:0>(v2824)) & 0x3f))
    t6 = (v2840 ^ v2818)
    t7 = (v2847 * v2805)
    t8 = (v2860 ^ v2858)
    t9 = (v2864 * v2858)
   t10 = (v2875 >> 0x3c)
   t11 = (v2884 >> 0x20)
   t12 = (v2886 >> (zext<64>(extract<7:0>(v2877)) & 0x3f))
   t13 = (v2893 ^ v2871)
   t14 = (v2900 * v2858)
   t15 = (v2907 ^ v2854)
   t16 = (v2935 ^ v2933)
   t17 = (v2939 * v2933)
   t18 = (v2950 >> 0x3c)
   t19 = (v2959 >> 0x20)
   t20 = (v2961 >> (zext<64>(extract<7:0>(v2952)) & 0x3f))
   t21 = (v2931 + v2918)
   t22 = (v2968 ^ v2946)
   t23 = (v2983 * v2933)
   t24 = (v2990 ^ v2854)
   t25 = (v3001 ^ v2994)
   t26 = concat(0x0, ((v3015 == 0) ? 0x1 : 0x0))
   t27 = (v3032 ^ v3030)
   t28 = (v3047 * v3030)
   t29 = (v3058 >> 0x3c)
   t30 = (v3067 >> 0x20)
   t31 = (v3069 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
   t32 = (v3076 ^ v3054)
   t33 = (v3085 * v3030)
   t34 = (v3092 ^ v2854)
   t35 = (v3103 ^ v3096)
   t36 = concat(0x0, ((v3117 == 0) ? 0x1 : 0x0))
   t37 = (v3112 | v3010)
   t38 = concat(0x0, ((v3144 == 1) ? 0x1 : 0x0))
   t39 = (v3150 ^ v3148)
   t40 = (v3152 * v3148)
   t41 = (v3163 >> 0x3c)
   t42 = (v3172 >> 0x20)
   t43 = (v3174 >> (zext<64>(extract<7:0>(v3165)) & 0x3f))
   t44 = (v3181 ^ v3159)
   t45 = (v3190 * v3148)
   t46 = (v3197 ^ v2854)
   t47 = concat(0x0, ((v3223 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v3223 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3242)
   t50 = (v2975 * v3243)
   t51 = (v3547 - v3261)
   t52 = concat(extract<63:8>(v2247), 0x0)
   t53 = (v3745 - v3752)
   t54 = (v3768 + v3760)
   t55 = (v3803 - v3752)
   t56 = (v3825 ^ v3823)
   t57 = (v3827 * v3823)
   t58 = (v3838 >> 0x3c)
   t59 = (v3847 >> 0x20)
   t60 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t61 = (v3865 ^ v3863)
   t62 = (v3867 * v3863)
   t63 = (v3878 >> 0x3c)
   t64 = (v3887 >> 0x20)
   t65 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t66 = (v3856 ^ v3834)
   t67 = (v3903 * v3823)
   t68 = (v3896 ^ v3874)
   t69 = (v3914 * v3863)
   t70 = (v3921 ^ v3910)
   t71 = (v3932 ^ v3925)
   t72 = (v3943 ^ v3941)
   t73 = (v3945 * v3941)
   t74 = (v3956 >> 0x3c)
   t75 = (v3965 >> 0x20)
   t76 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t77 = (v3974 ^ v3952)
   t78 = (v3981 * v3941)
   t79 = (v3988 ^ v3910)
   t80 = (v3999 ^ v3992)
   t81 = (v4001 | v3934)
   t82 = concat(extract<63:8>(v3952), ((v4026 == 1) ? 0x1 : 0x0))
   t83 = (v4032 ^ v4030)
   t84 = (v4034 * v4030)
   t85 = (v4045 >> 0x3c)
   t86 = (v4054 >> 0x20)
   t87 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t88 = (v4063 ^ v4041)
   t89 = (v4070 * v4030)
   t90 = (v4077 ^ v3910)
   t91 = concat(0x0, ((v4103 == 1) ? 0x1 : 0x0))
   t92 = (v4120 ^ v4118)
   t93 = (v4122 * v4118)
   t94 = (v4133 >> 0x3c)
   t95 = (v4142 >> 0x20)
   t96 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t97 = (v4151 ^ v4129)
   t98 = (v4158 * v4118)
   t99 = (v4165 ^ v3910)
  t100 = (v4176 - v3752)
  t101 = (v4202 + v4194)
  t102 = (v3752 + v4212)
  t103 = (v4249 + v4241)
  t104 = (v4317 ^ v4336)
  t105 = (v4345 * v3243)
  t106 = (v4351 * v4347)
  t107 = (v4357 * v4347)
  t108 = (v4363 - v4338)
  t109 = (v4359 + v4365)
  t110 = (v4353 + v4338)
  t111 = (v4441 - v4443)
  t112 = (v4474 - v4476)
  t113 = concat(extract<63:8>(v4433), 0x1)
  t114 = (v4590 + v4476)
  t115 = (v4613 | v3119)
  t116 = (v4622 | v4615)
  t117 = (v4647 * v4640)
  t118 = (v4655 + v4649)
  t119 = (v4657 * v2398)
  t120 = (v4680 * v4653)
  t121 = (v4686 + v4682)
  t122 = (v4688 * v2247)
  t123 = (v4336 - v4338)
  t124 = (v4711 * v4721)
  t125 = (v4728 + v4338)
  t126 = (v4761 * v4721)
  t127 = (v4769 + v4317)
  t128 = (v4801 + v4803)
  t129 = (v4794 - v4805)
  t130 = (v4823 + v4813)
  t131 = (v4833 + v4821)
  t132 = (v4866 + v4169)
  t133 = (v4919 * v4719)
  t134 = (v4934 * v4719)
  t135 = (v4940 + v4936)
  t136 = (v4962 + v4954)
  t137 = (v4921 + v4880)
  t138 = (v5000 + v4992)
  t139 = (v5002 + v4265)
  t140 = (v5194 * v5192)
  t141 = (v5200 >> 0x20)
  t142 = (v5209 >> 0x3c)
  t143 = (v5202 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
  t144 = (v5218 ^ v5196)
  t145 = (v5227 * v5192)
  t146 = (v5234 ^ v5190)
  t147 = (v5245 * v5238)
  t148 = -(v5247)
  t149 = (v5263 * v5238)
  t150 = -(v5265)
  t151 = (v5281 * v5238)
  t152 = -(v5283)
  t153 = (v5299 * v5238)
  t154 = (v5305 ^ v5190)
  t155 = (v5307 ^ v5301)
  t156 = (v5321 * v5238)
  t157 = (v5327 - v5323)
  t158 = extract<63:56>(v2059)
  t159 = extract<55:48>(v2059)
  t160 = extract<47:40>(v2059)
  t161 = extract<39:32>(v2059)
  t162 = extract<31:24>(v2059)
  t163 = extract<23:16>(v2059)
  t164 = extract<15:8>(v2059)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2056)
  t173 = extract<55:48>(v2056)
  t174 = extract<47:40>(v2056)
  t175 = extract<39:32>(v2056)
  t176 = extract<31:24>(v2056)
  t177 = extract<23:16>(v2056)
  t178 = extract<15:8>(v2056)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2049)
  t187 = extract<55:48>(v2049)
  t188 = extract<47:40>(v2049)
  t189 = extract<39:32>(v2049)
  t190 = extract<31:24>(v2049)
  t191 = extract<23:16>(v2049)
  t192 = extract<15:8>(v2049)
  t193 = extract<63:56>(v2055)
  t194 = extract<55:48>(v2055)
  t195 = extract<47:40>(v2055)
  t196 = extract<39:32>(v2055)
  t197 = extract<31:24>(v2055)
  t198 = extract<23:16>(v2055)
  t199 = extract<15:8>(v2055)
  t200 = extract<63:56>(v2054)
  t201 = extract<55:48>(v2054)
  t202 = extract<47:40>(v2054)
  t203 = extract<39:32>(v2054)
  t204 = extract<31:24>(v2054)
  t205 = extract<23:16>(v2054)
  t206 = extract<15:8>(v2054)
  t207 = extract<63:56>(v2051)
  t208 = extract<55:48>(v2051)
  t209 = extract<47:40>(v2051)
  t210 = extract<39:32>(v2051)
  t211 = extract<31:24>(v2051)
  t212 = extract<23:16>(v2051)
  t213 = extract<15:8>(v2051)
  t214 = extract<63:56>(v2247)
  t215 = extract<55:48>(v2247)
  t216 = extract<47:40>(v2247)
  t217 = extract<39:32>(v2247)
  t218 = extract<31:24>(v2247)
  t219 = extract<23:16>(v2247)
  t220 = extract<15:8>(v2247)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2053)
  t229 = extract<55:48>(v2053)
  t230 = extract<47:40>(v2053)
  t231 = extract<39:32>(v2053)
  t232 = extract<31:24>(v2053)
  t233 = extract<23:16>(v2053)
  t234 = extract<15:8>(v2053)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2911)
  t243 = extract<55:48>(v2911)
  t244 = extract<47:40>(v2911)
  t245 = extract<39:32>(v2911)
  t246 = extract<31:24>(v2911)
  t247 = extract<23:16>(v2911)
  t248 = extract<15:8>(v2911)
  t249 = extract<63:56>(v2937)
  t250 = extract<55:48>(v2937)
  t251 = extract<47:40>(v2937)
  t252 = extract<39:32>(v2937)
  t253 = extract<31:24>(v2937)
  t254 = extract<23:16>(v2937)
  t255 = extract<15:8>(v2937)
  t256 = (v3201 - v3208)
  t257 = (extract<31:0>(v3240) & extract<31:0>(v3146))
  t258 = extract<63:56>(v3243)
  t259 = extract<55:48>(v3243)
  t260 = extract<47:40>(v3243)
  t261 = extract<39:32>(v3243)
  t262 = extract<31:24>(v3242)
  t263 = extract<23:16>(v3242)
  t264 = extract<15:8>(v3242)
  t265 = (v4088 - v4095)
  t266 = extract<63:56>(v4265)
  t267 = extract<55:48>(v4265)
  t268 = extract<47:40>(v4265)
  t269 = extract<39:32>(v4265)
  t270 = extract<31:24>(v4265)
  t271 = extract<23:16>(v4265)
  t272 = extract<15:8>(v4265)
  t273 = extract<63:56>(v4530)
  t274 = extract<55:48>(v4530)
  t275 = extract<47:40>(v4530)
  t276 = extract<39:32>(v4530)
  t277 = extract<31:24>(v4530)
  t278 = extract<23:16>(v4530)
  t279 = extract<15:8>(v4530)
  t280 = extract<63:56>(v4433)
  t281 = extract<55:48>(v4433)
  t282 = extract<47:40>(v4433)
  t283 = extract<39:32>(v4433)
  t284 = extract<31:24>(v4433)
  t285 = extract<23:16>(v4433)
  t286 = extract<15:8>(v4433)
  t287 = extract<63:56>(v4457)
  t288 = extract<55:48>(v4457)
  t289 = extract<47:40>(v4457)
  t290 = extract<39:32>(v4457)
  t291 = extract<31:24>(v4457)
  t292 = extract<23:16>(v4457)
  t293 = extract<15:8>(v4457)
  t294 = extract<63:56>(v4594)
  t295 = extract<55:48>(v4594)
  t296 = extract<47:40>(v4594)
  t297 = extract<39:32>(v4594)
  t298 = extract<31:24>(v4594)
  t299 = extract<23:16>(v4594)
  t300 = extract<15:8>(v4594)
  t301 = extract<63:56>(v4665)
  t302 = extract<55:48>(v4665)
  t303 = extract<47:40>(v4665)
  t304 = extract<39:32>(v4665)
  t305 = extract<31:24>(v4665)
  t306 = extract<23:16>(v4665)
  t307 = extract<15:8>(v4665)
  t308 = extract<63:56>(v4696)
  t309 = extract<55:48>(v4696)
  t310 = extract<47:40>(v4696)
  t311 = extract<39:32>(v4696)
  t312 = extract<31:24>(v4696)
  t313 = extract<23:16>(v4696)
  t314 = extract<15:8>(v4696)
  t315 = extract<63:56>(v4732)
  t316 = extract<55:48>(v4732)
  t317 = extract<47:40>(v4732)
  t318 = extract<39:32>(v4732)
  t319 = extract<31:24>(v4732)
  t320 = extract<23:16>(v4732)
  t321 = extract<15:8>(v4732)
  t322 = extract<63:56>(v4773)
  t323 = extract<55:48>(v4773)
  t324 = extract<47:40>(v4773)
  t325 = extract<39:32>(v4773)
  t326 = extract<31:24>(v4773)
  t327 = extract<23:16>(v4773)
  t328 = extract<15:8>(v4773)
  t329 = extract<63:56>(v4847)
  t330 = extract<55:48>(v4847)
  t331 = extract<47:40>(v4847)
  t332 = extract<39:32>(v4847)
  t333 = extract<31:24>(v4847)
  t334 = extract<23:16>(v4847)
  t335 = extract<15:8>(v4847)
  t336 = extract<63:56>(v5066)
  t337 = extract<55:48>(v5066)
  t338 = extract<47:40>(v5066)
  t339 = extract<39:32>(v5066)
  t340 = extract<31:24>(v5066)
  t341 = extract<23:16>(v5066)
  t342 = extract<15:8>(v5066)
  t343 = extract<63:56>(v5070)
  t344 = extract<55:48>(v5070)
  t345 = extract<47:40>(v5070)
  t346 = extract<39:32>(v5070)
  t347 = extract<31:24>(v5070)
  t348 = extract<23:16>(v5070)
  t349 = extract<15:8>(v5070)
  t350 = extract<63:56>(v5086)
  t351 = extract<55:48>(v5086)
  t352 = extract<47:40>(v5086)
  t353 = extract<39:32>(v5086)
  t354 = extract<31:24>(v5086)
  t355 = extract<23:16>(v5086)
  t356 = extract<15:8>(v5086)
  t357 = extract<63:56>(v5044)
  t358 = extract<55:48>(v5044)
  t359 = extract<47:40>(v5044)
  t360 = extract<39:32>(v5044)
  t361 = extract<31:24>(v5044)
  t362 = extract<23:16>(v5044)
  t363 = extract<15:8>(v5044)
  t364 = extract<63:56>(v5078)
  t365 = extract<55:48>(v5078)
  t366 = extract<47:40>(v5078)
  t367 = extract<39:32>(v5078)
  t368 = extract<31:24>(v5078)
  t369 = extract<23:16>(v5078)
  t370 = extract<15:8>(v5078)
  t371 = extract<7:0>(v5323)
  t372 = (0x2 * extract<7:0>(v5323))
  t373 = (0x3 * extract<7:0>(v5323))
  t374 = (0x4 * extract<7:0>(v5323))
  t375 = (0x5 * extract<7:0>(v5323))
  t376 = (0x6 * extract<7:0>(v5323))
  t377 = (0x7 * extract<7:0>(v5323))
  t378 = (0x8 * extract<7:0>(v5323))
  t379 = (0x9 * extract<7:0>(v5323))
  t380 = (0xa * extract<7:0>(v5323))
  t381 = (0xb * extract<7:0>(v5323))
  t382 = (0xc * extract<7:0>(v5323))
  t383 = (0xd * extract<7:0>(v5323))
  t384 = (0xe * extract<7:0>(v5323))
  t385 = (0xf * extract<7:0>(v5323))
  t386 = (0x10 * extract<7:0>(v5323))
  t387 = (0x11 * extract<7:0>(v5323))
  t388 = (0x12 * extract<7:0>(v5323))
  t389 = (0x13 * extract<7:0>(v5323))
  t390 = (0x14 * extract<7:0>(v5323))
  t391 = (0x15 * extract<7:0>(v5323))
  t392 = (0x16 * extract<7:0>(v5323))
  t393 = (0x17 * extract<7:0>(v5323))
  t394 = (0x18 * extract<7:0>(v5323))
  t395 = (0x19 * extract<7:0>(v5323))
  t396 = (0x1a * extract<7:0>(v5323))
  t397 = (0x1b * extract<7:0>(v5323))
  t398 = (0x1c * extract<7:0>(v5323))
  t399 = (0x1d * extract<7:0>(v5323))
  t400 = (0x1e * extract<7:0>(v5323))
  t401 = (0x1f * extract<7:0>(v5323))
  t402 = (0x20 * extract<7:0>(v5323))
  t403 = (0x21 * extract<7:0>(v5323))
  t404 = (0x22 * extract<7:0>(v5323))
  t405 = (0x23 * extract<7:0>(v5323))
  t406 = (0x24 * extract<7:0>(v5323))
  t407 = (0x25 * extract<7:0>(v5323))
  t408 = (0x26 * extract<7:0>(v5323))
  t409 = (0x27 * extract<7:0>(v5323))
  t410 = (0x28 * extract<7:0>(v5323))
  t411 = (0x29 * extract<7:0>(v5323))
  t412 = (0x2a * extract<7:0>(v5323))
  t413 = (0x2b * extract<7:0>(v5323))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18000fa01: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18176d30a: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18176d319: mov rsi, rax
    rsi = v2803;

    // 0x18176d31c: mov rdi, rax
    rdi = v2803;

    // 0x18176d31f: xor rsi, rdx
    rsi = t1;

    // 0x18176d322: imul rsi, rdx
    rsi = t2;

    // 0x18176d326: mov rcx, rsi
    rcx = v2818;

    // 0x18176d329: shr rcx, 0x3c
    rcx = t3;

    // 0x18176d32d: mov rax, rsi
    rax = v2818;

    // 0x18176d330: shr rax, 0x20
    rax = t4;

    // 0x18176d334: shr rax, cl
    rax = t5;

    // 0x18176d337: xor rax, rsi
    rax = t6;

    // 0x18176d33a: imul rax, rdx
    rax = t7;

    // 0x18176d348: mov rsi, rdi
    rsi = v2809;

    // 0x18176d34b: mov r8, rdi
    r8 = v2809;

    // 0x18176d34e: xor rsi, rdx
    rsi = t8;

    // 0x18176d351: imul rsi, rdx
    rsi = t9;

    // 0x18176d355: mov rcx, rsi
    rcx = v2871;

    // 0x18176d358: shr rcx, 0x3c
    rcx = t10;

    // 0x18176d35c: mov rdi, rsi
    rdi = v2871;

    // 0x18176d35f: shr rdi, 0x20
    rdi = t11;

    // 0x18176d363: shr rdi, cl
    rdi = t12;

    // 0x18176d366: xor rdi, rsi
    rdi = t13;

    // 0x18176d369: imul rdi, rdx
    rdi = t14;

    // 0x18176d36d: xor rdi, rax
    rdi = t15;

    // 0x18176d370: mov r9, rdi
    r9 = v2911;

    // 0x18176d38f: mov rdi, r8
    rdi = v2862;

    // 0x18176d392: mov r10, r8
    r10 = v2862;

    // 0x18176d395: xor rdi, rdx
    rdi = t16;

    // 0x18176d398: imul rdi, rdx
    rdi = t17;

    // 0x18176d39c: mov rcx, rdi
    rcx = v2946;

    // 0x18176d39f: shr rcx, 0x3c
    rcx = t18;

    // 0x18176d3a3: mov r8, rdi
    r8 = v2946;

    // 0x18176d3a6: shr r8, 0x20
    r8 = t19;

    // 0x18176d3aa: shr r8, cl
    r8 = t20;

    // 0x18176d3ad: add rsi, r9
    rsi = t21;

    // 0x18176d3b0: xor r8, rdi
    r8 = t22;

    // 0x18176d3b3: imul r8, rdx
    r8 = t23;

    // 0x18176d3b7: xor r8, rax
    r8 = t24;

    // 0x18176d3c6: xor rdi, r8
    rdi = t25;

    // 0x18176d3c9: setne cl
    rcx = t26;

    // 0x18176d3de: mov r8, r10
    r8 = v2937;

    // 0x18176d3e1: mov r11, r10
    r11 = v2937;

    // 0x18176d3e9: xor r8, rdx
    r8 = t27;

    // 0x18176d3ec: imul r8, rdx
    r8 = t28;

    // 0x18176d3f0: mov rcx, r8
    rcx = v3054;

    // 0x18176d3f3: shr rcx, 0x3c
    rcx = t29;

    // 0x18176d3f7: mov r9, r8
    r9 = v3054;

    // 0x18176d3fa: shr r9, 0x20
    r9 = t30;

    // 0x18176d3fe: shr r9, cl
    r9 = t31;

    // 0x18176d401: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x18176d409: xor r9, r8
    r9 = t32;

    // 0x18176d40c: imul r9, rdx
    r9 = t33;

    // 0x18176d410: xor r9, rax
    r9 = t34;

    // 0x18176d41f: xor rcx, r9
    rcx = t35;

    // 0x18176d422: setne dl
    rdx = t36;

    // 0x18176d42f: or rcx, rdi
    rcx = t37;

    // 0x18176d432: sete dl
    rdx = t38;

    // 0x18176d43f: mov r8, r11
    r8 = v3034;

    // 0x18176d442: xor r8, rdi
    r8 = t39;

    // 0x18176d445: imul r8, rdi
    r8 = t40;

    // 0x18176d449: mov rcx, r8
    rcx = v3159;

    // 0x18176d44c: shr rcx, 0x3c
    rcx = t41;

    // 0x18176d450: mov r9, r8
    r9 = v3159;

    // 0x18176d453: shr r9, 0x20
    r9 = t42;

    // 0x18176d457: shr r9, cl
    r9 = t43;

    // 0x18176d45a: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x18176d462: xor r9, r8
    r9 = t44;

    // 0x18176d465: imul r9, rdi
    r9 = t45;

    // 0x18176d469: xor r9, rax
    r9 = t46;

    // 0x18176d47b: setne dil
    rdi = t47;

    // 0x18176d489: sete al
    rax = t48;

    // 0x18176d48c: and eax, edx
    rax = t49;

    // 0x18176d493: imul rsi, rax
    rsi = t50;

    // 0x18176d4c6: mov r8, r10
    r8 = v3083;

    // 0x18176d4d0: mov rcx, r8
    rcx = v3309;

    // 0x18176d4d7: mov rdx, r8
    rdx = v3309;

    // 0x18176d4f2: mov r8, r10
    r8 = v3083;

    // 0x18176d4fc: mov rcx, r8
    rcx = v3360;

    // 0x18176d503: mov r9, r8
    r9 = v3360;

    // 0x18176d521: mov r8, r10
    r8 = v3083;

    // 0x18176d524: mov r14, r10
    r14 = v3083;

    // 0x18176d52e: mov rcx, r8
    rcx = v3420;

    // 0x18176d535: mov r10, r8
    r10 = v3420;

    // 0x18176d58d: sub rax, rsi
    rax = t51;

    // 0x18176d594: mov rcx, r13
    rcx = v3451;

    // 0x18176d59a: sete bl
    rbx = t52;

    // 0x18176d5a7: mov r9, r14
    r9 = v3411;

    // 0x18176d5b6: mov rcx, r9
    rcx = v3594;

    // 0x18176d5bd: mov r10, r9
    r10 = v3594;

    // 0x18176d5f7: mov r10, r8
    r10 = v3674;

    // 0x18176d609: mov r8, r14
    r8 = v3411;

    // 0x18176d613: mov rcx, r8
    rcx = v3705;

    // 0x18176d61a: mov r9, r8
    r9 = v3705;

    // 0x18176d62e: add rax, rsi
    rax = v3261;

    // 0x18176d631: sub r9, rax
    r9 = t53;

    // 0x18176d63e: add rdi, r9
    rdi = t54;

    // 0x18176d654: mov r13, r11
    r13 = v3188;

    // 0x18176d664: sub r8, rax
    r8 = t55;

    // 0x18176d667: sub r8, rdi
    r8 = v3805;

    // 0x18176d66a: mov rbp, qword ptr [r12 + 0x80]
    rbp = v2049;

    // 0x18176d67c: mov r11, rbp
    r11 = v3821;

    // 0x18176d67f: xor r11, r9
    r11 = t56;

    // 0x18176d682: imul r11, r9
    r11 = t57;

    // 0x18176d686: mov rcx, r11
    rcx = v3834;

    // 0x18176d689: shr rcx, 0x3c
    rcx = t58;

    // 0x18176d68d: mov r10, r11
    r10 = v3834;

    // 0x18176d690: shr r10, 0x20
    r10 = t59;

    // 0x18176d694: shr r10, cl
    r10 = t60;

    // 0x18176d6a1: mov r14, rbp
    r14 = v3821;

    // 0x18176d6a4: xor r14, rbx
    r14 = t61;

    // 0x18176d6a7: imul r14, rbx
    r14 = t62;

    // 0x18176d6ab: mov rcx, r14
    rcx = v3874;

    // 0x18176d6ae: shr rcx, 0x3c
    rcx = t63;

    // 0x18176d6b2: mov r15, r14
    r15 = v3874;

    // 0x18176d6b5: shr r15, 0x20
    r15 = t64;

    // 0x18176d6b9: shr r15, cl
    r15 = t65;

    // 0x18176d6bc: xor r10, r11
    r10 = t66;

    // 0x18176d6bf: imul r10, r9
    r10 = t67;

    // 0x18176d6c3: xor r15, r14
    r15 = t68;

    // 0x18176d6c6: imul r15, rbx
    r15 = t69;

    // 0x18176d6ca: xor r15, r10
    r15 = t70;

    // 0x18176d6d7: xor r9, r15
    r9 = t71;

    // 0x18176d6e4: mov rbx, rbp
    rbx = v3821;

    // 0x18176d6e7: xor rbx, r11
    rbx = t72;

    // 0x18176d6ea: imul rbx, r11
    rbx = t73;

    // 0x18176d6ee: mov rcx, rbx
    rcx = v3952;

    // 0x18176d6f1: shr rcx, 0x3c
    rcx = t74;

    // 0x18176d6f5: mov r14, rbx
    r14 = v3952;

    // 0x18176d6f8: shr r14, 0x20
    r14 = t75;

    // 0x18176d6fc: shr r14, cl
    r14 = t76;

    // 0x18176d6ff: xor r14, rbx
    r14 = t77;

    // 0x18176d702: imul r14, r11
    r14 = t78;

    // 0x18176d706: xor r14, r10
    r14 = t79;

    // 0x18176d713: xor rcx, r14
    rcx = t80;

    // 0x18176d716: mov rsi, qword ptr [rsp + 8]
    rsi = v3509;

    // 0x18176d721: or rcx, r9
    rcx = t81;

    // 0x18176d724: sete bl
    rbx = t82;

    // 0x18176d731: mov r11, rbp
    r11 = v3821;

    // 0x18176d734: xor r11, r9
    r11 = t83;

    // 0x18176d737: imul r11, r9
    r11 = t84;

    // 0x18176d73b: mov rcx, r11
    rcx = v4041;

    // 0x18176d73e: shr rcx, 0x3c
    rcx = t85;

    // 0x18176d742: mov r14, r11
    r14 = v4041;

    // 0x18176d745: shr r14, 0x20
    r14 = t86;

    // 0x18176d749: shr r14, cl
    r14 = t87;

    // 0x18176d74c: xor r14, r11
    r14 = t88;

    // 0x18176d74f: imul r14, r9
    r14 = t89;

    // 0x18176d755: xor r14, r10
    r14 = t90;

    // 0x18176d76b: sete r9b
    r9 = t91;

    // 0x18176d77f: mov rbx, rbp
    rbx = v3821;

    // 0x18176d782: xor rbx, rdx
    rbx = t92;

    // 0x18176d785: imul rbx, rdx
    rbx = t93;

    // 0x18176d789: mov rcx, rbx
    rcx = v4129;

    // 0x18176d78c: shr rcx, 0x3c
    rcx = t94;

    // 0x18176d790: mov r11, rbx
    r11 = v4129;

    // 0x18176d793: shr r11, 0x20
    r11 = t95;

    // 0x18176d797: shr r11, cl
    r11 = t96;

    // 0x18176d79a: xor r11, rbx
    r11 = t97;

    // 0x18176d79d: imul r11, rdx
    r11 = t98;

    // 0x18176d7a1: xor r11, r10
    r11 = t99;

    // 0x18176d7a4: mov rcx, r11
    rcx = v4169;

    // 0x18176d7a7: sub rcx, rax
    rcx = t100;

    // 0x18176d7aa: sub rcx, rdi
    rcx = v4178;

    // 0x18176d7ad: sub rcx, r8
    rcx = v4186;

    // 0x18176d7ba: add r10, rcx
    r10 = t101;

    // 0x18176d7bd: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18176d7c6: add rax, rcx
    rax = t102;

    // 0x18176d7c9: add rax, rdi
    rax = v4225;

    // 0x18176d7cc: add rax, r8
    rax = v4233;

    // 0x18176d7d9: add rcx, rax
    rcx = t103;

    // 0x18176d7dc: mov r8, r9
    r8 = v4111;

    // 0x18176d7e3: add rcx, r10
    rcx = v4251;

    // 0x18176d814: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x18176d81c: xor r10, r9
    r10 = t104;

    // 0x18176d81f: mov rcx, r10
    rcx = v4338;

    // 0x18176d822: imul rcx, qword ptr [rsp + 0x28]
    rcx = t105;

    // 0x18176d832: imul rdi, rcx
    rdi = t106;

    // 0x18176d840: imul rax, rcx
    rax = t107;

    // 0x18176d844: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18176d849: sub rcx, r10
    rcx = t108;

    // 0x18176d84c: add rax, rcx
    rax = t109;

    // 0x18176d84f: add rdi, r10
    rdi = t110;

    // 0x18176d852: mov rbx, rsi
    rbx = v4010;

    // 0x18176d855: mov rdx, rsi
    rdx = v4010;

    // 0x18176d858: or rdx, qword ptr [rsp + 0x20]
    rdx = v3529;

    // 0x18176d85d: or rdx, r8
    rdx = v4259;

    // 0x18176d860: mov r14, r8
    r14 = v4259;

    // 0x18176d868: mov rsi, rdx
    rsi = v4400;

    // 0x18176d86b: or rsi, qword ptr [rsp + 0x18]
    rsi = v3674;

    // 0x18176d874: add rax, rdi
    rax = v4381;

    // 0x18176d877: mov r15, rbp
    r15 = v3821;

    // 0x18176d87a: mov rcx, qword ptr [rsp + 0x58]
    rcx = v2937;

    // 0x18176d87f: sub r15, rcx
    r15 = t111;

    // 0x18176d886: add r15, rcx
    r15 = v4443;

    // 0x18176d889: mov rdi, qword ptr [rsp + 0x68]
    rdi = v3650;

    // 0x18176d893: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18176d89b: mov r8, qword ptr [rsp + 0x60]
    r8 = v3411;

    // 0x18176d8a0: sub rcx, r8
    rcx = t112;

    // 0x18176d8a3: or rbx, r14
    rbx = v4407;

    // 0x18176d8a6: mov r14, rbx
    r14 = v4486;

    // 0x18176d8bc: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18176d8c6: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18176d8ce: mov rbx, qword ptr [rsp + 8]
    rbx = v4265;

    // 0x18176d8e4: setne al
    rax = t113;

    // 0x18176d8e7: or al, r13b
    rax = t113;

    // 0x18176d8ea: and al, bpl
    rax = t113;

    // 0x18176d8f0: or rax, r14
    rax = v4581;

    // 0x18176d8f3: imul rax, rcx
    rax = v4478;

    // 0x18176d8f7: add rax, r8
    rax = t114;

    // 0x18176d902: mov rax, qword ptr [rsp + 0x88]
    rax = v3017;

    // 0x18176d90a: or rax, qword ptr [rsp + 0x80]
    rax = t115;

    // 0x18176d912: mov rcx, qword ptr [rsp + 0x78]
    rcx = v3225;

    // 0x18176d917: or rcx, rax
    rcx = t116;

    // 0x18176d91a: mov r13, qword ptr [rsp + 0x18]
    r13 = v3674;

    // 0x18176d91f: or rcx, r13
    rcx = v4624;

    // 0x18176d922: or rcx, rdx
    rcx = v4633;

    // 0x18176d92f: imul rax, rcx
    rax = t117;

    // 0x18176d933: mov rbx, rcx
    rbx = v4640;

    // 0x18176d940: add rcx, rax
    rcx = t118;

    // 0x18176d943: imul rcx, qword ptr [r12 + 0xc0]
    rcx = t119;

    // 0x18176d95e: imul rax, rbx
    rax = t120;

    // 0x18176d96c: add rcx, rax
    rcx = t121;

    // 0x18176d96f: imul rcx, qword ptr [r12 + 0xf0]
    rcx = t122;

    // 0x18176d980: sub r9, r10
    r9 = t123;

    // 0x18176d983: mov rbx, qword ptr [rsp + 0x28]
    rbx = v3243;

    // 0x18176d988: or rsi, rbx
    rsi = v4719;

    // 0x18176d98b: imul r9, rsi
    r9 = t124;

    // 0x18176d98f: add r9, r10
    r9 = t125;

    // 0x18176d9ac: imul rax, rsi
    rax = t126;

    // 0x18176d9b0: add rax, qword ptr [rsp + 0x48]
    rax = t127;

    // 0x18176d9cc: mov rcx, qword ptr [rsp + 0x90]
    rcx = v2911;

    // 0x18176d9d4: mov rsi, qword ptr [rsp + 0x50]
    rsi = v4212;

    // 0x18176d9d9: add rcx, rsi
    rcx = t128;

    // 0x18176d9dc: sub rax, rcx
    rax = t129;

    // 0x18176d9df: mov rdx, rcx
    rdx = v4805;

    // 0x18176d9ec: add rcx, rax
    rcx = t130;

    // 0x18176d9f9: add rax, rdx
    rax = t131;

    // 0x18176da00: add rax, rcx
    rax = v4835;

    // 0x18176da15: add rax, r11
    rax = t132;

    // 0x18176da1e: mov r8, qword ptr [rsp + 0x10]
    r8 = v4515;

    // 0x18176da33: add rcx, rax
    rcx = v4892;

    // 0x18176da48: imul rax, rbx
    rax = t133;

    // 0x18176da4c: mov rsi, r13
    rsi = v4631;

    // 0x18176da4f: or rsi, qword ptr [rsp + 0x20]
    rsi = v3529;

    // 0x18176da5e: imul rcx, rbx
    rcx = t134;

    // 0x18176da6c: add rdx, rcx
    rdx = t135;

    // 0x18176da73: sub rcx, rdx
    rcx = v4936;

    // 0x18176da80: add rsi, rcx
    rsi = t136;

    // 0x18176da87: add rax, r8
    rax = t137;

    // 0x18176da8a: add rax, rdx
    rax = v4976;

    // 0x18176da8d: add rax, rsi
    rax = v4984;

    // 0x18176da9a: add rcx, rax
    rcx = t138;

    // 0x18176da9d: add rcx, qword ptr [rsp + 8]
    rcx = t139;

    // 0x18176daa9: pop rbp
    rbp = v2057;

    // 0x1803cd4a0: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4433;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4457;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v4594;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v4696;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v4732;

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
    rax = v4773;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v5058;

    // 0x180198970: mov r8, rcx
    r8 = v5058;

    // 0x180198973: imul r8, rax
    r8 = t140;

    // 0x180198977: mov r14, r8
    r14 = v5196;

    // 0x18019897a: shr r14, 0x20
    r14 = t141;

    // 0x18019897e: mov rcx, r8
    rcx = v5196;

    // 0x180198981: shr rcx, 0x3c
    rcx = t142;

    // 0x180198985: shr r14, cl
    r14 = t143;

    // 0x180198988: mov rsi, rdx
    rsi = v5060;

    // 0x18019898b: xor r14, r8
    r14 = t144;

    // 0x18019898e: imul r14, rax
    r14 = t145;

    // 0x180198992: xor r14, rdi
    r14 = t146;

    // 0x18019899f: imul rax, r14
    rax = t147;

    // 0x1801989aa: neg rax
    rax = t148;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t149;

    // 0x1801989c6: neg rax
    rax = t150;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t151;

    // 0x1801989e2: neg rax
    rax = t152;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t153;

    // 0x180198a01: xor r8, rdi
    r8 = t154;

    // 0x180198a04: xor r8, rax
    r8 = t155;

    // 0x180198a11: imul rax, r14
    rax = t156;

    // 0x180198a1c: sub r9, rax
    r9 = t157;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee7f = t165;
    *(uint8_t*)0x7fff001fee7e = t166;
    *(uint8_t*)0x7fff001fee7d = t167;
    *(uint8_t*)0x7fff001fee7c = t168;
    *(uint8_t*)0x7fff001fee7b = t169;
    *(uint8_t*)0x7fff001fee7a = t170;
    *(uint8_t*)0x7fff001fee79 = t171;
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
    *(uint8_t*)0x7fff001fee27 = t172;
    *(uint8_t*)0x7fff001fee26 = t173;
    *(uint8_t*)0x7fff001fee25 = t174;
    *(uint8_t*)0x7fff001fee24 = t175;
    *(uint8_t*)0x7fff001fee23 = t176;
    *(uint8_t*)0x7fff001fee22 = t177;
    *(uint8_t*)0x7fff001fee21 = t178;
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
    *(uint8_t*)0x7fff001feebf = t179;
    *(uint8_t*)0x7fff001feebe = t180;
    *(uint8_t*)0x7fff001feebd = t181;
    *(uint8_t*)0x7fff001feebc = t182;
    *(uint8_t*)0x7fff001feebb = t183;
    *(uint8_t*)0x7fff001feeba = t184;
    *(uint8_t*)0x7fff001feeb9 = t185;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t186;
    *(uint8_t*)0x7fff001feec6 = t187;
    *(uint8_t*)0x7fff001feec5 = t188;
    *(uint8_t*)0x7fff001feec4 = t189;
    *(uint8_t*)0x7fff001feec3 = t190;
    *(uint8_t*)0x7fff001feec2 = t191;
    *(uint8_t*)0x7fff001feec1 = t192;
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
    *(uint8_t*)0x7fff001feee7 = t193;
    *(uint8_t*)0x7fff001feee6 = t194;
    *(uint8_t*)0x7fff001feee5 = t195;
    *(uint8_t*)0x7fff001feee4 = t196;
    *(uint8_t*)0x7fff001feee3 = t197;
    *(uint8_t*)0x7fff001feee2 = t198;
    *(uint8_t*)0x7fff001feee1 = t199;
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
    *(uint8_t*)0x7fff001feeff = t200;
    *(uint8_t*)0x7fff001feefe = t201;
    *(uint8_t*)0x7fff001feefd = t202;
    *(uint8_t*)0x7fff001feefc = t203;
    *(uint8_t*)0x7fff001feefb = t204;
    *(uint8_t*)0x7fff001feefa = t205;
    *(uint8_t*)0x7fff001feef9 = t206;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t207;
    *(uint8_t*)0x7fff001fef0e = t208;
    *(uint8_t*)0x7fff001fef0d = t209;
    *(uint8_t*)0x7fff001fef0c = t210;
    *(uint8_t*)0x7fff001fef0b = t211;
    *(uint8_t*)0x7fff001fef0a = t212;
    *(uint8_t*)0x7fff001fef09 = t213;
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
    *(uint8_t*)0x7fff001fef37 = t214;
    *(uint8_t*)0x7fff001fef36 = t215;
    *(uint8_t*)0x7fff001fef35 = t216;
    *(uint8_t*)0x7fff001fef34 = t217;
    *(uint8_t*)0x7fff001fef33 = t218;
    *(uint8_t*)0x7fff001fef32 = t219;
    *(uint8_t*)0x7fff001fef31 = t220;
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
    *(uint8_t*)0x7fff001fef67 = t221;
    *(uint8_t*)0x7fff001fef66 = t222;
    *(uint8_t*)0x7fff001fef65 = t223;
    *(uint8_t*)0x7fff001fef64 = t224;
    *(uint8_t*)0x7fff001fef63 = t225;
    *(uint8_t*)0x7fff001fef62 = t226;
    *(uint8_t*)0x7fff001fef61 = t227;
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
    *(uint8_t*)0x7fff001fef7f = t228;
    *(uint8_t*)0x7fff001fef7e = t229;
    *(uint8_t*)0x7fff001fef7d = t230;
    *(uint8_t*)0x7fff001fef7c = t231;
    *(uint8_t*)0x7fff001fef7b = t232;
    *(uint8_t*)0x7fff001fef7a = t233;
    *(uint8_t*)0x7fff001fef79 = t234;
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
    *(uint8_t*)0x7fff001fefbf = t235;
    *(uint8_t*)0x7fff001fefbe = t236;
    *(uint8_t*)0x7fff001fefbd = t237;
    *(uint8_t*)0x7fff001fefbc = t238;
    *(uint8_t*)0x7fff001fefbb = t239;
    *(uint8_t*)0x7fff001fefba = t240;
    *(uint8_t*)0x7fff001fefb9 = t241;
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

    // 0x1803dbdeb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18000fa12: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18000fa20: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18000fa35: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18176d302: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18176d373: mov qword ptr [rsp + 0x90], rdi
    *(uint8_t*)0x7fff001fee2f = t242;
    *(uint8_t*)0x7fff001fee2e = t243;
    *(uint8_t*)0x7fff001fee2d = t244;
    *(uint8_t*)0x7fff001fee2c = t245;
    *(uint8_t*)0x7fff001fee2b = t246;
    *(uint8_t*)0x7fff001fee2a = t247;
    *(uint8_t*)0x7fff001fee29 = t248;
    *(uint64_t*)0x7fff001fee28 = v2911;

    // 0x18176d3cc: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3017;

    // 0x18176d3e4: mov qword ptr [rsp + 0x58], r10
    *(uint8_t*)0x7fff001fedf7 = t249;
    *(uint8_t*)0x7fff001fedf6 = t250;
    *(uint8_t*)0x7fff001fedf5 = t251;
    *(uint8_t*)0x7fff001fedf4 = t252;
    *(uint8_t*)0x7fff001fedf3 = t253;
    *(uint8_t*)0x7fff001fedf2 = t254;
    *(uint8_t*)0x7fff001fedf1 = t255;
    *(uint64_t*)0x7fff001fedf0 = v2937;

    // 0x18176d425: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3119;

    // 0x18176d478: cmp r9, rax
    *(bytes<0>*)<sym> = t256;

    // 0x18176d47f: mov qword ptr [rsp + 0x78], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3225;

    // 0x18176d48c: and eax, edx
    *(bytes<0>*)<sym> = t257;

    // 0x18176d48e: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fedc7 = t258;
    *(uint8_t*)0x7fff001fedc6 = t259;
    *(uint8_t*)0x7fff001fedc5 = t260;
    *(uint8_t*)0x7fff001fedc4 = t261;
    *(uint8_t*)0x7fff001fedc3 = t262;
    *(uint8_t*)0x7fff001fedc2 = t263;
    *(uint8_t*)0x7fff001fedc1 = t264;
    *(uint64_t*)0x7fff001fedc0 = v3243;

    // 0x18176d4a1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfd8f9a5e2e2dda53;

    // 0x18176d4a4: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed9f = 0x1;

    // 0x18176d4b5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfd8f9a5e2e2dda54;

    // 0x18176d54c: mov qword ptr [rsp + 0x70], r13
    *(uint8_t*)0x7fff001fee0f = 0x6c;
    *(uint8_t*)0x7fff001fee0e = 0xcd;
    *(uint8_t*)0x7fff001fee0d = 0xdf;
    *(uint8_t*)0x7fff001fee0c = 0xdd;
    *(uint8_t*)0x7fff001fee0b = 0x49;
    *(uint8_t*)0x7fff001fee0a = 0x50;
    *(uint8_t*)0x7fff001fee09 = 0x1c;
    *(uint64_t*)0x7fff001fee08 = v3451;

    // 0x18176d568: mov qword ptr [rsp + 0x10], r8
    *(uint64_t*)0x7fff001feda8 = v3489;

    // 0x18176d575: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001feda0 = v3509;

    // 0x18176d57e: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3529;

    // 0x18176d5aa: mov qword ptr [rsp + 0x60], r14
    *(uint8_t*)0x7fff001fedff = 0x49;
    *(uint8_t*)0x7fff001fedfe = 0xf1;
    *(uint8_t*)0x7fff001fedfd = 0x57;
    *(uint8_t*)0x7fff001fedfc = 0xae;
    *(uint8_t*)0x7fff001fedfb = 0xb5;
    *(uint8_t*)0x7fff001fedfa = 0x3e;
    *(uint8_t*)0x7fff001fedf9 = 0x42;
    *(uint64_t*)0x7fff001fedf8 = v3411;

    // 0x18176d5e1: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fee07 = 0x83;
    *(uint8_t*)0x7fff001fee06 = 0x7b;
    *(uint8_t*)0x7fff001fee05 = 0x16;
    *(uint8_t*)0x7fff001fee04 = 0x62;
    *(uint8_t*)0x7fff001fee03 = 0x7f;
    *(uint8_t*)0x7fff001fee02 = 0x6d;
    *(uint8_t*)0x7fff001fee01 = 0xe0;
    *(uint64_t*)0x7fff001fee00 = v3650;

    // 0x18176d5fa: mov qword ptr [rsp + 0x18], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3674;

    // 0x18176d651: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdd0d50c2aae919c6;

    // 0x18176d762: cmp r14, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x18176d7c1: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedef = 0x2f;
    *(uint8_t*)0x7fff001fedee = 0x3c;
    *(uint8_t*)0x7fff001feded = 0xc;
    *(uint8_t*)0x7fff001fedec = 0x31;
    *(uint8_t*)0x7fff001fedeb = 0x4e;
    *(uint8_t*)0x7fff001fedea = 0xbf;
    *(uint8_t*)0x7fff001fede9 = 0x15;
    *(uint64_t*)0x7fff001fede8 = v4212;

    // 0x18176d7e6: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001feda7 = t266;
    *(uint8_t*)0x7fff001feda6 = t267;
    *(uint8_t*)0x7fff001feda5 = t268;
    *(uint8_t*)0x7fff001feda4 = t269;
    *(uint8_t*)0x7fff001feda3 = t270;
    *(uint8_t*)0x7fff001feda2 = t271;
    *(uint8_t*)0x7fff001feda1 = t272;
    *(uint64_t*)0x7fff001feda0 = v4265;

    // 0x18176d7f5: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fedcf = 0x7e;
    *(uint8_t*)0x7fff001fedce = 0xde;
    *(uint8_t*)0x7fff001fedcd = 0xd7;
    *(uint8_t*)0x7fff001fedcc = 0x85;
    *(uint8_t*)0x7fff001fedcb = 0xce;
    *(uint8_t*)0x7fff001fedca = 0x23;
    *(uint8_t*)0x7fff001fedc9 = 0x2a;
    *(uint64_t*)0x7fff001fedc8 = v3799;

    // 0x18176d7fd: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001feddf = 0xdf;
    *(uint8_t*)0x7fff001fedde = 0xa5;
    *(uint8_t*)0x7fff001feddd = 0x80;
    *(uint8_t*)0x7fff001feddc = 0xb9;
    *(uint8_t*)0x7fff001feddb = 0xaa;
    *(uint8_t*)0x7fff001fedda = 0x8e;
    *(uint8_t*)0x7fff001fedd9 = 0x6f;
    *(uint64_t*)0x7fff001fedd8 = v4297;

    // 0x18176d80f: mov qword ptr [rsp + 0x48], r10
    *(uint8_t*)0x7fff001fede7 = 0xa0;
    *(uint8_t*)0x7fff001fede6 = 0x66;
    *(uint8_t*)0x7fff001fede5 = 0xc0;
    *(uint8_t*)0x7fff001fede4 = 0x79;
    *(uint8_t*)0x7fff001fede3 = 0xd0;
    *(uint8_t*)0x7fff001fede2 = 0xe;
    *(uint8_t*)0x7fff001fede1 = 0x45;
    *(uint64_t*)0x7fff001fede0 = v4317;

    // 0x18176d863: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4259;

    // 0x18176d8c1: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v4515;

    // 0x18176d8d3: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t273;
    *(uint8_t*)0x7fff001fee46 = t274;
    *(uint8_t*)0x7fff001fee45 = t275;
    *(uint8_t*)0x7fff001fee44 = t276;
    *(uint8_t*)0x7fff001fee43 = t277;
    *(uint8_t*)0x7fff001fee42 = t278;
    *(uint8_t*)0x7fff001fee41 = t279;
    *(uint64_t*)0x7fff001fee40 = v4530;

    // 0x18176d8d7: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t280;
    *(uint8_t*)0x7fff001feebe = t281;
    *(uint8_t*)0x7fff001feebd = t282;
    *(uint8_t*)0x7fff001feebc = t283;
    *(uint8_t*)0x7fff001feebb = t284;
    *(uint8_t*)0x7fff001feeba = t285;
    *(uint8_t*)0x7fff001feeb9 = t286;
    *(uint64_t*)0x7fff001feeb8 = v4433;

    // 0x18176d8dc: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t287;
    *(uint8_t*)0x7fff001feec6 = t288;
    *(uint8_t*)0x7fff001feec5 = t289;
    *(uint8_t*)0x7fff001feec4 = t290;
    *(uint8_t*)0x7fff001feec3 = t291;
    *(uint8_t*)0x7fff001feec2 = t292;
    *(uint8_t*)0x7fff001feec1 = t293;
    *(uint64_t*)0x7fff001feec0 = v4457;

    // 0x18176d8fa: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t294;
    *(uint8_t*)0x7fff001feee6 = t295;
    *(uint8_t*)0x7fff001feee5 = t296;
    *(uint8_t*)0x7fff001feee4 = t297;
    *(uint8_t*)0x7fff001feee3 = t298;
    *(uint8_t*)0x7fff001feee2 = t299;
    *(uint8_t*)0x7fff001feee1 = t300;
    *(uint64_t*)0x7fff001feee0 = v4594;

    // 0x18176d94c: mov qword ptr [r12 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = t301;
    *(uint8_t*)0x7fff001fef06 = t302;
    *(uint8_t*)0x7fff001fef05 = t303;
    *(uint8_t*)0x7fff001fef04 = t304;
    *(uint8_t*)0x7fff001fef03 = t305;
    *(uint8_t*)0x7fff001fef02 = t306;
    *(uint8_t*)0x7fff001fef01 = t307;
    *(uint64_t*)0x7fff001fef00 = v4665;

    // 0x18176d978: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t308;
    *(uint8_t*)0x7fff001fef36 = t309;
    *(uint8_t*)0x7fff001fef35 = t310;
    *(uint8_t*)0x7fff001fef34 = t311;
    *(uint8_t*)0x7fff001fef33 = t312;
    *(uint8_t*)0x7fff001fef32 = t313;
    *(uint8_t*)0x7fff001fef31 = t314;
    *(uint64_t*)0x7fff001fef30 = v4696;

    // 0x18176d992: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
    *(uint64_t*)0x7fff001fef60 = v4732;

    // 0x18176d9b5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
    *(uint64_t*)0x7fff001fefb0 = v4773;

    // 0x18176da03: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t329;
    *(uint8_t*)0x7fff001fefde = t330;
    *(uint8_t*)0x7fff001fefdd = t331;
    *(uint8_t*)0x7fff001fefdc = t332;
    *(uint8_t*)0x7fff001fefdb = t333;
    *(uint8_t*)0x7fff001fefda = t334;
    *(uint8_t*)0x7fff001fefd9 = t335;
    *(uint64_t*)0x7fff001fefd8 = v4847;

    // 0x18176da36: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v4900;

    // 0x1803cd4a3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x1803cd4a8;

    // 0x1803cd4b0: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x1803cd4b5;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t336;
    *(uint8_t*)0x7fff001feff6 = t337;
    *(uint8_t*)0x7fff001feff5 = t338;
    *(uint8_t*)0x7fff001feff4 = t339;
    *(uint8_t*)0x7fff001feff3 = t340;
    *(uint8_t*)0x7fff001feff2 = t341;
    *(uint8_t*)0x7fff001feff1 = t342;
    *(uint64_t*)0x7fff001feff0 = v5066;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t343;
    *(uint8_t*)0x7fff001fefee = t344;
    *(uint8_t*)0x7fff001fefed = t345;
    *(uint8_t*)0x7fff001fefec = t346;
    *(uint8_t*)0x7fff001fefeb = t347;
    *(uint8_t*)0x7fff001fefea = t348;
    *(uint8_t*)0x7fff001fefe9 = t349;
    *(uint64_t*)0x7fff001fefe8 = v5070;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t350;
    *(uint8_t*)0x7fff001fefe6 = t351;
    *(uint8_t*)0x7fff001fefe5 = t352;
    *(uint8_t*)0x7fff001fefe4 = t353;
    *(uint8_t*)0x7fff001fefe3 = t354;
    *(uint8_t*)0x7fff001fefe2 = t355;
    *(uint8_t*)0x7fff001fefe1 = t356;
    *(uint64_t*)0x7fff001fefe0 = v5086;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t357;
    *(uint8_t*)0x7fff001fefde = t358;
    *(uint8_t*)0x7fff001fefdd = t359;
    *(uint8_t*)0x7fff001fefdc = t360;
    *(uint8_t*)0x7fff001fefdb = t361;
    *(uint8_t*)0x7fff001fefda = t362;
    *(uint8_t*)0x7fff001fefd9 = t363;
    *(uint64_t*)0x7fff001fefd8 = v5044;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t364;
    *(uint8_t*)0x7fff001fefd6 = t365;
    *(uint8_t*)0x7fff001fefd5 = t366;
    *(uint8_t*)0x7fff001fefd4 = t367;
    *(uint8_t*)0x7fff001fefd3 = t368;
    *(uint8_t*)0x7fff001fefd2 = t369;
    *(uint8_t*)0x7fff001fefd1 = t370;
    *(uint64_t*)0x7fff001fefd0 = v5078;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xe509c0d618e5cf1e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t371;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t371;

    // 0xe509c0d618e5cf20: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t372;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t372;

    // 0xe509c0d618e5cf22: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t373;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t373;

    // 0xe509c0d618e5cf24: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t374;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t374;

    // 0xe509c0d618e5cf26: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t375;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t375;

    // 0xe509c0d618e5cf28: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t376;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t376;

    // 0xe509c0d618e5cf2a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t377;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t377;

    // 0xe509c0d618e5cf2c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t378;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t378;

    // 0xe509c0d618e5cf2e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t379;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t379;

    // 0xe509c0d618e5cf30: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t380;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t380;

    // 0xe509c0d618e5cf32: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t381;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t381;

    // 0xe509c0d618e5cf34: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t382;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t382;

    // 0xe509c0d618e5cf36: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t383;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t383;

    // 0xe509c0d618e5cf38: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t384;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t384;

    // 0xe509c0d618e5cf3a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t385;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t385;

    // 0xe509c0d618e5cf3c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t386;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t386;

    // 0xe509c0d618e5cf3e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t387;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t387;

    // 0xe509c0d618e5cf40: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t388;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t388;

    // 0xe509c0d618e5cf42: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t389;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t389;

    // 0xe509c0d618e5cf44: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t390;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t390;

    // 0xe509c0d618e5cf46: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t391;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t391;

    // 0xe509c0d618e5cf48: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t392;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t392;

    // 0xe509c0d618e5cf4a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t393;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t393;

    // 0xe509c0d618e5cf4c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t394;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t394;

    // 0xe509c0d618e5cf4e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t395;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t395;

    // 0xe509c0d618e5cf50: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t396;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t396;

    // 0xe509c0d618e5cf52: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t397;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t397;

    // 0xe509c0d618e5cf54: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t398;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t398;

    // 0xe509c0d618e5cf56: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t399;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t399;

    // 0xe509c0d618e5cf58: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t400;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t400;

    // 0xe509c0d618e5cf5a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t401;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t401;

    // 0xe509c0d618e5cf5c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t402;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t402;

    // 0xe509c0d618e5cf5e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t403;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t403;

    // 0xe509c0d618e5cf60: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t404;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t404;

    // 0xe509c0d618e5cf62: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t405;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t405;

    // 0xe509c0d618e5cf64: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t406;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t406;

    // 0xe509c0d618e5cf66: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t407;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t407;

    // 0xe509c0d618e5cf68: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t408;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t408;

    // 0xe509c0d618e5cf6a: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t409;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t409;

    // 0xe509c0d618e5cf6c: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t410;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t410;

    // 0xe509c0d618e5cf6e: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t411;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t411;

    // 0xe509c0d618e5cf70: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t412;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t412;

    // 0xe509c0d618e5cf72: add byte ptr [rax], al
    *(uint8_t*)0x6e9b2f1cb4753f08 = t413;
    *(uint8_t*)0x6e9b2f1cb4753f08 = t413;
```
