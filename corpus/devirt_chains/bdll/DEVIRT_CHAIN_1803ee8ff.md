# Devirtualized pseudocode — chain bdll_1803ee8ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ee8ff` |
| seed | `0x9fc44bdd8d32b854` |
| insns_emulated | `3693` |
| expected_insns | `981` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x34f86c756b08cb50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 983 |
| raw mem_writes | 6480 |
| stmts after lifting | 2355 |
| constant-only writes before fold | 1043 |
| constant-only writes after fold  | 1043 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 507 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x34f86c756b08b708
   rcx = 0x7db44e529d5670c2
   rdx = 0xd13f181f35f05c38
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x34f86c756b08cb52
```

## CSE common sub-expressions

```
    t1 = (v3239 ^ v3237)
    t2 = (v3241 * v3237)
    t3 = (v3252 >> 0x3c)
    t4 = (v3261 >> 0x20)
    t5 = (v3263 >> (zext<64>(extract<7:0>(v3254)) & 0x3f))
    t6 = (v3270 ^ v3248)
    t7 = (v3286 ^ v3284)
    t8 = (v3288 * v3284)
    t9 = (v3299 >> 0x3c)
   t10 = (v3308 >> 0x20)
   t11 = (v3310 >> (zext<64>(extract<7:0>(v3301)) & 0x3f))
   t12 = (v3277 * v3237)
   t13 = (v3317 ^ v3295)
   t14 = (v3328 * v3284)
   t15 = (v3335 ^ v3324)
   t16 = (v3348 ^ v3346)
   t17 = (v3350 * v3346)
   t18 = (v3361 >> 0x3c)
   t19 = (v3370 >> 0x20)
   t20 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t21 = (v3386 ^ v3339)
   t22 = (v3379 ^ v3357)
   t23 = (v3395 * v3346)
   t24 = (v3402 ^ v3324)
   t25 = (v3413 ^ v3406)
   t26 = (v3415 | v3388)
   t27 = concat(0x0, ((v3471 == 1) ? 0x1 : 0x0))
   t28 = (v3488 ^ v3486)
   t29 = (v3490 * v3486)
   t30 = (v3501 >> 0x3c)
   t31 = (v3510 >> 0x20)
   t32 = (v3512 >> (zext<64>(extract<7:0>(v3503)) & 0x3f))
   t33 = (v3519 ^ v3497)
   t34 = (v3526 * v3486)
   t35 = (v3533 ^ v3324)
   t36 = (v3544 ^ v3537)
   t37 = concat(0x0, ((v3551 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3568)
   t39 = (v3578 * v3576)
   t40 = (v3593 + v2234)
   t41 = (v3616 - v3422)
   t42 = (v3733 + v3618)
   t43 = (v3748 + v3740)
   t44 = (v3235 ^ v3780)
   t45 = (v3782 * v3780)
   t46 = (v3793 >> 0x3c)
   t47 = (v3802 >> 0x20)
   t48 = (v3804 >> (zext<64>(extract<7:0>(v3795)) & 0x3f))
   t49 = (v3811 ^ v3789)
   t50 = (v3839 * v3780)
   t51 = (v3846 ^ v3324)
   t52 = (v3895 + v3850)
   t53 = (v3897 * v3580)
   t54 = (v3916 - v3923)
   t55 = (v3935 + v3927)
   t56 = (v3945 + v3923)
   t57 = (v3961 ^ v3959)
   t58 = (v3965 * v3959)
   t59 = (v3976 >> 0x3c)
   t60 = (v3985 >> 0x20)
   t61 = (v3987 >> (zext<64>(extract<7:0>(v3978)) & 0x3f))
   t62 = (v4003 ^ v4001)
   t63 = (v4007 * v4001)
   t64 = (v4018 >> 0x3c)
   t65 = (v4027 >> 0x20)
   t66 = (v4029 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
   t67 = (v3994 ^ v3972)
   t68 = (v4043 * v3959)
   t69 = (v4036 ^ v4014)
   t70 = (v4054 * v4001)
   t71 = (v4061 ^ v4050)
   t72 = (v4072 ^ v4065)
   t73 = (v4096 ^ v4094)
   t74 = (v4098 * v4094)
   t75 = (v4109 >> 0x3c)
   t76 = (v4118 >> 0x20)
   t77 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t78 = (v4127 ^ v4105)
   t79 = (v4134 * v4094)
   t80 = (v4141 ^ v4050)
   t81 = (v4152 ^ v4145)
   t82 = (v4176 ^ v4174)
   t83 = (v4189 * v4174)
   t84 = (v4200 >> 0x3c)
   t85 = (v4209 >> 0x20)
   t86 = (v4211 >> (zext<64>(extract<7:0>(v4202)) & 0x3f))
   t87 = (v4218 ^ v4196)
   t88 = (v4225 * v4174)
   t89 = (v4232 ^ v4050)
   t90 = (v4243 ^ v4236)
   t91 = (v4300 - v3949)
   t92 = (v4325 | v4081)
   t93 = (v4327 | v4252)
   t94 = concat(0x0, ((v4346 == 1) ? 0x1 : 0x0))
   t95 = (v4352 ^ v4350)
   t96 = (v4354 * v4350)
   t97 = (v4365 >> 0x3c)
   t98 = (v4374 >> 0x20)
   t99 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
  t100 = (v4383 ^ v4361)
  t101 = (v4390 * v4350)
  t102 = (v4397 ^ v4050)
  t103 = (v4401 - v3949)
  t104 = (v4408 - v4310)
  t105 = (v4424 + v4416)
  t106 = zext<?>(v4434)
  t107 = (v4426 * v4435)
  t108 = (v4472 & v4470)
  t109 = -(v4505)
  t110 = (v4507 & v4470)
  t111 = (v4522 - v4492)
  t112 = (v4457 >> 0x25)
  t113 = (v4492 >> 0x25)
  t114 = (v4524 & v4470)
  t115 = zext<?>(v4572)
  t116 = zext<?>(v4575)
  t117 = zext<?>(v4592)
  t118 = zext<?>(v4601)
  t119 = (v4602 << 0x25)
  t120 = (v4610 | v4557)
  t121 = (v4626 ^ v4624)
  t122 = (v4628 * v4624)
  t123 = (v4639 >> 0x3c)
  t124 = (v4648 >> 0x20)
  t125 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
  t126 = (v4657 ^ v4635)
  t127 = (v4664 * v4624)
  t128 = (v4617 ^ v4675)
  t129 = (v4679 * v4675)
  t130 = (v4690 >> 0x3c)
  t131 = (v4699 >> 0x20)
  t132 = (v4701 >> (zext<64>(extract<7:0>(v4692)) & 0x3f))
  t133 = (v4708 ^ v4686)
  t134 = (v4715 * v4675)
  t135 = (v4722 ^ v4671)
  t136 = (v4735 ^ v4733)
  t137 = (v4737 * v4733)
  t138 = (v4748 >> 0x3c)
  t139 = (v4757 >> 0x20)
  t140 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
  t141 = (v4773 ^ v4726)
  t142 = (v4766 ^ v4744)
  t143 = (v4782 * v4733)
  t144 = (v4789 ^ v4671)
  t145 = (v4800 ^ v4793)
  t146 = (v4802 | v4775)
  t147 = concat(extract<63:8>(v4005), ((v4814 == 1) ? 0x1 : 0x0))
  t148 = (v4842 ^ v4829)
  t149 = (v4844 * v4829)
  t150 = (v4855 >> 0x3c)
  t151 = (v4864 >> 0x20)
  t152 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
  t153 = (v4873 ^ v4851)
  t154 = (v4880 * v4829)
  t155 = concat(0x0, (0x1 & ((v4814 == 1) ? 0x1 : 0x0)))
  t156 = (v4887 ^ v4671)
  t157 = (v4905 ^ v4898)
  t158 = concat(0x0, ((v4912 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v4930)
  t160 = zext<?>(v4933)
  t161 = (v4954 ^ v4952)
  t162 = (v4956 * v4952)
  t163 = (v4967 >> 0x3c)
  t164 = (v4976 >> 0x20)
  t165 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
  t166 = (v4985 ^ v4963)
  t167 = (v4992 * v4952)
  t168 = (v4999 ^ v4671)
  t169 = (v5021 - v3949)
  t170 = (v5023 - v5031)
  t171 = (v5033 - v4453)
  t172 = (v5062 + v5054)
  t173 = (v5064 * v4934)
  t174 = (v5031 + v5041)
  t175 = (v5204 + v3949)
  t176 = (v5217 + v5178)
  t177 = -(v5225)
  t178 = (v5233 + v5241)
  t179 = (v5243 + 0x5eb8)
  t180 = (v5720 - v3949)
  t181 = (v5722 - v4310)
  t182 = (v5730 - v4453)
  t183 = (v5738 - v5746)
  t184 = (v5748 - v5756)
  t185 = (v5766 + v5758)
  t186 = (v3949 + v5400)
  t187 = (v5776 + v5204)
  t188 = (v5784 + v5746)
  t189 = (v5792 + v5756)
  t190 = (v5808 + v5800)
  t191 = (v5882 | v3466)
  t192 = concat(0x0, ((v5889 == 0) ? 0x1 : 0x0))
  t193 = (v5927 | v5929)
  t194 = (v5938 | v5931)
  t195 = (v5949 | v5956)
  t196 = (v5958 * v5867)
  t197 = (v5995 - v5997)
  t198 = (v5999 + v5988)
  t199 = (v5426 - v5997)
  t200 = (v5977 | v5956)
  t201 = (v6015 * v6023)
  t202 = (v6007 - v6032)
  t203 = (v6044 + v6036)
  t204 = (v6032 + v5997)
  t205 = (v6062 + v6054)
  t206 = (v5428 - v6074)
  t207 = (v6076 * v6023)
  t208 = (v6088 - v6074)
  t209 = (v6090 - v6084)
  t210 = (v6084 + v6074)
  t211 = (v6114 + v6106)
  t212 = (v6188 | v6170)
  t213 = (v6190 | v6030)
  t214 = (v6204 * v6197)
  t215 = (v6210 + v6206)
  t216 = (v6212 * v4005)
  t217 = (v6246 * v5997)
  t218 = (v6260 & v6258)
  t219 = (v6254 + v5430)
  t220 = (v6271 & v6258)
  t221 = (v6286 >> 0x2a)
  t222 = (v6269 >> 0x2a)
  t223 = zext<?>(v6310)
  t224 = (v6319 >> 0x3f)
  t225 = (v5430 >> 0x3f)
  t226 = zext<?>(v6335)
  t227 = zext<?>(v6338)
  t228 = (v6311 << 0x2a)
  t229 = (v6348 | v6279)
  t230 = zext<?>(v6362)
  t231 = zext<?>(v6370)
  t232 = zext<?>(v6378)
  t233 = concat(extract<63:8>(v6379), (extract<7:0>(v6328) ^ extract<7:0>(v6370)))
  t234 = concat(extract<63:8>(v6379), ((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)))
  t235 = (v6397 ^ v6395)
  t236 = (v6399 * v6395)
  t237 = (v6410 >> 0x3c)
  t238 = (v6419 >> 0x20)
  t239 = (v6421 >> (zext<64>(extract<7:0>(v6412)) & 0x3f))
  t240 = concat(extract<63:8>(v6379), (((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370)))
  t241 = (v6428 ^ v6406)
  t242 = (v6442 * v6395)
  t243 = (v6455 ^ v6453)
  t244 = (v6457 * v6453)
  t245 = (v6468 >> 0x3c)
  t246 = (v6477 >> 0x20)
  t247 = (v6479 >> (zext<64>(extract<7:0>(v6470)) & 0x3f))
  t248 = (v6486 ^ v6464)
  t249 = (v6493 * v6453)
  t250 = (v6500 ^ v6449)
  t251 = (v6511 ^ v6504)
  t252 = (v6522 ^ v6520)
  t253 = (v6524 * v6520)
  t254 = (v6535 >> 0x3c)
  t255 = (v6544 >> 0x20)
  t256 = (v6546 >> (zext<64>(extract<7:0>(v6537)) & 0x3f))
  t257 = (v6553 ^ v6531)
  t258 = (v6560 * v6520)
  t259 = (v6567 ^ v6449)
  t260 = (v6578 ^ v6571)
  t261 = (v6355 ^ v6587)
  t262 = (v6589 * v6587)
  t263 = (v6600 >> 0x3c)
  t264 = (v6609 >> 0x20)
  t265 = (v6611 >> (zext<64>(extract<7:0>(v6602)) & 0x3f))
  t266 = (v6580 | v6513)
  t267 = (v6618 ^ v6596)
  t268 = (v6632 * v6587)
  t269 = (v6639 ^ v6449)
  t270 = (v6650 ^ v6643)
  t271 = (v6652 | v6625)
  t272 = concat(extract<63:8>(v6379), ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370))))
  t273 = concat(extract<63:8>(v6659), ((v6664 == 0) ? 0x1 : 0x0))
  t274 = concat(extract<63:8>(v6659), (((v6664 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370)))))
  t275 = concat(extract<63:8>(v6328), (extract<7:0>(v6328) ^ (((v6664 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370))))))
  t276 = concat(extract<63:8>(v6328), ((extract<7:0>(v6328) ^ (((v6664 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370))))) & extract<7:0>(v6338)))
  t277 = concat(extract<63:8>(v6328), (((extract<7:0>(v6328) ^ (((v6664 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370))))) & extract<7:0>(v6338)) ^ (((v6664 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370))))))
  t278 = concat(extract<63:8>(v6328), ((((extract<7:0>(v6328) ^ (((v6664 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370))))) & extract<7:0>(v6338)) ^ (((v6664 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370))))) ^ 0x1))
  t279 = (v6705 & 0xffffffffffffff00)
  t280 = zext<?>(v6715)
  t281 = (v6707 - v5997)
  t282 = (v6718 + v6716)
  t283 = (v6736 + v5997)
  t284 = (v6748 | v4074)
  t285 = (v6750 | v4154)
  t286 = concat(extract<63:8>(v6757), ((v6762 == 0) ? 0x1 : 0x0))
  t287 = zext<?>(v6776)
  t288 = (v6786 | v4809)
  t289 = concat(extract<63:8>(v6740), ((v6793 == 0) ? 0x1 : 0x0))
  t290 = zext<?>(v6879)
  t291 = (0x8 + v6927)
  t292 = (v6929 & v6931)
  t293 = zext<?>(v6952)
  t294 = zext<?>(v6955)
  t295 = (v6956 << 0x25)
  t296 = (v6964 | v6933)
  t297 = (v6978 * v6971)
  t298 = (v6988 ^ v6984)
  t299 = (v6990 * v6984)
  t300 = (v7001 >> 0x3c)
  t301 = (v7010 >> 0x20)
  t302 = (v7012 >> (zext<64>(extract<7:0>(v7003)) & 0x3f))
  t303 = (v7026 * v6971)
  t304 = (v6986 ^ v7032)
  t305 = (v7034 * v7032)
  t306 = (v7045 >> 0x3c)
  t307 = (v7054 >> 0x20)
  t308 = (v7056 >> (zext<64>(extract<7:0>(v7047)) & 0x3f))
  t309 = (v7019 ^ v6997)
  t310 = (v7070 * v6984)
  t311 = (v7063 ^ v7041)
  t312 = (v7081 * v7032)
  t313 = (v7088 ^ v7077)
  t314 = (v7099 ^ v7092)
  t315 = (v7108 + v7101)
  t316 = (v7028 + v6927)
  t317 = (v6927 + v7110)
  t318 = (v7120 & v6931)
  t319 = (v7135 * v7118)
  t320 = (v6980 + v7137)
  t321 = (v7028 - v7137)
  t322 = (v7110 >> 0x25)
  t323 = zext<?>(v7172)
  t324 = (v7173 << 0x25)
  t325 = (v7181 | v7128)
  t326 = (v7195 * v7188)
  t327 = (v7197 + v7149)
  t328 = (v7118 - v7137)
  t329 = (v7201 * v7217)
  t330 = (v7141 + v7219)
  t331 = (v7209 - v7219)
  t332 = (v7239 + v7223)
  t333 = (v7389 + v5003)
  t334 = (v7397 * v7217)
  t335 = (v7405 - v7413)
  t336 = (v7427 + v7419)
  t337 = (v7443 + v7413)
  t338 = (v7459 + v7451)
  t339 = (v7494 * v7496)
  t340 = (v7502 + v7498)
  t341 = (v7498 - v7512)
  t342 = (v7524 + v7516)
  t343 = (v7516 - v7534)
  t344 = (v7546 + v7538)
  t345 = (v7548 * v4435)
  t346 = (v7538 - v7556)
  t347 = (v7568 + v7560)
  t348 = (v7570 * v7417)
  t349 = (v7560 - v7578)
  t350 = (v7590 + v7582)
  t351 = (v7582 - v7600)
  t352 = (v7616 + v7612)
  t353 = (v7512 + v3597)
  t354 = (v7630 + v7534)
  t355 = (v7638 + v7556)
  t356 = (v7646 + v7578)
  t357 = (v7654 + v7614)
  t358 = (v7678 + v7670)
  t359 = (v7680 + v5844)
  t360 = (v7898 * v7896)
  t361 = (v7904 >> 0x20)
  t362 = (v7913 >> 0x3c)
  t363 = (v7906 >> (zext<64>(extract<7:0>(v7915)) & 0x3f))
  t364 = (v7922 ^ v7900)
  t365 = (v7929 * v7896)
  t366 = (v7936 ^ v7738)
  t367 = (v7964 * v7940)
  t368 = (v7970 ^ v7738)
  t369 = (v7972 ^ v7966)
  t370 = (v7986 * v7940)
  t371 = (v7992 ^ v7988)
  t372 = (v7940 * v7894)
  t373 = (v8031 - v8027)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2050)
  t382 = extract<55:48>(v2050)
  t383 = extract<47:40>(v2050)
  t384 = extract<39:32>(v2050)
  t385 = extract<31:24>(v2050)
  t386 = extract<23:16>(v2050)
  t387 = extract<15:8>(v2050)
  t388 = extract<63:56>(v2056)
  t389 = extract<55:48>(v2056)
  t390 = extract<47:40>(v2056)
  t391 = extract<39:32>(v2056)
  t392 = extract<31:24>(v2056)
  t393 = extract<23:16>(v2056)
  t394 = extract<15:8>(v2056)
  t395 = extract<63:56>(v2048)
  t396 = extract<55:48>(v2048)
  t397 = extract<47:40>(v2048)
  t398 = extract<39:32>(v2048)
  t399 = extract<31:24>(v2048)
  t400 = extract<23:16>(v2048)
  t401 = extract<15:8>(v2048)
  t402 = extract<63:56>(v2049)
  t403 = extract<55:48>(v2049)
  t404 = extract<47:40>(v2049)
  t405 = extract<39:32>(v2049)
  t406 = extract<31:24>(v2049)
  t407 = extract<23:16>(v2049)
  t408 = extract<15:8>(v2049)
  t409 = extract<63:56>(v2055)
  t410 = extract<55:48>(v2055)
  t411 = extract<47:40>(v2055)
  t412 = extract<39:32>(v2055)
  t413 = extract<31:24>(v2055)
  t414 = extract<23:16>(v2055)
  t415 = extract<15:8>(v2055)
  t416 = extract<63:56>(v2054)
  t417 = extract<55:48>(v2054)
  t418 = extract<47:40>(v2054)
  t419 = extract<39:32>(v2054)
  t420 = extract<31:24>(v2054)
  t421 = extract<23:16>(v2054)
  t422 = extract<15:8>(v2054)
  t423 = extract<63:56>(v2051)
  t424 = extract<55:48>(v2051)
  t425 = extract<47:40>(v2051)
  t426 = extract<39:32>(v2051)
  t427 = extract<31:24>(v2051)
  t428 = extract<23:16>(v2051)
  t429 = extract<15:8>(v2051)
  t430 = extract<63:56>(v2247)
  t431 = extract<55:48>(v2247)
  t432 = extract<47:40>(v2247)
  t433 = extract<39:32>(v2247)
  t434 = extract<31:24>(v2247)
  t435 = extract<23:16>(v2247)
  t436 = extract<15:8>(v2247)
  t437 = extract<63:56>(v2058)
  t438 = extract<55:48>(v2058)
  t439 = extract<47:40>(v2058)
  t440 = extract<39:32>(v2058)
  t441 = extract<31:24>(v2058)
  t442 = extract<23:16>(v2058)
  t443 = extract<15:8>(v2058)
  t444 = extract<63:56>(v2053)
  t445 = extract<55:48>(v2053)
  t446 = extract<47:40>(v2053)
  t447 = extract<39:32>(v2053)
  t448 = extract<31:24>(v2053)
  t449 = extract<23:16>(v2053)
  t450 = extract<15:8>(v2053)
  t451 = extract<63:56>(v2057)
  t452 = extract<55:48>(v2057)
  t453 = extract<47:40>(v2057)
  t454 = extract<39:32>(v2057)
  t455 = extract<31:24>(v2057)
  t456 = extract<23:16>(v2057)
  t457 = extract<15:8>(v2057)
  t458 = extract<63:56>(v3466)
  t459 = extract<55:48>(v3466)
  t460 = extract<47:40>(v3466)
  t461 = extract<39:32>(v3466)
  t462 = extract<31:24>(v3466)
  t463 = extract<23:16>(v3466)
  t464 = extract<15:8>(v3466)
  t465 = extract<63:56>(v3546)
  t466 = extract<55:48>(v3546)
  t467 = extract<47:40>(v3546)
  t468 = extract<39:32>(v3546)
  t469 = extract<31:24>(v3546)
  t470 = extract<23:16>(v3546)
  t471 = extract<15:8>(v3546)
  t472 = (extract<31:0>(v3566) & extract<31:0>(v3484))
  t473 = extract<63:56>(v3569)
  t474 = extract<55:48>(v3569)
  t475 = extract<47:40>(v3569)
  t476 = extract<39:32>(v3569)
  t477 = extract<31:24>(v3568)
  t478 = extract<23:16>(v3568)
  t479 = extract<15:8>(v3568)
  t480 = extract<63:56>(v3597)
  t481 = extract<55:48>(v3597)
  t482 = extract<47:40>(v3597)
  t483 = extract<39:32>(v3597)
  t484 = extract<31:24>(v3597)
  t485 = extract<23:16>(v3597)
  t486 = extract<15:8>(v3597)
  t487 = extract<63:56>(v3660)
  t488 = extract<55:48>(v3660)
  t489 = extract<47:40>(v3660)
  t490 = extract<39:32>(v3660)
  t491 = extract<31:24>(v3660)
  t492 = extract<23:16>(v3660)
  t493 = extract<15:8>(v3660)
  t494 = extract<63:56>(v4074)
  t495 = extract<55:48>(v4074)
  t496 = extract<47:40>(v4074)
  t497 = extract<39:32>(v4074)
  t498 = extract<31:24>(v4074)
  t499 = extract<23:16>(v4074)
  t500 = extract<15:8>(v4074)
  t501 = extract<63:56>(v4154)
  t502 = extract<55:48>(v4154)
  t503 = extract<47:40>(v4154)
  t504 = extract<39:32>(v4154)
  t505 = extract<31:24>(v4154)
  t506 = extract<23:16>(v4154)
  t507 = extract<15:8>(v4154)
  t508 = extract<63:56>(v4005)
  t509 = extract<55:48>(v4005)
  t510 = extract<47:40>(v4005)
  t511 = extract<39:32>(v4005)
  t512 = extract<31:24>(v4005)
  t513 = extract<23:16>(v4005)
  t514 = extract<15:8>(v4005)
  t515 = extract<63:56>(v4245)
  t516 = extract<55:48>(v4245)
  t517 = extract<47:40>(v4245)
  t518 = extract<39:32>(v4245)
  t519 = extract<31:24>(v4245)
  t520 = extract<23:16>(v4245)
  t521 = extract<15:8>(v4245)
  t522 = extract<63:56>(v4265)
  t523 = extract<55:48>(v4265)
  t524 = extract<47:40>(v4265)
  t525 = extract<39:32>(v4265)
  t526 = extract<31:24>(v4265)
  t527 = extract<23:16>(v4265)
  t528 = extract<15:8>(v4265)
  t529 = extract<63:56>(v4310)
  t530 = extract<55:48>(v4310)
  t531 = extract<47:40>(v4310)
  t532 = extract<39:32>(v4310)
  t533 = extract<31:24>(v4310)
  t534 = extract<23:16>(v4310)
  t535 = extract<15:8>(v4310)
  t536 = (extract<31:0>(v4348) & 0x1)
  t537 = extract<63:56>(v4435)
  t538 = extract<55:48>(v4435)
  t539 = extract<47:40>(v4435)
  t540 = extract<39:32>(v4435)
  t541 = extract<31:24>(v4434)
  t542 = extract<23:16>(v4434)
  t543 = extract<15:8>(v4434)
  t544 = extract<63:56>(v4457)
  t545 = extract<55:48>(v4457)
  t546 = extract<47:40>(v4457)
  t547 = extract<39:32>(v4457)
  t548 = extract<31:24>(v4457)
  t549 = extract<23:16>(v4457)
  t550 = extract<15:8>(v4457)
  t551 = extract<63:56>(v4474)
  t552 = extract<55:48>(v4474)
  t553 = extract<47:40>(v4474)
  t554 = extract<39:32>(v4474)
  t555 = extract<31:24>(v4474)
  t556 = extract<23:16>(v4474)
  t557 = extract<15:8>(v4474)
  t558 = extract<63:56>(v4492)
  t559 = extract<55:48>(v4492)
  t560 = extract<47:40>(v4492)
  t561 = extract<39:32>(v4492)
  t562 = extract<31:24>(v4492)
  t563 = extract<23:16>(v4492)
  t564 = extract<15:8>(v4492)
  t565 = extract<63:56>(v4532)
  t566 = extract<55:48>(v4532)
  t567 = extract<47:40>(v4532)
  t568 = extract<39:32>(v4532)
  t569 = extract<31:24>(v4532)
  t570 = extract<23:16>(v4532)
  t571 = extract<15:8>(v4532)
  t572 = (v4557 - v4515)
  t573 = extract<31:0>(v4532)
  t574 = (v4572 + zext<?>(v4566))
  t575 = (v4515 - 0x1)
  t576 = ((v4575 + 0xffffffff) + zext<?>(v4586))
  t577 = (v4592 - extract<31:0>(v4550))
  t578 = extract<63:56>(v4809)
  t579 = extract<55:48>(v4809)
  t580 = extract<47:40>(v4809)
  t581 = extract<39:32>(v4809)
  t582 = extract<31:24>(v4809)
  t583 = extract<23:16>(v4809)
  t584 = extract<15:8>(v4809)
  t585 = extract<63:56>(v4677)
  t586 = extract<55:48>(v4677)
  t587 = extract<47:40>(v4677)
  t588 = extract<39:32>(v4677)
  t589 = extract<31:24>(v4677)
  t590 = extract<23:16>(v4677)
  t591 = extract<15:8>(v4677)
  t592 = extract<63:56>(v4907)
  t593 = extract<55:48>(v4907)
  t594 = extract<47:40>(v4907)
  t595 = extract<39:32>(v4907)
  t596 = extract<31:24>(v4907)
  t597 = extract<23:16>(v4907)
  t598 = extract<15:8>(v4907)
  t599 = (0x1 & ((v4814 == 1) ? 0x1 : 0x0))
  t600 = zext<?>(v4929)
  t601 = (extract<31:0>(v4927) & v4930)
  t602 = extract<63:56>(v4934)
  t603 = extract<55:48>(v4934)
  t604 = extract<47:40>(v4934)
  t605 = extract<39:32>(v4934)
  t606 = extract<31:24>(v4933)
  t607 = extract<23:16>(v4933)
  t608 = extract<15:8>(v4933)
  t609 = extract<63:56>(v5003)
  t610 = extract<55:48>(v5003)
  t611 = extract<47:40>(v5003)
  t612 = extract<39:32>(v5003)
  t613 = extract<31:24>(v5003)
  t614 = extract<23:16>(v5003)
  t615 = extract<15:8>(v5003)
  t616 = extract<63:56>(v4453)
  t617 = extract<55:48>(v4453)
  t618 = extract<47:40>(v4453)
  t619 = extract<39:32>(v4453)
  t620 = extract<31:24>(v4453)
  t621 = extract<23:16>(v4453)
  t622 = extract<15:8>(v4453)
  t623 = extract<63:56>(v5178)
  t624 = extract<55:48>(v5178)
  t625 = extract<47:40>(v5178)
  t626 = extract<39:32>(v5178)
  t627 = extract<31:24>(v5178)
  t628 = extract<23:16>(v5178)
  t629 = extract<15:8>(v5178)
  t630 = extract<63:56>(v5204)
  t631 = extract<55:48>(v5204)
  t632 = extract<47:40>(v5204)
  t633 = extract<39:32>(v5204)
  t634 = extract<31:24>(v5204)
  t635 = extract<23:16>(v5204)
  t636 = extract<15:8>(v5204)
  t637 = extract<63:56>(v5272)
  t638 = extract<55:48>(v5272)
  t639 = extract<47:40>(v5272)
  t640 = extract<39:32>(v5272)
  t641 = extract<31:24>(v5272)
  t642 = extract<23:16>(v5272)
  t643 = extract<15:8>(v5272)
  t644 = extract<63:56>(v5413)
  t645 = extract<55:48>(v5413)
  t646 = extract<47:40>(v5413)
  t647 = extract<39:32>(v5413)
  t648 = extract<31:24>(v5413)
  t649 = extract<23:16>(v5413)
  t650 = extract<15:8>(v5413)
  t651 = extract<63:56>(v5432)
  t652 = extract<55:48>(v5432)
  t653 = extract<47:40>(v5432)
  t654 = extract<39:32>(v5432)
  t655 = extract<31:24>(v5432)
  t656 = extract<23:16>(v5432)
  t657 = extract<15:8>(v5432)
  t658 = extract<63:56>(v5844)
  t659 = extract<55:48>(v5844)
  t660 = extract<47:40>(v5844)
  t661 = extract<39:32>(v5844)
  t662 = extract<31:24>(v5844)
  t663 = extract<23:16>(v5844)
  t664 = extract<15:8>(v5844)
  t665 = extract<63:56>(v6129)
  t666 = extract<55:48>(v6129)
  t667 = extract<47:40>(v6129)
  t668 = extract<39:32>(v6129)
  t669 = extract<31:24>(v6129)
  t670 = extract<23:16>(v6129)
  t671 = extract<15:8>(v6129)
  t672 = extract<63:56>(v6170)
  t673 = extract<55:48>(v6170)
  t674 = extract<47:40>(v6170)
  t675 = extract<39:32>(v6170)
  t676 = extract<63:56>(v6220)
  t677 = extract<55:48>(v6220)
  t678 = extract<47:40>(v6220)
  t679 = extract<39:32>(v6220)
  t680 = extract<31:24>(v6220)
  t681 = extract<23:16>(v6220)
  t682 = extract<15:8>(v6220)
  t683 = (v6279 - v6262)
  t684 = ((extract<31:0>(v6295) + extract<31:0>(v6288)) + zext<?>(v6304))
  t685 = extract<31:0>(v6328)
  t686 = (v6335 ^ extract<31:0>(v6321))
  t687 = (v6310 >> 0x15)
  t688 = (v6362 & 0x1)
  t689 = ((((extract<7:0>(v6328) ^ (((v6664 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370))))) & extract<7:0>(v6338)) ^ (((v6664 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v6328) ^ extract<7:0>(v6370)) & extract<7:0>(v6338)) ^ extract<7:0>(v6370))))) ^ 0x1)
  t690 = zext<?>(v6714)
  t691 = ((v6762 == 0) ? 0x1 : 0x0)
  t692 = zext<?>(v6775)
  t693 = extract<63:56>(v6797)
  t694 = extract<55:48>(v6797)
  t695 = extract<47:40>(v6797)
  t696 = extract<39:32>(v6797)
  t697 = extract<31:24>(v6797)
  t698 = extract<23:16>(v6797)
  t699 = extract<15:8>(v6797)
  t700 = extract<63:56>(v5969)
  t701 = extract<55:48>(v5969)
  t702 = extract<47:40>(v5969)
  t703 = extract<39:32>(v5969)
  t704 = extract<31:24>(v5969)
  t705 = extract<23:16>(v5969)
  t706 = extract<15:8>(v5969)
  t707 = extract<63:56>(v6066)
  t708 = extract<55:48>(v6066)
  t709 = extract<47:40>(v6066)
  t710 = extract<39:32>(v6066)
  t711 = extract<31:24>(v6066)
  t712 = extract<23:16>(v6066)
  t713 = extract<15:8>(v6066)
  t714 = extract<63:56>(v6832)
  t715 = extract<55:48>(v6832)
  t716 = extract<47:40>(v6832)
  t717 = extract<39:32>(v6832)
  t718 = extract<31:24>(v6832)
  t719 = extract<23:16>(v6832)
  t720 = extract<15:8>(v6832)
  t721 = extract<63:56>(v6845)
  t722 = extract<55:48>(v6845)
  t723 = extract<47:40>(v6845)
  t724 = extract<39:32>(v6845)
  t725 = extract<31:24>(v6845)
  t726 = extract<23:16>(v6845)
  t727 = extract<15:8>(v6845)
  t728 = extract<63:56>(v6740)
  t729 = extract<55:48>(v6740)
  t730 = extract<47:40>(v6740)
  t731 = extract<39:32>(v6740)
  t732 = extract<31:24>(v6740)
  t733 = extract<23:16>(v6740)
  t734 = extract<15:8>(v6740)
  t735 = ((v6793 == 0) ? 0x1 : 0x0)
  t736 = zext<?>(v6878)
  t737 = (v6933 - v6940)
  t738 = extract<31:0>(v6950)
  t739 = (v6952 + zext<?>(v6944))
  t740 = (v7128 - v6940)
  t741 = ((extract<31:0>(v7157) + extract<31:0>(v6950)) + zext<?>(v7166))
  t742 = extract<63:56>(v7243)
  t743 = extract<55:48>(v7243)
  t744 = extract<47:40>(v7243)
  t745 = extract<39:32>(v7243)
  t746 = extract<31:24>(v7243)
  t747 = extract<23:16>(v7243)
  t748 = extract<15:8>(v7243)
  t749 = extract<63:56>(v7475)
  t750 = extract<55:48>(v7475)
  t751 = extract<47:40>(v7475)
  t752 = extract<39:32>(v7475)
  t753 = extract<31:24>(v7475)
  t754 = extract<23:16>(v7475)
  t755 = extract<15:8>(v7475)
  t756 = extract<63:56>(v7744)
  t757 = extract<55:48>(v7744)
  t758 = extract<47:40>(v7744)
  t759 = extract<39:32>(v7744)
  t760 = extract<31:24>(v7744)
  t761 = extract<23:16>(v7744)
  t762 = extract<15:8>(v7744)
  t763 = extract<63:56>(v7748)
  t764 = extract<55:48>(v7748)
  t765 = extract<47:40>(v7748)
  t766 = extract<39:32>(v7748)
  t767 = extract<31:24>(v7748)
  t768 = extract<23:16>(v7748)
  t769 = extract<15:8>(v7748)
  t770 = extract<63:56>(v7768)
  t771 = extract<55:48>(v7768)
  t772 = extract<47:40>(v7768)
  t773 = extract<39:32>(v7768)
  t774 = extract<31:24>(v7768)
  t775 = extract<23:16>(v7768)
  t776 = extract<15:8>(v7768)
  t777 = extract<63:56>(v7764)
  t778 = extract<55:48>(v7764)
  t779 = extract<47:40>(v7764)
  t780 = extract<39:32>(v7764)
  t781 = extract<31:24>(v7764)
  t782 = extract<23:16>(v7764)
  t783 = extract<15:8>(v7764)
  t784 = extract<63:56>(v7722)
  t785 = extract<55:48>(v7722)
  t786 = extract<47:40>(v7722)
  t787 = extract<39:32>(v7722)
  t788 = extract<31:24>(v7722)
  t789 = extract<23:16>(v7722)
  t790 = extract<15:8>(v7722)
  t791 = extract<63:56>(v7756)
  t792 = extract<55:48>(v7756)
  t793 = extract<47:40>(v7756)
  t794 = extract<39:32>(v7756)
  t795 = extract<31:24>(v7756)
  t796 = extract<23:16>(v7756)
  t797 = extract<15:8>(v7756)
  t798 = extract<7:0>(v8033)
  t799 = (0x2 * extract<7:0>(v8033))
  t800 = (0x3 * extract<7:0>(v8033))
  t801 = (0x4 * extract<7:0>(v8033))
  t802 = (0x5 * extract<7:0>(v8033))
  t803 = (0x6 * extract<7:0>(v8033))
  t804 = (0x7 * extract<7:0>(v8033))
  t805 = (0x8 * extract<7:0>(v8033))
  t806 = (0x9 * extract<7:0>(v8033))
  t807 = (0xa * extract<7:0>(v8033))
  t808 = (0xb * extract<7:0>(v8033))
  t809 = (0xc * extract<7:0>(v8033))
  t810 = (0xd * extract<7:0>(v8033))
  t811 = (0xe * extract<7:0>(v8033))
  t812 = (0xf * extract<7:0>(v8033))
  t813 = (0x10 * extract<7:0>(v8033))
  t814 = (0x11 * extract<7:0>(v8033))
  t815 = (0x12 * extract<7:0>(v8033))
  t816 = (0x13 * extract<7:0>(v8033))
  t817 = (0x14 * extract<7:0>(v8033))
  t818 = (0x15 * extract<7:0>(v8033))
  t819 = (0x16 * extract<7:0>(v8033))
  t820 = (0x17 * extract<7:0>(v8033))
  t821 = (0x18 * extract<7:0>(v8033))
  t822 = (0x19 * extract<7:0>(v8033))
  t823 = (0x1a * extract<7:0>(v8033))
  t824 = (0x1b * extract<7:0>(v8033))
  t825 = (0x1c * extract<7:0>(v8033))
  t826 = (0x1d * extract<7:0>(v8033))
  t827 = (0x1e * extract<7:0>(v8033))
  t828 = (0x1f * extract<7:0>(v8033))
  t829 = (0x20 * extract<7:0>(v8033))
  t830 = (0x21 * extract<7:0>(v8033))
  t831 = (0x22 * extract<7:0>(v8033))
  t832 = (0x23 * extract<7:0>(v8033))
  t833 = (0x24 * extract<7:0>(v8033))
  t834 = (0x25 * extract<7:0>(v8033))
  t835 = (0x26 * extract<7:0>(v8033))
  t836 = (0x27 * extract<7:0>(v8033))
  t837 = (0x28 * extract<7:0>(v8033))
  t838 = (0x29 * extract<7:0>(v8033))
  t839 = (0x2a * extract<7:0>(v8033))
  t840 = (0x2b * extract<7:0>(v8033))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181036f09: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815fafc0: mov rbp, rsp
    rbp = v2770;

    // 0x1815fafca: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1815fafd6: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1815fafe5: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1815fb01f: mov r8, rax
    r8 = v2849;

    // 0x1815fb022: xor r8, rdi
    r8 = v2851;

    // 0x1815fb029: mov rcx, r8
    rcx = v2862;

    // 0x1815fb030: mov rsi, r8
    rsi = v2862;

    // 0x1815fb04e: mov rdi, rax
    rdi = v2849;

    // 0x1815fb051: xor rdi, rdx
    rdi = v2910;

    // 0x1815fb058: mov rcx, rdi
    rcx = v2921;

    // 0x1815fb05f: mov r8, rdi
    r8 = v2921;

    // 0x1815fb08a: mov r8, rax
    r8 = v2849;

    // 0x1815fb08d: xor r8, rdx
    r8 = v2977;

    // 0x1815fb094: mov rcx, r8
    rcx = v2988;

    // 0x1815fb09b: mov r9, r8
    r9 = v2988;

    // 0x1815fb0be: or rcx, rdi
    rcx = v2970;

    // 0x1815fb0d2: mov r8, rax
    r8 = v2849;

    // 0x1815fb0d5: xor r8, rdi
    r8 = v3071;

    // 0x1815fb0dc: mov rcx, r8
    rcx = v3082;

    // 0x1815fb0e3: mov r9, r8
    r9 = v3082;

    // 0x1815fb119: imul r14, rcx
    r14 = v2891;

    // 0x1815fb14e: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x1815fb15d: mov r10, rdi
    r10 = v3235;

    // 0x1815fb160: xor r10, r9
    r10 = t1;

    // 0x1815fb163: imul r10, r9
    r10 = t2;

    // 0x1815fb167: mov rcx, r10
    rcx = v3248;

    // 0x1815fb16a: shr rcx, 0x3c
    rcx = t3;

    // 0x1815fb16e: mov r8, r10
    r8 = v3248;

    // 0x1815fb171: shr r8, 0x20
    r8 = t4;

    // 0x1815fb175: shr r8, cl
    r8 = t5;

    // 0x1815fb178: xor r8, r10
    r8 = t6;

    // 0x1815fb185: mov rbx, rdi
    rbx = v3235;

    // 0x1815fb188: xor rbx, r11
    rbx = t7;

    // 0x1815fb18b: imul rbx, r11
    rbx = t8;

    // 0x1815fb18f: mov rcx, rbx
    rcx = v3295;

    // 0x1815fb192: shr rcx, 0x3c
    rcx = t9;

    // 0x1815fb196: mov r10, rbx
    r10 = v3295;

    // 0x1815fb199: shr r10, 0x20
    r10 = t10;

    // 0x1815fb19d: shr r10, cl
    r10 = t11;

    // 0x1815fb1a0: imul r8, r9
    r8 = t12;

    // 0x1815fb1a4: xor r10, rbx
    r10 = t13;

    // 0x1815fb1a7: imul r10, r11
    r10 = t14;

    // 0x1815fb1ab: xor r10, r8
    r10 = t15;

    // 0x1815fb1b8: mov r11, rdi
    r11 = v3235;

    // 0x1815fb1bb: xor r11, r9
    r11 = t16;

    // 0x1815fb1be: imul r11, r9
    r11 = t17;

    // 0x1815fb1c2: mov rcx, r11
    rcx = v3357;

    // 0x1815fb1c5: shr rcx, 0x3c
    rcx = t18;

    // 0x1815fb1c9: mov rbx, r11
    rbx = v3357;

    // 0x1815fb1cc: shr rbx, 0x20
    rbx = t19;

    // 0x1815fb1d0: shr rbx, cl
    rbx = t20;

    // 0x1815fb1dd: xor rcx, r10
    rcx = t21;

    // 0x1815fb1e0: xor rbx, r11
    rbx = t22;

    // 0x1815fb1e3: imul rbx, r9
    rbx = t23;

    // 0x1815fb1e7: xor rbx, r8
    rbx = t24;

    // 0x1815fb1f4: xor r9, rbx
    r9 = t25;

    // 0x1815fb1fe: mov r11, rdx
    r11 = v3422;

    // 0x1815fb20e: imul r11, r13
    r11 = v3436;

    // 0x1815fb218: or r9, rcx
    r9 = t26;

    // 0x1815fb222: sete bl
    rbx = t27;

    // 0x1815fb22f: mov r10, rdi
    r10 = v3235;

    // 0x1815fb232: xor r10, r9
    r10 = t28;

    // 0x1815fb235: imul r10, r9
    r10 = t29;

    // 0x1815fb239: mov rcx, r10
    rcx = v3497;

    // 0x1815fb23c: shr rcx, 0x3c
    rcx = t30;

    // 0x1815fb240: mov r11, r10
    r11 = v3497;

    // 0x1815fb243: shr r11, 0x20
    r11 = t31;

    // 0x1815fb247: shr r11, cl
    r11 = t32;

    // 0x1815fb24a: xor r11, r10
    r11 = t33;

    // 0x1815fb24d: imul r11, r9
    r11 = t34;

    // 0x1815fb251: xor r11, r8
    r11 = t35;

    // 0x1815fb25e: xor rcx, r11
    rcx = t36;

    // 0x1815fb26e: sete r10b
    r10 = t37;

    // 0x1815fb272: and r10d, ebx
    r10 = t38;

    // 0x1815fb27f: mov rcx, r10
    rcx = v3569;

    // 0x1815fb282: mov rbx, r10
    rbx = v3569;

    // 0x1815fb28c: imul rcx, r9
    rcx = t39;

    // 0x1815fb290: add rcx, qword ptr [r12 + 0x50]
    rcx = t40;

    // 0x1815fb29c: mov rcx, rdi
    rcx = v3235;

    // 0x1815fb29f: sub rcx, rdx
    rcx = t41;

    // 0x1815fb2b6: mov rdx, r10
    rdx = v3643;

    // 0x1815fb2b9: mov r14, r10
    r14 = v3643;

    // 0x1815fb2c0: imul rdx, rcx
    rdx = v3618;

    // 0x1815fb304: add r9, rcx
    r9 = t42;

    // 0x1815fb311: add rcx, r9
    rcx = t43;

    // 0x1815fb314: mov rdx, rcx
    rdx = v3750;

    // 0x1815fb332: xor rdi, r11
    rdi = t44;

    // 0x1815fb335: imul rdi, r11
    rdi = t45;

    // 0x1815fb339: mov rcx, rdi
    rcx = v3789;

    // 0x1815fb33c: shr rcx, 0x3c
    rcx = t46;

    // 0x1815fb340: mov r9, rdi
    r9 = v3789;

    // 0x1815fb343: shr r9, 0x20
    r9 = t47;

    // 0x1815fb347: shr r9, cl
    r9 = t48;

    // 0x1815fb35b: xor r9, rdi
    r9 = t49;

    // 0x1815fb35e: imul r9, r11
    r9 = t50;

    // 0x1815fb362: xor r9, r8
    r9 = t51;

    // 0x1815fb36f: xor rax, rdi
    rax = v3857;

    // 0x1815fb376: mov rcx, rax
    rcx = v3866;

    // 0x1815fb37d: mov r8, rax
    r8 = v3866;

    // 0x1815fb391: add rcx, r9
    rcx = t52;

    // 0x1815fb39e: imul rcx, rbx
    rcx = t53;

    // 0x1815fb3a2: sub r8, rcx
    r8 = t54;

    // 0x1815fb3af: add r11, r8
    r11 = t55;

    // 0x1815fb3b2: imul r11, qword ptr [rbp - 0xa0]
    r11 = v3937;

    // 0x1815fb3ba: add r11, rcx
    r11 = t56;

    // 0x1815fb3bd: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1815fb3cf: mov rdi, rax
    rdi = v3957;

    // 0x1815fb3d2: mov r10, rax
    r10 = v3957;

    // 0x1815fb3d5: xor rdi, rsi
    rdi = t57;

    // 0x1815fb3d8: imul rdi, rsi
    rdi = t58;

    // 0x1815fb3dc: mov rcx, rdi
    rcx = v3972;

    // 0x1815fb3df: shr rcx, 0x3c
    rcx = t59;

    // 0x1815fb3e3: mov rax, rdi
    rax = v3972;

    // 0x1815fb3e6: shr rax, 0x20
    rax = t60;

    // 0x1815fb3ea: shr rax, cl
    rax = t61;

    // 0x1815fb3f7: mov r9, r10
    r9 = v3963;

    // 0x1815fb3fa: mov rbx, r10
    rbx = v3963;

    // 0x1815fb3fd: xor r9, r8
    r9 = t62;

    // 0x1815fb400: imul r9, r8
    r9 = t63;

    // 0x1815fb404: mov rcx, r9
    rcx = v4014;

    // 0x1815fb407: shr rcx, 0x3c
    rcx = t64;

    // 0x1815fb40b: mov r10, r9
    r10 = v4014;

    // 0x1815fb40e: shr r10, 0x20
    r10 = t65;

    // 0x1815fb412: shr r10, cl
    r10 = t66;

    // 0x1815fb415: xor rax, rdi
    rax = t67;

    // 0x1815fb418: imul rax, rsi
    rax = t68;

    // 0x1815fb41c: xor r10, r9
    r10 = t69;

    // 0x1815fb41f: imul r10, r8
    r10 = t70;

    // 0x1815fb423: xor r10, rax
    r10 = t71;

    // 0x1815fb430: xor rcx, r10
    rcx = t72;

    // 0x1815fb433: mov r9, rcx
    r9 = v4074;

    // 0x1815fb447: mov rdi, rbx
    rdi = v4005;

    // 0x1815fb44a: xor rdi, rsi
    rdi = t73;

    // 0x1815fb44d: imul rdi, rsi
    rdi = t74;

    // 0x1815fb451: mov rcx, rdi
    rcx = v4105;

    // 0x1815fb454: shr rcx, 0x3c
    rcx = t75;

    // 0x1815fb458: mov r8, rdi
    r8 = v4105;

    // 0x1815fb45b: shr r8, 0x20
    r8 = t76;

    // 0x1815fb45f: shr r8, cl
    r8 = t77;

    // 0x1815fb462: xor r8, rdi
    r8 = t78;

    // 0x1815fb465: imul r8, rsi
    r8 = t79;

    // 0x1815fb469: xor r8, rax
    r8 = t80;

    // 0x1815fb476: xor rcx, r8
    rcx = t81;

    // 0x1815fb479: mov r10, rcx
    r10 = v4154;

    // 0x1815fb48d: mov rdi, rbx
    rdi = v4005;

    // 0x1815fb497: xor rdi, rsi
    rdi = t82;

    // 0x1815fb49a: imul rdi, rsi
    rdi = t83;

    // 0x1815fb49e: mov rcx, rdi
    rcx = v4196;

    // 0x1815fb4a1: shr rcx, 0x3c
    rcx = t84;

    // 0x1815fb4a5: mov r8, rdi
    r8 = v4196;

    // 0x1815fb4a8: shr r8, 0x20
    r8 = t85;

    // 0x1815fb4ac: shr r8, cl
    r8 = t86;

    // 0x1815fb4af: xor r8, rdi
    r8 = t87;

    // 0x1815fb4b2: imul r8, rsi
    r8 = t88;

    // 0x1815fb4b6: xor r8, rax
    r8 = t89;

    // 0x1815fb4c3: xor rcx, r8
    rcx = t90;

    // 0x1815fb4c6: mov rsi, rcx
    rsi = v4245;

    // 0x1815fb4d0: imul rdx, r14
    rdx = v3758;

    // 0x1815fb4ef: sub rdx, r11
    rdx = t91;

    // 0x1815fb4f2: imul rdx, rcx
    rdx = v4302;

    // 0x1815fb4fa: mov rcx, r10
    rcx = v4161;

    // 0x1815fb4fd: or rcx, r9
    rcx = t92;

    // 0x1815fb503: or rcx, rsi
    rcx = t93;

    // 0x1815fb506: sete r9b
    r9 = t94;

    // 0x1815fb514: mov rdi, rbx
    rdi = v4005;

    // 0x1815fb517: xor rdi, rsi
    rdi = t95;

    // 0x1815fb51a: imul rdi, rsi
    rdi = t96;

    // 0x1815fb51e: mov rcx, rdi
    rcx = v4361;

    // 0x1815fb521: shr rcx, 0x3c
    rcx = t97;

    // 0x1815fb525: mov r8, rdi
    r8 = v4361;

    // 0x1815fb528: shr r8, 0x20
    r8 = t98;

    // 0x1815fb52c: shr r8, cl
    r8 = t99;

    // 0x1815fb52f: xor r8, rdi
    r8 = t100;

    // 0x1815fb532: imul r8, rsi
    r8 = t101;

    // 0x1815fb536: xor r8, rax
    r8 = t102;

    // 0x1815fb539: sub r8, r11
    r8 = t103;

    // 0x1815fb53c: sub r8, rdx
    r8 = t104;

    // 0x1815fb549: add r15, r8
    r15 = t105;

    // 0x1815fb54c: and r9d, r13d
    r9 = t106;

    // 0x1815fb553: imul r15, r9
    r15 = t107;

    // 0x1815fb557: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1815fb56d: mov rax, rdi
    rax = v4457;

    // 0x1815fb570: and rax, r8
    rax = t108;

    // 0x1815fb57a: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1815fb589: mov rax, rsi
    rax = v4492;

    // 0x1815fb58c: neg rax
    rax = t109;

    // 0x1815fb58f: and rax, r8
    rax = t110;

    // 0x1815fb592: mov rcx, rdi
    rcx = v4457;

    // 0x1815fb595: sub rcx, rsi
    rcx = t111;

    // 0x1815fb598: shr rdi, 0x25
    rdi = t112;

    // 0x1815fb5a3: shr rsi, 0x25
    rsi = t113;

    // 0x1815fb5a7: and rcx, r8
    rcx = t114;

    // 0x1815fb5ad: mov r8d, edi
    r8 = t115;

    // 0x1815fb5b0: adc r8d, 0
    r8 = t116;

    // 0x1815fb5b8: adc r8d, -1
    r8 = t117;

    // 0x1815fb5bc: sub r8d, esi
    r8 = t118;

    // 0x1815fb5bf: shl r8, 0x25
    r8 = t119;

    // 0x1815fb5c3: or r8, rcx
    r8 = t120;

    // 0x1815fb5d0: mov rdi, r8
    rdi = v4617;

    // 0x1815fb5d3: xor rdi, rsi
    rdi = t121;

    // 0x1815fb5d6: imul rdi, rsi
    rdi = t122;

    // 0x1815fb5da: mov rcx, rdi
    rcx = v4635;

    // 0x1815fb5dd: shr rcx, 0x3c
    rcx = t123;

    // 0x1815fb5e1: mov rax, rdi
    rax = v4635;

    // 0x1815fb5e4: shr rax, 0x20
    rax = t124;

    // 0x1815fb5e8: shr rax, cl
    rax = t125;

    // 0x1815fb5eb: xor rax, rdi
    rax = t126;

    // 0x1815fb5ee: imul rax, rsi
    rax = t127;

    // 0x1815fb5fc: mov r10, r8
    r10 = v4617;

    // 0x1815fb5ff: xor r8, rdi
    r8 = t128;

    // 0x1815fb602: imul r8, rdi
    r8 = t129;

    // 0x1815fb606: mov rcx, r8
    rcx = v4686;

    // 0x1815fb609: shr rcx, 0x3c
    rcx = t130;

    // 0x1815fb60d: mov rsi, r8
    rsi = v4686;

    // 0x1815fb610: shr rsi, 0x20
    rsi = t131;

    // 0x1815fb614: shr rsi, cl
    rsi = t132;

    // 0x1815fb617: xor rsi, r8
    rsi = t133;

    // 0x1815fb61a: imul rsi, rdi
    rsi = t134;

    // 0x1815fb61e: xor rsi, rax
    rsi = t135;

    // 0x1815fb62b: mov r8, r10
    r8 = v4677;

    // 0x1815fb62e: xor r8, rdi
    r8 = t136;

    // 0x1815fb631: imul r8, rdi
    r8 = t137;

    // 0x1815fb635: mov rcx, r8
    rcx = v4744;

    // 0x1815fb638: shr rcx, 0x3c
    rcx = t138;

    // 0x1815fb63c: mov r9, r8
    r9 = v4744;

    // 0x1815fb63f: shr r9, 0x20
    r9 = t139;

    // 0x1815fb643: shr r9, cl
    r9 = t140;

    // 0x1815fb650: xor rcx, rsi
    rcx = t141;

    // 0x1815fb653: xor r9, r8
    r9 = t142;

    // 0x1815fb656: imul r9, rdi
    r9 = t143;

    // 0x1815fb65a: xor r9, rax
    r9 = t144;

    // 0x1815fb667: xor rsi, r9
    rsi = t145;

    // 0x1815fb66a: or rsi, rcx
    rsi = t146;

    // 0x1815fb674: sete bl
    rbx = t147;

    // 0x1815fb688: mov rdi, r10
    rdi = v4677;

    // 0x1815fb68b: xor rdi, rsi
    rdi = t148;

    // 0x1815fb68e: imul rdi, rsi
    rdi = t149;

    // 0x1815fb692: mov rcx, rdi
    rcx = v4851;

    // 0x1815fb695: shr rcx, 0x3c
    rcx = t150;

    // 0x1815fb699: mov r8, rdi
    r8 = v4851;

    // 0x1815fb69c: shr r8, 0x20
    r8 = t151;

    // 0x1815fb6a0: shr r8, cl
    r8 = t152;

    // 0x1815fb6a3: xor r8, rdi
    r8 = t153;

    // 0x1815fb6a6: imul r8, rsi
    r8 = t154;

    // 0x1815fb6aa: and r13b, bl
    r13 = t155;

    // 0x1815fb6ad: xor r8, rax
    r8 = t156;

    // 0x1815fb6ba: xor rcx, r8
    rcx = t157;

    // 0x1815fb6ca: sete r14b
    r14 = t158;

    // 0x1815fb6ce: movzx ecx, r13b
    rcx = t159;

    // 0x1815fb6d2: and r14d, ecx
    r14 = t160;

    // 0x1815fb6e3: mov rsi, r10
    rsi = v4677;

    // 0x1815fb6e6: xor rsi, rdx
    rsi = t161;

    // 0x1815fb6e9: imul rsi, rdx
    rsi = t162;

    // 0x1815fb6ed: mov rcx, rsi
    rcx = v4963;

    // 0x1815fb6f0: shr rcx, 0x3c
    rcx = t163;

    // 0x1815fb6f4: mov rdi, rsi
    rdi = v4963;

    // 0x1815fb6f7: shr rdi, 0x20
    rdi = t164;

    // 0x1815fb6fb: shr rdi, cl
    rdi = t165;

    // 0x1815fb6fe: xor rdi, rsi
    rdi = t166;

    // 0x1815fb701: imul rdi, rdx
    rdi = t167;

    // 0x1815fb705: xor rdi, rax
    rdi = t168;

    // 0x1815fb70f: mov rax, rdi
    rax = v5003;

    // 0x1815fb712: sub rax, r11
    rax = t169;

    // 0x1815fb715: mov rbx, qword ptr [rbp - 8]
    rbx = v4310;

    // 0x1815fb719: sub rax, rbx
    rax = t170;

    // 0x1815fb71c: mov r13, r15
    r13 = v4453;

    // 0x1815fb726: sub rax, r15
    rax = t171;

    // 0x1815fb733: add r15, rax
    r15 = t172;

    // 0x1815fb740: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x1815fb747: mov rdi, rax
    rdi = v5074;

    // 0x1815fb74a: xor rdi, rsi
    rdi = v5072;

    // 0x1815fb751: mov rcx, rdi
    rcx = v5085;

    // 0x1815fb758: mov rdx, rdi
    rdx = v5085;

    // 0x1815fb76c: mov r10, rax
    r10 = v5074;

    // 0x1815fb76f: mov r8, rax
    r8 = v5074;

    // 0x1815fb772: xor r10, r9
    r10 = v5114;

    // 0x1815fb779: mov rcx, r10
    rcx = v5127;

    // 0x1815fb780: mov rax, r10
    rax = v5127;

    // 0x1815fb798: imul r15, r14
    r15 = t173;

    // 0x1815fb7a3: mov r14, qword ptr [rbp - 0x70]
    r14 = v3643;

    // 0x1815fb7ad: lea rsi, [rbx + r13]
    rsi = t174;

    // 0x1815fb7b8: add rsi, r11
    rsi = t175;

    // 0x1815fb7bb: add rsi, r15
    rsi = t176;

    // 0x1815fb7be: neg rsi
    rsi = t177;

    // 0x1815fb7cb: add rsi, rdi
    rsi = t178;

    // 0x1815fb7ce: add rsi, 0x5eb8
    rsi = t179;

    // 0x1815fb7df: imul rsi, rcx
    rsi = v5251;

    // 0x1815fb80e: mov rsi, r8
    rsi = v5118;

    // 0x1815fb811: mov rbx, r8
    rbx = v5118;

    // 0x1815fb814: xor rsi, rdx
    rsi = v5324;

    // 0x1815fb81b: mov rcx, rsi
    rcx = v5337;

    // 0x1815fb822: mov rdi, rsi
    rdi = v5337;

    // 0x1815fb84a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3171;

    // 0x1815fb852: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1815fb85a: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1815fb866: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x1815fb86b: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x1815fb873: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x1815fb87b: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1815fb8a5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3444;

    // 0x1815fb8ce: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3660;

    // 0x1815fb8e8: mov rdi, rbx
    rdi = v5328;

    // 0x1815fb8eb: xor rbx, rdx
    rbx = v5521;

    // 0x1815fb8f2: mov rcx, rbx
    rcx = v5532;

    // 0x1815fb900: mov r12, rbx
    r12 = v5532;

    // 0x1815fb90a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3820;

    // 0x1815fb90e: mov r13, qword ptr [rbp - 0x20]
    r13 = v4265;

    // 0x1815fb925: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5311;

    // 0x1815fb957: xor rdi, rbx
    rdi = v5653;

    // 0x1815fb95e: mov rcx, rdi
    rcx = v5662;

    // 0x1815fb965: mov rsi, rdi
    rsi = v5662;

    // 0x1815fb96c: shr rsi, cl
    rsi = v5677;

    // 0x1815fb97d: mov rax, rsi
    rax = v5702;

    // 0x1815fb980: sub rax, r11
    rax = t180;

    // 0x1815fb983: sub rax, qword ptr [rbp - 8]
    rax = t181;

    // 0x1815fb987: sub rax, qword ptr [rbp - 0xe8]
    rax = t182;

    // 0x1815fb98e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5178;

    // 0x1815fb995: sub rax, rdi
    rax = t183;

    // 0x1815fb998: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5272;

    // 0x1815fb99f: sub rax, rsi
    rax = t184;

    // 0x1815fb9ac: add rcx, rax
    rcx = t185;

    // 0x1815fb9af: add r11, qword ptr [rbp - 0x80]
    r11 = t186;

    // 0x1815fb9b3: add r11, qword ptr [rbp - 0xf0]
    r11 = t187;

    // 0x1815fb9ba: add r11, rdi
    r11 = t188;

    // 0x1815fb9bd: add r11, rsi
    r11 = t189;

    // 0x1815fb9ca: add rax, r11
    rax = t190;

    // 0x1815fb9d7: mov rsi, rdx
    rsi = v5820;

    // 0x1815fb9de: add rax, rcx
    rax = v5810;

    // 0x1815fb9e5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5413;

    // 0x1815fb9ec: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5473;

    // 0x1815fb9f3: sub rdi, r15
    rdi = v5863;

    // 0x1815fb9f8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3546;

    // 0x1815fb9ff: or rcx, qword ptr [rbp - 0x140]
    rcx = t191;

    // 0x1815fba06: setne al
    rax = t192;

    // 0x1815fba0b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3131;

    // 0x1815fba0f: or rdx, qword ptr [rbp - 0x18]
    rdx = v3051;

    // 0x1815fba18: mov rdx, rsi
    rdx = v5831;

    // 0x1815fba1b: or rdx, qword ptr [rbp - 0x90]
    rdx = v5259;

    // 0x1815fba22: mov rax, qword ptr [rbp - 0x98]
    rax = v4282;

    // 0x1815fba29: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4435;

    // 0x1815fba2d: or rax, rsi
    rax = t193;

    // 0x1815fba30: mov r11, rdx
    r11 = v5920;

    // 0x1815fba33: mov r14, rdx
    r14 = v5920;

    // 0x1815fba36: or r11, rax
    r11 = t194;

    // 0x1815fba39: or r11, rcx
    r11 = v5942;

    // 0x1815fba3c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4934;

    // 0x1815fba40: or r11, rbx
    r11 = t195;

    // 0x1815fba43: imul r11, rdi
    r11 = t196;

    // 0x1815fba47: add r11, r15
    r11 = v5965;

    // 0x1815fba4a: or rax, rcx
    rax = v5931;

    // 0x1815fba57: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2818;

    // 0x1815fba5e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2792;

    // 0x1815fba62: mov r12, qword ptr [rbp - 0x100]
    r12 = v4492;

    // 0x1815fba69: sub rdi, r12
    rdi = t197;

    // 0x1815fba6c: add rdi, rcx
    rdi = t198;

    // 0x1815fba6f: sub r9, r12
    r9 = t199;

    // 0x1815fba72: or rax, rbx
    rax = t200;

    // 0x1815fba75: mov r15, rbx
    r15 = v5956;

    // 0x1815fba78: imul r9, rax
    r9 = t201;

    // 0x1815fba7c: sub rdi, r9
    rdi = t202;

    // 0x1815fba89: add rbx, rdi
    rbx = t203;

    // 0x1815fba8c: add r9, r12
    r9 = t204;

    // 0x1815fba8f: imul rbx, r14
    rbx = v6046;

    // 0x1815fba93: add rbx, r9
    rbx = t205;

    // 0x1815fba96: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4457;

    // 0x1815fba9a: sub r8, rcx
    r8 = t206;

    // 0x1815fba9d: imul r8, rax
    r8 = t207;

    // 0x1815fbaa1: mov rax, qword ptr [rbp - 0x10]
    rax = v5432;

    // 0x1815fbaa5: sub rax, rcx
    rax = t208;

    // 0x1815fbaa8: sub rax, r8
    rax = t209;

    // 0x1815fbaab: add r8, rcx
    r8 = t210;

    // 0x1815fbaae: imul rax, r14
    rax = v6098;

    // 0x1815fbab6: add rax, r8
    rax = t211;

    // 0x1815fbac9: or r9, qword ptr [rbp - 0xb8]
    r9 = v3203;

    // 0x1815fbad0: mov rcx, r9
    rcx = v6161;

    // 0x1815fbad3: or rcx, rsi
    rcx = v5929;

    // 0x1815fbada: mov rax, r14
    rax = v5940;

    // 0x1815fbadd: or rax, rcx
    rax = t212;

    // 0x1815fbae0: or rax, r15
    rax = t213;

    // 0x1815fbaed: imul rcx, rax
    rcx = t214;

    // 0x1815fbafb: add rax, rcx
    rax = t215;

    // 0x1815fbafe: imul rax, qword ptr [rbp - 0x108]
    rax = t216;

    // 0x1815fbb24: imul rax, r12
    rax = t217;

    // 0x1815fbb32: mov rdx, r10
    rdx = v5430;

    // 0x1815fbb35: and rdx, rcx
    rdx = t218;

    // 0x1815fbb38: mov rsi, rax
    rsi = v6254;

    // 0x1815fbb3b: add rax, r10
    rax = t219;

    // 0x1815fbb3e: and rax, rcx
    rax = t220;

    // 0x1815fbb41: mov rcx, r10
    rcx = v5430;

    // 0x1815fbb44: shr rcx, 0x2a
    rcx = t221;

    // 0x1815fbb48: shr rsi, 0x2a
    rsi = t222;

    // 0x1815fbb4f: adc esi, ecx
    rsi = t223;

    // 0x1815fbb51: mov rcx, r12
    rcx = v5997;

    // 0x1815fbb54: shr rcx, 0x3f
    rcx = t224;

    // 0x1815fbb58: shr r10, 0x3f
    r10 = t225;

    // 0x1815fbb5c: mov r14d, r10d
    r14 = t226;

    // 0x1815fbb5f: xor r14d, ecx
    r14 = t227;

    // 0x1815fbb62: mov edx, esi
    rdx = t223;

    // 0x1815fbb64: shl rsi, 0x2a
    rsi = t228;

    // 0x1815fbb68: or rsi, rax
    rsi = t229;

    // 0x1815fbb6b: shr edx, 0x15
    rdx = t230;

    // 0x1815fbb6e: and edx, 1
    rdx = t231;

    // 0x1815fbb71: mov r13d, r10d
    r13 = t232;

    // 0x1815fbb74: xor r13b, dl
    r13 = t233;

    // 0x1815fbb77: and r13b, r14b
    r13 = t234;

    // 0x1815fbb84: mov r15, rsi
    r15 = v6355;

    // 0x1815fbb87: xor r15, rdi
    r15 = t235;

    // 0x1815fbb8a: imul r15, rdi
    r15 = t236;

    // 0x1815fbb8e: mov rcx, r15
    rcx = v6406;

    // 0x1815fbb91: shr rcx, 0x3c
    rcx = t237;

    // 0x1815fbb95: mov rax, r15
    rax = v6406;

    // 0x1815fbb98: shr rax, 0x20
    rax = t238;

    // 0x1815fbb9c: shr rax, cl
    rax = t239;

    // 0x1815fbb9f: xor r13b, dl
    r13 = t240;

    // 0x1815fbba2: xor rax, r15
    rax = t241;

    // 0x1815fbba5: imul rax, rdi
    rax = t242;

    // 0x1815fbbb3: mov rdi, rsi
    rdi = v6355;

    // 0x1815fbbb6: xor rdi, rdx
    rdi = t243;

    // 0x1815fbbb9: imul rdi, rdx
    rdi = t244;

    // 0x1815fbbbd: mov rcx, rdi
    rcx = v6464;

    // 0x1815fbbc0: shr rcx, 0x3c
    rcx = t245;

    // 0x1815fbbc4: mov r15, rdi
    r15 = v6464;

    // 0x1815fbbc7: shr r15, 0x20
    r15 = t246;

    // 0x1815fbbcb: shr r15, cl
    r15 = t247;

    // 0x1815fbbce: xor r15, rdi
    r15 = t248;

    // 0x1815fbbd1: imul r15, rdx
    r15 = t249;

    // 0x1815fbbd5: xor r15, rax
    r15 = t250;

    // 0x1815fbbe2: xor rdi, r15
    rdi = t251;

    // 0x1815fbbef: mov rdx, rsi
    rdx = v6355;

    // 0x1815fbbf2: xor rdx, r8
    rdx = t252;

    // 0x1815fbbf5: imul rdx, r8
    rdx = t253;

    // 0x1815fbbf9: mov rcx, rdx
    rcx = v6531;

    // 0x1815fbbfc: shr rcx, 0x3c
    rcx = t254;

    // 0x1815fbc00: mov r15, rdx
    r15 = v6531;

    // 0x1815fbc03: shr r15, 0x20
    r15 = t255;

    // 0x1815fbc07: shr r15, cl
    r15 = t256;

    // 0x1815fbc0a: xor r15, rdx
    r15 = t257;

    // 0x1815fbc0d: imul r15, r8
    r15 = t258;

    // 0x1815fbc11: xor r15, rax
    r15 = t259;

    // 0x1815fbc1e: xor rdx, r15
    rdx = t260;

    // 0x1815fbc2b: xor rsi, r8
    rsi = t261;

    // 0x1815fbc2e: imul rsi, r8
    rsi = t262;

    // 0x1815fbc32: mov rcx, rsi
    rcx = v6596;

    // 0x1815fbc35: shr rcx, 0x3c
    rcx = t263;

    // 0x1815fbc39: mov r15, rsi
    r15 = v6596;

    // 0x1815fbc3c: shr r15, 0x20
    r15 = t264;

    // 0x1815fbc40: shr r15, cl
    r15 = t265;

    // 0x1815fbc43: or rdx, rdi
    rdx = t266;

    // 0x1815fbc46: xor r15, rsi
    r15 = t267;

    // 0x1815fbc49: imul r15, r8
    r15 = t268;

    // 0x1815fbc4d: xor r15, rax
    r15 = t269;

    // 0x1815fbc5a: xor rax, r15
    rax = t270;

    // 0x1815fbc5d: or rax, rdx
    rax = t271;

    // 0x1815fbc60: not r13b
    r13 = t272;

    // 0x1815fbc63: setne al
    rax = t273;

    // 0x1815fbc66: and al, r13b
    rax = t274;

    // 0x1815fbc69: xor r10b, al
    r10 = t275;

    // 0x1815fbc6c: and r10b, r14b
    r10 = t276;

    // 0x1815fbc6f: xor r10b, al
    r10 = t277;

    // 0x1815fbc72: xor r10b, 1
    r10 = t278;

    // 0x1815fbc76: mov rax, r12
    rax = v5997;

    // 0x1815fbc79: and rax, 0xffffffffffffff00
    rax = t279;

    // 0x1815fbc7f: movzx ecx, r10b
    rcx = t280;

    // 0x1815fbc83: sub rax, r12
    rax = t281;

    // 0x1815fbc86: add rax, rcx
    rax = t282;

    // 0x1815fbc89: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5940;

    // 0x1815fbc8d: imul rax, rdi
    rax = v6726;

    // 0x1815fbc91: add rax, r12
    rax = t283;

    // 0x1815fbc94: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4245;

    // 0x1815fbc9b: or rcx, qword ptr [rbp - 0x168]
    rcx = t284;

    // 0x1815fbca2: or rcx, qword ptr [rbp - 0x170]
    rcx = t285;

    // 0x1815fbca9: setne cl
    rcx = t286;

    // 0x1815fbcac: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3203;

    // 0x1815fbcb3: or cl, dl
    rcx = t286;

    // 0x1815fbcb5: movzx ecx, cl
    rcx = t287;

    // 0x1815fbcbb: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4907;

    // 0x1815fbcc2: or rcx, qword ptr [rbp - 0x128]
    rcx = t288;

    // 0x1815fbcc9: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x1815fbcd0: mov rsi, qword ptr [rbp - 8]
    rsi = v5844;

    // 0x1815fbce2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6129;

    // 0x1815fbcee: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6220;

    // 0x1815fbd02: setne al
    rax = t289;

    // 0x1815fbd05: or al, dl
    rax = t289;

    // 0x1815fbd07: movzx eax, al
    rax = t290;

    // 0x1815fbd0d: or rax, rdi
    rax = v6734;

    // 0x1815fbd1a: imul rcx, rax
    rcx = v6896;

    // 0x1815fbd3b: mov r11, qword ptr [rbp - 0x60]
    r11 = v4457;

    // 0x1815fbd3f: lea rax, [r11 + 8]
    rax = t291;

    // 0x1815fbd4d: and rax, r13
    rax = t292;

    // 0x1815fbd50: mov rbx, qword ptr [rbp - 0x160]
    rbx = v4474;

    // 0x1815fbd5a: mov r14, qword ptr [rbp - 0x148]
    r14 = v4532;

    // 0x1815fbd61: mov esi, r14d
    rsi = t293;

    // 0x1815fbd64: adc esi, 0
    rsi = t294;

    // 0x1815fbd67: shl rsi, 0x25
    rsi = t295;

    // 0x1815fbd6b: or rsi, rax
    rsi = t296;

    // 0x1815fbd78: imul rax, rsi
    rax = t297;

    // 0x1815fbd86: mov r15, qword ptr [rbp - 0x130]
    r15 = v4677;

    // 0x1815fbd8d: mov r9, r15
    r9 = v6986;

    // 0x1815fbd90: xor r9, rdi
    r9 = t298;

    // 0x1815fbd93: imul r9, rdi
    r9 = t299;

    // 0x1815fbd97: mov rcx, r9
    rcx = v6997;

    // 0x1815fbd9a: shr rcx, 0x3c
    rcx = t300;

    // 0x1815fbd9e: mov r8, r9
    r8 = v6997;

    // 0x1815fbda1: shr r8, 0x20
    r8 = t301;

    // 0x1815fbda5: shr r8, cl
    r8 = t302;

    // 0x1815fbdb2: imul rdx, rsi
    rdx = t303;

    // 0x1815fbdc0: xor r15, rsi
    r15 = t304;

    // 0x1815fbdc3: imul r15, rsi
    r15 = t305;

    // 0x1815fbdc7: mov rcx, r15
    rcx = v7041;

    // 0x1815fbdca: shr rcx, 0x3c
    rcx = t306;

    // 0x1815fbdce: mov r10, r15
    r10 = v7041;

    // 0x1815fbdd1: shr r10, 0x20
    r10 = t307;

    // 0x1815fbdd5: shr r10, cl
    r10 = t308;

    // 0x1815fbdd8: xor r8, r9
    r8 = t309;

    // 0x1815fbddb: imul r8, rdi
    r8 = t310;

    // 0x1815fbddf: xor r10, r15
    r10 = t311;

    // 0x1815fbde2: imul r10, rsi
    r10 = t312;

    // 0x1815fbde6: xor r10, r8
    r10 = t313;

    // 0x1815fbdf3: xor rcx, r10
    rcx = t314;

    // 0x1815fbe00: add rsi, rcx
    rsi = t315;

    // 0x1815fbe03: lea rcx, [rdx + r11]
    rcx = t316;

    // 0x1815fbe07: add r11, rsi
    r11 = t317;

    // 0x1815fbe0a: and r11, r13
    r11 = t318;

    // 0x1815fbe0d: mov r8, qword ptr [rbp - 0x48]
    r8 = v6170;

    // 0x1815fbe11: imul r8, rcx
    r8 = t319;

    // 0x1815fbe15: add rax, r8
    rax = t320;

    // 0x1815fbe18: sub rdx, r8
    rdx = t321;

    // 0x1815fbe1b: shr rsi, 0x25
    rsi = t322;

    // 0x1815fbe22: adc esi, r14d
    rsi = t323;

    // 0x1815fbe25: shl rsi, 0x25
    rsi = t324;

    // 0x1815fbe29: or rsi, r11
    rsi = t325;

    // 0x1815fbe36: imul rdi, rsi
    rdi = t326;

    // 0x1815fbe3a: add rdi, rdx
    rdi = t327;

    // 0x1815fbe3d: sub rcx, r8
    rcx = t328;

    // 0x1815fbe40: mov r10, qword ptr [rbp - 0x58]
    r10 = v4934;

    // 0x1815fbe44: imul rdi, r10
    rdi = t329;

    // 0x1815fbe48: add rax, rdi
    rax = t330;

    // 0x1815fbe4b: sub rcx, rdi
    rcx = t331;

    // 0x1815fbe4e: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7231;

    // 0x1815fbe53: add rcx, rax
    rcx = t332;

    // 0x1815fbe5e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3693;

    // 0x1815fbe65: mov r9, qword ptr [rbp - 0x110]
    r9 = v5458;

    // 0x1815fbe6c: sub rdx, r9
    rdx = v7262;

    // 0x1815fbe6f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3712;

    // 0x1815fbe76: mov r8, qword ptr [rbp - 0x120]
    r8 = v5445;

    // 0x1815fbe7d: sbb rsi, r8
    rsi = v7274;

    // 0x1815fbe86: mov rax, qword ptr [rbp - 0x70]
    rax = v3643;

    // 0x1815fbe92: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5311;

    // 0x1815fbe9a: mov rcx, rsi
    rcx = v7278;

    // 0x1815fbea1: mov rax, rdx
    rax = v7266;

    // 0x1815fbea8: add rax, r9
    rax = v7264;

    // 0x1815fbec8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4282;

    // 0x1815fbecf: imul rax, rsi
    rax = v7379;

    // 0x1815fbee0: add rcx, qword ptr [rbp - 0x158]
    rcx = t333;

    // 0x1815fbeeb: imul rcx, r10
    rcx = t334;

    // 0x1815fbeef: mov rdi, r10
    rdi = v7217;

    // 0x1815fbef2: sub rax, rcx
    rax = t335;

    // 0x1815fbeff: add rdx, rax
    rdx = t336;

    // 0x1815fbf0c: imul rax, rsi
    rax = v7437;

    // 0x1815fbf14: add rax, rcx
    rax = t337;

    // 0x1815fbf21: add rcx, rax
    rcx = t338;

    // 0x1815fbf24: mov r10, qword ptr [rbp - 0x28]
    r10 = v5820;

    // 0x1815fbf2c: add rcx, rdx
    rcx = v7461;

    // 0x1815fbf37: mov r8, qword ptr [rbp - 0x178]
    r8 = v3569;

    // 0x1815fbf48: imul r8, rax
    r8 = t339;

    // 0x1815fbf56: add rax, r8
    rax = t340;

    // 0x1815fbf59: imul rax, qword ptr [rbp - 0xa0]
    rax = v7504;

    // 0x1815fbf61: sub r8, rax
    r8 = t341;

    // 0x1815fbf6e: add rcx, r8
    rcx = t342;

    // 0x1815fbf71: imul rcx, rsi
    rcx = v7526;

    // 0x1815fbf75: sub r8, rcx
    r8 = t343;

    // 0x1815fbf82: add rdx, r8
    rdx = t344;

    // 0x1815fbf85: imul rdx, qword ptr [rbp - 0x68]
    rdx = t345;

    // 0x1815fbf8a: sub r8, rdx
    r8 = t346;

    // 0x1815fbf97: add rsi, r8
    rsi = t347;

    // 0x1815fbf9a: imul rsi, rdi
    rsi = t348;

    // 0x1815fbf9e: sub r8, rsi
    r8 = t349;

    // 0x1815fbfab: add rdi, r8
    rdi = t350;

    // 0x1815fbfae: imul rdi, qword ptr [rbp - 0x90]
    rdi = v7592;

    // 0x1815fbfb6: sub r8, rdi
    r8 = t351;

    // 0x1815fbfb9: mov r9, r8
    r9 = v7604;

    // 0x1815fbfbc: mov r8, rdi
    r8 = v7600;

    // 0x1815fbfc9: add rdi, r9
    rdi = t352;

    // 0x1815fbfd0: add rax, qword ptr [rbp - 0x180]
    rax = t353;

    // 0x1815fbfd7: add rax, rcx
    rax = t354;

    // 0x1815fbfda: add rax, rdx
    rax = t355;

    // 0x1815fbfdd: add rax, rsi
    rax = t356;

    // 0x1815fbfe0: add rax, r8
    rax = t357;

    // 0x1815fbfe3: add rax, rdi
    rax = v7662;

    // 0x1815fbff0: add rcx, rax
    rcx = t358;

    // 0x1815fbff3: add rcx, qword ptr [rbp - 8]
    rcx = t359;

    // 0x1815fbffe: pop rbp
    rbp = v2057;

    // 0x18039bb1e: mov rsp, r12
    rsp = v6795;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5969;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6066;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6832;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6845;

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
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6740;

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
    rax = v6912;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7243;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v7736;

    // 0x18006d796: mov r8, rdx
    r8 = v7738;

    // 0x18006d799: imul r8, rax
    r8 = t360;

    // 0x18006d79d: mov r15, r8
    r15 = v7900;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t361;

    // 0x18006d7a4: mov rcx, r8
    rcx = v7900;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t362;

    // 0x18006d7ab: shr r15, cl
    r15 = t363;

    // 0x18006d7ae: xor r15, r8
    r15 = t364;

    // 0x18006d7b1: imul r15, rax
    r15 = t365;

    // 0x18006d7b5: xor r15, rdx
    r15 = t366;

    // 0x18006d7d3: imul rax, r15
    rax = t367;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t368;

    // 0x18006d7e4: xor rdi, rax
    rdi = t369;

    // 0x18006d7f1: imul rax, r15
    rax = t370;

    // 0x18006d7ff: xor rbx, rax
    rbx = t371;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t372;

    // 0x18006d855: sub rax, r15
    rax = t373;

    // 0x18006d858: mov rcx, rdi
    rcx = v7979;

    // 0x18006d85b: mov rdx, rbx
    rdx = v7994;

    // 0x18006d862: pop rbx
    rbx = v7756;

    // 0x18006d863: pop rdi
    rdi = v7722;

    // 0x18006d864: pop rsi
    rsi = v7764;

    // 0x18006d865: pop r12
    r12 = v7758;

    // 0x18006d867: pop r13
    r13 = v7768;

    // 0x18006d869: pop r14
    r14 = v7748;

    // 0x18006d86b: pop r15
    r15 = v7744;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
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
    *(uint8_t*)0x7fff001fee7f = t381;
    *(uint8_t*)0x7fff001fee7e = t382;
    *(uint8_t*)0x7fff001fee7d = t383;
    *(uint8_t*)0x7fff001fee7c = t384;
    *(uint8_t*)0x7fff001fee7b = t385;
    *(uint8_t*)0x7fff001fee7a = t386;
    *(uint8_t*)0x7fff001fee79 = t387;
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
    *(uint8_t*)0x7fff001fee27 = t388;
    *(uint8_t*)0x7fff001fee26 = t389;
    *(uint8_t*)0x7fff001fee25 = t390;
    *(uint8_t*)0x7fff001fee24 = t391;
    *(uint8_t*)0x7fff001fee23 = t392;
    *(uint8_t*)0x7fff001fee22 = t393;
    *(uint8_t*)0x7fff001fee21 = t394;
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
    *(uint8_t*)0x7fff001feebf = t395;
    *(uint8_t*)0x7fff001feebe = t396;
    *(uint8_t*)0x7fff001feebd = t397;
    *(uint8_t*)0x7fff001feebc = t398;
    *(uint8_t*)0x7fff001feebb = t399;
    *(uint8_t*)0x7fff001feeba = t400;
    *(uint8_t*)0x7fff001feeb9 = t401;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t402;
    *(uint8_t*)0x7fff001feec6 = t403;
    *(uint8_t*)0x7fff001feec5 = t404;
    *(uint8_t*)0x7fff001feec4 = t405;
    *(uint8_t*)0x7fff001feec3 = t406;
    *(uint8_t*)0x7fff001feec2 = t407;
    *(uint8_t*)0x7fff001feec1 = t408;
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
    *(uint8_t*)0x7fff001feee7 = t409;
    *(uint8_t*)0x7fff001feee6 = t410;
    *(uint8_t*)0x7fff001feee5 = t411;
    *(uint8_t*)0x7fff001feee4 = t412;
    *(uint8_t*)0x7fff001feee3 = t413;
    *(uint8_t*)0x7fff001feee2 = t414;
    *(uint8_t*)0x7fff001feee1 = t415;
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
    *(uint8_t*)0x7fff001feeff = t416;
    *(uint8_t*)0x7fff001feefe = t417;
    *(uint8_t*)0x7fff001feefd = t418;
    *(uint8_t*)0x7fff001feefc = t419;
    *(uint8_t*)0x7fff001feefb = t420;
    *(uint8_t*)0x7fff001feefa = t421;
    *(uint8_t*)0x7fff001feef9 = t422;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t423;
    *(uint8_t*)0x7fff001fef0e = t424;
    *(uint8_t*)0x7fff001fef0d = t425;
    *(uint8_t*)0x7fff001fef0c = t426;
    *(uint8_t*)0x7fff001fef0b = t427;
    *(uint8_t*)0x7fff001fef0a = t428;
    *(uint8_t*)0x7fff001fef09 = t429;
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
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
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
    *(uint8_t*)0x7fff001fef67 = t437;
    *(uint8_t*)0x7fff001fef66 = t438;
    *(uint8_t*)0x7fff001fef65 = t439;
    *(uint8_t*)0x7fff001fef64 = t440;
    *(uint8_t*)0x7fff001fef63 = t441;
    *(uint8_t*)0x7fff001fef62 = t442;
    *(uint8_t*)0x7fff001fef61 = t443;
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
    *(uint8_t*)0x7fff001fef7f = t444;
    *(uint8_t*)0x7fff001fef7e = t445;
    *(uint8_t*)0x7fff001fef7d = t446;
    *(uint8_t*)0x7fff001fef7c = t447;
    *(uint8_t*)0x7fff001fef7b = t448;
    *(uint8_t*)0x7fff001fef7a = t449;
    *(uint8_t*)0x7fff001fef79 = t450;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t451;
    *(uint8_t*)0x7fff001fefbe = t452;
    *(uint8_t*)0x7fff001fefbd = t453;
    *(uint8_t*)0x7fff001fefbc = t454;
    *(uint8_t*)0x7fff001fefbb = t455;
    *(uint8_t*)0x7fff001fefba = t456;
    *(uint8_t*)0x7fff001fefb9 = t457;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ee916: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181036f1a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181036f2b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815fafbf: push rbp
    *(uint8_t*)0x7fff001fee37 = t451;
    *(uint8_t*)0x7fff001fee36 = t452;
    *(uint8_t*)0x7fff001fee35 = t453;
    *(uint8_t*)0x7fff001fee34 = t454;
    *(uint8_t*)0x7fff001fee33 = t455;
    *(uint8_t*)0x7fff001fee32 = t456;
    *(uint8_t*)0x7fff001fee31 = t457;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815fafd2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1815fafde: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1815fb0c1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3051;

    // 0x1815fb104: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3131;

    // 0x1815fb112: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3153;

    // 0x1815fb11d: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3171;

    // 0x1815fb12d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3939c283feeed9a1;

    // 0x1815fb133: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3203;

    // 0x1815fb147: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3939c283feeed9a2;

    // 0x1815fb212: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3444;

    // 0x1815fb21b: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t458;
    *(uint8_t*)0x7fff001fecf6 = t459;
    *(uint8_t*)0x7fff001fecf5 = t460;
    *(uint8_t*)0x7fff001fecf4 = t461;
    *(uint8_t*)0x7fff001fecf3 = t462;
    *(uint8_t*)0x7fff001fecf2 = t463;
    *(uint8_t*)0x7fff001fecf1 = t464;
    *(uint64_t*)0x7fff001fecf0 = v3466;

    // 0x1815fb261: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t465;
    *(uint8_t*)0x7fff001fecfe = t466;
    *(uint8_t*)0x7fff001fecfd = t467;
    *(uint8_t*)0x7fff001fecfc = t468;
    *(uint8_t*)0x7fff001fecfb = t469;
    *(uint8_t*)0x7fff001fecfa = t470;
    *(uint8_t*)0x7fff001fecf9 = t471;
    *(uint64_t*)0x7fff001fecf8 = v3546;

    // 0x1815fb272: and r10d, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x1815fb285: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t473;
    *(uint8_t*)0x7fff001fecbe = t474;
    *(uint8_t*)0x7fff001fecbd = t475;
    *(uint8_t*)0x7fff001fecbc = t476;
    *(uint8_t*)0x7fff001fecbb = t477;
    *(uint8_t*)0x7fff001fecba = t478;
    *(uint8_t*)0x7fff001fecb9 = t479;
    *(uint64_t*)0x7fff001fecb8 = v3569;

    // 0x1815fb295: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t480;
    *(uint8_t*)0x7fff001fecb6 = t481;
    *(uint8_t*)0x7fff001fecb5 = t482;
    *(uint8_t*)0x7fff001fecb4 = t483;
    *(uint8_t*)0x7fff001fecb3 = t484;
    *(uint8_t*)0x7fff001fecb2 = t485;
    *(uint8_t*)0x7fff001fecb1 = t486;
    *(uint64_t*)0x7fff001fecb0 = v3597;

    // 0x1815fb2af: cmp r15, r9
    *(bytes<0>*)<sym> = 0x1aa50a6bb5adc8f4;

    // 0x1815fb2bc: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3643;

    // 0x1815fb2c4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t487;
    *(uint8_t*)0x7fff001fee06 = t488;
    *(uint8_t*)0x7fff001fee05 = t489;
    *(uint8_t*)0x7fff001fee04 = t490;
    *(uint8_t*)0x7fff001fee03 = t491;
    *(uint8_t*)0x7fff001fee02 = t492;
    *(uint8_t*)0x7fff001fee01 = t493;
    *(uint64_t*)0x7fff001fee00 = v3660;

    // 0x1815fb2e5: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3693;

    // 0x1815fb2f0: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3712;

    // 0x1815fb324: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0x85;
    *(uint8_t*)0x7fff001fede5 = 0xc2;
    *(uint8_t*)0x7fff001fede4 = 0x3c;
    *(uint8_t*)0x7fff001fede3 = 0xed;
    *(uint8_t*)0x7fff001fede2 = 0x90;
    *(uint8_t*)0x7fff001fede1 = 0xb5;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1815fb357: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3820;

    // 0x1815fb436: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t494;
    *(uint8_t*)0x7fff001fecce = t495;
    *(uint8_t*)0x7fff001feccd = t496;
    *(uint8_t*)0x7fff001feccc = t497;
    *(uint8_t*)0x7fff001feccb = t498;
    *(uint8_t*)0x7fff001fecca = t499;
    *(uint8_t*)0x7fff001fecc9 = t500;
    *(uint64_t*)0x7fff001fecc8 = v4074;

    // 0x1815fb47c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t501;
    *(uint8_t*)0x7fff001fecc6 = t502;
    *(uint8_t*)0x7fff001fecc5 = t503;
    *(uint8_t*)0x7fff001fecc4 = t504;
    *(uint8_t*)0x7fff001fecc3 = t505;
    *(uint8_t*)0x7fff001fecc2 = t506;
    *(uint8_t*)0x7fff001fecc1 = t507;
    *(uint64_t*)0x7fff001fecc0 = v4154;

    // 0x1815fb490: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t508;
    *(uint8_t*)0x7fff001fed2e = t509;
    *(uint8_t*)0x7fff001fed2d = t510;
    *(uint8_t*)0x7fff001fed2c = t511;
    *(uint8_t*)0x7fff001fed2b = t512;
    *(uint8_t*)0x7fff001fed2a = t513;
    *(uint8_t*)0x7fff001fed29 = t514;
    *(uint64_t*)0x7fff001fed28 = v4005;

    // 0x1815fb4c9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t515;
    *(uint8_t*)0x7fff001fece6 = t516;
    *(uint8_t*)0x7fff001fece5 = t517;
    *(uint8_t*)0x7fff001fece4 = t518;
    *(uint8_t*)0x7fff001fece3 = t519;
    *(uint8_t*)0x7fff001fece2 = t520;
    *(uint8_t*)0x7fff001fece1 = t521;
    *(uint64_t*)0x7fff001fece0 = v4245;

    // 0x1815fb4d4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t522;
    *(uint8_t*)0x7fff001fee16 = t523;
    *(uint8_t*)0x7fff001fee15 = t524;
    *(uint8_t*)0x7fff001fee14 = t525;
    *(uint8_t*)0x7fff001fee13 = t526;
    *(uint8_t*)0x7fff001fee12 = t527;
    *(uint8_t*)0x7fff001fee11 = t528;
    *(uint64_t*)0x7fff001fee10 = v4265;

    // 0x1815fb4de: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4282;

    // 0x1815fb4f6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t529;
    *(uint8_t*)0x7fff001fee2e = t530;
    *(uint8_t*)0x7fff001fee2d = t531;
    *(uint8_t*)0x7fff001fee2c = t532;
    *(uint8_t*)0x7fff001fee2b = t533;
    *(uint8_t*)0x7fff001fee2a = t534;
    *(uint8_t*)0x7fff001fee29 = t535;
    *(uint64_t*)0x7fff001fee28 = v4310;

    // 0x1815fb54c: and r9d, r13d
    *(bytes<0>*)<sym> = t536;

    // 0x1815fb54f: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t537;
    *(uint8_t*)0x7fff001fedce = t538;
    *(uint8_t*)0x7fff001fedcd = t539;
    *(uint8_t*)0x7fff001fedcc = t540;
    *(uint8_t*)0x7fff001fedcb = t541;
    *(uint8_t*)0x7fff001fedca = t542;
    *(uint8_t*)0x7fff001fedc9 = t543;
    *(uint64_t*)0x7fff001fedc8 = v4435;

    // 0x1815fb55f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t544;
    *(uint8_t*)0x7fff001fedd6 = t545;
    *(uint8_t*)0x7fff001fedd5 = t546;
    *(uint8_t*)0x7fff001fedd4 = t547;
    *(uint8_t*)0x7fff001fedd3 = t548;
    *(uint8_t*)0x7fff001fedd2 = t549;
    *(uint8_t*)0x7fff001fedd1 = t550;
    *(uint64_t*)0x7fff001fedd0 = v4457;

    // 0x1815fb573: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t551;
    *(uint8_t*)0x7fff001fecd6 = t552;
    *(uint8_t*)0x7fff001fecd5 = t553;
    *(uint8_t*)0x7fff001fecd4 = t554;
    *(uint8_t*)0x7fff001fecd3 = t555;
    *(uint8_t*)0x7fff001fecd2 = t556;
    *(uint8_t*)0x7fff001fecd1 = t557;
    *(uint64_t*)0x7fff001fecd0 = v4474;

    // 0x1815fb582: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t558;
    *(uint8_t*)0x7fff001fed36 = t559;
    *(uint8_t*)0x7fff001fed35 = t560;
    *(uint8_t*)0x7fff001fed34 = t561;
    *(uint8_t*)0x7fff001fed33 = t562;
    *(uint8_t*)0x7fff001fed32 = t563;
    *(uint8_t*)0x7fff001fed31 = t564;
    *(uint64_t*)0x7fff001fed30 = v4492;

    // 0x1815fb59c: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t565;
    *(uint8_t*)0x7fff001fecee = t566;
    *(uint8_t*)0x7fff001feced = t567;
    *(uint8_t*)0x7fff001fecec = t568;
    *(uint8_t*)0x7fff001feceb = t569;
    *(uint8_t*)0x7fff001fecea = t570;
    *(uint8_t*)0x7fff001fece9 = t571;
    *(uint64_t*)0x7fff001fece8 = v4532;

    // 0x1815fb5aa: cmp rcx, rax
    *(bytes<0>*)<sym> = t572;

    // 0x1815fb5ad: mov r8d, edi
    *(bytes<0>*)<sym> = t573;

    // 0x1815fb5b0: adc r8d, 0
    *(bytes<0>*)<sym> = t574;

    // 0x1815fb5b4: cmp rax, 1
    *(bytes<0>*)<sym> = t575;

    // 0x1815fb5b8: adc r8d, -1
    *(bytes<0>*)<sym> = t576;

    // 0x1815fb5bc: sub r8d, esi
    *(bytes<0>*)<sym> = t577;

    // 0x1815fb66d: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t578;
    *(uint8_t*)0x7fff001fed0e = t579;
    *(uint8_t*)0x7fff001fed0d = t580;
    *(uint8_t*)0x7fff001fed0c = t581;
    *(uint8_t*)0x7fff001fed0b = t582;
    *(uint8_t*)0x7fff001fed0a = t583;
    *(uint8_t*)0x7fff001fed09 = t584;
    *(uint64_t*)0x7fff001fed08 = v4809;

    // 0x1815fb681: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t585;
    *(uint8_t*)0x7fff001fed06 = t586;
    *(uint8_t*)0x7fff001fed05 = t587;
    *(uint8_t*)0x7fff001fed04 = t588;
    *(uint8_t*)0x7fff001fed03 = t589;
    *(uint8_t*)0x7fff001fed02 = t590;
    *(uint8_t*)0x7fff001fed01 = t591;
    *(uint64_t*)0x7fff001fed00 = v4677;

    // 0x1815fb6bd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t592;
    *(uint8_t*)0x7fff001fed1e = t593;
    *(uint8_t*)0x7fff001fed1d = t594;
    *(uint8_t*)0x7fff001fed1c = t595;
    *(uint8_t*)0x7fff001fed1b = t596;
    *(uint8_t*)0x7fff001fed1a = t597;
    *(uint8_t*)0x7fff001fed19 = t598;
    *(uint64_t*)0x7fff001fed18 = v4907;

    // 0x1815fb6ce: movzx ecx, r13b
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x1815fb6d2: and r14d, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1815fb6d5: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t602;
    *(uint8_t*)0x7fff001fedde = t603;
    *(uint8_t*)0x7fff001feddd = t604;
    *(uint8_t*)0x7fff001feddc = t605;
    *(uint8_t*)0x7fff001feddb = t606;
    *(uint8_t*)0x7fff001fedda = t607;
    *(uint8_t*)0x7fff001fedd9 = t608;
    *(uint64_t*)0x7fff001fedd8 = v4934;

    // 0x1815fb708: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t609;
    *(uint8_t*)0x7fff001fecde = t610;
    *(uint8_t*)0x7fff001fecdd = t611;
    *(uint8_t*)0x7fff001fecdc = t612;
    *(uint8_t*)0x7fff001fecdb = t613;
    *(uint8_t*)0x7fff001fecda = t614;
    *(uint8_t*)0x7fff001fecd9 = t615;
    *(uint64_t*)0x7fff001fecd8 = v5003;

    // 0x1815fb71f: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t616;
    *(uint8_t*)0x7fff001fed4e = t617;
    *(uint8_t*)0x7fff001fed4d = t618;
    *(uint8_t*)0x7fff001fed4c = t619;
    *(uint8_t*)0x7fff001fed4b = t620;
    *(uint8_t*)0x7fff001fed4a = t621;
    *(uint8_t*)0x7fff001fed49 = t622;
    *(uint64_t*)0x7fff001fed48 = v4453;

    // 0x1815fb79c: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t623;
    *(uint8_t*)0x7fff001fed6e = t624;
    *(uint8_t*)0x7fff001fed6d = t625;
    *(uint8_t*)0x7fff001fed6c = t626;
    *(uint8_t*)0x7fff001fed6b = t627;
    *(uint8_t*)0x7fff001fed6a = t628;
    *(uint8_t*)0x7fff001fed69 = t629;
    *(uint64_t*)0x7fff001fed68 = v5178;

    // 0x1815fb7b1: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t630;
    *(uint8_t*)0x7fff001fed46 = t631;
    *(uint8_t*)0x7fff001fed45 = t632;
    *(uint8_t*)0x7fff001fed44 = t633;
    *(uint8_t*)0x7fff001fed43 = t634;
    *(uint8_t*)0x7fff001fed42 = t635;
    *(uint8_t*)0x7fff001fed41 = t636;
    *(uint64_t*)0x7fff001fed40 = v5204;

    // 0x1815fb7d8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5259;

    // 0x1815fb7e3: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t637;
    *(uint8_t*)0x7fff001fed56 = t638;
    *(uint8_t*)0x7fff001fed55 = t639;
    *(uint8_t*)0x7fff001fed54 = t640;
    *(uint8_t*)0x7fff001fed53 = t641;
    *(uint8_t*)0x7fff001fed52 = t642;
    *(uint8_t*)0x7fff001fed51 = t643;
    *(uint64_t*)0x7fff001fed50 = v5272;

    // 0x1815fb7f9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x36148733026ee780;

    // 0x1815fb800: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5311;

    // 0x1815fb840: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb185a01920fc366e;

    // 0x1815fb856: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x7d;
    *(uint8_t*)0x7fff001fedb6 = 0x28;
    *(uint8_t*)0x7fff001fedb5 = 0x7b;
    *(uint8_t*)0x7fff001fedb4 = 0x53;
    *(uint8_t*)0x7fff001fedb3 = 0xe9;
    *(uint8_t*)0x7fff001fedb2 = 0x6a;
    *(uint8_t*)0x7fff001fedb1 = 0x8e;
    *(uint64_t*)0x7fff001fedb0 = v5400;

    // 0x1815fb85f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t644;
    *(uint8_t*)0x7fff001fed5e = t645;
    *(uint8_t*)0x7fff001fed5d = t646;
    *(uint8_t*)0x7fff001fed5c = t647;
    *(uint8_t*)0x7fff001fed5b = t648;
    *(uint8_t*)0x7fff001fed5a = t649;
    *(uint8_t*)0x7fff001fed59 = t650;
    *(uint64_t*)0x7fff001fed58 = v5413;

    // 0x1815fb883: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t651;
    *(uint8_t*)0x7fff001fee26 = t652;
    *(uint8_t*)0x7fff001fee25 = t653;
    *(uint8_t*)0x7fff001fee24 = t654;
    *(uint8_t*)0x7fff001fee23 = t655;
    *(uint8_t*)0x7fff001fee22 = t656;
    *(uint8_t*)0x7fff001fee21 = t657;
    *(uint64_t*)0x7fff001fee20 = v5432;

    // 0x1815fb88f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5445;

    // 0x1815fb89e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5458;

    // 0x1815fb8ad: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5473;

    // 0x1815fb8d2: movups xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1815fb8f9: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1815fb919: mov qword ptr [r13 + r15], rcx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v5572;

    // 0x1815fb940: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc2e19b8cf61fa314;

    // 0x1815fb94a: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1815fb979: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xc6;
    *(uint8_t*)0x7fff001fedfe = 0x30;
    *(uint8_t*)0x7fff001fedfd = 0x55;
    *(uint8_t*)0x7fff001fedfc = 0x83;
    *(uint8_t*)0x7fff001fedfb = 0x5a;
    *(uint8_t*)0x7fff001fedfa = 0x54;
    *(uint8_t*)0x7fff001fedf9 = 0x1a;
    *(uint64_t*)0x7fff001fedf8 = v5702;

    // 0x1815fb9da: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5820;

    // 0x1815fb9e1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t658;
    *(uint8_t*)0x7fff001fee2e = t659;
    *(uint8_t*)0x7fff001fee2d = t660;
    *(uint8_t*)0x7fff001fee2c = t661;
    *(uint8_t*)0x7fff001fee2b = t662;
    *(uint8_t*)0x7fff001fee2a = t663;
    *(uint8_t*)0x7fff001fee29 = t664;
    *(uint64_t*)0x7fff001fee28 = v5844;

    // 0x1815fbab2: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5940;

    // 0x1815fbab9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t665;
    *(uint8_t*)0x7fff001fee26 = t666;
    *(uint8_t*)0x7fff001fee25 = t667;
    *(uint8_t*)0x7fff001fee24 = t668;
    *(uint8_t*)0x7fff001fee23 = t669;
    *(uint8_t*)0x7fff001fee22 = t670;
    *(uint8_t*)0x7fff001fee21 = t671;
    *(uint64_t*)0x7fff001fee20 = v6129;

    // 0x1815fbad6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t672;
    *(uint8_t*)0x7fff001fedee = t673;
    *(uint8_t*)0x7fff001feded = t674;
    *(uint8_t*)0x7fff001fedec = t675;
    *(uint8_t*)0x7fff001fedeb = t541;
    *(uint8_t*)0x7fff001fedea = t542;
    *(uint8_t*)0x7fff001fede9 = t543;
    *(uint64_t*)0x7fff001fede8 = v6170;

    // 0x1815fbb06: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t676;
    *(uint8_t*)0x7fff001fedf6 = t677;
    *(uint8_t*)0x7fff001fedf5 = t678;
    *(uint8_t*)0x7fff001fedf4 = t679;
    *(uint8_t*)0x7fff001fedf3 = t680;
    *(uint8_t*)0x7fff001fedf2 = t681;
    *(uint8_t*)0x7fff001fedf1 = t682;
    *(uint64_t*)0x7fff001fedf0 = v6220;

    // 0x1815fbb4c: cmp rax, rdx
    *(bytes<0>*)<sym> = t683;

    // 0x1815fbb4f: adc esi, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x1815fbb5c: mov r14d, r10d
    *(bytes<0>*)<sym> = t685;

    // 0x1815fbb5f: xor r14d, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x1815fbb6b: shr edx, 0x15
    *(bytes<0>*)<sym> = t687;

    // 0x1815fbb6e: and edx, 1
    *(bytes<0>*)<sym> = t688;

    // 0x1815fbb71: mov r13d, r10d
    *(bytes<0>*)<sym> = t685;

    // 0x1815fbc7f: movzx ecx, r10b
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x1815fbcb5: movzx ecx, cl
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x1815fbcd4: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t693;
    *(uint8_t*)0x7fff001fee46 = t694;
    *(uint8_t*)0x7fff001fee45 = t695;
    *(uint8_t*)0x7fff001fee44 = t696;
    *(uint8_t*)0x7fff001fee43 = t697;
    *(uint8_t*)0x7fff001fee42 = t698;
    *(uint8_t*)0x7fff001fee41 = t699;
    *(uint64_t*)0x7fff001fee40 = v6797;

    // 0x1815fbcd8: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t700;
    *(uint8_t*)0x7fff001fee7e = t701;
    *(uint8_t*)0x7fff001fee7d = t702;
    *(uint8_t*)0x7fff001fee7c = t703;
    *(uint8_t*)0x7fff001fee7b = t704;
    *(uint8_t*)0x7fff001fee7a = t705;
    *(uint8_t*)0x7fff001fee79 = t706;
    *(uint64_t*)0x7fff001fee78 = v5969;

    // 0x1815fbcdd: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t707;
    *(uint8_t*)0x7fff001feebe = t708;
    *(uint8_t*)0x7fff001feebd = t709;
    *(uint8_t*)0x7fff001feebc = t710;
    *(uint8_t*)0x7fff001feebb = t711;
    *(uint8_t*)0x7fff001feeba = t712;
    *(uint8_t*)0x7fff001feeb9 = t713;
    *(uint64_t*)0x7fff001feeb8 = v6066;

    // 0x1815fbce6: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t714;
    *(uint8_t*)0x7fff001feec6 = t715;
    *(uint8_t*)0x7fff001feec5 = t716;
    *(uint8_t*)0x7fff001feec4 = t717;
    *(uint8_t*)0x7fff001feec3 = t718;
    *(uint8_t*)0x7fff001feec2 = t719;
    *(uint8_t*)0x7fff001feec1 = t720;
    *(uint64_t*)0x7fff001feec0 = v6832;

    // 0x1815fbcf2: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t721;
    *(uint8_t*)0x7fff001feee6 = t722;
    *(uint8_t*)0x7fff001feee5 = t723;
    *(uint8_t*)0x7fff001feee4 = t724;
    *(uint8_t*)0x7fff001feee3 = t725;
    *(uint8_t*)0x7fff001feee2 = t726;
    *(uint8_t*)0x7fff001feee1 = t727;
    *(uint64_t*)0x7fff001feee0 = v6845;

    // 0x1815fbcfa: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t728;
    *(uint8_t*)0x7fff001fef66 = t729;
    *(uint8_t*)0x7fff001fef65 = t730;
    *(uint8_t*)0x7fff001fef64 = t731;
    *(uint8_t*)0x7fff001fef63 = t732;
    *(uint8_t*)0x7fff001fef62 = t733;
    *(uint8_t*)0x7fff001fef61 = t734;
    *(uint64_t*)0x7fff001fef60 = v6740;

    // 0x1815fbd07: movzx eax, al
    *(bytes<0>*)<sym> = t735;
    *(bytes<0>*)<sym> = t736;

    // 0x1815fbd33: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6912;

    // 0x1815fbd57: cmp rax, rbx
    *(bytes<0>*)<sym> = t737;

    // 0x1815fbd61: mov esi, r14d
    *(bytes<0>*)<sym> = t738;

    // 0x1815fbd64: adc esi, 0
    *(bytes<0>*)<sym> = t739;

    // 0x1815fbe1f: cmp r11, rbx
    *(bytes<0>*)<sym> = t740;

    // 0x1815fbe22: adc esi, r14d
    *(bytes<0>*)<sym> = t741;

    // 0x1815fbe56: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t742;
    *(uint8_t*)0x7fff001fefbe = t743;
    *(uint8_t*)0x7fff001fefbd = t744;
    *(uint8_t*)0x7fff001fefbc = t745;
    *(uint8_t*)0x7fff001fefbb = t746;
    *(uint8_t*)0x7fff001fefba = t747;
    *(uint8_t*)0x7fff001fefb9 = t748;
    *(uint64_t*)0x7fff001fefb8 = v7243;

    // 0x1815fbeae: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v7349;

    // 0x1815fbeb6: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7341;

    // 0x1815fbf2f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t749;
    *(uint8_t*)0x7fff001fefde = t750;
    *(uint8_t*)0x7fff001fefdd = t751;
    *(uint8_t*)0x7fff001fefdc = t752;
    *(uint8_t*)0x7fff001fefdb = t753;
    *(uint8_t*)0x7fff001fefda = t754;
    *(uint8_t*)0x7fff001fefd9 = t755;
    *(uint64_t*)0x7fff001fefd8 = v7475;

    // 0x18039bb21: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x18039bb26;

    // 0x18039bb2e: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x18039bb33;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t756;
    *(uint8_t*)0x7fff001feff6 = t757;
    *(uint8_t*)0x7fff001feff5 = t758;
    *(uint8_t*)0x7fff001feff4 = t759;
    *(uint8_t*)0x7fff001feff3 = t760;
    *(uint8_t*)0x7fff001feff2 = t761;
    *(uint8_t*)0x7fff001feff1 = t762;
    *(uint64_t*)0x7fff001feff0 = v7744;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t763;
    *(uint8_t*)0x7fff001fefee = t764;
    *(uint8_t*)0x7fff001fefed = t765;
    *(uint8_t*)0x7fff001fefec = t766;
    *(uint8_t*)0x7fff001fefeb = t767;
    *(uint8_t*)0x7fff001fefea = t768;
    *(uint8_t*)0x7fff001fefe9 = t769;
    *(uint64_t*)0x7fff001fefe8 = v7748;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t770;
    *(uint8_t*)0x7fff001fefe6 = t771;
    *(uint8_t*)0x7fff001fefe5 = t772;
    *(uint8_t*)0x7fff001fefe4 = t773;
    *(uint8_t*)0x7fff001fefe3 = t774;
    *(uint8_t*)0x7fff001fefe2 = t775;
    *(uint8_t*)0x7fff001fefe1 = t776;
    *(uint64_t*)0x7fff001fefe0 = v7768;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7758;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t777;
    *(uint8_t*)0x7fff001fefd6 = t778;
    *(uint8_t*)0x7fff001fefd5 = t779;
    *(uint8_t*)0x7fff001fefd4 = t780;
    *(uint8_t*)0x7fff001fefd3 = t781;
    *(uint8_t*)0x7fff001fefd2 = t782;
    *(uint8_t*)0x7fff001fefd1 = t783;
    *(uint64_t*)0x7fff001fefd0 = v7764;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t784;
    *(uint8_t*)0x7fff001fefce = t785;
    *(uint8_t*)0x7fff001fefcd = t786;
    *(uint8_t*)0x7fff001fefcc = t787;
    *(uint8_t*)0x7fff001fefcb = t788;
    *(uint8_t*)0x7fff001fefca = t789;
    *(uint8_t*)0x7fff001fefc9 = t790;
    *(uint64_t*)0x7fff001fefc8 = v7722;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t791;
    *(uint8_t*)0x7fff001fefc6 = t792;
    *(uint8_t*)0x7fff001fefc5 = t793;
    *(uint8_t*)0x7fff001fefc4 = t794;
    *(uint8_t*)0x7fff001fefc3 = t795;
    *(uint8_t*)0x7fff001fefc2 = t796;
    *(uint8_t*)0x7fff001fefc1 = t797;
    *(uint64_t*)0x7fff001fefc0 = v7756;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x34f86c756b08b708: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t798;
    *(uint8_t*)0x34f86c756b08b708 = t798;

    // 0x34f86c756b08b70a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t799;
    *(uint8_t*)0x34f86c756b08b708 = t799;

    // 0x34f86c756b08b70c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t800;
    *(uint8_t*)0x34f86c756b08b708 = t800;

    // 0x34f86c756b08b70e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t801;
    *(uint8_t*)0x34f86c756b08b708 = t801;

    // 0x34f86c756b08b710: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t802;
    *(uint8_t*)0x34f86c756b08b708 = t802;

    // 0x34f86c756b08b712: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t803;
    *(uint8_t*)0x34f86c756b08b708 = t803;

    // 0x34f86c756b08b714: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t804;
    *(uint8_t*)0x34f86c756b08b708 = t804;

    // 0x34f86c756b08b716: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t805;
    *(uint8_t*)0x34f86c756b08b708 = t805;

    // 0x34f86c756b08b718: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t806;
    *(uint8_t*)0x34f86c756b08b708 = t806;

    // 0x34f86c756b08b71a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t807;
    *(uint8_t*)0x34f86c756b08b708 = t807;

    // 0x34f86c756b08b71c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t808;
    *(uint8_t*)0x34f86c756b08b708 = t808;

    // 0x34f86c756b08b71e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t809;
    *(uint8_t*)0x34f86c756b08b708 = t809;

    // 0x34f86c756b08b720: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t810;
    *(uint8_t*)0x34f86c756b08b708 = t810;

    // 0x34f86c756b08b722: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t811;
    *(uint8_t*)0x34f86c756b08b708 = t811;

    // 0x34f86c756b08b724: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t812;
    *(uint8_t*)0x34f86c756b08b708 = t812;

    // 0x34f86c756b08b726: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t813;
    *(uint8_t*)0x34f86c756b08b708 = t813;

    // 0x34f86c756b08b728: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t814;
    *(uint8_t*)0x34f86c756b08b708 = t814;

    // 0x34f86c756b08b72a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t815;
    *(uint8_t*)0x34f86c756b08b708 = t815;

    // 0x34f86c756b08b72c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t816;
    *(uint8_t*)0x34f86c756b08b708 = t816;

    // 0x34f86c756b08b72e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t817;
    *(uint8_t*)0x34f86c756b08b708 = t817;

    // 0x34f86c756b08b730: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t818;
    *(uint8_t*)0x34f86c756b08b708 = t818;

    // 0x34f86c756b08b732: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t819;
    *(uint8_t*)0x34f86c756b08b708 = t819;

    // 0x34f86c756b08b734: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t820;
    *(uint8_t*)0x34f86c756b08b708 = t820;

    // 0x34f86c756b08b736: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t821;
    *(uint8_t*)0x34f86c756b08b708 = t821;

    // 0x34f86c756b08b738: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t822;
    *(uint8_t*)0x34f86c756b08b708 = t822;

    // 0x34f86c756b08b73a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t823;
    *(uint8_t*)0x34f86c756b08b708 = t823;

    // 0x34f86c756b08b73c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t824;
    *(uint8_t*)0x34f86c756b08b708 = t824;

    // 0x34f86c756b08b73e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t825;
    *(uint8_t*)0x34f86c756b08b708 = t825;

    // 0x34f86c756b08b740: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t826;
    *(uint8_t*)0x34f86c756b08b708 = t826;

    // 0x34f86c756b08b742: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t827;
    *(uint8_t*)0x34f86c756b08b708 = t827;

    // 0x34f86c756b08b744: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t828;
    *(uint8_t*)0x34f86c756b08b708 = t828;

    // 0x34f86c756b08b746: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t829;
    *(uint8_t*)0x34f86c756b08b708 = t829;

    // 0x34f86c756b08b748: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t830;
    *(uint8_t*)0x34f86c756b08b708 = t830;

    // 0x34f86c756b08b74a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t831;
    *(uint8_t*)0x34f86c756b08b708 = t831;

    // 0x34f86c756b08b74c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t832;
    *(uint8_t*)0x34f86c756b08b708 = t832;

    // 0x34f86c756b08b74e: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t833;
    *(uint8_t*)0x34f86c756b08b708 = t833;

    // 0x34f86c756b08b750: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t834;
    *(uint8_t*)0x34f86c756b08b708 = t834;

    // 0x34f86c756b08b752: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t835;
    *(uint8_t*)0x34f86c756b08b708 = t835;

    // 0x34f86c756b08b754: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t836;
    *(uint8_t*)0x34f86c756b08b708 = t836;

    // 0x34f86c756b08b756: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t837;
    *(uint8_t*)0x34f86c756b08b708 = t837;

    // 0x34f86c756b08b758: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t838;
    *(uint8_t*)0x34f86c756b08b708 = t838;

    // 0x34f86c756b08b75a: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t839;
    *(uint8_t*)0x34f86c756b08b708 = t839;

    // 0x34f86c756b08b75c: add byte ptr [rax], al
    *(uint8_t*)0x34f86c756b08b708 = t840;
    *(uint8_t*)0x34f86c756b08b708 = t840;
```
