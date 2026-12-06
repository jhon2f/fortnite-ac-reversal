# Devirtualized pseudocode — chain driver_1403cb744

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cb744` |
| seed | `0xb9b7d47cb2ce3f00` |
| insns_emulated | `4000` |
| expected_insns | `1254` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbb7ba0adc37bbf18` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1174 |
| raw mem_writes | 6635 |
| stmts after lifting | 7809 |
| constant-only writes before fold | 6909 |
| constant-only writes after fold  | 6909 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 6177 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xbb7ba0adc37baa20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbb7ba0adc37bbf1a
```

## CSE common sub-expressions

```
    t1 = (v2903 >> 0x21)
    t2 = (v2927 & v2925)
    t3 = (v2936 + v2792)
    t4 = (v2938 & v2925)
    t5 = zext<?>(v2961)
    t6 = zext<?>(v2964)
    t7 = (v2965 << 0x21)
    t8 = (v2984 | v2946)
    t9 = (v3208 * v2998)
   t10 = (v3210 + v2051)
   t11 = (v3723 ^ v3721)
   t12 = (v3725 * v3721)
   t13 = (v3736 >> 0x3c)
   t14 = (v3745 >> 0x20)
   t15 = (v3747 >> (zext<64>(extract<7:0>(v3738)) & 0x3f))
   t16 = (v3763 ^ v3761)
   t17 = (v3765 * v3761)
   t18 = (v3776 >> 0x3c)
   t19 = (v3785 >> 0x20)
   t20 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t21 = (v3754 ^ v3732)
   t22 = (v3801 * v3721)
   t23 = (v3794 ^ v3772)
   t24 = (v3812 * v3761)
   t25 = (v3808 ^ v3819)
   t26 = (v3830 ^ v3823)
   t27 = (v3841 ^ v3839)
   t28 = (v3843 * v3839)
   t29 = (v3854 >> 0x3c)
   t30 = (v3863 >> 0x20)
   t31 = (v3865 >> (zext<64>(extract<7:0>(v3856)) & 0x3f))
   t32 = (v3872 ^ v3850)
   t33 = (v3879 * v3839)
   t34 = (v3886 ^ v3819)
   t35 = (v3897 ^ v3890)
   t36 = (v3908 ^ v3906)
   t37 = (v3910 * v3906)
   t38 = (v3921 >> 0x3c)
   t39 = (v3930 >> 0x20)
   t40 = (v3932 >> (zext<64>(extract<7:0>(v3923)) & 0x3f))
   t41 = (v3899 | v3832)
   t42 = (v3939 ^ v3917)
   t43 = (v3953 * v3906)
   t44 = (v3960 ^ v3819)
   t45 = (v3971 ^ v3964)
   t46 = (v3973 | v3946)
   t47 = concat(extract<63:8>(v4000), ((v4005 == 0) ? 0x1 : 0x0))
   t48 = -(v4020)
   t49 = (v4022 & v3682)
   t50 = (v4037 - v2792)
   t51 = (v4039 & v3682)
   t52 = zext<?>(v4064)
   t53 = zext<?>(v4280)
   t54 = zext<?>(v4293)
   t55 = zext<?>(v4302)
   t56 = zext<?>(v4310)
   t57 = zext<?>(v4320)
   t58 = zext<?>(v4328)
   t59 = concat(extract<63:8>(v4336), (extract<7:0>(v4328) & extract<7:0>(v4310)))
   t60 = concat(extract<63:8>(v4336), ((extract<7:0>(v4328) & extract<7:0>(v4310)) ^ extract<7:0>(v4310)))
   t61 = concat(extract<63:8>(v4336), (((extract<7:0>(v4328) & extract<7:0>(v4310)) ^ extract<7:0>(v4310)) ^ 0x1))
   t62 = concat(extract<63:8>(v4336), ((((extract<7:0>(v4328) & extract<7:0>(v4310)) ^ extract<7:0>(v4310)) ^ 0x1) & ((v4005 == 0) ? 0x1 : 0x0)))
   t63 = concat(extract<63:8>(v4417), (extract<7:0>(v4328) & ((((extract<7:0>(v4328) & extract<7:0>(v4310)) ^ extract<7:0>(v4310)) ^ 0x1) & ((v4005 == 0) ? 0x1 : 0x0))))
   t64 = concat(extract<63:8>(v4417), ((extract<7:0>(v4328) & ((((extract<7:0>(v4328) & extract<7:0>(v4310)) ^ extract<7:0>(v4310)) ^ 0x1) & ((v4005 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v4328) & extract<7:0>(v4310)) ^ extract<7:0>(v4310)) ^ 0x1) & ((v4005 == 0) ? 0x1 : 0x0))))
   t65 = zext<?>(v4434)
   t66 = (v4435 * v3982)
   t67 = (v4448 + v3992)
   t68 = zext<?>(v5648)
   t69 = (v5666 - v2792)
   t70 = (0x3c + v5674)
   t71 = (v5712 & v5714)
   t72 = zext<?>(v5731)
   t73 = (v5674 + 0x44)
   t74 = (v5740 & v5714)
   t75 = zext<?>(v5792)
   t76 = zext<?>(v5801)
   t77 = zext<?>(v5809)
   t78 = concat(extract<63:8>(v5819), (extract<7:0>(v4328) & extract<7:0>(v5809)))
   t79 = concat(extract<63:8>(v5819), ((extract<7:0>(v4328) & extract<7:0>(v5809)) ^ extract<7:0>(v5809)))
   t80 = (v5774 << 0x21)
   t81 = (v5835 | v5716)
   t82 = (v5851 ^ v5849)
   t83 = (v5853 * v5849)
   t84 = (v5864 >> 0x3c)
   t85 = (v5873 >> 0x20)
   t86 = (v5875 >> (zext<64>(extract<7:0>(v5866)) & 0x3f))
   t87 = (v5891 ^ v5889)
   t88 = (v5893 * v5889)
   t89 = (v5904 >> 0x3c)
   t90 = (v5913 >> 0x20)
   t91 = (v5915 >> (zext<64>(extract<7:0>(v5906)) & 0x3f))
   t92 = (v5882 ^ v5860)
   t93 = (v5929 * v5849)
   t94 = (v5922 ^ v5900)
   t95 = (v5940 * v5889)
   t96 = (v5936 ^ v5947)
   t97 = (v5958 ^ v5951)
   t98 = (v5969 ^ v5967)
   t99 = (v5971 * v5967)
  t100 = (v5982 >> 0x3c)
  t101 = (v5991 >> 0x20)
  t102 = (v5993 >> (zext<64>(extract<7:0>(v5984)) & 0x3f))
  t103 = (v6000 ^ v5978)
  t104 = (v6007 * v5967)
  t105 = (v6014 ^ v5947)
  t106 = (v6025 ^ v6018)
  t107 = (v6027 | v5960)
  t108 = (v5842 ^ v6041)
  t109 = (v6043 * v6041)
  t110 = (v6054 >> 0x3c)
  t111 = (v6063 >> 0x20)
  t112 = (v6065 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
  t113 = (v6072 ^ v6050)
  t114 = (v6079 * v6041)
  t115 = (v6086 ^ v5947)
  t116 = (v6097 ^ v6090)
  t117 = (v6099 | v6034)
  t118 = concat(extract<63:8>(v5900), ((v6111 == 0) ? 0x1 : 0x0))
  t119 = (v6119 ^ v6115)
  t120 = (v6121 * v6115)
  t121 = (v6132 >> 0x3c)
  t122 = (v6141 >> 0x20)
  t123 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
  t124 = (v6150 ^ v6128)
  t125 = (v6166 ^ v6164)
  t126 = (v6170 * v6164)
  t127 = (v6181 >> 0x3c)
  t128 = (v6190 >> 0x20)
  t129 = (v6192 >> (zext<64>(extract<7:0>(v6183)) & 0x3f))
  t130 = (v6157 * v6115)
  t131 = (v6199 ^ v6177)
  t132 = (v6210 * v6164)
  t133 = concat(extract<63:8>(v5819), ~(((extract<7:0>(v4328) & extract<7:0>(v5809)) ^ extract<7:0>(v5809))))
  t134 = concat(extract<63:8>(v5900), (((v6111 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4328) & extract<7:0>(v5809)) ^ extract<7:0>(v5809)))))
  t135 = concat(extract<63:8>(v5817), (extract<7:0>(v4328) & (((v6111 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4328) & extract<7:0>(v5809)) ^ extract<7:0>(v5809))))))
  t136 = concat(extract<63:8>(v5817), ((extract<7:0>(v4328) & (((v6111 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4328) & extract<7:0>(v5809)) ^ extract<7:0>(v5809))))) ^ (((v6111 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4328) & extract<7:0>(v5809)) ^ extract<7:0>(v5809))))))
  t137 = zext<?>(v6245)
  t138 = (v6206 ^ v6217)
  t139 = (v6313 ^ v6311)
  t140 = (v6315 * v6311)
  t141 = (v6326 >> 0x3c)
  t142 = (v6335 >> 0x20)
  t143 = (v6337 >> (zext<64>(extract<7:0>(v6328)) & 0x3f))
  t144 = (v6344 ^ v6322)
  t145 = (v6351 * v6311)
  t146 = (v6358 ^ v6217)
  t147 = (v6385 ^ v6383)
  t148 = (v6387 * v6383)
  t149 = (v6398 >> 0x3c)
  t150 = (v6407 >> 0x20)
  t151 = (v6409 >> (zext<64>(extract<7:0>(v6400)) & 0x3f))
  t152 = (v6416 ^ v6394)
  t153 = (v6423 * v6383)
  t154 = (v6430 ^ v6217)
  t155 = concat(extract<63:8>(v6018), ((v6449 == 1) ? 0x1 : 0x0))
  t156 = (v6459 ^ v6457)
  t157 = (v6461 * v6457)
  t158 = (v6472 >> 0x3c)
  t159 = (v6481 >> 0x20)
  t160 = (v6483 >> (zext<64>(extract<7:0>(v6474)) & 0x3f))
  t161 = (v6490 ^ v6468)
  t162 = (v6497 * v6457)
  t163 = (v6504 ^ v6217)
  t164 = (v6548 + v6540)
  t165 = concat(0xad9279cf6af54d, ((v6377 == 1) ? 0x1 : 0x0))
  t166 = concat(0xad9279cf6af54d, (((v6377 == 1) ? 0x1 : 0x0) & ((v6305 == 1) ? 0x1 : 0x0)))
  t167 = concat(0xad9279cf6af54d, ((((v6377 == 1) ? 0x1 : 0x0) & ((v6305 == 1) ? 0x1 : 0x0)) & ((v6449 == 1) ? 0x1 : 0x0)))
  t168 = zext<?>(v6843)
  t169 = concat(extract<63:8>(v7243), 0x0)
  t170 = (v7429 * v7431)
  t171 = concat(0x0, ((v6449 == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((v6449 == 1) ? 0x1 : 0x0) & ((v6377 == 1) ? 0x1 : 0x0)))
  t173 = concat(0x0, ((((v6449 == 1) ? 0x1 : 0x0) & ((v6377 == 1) ? 0x1 : 0x0)) & ((v6305 == 1) ? 0x1 : 0x0)))
  t174 = concat(0x0, (((((v6449 == 1) ? 0x1 : 0x0) & ((v6377 == 1) ? 0x1 : 0x0)) & ((v6305 == 1) ? 0x1 : 0x0)) | v4445))
  t175 = zext<?>(v7759)
  t176 = (v8045 * v2991)
  t177 = (v8121 + v8047)
  t178 = -(v8688)
  t179 = (v8981 - v8971)
  t180 = (v8991 + v8983)
  t181 = extract<63:56>(v2048)
  t182 = extract<55:48>(v2048)
  t183 = extract<47:40>(v2048)
  t184 = extract<39:32>(v2048)
  t185 = extract<31:24>(v2048)
  t186 = extract<23:16>(v2048)
  t187 = extract<15:8>(v2048)
  t188 = extract<63:56>(v2050)
  t189 = extract<55:48>(v2050)
  t190 = extract<47:40>(v2050)
  t191 = extract<39:32>(v2050)
  t192 = extract<31:24>(v2050)
  t193 = extract<23:16>(v2050)
  t194 = extract<15:8>(v2050)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2051)
  t217 = extract<55:48>(v2051)
  t218 = extract<47:40>(v2051)
  t219 = extract<39:32>(v2051)
  t220 = extract<31:24>(v2051)
  t221 = extract<23:16>(v2051)
  t222 = extract<15:8>(v2051)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2057)
  t238 = extract<55:48>(v2057)
  t239 = extract<47:40>(v2057)
  t240 = extract<39:32>(v2057)
  t241 = extract<31:24>(v2057)
  t242 = extract<23:16>(v2057)
  t243 = extract<15:8>(v2057)
  t244 = extract<63:56>(v2403)
  t245 = extract<55:48>(v2403)
  t246 = extract<47:40>(v2403)
  t247 = extract<39:32>(v2403)
  t248 = extract<31:24>(v2403)
  t249 = extract<23:16>(v2403)
  t250 = extract<15:8>(v2403)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v2905)
  t266 = extract<55:48>(v2905)
  t267 = extract<47:40>(v2905)
  t268 = extract<39:32>(v2905)
  t269 = extract<31:24>(v2905)
  t270 = extract<23:16>(v2905)
  t271 = extract<15:8>(v2905)
  t272 = (v2946 - v2929)
  t273 = extract<31:0>(v2912)
  t274 = ((v2961 + 0x7fffffff) + zext<?>(v2955))
  t275 = extract<63:56>(v2965)
  t276 = extract<55:48>(v2965)
  t277 = extract<47:40>(v2965)
  t278 = extract<39:32>(v2965)
  t279 = extract<31:24>(v2964)
  t280 = extract<23:16>(v2964)
  t281 = extract<15:8>(v2964)
  t282 = extract<63:56>(v2991)
  t283 = extract<55:48>(v2991)
  t284 = extract<47:40>(v2991)
  t285 = extract<39:32>(v2991)
  t286 = extract<31:24>(v2991)
  t287 = extract<23:16>(v2991)
  t288 = extract<15:8>(v2991)
  t289 = extract<63:56>(v3214)
  t290 = extract<55:48>(v3214)
  t291 = extract<47:40>(v3214)
  t292 = extract<39:32>(v3214)
  t293 = extract<31:24>(v3214)
  t294 = extract<23:16>(v3214)
  t295 = extract<15:8>(v3214)
  t296 = extract<63:56>(v2792)
  t297 = extract<55:48>(v2792)
  t298 = extract<47:40>(v2792)
  t299 = extract<39:32>(v2792)
  t300 = extract<31:24>(v2792)
  t301 = extract<23:16>(v2792)
  t302 = extract<15:8>(v2792)
  t303 = (v4030 - 0x1)
  t304 = (extract<31:0>(v4062) - (0xffffffff + zext<?>(v4056)))
  t305 = extract<63:56>(v4065)
  t306 = extract<55:48>(v4065)
  t307 = extract<47:40>(v4065)
  t308 = extract<39:32>(v4065)
  t309 = extract<31:24>(v4064)
  t310 = extract<23:16>(v4064)
  t311 = extract<15:8>(v4064)
  t312 = (v4047 - v4030)
  t313 = extract<63:56>(v4107)
  t314 = extract<55:48>(v4107)
  t315 = extract<47:40>(v4107)
  t316 = extract<39:32>(v4107)
  t317 = extract<31:24>(v4107)
  t318 = extract<23:16>(v4107)
  t319 = extract<15:8>(v4107)
  t320 = extract<63:56>(v4159)
  t321 = extract<55:48>(v4159)
  t322 = extract<47:40>(v4159)
  t323 = extract<39:32>(v4159)
  t324 = extract<31:24>(v4159)
  t325 = extract<23:16>(v4159)
  t326 = extract<15:8>(v4159)
  t327 = extract<63:56>(v4198)
  t328 = extract<55:48>(v4198)
  t329 = extract<47:40>(v4198)
  t330 = extract<39:32>(v4198)
  t331 = extract<31:24>(v4198)
  t332 = extract<23:16>(v4198)
  t333 = extract<15:8>(v4198)
  t334 = extract<63:56>(v4237)
  t335 = extract<55:48>(v4237)
  t336 = extract<47:40>(v4237)
  t337 = extract<39:32>(v4237)
  t338 = extract<31:24>(v4237)
  t339 = extract<23:16>(v4237)
  t340 = extract<15:8>(v4237)
  t341 = (v4064 - zext<?>(v4086))
  t342 = -(v4280)
  t343 = (v4293 >> 0x1e)
  t344 = (v4302 & 0x1)
  t345 = (v2964 >> 0x1e)
  t346 = (v4320 & 0x1)
  t347 = extract<63:56>(v4329)
  t348 = extract<55:48>(v4329)
  t349 = extract<47:40>(v4329)
  t350 = extract<39:32>(v4329)
  t351 = extract<31:24>(v4328)
  t352 = extract<23:16>(v4328)
  t353 = extract<15:8>(v4328)
  t354 = ((extract<7:0>(v4328) & ((((extract<7:0>(v4328) & extract<7:0>(v4310)) ^ extract<7:0>(v4310)) ^ 0x1) & ((v4005 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v4328) & extract<7:0>(v4310)) ^ extract<7:0>(v4310)) ^ 0x1) & ((v4005 == 0) ? 0x1 : 0x0)))
  t355 = zext<?>(v4433)
  t356 = extract<63:56>(v4435)
  t357 = extract<55:48>(v4435)
  t358 = extract<47:40>(v4435)
  t359 = extract<39:32>(v4435)
  t360 = extract<31:24>(v4434)
  t361 = extract<23:16>(v4434)
  t362 = extract<15:8>(v4434)
  t363 = -(v4064)
  t364 = (v5648 + zext<?>(v5725))
  t365 = (v5748 - v5716)
  t366 = (v5731 + zext<?>(v5784))
  t367 = (v5792 >> 0x1e)
  t368 = (v5801 & 0x1)
  t369 = ((extract<7:0>(v4328) & (((v6111 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4328) & extract<7:0>(v5809)) ^ extract<7:0>(v5809))))) ^ (((v6111 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4328) & extract<7:0>(v5809)) ^ extract<7:0>(v5809)))))
  t370 = zext<?>(v6244)
  t371 = extract<31:24>(v6245)
  t372 = extract<23:16>(v6245)
  t373 = extract<15:8>(v6245)
  t374 = (v6290 - v6297)
  t375 = ((v6305 == 1) ? 0x1 : 0x0)
  t376 = (v6362 - v6369)
  t377 = ((v6377 == 1) ? 0x1 : 0x0)
  t378 = (v6434 - v6441)
  t379 = ((v6449 == 1) ? 0x1 : 0x0)
  t380 = extract<63:56>(v6508)
  t381 = extract<55:48>(v6508)
  t382 = extract<47:40>(v6508)
  t383 = extract<39:32>(v6508)
  t384 = extract<31:24>(v6508)
  t385 = extract<23:16>(v6508)
  t386 = extract<15:8>(v6508)
  t387 = ((((v6377 == 1) ? 0x1 : 0x0) & ((v6305 == 1) ? 0x1 : 0x0)) & ((v6449 == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v6842)
  t389 = (((((v6449 == 1) ? 0x1 : 0x0) & ((v6377 == 1) ? 0x1 : 0x0)) & ((v6305 == 1) ? 0x1 : 0x0)) | v4445)
  t390 = zext<?>(v7758)
  t391 = extract<63:56>(v8125)
  t392 = extract<55:48>(v8125)
  t393 = extract<47:40>(v8125)
  t394 = extract<39:32>(v8125)
  t395 = extract<31:24>(v8125)
  t396 = extract<23:16>(v8125)
  t397 = extract<15:8>(v8125)
  t398 = extract<63:56>(v8702)
  t399 = extract<55:48>(v8702)
  t400 = extract<47:40>(v8702)
  t401 = extract<39:32>(v8702)
  t402 = extract<31:24>(v8702)
  t403 = extract<23:16>(v8702)
  t404 = extract<15:8>(v8702)
  t405 = extract<63:56>(v8872)
  t406 = extract<55:48>(v8872)
  t407 = extract<47:40>(v8872)
  t408 = extract<39:32>(v8872)
  t409 = extract<31:24>(v8872)
  t410 = extract<23:16>(v8872)
  t411 = extract<15:8>(v8872)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142bc8010: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418a328d: mov rbp, rsp
    rbp = v2770;

    // 0x1418a3297: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x1418a329c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1418a32cc: mov r8, rcx
    r8 = v2843;

    // 0x1418a32cf: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1418a32de: mov rcx, rax
    rcx = v2847;

    // 0x1418a3309: mov rdx, r10
    rdx = v2792;

    // 0x1418a330c: shr rdx, 0x21
    rdx = t1;

    // 0x1418a3310: mov r9, rdx
    r9 = v2905;

    // 0x1418a3321: mov rdx, r10
    rdx = v2792;

    // 0x1418a3324: and rdx, r11
    rdx = t2;

    // 0x1418a3331: add rsi, r10
    rsi = t3;

    // 0x1418a3334: and rsi, r11
    rsi = t4;

    // 0x1418a333a: mov edx, r9d
    rdx = t5;

    // 0x1418a333d: adc edx, 0x7fffffff
    rdx = t6;

    // 0x1418a3347: shl rdx, 0x21
    rdx = t7;

    // 0x1418a334b: or rdx, rsi
    rdx = t8;

    // 0x1418a334e: mov rsi, rdx
    rsi = v2991;

    // 0x1418a33aa: add r14, rdx
    r14 = v3089;

    // 0x1418a33bd: mov rax, rbx
    rax = v2849;

    // 0x1418a33d8: add rdx, rcx
    rdx = v3114;

    // 0x1418a33df: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1418a33e7: mov rcx, r9
    rcx = v3176;

    // 0x1418a33f8: mov rax, rcx
    rax = v3180;

    // 0x1418a33fe: mov r15, rax
    r15 = v3191;

    // 0x1418a3411: imul rax, rsi
    rax = t9;

    // 0x1418a3415: add rax, qword ptr [r12 + 0xe8]
    rax = t10;

    // 0x1418a3442: mov rsi, rax
    rsi = v3248;

    // 0x1418a3445: add rsi, r15
    rsi = v3196;

    // 0x1418a3482: mov rcx, rsi
    rcx = v3255;

    // 0x1418a348f: mov rax, rsi
    rax = v3255;

    // 0x1418a34c0: mov r12, rsi
    r12 = v3255;

    // 0x1418a351f: mov r12, rax
    r12 = v3629;

    // 0x1418a3530: mov rax, r9
    rax = v3176;

    // 0x1418a3557: or rax, rcx
    rax = v3684;

    // 0x1418a3564: mov r8, r10
    r8 = v2792;

    // 0x1418a3567: xor r8, rsi
    r8 = t11;

    // 0x1418a356a: imul r8, rsi
    r8 = t12;

    // 0x1418a356e: mov rcx, r8
    rcx = v3732;

    // 0x1418a3571: shr rcx, 0x3c
    rcx = t13;

    // 0x1418a3575: mov rdi, r8
    rdi = v3732;

    // 0x1418a3578: shr rdi, 0x20
    rdi = t14;

    // 0x1418a357c: shr rdi, cl
    rdi = t15;

    // 0x1418a3589: mov r15, r10
    r15 = v2792;

    // 0x1418a358c: xor r15, rbx
    r15 = t16;

    // 0x1418a358f: imul r15, rbx
    r15 = t17;

    // 0x1418a3593: mov rcx, r15
    rcx = v3772;

    // 0x1418a3596: shr rcx, 0x3c
    rcx = t18;

    // 0x1418a359a: mov rdx, r15
    rdx = v3772;

    // 0x1418a359d: shr rdx, 0x20
    rdx = t19;

    // 0x1418a35a1: shr rdx, cl
    rdx = t20;

    // 0x1418a35a4: xor rdi, r8
    rdi = t21;

    // 0x1418a35a7: imul rdi, rsi
    rdi = t22;

    // 0x1418a35ab: xor rdx, r15
    rdx = t23;

    // 0x1418a35ae: imul rdx, rbx
    rdx = t24;

    // 0x1418a35b2: xor rdi, rdx
    rdi = t25;

    // 0x1418a35bf: xor rsi, rdi
    rsi = t26;

    // 0x1418a35cc: mov r8, r10
    r8 = v2792;

    // 0x1418a35cf: xor r8, rdi
    r8 = t27;

    // 0x1418a35d2: imul r8, rdi
    r8 = t28;

    // 0x1418a35d6: mov rcx, r8
    rcx = v3850;

    // 0x1418a35d9: shr rcx, 0x3c
    rcx = t29;

    // 0x1418a35dd: mov rbx, r8
    rbx = v3850;

    // 0x1418a35e0: shr rbx, 0x20
    rbx = t30;

    // 0x1418a35e4: shr rbx, cl
    rbx = t31;

    // 0x1418a35e7: xor rbx, r8
    rbx = t32;

    // 0x1418a35ea: imul rbx, rdi
    rbx = t33;

    // 0x1418a35ee: xor rbx, rdx
    rbx = t34;

    // 0x1418a35fb: xor rdi, rbx
    rdi = t35;

    // 0x1418a3608: mov rbx, r10
    rbx = v2792;

    // 0x1418a360b: xor rbx, r8
    rbx = t36;

    // 0x1418a360e: imul rbx, r8
    rbx = t37;

    // 0x1418a3612: mov rcx, rbx
    rcx = v3917;

    // 0x1418a3615: shr rcx, 0x3c
    rcx = t38;

    // 0x1418a3619: mov r15, rbx
    r15 = v3917;

    // 0x1418a361c: shr r15, 0x20
    r15 = t39;

    // 0x1418a3620: shr r15, cl
    r15 = t40;

    // 0x1418a3623: or rdi, rsi
    rdi = t41;

    // 0x1418a3626: xor r15, rbx
    r15 = t42;

    // 0x1418a3629: imul r15, r8
    r15 = t43;

    // 0x1418a362d: xor r15, rdx
    r15 = t44;

    // 0x1418a363a: xor rcx, r15
    rcx = t45;

    // 0x1418a3651: or rcx, rdi
    rcx = t46;

    // 0x1418a3654: setne cl
    rcx = t47;

    // 0x1418a365b: mov rdx, r10
    rdx = v2792;

    // 0x1418a365e: neg rdx
    rdx = t48;

    // 0x1418a3661: and rdx, r9
    rdx = t49;

    // 0x1418a3669: sub rsi, r10
    rsi = t50;

    // 0x1418a366c: and rsi, r9
    rsi = t51;

    // 0x1418a3673: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2905;

    // 0x1418a3677: sbb edi, -1
    rdi = t52;

    // 0x1418a3681: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1418a3688: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x1418a3692: mov rsi, qword ptr [rdx + 8]
    rsi = v2048;

    // 0x1418a36be: mov rsi, qword ptr [rdx + 0x88]
    rsi = v2058;

    // 0x1418a36cc: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x1418a36e8: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x1418a3712: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x1418a3720: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2888;

    // 0x1418a373a: mov edx, edi
    rdx = t52;

    // 0x1418a373c: sbb edx, 0
    rdx = t53;

    // 0x1418a374d: neg edx
    rdx = t54;

    // 0x1418a374f: shr edx, 0x1e
    rdx = t55;

    // 0x1418a3752: and edx, 1
    rdx = t56;

    // 0x1418a3755: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2965;

    // 0x1418a3759: shr esi, 0x1e
    rsi = t57;

    // 0x1418a375c: and esi, 1
    rsi = t58;

    // 0x1418a375f: mov ebx, esi
    rbx = t58;

    // 0x1418a3765: and bl, dl
    rbx = t59;

    // 0x1418a3767: xor bl, dl
    rbx = t60;

    // 0x1418a3769: xor bl, 1
    rbx = t61;

    // 0x1418a376c: and bl, cl
    rbx = t62;

    // 0x1418a3778: mov r8, r9
    r8 = v4291;

    // 0x1418a377b: xor r8, rdi
    r8 = v4377;

    // 0x1418a3782: mov rcx, r8
    rcx = v4388;

    // 0x1418a3789: mov rdx, r8
    rdx = v4388;

    // 0x1418a3793: mov ecx, esi
    rcx = t58;

    // 0x1418a3795: and cl, bl
    rcx = t63;

    // 0x1418a3797: xor cl, bl
    rcx = t64;

    // 0x1418a3799: movzx esi, cl
    rsi = t65;

    // 0x1418a37a3: imul rsi, r15
    rsi = t66;

    // 0x1418a37a7: add rsi, rax
    rsi = t67;

    // 0x1418a37bb: mov r11, r9
    r11 = v4291;

    // 0x1418a37be: mov rdi, r9
    rdi = v4291;

    // 0x1418a37c1: xor rdi, rax
    rdi = v4471;

    // 0x1418a37c8: mov rcx, rdi
    rcx = v4484;

    // 0x1418a37cf: mov r9, rdi
    r9 = v4484;

    // 0x1418a37e3: mov r10, r11
    r10 = v4473;

    // 0x1418a37e6: mov rbx, r11
    rbx = v4473;

    // 0x1418a37e9: xor r10, r8
    r10 = v4513;

    // 0x1418a37f0: mov rcx, r10
    rcx = v4526;

    // 0x1418a37f7: mov r11, r10
    r11 = v4526;

    // 0x1418a382d: mov r8, rbx
    r8 = v4517;

    // 0x1418a3830: xor r8, rax
    r8 = v4593;

    // 0x1418a3837: mov rcx, r8
    rcx = v4615;

    // 0x1418a383e: mov r10, r8
    r10 = v4615;

    // 0x1418a385f: mov r14, qword ptr [rbp - 0x58]
    r14 = v2845;

    // 0x1418a3892: mov r8, rbx
    r8 = v4517;

    // 0x1418a3895: xor r8, rdi
    r8 = v4721;

    // 0x1418a389c: mov rcx, r8
    rcx = v4732;

    // 0x1418a38a3: mov r11, r8
    r11 = v4732;

    // 0x1418a38b7: mov r9, qword ptr [rbp - 0x20]
    r9 = v3157;

    // 0x1418a38df: mov r9, rdx
    r9 = v4813;

    // 0x1418a38f7: mov rsi, r12
    rsi = v4826;

    // 0x1418a38fa: xor rsi, rdx
    rsi = v4833;

    // 0x1418a3901: mov rcx, rsi
    rcx = v4844;

    // 0x1418a3908: mov rdi, rsi
    rdi = v4844;

    // 0x1418a392a: mov r8, r12
    r8 = v4826;

    // 0x1418a392d: xor r8, rdx
    r8 = v4902;

    // 0x1418a3934: mov rcx, r8
    rcx = v4913;

    // 0x1418a393b: mov rsi, r8
    rsi = v4913;

    // 0x1418a3950: mov r9, r14
    r9 = v4671;

    // 0x1418a3963: sub r14, rax
    r14 = v4968;

    // 0x1418a399f: mov rdi, r12
    rdi = v4826;

    // 0x1418a39a2: xor rdi, rdx
    rdi = v5048;

    // 0x1418a39a9: mov rcx, rdi
    rcx = v5059;

    // 0x1418a39b0: mov r8, rdi
    r8 = v5059;

    // 0x1418a39ef: mov rdi, r12
    rdi = v4826;

    // 0x1418a39f2: xor rdi, rdx
    rdi = v5142;

    // 0x1418a39f9: mov rcx, rdi
    rcx = v5153;

    // 0x1418a3a00: mov r8, rdi
    r8 = v5153;

    // 0x1418a3a47: mov r8, r12
    r8 = v4826;

    // 0x1418a3a4a: xor r8, rdx
    r8 = v5262;

    // 0x1418a3a51: mov rcx, r8
    rcx = v5273;

    // 0x1418a3a58: mov r9, r8
    r9 = v5273;

    // 0x1418a3a73: add r14, rax
    r14 = v4953;

    // 0x1418a3a80: mov rax, r9
    rax = v5313;

    // 0x1418a3a83: sub rax, r14
    rax = v5359;

    // 0x1418a3a9b: sub rax, rdx
    rax = v5361;

    // 0x1418a3aab: mov r13, rcx
    r13 = v5404;

    // 0x1418a3b36: sub r8d, dword ptr [rbp - 0x10]
    r8 = t68;

    // 0x1418a3b3a: mov rcx, rax
    rcx = v5611;

    // 0x1418a3b44: sub rax, qword ptr [rbp - 0x40]
    rax = t69;

    // 0x1418a3b48: mov rsi, rdx
    rsi = v5618;

    // 0x1418a3b62: lea rcx, [rax + 0x3c]
    rcx = t70;

    // 0x1418a3b70: and rcx, rsi
    rcx = t71;

    // 0x1418a3b76: adc r8d, 0
    r8 = t72;

    // 0x1418a3b7a: add rax, 0x44
    rax = t73;

    // 0x1418a3b7e: and rax, rsi
    rax = t74;

    // 0x1418a3b8f: sub r8d, edx
    r8 = t72;

    // 0x1418a3b95: mov edx, r8d
    rdx = t72;

    // 0x1418a3b98: adc edx, 0
    rdx = t75;

    // 0x1418a3b9b: shr edx, 0x1e
    rdx = t76;

    // 0x1418a3b9e: and edx, 1
    rdx = t77;

    // 0x1418a3ba1: mov r15, qword ptr [rbp - 0x18]
    r15 = v4329;

    // 0x1418a3ba5: mov eax, r15d
    rax = t58;

    // 0x1418a3ba8: and al, dl
    rax = t78;

    // 0x1418a3baa: xor al, dl
    rax = t79;

    // 0x1418a3bac: shl r8, 0x21
    r8 = t80;

    // 0x1418a3bb0: or r8, rcx
    r8 = t81;

    // 0x1418a3bbd: mov r11, r8
    r11 = v5842;

    // 0x1418a3bc0: xor r11, rsi
    r11 = t82;

    // 0x1418a3bc3: imul r11, rsi
    r11 = t83;

    // 0x1418a3bc7: mov rcx, r11
    rcx = v5860;

    // 0x1418a3bca: shr rcx, 0x3c
    rcx = t84;

    // 0x1418a3bce: mov rdx, r11
    rdx = v5860;

    // 0x1418a3bd1: shr rdx, 0x20
    rdx = t85;

    // 0x1418a3bd5: shr rdx, cl
    rdx = t86;

    // 0x1418a3be2: mov rbx, r8
    rbx = v5842;

    // 0x1418a3be5: xor rbx, rdi
    rbx = t87;

    // 0x1418a3be8: imul rbx, rdi
    rbx = t88;

    // 0x1418a3bec: mov rcx, rbx
    rcx = v5900;

    // 0x1418a3bef: shr rcx, 0x3c
    rcx = t89;

    // 0x1418a3bf3: mov r9, rbx
    r9 = v5900;

    // 0x1418a3bf6: shr r9, 0x20
    r9 = t90;

    // 0x1418a3bfa: shr r9, cl
    r9 = t91;

    // 0x1418a3bfd: xor rdx, r11
    rdx = t92;

    // 0x1418a3c00: imul rdx, rsi
    rdx = t93;

    // 0x1418a3c04: xor r9, rbx
    r9 = t94;

    // 0x1418a3c07: imul r9, rdi
    r9 = t95;

    // 0x1418a3c0b: xor rdx, r9
    rdx = t96;

    // 0x1418a3c18: xor rsi, rdx
    rsi = t97;

    // 0x1418a3c25: mov rdi, r8
    rdi = v5842;

    // 0x1418a3c28: xor rdi, rdx
    rdi = t98;

    // 0x1418a3c2b: imul rdi, rdx
    rdi = t99;

    // 0x1418a3c2f: mov rcx, rdi
    rcx = v5978;

    // 0x1418a3c32: shr rcx, 0x3c
    rcx = t100;

    // 0x1418a3c36: mov r11, rdi
    r11 = v5978;

    // 0x1418a3c39: shr r11, 0x20
    r11 = t101;

    // 0x1418a3c3d: shr r11, cl
    r11 = t102;

    // 0x1418a3c40: xor r11, rdi
    r11 = t103;

    // 0x1418a3c43: imul r11, rdx
    r11 = t104;

    // 0x1418a3c47: xor r11, r9
    r11 = t105;

    // 0x1418a3c54: xor rdx, r11
    rdx = t106;

    // 0x1418a3c57: or rdx, rsi
    rdx = t107;

    // 0x1418a3c64: xor r8, rsi
    r8 = t108;

    // 0x1418a3c67: imul r8, rsi
    r8 = t109;

    // 0x1418a3c6b: mov rcx, r8
    rcx = v6050;

    // 0x1418a3c6e: shr rcx, 0x3c
    rcx = t110;

    // 0x1418a3c72: mov rdi, r8
    rdi = v6050;

    // 0x1418a3c75: shr rdi, 0x20
    rdi = t111;

    // 0x1418a3c79: shr rdi, cl
    rdi = t112;

    // 0x1418a3c7c: xor rdi, r8
    rdi = t113;

    // 0x1418a3c7f: imul rdi, rsi
    rdi = t114;

    // 0x1418a3c83: xor rdi, r9
    rdi = t115;

    // 0x1418a3c90: xor rcx, rdi
    rcx = t116;

    // 0x1418a3c93: or rcx, rdx
    rcx = t117;

    // 0x1418a3c96: setne bl
    rbx = t118;

    // 0x1418a3ca3: mov r9, qword ptr [rbp - 0x90]
    r9 = v4159;

    // 0x1418a3caa: mov rsi, r9
    rsi = v6117;

    // 0x1418a3cad: xor rsi, rdx
    rsi = t119;

    // 0x1418a3cb0: imul rsi, rdx
    rsi = t120;

    // 0x1418a3cb4: mov rcx, rsi
    rcx = v6128;

    // 0x1418a3cb7: shr rcx, 0x3c
    rcx = t121;

    // 0x1418a3cbb: mov r8, rsi
    r8 = v6128;

    // 0x1418a3cbe: shr r8, 0x20
    r8 = t122;

    // 0x1418a3cc2: shr r8, cl
    r8 = t123;

    // 0x1418a3cc5: xor r8, rsi
    r8 = t124;

    // 0x1418a3cd2: mov rdi, r9
    rdi = v6117;

    // 0x1418a3cd5: mov r10, r9
    r10 = v6117;

    // 0x1418a3cd8: xor rdi, rsi
    rdi = t125;

    // 0x1418a3cdb: imul rdi, rsi
    rdi = t126;

    // 0x1418a3cdf: mov rcx, rdi
    rcx = v6177;

    // 0x1418a3ce2: shr rcx, 0x3c
    rcx = t127;

    // 0x1418a3ce6: mov r9, rdi
    r9 = v6177;

    // 0x1418a3ce9: shr r9, 0x20
    r9 = t128;

    // 0x1418a3ced: shr r9, cl
    r9 = t129;

    // 0x1418a3cf0: imul r8, rdx
    r8 = t130;

    // 0x1418a3cf4: xor r9, rdi
    r9 = t131;

    // 0x1418a3cf7: imul r9, rsi
    r9 = t132;

    // 0x1418a3cfb: not al
    rax = t133;

    // 0x1418a3cfd: and bl, al
    rbx = t134;

    // 0x1418a3cff: and r15b, bl
    r15 = t135;

    // 0x1418a3d02: xor r15b, bl
    r15 = t136;

    // 0x1418a3d05: movzx eax, r15b
    rax = t137;

    // 0x1418a3d17: mov rdi, rax
    rdi = v6273;

    // 0x1418a3d21: xor r8, r9
    r8 = t138;

    // 0x1418a3d3f: mov rdx, r10
    rdx = v6168;

    // 0x1418a3d42: xor rdx, rax
    rdx = t139;

    // 0x1418a3d45: imul rdx, rax
    rdx = t140;

    // 0x1418a3d49: mov rcx, rdx
    rcx = v6322;

    // 0x1418a3d4c: shr rcx, 0x3c
    rcx = t141;

    // 0x1418a3d50: mov rsi, rdx
    rsi = v6322;

    // 0x1418a3d53: shr rsi, 0x20
    rsi = t142;

    // 0x1418a3d57: shr rsi, cl
    rsi = t143;

    // 0x1418a3d5a: xor rsi, rdx
    rsi = t144;

    // 0x1418a3d5d: imul rsi, rax
    rsi = t145;

    // 0x1418a3d61: xor rsi, r9
    rsi = t146;

    // 0x1418a3d7f: mov rdx, r10
    rdx = v6168;

    // 0x1418a3d82: xor rdx, rax
    rdx = t147;

    // 0x1418a3d85: imul rdx, rax
    rdx = t148;

    // 0x1418a3d89: mov rcx, rdx
    rcx = v6394;

    // 0x1418a3d8c: shr rcx, 0x3c
    rcx = t149;

    // 0x1418a3d90: mov rsi, rdx
    rsi = v6394;

    // 0x1418a3d93: shr rsi, 0x20
    rsi = t150;

    // 0x1418a3d97: shr rsi, cl
    rsi = t151;

    // 0x1418a3d9a: xor rsi, rdx
    rsi = t152;

    // 0x1418a3d9d: imul rsi, rax
    rsi = t153;

    // 0x1418a3da1: xor rsi, r9
    rsi = t154;

    // 0x1418a3db1: sete r11b
    r11 = t155;

    // 0x1418a3dc3: mov rdx, r10
    rdx = v6168;

    // 0x1418a3dc6: xor rdx, rax
    rdx = t156;

    // 0x1418a3dc9: imul rdx, rax
    rdx = t157;

    // 0x1418a3dcd: mov rcx, rdx
    rcx = v6468;

    // 0x1418a3dd0: shr rcx, 0x3c
    rcx = t158;

    // 0x1418a3dd4: mov rsi, rdx
    rsi = v6468;

    // 0x1418a3dd7: shr rsi, 0x20
    rsi = t159;

    // 0x1418a3ddb: shr rsi, cl
    rsi = t160;

    // 0x1418a3dde: xor rsi, rdx
    rsi = t161;

    // 0x1418a3de1: imul rsi, rax
    rsi = t162;

    // 0x1418a3de5: xor rsi, r9
    rsi = t163;

    // 0x1418a3def: mov rax, qword ptr [rbp - 0x28]
    rax = v5379;

    // 0x1418a3df7: add r9, rdi
    r9 = v6277;

    // 0x1418a3dfa: mov rax, rsi
    rax = v6508;

    // 0x1418a3dfd: sub rax, r9
    rax = v6538;

    // 0x1418a3e0a: add r10, rax
    r10 = t164;

    // 0x1418a3e0d: mov r13, qword ptr [rbp - 0x88]
    r13 = v4811;

    // 0x1418a3e24: mov rbx, rsi
    rbx = v6562;

    // 0x1418a3e27: xor rbx, r8
    rbx = v6569;

    // 0x1418a3e2e: mov rcx, rbx
    rcx = v6580;

    // 0x1418a3e35: mov rax, rbx
    rax = v6580;

    // 0x1418a3e49: mov r15, rsi
    r15 = v6562;

    // 0x1418a3e4c: xor r15, rdi
    r15 = v6609;

    // 0x1418a3e53: mov rcx, r15
    rcx = v6620;

    // 0x1418a3e5a: mov rdx, r15
    rdx = v6620;

    // 0x1418a3e8c: mov r8, rsi
    r8 = v6562;

    // 0x1418a3e8f: xor r8, rax
    r8 = v6687;

    // 0x1418a3e96: mov rcx, r8
    rcx = v6698;

    // 0x1418a3e9d: mov rbx, r8
    rbx = v6698;

    // 0x1418a3ecb: xor rsi, rdi
    rsi = v6761;

    // 0x1418a3ed2: mov rcx, rsi
    rcx = v6770;

    // 0x1418a3ed9: mov r8, rsi
    r8 = v6770;

    // 0x1418a3efa: mov dl, byte ptr [rbp - 1]
    rdx = t165;

    // 0x1418a3efd: and dl, byte ptr [rbp - 2]
    rdx = t166;

    // 0x1418a3f00: and dl, r11b
    rdx = t167;

    // 0x1418a3f03: movzx edx, dl
    rdx = t168;

    // 0x1418a3f06: mov r11, qword ptr [rbp - 0x58]
    r11 = v2845;

    // 0x1418a3f1d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2794;

    // 0x1418a3f92: mov r15, qword ptr [rbp - 0x20]
    r15 = v5341;

    // 0x1418a3f9f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5404;

    // 0x1418a3fa3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6273;

    // 0x1418a3faa: sub rcx, rdx
    rcx = v7133;

    // 0x1418a3fad: sub rcx, r10
    rcx = v7137;

    // 0x1418a3fb7: sub r9, r10
    r9 = v7157;

    // 0x1418a3fba: sub r9, rcx
    r9 = v7165;

    // 0x1418a3fc7: add r9, rax
    r9 = v7181;

    // 0x1418a3fca: add r14, qword ptr [rbp - 0xc8]
    r14 = v4094;

    // 0x1418a3fd1: add r14, qword ptr [rbp - 0x28]
    r14 = v7191;

    // 0x1418a3fd5: add r14, rdx
    r14 = v7199;

    // 0x1418a3fd8: add r14, r10
    r14 = v7207;

    // 0x1418a3fdb: add r14, rcx
    r14 = v7215;

    // 0x1418a3feb: mov r8, rax
    r8 = v7233;

    // 0x1418a3fee: mov rax, qword ptr [rbp - 0xb0]
    rax = v4435;

    // 0x1418a3ff5: and al, r11b
    rax = t169;

    // 0x1418a4002: mov rsi, r12
    rsi = v4826;

    // 0x1418a4005: xor rsi, rdx
    rsi = v7252;

    // 0x1418a400c: mov rcx, rsi
    rcx = v7263;

    // 0x1418a4013: mov rdi, rsi
    rdi = v7263;

    // 0x1418a4024: mov r11, rax
    r11 = v7292;

    // 0x1418a4027: add r8, r9
    r8 = v7241;

    // 0x1418a403f: xor r12, rax
    r12 = v7330;

    // 0x1418a4046: mov rcx, r12
    rcx = v7339;

    // 0x1418a404d: mov r9, r12
    r9 = v7339;

    // 0x1418a405e: mov rax, rdi
    rax = v7326;

    // 0x1418a407e: mov rsi, rdx
    rsi = v7399;

    // 0x1418a408e: mov rax, qword ptr [rbp - 0xc0]
    rax = v3176;

    // 0x1418a4095: lea r8, [rdx + rax]
    r8 = v7399;

    // 0x1418a40a6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4107;

    // 0x1418a40ad: imul rax, rcx
    rax = t170;

    // 0x1418a40b1: mov r10, qword ptr [rbp - 0x60]
    r10 = v4517;

    // 0x1418a40b5: sub rcx, r10
    rcx = v7431;

    // 0x1418a40bd: add rcx, r10
    rcx = v7437;

    // 0x1418a40c0: sub rax, rcx
    rax = v7433;

    // 0x1418a40c3: mov r14, rax
    r14 = v7459;

    // 0x1418a40f8: add rcx, r14
    rcx = v7469;

    // 0x1418a40fb: sub rax, r14
    rax = v7459;

    // 0x1418a40fe: sub rsi, rcx
    rsi = v7512;

    // 0x1418a4105: sub r10, rcx
    r10 = v7518;

    // 0x1418a4108: sub r10, rsi
    r10 = v7550;

    // 0x1418a410b: sub rax, rsi
    rax = v7530;

    // 0x1418a410e: add rsi, rcx
    rsi = v7522;

    // 0x1418a4111: mov r13, qword ptr [rbp - 0x40]
    r13 = v7115;

    // 0x1418a4115: or r13, qword ptr [rbp - 0x18]
    r13 = v6848;

    // 0x1418a4119: mov rcx, r13
    rcx = v7584;

    // 0x1418a411c: or rcx, qword ptr [rbp - 0x10]
    rcx = v6255;

    // 0x1418a4128: sub rax, r10
    rax = v7566;

    // 0x1418a412b: add rsi, r10
    rsi = v7611;

    // 0x1418a4132: mov r15, r11
    r15 = v7298;

    // 0x1418a4135: add rsi, rax
    rsi = v7631;

    // 0x1418a4138: mov rax, qword ptr [rbp - 0xa0]
    rax = v5240;

    // 0x1418a4145: mov r12, qword ptr [rbp - 0x70]
    r12 = v2813;

    // 0x1418a4154: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2845;

    // 0x1418a4158: mov r8, qword ptr [rbp - 0x38]
    r8 = v2794;

    // 0x1418a4181: mov r8b, byte ptr [rbp - 3]
    r8 = t171;

    // 0x1418a4185: and r8b, byte ptr [rbp - 1]
    r8 = t172;

    // 0x1418a4189: and r8b, byte ptr [rbp - 2]
    r8 = t173;

    // 0x1418a418d: or r8b, byte ptr [rbp - 0xb0]
    r8 = t174;

    // 0x1418a4194: movzx r8d, r8b
    r8 = t175;

    // 0x1418a41a4: mov r11, qword ptr [rbp - 0x100]
    r11 = v4133;

    // 0x1418a41ab: mov r10, r11
    r10 = v7790;

    // 0x1418a41b2: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4120;

    // 0x1418a41b9: mov rax, rbx
    rax = v7798;

    // 0x1418a41bf: mov rcx, rdx
    rcx = v7803;

    // 0x1418a41c2: add rcx, r10
    rcx = v7794;

    // 0x1418a41e4: add rdx, r10
    rdx = v7825;

    // 0x1418a41e7: add rdx, rcx
    rdx = v7819;

    // 0x1418a41ea: add rax, rbx
    rax = v7798;

    // 0x1418a41f0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2673;

    // 0x1418a41f7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7300;

    // 0x1418a420a: mov rax, qword ptr [rbp - 0x120]
    rax = v4146;

    // 0x1418a4211: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4252;

    // 0x1418a421b: mov r11, qword ptr [rbp - 0x68]
    r11 = v4978;

    // 0x1418a421f: mov rbx, r11
    rbx = v7926;

    // 0x1418a4222: mov r10, r15
    r10 = v7635;

    // 0x1418a4225: or rbx, r15
    rbx = v7635;

    // 0x1418a4228: mov r15, qword ptr [rbp - 0x20]
    r15 = v5341;

    // 0x1418a422c: or rbx, r15
    rbx = v7939;

    // 0x1418a422f: or rbx, r13
    rbx = v7584;

    // 0x1418a4236: add rcx, rax
    rcx = v7914;

    // 0x1418a423d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4517;

    // 0x1418a4241: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4159;

    // 0x1418a4248: sub rdx, rcx
    rdx = v7980;

    // 0x1418a424b: mov rax, qword ptr [rbp - 0x30]
    rax = v4873;

    // 0x1418a4253: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4265;

    // 0x1418a425a: sub rsi, rcx
    rsi = v7996;

    // 0x1418a425d: sub rsi, rdx
    rsi = v7998;

    // 0x1418a4260: add rdx, rcx
    rdx = v7978;

    // 0x1418a4267: add rsi, rdx
    rsi = v8014;

    // 0x1418a427b: imul rcx, qword ptr [rbp - 0x158]
    rcx = t176;

    // 0x1418a4283: mov rdx, r12
    rdx = v7654;

    // 0x1418a4286: or rdx, r10
    rdx = v8051;

    // 0x1418a4289: mov r12, r10
    r12 = v7930;

    // 0x1418a4297: or rdx, qword ptr [rbp - 0xa8]
    rdx = v8073;

    // 0x1418a42a5: or rdx, r13
    rdx = v8087;

    // 0x1418a42a8: or rdx, qword ptr [rbp - 0x10]
    rdx = v8094;

    // 0x1418a42b0: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3214;

    // 0x1418a42b7: imul rsi, rdx
    rsi = v8119;

    // 0x1418a42bb: add rsi, rcx
    rsi = t177;

    // 0x1418a42cf: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3176;

    // 0x1418a42da: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3629;

    // 0x1418a42e4: mov r10, rdx
    r10 = v8154;

    // 0x1418a42ee: add rsi, r10
    rsi = v8152;

    // 0x1418a42f1: sub rcx, r10
    rcx = v8168;

    // 0x1418a42f4: sub rdx, r10
    rdx = v8154;

    // 0x1418a42f7: mov r10, rcx
    r10 = v8184;

    // 0x1418a42fe: mov r13, r11
    r13 = v7926;

    // 0x1418a4301: add rsi, r10
    rsi = v8176;

    // 0x1418a4304: sub rdx, r10
    rdx = v8192;

    // 0x1418a4307: sub rcx, r10
    rcx = v8184;

    // 0x1418a430e: add rsi, rdx
    rsi = v8208;

    // 0x1418a4311: sub rcx, rdx
    rcx = v8224;

    // 0x1418a4314: mov r15, qword ptr [rbp - 0x50]
    r15 = v7593;

    // 0x1418a4318: mov rax, r15
    rax = v8252;

    // 0x1418a431b: or rax, r12
    rax = v8060;

    // 0x1418a4326: add rcx, rsi
    rcx = v8236;

    // 0x1418a4330: mov r12, qword ptr [rbp - 0x88]
    r12 = v4811;

    // 0x1418a4399: or r9, r12
    r9 = v8443;

    // 0x1418a43aa: mov rax, qword ptr [rbp - 0x138]
    rax = v4185;

    // 0x1418a43b1: sub r9, rax
    r9 = v8461;

    // 0x1418a43e1: or rcx, r12
    rcx = v8443;

    // 0x1418a43f6: sub rdi, rdx
    rdi = v8566;

    // 0x1418a43f9: mov r12, qword ptr [rbp - 0x20]
    r12 = v5341;

    // 0x1418a4405: sub rcx, rdx
    rcx = v8586;

    // 0x1418a4408: sub rcx, rdi
    rcx = v8590;

    // 0x1418a4416: sub rsi, r9
    rsi = v8617;

    // 0x1418a4419: add rdx, rdi
    rdx = v8582;

    // 0x1418a441c: sub rsi, rdi
    rsi = v8621;

    // 0x1418a441f: add rdx, rcx
    rdx = v8606;

    // 0x1418a4422: sub rsi, rcx
    rsi = v8637;

    // 0x1418a4425: mov r15, qword ptr [rbp - 0x48]
    r15 = v7930;

    // 0x1418a442d: add rsi, rdx
    rsi = v8645;

    // 0x1418a4437: mov r11, qword ptr [rbp - 0x60]
    r11 = v4517;

    // 0x1418a443b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4198;

    // 0x1418a4442: sub r11, rcx
    r11 = t178;

    // 0x1418a4449: add r11, rcx
    r11 = v8688;

    // 0x1418a444c: mov r9, qword ptr [rbp - 0x148]
    r9 = v4224;

    // 0x1418a4453: mov rsi, r9
    rsi = v8710;

    // 0x1418a445a: mov r10, qword ptr [rbp - 0x150]
    r10 = v4211;

    // 0x1418a4461: mov rax, r10
    rax = v8718;

    // 0x1418a4467: mov rcx, rax
    rcx = v8722;

    // 0x1418a446a: mov rdi, rdx
    rdi = v8723;

    // 0x1418a446d: add rdi, rsi
    rdi = v8714;

    // 0x1418a448f: add rdx, rsi
    rdx = v8752;

    // 0x1418a4492: add rdx, rdi
    rdx = v8741;

    // 0x1418a4495: add rax, r10
    rax = v8718;

    // 0x1418a44b0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5635;

    // 0x1418a44be: add rcx, qword ptr [rbp - 0xe0]
    rcx = v5694;

    // 0x1418a44d3: mov rdx, rcx
    rdx = v8838;

    // 0x1418a44e4: add rcx, qword ptr [rbp - 0x160]
    rcx = v4237;

    // 0x1418a44eb: imul rcx, qword ptr [rbp - 0x70]
    rcx = v8860;

    // 0x1418a44f0: add rcx, rax
    rcx = v8868;

    // 0x1418a4504: mov rax, rcx
    rax = v8891;

    // 0x1418a4507: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4677;

    // 0x1418a4511: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4978;

    // 0x1418a4519: add rax, rdx
    rax = v8895;

    // 0x1418a451c: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5313;

    // 0x1418a4537: sub rsi, rdx
    rsi = v8921;

    // 0x1418a453a: mov rdi, rsi
    rdi = v8943;

    // 0x1418a454a: mov r8, qword ptr [rbp - 0x10]
    r8 = v6255;

    // 0x1418a4552: lea rdi, [rax + rdx]
    rdi = v8911;

    // 0x1418a4556: add rdi, r8
    rdi = v8969;

    // 0x1418a4559: mov r10, r8
    r10 = v8965;

    // 0x1418a455c: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6508;

    // 0x1418a4563: sub r11, rdi
    r11 = t179;

    // 0x1418a4570: add r8, r11
    r8 = t180;

    // 0x1418a4578: sub rsi, r10
    rsi = v8955;

    // 0x1418a457b: sub rsi, r8
    rsi = v9005;

    // 0x1418a4586: sub rdi, r8
    rdi = v9025;

    // 0x1418a4589: sub rdi, rsi
    rdi = v9033;

    // 0x1418a459a: add rax, rdx
    rax = v9061;

    // 0x1418a459d: add rax, r10
    rax = v9069;

    // 0x1418a45a0: add rax, r8
    rax = v9077;

    // 0x1418a45a3: add rax, rsi
    rax = v9085;

    // 0x1418a45b3: add rcx, rdi
    rcx = v9103;

    // 0x1418a45c7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4873;

    // 0x1418a45cf: add rax, qword ptr [rbp - 0x170]
    rax = v4172;

    // 0x1418a45ee: lea rsi, [rcx + rdx]
    rsi = v9152;

    // 0x1418a45f6: sub rcx, rsi
    rcx = v9148;

    // 0x1418a4603: add rdi, rcx
    rdi = v9168;

    // 0x1418a460a: sub rcx, rdi
    rcx = v9160;

    // 0x1418a460d: add rcx, rdx
    rcx = v9152;

    // 0x1418a4615: add rsi, rax
    rsi = v9138;

    // 0x1418a4618: add rsi, rdi
    rsi = v9202;

    // 0x1418a461b: add rsi, rcx
    rsi = v9210;

    // 0x1418a462f: mov r12, r14
    r12 = v7866;

    // 0x1418a4639: pop rbp
    rbp = v2057;

    // 0x14043cccd: mov rsp, r12
    rsp = v9244;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7637;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7959;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8026;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8125;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8278;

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
    r10 = v8667;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8702;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8872;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043ccdd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t181;
    *(uint8_t*)0x7fff001fee4e = t182;
    *(uint8_t*)0x7fff001fee4d = t183;
    *(uint8_t*)0x7fff001fee4c = t184;
    *(uint8_t*)0x7fff001fee4b = t185;
    *(uint8_t*)0x7fff001fee4a = t186;
    *(uint8_t*)0x7fff001fee49 = t187;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t188;
    *(uint8_t*)0x7fff001fee76 = t189;
    *(uint8_t*)0x7fff001fee75 = t190;
    *(uint8_t*)0x7fff001fee74 = t191;
    *(uint8_t*)0x7fff001fee73 = t192;
    *(uint8_t*)0x7fff001fee72 = t193;
    *(uint8_t*)0x7fff001fee71 = t194;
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
    *(uint8_t*)0x7fff001fee97 = t195;
    *(uint8_t*)0x7fff001fee96 = t196;
    *(uint8_t*)0x7fff001fee95 = t197;
    *(uint8_t*)0x7fff001fee94 = t198;
    *(uint8_t*)0x7fff001fee93 = t199;
    *(uint8_t*)0x7fff001fee92 = t200;
    *(uint8_t*)0x7fff001fee91 = t201;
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
    *(uint8_t*)0x7fff001feecf = t202;
    *(uint8_t*)0x7fff001feece = t203;
    *(uint8_t*)0x7fff001feecd = t204;
    *(uint8_t*)0x7fff001feecc = t205;
    *(uint8_t*)0x7fff001feecb = t206;
    *(uint8_t*)0x7fff001feeca = t207;
    *(uint8_t*)0x7fff001feec9 = t208;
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
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001fef2f = t216;
    *(uint8_t*)0x7fff001fef2e = t217;
    *(uint8_t*)0x7fff001fef2d = t218;
    *(uint8_t*)0x7fff001fef2c = t219;
    *(uint8_t*)0x7fff001fef2b = t220;
    *(uint8_t*)0x7fff001fef2a = t221;
    *(uint8_t*)0x7fff001fef29 = t222;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t223;
    *(uint8_t*)0x7fff001fef3e = t224;
    *(uint8_t*)0x7fff001fef3d = t225;
    *(uint8_t*)0x7fff001fef3c = t226;
    *(uint8_t*)0x7fff001fef3b = t227;
    *(uint8_t*)0x7fff001fef3a = t228;
    *(uint8_t*)0x7fff001fef39 = t229;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t230;
    *(uint8_t*)0x7fff001fef46 = t231;
    *(uint8_t*)0x7fff001fef45 = t232;
    *(uint8_t*)0x7fff001fef44 = t233;
    *(uint8_t*)0x7fff001fef43 = t234;
    *(uint8_t*)0x7fff001fef42 = t235;
    *(uint8_t*)0x7fff001fef41 = t236;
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
    *(uint8_t*)0x7fff001fef67 = t237;
    *(uint8_t*)0x7fff001fef66 = t238;
    *(uint8_t*)0x7fff001fef65 = t239;
    *(uint8_t*)0x7fff001fef64 = t240;
    *(uint8_t*)0x7fff001fef63 = t241;
    *(uint8_t*)0x7fff001fef62 = t242;
    *(uint8_t*)0x7fff001fef61 = t243;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t244;
    *(uint8_t*)0x7fff001fef96 = t245;
    *(uint8_t*)0x7fff001fef95 = t246;
    *(uint8_t*)0x7fff001fef94 = t247;
    *(uint8_t*)0x7fff001fef93 = t248;
    *(uint8_t*)0x7fff001fef92 = t249;
    *(uint8_t*)0x7fff001fef91 = t250;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t251;
    *(uint8_t*)0x7fff001fef9e = t252;
    *(uint8_t*)0x7fff001fef9d = t253;
    *(uint8_t*)0x7fff001fef9c = t254;
    *(uint8_t*)0x7fff001fef9b = t255;
    *(uint8_t*)0x7fff001fef9a = t256;
    *(uint8_t*)0x7fff001fef99 = t257;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t258;
    *(uint8_t*)0x7fff001fefb6 = t259;
    *(uint8_t*)0x7fff001fefb5 = t260;
    *(uint8_t*)0x7fff001fefb4 = t261;
    *(uint8_t*)0x7fff001fefb3 = t262;
    *(uint8_t*)0x7fff001fefb2 = t263;
    *(uint8_t*)0x7fff001fefb1 = t264;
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

    // 0x1403cb75b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142bc8021: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142bc8032: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418a328c: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418a32b0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc9c4e0144e8b1f85;

    // 0x1418a32b6: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2813;

    // 0x1418a32c6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc9c4e0144e8b1f86;

    // 0x1418a3305: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2888;

    // 0x1418a3313: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
    *(uint64_t*)0x7fff001fee20 = v2905;

    // 0x1418a3337: cmp rsi, rdx
    *(bytes<0>*)<sym> = t272;

    // 0x1418a333a: mov edx, r9d
    *(bytes<0>*)<sym> = t273;

    // 0x1418a333d: adc edx, 0x7fffffff
    *(bytes<0>*)<sym> = t274;

    // 0x1418a3343: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t275;
    *(uint8_t*)0x7fff001fee1e = t276;
    *(uint8_t*)0x7fff001fee1d = t277;
    *(uint8_t*)0x7fff001fee1c = t278;
    *(uint8_t*)0x7fff001fee1b = t279;
    *(uint8_t*)0x7fff001fee1a = t280;
    *(uint8_t*)0x7fff001fee19 = t281;
    *(uint64_t*)0x7fff001fee18 = v2965;

    // 0x1418a3351: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t282;
    *(uint8_t*)0x7fff001fecde = t283;
    *(uint8_t*)0x7fff001fecdd = t284;
    *(uint8_t*)0x7fff001fecdc = t285;
    *(uint8_t*)0x7fff001fecdb = t286;
    *(uint8_t*)0x7fff001fecda = t287;
    *(uint8_t*)0x7fff001fecd9 = t288;
    *(uint64_t*)0x7fff001fecd8 = v2991;

    // 0x1418a338f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1418a33d4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2845;

    // 0x1418a33db: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3157;

    // 0x1418a341d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t289;
    *(uint8_t*)0x7fff001fecce = t290;
    *(uint8_t*)0x7fff001feccd = t291;
    *(uint8_t*)0x7fff001feccc = t292;
    *(uint8_t*)0x7fff001feccb = t293;
    *(uint8_t*)0x7fff001fecca = t294;
    *(uint8_t*)0x7fff001fecc9 = t295;
    *(uint64_t*)0x7fff001fecc8 = v3214;

    // 0x1418a3458: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1418a349d: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a34a4: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x37baa20;

    // 0x1418a34e4: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a34f2: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a34fc: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x77415b8;

    // 0x1418a3522: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xbb;
    *(uint8_t*)0x7fff001fed3e = 0x7b;
    *(uint8_t*)0x7fff001fed3d = 0xa0;
    *(uint8_t*)0x7fff001fed3c = 0xad;
    *(uint8_t*)0x7fff001fed3b = 0xc3;
    *(uint8_t*)0x7fff001fed3a = 0x7b;
    *(uint8_t*)0x7fff001fed39 = 0xaa;
    *(uint64_t*)0x7fff001fed38 = v3629;

    // 0x1418a3529: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3176;

    // 0x1418a3537: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3662;

    // 0x1418a354c: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a3657: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t296;
    *(uint8_t*)0x7fff001fedf6 = t297;
    *(uint8_t*)0x7fff001fedf5 = t298;
    *(uint8_t*)0x7fff001fedf4 = t299;
    *(uint8_t*)0x7fff001fedf3 = t300;
    *(uint8_t*)0x7fff001fedf2 = t301;
    *(uint8_t*)0x7fff001fedf1 = t302;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1418a366f: cmp rdx, 1
    *(bytes<0>*)<sym> = t303;

    // 0x1418a3677: sbb edi, -1
    *(bytes<0>*)<sym> = t304;

    // 0x1418a367a: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
    *(uint64_t*)0x7fff001fee20 = v4065;

    // 0x1418a367e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t312;

    // 0x1418a368b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x5e;
    *(uint8_t*)0x7fff001fed6e = 0x2a;
    *(uint8_t*)0x7fff001fed6d = 0xdf;
    *(uint8_t*)0x7fff001fed6c = 0x2f;
    *(uint8_t*)0x7fff001fed6b = 0x99;
    *(uint8_t*)0x7fff001fed6a = 0xbb;
    *(uint8_t*)0x7fff001fed69 = 0xe0;
    *(uint64_t*)0x7fff001fed68 = v4094;

    // 0x1418a3696: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t313;
    *(uint8_t*)0x7fff001fed4e = t314;
    *(uint8_t*)0x7fff001fed4d = t315;
    *(uint8_t*)0x7fff001fed4c = t316;
    *(uint8_t*)0x7fff001fed4b = t317;
    *(uint8_t*)0x7fff001fed4a = t318;
    *(uint8_t*)0x7fff001fed49 = t319;
    *(uint64_t*)0x7fff001fed48 = v4107;

    // 0x1418a36a1: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4120;

    // 0x1418a36ac: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4133;

    // 0x1418a36b7: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v4146;

    // 0x1418a36c5: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t320;
    *(uint8_t*)0x7fff001feda6 = t321;
    *(uint8_t*)0x7fff001feda5 = t322;
    *(uint8_t*)0x7fff001feda4 = t323;
    *(uint8_t*)0x7fff001feda3 = t324;
    *(uint8_t*)0x7fff001feda2 = t325;
    *(uint8_t*)0x7fff001feda1 = t326;
    *(uint64_t*)0x7fff001feda0 = v4159;

    // 0x1418a36d3: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v4172;

    // 0x1418a36e1: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4185;

    // 0x1418a36ef: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t327;
    *(uint8_t*)0x7fff001fecf6 = t328;
    *(uint8_t*)0x7fff001fecf5 = t329;
    *(uint8_t*)0x7fff001fecf4 = t330;
    *(uint8_t*)0x7fff001fecf3 = t331;
    *(uint8_t*)0x7fff001fecf2 = t332;
    *(uint8_t*)0x7fff001fecf1 = t333;
    *(uint64_t*)0x7fff001fecf0 = v4198;

    // 0x1418a36fd: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4211;

    // 0x1418a370b: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4224;

    // 0x1418a3719: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t334;
    *(uint8_t*)0x7fff001fecd6 = t335;
    *(uint8_t*)0x7fff001fecd5 = t336;
    *(uint8_t*)0x7fff001fecd4 = t337;
    *(uint8_t*)0x7fff001fecd3 = t338;
    *(uint8_t*)0x7fff001fecd2 = t339;
    *(uint8_t*)0x7fff001fecd1 = t340;
    *(uint64_t*)0x7fff001fecd0 = v4237;

    // 0x1418a3728: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4252;

    // 0x1418a3733: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4265;

    // 0x1418a373c: sbb edx, 0
    *(bytes<0>*)<sym> = t341;

    // 0x1418a374d: neg edx
    *(bytes<0>*)<sym> = t342;

    // 0x1418a374f: shr edx, 0x1e
    *(bytes<0>*)<sym> = t343;

    // 0x1418a3752: and edx, 1
    *(bytes<0>*)<sym> = t344;

    // 0x1418a3759: shr esi, 0x1e
    *(bytes<0>*)<sym> = t345;

    // 0x1418a375c: and esi, 1
    *(bytes<0>*)<sym> = t346;

    // 0x1418a3761: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t347;
    *(uint8_t*)0x7fff001fee1e = t348;
    *(uint8_t*)0x7fff001fee1d = t349;
    *(uint8_t*)0x7fff001fee1c = t350;
    *(uint8_t*)0x7fff001fee1b = t351;
    *(uint8_t*)0x7fff001fee1a = t352;
    *(uint8_t*)0x7fff001fee19 = t353;
    *(uint64_t*)0x7fff001fee18 = v4329;

    // 0x1418a3799: movzx esi, cl
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x1418a379c: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t356;
    *(uint8_t*)0x7fff001fed86 = t357;
    *(uint8_t*)0x7fff001fed85 = t358;
    *(uint8_t*)0x7fff001fed84 = t359;
    *(uint8_t*)0x7fff001fed83 = t360;
    *(uint8_t*)0x7fff001fed82 = t361;
    *(uint8_t*)0x7fff001fed81 = t362;
    *(uint64_t*)0x7fff001fed80 = v4435;

    // 0x1418a3829: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4517;

    // 0x1418a386a: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xb4;
    *(uint8_t*)0x7fff001fed06 = 0x8c;
    *(uint8_t*)0x7fff001fed05 = 0xb9;
    *(uint8_t*)0x7fff001fed04 = 0xa4;
    *(uint8_t*)0x7fff001fed03 = 0x4d;
    *(uint8_t*)0x7fff001fed02 = 0x63;
    *(uint8_t*)0x7fff001fed01 = 0xe5;
    *(uint64_t*)0x7fff001fed00 = v4677;

    // 0x1418a38bb: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001ff00f = 0xbb;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0xc3;
    *(uint8_t*)0x7fff001ff00a = 0x7b;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
    *(uint64_t*)0x7fff001ff008 = v3636;

    // 0x1418a38d5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd6ea6a6ac7c2800c;

    // 0x1418a3915: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4873;

    // 0x1418a3969: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4978;

    // 0x1418a3982: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcd4510f6722832fa;

    // 0x1418a3988: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5026;

    // 0x1418a3992: mov dword ptr [rbp - 0x7c], ebx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1418a39d0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x273d6cc5bc99510b;

    // 0x1418a39d6: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5123;

    // 0x1418a39e1: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1418a3a2a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9ec2706c18eb1d2;

    // 0x1418a3a30: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5240;

    // 0x1418a3a3a: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1418a3a6c: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x57;
    *(uint8_t*)0x7fff001fed26 = 0xb5;
    *(uint8_t*)0x7fff001fed25 = 0xbf;
    *(uint8_t*)0x7fff001fed24 = 0xe0;
    *(uint8_t*)0x7fff001fed23 = 0x98;
    *(uint8_t*)0x7fff001fed22 = 0x50;
    *(uint8_t*)0x7fff001fed21 = 0x8;
    *(uint64_t*)0x7fff001fed20 = v5313;

    // 0x1418a3a7c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5341;

    // 0x1418a3a97: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5379;

    // 0x1418a3aae: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5404;

    // 0x1418a3ac9: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4811;

    // 0x1418a3aea: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a3b00: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a3b0e: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a3b27: cmp rdx, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a3b2f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5635;

    // 0x1418a3b36: sub r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t363;

    // 0x1418a3b5b: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5694;

    // 0x1418a3b73: cmp rcx, rdi
    *(bytes<0>*)<sym> = v5716;

    // 0x1418a3b76: adc r8d, 0
    *(bytes<0>*)<sym> = t364;

    // 0x1418a3b81: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffc4;

    // 0x1418a3b8c: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1418a3b92: cmp rax, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x1418a3b98: adc edx, 0
    *(bytes<0>*)<sym> = t366;

    // 0x1418a3b9b: shr edx, 0x1e
    *(bytes<0>*)<sym> = t367;

    // 0x1418a3b9e: and edx, 1
    *(bytes<0>*)<sym> = t368;

    // 0x1418a3d05: movzx eax, r15b
    *(bytes<0>*)<sym> = t369;
    *(bytes<0>*)<sym> = t370;

    // 0x1418a3d09: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = t371;
    *(uint8_t*)0x7fff001fedbe = t372;
    *(uint8_t*)0x7fff001fedbd = t373;
    *(uint8_t*)0x7fff001fedbc = v6244;
    *(uint32_t*)0x7fff001fedbc = v6245;

    // 0x1418a3d0f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6255;

    // 0x1418a3d1a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6273;

    // 0x1418a3d2e: cmp r8, rax
    *(bytes<0>*)<sym> = t374;

    // 0x1418a3d31: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t375;
    *(uint8_t*)0x7fff001fee2e = t375;

    // 0x1418a3d6e: cmp rsi, rax
    *(bytes<0>*)<sym> = t376;

    // 0x1418a3d71: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t377;
    *(uint8_t*)0x7fff001fee2f = t377;

    // 0x1418a3dae: cmp rsi, rax
    *(bytes<0>*)<sym> = t378;

    // 0x1418a3db5: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t379;
    *(uint8_t*)0x7fff001fee2d = t379;

    // 0x1418a3de8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t380;
    *(uint8_t*)0x7fff001fed5e = t381;
    *(uint8_t*)0x7fff001fed5d = t382;
    *(uint8_t*)0x7fff001fed5c = t383;
    *(uint8_t*)0x7fff001fed5b = t384;
    *(uint8_t*)0x7fff001fed5a = t385;
    *(uint8_t*)0x7fff001fed59 = t386;
    *(uint64_t*)0x7fff001fed58 = v6508;

    // 0x1418a3f03: movzx edx, dl
    *(bytes<0>*)<sym> = t387;
    *(bytes<0>*)<sym> = t388;

    // 0x1418a3f0d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6848;

    // 0x1418a3f64: cmp al, r8b
    *(bytes<0>*)<sym> = 0xec;

    // 0x1418a3f6e: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1418a3f74: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1418a3f79: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x1e;

    // 0x1418a3f9b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7115;

    // 0x1418a402a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x4f;
    *(uint8_t*)0x7fff001fee0e = 0xe4;
    *(uint8_t*)0x7fff001fee0d = 0x9e;
    *(uint8_t*)0x7fff001fee0c = 0xae;
    *(uint8_t*)0x7fff001fee0b = 0xf9;
    *(uint8_t*)0x7fff001fee0a = 0x9b;
    *(uint8_t*)0x7fff001fee09 = 0xea;
    *(uint64_t*)0x7fff001fee08 = v7300;

    // 0x1418a40cf: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a4120: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7593;

    // 0x1418a4194: movzx r8d, r8b
    *(bytes<0>*)<sym> = t389;
    *(bytes<0>*)<sym> = t390;

    // 0x1418a41fb: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = 0x4f;
    *(uint8_t*)0x7fff001fee46 = 0xe4;
    *(uint8_t*)0x7fff001fee45 = 0x9e;
    *(uint8_t*)0x7fff001fee44 = 0xae;
    *(uint8_t*)0x7fff001fee43 = 0xf9;
    *(uint8_t*)0x7fff001fee42 = 0x9b;
    *(uint8_t*)0x7fff001fee41 = 0xea;
    *(uint64_t*)0x7fff001fee40 = v7868;

    // 0x1418a41fe: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7637;

    // 0x1418a4202: mov qword ptr [r14 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7850;

    // 0x1418a4206: mov qword ptr [r14 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7858;

    // 0x1418a4239: mov qword ptr [r14 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7959;

    // 0x1418a426a: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8026;

    // 0x1418a428c: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7930;

    // 0x1418a42ac: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8101;

    // 0x1418a42be: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t391;
    *(uint8_t*)0x7fff001fef2e = t392;
    *(uint8_t*)0x7fff001fef2d = t393;
    *(uint8_t*)0x7fff001fef2c = t394;
    *(uint8_t*)0x7fff001fef2b = t395;
    *(uint8_t*)0x7fff001fef2a = t396;
    *(uint8_t*)0x7fff001fef29 = t397;
    *(uint64_t*)0x7fff001fef28 = v8125;

    // 0x1418a431e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8256;

    // 0x1418a4329: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xbb;
    *(uint8_t*)0x7fff001fef36 = 0x7b;
    *(uint8_t*)0x7fff001fef35 = 0xa0;
    *(uint8_t*)0x7fff001fef34 = 0xad;
    *(uint8_t*)0x7fff001fef33 = 0xc3;
    *(uint8_t*)0x7fff001fef32 = 0x7b;
    *(uint8_t*)0x7fff001fef31 = 0xaa;
    *(uint64_t*)0x7fff001fef30 = v8278;

    // 0x1418a4358: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a4365: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a43c6: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1418a43d0: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x5;

    // 0x1418a4430: mov qword ptr [r14 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8667;

    // 0x1418a449b: mov qword ptr [r14 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t398;
    *(uint8_t*)0x7fff001fef96 = t399;
    *(uint8_t*)0x7fff001fef95 = t400;
    *(uint8_t*)0x7fff001fef94 = t401;
    *(uint8_t*)0x7fff001fef93 = t402;
    *(uint8_t*)0x7fff001fef92 = t403;
    *(uint8_t*)0x7fff001fef91 = t404;
    *(uint64_t*)0x7fff001fef90 = v8702;

    // 0x1418a44a2: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8772;

    // 0x1418a44a9: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8780;

    // 0x1418a44f3: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
    *(uint64_t*)0x7fff001fefb0 = v8872;

    // 0x1418a45b6: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x4f;
    *(uint8_t*)0x7fff001fefde = 0xe3;
    *(uint8_t*)0x7fff001fefdd = 0x50;
    *(uint8_t*)0x7fff001fefdc = 0xa;
    *(uint8_t*)0x7fff001fefdb = 0x5b;
    *(uint8_t*)0x7fff001fefda = 0x79;
    *(uint8_t*)0x7fff001fefd9 = 0xa0;
    *(uint64_t*)0x7fff001fefd8 = v9111;

    // 0x14043ccd0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x14043ccd5;

    // 0x14043ccdd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x14043cce1;

    // 0xbb7ba0adc37bbf18: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = 0xa0;
```
