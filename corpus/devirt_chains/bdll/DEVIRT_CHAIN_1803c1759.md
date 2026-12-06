# Devirtualized pseudocode — chain bdll_1803c1759

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c1759` |
| seed | `0xe660fee2dc431f77` |
| insns_emulated | `4000` |
| expected_insns | `1320` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1474` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1228 |
| raw mem_writes | 6577 |
| stmts after lifting | 7805 |
| constant-only writes before fold | 6853 |
| constant-only writes after fold  | 6853 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 6105 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xffffffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1476
```

## CSE common sub-expressions

```
    t1 = (v3388 * v2964)
    t2 = zext<?>(v3394)
    t3 = zext<?>(v3397)
    t4 = zext<?>(v3405)
    t5 = zext<?>(v3408)
    t6 = zext<?>(v3417)
    t7 = (v3443 >> 0x15)
    t8 = concat(0x0, (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3480)
   t10 = zext<?>(v3485)
   t11 = zext<?>(v3501)
   t12 = (v3502 << 0x15)
   t13 = (v3418 | v3512)
   t14 = zext<?>(v3526)
   t15 = (v3563 >> 0x2a)
   t16 = zext<?>(v3572)
   t17 = concat(0x0, (((~(v3590) & ~(v3594)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3610 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3614)
   t20 = zext<?>(v3617)
   t21 = zext<?>(v3625)
   t22 = zext<?>(v3633)
   t23 = zext<?>(v3636)
   t24 = zext<?>(v3652)
   t25 = (v3653 << 0x2a)
   t26 = (v3519 & v3670)
   t27 = (v3672 | v3663)
   t28 = zext<?>(v3686)
   t29 = (v3701 >> 0x3f)
   t30 = zext<?>(v3710)
   t31 = concat(extract<63:8>(v3687), (((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0))
   t32 = concat(extract<63:8>(v3687), ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3703)))
   t33 = concat(extract<63:8>(v3637), (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, (((v3610 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, ((((~(v3590) & ~(v3594)) == 1) ? 0x1 : 0x0) | (((v3610 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0))))
   t36 = zext<?>(v3759)
   t37 = concat(extract<63:8>(v3760), ((v3773 == 1) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v3760), (((v3773 == 1) ? 0x1 : 0x0) & ((((~(v3590) & ~(v3594)) == 1) ? 0x1 : 0x0) | (((v3610 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))))
   t39 = concat(extract<63:8>(v3760), ((((v3773 == 1) ? 0x1 : 0x0) & ((((~(v3590) & ~(v3594)) == 1) ? 0x1 : 0x0) | (((v3610 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))) | (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v3760), (((((v3773 == 1) ? 0x1 : 0x0) & ((((~(v3590) & ~(v3594)) == 1) ? 0x1 : 0x0) | (((v3610 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))) | (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)) ^ ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3703))))
   t41 = zext<?>(v3799)
   t42 = (v3800 << 0x3f)
   t43 = ((extract<0:0>((v3679 >> 0x3f)) == 0) ? v3679 : (v3679 & (v3679 - 0x8000000000000000)))
   t44 = (v3810 - v3812)
   t45 = (v3814 + v3802)
   t46 = zext<?>(v3904)
   t47 = zext<?>(v3907)
   t48 = zext<?>(v3915)
   t49 = zext<?>(v3918)
   t50 = zext<?>(v3927)
   t51 = concat(0x0, (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3974)
   t53 = zext<?>(v3995)
   t54 = concat(0x0, ((v4012 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4020)
   t56 = (v4029 << 0x15)
   t57 = (v3928 | v4031)
   t58 = concat(0x0, (((~(v4072) & ~(v4076)) == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, ((v4092 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4096)
   t61 = zext<?>(v4099)
   t62 = zext<?>(v4107)
   t63 = zext<?>(v4115)
   t64 = zext<?>(v4134)
   t65 = concat(0x0, ((v4154 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4158)
   t67 = zext<?>(v4166)
   t68 = zext<?>(v4175)
   t69 = (v4167 << 0x2a)
   t70 = (v4038 & v4190)
   t71 = (v4192 | v4183)
   t72 = zext<?>(v4213)
   t73 = concat(0x0, (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0))
   t74 = concat(0x0, (((v4092 == 1) ? 0x1 : 0x0) & (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, ((((~(v4072) & ~(v4076)) == 1) ? 0x1 : 0x0) | (((v4092 == 1) ? 0x1 : 0x0) & (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0))))
   t76 = concat(0x0, ((v4250 == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((v4250 == 1) ? 0x1 : 0x0) & ((((~(v4072) & ~(v4076)) == 1) ? 0x1 : 0x0) | (((v4092 == 1) ? 0x1 : 0x0) & (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0)))))
   t78 = concat(0x0, ((((v4250 == 1) ? 0x1 : 0x0) & ((((~(v4072) & ~(v4076)) == 1) ? 0x1 : 0x0) | (((v4092 == 1) ? 0x1 : 0x0) & (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0)))) | (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0)))
   t79 = concat(0x0, (((((v4250 == 1) ? 0x1 : 0x0) & ((((~(v4072) & ~(v4076)) == 1) ? 0x1 : 0x0) | (((v4092 == 1) ? 0x1 : 0x0) & (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0)))) | (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3703)))
   t80 = concat(0x0, ((v4280 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((v4012 == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, ((((v4012 == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)) ^ (((((v4250 == 1) ? 0x1 : 0x0) & ((((~(v4072) & ~(v4076)) == 1) ? 0x1 : 0x0) | (((v4092 == 1) ? 0x1 : 0x0) & (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0)))) | (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3703))))
   t83 = zext<?>(v4299)
   t84 = (v4300 << 0x3f)
   t85 = ((extract<0:0>((v4199 >> 0x3f)) == 0) ? v4199 : (v4199 & (v4199 - 0x8000000000000000)))
   t86 = (v4310 - v4312)
   t87 = (v4314 + v4302)
   t88 = (v4621 ^ v4617)
   t89 = (v4623 * v4617)
   t90 = (v4634 >> 0x3c)
   t91 = (v4643 >> 0x20)
   t92 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
   t93 = (v4652 ^ v4630)
   t94 = (v4668 ^ v4666)
   t95 = (v4670 * v4666)
   t96 = (v4681 >> 0x3c)
   t97 = (v4690 >> 0x20)
   t98 = (v4692 >> (zext<64>(extract<7:0>(v4683)) & 0x3f))
   t99 = (v4659 * v4617)
  t100 = (v4699 ^ v4677)
  t101 = (v4710 * v4666)
  t102 = (v4706 ^ v4717)
  t103 = (v4730 ^ v4728)
  t104 = (v4734 * v4728)
  t105 = (v4745 >> 0x3c)
  t106 = (v4754 >> 0x20)
  t107 = (v4756 >> (zext<64>(extract<7:0>(v4747)) & 0x3f))
  t108 = (v4770 ^ v4721)
  t109 = (v4763 ^ v4741)
  t110 = (v4779 * v4728)
  t111 = (v4786 ^ v4717)
  t112 = (v4808 ^ v4790)
  t113 = (v4810 | v4772)
  t114 = concat(0x0, ((v4874 == 1) ? 0x1 : 0x0))
  t115 = (v4887 ^ v4885)
  t116 = (v4889 * v4885)
  t117 = (v4900 >> 0x3c)
  t118 = (v4909 >> 0x20)
  t119 = (v4911 >> (zext<64>(extract<7:0>(v4902)) & 0x3f))
  t120 = (v4918 ^ v4896)
  t121 = (v4931 * v4885)
  t122 = (v4938 ^ v4717)
  t123 = concat(0x0, ((v4957 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v4970)
  t125 = zext<?>(v4973)
  t126 = (v4609 * v4974)
  t127 = (v4981 + v4854)
  t128 = (v5456 - v5475)
  t129 = (v5477 + v5436)
  t130 = (v6518 ^ v6516)
  t131 = (v6520 * v6516)
  t132 = (v6531 >> 0x3c)
  t133 = (v6540 >> 0x20)
  t134 = (v6542 >> (zext<64>(extract<7:0>(v6533)) & 0x3f))
  t135 = (v6549 ^ v6527)
  t136 = (v6556 * v6516)
  t137 = (v6563 ^ v4717)
  t138 = (v6598 + v6590)
  t139 = (v6664 - v6671)
  t140 = (v6681 + v6673)
  t141 = (v6723 - v6716)
  t142 = (v6733 + v6725)
  t143 = (v7050 + v7048)
  t144 = (v7148 - v7141)
  t145 = (v7158 + v7150)
  t146 = (v7381 - v7251)
  t147 = (v7383 + v7391)
  t148 = (v7505 - v7251)
  t149 = (v7546 + v7391)
  t150 = (v6852 - v7619)
  t151 = (v7629 + v7621)
  t152 = (v7771 ^ v7767)
  t153 = (v7773 * v7767)
  t154 = (v7784 >> 0x3c)
  t155 = (v7793 >> 0x20)
  t156 = (v7795 >> (zext<64>(extract<7:0>(v7786)) & 0x3f))
  t157 = zext<?>(v7815)
  t158 = zext<?>(v7823)
  t159 = (v7830 ^ v7828)
  t160 = (v7832 * v7828)
  t161 = (v7843 >> 0x3c)
  t162 = (v7852 >> 0x20)
  t163 = (v7854 >> (zext<64>(extract<7:0>(v7845)) & 0x3f))
  t164 = zext<?>(v7868)
  t165 = zext<?>(v7876)
  t166 = zext<?>(v7881)
  t167 = concat(extract<63:8>(v7882), (extract<7:0>(v7881) ^ 0x8a))
  t168 = concat(extract<63:8>(v7882), ((extract<7:0>(v7881) ^ 0x8a) + 0x91))
  t169 = zext<?>(v7904)
  t170 = zext<?>(v8069)
  t171 = concat(extract<63:8>(v8070), 0x0)
  t172 = zext<?>(v8079)
  t173 = concat(extract<63:8>(v8080), 0x0)
  t174 = concat(extract<63:8>(v9022), 0x1)
  t175 = concat(extract<63:8>(v9022), 0x0)
  t176 = extract<63:56>(v2059)
  t177 = extract<55:48>(v2059)
  t178 = extract<47:40>(v2059)
  t179 = extract<39:32>(v2059)
  t180 = extract<31:24>(v2059)
  t181 = extract<23:16>(v2059)
  t182 = extract<15:8>(v2059)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2049)
  t205 = extract<55:48>(v2049)
  t206 = extract<47:40>(v2049)
  t207 = extract<39:32>(v2049)
  t208 = extract<31:24>(v2049)
  t209 = extract<23:16>(v2049)
  t210 = extract<15:8>(v2049)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2054)
  t219 = extract<55:48>(v2054)
  t220 = extract<47:40>(v2054)
  t221 = extract<39:32>(v2054)
  t222 = extract<31:24>(v2054)
  t223 = extract<23:16>(v2054)
  t224 = extract<15:8>(v2054)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2247)
  t233 = extract<55:48>(v2247)
  t234 = extract<47:40>(v2247)
  t235 = extract<39:32>(v2247)
  t236 = extract<31:24>(v2247)
  t237 = extract<23:16>(v2247)
  t238 = extract<15:8>(v2247)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2053)
  t247 = extract<55:48>(v2053)
  t248 = extract<47:40>(v2053)
  t249 = extract<39:32>(v2053)
  t250 = extract<31:24>(v2053)
  t251 = extract<23:16>(v2053)
  t252 = extract<15:8>(v2053)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2805)
  t261 = extract<55:48>(v2805)
  t262 = extract<47:40>(v2805)
  t263 = extract<39:32>(v2805)
  t264 = extract<31:24>(v2805)
  t265 = extract<23:16>(v2805)
  t266 = extract<15:8>(v2805)
  t267 = extract<63:56>(v2818)
  t268 = extract<55:48>(v2818)
  t269 = extract<47:40>(v2818)
  t270 = extract<39:32>(v2818)
  t271 = extract<31:24>(v2818)
  t272 = extract<23:16>(v2818)
  t273 = extract<15:8>(v2818)
  t274 = extract<63:56>(v2964)
  t275 = extract<55:48>(v2964)
  t276 = extract<47:40>(v2964)
  t277 = extract<39:32>(v2964)
  t278 = extract<31:24>(v2964)
  t279 = extract<23:16>(v2964)
  t280 = extract<15:8>(v2964)
  t281 = extract<63:56>(v2979)
  t282 = extract<55:48>(v2979)
  t283 = extract<47:40>(v2979)
  t284 = extract<39:32>(v2979)
  t285 = extract<31:24>(v2979)
  t286 = extract<23:16>(v2979)
  t287 = extract<15:8>(v2979)
  t288 = extract<63:56>(v2992)
  t289 = extract<55:48>(v2992)
  t290 = extract<47:40>(v2992)
  t291 = extract<39:32>(v2992)
  t292 = extract<31:24>(v2992)
  t293 = extract<23:16>(v2992)
  t294 = extract<15:8>(v2992)
  t295 = extract<63:56>(v3005)
  t296 = extract<55:48>(v3005)
  t297 = extract<47:40>(v3005)
  t298 = extract<39:32>(v3005)
  t299 = extract<31:24>(v3005)
  t300 = extract<23:16>(v3005)
  t301 = extract<15:8>(v3005)
  t302 = extract<63:56>(v3031)
  t303 = extract<55:48>(v3031)
  t304 = extract<47:40>(v3031)
  t305 = extract<39:32>(v3031)
  t306 = extract<31:24>(v3031)
  t307 = extract<23:16>(v3031)
  t308 = extract<15:8>(v3031)
  t309 = extract<31:0>(v3390)
  t310 = (v3394 & 0x1fffff)
  t311 = (v3405 + 0x10)
  t312 = (v3408 & 0x1fffff)
  t313 = extract<63:56>(v3445)
  t314 = extract<55:48>(v3445)
  t315 = extract<47:40>(v3445)
  t316 = extract<39:32>(v3445)
  t317 = extract<31:24>(v3445)
  t318 = extract<23:16>(v3445)
  t319 = extract<15:8>(v3445)
  t320 = -(v3397)
  t321 = extract<31:0>((v3478 + v3445))
  t322 = (v3480 & 0x1fffff)
  t323 = (v3417 - v3397)
  t324 = (v3480 + zext<?>(v3495))
  t325 = (v3501 & 0x1fffff)
  t326 = extract<31:0>(v3565)
  t327 = -(v3485)
  t328 = extract<31:0>(v3612)
  t329 = (v3614 & extract<31:0>(v3478))
  t330 = (v3617 | extract<31:0>(v3596))
  t331 = extract<31:0>((v3626 + v3573))
  t332 = (v3633 & 0x1fffff)
  t333 = (v3526 - v3485)
  t334 = ((v3572 + v3625) + zext<?>(v3646))
  t335 = (v3652 & 0x1fffff)
  t336 = extract<31:0>(v3703)
  t337 = (v3636 - v3686)
  t338 = -(v3636)
  t339 = (v3625 + extract<31:0>(v3565))
  t340 = (v3759 & 0x1fffff)
  t341 = (((((v3773 == 1) ? 0x1 : 0x0) & ((((~(v3590) & ~(v3594)) == 1) ? 0x1 : 0x0) | (((v3610 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))) | (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)) ^ ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3703)))
  t342 = zext<?>(v3798)
  t343 = extract<63:56>(v3390)
  t344 = extract<55:48>(v3390)
  t345 = extract<47:40>(v3390)
  t346 = extract<39:32>(v3390)
  t347 = extract<31:24>(v3390)
  t348 = extract<23:16>(v3390)
  t349 = extract<15:8>(v3390)
  t350 = (v3904 & 0x1fffff)
  t351 = (v3915 + 0x10)
  t352 = (v3918 & 0x1fffff)
  t353 = -(v3907)
  t354 = (extract<31:0>(v3972) + extract<31:0>(v3970))
  t355 = (v3974 & 0x1fffff)
  t356 = (v3927 - 0x10)
  t357 = (v3974 + extract<31:0>(v4018))
  t358 = -(v3995)
  t359 = extract<31:0>(v4094)
  t360 = (v4096 & extract<31:0>(v3970))
  t361 = (v4099 | extract<31:0>(v4078))
  t362 = (v4107 + extract<31:0>(v3565))
  t363 = (v4115 & 0x1fffff)
  t364 = (v4020 & 0x1fffff)
  t365 = (extract<31:0>(v4156) & extract<31:0>(v4018))
  t366 = (v4158 + v4115)
  t367 = (v4020 | v4166)
  t368 = -(v4134)
  t369 = (v4175 & 0x1fffff)
  t370 = ((((v4012 == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)) ^ (((((v4250 == 1) ? 0x1 : 0x0) & ((((~(v4072) & ~(v4076)) == 1) ? 0x1 : 0x0) | (((v4092 == 1) ? 0x1 : 0x0) & (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0)))) | (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3703)))
  t371 = zext<?>(v4298)
  t372 = extract<63:56>(v4717)
  t373 = extract<55:48>(v4717)
  t374 = extract<47:40>(v4717)
  t375 = extract<39:32>(v4717)
  t376 = extract<31:24>(v4717)
  t377 = extract<23:16>(v4717)
  t378 = extract<15:8>(v4717)
  t379 = ((v4874 == 1) ? 0x1 : 0x0)
  t380 = extract<31:0>(v4876)
  t381 = (v4942 - v4949)
  t382 = ((v4957 == 1) ? 0x1 : 0x0)
  t383 = extract<31:0>(v4961)
  t384 = (v4970 & extract<31:0>(v4961))
  t385 = extract<63:56>(v5497)
  t386 = extract<55:48>(v5497)
  t387 = extract<47:40>(v5497)
  t388 = extract<39:32>(v5497)
  t389 = extract<31:24>(v5497)
  t390 = extract<23:16>(v5497)
  t391 = extract<15:8>(v5497)
  t392 = extract<63:56>(v6695)
  t393 = extract<55:48>(v6695)
  t394 = extract<47:40>(v6695)
  t395 = extract<39:32>(v6695)
  t396 = extract<31:24>(v6695)
  t397 = extract<23:16>(v6695)
  t398 = extract<15:8>(v6695)
  t399 = extract<63:56>(v7507)
  t400 = extract<55:48>(v7507)
  t401 = extract<47:40>(v7507)
  t402 = extract<39:32>(v7507)
  t403 = extract<31:24>(v7507)
  t404 = extract<23:16>(v7507)
  t405 = extract<15:8>(v7507)
  t406 = extract<63:56>(v7656)
  t407 = extract<55:48>(v7656)
  t408 = extract<47:40>(v7656)
  t409 = extract<39:32>(v7656)
  t410 = extract<31:24>(v7656)
  t411 = extract<23:16>(v7656)
  t412 = extract<15:8>(v7656)
  t413 = (extract<31:0>(v7780) ^ extract<31:0>(v7802))
  t414 = (0xa73b4ca7 * v7815)
  t415 = (extract<31:0>(v7839) ^ extract<31:0>(v7861))
  t416 = (0x9728b4d7 * v7868)
  t417 = (v7876 ^ v7823)
  t418 = extract<31:0>(v7896)
  t419 = extract<63:56>(v9022)
  t420 = extract<55:48>(v9022)
  t421 = extract<47:40>(v9022)
  t422 = extract<39:32>(v9022)
  t423 = extract<31:24>(v9022)
  t424 = extract<23:16>(v9022)
  t425 = extract<15:8>(v9022)
  t426 = extract<63:56>(v9114)
  t427 = extract<55:48>(v9114)
  t428 = extract<47:40>(v9114)
  t429 = extract<39:32>(v9114)
  t430 = extract<31:24>(v9114)
  t431 = extract<23:16>(v9114)
  t432 = extract<15:8>(v9114)
  t433 = extract<63:56>(v9179)
  t434 = extract<55:48>(v9179)
  t435 = extract<47:40>(v9179)
  t436 = extract<39:32>(v9179)
  t437 = extract<31:24>(v9179)
  t438 = extract<23:16>(v9179)
  t439 = extract<15:8>(v9179)
  t440 = extract<63:56>(v9205)
  t441 = extract<55:48>(v9205)
  t442 = extract<47:40>(v9205)
  t443 = extract<39:32>(v9205)
  t444 = extract<31:24>(v9205)
  t445 = extract<23:16>(v9205)
  t446 = extract<15:8>(v9205)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18160f289: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c5a9bc: mov rbp, rsp
    rbp = v2770;

    // 0x180c5a9c6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c5a9d1: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c5a9dd: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c5a9e6: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180c5a9ee: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180c5aa2d: mov r8, rsi
    r8 = v2891;

    // 0x180c5aa37: mov rdx, rcx
    rdx = v2895;

    // 0x180c5aa3a: mov rbx, rcx
    rbx = v2895;

    // 0x180c5aa40: mov rcx, rdx
    rcx = v2901;

    // 0x180c5aa43: mov r9, rdx
    r9 = v2901;

    // 0x180c5aa56: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c5aa66: add rax, rdx
    rax = v2948;

    // 0x180c5aa69: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180c5aa7e: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180c5aa8d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180c5aa9c: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c5aaab: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c5aab7: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c5ab13: mov rcx, r9
    rcx = v2911;

    // 0x180c5ab31: add rax, rdx
    rax = v3153;

    // 0x180c5ab4f: mov rcx, r9
    rcx = v2911;

    // 0x180c5ab6d: add rax, rdx
    rax = v3234;

    // 0x180c5abae: mov rdx, rcx
    rdx = v3310;

    // 0x180c5abf7: imul r14, rsi
    r14 = t1;

    // 0x180c5abfb: lea eax, [r8 + r14]
    rax = t2;

    // 0x180c5abff: and eax, r11d
    rax = t3;

    // 0x180c5ac02: lea r9d, [r8 + r14]
    r9 = t4;

    // 0x180c5ac06: add r9d, 0x10
    r9 = t5;

    // 0x180c5ac0a: and r9d, r11d
    r9 = t6;

    // 0x180c5ac0d: mov rsi, r8
    rsi = v3375;

    // 0x180c5ac1a: mov rdx, r14
    rdx = v3390;

    // 0x180c5ac1d: shr rdx, 0x15
    rdx = t7;

    // 0x180c5ac29: seta bl
    rbx = t8;

    // 0x180c5ac2c: lea ecx, [rbx + rdx]
    rcx = t9;

    // 0x180c5ac2f: lea edx, [rcx + rsi]
    rdx = t9;

    // 0x180c5ac32: and edx, r11d
    rdx = t10;

    // 0x180c5ac38: adc esi, ecx
    rsi = t11;

    // 0x180c5ac3a: mov edi, esi
    rdi = t11;

    // 0x180c5ac3c: shl rsi, 0x15
    rsi = t12;

    // 0x180c5ac40: or r9, rsi
    r9 = t13;

    // 0x180c5ac43: and edi, r11d
    rdi = t14;

    // 0x180c5ac46: mov r10, r8
    r10 = v3375;

    // 0x180c5ac5a: mov r12, r14
    r12 = v3390;

    // 0x180c5ac5d: shr r12, 0x2a
    r12 = t15;

    // 0x180c5ac61: add r10d, r12d
    r10 = t16;

    // 0x180c5ac6a: seta r15b
    r15 = t17;

    // 0x180c5ac77: sete r13b
    r13 = t18;

    // 0x180c5ac7b: mov ecx, r13d
    rcx = t19;

    // 0x180c5ac7e: and ecx, ebx
    rcx = t20;

    // 0x180c5ac80: or ecx, r15d
    rcx = t21;

    // 0x180c5ac83: lea eax, [rcx + r10]
    rax = t22;

    // 0x180c5ac87: and eax, r11d
    rax = t23;

    // 0x180c5ac8c: adc r10d, ecx
    r10 = t24;

    // 0x180c5ac8f: mov edx, r10d
    rdx = t24;

    // 0x180c5ac92: shl r10, 0x2a
    r10 = t25;

    // 0x180c5aca0: and r9, rdi
    r9 = t26;

    // 0x180c5aca3: or r9, r10
    r9 = t27;

    // 0x180c5aca6: and edx, r11d
    rdx = t28;

    // 0x180c5acad: mov r10, r14
    r10 = v3390;

    // 0x180c5acb0: shr r10, 0x3f
    r10 = t29;

    // 0x180c5acb4: xor r8d, r10d
    r8 = t30;

    // 0x180c5acb9: seta dl
    rdx = t31;

    // 0x180c5acbc: xor dl, r8b
    rdx = t32;

    // 0x180c5acc1: seta al
    rax = t33;

    // 0x180c5acc4: and r13b, bl
    r13 = t34;

    // 0x180c5acc7: or r15b, r13b
    r15 = t35;

    // 0x180c5acca: add ecx, r12d
    rcx = t36;

    // 0x180c5acd3: sete cl
    rcx = t37;

    // 0x180c5acd6: and cl, r15b
    rcx = t38;

    // 0x180c5acd9: or cl, al
    rcx = t39;

    // 0x180c5acdb: xor cl, dl
    rcx = t40;

    // 0x180c5acdd: movzx eax, cl
    rax = t41;

    // 0x180c5ace0: shl rax, 0x3f
    rax = t42;

    // 0x180c5ace4: btr r9, 0x3f
    r9 = t43;

    // 0x180c5acf0: sub r9, rdx
    r9 = t44;

    // 0x180c5acf3: add r9, rax
    r9 = t45;

    // 0x180c5ad15: mov rax, qword ptr [rbp - 8]
    rax = v3310;

    // 0x180c5ad3c: lea edx, [r8 + r14]
    rdx = t46;

    // 0x180c5ad40: and edx, edi
    rdx = t47;

    // 0x180c5ad42: lea r9d, [r8 + r14]
    r9 = t48;

    // 0x180c5ad46: add r9d, 0x10
    r9 = t49;

    // 0x180c5ad4a: and r9d, edi
    r9 = t50;

    // 0x180c5ad4d: mov rbx, r8
    rbx = v3880;

    // 0x180c5ad62: seta r13b
    r13 = t51;

    // 0x180c5ad66: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3445;

    // 0x180c5ad6a: add ecx, r13d
    rcx = t52;

    // 0x180c5ad6d: add ebx, ecx
    rbx = t52;

    // 0x180c5ad6f: mov r11, rcx
    r11 = v3975;

    // 0x180c5ad72: mov r14d, ebx
    r14 = t52;

    // 0x180c5ad75: and r14d, esi
    r14 = t53;

    // 0x180c5ad7f: setb r15b
    r15 = t54;

    // 0x180c5ad83: add ebx, r15d
    rbx = t55;

    // 0x180c5ad86: mov rcx, rbx
    rcx = v4021;

    // 0x180c5ad89: shl rcx, 0x15
    rcx = t56;

    // 0x180c5ad8d: or r9, rcx
    r9 = t57;

    // 0x180c5ad90: mov rdi, r8
    rdi = v3880;

    // 0x180c5ada0: seta cl
    rcx = t58;

    // 0x180c5adac: sete al
    rax = t59;

    // 0x180c5adaf: mov r11d, eax
    r11 = t60;

    // 0x180c5adb2: and r11d, r13d
    r11 = t61;

    // 0x180c5adb5: or r11d, ecx
    r11 = t62;

    // 0x180c5adb8: add r11d, r12d
    r11 = t63;

    // 0x180c5adbb: add edi, r11d
    rdi = t63;

    // 0x180c5adbe: mov r14d, edi
    r14 = t63;

    // 0x180c5adc1: and r14d, esi
    r14 = t64;

    // 0x180c5adcd: sete r12b
    r12 = t65;

    // 0x180c5add1: and r12d, r15d
    r12 = t66;

    // 0x180c5add4: add r12d, edi
    r12 = t67;

    // 0x180c5add7: or ebx, r12d
    rbx = t68;

    // 0x180c5adda: shl r12, 0x2a
    r12 = t69;

    // 0x180c5ade8: and r9, rdi
    r9 = t70;

    // 0x180c5adeb: or r9, r12
    r9 = t71;

    // 0x180c5adf2: xor r8d, r10d
    r8 = t72;

    // 0x180c5adf8: seta dl
    rdx = t73;

    // 0x180c5adfb: and al, r13b
    rax = t74;

    // 0x180c5adfe: or cl, al
    rcx = t75;

    // 0x180c5ae07: sete al
    rax = t76;

    // 0x180c5ae0a: and al, cl
    rax = t77;

    // 0x180c5ae0c: or al, dl
    rax = t78;

    // 0x180c5ae0e: xor al, r8b
    rax = t79;

    // 0x180c5ae17: sete cl
    rcx = t80;

    // 0x180c5ae1a: and r15b, cl
    r15 = t81;

    // 0x180c5ae1d: xor r15b, al
    r15 = t82;

    // 0x180c5ae20: movzx eax, r15b
    rax = t83;

    // 0x180c5ae24: shl rax, 0x3f
    rax = t84;

    // 0x180c5ae28: btr r9, 0x3f
    r9 = t85;

    // 0x180c5ae34: sub r9, rcx
    r9 = t86;

    // 0x180c5ae37: add r9, rax
    r9 = t87;

    // 0x180c5ae44: mov r10, qword ptr [rbp - 0x38]
    r10 = v3018;

    // 0x180c5ae53: mov r8, qword ptr [rbp - 0x18]
    r8 = v3863;

    // 0x180c5aea1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2833;

    // 0x180c5aea8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2931;

    // 0x180c5aed8: add rdx, rax
    rdx = v4489;

    // 0x180c5aefc: mov rcx, rdi
    rcx = v4496;

    // 0x180c5aeff: mov r12, rdi
    r12 = v4496;

    // 0x180c5af1f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3390;

    // 0x180c5af23: mov rax, rsi
    rax = v4619;

    // 0x180c5af26: xor rax, rdx
    rax = t88;

    // 0x180c5af29: imul rax, rdx
    rax = t89;

    // 0x180c5af2d: mov rcx, rax
    rcx = v4630;

    // 0x180c5af30: shr rcx, 0x3c
    rcx = t90;

    // 0x180c5af34: mov r11, rax
    r11 = v4630;

    // 0x180c5af37: shr r11, 0x20
    r11 = t91;

    // 0x180c5af3b: shr r11, cl
    r11 = t92;

    // 0x180c5af3e: xor r11, rax
    r11 = t93;

    // 0x180c5af4b: mov r14, rsi
    r14 = v4619;

    // 0x180c5af4e: xor r14, rdi
    r14 = t94;

    // 0x180c5af51: imul r14, rdi
    r14 = t95;

    // 0x180c5af55: mov rcx, r14
    rcx = v4677;

    // 0x180c5af58: shr rcx, 0x3c
    rcx = t96;

    // 0x180c5af5c: mov r10, r14
    r10 = v4677;

    // 0x180c5af5f: shr r10, 0x20
    r10 = t97;

    // 0x180c5af63: shr r10, cl
    r10 = t98;

    // 0x180c5af66: imul r11, rdx
    r11 = t99;

    // 0x180c5af6a: xor r10, r14
    r10 = t100;

    // 0x180c5af6d: imul r10, rdi
    r10 = t101;

    // 0x180c5af71: xor r11, r10
    r11 = t102;

    // 0x180c5af7e: mov rdi, rsi
    rdi = v4619;

    // 0x180c5af81: mov rax, rsi
    rax = v4619;

    // 0x180c5af84: xor rdi, rdx
    rdi = t103;

    // 0x180c5af87: imul rdi, rdx
    rdi = t104;

    // 0x180c5af8b: mov rcx, rdi
    rcx = v4741;

    // 0x180c5af8e: shr rcx, 0x3c
    rcx = t105;

    // 0x180c5af92: mov r14, rdi
    r14 = v4741;

    // 0x180c5af95: shr r14, 0x20
    r14 = t106;

    // 0x180c5af99: shr r14, cl
    r14 = t107;

    // 0x180c5afa6: xor rcx, r11
    rcx = t108;

    // 0x180c5afa9: xor r14, rdi
    r14 = t109;

    // 0x180c5afac: imul r14, rdx
    r14 = t110;

    // 0x180c5afb0: xor r14, r10
    r14 = t111;

    // 0x180c5afc4: xor rdi, r14
    rdi = t112;

    // 0x180c5afc7: mov rdx, r12
    rdx = v4589;

    // 0x180c5afca: mov r12, qword ptr [rbp - 0x68]
    r12 = v3085;

    // 0x180c5afce: sub rdx, r12
    rdx = v4817;

    // 0x180c5afe0: mov rdx, r15
    rdx = v4585;

    // 0x180c5afe3: sub rdx, r12
    rdx = v4852;

    // 0x180c5afe8: or rdi, rcx
    rdi = t113;

    // 0x180c5afeb: sete sil
    rsi = t114;

    // 0x180c5afff: mov r11, rax
    r11 = v4732;

    // 0x180c5b002: xor r11, rdi
    r11 = t115;

    // 0x180c5b005: imul r11, rdi
    r11 = t116;

    // 0x180c5b009: mov rcx, r11
    rcx = v4896;

    // 0x180c5b00c: shr rcx, 0x3c
    rcx = t117;

    // 0x180c5b010: mov r14, r11
    r14 = v4896;

    // 0x180c5b013: shr r14, 0x20
    r14 = t118;

    // 0x180c5b017: shr r14, cl
    r14 = t119;

    // 0x180c5b025: xor r14, r11
    r14 = t120;

    // 0x180c5b028: imul r14, rdi
    r14 = t121;

    // 0x180c5b02c: xor r14, r10
    r14 = t122;

    // 0x180c5b041: sete cl
    rcx = t123;

    // 0x180c5b04a: mov r10d, esi
    r10 = t124;

    // 0x180c5b04d: and r10d, ecx
    r10 = t125;

    // 0x180c5b050: imul r13, r10
    r13 = t126;

    // 0x180c5b054: add r13, rdx
    r13 = t127;

    // 0x180c5b057: sub r13, r8
    r13 = v4985;

    // 0x180c5b05e: mov rbx, qword ptr [rbp - 8]
    rbx = v3310;

    // 0x180c5b075: mov rax, qword ptr [rbp - 0x10]
    rax = v2833;

    // 0x180c5b07c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2831;

    // 0x180c5b0b0: mov r15, qword ptr [rbp - 0x58]
    r15 = v4536;

    // 0x180c5b0b8: add rdi, rdx
    rdi = v5069;

    // 0x180c5b0bb: mov r12, qword ptr [rbp - 0x20]
    r12 = v2893;

    // 0x180c5b0c3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2911;

    // 0x180c5b0ca: sub rcx, rdi
    rcx = v5099;

    // 0x180c5b0dd: add r8, rdi
    r8 = v5125;

    // 0x180c5b0e0: mov rsi, r8
    rsi = v5133;

    // 0x180c5b0ed: mov r8, r11
    r8 = v5009;

    // 0x180c5b0f0: xor r8, rdi
    r8 = v5143;

    // 0x180c5b0f7: mov rcx, r8
    rcx = v5154;

    // 0x180c5b0fe: mov r9, r8
    r9 = v5154;

    // 0x180c5b10c: add rsi, rdx
    rsi = v5141;

    // 0x180c5b127: mov rdi, r11
    rdi = v5009;

    // 0x180c5b12a: mov rsi, r11
    rsi = v5009;

    // 0x180c5b12d: xor rdi, rdx
    rdi = v5217;

    // 0x180c5b134: mov rcx, rdi
    rcx = v5230;

    // 0x180c5b13b: mov r8, rdi
    r8 = v5230;

    // 0x180c5b159: mov rbx, rsi
    rbx = v5221;

    // 0x180c5b15c: xor rbx, r11
    rbx = v5277;

    // 0x180c5b163: mov rcx, rbx
    rcx = v5288;

    // 0x180c5b16a: mov rdx, rbx
    rdx = v5288;

    // 0x180c5b195: mov r11, rsi
    r11 = v5221;

    // 0x180c5b198: mov r14, rsi
    r14 = v5221;

    // 0x180c5b19f: xor r11, r9
    r11 = v5345;

    // 0x180c5b1a6: mov rcx, r11
    rcx = v5369;

    // 0x180c5b1ad: mov rbx, r11
    rbx = v5369;

    // 0x180c5b201: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3031;

    // 0x180c5b205: sub rsi, rdx
    rsi = t128;

    // 0x180c5b208: add rsi, r11
    rsi = t129;

    // 0x180c5b20f: add rsi, rdx
    rsi = v5475;

    // 0x180c5b22b: mov r11, r14
    r11 = v5349;

    // 0x180c5b22e: xor r11, r9
    r11 = v5532;

    // 0x180c5b235: mov rcx, r11
    rcx = v5543;

    // 0x180c5b23c: mov rbx, r11
    rbx = v5543;

    // 0x180c5b267: mov rsi, rcx
    rsi = v5604;

    // 0x180c5b27b: mov r13, qword ptr [rbp - 0x38]
    r13 = v3018;

    // 0x180c5b27f: mov r9, r13
    r9 = v5626;

    // 0x180c5b282: xor r9, r8
    r9 = v5624;

    // 0x180c5b289: mov rcx, r9
    rcx = v5637;

    // 0x180c5b290: mov rdx, r9
    rdx = v5637;

    // 0x180c5b2a7: mov r11, r13
    r11 = v5626;

    // 0x180c5b2aa: xor r11, r9
    r11 = v5673;

    // 0x180c5b2b1: mov rcx, r11
    rcx = v5684;

    // 0x180c5b2b8: mov rbx, r11
    rbx = v5684;

    // 0x180c5b2d1: mov rsi, r12
    rsi = v5091;

    // 0x180c5b2e2: sub r9, rdi
    r9 = v5743;

    // 0x180c5b316: mov r11, r13
    r11 = v5626;

    // 0x180c5b319: xor r11, rdx
    r11 = v5806;

    // 0x180c5b320: mov rcx, r11
    rcx = v5817;

    // 0x180c5b327: mov r14, r11
    r14 = v5817;

    // 0x180c5b365: mov r8, r13
    r8 = v5626;

    // 0x180c5b368: xor r8, rdx
    r8 = v5902;

    // 0x180c5b36f: mov rcx, r8
    rcx = v5913;

    // 0x180c5b376: mov r14, r8
    r14 = v5913;

    // 0x180c5b38a: mov r8, r12
    r8 = v5091;

    // 0x180c5b3af: mov r12, rdx
    r12 = v6006;

    // 0x180c5b3bc: mov r14, r13
    r14 = v5626;

    // 0x180c5b3bf: xor r14, rdx
    r14 = v6010;

    // 0x180c5b3c6: mov rcx, r14
    rcx = v6021;

    // 0x180c5b3cd: mov rsi, r14
    rsi = v6021;

    // 0x180c5b3f6: add r9, rdi
    r9 = v5728;

    // 0x180c5b3f9: mov rcx, rsi
    rcx = v6081;

    // 0x180c5b3fc: sub rcx, r9
    rcx = v6107;

    // 0x180c5b410: add rdi, r9
    rdi = v6099;

    // 0x180c5b413: mov rcx, r8
    rcx = v5960;

    // 0x180c5b427: sub r8, rdi
    r8 = v6150;

    // 0x180c5b43c: sub r14, rdi
    r14 = v6175;

    // 0x180c5b43f: sub r14, r8
    r14 = v6177;

    // 0x180c5b44c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3863;

    // 0x180c5b450: mov r11, rsi
    r11 = v6195;

    // 0x180c5b453: xor r11, rdx
    r11 = v6193;

    // 0x180c5b45a: mov rcx, r11
    rcx = v6206;

    // 0x180c5b461: mov r9, r11
    r9 = v6206;

    // 0x180c5b478: mov r15, rsi
    r15 = v6195;

    // 0x180c5b47b: xor r15, rbx
    r15 = v6242;

    // 0x180c5b482: mov rcx, r15
    rcx = v6253;

    // 0x180c5b489: mov r11, r15
    r11 = v6253;

    // 0x180c5b4ab: mov rbx, rsi
    rbx = v6195;

    // 0x180c5b4ae: xor rbx, rdx
    rbx = v6304;

    // 0x180c5b4b5: mov rcx, rbx
    rcx = v6315;

    // 0x180c5b4bc: mov r15, rbx
    r15 = v6315;

    // 0x180c5b4f7: xor rsi, r11
    rsi = v6387;

    // 0x180c5b4fe: mov rcx, rsi
    rcx = v6396;

    // 0x180c5b505: mov rbx, rsi
    rbx = v6396;

    // 0x180c5b526: mov r15, rax
    r15 = v5013;

    // 0x180c5b52c: mov rsi, qword ptr [rbp - 8]
    rsi = v3310;

    // 0x180c5b53b: mov r11, r9
    r11 = v6465;

    // 0x180c5b560: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3390;

    // 0x180c5b564: xor rsi, rdx
    rsi = t130;

    // 0x180c5b567: imul rsi, rdx
    rsi = t131;

    // 0x180c5b56b: mov rcx, rsi
    rcx = v6527;

    // 0x180c5b56e: shr rcx, 0x3c
    rcx = t132;

    // 0x180c5b572: mov r9, rsi
    r9 = v6527;

    // 0x180c5b575: shr r9, 0x20
    r9 = t133;

    // 0x180c5b579: shr r9, cl
    r9 = t134;

    // 0x180c5b57c: xor r9, rsi
    r9 = t135;

    // 0x180c5b57f: imul r9, rdx
    r9 = t136;

    // 0x180c5b583: xor r9, qword ptr [rbp - 0x88]
    r9 = t137;

    // 0x180c5b58a: sub r9, rdi
    r9 = v6567;

    // 0x180c5b58d: sub r9, r8
    r9 = v6574;

    // 0x180c5b590: sub r9, r14
    r9 = v6582;

    // 0x180c5b59d: add rax, r9
    rax = t138;

    // 0x180c5b5a0: add rdi, qword ptr [rbp - 0xd0]
    rdi = v2792;

    // 0x180c5b5a7: add rdi, r8
    rdi = v6608;

    // 0x180c5b5aa: add rdi, r14
    rdi = v6616;

    // 0x180c5b5b4: add rdi, rax
    rdi = v6624;

    // 0x180c5b5cb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2805;

    // 0x180c5b5d2: sub rax, rcx
    rax = t139;

    // 0x180c5b5df: add rdx, rax
    rdx = t140;

    // 0x180c5b5e6: add rdx, rcx
    rdx = v6671;

    // 0x180c5b5fd: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2818;

    // 0x180c5b601: sub rdx, rax
    rdx = t141;

    // 0x180c5b60e: add rcx, rdx
    rcx = t142;

    // 0x180c5b611: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5604;

    // 0x180c5b618: mov rdx, rbx
    rdx = v6743;

    // 0x180c5b62c: add rax, rdx
    rax = v6716;

    // 0x180c5b644: sub rcx, rsi
    rcx = v6735;

    // 0x180c5b647: sub rcx, rdx
    rcx = v6790;

    // 0x180c5b64a: mov rdi, r11
    rdi = v6471;

    // 0x180c5b64d: or rdi, r12
    rdi = v6148;

    // 0x180c5b650: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2861;

    // 0x180c5b654: or rdx, rdi
    rdx = v6815;

    // 0x180c5b65b: mov r9, rdi
    r9 = v6808;

    // 0x180c5b65e: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6052;

    // 0x180c5b665: or r9, r13
    r9 = v6837;

    // 0x180c5b679: mov rdx, rdi
    rdx = v6852;

    // 0x180c5b67f: sub rdx, rsi
    rdx = v6861;

    // 0x180c5b682: sub rdx, rcx
    rdx = v6869;

    // 0x180c5b692: add rsi, rax
    rsi = v6760;

    // 0x180c5b695: add rsi, rcx
    rsi = v6895;

    // 0x180c5b6a9: add rax, r11
    rax = v6913;

    // 0x180c5b6c7: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2964;

    // 0x180c5b6ce: mov r8, qword ptr [rbp - 0x68]
    r8 = v3085;

    // 0x180c5b6d2: sub rsi, r8
    rsi = v6961;

    // 0x180c5b6d5: mov rcx, rbx
    rcx = v6743;

    // 0x180c5b6dc: sub rax, rcx
    rax = v6953;

    // 0x180c5b6ec: add r8, rcx
    r8 = v6975;

    // 0x180c5b6ef: mov r12, qword ptr [rbp - 0x30]
    r12 = v5753;

    // 0x180c5b6f7: add rcx, rdx
    rcx = v7007;

    // 0x180c5b6fa: sub rsi, rcx
    rsi = v6965;

    // 0x180c5b6fd: or r13, qword ptr [rbp - 0x20]
    r13 = v6148;

    // 0x180c5b701: mov rcx, rsi
    rcx = v7019;

    // 0x180c5b708: sub rsi, rcx
    rsi = v7019;

    // 0x180c5b70b: mov r11, rsi
    r11 = v7040;

    // 0x180c5b718: add rsi, r11
    rsi = t143;

    // 0x180c5b71b: mov rax, qword ptr [rbp - 0x40]
    rax = v5221;

    // 0x180c5b71f: sub rax, r8
    rax = v7060;

    // 0x180c5b726: sub rax, rdx
    rax = v7062;

    // 0x180c5b729: add r11, rcx
    r11 = v7036;

    // 0x180c5b72c: sub rax, rcx
    rax = v7072;

    // 0x180c5b734: add r11, rsi
    r11 = v7096;

    // 0x180c5b737: sub rax, rsi
    rax = v7088;

    // 0x180c5b73e: add rax, r11
    rax = v7100;

    // 0x180c5b752: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2979;

    // 0x180c5b759: sub rcx, rdx
    rcx = t144;

    // 0x180c5b766: add rsi, rcx
    rsi = t145;

    // 0x180c5b769: mov rcx, rbx
    rcx = v6743;

    // 0x180c5b76c: mov r8, rbx
    r8 = v6743;

    // 0x180c5b780: add rdx, rcx
    rdx = v7141;

    // 0x180c5b797: sub rsi, rbx
    rsi = v7160;

    // 0x180c5b79a: sub rsi, rcx
    rsi = v7215;

    // 0x180c5b7b7: mov r14, qword ptr [rbp - 0x70]
    r14 = v2831;

    // 0x180c5b7c8: sub r14, rbx
    r14 = v7267;

    // 0x180c5b7cb: sub r14, rsi
    r14 = v7279;

    // 0x180c5b7db: add rbx, rdx
    rbx = v7185;

    // 0x180c5b7de: add rbx, rsi
    rbx = v7305;

    // 0x180c5b7f2: add rax, r11
    rax = v7323;

    // 0x180c5b806: mov r11, qword ptr [rbp - 0x80]
    r11 = v2931;

    // 0x180c5b810: mov r14, qword ptr [rbp - 0x98]
    r14 = v2992;

    // 0x180c5b817: sub r14, rcx
    r14 = t146;

    // 0x180c5b824: add r14, r15
    r14 = t147;

    // 0x180c5b827: mov rdx, r8
    rdx = v7170;

    // 0x180c5b82a: mov rsi, r8
    rsi = v7170;

    // 0x180c5b831: sub r11, rdx
    r11 = v7373;

    // 0x180c5b845: mov rax, r12
    rax = v7005;

    // 0x180c5b848: sub r14, rdx
    r14 = v7393;

    // 0x180c5b84b: sub r14, rbx
    r14 = v7433;

    // 0x180c5b852: mov r8, qword ptr [rbp - 0x100]
    r8 = v5880;

    // 0x180c5b860: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5993;

    // 0x180c5b86b: or r9, r8
    r9 = v7464;

    // 0x180c5b86e: mov r11, r10
    r11 = v6632;

    // 0x180c5b871: or r9, r10
    r9 = v7471;

    // 0x180c5b874: mov r8, r9
    r8 = v7480;

    // 0x180c5b881: imul r9, r8
    r9 = v7489;

    // 0x180c5b892: mov r8, qword ptr [rbp - 0x60]
    r8 = v3031;

    // 0x180c5b896: imul r10, r8
    r10 = v7505;

    // 0x180c5b8a1: sub r8, rcx
    r8 = t148;

    // 0x180c5b8a4: sub r8, rdx
    r8 = v7522;

    // 0x180c5b8a7: sub r8, rbx
    r8 = v7530;

    // 0x180c5b8aa: sub r8, r14
    r8 = v7538;

    // 0x180c5b8ad: add r8, r15
    r8 = t149;

    // 0x180c5b8b0: add rdx, rcx
    rdx = v7251;

    // 0x180c5b8b3: add rdx, rbx
    rdx = v7562;

    // 0x180c5b8b6: add rdx, r14
    rdx = v7570;

    // 0x180c5b8ca: add rcx, r8
    rcx = v7588;

    // 0x180c5b8d1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3005;

    // 0x180c5b8d8: sub rdi, rcx
    rdi = t150;

    // 0x180c5b8e5: add rdx, rdi
    rdx = t151;

    // 0x180c5b8ec: mov r15, r11
    r15 = v7478;

    // 0x180c5b8f6: add rdx, rcx
    rdx = v7619;

    // 0x180c5b900: mov r11, qword ptr [rbp - 0x38]
    r11 = v3018;

    // 0x180c5b904: mov r12, qword ptr [rbp - 0x40]
    r12 = v5221;

    // 0x180c5b908: sub r11, r12
    r11 = v7675;

    // 0x180c5b90b: mov rcx, rsi
    rcx = v7403;

    // 0x180c5b916: mov r14, qword ptr [rbp - 0x48]
    r14 = v5456;

    // 0x180c5b91a: sub r14, rsi
    r14 = v7695;

    // 0x180c5b928: add rcx, r14
    rcx = v7713;

    // 0x180c5b92b: sub r11, rcx
    r11 = v7679;

    // 0x180c5b932: mov r13, qword ptr [rbp - 0x10]
    r13 = v2833;

    // 0x180c5b93f: mov r10, qword ptr [rbp - 0x120]
    r10 = v4334;

    // 0x180c5b955: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3390;

    // 0x180c5b959: mov r8, rbx
    r8 = v7769;

    // 0x180c5b95c: xor r8, rdi
    r8 = t152;

    // 0x180c5b95f: imul r8, rdi
    r8 = t153;

    // 0x180c5b963: mov rcx, r8
    rcx = v7780;

    // 0x180c5b966: shr rcx, 0x3c
    rcx = t154;

    // 0x180c5b96a: mov r9, r8
    r9 = v7780;

    // 0x180c5b96d: shr r9, 0x20
    r9 = t155;

    // 0x180c5b971: shr r9, cl
    r9 = t156;

    // 0x180c5b982: xor r8d, r9d
    r8 = t157;

    // 0x180c5b985: imul edi, r8d
    rdi = t158;

    // 0x180c5b993: mov r9, rbx
    r9 = v7769;

    // 0x180c5b996: xor r9, rax
    r9 = t159;

    // 0x180c5b999: imul r9, rax
    r9 = t160;

    // 0x180c5b99d: mov rcx, r9
    rcx = v7839;

    // 0x180c5b9a0: shr rcx, 0x3c
    rcx = t161;

    // 0x180c5b9a4: mov r8, r9
    r8 = v7839;

    // 0x180c5b9a7: shr r8, 0x20
    r8 = t162;

    // 0x180c5b9ab: shr r8, cl
    r8 = t163;

    // 0x180c5b9ae: xor r9d, r8d
    r9 = t164;

    // 0x180c5b9b1: imul eax, r9d
    rax = t165;

    // 0x180c5b9b5: xor eax, edi
    rax = t166;

    // 0x180c5b9b7: xor al, 0x8a
    rax = t167;

    // 0x180c5b9b9: add al, 0x91
    rax = t168;

    // 0x180c5b9bb: mov ecx, eax
    rcx = t169;

    // 0x180c5b9bd: mov rdi, r10
    rdi = v7756;

    // 0x180c5b9c2: sub rdx, rsi
    rdx = v7811;

    // 0x180c5b9c5: mov rax, r14
    rax = v7713;

    // 0x180c5b9c8: sub rdx, r14
    rdx = v7916;

    // 0x180c5b9cb: sub rdi, rsi
    rdi = v7909;

    // 0x180c5b9ce: sub rdi, r14
    rdi = v7934;

    // 0x180c5b9d1: add rax, rsi
    rax = v7693;

    // 0x180c5b9d4: sub rdx, r11
    rdx = v7926;

    // 0x180c5b9d7: sub rdi, r11
    rdi = v7942;

    // 0x180c5b9da: add rax, r11
    rax = v7733;

    // 0x180c5b9e2: sub rdi, rdx
    rdi = v7966;

    // 0x180c5b9e5: add rax, rdx
    rax = v7982;

    // 0x180c5b9ec: add rax, rdi
    rax = v8002;

    // 0x180c5b9f3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4536;

    // 0x180c5b9f9: mov rax, qword ptr [rbp - 0x78]
    rax = v2861;

    // 0x180c5ba05: mov rcx, r13
    rcx = v7737;

    // 0x180c5ba0b: mov rsi, qword ptr [rbp - 8]
    rsi = v3310;

    // 0x180c5ba11: or rcx, rax
    rcx = v8040;

    // 0x180c5ba14: mov edx, dword ptr [rbp - 0xb0]
    rdx = t170;

    // 0x180c5ba1a: and dl, sil
    rdx = t171;

    // 0x180c5ba1d: mov eax, dword ptr [rbp - 0xb4]
    rax = t172;

    // 0x180c5ba23: and al, dl
    rax = t173;

    // 0x180c5ba2e: or rax, rcx
    rax = v8062;

    // 0x180c5ba3b: imul rcx, rax
    rcx = v8105;

    // 0x180c5ba49: mul rdx
    rax = v8111;

    // 0x180c5ba4c: or rdx, rcx
    rdx = v8107;

    // 0x180c5ba69: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3057;

    // 0x180c5ba74: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3044;

    // 0x180c5ba86: add rdx, rsi
    rdx = v8153;

    // 0x180c5ba89: add rdx, rcx
    rdx = v8147;

    // 0x180c5ba95: mov rdx, r12
    rdx = v7677;

    // 0x180c5ba98: mov r8, r12
    r8 = v7677;

    // 0x180c5baac: mov r15, r12
    r15 = v8227;

    // 0x180c5babe: add r15, rax
    r15 = v8240;

    // 0x180c5bac8: mov rcx, r13
    rcx = v8263;

    // 0x180c5bacf: add rcx, r15
    rcx = v8255;

    // 0x180c5bb0c: mov r11, rsi
    r11 = v8293;

    // 0x180c5bba9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5221;

    // 0x180c5bbce: mov r9, rsi
    r9 = v8293;

    // 0x180c5bcbe: mov r11, qword ptr [rbp - 0x138]
    r11 = v5187;

    // 0x180c5bcc5: mov rbx, qword ptr [rbp - 0x130]
    rbx = v5497;

    // 0x180c5bce7: sete bl
    rbx = t174;

    // 0x180c5bcea: and bl, cl
    rbx = t175;

    // 0x180c5bcf9: mov rax, qword ptr [rbp - 0x88]
    rax = v6643;

    // 0x180c5bd08: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x180c5bd13: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6695;

    // 0x180c5bd1f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6925;

    // 0x180c5bd2b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7120;

    // 0x180c5bd34: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7335;

    // 0x180c5bd40: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7600;

    // 0x180c5bd4c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7656;

    // 0x180c5bd5b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8006;

    // 0x180c5bd67: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7507;

    // 0x180c5bd76: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8181;

    // 0x180c5bd82: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8157;

    // 0x180c5bda0: btr r10, 0x3f
    r10 = v8903;

    // 0x180c5bdb3: or rdx, qword ptr [rbp - 0x50]
    rdx = v6817;

    // 0x180c5bdb7: mov r9, qword ptr [rbp - 0xc8]
    r9 = v6052;

    // 0x180c5bdbe: or rdx, r9
    rdx = v9292;

    // 0x180c5bdcb: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3070;

    // 0x180c5bdd9: imul rdi, rdx
    rdi = v9316;

    // 0x180c5bde3: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v7478;

    // 0x180c5bdee: add rsi, rdi
    rsi = v9324;

    // 0x180c5be06: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6081;

    // 0x180c5be10: mov r10, qword ptr [rbp - 0x20]
    r10 = v6148;

    // 0x180c5be18: add rdx, rsi
    rdx = v9379;

    // 0x180c5be3c: mov r11, qword ptr [rbp - 0x18]
    r11 = v6465;

    // 0x180c5be44: add rdi, rsi
    rdi = v9423;

    // 0x180c5be59: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5604;

    // 0x180c5be7c: add rsi, rdi
    rsi = v9470;

    // 0x180c5be84: sub rdi, rsi
    rdi = v9466;

    // 0x180c5be91: add r8, rdi
    r8 = v9492;

    // 0x180c5be98: sub rdi, r8
    rdi = v9484;

    // 0x180c5bea5: add r9, rdi
    r9 = v9514;

    // 0x180c5beac: sub rdi, r9
    rdi = v9506;

    // 0x180c5beaf: add rcx, rdi
    rcx = v9095;

    // 0x180c5beb6: sub rdi, rcx
    rdi = v9528;

    // 0x180c5bec3: add r10, rdi
    r10 = v9556;

    // 0x180c5beca: add rdx, qword ptr [rbp - 0x80]
    rdx = v2931;

    // 0x180c5bece: add rdx, rsi
    rdx = v9570;

    // 0x180c5bed1: add rdx, r8
    rdx = v9578;

    // 0x180c5bed4: add rdx, r9
    rdx = v9586;

    // 0x180c5bed7: add rdx, rcx
    rdx = v9594;

    // 0x180c5beda: add rdx, r10
    rdx = v9602;

    // 0x180c5bef4: pop rbp
    rbp = v2057;

    // 0x1803cf145: mov rsp, r12
    rsp = v9101;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9114;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9127;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9140;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9153;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9166;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9179;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9192;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9205;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9358;

    // 0x1803cf155: call qword ptr [rax + 0x20]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee7f = t183;
    *(uint8_t*)0x7fff001fee7e = t184;
    *(uint8_t*)0x7fff001fee7d = t185;
    *(uint8_t*)0x7fff001fee7c = t186;
    *(uint8_t*)0x7fff001fee7b = t187;
    *(uint8_t*)0x7fff001fee7a = t188;
    *(uint8_t*)0x7fff001fee79 = t189;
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
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001feebf = t197;
    *(uint8_t*)0x7fff001feebe = t198;
    *(uint8_t*)0x7fff001feebd = t199;
    *(uint8_t*)0x7fff001feebc = t200;
    *(uint8_t*)0x7fff001feebb = t201;
    *(uint8_t*)0x7fff001feeba = t202;
    *(uint8_t*)0x7fff001feeb9 = t203;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t204;
    *(uint8_t*)0x7fff001feec6 = t205;
    *(uint8_t*)0x7fff001feec5 = t206;
    *(uint8_t*)0x7fff001feec4 = t207;
    *(uint8_t*)0x7fff001feec3 = t208;
    *(uint8_t*)0x7fff001feec2 = t209;
    *(uint8_t*)0x7fff001feec1 = t210;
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
    *(uint8_t*)0x7fff001feee7 = t211;
    *(uint8_t*)0x7fff001feee6 = t212;
    *(uint8_t*)0x7fff001feee5 = t213;
    *(uint8_t*)0x7fff001feee4 = t214;
    *(uint8_t*)0x7fff001feee3 = t215;
    *(uint8_t*)0x7fff001feee2 = t216;
    *(uint8_t*)0x7fff001feee1 = t217;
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
    *(uint8_t*)0x7fff001feeff = t218;
    *(uint8_t*)0x7fff001feefe = t219;
    *(uint8_t*)0x7fff001feefd = t220;
    *(uint8_t*)0x7fff001feefc = t221;
    *(uint8_t*)0x7fff001feefb = t222;
    *(uint8_t*)0x7fff001feefa = t223;
    *(uint8_t*)0x7fff001feef9 = t224;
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
    *(uint8_t*)0x7fff001fef0f = t225;
    *(uint8_t*)0x7fff001fef0e = t226;
    *(uint8_t*)0x7fff001fef0d = t227;
    *(uint8_t*)0x7fff001fef0c = t228;
    *(uint8_t*)0x7fff001fef0b = t229;
    *(uint8_t*)0x7fff001fef0a = t230;
    *(uint8_t*)0x7fff001fef09 = t231;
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
    *(uint8_t*)0x7fff001fef37 = t232;
    *(uint8_t*)0x7fff001fef36 = t233;
    *(uint8_t*)0x7fff001fef35 = t234;
    *(uint8_t*)0x7fff001fef34 = t235;
    *(uint8_t*)0x7fff001fef33 = t236;
    *(uint8_t*)0x7fff001fef32 = t237;
    *(uint8_t*)0x7fff001fef31 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef7f = t246;
    *(uint8_t*)0x7fff001fef7e = t247;
    *(uint8_t*)0x7fff001fef7d = t248;
    *(uint8_t*)0x7fff001fef7c = t249;
    *(uint8_t*)0x7fff001fef7b = t250;
    *(uint8_t*)0x7fff001fef7a = t251;
    *(uint8_t*)0x7fff001fef79 = t252;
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
    *(uint8_t*)0x7fff001fefbf = t253;
    *(uint8_t*)0x7fff001fefbe = t254;
    *(uint8_t*)0x7fff001fefbd = t255;
    *(uint8_t*)0x7fff001fefbc = t256;
    *(uint8_t*)0x7fff001fefbb = t257;
    *(uint8_t*)0x7fff001fefba = t258;
    *(uint8_t*)0x7fff001fefb9 = t259;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c1770: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18160f29a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18160f2ab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c5a9bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c5a9ca: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x9e;
    *(uint8_t*)0x7fff001fed66 = 0x4a;
    *(uint8_t*)0x7fff001fed65 = 0x66;
    *(uint8_t*)0x7fff001fed64 = 0xe4;
    *(uint8_t*)0x7fff001fed63 = 0x37;
    *(uint8_t*)0x7fff001fed62 = 0xc7;
    *(uint8_t*)0x7fff001fed61 = 0xea;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x180c5a9d6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t260;
    *(uint8_t*)0x7fff001feda6 = t261;
    *(uint8_t*)0x7fff001feda5 = t262;
    *(uint8_t*)0x7fff001feda4 = t263;
    *(uint8_t*)0x7fff001feda3 = t264;
    *(uint8_t*)0x7fff001feda2 = t265;
    *(uint8_t*)0x7fff001feda1 = t266;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x180c5a9e2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t267;
    *(uint8_t*)0x7fff001fede6 = t268;
    *(uint8_t*)0x7fff001fede5 = t269;
    *(uint8_t*)0x7fff001fede4 = t270;
    *(uint8_t*)0x7fff001fede3 = t271;
    *(uint8_t*)0x7fff001fede2 = t272;
    *(uint8_t*)0x7fff001fede1 = t273;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x180c5aa0f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf4926c7042f428e9;

    // 0x180c5aa16: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2861;

    // 0x180c5aa26: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf4926c7042f428ea;

    // 0x180c5aa5b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v2931;

    // 0x180c5aa6e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t274;
    *(uint8_t*)0x7fff001fecf6 = t275;
    *(uint8_t*)0x7fff001fecf5 = t276;
    *(uint8_t*)0x7fff001fecf4 = t277;
    *(uint8_t*)0x7fff001fecf3 = t278;
    *(uint8_t*)0x7fff001fecf2 = t279;
    *(uint8_t*)0x7fff001fecf1 = t280;
    *(uint64_t*)0x7fff001fecf0 = v2964;

    // 0x180c5aa86: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t281;
    *(uint8_t*)0x7fff001fecee = t282;
    *(uint8_t*)0x7fff001feced = t283;
    *(uint8_t*)0x7fff001fecec = t284;
    *(uint8_t*)0x7fff001feceb = t285;
    *(uint8_t*)0x7fff001fecea = t286;
    *(uint8_t*)0x7fff001fece9 = t287;
    *(uint64_t*)0x7fff001fece8 = v2979;

    // 0x180c5aa95: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t288;
    *(uint8_t*)0x7fff001fed9e = t289;
    *(uint8_t*)0x7fff001fed9d = t290;
    *(uint8_t*)0x7fff001fed9c = t291;
    *(uint8_t*)0x7fff001fed9b = t292;
    *(uint8_t*)0x7fff001fed9a = t293;
    *(uint8_t*)0x7fff001fed99 = t294;
    *(uint64_t*)0x7fff001fed98 = v2992;

    // 0x180c5aaa4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t295;
    *(uint8_t*)0x7fff001fed96 = t296;
    *(uint8_t*)0x7fff001fed95 = t297;
    *(uint8_t*)0x7fff001fed94 = t298;
    *(uint8_t*)0x7fff001fed93 = t299;
    *(uint8_t*)0x7fff001fed92 = t300;
    *(uint8_t*)0x7fff001fed91 = t301;
    *(uint64_t*)0x7fff001fed90 = v3005;

    // 0x180c5aab3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3018;

    // 0x180c5aabf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t302;
    *(uint8_t*)0x7fff001fedd6 = t303;
    *(uint8_t*)0x7fff001fedd5 = t304;
    *(uint8_t*)0x7fff001fedd4 = t305;
    *(uint8_t*)0x7fff001fedd3 = t306;
    *(uint8_t*)0x7fff001fedd2 = t307;
    *(uint8_t*)0x7fff001fedd1 = t308;
    *(uint64_t*)0x7fff001fedd0 = v3031;

    // 0x180c5aacb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3044;

    // 0x180c5aada: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3057;

    // 0x180c5aae9: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3070;

    // 0x180c5aafe: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3085;

    // 0x180c5ab0f: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2911;

    // 0x180c5ab26: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2893;

    // 0x180c5ab3e: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x180c5ab66: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x180c5ab7a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x36;
    *(uint8_t*)0x7fff001fee26 = 0xc7;
    *(uint8_t*)0x7fff001fee25 = 0x3b;
    *(uint8_t*)0x7fff001fee24 = 0x5f;
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x180c5ab98: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v3272;

    // 0x180c5aba8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x706b99b259c27f4e;

    // 0x180c5abb1: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3310;

    // 0x180c5abb8: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3325;

    // 0x180c5abfb: lea eax, [r8 + r14]
    *(bytes<0>*)<sym> = t309;

    // 0x180c5abff: and eax, r11d
    *(bytes<0>*)<sym> = t310;

    // 0x180c5ac02: lea r9d, [r8 + r14]
    *(bytes<0>*)<sym> = t309;

    // 0x180c5ac06: add r9d, 0x10
    *(bytes<0>*)<sym> = t311;

    // 0x180c5ac0a: and r9d, r11d
    *(bytes<0>*)<sym> = t312;

    // 0x180c5ac21: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t313;
    *(uint8_t*)0x7fff001fee06 = t314;
    *(uint8_t*)0x7fff001fee05 = t315;
    *(uint8_t*)0x7fff001fee04 = t316;
    *(uint8_t*)0x7fff001fee03 = t317;
    *(uint8_t*)0x7fff001fee02 = t318;
    *(uint8_t*)0x7fff001fee01 = t319;
    *(uint64_t*)0x7fff001fee00 = v3445;

    // 0x180c5ac27: cmp ecx, eax
    *(bytes<0>*)<sym> = t320;

    // 0x180c5ac2c: lea ecx, [rbx + rdx]
    *(bytes<0>*)<sym> = t321;

    // 0x180c5ac32: and edx, r11d
    *(bytes<0>*)<sym> = t322;

    // 0x180c5ac35: cmp r9d, eax
    *(bytes<0>*)<sym> = t323;

    // 0x180c5ac38: adc esi, ecx
    *(bytes<0>*)<sym> = t324;

    // 0x180c5ac43: and edi, r11d
    *(bytes<0>*)<sym> = t325;

    // 0x180c5ac53: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x180c5ac61: add r10d, r12d
    *(bytes<0>*)<sym> = t326;

    // 0x180c5ac67: cmp r13d, edx
    *(bytes<0>*)<sym> = t327;

    // 0x180c5ac71: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t322;

    // 0x180c5ac7b: mov ecx, r13d
    *(bytes<0>*)<sym> = t328;

    // 0x180c5ac7e: and ecx, ebx
    *(bytes<0>*)<sym> = t329;

    // 0x180c5ac80: or ecx, r15d
    *(bytes<0>*)<sym> = t330;

    // 0x180c5ac83: lea eax, [rcx + r10]
    *(bytes<0>*)<sym> = t331;

    // 0x180c5ac87: and eax, r11d
    *(bytes<0>*)<sym> = t332;

    // 0x180c5ac8a: cmp edi, edx
    *(bytes<0>*)<sym> = t333;

    // 0x180c5ac8c: adc r10d, ecx
    *(bytes<0>*)<sym> = t334;

    // 0x180c5aca6: and edx, r11d
    *(bytes<0>*)<sym> = t335;

    // 0x180c5acb4: xor r8d, r10d
    *(bytes<0>*)<sym> = t336;

    // 0x180c5acb7: cmp eax, edx
    *(bytes<0>*)<sym> = t337;

    // 0x180c5acbf: cmp esi, eax
    *(bytes<0>*)<sym> = t338;

    // 0x180c5acca: add ecx, r12d
    *(bytes<0>*)<sym> = t339;

    // 0x180c5accd: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t340;

    // 0x180c5acdd: movzx eax, cl
    *(bytes<0>*)<sym> = t341;
    *(bytes<0>*)<sym> = t342;

    // 0x180c5ad22: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3863;

    // 0x180c5ad38: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t343;
    *(uint8_t*)0x7fff001fee0e = t344;
    *(uint8_t*)0x7fff001fee0d = t345;
    *(uint8_t*)0x7fff001fee0c = t346;
    *(uint8_t*)0x7fff001fee0b = t347;
    *(uint8_t*)0x7fff001fee0a = t348;
    *(uint8_t*)0x7fff001fee09 = t349;
    *(uint64_t*)0x7fff001fee08 = v3390;

    // 0x180c5ad3c: lea edx, [r8 + r14]
    *(bytes<0>*)<sym> = t309;

    // 0x180c5ad40: and edx, edi
    *(bytes<0>*)<sym> = t350;

    // 0x180c5ad42: lea r9d, [r8 + r14]
    *(bytes<0>*)<sym> = t309;

    // 0x180c5ad46: add r9d, 0x10
    *(bytes<0>*)<sym> = t351;

    // 0x180c5ad4a: and r9d, edi
    *(bytes<0>*)<sym> = t352;

    // 0x180c5ad60: cmp ecx, edx
    *(bytes<0>*)<sym> = t353;

    // 0x180c5ad6a: add ecx, r13d
    *(bytes<0>*)<sym> = t354;

    // 0x180c5ad75: and r14d, esi
    *(bytes<0>*)<sym> = t355;

    // 0x180c5ad7b: cmp r9d, 0x10
    *(bytes<0>*)<sym> = t356;

    // 0x180c5ad83: add ebx, r15d
    *(bytes<0>*)<sym> = t357;

    // 0x180c5ad9d: cmp eax, r14d
    *(bytes<0>*)<sym> = t358;

    // 0x180c5ada5: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t355;

    // 0x180c5adaf: mov r11d, eax
    *(bytes<0>*)<sym> = t359;

    // 0x180c5adb2: and r11d, r13d
    *(bytes<0>*)<sym> = t360;

    // 0x180c5adb5: or r11d, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x180c5adb8: add r11d, r12d
    *(bytes<0>*)<sym> = t362;

    // 0x180c5adc1: and r14d, esi
    *(bytes<0>*)<sym> = t363;

    // 0x180c5adc7: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t364;

    // 0x180c5add1: and r12d, r15d
    *(bytes<0>*)<sym> = t365;

    // 0x180c5add4: add r12d, edi
    *(bytes<0>*)<sym> = t366;

    // 0x180c5add7: or ebx, r12d
    *(bytes<0>*)<sym> = t367;

    // 0x180c5adf2: xor r8d, r10d
    *(bytes<0>*)<sym> = t336;

    // 0x180c5adf5: cmp edx, r14d
    *(bytes<0>*)<sym> = t368;

    // 0x180c5ae00: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t363;

    // 0x180c5ae11: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t369;

    // 0x180c5ae20: movzx eax, r15b
    *(bytes<0>*)<sym> = t370;
    *(bytes<0>*)<sym> = t371;

    // 0x180c5ae4c: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4334;

    // 0x180c5ae85: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5ae8d: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5aed0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4536;

    // 0x180c5afb3: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t372;
    *(uint8_t*)0x7fff001fedae = t373;
    *(uint8_t*)0x7fff001fedad = t374;
    *(uint8_t*)0x7fff001fedac = t375;
    *(uint8_t*)0x7fff001fedab = t376;
    *(uint8_t*)0x7fff001fedaa = t377;
    *(uint8_t*)0x7fff001feda9 = t378;
    *(uint64_t*)0x7fff001feda8 = v4717;

    // 0x180c5afd1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v4821;

    // 0x180c5afef: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t379;
    *(uint32_t*)0x7fff001fed7c = t380;

    // 0x180c5b021: mov byte ptr [r9 + rax], bl
    *(uint8_t*)0x7fff001fed50 = 0x0;

    // 0x180c5b039: cmp r14, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x180c5b044: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t382;
    *(uint32_t*)0x7fff001fed80 = t383;

    // 0x180c5b04a: mov r10d, esi
    *(bytes<0>*)<sym> = t380;

    // 0x180c5b04d: and r10d, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x180c5b10f: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x1f;
    *(uint8_t*)0x7fff001fecfe = 0x49;
    *(uint8_t*)0x7fff001fecfd = 0xeb;
    *(uint8_t*)0x7fff001fecfc = 0x65;
    *(uint8_t*)0x7fff001fecfb = 0x80;
    *(uint8_t*)0x7fff001fecfa = 0xc0;
    *(uint8_t*)0x7fff001fecf9 = 0xf5;
    *(uint64_t*)0x7fff001fecf8 = v5187;

    // 0x180c5b19b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5221;

    // 0x180c5b1e8: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x84;
    *(uint8_t*)0x7fff001fed26 = 0x50;
    *(uint8_t*)0x7fff001fed25 = 0x15;
    *(uint8_t*)0x7fff001fed24 = 0x38;
    *(uint8_t*)0x7fff001fed23 = 0x15;
    *(uint8_t*)0x7fff001fed22 = 0x95;
    *(uint8_t*)0x7fff001fed21 = 0x8b;
    *(uint64_t*)0x7fff001fed20 = v5436;

    // 0x180c5b1fd: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5456;

    // 0x180c5b212: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t385;
    *(uint8_t*)0x7fff001fed06 = t386;
    *(uint8_t*)0x7fff001fed05 = t387;
    *(uint8_t*)0x7fff001fed04 = t388;
    *(uint8_t*)0x7fff001fed03 = t389;
    *(uint8_t*)0x7fff001fed02 = t390;
    *(uint8_t*)0x7fff001fed01 = t391;
    *(uint64_t*)0x7fff001fed00 = v5497;

    // 0x180c5b25a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa4d97e01ac73dae2;

    // 0x180c5b26a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5604;

    // 0x180c5b2e8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5753;

    // 0x180c5b305: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5793;

    // 0x180c5b34d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5880;

    // 0x180c5b39e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf25116d82b2be585;

    // 0x180c5b3a5: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5993;

    // 0x180c5b3de: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6052;

    // 0x180c5b3ef: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x1f;
    *(uint8_t*)0x7fff001fed0e = 0xa8;
    *(uint8_t*)0x7fff001fed0d = 0x51;
    *(uint8_t*)0x7fff001fed0c = 0x4;
    *(uint8_t*)0x7fff001fed0b = 0x93;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x2f;
    *(uint64_t*)0x7fff001fed08 = v6081;

    // 0x180c5b42e: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6148;

    // 0x180c5b53e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6465;

    // 0x180c5b550: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x180c5b5b7: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x9e;
    *(uint8_t*)0x7fff001fedae = 0x4a;
    *(uint8_t*)0x7fff001fedad = 0x66;
    *(uint8_t*)0x7fff001fedac = 0xe4;
    *(uint8_t*)0x7fff001fedab = 0x37;
    *(uint8_t*)0x7fff001fedaa = 0xc7;
    *(uint8_t*)0x7fff001feda9 = 0xea;
    *(uint64_t*)0x7fff001feda8 = v6643;

    // 0x180c5b5e9: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t392;
    *(uint8_t*)0x7fff001feda6 = t393;
    *(uint8_t*)0x7fff001feda5 = t394;
    *(uint8_t*)0x7fff001feda4 = t395;
    *(uint8_t*)0x7fff001feda3 = t396;
    *(uint8_t*)0x7fff001feda2 = t397;
    *(uint8_t*)0x7fff001feda1 = t398;
    *(uint64_t*)0x7fff001feda0 = v6695;

    // 0x180c5b657: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6817;

    // 0x180c5b6ac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6925;

    // 0x180c5b741: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7120;

    // 0x180c5b7f5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0xff;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint64_t*)0x7fff001fedc0 = v7335;

    // 0x180c5b89a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v7507;

    // 0x180c5b8cd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf1;
    *(uint64_t*)0x7fff001fedd0 = v7600;

    // 0x180c5b8ef: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7478;

    // 0x180c5b8f9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t406;
    *(uint8_t*)0x7fff001fed96 = t407;
    *(uint8_t*)0x7fff001fed95 = t408;
    *(uint8_t*)0x7fff001fed94 = t409;
    *(uint8_t*)0x7fff001fed93 = t410;
    *(uint8_t*)0x7fff001fed92 = t411;
    *(uint8_t*)0x7fff001fed91 = t412;
    *(uint64_t*)0x7fff001fed90 = v7656;

    // 0x180c5b982: xor r8d, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x180c5b985: imul edi, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x180c5b9ae: xor r9d, r8d
    *(bytes<0>*)<sym> = t415;

    // 0x180c5b9b1: imul eax, r9d
    *(bytes<0>*)<sym> = t416;

    // 0x180c5b9b5: xor eax, edi
    *(bytes<0>*)<sym> = t417;

    // 0x180c5b9bb: mov ecx, eax
    *(bytes<0>*)<sym> = t418;

    // 0x180c5b9ef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8006;

    // 0x180c5ba14: mov edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t383;

    // 0x180c5ba1d: mov eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t380;

    // 0x180c5ba82: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8157;

    // 0x180c5ba8c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8181;

    // 0x180c5baba: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8240;

    // 0x180c5bb26: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bb2c: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180c5bb40: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bb46: mov dword ptr [rbp - 8], r14d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180c5bb4d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x12d128;

    // 0x180c5bb68: mov dword ptr [rbp - 0xa8], ebx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1e;
    *(uint8_t*)0x7fff001fed89 = 0xda;
    *(uint32_t*)0x7fff001fed88 = 0x1edaca;

    // 0x180c5bb81: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bb8a: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bbd7: cmp qword ptr [rbp - 0x58], r15
    *(bytes<0>*)<sym> = v8240;

    // 0x180c5bbde: cmp rsi, r15
    *(bytes<0>*)<sym> = v8293;

    // 0x180c5bc29: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bc3b: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bc46: cmp dword ptr [rbp - 0xa8], eax
    *(bytes<0>*)<sym> = 0xffa2b;

    // 0x180c5bc82: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bc8f: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bcae: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x1ac92;

    // 0x180c5bccc: mov qword ptr [r9 + r11], rbx
    *(uint8_t*)0x7fff001ff027 = t419;
    *(uint8_t*)0x7fff001ff026 = t420;
    *(uint8_t*)0x7fff001ff025 = t421;
    *(uint8_t*)0x7fff001ff024 = t422;
    *(uint8_t*)0x7fff001ff023 = t423;
    *(uint8_t*)0x7fff001ff022 = t424;
    *(uint8_t*)0x7fff001ff021 = t425;
    *(uint64_t*)0x7fff001ff020 = v9022;

    // 0x180c5bce0: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bcec: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bd0f: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xc4;
    *(uint8_t*)0x7fff001fee46 = 0x95;
    *(uint8_t*)0x7fff001fee45 = 0xc9;
    *(uint8_t*)0x7fff001fee44 = 0x27;
    *(uint8_t*)0x7fff001fee43 = 0x80;
    *(uint8_t*)0x7fff001fee42 = 0x70;
    *(uint8_t*)0x7fff001fee41 = 0x77;
    *(uint64_t*)0x7fff001fee40 = v9099;

    // 0x180c5bd1a: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t426;
    *(uint8_t*)0x7fff001fee4e = t427;
    *(uint8_t*)0x7fff001fee4d = t428;
    *(uint8_t*)0x7fff001fee4c = t429;
    *(uint8_t*)0x7fff001fee4b = t430;
    *(uint8_t*)0x7fff001fee4a = t431;
    *(uint8_t*)0x7fff001fee49 = t432;
    *(uint64_t*)0x7fff001fee48 = v9114;

    // 0x180c5bd26: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9127;

    // 0x180c5bd2f: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9140;

    // 0x180c5bd38: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xff;
    *(uint8_t*)0x7fff001feec2 = 0xff;
    *(uint8_t*)0x7fff001feec1 = 0xff;
    *(uint64_t*)0x7fff001feec0 = v9153;

    // 0x180c5bd44: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf1;
    *(uint64_t*)0x7fff001fef08 = v9166;

    // 0x180c5bd53: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t433;
    *(uint8_t*)0x7fff001fef7e = t434;
    *(uint8_t*)0x7fff001fef7d = t435;
    *(uint8_t*)0x7fff001fef7c = t436;
    *(uint8_t*)0x7fff001fef7b = t437;
    *(uint8_t*)0x7fff001fef7a = t438;
    *(uint8_t*)0x7fff001fef79 = t439;
    *(uint64_t*)0x7fff001fef78 = v9179;

    // 0x180c5bd5f: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9192;

    // 0x180c5bd6e: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t440;
    *(uint8_t*)0x7fff001fefbe = t441;
    *(uint8_t*)0x7fff001fefbd = t442;
    *(uint8_t*)0x7fff001fefbc = t443;
    *(uint8_t*)0x7fff001fefbb = t444;
    *(uint8_t*)0x7fff001fefba = t445;
    *(uint8_t*)0x7fff001fefb9 = t446;
    *(uint64_t*)0x7fff001fefb8 = v9205;

    // 0x180c5bd7a: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9218;

    // 0x180c5bd86: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9231;

    // 0x180c5bdf4: mov qword ptr [r12 + 0x190], rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9358;

    // 0x180c5be47: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x84;
    *(uint8_t*)0x7fff001fefde = 0x6f;
    *(uint8_t*)0x7fff001fefdd = 0x54;
    *(uint8_t*)0x7fff001fefdc = 0xa;
    *(uint8_t*)0x7fff001fefdb = 0xe5;
    *(uint8_t*)0x7fff001fefda = 0x72;
    *(uint8_t*)0x7fff001fefd9 = 0xb7;
    *(uint64_t*)0x7fff001fefd8 = v9437;

    // 0x1803cf148: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x1803cf14d;

    // 0x1803cf155: call qword ptr [rax + 0x20]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x1803cf158;

    // 0x1474: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
