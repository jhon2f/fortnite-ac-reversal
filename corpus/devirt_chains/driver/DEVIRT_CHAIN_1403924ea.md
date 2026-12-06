# Devirtualized pseudocode — chain driver_1403924ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403924ea` |
| seed | `0x33e5526a167f39d5` |
| insns_emulated | `3648` |
| expected_insns | `1162` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1111 |
| raw mem_writes | 6229 |
| stmts after lifting | 2650 |
| constant-only writes before fold | 1266 |
| constant-only writes after fold  | 1266 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 646 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x7fff001ff048
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258ba
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2829)
    t2 = (v2859 * v2830)
    t3 = (v2928 - v2861)
    t4 = (v2944 + v2861)
    t5 = (v3042 * v2865)
    t6 = (v3056 - v3044)
    t7 = (v3072 + v3044)
    t8 = (v3199 * v2865)
    t9 = (v3205 - v3201)
   t10 = (v3201 + v3238)
   t11 = (v3143 * v2865)
   t12 = (v3151 - v3276)
   t13 = (v3276 + v3126)
   t14 = (v3411 - v3356)
   t15 = (v3424 - v3022)
   t16 = (v3403 + v3432)
   t17 = (v3456 + v3448)
   t18 = (v3356 + v3022)
   t19 = (v3535 * v3280)
   t20 = (v3537 - v3572)
   t21 = (v3572 + v3518)
   t22 = (v3547 - v3595)
   t23 = (v3637 + v3629)
   t24 = (v3595 + v2792)
   t25 = (v3780 ^ v3778)
   t26 = (v3784 * v3778)
   t27 = (v3795 >> 0x3c)
   t28 = (v3804 >> 0x20)
   t29 = (v3806 >> (zext<64>(extract<7:0>(v3797)) & 0x3f))
   t30 = (v3822 ^ v3820)
   t31 = (v3824 * v3820)
   t32 = (v3835 >> 0x3c)
   t33 = (v3844 >> 0x20)
   t34 = (v3846 >> (zext<64>(extract<7:0>(v3837)) & 0x3f))
   t35 = (v3813 ^ v3791)
   t36 = (v3860 * v3778)
   t37 = (v3853 ^ v3831)
   t38 = (v3871 * v3820)
   t39 = (v3878 ^ v3867)
   t40 = (v3889 + v3882)
   t41 = (v3901 ^ v3899)
   t42 = (v3903 * v3899)
   t43 = (v3914 >> 0x3c)
   t44 = (v3923 >> 0x20)
   t45 = (v3925 >> (zext<64>(extract<7:0>(v3916)) & 0x3f))
   t46 = (v3932 ^ v3910)
   t47 = (v3939 * v3899)
   t48 = (v3946 ^ v3867)
   t49 = (v3957 ^ v3950)
   t50 = (v3968 ^ v3966)
   t51 = (v3970 * v3966)
   t52 = (v3981 >> 0x3c)
   t53 = (v3990 >> 0x20)
   t54 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t55 = (v3999 ^ v3977)
   t56 = (v4006 * v3966)
   t57 = (v4013 ^ v3867)
   t58 = (v4024 ^ v4017)
   t59 = (v4026 | v3959)
   t60 = concat(0x0, ((v4045 == 1) ? 0x1 : 0x0))
   t61 = (v4051 ^ v4049)
   t62 = (v4053 * v4049)
   t63 = (v4064 >> 0x3c)
   t64 = (v4073 >> 0x20)
   t65 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
   t66 = (v4082 ^ v4060)
   t67 = (v4089 * v4049)
   t68 = (v4096 ^ v3867)
   t69 = concat(0x0, ((v4115 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4121)
   t71 = (v3891 * v4122)
   t72 = (v4144 - v4140)
   t73 = (v4146 * v3280)
   t74 = (v4154 + v4140)
   t75 = (v4168 ^ v4166)
   t76 = (v4170 * v4166)
   t77 = (v4181 >> 0x3c)
   t78 = (v4190 >> 0x20)
   t79 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
   t80 = (v4199 ^ v4177)
   t81 = (v4215 ^ v4213)
   t82 = (v4217 * v4213)
   t83 = (v4228 >> 0x3c)
   t84 = (v4237 >> 0x20)
   t85 = (v4239 >> (zext<64>(extract<7:0>(v4230)) & 0x3f))
   t86 = (v4206 * v4166)
   t87 = (v4246 ^ v4224)
   t88 = (v4257 * v4213)
   t89 = (v4264 ^ v4253)
   t90 = (v4277 ^ v4275)
   t91 = (v4279 * v4275)
   t92 = (v4290 >> 0x3c)
   t93 = (v4299 >> 0x20)
   t94 = (v4301 >> (zext<64>(extract<7:0>(v4292)) & 0x3f))
   t95 = (v4315 ^ v4268)
   t96 = (v4308 ^ v4286)
   t97 = (v4337 * v4275)
   t98 = (v4344 ^ v4253)
   t99 = (v4355 ^ v4348)
  t100 = (v4379 ^ v4377)
  t101 = (v4394 * v4377)
  t102 = (v4405 >> 0x3c)
  t103 = (v4414 >> 0x20)
  t104 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
  t105 = (v4423 ^ v4401)
  t106 = (v4430 * v4377)
  t107 = (v4437 ^ v4253)
  t108 = (v4448 ^ v4441)
  t109 = (v4516 - v4158)
  t110 = (v4530 | v4324)
  t111 = (v4532 | v4457)
  t112 = concat(0x0, ((v4551 == 1) ? 0x1 : 0x0))
  t113 = (v4557 ^ v4555)
  t114 = (v4559 * v4555)
  t115 = (v4570 >> 0x3c)
  t116 = (v4579 >> 0x20)
  t117 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
  t118 = (v4588 ^ v4566)
  t119 = (v4595 * v4555)
  t120 = (v4602 ^ v4253)
  t121 = (v4624 - v4158)
  t122 = (v4686 + v4634)
  t123 = (v5076 - v4158)
  t124 = (v5102 + v5094)
  t125 = (v5352 - v5344)
  t126 = (v5663 - v5655)
  t127 = (v4158 + v5395)
  t128 = (v5705 + v5697)
  t129 = (v5810 * v5408)
  t130 = (v5824 * v5828)
  t131 = (v5408 - v5834)
  t132 = (v5878 - v5834)
  t133 = (v5826 - v5935)
  t134 = (v5996 - v5998)
  t135 = (v6039 * v6000)
  t136 = -(v5998)
  t137 = (v5998 + v6057)
  t138 = (v6063 - v6057)
  t139 = (v6000 - v6057)
  t140 = zext<?>(v6234)
  t141 = zext<?>(v6253)
  t142 = (v6261 | v4317)
  t143 = (v6263 | v4357)
  t144 = concat(extract<63:8>(v6285), ((v6290 == 0) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v6285), (((v6290 == 0) ? 0x1 : 0x0) | 0x1))
  t146 = zext<?>(v6302)
  t147 = zext<?>(v6305)
  t148 = zext<?>(v6340)
  t149 = (v6368 * v6348)
  t150 = (v6372 + v5779)
  t151 = zext<?>(v6399)
  t152 = zext<?>(v6407)
  t153 = zext<?>(v6422)
  t154 = zext<?>(v6425)
  t155 = zext<?>(v6433)
  t156 = (v6448 >> 0x15)
  t157 = zext<?>(v6457)
  t158 = zext<?>(v6460)
  t159 = zext<?>(v6488)
  t160 = zext<?>(v6491)
  t161 = concat(0x0, (((~(v6525) & ~(v6529)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v6553)
  t163 = (v6554 << 0x15)
  t164 = zext<?>(v6580)
  t165 = zext<?>(v6588)
  t166 = (v6596 >> 0x2a)
  t167 = zext<?>(v6605)
  t168 = zext<?>(v6608)
  t169 = zext<?>(v6630)
  t170 = zext<?>(v6633)
  t171 = concat(0x0, (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6729)
  t173 = zext<?>(v6738)
  t174 = concat(0x0, ((v6759 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6763)
  t176 = zext<?>(v6766)
  t177 = zext<?>(v6774)
  t178 = zext<?>(v6800)
  t179 = (v6801 << 0x2a)
  t180 = (v6571 & v6818)
  t181 = (v6820 | v6811)
  t182 = (v6397 >> 0x3f)
  t183 = zext<?>(v6850)
  t184 = concat(extract<63:8>(v6851), extract<7:0>(v6834))
  t185 = concat(extract<63:8>(v6860), (extract<7:0>(v6860) ^ extract<7:0>(v6834)))
  t186 = zext<?>(v6876)
  t187 = zext<?>(v6884)
  t188 = concat(0x0, (extract<7:0>(v6860) ^ extract<7:0>(v6834)))
  t189 = concat(0x1fff, (((~(v6958) & ~(v6962)) == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((v6759 == 1) ? 0x1 : 0x0) & v6726))
  t191 = concat(0x0, ((((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0) | (((v6759 == 1) ? 0x1 : 0x0) & v6726)))
  t192 = zext<?>(v6980)
  t193 = zext<?>(v6989)
  t194 = concat(0x0, ((v7003 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, (((v7003 == 1) ? 0x1 : 0x0) & ((((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0) | (((v6759 == 1) ? 0x1 : 0x0) & v6726))))
  t196 = concat(0x0, ((((v7003 == 1) ? 0x1 : 0x0) & ((((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0) | (((v6759 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v6958) & ~(v6962)) == 1) ? 0x1 : 0x0)))
  t197 = concat(0x0, (((((v7003 == 1) ? 0x1 : 0x0) & ((((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0) | (((v6759 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v6958) & ~(v6962)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6860) ^ extract<7:0>(v6834))))
  t198 = zext<?>(v7029)
  t199 = (v7030 << 0x3f)
  t200 = ((extract<0:0>((v6827 >> 0x3f)) == 0) ? v6827 : (v6827 & (v6827 - 0x8000000000000000)))
  t201 = (v7040 | v7032)
  t202 = (v7049 * v7051)
  t203 = (v7053 - v7042)
  t204 = (v7065 * v3280)
  t205 = (v7042 + v7067)
  t206 = (v7051 - v7082)
  t207 = zext<?>(v7115)
  t208 = zext<?>(v7118)
  t209 = zext<?>(v7126)
  t210 = zext<?>(v7137)
  t211 = zext<?>(v7140)
  t212 = zext<?>(v7148)
  t213 = zext<?>(v7157)
  t214 = zext<?>(v7166)
  t215 = zext<?>(v7175)
  t216 = (v7183 >> 0x15)
  t217 = (v7192 >> 0x14)
  t218 = zext<?>(v7201)
  t219 = concat(0x0, ((v7218 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, (((~(v7242) & ~(v7246)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v7250)
  t222 = zext<?>(v7261)
  t223 = zext<?>(v7266)
  t224 = zext<?>(v7275)
  t225 = (v7276 << 0x15)
  t226 = (v7176 | v7286)
  t227 = zext<?>(v7302)
  t228 = zext<?>(v7310)
  t229 = (v7318 >> 0x2a)
  t230 = (v7113 >> 0x29)
  t231 = zext<?>(v7334)
  t232 = concat(0x0, ((v7351 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, ((v7371 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7375)
  t235 = zext<?>(v7378)
  t236 = zext<?>(v7386)
  t237 = zext<?>(v7394)
  t238 = zext<?>(v7404)
  t239 = zext<?>(v7413)
  t240 = concat(0x0, ((v7434 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7438)
  t242 = zext<?>(v7441)
  t243 = concat(0x0, (((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v7483)
  t245 = (v7293 & v7492)
  t246 = zext<?>(v7501)
  t247 = zext<?>(v7511)
  t248 = zext<?>(v7518)
  t249 = zext<?>(v7526)
  t250 = zext<?>(v7535)
  t251 = zext<?>(v7544)
  t252 = (v7536 << 0x2a)
  t253 = (v7494 | v7552)
  t254 = (v7566 >> 0x3f)
  t255 = concat(extract<63:8>(v7568), (extract<7:0>(v7568) ^ v6220))
  t256 = concat(0x552, ((v7584 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, (((v7371 == 1) ? 0x1 : 0x0) & v7230))
  t258 = concat(0x0, (((v7351 == 1) ? 0x1 : 0x0) | (((v7371 == 1) ? 0x1 : 0x0) & v7230)))
  t259 = concat(extract<63:8>(v7484), ((v7611 == 1) ? 0x1 : 0x0))
  t260 = concat(extract<63:8>(v7484), (((v7611 == 1) ? 0x1 : 0x0) & (((v7351 == 1) ? 0x1 : 0x0) | (((v7371 == 1) ? 0x1 : 0x0) & v7230))))
  t261 = concat(extract<63:8>(v7484), ((((v7611 == 1) ? 0x1 : 0x0) & (((v7351 == 1) ? 0x1 : 0x0) | (((v7371 == 1) ? 0x1 : 0x0) & v7230))) | ((v7584 == 1) ? 0x1 : 0x0)))
  t262 = concat(extract<63:8>(v7484), (((((v7611 == 1) ? 0x1 : 0x0) & (((v7351 == 1) ? 0x1 : 0x0) | (((v7371 == 1) ? 0x1 : 0x0) & v7230))) | ((v7584 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7568) ^ v6220)))
  t263 = concat(0x0, (((v7434 == 1) ? 0x1 : 0x0) & v7401))
  t264 = concat(0x0, ((((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0) | (((v7434 == 1) ? 0x1 : 0x0) & v7401)))
  t265 = zext<?>(v7650)
  t266 = zext<?>(v7658)
  t267 = concat(0x0, ((v7672 == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, (((v7672 == 1) ? 0x1 : 0x0) & ((((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0) | (((v7434 == 1) ? 0x1 : 0x0) & v7401))))
  t269 = concat(0x0, (((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0))
  t270 = concat(0x0, ((((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0) | (((v7672 == 1) ? 0x1 : 0x0) & ((((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0) | (((v7434 == 1) ? 0x1 : 0x0) & v7401)))))
  t271 = concat(0x0, (((((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0) | (((v7672 == 1) ? 0x1 : 0x0) & ((((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0) | (((v7434 == 1) ? 0x1 : 0x0) & v7401)))) ^ (((((v7611 == 1) ? 0x1 : 0x0) & (((v7351 == 1) ? 0x1 : 0x0) | (((v7371 == 1) ? 0x1 : 0x0) & v7230))) | ((v7584 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7568) ^ v6220))))
  t272 = concat(0x0, ~((((((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0) | (((v7672 == 1) ? 0x1 : 0x0) & ((((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0) | (((v7434 == 1) ? 0x1 : 0x0) & v7401)))) ^ (((((v7611 == 1) ? 0x1 : 0x0) & (((v7351 == 1) ? 0x1 : 0x0) | (((v7371 == 1) ? 0x1 : 0x0) & v7230))) | ((v7584 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7568) ^ v6220)))))
  t273 = zext<?>(v7777)
  t274 = (v7778 << 0x3f)
  t275 = ((extract<0:0>((v7559 >> 0x3f)) == 0) ? v7559 : (v7559 & (v7559 - 0x8000000000000000)))
  t276 = (v7788 - v7082)
  t277 = (v7790 + v7780)
  t278 = (v7057 - v7818)
  t279 = (v7916 - v7918)
  t280 = (v7920 + v7928)
  t281 = (v7957 * v7930)
  t282 = (v7949 - v7959)
  t283 = (v7971 + v7963)
  t284 = (v7930 - v7959)
  t285 = (v7959 + v3238)
  t286 = (v8062 * v8073)
  t287 = (v8228 - v7914)
  t288 = (v8224 - v7914)
  t289 = (v8259 * v8230)
  t290 = (v8249 - v8266)
  t291 = (v8278 + v8270)
  t292 = (v8342 + v8334)
  t293 = (v8398 * v4122)
  t294 = (v8400 + v8404)
  t295 = (v8406 * v3280)
  t296 = (v8400 - v8408)
  t297 = (v8420 + v8412)
  t298 = (v8442 + v8434)
  t299 = (v8479 + v8471)
  t300 = (v8501 + v8493)
  t301 = (v8515 + v8404)
  t302 = (v8543 * v8535)
  t303 = (v8560 - v8545)
  t304 = (v8535 - v8545)
  t305 = (v8627 + v8266)
  t306 = (v8639 - v8629)
  t307 = (v8793 * v4122)
  t308 = (v8795 + v3022)
  t309 = (v8799 + v8408)
  t310 = (v8847 + v5749)
  t311 = (v8863 + v8855)
  t312 = (v9039 * v9037)
  t313 = (v9045 >> 0x20)
  t314 = (v9054 >> 0x3c)
  t315 = (v9047 >> (zext<64>(extract<7:0>(v9056)) & 0x3f))
  t316 = (v9063 ^ v9041)
  t317 = (v9072 * v9037)
  t318 = (v9079 ^ v9033)
  t319 = (v9035 << 0x30)
  t320 = (v9090 | v8929)
  t321 = (v9104 * v9083)
  t322 = -(v9106)
  t323 = (v9122 * v9083)
  t324 = (v9128 ^ v9033)
  t325 = (v9130 ^ v9124)
  t326 = (v9144 * v9083)
  t327 = (v9150 - v9146)
  t328 = extract<63:56>(v2048)
  t329 = extract<55:48>(v2048)
  t330 = extract<47:40>(v2048)
  t331 = extract<39:32>(v2048)
  t332 = extract<31:24>(v2048)
  t333 = extract<23:16>(v2048)
  t334 = extract<15:8>(v2048)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2054)
  t343 = extract<55:48>(v2054)
  t344 = extract<47:40>(v2054)
  t345 = extract<39:32>(v2054)
  t346 = extract<31:24>(v2054)
  t347 = extract<23:16>(v2054)
  t348 = extract<15:8>(v2054)
  t349 = extract<63:56>(v2058)
  t350 = extract<55:48>(v2058)
  t351 = extract<47:40>(v2058)
  t352 = extract<39:32>(v2058)
  t353 = extract<31:24>(v2058)
  t354 = extract<23:16>(v2058)
  t355 = extract<15:8>(v2058)
  t356 = extract<63:56>(v2056)
  t357 = extract<55:48>(v2056)
  t358 = extract<47:40>(v2056)
  t359 = extract<39:32>(v2056)
  t360 = extract<31:24>(v2056)
  t361 = extract<23:16>(v2056)
  t362 = extract<15:8>(v2056)
  t363 = extract<63:56>(v2051)
  t364 = extract<55:48>(v2051)
  t365 = extract<47:40>(v2051)
  t366 = extract<39:32>(v2051)
  t367 = extract<31:24>(v2051)
  t368 = extract<23:16>(v2051)
  t369 = extract<15:8>(v2051)
  t370 = extract<63:56>(v2053)
  t371 = extract<55:48>(v2053)
  t372 = extract<47:40>(v2053)
  t373 = extract<39:32>(v2053)
  t374 = extract<31:24>(v2053)
  t375 = extract<23:16>(v2053)
  t376 = extract<15:8>(v2053)
  t377 = extract<63:56>(v2055)
  t378 = extract<55:48>(v2055)
  t379 = extract<47:40>(v2055)
  t380 = extract<39:32>(v2055)
  t381 = extract<31:24>(v2055)
  t382 = extract<23:16>(v2055)
  t383 = extract<15:8>(v2055)
  t384 = extract<63:56>(v2057)
  t385 = extract<55:48>(v2057)
  t386 = extract<47:40>(v2057)
  t387 = extract<39:32>(v2057)
  t388 = extract<31:24>(v2057)
  t389 = extract<23:16>(v2057)
  t390 = extract<15:8>(v2057)
  t391 = extract<63:56>(v2403)
  t392 = extract<55:48>(v2403)
  t393 = extract<47:40>(v2403)
  t394 = extract<39:32>(v2403)
  t395 = extract<31:24>(v2403)
  t396 = extract<23:16>(v2403)
  t397 = extract<15:8>(v2403)
  t398 = extract<63:56>(v2059)
  t399 = extract<55:48>(v2059)
  t400 = extract<47:40>(v2059)
  t401 = extract<39:32>(v2059)
  t402 = extract<31:24>(v2059)
  t403 = extract<23:16>(v2059)
  t404 = extract<15:8>(v2059)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v2794)
  t413 = extract<55:48>(v2794)
  t414 = extract<47:40>(v2794)
  t415 = extract<39:32>(v2794)
  t416 = extract<31:24>(v2794)
  t417 = extract<23:16>(v2794)
  t418 = extract<15:8>(v2794)
  t419 = (extract<31:0>(v2794) >> 0x1f)
  t420 = extract<63:56>(v2964)
  t421 = extract<55:48>(v2964)
  t422 = extract<47:40>(v2964)
  t423 = extract<39:32>(v2964)
  t424 = extract<31:24>(v2964)
  t425 = extract<23:16>(v2964)
  t426 = extract<15:8>(v2964)
  t427 = extract<63:56>(v3105)
  t428 = extract<55:48>(v3105)
  t429 = extract<47:40>(v3105)
  t430 = extract<39:32>(v3105)
  t431 = extract<31:24>(v3105)
  t432 = extract<23:16>(v3105)
  t433 = extract<15:8>(v3105)
  t434 = extract<63:56>(v3257)
  t435 = extract<55:48>(v3257)
  t436 = extract<47:40>(v3257)
  t437 = extract<39:32>(v3257)
  t438 = extract<31:24>(v3257)
  t439 = extract<23:16>(v3257)
  t440 = extract<15:8>(v3257)
  t441 = extract<63:56>(v3497)
  t442 = extract<55:48>(v3497)
  t443 = extract<47:40>(v3497)
  t444 = extract<39:32>(v3497)
  t445 = extract<31:24>(v3497)
  t446 = extract<23:16>(v3497)
  t447 = extract<15:8>(v3497)
  t448 = extract<63:56>(v3280)
  t449 = extract<55:48>(v3280)
  t450 = extract<47:40>(v3280)
  t451 = extract<39:32>(v3280)
  t452 = extract<31:24>(v2829)
  t453 = extract<23:16>(v2829)
  t454 = extract<15:8>(v2829)
  t455 = extract<63:56>(v3678)
  t456 = extract<55:48>(v3678)
  t457 = extract<47:40>(v3678)
  t458 = extract<39:32>(v3678)
  t459 = extract<31:24>(v3678)
  t460 = extract<23:16>(v3678)
  t461 = extract<15:8>(v3678)
  t462 = (v4100 - v4107)
  t463 = (extract<31:0>(v4119) & extract<31:0>(v4047))
  t464 = extract<63:56>(v4122)
  t465 = extract<55:48>(v4122)
  t466 = extract<47:40>(v4122)
  t467 = extract<39:32>(v4122)
  t468 = extract<31:24>(v4121)
  t469 = extract<23:16>(v4121)
  t470 = extract<15:8>(v4121)
  t471 = extract<63:56>(v4317)
  t472 = extract<55:48>(v4317)
  t473 = extract<47:40>(v4317)
  t474 = extract<39:32>(v4317)
  t475 = extract<31:24>(v4317)
  t476 = extract<23:16>(v4317)
  t477 = extract<15:8>(v4317)
  t478 = extract<63:56>(v4357)
  t479 = extract<55:48>(v4357)
  t480 = extract<47:40>(v4357)
  t481 = extract<39:32>(v4357)
  t482 = extract<31:24>(v4357)
  t483 = extract<23:16>(v4357)
  t484 = extract<15:8>(v4357)
  t485 = extract<63:56>(v3782)
  t486 = extract<55:48>(v3782)
  t487 = extract<47:40>(v3782)
  t488 = extract<39:32>(v3782)
  t489 = extract<31:24>(v3782)
  t490 = extract<23:16>(v3782)
  t491 = extract<15:8>(v3782)
  t492 = extract<63:56>(v4450)
  t493 = extract<55:48>(v4450)
  t494 = extract<47:40>(v4450)
  t495 = extract<39:32>(v4450)
  t496 = extract<31:24>(v4450)
  t497 = extract<23:16>(v4450)
  t498 = extract<15:8>(v4450)
  t499 = extract<63:56>(v4606)
  t500 = extract<55:48>(v4606)
  t501 = extract<47:40>(v4606)
  t502 = extract<39:32>(v4606)
  t503 = extract<31:24>(v4606)
  t504 = extract<23:16>(v4606)
  t505 = extract<15:8>(v4606)
  t506 = extract<63:56>(v5410)
  t507 = extract<55:48>(v5410)
  t508 = extract<47:40>(v5410)
  t509 = extract<39:32>(v5410)
  t510 = extract<31:24>(v5410)
  t511 = extract<23:16>(v5410)
  t512 = extract<15:8>(v5410)
  t513 = extract<63:56>(v5423)
  t514 = extract<55:48>(v5423)
  t515 = extract<47:40>(v5423)
  t516 = extract<39:32>(v5423)
  t517 = extract<31:24>(v5423)
  t518 = extract<23:16>(v5423)
  t519 = extract<15:8>(v5423)
  t520 = extract<63:56>(v5436)
  t521 = extract<55:48>(v5436)
  t522 = extract<47:40>(v5436)
  t523 = extract<39:32>(v5436)
  t524 = extract<31:24>(v5436)
  t525 = extract<23:16>(v5436)
  t526 = extract<15:8>(v5436)
  t527 = extract<63:56>(v5449)
  t528 = extract<55:48>(v5449)
  t529 = extract<47:40>(v5449)
  t530 = extract<39:32>(v5449)
  t531 = extract<31:24>(v5449)
  t532 = extract<23:16>(v5449)
  t533 = extract<15:8>(v5449)
  t534 = extract<63:56>(v5462)
  t535 = extract<55:48>(v5462)
  t536 = extract<47:40>(v5462)
  t537 = extract<39:32>(v5462)
  t538 = extract<31:24>(v5462)
  t539 = extract<23:16>(v5462)
  t540 = extract<15:8>(v5462)
  t541 = extract<63:56>(v5475)
  t542 = extract<55:48>(v5475)
  t543 = extract<47:40>(v5475)
  t544 = extract<39:32>(v5475)
  t545 = extract<31:24>(v5475)
  t546 = extract<23:16>(v5475)
  t547 = extract<15:8>(v5475)
  t548 = extract<63:56>(v5488)
  t549 = extract<55:48>(v5488)
  t550 = extract<47:40>(v5488)
  t551 = extract<39:32>(v5488)
  t552 = extract<31:24>(v5488)
  t553 = extract<23:16>(v5488)
  t554 = extract<15:8>(v5488)
  t555 = extract<63:56>(v5749)
  t556 = extract<55:48>(v5749)
  t557 = extract<47:40>(v5749)
  t558 = extract<39:32>(v5749)
  t559 = extract<31:24>(v5749)
  t560 = extract<23:16>(v5749)
  t561 = extract<15:8>(v5749)
  t562 = extract<63:56>(v5977)
  t563 = extract<55:48>(v5977)
  t564 = extract<47:40>(v5977)
  t565 = extract<39:32>(v5977)
  t566 = extract<31:24>(v5977)
  t567 = extract<23:16>(v5977)
  t568 = extract<15:8>(v5977)
  t569 = extract<63:56>(v6008)
  t570 = extract<55:48>(v6008)
  t571 = extract<47:40>(v6008)
  t572 = extract<39:32>(v6008)
  t573 = extract<63:56>(v6039)
  t574 = extract<55:48>(v6039)
  t575 = extract<47:40>(v6039)
  t576 = extract<39:32>(v6039)
  t577 = extract<63:56>(v6121)
  t578 = extract<55:48>(v6121)
  t579 = extract<47:40>(v6121)
  t580 = extract<39:32>(v6121)
  t581 = extract<31:24>(v6121)
  t582 = extract<23:16>(v6121)
  t583 = extract<15:8>(v6121)
  t584 = (0x17 & v2829)
  t585 = (0x17 & v6234)
  t586 = (((v6290 == 0) ? 0x1 : 0x0) | 0x1)
  t587 = zext<?>(v6301)
  t588 = (v6302 & v6253)
  t589 = (0x1 & v6305)
  t590 = extract<63:56>(v6348)
  t591 = extract<55:48>(v6348)
  t592 = extract<47:40>(v6348)
  t593 = extract<39:32>(v6348)
  t594 = extract<31:24>(v6340)
  t595 = extract<23:16>(v6340)
  t596 = extract<15:8>(v6340)
  t597 = extract<63:56>(v6376)
  t598 = extract<55:48>(v6376)
  t599 = extract<47:40>(v6376)
  t600 = extract<39:32>(v6376)
  t601 = extract<31:24>(v6376)
  t602 = extract<23:16>(v6376)
  t603 = extract<15:8>(v6376)
  t604 = extract<31:0>(v6397)
  t605 = (v6422 & 0x1fffff)
  t606 = (v6407 & 0x1fffff)
  t607 = extract<31:0>(v6450)
  t608 = (v6457 & 0x1fffff)
  t609 = -(v6433)
  t610 = -(extract<31:0>(v6531))
  t611 = (v6488 & 0x1fffff)
  t612 = (v6553 & 0x1fffff)
  t613 = extract<31:0>(v6598)
  t614 = (v6605 & 0x1fffff)
  t615 = extract<31:24>(v6608)
  t616 = extract<23:16>(v6608)
  t617 = extract<15:8>(v6608)
  t618 = (v6588 - v6580)
  t619 = extract<31:0>(v6531)
  t620 = (v6491 + extract<31:0>(v6531))
  t621 = -(v6729)
  t622 = (v6738 & 0x1fffff)
  t623 = extract<31:0>(v6761)
  t624 = (v6763 & extract<31:0>(v6531))
  t625 = (v6766 | extract<31:0>(v6720))
  t626 = -(v6774)
  t627 = extract<31:0>(v6834)
  t628 = (v6630 & 0x1fffff)
  t629 = (v6800 & 0x1fffff)
  t630 = (v6884 - v6876)
  t631 = (v6774 + v6633)
  t632 = -(v6980)
  t633 = (v6989 & 0x1fffff)
  t634 = (((((v7003 == 1) ? 0x1 : 0x0) & ((((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0) | (((v6759 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v6958) & ~(v6962)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6860) ^ extract<7:0>(v6834)))
  t635 = zext<?>(v7028)
  t636 = extract<63:56>(v7067)
  t637 = extract<55:48>(v7067)
  t638 = extract<47:40>(v7067)
  t639 = extract<39:32>(v7067)
  t640 = extract<31:24>(v7067)
  t641 = extract<23:16>(v7067)
  t642 = extract<15:8>(v7067)
  t643 = extract<31:0>(v7113)
  t644 = (v7115 & 0x6e495)
  t645 = (v7118 + v7118)
  t646 = extract<31:0>((v7113 + v7135))
  t647 = (v7137 & 0x1fffff)
  t648 = -(v7126)
  t649 = (v7148 + extract<31:0>(v7113))
  t650 = (v7157 + 0x16e495)
  t651 = (v7166 & 0x1fffff)
  t652 = (extract<31:0>(v7194) & 0x1f3c9f)
  t653 = (v7140 - 0x16e495)
  t654 = extract<31:0>(v7224)
  t655 = (v7175 - v7140)
  t656 = (extract<31:0>(v7185) + extract<31:0>(v7224))
  t657 = extract<31:0>((v7251 + v7259))
  t658 = (v7261 - v7201)
  t659 = (v7266 - extract<31:0>(v7248))
  t660 = (v7261 & 0x1fffff)
  t661 = (v7275 & 0x1fffff)
  t662 = (extract<31:0>(v7327) & 0xaa478)
  t663 = (v7302 - 0xf9e4f)
  t664 = (v7250 & 0x1fffff)
  t665 = extract<31:0>(v7373)
  t666 = (v7375 & extract<31:0>(v7224))
  t667 = (v7378 | extract<31:0>(v7357))
  t668 = extract<31:0>(v7248)
  t669 = (v7201 + extract<31:0>(v7248))
  t670 = -(v7404)
  t671 = (v7413 & 0x1fffff)
  t672 = extract<31:0>(v7436)
  t673 = (v7438 & v7394)
  t674 = (v7310 - v7302)
  t675 = (v7386 + extract<31:0>(v7320))
  t676 = (v7441 | extract<31:0>(v7464))
  t677 = extract<31:0>((v7484 + v7509))
  t678 = (v7511 & 0x1fffff)
  t679 = (v7511 - v7334)
  t680 = (v7526 - v7501)
  t681 = (0x1fffff & v7535)
  t682 = (v7518 - 0x5523c)
  t683 = (v7483 & 0x1fffff)
  t684 = (v7501 | v7334)
  t685 = -(v7650)
  t686 = (v7658 & 0x1fffff)
  t687 = (v7544 - v7518)
  t688 = extract<63:56>(v7693)
  t689 = extract<55:48>(v7693)
  t690 = extract<47:40>(v7693)
  t691 = extract<39:32>(v7693)
  t692 = extract<31:24>(v7693)
  t693 = extract<23:16>(v7693)
  t694 = extract<15:8>(v7693)
  t695 = extract<63:56>(v7706)
  t696 = extract<55:48>(v7706)
  t697 = extract<47:40>(v7706)
  t698 = extract<39:32>(v7706)
  t699 = extract<31:24>(v7706)
  t700 = extract<23:16>(v7706)
  t701 = extract<15:8>(v7706)
  t702 = extract<63:56>(v7719)
  t703 = extract<55:48>(v7719)
  t704 = extract<47:40>(v7719)
  t705 = extract<39:32>(v7719)
  t706 = extract<31:24>(v7719)
  t707 = extract<23:16>(v7719)
  t708 = extract<15:8>(v7719)
  t709 = extract<63:56>(v7745)
  t710 = extract<55:48>(v7745)
  t711 = extract<47:40>(v7745)
  t712 = extract<39:32>(v7745)
  t713 = extract<31:24>(v7745)
  t714 = extract<23:16>(v7745)
  t715 = extract<15:8>(v7745)
  t716 = ~((((((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0) | (((v7672 == 1) ? 0x1 : 0x0) & ((((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0) | (((v7434 == 1) ? 0x1 : 0x0) & v7401)))) ^ (((((v7611 == 1) ? 0x1 : 0x0) & (((v7351 == 1) ? 0x1 : 0x0) | (((v7371 == 1) ? 0x1 : 0x0) & v7230))) | ((v7584 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7568) ^ v6220))))
  t717 = zext<?>(v7776)
  t718 = extract<63:56>(v7862)
  t719 = extract<55:48>(v7862)
  t720 = extract<47:40>(v7862)
  t721 = extract<39:32>(v7862)
  t722 = extract<31:24>(v7862)
  t723 = extract<23:16>(v7862)
  t724 = extract<15:8>(v7862)
  t725 = extract<63:56>(v8021)
  t726 = extract<55:48>(v8021)
  t727 = extract<47:40>(v8021)
  t728 = extract<39:32>(v8021)
  t729 = extract<31:24>(v8021)
  t730 = extract<23:16>(v8021)
  t731 = extract<15:8>(v8021)
  t732 = extract<63:56>(v8085)
  t733 = extract<55:48>(v8085)
  t734 = extract<47:40>(v8085)
  t735 = extract<39:32>(v8085)
  t736 = extract<31:24>(v8085)
  t737 = extract<23:16>(v8085)
  t738 = extract<15:8>(v8085)
  t739 = extract<63:56>(v8230)
  t740 = extract<55:48>(v8230)
  t741 = extract<47:40>(v8230)
  t742 = extract<39:32>(v8230)
  t743 = extract<31:24>(v8230)
  t744 = extract<23:16>(v8230)
  t745 = extract<15:8>(v8230)
  t746 = extract<63:56>(v8545)
  t747 = extract<55:48>(v8545)
  t748 = extract<47:40>(v8545)
  t749 = extract<39:32>(v8545)
  t750 = extract<31:24>(v8545)
  t751 = extract<23:16>(v8545)
  t752 = extract<15:8>(v8545)
  t753 = extract<63:56>(v8671)
  t754 = extract<55:48>(v8671)
  t755 = extract<47:40>(v8671)
  t756 = extract<39:32>(v8671)
  t757 = extract<31:24>(v8671)
  t758 = extract<23:16>(v8671)
  t759 = extract<15:8>(v8671)
  t760 = extract<63:56>(v8712)
  t761 = extract<55:48>(v8712)
  t762 = extract<47:40>(v8712)
  t763 = extract<39:32>(v8712)
  t764 = extract<31:24>(v8712)
  t765 = extract<23:16>(v8712)
  t766 = extract<15:8>(v8712)
  t767 = extract<63:56>(v8911)
  t768 = extract<55:48>(v8911)
  t769 = extract<47:40>(v8911)
  t770 = extract<39:32>(v8911)
  t771 = extract<31:24>(v8911)
  t772 = extract<23:16>(v8911)
  t773 = extract<15:8>(v8911)
  t774 = extract<63:56>(v8919)
  t775 = extract<55:48>(v8919)
  t776 = extract<47:40>(v8919)
  t777 = extract<39:32>(v8919)
  t778 = extract<31:24>(v8919)
  t779 = extract<23:16>(v8919)
  t780 = extract<15:8>(v8919)
  t781 = extract<63:56>(v8951)
  t782 = extract<55:48>(v8951)
  t783 = extract<47:40>(v8951)
  t784 = extract<39:32>(v8951)
  t785 = extract<31:24>(v8951)
  t786 = extract<23:16>(v8951)
  t787 = extract<15:8>(v8951)
  t788 = extract<63:56>(v8949)
  t789 = extract<55:48>(v8949)
  t790 = extract<47:40>(v8949)
  t791 = extract<39:32>(v8949)
  t792 = extract<31:24>(v8949)
  t793 = extract<23:16>(v8949)
  t794 = extract<15:8>(v8949)
  t795 = extract<7:0>(v9097)
  t796 = (0x2 * extract<7:0>(v9097))
  t797 = (0x3 * extract<7:0>(v9097))
  t798 = (0x4 * extract<7:0>(v9097))
  t799 = (0x5 * extract<7:0>(v9097))
  t800 = (0x6 * extract<7:0>(v9097))
  t801 = (0x7 * extract<7:0>(v9097))
  t802 = (0x8 * extract<7:0>(v9097))
  t803 = (0x9 * extract<7:0>(v9097))
  t804 = (0xa * extract<7:0>(v9097))
  t805 = (0xb * extract<7:0>(v9097))
  t806 = (0xc * extract<7:0>(v9097))
  t807 = (0xd * extract<7:0>(v9097))
  t808 = (0xe * extract<7:0>(v9097))
  t809 = (0xf * extract<7:0>(v9097))
  t810 = (0x10 * extract<7:0>(v9097))
  t811 = (0x11 * extract<7:0>(v9097))
  t812 = (0x12 * extract<7:0>(v9097))
  t813 = (0x13 * extract<7:0>(v9097))
  t814 = (0x14 * extract<7:0>(v9097))
  t815 = (0x15 * extract<7:0>(v9097))
  t816 = (0x16 * extract<7:0>(v9097))
  t817 = (0x17 * extract<7:0>(v9097))
  t818 = (0x18 * extract<7:0>(v9097))
  t819 = (0x19 * extract<7:0>(v9097))
  t820 = (0x1a * extract<7:0>(v9097))
  t821 = (0x1b * extract<7:0>(v9097))
  t822 = (0x1c * extract<7:0>(v9097))
  t823 = (0x1d * extract<7:0>(v9097))
  t824 = (0x1e * extract<7:0>(v9097))
  t825 = (0x1f * extract<7:0>(v9097))
  t826 = (0x20 * extract<7:0>(v9097))
  t827 = (0x21 * extract<7:0>(v9097))
  t828 = (0x22 * extract<7:0>(v9097))
  t829 = (0x23 * extract<7:0>(v9097))
  t830 = (0x24 * extract<7:0>(v9097))
  t831 = (0x25 * extract<7:0>(v9097))
  t832 = (0x26 * extract<7:0>(v9097))
  t833 = (0x27 * extract<7:0>(v9097))
  t834 = (0x28 * extract<7:0>(v9097))
  t835 = (0x29 * extract<7:0>(v9097))
  t836 = (0x2a * extract<7:0>(v9097))
  t837 = (0x2b * extract<7:0>(v9097))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c9dd2d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140547426: mov rbp, rsp
    rbp = v2770;

    // 0x140547430: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140547438: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140547447: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140547460: shr eax, 0x1f
    rax = t1;

    // 0x14054746a: mov rcx, r15
    rcx = v2837;

    // 0x140547481: imul r8, rax
    r8 = t2;

    // 0x140547485: mov r10, rax
    r10 = v2830;

    // 0x1405474b7: mov rsi, rax
    rsi = v2916;

    // 0x1405474c0: sub rdi, r8
    rdi = t3;

    // 0x1405474c6: add r11, r8
    r11 = t4;

    // 0x1405474cd: add r11, rdi
    r11 = v2952;

    // 0x1405474ff: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14054751b: imul r8, r10
    r8 = t5;

    // 0x140547525: sub rdi, r8
    rdi = t6;

    // 0x14054752b: add r11, r8
    r11 = t7;

    // 0x14054752e: mov r12, rdx
    r12 = v2914;

    // 0x140547539: add r11, rdi
    r11 = v3080;

    // 0x140547580: mov r11, rax
    r11 = v3178;

    // 0x14054758e: imul r13, r10
    r13 = t8;

    // 0x140547595: sub rdx, r13
    rdx = t9;

    // 0x1405475b7: add r13, rax
    r13 = t10;

    // 0x1405475be: imul r15, r10
    r15 = t11;

    // 0x1405475c2: mov r13, r10
    r13 = v2865;

    // 0x1405475c5: sub rdi, r15
    rdi = t12;

    // 0x140547601: mov r10, rcx
    r10 = v2841;

    // 0x140547614: add r15, r8
    r15 = t13;

    // 0x140547617: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x14054761b: mov r8, qword ptr [rdx + 0xf0]
    r8 = v2406;

    // 0x140547637: add r11, rax
    r11 = v3329;

    // 0x14054763a: mov rax, rbx
    rax = v2792;

    // 0x140547641: sub rax, r15
    rax = t14;

    // 0x140547644: sub rax, r9
    rax = t15;

    // 0x140547647: add r11, rax
    r11 = t16;

    // 0x14054764a: sub r11, rdi
    r11 = v3440;

    // 0x140547657: add rax, r11
    rax = t17;

    // 0x14054765a: add r15, r9
    r15 = t18;

    // 0x140547664: add r15, rdi
    r15 = v3466;

    // 0x14054766b: add r15, rax
    r15 = v3485;

    // 0x1405476b0: imul r10, r13
    r10 = t19;

    // 0x1405476b8: sub rax, r10
    rax = t20;

    // 0x1405476bb: add r10, rdi
    r10 = t21;

    // 0x1405476c2: sub rsi, r10
    rsi = t22;

    // 0x1405476c5: add rsi, r8
    rsi = v3607;

    // 0x1405476c8: mov r15, qword ptr [rbp - 0x28]
    r15 = v2914;

    // 0x1405476d0: sub rsi, rax
    rsi = v3615;

    // 0x1405476dd: add rcx, rsi
    rcx = t23;

    // 0x1405476e0: add r10, rbx
    r10 = t24;

    // 0x1405476e3: add r10, rax
    r10 = v3647;

    // 0x1405476ee: add r10, rcx
    r10 = v3655;

    // 0x140547736: add rcx, rsi
    rcx = v3743;

    // 0x140547740: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x140547744: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140547756: mov rdi, rax
    rdi = v3776;

    // 0x140547759: mov r9, rax
    r9 = v3776;

    // 0x14054775c: xor rdi, rsi
    rdi = t25;

    // 0x14054775f: imul rdi, rsi
    rdi = t26;

    // 0x140547763: mov rcx, rdi
    rcx = v3791;

    // 0x140547766: shr rcx, 0x3c
    rcx = t27;

    // 0x14054776a: mov rax, rdi
    rax = v3791;

    // 0x14054776d: shr rax, 0x20
    rax = t28;

    // 0x140547771: shr rax, cl
    rax = t29;

    // 0x14054777e: mov r10, r9
    r10 = v3782;

    // 0x140547781: xor r10, r8
    r10 = t30;

    // 0x140547784: imul r10, r8
    r10 = t31;

    // 0x140547788: mov rcx, r10
    rcx = v3831;

    // 0x14054778b: shr rcx, 0x3c
    rcx = t32;

    // 0x14054778f: mov r11, r10
    r11 = v3831;

    // 0x140547792: shr r11, 0x20
    r11 = t33;

    // 0x140547796: shr r11, cl
    r11 = t34;

    // 0x140547799: xor rax, rdi
    rax = t35;

    // 0x14054779c: imul rax, rsi
    rax = t36;

    // 0x1405477a0: xor r11, r10
    r11 = t37;

    // 0x1405477a3: imul r11, r8
    r11 = t38;

    // 0x1405477a7: xor r11, rax
    r11 = t39;

    // 0x1405477b4: add rsi, r11
    rsi = t40;

    // 0x1405477c1: mov r8, r9
    r8 = v3782;

    // 0x1405477c4: xor r8, rdi
    r8 = t41;

    // 0x1405477c7: imul r8, rdi
    r8 = t42;

    // 0x1405477cb: mov rcx, r8
    rcx = v3910;

    // 0x1405477ce: shr rcx, 0x3c
    rcx = t43;

    // 0x1405477d2: mov r10, r8
    r10 = v3910;

    // 0x1405477d5: shr r10, 0x20
    r10 = t44;

    // 0x1405477d9: shr r10, cl
    r10 = t45;

    // 0x1405477dc: xor r10, r8
    r10 = t46;

    // 0x1405477df: imul r10, rdi
    r10 = t47;

    // 0x1405477e3: xor r10, rax
    r10 = t48;

    // 0x1405477f0: xor r8, r10
    r8 = t49;

    // 0x1405477fd: mov r10, r9
    r10 = v3782;

    // 0x140547800: xor r10, rdi
    r10 = t50;

    // 0x140547803: imul r10, rdi
    r10 = t51;

    // 0x140547807: mov rcx, r10
    rcx = v3977;

    // 0x14054780a: shr rcx, 0x3c
    rcx = t52;

    // 0x14054780e: mov r11, r10
    r11 = v3977;

    // 0x140547811: shr r11, 0x20
    r11 = t53;

    // 0x140547815: shr r11, cl
    r11 = t54;

    // 0x140547818: xor r11, r10
    r11 = t55;

    // 0x14054781b: imul r11, rdi
    r11 = t56;

    // 0x14054781f: xor r11, rax
    r11 = t57;

    // 0x14054782c: xor rcx, r11
    rcx = t58;

    // 0x140547831: or rcx, r8
    rcx = t59;

    // 0x140547834: sete dil
    rdi = t60;

    // 0x140547842: mov r10, r9
    r10 = v3782;

    // 0x140547845: xor r10, r8
    r10 = t61;

    // 0x140547848: imul r10, r8
    r10 = t62;

    // 0x14054784c: mov rcx, r10
    rcx = v4060;

    // 0x14054784f: shr rcx, 0x3c
    rcx = t63;

    // 0x140547853: mov r11, r10
    r11 = v4060;

    // 0x140547856: shr r11, 0x20
    r11 = t64;

    // 0x14054785a: shr r11, cl
    r11 = t65;

    // 0x14054785d: xor r11, r10
    r11 = t66;

    // 0x140547860: imul r11, r8
    r11 = t67;

    // 0x140547864: xor r11, rax
    r11 = t68;

    // 0x140547879: sete al
    rax = t69;

    // 0x14054787c: and eax, edi
    rax = t70;

    // 0x140547885: imul rsi, rax
    rsi = t71;

    // 0x140547893: sub rbx, rsi
    rbx = t72;

    // 0x140547896: imul rbx, r13
    rbx = t73;

    // 0x14054789a: add rbx, rsi
    rbx = t74;

    // 0x1405478a7: mov rdi, r9
    rdi = v3782;

    // 0x1405478aa: xor rdi, rsi
    rdi = t75;

    // 0x1405478ad: imul rdi, rsi
    rdi = t76;

    // 0x1405478b1: mov rcx, rdi
    rcx = v4177;

    // 0x1405478b4: shr rcx, 0x3c
    rcx = t77;

    // 0x1405478b8: mov rax, rdi
    rax = v4177;

    // 0x1405478bb: shr rax, 0x20
    rax = t78;

    // 0x1405478bf: shr rax, cl
    rax = t79;

    // 0x1405478c2: xor rax, rdi
    rax = t80;

    // 0x1405478cf: mov r10, r9
    r10 = v3782;

    // 0x1405478d2: xor r10, r8
    r10 = t81;

    // 0x1405478d5: imul r10, r8
    r10 = t82;

    // 0x1405478d9: mov rcx, r10
    rcx = v4224;

    // 0x1405478dc: shr rcx, 0x3c
    rcx = t83;

    // 0x1405478e0: mov rdi, r10
    rdi = v4224;

    // 0x1405478e3: shr rdi, 0x20
    rdi = t84;

    // 0x1405478e7: shr rdi, cl
    rdi = t85;

    // 0x1405478ea: imul rax, rsi
    rax = t86;

    // 0x1405478ee: xor rdi, r10
    rdi = t87;

    // 0x1405478f1: imul rdi, r8
    rdi = t88;

    // 0x1405478f5: xor rdi, rax
    rdi = t89;

    // 0x140547902: mov r8, r9
    r8 = v3782;

    // 0x140547905: xor r8, rsi
    r8 = t90;

    // 0x140547908: imul r8, rsi
    r8 = t91;

    // 0x14054790c: mov rcx, r8
    rcx = v4286;

    // 0x14054790f: shr rcx, 0x3c
    rcx = t92;

    // 0x140547913: mov r10, r8
    r10 = v4286;

    // 0x140547916: shr r10, 0x20
    r10 = t93;

    // 0x14054791a: shr r10, cl
    r10 = t94;

    // 0x140547927: xor rcx, rdi
    rcx = t95;

    // 0x14054792a: mov rdx, rcx
    rdx = v4317;

    // 0x140547931: xor r10, r8
    r10 = t96;

    // 0x140547934: imul r10, rsi
    r10 = t97;

    // 0x140547938: xor r10, rax
    r10 = t98;

    // 0x140547945: xor rcx, r10
    rcx = t99;

    // 0x140547948: mov r11, rcx
    r11 = v4357;

    // 0x140547959: mov rdi, r9
    rdi = v3782;

    // 0x14054795c: mov r10, r9
    r10 = v3782;

    // 0x140547966: xor rdi, rsi
    rdi = t100;

    // 0x140547969: imul rdi, rsi
    rdi = t101;

    // 0x14054796d: mov rcx, rdi
    rcx = v4401;

    // 0x140547970: shr rcx, 0x3c
    rcx = t102;

    // 0x140547974: mov r8, rdi
    r8 = v4401;

    // 0x140547977: shr r8, 0x20
    r8 = t103;

    // 0x14054797b: shr r8, cl
    r8 = t104;

    // 0x14054797e: xor r8, rdi
    r8 = t105;

    // 0x140547981: imul r8, rsi
    r8 = t106;

    // 0x140547985: xor r8, rax
    r8 = t107;

    // 0x140547992: xor rcx, r8
    rcx = t108;

    // 0x140547995: mov rsi, rcx
    rsi = v4450;

    // 0x1405479af: mov r13, r15
    r13 = v3623;

    // 0x1405479c6: sub r8, rbx
    r8 = t109;

    // 0x1405479cd: mov rcx, r11
    rcx = v4364;

    // 0x1405479d0: or rcx, rdx
    rcx = t110;

    // 0x1405479d6: or rcx, rsi
    rcx = t111;

    // 0x1405479d9: sete r9b
    r9 = t112;

    // 0x1405479e7: mov rdi, r10
    rdi = v4381;

    // 0x1405479ea: xor rdi, rsi
    rdi = t113;

    // 0x1405479ed: imul rdi, rsi
    rdi = t114;

    // 0x1405479f1: mov rcx, rdi
    rcx = v4566;

    // 0x1405479f4: shr rcx, 0x3c
    rcx = t115;

    // 0x1405479f8: mov r10, rdi
    r10 = v4566;

    // 0x1405479fb: shr r10, 0x20
    r10 = t116;

    // 0x1405479ff: shr r10, cl
    r10 = t117;

    // 0x140547a02: xor r10, rdi
    r10 = t118;

    // 0x140547a05: imul r10, rsi
    r10 = t119;

    // 0x140547a09: xor r10, rax
    r10 = t120;

    // 0x140547a13: mov rax, r10
    rax = v4606;

    // 0x140547a16: sub rax, rbx
    rax = t121;

    // 0x140547a19: sub rax, r8
    rax = v4626;

    // 0x140547a2b: mov r11, rcx
    r11 = v4642;

    // 0x140547a2e: mov rsi, rcx
    rsi = v4642;

    // 0x140547a38: mov rcx, r11
    rcx = v4657;

    // 0x140547a3f: mov rdi, r11
    rdi = v4657;

    // 0x140547a53: add r12, rax
    r12 = t122;

    // 0x140547a67: mov r11, rsi
    r11 = v4648;

    // 0x140547a71: mov rcx, r11
    rcx = v4718;

    // 0x140547a78: mov rax, r11
    rax = v4718;

    // 0x140547a96: mov r14, rsi
    r14 = v4648;

    // 0x140547aa0: mov rcx, r14
    rcx = v4776;

    // 0x140547aa7: mov r10, r14
    r10 = v4776;

    // 0x140547abe: mov rdi, rcx
    rdi = v4807;

    // 0x140547adc: mov r14, rsi
    r14 = v4648;

    // 0x140547adf: mov r11, rsi
    r11 = v4648;

    // 0x140547ae9: mov rcx, r11
    rcx = v4858;

    // 0x140547af0: mov r15, r11
    r15 = v4858;

    // 0x140547b2c: mov rdx, r13
    rdx = v4496;

    // 0x140547b4d: mov rsi, rcx
    rsi = v4987;

    // 0x140547b61: mov rdi, r14
    rdi = v4847;

    // 0x140547b6b: mov rcx, rdi
    rcx = v5018;

    // 0x140547b72: mov r9, rdi
    r9 = v5018;

    // 0x140547b8d: mov rax, r9
    rax = v5058;

    // 0x140547b90: sub rax, rbx
    rax = t123;

    // 0x140547b93: sub rax, r8
    rax = v5078;

    // 0x140547b96: sub rax, r12
    rax = v5086;

    // 0x140547ba3: add r9, rax
    r9 = t124;

    // 0x140547bb0: mov r10, r14
    r10 = v4847;

    // 0x140547bba: mov rcx, r10
    rcx = v5123;

    // 0x140547bc1: mov rdi, r10
    rdi = v5123;

    // 0x140547bcb: add r12, r8
    r12 = v4526;

    // 0x140547be3: mov r10, r14
    r10 = v4847;

    // 0x140547bed: mov rcx, r10
    rcx = v5193;

    // 0x140547bf4: mov r8, r10
    r8 = v5193;

    // 0x140547c1f: mov r10, r14
    r10 = v4847;

    // 0x140547c30: mov rcx, r10
    rcx = v5271;

    // 0x140547c37: mov r11, r10
    r11 = v5271;

    // 0x140547c5c: mov rdx, qword ptr [rbp - 8]
    rdx = v3325;

    // 0x140547c6a: lea r10, [rbx + r12]
    r10 = v4158;

    // 0x140547c6e: add r10, r9
    r10 = v5342;

    // 0x140547c7b: sub rdi, r10
    rdi = t125;

    // 0x140547c93: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x140547c97: mov r11, qword ptr [rcx]
    r11 = v2710;

    // 0x140547ca1: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x140547ca5: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x140547cad: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x140547cbb: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x140547cc9: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x140547cd7: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x140547ce5: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x140547cf3: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x140547d0b: mov rax, qword ptr [rbp - 0x48]
    rax = v2964;

    // 0x140547d28: mov rdx, r14
    rdx = v4847;

    // 0x140547d32: mov rcx, rdx
    rcx = v5531;

    // 0x140547d39: mov rax, rdx
    rax = v5531;

    // 0x140547d43: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2994;

    // 0x140547d47: mov r14, qword ptr [rbp - 0x88]
    r14 = v3221;

    // 0x140547d4e: mov r13, qword ptr [rbp - 0x80]
    r13 = v3257;

    // 0x140547d77: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3105;

    // 0x140547d8c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3497;

    // 0x140547da9: mov r15, rax
    r15 = v5646;

    // 0x140547dac: add r10, rdi
    r10 = v5344;

    // 0x140547db9: sub rcx, r10
    rcx = t126;

    // 0x140547dbc: add rbx, r11
    rbx = t127;

    // 0x140547dbf: add rbx, qword ptr [rbp - 0x50]
    rbx = v5673;

    // 0x140547dc3: add rbx, r9
    rbx = v5681;

    // 0x140547dc6: add rbx, rdi
    rbx = v5689;

    // 0x140547dd3: add rax, rbx
    rax = t128;

    // 0x140547dda: mov r8, rcx
    r8 = v5715;

    // 0x140547ddd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2807;

    // 0x140547dec: mov rdx, r13
    rdx = v5609;

    // 0x140547df2: add rax, r8
    rax = v5707;

    // 0x140547e10: mov r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x140547e1a: mov r10, rcx
    r10 = v5789;

    // 0x140547e2e: imul rcx, rsi
    rcx = t129;

    // 0x140547e32: sub rcx, rdx
    rcx = v5812;

    // 0x140547e35: mov rax, rcx
    rax = v5816;

    // 0x140547e38: mov rbx, rcx
    rbx = v5816;

    // 0x140547e3b: mov r8, qword ptr [rbp - 0x30]
    r8 = v3280;

    // 0x140547e3f: imul rax, r8
    rax = t130;

    // 0x140547e43: add rdx, rax
    rdx = v5830;

    // 0x140547e46: sub rsi, rdx
    rsi = t131;

    // 0x140547e49: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4947;

    // 0x140547e50: or r11, qword ptr [rbp - 0xe0]
    r11 = v4987;

    // 0x140547e5f: mov rdi, r10
    rdi = v5797;

    // 0x140547e65: mov r10, r11
    r10 = v5852;

    // 0x140547e68: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4498;

    // 0x140547e6f: or r10, rcx
    r10 = v5887;

    // 0x140547e7a: sub rdi, rdx
    rdi = t132;

    // 0x140547e7d: add rdx, rsi
    rdx = v5834;

    // 0x140547e80: sub rdi, rsi
    rdi = v5911;

    // 0x140547e83: add rsi, rax
    rsi = v5830;

    // 0x140547e86: sub rbx, rsi
    rbx = t133;

    // 0x140547e89: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5362;

    // 0x140547e94: add rdx, rdi
    rdx = v5919;

    // 0x140547e97: sub rbx, rdi
    rbx = v5943;

    // 0x140547e9e: add rbx, rdx
    rbx = v5957;

    // 0x140547ea5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5410;

    // 0x140547ea9: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5462;

    // 0x140547eb0: sub rdi, rdx
    rdi = t134;

    // 0x140547eb3: or rcx, r8
    rcx = v5828;

    // 0x140547ec1: mov rax, r11
    rax = v5852;

    // 0x140547ec4: or rax, rcx
    rax = v6008;

    // 0x140547ecb: imul rax, rdi
    rax = t135;

    // 0x140547ecf: mov rcx, r14
    rcx = v5615;

    // 0x140547ed2: sub rcx, rdx
    rcx = t136;

    // 0x140547ed5: add rdx, rax
    rdx = t137;

    // 0x140547ed8: sub rcx, rax
    rcx = t138;

    // 0x140547edb: sub rdi, rax
    rdi = t139;

    // 0x140547ee2: add rdx, rcx
    rdx = v6071;

    // 0x140547ee5: mov rax, rdi
    rax = v6087;

    // 0x140547ee8: sub rax, rcx
    rax = v6107;

    // 0x140547eef: add rax, rdx
    rax = v6099;

    // 0x140547efc: mov rdi, rcx
    rdi = v6140;

    // 0x140547f02: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2884;

    // 0x140547f06: or rax, rdx
    rax = v6153;

    // 0x140547f09: or rax, rsi
    rax = v6155;

    // 0x140547f0c: or rax, r11
    rax = v6162;

    // 0x140547f0f: or rax, r15
    rax = v6169;

    // 0x140547f20: imul rcx, rax
    rcx = v6194;

    // 0x140547f31: mov rsi, rax
    rsi = v6202;

    // 0x140547f3f: and eax, r8d
    rax = t140;

    // 0x140547f4e: and ecx, eax
    rcx = t141;

    // 0x140547f50: mov rax, qword ptr [rbp - 0x18]
    rax = v4450;

    // 0x140547f54: or rax, qword ptr [rbp - 0x60]
    rax = t142;

    // 0x140547f58: imul rsi, qword ptr [rbp - 0xd8]
    rsi = v4847;

    // 0x140547f64: or rax, qword ptr [rbp - 0x20]
    rax = t143;

    // 0x140547f68: setne al
    rax = t144;

    // 0x140547f6b: or al, dl
    rax = t145;

    // 0x140547f6d: movzx eax, al
    rax = t146;

    // 0x140547f70: and eax, ecx
    rax = t147;

    // 0x140547f72: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4927;

    // 0x140547f8f: and ecx, eax
    rcx = t148;

    // 0x140547f91: or ecx, r15d
    rcx = t148;

    // 0x140547fa9: imul rdx, rcx
    rdx = t149;

    // 0x140547fad: add rdx, r9
    rdx = t150;

    // 0x140547fb7: mov r9, qword ptr [rbp - 0x110]
    r9 = v5475;

    // 0x140547fbe: or eax, r9d
    rax = t151;

    // 0x140547fc1: lea r15d, [r9 + r13]
    r15 = t152;

    // 0x140547fc5: mov esi, r15d
    rsi = t152;

    // 0x140547fd0: mov eax, r9d
    rax = t153;

    // 0x140547fd3: and eax, ecx
    rax = t154;

    // 0x140547fd5: and esi, ecx
    rsi = t155;

    // 0x140547fda: mov rdi, r9
    rdi = v6397;

    // 0x140547fdd: shr rdi, 0x15
    rdi = t156;

    // 0x140547fe1: mov edx, edi
    rdx = t157;

    // 0x140547fe3: and edx, ecx
    rdx = t158;

    // 0x140547fe5: mov rcx, r13
    rcx = v5609;

    // 0x140547ff3: lea r8d, [rcx + rdi]
    r8 = t159;

    // 0x140547ff7: or edi, ecx
    rdi = t160;

    // 0x140548006: seta r10b
    r10 = t161;

    // 0x14054800a: add r8d, ebx
    r8 = t159;

    // 0x140548010: mov esi, r8d
    rsi = t159;

    // 0x140548016: sub r8d, r10d
    r8 = t162;

    // 0x140548019: mov ebx, r8d
    rbx = t162;

    // 0x14054801c: shl r8, 0x15
    r8 = t163;

    // 0x140548020: or r15, r8
    r15 = v6564;

    // 0x140548028: and esi, eax
    rsi = t164;

    // 0x14054802a: and ebx, eax
    rbx = t165;

    // 0x14054802c: mov r14, r9
    r14 = v6397;

    // 0x14054802f: shr r14, 0x2a
    r14 = t166;

    // 0x140548033: mov r8d, r14d
    r8 = t167;

    // 0x140548036: and r8d, eax
    r8 = t168;

    // 0x140548041: lea eax, [r14 + r13]
    rax = t169;

    // 0x140548045: or r14d, r13d
    r14 = t170;

    // 0x140548070: seta r11b
    r11 = t171;

    // 0x140548078: add edi, r10d
    rdi = t172;

    // 0x14054807b: neg edi
    rdi = t173;

    // 0x140548085: sete sil
    rsi = t174;

    // 0x140548089: mov edi, esi
    rdi = t175;

    // 0x14054808b: and edi, r10d
    rdi = t176;

    // 0x14054808e: or edi, r11d
    rdi = t177;

    // 0x140548091: add eax, ecx
    rax = t169;

    // 0x140548093: mov ebx, eax
    rbx = t169;

    // 0x140548098: sub eax, edi
    rax = t178;

    // 0x14054809a: mov r10d, eax
    r10 = t178;

    // 0x14054809d: shl rax, 0x2a
    rax = t179;

    // 0x1405480ab: and r15, r12
    r15 = t180;

    // 0x1405480ae: or r15, rax
    r15 = t181;

    // 0x1405480b1: shr r9, 0x3f
    r9 = t182;

    // 0x1405480b5: mov r12, qword ptr [rbp - 0x100]
    r12 = v5609;

    // 0x1405480c0: mov eax, r9d
    rax = t183;

    // 0x1405480c3: xor al, r12b
    rax = t184;

    // 0x1405480c6: or r9b, r12b
    r9 = v6834;

    // 0x1405480c9: xor r9b, al
    r9 = t185;

    // 0x1405480d1: and ebx, eax
    rbx = t186;

    // 0x1405480d3: and r10d, eax
    r10 = t187;

    // 0x1405480f9: xor cl, r9b
    rcx = t188;

    // 0x1405480ff: seta al
    rax = t189;

    // 0x140548102: and sil, byte ptr [rbp - 0x20]
    rsi = t190;

    // 0x140548106: or r11b, sil
    r11 = t191;

    // 0x140548109: add edi, r14d
    rdi = t192;

    // 0x14054810c: neg edi
    rdi = t193;

    // 0x140548114: sete dl
    rdx = t194;

    // 0x140548117: and dl, r11b
    rdx = t195;

    // 0x14054811a: or dl, al
    rdx = t196;

    // 0x14054811c: xor dl, cl
    rdx = t197;

    // 0x14054811e: movzx eax, dl
    rax = t198;

    // 0x140548121: shl rax, 0x3f
    rax = t199;

    // 0x140548125: btr r15, 0x3f
    r15 = t200;

    // 0x14054812a: or r15, rax
    r15 = t201;

    // 0x140548137: mov rax, qword ptr [rbp - 0xa0]
    rax = v5423;

    // 0x14054813e: imul rdi, rax
    rdi = t202;

    // 0x140548142: sub rdi, r15
    rdi = t203;

    // 0x140548145: mov rcx, rdi
    rcx = v7057;

    // 0x140548148: imul rcx, qword ptr [rbp - 0x30]
    rcx = t204;

    // 0x140548151: add r15, rcx
    r15 = t205;

    // 0x140548154: sub rax, r15
    rax = t206;

    // 0x140548163: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3782;

    // 0x14054816a: mov eax, r14d
    rax = t207;

    // 0x14054816d: and eax, 0x6e495
    rax = t208;

    // 0x140548172: add eax, eax
    rax = t209;

    // 0x140548179: lea ebx, [r14 + rdx]
    rbx = t210;

    // 0x14054817d: and ebx, r12d
    rbx = t211;

    // 0x140548180: neg eax
    rax = t212;

    // 0x140548182: add eax, r14d
    rax = t213;

    // 0x140548185: add eax, 0x16e495
    rax = t214;

    // 0x14054818a: and eax, r12d
    rax = t215;

    // 0x14054818d: mov rcx, r14
    rcx = v7113;

    // 0x140548190: shr rcx, 0x15
    rcx = t216;

    // 0x140548194: mov rsi, r14
    rsi = v7113;

    // 0x140548197: shr rsi, 0x14
    rsi = t217;

    // 0x14054819b: and esi, 0x1f3c9f
    rsi = t218;

    // 0x1405481a6: setb r8b
    r8 = t219;

    // 0x1405481b3: seta r10b
    r10 = t220;

    // 0x1405481b7: add ecx, r8d
    rcx = t221;

    // 0x1405481bf: lea r8d, [rcx + rdx]
    r8 = t222;

    // 0x1405481c3: mov r12d, r8d
    r12 = t222;

    // 0x1405481c6: sub r8d, esi
    r8 = t223;

    // 0x1405481c9: sub r8d, r10d
    r8 = t224;

    // 0x1405481cc: mov r11d, r8d
    r11 = t224;

    // 0x1405481cf: shl r8, 0x15
    r8 = t225;

    // 0x1405481d3: or rax, r8
    rax = t226;

    // 0x1405481db: and r12d, ebx
    r12 = t227;

    // 0x1405481de: and r11d, ebx
    r11 = t228;

    // 0x1405481e1: mov r9, r14
    r9 = v7113;

    // 0x1405481e4: shr r9, 0x2a
    r9 = t229;

    // 0x1405481e8: shr r14, 0x29
    r14 = t230;

    // 0x1405481ec: and r14d, 0xaa478
    r14 = t231;

    // 0x1405481f9: setb r8b
    r8 = t232;

    // 0x140548205: sete dl
    rdx = t233;

    // 0x140548208: mov ecx, edx
    rcx = t234;

    // 0x14054820a: and ecx, dword ptr [rbp - 0x10]
    rcx = t235;

    // 0x14054820d: or ecx, r8d
    rcx = t236;

    // 0x140548210: mov r13d, r10d
    r13 = t237;

    // 0x140548217: add esi, r10d
    rsi = t238;

    // 0x14054821a: neg esi
    rsi = t239;

    // 0x140548224: sete bl
    rbx = t240;

    // 0x140548227: mov r10d, ebx
    r10 = t241;

    // 0x14054822a: and r10d, r13d
    r10 = t242;

    // 0x140548232: seta sil
    rsi = t243;

    // 0x140548240: mov r12, qword ptr [rbp - 0x160]
    r12 = v3678;

    // 0x140548247: mov r13, qword ptr [rbp - 0x150]
    r13 = v3755;

    // 0x140548252: add ecx, r9d
    rcx = t244;

    // 0x14054825f: and rax, r9
    rax = t245;

    // 0x140548262: or r10d, esi
    r10 = t246;

    // 0x14054826b: lea r11d, [rcx + r9]
    r11 = t247;

    // 0x14054826f: mov r12d, r11d
    r12 = t247;

    // 0x140548278: and r12d, r13d
    r12 = t248;

    // 0x14054827b: sub r11d, r14d
    r11 = t249;

    // 0x14054827e: sub r11d, r10d
    r11 = t250;

    // 0x140548281: and r13d, r11d
    r13 = t251;

    // 0x140548284: shl r11, 0x2a
    r11 = t252;

    // 0x140548288: or rax, r11
    rax = t253;

    // 0x14054828b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3782;

    // 0x140548292: shr r11, 0x3f
    r11 = t254;

    // 0x140548296: xor r11b, byte ptr [rbp - 0x58]
    r11 = t255;

    // 0x14054829d: setb r9b
    r9 = t256;

    // 0x1405482a1: and dl, byte ptr [rbp - 0x10]
    rdx = t257;

    // 0x1405482a4: or r8b, dl
    r8 = t258;

    // 0x1405482ad: sete cl
    rcx = t259;

    // 0x1405482b0: and cl, r8b
    rcx = t260;

    // 0x1405482b3: or cl, r9b
    rcx = t261;

    // 0x1405482b6: xor cl, r11b
    rcx = t262;

    // 0x1405482b9: and bl, byte ptr [rbp - 0x18]
    rbx = t263;

    // 0x1405482bc: or sil, bl
    rsi = t264;

    // 0x1405482bf: or r10d, r14d
    r10 = t265;

    // 0x1405482c2: neg r10d
    r10 = t266;

    // 0x1405482cc: sete dl
    rdx = t267;

    // 0x1405482cf: and dl, sil
    rdx = t268;

    // 0x1405482d5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2673;

    // 0x1405482d9: mov r8, qword ptr [rbp - 0x48]
    r8 = v5749;

    // 0x1405482e0: mov r8, qword ptr [rbp - 0x70]
    r8 = v5977;

    // 0x1405482e8: mov r8, qword ptr [rbp - 0x28]
    r8 = v6121;

    // 0x1405482f0: mov r8, qword ptr [rbp - 0x60]
    r8 = v6270;

    // 0x1405482f8: mov r8, qword ptr [rbp - 0x78]
    r8 = v6376;

    // 0x140548303: seta bl
    rbx = t269;

    // 0x140548306: or bl, dl
    rbx = t270;

    // 0x140548308: xor bl, cl
    rbx = t271;

    // 0x14054830a: not bl
    rbx = t272;

    // 0x14054830c: movzx ecx, bl
    rcx = t273;

    // 0x14054830f: shl rcx, 0x3f
    rcx = t274;

    // 0x140548313: btr rax, 0x3f
    rax = t275;

    // 0x140548318: sub rax, r15
    rax = t276;

    // 0x14054831b: add rax, rcx
    rax = t277;

    // 0x14054831e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7098;

    // 0x140548325: lea rcx, [r15 + rdx]
    rcx = v7082;

    // 0x140548329: sub rax, rdx
    rax = v7798;

    // 0x14054832c: add rdx, qword ptr [rbp - 0x20]
    rdx = v7067;

    // 0x140548330: sub rdi, rdx
    rdi = t278;

    // 0x140548333: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5362;

    // 0x14054833e: add rcx, rax
    rcx = v7808;

    // 0x140548341: sub rdi, rax
    rdi = v7826;

    // 0x140548344: mov r14, qword ptr [rbp - 0x68]
    r14 = v5653;

    // 0x14054834c: add rdi, rcx
    rdi = v7840;

    // 0x140548360: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3366;

    // 0x140548373: add rax, rcx
    rax = v7883;

    // 0x14054837d: mov rdi, rsi
    rdi = v7691;

    // 0x140548380: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5436;

    // 0x140548387: mov rax, r10
    rax = v7914;

    // 0x14054838a: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3178;

    // 0x140548391: sub rax, rdx
    rax = t279;

    // 0x14054839e: add rax, rcx
    rax = t280;

    // 0x1405483ab: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2807;

    // 0x1405483b8: mov rdx, qword ptr [rbp - 8]
    rdx = v6039;

    // 0x1405483bc: imul rdx, rax
    rdx = t281;

    // 0x1405483c0: sub rcx, rdx
    rcx = t282;

    // 0x1405483cd: add rsi, rcx
    rsi = t283;

    // 0x1405483d0: sub rax, rdx
    rax = t284;

    // 0x1405483d3: add rdx, qword ptr [rbp - 0x178]
    rdx = t285;

    // 0x1405483de: sub rax, rsi
    rax = v7981;

    // 0x1405483e1: add rdx, rsi
    rdx = v7989;

    // 0x1405483e8: add rdx, rax
    rdx = v8009;

    // 0x1405483f2: mov r8, rdi
    r8 = v7912;

    // 0x1405483f5: mov rax, qword ptr [rbp - 0x80]
    rax = v5852;

    // 0x1405483f9: or rax, r15
    rax = v7834;

    // 0x1405483fc: mov rsi, r14
    rsi = v7856;

    // 0x1405483ff: mov r12, qword ptr [rbp - 0x88]
    r12 = v6008;

    // 0x140548406: or rsi, r12
    rsi = v8053;

    // 0x140548409: or rsi, rax
    rsi = v8055;

    // 0x14054840c: mov rax, qword ptr [rbp - 0x138]
    rax = v5449;

    // 0x140548413: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5505;

    // 0x14054841a: sub rax, rcx
    rax = v8069;

    // 0x14054841d: imul rsi, rax
    rsi = t286;

    // 0x140548421: add rsi, rcx
    rsi = v8081;

    // 0x14054842e: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4847;

    // 0x140548435: mov rdi, r9
    rdi = v8095;

    // 0x14054843f: mov rcx, rdi
    rcx = v8106;

    // 0x140548446: mov rdx, rdi
    rdx = v8106;

    // 0x140548468: mov rcx, r9
    rcx = v8155;

    // 0x14054846f: mov r8, r9
    r8 = v8155;

    // 0x1405484a5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2794;

    // 0x1405484ac: sub rdx, r10
    rdx = t287;

    // 0x1405484b6: sub rcx, r10
    rcx = t288;

    // 0x1405484b9: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4947;

    // 0x1405484c0: or r12, r10
    r12 = v8053;

    // 0x1405484c3: imul r12, rdx
    r12 = t289;

    // 0x1405484c7: sub rcx, r12
    rcx = t290;

    // 0x1405484d4: add rax, rcx
    rax = t291;

    // 0x1405484d7: mov rcx, rax
    rcx = v8280;

    // 0x14054850c: mov rax, qword ptr [rbp - 0xc8]
    rax = v4498;

    // 0x140548517: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4606;

    // 0x14054851e: sub rdi, rdx
    rdi = v8332;

    // 0x14054852b: add rsi, rdi
    rsi = t292;

    // 0x140548532: add rsi, rdx
    rsi = v8328;

    // 0x140548535: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5058;

    // 0x14054853c: sub rdi, rsi
    rdi = v8364;

    // 0x14054854c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4987;

    // 0x140548557: add rdx, rsi
    rdx = v8356;

    // 0x140548564: imul rsi, qword ptr [rbp - 0xf8]
    rsi = t293;

    // 0x140548576: lea r13, [rsi + rbx]
    r13 = t294;

    // 0x14054857a: imul r13, qword ptr [rbp - 0x30]
    r13 = t295;

    // 0x14054857f: sub rsi, r13
    rsi = t296;

    // 0x14054858c: add rdi, rsi
    rdi = t297;

    // 0x140548593: sub rsi, rdi
    rsi = v8412;

    // 0x1405485a0: add r9, rsi
    r9 = t298;

    // 0x1405485af: sub rsi, r9
    rsi = v8434;

    // 0x1405485bc: add r10, rsi
    r10 = t299;

    // 0x1405485c3: sub rsi, r10
    rsi = v8471;

    // 0x1405485d0: add r11, rsi
    r11 = t300;

    // 0x1405485d7: sub rsi, r11
    rsi = v8493;

    // 0x1405485da: add rsi, rbx
    rsi = t301;

    // 0x1405485dd: mov rbx, qword ptr [rbp - 0x140]
    rbx = v5488;

    // 0x1405485e4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5615;

    // 0x1405485e8: sub rbx, rcx
    rbx = v8531;

    // 0x1405485eb: mov rax, qword ptr [rbp - 8]
    rax = v6039;

    // 0x1405485ef: imul rax, rbx
    rax = t302;

    // 0x1405485f7: sub r8, rcx
    r8 = v8309;

    // 0x1405485fa: sub r8, rax
    r8 = t303;

    // 0x140548601: sub rbx, rax
    rbx = t304;

    // 0x140548604: sub rbx, r8
    rbx = v8580;

    // 0x14054860b: mov rcx, rbx
    rcx = v8596;

    // 0x14054860e: mov rbx, rdx
    rbx = v8390;

    // 0x14054861c: or r14, r15
    r14 = v7834;

    // 0x14054861f: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5436;

    // 0x140548626: mov rax, r12
    rax = v8266;

    // 0x140548629: add r15, r12
    r15 = t305;

    // 0x14054862c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v8230;

    // 0x140548633: sub r12, rax
    r12 = t306;

    // 0x140548636: mov rax, qword ptr [rbp - 0x30]
    rax = v8456;

    // 0x14054863a: add r15, rax
    r15 = v8631;

    // 0x14054863d: sub r12, rax
    r12 = v8641;

    // 0x140548644: add r12, r15
    r12 = v8651;

    // 0x140548647: mov r14, qword ptr [rbp - 0x38]
    r14 = v2673;

    // 0x140548652: mov rax, qword ptr [rbp - 0x40]
    rax = v5615;

    // 0x140548656: mov r15, qword ptr [rbp - 8]
    r15 = v8545;

    // 0x14054865a: add rax, r15
    rax = v8694;

    // 0x14054865d: add rax, r8
    rax = v8696;

    // 0x140548660: add rcx, rax
    rcx = v8704;

    // 0x14054866a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5395;

    // 0x140548671: add rdx, rcx
    rdx = v8731;

    // 0x140548681: add rax, rbx
    rax = v8743;

    // 0x14054869f: mov r12, r14
    r12 = v8679;

    // 0x1405486ac: imul rax, qword ptr [rbp - 0xf8]
    rax = t307;

    // 0x1405486b4: add rax, qword ptr [rbp - 0x180]
    rax = t308;

    // 0x1405486bb: add rax, r13
    rax = t309;

    // 0x1405486be: add rax, rdi
    rax = v8807;

    // 0x1405486c1: add rax, r9
    rax = v8815;

    // 0x1405486c4: add rax, r10
    rax = v8823;

    // 0x1405486c7: add rax, r11
    rax = v8831;

    // 0x1405486ca: add rax, rsi
    rax = v8839;

    // 0x1405486cd: add rax, qword ptr [rbp - 0x48]
    rax = t310;

    // 0x1405486db: add rcx, rax
    rcx = t311;

    // 0x1405486e5: pop rbp
    rbp = v2057;

    // 0x14038d274: mov rsp, r12
    rsp = v8791;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7706;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7719;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7732;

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
    r9 = v7862;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7893;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8021;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8085;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8671;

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
    rdx = v8712;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8905;

    // 0x14014ff7b: mov rax, rcx
    rax = v8899;

    // 0x14014ff88: mov r10, rsi
    r10 = v9033;

    // 0x14014ff8b: imul r10, r8
    r10 = t312;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9041;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t313;

    // 0x14014ff96: mov rcx, r10
    rcx = v9041;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t314;

    // 0x14014ff9d: shr rbx, cl
    rbx = t315;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8955;

    // 0x14014ffa3: xor rbx, r10
    rbx = t316;

    // 0x14014ffa6: imul rbx, r8
    rbx = t317;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t318;

    // 0x14014ffad: shl rax, 0x30
    rax = t319;

    // 0x14014ffb1: or rax, r9
    rax = t320;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t321;

    // 0x14014ffc9: neg rcx
    rcx = t322;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t323;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t324;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t325;

    // 0x14014fff8: imul rdx, rbx
    rdx = t326;

    // 0x140150003: sub r9, rdx
    r9 = t327;

    // 0x140150006: mov rdx, rax
    rdx = v9097;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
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
    *(uint8_t*)0x7fff001fee97 = t342;
    *(uint8_t*)0x7fff001fee96 = t343;
    *(uint8_t*)0x7fff001fee95 = t344;
    *(uint8_t*)0x7fff001fee94 = t345;
    *(uint8_t*)0x7fff001fee93 = t346;
    *(uint8_t*)0x7fff001fee92 = t347;
    *(uint8_t*)0x7fff001fee91 = t348;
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
    *(uint8_t*)0x7fff001feecf = t349;
    *(uint8_t*)0x7fff001feece = t350;
    *(uint8_t*)0x7fff001feecd = t351;
    *(uint8_t*)0x7fff001feecc = t352;
    *(uint8_t*)0x7fff001feecb = t353;
    *(uint8_t*)0x7fff001feeca = t354;
    *(uint8_t*)0x7fff001feec9 = t355;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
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
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t370;
    *(uint8_t*)0x7fff001fef3e = t371;
    *(uint8_t*)0x7fff001fef3d = t372;
    *(uint8_t*)0x7fff001fef3c = t373;
    *(uint8_t*)0x7fff001fef3b = t374;
    *(uint8_t*)0x7fff001fef3a = t375;
    *(uint8_t*)0x7fff001fef39 = t376;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t377;
    *(uint8_t*)0x7fff001fef46 = t378;
    *(uint8_t*)0x7fff001fef45 = t379;
    *(uint8_t*)0x7fff001fef44 = t380;
    *(uint8_t*)0x7fff001fef43 = t381;
    *(uint8_t*)0x7fff001fef42 = t382;
    *(uint8_t*)0x7fff001fef41 = t383;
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
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef97 = t391;
    *(uint8_t*)0x7fff001fef96 = t392;
    *(uint8_t*)0x7fff001fef95 = t393;
    *(uint8_t*)0x7fff001fef94 = t394;
    *(uint8_t*)0x7fff001fef93 = t395;
    *(uint8_t*)0x7fff001fef92 = t396;
    *(uint8_t*)0x7fff001fef91 = t397;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t398;
    *(uint8_t*)0x7fff001fef9e = t399;
    *(uint8_t*)0x7fff001fef9d = t400;
    *(uint8_t*)0x7fff001fef9c = t401;
    *(uint8_t*)0x7fff001fef9b = t402;
    *(uint8_t*)0x7fff001fef9a = t403;
    *(uint8_t*)0x7fff001fef99 = t404;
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
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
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

    // 0x140392501: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c9dd3e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c9dd4f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140547425: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140547440: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t412;
    *(uint8_t*)0x7fff001fed86 = t413;
    *(uint8_t*)0x7fff001fed85 = t414;
    *(uint8_t*)0x7fff001fed84 = t415;
    *(uint8_t*)0x7fff001fed83 = t416;
    *(uint8_t*)0x7fff001fed82 = t417;
    *(uint8_t*)0x7fff001fed81 = t418;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x14054744f: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x140547460: shr eax, 0x1f
    *(bytes<0>*)<sym> = t419;

    // 0x140547494: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9e3d7d4bd6f3bf53;

    // 0x14054749a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2884;

    // 0x1405474aa: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9e3d7d4bd6f3bf54;

    // 0x1405474d0: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v2964;

    // 0x1405474ee: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2994;

    // 0x140547531: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2914;

    // 0x14054753c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t427;
    *(uint8_t*)0x7fff001feda6 = t428;
    *(uint8_t*)0x7fff001feda5 = t429;
    *(uint8_t*)0x7fff001feda4 = t430;
    *(uint8_t*)0x7fff001feda3 = t431;
    *(uint8_t*)0x7fff001feda2 = t432;
    *(uint8_t*)0x7fff001feda1 = t433;
    *(uint64_t*)0x7fff001feda0 = v3105;

    // 0x140547583: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xfc;
    *(uint8_t*)0x7fff001fecc6 = 0x27;
    *(uint8_t*)0x7fff001fecc5 = 0x47;
    *(uint8_t*)0x7fff001fecc4 = 0xc4;
    *(uint8_t*)0x7fff001fecc3 = 0x92;
    *(uint8_t*)0x7fff001fecc2 = 0x4a;
    *(uint8_t*)0x7fff001fecc1 = 0x37;
    *(uint64_t*)0x7fff001fecc0 = v3178;

    // 0x14054759c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3221;

    // 0x1405475b0: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xf0;
    *(uint64_t*)0x7fff001fecb8 = v3238;

    // 0x1405475ba: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t434;
    *(uint8_t*)0x7fff001fedb6 = t435;
    *(uint8_t*)0x7fff001fedb5 = t436;
    *(uint8_t*)0x7fff001fedb4 = t437;
    *(uint8_t*)0x7fff001fedb3 = t438;
    *(uint8_t*)0x7fff001fedb2 = t439;
    *(uint8_t*)0x7fff001fedb1 = t440;
    *(uint64_t*)0x7fff001fedb0 = v3257;

    // 0x1405475d6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5dd26864602febc9;

    // 0x1405475ed: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5dd26864602febca;

    // 0x140547622: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3366;

    // 0x140547633: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3381;

    // 0x14054763d: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x14054765d: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v3022;

    // 0x14054766e: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t441;
    *(uint8_t*)0x7fff001fedc6 = t442;
    *(uint8_t*)0x7fff001fedc5 = t443;
    *(uint8_t*)0x7fff001fedc4 = t444;
    *(uint8_t*)0x7fff001fedc3 = t445;
    *(uint8_t*)0x7fff001fedc2 = t446;
    *(uint8_t*)0x7fff001fedc1 = t447;
    *(uint64_t*)0x7fff001fedc0 = v3497;

    // 0x1405476b4: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t448;
    *(uint8_t*)0x7fff001fee06 = t449;
    *(uint8_t*)0x7fff001fee05 = t450;
    *(uint8_t*)0x7fff001fee04 = t451;
    *(uint8_t*)0x7fff001fee03 = t452;
    *(uint8_t*)0x7fff001fee02 = t453;
    *(uint8_t*)0x7fff001fee01 = t454;
    *(uint64_t*)0x7fff001fee00 = v3280;

    // 0x1405476e6: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v3325;

    // 0x1405476f1: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t455;
    *(uint8_t*)0x7fff001fecd6 = t456;
    *(uint8_t*)0x7fff001fecd5 = t457;
    *(uint8_t*)0x7fff001fecd4 = t458;
    *(uint8_t*)0x7fff001fecd3 = t459;
    *(uint8_t*)0x7fff001fecd2 = t460;
    *(uint8_t*)0x7fff001fecd1 = t461;
    *(uint64_t*)0x7fff001fecd0 = v3678;

    // 0x140547739: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x14;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v3755;

    // 0x140547871: cmp r11, rax
    *(bytes<0>*)<sym> = t462;

    // 0x14054787c: and eax, edi
    *(bytes<0>*)<sym> = t463;

    // 0x14054787e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t464;
    *(uint8_t*)0x7fff001fed3e = t465;
    *(uint8_t*)0x7fff001fed3d = t466;
    *(uint8_t*)0x7fff001fed3c = t467;
    *(uint8_t*)0x7fff001fed3b = t468;
    *(uint8_t*)0x7fff001fed3a = t469;
    *(uint8_t*)0x7fff001fed39 = t470;
    *(uint64_t*)0x7fff001fed38 = v4122;

    // 0x14054792d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t471;
    *(uint8_t*)0x7fff001fedd6 = t472;
    *(uint8_t*)0x7fff001fedd5 = t473;
    *(uint8_t*)0x7fff001fedd4 = t474;
    *(uint8_t*)0x7fff001fedd3 = t475;
    *(uint8_t*)0x7fff001fedd2 = t476;
    *(uint8_t*)0x7fff001fedd1 = t477;
    *(uint64_t*)0x7fff001fedd0 = v4317;

    // 0x14054794b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t478;
    *(uint8_t*)0x7fff001fee16 = t479;
    *(uint8_t*)0x7fff001fee15 = t480;
    *(uint8_t*)0x7fff001fee14 = t481;
    *(uint8_t*)0x7fff001fee13 = t482;
    *(uint8_t*)0x7fff001fee12 = t483;
    *(uint8_t*)0x7fff001fee11 = t484;
    *(uint64_t*)0x7fff001fee10 = v4357;

    // 0x14054795f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t485;
    *(uint8_t*)0x7fff001fed66 = t486;
    *(uint8_t*)0x7fff001fed65 = t487;
    *(uint8_t*)0x7fff001fed64 = t488;
    *(uint8_t*)0x7fff001fed63 = t489;
    *(uint8_t*)0x7fff001fed62 = t490;
    *(uint8_t*)0x7fff001fed61 = t491;
    *(uint64_t*)0x7fff001fed60 = v3782;

    // 0x140547998: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t492;
    *(uint8_t*)0x7fff001fee1e = t493;
    *(uint8_t*)0x7fff001fee1d = t494;
    *(uint8_t*)0x7fff001fee1c = t495;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v4450;

    // 0x14054799c: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x6;
    *(uint8_t*)0x7fff001fed8e = 0xe3;
    *(uint8_t*)0x7fff001fed8d = 0x5c;
    *(uint8_t*)0x7fff001fed8c = 0xd2;
    *(uint8_t*)0x7fff001fed8b = 0x22;
    *(uint8_t*)0x7fff001fed8a = 0x9a;
    *(uint8_t*)0x7fff001fed89 = 0x3c;
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x1405479b5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4498;

    // 0x140547a0c: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t499;
    *(uint8_t*)0x7fff001fecde = t500;
    *(uint8_t*)0x7fff001fecdd = t501;
    *(uint8_t*)0x7fff001fecdc = t502;
    *(uint8_t*)0x7fff001fecdb = t503;
    *(uint8_t*)0x7fff001fecda = t504;
    *(uint8_t*)0x7fff001fecd9 = t505;
    *(uint64_t*)0x7fff001fecd8 = v4606;

    // 0x140547ac1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x1f;
    *(uint8_t*)0x7fff001fed0d = 0x30;
    *(uint8_t*)0x7fff001fed0c = 0x9e;
    *(uint8_t*)0x7fff001fed0b = 0x31;
    *(uint8_t*)0x7fff001fed0a = 0x40;
    *(uint8_t*)0x7fff001fed09 = 0x17;
    *(uint64_t*)0x7fff001fed08 = v4807;

    // 0x140547b07: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xc;
    *(uint8_t*)0x7fff001fed16 = 0x6d;
    *(uint8_t*)0x7fff001fed15 = 0x9f;
    *(uint8_t*)0x7fff001fed14 = 0xb4;
    *(uint8_t*)0x7fff001fed13 = 0x4c;
    *(uint8_t*)0x7fff001fed12 = 0xc6;
    *(uint8_t*)0x7fff001fed11 = 0x9f;
    *(uint64_t*)0x7fff001fed10 = v4889;

    // 0x140547b25: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xb2;
    *(uint8_t*)0x7fff001fed1e = 0x7e;
    *(uint8_t*)0x7fff001fed1d = 0x6b;
    *(uint8_t*)0x7fff001fed1c = 0x6d;
    *(uint8_t*)0x7fff001fed1b = 0x4c;
    *(uint8_t*)0x7fff001fed1a = 0x4;
    *(uint8_t*)0x7fff001fed19 = 0x51;
    *(uint64_t*)0x7fff001fed18 = v4927;

    // 0x140547b32: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4947;

    // 0x140547b50: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4987;

    // 0x140547b86: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x69;
    *(uint8_t*)0x7fff001fecee = 0xa7;
    *(uint8_t*)0x7fff001feced = 0xc3;
    *(uint8_t*)0x7fff001fecec = 0x15;
    *(uint8_t*)0x7fff001feceb = 0x1;
    *(uint8_t*)0x7fff001fecea = 0x5c;
    *(uint8_t*)0x7fff001fece9 = 0x14;
    *(uint64_t*)0x7fff001fece8 = v5058;

    // 0x140547bce: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v5152;

    // 0x140547c22: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v4847;

    // 0x140547c82: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5362;

    // 0x140547c9a: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xa1;
    *(uint8_t*)0x7fff001fed4e = 0x1a;
    *(uint8_t*)0x7fff001fed4d = 0xb3;
    *(uint8_t*)0x7fff001fed4c = 0x46;
    *(uint8_t*)0x7fff001fed4b = 0xde;
    *(uint8_t*)0x7fff001fed4a = 0x1e;
    *(uint8_t*)0x7fff001fed49 = 0x3b;
    *(uint64_t*)0x7fff001fed48 = v5395;

    // 0x140547ca9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t506;
    *(uint8_t*)0x7fff001fee0e = t507;
    *(uint8_t*)0x7fff001fee0d = t508;
    *(uint8_t*)0x7fff001fee0c = t509;
    *(uint8_t*)0x7fff001fee0b = t510;
    *(uint8_t*)0x7fff001fee0a = t511;
    *(uint8_t*)0x7fff001fee09 = t512;
    *(uint64_t*)0x7fff001fee08 = v5410;

    // 0x140547cb4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t513;
    *(uint8_t*)0x7fff001fed96 = t514;
    *(uint8_t*)0x7fff001fed95 = t515;
    *(uint8_t*)0x7fff001fed94 = t516;
    *(uint8_t*)0x7fff001fed93 = t517;
    *(uint8_t*)0x7fff001fed92 = t518;
    *(uint8_t*)0x7fff001fed91 = t519;
    *(uint64_t*)0x7fff001fed90 = v5423;

    // 0x140547cc2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t520;
    *(uint8_t*)0x7fff001fed76 = t521;
    *(uint8_t*)0x7fff001fed75 = t522;
    *(uint8_t*)0x7fff001fed74 = t523;
    *(uint8_t*)0x7fff001fed73 = t524;
    *(uint8_t*)0x7fff001fed72 = t525;
    *(uint8_t*)0x7fff001fed71 = t526;
    *(uint64_t*)0x7fff001fed70 = v5436;

    // 0x140547cd0: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t527;
    *(uint8_t*)0x7fff001fecfe = t528;
    *(uint8_t*)0x7fff001fecfd = t529;
    *(uint8_t*)0x7fff001fecfc = t530;
    *(uint8_t*)0x7fff001fecfb = t531;
    *(uint8_t*)0x7fff001fecfa = t532;
    *(uint8_t*)0x7fff001fecf9 = t533;
    *(uint64_t*)0x7fff001fecf8 = v5449;

    // 0x140547cde: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t534;
    *(uint8_t*)0x7fff001fed2e = t535;
    *(uint8_t*)0x7fff001fed2d = t536;
    *(uint8_t*)0x7fff001fed2c = t537;
    *(uint8_t*)0x7fff001fed2b = t538;
    *(uint8_t*)0x7fff001fed2a = t539;
    *(uint8_t*)0x7fff001fed29 = t540;
    *(uint64_t*)0x7fff001fed28 = v5462;

    // 0x140547cec: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t541;
    *(uint8_t*)0x7fff001fed26 = t542;
    *(uint8_t*)0x7fff001fed25 = t543;
    *(uint8_t*)0x7fff001fed24 = t544;
    *(uint8_t*)0x7fff001fed23 = t545;
    *(uint8_t*)0x7fff001fed22 = t546;
    *(uint8_t*)0x7fff001fed21 = t547;
    *(uint64_t*)0x7fff001fed20 = v5475;

    // 0x140547cfa: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t548;
    *(uint8_t*)0x7fff001fecf6 = t549;
    *(uint8_t*)0x7fff001fecf5 = t550;
    *(uint8_t*)0x7fff001fecf4 = t551;
    *(uint8_t*)0x7fff001fecf3 = t552;
    *(uint8_t*)0x7fff001fecf2 = t553;
    *(uint8_t*)0x7fff001fecf1 = t554;
    *(uint64_t*)0x7fff001fecf0 = v5488;

    // 0x140547d13: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5505;

    // 0x140547d52: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v5560;

    // 0x140547d6a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xaa441156c4e5e40e;

    // 0x140547d94: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5615;

    // 0x140547df5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t555;
    *(uint8_t*)0x7fff001fedee = t556;
    *(uint8_t*)0x7fff001feded = t557;
    *(uint8_t*)0x7fff001fedec = t558;
    *(uint8_t*)0x7fff001fedeb = t559;
    *(uint8_t*)0x7fff001fedea = t560;
    *(uint8_t*)0x7fff001fede9 = t561;
    *(uint64_t*)0x7fff001fede8 = v5749;

    // 0x140547e1d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x5a;
    *(uint8_t*)0x7fff001feda6 = 0x52;
    *(uint8_t*)0x7fff001feda5 = 0xcf;
    *(uint8_t*)0x7fff001feda4 = 0x25;
    *(uint8_t*)0x7fff001feda3 = 0x4;
    *(uint8_t*)0x7fff001feda2 = 0x2d;
    *(uint8_t*)0x7fff001feda1 = 0x1a;
    *(uint64_t*)0x7fff001feda0 = v5789;

    // 0x140547e72: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5889;

    // 0x140547ea1: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t562;
    *(uint8_t*)0x7fff001fedc6 = t563;
    *(uint8_t*)0x7fff001fedc5 = t564;
    *(uint8_t*)0x7fff001fedc4 = t565;
    *(uint8_t*)0x7fff001fedc3 = t566;
    *(uint8_t*)0x7fff001fedc2 = t567;
    *(uint8_t*)0x7fff001fedc1 = t568;
    *(uint64_t*)0x7fff001fedc0 = v5977;

    // 0x140547eb6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t569;
    *(uint8_t*)0x7fff001fedae = t570;
    *(uint8_t*)0x7fff001fedad = t571;
    *(uint8_t*)0x7fff001fedac = t572;
    *(uint8_t*)0x7fff001fedab = t452;
    *(uint8_t*)0x7fff001fedaa = t453;
    *(uint8_t*)0x7fff001feda9 = t454;
    *(uint64_t*)0x7fff001feda8 = v6008;

    // 0x140547ebd: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5852;

    // 0x140547ec7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t573;
    *(uint8_t*)0x7fff001fee2e = t574;
    *(uint8_t*)0x7fff001fee2d = t575;
    *(uint8_t*)0x7fff001fee2c = t576;
    *(uint8_t*)0x7fff001fee2b = t452;
    *(uint8_t*)0x7fff001fee2a = t453;
    *(uint8_t*)0x7fff001fee29 = t454;
    *(uint64_t*)0x7fff001fee28 = v6039;

    // 0x140547ef2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t577;
    *(uint8_t*)0x7fff001fee0e = t578;
    *(uint8_t*)0x7fff001fee0d = t579;
    *(uint8_t*)0x7fff001fee0c = t580;
    *(uint8_t*)0x7fff001fee0b = t581;
    *(uint8_t*)0x7fff001fee0a = t582;
    *(uint8_t*)0x7fff001fee09 = t583;
    *(uint64_t*)0x7fff001fee08 = v6121;

    // 0x140547f12: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5653;

    // 0x140547f34: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6144;

    // 0x140547f3f: and eax, r8d
    *(bytes<0>*)<sym> = t584;

    // 0x140547f4e: and ecx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x140547f60: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v6270;

    // 0x140547f6d: movzx eax, al
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x140547f70: and eax, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x140547f8f: and ecx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140547f94: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t590;
    *(uint8_t*)0x7fff001fed9e = t591;
    *(uint8_t*)0x7fff001fed9d = t592;
    *(uint8_t*)0x7fff001fed9c = t593;
    *(uint8_t*)0x7fff001fed9b = t594;
    *(uint8_t*)0x7fff001fed9a = t595;
    *(uint8_t*)0x7fff001fed99 = t596;
    *(uint64_t*)0x7fff001fed98 = v6348;

    // 0x140547fb0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t597;
    *(uint8_t*)0x7fff001fedbe = t598;
    *(uint8_t*)0x7fff001fedbd = t599;
    *(uint8_t*)0x7fff001fedbc = t600;
    *(uint8_t*)0x7fff001fedbb = t601;
    *(uint8_t*)0x7fff001fedba = t602;
    *(uint8_t*)0x7fff001fedb9 = t603;
    *(uint64_t*)0x7fff001fedb8 = v6376;

    // 0x140547fbe: or eax, r9d
    *(bytes<0>*)<sym> = t604;

    // 0x140547fc1: lea r15d, [r9 + r13]
    *(bytes<0>*)<sym> = t604;

    // 0x140547fd0: mov eax, r9d
    *(bytes<0>*)<sym> = t604;

    // 0x140547fd3: and eax, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x140547fd5: and esi, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x140547fe1: mov edx, edi
    *(bytes<0>*)<sym> = t607;

    // 0x140547fe3: and edx, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x140547fe8: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5609;

    // 0x140547ff3: lea r8d, [rcx + rdi]
    *(bytes<0>*)<sym> = t607;

    // 0x140547ff7: or edi, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x140547ffb: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140548003: cmp r15d, esi
    *(bytes<0>*)<sym> = t609;

    // 0x140548016: sub r8d, r10d
    *(bytes<0>*)<sym> = t610;

    // 0x140548028: and esi, eax
    *(bytes<0>*)<sym> = t611;

    // 0x14054802a: and ebx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x140548033: mov r8d, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x140548036: and r8d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x140548039: mov dword ptr [rbp - 0x10], r8d
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint32_t*)0x7fff001fee20 = v6608;

    // 0x140548041: lea eax, [r14 + r13]
    *(bytes<0>*)<sym> = t613;

    // 0x140548045: or r14d, r13d
    *(bytes<0>*)<sym> = t613;

    // 0x14054804b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054805a: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054806e: cmp ebx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x140548074: mov dword ptr [rbp - 0x20], r10d
    *(uint32_t*)0x7fff001fee10 = t619;

    // 0x140548078: add edi, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x14054807b: neg edi
    *(bytes<0>*)<sym> = t621;

    // 0x14054807f: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t622;

    // 0x140548089: mov edi, esi
    *(bytes<0>*)<sym> = t623;

    // 0x14054808b: and edi, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x14054808e: or edi, r11d
    *(bytes<0>*)<sym> = t625;

    // 0x140548098: sub eax, edi
    *(bytes<0>*)<sym> = t626;

    // 0x1405480c0: mov eax, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x1405480d1: and ebx, eax
    *(bytes<0>*)<sym> = t628;

    // 0x1405480d3: and r10d, eax
    *(bytes<0>*)<sym> = t629;

    // 0x1405480dc: cmp dword ptr [rbp - 0x10], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405480eb: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405480fc: cmp r10d, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x140548109: add edi, r14d
    *(bytes<0>*)<sym> = t631;

    // 0x14054810c: neg edi
    *(bytes<0>*)<sym> = t632;

    // 0x14054810e: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t633;

    // 0x14054811e: movzx eax, dl
    *(bytes<0>*)<sym> = t634;
    *(bytes<0>*)<sym> = t635;

    // 0x14054814d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t636;
    *(uint8_t*)0x7fff001fee16 = t637;
    *(uint8_t*)0x7fff001fee15 = t638;
    *(uint8_t*)0x7fff001fee14 = t639;
    *(uint8_t*)0x7fff001fee13 = t640;
    *(uint8_t*)0x7fff001fee12 = t641;
    *(uint8_t*)0x7fff001fee11 = t642;
    *(uint64_t*)0x7fff001fee10 = v7067;

    // 0x14054815c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7098;

    // 0x14054816a: mov eax, r14d
    *(bytes<0>*)<sym> = t643;

    // 0x14054816d: and eax, 0x6e495
    *(bytes<0>*)<sym> = t644;

    // 0x140548172: add eax, eax
    *(bytes<0>*)<sym> = t645;

    // 0x140548179: lea ebx, [r14 + rdx]
    *(bytes<0>*)<sym> = t646;

    // 0x14054817d: and ebx, r12d
    *(bytes<0>*)<sym> = t647;

    // 0x140548180: neg eax
    *(bytes<0>*)<sym> = t648;

    // 0x140548182: add eax, r14d
    *(bytes<0>*)<sym> = t649;

    // 0x140548185: add eax, 0x16e495
    *(bytes<0>*)<sym> = t650;

    // 0x14054818a: and eax, r12d
    *(bytes<0>*)<sym> = t651;

    // 0x14054819b: and esi, 0x1f3c9f
    *(bytes<0>*)<sym> = t652;

    // 0x1405481a4: cmp ebx, edx
    *(bytes<0>*)<sym> = t653;

    // 0x1405481aa: mov dword ptr [rbp - 0x10], r8d
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t654;

    // 0x1405481b1: cmp eax, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x1405481b7: add ecx, r8d
    *(bytes<0>*)<sym> = t656;

    // 0x1405481bf: lea r8d, [rcx + rdx]
    *(bytes<0>*)<sym> = t657;

    // 0x1405481c6: sub r8d, esi
    *(bytes<0>*)<sym> = t658;

    // 0x1405481c9: sub r8d, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x1405481db: and r12d, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x1405481de: and r11d, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x1405481ec: and r14d, 0xaa478
    *(bytes<0>*)<sym> = t662;

    // 0x1405481f6: cmp r12d, edx
    *(bytes<0>*)<sym> = t663;

    // 0x1405481ff: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t664;

    // 0x140548208: mov ecx, edx
    *(bytes<0>*)<sym> = t665;

    // 0x14054820a: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t666;

    // 0x14054820d: or ecx, r8d
    *(bytes<0>*)<sym> = t667;

    // 0x140548210: mov r13d, r10d
    *(bytes<0>*)<sym> = t668;

    // 0x140548213: mov dword ptr [rbp - 0x18], r10d
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = t668;

    // 0x140548217: add esi, r10d
    *(bytes<0>*)<sym> = t669;

    // 0x14054821a: neg esi
    *(bytes<0>*)<sym> = t670;

    // 0x14054821e: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t671;

    // 0x140548227: mov r10d, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x14054822a: and r10d, r13d
    *(bytes<0>*)<sym> = t673;

    // 0x14054822f: cmp r11d, r12d
    *(bytes<0>*)<sym> = t674;

    // 0x14054824e: mov qword ptr [r11 + r12], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7470;

    // 0x140548252: add ecx, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x140548262: or r10d, esi
    *(bytes<0>*)<sym> = t676;

    // 0x14054826b: lea r11d, [rcx + r9]
    *(bytes<0>*)<sym> = t677;

    // 0x140548278: and r12d, r13d
    *(bytes<0>*)<sym> = t678;

    // 0x14054827b: sub r11d, r14d
    *(bytes<0>*)<sym> = t679;

    // 0x14054827e: sub r11d, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x140548281: and r13d, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x14054829a: cmp r12d, r9d
    *(bytes<0>*)<sym> = t682;

    // 0x1405482a7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t683;

    // 0x1405482bf: or r10d, r14d
    *(bytes<0>*)<sym> = t684;

    // 0x1405482c2: neg r10d
    *(bytes<0>*)<sym> = t685;

    // 0x1405482c5: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t686;

    // 0x1405482d2: cmp r13d, r12d
    *(bytes<0>*)<sym> = t687;

    // 0x1405482dd: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t688;
    *(uint8_t*)0x7fff001fee46 = t689;
    *(uint8_t*)0x7fff001fee45 = t690;
    *(uint8_t*)0x7fff001fee44 = t691;
    *(uint8_t*)0x7fff001fee43 = t692;
    *(uint8_t*)0x7fff001fee42 = t693;
    *(uint8_t*)0x7fff001fee41 = t694;
    *(uint64_t*)0x7fff001fee40 = v7693;

    // 0x1405482e4: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t695;
    *(uint8_t*)0x7fff001fee4e = t696;
    *(uint8_t*)0x7fff001fee4d = t697;
    *(uint8_t*)0x7fff001fee4c = t698;
    *(uint8_t*)0x7fff001fee4b = t699;
    *(uint8_t*)0x7fff001fee4a = t700;
    *(uint8_t*)0x7fff001fee49 = t701;
    *(uint64_t*)0x7fff001fee48 = v7706;

    // 0x1405482ec: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t702;
    *(uint8_t*)0x7fff001fee76 = t703;
    *(uint8_t*)0x7fff001fee75 = t704;
    *(uint8_t*)0x7fff001fee74 = t705;
    *(uint8_t*)0x7fff001fee73 = t706;
    *(uint8_t*)0x7fff001fee72 = t707;
    *(uint8_t*)0x7fff001fee71 = t708;
    *(uint64_t*)0x7fff001fee70 = v7719;

    // 0x1405482f4: mov qword ptr [rsi + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7732;

    // 0x1405482fc: mov qword ptr [rsi + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t709;
    *(uint8_t*)0x7fff001feeee = t710;
    *(uint8_t*)0x7fff001feeed = t711;
    *(uint8_t*)0x7fff001feeec = t712;
    *(uint8_t*)0x7fff001feeeb = t713;
    *(uint8_t*)0x7fff001feeea = t714;
    *(uint8_t*)0x7fff001feee9 = t715;
    *(uint64_t*)0x7fff001feee8 = v7745;

    // 0x14054830c: movzx ecx, bl
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x14054834f: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t718;
    *(uint8_t*)0x7fff001fef2e = t719;
    *(uint8_t*)0x7fff001fef2d = t720;
    *(uint8_t*)0x7fff001fef2c = t721;
    *(uint8_t*)0x7fff001fef2b = t722;
    *(uint8_t*)0x7fff001fef2a = t723;
    *(uint8_t*)0x7fff001fef29 = t724;
    *(uint64_t*)0x7fff001fef28 = v7862;

    // 0x140548376: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7893;

    // 0x1405483eb: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t725;
    *(uint8_t*)0x7fff001fef3e = t726;
    *(uint8_t*)0x7fff001fef3d = t727;
    *(uint8_t*)0x7fff001fef3c = t728;
    *(uint8_t*)0x7fff001fef3b = t729;
    *(uint8_t*)0x7fff001fef3a = t730;
    *(uint8_t*)0x7fff001fef39 = t731;
    *(uint64_t*)0x7fff001fef38 = v8021;

    // 0x140548450: mov qword ptr [r8 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t732;
    *(uint8_t*)0x7fff001fef46 = t733;
    *(uint8_t*)0x7fff001fef45 = t734;
    *(uint8_t*)0x7fff001fef44 = t735;
    *(uint8_t*)0x7fff001fef43 = t736;
    *(uint8_t*)0x7fff001fef42 = t737;
    *(uint8_t*)0x7fff001fef41 = t738;
    *(uint64_t*)0x7fff001fef40 = v8085;

    // 0x1405484af: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t739;
    *(uint8_t*)0x7fff001fed86 = t740;
    *(uint8_t*)0x7fff001fed85 = t741;
    *(uint8_t*)0x7fff001fed84 = t742;
    *(uint8_t*)0x7fff001fed83 = t743;
    *(uint8_t*)0x7fff001fed82 = t744;
    *(uint8_t*)0x7fff001fed81 = t745;
    *(uint64_t*)0x7fff001fed80 = v8230;

    // 0x1405485ab: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8456;

    // 0x1405485f3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t746;
    *(uint8_t*)0x7fff001fee2e = t747;
    *(uint8_t*)0x7fff001fee2d = t748;
    *(uint8_t*)0x7fff001fee2c = t749;
    *(uint8_t*)0x7fff001fee2b = t750;
    *(uint8_t*)0x7fff001fee2a = t751;
    *(uint8_t*)0x7fff001fee29 = t752;
    *(uint64_t*)0x7fff001fee28 = v8545;

    // 0x14054864b: mov qword ptr [r14 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t753;
    *(uint8_t*)0x7fff001fef66 = t754;
    *(uint8_t*)0x7fff001fef65 = t755;
    *(uint8_t*)0x7fff001fef64 = t756;
    *(uint8_t*)0x7fff001fef63 = t757;
    *(uint8_t*)0x7fff001fef62 = t758;
    *(uint8_t*)0x7fff001fef61 = t759;
    *(uint64_t*)0x7fff001fef60 = v8671;

    // 0x140548663: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t760;
    *(uint8_t*)0x7fff001fefb6 = t761;
    *(uint8_t*)0x7fff001fefb5 = t762;
    *(uint8_t*)0x7fff001fefb4 = t763;
    *(uint8_t*)0x7fff001fefb3 = t764;
    *(uint8_t*)0x7fff001fefb2 = t765;
    *(uint8_t*)0x7fff001fefb1 = t766;
    *(uint64_t*)0x7fff001fefb0 = v8712;

    // 0x140548684: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8751;

    // 0x140548698: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8772;

    // 0x14038d277: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x14038d27c;

    // 0x14038d284: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x14038d288;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t767;
    *(uint8_t*)0x7fff001feff6 = t768;
    *(uint8_t*)0x7fff001feff5 = t769;
    *(uint8_t*)0x7fff001feff4 = t770;
    *(uint8_t*)0x7fff001feff3 = t771;
    *(uint8_t*)0x7fff001feff2 = t772;
    *(uint8_t*)0x7fff001feff1 = t773;
    *(uint64_t*)0x7fff001feff0 = v8911;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t774;
    *(uint8_t*)0x7fff001fefee = t775;
    *(uint8_t*)0x7fff001fefed = t776;
    *(uint8_t*)0x7fff001fefec = t777;
    *(uint8_t*)0x7fff001fefeb = t778;
    *(uint8_t*)0x7fff001fefea = t779;
    *(uint8_t*)0x7fff001fefe9 = t780;
    *(uint64_t*)0x7fff001fefe8 = v8919;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t781;
    *(uint8_t*)0x7fff001fefe6 = t782;
    *(uint8_t*)0x7fff001fefe5 = t783;
    *(uint8_t*)0x7fff001fefe4 = t784;
    *(uint8_t*)0x7fff001fefe3 = t785;
    *(uint8_t*)0x7fff001fefe2 = t786;
    *(uint8_t*)0x7fff001fefe1 = t787;
    *(uint64_t*)0x7fff001fefe0 = v8951;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t788;
    *(uint8_t*)0x7fff001fefde = t789;
    *(uint8_t*)0x7fff001fefdd = t790;
    *(uint8_t*)0x7fff001fefdc = t791;
    *(uint8_t*)0x7fff001fefdb = t792;
    *(uint8_t*)0x7fff001fefda = t793;
    *(uint8_t*)0x7fff001fefd9 = t794;
    *(uint64_t*)0x7fff001fefd8 = v8949;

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
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;
```
