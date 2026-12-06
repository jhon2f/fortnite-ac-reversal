# Devirtualized pseudocode — chain bdll_1803975ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803975ed` |
| seed | `0x1909440058eb7566` |
| insns_emulated | `10000` |
| expected_insns | `1320` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb17f1bdb59549924` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1228 |
| raw mem_writes | 18580 |
| stmts after lifting | 19808 |
| constant-only writes before fold | 18862 |
| constant-only writes after fold  | 18862 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 18123 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.56 |

## Final register state (meta.final_regs)

```
   rax = 0x180330f38
   rcx = 0x1802f2278
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb17f1bdb59549926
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
   t10 = zext<?>(v3483)
   t11 = zext<?>(v3486)
   t12 = zext<?>(v3502)
   t13 = (v3503 << 0x15)
   t14 = (v3418 | v3513)
   t15 = zext<?>(v3527)
   t16 = (v3564 >> 0x2a)
   t17 = zext<?>(v3573)
   t18 = concat(0x0, (((~(v3591) & ~(v3595)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((v3611 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3615)
   t21 = zext<?>(v3618)
   t22 = zext<?>(v3626)
   t23 = zext<?>(v3634)
   t24 = zext<?>(v3637)
   t25 = zext<?>(v3653)
   t26 = (v3654 << 0x2a)
   t27 = (v3520 & v3671)
   t28 = (v3673 | v3664)
   t29 = zext<?>(v3687)
   t30 = (v3702 >> 0x3f)
   t31 = zext<?>(v3711)
   t32 = concat(extract<63:8>(v3688), (((~(v3721) & ~(v3725)) == 1) ? 0x1 : 0x0))
   t33 = concat(extract<63:8>(v3688), ((((~(v3721) & ~(v3725)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3711)))
   t34 = concat(extract<63:8>(v3638), (((~(v3738) & ~(v3742)) == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, (((v3611 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, ((((~(v3591) & ~(v3595)) == 1) ? 0x1 : 0x0) | (((v3611 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0))))
   t37 = zext<?>(v3760)
   t38 = concat(extract<63:8>(v3761), ((v3774 == 1) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v3761), (((v3774 == 1) ? 0x1 : 0x0) & ((((~(v3591) & ~(v3595)) == 1) ? 0x1 : 0x0) | (((v3611 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))))
   t40 = concat(extract<63:8>(v3761), ((((v3774 == 1) ? 0x1 : 0x0) & ((((~(v3591) & ~(v3595)) == 1) ? 0x1 : 0x0) | (((v3611 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))) | (((~(v3738) & ~(v3742)) == 1) ? 0x1 : 0x0)))
   t41 = concat(extract<63:8>(v3761), (((((v3774 == 1) ? 0x1 : 0x0) & ((((~(v3591) & ~(v3595)) == 1) ? 0x1 : 0x0) | (((v3611 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))) | (((~(v3738) & ~(v3742)) == 1) ? 0x1 : 0x0)) ^ ((((~(v3721) & ~(v3725)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3711))))
   t42 = zext<?>(v3800)
   t43 = (v3801 << 0x3f)
   t44 = ((extract<0:0>((v3680 >> 0x3f)) == 0) ? v3680 : (v3680 & (v3680 - 0x8000000000000000)))
   t45 = (v3811 - v3813)
   t46 = (v3815 + v3803)
   t47 = zext<?>(v3905)
   t48 = zext<?>(v3908)
   t49 = zext<?>(v3916)
   t50 = zext<?>(v3919)
   t51 = zext<?>(v3928)
   t52 = concat(0x0, (((~(v3965) & ~(v3969)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3975)
   t54 = zext<?>(v3984)
   t55 = zext<?>(v3997)
   t56 = concat(0x0, ((v4014 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4022)
   t58 = (v4031 << 0x15)
   t59 = (v3929 | v4033)
   t60 = concat(0x0, (((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, ((v4094 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4098)
   t63 = zext<?>(v4101)
   t64 = zext<?>(v4109)
   t65 = zext<?>(v4117)
   t66 = zext<?>(v4126)
   t67 = zext<?>(v4137)
   t68 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4161)
   t70 = zext<?>(v4169)
   t71 = zext<?>(v4178)
   t72 = (v4170 << 0x2a)
   t73 = (v4040 & v4193)
   t74 = (v4195 | v4186)
   t75 = zext<?>(v4216)
   t76 = concat(0x5ff, (((~(v4226) & ~(v4230)) == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((v4094 == 1) ? 0x1 : 0x0) & (((~(v3965) & ~(v3969)) == 1) ? 0x1 : 0x0)))
   t78 = concat(0x0, ((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) | (((v4094 == 1) ? 0x1 : 0x0) & (((~(v3965) & ~(v3969)) == 1) ? 0x1 : 0x0))))
   t79 = concat(0x0, ((v4253 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((v4253 == 1) ? 0x1 : 0x0) & ((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) | (((v4094 == 1) ? 0x1 : 0x0) & (((~(v3965) & ~(v3969)) == 1) ? 0x1 : 0x0)))))
   t81 = concat(0x0, ((((v4253 == 1) ? 0x1 : 0x0) & ((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) | (((v4094 == 1) ? 0x1 : 0x0) & (((~(v3965) & ~(v3969)) == 1) ? 0x1 : 0x0)))) | (((~(v4226) & ~(v4230)) == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, (((((v4253 == 1) ? 0x1 : 0x0) & ((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) | (((v4094 == 1) ? 0x1 : 0x0) & (((~(v3965) & ~(v3969)) == 1) ? 0x1 : 0x0)))) | (((~(v4226) & ~(v4230)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4216)))
   t83 = concat(0x0, ((v4283 == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, (((v4014 == 1) ? 0x1 : 0x0) & ((v4283 == 1) ? 0x1 : 0x0)))
   t85 = concat(0x0, ((((v4014 == 1) ? 0x1 : 0x0) & ((v4283 == 1) ? 0x1 : 0x0)) ^ (((((v4253 == 1) ? 0x1 : 0x0) & ((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) | (((v4094 == 1) ? 0x1 : 0x0) & (((~(v3965) & ~(v3969)) == 1) ? 0x1 : 0x0)))) | (((~(v4226) & ~(v4230)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4216))))
   t86 = zext<?>(v4302)
   t87 = (v4303 << 0x3f)
   t88 = ((extract<0:0>((v4202 >> 0x3f)) == 0) ? v4202 : (v4202 & (v4202 - 0x8000000000000000)))
   t89 = (v4313 - v4315)
   t90 = (v4317 + v4305)
   t91 = (v4624 ^ v4620)
   t92 = (v4626 * v4620)
   t93 = (v4637 >> 0x3c)
   t94 = (v4646 >> 0x20)
   t95 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
   t96 = (v4655 ^ v4633)
   t97 = (v4671 ^ v4669)
   t98 = (v4673 * v4669)
   t99 = (v4684 >> 0x3c)
  t100 = (v4693 >> 0x20)
  t101 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
  t102 = (v4662 * v4620)
  t103 = (v4702 ^ v4680)
  t104 = (v4713 * v4669)
  t105 = (v4709 ^ v4720)
  t106 = (v4733 ^ v4731)
  t107 = (v4737 * v4731)
  t108 = (v4748 >> 0x3c)
  t109 = (v4757 >> 0x20)
  t110 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
  t111 = (v4773 ^ v4724)
  t112 = (v4766 ^ v4744)
  t113 = (v4782 * v4731)
  t114 = (v4789 ^ v4720)
  t115 = (v4811 ^ v4793)
  t116 = (v4813 | v4775)
  t117 = concat(0x0, ((v4877 == 1) ? 0x1 : 0x0))
  t118 = (v4890 ^ v4888)
  t119 = (v4892 * v4888)
  t120 = (v4903 >> 0x3c)
  t121 = (v4912 >> 0x20)
  t122 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
  t123 = (v4921 ^ v4899)
  t124 = (v4934 * v4888)
  t125 = (v4941 ^ v4720)
  t126 = concat(0x0, ((v4960 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v4973)
  t128 = zext<?>(v4976)
  t129 = (v4612 * v4977)
  t130 = (v4984 + v4857)
  t131 = (v4988 - v4851)
  t132 = (v5459 - v5478)
  t133 = (v5480 + v5439)
  t134 = (v5496 + v5478)
  t135 = (v6521 ^ v6519)
  t136 = (v6523 * v6519)
  t137 = (v6534 >> 0x3c)
  t138 = (v6543 >> 0x20)
  t139 = (v6545 >> (zext<64>(extract<7:0>(v6536)) & 0x3f))
  t140 = (v6552 ^ v6530)
  t141 = (v6559 * v6519)
  t142 = (v6566 ^ v4720)
  t143 = (v6570 - v6134)
  t144 = (v6601 + v6593)
  t145 = (v6667 - v6674)
  t146 = (v6684 + v6676)
  t147 = (v6726 - v6719)
  t148 = (v6736 + v6728)
  t149 = (v6738 - v6789)
  t150 = (v6968 - v7014)
  t151 = (v7053 + v7051)
  t152 = (v7151 - v7144)
  t153 = (v7161 + v7153)
  t154 = (v7163 - v7214)
  t155 = (v7384 - v7254)
  t156 = (v7386 + v7394)
  t157 = (v7436 - v7430)
  t158 = (v7508 - v7254)
  t159 = (v7533 - v7430)
  t160 = (v7549 + v7394)
  t161 = (v6855 - v7622)
  t162 = (v7632 + v7624)
  t163 = (v7774 ^ v7770)
  t164 = (v7776 * v7770)
  t165 = (v7787 >> 0x3c)
  t166 = (v7796 >> 0x20)
  t167 = (v7798 >> (zext<64>(extract<7:0>(v7789)) & 0x3f))
  t168 = zext<?>(v7818)
  t169 = zext<?>(v7826)
  t170 = (v7833 ^ v7831)
  t171 = (v7835 * v7831)
  t172 = (v7846 >> 0x3c)
  t173 = (v7855 >> 0x20)
  t174 = (v7857 >> (zext<64>(extract<7:0>(v7848)) & 0x3f))
  t175 = zext<?>(v7871)
  t176 = zext<?>(v7879)
  t177 = zext<?>(v7884)
  t178 = concat(extract<63:8>(v7885), (extract<7:0>(v7884) ^ 0x8a))
  t179 = concat(extract<63:8>(v7885), ((extract<7:0>(v7884) ^ 0x8a) + 0x91))
  t180 = zext<?>(v7907)
  t181 = zext<?>(v8072)
  t182 = concat(extract<63:8>(v8073), 0x0)
  t183 = zext<?>(v8082)
  t184 = concat(extract<63:8>(v8083), 0x0)
  t185 = concat(extract<63:8>(v9025), 0x1)
  t186 = concat(extract<63:8>(v9025), 0x0)
  t187 = extract<63:56>(v2059)
  t188 = extract<55:48>(v2059)
  t189 = extract<47:40>(v2059)
  t190 = extract<39:32>(v2059)
  t191 = extract<31:24>(v2059)
  t192 = extract<23:16>(v2059)
  t193 = extract<15:8>(v2059)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2247)
  t244 = extract<55:48>(v2247)
  t245 = extract<47:40>(v2247)
  t246 = extract<39:32>(v2247)
  t247 = extract<31:24>(v2247)
  t248 = extract<23:16>(v2247)
  t249 = extract<15:8>(v2247)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2805)
  t272 = extract<55:48>(v2805)
  t273 = extract<47:40>(v2805)
  t274 = extract<39:32>(v2805)
  t275 = extract<31:24>(v2805)
  t276 = extract<23:16>(v2805)
  t277 = extract<15:8>(v2805)
  t278 = extract<63:56>(v2818)
  t279 = extract<55:48>(v2818)
  t280 = extract<47:40>(v2818)
  t281 = extract<39:32>(v2818)
  t282 = extract<31:24>(v2818)
  t283 = extract<23:16>(v2818)
  t284 = extract<15:8>(v2818)
  t285 = extract<63:56>(v2964)
  t286 = extract<55:48>(v2964)
  t287 = extract<47:40>(v2964)
  t288 = extract<39:32>(v2964)
  t289 = extract<31:24>(v2964)
  t290 = extract<23:16>(v2964)
  t291 = extract<15:8>(v2964)
  t292 = extract<63:56>(v2979)
  t293 = extract<55:48>(v2979)
  t294 = extract<47:40>(v2979)
  t295 = extract<39:32>(v2979)
  t296 = extract<31:24>(v2979)
  t297 = extract<23:16>(v2979)
  t298 = extract<15:8>(v2979)
  t299 = extract<63:56>(v2992)
  t300 = extract<55:48>(v2992)
  t301 = extract<47:40>(v2992)
  t302 = extract<39:32>(v2992)
  t303 = extract<31:24>(v2992)
  t304 = extract<23:16>(v2992)
  t305 = extract<15:8>(v2992)
  t306 = extract<63:56>(v3005)
  t307 = extract<55:48>(v3005)
  t308 = extract<47:40>(v3005)
  t309 = extract<39:32>(v3005)
  t310 = extract<31:24>(v3005)
  t311 = extract<23:16>(v3005)
  t312 = extract<15:8>(v3005)
  t313 = extract<63:56>(v3031)
  t314 = extract<55:48>(v3031)
  t315 = extract<47:40>(v3031)
  t316 = extract<39:32>(v3031)
  t317 = extract<31:24>(v3031)
  t318 = extract<23:16>(v3031)
  t319 = extract<15:8>(v3031)
  t320 = extract<31:0>((v3375 + v3390))
  t321 = (v3394 & 0x1fffff)
  t322 = (v3405 + 0x10)
  t323 = (v3408 & 0x1fffff)
  t324 = extract<63:56>(v3445)
  t325 = extract<55:48>(v3445)
  t326 = extract<47:40>(v3445)
  t327 = extract<39:32>(v3445)
  t328 = extract<31:24>(v3445)
  t329 = extract<23:16>(v3445)
  t330 = extract<15:8>(v3445)
  t331 = (0x1e6ec - v3397)
  t332 = extract<31:0>((v3478 + v3445))
  t333 = extract<31:0>((v3481 + v3427))
  t334 = (v3483 & 0x1fffff)
  t335 = (v3417 - v3397)
  t336 = ((0xfa85436d + v3480) + zext<?>(v3496))
  t337 = (v3502 & 0x1fffff)
  t338 = (0x25ffd4 + extract<31:0>(v3566))
  t339 = (0x5436d - v3486)
  t340 = (v3480 & 0x1fffff)
  t341 = extract<31:0>(v3613)
  t342 = (v3615 & extract<31:0>(v3478))
  t343 = (v3618 | extract<31:0>(v3597))
  t344 = extract<31:0>((v3627 + v3574))
  t345 = (v3634 & 0x1fffff)
  t346 = (v3527 - v3486)
  t347 = ((v3573 + v3626) + zext<?>(v3647))
  t348 = (v3653 & 0x1fffff)
  t349 = (0x1 ^ extract<31:0>(v3704))
  t350 = (v3637 - v3687)
  t351 = (0x5ffd4 - v3637)
  t352 = (v3626 + extract<31:0>(v3566))
  t353 = (v3760 & 0x1fffff)
  t354 = (((((v3774 == 1) ? 0x1 : 0x0) & ((((~(v3591) & ~(v3595)) == 1) ? 0x1 : 0x0) | (((v3611 == 1) ? 0x1 : 0x0) & (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0)))) | (((~(v3738) & ~(v3742)) == 1) ? 0x1 : 0x0)) ^ ((((~(v3721) & ~(v3725)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3711)))
  t355 = zext<?>(v3799)
  t356 = extract<63:56>(v3390)
  t357 = extract<55:48>(v3390)
  t358 = extract<47:40>(v3390)
  t359 = extract<39:32>(v3390)
  t360 = extract<31:24>(v3390)
  t361 = extract<23:16>(v3390)
  t362 = extract<15:8>(v3390)
  t363 = extract<31:0>((v3881 + v3390))
  t364 = (v3905 & 0x1fffff)
  t365 = (v3916 + 0x10)
  t366 = (v3919 & 0x1fffff)
  t367 = (0x1e6ec - v3908)
  t368 = (extract<31:0>(v3973) + extract<31:0>(v3971))
  t369 = (0xfa85436d + v3975)
  t370 = (v3984 & 0x1fffff)
  t371 = (v3928 - 0x10)
  t372 = (v3984 + extract<31:0>(v4020))
  t373 = (0x5436d - v3997)
  t374 = (v3975 & 0x1fffff)
  t375 = extract<31:0>(v4096)
  t376 = (v4098 & extract<31:0>(v3971))
  t377 = (v4101 | extract<31:0>(v4080))
  t378 = (v4109 + extract<31:0>(v3566))
  t379 = (0x25ffd4 + v4117)
  t380 = (v4126 & 0x1fffff)
  t381 = (v4022 & 0x1fffff)
  t382 = (extract<31:0>(v4159) & extract<31:0>(v4020))
  t383 = (v4161 + v4126)
  t384 = (v4022 | v4169)
  t385 = (0x5ffd4 - v4137)
  t386 = (v4117 & 0x1fffff)
  t387 = (v4178 & 0x1fffff)
  t388 = ((((v4014 == 1) ? 0x1 : 0x0) & ((v4283 == 1) ? 0x1 : 0x0)) ^ (((((v4253 == 1) ? 0x1 : 0x0) & ((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) | (((v4094 == 1) ? 0x1 : 0x0) & (((~(v3965) & ~(v3969)) == 1) ? 0x1 : 0x0)))) | (((~(v4226) & ~(v4230)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4216)))
  t389 = zext<?>(v4301)
  t390 = extract<63:56>(v4720)
  t391 = extract<55:48>(v4720)
  t392 = extract<47:40>(v4720)
  t393 = extract<39:32>(v4720)
  t394 = extract<31:24>(v4720)
  t395 = extract<23:16>(v4720)
  t396 = extract<15:8>(v4720)
  t397 = ((v4877 == 1) ? 0x1 : 0x0)
  t398 = extract<31:0>(v4879)
  t399 = (v4945 - v4952)
  t400 = ((v4960 == 1) ? 0x1 : 0x0)
  t401 = extract<31:0>(v4964)
  t402 = (v4973 & extract<31:0>(v4964))
  t403 = extract<63:56>(v5500)
  t404 = extract<55:48>(v5500)
  t405 = extract<47:40>(v5500)
  t406 = extract<39:32>(v5500)
  t407 = extract<31:24>(v5500)
  t408 = extract<23:16>(v5500)
  t409 = extract<15:8>(v5500)
  t410 = extract<63:56>(v6698)
  t411 = extract<55:48>(v6698)
  t412 = extract<47:40>(v6698)
  t413 = extract<39:32>(v6698)
  t414 = extract<31:24>(v6698)
  t415 = extract<23:16>(v6698)
  t416 = extract<15:8>(v6698)
  t417 = extract<63:56>(v7510)
  t418 = extract<55:48>(v7510)
  t419 = extract<47:40>(v7510)
  t420 = extract<39:32>(v7510)
  t421 = extract<31:24>(v7510)
  t422 = extract<23:16>(v7510)
  t423 = extract<15:8>(v7510)
  t424 = extract<63:56>(v7659)
  t425 = extract<55:48>(v7659)
  t426 = extract<47:40>(v7659)
  t427 = extract<39:32>(v7659)
  t428 = extract<31:24>(v7659)
  t429 = extract<23:16>(v7659)
  t430 = extract<15:8>(v7659)
  t431 = (extract<31:0>(v7783) ^ extract<31:0>(v7805))
  t432 = (0xa73b4ca7 * v7818)
  t433 = (extract<31:0>(v7842) ^ extract<31:0>(v7864))
  t434 = (0x9728b4d7 * v7871)
  t435 = (v7879 ^ v7826)
  t436 = extract<31:0>(v7899)
  t437 = extract<63:56>(v9025)
  t438 = extract<55:48>(v9025)
  t439 = extract<47:40>(v9025)
  t440 = extract<39:32>(v9025)
  t441 = extract<31:24>(v9025)
  t442 = extract<23:16>(v9025)
  t443 = extract<15:8>(v9025)
  t444 = extract<63:56>(v9117)
  t445 = extract<55:48>(v9117)
  t446 = extract<47:40>(v9117)
  t447 = extract<39:32>(v9117)
  t448 = extract<31:24>(v9117)
  t449 = extract<23:16>(v9117)
  t450 = extract<15:8>(v9117)
  t451 = extract<63:56>(v9182)
  t452 = extract<55:48>(v9182)
  t453 = extract<47:40>(v9182)
  t454 = extract<39:32>(v9182)
  t455 = extract<31:24>(v9182)
  t456 = extract<23:16>(v9182)
  t457 = extract<15:8>(v9182)
  t458 = extract<63:56>(v9208)
  t459 = extract<55:48>(v9208)
  t460 = extract<47:40>(v9208)
  t461 = extract<39:32>(v9208)
  t462 = extract<31:24>(v9208)
  t463 = extract<23:16>(v9208)
  t464 = extract<15:8>(v9208)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18155480f: mov rax, qword ptr [r12]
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

    // 0x180c5aa5f: imul rdx, rsi
    rdx = v2923;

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

    // 0x180c5ab2a: imul rdx, r8
    rdx = v3130;

    // 0x180c5ab4f: mov rcx, r9
    rcx = v2911;

    // 0x180c5ab62: imul rdx, r8
    rdx = v3211;

    // 0x180c5abae: mov rdx, rcx
    rdx = v3310;

    // 0x180c5abdd: mov r8, qword ptr [rcx + rbx]
    r8 = v3272;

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
    rdx = t10;

    // 0x180c5ac32: and edx, r11d
    rdx = t11;

    // 0x180c5ac38: adc esi, ecx
    rsi = t12;

    // 0x180c5ac3a: mov edi, esi
    rdi = t12;

    // 0x180c5ac3c: shl rsi, 0x15
    rsi = t13;

    // 0x180c5ac40: or r9, rsi
    r9 = t14;

    // 0x180c5ac43: and edi, r11d
    rdi = t15;

    // 0x180c5ac46: mov r10, r8
    r10 = v3375;

    // 0x180c5ac5a: mov r12, r14
    r12 = v3390;

    // 0x180c5ac5d: shr r12, 0x2a
    r12 = t16;

    // 0x180c5ac61: add r10d, r12d
    r10 = t17;

    // 0x180c5ac6a: seta r15b
    r15 = t18;

    // 0x180c5ac77: sete r13b
    r13 = t19;

    // 0x180c5ac7b: mov ecx, r13d
    rcx = t20;

    // 0x180c5ac7e: and ecx, ebx
    rcx = t21;

    // 0x180c5ac80: or ecx, r15d
    rcx = t22;

    // 0x180c5ac83: lea eax, [rcx + r10]
    rax = t23;

    // 0x180c5ac87: and eax, r11d
    rax = t24;

    // 0x180c5ac8c: adc r10d, ecx
    r10 = t25;

    // 0x180c5ac8f: mov edx, r10d
    rdx = t25;

    // 0x180c5ac92: shl r10, 0x2a
    r10 = t26;

    // 0x180c5aca0: and r9, rdi
    r9 = t27;

    // 0x180c5aca3: or r9, r10
    r9 = t28;

    // 0x180c5aca6: and edx, r11d
    rdx = t29;

    // 0x180c5acad: mov r10, r14
    r10 = v3390;

    // 0x180c5acb0: shr r10, 0x3f
    r10 = t30;

    // 0x180c5acb4: xor r8d, r10d
    r8 = t31;

    // 0x180c5acb9: seta dl
    rdx = t32;

    // 0x180c5acbc: xor dl, r8b
    rdx = t33;

    // 0x180c5acc1: seta al
    rax = t34;

    // 0x180c5acc4: and r13b, bl
    r13 = t35;

    // 0x180c5acc7: or r15b, r13b
    r15 = t36;

    // 0x180c5acca: add ecx, r12d
    rcx = t37;

    // 0x180c5acd3: sete cl
    rcx = t38;

    // 0x180c5acd6: and cl, r15b
    rcx = t39;

    // 0x180c5acd9: or cl, al
    rcx = t40;

    // 0x180c5acdb: xor cl, dl
    rcx = t41;

    // 0x180c5acdd: movzx eax, cl
    rax = t42;

    // 0x180c5ace0: shl rax, 0x3f
    rax = t43;

    // 0x180c5ace4: btr r9, 0x3f
    r9 = t44;

    // 0x180c5acf0: sub r9, rdx
    r9 = t45;

    // 0x180c5acf3: add r9, rax
    r9 = t46;

    // 0x180c5ad15: mov rax, qword ptr [rbp - 8]
    rax = v3310;

    // 0x180c5ad2a: mov r8, qword ptr [rcx + rdx]
    r8 = v3272;

    // 0x180c5ad3c: lea edx, [r8 + r14]
    rdx = t47;

    // 0x180c5ad40: and edx, edi
    rdx = t48;

    // 0x180c5ad42: lea r9d, [r8 + r14]
    r9 = t49;

    // 0x180c5ad46: add r9d, 0x10
    r9 = t50;

    // 0x180c5ad4a: and r9d, edi
    r9 = t51;

    // 0x180c5ad4d: mov rbx, r8
    rbx = v3881;

    // 0x180c5ad62: seta r13b
    r13 = t52;

    // 0x180c5ad66: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3445;

    // 0x180c5ad6a: add ecx, r13d
    rcx = t53;

    // 0x180c5ad6d: add ebx, ecx
    rbx = t54;

    // 0x180c5ad6f: mov r11, rcx
    r11 = v3976;

    // 0x180c5ad72: mov r14d, ebx
    r14 = t54;

    // 0x180c5ad75: and r14d, esi
    r14 = t55;

    // 0x180c5ad7f: setb r15b
    r15 = t56;

    // 0x180c5ad83: add ebx, r15d
    rbx = t57;

    // 0x180c5ad86: mov rcx, rbx
    rcx = v4023;

    // 0x180c5ad89: shl rcx, 0x15
    rcx = t58;

    // 0x180c5ad8d: or r9, rcx
    r9 = t59;

    // 0x180c5ad90: mov rdi, r8
    rdi = v3881;

    // 0x180c5ada0: seta cl
    rcx = t60;

    // 0x180c5adac: sete al
    rax = t61;

    // 0x180c5adaf: mov r11d, eax
    r11 = t62;

    // 0x180c5adb2: and r11d, r13d
    r11 = t63;

    // 0x180c5adb5: or r11d, ecx
    r11 = t64;

    // 0x180c5adb8: add r11d, r12d
    r11 = t65;

    // 0x180c5adbb: add edi, r11d
    rdi = t66;

    // 0x180c5adbe: mov r14d, edi
    r14 = t66;

    // 0x180c5adc1: and r14d, esi
    r14 = t67;

    // 0x180c5adcd: sete r12b
    r12 = t68;

    // 0x180c5add1: and r12d, r15d
    r12 = t69;

    // 0x180c5add4: add r12d, edi
    r12 = t70;

    // 0x180c5add7: or ebx, r12d
    rbx = t71;

    // 0x180c5adda: shl r12, 0x2a
    r12 = t72;

    // 0x180c5ade8: and r9, rdi
    r9 = t73;

    // 0x180c5adeb: or r9, r12
    r9 = t74;

    // 0x180c5adf2: xor r8d, r10d
    r8 = t75;

    // 0x180c5adf8: seta dl
    rdx = t76;

    // 0x180c5adfb: and al, r13b
    rax = t77;

    // 0x180c5adfe: or cl, al
    rcx = t78;

    // 0x180c5ae07: sete al
    rax = t79;

    // 0x180c5ae0a: and al, cl
    rax = t80;

    // 0x180c5ae0c: or al, dl
    rax = t81;

    // 0x180c5ae0e: xor al, r8b
    rax = t82;

    // 0x180c5ae17: sete cl
    rcx = t83;

    // 0x180c5ae1a: and r15b, cl
    r15 = t84;

    // 0x180c5ae1d: xor r15b, al
    r15 = t85;

    // 0x180c5ae20: movzx eax, r15b
    rax = t86;

    // 0x180c5ae24: shl rax, 0x3f
    rax = t87;

    // 0x180c5ae28: btr r9, 0x3f
    r9 = t88;

    // 0x180c5ae34: sub r9, rcx
    r9 = t89;

    // 0x180c5ae37: add r9, rax
    r9 = t90;

    // 0x180c5ae44: mov r10, qword ptr [rbp - 0x38]
    r10 = v3018;

    // 0x180c5ae53: mov r8, qword ptr [rbp - 0x18]
    r8 = v3864;

    // 0x180c5aea1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2833;

    // 0x180c5aea8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2931;

    // 0x180c5aed8: add rdx, rax
    rdx = v4492;

    // 0x180c5aefc: mov rcx, rdi
    rcx = v4499;

    // 0x180c5aeff: mov r12, rdi
    r12 = v4499;

    // 0x180c5af1f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3390;

    // 0x180c5af23: mov rax, rsi
    rax = v4622;

    // 0x180c5af26: xor rax, rdx
    rax = t91;

    // 0x180c5af29: imul rax, rdx
    rax = t92;

    // 0x180c5af2d: mov rcx, rax
    rcx = v4633;

    // 0x180c5af30: shr rcx, 0x3c
    rcx = t93;

    // 0x180c5af34: mov r11, rax
    r11 = v4633;

    // 0x180c5af37: shr r11, 0x20
    r11 = t94;

    // 0x180c5af3b: shr r11, cl
    r11 = t95;

    // 0x180c5af3e: xor r11, rax
    r11 = t96;

    // 0x180c5af4b: mov r14, rsi
    r14 = v4622;

    // 0x180c5af4e: xor r14, rdi
    r14 = t97;

    // 0x180c5af51: imul r14, rdi
    r14 = t98;

    // 0x180c5af55: mov rcx, r14
    rcx = v4680;

    // 0x180c5af58: shr rcx, 0x3c
    rcx = t99;

    // 0x180c5af5c: mov r10, r14
    r10 = v4680;

    // 0x180c5af5f: shr r10, 0x20
    r10 = t100;

    // 0x180c5af63: shr r10, cl
    r10 = t101;

    // 0x180c5af66: imul r11, rdx
    r11 = t102;

    // 0x180c5af6a: xor r10, r14
    r10 = t103;

    // 0x180c5af6d: imul r10, rdi
    r10 = t104;

    // 0x180c5af71: xor r11, r10
    r11 = t105;

    // 0x180c5af7e: mov rdi, rsi
    rdi = v4622;

    // 0x180c5af81: mov rax, rsi
    rax = v4622;

    // 0x180c5af84: xor rdi, rdx
    rdi = t106;

    // 0x180c5af87: imul rdi, rdx
    rdi = t107;

    // 0x180c5af8b: mov rcx, rdi
    rcx = v4744;

    // 0x180c5af8e: shr rcx, 0x3c
    rcx = t108;

    // 0x180c5af92: mov r14, rdi
    r14 = v4744;

    // 0x180c5af95: shr r14, 0x20
    r14 = t109;

    // 0x180c5af99: shr r14, cl
    r14 = t110;

    // 0x180c5afa6: xor rcx, r11
    rcx = t111;

    // 0x180c5afa9: xor r14, rdi
    r14 = t112;

    // 0x180c5afac: imul r14, rdx
    r14 = t113;

    // 0x180c5afb0: xor r14, r10
    r14 = t114;

    // 0x180c5afc4: xor rdi, r14
    rdi = t115;

    // 0x180c5afc7: mov rdx, r12
    rdx = v4592;

    // 0x180c5afca: mov r12, qword ptr [rbp - 0x68]
    r12 = v3085;

    // 0x180c5afce: sub rdx, r12
    rdx = v4820;

    // 0x180c5afdb: imul r8, qword ptr [rbp - 0x20]
    r8 = v4843;

    // 0x180c5afe0: mov rdx, r15
    rdx = v4588;

    // 0x180c5afe3: sub rdx, r12
    rdx = v4855;

    // 0x180c5afe8: or rdi, rcx
    rdi = t116;

    // 0x180c5afeb: sete sil
    rsi = t117;

    // 0x180c5afff: mov r11, rax
    r11 = v4735;

    // 0x180c5b002: xor r11, rdi
    r11 = t118;

    // 0x180c5b005: imul r11, rdi
    r11 = t119;

    // 0x180c5b009: mov rcx, r11
    rcx = v4899;

    // 0x180c5b00c: shr rcx, 0x3c
    rcx = t120;

    // 0x180c5b010: mov r14, r11
    r14 = v4899;

    // 0x180c5b013: shr r14, 0x20
    r14 = t121;

    // 0x180c5b017: shr r14, cl
    r14 = t122;

    // 0x180c5b025: xor r14, r11
    r14 = t123;

    // 0x180c5b028: imul r14, rdi
    r14 = t124;

    // 0x180c5b02c: xor r14, r10
    r14 = t125;

    // 0x180c5b041: sete cl
    rcx = t126;

    // 0x180c5b04a: mov r10d, esi
    r10 = t127;

    // 0x180c5b04d: and r10d, ecx
    r10 = t128;

    // 0x180c5b050: imul r13, r10
    r13 = t129;

    // 0x180c5b054: add r13, rdx
    r13 = t130;

    // 0x180c5b057: sub r13, r8
    r13 = t131;

    // 0x180c5b05a: lea rcx, [r8 + r12]
    rcx = v4851;

    // 0x180c5b05e: mov rbx, qword ptr [rbp - 8]
    rbx = v3310;

    // 0x180c5b075: mov rax, qword ptr [rbp - 0x10]
    rax = v2833;

    // 0x180c5b07c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2831;

    // 0x180c5b0b0: mov r15, qword ptr [rbp - 0x58]
    r15 = v4539;

    // 0x180c5b0b8: add rdi, rdx
    rdi = v5072;

    // 0x180c5b0bb: mov r12, qword ptr [rbp - 0x20]
    r12 = v2893;

    // 0x180c5b0bf: imul rdi, r12
    rdi = v5086;

    // 0x180c5b0c3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2911;

    // 0x180c5b0e0: mov rsi, r8
    rsi = v5136;

    // 0x180c5b0ed: mov r8, r11
    r8 = v5012;

    // 0x180c5b0f0: xor r8, rdi
    r8 = v5146;

    // 0x180c5b0f7: mov rcx, r8
    rcx = v5157;

    // 0x180c5b0fe: mov r9, r8
    r9 = v5157;

    // 0x180c5b10c: add rsi, rdx
    rsi = v5144;

    // 0x180c5b127: mov rdi, r11
    rdi = v5012;

    // 0x180c5b12a: mov rsi, r11
    rsi = v5012;

    // 0x180c5b12d: xor rdi, rdx
    rdi = v5220;

    // 0x180c5b134: mov rcx, rdi
    rcx = v5233;

    // 0x180c5b13b: mov r8, rdi
    r8 = v5233;

    // 0x180c5b159: mov rbx, rsi
    rbx = v5224;

    // 0x180c5b15c: xor rbx, r11
    rbx = v5280;

    // 0x180c5b163: mov rcx, rbx
    rcx = v5291;

    // 0x180c5b16a: mov rdx, rbx
    rdx = v5291;

    // 0x180c5b195: mov r11, rsi
    r11 = v5224;

    // 0x180c5b198: mov r14, rsi
    r14 = v5224;

    // 0x180c5b19f: xor r11, r9
    r11 = v5348;

    // 0x180c5b1a6: mov rcx, r11
    rcx = v5372;

    // 0x180c5b1ad: mov rbx, r11
    rbx = v5372;

    // 0x180c5b201: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3031;

    // 0x180c5b205: sub rsi, rdx
    rsi = t132;

    // 0x180c5b208: add rsi, r11
    rsi = t133;

    // 0x180c5b20b: imul rsi, r12
    rsi = v5488;

    // 0x180c5b20f: add rsi, rdx
    rsi = t134;

    // 0x180c5b22b: mov r11, r14
    r11 = v5352;

    // 0x180c5b22e: xor r11, r9
    r11 = v5535;

    // 0x180c5b235: mov rcx, r11
    rcx = v5546;

    // 0x180c5b23c: mov rbx, r11
    rbx = v5546;

    // 0x180c5b267: mov rsi, rcx
    rsi = v5607;

    // 0x180c5b27b: mov r13, qword ptr [rbp - 0x38]
    r13 = v3018;

    // 0x180c5b27f: mov r9, r13
    r9 = v5629;

    // 0x180c5b282: xor r9, r8
    r9 = v5627;

    // 0x180c5b289: mov rcx, r9
    rcx = v5640;

    // 0x180c5b290: mov rdx, r9
    rdx = v5640;

    // 0x180c5b2a7: mov r11, r13
    r11 = v5629;

    // 0x180c5b2aa: xor r11, r9
    r11 = v5676;

    // 0x180c5b2b1: mov rcx, r11
    rcx = v5687;

    // 0x180c5b2b8: mov rbx, r11
    rbx = v5687;

    // 0x180c5b2d1: mov rsi, r12
    rsi = v5094;

    // 0x180c5b2e2: sub r9, rdi
    r9 = v5746;

    // 0x180c5b2ec: imul r9, rcx
    r9 = v5748;

    // 0x180c5b316: mov r11, r13
    r11 = v5629;

    // 0x180c5b319: xor r11, rdx
    r11 = v5809;

    // 0x180c5b320: mov rcx, r11
    rcx = v5820;

    // 0x180c5b327: mov r14, r11
    r14 = v5820;

    // 0x180c5b365: mov r8, r13
    r8 = v5629;

    // 0x180c5b368: xor r8, rdx
    r8 = v5905;

    // 0x180c5b36f: mov rcx, r8
    rcx = v5916;

    // 0x180c5b376: mov r14, r8
    r14 = v5916;

    // 0x180c5b38a: mov r8, r12
    r8 = v5094;

    // 0x180c5b3af: mov r12, rdx
    r12 = v6009;

    // 0x180c5b3bc: mov r14, r13
    r14 = v5629;

    // 0x180c5b3bf: xor r14, rdx
    r14 = v6013;

    // 0x180c5b3c6: mov rcx, r14
    rcx = v6024;

    // 0x180c5b3cd: mov rsi, r14
    rsi = v6024;

    // 0x180c5b3f6: add r9, rdi
    r9 = v5769;

    // 0x180c5b3f9: mov rcx, rsi
    rcx = v6084;

    // 0x180c5b410: add rdi, r9
    rdi = v6102;

    // 0x180c5b413: mov rcx, r8
    rcx = v5963;

    // 0x180c5b43f: sub r14, r8
    r14 = v6180;

    // 0x180c5b44c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3864;

    // 0x180c5b450: mov r11, rsi
    r11 = v6198;

    // 0x180c5b45a: mov rcx, r11
    rcx = v6209;

    // 0x180c5b461: mov r9, r11
    r9 = v6209;

    // 0x180c5b478: mov r15, rsi
    r15 = v6198;

    // 0x180c5b482: mov rcx, r15
    rcx = v6256;

    // 0x180c5b489: mov r11, r15
    r11 = v6256;

    // 0x180c5b4ab: mov rbx, rsi
    rbx = v6198;

    // 0x180c5b4b5: mov rcx, rbx
    rcx = v6318;

    // 0x180c5b4bc: mov r15, rbx
    r15 = v6318;

    // 0x180c5b4c3: shr r15, cl
    r15 = v6333;

    // 0x180c5b4fe: mov rcx, rsi
    rcx = v6399;

    // 0x180c5b505: mov rbx, rsi
    rbx = v6399;

    // 0x180c5b526: mov r15, rax
    r15 = v5016;

    // 0x180c5b52c: mov rsi, qword ptr [rbp - 8]
    rsi = v3310;

    // 0x180c5b53b: mov r11, r9
    r11 = v6468;

    // 0x180c5b560: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3390;

    // 0x180c5b564: xor rsi, rdx
    rsi = t135;

    // 0x180c5b567: imul rsi, rdx
    rsi = t136;

    // 0x180c5b56b: mov rcx, rsi
    rcx = v6530;

    // 0x180c5b56e: shr rcx, 0x3c
    rcx = t137;

    // 0x180c5b572: mov r9, rsi
    r9 = v6530;

    // 0x180c5b575: shr r9, 0x20
    r9 = t138;

    // 0x180c5b579: shr r9, cl
    r9 = t139;

    // 0x180c5b57c: xor r9, rsi
    r9 = t140;

    // 0x180c5b57f: imul r9, rdx
    r9 = t141;

    // 0x180c5b583: xor r9, qword ptr [rbp - 0x88]
    r9 = t142;

    // 0x180c5b58a: sub r9, rdi
    r9 = t143;

    // 0x180c5b58d: sub r9, r8
    r9 = v6577;

    // 0x180c5b590: sub r9, r14
    r9 = v6585;

    // 0x180c5b59d: add rax, r9
    rax = t144;

    // 0x180c5b5a7: add rdi, r8
    rdi = v6611;

    // 0x180c5b5aa: add rdi, r14
    rdi = v6619;

    // 0x180c5b5b4: add rdi, rax
    rdi = v6627;

    // 0x180c5b5cb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2805;

    // 0x180c5b5d2: sub rax, rcx
    rax = t145;

    // 0x180c5b5df: add rdx, rax
    rdx = t146;

    // 0x180c5b5e6: add rdx, rcx
    rdx = v6674;

    // 0x180c5b5fd: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2818;

    // 0x180c5b601: sub rdx, rax
    rdx = t147;

    // 0x180c5b60e: add rcx, rdx
    rcx = t148;

    // 0x180c5b611: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5607;

    // 0x180c5b618: mov rdx, rbx
    rdx = v6746;

    // 0x180c5b62c: add rax, rdx
    rax = v6719;

    // 0x180c5b63f: imul rsi, qword ptr [rbp - 0x30]
    rsi = v6781;

    // 0x180c5b644: sub rcx, rsi
    rcx = t149;

    // 0x180c5b647: sub rcx, rdx
    rcx = v6793;

    // 0x180c5b64a: mov rdi, r11
    rdi = v6474;

    // 0x180c5b64d: or rdi, r12
    rdi = v6151;

    // 0x180c5b650: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2861;

    // 0x180c5b654: or rdx, rdi
    rdx = v6811;

    // 0x180c5b65b: mov r9, rdi
    r9 = v6811;

    // 0x180c5b65e: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6055;

    // 0x180c5b665: or r9, r13
    r9 = v6840;

    // 0x180c5b679: mov rdx, rdi
    rdx = v6855;

    // 0x180c5b682: sub rdx, rcx
    rdx = v6872;

    // 0x180c5b695: add rsi, rcx
    rsi = v6898;

    // 0x180c5b6a9: add rax, r11
    rax = v6916;

    // 0x180c5b6c7: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2964;

    // 0x180c5b6ce: mov r8, qword ptr [rbp - 0x68]
    r8 = v3085;

    // 0x180c5b6d2: sub rsi, r8
    rsi = v6964;

    // 0x180c5b6d5: mov rcx, rbx
    rcx = v6746;

    // 0x180c5b6dc: sub rax, rcx
    rax = v6956;

    // 0x180c5b6ec: add r8, rcx
    r8 = v6978;

    // 0x180c5b6ef: mov r12, qword ptr [rbp - 0x30]
    r12 = v5756;

    // 0x180c5b6f3: imul rdx, r12
    rdx = v6992;

    // 0x180c5b6f7: add rcx, rdx
    rcx = v7010;

    // 0x180c5b6fa: sub rsi, rcx
    rsi = t150;

    // 0x180c5b6fd: or r13, qword ptr [rbp - 0x20]
    r13 = v6151;

    // 0x180c5b701: mov rcx, rsi
    rcx = v7022;

    // 0x180c5b708: sub rsi, rcx
    rsi = v7022;

    // 0x180c5b70b: mov r11, rsi
    r11 = v7043;

    // 0x180c5b718: add rsi, r11
    rsi = t151;

    // 0x180c5b71b: mov rax, qword ptr [rbp - 0x40]
    rax = v5224;

    // 0x180c5b71f: sub rax, r8
    rax = v7063;

    // 0x180c5b722: lea r11, [r8 + rdx]
    r11 = v7010;

    // 0x180c5b729: add r11, rcx
    r11 = v7073;

    // 0x180c5b72c: sub rax, rcx
    rax = v7075;

    // 0x180c5b734: add r11, rsi
    r11 = v7083;

    // 0x180c5b737: sub rax, rsi
    rax = v7091;

    // 0x180c5b73e: add rax, r11
    rax = v7103;

    // 0x180c5b752: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2979;

    // 0x180c5b759: sub rcx, rdx
    rcx = t152;

    // 0x180c5b766: add rsi, rcx
    rsi = t153;

    // 0x180c5b769: mov rcx, rbx
    rcx = v6746;

    // 0x180c5b76c: mov r8, rbx
    r8 = v6746;

    // 0x180c5b780: add rdx, rcx
    rdx = v7144;

    // 0x180c5b793: imul rbx, r12
    rbx = v7206;

    // 0x180c5b797: sub rsi, rbx
    rsi = t154;

    // 0x180c5b79a: sub rsi, rcx
    rsi = v7218;

    // 0x180c5b7b7: mov r14, qword ptr [rbp - 0x70]
    r14 = v2831;

    // 0x180c5b7cb: sub r14, rsi
    r14 = v7282;

    // 0x180c5b7de: add rbx, rsi
    rbx = v7308;

    // 0x180c5b7f2: add rax, r11
    rax = v7334;

    // 0x180c5b806: mov r11, qword ptr [rbp - 0x80]
    r11 = v2931;

    // 0x180c5b810: mov r14, qword ptr [rbp - 0x98]
    r14 = v2992;

    // 0x180c5b817: sub r14, rcx
    r14 = t155;

    // 0x180c5b824: add r14, r15
    r14 = t156;

    // 0x180c5b827: mov rdx, r8
    rdx = v7173;

    // 0x180c5b82a: mov rsi, r8
    rsi = v7173;

    // 0x180c5b831: sub r11, rdx
    r11 = v7376;

    // 0x180c5b841: imul rbx, r12
    rbx = v7422;

    // 0x180c5b845: mov rax, r12
    rax = v7008;

    // 0x180c5b848: sub r14, rdx
    r14 = v7396;

    // 0x180c5b84b: sub r14, rbx
    r14 = t157;

    // 0x180c5b852: mov r8, qword ptr [rbp - 0x100]
    r8 = v5883;

    // 0x180c5b860: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5996;

    // 0x180c5b867: or r9, qword ptr [rbp - 0x50]
    r9 = v7465;

    // 0x180c5b86e: mov r11, r10
    r11 = v6635;

    // 0x180c5b871: or r9, r10
    r9 = v7474;

    // 0x180c5b874: mov r8, r9
    r8 = v7483;

    // 0x180c5b881: imul r9, r8
    r9 = v7492;

    // 0x180c5b892: mov r8, qword ptr [rbp - 0x60]
    r8 = v3031;

    // 0x180c5b896: imul r10, r8
    r10 = v7508;

    // 0x180c5b8a1: sub r8, rcx
    r8 = t158;

    // 0x180c5b8a4: sub r8, rdx
    r8 = v7525;

    // 0x180c5b8a7: sub r8, rbx
    r8 = t159;

    // 0x180c5b8aa: sub r8, r14
    r8 = v7541;

    // 0x180c5b8ad: add r8, r15
    r8 = t160;

    // 0x180c5b8b0: add rdx, rcx
    rdx = v7254;

    // 0x180c5b8b6: add rdx, r14
    rdx = v7573;

    // 0x180c5b8ca: add rcx, r8
    rcx = v7591;

    // 0x180c5b8d1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3005;

    // 0x180c5b8d8: sub rdi, rcx
    rdi = t161;

    // 0x180c5b8e5: add rdx, rdi
    rdx = t162;

    // 0x180c5b8ec: mov r15, r11
    r15 = v7481;

    // 0x180c5b8f6: add rdx, rcx
    rdx = v7622;

    // 0x180c5b900: mov r11, qword ptr [rbp - 0x38]
    r11 = v3018;

    // 0x180c5b904: mov r12, qword ptr [rbp - 0x40]
    r12 = v5224;

    // 0x180c5b908: sub r11, r12
    r11 = v7678;

    // 0x180c5b90b: mov rcx, rsi
    rcx = v7406;

    // 0x180c5b916: mov r14, qword ptr [rbp - 0x48]
    r14 = v5459;

    // 0x180c5b91a: sub r14, rsi
    r14 = v7698;

    // 0x180c5b924: imul r14, rax
    r14 = v7708;

    // 0x180c5b928: add rcx, r14
    rcx = v7716;

    // 0x180c5b932: mov r13, qword ptr [rbp - 0x10]
    r13 = v2833;

    // 0x180c5b93f: mov r10, qword ptr [rbp - 0x120]
    r10 = v4337;

    // 0x180c5b955: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3390;

    // 0x180c5b959: mov r8, rbx
    r8 = v7772;

    // 0x180c5b95c: xor r8, rdi
    r8 = t163;

    // 0x180c5b95f: imul r8, rdi
    r8 = t164;

    // 0x180c5b963: mov rcx, r8
    rcx = v7783;

    // 0x180c5b966: shr rcx, 0x3c
    rcx = t165;

    // 0x180c5b96a: mov r9, r8
    r9 = v7783;

    // 0x180c5b96d: shr r9, 0x20
    r9 = t166;

    // 0x180c5b971: shr r9, cl
    r9 = t167;

    // 0x180c5b982: xor r8d, r9d
    r8 = t168;

    // 0x180c5b985: imul edi, r8d
    rdi = t169;

    // 0x180c5b993: mov r9, rbx
    r9 = v7772;

    // 0x180c5b996: xor r9, rax
    r9 = t170;

    // 0x180c5b999: imul r9, rax
    r9 = t171;

    // 0x180c5b99d: mov rcx, r9
    rcx = v7842;

    // 0x180c5b9a0: shr rcx, 0x3c
    rcx = t172;

    // 0x180c5b9a4: mov r8, r9
    r8 = v7842;

    // 0x180c5b9a7: shr r8, 0x20
    r8 = t173;

    // 0x180c5b9ab: shr r8, cl
    r8 = t174;

    // 0x180c5b9ae: xor r9d, r8d
    r9 = t175;

    // 0x180c5b9b1: imul eax, r9d
    rax = t176;

    // 0x180c5b9b5: xor eax, edi
    rax = t177;

    // 0x180c5b9b7: xor al, 0x8a
    rax = t178;

    // 0x180c5b9b9: add al, 0x91
    rax = t179;

    // 0x180c5b9bb: mov ecx, eax
    rcx = t180;

    // 0x180c5b9bd: mov rdi, r10
    rdi = v7759;

    // 0x180c5b9c2: sub rdx, rsi
    rdx = v7814;

    // 0x180c5b9c5: mov rax, r14
    rax = v7716;

    // 0x180c5b9cb: sub rdi, rsi
    rdi = v7912;

    // 0x180c5b9d1: add rax, rsi
    rax = v7927;

    // 0x180c5b9d4: sub rdx, r11
    rdx = v7929;

    // 0x180c5b9d7: sub rdi, r11
    rdi = v7945;

    // 0x180c5b9da: add rax, r11
    rax = v7953;

    // 0x180c5b9e2: sub rdi, rdx
    rdi = v7969;

    // 0x180c5b9e5: add rax, rdx
    rax = v7977;

    // 0x180c5b9ec: add rax, rdi
    rax = v7997;

    // 0x180c5b9f3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4539;

    // 0x180c5b9f9: mov rax, qword ptr [rbp - 0x78]
    rax = v2861;

    // 0x180c5ba05: mov rcx, r13
    rcx = v7740;

    // 0x180c5ba0b: mov rsi, qword ptr [rbp - 8]
    rsi = v3310;

    // 0x180c5ba11: or rcx, rax
    rcx = v8043;

    // 0x180c5ba14: mov edx, dword ptr [rbp - 0xb0]
    rdx = t181;

    // 0x180c5ba1a: and dl, sil
    rdx = t182;

    // 0x180c5ba1d: mov eax, dword ptr [rbp - 0xb4]
    rax = t183;

    // 0x180c5ba23: and al, dl
    rax = t184;

    // 0x180c5ba2e: or rax, rcx
    rax = v8065;

    // 0x180c5ba3b: imul rcx, rax
    rcx = v8108;

    // 0x180c5ba49: mul rdx
    rax = v8114;

    // 0x180c5ba4c: or rdx, rcx
    rdx = v8110;

    // 0x180c5ba69: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3057;

    // 0x180c5ba74: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3044;

    // 0x180c5ba86: add rdx, rsi
    rdx = v8156;

    // 0x180c5ba89: add rdx, rcx
    rdx = v8150;

    // 0x180c5ba95: mov rdx, r12
    rdx = v7680;

    // 0x180c5ba98: mov r8, r12
    r8 = v7680;

    // 0x180c5baac: mov r15, r12
    r15 = v8230;

    // 0x180c5babe: add r15, rax
    r15 = v8243;

    // 0x180c5bac8: mov rcx, r13
    rcx = v8266;

    // 0x180c5bacf: add rcx, r15
    rcx = v8258;

    // 0x180c5bb0c: mov r11, rsi
    r11 = v8296;

    // 0x180c5bba9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5224;

    // 0x180c5bbce: mov r9, rsi
    r9 = v8296;

    // 0x180c5bcbe: mov r11, qword ptr [rbp - 0x138]
    r11 = v5190;

    // 0x180c5bcc5: mov rbx, qword ptr [rbp - 0x130]
    rbx = v5500;

    // 0x180c5bce7: sete bl
    rbx = t185;

    // 0x180c5bcea: and bl, cl
    rbx = t186;

    // 0x180c5bcf9: mov rax, qword ptr [rbp - 0x88]
    rax = v6646;

    // 0x180c5bd08: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x180c5bd13: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6698;

    // 0x180c5bd1f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6928;

    // 0x180c5bd2b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7123;

    // 0x180c5bd34: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7338;

    // 0x180c5bd40: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7603;

    // 0x180c5bd4c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7659;

    // 0x180c5bd5b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8009;

    // 0x180c5bd67: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7510;

    // 0x180c5bd76: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8184;

    // 0x180c5bd82: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8160;

    // 0x180c5bda0: btr r10, 0x3f
    r10 = v8906;

    // 0x180c5bdb3: or rdx, qword ptr [rbp - 0x50]
    rdx = v6820;

    // 0x180c5bdb7: mov r9, qword ptr [rbp - 0xc8]
    r9 = v6055;

    // 0x180c5bdbe: or rdx, r9
    rdx = v9302;

    // 0x180c5bdcb: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3070;

    // 0x180c5bde0: sub rsi, rdi
    rsi = v9331;

    // 0x180c5bde3: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v7481;

    // 0x180c5bdee: add rsi, rdi
    rsi = v9327;

    // 0x180c5bdf1: add rsi, r10
    rsi = v9275;

    // 0x180c5be06: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6084;

    // 0x180c5be10: mov r10, qword ptr [rbp - 0x20]
    r10 = v6151;

    // 0x180c5be18: add rdx, rsi
    rdx = v9382;

    // 0x180c5be3c: mov r11, qword ptr [rbp - 0x18]
    r11 = v6468;

    // 0x180c5be44: add rdi, rsi
    rdi = v9426;

    // 0x180c5be59: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5607;

    // 0x180c5be7c: add rsi, rdi
    rsi = v9473;

    // 0x180c5be7f: imul rsi, qword ptr [rbp - 0x30]
    rsi = v9475;

    // 0x180c5be98: sub rdi, r8
    rdi = v9487;

    // 0x180c5beac: sub rdi, r9
    rdi = v9509;

    // 0x180c5beb6: sub rdi, rcx
    rdi = v9531;

    // 0x180c5beca: add rdx, qword ptr [rbp - 0x80]
    rdx = v2931;

    // 0x180c5bed1: add rdx, r8
    rdx = v9581;

    // 0x180c5bed4: add rdx, r9
    rdx = v9589;

    // 0x180c5bed7: add rdx, rcx
    rdx = v9597;

    // 0x180c5beda: add rdx, r10
    rdx = v9605;

    // 0x180c5bef4: pop rbp
    rbp = v2057;

    // 0x1803bf9c0: mov rsp, r12
    rsp = v9104;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9117;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9130;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9143;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9156;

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
    r9 = v9169;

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
    r13 = v9182;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9195;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9208;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9361;

    // 0x1803bf9d0: call r10
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint8_t*)0x7fff001fee7f = t194;
    *(uint8_t*)0x7fff001fee7e = t195;
    *(uint8_t*)0x7fff001fee7d = t196;
    *(uint8_t*)0x7fff001fee7c = t197;
    *(uint8_t*)0x7fff001fee7b = t198;
    *(uint8_t*)0x7fff001fee7a = t199;
    *(uint8_t*)0x7fff001fee79 = t200;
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
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001feebf = t208;
    *(uint8_t*)0x7fff001feebe = t209;
    *(uint8_t*)0x7fff001feebd = t210;
    *(uint8_t*)0x7fff001feebc = t211;
    *(uint8_t*)0x7fff001feebb = t212;
    *(uint8_t*)0x7fff001feeba = t213;
    *(uint8_t*)0x7fff001feeb9 = t214;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t215;
    *(uint8_t*)0x7fff001feec6 = t216;
    *(uint8_t*)0x7fff001feec5 = t217;
    *(uint8_t*)0x7fff001feec4 = t218;
    *(uint8_t*)0x7fff001feec3 = t219;
    *(uint8_t*)0x7fff001feec2 = t220;
    *(uint8_t*)0x7fff001feec1 = t221;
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
    *(uint8_t*)0x7fff001feee7 = t222;
    *(uint8_t*)0x7fff001feee6 = t223;
    *(uint8_t*)0x7fff001feee5 = t224;
    *(uint8_t*)0x7fff001feee4 = t225;
    *(uint8_t*)0x7fff001feee3 = t226;
    *(uint8_t*)0x7fff001feee2 = t227;
    *(uint8_t*)0x7fff001feee1 = t228;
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
    *(uint8_t*)0x7fff001feeff = t229;
    *(uint8_t*)0x7fff001feefe = t230;
    *(uint8_t*)0x7fff001feefd = t231;
    *(uint8_t*)0x7fff001feefc = t232;
    *(uint8_t*)0x7fff001feefb = t233;
    *(uint8_t*)0x7fff001feefa = t234;
    *(uint8_t*)0x7fff001feef9 = t235;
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
    *(uint8_t*)0x7fff001fef0f = t236;
    *(uint8_t*)0x7fff001fef0e = t237;
    *(uint8_t*)0x7fff001fef0d = t238;
    *(uint8_t*)0x7fff001fef0c = t239;
    *(uint8_t*)0x7fff001fef0b = t240;
    *(uint8_t*)0x7fff001fef0a = t241;
    *(uint8_t*)0x7fff001fef09 = t242;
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
    *(uint8_t*)0x7fff001fef37 = t243;
    *(uint8_t*)0x7fff001fef36 = t244;
    *(uint8_t*)0x7fff001fef35 = t245;
    *(uint8_t*)0x7fff001fef34 = t246;
    *(uint8_t*)0x7fff001fef33 = t247;
    *(uint8_t*)0x7fff001fef32 = t248;
    *(uint8_t*)0x7fff001fef31 = t249;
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
    *(uint8_t*)0x7fff001fef67 = t250;
    *(uint8_t*)0x7fff001fef66 = t251;
    *(uint8_t*)0x7fff001fef65 = t252;
    *(uint8_t*)0x7fff001fef64 = t253;
    *(uint8_t*)0x7fff001fef63 = t254;
    *(uint8_t*)0x7fff001fef62 = t255;
    *(uint8_t*)0x7fff001fef61 = t256;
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
    *(uint8_t*)0x7fff001fef7f = t257;
    *(uint8_t*)0x7fff001fef7e = t258;
    *(uint8_t*)0x7fff001fef7d = t259;
    *(uint8_t*)0x7fff001fef7c = t260;
    *(uint8_t*)0x7fff001fef7b = t261;
    *(uint8_t*)0x7fff001fef7a = t262;
    *(uint8_t*)0x7fff001fef79 = t263;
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
    *(uint8_t*)0x7fff001fefbf = t264;
    *(uint8_t*)0x7fff001fefbe = t265;
    *(uint8_t*)0x7fff001fefbd = t266;
    *(uint8_t*)0x7fff001fefbc = t267;
    *(uint8_t*)0x7fff001fefbb = t268;
    *(uint8_t*)0x7fff001fefba = t269;
    *(uint8_t*)0x7fff001fefb9 = t270;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180397604: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181554820: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181554831: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c5a9bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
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
    *(uint8_t*)0x7fff001feda7 = t271;
    *(uint8_t*)0x7fff001feda6 = t272;
    *(uint8_t*)0x7fff001feda5 = t273;
    *(uint8_t*)0x7fff001feda4 = t274;
    *(uint8_t*)0x7fff001feda3 = t275;
    *(uint8_t*)0x7fff001feda2 = t276;
    *(uint8_t*)0x7fff001feda1 = t277;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x180c5a9e2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t278;
    *(uint8_t*)0x7fff001fede6 = t279;
    *(uint8_t*)0x7fff001fede5 = t280;
    *(uint8_t*)0x7fff001fede4 = t281;
    *(uint8_t*)0x7fff001fede3 = t282;
    *(uint8_t*)0x7fff001fede2 = t283;
    *(uint8_t*)0x7fff001fede1 = t284;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x180c5aa0f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1c919e07b4538215;

    // 0x180c5aa16: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2861;

    // 0x180c5aa26: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1c919e07b4538216;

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
    *(uint8_t*)0x7fff001fecf7 = t285;
    *(uint8_t*)0x7fff001fecf6 = t286;
    *(uint8_t*)0x7fff001fecf5 = t287;
    *(uint8_t*)0x7fff001fecf4 = t288;
    *(uint8_t*)0x7fff001fecf3 = t289;
    *(uint8_t*)0x7fff001fecf2 = t290;
    *(uint8_t*)0x7fff001fecf1 = t291;
    *(uint64_t*)0x7fff001fecf0 = v2964;

    // 0x180c5aa86: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t292;
    *(uint8_t*)0x7fff001fecee = t293;
    *(uint8_t*)0x7fff001feced = t294;
    *(uint8_t*)0x7fff001fecec = t295;
    *(uint8_t*)0x7fff001feceb = t296;
    *(uint8_t*)0x7fff001fecea = t297;
    *(uint8_t*)0x7fff001fece9 = t298;
    *(uint64_t*)0x7fff001fece8 = v2979;

    // 0x180c5aa95: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t299;
    *(uint8_t*)0x7fff001fed9e = t300;
    *(uint8_t*)0x7fff001fed9d = t301;
    *(uint8_t*)0x7fff001fed9c = t302;
    *(uint8_t*)0x7fff001fed9b = t303;
    *(uint8_t*)0x7fff001fed9a = t304;
    *(uint8_t*)0x7fff001fed99 = t305;
    *(uint64_t*)0x7fff001fed98 = v2992;

    // 0x180c5aaa4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t306;
    *(uint8_t*)0x7fff001fed96 = t307;
    *(uint8_t*)0x7fff001fed95 = t308;
    *(uint8_t*)0x7fff001fed94 = t309;
    *(uint8_t*)0x7fff001fed93 = t310;
    *(uint8_t*)0x7fff001fed92 = t311;
    *(uint8_t*)0x7fff001fed91 = t312;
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
    *(uint8_t*)0x7fff001fedd7 = t313;
    *(uint8_t*)0x7fff001fedd6 = t314;
    *(uint8_t*)0x7fff001fedd5 = t315;
    *(uint8_t*)0x7fff001fedd4 = t316;
    *(uint8_t*)0x7fff001fedd3 = t317;
    *(uint8_t*)0x7fff001fedd2 = t318;
    *(uint8_t*)0x7fff001fedd1 = t319;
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
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x180c5ab66: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x180c5ab7a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x5e;
    *(uint8_t*)0x7fff001fee26 = 0xc6;
    *(uint8_t*)0x7fff001fee25 = 0x6c;
    *(uint8_t*)0x7fff001fee24 = 0xf6;
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x180c5ab98: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed57 = 0x97;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0x50;
    *(uint8_t*)0x7fff001fed54 = 0xa8;
    *(uint8_t*)0x7fff001fed53 = 0x6d;
    *(uint8_t*)0x7fff001fed52 = 0xa1;
    *(uint8_t*)0x7fff001fed51 = 0xe6;
    *(uint64_t*)0x7fff001fed50 = v3272;

    // 0x180c5aba8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x986acb49cb21d87a;

    // 0x180c5abb1: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3310;

    // 0x180c5abb8: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3325;

    // 0x180c5abfb: lea eax, [r8 + r14]
    *(bytes<0>*)<sym> = t320;

    // 0x180c5abff: and eax, r11d
    *(bytes<0>*)<sym> = t321;

    // 0x180c5ac02: lea r9d, [r8 + r14]
    *(bytes<0>*)<sym> = t320;

    // 0x180c5ac06: add r9d, 0x10
    *(bytes<0>*)<sym> = t322;

    // 0x180c5ac0a: and r9d, r11d
    *(bytes<0>*)<sym> = t323;

    // 0x180c5ac21: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t324;
    *(uint8_t*)0x7fff001fee06 = t325;
    *(uint8_t*)0x7fff001fee05 = t326;
    *(uint8_t*)0x7fff001fee04 = t327;
    *(uint8_t*)0x7fff001fee03 = t328;
    *(uint8_t*)0x7fff001fee02 = t329;
    *(uint8_t*)0x7fff001fee01 = t330;
    *(uint64_t*)0x7fff001fee00 = v3445;

    // 0x180c5ac27: cmp ecx, eax
    *(bytes<0>*)<sym> = t331;

    // 0x180c5ac2c: lea ecx, [rbx + rdx]
    *(bytes<0>*)<sym> = t332;

    // 0x180c5ac2f: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t333;

    // 0x180c5ac32: and edx, r11d
    *(bytes<0>*)<sym> = t334;

    // 0x180c5ac35: cmp r9d, eax
    *(bytes<0>*)<sym> = t335;

    // 0x180c5ac38: adc esi, ecx
    *(bytes<0>*)<sym> = t336;

    // 0x180c5ac43: and edi, r11d
    *(bytes<0>*)<sym> = t337;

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
    *(bytes<0>*)<sym> = t338;

    // 0x180c5ac67: cmp r13d, edx
    *(bytes<0>*)<sym> = t339;

    // 0x180c5ac71: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t340;

    // 0x180c5ac7b: mov ecx, r13d
    *(bytes<0>*)<sym> = t341;

    // 0x180c5ac7e: and ecx, ebx
    *(bytes<0>*)<sym> = t342;

    // 0x180c5ac80: or ecx, r15d
    *(bytes<0>*)<sym> = t343;

    // 0x180c5ac83: lea eax, [rcx + r10]
    *(bytes<0>*)<sym> = t344;

    // 0x180c5ac87: and eax, r11d
    *(bytes<0>*)<sym> = t345;

    // 0x180c5ac8a: cmp edi, edx
    *(bytes<0>*)<sym> = t346;

    // 0x180c5ac8c: adc r10d, ecx
    *(bytes<0>*)<sym> = t347;

    // 0x180c5aca6: and edx, r11d
    *(bytes<0>*)<sym> = t348;

    // 0x180c5acb4: xor r8d, r10d
    *(bytes<0>*)<sym> = t349;

    // 0x180c5acb7: cmp eax, edx
    *(bytes<0>*)<sym> = t350;

    // 0x180c5acbf: cmp esi, eax
    *(bytes<0>*)<sym> = t351;

    // 0x180c5acca: add ecx, r12d
    *(bytes<0>*)<sym> = t352;

    // 0x180c5accd: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t353;

    // 0x180c5acdd: movzx eax, cl
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x180c5ad22: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3864;

    // 0x180c5ad38: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t356;
    *(uint8_t*)0x7fff001fee0e = t357;
    *(uint8_t*)0x7fff001fee0d = t358;
    *(uint8_t*)0x7fff001fee0c = t359;
    *(uint8_t*)0x7fff001fee0b = t360;
    *(uint8_t*)0x7fff001fee0a = t361;
    *(uint8_t*)0x7fff001fee09 = t362;
    *(uint64_t*)0x7fff001fee08 = v3390;

    // 0x180c5ad3c: lea edx, [r8 + r14]
    *(bytes<0>*)<sym> = t363;

    // 0x180c5ad40: and edx, edi
    *(bytes<0>*)<sym> = t364;

    // 0x180c5ad42: lea r9d, [r8 + r14]
    *(bytes<0>*)<sym> = t363;

    // 0x180c5ad46: add r9d, 0x10
    *(bytes<0>*)<sym> = t365;

    // 0x180c5ad4a: and r9d, edi
    *(bytes<0>*)<sym> = t366;

    // 0x180c5ad60: cmp ecx, edx
    *(bytes<0>*)<sym> = t367;

    // 0x180c5ad6a: add ecx, r13d
    *(bytes<0>*)<sym> = t368;

    // 0x180c5ad6d: add ebx, ecx
    *(bytes<0>*)<sym> = t369;

    // 0x180c5ad75: and r14d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x180c5ad7b: cmp r9d, 0x10
    *(bytes<0>*)<sym> = t371;

    // 0x180c5ad83: add ebx, r15d
    *(bytes<0>*)<sym> = t372;

    // 0x180c5ad9d: cmp eax, r14d
    *(bytes<0>*)<sym> = t373;

    // 0x180c5ada5: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t374;

    // 0x180c5adaf: mov r11d, eax
    *(bytes<0>*)<sym> = t375;

    // 0x180c5adb2: and r11d, r13d
    *(bytes<0>*)<sym> = t376;

    // 0x180c5adb5: or r11d, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x180c5adb8: add r11d, r12d
    *(bytes<0>*)<sym> = t378;

    // 0x180c5adbb: add edi, r11d
    *(bytes<0>*)<sym> = t379;

    // 0x180c5adc1: and r14d, esi
    *(bytes<0>*)<sym> = t380;

    // 0x180c5adc7: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t381;

    // 0x180c5add1: and r12d, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x180c5add4: add r12d, edi
    *(bytes<0>*)<sym> = t383;

    // 0x180c5add7: or ebx, r12d
    *(bytes<0>*)<sym> = t384;

    // 0x180c5adf2: xor r8d, r10d
    *(bytes<0>*)<sym> = t349;

    // 0x180c5adf5: cmp edx, r14d
    *(bytes<0>*)<sym> = t385;

    // 0x180c5ae00: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t386;

    // 0x180c5ae11: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t387;

    // 0x180c5ae20: movzx eax, r15b
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x180c5ae4c: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4337;

    // 0x180c5ae85: cmp dl, al
    *(bytes<0>*)<sym> = 0xc;

    // 0x180c5ae8d: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5aed0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4539;

    // 0x180c5afb3: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t390;
    *(uint8_t*)0x7fff001fedae = t391;
    *(uint8_t*)0x7fff001fedad = t392;
    *(uint8_t*)0x7fff001fedac = t393;
    *(uint8_t*)0x7fff001fedab = t394;
    *(uint8_t*)0x7fff001fedaa = t395;
    *(uint8_t*)0x7fff001feda9 = t396;
    *(uint64_t*)0x7fff001feda8 = v4720;

    // 0x180c5afd1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v4824;

    // 0x180c5afef: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t397;
    *(uint32_t*)0x7fff001fed7c = t398;

    // 0x180c5b039: cmp r14, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x180c5b044: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t400;
    *(uint32_t*)0x7fff001fed80 = t401;

    // 0x180c5b04a: mov r10d, esi
    *(bytes<0>*)<sym> = t398;

    // 0x180c5b04d: and r10d, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x180c5b10f: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x1f;
    *(uint8_t*)0x7fff001fecfe = 0x49;
    *(uint8_t*)0x7fff001fecfd = 0xeb;
    *(uint8_t*)0x7fff001fecfc = 0x65;
    *(uint8_t*)0x7fff001fecfb = 0x80;
    *(uint8_t*)0x7fff001fecfa = 0xc0;
    *(uint8_t*)0x7fff001fecf9 = 0xf5;
    *(uint64_t*)0x7fff001fecf8 = v5190;

    // 0x180c5b19b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5224;

    // 0x180c5b1e8: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xec;
    *(uint8_t*)0x7fff001fed26 = 0x51;
    *(uint8_t*)0x7fff001fed25 = 0x42;
    *(uint8_t*)0x7fff001fed24 = 0x91;
    *(uint8_t*)0x7fff001fed23 = 0x87;
    *(uint8_t*)0x7fff001fed22 = 0x34;
    *(uint8_t*)0x7fff001fed21 = 0x6c;
    *(uint64_t*)0x7fff001fed20 = v5439;

    // 0x180c5b1fd: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5459;

    // 0x180c5b212: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t403;
    *(uint8_t*)0x7fff001fed06 = t404;
    *(uint8_t*)0x7fff001fed05 = t405;
    *(uint8_t*)0x7fff001fed04 = t406;
    *(uint8_t*)0x7fff001fed03 = t407;
    *(uint8_t*)0x7fff001fed02 = t408;
    *(uint8_t*)0x7fff001fed01 = t409;
    *(uint64_t*)0x7fff001fed00 = v5500;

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
    *(uint64_t*)0x7fff001fed70 = v5607;

    // 0x180c5b2e8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5756;

    // 0x180c5b305: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5796;

    // 0x180c5b34d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5883;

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
    *(uint64_t*)0x7fff001fed38 = v5996;

    // 0x180c5b3de: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6055;

    // 0x180c5b3ef: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x1f;
    *(uint8_t*)0x7fff001fed0e = 0xa8;
    *(uint8_t*)0x7fff001fed0d = 0x51;
    *(uint8_t*)0x7fff001fed0c = 0x4;
    *(uint8_t*)0x7fff001fed0b = 0x93;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x2f;
    *(uint64_t*)0x7fff001fed08 = v6084;

    // 0x180c5b42e: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6151;

    // 0x180c5b53e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6468;

    // 0x180c5b550: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x180c5b5b7: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x75;
    *(uint8_t*)0x7fff001fedae = 0x24;
    *(uint8_t*)0x7fff001fedad = 0x71;
    *(uint8_t*)0x7fff001fedac = 0x82;
    *(uint8_t*)0x7fff001fedab = 0x6f;
    *(uint8_t*)0x7fff001fedaa = 0x43;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v6646;

    // 0x180c5b5e9: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t410;
    *(uint8_t*)0x7fff001feda6 = t411;
    *(uint8_t*)0x7fff001feda5 = t412;
    *(uint8_t*)0x7fff001feda4 = t413;
    *(uint8_t*)0x7fff001feda3 = t414;
    *(uint8_t*)0x7fff001feda2 = t415;
    *(uint8_t*)0x7fff001feda1 = t416;
    *(uint64_t*)0x7fff001feda0 = v6698;

    // 0x180c5b657: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6820;

    // 0x180c5b6ac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6928;

    // 0x180c5b741: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x80;
    *(uint8_t*)0x7fff001fedca = 0x2f;
    *(uint8_t*)0x7fff001fedc9 = 0x22;
    *(uint64_t*)0x7fff001fedc8 = v7123;

    // 0x180c5b7f5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7338;

    // 0x180c5b89a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t417;
    *(uint8_t*)0x7fff001fed9e = t418;
    *(uint8_t*)0x7fff001fed9d = t419;
    *(uint8_t*)0x7fff001fed9c = t420;
    *(uint8_t*)0x7fff001fed9b = t421;
    *(uint8_t*)0x7fff001fed9a = t422;
    *(uint8_t*)0x7fff001fed99 = t423;
    *(uint64_t*)0x7fff001fed98 = v7510;

    // 0x180c5b8cd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x80;
    *(uint8_t*)0x7fff001fedd2 = 0x2f;
    *(uint8_t*)0x7fff001fedd1 = 0x22;
    *(uint64_t*)0x7fff001fedd0 = v7603;

    // 0x180c5b8ef: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7481;

    // 0x180c5b8f9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t424;
    *(uint8_t*)0x7fff001fed96 = t425;
    *(uint8_t*)0x7fff001fed95 = t426;
    *(uint8_t*)0x7fff001fed94 = t427;
    *(uint8_t*)0x7fff001fed93 = t428;
    *(uint8_t*)0x7fff001fed92 = t429;
    *(uint8_t*)0x7fff001fed91 = t430;
    *(uint64_t*)0x7fff001fed90 = v7659;

    // 0x180c5b982: xor r8d, r9d
    *(bytes<0>*)<sym> = t431;

    // 0x180c5b985: imul edi, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x180c5b9ae: xor r9d, r8d
    *(bytes<0>*)<sym> = t433;

    // 0x180c5b9b1: imul eax, r9d
    *(bytes<0>*)<sym> = t434;

    // 0x180c5b9b5: xor eax, edi
    *(bytes<0>*)<sym> = t435;

    // 0x180c5b9bb: mov ecx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x180c5b9ef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x80;
    *(uint8_t*)0x7fff001fedea = 0x33;
    *(uint8_t*)0x7fff001fede9 = 0xf;
    *(uint64_t*)0x7fff001fede8 = v8009;

    // 0x180c5ba14: mov edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t401;

    // 0x180c5ba1d: mov eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t398;

    // 0x180c5ba82: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8160;

    // 0x180c5ba8c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8184;

    // 0x180c5baba: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8243;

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
    *(bytes<0>*)<sym> = v8243;

    // 0x180c5bbde: cmp rsi, r15
    *(bytes<0>*)<sym> = v8296;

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
    *(uint8_t*)0x7fff001ff027 = t437;
    *(uint8_t*)0x7fff001ff026 = t438;
    *(uint8_t*)0x7fff001ff025 = t439;
    *(uint8_t*)0x7fff001ff024 = t440;
    *(uint8_t*)0x7fff001ff023 = t441;
    *(uint8_t*)0x7fff001ff022 = t442;
    *(uint8_t*)0x7fff001ff021 = t443;
    *(uint64_t*)0x7fff001ff020 = v9025;

    // 0x180c5bce0: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bcec: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c5bd0f: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x9b;
    *(uint8_t*)0x7fff001fee46 = 0x6f;
    *(uint8_t*)0x7fff001fee45 = 0xd3;
    *(uint8_t*)0x7fff001fee44 = 0xc5;
    *(uint8_t*)0x7fff001fee43 = 0xb7;
    *(uint8_t*)0x7fff001fee42 = 0xec;
    *(uint8_t*)0x7fff001fee41 = 0x44;
    *(uint64_t*)0x7fff001fee40 = v9102;

    // 0x180c5bd1a: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
    *(uint64_t*)0x7fff001fee48 = v9117;

    // 0x180c5bd26: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9130;

    // 0x180c5bd2f: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x80;
    *(uint8_t*)0x7fff001feeba = 0x2f;
    *(uint8_t*)0x7fff001feeb9 = 0x22;
    *(uint64_t*)0x7fff001feeb8 = v9143;

    // 0x180c5bd38: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9156;

    // 0x180c5bd44: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x2f;
    *(uint8_t*)0x7fff001fef09 = 0x22;
    *(uint64_t*)0x7fff001fef08 = v9169;

    // 0x180c5bd53: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t451;
    *(uint8_t*)0x7fff001fef7e = t452;
    *(uint8_t*)0x7fff001fef7d = t453;
    *(uint8_t*)0x7fff001fef7c = t454;
    *(uint8_t*)0x7fff001fef7b = t455;
    *(uint8_t*)0x7fff001fef7a = t456;
    *(uint8_t*)0x7fff001fef79 = t457;
    *(uint64_t*)0x7fff001fef78 = v9182;

    // 0x180c5bd5f: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0x33;
    *(uint8_t*)0x7fff001fefb1 = 0xf;
    *(uint64_t*)0x7fff001fefb0 = v9195;

    // 0x180c5bd6e: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t458;
    *(uint8_t*)0x7fff001fefbe = t459;
    *(uint8_t*)0x7fff001fefbd = t460;
    *(uint8_t*)0x7fff001fefbc = t461;
    *(uint8_t*)0x7fff001fefbb = t462;
    *(uint8_t*)0x7fff001fefba = t463;
    *(uint8_t*)0x7fff001fefb9 = t464;
    *(uint64_t*)0x7fff001fefb8 = v9208;

    // 0x180c5bd7a: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9221;

    // 0x180c5bd86: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9234;

    // 0x180c5bdf4: mov qword ptr [r12 + 0x190], rsi
    *(uint8_t*)0x7fff001fefd7 = 0xb1;
    *(uint8_t*)0x7fff001fefd6 = 0x7f;
    *(uint8_t*)0x7fff001fefd5 = 0x1b;
    *(uint8_t*)0x7fff001fefd4 = 0xdb;
    *(uint8_t*)0x7fff001fefd3 = 0x59;
    *(uint8_t*)0x7fff001fefd2 = 0x54;
    *(uint8_t*)0x7fff001fefd1 = 0x55;
    *(uint64_t*)0x7fff001fefd0 = v9361;

    // 0x180c5be47: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x84;
    *(uint8_t*)0x7fff001fefde = 0x6f;
    *(uint8_t*)0x7fff001fefdd = 0x54;
    *(uint8_t*)0x7fff001fefdc = 0xa;
    *(uint8_t*)0x7fff001fefdb = 0xe5;
    *(uint8_t*)0x7fff001fefda = 0x72;
    *(uint8_t*)0x7fff001fefd9 = 0xb7;
    *(uint64_t*)0x7fff001fefd8 = v9440;

    // 0x1803bf9c3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x1803bf9c8;

    // 0x1803bf9d0: call r10
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x1803bf9d3;

    // 0xb17f1bdb59549924: add byte ptr [rax], al
    *(uint8_t*)0x180330f38 = 0x68;
```
