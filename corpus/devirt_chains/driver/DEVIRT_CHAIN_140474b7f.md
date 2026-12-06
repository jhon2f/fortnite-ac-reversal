# Devirtualized pseudocode — chain driver_140474b7f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140474b7f` |
| seed | `0x98e25b614e14a4c7` |
| insns_emulated | `3760` |
| expected_insns | `1061` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a62` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1033 |
| raw mem_writes | 6459 |
| stmts after lifting | 2376 |
| constant-only writes before fold | 1139 |
| constant-only writes after fold  | 1139 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 595 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a64
```

## CSE common sub-expressions

```
    t1 = (v2798 * v2794)
    t2 = zext<?>(v2815)
    t3 = zext<?>(v2818)
    t4 = zext<?>(v2821)
    t5 = zext<?>(v2829)
    t6 = (v2837 >> 0x15)
    t7 = zext<?>(v2848)
    t8 = zext<?>(v2851)
    t9 = (v2859 >> 0x15)
   t10 = concat(0x0, (((~(v2877) & ~(v2881)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v2885)
   t12 = zext<?>(v2894)
   t13 = zext<?>(v2905)
   t14 = (v2895 << 0x15)
   t15 = (v2830 | v2913)
   t16 = (v2927 >> 0x2a)
   t17 = zext<?>(v2949)
   t18 = zext<?>(v2952)
   t19 = (v2960 >> 0x2a)
   t20 = concat(0x0, (((~(v2978) & ~(v2982)) == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, ((v2998 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3002)
   t23 = zext<?>(v3005)
   t24 = zext<?>(v3013)
   t25 = zext<?>(v3021)
   t26 = zext<?>(v3030)
   t27 = (v3031 << 0x2a)
   t28 = (v2920 & v3048)
   t29 = (v3050 | v3041)
   t30 = (v3064 >> 0x3f)
   t31 = (v2800 >> 0x3f)
   t32 = zext<?>(v3080)
   t33 = zext<?>(v3088)
   t34 = concat(extract<63:8>(v3073), (((~(v3098) & ~(v3102)) == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, (((v2998 == 1) ? 0x1 : 0x0) & (((~(v2877) & ~(v2881)) == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, ((((~(v2978) & ~(v2982)) == 1) ? 0x1 : 0x0) | (((v2998 == 1) ? 0x1 : 0x0) & (((~(v2877) & ~(v2881)) == 1) ? 0x1 : 0x0))))
   t37 = concat(0x0, ((v3127 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, (((v3127 == 1) ? 0x1 : 0x0) & ((((~(v2978) & ~(v2982)) == 1) ? 0x1 : 0x0) | (((v2998 == 1) ? 0x1 : 0x0) & (((~(v2877) & ~(v2881)) == 1) ? 0x1 : 0x0)))))
   t39 = concat(0x0, ((((v3127 == 1) ? 0x1 : 0x0) & ((((~(v2978) & ~(v2982)) == 1) ? 0x1 : 0x0) | (((v2998 == 1) ? 0x1 : 0x0) & (((~(v2877) & ~(v2881)) == 1) ? 0x1 : 0x0)))) | (((~(v3098) & ~(v3102)) == 1) ? 0x1 : 0x0)))
   t40 = concat(0x0, (((((v3127 == 1) ? 0x1 : 0x0) & ((((~(v2978) & ~(v2982)) == 1) ? 0x1 : 0x0) | (((v2998 == 1) ? 0x1 : 0x0) & (((~(v2877) & ~(v2881)) == 1) ? 0x1 : 0x0)))) | (((~(v3098) & ~(v3102)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3080)))
   t41 = zext<?>(v3153)
   t42 = (v3154 << 0x3f)
   t43 = ((extract<0:0>((v3057 >> 0x3f)) == 0) ? v3057 : (v3057 & (v3057 - 0x8000000000000000)))
   t44 = (v3164 | v3156)
   t45 = (v3247 - v3166)
   t46 = (v3536 * v2794)
   t47 = (v3352 - v3528)
   t48 = (v3542 + v3538)
   t49 = (v4526 ^ v4522)
   t50 = (v4528 * v4522)
   t51 = (v4539 >> 0x3c)
   t52 = (v4548 >> 0x20)
   t53 = (v4550 >> (zext<64>(extract<7:0>(v4541)) & 0x3f))
   t54 = (v4557 ^ v4535)
   t55 = (v4573 ^ v4571)
   t56 = (v4575 * v4571)
   t57 = (v4586 >> 0x3c)
   t58 = (v4595 >> 0x20)
   t59 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
   t60 = (v4564 * v4522)
   t61 = (v4604 ^ v4582)
   t62 = (v4615 * v4571)
   t63 = (v4611 ^ v4622)
   t64 = (v4635 ^ v4633)
   t65 = (v4637 * v4633)
   t66 = (v4648 >> 0x3c)
   t67 = (v4657 >> 0x20)
   t68 = (v4659 >> (zext<64>(extract<7:0>(v4650)) & 0x3f))
   t69 = (v4673 ^ v4626)
   t70 = (v4666 ^ v4644)
   t71 = (v4693 * v4633)
   t72 = (v4700 ^ v4622)
   t73 = (v4711 ^ v4704)
   t74 = (v4735 ^ v4733)
   t75 = (v4737 * v4733)
   t76 = (v4748 >> 0x3c)
   t77 = (v4757 >> 0x20)
   t78 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
   t79 = (v4766 ^ v4744)
   t80 = (v4773 * v4733)
   t81 = (v4780 ^ v4622)
   t82 = (v4791 ^ v4784)
   t83 = (v4851 | v4675)
   t84 = (v4853 | v4800)
   t85 = concat(0x0, ((v4865 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4871)
   t87 = (v4894 ^ v4892)
   t88 = (v4896 * v4892)
   t89 = (v4907 >> 0x3c)
   t90 = (v4916 >> 0x20)
   t91 = (v4918 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
   t92 = (v4925 ^ v4903)
   t93 = (v4932 * v4892)
   t94 = (v4939 ^ v4622)
   t95 = (v4969 - v4961)
   t96 = (v4979 + v4971)
   t97 = (v4981 * v4879)
   t98 = (v5031 + v4961)
   t99 = (v5197 - v5035)
  t100 = (v5372 - v5035)
  t101 = (v5395 + v5387)
  t102 = (v5626 - v5618)
  t103 = (v5803 - v5035)
  t104 = (v5842 + v5834)
  t105 = (v5618 + v3192)
  t106 = (v5893 - v5891)
  t107 = -(v5935)
  t108 = (v5895 - v5957)
  t109 = (v6016 - v5935)
  t110 = (v5935 + v5953)
  t111 = (v5999 - v5953)
  t112 = (v6018 - v5953)
  t113 = (v6044 * v6046)
  t114 = (v6028 - v6048)
  t115 = (v6036 - v6048)
  t116 = (v6026 + v6081)
  t117 = (v6105 - v6081)
  t118 = (v6089 + v6115)
  t119 = (v6170 | v4675)
  t120 = (v6181 - v6179)
  t121 = (v6172 | v4713)
  t122 = concat(extract<63:8>(v6191), ((v6196 == 0) ? 0x1 : 0x0))
  t123 = zext<?>(v6210)
  t124 = zext<?>(v6213)
  t125 = (v6232 * v6183)
  t126 = (v6009 - v6179)
  t127 = (v6243 - v6239)
  t128 = (v6251 + v6115)
  t129 = (v6179 + v6271)
  t130 = -(v6271)
  t131 = (v6357 * v6333)
  t132 = -(v6361)
  t133 = (v6333 - v6361)
  t134 = (v6485 & v6487)
  t135 = (v6475 & v6487)
  t136 = (v6503 >> 0x2a)
  t137 = zext<?>(v6534)
  t138 = zext<?>(v6557)
  t139 = zext<?>(v6594)
  t140 = (v6595 << 0x2a)
  t141 = zext<?>(v6636)
  t142 = zext<?>(v6644)
  t143 = (v6657 - v6627)
  t144 = (v6359 * v6659)
  t145 = (v6627 + v6678)
  t146 = zext<?>(v6712)
  t147 = (v6729 >> 0x15)
  t148 = zext<?>(v6756)
  t149 = zext<?>(v6759)
  t150 = concat(0x0, (((~(v6776) & ~(v6780)) == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6801)
  t153 = zext<?>(v6828)
  t154 = zext<?>(v6839)
  t155 = zext<?>(v6848)
  t156 = (v6849 << 0x15)
  t157 = zext<?>(v6875)
  t158 = zext<?>(v6883)
  t159 = zext<?>(v6893)
  t160 = concat(0x0, (((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6931)
  t162 = zext<?>(v6941)
  t163 = concat(0x0, ((v6962 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6966)
  t165 = zext<?>(v6969)
  t166 = zext<?>(v6977)
  t167 = concat(0x0, (((~(v6994) & ~(v6998)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7002)
  t169 = zext<?>(v7005)
  t170 = zext<?>(v7014)
  t171 = concat(0x0, ((v7035 == 1) ? 0x1 : 0x0))
  t172 = (v6866 & v7039)
  t173 = zext<?>(v7048)
  t174 = zext<?>(v7051)
  t175 = zext<?>(v7059)
  t176 = zext<?>(v7067)
  t177 = zext<?>(v7080)
  t178 = zext<?>(v7088)
  t179 = zext<?>(v7097)
  t180 = zext<?>(v7106)
  t181 = (v7098 << 0x2a)
  t182 = (v7041 | v7114)
  t183 = (v6464 >> 0x3f)
  t184 = zext<?>(v7144)
  t185 = concat(extract<63:8>(v7145), extract<7:0>(v7128))
  t186 = concat(extract<63:8>(v7154), (extract<7:0>(v7154) ^ extract<7:0>(v7128)))
  t187 = concat(extract<63:8>(v7145), (((~(v7170) & ~(v7174)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, (((v6962 == 1) ? 0x1 : 0x0) & v6938))
  t189 = concat(0x0, ((((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0) | (((v6962 == 1) ? 0x1 : 0x0) & v6938)))
  t190 = zext<?>(v7192)
  t191 = concat(0x0, ((v7206 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0) | (((v6962 == 1) ? 0x1 : 0x0) & v6938))))
  t193 = concat(0x0, ((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0) | (((v6962 == 1) ? 0x1 : 0x0) & v6938))) | (((~(v7170) & ~(v7174)) == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, (((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0) | (((v6962 == 1) ? 0x1 : 0x0) & v6938))) | (((~(v7170) & ~(v7174)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7154) ^ extract<7:0>(v7128))))
  t195 = (0x34268 + (v7239 + v7241))
  t196 = concat(extract<63:8>(v7241), (((~(v7233) & ~(v7237)) == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, (((v7035 == 1) ? 0x1 : 0x0) & v6808))
  t198 = concat(0x0, ((((~(v6994) & ~(v6998)) == 1) ? 0x1 : 0x0) | (((v7035 == 1) ? 0x1 : 0x0) & v6808)))
  t199 = zext<?>(v7322)
  t200 = zext<?>(v7331)
  t201 = concat(extract<63:8>(v7293), ((v7345 == 1) ? 0x1 : 0x0))
  t202 = concat(extract<63:8>(v7293), (((v7345 == 1) ? 0x1 : 0x0) & ((((~(v6994) & ~(v6998)) == 1) ? 0x1 : 0x0) | (((v7035 == 1) ? 0x1 : 0x0) & v6808))))
  t203 = concat(extract<63:8>(v7293), ((((v7345 == 1) ? 0x1 : 0x0) & ((((~(v6994) & ~(v6998)) == 1) ? 0x1 : 0x0) | (((v7035 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7233) & ~(v7237)) == 1) ? 0x1 : 0x0)))
  t204 = concat(extract<63:8>(v7293), (((((v7345 == 1) ? 0x1 : 0x0) & ((((~(v6994) & ~(v6998)) == 1) ? 0x1 : 0x0) | (((v7035 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7233) & ~(v7237)) == 1) ? 0x1 : 0x0)) ^ (((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0) | (((v6962 == 1) ? 0x1 : 0x0) & v6938))) | (((~(v7170) & ~(v7174)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7154) ^ extract<7:0>(v7128)))))
  t205 = zext<?>(v7371)
  t206 = (v7372 << 0x3f)
  t207 = ((extract<0:0>((v7121 >> 0x3f)) == 0) ? v7121 : (v7121 & (v7121 - 0x8000000000000000)))
  t208 = (v7382 - v6693)
  t209 = (v7384 + v7374)
  t210 = -(v6693)
  t211 = (v7442 - v7434)
  t212 = (v7495 - v7497)
  t213 = -(v7527)
  t214 = (v7521 - v7573)
  t215 = (v7600 - v4388)
  t216 = (v7610 + v7602)
  t217 = (v7620 * v7622)
  t218 = (v7612 * v7622)
  t219 = (v7654 * v7622)
  t220 = (v7622 | v7567)
  t221 = (v7827 * v7829)
  t222 = -(v7624)
  t223 = (v7908 * v7888)
  t224 = (v7953 - v7951)
  t225 = (v7951 + v7569)
  t226 = (v7955 - v7569)
  t227 = (v7971 - v7624)
  t228 = (v7963 + v7987)
  t229 = (v8005 - v7987)
  t230 = (v8072 + v7628)
  t231 = (v7646 - v8099)
  t232 = (v8109 + v8101)
  t233 = (v8131 + v8123)
  t234 = (v8153 + v8145)
  t235 = (v8175 + v8167)
  t236 = (v8197 + v8099)
  t237 = (v8245 + v8237)
  t238 = (v8247 + v7243)
  t239 = (v8429 * v8427)
  t240 = (v8435 >> 0x20)
  t241 = (v8444 >> 0x3c)
  t242 = (v8437 >> (zext<64>(extract<7:0>(v8446)) & 0x3f))
  t243 = (v8453 ^ v8431)
  t244 = (v8462 * v8427)
  t245 = (v8469 ^ v8423)
  t246 = (v8425 << 0x30)
  t247 = (v8480 | v8319)
  t248 = (v8494 * v8473)
  t249 = -(v8496)
  t250 = (v8512 * v8473)
  t251 = (v8518 ^ v8423)
  t252 = (v8520 ^ v8514)
  t253 = (v8534 * v8473)
  t254 = (v8540 - v8536)
  t255 = extract<63:56>(v2048)
  t256 = extract<55:48>(v2048)
  t257 = extract<47:40>(v2048)
  t258 = extract<39:32>(v2048)
  t259 = extract<31:24>(v2048)
  t260 = extract<23:16>(v2048)
  t261 = extract<15:8>(v2048)
  t262 = extract<63:56>(v2050)
  t263 = extract<55:48>(v2050)
  t264 = extract<47:40>(v2050)
  t265 = extract<39:32>(v2050)
  t266 = extract<31:24>(v2050)
  t267 = extract<23:16>(v2050)
  t268 = extract<15:8>(v2050)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2056)
  t284 = extract<55:48>(v2056)
  t285 = extract<47:40>(v2056)
  t286 = extract<39:32>(v2056)
  t287 = extract<31:24>(v2056)
  t288 = extract<23:16>(v2056)
  t289 = extract<15:8>(v2056)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2055)
  t305 = extract<55:48>(v2055)
  t306 = extract<47:40>(v2055)
  t307 = extract<39:32>(v2055)
  t308 = extract<31:24>(v2055)
  t309 = extract<23:16>(v2055)
  t310 = extract<15:8>(v2055)
  t311 = extract<63:56>(v2057)
  t312 = extract<55:48>(v2057)
  t313 = extract<47:40>(v2057)
  t314 = extract<39:32>(v2057)
  t315 = extract<31:24>(v2057)
  t316 = extract<23:16>(v2057)
  t317 = extract<15:8>(v2057)
  t318 = extract<63:56>(v2403)
  t319 = extract<55:48>(v2403)
  t320 = extract<47:40>(v2403)
  t321 = extract<39:32>(v2403)
  t322 = extract<31:24>(v2403)
  t323 = extract<23:16>(v2403)
  t324 = extract<15:8>(v2403)
  t325 = extract<63:56>(v2059)
  t326 = extract<55:48>(v2059)
  t327 = extract<47:40>(v2059)
  t328 = extract<39:32>(v2059)
  t329 = extract<31:24>(v2059)
  t330 = extract<23:16>(v2059)
  t331 = extract<15:8>(v2059)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v2794)
  t340 = extract<55:48>(v2794)
  t341 = extract<47:40>(v2794)
  t342 = extract<39:32>(v2794)
  t343 = extract<31:24>(v2794)
  t344 = extract<23:16>(v2794)
  t345 = extract<15:8>(v2794)
  t346 = extract<31:0>((v2800 + v2792))
  t347 = extract<31:0>(v2792)
  t348 = (v2818 & 0x1fffff)
  t349 = (v2815 & 0x1fffff)
  t350 = extract<31:0>(v2841)
  t351 = (v2848 & 0x1fffff)
  t352 = (v2821 - v2829)
  t353 = (extract<31:0>(v2861) + extract<31:0>(v2883))
  t354 = (extract<31:0>(v2841) + v2885)
  t355 = (v2894 & 0x1fffff)
  t356 = extract<63:56>(v2839)
  t357 = extract<55:48>(v2839)
  t358 = extract<47:40>(v2839)
  t359 = extract<39:32>(v2839)
  t360 = extract<31:24>(v2839)
  t361 = extract<23:16>(v2839)
  t362 = extract<15:8>(v2839)
  t363 = extract<31:0>(v2942)
  t364 = (v2949 & 0x1fffff)
  t365 = (v2851 - v2905)
  t366 = (v2885 & 0x1fffff)
  t367 = extract<31:0>(v3000)
  t368 = (v3002 & extract<31:0>(v2883))
  t369 = (v3005 | extract<31:0>(v2984))
  t370 = (v3013 + extract<31:0>(v2962))
  t371 = (extract<31:0>(v2942) + v3021)
  t372 = (extract<31:0>(v3066) ^ extract<31:0>(v3073))
  t373 = (v3030 & 0x1fffff)
  t374 = (v2952 - v3088)
  t375 = (v3021 & 0x1fffff)
  t376 = (((((v3127 == 1) ? 0x1 : 0x0) & ((((~(v2978) & ~(v2982)) == 1) ? 0x1 : 0x0) | (((v2998 == 1) ? 0x1 : 0x0) & (((~(v2877) & ~(v2881)) == 1) ? 0x1 : 0x0)))) | (((~(v3098) & ~(v3102)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3080))
  t377 = zext<?>(v3152)
  t378 = extract<63:56>(v3272)
  t379 = extract<55:48>(v3272)
  t380 = extract<47:40>(v3272)
  t381 = extract<39:32>(v3272)
  t382 = extract<31:24>(v3272)
  t383 = extract<23:16>(v3272)
  t384 = extract<15:8>(v3272)
  t385 = extract<63:56>(v3285)
  t386 = extract<55:48>(v3285)
  t387 = extract<47:40>(v3285)
  t388 = extract<39:32>(v3285)
  t389 = extract<31:24>(v3285)
  t390 = extract<23:16>(v3285)
  t391 = extract<15:8>(v3285)
  t392 = extract<63:56>(v3298)
  t393 = extract<55:48>(v3298)
  t394 = extract<47:40>(v3298)
  t395 = extract<39:32>(v3298)
  t396 = extract<31:24>(v3298)
  t397 = extract<23:16>(v3298)
  t398 = extract<15:8>(v3298)
  t399 = extract<63:56>(v3326)
  t400 = extract<55:48>(v3326)
  t401 = extract<47:40>(v3326)
  t402 = extract<39:32>(v3326)
  t403 = extract<31:24>(v3326)
  t404 = extract<23:16>(v3326)
  t405 = extract<15:8>(v3326)
  t406 = extract<63:56>(v3354)
  t407 = extract<55:48>(v3354)
  t408 = extract<47:40>(v3354)
  t409 = extract<39:32>(v3354)
  t410 = extract<31:24>(v3354)
  t411 = extract<23:16>(v3354)
  t412 = extract<15:8>(v3354)
  t413 = extract<63:56>(v3367)
  t414 = extract<55:48>(v3367)
  t415 = extract<47:40>(v3367)
  t416 = extract<39:32>(v3367)
  t417 = extract<31:24>(v3367)
  t418 = extract<23:16>(v3367)
  t419 = extract<15:8>(v3367)
  t420 = extract<63:56>(v3380)
  t421 = extract<55:48>(v3380)
  t422 = extract<47:40>(v3380)
  t423 = extract<39:32>(v3380)
  t424 = extract<31:24>(v3380)
  t425 = extract<23:16>(v3380)
  t426 = extract<15:8>(v3380)
  t427 = extract<63:56>(v3393)
  t428 = extract<55:48>(v3393)
  t429 = extract<47:40>(v3393)
  t430 = extract<39:32>(v3393)
  t431 = extract<31:24>(v3393)
  t432 = extract<23:16>(v3393)
  t433 = extract<15:8>(v3393)
  t434 = extract<63:56>(v4675)
  t435 = extract<55:48>(v4675)
  t436 = extract<47:40>(v4675)
  t437 = extract<39:32>(v4675)
  t438 = extract<31:24>(v4675)
  t439 = extract<23:16>(v4675)
  t440 = extract<15:8>(v4675)
  t441 = extract<63:56>(v4713)
  t442 = extract<55:48>(v4713)
  t443 = extract<47:40>(v4713)
  t444 = extract<39:32>(v4713)
  t445 = extract<31:24>(v4713)
  t446 = extract<23:16>(v4713)
  t447 = extract<15:8>(v4713)
  t448 = extract<63:56>(v4793)
  t449 = extract<55:48>(v4793)
  t450 = extract<47:40>(v4793)
  t451 = extract<39:32>(v4793)
  t452 = extract<31:24>(v4793)
  t453 = extract<23:16>(v4793)
  t454 = extract<15:8>(v4793)
  t455 = (extract<31:0>(v4869) & 0x1)
  t456 = extract<63:56>(v4872)
  t457 = extract<55:48>(v4872)
  t458 = extract<47:40>(v4872)
  t459 = extract<39:32>(v4872)
  t460 = extract<31:24>(v4871)
  t461 = extract<23:16>(v4871)
  t462 = extract<15:8>(v4871)
  t463 = extract<63:56>(v4943)
  t464 = extract<55:48>(v4943)
  t465 = extract<47:40>(v4943)
  t466 = extract<39:32>(v4943)
  t467 = extract<31:24>(v4943)
  t468 = extract<23:16>(v4943)
  t469 = extract<15:8>(v4943)
  t470 = extract<63:56>(v5872)
  t471 = extract<55:48>(v5872)
  t472 = extract<47:40>(v5872)
  t473 = extract<39:32>(v5872)
  t474 = extract<31:24>(v5872)
  t475 = extract<23:16>(v5872)
  t476 = extract<15:8>(v5872)
  t477 = extract<63:56>(v6151)
  t478 = extract<55:48>(v6151)
  t479 = extract<47:40>(v6151)
  t480 = extract<39:32>(v6151)
  t481 = extract<31:24>(v6151)
  t482 = extract<23:16>(v6151)
  t483 = extract<15:8>(v6151)
  t484 = ((v6196 == 0) ? 0x1 : 0x0)
  t485 = zext<?>(v6209)
  t486 = (v6210 & 0x1)
  t487 = extract<63:56>(v6443)
  t488 = extract<55:48>(v6443)
  t489 = extract<47:40>(v6443)
  t490 = extract<39:32>(v6443)
  t491 = extract<31:24>(v6443)
  t492 = extract<23:16>(v6443)
  t493 = extract<15:8>(v6443)
  t494 = extract<31:0>(v6505)
  t495 = extract<31:24>(v6505)
  t496 = extract<23:16>(v6505)
  t497 = extract<15:8>(v6505)
  t498 = (v6496 - v6489)
  t499 = (extract<31:0>(v6505) + zext<?>(v6551))
  t500 = extract<63:56>(v6505)
  t501 = extract<55:48>(v6505)
  t502 = extract<47:40>(v6505)
  t503 = extract<39:32>(v6505)
  t504 = (v6557 - (v6534 + zext<?>(v6588)))
  t505 = extract<31:0>(v6464)
  t506 = extract<63:56>(v6659)
  t507 = extract<55:48>(v6659)
  t508 = extract<47:40>(v6659)
  t509 = extract<39:32>(v6659)
  t510 = extract<31:24>(v6659)
  t511 = extract<23:16>(v6659)
  t512 = extract<15:8>(v6659)
  t513 = extract<63:56>(v6678)
  t514 = extract<55:48>(v6678)
  t515 = extract<47:40>(v6678)
  t516 = extract<39:32>(v6678)
  t517 = extract<31:24>(v6678)
  t518 = extract<23:16>(v6678)
  t519 = extract<15:8>(v6678)
  t520 = (v6644 & 0x1fffff)
  t521 = extract<31:0>(v6731)
  t522 = -(v6712)
  t523 = extract<31:0>(v6799)
  t524 = (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0)
  t525 = (v6756 + extract<31:0>(v6782))
  t526 = (v6828 - v6759)
  t527 = (v6839 - v6801)
  t528 = (v6828 & 0x1fffff)
  t529 = (v6848 & 0x1fffff)
  t530 = extract<31:0>(v6566)
  t531 = -(v6875)
  t532 = extract<31:0>(v6782)
  t533 = (extract<31:0>(v6731) + extract<31:0>(v6782))
  t534 = (v6941 & 0x1fffff)
  t535 = extract<31:0>(v6964)
  t536 = (v6966 & v6931)
  t537 = (v6969 | extract<31:0>(v6929))
  t538 = (v6883 - v6875)
  t539 = (v6759 + v7002)
  t540 = -(v7005)
  t541 = (v7014 & 0x1fffff)
  t542 = extract<31:0>(v7037)
  t543 = (v7048 & v7002)
  t544 = (v7051 | extract<31:0>(v7000))
  t545 = (v6893 + v6977)
  t546 = (v7067 & 0x1fffff)
  t547 = (v7067 - v6534)
  t548 = (v7088 - v7059)
  t549 = (0x1fffff & v7097)
  t550 = extract<31:0>(v7128)
  t551 = -(v7080)
  t552 = (v6977 + extract<31:0>(v6505))
  t553 = (v7192 & 0x1fffff)
  t554 = (v7106 - v7080)
  t555 = extract<63:56>(v7243)
  t556 = extract<55:48>(v7243)
  t557 = extract<47:40>(v7243)
  t558 = extract<39:32>(v7243)
  t559 = extract<31:24>(v7243)
  t560 = extract<23:16>(v7243)
  t561 = extract<15:8>(v7243)
  t562 = extract<63:56>(v7269)
  t563 = extract<55:48>(v7269)
  t564 = extract<47:40>(v7269)
  t565 = extract<39:32>(v7269)
  t566 = extract<31:24>(v7269)
  t567 = extract<23:16>(v7269)
  t568 = extract<15:8>(v7269)
  t569 = extract<63:56>(v6310)
  t570 = extract<55:48>(v6310)
  t571 = extract<47:40>(v6310)
  t572 = extract<39:32>(v6310)
  t573 = extract<31:24>(v6310)
  t574 = extract<23:16>(v6310)
  t575 = extract<15:8>(v6310)
  t576 = extract<63:56>(v7293)
  t577 = extract<55:48>(v7293)
  t578 = extract<47:40>(v7293)
  t579 = extract<39:32>(v7293)
  t580 = extract<31:24>(v7293)
  t581 = extract<23:16>(v7293)
  t582 = extract<15:8>(v7293)
  t583 = (v7059 + v6534)
  t584 = -(v7322)
  t585 = (v7331 & 0x1fffff)
  t586 = (((((v7345 == 1) ? 0x1 : 0x0) & ((((~(v6994) & ~(v6998)) == 1) ? 0x1 : 0x0) | (((v7035 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7233) & ~(v7237)) == 1) ? 0x1 : 0x0)) ^ (((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0) | (((v6962 == 1) ? 0x1 : 0x0) & v6938))) | (((~(v7170) & ~(v7174)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7154) ^ extract<7:0>(v7128))))
  t587 = zext<?>(v7370)
  t588 = extract<63:56>(v7476)
  t589 = extract<55:48>(v7476)
  t590 = extract<47:40>(v7476)
  t591 = extract<39:32>(v7476)
  t592 = extract<31:24>(v7476)
  t593 = extract<23:16>(v7476)
  t594 = extract<15:8>(v7476)
  t595 = extract<63:56>(v7527)
  t596 = extract<55:48>(v7527)
  t597 = extract<47:40>(v7527)
  t598 = extract<39:32>(v7527)
  t599 = extract<31:24>(v7527)
  t600 = extract<23:16>(v7527)
  t601 = extract<15:8>(v7527)
  t602 = extract<63:56>(v7548)
  t603 = extract<55:48>(v7548)
  t604 = extract<47:40>(v7548)
  t605 = extract<39:32>(v7548)
  t606 = extract<31:24>(v7548)
  t607 = extract<23:16>(v7548)
  t608 = extract<15:8>(v7548)
  t609 = extract<63:56>(v7581)
  t610 = extract<55:48>(v7581)
  t611 = extract<47:40>(v7581)
  t612 = extract<39:32>(v7581)
  t613 = extract<31:24>(v7581)
  t614 = extract<23:16>(v7581)
  t615 = extract<15:8>(v7581)
  t616 = extract<63:56>(v7662)
  t617 = extract<55:48>(v7662)
  t618 = extract<47:40>(v7662)
  t619 = extract<39:32>(v7662)
  t620 = extract<31:24>(v7662)
  t621 = extract<23:16>(v7662)
  t622 = extract<15:8>(v7662)
  t623 = extract<63:56>(v7841)
  t624 = extract<55:48>(v7841)
  t625 = extract<47:40>(v7841)
  t626 = extract<39:32>(v7841)
  t627 = extract<31:24>(v7841)
  t628 = extract<23:16>(v7841)
  t629 = extract<15:8>(v7841)
  t630 = extract<63:56>(v7932)
  t631 = extract<55:48>(v7932)
  t632 = extract<47:40>(v7932)
  t633 = extract<39:32>(v7932)
  t634 = extract<31:24>(v7932)
  t635 = extract<23:16>(v7932)
  t636 = extract<15:8>(v7932)
  t637 = extract<63:56>(v8041)
  t638 = extract<55:48>(v8041)
  t639 = extract<47:40>(v8041)
  t640 = extract<39:32>(v8041)
  t641 = extract<31:24>(v8041)
  t642 = extract<23:16>(v8041)
  t643 = extract<15:8>(v8041)
  t644 = extract<63:56>(v8080)
  t645 = extract<55:48>(v8080)
  t646 = extract<47:40>(v8080)
  t647 = extract<39:32>(v8080)
  t648 = extract<31:24>(v8080)
  t649 = extract<23:16>(v8080)
  t650 = extract<15:8>(v8080)
  t651 = extract<63:56>(v8301)
  t652 = extract<55:48>(v8301)
  t653 = extract<47:40>(v8301)
  t654 = extract<39:32>(v8301)
  t655 = extract<31:24>(v8301)
  t656 = extract<23:16>(v8301)
  t657 = extract<15:8>(v8301)
  t658 = extract<63:56>(v8309)
  t659 = extract<55:48>(v8309)
  t660 = extract<47:40>(v8309)
  t661 = extract<39:32>(v8309)
  t662 = extract<31:24>(v8309)
  t663 = extract<23:16>(v8309)
  t664 = extract<15:8>(v8309)
  t665 = extract<63:56>(v8341)
  t666 = extract<55:48>(v8341)
  t667 = extract<47:40>(v8341)
  t668 = extract<39:32>(v8341)
  t669 = extract<31:24>(v8341)
  t670 = extract<23:16>(v8341)
  t671 = extract<15:8>(v8341)
  t672 = extract<63:56>(v8339)
  t673 = extract<55:48>(v8339)
  t674 = extract<47:40>(v8339)
  t675 = extract<39:32>(v8339)
  t676 = extract<31:24>(v8339)
  t677 = extract<23:16>(v8339)
  t678 = extract<15:8>(v8339)
  t679 = extract<7:0>(v8487)
  t680 = (0x2 * extract<7:0>(v8487))
  t681 = (0x3 * extract<7:0>(v8487))
  t682 = (0x4 * extract<7:0>(v8487))
  t683 = (0x5 * extract<7:0>(v8487))
  t684 = (0x6 * extract<7:0>(v8487))
  t685 = (0x7 * extract<7:0>(v8487))
  t686 = (0x8 * extract<7:0>(v8487))
  t687 = (0x9 * extract<7:0>(v8487))
  t688 = (0xa * extract<7:0>(v8487))
  t689 = (0xb * extract<7:0>(v8487))
  t690 = (0xc * extract<7:0>(v8487))
  t691 = (0xd * extract<7:0>(v8487))
  t692 = (0xe * extract<7:0>(v8487))
  t693 = (0xf * extract<7:0>(v8487))
  t694 = (0x10 * extract<7:0>(v8487))
  t695 = (0x11 * extract<7:0>(v8487))
  t696 = (0x12 * extract<7:0>(v8487))
  t697 = (0x13 * extract<7:0>(v8487))
  t698 = (0x14 * extract<7:0>(v8487))
  t699 = (0x15 * extract<7:0>(v8487))
  t700 = (0x16 * extract<7:0>(v8487))
  t701 = (0x17 * extract<7:0>(v8487))
  t702 = (0x18 * extract<7:0>(v8487))
  t703 = (0x19 * extract<7:0>(v8487))
  t704 = (0x1a * extract<7:0>(v8487))
  t705 = (0x1b * extract<7:0>(v8487))
  t706 = (0x1c * extract<7:0>(v8487))
  t707 = (0x1d * extract<7:0>(v8487))
  t708 = (0x1e * extract<7:0>(v8487))
  t709 = (0x1f * extract<7:0>(v8487))
  t710 = (0x20 * extract<7:0>(v8487))
  t711 = (0x21 * extract<7:0>(v8487))
  t712 = (0x22 * extract<7:0>(v8487))
  t713 = (0x23 * extract<7:0>(v8487))
  t714 = (0x24 * extract<7:0>(v8487))
  t715 = (0x25 * extract<7:0>(v8487))
  t716 = (0x26 * extract<7:0>(v8487))
  t717 = (0x27 * extract<7:0>(v8487))
  t718 = (0x28 * extract<7:0>(v8487))
  t719 = (0x29 * extract<7:0>(v8487))
  t720 = (0x2a * extract<7:0>(v8487))
  t721 = (0x2b * extract<7:0>(v8487))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14162b673: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fb8d3e: mov rbp, rsp
    rbp = v2770;

    // 0x140fb8d48: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fb8d4d: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x140fb8d65: imul rax, r15
    rax = t1;

    // 0x140fb8d70: lea esi, [rax + rcx]
    rsi = t2;

    // 0x140fb8d73: mov edx, ecx
    rdx = t3;

    // 0x140fb8d75: and edx, r14d
    rdx = t4;

    // 0x140fb8d78: and esi, r14d
    rsi = t5;

    // 0x140fb8d7b: mov rdi, rcx
    rdi = v2792;

    // 0x140fb8d7e: mov r11, rcx
    r11 = v2792;

    // 0x140fb8d81: shr rdi, 0x15
    rdi = t6;

    // 0x140fb8d85: mov ebx, edi
    rbx = t7;

    // 0x140fb8d87: and ebx, r14d
    rbx = t8;

    // 0x140fb8d8a: mov r9, rax
    r9 = v2800;

    // 0x140fb8d8d: shr r9, 0x15
    r9 = t9;

    // 0x140fb8d95: seta cl
    rcx = t10;

    // 0x140fb8d98: add r9d, ecx
    r9 = t11;

    // 0x140fb8d9b: add edi, r9d
    rdi = t12;

    // 0x140fb8d9e: mov r8d, edi
    r8 = t12;

    // 0x140fb8da1: and r8d, r14d
    r8 = t13;

    // 0x140fb8da4: shl rdi, 0x15
    rdi = t14;

    // 0x140fb8da8: or rsi, rdi
    rsi = t15;

    // 0x140fb8dab: mov r10, r11
    r10 = v2839;

    // 0x140fb8dae: mov r13, r11
    r13 = v2839;

    // 0x140fb8db5: shr r10, 0x2a
    r10 = t16;

    // 0x140fb8db9: mov edi, r10d
    rdi = t17;

    // 0x140fb8dbc: and edi, r14d
    rdi = t18;

    // 0x140fb8dbf: mov r11, rax
    r11 = v2800;

    // 0x140fb8dc2: shr r11, 0x2a
    r11 = t19;

    // 0x140fb8dcb: seta dl
    rdx = t20;

    // 0x140fb8dd8: sete r8b
    r8 = t21;

    // 0x140fb8ddc: mov r9d, r8d
    r9 = t22;

    // 0x140fb8ddf: and r9d, ecx
    r9 = t23;

    // 0x140fb8de2: or r9d, edx
    r9 = t24;

    // 0x140fb8de5: add r9d, r11d
    r9 = t25;

    // 0x140fb8de8: add r10d, r9d
    r10 = t26;

    // 0x140fb8deb: mov ebx, r10d
    rbx = t26;

    // 0x140fb8dee: shl r10, 0x2a
    r10 = t27;

    // 0x140fb8dfc: and rsi, r11
    rsi = t28;

    // 0x140fb8dff: or rsi, r10
    rsi = t29;

    // 0x140fb8e02: mov r10, r13
    r10 = v2929;

    // 0x140fb8e05: shr r10, 0x3f
    r10 = t30;

    // 0x140fb8e09: shr rax, 0x3f
    rax = t31;

    // 0x140fb8e0d: xor r10d, eax
    r10 = t32;

    // 0x140fb8e10: and ebx, r14d
    rbx = t33;

    // 0x140fb8e15: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140fb8e1d: seta al
    rax = t34;

    // 0x140fb8e20: and r8b, cl
    r8 = t35;

    // 0x140fb8e23: or dl, r8b
    rdx = t36;

    // 0x140fb8e2d: sete cl
    rcx = t37;

    // 0x140fb8e30: and cl, dl
    rcx = t38;

    // 0x140fb8e32: or cl, al
    rcx = t39;

    // 0x140fb8e34: xor cl, r10b
    rcx = t40;

    // 0x140fb8e37: movzx eax, cl
    rax = t41;

    // 0x140fb8e3a: shl rax, 0x3f
    rax = t42;

    // 0x140fb8e3e: btr rsi, 0x3f
    rsi = t43;

    // 0x140fb8e43: or rsi, rax
    rsi = t44;

    // 0x140fb8e58: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140fb8e93: mov rdi, r14
    rdi = v3245;

    // 0x140fb8e96: sub rdi, rsi
    rdi = t45;

    // 0x140fb8e99: imul rdi, rcx
    rdi = v3249;

    // 0x140fb8ea4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140fb8ead: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140fb8eb6: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140fb8ec5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140fb8ecd: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140fb8edc: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140fb8ee8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140fb8ef4: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x140fb8efc: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140fb8f0b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140fb8f1a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140fb8f26: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140fb8f6f: mov rdi, r9
    rdi = v3313;

    // 0x140fb8f85: imul r9, r12
    r9 = v3481;

    // 0x140fb8fb6: imul r10, r15
    r10 = t46;

    // 0x140fb8fba: sub r8, r9
    r8 = t47;

    // 0x140fb8fbd: add r8, r10
    r8 = t48;

    // 0x140fb8fc4: add r9, r11
    r9 = v3528;

    // 0x140fb8fc7: sub r8, r11
    r8 = v3550;

    // 0x140fb8fca: mov rsi, rdx
    rsi = v3190;

    // 0x140fb9003: imul rax, r12
    rax = v3625;

    // 0x140fb9082: imul r11, r12
    r11 = v3756;

    // 0x140fb90b0: add r14, rdi
    r14 = v3820;

    // 0x140fb90b7: sub r10, rdi
    r10 = v3828;

    // 0x140fb90c7: mov r15, rcx
    r15 = v3869;

    // 0x140fb90db: sub r9, rcx
    r9 = v3680;

    // 0x140fb90eb: add rax, rcx
    rax = v3688;

    // 0x140fb90f2: add rax, rdi
    rax = v3911;

    // 0x140fb9126: imul rcx, r12
    rcx = v3970;

    // 0x140fb915e: sub r9, r8
    r9 = v4030;

    // 0x140fb9175: add rcx, r8
    rcx = v4056;

    // 0x140fb9185: mov r11, rax
    r11 = v4074;

    // 0x140fb91a5: mov r10, rdx
    r10 = v4088;

    // 0x140fb91a8: xor r10, r9
    r10 = v4092;

    // 0x140fb91af: mov rcx, r10
    rcx = v4103;

    // 0x140fb91b6: mov r8, r10
    r8 = v4103;

    // 0x140fb91c8: add r11, rdi
    r11 = v4082;

    // 0x140fb91e3: mov r9, rdx
    r9 = v4088;

    // 0x140fb91e6: xor r9, rdi
    r9 = v4177;

    // 0x140fb91ed: mov rcx, r9
    rcx = v4188;

    // 0x140fb91f4: mov rax, r9
    rax = v4188;

    // 0x140fb9208: mov r11, rdx
    r11 = v4088;

    // 0x140fb920b: xor r11, r10
    r11 = v4217;

    // 0x140fb9212: mov rcx, r11
    rcx = v4228;

    // 0x140fb9219: mov r14, r11
    r14 = v4228;

    // 0x140fb9252: mov r9, rdx
    r9 = v4088;

    // 0x140fb9255: xor r9, rdi
    r9 = v4295;

    // 0x140fb925c: mov rcx, r9
    rcx = v4317;

    // 0x140fb9263: mov r11, r9
    r11 = v4317;

    // 0x140fb92b7: xor rdx, r10
    rdx = v4432;

    // 0x140fb92be: mov rcx, rdx
    rcx = v4441;

    // 0x140fb92c5: mov r14, rdx
    r14 = v4441;

    // 0x140fb92f1: mov rdx, rax
    rdx = v4502;

    // 0x140fb9305: mov r15, qword ptr [rbp - 0x38]
    r15 = v2839;

    // 0x140fb9309: mov r9, r15
    r9 = v4524;

    // 0x140fb930c: xor r9, r10
    r9 = t49;

    // 0x140fb930f: imul r9, r10
    r9 = t50;

    // 0x140fb9313: mov rcx, r9
    rcx = v4535;

    // 0x140fb9316: shr rcx, 0x3c
    rcx = t51;

    // 0x140fb931a: mov r8, r9
    r8 = v4535;

    // 0x140fb931d: shr r8, 0x20
    r8 = t52;

    // 0x140fb9321: shr r8, cl
    r8 = t53;

    // 0x140fb9324: xor r8, r9
    r8 = t54;

    // 0x140fb9331: mov r14, r15
    r14 = v4524;

    // 0x140fb9334: xor r14, r11
    r14 = t55;

    // 0x140fb9337: imul r14, r11
    r14 = t56;

    // 0x140fb933b: mov rcx, r14
    rcx = v4582;

    // 0x140fb933e: shr rcx, 0x3c
    rcx = t57;

    // 0x140fb9342: mov r9, r14
    r9 = v4582;

    // 0x140fb9345: shr r9, 0x20
    r9 = t58;

    // 0x140fb9349: shr r9, cl
    r9 = t59;

    // 0x140fb934c: imul r8, r10
    r8 = t60;

    // 0x140fb9350: xor r9, r14
    r9 = t61;

    // 0x140fb9353: imul r9, r11
    r9 = t62;

    // 0x140fb9357: xor r8, r9
    r8 = t63;

    // 0x140fb9364: mov r11, r15
    r11 = v4524;

    // 0x140fb9367: xor r11, r10
    r11 = t64;

    // 0x140fb936a: imul r11, r10
    r11 = t65;

    // 0x140fb936e: mov rcx, r11
    rcx = v4644;

    // 0x140fb9371: shr rcx, 0x3c
    rcx = t66;

    // 0x140fb9375: mov r14, r11
    r14 = v4644;

    // 0x140fb9378: shr r14, 0x20
    r14 = t67;

    // 0x140fb937c: shr r14, cl
    r14 = t68;

    // 0x140fb9389: xor rax, r8
    rax = t69;

    // 0x140fb9390: xor r14, r11
    r14 = t70;

    // 0x140fb9393: imul r14, r10
    r14 = t71;

    // 0x140fb9397: xor r14, r9
    r14 = t72;

    // 0x140fb93a4: xor rcx, r14
    rcx = t73;

    // 0x140fb93a7: mov rsi, rcx
    rsi = v4713;

    // 0x140fb93b8: mov r10, r15
    r10 = v4524;

    // 0x140fb93bb: xor r10, r8
    r10 = t74;

    // 0x140fb93be: imul r10, r8
    r10 = t75;

    // 0x140fb93c2: mov rcx, r10
    rcx = v4744;

    // 0x140fb93c5: shr rcx, 0x3c
    rcx = t76;

    // 0x140fb93c9: mov r11, r10
    r11 = v4744;

    // 0x140fb93cc: shr r11, 0x20
    r11 = t77;

    // 0x140fb93d0: shr r11, cl
    r11 = t78;

    // 0x140fb93d3: xor r11, r10
    r11 = t79;

    // 0x140fb93d6: imul r11, r8
    r11 = t80;

    // 0x140fb93da: xor r11, r9
    r11 = t81;

    // 0x140fb93e7: xor rcx, r11
    rcx = t82;

    // 0x140fb93ea: mov r8, rcx
    r8 = v4793;

    // 0x140fb940b: sub r11, rdi
    r11 = v4837;

    // 0x140fb940e: imul r11, rcx
    r11 = v4839;

    // 0x140fb9412: mov rcx, rsi
    rcx = v4720;

    // 0x140fb9415: or rcx, rax
    rcx = t83;

    // 0x140fb9418: or rcx, r8
    rcx = t84;

    // 0x140fb9420: sete cl
    rcx = t85;

    // 0x140fb9423: and ecx, r12d
    rcx = t86;

    // 0x140fb9426: mov rdx, rcx
    rdx = v4872;

    // 0x140fb943a: mov r10, r15
    r10 = v4524;

    // 0x140fb943d: xor r10, rsi
    r10 = t87;

    // 0x140fb9440: imul r10, rsi
    r10 = t88;

    // 0x140fb9444: mov rcx, r10
    rcx = v4903;

    // 0x140fb9447: shr rcx, 0x3c
    rcx = t89;

    // 0x140fb944b: mov rax, r10
    rax = v4903;

    // 0x140fb944e: shr rax, 0x20
    rax = t90;

    // 0x140fb9452: shr rax, cl
    rax = t91;

    // 0x140fb9455: xor rax, r10
    rax = t92;

    // 0x140fb9458: imul rax, rsi
    rax = t93;

    // 0x140fb945c: xor rax, r9
    rax = t94;

    // 0x140fb9466: add r11, rdi
    r11 = v4847;

    // 0x140fb9469: mov rcx, rax
    rcx = v4943;

    // 0x140fb946c: sub rcx, r11
    rcx = t95;

    // 0x140fb9479: add r9, rcx
    r9 = t96;

    // 0x140fb9486: mov r12, qword ptr [rbp - 0x68]
    r12 = v3584;

    // 0x140fb948a: mov r10, r12
    r10 = v4991;

    // 0x140fb948d: xor r10, rsi
    r10 = v4989;

    // 0x140fb9494: mov rcx, r10
    rcx = v5002;

    // 0x140fb949b: mov rdi, r10
    rdi = v5002;

    // 0x140fb94a5: imul r9, rdx
    r9 = t97;

    // 0x140fb94a9: add r9, r11
    r9 = t98;

    // 0x140fb94bd: mov r11, r12
    r11 = v4991;

    // 0x140fb94c0: xor r11, r10
    r11 = v5054;

    // 0x140fb94c7: mov rcx, r11
    rcx = v5065;

    // 0x140fb94ce: mov rsi, r11
    rsi = v5065;

    // 0x140fb94ec: mov r11, r12
    r11 = v4991;

    // 0x140fb94ef: xor r11, r10
    r11 = v5112;

    // 0x140fb94f6: mov rcx, r11
    rcx = v5123;

    // 0x140fb94fd: mov r14, r11
    r14 = v5123;

    // 0x140fb953b: sub rsi, r9
    rsi = t99;

    // 0x140fb9561: mov r11, r12
    r11 = v4991;

    // 0x140fb9564: xor r11, rax
    r11 = v5240;

    // 0x140fb956b: mov rcx, r11
    rcx = v5251;

    // 0x140fb9572: mov r14, r11
    r14 = v5251;

    // 0x140fb95ae: mov r10, r12
    r10 = v4991;

    // 0x140fb95b1: xor r10, rax
    r10 = v5321;

    // 0x140fb95b8: mov rcx, r10
    rcx = v5332;

    // 0x140fb95bf: mov r11, r10
    r11 = v5332;

    // 0x140fb95d3: sub r11, r9
    r11 = t100;

    // 0x140fb95d6: sub r11, rsi
    r11 = v5379;

    // 0x140fb95e3: add rax, r11
    rax = t101;

    // 0x140fb95f0: mov rdi, r12
    rdi = v4991;

    // 0x140fb95f3: xor rdi, r11
    rdi = v5405;

    // 0x140fb95fa: mov rcx, rdi
    rcx = v5416;

    // 0x140fb9601: mov r10, rdi
    r10 = v5416;

    // 0x140fb9608: shr r10, cl
    r10 = v5431;

    // 0x140fb9618: mov r15, r12
    r15 = v4991;

    // 0x140fb961b: xor r15, r14
    r15 = v5452;

    // 0x140fb9622: mov rcx, r15
    rcx = v5463;

    // 0x140fb9629: mov rdi, r15
    rdi = v5463;

    // 0x140fb964b: mov r14, r12
    r14 = v4991;

    // 0x140fb964e: xor r14, r11
    r14 = v5514;

    // 0x140fb9655: mov rcx, r14
    rcx = v5525;

    // 0x140fb965c: mov r15, r14
    r15 = v5525;

    // 0x140fb9695: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3578;

    // 0x140fb96a3: add r13, r9
    r13 = v5035;

    // 0x140fb96b0: sub r11, r13
    r11 = t102;

    // 0x140fb96d3: mov r14, r12
    r14 = v4991;

    // 0x140fb96d6: xor r14, rdx
    r14 = v5669;

    // 0x140fb96dd: mov rcx, r14
    rcx = v5680;

    // 0x140fb96e4: mov r15, r14
    r15 = v5680;

    // 0x140fb9713: mov r15, rdx
    r15 = v5743;

    // 0x140fb9720: mov r10, r12
    r10 = v4991;

    // 0x140fb9723: xor r10, rdx
    r10 = v5752;

    // 0x140fb972a: mov rcx, r10
    rcx = v5763;

    // 0x140fb9731: mov r14, r10
    r14 = v5763;

    // 0x140fb9745: sub r14, r9
    r14 = t103;

    // 0x140fb9748: sub r14, rsi
    r14 = v5810;

    // 0x140fb974b: sub r14, rax
    r14 = v5818;

    // 0x140fb974e: sub r14, r11
    r14 = v5826;

    // 0x140fb975b: add rax, r14
    rax = t104;

    // 0x140fb975e: add r13, qword ptr [rbp - 0xd8]
    r13 = t105;

    // 0x140fb9765: add r13, r11
    r13 = v5852;

    // 0x140fb976c: add r13, rax
    r13 = v5860;

    // 0x140fb9776: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2794;

    // 0x140fb977d: mov r10, qword ptr [rbp - 0x78]
    r10 = v3272;

    // 0x140fb9781: sub r10, rdx
    r10 = t106;

    // 0x140fb9784: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4502;

    // 0x140fb9797: mov rax, r12
    rax = v4991;

    // 0x140fb979d: add rdx, rdi
    rdx = v5891;

    // 0x140fb97a0: sub rax, rdx
    rax = t107;

    // 0x140fb97a3: mov r9, qword ptr [rbp - 0x98]
    r9 = v4819;

    // 0x140fb97aa: imul rax, r9
    rax = v5943;

    // 0x140fb97ae: add rdi, rax
    rdi = v5953;

    // 0x140fb97b9: mov rsi, r12
    rsi = v4991;

    // 0x140fb97bf: sub r10, rdi
    r10 = t108;

    // 0x140fb97c2: sub rsi, rdx
    rsi = t107;

    // 0x140fb97d2: mov rdi, r14
    rdi = v6009;

    // 0x140fb97d5: sub rdi, rdx
    rdi = t109;

    // 0x140fb97d8: lea rcx, [rdx + rax]
    rcx = t110;

    // 0x140fb97dc: sub rsi, rax
    rsi = t111;

    // 0x140fb97df: sub rdi, rax
    rdi = t112;

    // 0x140fb97e2: mov rax, r10
    rax = v5991;

    // 0x140fb97e5: mov r11, qword ptr [rbp - 0x90]
    r11 = v4872;

    // 0x140fb97ec: imul rax, r11
    rax = t113;

    // 0x140fb97f0: or r8, qword ptr [rbp - 0xa8]
    r8 = v5207;

    // 0x140fb97f7: sub rsi, rax
    rsi = t114;

    // 0x140fb97fe: mov r13, r8
    r13 = v6052;

    // 0x140fb9801: sub rdi, rax
    rdi = t115;

    // 0x140fb9804: add rax, rsi
    rax = v6048;

    // 0x140fb9807: sub rdi, rsi
    rdi = v6073;

    // 0x140fb980a: add rcx, rax
    rcx = t116;

    // 0x140fb980d: mov rdx, r10
    rdx = v5991;

    // 0x140fb9810: sub rdx, rax
    rdx = t117;

    // 0x140fb981d: add rdi, rax
    rdi = t118;

    // 0x140fb9820: mov r8, qword ptr [rbp - 0x70]
    r8 = v5636;

    // 0x140fb9828: add rcx, rdi
    rcx = v6097;

    // 0x140fb982b: sub rdx, rdi
    rdx = v6107;

    // 0x140fb9832: add rdx, rcx
    rdx = v6131;

    // 0x140fb9839: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4793;

    // 0x140fb983d: or rcx, qword ptr [rbp - 0x48]
    rcx = t119;

    // 0x140fb9841: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3285;

    // 0x140fb9845: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3380;

    // 0x140fb9849: sub rdi, rdx
    rdi = t120;

    // 0x140fb984c: or rcx, qword ptr [rbp - 0x50]
    rcx = t121;

    // 0x140fb9850: setne cl
    rcx = t122;

    // 0x140fb9857: or cl, sil
    rcx = t122;

    // 0x140fb985a: movzx ecx, cl
    rcx = t123;

    // 0x140fb985d: and ecx, r9d
    rcx = t124;

    // 0x140fb9867: or rcx, r13
    rcx = v6214;

    // 0x140fb986a: imul rcx, rdi
    rcx = t125;

    // 0x140fb986e: sub r14, rdx
    r14 = t126;

    // 0x140fb9871: sub r14, rcx
    r14 = t127;

    // 0x140fb9874: add r14, rax
    r14 = t128;

    // 0x140fb987b: add r14, rcx
    r14 = v6239;

    // 0x140fb987e: add rdx, r14
    rdx = t129;

    // 0x140fb9881: neg r14
    r14 = t130;

    // 0x140fb988c: add r14, rdx
    r14 = v6279;

    // 0x140fb9896: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3298;

    // 0x140fb989d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3339;

    // 0x140fb98a1: sub rsi, rcx
    rsi = v6329;

    // 0x140fb98aa: or rdx, r11
    rdx = v6046;

    // 0x140fb98ad: mov rax, rdx
    rax = v6350;

    // 0x140fb98b0: mov rdi, rdx
    rdi = v6350;

    // 0x140fb98b3: imul rax, rsi
    rax = t131;

    // 0x140fb98b7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3406;

    // 0x140fb98bb: sub rdx, rcx
    rdx = v6365;

    // 0x140fb98be: sub rdx, rax
    rdx = t132;

    // 0x140fb98c1: sub rsi, rax
    rsi = t133;

    // 0x140fb98c4: add rax, rcx
    rax = v6361;

    // 0x140fb98cb: add rax, rdx
    rax = v6391;

    // 0x140fb98ce: sub rsi, rdx
    rsi = v6383;

    // 0x140fb98d1: mov rcx, r15
    rcx = v5750;

    // 0x140fb98d4: or rcx, r8
    rcx = v6125;

    // 0x140fb98df: add rsi, rax
    rsi = v6403;

    // 0x140fb98e6: mov rcx, r12
    rcx = v4991;

    // 0x140fb98e9: mov r13, qword ptr [rbp - 0x110]
    r13 = v3367;

    // 0x140fb98f0: or rcx, r13
    rcx = v6464;

    // 0x140fb98f3: lea rax, [r12 + r13]
    rax = v6464;

    // 0x140fb98f7: mov rdx, rax
    rdx = v6473;

    // 0x140fb98fd: mov rcx, r13
    rcx = v6464;

    // 0x140fb990a: and rcx, rbx
    rcx = t134;

    // 0x140fb990d: and rdx, rbx
    rdx = t135;

    // 0x140fb9910: mov r9, r13
    r9 = v6464;

    // 0x140fb9913: shr r9, 0x2a
    r9 = t136;

    // 0x140fb9917: mov r8, r12
    r8 = v4991;

    // 0x140fb9925: or esi, r9d
    rsi = t137;

    // 0x140fb992e: adc r8d, r9d
    r8 = t138;

    // 0x140fb9931: mov r11, r9
    r11 = v6505;

    // 0x140fb993e: sbb r8d, esi
    r8 = t139;

    // 0x140fb9941: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3840;

    // 0x140fb9945: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4373;

    // 0x140fb9951: shl r8, 0x2a
    r8 = t140;

    // 0x140fb9955: or r8, rax
    r8 = v6620;

    // 0x140fb995b: or eax, r13d
    rax = t141;

    // 0x140fb995e: lea edx, [r12 + r13]
    rdx = t142;

    // 0x140fb9962: mov ecx, edx
    rcx = t142;

    // 0x140fb9966: mov rax, qword ptr [rbp - 0x28]
    rax = v3326;

    // 0x140fb996a: sub rax, r8
    rax = t143;

    // 0x140fb9971: imul rdi, rax
    rdi = t144;

    // 0x140fb9979: add r8, rdi
    r8 = t145;

    // 0x140fb9986: and ecx, eax
    rcx = t146;

    // 0x140fb998f: mov rsi, r13
    rsi = v6464;

    // 0x140fb9992: shr rsi, 0x15
    rsi = t147;

    // 0x140fb9996: mov rax, r12
    rax = v4991;

    // 0x140fb99a3: lea r10d, [rax + rsi]
    r10 = t148;

    // 0x140fb99a7: or eax, esi
    rax = t149;

    // 0x140fb99ad: seta bl
    rbx = t150;

    // 0x140fb99b4: seta dil
    rdi = t151;

    // 0x140fb99b8: mov r12d, edi
    r12 = t152;

    // 0x140fb99c8: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3923;

    // 0x140fb99cf: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4147;

    // 0x140fb99da: add r10d, ebx
    r10 = t153;

    // 0x140fb99dd: mov r9d, r10d
    r9 = t153;

    // 0x140fb99e0: sub r10d, eax
    r10 = t154;

    // 0x140fb99e3: sub r10d, r12d
    r10 = t155;

    // 0x140fb99e6: mov edi, r10d
    rdi = t155;

    // 0x140fb99e9: shl r10, 0x15
    r10 = t156;

    // 0x140fb99ed: or rdx, r10
    rdx = v6859;

    // 0x140fb99f6: and r9d, r12d
    r9 = t157;

    // 0x140fb99f9: and edi, r12d
    rdi = t158;

    // 0x140fb99fc: mov r10, qword ptr [rbp - 0x10]
    r10 = v6514;

    // 0x140fb9a00: lea ecx, [r10 + r11]
    rcx = t159;

    // 0x140fb9a11: seta r11b
    r11 = t160;

    // 0x140fb9a15: mov r10d, ebx
    r10 = t161;

    // 0x140fb9a1b: add esi, ebx
    rsi = t162;

    // 0x140fb9a25: sete bl
    rbx = t163;

    // 0x140fb9a28: mov esi, ebx
    rsi = t164;

    // 0x140fb9a2a: and esi, r10d
    rsi = t165;

    // 0x140fb9a2d: or esi, r11d
    rsi = t166;

    // 0x140fb9a36: seta r12b
    r12 = t167;

    // 0x140fb9a3a: mov edi, dword ptr [rbp - 4]
    rdi = t168;

    // 0x140fb9a3d: add eax, edi
    rax = t169;

    // 0x140fb9a3f: neg eax
    rax = t170;

    // 0x140fb9a49: sete r10b
    r10 = t171;

    // 0x140fb9a57: and rdx, rax
    rdx = t172;

    // 0x140fb9a5a: mov r9d, r10d
    r9 = t173;

    // 0x140fb9a5d: and r9d, edi
    r9 = t174;

    // 0x140fb9a60: or r9d, r12d
    r9 = t175;

    // 0x140fb9a63: add ecx, esi
    rcx = t176;

    // 0x140fb9a65: mov edi, ecx
    rdi = t176;

    // 0x140fb9a6d: and edi, r15d
    rdi = t177;

    // 0x140fb9a70: sub ecx, dword ptr [rbp - 0x30]
    rcx = t178;

    // 0x140fb9a73: sub ecx, r9d
    rcx = t179;

    // 0x140fb9a76: and r15d, ecx
    r15 = t180;

    // 0x140fb9a79: shl rcx, 0x2a
    rcx = t181;

    // 0x140fb9a7d: or rdx, rcx
    rdx = t182;

    // 0x140fb9a80: shr r13, 0x3f
    r13 = t183;

    // 0x140fb9a84: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3584;

    // 0x140fb9a8c: mov eax, r13d
    rax = t184;

    // 0x140fb9a8f: xor al, cl
    rax = t185;

    // 0x140fb9a91: or r13b, cl
    r13 = v7128;

    // 0x140fb9a94: xor r13b, al
    r13 = t186;

    // 0x140fb9a9a: seta al
    rax = t187;

    // 0x140fb9a9d: and bl, byte ptr [rbp - 0x58]
    rbx = t188;

    // 0x140fb9aa0: or r11b, bl
    r11 = t189;

    // 0x140fb9aa3: add esi, dword ptr [rbp - 0x40]
    rsi = t190;

    // 0x140fb9aac: sete cl
    rcx = t191;

    // 0x140fb9aaf: and cl, r11b
    rcx = t192;

    // 0x140fb9ab2: or cl, al
    rcx = t193;

    // 0x140fb9ab4: xor cl, r13b
    rcx = t194;

    // 0x140fb9ac4: mov rax, qword ptr [rbp - 0xe8]
    rax = v5872;

    // 0x140fb9acb: lea rsi, [r11 + rax + 0x34268]
    rsi = t195;

    // 0x140fb9ad7: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2673;

    // 0x140fb9ae1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6151;

    // 0x140fb9aed: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6443;

    // 0x140fb9af8: seta al
    rax = t196;

    // 0x140fb9afb: and r10b, byte ptr [rbp - 4]
    r10 = t197;

    // 0x140fb9aff: or r12b, r10b
    r12 = t198;

    // 0x140fb9b02: add r9d, dword ptr [rbp - 0x30]
    r9 = t199;

    // 0x140fb9b06: neg r9d
    r9 = t200;

    // 0x140fb9b10: sete sil
    rsi = t201;

    // 0x140fb9b14: and sil, r12b
    rsi = t202;

    // 0x140fb9b17: or sil, al
    rsi = t203;

    // 0x140fb9b1a: xor sil, cl
    rsi = t204;

    // 0x140fb9b1d: movzx eax, sil
    rax = t205;

    // 0x140fb9b21: shl rax, 0x3f
    rax = t206;

    // 0x140fb9b25: btr rdx, 0x3f
    rdx = t207;

    // 0x140fb9b2a: sub rdx, r8
    rdx = t208;

    // 0x140fb9b2d: add rdx, rax
    rdx = t209;

    // 0x140fb9b30: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6071;

    // 0x140fb9b3b: mov r9, qword ptr [rbp - 0x18]
    r9 = v6607;

    // 0x140fb9b3f: mov rax, r9
    rax = v7406;

    // 0x140fb9b42: sub rax, r8
    rax = t210;

    // 0x140fb9b45: add r8, rdx
    r8 = v6693;

    // 0x140fb9b48: sub rax, rdx
    rax = v7410;

    // 0x140fb9b4b: add rdx, qword ptr [rbp - 0x60]
    rdx = v6678;

    // 0x140fb9b4f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6659;

    // 0x140fb9b53: sub rcx, rdx
    rcx = t211;

    // 0x140fb9b5b: add r8, rax
    r8 = v7418;

    // 0x140fb9b5e: sub rcx, rax
    rcx = v7444;

    // 0x140fb9b66: add rcx, r8
    rcx = v7456;

    // 0x140fb9b70: mov r13, qword ptr [rbp - 0x88]
    r13 = v3393;

    // 0x140fb9b77: mov rax, qword ptr [rbp - 0x38]
    rax = v2839;

    // 0x140fb9b7b: sub r13, rax
    r13 = t212;

    // 0x140fb9b88: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4502;

    // 0x140fb9ba1: mov r10, r13
    r10 = v7499;

    // 0x140fb9ba8: add rax, rdx
    rax = v7497;

    // 0x140fb9baf: mov r8, r9
    r8 = v7406;

    // 0x140fb9bb2: sub r8, rax
    r8 = t213;

    // 0x140fb9bb9: mov rax, qword ptr [rbp - 0x98]
    rax = v4819;

    // 0x140fb9bc0: imul r8, rax
    r8 = v7548;

    // 0x140fb9bc4: add rdx, r8
    rdx = v7569;

    // 0x140fb9bc7: sub r10, rdx
    r10 = t214;

    // 0x140fb9bd1: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4943;

    // 0x140fb9bd8: sub rdx, qword ptr [rbp - 0xb8]
    rdx = t215;

    // 0x140fb9be9: add rbx, rdx
    rbx = t216;

    // 0x140fb9bec: mov r9, r10
    r9 = v7581;

    // 0x140fb9bef: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4872;

    // 0x140fb9bf6: imul r9, rdx
    r9 = t217;

    // 0x140fb9bfa: imul rbx, rdx
    rbx = t218;

    // 0x140fb9c08: add r15, rcx
    r15 = v7632;

    // 0x140fb9c0b: imul r15, rax
    r15 = v7634;

    // 0x140fb9c15: imul r11, rdx
    r11 = t219;

    // 0x140fb9c1d: or rdx, rax
    rdx = t220;

    // 0x140fb9c20: mov rax, qword ptr [rbp - 0x80]
    rax = v3339;

    // 0x140fb9c32: mov r11, rdx
    r11 = v7686;

    // 0x140fb9c39: add r11, qword ptr [rbp - 0x118]
    r11 = v4088;

    // 0x140fb9c56: add r14, qword ptr [rbp - 0x68]
    r14 = v3584;

    // 0x140fb9c6c: add r12, rdx
    r12 = v7708;

    // 0x140fb9c73: sub rdx, r12
    rdx = v7708;

    // 0x140fb9c76: add r14, rdx
    r14 = v7748;

    // 0x140fb9c79: add rax, rdx
    rax = v7748;

    // 0x140fb9c7c: add r12, r11
    r12 = v7698;

    // 0x140fb9c7f: mov r13, qword ptr [rbp - 0x70]
    r13 = v5636;

    // 0x140fb9c87: sub rax, r14
    rax = v7764;

    // 0x140fb9c8a: add r12, r14
    r12 = v7782;

    // 0x140fb9c92: add r12, rax
    r12 = v7802;

    // 0x140fb9c95: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2673;

    // 0x140fb9cad: mov r10, qword ptr [rbp - 0x120]
    r10 = v3354;

    // 0x140fb9cb4: imul rdx, r10
    rdx = t221;

    // 0x140fb9cb8: mov rax, qword ptr [rbp - 0x50]
    rax = v6421;

    // 0x140fb9cc0: add rdx, r10
    rdx = v7829;

    // 0x140fb9cca: mov r12, r11
    r12 = v7814;

    // 0x140fb9ccd: mov r10, qword ptr [rbp - 0x18]
    r10 = v7548;

    // 0x140fb9cd4: sub r10, r9
    r10 = t222;

    // 0x140fb9cd7: mov rdx, rdi
    rdx = v7400;

    // 0x140fb9cde: mov rdi, r10
    rdi = v7882;

    // 0x140fb9ce1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2794;

    // 0x140fb9cfa: add r10, r14
    r10 = v7888;

    // 0x140fb9d07: imul r11, r14
    r11 = t223;

    // 0x140fb9d19: add r14, r11
    r14 = v7910;

    // 0x140fb9d20: add r14, r10
    r14 = v7900;

    // 0x140fb9d2b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7527;

    // 0x140fb9d2f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3298;

    // 0x140fb9d36: sub r10, rdx
    r10 = t224;

    // 0x140fb9d39: add rdx, r8
    rdx = t225;

    // 0x140fb9d3c: sub r10, r8
    r10 = t226;

    // 0x140fb9d3f: sub r10, r9
    r10 = t227;

    // 0x140fb9d42: lea r8, [r9 + rdi]
    r8 = v7624;

    // 0x140fb9d46: sub r10, rdi
    r10 = v7979;

    // 0x140fb9d49: add rdx, r8
    rdx = t228;

    // 0x140fb9d4c: mov r9, qword ptr [rbp - 0x88]
    r9 = v7581;

    // 0x140fb9d53: sub r9, r8
    r9 = t229;

    // 0x140fb9d5a: add rdx, r10
    rdx = v7997;

    // 0x140fb9d5d: sub r9, r10
    r9 = v8007;

    // 0x140fb9d60: mov r10, qword ptr [rbp - 0x20]
    r10 = v5750;

    // 0x140fb9d68: add r9, rdx
    r9 = v8019;

    // 0x140fb9d73: mov rax, qword ptr [rbp - 0xb8]
    rax = v4388;

    // 0x140fb9d8e: add rdx, rbx
    rdx = t230;

    // 0x140fb9d99: mov rax, qword ptr [rbp - 0x28]
    rax = v7662;

    // 0x140fb9d9d: sub rcx, rax
    rcx = t231;

    // 0x140fb9daa: add rdx, rcx
    rdx = t232;

    // 0x140fb9db5: sub rcx, rdx
    rcx = v8101;

    // 0x140fb9dc2: add rdi, rcx
    rdi = t233;

    // 0x140fb9dcd: sub rcx, rdi
    rcx = v8123;

    // 0x140fb9dda: add r8, rcx
    r8 = t234;

    // 0x140fb9de1: sub rcx, r8
    rcx = v8145;

    // 0x140fb9dee: add r9, rcx
    r9 = t235;

    // 0x140fb9df5: add rsi, qword ptr [rbp - 0xc8]
    rsi = v3313;

    // 0x140fb9dff: add rsi, rax
    rsi = t236;

    // 0x140fb9e02: add rsi, rdx
    rsi = v8205;

    // 0x140fb9e05: add rsi, rdi
    rsi = v8213;

    // 0x140fb9e08: add rsi, r8
    rsi = v8221;

    // 0x140fb9e0b: add rsi, r9
    rsi = v8229;

    // 0x140fb9e18: add rcx, rsi
    rcx = t237;

    // 0x140fb9e1b: add rcx, qword ptr [rbp - 0x10]
    rcx = t238;

    // 0x140fb9e26: pop rbp
    rbp = v2057;

    // 0x1404629d7: mov rsp, r12
    rsp = v7860;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7269;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6310;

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
    rsi = v7293;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7476;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7806;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7841;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7932;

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
    rdx = v8041;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8295;

    // 0x14014ff7b: mov rax, rcx
    rax = v8289;

    // 0x14014ff88: mov r10, rsi
    r10 = v8423;

    // 0x14014ff8b: imul r10, r8
    r10 = t239;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8431;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t240;

    // 0x14014ff96: mov rcx, r10
    rcx = v8431;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t241;

    // 0x14014ff9d: shr rbx, cl
    rbx = t242;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8345;

    // 0x14014ffa3: xor rbx, r10
    rbx = t243;

    // 0x14014ffa6: imul rbx, r8
    rbx = t244;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t245;

    // 0x14014ffad: shl rax, 0x30
    rax = t246;

    // 0x14014ffb1: or rax, r9
    rax = t247;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t248;

    // 0x14014ffc9: neg rcx
    rcx = t249;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t250;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t251;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t252;

    // 0x14014fff8: imul rdx, rbx
    rdx = t253;

    // 0x140150003: sub r9, rdx
    r9 = t254;

    // 0x140150006: mov rdx, rax
    rdx = v8487;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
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
    *(uint8_t*)0x7fff001fee77 = t262;
    *(uint8_t*)0x7fff001fee76 = t263;
    *(uint8_t*)0x7fff001fee75 = t264;
    *(uint8_t*)0x7fff001fee74 = t265;
    *(uint8_t*)0x7fff001fee73 = t266;
    *(uint8_t*)0x7fff001fee72 = t267;
    *(uint8_t*)0x7fff001fee71 = t268;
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
    *(uint8_t*)0x7fff001fee97 = t269;
    *(uint8_t*)0x7fff001fee96 = t270;
    *(uint8_t*)0x7fff001fee95 = t271;
    *(uint8_t*)0x7fff001fee94 = t272;
    *(uint8_t*)0x7fff001fee93 = t273;
    *(uint8_t*)0x7fff001fee92 = t274;
    *(uint8_t*)0x7fff001fee91 = t275;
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
    *(uint8_t*)0x7fff001feecf = t276;
    *(uint8_t*)0x7fff001feece = t277;
    *(uint8_t*)0x7fff001feecd = t278;
    *(uint8_t*)0x7fff001feecc = t279;
    *(uint8_t*)0x7fff001feecb = t280;
    *(uint8_t*)0x7fff001feeca = t281;
    *(uint8_t*)0x7fff001feec9 = t282;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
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
    *(uint8_t*)0x7fff001fef2f = t290;
    *(uint8_t*)0x7fff001fef2e = t291;
    *(uint8_t*)0x7fff001fef2d = t292;
    *(uint8_t*)0x7fff001fef2c = t293;
    *(uint8_t*)0x7fff001fef2b = t294;
    *(uint8_t*)0x7fff001fef2a = t295;
    *(uint8_t*)0x7fff001fef29 = t296;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t297;
    *(uint8_t*)0x7fff001fef3e = t298;
    *(uint8_t*)0x7fff001fef3d = t299;
    *(uint8_t*)0x7fff001fef3c = t300;
    *(uint8_t*)0x7fff001fef3b = t301;
    *(uint8_t*)0x7fff001fef3a = t302;
    *(uint8_t*)0x7fff001fef39 = t303;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t304;
    *(uint8_t*)0x7fff001fef46 = t305;
    *(uint8_t*)0x7fff001fef45 = t306;
    *(uint8_t*)0x7fff001fef44 = t307;
    *(uint8_t*)0x7fff001fef43 = t308;
    *(uint8_t*)0x7fff001fef42 = t309;
    *(uint8_t*)0x7fff001fef41 = t310;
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
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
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
    *(uint8_t*)0x7fff001fef97 = t318;
    *(uint8_t*)0x7fff001fef96 = t319;
    *(uint8_t*)0x7fff001fef95 = t320;
    *(uint8_t*)0x7fff001fef94 = t321;
    *(uint8_t*)0x7fff001fef93 = t322;
    *(uint8_t*)0x7fff001fef92 = t323;
    *(uint8_t*)0x7fff001fef91 = t324;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t325;
    *(uint8_t*)0x7fff001fef9e = t326;
    *(uint8_t*)0x7fff001fef9d = t327;
    *(uint8_t*)0x7fff001fef9c = t328;
    *(uint8_t*)0x7fff001fef9b = t329;
    *(uint8_t*)0x7fff001fef9a = t330;
    *(uint8_t*)0x7fff001fef99 = t331;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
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

    // 0x140474b96: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14162b684: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14162b695: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fb8d3d: push rbp
    *(uint8_t*)0x7fff001fee37 = t311;
    *(uint8_t*)0x7fff001fee36 = t312;
    *(uint8_t*)0x7fff001fee35 = t313;
    *(uint8_t*)0x7fff001fee34 = t314;
    *(uint8_t*)0x7fff001fee33 = t315;
    *(uint8_t*)0x7fff001fee32 = t316;
    *(uint8_t*)0x7fff001fee31 = t317;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fb8d69: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t339;
    *(uint8_t*)0x7fff001fed96 = t340;
    *(uint8_t*)0x7fff001fed95 = t341;
    *(uint8_t*)0x7fff001fed94 = t342;
    *(uint8_t*)0x7fff001fed93 = t343;
    *(uint8_t*)0x7fff001fed92 = t344;
    *(uint8_t*)0x7fff001fed91 = t345;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x140fb8d70: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t346;

    // 0x140fb8d73: mov edx, ecx
    *(bytes<0>*)<sym> = t347;

    // 0x140fb8d75: and edx, r14d
    *(bytes<0>*)<sym> = t348;

    // 0x140fb8d78: and esi, r14d
    *(bytes<0>*)<sym> = t349;

    // 0x140fb8d85: mov ebx, edi
    *(bytes<0>*)<sym> = t350;

    // 0x140fb8d87: and ebx, r14d
    *(bytes<0>*)<sym> = t351;

    // 0x140fb8d93: cmp edx, esi
    *(bytes<0>*)<sym> = t352;

    // 0x140fb8d98: add r9d, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x140fb8d9b: add edi, r9d
    *(bytes<0>*)<sym> = t354;

    // 0x140fb8da1: and r8d, r14d
    *(bytes<0>*)<sym> = t355;

    // 0x140fb8db1: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t356;
    *(uint8_t*)0x7fff001fedfe = t357;
    *(uint8_t*)0x7fff001fedfd = t358;
    *(uint8_t*)0x7fff001fedfc = t359;
    *(uint8_t*)0x7fff001fedfb = t360;
    *(uint8_t*)0x7fff001fedfa = t361;
    *(uint8_t*)0x7fff001fedf9 = t362;
    *(uint64_t*)0x7fff001fedf8 = v2839;

    // 0x140fb8db9: mov edi, r10d
    *(bytes<0>*)<sym> = t363;

    // 0x140fb8dbc: and edi, r14d
    *(bytes<0>*)<sym> = t364;

    // 0x140fb8dc8: cmp ebx, r8d
    *(bytes<0>*)<sym> = t365;

    // 0x140fb8dd1: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t366;

    // 0x140fb8ddc: mov r9d, r8d
    *(bytes<0>*)<sym> = t367;

    // 0x140fb8ddf: and r9d, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x140fb8de2: or r9d, edx
    *(bytes<0>*)<sym> = t369;

    // 0x140fb8de5: add r9d, r11d
    *(bytes<0>*)<sym> = t370;

    // 0x140fb8de8: add r10d, r9d
    *(bytes<0>*)<sym> = t371;

    // 0x140fb8e0d: xor r10d, eax
    *(bytes<0>*)<sym> = t372;

    // 0x140fb8e10: and ebx, r14d
    *(bytes<0>*)<sym> = t373;

    // 0x140fb8e13: cmp edi, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x140fb8e26: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t375;

    // 0x140fb8e37: movzx eax, cl
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x140fb8e52: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xabd8633587e3e1d6;

    // 0x140fb8e5c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xf;
    *(uint8_t*)0x7fff001fed5e = 0xad;
    *(uint8_t*)0x7fff001fed5d = 0x10;
    *(uint8_t*)0x7fff001fed5c = 0x10;
    *(uint8_t*)0x7fff001fed5b = 0x65;
    *(uint8_t*)0x7fff001fed5a = 0xd0;
    *(uint8_t*)0x7fff001fed59 = 0x5e;
    *(uint64_t*)0x7fff001fed58 = v3192;

    // 0x140fb8e70: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe89a8adc31da91d8;

    // 0x140fb8e81: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe89a8adc31da91d7;

    // 0x140fb8e9d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140fb8ea9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t378;
    *(uint8_t*)0x7fff001fedbe = t379;
    *(uint8_t*)0x7fff001fedbd = t380;
    *(uint8_t*)0x7fff001fedbc = t381;
    *(uint8_t*)0x7fff001fedbb = t382;
    *(uint8_t*)0x7fff001fedba = t383;
    *(uint8_t*)0x7fff001fedb9 = t384;
    *(uint64_t*)0x7fff001fedb8 = v3272;

    // 0x140fb8eb2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t385;
    *(uint8_t*)0x7fff001fee26 = t386;
    *(uint8_t*)0x7fff001fee25 = t387;
    *(uint8_t*)0x7fff001fee24 = t388;
    *(uint8_t*)0x7fff001fee23 = t389;
    *(uint8_t*)0x7fff001fee22 = t390;
    *(uint8_t*)0x7fff001fee21 = t391;
    *(uint64_t*)0x7fff001fee20 = v3285;

    // 0x140fb8ebe: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t392;
    *(uint8_t*)0x7fff001fed66 = t393;
    *(uint8_t*)0x7fff001fed65 = t394;
    *(uint8_t*)0x7fff001fed64 = t395;
    *(uint8_t*)0x7fff001fed63 = t396;
    *(uint8_t*)0x7fff001fed62 = t397;
    *(uint8_t*)0x7fff001fed61 = t398;
    *(uint64_t*)0x7fff001fed60 = v3298;

    // 0x140fb8ed5: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3313;

    // 0x140fb8ee4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t399;
    *(uint8_t*)0x7fff001fee0e = t400;
    *(uint8_t*)0x7fff001fee0d = t401;
    *(uint8_t*)0x7fff001fee0c = t402;
    *(uint8_t*)0x7fff001fee0b = t403;
    *(uint8_t*)0x7fff001fee0a = t404;
    *(uint8_t*)0x7fff001fee09 = t405;
    *(uint64_t*)0x7fff001fee08 = v3326;

    // 0x140fb8ef0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3339;

    // 0x140fb8f04: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t406;
    *(uint8_t*)0x7fff001fed16 = t407;
    *(uint8_t*)0x7fff001fed15 = t408;
    *(uint8_t*)0x7fff001fed14 = t409;
    *(uint8_t*)0x7fff001fed13 = t410;
    *(uint8_t*)0x7fff001fed12 = t411;
    *(uint8_t*)0x7fff001fed11 = t412;
    *(uint64_t*)0x7fff001fed10 = v3354;

    // 0x140fb8f13: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t413;
    *(uint8_t*)0x7fff001fed26 = t414;
    *(uint8_t*)0x7fff001fed25 = t415;
    *(uint8_t*)0x7fff001fed24 = t416;
    *(uint8_t*)0x7fff001fed23 = t417;
    *(uint8_t*)0x7fff001fed22 = t418;
    *(uint8_t*)0x7fff001fed21 = t419;
    *(uint64_t*)0x7fff001fed20 = v3367;

    // 0x140fb8f22: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t420;
    *(uint8_t*)0x7fff001fee06 = t421;
    *(uint8_t*)0x7fff001fee05 = t422;
    *(uint8_t*)0x7fff001fee04 = t423;
    *(uint8_t*)0x7fff001fee03 = t424;
    *(uint8_t*)0x7fff001fee02 = t425;
    *(uint8_t*)0x7fff001fee01 = t426;
    *(uint64_t*)0x7fff001fee00 = v3380;

    // 0x140fb8f2e: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t427;
    *(uint8_t*)0x7fff001fedae = t428;
    *(uint8_t*)0x7fff001fedad = t429;
    *(uint8_t*)0x7fff001fedac = t430;
    *(uint8_t*)0x7fff001fedab = t431;
    *(uint8_t*)0x7fff001fedaa = t432;
    *(uint8_t*)0x7fff001feda9 = t433;
    *(uint64_t*)0x7fff001feda8 = v3393;

    // 0x140fb8f39: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3406;

    // 0x140fb8f47: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x22bd3aae5e7e29f9;

    // 0x140fb8f5b: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x22bd3aae5e7e29fa;

    // 0x140fb8fd5: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3584;

    // 0x140fb9051: mov qword ptr [r11 + r14], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3584;

    // 0x140fb90b3: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3840;

    // 0x140fb90f5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x76;
    *(uint8_t*)0x7fff001fed36 = 0x6b;
    *(uint8_t*)0x7fff001fed35 = 0xc4;
    *(uint8_t*)0x7fff001fed34 = 0x3f;
    *(uint8_t*)0x7fff001fed33 = 0xb;
    *(uint8_t*)0x7fff001fed32 = 0x19;
    *(uint8_t*)0x7fff001fed31 = 0x2e;
    *(uint64_t*)0x7fff001fed30 = v3923;

    // 0x140fb91c4: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3578;

    // 0x140fb91cb: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4147;

    // 0x140fb924b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4088;

    // 0x140fb9288: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4373;

    // 0x140fb928f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xa4;
    *(uint8_t*)0x7fff001fed7e = 0x92;
    *(uint8_t*)0x7fff001fed7d = 0xd;
    *(uint8_t*)0x7fff001fed7c = 0xe5;
    *(uint8_t*)0x7fff001fed7b = 0x73;
    *(uint8_t*)0x7fff001fed7a = 0xf9;
    *(uint8_t*)0x7fff001fed79 = 0xf;
    *(uint64_t*)0x7fff001fed78 = v4388;

    // 0x140fb92e3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x52c9a5fddf01d651;

    // 0x140fb92f4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4502;

    // 0x140fb938c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t434;
    *(uint8_t*)0x7fff001fedee = t435;
    *(uint8_t*)0x7fff001feded = t436;
    *(uint8_t*)0x7fff001fedec = t437;
    *(uint8_t*)0x7fff001fedeb = t438;
    *(uint8_t*)0x7fff001fedea = t439;
    *(uint8_t*)0x7fff001fede9 = t440;
    *(uint64_t*)0x7fff001fede8 = v4675;

    // 0x140fb93aa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t441;
    *(uint8_t*)0x7fff001fede6 = t442;
    *(uint8_t*)0x7fff001fede5 = t443;
    *(uint8_t*)0x7fff001fede4 = t444;
    *(uint8_t*)0x7fff001fede3 = t445;
    *(uint8_t*)0x7fff001fede2 = t446;
    *(uint8_t*)0x7fff001fede1 = t447;
    *(uint64_t*)0x7fff001fede0 = v4713;

    // 0x140fb93ed: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t448;
    *(uint8_t*)0x7fff001fedf6 = t449;
    *(uint8_t*)0x7fff001fedf5 = t450;
    *(uint8_t*)0x7fff001fedf4 = t451;
    *(uint8_t*)0x7fff001fedf3 = t452;
    *(uint8_t*)0x7fff001fedf2 = t453;
    *(uint8_t*)0x7fff001fedf1 = t454;
    *(uint64_t*)0x7fff001fedf0 = v4793;

    // 0x140fb93fa: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4819;

    // 0x140fb9423: and ecx, r12d
    *(bytes<0>*)<sym> = t455;

    // 0x140fb9429: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t456;
    *(uint8_t*)0x7fff001feda6 = t457;
    *(uint8_t*)0x7fff001feda5 = t458;
    *(uint8_t*)0x7fff001feda4 = t459;
    *(uint8_t*)0x7fff001feda3 = t460;
    *(uint8_t*)0x7fff001feda2 = t461;
    *(uint8_t*)0x7fff001feda1 = t462;
    *(uint64_t*)0x7fff001feda0 = v4872;

    // 0x140fb945f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t463;
    *(uint8_t*)0x7fff001fed2e = t464;
    *(uint8_t*)0x7fff001fed2d = t465;
    *(uint8_t*)0x7fff001fed2c = t466;
    *(uint8_t*)0x7fff001fed2b = t467;
    *(uint8_t*)0x7fff001fed2a = t468;
    *(uint8_t*)0x7fff001fed29 = t469;
    *(uint64_t*)0x7fff001fed28 = v4943;

    // 0x140fb9542: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5207;

    // 0x140fb9590: cmp r14, rax
    *(bytes<0>*)<sym> = 0x271604c8028ecac4;

    // 0x140fb968e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5314;

    // 0x140fb96b7: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5636;

    // 0x140fb9702: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf5ddf92d0c41b7ad;

    // 0x140fb976f: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t470;
    *(uint8_t*)0x7fff001fed4e = t471;
    *(uint8_t*)0x7fff001fed4d = t472;
    *(uint8_t*)0x7fff001fed4c = t473;
    *(uint8_t*)0x7fff001fed4b = t474;
    *(uint8_t*)0x7fff001fed4a = t475;
    *(uint8_t*)0x7fff001fed49 = t476;
    *(uint64_t*)0x7fff001fed48 = v5872;

    // 0x140fb9835: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t477;
    *(uint8_t*)0x7fff001fedbe = t478;
    *(uint8_t*)0x7fff001fedbd = t479;
    *(uint8_t*)0x7fff001fedbc = t480;
    *(uint8_t*)0x7fff001fedbb = t481;
    *(uint8_t*)0x7fff001fedba = t482;
    *(uint8_t*)0x7fff001fedb9 = t483;
    *(uint64_t*)0x7fff001fedb8 = v6151;

    // 0x140fb985a: movzx ecx, cl
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x140fb985d: and ecx, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x140fb9860: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6071;

    // 0x140fb9888: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5750;

    // 0x140fb98d7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6421;

    // 0x140fb98e2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t487;
    *(uint8_t*)0x7fff001fedee = t488;
    *(uint8_t*)0x7fff001feded = t489;
    *(uint8_t*)0x7fff001fedec = t490;
    *(uint8_t*)0x7fff001fedeb = t491;
    *(uint8_t*)0x7fff001fedea = t492;
    *(uint8_t*)0x7fff001fede9 = t493;
    *(uint64_t*)0x7fff001fede8 = v6443;

    // 0x140fb991e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6514;

    // 0x140fb9925: or esi, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x140fb9928: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t495;
    *(uint8_t*)0x7fff001fee02 = t496;
    *(uint8_t*)0x7fff001fee01 = t497;
    *(uint32_t*)0x7fff001fee00 = v6534;

    // 0x140fb992b: cmp rdx, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x140fb992e: adc r8d, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x140fb9934: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t500;
    *(uint8_t*)0x7fff001fedf6 = t501;
    *(uint8_t*)0x7fff001fedf5 = t502;
    *(uint8_t*)0x7fff001fedf4 = t503;
    *(uint8_t*)0x7fff001fedf3 = t495;
    *(uint8_t*)0x7fff001fedf2 = t496;
    *(uint8_t*)0x7fff001fedf1 = t497;
    *(uint64_t*)0x7fff001fedf0 = v6505;

    // 0x140fb993b: cmp rdx, rax
    *(bytes<0>*)<sym> = v6496;

    // 0x140fb993e: sbb r8d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x140fb994d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6607;

    // 0x140fb995b: or eax, r13d
    *(bytes<0>*)<sym> = t505;

    // 0x140fb995e: lea edx, [r12 + r13]
    *(bytes<0>*)<sym> = t505;

    // 0x140fb996d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t506;
    *(uint8_t*)0x7fff001fee0e = t507;
    *(uint8_t*)0x7fff001fee0d = t508;
    *(uint8_t*)0x7fff001fee0c = t509;
    *(uint8_t*)0x7fff001fee0b = t510;
    *(uint8_t*)0x7fff001fee0a = t511;
    *(uint8_t*)0x7fff001fee09 = t512;
    *(uint64_t*)0x7fff001fee08 = v6659;

    // 0x140fb9975: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t513;
    *(uint8_t*)0x7fff001fedd6 = t514;
    *(uint8_t*)0x7fff001fedd5 = t515;
    *(uint8_t*)0x7fff001fedd4 = t516;
    *(uint8_t*)0x7fff001fedd3 = t517;
    *(uint8_t*)0x7fff001fedd2 = t518;
    *(uint8_t*)0x7fff001fedd1 = t519;
    *(uint64_t*)0x7fff001fedd0 = v6678;

    // 0x140fb9986: and ecx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x140fb99a3: lea r10d, [rax + rsi]
    *(bytes<0>*)<sym> = t521;

    // 0x140fb99a7: or eax, esi
    *(bytes<0>*)<sym> = t521;

    // 0x140fb99ab: cmp edi, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x140fb99b2: cmp edx, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x140fb99b8: mov r12d, edi
    *(bytes<0>*)<sym> = t523;

    // 0x140fb99bb: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = t524;
    *(uint32_t*)0x7fff001fee2c = t523;

    // 0x140fb99d6: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6815;

    // 0x140fb99da: add r10d, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x140fb99e0: sub r10d, eax
    *(bytes<0>*)<sym> = t526;

    // 0x140fb99e3: sub r10d, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x140fb99f6: and r9d, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x140fb99f9: and edi, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x140fb9a00: lea ecx, [r10 + r11]
    *(bytes<0>*)<sym> = t530;

    // 0x140fb9a07: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6896;

    // 0x140fb9a0e: cmp r15d, r9d
    *(bytes<0>*)<sym> = t531;

    // 0x140fb9a15: mov r10d, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x140fb9a18: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t532;

    // 0x140fb9a1b: add esi, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x140fb9a1f: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t534;

    // 0x140fb9a28: mov esi, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x140fb9a2a: and esi, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x140fb9a2d: or esi, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x140fb9a33: cmp edi, r9d
    *(bytes<0>*)<sym> = t538;

    // 0x140fb9a3a: mov edi, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t523;

    // 0x140fb9a3d: add eax, edi
    *(bytes<0>*)<sym> = t539;

    // 0x140fb9a3f: neg eax
    *(bytes<0>*)<sym> = t540;

    // 0x140fb9a44: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t541;

    // 0x140fb9a5a: mov r9d, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x140fb9a5d: and r9d, edi
    *(bytes<0>*)<sym> = t543;

    // 0x140fb9a60: or r9d, r12d
    *(bytes<0>*)<sym> = t544;

    // 0x140fb9a63: add ecx, esi
    *(bytes<0>*)<sym> = t545;

    // 0x140fb9a6d: and edi, r15d
    *(bytes<0>*)<sym> = t546;

    // 0x140fb9a70: sub ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t547;

    // 0x140fb9a73: sub ecx, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x140fb9a76: and r15d, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x140fb9a8c: mov eax, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x140fb9a97: cmp dword ptr [rbp - 0x10], edi
    *(bytes<0>*)<sym> = t551;

    // 0x140fb9aa3: add esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t552;

    // 0x140fb9aa6: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t553;

    // 0x140fb9ab7: cmp r15d, edi
    *(bytes<0>*)<sym> = t554;

    // 0x140fb9ad3: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t555;
    *(uint8_t*)0x7fff001fee26 = t556;
    *(uint8_t*)0x7fff001fee25 = t557;
    *(uint8_t*)0x7fff001fee24 = t558;
    *(uint8_t*)0x7fff001fee23 = t559;
    *(uint8_t*)0x7fff001fee22 = t560;
    *(uint8_t*)0x7fff001fee21 = t561;
    *(uint64_t*)0x7fff001fee20 = v7243;

    // 0x140fb9ade: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t555;
    *(uint8_t*)0x7fff001fee46 = t556;
    *(uint8_t*)0x7fff001fee45 = t557;
    *(uint8_t*)0x7fff001fee44 = t558;
    *(uint8_t*)0x7fff001fee43 = t559;
    *(uint8_t*)0x7fff001fee42 = t560;
    *(uint8_t*)0x7fff001fee41 = t561;
    *(uint64_t*)0x7fff001fee40 = v7243;

    // 0x140fb9ae5: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t562;
    *(uint8_t*)0x7fff001fee4e = t563;
    *(uint8_t*)0x7fff001fee4d = t564;
    *(uint8_t*)0x7fff001fee4c = t565;
    *(uint8_t*)0x7fff001fee4b = t566;
    *(uint8_t*)0x7fff001fee4a = t567;
    *(uint8_t*)0x7fff001fee49 = t568;
    *(uint64_t*)0x7fff001fee48 = v7269;

    // 0x140fb9ae9: mov qword ptr [rbx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t569;
    *(uint8_t*)0x7fff001fee76 = t570;
    *(uint8_t*)0x7fff001fee75 = t571;
    *(uint8_t*)0x7fff001fee74 = t572;
    *(uint8_t*)0x7fff001fee73 = t573;
    *(uint8_t*)0x7fff001fee72 = t574;
    *(uint8_t*)0x7fff001fee71 = t575;
    *(uint64_t*)0x7fff001fee70 = v6310;

    // 0x140fb9af1: mov qword ptr [rbx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t576;
    *(uint8_t*)0x7fff001feece = t577;
    *(uint8_t*)0x7fff001feecd = t578;
    *(uint8_t*)0x7fff001feecc = t579;
    *(uint8_t*)0x7fff001feecb = t580;
    *(uint8_t*)0x7fff001feeca = t581;
    *(uint8_t*)0x7fff001feec9 = t582;
    *(uint64_t*)0x7fff001feec8 = v7293;

    // 0x140fb9b02: add r9d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t583;

    // 0x140fb9b06: neg r9d
    *(bytes<0>*)<sym> = t584;

    // 0x140fb9b09: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t585;

    // 0x140fb9b1d: movzx eax, sil
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x140fb9b69: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t588;
    *(uint8_t*)0x7fff001fef2e = t589;
    *(uint8_t*)0x7fff001fef2d = t590;
    *(uint8_t*)0x7fff001fef2c = t591;
    *(uint8_t*)0x7fff001fef2b = t592;
    *(uint8_t*)0x7fff001fef2a = t593;
    *(uint8_t*)0x7fff001fef29 = t594;
    *(uint64_t*)0x7fff001fef28 = v7476;

    // 0x140fb9bab: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t595;
    *(uint8_t*)0x7fff001fedfe = t596;
    *(uint8_t*)0x7fff001fedfd = t597;
    *(uint8_t*)0x7fff001fedfc = t598;
    *(uint8_t*)0x7fff001fedfb = t599;
    *(uint8_t*)0x7fff001fedfa = t600;
    *(uint8_t*)0x7fff001fedf9 = t601;
    *(uint64_t*)0x7fff001fedf8 = v7527;

    // 0x140fb9bb5: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t602;
    *(uint8_t*)0x7fff001fee1e = t603;
    *(uint8_t*)0x7fff001fee1d = t604;
    *(uint8_t*)0x7fff001fee1c = t605;
    *(uint8_t*)0x7fff001fee1b = t606;
    *(uint8_t*)0x7fff001fee1a = t607;
    *(uint8_t*)0x7fff001fee19 = t608;
    *(uint64_t*)0x7fff001fee18 = v7548;

    // 0x140fb9bca: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t609;
    *(uint8_t*)0x7fff001fedae = t610;
    *(uint8_t*)0x7fff001fedad = t611;
    *(uint8_t*)0x7fff001fedac = t612;
    *(uint8_t*)0x7fff001fedab = t613;
    *(uint8_t*)0x7fff001fedaa = t614;
    *(uint8_t*)0x7fff001feda9 = t615;
    *(uint64_t*)0x7fff001feda8 = v7581;

    // 0x140fb9c19: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t616;
    *(uint8_t*)0x7fff001fee0e = t617;
    *(uint8_t*)0x7fff001fee0d = t618;
    *(uint8_t*)0x7fff001fee0c = t619;
    *(uint8_t*)0x7fff001fee0b = t620;
    *(uint8_t*)0x7fff001fee0a = t621;
    *(uint8_t*)0x7fff001fee09 = t622;
    *(uint64_t*)0x7fff001fee08 = v7662;

    // 0x140fb9c9c: mov qword ptr [r11 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7806;

    // 0x140fb9cc3: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t623;
    *(uint8_t*)0x7fff001fef46 = t624;
    *(uint8_t*)0x7fff001fef45 = t625;
    *(uint8_t*)0x7fff001fef44 = t626;
    *(uint8_t*)0x7fff001fef43 = t627;
    *(uint8_t*)0x7fff001fef42 = t628;
    *(uint8_t*)0x7fff001fef41 = t629;
    *(uint64_t*)0x7fff001fef40 = v7841;

    // 0x140fb9d23: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t630;
    *(uint8_t*)0x7fff001fef66 = t631;
    *(uint8_t*)0x7fff001fef65 = t632;
    *(uint8_t*)0x7fff001fef64 = t633;
    *(uint8_t*)0x7fff001fef63 = t634;
    *(uint8_t*)0x7fff001fef62 = t635;
    *(uint8_t*)0x7fff001fef61 = t636;
    *(uint64_t*)0x7fff001fef60 = v7932;

    // 0x140fb9d6b: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t637;
    *(uint8_t*)0x7fff001fefb6 = t638;
    *(uint8_t*)0x7fff001fefb5 = t639;
    *(uint8_t*)0x7fff001fefb4 = t640;
    *(uint8_t*)0x7fff001fefb3 = t641;
    *(uint8_t*)0x7fff001fefb2 = t642;
    *(uint8_t*)0x7fff001fefb1 = t643;
    *(uint64_t*)0x7fff001fefb0 = v8041;

    // 0x140fb9d91: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v8080;

    // 0x1404629da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1404629df;

    // 0x1404629e7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1404629eb;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t651;
    *(uint8_t*)0x7fff001feff6 = t652;
    *(uint8_t*)0x7fff001feff5 = t653;
    *(uint8_t*)0x7fff001feff4 = t654;
    *(uint8_t*)0x7fff001feff3 = t655;
    *(uint8_t*)0x7fff001feff2 = t656;
    *(uint8_t*)0x7fff001feff1 = t657;
    *(uint64_t*)0x7fff001feff0 = v8301;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t658;
    *(uint8_t*)0x7fff001fefee = t659;
    *(uint8_t*)0x7fff001fefed = t660;
    *(uint8_t*)0x7fff001fefec = t661;
    *(uint8_t*)0x7fff001fefeb = t662;
    *(uint8_t*)0x7fff001fefea = t663;
    *(uint8_t*)0x7fff001fefe9 = t664;
    *(uint64_t*)0x7fff001fefe8 = v8309;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t665;
    *(uint8_t*)0x7fff001fefe6 = t666;
    *(uint8_t*)0x7fff001fefe5 = t667;
    *(uint8_t*)0x7fff001fefe4 = t668;
    *(uint8_t*)0x7fff001fefe3 = t669;
    *(uint8_t*)0x7fff001fefe2 = t670;
    *(uint8_t*)0x7fff001fefe1 = t671;
    *(uint64_t*)0x7fff001fefe0 = v8341;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t672;
    *(uint8_t*)0x7fff001fefde = t673;
    *(uint8_t*)0x7fff001fefdd = t674;
    *(uint8_t*)0x7fff001fefdc = t675;
    *(uint8_t*)0x7fff001fefdb = t676;
    *(uint8_t*)0x7fff001fefda = t677;
    *(uint8_t*)0x7fff001fefd9 = t678;
    *(uint64_t*)0x7fff001fefd8 = v8339;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;
```
